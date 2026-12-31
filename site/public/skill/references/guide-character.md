# Make a character film

Read it when somebody should do something: walk in, find a thing, be glad. The way from one sentence to a small story with a person or an animal.

Contents: [The scene](#the-scene) · [How it is built](#how-it-is-built) · [Change it](#change-it) · [What goes wrong](#what-goes-wrong)

Say the film in one sentence first: *A sad boy walks home at dusk, finds a ball, and is glad.* The moment that it is for is the find. It gets the closest shot.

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

## How it is built

- **Who:** `cast` draws a person from a kind and a `seed`. State the `age`, `hair`, `wear` and `build` that the request names; the rest is drawn by lot. The same `seed` is the same person in the next film. All words: [studio.md](studio.md#how-to-write-them).
- **What happens:** `move` walks to an `x`. Without a `duration` it takes the natural pace, so the feet do not slide. `cheer` is a gesture. All of them: [actions.md](actions.md) and [characters.md](characters.md#acting-with-the-face-hands-and-body).
- **When:** the `id` of an action gives names to its moments: `stop.end` is the tick when he stands, `found.settle` when his arms are up. An action needs the ending (`found.start`), a line or a beat stands alone. Change the walk, and everything after it moves along.
- **Feeling:** `mood` changes posture and pace from its key on, `face` the features, `gaze` where he looks. The eyes go first: he looks at the ball 20 ticks before he cheers.
- **Camera:** `wide` says where we are, `medium` shows the feeling, `wide` again lets it end. More in [camera.md](camera.md).

## Change it

- Another figure: `"cast": "grandpa"`, `{"as": "woman", "seed": 5, "hair": "bun"}`, or an animal such as `"corgi"`. Animals have actions of their own: [animals.md](animals.md).
- Two people who talk: start from the recipe [dialogue](recipes.md#dialogue).
- He should pick the ball up: `{"type": "reach", "take": true, "at": {"actor": "ball"}}`, see [reach](actions.md#actions).
- Another place and time: `"place": {"name": "forest", "time": "night"}`.

## What goes wrong

| You see | Do |
|---|---|
| the feet slide | no `x` keys during a `move`; let the action walk |
| he hangs in the air | no `y` in the keys inside a `place` |
| the big moment is over before one sees it | half a second of stillness before it, a closer shot, a second after it |
| the person is not the one asked for | more words in `cast`, then three seeds side by side |
