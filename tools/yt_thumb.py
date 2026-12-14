#!/usr/bin/env python3
"""YouTube-Vorschaubild mit sehr großer Überschrift (erfolgsregeln Teil 2, aus Beispielvideo 5).
thumb(cover.jpg, text, akzentfarbe, ziel.jpg): Wörter in GROSSBUCHSTABEN im Text werden in der Akzentfarbe gesetzt."""
from PIL import Image, ImageDraw, ImageFilter, ImageFont
F = "/mnt/skills/examples/canvas-design/canvas-fonts/Outfit-Bold.ttf"
NAVY = (27, 38, 79)

def thumb(cover, text, acc, out):
    im = Image.open(cover).convert("RGB").resize((1080, 1920)).filter(ImageFilter.GaussianBlur(18))
    im = Image.blend(im, Image.new("RGB", im.size, NAVY), 0.82)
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
    fs = ImageFont.truetype(F, 46); t = "Pädagogen-Wiki"
    d.text(((1080 - d.textlength(t, font=fs)) / 2, 300), t, font=fs, fill=(255, 255, 255))
    im.save(out, quality=92)
