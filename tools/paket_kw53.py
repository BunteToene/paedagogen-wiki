#!/usr/bin/env python3
"""Paket-Ordner fürs Sonderpaket 28.12.2026 bis 04.01.2027 aus posts/ und tools/woche_kw53.py.
Je Video genau 1 Video + 1 Vorschaubild (Kinder-Cover, zugleich YouTube-, TikTok- und LinkedIn-Coverbild; Person 14./16.12.).
Setzt vorher das Kinder-Cover als cover.jpg in jeden Post-Ordner (build.py überschreibt cover.jpg mit einem Videobild).
Aufruf (im Repo-Ordner): python3 tools/paket_kw53.py <zielordner>"""
import importlib.util, json, pathlib, shutil, subprocess, sys, tempfile, datetime as dt
from PIL import Image
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill

ROOT = pathlib.Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("w", ROOT / "tools" / "woche_kw53.py")
w = importlib.util.module_from_spec(spec); spec.loader.exec_module(w)
Z = pathlib.Path(sys.argv[1]); (Z / "vorschaubilder").mkdir(parents=True, exist_ok=True); (Z / "texte").mkdir(exist_ok=True); (Z / "youtube-shorts-titelbild").mkdir(exist_ok=True)
TAGE = ["Mo", "Di", "Mi", "Do", "Fr", "Sa", "So"]

# 1) Kinder-Cover rendern (tools/kind_cover/cover.js) direkt als cover.jpg der Posts
L = [{"out": str(ROOT / "posts" / k / "cover.jpg"), "text": v["cover_text"], "acc": v["accent"], "kid": v["kid"]} for k, v in w.P.items()]
with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f:
    json.dump(L, f, ensure_ascii=False)
npm = subprocess.run(["npm", "root", "-g"], capture_output=True, text=True).stdout.strip()
subprocess.run(["node", str(ROOT / "tools/kind_cover/cover.js"), f.name], check=True, env={**__import__("os").environ, "NODE_PATH": npm})


def dur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                                capture_output=True, text=True).stdout)


rows, covers = [], []
for nr, (pid, v) in enumerate(w.P.items(), 1):
    d = dt.date.fromisoformat(pid[:10]); tag = TAGE[d.weekday()]
    thema = pid[11:]
    for pre in ("5-minuten-idee-", "wiki-wort-", "eltern-fragen-", "alltags-tipp-", "musik-idee-", "mythos-"):
        thema = thema.removeprefix(pre)
    if pid.split("-")[3] == "mythos": thema = "mythos-" + thema
    name = f"{d.day:02d}-{d.month:02d}_{tag}_{v['uhrzeit'].replace(':', '')}_{thema}"
    src = ROOT / "posts" / pid
    shutil.copy2(src / "video.mp4", Z / f"{name}.mp4")
    shutil.copy2(src / "cover.jpg", Z / "vorschaubilder" / f"{name}.jpg")
    shutil.copy2(src / "cover.jpg", Z / "youtube-shorts-titelbild" / f"{name}.jpg")
    covers.append(src / "cover.jpg")
    p = json.loads((src / "post.json").read_text())
    yt, li = p["youtube"], v["linkedin"]
    rows.append([nr, tag, f"{d:%d.%m.%Y}", v["uhrzeit"], v["uhrzeit"], v["uhrzeit"], v["linkedin_zeit"], f"{name}.mp4",
                 f"vorschaubilder/{name}.jpg", round(dur(src / "video.mp4"), 1), v["suchwort"], yt["title"], yt["description"],
                 ", ".join(yt["tags"]), p["first_comment"], v["tiktok"], li["titel"], li["text"], li["kommentar"]])
    # Kopierblöcke je Video als Textdatei (für den Einzel-Versand nach der Freigabe)
    (Z / "texte" / f"{name}.txt").write_text(
        f"Planzeiten: Instagram/Facebook/YouTube automatisch {v['uhrzeit']} (YouTube NICHT selbst hochladen) · TikTok {v['uhrzeit']} · LinkedIn {v['linkedin_zeit']}\n\n"
        f"=== TikTok-Beschreibung ===\n{v['tiktok']}\n\n"
        f"=== LinkedIn-Titel ===\n{li['titel']}\n\n=== LinkedIn-Text ===\n{li['text']}\n\n=== LinkedIn-Erstkommentar ===\n{li['kommentar']}\n", encoding="utf-8")

wb = Workbook(); ws = wb.active; ws.title = "Videos"
head = ["Nr", "Tag", "Datum", "Instagram/Facebook (automatisch)", "YouTube (automatisch)", "TikTok", "LinkedIn", "Datei", "Vorschaubild (alle Plattformen)",
        "Länge (s)", "Suchwort", "YouTube-Titel", "YouTube-Beschreibung", "YouTube-Tags", "YouTube-Kommentar (automatisch, Anpinnen optional)", "TikTok-Text",
        "LinkedIn-Videotitel", "LinkedIn-Text", "LinkedIn-Erstkommentar"]
