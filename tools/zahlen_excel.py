#!/usr/bin/env python3
"""Baut die Auswertungs-Excel aus einem Dashboard-Export.
Aufruf: python3 tools/zahlen_excel.py <export-ordner mit posts/ followers/ learnings/> <ziel.xlsx> "<Stand-Text>"
"""
import json, glob, sys
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter
S, OUT, STAND = sys.argv[1], sys.argv[2], sys.argv[3]
L = lambda c: [json.load(open(f)) for f in sorted(glob.glob(f"{S}/{c}/*.json"))]
posts, fol, lea = L("posts"), L("followers"), L("learnings")
wb = Workbook(); hf = Font(bold=True, color="FFFFFF"); fill = PatternFill("solid", fgColor="1F2A55")
def head(ws, row):
    ws.append(row)
    for c in ws[ws.max_row]:
        c.font = hf; c.fill = fill; c.alignment = Alignment(wrap_text=True, vertical="top")
def n(v): return v if isinstance(v, (int, float)) else 0
ws = wb.active; ws.title = "Übersicht"
tot = {"YouTube": sum(n(p.get("yt_views")) for p in posts), "Instagram": sum(n(p.get("ig_views")) for p in posts),
       "Facebook (Reels)": sum(n(p.get("fb_wiedergaben")) for p in posts), "TikTok": sum(n(p.get("tt_views")) for p in posts)}
ws.append([f"Pädagogen-Wiki: Zahlen, Stand {STAND}"]); ws["A1"].font = Font(bold=True, size=14)
ws.append([]); head(ws, ["Plattform", "Aufrufe gesamt"])
for k, v in tot.items(): ws.append([k, v])
ws.append(["Gesamt", sum(tot.values())])
for c in ws[ws.max_row]: c.font = Font(bold=True)
last = fol[-1] if fol else {}
ws.append([]); ws.append(["Follower aktuell", " · ".join(f"{k.capitalize()} {last.get(k) if last.get(k) is not None else '?'}" for k in ("instagram", "facebook", "youtube", "tiktok"))])
ws.append([]); ws.append(["Hinweis", "Facebook zählt Aufrufe nur bei Reels zuverlässig. YouTube- und TikTok-Zahlen kommen aus deinen Screenshots. Fragezeichen = noch keine Zahl."])
ws.column_dimensions["A"].width = 22; ws.column_dimensions["B"].width = 80
ws = wb.create_sheet("Posts")
cols = [("datum", "Datum"), ("uhrzeit", "Uhrzeit"), ("titel", "Titel"), ("format", "Format"), ("ig_views", "IG Aufrufe"), ("ig_reach", "IG Reichweite"),
        ("ig_likes", "IG Likes"), ("ig_kommentare", "IG Kommentare"), ("ig_gespeichert", "IG gespeichert"), ("ig_geteilt", "IG geteilt"),
        ("ig_wiedergabe_s", "IG Ø Wiedergabe (s)"), ("fb_wiedergaben", "FB Wiedergaben"), ("yt_views", "YouTube Aufrufe"), ("tt_views", "TikTok Aufrufe"), ("stand", "Stand / Notiz")]
head(ws, [c[1] for c in cols])
for p in sorted(posts, key=lambda p: (p["datum"], p.get("uhrzeit") or "19:30")):
    ws.append([(p.get("uhrzeit") or "19:30") if k == "uhrzeit" else p.get(k) for k, _ in cols])
for i, w in enumerate([11, 8, 42, 13, 10, 11, 8, 11, 11, 9, 12, 12, 12, 12, 60], 1): ws.column_dimensions[get_column_letter(i)].width = w
ws.freeze_panes = "A2"
ws = wb.create_sheet("Follower"); head(ws, ["Datum", "Instagram", "Facebook", "YouTube", "TikTok"])
for f in fol: ws.append([f["datum"], f.get("instagram"), f.get("facebook"), f.get("youtube"), f.get("tiktok")])
ws.column_dimensions["A"].width = 12
ws = wb.create_sheet("Erkenntnisse"); head(ws, ["Datum", "Was wir gelernt und geändert haben"])
for l in lea:
    ws.append([l["datum"], l["text"]]); ws.cell(ws.max_row, 2).alignment = Alignment(wrap_text=True, vertical="top")
ws.column_dimensions["A"].width = 12; ws.column_dimensions["B"].width = 110
wb.save(OUT)
print(tot, sum(tot.values()))
