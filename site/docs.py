"""Writes the documentation at /docs/ from the skill, `bm` and docs/evidence.md, and proves the built pages.

    docs.py [BM]              the pages (src/content/docs/), their Markdown twins, the example scenes and index.json (public/docs)
    docs.py pictures [BM]     draws the clips and stills whose scene has changed; ffmpeg and cwebp are needed
    docs.py prove FOLDER BM   fails when an example does not pass `bm check`, a printed command fails, a link or an anchor of the built pages is dead,
                              or a command, flag, field, action, code or tool of the engine has no place in the docs

What a page says stands in skills/bloodymary/references. Three comments in there belong to the pages:

    <!-- try SCENE -->               the scene that the next block or table stands in, with `@` in its place; `,@}` takes the fields of an object
    <!-- shown: WHY -->              the next block cannot be checked or run
    <!-- clip [FILE]: WORDS -->      a clip of FILE, or of the next block, and what one sees in it
    <!-- stills {"of", "frame", "alt"} SCENE -->   one still for each word of `of`, which takes the place of `@`
"""

import concurrent.futures
import contextlib
import hashlib
import html
import json
import pathlib
import re
import shlex
import shutil
import subprocess
import sys
import tempfile
import urllib.parse

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
sys.dont_write_bytecode = True
import ranges  # noqa: E402
from skill_files import RECIPES, REFERENCES, SKILL  # noqa: E402

URL = "https://bloodymary.dev"
REFS = SKILL / "references"
PAGES = ROOT / "site/src/content/docs/docs"
PUBLIC = ROOT / "site/public/docs"
MEDIA = PUBLIC / "media"

# The order of the pages and their names in the sidebar. A chapter of the skill that is missing here stops the build.
SECTIONS = [
    ("Start here", {"start": "Your first video", "setup": "Installation, commands and output", "licence": "Licence", "limits": "Limits and alternatives"}),
    ("Guides", {"guide-character": "A character video", "guide-explainer": "An explainer", "guide-chart": "A chart", "guide-logo": "A logo or title", "guide-fight": "A fight",
                "guide-puppet": "A figure from a picture", "guide-voice": "Voice, sound and music", "guide-vertical": "A vertical clip", "guide-import": "Import from other programs"}),
    ("Chapters", {"studio": "Look, cast, place and words", "basics": "Scene, time and keys", "characters": "People", "animals": "Animals", "actions": "Actions", "camera": "Camera and depth",
                  "graphics": "Text, charts and shapes", "effects": "Effects and liquids", "sound": "Sound and lip sync", "rigs": "Rigs and the library", "sprites": "Characters from pictures",
                  "prompts": "Image prompts", "prompt-originals": "Tested image prompts", "prompt-models": "Image models"}),
    ("Recipes", {"recipes": "All recipes"}),
    ("Reference", {"features": "All features", "fields": "All fields", "codes": "Error codes", "notes": "Check and critique", "commands": "Commands", "tools": "MCP tools"}),
    ("About", {"evidence": "Test report", "changelog": "Changelog"}),
]
WHEN = {  # the pages that are not a chapter of the skill
    "commands": "Read this to look up a command: its arguments and options, as `--help` prints them.",
    "tools": "Read this when you run `bm` as an MCP server: every tool with its input.",
    "codes": "Read this to look up an error code, warning or finding: what it means and how to fix it.",
    "evidence": "Read this to see how `bm` was tested against videos made without it, and what the tests cannot show.",
    "changelog": "Read this after an update to see what changed.",
}
SEARCH = {  # what a search engine shows of a page: its title, up to 60 characters with the name of the site, and its description, up to 160
    "index": ("BloodyMary documentation: JSON to video for AI agents", "How to make animated videos from one JSON file with bm: install the skill, run five commands, and follow a guide for characters, charts, logos, fights or voices."),
    "start": ("Make your first video from JSON", "From an empty folder to a finished MP4 in five commands: write a small JSON scene, check it, review it and render it with the bm command line."),
    "setup": ("Install bm, choose a format, connect MCP", "How to install bm and its agent skill, which output to choose (MP4, transparent WebM, GIF, APNG, PNG, SVG, WAV), and how to run bm as an MCP server."),
    "licence": ("Licence: what is free and what is not", "Videos made with bm are free to use and to sell, also for clients. Only a commercial application that contains or runs bm needs a commercial licence."),
    "limits": ("Limits, test results and alternatives", "What bm cannot do, when another tool is the better choice, its hard limits, and how videos made with it did in two blind tests against an agent's own code."),
    "guide-character": ("How to animate a character with JSON", "Make a short character animation from one JSON scene: cast a person or an animal, let it walk, react and cheer, and place the camera. With a complete example."),
    "guide-explainer": ("How to make an explainer video with JSON", "Let a character explain something on screen: spoken lines, lip sync, gestures, short texts and captions in one JSON scene that an AI agent can write."),
    "guide-chart": ("How to make an animated chart or counter", "Animate bar charts, counters and progress bars from JSON and render them as MP4, GIF or transparent WebM. Two complete scenes to copy."),
    "guide-logo": ("How to animate a logo from an SVG path", "Turn the path of an SVG logo into an animation: a line that draws itself, a morph, the name letter by letter, and a transparent version for other videos."),
    "guide-fight": ("How to animate a fight scene with JSON", "Describe a fight as a list of blows and reactions. bm places the fighters, times the hits, adds impact and moves the camera. With a complete scene."),
    "guide-puppet": ("How to animate a still picture of a figure", "Turn one PNG of a character into a rig that walks, waves and grabs things: measure the joints, run bm rig, and use it in a scene."),
    "guide-voice": ("How to add voice, captions and music", "Add spoken lines with lip sync, captions, composed music and sound effects to an animated video, or use your own recording. Step by step."),
    "guide-vertical": ("How to make a 9:16 clip for Shorts and Reels", "Make a vertical 1080x1920 animation for Shorts, Reels or TikTok: safe areas, text sizes, the first frame and a complete JSON scene."),
    "guide-import": ("Import Pivot and Stick Nodes files", "Convert Pivot .piv and .stk, Stick Nodes .nodes and .stknds and StykAnimate files into JSON scenes, render them as video, and export them again."),
    "studio": ("Characters, places, looks and shots in one line", "All options of cast, place, look, shots, words, fight, prop and chart: the short way to write a video with characters, with a picture of each place and look."),
    "basics": ("Scene format: canvas, time, keys and easing", "The basics of a bm scene: canvas and frame rate, ticks and beats, keyframes, which ease to use, seamless loops, fonts, colours and JSON Patch."),
    "characters": ("Gestures, faces, gaze, poses and turning", "Make animated people act: gestures, facial expressions, moods, 44 poses, hands that hold things, turning round, and feet that do not slide."),
    "animals": ("Animate dogs, cats, horses and birds", "How to make dogs, cats, foxes, wolves, horses and birds walk, gallop, sit, bark and look at the viewer, and how to rig an animal of your own."),
    "actions": ("Actions: walk, run, jump, climb, fight", "Every action a character can perform, its parameters, and the named moments to which sounds, effects and other characters can be tied."),
    "camera": ("Camera shots, cuts, shakes and parallax", "Named shots such as wide, close, two and follow, camera moves by hand, shakes, and layers with depth, with values to start from."),
    "graphics": ("Kinetic type, charts, morphs and 3D solids", "Motion graphics from JSON: animated text, counters, self-drawing lines, morphing shapes, solids, repeaters, mattes and brush strokes."),
    "effects": ("Particles, fire, smoke, liquids and filters", "Explosions, auras, beams, smoke, your own particles, liquids that splash, and the filters blur, glow, shadow, outline and tint."),
    "sound": ("Voices, lip sync, music and sound effects", "How bm makes sound: spoken lines, captions, lip sync, composed music, 19 built-in sound effects, your own files and the final mix."),
    "rigs": ("Rigs, variants, packs and the library", "Build a rig from bones and slots, make variants, reuse characters across videos, rig a picture, and add springs for hair and cloth."),
    "sprites": ("Rig a character from pictures and turnarounds", "Draw, cut and rig a cut-out character: the prompt for the picture, separate layers, clean joints, and a turnaround from five drawings."),
    "prompts": ("Image prompts for animation artwork", "Prompts for image models that give usable artwork: A-poses, turnarounds, expressions, mouth shapes, hands, backgrounds in layers and logos."),
    "prompt-originals": ("Exact image prompts that worked", "The complete text of the image prompts used for the artwork of BloodyMary, with their inputs in order, ready to copy."),
    "prompt-models": ("Which image model for animation artwork", "How to word a prompt for GPT Image, Nano Banana, Seedream, FLUX, Ideogram, Recraft, Midjourney and others, and what was really tested."),
    "recipes": ("14 JSON animation examples to copy", "Complete scenes to change: charts, a presenter, a dialogue, a dog, a fight, a logo, a product, a promo, a lower third, a loop and more."),
    "features": ("All features with their JSON syntax", "Every feature of bm on one page: what it is for, the exact JSON to write, and the chapter that explains it."),
    "fields": ("JSON reference: every field of a scene", "Every field of the scene format with type, default, accepted range, unit and description, and an anchor for each, such as Key.ease."),
    "codes": ("Error codes of bm check, critique and commands", "What each error code, warning and finding of bm means and how to fix it, from unknown_ref to foot_slide, and all exit codes."),
    "notes": ("How to check and review an animation", "Work with bm check and bm critique: which findings matter, the first fix to try, what the full review looks at, and what it misses."),
    "commands": ("Command line reference", "All commands of the bm command line with arguments, options and an example: new, check, critique, render, pose, voice, rig, lib and more."),
    "tools": ("MCP tools reference", "The tools that bm offers to AI agents over the Model Context Protocol, each with its description and its input."),
    "evidence": ("Blind tests: videos with and without bm", "How AI agents made the same videos with and without bm, how other agents judged them blind, the votes, the costs and the weaknesses of the tests."),
    "changelog": ("Changelog", "What is new and what changed in each version of bm, the character animation and rigging engine for AI agents."),
}
HOME = {  # the wall of guides on the first page: a picture, and one line each
    "guide-character": ("guide-character-1", "Someone walks in, finds something, reacts"),
    "guide-explainer": ("guide-explainer-1", "A speaker, a voice and a few words"),
    "guide-chart": ("guide-chart-1", "Growing bars, a counter, a progress bar"),
    "guide-logo": ("guide-logo-1", "A mark draws itself, the name follows"),
    "guide-fight": ("guide-fight-1", "Blows, blocks and a knockout"),
    "guide-puppet": ("painted", "A still picture walks and grabs things"),
    "guide-voice": ("guide-voice-1", "Speech, captions, music and effects"),
    "guide-vertical": ("guide-vertical-1", "9:16 for Shorts, Reels and TikTok"),
    "guide-import": ("stick", "Pivot, Stick Nodes, StykAnimate"),
    "recipes": ("dog", "Fourteen finished scenes to change"),
}
COMMANDS = """npx skills add bloodymary.dev
bm new dog -o scene.json
bm check scene.json
bm critique scene.json --full --strips look
bm render scene.json -o sheet.png --sheet 4x3
bm render scene.json -o video.mp4"""


