#!/usr/bin/env python3
"""Wochenpaket Mo 14.12. bis So 20.12.2026 (14 Reels, Punch-Hook).
Regeln: IG/FB nur Reels (Person 07.12.), Punch-Hook für alle, Abend-Test 18:00/19:30/21:00 bis 20.12.,
Folgen-Aufruf in etwa jedem dritten Post, FB-Caption mit Folg-Zeile, pro Post ein Suchwort,
LinkedIn-Text + Titel + Erstkommentar für die 12:00-Posts, TikTok-Foto-Karussell an 4 Tagen (Folien 1080x1920)."""
import json, pathlib
KI = "ℹ️ Mit KI-Unterstützung erstellt."
HIN = "Hinweis: Allgemeine Infos, ersetzt keine individuelle Beratung.\nMit KI-Unterstützung erstellt."
FOLG_FB = "👉 Folg der Seite für täglich neues Kita-Wissen"
FOLG = "Folg uns für mehr Kita-Wissen!"
SAVE = "Speicher dir das und schick es deiner Kollegin!"


def cap(z1, nutzen, frage, speichern, schick, tags):
    return f"{z1} 👇\n\n{nutzen}\n\n💬 {frage}\n📌 {speichern}\n➡️ {schick}\n\n{KI}\n\n{tags}"


def yt(title, text, frage, tags, extra):
    return {"title": title, "description": f"{text}\n\n{frage}\n\n{HIN}\n\n{tags} #pädagogik #erzieher #shorts", "tags": extra}


def utc(datum, zeit):
    h, m = map(int, zeit.split(":")); return f"{datum}T{h-1:02d}:{m:02d}:00+00:00"


def li(titel, z1, absaetze, frage, tags, kommentar):
    text = z1 + "\n\n" + "\n\n".join(absaetze) + f"\n\n{frage}\n\nMit KI-Unterstützung erstellt.\n\n{tags}"
    return {"titel": titel, "text": text, "kommentar": kommentar}


P = {}


def reel(pid, datum, zeit, acc, series, v2, caption, fc, ytd, tt, hv, linkedin=None, ttk=None):
    v2 = {"hookstyle": "punch", **v2}
    scenes = [v2["hook"]] + [[it[1], it[0]] for it in v2["items"]] + [v2["end"]]
    P[pid] = dict(type="reel", publish_at=utc(datum, zeit), uhrzeit=zeit, accent=acc, hook_varianten=hv,
                  design={"series": series, "scenes": scenes}, caption=caption, first_comment=fc, youtube=ytd,
                  tiktok=tt, v2=v2, linkedin=linkedin, tiktok_karussell=ttk)


# ================= Mo 14.12. Wiki-Wort
t = "#stressbeikindern #bindung #kita #kleinkind #erzieherin"
reel("2026-12-14-wiki-wort-erstarren", "2026-12-14", "12:00", "#00A3C4", "Wiki-Wort", dict(
 hook=["Kind wird ganz still? Achtung!", "Ruhig heißt nicht immer entspannt."], bar=["Stress bei Kindern", "Wiki-Wort: Erstarren"],
 promise=["Kampf, Flucht<br>oder Erstarren.", "Das hilft:"],
 items=[["Nähe anbieten, ohne zu drängen.", "Nähe"], ["Leise und langsam sprechen.", "Ruhige Stimme"], ["Zeit geben, bis es sich löst.", "Zeit"]],
 why="Erst wenn das Kind sich sicher fühlt, kann es wieder reden.", end=["Kennst du das aus dem Alltag?", "Schreib Ja oder Nein!"],
 say=["Dein Kind wird bei Stress ganz still? Achtung!", "Ruhig heißt nicht immer entspannt.", "Bei Stress kämpfen Kinder, flüchten oder erstarren. Das hilft:", "Eins. Nähe anbieten, ohne zu drängen.", "Zwei. Leise und langsam sprechen.", "Drei. Zeit geben, bis es sich löst.", "Erst wenn das Kind sich sicher fühlt, kann es wieder reden.", "Kennst du das? Schreib Ja oder Nein!"],
 keys=[None, "entspannt", "erstarren", "Nähe", "langsam", "Zeit", "sicher", None]),
 cap("Stress bei Kindern: Wenn ein Kind ganz still wird", "Bei Stress reagieren Menschen mit Kampf, Flucht oder Erstarren. Ein Kind, das plötzlich still und starr wird, ist darum nicht unbedingt entspannt. Nähe, eine ruhige Stimme und Zeit helfen ihm, sich wieder sicher zu fühlen.", "Kennst du das aus dem Alltag? Antworte mit Ja oder Nein!", "Speichern für den nächsten schwierigen Moment.", "Schick es an dein Team.", t),
 "Wichtig: Ein stilles Kind fällt in einer lauten Gruppe leicht durch. Darum lohnt sich ein zweiter Blick auf die Leisen. 🤍👇",
 yt("Stress bei Kindern: Wenn ein Kind ganz still wird #shorts", "Stress bei Kindern: Wenn ein Kind ganz still wird.\n\nBei Stress reagieren Kinder mit Kampf, Flucht oder Erstarren. Ruhig heißt also nicht immer entspannt. Das hilft: Nähe anbieten, ohne zu drängen, leise und langsam sprechen und Zeit geben, bis es sich löst.", "Kennst du das aus dem Alltag? Schreib Ja oder Nein in die Kommentare!", "#stressbeikindern #bindung #kita", ["Stress bei Kindern", "Kind erstarrt", "Bindung Kita", "Co-Regulation", "Wiki-Wort", "Erzieherin"]),
 "Dein Kind wird bei Stress ganz still? 🤍 Ruhig heißt nicht immer entspannt. Kennst du das? #stressbeikindern #bindung #kita #erzieherin",
 ["Kind wird ganz still? Achtung!", "Ruhig heißt nicht immer entspannt", "Kampf, Flucht oder Erstarren", "Nicht das brave Kind, sondern das gestresste", "3 Dinge, wenn ein Kind erstarrt"],
 linkedin=li("Stress bei Kindern: Wenn ein Kind ganz still wird", "Stress bei Kindern: Ein stilles Kind ist nicht immer ein entspanntes Kind.",
  ["Bei Stress reagieren Menschen mit Kampf, Flucht oder Erstarren. Bei Kindern fällt das Erstarren im Kita-Alltag oft kaum auf, weil es leise ist.",
   "Was in solchen Momenten hilft: Nähe anbieten, ohne zu drängen. Leise und langsam sprechen. Und Zeit geben, bis sich die Anspannung löst.",
   "Erst wenn ein Kind sich wieder sicher fühlt, kann es reden, spielen und lernen."],
  "Wie achtet ihr im Team auf die leisen Kinder?", "#Kita #FrühkindlicheBildung #Bindung #Erzieherin",
  "Ein Gedanke für die Teamsitzung: Welche Kinder sind bei uns oft sehr still, und wer hat sie diese Woche bewusst im Blick? Kleine Beobachtungsnotizen helfen, Muster zu erkennen."),
 ttk={"series": "Wiki-Wort", "topic": "Stress", "title": "Kind wird ganz still?", "badge": "Ruhig heißt nicht immer entspannt",
  "sub": "Bei Stress reagieren Kinder mit Kampf, Flucht oder Erstarren.",
  "items": [["Nähe anbieten", "Bleib in der Nähe, ohne zu drängen oder anzufassen."], ["Ruhige Stimme", "Leise und langsam sprechen, wenig Worte."], ["Zeit geben", "Warten, bis sich die Anspannung löst."]],
  "cta": "Kennst du das aus dem Alltag?", "share": "Und schick es deiner Kollegin.",
  "text": "Stress bei Kindern: Wenn ein Kind ganz still wird 🤍 Ruhig heißt nicht immer entspannt. Kennst du das? #stressbeikindern #bindung #kita #erzieherin #kitaalltag"})

