#!/bin/sh
# Renders both files and joins them in the middle of the sheet of paper, where their pictures are the same.
# `BM=../../out/bm sh make.sh` writes out/skeletons.mp4 in the root of the repository.
set -eu
cd "$(dirname "$0")"
BM=${BM:-bm}
OUT=../../out
CUT=165                                   # a tick at which the paper covers everything; 30 ticks are a second
mkdir -p "$OUT"
TMP=$(mktemp -d "$OUT/skeletons.XXXXXX")
trap 'rm -rf "$TMP"' EXIT
"$BM" render one.json --frames 0:$CUT -o "$TMP/one.mp4" --mute --quality 12
"$BM" render twelve.json --frames $CUT:435 -o "$TMP/twelve.mp4" --mute --quality 12
"$BM" render twelve.json -o "$TMP/mix.wav"        # the sound is the same in both files
ffmpeg -v error -y -i "$TMP/one.mp4" -i "$TMP/twelve.mp4" -i "$TMP/mix.wav" -filter_complex \
    "[0:v][1:v]concat=n=2:v=1[v]" \
    -map "[v]" -map 2:a -c:v libx264 -preset slow -crf 17 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -shortest "$OUT/skeletons.mp4"
