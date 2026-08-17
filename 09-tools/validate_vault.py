#!/usr/bin/env python3
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

import yaml

REQUIRED_TOP = [
    "00-course",
    "01-program",
    "02-modules",
    "03-labs",
    "04-assessments",
    "05-scenarios",
    "06-resources",
    "07-reviews",
    "08-templates",
    "09-tools",
    "99-archive",
    ".obsidian",
]

REQUIRED_MODULE_FILES = [
    "00-module-overview.md",
    "01-instructor-guide.md",
    "02-student-notes.md",
    "03-lab-integration.md",
    "04-instructor-checks.md",
    "05-references.md",
    "06-presentation/README.md",
    "06-presentation/presentation.yaml",
    "06-presentation/slides.md",
    "06-presentation/speaker-notes.md",
]

REQUIRED_EXTENSION_FILES = [
    "00-extension-overview.md",
    "01-student-quickstart.md",
    "02-cadre-guide.md",
    "03-validation-checklist.md",
    "assets/README.md",
    "scripts/README.md",
]

REQUIRED_FIELDS = {
    "id",
    "title",
    "type",
    "status",
    "version",
    "owner",
    "audience",
    "export",
    "last_reviewed",
    "tags",
}

STATUS = {"draft", "in-review", "validated", "deprecated", "archived"}
EXPORT = {"include", "exclude", "generated"}
AUDIENCE = {"cadre", "student", "shared", "range-reference"}

EXCLUDED_DIRECTORIES = {
    ".git",
    ".venv",
    "venv",
    "env",
    ".cache",
    "__pycache__",
    "dist",
    "build",
}


def is_excluded_path(path: Path, root: Path) -> bool:
    relative = path.relative_to(root)
    return any(part in EXCLUDED_DIRECTORIES for part in relative.parts)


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
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parents[1],
    )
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
    actual = {path.name[:3] for path in module_dirs}

    for module_id in sorted(expected - actual):
        errors.append(f"missing module directory: {module_id}")

    for module in module_dirs:
        for relative_path in REQUIRED_MODULE_FILES:
            if not (module / relative_path).exists():
                errors.append(
                    f"{module.relative_to(root)} missing {relative_path}"
                )

    extension_root = root / "06-resources" / "course-extensions"
    if extension_root.exists():
        for extension in sorted(extension_root.glob("EXT-[0-9][0-9][0-9]-*")):
            for relative_path in REQUIRED_EXTENSION_FILES:
                if not (extension / relative_path).exists():
                    errors.append(
                        f"{extension.relative_to(root)} missing {relative_path}"
                    )

    markdown_files = [
        path
        for path in root.rglob("*.md")
        if not is_excluded_path(path, root)
    ]

    for path in markdown_files:
        if "08-templates" in path.parts or path.name == "slides.md":
            continue

        try:
            data = frontmatter(path)
        except ValueError as exc:
            errors.append(f"{path.relative_to(root)}: {exc}")
            continue

        if data is None:
            errors.append(
                f"{path.relative_to(root)}: missing YAML frontmatter"
            )
            continue

        missing = REQUIRED_FIELDS - set(data)
        if missing:
            errors.append(
                f"{path.relative_to(root)}: missing fields {sorted(missing)}"
            )

        document_id = str(data.get("id", "")).strip()
        if document_id:
            if document_id in ids:
                errors.append(
                    f"duplicate id {document_id}: "
                    f"{ids[document_id].relative_to(root)} and "
                    f"{path.relative_to(root)}"
                )
            ids[document_id] = path

        if data.get("status") not in STATUS:
            errors.append(
                f"{path.relative_to(root)}: "
                f"invalid status {data.get('status')!r}"
            )

        if data.get("export") not in EXPORT:
            errors.append(
                f"{path.relative_to(root)}: "
                f"invalid export {data.get('export')!r}"
            )

        audience = data.get("audience")
        if (
            not isinstance(audience, list)
            or not set(audience).issubset(AUDIENCE)
        ):
            errors.append(
                f"{path.relative_to(root)}: invalid audience {audience!r}"
            )

        if data.get("status") == "validated":
            for field in ("reviewers", "approved_by", "release_date"):
                if not data.get(field):
                    errors.append(
                        f"{path.relative_to(root)}: "
                        f"validated content missing {field}"
                    )

        relative = path.relative_to(root)
        if (
            len(relative.parts) >= 3
            and relative.parts[0] == "06-resources"
            and relative.parts[1] == "course-extensions"
        ):
            extension_part = relative.parts[2]
            if re.fullmatch(r"EXT-[0-9]{3}-.+", extension_part):
                student_allowed = (
                    relative.name == "01-student-quickstart.md"
                    or "approved-student-assets" in relative.parts
                )
                if student_allowed:
                    if data.get("export") != "include" or "student" not in audience:
                        errors.append(
                            f"{relative}: student extension content must export "
                            "with audience including student"
                        )
                elif data.get("export") != "exclude":
                    errors.append(
                        f"{relative}: non-student extension content must be export: exclude"
                    )

    module_ids: dict[str, Path] = {}

    for module_path in module_dirs:
        data = frontmatter(module_path / "00-module-overview.md") or {}
        module_id = str(data.get("module", ""))

        if not re.fullmatch(r"M\d{2}", module_id):
            errors.append(
                f"{module_path.name}: invalid module id {module_id!r}"
            )
        elif module_id in module_ids:
            errors.append(f"duplicate module id {module_id}")

        module_ids[module_id] = module_path

    print(f"Validated root: {root}")
    print(f"Markdown files checked: {len(markdown_files)}")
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
