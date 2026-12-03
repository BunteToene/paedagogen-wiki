#!/usr/bin/env python3
"""Wochenpaket Di 08.12. bis So 13.12.2026 (Montag 07.12. schon in woche_kw50_mo.py).
Regeln ab 08.12.: fast alles als Reel v2 (Stimme), nur 2 Karussells zum Speichern, pro Post ein Haupt-Suchwort
(Hook/Überschrift, 1. Satz, 1. Textzeile, Hashtag), ab und zu Schluss 'Speicher dir das und schick es deiner Kollegin'."""
import json, pathlib
KI = "ℹ️ Mit KI-Unterstützung erstellt."
HIN = "Hinweis: Allgemeine Infos, ersetzt keine individuelle Beratung.\nMit KI-Unterstützung erstellt."
def cap(z1, nutzen, frage, speichern, schick, tags):
    return f"{z1} 👇\n\n{nutzen}\n\n💬 {frage}\n📌 {speichern}\n➡️ {schick}\n\n{KI}\n\n{tags}"
def yt(title, text, frage, tags, extra):
    return {"title": title, "description": f"{text}\n\n{frage}\n\n{HIN}\n\n{tags} #pädagogik #erzieher #shorts", "tags": extra}
def utc(datum, zeit):
    h, m = map(int, zeit.split(":")); return f"{datum}T{h-1:02d}:{m:02d}:00+00:00"
P = {}
def reel(pid, datum, zeit, acc, series, v2, caption, fc, ytd, tt, hv):
    scenes = [v2["hook"]] + [[it[1], it[0]] for it in v2["items"]] + [v2["end"]]
    P[pid] = dict(type="reel", publish_at=utc(datum, zeit), uhrzeit=zeit, accent=acc, hook_varianten=hv,
                  design={"series": series, "scenes": scenes}, caption=caption, first_comment=fc, youtube=ytd, tiktok=tt, v2=v2)
def karussell(pid, datum, zeit, acc, design, alts, v2, caption, fc, ytd, tt):
    P[pid] = dict(type="carousel", publish_at=utc(datum, zeit), uhrzeit=zeit, accent=acc, design=design, alts=alts,
                  caption=caption, first_comment=fc, youtube=ytd, tiktok=tt, v2=v2)
SAVE = "Speicher dir das und schick es deiner Kollegin!"

# ---------- Di 08.12. Eltern fragen
t = "#kitaabschied #eingewöhnung #kita #kleinkind #elternsein"
reel("2026-12-08-eltern-fragen-kita-abschied", "2026-12-08", "12:00", "#E07A1F", "Eltern fragen", dict(
 hook=["Kita-Abschied: Dein Kind weint?", "Das hilft beim Loslassen."], bar=["Kita-Abschied ohne Drama", "3 Dinge, die helfen:"],
 promise=["Ein klarer Abschied<br>gibt Sicherheit.", "So geht's:"],
 items=[["Ein festes Abschiedsritual, jeden Tag gleich.", "Ritual"], ["Kurz verabschieden, dann wirklich gehen.", "Kurz halten"], ["Nie heimlich rausschleichen.", "Ehrlich sein"]],
 why="Tränen beim Abschied sind normal und hören meist bald auf.", end=["Wie ist euer Abschiedsritual?", "Schreib's in die Kommentare!"],
 say=["Abschied in der Kita, und dein Kind weint?", "Das hilft beim Loslassen.", "Ein klarer Abschied gibt Sicherheit. So geht's:", "Eins. Ein festes Abschiedsritual, jeden Tag gleich.", "Zwei. Kurz verabschieden, dann wirklich gehen.", "Drei. Nie heimlich rausschleichen.", "Tränen beim Abschied sind normal und hören meist bald auf.", "Wie ist euer Abschiedsritual? Schreib es in die Kommentare!"],
 keys=[None, "Loslassen", "Sicherheit", "Abschiedsritual", "gehen", "heimlich", "normal", None]),
 cap("Kita-Abschied: Was hilft, wenn dein Kind weint", "Weinen beim Abschied ist normal und zeigt eine gute Bindung. Ein festes Ritual, ein kurzer Abschied und Ehrlichkeit machen es für alle leichter.", "Wie ist euer Abschiedsritual? Schreib es in die Kommentare!", "Speichern für den nächsten schweren Morgen.", "Schick es an Eltern, die gerade eingewöhnen.", t),
 "Unser Lieblingsritual: dreimal winken am Fenster, dann geht es los. Wie macht ihr das? 👋👇",
 yt("Kita-Abschied: Was hilft, wenn dein Kind weint? #shorts", "Kita-Abschied: Was hilft, wenn dein Kind beim Bringen weint?\n\nEin festes Abschiedsritual, kurz verabschieden und dann wirklich gehen, nie heimlich rausschleichen. Tränen beim Abschied sind normal und hören meist bald auf.", "Wie ist euer Abschiedsritual? Schreib es in die Kommentare!", "#kitaabschied #eingewöhnung #kita", ["Kita Abschied", "Kind weint beim Abschied", "Kita bringen", "Eingewöhnung Kita", "Eltern fragen", "Elternsein"]),
 "Kita-Abschied: Dein Kind weint? 🥺 3 Dinge, die helfen. Wie ist euer Abschiedsritual? #kitaabschied #eingewöhnung #kita #elternsein",
 ["Kita-Abschied: Dein Kind weint?", "Warum heimlich gehen alles schlimmer macht", "3 Dinge für einen leichteren Kita-Abschied", "Nicht rausschleichen, sondern Tschüss sagen", "Tränen beim Bringen sind normal"])
