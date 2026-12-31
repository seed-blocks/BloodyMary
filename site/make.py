"""The text half of make.sh: cuts llms.txt and llms-full.txt out of the repository, and writes the table of the page and the security policy."""

import base64
import hashlib
import html
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
URL = "https://bloodymary.dev"


def between(text, start, end):
    """What stands after `start` and before `end`. Fails when the source no longer has them."""
    return text.split(start, 1)[1].split(end, 1)[0].strip()


def texts():
    readme = (ROOT / "README.md").read_text()
    skill = (ROOT / "skills/bloodymary/SKILL.md").read_text()
    guide = (ROOT / "docs/scene.md").read_text()
    what = between(readme, "`bm` is an animation engine", "```sh")
    loop = between(readme, "```sh", "```")
    judged = "In a blind test (ten requests, 80 votes) films from the agent's own code won 52 to 28; by the rule fixed beforehand that shows no difference, but only just: a first count, before eight judge sessions were repeated, found code better (54 to 26).\n\nSo on " + between(readme, "\nSo on ", "\n")
    when = between(readme, "Use it when\n", "\nWrite your own code")
    when_not = "Write your own code" + " " + between(readme, "\nWrite your own code", "\n## ")
    can = between(readme, "## What it can do", "\n## ")
    install = between((ROOT / "skills/bloodymary/references/setup.md").read_text(), "## Install", "\n## ")
    files = sorted(p.relative_to(SITE).as_posix() for p in (SITE / "skill").rglob("*") if p.is_file())
    listing = "\n".join(f"- {URL}/{f}" for f in files)
    (SITE / "llms.txt").write_text(f"""# BloodyMary (`bm`)

> `bm` is an animation engine {what}

## When to use it

{judged}

Use it when

{when}

## When not to use it

{when_not}

## Install

{install}

## The loop

```sh
{loop}
```

Fix what `check` and `critique` name, look at the frames (`bm render scene.json -o sheet.png --sheet 6x4`), and go round again.

## What it can do

{can}

## Links

- [The skill and the whole guide in one file]({URL}/llms-full.txt)
- [The skill]({URL}/skill/SKILL.md): copy its folder to where you keep your skills. Its files are listed below.
- [JSON Schema of a scene]({URL}/schema.json): large. `bm schema --part Key` prints one definition.

## Files of the skill

{listing}
""")
    parts = [f"# BloodyMary (`bm`), everything to read\n\nThe skill, its references and the guide to scenes. Start with {URL}/llms.txt if you only want to know whether to use it.", skill]
    parts += [p.read_text() for p in sorted((ROOT / "skills/bloodymary/references").glob("*.md"))] + [guide]
    names = ["", "skill/SKILL.md"] + [f"skill/references/{p.name}" for p in sorted((ROOT / "skills/bloodymary/references").glob("*.md"))] + ["docs/scene.md"]
    (SITE / "llms-full.txt").write_text("\n\n".join((f"<!-- {n} -->\n\n" if n else "") + p.strip() for n, p in zip(names, parts)) + "\n")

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
    before, rest = page.read_text().split("    <caption>", 1)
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
