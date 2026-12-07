import os
import sys

TEXT = """LOCK FIRST: make a character sheet (3 views, expressions) for "Milo: small orange tabby, big green eyes, blue knitted scarf", save REF.png, seed 4217. TEMPLATE: "[REF.png] + [Milo text verbatim] + [one scene action] + Pixar-style 3D, soft warm lighting, 9:16, 24fps, smooth motion, no text". WORKFLOW: 1) Midjourney --cref REF.png --cw 80; 2) keyframes in Flux with REF.png; 3) animate in Runway Gen-4, motion brush on Milo only, camera locked/slow push-in; 4) sound: clone Milo's meow in ElevenLabs, reuse that voice ID every scene; one rain loop + piano track from Suno, same stems under all scenes at -18 LUFS; 5) edit in CapCut, export 1080x1920, 24fps, H.264. S1: Milo walks in gentle rain, lantern unlit, rain only. S2: same prompt + "lantern glows warm gold, rain turns to sparkles", piano enters. S3: same prompt + "Milo shares the light with friends under an umbrella", full piano, one meow. CARRY-OVER: each scene's last frame starts the next; REF.png, seed, voice ID, music never change."""
MAX_CHARS = 1000


def validate(text):
    if not text or not text.strip():
        raise ValueError("text is blank")
    if "\n" in text or "\r" in text:
        raise ValueError("text must be a single paragraph")
    if len(text) > MAX_CHARS:
        raise ValueError("text is over %d characters" % MAX_CHARS)
    return text


def main():
    try:
        text = validate(TEXT)
    except ValueError as exc:
        print("refusing to write entry: %s" % exc, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
