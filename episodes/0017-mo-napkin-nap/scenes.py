"""Scene animations for episode 17: Mo and the Napkin Nap. Each function draws one scene at time c.t (seconds)."""
import math
from rig import *

# ---- shared helpers (from earlier episodes) ----
MUMC = "#7A4E26"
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
def thought(x, y, s, body, tail=-1):
    b = ('<g fill="#fff" stroke="#BFD6E8" stroke-width="10"><circle cx="-130" cy="0" r="85"/><circle cx="130" cy="0" r="85"/><circle cx="-60" cy="-80" r="95"/><circle cx="65" cy="-80" r="95"/><circle cx="-55" cy="70" r="95"/><circle cx="60" cy="70" r="95"/>'
         f'<circle cx="{120 * tail}" cy="205" r="28"/><circle cx="{165 * tail}" cy="265" r="16"/></g><ellipse rx="185" ry="135" fill="#fff"/>')
    return g(x, y, s, b + body)
def tilly(c, x, y, s=0.5, flip=False, **k):
    return tortoise(x, y, s, flip=flip, look=k.pop("look", 7), op=c.op("TILLY"), blink=c.blink(0.4), headbob=bob(c.t, k.pop("f", 3), 6), **k)
def mo(c, x, y, s=1.0, arms="down", face="smile", **k):
    return monkey(x, y, s, arms, face, op=c.op("MO"), look=k.pop("look", 8), blink=c.blink(), **k)
def bongo(c, x, y, s=0.75, face="smile", flip=False, **k):
    return elephant(x, y, s, face, flip, op=c.op("BONGO"), blink=c.blink(1.1), **k)

# ---- new props for this episode ----
FLOOR, TOP = 1500, 1400
PINK, CREAM = "#FF9CC2", "#FFE9A8"
def dining(t, plain=False):
    """The dining room at Mo's house; plain leaves the wall clear for big text."""
    out = '<rect width="1080" height="1920" fill="#FFE7C2"/>'
    out += "".join(f'<path d="M{60 + 160 * k} 0 V{FLOOR}" stroke="#FBD8A2" stroke-width="44"/>' for k in range(7))
    floor = f'<rect y="{FLOOR}" width="1080" height="{H - FLOOR}" fill="#D3A574"/><rect y="{FLOOR - 26}" width="1080" height="28" fill="#9C6B3C"/>' + "".join(f'<path d="M0 {y} H1080" stroke="#BE8E5E" stroke-width="5"/>' for y in range(FLOOR + 90, 1920, 110))
    if plain: return out + floor
    cx = 200 + 14 * math.sin(t * 0.5)
    out += ('<rect x="70" y="400" width="300" height="300" rx="24" fill="#9FDCFF" stroke="#9C6B3C" stroke-width="18"/>'
            f'<g fill="#fff"><ellipse cx="{cx:.0f}" cy="490" rx="58" ry="20"/><ellipse cx="{cx + 24:.0f}" cy="476" rx="34" ry="22"/></g>'
            '<path d="M79 640 Q220 580 361 640 V691 H79 Z" fill="#86CF6E"/><path d="M220 400 V700 M70 550 H370" stroke="#9C6B3C" stroke-width="11"/>')
    sw = 4 * math.sin(t * 1.3)
    out += f'<g transform="rotate({sw:.1f} 800 0)"><path d="M800 0 V430" stroke="#7A5230" stroke-width="10"/><path d="M690 520 Q700 420 800 420 Q900 420 910 520 Z" fill="#E24D8A" stroke="#B03068" stroke-width="7"/><circle cx="800" cy="526" r="26" fill="#FFF4C2"/></g>'
    return out + floor
def table(x0=30, x1=1050):
    """The dinner table; its cloth covers whatever sits behind it."""
    out = "".join(f'<rect x="{x}" y="1500" width="36" height="200" fill="#8A5C33"/>' for x in (x0 + 50, x1 - 86))
    out += f'<path d="M{x0 + 30} {TOP - 40} H{x1 - 30} L{x1} {TOP + 30} V{TOP + 150} H{x0} V{TOP + 30} Z" fill="#5FB7C9"/><path d="M{x0 + 30} {TOP - 40} H{x1 - 30} L{x1} {TOP + 30} H{x0} Z" fill="#8AD3E0"/>'
    n = round((x1 - x0) / 85)
    w = (x1 - x0) / n
    return out + "".join(f'<path d="M{x0 + w * k:.0f} {TOP + 148} a{w / 2:.1f} 34 0 0 0 {w:.1f} 0 Z" fill="{"#5FB7C9" if k % 2 else "#fff"}"/>' for k in range(n))
