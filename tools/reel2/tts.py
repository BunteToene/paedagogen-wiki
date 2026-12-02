#!/usr/bin/env python3
"""Victoria (Kokoro-ONNX) spricht die Zeilen ein, mit Wortzeiten.
Aufruf: python3 tts.py <say.json (Liste von Sätzen)> <outdir> <modell-ordner>
Unbekannte Wörter: Lautschrift per espeak-ng (wie stimme/werkzeug-v2/g2p_de.py)."""
import functools, glob, json, os, pathlib, re, subprocess, sys
import numpy as np, onnxruntime as ort, soundfile as sf
M = pathlib.Path(sys.argv[3])
D = json.load(open(M / "dict_de.json")); D["geht's"] = "ɡˈeːts"
V = json.load(open(M / "vocab_index.json"))["vocab"]
sess = ort.InferenceSession(str(M / "kokoro-e2e.onnx"))
voice = np.fromfile(sorted(glob.glob(str(M / "voices/*.bin")))[0], dtype=np.float32).reshape(1, 256)
SR, SPEED = 24000, float(os.environ.get("SPEED", "0.9"))  # Fassung A (Person, 01.12.)
# Sprechregie nach Briefing der Person (02.12.2026): warm, ruhig, natürlich, moderates Tempo.
# Tempo je Rolle (say-Reihenfolge hook1, hook2, promise, item1-3, why, end):
# Einstieg aufmerksam aber ohne Hektik, Erklärteil ruhig, Schlussfrage langsamer und einladend.
ROLE = [1.02, 1.0, 0.98, 1.0, 1.0, 1.0, 0.97, 0.95]
EMPH = 10 ** (2.5 / 20)   # Schlüsselwort sanft betonen: +2,5 dB
TARGET_RMS = 10 ** (-20 / 20)  # alle Sätze gleich laut, damit nichts abgehackt wirkt
np.random.seed(7)

@functools.lru_cache(None)
def espeak(w):
    p = subprocess.run(["espeak-ng", "-v", "de", "-q", "--ipa", w], capture_output=True, text=True).stdout.strip()
    for a, b in [("aɪ", "I"), ("aʊ", "W"), ("ɔʏ", "ɔø"), ("ts", "ʦ"), ("tʃ", "ʧ"), ("dʒ", "ʤ"), ("ɐ", "ɜ"), ("ʏ", "y"), (" ", "")]:
        p = p.replace(a, b)
    return p

def lookup(t):
    return D.get(t.lower()) or D.get(t.lower().replace("'", "")) or espeak(t)

def synth(text, speed=SPEED):
    text = text.replace("„", "").replace("“", "").replace("–", ",").replace("-", " ")
    text = re.sub(r"\d+", lambda m: {"1": "eins", "2": "zwei", "3": "drei", "4": "vier", "5": "fünf", "10": "zehn"}.get(m.group(), m.group()), text)
    toks = re.findall(r"[\wäöüÄÖÜß']+|[,.!?:]", text)
    ph, wspan = "", []
    for t in toks:
        if re.match(r"[\w']", t):
            p = lookup(t)
            if ph and ph[-1] != " ": ph += " "
            s = len(ph); ph += p; wspan.append((t, s, len(ph)))
        else:
            ph += {":": ","}.get(t, t)
    ids = [0] + [V[c] for c in ph if c in V] + [0]
    pos, k = [], 1
    for c in ph:
        pos.append(k); k += (c in V)
    assert len(ids) <= 128, ("Satz zu lang, bitte kürzen", text, len(ids))
    ii = np.zeros((1, 128), np.int64); ii[0, :len(ids)] = ids
    am = np.zeros((1, 128), np.int64); am[0, :len(ids)] = 1
    a, n, dur = sess.run(None, {"input_ids": ii, "attention_mask": am, "ref_s": voice,
                                "speed": np.array([speed], np.float32), "random_phases": np.random.rand(1, 9).astype(np.float32)})
    a = a.flatten()[:int(n[0])]
    cum = np.concatenate([[0], np.cumsum(dur[0, :len(ids)])])
    scale = len(a) / SR / cum[-1]
    return a, [(w, float(cum[pos[s]] * scale), float(cum[pos[e - 1] + 1] * scale)) for w, s, e in wspan]

say = json.load(open(sys.argv[1]))
kf = pathlib.Path(sys.argv[1]).with_name("keys.json")
KEYS = json.load(open(kf)) if kf.exists() else [None] * len(say)
out = pathlib.Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
res = []
for i, line in enumerate(say):
    # Ausrufezeichen nur im Hook; sonst Punkt, damit Aufforderungen freundlich statt laut klingen
    spoken = line if i == 0 else line.replace("!", ".")
    a, words = synth(spoken, SPEED * (ROLE[i] if i < len(ROLE) else 1.0))
    idx = np.where(np.abs(a) > 0.01)[0]; s0 = max(idx[0] - 240, 0); a = a[s0: idx[-1] + 480]
    off = s0 / SR
    words = [(w, max(b - off, 0), max(e - off, 0)) for w, b, e in words]
    # sanfte Betonung des Schlüsselworts (wie die farbige Markierung im Untertitel; Hook und Schluss ohne)
    if 0 < i < len(say) - 1:
        key = KEYS[i] if i < len(KEYS) and KEYS[i] else max((w for w, _, _ in words), key=len, default="")
        if len(key) >= 7 or (i < len(KEYS) and KEYS[i]):
            for w, b, e in words:
                if w.lower().strip("'") == key.lower():
                    g = np.ones(len(a)); r = int(0.04 * SR)
                    b0, e0 = int(b * SR), min(int(e * SR), len(a))
                    g[b0:e0] = EMPH
                    g[max(b0 - r, 0):b0] = np.linspace(1, EMPH, b0 - max(b0 - r, 0))
                    g[e0:min(e0 + r, len(a))] = np.linspace(EMPH, 1, min(e0 + r, len(a)) - e0)
                    a = a * g; break
    f = 480; a[:f] *= np.linspace(0, 1, f); a[-f:] *= np.linspace(1, 0, f)
    a = a * (TARGET_RMS / max(np.sqrt(np.mean(a ** 2)), 1e-6))
    if np.abs(a).max() > 0.9: a = a / np.abs(a).max() * 0.9
    sf.write(out / f"line-{i:02d}.wav", a, SR, subtype="PCM_16")
    res.append({"len": len(a) / SR, "words": words})
    print(i, round(len(a) / SR, 2), spoken, "!!! über 5 s" if len(a) / SR > 5 else "")
json.dump(res, open(out / "timing.json", "w"), ensure_ascii=False, indent=1)
