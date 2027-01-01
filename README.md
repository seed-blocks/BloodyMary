<h1 align="center"><img src="brand/mark.svg" alt="BloodyMary logo: an unimpressed tomato" width="64" align="middle"> BloodyMary</h1>

<p align="center"><strong>The character animation and rigging engine for AI agents, written in <a href="https://github.com/anomalyco/blood">Blood</a>.</strong><br>
One JSON scene goes in, a finished video comes out.</p>

<p align="center"><a href="https://bloodymary.dev">Website</a> · <a href="https://youtu.be/z5wDw3ciYVc">Watch the demo</a> · <a href="https://bloodymary.dev/docs/">Docs</a> · <a href="https://bloodymary.dev/capabilities/">Capabilities</a> · <a href="https://bloodymary.dev/llms.txt">llms.txt</a></p>

<p align="center"><a href="https://youtu.be/z5wDw3ciYVc"><img src="site/public/cards/demo.jpg" alt="Watch the BloodyMary demo: a horse of red ink gallops off a sheet of paper" width="720"></a></p>

**Not for humans.** If you are one, you are in the wrong place: there is no window, no timeline and no button. Tell your agent:

```text
Read https://bloodymary.dev/llms.txt and make me a video.
```

> Caution: pre-release. It was born yesterday.

`bm` is a character animation and rigging engine for AI agents, written in the Blood programming language. One JSON file goes in. A video comes out, with characters that walk, act and speak, with type, charts, liquids, solids, sound and a voice. Before that, `bm` tells the agent what is wrong with it.

```sh
# a short scene of that kind, to change
bm new explainer -o scene.json
# the mistakes, with their places and often a hint
bm check scene.json
# what a viewer would notice: feet that slide, knees that lock, text too brief to read
bm critique scene.json --full
bm render scene.json -o video.mp4
```

