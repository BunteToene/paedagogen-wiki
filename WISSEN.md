# Wissen: Pädagogen-Wiki

Spiegel der Akte „Pädagogen-Wiki“ (Projekt-Zentrale), ohne interne Angaben. Stand: 16.12.2026.

## Ziel
Ein Social-Media-Account für Kita-Fachwissen mit stetig wachsender Reichweite auf Instagram, Facebook, YouTube Shorts, TikTok und LinkedIn.

## So läuft es
- Jeder Post liegt in `posts/<datum>-<thema>/` mit `post.json` und Medien. Muster: `posts/_beispiel/`.
- `scripts/publish.py` veröffentlicht auf Instagram, Facebook und YouTube, wenn `approved` true ist und `publish_at` erreicht ist. Ergebnisse stehen in `post.json` unter `status`. Eine Sperre (`claim`) verhindert Doppel-Posts.
- `.github/workflows/publish.yml` läuft per Zeitplan (alle 15 Minuten, dazu stündlich) und per Hand (`workflow_dispatch`). GitHub lässt geplante Läufe manchmal aus; geplante Aufgaben in Claude starten deshalb kurz vor jedem Termin selbst einen Lauf.
- Beim Hochladen setzt das System auf Facebook und Instagram einen ersten Kommentar (Frage).
- YouTube und TikTok (Videos, Texte, Vorschaubilder) und LinkedIn lädt die Person von Hand hoch; die Texte kommen als Kopierblöcke.
- `.github/workflows/stats.yml` holt die Zahlen; `tools/dashboard_offline.py` und `tools/zahlen_excel.py` bauen Dashboard und Excel.
- Videos: `tools/reel2/` (Reels mit Wort-für-Wort-Untertiteln), Wochenpakete nach Vorlage `tools/woche_kw*.py` bzw. `tools/paket_kw*.py`.
- GitHub Pages liefert Impressum, Datenschutz und die Medien für Instagram und Facebook aus.

## Abläufe
- Donnerstag: Wochenpaket für die kommende Woche (14 Posts, Freigabe in einem Schritt).
- Montag: Analyse der Zahlen, Lehren in `erfolgsregeln.md` Teil 8; wöchentlicher Kontrolleur prüft Pünktlichkeit und Aufgaben.
