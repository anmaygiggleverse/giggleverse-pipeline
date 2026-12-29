"""Build one lab reel end to end: voices, music, sound effects, animation, captions -> build/episode.mp4
Usage: python pipeline/lab_build.py labs/0001-xyz [--still SCENE:SECONDS ...]
script.json is a list of scenes; each scene is a list of [speaker, line]. Speaker "_" is a silent beat: ["_", seconds].
scenes.py has SCENES (one function per scene) and an optional sfx(scene_number, c) returning [(seconds, name, volume)]."""
import importlib.util, io, json, os, re, subprocess, sys, tempfile
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np, soundfile as sf
import cairosvg
from PIL import Image, ImageDraw, ImageFont
import lab
from lab import C, FONT, INK
EP = os.path.abspath(sys.argv[1]); BUILD = os.path.join(EP, "build"); os.makedirs(BUILD, exist_ok=True)
SR, FPS, LEAD, GAP, TAIL = 24000, 30, 0.12, 0.14, 0.22
# voice, speed, accent, pitch shift (semitones), formant. Keep these fixed so everyone sounds the same in every reel.
V = {"AMAY": ("af_sarah", 1.06, "en-us", 6, "shifted"), "ANVI": ("af_bella", 1.05, "en-us", 4.5, "shifted"), "BOT": ("am_puck", 0.94, "en-us", 7, "shifted")}
COL = {"AMAY": "#FFB27A", "ANVI": "#5FF0E0", "BOT": "#FFE45C"}
ROBOT = "aecho=0.8:0.7:9|17:0.35|0.2,tremolo=f=38:d=0.28,highpass=f=180"

def ff(a, flt):
    with tempfile.TemporaryDirectory() as d:
        sf.write(f"{d}/i.wav", a, SR)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{d}/i.wav", "-af", flt, "-ar", str(SR), f"{d}/o.wav"], check=True)
        return sf.read(f"{d}/o.wav", dtype="float32")[0]
def trim(a):
    n = np.where(np.abs(a) > 0.012)[0]
    return a[max(0, n[0] - 400):n[-1] + 1400] if len(n) else a

# ---- sound effects and music, made from scratch so there is nothing to license ----
rng = np.random.default_rng(7)
def tt(d): return np.arange(int(d * SR)) / SR
def sweep(f0, f1, d, shape=1.0): t = tt(d); return np.sin(2 * np.pi * np.cumsum(f0 + (f1 - f0) * (t / d) ** shape) / SR)
def note(f, d, kind="bell"):
    t = tt(d)
    if kind == "bell": return (np.sin(2*np.pi*f*t) + .4*np.sin(2*np.pi*f*2.76*t)*np.exp(-9*t) + .25*np.sin(2*np.pi*f*2*t)) * np.exp(-5*t)
    return (np.sin(2*np.pi*f*t) + .5*np.sin(4*np.pi*f*t)*np.exp(-14*t) + .2*np.sin(6*np.pi*f*t)*np.exp(-20*t)) * np.exp(-8*t)
def noise(d, lo, hi):
    n = int(d * SR); X = np.fft.rfft(rng.standard_normal(n)); f = np.fft.rfftfreq(n, 1/SR); X[(f < lo) | (f > hi)] = 0
    x = np.fft.irfft(X, n); return x / (np.abs(x).max() + 1e-9)
def seq(fs, step, d, kind="bell"):
    o = np.zeros(int((step*len(fs)+d)*SR))
    for i, f in enumerate(fs): x = note(f, d, kind); k = int(i*step*SR); o[k:k+len(x)] += x
    return o
def sfx(name):
    if name == "pop": return sweep(320, 1100, .09) * np.exp(-28*tt(.09))
    if name == "tick": return note(1300, .09, "pluck") * .8
    if name == "ding": return seq([1318, 1976], .08, .6)
    if name == "tada": return seq([523, 659, 784, 1047, 1318], .07, .8)
    if name == "whoosh": x = noise(.45, 300, 3500); return x * np.sin(np.pi*tt(.45)/.45)**2
    if name == "boing": t = tt(.6); return np.sin(2*np.pi*np.cumsum(190 + 150*np.exp(-3*t)*np.sin(2*np.pi*13*t))/SR) * np.exp(-5*t)
    if name == "slam": t = tt(.6); return np.sin(2*np.pi*np.cumsum(50+110*np.exp(-22*t))/SR)*np.exp(-7*t) + .5*noise(.6, 60, 1500)*np.exp(-20*t)
    if name == "slideup": return sweep(330, 1500, .7, 1.4) * np.minimum(1, (0.7-tt(.7))*12) * .7
    if name == "slidedown": return sweep(1300, 260, .6, .8) * np.minimum(1, (0.6-tt(.6))*12) * .7
    if name == "rain": x = noise(2.2, 1200, 6000); t = tt(2.2); return x * np.minimum(1, t*4) * np.minimum(1, (2.2-t)*3) * .6
    if name == "bzzt": t = tt(.28); return np.sign(np.sin(2*np.pi*95*t)) * (.5+.5*np.sign(np.sin(2*np.pi*23*t))) * .4
    if name == "sneak": return seq([196, 233, 220, 208], .17, .35, "pluck")
    raise KeyError(name)
