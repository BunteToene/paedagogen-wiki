"""YouTube-Kanal einrichten (Entscheidung der Person 17.12.2026: Playlists je Serie, Kanaltexte).

Läuft über .github/workflows/yt_setup.yml. APPLY=0: nur anzeigen, was passieren würde. APPLY=1: ausführen.
- legt fehlende Playlists je Serie an (öffentlich),
- sortiert vorhandene Shorts nach Serie ein (Zuordnung über Datum und Titel aus posts/*/post.json),
- schreibt posts/playlists.json (Serie -> Playlist-ID), daraus nimmt publish.py künftig die Playlist,
- setzt Kanalbeschreibung, Schlagwörter und Sprache Deutsch (übrige Kanal-Einstellungen bleiben).
"""
import datetime as dt
import difflib
import json
import os
import pathlib
import re
import sys

import requests

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from yt_stats import API, get, token  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
POSTS = ROOT / "posts"
APPLY = os.environ.get("APPLY") == "1"

SERIES = {
    "wiki-wort": ("Wiki-Wort", "Pädagogische Fachbegriffe in 25 Sekunden einfach erklärt: für Eltern, Erzieherinnen und Kita-Teams."),
    "eltern-fragen": ("Eltern-Fragen", "Typische Fragen von Eltern kurz und fachlich beantwortet."),
    "mythos": ("Mythos oder Fakt", "Verbreitete Erziehungs-Mythen im Check: Was stimmt, was nicht?"),
    "5-minuten-idee": ("5-Minuten-Ideen", "Schnelle Spiel- und Alltagsideen für Kita und Zuhause."),
    "alltags-tipp": ("Alltags-Tipps", "Kleine Tipps für den Alltag mit Kleinkindern."),
    "musik-idee": ("Musik mit Kindern", "Lieder, Klänge und Musikideen für Kita und Zuhause, auch ohne Instrumente."),
    "freitagsfrage": ("Freitagsfrage", "Jeden Freitag eine Frage an euch: Wie macht ihr das?"),
}

DESCRIPTION = """Pädagogik-Wiki: Kita-Wissen in 25 Sekunden.

Kurze Videos für Eltern, Erzieherinnen und Kita-Teams. Jeden Tag zwei neue Shorts:
• Wiki-Wort: pädagogische Fachbegriffe einfach erklärt
• Eltern-Fragen: typische Sorgen und Fragen kurz beantwortet
• Mythos oder Fakt: Erziehungs-Mythen im Check
• 5-Minuten-Ideen, Alltags-Tipps und Musik mit Kindern
• Freitagsfrage: Wie macht ihr das?

Fachlich vorsichtig: keine Diagnosen und keine medizinischen Ratschläge. Bei Sorgen um ein Kind helfen Kinderarzt, Kita oder eine Beratungsstelle.

Hinweis: Die Stimme in den Videos basiert auf der echten Stimme unserer Kita-Leitung und wird mit KI erzeugt. Die Texte entstehen mit KI-Unterstützung, unser pädagogisches Team prüft und gibt sie frei."""

KEYWORDS = ('Pädagogik Kita Krippe Kindergarten Erzieherin Erzieher Eltern Erziehung Kleinkind '
            '"Tipps für Eltern" Elternarbeit Sprachentwicklung "Musik mit Kindern" Rituale '
            '"Mythos oder Fakt" Wiki-Wort Shorts')


# Shorts, die sich nicht über post.json zuordnen lassen (Titel weicht ab oder kein Post-Ordner)
EXTRA = {"müssen kinder sofort teilen": "mythos", "langeweile schadet": "mythos", "zweisprachig aufwachsen": "mythos",
         "instrumente selber machen": "musik-idee", "musik in der kita nur ein extra": "musik-idee",
         "partizipation in der kita": "wiki-wort"}


def series_of(post_id):
    rest = re.sub(r"^\d{4}-\d{2}-\d{2}-", "", post_id)
    for key in SERIES:
        if rest.startswith(key):
            return key
    return None


def norm(t):
    t = re.sub(r"#\S+", "", t or "").lower()
    return re.sub(r"[^a-zäöüß0-9 ]", "", t).strip()


def call(method, url, auth, **kw):
    r = requests.request(method, url, headers=auth, timeout=60, **kw)
    if r.status_code >= 400:
        raise RuntimeError(f"HTTP {r.status_code} {r.text[:300]}")
    return r.json() if r.text else {}


