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


def schnitt(a):
    """Schnitt am Satzende (Person 22.12.2026): Die fallende Betonung vor dem Punkt klingt ganz aus.
    Ende = letzter Abschnitt lauter als -45 dB unter dem lautesten, danach bleiben 0,15 s stehen (sanft ausgeblendet).
    Vorher lag die Grenze bei 2 % der Spitze und schnitt leise Endsilben ab."""
    n = SR // 100
    db = lambda x: np.array([10 * np.log10(np.mean(x[i:i + n] ** 2) + 1e-12) for i in range(0, len(x) - n, n)])
    r = db(a); laut = np.where(r > r.max() - 45)[0]
    s0, e0 = max(laut[0] * n - int(.03 * SR), 0), (laut[-1] + 1) * n
    a = np.concatenate([a, np.zeros(SR // 4, np.float32)])[s0:e0 + int(.15 * SR)].copy()
    f = int(.02 * SR); a[:f] *= np.linspace(0, 1, f); g = int(.1 * SR); a[-g:] *= np.linspace(1, 0, g) ** 1.5
    return a


def zahlpause(a, wm):
    """Nach „Eins.“, „Zwei.“, „Drei.“ mindestens 0,3 s Pause: Stille an der leisesten Stelle zwischen Zahl und nächstem Wort (Whisper-Wortzeiten) einfügen."""
    a16 = np.interp(np.arange(0, len(a), SR / 16000), np.arange(len(a)), a).astype(np.float32)
    ww = [w for s in wm.transcribe(a16, language="de", word_timestamps=True)[0] for w in s.words]
    n = SR // 100
    r = np.array([10 * np.log10(np.mean(a[i:i + n] ** 2) + 1e-12) for i in range(0, len(a) - n, n)]); r -= r.max()
    lo, hi = int((ww[0].start + .15) * 100), min(int((ww[1].start + .2) * 100), len(r) - 5)
    m = lo + int(np.argmin(np.convolve(r[lo:hi], np.ones(3) / 3, "same")[1:-1])) + 1
    b = e = m
    while b > 0 and r[b - 1] < -30: b -= 1
    while e < len(r) - 1 and r[e + 1] < -30: e += 1
    alt = (e - b + 1) / 100 if r[m] < -30 else 0
    if alt < .3:
        k = m * n + n // 2; f = n // 2; x, y = a[:k].copy(), a[k:].copy()
        x[-f:] *= np.linspace(1, 0, f); y[:f] *= np.linspace(0, 1, f)
        a = np.concatenate([x, np.zeros(int((.3 - alt) * SR), np.float32), y])
    print(f"   Zahl: Stelle {m / 100:.2f} s ({r[m]:.0f} dB), Whisper {ww[0].word}{ww[0].end:.2f} / {ww[1].word}{ww[1].start:.2f}, Pause {alt:.2f} -> {max(alt, .3):.2f} s")
    return a


wm = WhisperModel("small", device="cpu", compute_type="int8")
res = []
for i, line in enumerate(say):
    a = np.frombuffer(subprocess.run(["ffmpeg", "-loglevel", "error", "-i", f"{pre}_{i}.wav", "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"],
                                     capture_output=True).stdout, np.float32).copy()
    a = schnitt(a)
    if re.match(r"(Eins|Zwei|Drei)\. ", line): a = zahlpause(a, wm)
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
