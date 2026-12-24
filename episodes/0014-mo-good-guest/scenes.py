"""Scene animations for episode 14: Mo and the Good Guest. Each function draws one scene at time c.t (seconds)."""
import math
from rig import *

# ---- shared helpers (from earlier episodes) ----
MUMC = "#7A4E26"
FLOOR = 1180
MOY = 1340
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
    w = 74 + 51 * len(txt)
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
def heart(x, y, s=1.0, col="#FF6FA8"):
    return g(x, y, s, f'<path d="M0 30 C-60 -10 -40 -60 0 -30 C40 -60 60 -10 0 30 Z" fill="{col}"/>')
def thought(x, y, s, body, tail=-1):
    b = ('<g fill="#fff" stroke="#BFD6E8" stroke-width="10"><circle cx="-130" cy="0" r="85"/><circle cx="130" cy="0" r="85"/><circle cx="-60" cy="-80" r="95"/><circle cx="65" cy="-80" r="95"/><circle cx="-55" cy="70" r="95"/><circle cx="60" cy="70" r="95"/>'
         f'<circle cx="{120 * tail}" cy="205" r="28"/><circle cx="{165 * tail}" cy="265" r="16"/></g><ellipse rx="185" ry="135" fill="#fff"/>')
    return g(x, y, s, b + body)
def tilly(c, x, y, s=0.5, flip=False, **k):
    return tortoise(x, y, s, flip=flip, look=k.pop("look", 7), op=c.op("TILLY"), blink=c.blink(0.4), headbob=bob(c.t, k.pop("f", 3), 6), **k)
def pillow(x, y, s=1.0, col="#FFD93B", rot=0):
    return g(x, y, s, f'<path d="M-90 -50 Q0 -70 90 -50 Q110 0 90 50 Q0 70 -90 50 Q-110 0 -90 -50 Z" fill="{col}" stroke="#3A2414" stroke-opacity="0.25" stroke-width="6"/>'
                      '<circle r="8" fill="#fff" opacity="0.6"/>', rot=rot)
def mo(c, x, y, s=1.0, arms="down", face="smile", **k):
    return monkey(x, y, s, arms, face, op=c.op("MO"), look=k.pop("look", 8), blink=c.blink(), **k)
def bongo(c, x, y, s=0.75, face="smile", flip=False, **k):
    return elephant(x, y, s, face, flip, op=c.op("BONGO"), blink=c.blink(1.1), **k)

# ---- new props for this episode ----
def yard(t, scroll=0.0):
    """The path to Tilly's house; scroll slides the trees past as the friends walk."""
    out = background("day", t)
    for k in range(3):
        x = (150 + 560 * k - scroll) % 1680 - 300
        out += tree(x, 1240, 0.75, k != 1, 2 * math.sin(t * 1.5 + k))
    out += f'<path d="M0 1440 Q540 1390 1080 1440 V1640 Q540 1600 0 1640 Z" fill="#EBCB94"/>'
    for k in range(9):
        x = (140 * k - scroll * 1.6) % 1260 - 90
        out += f'<ellipse cx="{x:.0f}" cy="{1500 + 60 * (k % 2)}" rx="26" ry="9" fill="#D4AF72"/>'
    return out
def house(x, y, s=1.0, o=0.0):
    """Tilly's house, shaped like a tortoise shell. (x, y) is the middle of the doorstep; o opens the door."""
    b = ('<path d="M-340 0 Q-330 -450 0 -460 Q330 -450 340 0 Z" fill="#4E9A47" stroke="#3C7D37" stroke-width="10"/>'
         '<path d="M-90 -400 L90 -400 L150 -310 M-90 -400 L-150 -310 M-150 -310 L-306 -240 M150 -310 L306 -240 M-90 -400 L-110 -440 M90 -400 L110 -440 M-150 -310 L-125 -240 M150 -310 L125 -240" stroke="#3C7D37" stroke-width="9" fill="none" stroke-linecap="round"/>'
         '<rect x="150" y="-540" width="56" height="130" fill="#C96B4A" stroke="#9C4A2E" stroke-width="6"/><rect x="140" y="-556" width="76" height="26" rx="8" fill="#9C4A2E"/>')
    for sx in (-222, 222):
        b += f'<circle cx="{sx}" cy="-140" r="54" fill="#FFF1B8" stroke="#9C6B3C" stroke-width="12"/><path d="M{sx} -192 V-88 M{sx - 52} -140 H{sx + 52}" stroke="#9C6B3C" stroke-width="8"/>'
    b += '<path d="M-112 0 V-200 Q-112 -310 0 -310 Q112 -310 112 -200 V0 Z" fill="#FFE9B0" stroke="#9C6B3C" stroke-width="14"/>'
    w = 210 * (1 - 0.86 * o)
    b += (f'<path d="M-105 0 V-200 Q-105 -{300 - 40 * o:.0f} {-105 + w / 2:.0f} -300 Q{-105 + w:.0f} -300 {-105 + w:.0f} -200 V0 Z" fill="#E07B39" stroke="#A8552A" stroke-width="7"/>'
          f'<circle cx="{-105 + w * 0.82:.0f}" cy="-135" r="{11 - 5 * o:.0f}" fill="#FFD93B"/>')
    b += '<rect x="-150" y="-8" width="300" height="26" rx="10" fill="#C9B79A" stroke="#A8946F" stroke-width="5"/>'
    return g(x, y, s, b)
