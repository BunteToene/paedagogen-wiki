"""Facebook-Seite nur lesen (Wunsch der Person 18.12.2026): öffentliche Angaben der Seite für Verbesserungsvorschläge."""
import os
import requests

GRAPH = f"https://graph.facebook.com/{os.environ.get('GRAPH_VERSION', 'v27.0')}"
tok, page = os.environ["META_PAGE_TOKEN"], os.environ["FB_PAGE_ID"]
fields = "name,username,link,category,category_list,about,description,website,followers_count,fan_count,verification_status,cover,is_published"
r = requests.get(f"{GRAPH}/{page}", params={"fields": fields, "access_token": tok}, timeout=60)
d = r.json()
if "error" in d:
    print("Fehler:", d["error"].get("message"))
for k in fields.split(","):
    v = d.get(k)
    if k == "cover":
        v = "ja" if v else "nein"
    if k == "category_list" and v:
        v = ", ".join(c.get("name", "") for c in v)
    print(f"{k}: {v}")
r = requests.get(f"{GRAPH}/{page}/call_to_actions", params={"access_token": tok}, timeout=60).json()
print("call_to_actions:", r.get("data") if "data" in r else r.get("error", {}).get("message"))
