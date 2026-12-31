---
name: bloodymary
description: Make animated video, motion graphics and animated characters from one JSON scene with the `bm` command (BloodyMary, bloodymary.dev), which checks, criticises, voices and renders its own work without a window. Use it whenever someone wants a finished clip rather than an interface - a promo or launch video, an explainer with a character that talks and gestures, animals that walk or run, kinetic type, an animated chart or counter, a logo that morphs, a fight or action scene, liquids, a sound mix with captions and voice-over, or a transparent overlay (WebM, GIF, APNG, PNG frames) for another video editor - and whenever a `bm` scene file or a character from an earlier video turns up, even if they never name the tool. Not for photoreal footage, real 3D scenes, editing recorded video, or animation inside a web page.
compatibility: The `bm` binary on the PATH. ffmpeg for MP4, WebM and sounds that are not WAV. Vois Studio for spoken lines (optional).
---

# BloodyMary (`bm`)

One JSON file goes in; a checked, voiced, rendered film comes out. You describe *what happens* ("walk to 700, then wave"), and the engine does the anatomy, the planted feet, the lip sync, the footsteps and the mix. Your value is direction: timing, framing, words, colour. Spend your effort there.

## Start here

```sh
bm --version || echo "not installed: see references/setup.md"
S=<folder of this skill>
bm new explainer -o scene.json    # or fight, story, promo, talk, or a kind such as teacher, robot, puppy, horse: change the nearest
python3 $S/scripts/fields.py Key SlotPose Shot                 # any part of the format, one line a field; no name: all names
bm check scene.json
```

| They want | Start from | Read before you write |
|---|---|---|
| a person who explains, presents, talks to us | `bm new explainer`, `talk` or `promo` | `references/characters.md`, Make one |
| people or animals who act a story | `bm new story`, or a kind | `references/characters.md`, Make one |
| a fight, a chase, stunts | `bm new fight` | `references/characters.md`, Fights |
| a figure that is one picture (a mascot, a painting) | `bm rig` | `references/characters.md`, A figure from a picture |
| an animal | `bm new puppy`, `tabby`, `horse`, `fox` | `references/characters.md`, Animals |
| words that move, a title | `$S/assets/type.json` (copy `$S/assets/fonts` too) | `references/graphics.md` |
| numbers that tell a story | `$S/assets/chart.json`, or `chart` in one line | `references/graphics.md`, Charts |
| morphs, liquids, solids, masks, patterns | `type.json` | `references/graphics.md` |
| a voice, music, captions | any | `references/sound.md` |
| a still, a transparent overlay, frames for an editor | any | `references/setup.md`, Outputs |

`fields.py` replaces guessing and long printouts: `bm schema` alone is 600 KB. The names that come up most: `Key BonePose SlotPose IkPose`, `Attachment.text Animate TextIn Count TextSpan`, `Attachment.shape ShapePart`, `Shot Motion Layer`, `EffectKind.explosion`, `Action.move`, `Sound Music AudioTrack`.

**More than about ten things on screen?** Write a short `build.py` instead of the JSON: copy `$S/scripts/bmkit.py` beside it (`scene, text, path, art, put, rise, save`; its first lines show how). Leave both with the film, so that the next change is one line.

## The loop

1. **Reuse.** `bm lib list` first. Somebody from `cast` comes back by the same line: copy the actor with its `cast`, `seed` and `size`; there is nothing to put into the library. A rig of your own or from a picture belongs there: `bm lib add ana.json`, then `"use": ["lib:ana"]`. Change it with `"extends"` and a `palette`; do not copy a rig into the scene, because a rig is 100 KB and a variant is one line.
2. **Write small.** Get every shot blocked with plain shapes and actions, then add. Tie things to names, not to numbers: `beats`, lines (`hello`, `hello.end`) and actions with an `id` (`cut.contact`) can stand wherever a tick is asked for, with an offset (`"cut.contact-6"`). When the voice changes length, everything follows.
3. **`bm check scene.json`** names the errors with their places, often with a hint. Fix them all in one go.
4. **Voice before polish.** `bm voice scene.json` makes the recordings, and real lengths replace guesses. Without Vois, see `references/sound.md`.
5. **`bm critique scene.json --full --strips look`** finds sliding feet, popped limbs, covered or tiny text, flicker, a voice under the music, sounds off their blow. Fix each fault or say why it stays. `references/notes.md` explains the codes.
6. **Look.** `bm render scene.json -o sheet.png --sheet 6x4`, open it, then open the strips in `look/`. The critic measures defects, not taste: only your eyes tell whether the frame is empty, the pose is weak or a card is overfull. Check full-size stills (`--frame N`) for text, faces and the moment of each contact; `scripts/moment.py` tells the tick of a name like `cut.contact`.
7. **`bm render scene.json -o out.mp4`**, and give the owner the file, with one line on what was not perfect.