def noodles(x, y, s=1.0, full=1.0, col="#F2A93B"):
    """A bowl of noodles, about 170 wide; (x, y) is the rim's middle."""
    b = f'<ellipse rx="86" ry="22" fill="#fff" stroke="{col}" stroke-width="6"/>'
    if full > 0:
        b += f'<g transform="scale({0.6 + 0.4 * full:.2f},{full:.2f})"><path d="M-72 0 Q-64 -50 -20 -44 Q10 -66 36 -42 Q70 -44 72 0 Q0 26 -72 0 Z" fill="#FFE08A" stroke="#D9A93A" stroke-width="5"/><path d="M-56 -8 Q-34 -40 -12 -10 M-24 -26 Q4 -46 20 -10 M12 -30 Q40 -40 54 -8" stroke="#D9A93A" stroke-width="5" fill="none" stroke-linecap="round"/><circle cx="-34" cy="-22" r="9" fill="#4E9A47"/><circle cx="26" cy="-24" r="9" fill="#E8743B"/><circle cx="2" cy="-6" r="8" fill="#4E9A47"/></g>'
    return g(x, y, s, b + f'<path d="M-86 4 Q-74 78 -34 80 H34 Q74 78 86 4 Q0 46 -86 4 Z" fill="{col}" stroke="#fff" stroke-opacity="0.6" stroke-width="4"/>')
def corn(x, y, s=1.0):
    b = '<ellipse rx="105" ry="26" fill="#fff" stroke="#BFD6E8" stroke-width="6"/>'
    for k, (dx, dy) in enumerate(((-34, -18), (34, -18), (0, -44))):
        b += f'<g transform="translate({dx},{dy}) rotate({-8 + 8 * k})"><rect x="-46" y="-18" width="92" height="36" rx="18" fill="#FFD93B" stroke="#D9A21A" stroke-width="5"/><path d="M-24 -15 V15 M-6 -16 V16 M12 -16 V16 M-42 0 H34" stroke="#D9A21A" stroke-width="3"/><path d="M30 -20 Q64 -14 68 0 Q64 14 30 20 Q44 0 30 -20 Z" fill="#62B255"/></g>'
    return g(x, y, s, b)
def fork(x, y, s=1.0, rot=0, load=False):
    b = '<path d="M0 90 V-10 M-20 -62 V-26 Q-20 -8 0 -8 Q20 -8 20 -26 V-62 M0 -62 V-10" stroke="#8C97A5" stroke-width="10" fill="none" stroke-linecap="round"/>'
    if load: b += '<path d="M-30 -52 Q0 -88 30 -52 Q36 -20 0 -20 Q-36 -20 -30 -52 Z" fill="#FFE08A" stroke="#D9A93A" stroke-width="5"/><path d="M-22 -40 Q0 -66 22 -42" stroke="#D9A93A" stroke-width="5" fill="none"/>'
    return g(x, y, s, b, rot=rot)
def napkin(x, y, s=1.0, rot=0):
    """A folded square napkin."""
    return g(x, y, s, f'<path d="M-70 -60 H70 V60 H-70 Z" fill="{PINK}" stroke="#E24D8A" stroke-width="6" stroke-linejoin="round"/><path d="M-52 -42 H52 V42 H-52 Z" fill="none" stroke="#fff" stroke-width="6" stroke-dasharray="14 10"/>', rot=rot)
NIGHTCAP = f'<path d="M-74 -118 Q-50 -196 0 -200 Q70 -206 120 -120 Q70 -150 72 -112 Q0 -146 -74 -118 Z" fill="{PINK}" stroke="#E24D8A" stroke-width="6" stroke-linejoin="round"/><path d="M-52 -138 Q0 -164 54 -138" stroke="#fff" stroke-width="6" stroke-dasharray="14 10" fill="none"/>'
LAP = f'<path d="M-66 98 Q0 80 66 98 L84 166 Q0 184 -84 166 Z" fill="{PINK}" stroke="#E24D8A" stroke-width="6" stroke-linejoin="round"/><path d="M-62 150 Q0 166 62 150" stroke="#fff" stroke-width="6" stroke-dasharray="14 10" fill="none"/>'
def chair(x, y, s=1.0):
    """A chair seen from the front; y is the seat."""
    return g(x, y, s, '<path d="M-100 10 V190 M100 10 V190" stroke="#7A5230" stroke-width="24" stroke-linecap="round"/><rect x="-112" y="-300" width="224" height="290" rx="40" fill="#C98B4E" stroke="#7A5230" stroke-width="8"/><rect x="-126" y="-14" width="252" height="40" rx="18" fill="#B5773B" stroke="#7A5230" stroke-width="7"/>')
