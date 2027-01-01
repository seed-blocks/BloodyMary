# Make a character video

Read this when a person or an animal should do something: walk in, find a ball, cheer.

Contents: [The scene](#the-scene) · [How it works](#how-it-works) · [Change it](#change-it) · [Troubleshooting](#troubleshooting)

Start by summing up the video in one sentence: *A sad boy walks home at dusk, finds a ball and cheers up.* Then name the key moment, here the find. It gets the closest shot.

## The scene

<!-- clip: A boy walks along a street at dusk with his head down, sees a ball, and throws up his arms. -->
```json
{
  "canvas": {"width": 1920, "height": 1080, "fps": 24},
  "duration": "found.settle+44",
  "place": {"name": "street", "time": "sunset"},
  "look": "soft3d",
  "actors": [
    {"id": "mo", "cast": {"as": "boy", "seed": 3, "hair": "curly", "wear": "hoodie"}, "size": 520,
     "keys": [
       {"t": 0, "x": 380, "mood": {"type": "sad", "amount": 0.6}},
       {"t": "stop.end", "gaze": {"actor": "ball"}},
       {"t": "found.start", "mood": {"type": "happy", "amount": 0.8}, "face": {"joy": 0.8}}],
     "actions": [
       {"type": "move", "id": "stop", "to": 1000},
       {"type": "cheer", "id": "found", "start": "stop.end+20"}]},
    {"id": "ball", "prop": {"as": "ball", "color": "#c8281c"}, "size": 110, "keys": [{"t": 0, "x": 1400}]}
  ],
  "shots": [
    {"type": "wide"},
    {"type": "medium", "on": "mo", "start": "stop.end+4"},
    {"type": "wide", "start": "found.settle+14"}],
  "audio": {"auto": true, "music": {"mood": "tender", "volume": 0.4}}
}
```

## How it works

- **Who:** `cast` draws a person from a kind and a `seed`. Set the `age`, `hair`, `wear` and `build` that the request mentions; the seed picks the rest. The same `cast` with the same `seed` gives you the same person in the next video. For all options, see [studio.md](studio.md#reference).
- **What:** `move` walks to an `x` position. Without a `duration`, it uses a natural pace, so the feet do not slide. `cheer` is a gesture. For all actions, see [actions.md](actions.md) and [characters.md](characters.md#acting-with-the-face-hands-and-body).
- **When:** the `id` of an action names its moments. `stop.end` is the tick when the boy stands still, `found.settle` the tick when his arms are up. Actions always need the suffix (`found.start`); lines and beats do not. If you change the walk, everything after it shifts with it.
- **Emotion:** `mood` changes posture and pace from its key on, `face` the facial expression, and `gaze` where he looks. The eyes come first: he looks at the ball 20 ticks before he cheers.
- **Camera:** `wide` shows the setting, `medium` the emotion, and `wide` again ends the video. For more, see [camera.md](camera.md).

## Change it

- **Another character:** `"cast": "grandpa"`, `{"as": "woman", "seed": 5, "hair": "bun"}`, or an animal such as `"corgi"`. Animals have their own actions: see [animals.md](animals.md).
- **A conversation:** start from the recipe [dialogue](recipes.md#dialogue).
- **Pick up the ball:** `{"type": "reach", "take": true, "at": {"actor": "ball"}}`. See [reach](actions.md#actions).
- **Another place and time:** `"place": {"name": "forest", "time": "night"}`.

## Troubleshooting

| Problem | Fix |
|---|---|
| the feet slide | remove `x` keys during a `move` and let the action do the walking |
| the figure floats | remove `y` from the keys; in a `place`, figures stand on the ground by themselves |
| the key moment is over too quickly | hold still for half a second before it, use a closer shot, and leave a second after it |
| the person does not match the request | set more options in `cast`, then compare three seeds |
