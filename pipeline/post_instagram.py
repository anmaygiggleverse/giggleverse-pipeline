"""Publish an episode as an Instagram Reel (resumable upload of the local file).
Needs env: IG_USER_ID, IG_ACCESS_TOKEN (Facebook Login for Business token). Usage: python pipeline/post_instagram.py episodes/0001-xyz"""
import json, os, subprocess, sys, time, requests
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cta
V = os.environ.get("GRAPH_VERSION", "v25.0"); G = f"https://graph.facebook.com/{V}"
ep = sys.argv[1]; meta = json.load(open(os.path.join(ep, "meta.json")))
meta["instagram_caption"] = cta.add(meta["instagram_caption"], cta.IG)
uid, tok = os.environ["IG_USER_ID"], os.environ["IG_ACCESS_TOKEN"]
path = os.path.join(ep, "build", "episode.mp4"); size = os.path.getsize(path) if os.path.exists(path) else 0
def ok(r):
    if r.status_code >= 400: sys.exit(f"Instagram error {r.status_code}: {r.text}")
    return r.json()
vurl = os.environ.get("IG_VIDEO_URL")
if vurl:
    # Meta fetches the video from a public link (reliable for videos over ~60 s).
    cid = ok(requests.post(f"{G}/{uid}/media", data={"media_type": "REELS", "video_url": vurl, "caption": meta["instagram_caption"], "access_token": tok}))["id"]
else:
    c = ok(requests.post(f"{G}/{uid}/media", data={"media_type": "REELS", "upload_type": "resumable", "caption": meta["instagram_caption"], "access_token": tok}))
    cid = c["id"]; up = c.get("uri") or f"https://rupload.facebook.com/ig-api-upload/{V}/{cid}"
    r = subprocess.run(["curl", "-sS", "-X", "POST", up, "-H", f"Authorization: OAuth {tok}", "-H", "offset: 0",
                        "-H", f"file_size: {size}", "--data-binary", f"@{path}"], capture_output=True, text=True)
    print("upload response:", r.stdout, file=sys.stderr)  # Meta sometimes reports failure yet processes; status poll decides
for _ in range(30):
    s = ok(requests.get(f"{G}/{cid}", params={"fields": "status_code,status", "access_token": tok}))
    if s.get("status_code") == "FINISHED": break
    if s.get("status_code") in ("ERROR", "EXPIRED"): sys.exit(f"Instagram processing failed: {s}")
    time.sleep(20)
else:
    sys.exit("Instagram processing timed out")
if os.environ.get("IG_NO_PUBLISH") == "1":
    print(json.dumps({"instagram_container": cid, "status": "FINISHED, not published"})); sys.exit(0)
p = ok(requests.post(f"{G}/{uid}/media_publish", data={"creation_id": cid, "access_token": tok}))
print(json.dumps({"instagram_id": p["id"]}))