t = "#bildschirmzeit #medienerziehung #kleinkind #kita #elternsein"
reel("2026-12-08-eltern-fragen-bildschirmzeit", "2026-12-08", "21:00", "#00A3C4", "Eltern fragen", dict(
 hook=["Bildschirmzeit beim Kleinkind:", "Wie viel ist okay?"], bar=["Bildschirmzeit Kleinkind", "Die Empfehlung:"],
 promise=["Weniger ist mehr,<br>vor allem bei Kleinen.", "Die Empfehlung:"],
 items=[["Unter 3 Jahren möglichst gar nicht.", "Unter 3"], ["3 bis 6 Jahre: höchstens 30 Minuten am Tag.", "3 bis 6"], ["Zusammen schauen und darüber reden.", "Gemeinsam"]],
 why="Spielen, Bewegen und Reden sind für das Gehirn wichtiger.", end=["Wie macht ihr das zu Hause?", "Schreib's in die Kommentare!"],
 say=["Bildschirmzeit beim Kleinkind.", "Wie viel ist eigentlich okay?", "Weniger ist mehr, vor allem bei den Kleinen. Die Empfehlung:", "Eins. Unter drei Jahren möglichst gar nicht.", "Zwei. Von drei bis sechs Jahren höchstens dreißig Minuten am Tag.", "Drei. Zusammen schauen und darüber reden.", "Spielen, Bewegen und Reden sind für das Gehirn wichtiger.", "Wie macht ihr das zu Hause? Schreib es in die Kommentare!"],
 keys=[None, "okay", "Weniger", "gar", "dreißig", "Zusammen", "Gehirn", None]),
 cap("Bildschirmzeit beim Kleinkind: Wie viel ist okay?", "Fachstellen wie die BZgA empfehlen: unter 3 Jahren möglichst keine Bildschirmzeit, von 3 bis 6 Jahren höchstens 30 Minuten am Tag. Am besten zusammen schauen und darüber reden.", "Wie macht ihr das zu Hause? Schreib es in die Kommentare!", "Speichern als Erinnerung.", "Schick es an Eltern mit kleinen Kindern.", t),
 "Ehrlich gesagt: Gar nicht ist im Alltag manchmal schwer. Was hilft euch, die Zeit klein zu halten? 📱👇",
 yt("Bildschirmzeit Kleinkind: Wie viel ist okay? #shorts", "Bildschirmzeit beim Kleinkind: Wie viel ist okay?\n\nFachstellen wie die BZgA empfehlen: unter 3 Jahren möglichst gar nicht, von 3 bis 6 Jahren höchstens 30 Minuten am Tag. Am besten zusammen schauen und darüber reden.", "Wie macht ihr das zu Hause? Schreib es in die Kommentare!", "#bildschirmzeit #medienerziehung #kleinkind", ["Bildschirmzeit Kleinkind", "Medienzeit Kinder", "Fernsehen Kleinkind", "Handy Kinder", "Eltern fragen", "Elternsein"]),
 "Bildschirmzeit beim Kleinkind: Wie viel ist okay? 📱 Die Empfehlung in 30 Sekunden. #bildschirmzeit #medienerziehung #kleinkind #elternsein",
 ["Bildschirmzeit beim Kleinkind: Wie viel ist okay?", "30 Minuten am Tag: Diese Regel kennen viele nicht", "Unter 3 Jahren gar kein Bildschirm?", "Nicht verbieten, sondern zusammen schauen", "Die Empfehlung, die viele Eltern überrascht"])

# ---------- Mi 09.12. 5-Minuten-Idee
t = "#atemübung #achtsamkeit #kita #kitaalltag #elternsein"
reel("2026-12-09-5-minuten-idee-schneeflocken-pusten", "2026-12-09", "12:00", "#C94B8F", "5-Minuten-Idee", dict(
 hook=["Atemübung für Kinder", "Wir pusten Schneeflocken."], bar=["Atemübung für Kinder", "Schneeflocken pusten:"],
 promise=["5 Minuten,<br>und alle sind ruhiger.", "So geht's:"],
 items=[["Einen Wattebausch über den Tisch pusten.", "Schneeflocke"], ["Ganz leise pusten, damit sie langsam landet.", "Leise"], ["Zum Schluss tief einatmen und ausatmen.", "Durchatmen"]],
 why="Langes Ausatmen hilft Kindern, zur Ruhe zu kommen.", end=["Probierst du es aus?", "Antworte mit Ja oder Nein!"],
 say=["Eine Atemübung für Kinder!", "Wir pusten Schneeflocken.", "Fünf Minuten, und alle sind ruhiger. So geht's:", "Eins. Einen Wattebausch als Schneeflocke über den Tisch pusten.", "Zwei. Ganz leise pusten, damit sie langsam landet.", "Drei. Zum Schluss tief einatmen und ausatmen.", "Langes Ausatmen hilft Kindern, zur Ruhe zu kommen.", "Probierst du es aus? Antworte mit Ja oder Nein!"],
 keys=[None, "Schneeflocken", "ruhiger", "Wattebausch", "leise", "einatmen", "Ausatmen", None]),
 cap("Atemübung für Kinder: Schneeflocken pusten", "Ein Wattebausch wird zur Schneeflocke. Wer leise pustet, kann sie sanft landen lassen. Das langsame Ausatmen beruhigt, perfekt nach dem Toben oder vor dem Essen.", "Probierst du es aus? Antworte mit Ja oder Nein!", "Speichern für unruhige Momente.", "Schick es an deine Kollegin.", t),
 "Variante für Größere: Wer schafft es, die Schneeflocke genau auf einen Teller pusten zu lassen? ❄️👇",
 yt("Atemübung für Kinder: Schneeflocken pusten #shorts", "Atemübung für Kinder: Schneeflocken pusten.\n\nEinen Wattebausch über den Tisch pusten, ganz leise, damit er langsam landet. Zum Schluss tief einatmen und ausatmen. Langes Ausatmen hilft Kindern, zur Ruhe zu kommen.", "Probierst du es aus? Schreib Ja oder Nein in die Kommentare!", "#atemübung #achtsamkeit #kita", ["Atemübung Kinder", "Achtsamkeit Kita", "Kinder beruhigen", "Ruheübung", "5-Minuten-Idee", "Winter Kita"]),
 "Atemübung für Kinder: Schneeflocken pusten ❄️ 5 Minuten, und alle sind ruhiger. Probierst du es aus? #atemübung #achtsamkeit #kita #elternsein",
 ["Atemübung für Kinder: Schneeflocken pusten", "5 Minuten, und die Gruppe ist ruhig", "Ein Wattebausch, der beruhigt", "Nicht schimpfen, sondern pusten", "Die einfachste Ruheübung im Winter"])
