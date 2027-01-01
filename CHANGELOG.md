# Changelog

## 0.2.3

- Downloads for Linux (Intel and ARM) and Windows (Intel), beside the one for macOS. The Linux program is one static file and needs no particular distribution.
- Windows: pictures, sounds, packs and outputs are found by their native paths, the library uses the profile folder when `HOME` is not set, and `bm mcp` refuses a request that names a network share outside its root before it opens it.
- `bm lib gc` keeps a file whose item names it with backslashes.

## 0.2.2

- The download for macOS is signed by Seed Blocks Pty Ltd and notarised by Apple, so macOS opens it without a warning. The engine is that of 0.2.1.

## 0.2.1

Repairs from an inspection of everything that 0.2.0 changed.

- A cue such as `walk.end` is right for a figure that has a `size`.
- `reach` uses the hand that the scene states, also for a figure that faces the viewer.
- A thing in the hand hides at the right moment when its holder is frozen.
- A finished `morph` stays on a figure that turns round.
- `bm rig` leaves a picture where it is when it already fits.
- Scenes with very many pickups, or with a gaze at a very large mesh, are refused before they cost too much time or memory.

## 0.2.0

- **New licence, by Seed Blocks Pty Ltd:** a Modified MIT License. Making videos with `bm` is free, for commercial purposes too. A commercial application built on `bm` needs a licence. `LICENSING.md` explains it with examples.
- **Documentation** at bloodymary.dev/docs: guides by task, every recipe with its clip, every field, command, code and MCP tool, and each page also as Markdown. The skill has the same guides.
- **People of `cast` look different:** larger heads, fuller trunks and limbs, calmer eyes. A seed gives the same clothes and hair as before, on the new body. The starter's trunk now bends at the waist, which it did not. Keep a copy of the `bm` that made a video.
- `cast` takes an `age`: `child`, `teen`, `adult` or `old`, with its own proportions, face, posture and pace. New are the hair `plait`, the clothes `overcoat`, `apron` and `pyjamas`, and the extras `beanie`, `nightcap`, `big_beard`, `backpack` and `peg_leg`.
- New actions: `reach` to a place, with `busy`, `take` and `give`; `read`, `stare`, `hang` and `climb`. New things to hold: `letter`, `scissors`, `comb`.
- Bodies have weight: the trunk, head and arms follow a start, a stop and a reach, people who wait stand each in their own way and shift from leg to leg, and a plait hangs on somebody who walks. `"weight": 0` in `roles` and `"air": 0` on a spring turn that off.
- What somebody holds is hidden when its holder is.
- `bm rig` takes limbs, hair and cloth from pictures of their own (`layers`), puts them back in place on the whole figure (`whole`), and lets a ponytail or a scarf hang on a person (`more`, `springs`, `order`).
- `bm key` takes the flat colour behind a picture away without a rim of it, and `bm rig` does so by itself.
- `bm rig` moves a joint that lies at the side of its limb to the middle, and a picture whose limbs touch shows no holes any more.
- `bm rig` names a shoulder that closes in toward the neck, and says where its joint belongs.
- A walk holds the chest up at any pace. Only a run, a mood or `lean` bends the back.
- Figures that turn round: a rig with a `turnaround` takes pictures of several sides, and `turn` in degrees shows the right one. Knees, elbows and toes face with the body, and a `gaze` turns the head on its own.
- Named shots frame a figure with a rig of its own by its drawn height.
- Solids have no light seams between their faces.
- A thing that is picked up or given away hides with whoever holds it, and sits in the middle of the hand.
- The voice of a line takes a written `direction` and a `take` for Vois Omni and Craft.

## 0.1.1

- `bm --help` and the readme name bloodymary.dev, which is coming soon.

## 0.1.0

The first release. Before 1.0, a scene may look different after an update: keep a copy of the `bm` that made a video.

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
- `bm lib` keeps rigs, motions and sets for the next video. `bm bundle` puts a scene and all it uses into one file.
- An MCP server, safe edits with `bm patch`, single definitions with `bm schema --part`, and a skill in `skills/bloodymary/`.

### Files

- MP4, WebM with transparency, GIF, APNG, PNG, JPEG, SVG and WAV.
- Reads and writes Pivot and Stick Nodes files, and reads StykAnimate files.