t = "#resilienz #kinderstärken #kita #kleinkind #elternsein"
reel("2026-12-14-wiki-wort-resilienz", "2026-12-14", "18:00", "#72B52B", "Wiki-Wort", dict(
 hook=["Resilienz bei Kindern? So geht's!", "Was Kinder innerlich stark macht."], bar=["Resilienz bei Kindern", "Wiki-Wort"],
 promise=["Stark sein<br>kann man lernen.", "Das hilft:"],
 items=[["Ein Mensch, der verlässlich da ist.", "Halt"], ["Selbst Lösungen finden lassen.", "Zutrauen"], ["Gefühle benennen dürfen.", "Gefühle"]],
 why="Resilienz wächst vor allem durch gute Beziehungen.", end=["Was macht dein Kind stark?", FOLG],
 say=["Resilienz bei Kindern? So geht's!", "Was Kinder innerlich stark macht.", "Stark sein kann man lernen. Das hilft:", "Eins. Ein Mensch, auf den sie sich verlassen können.", "Zwei. Selbst Lösungen finden lassen.", "Drei. Gefühle benennen dürfen.", "Resilienz wächst vor allem durch gute Beziehungen.", "Folg uns für mehr Kita-Wissen!"],
 keys=[None, "stark", "lernen", "verlassen", "Lösungen", "Gefühle", "Beziehungen", None]),
 cap("Resilienz bei Kindern: Was Kinder innerlich stark macht", "Resilienz heißt: mit schwierigen Situationen gut umgehen können. Kinder lernen das vor allem durch einen Menschen, der verlässlich da ist, durch Zutrauen und dadurch, dass sie Gefühle benennen dürfen.", "Was macht dein Kind stark? Schreib es in die Kommentare!", "Speichern als Erinnerung.", "Schick es an Eltern oder dein Team.", t),
 "Kleiner Alltagstipp: Statt sofort zu helfen, erst fragen: Was könntest du jetzt probieren? 💪👇",
 yt("Resilienz bei Kindern: Was Kinder innerlich stark macht #shorts", "Resilienz bei Kindern: Was Kinder innerlich stark macht.\n\nEin Mensch, der verlässlich da ist, selbst Lösungen finden dürfen und Gefühle benennen dürfen. Resilienz wächst vor allem durch gute Beziehungen.", "Was macht dein Kind stark? Schreib es in die Kommentare!", "#resilienz #kinderstärken #kita", ["Resilienz Kinder", "Kinder stärken", "Resilienz Kita", "Selbstvertrauen Kind", "Wiki-Wort", "Elternsein"]),
 "Resilienz bei Kindern? 💪 Was Kinder innerlich stark macht. Folg uns für mehr Kita-Wissen! #resilienz #kinderstärken #kita #elternsein",
 ["Resilienz bei Kindern? So geht's!", "Was Kinder innerlich stark macht", "Stark sein kann man lernen", "Nicht abhärten, sondern begleiten", "3 Dinge, die Kinder stark machen"])

# ================= Di 15.12. Eltern fragen
t = "#weihnachtsgeschenke #kleinkind #weihnachten #elternsein #kita"
reel("2026-12-15-eltern-fragen-geschenkeflut", "2026-12-15", "12:00", "#D81F4C", "Eltern fragen", dict(
 hook=["Zu viele Geschenke? Weniger ist mehr!", "So wird Weihnachten entspannter."], bar=["Weihnachtsgeschenke Kleinkind", "3 Tipps:"],
 promise=["Ein Berg Geschenke<br>überfordert schnell.", "So geht's:"],
 items=[["Nicht alles auf einmal auspacken.", "Pausen"], ["Ein paar Geschenke später geben.", "Später"], ["Zeit zusammen statt noch mehr Zeug.", "Zeit"]],
 why="Kinder spielen oft am liebsten mit wenigen Sachen.", end=["Wie viele Geschenke gibt es bei euch?", "Schreib es in die Kommentare!"],
 say=["Zu viele Weihnachtsgeschenke? Weniger ist mehr!", "So wird Weihnachten entspannter.", "Ein Berg Geschenke überfordert schnell. So geht's:", "Eins. Nicht alles auf einmal auspacken.", "Zwei. Ein paar Geschenke später geben.", "Drei. Lieber Zeit zusammen als noch mehr Spielzeug.", "Kinder spielen oft am liebsten mit wenigen Sachen.", "Wie viele Geschenke gibt es bei euch? Schreib es in die Kommentare!"],
 keys=[None, "entspannter", "überfordert", "einmal", "später", "Zeit", "wenigen", None]),
 cap("Weihnachtsgeschenke fürs Kleinkind: Weniger ist mehr", "Ein Berg Geschenke überfordert kleine Kinder schnell. Pausen beim Auspacken, ein paar Geschenke für später und gemeinsame Zeit machen den Abend ruhiger.", "Wie viele Geschenke gibt es bei euch? Schreib es in die Kommentare!", "Speichern für Heiligabend.", "Schick es an Oma und Opa.", t),
 "Idee für Großeltern: einen Ausflug oder Zoobesuch schenken statt noch ein Spielzeug. 🎁👇",
 yt("Weihnachtsgeschenke Kleinkind: Weniger ist mehr #shorts", "Weihnachtsgeschenke fürs Kleinkind: Weniger ist mehr.\n\nNicht alles auf einmal auspacken, ein paar Geschenke später geben und Zeit zusammen statt noch mehr Zeug. Kinder spielen oft am liebsten mit wenigen Sachen.", "Wie viele Geschenke gibt es bei euch? Schreib es in die Kommentare!", "#weihnachtsgeschenke #kleinkind #weihnachten", ["Weihnachtsgeschenke Kleinkind", "Zu viele Geschenke", "Weihnachten mit Kindern", "Geschenke Kinder", "Eltern fragen", "Elternsein"]),
 "Zu viele Weihnachtsgeschenke? 🎁 Weniger ist mehr. Wie viele gibt es bei euch? #weihnachtsgeschenke #kleinkind #weihnachten #elternsein",
 ["Zu viele Geschenke? Weniger ist mehr!", "Warum ein Geschenkeberg Kinder stresst", "3 Tipps für entspanntes Auspacken", "Nicht mehr Zeug, sondern mehr Zeit", "Weihnachten mit Kleinkind ohne Überforderung"],
 linkedin=li("Weihnachtsgeschenke: Weniger ist mehr", "Weihnachtsgeschenke für Kleinkinder: Weniger ist oft mehr.",
  ["Ein Berg Geschenke überfordert kleine Kinder schnell. Das zeigt sich oft in Weinen, Aufdrehen oder Desinteresse am Ende des Abends.",
   "Drei einfache Tipps für Eltern: nicht alles auf einmal auspacken, ein paar Geschenke später geben und gemeinsame Zeit statt noch mehr Spielzeug schenken.",
   "Ein guter Impuls für Elterngespräche und Elternbriefe in der Adventszeit."],
  "Wie sprecht ihr das Thema mit Eltern an?", "#Kita #FrühkindlicheBildung #Elternarbeit #Weihnachten",
  "Praxis-Idee: Ein kurzer Satz im Dezember-Elternbrief, z. B. 'Kinder freuen sich über Zeit genauso wie über Geschenke', öffnet oft gute Gespräche."))

