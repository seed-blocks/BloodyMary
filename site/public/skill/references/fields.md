# Every field of a scene

Read this to look up a field: its type, default, range and unit.

Written by `tools/docs.py` from the schema and the answers of `bm check`; do not edit it by hand. `bm features NAME` prints one part.

Each line gives the **field**, its type, `= default`, the range that `bm check` accepts, the [unit] and a description. `!` marks required fields. A `tick` is a whole number, or a beat or moment such as `hello.end+4`. A `share` runs from 0 to 1. If no range is given, any value of the type is accepted, as long as names refer to something that exists.

Parts: `Pack` `Variant` `Use` `Rig` `Scene` `Canvas` `Look` `Asset` `Folder` `Layer` `Parallax` `Path` `Paint.solid` `Paint.linear` `Paint.radial` `Stop` `Perspective` `Bone` `Range` `Turnaround` `Direction` `TurnHead` `Slot` `View` `Skin` `Part` `Attachment.capsule` `Attachment.disc` `Attachment.shape` `Attachment.sprite` `Attachment.span` `Attachment.mesh` `Attachment.piece` `Attachment.polygon` `Attachment.text` `Attachment.brush` `Attachment.solid` `Attachment.clip` `Attachment.point` `ShapePart` `Crop` `Weight` `Stroke` `Brush` `Expression` `Ik` `Lock` `Connector` `Spring` `Clip` `Actor` `Attach` `Transfer` `Key` `BonePose` `SlotPose` `IkPose` `PathPose` `Roles` `Face` `Lids` `Hands` `TurnTo` `Feelings` `Gaze` `Feel` `HandPose` `Aim` `Action.move` `Action.lie` `Action.pounce` `Action.shake` `Action.sniff` `Action.bark` `Action.howl` `Action.scratch` `Action.eat` `Action.stretch` `Action.peck` `Action.fly` `Action.dash` `Action.jump` `Action.idle` `Action.land` `Action.crouch` `Action.draw` `Action.sheathe` `Action.slash` `Action.thrust` `Action.block` `Action.punch` `Action.kick` `Action.slam` `Action.hit` `Action.wave` `Action.nod` `Action.shake_head` `Action.point` `Action.look` `Action.reach` `Action.stare` `Action.hang` `Action.climb` `Action.read` `Action.shrug` `Action.beckon` `Action.stop` `Action.clap` `Action.think` `Action.facepalm` `Action.bow` `Action.salute` `Action.cheer` `Action.present` `Action.count` `Action.talk` `Action.cross_arms` `Action.hands_on_hips` `Action.pray` `Action.plead` `Action.laugh` `Action.cry` `Action.gasp` `Action.tremble` `Action.sit` `Action.kneel` `Action.lean` `Action.type` `Action.phone` `Action.carry` `Action.push` `Action.pull` `Action.throw` `Action.catch` `Action.drink` `Action.pose` `Action.fall` `Action.get_up` `Action.freeze` `Ground` `Play` `Contact` `Camera` `CameraKey` `Follow` `FollowTarget` `Motion` `ShotEnd` `ShotTrack` `Framing` `Shot` `Wind` `WindKey` `Effect` `Target` `EffectKind.explosion` `EffectKind.aura` `EffectKind.beam` `EffectKind.smoke` `EffectKind.emitter` `EffectKind.liquid` `EffectKind.echo` `EffectKind.filter` `Emitter` `Filter.blur` `Filter.glow` `Filter.shadow` `Filter.outline` `Filter.tint` `Trim` `TrimPose` `MorphPose` `Repeat` `Rows` `Matte` `TextSpan` `Animate` `TextIn` `TextOut` `Away` `Count` `TypeOn` `Form.box` `Form.prism` `Form.cylinder` `Form.sphere` `Form.lathe` `Form.mesh` `SolidEdge` `Light` `Surface` `Wave` `Splash` `Rim` `Audio` `AudioTrack` `TrackKey` `Duck` `Sound` `Music` `MusicNote` `Voice` `Line` `Take` `Say` `Speech` `Cast` `Spot` `Prop` `Flight` `Place` `Recipe` `Blow` `Fight` `Words` `Chart`

## Pack

A file that scenes and other packs use: any of the lists of a scene

- **about** text [text]: one line for `bm lib list`
- **beats** {name: tick}: Named ticks. Wherever a tick is asked for, a beat such as "impact" or "impact+12" can stand.
- **assets** [Asset]: as in a scene
- **rigs** [Rig]: as in a scene
- **folders** [Folder]: as in a scene
- **layers** [Layer]: as in a scene
- **paths** [Path]: as in a scene
- **use** [text or object]: Packs whose items join the scene: "lib:ID", "lib:ID@2" or "./FILE.json". An object can take some of the items, and put a prefix before their names.
- **motions** [Clip]: Clips for every rig with roles. Bones and ik are named by role, and all counts from how the rig rests, with lengths in legs.

## Variant

A rig that starts as another one and says what differs. New members of a list are written as in Rig.

- **id**! text [name]: unique name; other parts refer to it
- **bones** {name: object}: With extends: fields to change, by id
- **slots** {name: object}: With extends: fields to change, by id
- **skins** {name: object} [names]: With extends: fields to change, by id
- **expressions** {name: object}: With extends: fields to change, by id
- **ik** {name: object}: With extends: fields to change, by id
- **locks** {name: object}: With extends: fields to change, by id
- **connectors** {name: object}: With extends: fields to change, by id
- **springs** {name: object}: With extends: fields to change, by id
- **clips** {name: object}: With extends: fields to change, by id
- **palette** {name: text} [colours]: colours to replace, by name
- **scale** number [times]: Makes the whole rig larger or smaller: bones, art, and the places in its poses and clips.
- **extends**! text: A rig that this one starts as. What is written here changes it: members of a list replace those of the same id or are added, and an object changes fields of members by id, as in "bones": {"head": {"scale": 1.3}}

## Use

Packs whose items join the scene: "lib:ID", "lib:ID@2" or "./FILE.json". An object can take some of the items, and put a prefix before their names.


## Rig

- **id**! text [name]: unique name; other parts refer to it
- **bones** [Bone] or {name: object}: the bones
- **slots** [Slot] or {name: object}: the slots, back to front
- **skins** [Skin] or {name: object} [names]: skins in use; later ones take priority
- **expressions** [Expression] or {name: object}: sets of parts and small turns under one name
- **ik** [Ik] or {name: object}: limbs that reach for a place
- **locks** [Lock] or {name: object}: bones that keep their direction
- **connectors** [Connector] or {name: object}: bones between the tips of two others
- **springs** [Spring] or {name: object}: hair, cloth, ropes
- **poses** {name: {name: BonePose}}: named bone values
- **clips** [Clip] or {name: object}: motions to play again
- **palette** {name: text} [colours]: colours to replace, by name
- **sort** slots depth [word]: art by the order of `slots`, or by `depth`
- **perspective** Perspective: how deep the figure looks
- **turnaround** Turnaround: turn one skeleton from front to side to back
- **speech** Speech: Which slot is the mouth, what it shows for each sound, and which bone is the jaw.
- **roles** Roles: Bones and IK chains by what they do, so that an action works on any rig that faces right. Two legs take `spine`, `chest`, `head`, the hands and `foot_f`, `foot_b`. Four take `chest` (the withers), `head` and `foot_fl` to `foot_br`. A bird takes `wings`, `foot_f` and `foot_b`, and anything with six legs or more takes `legs`.
- **face** Face [left, right]: The parts of a face, each a slot. `face` in a key moves them, and a part named `joy`, `sad`, `anger`, `fear`, `surprise`, `disgust`, `smirk` or `focus` on such a slot is the form it takes for that feeling. A lid closes toward its part `closed`. Forms that belong together have the same path commands.
- **hands** Hands: The slots that show the front and the back hand. Their parts are named by the hand's pose: `open`, `relaxed`, `fist`, `point`, `grip`, `flat`, `thumb_up`, `peace`, `claw`.
- **scale** number, 0.01 to 100 [times]: Makes the whole rig larger or smaller: bones, art, and the places in its poses and clips.
- **extends** text: A rig that this one starts as. What is written here changes it: members of a list replace those of the same id or are added, and an object changes fields of members by id, as in "bones": {"head": {"scale": 1.3}}

## Scene

- **bm** integer `= 1` [1]: format version; optional
- **canvas**! Canvas: size, frame rate and background
- **duration**! tick [ticks]: length of the video; `hello.end+30` works
- **beats** {name: tick} [ticks]: Named ticks. Wherever a tick is asked for, a beat such as "impact" or "impact+12" can stand.
- **assets** [Asset]: pictures, fonts and sounds
- **rigs** [Rig]: the figures and things that can move
- **folders** [Folder]: groups of layers
- **layers** [Layer]: layers, back to front
- **paths** [Path]: motion paths
- **actors** [Actor]: characters and things in the video, back to front within a layer
- **camera** Camera: cuts and camera moves by hand
- **effects** [Effect]: particles, liquids, filters
- **wind** Wind: What blows on every spring, in pixels per square tick. `x, y` hold until the first key.
- **audio** Audio: sounds, music, files
- **voice** Voice: Who speaks the `lines`. `bm voice` makes the recordings; nothing else ever calls the provider.
- **lines** [Line]: spoken lines
- **takes** [Take]: Recordings of `lines`, which `bm bundle` puts in. `bm voice` keeps its own beside the scene.
- **captions** true/false: Shows each line as a subtitle, in the first font of `assets`.
- **light** Light: The light on every solid. At 0, 0 it comes from the viewer; `yaw` moves it to the right and `pitch` up.
- **look** flat soft3d ink night paper print none or Look [word or object]: drawing style
- **use** [text or object]: Packs whose items join the scene: "lib:ID", "lib:ID@2" or "./FILE.json". An object can take some of the items, and put a prefix before their names.
- **motions** [Clip]: Clips for every rig with roles. Bones and ik are named by role, and all counts from how the rig rests, with lengths in legs.
- **place** meadow street room forest stage sky studio temple or Place [word or object]: background set
- **fight** Fight: Two actors with a cast fight blow by blow: distances, timing, stops and camera follow from the list
- **chart** Chart: Bars that grow one after the other: the actors bar_0, bar_1 and so on
- **shots** [Recipe]: named camera shots
- **words** [Words]: animated on-screen text

## Canvas

- **width**! integer [px]: width of the picture
- **height**! integer [px]: height of the picture
- **fps** integer `= 24` [per s]: ticks a second, 1 to 240
- **background** Paint [paint]: background; transparent if left out

## Look

A look, on the scene, a layer or an actor; the nearest one counts. The amounts multiply what the style has: 0 leaves a thing out and 2 doubles it. What the style does not have, 1 brings in at a middling strength.

- **style** none flat soft3d ink night paper print [word]: How a scene is lit and drawn. `none` leaves the art as it is.
- **volume** number `= 1.0` [times]: The rounded shading of figures.
- **rim** number: The light along their edges.
- **shadow** number: Their shadow on the ground.
- **line** number: Their outline.
- **grain** number: Of the whole picture, so only on the scene. `haze` fades the layers with a small `parallax`.
- **haze** number [times]: fades layers with a small `parallax`, as air does
- **vignette** number [times]: darkens the corners
- **air** text: The colour of the air, and of the light that the ground throws back.
- **ground** text [colour]: the ground that throws light back
- **grade** text: A colour that all figures are seen in, as at sunset or under a street lamp.

## Asset

- **id**! text [name]: unique name; other parts refer to it
- **type**! image font audio [word]: what kind of file
- **path**! text [path]: from the scene file, or `lib:round` and the like

## Folder

- **id**! text [name]: unique name; other parts refer to it
- **visible** true/false `= true` [yes/no]: whether it is drawn
- **opacity** number `= 1.0`, 0 to 1 [share]: fades all its layers together

## Layer

- **id**! text [name]: unique name; other parts refer to it
- **folder** text [name]: the folder it is in
- **visible** true/false `= true` [yes/no]: whether it is drawn
- **opacity** number `= 1.0`, 0 to 1 [share]: 0 is invisible, 1 is opaque
- **blend** normal add multiply screen overlay [word]: blend mode
- **parallax** Parallax: how strongly the layer follows the camera
- **space** world screen: `screen` leaves the camera out wholly, with its shakes.
- **depth** number `= 1.0`, 0 to 1 [px]: The share of the camera's zoom that the layer answers: it grows by `zoom ^ depth`.
- **matte** Matte: Shows a thing only where another of its kind is: a slot of the same rig, an actor or a layer. The other is not drawn by itself.
- **look** flat soft3d ink night paper print none or Look [word or object]: drawing style
- **shutter** number `= 0.0`, 0 to 1: The share of a tick for which the camera's travel smears the layer, as in a video camera. Half is usual.

## Parallax

- **x** number `= 1.0`, -1000 to 1000 [share]: 1 moves with the world, 0 stays fixed on screen
- **y** number `= 1.0`, -1000 to 1000 [share]: 1 moves with the world, 0 stays fixed on screen

## Path

A motion path: SVG path data in canvas coordinates.

- **id**! text [name]: unique name; other parts refer to it
- **d**! text [SVG path]: in canvas pixels

## Paint.solid

Written with `"type": "solid"`, and:

- **color**! text [colour]: `#rrggbb`, `#rrggbbaa`, or `$name` of the palette

## Paint.linear

Written with `"type": "linear"`, and:

- **x1**! number, -1e6 to 1e6 [px]: where the first colour is
- **y1**! number, -1e6 to 1e6 [px]: where the first colour is
- **x2**! number, -1e6 to 1e6 [px]: where the last colour is
- **y2**! number, -1e6 to 1e6 [px]: where the last colour is
- **stops**! [Stop] [names]: actors that freeze with it

## Paint.radial

Written with `"type": "radial"`, and:

- **cx**! number, -1e6 to 1e6 [px]: centre
- **cy**! number, -1e6 to 1e6 [px]: centre
- **r**! number, 0 to 100000 [px]: radius, where the last colour is reached
- **stops**! [Stop] [names]: actors that freeze with it

