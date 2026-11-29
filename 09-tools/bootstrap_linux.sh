#!/usr/bin/env bash
# Initial setup for a normal instructor account on Debian-family Linux.
set -euo pipefail
ROOT="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
APT=1
PDF=0
usage() {
  echo "Usage: bash 09-tools/bootstrap_linux.sh [--with-pdf] [--no-apt]"
  echo "  --with-pdf  Also install Pandoc and TeX for the standard student export."
  echo "  --no-apt    Skip system package installation (use preinstalled dependencies)."
}
while (($#)); do
  case "$1" in
    --with-pdf) PDF=1 ;;
    --no-apt) APT=0 ;;
    -h|--help) usage; exit 0 ;;
    *) usage >&2; exit 2 ;;
  esac
  shift
done
if (( EUID == 0 )); then
  echo "Run as the instructor account, not root. The script uses sudo only for apt." >&2
  exit 1
fi
cd "$ROOT"
if ((APT)); then
  command -v apt-get >/dev/null || { echo "apt-get not found; use --no-apt after installing dependencies." >&2; exit 1; }
  packages=(git python3 python3-venv python3-pip nodejs npm ca-certificates xdg-utils)
  if ((PDF)); then packages+=(pandoc texlive-latex-base texlive-latex-recommended texlive-latex-extra texlive-fonts-recommended texlive-xetex fontconfig fonts-dejavu-core librsvg2-bin); fi
  sudo apt-get update
  sudo apt-get install -y "${packages[@]}"
fi
for tool in git python3 node npm; do
  command -v "$tool" >/dev/null || { echo "Missing required tool: $tool" >&2; exit 1; }
done
python3 -c 'import sys; sys.exit(0 if sys.version_info >= (3, 11) else "Python 3.11+ is required")'
if ((PDF)); then
  for tool in pandoc xelatex fc-match rsvg-convert; do command -v "$tool" >/dev/null || { echo "Missing optional PDF tool: $tool" >&2; exit 1; }; done
fi
# Install exactly the declared Python dependencies, not an editable flat-layout package.
python3 -m venv .venv
PY="$ROOT/.venv/bin/python"
"$PY" -c 'import sys; sys.exit(0 if sys.version_info >= (3, 11) else "Recreate .venv using Python 3.11+")'
"$PY" - <<'PYTHON'
import subprocess, sys, tomllib
from pathlib import Path
requirements = tomllib.loads(Path("pyproject.toml").read_text())["project"]["dependencies"]
subprocess.run([sys.executable, "-m", "pip", "install", *requirements], check=True)
PYTHON
# npm ci consumes the tracked lockfile without upgrading the pinned dependency.
npm --prefix "$ROOT/09-tools/presentations" ci --ignore-scripts --no-audit --no-fund
"$PY" 09-tools/validate_vault.py --root "$ROOT"
"$PY" 09-tools/presentations/validate_presentations.py --root "$ROOT"
# Build one local deck to catch runtime layout/installation errors before class.
"$PY" 09-tools/presentations/build_presentations.py --root "$ROOT" --module M00 --profile standalone-cadre
printf '\nSetup complete. Launch a module: bash 09-tools/present.sh M04\n'
