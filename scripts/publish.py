#!/usr/bin/env python3
"""Pädagogik-Wiki: veröffentlicht freigegebene Posts auf Instagram, Facebook und YouTube.

Ablauf
  - Jeder Post liegt in posts/<id>/ mit einer post.json und den Medien (JPG/MP4).
  - Ein Post wird nur veröffentlicht, wenn "approved": true gesetzt ist
    (das passiert erst, nachdem die Person im Chat "passt" geschrieben hat)
    und "publish_at" erreicht ist.
  - Ergebnisse (IDs, Fehler) werden in post.json unter "status" zurückgeschrieben,
    damit nichts doppelt gepostet wird.

Zugangsdaten kommen nur aus Umgebungsvariablen (GitHub Secrets), nie aus Dateien:
  META_PAGE_TOKEN, FB_PAGE_ID, IG_USER_ID,
  YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN
YouTube lädt nur hoch, wenn "youtube" in "platforms" des Posts steht.
Optional: GRAPH_VERSION (Standard v27.0), MEDIA_BASE_URL, DRY_RUN=1,
  CHECK=1 (prüft nur die Verbindung, liest Seitenname und IG-Name, postet nichts)
"""
from __future__ import annotations

import datetime as dt
import json
import os
import pathlib
import re
import sys
import time

import subprocess

import requests

ROOT = pathlib.Path(__file__).resolve().parent.parent
POSTS = ROOT / "posts"
GRAPH = f"https://graph.facebook.com/{os.environ.get('GRAPH_VERSION', 'v27.0')}"
MEDIA_BASE = os.environ.get(
    "MEDIA_BASE_URL", "https://buntetoene.github.io/paedagogik-wiki/posts"
).rstrip("/")
DRY = os.environ.get("DRY_RUN") == "1"
TIMEOUT = 120


class PublishError(Exception):
    pass


SECRET_NAMES = ("META_PAGE_TOKEN", "YT_CLIENT_SECRET", "YT_REFRESH_TOKEN")


def scrub(text: str) -> str:
    """Entfernt Schlüssel aus Fehlertexten (z. B. aus URLs), bevor sie im Log oder in post.json landen."""
    for name in SECRET_NAMES:
        val = os.environ.get(name)
        if val:
            text = text.replace(val, "***")
    return text


def log(msg: str) -> None:
    # Keine Tokens, keine Nutzerdaten ins Log.
    print(scrub(msg), flush=True)


def env(name: str) -> str:
    val = os.environ.get(name, "")
    if not val and not DRY:
        raise PublishError(f"Secret {name} fehlt")
    return val


def media_url(post_id: str, filename: str) -> str:
    return f"{MEDIA_BASE}/{post_id}/{filename}"


def check(resp: requests.Response, what: str) -> dict:
    try:
        data = resp.json()
    except ValueError:
        data = {}
    if resp.status_code >= 400 or "error" in data:
        err = data.get("error", {})
        raise PublishError(f"{what}: HTTP {resp.status_code} {err.get('message', resp.text[:200])}")
    return data


def wait_until_url_live(url: str, tries: int = 20) -> None:
    """GitHub Pages braucht nach dem Push etwas Zeit. Erst posten, wenn die Datei abrufbar ist."""
    if DRY:
        return
    for _ in range(tries):
        r = requests.head(url, timeout=30, allow_redirects=True)
        if r.status_code == 200:
            return
        time.sleep(15)
    raise PublishError(f"Datei noch nicht online: {url}")


# ---------------------------------------------------------------- Instagram
def ig_wait_container(cid: str, token: str) -> None:
    for _ in range(60):
        r = requests.get(f"{GRAPH}/{cid}", params={"fields": "status_code", "access_token": token}, timeout=TIMEOUT)
        status = check(r, "IG Status").get("status_code")
        if status == "FINISHED":
            return
        if status in ("ERROR", "EXPIRED"):
            raise PublishError(f"IG Container {status}")
        time.sleep(10)
    raise PublishError("IG Container nicht rechtzeitig fertig")


