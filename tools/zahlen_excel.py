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
       "Facebook (Reels)": sum(n(p.get("fb_wiedergaben")) for p in posts), "TikTok": sum(n(p.get("tt_views")) for p in posts),
       "LinkedIn": sum(n(p.get("li_views")) for p in posts)}
ws.append([f"Pädagogen-Wiki: Zahlen, Stand {STAND}"]); ws["A1"].font = Font(bold=True, size=14)
ws.append([]); head(ws, ["Plattform", "Aufrufe gesamt"])
for k, v in tot.items(): ws.append([k, v])
ws.append(["Gesamt", sum(tot.values())])
for c in ws[ws.max_row]: c.font = Font(bold=True)
last = fol[-1] if fol else {}
ws.append([]); ws.append(["Follower aktuell", " · ".join(f"{k.capitalize()} {last.get(k) if last.get(k) is not None else '?'}" for k in ("instagram", "facebook", "youtube", "tiktok", "linkedin"))])
ws.append([]); ws.append(["Hinweis", "Facebook zählt Aufrufe nur bei Reels zuverlässig. Instagram, Facebook und YouTube kommen aus den Schnittstellen, TikTok und LinkedIn aus deinen Exporten. LinkedIn-Videos stehen als eigene Zeilen (Format „LinkedIn-Video“). Fragezeichen = noch keine Zahl."])
ws.column_dimensions["A"].width = 22; ws.column_dimensions["B"].width = 80
ws = wb.create_sheet("Posts")
cols = [("datum", "Datum"), ("uhrzeit", "Uhrzeit"), ("titel", "Titel"), ("format", "Format"), ("ig_views", "IG Aufrufe"), ("ig_reach", "IG Reichweite"),
        ("ig_likes", "IG Likes"), ("ig_kommentare", "IG Kommentare"), ("ig_gespeichert", "IG gespeichert"), ("ig_geteilt", "IG geteilt"),
        ("laenge_s", "Videolänge (s)"), ("ig_wiedergabe_s", "IG Ø Wiedergabe (s)"), ("fb_wiedergaben", "FB Wiedergaben"), ("fb_wiedergabe_s", "FB Ø Wiedergabe (s)"), ("yt_views", "YouTube Aufrufe"), ("yt_wiedergabe_s", "YT Ø Wiedergabe (s)"), ("yt_angesehen_prozent", "YT % angesehen"), ("tt_views", "TikTok Aufrufe"), ("tt_wiedergabe_s", "TT Ø Wiedergabe (s)"), ("tt_ganz_angesehen_prozent", "TT % ganz angesehen"), ("li_views", "LinkedIn Aufrufe"), ("li_impressionen", "LinkedIn Impressionen"), ("li_klicks", "LinkedIn Klicks"), ("li_reaktionen", "LinkedIn Reaktionen"), ("stand", "Stand / Notiz")]
head(ws, [c[1] for c in cols])
for p in sorted(posts, key=lambda p: (p["datum"], p.get("uhrzeit") or "19:30")):
    ws.append([(p.get("uhrzeit") or "19:30") if k == "uhrzeit" else p.get(k) for k, _ in cols])
for i, w in enumerate([11, 8, 42, 13, 10, 11, 8, 11, 11, 9, 11, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 60], 1): ws.column_dimensions[get_column_letter(i)].width = w
ws.freeze_panes = "A2"
# Zuschauzeit: wie viel vom Video wird im Schnitt gesehen?
from openpyxl.chart import BarChart, Reference
zs = wb.create_sheet("Zuschauzeit", 1)
head(zs, ["Datum", "Uhrzeit", "Titel", "Videolänge (s)", "IG Ø (s)", "IG % angesehen", "YT Ø (s)", "YT % angesehen", "TikTok Ø (s)", "FB Ø (s)", "FB % angesehen"])
vids = [p for p in sorted(posts, key=lambda p: (p["datum"], p.get("uhrzeit") or "19:30")) if p.get("laenge_s") and (p.get("ig_wiedergabe_s") or p.get("yt_wiedergabe_s") or p.get("tt_wiedergabe_s") or p.get("fb_wiedergabe_s"))]
for p in vids:
    L_ = p["laenge_s"]; ig = p.get("ig_wiedergabe_s"); fb = p.get("fb_wiedergabe_s"); yt = p.get("yt_wiedergabe_s"); ytp = p.get("yt_angesehen_prozent")
    zs.append([p["datum"], p.get("uhrzeit") or "19:30", p.get("titel"), L_, ig, round(ig / L_, 3) if ig else None, yt, round(ytp / 100, 3) if ytp is not None else None, p.get("tt_wiedergabe_s"), fb, round(min(fb / L_, 1), 3) if fb else None])
    for c in (6, 8, 11): zs.cell(zs.max_row, c).number_format = "0%"
zs.append([]); zs.append(["Ziel", "", "Ø Zuschauzeit über 8 s (etwa ein Drittel eines 25-s-Videos). YouTube-Werte aus YouTube Studio. Facebook zählt vermutlich Wiederholungen mit, deshalb dort oft länger als das Video (auf 100 % begrenzt)."])
for i, w in enumerate([11, 8, 50, 14, 10, 14, 10, 14, 12, 10, 14], 1): zs.column_dimensions[get_column_letter(i)].width = w
if vids:
    ch = BarChart(); ch.type = "bar"; ch.title = "Ø Zuschauzeit Instagram, YouTube, TikTok (Sekunden)"; ch.height = 9; ch.width = 18
    for col in (5, 7, 9): ch.add_data(Reference(zs, min_col=col, min_row=1, max_row=len(vids) + 1), titles_from_data=True)
    ch.set_categories(Reference(zs, min_col=3, min_row=2, max_row=len(vids) + 1))
    zs.add_chart(ch, "M2")
pv = wb["Posts"]
ch = BarChart(); ch.title = "Aufrufe je Post und Plattform"; ch.grouping = "stacked"; ch.overlap = 100; ch.height = 10; ch.width = 26
for col in (5, 13, 15, 18, 21):  # IG, FB, YT, TikTok, LinkedIn
    ch.add_data(Reference(pv, min_col=col, min_row=1, max_row=pv.max_row), titles_from_data=True)
ch.set_categories(Reference(pv, min_col=1, min_row=2, max_row=pv.max_row))
wb["Übersicht"].add_chart(ch, "A12")
ws = wb.create_sheet("Follower"); head(ws, ["Datum", "Instagram", "Facebook", "YouTube", "TikTok", "LinkedIn"])
for f in fol: ws.append([f["datum"], f.get("instagram"), f.get("facebook"), f.get("youtube"), f.get("tiktok"), f.get("linkedin")])
ws.column_dimensions["A"].width = 12
ws = wb.create_sheet("Erkenntnisse"); head(ws, ["Datum", "Was wir gelernt und geändert haben"])
for l in lea:
    ws.append([l["datum"], l["text"]]); ws.cell(ws.max_row, 2).alignment = Alignment(wrap_text=True, vertical="top")
ws.column_dimensions["A"].width = 12; ws.column_dimensions["B"].width = 110
wb.save(OUT)
print(tot, sum(tot.values()))