## Stop

- **at**! number, 0 to 1 [share]: position: 0 is the start, 1 the end
- **color**! text [colour]: `#rrggbb`, `#rrggbbaa`, or `$name` of the palette

## Perspective

- **strength** number `= 1.0`, 0 to 1 [share]: 0 is flat, 1 is full
- **distance** number `= 800.0`, 10 to 100000 [px]: near is a wide angle, far is flat

## Bone

- **id**! text [name]: unique name; other parts refer to it
- **parent** text [name]: the bone at whose tip it starts; without it, the actor's place
- **x** number `= 0.0`, -1e6 to 1e6 [px]: moves its start along the parent
- **y** number `= 0.0`, -1e6 to 1e6 [px]: moves its start across the parent
- **z** number `= 0.0`, -1e6 to 1e6 [px]: moves its start toward the viewer or away
- **length** number `= 0.0`, 0 to 100000 [px]: from its start to its tip
- **angle** number `= 0.0`, -1e6 to 1e6 [deg]: rotation relative to the parent
- **bend** number `= 0.0`, -1e6 to 1e6 [deg]: how much it curves along its length
- **yaw** number `= 0.0`, -1e6 to 1e6 [deg]: rotation to the side, in depth
- **pitch** number `= 0.0`, -1e6 to 1e6 [deg]: rotation up or down, in depth
- **stretch** Range [times]: minimum and maximum length
- **limit** Range [deg]: minimum and maximum `angle`
- **inherit_angle** true/false `= true` [yes/no]: if false, the angle is relative to the actor, not the parent
- **static** true/false `= false` [yes/no]: no key moves it
- **scale** number, 0.01 to 100 [times]: Makes this bone, its art and all that hangs on it larger or smaller.
- **drawn** number, 0.001 to 100000: The length that the art was drawn for, when that is not `length`. The art stretches to fit.

## Range

- **min** number `= 1.0`, -1e6 to 1e6: minimum
- **max** number `= 1.0`, -1e6 to 1e6: maximum

## Turnaround

- **depth** {name: number} [px]: depth of each joint from its parent, by bone name
- **views** [Direction]: drawings, named by the parts in a skin; at most 32
- **mirror** true/false `= false`: reflect missing left views, exchanging `_l` and `_r`
- **blend** [text]: slots of plain cloth or hair whose colours can blend between views
- **head** TurnHead: a head that turns before the body when the actor looks elsewhere
- **rest** {name: {name: BonePose}}: offsets added to bones in each view
- **order** {name: [text]}: back-to-front slot names by view

## Direction

- **id**! text [name]: name of this drawing in each slot
- **at**! number, -180 to 180 [deg]: direction of the drawing from -180 to 180

## TurnHead

- **bone**! text [name]: pivot of the head
- **slots**! [text] [names]: slots using the direction of the head
- **eyes** [text] [names]: slots that turn first, before the head
- **eye_travel** number `= 0.0`, 0 to 100000 [px]: slide those eyes under holes in the head instead of changing their view
- **range** number `= 70.0`, 0 to 180 [deg]: how far the neck turns to either side before the chest follows

## Slot

- **id**! text [name]: unique name; other parts refer to it
- **bone**! text [name]: a bone of the rig
- **attachment** text [name]: name of the part to show; an empty name shows nothing
- **shape** Attachment: The default part, written here instead of in the skin `default`. It is named by `attachment`, or else by the slot.
- **z** number `= 0.0`, -1e6 to 1e6 [order]: moves it to the front or back within the figure
- **opacity** number `= 1.0`, 0 to 1 [share]: 0 is invisible, 1 is opaque
- **tint** text [colour]: colour laid over the artwork; its alpha sets the strength
- **blend** normal add multiply screen overlay [word]: blend mode
- **views** [View]: another part for a range of the bone's `yaw`
- **turns** [TurnTo]: Forms of one drawing at several yaws of the bone, from the least yaw up. The slot shows the form between them, and turns it over for a yaw below zero.
- **facing** both front back: `front` or `back` shows the slot only while its bone turns that side to the viewer.
- **matte** Matte: Shows a thing only where another of its kind is: a slot of the same rig, an actor or a layer. The other is not drawn by itself.
- **repeat** Repeat: Copies of what the slot shows, laid out along and across the bone.

## View

- **from**! number, -1e6 to 1e6 [deg]: yaw from which it shows
- **to**! number, -1e6 to 1e6 [deg]: yaw up to which it shows
- **attachment**! text [name]: name of the part to show; an empty name shows nothing

## Skin

- **id**! text [name]: unique name; other parts refer to it
- **parts** [Part]: what each slot can show, by name

## Part

- **slot**! text [name]: a slot of the rig
- **also** [text]: More slots that have the same part, such as the other hand.
- **name**! text [name]: what `attachment` calls it
- **shape**! Attachment: What a slot shows. Local x runs along the bone from its start.
- **follow_stretch** true/false `= true` [yes/no]: the art stretches with the bone

## Attachment.capsule

Written with `"type": "capsule"`, and:

- **width**! number, 0 to 100000 [px]: width
- **color**! text [colour]: `#rrggbb`, `#rrggbbaa`, or `$name` of the palette
- **cap** butt round square [word]: how the ends look; a square end goes past the bone

## Attachment.disc

Written with `"type": "disc"`, and:

- **mode** fill ring white [word]: full, only a ring, or white with a ring
- **width** number `= 0.0`, 0 to 100000 [px]: width of the ring; the circle itself is as large as the bone is long
- **color**! text [colour]: `#rrggbb`, `#rrggbbaa`, or `$name` of the palette

## Attachment.shape

Written with `"type": "shape"`, and:

- **x** number `= 0.0`, -1e6 to 1e6 [px]: horizontal position, to the right
- **y** number `= 0.0`, -1e6 to 1e6 [px]: vertical position, downwards
- **rotation** number `= 0.0`, -1e6 to 1e6 [deg]: rotation, clockwise
- **scale_x** number `= 1.0`, -1000 to 1000 [times]: horizontal scale factor
- **scale_y** number `= 1.0`, -1000 to 1000 [times]: vertical scale factor
- **parts**! [ShapePart]: its parts, back to front

## Attachment.sprite

Written with `"type": "sprite"`, and:

- **asset**! text [name]: an entry of `assets`
- **region** Crop [px]: a piece of the picture
- **x** number `= 0.0`, -1e6 to 1e6 [px]: horizontal position, to the right
- **y** number `= 0.0`, -1e6 to 1e6 [px]: vertical position, downwards
- **rotation** number `= 0.0`, -1e6 to 1e6 [deg]: rotation, clockwise
- **scale_x** number `= 1.0`, -1000 to 1000 [times]: horizontal scale factor
- **scale_y** number `= 1.0`, -1000 to 1000 [times]: vertical scale factor
- **pivot_x** number `= 0.5`, -1000 to 1000 [share]: the place of the picture that lies on the bone's start
- **pivot_y** number `= 0.5`, -1000 to 1000 [share]: the place of the picture that lies on the bone's start
- **filter** smooth nearest [word]: `nearest` keeps pixel art sharp

## Attachment.span

Written with `"type": "span"`, and:

- **asset**! text [name]: an entry of `assets`
- **ax**! number, -1e6 to 1e6 [px]: the pixel that lies on the bone's start
- **ay**! number, -1e6 to 1e6 [px]: the pixel that lies on the bone's start
- **bx**! number, -1e6 to 1e6 [px]: the pixel that lies on the bone's tip
- **by**! number, -1e6 to 1e6 [px]: the pixel that lies on the bone's tip
- **mirror** true/false `= false` [yes/no]: turned over along the bone
- **filter** smooth nearest [word]: `nearest` keeps pixel art sharp

## Attachment.mesh

Written with `"type": "mesh"`, and:

- **asset** text [name]: an entry of `assets`
- **fill** Paint [paint]: fill colour or gradient
- **vertices**! [[number]] [px]: places in the rest pose of the rig
- **uvs** [[number]] [share]: the place in the picture for each vertex
- **triangles**! [[integer]] [numbers]: three vertices each
- **weights** [[Weight]] [share]: for each vertex the bones that move it, together 1
- **skin** linear volume: `volume` keeps bent joints as wide as they are at rest.

## Attachment.piece

The triangles of the mesh in slot `of` that `bones` hold, which that slot then no longer draws. Later bones lie over earlier ones. `asset` shows them in another picture of the same figure, and without `bones` it is all that is left of the mesh.

Written with `"type": "piece"`, and:

- **of**! text [name]: the slot whose mesh it is taken from
- **bones** [text] [names]: the bones whose triangles it takes
- **asset** text [name]: an entry of `assets`
- **above** number `= 0.55`, 0 to 0.95: How much of each corner the bones must hold.

## Attachment.polygon

Written with `"type": "polygon"`, and:

- **bones**! [text] [names]: its corners are their tips; `root` is the actor's place
- **fill**! Paint [paint]: fill colour or gradient
- **rule** nonzero evenodd [word]: how holes are found

## Attachment.text

Written with `"type": "text"`, and:

- **asset**! text [name]: an entry of `assets`
- **text** text `= ""` [text]: the text; `\n` starts a new line
- **size** number `= 24.0`, 0.1 to 10000 [px]: height of the letters' square; capitals are about 0.7 of it
- **align** left center right [word]: which end of the line lies on the place
- **x** number `= 0.0`, -1e6 to 1e6 [px]: horizontal position, to the right
- **y** number `= 0.0`, -1e6 to 1e6 [px]: vertical position, downwards
- **rotation** number `= 0.0`, -1e6 to 1e6 [deg]: rotation, clockwise
- **fill**! Paint [paint]: fill colour or gradient
- **stroke** Paint [paint]: outline colour or gradient
- **stroke_width** number `= 1.0`, 0 to 100000 [px]: width of the outline
- **tracking** number `= 0.0`, -1000 to 1000: Pixels added after each character.
- **leading** number `= 1.0`, 0 to 10: Multiplies the distance between lines.
- **width** number, 1 to 100000 [px]: Words that would pass this width go to the next line.
- **spans** [TextSpan]: words with another colour, font or size
- **animate** Animate: Text that comes in and goes out piece by piece. Nothing shows before `start`, nor from `end` on.
- **count** Count [number]: A number that runs from `from` to `to`, in place of `text`. Its digits are all equally wide.
- **type_on** TypeOn: Text that is typed, one character after the other.

## Attachment.brush

Written with `"type": "brush"`, and:

- **strokes**! [Stroke]: the strokes, in order

## Attachment.solid

A body with faces around the start of the bone, turned by its `angle`, `yaw` and `pitch`. Its z comes out of the picture.

Written with `"type": "solid"`, and:

- **form**! Form: its body
- **x** number `= 0.0`, -1e6 to 1e6 [px]: horizontal position, to the right
- **y** number `= 0.0`, -1e6 to 1e6 [px]: vertical position, downwards
- **z** number `= 0.0`, -1e6 to 1e6 [order]: drawing order; higher is closer to the front
- **fill**! Paint [paint]: The paint of every face that has none of its own.
- **front** Paint [paint]: for the front only
- **side** Paint [paint]: for the sides only
- **back** Paint [paint]: for the back only
- **picture** text: An image over the front of a box or prism.
- **edge** SolidEdge: a line along its edges
- **smooth** true/false `= true`: Shades the shared corners of a mesh as round.
- **shine** number `= 0.0`, 0 to 1: How bright the light glints on it.

## Attachment.clip

Written with `"type": "clip"`, and:

- **d**! text [SVG path]: what stays visible
- **until**! text [name]: the last slot that it cuts

## Attachment.point

Written with `"type": "point"`, and:

- **x** number `= 0.0`, -1e6 to 1e6 [px]: horizontal position, to the right
- **y** number `= 0.0`, -1e6 to 1e6 [px]: vertical position, downwards
- **rotation** number `= 0.0`, -1e6 to 1e6 [deg]: rotation, clockwise

## ShapePart

- **d**! text [SVG path]: along the bone x, across it y
- **fill** Paint [paint]: fill colour or gradient
- **stroke** Paint [paint]: outline colour or gradient
- **stroke_width** number `= 1.0`, 0 to 100000 [px]: width of the outline
- **cap** butt round square [word]: how the ends of lines look
- **join** miter round bevel [word]: how corners of lines look
- **rule** nonzero evenodd [word]: how holes are found
- **trim** Trim: How much of the stroke shows. A key can move this window by the slot's own `trim`.
- **dash** [number]: Lengths of dash, gap, dash, gap. A dash of 0 with round caps is a dot.
- **dash_offset** number `= 0.0`, -1e6 to 1e6 [px]: how far the dashes have run

## Crop

- **x**! integer [px]: horizontal position, to the right
- **y**! integer [px]: vertical position, downwards
- **width**! integer [px]: width
- **height**! integer [px]: height

## Weight

- **bone**! text [name]: a bone of the rig
- **weight**! number, 0 to 1 [share]: weight

## Stroke

- **points**! [[number]]: Each point is `[x, y]`, `[x, y, pressure]` or `[x, y, pressure, tilt]`, where `tilt` is the way that the pen leans, in degrees. The `tilt` angle mode needs it.
- **brush**! Brush: how it is drawn

## Brush