def ig_publish(post: dict, post_id: str) -> dict:
    token, ig = env("META_PAGE_TOKEN"), env("IG_USER_ID")
    caption = post.get("caption", "")
    kind = post["type"]
    if DRY:
        log(f"  [Probelauf] Instagram {kind}")
        return {"dry_run": True}

    if kind == "reel":
        params = {
            "media_type": "REELS",
            "video_url": media_url(post_id, post["video"]),
            "caption": caption,
            "share_to_feed": "true",
            "access_token": token,
        }
        if post.get("cover"):
            params["cover_url"] = media_url(post_id, post["cover"])
        cid = check(requests.post(f"{GRAPH}/{ig}/media", data=params, timeout=TIMEOUT), "IG Reel")["id"]
        ig_wait_container(cid, token)
    elif kind == "carousel":
        children = []
        for img in post["images"]:
            data = {"image_url": media_url(post_id, img["file"]), "is_carousel_item": "true", "access_token": token}
            if img.get("alt"):
                data["alt_text"] = img["alt"]
            children.append(check(requests.post(f"{GRAPH}/{ig}/media", data=data, timeout=TIMEOUT), "IG Kachel")["id"])
        for c in children:
            ig_wait_container(c, token)
        cid = check(requests.post(f"{GRAPH}/{ig}/media", data={
            "media_type": "CAROUSEL", "children": ",".join(children), "caption": caption, "access_token": token,
        }, timeout=TIMEOUT), "IG Karussell")["id"]
        ig_wait_container(cid, token)
    elif kind == "story":
        # Story (Person 18.12.): nur ein Bild, kein Text, keine Sticker (Schnittstelle kann keine),
        # kein erster Kommentar. Die Aufforderung zum Antworten steht im Bild selbst.
        cid = check(requests.post(f"{GRAPH}/{ig}/media", data={
            "media_type": "STORIES", "image_url": media_url(post_id, post["images"][0]["file"]),
            "access_token": token}, timeout=TIMEOUT), "IG Story")["id"]
        ig_wait_container(cid, token)
    elif kind == "image":
        img = post["images"][0]
        data = {"image_url": media_url(post_id, img["file"]), "caption": caption, "access_token": token}
        if img.get("alt"):
            data["alt_text"] = img["alt"]
        cid = check(requests.post(f"{GRAPH}/{ig}/media", data=data, timeout=TIMEOUT), "IG Bild")["id"]
        ig_wait_container(cid, token)
    else:
        raise PublishError(f"Unbekannter Typ {kind}")

    media_id = check(requests.post(f"{GRAPH}/{ig}/media_publish", data={"creation_id": cid, "access_token": token},
                                   timeout=TIMEOUT), "IG Veröffentlichen")["id"]
    result = {"media_id": media_id}
    if post.get("first_comment") and kind != "story":
        result.update(ig_first_comment(media_id, post["first_comment"]))
    return result


def ig_first_comment(media_id: str, message: str) -> dict:
    """Erster Kommentar, genau EIN Versuch. Instagram meldet manchmal HTTP 400, legt den
    Kommentar aber trotzdem an (27.11.: Wiederholungen erzeugten Duplikate). Darum nie wiederholen."""
    token = env("META_PAGE_TOKEN")
    try:
        c = check(requests.post(f"{GRAPH}/{media_id}/comments", params={
            "message": message, "access_token": token}, timeout=TIMEOUT), "IG Kommentar")
        return {"first_comment_id": c.get("id")}
    except (PublishError, requests.RequestException) as e:
        return {"first_comment_error": scrub(str(e)), "first_comment_note": "evtl. trotzdem gepostet, nicht wiederholen"}