All of it takes seconds, so go round again rather than guess. Two or three rounds are normal.

## What makes it look good

The engine keeps you from being wrong; these keep you from being dull. They are what first drafts lack most often.

- **Fill the frame.** `size` is the height in pixels: 0.5 to 0.7 of the frame for whole figures. Somebody who talks to us alone is close by default; leave it so. A close shot (`camera.shots` with `zoom` 1.8 on the face) sells a feeling better than any gesture.
- **Give it a place and a look.** `"place"` (`meadow street room forest stage sky studio temple`, with a `time`) and `"look"` (`soft3d ink night paper print flat`) are one line each, and nothing changes a film more. Choose both for the mood, not the first that works.
- **Cast, do not recolour.** `"cast": {"as": "teacher", "seed": 3}`: another seed is another person. Try a few with `--frame`.
- **Cut, but never away from the action.** Every 2 to 4 seconds a new shot, a push-in or a new card. Do not jump to a close-up during a run or a gallop, and check that a close shot does not crop the board or the hand that points at it.
- **One idea on screen at a time**, at least a second for each 25 characters, and out before the next comes in.
- **Hold the end.** Leave 1 to 1.5 s after the last word or move: `"duration": "last.end+30"`.
- **Sound carries half.** `"audio": {"auto": true}` and a `music` mood cost one line.

## When not to use `bm`

Say so and take the better tool:

- photoreal pictures or filmed people: a video model or real footage;
- a true 3D scene with cameras, materials and shadows: Three.js or Blender (`bm` turns simple solids and flat art in space, no more);
- anything that a viewer clicks, scrolls or resizes: SVG, CSS or canvas in the page;
- cutting, colouring or subtitling recorded footage: ffmpeg or an editor. Do make its overlays with `bm`, as transparent WebM;
- one single film that stands or falls with the acting of drawn people: a drama, a chase, a joke told by a face. In a blind test the same agent's own canvas code was liked better there. In the same test `bm` won the one request with animals, was level on type and data, and took a fifth less writing, but cost no less. It also lost all 8 votes on a character in two films, both made in one run: the woman looked young and stiff, so look hard at who your figure is. Use `bm` for animals, type and data, for explanations when time counts (code won those narrowly, 5 votes to 3), for changes to come, and when the same figure must return exactly in later films;
- a single static diagram, or one shape that slides once: a few lines of SVG are quicker.

A painted or photographed figure can act too, when `bm --help` lists `rig`: see `references/characters.md`, A figure from a picture.

## Traps

- y points **down**; positive angles turn clockwise; times are ticks (`fps` a second).
- An actor's origin is the ground between its feet: `y` is the floor line.
- List actions by time. One without `start` follows the one before it. An action is a pair of names, `sit.start` and `sit.end`; only a line or a beat stands alone (`hello`).
- Text sits on its baseline at the bone, and fonts must be TrueType (`.ttf`).
- `mood` and `hands` are for people. `gaze` and `face` also work on dogs, cats, foxes and wolves, not on horses, birds and spiders.
- `text_covered` on `@captions/edge`, or on a shadow or outline copy that you put behind a text, is a false alarm: it lies behind its own letters. Look at the frame once and go on.
- Keep the lowest 15% of the frame free when there are captions. In a close shot, frame the person from the chest up or move them aside, or the words lie on their legs.
- Poses are `"@hero"` in a key, and `{"type": "pose", "name": "hero"}` as an action.