- **color** text `= "#000000"` [colour]: `#rrggbb`, `#rrggbbaa`, or `$name` of the palette
- **size** number `= 10.0`, 0.25 to 10000 [px]: width of a mark
- **opacity** number `= 1.0`, 0 to 1 [share]: 0 is invisible, 1 is opaque
- **flow** number `= 1.0`, 0 to 1 [share]: how much each mark adds
- **hardness** number `= 1.0`, 0 to 1 [share]: 1 is a sharp edge
- **pressure_size** true/false `= true` [share]: how much pressure changes the size
- **pressure_opacity** true/false `= false` [share]: how much pressure changes the opacity
- **pressure_flow** true/false `= false` [share]: how much pressure changes the flow
- **pressure_curve** [number] [4 numbers]: how a press is felt
- **size_curve** number `= 1.0`, 0.1 to 8 [4 numbers]: the same for the size alone
- **opacity_curve** number `= 1.0`, 0.1 to 8 [4 numbers]: the same for the opacity alone
- **stabilization** number `= 0.0`, 0 to 1 [share]: how much a shaky line is calmed
- **stabilizer** average string [word]: by the mean of points, or pulled on a string
- **spacing** number `= 0.1`, 0.005 to 1 [share]: of the size, from mark to mark
- **tip** round chalk bristle sponge [word]: what the mark looks like
- **roundness** number `= 1.0`, 0.02 to 1 [share]: 1 is a circle, less is flat like a broad pen
- **angle** number `= 0.0`, -1e6 to 1e6 [deg]: of a flat tip
- **angle_mode** fixed direction tilt [word]: who turns the tip
- **scatter** number `= 0.0`, 0 to 5 [share]: of the size, how far marks stray
- **size_jitter** number `= 0.0`, 0 to 1 [share]: chance in the size
- **opacity_jitter** number `= 0.0`, 0 to 1 [share]: chance in the opacity
- **angle_jitter** number `= 0.0`, 0 to 1 [share]: chance in the angle
- **taper_in** number `= 0.0`, 0 to 100000 [px]: how long it grows from nothing
- **taper_out** number `= 0.0`, 0 to 100000 [px]: how long it runs out
- **texture** number `= 0.0`, 0 to 1 [share]: how much the grain shows
- **grain** noise paper canvas [word]: which grain
- **grain_scale** number `= 1.0`, 0.02 to 100 [times]: size of the grain
- **blend** normal behind multiply screen overlay color smudge [word]: blend mode
- **seed** integer `= 1`, 0 to 2147483647 [number]: a different number gives a different random result

## Expression

- **id**! text [name]: unique name; other parts refer to it
- **slots** {name: text} [names]: part for each slot
- **bones** {name: BonePose}: added to the pose

## Ik

- **id**! text [name]: unique name; other parts refer to it
- **tip**! text [name]: the last bone of the limb
- **length** integer `= 2` [number]: how many bones bend, up to 64
- **bend** integer `= 0` [-1, 0, 1]: to which side the joint bends; 0 keeps the side of the pose
- **stretch** true/false `= false` [yes/no]: whether the bones may grow to reach
- **foot** text [name]: the bone after the tip that takes the target's rotation

## Lock

- **bone**! text [name]: a bone of the rig
- **space** world actor [word]: against the canvas or the actor
- **angle** number `= 0.0`, -1e6 to 1e6 [deg]: rotation, clockwise

## Connector

- **bone**! text [name]: a bone of the rig
- **from**! text [name]: the bone at whose tip it starts
- **to**! text [name]: the bone at whose tip it ends

## Spring

A chain of bones, from parent to child, that follows through behind the pose.

- **id**! text [name]: unique name; other parts refer to it
- **bones**! [text] [names]: from root to tip
- **stiffness** number `= 0.3`, 0 to 1: The pull back to the keyed pose. 0 hangs free and 1 is rigid.
- **bend** number `= 0.5`, 0 to 1: How firmly each link keeps its keyed angle with the one before it.
- **drag** number `= 0.06`, 0 to 1 [share]: The share of its speed that the chain loses in a tick.
- **gravity** number `= 0.25`, -100 to 100 [px/tick²]: Pixels per square tick, down the canvas.
- **air** number `= 0.72`, 0 to 1: The share of its anchor's speed that the air round the chain has. At 1 a plait hangs however fast somebody runs, and at 0 it drags behind whoever walks.
- **wind** number `= 1.0`, 0 to 4: The share of the scene's wind that the chain feels.
- **ground** number, -1e6 to 1e6: A canvas y that the chain cannot pass.

## Clip

- **id**! text [name]: unique name; other parts refer to it
- **duration**! tick, 1 to 1e6 [ticks]: how long it lasts
- **keys** [Key]: the keys, sorted by `t`

## Actor

- **id**! text [name]: unique name; other parts refer to it
- **rig** text [name]: the rig to use; not together with `cast` or `prop`
- **layer** text [name]: the layer it is drawn on
- **size** number, 1 to 100000 [px]: The height in pixels
- **ahead** integer `= 0`, 0 to 100000: Ticks that the clock of the actor is ahead: what it does began so long before the video.
- **guard** true/false `= false`: Between its actions it stands low and wide, ready to fight.
- **skins** [text] [names]: skins in use; later ones take priority
- **palette** {name: text} [colours]: colours to replace, by name
- **attach** Attach: attaches it to another actor
- **keys** [Key]: keyframes
- **play** [Play]: clips to play; keys override them
- **actions** [Action]: actions, in order of time
- **settle** true/false `= true`: Breathe and shift a little whenever no action runs, from the first one on.
- **contacts** [Contact]: hands and feet pinned to a place
- **say** [Say]: mouth movements without a voice of `lines`
- **matte** Matte: Shows a thing only where another of its kind is: a slot of the same rig, an actor or a layer. The other is not drawn by itself.
- **repeat** Repeat: Copies of the actor on the canvas, with what is tucked `under` its slots.
- **look** flat soft3d ink night paper print none or Look [word or object]: drawing style
- **cast** robot woman man girl boy teen teacher scientist grandma grandpa fighter swordsman hero boss dog cat horse fox wolf bird spider puppy beagle golden husky corgi terrier dalmatian shepherd spaniel ginger tabby tuxedo siamese blackcat bay chestnut blackhorse grey palomino pinto or Cast [word or object]: who it is
- **prop** goal letter scissors comb ball bottle gift laptop bulb chair table sword staff umbrella cup book phone balloon flower lantern or Prop [word or object]: which object it is
- **holds** goal letter scissors comb ball bottle gift laptop bulb chair table sword staff umbrella cup book phone balloon flower lantern or Prop [word or object]: object in the front hand
- **flights** [Flight]: With prop: how the thing is thrown or kicked
- **facing** left right [word]: facing direction at the start
- **view** front side: Speakers who stay where they are are built from the front by themselves

## Attach

- **actor**! text [name]: an actor
- **bone** text [name]: a bone of the rig
- **point** text [name]: a `point` part of that actor
- **inherit_rotation** true/false `= true` [yes/no]: turns with it
- **inherit_scale** true/false `= true` [yes/no]: grows with it
- **transfer** Transfer: `{"from": "gift", "t": 18}` takes the other actor's world transform at contact
- **under** text [name]: the slot that lies over it, such as the fingers

## Transfer

- **from**! text [name]: actor whose world transform is taken
- **t**! tick [tick]: when the prop changes hands on the screen

## Key

One sparse key. Only the stated properties get a key at `t`.

- **t**! tick, 0 to 1e6 [tick]: time of the key
- **ease** linear hold in out inout auto pivot bezier back back_in back_inout elastic elastic_in elastic_inout bounce bounce_in bounce_inout spring spring_in spring_inout expo expo_in expo_inout [word]: easing up to the next key of the same property
- **curve** [number] [4 numbers]: for `bezier`: x1, y1, x2, y2
- **turn** number or shortest exact, -1e6 to 1e6 [deg or word]: direction of a figure with `turnaround`; the word `exact` instead makes a rotation go by the numbers
- **x** number, -1e6 to 1e6 [px]: horizontal position, to the right
- **y** number, -1e6 to 1e6 [px]: vertical position, downwards
- **rotation** number, -1e6 to 1e6 [deg]: rotation, clockwise
- **scale** number, 0 to 1000 [times]: scale factor
- **flip_x** true/false [yes/no]: mirrored left to right
- **flip_y** true/false [yes/no]: upside down
- **opacity** number, 0 to 1 [share]: 0 is invisible, 1 is opaque
- **tint** text [colour]: colour laid over the artwork; its alpha sets the strength
- **z** number, -1e6 to 1e6 [order]: drawing order; higher is closer to the front
- **visible** true/false [yes/no]: whether it is drawn
- **skins** [text] [names]: skins in use; later ones take priority
- **expression** text [name]: an expression of the rig
- **pose** text: A pose of the rig, or a standing pose of the library such as "@hero".
- **mirror** true/false: Swap the sides of a library pose.
- **face** Feelings [left, right]: How much of each feeling the face shows, 0 to 1. They mix. One that is not stated keeps its value.
- **gaze** Gaze: What the actor looks at: another actor's head, a place on the canvas, or the viewer. `{}` ends it.
- **mood** Feel: How the actor feels from here on. It changes the posture, the walk and the face together.
- **alive** true/false: `false` stops the blinks, eye darts and small movements.
- **hands** HandPose: the form of each hand
- **path** PathPose: a place on a path instead of `x` and `y`
- **bones** {name: BonePose}: values for single bones
- **slots** {name: SlotPose}: values for single slots
- **ik** {name: IkPose}: where limbs reach

## BonePose

- **angle** number, -1e6 to 1e6 [deg]: against the parent
- **length** number, 0 to 100000 [px]: works within the bone's `stretch`
- **bend** number, -1e6 to 1e6 [deg]: curve along its length
- **x** number, -1e6 to 1e6 [px]: horizontal position, to the right
- **y** number, -1e6 to 1e6 [px]: vertical position, downwards
- **z** number, -1e6 to 1e6 [order]: drawing order; higher is closer to the front
- **yaw** number, -1e6 to 1e6 [deg]: rotation to the side, in depth
- **pitch** number, -1e6 to 1e6 [deg]: rotation up or down, in depth

## SlotPose

- **attachment** text [name]: name of the part to show; an empty name shows nothing
- **z** number, -1e6 to 1e6 [order]: drawing order; higher is closer to the front
- **opacity** number, 0 to 1 [share]: 0 is invisible, 1 is opaque
- **tint** text [colour]: colour laid over the artwork; its alpha sets the strength
- **width** number, 0 to 1000 [px]: Multiplies the width of a capsule or disc.
- **morph** MorphPose: Turns the shape of the slot into another of its shapes.
- **trim** TrimPose: Draws the strokes of the slot on and off.
- **dash_offset** number, -1e6 to 1e6: Pixels that dashes have run along their line.

## IkPose

- **x** number, -1e6 to 1e6 [px]: horizontal position, to the right
- **y** number, -1e6 to 1e6 [px]: vertical position, downwards
- **rotation** number, -1e6 to 1e6 [deg]: of the foot or hand
- **mix** number, 0 to 1 [share]: 0 lets the limb go, 1 holds it
- **space** world actor [word]: canvas, or counted from the actor

## PathPose

- **id**! text [name]: an entry of `paths`; empty ends it
- **at** number `= 0.0`, 0 to 1 [share]: position: 0 is the start, 1 the end
- **orient** true/false `= false` [yes/no]: turned along the path

## Roles

Bones and IK chains by what they do, so that an action works on any rig that faces right. Two legs take `spine`, `chest`, `head`, the hands and `foot_f`, `foot_b`. Four take `chest` (the withers), `head` and `foot_fl` to `foot_br`. A bird takes `wings`, `foot_f` and `foot_b`, and anything with six legs or more takes `legs`.

- **hip**! text [name]: the bone of the hips
- **spine** text `= ""` [name]: the bone above
- **chest** text `= ""` [name]: the bone of the chest
- **neck** text [name]: the bone of the neck
- **head** text `= ""` [name]: the bone of the head
- **hand_f** text `= ""`: IK chains: `f` is the near or leading side, `b` the other.
- **hand_b** text `= ""` [name]: the ik chain of the far hand
- **foot_f** text `= ""` [name]: the ik chain of the near or leading foot
- **foot_b** text `= ""` [name]: the ik chain of the far foot
- **foot_fl** text `= ""`: IK chains of four legs: fore or back, then `l` for the near side and `r` for the far one.
- **foot_fr** text `= ""` [name]: far forefoot
- **foot_bl** text `= ""` [name]: near hind foot
- **foot_br** text `= ""` [name]: far hind foot
- **legs** [text]: IK chains from front to back, each near leg before its far one.
- **wings** [text]: The first bone of the near wing, then of the far one.
- **jaw** text [name]: the bone of the jaw
- **tail** [text]: Bones from root to tip.
- **ears** [text] [names]: the bones of the ears
- **weapon** text: A bone that is held in the front hand.
- **front** true/false `= false`: The figure is drawn from the front: its arms open to both sides, and a lean hardly shows.
- **stoop** number, 0 to 1: How bent the figure stands, 0 to 1: the back rounds, the head comes forward and the knees give. All that it does starts from there.
- **weight** number `= 1.0`, 0 to 1 [share]: How much its own weight shows, 0 to 1: how the trunk, the head and the arms follow a start, a stop and a reach, and how it shifts from leg to leg. At 0 it is stiff, like a machine or a puppet.
- **pace** number, 0.2 to 3: How fast it goes by itself, as a share of the usual pace, 0.2 to 3.
- **sole** number, 0 to 100000: From the ankle down to the ground. Without it, the height of the ankle at rest.

## Face

The parts of a face, each a slot. `face` in a key moves them, and a part named `joy`, `sad`, `anger`, `fear`, `surprise`, `disgust`, `smirk` or `focus` on such a slot is the form it takes for that feeling. A lid closes toward its part `closed`. Forms that belong together have the same path commands.

- **head** text: The bone whose yaw turns the head. Without it, the head of `roles`.
- **brow_l** text [name]: slot of the near brow
- **brow_r** text [name]: slot of the far brow
- **eye_l** text [name]: slot of the near eye
- **eye_r** text [name]: slot of the far eye
- **pupil_l** text [name]: slot of the near pupil
- **pupil_r** text [name]: slot of the far pupil
- **lid_l** Lids: slots of the near lids
- **lid_r** Lids: slots of the far lids
- **mouth** text [name]: slot of the mouth
- **jaw** text [name]: the bone of the jaw
- **nose** text [name]: slot of the nose
- **cheek_l** text [name]: slot of the near cheek
- **cheek_r** text [name]: slot of the far cheek

