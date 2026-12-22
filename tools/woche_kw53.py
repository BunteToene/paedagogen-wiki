#!/usr/bin/env python3
"""Sonderpaket Mo 28.12.2026 bis Mo 04.01.2027 (16 Reels, geklonte Stimme, Kinder-Cover, 2 Karussells, 8 Abend-Storys).
Regeln: erfolgsregeln.md im Projektordner. Länge 22 bis 25 s (nie über 26), Sprechtext in woche_kw53_say.json nach Sprechregie:
jeder Satz mit Punkt fällt am Ende, Ankündigungen mit „:“ haben mindestens 4 Wörter, letzter Satz „Folg uns für mehr Kitawissen.“
Aufruf (im Repo-Ordner): python3 tools/woche_kw53.py   -> posts/<id>/spec.json + post.json (approved: false)"""
import json, pathlib
KI = "ℹ️ Mit KI-Unterstützung erstellt."
# YouTube-Hinweis: Fassung der Person vom 18.12.2026
HIN = "Hinweis: Allgemeine Infos, ersetzt keine individuelle Beratung.\nDie Stimme in den Videos basiert auf der echten Stimme unserer Kita-Leitung und wird mit KI erzeugt. Die Texte entstehen mit KI-Unterstützung, unser pädagogisches Team prüft und gibt sie frei."
FOLG_FB = "👉 Folg der Seite für täglich neues Kita-Wissen"
FOLG = "Folg uns für mehr Kita-Wissen!"
FOLG_SAY = "Folg uns für mehr Kitawissen."
LI_ZEIT = {1: "08:30", 2: "16:30"}  # LinkedIn fest (Person 16.12.)
WOCHE = "2026-12-28"  # erster Tag dieses Pakets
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




SAY = json.loads((pathlib.Path(__file__).with_name("woche_kw53_say.json")).read_text(encoding="utf-8"))
SUF = " #shorts #eltern #kita"  # Person 22.12.
FOLG_END = "Folg uns für mehr Kita-Wissen."
TIMES = {}


def r(pid, zeit, slot, acc, such, hook, bar, promise, items, why, endq, keys, cover, kd, z1, nutzen, frage, speichern, schick, tags, fc,
      yt_titel, yt_text, yttags, tt, hv, lit, story=None, teil2=False):
    datum = pid[:10]
    v2 = dict(hook=hook, bar=[bar, ""], promise=promise, items=items, why=why, end=[endq, FOLG_END], say=SAY[pid] + [FOLG_SAY], keys=[None, *keys, None])
    if story: v2["story"] = story
    reel(pid, datum, zeit, slot, acc, v2, cover, kd, cap(z1, nutzen, frage, speichern, schick, tags), fc,
         yt(yt_titel + SUF, yt_text, frage, " ".join(tags.split()[:3]), yttags + ["Elternsein"]), f"{tt} {tags}", hv, li(*lit), such, teil2)


# ================= Mo 28.12. Wiki-Wort
r("2026-12-28-wiki-wort-regression", "13:00", 1, "#00A3C4", "Regression Kind",
 ["Will dein großes Kind wieder Baby sein?", "Wiki-Wort: Regression"], "Regression beim Kind", ["Meist ist es<br>nur eine Phase.", "Das hilft jetzt:"],
 [["Mitspielen, statt zu schimpfen.", "Gelassen"], ["Am Abend extra viel Nähe geben.", "Nähe"], ["Das Großsein trotzdem loben.", "Stärken"]],
 "So tankt es Sicherheit und wächst weiter.", "Kennst du das von deinem Kind?", ["Phase", None, "Mitspielen", "Nähe", "Großsein", "Sicherheit"],
 "Will dein Kind wieder BABY sein?", kid("curly", "#3B2A20", "hell", "shy", top="#F2B84B"),
 "Regression beim Kind: Wenn Große wieder Baby sein wollen",
 "Plötzlich will dein Kind wieder gefüttert werden, spricht in Babysprache oder möchte getragen werden. Fachleute nennen das Regression. Oft steckt eine Veränderung dahinter, zum Beispiel ein Geschwisterchen oder eine aufregende Zeit. Meist ist es nur eine Phase: mitspielen, am Abend extra Nähe geben und das Großsein trotzdem loben.",
 "Kennst du das von deinem Kind? Schreib Ja oder Nein.", "Speichern für die nächste Baby-Phase.", "Schick es an Eltern, die sich gerade wundern.",
 "#regression #kleinkind #geschwister #elternsein #kita",
 "Ein Spiel dafür: Fünf Minuten lang darf dein Kind ganz offiziell Baby sein, mit Decke und Schaukeln. Danach ist es oft von allein wieder groß. 🤍👇",
 "Kind will wieder Baby sein? Regression einfach erklärt",
 "Regression beim Kind: Wenn dein großes Kind wieder Baby sein will.\n\nDas ist meist nur eine Phase. Drei Dinge helfen dabei: mitspielen, statt zu schimpfen, am Abend extra viel Nähe geben und das Großsein trotzdem loben. So tankt es Sicherheit und wächst weiter.",
 ["Regression Kind", "Kind will wieder Baby sein", "Babysprache", "Geschwister Eifersucht", "Wiki-Wort"],
 "Regression beim Kind: Dein Großes will wieder Baby sein? 🤍 Meist nur eine Phase. Drei Dinge helfen. Kennst du das?",
 ["Will dein großes Kind wieder Baby sein?", "Regression: Rückschritt oder Phase?", "Wenn Große plötzlich wieder klein sind", "Nicht schimpfen, sondern mitspielen", "3 Dinge, die in der Baby-Phase helfen"],
 ("Regression beim Kind: Wenn Große wieder klein sein wollen", "Regression beim Kind: Was steckt dahinter, wenn Große wieder Baby sein wollen?",
  ["Ein Kind, das längst selbst isst, will gefüttert werden. Ein anderes spricht plötzlich in Babysprache. Die Entwicklungspsychologie nennt diese Rückkehr zu früherem Verhalten Regression.",
   "Häufig fällt sie mit Veränderungen zusammen, etwa einem Geschwisterkind, einem Umzug oder dem Wechsel in eine neue Gruppe.",
   "Hilfreich sind Nähe, Gelassenheit und Lob für das, was das Kind schon kann. Hält das Verhalten lange an oder macht es euch Sorgen, lohnt ein Gespräch mit Fachleuten."],
  "Bei welchen Übergängen beobachtet ihr das in eurer Gruppe?", "#Kita #Übergänge #FrühkindlicheBildung #Erzieherin",
  "Für Elterngespräche hilft oft ein Satz: Ihr Kind verlernt nichts, es holt sich gerade Sicherheit."),
 story=dict(frage="Will dein großes Kind manchmal wieder Baby sein?", ja="Ja, kenn ich", nein="Nein, gar nicht"))

