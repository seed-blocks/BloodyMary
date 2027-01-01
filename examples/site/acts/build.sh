#!/bin/sh
# Draws the acts of the start page: see build.py. `build.sh sheet` draws the paper. Needs uv, which brings the three libraries for pictures.
# It takes four processors; `JOBS` changes that.
set -eu
cd "$(dirname "$0")"
draw=build.py
if [ "${1:-}" = sheet ]; then draw=sheet.py; shift; fi
exec nice -n 10 uv run -q --with numpy --with pillow --with scikit-image python -B "$draw" "$@"
