"""Ersetzt einen schon veröffentlichten YouTube-Short durch eine neue Fassung (Person 21.12.2026:
die zwei Shorts vom 21.12. löschen und mit neuem Markennamen neu hochladen).

Ablauf je Post (Ordner als Argument): neues Video hochladen wie publish.py (Titel, Text, Tags, Vorschaubild,
Kommentar, Playlist), erst danach das alte Video löschen. Der Upload wird nach einem Fehler nie wiederholt
(Status "replace_failed"); gelöscht wird nur, wenn der neue Upload geklappt hat.
Läuft über .github/workflows/yt_ersetzen.yml (workflow_dispatch, Eingabe: Post-Ordner, mit Komma getrennt).
"""
import json
import pathlib
import sys

import requests

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import publish  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent


def main(ids):
    for pid in ids:
        pj = ROOT / "posts" / pid / "post.json"
        post = json.loads(pj.read_text(encoding="utf-8"))
        st = post.setdefault("status", {}).setdefault("youtube", {})
        old = st.get("video_id")
        if st.get("replaced_from") or st.get("replace_failed"):
            print(f"{pid}: schon ersetzt oder früherer Fehler, nichts getan")
            continue
        if not old:
            print(f"{pid}: kein altes Video im Status, nichts getan")
            continue
        try:
            res = publish.yt_publish(post, pid)
        except Exception as e:
            st["replace_failed"] = publish.scrub(str(e))[:200]
            pj.write_text(json.dumps(post, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            print(f"{pid}: Upload-Fehler {st['replace_failed'][:150]}")
            continue
        new = res.get("video_id")
        print(f"{pid}: neues Video {new} ({res.get('privacy')}), Vorschaubild {res.get('thumbnail') or res.get('thumbnail_error')}")
        auth = {"Authorization": f"Bearer {publish.yt_access_token()}"}
        d = requests.delete(f"{publish.YT_API}/videos", params={"id": old}, headers=auth, timeout=60)
        print(f"{pid}: altes Video {old} löschen: {'ok' if d.status_code == 204 else 'Fehler ' + d.text[:150]}")
        st.update(res)
        st["replaced_from"] = old
        st["old_deleted"] = d.status_code == 204
        pj.write_text(json.dumps(post, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main([s.strip() for s in sys.argv[1].split(",") if s.strip()])
