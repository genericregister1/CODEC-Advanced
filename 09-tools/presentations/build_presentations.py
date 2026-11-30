#!/usr/bin/env python3
from __future__ import annotations

import argparse
import html
import json
import re
import shutil
import sys
import zipfile
from pathlib import Path

import yaml

SLIDE_ID = re.compile(r"<!--\s*slide-id:\s*([a-z0-9][a-z0-9-]*)\s*-->", re.I)


def load_yaml(path: Path) -> dict:
    with path.open(encoding="utf-8") as handle:
        value = yaml.safe_load(handle) or {}
    if not isinstance(value, dict):
        raise ValueError(f"Expected mapping in {path}")
    return value


def load_notes(path: Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8")
    if text.startswith("---\n"):
        end = text.find("\n---\n", 4)
        text = text[end + 5:] if end >= 0 else text
    notes: dict[str, list[str]] = {}
    current: str | None = None
    for line in text.splitlines():
        if line.startswith("## "):
            current = line[3:].strip()
            notes[current] = []
        elif current is not None:
            notes[current].append(line)
    return {key: "\n".join(value).strip() for key, value in notes.items()}


def merge_notes(slides: str, notes: dict[str, str]) -> str:
    chunks = re.split(r"(?m)^(---|--)$", slides)
    output: list[str] = []
    for chunk in chunks:
        if chunk in {"---", "--"}:
            output.append(chunk)
            continue
        match = SLIDE_ID.search(chunk)
        if match and notes.get(match.group(1)):
            chunk = chunk.rstrip() + "\n\nNote:\n" + notes[match.group(1)] + "\n"
        output.append(chunk)
    return "\n".join(output)


def runtime_paths(root: Path) -> tuple[Path, Path, Path]:
    reveal = root / "09-tools/presentations/node_modules/reveal.js"
    if not reveal.exists():
        raise RuntimeError("reveal.js is not installed; run npm ci in 09-tools/presentations")
    theme = root / "06-resources/shared-media/reveal-theme/course-theme.css"
    dist = reveal / "dist"
    required = ("reveal.js", "reveal.css", "theme/black.css", "plugin/markdown.js",
                "plugin/highlight.js", "plugin/highlight/monokai.css", "plugin/notes.js")
    missing = [name for name in required if not (dist / name).is_file()]
    if missing:
        raise RuntimeError(f"Incomplete reveal.js 6 runtime: {', '.join(missing)}; run npm ci")
    version = json.loads((reveal / "package.json").read_text(encoding="utf-8"))["version"]
    expected = json.loads((root / "09-tools/presentations/package.json").read_text(encoding="utf-8"))["dependencies"]["reveal.js"]
    if version != expected:
        raise RuntimeError(f"Installed reveal.js {version}; expected {expected}; run npm ci")
    return reveal, dist, theme


def html_template(title: str, markdown: str, manifest: dict) -> str:
    reveal = manifest.get("reveal") or {}
    config = ",\n        ".join(f"{key}: {str(value).lower() if isinstance(value, bool) else repr(value)}" for key, value in reveal.items())
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{html.escape(title)}</title>
  <link rel="stylesheet" href="reveal/dist/reveal.css">
  <link rel="stylesheet" href="reveal/dist/theme/black.css">
  <link rel="stylesheet" href="reveal/dist/plugin/highlight/monokai.css">
  <link rel="stylesheet" href="course-theme.css">
  <link rel="stylesheet" href="whiteboard/whiteboard.css">
</head>
<body>
<div class="reveal"><div class="slides">
<section data-markdown data-separator="^---$" data-separator-vertical="^--$" data-separator-notes="^Note:">
<textarea data-template>{html.escape(markdown)}</textarea>
</section>
</div></div>
<script src="reveal/dist/reveal.js"></script>
<script src="reveal/dist/plugin/markdown.js"></script>
<script src="reveal/dist/plugin/highlight.js"></script>
<script src="reveal/dist/plugin/notes.js"></script>
<script src="whiteboard/whiteboard.js"></script>
<script>
  Reveal.initialize({{
        {config},
        plugins: [ RevealMarkdown, RevealHighlight, RevealNotes ]
  }}).then(() => CodecWhiteboard.mount(Reveal));
</script>
</body>
</html>
"""


def build_one(root: Path, module: Path, profile: str, out_root: Path) -> None:
    presentation = module / "06-presentation"
    manifest = load_yaml(presentation / "presentation.yaml")
    mid = str(manifest["module"])
    slug = module.name
    slides = (presentation / manifest.get("source", "slides.md")).read_text(encoding="utf-8")
    if profile == "app-import":
        target = out_root / profile
        target.mkdir(parents=True, exist_ok=True)
        zip_path = target / f"{slug}-import.zip"
        with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as archive:
            archive.write(presentation / "presentation.yaml", "presentation.yaml")
            archive.write(presentation / "slides.md", "slides.md")
            assets = presentation / "assets"
            for asset in assets.rglob("*"):
                if asset.is_file() and asset.name != ".gitkeep":
                    archive.write(asset, Path("assets") / asset.relative_to(assets))
        return
    reveal, runtime, theme = runtime_paths(root)
    whiteboard = root / "09-tools/presentations/whiteboard"
    for name in ("whiteboard.js", "whiteboard.css"):
        if not (whiteboard / name).is_file():
            raise RuntimeError(f"Missing standalone whiteboard asset: {name}")
    if profile == "standalone-cadre":
        notes = load_notes(presentation / manifest.get("speaker_notes", "speaker-notes.md"))
        slides = merge_notes(slides, notes)
    target = out_root / profile / slug
    if target.exists():
        shutil.rmtree(target)
    target.mkdir(parents=True)
    shutil.copytree(runtime, target / "reveal/dist")
    shutil.copy2(reveal / "LICENSE", target / "reveal/LICENSE")
    shutil.copy2(theme, target / "course-theme.css")
    for name in ("whiteboard.js", "whiteboard.css"):
        (target / "whiteboard").mkdir(exist_ok=True)
        shutil.copy2(whiteboard / name, target / "whiteboard" / name)
    assets = presentation / "assets"
    if assets.exists():
        shutil.copytree(assets, target / "assets", dirs_exist_ok=True, ignore=shutil.ignore_patterns(".gitkeep"))
    (target / "index.html").write_text(html_template(manifest["title"], slides, manifest), encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--profile", choices=["app-import", "standalone-student", "standalone-cadre"], default="app-import")
    parser.add_argument("--module", help="Optional module identifier such as M04")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[2])
    args = parser.parse_args()
    root = args.root.resolve()
    modules = sorted((root / "02-modules").glob("M[0-9][0-9]-*"))
    if args.module:
        modules = [m for m in modules if m.name.startswith(args.module + "-")]
    if not modules:
        print("No matching modules", file=sys.stderr)
        return 2
    out = root / "dist/presentations"
    for module in modules:
        build_one(root, module, args.profile, out)
        print(f"Built {args.profile}: {module.name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