r("2026-12-28-wiki-wort-parallelspiel", "20:00", 2, "#72B52B", "Parallelspiel",
 ["Spielt dein Kind nur neben anderen?", "Wiki-Wort: Parallelspiel"], "Parallelspiel", ["Nebeneinander<br>ist ganz normal.", "Das steckt dahinter:"],
 [["Es schaut sich viel ab.", "Beobachten"], ["Es übt erst einmal für sich.", "Üben"], ["Das gemeinsame Spiel kommt später.", "Zeit"]],
 "Nebeneinander ist der erste Schritt zum Miteinander.", "Wie alt ist dein Kind?", ["normal", None, "schaut", "übt", "gemeinsame", "Schritt"],
 "Spielt dein Kind nur NEBEN anderen?", kid("pigtails", "#1E1A1A", "mittel", "happy", top="#C94B8F", top2="#A83B76"),
 "Parallelspiel: Warum dein Kind nur neben anderen spielt",
 "Zwei Kinder sitzen in der Sandkiste, jedes mit seiner Schaufel, und reden kaum miteinander. Das heißt Parallelspiel und ist bei Kleinkindern ganz normal. Dein Kind schaut sich viel ab und übt erst einmal für sich. Das gemeinsame Spiel kommt später.",
 "Wie alt ist dein Kind? Schreib die Zahl in die Kommentare.", "Speichern für den nächsten Spielplatz-Besuch.", "Schick es an Eltern, die sich Gedanken machen.",
 "#parallelspiel #kleinkind #spielentwicklung #elternsein #kita",
 "Tipp für Spielbesuch: Lege zwei gleiche Schaufeln oder Autos hin. So können beide dasselbe tun, ohne teilen zu müssen. 🚗🚗👇",
 "Spielt dein Kind nur neben anderen? Parallelspiel erklärt",
 "Parallelspiel: Wenn dein Kind nur neben anderen spielt, ist das ganz normal.\n\nDas steckt meist dahinter: Es schaut sich viel ab, es übt erst einmal für sich, und das gemeinsame Spiel kommt später. Nebeneinander ist der erste Schritt zum Miteinander.",
 ["Parallelspiel", "Kind spielt allein", "Spielentwicklung Kleinkind", "Kind spielt nicht mit anderen", "Wiki-Wort"],
 "Parallelspiel: Dein Kind spielt nur neben anderen? 🧸 Das ist ganz normal. Wie alt ist dein Kind?",
 ["Spielt dein Kind nur neben anderen?", "Parallelspiel einfach erklärt", "Allein in der Sandkiste? Das ist normal", "Nicht allein, sondern nebeneinander", "Der erste Schritt zum Miteinander"],
 ("Parallelspiel: Nebeneinander ist der Anfang vom Miteinander", "Parallelspiel: Warum Kleinkinder so oft nebeneinander statt miteinander spielen.",
  ["Die Soziologin Mildred Parten hat es schon 1932 beschrieben: Kleinkinder spielen gern nah bei anderen, mit ähnlichem Material, aber jedes für sich.",
   "Dabei passiert viel: Sie beobachten, ahmen nach und üben. Gemeinsames Spiel mit Absprachen entwickelt sich nach und nach.",
   "Im Gruppenraum hilft es, beliebtes Material mehrfach anzubieten und genug Platz nebeneinander zu schaffen."],
  "Welches Material habt ihr in der Krippe bewusst doppelt?", "#Kita #Krippe #Spielentwicklung #FrühkindlicheBildung",
  "Quelle zum Weiterlesen: Mildred Parten, Social participation among pre-school children (1932)."),
 story=dict(frage="Spielt dein Kind lieber neben anderen als mit ihnen?", ja="Ja, meistens", nein="Nein, gern zusammen"))

# ================= Di 29.12. Eltern fragen (12:00 = Teil 2 zu Einschlafritual, stärkstes Video der Vorwoche ohne Weihnachtsbezug)
r("2026-12-29-eltern-fragen-einschlafritual-teil-2", "12:00", 1, "#1B2550", "Einschlafritual",
 ["Dein Kind steht immer wieder auf?", "Einschlafritual, Teil 2"], "Einschlafritual · Teil 2", ["Noch ein Schluck,<br>noch ein Kuss.", "Das hilft:"],
 [["Durst und Toilette vorher klären.", "Vorher"], ["Ruhig zurückbringen, ohne viele Worte.", "Ruhig"], ["Ankündigen, wann du noch einmal schaust.", "Verlässlich"]],
 "So weiß dein Kind, dass du da bist.", "Wie oft steht dein Kind auf?", ["Teil", None, "Durst", "zurückbringen", "Ankündigen", "weiß"],
 "Steht dein Kind immer wieder AUF?", kid("short", "#5A3A22", "mittel", "shy", pyjama=True),
 "Einschlafritual Teil 2: Wenn dein Kind immer wieder aufsteht",
 "Das Ritual ist fertig, das Licht ist aus, und zwei Minuten später steht dein Kind wieder in der Tür. Das hilft: Durst und Toilette schon vorher klären, ruhig und ohne viele Worte zurückbringen und ankündigen, wann du noch einmal schaust. Wichtig ist, dass du dann auch wirklich kommst.",
 "Wie oft steht dein Kind abends auf? Schreib eine Zahl.", "Speichern für heute Abend.", "Schick es an müde Eltern.",
 "#einschlafritual #einschlafen #kleinkind #elternsein #kinderschlaf",
 "Ein Satz, der vielen hilft: „Ich schaue in fünf Minuten noch einmal nach dir.“ Und dann wirklich nachschauen. 🌙👇",
 "Kind steht immer wieder auf? Einschlafritual Teil 2",
 "Einschlafritual, Teil 2: Trotz Ritual steht dein Kind immer wieder auf?\n\nDrei Dinge helfen dabei: Durst und Toilette vorher klären, ruhig zurückbringen, ohne viele Worte, und ankündigen, wann du noch einmal schaust. So weiß dein Kind, dass du da bist.",
 ["Einschlafritual Kleinkind", "Kind steht nachts auf", "Kind will nicht schlafen", "Kind bleibt nicht im Bett", "Eltern fragen"],
 "Einschlafritual, Teil 2 🌙 Dein Kind steht immer wieder auf? Drei Dinge helfen. Wie oft ist es bei euch?",
 ["Dein Kind steht immer wieder auf?", "Einschlafritual Teil 2: Und jetzt?", "Noch ein Schluck, noch ein Kuss", "Nicht diskutieren, sondern ruhig zurückbringen", "3 Dinge, wenn dein Kind nicht liegen bleibt"],
 ("Einschlafritual (Teil 2): Wenn das Kind immer wieder aufsteht", "Einschlafritual, Teil 2: Was hilft, wenn Kinder trotz Ritual immer wieder aufstehen?",
  ["Viele Familien kennen es: Alles ist erledigt, und dann kommen Durst, Toilette oder noch ein Kuss.",
   "Hilfreich ist, solche Wünsche fest ins Ritual einzubauen, das Kind ruhig und ohne lange Gespräche zurückzubringen und verlässlich anzukündigen, wann man noch einmal nachschaut.",
   "Das gilt auch für den Mittagsschlaf in der Kita: Wer weiß, dass jemand wiederkommt, kommt leichter zur Ruhe."],
  "Wie gestaltet ihr die Einschlafsituation in eurer Gruppe?", "#Kita #Schlaf #Elternarbeit #FrühkindlicheBildung",
  "Teil 1 mit den Grundlagen zum Einschlafritual findet ihr auf unserer Seite."), teil2=True,
 story=dict(frage="Steht dein Kind abends noch einmal auf?", ja="Ja, ständig", nein="Nein, es schläft"))

