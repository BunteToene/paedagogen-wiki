#!/usr/bin/env python3
"""Karussell-Test ab 28.12.2026 (Person 18.12.): bestes Video der Vorwoche zum Nachlesen, zusätzlich zu den Reels.
Seite 1 = Kinder-Cover, letzte Seite = Speichern. Instagram/Facebook automatisch; TikTok-Bilder (1080x1920) und LinkedIn-PDF für die Person.
Aufruf (im Repo-Ordner): python3 tools/karussell_kw53.py <paket-ordner>"""
import json, os, pathlib, shutil, subprocess, sys, tempfile
from PIL import Image
R = pathlib.Path(__file__).resolve().parent.parent
Z = pathlib.Path(sys.argv[1]) / "karussells"
ENV = {**os.environ, "NODE_PATH": subprocess.run(["npm", "root", "-g"], capture_output=True, text=True).stdout.strip()}
KI = "ℹ️ Mit KI-Unterstützung erstellt."
K = {
 "2026-12-30-alltags-tipp-anziehen-winter-karussell": dict(
  szene="karussell-anziehen", utc="2026-12-30T08:00:00+00:00", acc="#00A3C4", cover="Will dein Kind sich nicht ANZIEHEN?", titel="Anziehen im Winter: 5 Tipps zum Nachlesen",
  kid=dict(style="short", hair="#3B2A20", skin="#D9A273", skinSh="#C08A5C", mood="shy", teddy=True, pyjama=False, top="#F2B84B", top2="#E39E2E"),
  items=[["Kleidung in der Reihenfolge hinlegen", "Alles liegt der Reihe nach auf dem Boden. So sieht dein Kind, was als Nächstes kommt."],
         ["Erst Matschhose, dann Stiefel, dann Jacke", "Jeden Tag dieselbe Reihenfolge. Nach einer Weile muss niemand mehr erinnern."],
         ["Handschuhe mit Band an der Jacke", "Das Band läuft durch beide Ärmel. Dann geht keiner verloren und das Suchen entfällt."],
         ["Fünf Minuten mehr einplanen", "Mit etwas Luft darf dein Kind selbst probieren. Das geht am Anfang langsamer, später schneller."],
         ["Den letzten Schritt macht dein Kind", "Du hältst den Reißverschluss unten fest, dein Kind zieht ihn hoch. So hat es das selbst geschafft."]],
  cta="Was ist bei euch das schwierigste Teil?",
  caption=f"""Anziehen im Winter mit Kleinkind: 5 Tipps zum Nachlesen 👇

Matschhose, Stiefel, Jacke, Mütze: Morgens an der Garderobe dauert es oft lange. Eine feste Reihenfolge, ein Band an den Handschuhen und fünf Minuten mehr Zeit helfen vielen Familien. Wer selbst mitmachen darf, zieht sich auch lieber an.

💬 Was ist bei euch das schwierigste Teil? Schreib es in die Kommentare.
📌 Speichern für den nächsten kalten Morgen.
➡️ Schick es an Eltern mit kleinen Kindern.

{KI}

#anziehen #kleinkind #winter #kitaalltag #elternsein""",
  fc="Welche Kleidung zieht dein Kind schon ganz allein an? Schreib uns das passende Emoji: 🧤 🧣 🥾 👇"),
 "2027-01-02-eltern-fragen-einschlafritual-karussell": dict(
  szene="karussell-schlafen", utc="2027-01-02T11:00:00+00:00", acc="#C94B8F", cover="Will dein Kind abends nicht SCHLAFEN?", titel="Einschlafritual: 5 Schritte zum Nachlesen",
  kid=dict(style="pigtails", hair="#5A3A22", skin="#F4C9A8", skinSh="#E3AE8C", mood="happy", teddy=True, pyjama=True, top="#8FB3E8", top2="#7AA0D8"),
  items=[["Jeden Abend dieselbe Reihenfolge", "Zum Beispiel Schlafanzug, Zähne putzen, Buch, Licht aus. Dein Kind weiß dann, was kommt."],
         ["Licht dimmen, Bildschirme aus", "Am besten schon eine halbe Stunde vor dem Schlafen. So wird es langsam ruhiger."],
         ["Ein Lied oder eine Geschichte", "Deine Stimme reicht völlig. Es darf jeden Abend dasselbe Lied sein."],
         ["Durst und Toilette vorher klären", "Dann gibt es später weniger Gründe, noch einmal aufzustehen."],
         ["Ein fester Satz zum Schluss", "Zum Beispiel: „Ich hab dich lieb, bis morgen früh.“ Danach ist wirklich Schlafenszeit."]],
  cta="Was gehört zu eurem Einschlafritual?",
  caption=f"""Einschlafritual für Kleinkinder: 5 Schritte zum Nachlesen 👇

Nach den Feiertagen ist der Abend oft durcheinander. Ein fester Ablauf hilft vielen Kindern, wieder zur Ruhe zu kommen: dieselbe Reihenfolge, wenig Licht, deine Stimme und ein fester Satz zum Schluss. Gib euch ein paar Tage Zeit, bis es wieder klappt.

💬 Was gehört zu eurem Einschlafritual? Schreib es in die Kommentare.
📌 Speichern für den nächsten langen Abend.
➡️ Schick es an müde Eltern.

{KI}

#einschlafritual #einschlafen #kleinkind #elternsein #schlaf""",
  fc="Kleiner Tipp: Lass dein Kind das Licht selbst ausmachen. Das ist ein klares Zeichen, dass der Tag zu Ende ist. 🌙👇"),
}