## Lids

- **upper** text [name]: slot of the upper lid
- **lower** text [name]: slot of the lower lid

## Hands

The slots that show the front and the back hand. Their parts are named by the hand's pose: `open`, `relaxed`, `fist`, `point`, `grip`, `flat`, `thumb_up`, `peace`, `claw`.

- **f**! text [name]: slot of the near fingers
- **b**! text [name]: slot of the far fingers

## TurnTo

- **yaw**! number, 0 to 180 [deg]: the yaw that this drawing is made for
- **attachment**! text [name]: name of the part to show; an empty name shows nothing

## Feelings

How much of each feeling the face shows, 0 to 1. They mix. One that is not stated keeps its value.

- **joy** number, 0 to 1 [share]: a smile, an open grin from about 0.6
- **sad** number, 0 to 1 [share]: brows up in the middle, corners down
- **anger** number, 0 to 1 [share]: brows down, teeth
- **fear** number, 0 to 1 [share]: wide eyes, drawn mouth
- **surprise** number, 0 to 1 [share]: wide eyes, round mouth
- **disgust** number, 0 to 1 [share]: wrinkled nose
- **smirk** number, 0 to 1 [share]: one corner up
- **focus** number, 0 to 1 [share]: narrow eyes
- **closed** number, 0 to 1: Eyes that are shut, whatever is felt.

## Gaze

What the actor looks at: another actor's head, a place on the canvas, or the viewer. `{}` ends it.

- **turn** number, -1e6 to 1e6 [deg]: direction to look in, measured from the viewer
- **actor** text [name]: an actor
- **x** number, -1e6 to 1e6 [px]: horizontal position, to the right
- **y** number, -1e6 to 1e6 [px]: vertical position, downwards
- **camera** true/false `= false` [yes/no]: looks at the viewer
- **head** number `= 1.0`, 0 to 1: The share that head and chest take, 0 for the eyes alone.

## Feel

How the actor feels from here on. It changes the posture, the walk and the face together.

- **type**! proud tired sad happy angry scared sneaky drunk [word]: the mood
- **amount** number `= 1.0`, 0 to 1 [share]: strength of the mood

## HandPose

- **f** text [word]: form of the near hand
- **b** text [word]: form of the far hand

## Aim

An actor's head, or `x, y` on the canvas.

- **actor** text [name]: an actor
- **x** number, -1e6 to 1e6 [px]: horizontal position, to the right
- **y** number, -1e6 to 1e6 [px]: vertical position, downwards

## Action.move

Written with `"type": "move"`, and:

- **id** text [name]: unique name; other parts refer to it
- **start** tick, 0 to 1e6 [tick]: start time; accepts a beat or a moment
- **duration** tick, 1 to 100000 [ticks]: how long it lasts
- **from** number, -1e6 to 1e6 [px]: starting x; the current position if left out
- **to**! number, -1e6 to 1e6 [px]: target x
- **style** walk run sneak march sprint trot canter gallop stalk bound hop [word]: style
- **speed** number `= 1.0`, 0.1 to 5 [times]: of the natural pace of the style
- **lean** number `= 0.0`, -60 to 60 [deg]: added to the lean of the body
- **energy** number `= 1.0`, 0 to 2 [times]: size of the swing, 0 to 2
- **face** left right [left, right]: facing direction during the action
- **path** [Ground] [px]: places of the ground, for its height
- **lead** near far: The side of the foot that lands last in a canter, a gallop or a bound.
- **three_quarter** true/false `= false` [yes/no]: walk at 60 degrees on a rig with a three-quarter drawing

## Action.lie

Written with `"type": "lie"`.

`id`, `start`, `duration`, `intensity` as in every action (see `Action.move`; `intensity` 1, 0 to 2, times).

## Action.pounce

A high leap that comes down on the forefeet.

Written with `"type": "pounce"`.

`id`, `start`, `duration`, `intensity` as in every action (see `Action.move`; `intensity` 1, 0 to 2, times), and:
- **to_x** number, -1e6 to 1e6 [px]: where it lands
- **height** number, 0 to 100000 [px]: how high it leaps
- **face** left right [left, right]: facing direction during the action

## Action.shake

Written with `"type": "shake"`.

`id`, `start`, `duration`, `intensity` as in every action (see `Action.move`; `intensity` 1, 0 to 2, times).

## Action.sniff

Written with `"type": "sniff"`.

`id`, `start`, `duration`, `intensity` as in every action (see `Action.move`; `intensity` 1, 0 to 2, times).

## Action.bark

Written with `"type": "bark"`.

`id`, `start`, `duration`, `intensity` as in every action (see `Action.move`; `intensity` 1, 0 to 2, times), and:
- **times** integer `= 2`, 1 to 50 [number]: number of repetitions

## Action.howl

Written with `"type": "howl"`.

`id`, `start`, `duration`, `intensity` as in every action (see `Action.move`; `intensity` 1, 0 to 2, times).

## Action.scratch

Written with `"type": "scratch"`.

`id`, `start`, `duration`, `intensity` as in every action (see `Action.move`; `intensity` 1, 0 to 2, times).

## Action.eat

Written with `"type": "eat"`.

`id`, `start`, `duration`, `intensity` as in every action (see `Action.move`; `intensity` 1, 0 to 2, times).

## Action.stretch

Written with `"type": "stretch"`.

`id`, `start`, `duration`, `intensity` as in every action (see `Action.move`; `intensity` 1, 0 to 2, times).

## Action.peck

Written with `"type": "peck"`.

`id`, `start`, `duration`, `intensity` as in every action (see `Action.move`; `intensity` 1, 0 to 2, times), and:
- **times** integer `= 3`, 1 to 50 [number]: number of repetitions

## Action.fly

Through the air to `to`. `height` is how far above the ground it ends, and 0 lands.

Written with `"type": "fly"`.

`id`, `start`, `duration`, `intensity` as in every action (see `Action.move`; `intensity` 1, 0 to 2, times), and:
- **to**! number, -1e6 to 1e6 [px]: the x to fly to
- **height** number `= 0.0`, 0 to 100000 [px]: above the ground at the end; 0 lands
- **glide** true/false `= false` [yes/no]: wings held out
- **face** left right [left, right]: facing direction during the action

## Action.dash

Written with `"type": "dash"`.

`id`, `start`, `duration`, `intensity` as in every action (see `Action.move`; `intensity` 1, 0 to 2, times), and:
- **to**! number, -1e6 to 1e6 [px]: the x to rush to
- **face** left right [left, right]: facing direction during the action

## Action.jump

`height` is the rise in pixels.

Written with `"type": "jump"`.

`id`, `start`, `duration`, `intensity` as in every action (see `Action.move`; `intensity` 1, 0 to 2, times), and:
- **to_x** number, -1e6 to 1e6 [px]: where it lands
- **to_y** number, -1e6 to 1e6 [px]: the ground there
- **height** number, 0 to 100000 [px]: how high the hips go
- **air** tuck arch reach flip [word]: what the body does in the air
- **face** left right [left, right]: facing direction during the action

## Action.idle

Written with `"type": "idle"`.

`id`, `start`, `duration`, `intensity` as in every action (see `Action.move`; `intensity` 1, 0 to 2, times).

## Action.land

Written with `"type": "land"`.

`id`, `start`, `duration`, `intensity` as in every action (see `Action.move`; `intensity` 1, 0 to 2, times), and:
- **stop** integer `= 0`, 0 to 240 [ticks]: hit-stop: how long the actor freezes as the blow lands
- **stops** [text] [names]: actors that freeze with it

## Action.crouch

Written with `"type": "crouch"`.

`id`, `start`, `duration`, `intensity` as in every action (see `Action.move`; `intensity` 1, 0 to 2, times).

## Action.draw

Written with `"type": "draw"`.

`id`, `start`, `duration`, `intensity` as in every action (see `Action.move`; `intensity` 1, 0 to 2, times).

## Action.sheathe

Written with `"type": "sheathe"`.

`id`, `start`, `duration`, `intensity` as in every action (see `Action.move`; `intensity` 1, 0 to 2, times).

## Action.slash

Written with `"type": "slash"`.

`id`, `start`, `duration`, `intensity` as in every action (see `Action.move`; `intensity` 1, 0 to 2, times), and:
- **stop** integer `= 0`, 0 to 240 [ticks]: hit-stop: how long the actor freezes as the blow lands
- **stops** [text] [names]: actors that freeze with it
- **direction** down up across [word]: the way of the blade
- **hand** f b [f, b]: The front or the back one of a pair.
- **heavy** true/false `= false` [yes/no]: a longer swing and a later contact

## Action.thrust

Written with `"type": "thrust"`.

`id`, `start`, `duration`, `intensity` as in every action (see `Action.move`; `intensity` 1, 0 to 2, times), and:
- **stop** integer `= 0`, 0 to 240 [ticks]: hit-stop: how long the actor freezes as the blow lands
- **stops** [text] [names]: actors that freeze with it
- **hand** f b [f, b]: The front or the back one of a pair.

## Action.block

Written with `"type": "block"`.

`id`, `start`, `duration`, `intensity` as in every action (see `Action.move`; `intensity` 1, 0 to 2, times).

## Action.punch

Written with `"type": "punch"`.

`id`, `start`, `duration`, `intensity` as in every action (see `Action.move`; `intensity` 1, 0 to 2, times), and:
- **stop** integer `= 0`, 0 to 240 [ticks]: hit-stop: how long the actor freezes as the blow lands
- **stops** [text] [names]: actors that freeze with it
- **hand** f b [f, b]: The front or the back one of a pair.

## Action.kick

Written with `"type": "kick"`.

`id`, `start`, `duration`, `intensity` as in every action (see `Action.move`; `intensity` 1, 0 to 2, times), and:
- **stop** integer `= 0`, 0 to 240 [ticks]: hit-stop: how long the actor freezes as the blow lands
- **stops** [text] [names]: actors that freeze with it
- **foot** f b [f, b]: The front or the back one of a pair.
- **low** true/false `= false`: At something on the ground, such as a ball.

## Action.slam

Written with `"type": "slam"`.

`id`, `start`, `duration`, `intensity` as in every action (see `Action.move`; `intensity` 1, 0 to 2, times), and:
- **stop** integer `= 0`, 0 to 240 [ticks]: hit-stop: how long the actor freezes as the blow lands
- **stops** [text] [names]: actors that freeze with it

## Action.hit

Written with `"type": "hit"`.

`id`, `start`, `duration`, `intensity` as in every action (see `Action.move`; `intensity` 1, 0 to 2, times), and:
- **from** front back [word]: where the blow comes from
- **force** number `= 1.0`, 0 to 2 [times]: how far it throws the body

## Action.wave

Written with `"type": "wave"`.

`id`, `start`, `duration`, `intensity` as in every action (see `Action.move`; `intensity` 1, 0 to 2, times), and:
- **hand** f b [f, b]: The front or the back one of a pair.

## Action.nod

Written with `"type": "nod"`.

`id`, `start`, `duration`, `intensity` as in every action (see `Action.move`; `intensity` 1, 0 to 2, times).

## Action.shake_head

Written with `"type": "shake_head"`.

`id`, `start`, `duration`, `intensity` as in every action (see `Action.move`; `intensity` 1, 0 to 2, times).

## Action.point

Written with `"type": "point"`.

`id`, `start`, `duration`, `intensity` as in every action (see `Action.move`; `intensity` 1, 0 to 2, times), and:
- **hand** f b [f, b]: The front or the back one of a pair.
- **at** Aim [share]: An actor's head, or `x, y` on the canvas.

## Action.look

Written with `"type": "look"`.

`id`, `start`, `duration`, `intensity` as in every action (see `Action.move`; `intensity` 1, 0 to 2, times), and:
- **at**! Aim [share]: An actor's head, or `x, y` on the canvas.

## Action.reach

A hand goes to a place and stays there for as long as the action lasts: a handle, a lamp, somebody's hair. The body does what that takes: it leans, bends its knees or steps nearer. `busy` keeps the hand at work there, and `take` brings a thing along. Its `contact` is the tick at which the hand arrives.

Written with `"type": "reach"`.

`id`, `start`, `duration`, `intensity` as in every action (see `Action.move`; `intensity` 1, 0 to 2, times), and:
- **hand** f b [f, b]: The front or the back one of a pair.
- **at** Aim [share]: With `give` it is the hand of that actor.
- **busy** true/false `= false` [yes/no]: the hand works there for as long as the action lasts
- **take** true/false `= false` [yes/no]: the hand brings the thing along
- **give** text: The actor who gets what this hand holds: both reach out, and the thing changes hands at the `contact`.

## Action.stare

Stops and looks at us, for as long as it lasts: the look of somebody who is found out, or who has understood.

Written with `"type": "stare"`.

`id`, `start`, `duration`, `intensity` as in every action (see `Action.move`; `intensity` 1, 0 to 2, times).

## Action.hang

Leaps to an edge, catches it with both hands and hangs there. `at` is the edge itself. `slip` lets one hand slide off and catch it again. Its `contact` is the catch, and it hangs until `climb` or another action.

Written with `"type": "hang"`.

`id`, `start`, `duration`, `intensity` as in every action (see `Action.move`; `intensity` 1, 0 to 2, times), and:
- **at**! Aim [share]: An actor's head, or `x, y` on the canvas.
- **slip** true/false `= false` [yes/no]: one hand slides off and catches the edge again

## Action.climb

Pulls itself up over the edge that it hangs on, and stands on top. Its `contact` is the first foot on top.

Written with `"type": "climb"`.

`id`, `start`, `duration`, `intensity` as in every action (see `Action.move`; `intensity` 1, 0 to 2, times).

## Action.read

Holds what is in the front hand before the chest with both hands, and reads it.

Written with `"type": "read"`.

