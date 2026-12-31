#!/bin/sh
# Draws the first screen of bloodymary.dev into site/public/media: a film and two stills for a wide and for a tall window, and the paper that goes on below it.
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
OUT=out/hero to=site/public/media
mkdir -p "$OUT" "$to"
python3 -B examples/site/hero.py "$OUT" "$MARY" "$BM"
REST=7.5 FPS=24  # the loop begins where the melted half second ends
for shape in wide tall; do
  size=1600x1000 film=1440:900 fold=600
  if [ $shape = tall ]; then size=780x1560 film=720:1440 fold=900; fi
  dir="$OUT/$shape.frames"
  rm -rf "$dir"
  mkdir "$dir"
  "$BM" critique "$OUT/hero-$shape.json" > "$OUT/critique-$shape.txt" || true
  "$BM" render "$OUT/hero-$shape.json" --size $size -o "$dir/%04d.png"
  # The lower part of the empty sheet, first upside down and then upright: it joins the picture above it and itself without a seam
  "$BM" render "$OUT/paper-$shape.json" --size $size --frame 0 -o "$OUT/paper.png"
  ffmpeg -v error -y -i "$OUT/paper.png" -vf "crop=iw:$fold:0:ih-$fold,split[a][b];[a]vflip[f];[f][b]vstack" "$OUT/paper-$shape.png"
  cwebp -quiet -q "${PAPER:-40}" -m 6 "$OUT/paper-$shape.png" -o "$to/paper-$shape.webp"
  # And its torn lower end, which fades in over the paper above it
  "$BM" render "$OUT/paper-$shape.json" --size $size --frame 1 -o "$OUT/end.png"
  ffmpeg -v error -y -i "$OUT/end.png" -vf "crop=iw:200:0:ih-200,format=rgba,geq=r='r(X,Y)':g='g(X,Y)':b='b(X,Y)':a='255*min(1,Y/100)'" "$OUT/end-$shape.png"
  cwebp -quiet -q 60 -alpha_q 60 -m 6 "$OUT/end-$shape.png" -o "$to/end-$shape.webp"
  # 0 to 252, then 12 frames in which the end turns into the frames from `rest` on
  ffmpeg -v error -y -framerate $FPS -i "$dir/%04d.png" -framerate $FPS -start_number "${START:-168}" -i "$dir/%04d.png" -filter_complex \
    "[0]split[a][b];[a]trim=end_frame=240,setpts=PTS-STARTPTS[body];[b]trim=start_frame=240:end_frame=252,setpts=PTS-STARTPTS[tail];[1]trim=end_frame=12,setpts=PTS-STARTPTS[head];[tail][head]xfade=transition=fade:duration=0.5:offset=0[seam];[body][seam]concat=n=2,scale=out_color_matrix=bt709:out_range=tv,format=yuv444p10le,setparams=colorspace=bt709:color_primaries=bt709:color_trc=bt709:range=tv[v]" \
    -map "[v]" -c:v ffv1 "$OUT/$shape.mkv"
  colour="-colorspace bt709 -color_primaries bt709 -color_trc bt709 -force_key_frames $REST -movflags +faststart"
  # AV1 for most, H.264 for older Apple devices. Ten bits, because the paper is one long soft gradient
  SVT_LOG=1 ffmpeg -v error -y -i "$OUT/$shape.mkv" -an -vf scale=$film:flags=lanczos,format=yuv420p10le -c:v libsvtav1 -preset 3 -crf "${CRF:-54}" -g 999 -svtav1-params tune=0 $colour "$to/hero-$shape-av1.mp4"
  ffmpeg -v error -y -i "$OUT/$shape.mkv" -an -vf scale=$film:flags=lanczos -c:v libx264 -preset veryslow -crf 34 -pix_fmt yuv420p $colour "$to/hero-$shape.mp4"
  cwebp -quiet -q 62 -m 6 "$dir/0000.png" -o "$to/hero-$shape-first.webp"
  cwebp -quiet -q 62 -m 6 "$dir/0199.png" -o "$to/hero-$shape.webp"
done