# ---------------------------------------------------------------- Facebook
def fb_publish(post: dict, post_id: str) -> dict:
    token, page = env("META_PAGE_TOKEN"), env("FB_PAGE_ID")
    caption = post.get("caption_facebook") or post.get("caption", "")
    kind = post["type"]
    if DRY:
        log(f"  [Probelauf] Facebook {kind}")
        return {"dry_run": True}

    if kind == "story":
        # Seiten-Story: Foto unveröffentlicht hochladen, dann als Story veröffentlichen (Page Stories API).
        photo = check(requests.post(f"{GRAPH}/{page}/photos", data={
            "url": media_url(post_id, post["images"][0]["file"]), "published": "false",
            "access_token": token}, timeout=TIMEOUT), "FB Story-Foto")
        r = check(requests.post(f"{GRAPH}/{page}/photo_stories", data={
            "photo_id": photo["id"], "access_token": token}, timeout=TIMEOUT), "FB Story")
        return {"story_id": r.get("post_id") or r.get("id")}

    if kind == "reel":
        start = check(requests.post(f"{GRAPH}/{page}/video_reels", data={
            "upload_phase": "start", "access_token": token}, timeout=TIMEOUT), "FB Reel Start")
        vid = start["video_id"]
        up = requests.post(start["upload_url"], headers={
            "Authorization": f"OAuth {token}", "file_url": media_url(post_id, post["video"])}, timeout=TIMEOUT)
        check(up, "FB Reel Upload")
        check(requests.post(f"{GRAPH}/{page}/video_reels", data={
            "upload_phase": "finish", "video_id": vid, "video_state": "PUBLISHED",
            "description": caption, "access_token": token}, timeout=TIMEOUT), "FB Reel Finish")
        if post.get("cover"):
            fb_cover(vid, post_id, post["cover"], token)
        return {"video_id": vid, **fb_first_comment(vid, post.get("first_comment"))}

    photo_ids = []
    for img in post["images"]:
        r = check(requests.post(f"{GRAPH}/{page}/photos", data={
            "url": media_url(post_id, img["file"]), "published": "false",
            "alt_text_custom": img.get("alt", ""), "access_token": token}, timeout=TIMEOUT), "FB Foto")
        photo_ids.append(r["id"])
    data = {"message": caption, "access_token": token}
    for i, pid in enumerate(photo_ids):
        data[f"attached_media[{i}]"] = json.dumps({"media_fbid": pid})
    r = check(requests.post(f"{GRAPH}/{page}/feed", data=data, timeout=TIMEOUT), "FB Beitrag")
    return {"post_id": r["id"], **fb_first_comment(r["id"], post.get("first_comment"))}


def fb_cover(vid: str, post_id: str, cover: str, token: str) -> None:
    """Eigenes Vorschaubild fürs FB-Reel (Person 16.12.: Cover mit gezeichnetem Kind). Nur 1 Versuch, Fehler bricht nichts ab."""
    try:
        img = requests.get(media_url(post_id, cover), timeout=TIMEOUT)
        img.raise_for_status()
        r = requests.post(f"{GRAPH}/{vid}/thumbnails", data={"is_preferred": "true", "access_token": token},
                          files={"source": ("cover.jpg", img.content, "image/jpeg")}, timeout=TIMEOUT)
        log(f"  FB Vorschaubild: HTTP {r.status_code}")
    except Exception as e:  # noqa: BLE001
        log(f"  FB Vorschaubild nicht gesetzt: {scrub(str(e))}")


def fb_first_comment(object_id: str, message) -> dict:
    """Erster Kommentar der Seite unter dem eigenen Beitrag. Braucht die Berechtigung
    pages_manage_engagement im Seiten-Token. Genau ein Versuch, ein Fehler bricht nichts ab."""
    if not message:
        return {}
    try:
        c = check(requests.post(f"{GRAPH}/{object_id}/comments", params={
            "message": message, "access_token": env("META_PAGE_TOKEN")}, timeout=TIMEOUT), "FB Kommentar")
        return {"first_comment_id": c.get("id")}
    except (PublishError, requests.RequestException) as e:
        return {"first_comment_error": scrub(str(e))[:200]}


# ---------------------------------------------------------------- YouTube
YT_API = "https://www.googleapis.com/youtube/v3"


class YTStartError(Exception):
    """Upload-Start abgelehnt, bevor Daten gesendet wurden: kein Video angelegt."""


def yt_access_token() -> str:
    tok = check(requests.post("https://oauth2.googleapis.com/token", data={
        "client_id": env("YT_CLIENT_ID"), "client_secret": env("YT_CLIENT_SECRET"),
        "refresh_token": env("YT_REFRESH_TOKEN"), "grant_type": "refresh_token"}, timeout=TIMEOUT), "YT Token")
    return tok["access_token"]


