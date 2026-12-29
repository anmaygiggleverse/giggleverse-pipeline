"""Second step after act.py: say each acted line again in the approved Amay 1 / Anvi 1 voice, keeping the acting.
The approved clip and the acted clip are both given as the lead-in, so the voice comes from one and the feeling from both.
Usage: python match_voice.py TAKES_DIR OUT_DIR 0_0.5 0_1.4 ...   (the best acted take of each line)"""
import json, os, sys, torch, soundfile as sf
from qwen_tts import Qwen3TTSModel
from qwen_tts.inference.qwen3_tts_model import VoiceClonePromptItem
HERE = os.path.dirname(os.path.abspath(__file__)); VD = os.path.join(HERE, "..", "..", "assets", "voices")
takes, out, picks = sys.argv[1], sys.argv[2], sys.argv[3:]; os.makedirs(out, exist_ok=True); torch.set_num_threads(os.cpu_count())
L = {f"{si}_{li}": (ln[0], ln[2] if len(ln) > 2 else ln[1]) for si, sc in enumerate(json.load(open(f"{HERE}/script.json"))) for li, ln in enumerate(sc) if ln[0] != "_"}
m = Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-Base", device_map="cpu", dtype=torch.bfloat16)
for who, r in json.load(open(f"{VD}/voices.json")).items():
    ks = [p for p in picks if L[p.split(".")[0]][0] == who]
    if not ks: continue
    b = m.create_voice_clone_prompt(ref_audio=f"{VD}/{r['file']}", ref_text=r["text"])[0]; items = []
    for p in ks:
        a = m.create_voice_clone_prompt(ref_audio=f"{takes}/{p}.wav", ref_text=L[p.split(".")[0]][1])[0]
        items.append(VoiceClonePromptItem(ref_code=torch.cat([b.ref_code, a.ref_code], 0), ref_spk_embedding=b.ref_spk_embedding, x_vector_only_mode=False, icl_mode=True, ref_text=b.ref_text + " " + a.ref_text))
    for seed in (1, 2, 3):
        torch.manual_seed(seed)
        W, sr = m.generate_voice_clone(text=[L[p.split(".")[0]][1] for p in ks], language="English", voice_clone_prompt=items, max_new_tokens=90)
        for p, a in zip(ks, W): sf.write(f"{out}/{p.split('.')[0]}.{seed}.wav", a, sr)
