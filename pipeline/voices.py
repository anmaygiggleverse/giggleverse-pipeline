"""Record narration for an episode with Kokoro (free, Apache 2.0) and write timeline.json.
Usage: python pipeline/voices.py episodes/0001-xyz"""
import json, os, subprocess, sys, tempfile, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
ep = sys.argv[1]; out = os.path.join(ep, "build"); os.makedirs(out, exist_ok=True)
models = os.environ.get("KOKORO_DIR", "models")
k = Kokoro(f"{models}/kokoro-v1.0.onnx", f"{models}/voices-v1.0.bin")
# Cast voices (voice, speed, accent, pitch shift in semitones, formant). Keep these fixed so characters sound the same every day.
# Kid-friendly cast picked by the owner from a voice sample on 2026-12-14 (Mo 1, Bongo 1, Mum 1):
# Mo and Bongo are soft voices raised so they sound like small, cute kids; Mum is the warmest, calmest voice.
V = {"N": ("af_heart", 0.9, "en-us", 0, "shifted"), "MO": ("af_sky", 1.1, "en-us", 5, "shifted"),
     "MUM": ("af_heart", 0.88, "en-us", 1, "preserved"), "TILLY": ("bf_emma", 0.9, "en-gb", 1.5, "shifted"),
     "BONGO": ("af_nova", 1.0, "en-us", 6, "shifted")}
def pitch(a, semis, formant):
    if not semis: return a
    with tempfile.TemporaryDirectory() as d:
        sf.write(f"{d}/i.wav", a, 24000)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{d}/i.wav", "-af", f"rubberband=pitch={2 ** (semis / 12):.5f}:formant={formant}", f"{d}/o.wav"], check=True)
        return sf.read(f"{d}/o.wav", dtype="float32")[0]
# Soft, pleasant finish: trim rumble, smooth harsh "s" sounds and the 3 to 6 kHz edge, add a little warmth, even loudness.
SOFTEN = "highpass=f=90,deesser=i=0.4,equalizer=f=4200:t=q:w=1.2:g=-3,equalizer=f=220:t=q:w=1:g=2,highshelf=f=9000:g=-2,acompressor=threshold=-20dB:ratio=2.5:attack=15:release=200,loudnorm=I=-16:TP=-1.5:LRA=9,aresample=24000"
script = json.load(open(os.path.join(ep, "script.json")))
SR, FPS, LEAD, GAP, TAIL = 24000, 30, 0.35, 0.25, 0.6
timeline, audio = [], []
for si, lines in enumerate(script):
    clips, info, t = [], [], LEAD
    for spk, text in lines:
        v, sp, lang, semis, fm = V[spk]
        a, sr = k.create(text, voice=v, speed=sp, lang=lang); a = pitch(a, semis, fm)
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
raw = os.path.join(out, "narration_raw.wav"); sf.write(raw, np.concatenate(audio), SR)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", raw, "-af", SOFTEN, "-ac", "1", os.path.join(out, "narration.wav")], check=True); os.remove(raw)
json.dump(timeline, open(os.path.join(out, "timeline.json"), "w"))
print(f"{len(script)} scenes, {sum(s['dur'] for s in timeline):.1f}s")
