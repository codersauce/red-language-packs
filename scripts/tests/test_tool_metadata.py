import shutil
import tempfile
import tomllib
import unittest
from pathlib import Path
from unittest.mock import patch

import arborium
import tool_metadata
import validate_pack


def read(path):
    return tomllib.loads(path.read_text(encoding="utf-8"))


def tools(name):
    return read(arborium.ROOT / "packs" / name / "red-tools.toml")["languages"][name]


class ToolMetadataTests(unittest.TestCase):
    def test_every_role_has_an_offer_or_instructions_without_changing_v1_contracts(self):
        for name in arborium.reviewed_languages():
            with self.subTest(pack=name):
                pack = arborium.ROOT / "packs" / name
                manifest = validate_pack.validate(pack)
                expected = {}
                for language, definition in manifest["languages"].items():
                    roles = {"lsp", "formatter"} & definition.keys()
                    if roles:
                        expected[language] = roles
                        for role in roles:
                            self.assertNotIn("install", definition[role])
                for need in read(pack / "catalog.toml")["requirements"]:
                    self.assertEqual(set(need), {"command", "purpose", "optional"})
                    self.assertTrue(need["optional"])

                path = pack / "red-tools.toml"
                if not expected:
                    self.assertFalse(path.exists())
                    continue
                data = read(path)
                self.assertEqual(data["schema_version"], 2 if "tools" in data else 1)
                self.assertEqual(set(data["languages"]), set(expected))
                for lang, roles in expected.items():
                    values = data["languages"][lang]
                    self.assertEqual(set(values) - {"default_profile", "profiles"}, roles)
                    for role in roles:
                        self.assertIn(values[role]["method"], {"manual", "npm"})
                        self.assertTrue(values[role]["instructions"])
                    if "profiles" in values:
                        primary = values["profiles"][values["default_profile"]]["primary"]
                        self.assertEqual(data["tools"][primary]["command"], manifest["languages"][lang]["lsp"]["command"])

    def test_shared_servers_and_formatter_plugins(self):
        for name in ["html", "json"]:
            self.assertEqual(tools(name)["lsp"], tools("css")["lsp"])
        for name, plugin in [("php", "@prettier/plugin-php"), ("svelte", "prettier-plugin-svelte")]:
            formatter = tools(name)["formatter"]
            self.assertEqual([p["package"] for p in formatter.pop("plugins")], [plugin])
            self.assertEqual(formatter, tools("css")["formatter"])

    def test_components_are_specific_to_the_role(self):
        self.assertEqual(tools("powershell")["lsp"]["components"], ["PowerShellEditorServices"])
        self.assertEqual(tools("powershell")["formatter"]["components"], ["PSScriptAnalyzer"])
        self.assertEqual(tools("c-sharp")["formatter"]["components"], ["CSharpier"])
        self.assertEqual(tools("swift")["formatter"]["components"], ["swift-format"])

    def test_rejects_incomplete_unsafe_or_mismatched_npm_sources(self):
        pins = read(tool_metadata.PINS)
        tool = {"command": "prettier", "install": "prettier"}
        for override in [
            {"command": "other"}, {"args": ["--plugin=../unreviewed"]}, {"install": "unknown"},
        ]:
            with self.subTest(override=override), self.assertRaises(ValueError):
                tool_metadata.recipe(tool | override, pins)
        pin = pins["npm"]["prettier"]
        for change in [{"version": "latest"}, {"integrity": "sha512-YQ=="}, {"script": "run"}]:
            with self.subTest(change=change), self.assertRaises(ValueError):
                tool_metadata.npm_pin("prettier", pin | change)

    def test_alternate_release_keeps_the_required_plugin(self):
        pins = read(tool_metadata.PINS)
        pin = pins["npm"]["prettier"]
        tool = {"command": "prettier", "args": ["--plugin=prettier-plugin-svelte"], "install": "prettier"}
        pin["releases"] = [{"version": "9.9.9", "integrity": pin["integrity"]}]
        result = tool_metadata.recipe(tool, pins)
        self.assertEqual(result["releases"][0]["plugins"], result["plugins"])
        self.assertEqual(result["releases"][0]["package"], result["package"])
        pin["releases"][0]["version"] = pin["version"]
        with self.assertRaisesRegex(ValueError, "duplicate version"):
            tool_metadata.recipe(tool, pins)

    def test_missing_or_outdated_sidecar_fails_release_validation(self):
        with tempfile.TemporaryDirectory() as temp:
            pack = Path(temp) / "html"
            shutil.copytree(arborium.ROOT / "packs" / "html", pack,
                            ignore=shutil.ignore_patterns("grammars"))
            path = pack / "red-tools.toml"
            path.unlink()
            with self.assertRaisesRegex(ValueError, "missing or stale"):
                validate_pack.validate(pack)
            path.write_text("schema_version = 2")
            with self.assertRaisesRegex(ValueError, "missing or stale"):
                validate_pack.validate(pack)


