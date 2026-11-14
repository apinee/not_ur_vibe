#!/usr/bin/env python3
"""Validate and zip the standalone skills in marketplace-skills/ for upload.

Each skill folder becomes dist/skills/<name>.zip with the folder at the zip root,
the layout skill marketplaces and `~/.claude/skills/` installs expect.
"""

import argparse
import json
from pathlib import Path
import re
import sys
import zipfile

ROOT = Path(__file__).resolve().parents[1]
SKILLS_DIR = ROOT / "marketplace-skills"
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
LINK_RE = re.compile(r"\]\(([^)#\s]+)")
SKIP = {"__pycache__", ".DS_Store"}


def parse_frontmatter(text: str) -> dict:
    """Read the top-level scalar keys of a SKILL.md YAML frontmatter block."""
    if not text.startswith("---\n"):
        raise ValueError("missing frontmatter")
    end = text.find("\n---", 4)
    if end == -1:
        raise ValueError("unterminated frontmatter")
    fields = {}
    for line in text[4:end].splitlines():
        if line and not line.startswith((" ", "\t")) and ":" in line:
            key, value = line.split(":", 1)
            fields[key.strip()] = value.strip()
    return fields


def validate_skill(folder: Path) -> list:
    """Return a list of problems; empty means the skill is publishable."""
    problems = []
    skill_md = folder / "SKILL.md"
    if not skill_md.is_file():
        return [f"{folder.name}: SKILL.md missing"]

    text = skill_md.read_text(encoding="utf-8")
    try:
        meta = parse_frontmatter(text)
    except ValueError as err:
        return [f"{folder.name}: {err}"]

    name = meta.get("name", "")
    if name != folder.name:
        problems.append(f"{folder.name}: name '{name}' must match folder name")
    if not NAME_RE.match(name) or len(name) > 64:
        problems.append(f"{folder.name}: name must be lowercase-hyphenated, <= 64 chars")
    description = meta.get("description", "")
    if not description or len(description) > 1024:
        problems.append(f"{folder.name}: description must be 1-1024 chars")

    # Every link must resolve to a file inside the skill folder.
    root = folder.resolve()
    for md in folder.rglob("*.md"):
        for target in LINK_RE.findall(md.read_text(encoding="utf-8")):
            if "://" in target:
                continue
            resolved = (md.parent / target).resolve()
            if root not in resolved.parents or not resolved.is_file():
                problems.append(f"{folder.name}: {md.relative_to(folder)} links outside skill or to missing file: {target}")

    for path in folder.rglob("*"):
        if path.is_symlink():
            problems.append(f"{folder.name}: symlinks are not allowed ({path.relative_to(folder)})")
    return problems


def discover() -> list:
    return sorted(p for p in SKILLS_DIR.iterdir() if p.is_dir() and not p.name.startswith("."))


def package(folder: Path, out_dir: Path) -> Path:
    out_dir.mkdir(parents=True, exist_ok=True)
    archive = out_dir / f"{folder.name}.zip"
    with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED) as zf:
        for path in sorted(folder.rglob("*")):
            if path.is_file() and not SKIP.intersection(path.parts) and path.suffix != ".pyc":
                zf.write(path, Path(folder.name) / path.relative_to(folder))
    return archive


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Validate only; do not write zips")
    parser.add_argument("--out", default=str(ROOT / "dist" / "skills"), help="Output directory")
    args = parser.parse_args()

    folders = discover()
    problems = [p for f in folders for p in validate_skill(f)]
    if problems:
        print(json.dumps({"status": "invalid", "problems": problems}, indent=2), file=sys.stderr)
        return 1

    result = {"status": "valid", "skills": [f.name for f in folders]}
    if not args.check:
        result["archives"] = [str(package(f, Path(args.out))) for f in folders]
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
