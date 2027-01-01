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

# The tables of features and of commands are known by their columns: headings and sentences may be written anew
features, columns, lines = [], None, bm("features").splitlines()
for line, after in zip(lines, lines[1:] + [""]):
    cells = [c.strip() for c in line.strip().strip("|").split(" | ")]
    if after.startswith("|---"):
        columns = cells
    elif not line.startswith("|"):
        columns = None
    elif columns and columns[0] in ("Feature", "Command") and not line.startswith("|---"):
        name, *write, chapter = cells
        command = columns[0] == "Command"
        words = [] if command else [w.replace("_", " ") for w in re.findall("`([^`]+)`", name)]
        features.append({"name": name, "write": name.replace("`", "") if command else " | ".join(write).strip("`"), "words": words, "chapter": chapter})
kinds = lambda name: len(json.loads(bm("schema", "--part", name))["oneOf"])
words = lambda write: next(f["words"] for f in features if f["write"] == write)
counts = {"features": len(features), "actions": kinds("Action"), "poses": len(words('"pose": "@hero"')), "effects": kinds("EffectKind"), "creatures": len(set(words('"cast": "fox"') + words('"cast": "corgi"')))}
(HERE / "src/data/features.json").write_text(json.dumps({"counts": counts, "features": features}, indent=1, ensure_ascii=False) + "\n")
print(counts)
