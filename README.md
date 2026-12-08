# Milo Animation Formula

[![make.fun · u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/layerport/milo-animation-formula/rank.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/layerport/milo-animation-formula/reward.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

A reusable, scene-locked prompt formula for AI animation video of Milo the Orange Cat and the Rain Lantern. It fixes Milo's design in a verbatim CHARACTER LOCK pasted into every scene prompt, fixes the soundscape in a SOUND LOCK (steady rain, the lantern's hum, one piano key and tempo), names a concrete tool chain with settings, and applies all of it scene by scene from the first rainy street to the lantern's final glow — so a stranger can run it without asking a question.

## Entry

> MILO ANIMATION FORMULA: Milo the Orange Cat and the Rain Lantern.
> CHARACTER LOCK, paste verbatim every scene: Milo, orange tabby, ginger coat, dark stripes on back, tail, cream chest and muzzle, round amber eyes, pink nose, triangular ears; brass collar with a glowing paper lantern; head-to-body 1:1.5, same size always.
> SOUND LOCK: rain -18dB; lantern hum 220Hz -24dB; piano C major 72bpm; narrator whisper only at S5.
> TOOLS: Midjourney v6 stills, seed 42, 16:9 -> Runway Gen-4, CFG 7, 24fps, 5s shots -> Topaz 2x -> Resolve grade, teal shadows, amber highlights -> Audacity mix. Reject frames drifting >5% from S1.
> SCENES: S1 rainy cobbled street, wide, Milo enters left, blue-grey light. S2 close-up, Milo finds lantern in a puddle, dolly in, hum starts. S3 lantern lights, medium shot, amber glow on fur, rain softens. S4 rain eases, tracking shot, glow spreads down the street, piano enters. S5 final glow, crane up, street turns golden, narrator: "Even small lights guide us home."

## How it works

Run `main.py` (Python 3.13, stdlib only, deterministic, no network). It writes the entry text to `$MAKEFUN_OUTPUT_DIR/entry.txt` with no trailing newline:

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```