def slug(title):
    """The anchor that GitHub and Astro give to a heading."""
    return re.sub(r"[^\w\- ]", "", re.sub(r"\[([^]]*)\]\([^)]*\)", r"\1", title).lower()).replace(" ", "-")


def run(*args):
    return subprocess.run(args, capture_output=True, text=True, check=True).stdout


@contextlib.contextmanager
def beside(folder, text):
    """A scene in a new file of `folder`, because its paths count from there. Only this file is removed again."""
    with tempfile.NamedTemporaryFile("w", prefix=".docs_", suffix=".json", dir=folder, delete=False) as file:
        file.write(text)
    path = pathlib.Path(file.name)
    try:
        yield path
    finally:
        path.unlink()


def address(page, link):
    """Where a link leads that stands on `page`: the path and the anchor, as a browser resolves them. Nothing for other sites."""
    whole = urllib.parse.urlsplit(urllib.parse.urljoin(URL + page, link))
    return (whole.path, whole.fragment) if f"{whole.scheme}://{whole.netloc}" == URL else None


def runnable(line, scene):
    """The arguments of a printed `bm` command, when it needs nothing but this scene in scene.json."""
    args = shlex.split(line, comments=True)
    if args[:1] != ["bm"] or "&&" in args or len(args) < 3 or args[1] not in ("new", "check", "critique", "pose", "render"):
        return None
    if args[1] != "new" and args[2] != "scene.json" or args[1] == "new" and args[2].isupper():
        return None
    actors = {a["id"] for a in json.loads(scene).get("actors", [])}
    named = [args[i + 1].split("/")[0] for i, a in enumerate(args[:-1]) if a in ("--actor", "--trail")]
    return args[1:] if set(named) <= actors else None


# ---- the blocks of a chapter

LABELS = [
    (r"", "Fields of the scene"), (r"/actors/\d+", "Fields of an actor"), (r"/actors", "One of the `actors`"), (r"/actors/\d+/keys", "Keys of an actor"), (r"/actors/\d+/keys/\d+", "One key of an actor"),
    (r"/rigs/\d+", "Fields of a rig"), (r"/effects", "One of the `effects`"), (r".*/shape", "The `shape` of a slot"), (r".*/parts", "One of the `parts` of a skin"),
]


def put(scene, snippet):
    """`scene` with the snippet in it. Its braces go when it gives fields to an object that is there."""
    if ",@}" in scene and snippet.startswith("{"):
        snippet = snippet[1:-1]
    return scene.replace("@", snippet, 1)


def place(scene):
    """The JSON pointer at which `scene` takes a snippet."""
    mark = '"@@@":0' if ",@}" in scene else '"@@@"'
    found = []

    def walk(value, path):
        if isinstance(value, dict):
            if "@@@" in value:
                found.append(path)
            for k, v in value.items():
                walk(v, f"{path}/{k}") if v != "@@@" else found.append(f"{path}/{k}")
        elif isinstance(value, list):
            for i, v in enumerate(value):
                walk(v, f"{path}/{i}") if v != "@@@" else found.append(path)

    walk(json.loads(scene.replace("@", mark, 1)), "")
    return found[0]


def paint(code, lang):
    """HTML of a piece of code, with classes for its colours."""
    if lang == "json":
        pattern = r'(?P<k>"(?:\\.|[^"\\])*"(?=\s*:))|(?P<s>"(?:\\.|[^"\\])*")|(?P<n>-?\b\d[\d.eE+-]*|\b(?:true|false|null)\b)'
    elif lang == "sh":
        pattern = r'(?P<c>(?:(?<=\s)|^)#.*$)|(?P<s>"[^"]*")|(?P<k>^\s*(?:bm|npx|ffmpeg|python3)\b(?: (?!-)[a-z]+\b(?![./]))?)|(?P<n>(?<=\s)--?[a-z][\w-]*)'
    else:
        return html.escape(code, quote=False)
    out, at = [], 0
    for m in re.finditer(pattern, code, re.M):
        out += [html.escape(code[at:m.start()], quote=False), f'<span class="{m.lastgroup}">', html.escape(m[0], quote=False), "</span>"]
        at = m.end()
    return "".join(out) + html.escape(code[at:], quote=False)


