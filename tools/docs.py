"""Writes what is generated from the skill, which is the one home of the documentation:

  skills/bloodymary/references/licence.md  LICENSING.md, for the skill and the site
  skills/bloodymary/references/fields.md   every field, from the schema, tools/fields.txt and the answers of `bm check`
  docs/scene.md, docs/features.md          the references in one file, and the map
  cli/book.blood                           the skill inside the binary

  python3 tools/docs.py [BM]           BM is the binary to ask, out/bm by default
  python3 tools/docs.py --book         all but the fields; needs no binary
"""

import contextlib
import json
import pathlib
import re
import sys
import tempfile

sys.path.insert(0, str(pathlib.Path(__file__).parent))
sys.dont_write_bytecode = True
import ranges  # noqa: E402
from skill_files import FILES, RECIPES, ROOT, SKILL  # noqa: E402
REFS = SKILL / "references"
GUIDE = ["basics", "studio", "characters", "actions", "animals", "camera", "graphics", "effects", "sound", "rigs", "notes", "setup"]
SHOWN = {"Paint", "Attachment", "Action", "EffectKind", "Filter", "Form"}  # their variants are listed one by one
EVERY_ACTION = ("id", "start", "duration", "intensity")


def meanings():
    table = {}
    for line in (ROOT / "tools/fields.txt").read_text().splitlines():
        if line and not line.startswith("#"):
            key, unit, text = [c.strip() for c in line.split(" | ", 2)]
            table[key] = (unit, text)
    return table


def number(x):
    return f"{x:g}" if abs(x) < 1e6 else {1e6: "1e6", -1e6: "-1e6"}.get(x, f"{x:.0f}")


def kind(shape):
    if "$ref" in shape:
        return shape["$ref"].split("/")[-1]
    if "enum" in shape:
        return " ".join(str(v) for v in shape["enum"])
    options = [o for o in shape.get("anyOf", shape.get("oneOf", [])) if o.get("type") != "null"]
    if options:
        return " or ".join(dict.fromkeys(kind(o) for o in options))
    kinds = shape.get("type", "any")
    kinds = [k for k in (kinds if isinstance(kinds, list) else [kinds]) if k != "null"]
    if kinds == ["array"]:
        return f"[{kind(shape.get('items', {}))}]"
    if kinds == ["object"]:
        inner = shape.get("additionalProperties")
        return "{name: " + kind(inner) + "}" if isinstance(inner, dict) else "object"
    if "string" in kinds and "integer" in kinds:
        return "tick"
    return "/".join({"boolean": "true/false", "string": "text"}.get(k, k) for k in kinds)


def fields(bm):
    scenes = [p for p in (ROOT / "examples").rglob("*.json") if p.name not in ("joints.json",) and "emberfall" not in p.parts and p.stat().st_size < 700_000]
    scenes += [*(SKILL / f"recipes/{name}.json" for name in RECIPES), ROOT / "tools/probe.json"]
    with contextlib.ExitStack() as cleanup:
        tries = []
        for scene in snippets(REFS / "features.md"):
            with tempfile.NamedTemporaryFile("w", dir=ROOT, prefix=".try_", suffix=".json", delete=False) as file:
                path = pathlib.Path(file.name)
                cleanup.callback(path.unlink)
                file.write(scene)
                tries.append(path)
        schema, found, unasked, silent = ranges.find(bm, tries + scenes)
    known, missing, used = meanings(), [], set()
    out = ["# Every field of a scene", "",
           "Read this to look up a field: its type, default, range and unit.", "",
           "Written by `tools/docs.py` from the schema and the answers of `bm check`; do not edit it by hand. `bm features NAME` prints one part.", "",
           "Each line gives the **field**, its type, `= default`, the range that `bm check` accepts, the [unit] and a description. `!` marks required fields. A `tick` is a whole number, or a beat or moment such as `hello.end+4`. A `share` runs from 0 to 1. If no range is given, any value of the type is accepted, as long as names refer to something that exists.", ""]
    names = [n for n in schema.names if n not in SHOWN]
    out += ["Parts: " + " ".join(f"`{n}`" for n in names), ""]
    for name in names:
        part = schema.parts[name]
        out += [f"## {name}", ""]
        if part.get("description"):
            out += [" ".join(part["description"].split()), ""]
        tag = part.get("properties", {}).get("type", {}).get("const")
        if tag is not None:
            out += [f'Written with `"type": "{tag}"`' + (", and:" if len(part["properties"]) > 1 and not (name.startswith("Action.") and name != "Action.move") else "."), ""]
        if name.startswith("Action.") and name != "Action.move":
            rest = [f for f in part["properties"] if f not in EVERY_ACTION + ("type",)]
            out.append("`id`, `start`, `duration`, `intensity` as in every action (see `Action.move`; `intensity` 1, 0 to 2, times)" + (", and:" if rest else "."))
        for field, shape in part.get("properties", {}).items():
            if field == "type" and "const" in shape or name.startswith("Action.") and name != "Action.move" and field in EVERY_ACTION:
                continue
            key = next((k for k in (f"{name}.{field}", f"{name.split('.')[0]}.{field}", f"*.{field}") if k in known), None)
            used.add(key)
            unit, text = known.get(key, ("-", "-"))
            said = " ".join((shape.get("description") or "").split())
            text = said or ("" if text == "-" else text)
            if not text:
                missing.append(f"{name}.{field}")
            limits = next((f for f in [shape, *shape.get("anyOf", [])] if "minimum" in f), {})
            low_high = found.get((name, field)) or ((limits["minimum"], limits["maximum"]) if limits.get("maximum") is not None else None)
            default = shape.get("default")
            line = f"- **{field}**{'!' if field in part.get('required', []) else ''} {kind(shape)}"
            line += f" `= {json.dumps(default)}`" if default is not None else ""
            line += f", {number(low_high[0])} to {number(low_high[1])}" if low_high else ""
            line += f" [{unit}]" if unit != "-" else ""
            out.append(line + (f": {text}" if text else ""))
        out.append("")
    (REFS / "fields.md").write_text("\n".join(out).rstrip() + "\n")
    print(f"{len(found)} ranges; {len(unasked)} fields that no scene holds; {len(silent)} without a range")
    print("unasked:", " ".join(sorted(f"{a}.{b}" for a, b in unasked if a not in SHOWN)))
    print("silent:", " ".join(sorted(f"{a}.{b}" for a, b in silent)))
    print("unused meanings:", " ".join(sorted(k for k in known if k not in used)))
    if missing:
        sys.exit("no meaning, add it to tools/fields.txt: " + " ".join(missing))


