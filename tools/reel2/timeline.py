#!/usr/bin/env python3
"""Zeitplan aus den Wortzeiten. Aufruf: python3 timeline.py <workdir> (liest say.json + voice/timing.json)"""
import json, os, re, sys, pathlib
W = pathlib.Path(sys.argv[1])
T = json.load(open(W / "voice/timing.json")); say = json.load(open(W / "say.json"))
GF = float(os.environ.get("GAPF", "1"))
# Pausen nach jedem Satz (02.12.: etwas mehr Luft, damit Inhalte ankommen; vor der Schlussfrage am längsten)
# seit 22.12.: dazu kommen 0,15 s Auslauf je Satz aus tts_clone.py, also nach jedem Punkt mindestens 0,5 s Pause
GAP = [g * GF for g in [0.35, 0.35, 0.45, 0.4, 0.4, 0.5, 0.55]]
starts, t = [], 0.0
for i, l in enumerate(T):
    starts.append(round(t, 3)); t += l["len"] + (GAP[i] if i < len(GAP) else 0)
total = round(max(starts[-1] + T[-1]["len"] + 1.9, starts[-1] + 3.8), 2)
subs = []
for i, l in enumerate(T):
    ws = [(w, starts[i] + b, starts[i] + e) for w, b, e in l["words"]]
    raw = re.findall(r"[\wäöüÄÖÜß'\-]+[,.!?:]?", say[i].replace("„", "").replace("“", ""))
    chunk = []
    for k, (w, b, e) in enumerate(ws):
        chunk.append((raw[k] if k < len(raw) else w, b, e))
        txt = " ".join(c[0] for c in chunk)
        if len(chunk) == 3 or txt[-1] in ",.!?:" or len(txt) >= 13 or k == len(ws) - 1:
            subs.append({"t": txt.rstrip(",.:"), "a": chunk[0][1], "e": chunk[-1][2], "line": i, "w": [[c[0].rstrip(",.:"), round(c[1], 3), round(c[2], 3)] for c in chunk]}); chunk = []
# Schlüsselwort je Satz farbig markieren (aus spec v2 "keys" oder automatisch das längste Wort ab 7 Buchstaben)
KEYS = json.load(open(W / "keys.json")) if (W / "keys.json").exists() else [None] * len(T)
for i in range(len(T)):
    if i in (0, len(T) - 1): continue  # Hook und Schluss ohne Markierung
    cand = [w for s in subs if s["line"] == i for w in re.findall(r"[\wäöüÄÖÜß\-]+", s["t"])]
    key = KEYS[i] if i < len(KEYS) and KEYS[i] else max(cand, key=len, default="")
    if len(key) < 7 and not (i < len(KEYS) and KEYS[i]): continue
    for s in subs:
        if s["line"] == i and re.search(r"(?<![\wäöüß])" + re.escape(key) + r"(?![\wäöüß])", s["t"]):
            s["hl"] = key; break
for k in range(len(subs) - 1):
    subs[k]["e"] = min(subs[k]["e"] + 0.12, subs[k + 1]["a"])
subs[-1]["e"] += 0.3
L = [l["len"] for l in T]
promise_last = [s for s in subs if s["line"] == 2][-1]["a"]
tl = {"total": total, "starts": [starts[0]] + starts[2:], "lens": [L[0]] + L[2:], "subs": subs, "hook2": starts[1], "promise_pop": promise_last,
      # leise Klick-Töne: Versprechen-Pille, 3 Karten, Schluss-Pille
      "sfx": [round(promise_last, 3)] + [round(starts[3 + i] - 0.05, 3) for i in range(3)] + [round(starts[7] + L[7] + 0.1, 3)]}
json.dump(tl, open(W / "timeline.json", "w"), ensure_ascii=False, indent=1)
print("Länge", total, "s")
