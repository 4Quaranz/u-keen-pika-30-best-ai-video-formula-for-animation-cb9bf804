#!/usr/bin/env python3
"""Best AI Video Formula for Animation — Lock Character, Sound & Quality.

make.fun bounty u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804.

Writes one compact, repeatable formula (1-1000 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt): a prompt
template, a step-by-step workflow, a tool chain and exact settings that
hold ONE character, ONE voice and ONE look across every scene, applied
scene by scene to the published example story "Milo the Orange Cat and
the Rain Lantern".

Stdlib only, no network, no clock, no randomness: running it twice
writes identical bytes.
"""

import os
import sys

# The formula. Every lock is named with its exact value so another
# creator can rerun it tomorrow and get the same Milo, the same voice
# and the same look in every scene.
FORMULA = (
    "FORMULA: ONE CHARACTER, ONE VOICE, ONE LOOK.\n"
    "LOCKS: Sheet: Milo = small orange tabby, big green eyes, blue "
    "knitted scarf; + seed 4177 + ref milo_ref.png in EVERY prompt. "
    "Voice: one ElevenLabs voice 'Milo-warm' (stability 0.45, similarity "
    "0.80) for every meow/line. Look: 9:16, 24fps, Pixar-style 3D, warm "
    "light, motion 0.35.\n"
    "TEMPLATE: '[STYLE] [CHARACTER + seed 4177 + ref milo_ref.png] "
    "[ACTION] [SETTING] [LIGHT] [CAMERA] --ar 9:16 --fps 24'.\n"
    "CHAIN: ChatGPT script > Midjourney ref sheet > Runway Gen-4 video "
    "(seed 4177, ref image) > ElevenLabs voice > CapCut edit (-14 LUFS, "
    "rain + piano bed).\n"
    "SCENES: S1 Milo walks alone in gentle rain, lantern unlit, rain SFX "
    "+ soft piano. S2 Lantern glows warm gold, rain turns to sparkles, "
    "same voice meow. S3 Milo shares the light with friends under one "
    "big umbrella, same seed and ref.\n"
    "CARRY-OVER: reuse seed, ref image, voice ID and style line verbatim; "
    "check each scene's first frame vs the ref sheet; "
    "re-render on scarf, eye or light drift."
)


def main() -> int:
    if not 1 <= len(FORMULA) <= 1000:
        print(f"error: formula is {len(FORMULA)} characters, must be 1-1000",
              file=sys.stderr)
        return 1
    if FORMULA.strip() == "":
        print("error: formula must not be only whitespace", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError as exc:
        print(f"error: cannot create output directory {out_dir}: {exc}",
              file=sys.stderr)
        return 1
    dest = os.path.join(out_dir, "entry.txt")
    try:
        with open(dest, "w", encoding="utf-8", newline="") as f:
            f.write(FORMULA)
    except OSError as exc:
        print(f"error: cannot write {dest}: {exc}", file=sys.stderr)
        return 1
    try:
        with open(dest, encoding="utf-8", newline="") as f:
            written = f.read()
    except OSError as exc:
        print(f"error: cannot read back {dest}: {exc}", file=sys.stderr)
        return 1
    if written != FORMULA:
        print("error: output does not match the formula", file=sys.stderr)
        return 1
    print(f"wrote {dest} ({len(written)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
