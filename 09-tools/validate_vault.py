#!/usr/bin/env python3
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

import yaml

REQUIRED_TOP = [
    "00-course", "01-program", "02-modules", "03-labs", "04-assessments",
    "05-scenarios", "06-resources", "07-reviews", "08-templates", "09-tools",
    "99-archive", ".obsidian",
]
REQUIRED_MODULE_FILES = [
    "00-module-overview.md", "01-instructor-guide.md", "02-student-notes.md",
    "03-lab-integration.md", "04-instructor-checks.md", "05-references.md",
    "06-presentation/README.md", "06-presentation/presentation.yaml",
    "06-presentation/slides.md", "06-presentation/speaker-notes.md",
]
REQUIRED_FIELDS = {"id", "title", "type", "status", "version", "owner", "audience", "export", "last_reviewed", "tags"}
STATUS = {"draft", "in-review", "validated", "deprecated", "archived"}
EXPORT = {"include", "exclude", "generated"}
AUDIENCE = {"cadre", "student", "shared", "range-reference"}


def frontmatter(path: Path) -> dict | None:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---\n", 4)
    if end < 0:
        return None
    try:
        value = yaml.safe_load(text[4:end]) or {}
    except yaml.YAMLError as exc:
        raise ValueError(f"invalid YAML: {exc}") from exc
    return value if isinstance(value, dict) else None


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    root = args.root.resolve()
    errors: list[str] = []
    warnings: list[str] = []
    ids: dict[str, Path] = {}

    for name in REQUIRED_TOP:
        if not (root / name).exists():
            errors.append(f"missing top-level path: {name}")

    module_dirs = sorted((root / "02-modules").glob("M[0-9][0-9]-*"))
    expected = {f"M{i:02d}" for i in range(15)}
    actual = {p.name[:3] for p in module_dirs}
    for mid in sorted(expected - actual):
        errors.append(f"missing module directory: {mid}")
    for module in module_dirs:
        for rel in REQUIRED_MODULE_FILES:
            if not (module / rel).exists():
                errors.append(f"{module.relative_to(root)} missing {rel}")

    for path in root.rglob("*.md"):
        if "08-templates" in path.parts or "dist" in path.parts or path.name == "slides.md":
            continue
        try:
            data = frontmatter(path)
        except ValueError as exc:
            errors.append(f"{path.relative_to(root)}: {exc}")
            continue
        if data is None:
            errors.append(f"{path.relative_to(root)}: missing YAML frontmatter")
            continue
        missing = REQUIRED_FIELDS - set(data)
        if missing:
            errors.append(f"{path.relative_to(root)}: missing fields {sorted(missing)}")
        doc_id = str(data.get("id", "")).strip()
        if doc_id:
            if doc_id in ids:
                errors.append(f"duplicate id {doc_id}: {ids[doc_id].relative_to(root)} and {path.relative_to(root)}")
            ids[doc_id] = path
        if data.get("status") not in STATUS:
            errors.append(f"{path.relative_to(root)}: invalid status {data.get('status')!r}")
        if data.get("export") not in EXPORT:
            errors.append(f"{path.relative_to(root)}: invalid export {data.get('export')!r}")
        aud = data.get("audience")
        if not isinstance(aud, list) or not set(aud).issubset(AUDIENCE):
            errors.append(f"{path.relative_to(root)}: invalid audience {aud!r}")
        if data.get("status") == "validated":
            for field in ("reviewers", "approved_by", "release_date"):
                if not data.get(field):
                    errors.append(f"{path.relative_to(root)}: validated content missing {field}")

    module_ids: dict[str, Path] = {}
    for path in module_dirs:
        data = frontmatter(path / "00-module-overview.md") or {}
        mid = str(data.get("module", ""))
        if not re.fullmatch(r"M\d{2}", mid):
            errors.append(f"{path.name}: invalid module id {mid!r}")
        elif mid in module_ids:
            errors.append(f"duplicate module id {mid}")
        module_ids[mid] = path

    print(f"Validated root: {root}")
    print(f"Markdown files checked: {sum(1 for _ in root.rglob('*.md'))}")
    print(f"Unique document IDs: {len(ids)}")
    for warning in warnings:
        print(f"WARNING: {warning}")
    for error in errors:
        print(f"ERROR: {error}")
    if errors:
        print(f"FAILED with {len(errors)} error(s)")
        return 1
    print("PASS: structure and metadata validation completed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
