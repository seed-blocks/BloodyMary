#!/bin/sh
# Writes what agents read on bloodymary.dev from the repository, so that it cannot go stale:
# llms.txt, llms-full.txt, features.md, evidence.md, schema.json, skill/, .well-known/ (what `npx skills add bloodymary.dev` reads),
# the table of the page and the security policy.
# Then it puts what is to be deployed, and nothing else, into out/site.
# Run it after every change of the README, the guide, the skill, the engine or a page.
#
#   site/make.sh
#   site/make.sh film FILM.mp4 LAUNCH   also takes in the film and its captions; LAUNCH is the folder with its launch.json
#
# `BM` names the binary. The moving pictures come from examples/site/render.sh.
set -eu
root="$(cd "$(dirname "$0")/.." && pwd)"
path() { case "$1" in /*) echo "$1" ;; *) echo "$PWD/$1" ;; esac; }
BM="${BM:-$root/out/bm}"
case "$BM" in */*) BM="$(path "$BM")" ;; esac
if [ "${1:-}" = film ]; then
  film="$(path "$2")"
  launch="$(path "$3")/launch.json"
fi
cd "$root"

rm -rf site/skill
mkdir -p site/skill out
cp -R skills/bloodymary/SKILL.md skills/bloodymary/recipes skills/bloodymary/references skills/bloodymary/scripts site/skill/
find site/skill \( -name __pycache__ -o -name .DS_Store \) -prune -exec rm -rf {} +
"$BM" schema | python3 -c 'import json, sys; json.dump(json.load(sys.stdin), sys.stdout, separators=(",", ":"), ensure_ascii=False)' > site/schema.json
python3 -B tools/docs.py --book
python3 -B site/make.py

if [ "${1:-}" = film ]; then
  ffmpeg -v error -y -i "$film" -c:v libx264 -preset slow -crf 25 -pix_fmt yuv420p -c:a aac -b:a 128k -movflags +faststart site/film.mp4
  python3 -B site/make.py captions "$launch"
  # The still: Mary and her wave under the moon, one second into the ride.
  at=$(python3 -c 'import json, sys; d = json.load(open(sys.argv[1])); print(d["beats"]["ride"] / d["canvas"]["fps"] + 1.1)' "$launch")
  ffmpeg -v error -y -ss "$at" -i "$film" -frames:v 1 -vf scale=1280:-2 out/film.png
  cwebp -quiet -q 32 -m 6 out/film.png -o site/film.webp
fi

rm -rf out/site
cp -R site out/site
rm out/site/make.sh out/site/skill-repo.sh out/site/make.py out/site/README.md
find out/site \( -name __pycache__ -o -name .DS_Store \) -prune -exec rm -rf {} +
[ -f site/film.mp4 ] || echo "site/make.sh: out/site has no film.mp4 yet: run site/make.sh film FILM.mp4 examples/launch" >&2
