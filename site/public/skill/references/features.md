# All features

Read this to find out whether `bm` can do something, and how to write it.

Each line gives a feature, its syntax and the chapter that explains it. `bm features WORD` searches these lines and also prints the fields of the part with that name. `fields.md` lists every field with its type, default, range and unit. A tick is one frame; pixels, y down; degrees, clockwise.

## Start from a request

| I want | Take | Start from |
|---|---|---|
| someone who talks to the viewer | `lines` with an `actor`, `cast`, `words`, `captions` | `recipes/presenter.json`, `characters.md` |
| a conversation between two people | `lines` of two actors, `"view": "side"`, `gaze`, shots `two` and `close` | `recipes/dialogue.json`, `camera.md` |
| a dog that runs in and sits | `cast`, `move` with `gallop`, `sit`, `gaze` | `recipes/dog.json`, `animals.md` |
| a chart | `chart` and `words`; more kinds of charts as strokes with `trim` | `recipes/chart.json`, `graphics.md` |
| a fight | `fight`, or actions with `stop` and shots `impact` | `recipes/fight.json`, `actions.md` |
| a logo reveal | `morph` or `trim`, `animate` by letter, a `chime` | `recipes/logo.json`, `graphics.md` |
| a vertical or square clip | `canvas` 1080x1920 or 1080x1080, text in the middle 80% | `recipes/vertical.json`, `basics.md` |
| a transparent overlay, a lower third | no `background`, render `.webm` or PNG frames | `recipes/lower_third.json`, `setup.md` |
| big moving words, a promo | `words`, or `text` with `animate`; `beats`; `shots` | `recipes/promo.json`, `graphics.md` |
| the product on screen | a `solid` box with a `picture`, or drawn flat art | `recipes/product.json`, `graphics.md` |
| a loop, a sticker, a GIF | keys that end where they began, `ahead`, `prefill` | `recipes/loop.json`, `basics.md` |
| a liquid, a filling glass | effect `liquid`, `matte` | `recipes/liquid.json`, `effects.md` |
| a voice and music | `lines`, `voice`, `audio.music` | `sound.md` |
| a picture of mine that moves | `bm rig`, `sprite`, `mesh` | `rigs.md` |
| art cut into parts, a sprite sheet, a cut-out figure | `sprite` with `region`, a rig of parts, `bm rig` | `sprites.md`; to have it painted: `prompts.md` |
| artwork from an image model: a character, layers of a set, a mark, a wordmark | a brief to fill in, the prompts that worked, and what to change for each model | `prompts.md`, `prompt-originals.md`, `prompt-models.md` |
| the same person in the next video | the same `cast` line, or `bm lib add` | `studio.md`, `rigs.md` |
| to check the quality | `bm check`, `bm critique --full --strips look`, `--sheet` | `notes.md` |

## Scene and time
<!-- try {"canvas":{"width":1280,"height":720},"duration":150,"beats":{"price":40},"lines":[{"id":"hello","start":5,"text":"Hello there"}],"actors":[{"id":"ana","cast":"woman","keys":[{"t":0}],"actions":[{"type":"wave","id":"hi","start":10}]},{"id":"x","prop":"cup","keys":[{"t":@}]}]} -->

| Feature | Write | More |
|---|---|---|
| beats: named ticks | `"price"` | basics |
| a time before or after a named moment | `"price+12"` | basics |
| the start and end of a spoken line | `"hello.end+4"` | sound |
| moments of an action: `start`, `end`, `wind`, `contact`, `settle`, `takeoff`, `apex`, `land`, `arrive` | `"hi.settle"` | actions |

<!-- try {"duration":60,"canvas":{"width":1280,"height":720},"actors":[{"id":"ana","cast":"woman","keys":[{"t":0}]}],@} -->

| Feature | Write | More |
|---|---|---|
| define beats | `"beats": {"price": 40, "end": "price+60"}` | basics |
| folders: hide and fade several layers together | `"folders": [{"id": "ui", "opacity": 0.5}], "layers": [{"id": "hud", "folder": "ui"}]` | basics |
| a layer that ignores the camera: `space` is `screen` instead of `world` | `"layers": [{"id": "hud", "space": "screen"}]` | camera |
| parallax: how strongly a layer follows the camera | `"layers": [{"id": "far", "parallax": {"x": 0.3, "y": 0.6}, "depth": 0.5}]` | camera |
| motion blur from camera movement | `"layers": [{"id": "set", "shutter": 0.5}]` | camera |
| blend modes: `normal`, `add`, `multiply`, `screen`, `overlay` | `"layers": [{"id": "light", "blend": "add", "opacity": 0.8}]` | basics |
| wind, which moves everything with springs | `"wind": {"x": -0.35, "gust": 0.6}` | rigs |
| the light for solids | `"light": {"yaw": -30, "pitch": 35, "ambient": 0.5}` | graphics |

<!-- try {"duration":60,"canvas":{"width":1280,"height":720,"background":@},"actors":[{"id":"ana","cast":"woman","keys":[{"t":0}]}]} -->

| Feature | Write | More |
|---|---|---|
| a solid background colour; without a `background` the video is transparent | `{"type": "solid", "color": "#0b2545"}` | basics |
| a linear gradient, in canvas pixels | `{"type": "linear", "x1": 0, "y1": 0, "x2": 0, "y2": 720, "stops": [{"at": 0, "color": "#bfe3f5"}, {"at": 1, "color": "#fdf3d8"}]}` | basics |
| a radial gradient | `{"type": "radial", "cx": 640, "cy": 360, "r": 700, "stops": [{"at": 0, "color": "#ffffff"}, {"at": 1, "color": "#8899aa"}]}` | basics |

## Look, place and characters

<!-- try {"duration":60,"canvas":{"width":1280,"height":720},"actors":[{"id":"ana","cast":"woman","keys":[{"t":0}]}],@} -->

| Feature | Write | More |
|---|---|---|
| a drawing style for the whole video: `flat`, `soft3d`, `ink`, `night`, `paper`, `print`, `none` | `"look": "soft3d"` | studio |
| a look with your own strengths | `"look": {"style": "ink", "line": 1.5, "shadow": 0, "vignette": 1}` | studio |
| a background set: `meadow`, `street`, `room`, `forest`, `stage`, `sky`, `studio`, `temple` | `"place": "meadow"` | studio |
| the time of day of a place: `day`, `sunset`, `night`, `dawn` | `"place": {"name": "street", "time": "night", "seed": 4}` | studio |
| animated on-screen text: `title`, `plain`, `party`, `shout` | `"words": [{"text": "Hello", "start": 6, "end": 50, "style": "title"}]` | studio |
| a bar chart with growing bars | `"chart": {"title": "Savings", "values": [20, 45, 80], "labels": ["Jan", "Feb", "Mar"], "prefix": "$", "start": 5, "each": 8}` | graphics |

