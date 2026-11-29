#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

import yaml

from build_student_vault import build_student_vault, check_plugin

WIKILINK = re.compile(r"\[\[([^\]|#]+)(?:#[^\]|]+)?(?:\|[^\]]+)?\]\]")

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


def repository_markdown_files(root: Path):
    for path in root.rglob("*.md"):
        if not is_excluded_path(path, root):
            yield path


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


def is_student_include(data: dict) -> bool:
    audience = set(data.get("audience") or [])
    return (
        data.get("export") == "include"
        and bool({"student", "shared"} & audience)
    )


def collect_included_markdown(
    root: Path,
    excluded_modules: set[str],
) -> dict[Path, dict]:
    included: dict[Path, dict] = {}

    for source in repository_markdown_files(root):
        relative = source.relative_to(root)

        if source.name == "slides.md":
            continue

        if relative.parts[0] in {
            "05-scenarios",  # Scenario material is generated separately and never enters the generic export.
            "08-templates",
            "09-tools",
            "07-reviews",
            "99-archive",
            ".obsidian",
        }:
            continue

        if excluded_modules and any(
            part[:3] in excluded_modules
            for part in relative.parts
            if re.fullmatch(r"M\d{2}-.+", part)
        ):
            continue

        data = frontmatter(source)

        if is_student_include(data):
            included[relative] = data

    return included


def resolve_wikilink(
    root: Path,
    source_relative: Path,
    target: str,
) -> Path | None:
    target = target.strip().replace("\\", "/")

    if not target or target.startswith("#"):
        return None

    target_path = Path(target)
    candidates: list[Path] = []

    if target_path.is_absolute():
        return None

    if target.startswith("./") or target.startswith("../"):
        candidates.append(
            (source_relative.parent / target_path).with_suffix(".md")
        )
        candidates.append(source_relative.parent / target_path)

    elif "/" in target:
        candidates.append(target_path.with_suffix(".md"))
        candidates.append(target_path)
        candidates.append(
            (source_relative.parent / target_path).with_suffix(".md")
        )

    else:
        candidates.append(
            (source_relative.parent / target_path).with_suffix(".md")
        )
        candidates.extend(
            path.relative_to(root)
            for path in repository_markdown_files(root)
            if path.name == target + ".md"
        )

    for candidate in candidates:
        normalized = Path(
            *[part for part in candidate.parts if part not in {"."}]
        )

        try:
            full = (root / normalized).resolve()
            full.relative_to(root.resolve())
        except (ValueError, RuntimeError):
            continue

        if full.is_file() and not is_excluded_path(full, root):
            return full.relative_to(root)

    return None


def validate_student_links(
    root: Path,
    included: dict[Path, dict],
) -> None:
    errors: list[str] = []

    for relative in included:
        source = root / relative

        for target in WIKILINK.findall(
            source.read_text(encoding="utf-8")
        ):
            resolved = resolve_wikilink(root, relative, target)

            if resolved is None:
                continue

            if resolved not in included:
                try:
                    data = frontmatter(root / resolved)
                except ValueError:
                    data = {}

                errors.append(
                    f"{relative} links to non-exported note {resolved} "
                    f"(audience={data.get('audience')}, "
                    f"export={data.get('export')})"
                )

    if errors:
        raise RuntimeError(
            "Student export contains cadre or excluded links:\n"
            + "\n".join(errors)
        )


def copy_included_markdown(
    root: Path,
    output: Path,
    included: dict[Path, dict],
) -> list[Path]:
    copied: list[Path] = []

    for relative in sorted(included):
        destination = output / "markdown" / relative
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(root / relative, destination)
        copied.append(relative)

    return copied


def copy_lab_manifest_assets(root: Path, output: Path) -> list[Path]:
    manifest = load_yaml(root / "03-labs/lab-export-manifest.yaml")
    copied: list[Path] = []
    patterns: list[str] = []

    for lab in (manifest.get("labs") or {}).values():
        patterns.extend(lab.get("include") or [])

    patterns.extend(
        (manifest.get("shared") or {}).get("include") or []
    )

    for pattern in patterns:
        for source in (root / "03-labs").glob(pattern):
            if not source.is_file() or source.suffix.lower() == ".md":
                continue

            relative = source.relative_to(root)
            destination = output / "markdown" / relative
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source, destination)
            copied.append(relative)

    return copied


def copy_course_extension_assets(root: Path, output: Path) -> list[Path]:
    copied: list[Path] = []
    extension_root = root / "06-resources" / "course-extensions"

    if not extension_root.exists():
        return copied

    for source in extension_root.glob(
        "*/assets/approved-student-assets/**/*"
    ):
        if not source.is_file() or source.suffix.lower() == ".md":
            continue

        relative = source.relative_to(root)
        destination = output / "markdown" / relative
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, destination)
        copied.append(relative)

    return copied