def doormat(x, y, s=1.0):
    return g(x, y, s, '<path d="M-190 -32 H190 L225 42 H-225 Z" fill="#C9784A" stroke="#8F4E2B" stroke-width="7" stroke-linejoin="round"/><path d="M-168 -18 H168 L190 28 H-190 Z" fill="none" stroke="#FFE066" stroke-width="6"/>')
def dust(x, y, t, on=1.0):
    return "".join(f'<circle cx="{x + (-1) ** k * (50 + 130 * p):.0f}" cy="{y - 55 * math.sin(math.pi * p):.0f}" r="{10 + 14 * p:.0f}" fill="#B08355" opacity="{0.75 * (1 - p) * on:.2f}"/>'
                   for k in range(6) for p in [(t * 1.6 + k / 6) % 1])
def cake(x, y, s=1.0):
    return g(x, y, s, '<ellipse cy="72" rx="120" ry="18" fill="#BFD6E8"/><rect x="-90" y="-10" width="180" height="80" rx="14" fill="#F2CFA5" stroke="#B5813F" stroke-width="5"/><path d="M-92 10 V-10 Q-92 -34 -66 -34 H66 Q92 -34 92 -10 V10 Q76 38 60 10 Q44 34 28 10 Q12 40 -6 10 Q-24 34 -40 10 Q-60 38 -92 10 Z" fill="#FF9CC2" stroke="#E24D8A" stroke-width="5"/>'
                      '<circle cy="-54" r="20" fill="#E24D4D"/><path d="M0 -72 Q4 -92 20 -96" stroke="#3E9E4A" stroke-width="6" fill="none"/>')
def tilly_room(t, window=True):
    """Tilly's cosy sitting room."""
    out = f'<rect width="{W}" height="{FLOOR}" fill="#DDF0D2"/>'
    out += "".join(f'<path d="M{70 + 135 * k - 24} {110 + 235 * j + (110 if k % 2 else 0)} q24 -44 48 0 Z" fill="#C5E3B5"/>' for k in range(8) for j in range(5))
    out += f'<rect y="{FLOOR}" width="{W}" height="{H - FLOOR}" fill="#D3A574"/>' + "".join(f'<path d="M0 {y} H1080" stroke="#BE8E5E" stroke-width="5"/>' for y in range(FLOOR + 90, 1920, 110))
    out += f'<rect y="{FLOOR - 30}" width="{W}" height="34" fill="#9C6B3C"/>'
    out += '<ellipse cx="540" cy="1530" rx="500" ry="110" fill="#8FC7E8"/><ellipse cx="540" cy="1530" rx="430" ry="88" fill="none" stroke="#fff" stroke-width="10" opacity="0.7"/>'
    if not window: return out
    cx = 780 + 14 * math.sin(t * 0.5)
    return out + ('<circle cx="800" cy="560" r="150" fill="#9FDCFF" stroke="#9C6B3C" stroke-width="20"/>'
                  f'<g fill="#fff"><ellipse cx="{cx:.0f}" cy="530" rx="58" ry="20"/><ellipse cx="{cx + 24:.0f}" cy="516" rx="34" ry="22"/></g>'
                  '<path d="M664 610 Q800 570 936 610 Q900 700 800 702 Q700 700 664 610 Z" fill="#86CF6E"/><path d="M800 412 V708 M652 560 H948" stroke="#9C6B3C" stroke-width="12"/>')