<!-- try {"duration":60,"canvas":{"width":1280,"height":720},"place":"room","actors":[{"id":"ana","keys":[{"t":0}],@}]} -->

| Feature | Write | More |
|---|---|---|
| a person: `woman`, `man`, `girl`, `boy`, `teen`, `teacher`, `scientist`, `grandma`, `grandpa`, `fighter`, `swordsman`, `hero`, `boss`, `robot` | `"cast": "teacher"` | studio |
| the same person in every video, with hair, clothes, build and extras | `"cast": {"as": "woman", "seed": 3, "hair": "bun", "wear": "coat", "build": "tall", "extra": ["glasses", "scarf"], "palette": {"top": "#2a9d8f"}}` | studio |
| hair: `ponytail`, `bob`, `long`, `bun`, `curly`, `spiky`, `short`, `swept`, `buzz`, `bald`, `pigtails`, `wisps`, `topknot`, `plait`; `antenna` of a robot | `"cast": {"as": "boy", "hair": "curly"}` | studio |
| clothes: `jacket`, `cardigan`, `tee`, `hoodie`, `suit`, `dress`, `gi`, `coat`, `lab`, `vest`, `overcoat`, `apron`, `pyjamas`; `plates` of a robot | `"cast": {"as": "man", "wear": "suit"}` | studio |
| build: `slim`, `broad`, `round`, `tall`, `small`, `old` | `"cast": {"as": "man", "build": "broad"}` | studio |
| age: `child`, `teen`, `adult`, `old` | `"cast": {"as": "man", "age": "old"}` | studio |
| extras: `glasses`, `beard`, `moustache`, `headband`, `earrings`, `scarf`, `cap`, `beanie`, `nightcap`, `big_beard`, `peg_leg`, `backpack` | `"cast": {"as": "man", "extra": "beard"}` | studio |
| an animal: `dog`, `cat`, `horse`, `fox`, `wolf`, `bird`, `spider` | `"cast": "fox"` | animals |
| a breed: `puppy`, `beagle`, `golden`, `husky`, `corgi`, `terrier`, `dalmatian`, `shepherd`, `spaniel`, `ginger`, `tabby`, `tuxedo`, `siamese`, `blackcat`, `bay`, `chestnut`, `blackhorse`, `grey`, `palomino`, `pinto` | `"cast": "corgi"` | animals |
| height in pixels, and facing direction: `left`, `right` | `"cast": "man", "size": 420, "facing": "left"` | studio |
| seen from the `front`, or in profile from the `side` | `"cast": "woman", "view": "front"` | studio |
| an object in the hand: `sword`, `staff`, `umbrella`, `cup`, `book`, `phone`, `balloon`, `flower`, `lantern`, `scissors`, `comb` | `"cast": "girl", "holds": "balloon"` | studio |
| an object on its own: any of those, `goal`, `ball`, `bottle`, `gift`, `laptop`, `bulb`, `chair`, `table` | `"prop": {"as": "chair", "color": "#c2410c"}, "size": 240` | studio |
| an object that flies and bounces | `"prop": "ball", "flights": [{"start": 5, "to": {"x": 900}, "height": 120, "duration": 30, "spin": 2, "bounces": 2}]` | studio |
| already moving when the video starts | `"cast": "horse", "ahead": 24, "actions": [{"type": "move", "to": 1400, "style": "gallop"}]` | studio |

## Acting

<!-- try {"duration":200,"canvas":{"width":1280,"height":720},"place":"meadow","actors":[{"id":"bob","cast":"man","keys":[{"t":0,"x":900}]},{"id":"ana","cast":"woman","holds":"sword","keys":[{"t":0,"x":300}],"actions":[@]}]} -->

| Feature | Write | More |
|---|---|---|
| go somewhere without sliding feet: `walk`, `run`, `sneak`, `march`, `sprint` | `{"type": "move", "to": 700, "style": "run"}` | actions |
| walk backwards, uphill, faster or with bigger steps | `{"type": "move", "to": 150, "face": "right", "speed": 1.2, "energy": 1.4, "lean": 5, "path": [{"x": 0, "y": 620}, {"x": 400, "y": 580}]}` | actions |
| a dash | `{"type": "dash", "to": 700}` | actions |
| reach for something, such as a handle or a lamp; `busy` keeps the hand at work there, `take` picks it up | `{"type": "reach", "at": {"x": 420, "y": 400}, "busy": true}` | characters |
| hand over an object | `{"type": "reach", "give": "bob"}` | characters |
| `read` the object in the hand; `stare` at the viewer after a surprise | `{"type": "read"}, {"type": "stare"}` | characters |
| `hang` from an edge, `climb` onto it | `{"type": "hang", "at": {"x": 500, "y": 300}, "slip": true}, {"type": "climb"}` | characters |
| a jump: `tuck`, `arch`, `reach`, `flip` | `{"type": "jump", "to_x": 600, "height": 160, "air": "flip"}` | actions |
| land hard, crouch, get up | `{"type": "land", "stop": 2}, {"type": "crouch"}, {"type": "get_up"}` | actions |
| fall, or be thrown back through the air | `{"type": "fall", "thrown": 200}` | actions |
| breathe and shift weight | `{"type": "idle", "duration": 48}` | actions |
| freeze one actor in time | `{"type": "punch"}, {"type": "freeze", "start": 40, "duration": 12}` | actions |
| punches and kicks, with the near (`f`) or far (`b`) hand or foot | `{"type": "punch", "hand": "b"}, {"type": "kick", "foot": "f"}, {"type": "slam"}` | actions |
| hit-stop: freeze the attacker and others for a moment as the blow lands | `{"type": "punch", "id": "jab", "stop": 3, "stops": ["bob"]}` | actions |
| react to a blow from the `front` or `back` | `{"type": "hit", "from": "front", "force": 1.5}` | actions |
| use a weapon: draw, slash `down`, `up` or `across`, thrust, block, sheathe | `{"type": "draw"}, {"type": "slash", "direction": "across", "heavy": true}, {"type": "thrust"}, {"type": "block"}, {"type": "sheathe"}` | actions |
| wave, beckon | `{"type": "wave", "hand": "b"}, {"type": "beckon"}` | characters |
| point at something | `{"type": "point", "at": {"actor": "bob"}}` | characters |
| look at something for a while | `{"type": "look", "at": {"x": 1000, "y": 200}, "duration": 30}` | characters |
| nod, shake the head | `{"type": "nod"}, {"type": "shake_head"}` | characters |
| talk with gestures, use a phone, type on a keyboard | `{"type": "talk", "duration": 60}, {"type": "phone"}, {"type": "type"}` | characters |
| present something, count on the fingers | `{"type": "present"}, {"type": "count", "n": 3}` | characters |
| gestures that are held: `shrug`, `stop`, `think`, `facepalm`, `salute`, `cross_arms`, `hands_on_hips`, `pray`, `plead`, `clap` | `{"type": "shrug", "duration": 30}, {"type": "stop"}, {"type": "think"}, {"type": "facepalm"}, {"type": "salute"}, {"type": "cross_arms"}, {"type": "hands_on_hips"}, {"type": "pray"}, {"type": "plead"}, {"type": "clap"}` | characters |
| full-body emotions: `laugh`, `cry`, `gasp`, `tremble`, `cheer`, `bow` | `{"type": "cheer", "intensity": 1.3}, {"type": "laugh"}, {"type": "cry"}, {"type": "gasp"}, {"type": "tremble"}, {"type": "bow"}` | characters |
| physical tasks: `push`, `pull`, `throw`, `catch`, `drink`, `carry` | `{"type": "throw", "to": {"x": 900, "y": 300}}, {"type": "push"}, {"type": "pull"}, {"type": "catch"}, {"type": "drink"}, {"type": "carry"}` | characters |
| sit, kneel, lean on something | `{"type": "sit"}, {"type": "kneel"}, {"type": "lean", "on": {"x": 700, "y": 400}}` | characters |
| take a pose from the library and hold it | `{"type": "pose", "name": "hero", "mirror": true}` | characters |

