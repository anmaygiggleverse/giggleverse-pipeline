"""Scene animations for episode 21: Mo and the Happy Hug. Each function draws one scene at time c.t (seconds)."""
import math, re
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
MANGO = "#FFA62B"
def meadow(t):
    return background("day", t) + tree(15, 1260, 0.6, True, 2 * math.sin(t * 1.4)) + tree(1070, 1240, 0.5, False, 2 * math.sin(t * 1.4 + 1))
def hop(t, on, a=22, f=7): return abs(math.sin(t * f)) * a if on else 0
def tip(bx, by, bs, lift):
    """Where the end of Bongo's trunk is when he faces left."""
    return bx - lerp(70, 160, lift) * bs, by + lerp(120, -150, lift) * bs
def shell_tilly(c, x, y, s, out=0.0, flip=False, wob=0.0):
    """Tilly hiding in her shell; out goes 0 (only eyes peep out) to 1 (head right out)."""
    G1, G2, SK = "#4E9A47", "#3C7D37", "#A8D08D"
    hx, hy = lerp(70, 190, out), lerp(0, -60, out)
    b = "".join(f'<ellipse cx="{x_}" cy="{lerp(56, 78, out):.0f}" rx="25" ry="20" fill="{SK}"/>' for x_ in (-80, -30, 25, 70))
    head = (f'<path d="M80 30 Q{lerp(80, 150, out):.0f} 10 {hx - 15 * out:.0f} {hy + 30 * out:.0f}" stroke="{SK}" stroke-width="36" stroke-linecap="round" fill="none"/>'
            f'<g transform="translate({hx:.1f},{hy:.1f})"><circle r="52" fill="{SK}"/>' + eyes(-12, 14, 6, False, c.blink(0.4), 12)
            + f'<g transform="translate(4,0)">{mouth("smile", 16, c.op("TILLY"), 0.7)}</g><circle cx="-28" cy="10" r="8" fill="#F4A6A6" opacity="0.6"/></g>')
    body = (f'<path d="M-130 60 Q-120 -90 0 -95 Q120 -90 130 60 Z" fill="{G1}" stroke="{G2}" stroke-width="6"/>'
            f'<path d="M-40 -60 L40 -60 L60 0 L0 40 L-60 0 Z M-40 -60 L-90 -30 M40 -60 L90 -30 M-60 0 L-125 20 M60 0 L125 20 M0 40 L0 60" fill="none" stroke="{G2}" stroke-width="6"/>'
            f'<rect x="-135" y="50" width="270" height="22" rx="11" fill="{G2}"/>')
    b += head + body
    if out < 0.35:
        b += f'<ellipse cx="84" cy="14" rx="44" ry="36" fill="#22401F"/><g transform="translate(84,0)">{eyes(10, 17, 3 * math.sin(c.t * 5), False, c.blink(0.4), 12)}</g>'
        if c.op("TILLY") > 0.12: b += f'<ellipse cx="84" cy="36" rx="11" ry="{3 + 8 * c.op("TILLY"):.1f}" fill="#E46A6A"/>'
    return g(x, y + 20 * s * (1 - out), s, b, flip, wob)
def hug_trunk(x, y, s, path, flip):
    """A trunk drawn in front of whoever is being hugged."""
    return g(x, y, s, f'<path d="{path}" stroke="#7F8A98" stroke-width="48" fill="none" stroke-linecap="round"/><path d="{path}" stroke="#A3AEBB" stroke-width="40" fill="none" stroke-linecap="round"/>', flip)
def bongo_body(c, x, y, s, face="grin", flip=False, **k):
    """Bongo without his trunk, so the trunk can be drawn later on top of a friend."""
    return re.sub(r'<path d="M60 -20 C[^"]*" stroke="#A3AEBB" stroke-width="40"[^>]*/>', "", bongo(c, x, y, s, face, flip, **k))