t = "#bewegungsspiele #kita #kitaalltag #kleinkind #elternsein"
karussell("2026-12-09-5-minuten-idee-bewegungsspiele-drinnen", "2026-12-09", "18:00", "#72B52B",
 {"series": "5-Minuten-Idee", "topic": "Bewegung", "title": "Bewegungsspiele drinnen: 5 Winter-Ideen", "badge": "Je 5 Minuten · kaum Material", "sub": "Für nasse, kalte Tage in Kita und Wohnzimmer.",
  "items": [["Papier-Schneeballschlacht", "Altpapier zu Kugeln knüllen und werfen. Danach gemeinsam einsammeln."], ["Eisschollen-Hüpfen", "Zeitungsblätter auf den Boden legen. Nur auf den Schollen hüpfen."], ["Pinguin-Watscheln", "Ein Kissen zwischen die Knie klemmen und durch den Raum watscheln."], ["Schneemann-Stopp", "Zur Musik tanzen. Musik aus: Alle frieren als Schneemann ein."], ["Decken-Schlitten", "Ein Kind sitzt auf einer Decke, ein anderes zieht. Dann tauschen."]],
  "cta": "Welches Spiel probiert ihr zuerst?", "share": "Und schick es deiner Kollegin."},
 ["Titelbild: 5-Minuten-Idee. Bewegungsspiele drinnen: 5 Winter-Ideen. Je 5 Minuten, kaum Material.", "Papier-Schneeballschlacht: Altpapier zu Kugeln knüllen und werfen, danach gemeinsam einsammeln.", "Eisschollen-Hüpfen: Zeitungsblätter auf den Boden legen, nur auf den Schollen hüpfen.", "Pinguin-Watscheln: ein Kissen zwischen die Knie klemmen und durch den Raum watscheln.", "Schneemann-Stopp: zur Musik tanzen, bei Musik aus als Schneemann einfrieren.", "Decken-Schlitten: ein Kind sitzt auf einer Decke, ein anderes zieht, dann tauschen.", "Abschluss: Welches Spiel probiert ihr zuerst? Speichern und teilen. Folge dem Pädagogen-Wiki."],
 dict(hook=["Bewegungsspiele drinnen", "Für nasse, kalte Wintertage."], bar=["Bewegungsspiele drinnen", "3 Winter-Ideen:"],
  promise=["Toben, ohne<br>rauszugehen.", "Probier das:"],
  items=[["Papier knüllen: Schneeballschlacht!", "Schneeballschlacht"], ["Nur auf Eisschollen aus Zeitung hüpfen.", "Eisschollen"], ["Musik aus: Alle frieren als Schneemann ein.", "Schneemann-Stopp"]],
  why="Bewegung macht Kinder ausgeglichener, auch drinnen.", end=["Speicher dir das!", "Und schick's deiner Kollegin."],
  say=["Bewegungsspiele für drinnen!", "Für nasse, kalte Wintertage.", "Toben, ohne rauszugehen. Probier das:", "Eins. Papier knüllen und eine Schneeballschlacht machen.", "Zwei. Nur auf Eisschollen aus Zeitung hüpfen.", "Drei. Musik aus, und alle frieren als Schneemann ein.", "Bewegung macht Kinder ausgeglichener, auch drinnen.", SAVE],
  keys=[None, "Wintertage", "Toben", "Schneeballschlacht", "Eisschollen", "Schneemann", "ausgeglichener", None]),
 cap("Bewegungsspiele drinnen: 5 Winter-Ideen für Kinder", "Draußen nass und kalt, drinnen wird es wild? Diese 5 Spiele brauchen kaum Material und dauern nur 5 Minuten. Für die Kita-Gruppe und fürs Wohnzimmer.", "Welches Spiel probiert ihr zuerst? Antworte mit der Zahl 1 bis 5!", "Speichern für den nächsten Regentag.", "Schick es deiner Kollegin.", t),
 "Unser Favorit ist der Schneemann-Stopp. Wer friert bei euch am längsten ein? ⛄👇",
 yt("Bewegungsspiele drinnen: 3 Winter-Ideen für Kinder #shorts", "Bewegungsspiele drinnen: 3 Winter-Ideen für Kinder.\n\nPapier-Schneeballschlacht, Eisschollen aus Zeitung und Schneemann-Stopp. Toben, ohne rauszugehen. Für Kita und Zuhause.", "Welches Spiel probiert ihr zuerst? Schreib es in die Kommentare!", "#bewegungsspiele #kita #kitaalltag", ["Bewegungsspiele drinnen", "Bewegungsspiele Kita", "Spiele Regentag Kinder", "Winter Kita", "5-Minuten-Idee", "Elternsein"]),
 "Bewegungsspiele drinnen: 3 Winter-Ideen ⛄ Speicher dir das und schick es deiner Kollegin! #bewegungsspiele #kita #kitaalltag #elternsein")

