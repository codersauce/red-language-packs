"""Render optional tool metadata without extending the v1 plugin or catalog schemas."""

import base64
import json
import re
import tomllib
from graphlib import CycleError, TopologicalSorter
from pathlib import Path

PINS = Path(__file__).resolve().parents[1] / "arborium" / "tools.toml"


def npm_pin(package: str, entry: dict) -> dict:
    if not re.fullmatch(r"(?:@[a-z0-9][a-z0-9._-]*/)?[a-z0-9][a-z0-9._-]*", package):
        raise ValueError(f"invalid npm package {package!r}")
    if entry.keys() - {"commands", "version", "integrity", "instructions", "releases"}:
        raise ValueError(f"unknown npm metadata for {package}")
    version = entry.get("version", "")
    if not re.fullmatch(r"(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)", version):
        raise ValueError(f"{package} requires a stable, exact npm version")
    integrity = entry.get("integrity", "")
    if not integrity.startswith("sha512-") or len(base64.b64decode(integrity[7:], validate=True)) != 64:
        raise ValueError(f"{package} requires a SHA-512 npm integrity digest")
    return {"package": package, "version": version, "integrity": integrity}


def recipe(tool: dict, pins: dict) -> dict:
    command = tool["command"]
    name = tool.get("install")
    if not isinstance(name, str) or (name in pins["npm"]) == (name in pins["manual"]):
        raise ValueError(f"{command} needs one install entry from {PINS.name}")
    if name in pins["npm"]:
        packages = pins["npm"]
        entry = packages[name]
        result = {"method": "npm", "version_scheme": "semver", **npm_pin(name, entry)}
        # Prettier loads plugins relative to the project. Pin the ones requested
        # by this formatter so a managed installation has the same capabilities.
        plugins = [
            arg.removeprefix("--plugin=")
            for arg in tool.get("args", []) if arg.startswith("--plugin=")
        ]
        if plugins:
            if name in plugins or len(set(plugins)) != len(plugins):
                raise ValueError(f"duplicate npm dependency in {command}")
            result["plugins"] = [npm_pin(plugin, packages.get(plugin, {})) for plugin in plugins]
        versions = {entry["version"]}
        alternatives = entry.get("releases", [])
        if not isinstance(alternatives, list) or len(alternatives) > 64:
            raise ValueError(f"invalid alternate releases for {name}")
        for release in alternatives:
            if not isinstance(release, dict) or set(release) != {"version", "integrity"}:
                raise ValueError(f"invalid alternate release for {name}")
            alternative = npm_pin(name, release)
            if alternative["version"] in versions:
                raise ValueError(f"duplicate version for {name}")
            versions.add(alternative["version"])
            if plugins:
                alternative["plugins"] = result["plugins"]
            result.setdefault("releases", []).append(alternative)
    else:
        entry = pins["manual"][name]
        if entry.keys() - {"commands", "instructions", "components", "github"}:
            raise ValueError(f"unknown manual installation metadata for {name}")
        result = {"method": "manual"}
        if components := entry.get("components"):
            if not isinstance(components, list) or not all(
                isinstance(item, str) and re.fullmatch(r"[A-Za-z0-9_-]+", item) for item in components
            ):
                raise ValueError(f"invalid component list for {name}")
            result["components"] = components
        if github := entry.get("github"):
            if not re.fullmatch(r"[A-Za-z0-9_-]+/[A-Za-z0-9_-][A-Za-z0-9_.-]*", github):
                raise ValueError(f"invalid GitHub upstream for {name}")
            result["upstream"] = {"github": github}
    if not isinstance(entry.get("commands"), list) or command not in entry["commands"]:
        raise ValueError(f"{name} does not provide {command}")
    instructions = entry.get("instructions", "")
    if not isinstance(instructions, str) or not instructions.strip() or not instructions.isprintable():
        raise ValueError(f"{name} needs plain text setup instructions")
    result["instructions"] = instructions
    return result


def literal(value: object) -> str:
    if isinstance(value, dict):
        return "{ " + ", ".join(f"{key} = {literal(item)}" for key, item in value.items()) + " }"
    if isinstance(value, list):
        return "[" + ", ".join(map(literal, value)) + "]"
    return json.dumps(value, ensure_ascii=False)


def identifier(name: str) -> str:
    if not isinstance(name, str) or not re.fullmatch(r"[a-z0-9][a-z0-9_-]{0,95}", name):
        raise ValueError(f"invalid tool or profile identifier {name!r}")
    return name


def references(entry: dict, key: str) -> list[str]:
    values = entry.get(key, [])
    if not isinstance(values, list) or len(values) > 64:
        raise ValueError(f"{key} needs a list of tool identifiers")
    return [identifier(value) for value in values]