def hold(px, py, body):
    """Mo's right hand at (px, py) in his own space, drawn in front holding a prop. Use as mo(c, x, y, s, **hold(...))."""
    return dict(arms=((-95, 110), (px, py)), extra=body + limb(60, 20, px, py, BROWN, 22, LIGHT))
def cheeks(t, on=1.0):
    """Full, chewing cheeks for Mo, with his mouth closed."""
    k = 1 + 0.12 * math.sin(t * 11)
    return "".join(f'<ellipse cx="{sx * 46}" cy="-50" rx="{27 * k * on:.1f}" ry="{23 * on / k:.1f}" fill="{LIGHT}" stroke="#D9A97A" stroke-width="4"/><circle cx="{sx * 50}" cy="-50" r="9" fill="#F4A6A6" opacity="0.7"/>' for sx in (-1, 1))
def reach(c, x, y, s, tx, ty, face="grin", tache=False):
    """Bongo (facing left) with the tip of his trunk at (tx, ty)."""
    body = bongo(c, x, y, s, face, True, look=6)
    a = body.index('<path d="M60 -20 C')
    b = body.index("/>", a) + 2
    lx, ly = (x - tx) / s, (ty - y) / s
    tr = f'<path d="M60 -20 C{60 + lx * 0.25:.0f} {min(-20, ly) - 60:.0f} {lx * 0.8:.0f} {min(-20, ly) - 90:.0f} {lx:.0f} {ly:.0f}" stroke="#A3AEBB" stroke-width="40" fill="none" stroke-linecap="round"/>'
    if tache: tr += '<path d="M48 -48 Q18 -70 -14 -40 Q-22 -28 -30 -36 M48 -46 Q22 -56 -4 -28 M56 -48 Q88 -72 112 -42 Q120 -30 128 -38 M56 -46 Q80 -56 102 -28" stroke="#D9A93A" stroke-width="15" fill="none" stroke-linecap="round"/><path d="M48 -48 Q18 -70 -14 -40 Q-22 -28 -30 -36 M48 -46 Q22 -56 -4 -28 M56 -48 Q88 -72 112 -42 Q120 -30 128 -38 M56 -46 Q80 -56 102 -28" stroke="#FFE08A" stroke-width="9" fill="none" stroke-linecap="round"/>'
    return body[:a] + tr + body[b:]
def bubble(x, y, s, body, tail=-1):
    """A speech bubble."""
    return g(x, y, s, f'<path d="M{tail * 60} 130 L{tail * 150} 240 L{tail * 140} 110 Z" fill="#fff"/><rect x="-250" y="-150" width="500" height="290" rx="90" fill="#fff"/>' + body)
def moose(x, y, s, t):
    """A cheerful moose standing on a roof."""
    ant = "".join(f'<path d="M{sx * 22} -92 Q{sx * 60} -110 {sx * 66} -150 M{sx * 44} -106 Q{sx * 90} -104 {sx * 106} -138 M{sx * 34} -100 L{sx * 34} -140" stroke="#D9A97A" stroke-width="14" fill="none" stroke-linecap="round"/>' for sx in (-1, 1))
    head = ant + '<ellipse cy="-60" rx="36" ry="44" fill="#8A5C33"/><ellipse cy="-28" rx="42" ry="30" fill="#A9794A"/><circle cx="-14" cy="-32" r="5" fill="#3A2414"/><circle cx="14" cy="-32" r="5" fill="#3A2414"/><path d="M-16 -18 Q0 -6 16 -18" stroke="#3A2414" stroke-width="5" fill="none" stroke-linecap="round"/>' + eyes(-70, 14, 0, False, False, 9)
    b = '<path d="M-170 130 L0 40 L170 130 Z" fill="#E2604D" stroke="#B0402F" stroke-width="7" stroke-linejoin="round"/>'
    b += g(0, 40 - 8 * abs(math.sin(t * 6)), 0.95, head, rot=5 * math.sin(t * 6))
    return g(x, y, s, b)