# ---------- Do 10.12. Wiki-Wort
t = "#eingewöhnung #kita #krippe #kleinkind #elternsein"
reel("2026-12-10-wiki-wort-eingewoehnung", "2026-12-10", "12:00", "#D99100", "Wiki-Wort", dict(
 hook=["Eingewöhnung in der Kita", "Warum sie Zeit braucht."], bar=["Wiki-Wort: Eingewöhnung", "Was steckt dahinter?"],
 promise=["Erst Vertrauen,<br>dann Abschied.", "Das hilft:"],
 items=[["Eine feste Bezugsperson in der Kita.", "Bezugsperson"], ["Kurze Zeiten, die langsam länger werden.", "Schritt für Schritt"], ["Eine vertraute Person bleibt anfangs in der Nähe.", "Sicherer Hafen"]],
 why="Eine gute Eingewöhnung dauert oft zwei bis vier Wochen.", end=["Wie lange hat es bei euch gedauert?", "Schreib's in die Kommentare!"],
 say=["Eingewöhnung in der Kita.", "Warum sie Zeit braucht.", "Erst kommt Vertrauen, dann der Abschied. Das hilft:", "Eins. Eine feste Bezugsperson in der Kita.", "Zwei. Kurze Zeiten, die langsam länger werden.", "Drei. Eine vertraute Person bleibt anfangs in der Nähe.", "Eine gute Eingewöhnung dauert oft zwei bis vier Wochen.", "Wie lange hat es bei euch gedauert? Schreib es in die Kommentare!"],
 keys=[None, "Zeit", "Vertrauen", "Bezugsperson", "langsam", "Nähe", "Wochen", None]),
 cap("Eingewöhnung in der Kita: Warum sie Zeit braucht", "Bevor ein Kind sich gut verabschieden kann, braucht es Vertrauen zu einer neuen Bezugsperson. Kurze Zeiten, die langsam länger werden, und eine vertraute Person in der Nähe helfen dabei.", "Wie lange hat die Eingewöhnung bei euch gedauert? Schreib es in die Kommentare!", "Speichern für die Kita-Anmeldung.", "Schick es an Eltern, bei denen die Kita bald losgeht.", t),
 "Für Fachkräfte: Welches Eingewöhnungsmodell nutzt ihr, Berliner oder Münchner Modell? 👇",
 yt("Eingewöhnung Kita einfach erklärt: Warum sie Zeit braucht #shorts", "Eingewöhnung in der Kita: Warum sie Zeit braucht.\n\nErst Vertrauen, dann Abschied: eine feste Bezugsperson, kurze Zeiten, die langsam länger werden, und eine vertraute Person anfangs in der Nähe. Oft dauert das zwei bis vier Wochen.", "Wie lange hat es bei euch gedauert? Schreib es in die Kommentare!", "#eingewöhnung #kita #krippe", ["Eingewöhnung Kita", "Eingewöhnung Krippe", "Berliner Modell", "Kita Start", "Wiki-Wort", "Elternsein"]),
 "Eingewöhnung in der Kita: Warum sie Zeit braucht 🧸 Wie lange hat es bei euch gedauert? #eingewöhnung #kita #krippe #elternsein",
 ["Eingewöhnung in der Kita: Warum sie Zeit braucht", "2 bis 4 Wochen: So lange dauert Eingewöhnung oft", "Erst Vertrauen, dann Abschied", "Nicht schnell, sondern sicher", "3 Dinge, die bei der Eingewöhnung helfen"])
t = "#kuscheltier #übergangsobjekt #kita #kleinkind #elternsein"
reel("2026-12-10-wiki-wort-uebergangsobjekt", "2026-12-10", "19:30", "#C94B8F", "Wiki-Wort", dict(
 hook=["Das Kuscheltier muss immer mit?", "Das nennt man Übergangsobjekt."], bar=["Wiki-Wort: Übergangsobjekt", "Was steckt dahinter?"],
 promise=["Ein Stück Zuhause<br>gibt Halt.", "So gehst du damit um:"],
 items=[["Mitnehmen erlauben, auch in die Kita.", "Erlauben"], ["Nie als Strafe wegnehmen.", "Nicht wegnehmen"], ["Das Kind entscheidet, wann es nicht mehr nötig ist.", "Kind entscheidet"]],
 why="Kuscheltier oder Schmusetuch helfen bei Trennung und beim Einschlafen.", end=["Wie heißt das Kuscheltier bei euch?", "Schreib's in die Kommentare!"],
 say=["Das Kuscheltier muss immer mit?", "Das nennt man Übergangsobjekt.", "Ein Stück Zuhause gibt Halt. So gehst du damit um:", "Eins. Mitnehmen erlauben, auch in die Kita.", "Zwei. Nie als Strafe wegnehmen.", "Drei. Das Kind entscheidet, wann es nicht mehr nötig ist.", "Kuscheltier oder Schmusetuch helfen bei Trennung und beim Einschlafen.", "Wie heißt das Kuscheltier bei euch? Schreib es in die Kommentare!"],
 keys=[None, "Übergangsobjekt", "Halt", "Kita", "Strafe", "entscheidet", "Einschlafen", None]),
 cap("Kuscheltier muss immer mit? Das nennt man Übergangsobjekt", "Kuscheltier, Schmusetuch oder Schnuffeltuch: Ein vertrauter Gegenstand ist ein Stück Zuhause. Er hilft Kindern bei Trennungen und beim Einschlafen.", "Wie heißt das Kuscheltier bei euch? Schreib es in die Kommentare!", "Speichern für die Kita-Tasche.", "Schick es an Eltern oder dein Team.", t),
 "Profi-Tipp: Ein zweites, gleiches Kuscheltier als Ersatz kaufen. Dann gibt es kein Drama, wenn eins verloren geht oder gewaschen wird. 🧸👇",
 yt("Kuscheltier und Übergangsobjekt einfach erklärt #shorts", "Das Kuscheltier muss immer mit? Das nennt man Übergangsobjekt.\n\nEin Stück Zuhause gibt Halt: Mitnehmen erlauben, auch in die Kita, nie als Strafe wegnehmen, und das Kind entscheidet, wann es nicht mehr nötig ist.", "Wie heißt das Kuscheltier bei euch? Schreib es in die Kommentare!", "#kuscheltier #übergangsobjekt #kita", ["Kuscheltier", "Übergangsobjekt", "Schmusetuch", "Kuscheltier Kita", "Wiki-Wort", "Elternsein"]),
 "Das Kuscheltier muss immer mit? 🧸 Das nennt man Übergangsobjekt. Wie heißt es bei euch? #kuscheltier #übergangsobjekt #kita #elternsein",
 ["Das Kuscheltier muss immer mit?", "Warum du das Kuscheltier nie wegnehmen solltest", "Übergangsobjekt: ein Stück Zuhause", "Nicht abgewöhnen, sondern erlauben", "Das Schmusetuch hat einen Fachbegriff"])