def mango(x, y, s=1.0, rot=0, bite=False):
    b = f'<path d="M-52 10 Q-50 -46 6 -50 Q58 -46 54 4 Q46 52 -4 52 Q-46 50 -52 10 Z" fill="{MANGO}" stroke="#D97F12" stroke-width="5"/><path d="M-30 6 Q-26 -26 2 -32" stroke="#FFD98A" stroke-width="10" fill="none" stroke-linecap="round"/><path d="M4 -50 Q14 -84 50 -80 Q42 -52 4 -50 Z" fill="#4E9A47"/>'
    if bite: b += '<circle cx="40" cy="22" r="24" fill="#FFE08A"/>'
    return g(x, y, s, b, rot=rot)
STICKY = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * 0.8:.0f}" fill="{MANGO}"/>' for x, y, r in ((-44, -44, 12), (42, -38, 14), (12, -18, 9), (-14, 60, 13), (18, 92, 10)))
def drips(x, y, t, n=3):
    return "".join(f'<path d="M0 -14 Q12 4 0 10 Q-12 4 0 -14 Z" transform="translate({x + 26 * (k - 1)},{y + 150 * ((t * 0.7 + k / n) % 1):.0f}) scale(1.5)" fill="{MANGO}"/>' for k in range(n))
def splat(x, y, p):
    """Mango juice flying outwards; p goes 0 to 1."""
    if p <= 0: return ""
    out = f'<g opacity="{clamp(2.2 - 2 * p):.2f}">'
    for k in range(14):
        a, r = k * 6.283 / 14, (110 + 45 * (k % 3)) * ease(min(1, p * 1.6))
        out += f'<circle cx="{x + r * math.cos(a):.0f}" cy="{y + r * math.sin(a) + 70 * p * p:.0f}" r="{12 + 5 * (k % 3)}" fill="{MANGO if k % 2 else "#FFD166"}"/>'
    return out + "</g>"
def speech(x, y, s, txt, col, tail=1):
    """A round speech bubble with one short word."""
    fs = 84 if len(txt) <= 4 else 62
    return g(x, y, s, f'<path d="M{40 * tail} 80 L{95 * tail} 165 L{95 * tail - 90 * tail} 90 Z" fill="#fff" stroke="{col}" stroke-width="10" stroke-linejoin="round"/><ellipse rx="185" ry="100" fill="#fff" stroke="{col}" stroke-width="10"/><path d="M{44 * tail} 76 L{80 * tail} 130 L{14 * tail} 88 Z" fill="#fff"/>'
                      f'<text y="{fs * 0.36:.0f}" font-family="sans-serif" font-weight="bold" font-size="{fs}" fill="{col}" text-anchor="middle">{txt}</text>')
def hug_pair(c, x, y, s=0.95, squeeze=0.0):
    """Bongo (facing left) giving Tilly a gentle trunk hug."""
    out = bongo_body(c, x + 230 * s, y - 60 * s, s, "grin", True, look=6)
    out += tilly(c, x - 40 * s, y + 60 * s, 0.95 * s)
    q = 6 * math.sin(c.t * 4) + 10 * squeeze
    return out + hug_trunk(x + 230 * s, y - 60 * s, s, f"M60 -20 C130 -40 210 {-10 + q:.0f} 300 {40 + q:.0f} C370 {80 + q:.0f} 400 130 370 170", True)

# ---- scenes ----
def s0(c):
    t = c.t
    out = meadow(t) + mo(c, 215, MOY - 90 - hop(t, True, 18, 4), 1.15, pose("down", "wave", 0.5 + 0.5 * math.sin(t * 5)), "grin")
    out += hug_pair(c, 620, 1440, 1.0)
    return out + "".join(heart(430 + 170 * k, 1130 - 200 * ((t * 0.4 + k / 3) % 1), 1.2) for k in range(3))
