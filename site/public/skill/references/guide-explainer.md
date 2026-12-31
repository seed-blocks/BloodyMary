# Make an explainer

Read it when somebody should explain something to the viewer: a how-to, a fact, a product in thirty seconds, with a voice and a few words beside the speaker.

Contents: [The scene](#the-scene) · [How it is built](#how-it-is-built) · [Change it](#change-it) · [What goes wrong](#what-goes-wrong)

Write the text first and read it aloud. English runs at about 2.5 words a second, so 30 seconds hold about 65 words. One thought is one line.

## The scene

<!-- clip: A scientist in a white coat talks to us, shakes her head and opens her arm toward the words Same moon, then Other light. -->
```json
{
  "canvas": {"width": 1920, "height": 1080, "fps": 24},
  "duration": "end.end+30",
  "place": {"name": "studio", "color": "#dfe9d8"},
  "look": "soft3d",
  "voice": {"provider": "vois", "voice": "narrators_ai_voices/morgan_vale", "engine": "fast", "language": "English"},
  "lines": [
    {"id": "ask", "start": 10, "text": "Why does the moon change its shape?", "actor": "ada"},
    {"id": "why", "gap": 14, "text": "It does not. We only see the side that the sun lights.", "actor": "ada"},
    {"id": "end", "gap": 12, "text": "The rest is still there.", "actor": "ada"}],
  "actors": [
    {"id": "ada", "cast": {"as": "scientist", "seed": 4},
     "keys": [{"t": 0, "face": {"joy": 0.3}, "gaze": {"camera": true}}, {"t": "end", "face": {"joy": 0.5}}],
     "actions": [{"type": "shake_head", "start": "why+4"}, {"type": "present", "start": "why+30"}]}],
  "words": [
    {"text": "Same moon", "start": "why+6", "end": "end-4", "style": "title", "color": "#1d2b26"},
    {"text": "Other light", "start": "end", "style": "title", "color": "#a3341c"}],
  "audio": {"auto": true, "music": {"mood": "calm", "volume": 0.35}}
}
```

## How it is built

- **Lines carry the clock.** `ask`, `why` and `end` are names of ticks: `"start": "why+6"`, `"end": "end-4"`. A line without `start` follows the one before it after `gap` ticks. When the voice changes, everything moves with it.
- **Somebody who has a line is framed by itself:** from the front, from the waist up, with room for words. Leave out `size`, `x` and `shots`.
- **One gesture for a sentence,** at its main word. While a line runs, the hands talk by themselves.
- **`words` say less than the voice:** two or three words, and the old ones leave before new ones come.
- **The voice:** `bm voice scene.json` has the lines spoken by Vois Studio, once each. Until then `check` warns with `no_voice`, lengths are guessed, and the mouth moves already. Without Vois: [sound.md](sound.md#without-vois).

## Change it

- A list: `{"type": "count", "n": 3}` and one text with `\n` between the lines, as in the recipe [presenter](recipes.md#presenter).
- A thing beside the speaker: an actor with a `prop`, or a `chart` ([guide-chart.md](guide-chart.md)).
- Captions for phones: `"captions": true`. They lie at the bottom and cannot be moved.
- Another mood: `"place": {"name": "room"}`, `"look": "paper"`.

## What goes wrong

| You see | Do |
|---|---|
| words end before they can be read | `text_brief`: an earlier `start`, or fewer words. They need 0.25 s plus 1 s for each 25 characters |
| the speaker stares | `"face": {"joy": 0.3}` and `"gaze": {"camera": true}` at tick 0 |
| the hands never rest | take out gestures; the line already moves them |
| the film stops on the last word | `"duration": "end.end+30"` |