# ---------- Fr 11.12.
t = "#wunschzettel #weihnachten #kleinkind #kita #elternsein"
reel("2026-12-11-alltags-tipp-wunschzettel", "2026-12-11", "12:00", "#D81F4C", "Alltags-Tipp", dict(
 hook=["Wunschzettel mit Kleinkind?", "So klappt's ohne Schreiben."], bar=["Wunschzettel mit Kleinkind", "3 einfache Ideen:"],
 promise=["Dein Kind kann noch<br>nicht schreiben?", "Kein Problem:"],
 items=[["Die Wünsche malen statt schreiben.", "Malen"], ["Bilder aus Prospekten ausschneiden und aufkleben.", "Kleben"], ["Drei Wünsche statt einer langen Liste.", "Drei Wünsche"]],
 why="So lernen Kinder ganz nebenbei, sich zu entscheiden.", end=["Was steht auf eurem Wunschzettel?", "Schreib's in die Kommentare!"],
 say=["Wunschzettel mit Kleinkind?", "So klappt es ganz ohne Schreiben.", "Dein Kind kann noch nicht schreiben? Kein Problem:", "Eins. Die Wünsche malen statt schreiben.", "Zwei. Bilder aus Prospekten ausschneiden und aufkleben.", "Drei. Drei Wünsche statt einer langen Liste.", "So lernen Kinder ganz nebenbei, sich zu entscheiden.", "Was steht auf eurem Wunschzettel? Schreib es in die Kommentare!"],
 keys=[None, "Schreiben", "Problem", "malen", "Prospekten", "Liste", "entscheiden", None]),
 cap("Wunschzettel mit Kleinkind: 3 Ideen ohne Schreiben", "Malen, ausschneiden, aufkleben: So können schon die Kleinsten ihren Wunschzettel selbst gestalten. Drei Wünsche statt einer langen Liste helfen beim Entscheiden.", "Was steht auf eurem Wunschzettel? Schreib es in die Kommentare!", "Speichern für den Bastelnachmittag.", "Schick es an Eltern mit kleinen Kindern.", t),
 "Bei uns kommt der Wunschzettel danach aufs Fensterbrett. Wohin kommt er bei euch? ✉️👇",
 yt("Wunschzettel mit Kleinkind: 3 Ideen ohne Schreiben #shorts", "Wunschzettel mit Kleinkind: So klappt es ohne Schreiben.\n\nWünsche malen, Bilder aus Prospekten ausschneiden und aufkleben, und drei Wünsche statt einer langen Liste. So lernen Kinder nebenbei, sich zu entscheiden.", "Was steht auf eurem Wunschzettel? Schreib es in die Kommentare!", "#wunschzettel #weihnachten #kleinkind", ["Wunschzettel Kinder", "Wunschzettel basteln", "Weihnachten mit Kleinkind", "Basteln Advent", "Alltags-Tipp", "Elternsein"]),
 "Wunschzettel mit Kleinkind? ✉️ 3 Ideen ganz ohne Schreiben. Was steht auf eurem? #wunschzettel #weihnachten #kleinkind #elternsein",
 ["Wunschzettel mit Kleinkind?", "3 Wünsche statt langer Liste", "Malen statt schreiben", "Nicht der Katalog, sondern drei Wünsche", "So gestalten schon Zweijährige ihren Wunschzettel"])
