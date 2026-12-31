# Import files from other programs

Read this when you have a file from Pivot, Stick Nodes or StykAnimate, or need to export a scene to Pivot or Stick Nodes.

Contents: [Import a file](#import-a-file) · [What is imported](#what-is-imported) · [Export a file](#export-a-file) · [Reuse a figure](#reuse-a-figure) · [Troubleshooting](#troubleshooting)

<!-- clip examples/stick.json: A stick figure like those of Pivot and Stick Nodes. -->

## Import a file

```sh
bm import walk.piv -o walk.json        # writes a scene; its pictures go into walk_assets/
bm check walk.json
bm render walk.json -o walk.mp4
```

| Program | Import | Export |
|---|---|---|
| Pivot | `.piv` (versions 2 to 5), `.stk` | `.piv`, `.stk` |
| Stick Nodes | `.nodes`, `.nodemc`, `.stknds`, and zips of them | `.nodes`, `.stknds` |
| StykAnimate | `.stkz`, `.styk`, `.stykmov`, as far as the format is known | |

`bm` cannot import video, Spine, Rive, Lottie, After Effects or animated SVG files. To use a static SVG, paste its path data into a `shape`.

## What is imported

Figures, poses, keys, joins, pictures and the camera. Anything without an equivalent is reported as `dropped`, so read the warnings. Imported bones are named `b1`, `b2` and so on. Imported figures have no `roles`: they play their own keys, but `actions` do not work on them until you add [roles](actions.md#actions).

## Export a file

```sh
bm export scene.json -o scene.piv                  # stops with exit code 5 and lists what would be lost
bm export scene.json -o scene.piv --allow-lossy    # exports anyway
```

Lines, circles, keys and joins are kept. Shapes and brush strokes become pictures. Meshes, effects, filters, sound and layer opacity are left out. Exported Stick Nodes files have only been tested with `bm` itself, not with the Stick Nodes app.

## Reuse a figure

An imported scene also works as a pack, so you can use its rig in another scene:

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

The id of the rig is in the `rigs` list of `walk.json`. `bm pose walk.json --frame 0` prints the names of the bones and slots.

## Troubleshooting

| Problem | Fix |
|---|---|
| `bad_file` with `unsupported` | `bm` does not know this version: save the file again in its own program |
| `bad_file` with `truncated` or `bad_checksum` | the file is damaged: ask for another copy |
| `lossy`, exit code 5 | read the list, and use `--allow-lossy` if your user agrees |
| a picture sits in the wrong place on its bone | StykAnimate files do not store the position: set `x` and `y` of the sprite |
