#!/usr/bin/env python3
"""Paket-Ordner fürs Wochenpaket 21.–27.12.2026 aus posts/ und tools/woche_kw52.py.
Je Video genau 1 Video + 1 Vorschaubild (Kinder-Cover, zugleich YouTube-, TikTok- und LinkedIn-Coverbild; Person 14./16.12.).
Setzt vorher das Kinder-Cover als cover.jpg in jeden Post-Ordner (build.py überschreibt cover.jpg mit einem Videobild).
Aufruf (im Repo-Ordner): python3 tools/paket_kw52.py <zielordner>"""
import importlib.util, json, pathlib, shutil, subprocess, sys, tempfile, datetime as dt
from PIL import Image
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill

ROOT = pathlib.Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("w", ROOT / "tools" / "woche_kw52.py")
w = importlib.util.module_from_spec(spec); spec.loader.exec_module(w)
Z = pathlib.Path(sys.argv[1]); (Z / "vorschaubilder").mkdir(parents=True, exist_ok=True); (Z / "texte").mkdir(exist_ok=True)
TAGE = ["Mo", "Di", "Mi", "Do", "Fr", "Sa", "So"]

# 1) Kinder-Cover rendern (tools/kind_cover/cover.js) direkt als cover.jpg der Posts
L = [{"out": str(ROOT / "posts" / k / "cover.jpg"), "text": v["cover_text"], "acc": v["accent"], "kid": v["kid"]} for k, v in w.P.items() if k < "2026-12-23"]
with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f:
    json.dump(L, f, ensure_ascii=False)
npm = subprocess.run(["npm", "root", "-g"], capture_output=True, text=True).stdout.strip()
subprocess.run(["node", str(ROOT / "tools/kind_cover/cover.js"), f.name], check=True, env={**__import__("os").environ, "NODE_PATH": npm})
# Ab 23.12.2026: Cover mit Szene (Person 22.12.2026), nie wieder mit dem Porträt überschreiben
with tempfile.TemporaryDirectory() as t:
    subprocess.run(["node", str(ROOT / "tools/kind_cover/szene.js"), str(ROOT / "tools/kind_cover/szenen_kw52.js"), t], check=True, env={**__import__("os").environ, "NODE_PATH": npm})
    for j in pathlib.Path(t).glob("*.jpg"):
        shutil.copy(j, ROOT / "posts" / j.stem / "cover.jpg")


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
    name = f"{d.day:02d}-12_{tag}_{v['uhrzeit'].replace(':', '')}_{thema}"
    src = ROOT / "posts" / pid
    shutil.copy2(src / "video.mp4", Z / f"{name}.mp4")
    shutil.copy2(src / "cover.jpg", Z / "vorschaubilder" / f"{name}.jpg")
    covers.append(src / "cover.jpg")
    p = json.loads((src / "post.json").read_text())
    yt, li = p["youtube"], v["linkedin"]
    rows.append([nr, tag, f"{d.day:02d}.12.2026", v["uhrzeit"], v["uhrzeit"], v["uhrzeit"], v["linkedin_zeit"], f"{name}.mp4",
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
             "Uhrzeit-Test 21.–27.12.: Mittag Mo/Mi/Fr 12:00, Di/Do 13:00, Sa/So 9:00; Abend im Wechsel 18:00 und 20:00. LinkedIn fest 8:30 und 16:30.",
             "Mo 12:00 ist die Probe „Teil 2“ zum besten Video der Vorwoche (Stress bei Kindern).",
             "TikTok: Musik „Spring In My Step“ ist im Video, Schalter „KI-generierter Inhalt“ an."]:
    h.append([line])
h.column_dimensions["A"].width = 130
wb.save(Z / "wochenpaket-21-bis-27-dezember.xlsx")

tw, th = 270, 480
sheet = Image.new("RGB", (tw * 7, th * 2), "white")
for i, t in enumerate(covers):
    sheet.paste(Image.open(t).convert("RGB").resize((tw, th)), ((i // 2) * tw, (i % 2) * th))
sheet.save(Z / "vorschau-alle-posts.jpg", quality=88)
print(len(rows), "Videos ->", Z)
