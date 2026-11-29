#!/usr/bin/env python3
"""Build a portable Obsidian vault from the approved, staged student export only."""
from __future__ import annotations

import hashlib
import json
import re
import shutil
import zipfile
from pathlib import Path
from urllib.parse import unquote

import yaml

PLUGIN_FILES = {"main.js", "manifest.json", "styles.css", "LICENSE.txt"}
COURSE_FOLDERS = {
    "00-course": "Course essentials",
    "01-program": "Program and sequence",
    "02-modules": "Module library",
    "03-labs": "Lab quick references",
    "04-assessments": "Assessment and reporting",
    "06-resources": "Handbook, references and extensions",
}
TEMPLATES = "08-student-templates"
WORKSPACE = "10-student-workspace"
M01_NOTE = "02-modules/M01-information-gathering/02-student-notes.md"
# Existing generic export does not distribute these source screenshots. Preserve
# that disclosure boundary until the owner reviews/authorizes the image set.
WITHHELD_M01 = {f"M01-img{i:03}.png" for i in range(1, 29)}
WIKI = re.compile(r"(?P<embed>!)?\[\[(?P<target>[^\]\n]+)\]\]")
MD_LINK = re.compile(r"!?\[[^\]\n]+\]\((?P<target>[^)\n]+)\)")
FENCE = re.compile(r"^\s*(?P<mark>`{3,}|~{3,})")
INLINE_CODE = re.compile(r"(`+).*?\1")


