# Fehler-Log Pädagogen-Wiki
Neueste oben. Format: Datum | Fehler. Ursache. So vermeiden. | Team
Öffentliches Repo: ohne Namen und interne Angaben. Wiederholte Fehler mit „(2×) <Datum>:“ markieren, veraltete mit „Ersetzt am <Datum>:“, nichts löschen.

| Datum | Lehre | Team |
|---|---|---|
| 15.12.2026 | Posts kamen bis zu 64 min zu spät (6 Ausfälle 10.–15.12.). Ursache: Der GitHub-Zeitplan von `publish.yml` lief zeitweise nur alle 4–8 Stunden, ein Nachhol-Wächter nach dem Termin war zu spät. So vermeiden: `publish.yml` einige Minuten VOR jedem Termin per workflow_dispatch starten (Lauf wartet bis zur Minute) und 3 min nach dem Termin den Status prüfen; bei „Post fehlt“ zuerst `status` in post.json und die letzten Läufe ansehen, dann genau einmal starten. | content-team |
| 14.12.2026 | Untertitel-Wörter klebten beim Hervorheben aneinander. Ursache: zu kleiner Abstand und zu starker Zoom bei langen Wörtern in `anim.js`. So vermeiden: Abstand .2em, lange Wörter kaum zoomen; je Paket eine Bildreihe der Untertitel ansehen. | content-team |
| 14.12.2026 | YouTube-Vorschaubild zeigte verschwommenen alten Text im Hintergrund. Ursache: Titelbild als unscharfer Hintergrund verwendet. So vermeiden: nur sauberer einfarbiger Hintergrund; jedes Vorschaubild einzeln groß ansehen. | content-team |
| 11.12.2026 | Die Stimme verschluckte Wörter („verlässlich da ist“), das Paket ging ohne Abschrift raus. Ursache: keine automatische Sprech-Prüfung. So vermeiden: jedes Video mit faster-whisper (Modell medium) abschreiben und den Sinn je Satz prüfen; kurze, leicht verwechselbare Wörter meiden. | content-team |
| 10.12.2026 | Zwei Videos zum selben Thema am selben Tag bekamen auf YouTube/TikTok fast keine Aufrufe. Ursache: Die Plattformen zeigen die zweite Fassung kaum. So vermeiden: nie zwei Videos zum selben Thema am selben Tag. | content-team |
| 07.12.2026 | Tipp-Kästen überlappten bei zweizeiligem Text. Ursache: feste Abstände statt echter Höhe. So vermeiden: Kästen nach gemessener Höhe stapeln (`anim.js`), im Einzelbild-Check das Bild mit allen Kästen ansehen. | content-team |
| 04.12.2026 | Zuschauzeit falsch geschätzt (2,6 s statt 12 s). Ursache: aus „Wiedergabezeit (Stunden)“ zurückgerechnet. So vermeiden: nur die Spalten „Durchschnittliche Wiedergabedauer“ und „% angesehen“ nutzen. | reporting-team |
| 02.12.2026 | YouTube-/TikTok-Texte nannten „5 Ideen“, das Video zeigte 3. Ursache: Texte nicht aus dem Video-Inhalt abgeleitet. So vermeiden: Titel und Beschreibungen aus `spec.json` (say/items) erzeugen und vor Auslieferung gegen das Video abgleichen. | content-team |
| 01.12.2026 | Gesprochener Hook wurde mit umgekehrter Bedeutung verstanden. Ursache: Anführungszeichen hört man nicht. So vermeiden: Zitate gesprochen eindeutig machen und per Abschrift den Sinn prüfen. | content-team |
| 01.12.2026 | YouTube nahm einen Überblend-Frame als Vorschaubild. Ursache: kein eigenes Vorschaubild geliefert. So vermeiden: immer eigenes Vorschaubild mitliefern. | content-team |
| 01.12.2026 | Modell-Download von Hugging Face scheiterte. Ursache: xet-Server nicht erreichbar. So vermeiden: `HF_HUB_DISABLE_XET=1` setzen. | content-team |
| 01.12.2026 | Alle Videos bis 01.12. waren stumm. Ursache: Musik-Ordner fehlte, niemand hat gemessen. So vermeiden: jedes fertige Video mit ffmpeg volumedetect messen (mean < −60 dB = stumm, nicht ausliefern). | content-team |
| 28.11.2026 | Doppel-Post durch zwei parallele Läufe. Ursache: keine Sperre. So vermeiden: Status „posting“ vor dem Posten setzen und pushen (Sperre in `publish.py`). | content-team |
| 27.11.2026 | Erster Kommentar wurde doppelt angelegt. Ursache: automatische Wiederholung nach Fehlermeldung, die API legt ihn trotzdem an. So vermeiden: genau 1 Versuch, nie wiederholen. | content-team |
| 27.11.2026 | Push scheiterte mit 403. Ursache: falsches GitHub-Konto verbunden. So vermeiden: bei 403 zuerst das verbundene Konto prüfen. | software-team |
