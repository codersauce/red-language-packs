import shutil
import tempfile
import tomllib
import unittest
from pathlib import Path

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
                self.assertEqual(data["schema_version"], 1)
                self.assertEqual({k: set(v) for k, v in data["languages"].items()}, expected)
                for values in data["languages"].values():
                    for entry in values.values():
                        self.assertIn(entry["method"], {"manual", "npm"})
                        self.assertTrue(entry["instructions"])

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