`id`, `start`, `duration`, `intensity` as in every action (see `Action.move`; `intensity` 1, 0 to 2, times).

## Action.shrug

Written with `"type": "shrug"`.

`id`, `start`, `duration`, `intensity` as in every action (see `Action.move`; `intensity` 1, 0 to 2, times).

## Action.beckon

Written with `"type": "beckon"`.

`id`, `start`, `duration`, `intensity` as in every action (see `Action.move`; `intensity` 1, 0 to 2, times), and:
- **hand** f b [f, b]: The front or the back one of a pair.

## Action.stop

Written with `"type": "stop"`.

`id`, `start`, `duration`, `intensity` as in every action (see `Action.move`; `intensity` 1, 0 to 2, times).

## Action.clap

Written with `"type": "clap"`.

`id`, `start`, `duration`, `intensity` as in every action (see `Action.move`; `intensity` 1, 0 to 2, times).

## Action.think

Written with `"type": "think"`.

`id`, `start`, `duration`, `intensity` as in every action (see `Action.move`; `intensity` 1, 0 to 2, times).

## Action.facepalm

Written with `"type": "facepalm"`.

`id`, `start`, `duration`, `intensity` as in every action (see `Action.move`; `intensity` 1, 0 to 2, times).

## Action.bow

Written with `"type": "bow"`.

`id`, `start`, `duration`, `intensity` as in every action (see `Action.move`; `intensity` 1, 0 to 2, times).

## Action.salute

Written with `"type": "salute"`.

`id`, `start`, `duration`, `intensity` as in every action (see `Action.move`; `intensity` 1, 0 to 2, times).

## Action.cheer

Written with `"type": "cheer"`.

`id`, `start`, `duration`, `intensity` as in every action (see `Action.move`; `intensity` 1, 0 to 2, times).

## Action.present

Written with `"type": "present"`.

`id`, `start`, `duration`, `intensity` as in every action (see `Action.move`; `intensity` 1, 0 to 2, times).

## Action.count

Shows the numbers from 1 to `n` on the fingers of one hand.

Written with `"type": "count"`.

`id`, `start`, `duration`, `intensity` as in every action (see `Action.move`; `intensity` 1, 0 to 2, times), and:
- **n** integer `= 3`, 1 to 5 [1 to 5]: fingers

## Action.talk

Hands, head and mouth in the rhythm of speech, for `duration` ticks.

Written with `"type": "talk"`.

`id`, `start`, `duration`, `intensity` as in every action (see `Action.move`; `intensity` 1, 0 to 2, times).

## Action.cross_arms

Written with `"type": "cross_arms"`.

`id`, `start`, `duration`, `intensity` as in every action (see `Action.move`; `intensity` 1, 0 to 2, times).

## Action.hands_on_hips

Written with `"type": "hands_on_hips"`.

`id`, `start`, `duration`, `intensity` as in every action (see `Action.move`; `intensity` 1, 0 to 2, times).

## Action.pray

Written with `"type": "pray"`.

`id`, `start`, `duration`, `intensity` as in every action (see `Action.move`; `intensity` 1, 0 to 2, times).

## Action.plead

Written with `"type": "plead"`.

`id`, `start`, `duration`, `intensity` as in every action (see `Action.move`; `intensity` 1, 0 to 2, times).

## Action.laugh

Written with `"type": "laugh"`.

`id`, `start`, `duration`, `intensity` as in every action (see `Action.move`; `intensity` 1, 0 to 2, times).

## Action.cry

Written with `"type": "cry"`.

`id`, `start`, `duration`, `intensity` as in every action (see `Action.move`; `intensity` 1, 0 to 2, times).

## Action.gasp

Written with `"type": "gasp"`.

`id`, `start`, `duration`, `intensity` as in every action (see `Action.move`; `intensity` 1, 0 to 2, times).

## Action.tremble

Written with `"type": "tremble"`.

`id`, `start`, `duration`, `intensity` as in every action (see `Action.move`; `intensity` 1, 0 to 2, times).

## Action.sit

Sits on something half a leg high behind it, and stays there. The next move or whole-body action gets up.

Written with `"type": "sit"`.

`id`, `start`, `duration`, `intensity` as in every action (see `Action.move`; `intensity` 1, 0 to 2, times).

## Action.kneel

Written with `"type": "kneel"`.

`id`, `start`, `duration`, `intensity` as in every action (see `Action.move`; `intensity` 1, 0 to 2, times).

## Action.lean

Against a wall behind, or with a hand on the place `on`.

Written with `"type": "lean"`.

`id`, `start`, `duration`, `intensity` as in every action (see `Action.move`; `intensity` 1, 0 to 2, times), and:
- **on** Aim: An actor's head, or `x, y` on the canvas.

## Action.type

Written with `"type": "type"`.

`id`, `start`, `duration`, `intensity` as in every action (see `Action.move`; `intensity` 1, 0 to 2, times).

## Action.phone

Written with `"type": "phone"`.

`id`, `start`, `duration`, `intensity` as in every action (see `Action.move`; `intensity` 1, 0 to 2, times).

## Action.carry

Written with `"type": "carry"`.

`id`, `start`, `duration`, `intensity` as in every action (see `Action.move`; `intensity` 1, 0 to 2, times).

## Action.push

Written with `"type": "push"`.

`id`, `start`, `duration`, `intensity` as in every action (see `Action.move`; `intensity` 1, 0 to 2, times).

## Action.pull

Written with `"type": "pull"`.

`id`, `start`, `duration`, `intensity` as in every action (see `Action.move`; `intensity` 1, 0 to 2, times).

## Action.throw

Written with `"type": "throw"`.

`id`, `start`, `duration`, `intensity` as in every action (see `Action.move`; `intensity` 1, 0 to 2, times), and:
- **to** Aim: An actor's head, or `x, y` on the canvas.

## Action.catch

Written with `"type": "catch"`.

`id`, `start`, `duration`, `intensity` as in every action (see `Action.move`; `intensity` 1, 0 to 2, times).

## Action.drink

Written with `"type": "drink"`.

`id`, `start`, `duration`, `intensity` as in every action (see `Action.move`; `intensity` 1, 0 to 2, times).

## Action.pose

Goes into a pose of the library, such as "hero", and stays there.

Written with `"type": "pose"`.

`id`, `start`, `duration`, `intensity` as in every action (see `Action.move`; `intensity` 1, 0 to 2, times), and:
- **name**! text [word]: a pose of the library, without `@`
- **mirror** true/false `= false` [yes/no]: swaps the sides

## Action.fall

`thrown` is how many pixels a blow carries it back through the air before it lies.

Written with `"type": "fall"`.

`id`, `start`, `duration`, `intensity` as in every action (see `Action.move`; `intensity` 1, 0 to 2, times), and:
- **thrown** number `= 0.0` [px]: flies back so far before it lies

## Action.get_up

Written with `"type": "get_up"`.

`id`, `start`, `duration`, `intensity` as in every action (see `Action.move`; `intensity` 1, 0 to 2, times).

## Action.freeze

Stops the actor for `duration` ticks. Everything after it on this actor comes that much later.

Written with `"type": "freeze"`.

`id`, `start`, `duration`, `intensity` as in every action (see `Action.move`; `intensity` 1, 0 to 2, times).

## Ground

The ground is at `y` where the actor is at `x`.

- **x**! number, -1e6 to 1e6 [px]: place across
- **y**! number, -1e6 to 1e6 [px]: height of the ground there

## Play

- **clip**! text [name]: a clip of the rig, or a motion
- **start** tick `= 0`, 0 to 1e6 [tick]: start time; accepts a beat or a moment
- **speed** number `= 1.0`, -1000 to 1000 [times]: 2 is twice as fast
- **mode** once loop hold [word]: `hold` stays on the last tick
- **weight** number `= 1.0`, 0 to 1 [share]: weight
- **fade_in** number `= 0.0`, 0 to 100000 [ticks]: fade-in time
- **fade_out** number `= 0.0`, 0 to 100000 [ticks]: fade-out time
- **duration** tick, 1 to 1e6 [ticks]: Ticks after `start` at which the entry stops. Without it a loop or hold never ends.

## Contact

Pins the end of an ik chain to a place for a while, whatever the keys say. With an actor in the target, `x, y` run along and across that bone or point, and the place moves with it. Without a target the end stays where it is on the canvas at `start`.

- **ik**! text [name]: the limb: `hand_l`, `hand_r`, `foot_l`, `foot_r`
- **start**! tick, 0 to 1e6 [tick]: start time; accepts a beat or a moment
- **duration**! tick, 1 to 1e6 [ticks]: how long it lasts
- **target** Target: A place: a bone tip or point of an actor, moved by `x, y`; or `x, y` on the canvas.
- **fade_in** number `= 2.0`, 0 to 100000 [ticks]: Ticks to reach the target. Without a target there is no way to go.
- **fade_out** number `= 2.0`, 0 to 100000 [ticks]: fade-out time
- **rotation** true/false `= true` [deg]: Hold the turn that the chain's foot has at `start`, counted from the target.

## Camera

- **shots** [Shot]: Cuts. While a shot runs, `keys` and `follow` do nothing; `motion` still shakes it.
- **keys** [CameraKey]: one long move
- **follow** [Follow]: goes along with actors
- **motion** [Motion]: shakes

## CameraKey

- **t**! tick, 0 to 1e6 [tick]: time of the key
- **ease** linear hold in out inout auto pivot bezier back back_in back_inout elastic elastic_in elastic_inout bounce bounce_in bounce_inout spring spring_in spring_inout expo expo_in expo_inout [word]: easing up to the next key of the same property
- **curve** [number] [4 numbers]: for `bezier`: x1, y1, x2, y2
- **turn** shortest exact [word]: `exact` turns by the numbers
- **x** number, -1e6 to 1e6 [px]: the place in the middle of the frame
- **y** number, -1e6 to 1e6 [px]: the place in the middle of the frame
- **zoom** number, 0.01 to 1000 [times]: 2 shows half as much
- **angle** number, -1e6 to 1e6 [deg]: turn of the frame

## Follow

- **targets**! [FollowTarget]: actors to follow, with weights
- **start** tick `= 0`, 0 to 1e6 [tick]: start time; accepts a beat or a moment
- **duration**! tick, 1 to 1e6 [ticks]: how long it lasts
- **strength** number `= 1.0`, 0 to 1 [share]: strength of the follow
- **follow_x** number `= 1.0`, 0 to 1 [share]: how strongly it follows horizontally
- **follow_y** number `= 1.0`, 0 to 1 [share]: how strongly it follows vertically
- **offset_x** number `= 0.0`, -10000 to 10000 [px]: puts them beside the middle
- **offset_y** number `= 0.0`, -10000 to 10000 [px]: puts them above or below the middle
- **lag** number `= 10.0`, 0 to 500 [ticks]: how far it trails behind
- **dead_zone** number `= 0.0`, 0 to 0.95 [share]: of the frame in which they move without the camera
- **look_ahead** number `= 0.0`, 0 to 240 [ticks]: how far it looks into the future
- **zoom_fit** number `= 0.0`, 0 to 1 [share]: how much it zooms so that all fit
- **padding** number `= 0.15`, 0 to 0.48 [share]: of the frame left free around them
- **max_zoom** number `= 2.5`, 1 to 50 [times]: the closest that `zoom_fit` goes
- **fade_in** number, 0 to 100000 [ticks]: 8 ticks, or none for a follow that starts at tick 0 without a camera key of `x` or `y` there: nothing comes before it.
- **fade_out** number, 0 to 100000 [ticks]: 8 ticks, or the whole of an opening follow that is shorter, which so still starts on its target.

## FollowTarget

- **actor**! text [name]: an actor
- **weight** number `= 1.0`, 0 to 1 [share]: weight

## Motion

A camera shake. An absent number takes the default of its `type`.

- **type**! shake handheld wobble impact pulse [word]: which shake
- **start** tick `= 0`, 0 to 1e6 [tick]: start time; accepts a beat or a moment
- **duration** tick, 1 to 1e6 [ticks]: how long it lasts; without it 14 for an impact, 30 for the others
- **strength** number, 0 to 3 [times]: of all of it; without it 1
- **move_x** number, 0 to 5000 [px]: how far across; without it, by type: shake 14, handheld 4, wobble 6, impact 22, pulse 0
- **move_y** number, 0 to 5000 [px]: how far up and down; without it, by type: shake 10, handheld 3, wobble 3, impact 16, pulse 0
- **roll** number, 0 to 180 [deg]: how far it tilts; without it, by type: shake 0.8, handheld 0.25, wobble 1.6, impact 1.2, pulse 0
- **zoom** number, -0.9 to 5 [share]: how far it pushes in; without it, by type: shake 0, handheld 0, wobble 0, impact 0.05, pulse 0.1
- **frequency** number, 0.01 to 120 [per s]: how fast; without it, by type: shake 9, handheld 0.6, wobble 1.2, impact 7, pulse 9
- **roughness** number, 0 to 1 [share]: 0 is smooth, 1 is nervous; without it 0.5
- **direction** number, -1e6 to 1e6 [deg]: the way of an impact; without it 0
- **recovery** number, 0 to 30 [number]: how fast an impact dies down; without it 4, and more is faster
- **phase** number, -1e6 to 1e6 [deg]: where in its cycle it begins; without it 0
- **fade_in** number, 0 to 100000 [ticks]: time to come in; without it, by type: shake 3, handheld 3, wobble 3, impact 0, pulse 0
- **fade_out** number, 0 to 100000 [ticks]: time to go; without it, by type: shake 5, handheld 5, wobble 5, impact 0, pulse 0
- **seed** integer `= 1`, 0 to 2147483647 [number]: a different number gives a different random result

## ShotEnd

Where a shot ends. What is absent stays as the shot began.

- **x** number, -1e6 to 1e6 [px]: the middle of the frame at the end
- **y** number, -1e6 to 1e6 [px]: the middle of the frame at the end
- **zoom** number, 0.01 to 1000 [times]: at the end
- **angle** number, -1e6 to 1e6 [deg]: at the end