ws.append(head)
for r in rows: ws.append(r)
widths = [5, 5, 11, 14, 9, 9, 9, 44, 44, 9, 24, 45, 60, 40, 45, 50, 40, 60, 45]
from openpyxl.utils import get_column_letter
for i, wd in enumerate(widths): ws.column_dimensions[get_column_letter(i + 1)].width = wd
for c in ws[1]: c.font = Font(bold=True, color="FFFFFF"); c.fill = PatternFill("solid", fgColor="1B2550"); c.alignment = Alignment(wrap_text=True)
for row in ws.iter_rows(min_row=2):
    for c in row: c.alignment = Alignment(wrap_text=True, vertical="top")
ws.freeze_panes = "A2"
h = wb.create_sheet("Hinweise")
for line in ["Instagram, Facebook und YouTube posten automatisch nach der Freigabe (nur Reels/Shorts). YouTube bitte NICHT selbst hochladen, sonst gibt es doppelte Videos. Den Kommentar kannst du in YouTube Studio anpinnen.",
             "TikTok und LinkedIn: je Video dieselbe Datei und dasselbe Vorschaubild hochladen (Vorschaubild = LinkedIn-Coverbild).",
             "Uhrzeit-Test, gegenüber der Vorwoche getauscht: Mo/Mi/Fr 13:00 und 20:00, Di/Do 12:00 und 18:00, Sa 9:00 und 18:00, So 9:00 und 20:00, Mo 04.01. 12:00 und 18:00. LinkedIn fest 8:30 und 16:30.",
             "Di 29.12. 12:00 ist „Teil 2“ zum Einschlafritual, dem stärksten Video der Vorwoche ohne Weihnachtsthema.",
             "2 Karussells zusätzlich (Test bis 24.01.): Mi 30.12. 9:00 Anziehen im Winter und Sa 02.01. 12:00 Einschlafritual. Instagram und Facebook automatisch. TikTok-Bilder und LinkedIn-PDF liegen im Ordner karussells, Texte im Blatt Karussells.",
             "Abend-Story jeden Tag 19:30 auf Instagram und Facebook automatisch. Ideen mit Sticker: texte/stories-mit-sticker-28-12-bis-04-01.md (freiwillig).",
             "Urlaub: TikTok (am Computer) und LinkedIn haben eine eigene Planen-Funktion. So kannst du mehrere Tage auf einmal vorbereiten.",
             "TikTok: Musik „Spring In My Step“ ist im Video, Schalter „KI-generierter Inhalt“ an."]:
    h.append([line])
h.column_dimensions["A"].width = 130
kb = wb.create_sheet("Karussells")
kb.append(["Datum", "Instagram/Facebook (automatisch)", "TikTok-Fotos (selbst)", "LinkedIn-PDF (selbst)", "Ordner", "Titel (TikTok/LinkedIn)", "TikTok- und LinkedIn-Text", "Erstkommentar"])
for pid, zeit in (("2026-12-30-alltags-tipp-anziehen-winter-karussell", "9:00"), ("2027-01-02-eltern-fragen-einschlafritual-karussell", "12:00")):
    p = json.loads((ROOT / "posts" / pid / "post.json").read_text()); o = next((Z / "karussells").glob(f"{pid[8:10]}-*")).name
    titel, kom = p["caption"].split("\n")[0].replace(" 👇", ""), p["first_comment"]
    kb.append([f"{pid[8:10]}.{pid[5:7]}.{pid[:4]}", zeit, "15:00", "12:00", f"karussells/{o}", titel, p["caption"], kom])
    (Z / "karussells" / o / "text.txt").write_text(f"Planzeiten: Instagram/Facebook automatisch {zeit} · LinkedIn-PDF 12:00 · TikTok-Fotos 15:00\n\n=== Titel ===\n{titel}\n\n=== Text für TikTok und LinkedIn ===\n{p['caption']}\n\n=== Erstkommentar ===\n{kom}\n", encoding="utf-8")
for i, wd in enumerate([11, 16, 14, 14, 42, 44, 70, 45]): kb.column_dimensions[get_column_letter(i + 1)].width = wd
for row in kb.iter_rows():
    for c in row: c.alignment = Alignment(wrap_text=True, vertical="top"); c.font = Font(bold=c.row == 1)
wb.save(Z / "wochenpaket-28-dezember-bis-4-januar.xlsx")

tw, th = 270, 480
sheet = Image.new("RGB", (tw * 8, th * 2), "white")
for i, t in enumerate(covers):
    sheet.paste(Image.open(t).convert("RGB").resize((tw, th)), ((i // 2) * tw, (i % 2) * th))
sheet.save(Z / "vorschau-alle-posts.jpg", quality=88)
print(len(rows), "Videos ->", Z)
