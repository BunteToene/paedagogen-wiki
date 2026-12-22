#!/usr/bin/env python3
"""Abend-Story (Person 18.12.2026): Story-Bild 1080x1920 zum Reel des Tages.

Varianten im Wechsel (Auswertung nach 3-4 Wochen im Zahlen-Board):
  A  Reel-Vorschau + Frage, Antwort per Nachricht mit einem Wort
  B  Punkt 1 und 2 sichtbar, Punkt 3 "steht im Reel", Antwort 1, 2 oder 3
  C  Ja/Nein-Frage, Antwort per Emoji-Reaktion unten in der Story
Sticker und Links kann die Schnittstelle nicht, darum steht die Aufforderung im Bild.

Aufruf: python3 tools/abend_story/story.py posts/<reel-id> A|B|C ausgabe.jpg
Optional in spec.json des Reels: "story": {"frage": "...", "ja": "...", "nein": "..."}
"""
import html, json, pathlib, re, subprocess, sys, tempfile, shutil

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent
NAVY, CREAM, ACC = "#1B264F", "#FBF6EC", "#E8890C"


def clean(t: str) -> str:
    return html.escape(re.sub(r"<[^>]+>", " ", t or "").replace("  ", " ").strip())


def page(body: str, extra_css: str = "") -> str:
    return f"""<html><head><style>
@font-face{{font-family:O;src:url(outfit.woff2)}}
*{{margin:0;box-sizing:border-box}}
body{{width:1080px;height:1920px;background:{CREAM};font-family:O,sans-serif;color:{NAVY};
 display:flex;flex-direction:column;align-items:center;padding:200px 80px 250px;gap:44px;overflow:hidden}}
.brand{{font-size:40px;font-weight:600;letter-spacing:2px;opacity:.75}}
.q{{text-align:center;font-weight:800;line-height:1.12}}
.acc{{color:{ACC}}}
.reel{{border-radius:36px;overflow:hidden;box-shadow:0 18px 50px rgba(27,38,79,.25);border:8px solid #fff;flex:none}}
.reel img{{display:block;width:100%}}
.tag{{background:{NAVY};color:#fff;font-size:40px;font-weight:600;padding:18px 38px;border-radius:60px;white-space:nowrap}}
.arrow{{font-size:100px;color:{ACC};font-weight:800;line-height:1}}
.fill{{flex:1}}
{extra_css}</style></head><body>{body}</body></html>"""


def build(reel_dir: pathlib.Path, variant: str) -> str:
    spec = json.loads((reel_dir / "spec.json").read_text(encoding="utf-8"))
    v = spec.get("v2", spec)
    st = spec.get("story") or v.get("story") or {}
    hook = [clean(h) for h in v.get("hook", [])]
    end_q = clean((v.get("end") or [""])[0])
    tag = '<div class=tag>▶ Ganzes Video: Profil antippen</div>'
    brand = '<div class=brand>PÄDAGOGIK-WIKI</div>'
    if variant == "A":
        frage = clean(st.get("frage_a")) or end_q or hook[0]
        return page(f"""{brand}<div class=q style="font-size:80px">{frage}</div>
<div class=reel style="width:440px"><img src=cover.jpg></div>{tag}
<div class=q style="font-size:68px">Antworte mit<br><span class=acc>einem Wort</span>.</div>
<div class=fill></div><div class=arrow>↓</div>""")
    if variant == "B":
        items = [clean(i[0] if isinstance(i, list) else i) for i in v.get("items", [])][:3]
        if len(items) < 3:
            raise SystemExit("Variante B braucht 3 Punkte im Reel")
        css = f""".card{{width:100%;background:#fff;border-radius:34px;padding:38px 44px;font-size:56px;font-weight:700;
 box-shadow:0 10px 30px rgba(27,38,79,.12);display:flex;gap:30px;align-items:center;line-height:1.15}}
.n{{flex:none;width:96px;height:96px;border-radius:50%;background:{ACC};color:#fff;display:flex;align-items:center;justify-content:center;font-size:56px;font-weight:800}}
.lock{{background:{NAVY};color:#fff}} .lock .n{{background:#fff;color:{NAVY}}}"""
        titel = " ".join(hook) if hook else clean(st.get("titel"))
        return page(f"""{brand}<div class=q style="font-size:76px">{titel}</div>
<div class=card><div class=n>1</div>{items[0]}</div>
<div class=card><div class=n>2</div>{items[1]}</div>
<div class="card lock"><div class=n>3</div>Nummer 3 steht im Reel von heute.</div>{tag}
<div class=q style="font-size:60px">Was kennst du?<br>Schreib uns <span class=acc>1, 2 oder 3</span>.</div>
<div class=fill></div><div class=arrow>↓</div>""", css)
    if variant == "C":
        frage = clean(st.get("frage")) or hook[0]
        ja, nein = clean(st.get("ja")) or "Ja, kenn ich", clean(st.get("nein")) or "Nein, gerade nicht"
        css = f""".opt{{width:100%;height:160px;border-radius:80px;display:flex;align-items:center;justify-content:center;font-size:62px;font-weight:800;gap:26px;flex:none}}
.o1{{background:{ACC};color:#fff}} .o2{{background:{NAVY};color:#fff}} .e{{font-family:'Noto Color Emoji';font-size:76px}}"""
        return page(f"""{brand}<div class=q style="font-size:78px">{frage}</div>
<div class=reel style="width:320px"><img src=cover.jpg></div>
<div class="opt o1"><span class=e>😮</span>{ja}</div><div class="opt o2"><span class=e>👏</span>{nein}</div>
<div class=q style="font-size:48px">Tipp unten auf das passende Emoji.<br>Ganzes Video im Profil.</div>""", css)
    raise SystemExit("Variante muss A, B oder C sein")


def main() -> None:
    reel_dir, variant, out = pathlib.Path(sys.argv[1]), sys.argv[2].upper(), pathlib.Path(sys.argv[3])
    with tempfile.TemporaryDirectory() as tmp:
        t = pathlib.Path(tmp)
        shutil.copy(ROOT / "tools" / "outfit.woff2", t)
        shutil.copy(reel_dir / "cover.jpg", t)
        (t / "s.html").write_text(build(reel_dir, variant), encoding="utf-8")
        js = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();"
              "const p=await b.newPage({viewport:{width:1080,height:1920}});"
              f"await p.goto('file://{t}/s.html');await p.waitForTimeout(400);"
              # Bau bricht ab, wenn Inhalt über den Rand läuft (Kästen dürfen sich nie überlappen)
              "const h=await p.evaluate(()=>document.body.scrollHeight);if(h>1920){console.error('Text zu lang: '+h);process.exit(2)}"
              f"await p.screenshot({{path:'{t}/s.png'}});await b.close();}})();")
        (t / "s.js").write_text(js)
        subprocess.run(["node", str(t / "s.js")], check=True)
        from PIL import Image
        Image.open(t / "s.png").convert("RGB").save(out, quality=90)
    print(out)


if __name__ == "__main__":
    main()
