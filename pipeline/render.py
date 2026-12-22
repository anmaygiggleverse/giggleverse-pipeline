"""Render every frame of an episode, with subtitles, title card and moral card.
Usage: python pipeline/render.py episodes/0001-xyz [scene numbers...]"""
import importlib.util, io, json, os, sys
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import cairosvg
from PIL import Image, ImageDraw, ImageFont
from rig import C
EP = os.path.abspath(sys.argv[1]); BUILD = os.path.join(EP, "build"); FR = os.path.join(BUILD, "frames")
TL = json.load(open(os.path.join(BUILD, "timeline.json"))); META = json.load(open(os.path.join(EP, "meta.json")))
spec = importlib.util.spec_from_file_location("scenes", os.path.join(EP, "scenes.py")); mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
SCENES = mod.SCENES; FPS = 30
FONT = os.path.join(HERE, "..", "assets", "fonts", "Inter-ExtraBold.otf")
COL = {"N": "#F2A93B", "MO": "#8B5A2B", "TILLY": "#4E9A47", "BONGO": "#8C97A5", "MUM": "#E24D8A"}
def wrap(d, text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        tt = (cur + " " + w).strip()
        if d.textlength(tt, font=font) <= maxw: cur = tt
        else: lines.append(cur); cur = w
    lines.append(cur); return lines
def block(d, lines, font, cy, fill, stroke):
    lh = font.size * 1.22; y = cy - lh * len(lines) / 2
    for ln in lines:
        d.text((540, y + lh / 2), ln, font=font, fill=fill, anchor="mm", stroke_width=stroke[0], stroke_fill=stroke[1]); y += lh
CTA = "Like & Subscribe!"
def cta(d, f, cy=1720):
    """Red 'Like & Subscribe!' button at the bottom of the end card."""
    w = d.textlength(CTA, font=f) + 120; h = 128
    d.rounded_rectangle((540 - w / 2, cy - h / 2, 540 + w / 2, cy + h / 2), radius=64, fill="#E62117", outline="#fff", width=8)
    d.text((540, cy), CTA, font=f, fill="#fff", anchor="mm")
CAP = {}
def caption(si, li):
    if (si, li) in CAP: return CAP[(si, li)]
    im = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(im); F = lambda n: ImageFont.truetype(FONT, n)
    last = len(TL) - 1
    if si == 0:
        block(d, wrap(d, META["title"], F(112), 900), F(112), 480, "#FFD93B", (10, "#6B3E12"))
        d.text((540, 150), "AnMay Giggleverse", font=F(50), fill="#fff", anchor="mm", stroke_width=6, stroke_fill="#2F7A39")
    elif si == last:
        d.text((540, 330), META.get("end_label", "Moral of the story"), font=F(64), fill="#fff", anchor="mm", stroke_width=7, stroke_fill="#2F7A39")
        block(d, wrap(d, META["moral"], F(96), 920), F(96), 560, "#FFD93B", (10, "#6B3E12"))
        cta(d, F(68))
    elif li is not None:
        l = TL[si]["lines"][li]; f = F(56); lines = wrap(d, l["text"], f, 880); h = len(lines) * 56 * 1.22 + 60; cy = 1720
        d.rounded_rectangle((60, cy - h / 2, 1020, cy + h / 2), radius=36, fill=(255, 255, 255, 235), outline=COL.get(l["spk"], "#F2A93B"), width=8)
        block(d, lines, f, cy, "#3A2414", (0, "#000"))
    CAP[(si, li)] = im; return im
def job(a):
    si, fi = a; t = fi / FPS
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920">{SCENES[si](C(TL[si], t))}</svg>'
    im = Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svg.encode()))).convert("RGBA")
    li = None
    for i, l in enumerate(TL[si]["lines"]):
        if l["start"] - 0.1 <= t < l["end"] + 0.25: li = i
    Image.alpha_composite(im, caption(si, li)).convert("RGB").save(f"{FR}/s{si}_{fi:05d}.jpg", quality=90)
if __name__ == "__main__":
    os.makedirs(FR, exist_ok=True)
    assert len(SCENES) == len(TL), f"scenes.py has {len(SCENES)} scenes but script.json has {len(TL)}"
    only = [int(x) for x in sys.argv[2:]] or range(len(TL))
    jobs = [(si, fi) for si in only for fi in range(int(round(TL[si]["dur"] * FPS)))]
    with Pool(os.cpu_count()) as p: p.map(job, jobs, chunksize=8)
    print(f"{len(jobs)} frames")
