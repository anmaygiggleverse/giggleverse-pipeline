"""Scene animations for episode 19: Mo and the Rainbow Snack. Each function draws one scene at time c.t (seconds)."""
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
def heart(x, y, s=1.0, col="#FF6FA8"):
    return g(x, y, s, f'<path d="M0 30 C-60 -10 -40 -60 0 -30 C40 -60 60 -10 0 30 Z" fill="{col}"/>')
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
RAIN = ["#E8504F", "#F6923A", "#FFD93B", "#62B255", "#4FA3E0", "#9A6BD6"]
def rainbow(x, y, r, w, on=1.0, op=0.95, grow=1.0):
    """Half-circle rainbow centred on (x, y); grow 0..1 sweeps it from left to right."""
    out = ""
    if on <= 0 or grow <= 0.01: return out
    a = math.pi * (1 - min(grow, 0.999))
    for i, col in enumerate(RAIN):
        R = r - i * w
        out += f'<path d="M{x - R:.1f} {y:.1f} A{R:.1f} {R:.1f} 0 0 1 {x + R * math.cos(a):.1f} {y - R * math.sin(a):.1f}" stroke="{col}" stroke-width="{w + 1:.1f}" fill="none"/>'
    return f'<g opacity="{op * on:.2f}">{out}</g>'
def meadow(t):
    out = background("day", t) + tree(15, 1260, 0.6, True, 2 * math.sin(t * 1.4)) + tree(1070, 1240, 0.5, False, 2 * math.sin(t * 1.4 + 1))
    for k in range(7):
        x, y = 70 + 160 * k, 1600 + 26 * (k % 3)
        out += f'<path d="M{x} {y} v36" stroke="#3E9E4A" stroke-width="6"/>' + "".join(f'<circle cx="{x + 12 * math.cos(a * 1.257 + 0.2 * math.sin(t * 2 + k)):.0f}" cy="{y + 12 * math.sin(a * 1.257):.0f}" r="8" fill="{["#fff", "#FF9CC2", "#FFE066"][k % 3]}"/>' for a in range(5)) + f'<circle cx="{x}" cy="{y}" r="7" fill="#F2A93B"/>'
    return out
def face(y=0, dx=20, r=9, blink=False):
    return eyes(y, dx, 0, False, blink, r) + mouth("smile", y + 24, 0, 0.6)
def strawberry(x, y, s=1.0, rot=0, smile=True):
    b = '<path d="M0 74 C-40 52 -70 8 -58 -26 C-46 -52 -18 -46 0 -40 C18 -46 46 -52 58 -26 C70 8 40 52 0 74 Z" fill="#E8504F" stroke="#B53232" stroke-width="6"/>'
    b += "".join(f'<ellipse cx="{a}" cy="{q}" rx="4" ry="6" fill="#FFE28A"/>' for a, q in ((-42, -8), (42, -8), (-28, 34), (28, 34), (0, 54), (0, -22)))
    b += '<path d="M-44 -46 Q-20 -56 0 -40 Q20 -56 44 -46 Q26 -66 6 -62 L10 -82 H-6 L-4 -62 Q-26 -66 -44 -46 Z" fill="#4E9A47" stroke="#3C7D37" stroke-width="4" stroke-linejoin="round"/>'
    return g(x, y, s, b + (face(-4, 19, 8) if smile else ""), rot=rot)
def orange(x, y, s=1.0, rot=0):
    return g(x, y, s, '<circle r="62" fill="#F6923A" stroke="#C96A17" stroke-width="6"/><path d="M0 -58 Q30 -92 58 -74 Q40 -46 0 -58 Z" fill="#62B255" stroke="#3C7D37" stroke-width="4"/><path d="M-40 -28 Q-28 -44 -14 -46" stroke="#fff" stroke-opacity="0.7" stroke-width="8" fill="none" stroke-linecap="round"/>' + face(0, 21), rot=rot)
def plum(x, y, s=1.0, rot=0):
    return g(x, y, s, '<ellipse rx="56" ry="64" fill="#9A6BD6" stroke="#6A3FA3" stroke-width="6"/><path d="M4 -62 Q0 -84 12 -96" stroke="#6B4A1E" stroke-width="8" fill="none" stroke-linecap="round"/><path d="M-34 -30 Q-26 -46 -12 -50" stroke="#fff" stroke-opacity="0.6" stroke-width="8" fill="none" stroke-linecap="round"/>' + face(0, 20), rot=rot)
