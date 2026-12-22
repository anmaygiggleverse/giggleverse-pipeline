"""Upload an episode to YouTube as a public, made-for-kids Short.
Needs env: YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN. Usage: python pipeline/post_youtube.py episodes/0001-xyz"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cta
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload
ep = sys.argv[1]; meta = json.load(open(os.path.join(ep, "meta.json")))
creds = Credentials(None, refresh_token=os.environ["YT_REFRESH_TOKEN"], token_uri="https://oauth2.googleapis.com/token",
                    client_id=os.environ["YT_CLIENT_ID"], client_secret=os.environ["YT_CLIENT_SECRET"],
                    scopes=["https://www.googleapis.com/auth/youtube.upload"])
yt = build("youtube", "v3", credentials=creds)
body = {"snippet": {"title": meta["youtube_title"][:100], "description": cta.add(meta["description"], cta.YT), "tags": meta["tags"], "categoryId": "27"},
        "status": {"privacyStatus": os.environ.get("YT_PRIVACY", "public"), "selfDeclaredMadeForKids": True}}
req = yt.videos().insert(part="snippet,status", body=body, media_body=MediaFileUpload(os.path.join(ep, "build", "episode.mp4"), chunksize=-1, resumable=True))
resp = None
while resp is None:
    _, resp = req.next_chunk()
print(json.dumps({"youtube_id": resp["id"], "url": f"https://youtube.com/shorts/{resp['id']}"}))