def diners(c, t, mok=None, bg=None, full=(1, 1, 1), mumx=None, moy=1290, moface="grin", front=""):
    """Mo, Tilly and Bongo around the dinner table, with Mum standing behind. `front` is drawn over the table."""
    out = ""
    if mumx is not None: out += mum(c, mumx, 1160, 1.0, arms="offer" if c.op("MUM") else "down", flip=True, look=8)
    out += tilly(c, 450, 1325, 0.62, f=6 if c.op("TILLY") else 3)
    out += mo(c, 190, moy, 1.05, face=moface, **(mok or {}))
    out += bg if bg is not None else bongo(c, 890, 1290, 0.8, "grin", True, lift=0.35 + 0.15 * math.sin(t * 3), look=6)
    out += table()
    for (x, col), f in zip(((215, "#F2A93B"), (500, "#4E9A47"), (880, "#6C7FD0")), full):
        if f is not None: out += noodles(x, TOP - 26, 0.95, f, col)
    return out + front

# ---- scenes ----
def s0(c):
    t = c.t
    j = abs(math.sin(t * 3)) * 14
    out = dining(t, True) + mo(c, 250, 1270 - j, 1.15, face="grin", arms=((-120, -60), (120, -60 + 14 * math.sin(t * 6))), extra=NIGHTCAP)
    out += bongo(c, 850, 1270 - j * 0.6, 0.85, "grin", True, lift=0.6 + 0.4 * math.sin(t * 3), look=6)
    out += tilly(c, 510, 1325, 0.62) + table() + noodles(215, TOP - 26, 0.95, 1) + noodles(540, TOP - 26, 0.95, 1, "#4E9A47") + noodles(870, TOP - 26, 0.95, 1, "#6C7FD0")
    return out + "".join(napkin(150 + 780 * k, 900 + 26 * math.sin(t * 3 + 2 * k), 0.8, 12 * math.sin(t * 2 + k)) for k in (0, 1))
def s1(c):
    t = c.t
    u = c.u(0, c.en(0) - 0.4)
    walk = t * 9 if u < 1 else None
    drum = c.st(2) <= t < c.st(3)
    hop = abs(math.sin(t * 9)) * 14
    out = dining(t) + mum(c, 660, 1160, 1.0, arms="offer" if c.op("MUM") else "down", flip=True, look=8)
    out += tilly(c, lerp(-260, 450, u), 1325, 0.62, f=6 if c.op("TILLY") else 3, walk=walk)
    out += mo(c, 190, 1290, 1.05, face="grin", arms="wave" if u < 1 else ("wide" if c.st(3) <= t < c.st(4) else ((-95, 110), (100, 20 + 50 * math.sin(t * 3)))), rot=4 * math.sin(t * 5) if c.st(3) <= t < c.st(4) else 0)
    out += bongo(c, lerp(1320, 890, u), 1290 - (hop if drum or u < 1 else 0), 0.8, "grin", True, lift=0.9 if drum else 0.35 + 0.15 * math.sin(t * 3), look=6, walk=walk)
    out += table() + noodles(690, TOP - 14, 1.2, 1)
    if c.st(1) <= t < c.st(2): out += word(540, 760, "CLEAN HANDS", 0.95 * c.u(c.st(1) + 0.5, c.st(1) + 0.8), "#4FA3E0", 3 * math.sin(t * 4)) + sparkles(540, 760, t, 8, 360, c.u(c.st(1) + 0.7, c.st(1) + 1.0))
    if drum: out += word(420, 800, "BOOM", 0.85 * (1 + 0.1 * math.sin(t * 18)), "#6C7FD0", -8) + word(690, 920, "BOOM", 0.85 * (1 + 0.1 * math.sin(t * 18 + 3)), "#E24D8A", 8)
    if c.st(3) <= t < c.st(4):
        out += thought(480, 790, 1.25 * c.u(c.st(3) + 0.8, c.st(3) + 1.2), f'<g transform="rotate({4 * math.sin(t * 7):.1f})"><rect x="-120" y="-34" width="240" height="70" rx="20" fill="#C98B4E" stroke="#7A5230" stroke-width="7"/><path d="M-90 36 V100 M90 36 V100" stroke="#7A5230" stroke-width="18" stroke-linecap="round"/>' + eyes(-10, 30, 0, False, False, 12) + mouth("smile", 14, abs(math.sin(t * 9)) * 0.5, 0.6) + '</g>')
    if t >= c.st(4): out += word(540, 780, "TABLE MANNERS", 0.98 * c.u(c.st(4) + 0.3, c.st(4) + 0.6), "#E24D8A", 2 * math.sin(t * 4)) + sparkles(540, 780, t, 8, 420, c.u(c.st(4) + 0.6, c.st(4) + 1.0))
    return out
