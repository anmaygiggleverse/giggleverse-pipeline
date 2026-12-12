"""Record narration for an episode with Kokoro (free, Apache 2.0) and write timeline.json.
Usage: python pipeline/voices.py episodes/0001-xyz"""
import json, os, sys, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
ep = sys.argv[1]; out = os.path.join(ep, "build"); os.makedirs(out, exist_ok=True)
models = os.environ.get("KOKORO_DIR", "models")
k = Kokoro(f"{models}/kokoro-v1.0.onnx", f"{models}/voices-v1.0.bin")
# Cast voices. Keep these fixed so characters sound the same every day.
V = {"N": ("af_heart", 0.92, "en-us"), "MO": ("am_puck", 1.05, "en-us"), "MUM": ("af_nicole", 0.95, "en-us"),
     "TILLY": ("bf_emma", 0.9, "en-gb"), "BONGO": ("am_echo", 0.95, "en-us")}
script = json.load(open(os.path.join(ep, "script.json")))
SR, FPS, LEAD, GAP, TAIL = 24000, 30, 0.35, 0.25, 0.6
timeline, audio = [], []
for si, lines in enumerate(script):
    clips, info, t = [], [], LEAD
    for spk, text in lines:
        v, sp, lang = V[spk]
        a, sr = k.create(text, voice=v, speed=sp, lang=lang)
        d = len(a) / SR; hop = SR // FPS
        rms = [float(np.sqrt(np.mean(a[i:i + hop] ** 2))) for i in range(0, len(a), hop)]
        m = max(rms) or 1
        info.append({"spk": spk, "text": text, "start": t, "end": t + d, "env": [round(r / m, 3) for r in rms]})
        clips.append((t, a)); t += d + GAP
    dur = t - GAP + TAIL
    if si == 0: dur = max(dur, 3.5)
    buf = np.zeros(int(dur * SR), dtype=np.float32)
    for st, a in clips:
        i = int(st * SR); buf[i:i + len(a)] += a
    audio.append(buf); timeline.append({"dur": dur, "lines": info})
sf.write(os.path.join(out, "narration.wav"), np.concatenate(audio), SR)
json.dump(timeline, open(os.path.join(out, "timeline.json"), "w"))
print(f"{len(script)} scenes, {sum(s['dur'] for s in timeline):.1f}s")
