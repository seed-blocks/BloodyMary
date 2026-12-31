"""The text half of make.sh: cuts llms.txt and llms-full.txt out of the repository, and writes the table of the page and the security policy."""

import base64
import gzip
import hashlib
import html
import io
import json
import pathlib
import re
import shutil
import sys
import tarfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
URL = "https://bloodymary.dev"
SKILL = ROOT / "skills/bloodymary"
INSTALL = re.search(r'INSTALL: str = "(.+?)"', (ROOT / "cli/guide.blood").read_text())[1]


def between(text, start, end):
    """What stands after `start` and before `end`. Fails when the source no longer has them."""
    return text.split(start, 1)[1].split(end, 1)[0].strip()


def slug(title):
    return re.sub(r"[^\w\- ]", "", title.lower()).replace(" ", "-")


def skill_files():
    """What the skill gives to agents: all of it but the evals."""
    return sorted(p for p in SKILL.rglob("*") if p.is_file() and "evals" not in p.parts and "__pycache__" not in p.parts and p.name != ".DS_Store")


def well_known():
    """/.well-known/ for `npx skills add`: the index 0.2.0 with one archive, and the older one with a list of files."""
    head = (SKILL / "SKILL.md").read_text().split("---")[1]
    name, description = (re.search(rf"(?m)^{k}: (.+)$", head)[1] for k in ("name", "description"))
    files = skill_files()
    new, old = SITE / ".well-known/agent-skills", SITE / ".well-known/skills"
    for folder in (new, old):
        shutil.rmtree(folder, ignore_errors=True)
        folder.mkdir(parents=True)
    raw = io.BytesIO()
    with tarfile.open(fileobj=raw, mode="w", format=tarfile.USTAR_FORMAT) as tar:
        for p in files:  # no times and owners, so that the same skill gives the same bytes
            entry = tarfile.TarInfo(p.relative_to(SKILL).as_posix())
            entry.size, entry.mode = p.stat().st_size, 0o755 if p.suffix == ".py" else 0o644
            tar.addfile(entry, io.BytesIO(p.read_bytes()))
    archive = gzip.compress(raw.getvalue(), 9, mtime=0)
    (new / f"{name}.tar.gz").write_bytes(archive)
    entry = {"name": name, "type": "archive", "description": description, "url": f"/.well-known/agent-skills/{name}.tar.gz", "digest": "sha256:" + hashlib.sha256(archive).hexdigest()}
    (new / "index.json").write_text(json.dumps({"$schema": "https://schemas.agentskills.io/discovery/0.2.0/schema.json", "skills": [entry]}, indent=2) + "\n")
    for p in files:
        to = old / name / p.relative_to(SKILL)
        to.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(p, to)
    listing = [p.relative_to(SKILL).as_posix() for p in files]
    (old / "index.json").write_text(json.dumps({"skills": [{"name": name, "description": description, "files": listing}]}, indent=2) + "\n")


def texts():
    readme = (ROOT / "README.md").read_text()
    features = (ROOT / "docs/features.md").read_text()
    what = between(readme, "`bm` is an animation engine for AI agents, written in the Blood programming language. ", "\n\n```sh")
    loop = between(readme, "```sh", "```")
    judged = "In a blind test (ten requests, 80 votes) films from the agent's own code won 52 to 28; by the rule fixed beforehand that shows no difference, but only just: a first count, before eight judge sessions were repeated, found code better (54 to 26)."
    first = re.search(r'(?s)priv fn first\(\) -> str \{ "(.*?)" \}', (ROOT / "cli/guide.blood").read_text())[1].replace("$INSTALL", INSTALL)
    areas = re.findall(r"(?m)^## (.+)$", features)[1:]
    lines = features.split("\n")
    kinds = []
    for area in areas:
        at = lines.index(f"## {area}")
        rows = []
        for line in lines[at + 1:]:
            if line.startswith("## "):
                break
            if line.startswith("| ") and not line.startswith(("| Feature", "| Command |")):
                rows.append(line.split(" | ")[0].strip("| ").split(":")[0].split(";")[0].replace("`", ""))
        kinds.append(f"- [{area}]({URL}/features.md#{slug(area)}): {'; '.join(rows[:6])}" + (" and more" if len(rows) > 6 else ""))
    refs = []
    for path in sorted((SKILL / "references").glob("*.md")):
        title = path.read_text().split("\n", 1)[0].lstrip("# ")
        refs.append(f"- [{title}]({URL}/skill/references/{path.name}): {'every field with type, default, range and unit' if path.stem == 'fields' else 'what to take first, starting values, the usual mistakes, and all of it'}")
    recipes = [f"- [{p.stem}]({URL}/skill/recipes/{p.name}): a whole scene that passes check and critique" for p in sorted((SKILL / "recipes").glob("*.json"))]
    (SITE / "llms.txt").write_text(f"""# BloodyMary (`bm`)

> An animation engine for AI agents, written in Blood, the programming language (https://github.com/anomalyco/blood). {what}

{first}

There is no public download of `bm` yet. `bm check`, `bm critique --full` and `bm render` are the loop:

```sh
{loop}
```

{judged} It was quicker to write with `bm`, and it won the request with animals. It lost most clearly with one character in two films. Take it for animals, type and charts, for overlays, for many versions and later changes, and when a film has to be made quickly.

## Skill

- [The skill]({URL}/skill/SKILL.md): a first film in one command, the loop, what loses a film. `{INSTALL}` installs the whole folder.
- [Everything in one file]({URL}/llms-full.txt): the skill, the map of features and all references
{chr(10).join(refs)}

## Features

- [The map]({URL}/features.md): one line for each feature, with its exact syntax
{chr(10).join(kinds)}

## Recipes

{chr(10).join(recipes)}

## Optional

- [What was measured]({URL}/evidence.md): films made with and without `bm`, judged blind, also where `bm` lost
- [JSON Schema of a scene]({URL}/schema.json): large; `bm schema --part Key` prints one definition
- [Blood](https://github.com/anomalyco/blood): the language that it is written in
""")
    (SITE / "features.md").write_text(re.sub(r"(?m)^<!-- try .* -->\n", "", features))
    (SITE / "evidence.md").write_text((ROOT / "docs/evidence.md").read_text())
    order = [SKILL / "SKILL.md", SKILL / "references/features.md"] + [p for p in sorted((SKILL / "references").glob("*.md")) if p.name != "features.md"]
    whole = [f"# BloodyMary (`bm`), everything to read\n\nAn animation engine for AI agents, written in Blood. The skill, the map of features, the references and every field. Start with {URL}/llms.txt if you only want to know whether to use it."]
    whole += [f"<!-- skill/{p.relative_to(SKILL).as_posix()} -->\n\n" + re.sub(r"(?m)^<!-- (try|shown:) .* -->\n", "", p.read_text()).strip() for p in order]
    (SITE / "llms-full.txt").write_text("\n\n".join(whole) + "\n")
    well_known()

    table(readme)
    policy()


