#!/usr/bin/env python3
"""Build full portable plugin and two self-contained ChatGPT test archives."""
from pathlib import Path
import json
import zipfile

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugins" / "temu-kr-listing-skill"

def build(output, entries):
    with zipfile.ZipFile(output, "w", zipfile.ZIP_DEFLATED) as z:
        for source, target in entries:
            z.write(source, target)
    with zipfile.ZipFile(output) as z:
        assert z.testzip() is None
        assert set(z.namelist()) == {str(target) for _, target in entries}
    print(output)

def main():
    manifest = json.loads((PLUGIN / "plugin.json").read_text(encoding="utf-8"))
    name, version = manifest["name"], manifest["version"]
    dist = ROOT / "dist"
    dist.mkdir(exist_ok=True)
    skill = PLUGIN / "skills" / name / "SKILL.md"
    all_files = [(p, Path(name) / p.relative_to(PLUGIN)) for p in sorted(PLUGIN.rglob("*"))
        if p.is_file() and not p.is_symlink()
        and not any(part.startswith(".") or part == "__pycache__" for part in p.relative_to(PLUGIN).parts)
        and p.suffix != ".pyc"]
    build(dist / f"{name}-{version}.zip", all_files)
    build(dist / f"{name}-chatgpt-plugin-{version}.zip", [
        (PLUGIN / "plugin.json", Path(name) / "plugin.json"),
        (skill, Path(name) / "skills" / name / "SKILL.md")])
    build(dist / f"{name}-standalone-{version}.zip", [(skill, Path(name) / "SKILL.md")])

if __name__ == "__main__":
    main()
