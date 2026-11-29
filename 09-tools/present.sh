#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
PY="$ROOT/.venv/bin/python"
if [[ ! -x "$PY" ]]; then
  echo "Run bash 09-tools/bootstrap_linux.sh first (missing .venv)." >&2
  exit 1
fi
exec "$PY" "$ROOT/09-tools/presentations/run_presentation.py" "$@"
