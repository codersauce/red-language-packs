"""Check each npm distribution in the generated offers without installing it."""

import base64
import hashlib
import json
import subprocess
import tarfile
import tempfile
import tomllib
from pathlib import Path

from tool_metadata import PINS, npm_pin


def verify(path: Path, pin: dict, commands: list[str]) -> None:
    with path.open("rb") as file:
        digest = hashlib.file_digest(file, "sha512").digest()
    if "sha512-" + base64.b64encode(digest).decode("ascii") != pin["integrity"]:
        raise ValueError(f"{pin['package']} checksum mismatch")
    with tarfile.open(path, "r:gz") as archive:
        manifest = archive.getmember("package/package.json")
        if not manifest.isfile() or manifest.size > 1024 * 1024:
            raise ValueError("invalid npm package manifest")
        with archive.extractfile(manifest) as stream:
            data = json.load(stream)
        if (data["name"], data["version"]) != (pin["package"], pin["version"]):
            raise ValueError(f"unexpected npm package identity in {path}")
        # These recipes currently offer the same package on all four runners.
        if data.get("os") or data.get("cpu"):
            raise ValueError(f"{pin['package']} requires a platform-specific offer")
        bins = data.get("bin", {})
        if isinstance(bins, str):
            bins = {pin["package"].split("/")[-1]: bins}
        for command in commands:
            entry = "package/" + bins[command].removeprefix("./")
            if not archive.getmember(entry).isfile():
                raise ValueError(f"{pin['package']} is missing {command}")


def main() -> None:
    pins = tomllib.loads(PINS.read_text(encoding="utf-8"))["npm"]
    for package, entry in pins.items():
        for release in [entry, *entry.get("releases", [])]:
            pin = npm_pin(package, release)
            source = f"{package}@{pin['version']}"
            with tempfile.TemporaryDirectory() as tmp:
                # npm pack downloads the registry tarball. Do not run any
                # lifecycle script or import code from the package.
                subprocess.run(
                    ["npm", "pack", "--ignore-scripts", "--silent", source],
                    cwd=tmp, check=True, timeout=120,
                )
                path, = Path(tmp).glob("*.tgz")
                verify(path, pin, entry.get("commands", []))
            print(f"Verified {source}")


if __name__ == "__main__":
    main()
