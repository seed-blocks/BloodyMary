# Rigs, reuse and the library

Read this when you reuse a rig or the library, draw your own creature or object, rig a picture, or need hair and cloth that follow the movement.

Contents: [Where to start](#where-to-start) · [Reuse rigs and assets](#reuse-rigs-and-assets) · [Rigs](#rigs) · [What a slot can contain](#what-a-slot-can-contain) · [A rig from a picture](#a-rig-from-a-picture) · [Hair, cloth and ropes](#hair-cloth-and-ropes)

## Where to start

- **Do not write a person's rig.** `cast`, then `lib:humanoid` with `extends`, then `bm rig` from a picture; your own bones only for machines, props, mascots and graphics.
- **One bone, one slot, one `shape`** is the rig of every graphic. Write the art straight into the slot; the skin `default` is needed only when a slot can show more than one thing.
- **Never copy a big rig into a scene.** 100 KB of rig hide your 2 KB of video. `use` it.
- **A picture that should act:** ask the image model for a whole figure on a plain ground, arms and legs held away from the body, relaxed A pose, then cut the ground away. Then `bm rig`. A picture that only moves as a whole: `sprite`.
- **`ik` keys keep their `space`** until a later key names the other one. Write `space` in every key that has another one than before, or the limb flies far off.
- **Hair, scarf, tail, rope:** 3 to 6 bones and a `spring`, not keys. `stiffness` 0.3 for hair, 0.15 to 0.2 for a scarf, 0 for a rope. Stiff as a rod means too high, or `bend` too high.
- **To see the front and back of a card:** two slots with `facing`, on bones moved out by `z`.
- **`sort`:** leave it at `slots`. `depth` only for figures whose limbs pass each other in space.
- `yaw` and `pitch` need a `perspective` to look like depth: `strength` 0.4 to 0.7.
- `static` marks a bone that no key may move; `"inherit_angle": false` keeps a bone upright whatever its parent does, like a hanging sign.

## Reuse rigs and assets

Do not copy a rig into each scene. Name it:

<!-- clip: A woman and a child of the same rig walk side by side, in other colours and sizes. -->
```json
{
  "use": ["lib:humanoid"],
  "canvas": {"width": 640, "height": 360}, "duration": 72,
  "layers": [{"id": "main"}],
  "rigs": [
    {"id": "ana", "extends": "humanoid", "palette": {"top": "#2a9d8f", "hair": "#1c1418"}},
    {"id": "kid", "extends": "humanoid", "scale": 0.6, "bones": {"head": {"scale": 1.45}}}
  ],
  "actors": [
    {"id": "ana", "rig": "ana", "layer": "main", "play": [{"clip": "walk"}], "keys": [{"t": 0, "x": 120, "y": 330}]},
    {"id": "kid", "rig": "kid", "layer": "main", "play": [{"clip": "walk"}], "keys": [{"t": 0, "x": 60, "y": 335}]}
  ]
}
```

`examples/cast.json` is a scene like this one. It is 1 KB, and 88 KB when written out in full.

### `use`

Each entry is `"lib:ID"` (the newest version), `"lib:ID@2"` (always that one), `"./pack.json"`, or an object:

<!-- shown: names a file of yours -->
```json
{"from": "./pack.json", "rigs": ["cat"], "as": "my_", "override": true}
```

- A **pack** is a JSON file with any of `rigs, assets, folders, layers, paths, beats, motions`, and an `about` line. It can `use` other packs. A scene works as a pack too: the rest of it is left out.
- `rigs`, `assets` and the other lists take only what they name, with what that stands on. `as` goes before every name of the pack.
- Two items with one name are a `duplicate_id`, and the note names both files. With `override`, what is named already wins over this pack.
- Paths count from the file that names them. A scene can name its own assets anywhere, and packs below its folder. A pack can name only what is below its own folder, and an item of the library only what is in the library. Links are followed first, so a link cannot lead out. A file given to `bm lib add` is held to its folder like a pack, also when it is a scene.
- Layers of a pack lie behind those of the scene.
- A note about something in a pack has a `file`, and its `path` points into that file.

### Variants

`"extends": "ID"` starts from another rig, of this file or of a pack. What the variant says replaces the same thing in the base:

- `palette`, `poses` and `roles`: name by name.
- `bones`, `slots`, `skins`, `expressions`, `ik`, `springs`, `clips`, `locks` and `connectors`: a **list** adds members, or replaces those of the same id (in a skin, part by part). An **object** changes fields: `"bones": {"head": {"length": 70}}`.

Any rig can have a `scale`, and so can a bone: it then resizes with its art and all that hangs on it. A clip and a pose resize with the rig. When a variant changes a `length`, the art stretches to it (`drawn` keeps the length that it was made for). Longer legs need a higher `hip`.

### Motions

A **motion** is a clip for every rig that has `roles`. It names bones and ik chains by role, and counts from how the rig rests, with lengths in legs:

<!-- try {"canvas":{"width":640,"height":360},"duration":24,"use":["lib:humanoid"],"layers":[{"id":"main"}],"actors":[{"id":"a","rig":"humanoid","layer":"main","play":[{"clip":"dip"}],"keys":[{"t":0,"x":300,"y":330}]}],@} -->
```json
{"motions": [{"id": "dip", "duration": 12, "keys": [
  {"t": 0, "bones": {"hip": {"y": 0}}},
  {"t": 6, "bones": {"hip": {"y": 0.2}, "spine": {"angle": 12}}, "ik": {"hand_f": {"x": 0.3, "y": -0.4}}}
]}]}
```

Actors play it as `{"clip": "dip"}`. The roles are `hip, spine, chest, neck, head, weapon`, and for ik `hand_f, hand_b, foot_f, foot_b`. Chains that a key leaves out stay as they are, so pin the feet with `{"x": 0, "y": 0}`. A rig's own clip of the same name wins.

### The library

```sh
bm lib list rig                  # one line for each: size, bones, clips, expressions
bm lib search "walk robot"
bm lib show humanoid             # bones, slots, colours and clips, without the art
bm lib add hero.json             # keeps each rig, motion, path and asset as its own item
bm lib add city.json --name city/street --about "A street at night"   # the file as one item
bm lib rm hero@1 && bm lib gc    # by the name that `add` printed: that of the rig, not of the file
bm lib fonts                     # the licence of the fonts that are part of bm
```

`lib:ID` is looked for in `--lib DIR`, `$BM_LIB`, `.bm/lib` beside the scene, `~/.bm/lib`, and then among the built-in `humanoid` and `stick`. `add` writes to the first of these that is set, or to `.bm/lib` beside the file; `--global` writes to `~/.bm/lib`. `rm` and `gc` do the same from the current folder. `gc` removes nothing when it meets something among the items that it cannot read. Adding a changed item makes the next version, and a number is never used again, also after `rm`, so write `@2` where a scene must never change.

`bm bundle scene.json -o whole.json` writes one file with everything in it, to keep or send. Each picture, sound and font is in it once: an asset with the content of another has `"path": "asset:ID"`, which you can write too. The recordings of its `lines` go into `takes`, so it sounds the same and keeps its timing in any folder, and `bm voice` does not make them again.

## Rigs

A **rig** is a reusable character. An **actor** is one use of it in the scene.

- **Bones** are a flat list with parent names. A bone starts at its parent's tip, moved by `x, y, z` in the parent's own direction, and its `angle` counts from the parent's direction. A bone with no parent starts at the actor's origin.
- **Slots** hang on bones and set the drawing order: first is at the back. `z` moves a slot up or down at any time.
- **Turnaround** gives one skeleton several drawings. A number in `turn` keys the body direction. `move` supplies a side direction when there is no key, `gaze` leads with the head and the feet step around. See [one character from five drawings](sprites.md#a-turnaround-from-five-drawings) and `examples/turn.json`.
- **Skins** say what each slot can show, by name. The skin `default` should hold **every name that can be selected**. A name may be missing there only if every list of skins that an actor of the rig wears has it, at the start, in its keys and in the clips it plays. To show nothing by default, give the name a `shape` with empty `parts`.
- **Expressions** swap several attachments at once and can add bone offsets, for example a dropped jaw.
- **Handover:** `"attach": {"actor": "boy", "point": "hand_l", "transfer": {"from": "gift", "t": 18}}` starts at the other actor's world position and angle at tick 18 and settles into the hand over 0.2 seconds. Its world size stays the same unless you key `scale`. Switch visibility at that tick. Use a simple prop without contacts or springs, no `ahead` or `freeze` on the prop or holders, and no chains or cycles. The copy cannot hold other actors or be a contact target. One transfer per tick, 256 per scene, actors times transfers at most 1,000,000.
- **`limit`** keeps a bone's angle in a range. **`stretch`** lets a bone change length, as multiples of its own. Without it a bone's length is fixed, even if a key asks for another.
- **`ik`** bends a chain toward a target. `tip` is its last bone, `length` its bone count, `bend` its side (-1, 0 or 1), and `foot` a child bone that takes the target's rotation. Limits and lengths win over reaching the target; `bm pose` reports what is left as `error`.
- **`locks`** hold a bone's direction whatever its parents do. **`connectors`** stretch a bone between two other tips, in list order.
- **`poses`** are named sets of bone values. **`clips`** are reusable animations.
- **`face`** and **`hands`** say which slots are the eyes, brows, mouth and hands, so that keys can move them by feeling and by name.
- **`roles`** say which bones and IK chains are the hips, trunk, head, hands and feet, so that `actions` can move the rig.
- **`scale`**, on a rig or a bone, resizes it with its art and all that hangs on it.
- **`palette`** names colours. Parts write `"$skin"`, and each actor can change it.

## What a slot can contain

Local x runs along the bone from its start; y is to its right-hand side as you look along it.

| `type` | Use |
|---|---|
| `capsule` | a line as wide as `width`, along the bone and its bend |
| `disc` | a circle with the bone as its diameter: `fill`, `ring` or `white` |
| `shape` | SVG paths with fills, gradients and strokes |
| `sprite` | an image or a `region` of one, with a pivot |
| `span` | an image with two of its pixels pinned to the bone's ends |
| `mesh` | an image or paint on triangles, weighted over up to 4 bones a vertex, drawn in the rig's rest pose. `"skin": "volume"` keeps a bent elbow or knee as wide as it is at rest; without it, a joint past 90 degrees gets thin |
| `piece` | the triangles of a mesh that some bones hold, in a slot of their own: see [below](#pieces-of-a-mesh) |
| `polygon` | a filled outline through bone tips (`"root"` is the actor's origin) |
| `text` | text from a TrueType font asset, which can also move, count or type itself |
| `brush` | freehand strokes with pressure: points are `[x, y, pressure, tilt]`, the last two optional. `angle_mode` turns the tip: `fixed`, `direction` of the stroke or `tilt` of the pen in degrees |
| `solid` | a body in space: box, extruded path or text, cylinder, sphere, turned profile or mesh |
| `clip` | cuts every slot drawn after it, up to and including `until` |
| `point` | an invisible, named place to hang things on |

`examples/motion_graphics.json` shows everything from here to the liquids, one after the other.

### Pieces of a mesh

A figure that is one weighted `mesh` cannot have its arm in front of its own trunk and behind a prop, because a slot has one place in the order. A `piece` gives the triangles that some bones hold a slot of their own:

<!-- shown: the geometry of the mesh is left out -->
```json
{
  "slots": [
    {"id": "body", "bone": "hip", "shape": {"type": "mesh", "skin": "volume", "asset": "ana", "vertices": [], "uvs": [], "triangles": [], "weights": []}},
    {"id": "box", "bone": "hand_l", "shape": {"type": "sprite", "asset": "box"}},
    {"id": "arm", "bone": "upper_arm_l", "shape": {"type": "piece", "of": "body", "bones": ["upper_arm_l", "forearm_l", "hand_l"]}}
  ]
}
```

- `of` is the slot whose default mesh it is taken from, and that slot no longer draws it. Both draw a band around the joint, the same picture in the same place, so no line shows at the shoulder. A piece can be taken from a piece: a hand from an arm. Pieces that differ only in `asset` share their triangles; all different pieces of a rig can have 4 million together.
- Later `bones` of the list lie over earlier ones, so a bent forearm covers its sleeve. `above` (0.55) is how much of every corner the bones must hold.
- `asset` shows the triangles in another picture of the same figure, such as a hand that makes a fist. Without `bones` a piece is all that is left of the mesh, in that picture: a coat for a skin.

With `"skin": "volume"` a vertex turns by the blend of its bones' turns, which count from rest. A joint without a `limit` changes sides when it is half a turn from rest, and the skin jumps there. Give a joint that goes that far, such as a shoulder, a `limit` less than a full turn wide: the jump then lies outside of it.

**Shoulders.** Place the bone of an upper arm in the middle of the round end of its sleeve, out at the corner of the shoulder, and leave the cap of the trunk to `chest` alone. Let the arms rest a little out and a little bent. A joint near the neck makes one slope from collar to elbow as soon as the arm hangs, and the figure looks squeezed and slouched.

## A rig from a picture

`bm rig PICTURE --joints FILE -o SCENE` makes a rig of one painted or photographed figure, seen whole on a transparent background or one flat colour. The picture is not cut: it is one weighted `mesh` with `"skin": "volume"` and a [piece](#pieces-of-a-mesh) for each limb. You say where the joints are, in pixels of the picture:

<!-- shown: the joints file of `bm rig` -->
```json
{
  "id": "ana", "height": 300,
  "joints": {
    "hip": [320, 690], "neck": [320, 300], "crown": [326, 52],
    "shoulder_l": [222, 352], "elbow_l": [120, 496], "wrist_l": [64, 656],
    "shoulder_r": [408, 346], "elbow_r": [509, 488], "wrist_r": [570, 642],
    "thigh_l": [270, 715], "knee_l": [259, 915], "ankle_l": [250, 1130], "toe_l": [320, 1175],
    "thigh_r": [372, 715], "knee_r": [385, 905], "ankle_r": [392, 1112], "toe_r": [462, 1152]
  },
  "pictures": {"hand_l": {"fist": "ana_fist.png"}}
}
```

- `_l` is the near side and `_r` the far one. `thigh` is the joint at the hip. `chest`, `head` (where the skull sits on the neck) and `fingers_l`, `fingers_r` (the tips) are found from the others when you leave them out.
- The bones, chains and `roles` are named as in `bm new humanoid`, so **`actions` work at once**. The far limbs lie behind the trunk and the near ones before it; change the order of the slots for another view. The scene that is written is also a pack: `{"use": [{"from": "./ana_scene.json", "rigs": ["ana"]}]}` takes the figure without its layer.
- `height` is the size in the scene. `"faces": "left"` turns a figure that looks left, because rigs face right. `points` (100 to 20000, 1500 when left out) is about how many points the mesh gets: more bend more finely and draw more slowly.
- `bm key` and `bm rig` accept up to 16,777,216 pixels per picture (4096 by 4096, for example). The main picture, `pictures`, `layers` and `whole` together can have at most 32 pictures and 268,435,456 pixels.
- `pictures` are alternatives of the same size in which the figure stands the same and only one bone and what hangs on it look different. Each becomes an attachment of a slot with the name of the bone, here `"slots": {"hand_l": {"attachment": "fist"}}`. The first picture is `relaxed` for hands and `rest` for others. When both hands have pictures, the names that `hands` knows change them, also in actions.
- For another creature, write `bones` in place of a person's joints: `"bones": [{"id": "tail", "parent": "trunk", "from": "a", "to": "b"}]`, where `from` and `to` name `joints`. `ik` and `roles` are as in a rig, and `"groups": [{"slot": "front", "bones": ["tail"], "behind": false}]` gives bones a slot of their own.

- `layers` are pictures of the same size that each hold one group whole, with what the rest of the figure hides of it: `"layers": {"arm_l": "arm_l.png"}`. The picture of the command then shows the figure without them. An arm can so cross the chest, and a leg pass the other.
- Give each group a distinct slot other than `body` and at least one bone. Name each bone in at most one group, counting a person's built-in arm and leg groups. Leave at least one bone outside the layers for the main picture.
- `whole` is the picture that the layers were made from. Every layer is put back on it in size and place, by the part that both show, and is written beside the scene.
- `whole` allows up to 2.5 billion comparisons across all pictures, counting the search grids around the bones and every possible refinement pass. If the estimate is over that, use smaller pictures or fewer alternatives, or omit `whole` for parts already in place.
- `more` are bones that hang on a person's, such as a ponytail, written like `bones`; `groups` give them slots. Write `locks` and `springs` as in a rig, using the figure's bone names. For example, `"locks": [{"bone":"tail_1","space":"actor","angle":-173.157}]` holds a ponytail's root steady when the head bows. `order` names all slots from back to front, with `body` for the picture of the command.
- A picture can have 64 bones. Write up to 47 in `more` for a person (17 built in), or put them all in `bones` for another creature. Do not mix `bones` and `more`.
- An elbow, knee, wrist or ankle that lies more than a fifth of the limb's width off its middle is moved there, with a warning.
- A picture on one flat colour loses it, without a rim. `bm key prop.png -o prop_clear.png` does that alone. `examples/mary/` was made with all of this.
- `bm key` and `bm rig` replace `-o`, never an input. `bm rig` replaces a generated picture only if the previous scene at `-o` lists its bare filename as an asset or you pass `--force`. Rig output filenames must fit in 255 bytes and differ even after Unicode normalization, ignoring case and changing `/` to `_`.

What the picture needs: arms and legs held away from the body, with some clear pixels between; and all of the trunk to be seen, because a picture has nothing behind the arm that lies on it. A joint outside of the figure is an error that names the nearest pixel, and limbs that touch are taken apart there, with a warning that names the place. Draw the picture up to four times as large as it is shown; a larger one only costs time. `examples/painted.json` was made this way: `bm render examples/painted/picture.json` drew the picture, and `examples/painted/joints.json` has its joints.

## Hair, cloth and ropes

A spring lets a chain of bones follow through by itself, so it needs no keys. It goes on the rig, with the bones from root to tip:

<!-- try {"canvas":{"width":1920,"height":1080},"duration":400,"layers":[{"id":"main"}],"rigs":[{"id":"r","bones":[{"id":"scarf_1","length":30},{"id":"scarf_2","parent":"scarf_1","length":30},{"id":"scarf_3","parent":"scarf_2","length":30}],"slots":[{"id":"s","bone":"scarf_1","shape":{"type":"shape","parts":[{"d":"M0 0 H90 V90 H0 Z","fill":{"type":"solid","color":"#ffffff"}}]}}],@}],"actors":[{"id":"a","rig":"r","layer":"main","keys":[{"t":0,"x":300,"y":300}]}]} -->
```json
{
  "springs": [{"id": "scarf", "bones": ["scarf_1", "scarf_2", "scarf_3"], "stiffness": 0.15, "ground": 640}]
}
```

- `stiffness` pulls back to the keyed pose. Keep the default 0.3 for hair, use 0.15 to 0.2 for a scarf and 0 for a rope. At 1 the chain is rigid. At 0.1 and below, a short chain hangs almost straight down whatever its pose.
- `bend` (0.5) keeps each link at its keyed angle to the one before. `drag` (0.06) is the share of its speed that the chain loses in a tick.
- `air` (0.72) is the share of the body's speed that the air round the chain has, up to the pace of a walk. So a plait hangs on someone who walks and streams behind someone who runs. 0 drags it behind any movement.
- `gravity` (0.25) is in canvas pixels per square tick and does not grow with the actor. `ground` is a canvas `y` that the bones cannot pass; leave room for the width of the art.
- A chain starts at rest. Only long ones do not: 64 links keyed sideways at a stiffness of 0.1 or less still move after tick 0.
- A cut carries the chain along instead of whipping it: a `hold` key or a first key that moves the actor, a flip, a hidden actor, or a move too far for one tick.

`wind` goes on the scene and blows on every spring, in the units of `gravity`:

<!-- try {"canvas":{"width":1920,"height":1080},"duration":400,"actors":[{"id":"a","cast":"woman","keys":[{"t":0}]}],@} -->
```json
{
  "wind": {"x": -0.35, "gust": 0.6, "keys": [{"t": 48, "x": -0.35}, {"t": 72, "x": 0.5, "ease": "inout"}]}
}
```

`gust` (0.3) makes it swell and sends ripples from root to tip; 0 is steady. Another `seed` gives other gusts. A spring's own `wind`, 0 to 4, is its share.
