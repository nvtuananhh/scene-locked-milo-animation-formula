import os

ENTRY = """MILO FORMULA: scene prompt = LOCK + beat + SOUND + GRADE. Paste LOCK verbatim.
LOCK: Milo, small orange tabby, white chest + white left paw, 3 dark forehead stripes, green eyes, pink nose, kitten-size, red collar + brass bell. Lantern: round paper lantern, amber glow, bamboo ribs.
SOUND (all scenes): rain -18dB + lantern hum 60Hz, piano single notes, no dialogue; whisper narrator S6.
GRADE: teal shadows, amber highlights; locked-off camera, slow push-in S2/S6.
CHAIN: Kling 2.1 Pro, 24fps, 1280x720, 5s/shot, seeds 11-16, CFG 0.5; Topaz 2x; DaVinci.
SCENES:
1 Rainy street: Milo under an awning, lantern dark.
2 First light: paw touches lantern, glow wakes.
3 Alley chase: lantern swings, light paints puddles.
4 Rooftop: Milo carries the lantern over the city.
5 Bridge: lantern lights the crossing.
6 Glow: lantern opens, warm light fills the street, Milo asleep.
CHECK: first vs last frame - same stripes, eyes, collar, ribs. Drift? Re-seed S1 still, re-paste LOCK, re-render."""


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 1000, len(text)
    assert text.strip()
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
