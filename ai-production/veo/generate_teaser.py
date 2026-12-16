#!/usr/bin/env python3
"""Generate the Marea Brava teaser with Veo 3 via the Gemini API.

Reads shots.json, generates one ~8s clip per shot, downloads each mp4 into
clips/. Safe to re-run: shots already downloaded are skipped.

Setup:
    pip install google-genai
    export GEMINI_API_KEY=your_key      # needs a billed Gemini API key
    python generate_teaser.py           # all shots
    python generate_teaser.py S01 S14   # only these shots

Optional image-to-video for face consistency: put a reference still at
refs/<ref>.png (ref = the "ref" field in shots.json, e.g. refs/mara.png).
If present, it's used as the first frame. Multi-char refs like
"esteban_mara" look for refs/esteban_mara.png.

Model: Veo 3.1 preview by default. Override with VEO_MODEL env var, e.g.
    export VEO_MODEL=veo-3.0-generate-001
Check your account's available models if the default is rejected.

NOTE: every clip costs money. This script is written but UNVERIFIED
against a live key here — do a single-shot test run (python
generate_teaser.py S19) before generating all 22.
"""
import json
import os
import sys
import time
from pathlib import Path

try:
    from google import genai
    from google.genai import types
except ImportError:
    sys.exit("Missing SDK. Run: pip install google-genai")

HERE = Path(__file__).resolve().parent
SHOTS = json.loads((HERE / "shots.json").read_text())
CLIPS = HERE / "clips"
REFS = HERE / "refs"
CLIPS.mkdir(exist_ok=True)

MODEL = os.environ.get("VEO_MODEL", "veo-3.1-generate-preview")
POLL_SECONDS = 10


def main():
    key = os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")
    if not key:
        sys.exit("Set GEMINI_API_KEY (a billed Gemini API key).")
    client = genai.Client(api_key=key)

    wanted = set(a.upper() for a in sys.argv[1:])
    style = SHOTS["global_style"]
    shots = [s for s in SHOTS["shots"] if not wanted or s["id"] in wanted]
    print(f"Model: {MODEL}  |  {len(shots)} shot(s)")

    for shot in shots:
        sid = shot["id"]
        out = CLIPS / f"{sid}.mp4"
        if out.exists():
            print(f"{sid}: already have {out.name}, skip")
            continue

        prompt = f"{shot['prompt']}. {style}. Audio: {shot['audio']}."
        kwargs = {"model": MODEL, "prompt": prompt}

        # optional first-frame image for consistency
        if shot.get("ref"):
            img = REFS / f"{shot['ref']}.png"
            if img.exists():
                kwargs["image"] = types.Image(
                    image_bytes=img.read_bytes(), mime_type="image/png"
                )
                print(f"{sid}: using ref {img.name}")

        print(f"{sid}: generating ...")
        try:
            op = client.models.generate_videos(**kwargs)
        except Exception as e:
            print(f"{sid}: request failed: {e}")
            continue

        # poll the long-running operation
        while not op.done:
            time.sleep(POLL_SECONDS)
            op = client.operations.get(op)
        if getattr(op, "error", None):
            print(f"{sid}: generation error: {op.error}")
            continue

        try:
            vid = op.response.generated_videos[0]
            client.files.download(file=vid.video)
            vid.video.save(str(out))
            print(f"{sid}: saved {out}")
        except Exception as e:
            print(f"{sid}: download failed: {e}")

    print("Done. Clips in", CLIPS)
    print("Assemble: ./assemble.sh")


if __name__ == "__main__":
    main()
