#!/usr/bin/env python3
"""Milo Animation Formula — make.fun entry.

Writes the scene-locked animation formula for "Milo the Orange Cat and
the Rain Lantern" to /output/entry.txt (1-1000 chars, UTF-8).
"""
import os

ENTRY = (
    'MILO FORMULA: Milo the Orange Cat and the Rain Lantern. '
    'LOCK (paste verbatim into every scene prompt): "Milo, small orange '
    'tabby, white chest and muzzle, green eyes, pink nose, striped tail, '
    'kitten proportions, 2 heads tall." '
    'TEMPLATE: LOCK + action + place + "cold blue rain, warm amber lantern '
    'glow, 35mm, shallow depth of field, 24fps, seed 7". '
    'SCENES: S1 rainy street, Milo hunches under awning, slow dolly-in; '
    'S2 gutter puddle, cracked paper lantern glows faintly, rack focus; '
    'S3 Milo shelters it, flame blooms, close-up; '
    'S4 dawn, amber light spills over wet street, slow push-in. '
    'SOUND (same every scene): rain loop -24dB, lantern hum 50Hz -30dB, '
    'piano 72BPM -18dB, duck 3dB under narration, limiter -1dBTP. '
    'WORKFLOW: 1 Midjourney ref sheet of LOCK; '
    '2 Kling 2.1 image-to-video per scene, 5s clips, CFG 7, seed 7; '
    '3 Topaz upscale to 1080p; '
    '4 DaVinci grade: teal shadows, amber highlights; '
    '5 mix in DaVinci Resolve, QC each cut against LOCK; amber grows S1->S4.'
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