def snow_globe(x, y, s=1.0, t=0.0, swirl=0.0, rot=0):
    """A snow globe; (x, y) is the middle of its base's bottom edge. swirl 0..1 lifts the snow."""
    b = '<circle cy="-120" r="92" fill="#CDEBFB" stroke="#8FC1DE" stroke-width="7"/><path d="M-84 -86 Q0 -120 84 -86 Q60 -30 0 -28 Q-60 -30 -84 -86 Z" fill="#fff"/>'
    b += '<path d="M-10 -84 L30 -174 L70 -84 Z" fill="#3E9E4A"/><circle cx="-34" cy="-84" r="25" fill="#fff" stroke="#BFD6E8" stroke-width="4"/><circle cx="-34" cy="-122" r="18" fill="#fff" stroke="#BFD6E8" stroke-width="4"/><circle cx="-40" cy="-125" r="3" fill="#3A2414"/><circle cx="-29" cy="-125" r="3" fill="#3A2414"/><path d="M-35 -118 l14 4 l-14 3 Z" fill="#F2A93B"/>'
    for k in range(16):
        a = k * 2.4 + t * 2.6
        r = 18 + 60 * ((k * 0.37) % 1)
        fx, fy = lerp(-66 + 9 * k, r * math.cos(a), swirl), lerp(-72 + 5 * (k % 3), -122 + r * math.sin(a), swirl)
        b += f'<circle cx="{fx:.0f}" cy="{fy:.0f}" r="{5 + k % 3}" fill="#fff" stroke="#BFD6E8" stroke-width="2"/>'
    b += '<path d="M-52 -168 Q-40 -192 -12 -198" stroke="#fff" stroke-width="10" fill="none" stroke-linecap="round"/><path d="M-74 -34 H74 L88 0 H-88 Z" fill="#E24D8A" stroke="#B03068" stroke-width="6" stroke-linejoin="round"/>'
    return g(x, y, s, b, rot=rot)
def side_table(x, y, s=1.0):
    return g(x, y, s, '<path d="M-90 10 L-104 230 M90 10 L104 230" stroke="#7A5230" stroke-width="22" stroke-linecap="round"/><rect x="-130" y="0" width="260" height="34" rx="14" fill="#B5813F" stroke="#7A5230" stroke-width="6"/>')
def fridge(x, y, s=1.0, wig=0.0):
    return g(x, y, s, '<rect x="-140" y="-560" width="280" height="560" rx="36" fill="#F4F8FB" stroke="#8FB4CC" stroke-width="10"/><path d="M-140 -370 H140" stroke="#8FB4CC" stroke-width="9"/>'
                      '<path d="M-104 -500 V-420 M-104 -320 V-190" stroke="#8C97A5" stroke-width="18" stroke-linecap="round"/><rect x="-110" y="0" width="40" height="20" fill="#5E6B78"/><rect x="70" y="0" width="40" height="20" fill="#5E6B78"/>'
                      + star(60, -460, 0.7) + heart(30, -240, 0.8), rot=wig)
def snack(x, y, s=1.0):
    """A plate of apple slices and berries."""
    b = '<ellipse rx="130" ry="34" fill="#fff" stroke="#BFD6E8" stroke-width="7"/>'
    for k in range(4):
        b += f'<g transform="translate({-72 + 46 * k},-18) rotate({-12 + 8 * k})"><path d="M-30 0 Q0 -58 30 0 Z" fill="#FFF8DC" stroke="#E24D4D" stroke-width="7" stroke-linejoin="round"/></g>'
    return g(x, y, s, b + "".join(f'<circle cx="{-50 + 36 * k}" cy="8" r="12" fill="#5B6FD0"/>' for k in range(4)))
BLOCKS = [("#E24D4D", "A"), ("#4FA3E0", "B"), ("#F2A93B", "C"), ("#4E9A47", "D"), ("#E24D8A", "E")]
def block(x, y, k, s=1.0, rot=0):
    col, ch = BLOCKS[k % 5]
    return g(x, y, s, f'<rect x="-50" y="-50" width="100" height="100" rx="14" fill="{col}" stroke="#3A2414" stroke-opacity="0.3" stroke-width="6"/><rect x="-32" y="-32" width="64" height="64" rx="8" fill="#fff" opacity="0.9"/><text y="20" font-family="sans-serif" font-weight="bold" font-size="56" fill="{col}" text-anchor="middle">{ch}</text>', rot=rot)
