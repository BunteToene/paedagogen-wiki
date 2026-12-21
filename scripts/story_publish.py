"""Einmalige Story-Veröffentlichung (Bilder) auf Instagram und der Facebook-Seite.

Aufruf nur per Hand über .github/workflows/story_publish.yml, auf Wunsch der Person.
Ordner: posts/_stories/<name>/*.jpg (Reihenfolge = Dateiname). Stand in status.json.
Genau 1 Versuch je Bild und Plattform: was in status.json steht, wird nie erneut gesendet.
"""
import json
import os
import sys
import time
from pathlib import Path

import requests

sys.path.insert(0, str(Path(__file__).parent))
from publish import GRAPH, TIMEOUT, check, env, scrub, ig_wait_container, log, wait_until_url_live  # noqa: E402

BASE = os.environ.get("MEDIA_BASE_URL", "https://buntetoene.github.io/paedagogik-wiki/posts")


def main(name: str) -> int:
    folder = Path("posts/_stories") / name
    status_file = folder / "status.json"
    status = json.loads(status_file.read_text()) if status_file.exists() else {}
    token, ig, page = env("META_PAGE_TOKEN"), env("IG_USER_ID"), env("FB_PAGE_ID")
    errors = 0
    for img in sorted(folder.glob("*.jpg")):
        url = f"{BASE}/_stories/{name}/{img.name}"
        wait_until_url_live(url)
        entry = status.setdefault(img.name, {})
        if "instagram" not in entry:
            try:
                cid = check(requests.post(f"{GRAPH}/{ig}/media", data={
                    "image_url": url, "media_type": "STORIES", "access_token": token}, timeout=TIMEOUT), "IG Story")["id"]
                ig_wait_container(cid, token)
                mid = check(requests.post(f"{GRAPH}/{ig}/media_publish", data={
                    "creation_id": cid, "access_token": token}, timeout=TIMEOUT), "IG Story veröffentlichen")["id"]
                entry["instagram"] = {"status": "ok", "id": mid}
                log(f"{img.name}: Instagram ok")
            except Exception as e:  # kein automatischer zweiter Versuch
                entry["instagram"] = {"status": "failed", "error": scrub(str(e))[:300]}
                log(f"{img.name}: Instagram FEHLER {scrub(str(e))}")
                errors += 1
        if "facebook" not in entry:
            try:
                pid = check(requests.post(f"{GRAPH}/{page}/photos", data={
                    "url": url, "published": "false", "access_token": token}, timeout=TIMEOUT), "FB Foto")["id"]
                r = check(requests.post(f"{GRAPH}/{page}/photo_stories", data={
                    "photo_id": pid, "access_token": token}, timeout=TIMEOUT), "FB Story")
                entry["facebook"] = {"status": "ok" if r.get("success", True) else "failed", "id": r.get("post_id", "")}
                log(f"{img.name}: Facebook {entry['facebook']['status']}")
            except Exception as e:
                entry["facebook"] = {"status": "failed", "error": scrub(str(e))[:300]}
                log(f"{img.name}: Facebook FEHLER {scrub(str(e))}")
                errors += 1
        status_file.write_text(json.dumps(status, indent=2, ensure_ascii=False) + "\n")
        time.sleep(5)  # Reihenfolge in der Story sichern
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
