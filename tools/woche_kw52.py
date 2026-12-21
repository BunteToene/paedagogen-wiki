#!/usr/bin/env python3
"""Wochenpaket Mo 21.12. bis So 27.12.2026 (14 Reels, geklonte Stimme, Kinder-Cover).
Regeln (erfolgsregeln.md, Stand 16.12.): Länge 22–25 s (nie über 26), Sprechtext nach sprechregie-stimme.md
(ruhiger Einstieg, kein „!“, „Kitawissen“ ohne Bindestrich, je Zeile vermerkt: einzeln/verbunden),
Frage auf Cover und Hook nennt, wer gemeint ist, Cover = gezeichnetes Kind mit Teddy (tools/kind_cover),
Folgen-Aufruf etwa jeder 3. Post, ein Suchwort pro Post, LinkedIn-Titel/-Text/-Erstkommentar für JEDES Video,
Uhrzeiten und Wochenplan: siehe Regeldatei im Projektordner.
Aufruf (im Repo-Ordner): python3 tools/woche_kw52.py   -> posts/<id>/spec.json + post.json (approved: false)"""
import json, pathlib
KI = "ℹ️ Mit KI-Unterstützung erstellt."
# YouTube-Hinweis: Fassung der Person vom 18.12.2026
HIN = "Hinweis: Allgemeine Infos, ersetzt keine individuelle Beratung.\nDie Stimme in den Videos basiert auf der echten Stimme unserer Kita-Leitung und wird mit KI erzeugt. Die Texte entstehen mit KI-Unterstützung, unser pädagogisches Team prüft und gibt sie frei."
FOLG_FB = "👉 Folg der Seite für täglich neues Kita-Wissen"
FOLG = "Folg uns für mehr Kita-Wissen!"
FOLG_SAY = "Folg uns für mehr Kitawissen."
LI_ZEIT = {1: "08:30", 2: "16:30"}  # LinkedIn fest (Person 16.12.)
WOCHE = "2026-12-21"  # erster Tag dieses Pakets
R = pathlib.Path(__file__).resolve().parent.parent / "posts"
SER = [("wiki-wort", "Wiki-Wort"), ("eltern-fragen", "Eltern fragen"), ("5-minuten-idee", "5-Minuten-Idee"),
       ("alltags-tipp", "Alltags-Tipp"), ("musik-idee", "Musik-Idee"), ("freitagsfrage", "Freitagsfrage"), ("mythos", "Mythos oder Fakt")]


def cap(z1, nutzen, frage, speichern, schick, tags, folg=False):
    f = "\n👉 Folg uns für mehr Kita-Wissen" if folg else ""
    return f"{z1} 👇\n\n{nutzen}\n\n💬 {frage}\n📌 {speichern}\n➡️ {schick}{f}\n\n{KI}\n\n{tags}"


def yt(title, text, frage, tags, extra):
    return {"title": title, "description": f"{text}\n\n{frage}\n\n{HIN}\n\n{tags} #pädagogik #erzieher #shorts", "tags": extra}


def utc(datum, zeit):
    h, m = map(int, zeit.split(":")); return f"{datum}T{h-1:02d}:{m:02d}:00+00:00"  # Winter: Berlin minus 1 h


def li(titel, z1, absaetze, frage, tags, kommentar):
    text = z1 + "\n\n" + "\n\n".join(absaetze) + f"\n\n{frage}\n\nMit KI-Unterstützung erstellt.\n\n{tags}"
    return {"titel": titel, "text": text, "kommentar": kommentar}


def mel(say):  # Satzmelodie je Zeile (Person 16.12.): mehrere Sätze einer Zeile gehören zusammen und werden verbunden gesprochen
    return ["verbunden" if sum(s.count(c) for c in ".:?") > 1 else "einzeln" for s in say]


def serie(pid, earlier):
    slug = pid[11:]
    for pre, name in SER:
        if slug.startswith(pre):
            topics = {d.name[11:].removesuffix("-karussell").removesuffix("-reel") for d in R.iterdir()
                      if d.is_dir() and d.name[11:].startswith(pre) and d.name[:10] < WOCHE}
            n = len(topics) + sum(1 for e in earlier if e[11:].startswith(pre)) + 1
            return f"{name} · Folge {n}" if name in ("Mythos oder Fakt", "Eltern fragen") else f"{name} Nr. {n}"


P = {}
SKIN = {"hell": ("#F4C9A8", "#E3AE8C"), "mittel": ("#D9A274", "#BF8659"), "braun": ("#B57A50", "#9A623C"), "dunkel": ("#8D5A3B", "#744629")}


def kid(style, hair, haut, mood, pyjama=False, top="#F2B84B", top2="#E39E2E"):
    s, sh = SKIN[haut]
    return {"style": style, "hair": hair, "skin": s, "skinSh": sh, "mood": mood, "teddy": True, "pyjama": pyjama, "top": top, "top2": top2}


def reel(pid, datum, zeit, slot, acc, v2, cover, kd, caption, fc, ytd, tt, hv, linkedin, suchwort, teil2=False):
    v2 = {"hookstyle": "punch", **v2}
    v2["bar"][1] = serie(pid, list(P))
    v2["melodie"] = mel(v2["say"])
    scenes = [v2["hook"]] + [[it[1], it[0]] for it in v2["items"]] + [v2["end"]]
    P[pid] = dict(type="reel", publish_at=utc(datum, zeit), uhrzeit=zeit, slot=slot, linkedin_zeit=LI_ZEIT[slot], accent=acc,
                  suchwort=suchwort, teil2=teil2, hook_varianten=hv, cover_text=cover, kid=kd,
                  design={"series": v2["bar"][1].split(" ·")[0].split(" Nr.")[0], "scenes": scenes}, caption=caption,
                  first_comment=fc, youtube=ytd, tiktok=tt, v2=v2, linkedin=linkedin)


LT = "#Kita #FrühkindlicheBildung #Erzieherin #Kitaalltag"

# ================= Mo 21.12. Wiki-Wort (12:00 = Teil 2 zum besten Video der Vorwoche)
t = "#stressbeikindern #kleinkind #kita #elternsein #erzieherin"
reel("2026-12-21-wiki-wort-stress-anzeichen", "2026-12-21", "12:00", 1, "#00A3C4", dict(
 hook=["Hat dein Kind Stress?", "Drei leise Zeichen."], bar=["Stress bei Kindern · Teil 2", ""],
 promise=["Kinder sagen selten:<br>Ich habe Stress.", "Darauf achten:"],
 items=[["Es klammert mehr als sonst.", "Klammern"], ["Es schläft schlechter ein.", "Schlaf"], ["Kleinigkeiten bringen es zum Weinen.", "Tränen"]],
 why="Dann helfen Nähe und feste Abläufe.", end=["Was hilft deinem Kind bei Stress?", "Schreib es in die Kommentare."],
 say=["Stress bei Kindern zeigt sich oft leise.", "Hier kommt Teil zwei.", "Darauf kannst du achten:", "Eins. Es klammert mehr.",
      "Zwei. Es schläft schlechter ein.", "Drei. Kleinigkeiten bringen es zum Weinen.", "Dann helfen Nähe und feste Abläufe.",
      "Was hilft deinem Kind bei Stress?"],
 keys=[None, "Teil", None, "klammert", "schlechter", "Weinen", "Nähe", None]),
 "Hat dein Kind STRESS?", kid("short", "#3B2A20", "hell", "worried"),
 cap("Stress bei Kindern (Teil 2): Drei leise Zeichen", "Kinder sagen selten „Ich habe Stress“. Häufiger zeigt es sich leise: Sie klammern mehr, schlafen schlechter ein oder weinen schon bei Kleinigkeiten. Dann helfen Nähe und feste Abläufe mehr als viele Fragen.", "Was hilft deinem Kind bei Stress? Schreib es in die Kommentare.", "Speichern für stressige Tage.", "Schick es an Eltern oder dein Team.", t),
 "Gut zu wissen: Solche Zeichen kommen bei Veränderungen oft für ein paar Tage vor. Halten sie lange an oder machst du dir Sorgen, sprich mit der Kinderarztpraxis oder einer Beratungsstelle. 🤍👇",
 yt("Stress bei Kindern Teil 2: Diese 3 leisen Zeichen übersehen viele #shorts", "Stress bei Kindern, Teil 2: Kinder sagen selten, dass sie Stress haben.\n\nAchte auf drei leise Zeichen: Es klammert mehr als sonst, es schläft schlechter ein und Kleinigkeiten bringen es zum Weinen. Dann helfen Nähe und feste Abläufe.", "Was hilft deinem Kind bei Stress? Schreib es in die Kommentare.", "#stressbeikindern #kleinkind #kita", ["Stress bei Kindern", "Stress Kleinkind Anzeichen", "Kind klammert", "Kind schläft schlecht", "Wiki-Wort", "Elternsein"]),
 "Stress bei Kindern, Teil 2 🤍 Drei leise Zeichen, die viele übersehen. Was hilft deinem Kind? #stressbeikindern #kleinkind #kita #elternsein #erzieherin",
 ["Hat dein Kind Stress? Drei leise Zeichen", "Stress bei Kindern zeigt sich leise", "Teil 2: Woran du Stress erkennst", "Nicht laut, sondern leise: Stress bei Kindern", "3 Zeichen, die viele übersehen"],
 li("Stress bei Kindern (Teil 2): Drei leise Zeichen", "Stress bei Kindern zeigt sich oft leise, nicht laut.",
  ["Kinder sagen selten „Ich habe Stress“. Im Alltag fallen eher kleine Veränderungen auf: Ein Kind klammert mehr als sonst, schläft schlechter ein oder weint schon bei Kleinigkeiten.",
   "Gerade rund um die Feiertage kommen viele Veränderungen zusammen: andere Abläufe, Besuch, wenig Ruhe.",
   "Was hilft: Nähe anbieten, feste Abläufe beibehalten und nicht zu viel nachfragen. Halten die Zeichen lange an, lohnt sich ein Gespräch mit Fachleuten."],
  "Woran merkt ihr im Team, dass ein Kind gerade Stress hat?", "#Kita #FrühkindlicheBildung #Stress #Erzieherin",
  "Teil 1 zum Thema „Wenn ein Kind ganz still wird“ findet ihr auf unserer Seite. Ein Tipp für den Alltag: kurze Beobachtungsnotizen helfen, Veränderungen früh zu sehen."),
 "Stress bei Kindern", teil2=True)