def inline(text):
    """HTML of the Markdown inside a line: code, bold and links."""
    parts = re.split(r"(`[^`]+`)", text)
    done = []
    for p in parts:
        if p.startswith("`") and len(p) > 2:
            done.append(f"<code>{html.escape(p[1:-1], quote=False)}</code>")
        else:
            done.append(re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", html.escape(p, quote=False)))
    return re.sub(r"\[((?:[^][]|\[\])*)\]\(([^)]+)\)", r'<a href="\2">\1</a>', "".join(done))


def block(code, lang, caption="", scene=""):
    """A piece of code as HTML. It holds no empty line, because that would end it in Markdown."""
    body = "\n".join(line or "<span></span>" for line in paint(code, lang).split("\n"))
    foot = "".join([f"<span>{inline(caption)}</span>" if caption else "", f'<a href="{scene}">Complete scene</a>' if scene else ""])
    return f'<figure class="code" data-lang="{lang}"><pre tabindex="0"><code>{body}</code></pre>' + (f"<figcaption>{foot}</figcaption>" if foot else "") + "</figure>"


def links(text, form):
    """The links between chapters, as addresses of the site: `/docs/NAME/` for the pages, the Markdown twin for machines.
    A page calls another one by its name in the sidebar, not by its file."""
    def one(m):
        name, anchor, words = m[2], m[3] or "", m[1]
        if form == HTML and words == f"{name}.md":
            words = LABEL[anchor[1:]] if anchor[1:] in LABEL else LABEL[name]
        if name == "recipes" and anchor and anchor[1:] in RECIPES:
            name, anchor = f"recipes/{anchor[1:]}", ""
        return f"[{words}]({form.format(name)}{anchor})"
    return re.sub(r"\[((?:[^][]|\[\])*)\]\((?:\.\./)?([\w-]+)\.md(#[^)]*)?\)", one, text)


HTML, TWIN = "/docs/{}/", URL + "/docs/{}.md"
LABEL = {name: label for _, names in SECTIONS for name, label in names.items()} | {name: f"the recipe {name}" for name in RECIPES}


RUN = """bm check scene.json                             # lists every error with its place
bm critique scene.json --full --strips look     # reports what a viewer would notice
bm render scene.json -o still.png --frame 12    # one frame as a picture
bm render scene.json -o {video}               # {why}"""


class Chapter:
    """One text of the skill, as a page and as clean Markdown. Collects its scenes, pictures and the lines of the index."""

    def __init__(self, name, text, base):
        self.ran = name == "start"  # which says it at length
        self.name, self.scenes, self.pictures, self.checks, self.clips, self.unrun = name, {}, {}, [], [], []
        lines = text.rstrip("\n").split("\n")
        self.title = lines[0].lstrip("# ").strip()
        self.when = next(l for l in lines[1:] if l.strip())
        assert self.when.startswith("Read this"), f"{name}: the first line under the title says when to read it"
        page, twin = [], []
        attempt = why = clip = None
        i = 1
        while i < len(lines):
            line = lines[i]
            i += 1
            if line == self.when or line.startswith("Contents: "):
                continue
            if line.startswith("<!-- try "):
                attempt = line[9:-4]
            elif line.startswith("<!-- shown: "):
                why = line[12:-4]
            elif line.startswith("<!-- clip"):
                file, words = re.fullmatch(r"<!-- clip ?(\S*?): (.*) -->", line).groups()
                if not file:
                    clip = words
                    continue
                source = json.loads((base / file).read_text() if (base / file).exists() else (ROOT / file).read_text())
                self.picture(pathlib.Path(file).stem, source, words, page, twin, (base / file if (base / file).exists() else ROOT / file).parent)
            elif line.startswith("<!-- stills "):
                asked, end = json.JSONDecoder().raw_decode(line[12:])
                self.stills(asked, line[12 + end:-4].strip(), page, twin)
            elif line.startswith("```"):
                lang = line[3:] or "text"
                end = lines.index("```", i)
                code = "\n".join(lines[i:end])
                i = end + 1
                caption = scene = after = ""
                if lang == "sh" and why:
                    caption = why[0].upper() + why[1:] + "."
                    self.unrun += code.split("\n")
                if lang == "json":
                    json.loads(code)  # valid as it stands
                    whole = put(attempt, code) if attempt else code
                    if why:
                        caption = why[0].upper() + why[1:] + "."
                    else:
                        self.checks.append((f"{name}.md:{end}", whole))
                        if attempt:
                            at = place(attempt)
                            caption = next((label for form, label in LABELS if re.fullmatch(form, at)), "")
                            scene = self.scene(str(len(self.scenes) + 1), whole)
                        else:
                            caption = "A complete scene. Save it as `scene.json`."
                            if not self.ran:  # once on a page: what to do with it
                                self.ran = True
                                clear = "place" not in json.loads(code) and "background" not in json.loads(code)["canvas"]
                                after = RUN.format(video="video.webm" if clear else "video.mp4", why="the video; WebM keeps the transparency" if clear else "the video with its sound")
                page.append(block(code, lang, caption, scene))
                twin += [f"```{lang}", code, "```"] + ([f"({caption or 'Part of a scene'} Complete scene: {URL}{scene})"] if scene else [])
                if clip:
                    page.append("")
                    twin.append("")
                    self.picture(f"{name}-{sum(k.startswith(name) for k in self.pictures) + 1}", json.loads(whole), clip, page, twin, ROOT)
                if after:
                    page += ["", block(after, "sh"), ""]
                    twin += ["", "```sh", after, "```", ""]
                attempt = why = clip = None
            elif line.startswith("|") and i < len(lines) and re.match(r"\|[-| ]+\|$", lines[i]):
                rows = [line]
                while i < len(lines) and lines[i].startswith("|"):
                    rows.append(lines[i])
                    i += 1
                page.append(self.table(rows, attempt))
                twin += rows
                attempt = None
            else:
                if line.startswith("#"):
                    attempt = None
                page.append(links(line, HTML))
                twin.append(line)
        self.body = "\n".join(page).strip()
        self.twin = links(re.sub(r"\n{3,}", "\n\n", "\n".join(twin)).strip(), TWIN)

    def scene(self, key, whole):
        """The address of a scene that can be fetched, or none when it needs a file that is not on the site."""
        if '"examples/' in whole:
            return ""
        address = f"/docs/examples/{self.name}-{key}.json"
        self.scenes[address] = json.dumps(json.loads(whole), indent=1, ensure_ascii=False) + "\n"
        return address

    def picture(self, key, scene, words, page, twin, folder):
        self.pictures[key] = ("clip", scene, folder, None)
        self.clips.append((key, words))
        canvas = scene["canvas"]
        wide, high = shown(canvas)
        page.append(f'<figure class="clip"><video src="/docs/media/{key}.mp4" poster="/docs/media/{key}.webp" width="{wide}" height="{high}" muted loop playsinline controls preload="none" aria-label="{html.escape(words)}"></video><figcaption>{inline(words)}</figcaption></figure>')
        page.append("")
        twin.append(f"![{words}]({URL}/docs/media/{key}.webp) ([clip]({URL}/docs/media/{key}.mp4))\n")

    def stills(self, asked, scene, page, twin):
        cells = []
        for word in asked["of"]:
            key = f"{self.name}-{word}"
            made = json.loads(scene.replace("@", word))
            self.checks.append((f"{self.name}.md: stills of {word}", json.dumps(made)))
            self.pictures[key] = ("still", made, ROOT, asked["frame"])
            wide, high = shown(made["canvas"], 320)
            cells.append(f'<li><img src="/docs/media/{key}.webp" width="{wide}" height="{high}" loading="lazy" decoding="async" alt=""><code>{word}</code></li>')
        page += [f'<figure class="stills"><ul>{"".join(cells)}</ul><figcaption>{inline(asked["alt"])}</figcaption></figure>', ""]
        twin.append(f"(Pictures: {asked['alt']} {URL}/docs/media/{self.name}-NAME.webp, with NAME one of {', '.join(asked['of'])})\n")

    def table(self, rows, attempt):
        cells = [[c.strip() for c in re.split(r"(?<!\\)\|", r.strip().strip("|"))] if attempt is None else [c.strip() for c in r.strip()[1:].removesuffix("|").split(" | ")] for r in rows]
        head, body = cells[0], cells[2:]
        out = ["<div class=\"table\" tabindex=\"0\"><table><thead><tr>" + "".join(f'<th scope="col">{inline(links(c, HTML))}</th>' for c in head) + "</tr></thead><tbody>"]
        for row in body:
            key = ""
            if attempt is not None:
                snippet = row[1].strip("`")
                key = f' id="{feature_id(row[0])}"'
                whole = put(attempt, snippet)
                self.checks.append((f"{self.name}.md: {row[0]}", whole))
                self.scene(feature_id(row[0]), whole)
            row = row + [""] * (len(head) - len(row))
            shown_cells = [inline(links(c.replace("\\|", "|"), HTML)) for c in row]
            if self.name == "features" and len(row) > 2:
                shown_cells[2] = ", ".join(f'<a href="/docs/{w}/">{w}</a>' if (REFS / f"{w}.md").exists() else w for w in row[2].replace("`", "").replace(".md", "").split(", "))
            out.append(f"<tr{key}>" + "".join(f"<td>{c}</td>" for c in shown_cells) + "</tr>")
        return "".join(out) + "</tbody></table></div>"


def feature_id(words):
    """The anchor of a line of the map: its first words."""
    return "f-" + "-".join(re.findall(r"[a-z0-9_]+", re.split(r"[:;(]", words.lower())[0])[:7])


def shown(canvas, limit=720):
    """The size of a picture: as wide as the text, and a tall one no higher than that is wide."""
    by = min(limit / max(canvas["width"], canvas["height"]), 1)
    return tuple(round(canvas[k] * by / 2) * 2 for k in ("width", "height"))


# ---- the pages that are not in the skill

def fields_page(text):
    """Every field with an anchor of its own, `Part.field`, and each part as a small file for machines."""
    out, parts, entries, part = [], {}, [], None
    for line in text.rstrip("\n").split("\n")[1:]:
        if line.startswith("## "):
            if part:
                out.append("</dl>" if parts[part][-1:] and any(l.startswith("- ") for l in parts[part]) else "")
            part = line[3:]
            parts[part] = []
            out += ["", line, ""]
            opened = False
            continue
        if part is None:
            if line.startswith("Read this") or line.startswith("Written by"):
                continue
            if line.startswith("Parts: "):
                names = re.findall(r"`([^`]+)`", line)
                out.append('<ul class="parts">' + "".join(f'<li><a href="#{slug(n)}"><code>{n}</code></a></li>' for n in names) + "</ul>")
            else:
                out.append(line)
            continue
        parts[part].append(line)
        m = re.match(r"- \*\*(.+?)\*\*(!?) (.*)$", line)
        if not m:
            if line and any(l.startswith("- ") for l in parts[part][:-1]):
                raise SystemExit(f"fields.md: a text after the fields of {part}")
            out.append(line)
            continue
        if not any(l.startswith("- ") for l in parts[part][:-1]):
            out.append('<dl class="fields">')
        name, must, rest = m.groups()
        kind, _, about = rest.partition(": ") if ": " in re.sub(r"\{name: [^}]*\}", lambda x: x[0].replace(": ", ":~"), rest) else (rest, "", "")
        if rest.startswith("{name: "):
            close = rest.index("}") + 1
            kind, _, about = rest[close:].partition(": ")
            kind = rest[:close] + kind
        key = f"{part}.{name}"
        out.append(f'<div id="{key}"><dt><a href="#{key}"><code>{name}</code></a>{" <em>required</em>" if must else ""}</dt><dd><span class="type">{inline(kind)}</span>{" " + inline(about) if about else ""}</dd></div>')
        entries.append((key, about or kind, kind, line))
    out.append("</dl>")
    return "\n".join(out), parts, entries


def tables(text):
    """Every table of a text: its heading, its head and its rows."""
    lines, heading, i = text.split("\n"), "", 0
    while i < len(lines):
        if lines[i].startswith("#"):
            heading = lines[i].lstrip("# ")
        if lines[i].startswith("| ") and i + 1 < len(lines) and lines[i + 1].startswith("|-"):
            cut = lambda l: [c.strip() for c in l.strip().strip("|").split(" | ")]
            head, rows, i = cut(lines[i]), [], i + 2
            while i < len(lines) and lines[i].startswith("|"):
                rows.append(cut(lines[i]))
                i += 1
            yield heading, head, rows
        i += 1


def codes_page(text):
    """One entry for each code of `check`, of `critique` and of a failed command, from the tables of notes.md."""
    repair, groups = {}, {}
    text = text.replace("](#", "](notes.md#")
    exits = ""
    for heading, head, rows in tables(text):
        for row in rows:
            names = re.findall(r"`([a-z_]+)`", row[0])
            if head[0] == "Finding":
                for n in names:
                    repair[n] = (row[1], row[2])
            elif head[0] in ("Code", "`error`"):
                group = {"Errors and warnings from `bm check`": "Errors and warnings from `bm check`", "Command errors": "Command errors"}.get(heading, "Findings from `bm critique`")
                for n in names:
                    groups.setdefault(group, {})[n] = (names, row)
        if head[0] == "Exit code":
            exits = "\n".join(["| " + " | ".join(r) + " |" for r in [head, ["---"] * len(head), *rows]])
    out = ["Link to any code by its name, such as [`#foot_slide`](#foot_slide). To learn how to work with the reports, read [notes.md](notes.md).", ""]
    entries = []
    for group in ("Errors and warnings from `bm check`", "Findings from `bm critique`", "Command errors"):
        out += [f"## {group}", ""]
        if group == "Command errors":
            out += ["With `--json`, a failed command prints one object with `exit`, `error`, `message` and `notes`. `error` can also be one of the `bm check` codes above, such as `out_of_range`.", ""]
        for n, (names, row) in groups[group].items():
            meaning, cure = (row[2], row[3]) if group == "Command errors" else (row[1], row[2])
            out += [f"### {n}", ""]
            if len(names) > 1:
                others = ", ".join(f"[`{o}`](#{o})" for o in names if o != n)
                out += [f"Related: {others}.", ""]
            out += [(f"Exit code {row[1]}: " if group == "Command errors" else "") + meaning[0].upper() + meaning[1:] + ".", "", "**Fix:** " + cure + ".", ""]
            if n in repair:
                out += [f"**Usual cause:** {repair[n][0]}. **First fix to try:** {repair[n][1]}.", ""]
            entries.append((n, meaning, cure, group))
    out += ["## Exit codes", "", exits]
    return "\n".join(out), entries


def commands(bm):
    """Every command: its words, its one line, its usage and the rows of its arguments and options."""
    found = []

    def below(words):
        text = run(bm, *words, "--help")
        if not words:
            text = text[text.index("Usage:"):]
        sections, part = {}, "about"
        for line in text.split("\n"):
            m = re.match(r"(Commands|Options|Arguments|Usage):(.*)$", line)
            if m:
                part = m[1]
                sections[part] = [m[2].strip()] if m[2].strip() else []
            elif line.strip():
                sections.setdefault(part, []).append(line)
        def rows(name):
            out = []
            for line in sections.get(name, []):
                m = re.match(r" {2,6}(\S.*?)(?: {2,}(\S.*))?$", line)
                if m and (m[1].startswith(("-", "<", "[")) or name == "Commands") and not line.startswith(" " * 8):
                    out.append([m[1], m[2] or ""])
                else:
                    out[-1][1] = f"{out[-1][1]} {line.strip()}".strip()
            return out
        if words:
            found.append((words, " ".join(sections.get("about", [])), sections["Usage"][0], rows("Arguments"), [r for r in rows("Options") if "--help" not in r[0]]))
        for name, _ in rows("Commands"):
            if name != "help":
                below([*words, name])

    below([])
    return found


def commands_page(bm, features):
    out = ["`bm --help` lists all commands, and `bm COMMAND --help` prints the entry shown here. For exit codes, see [codes.md](codes.md#exit-codes).", ""]
    entries = []
    said = {tuple(re.match(r"`bm ((?:[a-z]+ ?)+)", row[0])[1].split()): row for _, head, rows in tables(features) if head[0] == "Command" for row in rows if re.match(r"`bm [a-z]", row[0])}
    cell = lambda s: s.replace("|", "\\|")
    for words, about, usage, arguments, options in commands(bm):
        name = "bm " + " ".join(words)
        row = said.get(tuple(words))
        out += [f"## {name}", "", about + ".", "", "```sh", usage, "```", ""]
        if row:
            out += ["**Example:** " + row[0] + ": " + row[1] + ".", ""]
        if arguments:
            out += ["| Argument | |", "|---|---|", *(f"| `{cell(a)}` | {cell(b)} |" for a, b in arguments), ""]
        if options:
            out += ["| Option | |", "|---|---|", *(f"| `{cell(a)}` | {cell(b)} |" for a, b in options), ""]
        entries.append((name, about, row[0].strip("`") if row else usage, slug(name)))
    return "\n".join(out), entries


def ask_tools(bm):
    asked = [{"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-06-18", "capabilities": {}, "clientInfo": {"name": "docs", "version": "1"}}},
             {"jsonrpc": "2.0", "method": "notifications/initialized"}, {"jsonrpc": "2.0", "id": 2, "method": "tools/list"}]
    with tempfile.TemporaryDirectory() as folder:
        said = subprocess.run([bm, "mcp", "--root", folder], input="".join(json.dumps(a) + "\n" for a in asked), capture_output=True, text=True, timeout=60).stdout
    return next(m["result"]["tools"] for m in map(json.loads, said.splitlines()) if m.get("id") == 2)


