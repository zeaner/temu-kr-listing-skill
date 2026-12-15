#!/usr/bin/env python3
"""Build a versioned portable plugin ZIP; standard library only."""
from pathlib import Path
import json
import zipfile

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugins" / "temu-kr-listing-skill"

def main():
    manifest = json.loads((PLUGIN / "plugin.json").read_text(encoding="utf-8"))
    name, version = manifest["name"], manifest["version"]
    dist = ROOT / "dist"
    dist.mkdir(exist_ok=True)
    output = dist / f"{name}-{version}.zip"
    with zipfile.ZipFile(output, "w", zipfile.ZIP_DEFLATED) as z:
        for p in sorted(PLUGIN.rglob("*")):
            if p.is_symlink() or not p.is_file() or any(part.startswith(".") or part == "__pycache__" for part in p.relative_to(PLUGIN).parts):
                continue
            if p.suffix == ".pyc":
                continue
            z.write(p, Path(name) / p.relative_to(PLUGIN))
    with zipfile.ZipFile(output) as z:
        if z.testzip() is not None:
            raise RuntimeError("Invalid ZIP")
        assert f"{name}/plugin.json" in z.namelist()
        assert f"{name}/skills/{name}/SKILL.md" in z.namelist()
    print(output)

if __name__ == "__main__":
    main()