t = "#einschlafritual #einschlafen #kleinkind #elternsein #schlaf"
reel("2026-12-15-eltern-fragen-einschlafritual", "2026-12-15", "19:30", "#1B2550", "Eltern fragen", dict(
 hook=["Kind will nicht schlafen? Probier das!", "Ein Einschlafritual hilft."], bar=["Einschlafritual Kleinkind", "3 Schritte:"],
 promise=["Gleicher Ablauf,<br>jeden Abend.", "So geht's:"],
 items=[["Jeden Abend dieselbe Reihenfolge.", "Gleich"], ["Licht dimmen, Bildschirme aus.", "Ruhig"], ["Ein Lied oder eine Geschichte.", "Deine Stimme"]],
 why="Wiederholung zeigt dem Körper: Jetzt ist Schlafenszeit.", end=["Was gehört zu eurem Ritual?", "Schreib es in die Kommentare!"],
 say=["Dein Kind will nicht schlafen? Probier das!", "Ein Einschlafritual hilft.", "Gleicher Ablauf, jeden Abend. So geht's:", "Eins. Jeden Abend dieselbe Reihenfolge.", "Zwei. Licht dimmen, Bildschirme aus.", "Drei. Ein Lied oder eine Geschichte.", "Wiederholung zeigt dem Körper: Jetzt ist Schlafenszeit.", "Was gehört zu eurem Ritual? Schreib es in die Kommentare!"],
 keys=[None, "Einschlafritual", "Ablauf", "Reihenfolge", "Licht", "Lied", "Schlafenszeit", None]),
 cap("Einschlafritual fürs Kleinkind: 3 einfache Schritte", "Gerade im dunklen Winter hilft ein fester Ablauf am Abend: jeden Abend dieselbe Reihenfolge, gedimmtes Licht ohne Bildschirm und deine Stimme mit einem Lied oder einer Geschichte.", "Was gehört zu eurem Einschlafritual? Schreib es in die Kommentare!", "Speichern für den nächsten langen Abend.", "Schick es an müde Eltern.", t),
 "Eure Stimme reicht völlig: Ein Lied, das jeden Abend gleich ist, wird für viele Kinder zum Signal für Ruhe. 🌙👇",
 yt("Einschlafritual Kleinkind: 3 einfache Schritte #shorts", "Einschlafritual fürs Kleinkind: 3 einfache Schritte.\n\nJeden Abend dieselbe Reihenfolge, Licht dimmen und Bildschirme aus, dazu ein Lied oder eine Geschichte. Wiederholung zeigt dem Körper: Jetzt ist Schlafenszeit.", "Was gehört zu eurem Ritual? Schreib es in die Kommentare!", "#einschlafritual #einschlafen #kleinkind", ["Einschlafritual Kleinkind", "Kind will nicht schlafen", "Einschlafen Kinder", "Abendritual", "Eltern fragen", "Elternsein"]),
 "Dein Kind will nicht schlafen? 🌙 Ein Einschlafritual in 3 Schritten. Was gehört zu eurem? #einschlafritual #einschlafen #kleinkind #elternsein",
 ["Kind will nicht schlafen? Probier das!", "Das Einschlafritual in 3 Schritten", "Gleicher Ablauf, jeden Abend", "Nicht länger wach halten, sondern Ritual", "Warum deine Stimme beim Einschlafen hilft"])

# ================= Mi 16.12. 5-Minuten-Idee
t = "#fingerspiele #kleinkind #kita #sprachförderung #krippe"
reel("2026-12-16-5-minuten-idee-fingerspiele", "2026-12-16", "12:00", "#F6A620", "5-Minuten-Idee", dict(
 hook=["Fingerspiele für Kleinkinder? Hier!", "3 Klassiker für kalte Tage."], bar=["Fingerspiele Kleinkind", "3 Klassiker:"],
 promise=["Keine Vorbereitung,<br>nur deine Hände.", "Probier das:"],
 items=[["Das ist der Daumen: Finger zeigen.", "Daumen"], ["Zehn kleine Zappelmänner: zappeln.", "Zappelmänner"], ["Himpelchen und Pimpelchen: klettern.", "Himpelchen"]],
 why="Fingerspiele fördern Sprache und geschickte Finger.", end=["Speicher dir das!", "Und schick's deiner Kollegin."],
 say=["Fingerspiele für Kleinkinder? Hier!", "Drei Klassiker für kalte Tage.", "Keine Vorbereitung, nur deine Hände. Probier das:", "Eins. Das ist der Daumen. Finger nacheinander zeigen.", "Zwei. Zehn kleine Zappelmänner. Alle Finger zappeln.", "Drei. Himpelchen und Pimpelchen klettern auf den Berg.", "Fingerspiele fördern Sprache und geschickte Finger.", SAVE],
 keys=[None, "Klassiker", "Hände", "Daumen", "Zappelmänner", "Berg", "Sprache", None]),
 cap("Fingerspiele für Kleinkinder: 3 Klassiker für kalte Tage", "Das ist der Daumen, Zehn kleine Zappelmänner und Himpelchen und Pimpelchen: Diese Fingerspiele brauchen keine Vorbereitung. Reim und Bewegung zusammen fördern Sprache und Feinmotorik.", "Welches kennst du noch? Schreib es in die Kommentare!", "Speichern für den nächsten Morgenkreis.", "Schick es deiner Kollegin.", t),
 "Tipp: Fingerspiele immer wieder gleich wiederholen. Kinder lieben es, wenn sie das Ende schon kennen. ✋👇",
 yt("Fingerspiele für Kleinkinder: 3 Klassiker #shorts", "Fingerspiele für Kleinkinder: 3 Klassiker für kalte Tage.\n\nDas ist der Daumen, Zehn kleine Zappelmänner und Himpelchen und Pimpelchen. Keine Vorbereitung, nur deine Hände. Fingerspiele fördern Sprache und geschickte Finger.", "Welches Fingerspiel kennst du noch? Schreib es in die Kommentare!", "#fingerspiele #kleinkind #kita", ["Fingerspiele Kleinkind", "Fingerspiele Krippe", "Sprachförderung Kita", "Morgenkreis Ideen", "5-Minuten-Idee", "Kita"]),
 "Fingerspiele für Kleinkinder ✋ 3 Klassiker für kalte Tage. Speicher dir das und schick es deiner Kollegin! #fingerspiele #kleinkind #kita #sprachförderung",
 ["Fingerspiele für Kleinkinder? Hier!", "3 Fingerspiele, die jedes Kind liebt", "Keine Vorbereitung, nur deine Hände", "Nicht Bildschirm, sondern Fingerspiel", "Die Klassiker für kalte Tage"],
 linkedin=li("Fingerspiele: 3 Klassiker für die Krippe", "Fingerspiele für Kleinkinder: drei Klassiker, die keine Vorbereitung brauchen.",
  ["Das ist der Daumen, Zehn kleine Zappelmänner und Himpelchen und Pimpelchen funktionieren in jeder Gruppe und in jeder Wartesituation.",
   "Reim, Rhythmus und Bewegung zusammen unterstützen Sprachentwicklung und Feinmotorik. Die Wiederholung gibt Kindern Sicherheit.",
   "Ideal für Übergänge, den Morgenkreis oder die Garderobe."],
  "Welches Fingerspiel ist in eurer Gruppe der Favorit?", "#Kita #Krippe #Sprachförderung #FrühkindlicheBildung",
  "Für neue Kolleginnen und Kollegen lohnt sich eine kleine Fingerspiel-Sammlung im Gruppenordner. So kennen alle dieselben Verse."),
 ttk={"series": "5-Minuten-Idee", "topic": "Sprache", "title": "Fingerspiele für Kleinkinder", "badge": "3 Klassiker · keine Vorbereitung",
  "sub": "Für kalte Tage in Kita und Zuhause.",
  "items": [["Das ist der Daumen", "Finger nacheinander zeigen und benennen."], ["Zehn kleine Zappelmänner", "Alle Finger zappeln, laufen und verstecken sich."], ["Himpelchen und Pimpelchen", "Zwei Daumen klettern auf den Berg und schlafen ein."]],
  "cta": "Welches kennst du noch?", "share": "Und schick es deiner Kollegin.",
  "text": "Fingerspiele für Kleinkinder ✋ 3 Klassiker ohne Vorbereitung. Welches kennst du noch? #fingerspiele #kleinkind #kita #sprachförderung #krippe"})

