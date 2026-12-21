"""Render optional tool metadata without extending the v1 plugin or catalog schemas."""

import base64
import json
import re
import tomllib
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


def render_tools(grammars: list[dict]) -> str | None:
    pins = tomllib.loads(PINS.read_text(encoding="utf-8"))
    lines = []
    for grammar in grammars:
        identifier = grammar["language"]["id"]
        for role in ("lsp", "formatter"):
            if tool := grammar.get(role):
                lines.extend(["", f"[languages.{identifier}.{role}]"])
                for key, value in recipe(tool, pins).items():
                    lines.append(f"{key} = {literal(value)}")
    if not lines:
        return None
    return "schema_version = 1\n" + "\n".join(lines) + "\n"