def yt_publish(post: dict, post_id: str) -> dict:
    """Lädt das Video als YouTube Short hoch, mit privacyStatus "public", zur Uhrzeit des Posts.
    Laut Google (Quota and Compliance Audits, geprüft 17.12.2026) sind Uploads aus ungeprüften
    API-Projekten nicht mehr auf privat beschränkt. Der tatsächliche Wert steht im Status unter "privacy";
    beim ersten Test prüfen. Kein automatischer zweiter Versuch (siehe main()).

    Feste Felder nach den Regeln der Akte:
      - containsSyntheticMedia = True: Die Stimme ist eine geklonte KI-Stimme (Entscheidung 16.12.),
        YouTube verlangt dafür die Kennzeichnung als veränderter/synthetischer Inhalt.
      - Vorschaubild: youtube.thumbnail (Datei im Post-Ordner), sonst cover.jpg.
      - youtube.comment (optional): wird als erster Kommentar gesetzt. Anpinnen geht per
        Schnittstelle nicht, das macht die Person in YouTube Studio.
    Fehler bei Vorschaubild, Kommentar oder Playlist brechen den Upload nicht ab, sie stehen im Status.
    """
    yt = post.get("youtube")
    if post["type"] != "reel" or not yt:
        return {"skipped": "kein Video"}
    if DRY:
        log("  [Probelauf] YouTube Short")
        return {"dry_run": True}
    if not all(os.environ.get(n) for n in ("YT_CLIENT_ID", "YT_CLIENT_SECRET", "YT_REFRESH_TOKEN")):
        raise PublishError("YouTube-Zugang (YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN) fehlt")
    st = post.get("status", {}).get("youtube", {})
    vorab = st.get("vorab") or (st if st.get("state") == "scheduled" else None)
    if vorab:
        return yt_finish_vorab(post, vorab)
    result = yt_upload(post, post_id)
    return {**result, **yt_comment(post, result["video_id"])}


def yt_finish_vorab(post: dict, vorab: dict) -> dict:
    """Vorab hochgeladenes Short (yt_vorab.py, Wunsch der Person 22.12.: hochkantes Cover vorher von Hand
    setzen): YouTube schaltet es zur Uhrzeit selbst öffentlich. Hier nur warten, bis es öffentlich ist
    (höchstens 6 Minuten), dann genau 1 Kommentar-Versuch. Nie neu hochladen."""
    vid = vorab["video_id"]
    auth = {"Authorization": f"Bearer {yt_access_token()}"}
    privacy = None
    for _ in range(19):
        try:
            items = check(requests.get(f"{YT_API}/videos", params={"part": "status", "id": vid}, headers=auth,
                                       timeout=TIMEOUT), "YT Status").get("items", [])
            privacy = items[0]["status"].get("privacyStatus") if items else "nicht gefunden"
        except (PublishError, requests.RequestException) as e:
            privacy = f"nicht lesbar ({scrub(str(e))[:80]})"
        if privacy == "public":
            break
        time.sleep(20)
    result = {**{k: v for k, v in vorab.items() if k not in ("state",)}, "privacy": privacy, "vorab": True}
    return {**result, **yt_comment(post, vid)}


def yt_comment(post: dict, vid: str) -> dict:
    """Erster Kommentar unter dem Short: genau 1 Versuch, nie wiederholen."""
    yt = post.get("youtube") or {}
    if not yt.get("comment"):
        return {}
    try:
        auth = {"Authorization": f"Bearer {yt_access_token()}"}
        c = check(requests.post(f"{YT_API}/commentThreads", params={"part": "snippet"}, headers=auth,
                                json={"snippet": {"videoId": vid, "topLevelComment": {
                                    "snippet": {"textOriginal": yt["comment"]}}}}, timeout=TIMEOUT),
                  "YT Kommentar")
        return {"comment_id": c.get("id")}
    except (PublishError, requests.RequestException) as e:
        return {"comment_error": scrub(str(e))[:200]}