def snippets(path):
    """Every snippet of the map in the scene of the `try` comment above it."""
    scene, found = None, []
    for line in path.read_text().splitlines():
        if line.startswith("<!-- try "):
            scene = line[len("<!-- try "):-len(" -->")]
        elif line.startswith("#"):
            scene = None
        elif scene and line.startswith("| ") and not line.startswith("| Feature"):
            found.append(scene.replace("@", line.strip("|").split(" | ")[1].strip().strip("`"), 1))
    return found


def guide():
    parts = ["# Writing scenes for `bm`\n\nWritten by `tools/docs.py` from `skills/bloodymary/references/`; change it there. The map of all features is `docs/features.md`, every field is in `skills/bloodymary/references/fields.md`.\n"]
    anchors = {}
    for name in GUIDE:
        text = (REFS / f"{name}.md").read_text()
        title = re.search(r"(?m)^# (.+)$", text)[1]
        anchors[name] = "#" + re.sub(r"[^\w\- ]", "", title.lower()).replace(" ", "-")
        parts.append(re.sub(r"(?m)^<!-- .* -->\n", "", text))
    whole = "\n".join(p.strip() + "\n" for p in parts)

    def chapter(match):
        name, fragment = match.groups()
        if name in anchors:
            return f"]({fragment or anchors[name]})"
        return f"](../skills/bloodymary/references/{name}.md{fragment or ''})"

    whole = re.sub(r"\]\(([\w-]+)\.md(#[^)]*)?\)", chapter, whole)
    (ROOT / "docs/scene.md").write_text(whole)
    (ROOT / "docs/features.md").write_text((REFS / "features.md").read_text())


def licence():
    """The chapter on the licence is LICENSING.md, with the line that every chapter begins with."""
    title, rest = (ROOT / "LICENSING.md").read_text().split("\n", 1)
    text = f"{title}\n\nRead this before you build an application on `bm`, or when your user asks what they may do with a video.\n{rest}"
    (REFS / "licence.md").write_text(text.replace("](LICENSE)", "](https://bloodymary.dev/LICENSE.txt)"))


def literal(text):
    return json.dumps(text, ensure_ascii=False).replace("$", "$$")


def book():
    files = FILES
    rows = "\n".join(f"    File {{ path: {literal(p.relative_to(SKILL).as_posix())}, text: {literal(p.read_text())} }}," for p in files)
    (ROOT / "cli/book.blood").write_text(f"""/// The skill inside the binary. Written by tools/docs.py from skills/bloodymary; do not change it by hand.
namespace bmcli.book

pub struct File {{ path: str, text: str }}

pub const FILES: [File; {len(files)}] = [
{rows}
]
""")


if __name__ == "__main__":
    if "--book" not in sys.argv:
        fields(sys.argv[1] if len(sys.argv) > 1 else str(ROOT / "out/bm"))
    licence()
    guide()
    book()
