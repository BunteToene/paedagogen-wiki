#!/usr/bin/env python3
"""Zeilen für das Zahlen-Board (Datensatz posts), eine pro Abend-Story.

Das Board liest nur den posts-Datensatz. Beim Zahlen-Update die Ausgabe als Zeilen
in posts schreiben (db_write, Schlüssel = id). Felder laut Board Version 14.
Aufruf: python3 tools/story_board_rows.py > story_rows.json
"""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
rows = []
for pj in sorted((ROOT / "posts").glob("*/post.json")):
    post = json.loads(pj.read_text(encoding="utf-8"))
    if post.get("type") != "story":
        continue
    ig = post.get("status", {}).get("instagram", {})
    ins = ig.get("insights", {})
    rows.append({
        "id": pj.parent.name,
        "format": "Story",
        "datum": post["publish_at"][:10],
        "story_variante": post.get("story_variante"),
        "reel": post.get("reel"),
        "gepostet": ig.get("state") == "done",
        "story_reichweite": ins.get("reach"),
        "story_interaktionen": ins.get("total_interactions"),
        "story_profilaufrufe": ins.get("profile_visits"),
        "story_follows": ins.get("follows"),
        "antworten_app": post.get("antworten_app"),
        "zahlen_stand": ins.get("at"),
    })
print(json.dumps(rows, ensure_ascii=False, indent=2))