def toy_box_back(x, y, s=1.0):
    return g(x, y, s, '<path d="M-130 -110 H130 L116 -60 H-116 Z" fill="#7A5230" stroke="#5A3A1E" stroke-width="6"/>')
def toy_box_front(x, y, s=1.0):
    return g(x, y, s, '<rect x="-130" y="-84" width="260" height="164" rx="16" fill="#6C7FD0" stroke="#4B5CA0" stroke-width="8"/>' + label(0, 18, "TOYS", 58, "#4B5CA0"))
def sofa(x, y, s=1.0):
    return g(x, y, s, '<rect x="-250" y="-230" width="500" height="250" rx="60" fill="#F2A93B" stroke="#C07F1E" stroke-width="8"/><rect x="-250" y="-40" width="500" height="120" rx="30" fill="#F7BC5C" stroke="#C07F1E" stroke-width="8"/>'
                      '<rect x="-300" y="-110" width="80" height="200" rx="38" fill="#F2A93B" stroke="#C07F1E" stroke-width="8"/><rect x="220" y="-110" width="80" height="200" rx="38" fill="#F2A93B" stroke="#C07F1E" stroke-width="8"/>')
def panel(x, y, w, h, o=1.0):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="44" fill="#fff" opacity="{0.94 * o:.2f}" stroke="#BFD6E8" stroke-width="6"/>'
def tilly_home(c, o=1.0, **k):
    """Tilly's house up close, with Tilly in the open doorway."""
    out = yard(c.t) + house(560, 1330, 1.3, o)
    return out + (tilly(c, 548, 1262, 0.62, **k) if o > 0.5 else "")

# ---- scenes ----
def s0(c):
    t = c.t
    j = abs(math.sin(t * 3)) * 18
    out = yard(t) + house(540, 1300, 1.15, 1.0) + tilly(c, 530, 1240, 0.55)
    out += mo(c, 210, MOY + 30 - j, 1.1, ((-95, 110), (130 + 25 * math.sin(t * 8), -100)), "grin")
    return out + bongo(c, 860, 1400 - j * 0.6, 0.82, "grin", True, lift=0.6 + 0.4 * math.sin(t * 3), look=-6)
def s1(c):
    t = c.t
    walking = t < c.st(2)
    d = min(t, c.st(2))
    out = yard(t, 130 * d)
    w = t * 9 if walking else None
    hop = abs(math.sin(t * 9)) * 10 if walking else 0
    guess = t >= c.st(3)
    bg = t >= c.st(4)
    out += mum(c, 880, 1330 - hop, 1.05, flip=True, walk=w)
    out += mo(c, 560, MOY + 20 - hop - (abs(math.sin(t * 7)) * 22 if c.st(2) <= t < c.st(3) else 0), 1.0, "wide" if c.st(2) <= t < c.st(3) else ("hug" if guess and not bg else "down"), "grin", walk=w)
    out += bongo(c, 220, 1410 - hop - (abs(math.sin(t * 7)) * 22 if bg else 0), 0.75, "grin", walk=w, lift=0.9 if bg else 0.35 + 0.15 * math.sin(t * 3), look=6)
    if t < c.st(1): out += word(540, 800, "OFF WE GO!", 0.8 * c.u(0.6, 1.0), "#4E9A47", 3 * math.sin(t * 4))
    if c.st(1) <= t < c.st(2): out += word(760, 960, "GOOD GUEST", 0.72 * c.u(c.st(1) + 1.2, c.st(1) + 1.6), "#E24D8A", -3)
    if c.st(2) <= t < c.st(3): out += word(540, 900, "GUESSER?", 0.9 * c.u(c.st(2) + 0.2, c.st(2) + 0.5), "#F2A93B", 5 * math.sin(t * 5)) + "".join(big_q(250 + 290 * k, 660 + 20 * math.sin(t * 4 + k), "?", 0.5 * c.u(c.st(2) + 0.6 + 0.2 * k, c.st(2) + 0.9 + 0.2 * k)) for k in range(3))
    if guess and not bg: out += thought(720, 790, 1.15 * c.u(c.st(3), c.st(3) + 0.4), cake(0, 10, 1.0 + 0.05 * math.sin(t * 6)), tail=-1)
    if bg: out += thought(370, 800, 1.25 * c.u(c.st(4), c.st(4) + 0.4), cake(-82, 0, 0.66) + cake(82, 20 + 8 * math.sin(t * 7), 0.66), tail=-1)
    return out
