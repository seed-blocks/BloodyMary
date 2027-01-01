# Add voice, sound and music

Read this when a video needs spoken lines, captions, music, sound effects or your own recording.

Contents: [The scene](#the-scene) · [Step by step](#step-by-step) · [Your own recording](#your-own-recording) · [Troubleshooting](#troubleshooting)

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

## Step by step

1. **Write the `lines`.** Each one has an `id`, a `text` and the `actor` who says it. `gap` is the pause before it. Use the id as a time anywhere else: `hear.end+4`.
2. **Set `"auto": true`** to add sounds for steps, blows and effects. Choose the `mood` of the `music`. Then add up to three `sounds` of your own from [this list](sound.md#which-sound-to-use).
3. **Record the voices.** `bm voice --list` prints the available voices, `bm voice scene.json --dry-run` shows what would be recorded, and `bm voice scene.json` records it. The line lengths are now real, so run `check` and `critique` again.
4. **Check the mix without hearing it.** `bm render scene.json -o mix.wav` prints every sound with its tick. `critique --full` measures loudness, masking, gaps and lip sync.

Only the relative volumes matter, because `bm` brings the mix to -14 LUFS. Set the music `volume` to 0.3 to 0.45 under a voice, or 0.6 to 0.8 on its own.

Voices need Vois Studio with a paid plan or credits. Ask your user before you run `bm voice` on their account. Everything else on this page works without it.

## Your own recording

Add the file as an asset of `type` `audio` and play it in a `track`. `say` moves the mouth to it:

<!-- try {"canvas":{"width":1280,"height":720},"duration":96,"place":"room",@} -->
```json
{
  "assets": [{"id": "vo", "type": "audio", "path": "examples/assets/tone.wav"}],
  "audio": {"tracks": [{"id": "narration", "asset": "vo", "start": 12}]},
  "actors": [{"id": "nan", "cast": "grandma", "keys": [{"t": 0}], "say": [{"track": "narration"}]}]
}
```

Replace `path` with your own file. It is relative to the scene file. For more, see [sound.md](sound.md#lip-sync).

## Troubleshooting

| Problem | Fix |
|---|---|
| `no_voice` | only a warning: the line is not recorded yet. The video still renders, with captions and mouth movements but no voice |
| `masked` | the music is too loud: `volume` 0.3 |
| `silence` | nothing is heard for 3 s: add `music` or `"auto": true` |
| `off_sync` | the sound starts at a fixed tick: use the name of a moment instead |
| exit code 6 | Vois returned an error: see [notes.md](notes.md#command-errors) |
