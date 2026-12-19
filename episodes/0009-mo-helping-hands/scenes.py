"""Scene animations for episode 9: Mo and the Helping Hands. Each function draws one scene at time c.t (seconds)."""
import math
from rig import *

MUMC = "#7A4E26"
MOY, BY, TY = 1340, 1390, 1500   # feet on the floor
FLOOR = 1180

# ---- small props for this episode ----
def room(t, rain=True, shake=0.0):
    """Inside Mo's house: a wall, a wooden floor and a window with rain (or sun) outside."""
    dx = shake * 10 * math.sin(t * 60)
    out = f'<g transform="translate({dx:.1f},0)">'
    out += f'<rect x="-30" y="0" width="1140" height="{FLOOR}" fill="#F6E3C4"/>'
    out += "".join(f'<rect x="{x}" y="0" width="40" height="{FLOOR}" fill="#EED6B0" opacity="0.6"/>' for x in range(20, 1080, 120))
    out += f'<rect x="-30" y="{FLOOR}" width="1140" height="{1920 - FLOOR}" fill="#C99A6B"/>'
    out += "".join(f'<path d="M-30 {y} H1110" stroke="#B5845A" stroke-width="5"/>' for y in range(FLOOR + 90, 1920, 110))
    out += f'<rect x="-30" y="{FLOOR - 30}" width="1140" height="34" fill="#9C6B3C"/>'
    # window
    sky = "#8C9DB0" if rain else "#9FDCFF"
    out += f'<rect x="620" y="330" width="340" height="380" rx="16" fill="{sky}" stroke="#9C6B3C" stroke-width="18"/>'
    if rain:
        out += '<g fill="#E9EEF3"><ellipse cx="720" cy="400" rx="80" ry="34"/><ellipse cx="840" cy="390" rx="90" ry="40"/></g>'
        for k in range(12):
            x = 640 + (k * 53) % 300
            y = 420 + ((t * 420 + k * 97) % 280)
            out += f'<path d="M{x} {y:.0f} l-8 26" stroke="#D7E7F5" stroke-width="5" stroke-linecap="round"/>'
    else:
        out += f'<circle cx="880" cy="410" r="{50 + 3 * math.sin(t * 2):.1f}" fill="#FFE066"/>'
    out += '<path d="M790 330 V710 M620 520 H960" stroke="#9C6B3C" stroke-width="12"/>'
    # a little banana picture on the wall
    out += '<rect x="150" y="380" width="200" height="160" rx="10" fill="#FFF8E6" stroke="#B5813F" stroke-width="12"/>' + banana(250, 470, 0.9, -10)
    return out + '</g>'
def armchair_back(x, y, s=1.0):
    return g(x, y, s, '<rect x="-150" y="-260" width="300" height="300" rx="70" fill="#E46A6A" stroke="#B54848" stroke-width="7"/>'
                      '<rect x="-150" y="20" width="300" height="110" rx="30" fill="#D95B5B" stroke="#B54848" stroke-width="7"/>'
                      '<rect x="-130" y="130" width="26" height="50" fill="#7A5230"/><rect x="104" y="130" width="26" height="50" fill="#7A5230"/>')
def armchair_front(x, y, s=1.0):
    return g(x, y, s, '<rect x="-185" y="-60" width="70" height="180" rx="35" fill="#E46A6A" stroke="#B54848" stroke-width="7"/>'
                      '<rect x="115" y="-60" width="70" height="180" rx="35" fill="#E46A6A" stroke="#B54848" stroke-width="7"/>')
def book(x, y, s=1.0, rot=0, col="#4FA3E0"):
    """An open book seen from the front."""
    b = (f'<path d="M0 0 Q-50 -16 -100 -6 V60 Q-50 50 0 66 Z" fill="#fff" stroke="{col}" stroke-width="8" stroke-linejoin="round"/>'
         f'<path d="M0 0 Q50 -16 100 -6 V60 Q50 50 0 66 Z" fill="#fff" stroke="{col}" stroke-width="8" stroke-linejoin="round"/>'
         '<path d="M-80 14 H-20 M-80 30 H-20 M20 14 H80 M20 30 H80" stroke="#BFD6E8" stroke-width="5"/>')
    return g(x, y, s, b, rot=rot)
def footprints(x0, x1, y, n, u):
    out = ""
    for k in range(n):
        if u * n < k + 0.5: break
        x = lerp(x0, x1, k / max(1, n - 1))
        out += f'<ellipse cx="{x:.0f}" cy="{y + (14 if k % 2 else -14)}" rx="20" ry="12" fill="#8B5A2B" opacity="0.45"/>'
    return out
def star(x, y, s=1.0, col="#FFD93B"):
    pts = " ".join(f"{x + (40 if i % 2 == 0 else 17) * s * math.cos(math.pi * i / 5 - math.pi / 2):.0f},{y + (40 if i % 2 == 0 else 17) * s * math.sin(math.pi * i / 5 - math.pi / 2):.0f}" for i in range(10))
    return f'<polygon points="{pts}" fill="{col}" stroke="#E0A800" stroke-width="3"/>'
