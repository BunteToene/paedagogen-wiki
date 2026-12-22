# Pädagogen-Wiki
Master-Quelle: Akte „Pädagogen-Wiki“ in der Projekt-Zentrale (für Claude Code nicht lesbar, daher diese Spiegel-Dateien). Stand: 22.12.2026.
Vor jeder Aufgabe lesen: diese Datei, WISSEN.md, FEHLER-LOG.md. Passende Zeilen aus FEHLER-LOG.md als „Nicht wiederholen“-Liste abhaken.
Inhalts-Regeln (Hook, Länge, Uhrzeiten, Ablauf Wochenpaket, Prüfliste): Regeldatei `erfolgsregeln.md` im Projektordner, einzige Quelle für Uhrzeiten und Wochenplan, bewusst nicht in diesem öffentlichen Repo.
Bei Widerspruch zwischen Memory und Akte gilt die Akte. Gesetz, Datenschutz und Sicherheit gehen immer vor.

## Anweisungen
- Dieses Repo ist ÖFFENTLICH, auch diese drei Dateien sind über GitHub Pages lesbar: keine Schlüssel, Tokens, Passwörter, Namen von Personen, Kita- oder Kinderdaten, interne Zahlen oder Pläne. Schlüssel nur als GitHub-Secrets (Meta: `META_PAGE_TOKEN`, YouTube: `YT_CLIENT_ID`, `YT_CLIENT_SECRET`, `YT_REFRESH_TOKEN`). Einzige Ausnahme: die bewusst veröffentlichten Impressumsangaben der Person in `index.html`; die nicht entfernen.
- Marke seit 22.12.2026: Pädagogik-Wiki (Instagram, TikTok @paedagogik.wiki, YouTube @paedagogik-wiki, Domain paedagogik-wiki.de). Werkzeuge (anim.js, render.js, cover.js, deckblatt.js, yt_thumb.py) schreiben diesen Namen; Akte und Projekt heißen weiter Pädagogen-Wiki.
- Repo heißt seit 21.12.2026 paedagogik-wiki (vorher paedagogen-wiki). Instagram und Facebook holen die Medien über `buntetoene.github.io/paedagogik-wiki/posts` (MEDIA_BASE_URL in scripts/publish.py und scripts/story_publish.py). Nicht erneut umbenennen, ohne diese Adresse im selben Schritt mitzuziehen.
- Jede Entscheidung der Person gilt immer für alle Plattformen (Person 21.12.2026). Alte Fehler nie wiederholen, alles muss auf allen Plattformen gleich gut aussehen (Person 22.12.2026).
- Gepostet wird nur, was in `post.json` `approved: true` hat. Freigabe gibt immer die Person (eine Karte pro Wochenpaket); `approved: true` erst nach ihrer ausdrücklichen Freigabe setzen, nie selbst posten.
- `platforms` in post.json ist ab dem Paket 21.12.2026 `["instagram", "facebook", "youtube"]` (Entscheidung der Person 17.12.2026). Jeder Post braucht dafür das Feld `youtube` mit `title`, `description`, `tags`, `thumbnail` (Vorschaubild im Post-Ordner, unter 2 MB) und `comment` (siehe `posts/README.md`). TikTok und LinkedIn nie in `platforms` eintragen. Bis einschließlich 20.12.2026 bleibt es bei `["instagram", "facebook"]`, und die Person lädt YouTube noch selbst hoch.
- Jeden Tag 2 Posts auf allen Plattformen, auch am Wochenende. Uhrzeiten für Instagram, Facebook und TikTok wählt und testet Claude, YouTube geht zur IG/FB-Uhrzeit raus (erfolgsregeln.md Teil 5); LinkedIn hat feste Uhrzeiten (ebenda). Die Pünktlich-Start-Aufgaben müssen jede IG/FB-Uhrzeit einige Minuten vorher abdecken.
- Instagram und Facebook bekommen Reels. Test ab Paket 28.12.2026 (Person 18.12. und 21.12.2026): zusätzlich 1 bis 2 Karussells pro Woche aus dem besten Video der Vorwoche, identisch auf Instagram, Facebook, TikTok (Foto-Post) und LinkedIn (PDF); jedes Video bleibt überall identisch, Auswertung nach 4 Wochen. Instagram und Facebook posten automatisch über `scripts/publish.py` (GitHub Actions `publish.yml`), ab dem Paket 21.12.2026 auch YouTube (zur selben Uhrzeit, als KI-verändert gekennzeichnet; `publish.py` prüft die YouTube-Felder vorher und lässt YouTube bei Fehlern aus).
- TikTok und LinkedIn lädt die Person selbst hoch, ab dem Paket 21.12.2026 YouTube nicht mehr (sonst entstehen doppelte Videos; bis 20.12. noch YouTube-Kopierblöcke liefern). Je Post genau 1 Video und 1 Cover für alle Plattformen, dazu als Kopierblöcke: TikTok-Beschreibung, LinkedIn-Titel, -Text, -Erstkommentar, jeweils mit passenden Hashtags. YouTube-Titel, -Beschreibung, -Tags, Vorschaubild und Kommentar stehen im Feld `youtube` der post.json; anpinnen kann die Person den Kommentar in YouTube Studio. LinkedIn ist bei jedem Video Pflicht.
- Erster Kommentar (IG/FB/YouTube): genau 1 Versuch, nie automatisch wiederholen. Der YouTube-Upload wird nach einem Fehler nie automatisch wiederholt (Status `failed`); erst prüfen, ob das Video schon auf dem Kanal ist.
- Musik „Spring In My Step“ (Pixabay) leise in allen Videos; andere Musik nur aus der Bibliothek der Plattform.
- Videos: Reel-v2-Format (`tools/reel2/build.py`), Hook ab Sekunde 0, feste Länge 22–25 s, nie über 26 s (Person 16.12.2026). Stimme: die geklonte Stimme (`CLONE`, `tts_clone.py`) für alle Videos (fest seit 16.12.2026), Sprechtext genau nach der Sprechregie anpassen und jeden Satz per Whisper prüfen.
- Hook-Frage nennt, wer gemeint ist („Sollten Kinder sofort teilen?“), kurz.
- Cover (feste Regeln der Person für alle Plattformen, Details in `erfolgsregeln.md` Teil 2a, hier die Kurzfassung, beide immer zusammen ändern):
  - Ein Bild für alle: `cover.jpg` ist zugleich YouTube-Vorschaubild (`youtube.thumbnail`), TikTok- und LinkedIn-Cover. Das hochkante YouTube-Shorts-Bild setzt die Schnittstelle nicht, darum je Paket den Ordner youtube-shorts-titelbild liefern; die Person setzt es in der YouTube-App.
  - Aufbau: dunkler Grund ohne durchscheinenden Text, gestapeltes Logo oben in der Mitte („Pädagogik“, darunter die bunten Kästchen W-I-K-I, keine andere Variante), kurze Frage, die nennt, wer gemeint ist, darunter das Kind in einer zum Thema passenden Szene (ab Post 23.12.2026, kein Porträt mehr), farbiger Kreis, Teddy irgendwo in der Szene, Erwachsene mit kleinerem Kopf und größerem Körper als die Kinder.
  - Werkzeug: `tools/kind_cover/szene.js` mit `figuren.js`, je Paket eine Datei `szenen_kw<Woche>.js`. `cover.js` (Porträt) nur für Posts bis 22.12.2026. `tools/reel2/build.py` überschreibt `cover.jpg`: vorher sichern.
  - Nie Fotos echter Kinder, nie KI-Bilder von Kindern, keine Figuren oder Layouts anderer Accounts nachbauen.
  - Vor jeder Übergabe jedes Cover im Rasterausschnitt jeder Plattform prüfen (YouTube App und Web 2:3, Instagram, Facebook, TikTok 3:4, LinkedIn): Logo, Frage und Gesichter nur zwischen 260 und 1660 px bei 1080×1920.
- YouTube-Titel enden immer mit `#shorts #eltern #kita` (Person 22.12.2026), zusammen höchstens 100 Zeichen.
- Jedes Video endet mit „Folg uns für mehr Kitawissen.“, die Stimme fällt dabei am Ende (Person 19.12.2026).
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
