#!/usr/bin/env python3
"""8 Abend-Storys 28.12.2026 bis 04.01.2027, 19:30 (Test A/B/C, Entscheidung Person 18.12.). Braucht fertige cover.jpg der Reels.
Aufruf (im Repo-Ordner): python3 tools/story_kw53.py"""
import json, pathlib, subprocess, sys
R = pathlib.Path(__file__).resolve().parent.parent
# Immer ein Reel, das um 19:30 schon online ist; Varianten fest im Wechsel
S = [("2026-12-28-wiki-wort-regression", "C"), ("2026-12-29-eltern-fragen-einschlafritual-teil-2", "A"),
     ("2026-12-30-5-minuten-idee-silvester-countdown", "B"), ("2026-12-31-wiki-wort-zeitgefuehl", "C"),
     ("2027-01-01-alltags-tipp-gute-vorsaetze", "A"), ("2027-01-02-musik-idee-alle-meine-entchen", "B"),
     ("2027-01-03-mythos-weinen-nach-ferien", "C"), ("2027-01-04-wiki-wort-flow", "A")]
for reel, v in S:
    utc = f"{reel[:10]}T18:30:00+00:00"
    assert json.loads((R / "posts" / reel / "post.json").read_text())["publish_at"] < utc, reel
    thema = reel[11:]
    for p in ("wiki-wort-", "eltern-fragen-", "alltags-tipp-", "musik-idee-", "5-minuten-idee-", "mythos-"): thema = thema.removeprefix(p)
    d = R / "posts" / f"{reel[:10]}-story-{thema}"; d.mkdir(exist_ok=True)
    subprocess.run([sys.executable, str(R / "tools/abend_story/story.py"), str(R / "posts" / reel), v, str(d / "story.jpg")], check=True)
    (d / "post.json").write_text(json.dumps({"type": "story", "publish_at": utc, "platforms": ["instagram", "facebook"], "images": [{"file": "story.jpg"}],
        "story_variante": v, "reel": reel, "approved": False}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