r("2026-12-29-eltern-fragen-angst-vor-feuerwerk", "18:00", 2, "#D81F4C", "Kind Angst vor Feuerwerk",
 ["Hat dein Kind Angst vor Feuerwerk?", "Silvester ist laut und grell."], "Angst vor Feuerwerk", ["Die Angst<br>ernst nehmen.", "Drei Dinge helfen:"],
 [["Vorher erklären, was da knallt.", "Vorbereiten"], ["Zusammen drinnen bleiben.", "Nähe"], ["Eine Kuschelhöhle mit Musik bauen.", "Höhle"]],
 "In deiner Nähe wird der Krach kleiner.", "Mag dein Kind Feuerwerk?", ["laut", None, "erklären", "drinnen", "Kuschelhöhle", "Nähe"],
 "Hat dein Kind Angst vor FEUERWERK?", kid("curly", "#1E1A1A", "braun", "worried", top="#7FA7D9", top2="#6A92C6"),
 "Kind hat Angst vor Feuerwerk: Das hilft an Silvester",
 "Silvester ist für kleine Kinder oft vor allem laut und grell. Nimm die Angst ernst und bereite dein Kind vor: vorher erklären, was da knallt, zusammen drinnen bleiben und eine Kuschelhöhle mit leiser Musik bauen. In deiner Nähe wird der Krach kleiner.",
 "Mag dein Kind Feuerwerk? Schreib Ja oder Nein.", "Speichern für Silvester.", "Schick es an Familien mit kleinen Kindern.",
 "#silvester #feuerwerk #kleinkind #elternsein #kita",
 "Tipp für vorher: Spielt das Geräusch mit der Stimme nach, erst leise, dann lauter. Wer den Knall selbst macht, erschrickt oft weniger. 🎆👇",
 "Kind hat Angst vor Feuerwerk? Das hilft an Silvester",
 "Kind hat Angst vor Feuerwerk? Nimm sie ernst. Silvester ist laut und grell.\n\nDrei Dinge helfen dabei: vorher erklären, was da knallt, zusammen drinnen bleiben und eine Kuschelhöhle mit Musik bauen. In deiner Nähe wird der Krach kleiner.",
 ["Kind Angst vor Feuerwerk", "Silvester mit Kleinkind", "Silvester mit Kindern", "Kind Angst Böller", "Eltern fragen"],
 "Kind hat Angst vor Feuerwerk? 🎆 Drei Dinge, die an Silvester helfen. Mag dein Kind Feuerwerk?",
 ["Hat dein Kind Angst vor Feuerwerk?", "Silvester: Wenn es deinem Kind zu laut ist", "Die Angst vor dem Knall ernst nehmen", "Nicht ausreden, sondern da sein", "3 Dinge gegen die Angst an Silvester"],
 ("Kind hat Angst vor Feuerwerk: drei Hilfen für Silvester", "Kind hat Angst vor Feuerwerk: Was Familien an Silvester hilft.",
  ["Lauter Knall, helles Licht, mitten in der Nacht: Für viele kleine Kinder ist das kein Spaß, sondern ein Schreck.",
   "Hilfreich ist, vorher in einfachen Worten zu erklären, was passiert, gemeinsam drinnen zu bleiben und einen geschützten Platz mit leiser Musik einzurichten.",
   "Sätze wie „Das ist doch nicht schlimm“ helfen selten. Besser: „Das war laut. Ich bin bei dir.“"],
  "Wie sprecht ihr nach den Ferien mit den Kindern über Silvester?", "#Kita #Silvester #Emotionen #FrühkindlicheBildung",
  "Idee für den Januar: Im Morgenkreis dürfen die Kinder das Feuerwerk mit Stimme und Händen nachmachen. So verarbeiten sie, was sie erlebt haben."))

# ================= Mi 30.12. 5-Minuten-Idee
r("2026-12-30-5-minuten-idee-silvester-countdown", "13:00", 1, "#F6A620", "Silvester mit Kindern",
 ["Wie feiern Kinder Silvester?", "Ganz ohne Mitternacht."], "Silvester mit Kindern", ["Feiert einfach<br>schon am Abend.", "Drei Ideen:"],
 [["Gemeinsam von zehn herunterzählen.", "Countdown"], ["Mit buntem Saft anstoßen.", "Anstoßen"], ["Mit Töpfen und Löffeln Krach machen.", "Krach"]],
 "Das Fest zählt, nicht die Uhrzeit.", "Um wie viel Uhr feiert ihr?", ["Abend", None, "herunterzählen", "Saft", "Töpfen", "Fest"],
 "Wie feiert dein Kind SILVESTER?", kid("pigtails", "#5A3A22", "hell", "happy", top="#00A3C4", top2="#008CA8"),
 "Silvester mit Kindern: 3 Ideen ohne Mitternacht",
 "Kinder müssen nicht bis zwölf wach bleiben, um Silvester zu feiern. Legt den Jahreswechsel einfach auf den Abend: gemeinsam von zehn herunterzählen, mit buntem Saft anstoßen und mit Töpfen und Löffeln Krach machen. Das Fest zählt, nicht die Uhrzeit.",
 "Um wie viel Uhr feiert ihr mit den Kindern? Schreib die Uhrzeit.", "Speichern für morgen Abend.", "Schick es an Familien, mit denen ihr feiert.",
 "#silvestermitkindern #silvester #spielideen #elternsein #kita",
 "Bonus-Idee: Malt vorher gemeinsam eine große Uhr und dreht die Zeiger zusammen auf zwölf. Dann ist bei euch Mitternacht. 🕛👇",
 "Silvester mit Kindern: 3 Ideen ohne Mitternacht",
 "Silvester mit Kindern klappt auch ohne Mitternacht. Feiert einfach schon am Abend.\n\nDrei Ideen für fünf Minuten: gemeinsam von zehn herunterzählen, mit buntem Saft anstoßen und mit Töpfen und Löffeln Krach machen. Das Fest zählt, nicht die Uhrzeit.",
 ["Silvester mit Kindern", "Silvester mit Kleinkind", "Silvester Ideen Kinder", "Countdown Kinder", "5-Minuten-Idee"],
 "Silvester mit Kindern 🎉 Drei Ideen ganz ohne Mitternacht. Um wie viel Uhr feiert ihr?",
 ["Wie feiern Kinder Silvester?", "Silvester mit Kindern ohne Mitternacht", "Mitternacht ist, wann ihr wollt", "Nicht wach bleiben, sondern früher feiern", "3 Ideen für Silvester mit Kindern"],
 ("Silvester mit Kindern: Feiern, bevor alle müde sind", "Silvester mit Kindern: Es muss nicht Mitternacht sein.",
  ["Kleine Kinder haben noch kein festes Gefühl für Uhrzeiten. Ob der Countdown um zwölf oder um sieben läuft, macht für sie kaum einen Unterschied.",
   "Drei Ideen, die in fünf Minuten gehen: gemeinsam von zehn herunterzählen, mit buntem Saft anstoßen, mit Töpfen und Löffeln Krach machen.",
   "So erleben Kinder das Fest wach und mit Freude."],
  "Holt ihr Silvester nach den Ferien in der Kita noch einmal nach?", "#Kita #Silvester #Rituale #FrühkindlicheBildung",
  "Im Januar geht das auch im Morgenkreis: ein kleiner Countdown als Start ins neue Kitajahr."),
 story=dict(frage="Feiert dein Kind Silvester schon am frühen Abend?", ja="Ja, vor acht", nein="Nein, später"))

r("2026-12-30-5-minuten-idee-aufraeumen", "20:00", 2, "#00A3C4", "Kind räumt nicht auf",
 ["Dein Kind räumt nicht auf?", "Mach ein Spiel daraus."], "Aufräumen mit Kindern", ["Fünf Minuten,<br>kein Streit.", "Drei Ideen:"],
 [["Alles Rote einsammeln.", "Farben"], ["Ein Lied lang aufräumen.", "Lied"], ["Die Autos in die Garage fahren.", "Garage"]],
 "Kleine Aufgaben sind für Kinder leichter.", "Was bleibt bei euch immer liegen?", ["fünf", None, "Rote", "Lied", "Garage", "Aufgaben"],
 "Will dein Kind nicht AUFRÄUMEN?", kid("short", "#8A3B1E", "hell", "shy", top="#72B52B", top2="#5E9A22"),
 "Kind räumt nicht auf? 3 Spiele, die nur fünf Minuten dauern",
 "„Räum dein Zimmer auf“ ist für kleine Kinder ein riesiger Berg. Leichter geht es als Spiel: erst alles Rote einsammeln, ein Lied lang aufräumen oder die Autos in die Garage fahren. Kleine Aufgaben sind für Kinder leichter.",
 "Was bleibt bei euch immer liegen? Ein Wort reicht.", "Speichern für morgen.", "Schick es an Eltern mit vollem Kinderzimmer.",
 "#aufräumen #kinderzimmer #kleinkind #elternsein #kita",
 "Hilft vielen Kindern: ein Foto vom aufgeräumten Regal an die Wand kleben. Dann sieht es, wo alles hingehört. 📷👇",
 "Kind räumt nicht auf? 3 Aufräumspiele für 5 Minuten",
 "Kind räumt nicht auf? Mach ein Spiel daraus. Das dauert nur fünf Minuten.\n\nDrei Ideen zum Ausprobieren: alles Rote einsammeln, ein Lied lang aufräumen und die Autos in die Garage fahren. Kleine Aufgaben sind für Kinder leichter.",
 ["Kind räumt nicht auf", "Aufräumen mit Kindern", "Aufräumspiel", "Kinderzimmer aufräumen", "5-Minuten-Idee"],
 "Kind räumt nicht auf? 🧸 Drei Aufräumspiele für fünf Minuten. Was bleibt bei euch immer liegen?",
 ["Dein Kind räumt nicht auf?", "Aufräumen ohne Streit", "So räumt dein Kind mit auf ohne Meckern", "Nicht schimpfen, sondern spielen", "3 Aufräumspiele für fünf Minuten"],
 ("Kind räumt nicht auf: drei Spiele statt Ermahnungen", "Kind räumt nicht auf: Oft ist die Aufgabe einfach zu groß.",
  ["„Räumt bitte auf“ sagt einem Kleinkind nicht, womit es anfangen soll. Kleine, klare Aufträge helfen mehr.",
   "Drei Ideen: erst alles Rote einsammeln, ein Lied lang aufräumen, die Autos in ihre Garage fahren.",
   "Wenn Erwachsene mitmachen und das Ende klar ist, wird aus der Pflicht ein gemeinsamer Abschluss."],
  "Welches Aufräumlied läuft in eurer Gruppe?", "#Kita #Alltag #Partizipation #Erzieherin",
  "Praxis-Tipp: Immer dasselbe Lied zum Aufräumen. Nach kurzer Zeit reichen die ersten Töne als Startsignal."))