<!-- try {"duration":200,"canvas":{"width":1280,"height":720},"place":"meadow","actors":[{"id":"bob","cast":"man","keys":[{"t":0,"x":900}]},{"id":"ana","cast":"woman","keys":[{"t":0,"x":300},{"t":10,@}]}]} -->

| Feature | Write | More |
|---|---|---|
| a facial expression: `joy`, `sad`, `anger`, `fear`, `surprise`, `disgust`, `smirk`, `focus`, `closed` | `"face": {"joy": 0.4, "surprise": 0.2}` | characters |
| gaze: look at an actor, a place or the viewer | `"gaze": {"camera": true}` | characters |
| turn round to a direction: 0 faces the viewer, 90 right, 180 away, -90 left. Use it when a figure turns on the spot or shows its back; in a large turn the feet step round by themselves | `"turn": 180` | characters |
| look one way while the body faces another, for a glance at the viewer or back over the shoulder. The eyes move first, then the head, then the chest; `"gaze": {}` releases it | `"turn": 90, "gaze": {"camera": true}` | characters |
| a mood that changes posture and walk: `proud`, `tired`, `sad`, `happy`, `angry`, `scared`, `sneaky`, `drunk` | `"mood": {"type": "tired", "amount": 0.6}` | characters |
| hands: `open`, `relaxed`, `fist`, `point`, `grip`, `flat`, `thumb_up`, `peace`, `claw`, `three`, `four` | `"hands": {"f": "thumb_up"}` | characters |
| a pose: `stand`, `hero`, `contrapposto`, `ready`, `lunge`, `crouch`, `fall`, `sit_floor`, `sit_chair`, `lean_wall`, `slump`, `triumph`, `think`, `cross_arms`, `hands_on_hips`, `salute`, `bow`, `kneel`, `kneel_both`, `pray`, `point`, `wave`, `shrug`, `run`, `walk`, `jump`, `land`, `throw`, `punch`, `guard`, `kick`, `push`, `pull`, `reach_up`, `cower`, `sneak`, `stretch`, `relax`, `lie`, `star`, `dance`, `present`, `phone`, `facepalm` | `"pose": "@hero"` | characters |
| turn off blinking and breathing | `"alive": false` | characters |

<!-- try {"duration":200,"canvas":{"width":1280,"height":720},"place":"meadow","actors":[{"id":"bob","cast":"man","keys":[{"t":0,"x":900}]},{"id":"ana","cast":"woman","keys":[{"t":0,"x":300}],@}]} -->

| Feature | Write | More |
|---|---|---|
| mouth movements without a voice: `talk`, `whisper`, `shout`, `sing` | `"say": [{"start": 24, "text": "Hello there!", "duration": 20, "style": "shout"}]` | sound |
| pin a hand or foot to a place while the body moves | `"contacts": [{"ik": "hand_l", "start": 20, "duration": 40, "target": {"actor": "bob", "bone": "chest"}}]` | characters |
| a low guard between blows; no breathing between actions | `"guard": true, "settle": false` | actions |
| play a clip `once`, in a `loop`, or `hold` its last frame | `"play": [{"clip": "idle", "mode": "loop", "weight": 0.5, "fade_in": 6}]` | rigs |

<!-- try {"duration":300,"canvas":{"width":1280,"height":720},"place":"meadow","actors":[{"id":"rex","cast":"dog","keys":[{"t":0,"x":300}],"actions":[@]}]} -->

| Feature | Write | More |
|---|---|---|
| gaits for four legs: `walk`, `trot`, `canter`, `gallop`, `stalk`, `bound`; the leading leg `near` or `far` | `{"type": "move", "to": 900, "style": "gallop", "lead": "far"}` | animals |
| `sit`, `lie`, `get_up` | `{"type": "sit"}, {"type": "lie"}, {"type": "get_up"}` | animals |
| `jump` and `pounce` | `{"type": "pounce", "to_x": 600, "height": 80}` | animals |
| `bark` (no sound of its own), `howl`, `sniff`, `shake`, `scratch`, `stretch`, `eat` | `{"type": "bark", "times": 2}, {"type": "howl"}, {"type": "sniff"}, {"type": "shake"}, {"type": "scratch"}, {"type": "stretch"}, {"type": "eat"}` | animals |

<!-- try {"duration":300,"canvas":{"width":1280,"height":720},"place":"meadow","actors":[{"id":"tit","cast":"bird","keys":[{"t":0,"x":300}],"actions":[@]}]} -->

| Feature | Write | More |
|---|---|---|
| a bird: `hop`, `peck`, `fly`, `glide` | `{"type": "move", "to": 400, "style": "hop"}, {"type": "peck", "times": 3}, {"type": "fly", "to": 900, "height": 200, "glide": true}` | animals |

<!-- try {"duration":400,"canvas":{"width":1280,"height":720},"place":"temple","actors":[{"id":"kai","cast":"fighter","keys":[{"t":0,"x":330}]},{"id":"ren","cast":"swordsman","holds":"sword","facing":"left","keys":[{"t":0,"x":930}]}],"fight":{"between":["kai","ren"],"start":10,"blows":[@]}} -->

| Feature | Write | More |
|---|---|---|
| a complete fight from a list of blows (`punch`, `kick`, `slash`, `thrust`, `slam`) and answers (`hit`, `block`, `dodge`, `stagger`, `shatter`, `down`) | `{"by": "ren", "blow": "slash", "then": "dodge"}, {"by": "kai", "blow": "kick", "then": "down", "after": 10, "strength": 1.5}` | actions |

