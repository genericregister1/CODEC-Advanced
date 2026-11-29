#!/usr/bin/env python3
"""Build and serve a single local module deck; never serve the entire vault."""
from __future__ import annotations

import argparse
import functools
import http.server
import os
import re
import subprocess
import sys
import threading
import webbrowser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("module", nargs="?", help="Module ID, e.g. M04")
    parser.add_argument("--list", action="store_true", help="List available module IDs")
    parser.add_argument("--profile", choices=("standalone-cadre", "standalone-student", "app-import"), default="standalone-cadre")
    parser.add_argument("--port", type=int, default=8000, help="Loopback HTTP port; 0 chooses a free port")
    parser.add_argument("--no-browser", action="store_true", help="Print URL without launching browser")
    parser.add_argument("--build-only", action="store_true", help="Generate files without starting a server")
    args = parser.parse_args()
    modules = sorted(p for p in (ROOT / "02-modules").glob("M[0-9][0-9]-*") if p.is_dir())
    if args.list:
        for path in modules:
            print(path.name)
        return 0
    mid = (args.module or "").upper()
    if not re.fullmatch(r"M[0-9]{2}", mid):
        parser.error("provide a module ID such as M04 or use --list")
    matches = [p for p in modules if p.name.startswith(mid + "-")]
    if len(matches) != 1:
        parser.error(f"expected exactly one module for {mid}; found {len(matches)}")
    if not 0 <= args.port <= 65535:
        parser.error("port must be 0–65535")
    # Validate authoritative sources before building; build fresh on every launch.
    for script, extra in (("validate_presentations.py", []),
                          ("build_presentations.py", ["--module", mid, "--profile", args.profile])):
        result = subprocess.run([sys.executable, str(Path(__file__).with_name(script)), "--root", str(ROOT), *extra])
        if result.returncode:
            return result.returncode
    out = ROOT / "dist/presentations" / args.profile
    if args.profile == "app-import":
        print(out / f"{matches[0].name}-import.zip")
        return 0
    deck = out / matches[0].name
    print(f"Deck: {deck}", flush=True)
    if args.build_only:
        return 0
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(deck))
    try:
        with http.server.ThreadingHTTPServer(("127.0.0.1", args.port), handler) as server:
            url = f"http://127.0.0.1:{server.server_port}/index.html"
            print(f"Open: {url}\nProfile: {args.profile} | Ctrl+C to stop.", flush=True)
            if args.profile == "standalone-cadre":
                print("CADRE ONLY: speaker notes are embedded; never distribute this deck.", flush=True)
            if not args.no_browser and (os.environ.get("DISPLAY") or os.environ.get("WAYLAND_DISPLAY")):
                threading.Thread(target=webbrowser.open, args=(url,), daemon=True).start()
            try:
                server.serve_forever()
            except KeyboardInterrupt:
                print("\nPresentation server stopped.")
    except OSError as exc:
        print(f"Cannot start local server: {exc}. Try --port 0 or another port.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
