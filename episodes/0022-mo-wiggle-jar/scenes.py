"""Scene animations for episode 22: Mo and the Wiggle Jar. Each function draws one scene at time c.t (seconds)."""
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
def hop(t, on, a=22, f=7): return abs(math.sin(t * f)) * a if on else 0
def meadow(t):
    return background("day", t) + tree(15, 1260, 0.6, True, 2 * math.sin(t * 1.4)) + tree(1070, 1240, 0.5, False, 2 * math.sin(t * 1.4 + 1))
SLOTS = [(-62, 118), (62, 118), (0, 50), (-66, -18), (66, -18), (0, -80)]
def jar(x, y, s, n, t, falls=(), glow=0.0, rot=0):
    """The wiggle jar with n settled stars; falls is a list of 0..1 progress values for the next stars dropping in."""
    b = burst(0, 20, 0.95 + 0.04 * math.sin(t * 6)) if glow > 0 else ""
    b += '<path d="M-95 -150 Q-150 -130 -150 -70 L-150 130 Q-150 180 -100 180 L100 180 Q150 180 150 130 L150 -70 Q150 -130 95 -150 Z" fill="#F4FBFF" stroke="#7DB9DE" stroke-width="10"/>'
    for k in range(n): b += g(*SLOTS[k], 1, star(0, 0, 1.15), rot=6 * math.sin(t * 4 + k))
    for j, p in enumerate(falls):
        if 0 < p and n + j < 6:
            sx, sy = SLOTS[n + j]
            b += g(lerp(0, sx, p), lerp(-330, sy, p * p), 1, star(0, 0, 1.15), rot=200 * (1 - p))
    b += '<rect x="-110" y="-172" width="220" height="30" rx="15" fill="#FF9F68" stroke="#DE7A40" stroke-width="5"/><path d="M-120 -60 L-120 90" stroke="#fff" stroke-width="14" stroke-linecap="round" opacity="0.9"/>'
    return g(x, y, s, b, rot=rot)
def falls(c, i, count=1):
    """Star drop progress during line i, one after another."""
    return [clamp((c.t - c.st(i) - 0.35 * k) / 0.45) for k in range(count)]
def log(x, y):
    return (f'<g transform="translate({x},{y})"><rect x="-400" y="-48" width="800" height="96" rx="48" fill="#9C6B3C" stroke="#7A5230" stroke-width="6"/>'
            '<path d="M-300 -14 h180 M-60 14 h210 M200 -12 h110" stroke="#7A5230" stroke-width="7" stroke-linecap="round"/>'
            '<ellipse cx="368" cy="0" rx="30" ry="44" fill="#E3BE8C" stroke="#7A5230" stroke-width="6"/><ellipse cx="368" cy="0" rx="14" ry="22" fill="none" stroke="#B98A55" stroke-width="5"/></g>')
def run_pair(c, th):
    """Mo and Bongo running round the tree. Returns (behind tree, in front of tree)."""
    back, front = "", ""
    for who, a in (("mo", th), ("bongo", th - 1.5)):
        x, y = 560 + 340 * math.sin(a), 1350 + 75 * math.cos(a)
        left, s = math.cos(a) < 0, 1 + 0.1 * math.cos(a)
        h = hop(c.t, True, 24, 11)
        if who == "mo": art = mo(c, x, y - h, 0.85 * s, "flapA" if math.sin(c.t * 11) > 0 else "flapB", "grin", walk=c.t * 15)
        else: art = bongo(c, x, y + 10 - h, 0.72 * s, "grin", left, lift=0.7 + 0.3 * math.sin(c.t * 8), walk=c.t * 15)
        if left: back += art
        else: front = front + art
    return back, front

# ---- scenes ----
def s0(c):
    t = c.t
    out = meadow(t) + jar(540, 930, 1.0, 6, t, rot=5 * math.sin(t * 5)) + sparkles(540, 930, t, 7, 260)
    out += mo(c, 220, MOY - hop(t, True, 40), 1.15, "flapA" if math.sin(t * 7) > 0 else "flapB", "grin")
    out += bongo(c, 850, 1390 - hop(t + 0.2, True, 30), 0.9, "grin", True, lift=0.7 + 0.3 * math.sin(t * 7))
    return out + tilly(c, 530, 1540, 0.7)