t = "#objektpermanenz #baby #kleinkind #entwicklung #elternsein"
reel("2026-12-21-wiki-wort-objektpermanenz", "2026-12-21", "18:00", 2, "#72B52B", dict(
 hook=["Warum liebt dein Kind Guck‑guck?", "Wiki-Wort: Objektpermanenz"], bar=["Objektpermanenz", ""],
 promise=["Weg heißt<br>nicht verschwunden.", "Das steckt dahinter:"],
 items=[["Es lernt: Was weg ist, ist noch da.", "Verstehen"], ["Darum lieben Kleine Versteckspiele.", "Spielen"], ["Das hilft beim Abschied: Ich komme wieder.", "Abschied"]],
 why="Jedes Guck-guck übt Vertrauen.", end=["Wie oft spielt ihr Guck‑guck am Tag?", "Schreib eine Zahl in die Kommentare."],
 say=["Wenn dein Kind Guck-guck liebt, übt es Objektpermanenz.", "Ein schweres Wort, ganz einfach.", "Das steckt dahinter:", "Eins. Was weg ist, ist noch da.",
      "Zwei. Darum lieben Kleine Versteckspiele.", "Drei. Das hilft auch beim Abschied.", "Jedes Guck-guck übt Vertrauen.",
      "Wie oft spielt ihr das am Tag?"],
 keys=[None, "einfach", None, "weg", "Versteckspiele", "Abschied", "Vertrauen", None]),
 "Warum liebt dein Kind GUCK‑GUCK?", kid("curly", "#1E1A1A", "braun", "happy", top="#7FA7D9", top2="#6A92C6"),
 cap("Objektpermanenz: Warum dein Kind Guck-guck liebt", "Babys und Kleinkinder lernen nach und nach: Was weg ist, ist noch da. Das nennt man Objektpermanenz. Darum lieben sie Versteck- und Guck-guck-Spiele, und genau das hilft später beim Abschied: Mama oder Papa kommen wieder.", "Wie oft spielt ihr Guck-guck am Tag? Schreib eine Zahl in die Kommentare.", "Speichern für den nächsten Abschied.", "Schick es an Eltern mit Baby oder Kleinkind.", t),
 "Spielidee: Ein Spielzeug unter einem Tuch verstecken und fragen „Wo ist es?“. Klappt schon mit den Kleinsten, das Aufdecken ist der große Moment. 🙈👇",
 yt("Warum liebt dein Kind Guck-guck? Objektpermanenz einfach erklärt #shorts", "Objektpermanenz: Wenn dein Kind Guck-guck liebt, übt es genau das.\n\nDas steckt dahinter: Was weg ist, ist noch da. Darum lieben Kleine Versteckspiele, und das hilft auch beim Abschied. Jedes Guck-guck übt Vertrauen.", "Wie oft spielt ihr Guck-guck am Tag? Schreib eine Zahl in die Kommentare.", "#objektpermanenz #baby #kleinkind", ["Objektpermanenz", "Guck-guck Spiel", "Baby Entwicklung", "Versteckspiel Baby", "Wiki-Wort", "Elternsein"]),
 "Warum liebt dein Kind Guck-guck? 🙈 Das nennt man Objektpermanenz. Wie oft spielt ihr das? #objektpermanenz #baby #kleinkind #entwicklung #elternsein",
 ["Warum liebt dein Kind Guck-guck?", "Objektpermanenz einfach erklärt", "Weg heißt nicht verschwunden", "Nicht nur Spaß, sondern Lernen", "Was Guck-guck mit Abschied zu tun hat"],
 li("Objektpermanenz: Was Guck-guck mit Eingewöhnung zu tun hat", "Objektpermanenz: Warum Kinder Guck-guck so lieben.",
  ["Im ersten Lebensjahr lernen Kinder nach und nach: Was aus dem Blick verschwindet, ist trotzdem noch da. Die Entwicklungspsychologie nennt das Objektpermanenz.",
   "Darum sind Versteck- und Guck-guck-Spiele so beliebt. Jedes Wiederauftauchen bestätigt: Es kommt zurück.",
   "Für Eingewöhnung und Abschied ist das wichtig: Kinder lernen, dass vertraute Menschen wiederkommen. Kleine, verlässliche Abschiedsrituale stützen dieses Vertrauen."],
  "Welche Versteckspiele nutzt ihr in der Krippe?", "#Kita #Krippe #Eingewöhnung #FrühkindlicheBildung",
  "Praxis-Tipp für die Krippe: Ein Tuch-Versteckspiel in der Eingewöhnungszeit macht das Thema „weg und wieder da“ spielerisch erlebbar."),
 "Objektpermanenz")

# ================= Di 22.12. Eltern fragen
t = "#kindgrenzen #weihnachten #elternsein #kleinkind #kita"
reel("2026-12-22-eltern-fragen-umarmen", "2026-12-22", "13:00", 1, "#C94B8F", dict(
 hook=["Muss dein Kind Oma umarmen?", "Gerade an Weihnachten."], bar=["Kind will nicht umarmen", ""],
 promise=["Nähe darf<br>freiwillig sein.", "Was hilft:"],
 items=[["Winken oder abklatschen anbieten.", "Alternative"], ["Vorher mit Oma reden.", "Vorbereiten"], ["Nicht überreden, auch nicht liebevoll.", "Kein Druck"]],
 why="So lernt es: Mein Körper gehört mir.", end=["Mehr Tipps für Eltern?", FOLG],
 say=["Wenn dein Kind nicht umarmen will, ist das okay.", "Gerade an Weihnachten.", "Was dabei hilft:", "Eins. Winken oder abklatschen anbieten.",
      "Zwei. Vorher mit Oma reden.", "Drei. Nicht überreden, auch nicht liebevoll.", "So lernt es: Mein Körper gehört mir.", FOLG_SAY],
 keys=[None, "Weihnachten", None, "Winken", "Oma", "überreden", "Körper", None]),
 "Muss dein Kind Oma UMARMEN?", kid("pigtails", "#5A3A22", "hell", "shy"),
 cap("Kind will nicht umarmen: Muss es Oma drücken?", "Nein. Nähe darf freiwillig sein, auch an Weihnachten. Biete eine andere Begrüßung an, zum Beispiel Winken oder Abklatschen, und sprich vorher mit Oma und Opa. So lernt dein Kind: Mein Körper gehört mir.", "Wie begrüßt dein Kind die Großeltern? Schreib es in die Kommentare.", "Speichern für den Familienbesuch.", "Schick es an Eltern, die das kennen.", t, folg=True),
 "Tipp für Oma und Opa: Auf Augenhöhe gehen und das Kind selbst entscheiden lassen, ob es näher kommt. Oft kommt die Umarmung dann von allein. 🤗👇",
 yt("Kind will Oma nicht umarmen? Das solltest du wissen #shorts", "Kind will nicht umarmen: Muss es Oma an Weihnachten drücken?\n\nNähe darf freiwillig sein. Das hilft: Winken oder Abklatschen anbieten, vorher mit Oma reden und nicht überreden, auch nicht liebevoll. So lernt dein Kind: Mein Körper gehört mir.", "Wie begrüßt dein Kind die Großeltern? Schreib es in die Kommentare.", "#kindgrenzen #weihnachten #elternsein", ["Kind will nicht umarmen", "Kind Oma umarmen", "Grenzen Kind", "Weihnachten Familie Kind", "Eltern fragen", "Elternsein"]),
 "Muss dein Kind Oma umarmen? 🤗 Nähe darf freiwillig sein, gerade an Weihnachten. Folg uns für mehr Kita-Wissen! #kindgrenzen #weihnachten #elternsein #kleinkind #kita",
 ["Muss dein Kind Oma umarmen?", "Kind will nicht umarmen: Das ist okay", "Nähe darf freiwillig sein", "Nicht drücken, sondern winken", "3 Tipps für den Weihnachtsbesuch"],
 li("Kind will nicht umarmen: Nähe darf freiwillig sein", "Kind will nicht umarmen: Gerade an Weihnachten ein wichtiges Thema.",
  ["Viele Kinder wollen Verwandte zur Begrüßung nicht umarmen oder küssen. Das ist kein schlechtes Benehmen, sondern ein gesundes Gespür für eigene Grenzen.",
   "Was hilft: eine andere Begrüßung anbieten, etwa Winken oder Abklatschen. Vorher mit den Großeltern sprechen. Und das Kind nicht überreden, auch nicht liebevoll.",
   "Kinder, die erleben, dass ihr Nein zählt, lernen: Mein Körper gehört mir. Das ist ein wichtiger Baustein im Kinderschutz."],
  "Wie sprecht ihr mit Eltern über dieses Thema?", "#Kita #Kinderschutz #Elternarbeit #FrühkindlicheBildung",
  "Für Elterngespräche: Ein kurzer Satz wie „Bei uns dürfen Kinder selbst entscheiden, wie sie begrüßen“ hilft vielen Familien, das zu Hause ebenso zu halten."),
 "Kind will nicht umarmen")