def cucumber(x, y, s=1.0, rot=0):
    return g(x, y, s, '<rect x="-104" y="-34" width="208" height="68" rx="34" fill="#5DAE50" stroke="#2F7A39" stroke-width="6"/><path d="M-74 -16 H-40 M44 -16 H76 M-80 16 H-46 M42 16 H72" stroke="#8FD07E" stroke-width="7" stroke-linecap="round"/>' + face(-8, 18, 8), rot=rot)
def slice_(x, y, s=1.0, rot=0):
    return g(x, y, s, '<circle r="40" fill="#D9F2C4" stroke="#3F8F42" stroke-width="9"/>' + "".join(f'<ellipse cx="0" cy="-17" rx="4" ry="8" fill="#A9D48C" transform="rotate({a})"/>' for a in range(0, 360, 60)), rot=rot)
def piece(kind, x, y, s=1.0, rot=0):
    b = {"r": '<path d="M0 34 Q-34 4 -26 -18 Q0 -32 26 -18 Q34 4 0 34 Z" fill="#E8504F" stroke="#B53232" stroke-width="4"/><path d="M0 20 Q-14 2 -10 -8 Q0 -14 10 -8 Q14 2 0 20 Z" fill="#FFD0C8"/>',
         "o": '<path d="M-36 -10 Q0 48 36 -10 Z" fill="#F6923A" stroke="#C96A17" stroke-width="5" stroke-linejoin="round"/><path d="M-20 -4 L-6 18 M0 -6 V22 M20 -4 L6 18" stroke="#FFD09A" stroke-width="4"/>',
         "y": '<circle r="26" fill="#FFF0B0" stroke="#E8C23A" stroke-width="6"/><circle cx="-6" cy="-4" r="3" fill="#B08A2A"/><circle cx="6" cy="-4" r="3" fill="#B08A2A"/><circle cy="7" r="3" fill="#B08A2A"/>',
         "p": '<path d="M-34 -12 Q0 46 34 -12 Z" fill="#F0C36A" stroke="#8A56C4" stroke-width="9" stroke-linejoin="round"/>'}
    return slice_(x, y, s * 0.72, rot) if kind == "g" else g(x, y, s, b[kind], rot=rot)
FOODS = [("r", strawberry), ("o", orange), ("y", None), ("g", cucumber), ("p", plum)]
def food(k, x, y, s=1.0, rot=0):
    if s <= 0: return ""
    return banana(x, y, s * 1.25, rot) if k == 2 else FOODS[k][1](x, y, s, rot)
def platter(x, y, s=1.0, body=""):
    return g(x, y, s, '<ellipse cy="10" rx="250" ry="46" fill="#CFE0EC"/><ellipse rx="250" ry="44" fill="#fff" stroke="#BFD6E8" stroke-width="7"/><ellipse rx="196" ry="28" fill="#EDF5FA"/>' + body)
def pieces(left=1.0):
    """Small cut pieces in rainbow stripes; left 0..1 is how much is still there."""
    out, n = "", 0
    for i, k in enumerate("royg" + "p"):
        kind = "roygp"[i]
        for j in range(3):
            n += 1
            if ((n * 7) % 15) / 15 < left: out += piece(kind, -160 + 80 * i + 8 * (j - 1), -30 + 22 * j, 0.95, (n * 37) % 30 - 15)
    return out
TB = 1360
def table():
    out = "".join(f'<rect x="{x}" y="1520" width="36" height="150" fill="#8A5C33"/>' for x in (100, 944))
    out += f'<path d="M70 {TB} H1010 L1040 {TB + 80} V{TB + 180} H40 V{TB + 80} Z" fill="#4FB3C4"/><path d="M70 {TB} H1010 L1040 {TB + 80} H40 Z" fill="#8AD3E0"/>'
    return out + "".join(f'<path d="M{40 + 100 * k} {TB + 178} a50 34 0 0 0 100 0 Z" fill="{"#4FB3C4" if k % 2 else "#fff"}"/>' for k in range(10))
def spoon(x, y, s=1.0, rot=0):
    return g(x, y, s, '<path d="M0 90 V-30" stroke="#8C97A5" stroke-width="14" stroke-linecap="round"/><ellipse cy="-66" rx="32" ry="44" fill="#C6D0DA" stroke="#8C97A5" stroke-width="7"/>', rot=rot)
