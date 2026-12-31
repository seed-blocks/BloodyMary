# Voice, sound, captions

## Voice: Vois Studio

Vois Studio is the voice of choice for every narration. It runs on the owner's own computer; `bm voice` starts its service, asks for the recordings and stops it again.

```json
"voice": {"provider": "vois", "voice": "narrators_ai_voices/morgan_vale", "engine": "fast", "language": "English"},
"captions": true,
"lines": [{"id": "hello", "start": 12, "text": "Did you hear that?", "actor": "ana"},
          {"id": "wait", "gap": 8, "text": "Wait here."}]
```

1. `bm voice --list | grep -i narrator` finds a voice; each line names sex, character and engines. `engine` `expressive` acts more than `fast`. Give each speaker a voice of their own with `voice` on the line.
2. `bm voice scene.json --dry-run` shows what it would make, and then `bm voice scene.json` makes what is missing. Recordings are kept in `.bm/voice`; a line that has not changed is never made twice.
3. `bm check` again, because the ticks move. One line for each thing that something else waits for: `"start": "wait"` works, a word inside a line does not.

A line with an `actor` moves its mouth; one without is a narrator. English runs at about 2.5 words a second, so 10 s hold 20 to 22 words with room to breathe. Write for the ear: short, one thought, numbers as they are said.

**Which program:** `$BM_VOIS`, then `vois-cli` on the `PATH`, then `/Applications/Vois.app/Contents/MacOS/vois-cli`. `vois-cli status` tells the plan and whether it runs; writing recordings needs a paid plan or export credits, so do not repeat a request that was refused for that reason.

**Without Vois** (not installed, no plan, a cloud machine): do not stop, and do not fake it. In this order:
- use recordings that the owner has: a `track` with the file, and `"say": [{"track": "vo", "text": "..."}]` on the actor for the mouth;
- another voice program that is there (macOS `say -o line.aiff`), the same way, one file for each line, and say so: it sounds like a draft;
- keep the `lines`: captions show and mouths move without a recording. Tell the owner that the film is silent there and that `bm voice scene.json` finishes it.

## Sounds and music

```json
"audio": {"auto": true, "auto_volume": 0.6,
  "music": {"mood": "playful", "tempo": 112, "volume": 0.5},
  "sounds": [{"start": "logo", "type": "boom"}, {"start": "two-10", "type": "whoosh"}],
  "tracks": [{"id": "song", "asset": "song", "duration": 240, "volume": 0.6, "duck": {"under": "lines", "amount": 0.6}, "fade_out": 24}]}
```

- `auto` hears footsteps, swings, blows, effects and letters. With much type on screen lower `auto_volume` to 0.4: each letter pops.
- `sounds`: `whoosh hit boom sword step cloth wind rain fire drone riser sub_drop click pop chime type glitch magic heartbeat`, with `pitch`, `volume`, `length`, `pan`, `seed`. A `whoosh` peaks at half its length and a `riser` at its end: start them that much earlier.
- `music` `mood`: `calm tense heroic dark playful tender`. It makes room for `lines` and puts a bar on named beats. It is simple synthesised music; for a brand film use the owner's track.
- `bm render scene.json -o mix.wav` writes the sound alone and lists each sound with its tick: read that list, since you cannot hear it. The mix is brought to about -14 LUFS.

## Captions

`"captions": true` shows each line at the bottom, in the first `font` of `assets`. Keep the lower 15% of the frame clear, feet included. Their place and size cannot be changed: when they would lie on a person, leave `captions` out and set your own text actor for each line, `"visible"` from `hello` to `hello.end`, on a plain bar.
