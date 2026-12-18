# Cherry Clouds

Characters and tools for the **Cherry Clouds** YouTube channel (https://www.youtube.com/@cherryclouds-q3f),
made with [Town Story Engine](https://github.com/CocajolaOffical/town-story-engine).

## Cherry, the hero

| reference | in the engine |
|---|---|
| ![reference](pictures/cherry_reference.jpg) | ![render](pictures/cherry_render.jpg) |

Long black hair, whipped-cream hat with a cherry, red bow, white pleated dress, white leg warmers, red shoes.

### Add her to Town Story Engine

Copy two things into your `town-story-engine` folder:

- `characters/cherry/assets/` → `town-story-engine/assets/avatars_classic/cherry/`
- `characters/cherry/cherry.json` → `town-story-engine/avatars_classic/cherry.json`

Then use `"cherry"` in a video's cast. She is hand-built (not from Roblox catalog items), so don't rebuild her
with `new_character.py`. To change her look, edit and rerun `tools/make_cherry.py <path to town-story-engine>`.
It starts from the bundled character `nora`.

## Narrator voice

Kokoro **Bella** (`af_bella`), soft and natural, at speed 0.95. In `town-story-engine/settings.json`:

```json
"voice": { "provider": "kokoro", "kokoro_voice": "af_bella", "speed": 0.95 }
```

Install it once with `python setup_check.py --kokoro`.