def sparkles(x, y, t, n=6, r=90, on=1.0):
    if on <= 0: return ""
    return "".join(star(x + r * math.cos(t * 3 + k * 6.28 / n), y + r * 0.7 * math.sin(t * 3 + k * 6.28 / n), (0.35 + 0.2 * abs(math.sin(t * 5 + k))) * on) for k in range(n))
def badge(x, y, num, label, pop=1.0):
    """A step-number badge with a short label."""
    if pop <= 0: return ""
    s = 0.6 + 0.4 * ease(pop) + 0.08 * math.sin(math.pi * clamp(pop * 1.2))
    fs = 62 if len(label) <= 8 else (50 if len(label) <= 11 else 42)
    b = (f'<rect x="-290" y="-70" width="580" height="140" rx="70" fill="#fff" stroke="#4FA3E0" stroke-width="10"/>'
         f'<circle cx="-220" cy="0" r="56" fill="#4FA3E0"/>'
         f'<text x="-220" y="22" font-family="sans-serif" font-weight="bold" font-size="66" fill="#fff" text-anchor="middle">{num}</text>'
         f'<text x="40" y="{fs * 0.36:.0f}" font-family="sans-serif" font-weight="bold" font-size="{fs}" fill="#3A2414" text-anchor="middle">{label}</text>')
    return g(x, y, s, b)
def word(x, y, txt, s=1.0, col="#4FA3E0", rot=0):
    w = 70 + 46 * len(txt)
    b = (f'<rect x="{-w / 2:.0f}" y="-62" width="{w:.0f}" height="124" rx="62" fill="#fff" stroke="{col}" stroke-width="10"/>'
         f'<text y="24" font-family="sans-serif" font-weight="bold" font-size="72" fill="{col}" text-anchor="middle">{txt}</text>')
    return g(x, y, s, b, rot=rot)
def label(x, y, txt, size=50, col="#3A2414"):
    base = f'x="{x:.0f}" y="{y:.0f}" font-family="sans-serif" font-weight="bold" font-size="{size}" text-anchor="middle"'
    return f'<text {base} fill="#fff" stroke="#fff" stroke-width="12" stroke-linejoin="round">{txt}</text><text {base} fill="{col}">{txt}</text>'
def big_q(x, y, txt, s=1.0, col="#4FA3E0", size=130):
    return g(x, y, s, f'<circle r="120" fill="#fff" stroke="{col}" stroke-width="14"/>'
                      f'<text y="{size * 0.35:.0f}" font-family="sans-serif" font-weight="bold" font-size="{size}" fill="{col}" text-anchor="middle">{txt}</text>')
def confetti(t, n=18, seed=0.0):
    out = ""
    cols = ["#FF6FA8", "#FFD93B", "#4FA3E0", "#86CF6E", "#F2A93B"]
    for k in range(n):
        ph = (t * 0.18 + k / n + seed) % 1
        x = 60 + 960 * ((k * 0.61 + seed) % 1) + 30 * math.sin(t * 2 + k)
        y = lerp(700, 1650, ph)
        out += f'<rect x="{x:.0f}" y="{y:.0f}" width="22" height="12" rx="3" fill="{cols[k % 5]}" transform="rotate({(t * 200 + k * 40) % 360:.0f} {x:.0f} {y:.0f})"/>'
    return out
def mum(c, x, y=1330, s=1.1, arms=None, face="smile", flip=False, look=10, walk=None, extra=""):
    sp = c.op("MUM")
    return monkey(x, y, s, arms or ("wave" if sp > 0 else "down"), face, flip=flip, look=look, bow=True, c=MUMC, op=sp, walk=walk, blink=c.blink(2), extra=extra)
def mum_in_chair(c, x, t, arms="hug", face="smile", look=-8, book_on=True):
    """Mum sitting in her comfy chair, facing left."""
    out = armchair_back(x, 1300, 1.0)
    extra = book(0, 50, 0.9, 0, "#E24D8A") if book_on else ""
    out += mum(c, x, 1190 + bob(t, 1.5, 3), 1.0, arms=arms, face=face, look=look, extra=extra)
    return out + armchair_front(x, 1300, 1.0)

# ---- new props for this episode ----
SOCKC = ["#FF6FA8", "#4FA3E0", "#86CF6E", "#FFD93B"]
def sock(x, y, s=1.0, col="#FF6FA8", rot=0):
    """A little sock: a leg with a foot pointing right and a white stripe at the top."""
    b = (f'<path d="M-22 -60 H22 V20 H62 Q80 20 80 40 Q80 60 62 60 H-10 Q-22 60 -22 48 Z" fill="{col}" stroke="#3A2414" stroke-opacity="0.3" stroke-width="5" stroke-linejoin="round"/>'
         '<rect x="-22" y="-60" width="44" height="16" fill="#fff" opacity="0.8"/>')
    return g(x, y, s, b, rot=rot)