# ================= Do 31.12. Wiki-Wort (Silvester)
r("2026-12-31-wiki-wort-zeitgefuehl", "12:00", 1, "#C94B8F", "Zeitgefühl Kinder",
 ["Fragt dein Kind ständig: Wie lange noch?", "Wiki-Wort: Zeitgefühl"], "Zeitgefühl bei Kindern", ["Zeitgefühl<br>wächst erst.", "Das hilft:"],
 [["Zeit mit dem Tagesablauf erklären.", "Tagesablauf"], ["Eine Sanduhr aufstellen.", "Sehen"], ["Die Nächte gemeinsam zählen.", "Zählen"]],
 "So wird Warten für dein Kind greifbar.", "Wie oft hörst du: Wie lange noch?", ["entwickelt", None, "Tagesablauf", "Sanduhr", "Nächte", "Warten"],
 "Fragt dein Kind: Wie LANGE noch?", kid("curly", "#5C3A21", "dunkel", "happy", top="#F2B84B"),
 "Zeitgefühl bei Kindern: Warum dein Kind ständig „Wie lange noch?“ fragt",
 "Wie lange ist es noch bis Mitternacht? Für kleine Kinder sind Minuten und Stunden kaum vorstellbar, das Zeitgefühl entwickelt sich erst. Das hilft: Zeit mit dem Tagesablauf erklären („nach dem Abendessen“), eine Sanduhr aufstellen und die Nächte gemeinsam zählen.",
 "Wie oft hörst du heute „Wie lange noch?“? Schreib eine Zahl.", "Speichern für die nächste lange Autofahrt.", "Schick es an Eltern, die das heute auch hören.",
 "#zeitgefühl #kleinkind #silvester #elternsein #kita",
 "Statt „noch zwei Stunden“ klappt oft besser: „Erst essen wir, dann baden wir, dann zählen wir herunter.“ ⏳👇",
 "Wie lange noch? Zeitgefühl bei Kindern erklärt",
 "Zeitgefühl bei Kindern: Wenn dein Kind ständig fragt, wie lange noch, fehlt das Zeitgefühl. Das entwickelt sich erst.\n\nDrei Dinge helfen dabei: Zeit mit dem Tagesablauf erklären, eine Sanduhr aufstellen und die Nächte gemeinsam zählen. So wird Warten für dein Kind greifbar.",
 ["Zeitgefühl Kinder", "Wie lange noch", "Kind Zeit erklären", "Sanduhr Kinder", "Wiki-Wort"],
 "Zeitgefühl bei Kindern ⏳ Wie lange noch? Drei Dinge machen Warten greifbar. Wie oft hörst du das heute?",
 ["Fragt dein Kind ständig: Wie lange noch?", "Zeitgefühl einfach erklärt", "Warum zwei Stunden für Kinder ewig sind", "Nicht ungeduldig, sondern ohne Uhr im Kopf", "3 Dinge, die Warten leichter machen"],
 ("Zeitgefühl bei Kindern: Warum „gleich“ nicht hilft", "Zeitgefühl bei Kindern: Warum „Wie lange noch?“ keine Ungeduld ist.",
  ["Kleine Kinder orientieren sich an Abläufen, nicht an der Uhr. „In einer Stunde“ sagt ihnen wenig, „nach dem Mittagessen“ sehr viel.",
   "Hilfreich sind sichtbare Zeit, etwa eine Sanduhr, ein Tagesplan mit Bildern oder das gemeinsame Zählen der Nächte bis zu einem Ereignis.",
   "So wird aus unklarem Warten etwas, das Kinder verstehen und aushalten können."],
  "Wie macht ihr den Tagesablauf für Kinder sichtbar?", "#Kita #Tagesablauf #FrühkindlicheBildung #Erzieherin",
  "Ein Tagesplan mit Bildkarten auf Augenhöhe der Kinder hilft auch Kindern, die gerade erst Deutsch lernen."),
 story=dict(frage="Hast du heute schon „Wie lange noch?“ gehört?", ja="Ja, sehr oft", nein="Nein, noch nicht"))

r("2026-12-31-wiki-wort-reizueberflutung", "18:00", 2, "#72B52B", "Reizüberflutung Kind",
 ["Wird deinem Kind alles zu viel?", "Wiki-Wort: Reizüberflutung"], "Reizüberflutung beim Kind", ["Laut, hell,<br>viele Menschen.", "Das hilft sofort:"],
 [["In einen ruhigen Raum gehen.", "Rausgehen"], ["Wenig reden und Nähe anbieten.", "Nähe"], ["Früh genug Pausen einplanen.", "Pausen"]],
 "Dein Kind braucht jetzt Ruhe, keine Strafe.", "Wo wird es deinem Kind schnell zu viel?", ["Silvester", None, "ruhigen", "Nähe", "Pausen", "Ruhe"],
 "Wird deinem Kind alles zu VIEL?", kid("short", "#3B2A20", "hell", "worried", top="#C94B8F", top2="#A83B76"),
 "Reizüberflutung beim Kind: Wenn alles zu viel wird",
 "Musik, Lichter, viele Menschen, später Abend: Manche Kinder weinen dann, andere werden ganz wild. Oft ist das Reizüberflutung. Das hilft: in einen ruhigen Raum gehen, wenig reden und Nähe anbieten und beim nächsten Fest früh genug Pausen einplanen. Dein Kind braucht dann Ruhe, keine Strafe.",
 "Wo wird es deinem Kind schnell zu viel? Ein Wort reicht.", "Speichern für das nächste Familienfest.", "Schick es an alle, die heute mit Kindern feiern.",
 "#reizüberflutung #silvester #kleinkind #elternsein #kita",
 "Vor dem Fest verabreden: Wo ist unser ruhiger Platz? Dann weiß dein Kind schon, wohin ihr geht, wenn es zu laut wird. 🤍👇",
 "Reizüberflutung beim Kind: Das hilft, wenn alles zu viel wird",
 "Reizüberflutung beim Kind: Wenn deinem Kind alles zu viel wird. Das kennen viele von Silvester.\n\nDrei Dinge helfen dabei: in einen ruhigen Raum gehen, wenig reden und Nähe anbieten und früh genug Pausen einplanen. Dein Kind braucht jetzt Ruhe, keine Strafe.",
 ["Reizüberflutung Kind", "Kind überreizt", "Kind weint bei Feier", "Silvester mit Kleinkind", "Wiki-Wort"],
 "Reizüberflutung beim Kind 🤍 Wenn an Silvester alles zu viel wird: Drei Dinge helfen. Wo passiert das bei euch?",
 ["Wird deinem Kind alles zu viel?", "Reizüberflutung einfach erklärt", "Erst wild, dann Tränen", "Nicht frech, sondern überreizt", "3 Dinge, wenn es deinem Kind zu viel wird"],
 ("Reizüberflutung beim Kind: Ruhe hilft mehr als Regeln", "Reizüberflutung beim Kind: Wenn Lautstärke, Licht und Menschen zu viel werden.",
  ["Manche Kinder weinen, andere werden laut und wild, wieder andere ziehen sich zurück. Von außen sieht das schnell nach schlechtem Benehmen aus.",
   "Was hilft: einen ruhigen Ort aufsuchen, wenig sprechen, Nähe anbieten und Pausen schon vorher einplanen.",
   "Auch im Gruppenalltag lohnt der Blick auf Lautstärke und Rückzugsorte, besonders an Festen und in der Abholzeit."],
  "Welchen Rückzugsort nutzen die Kinder bei euch am liebsten?", "#Kita #Reizüberflutung #Raumgestaltung #FrühkindlicheBildung",
  "Kommt so etwas sehr häufig vor und belastet das Kind, ist ein Gespräch mit der Kinderarztpraxis oder einer Beratungsstelle ein guter Weg."))