def s2(c):
    t = c.t
    out = dining(t)
    mx, my, s = 330, 1300, 1.3
    nap = c.st(2) + 0.9 <= t < c.st(4) + 0.5
    sleep = c.st(2) + 1.3 <= t < c.st(3) + 0.5
    onlap = t >= c.st(4) + 1.2
    out += chair(mx, my + 170, 1.3)
    if t < c.st(1): k = dict(arms="down")
    elif t < c.st(2) + 0.9: k = hold(130, lerp(-20, -120, c.u(c.st(2), c.st(2) + 0.9)), napkin(130, lerp(-60, -180, c.u(c.st(2), c.st(2) + 0.9)), 0.8, 8 * math.sin(t * 5)))
    elif nap: k = dict(arms=((-40, 90), (40, 90)) if sleep else "wide", extra=NIGHTCAP)
    elif not onlap: k = hold(90, lerp(-120, 90, c.u(c.st(4) + 0.5, c.st(4) + 1.2)), napkin(60, lerp(-160, 110, c.u(c.st(4) + 0.5, c.st(4) + 1.2)), 0.9))
    else: k = dict(arms="up", extra=LAP)
    m = mo(c, mx, my, s, face="grin", rot=(5 * math.sin(t * 2.2)) if sleep else 2 * math.sin(t * 4), **k)
    if sleep: m = monkey(mx, my + 5 * math.sin(t * 2.2), s, k["arms"], "smile", rot=5 * math.sin(t * 2.2), blink=True, extra=NIGHTCAP)
    out += m
    out += tilly(c, 800, 1470, 0.95, flip=True, f=6 if c.op("TILLY") else 3)
    if t < c.st(1): out += napkin(540, 780 + 14 * math.sin(t * 4), 1.7 * c.u(0.3, 0.7), 5 * math.sin(t * 3)) + sparkles(540, 780, t, 6, 230, c.u(0.7, 1.0))
    if c.st(1) <= t < c.st(2): out += word(690, 800, "NAP-KIN?", 1.0 * c.u(c.st(1) + 0.2, c.st(1) + 0.5), "#E24D8A", 4 * math.sin(t * 5))
    if sleep:
        for i in range(3):
            p = (t * 0.45 + i / 3) % 1
            out += f'<text x="{520 + 200 * p + 20 * math.sin(p * 9):.0f}" y="{1080 - 330 * p:.0f}" font-family="sans-serif" font-weight="bold" font-size="{70 + 80 * p:.0f}" fill="#6C7FD0" opacity="{min(1, 4 * p, 4 * (1 - p)):.2f}">Z</text>'
    if onlap: out += word(660, 800, "HELLO, LAP!", 0.95 * c.u(c.st(4) + 1.2, c.st(4) + 1.5), "#E24D8A", 4 * math.sin(t * 6))
    return out + badge(540, 240, 1, "LAP", c.u(0.1, 0.6))
def s3(c):
    t = c.t
    wig = c.st(1) <= t < c.st(2)
    eat = t >= lerp(c.st(3), c.en(3), 0.6)
    d = c.en(2) - c.st(2)
    a = c.u(c.st(2) + 0.1 * d, c.st(2) + 0.45 * d)
    b = c.u(c.st(2) + 0.55 * d, c.st(2) + 0.95 * d)
    r = 24 * math.sin(t * 16) if wig else 5 * math.sin(t * 3)
    k = hold(118, 0, fork(118, -40, 1.0, r)) if not eat else hold(112 - 20 * abs(math.sin(t * 5)), -10, fork(108 - 20 * abs(math.sin(t * 5)), -40, 0.9, -30, True))
    out = dining(t) + diners(c, t, k, full=(1, None, 1), mumx=690)
    if a > 0: out += noodles(lerp(690, 500, a), lerp(1200, TOP - 26, a), 0.95, 1, "#4E9A47")
    if b > 0: out += noodles(690, lerp(1200, TOP - 26, b), 0.95, 1, "#E24D8A")
    if t < c.st(1): out += word(600, 790, "WAIT...", 1.15 * c.u(0.8, 1.2), "#4FA3E0", 3 * math.sin(t * 4))
    if wig: out += word(600, 790, "WIGGLE!", 1.1 * c.u(c.st(1) + 1.2, c.st(1) + 1.5), "#F2A93B", 7 * math.sin(t * 12))
    if c.st(2) <= t < c.st(3): out += word(600, 790, "NEARLY...", 1.0 * c.u(c.st(2), c.st(2) + 0.3), "#4FA3E0", 3 * math.sin(t * 4))
    if t >= c.st(3): out += word(600, 790, "LET'S EAT!", 1.0 * c.u(lerp(c.st(3), c.en(3), 0.55), lerp(c.st(3), c.en(3), 0.55) + 0.3), "#4E9A47", 4 * math.sin(t * 6))
    return out + badge(540, 240, 2, "WAIT", c.u(0.1, 0.6))
