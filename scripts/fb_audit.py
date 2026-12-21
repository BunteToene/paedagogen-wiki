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

# Instagram-Profil nur lesen (Wunsch der Person 21.12.2026: Kontrolle nach der Umbenennung)
ig = os.environ.get("IG_USER_ID")
if ig:
    f_ig = "username,name,biography,website,profile_picture_url,followers_count"
    d = requests.get(f"{GRAPH}/{ig}", params={"fields": f_ig, "access_token": tok}, timeout=60).json()
    if "error" in d:
        print("IG Fehler:", d["error"].get("message"))
    for k in f_ig.split(","):
        v = d.get(k)
        if k == "profile_picture_url":
            v = "ja" if v else "nein"
        print(f"ig_{k}: {v}")
