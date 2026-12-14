#!/usr/bin/env python3
"""Baut den Paket-Ordner fürs Wochenpaket 14.–20.12.2026 aus posts/ und tools/woche_kw51.py.
Aufruf: python3 tools/paket_kw51.py <zielordner> <ttk-ordner>"""
import importlib.util, json, pathlib, shutil, subprocess, sys
from PIL import Image, ImageDraw
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill

ROOT = pathlib.Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("w", ROOT / "tools" / "woche_kw51.py")
w = importlib.util.module_from_spec(spec); spec.loader.exec_module(w)
Z = pathlib.Path(sys.argv[1]); TTK = pathlib.Path(sys.argv[2])
(Z / "vorschaubilder").mkdir(parents=True, exist_ok=True)
(Z / "linkedin").mkdir(exist_ok=True); (Z / "tiktok-karussells").mkdir(exist_ok=True)
TAGE = ["Mo", "Di", "Mi", "Do", "Fr", "Sa", "So"]
import datetime as dt
sys.path.insert(0, str(ROOT / "tools")); from yt_thumb import thumb
TH = {  # YouTube-Vorschaubild mit großer Überschrift (ab 14.12. verbessert)
 "2026-12-14-wiki-wort-erstarren": "Kind wird ganz STILL?",
 "2026-12-14-wiki-wort-resilienz": "Was macht Kinder STARK?", "2026-12-15-eltern-fragen-geschenkeflut": "Zu viele GESCHENKE?",
 "2026-12-15-eltern-fragen-einschlafritual": "Kind will nicht SCHLAFEN?", "2026-12-16-5-minuten-idee-fingerspiele": "Kennst du die FINGERSPIELE?",
 "2026-12-16-5-minuten-idee-morgenkreis-advent": "Morgenkreis zu WUSELIG?", "2026-12-17-wiki-wort-positiv-formulieren": "Was statt VERBOTE?",
 "2026-12-17-wiki-wort-vielfalt-kinderbuecher": "Findet sich JEDES Kind?", "2026-12-18-alltags-tipp-anziehen-winter": "Anziehen dauert EWIG?",
 "2026-12-18-freitagsfrage-weihnachtsfeier": "Feier mit ELTERN?", "2026-12-19-musik-idee-musik-nur-extra": "Musik nur ein EXTRA?",
 "2026-12-19-musik-idee-kuechen-orchester": "Teure INSTRUMENTE nötig?", "2026-12-20-mythos-langeweile": "Langeweile SCHADET?",
 "2026-12-20-mythos-teilen": "Sofort TEILEN?"}


def dur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                                capture_output=True, text=True).stdout)