# ================= Fr 01.01. Alltags-Tipp + Freitagsfrage (Neujahr)
r("2027-01-01-alltags-tipp-gute-vorsaetze", "13:00", 1, "#F6A620", "Gute Vorsätze Eltern",
 ["Brauchen Eltern gute Vorsätze?", "Einer reicht völlig."], "Gute Vorsätze für Eltern", ["Klein anfangen<br>reicht.", "Drei Vorschläge:"],
 [["Jeden Tag zehn Minuten nur spielen.", "Spielzeit"], ["Beim Essen bleibt das Handy weg.", "Am Tisch"], ["Abends das Schönste vom Tag erzählen.", "Am Abend"]],
 "Kleine Vorsätze halten oft länger.", "Welcher passt zu euch?<br>1, 2 oder 3", ["Einer", None, "spielen", "Handy", "Schönste", "länger"],
 "Brauchen Eltern einen VORSATZ?", kid("curly", "#1E1A1A", "mittel", "happy", top="#00A3C4", top2="#008CA8"),
 "Gute Vorsätze für Eltern: Einer reicht völlig",
 "Neues Jahr, lange Liste? Für den Familienalltag reicht ein kleiner Vorsatz. Drei Vorschläge: jeden Tag zehn Minuten nur spielen, beim Essen bleibt das Handy weg oder abends das Schönste vom Tag erzählen. Such dir einen aus, kleine Vorsätze halten oft länger.",
 "Welcher passt zu euch? Schreib 1, 2 oder 3.", "Speichern, damit der Vorsatz im Februar noch da ist.", "Schick es an den anderen Elternteil.",
 "#gutevorsätze #neujahr #elternsein #familienalltag #kita",
 "Frag dein Kind doch selbst: Was wollen wir dieses Jahr öfter zusammen machen? Die Antworten sind meist überraschend einfach. 🌟👇",
 "Gute Vorsätze für Eltern: Einer reicht völlig",
 "Gute Vorsätze für Eltern müssen nicht groß sein. Einer reicht völlig.\n\nDrei Vorschläge zum Aussuchen: jeden Tag zehn Minuten nur spielen, beim Essen bleibt das Handy weg und abends das Schönste vom Tag erzählen. Kleine Vorsätze halten oft länger.",
 ["Gute Vorsätze Eltern", "Vorsätze Familie", "Neujahr mit Kindern", "Zeit mit Kindern", "Alltags-Tipp"],
 "Gute Vorsätze für Eltern 🌟 Einer reicht völlig. Welcher passt zu euch? Schreib 1, 2 oder 3!",
 ["Brauchen Eltern gute Vorsätze?", "Ein Vorsatz reicht völlig", "Der Vorsatz, den sich dein Kind wünscht", "Nicht zehn Vorsätze, sondern einer", "3 kleine Vorsätze für Familien"],
 ("Gute Vorsätze für Eltern: klein, konkret, machbar", "Gute Vorsätze für Eltern: Einer reicht völlig.",
  ["Große Pläne scheitern im Familienalltag oft schon in der zweiten Januarwoche. Kleine, feste Gewohnheiten haben bessere Chancen.",
   "Drei Vorschläge: jeden Tag zehn Minuten nur spielen, beim Essen bleibt das Handy weg, abends das Schönste vom Tag erzählen.",
   "Das funktioniert auch im Team: ein gemeinsamer kleiner Vorsatz für die Gruppe statt einer langen Liste."],
  "Welchen einen Vorsatz nehmt ihr euch als Team vor?", "#Kita #Familie #Teamarbeit #FrühkindlicheBildung",
  "Wir wünschen allen Teams und Familien ein gutes neues Jahr."),
 story=dict(frage_a="Was ist euer Vorsatz für 2027?"))

r("2027-01-01-freitagsfrage-mitternacht", "20:00", 2, "#C94B8F", "Kinder an Silvester aufbleiben",
 ["Durfte dein Kind bis Mitternacht wach bleiben?", "Unsere Freitagsfrage"], "Kinder an Silvester aufbleiben", ["Jede Familie<br>macht es anders.", "Zur Auswahl:"],
 [["Ja, es war bis Mitternacht wach.", "Wach"], ["Nein, es ging normal ins Bett.", "Im Bett"], ["Wir haben es kurz geweckt.", "Geweckt"]],
 "Richtig ist, was zu eurem Kind passt.", "Und bei euch?<br>Schreib 1, 2 oder 3.", ["Freitagsfrage", None, "wach", "normal", "geweckt", "passt"],
 "Durfte dein Kind bis MITTERNACHT aufbleiben?", kid("pigtails", "#3B2A20", "braun", "happy", pyjama=True),
 "Kinder an Silvester aufbleiben lassen: Wie war es bei euch?",
 "Unsere Freitagsfrage: Durfte dein Kind bis Mitternacht wach bleiben? 1 = ja, es war bis Mitternacht wach. 2 = nein, es ging normal ins Bett. 3 = wir haben es kurz geweckt. Richtig ist, was zu eurem Kind passt.",
 "Und bei euch? Schreib 1, 2 oder 3.", "Speichern für das nächste Silvester.", "Schick es an Familien, mit denen ihr gefeiert habt.",
 "#freitagsfrage #silvester #kinderschlaf #elternsein #kita",
 "Und wie war der Morgen danach? 😴 Schreib uns, um wie viel Uhr dein Kind heute wach war. 👇",
 "Durfte dein Kind an Silvester bis Mitternacht aufbleiben?",
 "Kinder an Silvester aufbleiben lassen oder nicht? Das ist unsere Freitagsfrage.\n\n1 = ja, es war bis Mitternacht wach. 2 = nein, es ging normal ins Bett. 3 = wir haben es kurz geweckt. Richtig ist, was zu eurem Kind passt.",
 ["Kinder Silvester aufbleiben", "Silvester mit Kindern", "Kind Mitternacht wecken", "Silvester Kleinkind schlafen", "Freitagsfrage"],
 "Kinder an Silvester aufbleiben lassen? 🎆 Wie war es bei euch? Schreib 1, 2 oder 3!",
 ["Durfte dein Kind bis Mitternacht wach bleiben?", "Silvester: wach, im Bett oder geweckt?", "Habt ihr euer Kind geweckt?", "Nicht richtig oder falsch, sondern eure Entscheidung", "Freitagsfrage: Mitternacht mit Kind"],
 ("Freitagsfrage: Kinder an Silvester aufbleiben lassen?", "Freitagsfrage: Dürfen Kinder an Silvester bis Mitternacht aufbleiben?",
  ["Option 1: Ja, das Kind war bis Mitternacht wach. Option 2: Nein, es ging normal ins Bett. Option 3: Es wurde kurz geweckt.",
   "Ein allgemeines Richtig gibt es nicht. Manche Kinder genießen den langen Abend, andere sind am nächsten Tag völlig aus dem Takt.",
   "In den Tagen danach hilft es, langsam zu den gewohnten Zeiten zurückzukehren, bevor die Kita wieder beginnt."],
  "Wie war es bei euch? 1, 2 oder 3?", "#Kita #Silvester #Familie #FrühkindlicheBildung",
  "Danke fürs Mitmachen bei unseren Freitagsfragen, auch im neuen Jahr."),
 story=dict(frage="War dein Kind um Mitternacht wach?", ja="Ja, war es", nein="Nein, es schlief"))

