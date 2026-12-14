import os

ENTRY = """1 REF(locked):front/side/back/¾,6 expressions. Paste exact:'Pip,3.5-head fox,cream muzzle,rust#C65A2E,teal#147D7A hoodie,mustard scarf,amber eyes,notched L ear.' Face/hair/outfit/palette/proportions unparaphrased.
2 SHOT 3-5s/1 action:'[ID]+[action/pose]+[scene]+[CU/MS/WS,lens,move]+[key-light dir/K]+flat2D,cel shade.' Neg:'new face/outfit/colors,extra limbs,morph,text.'
3 CONTINUITY:same model/seed;refs=sheet+last good frame(identity.9/style.3);LoRA.7 if supported;lock wardrobe/props/bg,reuse plates;match eyeline/direction,cut on action;hero still first.
4 SOUND:one voice ID,fixed pitch/speed;dialogue first,short lines/marked pauses;phoneme lip-sync;ambience low,music-18dB under voice,SFX on action;-14LUFS.
5 QC/EXPORT:check notch/colors/outfit/hands/shot;reject drift,regen from hero;deflicker/clean artifacts,2x upscale,24fps interp. if clean;1080x1920/1920x1080 H.264 sRGB.
FIX drift:↑ref/LoRA,short prompt;swap:repeat ID+neg;flicker:↓motion/CFG;lip lag:audio±2f;voice:same ID/settings."""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, f"entry length {len(ENTRY)} outside 1..1000"
    assert ENTRY.strip(), "entry is only whitespace"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path}: {len(ENTRY)} characters")
    with open(path, encoding="utf-8") as f:
        read_back = f.read()
    assert read_back == ENTRY, "read-back mismatch"
    assert 1 <= len(read_back) <= 1000
    print(f"verified read-back: {len(read_back)} characters, exact match")


if __name__ == "__main__":
    main()
