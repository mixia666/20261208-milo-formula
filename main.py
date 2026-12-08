#!/usr/bin/env python3
"""Scene-Locked: The Milo Animation Formula.

Writes the formula as one text to /output/entry.txt.
Deterministic, standard library only, no network, no randomness.
"""

import os

FORMULA = """MILO FORMULA - Scene-Locked
CHARACTER LOCK (paste verbatim in every scene): Milo, small orange tabby, round face, big amber eyes, white chest patch, short tail, dark tip; fur #E8862E, chest #FFF3E0; same proportions every shot.
SCENE TEMPLATE: [Shot N: place, time, weather] + CHARACTER LOCK + action + prop + camera + light + sound.
SCENES: 1 Rainy street, night: Milo under awning, looks up; 35mm low angle, push-in, neon on wet cobbles. 2 Lantern found: warm glow spills out; 50mm close-up. 3 Lantern lit: Milo carries it home; 24mm tracking. 4 Dawn: rain stops, lantern dims; wide crane-up.
SOUND LOCK: rain loop -18dB always; lantern hum 220Hz sine -24dB, never off; piano 72BPM, same 4-note phrase each scene; no dialogue, meows only.
WORKFLOW: storyboard, lock CHARACTER LOCK, generate per scene (Kling 2.1, 5s, 24fps, 1080p, cfg 7, seed 42), upscale Topaz 2x, grade teal-orange LUT -10%, mix in DaVinci (-16 LUFS), QC: freeze-frame check Milo's patch and tail tip in every cut."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORMULA)
    print(FORMULA)
    print(f"--- {len(FORMULA)} characters ---")


if __name__ == "__main__":
    main()