# ================= Sa 02.01. Musik-Idee
r("2027-01-02-musik-idee-stopptanz", "09:00", 1, "#72B52B", "Stopptanz",
 ["Dein Kind kann nicht stillsitzen?", "Spielt Stopptanz."], "Stopptanz mit Kindern", ["Ihr braucht nur<br>etwas Musik.", "So geht das Spiel:"],
 [["Musik an, alle tanzen.", "Tanzen"], ["Musik aus, alle stehen still.", "Stopp"], ["Dann stoppt dein Kind die Musik.", "Wechsel"]],
 "So übt es, sich zu bremsen.", "Zu welchem Lied tanzt ihr?", ["Musik", None, "tanzen", "still", "stoppt", "bremsen"],
 "Kann dein Kind nicht STILLSITZEN?", kid("short", "#1E1A1A", "dunkel", "happy", top="#F2B84B"),
 "Stopptanz mit Kindern: So lernt dein Kind, sich zu bremsen",
 "Regen draußen, zu viel Energie drinnen? Stopptanz braucht nur etwas Musik: Musik an, alle tanzen. Musik aus, alle stehen still. Danach darf dein Kind die Musik stoppen. Ganz nebenbei übt es, sich selbst zu bremsen.",
 "Zu welchem Lied tanzt ihr? Schreib den Titel.", "Speichern für den nächsten Regentag.", "Schick es an Eltern mit kleinen Wirbelwinden.",
 "#stopptanz #musikmitkindern #bewegungsspiele #elternsein #kita",
 "Variante für Fortgeschrittene: Beim Stopp ein Tier nachmachen, zum Beispiel einen Flamingo auf einem Bein. 🦩👇",
 "Kind kann nicht stillsitzen? Spielt Stopptanz",
 "Stopptanz: Wenn dein Kind nicht stillsitzen kann, braucht ihr nur etwas Musik.\n\nSo einfach geht das Spiel: Musik an, alle tanzen. Musik aus, alle stehen still. Dann stoppt dein Kind die Musik. So übt es, sich zu bremsen.",
 ["Stopptanz", "Stopptanz Kinder", "Kind kann nicht stillsitzen", "Bewegungsspiele drinnen", "Musik-Idee"],
 "Stopptanz 🎵 Dein Kind kann nicht stillsitzen? Dieses Spiel hilft. Zu welchem Lied tanzt ihr?",
 ["Dein Kind kann nicht stillsitzen?", "Stopptanz: mehr als ein Spiel", "Tanzen, um still zu werden", "Nicht stillsitzen, sondern tanzen", "Ein Spiel gegen zu viel Energie"],
 ("Stopptanz: Selbstregulation mit Musik üben", "Stopptanz: Ein altes Spiel, das Kindern viel abverlangt.",
  ["Bei Musik tanzen, bei Stille sofort stehen bleiben: Dafür müssen Kinder genau hinhören, eine Bewegung stoppen und den Impuls zum Weitertanzen zurückhalten.",
   "Das sind Bausteine der Selbstregulation, geübt mit viel Spaß und ohne Material.",
   "Wenn die Kinder selbst die Musik stoppen dürfen, kommt das Führen und Folgen dazu."],
  "Welche Varianten spielt ihr in eurer Gruppe?", "#Kita #MusikalischeBildung #Selbstregulation #Erzieherin",
  "Ohne Musikbox geht es auch: eine Trommel oder euer eigenes Singen reicht völlig."))

r("2027-01-02-musik-idee-alle-meine-entchen", "18:00", 2, "#F6A620", "Alle meine Entchen",
 ["Singst du mit deinem Kind zu tief?", "Kinderstimmen klingen höher."], "Alle meine Entchen", ["Kinderstimmen<br>klingen höher.", "Das hilft:"],
 [["Etwas höher anfangen als gewohnt.", "Höher"], ["Ganz leise und leicht singen.", "Leicht"], ["Dein Kind darf den Ton vorgeben.", "Kind zuerst"]],
 "So kann dein Kind leichter mitsingen.", "Welches Lied singt ihr am liebsten?", ["höher", None, "höher", "leise", "Ton", "leichter"],
 "Singst du für dein Kind zu TIEF?", kid("pigtails", "#3B2A20", "hell", "happy", top="#C94B8F", top2="#A83B76"),
 "Alle meine Entchen: Singst du mit deinem Kind zu tief?",
 "Viele Erwachsene stimmen Kinderlieder so an, wie es für sie selbst bequem ist. Für Kinder ist das oft zu tief, denn ihre Stimmen klingen höher. Das hilft: etwas höher anfangen als gewohnt, ganz leise und leicht singen und dein Kind den Ton vorgeben lassen. Perfekt muss es nicht klingen.",
 "Welches Lied singt ihr am liebsten? Schreib den Titel.", "Speichern für die nächste Singrunde.", "Schick es an alle, die mit Kindern singen.",
 "#allemeineentchen #kinderlieder #singenmitkindern #elternsein #kita",
 "So findest du den Ton: Lass dein Kind anfangen und steig einfach auf seiner Höhe mit ein. 🦆👇",
 "Alle meine Entchen: Singst du mit deinem Kind zu tief?",
 "Alle meine Entchen: Viele Eltern singen das Lied zu tief. Kinderstimmen klingen höher.\n\nDrei Dinge helfen dabei: etwas höher anfangen als gewohnt, ganz leise und leicht singen, und dein Kind darf den Ton vorgeben. So kann dein Kind leichter mitsingen.",
 ["Alle meine Entchen", "Kinderlieder singen", "Singen mit Kindern", "Kinderlied Tonhöhe", "Musik-Idee"],
 "Alle meine Entchen 🦆 Singst du mit deinem Kind zu tief? Drei Dinge helfen. Welches Lied singt ihr am liebsten?",
 ["Singst du mit deinem Kind zu tief?", "Alle meine Entchen: Viele singen zu tief", "Warum dein Kind nicht mitsingt", "Nicht lauter, sondern höher singen", "3 Dinge fürs Singen mit Kindern"],
 ("Alle meine Entchen: In welcher Höhe singt ihr mit Kindern?", "Alle meine Entchen: Erwachsene stimmen Kinderlieder oft zu tief an.",
  ["Die Carusos-Richtlinien des Deutschen Chorverbands nennen für Drei- bis Sechsjährige einen Tonraum etwa von d1 bis f2. Viele Erwachsene beginnen deutlich darunter.",
   "Was hilft: etwas höher anstimmen, leicht statt laut singen und Kinder den Anfangston vorgeben lassen.",
   "Es geht nicht um perfekten Gesang. In einer passenden Höhe können Kinder leichter mitsingen."],
  "Stimmt ihr Lieder frei an oder mit einem Instrument?", "#Kita #MusikalischeBildung #Singen #FrühkindlicheBildung",
  "Praxis-Tipp: Ein Glockenspiel im Gruppenraum reicht, um den ersten Ton zu finden."))

