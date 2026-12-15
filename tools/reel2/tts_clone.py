#!/usr/bin/env python3
"""Geklonte Stimme (seit 15.12.2026, Person): nimmt fertig gesprochene und geprüfte Sätze
(CLONE=<ordner>/vox, Dateien vox_<i>.wav, erzeugt mit stimme-leitung/werkzeug-reel) und ermittelt Wortzeiten mit faster-whisper.
Aufruf wie tts.py: <say.json> <outdir> <ignoriert>. Sprechregeln: regelwerk/sprechregie-stimme.md"""
import json, os, pathlib, re, subprocess, sys
import numpy as np, soundfile as sf
from faster_whisper import WhisperModel
SR = 24000; TARGET_RMS = 10 ** (-20 / 20)
pre = os.environ["CLONE"]
say = json.load(open(sys.argv[1])); out = pathlib.Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
wm = WhisperModel("small", device="cpu", compute_type="int8")
res = []
for i, line in enumerate(say):
    a = np.frombuffer(subprocess.run(["ffmpeg", "-loglevel", "error", "-i", f"{pre}_{i}.wav", "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"],
                                     capture_output=True).stdout, np.float32).copy()
    idx = np.where(np.abs(a) > 0.02 * np.abs(a).max())[0]; s0 = max(idx[0] - 240, 0); a = a[s0: idx[-1] + 480]
    f = 480; a[:f] *= np.linspace(0, 1, f); a[-f:] *= np.linspace(1, 0, f)
    a = a * (TARGET_RMS / max(np.sqrt(np.mean(a ** 2)), 1e-6))
    if np.abs(a).max() > 0.9: a = a / np.abs(a).max() * 0.9
    sf.write(out / f"line-{i:02d}.wav", a, SR, subtype="PCM_16")
    a16 = np.interp(np.arange(0, len(a), SR / 16000), np.arange(len(a)), a).astype(np.float32)
    segs, _ = wm.transcribe(a16, language="de", word_timestamps=True)
    ww = [(w.word.strip(), w.start, w.end) for s in segs for w in s.words]
    raw = re.findall(r"[\wäöüÄÖÜß'\-]+[,.!?:]?", line.replace("„", "").replace("“", ""))
    if len(ww) == len(raw):
        words = [(r, b, e) for r, (_, b, e) in zip(raw, ww)]
    else:  # Zeit nach Buchstaben verteilen
        b0 = ww[0][1] if ww else 0.0; e0 = ww[-1][2] if ww else len(a) / SR
        L = np.array([len(r) + 2 for r in raw], float); c = np.concatenate([[0], np.cumsum(L)]) / L.sum() * (e0 - b0) + b0
        words = [(r, float(c[k]), float(c[k + 1])) for k, r in enumerate(raw)]
    res.append({"len": len(a) / SR, "words": words})
    print(i, round(len(a) / SR, 2), line, "|", " ".join(w for w, _, _ in ww), "!!! über 5 s" if len(a) / SR > 5 else "")
json.dump(res, open(out / "timing.json", "w"), ensure_ascii=False, indent=1)
