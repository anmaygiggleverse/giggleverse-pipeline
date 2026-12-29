#!/usr/bin/env bash
# Post one built lab reel to YouTube and Instagram and record it in posted.json. Usage: pipeline/post_lab.sh labs/0001-xyz
set -euo pipefail
EP="$1"; NAME="lab-$(basename "$EP").mp4"; SITE=anmaygiggleverse.github.io
test ! -f "$EP/posted.json" || { echo "Already posted."; exit 1; }
git config --global user.name "giggleverse-bot"; git config --global user.email "actions@users.noreply.github.com"
YT=$(python pipeline/post_youtube.py "$EP" | tail -1); echo "YouTube: $YT"
IG='{"instagram_error": true}'
# Instagram fetches the video from a public link: put it on the GitHub Pages site for a few minutes.
if git clone -q --depth 1 "https://x-access-token:${PAGES_TOKEN}@github.com/anmaygiggleverse/$SITE.git" /tmp/pages; then
  mkdir -p /tmp/pages/v; cp "$EP/build/episode.mp4" "/tmp/pages/v/$NAME"
  (cd /tmp/pages && git add v && git commit -qm "Video for $NAME" && git push -q) || true
  for _ in $(seq 1 40); do curl -sfI "https://$SITE/v/$NAME" >/dev/null && break; sleep 15; done
  R=$(IG_VIDEO_URL="https://$SITE/v/$NAME" python pipeline/post_instagram.py "$EP" | tail -1) && [ -n "$R" ] && IG="$R" || true
  (cd /tmp/pages && git rm -q "v/$NAME" && git commit -qm "Remove posted video $NAME" && git push -q) || true
fi
echo "Instagram: $IG"
python -c "import json,sys,datetime;d={**json.loads(sys.argv[1]),**json.loads(sys.argv[2]),'posted_at':datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')};json.dump(d,open(sys.argv[3],'w'),indent=1)" "$YT" "$IG" "$EP/posted.json"
git add "$EP/posted.json"; git commit -qm "Posted lab $(basename "$EP")"
for _ in 1 2 3 4; do git pull -q --rebase origin main && git push -q origin HEAD:main && exit 0; sleep 5; done
echo "Posted, but posted.json could not be saved."; exit 1
