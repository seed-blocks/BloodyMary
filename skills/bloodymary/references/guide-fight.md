# Make a fight

Read this when two characters fight or chase each other. `bm` positions the fighters, times their reactions and moves the camera.

Contents: [The scene](#the-scene) · [How it works](#how-it-works) · [Change it](#change-it) · [Troubleshooting](#troubleshooting)

## The scene

<!-- clip: In a night forest a small fighter blocks a large man's punch, hits back, and kicks him to the ground. -->
```json
{
  "canvas": {"width": 1280, "height": 720, "fps": 24},
  "duration": 230,
  "place": {"name": "forest", "time": "night"},
  "look": "ink",
  "actors": [
    {"id": "ida", "cast": {"as": "fighter", "seed": 7}, "size": 335, "keys": [{"t": 0, "x": 330, "face": {"anger": 0.6}}]},
    {"id": "oz", "cast": {"as": "boss", "seed": 3}, "facing": "left", "size": 380, "keys": [{"t": 0, "x": 930, "face": {"anger": 0.8}}]}],
  "shots": [{"type": "wide"}, {"type": "eyes", "on": ["oz", "ida"], "start": 12, "duration": 16}],
  "fight": {"between": ["ida", "oz"], "start": 32, "blows": [
    {"by": "oz", "blow": "punch", "then": "block"},
    {"by": "ida", "blow": "punch", "then": "hit"},
    {"by": "ida", "blow": "kick", "then": "down", "after": 12, "strength": 1.5}]},
  "audio": {"auto": true, "music": {"mood": "tense", "tempo": 130, "volume": 0.5}}
}
```

## How it works

- **`fight` contains a list of `blows`:** who strikes (`by`), how (`punch`, `kick`, `slash`, `thrust`, `slam`), and what `then` happens (`hit`, `block`, `dodge`, `stagger`, `shatter`, `down`). The fighters walk up to each other so that every blow lands.
- **`after` adds a pause before a blow.** Pause, two quick blows, pause, final blow: this reads better than a steady exchange.
- **`eyes`** before the first blow introduces the fighters. Leave the camera during the blows to `bm`.
- **The ending:** use `down` once, with `strength` 1.5, followed by 1.5 to 2 seconds of calm.

## Change it

- **Weapons:** `"holds": "sword"` and the blow `slash`, as in the recipe [fight](recipes.md#fight).
- **A chase:** `move` with the style `run` or `sprint`, `jump` with `to_y`, `hang` and `climb` ([actions.md](actions.md#actions)), recorded with a `follow` shot.
- **A sound or effect on a blow:** blows are actions named `blow_1`, `blow_2` and so on, so you can write `"start": "blow_3.contact"`.
- **Full control over every blow:** see [actions.md](actions.md#choreograph-a-blow-by-hand).

## Troubleshooting

| Problem | Fix |
|---|---|
| a punch misses | the fighters differ too much in size, or `x` keys move them during the fight: remove the keys |
| the final blow is hard to see | move effects away from the point of contact |
| every shot is from the side | add an `eyes` shot and a closer shot before the finish |
| the report says `low coverage` | normal in fights: look at the strips |