class ProfileTests(unittest.TestCase):
    def setUp(self):
        # Synthetic combinations exercise the schema without advertising
        # untested alternatives in a released pack.
        self.overlay = read(arborium.ROOT / "arborium/languages/html.toml")
        self.overlay["language"]["default_profile"] = "standard"
        self.overlay["profiles"] = {
            "standard": {"primary": "html", "formatter": "format"},
            "alternative": {"primary": "other", "companions": ["html"]},
        }
        self.overlay["tools"] = {
            "html": {"requires": ["shared"]},
            "other": {"command": "clangd", "install": "clangd", "requires": ["shared"], "optional": ["src"]},
            "shared": {"command": "gofmt", "install": "gofmt"},
            "src": {"method": "rustup-component", "component": "rust-src", "scope": "project-toolchain"},
        }

    def test_sync_and_validation_keep_v1_launch_and_pins_in_v2(self):
        with tempfile.TemporaryDirectory() as temp:
            pack = Path(temp) / "packs/html"
            shutil.copytree(arborium.ROOT / "packs/html", pack, ignore=shutil.ignore_patterns("grammars"))
            with patch.object(arborium, "ROOT", Path(temp)):
                arborium.sync_tools(self.overlay, check=False)
                arborium.sync_tools(self.overlay, check=True)
            with patch.object(validate_pack, "load_overlay", return_value=self.overlay):
                validate_pack.validate(pack)
            data = read(pack / "red-tools.toml")
            self.assertEqual(data["schema_version"], 2)
            lang = data["languages"]["html"]
            self.assertEqual(lang["profiles"]["alternative"]["companions"], ["html"])
            tools = data["tools"]
            self.assertEqual(tools["html"]["args"], self.overlay["lsp"]["args"])
            self.assertEqual(tools["format"]["integrity"], lang["formatter"]["integrity"])
            self.assertEqual(tools["html"]["requires"], tools["other"]["requires"])
            self.assertNotIn("install", tools["other"])
            self.assertEqual(tools["src"]["component"], "rust-src")
            self.assertNotIn("default_profile", read(pack / "red-plugin.toml")["languages"]["html"])

    def test_invalid_profiles_fail_before_release(self):
        for node, field, value in [
            ("html", "requires", ["missing"]),
            ("html", "command", "another-server"),
            ("shared", "optional", ["other"]),
            ("other", "optional", ["shared"]),
            ("other", "install", "unknown"),
            ("other", "script", "anything"),
            ("src", "component", "anything"),
        ]:
            with self.subTest(node=node, field=field):
                with patch.dict(self.overlay["tools"][node], {field: value}), self.assertRaises(ValueError):
                    tool_metadata.render_tools([self.overlay])
        with patch.dict(self.overlay["profiles"]["alternative"], {"companions": ["other"]}), self.assertRaises(ValueError):
            tool_metadata.render_tools([self.overlay])
        with patch.dict(self.overlay["language"], {"default_profile": "typo"}), self.assertRaises(ValueError):
            tool_metadata.render_tools([self.overlay])