def s2(c):
    t = c.t
    out = yard(t, 400)
    out += mum(c, 820, 1330, 1.1, "offer" if c.op("MUM") else "down", flip=True)
    ask = c.st(2) <= t < c.st(3)
    out += mo(c, 500, MOY + 20 - (abs(math.sin(t * 7)) * 20 if t >= c.st(3) else 0), 1.0, "wide" if ask else ("up" if t >= c.st(3) else "hug"), "grin" if t >= c.st(3) else "smile", rot=4 * math.sin(t * 3) if ask else 0)
    out += bongo(c, 190, 1410, 0.72, "smile", lift=0.35 + 0.15 * math.sin(t * 3), look=6)
    if t < c.st(1):
        x = c.u(0.9, 1.2)
        out += word(540, 620, "GUESSER", 0.9, "#8C97A5") + f'<path d="M{540 - 190 * x:.0f} 620 L{540 + 190 * x:.0f} 620" stroke="#E24D4D" stroke-width="{16 * min(1, x * 4):.0f}" stroke-linecap="round"/>'
        out += word(540, 840, "GUEST!", 1.15 * c.u(1.7, 2.0), "#E24D8A", 3 * math.sin(t * 5))
    elif t < c.st(3):
        p = c.u(c.st(1), c.st(1) + 0.4)
        go = c.u(c.st(1) + 0.5, c.en(1))
        out += g(540, 660, p, panel(-420, -300, 840, 600) + house(160, 150, 0.64, go) + monkey(lerp(-310, -115, go), 78, 0.46, "wave", "grin", walk=t * 10 if go < 1 else None) + tortoise(152, 116, 0.3, headbob=5 * math.sin(t * 4)) * (go > 0.6) + label(0, 250, "GUEST = VISITOR", 66, "#E24D8A"))
        if ask: out += big_q(190, 1080, "?", 0.6 * c.u(c.st(2), c.st(2) + 0.3))
    else:
        for k in range(4):
            q = c.u(c.st(3) + 0.2 + 0.3 * k, c.st(3) + 0.5 + 0.3 * k)
            out += big_q(180 + 240 * k, 800 + 16 * math.sin(t * 4 + k), str(k + 1), 0.8 * q, ["#4FA3E0", "#4E9A47", "#F2A93B", "#E24D8A"][k])
    return out
def s3(c):
    t = c.t
    o = c.u(c.st(1) - 0.4, c.st(1) + 0.2)
    out = tilly_home(c, o) + badge(540, 240, 1, "HELLO + FEET", c.u(0.1, 0.6)) + doormat(410, 1575, 0.88)
    sw = c.u(c.st(3) - 0.7, c.st(3))
    out += mum(c, 930, 1320, 0.95, flip=True, arms="offer" if c.op("MUM") else "down")
    wipe = 1.2 < t < c.st(1) - 0.2
    b = bongo(c, lerp(150, 425, sw), 1420, 0.7, "grin", walk=t * 14 if c.st(3) - 0.7 < t < c.en(3) else None, lift=0.9 if t >= c.st(4) else 0.35 + 0.1 * math.sin(t * 3), look=6)
    m = mo(c, lerp(410, 140, sw), 1375 - 60 * math.sin(math.pi * sw), 0.98, ((-95, 110), (125 + 25 * math.sin(t * 9), -100)) if c.st(1) <= t < c.st(3) - 0.7 else "down", "grin", walk=t * 16 if wipe or 0 < sw < 1 else None)
    out += m + b
    if wipe: out += dust(410, 1570, t)
    if t >= c.st(3):
        d = c.en(3) - c.st(3)
        if t < c.en(3): out += dust(405, 1575, t)
        for k in range(4):
            a = c.st(3) + d * (0.12 + 0.24 * k)
            out += big_q(255 + 190 * k, 560, str(k + 1), 0.72 * c.u(a, a + 0.25), ["#4FA3E0", "#4E9A47", "#F2A93B", "#E24D8A"][k])
        if t >= c.st(4): out += sparkles(425, 1430, t, 8, 200)
    elif t >= c.st(1): out += word(540, 560, "HELLO!", 0.9 * c.u(c.st(1), c.st(1) + 0.3), "#4E9A47", 4 * math.sin(t * 6))
    return out