t = "#kindisstnicht #weihnachten #kleinkind #elternsein #kita"
reel("2026-12-22-eltern-fragen-festessen", "2026-12-22", "20:00", 2, "#F6A620", dict(
 hook=["Kind isst beim Festessen nichts?", "Bleib ruhig."], bar=["Kind isst nicht", ""],
 promise=["Neue Gerichte,<br>viel Trubel.", "Drei Dinge helfen:"],
 items=[["Etwas Bekanntes auf den Tisch stellen.", "Bekanntes"], ["Kleine Portionen, ohne Probierzwang.", "Kein Zwang"], ["Pausen vom Tisch erlauben.", "Pausen"]],
 why="Ein Tag mit wenig Hunger ist oft normal.", end=["Was isst dein Kind am liebsten?", "Schreib es in die Kommentare."],
 say=["Wenn dein Kind beim Festessen nicht isst, bleib ruhig.", "Neue Gerichte, viel Trubel.", "Drei Dinge helfen dabei:", "Eins. Etwas Bekanntes auf den Tisch stellen.",
      "Zwei. Kleine Portionen, ohne Probierzwang.", "Drei. Pausen vom Tisch erlauben.", "Ein Tag mit wenig Hunger ist oft normal.",
      "Was isst dein Kind am liebsten?"],
 keys=[None, "Trubel", None, "Bekanntes", "Probierzwang", "Pausen", "normal", None]),
 "Kind isst beim Fest NICHTS?", kid("short", "#1E1A1A", "mittel", "worried", top="#7FA7D9", top2="#6A92C6"),
 cap("Kind isst nicht beim Festessen? Bleib ruhig", "Neue Gerichte, viele Menschen, viel Trubel: Da essen viele Kinder kaum etwas. Stell etwas Bekanntes dazu, gib kleine Portionen ohne Probierzwang und erlaube Pausen vom Tisch. Ein Tag mit wenig Hunger ist bei Kindern oft normal.", "Was isst dein Kind an Weihnachten am liebsten? Schreib es in die Kommentare.", "Speichern für die Feiertage.", "Schick es an Eltern mit Festessen-Stress.", t),
 "Gut zu wissen: Wenn du dir wegen des Essens länger Sorgen machst, frag in der Kinderarztpraxis nach. Für die Feiertage gilt: Gemeinsam am Tisch sitzen zählt mehr als der leere Teller. 🍽️👇",
 yt("Kind isst beim Festessen nichts? Darum ist das oft normal #shorts", "Kind isst nicht beim Festessen? Bleib ruhig.\n\nNeue Gerichte und viel Trubel verderben vielen Kindern den Appetit. Das hilft: etwas Bekanntes dazustellen, kleine Portionen ohne Probierzwang und Pausen vom Tisch erlauben. Ein Tag mit wenig Hunger ist oft normal.", "Was isst dein Kind an Weihnachten am liebsten? Schreib es in die Kommentare.", "#kindisstnicht #weihnachten #kleinkind", ["Kind isst nicht", "Kleinkind isst nichts", "Festessen mit Kindern", "Weihnachten mit Kleinkind", "Eltern fragen", "Elternsein"]),
 "Kind isst beim Festessen nichts? 🍽️ Bleib ruhig, das hilft. Was isst dein Kind am liebsten? #kindisstnicht #weihnachten #kleinkind #elternsein #kita",
 ["Kind isst beim Festessen nichts?", "Wenn dein Kind an Weihnachten nicht isst", "Kein Probierzwang am Festtag", "Nicht drängen, sondern Bekanntes anbieten", "3 Tipps für entspanntes Festessen"],
 li("Kind isst nicht beim Festessen: drei entlastende Tipps", "Kind isst nicht beim Festessen: Für viele Familien ein Stressmoment an Weihnachten.",
  ["Neue Gerichte, viele Menschen und ein langer Abend: Da essen viele Kinder kaum etwas. Das ist meist kein Grund zur Sorge.",
   "Was hilft: etwas Bekanntes mit auf den Tisch stellen, kleine Portionen ohne Probierzwang anbieten und Pausen vom Tisch erlauben.",
   "Gemeinsam am Tisch zu sitzen ist an diesem Tag wichtiger als ein leerer Teller."],
  "Welche Tipps gebt ihr Eltern vor den Feiertagen mit?", "#Kita #Elternarbeit #Essen #FrühkindlicheBildung",
  "Viele Kitas geben vor den Feiertagen einen kurzen Eltern-Tipp mit. Dieser hier passt gut auf einen Aushang oder in die Kita-App."),
 "Kind isst nicht")

