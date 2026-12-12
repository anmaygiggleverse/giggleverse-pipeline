"""Publish an episode as an Instagram Reel (resumable upload of the local file).
Needs env: IG_USER_ID, IG_ACCESS_TOKEN (Facebook Login for Business token). Usage: python pipeline/post_instagram.py episodes/0001-xyz"""
import json, os, sys, time, requests
V = os.environ.get("GRAPH_VERSION", "v25.0"); G = f"https://graph.facebook.com/{V}"
ep = sys.argv[1]; meta = json.load(open(os.path.join(ep, "meta.json")))
uid, tok = os.environ["IG_USER_ID"], os.environ["IG_ACCESS_TOKEN"]
path = os.path.join(ep, "build", "episode.mp4"); size = os.path.getsize(path)
def ok(r):
    if r.status_code >= 400: sys.exit(f"Instagram error {r.status_code}: {r.text}")
    return r.json()
c = ok(requests.post(f"{G}/{uid}/media", data={"media_type": "REELS", "upload_type": "resumable", "caption": meta["instagram_caption"], "access_token": tok}))
cid = c["id"]
with open(path, "rb") as f:
    ok(requests.post(f"https://rupload.facebook.com/ig-api-upload/{V}/{cid}", headers={"Authorization": f"OAuth {tok}", "offset": "0", "file_size": str(size)}, data=f))
for _ in range(20):
    s = ok(requests.get(f"{G}/{cid}", params={"fields": "status_code,status", "access_token": tok}))
    if s.get("status_code") == "FINISHED": break
    if s.get("status_code") in ("ERROR", "EXPIRED"): sys.exit(f"Instagram processing failed: {s}")
    time.sleep(30)
else:
    sys.exit("Instagram processing timed out")
p = ok(requests.post(f"{G}/{uid}/media_publish", data={"creation_id": cid, "access_token": tok}))
print(json.dumps({"instagram_id": p["id"]}))
