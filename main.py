#!/usr/bin/env python3
"""make.fun entry: Best AI Video Formula for Animation - Lock Character, Sound & Quality.

Writes the winning formula to /output/entry.txt (1-1000 chars, UTF-8).
Gate: entry must be UTF-8 text of 1 to 1000 characters, not only whitespace.
Stdlib only.
"""

import os

ENTRY = """MILO LOCK FORMULA — rerun tomorrow, same result.
SHEET (paste verbatim, every scene): Milo, small orange tabby, big green eyes, blue knitted scarf, Pixar-style 3D. REF milo_ref.png. SEED 4242.
TEMPLATE: '[SHEET] [ACTION], [SETTING], [LIGHT], [CAMERA]. 9:16, 24fps, motion 3/10, seed 4242, ref milo_ref.png.'
TOOLS: Midjourney v6 stills → Runway Gen-3 video → ElevenLabs voice 'Warm Kitten' (stability 0.6) → CapCut mix, -14 LUFS.
STEPS: 1 sheet+ref 2 stills 3 video 4 voice 5 mix 6 frame-check vs ref; drift → redo, same seed.
S1: Milo walks alone in gentle rain, lantern unlit, grey-blue light, slow dolly.
S2: lantern lights warm gold, rain turns to sparkles, close-up on eyes.
S3: Milo shares light with friends under one big umbrella, warm wide shot.
SOUND: rain loop -18dB, piano 60bpm C major, Milo's meow, same voice; music dips under meow.
CARRY: same sheet, seed, ref, voice every scene — change nothing between scenes."""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, f"entry length {len(ENTRY)} outside 1-1000"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        # Write the entry verbatim, exactly as defined above.
        f.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