t = "#freitagsfrage #weihnachtsbasteln #kita #erzieherin #kitaalltag"
reel("2026-12-11-freitagsfrage-geschenke-basteln", "2026-12-11", "21:00", "#E07A1F", "Freitagsfrage", dict(
 hook=["Weihnachtsgeschenke basteln in der Kita?", "Unsere Freitagsfrage."], bar=["Freitagsfrage", "Basteln für die Eltern?"],
 promise=["Jede Kita<br>macht es anders.", "Wie ist es bei euch?"],
 items=[["Ja, jedes Jahr. Das gehört dazu.", "Ja"], ["Nein, lieber gemeinsame Zeit.", "Nein"], ["Nur, wenn die Kinder Lust haben.", "Freiwillig"]],
 why="Wichtig ist, dass es den Kindern Freude macht.", end=["Und bei euch? 1, 2 oder 3?", "Schreib's in die Kommentare!"],
 say=["Weihnachtsgeschenke basteln in der Kita?", "Das ist unsere Freitagsfrage.", "Jede Kita macht es anders. Wie ist es bei euch?", "Eins. Ja, jedes Jahr. Das gehört dazu.", "Zwei. Nein, lieber gemeinsame Zeit.", "Drei. Nur, wenn die Kinder Lust haben.", "Wichtig ist, dass es den Kindern Freude macht.", "Und bei euch? Antworte mit eins, zwei oder drei!"],
 keys=[None, "Freitagsfrage", "anders", "jedes", "Zeit", "Lust", "Freude", None]),
 f"Weihnachtsgeschenke basteln in der Kita: Ja oder nein? 👇\n\nDie einen lieben es, die anderen finden es stressig für Kinder und Team. Uns interessiert, wie es bei euch ist.\n\n💬 Antworte mit 1 (ja, jedes Jahr), 2 (nein, lieber Zeit) oder 3 (nur freiwillig)!\n📌 Speichern und später die Antworten lesen.\n➡️ Schick es an dein Team.\n\n{KI}\n\n{t}",
 "Wir sind gespannt! Und wenn ihr bastelt: Was war euer schönstes Geschenk für die Eltern? 🎁👇",
 yt("Weihnachtsgeschenke basteln in der Kita: Ja oder nein? #shorts", "Freitagsfrage: Bastelt ihr in der Kita Weihnachtsgeschenke für die Eltern?\n\nJa, jedes Jahr. Nein, lieber gemeinsame Zeit. Oder nur, wenn die Kinder Lust haben. Jede Kita macht es anders.", "Und bei euch? Schreib 1, 2 oder 3 in die Kommentare!", "#freitagsfrage #weihnachtsbasteln #kita", ["Weihnachtsgeschenke basteln Kita", "Basteln Weihnachten Kinder", "Freitagsfrage", "Kita Weihnachten", "Erzieherin", "Kita-Alltag"]),
 "Weihnachtsgeschenke basteln in der Kita: ja oder nein? 🎁 Antworte mit 1, 2 oder 3! #freitagsfrage #weihnachtsbasteln #kita #erzieherin",
 ["Weihnachtsgeschenke basteln in der Kita?", "Basteln für die Eltern: Pflicht oder Stress?", "1, 2 oder 3: Wie macht ihr das?", "Nicht Pflicht, sondern Freude", "Die Freitagsfrage, die jede Kita spaltet"])

# ---------- Sa 12.12. Musik-Idee
t = "#klanggeschichte #musikkita #kita #kinderlieder #kitaalltag"
reel("2026-12-12-musik-idee-klanggeschichte-winter", "2026-12-12", "12:00", "#00A3C4", "Musik-Idee", dict(
 hook=["Klanggeschichte für Kinder", "Ein Winterspaziergang zum Mitmachen."], bar=["Klanggeschichte Winter", "Ohne Instrumente:"],
 promise=["Hören, nachmachen,<br>mitspielen.", "So geht's:"],
 items=[["Schritte im Schnee: Hände aneinander reiben.", "Schritte"], ["Der Wind pfeift: ganz leise pusten.", "Wind"], ["Glöckchen am Schlitten: mit Schlüsseln klimpern.", "Glöckchen"]],
 why="Dabei üben Kinder Zuhören und Konzentration.", end=["Welches Geräusch fehlt noch?", "Schreib's in die Kommentare!"],
 say=["Eine Klanggeschichte für Kinder.", "Ein Winterspaziergang zum Mitmachen.", "Hören, nachmachen, mitspielen. So geht's:", "Eins. Schritte im Schnee: Hände aneinander reiben.", "Zwei. Der Wind pfeift: ganz leise pusten.", "Drei. Glöckchen am Schlitten: mit Schlüsseln klimpern.", "Dabei üben Kinder Zuhören und Konzentration.", "Welches Geräusch fehlt noch? Schreib es in die Kommentare!"],
 keys=[None, "Winterspaziergang", "mitspielen", "Schnee", "Wind", "Glöckchen", "Zuhören", None]),
 cap("Klanggeschichte für Kinder: Winterspaziergang ohne Instrumente", "Eine Geschichte erzählen und die Kinder machen die Geräusche: Schritte im Schnee, pfeifender Wind, klingende Schlittenglöckchen. Ganz ohne Instrumente, für Morgenkreis und Zuhause.", "Welches Geräusch fehlt noch? Schreib es in die Kommentare!", "Speichern für den Morgenkreis.", "Schick es deiner Kollegin.", t),
 "Weitere Geräusche: Zähneklappern vor Kälte, Schneeball-Plumps (in die Hände klatschen), heißer Kakao (schlürfen). ☕👇",
 yt("Klanggeschichte für Kinder: Winterspaziergang ohne Instrumente #shorts", "Klanggeschichte für Kinder: ein Winterspaziergang zum Mitmachen.\n\nSchritte im Schnee (Hände reiben), der Wind pfeift (leise pusten), Glöckchen am Schlitten (mit Schlüsseln klimpern). Dabei üben Kinder Zuhören und Konzentration.", "Welches Geräusch fehlt noch? Schreib es in die Kommentare!", "#klanggeschichte #musikkita #kita", ["Klanggeschichte Kinder", "Klanggeschichte Winter", "Musik Kita", "Morgenkreis Ideen", "Musik-Idee", "Kinderlieder"]),
 "Klanggeschichte für Kinder: Winterspaziergang zum Mitmachen ❄️🔔 Welches Geräusch fehlt noch? #klanggeschichte #musikkita #kita #kitaalltag",
 ["Klanggeschichte für Kinder: Winterspaziergang", "3 Geräusche, ganz ohne Instrumente", "Hände reiben klingt wie Schnee", "Nicht vorspielen, sondern mitmachen", "Die Geschichte, die Kinder selbst vertonen"])