def yt_upload(post: dict, post_id: str, publish_at: str = "") -> dict:
    """Upload, Vorschaubild, Playlist. Mit publish_at: privat hochladen, YouTube veröffentlicht zur Uhrzeit."""
    yt = post["youtube"]
    access = yt_access_token()
    auth = {"Authorization": f"Bearer {access}"}
    meta = {
        "snippet": {
            "title": yt["title"][:100],
            "description": (yt.get("description") or post["caption"])[:5000],
            "tags": yt.get("tags", []),
            "categoryId": "27",  # Bildung
            "defaultLanguage": "de",
            "defaultAudioLanguage": "de",
        },
        "status": {
            "privacyStatus": "private" if publish_at else "public",
            **({"publishAt": publish_at} if publish_at else {}),
            "selfDeclaredMadeForKids": False,  # Zielgruppe: Eltern und Fachkräfte
            "containsSyntheticMedia": True,    # geklonte KI-Stimme
        },
    }
    video_path = ROOT / "posts" / post_id / post["video"]
    init = requests.post(
        "https://www.googleapis.com/upload/youtube/v3/videos",
        params={"uploadType": "resumable", "part": "snippet,status"},
        headers={**auth, "Content-Type": "application/json; charset=UTF-8",
                 "X-Upload-Content-Type": "video/mp4", "X-Upload-Content-Length": str(video_path.stat().st_size)},
        data=json.dumps(meta), timeout=TIMEOUT)
    if init.status_code >= 400:
        # Vor dem Senden der Datei: es ist sicher kein Video angelegt (z. B. Tageslimit "quotaExceeded").
        raise YTStartError(f"YT Start: HTTP {init.status_code} {init.text[:200]}")
    with open(video_path, "rb") as fh:
        up = requests.put(init.headers["Location"], data=fh,
                          headers={**auth, "Content-Type": "video/mp4"}, timeout=600)
    data = check(up, "YT Upload")
    vid = data["id"]
    result = {"video_id": vid, "privacy": data.get("status", {}).get("privacyStatus")}

    thumb = yt.get("thumbnail") or post.get("cover")
    if thumb:
        try:
            tp = ROOT / "posts" / post_id / thumb
            mime = "image/png" if tp.suffix.lower() == ".png" else "image/jpeg"
            check(requests.post("https://www.googleapis.com/upload/youtube/v3/thumbnails/set",
                                params={"videoId": vid}, headers={**auth, "Content-Type": mime},
                                data=tp.read_bytes(), timeout=TIMEOUT), "YT Vorschaubild")
            result["thumbnail"] = thumb
        except (PublishError, requests.RequestException, OSError) as e:
            result["thumbnail_error"] = scrub(str(e))[:200]

    if not yt.get("playlist_id"):
        # Serie aus dem Ordnernamen -> Playlist aus posts/playlists.json (angelegt von yt_setup.py)
        try:
            pl_map = json.loads((POSTS / "playlists.json").read_text(encoding="utf-8"))
            rest = re.sub(r"^\d{4}-\d{2}-\d{2}-", "", post_id)
            yt = {**yt, "playlist_id": next((v for k, v in pl_map.items() if rest.startswith(k)), "")}
        except (OSError, ValueError):
            pass
    if yt.get("playlist_id"):
        try:
            check(requests.post(f"{YT_API}/playlistItems", params={"part": "snippet"}, headers=auth,
                                json={"snippet": {"playlistId": yt["playlist_id"],
                                                  "resourceId": {"kind": "youtube#video", "videoId": vid}}},
                                timeout=TIMEOUT), "YT Playlist")
        except (PublishError, requests.RequestException) as e:
            result["playlist_error"] = scrub(str(e))[:200]
    return result


DEFAULT_PLATFORMS = ["instagram", "facebook"]  # YouTube nur, wenn ausdrücklich in "platforms"
PLATFORMS = {"instagram": ig_publish, "facebook": fb_publish, "youtube": yt_publish}


def due(post: dict, now: dt.datetime) -> bool:
    if not post.get("approved"):
        return False
    when = dt.datetime.fromisoformat(post["publish_at"])
    return when <= now


