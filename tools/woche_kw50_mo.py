#!/usr/bin/env python3
"""Montag 07.12.2026 (vorgezogen auf Wunsch der Person): Wiki-Wort Selbstwirksamkeit, 12:00 Karussell + 19:30 Reel."""
import json, pathlib
KI = "ℹ️ Mit KI-Unterstützung erstellt."
HIN = "Hinweis: Allgemeine Infos, ersetzt keine individuelle Beratung.\nMit KI-Unterstützung erstellt."
def cap(z1, nutzen, frage, speichern, schick, tags):
    return f"{z1} 👇\n\n{nutzen}\n\n💬 {frage}\n📌 {speichern}\n➡️ {schick}\n\n{KI}\n\n{tags}"
def yt(title, text, frage, tags, extra):
    return {"title": title, "description": f"{text}\n\n{frage}\n\n{HIN}\n\n{tags} #pädagogik #erzieher #shorts", "tags": extra}
P = {}
t = "#selbstständigkeit #kita #kleinkind #elternsein #kitaalltag"
ACC = "#72B52B"
P["2026-12-07-wiki-wort-selbstwirksamkeit-karussell"] = dict(type="carousel", publish_at="2026-12-07T11:00:00+00:00", uhrzeit="12:00", accent=ACC,
 design={"series": "Wiki-Wort", "topic": "Selbstständigkeit", "title": "„Ich kann das allein!“", "badge": "5 Aufgaben für kleine Hände", "sub": "Selbst machen stärkt Kinder. Gerade im Advent gibt es viele Gelegenheiten.",
  "items": [["Jacke anziehen", "Der Jackentrick: Jacke auf den Boden, Kapuze zu den Füßen, Arme rein, über den Kopf schwingen."], ["Tisch decken", "Teller und Becher für alle verteilen. Nebenbei wird gezählt."], ["Wasser einschenken", "Kleine Kanne, nur halb voll. Verschütten gehört dazu."], ["Plätzchen verzieren", "Zuckerguss und Streusel selbst verteilen. Jedes Plätzchen ist ein Unikat."], ["Geschenk einpacken", "Zeitungspapier und Klebeband reichen. Schief ist erlaubt."]],
  "cta": "Was macht dein Kind schon allein?", "share": "Schick das an Eltern oder dein Team."},
 alts=["Titelbild: Wiki-Wort. Ich kann das allein! 5 Aufgaben für kleine Hände. Selbst machen stärkt Kinder, gerade im Advent.", "Jacke anziehen mit dem Jackentrick: Jacke auf den Boden, Kapuze zu den Füßen, Arme rein, über den Kopf schwingen.", "Tisch decken: Teller und Becher für alle verteilen, nebenbei wird gezählt.", "Wasser einschenken: kleine Kanne, nur halb voll, Verschütten gehört dazu.", "Plätzchen verzieren: Zuckerguss und Streusel selbst verteilen.", "Geschenk einpacken: Zeitungspapier und Klebeband reichen, schief ist erlaubt.", "Abschluss: Was macht dein Kind schon allein? Speichern und teilen. Folge dem Pädagogen-Wiki."],
 caption=cap("Selbstständigkeit bei Kleinkindern: 5 Aufgaben für kleine Hände", "„Ich kann das allein!“ Wenn Kinder etwas selbst schaffen, erleben sie: Ich kann etwas bewirken. Fachleute nennen das Selbstwirksamkeit. Diese 5 Aufgaben klappen schon mit Kleinen.", "Was macht dein Kind schon allein? Schreib es in die Kommentare!", "Speichern als Ideen-Liste für die Adventszeit.", "Schick es an Eltern oder dein Team.", t),
 first_comment="Unser Liebling ist der Jackentrick. Kennt ihr ihn schon? Antwortet mit 🧥 für Ja oder 🤔 für Nein! 👇",
 youtube=yt("Ich kann das allein! 3 Aufgaben für Kleinkinder im Advent #shorts", "Ich kann das allein! 3 Aufgaben für kleine Hände im Advent.\n\nJacke mit dem Jackentrick anziehen, den Tisch für alle decken und ein Geschenk selbst einpacken. Schief oder langsam ist okay: Der Stolz zählt.", "Was macht dein Kind schon allein? Schreib es in die Kommentare!", "#selbstständigkeit #kleinkind #kita", ["Selbstständigkeit Kleinkind", "Kinder selbstständig machen", "Jackentrick", "Advent mit Kindern", "Wiki-Wort", "Elternsein"]),
 tiktok="Ich kann das allein! 🧥 3 Aufgaben für kleine Hände im Advent. Was macht dein Kind schon allein? #selbstständigkeit #kleinkind #kita #elternsein",
 v2=dict(hook=["„Ich kann das allein!“", "3 Aufgaben für kleine Hände im Advent."], bar=["Selbst machen im Advent", "3 Aufgaben, die klappen:"],
  promise=["Selbst machen<br>macht stark.", "So geht's:"],
  items=[["Jacke mit dem Jackentrick anziehen.", "Jackentrick"], ["Den Tisch für alle decken.", "Tisch decken"], ["Ein Geschenk selbst einpacken.", "Einpacken"]],
  why="Schief oder langsam ist okay. Der Stolz zählt.", end=["Was macht dein Kind schon allein?", "Schreib's in die Kommentare!"],
  say=["Ich kann das allein!", "Drei Aufgaben für kleine Hände im Advent.", "Selbst machen macht stark. So geht's:", "Eins. Die Jacke mit dem Jackentrick anziehen.", "Zwei. Den Tisch für alle decken.", "Drei. Ein Geschenk selbst einpacken.", "Schief oder langsam ist okay. Der Stolz zählt.", "Was macht dein Kind schon allein? Schreib es in die Kommentare!"],
  keys=[None, "Hände", "stark", "Jackentrick", "Tisch", "Geschenk", "Stolz", None]))