## Keys and motion

<!-- try {"duration":90,"canvas":{"width":1280,"height":720},"use":["lib:humanoid"],"layers":[{"id":"main"}],"paths":[{"id":"loop","d":"M200 400 C400 100 800 100 1000 400"}],"actors":[{"id":"ana","rig":"humanoid","layer":"main","keys":[{"t":0,"x":300,"y":600},{"t":10,@},{"t":60,"x":320,"rotation":0}]}]} -->

| Feature | Write | More |
|---|---|---|
| move, turn, resize, fade, mirror | `"x": 400, "y": 520, "rotation": 5, "scale": 1.2, "opacity": 0.8, "flip_x": true, "flip_y": false` | basics |
| show and hide, tint, change the order within the layer | `"visible": true, "tint": "#ff0000", "z": 5` | basics |
| eases: `linear`, `hold`, `in`, `out`, `inout`, `auto`, `pivot`, `back`, `elastic`, `bounce`, `spring`, `expo` | `"x": 400, "ease": "inout"` | basics |
| eases with character at the start: `back_in`, `elastic_in`, `bounce_in`, `spring_in`, `expo_in` | `"y": 300, "ease": "expo_in"` | basics |
| eases with character at both ends: `back_inout`, `elastic_inout`, `bounce_inout`, `spring_inout`, `expo_inout` | `"x": 500, "ease": "expo_inout"` | basics |
| a custom ease | `"x": 400, "ease": "bezier", "curve": [0.2, 0, 0, 1]` | basics |
| full rotations: `exact` uses the angles as written, `shortest` takes the short way | `"rotation": 720, "turn": "exact"` | basics |
| move along a path, facing its direction | `"path": {"id": "loop", "at": 0.5, "orient": true}` | basics |
| rotate a bone, or move a hand to a point in `world` or `actor` space | `"bones": {"spine": {"angle": 8}}, "ik": {"hand_l": {"x": 400, "y": 300, "mix": 1, "space": "world"}}` | rigs |
| change the skin or the expression | `"skins": ["short"], "expression": "happy"` | rigs |

## Text, charts and shapes

<!-- try {"duration":90,"canvas":{"width":1280,"height":720},"assets":[{"id":"font","type":"font","path":"lib:poster"},{"id":"ana","type":"image","path":"examples/painted/figure.png"}],"layers":[{"id":"main"}],"rigs":[{"id":"r","bones":[{"id":"b","length":100}],"slots":[{"id":"s","bone":"b","shape":@}]}],"actors":[{"id":"a","rig":"r","layer":"main","keys":[{"t":0,"x":640,"y":400}]}]} -->

| Feature | Write | More |
|---|---|---|
| text, aligned `left`, `center` or `right` | `{"type": "text", "asset": "font", "text": "HELLO", "size": 160, "align": "center", "fill": {"type": "solid", "color": "#ffffff"}}` | graphics |
| text that appears and disappears by `char`, `word` or `line`, `forward`, `backward`, from the `center` or at `random` | `{"type": "text", "asset": "font", "text": "HELLO", "size": 160, "fill": {"type": "solid", "color": "#ffffff"}, "animate": {"by": "char", "mask": true, "start": 4, "in": {"from": {"y": 160}, "ease": "expo", "each": 1, "duration": 14, "order": "center"}}}` | graphics |
| some words in another colour, font or size | `{"type": "text", "asset": "font", "text": "GO FAST", "size": 90, "fill": {"type": "solid", "color": "#ffffff"}, "spans": [{"match": "FAST", "fill": {"type": "solid", "color": "#ff5533"}}]}` | graphics |
| a counter | `{"type": "text", "asset": "font", "size": 90, "fill": {"type": "solid", "color": "#ffffff"}, "count": {"from": 0, "to": 1284.5, "decimals": 1, "group": ",", "prefix": "$", "start": 0, "duration": 60, "ease": "expo"}}` | graphics |
| text that types itself | `{"type": "text", "asset": "font", "text": "hello", "size": 90, "fill": {"type": "solid", "color": "#ffffff"}, "type_on": {"start": 6, "each": 1.5}}` | graphics |
| text with wrapping, spacing or an outline | `{"type": "text", "asset": "font", "text": "one two three", "size": 60, "width": 300, "leading": 0.9, "tracking": 2, "fill": {"type": "solid", "color": "#ffffff"}, "stroke": {"type": "solid", "color": "#000000"}, "stroke_width": 4}` | graphics |
| flat artwork from SVG paths; fill rules `nonzero`, `evenodd` | `{"type": "shape", "parts": [{"d": "M0 0 H400 V200 H0 Z", "fill": {"type": "solid", "color": "#ffffff"}, "rule": "evenodd"}]}` | graphics |
| lines: caps `butt`, `round`, `square`, joins `miter`, `round`, `bevel`, dashes | `{"type": "shape", "parts": [{"d": "M0 0 H400", "stroke": {"type": "solid", "color": "#ffffff"}, "stroke_width": 8, "cap": "round", "join": "round", "dash": [12, 8]}]}` | graphics |
| a partly drawn line | `{"type": "shape", "parts": [{"d": "M0 0 H400", "stroke": {"type": "solid", "color": "#ffffff"}, "stroke_width": 8, "trim": {"from": 0, "to": 0.5}}]}` | graphics |
| a line along the bone | `{"type": "capsule", "width": 16, "color": "#3355aa", "cap": "round"}` | rigs |
| a circle on the bone: `fill`, `ring`, `white` | `{"type": "disc", "mode": "ring", "width": 6, "color": "#3355aa"}` | rigs |
| a picture, `smooth` or `nearest` | `{"type": "sprite", "asset": "ana", "pivot_x": 0.5, "pivot_y": 1, "scale_x": 0.3, "scale_y": 0.3, "filter": "smooth"}` | rigs |
| a picture pinned to both ends of the bone | `{"type": "span", "asset": "ana", "ax": 320, "ay": 60, "bx": 320, "by": 1100}` | rigs |
| a picture on a triangle mesh, with `linear` or `volume` skinning | `{"type": "mesh", "skin": "volume", "asset": "ana", "vertices": [[0, 0], [100, 0], [0, 100]], "uvs": [[0, 0], [1, 0], [0, 1]], "triangles": [[0, 1, 2]]}` | rigs |
| a polygon between the tips of bones | `{"type": "polygon", "bones": ["root", "b"], "fill": {"type": "solid", "color": "#ffffff"}}` | rigs |
| a 3D solid: `box`, `prism`, `cylinder`, `sphere`, `lathe`, `mesh` | `{"type": "solid", "form": {"type": "box", "width": 200, "height": 400, "depth": 30}, "fill": {"type": "solid", "color": "#334455"}, "shine": 0.3}` | graphics |
| 3D letters | `{"type": "solid", "form": {"type": "prism", "text": "GO", "asset": "font", "size": 300, "depth": 80}, "fill": {"type": "solid", "color": "#c2410c"}}` | graphics |
| freehand strokes, tips `round`, `chalk`, `bristle`, `sponge`, angle `fixed`, `direction`, `tilt` | `{"type": "brush", "strokes": [{"points": [[0, 0, 0.2], [100, 40, 1], [220, 0, 0.3]], "brush": {"color": "#222222", "size": 24, "tip": "chalk", "angle_mode": "direction", "taper_in": 20, "taper_out": 60}}]}` | graphics |
| brush grain `noise`, `paper`, `canvas`; steadied by `average` or `string`; blends `behind`, `color` (`smudge` is refused) | `{"type": "brush", "strokes": [{"points": [[0, 0], [200, 0]], "brush": {"color": "#222222", "size": 30, "texture": 0.6, "grain": "paper", "stabilization": 0.4, "stabilizer": "string", "blend": "normal"}}]}` | graphics |
| a named attachment point | `{"type": "point", "x": 10, "y": 0}` | rigs |