def check_connection() -> int:
    """Nur lesen: Stimmen Schlüssel und Nummern? Es wird nichts veröffentlicht."""
    token, page, ig = env("META_PAGE_TOKEN"), env("FB_PAGE_ID"), env("IG_USER_ID")
    ok = True
    for what, url, fields in (
        ("Facebook-Seite", f"{GRAPH}/{page}", "name"),
        ("Instagram-Konto", f"{GRAPH}/{ig}", "username"),
        ("Instagram-Postlimit", f"{GRAPH}/{ig}/content_publishing_limit", "quota_usage,config"),
    ):
        try:
            data = check(requests.get(url, params={"fields": fields, "access_token": token}, timeout=TIMEOUT), what)
            if what == "Instagram-Postlimit":
                d = (data.get("data") or [{}])[0]
                log(f"{what}: {d.get('quota_usage')} von {d.get('config', {}).get('quota_total')} in 24 h genutzt")
            else:
                log(f"{what}: OK ({data.get(fields)})")
        except (PublishError, requests.RequestException) as e:
            ok = False
            log(f"{what}: FEHLER {e}")
    try:  # Schlüssel-Infos (ohne den Schlüssel selbst auszugeben)
        info = check(requests.get(f"{GRAPH}/debug_token", params={"input_token": token, "access_token": token},
                                  timeout=TIMEOUT), "Schlüssel-Info").get("data", {})
        def when(ts):
            return "nie" if not ts else dt.datetime.fromtimestamp(ts, dt.timezone.utc).strftime("%d.%m.%Y")
        log(f"Schlüssel: Typ {info.get('type')}, gültig {info.get('is_valid')}, läuft ab {when(info.get('expires_at'))}, "
            f"Datenzugriff bis {when(info.get('data_access_expires_at'))}")
        log(f"Berechtigungen: {', '.join(sorted(info.get('scopes', [])))}")
    except (PublishError, requests.RequestException) as e:
        log(f"Schlüssel-Info: FEHLER {e}")
    # Fehlende erste FB-Kommentare der letzten 2 Tage anzeigen (nur lesen)
    for pj, post in pending_posts():
        fb = post.get("status", {}).get("facebook", {})
        oid = fb.get("post_id") or fb.get("video_id")
        if not oid or "first_comment_error" not in fb or pj.parent.name < (dt.date.today() - dt.timedelta(days=1)).isoformat():
            continue
        try:
            cs = check(requests.get(f"{GRAPH}/{oid}/comments", params={"fields": "from,message", "access_token": token},
                                    timeout=TIMEOUT), "FB Kommentare").get("data", [])
            own = [c for c in cs if (c.get("from") or {}).get("id") == page]
            log(f"FB {pj.parent.name}: {len(cs)} Kommentare, davon {len(own)} von der Seite")
        except (PublishError, requests.RequestException) as e:
            log(f"FB {pj.parent.name}: Kommentare nicht lesbar {e}")
    if all(os.environ.get(n) for n in ("YT_CLIENT_ID", "YT_CLIENT_SECRET", "YT_REFRESH_TOKEN")):
        try:
            ch = check(requests.get(f"{YT_API}/channels", params={"part": "snippet,status", "mine": "true"},
                                    headers={"Authorization": f"Bearer {yt_access_token()}"}, timeout=TIMEOUT),
                       "YouTube-Kanal").get("items", [])
            if ch:
                log(f"YouTube-Kanal: OK ({ch[0]['snippet'].get('title')}, "
                    f"Status {ch[0].get('status', {}).get('longUploadsStatus')})")
            else:
                ok = False
                log("YouTube-Kanal: FEHLER kein Kanal zu diesem Google-Konto")
        except (PublishError, requests.RequestException) as e:
            ok = False
            log(f"YouTube-Kanal: FEHLER {e}")
    else:
        log("YouTube-Zugang: noch nicht eingetragen")
    return 0 if ok else 1


def pending_posts():
    for pj in sorted(POSTS.glob("*/post.json")):
        yield pj, json.loads(pj.read_text(encoding="utf-8"))


def wait_for_next_post(max_wait_min: int = 50) -> None:
    """GitHub startet geplante Läufe oft verspätet. Der Lauf kurz vor dem Termin wartet
    darum bis zur genauen Uhrzeit, damit der Post pünktlich erscheint."""
    now = dt.datetime.now(dt.timezone.utc)
    soon = []
    for _, post in pending_posts():
        if not post.get("approved"):
            continue
        when = dt.datetime.fromisoformat(post["publish_at"])
        open_ = [p for p in post.get("platforms", DEFAULT_PLATFORMS)
                 if post.get("status", {}).get(p, {}).get("state") not in ("done", "failed")]
        if open_ and now < when <= now + dt.timedelta(minutes=max_wait_min):
            soon.append(when)
    if soon and not DRY:
        secs = (min(soon) - now).total_seconds() + 5
        log(f"Nächster Post um {min(soon).isoformat()}, warte {int(secs)} s")
        time.sleep(secs)


