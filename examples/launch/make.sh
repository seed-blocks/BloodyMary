#!/bin/sh
# Makes out/launch.mp4. Run it from anywhere; `BM` names the binary, `VOICE=1` records missing lines first.
set -eu
cd "$(dirname "$0")"
BM="${BM:-../../out/bm}"
mkdir -p ../../out/launch

python3 build.py
"$BM" render stroll.json -o ../../out/launch/stroll.wav
if [ "${VOICE:-0}" = 1 ]; then
  PATH="$PATH:/Applications/Vois.app/Contents/MacOS" "$BM" voice launch.json
fi

# The numbers of the critique and of the claim come from here.
"$BM" critique take_1.json --full
"$BM" critique take_2.json --full
"$BM" check launch.json
time "$BM" render launch.json -o ../../out/launch.mp4
"$BM" critique launch.json --full --strips ../../out/launch/look