t = "#morgenkreis #kita #advent #kitaalltag #erzieherin"
reel("2026-12-16-5-minuten-idee-morgenkreis-advent", "2026-12-16", "21:00", "#C94B8F", "5-Minuten-Idee", dict(
 hook=["Morgenkreis im Advent? 3 Ideen!", "Für ruhige Dezember-Morgen."], bar=["Morgenkreis Ideen", "Im Advent:"],
 promise=["5 Minuten,<br>die den Tag tragen.", "Probier das:"],
 items=[["Licht anmachen und ein Begrüßungslied.", "Licht"], ["Zusammen aus dem Fenster schauen.", "Wetter"], ["Ein Kind öffnet das Türchen.", "Türchen"]],
 why="Feste Abläufe geben Kindern Sicherheit im Trubel.", end=["Was darf in eurem Morgenkreis nie fehlen?", FOLG],
 say=["Morgenkreis im Advent? Drei Ideen!", "Für ruhige Dezember-Morgen.", "Fünf Minuten, die den Tag tragen. Probier das:", "Eins. Licht anmachen und ein Begrüßungslied.", "Zwei. Zusammen aus dem Fenster schauen.", "Drei. Ein Kind öffnet das Türchen.", "Feste Abläufe geben Kindern Sicherheit im Trubel.", "Folg uns für mehr Kita-Wissen!"],
 keys=[None, "Dezember", "Tag", "Begrüßungslied", "Fenster", "Türchen", "Sicherheit", None]),
 cap("Morgenkreis Ideen im Advent: 3 ruhige Rituale", "Ein Licht und ein Begrüßungslied, gemeinsam aus dem Fenster schauen und ein Kind öffnet das Türchen: So wird der Morgenkreis im Dezember zum ruhigen Start in den Tag. Das Licht kann eine LED-Kerze sein.", "Was darf in eurem Morgenkreis nie fehlen? Schreib es in die Kommentare!", "Speichern für morgen früh.", "Schick es deiner Kollegin.", t),
 "Praxis-Tipp: In der Kita lieber eine LED-Kerze nehmen. Sie sieht gemütlich aus und ist sicher. 🕯️👇",
 yt("Morgenkreis Ideen im Advent: 3 ruhige Rituale #shorts", "Morgenkreis Ideen im Advent: 3 ruhige Rituale.\n\nLicht anmachen und ein Begrüßungslied, zusammen aus dem Fenster schauen und ein Kind öffnet das Türchen. Feste Abläufe geben Kindern Sicherheit im Trubel.", "Was darf in eurem Morgenkreis nie fehlen? Schreib es in die Kommentare!", "#morgenkreis #kita #advent", ["Morgenkreis Ideen", "Morgenkreis Kita", "Advent Kita", "Rituale Kita", "5-Minuten-Idee", "Erzieherin"]),
 "Morgenkreis im Advent? 🕯️ 3 ruhige Ideen. Folg uns für mehr Kita-Wissen! #morgenkreis #kita #advent #kitaalltag #erzieherin",
 ["Morgenkreis im Advent? 3 Ideen!", "5 Minuten, die den Tag tragen", "Ruhige Dezember-Morgen in der Kita", "Nicht mehr Programm, sondern Ritual", "So startet der Kita-Tag im Advent"])

# ================= Do 17.12. Wiki-Wort
t = "#positivformulieren #kommunikation #kita #kleinkind #erzieherin"
reel("2026-12-17-wiki-wort-positiv-formulieren", "2026-12-17", "12:00", "#72B52B", "Wiki-Wort", dict(
 hook=["Positiv formulieren? So geht's!", "Sag, was das Kind tun soll."], bar=["Positiv formulieren", "Wiki-Wort"],
 promise=["Statt „Nicht rennen!“<br>lieber: „Wir gehen langsam.“", "So geht's:"],
 items=[["Sagen, was das Kind tun soll.", "Was tun?"], ["Kurz und klar bleiben.", "Kurz"], ["Vormachen statt nur sagen.", "Zeigen"]],
 why="So weiß das Kind sofort, was es tun kann.", end=["Welchen Satz sagst du am häufigsten?", "Schreib ihn in die Kommentare!"],
 say=["Positiv formulieren? So geht's!", "Sag deinem Kind, was es tun soll.", "Statt nicht rennen sag lieber: Wir gehen langsam. So geht's:", "Eins. Sagen, was das Kind tun soll.", "Zwei. Kurz und klar bleiben.", "Drei. Vormachen statt nur sagen.", "So weiß das Kind sofort, was es tun kann.", "Welchen Satz sagst du am häufigsten? Schreib ihn in die Kommentare!"],
 keys=[None, "tun", "langsam", "soll", "klar", "Vormachen", "sofort", None]),
 cap("Positiv formulieren: Sag, was das Kind tun soll", "Statt „Nicht rennen!“ lieber „Wir gehen langsam.“ So hört das Kind direkt, was es tun kann, statt raten zu müssen. Kurz, klar und am besten vorgemacht.", "Welchen Satz sagst du am häufigsten? Schreib ihn in die Kommentare!", "Speichern als Erinnerung für den Alltag.", "Schick es an dein Team.", t),
 "Noch ein Beispiel: Statt „Nicht schreien!“ lieber „Wir sprechen leise.“ Welche Sätze habt ihr umformuliert? 💬👇",
 yt("Positiv formulieren: Sag, was das Kind tun soll #shorts", "Positiv formulieren: Sag, was das Kind tun soll.\n\nStatt „Nicht rennen!“ lieber „Wir gehen langsam.“ Sagen, was das Kind tun soll, kurz und klar bleiben und vormachen statt nur sagen. So weiß das Kind sofort, was es tun kann.", "Welchen Satz sagst du am häufigsten? Schreib ihn in die Kommentare!", "#positivformulieren #kommunikation #kita", ["Positiv formulieren", "Positiv formulieren Kinder", "Kommunikation Kita", "Sprache Erziehung", "Wiki-Wort", "Erzieherin"]),
 "Positiv formulieren? 💬 Sag, was das Kind tun soll. Welchen Satz sagst du am häufigsten? #positivformulieren #kommunikation #kita #erzieherin",
 ["Positiv formulieren? So geht's!", "Warum „Nicht rennen!“ oft nicht klappt", "Sag, was das Kind tun soll", "Nicht verbieten, sondern beschreiben", "3 Regeln für klare Sätze"],
 linkedin=li("Positiv formulieren in der Kita", "Positiv formulieren: Kinder brauchen Sätze, die sagen, was sie tun sollen.",
  ["Statt „Nicht rennen!“ lieber „Wir gehen langsam.“ So hört das Kind direkt die gewünschte Handlung und muss nicht selbst überlegen, was stattdessen richtig wäre.",
   "Drei einfache Regeln: sagen, was das Kind tun soll, kurz und klar bleiben und das Verhalten vormachen.",
   "Gerade in Übergangssituationen wie Garderobe oder Flur spart das viele Wiederholungen."],
  "Welche Sätze habt ihr im Team bewusst umformuliert?", "#Kita #Kommunikation #FrühkindlicheBildung #Erzieherin",
  "Eine Teamübung: Jede Person schreibt drei Verbotssätze aus dem Alltag auf, dann formuliert ihr sie gemeinsam positiv um. Das Ergebnis passt gut an die Gruppenwand."))

