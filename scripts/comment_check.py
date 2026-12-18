"""Erstkommentare prüfen (Wunsch der Person 18.12.2026): unter jedem veröffentlichten Video genau 1 eigener Kommentar.

APPLY=0: nur zählen. APPLY=1: fehlende ergänzen (genau 1 Versuch, nie wiederholen) und eigene Doppel löschen
(der älteste eigene Kommentar bleibt). Fremde Kommentare werden nie angefasst und nicht ins Log geschrieben.
Läuft über .github/workflows/comment_check.yml.
"""
import json
import os
import pathlib
import sys

import requests

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import yt_setup  # noqa: E402
from yt_stats import API, get, token  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
POSTS = ROOT / "posts"
GRAPH = f"https://graph.facebook.com/{os.environ.get('GRAPH_VERSION', 'v27.0')}"
APPLY = os.environ.get("APPLY") == "1"
T = 60


def meta_get(path, **params):
    r = requests.get(f"{GRAPH}/{path}", params={**params, "access_token": os.environ["META_PAGE_TOKEN"]}, timeout=T)
    r.raise_for_status()
    return r.json()


def meta_all(path, **params):
    out, d = [], meta_get(path, **params)
    while True:
        out += d.get("data", [])
        nxt = d.get("paging", {}).get("next")
        if not nxt:
            return out
        d = requests.get(nxt, timeout=T).json()


def fix(label, own, text, create, delete):
    """own = Liste eigener Kommentare (älteste zuerst)."""
    n = len(own)
    if n == 1:
        return "ok"
    if n == 0:
        if not text:
            print(f"  {label}: 0 eigene Kommentare, kein Text im Post hinterlegt")
            return "fehlt"
        if APPLY:
            try:
                create(text)
                print(f"  {label}: 0 -> Kommentar ergänzt")
                return "ergänzt"
            except Exception as e:  # nie wiederholen: Instagram legt ihn manchmal trotz Fehler an
                print(f"  {label}: 0 -> Ergänzen gemeldet Fehler ({str(e)[:120]}), nicht wiederholt")
                return "fehler"
        print(f"  {label}: 0 eigene Kommentare (würde ergänzt)")
        return "fehlt"
    extra = own[1:]
    if APPLY:
        for c in extra:
            try:
                delete(c)
            except Exception as e:
                print(f"  {label}: Löschen fehlgeschlagen ({str(e)[:120]})")
        print(f"  {label}: {n} -> {len(extra)} doppelte eigene gelöscht")
        return "bereinigt"
    print(f"  {label}: {n} eigene Kommentare (würde {len(extra)} löschen)")
    return "doppelt"


