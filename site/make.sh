#!/bin/sh
# Writes what agents read on bloodymary.dev from the repository, so that it cannot go stale:
# llms.txt, llms-full.txt, schema.json and skill/. Run it after every change of the README, the guide, the skill or the engine.
#
#   site/make.sh
#   site/make.sh film FILM.mp4 LAUNCH   also takes in the film and its captions; LAUNCH is the folder with its launch.json
#
# The moving pictures come from examples/site/render.sh.
set -eu
cd "$(dirname "$0")/.."
BM="${BM:-out/bm}"

rm -rf site/skill
mkdir -p site/skill
cp -R skills/bloodymary/SKILL.md skills/bloodymary/assets skills/bloodymary/references skills/bloodymary/scripts site/skill/
find site/skill \( -name __pycache__ -o -name .DS_Store \) -prune -exec rm -rf {} +
"$BM" schema | python3 -c 'import json, sys; json.dump(json.load(sys.stdin), sys.stdout, separators=(",", ":"), ensure_ascii=False)' > site/schema.json
python3 site/make.py

if [ "${1:-}" = film ]; then
  ffmpeg -v error -y -i "$2" -c:v libx264 -preset slow -crf 25 -pix_fmt yuv420p -c:a aac -b:a 128k -movflags +faststart site/film.mp4
  python3 site/make.py captions "$3/launch.json"
  # The still: Mary and her wave under the moon, one second into the ride.
  at=$(python3 -c 'import json, sys; d = json.load(open(sys.argv[1])); print(d["beats"]["ride"] / d["canvas"]["fps"] + 1.1)' "$3/launch.json")
  ffmpeg -v error -y -ss "$at" -i "$2" -frames:v 1 -vf scale=1280:-2 out/film.png
  cwebp -quiet -q 32 -m 6 out/film.png -o site/film.webp
fi
