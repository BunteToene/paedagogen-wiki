#!/usr/bin/env python3
"""Macht aus den Karussell-Bildern eines Posts ein YouTube-Short (1080x1920, stumm).
Aufruf: python3 tools/short_from_slides.py posts/<id> <ausgabe.mp4>
"""
import json
import pathlib
import subprocess
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from lesezeit import carousel_durations  # noqa: E402

d = pathlib.Path(sys.argv[1])
out = sys.argv[2]
slides = sorted(d.glob("slide-*.jpg"))
fade = 0.3
spec = d / "spec.json"
design = json.loads(spec.read_text(encoding="utf-8")).get("design", {}) if spec.exists() else {}
durs = carousel_durations(design) if design.get("items") else []
if len(durs) != len(slides):  # ohne passende spec.json: feste, großzügige Zeiten
    durs = [4.0] + [7.0] * (len(slides) - 2) + [4.5]
durs = [t + fade for t in durs]
print("Dauer pro Bild:", durs, "gesamt", round(sum(durs) - fade * (len(slides) - 1), 1), "s")
args = ["ffmpeg", "-y", "-loglevel", "error"]
for s, t in zip(slides, durs):
    args += ["-loop", "1", "-t", str(t), "-i", str(s)]
total = sum(durs) - fade * (len(slides) - 1)
args += ["-f", "lavfi", "-t", f"{total:.2f}", "-i", "anullsrc=r=44100:cl=stereo"]
fc = [f"[{i}:v]scale=1080:1350,pad=1080:1920:0:285:color=0xFBF7EF,setsar=1[p{i}]" for i in range(len(slides))]
prev, off = "[p0]", 0.0
for i in range(1, len(slides)):
    off += durs[i - 1] - fade
    fc.append(f"{prev}[p{i}]xfade=transition=fade:duration={fade}:offset={off:.2f}[v{i}]")
    prev = f"[v{i}]"
fc.append(f"{prev}format=yuv420p,fps=30[out]")
args += ["-filter_complex", ";".join(fc), "-map", "[out]", "-map", f"{len(slides)}:a", "-c:v", "libx264",
         "-crf", "20", "-c:a", "aac", "-shortest", "-movflags", "+faststart", out]
subprocess.run(args, check=True)