def copy_approved_module_assets(root: Path, output: Path, included: dict[Path, dict], config: dict, formats: set[str]) -> list[Path]:
    """Copy only explicitly approved assets attached to an included student note."""
    copied = []
    for note, assets in config.get("student_note_assets", {}).items():
        note_path = Path(note)
        if note_path not in included:
            continue
        for asset in assets:
            relative = note_path.parent / asset
            source = root / relative
            if not source.resolve().is_relative_to((root / note_path.parent).resolve()) or not source.is_file() or source.is_symlink() or source.suffix.lower() != ".svg":
                raise RuntimeError(f"Missing or invalid approved student SVG: {relative}")
            for fmt in ("markdown", "html"):
                if fmt not in formats and fmt != "markdown":
                    continue
                destination = output / fmt / relative
                destination.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(source, destination)
            copied.append(relative)
    return copied


def write_student_home(
    output: Path,
    profile: str,
    repository_metadata: dict,
) -> Path:
    relative = Path("README.md")
    course_title = str(
        repository_metadata.get("course_title") or "CODEC Advanced"
    )
    course_version = str(
        repository_metadata.get("version") or "0.0.0"
    )
    owner = str(repository_metadata.get("owner") or "TCOD")

    content = f"""---
id: STUDENT-EXPORT-HOME
title: {course_title} Student Package
type: student-export-home
status: generated
version: "{course_version}"
owner: {owner}
audience: [student]
export: include
last_reviewed: {datetime.now(timezone.utc).date().isoformat()}
tags: [student-export]
---

# {course_title} Student Package

Course version: `{course_version}`
Export profile: `{profile}`

## Start Here

- [[00-course/course-overview|Course overview]]
- [[01-program/program-overview|Program overview]]
- [[00-course/student-requirements|Student requirements]]
- [[00-course/course-policies|Course policies]]
- [[06-resources/student-handbook/README|Student handbook]]
- [[04-assessments/reporting/lightweight-evidence-report|Lightweight evidence report]]

## Optional Course Extensions

- [[06-resources/course-extensions/EXT-001-croc/01-student-quickstart|EXT-001 — croc Student Quickstart]]
- [[06-resources/course-extensions/EXT-002-wormhole/01-student-quickstart|EXT-002 — Magic Wormhole Student Quickstart]]
- [[06-resources/course-extensions/EXT-003-dns-exfil/01-student-quickstart|EXT-003 — DNS Exfiltration Student Quickstart]]
- [[06-resources/course-extensions/EXT-004-building-custom-wordlists/01-student-quickstart|EXT-004 — Building Custom Wordlists Student Quickstart]]
- [[06-resources/course-extensions/EXT-005-password-spraying/01-student-quickstart|EXT-005 — Password Spraying Student Quickstart]]
- [[06-resources/course-extensions/EXT-006-windows-tooling/01-student-quickstart|EXT-006 — Windows Tooling Student Quickstart]]
- [[06-resources/course-extensions/EXT-007-inveigh/01-student-quickstart|EXT-007 — Inveigh Student Quickstart]]
- [[06-resources/course-extensions/EXT-008-local-enum-and-share-discovery/01-student-quickstart|EXT-008 — Local Enumeration and Share Discovery Student Quickstart]]
- [[06-resources/course-extensions/EXT-009-ad-graph-and-powershell/01-student-quickstart|EXT-009 — AD Graph and PowerShell Student Quickstart]]
- [[06-resources/course-extensions/EXT-010-ghostpack-toolset/01-student-quickstart|EXT-010 — GhostPack Toolset Student Quickstart]]
- [[06-resources/course-extensions/EXT-011-living-off-the-land-windows-native/01-student-quickstart|EXT-011 — Living-off-the-Land Windows Native Student Quickstart]]

Use only the targets, credentials, and activities assigned by the instructor.
"""

    path = output / "markdown" / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")

    return relative


# A Unicode-capable engine is required for mathematical symbols, Slovak text,
# and technical code blocks. Use explicit fonts rather than platform defaults.
PDF_ENGINE = "xelatex"
PDF_OPTIONS = [
    f"--pdf-engine={PDF_ENGINE}",
    "-V", "mainfont=DejaVu Sans",
    "-V", "sansfont=DejaVu Sans",
    "-V", "monofont=DejaVu Sans Mono",
]


