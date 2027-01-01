"""The text half of make.sh: cuts llms.txt and llms-full.txt out of the repository, and writes the numbers of the page and the security policy.

    make.py                  the texts for agents, and src/data/measured.json
    make.py captions SCENE   demo.vtt, from the lines of the demo
    make.py policy FOLDER    what needs all built pages in FOLDER: the security policy, in its _headers, and sitemap.xml
"""

import base64
import datetime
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

sys.dont_write_bytecode = True
import docs  # noqa: E402
from skill_files import FILES, RECIPES, REFERENCES, SKILL, copy_skill  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = ROOT / "site/public"
URL = "https://bloodymary.dev"
INSTALL = re.search(r'INSTALL: str = "(.+?)"', (ROOT / "cli/guide.blood").read_text())[1]


def between(text, start, end):
    """What stands after `start` and before `end`. Fails when the source no longer has them."""
    return text.split(start, 1)[1].split(end, 1)[0].strip()


def slug(title):
    return re.sub(r"[^\w\- ]", "", title.lower()).replace(" ", "-")


def when(name):
    """The line of a page that says when to read it."""
    path = SKILL / f"references/{name}.md"
    return docs.WHEN[name] if name in docs.WHEN else next(l for l in path.read_text().split("\n")[1:] if l.strip())


def well_known():
    """/.well-known/ for `npx skills add`: the index 0.2.0 with one archive, and the older one with a list of files."""
    head = (SKILL / "SKILL.md").read_text().split("---")[1]
    name, description = (re.search(rf"(?m)^{k}: (.+)$", head)[1] for k in ("name", "description"))
    files = FILES
    public = SITE / "skill"
    if public.exists():
        shutil.rmtree(public)
    copy_skill(public)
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
    copy_skill(old / name)
    listing = [p.relative_to(SKILL).as_posix() for p in files]
    (old / "index.json").write_text(json.dumps({"skills": [{"name": name, "description": description, "files": listing}]}, indent=2) + "\n")


def texts():
    readme = (ROOT / "README.md").read_text()
    features = (ROOT / "docs/features.md").read_text()
    what = between(readme, "`bm` is a character animation and rigging engine for AI agents, written in the Blood programming language. ", "\n\n```sh")
    loop = between(readme, "```sh", "```")
    judged = "In a blind test (ten requests, 80 votes) videos from the agent's own code won 52 to 28; by the rule fixed beforehand that shows no difference, but only just: a first count, before eight judge sessions were repeated, found code better (54 to 26)."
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
    pages = []
    for title, names in docs.SECTIONS:
        pages += ["", f"### {title}", ""] + [f"- [{label}]({URL}/docs/{name}.md): {docs.brief(when(name))}" for name, label in names.items()]
    recipes = [f"- [{name}]({URL}/docs/recipes/{name}.md): what it shows, what to change first, and the whole scene" for name in RECIPES]
    (SITE / "llms.txt").write_text(f"""# BloodyMary (`bm`)

> A character animation and rigging engine for AI agents, written in Blood, the programming language (https://github.com/anomalyco/blood). {what}

{first}

Get `bm`: `curl -fL https://github.com/seed-blocks/BloodyMary/releases/download/v0.2.3/bm-0.2.3-PLATFORM.tar.gz | tar xz`, where PLATFORM is `macos-arm64` (macOS 15 or newer), `linux-x86_64` or `linux-arm64`, then put `bm-0.2.3-PLATFORM/bm` on your PATH. On Windows unpack `bm-0.2.3-windows-x86_64.zip` from the same address. On another system, for example an Intel Mac, build it from https://github.com/seed-blocks/BloodyMary with Blood 0.0.28; that is not tested. Making videos with it is free, for commercial purposes too. A commercial application built on `bm` needs a licence from Seed Blocks Pty Ltd ({URL}/docs/licence/). `bm check`, `bm critique --full` and `bm render` are the loop:

```sh
{loop}
```

{judged} It was quicker to write with `bm`, and it won the request with animals. It lost most clearly with one character in two videos. Take it for animals, type and charts, for overlays, for many versions and later changes, and when a video has to be made quickly.

## Skill

- [The skill]({URL}/skill/SKILL.md): a first demo in one command, the loop, what loses a video. `{INSTALL}` installs the whole folder.
- [Everything in one file]({URL}/llms-full.txt): the skill, the map of features and all references

## Documentation

Each page is Markdown at the address below, and a page for a browser without the `.md`. [All pages]({URL}/docs.md). To find one feature, field, code or command: [index.json]({URL}/docs/index.json), with the words, the page, the anchor and an example of each.
{chr(10).join(pages)}

## Features

- [The map]({URL}/features.md): one line for each feature, with its exact syntax
{chr(10).join(kinds)}

## Recipes

{chr(10).join(recipes)}

## Optional

- [What was measured]({URL}/evidence.md): videos made with and without `bm`, judged blind, also where `bm` lost
- [JSON Schema of a scene]({URL}/schema.json): large; `bm schema --part Key` prints one definition
- [Blood](https://github.com/anomalyco/blood): the language that it is written in
""")
    (SITE / "features.md").write_text(re.sub(r"(?m)^<!-- try .* -->\n", "", features))
    (SITE / "evidence.md").write_text((ROOT / "docs/evidence.md").read_text())
    order = [SKILL / "SKILL.md", SKILL / "references/features.md"] + [p for p in REFERENCES if p.name != "features.md"]
    whole = [f"# BloodyMary (`bm`), everything to read\n\nA character animation and rigging engine for AI agents, written in Blood. The skill, the map of features, the references and every field. Start with {URL}/llms.txt if you only want to know whether to use it."]
    whole += [f"<!-- skill/{p.relative_to(SKILL).as_posix()} -->\n\n" + re.sub(r"(?m)^<!-- .* -->\n", "", p.read_text()).strip() for p in order]
    # The address for licences stands on one page only, where fewer machines collect it
    (SITE / "llms-full.txt").write_text(re.sub(r"\[\S+@seedblocks\.com\]\(mailto:\S+?\)", f"the address on {URL}/docs/licence/", "\n\n".join(whole)) + "\n")
    well_known()

    measured(readme)