t = "#kinderbücher #vielfalt #kita #vorlesen #erzieherin"
reel("2026-12-17-wiki-wort-vielfalt-kinderbuecher", "2026-12-17", "18:00", "#F6A620", "Wiki-Wort", dict(
 hook=["Kinderbücher: Findet sich jedes Kind?", "Wiki-Wort: Vielfalt."], bar=["Kinderbücher Vielfalt", "Darauf achten:"],
 promise=["Jedes Kind soll<br>sich wiederfinden.", "So geht's:"],
 items=[["Verschiedene Familienformen zeigen.", "Familien"], ["Verschiedene Hautfarben und Sprachen.", "Herkunft"], ["Auch Kinder mit Behinderung als Held.", "Inklusion"]],
 why="Kinder lernen so: Ich gehöre dazu, und du auch.", end=["Welches Buch liebt ihr gerade?", FOLG],
 say=["Kinderbücher: Findet sich jedes Kind darin wieder?", "Wiki-Wort: Vielfalt.", "Jedes Kind soll sich wiederfinden. So geht's:", "Eins. Verschiedene Familienformen zeigen.", "Zwei. Verschiedene Hautfarben und Sprachen.", "Drei. Auch Kinder mit Behinderung als Held.", "Kinder lernen so: Ich gehöre dazu, und du auch.", "Folg uns für mehr Kita-Wissen!"],
 keys=[None, "Vielfalt", "wiederfinden", "Familienformen", "Sprachen", "Behinderung", "dazu", None]),
 cap("Kinderbücher und Vielfalt: Findet sich jedes Kind wieder?", "Verschiedene Familienformen, Hautfarben, Sprachen und Kinder mit Behinderung als Hauptfigur: Wenn sich jedes Kind im Bücherregal wiederfindet, lernt es: Ich gehöre dazu, und du auch.", "Welches Kinderbuch liebt ihr gerade? Schreib es in die Kommentare!", "Speichern für den nächsten Bücherkauf.", "Schick es an dein Team.", t),
 "Check fürs Bücherregal: Nehmt fünf Bücher heraus und schaut, wer darin die Hauptrolle spielt. 📚👇",
 yt("Kinderbücher und Vielfalt: Findet sich jedes Kind wieder? #shorts", "Kinderbücher und Vielfalt: Findet sich jedes Kind darin wieder?\n\nVerschiedene Familienformen zeigen, verschiedene Hautfarben und Sprachen und auch Kinder mit Behinderung als Hauptfigur. Kinder lernen so: Ich gehöre dazu, und du auch.", "Welches Kinderbuch liebt ihr gerade? Schreib es in die Kommentare!", "#kinderbücher #vielfalt #kita", ["Kinderbücher Vielfalt", "Kinderbücher Kita", "Vorlesen Kinder", "Inklusion Kita", "Wiki-Wort", "Erzieherin"]),
 "Kinderbücher: Findet sich jedes Kind darin wieder? 📚 Folg uns für mehr Kita-Wissen! #kinderbücher #vielfalt #kita #vorlesen #erzieherin",
 ["Kinderbücher: Findet sich jedes Kind?", "Der 5-Bücher-Check fürs Regal", "Jedes Kind soll sich wiederfinden", "Nicht nur ein Held, sondern viele", "Vielfalt im Bücherregal"])

# ================= Fr 18.12. Alltags-Tipp + Freitagsfrage
t = "#anziehen #kleinkind #winter #kitaalltag #elternsein"
reel("2026-12-18-alltags-tipp-anziehen-winter", "2026-12-18", "12:00", "#00A3C4", "Alltags-Tipp", dict(
 hook=["Anziehen im Winter? Ohne Stress!", "3 Tricks für die Garderobe."], bar=["Anziehen Kleinkind Winter", "3 Tricks:"],
 promise=["Matschhose, Mütze,<br>Handschuhe: puh.", "So geht's:"],
 items=[["Erst Matschhose, dann Stiefel, dann Jacke.", "Reihenfolge"], ["Handschuhe mit Band an der Jacke.", "Band"], ["Fünf Minuten mehr einplanen.", "Zeit"]],
 why="Wer selbst mitmachen darf, zieht sich lieber an.", end=["Speicher dir das!", "Und schick's deiner Kollegin."],
 say=["Anziehen im Winter? Ohne Stress!", "Drei Tricks für die Garderobe.", "Matschhose, Mütze, Handschuhe, puh. So geht's:", "Eins. Erst Matschhose, dann Stiefel, dann Jacke.", "Zwei. Handschuhe mit einem Band an der Jacke.", "Drei. Fünf Minuten mehr einplanen.", "Wer selbst mitmachen darf, zieht sich lieber an.", SAVE],
 keys=[None, "Garderobe", "Matschhose", "Stiefel", "Band", "Minuten", "mitmachen", None]),
 cap("Anziehen im Winter mit Kleinkind: 3 Tricks ohne Stress", "Matschhose, Stiefel, Jacke: Eine feste Reihenfolge, Handschuhe am Band und fünf Minuten mehr Zeit machen das Anziehen leichter. Und wer selbst mitmachen darf, macht lieber mit.", "Was ist bei euch das schwierigste Teil? Schreib es in die Kommentare!", "Speichern für den nächsten kalten Morgen.", "Schick es an Eltern mit kleinen Kindern.", t),
 "Bonus-Tipp: Die Kleidung in der richtigen Reihenfolge auf den Boden legen. Dann sieht das Kind, was als Nächstes kommt. 🧤👇",
 yt("Anziehen im Winter mit Kleinkind: 3 Tricks #shorts", "Anziehen im Winter mit Kleinkind: 3 Tricks ohne Stress.\n\nErst Matschhose, dann Stiefel, dann Jacke. Handschuhe mit einem Band an der Jacke. Und fünf Minuten mehr einplanen. Wer selbst mitmachen darf, zieht sich lieber an.", "Was ist bei euch das schwierigste Teil? Schreib es in die Kommentare!", "#anziehen #kleinkind #winter", ["Anziehen Kleinkind", "Kind anziehen Winter", "Matschhose", "Garderobe Kita", "Alltags-Tipp", "Elternsein"]),
 "Anziehen im Winter? 🧤 3 Tricks ohne Stress. Speicher dir das und schick es deiner Kollegin! #anziehen #kleinkind #winter #kitaalltag #elternsein",
 ["Anziehen im Winter? Ohne Stress!", "Die richtige Reihenfolge beim Anziehen", "Matschhose, Mütze, Handschuhe: puh", "Nicht hetzen, sondern 5 Minuten mehr", "3 Tricks für die Garderobe"],
 linkedin=li("Anziehen im Winter: 3 Tricks für die Garderobe", "Anziehen im Winter: drei Tricks, die in der Kita-Garderobe Zeit und Nerven sparen.",
  ["Eine feste Reihenfolge (erst Matschhose, dann Stiefel, dann Jacke), Handschuhe mit Band an der Jacke und fünf Minuten mehr Zeit.",
   "Wer selbst mitmachen darf, zieht sich lieber an. Selbstständigkeit braucht Zeit, spart aber auf Dauer viele Diskussionen.",
   "Auch für Eltern ein guter Tipp für den Morgen."],
  "Welcher Garderoben-Trick funktioniert bei euch am besten?", "#Kita #Kitaalltag #FrühkindlicheBildung #Erzieherin",
  "Viele Teams kleben Bildkarten mit der Anzieh-Reihenfolge an die Garderobe. Kinder ohne viel Sprache können sich daran gut orientieren."),
 ttk={"series": "Alltags-Tipp", "topic": "Winter", "title": "Anziehen im Winter ohne Stress", "badge": "3 Tricks für die Garderobe",
  "sub": "Matschhose, Mütze, Handschuhe: So klappt es leichter.",
  "items": [["Feste Reihenfolge", "Erst Matschhose, dann Stiefel, dann Jacke."], ["Handschuhe am Band", "Ein Band an der Jacke, dann geht nichts verloren."], ["5 Minuten mehr", "Zeit einplanen und das Kind mitmachen lassen."]],
  "cta": "Was ist das schwierigste Teil?", "share": "Und schick es deiner Kollegin.",
  "text": "Anziehen im Winter mit Kleinkind 🧤 3 Tricks ohne Stress. Was ist bei euch das schwierigste Teil? #anziehen #kleinkind #winter #kitaalltag #elternsein"})