def node(*a, **e):
    subprocess.run(["node", *map(str, a)], check=True, env={**ENV, **e})


def wischen(bild):
    """„Wischen →“ oben rechts auf Seite 1, neben dem Logo (verdeckt das Kind nicht)."""
    w, h = Image.open(bild).size
    font = (R / "tools/outfit.woff2")
    with tempfile.TemporaryDirectory() as t:
        t = pathlib.Path(t); shutil.copy(font, t); shutil.copy(bild, t / "b.jpg")
        (t / "s.html").write_text(f"""<style>@font-face{{font-family:O;src:url(outfit.woff2)}}*{{margin:0}}body{{width:{w}px;height:{h}px;position:relative;font-family:O}}img{{display:block}}
p{{position:absolute;right:40px;top:{80 if h < 1500 else 290}px;background:#fff;color:#1B2550;font-size:38px;font-weight:700;padding:14px 28px;border-radius:60px}}</style><img src=b.jpg><p>Wischen →</p>""")
        (t / "s.js").write_text(f"const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:{w},height:{h}}}}});await p.goto('file://{t}/s.html');await p.evaluate(()=>document.fonts.ready);await p.screenshot({{path:'{bild}',type:'jpeg',quality:92}});await b.close()}})()")
        node(t / "s.js")


for pid, k in K.items():
    d = R / "posts" / pid; d.mkdir(parents=True, exist_ok=True)
    assert len(k["items"]) + 2 <= 8 and not any(c in json.dumps(k, ensure_ascii=False) for c in "–—")
    spec = {"type": "carousel", "publish_at": k["utc"], "accent": k["acc"], "cover_text": k["cover"], "kid": k["kid"],
            "design": {"series": "Zum Nachlesen", "topic": "", "title": k["cover"], "badge": "", "items": k["items"], "cta": k["cta"], "share": "Und schick es deiner Kollegin."}}
    (d / "spec.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    name = f"{pid[8:10]}-{pid[5:7]}_{pid[11:].replace('alltags-tipp-', '').replace('eltern-fragen-', '')}"
    out = Z / name; (out / "tiktok-bilder").mkdir(parents=True, exist_ok=True)
    # TikTok 9:16
    node(R / "tools/render.js", d, CAR_H="1920"); node(R / "tools/kind_cover/szenen_kw53_teil2.js", R, d, k["szene"])
    q = d / (k["szene"] + ".jpg"); c = Image.open(q).convert("RGB"); q.unlink()
    c.save(d / "slide-01.jpg", quality=92); wischen(d / "slide-01.jpg")
    for s in sorted(d.glob("slide-*.jpg")): shutil.copy(s, out / "tiktok-bilder" / s.name)
    # Instagram/Facebook/LinkedIn 4:5
    node(R / "tools/render.js", d)
    q = c.crop((0, 240, 1080, 1840)); q = q.resize((911, 1350))  # ganze Szene samt Teddy zeigen, nicht abschneiden (Wächter 22.12.)
    b = Image.new("RGB", (1080, 1350), c.getpixel((5, 5))); b.paste(q, (84, 0)); b.save(d / "slide-01.jpg", quality=92); wischen(d / "slide-01.jpg")
    S = sorted(d.glob("slide-*.jpg"))
    ims = [Image.open(s).convert("RGB") for s in S]
    ims[0].save(out / f"{name}_linkedin.pdf", save_all=True, append_images=ims[1:], resolution=150)
    alts = [f"Titelbild mit gezeichneter Szene: {k['cover']}"] + [f"{a}: {b}" for a, b in k["items"]] + [f"Abschluss: {k['cta']} Speichern und teilen."]
    post = {"type": "carousel", "publish_at": k["utc"], "caption": k["caption"], "caption_facebook": k["caption"].replace(f"\n\n{KI}", f"\n👉 Folg der Seite für täglich neues Kita-Wissen\n\n{KI}"),
            "first_comment": k["fc"], "platforms": ["instagram", "facebook"], "images": [{"file": s.name, "alt": a} for s, a in zip(S, alts)], "approved": False}
    (d / "post.json").write_text(json.dumps(post, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(name, len(S), "Seiten")