P["2026-12-07-wiki-wort-selbstwirksamkeit"] = dict(type="reel", publish_at="2026-12-07T18:30:00+00:00", uhrzeit="19:30", accent=ACC,
 hook_varianten=["„Ich mach das!“ Das nennt man Selbstwirksamkeit.", "Warum du nicht helfen solltest", "3 Wege, wie Kinder sich mehr zutrauen", "Nicht abnehmen, sondern zutrauen", "Dieser Satz macht Kinder stark"],
 design={"series": "Wiki-Wort", "scenes": [["„Ich mach das!“", "Das nennt man Selbstwirksamkeit."], ["Zeit geben", "Zeit lassen, auch wenn es länger dauert."], ["Passende Aufgaben", "Kleine Aufgaben, die wirklich klappen."], ["Mühe sehen", "Die Mühe loben, nicht nur das Ergebnis."], ["Kanntest du das Wort?", "Antworte mit Ja oder Nein!"]]},
 caption=cap("Selbstwirksamkeit: Warum „Ich mach das!“ so wichtig ist", "Selbstwirksamkeit heißt: Ich kann etwas bewirken. Kinder, die das oft erleben, trauen sich mehr zu und geben nicht so schnell auf. Wir Erwachsenen können das jeden Tag stärken.", "Kanntest du das Wort schon? Antworte mit Ja oder Nein!", "Speichern als Erinnerung für hektische Morgen.", "Schick es an Eltern oder dein Team.", t),
 first_comment="Ehrlich gesagt: Wem fällt es auch schwer, nicht schnell selbst die Jacke zuzumachen? 🙋 👇",
 youtube=yt("Selbstwirksamkeit einfach erklärt: So trauen sich Kinder mehr zu #shorts", "Selbstwirksamkeit: Warum „Ich mach das!“ so wichtig ist.\n\nKinder, die oft erleben, dass sie etwas schaffen, trauen sich mehr zu. So stärkst du das: Zeit lassen, kleine Aufgaben geben, die wirklich klappen, und die Mühe loben, nicht nur das Ergebnis.", "Kanntest du das Wort schon? Schreib Ja oder Nein in die Kommentare!", "#selbstwirksamkeit #kleinkind #kita", ["Selbstwirksamkeit", "Selbstvertrauen Kinder", "Kinder stärken", "Selbstständigkeit Kleinkind", "Wiki-Wort", "Elternsein"]),
 tiktok="„Ich mach das!“ 💪 Das nennt man Selbstwirksamkeit. Kanntest du das Wort? #selbstwirksamkeit #kleinkind #kita #elternsein",
 v2=dict(hook=["„Ich mach das!“", "Das nennt man Selbstwirksamkeit."], bar=["Wiki-Wort: Selbstwirksamkeit", "Was steckt dahinter?"],
  promise=["Kinder merken:<br>Ich kann etwas bewirken.", "So stärkst du das:"],
  items=[["Zeit lassen, auch wenn es länger dauert.", "Zeit geben"], ["Kleine Aufgaben, die wirklich klappen.", "Passende Aufgaben"], ["Die Mühe loben, nicht nur das Ergebnis.", "Mühe sehen"]],
  why="Wer oft erlebt: „Ich schaff das“, traut sich mehr zu.", end=["Kanntest du das Wort?", "Antworte mit Ja oder Nein!"],
  say=["Ich mach das!", "Das nennt man Selbstwirksamkeit.", "Kinder merken: Ich kann etwas bewirken. So stärkst du das:", "Eins. Zeit lassen, auch wenn es länger dauert.", "Zwei. Kleine Aufgaben geben, die wirklich klappen.", "Drei. Die Mühe loben, nicht nur das Ergebnis.", "Wer oft erlebt, dass er etwas schafft, traut sich mehr zu.", "Kanntest du das Wort? Antworte mit Ja oder Nein!"],
  keys=[None, "Selbstwirksamkeit", "bewirken", "Zeit", "klappen", "Mühe", "mehr", None]))
for k, v in P.items():
    d = pathlib.Path("posts") / k; d.mkdir(parents=True, exist_ok=True)
    v["platforms"] = ["instagram", "facebook"]
    (d / "spec.json").write_text(json.dumps(v, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("spec", d)
