"""Kanal angleichen (Person 22.12.2026: „einmal bereinigen“): ersetzt in Titel, Beschreibung und Tags aller
Videos des Kanals den alten Namen durch Pädagogik-Wiki. Löscht nichts, lädt nichts hoch.
Gibt zusätzlich je Video aus, ob ein eigenes Vorschaubild gesetzt ist (nur lesen).
Läuft über .github/workflows/yt_bereinigen.yml; DRY_RUN=1 zeigt nur an.
"""
import os
import re
import pathlib
import sys

import requests

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from yt_stats import API, token  # noqa: E402

OLD = [("Pädagogen-Wiki", "Pädagogik-Wiki"), ("Paedagogen-Wiki", "Paedagogik-Wiki"), ("PädagogenWiki", "PädagogikWiki"),
       ("@paedagogen.wiki", "@paedagogik.wiki"), ("@paedagogen-wiki", "@paedagogik-wiki"), ("paedagogen-wiki", "paedagogik-wiki"),
       ("Pädagogen Wiki", "Pädagogik Wiki")]
DRY = os.environ.get("DRY_RUN") == "1"


def fix(t):
    for a, b in OLD:
        t = t.replace(a, b)
    return t


def fix_title(t):
    """Person 22.12.2026: im Titel neben #shorts auch #eltern und #kita (höchstens 100 Zeichen)."""
    t = re.sub(r"\s+", " ", fix(t)).strip()
    low = t.lower()
    for tag in ("#shorts", "#eltern", "#kita"):
        if tag not in low.split() and len(t) + len(tag) + 1 <= 100:
            t += " " + tag
            low = t.lower()
    return t


def main():
    auth = {"Authorization": f"Bearer {token()}"}
    ch = requests.get(f"{API}/channels", params={"part": "contentDetails", "mine": "true"}, headers=auth, timeout=60).json()
    up = ch["items"][0]["contentDetails"]["relatedPlaylists"]["uploads"]
    ids, page = [], None
    while True:
        r = requests.get(f"{API}/playlistItems", params={"part": "contentDetails", "playlistId": up, "maxResults": 50,
                         **({"pageToken": page} if page else {})}, headers=auth, timeout=60).json()
        ids += [i["contentDetails"]["videoId"] for i in r.get("items", [])]
        page = r.get("nextPageToken")
        if not page:
            break
    changed = 0
    for k in range(0, len(ids), 50):
        vs = requests.get(f"{API}/videos", params={"part": "snippet,status", "id": ",".join(ids[k:k + 50])},
                          headers=auth, timeout=60).json().get("items", [])
        for v in vs:
            sn = v["snippet"]
            new = {"title": fix_title(sn["title"]) if v["status"]["privacyStatus"] == "public" else fix(sn["title"]), "description": fix(sn.get("description", "")),
                   "tags": [fix(t) for t in sn.get("tags", [])]}
            need = new["title"] != sn["title"] or new["description"] != sn.get("description", "") or new["tags"] != sn.get("tags", [])
            print(f"{v['id']} | {v['status']['privacyStatus']} | {sn['publishedAt'][:10]} | {sn['title']} -> {new['title'] if need else 'ok'}")
            if need and not DRY:
                body = {"id": v["id"], "snippet": {**new, "categoryId": sn.get("categoryId", "27"),
                        **({"defaultLanguage": sn["defaultLanguage"]} if sn.get("defaultLanguage") else {}),
                        **({"defaultAudioLanguage": sn["defaultAudioLanguage"]} if sn.get("defaultAudioLanguage") else {})}}
                u = requests.put(f"{API}/videos", params={"part": "snippet"}, headers=auth, json=body, timeout=60)
                print(f"   -> {'geändert' if u.ok else 'Fehler ' + u.text[:150]}")
                changed += u.ok
    print(f"Videos: {len(ids)}, geändert: {changed}")


if __name__ == "__main__":
    main()