## ShotTrack

Keeps a bone tip, a point or the root of an actor, moved by `x, y` in the world, at the centre.

- **actor**! text [name]: an actor
- **framing** Framing: Fit to the compiled artwork, once the actor's rig and images have been resolved.
- **bone** text [name]: a bone of the rig
- **point** text [name]: a `point` part of that actor
- **x** number `= 0.0`, -1e6 to 1e6 [px]: puts it beside the middle
- **y** number `= 0.0`, -1e6 to 1e6 [px]: puts it above or below the middle
- **lag** number `= 0.0`, 0 to 240 [ticks]: Ticks that the camera trails behind. A shot starts without it.
- **settle** number `= 0.0`, 0 to 10000: Ticks in which the camera comes from the shot's own `x, y` to what it tracks, and in which it goes back.
- **release** number `= 0.0`, 0 to 10000 [ticks]: the way back at the end of the shot
- **with** text: Another actor to keep in the frame. The camera then looks at the middle between the two, and draws back when the way between them is over `room` of the frame's width.
- **room** number `= 0.62`, 0.05 to 1 [share]: of the frame's width that two may fill

## Framing

- **kind**! close medium wide two: How much of the actor fills the picture.
- **auto_zoom** true/false `= true`: Fit the zoom to the height of the artwork at the cut.
- **limit** number `= 12.0`: Upper bound when there is a second subject in the foreground.
- **cast_height** number `= 0.0`: A cast member's known height in a shot with a custom rig.

## Shot

A hard cut at `start`. The shot runs until the next one, or to the end of the scene.

- **start**! tick, 0 to 1e6 [tick]: start time; accepts a beat or a moment
- **x** number, -1e6 to 1e6 [px]: The world point at the centre of the frame. Without it, the centre of the canvas.
- **y** number, -1e6 to 1e6 [px]: vertical position, downwards
- **zoom** number `= 1.0`, 0.01 to 1000 [times]: 1 shows the whole canvas
- **angle** number `= 0.0`, -1e6 to 1e6 [deg]: turn of the frame
- **to** ShotEnd: Where a shot ends. What is absent stays as the shot began.
- **ease** linear hold in out inout auto pivot bezier back back_in back_inout elastic elastic_in elastic_inout bounce bounce_in bounce_inout spring spring_in spring_inout expo expo_in expo_inout [word]: easing up to the next key of the same property
- **curve** [number] [4 numbers]: for `bezier`: x1, y1, x2, y2
- **duration** tick, 1 to 1e6 [ticks]: Ticks of the move to `to`, which is then held. Without it, the length of the shot.
- **track** ShotTrack: Keeps a bone tip, a point or the root of an actor, moved by `x, y` in the world, at the centre.
- **handheld** number `= 0.0`, 0 to 10: The strength of a hand-held sway through the shot.

## Wind

What blows on every spring, in pixels per square tick. `x, y` hold until the first key.

- **x** number `= 0.0`, -100 to 100 [px/tick²]: to the right
- **y** number `= 0.0`, -100 to 100 [px/tick²]: down
- **gust** number `= 0.3`, 0 to 1 [share]: How much it swells, drops and flutters. 0 is a steady wind.
- **seed** integer `= 1`, 0 to 2147483647 [number]: a different number gives a different random result
- **keys** [WindKey]: the keys, sorted by `t`

## WindKey

- **t**! tick, 0 to 1e6 [tick]: time of the key
- **ease** linear hold in out inout auto pivot bezier back back_in back_inout elastic elastic_in elastic_inout bounce bounce_in bounce_inout spring spring_in spring_inout expo expo_in expo_inout [word]: easing up to the next key of the same property
- **curve** [number] [4 numbers]: for `bezier`: x1, y1, x2, y2
- **x** number, -100 to 100 [px]: horizontal position, to the right
- **y** number, -100 to 100 [px]: vertical position, downwards

## Effect

- **id**! text [name]: unique name; other parts refer to it
- **start** tick `= 0`, 0 to 1e6 [tick]: start time; accepts a beat or a moment
- **duration**! tick, 1 to 1e6 [ticks]: how long it lasts
- **target**! Target: A place: a bone tip or point of an actor, moved by `x, y`; or `x, y` on the canvas.
- **layer**! text [name]: the layer it is drawn on
- **place** front behind [word]: before or behind its layer's actors
- **seed** integer `= 1`, 0 to 2147483647 [number]: a different number gives a different random result
- **time_scale** number `= 1.0`, 0.05 to 8: Particles run this many times as fast.
- **delay** number `= 0.0`, 0 to 10000 [ticks]: Ticks from `start` to the first particle.
- **step** integer `= 1`, 1 to 4: Particles move on every tick, on twos, on threes or on fours.
- **unique** true/false `= false`: Mixes the id and the actor into the seed, so that copies look different.
- **prefill** true/false `= false`: The effect is in full swing when it starts.
- **strength** number `= 1.0`, 0 to 1 [share]: How much of the effect shows, 0 to 1. A filter is mixed with the art that it was given.
- **fade_in** number `= 0.0`, 0 to 100000 [ticks]: Ticks to grow to `strength` after the start, and to shrink from it before the end.
- **fade_out** number `= 0.0`, 0 to 100000 [ticks]: fade-out time
- **kind**! EffectKind: the effect type

## Target

A place: a bone tip or point of an actor, moved by `x, y`; or `x, y` on the canvas.

- **actor** text [name]: an actor
- **bone** text [name]: a bone; the effect sits at its tip
- **point** text [name]: a `point` part of that actor
- **x** number `= 0.0`, -1e6 to 1e6 [px]: on the canvas, or along the bone
- **y** number `= 0.0`, -1e6 to 1e6 [px]: on the canvas, or across the bone

## EffectKind.explosion

Written with `"type": "explosion"`, and:

- **style** fireball cartoon electric dust [word]: style
- **color** text [colour]: `#rrggbb`, `#rrggbbaa`, or `$name` of the palette
- **size** number `= 1.0`, 0.1 to 8 [times]: of the whole burst
- **intensity** number `= 1.0`, 0 to 5 [times]: overall strength
- **density** number `= 1.0`, 0.05 to 6 [times]: amount of particles
- **debris** number `= 1.0`, 0 to 5 [times]: amount of pieces
- **smoke** number `= 1.0`, 0 to 5 [times]: amount of smoke
- **sparks** true/false `= true` [yes/no]: sparks
- **dust** true/false `= true` [yes/no]: dust
- **flash** true/false `= true` [yes/no]: the first flash
- **ring** true/false `= true` [yes/no]: the ring that runs out
- **fireball** true/false `= true` [yes/no]: its body

## EffectKind.aura

Written with `"type": "aura"`, and:

- **style** fire electric ice shadow [word]: style
- **color** text [colour]: `#rrggbb`, `#rrggbbaa`, or `$name` of the palette
- **size** number `= 1.0`, 0.1 to 5 [times]: of the flames
- **intensity** number `= 1.0`, 0 to 5 [times]: overall strength
- **density** number `= 1.0`, 0.05 to 6 [times]: amount of particles
- **turbulence** number `= 1.0`, 0 to 5 [times]: strength of the swirling
- **width** number `= 1.0`, 0.1 to 5 [times]: size of the pieces
- **height** number `= 1.0`, 0.1 to 5 [times]: how far they rise
- **flames** true/false `= true` [yes/no]: the flames
- **glow** true/false `= true` [yes/no]: the glow around the figure
- **trail** true/false `= true` [yes/no]: pieces stay behind when it moves
- **embers** true/false `= false` [yes/no]: small sparks
- **dust** true/false `= false` [yes/no]: dust at the feet

## EffectKind.beam

Written with `"type": "beam"`, and:

- **style** energy laser lightning [word]: style
- **color** text [colour]: `#rrggbb`, `#rrggbbaa`, or `$name` of the palette
- **width** number `= 18.0`, 0.5 to 400 [px]: width of the beam
- **charge** number `= 10.0`, 0 to 240 [ticks]: how long it gathers
- **travel** number `= 5.0`, 1 to 120 [ticks]: how long it takes to arrive
- **wobble** number `= 1.0`, 0 to 5 [times]: how much it wavers
- **sparks** number `= 1.0`, 0 to 6 [times]: sparks where it hits
- **arcs** integer `= 4`, 0 to 12 [number]: strands of `lightning`
- **aim**! Target: A place: a bone tip or point of an actor, moved by `x, y`; or `x, y` on the canvas.

## EffectKind.smoke

Written with `"type": "smoke"`, and:

- **style** soft cartoon dust [word]: style
- **color** text [colour]: `#rrggbb`, `#rrggbbaa`, or `$name` of the palette
- **amount** number `= 2.5`, 0 to 100 [per tick]: puffs
- **size** number, 1 to 600 [px]: a puff at birth
- **opacity** number, 0 to 1 [share]: 0 is invisible, 1 is opaque
- **rise** number `= 1.5`, -20 to 20 [px/tick]: how fast it goes up
- **direction** number `= -90.0`, -1e6 to 1e6 [deg]: -90 is up, 0 is right
- **wind** number `= 0.0`, -20 to 20 [px/tick]: drift across
- **life** number `= 52.0`, 2 to 600 [ticks]: of a puff
- **spread** number `= 18.0`, 0 to 360 [deg]: angle over which it scatters
- **growth** number `= 2.6`, 0.1 to 12 [times]: how much larger it ends
- **turbulence** number `= 1.0`, 0 to 5 [times]: strength of the swirling
- **count** number `= 0.0`, 0 to 100000 [number]: puffs at once at the start

## EffectKind.emitter

Written with `"type": "emitter"`, and:

- **emitters**! [Emitter]: one or more sources

## EffectKind.liquid

Drops, bodies and a surface that flow into each other. Everything counts from the target.

Written with `"type": "liquid"`, and:

- **emitters** [Emitter]: Their particles are the drops, as wide as `size`. Colours and looks do not count.
- **bones** number `= 0.0`, 0 to 1000 [px]: Liquid this thick around every bone of the target.
- **slots** [text] [names]: Slots of the target whose shapes are liquid.
- **surface** Surface: The top of a liquid at rest at `y`. With `to` it rises or falls there in `duration` ticks.
- **fill**! Paint [paint]: fill colour or gradient
- **smoothing** number `= 0.5`, 0 to 1 [share]: How far things reach for each other, 0 to 1.
- **threshold** number `= 1.0`, 0.1 to 3 [times]: Above 1 the liquid draws back, below 1 it swells.
- **rim** Rim: Light along the edge of a liquid that looks toward `angle`.

## EffectKind.echo

Earlier poses of the target actor, with all that hangs on it, drawn below it.

Written with `"type": "echo"`, and:

- **copies** integer `= 3`, 1 to 12 [number]: how many
- **every** tick `= 3`, 1 to 1e6 [ticks]: from copy to copy
- **tint** text [colour]: colour laid over the artwork; its alpha sets the strength
- **opacity** number `= 0.4`, 0 to 1 [share]: 0 is invisible, 1 is opaque
- **fade** true/false `= true` [yes/no]: later copies are weaker

## EffectKind.filter

Written with `"type": "filter"`, and:

- **filter**! Filter: the filter type

## Emitter

- **burst** number `= 0.0`, 0 to 100000 [number]: Particles born at once. Used when `rate` is 0.
- **rate** number `= 0.0`, 0 to 100000 [per tick]: Particles born per tick.
- **delay** number `= 0.0`, 0 to 100000 [ticks]: delay before the start
- **duration** number/text, 0 to 1e6 [ticks]: Ticks of emission for a `rate`. Without it, the length of the effect.
- **life** [number], 1 to 10000 [ticks]: `[min, max]` ticks.
- **speed** [number], -1000 to 1000 [px/tick]: `[min, max]` pixels per tick.
- **direction** number `= -90.0`, -1e6 to 1e6 [deg]: -90 is up, 0 is right
- **spread** number `= 360.0`, 0 to 360 [deg]: angle over which it scatters
- **gravity** number `= 0.0`, -1000 to 1000 [px/tick²]: downward acceleration
- **drag** number `= 0.0`, 0 to 1 [share]: speed lost per tick
- **size** [number], 0 to 10000 [px]: `[at birth, at death]` pixels.
- **colors** [text] [colours]: from birth to end
- **opacity** number `= 1.0`, 0 to 1 [share]: 0 is invisible, 1 is opaque
- **look** disc puff streak ring shard bolt spark smoke petal [word]: what a piece is
- **blend** normal add multiply screen overlay [word]: blend mode
- **turbulence** number `= 0.0`, -1000 to 1000 [times]: strength of the swirling
- **jitter** number `= 0.0`, 0 to 10000: Ticks over which a `burst` is born.
- **trail** true/false `= true`: Particles stay where they were born. Without it they go along with the target.
- **source** point bones [word]: one place, or all bones of the target
- **outline** text: a line around each piece
- **floor** number, -1e6 to 1e6 [px]: The y at which particles land and bounce, on the effect's layer.
- **bounce** number `= 0.3`, 0 to 1: The share of its speed that a particle keeps upwards at each landing.
- **friction** number `= 0.5`, 0 to 1: The share of its speed along the floor that it loses at each landing.
- **spin** [number], -360 to 360: `[min, max]` degrees per tick for shards and petals, until they rest.

## Filter.blur

`angle` is for `directional`. `center_x, center_y` are shares of the canvas, for `zoom` and `radial`.

Written with `"type": "blur"`, and:

- **radius** number `= 5.0`, 0 to 200 [px]: radius
- **mode** gaussian directional zoom radial [word]: mode
- **angle** number `= 0.0`, -1e6 to 1e6 [deg]: of a `directional` blur
- **center_x** number `= 0.5`, -2 to 3 [share]: of the canvas, for `zoom` and `radial`
- **center_y** number `= 0.5`, -2 to 3 [share]: of the canvas, for `zoom` and `radial`