def fork(x, y, s=1.0, rot=0):
    return g(x, y, s, '<path d="M0 130 V-10 M-28 -84 V-34 Q-28 -8 0 -8 Q28 -8 28 -34 V-84 M0 -84 V-10" stroke="#8C97A5" stroke-width="15" fill="none" stroke-linecap="round"/>', rot=rot)
def hold(px, py, body):
    """Mo's right hand at (px, py) in his own space, drawn in front holding a prop. Use as mo(c, x, y, s, **hold(...))."""
    return dict(arms=((-95, 110), (px, py)), extra=body + limb(60, 20, px, py, BROWN, 22, LIGHT))
def tip(bx, by, bs, lift):
    """Where the end of Bongo's trunk is when he faces left."""
    return bx - lerp(70, 160, lift) * bs, by + lerp(120, -150, lift) * bs
def sink(x, y, water, t):
    out = (f'<rect x="{x - 40}" y="{y + 60}" width="80" height="200" rx="18" fill="#DDE6EE" stroke="#9AAAB8" stroke-width="6"/>'
           f'<path d="M{x - 190} {y} Q{x} {y + 150} {x + 190} {y} Z" fill="#EEF3F7" stroke="#9AAAB8" stroke-width="7"/><rect x="{x - 205}" y="{y - 16}" width="410" height="30" rx="15" fill="#F7FAFC" stroke="#9AAAB8" stroke-width="6"/>'
           f'<path d="M{x + 150} {y - 16} V{y - 190} Q{x + 150} {y - 230} {x + 110} {y - 230} H{x} V{y - 196}" stroke="#B8C4CF" stroke-width="26" fill="none" stroke-linecap="round"/>')
    if water > 0.02:
        w = 26 * water
        out += f'<rect x="{x - w / 2:.0f}" y="{y - 186}" width="{w:.0f}" height="186" rx="{w / 2:.0f}" fill="#7CC8F2" opacity="0.85"/>'
        for k in range(5):
            ph = (t * 2.5 + k / 5) % 1
            out += f'<circle cx="{x + (k - 2) * 24 * (1 + ph):.0f}" cy="{y - 14 - 40 * math.sin(ph * math.pi):.0f}" r="{7 * (1 - ph) + 2:.0f}" fill="#7CC8F2"/>'
    return out
def soap(x, y, s=1.0):
    return g(x, y, s, '<rect x="-34" y="-70" width="68" height="90" rx="16" fill="#FF9FC6" stroke="#D9558E" stroke-width="5"/><rect x="-22" y="-45" width="44" height="40" rx="8" fill="#fff" opacity="0.6"/><rect x="-8" y="-100" width="16" height="32" fill="#9AAAB8"/><path d="M16 -104 H-30 V-92" stroke="#9AAAB8" stroke-width="12" fill="none" stroke-linecap="round"/>')
def bubbles(x, y, t, n=12, on=1.0):
    out = ""
    for k in range(n):
        ph = (t * 0.45 + k / n) % 1
        r = (16 + 7 * (k % 4)) * on * (1 - 0.4 * ph)
        out += f'<circle cx="{x + 90 * math.sin(k * 2.4) + 18 * math.sin(t * 2 + k):.0f}" cy="{y - 300 * ph:.0f}" r="{r:.0f}" fill="#E8F6FF" fill-opacity="0.7" stroke="#8FD0F5" stroke-width="4" opacity="{1 - ph:.2f}"/>'
    return out
def drops(x, y, x2, y2, t, on=1.0):
    """Arc of water drops from Bongo's trunk to Mo."""
    out = ""
    for k in range(14):
        p = (t * 1.2 + k / 14) % 1
        out += f'<circle cx="{lerp(x, x2, p) + 10 * math.sin(k * 5):.0f}" cy="{lerp(y, y2, p) - 700 * p * (1 - p) + 12 * math.sin(k * 3):.0f}" r="{(9 + k % 3 * 4) * on:.0f}" fill="#7CC8F2" opacity="0.9"/>'
    return out

# ---- scenes ----
def s0(c):
    t = c.t
    j = abs(math.sin(t * 3)) * 18
    out = meadow(t) + rainbow(540, 1180, 500, 34, grow=c.u(0, 1.2))
    for k in range(5):
        a = math.pi * (0.8 - 0.15 * k)
        out += food(k, 540 + 250 * math.cos(a) * 1.05, 1130 - 260 * math.sin(a) + 12 * math.sin(t * 4 + k), 0.8 * c.u(0.3 + 0.2 * k, 0.6 + 0.2 * k), 8 * math.sin(t * 3 + k))
    out += mo(c, 220, MOY + 20 - j, 1.1, face="grin", **hold(130, -40 + 12 * math.sin(t * 3), spoon(130, -90 + 12 * math.sin(t * 3), 0.8, 6 * math.sin(t * 5))))
    return out + bongo(c, 870, 1410 - j * 0.6, 0.82, "grin", True, lift=0.6 + 0.4 * math.sin(t * 3), look=-6) + tilly(c, 530, 1545, 0.6)