def tools_page(bm):
    out = ["`bm mcp --root DIR` offers these tools over the Model Context Protocol, using standard input and output. To set it up, see [setup.md](setup.md#mcp-server). Paths are relative to the root folder; `bm` does not read or write anything outside it.", ""]
    entries = []
    for tool in ask_tools(bm):
        shape = tool["inputSchema"]
        must = shape.get("required", [])
        out += [f"## {tool['name']}", "", tool["description"], ""]
        if shape.get("properties"):
            out += ["| Input | Type | |", "|---|---|---|"]
            for name, p in shape["properties"].items():
                kinds = p.get("type", "any")
                kind = " or ".join(k for k in (kinds if isinstance(kinds, list) else [kinds]) if k != "null")
                about = p.get("description", "") + (f" Default: `{json.dumps(p['default'])}`." if p.get("default") is not None else "")
                out.append(f"| `{name}`{' (required)' if name in must else ''} | {kind} | {about.strip()} |".replace("||", "| |"))
            out.append("")
        example = {n: {"scene": "scene.json", "out": "video.mp4", "file": "walk.piv", "kind": "humanoid"}.get(n, "...") for n in must}
        entries.append((tool["name"], tool["description"], json.dumps({"name": tool["name"], "arguments": example})))
    return "\n".join(out), entries