t = "#weihnachtslieder #kinderlieder #kita #musikkita #elternsein"
karussell("2026-12-12-musik-idee-weihnachtslieder-kleinkinder", "2026-12-12", "18:00", "#D81F4C",
 {"series": "Musik-Idee", "topic": "Weihnachten", "title": "Weihnachtslieder für Kleinkinder: 5 einfache", "badge": "Alte Lieder · zum Mitmachen", "sub": "Kurz, viele Wiederholungen, leicht zum Mitsingen.",
  "items": [["„Kling, Glöckchen, klingelingeling“", "Mit Glöckchen oder Schlüsseln mitklingeln."], ["„Alle Jahre wieder“", "Ruhig und langsam, gut zum Wiegen."], ["„Schneeflöckchen, Weißröckchen“", "Mit den Fingern Schneeflocken rieseln lassen."], ["„Morgen kommt der Weihnachtsmann“", "Die Melodie kennen viele Kinder schon."], ["„O Tannenbaum“", "Mit den Armen einen Baum formen."]],
  "cta": "Welches Lied singt ihr am liebsten?", "share": "Und schick es deiner Kollegin."},
 ["Titelbild: Musik-Idee. Weihnachtslieder für Kleinkinder: 5 einfache. Alte Lieder zum Mitmachen.", "Kling, Glöckchen, klingelingeling: mit Glöckchen oder Schlüsseln mitklingeln.", "Alle Jahre wieder: ruhig und langsam, gut zum Wiegen.", "Schneeflöckchen, Weißröckchen: mit den Fingern Schneeflocken rieseln lassen.", "Morgen kommt der Weihnachtsmann: Die Melodie kennen viele Kinder schon.", "O Tannenbaum: mit den Armen einen Baum formen.", "Abschluss: Welches Lied singt ihr am liebsten? Speichern und teilen. Folge dem Pädagogen-Wiki."],
 dict(hook=["Weihnachtslieder für Kleinkinder", "Diese 3 klappen immer."], bar=["Weihnachtslieder für Kinder", "3 einfache Lieder:"],
  promise=["Kurz, mit Wiederholungen,<br>zum Mitmachen.", "Unsere Favoriten:"],
  items=[["Mit Schlüsseln mitklingeln.", "Kling, Glöckchen"], ["Mit den Fingern Flocken rieseln lassen.", "Schneeflöckchen, Weißröckchen"], ["Die Melodie kennen viele schon.", "Morgen kommt der Weihnachtsmann"]],
  why="Wiederholung gibt Kindern Sicherheit beim Singen.", end=["Speicher dir das!", "Und schick's deiner Kollegin."],
  say=["Weihnachtslieder für Kleinkinder.", "Diese drei klappen immer.", "Kurz, mit Wiederholungen und zum Mitmachen. Unsere Favoriten:", "Eins. Kling, Glöckchen. Mit Schlüsseln mitklingeln.", "Zwei. Schneeflöckchen, Weißröckchen. Mit den Fingern Flocken rieseln lassen.", "Drei. Morgen kommt der Weihnachtsmann. Die Melodie kennen viele schon.", "Wiederholung gibt Kindern Sicherheit beim Singen.", SAVE],
  keys=[None, "immer", "Mitmachen", "Schlüsseln", "Fingern", "Melodie", "Sicherheit", None]),
 cap("Weihnachtslieder für Kleinkinder: 5 einfache zum Mitsingen", "Alte Weihnachtslieder sind kurz, haben viele Wiederholungen und eignen sich perfekt für die Kleinsten. Mit einer einfachen Bewegung zu jedem Lied.", "Welches Lied singt ihr am liebsten? Schreib es in die Kommentare!", "Speichern für die Weihnachtsfeier.", "Schick es deiner Kollegin.", t),
 "Tipp: Ein Lied lieber eine Woche lang jeden Tag singen als jeden Tag ein neues. Kinder lieben Wiederholung. 🎄👇",
 yt("Weihnachtslieder für Kleinkinder: 3 einfache zum Mitsingen #shorts", "Weihnachtslieder für Kleinkinder: 3 einfache zum Mitmachen.\n\nKling, Glöckchen (mit Schlüsseln mitklingeln), Schneeflöckchen, Weißröckchen (Flocken mit den Fingern rieseln lassen) und Morgen kommt der Weihnachtsmann. Wiederholung gibt Kindern Sicherheit.", "Welches Lied singt ihr am liebsten? Schreib es in die Kommentare!", "#weihnachtslieder #kinderlieder #kita", ["Weihnachtslieder für Kinder", "Weihnachtslieder Kleinkind", "Kinderlieder Weihnachten", "Kita Weihnachtsfeier", "Musik-Idee", "Morgenkreis"]),
 "Weihnachtslieder für Kleinkinder: 3 einfache zum Mitmachen 🎄🎵 Speicher dir das und schick es deiner Kollegin! #weihnachtslieder #kinderlieder #kita #musikkita")

