#!/usr/bin/env bash
# Build one episode end to end: voices -> frames -> episode.mp4
# Usage: pipeline/build.sh episodes/0001-xyz
set -euo pipefail
EP="$1"; B="$EP/build"
python pipeline/voices.py "$EP"
rm -rf "$B/frames"; python pipeline/render.py "$EP"
N=$(python -c "import json;print(len(json.load(open('$B/timeline.json'))))")
: > "$B/list.txt"
for ((si=0; si<N; si++)); do
  n=$(ls "$B"/frames/s${si}_*.jpg | wc -l)
  ffmpeg -y -loglevel error -framerate 30 -i "$B/frames/s${si}_%05d.jpg" -frames:v "$n" -c:v libx264 -preset veryfast -crf 19 -pix_fmt yuv420p "$B/clip$si.mp4"
  echo "file 'clip$si.mp4'" >> "$B/list.txt"
done
ffmpeg -y -loglevel error -f concat -safe 0 -i "$B/list.txt" -c copy "$B/video.mp4"
ffmpeg -y -loglevel error -i "$B/video.mp4" -i "$B/narration.wav" -c:v copy -c:a aac -b:a 160k -ar 48000 -ac 2 -shortest -movflags +faststart "$B/episode.mp4"
rm -rf "$B/frames" "$B"/clip*.mp4 "$B/video.mp4"
echo "Built $B/episode.mp4"
