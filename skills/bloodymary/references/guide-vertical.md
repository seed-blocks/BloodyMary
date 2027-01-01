# Make a vertical clip

Read this when the video is for phones: Shorts, Reels, TikTok or stories.

Contents: [The scene](#the-scene) · [Rules for the format](#rules-for-the-format) · [Change it](#change-it) · [Troubleshooting](#troubleshooting)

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

## Rules for the format

- **Canvas:** 1080x1920 at 30 `fps`. Do not stretch a wide video with `--size`: write a second scene with its own framing.
- **Safe area:** keep the top 12% (230 px) and the bottom 20% (380 px) free. The apps place their buttons there.
- **First frame:** it is the thumbnail, so someone should already be in it, looking at the viewer. If someone has to run in, give the actor `"ahead": 20` so that it is visible at tick 0, or pick another cover with `--frame`.
- **Text:** 110 to 190 px, at most three short lines. Nothing smaller than 44 px.
- **Length:** one idea in 5 to 15 seconds, with something new every 2 to 4 seconds.
- **Without sound:** add `"captions": true`, or tell the joke with `words`.

## Change it

- **Someone who talks to the viewer:** see the recipe [vertical](recipes.md#vertical).
- **Someone who runs in:** the distance is short, about a second at a run from `x` -100 to 540. The actions of the recipe [dog](recipes.md#dog) work with these numbers. In a `place`, the ground is at 0.84 of the height, just above the app buttons; `"place": {"name": "meadow", "ground": 1500}` raises it.
- **A seamless loop:** make the last key equal to the first. See [basics.md](basics.md#make-a-seamless-loop) and the recipe [loop](recipes.md#loop).
- **A wide version:** copy the scene and change `canvas`. Keep `cast`, `lines` and `actions`, and place `words` and shots again.

## Troubleshooting

| Problem | Fix |
|---|---|
| `text_cut`: text is cut off at the side | use a smaller `size`, or a line break (`\n`) |
| captions cover the feet | captions cannot be moved: turn them off and use `words` with `start` and `end` |
| the figure is too small | make a standing person 0.45 to 0.65 of the height, and an animal 0.3 to 0.4, because animals are wider. Leave `size` out for a speaker |