def music(dur, mood):
    """A bouncy plucked loop. mood: 'lab' (bright and curious) or 'detective' (sneaky)."""
    bpm = 126 if mood == "lab" else 112; b = 60 / bpm / 2; out = np.zeros(int((dur + 2) * SR))
    if mood == "lab": bass, tune = [131, 0, 196, 0, 175, 0, 196, 0, 110, 0, 165, 0, 175, 0, 196, 0], [0, 523, 659, 0, 784, 0, 740, 784, 0, 659, 523, 0, 587, 0, 494, 0]
    else: bass, tune = [110, 0, 0, 165, 0, 0, 156, 0, 147, 0, 0, 165, 0, 0, 104, 0], [0, 0, 440, 0, 523, 0, 0, 494, 0, 0, 415, 0, 440, 0, 0, 0]
    def add(t, x):
        i = int(t * SR)
        if i + len(x) < len(out): out[i:i+len(x)] += x
    hat = noise(.05, 5000, 11000) * np.exp(-70 * tt(.05))
    for i in range(int(dur / b) + 1):
        if bass[i % 16]: add(i*b, .9 * note(bass[i % 16], .4, "pluck"))
        if tune[i % 16] and (i // 16) % 4 != 3: add(i*b, .35 * note(tune[i % 16], .4, "pluck"))
        if i % 2: add(i*b, .16 * hat)
        if mood == "detective" and i % 8 == 4: add(i*b, .3 * noise(.08, 900, 4000) * np.exp(-50*tt(.08)))
    return out[:int(dur * SR)]

def load():
    s = importlib.util.spec_from_file_location("scenes", os.path.join(EP, "scenes.py")); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
def sound():
    from kokoro_onnx import Kokoro
    md = os.environ.get("KOKORO_DIR", "models"); k = Kokoro(f"{md}/kokoro-v1.0.onnx", f"{md}/voices-v1.0.bin")
    TL, voice, T = [], [], 0.0
    for lines in json.load(open(os.path.join(EP, "script.json"))):
        t, info = LEAD, []
        for ln in lines:
            if ln[0] == "_": info.append({"spk": "_", "text": "", "start": t, "end": t + ln[1], "env": []}); t += ln[1]; continue
            v, sp, lang, semi, fm = V[ln[0]]
            a, _ = k.create(ln[1], voice=v, speed=sp, lang=lang)
            a = trim(ff(a, f"rubberband=pitch={2**(semi/12):.5f}:formant={fm}" + ("," + ROBOT if ln[0] == "BOT" else "") + ",highpass=f=120,deesser=i=0.4,equalizer=f=4200:t=q:w=1.2:g=-2"))
            a = a * 0.1 / (np.sqrt(np.mean(a[np.abs(a) > 0.02] ** 2)) + 1e-6)
            hop = SR // FPS; rms = [float(np.sqrt(np.mean(a[i:i+hop]**2))) for i in range(0, len(a), hop)]; m = max(rms) or 1
            info.append({"spk": ln[0], "text": ln[1], "start": t, "end": t + len(a)/SR, "env": [round(min(1, r/m*1.15), 3) for r in rms]})
            voice.append((T + t, a)); t += len(a)/SR + GAP
        dur = round((t - (GAP if lines[-1][0] != "_" else 0) + TAIL) * FPS) / FPS
        TL.append({"dur": dur, "lines": info}); T += dur
    json.dump(TL, open(os.path.join(BUILD, "timeline.json"), "w"))
    n = int(T * SR); vb, fb = np.zeros(n), np.zeros(n)
    def put(buf, at, x):
        i = int(at * SR); x = x[:max(0, n - i)]; buf[i:i+len(x)] += x
    for at, a in voice: put(vb, at, a)
    mod, T0 = load(), 0.0
    for si, sc in enumerate(TL):
        for at, name, vol in getattr(mod, "sfx", lambda i, c: [])(si, C(sc, 0)): put(fb, T0 + at, sfx(name) * vol * 0.22)
        T0 += sc["dur"]
    e = np.convolve(np.abs(vb), np.ones(4800)/4800, "same"); duck = 1 - 0.6 * np.clip(e / 0.03, 0, 1)
    mus = music(T, getattr(mod, "MOOD", "lab")) * 0.075 * duck * np.minimum(1, (T - np.arange(n)/SR) * 1.5)
    sf.write(os.path.join(BUILD, "raw.wav"), np.clip(vb + fb + mus, -1, 1), SR)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{BUILD}/raw.wav", "-af", "acompressor=threshold=-16dB:ratio=2:attack=8:release=160,loudnorm=I=-15:TP=-1.5:LRA=8,aresample=48000", f"{BUILD}/mix.wav"], check=True)
    print("scenes", [round(s["dur"], 2) for s in TL], "total", round(T, 1))
    return TL

def chunks(text, most=22):
    """Short caption groups, broken at punctuation."""
    out, cur = [], []
    for w in text.split():
        if cur and len(" ".join(cur + [w])) > most: out.append(cur); cur = []
        cur.append(w)
        if re.search(r"[.!?,:]$", w): out.append(cur); cur = []
    if cur: out.append(cur)
    return out
def caption(im, sc, t, cy):
    l = next((l for l in sc["lines"] if l["spk"] != "_" and l["start"] - .05 <= t < l["end"] + .12), None)
    if not l: return im
    ws = l["text"].split(); wt = [len(re.sub(r"\W", "", w)) + 2 + (3 if re.search(r"[.!?,]$", w) else 0) for w in ws]
    u = min(.999, max(0, (t - l["start"]) / (l["end"] - l["start"]))) * sum(wt); acc = 0; wi = 0
    for i, w in enumerate(wt):
        if acc <= u: wi = i
        acc += w
    i0 = 0
    for ch in chunks(l["text"]):
        if wi < i0 + len(ch): break
        i0 += len(ch)
    f = ImageFont.truetype(FONT, 82); sp = 22
    d = ImageDraw.Draw(im); wd = [d.textlength(w, font=f) for w in ch]; x = 540 - (sum(wd) + sp * (len(ch) - 1)) / 2
    for on in (False, True):
        xx = x
        for i, w in enumerate(ch):
            hot = i0 + i == wi
            if not on: d.text((xx, cy + 7), w, font=f, fill=INK, anchor="lm", stroke_width=15, stroke_fill=INK)
            else: d.text((xx, cy - (5 if hot else 0)), w, font=f, fill=COL[l["spk"]] if hot else "#fff", anchor="lm", stroke_width=4, stroke_fill=INK)
            xx += wd[i] + sp
    return im
def frame(TL, mod, si, t):
    c = C(TL[si], t)
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920">{mod.SCENES[si](c)}</svg>'
    im = Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svg.encode()))).convert("RGB")
    return caption(im, TL[si], t, getattr(mod, "CAPTION_Y", 1560))
