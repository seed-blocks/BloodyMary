---
name: bloodymary
description: Make animated video, motion graphics and animated characters from one JSON scene with the `bm` command (BloodyMary, bloodymary.dev, an engine written in Blood), which checks, criticises, voices and renders its own work without a window. Use it whenever someone wants a finished clip rather than an interface - a promo or launch video, an explainer with a character that talks and gestures, animals that walk or run, kinetic type, an animated chart or counter, a logo that morphs, a fight or action scene, liquids, a sound mix with captions and voice-over, or a transparent overlay (WebM, GIF, APNG, PNG frames) for another video editor - and whenever a `bm` scene file or a character from an earlier video turns up, even if they never name the tool. Not for photoreal footage, real 3D scenes, editing recorded video, or animation inside a web page.
compatibility: The `bm` binary on the PATH. ffmpeg for MP4, WebM and sounds that are not WAV. Vois Studio for spoken lines (optional).
license: Modified MIT (commercial applications built on bm need a licence from Seed Blocks Pty Ltd)
metadata:
  tags: "blood, blood-lang, animation, motion-graphics, video, ai-agents, agent-skills, mcp, lip-sync, kinetic-typography"
  homepage: "https://bloodymary.dev"
---

# BloodyMary (`bm`)

Make the video with `bm`. See a first version of it now, with the starter from the table that is nearest to the request:

```sh
bm new creature -o scene.json && bm render scene.json -o sheet.png --sheet 4x3    # under a second
```

Open `sheet.png`: 12 moments of a video that already has a set, a figure, camera moves and sound. `scene.json` is a page of JSON. Now turn it into the video that was asked for, one part at a time, and look again after each:

```sh
bm features WORD                               # any feature or field: syntax, default, range, unit. Never guess
bm check scene.json                            # every mistake with its place
bm critique scene.json --full --strips look    # what a viewer would notice; open the pictures in look/
bm render scene.json -o video.mp4               # the video with its sound
```

| The request | `bm new` | Read next |
|---|---|---|
| a person who explains, presents, talks to the viewer | `presenter`, 9:16 `vertical` | `characters.md` |
| people who talk with each other, a small story | `dialogue`, `story` | `characters.md`, `camera.md` |
| a dog, cat, fox, wolf, horse, bird | `dog`, `cat`, `horse` ... | `animals.md` |
| any other creature or a thing with a face: snail, otter, teapot, cloud | `creature`: draw it from a few shapes on bones; one built like a dog or a cat: `fox` with a `palette` | `rigs.md` |
| a fight, a chase, stunts | `fight` | `actions.md` |
| words that move, a title, a promo, a logo | `promo`, `product`, `logo` | `graphics.md` |
| numbers that tell something | `chart`, `chart_bars` | `graphics.md` |
| a transparent overlay, a lower third, a loop, a sticker | `lower_third`, `loop` | `setup.md` |
| water, smoke, sparks, glow | `liquid` | `effects.md` |
| a painted or photographed figure that should move | `bm rig` | `rigs.md`, `sprites.md` |
| painted art, and no picture yet | generate it with a brief from `prompts.md` | `prompts.md`, `sprites.md` |

You say *what happens* ("walk to 700, then wave"); the engine does the anatomy, the planted feet, the lip sync, the footsteps and the mix. Your part is direction: timing, framing, words, colour, and who the figure is.

The files are in `references/`. Each begins with **Decide**: what to take first, with values that work. For every video: `studio.md` (look, cast, place, words), `basics.md` (time, keys), `camera.md` (shots); for voice and music `sound.md`; for a finding of the critic `notes.md`; everything that there is, one line each, `features.md`. `bm` is not there? `setup.md`.

## The loop

1. **Say the video in one sentence**, and the moment that it is for. That moment gets the closest shot, half a second of quiet before it, and a second after it.
2. **Reuse.** `bm lib list`; the `cast` line or the library item of an earlier video.
3. **Write small.** `look`, `place`, `cast`, actions, `shots`, `words`. Tie times to names (`hello.end`, `cut.contact-6`), not to numbers: when the voice changes, everything follows.
4. **`bm check`** until it is silent.
5. **`bm voice`** before polish: real lengths replace guesses. Without Vois, see `sound.md`.
6. **`bm critique --full --strips look`**: repair every fault.
7. **Look**: `bm render scene.json -o sheet.png --sheet 6x4`, the strips, one full-size still for each text and each contact. The critic measures defects, not taste.
8. **Render**, and give your user the file with one line on what is not perfect.

All of it takes seconds, so go round again rather than guess. Two or three rounds are normal. More than about ten things on screen: write a short `build.py` with `scripts/bmkit.py` beside it, and leave both with the video.

## What loses a video

From blind tests, in the order in which it cost votes:

1. **Figures that move like puppets**, or limbs and hair that break: use actions, not bone keys; read the strips of every fast move.
2. **The moment that the video is for is skipped, hidden or falls flat**: no smoke, flash, cut or word over it.
3. **Words or numbers cut off or covered**: type on a `screen` layer, no push-in on a list, old words out before new ones come.
4. **The figure is not the person asked for**: age, build, hair and clothes in `cast`; look at a still and try three seeds.
5. **Everything flat from the side**: a wide, a medium and a close shot at least.

What made videos win: big readable faces, a small story that a child can follow, one idea at a time, a last picture that is held for 1 to 1.5 s, and a place with a look instead of a blank sheet.

## Traps

- y points **down**; angles turn clockwise; times are ticks (`fps` of them a second).
- An actor stands on its `y`, at the ground between its feet. In a `place` leave `y` out.
- An ease stands on the key where the move begins, and a key wins over an action. A key of a bone's `x`, `y` replaces the value of the rig, it does not add to it.
- Actions stand in the order of time. One without `start` follows the one before it. An action has two names, `sit.start` and `sit.end`; a line or a beat stands alone (`hello`).
- A pose is `"@hero"` in a key and `{"type": "pose", "name": "hero"}` as an action.
- `mood` and `hands` are for people; `gaze` and `face` also for dogs, cats, foxes and wolves.
- Barks and howls make no sound; captions cannot be moved; `--frame` takes a number, and `python3 scripts/moment.py scene.json cut.contact` tells it.
- Fonts are TrueType, or `lib:round`, `lib:serif`, `lib:sans`, `lib:poster`.

## Licence

Modified MIT. Making videos with `bm` is free, for commercial purposes too: videos that earn money, videos for clients, adverts. An application that contains or runs `bm` (app, website, online service, game, plugin) and is offered for commercial purposes needs a commercial licence from Seed Blocks Pty Ltd, https://bloodymary.dev/docs/licence/. If that is what you are asked to build, say so before you start.

## Other tools

For photoreal pictures, for cutting recorded footage, for pages that a viewer clicks, and for true 3D worlds that the camera flies through, take another tool; `bm` can still make the titles and overlays (transparent WebM). Everything else that is drawn and moves is made here. What was measured, also where `bm` lost, stands in [evidence.md](https://bloodymary.dev/evidence.md).
