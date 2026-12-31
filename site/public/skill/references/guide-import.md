# Bring in a file from another program

Read it when there is a file from Pivot, Stick Nodes or StykAnimate, or when a scene should go back to Pivot or Stick Nodes.

Contents: [Read a file](#read-a-file) · [What comes along](#what-comes-along) · [Write a file](#write-a-file) · [Use a figure in a film](#use-a-figure-in-a-film) · [What goes wrong](#what-goes-wrong)

## Read a file

```sh
bm import walk.piv -o walk.json        # a scene like any other; pictures go into walk_assets/
bm check walk.json
bm render walk.json -o walk.mp4
```

| Program | Reads | Writes |
|---|---|---|
| Pivot | `.piv` (versions 2 to 5), `.stk` | `.piv`, `.stk` |
| Stick Nodes | `.nodes`, `.nodemc`, `.stknds`, and zips of them | `.nodes`, `.stknds` |
| StykAnimate | `.stkz`, `.styk`, `.stykmov`, as far as their layout is known | |

There is no import of video, Spine, Rive, Lottie, After Effects or SVG animation. A still SVG comes in by hand: paste its path data into a `shape`.

## What comes along

Figures, their poses and keys, joins, pictures and the camera. Whatever has no equal is told as a note `dropped`, so read the notes. The names of imported bones are `b1`, `b2` and so on, and an imported figure has no `roles`: it plays its own keys, but `actions` do not work on it until you add [roles](actions.md#actions).

## Write a file

```sh
bm export scene.json -o scene.piv                  # stops with exit code 5 and lists what would be lost
bm export scene.json -o scene.piv --allow-lossy    # writes it anyway
```

Lines, circles, keys and joins survive. Shapes and brush strokes become pictures. Meshes, effects, filters, sound and layer opacity are left out. No Stick Nodes app has confirmed the files yet: they were only read back by `bm` itself.

## Use a figure in a film

The imported scene is also a pack. Take its rig into another scene:

<!-- shown: it uses the file walk.json from the step before, and the id of the rig in it -->
```json
{
  "use": [{"from": "./walk.json", "rigs": ["figure_type_2"]}],
  "canvas": {"width": 1280, "height": 720, "background": {"type": "solid", "color": "#fce9d4"}},
  "duration": 48,
  "layers": [{"id": "main"}],
  "actors": [{"id": "a", "rig": "figure_type_2", "layer": "main", "keys": [{"t": 0, "x": 640, "y": 500}]}]
}
```

`bm lib show` and `bm pose walk.json --frame 0` print the names that it has.

## What goes wrong

| You see | Do |
|---|---|
| `bad_file` with `unsupported` | a version that `bm` does not know: save the file again in its program |
| `bad_file` with `truncated` or `bad_checksum` | the file is damaged: ask for it again |
| `lossy`, exit code 5 | read the list; `--allow-lossy` if the owner agrees |
| a picture hangs at the wrong place of its bone | StykAnimate files do not say where it belongs: set `x`, `y` of the sprite |