def job(a):
    si, fi = a; return frame(_TL, _M, si, fi / FPS).tobytes()
if __name__ == "__main__":
    tlp = os.path.join(BUILD, "timeline.json"); stills = sys.argv[3:] if "--still" in sys.argv else []
    _TL = json.load(open(tlp)) if stills and os.path.exists(tlp) else sound(); _M = load()
    assert len(_M.SCENES) == len(_TL), "scenes.py and script.json have different scene counts"
    if stills:
        for s in stills:
            a, b = s.split(":"); frame(_TL, _M, int(a), float(b)).save(f"{BUILD}/still_{a}_{float(b):05.2f}.png")
        sys.exit()
    jobs = [(si, fi) for si, s in enumerate(_TL) for fi in range(round(s["dur"] * FPS))]
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", str(FPS), "-i", "-", "-i", f"{BUILD}/mix.wav",
                          "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ac", "2", "-shortest", "-movflags", "+faststart", f"{BUILD}/episode.mp4"], stdin=subprocess.PIPE)
    with Pool(os.cpu_count()) as pool:
        for fr in pool.imap(job, jobs, chunksize=6): p.stdin.write(fr)
    p.stdin.close(); assert p.wait() == 0
    print(f"Built {BUILD}/episode.mp4, {len(jobs)} frames")