def recipe_text(name, section):
    source = (SKILL / f"recipes/{name}.json").read_text().rstrip("\n")
    clip, what, rest = section.strip().split("\n", 2)
    return f"# Recipe: {name}\n\nRead this to start from the scene below. {what}\n\n{clip}\n{rest.strip()}\n\nFile: [{name}.json]({URL}/skill/recipes/{name}.json), or `recipes/{name}.json` in the skill.\n\n## The scene\n\n```json\n{source}\n```\n"


# ---- all of it

def build(bm):
    """Every page: name to (chapter, text for machines or none), and the lines of the index."""
    chapters, index = {}, []
    listed = [n for _, names in SECTIONS for n in names]
    unlisted = {p.stem for p in REFERENCES} - set(listed)
    assert not unlisted, f"site/docs.py: give these chapters a place in SECTIONS: {unlisted}"
    features = (REFS / "features.md").read_text()
    notes = (REFS / "notes.md").read_text()

    def add(kind, feature, words, page, anchor="", example=""):
        index.append({"kind": kind, "feature": feature, "words": " ".join(re.sub(r"[`*]", "", re.sub(r"\[((?:[^][]|\[\])*)\]\([^)]*\)", r"\1", words)).split()), "page": f"/docs/{page}/" if page else "/docs/", "anchor": anchor, "example": example})

    for name in listed:
        if REFS / f"{name}.md" in REFERENCES:
            chapters[name] = Chapter(name, (REFS / f"{name}.md").read_text(), SKILL)
    for name, text in (("evidence", (ROOT / "docs/evidence.md").read_text()), ("changelog", (ROOT / "CHANGELOG.md").read_text())):
        title, rest = text.split("\n", 1)
        chapters[name] = Chapter(name, f"{title}\n\n{WHEN[name]}\n{rest}", ROOT)
    codes, code_entries = codes_page(notes)
    chapters["codes"] = Chapter("codes", f"# Error code reference\n\n{WHEN['codes']}\n\n{codes}", SKILL)
    help_text, command_entries = commands_page(bm, features)
    chapters["commands"] = Chapter("commands", f"# Commands\n\n{WHEN['commands']}\n\n{help_text}", SKILL)
    tool_text, tool_entries = tools_page(bm)
    chapters["tools"] = Chapter("tools", f"# MCP tools\n\n{WHEN['tools']}\n\n{tool_text}", SKILL)
    body, parts, field_entries = fields_page((REFS / "fields.md").read_text())
    chapters["fields"].body = body
    sections = dict(re.findall(r"(?ms)^## (\w+)\n(.*?)(?=^## |\Z)", (REFS / "recipes.md").read_text()))
    assert sorted(sections) == RECIPES, f"recipes.md tells of {sorted(sections)}, and the skill has {RECIPES}"
    for name in RECIPES:
        chapters[f"recipes/{name}"] = Chapter(f"recipes/{name}", recipe_text(name, sections[name]), SKILL)

    for name, c in chapters.items():
        add("page", c.title, c.when, name)
        for level, title in re.findall(r"(?m)^(##+) (.+)$", re.sub(r"(?ms)^```.*?^```$", "", c.twin)):
            if name not in ("codes", "commands", "tools", "fields", "evidence", "changelog") and not name.startswith("recipes"):
                add("section", re.sub(r"[`*]", "", title), c.title, name, slug(title))
    for heading, head, rows in tables(features):
        if head[0] == "Feature":
            for row in rows:
                add("feature", re.sub(r"`", "", row[0]), f"{heading}. {row[0]}", "features", feature_id(row[0]), row[1].strip("`"))
    for name in RECIPES:
        add("recipe", name, sections[name].split("-->", 1)[1].strip().split("\n")[0], f"recipes/{name}", "", f"{URL}/skill/recipes/{name}.json")
    examples = field_examples(bm)
    for key, about, kind, _ in field_entries:
        part, field = key.rsplit(".", 1)
        add("field", key, f"{about} ({re.sub(r'`', '', kind)})" if about != kind else kind, "fields", key, examples.get((part, field), ""))
    for name, meaning, cure, group in code_entries:
        add("code", name, f"{meaning}. Fix: {cure}", "codes", name)
    for name, about, example, anchor in command_entries:
        add("command", name, about, "commands", anchor, example)
    for name, about, example in tool_entries:
        add("tool", name, about, "tools", name, example)
    return chapters, index, parts


def field_examples(bm):
    """The shortest value of each field in the scenes of the skill and the examples: (part, field) to `"field": value`."""
    schema, found = ranges.Schema(bm), {}
    scenes = [*(SKILL / f"recipes/{name}.json" for name in RECIPES), *(ROOT / "examples").glob("*.json"), ROOT / "tools/probe.json"]
    for path in scenes:
        if path.stat().st_size > 400_000:
            continue
        scene = json.loads(path.read_text())
        for name, _, at in schema.places(scene, {"$ref": "#/$defs/Scene"}, "Scene"):
            here = follow(scene, at)
            for field, v in here.items() if isinstance(here, dict) else ():
                said = f"{json.dumps(field)}: {json.dumps(v, ensure_ascii=False)}"
                if len(said) <= 160 and (name, field) not in found:
                    found[name, field] = said
    return found


def follow(value, path):
    for step in path:
        value = value[step]
    return value


def check_outputs():
    for folder in (PAGES, MEDIA, PUBLIC.parent / "skill", PUBLIC.parent / ".well-known", ROOT / "out/site"):
        for path in (folder, *folder.parents):
            if path == ROOT:
                break
            if path.is_symlink():
                sys.exit(f"refusing linked output folder: {path}")
    for path in PUBLIC.glob("*"):
        if path.is_symlink():
            sys.exit(f"refusing linked documentation output: {path}")