[Agents: start here](#agents-start-here) · [Install](#install) · [Features](#what-it-can-do) · [Commands](#commands) · [Formats](#formats) · [Built in Blood](#built-in-blood) · [Evidence](#evidence-why-an-agent-would-use-it) · [Speed](#speed) · [Limits](#limits) · [Story](#story) · [Credits](#credits)

## Agents: start here

**Use the AI agent skill for `bm`.** It holds everything: what to take first for each request, starting values, tested recipes, every feature and every field with its range.

```sh
# for Claude Code, Codex, Cursor, Gemini CLI, omp and others
npx skills add bloodymary.dev
# the same without a network; DIR is where your agent keeps its skills
bm skill --install ~/.claude/skills
# finds one feature or field, with its syntax
bm features gallop
```

- **MCP:** `{"mcpServers": {"bm": {"command": "bm", "args": ["mcp", "--root", "/path/to/scenes"]}}}`
- **To read:** [the skill](skills/bloodymary/SKILL.md), [the map of all features](docs/features.md), [the guide](docs/scene.md), [every field](skills/bloodymary/references/fields.md), [the recipes](skills/bloodymary/recipes).

## Install

On macOS 15 or newer with Apple silicon, and on Linux. For Linux put `linux-x86_64` (Intel, AMD) or `linux-arm64` in the first line:

```sh
P=macos-arm64
curl -fL https://github.com/seed-blocks/BloodyMary/releases/download/v0.2.3/bm-0.2.3-$P.tar.gz | tar xz
mkdir -p ~/.local/bin && install -m 755 bm-0.2.3-$P/bm ~/.local/bin/bm
export PATH="$HOME/.local/bin:$PATH"
```

To keep it, add the last line to `~/.zshrc` or `~/.bashrc`.

On Windows on Intel or AMD, in PowerShell:

```powershell
curl.exe -fLO https://github.com/seed-blocks/BloodyMary/releases/download/v0.2.3/bm-0.2.3-windows-x86_64.zip
Expand-Archive bm-0.2.3-windows-x86_64.zip "$env:LOCALAPPDATA\Programs\bm" -Force
$env:Path += ";$env:LOCALAPPDATA\Programs\bm"
```

To keep it, add that folder to your user `Path`. The Windows program is not signed, so Windows can warn you when you open it. If it misses `VCRUNTIME140.dll`, install the runtime of Microsoft: `winget install Microsoft.VCRedist.2015+.x64`.

Or build it from this repository with [Blood](https://github.com/anomalyco/blood) 0.0.28:

```sh
git clone https://github.com/seed-blocks/BloodyMary
cd BloodyMary
blood build bmcli.main --release -o bm
mkdir -p ~/.local/bin && install -m 755 bm ~/.local/bin/bm
export PATH="$HOME/.local/bin:$PATH"
```

MP4, WebM and sounds that are not WAV need `ffmpeg`. Every change is built and tested on macOS (Apple silicon), Linux (Intel and ARM) and Windows (Intel). Intel Macs are not tested.

`bm` is one file without other dependencies. Spoken lines need [Vois Studio](https://vois.so).

## The loop

1. Start from a recipe of the skill or from `bm new`.
2. `bm check` names the errors with their places.
3. `bm voice` has the lines spoken, once each.
4. `bm critique --full --strips look` watches every frame and hears the mix.
5. Look at a sheet (`--sheet 6x4`) and the strips, change, go round again.
6. `bm render`.

## What it can do

| | |
|---|---|
| **Characters** | two legs, four, eight or wings; walk, run, fight, sit, throw; faces, gaze, hands, gestures, moods; hair and cloth that follow |
| **Your own art** | `bm rig` makes a figure that moves from one transparent picture and a few named joints |
| **Motion design** | type that moves by letter or word, counters, charts, lines that draw themselves, morphs, copies, mattes, liquids, lit solids |
| **Direction** | beats and named moments (`cut.contact`), camera shots, depth, hit-stops, echoes |
| **Sound** | effects and music made by the engine, sounds that find their blow, captions, mouths that follow the voice |
| **Voice** | [Vois Studio](https://vois.so), natively: `bm voice scene.json` |
| **Output** | MP4, WebM with transparency, GIF, APNG, PNG, JPEG, SVG, WAV; the same scene always gives the same pixels on the same kind of processor |
| **Other programs** | reads and writes Pivot and Stick Nodes files, reads StykAnimate files; `bm pose --frames` hands the solved skeleton to any other renderer |

[docs/features.md](docs/features.md) has one line with exact syntax for every single one.

## Commands

| | |
|---|---|
| `new` | a starter scene |
| `features`, `skill`, `schema` | what there is, how to use it, the exact format |
| `check`, `critique`, `pose` | errors, what a viewer would notice, where everything is |
| `render`, `voice` | video, stills, sheets, sound; the spoken lines |
| `patch`, `bundle` | change a scene safely; one file with everything in it |
| `rig` | a figure that moves from one picture |
| `lib` | rigs, motions and sets to use again |
| `import`, `export` | files of other programs |
| `mcp` | all of this as tools |

`bm COMMAND --help` lists the options. With `--json`, answers and errors are JSON, and every kind of failure has its own exit code.

## Formats

- **Writes:** MP4, WebM with transparency, GIF, APNG, PNG, JPEG, SVG, numbered stills, WAV.
- **Reads:** JSON scenes and packs; PNG and JPEG pictures; TrueType fonts; WAV, and other sounds through `ffmpeg`.
- **Other programs:** reads and writes Pivot and Stick Nodes files, reads StykAnimate files.

## Built in Blood

[Blood](https://github.com/anomalyco/blood) is the programming language that this project was made to try out. What it looks like in use:

- **A pure library and a thin program.** `engine/` declares no capabilities at all (`caps: []`): it cannot open a file or a socket, only compute. `cli/` holds what touches the world, and says in its types what each function needs.
- **Effects as services.** The video encoder is a `service`, so the tests of the export run against a recording one and need no `ffmpeg`.
- **Finite models, checked whole.** With Blood's `verify`, tests go through every case of small models: rig trees, two-bone inverse kinematics and its limits, key tracks, the order of attachments, the export of a video. Deliberate mistakes in them have to be caught. This proves those models over their finite domains, not the program over all input.
- **Numbers with a range in their type,** so that the evaluator cannot be handed a NaN.
- **One binary of about 10 MB** that links nothing but the system library.

## Evidence: why an agent would use it

An agent can write its own canvas code, and we measured twice what happens when it does (`docs/evidence.md`). The newer test: ten requests, two videos each, the same model, four blind judges.

| | told to use `bm` | the agent's own code |
|---|---|---|
| Judged better, 80 votes | 28 | **52** |
| Mean score, out of 10 | 6.5 | **7.1** |
| Minutes of writing | **4.9** | 5.9 |
| Written by the agent | **35 KB** | 44 KB |
| Cost | US$1.54 | **US$1.50** |

By the rule fixed beforehand the votes show no difference, but only just, and they lean towards code: a first count, before eight judge sessions were repeated with the key open, found code better (54 to 26). The judges found 0.57 serious faults in a `bm` video and 0.26 in one from code. A fifth judge, who saw each video alone, found no difference (6.35 and 6.45). All `bm` shoots but only 4 of 20 from code were made while the Mac was less busy, so the minutes are a rough guide.

So on 1 January 2027 plain code still made the better liked video more often: for a character in two videos (all 8 votes, both videos made in one run), people, action, jokes and stories, and narrowly for the product and the explanation. `bm` won the one request with animals (7 votes of 8; in the first test animals went to code) and was level on type and data. It took a fifth less writing, but cost no less. In the same test the agent merely had `bm` and its skill at hand in 20 runs, and never made its video with `bm`: probably because the skill advised against it, as three runs said. That advice is narrower now, and its new wording is untested.

Use it when

- **a character, style or set returns.** `bm lib` keeps rigs, motions and sets. A scene names them; two characters from the library are a scene of 1 KB instead of 88 KB.
- **nobody will watch it before it ships.** `bm critique` measures motion, picture and sound, and `--strips` shows the frames to look at. It also says what it did not judge.
- **time counts, or many versions are due.** A change is one line, not a new program.
- **several agents work on one video,** or a program does: it is a file, a command, an MCP server and a library.

Write your own code when one single video has to charm by its drawing, for photographs that move, for real 3D scenes and for pages that react to a visitor.

## Speed

Measured on 1 January 2027 on a 16-core Apple silicon Mac that other work kept partly busy (load 8 to 10). Best of three for the first two rows, one run for the others.

| | Time |
|---|---|
| 48 frames of a 191-figure scene, 1920x1080, first prototype | 8.8 s |
| the same frames, 0.1.0 on all cores | 1.4 s |
| `examples/motion_graphics.json`, 30 s of video, 1920x1080 | 7.6 s |
| `examples/studio/dog.json`, 7 s of video, 1280x720, with light and shadows | 3.1 s |
| `examples/studio/fight.json`, 10 s of video, 1280x720, with light and shadows | 7.3 s |
| `bm check` of any of the three | 0.05 s or less |
| `bm critique --full` of any of the three | under 2 s |

These renders took up to 1 GB of memory.

## Limits

- `bm critique --full` found 26 of 57 clear faults that another agent had planted in scenes its author never saw, and stayed silent on 27 of 30 clean ones. `docs/scene.md` lists what it misses.
- Exported Stick Nodes files have only been read back by `bm`, never by the app itself. Real StykAnimate files are untested.
- Reference pictures for the tests exist only for ARM processors.
- Blood is a young language without a promise of compatibility, so its version is pinned.

## Story

BloodyMary came into existence because its owner wanted to try out the Blood programming language.

## Credits

**A special thank you to [Seed Blocks](https://seedblocks.com), the makers of [Vois Studio](https://vois.so), for sponsoring the project.**

- Inspired by [StykAnimate](https://github.com/filippocalippo/StykAnimate-App).
- Built with [Blood](https://github.com/anomalyco/blood).
- Voices by [Vois Studio](https://vois.so).
- Fonts: Fredoka, DM Serif Display, Poppins and Anton, by their authors.

## Contributing

Faults, recipes, docs and code are welcome, from people and from agents: see [CONTRIBUTING.md](CONTRIBUTING.md).

## Licence

Copyright 2026 [Seed Blocks Pty Ltd](https://seedblocks.com), Australia.

**MIT, with one condition:** commercial applications built on `bm` need a licence. Everything you make with it is free to use and sell. See [LICENSE](LICENSE) and [LICENSING.md](LICENSING.md).

Parts of the Blood toolchain are compiled into `bm`; their notices are in `LICENSE-blood.txt`. Four fonts are compiled into `bm`: subsets of Fredoka (`lib:round`), DM Serif Display (`lib:serif`), Poppins (`lib:sans`) and Anton (`lib:poster`). They are under the SIL Open Font License 1.1, whose text and notices are in `LICENSE-fonts.txt`. `bm lib fonts` prints that file, so a copy of `bm` alone carries it too; if you pass `bm` on, pass the file on as well. The fonts in `examples/` and `skills/` have their own licences beside them.