t = "#freitagsfrage #weihnachtsfeier #kita #kitaalltag #erzieherin"
reel("2026-12-18-freitagsfrage-weihnachtsfeier", "2026-12-18", "19:30", "#D81F4C", "Freitagsfrage", dict(
 hook=["Kita-Weihnachtsfeier: Mit Eltern?", "Freitagsfrage!"], bar=["Weihnachtsfeier Kita", "Wie ist es bei euch?"],
 promise=["Jede Kita<br>macht es anders.", "Stimm ab:"],
 items=[["Große Feier mit allen Eltern.", "1"], ["Nur die Kinder, ganz gemütlich.", "2"], ["Gar keine Feier im Dezember.", "3"]],
 why="Es gibt kein Richtig, Hauptsache, die Kinder fühlen sich wohl.", end=["Und bei euch?", "Schreib 1, 2 oder 3!"],
 say=["Weihnachtsfeier in der Kita: mit Eltern oder ohne?", "Unsere Freitagsfrage!", "Jede Kita macht es anders. Stimm ab:", "Eins. Große Feier mit allen Eltern.", "Zwei. Nur die Kinder, ganz gemütlich.", "Drei. Gar keine Feier im Dezember.", "Es gibt kein Richtig, Hauptsache, die Kinder fühlen sich wohl.", "Und bei euch? Schreib eins, zwei oder drei!"],
 keys=[None, "Freitagsfrage", "anders", "Eltern", "gemütlich", "Feier", "wohl", None]),
 cap("Weihnachtsfeier in der Kita: Mit Eltern oder ohne?", "Freitagsfrage! Große Feier mit allen Eltern, gemütlich nur mit den Kindern oder gar keine Feier im Dezember? Jede Kita macht es anders.", "Und bei euch? Schreib 1, 2 oder 3!", "Speichern und mit dem Team diskutieren.", "Schick es an deine Kollegin.", t),
 "Wir sind gespannt: Was ist bei eurer Feier das Highlight für die Kinder? 🎄👇",
 yt("Weihnachtsfeier in der Kita: Mit Eltern oder ohne? #shorts", "Freitagsfrage: Weihnachtsfeier in der Kita, mit Eltern oder ohne?\n\nEins: große Feier mit allen Eltern. Zwei: nur die Kinder, ganz gemütlich. Drei: gar keine Feier im Dezember. Jede Kita macht es anders.", "Und bei euch? Schreib 1, 2 oder 3 in die Kommentare!", "#freitagsfrage #weihnachtsfeier #kita", ["Weihnachtsfeier Kita", "Kita Weihnachten", "Freitagsfrage", "Kitaalltag", "Erzieherin", "Elternsein"]),
 "Weihnachtsfeier in der Kita: Mit Eltern oder ohne? 🎄 Schreib 1, 2 oder 3! #freitagsfrage #weihnachtsfeier #kita #kitaalltag #erzieherin",
 ["Kita-Weihnachtsfeier: Mit Eltern?", "Freitagsfrage: Wie feiert ihr?", "Große Feier oder ganz gemütlich?", "Nicht perfekt, sondern gemütlich", "1, 2 oder 3: Eure Weihnachtsfeier"])

