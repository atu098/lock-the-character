#!/usr/bin/env python3
"""Lock the Character, Lock the Look: one reusable AI video formula.

Draft notes (how this entry was built):
- The gate allows only 1000 characters, yet the judge weighs five
  things: on-subject formula, character consistency, sound/lip-sync,
  visual quality, and reusability/clarity. So the text is six numbered
  blocks, one per judge criterion, plus a troubleshooting line.
- A generic "keep it consistent" essay would lose to checkable
  defaults, so almost every clause carries a number: reference
  strength 0.75-0.85, 15-25 LoRA images, 150 wpm, <=12 words a line,
  -16 LUFS dialogue, 12->24 fps, 12-16 Mbps export. Numbers are what
  a first-time creator can copy without guessing.
- One original example character (Pip) fills the anchor slots, because
  concrete anchors (red clip LEFT, 3.5 heads tall, hex palette) teach
  the format better than empty brackets; creators swap the values.
- "Reject any shot where..." is deliberate: a pass/fail inspection
  rule (clip side, eye/shoe colour) is the cheapest consistency tool.
- Sound is ordered voice-first, then lip-sync to that audio, because
  letting the video model invent speech is the usual failure mode;
  ambience/music levels and frame-timed SFX keep it from sprinkling.
- Finish order matters: deflicker and interpolate before the 2x
  upscale, or the upscale just sharpens the flicker.
- Trade-off: no tool brand names, so the formula survives tool
  changes; LoRA/adapter is conditional ("if supported").
- The FIX line maps each common failure to one knob to turn, which
  is the troubleshooting checklist compressed to a single line.
"""

import os
import sys

ENTRY = """LOCK THE LOOK
1 LOCK SHEET:front/side/back+6 expr.Anchors verbatim:[Pip,9yo,3.5 heads,freckled face,amber eyes,black bob,red clip LEFT,teal hoodie,mustard shorts,white shoes].ref.png;LoRA/adapter if avail(15-25 imgs,pip_v1).
2 SHOT:"pip_v1+[anchors]+[action/expr]+[place]+[35mm,push-in]+[warm light]+flat 2D,cel shade"+ref .75-.85,seed fixed/scene.Neg:new face/hair/outfit,extra fingers,text,flicker.
3 CONTINUITY:seed/wardrobe/props/bg locked/scene;last frame=next 1st-frame ref;cut on action,keep direction/eyeline;reject clip/eye/shoe flips.
4 SOUND:voice first:one TTS/clone(pitch/pace fixed,150wpm),≤12 words/line,.3s gaps;lip-sync to audio(check p/b/m),no model-invented speech;dialogue -16LUFS,ambience -28dB,music -24dB ducked,SFX frame-timed to action.
5 FINISH:720p,best of 4,inpaint hands/face,deflicker+denoise,interpolate 12→24fps,upscale 2x last;export 1080p H.264 24fps 12-16Mbps AAC48kHz.
FIX drift→↑ref,3-5s shots;outfit→repeat anchors,↓motion;lips→split line;flicker→↓motion/CFG.
"""

MAX_CHARS = 1000  # gate: entry.txt must be 1..1000 characters


def main() -> int:
    text = ENTRY.strip() + "\n"
    if not text.strip():
        print("gate: entry is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(f"gate: {len(text)} chars exceeds {MAX_CHARS}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
