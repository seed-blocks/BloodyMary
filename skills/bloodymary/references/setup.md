# Installation, commands and output

Read this to install `bm`, choose an output format, run the commands in the right order, connect it over MCP, or import and export files.

Contents: [Install](#install) · [Output formats](#output-formats) · [Commands](#commands) · [MCP server](#mcp-server) · [Rendering](#rendering) · [Import and export](#import-and-export)

## Install

Run `bm --version` to check whether `bm` is installed. If it is not, https://bloodymary.dev/llms.txt says how to get it. `bm` is a single file without dependencies. Some features need other programs:

- **`ffmpeg`** on the `PATH` for MP4, WebM and any sound file that is not WAV, such as an MP3 track. Stills, GIF, APNG and SVG work without it.
- **[Vois Studio](https://vois.so)** for spoken lines: see `sound.md`.

If you cannot get `bm`, say so and use another tool. Do not write a scene that nobody can render.

To install the skill, run `npx skills add bloodymary.dev`. Without a network, `bm skill` prints it, and `bm skill --install DIR` writes it into the folder where your agent keeps its skills. `bm features WORD` looks up a feature or the fields of a part.

- **Symbolic links:** the skills folder itself can be a link. `bm skill --install` refuses links at `bloodymary` or at any path inside it, even with `--force`.
- **Updates** replace only files that you have not changed; the hashes are in `.bm-skill.json`, so keep that file. Use `--force` to overwrite changed or unknown files and the record itself.

`bm` is free, and your videos are yours for any purpose. Only a commercial application that contains or runs `bm` needs a commercial licence: see [licence.md](licence.md).

## Output formats

| For | Render | |
|---|---|---|
| a finished video | `.mp4` | quality 18 is good; 14 for further editing, 24 for a small file |
| an overlay for an editor or a page | `.webm` without a `background` | Premiere and Final Cut do not read its transparency: PNG frames, or ProRes as below |
| a chat, a mail | `.gif` | 600 px and 15 to 24 fps, no gradients; `.apng` for clean edges |
| a thumbnail, a slide | `.png` with `--frame` | |
| art for the web | `.svg` with `--frame` | shapes and lines stay vector; meshes, filters and solids with several faces in view use embedded pictures |
| only the sound | `.wav` | |
| frames for another program | `frames/%04d.png` | |

```sh
ffmpeg -framerate 30 -i frames/%04d.png -c:v prores_ks -pix_fmt yuva444p10le overlay.mov
ffmpeg -i video.mp4 -c:v libvpx-vp9 -i overlay.webm -filter_complex "[0][1]overlay" -c:a copy out.mp4
```

`-framerate` is the `fps` of the scene. In the second line the decoder has to be named, or the transparency is lost. `--frames 48:96` renders a part, `--mute` leaves out the sound, `--jobs` limits how many frames are drawn at once. For Remotion, HyperFrames or a page, a transparent WebM is a video element like any other.

## Commands

A scene is one JSON file. `bm` checks it, tells you where everything is, and renders it. You never need a window.

```sh
bm new explainer -o scene.json         # or fight, story, promo, talk: a short scene of that kind, to change
bm new teacher -o scene.json           # or anybody that `cast` knows: woman, robot, puppy, tabby, horse and so on
bm new humanoid -o scene.json          # a character with its whole rig written out; also stick, bird, spider
bm rig ana.png --joints ana.json -o ana_scene.json   # a rig from one picture of a whole figure
bm lib list                            # what a scene can use without writing it
bm check scene.json --json             # the problems, each with a JSON pointer and often a hint
bm pose scene.json --frame 12          # where bones, slots and IK ended up, in canvas pixels
bm pose scene.json --frames 0:132      # the same for each of these ticks, in one answer
bm critique scene.json                 # what is wrong with the motion, and which key to change
bm critique scene.json --full --strips look   # also every frame and the mix, and pictures of the moments to look at
bm render scene.json -o sheet.png --sheet 6x4   # 24 moments in one picture
bm render scene.json -o out.mp4
```

Work in that order: **check, pose, critique, critique --full, look at the strips, render**. `bm schema --part Bone` prints the schema of one thing with all that it needs, `bm schema --list` names the parts, and `bm schema` alone prints everything, which is long.

`bm pose` also lists `order`: every slot and effect that the frame draws, from back to front, across layers, actor `z` and `attach.under`. Slots that show nothing are not in it.

`bm pose --frames A:B` prints `{"fps", "width", "height", "from", "to", "trail", "frames": [...], "next"}`, where each of `frames` is what `--frame` prints for that tick. The scene is read and prepared once, so a program that draws the figure itself asks once and not for each tick. `--actor ID` leaves out all other actors, which makes the answer of a full scene much shorter. As a tool of an agent, one answer holds about a megabyte: `next` is then the tick to ask on from, and null when the range is whole.

Units are pixels, degrees and ticks (one tick is one frame). x points right, y points **down**, angle 0 points right, and positive angles turn clockwise. Unknown fields are errors.

## MCP server

`bm mcp --root DIR` serves the commands over standard input and output by the Model Context Protocol:

<!-- shown: the settings of an agent -->
```json
{"mcpServers": {"bm": {"command": "bm", "args": ["mcp", "--root", "/path/to/scenes"]}}}
```

The tools are `features` (this map, or a file of the skill), `schema`, `new`, `patch`, `check`, `critique`, `pose`, `sheet`, `render`, `import`, `export`, `lib_search` and `lib_show`. `sheet` answers with the picture itself: evenly spaced frames, or one still with `frame`, `onion` and `trail`. Paths count from the root, and nothing outside of it is read or written, not even a picture or a pack that a scene names. The library is `.bm/lib` in the root, then the one beside the scene; `$BM_LIB` and `~/.bm/lib` count only when they lie inside the root.

## Rendering

The name chooses the format: `.mp4`, `.webm` (keeps transparency), `.gif` (up to 50 frames a second), `.apng`, `.png`, `.jpg`, `.svg`. `%04d` in the name of a still writes a numbered sequence. `--size` stretches to fit. MP4, WebM and sounds that are not WAV need `ffmpeg` on the `PATH`; nothing else does. A `.wav` holds the sound alone.

Two marks help you judge motion from one still (`.png` or `.jpg`):

```sh
bm render scene.json -o arc.png --frame 40 --onion 3:6 --trail hero/hand_r --frames 10:80
```

- `--onion N[:STEP]` lays N earlier poses (blue) and N later ones (orange), STEP ticks apart, behind the actors that move. N is at most 24.
- `--trail ACTOR/BONE` draws the path of the bone's tip as the still's camera sees it. There is a dot for each tick, so wide gaps are fast and dense dots are slow. Every tenth tick has a larger dot, and the still's own tick a white one. `--frames` limits the path.

The same scene always gives the same pixels on the same kind of processor.

## Import and export

`bm import` reads Pivot `.piv` (versions 2 to 5) and `.stk`, and Stick Nodes `.nodes`, `.nodemc`, `.stknds` and zips of them. `bm export` writes `.piv`, `.stk`, `.nodes` and `.stknds`. An export that would lose anything stops with exit code 5 and lists the losses; `--allow-lossy` writes it anyway.

It also reads StykAnimate's `.stkz`, `.styk` and `.stykmov`, as far as their layout is known: figures, their poses and keys, joins, images and the camera. Everything else is a note, among it text, clip frames, layers with their own timeline, rigs and styles. An image has no known place on its bone and holds the bone by its bottom corners. No file made by StykAnimate itself has been tried yet.

A Stick Nodes project holds shapes, brush strokes and images as pictures in front of or behind the lines of their actor. A `.nodes` figure has no pictures.

Files for Stick Nodes have only been read back by `bm` itself. No Stick Nodes app has confirmed them yet.