def s1(c):
    t = c.t
    idea = c.u(c.st(3), c.st(3) + 0.4)
    j = abs(math.sin(t * 7)) * 24 if t >= c.st(3) else (abs(math.sin(t * 5)) * 10 if c.op("MO") else 0)
    out = meadow(t)
    mx, my = 300, MOY - 20 - j
    if idea > 0: out += mo(c, mx, my, 1.25, face="grin", **hold(130, -50, spoon(130, -100, 0.9, 8 * math.sin(t * 7))))
    else: out += mo(c, mx, my, 1.25, ((-60 + 10 * math.sin(t * 5), 90), (60 + 10 * math.sin(t * 5), 90)) if t < c.st(1) else "wide", "o" if t < c.st(1) else "grin")
    if t < c.st(1): out += word(540, 640, "RUMBLE!", 1.15 * c.u(0.6, 0.9), "#F2A93B", 6 * math.sin(t * 14))
    d = c.en(1) - c.st(1)
    for k in range(4):
        a = c.st(1) + d * (0.18 + 0.15 * k if k < 3 else 0.84)
        if a < t < c.st(3): out += banana(150 + 260 * k, 720 + 14 * math.sin(t * 4 + k), 1.5 * c.u(a, a + 0.25) * (1.15 if k == 3 else 1), -10 + 10 * math.sin(t * 4 + k))
    if idea > 0:
        out += thought(620, 720, 1.35 * idea, rainbow(0, 60, 130, 14) + spoon(0, 40, 0.7, 14 * math.sin(t * 6)), tail=-0.8)
    elif t >= c.st(2):
        m = c.st(2) + 0.6 * (c.en(2) - c.st(2))
        out += rainbow(540, 640, 300, 26, grow=c.u(m, m + 0.8))
    return out + tilly(c, 780, 1500, 0.95, flip=True, f=6 if c.op("TILLY") else 3)
def s2(c):
    t = c.t
    plop = lerp(c.st(2), c.en(2), 0.62)
    st = c.u(c.st(2), plop - 0.1) * (1 - c.u(plop - 0.1, plop + 0.1))
    sit = c.u(plop - 0.05, plop + 0.15) * (1 - c.u(c.st(3), c.st(3) + 0.7))
    out = background("day", t) + rainbow(560, 1180, 500, 38, grow=c.u(0.1, 1.4)) + "".join(meadow_hill())
    lift = 0.3 + 0.15 * math.sin(t * 3)
    if c.st(1) <= t < c.st(2): lift = 0.8 + 0.2 * math.sin(t * 7)
    elif st > 0: lift = 1.0
    fk = c.u(c.st(6) - 0.3, c.st(6) + 0.2)
    if fk > 0: lift = 0.7 + 0.06 * math.sin(t * 6)
    bx, by, bs = 830, 1370, 0.95
    b = bongo(c, 0, 0, bs, "o" if st > 0.3 or sit > 0.3 else "grin", True, lift=lift, look=6 if t < c.st(4) else 0)
    tx, ty = tip(bx, by, bs, lift)
    if fk > 0: out += fork(tx, ty - 60, 1.6 * fk, 5 * math.sin(t * 5))
    out += f'<g transform="translate({bx + 12 * math.sin(t * 20) * st * 0.5:.1f},{by + 60 * sit:.1f}) rotate({16 * sit:.1f}) translate(0,{190 * bs:.0f}) scale({1 - 0.08 * st:.3f},{1 + 0.22 * st:.3f}) translate(0,{-190 * bs:.0f})">{b}</g>'
    call = c.st(3) <= t < c.st(4)
    j = abs(math.sin(t * 7)) * 30 if call else 0
    out += mo(c, 220, MOY - j, 1.15, face="o" if sit > 0.3 else "grin", **hold(135, -50 + (20 * math.sin(t * 9) if call else 0), spoon(135, -100 + (20 * math.sin(t * 9) if call else 0), 0.85, 8 * math.sin(t * 5))))
    out += tilly(c, 510, 1550, 0.75, f=6 if c.op("TILLY") else 3, flip=c.st(4) <= t < c.st(6))
    if plop <= t < c.st(3): out += word(540, 470, "PLOP!", 1.3 * c.u(plop, plop + 0.15), "#8C97A5", 6 * math.sin(t * 9))
    if call: out += word(540, 470, "SNACK TIME!", 1.0 * c.u(c.st(3) + 1.0, c.st(3) + 1.3), "#F2A93B", 4 * math.sin(t * 6))
    if c.st(5) <= t < c.st(6):
        for k in range(5):
            a = c.st(5) + 0.7 + 0.45 * k
            out += food(k, 150 + 195 * k, 470 + 16 * math.sin(t * 4 + k), 0.95 * c.u(a, a + 0.3), 8 * math.sin(t * 3 + k))
    if fk > 0: out += word(540, 470, "GIANT FORK!", 1.0 * c.u(c.en(6) - 0.9, c.en(6) - 0.6), "#8C97A5", 4 * math.sin(t * 7))
    return out
