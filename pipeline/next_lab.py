"""Print the lab reel to post today, or nothing. Usage: python pipeline/next_lab.py [YYYY-MM-DD]
It is the first folder in labs/ with no posted.json whose post_on date has come. One reel per New York day."""
import datetime, glob, json, os, sys, zoneinfo
ny = zoneinfo.ZoneInfo("America/New_York")
today = sys.argv[1] if len(sys.argv) > 1 else datetime.datetime.now(ny).date().isoformat()
due = None
for d in sorted(glob.glob("labs/[0-9]*")):
    p = os.path.join(d, "posted.json")
    if os.path.exists(p):
        t = datetime.datetime.fromisoformat(json.load(open(p))["posted_at"].rstrip("Z")).replace(tzinfo=datetime.timezone.utc)
        if t.astimezone(ny).date().isoformat() == today: sys.exit()
    elif due is None and json.load(open(os.path.join(d, "meta.json")))["post_on"] <= today: due = d
if due: print(due)