# ================= Sa 19.12. Musik-Idee
t = "#musikkita #singenmitkindern #kita #sprachförderung #erzieherin"
reel("2026-12-19-musik-idee-musik-nur-extra", "2026-12-19", "12:00", "#C94B8F", "Musik-Idee", dict(
 hook=["Musik in der Kita nur Extra? Falsch!", "Darum gehört sie in den Alltag."], bar=["Musik in der Kita", "Mehr als ein Extra:"],
 promise=["Singen ist<br>kein Luxus.", "Darum:"],
 items=[["Singen unterstützt die Sprache.", "Sprache"], ["Zusammen singen macht eine Gruppe.", "Gemeinschaft"], ["Ein Lied hilft beim Aufräumen.", "Übergänge"]],
 why="Schon ein Lied am Tag macht einen Unterschied.", end=["Wie oft singt ihr am Tag?", FOLG],
 say=["Musik in der Kita ist nur ein Extra? Falsch!", "Darum gehört sie in den Alltag.", "Singen ist kein Luxus. Darum:", "Eins. Singen unterstützt die Sprache.", "Zwei. Zusammen singen macht aus Kindern eine Gruppe.", "Drei. Ein Lied hilft beim Aufräumen.", "Schon ein Lied am Tag macht einen Unterschied.", "Folg uns für mehr Kita-Wissen!"],
 keys=[None, "Alltag", "Luxus", "Sprache", "Gruppe", "Aufräumen", "Unterschied", None]),
 cap("Musik in der Kita: Mehr als ein Extra", "Singen unterstützt die Sprachentwicklung, gemeinsames Singen stärkt die Gruppe und ein Lied macht Übergänge wie das Aufräumen leichter. Schon ein Lied am Tag macht einen Unterschied.", "Wie oft singt ihr am Tag? Schreib die Zahl in die Kommentare!", "Speichern für die nächste Teamsitzung.", "Schick es an deine Kollegin.", t),
 "Ihr braucht keine Gitarre und keine perfekte Stimme. Kinder lieben es, wenn ihre Bezugsperson singt. 🎵👇",
 yt("Musik in der Kita nur ein Extra? Falsch! #shorts", "Musik in der Kita: mehr als ein Extra.\n\nSingen unterstützt die Sprache, zusammen singen macht eine Gruppe und ein Lied hilft beim Aufräumen. Schon ein Lied am Tag macht einen Unterschied.", "Wie oft singt ihr am Tag? Schreib die Zahl in die Kommentare!", "#musikkita #singenmitkindern #kita", ["Musik Kita", "Singen mit Kindern", "Musikalische Bildung", "Sprachförderung", "Musik-Idee", "Erzieherin"]),
 "Musik in der Kita nur ein Extra? Falsch! 🎵 Folg uns für mehr Kita-Wissen! #musikkita #singenmitkindern #kita #sprachförderung #erzieherin",
 ["Musik in der Kita nur Extra? Falsch!", "Warum Singen kein Luxus ist", "3 Gründe für Musik im Kita-Alltag", "Nicht Extra, sondern Alltag", "Ein Lied am Tag macht den Unterschied"],
 linkedin=li("Musik in der Kita: mehr als ein Extra", "Musik in der Kita ist kein Extra, sondern Teil guter frühkindlicher Bildung.",
  ["Singen unterstützt die Sprachentwicklung, gemeinsames Singen stärkt das Gruppengefühl und Lieder machen Übergänge wie Aufräumen oder Händewaschen leichter.",
   "Dafür braucht es keine Instrumente und keine ausgebildete Stimme. Schon ein Lied am Tag macht einen Unterschied.",
   "Viele Bildungspläne nennen Musik ausdrücklich als eigenen Bildungsbereich."],
  "Wie viel Musik steckt in eurem Kita-Alltag?", "#Kita #MusikalischeBildung #FrühkindlicheBildung #Erzieherin",
  "Idee für den Januar: ein festes Lied für jeden Übergang im Tagesablauf. Nach zwei Wochen kennen es alle Kinder und der Wechsel läuft ruhiger."))

t = "#musikkita #klanggeschichte #kita #basteln #elternsein"
reel("2026-12-19-musik-idee-kuechen-orchester", "2026-12-19", "21:00", "#F6A620", "Musik-Idee", dict(
 hook=["Instrumente selber machen? Aus der Küche!", "Das Küchen-Orchester."], bar=["Instrumente selber machen", "Aus der Küche:"],
 promise=["Kein Geld,<br>viel Klang.", "Probier das:"],
 items=[["Reis in einer Dose: Rassel.", "Rassel"], ["Zwei Holzlöffel: Klanghölzer.", "Klanghölzer"], ["Topf und Kochlöffel: Trommel.", "Trommel"]],
 why="Kinder hören genau hin und üben den Rhythmus.", end=["Speicher dir das!", "Und schick's deiner Kollegin."],
 say=["Instrumente selber machen? Aus der Küche!", "Das Küchen-Orchester.", "Kein Geld, viel Klang. Probier das:", "Eins. Reis in einer Dose wird zur Rassel.", "Zwei. Zwei Holzlöffel sind Klanghölzer.", "Drei. Topf und Kochlöffel sind die Trommel.", "Kinder hören genau hin und üben den Rhythmus.", SAVE],
 keys=[None, "Küchen-Orchester", "Klang", "Rassel", "Klanghölzer", "Trommel", "Rhythmus", None]),
 cap("Instrumente selber machen: das Küchen-Orchester", "Reis in einer Dose, zwei Holzlöffel und ein Topf: Fertig ist das Orchester für die Ferien. Dose gut verschließen. Beim Spielen hören Kinder genau hin und üben Rhythmus.", "Welches Instrument baut ihr zuerst? Schreib es in die Kommentare!", "Speichern für die Ferien.", "Schick es an Eltern oder deine Kollegin.", t),
 "Sicherheit: Die Reis-Dose gut zukleben, damit kleine Kinder nichts verschlucken. 🥁👇",
 yt("Instrumente selber machen: das Küchen-Orchester #shorts", "Instrumente selber machen: das Küchen-Orchester.\n\nReis in einer Dose wird zur Rassel, zwei Holzlöffel sind Klanghölzer, Topf und Kochlöffel die Trommel. Kinder hören genau hin und üben den Rhythmus.", "Welches Instrument baut ihr zuerst? Schreib es in die Kommentare!", "#musikkita #instrumente #kita", ["Instrumente selber machen", "Musik Kinder", "Küchen-Orchester", "Basteln Kinder", "Musik-Idee", "Elternsein"]),
 "Instrumente selber machen? 🥁 Das Küchen-Orchester. Speicher dir das und schick es deiner Kollegin! #musikkita #instrumente #kita #basteln #elternsein",
 ["Instrumente selber machen? Aus der Küche!", "Das Küchen-Orchester für die Ferien", "Kein Geld, viel Klang", "Nicht kaufen, sondern selber machen", "3 Instrumente aus der Küche"])

# ================= So 20.12. Mythos oder Fakt
t = "#langeweile #kinder #mythosoderfakt #elternsein #kita"
reel("2026-12-20-mythos-langeweile", "2026-12-20", "12:00", "#72B52B", "Mythos oder Fakt", dict(
 hook=["Langeweile schadet Kindern? Mythos!", "Mythos oder Fakt?"], bar=["Langeweile Kinder", "Mythos oder Fakt?"],
 promise=["Ferien ohne<br>Programm?", "Der Check:"],
 items=[["Kinder brauchen ständig Programm? Nein.", "Mythos"], ["Aus Langeweile entstehen oft eigene Ideen.", "Fakt"], ["Nicht sofort etwas anbieten.", "Tipp"]],
 why="Wer sich mal langweilt, wird oft kreativ.", end=["Darf sich dein Kind langweilen?", "Antworte mit Ja oder Nein!"],
 say=["Langeweile schadet Kindern? Mythos!", "Mythos oder Fakt?", "Ferien ohne Programm? Der Check:", "Eins. Kinder brauchen ständig Programm? Nein.", "Zwei. Aus Langeweile entstehen oft eigene Ideen.", "Drei. Nicht sofort etwas anbieten.", "Wer sich mal langweilt, wird oft kreativ.", "Darf sich dein Kind langweilen? Antworte mit Ja oder Nein!"],
 keys=[None, "Mythos", "Programm", "ständig", "Ideen", "sofort", "kreativ", None]),
 cap("Langeweile bei Kindern: Mythos oder Fakt?", "Kinder brauchen nicht ständig Programm. Aus Langeweile entstehen oft eigene Spielideen. Darum in den Ferien ruhig mal nicht sofort etwas anbieten.", "Darf sich dein Kind langweilen? Antworte mit Ja oder Nein!", "Speichern für die Ferien.", "Schick es an Eltern mit Ferienstress.", t),
 "Tipp: Eine Kiste mit Kartons, Tüchern und Wäscheklammern hinstellen und abwarten, was passiert. 📦👇",
 yt("Langeweile bei Kindern: Mythos oder Fakt? #shorts", "Langeweile bei Kindern: Mythos oder Fakt?\n\nKinder brauchen nicht ständig Programm. Aus Langeweile entstehen oft eigene Ideen. Darum nicht sofort etwas anbieten. Wer sich mal langweilt, wird oft kreativ.", "Darf sich dein Kind langweilen? Schreib Ja oder Nein in die Kommentare!", "#langeweile #mythosoderfakt #kinder", ["Langeweile Kinder", "Kinder beschäftigen", "Ferien mit Kindern", "Kreativität Kinder", "Mythos oder Fakt", "Elternsein"]),
 "Langeweile schadet Kindern? 📦 Mythos oder Fakt? Darf sich dein Kind langweilen? #langeweile #kinder #mythosoderfakt #elternsein",
 ["Langeweile schadet Kindern? Mythos!", "Warum Kinder Langeweile brauchen", "Ferien ohne Programm?", "Nicht beschäftigen, sondern abwarten", "Mythos oder Fakt: Langeweile"],
 linkedin=li("Langeweile bei Kindern: Mythos oder Fakt?", "Langeweile bei Kindern: Muss jede Minute gefüllt sein?",
  ["Nein. Kinder brauchen nicht ständig ein Angebot. Aus Momenten ohne Programm entstehen oft eigene Spielideen.",
   "Für Fachkräfte und Eltern heißt das: nicht sofort etwas anbieten, sondern offenes Material bereitstellen und abwarten.",
   "Gerade rund um die Feiertage ein entlastender Gedanke."],
  "Wie viel freie Spielzeit ohne Angebot gibt es bei euch am Tag?", "#Kita #FreiesSpiel #FrühkindlicheBildung #Erzieherin",
  "Offenes Material wie Kartons, Tücher, Klammern und Naturmaterial lädt besonders gut zu eigenen Ideen ein, gerade in Phasen ohne geplantes Angebot."))

