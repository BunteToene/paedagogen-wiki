"""Setzt das Vorschaubild (cover.jpg) bei schon hochgeladenen oder vorab geplanten Shorts neu
(Person 22.12.2026: Szenen-Cover ab 23.12. auch bei den schon geplanten Shorts).

python scripts/yt_vorschaubild.py <post-ordner>,<post-ordner>   (POSTS mit Komma getrennt)
Ändert nur das Vorschaubild, lädt kein Video hoch und schreibt nichts in post.json. Das hochkante
Shorts-Bild im Kanal-Raster setzt die Schnittstelle nicht, das macht die Person in der YouTube-App.
"""
import json
import sys

import publish as P
import requests


def main(ids: list[str]) -> int:
    auth = {"Authorization": f"Bearer {P.yt_access_token()}"}
    fehler = 0
    for pid in ids:
        post = json.loads((P.POSTS / pid / "post.json").read_text(encoding="utf-8"))
        vid = post.get("status", {}).get("youtube", {}).get("video_id")
        bild = P.POSTS / pid / (post.get("youtube", {}).get("thumbnail") or "cover.jpg")
        if not vid:
            print(f"{pid}: kein Video auf YouTube, nichts getan")
            continue
        try:
            P.check(requests.post("https://www.googleapis.com/upload/youtube/v3/thumbnails/set",
                                  params={"videoId": vid}, headers={**auth, "Content-Type": "image/jpeg"},
                                  data=bild.read_bytes(), timeout=P.TIMEOUT), "YT Vorschaubild")
            print(f"{pid}: Vorschaubild gesetzt ({vid})")
        except (P.PublishError, requests.RequestException, OSError) as e:
            fehler += 1
            print(f"{pid}: FEHLER {P.scrub(str(e))[:200]}")
    return 1 if fehler else 0


if __name__ == "__main__":
    sys.exit(main([s.strip() for s in sys.argv[1].split(",") if s.strip()]))
