"""YouTube-Shorts vorab hochladen (Wunsch der Person 22.12.2026).

Warum: Das hochkante Shorts-Bild (Raster im Shorts-Tab) lässt sich per Schnittstelle nicht setzen, nur in der
YouTube-App. Darum lädt dieses Skript freigegebene Shorts schon vorher als privat hoch, mit geplanter
Veröffentlichung zur Uhrzeit des Posts (publishAt). Die Person setzt dann das Cover in der App.
Zur Postzeit lädt publish.py dieses Video nicht noch einmal hoch, sondern wartet, bis YouTube es
öffentlich geschaltet hat, und setzt den ersten Kommentar (genau 1 Versuch).

Regeln:
  - nur Posts mit approved: true, "youtube" in platforms, ohne status.youtube, Postzeit mindestens 20 Minuten entfernt
  - Reihenfolge nach Postzeit; höchstens MAX Uploads pro Lauf
  - Tageslimit (quotaExceeded) oder anderer Fehler beim Upload-Start: hier ist sicher kein Video angelegt,
    Lauf endet, der Post bleibt ohne YouTube-Status (publish.py lädt dann normal zur Postzeit hoch)
  - Fehler NACH dem Start (Datei gesendet): nie wiederholen, Status failed mit Hinweis, auf dem Kanal nachsehen
  - Status wird nach jedem Video committet und gepusht
"""
import datetime as dt
import json
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(__file__))
import publish as P  # noqa: E402

MAX = int(os.environ.get("MAX", "6"))
POSTS_FILTER = [x.strip() for x in os.environ.get("POSTS", "").split(",") if x.strip()]


def git(*a):
    return subprocess.run(["git", *a], cwd=P.ROOT, capture_output=True, text=True).returncode == 0


def save(pj, post, msg):
    pj.write_text(json.dumps(post, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if not os.environ.get("GITHUB_ACTIONS"):
        return
    git("config", "user.name", "paedagogen-wiki-bot")
    git("config", "user.email", "actions@users.noreply.github.com")
    git("add", str(pj))
    git("commit", "-qm", msg)
    for _ in range(4):
        if git("push", "-q", "origin", "HEAD:main"):
            return
        git("pull", "--rebase", "-q", "origin", "main")
    P.log("  WARNUNG: Status nicht gepusht")


def main():
    if os.environ.get("GITHUB_ACTIONS"):
        git("pull", "--rebase", "-q", "origin", "main")
    now = dt.datetime.now(dt.timezone.utc)
    todo = []
    for pj in sorted(P.POSTS.glob("*/post.json")):
        post = json.loads(pj.read_text(encoding="utf-8"))
        if POSTS_FILTER and pj.parent.name not in POSTS_FILTER:
            continue
        if not post.get("approved") or post.get("type") != "reel" or "youtube" not in post.get("platforms", []):
            continue
        if "youtube" in post.get("status", {}):
            continue
        when = dt.datetime.fromisoformat(post["publish_at"])
        if when < now + dt.timedelta(minutes=20):
            continue
        todo.append((when, pj))
    todo.sort()
    P.log(f"Vorab-Upload: {len(todo)} Shorts offen, höchstens {MAX} in diesem Lauf")
    done = 0
    for when, pj in todo[:MAX]:
        post_id = pj.parent.name
        post = json.loads(pj.read_text(encoding="utf-8"))
        probs = P.yt_problems(post, post_id)
        if probs:
            P.log(f"  {post_id}: übersprungen ({'; '.join(probs)})")
            continue
        if P.DRY:
            P.log(f"  [Probelauf] {post_id} würde privat hochgeladen, öffentlich ab {when.isoformat()}")
            continue
        stamp = when.astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        try:
            res = P.yt_upload(post, post_id, publish_at=stamp)
        except P.YTStartError as e:
            P.log(f"  {post_id}: Start abgelehnt, kein Video angelegt, Lauf endet ({P.scrub(str(e))[:200]})")
            break
        except Exception as e:  # noqa: BLE001  Datei evtl. schon bei YouTube: nie wiederholen
            post.setdefault("status", {})["youtube"] = {
                "state": "failed", "error": "Vorab-Upload: " + P.scrub(str(e))[:250],
                "hinweis": "auf dem Kanal nachsehen, ob das Video schon da ist; nicht automatisch wiederholen"}
            save(pj, post, f"YouTube vorab fehlgeschlagen: {post_id}")
            P.log(f"  {post_id}: FEHLER nach dem Start, nicht wiederholt ({e})")
            break
        post.setdefault("status", {})["youtube"] = {"state": "scheduled", "publish_at": stamp,
                                                    "vorab_at": now.isoformat(), **res}
        save(pj, post, f"YouTube vorab geplant: {post_id}")
        done += 1
        P.log(f"  {post_id}: privat hochgeladen, öffentlich ab {stamp}, Video {res.get('video_id')}"
              f"{', Vorschaubild-Fehler' if res.get('thumbnail_error') else ''}")
    P.log(f"Fertig: {done} vorab hochgeladen")
    return 0


if __name__ == "__main__":
    sys.exit(main())