def s1(c):
    t = c.t
    run0, run1, pop = c.st(1), c.en(2), c.st(3) + 0.1
    hid = c.u(pop, pop + 0.15)
    out = background("day", t) + tree(15, 1260, 0.6, True, 2 * math.sin(t * 1.4)) + tree(970, 1330, 1.05, True, 2 * math.sin(t * 2))
    mj = hop(t, c.op("MO") > 0, 14)
    out += mo(c, 190, 1250 - mj, 1.05, pose("down", "wave", 0.5 + 0.5 * math.sin(t * 6)) if c.op("MO") else "down", "o" if pop < t < c.st(5) else "smile")
    if t < run0:
        q = 8 * math.sin(t * 5)
        out += bongo_body(c, 765, 1390, 0.9, "grin", False, look=6)
        out += hug_trunk(765, 1390, 0.9, f"M60 -20 C140 {-60 + q:.0f} 230 {-70 + q:.0f} 310 {-30 + q:.0f}", False)
        out += "".join(heart(910 + 60 * k, 1130 - 190 * ((t * 0.5 + k / 3) % 1), 1.0) for k in range(3))
    else:
        u = c.u(run0 + 0.3, run1)
        bx = lerp(765, 860, clamp(math.sin(math.pi * min(1, u * 1.3)))) if u < 0.77 else lerp(765, 780, u)
        moving = t < run1
        lift = 0.8 + 0.2 * math.sin(t * 9) if t < pop else (0.3 + 0.1 * math.sin(t * 3) if not c.op("BONGO") else 0.6 + 0.2 * math.sin(t * 6))
        out += bongo(c, bx, 1390 - hop(t, moving or c.op("BONGO") > 0, 26, 10), 0.9, "grin" if t < pop else "o", True, lift=lift, look=6, walk=t * 16 if moving else None)
        if moving: out += "".join(f'<ellipse cx="{bx + 180 + 45 * k}" cy="{1570 - 20 * ((t * 3 + k * 0.4) % 1):.0f}" rx="{34 - 6 * k}" ry="20" fill="#fff" opacity="0.7"/>' for k in range(3))
    shake = 5 * math.sin(t * 30) if pop < t < pop + 0.5 else 0
    out += shell_tilly(c, 340 + shake, 1500, 1.0, 1 - hid) if t >= pop else tilly(c, 340, 1500, 1.0)
    if run0 <= t < run1: out += word(540, 620, "HUG TIME!", 1.2 * c.u(run0, run0 + 0.25), "#E24D8A", 5 * math.sin(t * 7))
    if pop <= t < c.st(4): out += word(400, 1010, "POP!", 1.3 * c.u(pop, pop + 0.15), "#4E9A47", 6 * math.sin(t * 9))
    if t >= c.st(4):
        p = c.u(c.st(4) + 0.5, c.st(4) + 0.9)
        rock = '<path d="M-110 60 Q-120 -20 -50 -60 Q30 -90 80 -40 Q120 0 110 60 Z" fill="#B8B2A7" stroke="#8D877C" stroke-width="7"/><path d="M-50 -20 L-20 5 L-35 30" stroke="#8D877C" stroke-width="6" fill="none"/>'
        out += thought(620, 780, 1.0 * p, rock, tail=0.7) + big_q(850, 590, "?", 0.6 * p + 0.04 * math.sin(t * 6))
    return out
