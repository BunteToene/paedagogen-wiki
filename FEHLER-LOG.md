# Fehler-Log Pädagogen-Wiki
Technische Lehren, neueste oben. Format: Datum | Fehler. Ursache. So vermeiden. | Team. Content-Lehren (Hook, Länge, Themen, Uhrzeiten) stehen nur in erfolgsregeln.md Teil 8.
Öffentliches Repo: ohne Namen, Zahlen und interne Angaben. Wiederholte Fehler mit „(2×) <Datum>:“ markieren, veraltete mit „Ersetzt am <Datum>:“, nichts löschen.

| Datum | Lehre | Team |
|---|---|---|
| 16.12.2026 | Ein Entwurf beschrieb den YouTube-Upload als automatisch. Ursache: Kommentar in publish.py übernommen, ohne die Liste `platforms` der Posts zu prüfen. So vermeiden: bei jedem Satz „das System macht X“ die echte Einstellung prüfen (z. B. `platforms` in allen post.json). | projekt-waechter |
| 15.12.2026 | Posts kamen deutlich zu spät. Ursache: Der GitHub-Zeitplan von `publish.yml` lief zeitweise nur alle paar Stunden, ein Nachhol-Wächter nach dem Termin war zu spät. So vermeiden: `publish.yml` einige Minuten VOR jedem Termin per workflow_dispatch starten (Lauf wartet bis zur Minute) und 3 min nach dem Termin den Status prüfen; bei „Post fehlt“ zuerst `status` in post.json und die letzten Läufe ansehen, dann genau einmal starten. | software-team |
| 15.12.2026 | Geklonte Stimme hob Aussagesätze wie Fragen, Whisper setzte ein Fragezeichen. So vermeiden: jeden Satz mehrmals sprechen lassen und den Versuch nehmen, bei dem Whisper alle Wörter richtig und einen Punkt hört. | content-team |
| 14.12.2026 | Geklonte Stimme vertauschte einzelne Wörter. So vermeiden: jeden Satz einzeln mit Whisper medium abschreiben, wackelige Sätze neu sprechen lassen. | content-team |
| 14.12.2026 | Untertitel-Wörter klebten beim Hervorheben aneinander. Ursache: zu kleiner Abstand und zu starker Zoom bei langen Wörtern in `anim.js`. So vermeiden: Abstand .2em, lange Wörter kaum zoomen; je Paket eine Bildreihe der Untertitel ansehen. | content-team |
| 14.12.2026 | YouTube-Vorschaubild zeigte verschwommenen alten Text im Hintergrund. Ursache: Titelbild als unscharfer Hintergrund verwendet. So vermeiden: nur sauberer einfarbiger Hintergrund; jedes Vorschaubild einzeln groß ansehen. | content-team |
| 11.12.2026 | Eine Repo-Umbenennung hätte das automatische Posten gestoppt. So vermeiden: Repo nie umbenennen. Plattform-Konten und Registerauskünfte sind für Claude nicht abrufbar: solche Prüfungen als Aufgabe für die Person einplanen. | software-team |
| 11.12.2026 | Werkzeug mit vielen Sternen war für Firmen kostenpflichtig, eine Stimme nicht kommerziell nutzbar. So vermeiden: bei Werkzeugen zuerst die Lizenz prüfen, dann die Sterne. | software-team |
| 11.12.2026 | Die Stimme verschluckte Wörter, das Paket ging ohne Abschrift raus. Ursache: keine automatische Sprech-Prüfung. So vermeiden: jedes Video mit faster-whisper (Modell medium) abschreiben und den Sinn je Satz prüfen; kurze, leicht verwechselbare Wörter meiden. | content-team |
| 07.12.2026 | Tipp-Kästen überlappten bei zweizeiligem Text. Ursache: feste Abstände statt echter Höhe. So vermeiden: Kästen nach gemessener Höhe stapeln (`anim.js`), im Einzelbild-Check das Bild mit allen Kästen ansehen. | content-team |
| 04.12.2026 | Zuschauzeit viel zu niedrig geschätzt. Ursache: aus „Wiedergabezeit (Stunden)“ zurückgerechnet. So vermeiden: nur die Spalten „Durchschnittliche Wiedergabedauer“ und „% angesehen“ nutzen. | reporting-team |
| 02.12.2026 | YouTube-/TikTok-Texte nannten eine andere Zahl von Ideen als das Video. Ursache: Texte nicht aus dem Video-Inhalt abgeleitet. So vermeiden: Titel und Beschreibungen aus `spec.json` (say/items) erzeugen und vor Auslieferung gegen das Video abgleichen. | content-team |
| 01.12.2026 | Gesprochener Hook wurde mit umgekehrter Bedeutung verstanden. Ursache: Anführungszeichen hört man nicht. So vermeiden: Zitate gesprochen eindeutig machen und per Abschrift den Sinn prüfen. | content-team |
| 01.12.2026 | YouTube nahm einen Überblend-Frame als Vorschaubild. Ursache: kein eigenes Vorschaubild geliefert. So vermeiden: immer eigenes Vorschaubild mitliefern. | content-team |
| 01.12.2026 | Modell-Download von Hugging Face scheiterte. Ursache: xet-Server nicht erreichbar. So vermeiden: `HF_HUB_DISABLE_XET=1` setzen. | software-team |
| 01.12.2026 | Alle Videos bis 01.12. waren stumm. Ursache: Musik-Ordner fehlte, niemand hat gemessen. So vermeiden: jedes fertige Video mit ffmpeg volumedetect messen (mean < −60 dB = stumm, nicht ausliefern). | content-team |
| 28.11.2026 | Doppel-Post durch zwei parallele Läufe. Ursache: keine Sperre. So vermeiden: Status „posting“ vor dem Posten setzen und pushen (Sperre `claim` in `publish.py`, nie entfernen). | software-team |
| 27.11.2026 | Erster Kommentar wurde doppelt angelegt. Ursache: automatische Wiederholung nach Fehlermeldung, die API legt ihn trotzdem an. So vermeiden: genau 1 Versuch, nie wiederholen. | software-team |
| 27.11.2026 | Push scheiterte mit 403. Ursache: falsches GitHub-Konto verbunden. So vermeiden: bei 403 zuerst das verbundene Konto prüfen. | software-team |