def s1(c):
    t = c.t
    sit = c.st(3) + 0.25 * (c.en(3) - c.st(3))
    slide = c.u(sit + 0.25, c.en(3) - 0.2)
    wob = 2.5 * math.exp(-3 * max(0, t - c.en(3) + 0.2)) * math.sin(t * 18) if slide >= 1 else 0
    tilt = 11 * c.u(sit, sit + 0.3) + wob
    out = background("day", t) + tree(15, 1260, 0.6, True, 2 * math.sin(t * 1.4))
    out += '<ellipse cx="540" cy="1520" rx="95" ry="60" fill="#B8B2A7" stroke="#8D877C" stroke-width="6"/>'
    mx = lerp(290, 480, slide)
    on = mo(c, mx, 1290 + (3 * math.sin(t * 2)), 1.1, "up" if 0 < slide < 1 else "down", "o" if sit < t < c.en(3) + 0.4 else "smile", look=8 if t >= c.st(2) else 3 * math.sin(t), rot=-8 * math.sin(math.pi * slide))
    up = c.u(c.en(2), sit)
    if t >= sit: on += bongo(c, 765, 1262, 0.9, "grin", True, lift=0.4 + 0.2 * math.sin(t * 4))
    out += f'<g transform="rotate({tilt:.2f} 540 1430)">{on}{log(540, 1430)}</g>'
    if t < sit:
        ar = c.u(0.3, c.en(1))
        x = lerp(1300, 900, ar) - 135 * up
        y = 1390 - 128 * up - 90 * math.sin(math.pi * up)
        out += bongo(c, x, y - hop(t, c.op("BONGO") > 0, 14), 0.9, "grin", True, lift=0.35 + 0.25 * math.sin(t * 5), walk=t * 9 if ar < 1 else None)
    if t < c.st(2): out += g(290, 830, 0.85 * c.u(c.st(1), c.st(1) + 0.3), '<circle r="130" fill="#fff" stroke="#9C6B3C" stroke-width="12"/><g transform="scale(0.24) rotate(-12)">' + log(0, 0) + '</g>')
    if sit <= t < c.st(4): out += word(540, 820, "CREAK!", 1.3 * c.u(sit, sit + 0.15), "#9C6B3C", 6 * math.sin(t * 9))
    ti = c.u(c.st(3), c.st(4))
    out += tilly(c, lerp(-170, 190, ti), 1575, 0.75, walk=t * 9 if 0 < ti < 1 else None)
    if t >= c.st(4): out += word(540, 820, "WHEEE!", 1.2 * c.u(c.st(4), c.st(4) + 0.2), "#4E9A47", 4 * math.sin(t * 6)) 
    return out
def s2(c):
    t = c.t
    out = meadow(t)
    talk = c.op("MO") > 0
    happy = t >= c.st(4)
    out += mo(c, 230, MOY - hop(t, talk or happy, 14), 1.2, pose("down", "wide", 0.5 + 0.5 * math.sin(t * 6)) if talk else "down", "o" if c.st(2) <= t < c.st(3) else "smile")
    out += bongo(c, 870, 1370 - hop(t, happy, 16), 0.85, "grin", True, lift=0.35 + 0.2 * math.sin(t * 3))
    out += tilly(c, 530, 1490, 0.95, f=6 if c.op("TILLY") else 3)
    d = c.en(1) - c.st(1)
    if c.st(1) <= t < c.st(2):
        bone = '<path d="M-60 0 H60" stroke="#E9DFC8" stroke-width="34"/><g fill="#E9DFC8"><circle cx="-68" cy="-18" r="24"/><circle cx="-68" cy="18" r="24"/><circle cx="68" cy="-18" r="24"/><circle cx="68" cy="18" r="24"/></g>'
        arm = f'<path d="M-70 55 L20 55 L45 -45" stroke="{BROWN}" stroke-width="36" stroke-linecap="round" stroke-linejoin="round" fill="none"/><ellipse cx="-25" cy="28" rx="36" ry="{22 + 7 * math.sin(t * 6):.0f}" fill="{BROWN}"/><circle cx="46" cy="-52" r="27" fill="{LIGHT}"/>'
        for k, (f, art, lab, col) in enumerate(((0.52, heart(0, 24, 1.7 + 0.2 * math.sin(t * 8)), "HEART", "#E24D8A"), (0.64, arm, "MUSCLES", "#8B5A2B"), (0.78, g(0, 0, 1, bone, rot=-25 + 8 * math.sin(t * 5)), "BONES", "#8C97A5"))):
            a = c.st(1) + f * d
            out += g(200 + 340 * k, 620, c.u(a, a + 0.3), f'<circle r="140" fill="#fff" stroke="{col}" stroke-width="12"/>{art}' + word(0, 190, lab, 0.62, col))
    if c.st(2) <= t < c.st(4):
        p = c.u(c.st(2) + 0.3, c.st(2) + 0.7)
        face = f'<circle r="190" fill="#fff" stroke="#4FA3E0" stroke-width="18"/>' + "".join(f'<circle cx="{150 * math.sin(k * math.pi / 6):.0f}" cy="{-150 * math.cos(k * math.pi / 6):.0f}" r="9" fill="{DARK}"/>' for k in range(12))
        face += f'<path d="M0 0 V-125" stroke="#E24D4D" stroke-width="14" stroke-linecap="round" transform="rotate({360 * c.u(c.st(2) + 0.6, c.en(2)):.0f})"/><circle r="15" fill="{DARK}"/>'
        out += g(540, 600, p, face) + word(540, 890, "1 HOUR A DAY", 1.0 * p, "#4FA3E0", 2 * math.sin(t * 5))
    if happy:
        p = c.u(c.st(4), c.st(4) + 0.4)
        a = c.st(4) + 0.55 * (c.en(4) - c.st(4))
        out += jar(540, 600, 1.15 * p, 0, t, rot=3 * math.sin(t * 4))
        q = c.u(a, a + 0.3)
        out += g(210, 600, q, star(0, 0, 2.2 + 0.15 * math.sin(t * 6))) + word(540, 890, "10 MINUTES = 1 STAR", 0.85 * q, "#F2A93B")
    return out