def write(bm):
    check_outputs()
    chapters, index, parts = build(bm)
    shutil.rmtree(PAGES, ignore_errors=True)
    for old in PUBLIC.glob("*"):
        if old != MEDIA:
            shutil.rmtree(old) if old.is_dir() else old.unlink()
    (PUBLIC.parent / "docs.md").unlink(missing_ok=True)

    section_of = {n: title for title, names in SECTIONS for n in names}
    about = {}
    for name, c in [*chapters.items(), ("index", None)]:
        recipe = name.removeprefix("recipes/") if name.startswith("recipes/") else ""
        title, description = SEARCH[name] if not recipe else (f"{recipe.replace('_', ' ').capitalize()}: JSON animation example", brief_recipe(index, recipe))
        if len(description) > 160:
            description = re.match(r".{40,155}[.:,](?= )", description)[0].rstrip(":,.") + "."
        about[f"docs/{name}" if name != "index" else "docs"] = {
            "title": title, "description": description,
            "trail": [] if name == "index" else ["Recipes", LABEL["recipes"]] if recipe else [section_of[name]],
            "name": "Documentation" if name == "index" else recipe or LABEL[name],
            "steps": [] if name == "index" else steps(name),
            "clips": [] if name == "index" else [{"key": k, "words": w} for k, w in c.clips],
            "changed": changed(name),
        }
    about["docs"]["clips"] = [{"key": k, "words": w} for k, w in chapters["start"].clips]

    def save(path, text):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)

    for name, c in chapters.items():
        front = {"title": c.title.replace("`", ""), "description": about[f"docs/{name}"]["description"]}
        save(PAGES / f"{name}.md", "---\n" + "\n".join(f"{k}: {json.dumps(v, ensure_ascii=False)}" for k, v in front.items()) + f"\n---\n\n<p class=\"when\">{inline(links(c.when, HTML))}</p>\n\n{c.body}\n")
        head = f"# {c.title}\n\n{links(c.when, TWIN)}\n\nPage: {URL}/docs/{name}/ · all pages: {URL}/docs.md · search: {URL}/docs/index.json\n\n"
        twin = c.twin
        if name == "fields":
            intro, rest = twin.split("\n## ", 1)
            intro = intro.split("\nParts: ")[0]
            twin = intro + f"\n\nEach part is also a small file of its own: `{URL}/docs/fields/NAME.md`, such as {URL}/docs/fields/Key.md. The names:\n\n" + " ".join(f"`{n}`" for n in parts) + "\n\n## " + rest
        save(PUBLIC / f"{name}.md", head + twin + "\n")
        for address, scene in c.scenes.items():
            save(ROOT / f"site/public{address}", scene)
    for part, lines in parts.items():
        save(PUBLIC / f"fields/{part}.md", f"# {part}\n\nPart of {URL}/docs/fields.md, where the signs are explained. Anchors: {URL}/docs/fields/#{part}.FIELD\n\n" + "\n".join(lines).strip() + "\n")

    for name, meaning, cure, group in codes_page((REFS / "notes.md").read_text())[1]:
        save(PUBLIC / f"codes/{name}.md", f"# {name}\n\n{group}. All codes: {URL}/docs/codes.md\n\n{links(meaning[0].upper() + meaning[1:], TWIN)}.\n\n**Fix:** {links(cure, TWIN)}.\n")

    sentence = "`bm` turns one JSON file into a finished video, with characters, text, camera and sound. It is a command-line program for AI agents."
    honest = "`bm` is a [download](https://github.com/seed-blocks/BloodyMary/releases) for macOS (Apple silicon), Linux and Windows: [start.md](start.md#get-bm) has the commands. It is free, and your videos are yours. A commercial application that contains or runs it needs a [licence](licence.md)."
    rest = []
    for title, names in SECTIONS:
        if title not in ("Guides", "Recipes"):
            rest += [f"## {title}", ""] + [f"- [{label}]({n}.md): {brief(chapters[n].when)}" for n, label in names.items()] + [""]
    rest += ["## For machines", "", "- Every page is also available as Markdown: replace the last `/` of its address with `.md`, or send `Accept: text/markdown`.",
             f"- [index.json]({URL}/docs/index.json) lists all {len(index)} pages, features, fields, codes, commands, tools and recipes, each with `feature`, `words`, `page`, `anchor` and `example`.",
             f"- There is one small file for each part of a scene, such as [Key]({URL}/docs/fields/Key.md), and for each code, such as [text_brief]({URL}/docs/codes/text_brief.md).",
             f"- [llms.txt]({URL}/llms.txt), [everything in one file]({URL}/llms-full.txt), [JSON Schema]({URL}/schema.json)."]
    tile = lambda n, key, line: f'<li><a href="/docs/{n}/"><img src="/docs/media/{key}.webp" width="{sizes[key][0]}" height="{sizes[key][1]}" alt="" decoding="async"><b>{LABEL[n]}</b><span>{line}</span></a></li>'
    sizes = {key: shown(p[1]["canvas"], 720 if p[0] == "clip" else 320) for key, p in pictures(chapters).items()}
    wide, high = sizes["start-1"]
    wall = "".join(tile(n, *HOME[n]) for n in HOME)
    after = Chapter("index", "\n".join(["# Documentation", "", "Read this first to find the page you need.", "", *rest]), SKILL)
    page = [f'<div class="hello"><div><p class="when">{inline(sentence)}</p>', block(COMMANDS, "sh", "Install the skill, then write, check, review, preview and render a starter scene."), "</div>",
            f'<figure class="clip"><video src="/docs/media/start-1.mp4" poster="/docs/media/start-1.webp" width="{wide}" height="{high}" muted loop playsinline controls preload="none" aria-label="A fox trots across a sunny meadow and stops. The words Hello, fox. rise above it."></video><figcaption><a href="/docs/start/">Made from 14 lines of JSON</a></figcaption></figure></div>', "", links(honest, HTML), "",
            "## What do you want to make?", "", f'<ul class="wall">{wall}</ul>', "", after.body]
    save(PAGES / "index.md", "---\ntitle: Documentation\ndescription: " + json.dumps(SEARCH["index"][1]) + "\ntableOfContents: false\n---\n\n" + "\n".join(page) + "\n")
    twin = ["# Documentation of BloodyMary (`bm`)", "", sentence, "", links(honest, TWIN), "", f"Page: {URL}/docs/", "", "## Start", "", "```sh", COMMANDS, "```", "", "`bm features WORD` looks up any feature.", "",
            "## What do you want to make?", "", *(f"- [{LABEL[n]}]({URL}/docs/{n}.md): {brief(chapters[n].when)}" for n in HOME), *(f"  - [{r}]({URL}/docs/recipes/{r}.md): {brief_recipe(index, r)}" for r in RECIPES), "", after.twin]
    save(PUBLIC.parent / "docs.md", "\n".join(twin) + "\n")
    save(PUBLIC / "index.json", json.dumps({"about": "Everything the documentation of BloodyMary (bm) has a place for. `page` + '#' + `anchor` is the address; the page as Markdown is `page` without its last '/', and '.md'.", "url": URL, "entries": index}, ensure_ascii=False, separators=(",", ":")) + "\n")
    bar = [{"label": title, "items": [{"label": label, "link": f"/docs/{n}/"} for n, label in names.items()] + ([{"label": r, "link": f"/docs/recipes/{r}/"} for r in RECIPES] if title == "Recipes" else [])} for title, names in SECTIONS]
    save(ROOT / "site/src/data/docs.json", json.dumps(about, indent=1, ensure_ascii=False) + "\n")
    save(ROOT / "site/src/data/sidebar.json", json.dumps(bar, indent=1, ensure_ascii=False) + "\n")
    stale = [k for k, p in pictures(chapters).items() if state().get(k) != mark(p) or not (MEDIA / f"{k}.webp").exists()]
    if stale:
        sys.exit(f"site/docs.py: these pictures are older than their scenes, run site/make.sh pictures: {' '.join(stale)}")
    print(f"docs: {len(chapters) + 1} pages, {len(index)} entries, {sum(len(c.scenes) for c in chapters.values())} scenes, {len(pictures(chapters))} pictures")


def steps(name):
    """The steps that a guide shows, for HowTo: its numbered list, or the parts of the guide on puppets."""
    if name not in ("start", "guide-voice", "guide-puppet"):
        return []
    text = (REFS / f"{name}.md").read_text()
    plain = lambda s: " ".join(re.sub(r"[`*]", "", re.sub(r"\[([^]]*)\]\([^)]*\)", r"\1", s)).split())
    if name == "guide-puppet":
        parts = re.findall(r"(?m)^## (.+)\n\n([^\n`<|#].*)$", text)
        found = [(head, words) for head, words in parts if head != "Troubleshooting"]
    else:
        found = [(re.match(r"\*\*(.+?)\*\*", line)[1], line) for line in re.findall(r"(?m)^\d+\. (.+)$", text)]
    assert len(found) > 2, f"{name}: no steps found"
    return [{"name": plain(a).rstrip("."), "text": plain(b), "anchor": slug(a) if name == "guide-puppet" else "the-loop" if name == "start" else "step-by-step"} for a, b in found]


def changed(name):
    """The day on which the text of a page last changed, as git has it."""
    source = {"evidence": "docs/evidence.md", "changelog": "CHANGELOG.md", "licence": "LICENSING.md", "codes": "skills/bloodymary/references/notes.md", "commands": "cli/main.blood", "tools": "cli/mcp.blood", "index": "site/docs.py"}.get(name)
    source = source or (f"skills/bloodymary/{name}.json" if name.startswith("recipes/") else f"skills/bloodymary/references/{name}.md")
    return run("git", "-C", str(ROOT), "log", "-1", "--format=%cs", "--", source).strip() or "2027-01-01"


def brief(when):
    """The line of a page without its first words, for lists."""
    return when.removeprefix("Read this ")


def brief_recipe(index, name):
    return next(e["words"] for e in index if e["kind"] == "recipe" and e["feature"] == name)


# ---- pictures

def pictures(chapters):
    found = {}
    for c in chapters.values():
        for key, picture in c.pictures.items():
            assert key not in found or found[key][1] == picture[1], f"two pictures are named {key}"
            found[key] = picture
    return found