def s4(c):
    t = c.t
    full = c.st(1) <= t < lerp(c.st(4), c.en(4), 0.8)
    said = t >= c.st(5)
    k = dict(arms="up" if said else ((-95, 110), (100, 60)))
    if t < c.st(1): k = hold(112 - 24 * abs(math.sin(t * 3)), -5, fork(108 - 24 * abs(math.sin(t * 3)), -35, 0.9, -30, True))
    if full: k = dict(arms="wide" if c.op("MO") else "down", extra=cheeks(t))
    ga = lerp(c.st(4), c.en(4), 0.8)
    out = dining(t) + diners(c, t, k, bg=bongo(c, 890, 1290, 0.8, "o" if c.st(2) <= t < c.st(3) else "grin", True, lift=0.7 if c.op("BONGO") else 0.3 + 0.15 * math.sin(t * 3), look=6), full=(0.6, 0.7, 0.6), moface="smile" if full else "grin", moy=1290 - (10 * abs(math.sin(t * 8)) if said else 0))
    if t < c.st(1):
        h = lerp(c.st(0), c.en(0), 0.62)
        out += word(540, 700, "CHEW", 1.0 * c.u(1.0, 1.3), "#F2A93B", 3 * math.sin(t * 4)) + word(540, 850, "SWALLOW", 1.0 * c.u(h, h + 0.25), "#4FA3E0", 3 * math.sin(t * 4 + 1)) + word(540, 1000, "TALK", 1.0 * c.u(h + 0.9, h + 1.15), "#4E9A47", 3 * math.sin(t * 4 + 2))
    if c.st(2) <= t < c.st(3): out += bubble(480, 780, 1.1 * c.u(c.st(2), c.st(2) + 0.25), f'<text x="0" y="-25" font-family="sans-serif" font-weight="bold" font-size="68" fill="#E24D8A" text-anchor="middle" transform="rotate({3 * math.sin(t * 9):.1f})">MIFF MOFF</text><text x="0" y="75" font-family="sans-serif" font-weight="bold" font-size="68" fill="#E24D8A" text-anchor="middle">MOOF MUFF</text>')
    if c.st(3) <= t < c.st(4): out += thought(560, 780, 1.35 * c.u(c.st(3) + 0.4, c.st(3) + 0.7), moose(0, 10, 0.95, t), tail=1)
    if c.st(4) <= t < c.st(5): out += word(540, 780, "CHEW, CHEW", 0.95 * c.u(c.st(4), c.st(4) + 0.3), "#F2A93B", 5 * math.sin(t * 9)) if t < ga else word(540, 780, "GULP!", 1.25 * c.u(ga, ga + 0.15), "#4FA3E0", 4 * math.sin(t * 8))
    if said: out += word(540, 780, "SUPER!", 1.2 * c.u(c.st(5) + 0.8, c.st(5) + 1.1), "#4E9A47", 5 * math.sin(t * 6)) + sparkles(540, 780, t, 8, 330, c.u(c.st(5) + 1.0, c.st(5) + 1.3))
    return out + badge(540, 240, 3, "CHEW", c.u(0.1, 0.6))
