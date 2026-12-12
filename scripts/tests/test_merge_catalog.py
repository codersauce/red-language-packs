import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import merge_catalog


class MergeCatalogTests(unittest.TestCase):
    def test_next_release_retires_python_and_preserves_other_packs(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            base = root / "base.json"
            metadata = root / "go.json"
            output = root / "v1.json"
            swift = {"id": "swift-language", "version": "0.3.0"}
            go = {"id": "go-language", "version": "0.4.0"}
            previous = {
                "schema_version": 1,
                "packages": [swift, {"id": "python-language", "version": "0.3.0"}],
            }
            base.write_text(json.dumps(previous))
            metadata.write_text(json.dumps(go))
            argv = [
                "merge_catalog.py",
                "--base", str(base),
                "--metadata", str(metadata),
                "--output", str(output),
            ]
            with patch("sys.argv", argv), patch("builtins.print"):
                self.assertEqual(merge_catalog.main(), 0)

            self.assertEqual(
                json.loads(output.read_text()),
                {"schema_version": 1, "packages": [go, swift]},
            )
            self.assertEqual(json.loads(base.read_text()), previous)


if __name__ == "__main__":
    unittest.main()