<!-- try {"duration":90,"canvas":{"width":1280,"height":720},"layers":[{"id":"main"}],"rigs":[{"id":"r","bones":[{"id":"b","length":100}],"slots":[{"id":"icon","bone":"b","attachment":"dot"}],"skins":[{"id":"default","parts":[{"slot":"icon","name":"dot","shape":{"type":"shape","parts":[{"d":"M0 0 H90 V90 H0 Z","stroke":{"type":"solid","color":"#ffffff"},"stroke_width":4,"dash":[9,9]}]}},{"slot":"icon","name":"star","shape":{"type":"shape","parts":[{"d":"M0 0 H90 L45 90 Z","stroke":{"type":"solid","color":"#ffffff"},"stroke_width":4}]}}]}]}],"actors":[{"id":"a","rig":"r","layer":"main","keys":[{"t":0,"x":640,"y":400},@]}]} -->

| Feature | Write | More |
|---|---|---|
| a line that draws itself, moving dashes | `{"t": 5, "ease": "inout", "slots": {"icon": {"trim": {"to": 0}, "dash_offset": 0}}}, {"t": 30, "slots": {"icon": {"trim": {"to": 1}, "dash_offset": -80}}}` | graphics |
| morph one shape into another | `{"t": 10, "ease": "inout", "slots": {"icon": {"morph": {"to": "star"}}}}, {"t": 34, "slots": {"icon": {"morph": {"at": 1}}}}` | graphics |
| change what a slot shows; `@auto` restores the automatic choice, an empty name hides it | `{"t": 10, "slots": {"icon": {"attachment": "star", "opacity": 0.5, "tint": "#ff0000", "z": 2, "width": 1.5}}}` | rigs |

<!-- try {"duration":90,"canvas":{"width":1280,"height":720},"layers":[{"id":"main"}],"rigs":[{"id":"r","bones":[{"id":"b"}],"slots":[{"id":"s","bone":"b","shape":{"type":"shape","parts":[{"d":"M0 0 H9 V9 H0 Z","fill":{"type":"solid","color":"#ffffff"}}]}}]}],"actors":[{"id":"title","rig":"r","layer":"main","keys":[{"t":0,"x":640,"y":400}]},{"id":"a","rig":"r","layer":"main","keys":[{"t":0,"x":640,"y":400}],@}]} -->

| Feature | Write | More |
|---|---|---|
| repeat something in a row or grid | `"repeat": {"count": 8, "x": 60, "rows": {"count": 4, "y": 60, "delay": 1}, "center": true, "delay": 1.5, "order": "center"}` | graphics |
| repeat something in a circle | `"repeat": {"count": 12, "rotation": 30, "radius": 200}` | graphics |
| a matte: show something only inside another shape: `alpha`, `luma`, `invert` | `"matte": {"by": "title", "mode": "alpha"}` | graphics |

## Camera and shots

<!-- try {"duration":150,"canvas":{"width":1280,"height":720},"place":"meadow","actors":[{"id":"ana","cast":"fighter","keys":[{"t":0,"x":300}],"actions":[{"type":"punch","id":"jab","start":20}]},{"id":"bob","cast":"man","facing":"left","keys":[{"t":0,"x":900}]},{"id":"ball","prop":"ball","keys":[{"t":0,"x":420}],"flights":[{"start":30,"to":{"x":900},"height":100,"duration":30}]}],"shots":[@]} -->

| Feature | Write | More |
|---|---|---|
| shot sizes: `wide`, `medium`, `close`, `two` | `{"type": "wide"}, {"type": "two", "on": ["ana", "bob"], "start": 20}, {"type": "close", "on": "ana", "start": 60}` | camera |
| a camera that follows: `follow`, `flight` | `{"type": "follow", "on": "ana"}, {"type": "flight", "on": "ball", "start": 30}` | camera |
| camera moves: `push_in`, `pull_out`, `over_shoulder`, `whip` | `{"type": "push_in", "on": "ana", "start": 10, "duration": 40, "to": "close"}, {"type": "over_shoulder", "on": "bob", "over": "ana", "start": 70}` | camera |
| a strip with the eyes of one or two characters | `{"type": "eyes", "on": ["ana", "bob"], "start": 5, "duration": 14}` | camera |
| the impact of a blow, with debris of `dust`, `steel`, `stone`, `wood`, `glass`, `leaves`, `sparks` | `{"type": "impact", "on": "bob", "start": "jab.contact", "strength": 1, "material": "sparks"}` | camera |
| speed effects: `speed_lines`, `rush`, `smear`, `debris` | `{"type": "speed_lines", "on": "ana", "start": 18, "duration": 10}` | camera |
| slow motion of an action | `{"type": "slow", "of": "jab", "by": 2}` | camera |

<!-- try {"duration":150,"canvas":{"width":1280,"height":720},"place":"meadow","actors":[{"id":"ana","cast":"woman","keys":[{"t":0,"x":300}],"actions":[{"type":"move","to":1000}]}],"camera":@} -->

