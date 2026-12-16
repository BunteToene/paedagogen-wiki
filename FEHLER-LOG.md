# Fehler-Log: Pädagogen-Wiki

Technische Lehren aus der Akte „Pädagogen-Wiki“ (Projekt-Zentrale), ohne interne Angaben, Stand 16.12.2026. Neueste oben. Content-Lehren (Hooks, Länge, Sprechtext, Themen, Uhrzeiten) stehen nur in `erfolgsregeln.md` Teil 8 in den Projektdateien, nicht hier.

**Vor jeder Aufgabe:** die Zeilen heraussuchen, die zur Aufgabe passen, und als „Nicht wiederholen“-Liste abhaken.

**Neue Zeile:** oben einfügen, Format `Fehler. Ursache: … So vermeiden: …`. Wiederholt sich ein Fehler, die bestehende Zeile mit „(2×) <Datum>“ markieren statt sie doppelt einzutragen. Veraltete Zeilen mit „Ersetzt am <Datum>: …“ kennzeichnen, nicht löschen. Repo ist öffentlich: keine Namen, keine Zahlen, keine internen Pläne.

| Datum | Lehre | Team |
|---|---|---|
| 16.12.2026 | WISSEN.md beschrieb den YouTube-Upload als automatisch. Ursache: Kommentar in publish.py übernommen, ohne die Liste `platforms` der Posts zu prüfen. So vermeiden: bei jedem Satz „das System macht X“ die echte Einstellung zählen (z. B. `platforms` in allen post.json). | projekt-waechter |
| 15.12.2026 | Geklonte Stimme hebt Aussagesätze wie Fragen, Whisper setzt dann ein Fragezeichen. So vermeiden: jeden Satz mehrmals sprechen lassen und den Versuch nehmen, bei dem Whisper alle Wörter richtig und einen Punkt hört. | content-team |
| 14.12.2026 | Geklonte Stimmen vertauschen einzelne Wörter. So vermeiden: jeden Satz einzeln mit Whisper medium abschreiben, wackelige Sätze neu sprechen lassen. YouTube ist in der Cloud-Umgebung oft gesperrt: Audio als Datei anfragen. | content-team |
| 14.12.2026 | Untertitel-Wörter klebten beim Hervorheben aneinander. Ursache: zu kleiner Abstand im Werkzeug (behoben). So vermeiden: bei jedem Paket eine Bildreihe der Untertitel ansehen. | content-team |
| 14.12.2026 | Vorschaubilder mit durchscheinendem Text aus anderen Bildern. So vermeiden: nur sauberer Hintergrund, jedes Bild vor dem Ausliefern einzeln groß ansehen. | content-team |
| 11.12.2026 | Eine Repo-Umbenennung hätte das automatische Posten gestoppt (Medien kommen über buntetoene.github.io/paedagogen-wiki/posts). So vermeiden: Repo nie umbenennen. Plattform-Konten und Registerauskünfte (Domain, Marke) sind für Claude nicht abrufbar: solche Prüfungen als Aufgabe für die Person einplanen. | software-team |
| 11.12.2026 | Whisper läuft in der Umgebung (faster-whisper, Ton per ffmpeg). So vermeiden: Prüfpunkt „Gesprochenes abschreiben“ wirklich ausführen statt als ungeprüft zu melden. | content-team |
| 11.12.2026 | Werkzeug mit vielen Sternen war für Firmen kostenpflichtig, eine Stimme nicht kommerziell nutzbar. So vermeiden: bei Werkzeugen zuerst die Lizenz prüfen, dann die Sterne. | software-team |
| 10.12.2026 | GitHub ließ geplante Läufe von publish.yml aus, Posts kamen zu spät. So vermeiden: eigener Kontroll-Zeitplan startet vor jedem Termin einen Lauf; nicht allein auf den GitHub-Zeitplan vertrauen. | software-team |
| 28.11.2026 | Zwei gleichzeitige Läufe posteten doppelt. Ursache: keine Sperre. So vermeiden: Sperre `claim` in publish.py nie entfernen. | software-team |
| 27.11.2026 | Wiederholte Versuche beim ersten Instagram-Kommentar erzeugten Duplikate, weil Instagram trotz Fehlermeldung postet. So vermeiden: genau ein Versuch, nie wiederholen. | software-team |