# ================= So 03.01. Mythos oder Fakt
r("2027-01-03-mythos-weinen-nach-ferien", "09:00", 1, "#D81F4C", "Kita nach den Ferien",
 ["Weint dein Kind morgen in der Kita?", "Rückschritt? Mythos oder Fakt?"], "Kita nach den Ferien", ["Weinen heißt nicht<br>Rückschritt.", "Der Check:"],
 [["Nach einer Pause ist das oft normal.", "Fakt"], ["Ein kurzer, klarer Abschied hilft.", "Tipp"], ["Heute Abend schon davon erzählen.", "Tipp"]],
 "Meist wird es nach ein paar Tagen leichter.", "Freut sich dein Kind auf die Kita?", ["Mythos", None, "Pause", "Abschied", "Abend", "leichter"],
 "Weint dein Kind nach den FERIEN?", kid("short", "#D9A441", "hell", "worried", top="#72B52B", top2="#5E9A22"),
 "Kita nach den Ferien: Dein Kind weint wieder? Mythos oder Fakt",
 "Viele denken, Weinen nach den Ferien ist ein Rückschritt. Meist stimmt das nicht: Nach einer langen Pause muss sich dein Kind erst wieder umstellen. Ein kurzer, klarer Abschied hilft, und heute Abend kannst du schon von morgen erzählen. Meist wird es nach ein paar Tagen leichter.",
 "Freut sich dein Kind auf die Kita? Schreib Ja oder Nein.", "Speichern für morgen früh.", "Schick es an Eltern aus eurer Kita-Gruppe.",
 "#kitanachdenferien #kitastart #abschied #mythosoderfakt #elternsein",
 "Für heute Abend: Packt den Rucksack zusammen und überlegt, wen dein Kind morgen als Erstes sehen möchte. 🎒👇",
 "Kita nach den Ferien: Kind weint wieder? Mythos-Check",
 "Kita nach den Ferien: Viele denken, Weinen ist ein Rückschritt. Mythos oder Fakt?\n\nHier kommt der Check: Nach einer Pause ist das oft normal. Ein kurzer, klarer Abschied hilft. Und heute Abend schon davon erzählen. Meist wird es nach ein paar Tagen leichter.",
 ["Kita nach den Ferien", "Kind weint in der Kita", "Kitastart Januar", "Abschied Kita", "Mythos oder Fakt"],
 "Kita nach den Ferien 🎒 Dein Kind weint wieder? Rückschritt: Mythos oder Fakt? Freut sich dein Kind auf morgen?",
 ["Weint dein Kind morgen in der Kita?", "Weinen nach den Ferien: Rückschritt?", "Der erste Kitatag nach den Ferien", "Nicht Rückschritt, sondern Umstellung", "Mythos oder Fakt: Kitastart nach den Ferien"],
 ("Kita nach den Ferien: Weinen ist meist kein Rückschritt", "Kita nach den Ferien: Warum manche Kinder beim Abschied wieder weinen.",
  ["Zwei Wochen zu Hause sind für kleine Kinder eine lange Zeit. Der Wechsel zurück in Gruppe und Tagesablauf kostet Kraft.",
   "Hilfreich sind ein kurzer, klarer Abschied, vertraute Abläufe in den ersten Tagen und Eltern, die schon am Vorabend vom Kitatag erzählen.",
   "Meist wird es nach wenigen Tagen leichter. Bleibt der Abschied über längere Zeit schwer, setzt euch mit den Eltern zusammen."],
  "Wie macht ihr den ersten Tag nach den Ferien leichter?", "#Kita #Eingewöhnung #Übergänge #FrühkindlicheBildung",
  "Idee für morgen: Den ersten Morgenkreis bewusst genauso gestalten wie vor den Ferien. Vertrautes hilft beim Ankommen."),
 story=dict(frage="Freut sich dein Kind morgen auf die Kita?", ja="Ja, sehr", nein="Nein, eher nicht"))

r("2027-01-03-mythos-trocken-mit-drei", "20:00", 2, "#00A3C4", "Trocken werden",
 ["Muss dein Kind mit 3 trocken sein?", "Mythos oder Fakt?"], "Trocken werden", ["Der Druck<br>ist oft groß.", "Der Check:"],
 [["Ein festes Alter gibt es nicht.", "Mythos"], ["Der Körper muss dafür reif sein.", "Fakt"], ["Druck hilft dabei meist nicht.", "Fakt"]],
 "Jedes Kind hat sein eigenes Tempo.", "Fühlst du dabei Druck von außen?", ["Mythos", None, "Alter", "reif", "Druck", "Tempo"],
 "Muss dein Kind mit 3 TROCKEN sein?", kid("curly", "#8A3B1E", "hell", "shy", top="#F2B84B"),
 "Trocken werden: Muss dein Kind das mit drei Jahren können?",
 "Mythos. Ein festes Alter gibt es nicht. Viele Kinder beginnen im dritten Lebensjahr mit Töpfchen oder Toilette, manche mit zwei, andere erst mit vier. Der Körper muss dafür reif sein, und Druck hilft dabei meist nicht. Jedes Kind hat sein eigenes Tempo.",
 "Fühlst du dabei Druck von außen? Schreib Ja oder Nein.", "Speichern für den nächsten gut gemeinten Rat.", "Schick es an Eltern, die sich Sorgen machen.",
 "#trockenwerden #windelfrei #kleinkind #mythosoderfakt #elternsein",
 "Hilft im Alltag: Kleidung, die dein Kind allein herunterziehen kann, und kein Schimpfen, wenn etwas danebengeht. Bei Sorgen ist die Kinderarztpraxis der richtige Ort. 🤍👇",
 "Trocken werden: Muss dein Kind das mit 3 können?",
 "Trocken werden: Viele denken, mit drei Jahren muss jedes Kind trocken sein. Mythos oder Fakt?\n\nHier kommt der Check: Ein festes Alter gibt es nicht. Der Körper muss dafür reif sein. Druck hilft dabei meist nicht. Jedes Kind hat sein eigenes Tempo.",
 ["Trocken werden", "Kind trocken mit 3", "Töpfchentraining", "Windel abgewöhnen", "Mythos oder Fakt"],
 "Trocken werden: Muss dein Kind das mit 3 können? 🚽 Mythos oder Fakt? Fühlst du dabei Druck?",
 ["Muss dein Kind mit 3 trocken sein?", "Trocken mit drei: Mythos oder Fakt?", "Warum Druck beim Trockenwerden nicht hilft", "Nicht das Alter zählt, sondern die Reife", "Mythos oder Fakt: Mit drei ohne Windel"],
 ("Trocken werden: Ein festes Alter gibt es nicht", "Trocken werden mit drei Jahren: Mythos oder Fakt?",
  ["Mythos. Laut gesundheitsinformation.de beginnen die meisten Kinder im Laufe des dritten Lebensjahrs, das Töpfchen zu benutzen. Manche lernen es mit zwei Jahren, andere erst mit vier.",
   "Voraussetzung ist die körperliche Reife. Druck kann den Prozess sogar verzögern.",
   "Für Kitas heißt das: Kind beobachten, Selbstständigkeit ermöglichen, eng mit den Eltern abstimmen und Missgeschicke ohne große Worte begleiten."],
  "Wie begleitet ihr das Trockenwerden gemeinsam mit den Eltern?", "#Kita #Krippe #Elternarbeit #FrühkindlicheBildung",
  "Quelle: gesundheitsinformation.de, Trocken- und Sauberwerden. Bei Sorgen ist die Kinderarztpraxis der richtige Ansprechpartner."))