def measured(readme):
    """The table of the page and the size of the engine, from README.md and the sources. A bold number there is the better one."""
    head, rest = between(readme, "blind judges.\n", "\n\nSo on ").split("\n|---|---|---|\n")
    rows, notes = rest.split("\n\n", 1)
    cells = lambda line: [c.strip() for c in line.strip().strip("|").split("|")]
    text = lambda s: s.replace("'", "’").replace("`", "")
    value = lambda c: {"text": text(c.strip("*")), "won": c.startswith("**")}
    lines = sum(len(f.read_text().splitlines()) for d in ("engine", "cli") for f in (ROOT / d).glob("*.blood"))
    found = {"lines": lines, "columns": [text(c) for c in cells(head.strip())[1:]], "rows": [{"name": text(name), "values": [value(n) for n in numbers]} for name, *numbers in map(cells, rows.splitlines())], "notes": text(notes)}
    (ROOT / "site/src/data/measured.json").write_text(json.dumps(found, indent=2, ensure_ascii=False) + "\n")


def policy(folder):
    """The content security policy: this site only, and of what stands inside the pages only what stands there now.
    With an id in analytics.js also what Google Analytics needs.
    Outside the documentation also what the player of YouTube needs: the card after the demo has one, even when the demo itself is our own copy.
    The documentation has its own, so that neither line grows too long with the hashes of the other."""
    more = analytics()
    pages = {p.relative_to(folder).as_posix(): p.read_text() for p in sorted(folder.rglob("*.html"))}
    for name, page in pages.items():
        found = re.search(r"<[^>]+ (style|on\w+)=[^>]*>", page)
        assert not found, f"{name}: a style or a handler inside a tag needs unsafe-inline: {found[0][:120]}"
    headers = folder / "_headers"
    text = headers.read_text()
    for word, mine in (("{policy}", [p for n, p in pages.items() if not n.startswith("docs/")]), ("{docs}", [p for n, p in pages.items() if n.startswith("docs/")])):
        hashes = lambda found: "".join(f" 'sha256-{h}'" for h in sorted({base64.b64encode(hashlib.sha256(s.encode()).digest()).decode() for s in found if s}))
        styles = hashes(s for p in mine for s in re.findall(r"<style[^>]*>(.*?)</style>", p, re.S))
        scripts = hashes(s for p in mine for kind, s in re.findall(r"<script([^>]*)>(.*?)</script>", p, re.S) if "ld+json" not in kind)
        tube = word == "{policy}"
        rule = f"default-src 'none'; img-src 'self'{more['img']}; media-src 'self'; font-src 'self'; connect-src 'self'{more['connect']}; style-src 'self'{styles}; script-src 'self'{more['script']}{' https://www.youtube.com' if tube else ''}{scripts}; {'frame-src https://www.youtube-nocookie.com; ' if tube else ''}base-uri 'none'; form-action 'none'; frame-ancestors 'none'"
        assert text.count(word) == 1
        text = text.replace(word, rule)
    long = [l[:60] for l in text.split("\n") if len(l) > 2000]
    assert not long, f"Cloudflare takes lines of 2000 characters at most: {long}"
    headers.write_text(text)


