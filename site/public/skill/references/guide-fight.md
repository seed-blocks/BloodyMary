# Make a fight

Read it when two figures fight, chase or show stunts. The engine places them, times the answers and films it.

Contents: [The scene](#the-scene) · [How it is built](#how-it-is-built) · [Change it](#change-it) · [What goes wrong](#what-goes-wrong)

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

## How it is built

- **`fight` is a list of `blows`:** who strikes, with what (`punch`, `kick`, `slash`, `thrust`, `slam`), and what `then` happens (`hit`, `block`, `dodge`, `stagger`, `shatter`, `down`). The two walk up to each other so that every blow lands.
- **`after`** waits before a blow. A wait, two quick blows, a wait and the last one read better than an even exchange.
- **`eyes`** before the first blow tells whom it is about. Leave the camera of the blows to the engine.
- **The end:** `down` once, with `strength` 1.5, then 1.5 to 2 seconds of quiet.

## Change it

- Weapons: `"holds": "sword"` and the blow `slash`, as in the recipe [fight](recipes.md#fight).
- A chase: `move` with the style `run` or `sprint`, `jump` with `to_y`, `hang` and `climb` ([actions.md](actions.md#actions)), and a `follow` shot.
- A sound or an effect at a blow: the blows are actions named `blow_1`, `blow_2` and so on, so `"start": "blow_3.contact"`.
- By hand, blow by blow: [actions.md](actions.md#a-blow-by-hand).

## What goes wrong

| You see | Do |
|---|---|
| a fist ends in the air | sizes too different, or keys for `x` during the fight: take the keys out |
| nobody sees the last blow | take effects away from the point of contact |
| everything from the side | one `eyes`, one closer shot before the finish |
| `low coverage` in the report | normal in fights: look at the strips there |
