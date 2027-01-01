"""The public skill, also for builds from a source archive without git."""

import pathlib
import shutil
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills/bloodymary"
RECIPES = "chart chart_bars creature dialogue dog fight liquid logo loop lower_third presenter product promo vertical".split()
CHAPTERS = """
actions animals basics camera characters effects features fields graphics
guide-character guide-chart guide-explainer guide-fight guide-import guide-logo guide-puppet guide-vertical guide-voice
licence limits notes prompt-models prompt-originals prompts recipes rigs setup sound sprites start studio
""".split()
REFERENCES = [SKILL / f"references/{name}.md" for name in CHAPTERS]
FILES = [SKILL / "SKILL.md", *(SKILL / f"recipes/{name}.json" for name in RECIPES),
         *REFERENCES, SKILL / "scripts/bmkit.py", SKILL / "scripts/moment.py"]

# Check before even generating the licence and field reference in place.
for path in [SKILL.parent, SKILL, *{p.parent for p in FILES}, *FILES]:
    if path.is_symlink():
        raise SystemExit(f"refusing linked skill path: {path}")


def copy_skill(folder):
    for path in FILES:
        to = folder / path.relative_to(SKILL)
        to.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(path, to)


if __name__ == "__main__":
    copy_skill(pathlib.Path(sys.argv[1]))
