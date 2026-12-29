"""Record acted takes: each line is performed from a description of the child and of the moment.
Usage: python act.py OUT_DIR SEED [SEED ...]   The voices are designed from words, never copied from a real child."""
import json, os, sys, time, torch, soundfile as sf
from qwen_tts import Qwen3TTSModel
HERE = os.path.dirname(os.path.abspath(__file__)); out = sys.argv[1]; os.makedirs(out, exist_ok=True); torch.set_num_threads(os.cpu_count())
WHO = {"AMAY": "A real 9-year-old American boy, natural child's voice, bright and clear, talking casually while playing outside with his little sister. Spontaneous and unscripted, never like reading aloud.",
       "ANVI": "A real 5-year-old kindergarten girl, natural small child's voice, slightly husky, charming, clear words, playing outside with her big brother. Spontaneous and unscripted, never like reading aloud."}
ACT = {"0_0": "Gasps with delight at spotting a treat, voice jumping up in excitement.", "0_1": "Grabby and giddy, squealing the words faster and faster, half laughing.", "0_2": "Playfully outraged, whiny on 'no fair', voice rising.",
       "1_0": "Bursting with a sudden idea, talking fast and breathless, then slow and dramatic on 'you lose'.", "1_1": "Giggles first, then brags proudly in a sing-song way.",
       "2_1": "Just a tiny girl trying to hold in a giggle and failing, real bubbly laughter, no words.", "3_0": "Curious and trying not to laugh, drawing out 'um', then whispery and amazed.", "3_1": "Stubborn and funny, speaking stiffly through his teeth, trying hard not to move, then indignant.",
       "3_2": "Bursts into giggles, then teases him, amused, with a laugh in her voice.", "4_0": "Building up to a sneeze with shaky breaths in, then one huge sudden sneeze.", "4_2": "Laughing out loud, then cheering and bouncing with joy.",
       "5_1": "Suddenly puzzled and quiet, slow, a little sad, voice going up at the end.", "5_2": "Slow nervous 'uh-oh', then finds it funny, with a chuckle in his voice.", "6_0": "Amazed and thrilled, a long 'whoa', then talking fast.",
       "6_2": "Sweet, careful and proud, sharing treats, sing-song, happy.", "7_0": "Cheeky and hopeful, a grin in his voice.", "7_1": "Laughing and urgent, silly bossy little sister, almost shouting 'quick'.", "7_3": "Happy uncontrollable little girl's belly laugh, no words."}
L = [(f"{si}_{li}", ln[0], ln[2] if len(ln) > 2 else ln[1]) for si, sc in enumerate(json.load(open(f"{HERE}/script.json"))) for li, ln in enumerate(sc) if ln[0] != "_" and (not os.environ.get("ONLY") or f"{si}_{li}" in os.environ["ONLY"].split(","))]
m = Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign", device_map="cpu", dtype=torch.bfloat16)
for seed in map(int, sys.argv[2:]):
    for who in WHO:
        g = [x for x in L if x[1] == who]
        if not g: continue
        t0 = time.time(); torch.manual_seed(seed)
        w, sr = m.generate_voice_design(text=[x[2] for x in g], instruct=[WHO[who] + " " + ACT[x[0]] for x in g], language="English", max_new_tokens=90)
        for x, a in zip(g, w): sf.write(f"{out}/{x[0]}.{seed}.wav", a, sr)
        print(seed, who, round(time.time() - t0), "s", {x[0]: round(len(a) / sr, 1) for x, a in zip(g, w)}, flush=True)