def basket(x, y, s=1.0, full=1.0, t=0.0):
    """A wicker laundry basket with socks peeking out (full 0..1)."""
    b = ""
    for k in range(int(round(4 * full))):
        b += sock(-90 + 60 * k, -100 + 6 * math.sin(t * 2 + k), 0.8, SOCKC[k % 4], -20 + 14 * k)
    b += '<path d="M-150 -90 H150 L125 60 H-125 Z" fill="#D9A55B" stroke="#9C6B3C" stroke-width="8" stroke-linejoin="round"/>'
    b += "".join(f'<path d="M{-140 + 4 * k} {-55 + 35 * k} H{140 - 4 * k}" stroke="#B5813F" stroke-width="6"/>' for k in range(3))
    b += '<rect x="-160" y="-104" width="320" height="26" rx="13" fill="#C99A55" stroke="#9C6B3C" stroke-width="6"/>'
    return g(x, y, s, b)
def toy_block(x, y, s=1.0, col="#E24D4D", letter="A", rot=0):
    b = (f'<rect x="-40" y="-40" width="80" height="80" rx="10" fill="{col}" stroke="#3A2414" stroke-opacity="0.3" stroke-width="5"/>'
         f'<text y="20" font-family="sans-serif" font-weight="bold" font-size="56" fill="#fff" text-anchor="middle">{letter}</text>')
    return g(x, y, s, b, rot=rot)
def toy_book(x, y, s=1.0, col="#4FA3E0", rot=0):
    """A closed picture book lying on the floor."""
    b = (f'<rect x="-70" y="-24" width="140" height="48" rx="8" fill="{col}" stroke="#3A2414" stroke-opacity="0.3" stroke-width="5"/>'
         '<rect x="-60" y="10" width="120" height="10" fill="#fff" opacity="0.85"/><circle cx="0" cy="-6" r="10" fill="#FFD93B"/>')
    return g(x, y, s, b, rot=rot)
def teddy(x, y, s=1.0, rot=0):
    T, P = "#C98B4F", "#F2CFA5"
    b = (f'<circle cx="-42" cy="-92" r="20" fill="{T}"/><circle cx="42" cy="-92" r="20" fill="{T}"/>'
         f'<ellipse cx="0" cy="10" rx="52" ry="58" fill="{T}"/><ellipse cx="0" cy="20" rx="30" ry="34" fill="{P}"/>'
         f'<circle cx="-50" cy="54" r="20" fill="{T}"/><circle cx="50" cy="54" r="20" fill="{T}"/>'
         f'<circle cx="-56" cy="-4" r="18" fill="{T}"/><circle cx="56" cy="-4" r="18" fill="{T}"/>'
         f'<circle cx="0" cy="-62" r="48" fill="{T}"/><ellipse cx="0" cy="-48" rx="22" ry="16" fill="{P}"/>'
         '<circle cx="-16" cy="-72" r="6" fill="#3A2414"/><circle cx="16" cy="-72" r="6" fill="#3A2414"/><circle cx="0" cy="-54" r="7" fill="#3A2414"/>'
         '<path d="M-8 -42 Q0 -36 8 -42" stroke="#3A2414" stroke-width="4" fill="none" stroke-linecap="round"/>')
    return g(x, y, s, b, rot=rot)
def toy_box_back(x, y, s=1.0):
    return g(x, y, s, '<rect x="-150" y="-130" width="300" height="40" fill="#6B4A1E"/>')
def toy_box_front(x, y, s=1.0):
    b = ('<rect x="-160" y="-100" width="320" height="170" rx="14" fill="#4FA3E0" stroke="#2E78B5" stroke-width="8"/>'
         '<text y="10" font-family="sans-serif" font-weight="bold" font-size="54" fill="#fff" text-anchor="middle">TOYS</text>')
    return g(x, y, s, b)
def spoon(x, y, s=1.0, rot=0):
    b = '<ellipse cx="0" cy="-40" rx="18" ry="26" fill="#C9D3DD" stroke="#8C97A5" stroke-width="4"/><rect x="-6" y="-16" width="12" height="70" rx="6" fill="#C9D3DD" stroke="#8C97A5" stroke-width="4"/>'
    return g(x, y, s, b, rot=rot)
def napkin(x, y, s=1.0, col="#86CF6E"):
    return g(x, y, s, f'<path d="M-40 -30 H40 L30 30 H-30 Z" fill="{col}" stroke="#4E9A47" stroke-width="4"/><path d="M-30 -10 H30" stroke="#fff" stroke-width="4" opacity="0.7"/>')
def table(x, y, s=1.0, n_spoons=0, napkins=0):
    """A low table, with up to 3 places of napkins and spoons."""
    b = '<rect x="-210" y="-20" width="420" height="34" rx="10" fill="#B5813F" stroke="#7A5230" stroke-width="6"/>'
    b += '<rect x="-180" y="14" width="26" height="150" fill="#9C6B3C"/><rect x="154" y="14" width="26" height="150" fill="#9C6B3C"/>'
    for k in range(3):
        px = -130 + 130 * k
        b += f'<ellipse cx="{px}" cy="-30" rx="50" ry="14" fill="#fff" stroke="#BFD6E8" stroke-width="5"/>'
        if k < napkins: b += napkin(px - 10, -58, 0.5, SOCKC[k])
        if k < n_spoons: b += spoon(px + 40, -50, 0.55, 75)
    return g(x, y, s, b)
