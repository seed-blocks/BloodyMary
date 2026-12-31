#!/bin/sh
# Makes out/launch.mp4. Run it from anywhere; `BM` names the binary, `OUT` the film, `VOICE=1` records missing lines first.
set -eu
cd "$(dirname "$0")"
BM="${BM:-../../out/bm}"
OUT="${OUT:-../../out/launch.mp4}"
mkdir -p ../../out/launch

python3 build.py
"$BM" render stroll.json -o ../../out/launch/stroll.wav
if [ "${VOICE:-0}" = 1 ]; then
  PATH="$PATH:/Applications/Vois.app/Contents/MacOS" "$BM" voice launch.json
fi

# What the film says about the first walk comes from here.
"$BM" critique take_1.json --full
"$BM" critique take_2.json --full
"$BM" check launch.json
"$BM" render launch.json --mute -o ../../out/launch/picture.mp4
"$BM" render launch.json -o ../../out/launch/mix.wav
# The mix ends at -1 dBFS and AAC goes over that, so it is turned down as it joins the picture.
ffmpeg -v error -y -i ../../out/launch/picture.mp4 -i ../../out/launch/mix.wav -map 0:v -map 1:a \
  -c:v copy -af volume=-1dB -c:a aac -b:a 256k -movflags +faststart "$OUT"
"$BM" critique launch.json --full --strips ../../out/launch/look
