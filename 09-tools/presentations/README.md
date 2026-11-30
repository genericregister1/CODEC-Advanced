---
id: DOC-111
title: Reveal.js Presentation Tools
type: presentation-tools
status: in-review
version: "1.0.2"
owner: course-owner
audience: [cadre]
export: exclude
last_reviewed: 2026-09-23
tags: []
---
# Reveal.js Presentation Tools

The presentation toolchain validates and builds reveal.js-based module presentations from repository Markdown source.

## 1. One-time instructor setup (Parrot/Kali/Debian)

From the repository root, as a normal user:

```bash
bash 09-tools/bootstrap_linux.sh
```

The script installs system packages using apt, creates `.venv`, installs Python requirements and runs `npm ci` against the committed lockfile. It validates the vault and presentation sources and generates a standalone M00 deck. Add `--with-pdf` for optional Pandoc/TeX dependencies, or `--no-apt` when system packages already exist. Python 3.11+ is required. Internet or approved package mirrors/cache are needed for initial installation; already built local decks do not need the npm registry.

## 2. Run a module in class

From the repository root:

```bash
bash 09-tools/present.sh --list
bash 09-tools/present.sh M04
```

The launcher validates source, builds the selected module with speaker notes, and serves only its generated directory on `127.0.0.1:8000`. Open the printed URL if the browser does not open automatically. Keep the terminal running. On the slide window use arrow keys or Space, `S` (speaker view), `F` (fullscreen), `Esc` (overview); use the browser's window controls to move speaker view to the instructor screen. Verify that only the slide window is projected. Stop with `Ctrl+C`, then run the next module. If port 8000 is occupied, use `--port 0` (automatic free port) or `--port 8001`. Use `--no-browser` for manual opening. No custom web app is needed.

**Cadre deck HTML embeds notes even when they are not visible. Never distribute it.** Loopback restricts network exposure, not access by other local users. Do not bind a cadre server to all interfaces or share the vault directory.

## 3. Whiteboard and slide annotations (standalone)

Both standalone profiles include the local CODEC drawing layer. No additional npm package, network connection or application configuration is needed. The existing app-import ZIP format is unchanged; the web app continues to manage its own whiteboard.

Open **Whiteboard** at the top right of the projected slide window. Use **Annotate** to draw over the current slide, or **Board** for a blank white surface. Draw with a mouse, touch or stylus. Select an ink colour and width, toggle the eraser, undo the last stroke or clear the current surface (confirmation required). **Done** returns to navigation with slide annotations visible; the blank board is hidden. Reopen the corresponding mode to continue editing. The toolbar can be collapsed using its Whiteboard button.

| Control | Action |
| --- | --- |
| `Shift+A` | Toggle slide annotation mode |
| `Shift+W` | Toggle blank whiteboard mode |
| `Ctrl+Z` (or `Cmd+Z`) while drawing | Undo the last pen or eraser stroke |
| `Esc` | Close drawing controls first; then normal Reveal overview behaviour |
| Arrow keys / Space | Navigate slides (when not editing a toolbar input) |
| `S` / `F` | Speaker view / fullscreen, as before |

Each horizontal/vertical slide has its own annotation and board surfaces; fragments share the same slide. Changing slides exits drawing mode and restores any annotations for the destination slide. The annotation canvas follows the scaled slide stage; the board covers the presentation viewport. Draw on the actual projected slide window, not the speaker-view preview. Drawing controls and ink are suppressed during Reveal overview, blackout, print/PDF and in embedded preview frames. Touch drawing captures the active pointer; use the toolbar or keyboard to return to navigation.

Drawings live in memory in the current deck window only. Reloading, closing the window or rebuilding the deck discards them. **Save PNG** explicitly downloads the current drawing surface (transparent annotation ink, or white-background board); it is not a screenshot of the slide and does not restore an editable drawing. Nothing is written to the source vault, localStorage, the generated deck or student packages. Treat saved instructor drawings as cadre material and do not distribute them without a separate disclosure review. No annotation synchronization with speaker view, other tabs, remote viewers or the custom web app is provided.

Before delivery, smoke-test the actual deck with the installed reveal.js runtime: draw on a slide, navigate away and return, draw on the board, erase/undo/clear, save a PNG, check fullscreen and speaker view, and confirm the student profile has no cadre notes. The original source Markdown remains unchanged.

## 4. Student and web-app delivery

```bash
# Preview student deck locally (no merged cadre notes)
bash 09-tools/present.sh M04 --profile standalone-student
# Build without serving
bash 09-tools/present.sh M04 --profile standalone-student --build-only
# Generate student-safe web-app import ZIP; no HTTP server
bash 09-tools/present.sh M04 --profile app-import
```

Copy the entire generated student module directory for offline delivery, not only `index.html`. On another machine with Python 3 and a browser, open a terminal in that copied directory and run:

```bash
python3 -m http.server 8000 --bind 127.0.0.1 --directory .
```

Open `http://127.0.0.1:8000/index.html`. The deck includes reveal.js runtime, theme, assets and license. No Node.js installation is needed on the receiving machine. Inspect all student and app-import outputs for disclosure before release. Import the ZIP through the existing custom platform's import interface; the platform itself is not part of this bootstrap.

## 5. Advanced build and validation

From the repository root (Linux examples):

```bash
source .venv/bin/activate
python 09-tools/presentations/validate_presentations.py
python 09-tools/presentations/test_whiteboard.py -v
python 09-tools/presentations/build_presentations.py --profile app-import
python 09-tools/presentations/build_presentations.py --profile standalone-student
python 09-tools/presentations/build_presentations.py --profile standalone-cadre
```

Without `--module`, the builder processes all modules. Outputs are under `dist/presentations/<profile>/`; each standalone deck has its own directory, and each app-import package is a ZIP. Do not serve the common `dist/presentations` parent because it can contain cadre and student content together.

## 6. Maintenance and troubleshooting

- After `git pull`, rerun the bootstrap if dependencies change; every launcher invocation rebuilds current source. If only slides change, restart the launcher and refresh the browser.
- To repair npm dependencies: `npm --prefix 09-tools/presentations ci --ignore-scripts --no-audit --no-fund`.
- Keep `package-lock.json` tracked and `node_modules/`, `.venv/` and `dist/` ignored. A deliberate dependency upgrade requires updating both manifest and lock, and retesting standalone builds.
- A blank deck or missing CSS/JS: inspect browser console and network errors, rerun bootstrap, and confirm the server URL and runtime. Speaker view requires popups to be permitted for localhost.
- Before disconnected delivery, launch the actual deck once on the target instructor machine, test speaker view and visual assets, and keep an approved offline fallback. External links, if present, still need their own connectivity.

## Authoring Notes

- `slides.md` is the authoritative student-safe slide source.
- `speaker-notes.md` is cadre-only and excluded from student export.
- Keep module-specific styling minimal; use the shared reveal theme where possible.
- Re-run validation after changing slides, presentation metadata, shared theme assets, or build tooling.