def s5(c):
    t = c.t
    bx, by, bs = 900, 1290, 0.8
    d = c.en(2) - c.st(2)
    plop = c.st(2) + 0.48 * d
    p = c.u(c.st(5) + 0.2, c.en(5))
    cx, cy = lerp(350, 700, p), lerp(TOP + 24, TOP + 34, p) - 60 * math.sin(math.pi * p)
    rest = (bx - 95, by + 70)
    if t < c.st(1) + 0.4: tip = None
    elif t < c.st(2):
        u = c.u(c.st(1) + 0.4, c.en(1)); tip = (lerp(rest[0], 420, u), lerp(rest[1], 1225, u) + 8 * math.sin(t * 6))
    elif t < plop:
        u = c.u(plop - 0.25, plop); tip = (lerp(420, 545, u) + 16 * math.sin(t * 18) * (1 - u), lerp(1225, TOP - 40, u))
    elif t < c.st(3): tip = (545, TOP - 40 + 5 * math.sin(t * 9))
    else: tip = None
    tache = t >= c.st(3) - 0.1
    bg = reach(c, bx, by, bs, *tip, face="o" if c.st(2) <= t < c.st(3) else "grin") if tip else (reach(c, bx, by, bs, bx - 130, by + 75 - 10 * math.sin(t * 4), tache=True) if tache else None)
    k = hold(130, lerp(60, 30, p), "") if t >= c.st(5) else dict(arms="wide" if c.st(2) <= t < c.st(3) else "down")
    out = dining(t) + diners(c, t, k, bg="" if tip else bg, full=(0.4, None if tip else 0.5, 0.4), moface="o" if plop <= t < c.st(3) else "grin")
    out += corn(cx, cy, 0.8)
    if tip:
        out += bg
        out += f'<path d="M700 {TOP + 30} H1050 V{TOP + 150} H700 Z" fill="#5FB7C9"/><path d="M735 {TOP - 40} H1020 L1050 {TOP + 30} H725 Z" fill="#8AD3E0"/>' + "".join(f'<path d="M{710 + 85 * i} {TOP + 148} a42.5 34 0 0 0 85 0 Z" fill="{"#fff" if i % 2 == 0 else "#5FB7C9"}"/>' for i in range(4)) + noodles(880, TOP - 26, 0.95, 0.4, "#6C7FD0")
        out += noodles(500 + 45, TOP - 26, 0.95, 0.5, "#4E9A47")
        if t >= plop:
            q = clamp((t - plop) / 0.8)
            for i in range(9):
                vx = -190 + 47 * i
                out += f'<path d="M{545 + vx * q:.0f} {TOP - 50 - 700 * q * (1 - q) + 40 * q:.0f} q12 -20 24 0 q12 20 24 0" stroke="#F2C14A" stroke-width="10" fill="none" stroke-linecap="round" opacity="{1 if q < 0.95 else 0}"/>'
    if t < c.st(1): out += word(540, 790, "ASK NICELY", 1.0 * c.u(0.8, 1.1), "#4E9A47", 3 * math.sin(t * 4))
    if c.st(1) <= t < c.st(2): out += word(540, 790, "STRETCH...", 1.0 * c.u(c.st(1) + 0.8, c.st(1) + 1.2), "#8C97A5", 3 * math.sin(t * 6))
    if plop <= t < c.st(3): out += word(540, 790, "PLOP!", 1.35 * c.u(plop, plop + 0.15), "#F2A93B", 6 * math.sin(t * 9))
    if c.st(3) <= t < c.st(4): out += word(540, 790, "OOPS!", 1.2 * c.u(c.st(3), c.st(3) + 0.2), "#E24D8A", 5 * math.sin(t * 7))
    if t >= c.st(4): out += word(540, 790, "PLEASE", 1.2 * c.u(c.st(4), c.st(4) + 0.2), "#4E9A47", 4 * math.sin(t * 5)) + sparkles(540, 790, t, 8, 330, c.u(c.st(5), c.st(5) + 0.4))
    return out + badge(540, 240, 4, "ASK", c.u(0.1, 0.6))