def kitchen(x, y, s=1.0, t=0.0, steam=True):
    """A kitchen counter with a cooker, a pan and a knife block: grown-up jobs."""
    b = '<rect x="-170" y="-260" width="340" height="260" rx="10" fill="#E9EEF3" stroke="#8C97A5" stroke-width="7"/>'
    b += '<rect x="-180" y="-280" width="360" height="30" rx="8" fill="#9C6B3C"/>'
    b += '<rect x="-140" y="-210" width="160" height="150" rx="12" fill="#3A2414" opacity="0.8"/><circle cx="110" cy="-200" r="14" fill="#8C97A5"/><circle cx="110" cy="-150" r="14" fill="#8C97A5"/>'
    # pan on the cooker
    b += '<path d="M-130 -280 Q-130 -230 -60 -230 Q10 -230 10 -280 Z" fill="#5B6470"/><rect x="10" y="-290" width="90" height="16" rx="8" fill="#3A2414"/>'
    if steam:
        for k in range(3):
            ph = (t * 0.8 + k / 3) % 1
            b += f'<path d="M{-100 + 30 * k} {-300 - 80 * ph:.0f} q-14 -20 0 -40 q14 -20 0 -40" stroke="#fff" stroke-width="8" fill="none" stroke-linecap="round" opacity="{0.9 * (1 - ph):.2f}"/>'
    # knife block (handles only)
    b += '<path d="M110 -280 L150 -280 L160 -380 L120 -380 Z" fill="#7A5230"/>'
    b += "".join(f'<rect x="{122 + 12 * k}" y="-410" width="9" height="36" rx="4" fill="#3A2414"/>' for k in range(3))
    return g(x, y, s, b)
def lamp(x, swing, on=False):
    out = f'<g transform="translate({x},0) rotate({swing:.1f})"><path d="M0 0 V170" stroke="#7A5230" stroke-width="6"/>'
    out += '<path d="M-70 240 Q-60 170 0 170 Q60 170 70 240 Z" fill="#FFD93B" stroke="#E0A800" stroke-width="6"/>'
    if on: out += '<circle cy="250" r="26" fill="#FFF4C2"/>'
    return out + '</g>'
