#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"

_python() {
  if [[ -x .venv/Scripts/python.exe ]]; then
    echo .venv/Scripts/python.exe
  elif [[ -x .venv/bin/python ]]; then
    echo .venv/bin/python
  else
    return 1
  fi
}

if ! PY=$(_python); then
  if command -v py >/dev/null 2>&1; then
    py -3 -m venv .venv
  else
    python3 -m venv .venv
  fi
  PY=$(_python)
  if [[ -x .venv/Scripts/pip.exe ]]; then
    .venv/Scripts/pip.exe install -r requirements.txt -q
  else
    .venv/bin/pip install -r requirements.txt -q
  fi
fi

if [[ $# -eq 0 ]]; then
  "$PY" -m pytest tests -q
elif [[ "$1" =~ ^([1-5]|all)$ ]]; then
  stage="$1"
  shift
  export PYTHONUNBUFFERED=1
  "$PY" -u -m src.cli --stage "$stage" "$@"
else
  echo "Usage: $0 [1|2|3|4|5|all] args..." >&2
  exit 1
fi