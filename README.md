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

## Video: "Cherry on Top" (60 s)

Everything for it is in `videos/cherry_on_top/` (script, `plan.json` staging, word timings).
It also uses two extra hand-built outfits (`characters/cherry_nohat`, `characters/jax_cherry`) and a new prop
(the flying whipped-cream hat) added to the engine by `engine-changes/town-story-engine.patch`.

### Make the full-HD version on your own computer

1. Copy each character in `characters/` into `town-story-engine`:
   `characters/<name>/assets/` → `assets/avatars_classic/<name>/` and `characters/<name>/<name>.json` →
   `avatars_classic/<name>.json` (for `cherry`, `cherry_nohat` and `jax_cherry`).
2. In the `town-story-engine` folder, apply the engine change: `git apply ../Roblox-nay/engine-changes/town-story-engine.patch`
   (or ask Claude to do it).
3. Make the video folder and copy the plan in:
   `python make_video.py new cherry_on_top --script ../Roblox-nay/videos/cherry_on_top/script.txt`, then copy
   `plan.json` into `bounce/clips/cherry_on_top/`.
4. Set `"speed": 1.2` in `settings.json` (this video used Bella at 1.2 so 255 words fit in 60 s), run `python make_video.py voice cherry_on_top --target 60`, then `python make_video.py check cherry_on_top`
   (should say 0 problems), then `python make_video.py final cherry_on_top`.

The video ends up at `bounce/clips/cherry_on_top/out.mp4` (1080x1920).

## Video: "Dance or Pigeon" (60 s)

*In this town, if you stop dancing, you turn into a pigeon.* Everything for it is in `videos/dance_or_pigeon/`
(script, `plan.json` staging, word timings, and a 540x960 preview video); `tools/make_plan_dance_or_pigeon.py`
writes the plan.

It needs the engine change in `engine-changes/town-story-engine.patch` (the same patch as above, now also with):

- a **`dance` verb**: `{"who": "me", "do": "dance", "style": "groove", "at": "w2", "until": "w9"}`.
  Styles: `groove` (side bounce, arm pumps), `disco` (point up, point down), `roof` (raise the roof), `flail`
  (Cherry's terrible dance), `spin` (whole turns), and `mix` for crowds (each dancer gets one of the first three).
  Everyone dances on the same 120 BPM beat. A dancing crowd: `"followers": [{"leader": "me", "loop": "mix"}]`.
  Well-known dances too: `ymca` (Y-M-C-A, one letter per beat), `floss`, `dab`, `robot`, `horse` (the
  horse-riding dance) and `chicken` (the chicken dance); crowds with `"loop": "famous"` each get one of them.
  Test them with `FAMOUS=1 python bounce/run.py bounce/scenes/dancetest.py --fps 24`.
- a **giant `boombox` prop** (two glowing speakers), and the words dance / boombox / music / song / spin in the
  picture check.
- a **giant dancing monster**: creature style `monster` (big, purple, horns, googly eyes). In a beat:
  `"turkeys": [{"id": "monster", "style": "monster", "scale": 4.5, "at": [0, -16, 0], "dance": true}]` makes it
  bounce, sway and pump its arms on the dancers' beat. Add a framing box (`"frames"`) to shoot it with
  `"on": "prop:monster"`. In this video it dances in the park, in the street in front of the school, and at the end.
- a test: `python bounce/run.py bounce/scenes/dancetest.py --fps 24` shows every style.

Make it like "Cherry on Top" (steps 1-4), with `dance_or_pigeon` in place of `cherry_on_top`. Only `cherry`
is needed from `characters/`. Voice: Bella at speed 1.2 (`--target 60`). `check` should say 0 problems.