| Feature | Write | More |
|---|---|---|
| cuts and camera moves by hand | `{"shots": [{"start": 0, "to": {"zoom": 1.08}}, {"start": 60, "x": 700, "y": 300, "zoom": 1.6, "handheld": 0.3}]}` | camera |
| a shot that keeps an actor centred | `{"shots": [{"start": 0, "zoom": 1.5, "track": {"actor": "ana", "bone": "head", "y": 60, "lag": 4}}]}` | camera |
| one long camera move with keys | `{"keys": [{"t": 0, "x": 640, "y": 360, "zoom": 1, "ease": "inout"}, {"t": 60, "x": 800, "zoom": 1.4, "angle": 3}]}` | camera |
| follow with a dead zone, look-ahead and zoom to fit | `{"follow": [{"targets": [{"actor": "ana"}], "duration": 150, "lag": 10, "dead_zone": 0.2, "look_ahead": 6, "zoom_fit": 1, "padding": 0.2, "max_zoom": 2}]}` | camera |
| shakes: `shake`, `handheld`, `wobble`, `impact`, `pulse` | `{"motion": [{"type": "impact", "start": 40, "duration": 14, "strength": 1}]}` | camera |

## Effects

<!-- try {"duration":90,"canvas":{"width":1280,"height":720},"place":"meadow","actors":[{"id":"ana","cast":"woman","keys":[{"t":0,"x":300}]}],"effects":[{"id":"e","layer":"stage","start":5,"duration":60,"target":{"actor":"ana","bone":"chest"},"kind":@}]} -->

| Feature | Write | More |
|---|---|---|
| an explosion: `fireball`, `cartoon`, `electric`, `dust` | `{"type": "explosion", "style": "cartoon", "size": 0.6}` | effects |
| an aura: `fire`, `electric`, `ice`, `shadow` | `{"type": "aura", "style": "ice", "embers": true}` | effects |
| a beam: `energy`, `laser`, `lightning` | `{"type": "beam", "style": "laser", "aim": {"x": 1200, "y": 300}, "charge": 12, "travel": 6}` | effects |
| smoke: `soft`, `cartoon`, `dust` | `{"type": "smoke", "style": "soft", "amount": 2, "rise": 1.2}` | effects |
| custom particles: `disc`, `puff`, `streak`, `ring`, `shard`, `bolt`, `spark`, `smoke`, `petal`, from a `point` or the `bones` | `{"type": "emitter", "emitters": [{"rate": 1, "look": "petal", "source": "point", "life": [40, 60], "speed": [1, 2], "direction": 90, "spread": 60, "size": [10, 6], "colors": ["#ffb7c5"]}]}` | effects |
| a liquid: drops, a rising surface, a figure or text that melts | `{"type": "liquid", "fill": {"type": "solid", "color": "#2563ff"}, "smoothing": 0.5, "surface": {"y": 200, "to": 0, "duration": 50, "waves": [{"height": 14, "length": 520, "speed": 5}]}}` | effects |
| blur: `gaussian`, `directional`, `zoom`, `radial` | `{"type": "filter", "filter": {"type": "blur", "radius": 8, "mode": "gaussian"}}` | effects |
| glow: `outer`, `inner`, `both`, of its `color` or the `artwork` | `{"type": "filter", "filter": {"type": "glow", "color": "#ffd166", "radius": 16, "mode": "outer", "source": "color"}}` | effects |
| a drop shadow | `{"type": "filter", "filter": {"type": "shadow", "radius": 12, "offset_y": 10, "opacity": 0.4}}` | effects |
| an outline: `outside`, `inside`, `center` | `{"type": "filter", "filter": {"type": "outline", "color": "#ffffff", "width": 5, "mode": "outside"}}` | effects |
| a tint over the artwork, also `color`, `threshold` | `{"type": "filter", "filter": {"type": "tint", "color": "#3355ff", "mix": 0.4, "blend": "color"}}` | effects |

<!-- try {"duration":90,"canvas":{"width":1280,"height":720},"place":"meadow","actors":[{"id":"ana","cast":"woman","keys":[{"t":0,"x":300}]}],"effects":[{"id":"e","layer":"stage","start":5,"duration":60,@}]} -->

| Feature | Write | More |
|---|---|---|
| a trail of copies | `"target": {"actor": "ana"}, "kind": {"type": "echo", "copies": 3, "every": 3, "opacity": 0.4}` | effects |

<!-- try {"duration":90,"canvas":{"width":1280,"height":720},"place":"meadow","actors":[{"id":"ana","cast":"woman","keys":[{"t":0,"x":300}]}],"effects":[{"id":"e","layer":"stage","start":5,"duration":60,"target":{"x":600,"y":400},"kind":{"type":"smoke"},@}]} -->

| Feature | Write | More |
|---|---|---|
| options for every effect: `front` or `behind`, fades, slow motion, fewer frames, already running at the first tick | `"place": "behind", "strength": 0.8, "fade_in": 6, "fade_out": 12, "time_scale": 0.5, "step": 2, "prefill": true` | effects |

## Sound

<!-- try {"duration":150,"canvas":{"width":1280,"height":720},"assets":[{"id":"song","type":"audio","path":"examples/assets/tone.wav"}],"lines":[{"id":"hello","start":5,"text":"Hello there"}],"actors":[{"id":"ana","cast":"woman","keys":[{"t":0,"x":300}]}],"audio":{@}} -->

| Feature | Write | More |
|---|---|---|
| automatic sounds that match the picture | `"auto": true, "auto_volume": 0.6` | sound |
| a sound effect: `whoosh`, `hit`, `boom`, `sword`, `step`, `cloth`, `wind`, `rain`, `fire`, `drone`, `riser`, `sub_drop`, `click`, `pop`, `chime`, `type`, `glitch`, `magic`, `heartbeat` | `"sounds": [{"start": 20, "type": "chime", "pitch": 2, "volume": 0.8, "pan": 0.2}]` | sound |
| music: `calm`, `tense`, `heroic`, `dark`, `playful`, `tender` | `"music": {"mood": "playful", "tempo": 112, "volume": 0.5}` | sound |
| your own melody: `pluck`, `pad`, `bass`, `bell`, `lead`, `drum` | `"music": {"notes": [{"t": 24, "note": "F#3", "length": 12, "instrument": "pluck", "velocity": 0.8}]}` | sound |
| an audio file that gets quieter under the voice | `"tracks": [{"id": "song", "asset": "song", "loop": true, "volume": 0.6, "fade_out": 24, "duck": {"under": "lines", "amount": 0.6}}]` | sound |
| room reverb | `"auto": true, "room": 0.5` | sound |

<!-- try {"duration":150,"canvas":{"width":1280,"height":720},"actors":[{"id":"ana","cast":"woman","keys":[{"t":0,"x":300}]}],@} -->

| Feature | Write | More |
|---|---|---|
| direct how a voice speaks (`omni` and `craft` only), and record another take | `"voice": {"provider": "vois", "voice": "narrators_ai_voices/morgan_vale", "engine": "omni", "direction": "Warm and unhurried."}, "lines": [{"id": "hello", "start": 12, "text": "Hello.", "take": 2}]` | sound |
| spoken lines from Vois Studio, and captions | `"voice": {"provider": "vois", "voice": "narrators_ai_voices/morgan_vale"}, "captions": true, "lines": [{"id": "hello", "start": 12, "text": "Hello.", "actor": "ana"}, {"id": "wait", "gap": 8, "text": "Wait."}]` | sound |