def meadow_hill():
    """The front hills again, so the rainbow goes down behind them."""
    yield f'<path d="M0 1150 Q270 1030 540 1120 Q810 1210 1080 1080 L1080 {H} L0 {H} Z" fill="#86CF6E"/><path d="M0 1300 Q300 1220 600 1290 Q850 1350 1080 1270 L1080 {H} L0 {H} Z" fill="#62B255"/>'
def s3(c):
    t = c.t
    rinse = c.u(c.st(1), c.st(1) + 0.5)
    spray = c.st(2) <= t < c.en(2) + 0.1
    last = t >= c.st(3)
    sx, sy = 520, 1330
    out = meadow(t)
    bx, by, bs = 880, 1330, 0.8
    lift = 0.75 + 0.06 * math.sin(t * 9) if spray else 0.35 + 0.15 * math.sin(t * 3)
    out += bongo(c, bx, by, bs, "grin", True, lift=lift, look=6)
    out += sink(sx, sy, 0.0 if last else 1.0, t) + soap(sx - 150, sy - 32, 0.95)
    rub = 14 * math.sin(t * 14)
    mx, my = 215, 1310 - (abs(math.sin(t * 6)) * 18 if last else 0)
    arms = ((180, 20 + rub), (190, 24 - rub)) if t < c.st(1) else ("up" if last else ((-150, -40 + 12 * math.sin(t * 12)), (150, -40 - 12 * math.sin(t * 12))) if spray else "down")
    out += mo(c, mx, my, 1.1, arms, "grin", rot=4 * math.sin(t * 5) if last else 0)
    if t < c.st(1) + 0.6: out += bubbles(430, 1310, t, 16, 1 - rinse)
    if rinse > 0:
        w = 0 if last else 10 * math.sin(t * 8)
        out += cucumber(sx + 24, sy - 34, 0.8 * rinse, 5 * math.sin(t * 6) if not last else 0) + strawberry(sx - 44 + w, sy - 82, 0.75 * rinse, w) + strawberry(sx + 62 - w, sy - 86, 0.75 * rinse, -w)
    if spray:
        tx, ty = tip(bx, by, bs, lift)
        out += drops(tx, ty, mx + 20, my - 150, t, c.u(c.st(2), c.st(2) + 0.3))
    if spray or last: out += "".join(f'<path d="M{mx + dx} {my - 100 + ((t * 90 + 40 * k) % 160):.0f} q-9 16 0 20 q9 -4 0 -20" fill="#7CC8F2"/>' for k, dx in enumerate((-70, -20, 40, 80)))
    out += tilly(c, 710, 1570, 0.6, flip=True, f=6 if c.op("TILLY") else 3)
    if t < c.st(1): out += word(540, 480, "SCRUB SCRUB!", 0.95 * c.u(1.0, 1.3), "#D9558E", 4 * math.sin(t * 8))
    elif t < c.st(2):
        m = lerp(c.st(1), c.en(1), 0.68)
        out += word(540, 480, "RINSE!", 1.2 * c.u(c.st(1) + 0.4, c.st(1) + 0.7), "#4FA3E0", 3 * math.sin(t * 6)) + word(540, 640, "NO SOAP!", 1.0 * c.u(m, m + 0.3), RAIN[0], 3 * math.sin(t * 6))
    elif spray: out += word(540, 480, "SPLISH SPLASH!", 0.95 * c.u(c.st(2), c.st(2) + 0.3), "#4FA3E0", 5 * math.sin(t * 8))
    else: out += word(540, 480, "FRUITY!", 1.15 * c.u(c.st(3) + 0.5, c.st(3) + 0.8), RAIN[1], 5 * math.sin(t * 6)) + "".join(food(k, mx - 90 + 90 * k, my - 260 + 20 * math.sin(t * 5 + k), 0.5, 10 * math.sin(t * 4 + k)) for k in (0, 1, 2))
    return out + badge(540, 240, 1, "WASH", c.u(0.1, 0.6))