def s6(c):
    t = c.t
    clear = c.u(c.st(3) + 0.2, c.en(3) + 0.1)
    nap = t >= c.st(4) + 1.2
    out = dining(t) + mum(c, 660, 1160, 1.0, arms="up" if c.op("MUM") else ("offer" if clear > 0 else "down"), flip=True, look=8)
    out += tilly(c, 450, 1325, 0.62, f=6 if c.op("TILLY") else 3)
    out += mo(c, 190, 1290 - (12 * abs(math.sin(t * 6)) if c.op("MO") else 0), 1.05, face="grin", arms="up" if c.op("MO") else ("offer" if 0 < clear < 1 else ("hug" if nap else "down")))
    b = bongo(c, 890, 1290, 0.8, "grin", True, lift=0.8 if 0 < clear < 1 else 0.35 + 0.15 * math.sin(t * 3), look=6)
    out += b
    if nap: out += g(885, lerp(900, 1185, c.u(c.st(4) + 1.2, c.st(4) + 1.7)), 0.8, f'<g transform="translate(0,150)">{NIGHTCAP}</g>', True)
    out += table()
    for i, (x, col) in enumerate(((215, "#F2A93B"), (500, "#4E9A47"), (880, "#6C7FD0"))):
        q = ease(clamp(clear * 1.5 - 0.25 * i))
        out += noodles(lerp(x, 700, q), lerp(TOP - 26, 1330 - 34 * i, q), 0.95, 0, col)
    if t < c.st(1): out += word(540, 790, "ALL GONE!", 1.05 * c.u(0.8, 1.1), "#F2A93B", 4 * math.sin(t * 5))
    if c.st(1) <= t < c.st(2): out += word(540, 790, "THANK YOU!", 1.0 * c.u(c.st(1), c.st(1) + 0.3), "#E24D8A", 4 * math.sin(t * 5))
    if c.st(2) <= t < c.st(3): out += sparkles(540, 800, t, 8, 300, 1.4 * c.u(c.st(2), c.st(2) + 0.4)) + star(540, 800, 3.2 * c.u(c.st(2), c.st(2) + 0.4))
    if c.st(3) <= t < c.st(4): out += word(540, 790, "TEAMWORK!", 1.0 * c.u(c.st(3) + 0.2, c.st(3) + 0.5), "#4E9A47", 4 * math.sin(t * 5))
    if nap: out += word(540, 790, "NIGHT NIGHT!", 0.95 * c.u(c.st(4) + 1.4, c.st(4) + 1.7), "#6C7FD0", 3 * math.sin(t * 3))
    return out
def s7(c):
    t = c.t
    ans = t >= c.st(3)
    think = c.st(2) <= t < c.st(3)
    j = abs(math.sin(t * 7)) * 18 if ans else 0
    out = dining(t, True) + tilly(c, 520, 1325, 0.62)
    out += mo(c, 200, 1280 - j, 1.1, face="grin" if ans else "smile", arms="up" if ans else "down", rot=0 if ans else 4 * math.sin(t * 3), extra="" if ans else cheeks(t))
    out += bongo(c, 870, 1280 - j, 0.88, "grin", True, lift=0.85 if ans else 0.4 + 0.15 * math.sin(t * 3), look=6)
    out += table() + noodles(215, TOP - 26, 0.95, 0.6) + noodles(570, TOP - 26, 0.95, 0.6, "#4E9A47") + noodles(870, TOP - 26, 0.95, 0.6, "#6C7FD0")
    if not ans:
        out += big_q(540, 560, "?", 1.7 * c.u(0.4, 0.8) + 0.06 * math.sin(t * 5))
        if think: out += "".join(f'<circle cx="{420 + 120 * k}" cy="860" r="{18 + 9 * abs(math.sin(t * 4 + k)):.0f}" fill="#4FA3E0"/>' for k in range(3))
    else:
        d = c.en(3) - c.st(3)
        for i, (w, a) in enumerate((("CHEW", 0.0), ("SWALLOW", 0.12), ("TALK", 0.3))):
            out += word(540, 400 + 180 * i, w, 1.1 * c.u(c.st(3) + a * d, c.st(3) + a * d + 0.25), ["#F2A93B", "#4FA3E0", "#4E9A47"][i], 3 * math.sin(t * 5 + i))
        out += confetti(t)
    return out
def s8(c):
    t = c.t
    j = abs(math.sin(t * 3)) * 14
    out = dining(t, True) + mo(c, 200, 1290 - j, 1.05, face="grin", **hold(125, -10 + 14 * math.sin(t * 6), fork(125, -50 + 14 * math.sin(t * 6), 0.95, 8 * math.sin(t * 6), True)))
    out += bongo(c, 880, 1290 - j * 0.7, 0.8, "grin", True, lift=0.6 + 0.4 * math.sin(t * 3), look=6)
    return out + tilly(c, 510, 1325, 0.6) + table() + noodles(215, TOP - 26, 0.95, 0.8) + noodles(540, TOP - 26, 0.95, 0.8, "#4E9A47") + noodles(870, TOP - 26, 0.95, 0.8, "#6C7FD0")
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8]
