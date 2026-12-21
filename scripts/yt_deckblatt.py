"""Playlist-Deckblätter (Person 18.12.2026): je Serie ein 4-s-Video, nicht gelistet, an Platz 1 der Playlist.

Läuft über .github/workflows/yt_deckblatt.yml. Merkt sich erledigte Schritte in posts/_deckblaetter/status.json,
damit ein zweiter Lauf nichts doppelt hochlädt (Upload wird nie wiederholt, wenn eine video_id existiert).
"""
import json
import pathlib
import sys

import requests

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from yt_setup import SERIES  # noqa: E402
from yt_stats import API, token  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
DIR = ROOT / "posts" / "_deckblaetter"
STATE = DIR / "status.json"


def save(st):
    STATE.write_text(json.dumps(st, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main():
    playlists = json.loads((ROOT / "posts" / "playlists.json").read_text(encoding="utf-8"))
    st = json.loads(STATE.read_text(encoding="utf-8")) if STATE.exists() else {}
    auth = {"Authorization": f"Bearer {token()}"}
    for key, (name, desc) in SERIES.items():
        s = st.setdefault(key, {})
        if s.get("upload_failed"):
            print(f"{name}: früherer Upload-Fehler, nicht wiederholt (erst auf dem Kanal prüfen)")
            continue
        if not s.get("video_id"):
            meta = {"snippet": {"title": f"{name}: Playlist von Pädagogik-Wiki", "description": desc,
                                "categoryId": "27", "defaultLanguage": "de"},
                    "status": {"privacyStatus": "unlisted", "selfDeclaredMadeForKids": False,
                               "containsSyntheticMedia": False}}
            mp4 = DIR / f"{key}.mp4"
            init = requests.post("https://www.googleapis.com/upload/youtube/v3/videos",
                                 params={"uploadType": "resumable", "part": "snippet,status"},
                                 headers={**auth, "Content-Type": "application/json; charset=UTF-8",
                                          "X-Upload-Content-Type": "video/mp4",
                                          "X-Upload-Content-Length": str(mp4.stat().st_size)},
                                 data=json.dumps(meta), timeout=60)
            if init.status_code >= 400:
                print(f"{name}: Upload-Start HTTP {init.status_code} {init.text[:200]}")
                if "quota" in init.text.lower():
                    print("Tageskontingent erreicht, Rest beim nächsten Lauf")
                    break
                continue
            try:
                with open(mp4, "rb") as fh:
                    up = requests.put(init.headers["Location"], data=fh, headers={**auth, "Content-Type": "video/mp4"},
                                      timeout=300)
                up.raise_for_status()
                s["video_id"] = up.json()["id"]
                print(f"{name}: hochgeladen (nicht gelistet)")
            except Exception as e:
                s["upload_failed"] = str(e)[:200]
                print(f"{name}: Upload-Fehler {str(e)[:150]}")
                save(st)
                continue
            save(st)
        if not s.get("thumbnail"):
            with open(DIR / f"{key}.jpg", "rb") as fh:
                r = requests.post("https://www.googleapis.com/upload/youtube/v3/thumbnails/set",
                                  params={"videoId": s["video_id"]}, headers={**auth, "Content-Type": "image/jpeg"},
                                  data=fh, timeout=60)
            if r.ok:
                s["thumbnail"] = True
            print(f"{name}: Vorschaubild {'gesetzt' if r.ok else 'Fehler ' + r.text[:150]}")
        if not s.get("in_playlist"):
            r = requests.post(f"{API}/playlistItems", params={"part": "snippet"}, headers=auth, timeout=60,
                              json={"snippet": {"playlistId": playlists[key], "position": 0,
                                                "resourceId": {"kind": "youtube#video", "videoId": s["video_id"]}}})
            if not r.ok and "manual sorting" in r.text:
                # Playlist sortiert automatisch: ohne Platzangabe einfügen, neuestes Video steht dann meist vorn
                r = requests.post(f"{API}/playlistItems", params={"part": "snippet"}, headers=auth, timeout=60,
                                  json={"snippet": {"playlistId": playlists[key],
                                                    "resourceId": {"kind": "youtube#video", "videoId": s["video_id"]}}})
                print(f"{name}: Playlist sortiert automatisch, ohne Platz eingefügt: {'ok' if r.ok else r.text[:150]}")
            if r.ok:
                s["in_playlist"] = True
            print(f"{name}: Platz 1 der Playlist {'ok' if r.ok else 'Fehler ' + r.text[:150]}")
        save(st)
        if s.get("video_id") and not s.get("marke_paedagogik"):
            # Markenwechsel 22.12.2026 (Person 21.12.): vorhandenes Deckblatt-Video behalten, nur Titel und Vorschaubild
            # auf Pädagogik-Wiki. Kein neuer Upload, damit das YouTube-Tageskontingent für die Posts frei bleibt.
            v = requests.get(f"{API}/videos", params={"part": "snippet", "id": s["video_id"]}, headers=auth, timeout=60)
            items = v.json().get("items", []) if v.ok else []
            if items:
                sn = items[0]["snippet"]
                body = {"id": s["video_id"], "snippet": {"title": f"{name}: Playlist von Pädagogik-Wiki",
                        "description": sn.get("description", desc), "categoryId": sn.get("categoryId", "27"),
                        "defaultLanguage": sn.get("defaultLanguage", "de"), "tags": sn.get("tags", [])}}
                u = requests.put(f"{API}/videos", params={"part": "snippet"}, headers=auth, json=body, timeout=60)
                with open(DIR / f"{key}.jpg", "rb") as fh:
                    t = requests.post("https://www.googleapis.com/upload/youtube/v3/thumbnails/set",
                                      params={"videoId": s["video_id"]}, headers={**auth, "Content-Type": "image/jpeg"},
                                      data=fh, timeout=60)
                print(f"{name}: Titel {'neu' if u.ok else 'Fehler ' + u.text[:150]}, Vorschaubild {'neu' if t.ok else 'Fehler ' + t.text[:150]}")
                if u.ok and t.ok:
                    s["marke_paedagogik"] = True
            else:
                print(f"{name}: Video nicht gefunden ({v.status_code})")
            save(st)
    r = requests.get(f"{API}/playlists", params={"part": "snippet", "mine": "true", "maxResults": 50}, headers=auth, timeout=60)
    ids = {v.get("video_id"): k for k, v in st.items()}
    for pl in r.json().get("items", []):
        url = pl["snippet"].get("thumbnails", {}).get("medium", {}).get("url", "")
        shown = next((k for vid, k in ids.items() if vid and vid in url), None)
        print(f"Titelbild {pl['snippet']['title']}: {'Deckblatt' if shown else 'anderes Video'}")
        if shown:
            continue
        # Titelbild einer Playlist = erstes Video. Deckblatt an Platz 1 schieben (geht nur bei manueller Sortierung).
        it = requests.get(f"{API}/playlistItems", params={"part": "snippet", "playlistId": pl["id"], "maxResults": 50},
                          headers=auth, timeout=60).json().get("items", [])
        own = next((i for i in it if i["snippet"]["resourceId"]["videoId"] in ids), None)
        if not own:
            print("  kein Deckblatt in dieser Playlist")
            continue
        print(f"  Deckblatt steht an Platz {own['snippet'].get('position', 0) + 1} von {len(it)}")
        body = {"id": own["id"], "snippet": {"playlistId": pl["id"], "position": 0,
                                             "resourceId": own["snippet"]["resourceId"]}}
        u = requests.put(f"{API}/playlistItems", params={"part": "snippet"}, headers=auth, json=body, timeout=60)
        print(f"  an Platz 1 schieben: {'ok' if u.ok else 'Fehler ' + u.text[:200]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