def main():
    print("Modus:", "AUSFÜHREN" if APPLY else "nur prüfen")
    summary = {}
    ig_user = os.environ.get("IG_USER_ID")
    page = os.environ.get("FB_PAGE_ID")
    ig_name = meta_get(ig_user, fields="username").get("username") if ig_user else None
    posts = []
    for pj in sorted(POSTS.glob("2026-*/post.json")):
        d = json.loads(pj.read_text(encoding="utf-8"))
        if d.get("approved"):
            posts.append((pj.parent.name, d))

    print("\nInstagram / Facebook:")
    for pid, d in posts:
        st, text = d.get("status", {}), d.get("first_comment")
        ig = st.get("instagram", {})
        if ig.get("state") == "done" and ig.get("media_id"):
            mid = ig["media_id"]
            try:
                cs = meta_all(f"{mid}/comments", fields="id,username,timestamp")
                own = sorted([c for c in cs if c.get("username") == ig_name], key=lambda c: c.get("timestamp", ""))
                r = fix(f"IG {pid}", own, text,
                        lambda t, m=mid: requests.post(f"{GRAPH}/{m}/comments", params={
                            "message": t, "access_token": os.environ["META_PAGE_TOKEN"]}, timeout=T).raise_for_status(),
                        lambda c: requests.delete(f"{GRAPH}/{c['id']}", params={
                            "access_token": os.environ["META_PAGE_TOKEN"]}, timeout=T).raise_for_status())
            except Exception as e:
                print(f"  IG {pid}: nicht lesbar ({str(e)[:100]})")
                r = "nicht lesbar"
            summary[("instagram", r)] = summary.get(("instagram", r), 0) + 1
        fb = st.get("facebook", {})
        oid = fb.get("video_id") or fb.get("post_id")
        if fb.get("state") == "done" and oid:
            try:
                cs = meta_all(f"{oid}/comments", fields="id,from,created_time")
                own = sorted([c for c in cs if (c.get("from") or {}).get("id") == page],
                             key=lambda c: c.get("created_time", ""))
                r = fix(f"FB {pid}", own, text,
                        lambda t, o=oid: requests.post(f"{GRAPH}/{o}/comments", params={
                            "message": t, "access_token": os.environ["META_PAGE_TOKEN"]}, timeout=T).raise_for_status(),
                        lambda c: requests.delete(f"{GRAPH}/{c['id']}", params={
                            "access_token": os.environ["META_PAGE_TOKEN"]}, timeout=T).raise_for_status())
            except Exception as e:
                print(f"  FB {pid}: nicht lesbar ({str(e)[:100]})")
                r = "nicht lesbar"
            summary[("facebook", r)] = summary.get(("facebook", r), 0) + 1

    print("\nYouTube:")
    auth = {"Authorization": f"Bearer {token()}"}
    ch, _ = get(f"{API}/channels", auth, part="contentDetails", mine="true")
    me = ch["items"][0]["id"]
    uploads = ch["items"][0]["contentDetails"]["relatedPlaylists"]["uploads"]
    vids, page_tok = [], None
    for _ in range(6):
        pl, _ = get(f"{API}/playlistItems", auth, part="contentDetails,snippet", playlistId=uploads,
                    maxResults=50, pageToken=page_tok)
        for it in (pl or {}).get("items", []):
            vids.append((it["contentDetails"]["videoId"], it["contentDetails"].get("videoPublishedAt", "")[:10],
                         it["snippet"]["title"]))
        page_tok = (pl or {}).get("nextPageToken")
        if not page_tok:
            break
    public = set()
    for i in range(0, len(vids), 50):
        v, _ = get(f"{API}/videos", auth, part="status", id=",".join(x[0] for x in vids[i:i + 50]))
        public |= {it["id"] for it in (v or {}).get("items", []) if it["status"]["privacyStatus"] == "public"}
    skipped = [t for v_, _, t in vids if v_ not in public]
    vids = [x for x in vids if x[0] in public]
    print(f"  {len(skipped)} noch nicht öffentliche Videos übersprungen (geplant oder privat)")
    import datetime as dt
    import difflib
    cand = []
    for pid, d in posts:
        y = d.get("youtube") or {}
        cand.append((d.get("publish_at", "")[:10], yt_setup.norm(y.get("title") or (d.get("caption") or "").split("\n")[0]),
                     y.get("comment") or d.get("first_comment")))
    for vid, day, title in vids:
        best = (0, None)
        for pday, ptitle, ctext in cand:
            if day and pday and abs((dt.date.fromisoformat(pday) - dt.date.fromisoformat(day)).days) > 3:
                continue
            r = difflib.SequenceMatcher(None, yt_setup.norm(title), ptitle).ratio()
            if r > best[0]:
                best = (r, ctext)
        text = best[1] if best[0] >= 0.6 else None
        threads, _ = get(f"{API}/commentThreads", auth, part="snippet", videoId=vid, maxResults=100)
        own = [t for t in (threads or {}).get("items", [])
               if t["snippet"]["topLevelComment"]["snippet"].get("authorChannelId", {}).get("value") == me]
        own.sort(key=lambda t: t["snippet"]["topLevelComment"]["snippet"]["publishedAt"])

        def create(t, v=vid):
            r = requests.post(f"{API}/commentThreads", params={"part": "snippet"}, headers=auth, timeout=T,
                              json={"snippet": {"videoId": v, "topLevelComment": {"snippet": {"textOriginal": t}}}})
            r.raise_for_status()

        def delete(c):
            requests.delete(f"{API}/comments", params={"id": c["snippet"]["topLevelComment"]["id"]},
                            headers=auth, timeout=T).raise_for_status()
        r = fix(f"YT {title[:55]}", own, text, create, delete)
        summary[("youtube", r)] = summary.get(("youtube", r), 0) + 1

    print("\nZusammenfassung:")
    for (pl, r), n in sorted(summary.items()):
        print(f"  {pl}: {r} {n}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