## Rigs and files

<!-- try {"duration":90,"canvas":{"width":1280,"height":720},"use":["lib:humanoid"],"layers":[{"id":"main"}],"rigs":[@],"actors":[{"id":"ana","rig":"humanoid","layer":"main","keys":[{"t":0,"x":300,"y":600}]}]} -->

| Feature | Write | More |
|---|---|---|
| a variant of a rig | `{"id": "kid", "extends": "humanoid", "scale": 0.6, "bones": {"head": {"scale": 1.45}}, "palette": {"top": "#2a9d8f"}}` | rigs |
| a rig of your own; limits, stretch, art sorted by `slots` or `depth` | `{"id": "lamp", "sort": "depth", "bones": [{"id": "arm", "angle": -60, "length": 200, "limit": {"min": -90, "max": 0}, "stretch": {"min": 0.8, "max": 1.2}}], "slots": [{"id": "arm", "bone": "arm", "shape": {"type": "capsule", "width": 18, "color": "#264653"}}]}` | rigs |
| hair, cloth and ropes that follow the movement | `{"id": "rope", "bones": [{"id": "a", "length": 40}, {"id": "b", "parent": "a", "length": 40}], "slots": [{"id": "a", "bone": "a", "shape": {"type": "capsule", "width": 6, "color": "#a07040"}}, {"id": "b", "bone": "b", "shape": {"type": "capsule", "width": 6, "color": "#a07040"}}], "springs": [{"id": "s", "bones": ["a", "b"], "stiffness": 0.2}]}` | rigs |
| IK limbs, a bone that keeps its direction in the `world` or the `actor`, a bone that connects two others | `{"id": "crane", "bones": [{"id": "a", "length": 60}, {"id": "b", "parent": "a", "length": 60}, {"id": "hook", "parent": "b", "length": 20}, {"id": "wire", "length": 10}], "ik": [{"id": "reach", "tip": "b", "length": 2, "bend": 1}], "locks": [{"bone": "hook", "space": "world", "angle": 90}], "connectors": [{"bone": "wire", "from": "a", "to": "hook"}], "slots": [{"id": "wire", "bone": "wire", "shape": {"type": "capsule", "width": 4, "color": "#444444"}}]}` | rigs |
| a figure that turns round, made of flat drawings: a `turnaround` with one drawing for each of its `views`. Use it when your own artwork has to turn or look back; `mirror` supplies the left side, and keys then use `turn` | `{"id": "doll", "bones": [{"id": "b"}], "slots": [{"id": "body", "bone": "b", "attachment": "front"}], "skins": [{"id": "default", "parts": [{"slot": "body", "name": "front", "shape": {"type": "shape", "parts": [{"d": "M-20 -40 H20 V40 H-20 Z", "fill": {"type": "solid", "color": "#c8281c"}}]}}, {"slot": "body", "name": "side", "shape": {"type": "shape", "parts": [{"d": "M-10 -40 H10 V40 H-10 Z", "fill": {"type": "solid", "color": "#8d3527"}}]}}, {"slot": "body", "name": "back", "shape": {"type": "shape", "parts": [{"d": "M-20 -40 H20 V40 H-20 Z", "fill": {"type": "solid", "color": "#5a2a18"}}]}}]}], "turnaround": {"mirror": true, "views": [{"id": "front", "at": 0}, {"id": "side", "at": 90}, {"id": "back", "at": 180}]}}` | sprites |
| a built-in figure that can turn round, also by `move` and `gaze`. People from `cast` can do it without this | `{"id": "mia", "extends": "humanoid", "turnaround": {}}` | basics |
| named expressions, poses and clips of your own rig | `{"id": "face", "bones": [{"id": "b"}], "slots": [{"id": "mouth", "bone": "b", "attachment": "rest"}], "skins": [{"id": "default", "parts": [{"slot": "mouth", "name": "rest", "shape": {"type": "shape", "parts": [{"d": "M-20 -3 H20 V3 H-20 Z", "fill": {"type": "solid", "color": "#5a2a18"}}]}}, {"slot": "mouth", "name": "open", "shape": {"type": "shape", "parts": [{"d": "M-20 -14 H20 V14 H-20 Z", "fill": {"type": "solid", "color": "#5a2a18"}}]}}]}], "expressions": [{"id": "shout", "slots": {"mouth": "open"}}], "poses": {"tilt": {"b": {"angle": 12}}}, "clips": [{"id": "nod", "duration": 12, "keys": [{"t": 0, "bones": {"b": {"angle": 0}}}, {"t": 6, "bones": {"b": {"angle": 8}}}, {"t": 12, "bones": {"b": {"angle": 0}}}]}]}` | rigs |
| other artwork as a bone turns by `yaw`: `views` swap drawings, `turns` blend between them | `{"id": "head", "bones": [{"id": "b"}], "slots": [{"id": "eye", "bone": "b", "attachment": "front", "views": [{"from": 40, "to": 90, "attachment": "side"}]}, {"id": "nose", "bone": "b", "attachment": "front", "turns": [{"yaw": 0, "attachment": "front"}, {"yaw": 80, "attachment": "side"}]}], "skins": [{"id": "default", "parts": [{"slot": "eye", "also": ["nose"], "name": "front", "shape": {"type": "shape", "parts": [{"d": "M-6 -6 H6 V6 H-6 Z", "fill": {"type": "solid", "color": "#2a1d1a"}}]}}, {"slot": "eye", "also": ["nose"], "name": "side", "shape": {"type": "shape", "parts": [{"d": "M-3 -6 H3 V6 H-3 Z", "fill": {"type": "solid", "color": "#2a1d1a"}}]}}]}]}` | basics |
| make `actions` work on your own rig (`roles`), and choose the mouth that speaks (`speech`) | `{"id": "own", "extends": "humanoid", "roles": {"hip": "hip", "spine": "spine", "chest": "chest", "neck": "neck", "head": "head", "hand_f": "hand_l", "hand_b": "hand_r", "foot_f": "foot_l", "foot_b": "foot_r", "sole": 10}, "speech": {"slot": "mouth"}}` | actions |
| a bone that stays upright (`inherit_angle`), one that no key may move (`static`), artwork made for another length (`drawn`) | `{"id": "sign", "bones": [{"id": "pole", "length": 80, "static": true}, {"id": "board", "parent": "pole", "length": 60, "drawn": 40, "inherit_angle": false}], "slots": [{"id": "board", "bone": "board", "shape": {"type": "capsule", "width": 30, "color": "#264653"}}]}` | rigs |
| depth within a figure, artwork visible only from the `front`, the `back` or `both` | `{"id": "card", "perspective": {"strength": 0.5}, "bones": [{"id": "b", "yaw": 30}], "slots": [{"id": "s", "bone": "b", "facing": "front", "shape": {"type": "shape", "parts": [{"d": "M0 0 H90 V90 H0 Z", "fill": {"type": "solid", "color": "#ffffff"}}]}}]}` | rigs |
| clip slots with a shape, set the blend mode of a slot | `{"id": "win", "bones": [{"id": "b"}], "slots": [{"id": "cut", "bone": "b", "shape": {"type": "clip", "d": "M0 0 H90 V90 H0 Z", "until": "s"}}, {"id": "s", "bone": "b", "blend": "multiply", "shape": {"type": "capsule", "width": 18, "color": "#264653"}}]}` | rigs |
| a limb of a mesh in its own slot | `{"id": "arm", "bones": [{"id": "a", "length": 50}, {"id": "b", "parent": "a", "length": 50}], "slots": [{"id": "body", "bone": "a", "shape": {"type": "mesh", "fill": {"type": "solid", "color": "#cc8866"}, "vertices": [[0, -9], [50, -9], [100, -9], [0, 9], [50, 9], [100, 9]], "triangles": [[0, 1, 4], [0, 4, 3], [1, 2, 5], [1, 5, 4]], "weights": [[{"bone": "a", "weight": 1}], [{"bone": "b", "weight": 1}], [{"bone": "b", "weight": 1}], [{"bone": "a", "weight": 1}], [{"bone": "b", "weight": 1}], [{"bone": "b", "weight": 1}]]}}, {"id": "hand", "bone": "b", "shape": {"type": "piece", "of": "body", "bones": ["b"]}}]}` | rigs |

