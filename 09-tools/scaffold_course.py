#!/usr/bin/env python3
from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser(description="Create a new course scaffold from this retained reference vault.")
    parser.add_argument("--target", required=True, type=Path)
    parser.add_argument("--force", action="store_true")
    args = parser.parse_args()
    source = Path(__file__).resolve().parents[1]
    target = args.target.resolve()
    if target.exists() and any(target.iterdir()) and not args.force:
        print(f"Refusing to overwrite non-empty target: {target}", file=sys.stderr)
        return 2
    target.mkdir(parents=True, exist_ok=True)
    excluded = {".git", "dist", "build", ".cache", "__pycache__"}
    for item in source.iterdir():
        if item.name in excluded:
            continue
        destination = target / item.name
        if item.is_dir():
            shutil.copytree(item, destination, dirs_exist_ok=True)
        else:
            shutil.copy2(item, destination)
    print(f"Scaffold copied to {target}")
    print("Run: python 09-tools/validate_vault.py --root <target>")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