# ================= Mi 23.12. 5-Minuten-Idee
t = "#heiligabend #weihnachtenmitkindern #kinder #elternsein #kita"
reel("2026-12-23-5-minuten-idee-warten-bescherung", "2026-12-23", "12:00", 1, "#D81F4C", dict(
 hook=["Kinder warten auf die Bescherung?", "3 Ideen für 5 Minuten."], bar=["Heiligabend mit Kindern", ""],
 promise=["Fünf Minuten,<br>kein Material.", "Probier mal das:"],
 items=[["Draußen Lichter zählen.", "Lichter"], ["Gemeinsam den Tisch decken.", "Mithelfen"], ["Eine Geschichte vorlesen.", "Vorlesen"]],
 why="Mit einer Aufgabe vergeht die Zeit schneller.", end=["Wie verkürzt ihr die Wartezeit?", "Schreib es in die Kommentare."],
 say=["Heiligabend mit Kindern: Das Warten ist oft das Schwerste.", "Drei Ideen für fünf Minuten.", "Probier mal das hier:", "Eins. Draußen Lichter zählen.",
      "Zwei. Gemeinsam den Tisch decken.", "Drei. Eine Geschichte vorlesen.", "Mit einer Aufgabe vergeht die Zeit schneller.",
      "Wie verkürzt ihr die Wartezeit?"],
 keys=[None, "Ideen", None, "Lichter", "Tisch", "Geschichte", "Aufgabe", None]),
 "Kinder warten auf die BESCHERUNG?", kid("curly", "#E8C26A", "hell", "happy", top="#72B52B", top2="#5E9A22"),
 cap("Heiligabend mit Kindern: 3 Ideen für die Wartezeit", "Das Warten auf die Bescherung ist für Kinder oft das Schwerste. Drei Ideen ohne Material: draußen Lichter zählen, gemeinsam den Tisch decken, eine Geschichte vorlesen. Mit einer Aufgabe vergeht die Zeit schneller.", "Wie verkürzt ihr die Wartezeit? Schreib es in die Kommentare.", "Speichern für Heiligabend.", "Schick es an Eltern, die morgen warten.", t),
 "Bonus-Idee: Jedes Kind darf ein LED-Teelicht „bewachen“ und es an- und ausschalten. Das macht stolz und ruhig. 🕯️👇",
 yt("Heiligabend mit Kindern: 3 Ideen gegen das lange Warten #shorts", "Heiligabend mit Kindern: Das Warten ist oft das Schwerste.\n\nDrei Ideen für fünf Minuten: draußen Lichter zählen, gemeinsam den Tisch decken und eine Geschichte vorlesen. Mit einer Aufgabe vergeht die Zeit schneller.", "Wie verkürzt ihr die Wartezeit? Schreib es in die Kommentare.", "#heiligabend #weihnachtenmitkindern #kinder", ["Heiligabend mit Kindern", "Warten auf Bescherung", "Weihnachten mit Kindern", "Ideen Heiligabend", "5-Minuten-Idee", "Elternsein"]),
 "Heiligabend mit Kindern 🎄 Drei Ideen gegen das lange Warten auf die Bescherung. Wie macht ihr das? #heiligabend #weihnachtenmitkindern #kinder #elternsein #kita",
 ["Kinder warten auf die Bescherung?", "Heiligabend: 3 Ideen für die Wartezeit", "Warten ist das Schwerste", "Nicht warten, sondern mithelfen", "5 Minuten bis zur Bescherung"],
 li("Heiligabend mit Kindern: drei Ideen für die Wartezeit", "Heiligabend mit Kindern: Das Warten auf die Bescherung ist oft das Schwerste.",
  ["Kleine Kinder haben noch kein gutes Zeitgefühl. Ein Nachmittag fühlt sich für sie sehr lang an.",
   "Drei Ideen ohne Material: draußen Lichter zählen, gemeinsam den Tisch decken und eine Geschichte vorlesen.",
   "Mit einer echten Aufgabe vergeht die Zeit schneller, und Kinder fühlen sich als Teil des Festes."],
  "Welche Warte-Rituale kennt ihr aus eurer Kita?", "#Kita #Weihnachten #FrühkindlicheBildung #Erzieherin",
  "Auch für die Kita nach den Ferien hilfreich: Warten fällt leichter, wenn Kinder eine kleine Aufgabe übernehmen dürfen."),
 "Heiligabend mit Kindern")

t = "#spielideen #weihnachten #kleinkind #elternsein #kita"
reel("2026-12-23-5-minuten-idee-geschenkpapier", "2026-12-23", "18:00", 2, "#00A3C4", dict(
 hook=["Kind liebt das Geschenkpapier?", "Mach ein Spiel daraus."], bar=["Spielideen Weihnachten", ""],
 promise=["Aus Papier wird<br>ein Spiel.", "Drei Ideen:"],
 items=[["Papierbälle in einen Korb werfen.", "Zielwerfen"], ["Rascheln, mal laut, mal leise.", "Hören"], ["Eine Papierspur zum Drüberhüpfen.", "Hüpfen"]],
 why="Einfaches Material regt die Fantasie an.", end=["Mehr Spielideen?", FOLG],
 say=["Spielideen für Weihnachten: Oft reicht schon das Geschenkpapier.", "Kinder lieben es.", "Drei Ideen:", "Eins. Papierbälle in einen Korb werfen.",
      "Zwei. Rascheln, mal laut, mal leise.", "Drei. Eine Papierspur zum Drüberhüpfen.", "Einfaches Material regt die Fantasie an.", FOLG_SAY],
 keys=[None, "lieben", None, "Korb", "leise", "Papierspur", "Fantasie", None]),
 "Liebt dein Kind das PAPIER mehr?", kid("pigtails", "#8A3B1E", "hell", "happy"),
 cap("Spielideen Weihnachten: 3 Spiele mit Geschenkpapier", "Viele Kinder finden das Papier spannender als das Geschenk. Mach ein Spiel daraus: Papierbälle in einen Korb werfen, mal laut und mal leise rascheln, eine Papierspur zum Drüberhüpfen legen.", "Was war bei euch spannender, Geschenk oder Papier? Schreib es in die Kommentare.", "Speichern für die Bescherung.", "Schick es an Eltern oder deine Kollegin.", t, folg=True),
 "Sicherheit: Bei den ganz Kleinen dabeibleiben, damit kein Papier im Mund landet, und Bänder und Folie gleich wegräumen. 🎁👇",
 yt("Spielideen Weihnachten: 3 Spiele mit Geschenkpapier #shorts", "Spielideen für Weihnachten: Oft reicht schon das Geschenkpapier.\n\nDrei Ideen: Papierbälle in einen Korb werfen, rascheln mal laut, mal leise, und eine Papierspur zum Drüberhüpfen. Einfaches Material regt die Fantasie an.", "Was war bei euch spannender, Geschenk oder Papier? Schreib es in die Kommentare.", "#spielideen #weihnachten #kleinkind", ["Spielideen Weihnachten", "Spiele mit Papier", "Kleinkind beschäftigen", "Weihnachten mit Kleinkind", "5-Minuten-Idee", "Elternsein"]),
 "Kind liebt das Geschenkpapier? 🎁 Drei Spielideen für Weihnachten. Folg uns für mehr Kita-Wissen! #spielideen #weihnachten #kleinkind #elternsein #kita",
 ["Kind liebt das Geschenkpapier?", "Spielideen für Weihnachten aus Papier", "Das Papier ist spannender als das Geschenk", "Nicht wegwerfen, sondern spielen", "3 Spiele mit Geschenkpapier"],
 li("Spielideen Weihnachten: drei Spiele mit Geschenkpapier", "Spielideen für Weihnachten: Oft ist das Papier spannender als das Geschenk.",
  ["Einfaches, offenes Material regt die Fantasie von Kindern oft mehr an als fertiges Spielzeug.",
   "Drei Ideen mit Geschenkpapier: Papierbälle in einen Korb werfen, mal laut und mal leise rascheln, eine Papierspur zum Drüberhüpfen legen.",
   "Das trainiert Hand-Auge-Koordination, Hören und Bewegung, ganz nebenbei."],
  "Welches offene Material ist bei euch in der Kita am beliebtesten?", "#Kita #FreiesSpiel #FrühkindlicheBildung #Erzieherin",
  "Idee für nach den Ferien: Eine Kiste mit sauberem Geschenkpapier und Kartons für die Kita sammeln. Bänder und Folie vorher aussortieren."),
 "Spielideen Weihnachten")

# ================= Do 24.12. Wiki-Wort (Heiligabend)
t = "#dankbarkeit #kinder #weihnachten #elternsein #kita"
reel("2026-12-24-wiki-wort-dankbarkeit", "2026-12-24", "13:00", 1, "#F6A620", dict(
 hook=["Muss dein Kind Danke sagen?", "Wiki-Wort: Dankbarkeit"], bar=["Dankbarkeit Kinder", ""],
 promise=["Dankbarkeit<br>wächst mit.", "Was hilft:"],
 items=[["Selbst Danke sagen, als Vorbild.", "Vorbild"], ["Gefühle benennen: Du freust dich.", "Benennen"], ["Das Danke nicht erzwingen.", "Geduld"]],
 why="Aus einem Wort wird ein echtes Gefühl.", end=["Besteht ihr auf das Danke?", "Antworte mit Ja oder Nein."],
 say=["Dankbarkeit bei Kindern braucht Zeit, auch beim Geschenke auspacken.", "Unser Wikiwort.", "Was dabei hilft:", "Eins. Selbst Danke sagen, als Vorbild.",
      "Zwei. Gefühle benennen: Du freust dich.", "Drei. Das Danke nicht erzwingen.", "So wird aus einem Wort ein echtes Gefühl.",
      "Besteht ihr auf das Danke?"],
 keys=[None, "Wikiwort", None, "Vorbild", "freust", "erzwingen", "Gefühl", None]),
 "Muss dein Kind DANKE sagen?", kid("short", "#2E2320", "dunkel", "shy", top="#D81F4C", top2="#B5183F"),
 cap("Dankbarkeit bei Kindern: Muss es Danke sagen?", "Dankbarkeit wächst mit der Zeit. Kinder lernen sie vor allem, wenn Große selbst Danke sagen und Gefühle benennen („Du freust dich richtig“). Ein erzwungenes Danke ist nur ein Wort, echte Dankbarkeit ist ein Gefühl.", "Besteht ihr auf das Danke? Antworte mit Ja oder Nein.", "Speichern für die Bescherung.", "Schick es an Eltern oder dein Team.", t),
 "Kleiner Tipp für heute Abend: Statt „Was sagt man?“ einfach selbst sagen: „Danke, Oma, das ist schön.“ Kinder machen nach, was sie sehen. 🎁👇",
 yt("Muss dein Kind Danke sagen? Dankbarkeit bei Kindern erklärt #shorts", "Dankbarkeit bei Kindern braucht Zeit, auch beim Geschenke auspacken.\n\nDas hilft: selbst Danke sagen als Vorbild, Gefühle benennen (Du freust dich) und das Danke nicht erzwingen. So wird aus einem Wort ein echtes Gefühl.", "Besteht ihr auf das Danke? Schreib Ja oder Nein in die Kommentare.", "#dankbarkeit #kinder #weihnachten", ["Dankbarkeit Kinder", "Kind Danke sagen", "Höflichkeit Kinder", "Weihnachten Geschenke Kind", "Wiki-Wort", "Elternsein"]),
 "Muss dein Kind Danke sagen? 🎁 Dankbarkeit bei Kindern wächst mit. Besteht ihr auf das Danke? #dankbarkeit #kinder #weihnachten #elternsein #kita",
 ["Muss dein Kind Danke sagen?", "Dankbarkeit bei Kindern braucht Zeit", "Was sagt man? Besser so", "Nicht erzwingen, sondern vorleben", "3 Wege zu echter Dankbarkeit"],
 li("Dankbarkeit bei Kindern: Warum ein erzwungenes Danke wenig bringt", "Dankbarkeit bei Kindern: Ein Gefühl, das mit der Zeit wächst.",
  ["„Was sagt man?“ hören viele Kinder an Weihnachten oft. Ein erzwungenes Danke bleibt aber meist nur ein Wort.",
   "Dankbarkeit entsteht eher, wenn Erwachsene selbst Danke sagen, Gefühle benennen („Du freust dich richtig“) und Kindern Zeit lassen.",
   "Echte Dankbarkeit setzt voraus, dass ein Kind sich in andere hineinversetzen kann. Das entwickelt sich erst nach und nach."],
  "Wie geht ihr in der Kita mit „Bitte“ und „Danke“ um?", "#Kita #Werte #FrühkindlicheBildung #Erzieherin",
  "Allen Fachkräften, Eltern und Familien hier: Danke fürs Mitlesen in diesem Jahr und ruhige, schöne Feiertage."),
 "Dankbarkeit Kinder")

