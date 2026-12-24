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

## Video: "Don't Be Last" (59 s)

Everything is in `videos/last_in_line/`: script, `plan.json`, voice, thumbnail and `youtube.txt` (title, description, tags,
pinned comment). `tools/make_plan_last_in_line.py` writes the plan; `tools/make_thumb.py` puts the text on the thumbnail.

- The updated `engine-changes/town-story-engine.patch` adds the town clock, the shoes and the sky portal, and keeps 1 second
  of silence after the last word so the end of a video is never cut off.
- On a computer without a graphics card: `tools/stills.py` draws one picture per shot to review, and the final is rendered with
  `python bounce/tools/story_render.py bounce/clips/last_in_line --res 1080x1920 --samples 2 --quality preview --jobs 2`.

## Video: "Pigeon Price" (59 s)

Everything is in `videos/pigeon_price/`. `tools/make_plan_pigeon_price.py` writes the plan (shared helpers: `tools/plan_lib.py`).
The engine patch also adds the flying dollar bill and the crumb.

## Video: "Words Run Out" (59 s)

Everything is in `videos/words_run_out/`. `tools/make_plan_words_run_out.py` writes the plan. The number over Cherry's head is
real: it counts the words left in the narration and reaches 0 on the last one, so any script change needs the plan rewritten.
The engine patch also adds the `stone` verb and `statues` (people turn to stone from the feet up), the `note` prop,
counter signs (`tick`), and sitting from the first frame (`already`).

## Video: "Missed the Photo" (59 s)

Everything is in `videos/missed_the_photo/`. `tools/make_plan_missed_the_photo.py` writes the plan. The town photo is a real
render of the town (`town_photo_plan.json`); `tools/make_town_photo.py` cuts it out and draws Cherry in with a marker. Copy
`town_photo/*.jpg` into the engine's `assets/generated/` before rendering.
The engine patch also adds the `fade` verb and `faded` (people break into glowing cells from the feet up), `wear`
(the mustache), the `home_kitchen` set, and the photo, school door, desk, plate and midnight clock props.

## Video: "The Hat Picks Your Job" (59 s)

Everything is in `videos/hat_picks_job/`. `tools/make_plan_hat_picks_job.py` writes the plan. The engine patch lets `wear` put
hats on heads: `{"mom": {"kind": "hat_villain", "on": "w1", "off": "w9"}}` drops the hat onto the head and pops it off again.
New props: villain, pirate, chicken, chef and king hats, the label inside Cherry's hat (`hat_tag`) and `lunch_bag`.

Word cues in plans count from `w0` (the first word of the beat).

## Video: "New Year's Promises Come True" (59 s)

Everything is in `videos/new_year_promise/`. `tools/make_plan_new_year_promise.py` writes the plan. The engine patch adds giants:
`{"who": "mom", "do": "grow", "to": 4}` scales a person around their feet (0.3 = tiny) and the beat key `"sizes": {"mom": 4}`
starts them at that size. `"ice": ["jax"]` turns the `stone` effect into blue ice.
New props: `triangle_kid`, `ladder`, `giant_leg`, `firework_red`/`_gold`/`_blue` and `phone_frame`.
