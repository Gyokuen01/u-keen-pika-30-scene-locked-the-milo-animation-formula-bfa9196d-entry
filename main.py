#!/usr/bin/env python3
"""Scene-Locked: The Milo Animation Formula — make.fun bounty entry.

A deterministic program: it writes the animation formula for Milo the
Orange Cat and the Rain Lantern to /output/entry.txt — one UTF-8 text of
1 to 1000 characters — and prints the same text to stdout.
"""

import os
import sys

FORMULA = """MILO FORMULA \u2014 Scene-Locked Animation
LOCK (paste in every prompt, never edit): 'Milo, orange tabby cat, white chest, white left hind paw, green eyes, red scarf, brass bell collar, watercolor storybook style.'
PROMPT TEMPLATE: [LOCK] + [action] + [rainy old town, wet cobbles, warm lantern light] + 'soft rain, cinematic, 24fps, 16:9.'
SCENES: 1) Milo trots down the rainy street, tail high. 2) He stops, ears forward, rain on whiskers. 3) He finds the unlit paper lantern. 4) He nudges it; it glows amber. 5) Close-up: Milo's face in lantern light, rain bokeh.
TOOLCHAIN: storyboard Krita; Runway Gen-4, seed 19960429 locked all scenes, 24fps, CFG 7, 5s/clip; Topaz 2x upscale; DaVinci edit.
SOUND: rain loop -18dB always; soft steps; bell jingle per move; lantern hum swells at glow; one piano motif, same key.
LOOK: warm amber vs cool blue rain, grain 8%, vignette; LUT 'LanternWarm' every clip; verify lock frame vs frame."""


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(FORMULA)
    sys.stdout.write(FORMULA + "\n")


if __name__ == "__main__":
    main()
