# What `check` and `critique` say, and what to do first

Read it when `bm check` or `bm critique` found something, when a command failed, or when you want to know how far the critic can be trusted.

Contents: [Decide](#decide) · [Notes from `bm check`](#notes-from-bm-check) · [When a command fails](#when-a-command-fails) · [Notes from `bm critique`](#notes-from-bm-critique) · [Looking and listening: `--full`](#looking-and-listening---full)

## Decide

1. `bm check` until it is silent. A field or word that the format does not have stops it at once (`bad_json`), one at a time; after that it lists all errors in one go. `no_voice` is not an error.
2. `bm critique scene.json --full --strips look`. Repair every `fault`; read every `warning` and decide.
3. Open a sheet, then the strips, then one full-size still for each text and each contact. The critic measures defects, not taste: only your eyes tell whether a frame is empty, a pose weak or a joke flat.
4. Change, and go back to 1. Two or three rounds are normal. Stop when a round changes nothing that a viewer would see.

The first repair to try, for what comes up most:

| Finding | It usually means | First repair |
|---|---|---|
| `foot_slide` | keys for `x` under a walking clip | a `move` action |
| `pop` | two things want the same limb at once, or a key right after an action | start the second one later by 4 to 8 ticks; take out the key |
| `overreach` | a hand or foot target too far away | move the actor nearer; `contacts` only for what is in reach |
| `float` | a `y` key on a figure that acts | take the `y` out; `jump` |
| `backward_joint`, `stiff_legs`, `bent_knees` | bone keys on legs | actions, or keys on `ik` feet |
| `frozen`, `still` | a held pose or card | a camera push to 1.05, `idle` |
| `text_brief` | the entry of the letters ate the time | an earlier `start`, fewer words |
| `text_cut` | the camera zooms, or the line is too long | `"space": "screen"`, a smaller size, `width` to wrap |
| `text_covered` | a figure or card lies over it | a layer of its own at the end of `layers` |
| `text_contrast` | light on light | a darker colour, or a plain shape behind it |
| `merged` | figure and ground have one colour | another `palette`, or an `outline` |
| `flicker`, `flash` | two keys one or two ticks apart, or a one-frame flash that is meant | hold it for 4 ticks; keep it when it is the frame of an impact |
| `blank` | nothing at the start or between two scenes | begin earlier, overlap by 4 ticks |
| `masked` | music too loud | `music.volume` 0.3 |
| `off_sync` | a sound at a number | bind it: `"start": "jab.contact"` |
| `loudness`, `silence` | no sound bed | `music`, or `auto` |

A `pop` or `unread` of something that is wholly transparent or behind other things at that tick (a bubble that goes back to the bottom) is harmless: hide it there with `"visible": false` and it is silent. `foot_slide` of somebody who hangs in the air is too.

A rig made entirely of solids without `roles` or `beast` is a prop. `bm critique` checks its motion, not its edges for sliding feet or its controls for overreaching limbs.

`low coverage` means that most of a motion was too short to judge, in fights usually: look at the strips there. A shadow or outline copy that you put behind a text is reported as `text_covered`: it lies behind its own letters.

Judge movement in stills:

```sh
bm render scene.json -o p.png --frame 52                                  # one still at full size
bm render scene.json -o sheet.png --sheet 6x4                             # 24 moments
bm render scene.json -o arc.png --frame 40 --onion 3:6 --trail ana/hand_l # an arc and its spacing
bm pose scene.json --frame 52 --actor ana                                 # numbers: bones, bounds, what is drawn over what
```

`--frame` takes a number. `python3 scripts/moment.py scene.json jab.contact` tells the tick of a name.

## Notes from `bm check`

Every note has a `level`, a `code`, a `path` (a JSON pointer to the place, such as `/actors/0/keys/3/bones/arm_l`), a `message` and often a `hint`. An error stops the render; a warning does not.

| Code | Meaning | What to do |
|---|---|---|
| `unknown_ref` | a name that nothing has; for `actions`, a rig without `roles` | take the name from the hint, which gives the nearest one; declare the layer, rig, beat or asset that is missing |
| `duplicate_id` | a name used twice, also by two packs | rename one; for packs use `as` or `override` |
| `cycle` | something that hangs on, uses or extends itself, holds what moves with it, or comes at another tick because of what it sets off | break the ring at the place that `path` names: give one of the two a tick, or another parent |
| `out_of_range` | a number outside its limits, or fields that do not fit together, or more pictures or sound than one scene can hold: 268 million pixels and an hour of stereo at 48 kHz (345.6 million samples), with 1 GiB of files. What several assets have in common counts once, by its content, but no more than 2 GiB are read to find that out | take a value from the range in the message; `bm features PART.FIELD` prints it. Make pictures as large as they are shown, not larger |
| `missing_attachment` | a name that neither the `default` skin nor every worn list of skins has | add a part of that name for the slot to the skin `default`, or correct the name |
| `bad_path` | path data that is no SVG path; the message has the byte offset | mend the data at that byte: a command letter first, then its numbers |
| `bad_color` | a colour that is neither `#rrggbb`, `#rrggbbaa` nor a `$name` of the palette | write all six or eight digits; names such as `red` and the short `#f00` are refused |
| `bad_weights` | mesh weights that do not add to 1 | divide the weights of that vertex by their sum |
| `bad_limit` | a minimum above its maximum | swap the two |
| `ik_chain_too_long` | more bones than lead to the tip | lower `length` to the count of bones from the base to `tip` |
| `ik_overlap` | two chains on one bone | shorten one chain, or take one out |
| `spring_overlap` | a spring on a bone that another spring, an IK chain, a lock or a connector already moves | leave that bone out of `bones` of the spring |
| `key_order` | keys not sorted by `t` | put them in the order of time |
| `duplicate_key` | one property keyed twice at a tick | merge the two keys, or move one by a tick |
| `bad_asset` | a file that cannot be read, is not what its `type` says or lies outside the folder of its pack | correct `path`, which counts from the scene file |
| `unsupported_font` | a font without TrueType outlines | take a `.ttf`, or `lib:round`, `lib:serif`, `lib:sans`, `lib:poster` |
| `empty_scene` | a warning: there is nothing to see | add an actor, `words` or an effect |
| `no_voice` | a warning: a line has no recording, so it is silent and may have another length | `bm voice scene.json`; without Vois it can stay |
| `dropped` | a warning: something is written that has no effect here, or that a file of another program cannot hold | take it out, or accept the loss |
| `rasterized` | in an export: a shape or a brush stroke became a picture | nothing, if a picture will do; `--allow-lossy` writes the file |
| `heavy` | a warning: some frame paints so much area that it takes over 2 seconds to draw at the size of the scene. An estimate from a few ticks | make the actor or effect smaller that the hint names, or draw fewer of it |

## When a command fails

The exit code says what kind of failure it was. With `--json`, it is one JSON object on the standard output, with a word in `error` and a `message`; for a scene, `notes` too.

| Exit code | Meaning | Who can mend it |
|---|---|---|
| `0` | done; warnings are still possible | |
| `1` | an invalid scene or file, or a fault or low coverage under `critique --strict` | you: read the notes, change the scene |
| `2` | wrong usage: a flag, a format or a path that the command does not take | you: `bm COMMAND --help` |
| `3` | reading or writing failed | you, or whoever owns the folder |
| `4` | the encoder: `ffmpeg` is missing or stopped | whoever installs `ffmpeg`; stills, GIF and APNG go without it |
| `5` | an export that would lose something | you: accept it with `--allow-lossy`, or change the scene |
| `6` | the voice service | the owner of the Vois account, in most cases |

| `error` | Exit | Meaning | What to do |
|---|---|---|---|
| `invalid_scene` | 1 | the scene has errors | `notes` lists them all: mend them in one go |
| `invalid_figure` | 1 | `bm rig` can make no rig of the picture | compare `joints` with the picture; `notes` names the joint |
| `bad_json` | 1 | the file is not JSON, or holds a field or a word that the format does not have, such as `"ease": "springy"`. It stops at the first one and has not looked at the rest yet | the message names the field and its place. A comma too many, or a word: the page of [every field](fields.md) lists the words that a field takes. Then check again |
| `bad_file` | 1 | a file of another program cannot be read, for one of the [reasons below](#why-a-file-of-another-program-is-refused) | save it again in that program |
| `bad_patch` | 1 | a step of a patch does not fit | compare its `path` with the scene; nothing was changed |
| `bad_id` | 1 | a name that no item of the library can have | rename it, or add the file as one item with `--name` |
| `bad_lock` | 1 | `lock.json` of the voices is damaged | mend it by hand; deleting it forgets what was paid for |
| `no_audio` | 1 | a `.wav` was asked for, but nothing sounds | add `"audio": {"auto": true}` |
| `not_found` | 1 | `bm features` knows no such word | take one of the words that it offers |
| `nothing` | 1 | a file without a rig, motion, path or asset to keep | add another file |
| `in_doubt` | 1 | the library holds something that cannot be read, so `gc` removed nothing | repair that item or take it out |
| `duplicate_output` | 1 | two things that `bm rig` writes would go into one file | give them different ids |
| `usage` | 2 | an argument is missing, unknown or wrong | the message says which |
| `gif_fps` | 2 | GIF holds 50 frames a second at most | render `.apng` or `.webm`, or lower `fps` |
| `outside_root` | 2 | a path outside the folder of `bm mcp --root` | keep all files of the scene in that folder |
| `too_long` | 2 | an answer that would be too large | ask for fewer ticks, or for one `actor` |
| `io` | 3 | a file or folder could not be read or written | check the path and the rights; `bm` makes no folders for you |
| `input_is_output` | 3 | the output would write over a file that the command reads | choose another output |
| `changed` | 3 | somebody changed the files that `bm skill --install` would replace | `--force` writes over them |
| `linked` | 3 | a folder of the library is a link | use the real folder |
| `mcp` | 3 | the MCP server lost its input or output | start it again |
| `encoder` | 4 | `ffmpeg` is missing or refused | read its words in the message; `ffmpeg -version` shows whether it is there |
| `png` | 4 | a picture could not be encoded | render a smaller size |
| `lossy` | 5 | the other format cannot hold everything | `notes` lists the losses; `--allow-lossy` accepts them |
| `no_vois` | 6 | Vois Studio was not found | install it, name its program in `$BM_VOIS`, or work [without it](sound.md#without-vois) |
| `vois` | 6 | Vois Studio answered with an error | its words stand in the message |
| `bad_take` | 6 | a recording came back that is no WAV | ask again with `--again ID` |
| `held` | 6 | a line was asked for before and may have been charged for | the owner decides; `--again ID` asks once more |
| `unsettled` | 6 | a charge at Vois is open | wait until it is settled, then `--settled` |

### Why a file of another program is refused

`bm import` names one of these, with the byte where it showed: `truncated` (it ends too early), `too_large`, `bad_magic` (not that kind of file), `unsupported` (a version that `bm` does not know), `bad_value`, `count_limit` (more parts than a file may have), `cycle` and `bad_reference` (parts that hang on themselves or on nothing), `trailing_bytes`, `bad_compression`, `bad_checksum` (damaged on the way). Save it again in its own program, or ask for another version.

A command writes all its files or none. When it fails, the files that were there are as they were, and nothing is left beside them. Only `bm voice` keeps what it has, because a recording may have been paid for.

## Notes from `bm critique`

`bm critique scene.json` watches the motion of every tick. Each finding names the actor, the part, the ticks (`to` is not included) and a hint. A `fault` is an error that a viewer sees; a `warning` can be a choice of style; a `note` says what was seen and is probably meant, such as a held title card, a sign that blinks again and again, or a foot that shifts between two poses. Legs, spine and head are found from the shape of the rig, never from bone names: draw the rest pose standing, and give each leg an `ik` entry with its `foot`.

| Code | Meaning | What to do |
|---|---|---|
| `foot_slide` | a foot moves along the ground, or along the support its contact names | move the actor at the clip's speed, or pin the foot with `contacts` |
| `pop` | a part, or a thing without a skeleton, jumps, turns or changes its size in one tick, or the body sinks and is back within a quarter of a second, and no `hold` key, swap or camera cut asks for it | spread the change over 3 ticks, fade the clip, or key it with `hold` |
| `overreach` | an IK target is further away than the limb is long | bring the target or the body closer |
| `float` | no foot is down for longer than the jump explains | put a foot down, shorten it, or jump higher |
| `slouch` | the line from hip to head leans over 20 degrees in a walk, nearly all the time that the figure stands, or by 22 to 48 degrees for 1.6 s while it stands; a deeper lean counts as a bow | bring the spine angles closer to upright |
| `bent_knees`, `stiff_legs` | the standing knee never gets straighter than 12 degrees, or both stay bent by 45 while the figure stands with its feet together; no knee bends in the swing | raise the hip over the standing foot; lift the foot that swings. For a `cast` figure that is old, sad or sneaking the bend is meant: leave the warning |
| `no_flight` | the speed of a run, but one foot is always down | shorten the time each foot is down, or slow the actor |
| `frozen` | a large figure does not move for 24 ticks; a thing stops in the middle of its way while the rest goes on, or in the middle of a turn | loop a clip that breathes, or add a blink; give the thing its next key |
| `linear` | a long turn at one speed with a dead stop | give its first key an `ease` |
| `off_screen`, `tiny` | the camera misses the figure, its head or its feet, or a thing rests partly outside, or a close shot ends at the neck (a shot from the waist up is fine); it stays under 3% of the frame's height | move the camera or the actor, zoom in, or hide it |
| `unread` | an attachment, expression or skin shows for under 3 ticks, or an eighth of a second below 24 fps | hold it longer |
| `backward_joint` | a joint of a leg bends against the way of its rest pose | set the `bend` of the leg's `ik`, or give its bones a `limit` |
| `footfall` | an animal with four legs walks with its feet landing out of order, such as two hind feet in a row or a hind foot and then the fore one across | land a hind foot, the fore foot of its side, then the other two, a quarter of the cycle apart; or use `move` |
| `legs_unknown` | no legs were found, so feet, walk and posture were not checked | add leg `ik`, or ignore it for a figure without legs |

`--strict` exits with 1 when there is a fault or low coverage, `--actor ID` reports on one actor, and `--frames A:B` watches a part. At most 200 findings are listed, the worst first; `dropped` counts the rest. Only what `--actor` and `--frames` ask for takes a place among them. A walk on the spot over a moving background counts as `foot_slide`.

`--json` adds `metrics` for each character. Lengths are in leg lengths, so rigs compare, and a number that the scene does not show is null.

| Field | Meaning |
|---|---|
| `legs`, `leg_length` | how many were found, and their length in pixels |
| `stride`, `cadence` | landing to landing of one foot, and steps a minute |
| `contact` | share of the time that a foot is down while the actor travels; about 0.6 in a walk, under 0.5 in a run |
| `mean_speed`, `top_speed` | leg lengths a second |
| `hip_rise` | how far the hip goes up and down within a step |
| `lean` | mean degrees from hip to head off the vertical, positive to the right |
| `in_frame` | share of its visible ticks that the actor is on screen |

### What was not judged

A report without faults is worth as much as was looked at, so every report ends with its `coverage`: for each check the ticks it judged of those it was due for, and each stretch that it passed over, with the reason. Plain `critique` says there that it did not look or listen. When most of what a moving actor does was not judged, the report says `low coverage`, and `--strict` fails. Reasons that the scene gives itself, such as a sneaking walk, are listed but do not count against it.

In JSON, `coverage` has `checks` (`check`, `judged`, `due`), `skipped` (`check`, `actor`, `from`, `to`, `why`), `more` (how many are not listed) and `weak` (the actors).

## Looking and listening: `--full`

`bm critique scene.json --full` draws every frame small, draws texts and figures again with and without them, and listens to the finished mix. It needs no other program. Findings have the same form, with a `place` in canvas pixels where there is one.

| Code | Meaning | What to do |
|---|---|---|
| `flicker`, `flash` | a part of the picture, or most of it, changes and is back after 1 to 3 ticks; the camera cuts away and back | remove the key that the hint names, or hold it for 4 ticks |
| `blank`, `still` | only the background shows; not one pixel changes for 2 s | bring something in, keep something alive, or cut the time |
| `threads` | drops of a liquid that lie apart hang together for a moment | lower `smoothing` or raise `threshold` |
| `text_cut`, `text_covered` | a text is partly or never in the frame; it lies behind something, or on another text | move it, or raise its layer or `z` |
| `text_small`, `text_contrast` | letters under 1.6% of the frame's height; less than 3 to 1 against what is really behind them | enlarge it; change a colour, or put a plain shape between |
| `caption_lost` | a spoken line has no text, or its text leaves over half a second before the voice, though other lines have one | show the text as long as the line, or set `captions: true` |
| `text_brief` | shorter than 0.25 s plus 1 s for each 25 characters; a caption that another one keeps from the screen | hold it, or use fewer words |
| `merged` | over 60% of a figure has the colour of what is behind it | change the palette, or add an `outline` or `glow` |
| `clipped`, `dropout`, `click` | a recording with flat peaks; a hole in it; a wave that breaks off at a start, an end, a loop or inside. `part` names the track, also under other sounds | export the file again; add a short fade |
| `loudness`, `silence` | the mix is far from -14 LUFS; nothing is heard for 3 s | raise `volume`; let something run on |
| `masked` | words, in a line or in any track that sounds like a voice, less than 6 dB over the other sounds in the band of speech | `duck` under `lines`, or lower the music |
| `off_sync` | a written sound or a voice more than 45 ms before or 90 ms after its blow, footfall, bounce or landing; a mouth that opens before or after its voice, or stays shut through a line. Closed lips before a line and in its pauses are no speech | move it by the ticks in the hint, or bind it to a beat |
| `unheard` | a blow, an explosion, a bounce or most footfalls without any sound; a mouth that moves while nobody speaks | set `auto`, or add a sound there |

`--strips DIR` writes up to 6 pictures of 12 consecutive frames, cut around the worst findings and the fastest moments. The report names each one with its ticks. **Look at them**: they show what a still for every second misses. The MCP tool `critique` takes `"full": true` and answers with the same JSON and the pictures themselves. For programs, `bm.critique.watch`, `bm.look` and `bm.listen` are the same judges as functions.

**It measures defects, not taste.** It does not know whether a pose is strong, a joke lands or the music fits. No fault means that nothing broke, not that it is good.

It misses faults, so a report without any does not replace a look at the strips. Known not to be caught: a flicker behind something that moves there as well, unless an actor's own `visible`, `opacity`, `tint` or `z` makes it; flicker under sparks, puffs, bolts and beams; flicker of small things, thin lines or fine patterns while the camera moves. Where it goes more than about 1/300 of the frame's width in a tick (1/180 in an upright 9:16 frame), larger things that blink are still found, but `coverage` does not call the tick judged. In a slower move, things under about 3% of the width (6% in an upright frame) may be missed, and stripes 3 px wide with gaps of 1 px can be called a flicker, even as a fault, that is none; something of less than 0.1% of the picture is not looked for at all; props that melt into the background; a hole under other sounds; a sound that belongs to nothing the scene knows, such as a hit in a song; a mouth that is not a slot called `mouth` or the one of `speech`; two texts that share an actor and lie on each other; threads that are drawn as shapes, not by a `liquid`, and short thin ones between drops, while a splash that parts can be told as `threads` without need; a blade or a hand that strikes something by keys, without a sound; a thing that changes only by `trim` for a tick, which is told as `flicker`; a slump under 1.6 s; two lips or sounds out of step by less than about 200 ms.

**How much it catches.** Another agent planted faults in scenes that the author of these checks never saw, and the build of 31 December 2026 (`2e7d95b`) was graded on them once. It caught 26 of 57 clear faults and 12 of 30 borderline ones, and said nothing about 27 of 30 clean scenes. So "0 faults" means that none of the faults it knows was found, not that the film is good.

- **Mostly caught:** sliding feet, bent knees, slouching, flicker, flashes, blank frames, small, faint and brief texts, lost captions, clicks, gaps, clipping, a voice under music, mouths out of step.
- **Mostly missed:** sounds that come early, late or not at all, liquid drops that hang on threads, jumps of single parts, text partly covered, a figure that floats above the ground, a prop that leaves the hand, juddering motion, a jerking camera, jumps in loudness, a voice that is cut off, a caption with other words than the voice.