NAMES = ["RED", "ORANGE", "YELLOW", "GREEN", "PURPLE"]
def s4(c):
    t = c.t
    pop = [c.st(1), c.st(2) + 0.2, c.st(3) + 0.2, c.st(4), lerp(c.st(4), c.en(4), 0.55)]
    now = max([k for k in range(5) if t >= pop[k]], default=-1)
    fin = c.st(5) <= t
    out = meadow(t) + rainbow(540, 1010, 330, 26, op=0.9, grow=c.u(c.st(5), c.st(5) + 1.0))
    out += mo(c, 200, 1200 - (abs(math.sin(t * 7)) * 18 if c.op("MO") or fin else 0), 1.1, "up" if c.op("MO") or fin else pose("down", "wave", 0.5 + 0.5 * math.sin(t * 3)), "grin")
    out += tilly(c, 530, 1295, 0.75, f=6 if c.op("TILLY") else 3)
    out += bongo(c, 880, 1230, 0.8, "grin", True, lift=0.7 + 0.2 * math.sin(t * 7) if c.op("BONGO") or fin else 0.3 + 0.15 * math.sin(t * 3), look=6)
    out += table() + platter(540, 1405, 0.95)
    for k in range(5):
        a = math.pi * (1 - k / 4)
        p = c.u(pop[k], pop[k] + 0.35)
        x, y = 540 + 400 * math.cos(a), 890 - 260 * math.sin(a) + 12 * math.sin(t * 4 + k)
        out += food(k, x, y, (1.15 + (0.15 * abs(math.sin(t * 6)) if k == now and not fin else 0)) * p, 8 * math.sin(t * 3 + k))
    if 0 <= now and not fin: out += word(540, 440, NAMES[now], 1.15 * c.u(pop[now], pop[now] + 0.25), ["#E8504F", "#F6923A", "#D9A21A", "#4E9A47", "#9A6BD6"][now], 4 * math.sin(t * 6))
    if fin: out += sparkles(540, 860, t, 9, 330, c.u(c.st(5) + 0.6, c.st(5) + 1.0)) + word(540, 440, "GOOD FOR YOU!", 0.95 * c.u(c.st(5) + 0.6, c.st(5) + 0.9), "#4E9A47", 3 * math.sin(t * 5))
    return out + badge(540, 240, 2, "COLOURS", c.u(0.1, 0.6))
def s5(c):
    t = c.t
    cut = lerp(c.st(0), c.en(0), 0.6)
    eat = c.st(3)
    lift = 0.35 + 0.1 * math.sin(t * 3)
    bx, by, bs = 860, 1220, 0.85
    if t >= c.st(1): lift = lerp(lift, 0.55, c.u(c.st(1), c.st(1) + 0.4))
    wig = eat + 0.6 <= t
    if wig: lift = 0.6 + 0.4 * math.sin(t * 11)
    out = meadow(t)
    out += mum(c, 440, 1215, 1.12, arms=((-110, 60), (110, 60 + 14 * math.sin(t * 9))) if t < c.en(0) else "down", look=6)
    out += mo(c, 170, 1210, 1.0, "wide" if wig else "down", "grin")
    out += bongo(c, bx, by - (abs(math.sin(t * 9)) * 20 if wig else 0), bs, "o" if c.st(1) - 0.1 <= t < eat - 0.2 else "grin", True, lift=lift, look=6)
    out += table()
    if t < cut: out += platter(470, 1405, 1.0, "".join(food(k, -160 + 80 * k, -38 + 6 * math.sin(t * 9 + k), 0.62) for k in (3, 0, 1, 2, 4)))
    else: out += platter(470, 1405, 1.0, pieces(0.95 if t < c.st(4) else 0.7)) + sparkles(470, 1340, t, 8, 230, (1 - c.u(cut + 0.8, cut + 1.3)) * c.u(cut, cut + 0.2))
    if t < c.st(1): out += word(540, 460, "SMALL PIECES!", 1.0 * c.u(cut, cut + 0.3), "#E24D8A", 3 * math.sin(t * 5))
    if c.st(1) <= t < eat + 0.6:
        tx, ty = tip(bx, by, bs, lift)
        q = c.u(eat - 0.1, eat + 0.35)
        gulp = c.u(eat + 0.3, eat + 0.6)
        out += slice_(lerp(tx, bx - 26 * bs, q), lerp(ty, by - 14 * bs, q), 1.0 * c.u(c.st(1), c.st(1) + 0.3) * (1 - gulp), 12 * math.sin(t * 6))
    if c.st(1) <= t < c.st(2): out += thought(430, 740, 1.2 * c.u(c.st(1) + 1.6, c.st(1) + 2.0), g(0, 20, 0.62, elephant(0, 0, 1, "o", True, lift=0.3).replace("#A3AEBB", "#7CC46C").replace("#8C97A5", "#5DAE50")), tail=1)
    if c.st(2) <= t < eat: out += word(540, 460, "ONE BITE", 1.1 * c.u(c.st(2) + 0.4, c.st(2) + 0.7), "#4E9A47", 3 * math.sin(t * 5))
    if eat <= t < c.st(4): out += word(540, 460, "CRUNCH!", 1.35 * c.u(eat, eat + 0.15), "#4E9A47", 6 * math.sin(t * 9))
    if t >= c.st(4): out += word(540, 460, "YUM!", 1.35 * c.u(c.st(4), c.st(4) + 0.25), RAIN[1], 5 * math.sin(t * 7)) + confetti(t, 14)
    return out + tilly(c, 560, 1560, 0.6, f=6 if c.op("TILLY") else 3)
