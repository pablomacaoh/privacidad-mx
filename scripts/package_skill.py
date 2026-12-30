#!/usr/bin/env python3
"""Validate and package skills/privacidad-mx into a distributable .skill archive."""

from __future__ import annotations

import argparse
from pathlib import Path
import re
import shutil
import sys
import zipfile

ROOT = Path(__file__).resolve().parent.parent
SKILL_DIR = ROOT / "skills" / "privacidad-mx"
DIST_DIR = ROOT / "dist"


def parse_frontmatter(text: str) -> tuple[dict[str, str], str]:
    match = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.DOTALL)
    if not match:
        raise ValueError("SKILL.md must begin with valid YAML frontmatter delimited by ---")
    raw_fm, body = match.group(1), match.group(2)
    meta: dict[str, str] = {}
    for line in raw_fm.splitlines():
        if ":" in line:
            key, value = line.split(":", 1)
            meta[key.strip()] = value.strip().strip('"').strip("'")
    return meta, body


def sync_runtime_assets() -> None:
    """Copy deterministic helper scripts and compiled catalog into skills/privacidad-mx."""
    scripts_dst = SKILL_DIR / "scripts"
    scripts_dst.mkdir(parents=True, exist_ok=True)
    for script_name in ("plazos_arco.py", "watermarker_ine.py"):
        shutil.copy2(ROOT / "scripts" / script_name, scripts_dst / script_name)

    compiled_catalog = ROOT / "catalog" / "catalog.json"
    if compiled_catalog.exists():
        shutil.copy2(compiled_catalog, SKILL_DIR / "catalog.json")


def validate_skill(skill_dir: Path) -> None:
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.exists():
        raise ValueError(f"Missing {skill_md}")

    content = skill_md.read_text(encoding="utf-8")
    meta, body = parse_frontmatter(content)

    for required in ("name", "description"):
        if not meta.get(required):
            raise ValueError(f"SKILL.md frontmatter missing required field: {required}")

    if not re.match(r"^[a-z0-9-]+$", meta["name"]):
        raise ValueError(f"Invalid skill name: {meta['name']}")

    word_count = len(body.split())
    if word_count > 3500:
        raise ValueError(f"SKILL.md body too long ({word_count} words); move details into references/")

    # Check every referenced file under references/ or scripts/ exists
    for ref in re.findall(r"`((?:references|scripts)/[a-zA-Z0-9._-]+)`", body):
        target = skill_dir / ref
        if not target.exists():
            raise ValueError(f"SKILL.md references missing file: {ref}")

    catalog_file = skill_dir / "catalog.json"
    if not catalog_file.exists():
        raise ValueError("Missing catalog.json inside skill directory. Run scripts/build_catalog.py first.")


def build_archive(skill_dir: Path, out_path: Path) -> Path:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(out_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for file_path in sorted(skill_dir.rglob("*")):
            if file_path.is_dir() or "__pycache__" in file_path.parts or file_path.name == ".DS_Store":
                continue
            arcname = Path(skill_dir.name) / file_path.relative_to(skill_dir)
            zf.write(file_path, arcname.as_posix())
    return out_path


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate and package privacidad-mx skill.")
    parser.add_argument(
        "--validate-only",
        action="store_true",
        help="Validate skill structure without creating a zip archive.",
    )
    args = parser.parse_args(argv)

    if not args.validate_only:
        sync_runtime_assets()

    validate_skill(SKILL_DIR)
    if args.validate_only:
        print("Skill validation passed.")
        return 0

    archive = build_archive(SKILL_DIR, DIST_DIR / "privacidad-mx.skill")
    print(f"Packaged skill archive: {archive}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