t = "#christkind #magischesdenken #kinder #weihnachten #elternsein"
reel("2026-12-24-wiki-wort-magisches-denken", "2026-12-24", "20:00", 2, "#1B2550", dict(
 hook=["Glaubt dein Kind ans Christkind?", "Wiki-Wort: Magisches Denken"], bar=["Magisches Denken Kinder", ""],
 promise=["Fantasie und<br>Wirklichkeit mischen sich.", "Das heißt:"],
 items=[["Ganz normal im Kita-Alter.", "Normal"], ["Fantasie hilft beim Verstehen.", "Verstehen"], ["Fragen ehrlich und liebevoll beantworten.", "Ehrlich"]],
 why="Wann der Zauber endet, bestimmt meist das Kind.", end=["Wie geht ihr mit der Frage um?", "Schreib es in die Kommentare."],
 say=["Wenn dein Kind ans Christkind glaubt, ist das magisches Denken.", "Unser Wikiwort.", "Das heißt:", "Eins. Das ist ganz normal.",
      "Zwei. Fantasie hilft beim Verstehen.", "Drei. Fragen ehrlich und liebevoll beantworten.", "Wann der Zauber endet, bestimmt meist das Kind.",
      "Wie geht ihr mit der Frage um?"],
 keys=[None, "Wikiwort", None, "normal", "Fantasie", "ehrlich", "Zauber", None]),
 "Glaubt dein Kind ans CHRISTKIND?", kid("curly", "#1E1A1A", "mittel", "happy", pyjama=True),
 cap("Magisches Denken bei Kindern: Glaubt dein Kind ans Christkind?", "Im Kita-Alter mischen sich Fantasie und Wirklichkeit, das nennt man magisches Denken. Es ist ganz normal und hilft Kindern, die Welt zu verstehen. Fragen ehrlich und liebevoll beantworten, wann der Zauber endet, bestimmt meist das Kind selbst.", "Wie geht ihr mit der Frage nach dem Christkind um? Schreib es in die Kommentare.", "Speichern für die nächste große Frage.", "Schick es an Eltern oder dein Team.", t),
 "Eine sanfte Antwort auf „Gibt es das Christkind wirklich?“ ist die Gegenfrage: „Was glaubst du denn?“ So bestimmt dein Kind das Tempo. ✨👇",
 yt("Magisches Denken: Glaubt dein Kind ans Christkind? #shorts", "Magisches Denken bei Kindern: Wenn dein Kind ans Christkind glaubt.\n\nDas heißt: Es ist ganz normal, Fantasie hilft beim Verstehen der Welt, und Fragen dürfen ehrlich und liebevoll beantwortet werden. Wann der Zauber endet, bestimmt meist das Kind.", "Wie geht ihr mit der Frage um? Schreib es in die Kommentare.", "#christkind #magischesdenken #kinder", ["Magisches Denken Kinder", "Christkind Kinder", "Glaube Weihnachtsmann", "Fantasie Kinder", "Wiki-Wort", "Elternsein"]),
 "Glaubt dein Kind ans Christkind? ✨ Das nennt man magisches Denken. Wie geht ihr mit der Frage um? #christkind #magischesdenken #kinder #weihnachten #elternsein",
 ["Glaubt dein Kind ans Christkind?", "Magisches Denken bei Kindern", "Wenn Fantasie und Wirklichkeit sich mischen", "Nicht lügen, sondern zurückfragen", "Wann endet der Zauber?"],
 li("Magisches Denken: Warum Kinder ans Christkind glauben", "Magisches Denken bei Kindern: Ein wichtiger Teil der Entwicklung.",
  ["Im Kita-Alter mischen sich Fantasie und Wirklichkeit. Gegenstände können lebendig sein, Wünsche können wahr werden, das Christkind bringt Geschenke.",
   "Diese Phase ist ganz normal. Sie hilft Kindern, sich die Welt zu erklären und mit Gefühlen umzugehen.",
   "Fragen dürfen ehrlich und liebevoll beantwortet werden. Wann der Zauber endet, bestimmt meist das Kind selbst."],
  "Wie geht ihr in der Kita mit unterschiedlichen Weihnachtsbräuchen der Familien um?", "#Kita #Entwicklung #FrühkindlicheBildung #Erzieherin",
  "Frohe Weihnachten an alle, die heute arbeiten, und an alle Familien. Eine gute Gegenfrage für neugierige Kinder: „Was glaubst du denn?“"),
 "Magisches Denken Kinder")

