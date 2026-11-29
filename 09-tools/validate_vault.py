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

REQUIRED_SCENARIO_FILES = [
    "README.md",
    "scenario.yaml",
    "00-scenario-overview.md",
    "architecture/README.md",
    "student/README.md",
    "student/release-manifest.yaml",
    "cadre/README.md",
    "cadre/attack-paths/README.md",
    "cadre/injects/README.md",
    "cadre/supporting-elements/README.md",
    "cadre/interventions/README.md",
    "range-contract/README.md",
    "range-contract/range-contract.yaml",
    "assessment/README.md",
]

LEGACY_SCENARIO_FILES = {
    "01-cadre-control.md",
    "02-student-brief.md",
    "03-inject-map.md",
    "04-observation-checklist.md",
}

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
    "node_modules",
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

    scenario_dirs = sorted((root / "05-scenarios").glob("S[0-9][0-9]-*"))
    scenario_ids: dict[str, Path] = {}

    for scenario in scenario_dirs:
        scenario_id = scenario.name[:3]
        if scenario_id in scenario_ids:
            errors.append(f"duplicate scenario directory id {scenario_id}")
        scenario_ids[scenario_id] = scenario

        for relative_path in REQUIRED_SCENARIO_FILES:
            if not (scenario / relative_path).exists():
                errors.append(
                    f"{scenario.relative_to(root)} missing {relative_path}"
                )

        for legacy_name in sorted(LEGACY_SCENARIO_FILES):
            if (scenario / legacy_name).exists():
                errors.append(
                    f"{scenario.relative_to(root)} contains legacy scenario file {legacy_name}; "
                    "remove it after applying the Option-3 scenario overlay"
                )

        scenario_yaml_path = scenario / "scenario.yaml"
        release_manifest_path = scenario / "student" / "release-manifest.yaml"
        range_contract_path = scenario / "range-contract" / "range-contract.yaml"

        if scenario_yaml_path.exists():
            try:
                scenario_data = yaml.safe_load(
                    scenario_yaml_path.read_text(encoding="utf-8")
                ) or {}
            except yaml.YAMLError as exc:
                errors.append(f"{scenario_yaml_path.relative_to(root)}: invalid YAML: {exc}")
                scenario_data = {}

            if not isinstance(scenario_data, dict):
                errors.append(f"{scenario_yaml_path.relative_to(root)}: expected YAML mapping")
                scenario_data = {}

            if scenario_data.get("scenario_id") != scenario_id:
                errors.append(
                    f"{scenario_yaml_path.relative_to(root)}: scenario_id must be {scenario_id}"
                )

            syndicates = (scenario_data.get("syndicates") or {}).get("ids") or []
            if not isinstance(syndicates, list) or not syndicates:
                errors.append(
                    f"{scenario_yaml_path.relative_to(root)}: syndicates.ids must be a non-empty list"
                )

        if range_contract_path.exists():
            try:
                contract = yaml.safe_load(
                    range_contract_path.read_text(encoding="utf-8")
                ) or {}
            except yaml.YAMLError as exc:
                errors.append(f"{range_contract_path.relative_to(root)}: invalid YAML: {exc}")
                contract = {}

            if not isinstance(contract, dict):
                errors.append(f"{range_contract_path.relative_to(root)}: expected YAML mapping")
                contract = {}

            if contract.get("scenario_id") != scenario_id:
                errors.append(
                    f"{range_contract_path.relative_to(root)}: scenario_id must be {scenario_id}"
                )

            requirement_ids: set[str] = set()
            for requirement in contract.get("requirements") or []:
                if not isinstance(requirement, dict):
                    errors.append(
                        f"{range_contract_path.relative_to(root)}: requirement must be a mapping"
                    )
                    continue
                requirement_id = str(requirement.get("id", "")).strip()
                if not requirement_id.startswith(f"{scenario_id}-RC-"):
                    errors.append(
                        f"{range_contract_path.relative_to(root)}: invalid requirement id {requirement_id!r}"
                    )
                if requirement_id in requirement_ids:
                    errors.append(
                        f"{range_contract_path.relative_to(root)}: duplicate requirement id {requirement_id}"
                    )
                requirement_ids.add(requirement_id)

        if release_manifest_path.exists():
            try:
                release_manifest = yaml.safe_load(
                    release_manifest_path.read_text(encoding="utf-8")
                ) or {}
            except yaml.YAMLError as exc:
                errors.append(f"{release_manifest_path.relative_to(root)}: invalid YAML: {exc}")
                release_manifest = {}

            if not isinstance(release_manifest, dict):
                errors.append(f"{release_manifest_path.relative_to(root)}: expected YAML mapping")
                release_manifest = {}

            if release_manifest.get("scenario_id") != scenario_id:
                errors.append(
                    f"{release_manifest_path.relative_to(root)}: scenario_id must be {scenario_id}"
                )

            student_root = scenario / "student"
            release_ids: set[str] = set()
            for artifact in release_manifest.get("artifacts") or []:
                if not isinstance(artifact, dict):
                    errors.append(
                        f"{release_manifest_path.relative_to(root)}: artifact must be a mapping"
                    )
                    continue
                release_id = str(artifact.get("id", "")).strip()
                if not release_id.startswith(f"{scenario_id}-REL-"):
                    errors.append(
                        f"{release_manifest_path.relative_to(root)}: invalid release id {release_id!r}"
                    )
                if release_id in release_ids:
                    errors.append(
                        f"{release_manifest_path.relative_to(root)}: duplicate release id {release_id}"
                    )
                release_ids.add(release_id)

                values: list[str] = []
                if artifact.get("path"):
                    values.append(str(artifact.get("path")))
                values.extend(str(v) for v in (artifact.get("path_by_syndicate") or {}).values())
                for value in values:
                    source = student_root / value
                    if not source.is_file():
                        errors.append(
                            f"{release_manifest_path.relative_to(root)}: release source missing: {value}"
                        )
                        continue
                    try:
                        data = frontmatter(source) or {}
                    except ValueError as exc:
                        errors.append(f"{source.relative_to(root)}: {exc}")
                        continue
                    audience = data.get("audience") or []
                    if data.get("export") != "generated" or not ({"student", "shared"} & set(audience)):
                        errors.append(
                            f"{source.relative_to(root)}: scenario release source must be student/shared and export: generated"
                        )
                    if data.get("scenario") != scenario_id:
                        errors.append(
                            f"{source.relative_to(root)}: scenario metadata must be {scenario_id}"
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

        if relative.parts and relative.parts[0] == "05-scenarios":
            scenario_part = next(
                (part for part in relative.parts if re.fullmatch(r"S[0-9]{2}-.+", part)),
                None,
            )
            if scenario_part:
                scenario_id = scenario_part[:3]
                if data.get("scenario") and data.get("scenario") != scenario_id:
                    errors.append(
                        f"{relative}: scenario metadata {data.get('scenario')!r} does not match {scenario_id}"
                    )
                if data.get("export") == "include":
                    errors.append(
                        f"{relative}: scenario Markdown must not use export: include; "
                        "use export: generated for student release material or exclude for control content"
                    )
                if "student" in relative.parts and ({"student", "shared"} & set(audience)):
                    if data.get("export") != "generated":
                        errors.append(
                            f"{relative}: student-facing scenario material must use export: generated"
                        )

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
