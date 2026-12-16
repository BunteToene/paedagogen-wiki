# Wissen: Pädagogen-Wiki

Spiegel der Akte „Pädagogen-Wiki“ (Projekt-Zentrale), ohne interne Angaben. Stand: 16.12.2026.

## Ziel
Ein Social-Media-Account für Kita-Fachwissen mit stetig wachsender Reichweite auf Instagram, Facebook, YouTube Shorts, TikTok und LinkedIn.

## So läuft es
- Jeder Post liegt in `posts/<datum>-<thema>/` mit `post.json` und Medien.
- `scripts/publish.py` veröffentlicht, wenn `approved` true ist und `publish_at` erreicht ist, auf den Plattformen in der Liste `platforms` der post.json. Alle echten Posts haben `["instagram", "facebook"]`. Ein YouTube-Upload ist im Code vorhanden, aber nicht eingeschaltet: `youtube` nur nach ausdrücklicher Entscheidung in `platforms` eintragen. Achtung: Das Muster `posts/_beispiel/post.json` enthält `youtube`, beim Kopieren entfernen.
- Ergebnisse stehen in `post.json` unter `status`. Eine Sperre (`claim`) verhindert Doppel-Posts.
- `.github/workflows/publish.yml` läuft per Zeitplan (alle 15 Minuten, dazu stündlich) und per Hand (`workflow_dispatch`). GitHub lässt geplante Läufe manchmal aus; geplante Aufgaben in Claude starten deshalb kurz vor jedem Termin selbst einen Lauf.
- Erster Kommentar: Steht `first_comment` in der post.json, setzt publish.py ihn auf Instagram und Facebook mit genau einem Versuch (meist eine Frage oder ein Tipp). Instagram meldet dabei manchmal einen Fehler, obwohl der Kommentar erscheint: nie wiederholen, sonst steht er doppelt da.
- YouTube Shorts, TikTok und LinkedIn lädt die Person von Hand hoch; Videos, Vorschaubilder und Texte kommen als Anhänge und Kopierblöcke.
- Zahlen: `.github/workflows/stats.yml` schreibt Instagram- und Facebook-Zahlen ins Log der Actions. `tools/dashboard_offline.py` und `tools/zahlen_excel.py` bauen Dashboard und Excel aus einem Dashboard-Export; YouTube-, TikTok- und LinkedIn-Zahlen kommen aus Screenshots der Person.
- Videos: `tools/reel2/` (Reels mit Wort-für-Wort-Untertiteln), Wochenpakete nach den Vorlagen in `tools/`.
- GitHub Pages liefert Impressum, Datenschutz und die Medien für Instagram und Facebook aus. Auch diese drei Dateien sind dadurch öffentlich lesbar.

## Abläufe
- Donnerstag: Wochenpaket für die kommende Woche (14 Posts), `approved` erst nach ausdrücklicher Freigabe der Person.
- Montag: Analyse der Zahlen, Lehren in `erfolgsregeln.md` Teil 8; wöchentlicher Kontrolleur prüft Pünktlichkeit und Aufgaben.