def s4(c):
    t = c.t
    out = tilly_room(t)
    if t < c.st(5) - 0.1:
        reach = c.u(c.st(1) + 1.6, c.en(1)) * (1 - c.u(c.st(2), c.st(2) + 0.3))
        hold = c.u(c.st(3) + 1.0, c.st(3) + 1.8)
        sw = c.u(c.st(4), c.st(4) + 0.5)
        out += side_table(890, 1300, 1.0)
        near = c.u(c.st(1), c.st(1) + 1.2)
        out += mum(c, 150, 1320, 0.95, "offer" if c.op("MUM") else "down")
        x = lerp(430, 600, near)
        if hold > 0: arms = pose("down", ((-66, 130), (66, 130)), hold)
        else: arms = pose("hug" if c.st(2) <= t < c.st(3) else "down", ((-95, 110), (195, -20)), reach)
        out += mo(c, x, MOY, 1.05, arms, "o" if reach > 0.6 else "grin", walk=t * 10 if 0 < near < 1 else None, look=8 if hold < 1 else 0)
        if t < c.st(2): out += sparkles(890, 1200, t, 7, 125, 0.9 * near)
        out += snow_globe(lerp(890, x, hold), lerp(1302, 1492, hold) - 60 * math.sin(math.pi * hold), lerp(0.85, 0.7, hold), t, sw, 9 * math.sin(t * 5) * sw)
        if hold > 0.95: out += limb(x - 72, 1474, x - 69, 1476, BROWN, 22, LIGHT) + limb(x + 72, 1474, x + 69, 1476, BROWN, 22, LIGHT)
        out += tilly(c, 850, 1545, 0.6, flip=True)
        if c.st(0) <= t < c.st(1): out += word(470, 860, "ASK FIRST", 0.85 * c.u(1.2, 1.6), "#F2A93B", 3 * math.sin(t * 4))
        if c.st(2) + 0.8 <= t < c.st(3): out += word(420, 940, "MAY I?", 1.0 * c.u(c.st(2) + 0.8, c.st(2) + 1.1), "#4FA3E0", -4)
        if c.st(3) <= t < c.st(4): out += word(520, 940, "YES!", 1.0 * c.u(c.st(3), c.st(3) + 0.3), "#4E9A47", 4)
        if t >= c.st(4): out += word(330, 940, "SWIRL!", 0.9 * c.u(c.st(4), c.st(4) + 0.3), "#7CC8F2", 5 * math.sin(t * 6))
    else:
        out += fridge(830, 1400, 1.0)
        ask = t < c.st(6)
        out += bongo(c, 400, 1370 - (0 if ask else abs(math.sin(t * 6)) * 20), 0.95, "smile" if ask else "grin", lift=0.55 + 0.2 * math.sin(t * 4) if ask else 0.8, look=8)
        u = c.u(c.st(6) - 0.2, c.st(6) + 1.0)
        out += tilly(c, lerp(1420, 830, u), 1530, 0.75, flip=True, walk=t * 9 if u < 1 else None)
        out += snack(lerp(1440, 850, u), 1452 + 4 * math.sin(t * 5), 0.85)
        if ask: out += word(360, 920, "MAY I?", 0.9 * c.u(c.st(5) + 0.4, c.st(5) + 0.7), "#4FA3E0", -4)
        else: out += word(380, 920, "YUM!", 1.0 * c.u(c.st(6) + 1.0, c.st(6) + 1.3), "#E24D4D", 4 * math.sin(t * 6)) + "".join(heart(180 + 200 * k, 780 - 60 * ((t * 0.5 + k / 3) % 1), 0.7 * c.u(c.st(6) + 1.0, c.st(6) + 1.3)) for k in range(3))
    return out + badge(540, 240, 2, "ASK FIRST", c.u(0.1, 0.6))
