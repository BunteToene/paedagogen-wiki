#!/usr/bin/env python3
"""YouTube-Vorschaubild mit sehr großer Überschrift (erfolgsregeln Teil 2, aus Beispielvideo 5).
thumb(cover.jpg, text, akzentfarbe, ziel.jpg): Wörter in GROSSBUCHSTABEN im Text werden in der Akzentfarbe gesetzt."""
from PIL import Image, ImageDraw, ImageFilter, ImageFont
F = "/mnt/skills/examples/canvas-design/canvas-fonts/Outfit-Bold.ttf"
NAVY = (27, 38, 79)

def thumb(cover, text, acc, out):
    im = Image.new("RGB", (1080, 1920), NAVY)  # sauberer Hintergrund (Person 14.12.: kein durchscheinendes Bild)
    d = ImageDraw.Draw(im)
    acc = tuple(int(acc.lstrip("#")[i:i+2], 16) for i in (0, 2, 4))
    if sum(acc) < 250: acc = (245, 166, 35)  # Navy-Akzent auf Navy unsichtbar -> Orange (wie Untertitel)
    words = text.split()
    for size in range(200, 90, -6):
        f = ImageFont.truetype(F, size); lines, cur = [], []
        for w in words:
            t = " ".join(cur + [w])
            if d.textlength(t.replace("|", ""), font=f) <= 940 or not cur: cur.append(w)
            else: lines.append(cur); cur = [w]
        lines.append(cur)
        if len(lines) <= 4 and all(d.textlength(" ".join(l), font=f) <= 960 for l in lines): break
    lh = int(size * 1.12); y = 960 - lh * len(lines) // 2
    for l in lines:
        x = (1080 - d.textlength(" ".join(l), font=f)) / 2
        for w in l:
            col = acc if w.isupper() and len(w) > 1 else (255, 255, 255)
            d.text((x, y), w, font=f, fill=col); x += d.textlength(w + " ", font=f)
        y += lh
    fs = ImageFont.truetype(F, 46); t = "Pädagogik-Wiki"
    d.text(((1080 - d.textlength(t, font=fs)) / 2, 300), t, font=fs, fill=(255, 255, 255))
    im.save(out, quality=92)


def kid_thumb(text, acc, kid, out, brand="Pädagogik-Wiki"):
    """Ersetzt ab Post 23.12.2026 durch tools/kind_cover/szene.js (Cover mit Szene), nur noch für ältere Posts.
    Vorschaubild mit gezeichnetem Kind (Person 16.12.: Kinderbuch-Stil mit Teddy, ab Paket 21.12.).
    kid = dict für tools/kind_cover/book.js: style (pigtails/curly/short), hair, skin, skinSh, mood (happy/shy/worried), teddy, pyjama, top, top2."""
    import json, subprocess, tempfile, pathlib
    spec = [{"out": str(out), "text": text, "acc": acc, "kid": kid, "brand": brand}]
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f:
        json.dump(spec, f, ensure_ascii=False)
    subprocess.run(["node", str(pathlib.Path(__file__).parent / "kind_cover" / "cover.js"), f.name], check=True)
