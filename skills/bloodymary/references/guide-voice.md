# Add voice, sound and music

Read it when a film should be heard: spoken lines with a mouth that fits, captions, music, single sounds, or your own recording.

Contents: [The scene](#the-scene) · [The steps](#the-steps) · [Your own recording](#your-own-recording) · [What goes wrong](#what-goes-wrong)

## The scene

<!-- clip: At night an old woman in her room hears a knock. Her eyes widen. A caption shows her words. -->
```json
{
  "canvas": {"width": 1280, "height": 720, "fps": 24},
  "duration": "door.end+40",
  "place": {"name": "room", "time": "night"},
  "look": "soft3d",
  "voice": {"provider": "vois", "voice": "narrators_ai_voices/morgan_vale", "engine": "fast", "language": "English"},
  "captions": true,
  "lines": [
    {"id": "hear", "start": 12, "text": "Did you hear that?", "actor": "nan"},
    {"id": "door", "gap": 20, "text": "Somebody is at the door.", "actor": "nan"}],
  "actors": [
    {"id": "nan", "cast": {"as": "grandma", "seed": 2}, "keys": [{"t": 0}, {"t": "hear.end", "face": {"surprise": 0.7}}]}],
  "audio": {
    "auto": true, "room": 0.3,
    "sounds": [
      {"start": "hear.end+4", "type": "hit", "pitch": -6, "volume": 0.5},
      {"start": "hear.end+10", "type": "hit", "pitch": -6, "volume": 0.6},
      {"start": "door.end", "type": "heartbeat", "volume": 0.6}],
    "music": {"mood": "dark", "volume": 0.3}}
}
```

## The steps

1. **Write `lines`.** Each has an `id`, a `text` and the `actor` who says it. `gap` is the pause before it. The id is a tick that everything else can use: `hear.end+4`.
2. **`"auto": true`** gives steps, blows and effects their sound. `music` takes a `mood`. Then add at most three `sounds` of your own ([the list](sound.md#which-sound)).
3. **`bm voice --list`** prints the voices, **`bm voice scene.json --dry-run`** what would be made, and **`bm voice scene.json`** makes it. Lengths are real from then on, so `check` and `critique` again.
4. **Listen without ears:** `bm render scene.json -o mix.wav` prints every sound with its tick. `critique --full` measures loudness, masking, gaps and whether the mouth fits.

The proportions count, not the level: the mix is brought to -14 LUFS by itself. Music `volume` 0.3 to 0.45 under a voice, 0.6 to 0.8 alone.

Voices need Vois Studio, and making recordings needs a paid plan or credits there. Ask the owner before you run `bm voice` on their account. Everything else on this page works without it.

## Your own recording

A file is an asset of `type` `audio`, played by a `track`; `say` moves the mouth to it:

<!-- try {"canvas":{"width":1280,"height":720},"duration":96,"place":"room",@} -->
```json
{
  "assets": [{"id": "vo", "type": "audio", "path": "examples/assets/tone.wav"}],
  "audio": {"tracks": [{"id": "narration", "asset": "vo", "start": 12}]},
  "actors": [{"id": "nan", "cast": "grandma", "keys": [{"t": 0}], "say": [{"track": "narration"}]}]
}
```

Put your own file into `path`. It counts from the scene file. More in [sound.md](sound.md#mouths).

## What goes wrong

| You see | Do |
|---|---|
| `no_voice` | a warning: nothing was recorded yet. The film renders: the caption shows and the mouth moves, only the voice is missing |
| `masked` | music too loud: `volume` 0.3 |
| `silence` | 3 s of nothing: `music`, or `"auto": true` |
| `off_sync` | the sound stands on a number: bind it to a name |
| exit code 6 | Vois answered with an error: [notes.md](notes.md#when-a-command-fails) |