# ================= Fr 25.12. Alltags-Tipp + Freitagsfrage
t = "#spielzeugrotation #kleinkind #kinderzimmer #elternsein #kita"
reel("2026-12-25-alltags-tipp-spielzeug-rotation", "2026-12-25", "12:00", 1, "#72B52B", dict(
 hook=["Kind spielt mit nichts lange?", "Gerade nach Weihnachten."], bar=["Spielzeugrotation", ""],
 promise=["Weniger ist<br>oft mehr.", "So geht es:"],
 items=[["Einen Teil des Spielzeugs wegräumen.", "Wegräumen"], ["Nach ein paar Wochen tauschen.", "Tauschen"], ["Lieblingsstücke bleiben immer da.", "Lieblinge"]],
 why="Weniger Auswahl macht das Spiel oft ruhiger.", end=["Mehr Alltagstipps?", FOLG],
 say=["Wenn dein Kind mit nichts lange spielt, hilft Spielzeugrotation.", "Gerade nach Weihnachten.", "Und so geht es:", "Eins. Einen Teil wegräumen.",
      "Zwei. Nach ein paar Wochen tauschen.", "Drei. Lieblingsstücke bleiben immer da.", "Weniger Auswahl macht das Spiel oft ruhiger.", FOLG_SAY],
 keys=[None, "Weihnachten", None, "wegräumen", "tauschen", "Lieblingsstücke", "ruhiger", None]),
 "Kind spielt mit NICHTS lange?", kid("pigtails", "#3B2A20", "braun", "worried", top="#C94B8F", top2="#A83C76"),
 cap("Spielzeugrotation: Wenn dein Kind mit nichts lange spielt", "Nach Weihnachten ist das Kinderzimmer oft voll und das Spiel unruhig. Spielzeug-Rotation hilft: einen Teil wegräumen, nach ein paar Wochen tauschen, Lieblingsstücke bleiben immer da. Weniger Auswahl macht das Spiel oft ruhiger.", "Macht ihr schon Spielzeug-Rotation? Antworte mit Ja oder Nein.", "Speichern für das Aufräumen nach den Feiertagen.", "Schick es an Eltern mit vollem Kinderzimmer.", t, folg=True),
 "Praxis-Tipp: Das weggeräumte Spielzeug in durchsichtige Kisten packen und außer Sichtweite stellen. Beim Tauschen wirkt es dann wieder wie neu. 📦👇",
 yt("Spielzeugrotation: Wenn dein Kind mit nichts lange spielt #shorts", "Spielzeugrotation: Wenn dein Kind mit nichts lange spielt, gerade nach Weihnachten.\n\nSo geht's: einen Teil wegräumen, nach ein paar Wochen tauschen, Lieblingsstücke bleiben immer da. Weniger Auswahl macht das Spiel oft ruhiger.", "Macht ihr schon Spielzeugrotation? Schreib Ja oder Nein in die Kommentare.", "#spielzeugrotation #kinderzimmer #elternsein", ["Spielzeug Rotation", "Spielzeugrotation", "zu viel Spielzeug", "Kinderzimmer aufräumen", "Alltags-Tipp", "Elternsein"]),
 "Kind spielt mit nichts lange? 📦 Spielzeugrotation nach Weihnachten. Folg uns für mehr Kita-Wissen! #spielzeugrotation #kinderzimmer #kleinkind #elternsein #kita",
 ["Kind spielt mit nichts lange?", "Spielzeugrotation nach Weihnachten", "Weniger Spielzeug, mehr Spiel", "Nicht mehr kaufen, sondern tauschen", "3 Schritte zur Spielzeugrotation"],
 li("Spielzeugrotation: Warum weniger Auswahl das Spiel vertieft", "Spielzeugrotation: Weniger Auswahl, tieferes Spiel.",
  ["Nach den Feiertagen ist bei vielen Familien das Kinderzimmer voll, und das Spiel wird unruhig: Kinder wechseln ständig, nichts hält lange.",
   "Spielzeugrotation hilft: einen Teil wegräumen, nach ein paar Wochen tauschen, Lieblingsstücke bleiben immer da.",
   "Viele Kitas kennen das Prinzip schon aus der Raumgestaltung: Eine überschaubare Auswahl lädt zu längerem, ruhigerem Spiel ein."],
  "Wie oft tauscht ihr in der Kita das Material aus?", "#Kita #Raumgestaltung #FreiesSpiel #FrühkindlicheBildung",
  "Für Elterngespräche nach den Ferien: Der Tipp passt gut zur Frage „Unser Kind hat so viel Spielzeug und spielt trotzdem kaum“."),
 "Spielzeugrotation")

t = "#freitagsfrage #bescherung #weihnachtenmitkindern #elternsein #kita"
reel("2026-12-25-freitagsfrage-bescherung", "2026-12-25", "18:00", 2, "#D81F4C", dict(
 hook=["Darf dein Kind alles auf einmal auspacken?", "Freitagsfrage"], bar=["Bescherung mit Kindern", ""],
 promise=["Jede Familie<br>macht es anders.", "Stimm ab:"],
 items=[["Alles auf einmal, großer Trubel.", "1"], ["Eins nach dem anderen, mit Pausen.", "2"], ["Ein Teil heute, der Rest später.", "3"]],
 why="Es gibt kein Richtig. Hauptsache, alle haben Freude.", end=["Und bei euch?", "Schreib 1, 2 oder 3."],
 say=["Bescherung mit Kindern: alles auf einmal oder nacheinander?", "Unsere Freitagsfrage.", "Drei Möglichkeiten:", "Eins. Alles auf einmal.",
      "Zwei. Eins nach dem anderen, mit Pausen.", "Drei. Ein Teil heute, der Rest später.", "Hauptsache, alle haben Freude.",
      "Und bei euch? Schreib eins, zwei oder drei."],
 keys=[None, "Freitagsfrage", None, "einmal", "Pausen", "später", "Freude", None]),
 "Darf dein Kind alles auf EINMAL auspacken?", kid("short", "#6B4226", "hell", "happy", top="#00A3C4", top2="#008CA8"),
 cap("Bescherung mit Kindern: alles auf einmal oder nacheinander?", "Unsere Freitagsfrage an euch: Wie läuft die Bescherung bei euch? 1 = alles auf einmal, großer Trubel. 2 = eins nach dem anderen, mit Pausen. 3 = ein Teil heute, der Rest später. Es gibt kein Richtig, Hauptsache, alle haben Freude.", "Und bei euch? Schreib 1, 2 oder 3.", "Speichern für nächstes Jahr.", "Schick es an Familien, die anders feiern.", t),
 "Wir sind gespannt: Hat sich bei euch mit Kindern etwas an der Bescherung verändert? 🎁👇",
 yt("Bescherung mit Kindern: Alles auf einmal oder nacheinander? Stimm ab #shorts", "Bescherung mit Kindern: alles auf einmal oder nacheinander? Unsere Freitagsfrage.\n\n1 = alles auf einmal. 2 = eins nach dem anderen, mit Pausen. 3 = ein Teil heute, der Rest später. Es gibt kein Richtig, Hauptsache, alle haben Freude.", "Und bei euch? Schreib 1, 2 oder 3 in die Kommentare.", "#freitagsfrage #bescherung #weihnachtenmitkindern", ["Bescherung mit Kindern", "Geschenke auspacken Kinder", "Weihnachten mit Kindern", "Freitagsfrage", "Familie Weihnachten", "Elternsein"]),
 "Bescherung mit Kindern 🎁 Alles auf einmal oder nacheinander? Schreib 1, 2 oder 3! #freitagsfrage #bescherung #weihnachtenmitkindern #elternsein #kita",
 ["Alles auf einmal auspacken?", "Bescherung mit Kindern: Wie macht ihr das?", "Großer Trubel oder mit Pausen?", "Nicht alles auf einmal, sondern nacheinander?", "Freitagsfrage: Bescherung"],
 li("Freitagsfrage: Wie läuft die Bescherung mit Kindern?", "Freitagsfrage zur Bescherung mit Kindern: alles auf einmal oder nacheinander?",
  ["Option 1: alles auf einmal, großer Trubel. Option 2: eins nach dem anderen, mit Pausen. Option 3: ein Teil heute, der Rest später.",
   "Aus pädagogischer Sicht gibt es kein Richtig. Manche Kinder genießen den Trubel, andere sind schnell überfordert und freuen sich über Pausen.",
   "Wichtig ist, dass das Kind im Mittelpunkt steht, nicht die Menge der Geschenke."],
  "Wie ist es bei euch? 1, 2 oder 3?", "#Kita #Weihnachten #Familie #FrühkindlicheBildung",
  "Danke an alle, die bei unseren Freitagsfragen mitmachen. Eure Antworten zeigen jedes Mal, wie vielfältig Familien feiern."),
 "Bescherung mit Kindern")

