# Error codes, warnings and findings

Read this when `bm check` or `bm critique` reports something, when a command fails, or when you want to know how far to trust the critic.

Contents: [Where to start](#where-to-start) · [Errors and warnings from `bm check`](#errors-and-warnings-from-bm-check) · [Command errors](#command-errors) · [Findings from `bm critique`](#findings-from-bm-critique) · [Full critique: `--full`](#full-critique---full)

## Where to start

1. Run `bm check` until it reports nothing. An unknown field or word stops it at once (`bad_json`), so those come one at a time; after that it lists every error in one run. `no_voice` is only a warning.
2. Run `bm critique scene.json --full --strips look`. Fix every `fault`. Read every `warning` and decide.
3. Look at a contact sheet, then at the strips, then at one full-size still for each text and each contact. The critic measures defects, not taste: only your eyes can tell whether a frame is empty, a pose is weak or a joke falls flat.
4. Change the scene and start again at 1. Two or three rounds are normal. Stop when a round changes nothing a viewer would see.

The most common findings, and the first fix to try:

| Finding | Usual cause | First fix |
|---|---|---|
| `foot_slide` | `x` keys under a walking clip | use a `move` action |
| `pop` | two things move the same limb at once, or a key follows directly after an action | start the second one 4 to 8 ticks later, or remove the key |
| `overreach` | the target of a hand or foot is too far away | move the actor closer; use `contacts` only for things within reach |
| `float` | a `y` key on a figure that acts | remove the `y`; use `jump` |
| `backward_joint`, `stiff_legs`, `bent_knees` | bone keys on the legs | use actions, or keys on the `ik` feet |
| `frozen`, `still` | a held pose or title card | push the camera in to 1.05, or add `idle` |
| `text_brief` | the entrance animation uses up the reading time | start earlier, or use fewer words |
| `text_cut` | the camera zooms in, or the line is too long | `"space": "screen"`, a smaller size, or `width` to wrap the text |
| `text_covered` | a figure or card is in front of the text | put the text on its own layer at the end of `layers` |
| `text_contrast` | light text on a light background | a darker colour, or a plain shape behind the text |
| `merged` | figure and background have the same colour | another `palette`, or an `outline` |
| `flicker`, `flash` | two keys one or two ticks apart, or an intended one-frame flash | hold it for 4 ticks; keep it if it is the frame of an impact |
| `blank` | nothing on screen at the start or between two scenes | start earlier, or overlap by 4 ticks |
| `masked` | the music is too loud | `music.volume` 0.3 |
| `off_sync` | a sound starts at a fixed tick | tie it to the moment: `"start": "jab.contact"` |
| `loudness`, `silence` | there is no background sound | add `music`, or `auto` |

Three findings you can ignore or silence:

- A `pop` or `unread` on something fully transparent or hidden at that tick is harmless. Set `"visible": false` there to silence it. The same goes for `foot_slide` on a figure that hangs in the air.
- `low coverage` means that most of a movement was too short to judge. This is normal in fights: look at the strips there.
- A shadow or outline copy that you put behind a text is reported as `text_covered`, because it sits behind its own letters.

A rig made entirely of solids, without `roles` or `beast`, counts as a prop. `bm critique` checks its motion, but not its edges for sliding feet or its controls for overreaching limbs.

To judge movement from stills:

```sh
bm render scene.json -o p.png --frame 52                                  # one still at full size
bm render scene.json -o sheet.png --sheet 6x4                             # 24 moments
bm render scene.json -o arc.png --frame 40 --onion 3:6 --trail ana/hand_l # an arc and its spacing
bm pose scene.json --frame 52 --actor ana                                 # numbers: bones, bounds, drawing order
```

`--frame` takes a number. `python3 scripts/moment.py scene.json jab.contact` prints the tick of a named moment.

## Errors and warnings from `bm check`

Each entry has a `level`, a `code`, a `path` (a JSON pointer such as `/actors/0/keys/3/bones/arm_l`), a `message` and often a `hint`. Errors block rendering; warnings do not.

| Code | Meaning | Fix |
|---|---|---|
| `unknown_ref` | unknown reference: nothing in the scene has this name. On `actions`, the rig has no `roles` | use the name in the hint, which is the closest match, or define the missing layer, rig, beat or asset |
| `duplicate_id` | duplicate id: two things share a name, possibly across two packs | rename one; for packs, use `as` or `override` |
| `cycle` | circular dependency: something is attached to itself, uses or extends itself, or has a start time that depends on itself | break the loop at `path`: give one of the two a fixed tick or another parent |
| `out_of_range` | a number is outside its limits, two fields contradict each other, or the scene needs too much memory: 268 million pixels of pictures, an hour of stereo sound at 48 kHz (345.6 million samples) or 1 GiB of files. Assets with the same content count once, as long as no more than 2 GiB have to be read to compare them | use a value within the range in the message; `bm features PART.FIELD` prints it. Do not make pictures larger than they appear on screen |
| `missing_attachment` | the name is not in the `default` skin, nor in every list of skins that an actor wears | add a part with that name for the slot to the `default` skin, or correct the name |
| `bad_path` | invalid SVG path data; the message gives the byte offset | correct the data at that byte: a command letter first, then its numbers |
| `bad_color` | invalid colour: not `#rrggbb`, `#rrggbbaa` or a `$name` from the palette | write all six or eight digits; names such as `red` and short forms such as `#f00` are not accepted |
| `bad_weights` | the mesh weights of a vertex do not add up to 1 | divide each weight by their sum |
| `bad_limit` | the minimum is greater than the maximum | swap them |
| `ik_chain_too_long` | `length` is greater than the number of bones that lead to `tip` | reduce `length` |
| `ik_overlap` | two IK chains share a bone | shorten or remove one of them |
| `spring_overlap` | a spring uses a bone that another spring, an IK chain, a lock or a connector already moves | remove that bone from the spring's `bones` |
| `key_order` | the keys are not in order of `t` | sort them by time |
| `duplicate_key` | one property has two keys at the same tick | merge the keys, or move one by a tick |
| `bad_asset` | the file cannot be read, does not match its `type`, or lies outside the folder of its pack | correct `path`, which is relative to the scene file |
| `unsupported_font` | the font has no TrueType outlines | use a `.ttf` file, or `lib:round`, `lib:serif`, `lib:sans` or `lib:poster` |
| `empty_scene` | warning: the scene has nothing to show | add an actor, `words` or an effect |
| `no_voice` | warning: a line has no recording yet, so it is silent and its length is an estimate | run `bm voice scene.json`; without Vois you can leave it |
| `dropped` | warning: a setting has no effect here, or a file of another program cannot hold it | remove it, or accept the loss |
| `rasterized` | in an export: a shape or brush stroke was turned into a picture | nothing, if a picture will do; `--allow-lossy` writes the file |
| `heavy` | warning: a frame paints so much area that it is expected to take over 2 seconds to draw at full size. The estimate is based on a few ticks | make the actor or effect named in the hint smaller, or draw fewer of them |

## Command errors

The exit code tells you what kind of failure it was. With `--json`, the command prints one JSON object to standard output: a word in `error`, a `message`, and for scenes the list in `notes`.

| Exit code | Meaning | Who can fix it |
|---|---|---|
| `0` | success; there may still be warnings | |
| `1` | invalid scene or file; with `critique --strict`, also a fault or low coverage | you: read `notes` and change the scene |
| `2` | wrong usage: an unknown flag, format or path | you: run `bm COMMAND --help` |
| `3` | reading or writing failed | you, or whoever owns the folder |
| `4` | the video encoder failed: `ffmpeg` is missing or stopped | whoever can install `ffmpeg`; stills, GIF and APNG work without it |
| `5` | the export would lose something | you: accept it with `--allow-lossy`, or change the scene |
| `6` | the voice service failed | usually the owner of the Vois account |

A command writes all of its files or none. If it fails, existing files stay as they were and nothing is left behind. The exception is `bm voice`, which keeps the recordings it already has, because they may have cost money.

| `error` | Exit | Meaning | Fix |
|---|---|---|---|
| `invalid_scene` | 1 | the scene has errors | `notes` lists all of them: fix them in one go |
| `invalid_figure` | 1 | `bm rig` cannot build a rig from the picture | compare `joints` with the picture; `notes` names the joint |
| `bad_json` | 1 | the file is not valid JSON, or it contains an unknown field or word, such as `"ease": "springy"`. `bm` stops at the first one, so there may be more | the message gives the field and its position. Look for an extra comma, or look up the words that the field accepts in [every field](fields.md). Then check again |
| `bad_file` | 1 | a file from another program cannot be read, for one of [these reasons](#import-errors) | save it again in that program |
| `bad_patch` | 1 | a step of the patch does not match the scene | compare its `path` with the scene; nothing was changed |
| `bad_id` | 1 | the name is not allowed for a library item | rename it, or add the whole file as one item with `--name` |
| `bad_lock` | 1 | `lock.json` in the voice folder is damaged | repair it by hand; deleting it loses the record of what was paid for |
| `duplicate_output` | 1 | `bm rig` would write two things to the same file | give them different ids |
| `no_audio` | 1 | you asked for a `.wav`, but the scene has no sound | add `"audio": {"auto": true}` |
| `not_found` | 1 | `bm features` found nothing for the word | try one of the words that it suggests |
| `nothing` | 1 | the file contains no rig, motion, path or asset to add to the library | add another file |
| `in_doubt` | 1 | the library contains something unreadable, so `bm lib gc` removed nothing | repair or remove that item |
| `usage` | 2 | an argument is missing, unknown or wrong | the message says which one |
| `gif_fps` | 2 | the scene has more than 50 frames a second, which GIF does not support | render `.apng` or `.webm`, or lower `fps` |
| `outside_root` | 2 | the path is outside the folder given to `bm mcp --root` | keep all files of the scene in that folder |
| `too_long` | 2 | the answer would be too large | ask for fewer ticks, or for one `actor` |
| `io` | 3 | a file or folder could not be read or written | check the path and the permissions; `bm` does not create folders |
| `input_is_output` | 3 | the output would overwrite a file that the command reads | choose another output |
| `changed` | 3 | `bm skill --install` found files that someone has edited | `--force` overwrites them |
| `linked` | 3 | a library folder is a symbolic link | use the real folder |
| `mcp` | 3 | the MCP server lost its input or output | restart it |
| `encoder` | 4 | `ffmpeg` is missing or reported an error | read its output in the message; `ffmpeg -version` shows whether it is installed |
| `png` | 4 | a picture could not be encoded | render at a smaller size |
| `lossy` | 5 | the target format cannot hold everything in the scene | `notes` lists the losses; `--allow-lossy` accepts them |
| `no_vois` | 6 | Vois Studio was not found | install it, set `$BM_VOIS` to its program, or work [without it](sound.md#without-vois) |
| `vois` | 6 | Vois Studio returned an error | the message contains it |
| `bad_take` | 6 | the recording that came back is not a WAV file | request it again with `--again ID` |
| `held` | 6 | the line was requested before and may already have been charged | let the user decide; `--again ID` requests it once more |
| `unsettled` | 6 | a charge at Vois is still open | wait until it is settled, then use `--settled` |

### Import errors

When `bm import` cannot read a file, it gives one of these reasons and the byte offset: `truncated` (the file ends too early), `too_large`, `bad_magic` (wrong file type), `unsupported` (unknown version), `bad_value`, `count_limit` (too many parts), `cycle` and `bad_reference` (parts that refer to themselves or to nothing), `trailing_bytes`, `bad_compression` and `bad_checksum` (damaged file). Save the file again in its own program, or ask for another copy.

## Findings from `bm critique`

`bm critique scene.json` checks the motion at every tick. Each finding names the actor, the part and the ticks (`to` is exclusive) and gives a hint. There are three levels:

- `fault`: an error that a viewer will see;
- `warning`: possibly a choice of style;
- `note`: something that is probably intended, such as a held title card, a sign that keeps blinking, or a foot that shifts between two poses.

`bm` finds legs, spine and head from the shape of the rig, never from bone names. Draw the rest pose standing, and give each leg an `ik` entry with its `foot`.

| Code | Meaning | Fix |
|---|---|---|
| `foot_slide` | a planted foot slides along the ground, or along the surface that its contact names | move the actor at the speed of the clip, or pin the foot with `contacts` |
| `pop` | something jumps, turns or changes size within one tick, or the body drops and recovers within a quarter of a second, without a `hold` key, a swap or a camera cut to explain it | spread the change over 3 ticks, fade the clip, or use a `hold` key |
| `overreach` | an IK target is farther away than the limb is long | move the target or the body closer |
| `float` | no foot touches the ground for longer than a jump would explain | put a foot down, shorten the gap, or jump higher |
| `slouch` | the figure leans too far: over 20 degrees from hip to head for a whole walk or nearly all the time it stands, or 22 to 48 degrees for 1.6 s while standing. A deeper lean counts as a bow | bring the spine closer to upright |
| `bent_knees` | the supporting knee never gets straighter than 12 degrees, or both knees stay bent by 45 degrees while the figure stands with its feet together | raise the hip over the supporting foot. If a `cast` figure is old, sad or sneaking, the bend is intended: ignore the warning |
| `stiff_legs` | no knee bends while the leg swings forward | lift the swinging foot |
| `no_flight` | the figure moves at running speed, but one foot is always on the ground | shorten the time each foot is down, or slow the actor |
| `frozen` | a large figure does not move for 24 ticks, or something stops halfway or mid-turn while the rest goes on | loop a breathing clip or add a blink; give the thing its next key |
| `linear` | a long turn at constant speed that stops dead | put an `ease` on its first key |
| `off_screen` | the camera misses the figure, its head or its feet, a thing comes to rest partly outside the frame, or a close shot cuts at the neck. A shot from the waist up is fine | move the camera or the actor |
| `tiny` | the figure stays below 3% of the frame's height | zoom in, or hide it |
| `unread` | an attachment, expression or skin is visible for less than 3 ticks, or less than an eighth of a second below 24 fps | hold it longer |
| `backward_joint` | a leg joint bends the wrong way compared with its rest pose, or a knee bends against the way a turning figure faces | set `bend` on the leg's `ik`, or give its bones a `limit` |
| `footfall` | a four-legged animal puts its feet down in the wrong order, such as both hind feet in a row | land a hind foot, then the front foot of the same side, then the other two, a quarter of the cycle apart; or use `move` |
| `legs_unknown` | no legs were found, so feet, walk and posture were not checked | add `ik` for the legs, or ignore it if the figure has none |

`--strict` exits with 1 on a fault or low coverage. `--actor ID` limits the report to one actor, `--frames A:B` to a range of ticks. The report lists at most 200 findings, the worst first; `dropped` counts the rest. Walking on the spot over a moving background is reported as `foot_slide`.

`--json` adds `metrics` for each character. Lengths are measured in leg lengths, so you can compare rigs. A value that the scene does not show is null.

| Field | Meaning |
|---|---|
| `legs`, `leg_length` | the number of legs found, and their length in pixels |
| `stride`, `cadence` | the distance between two landings of one foot, and the steps per minute |
| `contact` | the share of time that a foot is down while the actor travels: about 0.6 in a walk, below 0.5 in a run |
| `mean_speed`, `top_speed` | leg lengths per second |
| `hip_rise` | how far the hip moves up and down within a step |
| `lean` | the average angle from hip to head off the vertical, positive to the right |
| `in_frame` | the share of its visible ticks that the actor is on screen |

### Coverage

A report without faults only tells you about what was checked. Every report therefore ends with its `coverage`: for each check, how many ticks it judged out of those it should have, and which stretches it skipped and why. Without `--full`, it states that picture and sound were not checked. If most of an actor's movement was not judged, the report says `low coverage`, and `--strict` fails. Skips with a reason in the scene, such as a sneaking walk, are listed but do not count.

In JSON, `coverage` contains `checks` (`check`, `judged`, `due`), `skipped` (`check`, `actor`, `from`, `to`, `why`), `more` (how many skips are not listed) and `weak` (the actors with low coverage).

## Full critique: `--full`

`bm critique scene.json --full` also draws every frame at a small size, draws texts and figures again with and without them, and listens to the finished mix. It needs no other program. The findings have the same form, plus a `place` in canvas pixels where that applies.

| Code | Meaning | Fix |
|---|---|---|
| `flicker` | part of the picture changes and changes back within 1 to 3 ticks | remove the key named in the hint, or hold it for 4 ticks |
| `flash` | most of the picture, or the camera, changes and changes back within 1 to 3 ticks | remove the key named in the hint, or hold it for 4 ticks |
| `blank` | only the background is visible | bring something in earlier, or shorten the gap |
| `still` | not a single pixel changes for 2 s | keep something moving, or shorten the hold |
| `threads` | separate drops of a liquid are briefly joined by threads | lower `smoothing`, or raise `threshold` |
| `text_cut` | a text is partly or never inside the frame | move it, make it smaller, or wrap it |
| `text_covered` | a text is behind something, or overlaps another text | move it, or raise its layer or `z` |
| `text_small` | the letters are smaller than 1.6% of the frame's height | enlarge them |
| `text_contrast` | the contrast between the letters and what is really behind them is below 3 to 1 | change a colour, or put a plain shape between them |
| `caption_lost` | a spoken line has no text on screen, or its text disappears more than half a second before the voice ends, although other lines have one | show the text as long as the line lasts, or set `captions: true` |
| `text_brief` | a text is on screen for less than 0.25 s plus 1 s for every 25 characters, or a caption is pushed off by the next one | hold it longer, or use fewer words |
| `merged` | over 60% of a figure has the same colour as what is behind it | change the palette, or add an `outline` or `glow` |
| `clipped` | a recording is distorted: its peaks are cut flat. `part` names the track | export the file again at a lower level |
| `dropout` | a recording has a gap | export the file again |
| `click` | a sound starts, ends, loops or breaks off abruptly and clicks | add a short fade |
| `loudness` | the mix is far from -14 LUFS | raise `volume` |
| `silence` | nothing is heard for 3 s | let a sound or the music continue |
| `masked` | speech is less than 6 dB above the other sounds in the frequency range of the voice | use `duck` under `lines`, or lower the music |
| `off_sync` | a sound or voice comes more than 45 ms before or 90 ms after its blow, footfall, bounce or landing, or the mouth does not open and close with the voice | move it by the ticks in the hint, or tie it to a beat |
| `unheard` | a blow, an explosion, a bounce or most footfalls have no sound, or a mouth moves while nobody speaks | set `auto`, or add a sound there |

`--strips DIR` writes up to 6 pictures, each with 12 consecutive frames around the worst findings and the fastest movements. The report names each file with its ticks. **Look at them**: they show what one still per second misses. The MCP tool `critique` takes `"full": true` and returns the same JSON together with the pictures. In Blood, the same checks are available as `bm.critique.watch`, `bm.look` and `bm.listen`.

### What the critic misses

**It measures defects, not taste.** It cannot tell whether a pose is strong, a joke lands or the music fits. It also misses defects, so a clean report does not replace a look at the strips.

In one test, another agent planted faults in scenes unknown to the author of these checks (build `2e7d95b`, 31 December 2026). `bm critique` found 26 of 57 clear faults and 12 of 30 borderline ones, and reported nothing on 27 of 30 clean scenes. "0 faults" means that it found none of the faults it knows, not that the video is good.

- **Mostly found:** sliding feet, bent knees, slouching, flicker, flashes, blank frames, small, faint or brief texts, missing captions, clicks, gaps, clipping, a voice drowned by music, mouths out of sync.
- **Mostly missed:** sounds that come early, late or not at all; threads between liquid drops; single parts that jump; partly covered text; a figure that floats above the ground; a prop that leaves the hand; juddering motion; a jerky camera; jumps in loudness; a voice that is cut off; a caption that differs from the spoken words.

Known limits:

- **Flicker** is not found behind something that moves there too, unless the actor's own `visible`, `opacity`, `tint` or `z` causes it, nor under sparks, puffs, bolts and beams, nor below 0.1% of the picture.
- **Flicker during camera moves:** small things, thin lines and fine patterns are missed. When the camera moves faster than about 1/300 of the frame's width per tick (1/180 in a 9:16 frame), larger things that blink are still found, but the tick does not count as judged. In slower moves, things narrower than about 3% of the width (6% in 9:16) may be missed, and stripes 3 px wide with 1 px gaps can be reported as flicker by mistake. A thing that changes only by `trim` for one tick is also reported as `flicker`.
- **Figures and props:** a prop that blends into the background, and a slump shorter than 1.6 s, are not reported.
- **Sound:** a gap under other sounds, a sound that belongs to nothing in the scene (such as a hit within a song), a blade or hand that strikes by keys without a sound, and two mouths or sounds that are less than about 200 ms out of sync are not reported.
- **Mouths** are only checked in a slot called `mouth` or the one named in `speech`.
- **Texts** of the same actor that overlap each other are not reported.
- **Threads** are only checked in a `liquid`, and short thin ones are missed. A splash that breaks up can be reported as `threads` by mistake.
