#!/usr/bin/env python3
"""Write the AI animation video formula to /output/entry.txt.

Best AI Video Formula for Animation — Lock Character, Sound & Quality
($2, 3 places, ends 2026-12-08 00:30 CST): a compact, repeatable formula
a creator can rerun the next day — prompt template, workflow, tool chain
and settings that lock one character, one sound and one look across
every scene, applied scene by scene to "Milo the Orange Cat and the
Rain Lantern". The sealed gate requires /output/entry.txt to be UTF-8
text of 1 to 1000 characters, not only white space.
"""
import os

FORMULA = (
    "THE LOCK-3 FORMULA: repeatable AI animation in 5 steps. "
    "1 TEMPLATE: '[CHARACTER SHEET] + [ACTION] + [SETTING], Pixar-style 3D, "
    "soft warm light, slow push-in, seed 42, 720x1280, 24fps'. "
    "2 CHARACTER LOCK: one sheet — Milo: small orange tabby, big green "
    "eyes, blue knitted scarf — + the same reference image + seed 42 "
    "pasted into EVERY prompt; never reword the sheet. "
    "3 SOUND LOCK: one voice per character (Milo: warm tenor meow, voice ID "
    "milo-v1); SFX soft rain loop at -18dB; score gentle piano 72bpm, one "
    "key; mix voice -6dB, music -18dB. "
    "4 QUALITY LOCK: 9:16, 24fps, one style, motion 0.3, no fast cuts; "
    "reject any frame where scarf or eye color drifts. "
    "5 WORKFLOW: sheet -> 3-shot board -> generate S1 -> check locks -> "
    "carry last frame as S2 ref -> sound pass -> QC (character/seed/voice/"
    "style) -> export. "
    "MILO: S1 walks in rain, lantern dark. S2 lantern glows gold, rain "
    "turns to sparkles. S3 shares light with friends under one umbrella. "
    "TOOLS: Kling/Veo + ElevenLabs + CapCut."
)


def main() -> None:
    assert 1 <= len(FORMULA) <= 999, len(FORMULA)
    assert FORMULA.strip() == FORMULA
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORMULA + "\n")
    print(FORMULA)
    print("chars:", len(FORMULA), "file bytes:", len((FORMULA + "\n").encode("utf-8")))


if __name__ == "__main__":
    main()
