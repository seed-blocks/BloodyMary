# Install, outputs, MCP

## Install

BloodyMary is before its first release: there is no public download, and how to get access is not decided. `bm` is one file without dependencies. If you have the repository, build it from the source: install the Blood toolchain named in `workspace.blood`, then in the repository `blood build bmcli.main -o ./out/bm`, and put it on the `PATH`.

`bm --version` proves it. MP4, WebM and sounds that are not WAV, such as an MP3 track, also need `ffmpeg` on the `PATH`, whatever you render; stills, GIF, APNG and SVG of a scene do not. Spoken lines need [Vois Studio](https://vois.so); see `sound.md`. If `bm` cannot be installed, say so and use another tool; do not write a scene that nobody can render.

## Outputs

The name decides: `.mp4`, `.webm`, `.gif` (to 50 fps), `.apng`, `.png`, `.jpg`, `.svg`, `.wav` (the mix alone). `frames/%04d.png` writes a numbered sequence.

- **Transparent:** leave out `canvas.background`, and render WebM, APNG, GIF or PNG. For an editor that cannot read VP9 alpha (Final Cut, Premiere), give it PNG frames, or make ProRes: `ffmpeg -framerate 30 -i frames/%04d.png -c:v prores_ks -pix_fmt yuva444p10le overlay.mov`.
- **On top of footage:** `ffmpeg -i film.mp4 -c:v libvpx-vp9 -i overlay.webm -filter_complex "[0][1]overlay" -c:a copy out.mp4`. The decoder has to be named, or the alpha is lost.
- **A part:** `--frames 48:96`, `--frame 52`, `--size 1280x720` (stretches to fit, so keep the shape), `--mute`.
- **For Remotion, HyperFrames or a page:** a transparent WebM is a video element like any other.
- **Other formats of one film** (9:16, 1:1): make another scene file with another `canvas` and other shots, from the same library character. Do not stretch.
- `bm bundle scene.json -o whole.json` writes one file with everything in it, to hand over.
- `bm import` and `bm export` read and write Pivot (`.piv`, `.stk`) and Stick Nodes files.

## Change a scene in place

`bm patch scene.json changes.json` applies a JSON Patch (`[{"op": "replace", "path": "/actors/0/keys/1/x", "value": 640}]`) and writes only when the result passes the check.

## As MCP tools

```json
{"mcpServers": {"bm": {"command": "bm", "args": ["mcp", "--root", "/path/to/scenes"]}}}
```

`schema new patch check critique pose sheet render import export lib_search lib_show`. `sheet` and `critique` with `"full": true` answer with the pictures. Nothing outside the root is read or written. There is no `voice` tool: recordings need the `bm voice` command.