# ================= Sa 26.12. Musik-Idee (mit Eltern-Frage im Hook, Lehre 14.12.)
t = "#kinderlieder #kleinkind #musikmitkindern #elternsein #kita"
reel("2026-12-26-musik-idee-immer-dasselbe-lied", "2026-12-26", "09:00", 1, "#C94B8F", dict(
 hook=["Dein Kind will immer dasselbe Lied?", "Das ist gut so."], bar=["Kind immer dasselbe Lied", ""],
 promise=["Wiederholung<br>gibt Sicherheit.", "Drei Gründe:"],
 items=[["Es weiß, was kommt.", "Sicherheit"], ["Es lernt neue Wörter mit.", "Sprache"], ["Bald singt es selbst mit.", "Mitmachen"]],
 why="Für dein Kind ist das Lernen.", end=["Welches Lied läuft bei euch ständig?", "Schreib es in die Kommentare."],
 say=["Wenn dein Kind immer dasselbe Lied will, ist das gut.", "Wiederholung gibt Sicherheit.", "Drei Gründe:", "Eins. Es weiß, was kommt.",
      "Zwei. Es lernt neue Wörter mit.", "Drei. Bald singt es selbst mit.", "Für dein Kind ist das Lernen.",
      "Welches Lied läuft bei euch ständig?"],
 keys=[None, "Sicherheit", None, "kommt", "Wörter", "singt", "Lernen", None]),
 "Will dein Kind immer DASSELBE Lied?", kid("curly", "#5C3A21", "dunkel", "happy", top="#F2B84B", top2="#E39E2E"),
 cap("Kind will immer dasselbe Lied hören? Das ist gut so", "Was Erwachsene nervt, ist für Kinder Lernen: Bei einem bekannten Lied wissen sie, was kommt, das gibt Sicherheit. Nebenbei lernen sie neue Wörter, und bald singen sie selbst mit.", "Welches Lied läuft bei euch in Dauerschleife? Schreib es in die Kommentare.", "Speichern für den nächsten Ohrwurm.", "Schick es an Eltern mit Dauerschleife.", t),
 "Kleiner Trick gegen den eigenen Ohrwurm: Dasselbe Lied mal leise, mal schnell, mal gesummt singen. Für dein Kind bleibt es vertraut, für dich wird es abwechslungsreicher. 🎶👇",
 yt("Kind will immer dasselbe Lied hören? Darum ist das gut #shorts", "Kind will immer dasselbe Lied hören? Das ist gut so.\n\nDrei Gründe: Es weiß, was kommt, das gibt Sicherheit. Es lernt neue Wörter mit. Und bald singt es selbst mit. Für dein Kind ist Wiederholung Lernen.", "Welches Lied läuft bei euch ständig? Schreib es in die Kommentare.", "#kinderlieder #kleinkind #musikmitkindern", ["Kind immer dasselbe Lied", "Kinderlieder Wiederholung", "Musik Kleinkind", "Sprachentwicklung Musik", "Musik-Idee", "Elternsein"]),
 "Dein Kind will immer dasselbe Lied? 🎶 Das ist gut so, aus drei Gründen. Welches läuft bei euch? #kinderlieder #kleinkind #musikmitkindern #elternsein #kita",
 ["Dein Kind will immer dasselbe Lied?", "Warum Kinder Wiederholung lieben", "Dauerschleife ist Lernen", "Nicht nervig, sondern wichtig", "3 Gründe für das Lieblingslied"],
 li("Immer dasselbe Lied: Warum Wiederholung Kindern hilft", "Kind will immer dasselbe Lied hören: Was Erwachsene nervt, ist für Kinder Lernen.",
  ["Bei einem bekannten Lied wissen Kinder, was als Nächstes kommt. Das gibt Sicherheit und Orientierung.",
   "Gleichzeitig lernen sie neue Wörter und Satzmuster, und irgendwann singen sie selbst mit.",
   "Für den Kita-Alltag heißt das: Lieblingslieder dürfen oft wiederkommen, neue Lieder kommen langsam dazu."],
  "Welches Lied wünschen sich die Kinder bei euch immer wieder?", "#Kita #Musik #Sprachförderung #FrühkindlicheBildung",
  "Tipp für den Morgenkreis: Ein festes Begrüßungslied über Wochen beibehalten und nur eine Strophe neu dazunehmen."),
 "Kind immer dasselbe Lied")

t = "#schlaflied #einschlafen #baby #kleinkind #elternsein"
reel("2026-12-26-musik-idee-schlaflied-schief", "2026-12-26", "20:00", 2, "#1B2550", dict(
 hook=["Singst du deinem Kind schief vor?", "Mach weiter so."], bar=["Schlaflied", ""],
 promise=["Deine Stimme<br>zählt mehr.", "Darum klappt es:"],
 items=[["Dein Kind kennt deine Stimme am besten.", "Vertraut"], ["Summen reicht völlig.", "Summen"], ["Jeden Abend dasselbe Lied.", "Ritual"]],
 why="Beim Schlaflied zählt Nähe, nicht der Ton.", end=["Mehr Musik-Ideen?", FOLG],
 say=["Ein Schlaflied darf ruhig schief sein.", "Das ist kein Problem.", "Darum klappt das so gut:", "Eins. Dein Kind kennt deine Stimme am besten.",
      "Zwei. Summen reicht völlig.", "Drei. Jeden Abend dasselbe Lied.", "Beim Schlaflied zählt Nähe, nicht der Ton.", FOLG_SAY],
 keys=[None, "Problem", None, "Stimme", "Summen", "Abend", "Nähe", None]),
 "Singst du deinem Kind SCHIEF vor?", kid("pigtails", "#1E1A1A", "hell", "shy", pyjama=True),
 cap("Schlaflied: Darf ich schief singen?", "Ja. Ein Schlaflied darf ruhig schief sein. Dein Kind kennt deine Stimme am besten, Summen reicht völlig, und wenn jeden Abend dasselbe Lied kommt, wird es zum Ritual. Beim Schlaflied zählt Nähe, nicht der Ton.", "Welches Schlaflied singst du? Schreib es in die Kommentare.", "Speichern für heute Abend.", "Schick es an Eltern, die sich nicht trauen.", t, folg=True),
 "Kein Lied im Kopf? Einfach die Melodie von „Weißt du, wie viel Sternlein stehen“ summen oder eigene Worte über den Tag erfinden. 🌙👇",
 yt("Schlaflied: Darf ich schief singen? Ja, und darum #shorts", "Schlaflied: Ein Schlaflied darf ruhig schief sein.\n\nDarum klappt es: Dein Kind kennt deine Stimme am besten, Summen reicht völlig, und jeden Abend dasselbe Lied wird zum Ritual. Beim Schlaflied zählt Nähe, nicht der Ton.", "Welches Schlaflied singst du? Schreib es in die Kommentare.", "#schlaflied #einschlafen #kleinkind", ["Schlaflied", "Schlaflied Baby", "Einschlafen Kleinkind", "Singen mit Kindern", "Musik-Idee", "Elternsein"]),
 "Singst du deinem Kind schief vor? 🌙 Ein Schlaflied darf ruhig schief sein. Folg uns für mehr Kita-Wissen! #schlaflied #einschlafen #baby #kleinkind #elternsein",
 ["Singst du deinem Kind schief vor?", "Schlaflied: Schief ist okay", "Deine Stimme zählt mehr als der Ton", "Nicht schön, sondern vertraut", "3 Gründe, trotzdem zu singen"],
 li("Schlaflied: Warum es nicht schön klingen muss", "Ein Schlaflied darf ruhig schief sein.",
  ["Viele Eltern und auch Fachkräfte trauen sich nicht zu singen, weil sie meinen, sie könnten es nicht.",
   "Für Kinder zählt aber etwas anderes: die vertraute Stimme, die Nähe und die Wiederholung. Summen reicht völlig, und dasselbe Lied jeden Abend wird zum Ritual.",
   "Singen ist damit eine der einfachsten Formen von Zuwendung, ganz ohne Material."],
  "Singt ihr in der Kita beim Mittagsschlaf?", "#Kita #Musik #Schlaf #FrühkindlicheBildung",
  "Ermutigung für Teams: Wer sich unsicher fühlt, kann mit Summen anfangen. Die Kinder merken nur die Ruhe, nicht den Ton."),
 "Schlaflied")

# ================= So 27.12. Mythos oder Fakt
t = "#wutanfall #trotzphase #kleinkind #mythosoderfakt #elternsein"
reel("2026-12-27-mythos-wutanfall-verwoehnt", "2026-12-27", "09:00", 1, "#D81F4C", dict(
 hook=["Wutanfall heißt: Kind ist verwöhnt?", "Mythos oder Fakt?"], bar=["Wutanfall Kind", ""],
 promise=["Wut gehört<br>zur Entwicklung.", "Der Check:"],
 items=[["Wutanfall heißt verwöhnt? Meist nicht.", "Mythos"], ["Das Gehirn lernt Gefühle erst zu steuern.", "Fakt"], ["Ruhig bleiben und Gefühle benennen.", "Tipp"]],
 why="Begleiten hilft mehr als Strafe.", end=["Was hilft bei euch?", "Schreib es in die Kommentare."],
 say=["Viele denken, ein Wutanfall heißt: Das Kind ist verwöhnt.", "Mythos oder Fakt?", "Der Check:", "Eins. Verwöhnt ist es deshalb meist nicht.",
      "Zwei. Das Gehirn lernt Gefühle erst zu steuern.", "Drei. Ruhig bleiben und Gefühle benennen.", "Begleiten hilft mehr als Strafe.",
      "Was hilft bei euch?"],
 keys=[None, "Mythos", None, "Verwöhnt", "Gehirn", "Ruhig", "Begleiten", None]),
 "Sind Kinder mit WUTANFALL verwöhnt?", kid("short", "#D9A441", "hell", "worried", top="#72B52B", top2="#5E9A22"),
 cap("Wutanfall beim Kind: Ist es verwöhnt? Mythos oder Fakt", "Meist nicht. Wutanfälle gehören zur Entwicklung, weil das Gehirn erst lernt, starke Gefühle zu steuern. Was hilft: ruhig bleiben, in der Nähe bleiben und das Gefühl benennen („Du bist richtig wütend“). Begleiten hilft mehr als Strafe.", "Was hilft deinem Kind bei Wut? Schreib es in die Kommentare.", "Speichern für den nächsten Wutanfall.", "Schick es an Eltern, die sich das anhören müssen.", t),
 "Ehrlich gesagt: Ruhig bleiben ist im Wutanfall das Schwerste. Ein tiefer Atemzug vor dem ersten Satz hilft vielen Erwachsenen. 🌬️👇",
 yt("Wutanfall beim Kind: Ist es verwöhnt? Der Mythos-Check #shorts", "Wutanfall beim Kind: Heißt das, das Kind ist verwöhnt? Mythos oder Fakt?\n\nMeist nicht. Das Gehirn lernt erst, Gefühle zu steuern. Was hilft: ruhig bleiben und Gefühle benennen. Begleiten hilft mehr als Strafe.", "Was hilft bei euch? Schreib es in die Kommentare.", "#wutanfall #trotzphase #mythosoderfakt", ["Wutanfall Kind", "Wutanfall Kleinkind", "Trotzphase", "Kind verwöhnt", "Mythos oder Fakt", "Elternsein"]),
 "Wutanfall heißt: Kind ist verwöhnt? 🌬️ Mythos oder Fakt? Was hilft bei euch? #wutanfall #trotzphase #kleinkind #mythosoderfakt #elternsein",
 ["Wutanfall heißt: Kind ist verwöhnt?", "Mythos: Wutanfall gleich verwöhnt", "Wut gehört zur Entwicklung", "Nicht bestrafen, sondern begleiten", "Mythos oder Fakt: Wutanfall"],
 li("Wutanfall beim Kind: ein Zeichen von Verwöhnung? Meist nicht.", "Wutanfall beim Kind: Mythos oder Fakt, dass es verwöhnt ist?",
  ["Meist nicht. Wutanfälle gehören in den ersten Lebensjahren zur Entwicklung. Das Gehirn lernt erst nach und nach, starke Gefühle zu steuern.",
   "Was Kindern hilft: Erwachsene, die ruhig bleiben, in der Nähe sind und das Gefühl benennen („Du bist richtig wütend“).",
   "Begleiten statt bestrafen: So lernen Kinder mit der Zeit, ihre Gefühle selbst zu regulieren."],
  "Welche Sätze helfen euch im Wutanfall eines Kindes?", "#Kita #Emotionen #Selbstregulation #FrühkindlicheBildung",
  "Für Elterngespräche hilfreich: Wutanfälle sind kein Erziehungsfehler. Häufen sie sich stark oder macht ihr euch Sorgen, ist eine Beratungsstelle ein guter Ansprechpartner."),
 "Wutanfall Kind")

