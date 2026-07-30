#!/usr/bin/env python3
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

import yaml

SLIDE_ID = re.compile(r"<!--\s*slide-id:\s*([a-z0-9][a-z0-9-]*)\s*-->", re.I)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[2])
    args = parser.parse_args()
    root = args.root.resolve()
    errors: list[str] = []
    for module in sorted((root / "02-modules").glob("M[0-9][0-9]-*")):
        p = module / "06-presentation"
        required = ["README.md", "presentation.yaml", "slides.md", "speaker-notes.md", "assets"]
        for name in required:
            if not (p / name).exists():
                errors.append(f"{module.name}: missing {name}")
        if errors and not (p / "presentation.yaml").exists():
            continue
        manifest = yaml.safe_load((p / "presentation.yaml").read_text(encoding="utf-8")) or {}
        if manifest.get("module") != module.name[:3]:
            errors.append(f"{module.name}: manifest module mismatch")
        slides = (p / "slides.md").read_text(encoding="utf-8")
        ids = SLIDE_ID.findall(slides)
        if not ids:
            errors.append(f"{module.name}: no slide identifiers")
        duplicates = sorted({x for x in ids if ids.count(x) > 1})
        if duplicates:
            errors.append(f"{module.name}: duplicate slide IDs {duplicates}")
        notes = (p / "speaker-notes.md").read_text(encoding="utf-8")
        note_ids = [line[3:].strip() for line in notes.splitlines() if line.startswith("## ")]
        missing = sorted(set(note_ids) - set(ids))
        if missing:
            errors.append(f"{module.name}: notes reference missing slides {missing}")
        for match in re.finditer(r"!\[[^]]*\]\(([^)]+)\)", slides):
            target = match.group(1).split("#", 1)[0]
            if "://" not in target and not (p / target).exists():
                errors.append(f"{module.name}: missing asset {target}")
    for error in errors:
        print(f"ERROR: {error}")
    if errors:
        print(f"FAILED with {len(errors)} error(s)")
        return 1
    print("PASS: presentation validation completed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
