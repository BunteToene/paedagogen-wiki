#!/usr/bin/env python3
"""Pädagogik-Wiki: liest YouTube-Zahlen (nur lesen, ändert nichts am Kanal).

Ersetzt die Screenshots aus YouTube Studio für die Montags-Analyse:
Kanal (Abos, Videos), je Short der letzten 28 Tage Aufrufe, Ø Wiedergabedauer,
% angesehen, Likes, Kommentare, neue Abos, dazu Herkunft der Aufrufe und Suchwörter.
Braucht YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN mit den Bereichen
youtube.force-ssl (oder youtube.readonly) und yt-analytics.readonly.
Gibt nur Zahlen und Videotitel aus, keine Kommentartexte und keine Namen.
"""
import datetime as dt
import os
import sys

import requests

TIMEOUT = 60
API = "https://www.googleapis.com/youtube/v3"
ANALYTICS = "https://youtubeanalytics.googleapis.com/v2/reports"


def token():
    r = requests.post("https://oauth2.googleapis.com/token", data={
        "client_id": os.environ["YT_CLIENT_ID"], "client_secret": os.environ["YT_CLIENT_SECRET"],
        "refresh_token": os.environ["YT_REFRESH_TOKEN"], "grant_type": "refresh_token"}, timeout=TIMEOUT)
    if r.status_code >= 400:
        sys.exit(f"YouTube-Zugang: Token-Fehler HTTP {r.status_code} (Refresh-Token abgelaufen? Google-Projekt auf „In Produktion“?)")
    return r.json()["access_token"]


def get(url, auth, **params):
    r = requests.get(url, params=params, headers=auth, timeout=TIMEOUT)
    try:
        data = r.json() if r.content else {}
    except ValueError:
        data = {}
    if r.status_code >= 400:
        return None, (data.get("error") or {}).get("message", f"HTTP {r.status_code}")
    return data, None


def report(auth, start, end, metrics, **extra):
    return get(ANALYTICS, auth, ids="channel==MINE", startDate=start, endDate=end, metrics=metrics, **extra)


def main():
    if not all(os.environ.get(n) for n in ("YT_CLIENT_ID", "YT_CLIENT_SECRET", "YT_REFRESH_TOKEN")):
        print("YouTube-Zugang: noch nicht eingetragen, YouTube-Zahlen übersprungen")
        return 0
    auth = {"Authorization": f"Bearer {token()}"}
    end = dt.date.today()
    start = end - dt.timedelta(days=28)
    s, e = start.isoformat(), end.isoformat()

    ch, err = get(f"{API}/channels", auth, part="statistics,contentDetails", mine="true")
    if err or not ch.get("items"):
        print(f"YouTube-Kanal: nicht lesbar ({err or 'kein Kanal'})")
        return 1
    st = ch["items"][0]["statistics"]
    print(f"YouTube-Kanal: Abos {st.get('subscriberCount')}, Videos {st.get('videoCount')}, Aufrufe gesamt {st.get('viewCount')}")
    uploads = ch["items"][0]["contentDetails"]["relatedPlaylists"]["uploads"]

    titles, page = {}, None
    for _ in range(4):  # bis 200 Uploads, reicht für 28 Tage bei 2 Videos pro Tag
        pl, err = get(f"{API}/playlistItems", auth, part="contentDetails,snippet", playlistId=uploads,
                      maxResults=50, pageToken=page)
        for it in (pl or {}).get("items", []):
            titles[it["contentDetails"]["videoId"]] = (it["contentDetails"].get("videoPublishedAt", "")[:16],
                                                       it["snippet"]["title"][:70])
        page = (pl or {}).get("nextPageToken")
        if not page:
            break

    d, err = report(auth, s, e, "views,averageViewDuration,averageViewPercentage,likes,comments,shares,subscribersGained",
                    dimensions="video", sort="-views", maxResults=200)
    print(f"\nJe Video ({s} bis {e}): Aufrufe | Ø Wiedergabe (s) | % angesehen | Likes | Kommentare | Teilen | neue Abos")
    if err:
        print(f"  nicht lesbar ({err})")
    for row in (d or {}).get("rows", []):
        vid, *vals = row
        when, title = titles.get(vid, ("?", vid))
        print(f"  {when} {title}: " + " | ".join(str(round(v, 1)) if isinstance(v, float) else str(v) for v in vals))

    d, err = report(auth, s, e, "views", dimensions="insightTrafficSourceType", sort="-views")
    print("\nHerkunft der Aufrufe: " + (", ".join(f"{r[0]} {r[1]}" for r in (d or {}).get("rows", [])) or f"nicht lesbar ({err})"))

    # Suchwörter sind Freitext von Zuschauern und das Log ist öffentlich: nur häufige (ab 5 Aufrufen), höchstens 10.
    d, err = report(auth, s, e, "views", dimensions="insightTrafficSourceDetail",
                    filters="insightTrafficSourceType==YT_SEARCH", sort="-views", maxResults=10)
    rows = [r for r in (d or {}).get("rows", []) if r[1] >= 5]
    print("Häufige Suchwörter (ab 5 Aufrufen): " + (", ".join(f"„{r[0]}“ {r[1]}" for r in rows) or f"keine ({err or 'zu wenig Daten'})"))
    channel_setup(auth)
    return 0


def channel_setup(auth):
    """Nur lesen: Kanal-Einstellungen und Playlists, alles davon ist auf YouTube ohnehin öffentlich."""
    ch, err = get(f"{API}/channels", auth, part="brandingSettings,status,snippet", mine="true")
    if err or not ch.get("items"):
        print(f"\nKanal-Einstellungen: nicht lesbar ({err})")
        return
    it = ch["items"][0]
    b = it.get("brandingSettings", {}).get("channel", {})
    print("\nKanal-Einstellungen:")
    print(f"  Beschreibung: {len(b.get('description') or it['snippet'].get('description') or '')} Zeichen")
    print(f"  Schlagwörter: {b.get('keywords') or '(keine)'}")
    print(f"  Land: {b.get('country') or '(nicht gesetzt)'}, Sprache: {b.get('defaultLanguage') or '(nicht gesetzt)'}")
    print(f"  Kanaltrailer: {'ja' if b.get('unsubscribedTrailer') else 'nein'}")
    print(f"  Kanal für Kinder: {it.get('status', {}).get('madeForKids')}, eigener Kanalname/URL: {it['snippet'].get('customUrl')}")
    pls, err = get(f"{API}/playlists", auth, part="snippet,contentDetails,status", mine="true", maxResults=50)
    items = (pls or {}).get("items", [])
    print(f"  Playlists: {len(items)}" + ("" if items else f" ({err or 'keine'})"))
    for pl in items:
        print(f"    {pl['snippet']['title']} | {pl['contentDetails']['itemCount']} Videos | {pl['status']['privacyStatus']} | id {pl['id']}")


if __name__ == "__main__":
    sys.exit(main())
