#!/usr/bin/env python3
"""Milo Animation Formula — make.fun bounty entry.

Writes the scene-locked prompt formula for AI animation video of
Milo the Orange Cat and the Rain Lantern to $MAKEFUN_OUTPUT_DIR/entry.txt.

Deterministic, stdlib only, no network. The entry text is a fixed
constant: every run produces byte-identical output.
"""

import os
from pathlib import Path

ENTRY_LINES = [
    "MILO ANIMATION FORMULA: Milo the Orange Cat and the Rain Lantern.",
    "CHARACTER LOCK, paste verbatim every scene: Milo, orange tabby, "
    "ginger coat, dark stripes on back, tail, cream chest and muzzle, "
    "round amber eyes, pink nose, triangular ears; brass collar with a "
    "glowing paper lantern; head-to-body 1:1.5, same size always.",
    "SOUND LOCK: rain -18dB; lantern hum 220Hz -24dB; piano C major "
    "72bpm; narrator whisper only at S5.",
    "TOOLS: Midjourney v6 stills, seed 42, 16:9 -> Runway Gen-4, CFG 7, "
    "24fps, 5s shots -> Topaz 2x -> Resolve grade, teal shadows, amber "
    "highlights -> Audacity mix. Reject frames drifting >5% from S1.",
    "SCENES: S1 rainy cobbled street, wide, Milo enters left, blue-grey "
    "light. S2 close-up, Milo finds lantern in a puddle, dolly in, hum "
    "starts. S3 lantern lights, medium shot, amber glow on fur, rain "
    "softens. S4 rain eases, tracking shot, glow spreads down the "
    'street, piano enters. S5 final glow, crane up, street turns golden, '
    'narrator: "Even small lights guide us home."',
]


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    entry = "\n".join(ENTRY_LINES)
    target = out_dir / "entry.txt"
    target.write_text(entry, encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
