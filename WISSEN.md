# Wissen Pädagogen-Wiki
Spiegel der Akte (Ziel, Stand, Wo liegt was), ohne interne Angaben. Stand: 22.12.2026.

Marke seit 22.12.2026: Pädagogik-Wiki (vorher Pädagogen-Wiki). Repo paedagogik-wiki, Medien unter buntetoene.github.io/paedagogik-wiki/posts.

## Ziel
Kurze Kita-Wissensvideos für Erzieher:innen, Eltern und Kita-Teams. Ein Jahr lang jeden Tag posten (Start 26.11.2026), alle Zahlen je Post dokumentieren, jede Woche auswerten und verbessern. Kostenloses Wachstum, 0 € im Monat.

## Plattformen
- Instagram + Facebook: Reels, automatisch über GitHub Actions (`publish.yml`, Zeitplan + manueller Start). Gesteuert über die Liste `platforms` in post.json.
- YouTube Shorts: ab dem Paket 21.12.2026 automatisch über denselben Weg (`youtube` in `platforms`, Feld `youtube` in post.json). Eigener Google-Zugang (OAuth-App „In Produktion“, Refresh-Token als GitHub-Secret), Upload öffentlich, KI-Kennzeichnung, Vorschaubild nur bei telefonbestätigtem Kanal. Einrichtung: Claude Doc „YouTube-Zugang einrichten“. Zugang am 17.12.2026 eingetragen und per stats.yml-Lauf geprüft (Kanal und Zahlen je Video gelesen). Posts bis 20.12. ohne `youtube` in `platforms`: die lädt die Person noch selbst hoch.
- TikTok, LinkedIn: Person lädt selbst hoch und plant die Zeiten ein (Prüfung 17.12.2026: TikTok erlaubt ungeprüften Apps nur private Posts, LinkedIn nur registrierten Firmen-Apps mit Prüfung).

## Aufbau des Repos
- `posts/<datum>-<thema>/`: `post.json` (Texte, `platforms`, `publish_at`, `approved`, `first_comment`, `status`), `spec.json` (Inhalt fürs Video), `video.mp4`, `cover.jpg`. Muster: `posts/_beispiel/`.
- `scripts/publish.py`: postet fällige, freigegebene Posts (wartet bis zur genauen Minute, Sperre `claim` gegen Doppel-Posts, 1 Versuch für den ersten Kommentar, setzt IG-Cover und FB-Vorschaubild).
- `scripts/stats.py` und `scripts/yt_stats.py` (`stats.yml`): holen Zahlen von Instagram, Facebook und YouTube (je Video 28 Tage: Aufrufe, Ø Wiedergabe, % angesehen, Herkunft, Suchwörter) und schreiben sie ins Log der Actions. TikTok- und LinkedIn-Zahlen kommen aus Exporten der Person.
- `scripts/yt_setup.py` (`yt_setup.yml`, nur von Hand starten): legt Playlists je Serie an, sortiert Shorts ein und setzt Kanalbeschreibung und Schlagwörter (Person 17.12.2026). `posts/playlists.json` = Serie → Playlist.
- `publish.yml` mit `check=1`: prüft nur die Verbindungen (Meta und YouTube), postet nichts.
- `tools/reel2/`: Video-Werkzeug (Reel v2: Hook, Untertitel Wort für Wort, Karten, Musik). `build.py <postdir>`; Stimme über `tts_clone.py` (Klon-Modus) bzw. `tts.py`.
- `tools/yt_thumb.py`: altes YouTube-Vorschaubild, nicht mehr verwenden. Seit dem Paket 21.12.2026 ist `cover.jpg` das eine Cover für alle Plattformen.
- `tools/kind_cover/szene.js`: Cover mit Szene (Standard ab 23.12.2026), Figuren in `figuren.js`, Szenen je Paket in `szenen_kw<Woche>.js`. Aufruf: `node tools/kind_cover/szene.js <szenen-datei> <ausgabeordner>`.
- `scripts/yt_vorschaubild.py` (Ablauf `yt_vorschaubild.yml`): setzt cover.jpg bei schon hochgeladenen oder geplanten Shorts neu als Vorschaubild.
- `tools/woche_kw*.py`, `tools/paket_kw*.py`: Generator für ein Wochenpaket (Vorlage für neue Wochen) und Paket-Ordner mit Excel.
- `tools/zahlen_excel.py`, `tools/dashboard_offline.py`: Zahlen-Excel und Offline-Dashboard aus einem Dashboard-Export. Im Zahlen-Dashboard muss das Feld `format` bei Karussells mit „Karussell“ beginnen (z. B. „Karussell 7 Folien“, Karussell-Test ab 28.12.), sonst zählt das Board sie als Bild.
- `index.html`: Impressum-Seite (GitHub Pages, noindex).

## Wichtige Abläufe
- **Donnerstag:** Wochenpaket für Mo–So bauen (14 Reels), prüfen, mit `approved: false` pushen, eine Freigabe-Karte. Nach Freigabe `approved: true`.
- **Montag:** Wochenanalyse aller Plattformen, Lehren in erfolgsregeln.md Teil 8; Kontrolleur prüft Pünktlichkeit und geplante Aufgaben.
- **Täglich:** „Pünktlich-Start“ startet `publish.yml` einige Minuten vor jedem Termin, weil der GitHub-Zeitplan seit 13.12.2026 oft stundenlang ausfällt; 3 Minuten nach dem Termin wird der Status geprüft.
- Jedes Video vor Auslieferung prüfen: Lautstärke messen (nicht stumm), gesprochenen Text per Whisper abschreiben und Sinn prüfen, Einzelbilder und Untertitel-Bildreihe ansehen, jedes Vorschaubild groß ansehen.

## Offene technische Fragen
- Erledigt 16.12.2026: Das automatisch gesetzte Vorschaubild kommt auf Instagram und Facebook richtig an (von der Person geprüft).
- Weitere offene Fragen stehen in der Akte (nicht öffentlich).