def tick(x, y, s=1.0, col="#4E9A47"):
    return g(x, y, s, f'<circle r="44" fill="#fff" stroke="{col}" stroke-width="8"/><path d="M-20 2 L-4 18 L22 -14" stroke="{col}" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
def no_mark(x, y, s=1.0, col="#E24D4D"):
    return g(x, y, s, f'<circle r="44" fill="#fff" stroke="{col}" stroke-width="8"/><path d="M-16 -16 L16 16 M16 -16 L-16 16" stroke="{col}" stroke-width="10" stroke-linecap="round"/>')
def heart(x, y, s=1.0, col="#FF6FA8"):
    return g(x, y, s, f'<path d="M0 30 C-60 -10 -40 -60 0 -30 C40 -60 60 -10 0 30 Z" fill="{col}"/>')
def bubble(x, y, txt, s=1.0, col="#4FA3E0", tail=-1):
    """A speech bubble with a little tail pointing down-left (tail=-1) or down-right (tail=1)."""
    w = 70 + 34 * len(txt)
    b = (f'<path d="M{tail * 40} 50 L{tail * 70} 110 L{tail * 100} 50 Z" fill="#fff" stroke="{col}" stroke-width="8" stroke-linejoin="round"/>'
         f'<rect x="{-w / 2:.0f}" y="-56" width="{w:.0f}" height="112" rx="50" fill="#fff" stroke="{col}" stroke-width="8"/>'
         f'<rect x="{tail * 40 - 4 if tail > 0 else tail * 100 + 4}" y="40" width="56" height="14" fill="#fff"/>'
         f'<text y="18" font-family="sans-serif" font-weight="bold" font-size="52" fill="#3A2414" text-anchor="middle">{txt}</text>')
    return g(x, y, s, b)
def ear_spots(x, y, s, flip):
    """World positions of the two sock spots on Bongo's ears (the near ear, and the tip of the far one)."""
    sx = -1 if flip else 1
    return [(x + sx * -40 * s, y - 125 * s), (x + sx * 110 * s, y - 118 * s)]
def mess(t, show=(1, 1, 1), glow=(0, 0, 0)):
    """The toys on the floor: blocks, books and a teddy. show/glow are 0..1 per group."""
    out = ""
    if show[0]:
        for x, y, col, l, r in ((300, 1530, "#E24D4D", "A", -10), (390, 1560, "#FFD93B", "B", 12), (340, 1470, "#86CF6E", "C", 4)):
            out += toy_block(x, y, 0.8 * show[0], col, l, r)
        if glow[0]: out += sparkles(345, 1510, t, 4, 90, glow[0])
    if show[1]:
        out += toy_book(560, 1570, 0.9 * show[1], "#E24D8A", 8) + toy_book(640, 1530, 0.9 * show[1], "#4FA3E0", -6)
        if glow[1]: out += sparkles(600, 1540, t, 4, 100, glow[1])
    if show[2]:
        out += teddy(800, 1530, 0.7 * show[2], -12)
        if glow[2]: out += sparkles(800, 1500, t, 4, 90, glow[2])
    return out
def flyto(x0, y0, x1, y1, u, h=200):
    return lerp(x0, x1, u), lerp(y0, y1, u) - h * math.sin(math.pi * u)

# ---- scenes ----
def s0(c):
    t = c.t
    out = room(t, rain=False)
    out += basket(170, 1450, 0.7, 1.0, t)
    out += toy_box_back(960, 1500, 0.6) + teddy(935, 1415, 0.45, 10 * math.sin(t * 2)) + toy_box_front(960, 1500, 0.6)
    for k in range(3):
        out += heart(330 + 210 * k, 860 + 18 * math.sin(t * 3 + k), 0.8 + 0.1 * math.sin(t * 4 + k), SOCKC[k])
    out += monkey(330, MOY - abs(math.sin(t * 3)) * 15, 1.1, "wave", "grin", look=8, blink=c.blink())
    out += tortoise(600, TY + 40, 0.5, flip=True, look=-6, blink=c.blink(2), headbob=bob(t, 3, 6))
    out += elephant(780, BY - 10, 0.7, "grin", flip=True, lift=0.5 + 0.2 * math.sin(t * 3), look=-8, blink=c.blink(1))
    return out
def s1(c):
    t = c.t
    out = room(t, rain=False)
    out += kitchen(890, FLOOR + 60, 0.9, t)
    out += basket(170, 1460, 0.75, 1.0, t)
    out += mess(t)
    # line 1: name each job as it is said
    if c.st(1) <= t < c.en(1):
        d = c.en(1) - c.st(1)
        for k, (x, y, txt) in enumerate(((170, 1250, "SOCKS"), (520, 1440, "TOYS"), (890, 820, "LUNCH"))):
            st = c.st(1) + d * (0.12 + 0.3 * k)
            if t >= st: out += word(x, y, txt, 0.55 * c.u(st, st + 0.3), "#E24D8A")
    # Mum bustles between the basket and the kitchen, then stops to sigh on line 2
    busy = t < c.st(2)
    if busy:
        ph = (t * 0.25) % 1
        mx = lerp(560, 820, 0.5 - 0.5 * math.cos(ph * 2 * math.pi))
        flip = math.sin(ph * 2 * math.pi) < 0
        out += mum(c, mx, MOY - 20, 1.05, arms="hug", flip=flip, look=10, walk=t * 9)
    else:
        out += mum(c, 760, MOY - 20, 1.05, arms="up" if c.st(2) <= t < c.en(2) else "hug", face="o" if c.st(2) <= t < c.st(2) + 0.6 else "smile", flip=True, look=-10)
        if c.st(2) <= t < c.en(2):
            out += label(760, 1000, "PHEW!", 60, "#E24D8A")
    # Mo: looks at his hands, then at his tail, then offers it
    look_hands = c.st(3) <= t < (c.st(3) + c.en(3)) / 2
    look_tail = (c.st(3) + c.en(3)) / 2 <= t < c.en(3)
    offer = t >= c.st(4)
    if look_hands:
        arms, flip, rot, lk = ((-50, -30), (50, -30)), False, 0, 0
    elif look_tail:
        arms, flip, rot, lk = "down", True, -8 + 4 * math.sin(t * 8), -12
    elif offer:
        arms, flip, rot, lk = "offer", False, 4 * math.sin(t * 3), 10
    else:
        arms, flip, rot, lk = "down", False, 2 * math.sin(t * 2), 10
    out += monkey(300, MOY, 1.05, arms, "o" if look_hands else "smile", flip=flip, rot=rot, op=c.op("MO"), look=lk, blink=c.blink())
    if look_hands: out += label(300, 1020, "HANDS?", 50, "#8B5A2B")
    if look_tail: out += label(300, 1020, "TAIL?", 50, "#8B5A2B")
    if offer: out += big_q(300, 880, "?", 0.45 + 0.04 * math.sin(t * 5))
    return out
def s2(c):
    t = c.t
    out = room(t, rain=False)
    out += kitchen(890, FLOOR + 60, 0.9, t)
    arrive = c.u(0.1, c.en(0))
    walking = 0 < arrive < 1
    tx, bx = lerp(1250, 560, arrive), lerp(1450, 830, arrive)
    if c.st(1) <= t < c.en(1):
        p = c.u(c.st(1), c.st(1) + 0.4)
        out += word(540, 300, "JOBS AT HOME", 0.62 * p, "#4FA3E0")
        out += '<rect x="90" y="420" width="900" height="380" rx="40" fill="#fff" opacity="0.85"/>'
        out += basket(250, 720, 0.75 * p, 1.0, t) + toy_box_back(540, 740, 0.7 * p) + toy_box_front(540, 740, 0.7 * p) + table(820, 660, 0.6 * p, 3, 3)
    small = c.st(2) <= t < c.en(2)
    if small: out += big_q(270, 840, "?", 0.45 + 0.04 * math.sin(t * 5))
    if c.st(3) <= t < c.en(3):
        out += word(540, 460, "BIG OR SMALL", 0.62 * c.u(c.st(3), c.st(3) + 0.4), "#4E9A47")
        out += sparkles(540, 640, t, 6, 200, 0.6)
    out += monkey(270, MOY + (40 if small else 0), 1.05 * (0.88 if small else 1), "hug" if small else ("wide" if t >= c.st(3) else "down"), "smile",
                  op=c.op("MO"), look=10, blink=c.blink(), rot=(4 * math.sin(t * 3) if small else 0))
    laugh = t < c.en(0)
    out += tortoise(tx, TY + 20, 0.55, flip=True, look=-6, op=c.op("TILLY"), blink=c.blink(0.4), walk=t * 8 if walking else None,
                    headbob=bob(t, 9 if laugh else 3, 10 if laugh else 6))
    happy = t >= c.st(4)
    out += elephant(bx, BY - (abs(math.sin(t * 7)) * 35 if happy else 0), 0.72, "grin" if happy else "smile", flip=True,
                    lift=(0.6 + 0.3 * math.sin(t * 5)) if happy else 0.3, op=c.op("BONGO"), look=-8, blink=c.blink(1.1), walk=t * 8 if walking else None)
    return out
def s3(c):
    t = c.t
    out = room(t, rain=False)
    up = c.st(1) <= t < c.st(3)
    out += lamp(150, 6 * math.sin(t * 1.5), on=up)
    out += badge(540, 240, 1, "LOOK AROUND", c.u(0.1, 0.6))
    if c.st(2) <= t < c.st(3):
        out += word(330, 640, "FINE!", 0.55 * c.u(c.st(2), c.st(2) + 0.3), "#F2A93B", 6)
    down = t >= c.st(3)
    if c.st(4) <= t:
        d = c.en(4) - c.st(4)
        gl = [c.u(c.st(4) + d * k * 0.3, c.st(4) + d * k * 0.3 + 0.3) for k in range(3)]
        out += mess(t, glow=gl)
    else:
        out += mess(t)
    if c.st(3) <= t < c.st(4):
        out += '<path d="M600 1060 V1200 M600 1200 l-24 -26 M600 1200 l24 -26" stroke="#4FA3E0" stroke-width="12" stroke-linecap="round"/>'
    happy = t >= c.st(5)
    by = BY - 60 - (abs(math.sin(t * 8)) * 35 if happy else 0)
    tilt = -16 if up else (10 if down and not happy else 0)
    out += g(600, by, 1, elephant(0, 0, 0.72, "o" if c.st(1) <= t < c.st(2) else "grin" if happy else "smile", flip=False,
                                  lift=(0.9 if up else 0.3 + 0.1 * math.sin(t * 2)), op=c.op("BONGO"), look=(4 if up else 8), blink=c.blink(1.1)), rot=tilt)
    if t < c.en(0):
        out += big_q(260, 860, "?", 0.45 + 0.04 * math.sin(t * 5))
    out += monkey(220, MOY - 40, 1.0, "up" if happy else "down", "smile", look=8, blink=c.blink(), rot=3 * math.sin(t * 2))
    out += tortoise(900, TY - 20, 0.5, flip=True, look=-6, op=c.op("TILLY"), blink=c.blink(0.4), headbob=bob(t, 3, 6))
    return out
def s4(c):
    t = c.t
    out = room(t, rain=False)
    out += badge(540, 240, 2, "ASK", c.u(0.1, 0.6))
    out += basket(540, 1500, 0.65, 0.0 if t >= c.st(3) else 1.0, t)
    # Mo walks over to Mum on line 1 and asks
    walk_u = c.u(c.st(1) - 0.2, c.st(1) + 0.9)
    mx = lerp(250, 520, walk_u)
    out += footprints(250, mx, MOY + 230, 5, walk_u)
    ask = c.st(1) <= t < c.en(1)
    if ask:
        out += bubble(560, 760, "HOW CAN I HELP?", 0.8 * c.u(c.st(1), c.st(1) + 0.3), "#8B5A2B")
    out += mum(c, 850, MOY - 20, 1.05, arms="offer" if c.st(2) <= t < c.en(2) else "hug", flip=True, look=-10, face="grin" if c.st(2) <= t < c.en(2) else "smile")
    out += monkey(mx, MOY, 1.0, "wave" if ask else ("hug" if t >= c.st(3) else "down"), "smile", op=c.op("MO"), look=10, blink=c.blink(),
                  walk=t * 9 if 0 < walk_u < 1 else None)
    # Bongo matches socks: pairs line up (line 3); then he wears them on his ears (line 4-5); then fixes it (line 6)
    bx, bs, flipb = 230, 0.62, False
    on_ears = c.st(4) <= t < c.st(6)
    jump = abs(math.sin(t * 6)) * 25 if on_ears else 0
    by = BY + 60 - jump
    out += elephant(bx, by, bs, "grin" if on_ears else "smile", flip=flipb, lift=0.4 + 0.2 * math.sin(t * 3), op=c.op("BONGO"), look=8, blink=c.blink(1.1))
    if t >= c.st(3):
        pairs = c.u(c.st(3), c.st(3) + 1.2)
        fix = c.u(c.st(6), c.st(6) + 0.8)
        spots = ear_spots(bx, by, bs, flipb)
        for k in range(4):
            rx, ry = 420 + 70 * k + (30 if k % 2 else 0), 1080 + 0  # row of pairs on a shelf
            px, py = 470 + 140 * (k // 2) + 50 * (k % 2), 1100
            if t < c.st(4):
                x, y = flyto(540, 1420, px, py, pairs, 120)
            elif k < 2 and t < c.st(6):
                ex, ey = spots[k]
                u2 = c.u(c.st(4), c.st(4) + 0.6)
                x, y = flyto(px, py, ex, ey, u2, 100)
            elif k < 2:
                ex, ey = spots[k]
                x, y = flyto(ex, ey, px, py, fix, 100)
            else:
                x, y = px, py
            rot = 0 if not (k < 2 and on_ears) else 180 + 10 * math.sin(t * 6 + k)
            out += sock(x, y, 0.6, SOCKC[k // 2], rot)
        if c.st(5) <= t < c.en(5):
            out += word(540, 900, "PAIRS!", 0.6 * c.u(c.st(5), c.st(5) + 0.3), "#4E9A47")
        if t >= c.st(6):
            out += tick(760, 1100, 0.8 * fix)
    out += tortoise(600, TY + 20, 0.45, flip=False, look=-6 if on_ears else 6, op=c.op("TILLY"), blink=c.blink(0.4), headbob=bob(t, 3, 6))
    return out
def s5(c):
    t = c.t
    out = room(t, rain=False)
    out += badge(540, 240, 3, "RIGHT SIZE", c.u(0.1, 0.6))
    out += kitchen(900, FLOOR + 60, 0.85, t)
    n_sp = 0
    if t >= c.st(3):
        n_sp = min(3, int(c.u(c.st(3), c.en(3) + 0.3) * 3.2))
    out += table(560, 1460, 0.8, n_sp, 3 if t >= c.st(3) else 0)
    if c.st(1) <= t:
        p = c.u(c.st(1), c.st(1) + 0.4)
        out += toy_block(140, 760, 0.9 * p, "#E24D4D", "A") + spoon(270, 770, 1.3 * p, 20) + napkin(400, 770, 1.2 * p)
        out += tick(270, 610, 1.0 * p) + label(270, 900, "LITTLE HELPERS", 46, "#4E9A47")
    if c.st(2) <= t:
        p = c.u(c.st(2), c.st(2) + 0.4)
        out += label(860, 900, "GROWN-UPS", 46, "#E24D4D") + no_mark(860, 610, 1.0 * p)
    # Mum at the kitchen, stirring gently
    out += mum(c, 880, MOY - 20, 1.0, arms=((-95, 110), (120 + 15 * math.sin(t * 4), -40)) if c.op("MUM") == 0 else "wave", flip=True, look=-10)
    # Mo carries spoons from the drawer (left) to the table, one by one
    carry = t >= c.st(3) and n_sp < 3
    if t >= c.st(3):
        ph = ((t - c.st(3)) / max(0.5, (c.en(3) - c.st(3) + 0.3) / 3)) % 1
        mx = lerp(200, 400, 0.5 - 0.5 * math.cos(ph * 2 * math.pi)) if carry else 400
        flip = math.sin(ph * 2 * math.pi) < 0 and carry
    else:
        mx, flip = 220, False
    extra = spoon(150, -10, 0.8, 30) if carry else ""
    out += monkey(mx, MOY + 20, 0.95, "offer" if carry or t >= c.st(4) else "down", "grin" if t >= c.st(4) else "smile", flip=flip,
                  op=c.op("MO"), look=10, blink=c.blink(), walk=t * 10 if carry else None, extra=extra)
    out += tortoise(130, TY + 20, 0.42, flip=False, look=8, op=c.op("TILLY"), blink=c.blink(0.4), headbob=bob(t, 3, 6))
    if t >= c.st(4): out += sparkles(560, 1380, t, 5, 160, 0.6)
    return out
def s6(c):
    t = c.t
    out = room(t, rain=False)
    out += badge(540, 240, 4, "FINISH IT", c.u(0.1, 0.6))
    BOX = (860, 1530)
    out += toy_box_back(*BOX, 0.8)
    blocks_u = c.u(c.st(1), c.en(1))
    books_u = c.u(c.st(4) + 0.3, c.en(4) + 0.6)
    teddy_u = c.u(c.st(5), c.st(5) + 0.8)
    # blocks fly into the box
    for k, (x, y, col, l) in enumerate(((300, 1530, "#E24D4D", "A"), (390, 1560, "#FFD93B", "B"), (340, 1470, "#86CF6E", "C"))):
        u = clamp(blocks_u * 1.6 - k * 0.3)
        if u < 1:
            px, py = flyto(x, y, BOX[0] - 60 + 50 * k, BOX[1] - 110, u, 260)
            out += toy_block(px, py, 0.8, col, l, 300 * u)
    for k, (x, y, col) in enumerate(((560, 1570, "#E24D8A"), (640, 1530, "#4FA3E0"))):
        u = clamp(books_u * 1.5 - k * 0.4)
        if u < 1:
            px, py = flyto(x, y, BOX[0] - 30 + 60 * k, BOX[1] - 110, u, 240)
            out += toy_book(px, py, 0.9, col, 200 * u)
            if c.st(3) <= t < c.en(3) and u == 0: out += sparkles(600, 1540, t, 4, 100, 0.8)
    # Bongo cuddles the teddy on line 2
    bx, by = 560, BY - 40
    cuddle = c.st(2) <= t < c.st(5)
    if t < c.st(2):
        out += teddy(800, 1530, 0.7, -12)
    elif cuddle:
        out += heart(bx + 40, by - 300 - 20 * ((t * 1.5) % 1), 0.7)
    elif teddy_u < 1:
        tx, ty = flyto(bx + 120, by - 20, BOX[0], BOX[1] - 120, teddy_u, 200)
        out += teddy(tx, ty, 0.6, 0)
    out += elephant(bx, by - (abs(math.sin(t * 7)) * 30 if t >= c.st(5) else 0), 0.72, "grin" if cuddle or t >= c.st(5) else "smile", flip=False,
                    lift=0.8 if cuddle else 0.3 + 0.2 * abs(math.sin(t * 3)), op=c.op("BONGO"), look=8, blink=c.blink(1.1))
    if cuddle:
        out += teddy(bx + 110, by + 10, 0.55, 8 * math.sin(t * 3))
    if t >= c.st(5):
        out += teddy(BOX[0], BOX[1] - 120, 0.5) if teddy_u >= 1 else ""
    out += toy_box_front(*BOX, 0.8)
    neat = t >= c.st(5)
    if neat: out += sparkles(540, 1450, t, 6, 260, 0.6) + word(540, 600, "ALL DONE!", 0.62 * c.u(c.st(5), c.st(5) + 0.4), "#4E9A47")
    point = c.st(3) <= t < c.en(3)
    out += monkey(220, MOY - 40, 1.0, ((-95, 110), (150, 60)) if point else ("up" if neat else "down"), "o" if point and c.op("MO") == 0 else "smile",
                  op=c.op("MO"), look=10, blink=c.blink(), rot=(6 * math.sin(t * 4) if point else 2 * math.sin(t * 2)))
    lunch = t >= c.st(6)
    mumx = lerp(1250, 900, c.u(c.st(6) - 0.5, c.st(6) + 0.6))
    if t >= c.st(6) - 0.5:
        out += mum(c, mumx, MOY - 60, 1.0, arms="offer" if lunch else "hug", flip=True, look=-10, walk=t * 9 if mumx > 905 else None)
    out += tortoise(110, TY + 20, 0.42, flip=False, look=8, op=c.op("TILLY"), blink=c.blink(0.4), headbob=bob(t, 3, 6))
    return out
def s7(c):
    t = c.t
    ans = t >= c.st(2)
    out = room(t, rain=False)
    if not ans:
        out += big_q(540, 560, "?", 1.0 + 0.1 * math.sin(t * 6))
        if c.st(1) <= t:
            out += "".join(f'<circle cx="{420 + 120 * k}" cy="820" r="{14 + 8 * abs(math.sin(t * 4 + k)):.0f}" fill="#fff" stroke="#BFD6E8" stroke-width="4"/>' for k in range(3))
    else:
        pop = c.u(c.st(2), c.st(2) + 0.4)
        out += bubble(540, 560, "HOW CAN I HELP?", 0.6 + 0.35 * pop, "#4E9A47")
        out += confetti(t, 14, 0.3)
    think = c.st(1) <= t < c.st(2)
    out += monkey(540, 1300 - (abs(math.sin(t * 8)) * 30 if ans else 0), 1.2, "up" if ans else ("hug" if think else "wave"), "grin", op=c.op("MO"),
                  look=6 * math.sin(t * 2), rot=8 * math.sin(t * 3) if think else 0, blink=c.blink())
    out += tortoise(150, TY + 40, 0.6, look=8, blink=c.blink(0.4), headbob=bob(t, 3, 6))
    out += elephant(890, BY + 30 - (abs(math.sin(t * 7)) * 30 if ans else 0), 0.8, "grin" if ans else "o", flip=True, lift=0.3 + (0.5 if ans else 0.1), look=-8, blink=c.blink(1))
    return out
def s8(c):
    t = c.t; j = abs(math.sin(t * 4)) * 25
    wave = ((-95, 110), (130 + 30 * math.sin(t * 8), -100))
    return room(t, rain=False) + confetti(t, 16) + \
        tortoise(150, 1660, 0.7, look=6, blink=c.blink(), headbob=bob(t, 4, 6)) + \
        monkey(470, 1250 - j, 1.2, wave, "grin", blink=c.blink(0.7)) + \
        elephant(860, 1420 - j * 0.7, 0.9, "grin", flip=True, lift=0.6 + 0.4 * math.sin(t * 3), blink=c.blink(1.5)) + \
        sparkles(470, 1040 - j, t, 5, 110, 0.7)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8]