t = "#teilen #kleinkind #mythosoderfakt #kita #elternsein"
reel("2026-12-20-mythos-teilen", "2026-12-20", "18:00", "#00A3C4", "Mythos oder Fakt", dict(
 hook=["Kinder müssen teilen? Nicht sofort!", "Mythos oder Fakt?"], bar=["Kind teilen lernen", "Mythos oder Fakt?"],
 promise=["Teilen muss<br>wachsen.", "Der Check:"],
 items=[["Teilen erzwingen klappt meist nicht.", "Mythos"], ["Abwechseln klappt oft besser.", "Tipp"], ["Kinder lernen Teilen durch Vorbilder.", "Fakt"]],
 why="Freiwillig teilen können viele Kinder erst später.", end=["Wie löst ihr Streit ums Spielzeug?", FOLG],
 say=["Kinder müssen sofort teilen? Nicht unbedingt!", "Mythos oder Fakt?", "Teilen muss wachsen. Der Check:", "Eins. Teilen erzwingen klappt meist nicht.", "Zwei. Abwechseln klappt oft besser. Du bist danach dran.", "Drei. Kinder lernen Teilen durch Vorbilder.", "Freiwillig teilen können viele Kinder erst später.", "Folg uns für mehr Kita-Wissen!"],
 keys=[None, "Mythos", "wachsen", "erzwingen", "Abwechseln", "Vorbilder", "später", None]),
 cap("Kind teilen lernen: Mythos oder Fakt?", "Teilen erzwingen klappt meist nicht. Abwechseln („Du bist danach dran“) funktioniert oft besser, und Kinder lernen Teilen vor allem durch Vorbilder. Freiwillig teilen können viele Kinder erst später.", "Wie löst ihr Streit ums Spielzeug? Schreib es in die Kommentare!", "Speichern für den nächsten Spielzeugstreit.", "Schick es an Eltern oder dein Team.", t),
 "Praxis-Tipp: Eine Sanduhr macht Abwechseln sichtbar. Wenn der Sand unten ist, ist das nächste Kind dran. ⏳👇",
 yt("Kind teilen lernen: Mythos oder Fakt? #shorts", "Kind teilen lernen: Mythos oder Fakt?\n\nTeilen erzwingen klappt meist nicht. Abwechseln klappt oft besser: Du bist danach dran. Und Kinder lernen Teilen durch Vorbilder. Freiwillig teilen können viele Kinder erst später.", "Wie löst ihr Streit ums Spielzeug? Schreib es in die Kommentare!", "#teilen #kleinkind #mythosoderfakt", ["Kind teilen lernen", "Teilen Kleinkind", "Streit Spielzeug", "Sozialverhalten Kinder", "Mythos oder Fakt", "Elternsein"]),
 "Kinder müssen sofort teilen? ⏳ Mythos oder Fakt? Folg uns für mehr Kita-Wissen! #teilen #kleinkind #mythosoderfakt #kita #elternsein",
 ["Kinder müssen teilen? Nicht sofort!", "Warum Teilen erzwingen nicht klappt", "Abwechseln statt teilen", "Nicht erzwingen, sondern vormachen", "Mythos oder Fakt: Teilen"],
 ttk={"series": "Mythos oder Fakt", "topic": "Teilen", "title": "Kinder müssen sofort teilen?", "badge": "Mythos oder Fakt?",
  "sub": "Teilen muss wachsen. Der Check:",
  "items": [["Mythos: erzwingen", "Teilen erzwingen klappt meist nicht."], ["Tipp: abwechseln", "„Du bist danach dran“, eine Sanduhr hilft."], ["Fakt: Vorbild", "Kinder lernen Teilen, wenn Große es vormachen."]],
  "cta": "Wie löst ihr Streit ums Spielzeug?", "share": "Und schick es deiner Kollegin.",
  "text": "Kind teilen lernen: Mythos oder Fakt? ⏳ Teilen muss wachsen. Wie löst ihr Streit ums Spielzeug? #teilen #kleinkind #mythosoderfakt #kita #elternsein"})


if __name__ == "__main__":
    for k, v in P.items():
        for i, w in enumerate(v["v2"]["keys"]):
            assert w is None or w in v["v2"]["say"][i], (k, w)
        assert len(v["v2"]["say"]) == 8 and len(v["v2"]["items"]) == 3
        # kürzer sprechen (Ziel 20-25 s): Versprechen nur als Pille sprechen, Kommentar-Aufruf nur zeigen
        if k not in ("2026-12-14-wiki-wort-erstarren", "2026-12-17-wiki-wort-positiv-formulieren"):
            v["v2"]["say"][2] = v["v2"]["promise"][1]; v["v2"]["keys"][2] = None
        for suf in (" Schreib es in die Kommentare!", " Schreib ihn in die Kommentare!"):
            v["v2"]["say"][7] = v["v2"]["say"][7].replace(suf, "")
        d = pathlib.Path("posts") / k; d.mkdir(parents=True, exist_ok=True)
        v["platforms"] = ["instagram", "facebook"]
        spec = {x: y for x, y in v.items() if x not in ("linkedin", "tiktok_karussell")}
        (d / "spec.json").write_text(json.dumps(spec, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        cfb = v["caption"].replace(f"\n\n{KI}", f"\n{FOLG_FB}\n\n{KI}")
        post = {"type": "reel", "publish_at": v["publish_at"], "caption": v["caption"], "caption_facebook": cfb,
                "first_comment": v["first_comment"], "platforms": v["platforms"], "youtube": v["youtube"],
                "approved": False, "video": "video.mp4", "cover": "cover.jpg"}
        (d / "post.json").write_text(json.dumps(post, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print("spec", d, v["uhrzeit"])
    print(len(P))
