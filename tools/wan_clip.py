"""Make short animated clips with the free Wan 2.2 (Hugging Face Space) from start pictures.
Usage: python tools/wan_clip.py jobs.json outdir   (jobs: [{"name","image_url","prompt","seconds"}])"""
import json, sys, os, shutil, time
from gradio_client import Client, handle_file
SPACES = os.environ.get("WAN_SPACES", "zerogpu-aoti/wan2-2-fp8da-aoti-faster,r3gm/wan2-2-fp8da-aoti-preview,r3gm/wan2-2-fp8da-aoti-preview2").split(",")
jobs = json.load(open(sys.argv[1])); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
if len(sys.argv) > 4: k, n = int(sys.argv[3]), int(sys.argv[4]); jobs = jobs[k::n]
clients = {}
for j in jobs:
    dest = os.path.join(out, j["name"] + ".mp4")
    if os.path.exists(dest): continue
    for attempt in range(6):
        sp = SPACES[attempt % len(SPACES)]
        try:
            c = clients.get(sp) or Client(sp); clients[sp] = c
            t = time.time()
            res = c.predict(input_image=handle_file(j["image_url"]), prompt=j["prompt"], steps=6,
                            duration_seconds=j.get("seconds", 5), randomize_seed=True, api_name="/generate_video")
            vid = res[0]["video"] if isinstance(res[0], dict) else res[0]
            shutil.copy(vid, dest); print(j["name"], "ok", sp, round(time.time() - t), "s", flush=True); break
        except Exception as e:
            print(j["name"], "fail", sp, repr(e)[:300], flush=True); time.sleep(20)
