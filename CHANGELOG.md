# Changelog

## Unreleased

- `bm rig` takes limbs, hair and cloth from pictures of their own (`layers`), puts them back in place on the whole figure (`whole`), and lets a ponytail or a scarf hang on a person (`more`, `springs`, `order`).
- `bm key` takes the flat colour behind a picture away without a rim of it, and `bm rig` does so by itself.
- `bm rig` moves a joint that lies at the side of its limb to the middle, and a picture whose limbs touch shows no holes any more.

## 0.1.1

- `bm --help` and the readme name bloodymary.dev, which is coming soon.

## 0.1.0

The first release. Before 1.0, a scene may look different after an update: keep a copy of the `bm` that made a film.

### Characters

- People, animals, birds and spiders that walk, run, fight, sit and act from one line each, with faces, gaze, hands, moods, and hair and cloth that follow.
- `bm rig` makes a figure that moves from one transparent picture and a few named joints.
- `cast`, `place`, `shots`, `fight` and `look` give people, sets, camera work and light in a few lines.

### Motion design

- Type that moves by letter or word, counters, charts, lines that draw themselves, morphs, copies, mattes, liquids, lit solids and effects.
- Beats and named moments such as `cut.contact`, camera shots, depth, hit-stops and echoes.

### Sound

- Effects and music made by the engine, sounds that find their blow, captions, and mouths that follow the voice, letters and numbers included.
- `bm voice` speaks a scene's lines with Vois Studio.

### For agents

- `bm check` reports the mistakes in a scene with their places, and with a hint where there is one. `bm critique` reports what a viewer would notice, and what it did not judge.
- `bm lib` keeps rigs, motions and sets for the next film. `bm bundle` puts a scene and all it uses into one file.
- An MCP server, safe edits with `bm patch`, single definitions with `bm schema --part`, and a skill in `skills/bloodymary/`.

### Files

- MP4, WebM with transparency, GIF, APNG, PNG, JPEG, SVG and WAV.
- Reads and writes Pivot and Stick Nodes files, and reads StykAnimate files.