def git(*args: str) -> bool:
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True).returncode == 0


def claim(pj: pathlib.Path, todo: list) -> bool:
    """Sperre gegen Doppel-Posts (28.11.: zwei Läufe posteten gleichzeitig).
    Vor dem Posten wird "posting" committet und gepusht. Gelingt der Push nicht,
    hat ein anderer Lauf den Post schon übernommen."""
    if DRY or not os.environ.get("GITHUB_ACTIONS"):
        return True
    git("config", "user.name", "paedagogen-wiki-bot")
    git("config", "user.email", "actions@users.noreply.github.com")
    if not git("pull", "--rebase", "--autostash", "-q", "origin", "main"):
        return False
    post = json.loads(pj.read_text(encoding="utf-8"))
    status = post.setdefault("status", {})
    if any(status.get(p, {}).get("state") in ("done", "failed", "posting") for p in todo):
        return False
    for p in todo:
        old = status.get(p, {})
        status[p] = {"state": "posting", "since": dt.datetime.now(dt.timezone.utc).isoformat(),
                     **({"vorab": old} if old.get("state") == "scheduled" else {})}
    pj.write_text(json.dumps(post, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if git("commit", "-qam", f"Wird veröffentlicht: {pj.parent.name}") and git("push", "-q", "origin", "HEAD:main"):
        return True
    git("fetch", "-q", "origin", "main")
    git("reset", "-q", "--hard", "origin/main")
    return False


def yt_problems(post: dict, post_id: str) -> list:
    """Prüft die YouTube-Felder VOR dem Posten, weil ein YouTube-Upload nie wiederholt wird.
    Grenzen laut YouTube-API: Titel höchstens 100 Zeichen, Tags zusammen etwa 500 Zeichen
    (Tags mit Leerzeichen zählen mit Anführungszeichen), kein < oder > in den Texten."""
    yt = post.get("youtube") or {}
    probs = []
    if not yt.get("title"):
        probs.append("youtube.title fehlt")
    texts = [yt.get("title", ""), yt.get("description", "")] + list(yt.get("tags", []))
    if any("<" in t or ">" in t for t in texts):
        probs.append("< oder > in Titel, Beschreibung oder Tags")
    if len(yt.get("title", "")) > 100:
        probs.append("Titel über 100 Zeichen")
    tag_len = sum(len(t) + (2 if " " in t else 0) for t in yt.get("tags", [])) + max(len(yt.get("tags", [])) - 1, 0)
    if tag_len > 450:
        probs.append(f"Tags zusammen {tag_len} Zeichen (höchstens 450)")
    thumb = yt.get("thumbnail")
    if not thumb:
        probs.append("youtube.thumbnail fehlt")
    else:
        tp = POSTS / post_id / thumb
        if not tp.exists():
            probs.append(f"Vorschaubild {thumb} fehlt im Post-Ordner")
        elif tp.stat().st_size > 2 * 1024 * 1024:
            probs.append("Vorschaubild über 2 MB")
    if not (POSTS / post_id / post.get("video", "")).is_file():
        probs.append("Video fehlt")
    return probs


# ---------------------------------------------------------------- Story-Zahlen
STORY_METRICS = ["reach", "views", "total_interactions", "profile_visits", "follows", "replies", "shares", "navigation"]


def story_insights(now: dt.datetime) -> None:
    """Story-Zahlen von Instagram (Person 18.12.: offen im Repo speichern). Meta liefert sie nur
    24 Stunden nach dem Posten, darum holt jeder Lauf sie für Storys, die 6 bis 23,75 Stunden alt
    sind, und überschreibt den letzten Stand. Jede Kennzahl einzeln, damit eine nicht unterstützte
    Kennzahl die anderen nicht verhindert. "replies" liefert Meta in Europa als 0: Antworten trägt
    die Person aus der App nach. Facebook-Story-Zahlen bietet die Schnittstelle nicht verlässlich an."""
    if DRY:
        return
    token = os.environ.get("META_PAGE_TOKEN")
    if not token:
        return
    for pj in sorted(POSTS.glob("*/post.json")):
        post = json.loads(pj.read_text(encoding="utf-8"))
        ig = post.get("status", {}).get("instagram", {})
        if post.get("type") != "story" or ig.get("state") != "done" or not ig.get("media_id"):
            continue
        age_h = (now - dt.datetime.fromisoformat(ig["at"])).total_seconds() / 3600
        if not 6 <= age_h <= 23.75:
            continue
        values = {}
        for m in STORY_METRICS:
            try:
                r = requests.get(f"{GRAPH}/{ig['media_id']}/insights", params={
                    "metric": m, "access_token": token}, timeout=TIMEOUT)
                data = check(r, f"IG Story-Zahl {m}").get("data", [])
                if data:
                    values[m] = (data[0].get("values") or [{}])[0].get("value", data[0].get("total_value", {}).get("value"))
            except Exception as e:  # noqa: BLE001
                values.setdefault("_fehler", []).append(f"{m}: {scrub(str(e))[:80]}")
        ig["insights"] = {"at": now.isoformat(), "alter_stunden": round(age_h, 1), **values}
        pj.write_text(json.dumps(post, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        log(f"Story-Zahlen {pj.parent.name}: {', '.join(f'{k}={v}' for k, v in values.items() if k != '_fehler')}")


def main() -> int:
    if os.environ.get("CHECK") == "1":
        return check_connection()
    try:
        story_insights(dt.datetime.now(dt.timezone.utc))
    except Exception as e:  # noqa: BLE001  Zahlen dürfen das Posten nie aufhalten
        log(f"Story-Zahlen nicht geholt: {scrub(str(e))[:200]}")
    wait_for_next_post()
    now = dt.datetime.now(dt.timezone.utc)
    failures = 0
    for pj in sorted(POSTS.glob("*/post.json")):
        post_id = pj.parent.name
        post = json.loads(pj.read_text(encoding="utf-8"))
        if not due(post, now):
            continue
        status = post.setdefault("status", {})
        if "youtube" in post.get("platforms", DEFAULT_PLATFORMS) and "youtube" not in status:
            probs = yt_problems(post, post_id)
            if probs:
                # YouTube auslassen statt einen sicher scheiternden Upload zu starten; IG/FB laufen normal.
                status["youtube"] = {"state": "failed", "error": "Vorprüfung: " + "; ".join(probs)}
                log(f"Post {post_id}: YouTube ausgelassen ({'; '.join(probs)})")
                failures += 1
                if not DRY:
                    pj.write_text(json.dumps(post, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        todo = [p for p in post.get("platforms", DEFAULT_PLATFORMS)
                if status.get(p, {}).get("state") not in ("done", "failed", "posting")]
        if not todo:
            continue
        if not claim(pj, todo):
            log(f"Post {post_id}: wird schon von einem anderen Lauf veröffentlicht, übersprungen")
            continue
        post = json.loads(pj.read_text(encoding="utf-8"))
        status = post["status"]
        log(f"Post {post_id}: {', '.join(todo)}")
        files = [post["video"]] if post["type"] == "reel" else [i["file"] for i in post["images"]]
        try:
            for f in files:
                wait_until_url_live(media_url(post_id, f))
        except PublishError as e:
            log(f"  wartet: {e}")
            continue
        for platform in todo:
            attempts = status.get(platform, {}).get("attempts", 0) + 1
            try:
                res = PLATFORMS[platform](post, post_id)
                status[platform] = {"state": "dry_run" if DRY else "done", "at": now.isoformat(), **res}
                log(f"  {platform}: ok")
            except Exception as e:  # jeder Fehler landet im Status, damit der Lauf weitergeht
                failures += 1
                # YouTube nie automatisch wiederholen: nach einer Zeitüberschreitung kann das Video
                # trotzdem angelegt sein, ein zweiter Versuch gäbe ein doppeltes Short (vgl. erster Kommentar 27.11.).
                # Storys ebenfalls nie wiederholen: eine doppelte Story wäre sichtbar und lässt sich nur von Hand löschen.
                state = "failed" if attempts >= 3 or platform == "youtube" or post["type"] == "story" else "retry"
                status[platform] = {"state": state, "attempts": attempts, "error": scrub(str(e))[:300]}
                log(f"  {platform}: FEHLER ({state}) {e}")
        if not DRY:
            pj.write_text(json.dumps(post, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