def digest(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def write_json(path: Path, value) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def write_note(path: Path, body: str) -> None:
    if path.exists():
        raise RuntimeError(f"Student vault generated note would overwrite an exported file: {path.name}")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(body.rstrip() + "\n", encoding="utf-8")


def check_plugin(root: Path) -> dict:
    base = root / "09-tools/obsidian"
    lock = json.loads((base / "plugin-lock.json").read_text(encoding="utf-8"))
    if lock.get("id") != "dataview" or set(lock.get("sha256", {})) != PLUGIN_FILES:
        raise RuntimeError("Invalid approved Obsidian plugin lock")
    vendor = base / "vendor/dataview"
    for name in sorted(PLUGIN_FILES):
        path = vendor / name
        if path.is_symlink() or not path.is_file() or digest(path) != lock["sha256"][name]:
            raise RuntimeError(f"Missing or altered pinned Dataview file: {name}; restore the tracked vendor package")
    manifest = json.loads((vendor / "manifest.json").read_text(encoding="utf-8"))
    if (manifest.get("id"), manifest.get("version")) != (lock["id"], lock["version"]):
        raise RuntimeError("Dataview manifest does not match the pinned version")
    return lock


def safe_source(staging: Path, relative: Path) -> Path:
    if relative.is_absolute() or ".." in relative.parts or not relative.parts:
        raise RuntimeError("Unsafe student export path")
    if relative != Path("README.md") and relative.parts[0] not in COURSE_FOLDERS:
        raise RuntimeError(f"Path outside student vault scope: {relative.as_posix()}")
    if any(part.startswith(".") for part in relative.parts):
        raise RuntimeError(f"Hidden file in student export: {relative.as_posix()}")
    path = staging / relative
    if not path.is_file() or not path.resolve().is_relative_to(staging.resolve()):
        raise RuntimeError(f"Missing or unsafe student file: {relative.as_posix()}")
    if any((staging / Path(*relative.parts[:i])).is_symlink() for i in range(1, len(relative.parts) + 1)):
        raise RuntimeError(f"Symlink in student export: {relative.as_posix()}")
    return path


def title_for(path: Path) -> str:
    text = path.read_text(encoding="utf-8")
    if text.startswith("---\n") and "\n---\n" in text[4:]:
        meta = yaml.safe_load(text[4:text.index("\n---\n", 4)]) or {}
        if isinstance(meta, dict) and meta.get("title"):
            return str(meta["title"])
    return path.stem.replace("-", " ")


def wiki_link(path: Path, title: str) -> str:
    return "[[" + path.with_suffix("").as_posix() + "|" + re.sub(r"[\[\]|\r\n]", " ", title) + "]]"


def configure_obsidian(root: Path, vault: Path, lock: dict) -> None:
    obs = vault / ".obsidian"
    write_json(obs / "app.json", {
        "alwaysUpdateLinks": True, "newLinkFormat": "absolute", "useMarkdownLinks": False,
        "newFileLocation": "folder", "newFileFolderPath": f"{WORKSPACE}/Notes",
        "attachmentFolderPath": f"{WORKSPACE}/Attachments",
    })
    write_json(obs / "appearance.json", {"showRibbon": True, "theme": "moonstone"})
    enabled = ["file-explorer", "global-search", "switcher", "graph", "backlink", "canvas",
               "outgoing-link", "tag-pane", "properties", "page-preview", "daily-notes",
               "templates", "note-composer", "command-palette", "editor-status", "bookmarks",
               "outline", "word-count", "file-recovery", "bases"]
    disabled = ["footnotes", "slash-command", "zk-prefixer", "random-note", "slides",
                "audio-recorder", "workspaces", "publish", "sync", "webviewer", "markdown-importer"]
    write_json(obs / "core-plugins.json", {name: name in enabled for name in enabled + disabled})
    write_json(obs / "templates.json", {"folder": TEMPLATES, "dateFormat": "YYYY-MM-DD", "timeFormat": "HH:mm"})
    write_json(obs / "daily-notes.json", {"folder": f"{WORKSPACE}/Daily", "format": "YYYY-MM-DD", "template": f"{TEMPLATES}/Daily note"})
    write_json(obs / "community-plugins.json", [lock["id"]])
    destination = obs / "plugins/dataview"
    destination.mkdir(parents=True)
    for name in sorted(PLUGIN_FILES):
        shutil.copyfile(root / "09-tools/obsidian/vendor/dataview" / name, destination / name)
    write_json(destination / "data.json", {"enableDataviewJs": False, "enableInlineDataviewJs": False})


def add_navigation(vault: Path, note_paths: list[Path], withheld: list[dict]) -> list[Path]:
    home = vault / "README.md"
    generated = []
    section_links = []
    for folder, label in COURSE_FOLDERS.items():
        members = [p for p in note_paths if p.parts[0] == folder]
        if not members:
            continue
        index = Path(folder) / "00-student-index.md"
        lines = [f"# {label}", "", "[[../README|Student home]]", "", "## Available materials", ""]
        # Group modules/labs/extensions by their actual directory; links are path-qualified.
        previous = None
        for member in sorted(members, key=lambda p: p.as_posix()):
            group = member.parts[1] if len(member.parts) > 2 else None
            if group != previous and group is not None:
                lines += ["", "### " + group.replace("-", " "), ""]
            previous = group
            lines.append("- " + wiki_link(member, title_for(vault / member)))
        write_note(vault / index, "\n".join(lines))
        generated.append(index)
        section_links.append("- " + wiki_link(index, label))
    workspace_note = Path(WORKSPACE) / "README.md"
    write_note(vault / workspace_note, f"""# Personal student workspace

[[../README|Student home]]

Create personal notes in `Notes`, daily notes in `Daily`, and evidence records in `Evidence`.
The vault stores new attachments in `Attachments` by default. Keep sensitive material in approved custody only.

Use the core Templates command to insert a module note, daily note, or evidence report into a new note.
Do not overwrite the supplied course reference material or record operational secrets in ordinary notes.
Scenario releases are supplied separately by cadre. Do not copy the full instructor repository here.

Before receiving a refreshed vault, back up your own workspace and merge it deliberately; never replace your personal notes with a fresh ZIP.
""")
    generated.append(workspace_note)
    for folder in ("Notes", "Daily", "Evidence", "Attachments"):
        (vault / WORKSPACE / folder).mkdir(parents=True, exist_ok=True)
    templates = {
        "Module note.md": """# {{title}}\n\nDate: {{date}}\nModule: \n\n## Learning objectives\n\n## Concepts and observations\n\n## Practice and evidence references\n\n## Questions and follow-up\n""",
        "Daily note.md": """# {{date}}\n\n## Objectives and assigned scope\n\n## Activities and observations\n\n## Evidence references\n\n## Review and next steps\n""",
    }
    evidence = vault / "04-assessments/reporting/lightweight-evidence-report.md"
    if not evidence.is_file():
        raise RuntimeError("Approved student evidence report missing from vault")
    evidence_text = evidence.read_text(encoding="utf-8")
    if evidence_text.startswith("---\n"):
        evidence_text = evidence_text.split("\n---\n", 1)[1].lstrip("\n")
    templates["Evidence report.md"] = evidence_text
    for name, body in templates.items():
        relative = Path(TEMPLATES) / name
        write_note(vault / relative, body)
        generated.append(relative)
    setup = Path("00-course/00-open-student-vault.md")
    write_note(vault / setup, """# Open the student vault

1. Extract the entire ZIP, including the hidden `.obsidian` directory.
2. In Obsidian, choose **Open folder as vault** and select `obsidian-vault` (not the surrounding export directory).
3. Open the root `README.md` in the file explorer. The course indexes and core Templates work without community plugins.
4. If your instructor has approved the bundled Dataview plugin and you trust it, allow community plugins in Obsidian when prompted. If required, enable Dataview in Settings → Community plugins. Keep JavaScript queries disabled; no JS queries are needed for the course dashboard.
5. Create personal notes using the [[10-student-workspace/README|personal workspace]] and built-in Templates.

Obsidian itself must already be installed. The vault is portable and contains no instructor workspace, account settings, or Git history. Do not distribute local evidence or personal notes with course packages.

The pinned Dataview release is 0.5.68 (MIT): https://github.com/blacksmithgu/obsidian-dataview/releases/tag/0.5.68. Community plugins run code with access to the application; enabling them remains a local trust decision. The core-only navigation is always available.
""")
    generated.append(setup)
    appendix = "\n\n## Obsidian student workspace\n\n- [[00-course/00-open-student-vault|Open and configure this vault]]\n- [[10-student-workspace/README|Personal notes, evidence and templates]]\n\n## Browse the course library\n\n" + "\n".join(section_links)
    appendix += "\n\n## Module dashboard (optional Dataview)\n\nThe static module library above works even in Restricted mode. With Dataview enabled, the following table is generated from the exported module overviews.\n\n```dataview\nTABLE title AS Module, phase AS Phase\nFROM \"02-modules\"\nWHERE type = \"module-overview\"\nSORT module ASC\n```\n"
    if withheld:
        appendix += f"\n## Asset release notice\n\n{len(withheld)} referenced M01 screenshot embeds are marked unavailable pending cadre confirmation of screenshot distribution; the remaining approved course materials are included.\n"
    home.write_text(home.read_text(encoding="utf-8").rstrip() + appendix, encoding="utf-8")
    return generated


def rewrite_withheld(vault: Path) -> list[dict]:
    path = vault / M01_NOTE
    if not path.is_file():
        return []
    found = []
    def replace(match):
        name = match.group("target")
        if match.group("embed") and name in WITHHELD_M01 and not any(p.is_file() for p in vault.rglob(name)):
            found.append({"note": M01_NOTE, "asset": name, "reason": "omitted by existing generic exporter; retained distribution boundary pending owner confirmation"})
            return f"*[Screenshot {name} not included in this student release.]*"
        return match.group(0)
    original = path.read_text(encoding="utf-8")
    updated = WIKI.sub(replace, original)
    if updated != original:
        path.write_text(updated, encoding="utf-8")
    return found


def validate_links(vault: Path) -> int:
    """Check note and asset links outside fenced/inline examples. No link resolution outside vault."""
    paths = {p.relative_to(vault).as_posix() for p in vault.rglob("*") if p.is_file() and ".obsidian" not in p.relative_to(vault).parts}
    by_name = {}
    for path in paths:
        by_name.setdefault(Path(path).name, set()).add(path)
        if path.endswith(".md"):
            by_name.setdefault(Path(path).stem, set()).add(path)
    errors = []
    checked = 0
    for relative in sorted(paths):
        if not relative.endswith(".md"):
            continue
        fence = None
        text = (vault / relative).read_text(encoding="utf-8")
        for number, line in enumerate(text.splitlines(), 1):
            mark = FENCE.match(line)
            if mark:
                token = mark.group("mark")
                if fence is None:
                    fence = token
                elif token[0] == fence[0] and len(token) >= len(fence) and not line.lstrip()[len(token):].strip():
                    fence = None
                continue
            if fence:
                continue
            prose = INLINE_CODE.sub("", line)
            candidates = [(m.group("target").split("|", 1)[0].removesuffix("\\").split("#", 1)[0], True) for m in WIKI.finditer(prose)]
            candidates += [(m.group("target"), False) for m in MD_LINK.finditer(prose)]
            for target, wiki in candidates:
                target = unquote(target.strip().strip("<>"))
                if not target or target.startswith("#") or re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", target):
                    continue
                if not wiki:
                    # Known authored malformed external Markdown link is not a local vault target.
                    if (relative == "06-resources/course-extensions/EXT-010-ghostpack-toolset/01-student-quickstart.md"
                            and target == "[https://github.com/GhostPack/Seatbelt](https://github.com/GhostPack/Rubeus"):
                        continue
                    target = target.split("#", 1)[0]
                checked += 1
                relpath = Path(target)
                resolved = set()
                for base in (vault, (vault / relative).parent):
                    if not relpath.is_absolute():
                        for candidate in (base / relpath, base / (target + ".md")):
                            try:
                                key = candidate.resolve().relative_to(vault.resolve()).as_posix()
                            except ValueError:
                                continue
                            if key in paths:
                                resolved.add(key)
                if not resolved and wiki and "/" not in target:
                    resolved = by_name.get(target, set())
                if len(resolved) != 1:
                    errors.append(f"{relative}:{number}: {'ambiguous' if resolved else 'missing'} local target {target}")
    if errors:
        raise RuntimeError("Student vault local-link validation failed:\n" + "\n".join(errors))
    return checked


def build_student_vault(root: Path, output: Path, copied: list[Path], profile: str) -> dict:
    lock = check_plugin(root)
    staging = output / "markdown"
    vault = output / "obsidian-vault"
    vault.mkdir()
    approved = sorted(set(copied), key=lambda p: p.as_posix())
    for relative in approved:
        source = safe_source(staging, relative)
        target = vault / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, target)
    withheld = rewrite_withheld(vault)
    generated = add_navigation(vault, [p for p in approved if p.suffix.lower() == ".md" and p != Path("README.md")], withheld)
    configure_obsidian(root, vault, lock)
    checked = validate_links(vault)
    files = {p.relative_to(vault).as_posix(): digest(p) for p in sorted(vault.rglob("*")) if p.is_file()}
    write_json(vault / "vault-manifest.json", {"profile": profile, "approved_source_files": len(approved),
        "generated_navigation_and_templates": [p.as_posix() for p in generated], "local_links_checked": checked,
        "withheld_assets": withheld, "known_source_issues": ["EXT-010 contains a malformed external README link; source text preserved. External URLs are not checked."], "plugins": [{"id": lock["id"], "version": lock["version"], "source": lock["source"]}],
        "sha256": files})
    archive_path = output / "CODEC-Advanced-Student-Vault.zip"
    with zipfile.ZipFile(archive_path, "w", zipfile.ZIP_DEFLATED) as archive:
        for path in sorted(vault.rglob("*")):
            archive.write(path, path.relative_to(output).as_posix())
    with zipfile.ZipFile(archive_path) as archive:
        if archive.testzip() is not None:
            raise RuntimeError("Student vault ZIP integrity check failed")
    print(f"Obsidian vault built: {len(files) + 1} files, {checked} local links, {len(withheld)} withheld screenshot references", flush=True)
    return {"directory": vault.name, "archive": archive_path.name, "archive_sha256": digest(archive_path),
            "file_count": len(files) + 1, "local_links_checked": checked, "withheld_assets": len(withheld),
            "plugins": {lock["id"]: lock["version"]}}
