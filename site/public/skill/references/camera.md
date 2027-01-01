# Camera, shots and depth

Read this when you set up shots, cuts, camera moves, shakes or layers with depth.

Contents: [Where to start](#where-to-start) · [Named shots](#named-shots) · [Camera by hand](#camera-by-hand) · [Depth and layers](#depth-and-layers)

## Where to start

- **`shots` first** (on the scene): one line each, they frame by the figure, not by numbers. `camera.shots` for a cut or a push that they do not have. `camera.keys` only for one long unbroken move. `camera.follow` for someone who runs through a set.
- **When to cut:** at a new thought, a reaction, or a contact; every 2 to 4 seconds in a short clip (*our preference*). Start the shot 2 to 6 ticks before the word or move it is for. Never cut to a close-up in the middle of a run, and never shorter than 12 ticks except `eyes` and `impact`.
- **Which size:** `wide` first, to say where we are; `medium` for hands and talking; `close` for a feeling or a joke; `two` for a dialogue and its silence; back to `wide` or `two` for the end.
- **A still shot is allowed.** Without anything that moves for 2 s critique says `still`: a push of 1.00 to 1.05 over the whole shot is enough: `{"start": 0, "to": {"zoom": 1.05}}`.
- **Type and camera:** a camera that pushes in cuts off words, numbers and lists; that lost a whole data video. Put type on a layer with `"space": "screen"`, or keep `zoom` at 1.05 or less while it is read. `words` are on such a layer already.
- **Shake:** `impact` at a blow, `strength` 0.5 to 1; `handheld` 0.2 to 0.4 on a shot that should feel close; `shake` only for quakes and engines; `wobble` for a ship or a dizzy head; `pulse` on a beat of music. All of it at once hides the picture.

## Named shots

<!-- stills {"of": ["wide", "medium", "close"], "frame": 20, "alt": "One moment in three sizes."} {"canvas": {"width": 1280, "height": 720}, "duration": 24, "place": {"name": "street", "time": "sunset"}, "look": "soft3d", "actors": [{"id": "a", "cast": {"as": "grandpa", "seed": 5}, "view": "side", "size": 420, "keys": [{"t": 0, "x": 640}]}], "shots": [{"type": "@", "on": "a"}]} -->

| Shot | Shows | Starting values |
|---|---|---|
| `wide` | the whole canvas | first and last shot |
| `medium` | a person from the hips up, about 0.62 of the height; an animal whole | 1.5 to 4 s |
| `close` | head and shoulders, about 0.36 of the height | 1 to 3 s |
| `two` | both of `on` | `on` two ids |
| `follow` | stays with `on` while it moves | from `start` to the next shot |
| `push_in`, `pull_out` | slowly toward or away; `to` `medium` or `close` | `duration` 30 to 60 |
| `over_shoulder` | `on`, seen past `over` | a dialogue with tension |
| `whip` | tears away to the next place | 8 to 12 ticks, once in a video |
| `eyes` | a band with the eyes of one or two | 12 to 18 ticks, before a blow or a decision |
| `impact` | stop, ink frames, lines, shake and pieces of a blow | `start` at `ID.contact`, `strength` 0.5 to 1.5, `material` by what breaks; `"frame": false` without the ink |
| `speed_lines`, `rush`, `smear`, `debris` | one of these alone | 8 to 14 ticks |
| `flight` | goes along with a thrown thing | the length of the flight |
| `slow` | the action `of` this id, `by` times as slow | `by` 2 to 3, once |

## Camera by hand

`camera.shots` are hard cuts, each with an own move: `x, y` is the place in the middle, `zoom` 1 shows the whole canvas, `to` where it ends, `duration` how long that takes, `handheld` a sway. `track` keeps an actor's `bone` in the middle, moved by `x, y`, `lag` ticks behind; with a second actor in `with` it frames both and draws back when they need more than `room` of the width.

Together, tracked shots can cover 100,000 ticks and use 100 million pose steps, counting parents and contact targets. The camera measures the art once per rig, not at every tick.

`camera.keys` set `x, y` (the canvas point at the centre), `zoom` and `angle`. A key without `x` keeps the last one.

`camera.follow` goes along with one or more `targets`, each with a `weight`. Start with `{"targets": [{"actor": "ana"}], "duration": 150, "lag": 10, "look_ahead": 6}`:

- `lag` 6 to 14 ticks: less is stiff, more loses a runner. `look_ahead` 4 to 10 shows where the runner goes. `dead_zone` 0.1 to 0.3 lets someone shift without the camera; it is a share of the frame, not pixels.
- `follow_y` 0 to 0.3 for walkers, or every step rocks the picture. `offset_x` puts the figure off the middle, `offset_y` -80 to -150 leaves the ground in.
- `zoom_fit` 1 zooms so that all targets fit, with `padding` 0.15 to 0.25 around them and no closer than `max_zoom`.
- It blends in and out over 8 ticks (`fade_in`, `fade_out`). One that starts at tick 0, where no camera key states `x` or `y`, is on its target at once.

- A positive `offset_x` moves the figure to the right on the screen, a negative one to the left. "Behind her, looking ahead" is `offset_x` -200 to -300 for someone who walks to the right, with `lag` 12 and `look_ahead` 6: the look-ahead takes away from the lag.
- `camera.keys` with only `y`, `zoom` or `angle` go together with a `follow`, which then moves `x`. A key at tick 0 makes the follow blend in from the middle: write `"fade_in": 0` to be on the target at once.
- `bm pose` prints places on the screen, after the camera. For places in the scene, to key a crate to a hand, take the camera out for that call.

`camera.motion` adds shakes. What each does when you leave the numbers out:

| `type` | `move_x`, `move_y` px | `roll` deg | `zoom` | `frequency` per s | lasts |
|---|---|---|---|---|---|
| `shake` | 14, 10 | 0.8 | 0 | 9 | 30 |
| `handheld` | 4, 3 | 0.25 | 0 | 0.6 | 30 |
| `wobble` | 6, 3 | 1.6 | 0 | 1.2 | 30 |
| `impact` | 22, 16 | 1.2 | 0.05 | 7 | 14 |
| `pulse` | 0, 0 | 0 | 0.1 | | 30 |

`strength` multiplies all of it. `roughness` 0 is smooth and 1 nervous; `direction` is the way of an impact, `recovery` how fast it dies down.

## Depth and layers

- `parallax` is the share of the camera's travel that a layer answers: 1 for the actors, 0.6 for trees, 0.3 for hills, 0.05 for the sky, 1.2 to 1.5 for grass before the actors. A `place` has all of this already. On the screen a thing lies at `x - parallax * (camera x - half the width)` while `zoom` is 1.
- `depth` is the same for zoom: 0.5 grows half as fast.
- `"space": "screen"` leaves the camera out, shakes too: titles, logos, captions of your own.
- `shutter` 0.5 smears a layer by the camera's travel, as a video camera does. Use it for whips and fast follows; at rest it costs drawing time and shows nothing.