# ---------- So 13.12. Mythos oder Fakt
t = "#zucker #mythosoderfakt #kleinkind #kita #elternsein"
reel("2026-12-13-mythos-zucker-hyperaktiv", "2026-12-13", "12:00", "#E07A1F", "Mythos oder Fakt", dict(
 hook=["Macht Zucker Kinder hyperaktiv?", "Mythos oder Fakt?"], bar=["Zucker und Kinder", "Mythos oder Fakt?"],
 promise=["Was sagt<br>die Forschung?", "Der Check:"],
 items=[["Zucker macht zappelig? Studien zeigen das nicht.", "Mythos"], ["Oft liegt es am Trubel beim Feiern.", "Eher so"], ["Zucker schadet den Zähnen.", "Fakt"]],
 why="Also: Süßes in Maßen, und danach Zähne putzen.", end=["Hättest du das gedacht?", "Antworte mit Ja oder Nein!"],
 say=["Macht Zucker Kinder hyperaktiv?", "Mythos oder Fakt?", "Was sagt die Forschung? Der Check:", "Eins. Zucker macht zappelig? Studien zeigen das nicht.", "Zwei. Oft liegt es eher am Trubel beim Feiern.", "Drei. Zucker schadet den Zähnen. Das stimmt.", "Also: Süßes in Maßen, und danach Zähne putzen.", "Hättest du das gedacht? Antworte mit Ja oder Nein!"],
 keys=[None, "Mythos", "Forschung", "Studien", "Trubel", "Zähnen", "Maßen", None]),
 cap("Macht Zucker Kinder hyperaktiv? Mythos oder Fakt", "Viele glauben es, aber Studien zeigen keinen direkten Zusammenhang zwischen Zucker und Zappeligkeit. Oft liegt es eher an der aufregenden Situation, etwa beim Kindergeburtstag. Für die Zähne bleibt Zucker trotzdem schlecht.", "Hättest du das gedacht? Antworte mit Ja oder Nein!", "Speichern für die nächste Diskussion.", "Schick es an Eltern oder dein Team.", t),
 "Spannend: In einer Studie hielten Eltern ihre Kinder für zappeliger, wenn sie glaubten, das Kind habe Zucker bekommen, auch wenn es keinen bekommen hatte. 🍬👇",
 yt("Macht Zucker Kinder hyperaktiv? Mythos oder Fakt #shorts", "Macht Zucker Kinder hyperaktiv? Mythos oder Fakt.\n\nStudien zeigen keinen direkten Zusammenhang zwischen Zucker und Zappeligkeit. Oft liegt es eher am Trubel beim Feiern. Für die Zähne ist Zucker trotzdem schlecht: Süßes in Maßen, danach Zähne putzen.", "Hättest du das gedacht? Schreib Ja oder Nein in die Kommentare!", "#zucker #mythosoderfakt #kleinkind", ["Zucker hyperaktiv", "Zucker Kinder", "Süßigkeiten Kinder", "Mythos oder Fakt", "Kindergeburtstag", "Elternsein"]),
 "Macht Zucker Kinder hyperaktiv? 🍬 Mythos oder Fakt? Hättest du das gedacht? #zucker #mythosoderfakt #kleinkind #elternsein",
 ["Macht Zucker Kinder hyperaktiv?", "Dieser Zucker-Mythos hält sich hartnäckig", "Nicht der Zucker, sondern der Trubel", "Was Studien über Zucker und Kinder sagen", "Mythos oder Fakt: Zucker macht zappelig"])
t = "#erkältung #mythosoderfakt #kita #kleinkind #elternsein"
reel("2026-12-13-mythos-kaelte-erkaeltung", "2026-12-13", "19:30", "#72B52B", "Mythos oder Fakt", dict(
 hook=["Von Kälte bekommt man Erkältung?", "Mythos oder Fakt?"], bar=["Erkältung bei Kindern", "Mythos oder Fakt?"],
 promise=["Raus bei Kälte:<br>ja oder nein?", "Der Check:"],
 items=[["Kälte allein macht krank? Erkältungen kommen von Viren.", "Mythos"], ["Viren verbreiten sich drinnen leichter.", "Fakt"], ["Nasse Kleidung trotzdem schnell wechseln.", "Tipp"]],
 why="Draußen spielen ist auch im Winter gesund, warm angezogen.", end=["Geht ihr bei jedem Wetter raus?", "Antworte mit Ja oder Nein!"],
 say=["Von Kälte bekommt man eine Erkältung?", "Mythos oder Fakt?", "Raus bei Kälte, ja oder nein? Der Check:", "Eins. Kälte allein macht krank? Erkältungen kommen von Viren.", "Zwei. Viren verbreiten sich drinnen leichter. Fakt.", "Drei. Nasse Kleidung trotzdem schnell wechseln.", "Draußen spielen ist auch im Winter gesund, warm angezogen.", "Geht ihr bei jedem Wetter raus? Antworte mit Ja oder Nein!"],
 keys=[None, "Mythos", "Kälte", "Viren", "drinnen", "Kleidung", "gesund", None]),
 cap("Erkältung bei Kindern: Macht Kälte krank? Mythos oder Fakt", "Erkältungen kommen von Viren, nicht von der Kälte allein. Viren verbreiten sich vor allem drinnen, wo viele Menschen eng zusammen sind. Draußen spielen ist deshalb auch im Winter gesund, warm angezogen und mit trockener Kleidung.", "Geht ihr bei jedem Wetter raus? Antworte mit Ja oder Nein!", "Speichern für die nächste Diskussion mit Oma.", "Schick es an Eltern oder dein Team.", t),
 "Kein schlechtes Wetter, nur falsche Kleidung: Was ist euer Lieblingsteil für den Kita-Winter? 🧤👇",
 yt("Macht Kälte Kinder krank? Erkältung: Mythos oder Fakt #shorts", "Erkältung bei Kindern: Macht Kälte krank?\n\nErkältungen kommen von Viren, nicht von der Kälte allein. Viren verbreiten sich drinnen leichter. Draußen spielen ist auch im Winter gesund, warm angezogen. Nasse Kleidung trotzdem schnell wechseln.", "Geht ihr bei jedem Wetter raus? Schreib Ja oder Nein in die Kommentare!", "#erkältung #mythosoderfakt #kita", ["Erkältung Kinder", "Kälte krank Mythos", "Draußen spielen Winter", "Kita Winter", "Mythos oder Fakt", "Elternsein"]),
 "Von Kälte bekommt man Erkältung? 🧤 Mythos oder Fakt? Geht ihr bei jedem Wetter raus? #erkältung #mythosoderfakt #kita #elternsein",
 ["Von Kälte bekommt man Erkältung?", "Warum Kinder im Winter trotzdem raus sollten", "Nicht die Kälte, sondern die Viren", "Mythos oder Fakt: Kälte macht krank", "Was Oma über Erkältung falsch glaubt"])

for k, v in P.items():
    for i, w in enumerate(v["v2"]["keys"]):
        assert w is None or w in v["v2"]["say"][i], (k, w)
    assert len(v["v2"]["say"]) == 8 and len(v["v2"]["items"]) == 3
    d = pathlib.Path("posts") / k; d.mkdir(parents=True, exist_ok=True)
    v["platforms"] = ["instagram", "facebook"]
    (d / "spec.json").write_text(json.dumps(v, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("spec", d, v["uhrzeit"])
print(len(P))