def s2(c):
    t = c.t
    d = c.en(0) - c.st(0)
    outv = c.u(c.st(0) + 0.35 * d, c.st(0) + 0.6 * d)
    out = meadow(t)
    out += mo(c, 190, 1250 - hop(t, c.op("MO") > 0, 14), 1.1, pose("down", "wide", 0.5 + 0.5 * math.sin(t * 6)) if c.op("MO") else "down", "o" if t < c.st(0) + 0.6 * d else "smile")
    sad = c.st(1) <= t < c.st(2)
    out += bongo(c, 800, 1370 - hop(t, t >= c.st(4), 16), 0.95, "smile" if not t >= c.st(2) else "grin", True, lift=0.12 + 0.12 * math.sin(t * 4) if sad else 0.4 + 0.15 * math.sin(t * 3), look=6)
    out += shell_tilly(c, 400, 1500, 1.0, 0.0, wob=4 * math.sin(t * 9)) if outv <= 0 else (shell_tilly(c, 400, 1500, 1.0, outv) if outv < 1 else tilly(c, 400, 1500, 1.0, f=6 if c.op("TILLY") else 3))
    if sad: out += word(620, 760, "SORRY", 1.0 * c.u(c.st(1), c.st(1) + 0.3), "#8C97A5", 3 * math.sin(t * 4))
    if c.st(2) <= t < c.st(3):
        p = c.u(c.en(2) - 1.5, c.en(2) - 1.1)
        out += word(540, 760, "ASK FIRST", 1.15 * p, "#4FA3E0", 3 * math.sin(t * 5))
    if t >= c.st(3):
        p, q = c.u(c.st(3) + 0.3, c.st(3) + 0.7), c.u(c.en(3) - 1.3, c.en(3) - 0.9)
        out += g(320, 700, 1.0 * p, '<circle r="140" fill="#fff" stroke="#FF6FA8" stroke-width="12"/>' + heart(0, 22, 2.0 + 0.15 * math.sin(t * 6)))
        out += g(760, 700, 1.0 * q, '<circle r="140" fill="#fff" stroke="#F2A93B" stroke-width="12"/>' + mango(0, 12, 1.35, 6 * math.sin(t * 5)))
        if t >= c.st(4): out += sparkles(540, 720, t, 8, 330, c.u(c.st(4), c.st(4) + 0.3))
    return out
def s3(c):
    t = c.t
    out = meadow(t)
    h0 = c.en(3) + 0.05
    if t < h0:
        wait = c.st(2) <= t < c.st(3)
        dd = c.en(2) - c.st(2)
        wig = wait and c.st(2) + 0.3 * dd < t < c.st(2) + 0.62 * dd
        x = 830 + (22 * math.sin(t * 16) if wig else 0)
        lift = 0.55 + 0.3 * math.sin(t * 5) if c.op("BONGO") else (0.15 if wait and not wig else 0.35 + 0.1 * math.sin(t * 3))
        out += bongo(c, x, 1380 - hop(t, wig, 14, 12), 0.95, "grin", True, lift=lift, look=6)
        out += tilly(c, 330, 1500, 1.0, f=6 if c.op("TILLY") else 3)
        if c.st(1) <= t < c.st(3): out += speech(700, 850, 1.05 * c.u(c.st(1) + 0.3, c.st(1) + 0.6), "HUG?", "#E24D8A", 1)
        if wait:
            p = c.u(c.st(2), c.st(2) + 0.3)
            a = (t - c.st(2)) * 200
            out += g(330, 850, p, f'<circle r="115" fill="#fff" stroke="#4FA3E0" stroke-width="14"/><path d="M0 0 V-70" stroke="{DARK}" stroke-width="12" stroke-linecap="round" transform="rotate({a:.0f})"/><path d="M0 0 V-44" stroke="#E24D4D" stroke-width="12" stroke-linecap="round" transform="rotate({a / 6:.0f})"/><circle r="11" fill="{DARK}"/>')
        if t >= c.st(3): out += speech(420, 1080, 1.05 * c.u(c.st(3), c.st(3) + 0.25), "YES!", "#4E9A47", 1)
        if t < c.st(1):
            for k, (lab, f) in enumerate((("ASK", 0.35), ("WAIT", 0.65))):
                a = c.st(0) + f * (c.en(0) - c.st(0))
                out += word(320 + 440 * k, 700, lab, 1.15 * c.u(a, a + 0.3), ["#E24D8A", "#4FA3E0"][k], 3 * math.sin(t * 5 + k))
    else:
        out += hug_pair(c, 540, 1440, 1.15, 0.5 * math.sin(t * 3))
        out += "".join(heart(250 + 145 * k, 1130 - 420 * ((t * 0.35 + k * 0.37) % 1), 1.1 + 0.4 * (k % 2)) for k in range(5))
    return out + badge(540, 240, 1, "ASK + WAIT", c.u(0.1, 0.6))