def check_export_dependencies(formats: set[str], pandoc_command: str) -> None:
    required = []
    if formats - {"markdown"}:
        required.append(pandoc_command)
    if "pdf" in formats:
        required.extend([PDF_ENGINE, "rsvg-convert"])
    missing = [command for command in required if shutil.which(command) is None]
    if missing:
        raise RuntimeError(
            f"Missing export dependencies: {', '.join(missing)}. "
            "On Parrot/Kali/Debian run: bash 09-tools/bootstrap_linux.sh --with-pdf"
        )
    # On Linux, fontconfig verifies the exact installed family rather than a fallback.
    if "pdf" in formats and shutil.which("fc-match"):
        for family in ("DejaVu Sans", "DejaVu Sans Mono"):
            matched = subprocess.run(
                ["fc-match", "-f", "%{family}", family],
                check=True, capture_output=True, text=True,
            ).stdout.strip().split(",")
            if family not in [name.strip() for name in matched]:
                raise RuntimeError(
                    f"Required PDF font not installed: {family}. "
                    "On Parrot/Kali/Debian install fonts-dejavu-core."
                )


def run_pandoc(
    markdown_root: Path,
    output_root: Path,
    output_format: str,
    command: str,
) -> None:
    sources = sorted(markdown_root.rglob("*.md"))
    options = ["--from=markdown-raw_tex", "--fail-if-warnings"]
    if output_format == "pdf":
        options += PDF_OPTIONS + ["--lua-filter", str(Path(__file__).with_name("pdf_render.lua"))]
    for number, source in enumerate(sources, 1):
        relative = source.relative_to(markdown_root).with_suffix(
            "." + output_format
        )
        destination = output_root / output_format / relative
        destination.parent.mkdir(parents=True, exist_ok=True)
        print(f"[{output_format.upper()} {number}/{len(sources)}] {relative.as_posix()}", flush=True)

        subprocess.run(
            [command, str(source), "--standalone", *options, "-o", str(destination)],
            cwd=source.parent,
            check=True,
        )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--profile", default="markdown-only")
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parents[1],
    )
    args = parser.parse_args()

    root = args.root.resolve()
    config = load_yaml(root / "09-tools/export_config.yaml")

    try:
        profile = config["profiles"][args.profile]
    except KeyError:
        print(
            f"Unknown export profile: {args.profile}",
            file=sys.stderr,
        )
        return 2

    output = (
        root
        / config["settings"].get(
            "output_root",
            "dist/student-exports",
        )
        / args.profile
    )

    formats = set(profile.get("formats") or ["markdown"])
    pandoc_command = config["settings"].get("pandoc_command", "pandoc")
    check_export_dependencies(formats, pandoc_command)
    if profile.get("include_obsidian_vault"):
        check_plugin(root)
    print(f"Starting student export: {args.profile}", flush=True)
    print("Collecting and checking student documents...", flush=True)

    if output.exists():
        shutil.rmtree(output)

    output.mkdir(parents=True)

    included = collect_included_markdown(
        root,
        set(profile.get("exclude_modules") or []),
    )

    if config["settings"].get("fail_on_cadre_link", True):
        validate_student_links(root, included)

    print(f"Copying {len(included)} approved Markdown documents and assets...", flush=True)
    copied = copy_included_markdown(root, output, included)
    copied.extend(copy_lab_manifest_assets(root, output))
    copied.extend(copy_course_extension_assets(root, output))
    copied.extend(copy_approved_module_assets(root, output, included, config, formats))

    repository_metadata = frontmatter(root / "README.md")
    copied.append(
        write_student_home(
            output,
            args.profile,
            repository_metadata,
        )
    )

    for output_format in sorted(formats - {"markdown"}):
        run_pandoc(
            output / "markdown",
            output,
            output_format,
            pandoc_command,
        )

    if profile.get("include_presentations"):
        print("Building student presentations...", flush=True)
        script = (
            root
            / "09-tools"
            / "presentations"
            / "build_presentations.py"
        )

        subprocess.run(
            [
                sys.executable,
                str(script),
                "--profile",
                profile.get(
                    "presentation_profile",
                    "app-import",
                ),
            ],
            check=True,
        )

    obsidian = None
    if profile.get("include_obsidian_vault"):
        print("Building portable student Obsidian vault...", flush=True)
        obsidian = build_student_vault(root, output, copied, args.profile)

    manifest = {
        "profile": args.profile,
        "built_at": datetime.now(timezone.utc).isoformat(),
        "course_title": repository_metadata.get(
            "course_title",
            "CODEC Advanced",
        ),
        "course_code": repository_metadata.get("course_code"),
        "course_version": str(
            repository_metadata.get("version", "0.0.0")
        ),
        "files": sorted(
            {
                str(path).replace("\\", "/")
                for path in copied
            }
        ),
    }

    if obsidian is not None:
        manifest["obsidian_vault"] = obsidian

    manifest_path = output / "export-manifest.json"
    manifest_path.write_text(
        json.dumps(manifest, indent=2),
        encoding="utf-8",
    )

    print(f"Student export created: {output}")
    print(f"Exported files: {len(manifest['files'])}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())