#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path

import yaml

WIKILINK = re.compile(r"\[\[([^\]|#]+)(?:#[^\]|]+)?(?:\|[^\]]+)?\]\]")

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


def load_yaml(path: Path) -> dict:
    with path.open(encoding="utf-8") as handle:
        value = yaml.safe_load(handle) or {}
    if not isinstance(value, dict):
        raise ValueError(f"Expected mapping in {path}")
    return value


def frontmatter(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        raise ValueError(f"Missing frontmatter: {path}")
    end = text.find("\n---\n", 4)
    if end < 0:
        raise ValueError(f"Unterminated frontmatter: {path}")
    value = yaml.safe_load(text[4:end]) or {}
    if not isinstance(value, dict):
        raise ValueError(f"Frontmatter is not a mapping: {path}")
    return value


def is_excluded_path(path: Path, root: Path) -> bool:
    relative = path.relative_to(root)
    return any(part in EXCLUDED_DIRECTORIES for part in relative.parts)


def repository_markdown_files(root: Path):
    for path in root.rglob("*.md"):
        if not is_excluded_path(path, root):
            yield path


def resolve_wikilink(root: Path, source_relative: Path, target: str) -> Path | None:
    target = target.strip().replace("\\", "/")
    if not target or target.startswith("#"):
        return None

    target_path = Path(target)
    if target_path.is_absolute():
        return None

    candidates: list[Path] = []
    if target.startswith("./") or target.startswith("../"):
        candidates.append((source_relative.parent / target_path).with_suffix(".md"))
        candidates.append(source_relative.parent / target_path)
    elif "/" in target:
        candidates.append(target_path.with_suffix(".md"))
        candidates.append(target_path)
        candidates.append((source_relative.parent / target_path).with_suffix(".md"))
    else:
        candidates.append((source_relative.parent / target_path).with_suffix(".md"))
        candidates.extend(
            path.relative_to(root)
            for path in repository_markdown_files(root)
            if path.name == target + ".md"
        )

    for candidate in candidates:
        normalized = Path(*[part for part in candidate.parts if part not in {"."}])
        try:
            full = (root / normalized).resolve()
            full.relative_to(root.resolve())
        except (ValueError, RuntimeError):
            continue
        if full.is_file() and not is_excluded_path(full, root):
            return full.relative_to(root)
    return None


def find_scenario_dir(root: Path, scenario_id: str) -> Path:
    matches = sorted((root / "05-scenarios").glob(f"{scenario_id}-*"))
    matches = [path for path in matches if path.is_dir()]
    if len(matches) != 1:
        raise RuntimeError(
            f"Expected exactly one directory for {scenario_id}; found {len(matches)}"
        )
    return matches[0]


def selected_artifacts(
    manifest: dict,
    syndicate: str,
    release_mode: str | None,
    artifact_id: str | None,
) -> list[dict]:
    artifacts = manifest.get("artifacts") or []
    if not isinstance(artifacts, list):
        raise ValueError("release-manifest artifacts must be a list")

    selected: list[dict] = []
    for artifact in artifacts:
        if not isinstance(artifact, dict) or not artifact.get("enabled", False):
            continue
        if artifact_id and artifact.get("id") != artifact_id:
            continue
        if release_mode and artifact.get("release_mode") != release_mode:
            continue

        scope = artifact.get("scope", "all")
        if scope == "syndicate":
            syndicates = {str(value).upper() for value in artifact.get("syndicates") or []}
            if syndicate not in syndicates and syndicate not in (artifact.get("path_by_syndicate") or {}):
                continue
        elif scope != "all":
            raise ValueError(f"Invalid scope for {artifact.get('id')}: {scope!r}")

        selected.append(artifact)

    if artifact_id and not selected:
        raise RuntimeError(f"No enabled release artifact selected for {artifact_id}")
    if release_mode and not selected:
        raise RuntimeError(f"No enabled artifacts selected for release mode {release_mode}")
    return selected


def artifact_source(student_root: Path, artifact: dict, syndicate: str) -> Path:
    if artifact.get("scope", "all") == "syndicate" and artifact.get("path_by_syndicate"):
        value = (artifact.get("path_by_syndicate") or {}).get(syndicate)
        if not value:
            raise RuntimeError(f"Artifact {artifact.get('id')} has no path for syndicate {syndicate}")
    else:
        value = artifact.get("path")
    if not value:
        raise RuntimeError(f"Artifact {artifact.get('id')} has no source path")

    source = (student_root / str(value)).resolve()
    try:
        source.relative_to(student_root.resolve())
    except ValueError as exc:
        raise RuntimeError(f"Artifact {artifact.get('id')} escapes student directory") from exc
    if not source.is_file():
        raise RuntimeError(f"Missing release artifact source: {source}")
    return source


def validate_source_metadata(source: Path, scenario_id: str, require_generated: bool) -> dict:
    data = frontmatter(source)
    audience = set(data.get("audience") or [])
    if not ({"student", "shared"} & audience):
        raise RuntimeError(f"Scenario release source is not student/shared: {source}")
    if require_generated and data.get("export") != "generated":
        raise RuntimeError(f"Scenario release source must use export: generated: {source}")
    if str(data.get("scenario")) != scenario_id:
        raise RuntimeError(f"Scenario release source has wrong scenario metadata: {source}")
    return data


def copy_source(root: Path, source: Path, output: Path) -> Path:
    relative = source.relative_to(root)
    destination = output / "markdown" / relative
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(source, destination)
    return relative


def validate_links(root: Path, copied: set[Path]) -> None:
    errors: list[str] = []
    for relative in copied:
        if relative.suffix.lower() != ".md":
            continue
        source = root / relative
        for target in WIKILINK.findall(source.read_text(encoding="utf-8")):
            resolved = resolve_wikilink(root, relative, target)
            if resolved is None:
                continue
            data = frontmatter(root / resolved)
            audience = set(data.get("audience") or [])
            export = data.get("export")

            # Generic student-package content may be referenced without being copied into the scenario bundle.
            if export == "include" and ({"student", "shared"} & audience):
                continue

            # Generated scenario content must be in this specific bundle.
            if export == "generated" and resolved in copied and ({"student", "shared"} & audience):
                continue

            errors.append(
                f"{relative} links to non-releasable or non-bundled note {resolved} "
                f"(audience={data.get('audience')}, export={export})"
            )

    if errors:
        raise RuntimeError("Scenario export contains unsafe/broken controlled links:\n" + "\n".join(errors))


def write_home(
    output: Path,
    scenario: dict,
    scenario_id: str,
    syndicate: str,
    release_label: str,
    selected: list[dict],
) -> Path:
    path = output / "markdown" / "README.md"
    ids = [str(item.get("id")) for item in selected]
    content = f"""---
id: {scenario_id}-SCENARIO-EXPORT-HOME
title: {scenario_id} Student Scenario Release
type: scenario-student-export-home
status: generated
version: \"{scenario.get('version', '0.0.0')}\"
owner: TCOD
audience: [student]
export: include
last_reviewed: {datetime.now(timezone.utc).date().isoformat()}
tags: [scenario-export, {scenario_id}]
scenario: {scenario_id}
---

# {scenario_id} Student Scenario Release

Scenario version: `{scenario.get('version', '0.0.0')}`  
Syndicate: `{syndicate}`  
Release selection: `{release_label}`

This package contains only the scenario material explicitly released by cadre for this action. It does not imply that any other scenario information is available.

Release artifacts: {', '.join(ids) if ids else 'none'}
"""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return Path("README.md")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Build a controlled student release bundle for one Phase 2 scenario."
    )
    parser.add_argument("--scenario", required=True, help="Scenario ID, for example S01")
    parser.add_argument("--syndicate", required=True, help="Syndicate ID, for example A")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--mode", help="Release mode, for example scenario-start")
    group.add_argument("--artifact", help="Specific enabled release artifact ID")
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parents[1],
    )
    args = parser.parse_args()

    root = args.root.resolve()
    scenario_id = args.scenario.upper()
    syndicate = args.syndicate.upper()

    try:
        scenario_dir = find_scenario_dir(root, scenario_id)
        scenario = load_yaml(scenario_dir / "scenario.yaml")
        if scenario.get("scenario_id") != scenario_id:
            raise RuntimeError("scenario.yaml ID does not match selected scenario")

        syndicates = {str(value).upper() for value in (scenario.get("syndicates") or {}).get("ids", [])}
        if syndicate not in syndicates:
            raise RuntimeError(f"Syndicate {syndicate} is not valid for {scenario_id}")

        config = load_yaml(root / "09-tools/scenario_export_config.yaml")
        allowed_modes = set((config.get("settings") or {}).get("allowed_release_modes") or [])
        if args.mode and args.mode not in allowed_modes:
            raise RuntimeError(f"Unsupported release mode: {args.mode}")

        manifest = load_yaml(scenario_dir / "student" / "release-manifest.yaml")
        if manifest.get("scenario_id") != scenario_id:
            raise RuntimeError("release-manifest scenario ID mismatch")

        selected = selected_artifacts(manifest, syndicate, args.mode, args.artifact)
        student_root = scenario_dir / "student"

        release_label = args.artifact or args.mode or "release"
        safe_label = re.sub(r"[^A-Za-z0-9._-]+", "-", release_label).strip("-")
        output_root = root / (config.get("settings") or {}).get("output_root", "dist/scenario-exports")
        output = output_root / scenario_id / syndicate / safe_label
        if output.exists():
            shutil.rmtree(output)
        output.mkdir(parents=True)

        copied: set[Path] = set()
        selected_manifest: list[dict] = []

        for artifact in selected:
            source = artifact_source(student_root, artifact, syndicate)
            validate_source_metadata(
                source,
                scenario_id,
                bool((config.get("settings") or {}).get("require_generated_export", True)),
            )
            copied.add(copy_source(root, source, output))

            for asset_value in artifact.get("assets") or []:
                asset = (student_root / str(asset_value)).resolve()
                try:
                    asset.relative_to(student_root.resolve())
                except ValueError as exc:
                    raise RuntimeError(f"Artifact {artifact.get('id')} asset escapes student directory") from exc
                if not asset.is_file():
                    raise RuntimeError(f"Missing release asset: {asset}")
                copied.add(copy_source(root, asset, output))

            selected_manifest.append(
                {
                    "id": artifact.get("id"),
                    "release_mode": artifact.get("release_mode"),
                    "scope": artifact.get("scope", "all"),
                    "condition": artifact.get("condition"),
                }
            )

        if (config.get("settings") or {}).get("fail_on_cadre_link", True):
            validate_links(root, copied)

        copied.add(write_home(output, scenario, scenario_id, syndicate, release_label, selected))

        manifest_out = {
            "scenario_id": scenario_id,
            "scenario_version": str(scenario.get("version", "0.0.0")),
            "syndicate": syndicate,
            "release_selection": release_label,
            "built_at": datetime.now(timezone.utc).isoformat(),
            "artifacts": selected_manifest,
            "files": sorted(str(value).replace("\\", "/") for value in copied),
            "delivery_note": "Generation establishes eligibility only; cadre control actual disclosure.",
        }
        (output / "export-manifest.json").write_text(
            json.dumps(manifest_out, indent=2), encoding="utf-8"
        )

        print(f"Scenario student release created: {output}")
        print(f"Selected artifacts: {len(selected)}")
        return 0
    except (OSError, ValueError, RuntimeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
