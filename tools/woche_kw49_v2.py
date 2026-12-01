#!/usr/bin/env python3
"""Reel-v2-Texte (Victoria-Stimme) für 02.-06.12.: schreibt "v2" in die spec.json aller 10 Posts."""
import json, pathlib
V = {
"2026-12-02-5-minuten-idee-adventskalender-reel": dict(
 hook=["Adventskalender ohne Süßes?", "Kinder lieben ihn trotzdem."], bar=["Adventskalender ohne Süßes", "3 Ideen für jedes Türchen:"],
 promise=["Gemeinsame Zeit<br>statt Schokolade.", "So geht's:"],
 items=[["Hüpf wie ein Rentier!", "Bewegungs-Karte"], ["Ein Winterlied ziehen und singen.", "Lied des Tages"], ["Hilf heute jemandem.", "Kleiner Auftrag"]],
 why="Jedes Türchen wird ein kleiner gemeinsamer Moment.", end=["Welche Idee probierst du?", "Antworte mit 1, 2 oder 3!"],
 say=["Adventskalender ohne Süßes?", "Kinder lieben ihn trotzdem.", "Gemeinsame Zeit statt Schokolade. So geht's:", "Eins. Eine Bewegungskarte: Hüpf wie ein Rentier!", "Zwei. Jeden Tag ein Winterlied ziehen und singen.", "Drei. Ein kleiner Auftrag: Hilf heute jemandem.", "So wird jedes Türchen ein gemeinsamer Moment.", "Welche Idee probierst du? Antworte mit eins, zwei oder drei!"]),
"2026-12-02-5-minuten-idee-adventskalender": dict(
 hook=["5 Minuten pro Türchen", "Mehr braucht ein guter Adventskalender nicht."], bar=["Adventskalender ohne Süßes", "Noch mehr Ideen:"],
 promise=["Wenig Material,<br>viel Freude.", "Probier das:"],
 items=[["Jeden Tag ein Stück vorlesen.", "Vorlese-Minute"], ["Glöckchen oder Zimtstange ertasten.", "Fühl-Rätsel"], ["Ein Winterlied ziehen und singen.", "Lied des Tages"]],
 why="Kleine Rituale machen das Warten leichter.", end=["Was kommt in euren Kalender?", "Schreib's in die Kommentare!"],
 say=["Fünf Minuten pro Türchen.", "Mehr braucht ein guter Adventskalender nicht.", "Wenig Material, viel Freude. Probier das:", "Eins. Jeden Tag ein Stück vorlesen.", "Zwei. Ein Fühlrätsel: Glöckchen oder Zimtstange ertasten.", "Drei. Ein Winterlied ziehen und zusammen singen.", "Kleine Rituale machen das Warten leichter.", "Was kommt in euren Kalender? Schreib es in die Kommentare!"]),
"2026-12-03-wiki-wort-co-regulation-karussell": dict(
 hook=["„Beruhig dich!“", "Dieser Satz hilft kleinen Kindern selten."], bar=["„Beruhig dich!“ hilft selten.", "Das hilft mehr:"],
 promise=["Kinder leihen sich<br>deine Ruhe aus.", "So geht's:"],
 items=[["Erst selbst tief ausatmen.", "Selbst ruhig werden"], ["In die Hocke gehen, nah sein.", "Auf Augenhöhe"], ["„Du bist gerade richtig traurig.“", "Gefühl benennen"]],
 why="Erklären klappt erst, wenn das Kind wieder ruhig ist.", end=["Was hilft dir, ruhig zu bleiben?", "Schreib's in die Kommentare!"],
 say=["Beruhig dich!", "Dieser Satz hilft kleinen Kindern selten.", "Kinder leihen sich deine Ruhe aus. So geht's:", "Eins. Erst selbst tief ausatmen.", "Zwei. In die Hocke gehen und nah sein.", "Drei. Das Gefühl benennen: Du bist gerade richtig traurig.", "Erklären klappt erst, wenn das Kind wieder ruhig ist.", "Was hilft dir, ruhig zu bleiben?"]),
"2026-12-03-wiki-wort-co-regulation": dict(
 hook=["Co-Regulation", "Kinder beruhigen sich an deiner Ruhe."], bar=["Wiki-Wort: Co-Regulation", "Was steckt dahinter?"],
 promise=["Gefühle steuern<br>lernen Kinder mit dir.", "Das hilft:"],
 items=[["Leise und langsam sprechen.", "Ruhige Stimme"], ["Da sein, statt viel zu reden.", "Nähe"], ["Gleiche Abläufe geben Sicherheit.", "Rituale"]],
 why="Sich selbst beruhigen lernen Kinder über Jahre, mit deiner Hilfe.", end=["Kanntest du das Wort?", "Antworte mit Ja oder Nein!"],
 say=["Ko-Regulation.", "Kinder beruhigen sich an deiner Ruhe.", "Gefühle steuern lernen Kinder mit dir. Das hilft:", "Eins. Leise und langsam sprechen.", "Zwei. Da sein, statt viel zu reden.", "Drei. Feste Rituale geben Sicherheit.", "Sich selbst beruhigen lernen Kinder über Jahre, mit deiner Hilfe.", "Kanntest du das Wort? Antworte mit Ja oder Nein!"]),
"2026-12-04-alltags-tipp-plaetzchen-reel": dict(
 hook=["Plätzchen backen mit Kleinen?", "So bleibt es entspannt."], bar=["Backen mit Kleinkind", "3 Tipps gegen Chaos:"],
 promise=["Mitmachen ist<br>wichtiger als perfekt.", "So geht's:"],
 items=[["Den Teig vorher fertig machen.", "Vorbereiten"], ["Jedes Kind bekommt eigenen Teig.", "Eigene Portion"], ["Krumme Sterne feiern.", "Schief ist schön"]],
 why="Dabei üben Kinder Geduld, Feinmotorik und Zählen.", end=["Backt ihr dieses Jahr?", "Antworte mit Ja oder Nein!"],
 say=["Plätzchen backen mit Kleinen?", "So bleibt es entspannt.", "Mitmachen ist wichtiger als perfekt. So geht's:", "Eins. Den Teig machst du vorher fertig.", "Zwei. Jedes Kind bekommt sein eigenes Stück Teig.", "Drei. Krumme Sterne feiern, nicht verbessern.", "Dabei üben Kinder Geduld, Feinmotorik und Zählen.", "Backt ihr dieses Jahr? Antworte mit Ja oder Nein!"]),
"2026-12-04-freitagsfrage-geschenke": dict(
 hook=["Wer bringt die Geschenke?", "Unsere Freitagsfrage an dich."], bar=["Freitagsfrage", "Wer bringt bei euch die Geschenke?"],
 promise=["Jede Familie<br>macht es anders.", "Was passt zu euch?"],
 items=[["Mit Schlitten und Rentieren.", "Der Weihnachtsmann"], ["In vielen Familien seit Generationen.", "Das Christkind"], ["Die Geschenke sind einfach von uns.", "Ohne Geschichte"]],
 why="Es gibt kein Richtig oder Falsch. Hauptsache, es passt zu euch.", end=["Und bei dir?", "Schreib's in die Kommentare!"],
 say=["Wer bringt bei euch die Geschenke?", "Das ist unsere Freitagsfrage an dich.", "Jede Familie macht es anders. Was passt zu euch?", "Eins. Der Weihnachtsmann, mit Schlitten und Rentieren.", "Zwei. Das Christkind, in vielen Familien seit Generationen.", "Drei. Ohne Geschichte: Die Geschenke sind von uns.", "Es gibt kein Richtig oder Falsch.", "Und bei dir? Schreib es in die Kommentare!"]),
"2026-12-05-musik-idee-nikolauslied-reel": dict(
 hook=["Morgen ist Nikolaus!", "Singt ihr schon das Nikolaus-Lied?"], bar=["Lasst uns froh und munter sein", "Mit Bewegungen:"],
 promise=["Auch die Kleinsten<br>können mitmachen.", "So geht's:"],
 items=[["Hände hoch, Finger wackeln.", "„froh und munter“"], ["Hände aufs Herz, dann weit öffnen.", "„von Herzen freun“"], ["Im Takt auf die Beine patschen.", "„lustig, lustig“"]],
 why="Bewegung hilft Kindern, sich den Text zu merken.", end=["Singt ihr es auch?", "Schreib dein Lieblingslied!"],
 say=["Morgen ist Nikolaus!", "Singt ihr schon das Nikolauslied?", "Auch die Kleinsten können mitmachen. So geht's:", "Eins. Bei froh und munter: Hände hoch und Finger wackeln.", "Zwei. Bei von Herzen freun: Hände aufs Herz.", "Drei. Bei lustig, lustig: auf die Beine patschen.", "Bewegung hilft Kindern, sich den Text zu merken.", "Singt ihr es auch? Schreib dein Lieblingslied!"]),
"2026-12-05-musik-idee-nikolauslied": dict(
 hook=["Lasst uns froh und munter sein", "Die Bewegungen zum Mitmachen."], bar=["Nikolaus-Lied", "Zeile für Zeile:"],
 promise=["Erst langsam,<br>dann schneller.", "Los geht's:"],
 items=[["Auf die eigenen Füße zeigen.", "„Nikolausabend“"], ["Hände hoch, Finger wackeln.", "„froh und munter“"], ["Zum Schluss ganz leise flüstern.", "Steigern"]],
 why="Wiederholen macht Kindern Spaß und gibt Sicherheit.", end=["Welches Nikolauslied singt ihr?", "Schreib's in die Kommentare!"],
 say=["Lasst uns froh und munter sein.", "Hier sind die Bewegungen zum Mitmachen.", "Erst langsam, dann schneller. Los geht's:", "Bei Nikolausabend: auf die Füße zeigen.", "Bei froh und munter: Hände hoch, Finger wackeln.", "Zum Schluss das Lied ganz leise flüstern.", "Wiederholen macht Kindern Spaß und gibt Sicherheit.", "Welches Nikolauslied singt ihr am liebsten?"]),
"2026-12-06-mythos-nikolaus-reel": dict(
 hook=["„Sonst bringt der Nikolaus nichts!“", "Hilft dieser Satz wirklich?"], bar=["Mit dem Nikolaus drohen?", "Lieber nicht. Darum:"],
 promise=["Angst erklärt<br>Kindern nichts.", "Besser so:"],
 items=[["Sagen, was gut geklappt hat.", "Ermutigen"], ["Der Nikolaus darf ein Freund sein.", "Freude statt Prüfung"], ["Rute und Strafen weglassen.", "Ohne Drohung"]],
 why="So bleibt der Nikolaustag voller Vorfreude.", end=["Kommt bei euch der Nikolaus mit Rute?", "Antworte mit Ja oder Nein!"],
 say=["Sonst bringt der Nikolaus nichts!", "Hilft dieser Satz wirklich?", "Angst erklärt Kindern nichts. Besser so:", "Eins. Sagen, was gut geklappt hat.", "Zwei. Der Nikolaus darf ein Freund sein.", "Drei. Rute und Strafen einfach weglassen.", "So bleibt der Nikolaustag voller Vorfreude.", "Kommt bei euch der Nikolaus mit Rute?"]),
"2026-12-06-mythos-nikolaus": dict(
 hook=["Das Goldene Buch", "Harmloser Brauch oder unangenehm für Kinder?"], bar=["Nikolaus: Mythos oder Fakt?", "Wir haben geprüft:"],
 promise=["Was stimmt,<br>was nicht?", "Der Check:"],
 items=[["Drohen hilft beim Bravsein.", "Mythos"], ["Ermutigen wirkt nachhaltiger.", "Fakt"], ["Ohne Rute keine Tradition.", "Mythos"]],
 why="Vor allen vorlesen, was schiefging, kann Kinder beschämen.", end=["Wie feiert ihr Nikolaus?", "Schreib's in die Kommentare!"],
 say=["Das Goldene Buch.", "Harmloser Brauch oder unangenehm für Kinder?", "Was stimmt, was nicht? Der Check:", "Drohen hilft beim Bravsein? Mythos.", "Ermutigen wirkt nachhaltiger? Fakt.", "Ohne Rute keine Tradition? Mythos.", "Vor allen vorlesen, was schiefging, kann Kinder beschämen.", "Wie feiert ihr Nikolaus? Schreib es in die Kommentare!"]),
}
for pid, v in V.items():
    p = pathlib.Path("posts") / pid / "spec.json"
    s = json.loads(p.read_text(encoding="utf-8")); s["v2"] = v
    p.write_text(json.dumps(s, ensure_ascii=False, indent=2), encoding="utf-8")
print(len(V), "Specs ergänzt")
