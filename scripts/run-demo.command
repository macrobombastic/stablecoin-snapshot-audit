#!/bin/zsh
set -eu
cd -- "${0:A:h:h}"
if [[ ! -x .venv/bin/python ]]; then
  if command -v uv >/dev/null 2>&1; then
    uv sync --frozen
  else
    print 'Open README.md and complete the Python setup first.'
    exit 1
  fi
fi
exec .venv/bin/python run.py --mode fixture --open