def s6(c):
    t = c.t
    munch = t >= c.st(3)
    left = 1 - 1.0 * c.u(c.st(3), c.en(3))
    out = meadow(t)
    belly = c.u(c.st(4) + 0.3, c.st(4) + 0.9)
    m = c.st(3) <= t < c.st(4)
    chew = abs(math.sin(t * 9)) * 10 if m else 0
    burp = lerp(c.st(5), c.en(5), 0.55)
    kw = dict(arms="wide" if belly > 0 or c.op("MO") else ((-60, 80 - 6 * chew), (70, 80 - 5 * chew)) if m else "down")
    out += mo(c, 200, 1195 + chew, 1.12, face="grin", extra=(rainbow(0, 92, 46, 7, op=1, on=1, grow=belly) if belly > 0 else ""), rot=4 * math.sin(t * 5) if belly > 0 else 0, **kw)
    out += tilly(c, 530, 1295 + chew * 0.6, 0.75, f=6 if c.op("TILLY") else 3, flip=c.st(2) <= t < c.st(3) or t < c.st(2) and c.op("MO") > 0)
    lift = 0.55 + 0.45 * math.sin(t * 6) if m else 0.35 + 0.12 * math.sin(t * 3)
    out += bongo(c, 880, 1225 + chew - (30 * c.u(burp, burp + 0.1) * (1 - c.u(burp + 0.2, burp + 0.5))), 0.8, "grin", True, lift=lift, look=6)
    out += table() + platter(540, 1405, 0.95, pieces(left))
    if m:
        for k in range(5):
            p = (t * 0.7 + k / 5) % 1
            ex, ey = ((200, 1140), (560, 1260), (860, 1190))[k % 3]
            out += piece("roygp"[k], lerp(540, ex, p), lerp(1380, ey, p) - 300 * p * (1 - p), 1.0 - 0.6 * p, 200 * p)
        out += word(540, 480, "MUNCH CRUNCH!", 0.95 * c.u(c.st(3) + 0.8, c.st(3) + 1.1), "#4E9A47", 5 * math.sin(t * 9))
    if c.st(1) <= t < c.st(3):
        out += thought(490, 720, 1.3 * c.u(c.st(1) + 0.4, c.st(1) + 0.8), monkey(0, 0, 0.6, "up", "grin", rot=t * 200) + piece("r", 120 * math.cos(t * 3), 90 * math.sin(t * 3), 0.8) , tail=-0.7)
        if t >= c.st(2): out += f'<path d="M350 590 L630 850" stroke="{RAIN[0]}" stroke-width="{22 * c.u(c.st(2), c.st(2) + 0.2):.0f}" stroke-linecap="round"/>' + word(850, 500, "LATER!", 0.95 * c.u(c.en(2) - 0.9, c.en(2) - 0.6), RAIN[0], 4 * math.sin(t * 6))
    if t < c.st(1): out += word(540, 480, "SIT AND CHEW", 0.95 * c.u(1.0, 1.3), "#4FA3E0", 3 * math.sin(t * 4))
    if c.st(4) <= t < c.st(5): out += sparkles(210, 1190, t, 8, 210, belly) + word(540, 480, "RAINBOW TUMMY!", 0.9 * belly, "#9A6BD6", 4 * math.sin(t * 6))
    if t >= burp: out += word(620, 760, "BURP!", 1.3 * c.u(burp, burp + 0.12), "#F2A93B", 7 * math.sin(t * 10))
    return out + badge(540, 240, 3, "SIT", c.u(0.1, 0.6))