def analytics():
    """The sources of src/data/analytics.js, each with a space before it; nothing while it has no id."""
    text = (ROOT / "site/src/data/analytics.js").read_text()
    on = re.search(r'(?m)^export const id = "(G-\w+)?";', text)[1]
    listed = {kind: re.findall(r'"(.+?)"', row) for kind, row in re.findall(r"(?m)^\s*(\w+): \[(.+)\],$", between(text, "export const sources = {", "\n};") + "\n")}
    assert set(listed) == {"script", "connect", "img"}
    return {kind: "".join(f" {u}" for u in urls) if on else "" for kind, urls in listed.items()}


def sitemap(folder):
    """One sitemap.xml over all pages that may be found. Each must have a title, a description and an address of its own."""
    found, seen = [], {}
    for path in sorted(folder.rglob("*.html")):
        page = path.read_text()
        if re.search(r'<meta name="robots" content="[^"]*noindex', page) or path.name == "404.html":
            continue
        parts = {name: re.search(rule, page) for name, rule in (("title", r"<title>(.+?)</title>"), ("description", r'<meta name="description" content="(.+?)"'), ("address", r'<link rel="canonical" href="(.+?)"'))}
        for name, match in parts.items():
            assert match, f"{path}: no {name}"
            other = seen.setdefault((name, match[1]), path)
            assert other == path, f"{path} and {other} have the same {name}: {match[1]}"
        address = URL + "/" + path.relative_to(folder).as_posix().removesuffix("index.html")
        assert parts["address"][1] == address, f"{path}: its canonical address is {parts['address'][1]}"
        found.append(address)
        path.write_text(page.replace('href="/sitemap-index.xml"', 'href="/sitemap.xml"'))
    for old in folder.glob("sitemap-*.xml"):  # the one that Starlight brings knows no other files
        old.unlink()
    rows = "".join(f"  <url><loc>{html.escape(a)}</loc></url>\n" for a in found)
    (folder / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{rows}</urlset>\n')


def captions(path):
    demo = json.loads(re.sub(r",(\s*[}\]])", r"\1", pathlib.Path(path).read_text()))  # a scene may end a list with a comma
    fps = demo["canvas"]["fps"]
    cues = sorted((l["start"], l["start"] + max(1.5, len(l["text"]) / 14) * fps, l["text"]) for l in demo["lines"])
    stamp = lambda t: f"{int(t // fps // 60):02}:{t / fps % 60:06.3f}"
    ends = [min(c[1], n) for c, n in zip(cues, [c[0] for c in cues[1:]] + [demo["duration"]])]
    # Use the origin shot's typeset duration and line break, but keep the
    # spoken words in the transcript and in the reading-time calculation.
    origin = next((l["text"] for l in demo["lines"] if l["id"] == "first"), None)
    display = {origin: r["slots"][0]["shape"]["text"] for r in demo.get("rigs", []) if r["id"] == "sub_first"}
    (SITE / "demo.vtt").write_text("WEBVTT\n\n" + "\n".join(f"{stamp(a)} --> {stamp(b)}\n{display.get(text, text)}\n" for (a, _, text), b in zip(cues, ends)))
    facts = {"seconds": round(demo["duration"] / fps), "uploaded": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"), "transcript": " ".join(c[2] for c in cues)}
    (ROOT / "site/src/data/demo.json").write_text(json.dumps(facts, indent=1, ensure_ascii=False) + "\n")


if sys.argv[1:2] == ["captions"]:
    captions(sys.argv[2])
elif sys.argv[1:2] == ["policy"]:
    sitemap(pathlib.Path(sys.argv[2]))
    policy(pathlib.Path(sys.argv[2]))
else:
    docs.check_outputs()
    texts()
