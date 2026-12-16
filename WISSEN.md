# Wissen Pädagogen-Wiki
Spiegel der Akte (Ziel, Stand, Wo liegt was), ohne interne Angaben. Stand: 16.12.2026 (abends).

## Ziel
Kurze Kita-Wissensvideos für Erzieher:innen, Eltern und Kita-Teams. Ein Jahr lang jeden Tag posten (Start 26.11.2026), alle Zahlen je Post dokumentieren, jede Woche auswerten und verbessern. Kostenloses Wachstum, 0 € im Monat.

## Plattformen
- Instagram + Facebook: Reels, automatisch über GitHub Actions (`publish.yml`, Zeitplan + manueller Start). Gesteuert über die Liste `platforms` in post.json; alle echten Posts haben `["instagram", "facebook"]`.
- YouTube Shorts, TikTok, LinkedIn: Person lädt selbst hoch und plant die Zeiten ein. Der YouTube-Upload im Code ist nicht eingeschaltet.

## Aufbau des Repos
- `posts/<datum>-<thema>/`: `post.json` (Texte, `platforms`, `publish_at`, `approved`, `first_comment`, `status`), `spec.json` (Inhalt fürs Video), `video.mp4`, `cover.jpg`. Muster: `posts/_beispiel/` (dort `youtube` aus `platforms` entfernen).
- `scripts/publish.py`: postet fällige, freigegebene Posts (wartet bis zur genauen Minute, Sperre `claim` gegen Doppel-Posts, 1 Versuch für den ersten Kommentar, setzt IG-Cover und FB-Vorschaubild).
- `scripts/stats.py` (`stats.yml`): holt Zahlen von Instagram und Facebook und schreibt sie ins Log der Actions. YouTube-, TikTok- und LinkedIn-Zahlen kommen aus Screenshots der Person.
- `tools/reel2/`: Video-Werkzeug (Reel v2: Hook, Untertitel Wort für Wort, Karten, Musik). `build.py <postdir>`; Stimme über `tts_clone.py` (Klon-Modus) bzw. `tts.py`.
- `tools/yt_thumb.py`: YouTube-Vorschaubild mit großer Frage; `kid_thumb()` mit gezeichnetem Kind (`tools/kind_cover/`).
- `tools/woche_kw*.py`, `tools/paket_kw*.py`: Generator für ein Wochenpaket (Vorlage für neue Wochen) und Paket-Ordner mit Excel.
- `tools/zahlen_excel.py`, `tools/dashboard_offline.py`: Zahlen-Excel und Offline-Dashboard aus einem Dashboard-Export.
- `index.html`: Impressum-Seite (GitHub Pages, noindex).

## Wichtige Abläufe
- **Donnerstag:** Wochenpaket für Mo–So bauen (14 Reels), prüfen, mit `approved: false` pushen, eine Freigabe-Karte. Nach Freigabe `approved: true`.
- **Montag:** Wochenanalyse aller Plattformen, Lehren in erfolgsregeln.md Teil 8; Kontrolleur prüft Pünktlichkeit und geplante Aufgaben.
- **Täglich:** „Pünktlich-Start“ startet `publish.yml` einige Minuten vor jedem Termin, weil der GitHub-Zeitplan seit 13.12.2026 oft stundenlang ausfällt; 3 Minuten nach dem Termin wird der Status geprüft.
- Jedes Video vor Auslieferung prüfen: Lautstärke messen (nicht stumm), gesprochenen Text per Whisper abschreiben und Sinn prüfen, Einzelbilder und Untertitel-Bildreihe ansehen, jedes Vorschaubild groß ansehen.

## Offene technische Fragen
- Erledigt 16.12.2026: Das automatisch gesetzte Vorschaubild kommt auf Instagram und Facebook richtig an (von der Person geprüft).
- Weitere offene Fragen stehen in der Akte (nicht öffentlich).