def s7(c):
    t = c.t
    ans, think = t >= c.st(3), c.st(2) <= t < c.st(3)
    j = abs(math.sin(t * 7)) * 22 if ans else 0
    mid = lerp(c.st(1), c.en(1), 0.36)
    out = meadow(t)
    if t < c.st(1): out += big_q(540, 560, "?", 1.1 * c.u(0.4, 0.8) + 0.05 * math.sin(t * 6)) + rainbow(540, 960, 280, 24, grow=c.u(0.6, 1.4))
    a, b = c.u(c.st(1), c.st(1) + 0.3), c.u(mid, mid + 0.3)
    def card(x, num, body, s, dim, col):
        return g(x, 700, s, f'<g opacity="{dim}"><rect x="-225" y="-290" width="450" height="600" rx="46" fill="#fff" stroke="{col}" stroke-width="14"/>{body}<circle cy="-290" r="62" fill="{col}"/><text y="-266" font-family="sans-serif" font-weight="bold" font-size="70" fill="#fff" text-anchor="middle">{num}</text></g>') if s > 0 else ""
    lick = '<rect x="-190" y="-190" width="380" height="180" rx="30" fill="#9FDCFF"/><g fill="#fff"><ellipse cx="-70" cy="-90" rx="70" ry="26"/><ellipse cx="-40" cy="-112" rx="44" ry="28"/><ellipse cx="100" cy="-130" rx="52" ry="20"/></g>' + monkey(0, 135, 0.74, "wide", "o") + f'<path d="M4 100 Q74 104 74 40 V{-60 + 34 * math.sin(t * 8):.0f}" stroke="#E46A6A" stroke-width="22" fill="none" stroke-linecap="round"/>'
    eat = rainbow(0, 0, 180, 20) + platter(0, 170, 0.72, pieces(1.0))
    out += card(280, 1, lick, a, 0.45 if ans else 1, "#4FA3E0") + card(800, 2, eat, b * (1 + (0.06 * abs(math.sin(t * 6)) if ans else 0)), 1, "#4E9A47" if ans else "#4FA3E0")
    if think: out += "".join(f'<circle cx="{480 + 60 * k}" cy="1070" r="{12 + 8 * abs(math.sin(t * 4 + k)):.0f}" fill="#4FA3E0"/>' for k in range(3))
    if ans: out += sparkles(800, 700, t, 9, 300) + word(540, 240, "NUMBER 2!", 1.1 * c.u(c.st(3), c.st(3) + 0.3), "#4E9A47", 3 * math.sin(t * 5))
    out += bongo(c, 850, 1410 - j, 0.85, "grin", True, lift=0.8 if ans else 0.35 + 0.15 * math.sin(t * 3), look=6)
    out += mo(c, 220, MOY + 30 - j, 1.05, "up" if ans else ("hug" if think else "down"), "grin", rot=5 * math.sin(t * 3) if think else 0)
    return out + tilly(c, 520, 1570, 0.5)
def s8(c):
    t = c.t
    j = abs(math.sin(t * 3)) * 18
    out = meadow(t) + rainbow(540, 1250, 420, 28, grow=c.u(0.1, 1.2))
    for k in range(5):
        out += food(k, 540 + 185 * math.cos(math.pi * (1 - k / 4)), 1190 - 190 * math.sin(math.pi * (1 - k / 4)) + 10 * math.sin(t * 4 + k), 0.72, 8 * math.sin(t * 3 + k))
    out += mo(c, 190, MOY + 10 - j, 1.05, pose("down", "wave", 0.5 + 0.5 * math.sin(t * 5)), "grin")
    return out + bongo(c, 890, 1400 - j * 0.7, 0.8, "grin", True, lift=0.6 + 0.4 * math.sin(t * 3), look=-6) + tilly(c, 530, 1545, 0.55)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8]
