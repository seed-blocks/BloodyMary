# Animals

Read this for dogs, cats, foxes, wolves, horses and birds: how to make them walk, sit, bark and look around, and how to add an animal of your own.

Contents: [Where to start](#where-to-start) · [Animal actions](#animal-actions)

## Where to start

- **One line:** `{"id": "rex", "cast": {"as": "puppy", "seed": 3}, "size": 460}`. `puppy` for cute, `dog` for a grown one, a breed by name. `size` is the height; an animal beside a person has 0.3 to 0.5 of the person's.
- **Arriving:** two or three moves in a row, fast to slow, then the posture: `gallop`, `trot` for the last 2 body lengths, `sit`. A gallop straight into `sit` brakes too hard.
- **Which pace:** `walk` for calm, `trot` for busy, `gallop` for joy or danger, `stalk` for a hunter, `bound` for a small or snowy one.
- **Looking at us:** dogs, cats, foxes and wolves take `"gaze": {"camera": true}` and `face`. Horses, birds and spiders have no face for that: `look` at a point, or a closer shot.
- **Barks and howls are silent.** Bring a sound file as a `track` at `bark.start`, or tell your user that it is missing.
- **What wins:** big readable faces, small thefts and tricks that a child can follow, and a last picture that is held. Animals are where `bm` shoots won 7 of 8 votes.
- Colours of dogs, cats, foxes, wolves and horses: `coat dark light muzzle ear inner paw`. A name that the animal does not have changes nothing and gives no note: look at a still.
- Do not cut to a close shot during a gallop: half of the horse was out of the picture, and the judges called it a serious fault.

## Animal actions

<!-- stills {"of": ["beagle", "husky", "corgi", "tabby", "siamese", "fox", "wolf", "palomino", "pinto", "bird", "spider"], "frame": 12, "alt": "Some of the animals of cast."} {"canvas": {"width": 640, "height": 480, "background": {"type": "solid", "color": "#dfe9d8"}}, "duration": 13, "layers": [{"id": "m"}], "actors": [{"id": "a", "cast": "@", "layer": "m", "size": 330, "keys": [{"t": 0, "x": 320, "y": 440}]}]} -->

Animals take the same `actions` by roles of their own. Every animal of `cast` has them. The rig faces right at rest and stands on its origin, and `l` is the near side.

<!-- shown: the roles of an animal of yours; those of `cast` have them -->
```json
{
  "roles": {"hip": "croup", "chest": "withers", "head": "head", "jaw": "jaw", "tail": ["tail_1", "tail_2"], "ears": ["ear_l", "ear_r"],
            "foot_fl": "foot_fl", "foot_fr": "foot_fr", "foot_bl": "foot_bl", "foot_br": "foot_br"}
}
```

- **Four legs:** the trunk runs from `hip`, the croup, to `chest`, the withers. Every bone between them bends, and so does every bone between the withers and the `head`. A back with two bones or more between croup and withers is supple.
- **Legs** are IK chains of 2 or 3 bones with the paw or hoof as `foot`. The rest pose says which way each joint bends, so draw the stifle forward, the hock and the elbow back. `jaw`, `tail`, `ears` and `sole` are optional.
- **A bird** has `hip`, `head`, `foot_f`, `foot_b` and `"wings": ["wing_l", "wing_r"]`, the first bone of each.
- **A crawler** has `hip` and `legs`, 4 to 16 IK chains from front to back, each near leg before its far one.

`{"type": "move", "to": 900, "style": "trot"}` takes `speed`, `duration`, `lean`, `energy`, `face` and `path` as above. On a `path` the body pitches with the ground. Moves that follow each other the same way run into each other, so walk, trot, canter and gallop in a row speed up.

A stated `start` always holds: whatever still runs then, even a flight or a leap, ends there and goes on from where the animal is. A key for `x` or `y` at the tick a move starts is where it starts.

| `style` | Feet | Leg lengths a second |
|---|---|---|
| `walk` | four beats: a hind foot, then the fore one of its side | 1.75 |
| `trot` | diagonal pairs with a flight after each | 4.1 |
| `canter` | three beats and a flight | 5 |
| `gallop` | hind pair, then fore pair. A supple back flies twice a cycle, stretched and gathered; a stiff one only gathered | 9 or 8.4 |
| `stalk` | a slow, low walk with a level head | 0.6 |
| `bound` | both hind feet, then both fore feet | 5.2 |

`"lead": "far"` puts the far forefoot last in a canter, gallop or bound; the default is `near`. A bird walks or takes `hop`. A crawler steps in waves, faster with `run`.

| Action | Does |
|---|---|
| `idle` | breathes, flicks an ear, swings the tail, rests a hind foot |
| `sit`, `lie`, `get_up` | keep their posture until something else is asked for. A `move` or a `jump` gets up by itself |
| `jump` | to `to_x`, `to_y`, by `height` pixels; `pounce` leaps higher and lands on its forefeet |
| `look` | at `{"actor"}` or `{"x", "y"}` |
| `bark` | `times` 2; `howl`, `sniff`, `shake`, `scratch`, `stretch` and `eat` have no fields of their own |
| `fly` | a bird goes to `to` and ends `height` above the ground; 0 lands. `"glide": true` holds the wings out |
| `peck` | a bird, `times` 3 |

`look`, `bark`, `howl` and `sniff` with a `start` inside a `move` go on top of it. All take `duration` and `intensity` 0 to 2. An animal that waits still breathes.