def s4(c):
    t = c.t
    out = meadow(t)
    eat = 10 * abs(math.sin(t * 5)) if not c.op("MO") else 0
    mx, my = 250, MOY - 70
    out += mo(c, mx, my, 1.25, ((-95, 110), (62, 20 - eat)), "smile", extra=STICKY)
    out += mango(mx + 80, my + 12 - eat * 1.2, 1.0, 5 * math.sin(t * 5), bite=True) + drips(mx + 80, my + 70, t)
    sad = c.st(3) <= t < c.st(4)
    happy = t >= c.st(4) + 1.0
    out += bongo(c, 840, 1360 - hop(t, happy, 20), 0.95, "grin" if happy or t < c.st(2) else "smile", True, lift=0.05 + 0.05 * math.sin(t * 3) if sad else (0.55 + 0.3 * math.sin(t * 5) if c.op("BONGO") or happy else 0.3 + 0.1 * math.sin(t * 3)), look=6)
    out += tilly(c, 520, 1535, 0.72, f=6 if c.op("TILLY") else 3)
    if t < c.st(1): out += word(540, 720, "NO IS OKAY", 1.1 * c.u(c.st(0) + 1.6, c.st(0) + 1.9), "#4E9A47", 3 * math.sin(t * 5))
    if c.st(1) <= t < c.st(3): out += speech(740, 850, 1.0 * c.u(c.st(1) + 0.3, c.st(1) + 0.6), "HUG?", "#E24D8A", 1)
    if c.st(2) <= t < c.st(3): out += speech(330, 800, 1.0 * c.u(c.st(2), c.st(2) + 0.25), "NO, THANKS", "#4FA3E0", -1).replace('font-size="62"', 'font-size="50"')
    if sad: out += big_q(760, 800, "?", 0.9 * c.u(c.st(3), c.st(3) + 0.3) + 0.04 * math.sin(t * 6), "#8C97A5")
    if t >= c.st(4):
        p = c.u(c.st(4) + 0.2, c.st(4) + 0.6)
        out += word(540, 650, "FRIENDS!", 1.25 * p, "#E24D8A", 4 * math.sin(t * 6)) + "".join(heart(330 + 210 * k, 960 - 120 * ((t * 0.5 + k / 3) % 1), 1.2 * p) for k in range(3))
    return out + badge(540, 240, 2, "NO IS OKAY", c.u(0.1, 0.6))