rows, ttk_rows, thumbs = [], [], []
for nr, (pid, v) in enumerate(w.P.items(), 1):
    d = dt.date.fromisoformat(pid[:10]); tag = TAGE[d.weekday()]
    thema = pid[11:]
    for pre in ("5-minuten-idee-", "wiki-wort-", "eltern-fragen-", "alltags-tipp-", "musik-idee-"):
        thema = thema.removeprefix(pre)
    name = f"{d.day:02d}-12_{tag}_{v['uhrzeit'].replace(':', '')}_{thema}"
    src = ROOT / "posts" / pid
    shutil.copy2(src / "video.mp4", Z / f"{name}.mp4")
    shutil.copy2(src / "cover.jpg", Z / "vorschaubilder" / f"{name}.jpg")
    if pid in TH:
        thumb(src / "cover.jpg", TH[pid], v["accent"], Z / "vorschaubilder" / f"{name}_youtube.jpg")
    thumbs.append(src / "cover.jpg")
    L = round(dur(src / "video.mp4"), 1)
    li = v.get("linkedin") or {}
    if li:
        lname = f"{d.day:02d}-12_{tag}_{thema}"
        shutil.copy2(src / "video.mp4", Z / "linkedin" / f"{lname}.mp4")
        im = Image.open(src / "cover.jpg").convert("RGB")
        ImageDraw.Draw(im).rectangle([0, 1440, 1080, 1640], fill=v["accent"])  # Untertitel-Band übermalen
        im.save(Z / "linkedin" / f"{lname}_vorschau.jpg", quality=92)
        (Z / "linkedin" / f"{lname}_linkedin-text.txt").write_text(
            f"Videotitel: {li['titel']}\n\n{li['text']}\n\n--- Erster Kommentar ---\n{li['kommentar']}\n", encoding="utf-8")
    ttk = v.get("tiktok_karussell")
    if ttk:
        tdir = Z / "tiktok-karussells" / f"{d.day:02d}-12_{tag}_{thema}"
        tdir.mkdir(exist_ok=True)
        for s in sorted((TTK / pid).glob("slide-*.jpg")):
            shutil.copy2(s, tdir / s.name)
        ttk_rows.append([tag, f"{d.day:02d}.12.", f"tiktok-karussells/{tdir.name}/", ttk["text"]])
    yt = json.loads((src / "post.json").read_text())["youtube"]  # aktueller Stand (paket_kw51_v2.py)
    rows.append([nr, tag, f"{d.day:02d}.12.2026", v["uhrzeit"], f"{name}.mp4", f"vorschaubilder/{name}_youtube.jpg" if pid in TH else f"vorschaubilder/{name}.jpg", L,
                 yt["title"], yt["description"], ", ".join(yt["tags"]), v["first_comment"], v["tiktok"],
                 li.get("titel", ""), li.get("text", ""), li.get("kommentar", "")])

wb = Workbook(); ws = wb.active; ws.title = "Videos"
head = ["Nr", "Tag", "Datum", "Uhrzeit", "Datei", "Vorschaubild", "Länge (s)", "YouTube-Titel", "YouTube-Beschreibung",
        "YouTube-Tags", "YouTube-Kommentar (anpinnen)", "TikTok-Text", "LinkedIn-Videotitel", "LinkedIn-Text", "LinkedIn-Erstkommentar"]
ws.append(head)
for r in rows: ws.append(r)
widths = [5, 5, 11, 8, 46, 30, 9, 45, 60, 40, 45, 50, 35, 60, 45]
for i, wd in enumerate(widths): ws.column_dimensions[chr(65 + i)].width = wd
for c in ws[1]: c.font = Font(bold=True, color="FFFFFF"); c.fill = PatternFill("solid", fgColor="1B2550")
for row in ws.iter_rows(min_row=2):
    for c in row: c.alignment = Alignment(wrap_text=True, vertical="top")
ws.freeze_panes = "A2"
w2 = wb.create_sheet("TikTok-Karussells")
w2.append(["Tag", "Datum", "Ordner (Bilder in Reihenfolge)", "TikTok-Text"])
for r in ttk_rows: w2.append(r)
w2.append([])
w2.append(["Hinweis", "", "Als Foto-Karussell hochladen, Musik in TikTok: „Spring In My Step“, „KI-generierter Inhalt“ an.", ""])
for i, wd in enumerate([6, 9, 45, 80]): w2.column_dimensions[chr(65 + i)].width = wd
for c in w2[1]: c.font = Font(bold=True, color="FFFFFF"); c.fill = PatternFill("solid", fgColor="1B2550")
for row in w2.iter_rows(min_row=2):
    for c in row: c.alignment = Alignment(wrap_text=True, vertical="top")
wb.save(Z / "wochenpaket-14-bis-20-dezember.xlsx")

# Vorschau aller 14 Titelbilder (2 Zeilen x 7 Tage)
tw, th = 270, 480
sheet = Image.new("RGB", (tw * 7, th * 2), "white")
for i, t in enumerate(thumbs):
    sheet.paste(Image.open(t).convert("RGB").resize((tw, th)), ((i // 2) * tw, (i % 2) * th))
sheet.save(Z / "vorschau-alle-posts.jpg", quality=88)
print(len(rows), "Videos,", len(ttk_rows), "TikTok-Karussells ->", Z)