def s5(c):
    t = c.t
    out = tilly_room(t)
    if t < c.st(2) - 0.1:
        wob = 5 * math.sin(t * 3.2)
        me = c.u(c.st(1) - 0.3, c.st(1) + 0.7)
        if me > 0: out += mum(c, lerp(-200, 120, me), 1310, 0.95, "offer" if c.op("MUM") else "down", walk=t * 10 if me < 1 else None)
        for k in range(5):
            p = c.u(0.2 + 0.3 * k, 0.55 + 0.3 * k)
            out += block(570 + wob * k * k * 0.6, lerp(700, 1510 - 98 * k, p), k, 0.98 * min(1, p * 5), wob * k * 0.35) if p > 0 else ""
        out += mo(c, 370, MOY + 30, 0.95, pose("wide", "up", 0.5 + 0.5 * math.sin(t * 6)) if t < c.st(1) else "down", "o" if c.en(0) - 0.8 < t < c.st(1) else "grin", rot=-wob * 0.5)
        out += bongo(c, 850, 1390, 0.8, "o" if c.en(0) - 0.8 < t < c.st(1) else "grin", True, lift=0.5 + 0.3 * math.sin(t * 3), look=-6)
        out += tilly(c, 800, 1560, 0.45, flip=True)
        if t < c.st(1): out += word(540, 860, "WOBBLE!", 0.85 * c.u(1.7, 2.0), "#F2A93B", 6 * math.sin(t * 8))
        return out + badge(540, 240, 3, "TIDY UP", c.u(c.st(1), c.st(1) + 0.5))
    # tidying: blocks hop into the box, cushions hop onto the sofa
    out += sofa(770, 1190, 0.9)
    d = c.en(2) - c.st(2)
    mid = c.st(2) + d * 0.52
    out += toy_box_back(400, 1500, 1.0)
    for k in range(4):
        u = clamp((t - c.st(2) - 0.15 - 0.4 * k) / 0.6)
        if u < 1: out += block(lerp([70, 250, 560, 160][k], 400, u), lerp([1560, 1585, 1570, 1470][k], 1450, u) - 260 * math.sin(math.pi * u), k, 0.8, 200 * u)
    out += block(350, 1410, 3, 0.7, -14) * (t > c.st(2) + 1.9) + block(445, 1412, 0, 0.7, 12) * (t > c.st(2) + 0.75)
    out += mo(c, 170, MOY, 1.0, pose("down", ((-95, 110), (150, -40)), abs(math.sin(t * 5)) if t < c.st(3) else 0) if t < c.st(3) else ("up" if t < c.st(5) else "hug"), "grin" if t < c.st(3) else "o" if t < c.st(5) else "grin")
    out += toy_box_front(400, 1500, 1.0)
    cu = [("#9FDCFF", 700), ("#FF9CC2", 830)]
    for k, (col, x) in enumerate(cu):
        u = clamp((t - mid - 0.55 * k) / 0.6)
        if u >= 1: out += pillow(x, 1095, 0.75, col, -8 + 16 * k)
    up = c.u(c.st(3) + 0.8, c.en(3)) * (1 - c.u(c.st(5) + 0.5, c.st(5) + 1.5))
    busy = mid <= t < c.st(3)
    out += bongo(c, 840, 1370, 0.85, "o" if c.st(5) <= t < c.st(5) + 0.5 else "grin", True, lift=max(up, 0.5 + 0.4 * math.sin(t * 6) if busy else 0.2), look=-6)
    for k, (col, x) in enumerate(cu):
        u = clamp((t - mid - 0.55 * k) / 0.6)
        if u < 1: out += pillow(lerp([640, 1000][k], x, u), lerp(1575, 1095, u) - 200 * math.sin(math.pi * u), 0.75, col, 180 * u)
    if t >= c.st(3) - 0.8:
        walk = c.u(c.st(3) - 0.8, c.st(3) + 0.3)
        sway = 7 * math.sin(t * 5) * up
        out += tilly(c, lerp(lerp(1320, 675, walk), 690, up) + sway, lerp(1560, 1185, up), 0.55, flip=True, face="o" if up > 0.3 and t < c.st(5) else "smile", walk=t * 9 if walk < 1 or up > 0.3 else None)
    if c.st(3) + 1.0 <= t < c.st(4): out += word(500, 900, "UP WE GO!", 0.85 * c.u(c.st(3) + 1.0, c.st(3) + 1.3), "#E24D8A", -5)
    if t >= c.st(5) + 1.5: out += "".join(heart(560 + 90 * k, 1330 - 90 * ((t * 0.6 + k / 3) % 1), 0.6) for k in range(3))
    return out + badge(540, 240, 3, "TIDY UP")