def profile_tools(grammar: dict, pins: dict) -> dict:
    profiles = grammar.get("profiles")
    default = grammar["language"].get("default_profile")
    if not isinstance(profiles, dict) or len(profiles) > 32 or identifier(default) not in profiles:
        raise ValueError("expected profiles and a matching language.default_profile")
    tools = grammar.get("tools", {})
    if not isinstance(tools, dict):
        raise ValueError("expected a tools table")
    entries = dict(tools)
    roots = {}
    for name, spec in profiles.items():
        if identifier(name) in {"custom", "off"} or not isinstance(spec, dict) or spec.keys() - {
            "primary", "formatter", "companions"
        }:
            raise ValueError(f"invalid profile {name}")
        roots[name] = [identifier(spec.get("primary")), *references(spec, "companions")]
        if "formatter" in spec:
            roots[name].append(identifier(spec["formatter"]))
        if len(roots[name]) != len(set(roots[name])):
            raise ValueError(f"duplicate role in profile {name}")

    # Inherit launch arguments and pins so the default profile cannot drift
    # from the command older Red releases read in the main manifest.
    for key, role in [("primary", "lsp"), ("formatter", "formatter")]:
        if key not in profiles[default]:
            continue
        name = profiles[default][key]
        extra = entries.get(name, {})
        if role not in grammar or not isinstance(extra, dict) or extra.keys() - {"requires", "optional"}:
            raise ValueError(f"default {name} must inherit the {role} declaration")
        entries[name] = {k: grammar[role][k] for k in ("command", "args", "install") if k in grammar[role]} | extra

    graph = {}
    result = {}
    for name, entry in entries.items():
        identifier(name)
        if not isinstance(entry, dict):
            raise ValueError(f"expected a table for tool {name}")
        deps = references(entry, "requires") + references(entry, "optional")
        if len(deps) != len(set(deps)) or set(deps) - entries.keys():
            raise ValueError(f"duplicate or unknown dependency of {name}")
        graph[name] = deps
        if entry.get("method") == "rustup-component":
            if (entry.keys() - {"method", "component", "scope"}
                    or entry.get("component") not in ("rust-src", "rust-analyzer")
                    or entry.get("scope") != "project-toolchain"):
                raise ValueError(f"invalid rustup dependency {name}")
            result[name] = entry
            continue
        if entry.keys() - {"command", "args", "install", "requires", "optional"}:
            raise ValueError(f"unknown fields for tool {name}")
        identifier(entry.get("command"))
        args = entry.get("args", [])
        if not isinstance(args, list) or len(args) > 64 or not all(isinstance(a, str) and a.isprintable() for a in args):
            raise ValueError(f"invalid arguments for {name}")
        result[name] = {k: v for k, v in entry.items() if k != "install"} | recipe(entry, pins)

    reachable = {}
    try:
        for name in TopologicalSorter(graph).static_order():
            reachable[name] = {name}.union(*(reachable[dep] for dep in graph[name]))
    except CycleError as error:
        raise ValueError("tool dependency cycle") from error
    used = set()
    for name, roles in roots.items():
        if not all(result.get(role, {}).get("command") for role in roles):
            raise ValueError(f"missing executable for a role in profile {name}")
        group = set().union(*(reachable[role] for role in roles))
        if len(group) > 64:
            raise ValueError(f"too many prerequisites in profile {name}")
        commands = [result[i]["command"] for i in group if "command" in result[i]]
        if len(set(commands)) != len(commands):
            raise ValueError(f"conflicting commands in profile {name}")
        used.update(group)
    if used != entries.keys():
        raise ValueError(f"unused tool declarations: {sorted(entries.keys() - used)}")
    return result


def render_tools(grammars: list[dict]) -> str | None:
    pins = tomllib.loads(PINS.read_text(encoding="utf-8"))
    lines = []
    tools = {}

    def section(path, fields):
        lines.extend(["", f"[{path}]"])
        for key, value in fields.items():
            lines.append(f"{key} = {literal(value)}")

    for grammar in grammars:
        language = grammar["language"]
        prefix = f"languages.{language['id']}"
        if "default_profile" in language or "profiles" in grammar or "tools" in grammar:
            for name, entry in profile_tools(grammar, pins).items():
                if tools.setdefault(name, entry) != entry:
                    raise ValueError(f"conflicting declarations of {name} in the same pack")
            section(prefix, {"default_profile": language["default_profile"]})
            for name, spec in grammar["profiles"].items():
                section(f"{prefix}.profiles.{name}", spec)
        for role in ("lsp", "formatter"):
            if tool := grammar.get(role):
                section(f"{prefix}.{role}", recipe(tool, pins))
    if not lines:
        return None
    if len(tools) > 128:
        raise ValueError("too many profile tools in one pack")
    for name, entry in tools.items():
        section(f"tools.{name}", entry)
    version = 2 if tools else 1
    return f"schema_version = {version}\n" + "\n".join(lines) + "\n"
