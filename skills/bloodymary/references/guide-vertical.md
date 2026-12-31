# Make a vertical clip

Read it when the film is for a phone: Shorts, Reels, TikTok, a story. 1080 by 1920, short, readable without sound.

Contents: [The scene](#the-scene) · [Rules of the format](#rules-of-the-format) · [Change it](#change-it) · [What goes wrong](#what-goes-wrong)

## The scene

<!-- clip: A ginger cat sits on a cloud at sunset. The words It is Monday. appear above it, then a loud No. -->
```json
{
  "canvas": {"width": 1080, "height": 1920, "fps": 30},
  "duration": 150,
  "place": {"name": "sky", "time": "sunset"},
  "look": "soft3d",
  "actors": [
    {"id": "cat", "cast": "ginger", "size": 560, "keys": [{"t": 0, "x": 540, "y": 1380, "gaze": {"camera": true}}],
     "actions": [{"type": "sit", "start": 0}]}],
  "words": [
    {"text": "It is Monday.", "start": 6, "end": 64, "style": "title", "y": 480, "size": 130},
    {"text": "No.", "start": 70, "style": "shout", "y": 520}],
  "audio": {"auto": true, "music": {"mood": "playful", "volume": 0.4}, "sounds": [{"start": 70, "type": "boom", "volume": 0.6}]}
}
```

## Rules of the format

- **Canvas** 1080x1920 at 30 `fps`. Never stretch a wide film with `--size`: write a second scene with its own framing.
- **Keep free** the top 12% (230 px) and the bottom 20% (380 px): the apps lay their buttons there.
- **The first frame is the thumbnail.** Somebody is already there, looking at us. When somebody has to run in, give the actor `"ahead": 20`, so that it is in the picture at tick 0, or choose another cover with `--frame`.
- **Type** 110 to 190 px, at most three short lines, nothing below 44 px.
- **One idea,** 5 to 15 seconds, something new every 2 to 4 seconds.
- **Without sound:** `"captions": true`, or `words` that carry the joke.

## Change it

- Somebody who runs in: the way is short here. From `x` -100 to 540 is about a second at a run; the actions of the recipe [dog](recipes.md#dog) work with these numbers. In a `place` the ground lies at 0.84 of the height, just above the buttons of the apps; `"place": {"name": "meadow", "ground": 1500}` lifts it.
- Somebody who talks to us: the recipe [vertical](recipes.md#vertical).
- A loop that has no seam: the last key equals the first ([basics.md](basics.md#decide), recipe [loop](recipes.md#loop)).
- The same film in wide: copy the scene, change `canvas`, and let `cast`, `lines` and `actions` stay. Then place `words` and shots anew.

## What goes wrong

| You see | Do |
|---|---|
| the words are cut off at the side | `text_cut`: a smaller `size`, or `\n` in the text |
| the captions lie on the feet | they cannot be moved: leave them out and write `words` with `start` and `end` |
| the figure is small | a person who stands is 0.45 to 0.65 of the height; an animal is as wide as it is tall or wider, so 0.3 to 0.4; leave `size` out for a speaker |
