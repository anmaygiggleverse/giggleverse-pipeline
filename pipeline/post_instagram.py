"""Publish an episode as an Instagram Reel (resumable upload of the local file).
Needs env: IG_USER_ID, IG_ACCESS_TOKEN (Facebook Login for Business token). Usage: python pipeline/post_instagram.py episodes/0001-xyz"""
import json, os, subprocess, sys, time, requests
V = os.environ.get("GRAPH_VERSION", "v25.0"); G = f"https://graph.facebook.com/{V}"
ep = sys.argv[1]; meta = json.load(open(os.path.join(ep, "meta.json")))
uid, tok = os.environ["IG_USER_ID"], os.environ["IG_ACCESS_TOKEN"]
path = os.path.join(ep, "build", "episode.mp4"); size = os.path.getsize(path)
def ok(r):
    if r.status_code >= 400: sys.exit(f"Instagram error {r.status_code}: {r.text}")
    return r.json()
c = ok(requests.post(f"{G}/{uid}/media", data={"media_type": "REELS", "upload_type": "resumable", "caption": meta["instagram_caption"], "access_token": tok}))
cid = c["id"]; up = c.get("uri") or f"https://rupload.facebook.com/ig-api-upload/{V}/{cid}"
# Upload with curl --data-binary (the method tested to work with Meta's upload host).
r = subprocess.run(["curl", "-sS", "-X", "POST", up, "-H", f"Authorization: OAuth {tok}", "-H", "offset: 0",
                    "-H", f"file_size: {size}", "--data-binary", f"@{path}"], capture_output=True, text=True)
if '"success":true' not in r.stdout.replace(" ", ""): sys.exit(f"Instagram upload failed: {r.stdout} {r.stderr}")
for _ in range(20):
    s = ok(requests.get(f"{G}/{cid}", params={"fields": "status_code,status", "access_token": tok}))
    if s.get("status_code") == "FINISHED": break
    if s.get("status_code") in ("ERROR", "EXPIRED"): sys.exit(f"Instagram processing failed: {s}")
    time.sleep(30)
else:
    sys.exit("Instagram processing timed out")
if os.environ.get("IG_NO_PUBLISH") == "1":
    print(json.dumps({"instagram_container": cid, "status": "FINISHED, not published"})); sys.exit(0)
p = ok(requests.post(f"{G}/{uid}/media_publish", data={"creation_id": cid, "access_token": tok}))
print(json.dumps({"instagram_id": p["id"]}))
