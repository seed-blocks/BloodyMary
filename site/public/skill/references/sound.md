# Voices, sound, music and lip sync

Read this when the video needs voices, captions, music, sound effects or lip sync.

Contents: [Where to start](#where-to-start) · [Sound](#sound) · [Voices](#voices) · [Lip sync](#lip-sync)

## Where to start

- **Voice:** Vois Studio, by `lines` and `bm voice`. Voice before polish: real lengths move the ticks.
- **How much text:** English runs at about 2.5 words a second: 10 s hold 20 to 22 words, 30 s about 65. Short sentences, one thought each, numbers as they are said.
- **One line for each thing that something waits for.** `"start": "wait"` works; a word inside a line has no name.
- **Pauses:** `gap` 6 to 10 within a thought, 14 to 24 before a turn or a joke.
- **Levels:** music `volume` 0.3 to 0.45 under a voice, 0.6 to 0.8 alone; `auto_volume` 0.4 to 0.6, less with much type, since each letter pops. The mix is brought to -14 LUFS by itself, so only the proportions count. Critique says `masked` when words are less than 6 dB over the rest.
- **A video without a voice still needs sound:** `"auto": true` and `music` is the least; `silence` reports 3 s of nothing.
- **Music:** `playful` for how-tos and jokes, `calm` for data and products, `heroic` for launches, `tender` for stories, `tense` for fights (`tempo` 125 to 140), `dark` for danger. It is simple synthesised music; a brand video deserves your user's own track.
- **Three written sounds are enough** beside `auto`: one that leads in, one on the main moment, one at the end. A `whoosh` peaks at half its length, a `riser` at its end: start them that much earlier.
- **You cannot hear it.** `bm render scene.json -o mix.wav` lists every sound with its tick: read that list against the picture.
- **There is no splash, bark, creak or voice of a crowd.** Water is a short `rain` with two or three `pop`s of different `pitch`; the rest needs a file. `length` of a sound is in ticks. Let `rain`, `wind` and `fire` run on 2 s after the video ends, because they fade out at their end.
- **Captions:** on, for anything that runs on a phone. Keep the lowest 15% free of feet, faces and words. Their place cannot be changed; when they would lie on someone, leave them out and write each line as `words` with `start` and `end`.

### Which sound to use

| Sound | For |
|---|---|
| `whoosh` | something large passes or a card flies in; start it 6 ticks before |
| `riser`, `sub_drop` | the 1 to 2 s before a reveal; the moment itself |
| `boom`, `hit` | an explosion or a title that lands; a blow |
| `hit` twice, `pitch` -6, 6 ticks apart | a knock at a door |
| `pop`, `click` | a small thing appears; a button |
| `chime`, `magic` | success, a logo; a transformation |
| `sword`, `cloth`, `step` | only when `auto` does not hear them already |
| `type`, `glitch` | text that types itself; a fault or a digital cut |
| `drone`, `heartbeat` | a bed under tension; a decision that takes time |
| `wind`, `rain`, `fire` | what the picture shows, quietly, `volume` 0.2 to 0.4, for the whole shot |

### Without Vois

Not installed, no plan, a cloud machine: do not stop, and do not fake it. In this order:

1. recordings that your user has: a `track`, and `"say": [{"track": "vo", "text": "..."}]` on the actor for the mouth;
2. another voice program that is there (macOS `say -o line.aiff`), one file for each line, and say so: it sounds like a draft;
3. keep the `lines`: captions show and mouths move without a recording. Tell your user that the video is silent there and that `bm voice scene.json` finishes it.

## Sound

`audio` gives a scene sound. `bm render scene.json -o mix.wav` writes the mix alone and lists every sound in it, with its tick; MP4 and WebM get it by themselves, and `--mute` leaves it out. The mix is as long as the frames, at about -14 LUFS, with true peaks of -2 dBTP, so that the encoded sound of a video stays under -1 dBTP. `audio.volume` turns the finished mix down, peaks and all; over 1 it presses the mix harder against that ceiling, which then goes down to -3. `examples/sound.json` shows all of it.

<!-- try {"canvas":{"width":640,"height":360},"duration":240,"beats":{"impact":60},"layers":[{"id":"main"}],@} -->
```json
{
  "assets": [{"id": "song", "type": "audio", "path": "examples/assets/tone.wav"}],
  "audio": {
    "volume": 1, "room": 0.5, "auto": true,
    "tracks": [{"id": "song", "asset": "song", "start": 0, "offset": 24, "duration": 240, "volume": 0.6, "pan": -0.2,
                "fade_in": 12, "fade_out": 24, "loop": false, "duck": {"under": "lines", "amount": 0.6},
                "keys": [{"t": 96, "volume": 0.6, "ease": "inout"}, {"t": 120, "volume": 0.2}]}],
    "sounds": [{"start": "impact", "type": "boom", "pitch": -2, "length": 80, "volume": 1, "pan": 0.3, "brightness": 0.5, "seed": 1}],
    "music": {"mood": "heroic", "key": "D minor", "tempo": 110, "layers": ["pad", "bass", "drum"], "volume": 0.7}
  }
}
```

- **`tracks`** play files. WAV needs nothing; other formats need `ffmpeg`. Sounds can come from packs and the library like every asset. Times are ticks. `offset` skips the beginning of the file, `pan` runs from -1 to 1, and `duck` makes room while another track, or everything in `lines`, is heard.
- **`sounds`** are made from nothing: `whoosh`, `hit`, `boom`, `sword`, `step`, `cloth`, `wind`, `rain`, `fire`, `drone`, `riser`, `sub_drop`, `click`, `pop`, `chime`, `type`, `glitch`, `magic`, `heartbeat`. `pitch` is in semitones. Another `seed` is another take of the same sound. A `whoosh` is loudest after half its length and a `riser` at its end, so start them before the moment they lead to.
- **`auto`** adds sounds that fit what is seen: footfalls, fast swings, blows, camera impacts, effects, wind, words that fly in and characters that are typed, each from its side of the picture. `auto_volume` sets them all.
- **`music`** is composed from a `mood` (`calm`, `tense`, `heroic`, `dark`, `playful`, `tender`); `key`, `tempo` and `layers` are optional. A bar starts on every named beat of the scene that is four quarter notes or more from the last one, and the tempo bends a little for it; `"hits": false` turns that off. It makes room for `lines` by itself. Or write `notes`: `{"t": 24, "note": "F#3", "length": 12, "instrument": "pluck", "velocity": 0.8}`, with `pluck`, `pad`, `bass`, `bell`, `lead` and `drum`; a drum's note can be `kick`, `snare`, `hat`, `tom` or `crash`.
- **`room`** is how much of a hall is heard behind sounds and music. Tracks and voices stay dry.

## Voices

`lines` are spoken by [Vois Studio](https://vois.so):

<!-- try {"canvas":{"width":1280,"height":720},"duration":200,"place":"room",@} -->
```json
{
  "voice": {"provider": "vois", "voice": "narrators_ai_voices/morgan_vale", "engine": "fast", "language": "English"},
  "captions": true,
  "lines": [
    {"id": "hello", "start": 12, "text": "Did you hear that?", "actor": "hero"},
    {"id": "wait", "gap": 8, "text": "Wait here.", "actor": "hero", "voice": "npcs_ai_voices/blacksmith_bruno", "volume": 1}
  ],
  "actors": [{"id": "hero", "cast": "hero", "keys": [{"t": "hello.end+4", "expression": "surprised"}]}]
}
```

1. `bm voice --list` prints the voices and their engines.
2. `bm voice scene.json --dry-run` says what it would make and how many characters that is.
3. `bm voice scene.json` makes the recordings that are missing. It starts Vois Studio's service when it is not running, and stops it again.

Write `take` as an integer from 1 to 99, not a string. Leave it out for take 1. Give a voice a nonempty name, or leave the line's `voice` out to use the scene's. `bm check` and `bm voice` point to malformed recording fields before reading the recording ledger or asking for any lines.

Every line is a **beat**: `hello` is its first tick and `hello.end` the tick after its last, so keys, sounds, shots and other lines can follow the voice. A line without `start` follows the line before it after `gap` ticks. Vois Studio gives no times for single words, so make one line for each thing that something else waits for.

Recordings lie in `.bm/voice` beside the scene, named by a hash of the text, voice, engine, language, direction and take, with their lengths in `lock.json`. Nothing but `bm voice` ever calls the service, and it makes a line that is there never again. Keep `lock.json` with the scene. Until then `check`, `pose` and `render` guess a line's length from its letters and warn with `no_voice`. Run them again after `bm voice`, because the ticks move.

**Direction.** The engines `omni` and `craft` follow a written `direction` of up to 500 characters: `"voice": {"voice": "ID", "engine": "omni", "direction": "Warm and unhurried, like a friend at a kitchen table."}`. A line can have a `direction` of its own, and `""` takes the voice's away. Say how it sounds (pace, emotion, tone, loudness), not what happens in the scene. The other engines ignore it, and `bm check` warns with `dropped`. `bm voice --list` shows the engines of each voice in brackets.

A direction is a wish, not a setting. In our one trial the line became slower, but the pause that was asked for did not come: for a pause that must be there, write two lines with a `gap`.

**Takes.** `"take": 2` on a line makes another recording of the same words and keeps the first: go back to `1`, and nothing is made. `lock.json` has the seconds and the loudness of every take, so they can be compared, and a changed `direction` keeps the old recording too. `--again hello` is different: it asks once more for a line whose recording is lost.

With a Vois subscription a line that failed is simply asked for again by the next `bm voice`. Where each recording costs a credit, `bm voice` never asks for a line twice by itself, not even after a crash, a timeout or when a recording was deleted: it stops, and `--again hello` is your word to have that line made, and perhaps charged for, once more. While Vois has a charge that is not settled it asks for nothing; `--settled` goes on when `vois-cli status` is too old to say that it is. This guard counts for one scene folder: a copy without `.bm/voice` knows nothing of what was paid for.

Writing recordings needs a paid Vois plan or export credits. `bm voice` finds the program by `$BM_VOIS`, then on the `PATH`, then in `/Applications/Vois.app`.

`captions` shows each line as a subtitle over the picture, in the first `font` of `assets`.

## Lip sync

A line with an `actor` moves its mouth, also while it has no recording yet. Without `lines`, for a `track` of your own or a mouth that only seems to speak, say it on the actor:

<!-- try {"canvas":{"width":1920,"height":1080},"duration":400,"assets":[{"id":"vo","type":"audio","path":"examples/assets/tone.wav"}],"audio":{"tracks":[{"id":"narration","asset":"vo"}]},"actors":[{"id":"a","cast":"woman","keys":[{"t":0}],@}]} -->
```json
{
  "say": [{"start": 24, "text": "Hello there!", "duration": 20, "style": "shout"}, {"track": "narration"}]
}
```

A `text` becomes mouth shapes at the speed of speech, and a `track` opens the mouth by its loudness; give both to put the words where the voice is. In English a text is read as it is spoken: `BM` and `API` by the names of their letters, `115` and `2027` as numbers, `%`, `$` and `&` as words, and the dot of `bloodymary.dev` as "dot". `STOP` stays a word; up to three capitals are letters unless they are a common word, such as `NOW`. With another `voice.language` every letter is a sound. `style` is `talk`, `whisper`, `shout` or `sing`.

The rig needs a slot `mouth` with the attachments `a`, `e`, `o`, `m`, `f` and `rest`. Those that are missing are replaced by the nearest one, a closed mouth by the slot's default, and without `rest` the expression has the mouth back in pauses. A key of the actor for the slot goes before speech, until a key with `"@auto"`. `speech` in the rig names other ones, and a jaw: `{"slot": "lips", "shapes": {"a": "wide"}, "jaw": "jaw", "open": {"angle": 14}}`.