## Filter.glow

`core_mix` moves the colour to `core_color` where the glow is strongest.

Written with `"type": "glow"`, and:

- **color** text `= "#8ab4ff"` [colour]: `#rrggbb`, `#rrggbbaa`, or `$name` of the palette
- **radius** number `= 14.0`, 0 to 200 [px]: radius
- **intensity** number `= 1.0`, 0 to 5 [times]: how bright
- **spread** number `= 0.0`, 0 to 100 [share]: how far it is full before it falls
- **falloff** number `= 1.0`, 0.1 to 8 [times]: how fast it falls
- **blend** normal add multiply screen overlay [word]: blend mode
- **mode** outer inner both [word]: mode
- **core_color** text `= "#ffffff"` [colour]: where it is strongest
- **core_mix** number `= 0.0`, 0 to 1 [share]: how much of `core_color`
- **source** color artwork [word]: Where a glow takes its colour from.

## Filter.shadow

Written with `"type": "shadow"`, and:

- **color** text `= "#000000"` [colour]: `#rrggbb`, `#rrggbbaa`, or `$name` of the palette
- **radius** number `= 10.0`, 0 to 200 [px]: radius
- **offset_x** number `= 5.0`, -500 to 500 [px]: to the right
- **offset_y** number `= 10.0`, -500 to 500 [px]: down
- **opacity** number `= 0.4`, 0 to 1 [share]: 0 is invisible, 1 is opaque
- **spread** number `= 0.0`, 0 to 100 [share]: how far it is full before it falls
- **mode** outer inner [word]: mode

## Filter.outline

`only` leaves out the art itself. `softness` blurs the line, in pixels.

Written with `"type": "outline"`, and:

- **color** text `= "#1c1822"` [colour]: `#rrggbb`, `#rrggbbaa`, or `$name` of the palette
- **width** number `= 4.0`, 0 to 100 [px]: width
- **opacity** number `= 1.0`, 0 to 1 [share]: 0 is invisible, 1 is opaque
- **mode** outside inside center [word]: mode
- **rounded** true/false `= true` [yes/no]: round corners
- **only** true/false `= false` [yes/no]: leaves out the art
- **softness** number `= 0.0`, 0 to 100 [px]: blurred edge

## Filter.tint

Written with `"type": "tint"`, and:

- **color** text `= "#8ab4ff"` [colour]: `#rrggbb`, `#rrggbbaa`, or `$name` of the palette
- **mix** number `= 0.6`, 0 to 1 [share]: how much
- **blend** normal multiply screen overlay color add threshold [word]: `color` keeps the brightness of the art. `threshold` gives its light places the colour and its dark ones the opposite.

## Trim

A window on a line, in shares of its length. `offset` moves it along, and over the end back to the start.

- **from** number `= 0.0`, 0 to 1 [share]: start of the visible part, as a share of the length
- **to** number `= 1.0`, 0 to 1 [share]: end of the visible part, as a share of the length
- **offset** number `= 0.0`, -1e6 to 1e6 [share]: shifts the visible part along the line
- **each** true/false `= false` [yes/no]: Every subpath at the same time, instead of one after the other.

## TrimPose

- **from** number, 0 to 1 [share]: start of the visible part, as a share of the length
- **to** number, 0 to 1 [share]: end of the visible part, as a share of the length
- **offset** number, -1e6 to 1e6 [share]: shifts the visible part along the line

## MorphPose

`at` runs from 0, the attachment that the slot shows, to 1, the attachment `to`. A new `to` starts at 0 again, from where the last one ended.

- **to** text [name]: the part to turn into
- **at** number, 0 to 1 [share]: position: 0 is the start, 1 the end

## Repeat

Copies of one thing, the first of which is the thing itself. Each is `x, y` farther than the one before it, turned by `rotation`, `scale` times as large and `opacity` times as strong.

- **count**! integer, 1 to 4096 [number]: total number, including the first
- **x** number `= 0.0`, -1e6 to 1e6 [px]: horizontal position, to the right
- **y** number `= 0.0`, -1e6 to 1e6 [px]: vertical position, downwards
- **rotation** number `= 0.0`, -1e6 to 1e6 [deg]: rotation, clockwise
- **radius** number `= 0.0`, -1e6 to 1e6 [px]: Pushes each copy out from the middle, the way it is turned. With `rotation` it makes a ring.
- **scale** number `= 1.0`, 0 to 1000 [times]: scale factor
- **opacity** number `= 1.0`, 0 to 1 [share]: 0 is invisible, 1 is opaque
- **rows** Rows: The rows of a grid. Each is as long as the `count` around it.
- **center** true/false `= false`: Lays the copies out around the place of the thing instead of from it on.
- **delay** number `= 0.0`, 0 to 100000 [ticks]: Ticks that each copy trails the one before it.
- **order** forward backward center random [word]: The order in which things that are alike take their turns.
- **seed** integer `= 1`, 0 to 2147483647 [number]: a different number gives a different random result

## Rows

The rows of a grid. Each is as long as the `count` around it.

- **count**! integer, 1 to 4096 [number]: total number, including the first
- **x** number `= 0.0`, -1e6 to 1e6 [px]: horizontal position, to the right
- **y** number `= 0.0`, -1e6 to 1e6 [px]: vertical position, downwards
- **delay** number `= 0.0`, 0 to 100000 [ticks]: delay before the start

## Matte

Shows a thing only where another of its kind is: a slot of the same rig, an actor or a layer. The other is not drawn by itself.

- **by**! text [name]: the shape that it is visible through
- **mode** alpha luma invert [word]: What counts of a matte: its shape, its brightness, or where it is not.

## TextSpan

A style for part of a text: every place that says `match`, or the characters from `from` up to `to`.

- **match** text [text]: the words that it changes
- **from** integer [number]: first character
- **to** integer [number]: the character after the last
- **fill** Paint [paint]: fill colour or gradient
- **stroke** Paint [paint]: outline colour or gradient
- **asset** text [name]: Another font, such as a heavier one.
- **scale** number `= 1.0`, 0.01 to 100 [times]: scale factor

## Animate

Text that comes in and goes out piece by piece. Nothing shows before `start`, nor from `end` on.

- **by** char word line [word]: animate by character, word or line
- **start** tick `= 0`, 0 to 1e6 [tick]: start time; accepts a beat or a moment
- **end** tick, 0 to 1e6 [tick]: The tick at which the last piece is gone.
- **in** TextIn: entrance animation
- **out** TextOut: exit animation
- **mask** true/false `= false`: Cuts each line at its own height, so that pieces rise from behind an edge.
- **seed** integer `= 1`, 0 to 2147483647 [number]: a different number gives a different random result

## TextIn

- **from** Away: How far a piece of text is from its place. It turns and grows about its own middle.
- **ease** linear hold in out inout auto pivot bezier back back_in back_inout elastic elastic_in elastic_inout bounce bounce_in bounce_inout spring spring_in spring_inout expo expo_in expo_inout [word]: how it lands; `expo` is usual
- **curve** [number] [4 numbers]: for `bezier`: x1, y1, x2, y2
- **each** number `= 2.0`, 0 to 10000 [ticks]: Ticks between one piece and the next.
- **duration** tick `= 12`, 1 to 1e6 [ticks]: Ticks that each piece takes.
- **order** forward backward center random [word]: The order in which things that are alike take their turns.

## TextOut

- **to** Away: How far a piece of text is from its place. It turns and grows about its own middle.
- **ease** linear hold in out inout auto pivot bezier back back_in back_inout elastic elastic_in elastic_inout bounce bounce_in bounce_inout spring spring_in spring_inout expo expo_in expo_inout [word]: how it leaves; `expo_in` is usual
- **curve** [number] [4 numbers]: for `bezier`: x1, y1, x2, y2
- **each** number `= 1.0`, 0 to 10000 [ticks]: delay between one piece and the next
- **duration** tick `= 10`, 1 to 1e6 [ticks]: how long it lasts
- **order** forward backward center random [word]: The order in which things that are alike take their turns.

## Away

How far a piece of text is from its place. It turns and grows about its own middle.

- **x** number `= 0.0`, -1e6 to 1e6 [px]: how far off it starts or ends
- **y** number `= 0.0`, -1e6 to 1e6 [px]: how far off it starts or ends
- **rotation** number `= 0.0`, -1e6 to 1e6 [deg]: rotation, clockwise
- **scale** number `= 1.0`, 0 to 1000 [times]: scale factor
- **opacity** number `= 0.0`, 0 to 1 [share]: 0 is invisible, 1 is opaque
- **blur** number `= 0.0`, 0 to 128 [px]: blurred while away

## Count

A number that runs from `from` to `to`, in place of `text`. Its digits are all equally wide.

- **from** number `= 0.0` [number]: the first number
- **to**! number [number]: the last number
- **decimals** integer `= 0`, 0 to 6 [number]: digits after the point
- **prefix** text `= ""` [text]: before the number
- **suffix** text `= ""` [text]: after the number
- **group** text `= ""` [text]: What stands between thousands, such as ",".
- **start** tick `= 0`, 0 to 1e6 [tick]: start time; accepts a beat or a moment
- **duration** tick `= 24`, 1 to 1e6 [ticks]: how long it lasts
- **ease** linear hold in out inout auto pivot bezier back back_in back_inout elastic elastic_in elastic_inout bounce bounce_in bounce_inout spring spring_in spring_inout expo expo_in expo_inout [word]: easing up to the next key of the same property
- **curve** [number] [4 numbers]: for `bezier`: x1, y1, x2, y2

## TypeOn

Text that is typed, one character after the other.

- **start** tick `= 0`, 0 to 1e6 [tick]: start time; accepts a beat or a moment
- **each** number `= 2.0`, 0 to 10000 [ticks]: Ticks for each character.
- **caret** true/false `= true` [yes/no]: whether there is one
- **color** text [colour]: The colour of the caret. Without it, the colour of the text.
- **blink** number `= 12.0`, 0 to 10000 [ticks]: Ticks between two blinks once the text is there. 0 keeps the caret on.

## Form.box

Written with `"type": "box"`, and:

- **width**! number, 0 to 100000 [px]: width
- **height**! number, 0 to 100000 [px]: height
- **depth**! number, 0 to 100000 [px]: depth

## Form.prism

A path or a text, pushed out of its plane. A text stands around the middle.

Written with `"type": "prism"`, and:

- **d** text [SVG path]: its front
- **text** text [text]: its front as letters
- **asset** text [name]: an entry of `assets`
- **size** number `= 100.0`, 0.1 to 10000 [px]: size
- **depth**! number, 0 to 100000 [px]: depth

## Form.cylinder

Its axis is y, as for all that is round.

Written with `"type": "cylinder"`, and:

- **radius**! number, 0 to 100000 [px]: radius
- **height**! number, 0 to 100000 [px]: along its axis
- **sides** integer `= 48`, 3 to 128 [number]: number of sides; more is rounder

## Form.sphere

Written with `"type": "sphere"`, and:

- **radius**! number, 0 to 100000 [px]: radius
- **sides** integer `= 48`, 3 to 128 [number]: number of sides; more is rounder

## Form.lathe

A line of points `[distance from the axis, y]`, turned about the axis.

Written with `"type": "lathe"`, and:

- **profile**! [[number]] [px]: pairs of distance from the axis and y
- **sides** integer `= 48`, 3 to 128 [number]: number of sides; more is rounder

## Form.mesh

Points `[x, y, z]`, and faces of point numbers that run clockwise as seen from outside.

Written with `"type": "mesh"`, and:

- **vertices**! [[number]] [px]: x, y, z
- **faces**! [[integer]] [numbers]: corners, clockwise from outside

## SolidEdge

- **color**! text [colour]: `#rrggbb`, `#rrggbbaa`, or `$name` of the palette
- **width** number `= 2.0`, 0 to 100000 [px]: width

## Light

The light on every solid. At 0, 0 it comes from the viewer; `yaw` moves it to the right and `pitch` up.

- **yaw** number `= -30.0`, -1e6 to 1e6 [deg]: to the right
- **pitch** number `= 35.0`, -1e6 to 1e6 [deg]: up
- **color** text [colour]: White when left out, or the colour that a look has for its light.
- **ambient** number `= 0.5`, 0 to 1 [share]: What a face that sees nothing of the light still has.

## Surface

The top of a liquid at rest at `y`. With `to` it rises or falls there in `duration` ticks.

- **y**! number, -1e6 to 1e6 [px]: its level at first, under the target
- **to** number, -1e6 to 1e6 [px]: its level at last
- **duration** tick, 1 to 1e6 [ticks]: Without it, the length of the effect.
- **ease** linear hold in out inout auto pivot bezier back back_in back_inout elastic elastic_in elastic_inout bounce bounce_in bounce_inout spring spring_in spring_inout expo expo_in expo_inout [word]: easing up to the next key of the same property
- **curve** [number] [4 numbers]: for `bezier`: x1, y1, x2, y2
- **left** number `= -100000.0`, -1e6 to 1e6 [px]: where it begins
- **right** number `= 100000.0`, -1e6 to 1e6 [px]: where it ends
- **depth** number `= 100000.0`, 0 to 100000 [px]: From `y` down to its floor.
- **waves** [Wave]: waves that add up
- **splashes** [Splash]: something falls in

## Wave

`length` pixels from crest to crest, moving `speed` pixels a tick.

- **height**! number, -10000 to 10000 [px]: from the middle to the crest
- **length** number `= 300.0`, 4 to 100000 [px]: from crest to crest
- **speed** number `= 3.0`, -1000 to 1000 [px/tick]: to the right
- **phase** number `= 0.0`, -1e6 to 1e6 [deg]: starting point in the cycle

## Splash

Something falls in at `x` at tick `t`, `strength` pixels deep. Its rings run off at `speed`.

