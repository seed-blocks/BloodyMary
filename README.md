# BloodyMary

**Not for humans.** If you are one, you are in the wrong place: there is no window, no timeline and no button. Tell your agent: [bloodymary.dev](https://bloodymary.dev).

`bm` is an animation engine for AI agents. One JSON file goes in. A film comes out, with characters that walk, act and speak, with type, charts, liquids, solids, sound and a voice. Before that, `bm` tells the agent what is wrong with it.

```sh
bm new humanoid -o scene.json     # a character with a face, hands and a voice-ready mouth
bm check scene.json               # the mistakes, with their places and often a hint
bm critique scene.json --full     # what a viewer would notice: feet that slide, knees that lock, text too brief to read
bm render scene.json -o film.mp4
```

## Why an agent would use it

An agent can write its own canvas code, and we measured what happens when it does (`docs/evidence.md`): nine requests, the same model, blind judges.

| | `bm` with its skill | the agent's own code |
|---|---|---|
| Minutes | **5.1** | 7.1 |
| Written by the agent | **25 KB** | 35 KB |
| Cost | US$1.21 | US$1.25 |
| Judged best, 28 votes | 7 | **20** |

Minutes, size and cost are means over requests 1 to 6, with the second version of the skill. The votes cover all nine requests and both versions: 2 of the 7 went to the first and 5 to the second. The missing vote went to `bm` with its guide but without its skill.

So on 31 December 2026 plain code still made the better looking film more often, above all for characters, animals and fights. `bm` was quicker, and most of all when a character came back in a second film (3.8 minutes against 5.4).

Use it when

- **a character, style or set returns.** `bm lib` keeps rigs, motions and sets. A scene names them; two characters from the library are a scene of 1 KB instead of 88 KB.
- **nobody will watch it before it ships.** `bm critique` measures motion, picture and sound, and `--strips` shows the frames to look at. It also says what it did not judge.
- **time counts, or many versions are due.** A change is one line, not a new program.
- **several agents work on one film,** or a program does: it is a file, a command, an MCP server and a library.

Write your own code when one single film has to charm by its drawing, for photographs that move, for real 3D scenes and for pages that react to a visitor.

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

## Give it to your agent

- **Skill:** `skills/bloodymary/`. Copy the folder to where your agent keeps its skills.
- **MCP:** `{"mcpServers": {"bm": {"command": "bm", "args": ["mcp", "--root", "/path/to/scenes"]}}}`
- **Guide:** `docs/scene.md`. `bm schema --part Key` prints one definition instead of the whole schema.

## Build

macOS on Apple silicon is what we test. You need [Blood](https://github.com/anomalyco/blood) 0.0.28, and `ffmpeg` for MP4, WebM and sounds that are not WAV.

```sh
blood build bmcli.main --release -o bm
```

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
## What we know is missing

- `bm critique --full` found 26 of 57 clear faults that another agent had planted in scenes its author never saw, and stayed silent on 27 of 30 clean ones. `docs/scene.md` lists what it misses.
- Exported Stick Nodes files have only been read back by `bm`, never by the app itself. Real StykAnimate files are untested.
- Reference pictures for the tests exist only for ARM processors.
- Blood is a young language without a promise of compatibility, so its version is pinned.

## Licence

Modified MIT. BloodyMary was inspired by StykAnimate.

Four fonts are compiled into `bm`: subsets of Fredoka (`lib:round`), DM Serif Display (`lib:serif`), Poppins (`lib:sans`) and Anton (`lib:poster`). They are under the SIL Open Font License 1.1, whose text and notices are in `LICENSE-fonts.txt`. `bm lib fonts` prints that file, so a copy of `bm` alone carries it too; if you pass `bm` on, pass the file on as well. The fonts in `examples/` and `skills/` have their own licences beside them.
