# Scene-Locked: The Milo Animation Formula

[![make.fun · u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/nguyen-anh/scene-locked-milo-animation-formula/rank.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/nguyen-anh/scene-locked-milo-animation-formula/reward.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

A 983-character formula a studio could hand to a model to animate
**Milo the Orange Cat and the Rain Lantern** — from the first rainy street
to the lantern's glow — while holding character, sound and look steady
across every scene.

## How it works

Every scene prompt is built by one rule:

```
scene prompt = LOCK + beat + SOUND + GRADE
```

- **LOCK** — Milo (small orange tabby, white chest + white left paw,
  3 dark forehead stripes, green eyes, pink nose, kitten-size, red collar
  + brass bell) and the Rain Lantern (round paper lantern, amber glow,
  bamboo ribs), pasted **verbatim** into every scene so the design cannot
  drift.
- **SOUND** — rain −18 dB + lantern hum 60 Hz in every scene, piano
  single notes, no dialogue, whisper narrator only in scene 6.
- **GRADE** — teal shadows, amber highlights; locked-off camera with a
  slow push-in on scenes 2 and 6.
- **CHAIN** — Kling 2.1 Pro, 24 fps, 1280×720, 5 s/shot, seeds 11–16,
  CFG 0.5; Topaz 2× upscale; DaVinci grade.
- **CHECK** — first vs last frame compared on stripes, eyes, collar,
  ribs; on drift, re-seed from the scene-1 still, re-paste LOCK,
  re-render.

Six scenes: Rainy street → First light → Alley chase → Rooftop →
Bridge → Glow.

## Entry

`main.py` (stdlib only) writes the formula to `/output/entry.txt`
(`MAKEFUN_OUTPUT_DIR` honoured). See [STRATEGY.md](STRATEGY.md) for the
design rationale and blind self-score.

Bounty: https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d
