#!/bin/sh
# Builds bloodymary.dev into out/site: what is to be deployed, and nothing else.
# What agents read comes from the repository first, so that it cannot go stale: llms.txt, llms-full.txt, features.md, evidence.md,
# schema.json, skill/ and .well-known/ (what `npx skills add bloodymary.dev` reads), the numbers of the page,
# and /docs/ (site/docs.py). It fails when the documentation does not hold: a dead link, an example that `bm check` refuses, a field without a place.
# Run it after every change of the README, the guide, the skill, the engine or a page.
#
#   site/make.sh
#   site/make.sh pictures    draws the clips and stills of the documentation whose scene has changed
#   site/make.sh demo WIDE.mp4 PHONE.mp4 SCENE.json SECOND   also takes in the demo in both shapes, its captions from the lines of SCENE, and its stills at SECOND
#
# `BM` names the binary. The moving pictures of the start page come from examples/site/acts/build.sh.
set -eu
root="$(cd "$(dirname "$0")/.." && pwd)"
path() { case "$1" in /*) echo "$1" ;; *) echo "$PWD/$1" ;; esac; }
BM="${BM:-$root/out/bm}"
case "$BM" in */*) BM="$(path "$BM")" ;; esac
case "${1:-}" in ""|demo|pictures) ;; *) echo "site/make.sh: there is no '$1': demo, pictures or nothing" >&2; exit 2 ;; esac
if [ "${1:-}" = demo ]; then
  wide="$(path "$2")" phone="$(path "$3")" scene="$(path "$4")" second="$5"
fi
cd "$root"
if [ "${1:-}" = pictures ]; then exec python3 -B site/docs.py pictures "$BM"; fi
to=site/public

rm -rf "$to/skill"
mkdir -p "$to/skill" out
cp -R skills/bloodymary/SKILL.md skills/bloodymary/recipes skills/bloodymary/references skills/bloodymary/scripts "$to/skill/"
find "$to/skill" \( -name __pycache__ -o -name .DS_Store \) -prune -exec rm -rf {} +
"$BM" schema | python3 -c 'import json, sys; json.dump(json.load(sys.stdin), sys.stdout, separators=(",", ":"), ensure_ascii=False)' > "$to/schema.json"
python3 -B tools/docs.py --book
python3 -B site/make.py
BM="$BM" python3 -B site/capabilities.py
python3 -B examples/site/cards/cards_test.py
BM="$BM" python3 -B examples/site/cards/cards.py draw
python3 -B site/docs_test.py
python3 -B site/docs.py "$BM"
cp LICENSE "$to/LICENSE.txt"
cp brand/favicon.svg brand/favicon.ico brand/wordmark.svg "$to/"
cp brand/png/icon-180.png "$to/apple-touch-icon.png"

if [ "${1:-}" = demo ]; then
  # A file of the site may weigh 25 MiB at most, so the rate has a ceiling. AV1 is for whoever can play it, at half the weight
  for shape in demo demo-phone; do
    from="$wide" size=1920:1080 still=1280 rate=1900k
    if [ $shape = demo-phone ]; then from="$phone" size=720:1280 still=720 rate=850k; fi
    ffmpeg -v error -y -i "$from" -vf "scale=$size:flags=lanczos" -c:v libx264 -preset slow -crf 26 -maxrate $rate -bufsize 5000k -pix_fmt yuv420p -c:a aac -b:a 112k -movflags +faststart "$to/$shape.mp4"
    SVT_LOG=1 ffmpeg -v error -y -i "$from" -vf "scale=$size:flags=lanczos,format=yuv420p10le" -c:v libsvtav1 -preset 4 -crf 50 -g 240 -svtav1-params tune=0 -c:a aac -b:a 112k -movflags +faststart "$to/$shape-av1.mp4"
    ffmpeg -v error -y -ss "$second" -i "$from" -frames:v 1 -vf "scale=$still:-2" out/still.png
    cwebp -quiet -q 50 -m 6 out/still.png -o "$to/$shape.webp"
  done
  rm out/still.png
  python3 -B site/make.py captions "$scene"
fi

cd site
[ node_modules/.package-lock.json -nt package-lock.json ] || npm ci --no-audit --no-fund
rm -rf ../out/site
ASTRO_TELEMETRY_DISABLED=1 npx astro build
cd ..
find out/site -name .DS_Store -exec rm {} +
python3 -B site/make.py policy out/site
python3 -B examples/site/cards/cards.py prove out/site
python3 -B site/docs.py prove out/site "$BM"
for shape in demo demo-av1 demo-phone demo-phone-av1; do
  [ -f "$to/$shape.mp4" ] || echo "site/make.sh: there is no $shape.mp4 yet: run site/make.sh demo WIDE.mp4 PHONE.mp4 SCENE.json SECOND" >&2
done
find out/site -size +25M -exec echo "site/make.sh: too large to deploy:" {} \; >&2