def s5(c):
    t = c.t
    hit = c.st(3) + 0.72 * (c.en(3) - c.st(3))
    out = meadow(t)
    dance = t >= c.st(5) + 0.45 * (c.en(5) - c.st(5))
    wave = t >= c.st(5) and not dance
    r = c.u(c.st(1), c.st(1) + 0.5) if t < c.st(4) else 1 - c.u(c.st(4), c.st(4) + 0.5)
    push = c.u(hit - 0.35, hit) * (1 - c.u(hit + 0.4, hit + 0.9))
    mx, my = 300 + 40 * push, MOY - 60 - hop(t, dance, 34, 8)
    arms = pose("down", ((-95, 110), (128, -92)), r)
    if wave: arms = ((-95, 110), (120 + 20 * math.sin(t * 12), -95))
    if dance: arms = "flapA" if math.sin(t * 9) > 0 else "flapB"
    out += mo(c, mx, my, 1.25, arms, "grin", extra=STICKY, rot=8 * math.sin(t * 9) if dance else 0)
    bx, bs = 860 - 190 * push + (18 * math.sin(t * 9) if dance else 0), 0.95
    by = 1360 - 60 * push - hop(t, dance or c.op("BONGO") > 0, 20)
    lift = lerp(0.35 + 0.1 * math.sin(t * 3), 0.92, c.u(c.st(3), hit)) if t < c.st(4) else (0.7 + 0.3 * math.sin(t * 9))
    if c.st(2) <= t < c.st(3): lift = 0.6 + 0.3 * math.sin(t * 6)
    out += bongo(c, bx, by, bs, "grin", True, lift=lift, look=6)
    tx, ty = tip(bx, by, bs, lift)
    if t >= hit: out += f'<circle cx="{tx:.0f}" cy="{ty:.0f}" r="22" fill="{MANGO}"/>' + (splat(515, 1170, (t - hit) / 1.0) if t < hit + 1.0 else "")
    out += tilly(c, 540, 1535, 0.7, f=9 if dance else (6 if c.op("TILLY") else 3))
    if hit <= t < c.st(4): out += word(570, 880, "SPLAT!", 1.35 * c.u(hit, hit + 0.15), "#F2A93B", 6 * math.sin(t * 9))
    if c.st(4) <= t < c.st(5): out += word(560, 850, "MANGO FIVE!", 1.15 * c.u(c.st(4) + 0.4, c.st(4) + 0.7), "#F2A93B", 4 * math.sin(t * 8))
    if c.st(1) <= t < c.st(2): out += word(540, 800, "HIGH FIVE?", 1.1 * c.u(c.st(1) + 0.4, c.st(1) + 0.7), "#4FA3E0", 3 * math.sin(t * 5))
    if wave: out += word(540, 750, "WAVE!", 1.2 * c.u(c.st(5), c.st(5) + 0.3), "#4FA3E0", 5 * math.sin(t * 8))
    if dance: out += word(540, 750, "DANCE!", 1.2, "#E24D8A", 7 * math.sin(t * 9)) + confetti(t, 12)
    return out + badge(540, 240, 3, "ANOTHER WAY", c.u(0.1, 0.6))
def s6(c):
    t = c.t
    d = c.en(3) - c.st(3)
    a, b, h = c.st(3) + 0.1 * d, c.st(3) + 0.36 * d, c.st(3) + 0.62 * d
    out = background("day", t) + tree(15, 1260, 0.6, True, 2 * math.sin(t * 1.4)) + tree(1000, 1290, 0.95, True, 2 * math.sin(t * 2))
    near = c.u(h, h + 0.6)
    mumx = lerp(lerp(-200, 220, c.u(0, 0.9)), 330, near)
    if near > 0:
        out += monkey(mumx, 1330, 1.25, ((-95, 90), (70, 60)), "smile", bow=True, c=MUMC, op=c.op("MUM"), look=8, blink=c.blink(2))
        mx = lerp(560, 455, near)
        out += mo(c, mx, 1400, 0.95, ((-85, 30), (85, 60)), "grin", look=-6, rot=-7 * near)
        out += f'<path d="M{mumx + 75:.0f} 1360 Q{mx + 40:.0f} 1350 {lerp(mumx + 90, mx + 60, near):.0f} 1440" stroke="{MUMC}" stroke-width="29" fill="none" stroke-linecap="round" opacity="{1 if near >= 1 else 0}"/>'
        if near >= 1: out += f'<circle cx="{mx + 60:.0f}" cy="1440" r="20" fill="{LIGHT}"/>'
        out += "".join(heart(300 + 100 * k, 1060 - 240 * ((t * 0.4 + k / 3) % 1), 1.3 * near) for k in range(3))
    else:
        out += mum(c, mumx, 1330, 1.25, walk=t * 9 if t < 0.9 else None)
        arms, rot = "down", 0
        if a <= t < b: arms = ((-95, 110), (120 + 20 * math.sin(t * 14), -95))
        elif b <= t: arms, rot = "wide", 12 * math.sin(t * 15)
        out += mo(c, 560, 1400 - hop(t, c.op("MO") > 0, 12), 0.95, arms, "o" if c.st(1) <= t < c.st(2) else "grin", look=-7, rot=rot)
        if a <= t < b: out += word(560, 1090, "WAVE", 0.85 * c.u(a, a + 0.2), "#4FA3E0", 4 * math.sin(t * 9))
        elif b <= t: out += word(560, 1090, "WIGGLE", 0.85 * c.u(b, b + 0.2), "#F2A93B", 8 * math.sin(t * 15))
    if c.st(2) <= t < c.st(3):
        dd = c.en(2) - c.st(2)
        for k, (lab, f, col) in enumerate((("YES", 0.42, "#4E9A47"), ("NO", 0.58, "#4FA3E0"), ("CHANGE", 0.72, "#E24D8A"))):
            s_ = c.st(2) + f * dd
            out += word((210, 480, 810)[k], 560, lab, 0.95 * c.u(s_, s_ + 0.2), col, 3 * math.sin(t * 5 + k))
    # Bongo comes back to hug his tree
    q = 8 * math.sin(t * 5)
    out += bongo_body(c, 800, 1390 - hop(t, c.op("BONGO") > 0, 10), 0.72, "grin", False, look=5) + hug_trunk(800, 1390, 0.72, f"M60 -20 C140 {-60 + q:.0f} 230 {-70 + q:.0f} 300 {-20 + q:.0f}", False)
    if t >= c.st(4): out += speech(820, 720, 0.95 * c.u(c.st(4) + 0.2, c.st(4) + 0.5), "YES?", "#4E9A47", 1) + sparkles(990, 900, t, 6, 130)
    return out + tilly(c, 880, 1575, 0.45, flip=True)