def table(readme):
    """The table of the page and its caption, from README.md. A bold number there is the better one."""
    head, rows = between(readme, "blind judges.\n", "\n\nSo on ").split("\n|---|---|---|\n")
    rows, notes = rows.split("\n\n", 1)
    cells = lambda line: [c.strip() for c in line.strip().strip("|").split("|")]
    text = lambda s: re.sub(r"`(.+?)`", r"<code>\1</code>", html.escape(s, quote=False).replace("'", "’"))
    number = lambda c: f'<td class="won">{text(c[2:-2])}</td>' if c.startswith("**") else f"<td>{text(c)}</td>"
    body = "\n".join(f'      <tr><th scope="row">{text(name)}</th>{"".join(map(number, numbers))}</tr>' for name, *numbers in map(cells, rows.splitlines()))
    columns = "".join(f'<th scope="col">{text(c)}</th>' for c in cells(head.strip())[1:])
    page = SITE / "index.html"
    lines = sum(len(f.read_text().splitlines()) for d in ("engine", "cli") for f in (ROOT / d).glob("*.blood"))
    before, rest = re.sub(r"<!-- lines -->.*?<!-- /lines -->", f"<!-- lines -->{lines:,}<!-- /lines -->", page.read_text()).split("    <caption>", 1)
    after = rest.split("  </table>", 1)[1]
    page.write_text(f"""{before}    <caption>Ten requests, two films each, the same model, four blind judges, 1 January 2027. {text(notes)}</caption>
    <thead>
      <tr><td></td>{columns}</tr>
    </thead>
    <tbody>
{body}
    </tbody>
  </table>{after}""")


def policy():
    """The content security policy in _headers: this site only, and of what stands inside the pages only what stands there now."""
    pages = [(SITE / p).read_text() for p in ("index.html", "404.html")]
    hashes = lambda tag: " ".join(f"'sha256-{base64.b64encode(hashlib.sha256(s.encode()).digest()).decode()}'" for p in pages for s in re.findall(rf"<{tag}>(.*?)</{tag}>", p, re.S))
    rule = f"default-src 'none'; img-src 'self'; media-src 'self'; font-src 'self'; style-src {hashes('style')}; script-src {hashes('script')}; base-uri 'none'; form-action 'none'; frame-ancestors 'none'"
    headers = SITE / "_headers"
    headers.write_text(re.sub(r"(?m)^  Content-Security-Policy: .*$", lambda _: f"  Content-Security-Policy: {rule}", headers.read_text()))


def captions(path):
    film = json.loads(pathlib.Path(path).read_text())
    fps, beats, audio = film["canvas"]["fps"], film["beats"], film["audio"]
    cues = [(l["start"], l["start"] + max(36, 3 * len(l["text"])), l["text"].replace("B M", "bm")) for l in film["lines"]]
    cues += [(t["start"], t["start"] + 60, "[a cheerful stroll plays]") for t in audio["tracks"][:1]]
    cues += [(audio["music"]["start"], audio["music"]["start"] + 60, "[fast, heroic music]"), (beats["ride"], beats["ride"] + 60, "[hooves]")]
    cues.sort()
    stamp = lambda t: f"{int(t // fps // 60):02}:{t / fps % 60:06.3f}"
    ends = [min(c[1], n) for c, n in zip(cues, [c[0] for c in cues[1:]] + [film["duration"]])]
    (SITE / "film.vtt").write_text("WEBVTT\n\n" + "\n".join(f"{stamp(a)} --> {stamp(b)}\n{text}\n" for (a, _, text), b in zip(cues, ends)))


if sys.argv[1:2] == ["captions"]:
    captions(sys.argv[2])
else:
    texts()