<!-- try {"duration":90,"canvas":{"width":1280,"height":720},"layers":[{"id":"main"}],@} -->

| Feature | Write | More |
|---|---|---|
| rigs and assets from the library or a file | `"use": ["lib:humanoid", {"from": "examples/studio/robot.json", "as": "my_"}]` | rigs |
| your own rig, and an actor that uses it | `"rigs": [{"id": "pole", "bones": [{"id": "b", "length": 90, "angle": -90}], "slots": [{"id": "s", "bone": "b", "shape": {"type": "capsule", "width": 12, "color": "#264653"}}]}], "actors": [{"id": "pole", "rig": "pole", "layer": "main", "keys": [{"t": 0, "x": 300, "y": 400}]}]` | rigs |
| attach one actor to another, so that it moves along | `"actors": [{"id": "ana", "cast": "woman", "layer": "main", "keys": [{"t": 0, "x": 300, "y": 600}]}, {"id": "cup", "prop": "cup", "layer": "main", "attach": {"actor": "ana", "bone": "head"}, "keys": [{"t": 0, "x": 0, "y": 0}]}]` | characters |
| a motion path that keys can follow | `"paths": [{"id": "arc", "d": "M200 400 C400 100 800 100 1000 400"}]` | basics |
| an effect at a place or on an actor, for a limited time | `"effects": [{"id": "puff", "layer": "main", "start": 0, "duration": 40, "target": {"x": 640, "y": 400}, "kind": {"type": "smoke"}}]` | effects |
| pictures, fonts and sounds: `image`, `font`, `audio`; fonts that need no file: `lib:round`, `lib:serif`, `lib:sans`, `lib:poster` | `"assets": [{"id": "title", "type": "font", "path": "lib:round"}]` | basics |
| a motion that works on every rig with roles | `"motions": [{"id": "dip", "duration": 12, "keys": [{"t": 0, "bones": {"hip": {"y": 0}}}, {"t": 6, "bones": {"hip": {"y": 0.2}}}]}]` | rigs |
| recordings inside the scene file; `bm bundle` writes them, not you | `"takes": []` | rigs |

## Commands

| Command | For | More |
|---|---|---|
| `bm new KIND -o scene.json` | a starter: `explainer`, `fight`, `story`, `promo`, `talk`, any recipe of the skill (`presenter`, `vertical`, `dialogue`, `creature`, `logo`, `product`, `chart`, `chart_bars`, `lower_third`, `loop`, `liquid`), anyone that `cast` knows, or `humanoid` (`--look` `ember`, `mint`, `noir`, `rose`), `stick`, `bird`, `spider` with the whole rig | setup |
| `bm features WORD` | this map, or the lines and fields with a word | setup |
| `bm skill --install DIR` | the skill with all its files; `--force` also over files that you changed | setup |
| `bm check scene.json --json` | every error with its place | notes |
| `bm critique scene.json --full --strips look` | what a viewer would notice; `--strict`, `--actor ID`, `--frames A:B`, `--json` | notes |
| `bm render scene.json -o out.mp4` | video, still or sound; `--frame N`, `--frames A:B`, `--size WxH`, `--quality N`, `--jobs N`, `--mute`, `--json` | setup |
| `bm render scene.json -o sheet.png --sheet 6x4` | many moments in one picture | notes |
| `bm render scene.json -o arc.png --frame 40 --onion 3:6 --trail ana/hand_l` | an arc and its spacing | notes |
| `bm pose scene.json --frame 40` | where everything is; `--frames A:B`, `--actor ID`, `--trail ACTOR/BONE`, `--json` | notes |
| `bm voice scene.json` | recordings by Vois Studio; `--list`, `--dry-run`, `--again ID,ID`, `--settled`, `--json` | sound |
| `bm key prop.png -o prop_clear.png` | takes the flat colour behind a picture away, without a rim | sprites |
| `bm rig figure.png --joints joints.json -o figure.json` | a rig from one picture; `--json` | rigs |
| `bm patch scene.json changes.json` | a JSON Patch, written only when it passes; `--dry-run`, `--json` | basics |
| `bm bundle scene.json -o whole.json` | one file with everything in it; `--json` | rigs |
| `bm lib list`, `bm lib show ID`, `bm lib search "walk robot"` | what the library holds; `--full`, `--json`, `--lib DIR` | rigs |
| `bm lib add hero.json` | keep rigs for other videos; `--name ID`, `--about TEXT`, `--global` | rigs |
| `bm lib rm hero@1`, `bm lib gc`, `bm lib fonts` | remove, clean up, the licence of the fonts | rigs |
| `bm import old.piv -o scene.json` | from Pivot, Stick Nodes, StykAnimate; `--assets DIR` | setup |
| `bm export scene.json -o old.piv` | to Pivot and Stick Nodes; `--allow-lossy` | setup |
| `bm schema --part Key` | the JSON Schema of one part; `--list` | setup |
| `bm mcp --root DIR` | the commands as MCP tools | setup |
