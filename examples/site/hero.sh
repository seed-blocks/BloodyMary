#!/bin/sh
# Draws the first screen of bloodymary.dev into site/media: a film and two stills for a wide and for a tall window.
#
#   examples/site/hero.sh
#
# The film plays once to the beat `rest`; from there to its end it repeats, and its last half second melts into the beginning of that part.
# Needs ffmpeg and cwebp. `BM` names the binary and `MARY` the pack with her rig and its skin `sketch`.
set -eu
root="$(cd "$(dirname "$0")/../.." && pwd)"
BM="${BM:-$root/out/bm}"
MARY="${MARY:-$root/examples/mary/mary.json}"
cd "$root"
OUT=out/hero
mkdir -p "$OUT" site/media
python3 -B examples/site/hero.py "$OUT" "$MARY"
REST=7.5 FPS=24  # the loop begins where the melted half second ends
for shape in wide tall; do
  size=1600x1000 film=1440:900
  if [ $shape = tall ]; then size=780x1560 film=720:1440; fi
  dir="$OUT/$shape.frames"
  rm -rf "$dir"
  mkdir "$dir"
  "$BM" render "$OUT/hero-$shape.json" --size $size -o "$dir/%04d.png"
  # 0 to 252, then 12 frames in which the end turns into the frames from `rest` on
  ffmpeg -v error -y -framerate $FPS -i "$dir/%04d.png" -framerate $FPS -start_number "${START:-168}" -i "$dir/%04d.png" -filter_complex \
    "[0]split[a][b];[a]trim=end_frame=240,setpts=PTS-STARTPTS[body];[b]trim=start_frame=240:end_frame=252,setpts=PTS-STARTPTS[tail];[1]trim=end_frame=12,setpts=PTS-STARTPTS[head];[tail][head]xfade=transition=fade:duration=0.5:offset=0[seam];[body][seam]concat=n=2,format=yuv420p,scale=out_color_matrix=bt709:out_range=tv[v]" \
    -map "[v]" -c:v ffv1 "$OUT/$shape.mkv"
  for pass in 1 2; do
    if [ $pass = 1 ]; then to=/dev/null; else to="site/media/hero-$shape.webm"; fi
    ffmpeg -v error -y -i "$OUT/$shape.mkv" -an -vf scale=$film:flags=lanczos -c:v libvpx-vp9 -b:v 0 -crf "${CRF:-52}" -g 999 -force_key_frames "$REST" -cpu-used 1 -row-mt 1 -deadline good -auto-alt-ref 1 -lag-in-frames 25 \
      -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -pass $pass -passlogfile "$dir/pass" -f webm "$to"
  done
  ffmpeg -v error -y -i "$OUT/$shape.mkv" -an -vf scale=$film:flags=lanczos -c:v libx264 -preset slow -crf 30 -pix_fmt yuv420p -force_key_frames "$REST" -movflags +faststart "site/media/hero-$shape.mp4"
  first="$(ls "$dir"/*.png | sed -n 1p)" last="$(ls "$dir"/*.png | sed -n 200p)"
  cwebp -quiet -q 62 -m 6 "$first" -o "site/media/hero-$shape-first.webp"
  cwebp -quiet -q 62 -m 6 "$last" -o "site/media/hero-$shape.webp"
done