- **t**! tick, 0 to 1e6 [tick]: time of the key
- **x** number `= 0.0`, -1e6 to 1e6 [px]: where
- **strength** number `= 60.0`, -10000 to 10000 [px]: how high
- **length** number `= 160.0`, 4 to 100000 [px]: from crest to crest
- **speed** number `= 9.0`, 0 to 1000 [px/tick]: how fast it runs out

## Rim

Light along the edge of a liquid that looks toward `angle`.

- **color** text `= "#ffffff"` [colour]: `#rrggbb`, `#rrggbbaa`, or `$name` of the palette
- **width** number `= 6.0`, 0 to 1000 [px]: width
- **angle** number `= -110.0`, -1e6 to 1e6 [deg]: the side that is lit

## Audio

- **volume** number `= 1.0`, 0 to 16 [times]: The whole mix is brought to about -14 LUFS and then multiplied by this.
- **room** number `= 0.5`, 0 to 1 [share]: How much of the hall is heard. 0 is outdoors.
- **tracks** [AudioTrack]: files
- **sounds** [Sound]: sounds made by `bm`
- **music** Music: A score, composed from a mood or written out in `notes`.
- **auto** true/false `= false` [yes/no]: Adds sounds for footfalls, fast swings, impacts, effects, wind and texts that appear.
- **auto_volume** number `= 1.0`, 0 to 16 [times]: of the sounds of `auto`

## AudioTrack

An audio file on the timeline.

- **id**! text [name]: unique name; other parts refer to it
- **asset**! text [name]: an entry of `assets`
- **start** tick `= 0`, 0 to 1e6 [tick]: start time; accepts a beat or a moment
- **offset** number `= 0.0`, 0 to 100000 [ticks]: Ticks to skip at the beginning of the file.
- **duration** tick, 1 to 1e6 [ticks]: Without it the track runs to the end of the file, or of the scene when it loops.
- **volume** number `= 1.0`, 0 to 16 [times]: volume; 1 is the original level
- **pan** number `= 0.0`, -1 to 1 [-1 to 1]: -1 is left and 1 is right.
- **fade_in** number `= 0.0`, 0 to 100000 [ticks]: fade-in time
- **fade_out** number `= 0.0`, 0 to 100000 [ticks]: fade-out time
- **loop** true/false `= false` [yes/no]: Starts again from `offset` at the end of the file.
- **duck** Duck: Makes one sound quieter while another is heard.
- **keys** [TrackKey]: the keys, sorted by `t`

## TrackKey

- **t**! tick, 0 to 1e6 [tick]: time of the key
- **ease** linear hold in out inout auto pivot bezier back back_in back_inout elastic elastic_in elastic_inout bounce bounce_in bounce_inout spring spring_in spring_inout expo expo_in expo_inout [word]: easing up to the next key of the same property
- **curve** [number] [4 numbers]: for `bezier`: x1, y1, x2, y2
- **volume** number, 0 to 16 [times]: volume; 1 is the original level
- **pan** number, -1 to 1 [-1 to 1]: stereo position, left to right

## Duck

Makes one sound quieter while another is heard.

- **under**! text [name]: A track id, or `lines` for everything that is spoken in `lines`.
- **amount** number `= 0.6`, 0 to 1 [share]: The share that is taken away: 0 nothing, 1 all.

## Sound

A sound made from nothing.

- **start**! tick, 0 to 1e6 [tick]: start time; accepts a beat or a moment
- **type**! whoosh hit boom sword step cloth wind rain fire drone riser sub_drop click pop chime type glitch magic heartbeat [word]: the sound
- **pitch** number `= 0.0`, -48 to 48 [semitones]: Semitones up or down.
- **length** number, 0.1 to 1e6 [ticks]: Ticks. Without it, the natural length of the sound.
- **volume** number `= 1.0`, 0 to 16 [times]: volume; 1 is the original level
- **pan** number `= 0.0`, -1 to 1 [-1 to 1]: stereo position, left to right
- **brightness** number `= 0.5`, 0 to 1 [share]: 0 is dull and 1 is sharp.
- **seed** integer `= 1`, 0 to 2147483647 [number]: a different number gives a different random result

## Music

A score, composed from a mood or written out in `notes`.

- **start** tick `= 0`, 0 to 1e6 [tick]: start time; accepts a beat or a moment
- **duration** tick, 1 to 1e6 [ticks]: how long it lasts
- **key** text [text]: `D minor`, `Bb major`, `E dorian`. Without it, one that suits the mood.
- **tempo** number, 30 to 300 [beats/min]: Quarter notes in a minute.
- **mood** calm tense heroic dark playful tender [word]: mood of the music
- **layers** [pluck pad bass bell lead drum] [words]: The instruments that play. Without it, those that suit the mood.
- **hits** true/false `= true` [yes/no]: Bends the tempo a little so that a bar starts on every named beat of the scene.
- **notes** [MusicNote]: With `notes` and no `layers`, only these are heard.
- **volume** number `= 1.0`, 0 to 16 [times]: volume; 1 is the original level
- **fade_in** number `= 0.0`, 0 to 100000 [ticks]: fade-in time
- **fade_out** number `= 0.0`, 0 to 100000 [ticks]: fade-out time
- **duck** Duck: Makes one sound quieter while another is heard.
- **seed** integer `= 1`, 0 to 2147483647 [number]: a different number gives a different random result

## MusicNote

- **t**! tick, 0 to 1e6 [tick]: time of the key
- **note**! text [text]: `C4`, `F#3` or `Bb2`. A drum can also be `kick`, `snare`, `hat`, `tom` or `crash`.
- **length** number `= 12.0`, 0 to 100000 [px]: Ticks.
- **instrument** pluck pad bass bell lead drum [word]: who plays it
- **velocity** number `= 0.8`, 0 to 1 [share]: how hard

## Voice

Who speaks the `lines`. `bm voice` makes the recordings; nothing else ever calls the provider.

- **provider** vois [word]: only `vois`
- **voice**! text [text]: An id from `bm voice --list`.
- **engine** text [text]: `fast`, `expressive`, `multilingual`, `omni`, `sonic` or `craft`.
- **language** text [text]: By name, as in `English`.
- **direction** text [deg]: How the lines are to be said, in plain words: pace, emotion, tone. Only `omni` and `craft` follow it.

## Line

Something that is spoken. Its id is also a beat, and so is its id with `.end`.

- **id**! text [name]: unique name; other parts refer to it
- **text**! text [text]: the text; `\n` starts a new line
- **start** tick [tick]: Without it the line follows the one before it.
- **gap** integer `= 6` [ticks]: Ticks of silence after the line before, for a line without `start`.
- **actor** text [name]: Whose mouth moves.
- **voice** text [text]: Another voice than the scene's.
- **direction** text [deg]: Another direction than the voice's. An empty one is none.
- **take** integer `= 1`: Another number is another recording of the same words, and the ones before it are kept.
- **volume** number `= 1.0`, 0 to 16 [times]: volume; 1 is the original level

## Take

The recording of a line inside the scene itself.

- **key**! text: Made from the text, voice, engine, language, direction and take, so that a line that is changed does not take it.
- **seconds**! number [s]: length of the recording
- **data** text `= ""`: A WAV file in base64. Without it only the length of the line is known.

## Say

Moves the mouth of an actor for some time.

- **start** tick, 0 to 1e6 [tick]: Without it, the start of `track`.
- **text** text [text]: the text; `\n` starts a new line
- **track** text [name]: An audio track whose loudness opens the mouth.
- **duration** tick, 1 to 1e6 [ticks]: Without it, as long as the track, or as the text takes to say.
- **style** talk whisper shout sing [word]: how it is said

## Speech

Which slot is the mouth, what it shows for each sound, and which bone is the jaw.

- **slot** text [name]: Without it, the slot `mouth`.
- **shapes** {name: text}: Attachment names by mouth shape: `rest`, `a`, `e`, `o`, `m` and `f`.
- **jaw** text [name]: the bone of the jaw
- **open** BonePose: What is added to the jaw when the mouth is wide open.

## Cast

Somebody drawn from a kind and a seed. What is left out is drawn by lot; the same seed is the same person.

- **as**! robot woman man girl boy teen teacher scientist grandma grandpa fighter swordsman hero boss dog cat horse fox wolf bird spider puppy beagle golden husky corgi terrier dalmatian shepherd spaniel ginger tabby tuxedo siamese blackcat bay chestnut blackhorse grey palomino pinto [word]: the kind
- **seed** tick, 0 to 9007199254740991 [number]: a different number gives a different random result
- **hair** antenna plait ponytail bob long bun curly spiky short swept buzz bald pigtails wisps topknot [word]: hair
- **wear** plates overcoat apron pyjamas jacket cardigan tee hoodie suit dress gi coat lab vest [word]: clothing
- **age** child teen adult old [word]: sets the proportions, the face and the back; without it, by the kind
- **build** slim broad round tall small old [word]: body type
- **extra** glasses beard moustache headband earrings scarf cap beanie nightcap big_beard peg_leg backpack or [glasses beard moustache headband earrings scarf cap beanie nightcap big_beard peg_leg backpack] [words]: one or more
- **palette** {name: text} [colours]: Colours such as skin, hair, top, trim, shirt, pants, shoe, accent, iris

## Spot

A place on the canvas. Without y it is the ground.

- **x** number [px]: place across
- **y** number [px]: vertical position, downwards

## Prop

A thing, as an actor of its own or in a hand

- **as**! goal letter scissors comb ball bottle gift laptop bulb chair table sword staff umbrella cup book phone balloon flower lantern [word]: the object
- **color** text [colour]: `#rrggbb`, `#rrggbbaa`, or `$name` of the palette

## Flight

One flight of a thing: thrown, kicked, dropped. It hops on when it comes down on the ground.

- **start** tick, 0 to 1e6 [tick]: A tick, or a moment such as hello.end or cut.contact+6
- **by** text: Who strikes it first: the thing then lies before the foot of that actor
- **to** Spot: A place on the canvas. Without y it is the ground.
- **height** number, 0 to 100000 [px]: Pixels over the higher end
- **duration** number, 2 to 1e6 [ticks]: Ticks; as gravity has it when left out
- **spin** number, -1000 to 1000: Turns
- **bounces** integer `= 2`, 0 to 6 [number]: hops after it lands

## Place

A set with depth, its light and its ground, on which actors without a layer stand

- **name**! meadow street room forest stage sky studio temple [word]: the set
- **time** day sunset night dawn [word]: time of day
- **seed** integer, 0 to 9007199254740991 [number]: a different number gives a different random result
- **color** text [colour]: of its main surface
- **ground** number: The height of the ground on the canvas

## Recipe

A shot by name, with the camera, lines, flashes, pieces and stop that belong to it

- **type**! flight wide follow two medium close push_in pull_out over_shoulder eyes whip impact speed_lines rush smear slow debris [word]: the shot type
- **on** text or [text] [name or names]: An actor, or the two of a two or eyes shot
- **with** text [name]: the second actor in a two-shot
- **over** text [name]: over whose shoulder
- **start** tick, 0 to 1e6 [tick]: A tick, or a moment such as hello.end or cut.contact+6
- **duration** tick, 0 to 1e6 [ticks]: A tick, or a moment such as hello.end or cut.contact+6
- **zoom** number, 0.05 to 100 [times]: How close the camera is
- **strength** number, 0.1 to 3 [times]: of an `impact` and the like
- **material** dust steel stone wood glass leaves sparks: What flies off
- **color** text [colour]: of lines and pieces
- **of** text: The id of the action that slow plays slowly
- **by** number, 1 to 6 [times]: How many times as slowly
- **side** text [left, right]: on which side it happens
- **frame** true/false: Whether an impact has its frames of ink
- **x** number [px]: horizontal position, to the right
- **y** number [px]: vertical position, downwards
- **to** medium close: Where a push_in ends

## Blow

One blow of a fight and what it does

- **by** text [name]: the attacker
- **blow** punch kick slash thrust slam [word]: the type of blow
- **then** hit block dodge stagger shatter down [word]: the reaction of the other fighter
- **after** number: Ticks to wait before it
- **strength** number, 0.1 to 3 [times]: how hard it is felt
- **id** text [name]: Its moments are id.start, id.contact and so on; blow_1, blow_2 without it

## Fight

Two actors with a cast fight blow by blow: distances, timing, stops and camera follow from the list

- **between**! [text] [2 names]: the two actors
- **start** integer `= 0`, 0 to 1e6 [tick]: start time; accepts a beat or a moment
- **camera** true/false `= true` [yes/no]: whether `bm` shoots the fight
- **blows**! [Blow]: in order

## Words

A text that comes in by itself

- **text**! text [text]: the text; `\n` starts a new line
- **start** tick, 0 to 1e6 [tick]: A tick, or a moment such as hello.end or cut.contact+6
- **end** tick, 0 to 1e6 [tick]: A tick, or a moment such as hello.end or cut.contact+6
- **style** title plain party shout [word]: look and entrance animation
- **x** number [px]: horizontal position, to the right
- **y** number [px]: vertical position, downwards
- **size** number, 0 to 100000 [px]: size of the letters
- **color** text [colour]: `#rrggbb`, `#rrggbbaa`, or `$name` of the palette
- **font** text [name]: An asset; without it one of the library

## Chart

Bars that grow one after the other: the actors bar_0, bar_1 and so on

- **values**! [number] [numbers]: one bar per value
- **labels** [text/number]: labels below the bars
- **title** text [text]: over the bars
- **base** number: What was there before: the rest is named as gain, and a counter shows the sum
- **start** tick or [tick], 0 to 1e6 [tick]: When the bars begin to grow, or a tick for each of the first ones
- **each** number, 0 to 100000 [ticks]: Ticks from bar to bar
- **prefix** text [text]: before the number
- **suffix** text [text]: after the number
- **unit** text: What labels that are numbers count, Year by default
- **x** number [px]: horizontal position, to the right
- **y** number [px]: vertical position, downwards
- **width** number, 0 to 100000 [px]: width
- **height** number, 0 to 100000 [px]: height
- **colors** [text]: Of the base and of the gain
