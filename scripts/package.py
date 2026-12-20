"""Build the distributable Codex plugin ZIP from source."""
import json
import sys
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugin"


def package(destination):
    manifest = PLUGIN / ".codex-plugin/plugin.json"
    paths = [manifest]
    for directory, pattern in (
        ("assets", "*"),
        ("scripts", "*.py"),
        ("skills", "*/SKILL.md"),
        ("skills", "*/agents/openai.yaml"),
    ):
        paths.extend(sorted((PLUGIN / directory).glob(pattern)))
    if any(path.is_symlink() or not path.is_file() for path in paths):
        raise ValueError("Plugin package entries must be regular files")
    interface = json.loads(manifest.read_text())["interface"]
    for icon in (interface["logo"], interface["composerIcon"]):
        if PLUGIN / icon not in paths:
            raise ValueError(f"Missing packaged icon: {icon}")
    destination.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(destination, "w", ZIP_DEFLATED) as archive:
        for path in paths:
            archive.write(path, path.relative_to(PLUGIN))
    with ZipFile(destination) as archive:
        if archive.testzip():
            raise ValueError("Generated ZIP failed integrity checks")


if __name__ == "__main__":
    package(Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "dist/iris-queue.zip")
