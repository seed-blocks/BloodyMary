#!/bin/sh
# Makes the launch film. Run it from anywhere; `BM` names the binary and `OUT` the film.
# Lines without a recording are spoken first, which needs Vois Studio. The film needs ffmpeg.
set -eu
here="$(cd "$(dirname "$0")" && pwd)"
BM="${BM:-$here/../../out/bm}"
OUT="${OUT:-$here/../../out/launch.mp4}"
case "$BM" in /*) ;; */*) BM="$PWD/$BM" ;; esac
case "$OUT" in /*) ;; *) OUT="$PWD/$OUT" ;; esac
cd "$here"
mkdir -p ../../out/launch

python3 -B build.py
"$BM" render stroll.json -o ../../out/launch/stroll.wav
"$BM" voice launch.json

# What the film says about the first walk comes from here.
"$BM" critique take_1.json --full
"$BM" critique take_2.json --full
"$BM" check launch.json
"$BM" critique launch.json --full --strips ../../out/launch/look
"$BM" render launch.json -o "$OUT"