def s3(c):
    t = c.t
    r0, r1 = c.en(1) - 0.2, c.st(3)
    out = meadow(t)
    tr = tree(560, 1340, 0.85, True, 3 * math.sin(t * 2))
    if t < r1:
        th = -0.1 + 4.4 * max(0, t - r0)
        if t < r0:
            lean = c.u(c.st(1), c.st(1) + 0.4)
            out += tr + mo(c, 526, 1425 - hop(t, t > c.st(1), 20), 0.94, "down" if t < c.st(1) else "up", "smile" if t < c.st(1) else "grin")
            out += bongo(c, 215 + 30 * lean, 1420 - hop(t, c.op("BONGO") > 0, 20), 0.72, "grin", lift=0.25 + 0.65 * lean)
        else:
            b, f = run_pair(c, th)
            out += b + tr + f
        if c.st(1) <= t < c.st(2): out += word(780, 940, "TAG!", 1.3 * c.u(c.st(1), c.st(1) + 0.2), "#E24D8A", 7 * math.sin(t * 9))
    else:
        puff = 8 * math.sin(t * 9)
        out += tr
        hb = 1.0 + 0.3 * abs(math.sin(t * 6))
        out += mo(c, 300, 1360, 1.25, ((-95, 90 + puff), (95, 90 + puff)), "grin", extra=heart(0, 75, hb))
        out += bongo(c, 850, 1400 + puff * 0.6, 0.88, "grin", True, lift=0.3 + 0.1 * math.sin(t * 9))
        if t < c.st(5):
            for k in range(3): out += word((250, 560, 840)[k], (830, 930, 830)[k], "BOOM", 0.8 * c.u(c.st(3) + 1.0 + 0.35 * k, c.st(3) + 1.2 + 0.35 * k), "#E24D8A", 6 * math.sin(t * 9 + k))
    out += tilly(c, *((850, 1540, 0.62) if t < r1 else (575, 1530, 0.68)), f=6 if c.op("TILLY") else 3)
    out += jar(540, 500, 0.85, 0, t, falls(c, 5, 2) if t >= c.st(5) else ())
    return out + badge(540, 210, 1, "HEART PUMP", c.u(0.1, 0.6))
