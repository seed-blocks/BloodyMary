"""What `bm` says about itself, for the page of capabilities: every line of `bm features`, and how many there are of what.

    BM=out/bm python3 capabilities.py      writes src/data/features.json
"""
import json
import os
import pathlib
import re
import subprocess

HERE = pathlib.Path(__file__).resolve().parent
BM = os.environ.get("BM", str(HERE.parent / "out/bm"))
bm = lambda *args: subprocess.run([BM, *args], check=True, capture_output=True, text=True).stdout

features, part = [], ""
for line in bm("features").splitlines():
    if line.startswith("## "):
        part = line[3:]
    elif line.startswith("| ") and part != "I want to ..." and not line.startswith(("| Feature |", "| Command |", "|---")):
        name, *_, chapter = [c.strip() for c in line.strip().strip("|").split(" | ")]
        words = [] if part == "Commands" else [w.replace("_", " ") for w in re.findall("`([^`]+)`", name)]
        features.append({"name": name, "words": words, "chapter": chapter})
kinds = lambda name: len(json.loads(bm("schema", "--part", name))["oneOf"])
words = lambda start: next(f["words"] for f in features if f["name"].startswith(start))
counts = {"features": len(features), "actions": kinds("Action"), "poses": len(words("a pose: ")), "effects": kinds("EffectKind"), "creatures": len(set(words("an animal: ") + words("a breed: ")))}
(HERE / "src/data/features.json").write_text(json.dumps({"counts": counts, "features": features}, indent=1, ensure_ascii=False) + "\n")
print(counts)
