# Pädagogen-Wiki
Master-Quelle: Akte „Pädagogen-Wiki“ in der Projekt-Zentrale (für Claude Code nicht lesbar, daher diese Spiegel-Dateien). Stand: 16.12.2026.
Vor jeder Aufgabe lesen: diese Datei, WISSEN.md, FEHLER-LOG.md. Passende Zeilen aus FEHLER-LOG.md als „Nicht wiederholen“-Liste abhaken.
Inhalts-Regeln (Hook, Länge, Uhrzeiten, Ablauf Wochenpaket, Prüfliste): Regeldatei `erfolgsregeln.md` im Projektordner, einzige Quelle für Uhrzeiten und Wochenplan, bewusst nicht in diesem öffentlichen Repo.
Bei Widerspruch zwischen Memory und Akte gilt die Akte. Gesetz, Datenschutz und Sicherheit gehen immer vor.

## Anweisungen
- Dieses Repo ist ÖFFENTLICH, auch diese drei Dateien sind über GitHub Pages lesbar: keine Schlüssel, Tokens, Passwörter, Namen von Personen, Kita- oder Kinderdaten, interne Zahlen oder Pläne. Schlüssel nur als GitHub-Secrets. Einzige Ausnahme: die bewusst veröffentlichten Impressumsangaben der Person in `index.html`; die nicht entfernen.
- Repo nie umbenennen: Instagram und Facebook holen die Medien über `buntetoene.github.io/paedagogen-wiki/posts`.
- Gepostet wird nur, was in `post.json` `approved: true` hat. Freigabe gibt immer die Person (eine Karte pro Wochenpaket); `approved: true` erst nach ihrer ausdrücklichen Freigabe setzen, nie selbst posten.
- `platforms` in post.json bleibt `["instagram", "facebook"]`. Der YouTube-Upload in `publish.py` ist nicht eingeschaltet; `youtube` nur nach ausdrücklicher Entscheidung eintragen. Das Muster `posts/_beispiel/post.json` enthält `youtube`: beim Kopieren entfernen.
- Jeden Tag 2 Posts auf allen Plattformen, auch am Wochenende. Uhrzeiten für Instagram, Facebook, YouTube und TikTok wählt und testet Claude (erfolgsregeln.md Teil 5); LinkedIn hat feste Uhrzeiten (ebenda). Die Pünktlich-Start-Aufgaben müssen jede IG/FB-Uhrzeit einige Minuten vorher abdecken.
- Instagram und Facebook bekommen nur Reels, keine Karussells. Sie posten automatisch über `scripts/publish.py` (GitHub Actions `publish.yml`).
- YouTube, TikTok und LinkedIn lädt die Person selbst hoch. Je Video genau 1 Video und 1 Vorschaubild für alle drei, dazu alle Texte als Kopierblöcke: YouTube-Titel, -Beschreibung, -Tags (kommagetrennt), Anpinn-Kommentar, TikTok-Beschreibung, LinkedIn-Titel, -Text, -Erstkommentar, jeweils mit passenden Hashtags. Das Vorschaubild ist zugleich LinkedIn-Coverbild. LinkedIn ist bei jedem Video Pflicht.
- Erster Kommentar (IG/FB): genau 1 Versuch, nie automatisch wiederholen.
- Musik „Spring In My Step“ (Pixabay) leise in allen Videos; andere Musik nur aus der Bibliothek der Plattform.
- Videos: Reel-v2-Format (`tools/reel2/build.py`), Hook ab Sekunde 0, feste Länge 22–25 s, nie über 26 s (Person 16.12.2026). Stimme: die geklonte Stimme (`CLONE`, `tts_clone.py`) für alle Videos (fest seit 16.12.2026), Sprechtext genau nach der Sprechregie anpassen und jeden Satz per Whisper prüfen.
- Cover-/Hook-Frage nennt, wer gemeint ist („Sollten Kinder sofort teilen?“), kurz.
- Cover und Vorschaubilder: sauberer einfarbiger Hintergrund, nie durchscheinender Text. Mit gezeichnetem Kind im Kinderbuch-Stil und Teddy (`tools/kind_cover`): auf Instagram/Facebook seit 16.12.2026, überall ab 21.12.2026. Nie Fotos echter Kinder, nie KI-Bilder von Kindern.
- Bilder nur aus eigenen Vorlagen und freien Grafiken mit Lizenz (unDraw, Open Peeps, Lucide).
- Tipp-Kästen und Untertitel dürfen sich nie berühren oder überlappen.
- Kein „by …“-Hinweis auf eine Firma, Account bleibt neutral. KI-Hinweis bleibt in der Bio, keine Werbung ohne Kennzeichnung.
- Kostenlos: nur Werkzeuge und Medien mit freier Lizenz (Lizenz zuerst prüfen und nennen).
- Fachlich vorsichtig: keine Diagnosen, keine medizinischen Tipps, keine Pop-Mythen als Fakt.
- Kommentare echter Menschen nie in KI-Werkzeuge kopieren; Antworten schreibt die Person selbst.
- Neue Formate immer erst als Probe zeigen, bevor sie eingeplant werden.

## Nach jeder Aufgabe
- Technische Fehler oder Korrekturen sofort oben in FEHLER-LOG.md eintragen (Fehler. Ursache. So vermeiden.). Content-Lehren gehören nur in erfolgsregeln.md Teil 8.
- Wiederholte Fehler mit (2×) markieren, nicht doppelt eintragen. Veraltete Lehren mit „Ersetzt am <Datum>:“, nichts löschen.
- Am Ende einen Block „Für die Akte:“ (Stand, Entscheidungen, Lehren) ausgeben.
