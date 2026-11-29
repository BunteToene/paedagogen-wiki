#!/usr/bin/env python3
"""Nur lesen: Top-Beiträge zu Hashtags aus der Nische (Instagram Hashtag-Suche).
Instagram erlaubt höchstens 30 verschiedene Hashtags pro 7 Tage, darum wenige Tags.
Aufruf (in GitHub Actions): HASHTAGS="kita,erzieherin" python scripts/hashtags.py
"""
import os
import sys

import requests

GRAPH = "https://graph.facebook.com/" + os.environ.get("GRAPH_VERSION", "v27.0")
TOKEN = os.environ["META_PAGE_TOKEN"]
IG = os.environ["IG_USER_ID"]


def get(path, **params):
    params["access_token"] = TOKEN
    r = requests.get(f"{GRAPH}/{path}", params=params, timeout=60)
    data = r.json() if r.content else {}
    if r.status_code >= 400 or "error" in data:
        return None, str(data.get("error", {}).get("message", r.status_code)).replace(TOKEN, "***")
    return data, None


def main():
    tags = [t.strip().lstrip("#") for t in os.environ.get("HASHTAGS", "kita").split(",") if t.strip()]
    for tag in tags[:5]:
        d, e = get("ig_hashtag_search", user_id=IG, q=tag)
        if e:
            print(f"#{tag}: Suche nicht möglich ({e})")
            continue
        hid = d["data"][0]["id"]
        for edge in ("top_media",):
            m, e = get(f"{hid}/{edge}", user_id=IG, limit=25,
                       fields="media_type,media_product_type,like_count,comments_count,permalink,caption,timestamp")
            if e:
                print(f"#{tag} {edge}: nicht lesbar ({e})")
                continue
            items = sorted(m.get("data", []), key=lambda x: (x.get("like_count") or 0), reverse=True)
            print(f"#{tag} {edge}: {len(items)} Beiträge")
            for x in items:
                cap = (x.get("caption") or "").replace("\n", " / ")[:220]
                print(f"  {x.get('media_product_type')}/{x.get('media_type')} Likes {x.get('like_count')} "
                      f"Komm. {x.get('comments_count')} {x.get('permalink')} | {cap}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
