# Pädagogen-Wiki
Master-Quelle: Akte „Pädagogen-Wiki“ in der Projekt-Zentrale (für Claude Code nicht lesbar, daher diese Spiegel-Dateien).
Vor jeder Aufgabe lesen: diese Datei, WISSEN.md, FEHLER-LOG.md. Inhalts-Regeln (Hook, Uhrzeiten, Ablauf Wochenpaket): Regeldatei `erfolgsregeln.md` im Projektordner, einzige Quelle für Uhrzeiten und Wochenplan.
Bei Widerspruch zwischen Memory und Akte gilt die Akte. Gesetz, Datenschutz und Sicherheit gehen immer vor.

## Anweisungen
- Dieses Repo ist ÖFFENTLICH: keine Schlüssel, Tokens, Passwörter, Namen von Personen, Kita- oder Kinderdaten, interne Zahlen. Schlüssel nur als GitHub-Secrets.
- Repo nie umbenennen.
- Gepostet wird nur, was in `post.json` `approved: true` hat. Freigabe gibt immer die Person (eine Karte pro Wochenpaket).
- Jeden Tag 2 Posts auf allen Plattformen, auch am Wochenende. Uhrzeiten wählt Claude nach den Zahlen (erfolgsregeln.md Teil 5).
- Instagram und Facebook bekommen nur Reels, keine Karussells. Sie posten automatisch über `scripts/publish.py` (GitHub Actions `publish.yml`).
- YouTube, TikTok und LinkedIn lädt die Person selbst hoch. Je Video genau 1 Video und 1 Vorschaubild für alle drei, dazu alle Texte als Kopierblöcke: YouTube-Titel, -Beschreibung, -Tags (kommagetrennt), Anpinn-Kommentar, TikTok-Beschreibung, LinkedIn-Titel, -Text, -Erstkommentar. LinkedIn ist bei jedem Video Pflicht.
- Erster Kommentar (IG/FB): genau 1 Versuch, nie automatisch wiederholen.
- Musik „Spring In My Step“ leise in allen Videos.
- Videos: Reel-v2-Format (`tools/reel2/build.py`), Hook ab Sekunde 0, Länge laut erfolgsregeln.md (zuletzt 23–28 s). Sprechregeln der Stimme beachten.
- Cover-/Hook-Frage nennt, wer gemeint ist („Sollten Kinder sofort teilen?“), kurz.
- Cover und Vorschaubilder: sauberer einfarbiger Hintergrund, nie durchscheinender Text. Ab 21.12.2026 mit gezeichnetem Kind im Kinderbuch-Stil (`tools/kind_cover`). Nie Fotos echter Kinder, nie KI-Bilder von Kindern.
- Tipp-Kästen und Untertitel dürfen sich nie berühren oder überlappen.
- Kein „by …“-Hinweis auf eine Firma, Account bleibt neutral.
- Kostenlos: nur Werkzeuge und Medien mit freier Lizenz (Lizenz nennen).
- Fachlich vorsichtig: keine Diagnosen, keine Pop-Mythen als Fakt.

## Nach jeder Aufgabe
- Fehler oder Korrekturen sofort oben in FEHLER-LOG.md eintragen (Fehler. Ursache. So vermeiden.).
- Wiederholte Fehler mit (2×) markieren, nicht doppelt eintragen. Veraltete Lehren mit „Ersetzt am <Datum>:“, nichts löschen.
- Am Ende einen Block „Für die Akte:“ (Stand, Entscheidungen, Lehren) ausgeben.
