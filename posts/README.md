# Posts

Jeder Ordner ist ein Post: `post.json` plus Medien (Bilder als JPG, Videos als MP4).

- `approved` wird erst auf `true` gesetzt, wenn im Chat „passt“ kam.
- `publish_at` ist die Zeit in UTC (19:30 Berlin im Winter = 18:30 UTC).
- `type`: `reel`, `carousel` (Feld `images`: Liste aus `{"file": "...jpg", "alt": "..."}`) oder `image`.
- Nach dem Posten steht das Ergebnis unter `status`. Ordner mit `_` am Anfang sind Beispiele.

## YouTube (erst aktiv, wenn `youtube` in `platforms` steht und der YouTube-Zugang eingetragen ist)

- `youtube.title`, `youtube.description`, `youtube.tags`: Texte für das Short.
- `youtube.thumbnail` (optional): Vorschaubild im Post-Ordner (JPG/PNG, unter 2 MB). Fehlt es, nimmt der Upload `cover`.
- `youtube.comment` (optional): wird als erster Kommentar gesetzt. Anpinnen geht per Schnittstelle nicht, das passiert in YouTube Studio.
- `youtube.playlist_id` (optional): Playlist der Serie. Fehlt es, nimmt der Upload die Playlist aus `posts/playlists.json` passend zum Ordnernamen (`<datum>-<serie>-…`). Eine neue Serie braucht einen Eintrag in `SERIES` in `scripts/yt_setup.py` und einen Lauf von `yt_setup.yml` (erst `apply=0`, dann `apply=1`).
- Der Upload kennzeichnet jedes Video als KI-verändert (`containsSyntheticMedia`), weil die Stimme geklont ist.
- YouTube geht zur selben Uhrzeit raus wie Instagram und Facebook (`publish_at`).
- Vorprüfung in `publish.py`: Titel vorhanden und höchstens 100 Zeichen, Tags zusammen höchstens 450 Zeichen, kein `<` oder `>`, Vorschaubild vorhanden und unter 2 MB, Video vorhanden. Sonst wird YouTube ausgelassen (Status `failed`, Grund im Status), IG und FB laufen normal.
- Ein YouTube-Upload wird nie automatisch wiederholt. Steht `failed` im Status, erst auf dem Kanal nachsehen, ob das Video trotzdem da ist.

## Abend-Story (ab Paket 28.12.2026)

Eigener Post-Ordner `posts/<datum>-story-<thema>/` mit `story.jpg` (1080x1920) und:

```json
{
  "type": "story",
  "publish_at": "2026-12-28T18:30:00+00:00",
  "platforms": ["instagram", "facebook"],
  "images": [{"file": "story.jpg"}],
  "story_variante": "A",
  "reel": "2026-12-28-<reel-ordner>",
  "approved": false
}
```

Bild bauen: `python3 tools/abend_story/story.py posts/<reel-ordner> A|B|C posts/<story-ordner>/story.jpg`.
Kein Text, kein erster Kommentar, keine Sticker (die Schnittstelle kann keine). Eine Story wird nach einem Fehler nie automatisch wiederholt.

Story-Zahlen: Jeder Posting-Lauf holt für Storys, die 6 bis 23,75 Stunden alt sind, die Instagram-Zahlen nach `status.instagram.insights` (reach, views, total_interactions, profile_visits, follows, replies, shares, navigation). Meta liefert sie nur 24 Stunden lang. `replies` ist in Europa immer 0: die Antwortzahl aus der App kommt als `antworten_app` in die post.json der Story (Person liefert eine Zahl pro Tag; Entscheidung 18.12., Zahlen offen im Repo).