def s6(c):
    t = c.t
    out = tilly_home(c, 1.0) + badge(540, 240, 4, "THANK YOU", c.u(0.1, 0.6))
    end = t >= c.st(5)
    j = abs(math.sin(t * 7)) * 20
    wave = ((-95, 110), (125 + 25 * math.sin(t * 9), -100))
    out += mum(c, 920, 1330, 1.0, arms="wave" if end else ("offer" if c.op("MUM") else "down"), flip=True)
    out += mo(c, 180, MOY + 20 - (j if end or c.st(4) <= t else 0), 1.0, wave if c.st(1) <= t < c.st(2) or end else ("wide" if t >= c.st(4) else "down"), "grin")
    out += bongo(c, 560, 1435 - (j * 0.7 if end else 0), 0.68, "grin", lift=0.9 if c.st(2) <= t < c.st(3) or end else 0.35 + 0.15 * math.sin(t * 3), look=6 if t < c.st(4) else -6)
    if c.st(1) <= t < c.st(3): out += word(540, 560, "THANK YOU!", 0.9 * c.u(c.st(1), c.st(1) + 0.3), "#E24D8A", 3 * math.sin(t * 5))
    if c.st(3) <= t < c.st(4): out += "".join(heart(400 + 140 * k, 640 - 120 * ((t * 0.5 + k / 3) % 1), 1.0) for k in range(3))
    if c.st(4) <= t < c.st(5):
        out += word(400, 640, "TOMORROW?", 0.85 * c.u(c.st(4) + 0.5, c.st(4) + 0.8), "#F2A93B", 4 * math.sin(t * 6))
    if end: out += word(540, 560, "HA HA HA!", 0.9 * c.u(c.st(5), c.st(5) + 0.3), "#4E9A47", 5 * math.sin(t * 7)) + confetti(t)
    return out
def s7(c):
    t = c.t
    ans = t >= c.st(2)
    think = c.st(1) <= t < c.st(2)
    out = tilly_room(t, False)
    out += panel(230, 400, 620, 560)
    if not ans:
        out += snow_globe(540, 860, 1.5, t, 0.5 + 0.5 * math.sin(t * 2), 3 * math.sin(t * 3)) + sparkles(540, 690, t, 7, 210)
        out += big_q(800, 440, "?", 0.95 * c.u(0.8, 1.2) + 0.05 * math.sin(t * 6))
        if think: out += "".join(f'<circle cx="{420 + 120 * k}" cy="920" r="{12 + 7 * abs(math.sin(t * 4 + k)):.0f}" fill="#4FA3E0"/>' for k in range(3))
    else:
        out += word(540, 510, "MAY I?", 1.0 * c.u(c.st(2), c.st(2) + 0.3), "#4FA3E0", 3 * math.sin(t * 5)) + g(540, 870, c.u(c.st(2) + 0.3, c.st(2) + 0.7), snow_globe(0, 0, 1.2, t, 1.0, 5 * math.sin(t * 5)))
    j = abs(math.sin(t * 7)) * 22 if ans else 0
    out += bongo(c, 850, 1400 - j, 0.8, "grin", True, lift=0.8 if ans else 0.35 + 0.15 * math.sin(t * 3), look=-6)
    out += mo(c, 330, MOY - j, 1.1, "up" if ans else ("hug" if think else "wide"), "grin", rot=5 * math.sin(t * 3) if think else 0)
    return out + tilly(c, 590, 1550, 0.45)
def s8(c):
    t = c.t
    j = abs(math.sin(t * 3)) * 18
    out = yard(t) + house(540, 1330, 1.05, 1.0) + tilly(c, 530, 1275, 0.5)
    out += mo(c, 200, MOY - j, 1.05, ((-95, 110), (130 + 30 * math.sin(t * 8), -100)), "grin")
    return out + bongo(c, 870, 1400 - j * 0.7, 0.8, "grin", True, lift=0.6 + 0.4 * math.sin(t * 3), look=-6) + "".join(star(120 + 210 * k, 800 + 40 * math.sin(t * 2 + k), 0.6 + 0.15 * math.sin(t * 4 + k)) for k in (0, 4))
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8]
