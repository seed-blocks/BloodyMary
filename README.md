# BloodyMary

**An animation engine for AI agents, written in [Blood](https://github.com/anomalyco/blood).** One JSON file goes in, a film comes out.

**Not for humans.** If you are one, you are in the wrong place: there is no window, no timeline and no button. Tell your agent: [bloodymary.dev](https://bloodymary.dev/llms.txt).

`bm` is an animation engine for AI agents, written in the Blood programming language. One JSON file goes in. A film comes out, with characters that walk, act and speak, with type, charts, liquids, solids, sound and a voice. Before that, `bm` tells the agent what is wrong with it.

```sh
bm new explainer -o scene.json    # a short scene of that kind, to change
bm check scene.json               # the mistakes, with their places and often a hint
bm critique scene.json --full     # what a viewer would notice: feet that slide, knees that lock, text too brief to read
bm render scene.json -o film.mp4
```

[Agents: start here](#agents-start-here) · [Install](#install) · [Features](#what-it-can-do) · [Commands](#commands) · [Formats](#formats) · [Built in Blood](#built-in-blood) · [Evidence](#evidence-why-an-agent-would-use-it) · [Speed](#speed) · [Limits](#limits) · [Story](#story) · [Credits](#credits)

## Agents: start here

**Use the AI agent skill for `bm`.** It holds everything: what to take first for each request, starting values, tested recipes, every feature and every field with its range.

```sh
npx skills add bloodymary.dev      # for Claude Code, Codex, Cursor, Gemini CLI, omp and others
bm skill --install ~/.claude/skills  # the same without a network; DIR is where your agent keeps its skills
bm features gallop                 # finds one feature or field, with its syntax
```

- **MCP:** `{"mcpServers": {"bm": {"command": "bm", "args": ["mcp", "--root", "/path/to/scenes"]}}}`
- **To read:** [the skill](skills/bloodymary/SKILL.md), [the map of all features](docs/features.md), [the guide](docs/scene.md), [every field](skills/bloodymary/references/fields.md), [the recipes](skills/bloodymary/recipes).

## Install

There is no public download of `bm` yet, and how to get access is not decided. With this repository you can build it: macOS on Apple silicon is what we test. You need [Blood](https://github.com/anomalyco/blood) 0.0.28, and `ffmpeg` for MP4, WebM and sounds that are not WAV.

```sh
blood build bmcli.main --release -o bm
```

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
| `render`, `voice` | film, stills, sheets, sound; the spoken lines |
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

An agent can write its own canvas code, and we measured twice what happens when it does (`docs/evidence.md`). The newer test: ten requests, two films each, the same model, four blind judges.

| | told to use `bm` | the agent's own code |
|---|---|---|
| Judged better, 80 votes | 28 | **52** |
| Mean score, out of 10 | 6.5 | **7.1** |
| Minutes of writing | **4.9** | 5.9 |
| Written by the agent | **35 KB** | 44 KB |
| Cost | US$1.54 | **US$1.50** |

By the rule fixed beforehand the votes show no difference, but only just, and they lean towards code: a first count, before eight judge sessions were repeated with the key open, found code better (54 to 26). The judges found 0.57 serious faults in a `bm` film and 0.26 in one from code. A fifth judge, who saw each film alone, found no difference (6.35 and 6.45). All `bm` films but only 4 of 20 from code were made while the Mac was less busy, so the minutes are a rough guide.

So on 1 January 2027 plain code still made the better liked film more often: for a character in two films (all 8 votes, both films made in one run), people, action, jokes and stories, and narrowly for the product and the explanation. `bm` won the one request with animals (7 votes of 8; in the first test animals went to code) and was level on type and data. It took a fifth less writing, but cost no less. In the same test the agent merely had `bm` and its skill at hand in 20 runs, and never made its film with `bm`: probably because the skill advised against it, as three runs said. That advice is narrower now, and its new wording is untested.

Use it when

- **a character, style or set returns.** `bm lib` keeps rigs, motions and sets. A scene names them; two characters from the library are a scene of 1 KB instead of 88 KB.
- **nobody will watch it before it ships.** `bm critique` measures motion, picture and sound, and `--strips` shows the frames to look at. It also says what it did not judge.
- **time counts, or many versions are due.** A change is one line, not a new program.
- **several agents work on one film,** or a program does: it is a file, a command, an MCP server and a library.

Write your own code when one single film has to charm by its drawing, for photographs that move, for real 3D scenes and for pages that react to a visitor.

## Speed

Measured on 1 January 2027 on a 16-core Apple silicon Mac that other work kept partly busy (load 8 to 10). Best of three for the first two rows, one run for the others.

| | Time |
|---|---|
| 48 frames of a 191-figure scene, 1920x1080, first prototype | 8.8 s |
| the same frames, 0.1.0 on all cores | 1.4 s |
| `examples/motion_graphics.json`, 30 s of film, 1920x1080 | 7.6 s |
| `examples/studio/dog.json`, 7 s of film, 1280x720, with light and shadows | 3.1 s |
| `examples/studio/fight.json`, 10 s of film, 1280x720, with light and shadows | 7.3 s |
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

## Licence

Copyright 2026 [Seed Blocks Pty Ltd](https://seedblocks.com), Australia.

[Modified MIT License](LICENSE): the MIT text with one added condition. **Selling what `bm` makes is free. Selling software with `bm` in it needs a commercial licence.**

- **Free, for commercial purposes too:** YouTube videos that earn money, films for clients, adverts, demos, and any use inside your company.
- **Needs a commercial licence:** an app, website, online service, game, plugin or other software that contains or runs `bm` and is offered for commercial purposes. Write to [hello@seedblocks.com](mailto:hello@seedblocks.com).

[LICENSING.md](LICENSING.md) goes through the cases, one by one.

Parts of the Blood toolchain are compiled into `bm`; their notices are in `LICENSE-blood.txt`. Four fonts are compiled into `bm`: subsets of Fredoka (`lib:round`), DM Serif Display (`lib:serif`), Poppins (`lib:sans`) and Anton (`lib:poster`). They are under the SIL Open Font License 1.1, whose text and notices are in `LICENSE-fonts.txt`. `bm lib fonts` prints that file, so a copy of `bm` alone carries it too; if you pass `bm` on, pass the file on as well. The fonts in `examples/` and `skills/` have their own licences beside them.
