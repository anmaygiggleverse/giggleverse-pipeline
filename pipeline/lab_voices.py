"""Record every line of a lab reel with the cast's own voices (Qwen3-TTS, Apache 2.0, free).
Usage: python pipeline/lab_voices.py labs/0001-xyz [more folders]   needs: pip install qwen-tts faster-whisper "av<14"
The cast voices were designed from a written description, not copied from any real person; their reference clips are in
assets/voices/, so everyone sounds the same in every reel. Each line gets three takes; a speech checker keeps the clearest.
Clips are saved in <reel>/voice/ and committed, so building the video never needs the voice model.
A line in script.json can have a third item: what to say aloud when it differs from the caption."""
import json, os, re, sys, difflib, numpy as np, soundfile as sf, torch
from qwen_tts import Qwen3TTSModel
from faster_whisper import WhisperModel
HERE = os.path.dirname(os.path.abspath(__file__)); VD = os.path.join(HERE, "..", "assets", "voices")
TAKES = 3; torch.set_num_threads(os.cpu_count())
m = Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-Base", device_map="cpu", dtype=torch.bfloat16)
ear = WhisperModel("small.en", device="cpu", compute_type="int8")
refs = json.load(open(os.path.join(VD, "voices.json")))
norm = lambda s: re.sub(r"[^a-z ]", "", s.lower()).split()
def score(path, text):
    s = list(ear.transcribe(path, beam_size=3)[0]); heard = "".join(x.text for x in s)
    match = difflib.SequenceMatcher(None, norm(text), norm(heard)).ratio()
    return match, float(np.exp(np.mean([x.avg_logprob for x in s]))) if s else 0.0, heard.strip()
for ep in sys.argv[1:]:
    out = os.path.join(ep, "voice"); os.makedirs(out, exist_ok=True); by = {}
    for si, sc in enumerate(json.load(open(os.path.join(ep, "script.json")))):
        for li, ln in enumerate(sc):
            if ln[0] != "_": by.setdefault(ln[0], []).append((f"{si}_{li}", ln[2] if len(ln) > 2 else ln[1]))
    for who, lines in by.items():
        r = refs[who]; p = m.create_voice_clone_prompt(ref_audio=os.path.join(VD, r["file"]), ref_text=r["text"]); best = {}
        for take in range(TAKES):
            torch.manual_seed(100 + take)
            wavs, sr = m.generate_voice_clone(text=[t for _, t in lines], language="English", voice_clone_prompt=p)
            for (k, t), a in zip(lines, wavs):
                f = os.path.join(out, f"{k}.take.wav"); sf.write(f, a, sr); ma, co, heard = score(f, t); os.remove(f)
                wps = len(t.split()) / (len(a) / sr); val = 3 * ma + co - max(0, wps - 4.2) * .3 - max(0, 1.3 - wps) * .3
                if k not in best or val > best[k][0]: best[k] = (val, a, sr, ma, co, heard, wps)
        for k, t in lines:
            v, a, sr, ma, co, heard, wps = best[k]; sf.write(os.path.join(out, f"{k}.flac"), a, sr)
            print(f"{os.path.basename(ep)} {who:5}{k} match {ma:.2f} clear {co:.2f} {wps:.1f} words/s | {heard}", flush=True)
