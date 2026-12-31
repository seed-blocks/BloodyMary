#!/bin/sh
# Draws the moving pictures, their stills, the link card and the icon of bloodymary.dev into site/.
# `BM` names the binary and `LAUNCH` the folder of the launch film. Needs ffmpeg and cwebp. Run site/make.sh afterwards.
set -eu
root="$(cd "$(dirname "$0")/../.." && pwd)"
BM="${BM:-$root/out/bm}"
LAUNCH="${LAUNCH:-$root/examples/launch}"
case "$BM" in /*) ;; */*) BM="$PWD/$BM" ;; esac
case "$LAUNCH" in /*) ;; *) LAUNCH="$PWD/$LAUNCH" ;; esac
cd "$root"
OUT=out/pictures
rm -rf "$OUT"
mkdir -p "$OUT/frames" site/media
python3 -B examples/site/pictures.py "$LAUNCH" "$OUT"

# scene, name, size, frames a second, compression, frame of the still
picture() {
  rm -f "$OUT"/frames/*
  "$BM" render "$1" --size "$3" -o "$OUT/frames/%04d.png"
  for pass in 1 2; do
    if [ $pass = 1 ]; then to=/dev/null; else to="site/media/$2.webm"; fi
    ffmpeg -v error -y -framerate "$4" -pattern_type glob -i "$OUT/frames/*.png" -an \
      -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv \
      -c:v libvpx-vp9 -b:v 0 -crf "$5" -g 999 -cpu-used 0 -deadline best -auto-alt-ref 1 -lag-in-frames 25 \
      -pass $pass -passlogfile "$OUT/pass" -f webm "$to"
  done
  cwebp -quiet -q 32 -m 6 "$(ls "$OUT"/frames/*.png | sed -n "$6p")" -o "site/media/$2.webp"
}
picture "$OUT/sorry.json" sorry 520x520 24 57 30
picture "$OUT/walk_bad.json" walk-bad 576x324 30 60 48
picture "$OUT/walk_good.json" walk-good 576x324 30 60 48
picture "$OUT/faces.json" faces 440x330 24 59 10
picture "$OUT/fight.json" fight 400x300 24 61 20
picture "$OUT/cat.json" cat 440x330 24 59 100
picture examples/painted.json painted 576x324 24 57 100
picture "$OUT/chart.json" chart 440x330 24 47 100
picture "$OUT/drink.json" drink 440x330 24 47 100

"$BM" render "$OUT/card.json" --frame 5 -o site/card.png
"$BM" render "$OUT/icon.json" --frame 0 -o "$OUT/icon.png"
ffmpeg -v error -y -i "$OUT/icon.png" -vf scale=180:180:flags=lanczos site/apple-touch-icon.png
"$BM" render "$OUT/icon.json" --frame 0 -o site/favicon.svg