t = "#kinderschlaf #ferien #kleinkind #mythosoderfakt #elternsein"
reel("2026-12-27-mythos-spaet-ins-bett", "2026-12-27", "18:00", 2, "#00A3C4", dict(
 hook=["Später ins Bett, Kind schläft länger?", "Mythos oder Fakt?"], bar=["Kind später ins Bett", ""],
 promise=["Die innere Uhr<br>macht keine Ferien.", "Der Check:"],
 items=[["Später ins Bett, länger schlafen? Oft nicht.", "Mythos"], ["Viele wachen trotzdem früh auf.", "Fakt"], ["Auch in den Ferien ähnliche Zeiten.", "Tipp"]],
 why="Ein fester Rhythmus macht Ferien entspannter.", end=["Wann geht dein Kind ins Bett?", "Schreib die Uhrzeit in die Kommentare."],
 say=["Viele denken, später ins Bett heißt länger schlafen.", "Mythos oder Fakt?", "Der Check:", "Eins. Bei Kindern klappt das oft nicht.",
      "Zwei. Viele wachen trotzdem früh auf.", "Drei. Auch in den Ferien ähnliche Zeiten.", "Ein fester Rhythmus macht Ferien entspannter.",
      "Wann geht dein Kind ins Bett?"],
 keys=[None, "Mythos", None, "oft", "früh", "Ferien", "Rhythmus", None]),
 "Spät ins Bett, Kind schläft LÄNGER?", kid("curly", "#3B2A20", "mittel", "worried", pyjama=True),
 cap("Kind später ins Bett, schläft es dann länger? Mythos oder Fakt", "Oft nicht. Die innere Uhr macht keine Ferien: Viele Kinder wachen trotzdem früh auf und sind dann eher müde und quengelig. Darum auch in den Ferien ähnliche Schlafenszeiten. Ein fester Rhythmus macht die Ferien entspannter.", "Wann geht dein Kind in den Ferien ins Bett? Schreib die Uhrzeit in die Kommentare.", "Speichern für Silvester und die Ferien.", "Schick es an Eltern in den Ferien.", t),
 "Für Silvester: Ein späterer Abend ist kein Problem. Danach hilft es, schnell wieder zu den gewohnten Zeiten zurückzukehren. 🌙👇",
 yt("Kind später ins Bett, schläft es länger? Der Mythos-Check #shorts", "Kind später ins Bett: Schläft es dann länger? Mythos oder Fakt?\n\nBei Kindern klappt das oft nicht. Viele wachen trotzdem früh auf. Darum auch in den Ferien ähnliche Zeiten. Ein fester Rhythmus macht Ferien entspannter.", "Wann geht dein Kind ins Bett? Schreib die Uhrzeit in die Kommentare.", "#kinderschlaf #ferien #mythosoderfakt", ["Kind später ins Bett", "Kind schläft länger", "Schlafrhythmus Kind", "Ferien Schlafenszeit", "Mythos oder Fakt", "Elternsein"]),
 "Später ins Bett, Kind schläft länger? 🌙 Mythos oder Fakt? Wann geht dein Kind ins Bett? #kinderschlaf #ferien #kleinkind #mythosoderfakt #elternsein",
 ["Später ins Bett, Kind schläft länger?", "Mythos: Spät ins Bett heißt ausschlafen", "Die innere Uhr macht keine Ferien", "Nicht später, sondern gleich ins Bett", "Mythos oder Fakt: Ausschlafen"],
 li("Später ins Bett, länger schlafen? Bei Kindern oft nicht.", "Kind später ins Bett: Schläft es dann länger? Ein verbreiteter Mythos.",
  ["Viele Eltern hoffen in den Ferien darauf. Bei Kindern klappt das oft nicht: Die innere Uhr weckt sie trotzdem früh.",
   "Die Folge ist dann eher ein müdes, quengeliges Kind am nächsten Tag.",
   "Ähnliche Schlafenszeiten auch in den Ferien machen den Übergang zurück in den Kita-Alltag im Januar leichter."],
  "Merkt ihr nach den Ferien, welche Kinder ihren Rhythmus behalten haben?", "#Kita #Schlaf #Eingewöhnung #FrühkindlicheBildung",
  "Ein Tipp für die Zeit nach Silvester: In den letzten Ferientagen langsam zu den Kita-Zeiten zurückkehren."),
 "Kind später ins Bett")


if __name__ == "__main__":
    import sys
    for k, v in P.items():
        for i, w in enumerate(v["v2"]["keys"]):
            assert w is None or w in v["v2"]["say"][i], (k, w)
        assert len(v["v2"]["say"]) == 8 and len(v["v2"]["items"]) == 3
        assert not any("!" in s for s in v["v2"]["say"]), k  # Sprechregie: kein Ausrufezeichen
        assert "Kita-Wissen" not in " ".join(v["v2"]["say"]), k
        if "--nur-pruefen" in sys.argv:
            print(k, sum(len(s.split()) for s in v["v2"]["say"]), "Wörter |", v["v2"]["bar"][1]); continue
        d = R / k; d.mkdir(parents=True, exist_ok=True)
        v["platforms"] = ["instagram", "facebook", "youtube"]  # YouTube automatisch ab 21.12. (Entscheidung Person 17.12.)
        basis = ["Pädagogik-Wiki", "Kita", "Kleinkind", "Erziehung", "Elterntipps", "Pädagogik", "Erzieherin", "Kindheitspädagogik", "Shorts"]
        tags = list(dict.fromkeys(v["youtube"]["tags"] + basis))  # Person 17.12.: alle wichtigen Tags
        assert sum(len(t) + 1 for t in tags) < 450, k
        v["youtube"] = {**v["youtube"], "tags": tags, "thumbnail": "cover.jpg", "comment": v["first_comment"]}
        spec = {x: y for x, y in v.items() if x not in ("linkedin",)}
        old = d / "spec.json"
        if old.exists():  # bereits gesprochene/angepasste say-Zeilen nicht überschreiben
            spec["v2"]["say"] = json.loads(old.read_text())["v2"]["say"]
        old.write_text(json.dumps(spec, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        cfb = v["caption"] if "Folg uns" in v["caption"] else v["caption"].replace(f"\n\n{KI}", f"\n{FOLG_FB}\n\n{KI}")
        post = {"type": "reel", "publish_at": v["publish_at"], "caption": v["caption"], "caption_facebook": cfb,
                "first_comment": v["first_comment"], "platforms": v["platforms"], "youtube": v["youtube"],
                "approved": False, "video": "video.mp4", "cover": "cover.jpg"}
        (d / "post.json").write_text(json.dumps(post, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print("spec", d.name, v["uhrzeit"])
    print(len(P))
