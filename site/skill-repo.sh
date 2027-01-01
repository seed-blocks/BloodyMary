#!/bin/sh
# Puts the skill alone into out/skill-repo, ready to become a public repository for skills.sh:
# the skill, the licence and a README. It creates no repository and sends nothing.
set -eu
cd "$(dirname "$0")/.."
to=out/skill-repo
rm -rf "$to"
mkdir -p "$to/skills"
cp -R skills/bloodymary "$to/skills/bloodymary"
rm -rf "$to/skills/bloodymary/evals"
find "$to" \( -name __pycache__ -o -name .DS_Store \) -prune -exec rm -rf {} +
cp LICENSE "$to/LICENSE"
cat > "$to/README.md" <<'TEXT'
# The BloodyMary skill

Teaches AI agents to make animated films with `bm`, an animation engine written in [Blood](https://github.com/anomalyco/blood): characters that walk, talk and act, animals, fights, moving type, charts, liquids, sound and voice, from one JSON scene.

```sh
npx skills add bloodymary.dev
```

It works for Claude Code, Codex, Cursor, Gemini CLI, omp and every other agent that reads `SKILL.md`. The skill holds everything: what to take first, tested recipes, the map of all features and every field with its range.

**`bm` itself has no public download yet.** Without it the skill cannot make a film. https://bloodymary.dev/llms.txt says how things stand.

Copyright 2026 Seed Blocks Pty Ltd. Modified MIT License: a commercial application built on `bm` needs a licence, https://bloodymary.dev/docs/licence/. This repository is written from the one of the engine by `site/skill-repo.sh`; changes made here are lost.
TEXT
echo "wrote $to: $(find "$to" -type f | wc -l | tr -d ' ') files"
