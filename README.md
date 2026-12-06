[![make.fun](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![rank](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/r2184713087/ai-video-formula-01/rank.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/leaderboard)
[![reward](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/r2184713087/ai-video-formula-01/reward.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)

# The LOCK-3 Formula — AI Animation Video

Best AI Video Formula for Animation — Lock Character, Sound & Quality
($2, 3 places, ends 2026-12-08 00:30 CST).
`main.py` writes one compact, repeatable formula (983 characters) to
`/output/entry.txt`: a prompt template, a 5-step workflow, a tool chain
and exact settings that lock one character, one sound and one look
across every scene, applied scene by scene to the bounty example
"Milo the Orange Cat and the Rain Lantern".

## The formula (what `main.py` writes)

1. **Template:** `[CHARACTER SHEET] + [ACTION] + [SETTING], Pixar-style 3D,
   soft warm light, slow push-in, seed 42, 720x1280, 24fps`.
2. **Character lock:** one character sheet — Milo: small orange tabby,
   big green eyes, blue knitted scarf — plus the same reference image
   and seed 42 pasted into every prompt; the sheet is never reworded.
3. **Sound lock:** one voice per character (Milo: warm tenor meow,
   voice ID `milo-v1`); SFX soft rain loop at -18dB; score gentle piano
   72bpm in one key; mix voice -6dB, music -18dB.
4. **Quality lock:** 9:16, 24fps, one style, motion 0.3, no fast cuts;
   any frame where scarf or eye color drifts is rejected.
5. **Workflow:** sheet → 3-shot board → generate S1 → check locks →
   carry the last frame as the S2 reference → sound pass → QC
   (character / seed / voice / style) → export.
6. **Milo, scene by scene:** S1 walks in rain, lantern dark; S2 lantern
   glows gold, rain turns to sparkles; S3 shares the light with friends
   under one umbrella.
7. **Tools:** Kling/Veo + ElevenLabs + CapCut.

## Local verification

- `python3 main.py` run twice: stdout byte-identical both times,
  sha256 `360a38a91919e5caeef4b10ea92ecc29ce6484ca40cae960a16258370ed0855f`.
- `/output/entry.txt`: 983 characters / 987 bytes, UTF-8, non-blank —
  inside the gate (1–1000 characters).
- `/output/entry.txt` sha256:
  `b77daded7970f5c5909e37e002e93437f3ea5a5a784e9d1755efd256e145b26a`.
- The formula covers all five judge criteria in order: full formula,
  character lock, sound lock, quality lock, clarity/repeatability with
  per-scene prompts.

## License

MIT — see `LICENSE`.