def s7(c):
    t = c.t
    ans, think = t >= c.st(2), c.st(1) <= t < c.st(2)
    d = c.en(2) - c.st(2)
    j = hop(t, ans)
    out = meadow(t)
    if not ans:
        p = c.u(0.3, 0.7)
        pic = ('<rect x="-330" y="-240" width="660" height="480" rx="50" fill="#fff" stroke="#4FA3E0" stroke-width="14"/>' + tortoise(-170, 100, 0.75, look=6, headbob=5 * math.sin(t * 3))
               + elephant(165, 50, 0.72, "grin", True, lift=0.6 + 0.3 * math.sin(t * 5), look=5) + heart(-10, -120, 1.4 + 0.15 * math.sin(t * 6)))
        out += g(540, 640, 1.15 * p, pic) + big_q(900, 340, "?", 0.8 * p + 0.05 * math.sin(t * 6))
        if think: out += "".join(f'<circle cx="{480 + 60 * k}" cy="1010" r="{12 + 8 * abs(math.sin(t * 4 + k)):.0f}" fill="#4FA3E0"/>' for k in range(3))
    else:
        for k, (lab, col, f) in enumerate((("ASK", "#E24D8A", 0), ("WAIT", "#4FA3E0", 0.15), ("NO? WAVE!", "#4E9A47", 0.6))):
            a = c.st(2) + d * f
            out += word(540, 400 + 205 * k, lab, 1.3 * c.u(a, a + 0.25), col, 3 * math.sin(t * 6 + k))
        out += confetti(t, 16)
    out += mo(c, 230, MOY + 10 - j, 1.15, pose("down", "wave", 0.5 + 0.5 * math.sin(t * 9)) if ans else "down", "grin", rot=5 * math.sin(t * 3) if think else 0)
    out += bongo(c, 830, 1380 - j, 0.95, "grin", True, lift=0.7 + 0.3 * math.sin(t * 8) if ans else (0.5 + 0.2 * math.sin(t * 5) if c.op("BONGO") else 0.2 + 0.1 * math.sin(t * 3)), look=6)
    return out + tilly(c, 520, 1525, 0.55)
def s8(c):
    t = c.t
    out = meadow(t) + "".join(heart(330 + 210 * k, 1090 - 150 * ((t * 0.35 + k / 3) % 1), 0.9) for k in range(3))
    out += mo(c, 215, MOY - 10 - hop(t, True, 18, 3), 1.1, pose("down", "wave", 0.5 + 0.5 * math.sin(t * 5)), "grin")
    return out + hug_pair(c, 640, 1435, 0.9, 0.5 * math.sin(t * 2))
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8]
