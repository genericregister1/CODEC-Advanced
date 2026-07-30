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

WIKILINK = re.compile(r"\[\[([^\]|#]+)(?:#[^\]|]+)?(?:\|[^\]]+)?\]\]")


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
    return data.get("export") == "include" and bool({"student", "shared"} & audience)


def collect_included_markdown(root: Path, excluded_modules: set[str]) -> dict[Path, dict]:
    included: dict[Path, dict] = {}
    for source in root.rglob("*.md"):
        rel = source.relative_to(root)
        if source.name == "slides.md":
            continue
        if rel.parts[0] in {"08-templates", "09-tools", "07-reviews", "99-archive", ".obsidian", "dist"}:
            continue
        if excluded_modules and any(part[:3] in excluded_modules for part in rel.parts if re.fullmatch(r"M\d{2}-.+", part)):
            continue
        data = frontmatter(source)
        if is_student_include(data):
            included[rel] = data
    return included


def resolve_wikilink(root: Path, source_rel: Path, target: str) -> Path | None:
    target = target.strip().replace("\\", "/")
    if not target or target.startswith("#"):
        return None
    target_path = Path(target)
    candidates: list[Path] = []
    if target_path.is_absolute():
        return None
    if target.startswith("./") or target.startswith("../"):
        candidates.append((source_rel.parent / target_path).with_suffix(".md"))
        candidates.append(source_rel.parent / target_path)
    elif "/" in target:
        candidates.append(target_path.with_suffix(".md"))
        candidates.append(target_path)
        candidates.append((source_rel.parent / target_path).with_suffix(".md"))
    else:
        candidates.append((source_rel.parent / target_path).with_suffix(".md"))
        candidates.extend(path.relative_to(root) for path in root.rglob(target + ".md"))
    for candidate in candidates:
        normalized = Path(*[part for part in candidate.parts if part not in {"."}])
        try:
            full = (root / normalized).resolve()
            full.relative_to(root.resolve())
        except (ValueError, RuntimeError):
            continue
        if full.is_file():
            return full.relative_to(root)
    return None


def validate_student_links(root: Path, included: dict[Path, dict]) -> None:
    errors: list[str] = []
    for rel in included:
        source = root / rel
        for target in WIKILINK.findall(source.read_text(encoding="utf-8")):
            resolved = resolve_wikilink(root, rel, target)
            if resolved is None:
                continue
            if resolved not in included:
                try:
                    data = frontmatter(root / resolved)
                except ValueError:
                    data = {}
                errors.append(
                    f"{rel} links to non-exported note {resolved} "
                    f"(audience={data.get('audience')}, export={data.get('export')})"
                )
    if errors:
        raise RuntimeError("Student export contains cadre or excluded links:\n" + "\n".join(errors))


def copy_included_markdown(root: Path, out: Path, included: dict[Path, dict]) -> list[Path]:
    copied: list[Path] = []
    for rel in sorted(included):
        destination = out / "markdown" / rel
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(root / rel, destination)
        copied.append(rel)
    return copied


def copy_lab_manifest_assets(root: Path, out: Path) -> list[Path]:
    manifest = load_yaml(root / "03-labs/lab-export-manifest.yaml")
    copied: list[Path] = []
    patterns: list[str] = []
    for lab in (manifest.get("labs") or {}).values():
        patterns.extend(lab.get("include") or [])
    patterns.extend((manifest.get("shared") or {}).get("include") or [])
    for pattern in patterns:
        for source in (root / "03-labs").glob(pattern):
            if not source.is_file() or source.suffix.lower() == ".md":
                continue
            rel = source.relative_to(root)
            destination = out / "markdown" / rel
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source, destination)
            copied.append(rel)
    return copied


def write_student_home(out: Path, profile: str) -> Path:
    rel = Path("README.md")
    content = f"""---
id: STUDENT-EXPORT-HOME
title: Cybersecurity Course Student Package
type: student-export-home
status: generated
version: \"0.1.0\"
owner: course-owner
audience: [student]
export: include
last_reviewed: {datetime.now(timezone.utc).date().isoformat()}
tags: [student-export]
---

# Cybersecurity Course Student Package

Export profile: `{profile}`

## Start Here

- [[00-course/course-overview|Course overview]]
- [[01-program/program-overview|Program overview]]
- [[00-course/student-requirements|Student requirements]]
- [[00-course/course-policies|Course policies]]
- [[06-resources/student-handbook/README|Student handbook]]
- [[04-assessments/reporting/lightweight-evidence-report|Lightweight evidence report]]

Use only the targets, credentials, and activities assigned by the instructor.
"""
    path = out / "markdown" / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return rel


def run_pandoc(markdown_root: Path, output_root: Path, fmt: str, command: str) -> None:
    if shutil.which(command) is None:
        raise RuntimeError(f"{command!r} is required for {fmt} export but was not found")
    for source in markdown_root.rglob("*.md"):
        rel = source.relative_to(markdown_root).with_suffix("." + fmt)
        destination = output_root / fmt / rel
        destination.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run([command, str(source), "--standalone", "-o", str(destination)], check=True)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--profile", default="markdown-only")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    root = args.root.resolve()
    config = load_yaml(root / "09-tools/export_config.yaml")
    try:
        profile = config["profiles"][args.profile]
    except KeyError:
        print(f"Unknown export profile: {args.profile}", file=sys.stderr)
        return 2
    out = root / config["settings"].get("output_root", "dist/student-exports") / args.profile
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)

    included = collect_included_markdown(root, set(profile.get("exclude_modules") or []))
    if config["settings"].get("fail_on_cadre_link", True):
        validate_student_links(root, included)
    copied = copy_included_markdown(root, out, included)
    copied.extend(copy_lab_manifest_assets(root, out))
    copied.append(write_student_home(out, args.profile))

    formats = set(profile.get("formats") or ["markdown"])
    for fmt in sorted(formats - {"markdown"}):
        run_pandoc(out / "markdown", out, fmt, config["settings"].get("pandoc_command", "pandoc"))
    if profile.get("include_presentations"):
        script = root / "09-tools/presentations/build_presentations.py"
        subprocess.run(
            [sys.executable, str(script), "--profile", profile.get("presentation_profile", "app-import")],
            check=True,
        )

    manifest = {
        "profile": args.profile,
        "built_at": datetime.now(timezone.utc).isoformat(),
        "course_version": "0.1.0",
        "files": sorted({str(p).replace("\\", "/") for p in copied}),
    }
    (out / "export-manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print(f"Student export created: {out}")
    print(f"Exported files: {len(manifest['files'])}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
