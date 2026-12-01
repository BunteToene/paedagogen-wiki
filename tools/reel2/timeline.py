#!/usr/bin/env python3
"""Zeitplan aus den Wortzeiten. Aufruf: python3 timeline.py <workdir> (liest say.json + voice/timing.json)"""
import json, os, re, sys, pathlib
W = pathlib.Path(sys.argv[1])
T = json.load(open(W / "voice/timing.json")); say = json.load(open(W / "say.json"))
GF = float(os.environ.get("GAPF", "1"))
GAP = [g * GF for g in [0.3, 0.35, 0.45, 0.3, 0.3, 0.55, 0.45]]
starts, t = [], 0.0
for i, l in enumerate(T):
    starts.append(round(t, 3)); t += l["len"] + (GAP[i] if i < len(GAP) else 0)
total = round(max(starts[-1] + T[-1]["len"] + 2.6, starts[-1] + 4.6), 2)
subs = []
for i, l in enumerate(T):
    ws = [(w, starts[i] + b, starts[i] + e) for w, b, e in l["words"]]
    raw = re.findall(r"[\wäöüÄÖÜß'\-]+[,.!?:]?", say[i].replace("„", "").replace("“", ""))
    chunk = []
    for k, (w, b, e) in enumerate(ws):
        chunk.append((raw[k] if k < len(raw) else w, b, e))
        txt = " ".join(c[0] for c in chunk)
        if len(chunk) == 3 or txt[-1] in ",.!?:" or len(txt) >= 13 or k == len(ws) - 1:
            subs.append({"t": txt.rstrip(",.:"), "a": chunk[0][1], "e": chunk[-1][2], "line": i}); chunk = []
for k in range(len(subs) - 1):
    subs[k]["e"] = min(subs[k]["e"] + 0.12, subs[k + 1]["a"])
subs[-1]["e"] += 0.3
L = [l["len"] for l in T]
promise_last = [s for s in subs if s["line"] == 2][-1]["a"]
tl = {"total": total, "starts": [starts[0]] + starts[2:], "lens": [L[0]] + L[2:], "subs": subs, "hook2": starts[1], "promise_pop": promise_last}
json.dump(tl, open(W / "timeline.json", "w"), ensure_ascii=False, indent=1)
print("Länge", total, "s")