def s4(c):
    t = c.t
    thud = c.st(2) + 0.1
    sh = 16 * math.exp(-4 * (t - thud)) * math.sin(t * 45) if t > thud else 0
    out = f'<g transform="translate(0,{sh:.1f})">' + meadow(t)
    up = c.u(c.st(2) - 0.55, c.st(2) - 0.25) * (1 - clamp((t - thud + 0.2) / 0.2))
    frog = t >= c.st(0) + 1.5
    boing = math.sin(math.pi * clamp((t - thud) / 0.8)) * 210 if t > thud else 0
    out += mo(c, 235, MOY - boing - hop(t, t > c.st(3) or (frog and t < c.st(1)), 34), 1.15, "up" if boing > 5 else (((-80, 130), (80, 130)) if frog else "down"), "o" if boing > 5 else "grin")
    bj = 250 * up + hop(t, frog and not (c.st(2) - 0.6 < t < c.st(3)), 40, 6)
    if t > thud and t < thud + 0.7:
        q = (t - thud) / 0.7
        out += "".join(f'<ellipse cx="{820 + k * (90 + 130 * q):.0f}" cy="1570" rx="{50 + 30 * q:.0f}" ry="26" fill="#fff" opacity="{0.9 * (1 - q):.2f}"/>' for k in (-2, -1, 1, 2))
    out += bongo(c, 820, 1380 - bj, 0.95, "grin", True, lift=0.5 + 0.4 * math.sin(t * 6))
    tj = (boing * 0.5) + hop(t, frog and t < c.st(1), 24)
    out += tilly(c, 520, 1545 - tj, 0.72, f=6 if c.op("TILLY") else 3) + '</g>'
    if c.st(1) <= t < c.st(2) - 0.3: out += word(600, 920, "RIBBIT!", 1.2 * c.u(c.st(1), c.st(1) + 0.2), "#4E9A47", 6 * math.sin(t * 9))
    if thud <= t < c.st(3): out += word(560, 960, "THUD!", 1.5 * c.u(thud, thud + 0.12), "#F2A93B", 6 * math.sin(t * 12))
    out += jar(540, 560, 1.0, 2, t, falls(c, 4) if t >= c.st(4) else (), rot=sh * 0.4)
    return out + badge(540, 210, 2, "PLAY STRONG", c.u(0.1, 0.6))
def s5(c):
    t = c.t
    d = c.en(1) - c.st(1)
    hi = c.u(c.st(1) + 0.05 * d, c.st(1) + 0.2 * d)
    lo = c.u(c.st(1) + 0.55 * d, c.st(1) + 0.72 * d) * (1 - c.u(c.st(2), c.st(2) + 0.4))
    hi *= 1 - c.u(c.st(1) + 0.42 * d, c.st(1) + 0.52 * d)
    out = meadow(t)
    drink = c.st(4) + 0.9 <= t
    arms = pose(pose("down", ((-60, -215), (60, -215)), hi), ((-52, 165), (52, 165)), lo)
    mx = lerp(240, 400, c.u(c.st(3) - 0.3, c.st(3) + 0.2) * (1 - c.u(c.st(4), c.st(4) + 0.5)))
    if c.st(3) <= t < c.st(4): arms = ((-95, 110), (135, 95 + 12 * math.sin(t * 9)))
    extra = ""
    if drink:
        lift = 0.5 + 0.5 * math.sin(t * 2.5)
        arms = ((-95, 110), (62, lerp(50, 5, lift)))
        extra = g(62, lerp(30, -18, lift), 1, '<path d="M-26 -38 L26 -38 L20 38 L-20 38 Z" fill="#E4F5FF" stroke="#7DB9DE" stroke-width="5"/><path d="M-23 -12 L23 -12 L18 34 L-18 34 Z" fill="#6FC3F2"/>')
    monk = mo(c, mx, MOY - 25 + 25 * lo - 15 * hi, 1.2, arms, "grin", look=8 if t >= c.st(2) else 0, extra=extra)
    srch = c.st(2) <= t < c.st(4)
    out += bongo(c, 830, 1375 + 15 * lo - 18 * hi, 0.98, "o" if srch and not c.op("BONGO") and t < c.st(3) else "grin", True, lift=max(hi, 0.05 + 0.05 * math.sin(t * 5)) if t < c.st(4) else 0.3 + 0.2 * math.sin(t * 3), look=-5 * math.sin(t * 4) if srch else 6)
    out += monk + tilly(c, 530, 1530, 0.68, f=6 if c.op("TILLY") else 3)
    if 0.05 < hi: out += word(540, 900, "UP HIGH", 1.1 * hi, "#4FA3E0")
    if 0.05 < lo: out += word(540, 900, "DOWN LOW", 1.1 * lo, "#4E9A47")
    if c.st(3) <= t < c.st(4):
        dd = c.en(3) - c.st(3)
        for k in range(3): out += word(330 + 210 * k, 920, str(k + 1), 1.0 * c.u(c.st(3) + 0.17 * k * dd, c.st(3) + 0.17 * k * dd + 0.15), "#F2A93B", 5 * math.sin(t * 7 + k))
    if c.st(4) <= t: out += word(540, 920, "REST + SIP", 1.05 * c.u(c.st(4) + 0.3, c.st(4) + 0.6), "#4FA3E0", 2 * math.sin(t * 4))
    out += jar(540, 560, 1.0, 3, t, falls(c, 4) if t >= c.st(5) else ())
    return out + badge(540, 210, 3, "STRETCH", c.u(0.1, 0.6))