# ================= Mo 04.01. Wiki-Wort
r("2027-01-04-wiki-wort-flow", "12:00", 1, "#C94B8F", "Kind trödelt",
 ["Trödelt dein Kind jeden Morgen?", "Wiki-Wort: Flow"], "Kind trödelt morgens", ["Es ist gerade<br>ganz vertieft.", "Drei Dinge helfen:"],
 [["Zehn Minuten früher anfangen.", "Zeit"], ["Hingehen, statt zu rufen.", "Nähe"], ["Das Spiel kurz beenden lassen.", "Abschluss"]],
 "Dein Kind trödelt selten mit Absicht.", "Wobei trödelt dein Kind am meisten?", ["vertieft", None, "früher", "Hingehen", "Spiel", "Absicht"],
 "Trödelt dein Kind jeden MORGEN?", kid("pigtails", "#1E1A1A", "braun", "happy", top="#7FA7D9", top2="#6A92C6"),
 "Kind trödelt morgens? Oft steckt es im Flow",
 "Du rufst zum dritten Mal, und dein Kind sitzt immer noch bei den Bausteinen. Das ist selten Absicht. Oft ist es so vertieft, dass es dich kaum hört. Fachleute nennen das Flow. Das hilft: zehn Minuten früher anfangen, hingehen, statt zu rufen, und das Spiel kurz beenden lassen.",
 "Wobei trödelt dein Kind am meisten? Ein Wort reicht.", "Speichern für morgen früh.", "Schick es an Eltern, die morgens auch spät dran sind.",
 "#trödeln #kindtrödelt #flow #kitaalltag #elternsein",
 "Satz zum Ausprobieren: „Noch drei Steine, dann ziehen wir die Schuhe an.“ So hat das Spiel ein Ende, das dein Kind selbst schafft. 🧱👇",
 "Kind trödelt morgens? Das steckt oft dahinter",
 "Kind trödelt morgens? Oft ist es im Flow, also ganz vertieft.\n\nDrei Dinge helfen dabei: zehn Minuten früher anfangen, hingehen, statt zu rufen, und das Spiel kurz beenden lassen. Dein Kind trödelt selten mit Absicht.",
 ["Kind trödelt morgens", "Kind trödelt beim Anziehen", "Morgenroutine mit Kind", "Flow Kinder", "Wiki-Wort"],
 "Kind trödelt morgens? 🧱 Oft steckt es im Flow. Drei Dinge helfen. Wobei trödelt dein Kind am meisten?",
 ["Trödelt dein Kind jeden Morgen?", "Warum dein Kind dich nicht hört", "Trödeln ist selten Absicht", "Nicht trotzig, sondern vertieft", "3 Dinge gegen den Morgenstress"],
 ("Kind trödelt? Oft ist es Vertiefung, keine Absicht", "Kind trödelt: Was von außen nach Langsamkeit aussieht, ist oft Flow.",
  ["Der Psychologe Mihály Csíkszentmihályi hat mit Flow das völlige Aufgehen in einer Tätigkeit beschrieben. Spielende Kinder zeigen das oft.",
   "Wird das Spiel plötzlich abgebrochen, ist der Ärger groß. Besser: rechtzeitig ankündigen, hingehen statt rufen und einen kleinen Abschluss ermöglichen.",
   "Das gilt für den Morgen zu Hause genauso wie für Aufräumzeit und Übergänge in der Kita."],
  "Wie kündigt ihr das Ende der Freispielzeit an?", "#Kita #Freispiel #Übergänge #FrühkindlicheBildung",
  "Praxis-Tipp: angefangene Bauwerke stehen lassen dürfen, mit einem Namensschild oder Foto. Das macht das Aufhören leichter."),
 story=dict(frage="Hat dein Kind heute Morgen getrödelt?", ja="Ja, natürlich", nein="Nein, ganz schnell"))

r("2027-01-04-wiki-wort-lernen-am-modell", "18:00", 2, "#72B52B", "Lernen am Modell",
 ["Macht dein Kind dir alles nach?", "Wiki-Wort: Lernen am Modell"], "Lernen am Modell", ["So lernen Kinder<br>jeden Tag.", "Darauf achten:"],
 [["Bitte und Danke selbst sagen.", "Höflichkeit"], ["Auch mal Fehler zugeben.", "Ehrlichkeit"], ["Im Streit ruhig sprechen.", "Streit"]],
 "Dein Vorbild wirkt mehr als viele Worte.", "Was macht dein Kind dir nach?", ["lernen", None, "Danke", "Fehler", "ruhig", "Vorbild"],
 "Macht dein Kind dir alles NACH?", kid("curly", "#3B2A20", "mittel", "happy", top="#F2B84B"),
 "Lernen am Modell: Warum dein Kind dir alles nachmacht",
 "Dein Kind telefoniert mit einem Baustein und seufzt dabei genau wie du? Das ist Lernen am Modell. Kinder schauen sich ab, wie wir reden, streiten und uns entschuldigen. Darauf kannst du achten: Bitte und Danke selbst sagen, auch mal Fehler zugeben und im Streit ruhig sprechen.",
 "Was macht dein Kind dir nach? Schreib es in die Kommentare.", "Speichern als kleine Erinnerung.", "Schick es an alle, die sich in ihrem Kind wiedererkennen.",
 "#lernenammodell #vorbild #kleinkind #elternsein #kita",
 "Niemand ist immer ein perfektes Vorbild. Ein ehrliches „Das war zu laut, es tut mir leid“ zeigt deinem Kind auch, wie man etwas wiedergutmacht. 🤍👇",
 "Dein Kind macht dir alles nach? Lernen am Modell",
 "Lernen am Modell: Wenn dein Kind dir alles nachmacht, ist genau das gemeint. So lernen Kinder jeden Tag.\n\nDarauf kannst du achten: Bitte und Danke selbst sagen, auch mal Fehler zugeben und im Streit ruhig sprechen. Dein Vorbild wirkt mehr als viele Worte.",
 ["Lernen am Modell", "Kind macht alles nach", "Vorbild Eltern", "Nachahmung Kleinkind", "Wiki-Wort"],
 "Lernen am Modell 🤍 Dein Kind macht dir alles nach? So lernt es jeden Tag. Was macht es dir nach?",
 ["Macht dein Kind dir alles nach?", "Lernen am Modell einfach erklärt", "Dein Kind hört nicht zu, es schaut zu", "Nicht viele Worte, sondern dein Vorbild", "3 Momente, in denen dein Kind genau hinschaut"],
 ("Lernen am Modell: Was Kinder sich von uns abschauen", "Lernen am Modell: Kinder machen nach, was sie bei uns sehen.",
  ["Der Psychologe Albert Bandura hat gezeigt, dass Menschen viel durch Beobachtung lernen. Für Kinder sind Eltern und Fachkräfte besonders wichtige Vorbilder.",
   "Im Alltag heißt das: selbst Bitte und Danke sagen, eigene Fehler zugeben und auch im Streit ruhig sprechen.",
   "Das gilt auch für das Team: Kinder sehen genau, wie Erwachsene miteinander umgehen."],
  "Woran merkt ihr, dass Kinder euch nachahmen?", "#Kita #Vorbild #FrühkindlicheBildung #Erzieherin",
  "Schöner Einstieg für eine Teamrunde: Welche Sätze hören wir von den Kindern, die eigentlich von uns stammen?"))


if __name__ == "__main__":
    import sys
    for k, v in P.items():
        for i, w in enumerate(v["v2"]["keys"]):
            assert w is None or w in v["v2"]["say"][i], (k, w)
        assert len(v["v2"]["say"]) == 8 and len(v["v2"]["items"]) == 3
        assert not any("!" in s for s in v["v2"]["say"]), k
        assert all(len(s.split()) >= 4 for s in v["v2"]["say"] if s.endswith(":")), k  # Ankündigung mindestens 4 Wörter
        assert v["v2"]["say"][-1] == FOLG_SAY and v["youtube"]["title"].endswith(SUF) and len(v["youtube"]["title"]) <= 100, k
        assert "–" not in json.dumps(v, ensure_ascii=False) and "—" not in json.dumps(v, ensure_ascii=False), k  # keine Gedankenstriche  # Sprechregie: kein Ausrufezeichen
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
        old.write_text(json.dumps(spec, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        cfb = v["caption"] if "Folg uns" in v["caption"] else v["caption"].replace(f"\n\n{KI}", f"\n{FOLG_FB}\n\n{KI}")
        post = {"type": "reel", "publish_at": v["publish_at"], "caption": v["caption"], "caption_facebook": cfb,
                "first_comment": v["first_comment"], "platforms": v["platforms"], "youtube": v["youtube"],
                "approved": False, "video": "video.mp4", "cover": "cover.jpg"}
        (d / "post.json").write_text(json.dumps(post, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print("spec", d.name, v["uhrzeit"])
    print(len(P))