def mark(picture):
    return hashlib.sha256(json.dumps([picture[0], picture[1], picture[3]], sort_keys=True).encode()).hexdigest()[:16]


def state():
    path = MEDIA / "made.json"
    return json.loads(path.read_text()) if path.exists() else {}


def draw(bm):
    check_outputs()
    chapters, _, _ = build(bm)
    asked, made = pictures(chapters), state()
    MEDIA.mkdir(parents=True, exist_ok=True)

    def one(item):
        key, picture = item
        kind, scene, folder, frame = picture
        scene = json.loads(json.dumps(scene))
        if "background" not in scene["canvas"] and "place" not in scene:
            scene["canvas"]["background"] = {"type": "solid", "color": "#8fa9a0"}
        wide, high = shown(scene["canvas"], 720 if kind == "clip" else 320)
        with beside(folder, json.dumps(scene)) as source, tempfile.TemporaryDirectory() as work:
            try:
                if kind == "still":
                    run(bm, "render", str(source), "-o", f"{work}/a.png", "--frame", str(frame))
                else:
                    run(bm, "render", str(source), "-o", f"{work}/a.mp4", "--quality", "14", "--jobs", "4")
                    run("ffmpeg", "-v", "error", "-y", "-i", f"{work}/a.mp4", "-vf", f"scale={wide}:{high}:flags=lanczos", "-c:v", "libx264", "-preset", "slower", "-crf", "27", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "64k", "-ac", "1", "-movflags", "+faststart", str(MEDIA / f"{key}.mp4"))
                    long = float(run("ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f"{work}/a.mp4"))
                    run("ffmpeg", "-v", "error", "-y", "-ss", f"{long * .72:.2f}", "-i", f"{work}/a.mp4", "-frames:v", "1", f"{work}/a.png")
                run("cwebp", "-quiet", "-q", "62", "-m", "6", "-resize", str(wide), str(high), f"{work}/a.png", "-o", str(MEDIA / f"{key}.webp"))
            except subprocess.CalledProcessError as e:
                return key, f"{' '.join(map(str, e.cmd))[:200]}\n{e.stdout}{e.stderr}"
        return key, None

    todo = [(k, p) for k, p in asked.items() if made.get(k) != mark(p) or not (MEDIA / f"{k}.webp").exists()]
    wrong = []
    with concurrent.futures.ThreadPoolExecutor(1) as pool:  # each render takes several cores by itself
        for key, failed in pool.map(one, todo):
            print(key, failed or "")
            wrong += [key] if failed else []
            made[key] = mark(asked[key])
    made = {k: v for k, v in sorted(made.items()) if k in asked and k not in wrong}
    for path in MEDIA.iterdir():
        if path.stem not in made and path.name != "made.json":
            path.unlink()
    (MEDIA / "made.json").write_text(json.dumps(made, indent=1) + "\n")
    if wrong:
        sys.exit(1)


# ---- the proof

def follow_commands(chapters, bm):
    """Runs every printed `bm` command that needs nothing but the scene of its page, or the recipe `presenter` where a page has none.
    out/docs-ran.json keeps what went well with this bm, scene and command, because the renders take minutes."""
    keep = ROOT / "out/docs-ran.json"
    before = set(json.loads(keep.read_text())) if keep.exists() else set()
    executable = shutil.which(bm)
    if not executable:
        sys.exit(f"cannot find executable: {bm}")
    bm = str(pathlib.Path(executable).absolute())
    program = hashlib.sha256(pathlib.Path(bm).read_bytes()).hexdigest()
    asked = {}
    for name, c in chapters.items():
        scenes = [code for code in re.findall(r"(?ms)^```json\n(.*?)^```$", c.twin) if json.loads(code) and isinstance(json.loads(code), dict) and {"canvas", "duration"} <= set(json.loads(code)) and "./" not in code]
        scene = scenes[0] if scenes else (SKILL / "recipes/presenter.json").read_text()
        lines = [l for block in re.findall(r"(?ms)^```sh\n(.*?)^```$", c.twin) for l in block.split("\n") if l not in c.unrun]
        lines += re.findall(r"`(bm [^`]*scene\.json[^`]*)`", re.sub(r"(?ms)^```.*?^```$", "", c.twin))
        for line in lines:
            try:
                args = runnable(line, scene)
            except ValueError:  # a quote that does not close: no command
                continue
            if args:
                asked.setdefault(hashlib.sha256(json.dumps([program, scene, args]).encode()).hexdigest(), (name, scene, args))
    failed = []

    def one(item):
        key, (name, scene, args) = item
        with tempfile.TemporaryDirectory() as work:
            for a in args:
                if a.startswith("frames/"):
                    pathlib.Path(work, "frames").mkdir()
            pathlib.Path(work, "scene.json").write_text(scene)
            done = subprocess.run([bm, *args] + (["--jobs", "4"] if args[0] == "render" and "--jobs" not in args else []), cwd=work, capture_output=True, text=True)
        return key, None if done.returncode == 0 else f"{name}: `bm {' '.join(args)}` exits with {done.returncode}: {(done.stdout + done.stderr).strip().splitlines()[-1][:160]}"

    with concurrent.futures.ThreadPoolExecutor(1) as pool:  # a render takes several cores by itself
        for key, said in pool.map(one, [i for i in asked.items() if i[0] not in before]):
            failed += [said] if said else []
            before |= {key} if not said else set()
    keep.write_text(json.dumps(sorted(before & set(asked))) + "\n")
    return len(asked), failed


def guide_errors(guide):
    """The combined guide lives in the repository, not under the web root."""
    errors, headings = [], {}
    text = re.sub(r"(?ms)^```.*?^```$", "", guide.read_text())
    for link in re.findall(r"\]\(([^)\s]+)\)", text):
        url = urllib.parse.urlsplit(link)
        if url.scheme or url.netloc:
            continue
        path = guide.parent / url.path if url.path else guide
        if not path.is_file():
            errors.append(f"{guide.name}: dead link {link}")
        elif url.fragment:
            if path not in headings:
                body = text if path == guide else re.sub(r"(?ms)^```.*?^```$", "", path.read_text())
                headings[path] = {slug(title) for title in re.findall(r"(?m)^#+ (.+)$", body)}
            if url.fragment not in headings[path]:
                errors.append(f"{guide.name}: dead anchor {link}")
    return errors


def prove(folder, bm):
    chapters, index, parts = build(bm)
    wrong = []

    def check(item):
        name, scene = item
        with beside(ROOT, scene) as path:
            done = subprocess.run([bm, "check", str(path), "--json"], capture_output=True, text=True)
        if done.returncode == 0:
            return None
        said = json.loads(done.stdout)
        return f"{name}: " + "; ".join(f"{n['path']} {n['message']}" for n in said.get("notes", []) if n["level"] == "error") + (said.get("message") or "")

    asked = [c for chapter in chapters.values() for c in chapter.checks]
    with concurrent.futures.ThreadPoolExecutor(2) as pool:
        wrong += [w for w in pool.map(check, asked) if w]

    # every link and anchor of the built pages and of the Markdown twins
    sites = {}
    mail = re.search(r"[\w.]+@seedblocks\.com", (ROOT / "LICENSING.md").read_text())[0]
    for p in folder.rglob("*.html"):
        text = p.read_text()
        where = "/" + p.relative_to(folder).as_posix().removesuffix("index.html")
        if where != "/docs/licence/" and mail in text:
            wrong.append(f"{where}: the email address stands only on the page of the licence")
        sites[where] = (set(re.findall(r'\sid="?([^"\s>]+)', text)), [html.unescape(a) for a in re.findall(r'<(?:a|link|img|video|script|source)\b[^>]*?\s(?:href|src|poster)="([^"]+)"', text)])
        sites[where][1].extend(re.findall(r'poster="([^"]+)"', text))
    count = 0

    def target(where, link, *, follow=True):
        nonlocal count
        if "undefined" in link:
            wrong.append(f"{where}: undefined link {link}")
            return
        if not follow:
            return
        found = address(where, link)
        if not found or not link:
            return
        count += 1
        path, anchor = found
        real = folder / path.lstrip("/")
        there = path in sites or (path + "/") in sites or real.is_file()
        if not there:
            wrong.append(f"{where}: dead link {link}")
        elif anchor:
            page = path if path in sites else path + "/" if path + "/" in sites else re.sub(r"\.md$", "/", path)
            if page in sites and anchor not in sites[page][0]:
                wrong.append(f"{where}: dead anchor {link}")

    others = ("/capabilities",)  # pages that a branch of its own brings
    for where, (_, found) in sites.items():
        for link in found:
            missing_branch = link.rstrip("/") in others and link.rstrip("/") + "/" not in sites
            target(where, link, follow=where.startswith("/docs/") and not missing_branch)
    for p in [folder / "docs.md", folder / "llms.txt", *(folder / "docs").rglob("*.md")]:
        for link in re.findall(r"\]\(([^)\s]+)\)", re.sub(r"(?ms)^```.*?^```$|`[^`\n]*`", "", p.read_text())):
            target("/" + p.relative_to(folder).as_posix(), link)

    # what search and answer engines read of a page: its own title, description and address, its Markdown, a card, and data that is true of the page
    heads = {}
    for p in sorted((folder / "docs").rglob("*.html")):
        text, where = p.read_text(), "/" + p.relative_to(folder).as_posix().removesuffix("index.html")
        one = lambda pattern: [html.unescape(x) for x in re.findall(pattern, text)]
        title, words = one(r"<title>([^<]*)</title>"), one(r'<meta name="description" content="([^"]*)"')
        twin = where.rstrip("/") + ".md"
        wanted = {"one title of 15 to 75 characters": len(title) == 1 and 15 <= len(title[0]) <= 75, "one description of 50 to 160 characters": len(words) == 1 and 50 <= len(words[0]) <= 160,
                  "its canonical address": one(r'<link rel="canonical" href="([^"]*)"') == [URL + where], "its Markdown": one(r'<link rel="alternate" type="text/markdown" href="([^"]*)"') == [twin],
                  "one h1": len(re.findall(r"<h1\b", text)) == 1}
        for name in ("og:title", "og:description", "og:url", "og:image", "og:image:alt", "twitter:card", "twitter:title", "twitter:description", "twitter:image"):
            wanted[f"one {name}"] = len(one(rf'<meta (?:property|name)="{name}" content="([^"]+)"')) == 1
        data = [json.loads(d) for d in re.findall(r'<script type="application/ld\+json"[^>]*>(.*?)</script>', text, re.S)]
        graph = [g for d in data for g in d.get("@graph", [])]
        kinds_here = {g["@type"] for g in graph}
        wanted["TechArticle or HowTo, and BreadcrumbList"] = bool(kinds_here & {"TechArticle", "HowTo", "CollectionPage"}) and (where == "/docs/" or "BreadcrumbList" in kinds_here)
        seen = html.unescape(re.sub(r"<[^>]+>", "", text.split("<main", 1)[1]))
        for how in (g for g in graph if g["@type"] == "HowTo"):
            wanted["steps that the page shows"] = all(s["name"] in seen and s["url"].split("#")[1] in sites[where][0] for s in how["step"])
        wrong += [f"{where}: the head has not {what}" for what, fine in wanted.items() if not fine]
        for what in (title, words):
            heads.setdefault(tuple(what), []).append(where)
    wrong += [f"the same title or description on {', '.join(w)}: {t}" for t, w in heads.items() if len(w) > 1]
    mapped = " ".join(f.read_text() for f in folder.glob("sitemap*.xml"))
    wrong += [f"{w} is not in the sitemap" for w in sites if w.startswith("/docs/") and f"<loc>{URL}{w}</loc>" not in mapped]

    wrong += guide_errors(ROOT / "docs/scene.md")

    # the lists of contents, which the skill has and the pages do not
    for path in REFERENCES:
        text = re.sub(r"(?ms)^```.*?^```$", "", path.read_text())
        own = {slug(h) for h in re.findall(r"(?m)^#+ (.+)$", text)}
        wrong += [f"{path.name}: dead anchor #{a}" for a in re.findall(r"\]\(#([^)]+)\)", text) if a not in own]

    # the page on the licence is LICENSING.md to the letter, but for its links
    plain = lambda t: re.sub(r"\]\([^)]*\)", "]", t)
    if plain((ROOT / "LICENSING.md").read_text().split("\n", 1)[1]).strip() not in plain((REFS / "licence.md").read_text()):
        wrong.append("licence.md is older than LICENSING.md: run tools/docs.py --book")

    # everything of the engine has a place, and every entry of the index leads there
    for e in index:
        if e["page"] not in sites or e["anchor"] and e["anchor"] not in sites[e["page"]][0]:
            wrong.append(f"index.json: {e['kind']} {e['feature']} has no place at {e['page']}#{e['anchor']}")
    have = {(e["kind"], e["feature"]) for e in index}
    need = lambda kind, names: wrong.extend(f"the docs do not have the {kind} {n}" for n in sorted(names) if (kind, n) not in have)
    schema = ranges.Schema(bm)
    whole = {"Paint", "Attachment", "Action", "EffectKind", "Filter", "Form"}  # their variants are listed one by one
    shared = {"id", "start", "duration", "intensity"}
    need("field", {f"{n}.{f}" for n in schema.names if n not in whole for f, s in schema.parts[n].get("properties", {}).items()
                   if not (f == "type" and "const" in s) and not (n.startswith("Action.") and n != "Action.move" and f in shared)})
    page = lambda n: "/docs/" + n + "/"
    lines = "\n".join(l for l in (REFS / "features.md").read_text().split("\n") if l.startswith("| "))
    for part in ("Scene", "Key", "Actor", "Rig", "Slot", "Layer", "Bone"):
        plain = {"id", "bm", "t"} | ({"rig", "layer"} if part == "Actor" else set())  # they name things and do nothing
        wrong += [f"features.md has no line that shows {part}.{f}" for f in schema.parts[part]["properties"] if f not in plain and f'"{f}"' not in lines and f"`{f}`" not in lines]
    ids = sites[page("fields")][0]
    wrong += [f"the docs do not have the part {n}" for n in schema.names if n not in whole and slug(n) not in ids]
    need("command", {"bm " + " ".join(c[0]) for c in commands(bm)})
    need("tool", {t["name"] for t in ask_tools(bm)})
    snake = lambda s: re.sub(r"(?<!^)(?=[A-Z])", "_", s).lower()
    words = lambda f: {snake(w) for w in re.findall(r"\b[A-Z]\w+", re.sub(r"//.*", "", re.search(r"pub enum Code \{(.*?)\}", (ROOT / f).read_text(), re.S)[1]))}
    known = words("engine/check.blood") | words("engine/critique.blood")
    sources = [p.read_text() for p in (ROOT / "cli").glob("*.blood") if not p.stem.endswith("_tests") and p.stem != "book"]
    failures = [m for t in sources for m in re.findall(r'(?:failure\(\s*|exit: )(?:bmcli\.)?(\w+),\s*(?:error: )?"([a-z_]+)"', t)]
    need("code", known | {word for _, word in failures})
    notes = (REFS / "notes.md").read_text()
    exit_of = dict(re.findall(r"pub const ([A-Z]+): u8 = (\d)", (ROOT / "cli/main.blood").read_text()))
    told = {row[0].strip("`"): row[1] for _, head, rows in tables(notes) if head[0] == "`error`" for row in rows}
    wrong += sorted({f"notes.md gives {word} the exit code {told[word]}, and the engine {exit_of.get(name, name)}" for name, word in failures if word in told and exit_of.get(name, name) != told[word]})
    wrong += [f"notes.md does not say what {w} means" for w in sorted(words("engine/codec.blood")) if f"`{w}`" not in notes]
    wrong += [f"notes.md has no exit code {n}" for n in exit_of.values() if f"| `{n}` |" not in notes]
    ran, failed = follow_commands(chapters, bm)
    wrong += failed
    if wrong:
        sys.exit("the docs do not hold:\n  " + "\n  ".join(wrong))
    kinds = {k: sum(e["kind"] == k for e in index) for k in dict.fromkeys(e["kind"] for e in index)}
    print(f"docs hold: {len(asked)} scenes pass bm check, {ran} printed commands run, {count} links and anchors live, " + ", ".join(f"{n} {k}s" for k, n in kinds.items()))


if __name__ == "__main__":
    args = sys.argv[1:]
    default = str(ROOT / "out/bm")
    if args[:1] == ["prove"]:
        prove(pathlib.Path(args[1]).resolve(), args[2] if len(args) > 2 else default)
    elif args == ["check-outputs"]:
        check_outputs()
    elif args[:1] == ["pictures"]:
        draw(args[1] if len(args) > 1 else default)
    else:
        write(args[0] if args else default)
