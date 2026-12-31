---
name: bloodymary
description: Make animated video, motion graphics and animated characters from one JSON scene with the `bm` command (BloodyMary, bloodymary.dev, an engine written in Blood), which checks, criticises, voices and renders its own work without a window. Use it whenever someone wants a finished clip rather than an interface - a promo or launch video, an explainer with a character that talks and gestures, animals that walk or run, kinetic type, an animated chart or counter, a logo that morphs, a fight or action scene, liquids, a sound mix with captions and voice-over, or a transparent overlay (WebM, GIF, APNG, PNG frames) for another video editor - and whenever a `bm` scene file or a character from an earlier video turns up, even if they never name the tool. Not for photoreal footage, real 3D scenes, editing recorded video, or animation inside a web page.
compatibility: The `bm` binary on the PATH. ffmpeg for MP4, WebM and sounds that are not WAV. Vois Studio for spoken lines (optional).
license: Modified MIT
metadata:
  tags: "blood, blood-lang, animation, motion-graphics, video, ai-agents, agent-skills, mcp, lip-sync, kinetic-typography"
  homepage: "https://bloodymary.dev"
---

# BloodyMary (`bm`)

One JSON file goes in; a checked, voiced, rendered film comes out. You say *what happens* ("walk to 700, then wave"), and the engine does the anatomy, the planted feet, the lip sync, the footsteps and the mix. Your part is direction: timing, framing, words, colour.

**Never guess.** `bm features WORD` finds any feature with its exact syntax, and any part (`Shot`, `Emitter`) or field (`lag`) with type, default, range and unit. `references/features.md` is the same map to read whole: everything that `bm` can do, one line each, starting from what you want.

## Start here

```sh
bm --version                                   # not there? references/setup.md
cp SKILL/recipes/presenter.json scene.json     # the nearest recipe; SKILL is the folder of this file. Or: bm new explainer -o scene.json
bm check scene.json
bm critique scene.json --full --strips look    # then open the pictures in look/
bm render scene.json -o film.mp4
```

| They want | Recipe | Read first |
|---|---|---|
| a person who explains, presents, talks to us | `presenter`, `vertical` | `characters.md` |
| people who talk with each other, a small story | `dialogue` | `characters.md`, `camera.md` |
| an animal | `dog` | `animals.md` |
| a fight, a chase, stunts | `fight` | `actions.md` |
| words that move, a title, a promo | `promo`, `logo`, `product` | `graphics.md` |
| numbers that tell something | `chart`, `chart_bars` | `graphics.md` |
| a transparent overlay, a lower third, a sticker | `lower_third`, `loop` | `setup.md` |
| water, smoke, sparks, glow | `liquid` | `effects.md` |
| a voice, music, captions | any | `sound.md` |
| a figure that is one picture | `bm rig` | `rigs.md` |

All in `recipes/` and `references/`. Each reference begins with **Decide**: what to take first, with values that work, and how to tell that it is right. One or two of them are enough for a film. For every film: `basics.md` (time, keys, eases), `studio.md` (look, cast, place, words), `camera.md` (shots), `notes.md` (what a finding means and the first repair).

## The loop

1. **Say the film in one sentence**, and the moment that it is for. That moment gets the closest shot, half a second of quiet before it, and a second after it.
2. **Reuse.** `bm lib list`; the `cast` line or the library item of an earlier film.
3. **Write small.** `look`, `place`, `cast`, actions, `shots`, `words`. Tie times to names (`hello.end`, `cut.contact-6`), not to numbers: when the voice changes, everything follows.
4. **`bm check`** until it is silent.
5. **`bm voice`** before polish: real lengths replace guesses. Without Vois, see `sound.md`.
6. **`bm critique --full --strips look`**: repair every fault.
7. **Look**: `bm render scene.json -o sheet.png --sheet 6x4`, the strips, one full-size still for each text and each contact. The critic measures defects, not taste.
8. **Render**, and give the owner the file with one line on what is not perfect.

All of it takes seconds, so go round again rather than guess. Two or three rounds are normal. More than about ten things on screen: write a short `build.py` with `scripts/bmkit.py` beside it, and leave both with the film.

## What loses a film

From blind tests, in the order in which it cost votes:

1. **Figures that move like puppets**, or limbs and hair that break: use actions, not bone keys; read the strips of every fast move.
2. **The moment that the film is for is skipped, hidden or falls flat**: no smoke, flash, cut or word over it.
3. **Words or numbers cut off or covered**: type on a `screen` layer, no push-in on a list, old words out before new ones come.
4. **The figure is not the person asked for**: age, build, hair and clothes in `cast`; look at a still and try three seeds.
5. **Everything flat from the side**: a wide, a medium and a close shot at least.

What made films win: big readable faces, a small story that a child can follow, one idea at a time, a last picture that is held for 1 to 1.5 s, and a place with a look instead of a blank sheet.

## When not to use `bm`

Say so and take the better tool:

- photoreal pictures or filmed people: a video model or real footage;
- a true 3D scene with cameras, materials and shadows: Three.js or Blender (`bm` turns simple solids and flat art in space, no more);
- anything that a viewer clicks, scrolls or resizes: SVG, CSS or canvas in the page;
- cutting, colouring or subtitling recorded footage: ffmpeg or an editor. Do make its overlays with `bm`, as transparent WebM;
- one single film that stands or falls with the acting of drawn people: a drama, a chase, a joke told by a face. In a blind test the same agent's own canvas code was liked better there. In the same test `bm` won the one request with animals, was level on type and data, and took a fifth less writing, but cost no less. It also lost all 8 votes on a character in two films, both made in one run: the woman looked young and stiff, so look hard at who your figure is. Use `bm` for animals, type and data, for explanations when time counts (code won those narrowly, 5 votes to 3), for changes to come, and when the same figure must return exactly in later films;
- a single static diagram, or one shape that slides once: a few lines of SVG are quicker.

## Traps

- y points **down**; angles turn clockwise; times are ticks (`fps` of them a second).
- An actor stands on its `y`, at the ground between its feet. In a `place` leave `y` out.
- An ease stands on the key where the move begins, and a key wins over an action.
- Actions stand in the order of time. One without `start` follows the one before it. An action has two names, `sit.start` and `sit.end`; a line or a beat stands alone (`hello`).
- A pose is `"@hero"` in a key and `{"type": "pose", "name": "hero"}` as an action.
- `mood` and `hands` are for people; `gaze` and `face` also for dogs, cats, foxes and wolves.
- Barks and howls make no sound; captions cannot be moved; `--frame` takes a number, and `python3 scripts/moment.py scene.json cut.contact` tells it.
- Fonts are TrueType, or `lib:round`, `lib:serif`, `lib:sans`, `lib:poster`.
