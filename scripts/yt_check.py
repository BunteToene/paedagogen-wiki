"""Nur lesen: Zustand der eigenen YouTube-Shorts der letzten Tage (Sichtbarkeit, Verarbeitung, für Kinder,
Einschränkungen, Aufrufe). Ändert nichts. Aufruf über .github/workflows/yt_check.yml."""
import datetime as dt
import json
import os
import pathlib
import sys

sys.path.insert(0, os.path.dirname(__file__))
from yt_stats import API, get, token  # noqa: E402

POSTS = pathlib.Path(__file__).resolve().parent.parent / "posts"
DAYS = int(os.environ.get("DAYS", "8"))


def main():
    auth = {"Authorization": f"Bearer {token()}"}
    since = (dt.date.today() - dt.timedelta(days=DAYS)).isoformat()
    ids = {}
    for pj in sorted(POSTS.glob("*/post.json")):
        if pj.parent.name[:10] < since:
            continue
        y = json.loads(pj.read_text(encoding="utf-8")).get("status", {}).get("youtube", {})
        if y.get("video_id"):
            ids[y["video_id"]] = (pj.parent.name, "vorab" if y.get("vorab") or y.get("state") == "scheduled" else "direkt")
    now = dt.datetime.now(dt.timezone.utc)
    idl = list(ids)
    for i in range(0, len(idl), 50):
        d, err = get(f"{API}/videos", auth, part="snippet,status,statistics,contentDetails,processingDetails",
                     id=",".join(idl[i:i + 50]))
        if err:
            print("Fehler:", err)
            continue
        for it in d.get("items", []):
            s, st, cd, pr, sn = it["status"], it.get("statistics", {}), it["contentDetails"], it.get("processingDetails", {}), it["snippet"]
            pub = dt.datetime.fromisoformat(sn["publishedAt"].replace("Z", "+00:00"))
            name, art = ids[it["id"]]
            print(f"{name} | {art} | {it['id']} | online seit {(now - pub).total_seconds() / 3600:.1f} h | "
                  f"Aufrufe {st.get('viewCount')} Likes {st.get('likeCount')} | {s.get('privacyStatus')} "
                  f"upload={s.get('uploadStatus')} kids={s.get('madeForKids')}/{s.get('selfDeclaredMadeForKids')} "
                  f"synth={s.get('containsSyntheticMedia')} publishAt={s.get('publishAt')} | dauer={cd.get('duration')} "
                  f"defn={cd.get('definition')} rating={cd.get('contentRating')} region={cd.get('regionRestriction')} | "
                  f"processing={pr.get('processingStatus')} | publishedAt={sn['publishedAt']} kat={sn.get('categoryId')} "
                  f"lang={sn.get('defaultAudioLanguage')}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
