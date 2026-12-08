[![make.fun](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/Gyokuen01/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d-entry/rank.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/Gyokuen01/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d-entry/reward.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

# Scene-Locked: The Milo Animation Formula

Entry for the [make.fun bounty "Scene-Locked: The Milo Animation Formula"](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d) ($2 prize pool).

## What it is

A formula a studio could hand to a model: a prompt template, a workflow,
the tool chain and its settings, and a scene-by-scene application to the
story **Milo the Orange Cat and the Rain Lantern** — from the first rainy
street to the lantern's glow. The formula locks Milo's character design,
the sound design, and the look across every scene, so nothing drifts
between shots.

## How it works

`main.py` is a deterministic program with no network access and no
dependencies. It writes the formula — one UTF-8 text of 926 characters —
to `/output/entry.txt` and prints the same text to stdout.

```sh
python3 main.py
```

## The formula at a glance

- **Character lock:** the same Milo in every prompt — orange tabby, white
  chest, white left hind paw, green eyes, red scarf, brass bell collar,
  watercolor storybook style. Pasted verbatim, never edited.
- **Prompt template:** `[LOCK] + [action] + [rainy old town, wet cobbles,
  warm lantern light] + 'soft rain, cinematic, 24fps, 16:9.'`
- **Scenes:** rainy street trot, pause with rain on whiskers, finding the
  unlit paper lantern, the nudge that makes it glow amber, and the
  lantern-lit close-up.
- **Tool chain:** Krita storyboard; Runway Gen-4 with seed `19960429`
  locked for all scenes, 24fps, CFG 7, 5s per clip; Topaz 2x upscale;
  DaVinci Resolve edit.
- **Sound:** rain loop at -18dB throughout, soft steps, bell jingle per
  move, lantern hum swelling at the glow, one piano motif in the same key.
- **Look:** warm amber against cool blue rain, 8% film grain, vignette,
  the `LanternWarm` LUT on every clip, lock verified frame vs frame.

## Scene-by-scene prompts

Each scene reuses the LOCK and the template; only the action and the
sound cue change:

| Scene | Action | Sound cue |
| --- | --- | --- |
| 1 | Milo trots down the rainy street, tail high | soft steps, bell jingle |
| 2 | He stops, ears forward, rain on whiskers | rain swells, steps stop |
| 3 | He finds the unlit paper lantern | rain only, one piano note |
| 4 | He nudges it; it glows amber | lantern hum swells in |
| 5 | Close-up: Milo's face in lantern light, rain bokeh | hum + piano motif, rain soft |

The seed (`19960429`), the grade LUT (`LanternWarm`), and the rain loop
at -18dB never change between scenes; a frame that breaks the lock is
re-rendered with the same seed before the edit moves on.

## License

MIT — see [LICENSE](LICENSE).
