"""Write the locked-look animation formula to /output/entry.txt.

The entry is one reusable recipe (989 characters) for keeping the same
original character recognisable across every shot of a short AI-animated
story, with one constant voice: reference sheet first, verbatim identity
anchors, a fill-in shot template, continuity locks, sound defaults, and
a QC/troubleshooting pass. Deterministic, no network, stdlib only.
"""

import os

FORMULA = """1 REF SHEET:front/side/back/¾+6 expressions,flat-lit plain bg;pick hero frame,never re-roll.
2 ANCHORS verbatim always:[name/face/hair/outfit+hex/prop/heads]=Mira9,round,amber-eyed,black bob+red clip,teal#0E7C86 hoodie,key pendant,4heads.
3 SHOT:[ANCHORS]+[action]+[scene]+[ECU/CU/MS/WS,35mm,push10%]+[warm window-left light]+[flat2D thick-ink matte];NEG:new face/outfit,extra fingers,morph.
4 LOCK:15 shots×4s,9:16;seed4217+ref.8 ea shot;LoRA/adapter if any:15 crops@.7;wardrobe/props/bg frozen,vary action;last frame N=first ref N+1;cut on action,match eyeline.
5 SOUND:1 voice profile(girl9,150wpm),all lines once;≤9 words/shot,.3s post-cut,viseme lip-sync,mouth shut on pauses;ambience-28dB,music-18dB,duck-6dB,SFX@action frame,-14LUFS.
6 QC/FIX:reject face/outfit/prop change@thumbnail;deflicker,inpaint hands/eyes,interpolate pans24→48fps,upscale→1080×1920,export H264 CRF16/AAC48k;drift→ref.9,shots≤4s;flicker→less motion;sync off→re-time audio;outfit flips→"same clothes"+crop ref."""


def main() -> None:
    # Harness reads /output/entry.txt; fall back to a local output folder
    # when /output is not writable (e.g. running on a dev machine).
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(FORMULA)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(FORMULA)


if __name__ == "__main__":
    main()
