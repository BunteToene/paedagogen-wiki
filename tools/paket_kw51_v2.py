#!/usr/bin/env python3
"""Paket 14.-20.12. verbessern (Person 14.12., Montags-Analyse): Serien-Etikett, stärkere Hooks
(Eltern-Sorge/Frage statt 'X für Kleinkinder'), 'Und das Wichtigste:' vor Tipp 3, mehr Folgen-Aufrufe,
YouTube-Titel = Suchwort + Neugier. Mo 12:00 (erstarren) wurde danach auf Wunsch der Person von Hand ebenso umgestellt (Serien-Etikett, Suchwort im 1. Satz, Und das Wichtigste)."""
import json, pathlib, re
R = pathlib.Path(__file__).resolve().parent.parent / "posts"
FOLG = "Folg uns für mehr Kita-Wissen!"
SER = [("wiki-wort", "Wiki-Wort"), ("eltern-fragen", "Eltern fragen"), ("5-minuten-idee", "5-Minuten-Idee"),
       ("alltags-tipp", "Alltags-Tipp"), ("musik-idee", "Musik-Idee"), ("freitagsfrage", "Freitagsfrage"), ("mythos", "Mythos oder Fakt")]

def serie(pid):
    slug = pid[11:]
    for pre, name in SER:
        if slug.startswith(pre):
            topics = sorted({d.name[11:].removesuffix("-karussell").removesuffix("-reel") for d in R.iterdir()
                             if d.name[11:].startswith(pre) and d.name[:10] < pid[:10]})
            same_day = sorted((json.loads((d / "post.json").read_text())["publish_at"], d.name) for d in R.iterdir() if d.name[:10] == pid[:10] and d.name[11:].startswith(pre)
                              and not d.name.endswith(("-karussell", "-reel")))
            n = len(topics) + [x[1] for x in same_day].index(pid) + 1
            return f"{name} · Folge {n}" if name in ("Mythos oder Fakt", "Eltern fragen") else f"{name} Nr. {n}"

C = {  # pid: changes
 "2026-12-14-wiki-wort-resilienz": dict(hook=["Was macht Kinder wirklich stark?", "Resilienz bei Kindern."],
   say0="Resilienz: Was macht Kinder wirklich stark?", wichtig=True,
   yt="Resilienz bei Kindern: Das macht sie wirklich stark #shorts"),
 "2026-12-15-eltern-fragen-geschenkeflut": dict(wichtig=True,
   yt="Zu viele Weihnachtsgeschenke? Das hilft Kleinkindern wirklich #shorts"),
 "2026-12-15-eltern-fragen-einschlafritual": dict(wichtig=True, folg=["Mehr Tipps für Eltern?", FOLG],
   yt="Kind will nicht schlafen? Dieses Einschlafritual hilft #shorts"),
 "2026-12-16-5-minuten-idee-fingerspiele": dict(hook=["Fingerspiele: Kennst du die noch?", "3 Klassiker für kalte Tage."],
   say0="Fingerspiele: Kennst du die noch?",
   yt="Fingerspiele für Kleinkinder: Kennst du diese 3 noch? #shorts"),
 "2026-12-16-5-minuten-idee-morgenkreis-advent": dict(hook=["Morgenkreis im Advent zu wuselig?", "3 Ideen für mehr Ruhe."],
   say0="Morgenkreis im Advent zu wuselig? Drei Ideen!",
   yt="Morgenkreis im Advent zu wuselig? 3 Ideen für mehr Ruhe #shorts"),
 "2026-12-17-wiki-wort-positiv-formulieren": dict(hook=["Verbote helfen wenig? Was dann?", "Positiv formulieren."],
   say0="Verbote helfen Kindern oft wenig. Was dann?",
   yt="Positiv formulieren: Warum \"Nicht rennen!\" oft nicht hilft #shorts"),
 "2026-12-17-wiki-wort-vielfalt-kinderbuecher": dict(
   yt="Kinderbücher und Vielfalt: Findet sich dein Kind darin wieder? #shorts"),
 "2026-12-18-alltags-tipp-anziehen-winter": dict(hook=["Anziehen dauert ewig? Muss nicht!", "3 Tricks für die Garderobe."],
   say0="Anziehen im Winter dauert ewig? Muss nicht!", wichtig=True,
   yt="Anziehen im Winter dauert ewig? 3 Tricks für Kleinkinder #shorts"),
 "2026-12-18-freitagsfrage-weihnachtsfeier": dict(
   yt="Weihnachtsfeier in der Kita: Mit Eltern oder ohne? Stimm ab #shorts"),
 "2026-12-19-musik-idee-musik-nur-extra": dict(
   yt="Musik in der Kita nur ein Extra? Darum ist das falsch #shorts"),
 "2026-12-19-musik-idee-kuechen-orchester": dict(hook=["Teure Instrumente nötig? Nein!", "Das Küchen-Orchester."],
   say0="Braucht ihr teure Instrumente? Nein!",
   yt="Instrumente selber machen: Braucht ihr gar nicht zu kaufen #shorts"),
 "2026-12-20-mythos-langeweile": dict(
   yt="Langeweile schadet Kindern? Der Mythos-Check #shorts"),
 "2026-12-20-mythos-teilen": dict(
   yt="Müssen Kinder sofort teilen? Der Mythos-Check #shorts"),
}

for pid, c in C.items():
    sf, pf = R / pid / "spec.json", R / pid / "post.json"
    s, p = json.loads(sf.read_text()), json.loads(pf.read_text())
    v = s["v2"]
    v["bar"][1] = serie(pid)
    if "hook" in c: v["hook"] = c["hook"]
    if "say0" in c: v["say"][0] = c["say0"]
    if c.get("wichtig"):
        assert v["say"][5].startswith("Drei. "), pid
        v["say"][5] = "Und das Wichtigste: " + v["say"][5][6:]
    if "folg" in c:
        v["end"] = c["folg"]; v["say"][7] = FOLG; v["keys"][7] = None
        for k in ("caption", "caption_facebook"):
            if k in p and "Folg uns" not in p[k]:
                p[k] = p[k].replace("\n\nℹ️", "\n👉 Folg uns für mehr Kita-Wissen\n\nℹ️", 1)
    for i, k in enumerate(v["keys"]):
        assert k is None or k in v["say"][i], (pid, i, k)
    p["youtube"]["title"] = c["yt"]; s["youtube"]["title"] = c["yt"]
    p["approved"] = False
    sf.write_text(json.dumps(s, ensure_ascii=False, indent=2)); pf.write_text(json.dumps(p, ensure_ascii=False, indent=2) + "\n")
    print(pid, "|", v["bar"][1], "|", v["say"][0], "|", v["say"][5])
