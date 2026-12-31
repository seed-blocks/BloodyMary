#!/bin/sh
# Draws every moving picture of bloodymary.dev into site/media, the link card and the icon into site/.
#
#   examples/site/render.sh           all of them
#   examples/site/render.sh casting   one room or one clip again, after a change of its scene or of the cast
#
# `BM` names the binary and `LAUNCH` the folder of the launch film. Needs ffmpeg and cwebp. Run site/make.sh afterwards.
set -eu
root="$(cd "$(dirname "$0")/../.." && pwd)"
BM="${BM:-$root/out/bm}"
LAUNCH="${LAUNCH:-$root/examples/launch}"
case "$BM" in /*) ;; */*) BM="$PWD/$BM" ;; esac
case "$LAUNCH" in /*) ;; *) LAUNCH="$PWD/$LAUNCH" ;; esac
cd "$root"
OUT=out/pictures
only="${1:-}"
mkdir -p "$OUT" site/media
python3 -B examples/site/pictures.py "$LAUNCH" "$OUT"
wanted() { [ -z "$only" ] || [ "$only" = "$1" ]; }

# A room as film and still, wide and tall. The film has a key frame at the tick when Mary comes through, so that the page can go there at once.
# room, size wide, size tall, compression, frame of the still
room() {
  wanted "$1" || return 0
  for shape in wide tall; do
    name="$1-$shape" size="$2"
    [ $shape = wide ] || size="$3"
    dir="$OUT/$name.frames"
    rm -rf "$dir"
    mkdir "$dir"
    "$BM" render "$OUT/$name.json" --size "$size" -o "$dir/%04d.png"
    falls="$(python3 -c 'import json, sys; print(json.load(open(sys.argv[1])).get(sys.argv[2], 0))' "$OUT/falls.json" "$name")"
    for pass in 1 2; do
      if [ $pass = 1 ]; then to=/dev/null; else to="site/media/$name.webm"; fi
      ffmpeg -v error -y -framerate 24 -pattern_type glob -i "$dir/*.png" -an \
        -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv \
        -c:v libvpx-vp9 -b:v 0 -crf "$4" -g 999 -force_key_frames "$falls" -cpu-used 1 -row-mt 1 -deadline good -auto-alt-ref 1 -lag-in-frames 25 \
        -pass $pass -passlogfile "$dir/pass" -f webm "$to"
    done
    cwebp -quiet -q 46 -m 6 "$(ls "$dir"/*.png | sed -n "$5p")" -o "site/media/$name.webp"
    rm -rf "$dir"
  done
}

# A figure without a wall: its frames side by side in one transparent picture.
# clip, first tick, ticks, step, columns, size of a frame, compression
clip() {
  wanted "$1" || return 0
  dir="$OUT/$1.frames"
  rm -rf "$dir"
  mkdir "$dir"
  "$BM" render "$OUT/$1.json" --frames "$2:$(($2 + $3))" --size "$6" -o "$dir/%04d.png"
  ffmpeg -v error -y -pattern_type glob -i "$dir/*.png" -vf "select=not(mod(n\,$4)),format=rgba,tile=$5x$((($3 / $4 + $5 - 1) / $5)):color=black@0" -frames:v 1 -update 1 "$dir/all.png"
  cwebp -quiet -q "$7" -alpha_q 60 -m 6 "$dir/all.png" -o "site/media/$1.webp"
  rm -rf "$dir"
}

still() {
  wanted "$1" || return 0
  "$BM" render "$OUT/$1.json" --frame "$2" -o "$3"
}

room roof 1600x1000 720x1000 48 6
room cinema 1600x560 720x640 48 6
room critic 1600x560 720x640 48 88
room casting 1600x560 720x640 48 20
room gym 1600x560 720x640 48 30
room gallery 1600x560 720x640 48 112
room shop 1600x560 720x640 48 70
room accounts 1600x560 720x640 48 70
room bar 1600x560 720x640 48 20
room thanks 1600x560 720x640 48 126

clip fall 80 20 1 5 450x550 58
clip rise 48 24 2 6 450x550 52
clip hover 48 48 2 6 450x550 52
clip hang 48 48 2 6 450x550 52
clip splash 0 28 2 7 450x550 45
clip float 0 48 2 6 450x550 45
clip dust 0 28 2 7 360x440 40
clip corn 0 24 2 6 270x330 50
clip bulb 0 24 2 6 270x330 50
clip tux 0 48 2 6 270x330 50

# Mary in the red, for those without scripts.
if wanted float; then
  "$BM" render "$OUT/float.json" --size 450x550 --frame 24 -o "$OUT/landed.png"
  cwebp -quiet -q 50 -m 6 "$OUT/landed.png" -o site/media/landed.webp
fi
# The noises of the gym, up to the tick when Mary comes through.
if wanted gym; then
  "$BM" render "$OUT/gym-wide.json" --frames 0:150 -o "$OUT/gym.wav"
  ffmpeg -v error -y -i "$OUT/gym.wav" -c:a aac -b:a 96k -movflags +faststart site/media/gym.m4a
fi

still hole 0 site/media/hole.svg
still notch 0 site/media/notch.svg
still wave 0 site/media/wave.svg
still card 60 site/card.png
if wanted icon; then
  still icon 0 "$OUT/icon.png"
  ffmpeg -v error -y -i "$OUT/icon.png" -vf scale=180:180:flags=lanczos site/apple-touch-icon.png
  still icon 0 site/favicon.svg
fi

# The page wants to know when Mary comes through each room.
python3 - "$OUT/falls.json" <<'END'
import pathlib, re, sys
page = pathlib.Path("site/index.html")
page.write_text(re.sub(r"(?m)const FALLS = \{.*?\};", lambda _: f"const FALLS = {pathlib.Path(sys.argv[1]).read_text()};", page.read_text()))
END