def main():
    if not all(os.environ.get(n) for n in ("YT_CLIENT_ID", "YT_CLIENT_SECRET", "YT_REFRESH_TOKEN")):
        print("YouTube-Zugang fehlt")
        return 1
    auth = {"Authorization": f"Bearer {token()}"}
    print("Modus:", "AUSFÜHREN" if APPLY else "nur anzeigen")

    # 1) Playlists
    pls, err = get(f"{API}/playlists", auth, part="snippet", mine="true", maxResults=50)
    by_title = {p["snippet"]["title"]: p["id"] for p in (pls or {}).get("items", [])}
    ids = {}
    for key, (title, desc) in SERIES.items():
        if title in by_title:
            ids[key] = by_title[title]
            print(f"Playlist vorhanden: {title}")
        elif APPLY:
            p = call("POST", f"{API}/playlists", auth, params={"part": "snippet,status"},
                     json={"snippet": {"title": title, "description": desc, "defaultLanguage": "de"},
                           "status": {"privacyStatus": "public"}})
            ids[key] = p["id"]
            print(f"Playlist angelegt: {title}")
        else:
            print(f"Playlist würde angelegt: {title}")

    # 2) vorhandene Shorts zuordnen
    ch, _ = get(f"{API}/channels", auth, part="contentDetails", mine="true")
    uploads = ch["items"][0]["contentDetails"]["relatedPlaylists"]["uploads"]
    vids, page = [], None
    for _ in range(6):
        pl, _ = get(f"{API}/playlistItems", auth, part="contentDetails,snippet", playlistId=uploads,
                    maxResults=50, pageToken=page)
        for it in (pl or {}).get("items", []):
            vids.append((it["contentDetails"]["videoId"], it["contentDetails"].get("videoPublishedAt", "")[:10],
                         it["snippet"]["title"]))
        page = (pl or {}).get("nextPageToken")
        if not page:
            break
    in_list = {}
    for key, pid in ids.items():
        items, page = set(), None
        for _ in range(6):
            pl, _ = get(f"{API}/playlistItems", auth, part="contentDetails", playlistId=pid, maxResults=50, pageToken=page)
            items |= {i["contentDetails"]["videoId"] for i in (pl or {}).get("items", [])}
            page = (pl or {}).get("nextPageToken")
            if not page:
                break
        in_list[key] = items

    posts = []
    for pj in sorted(POSTS.glob("*/post.json")):
        key = series_of(pj.parent.name)
        if not key:
            continue
        d = json.loads(pj.read_text(encoding="utf-8"))
        title = (d.get("youtube") or {}).get("title") or (d.get("caption") or "").split("\n")[0]
        posts.append((key, d.get("publish_at", "")[:10], norm(title), pj.parent.name))

    used, plan, unmatched = set(), [], []
    for vid, day, vtitle in vids:
        vd = dt.date.fromisoformat(day) if day else None
        best = (0, None)
        for key, pday, ptitle, pid in posts:
            if vd and pday and abs((dt.date.fromisoformat(pday) - vd).days) > 1:
                continue
            r = difflib.SequenceMatcher(None, norm(vtitle), ptitle).ratio()
            if r > best[0]:
                best = (r, key)
        if best[0] < 0.5:
            # zweiter Versuch: ein Wort aus dem Ordnernamen (ohne Serienteil) steht im Titel, Datum ±3 Tage
            for key, pday, ptitle, pid in posts:
                if vd and pday and abs((dt.date.fromisoformat(pday) - vd).days) > 3:
                    continue
                words = [w for w in re.sub(r"^\d{4}-\d{2}-\d{2}-", "", pid)[len(key):].split("-") if len(w) >= 5]
                if any(w in norm(vtitle) for w in words):
                    best = (0.5, key)
                    break
        extra = next((k for t, k in EXTRA.items() if norm(vtitle).startswith(t)), None)
        if best[0] < 0.5 and extra:
            best = (0.5, extra)
        if best[0] >= 0.5:
            plan.append((vid, best[1], vtitle))
        else:
            unmatched.append(vtitle)
    print(f"\nZuordnung: {len(plan)} von {len(vids)} Shorts erkannt")
    added = 0
    for vid, key, vtitle in plan:
        already = vid in in_list.get(key, set())
        print(f"  {SERIES[key][0]:<18} {'(schon drin) ' if already else ''}{vtitle[:70]}")
        if APPLY and not already and key in ids:
            call("POST", f"{API}/playlistItems", auth, params={"part": "snippet"},
                 json={"snippet": {"playlistId": ids[key], "resourceId": {"kind": "youtube#video", "videoId": vid}}})
            added += 1
    for t in unmatched:
        print(f"  nicht zugeordnet: {t[:70]}")
    print(f"Eingefügt: {added}")

    # 3) Kanaltexte (übrige brandingSettings unverändert zurückschicken)
    ch, _ = get(f"{API}/channels", auth, part="brandingSettings", mine="true")
    item = ch["items"][0]
    branding = item.get("brandingSettings", {})
    print("\nBisherige Beschreibung:\n" + (branding.get("channel", {}).get("description") or "(leer)"))
    print("\nNeue Beschreibung:\n" + DESCRIPTION)
    print("\nNeue Schlagwörter: " + KEYWORDS)
    if APPLY:
        chan = dict(branding.get("channel", {}))
        chan.update({"description": DESCRIPTION, "keywords": KEYWORDS, "defaultLanguage": "de"})
        branding["channel"] = chan
        branding.pop("image", None)
        call("PUT", f"{API}/channels", auth, params={"part": "brandingSettings"},
             json={"id": item["id"], "brandingSettings": branding})
        print("Kanaltexte gesetzt")

    if APPLY:
        (POSTS / "playlists.json").write_text(json.dumps(ids, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print("posts/playlists.json geschrieben")
    return 0


if __name__ == "__main__":
    sys.exit(main())