def s6(c):
    t = c.t
    ar = c.u(0, 0.9)
    dance = t >= c.st(3)
    f = math.sin(t * 7)
    out = meadow(t)
    mx = lerp(-200, 250, ar)
    marm = ("flapA" if f > 0 else "flapB") if dance else None
    out += mum(c, mx + (25 * f if dance else 0), 1320 - hop(t, dance, 30), 1.25, arms=marm, face="grin" if dance else "smile", walk=t * 9 if ar < 1 else None)
    out += mo(c, 590 - (25 * f if dance else 0), 1390 - hop(t, dance or c.op("MO") > 0, 32 if dance else 12), 1.0, ("flapB" if f > 0 else "flapA") if dance else "down", "grin", look=-7, rot=9 * f if dance else 0)
    out += bongo(c, 900 + (15 * f if dance else 0), 1400 - hop(t + 0.2, dance, 26), 0.72, "grin", True, lift=0.6 + 0.4 * f if dance else 0.3 + 0.1 * math.sin(t * 3))
    out += tilly(c, 420, 1545, 0.58, f=8 if dance else 3)
    if c.st(1) <= t < c.st(2): out += big_q(590, 1010, "?", 0.8 * c.u(c.st(1), c.st(1) + 0.3))
    if c.st(2) <= t < c.st(3): out += word(590, 980, "IT COUNTS!", 1.0 * c.u(c.st(2), c.st(2) + 0.3), "#4E9A47", 3 * math.sin(t * 6))
    pl = c.st(3) + 0.55 * (c.en(3) - c.st(3))
    fl = [clamp((t - pl - 0.35 * k) / 0.45) for k in range(2)]
    full = fl[1] >= 1
    if full: out += confetti(t, 16)
    out += jar(540, 560, 1.15, 4, t, fl, glow=1.0 if full else 0, rot=4 * math.sin(t * 7) if dance else 0)
    if full: out += word(540, 950, "1 HOUR!", 1.2 * c.u(c.st(4) + 0.9, c.st(4) + 1.2), "#E24D8A", 4 * math.sin(t * 6))
    return out
def s7(c):
    t = c.t
    ans, think = t >= c.st(2), c.st(1) <= t < c.st(2)
    out = meadow(t)
    if not ans:
        p = c.u(0.3, 0.7)
        out += jar(540, 620, 1.35 * p, 0, t, rot=3 * math.sin(t * 3)) + big_q(540, 640, "?", 1.0 * p + 0.06 * math.sin(t * 6))
        if think: out += "".join(f'<circle cx="{480 + 60 * k}" cy="980" r="{12 + 8 * abs(math.sin(t * 4 + k)):.0f}" fill="#4FA3E0"/>' for k in range(3))
    else:
        p = c.u(c.st(2), c.st(2) + 0.3)
        out += confetti(t, 14) + jar(540, 560, 1.2 * p, 6, t, glow=1.0 if p > 0.9 else 0, rot=4 * math.sin(t * 5)) + word(540, 950, "1 HOUR A DAY", 1.1 * p, "#4FA3E0", 3 * math.sin(t * 5))
    wig = t >= c.st(3)
    out += mo(c, 240, MOY + 10 - hop(t, ans, 30), 1.15, ("flapA" if math.sin(t * 9) > 0 else "flapB") if wig else ("up" if ans else "down"), "grin", rot=10 * math.sin(t * 10) if wig else (5 * math.sin(t * 3) if think else 0))
    out += bongo(c, 830, 1380 - hop(t + 0.2, ans, 24), 0.95, "grin", True, lift=0.7 + 0.3 * math.sin(t * 8) if ans else 0.35 + 0.2 * math.sin(t * 5))
    return out + tilly(c, 530, 1540, 0.62)
def s8(c):
    t = c.t
    out = meadow(t) + jar(540, 1120, 0.95, 6, t, rot=4 * math.sin(t * 4)) + sparkles(540, 1120, t, 7, 230)
    out += mo(c, 205, MOY - hop(t, True, 34, 5), 1.1, "flapA" if math.sin(t * 5) > 0 else "flapB", "grin")
    out += bongo(c, 870, 1390 - hop(t + 0.3, True, 24, 5), 0.85, "grin", True, lift=0.6 + 0.4 * math.sin(t * 5))
    return out + tilly(c, 530, 1510, 0.72)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8]
