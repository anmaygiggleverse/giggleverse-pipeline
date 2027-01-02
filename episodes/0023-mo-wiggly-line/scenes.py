"""Scene animations for episode 23: Mo and the Wiggly Line. Each function draws one scene at time c.t (seconds)."""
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
G = 1545  # ground line for the characters' feet
def hop(t, on, a=22, f=7): return abs(math.sin(t * f)) * a if on else 0
def meadow(t, trees=True):
    return background("day", t) + (tree(15, 1260, 0.6, True, 2 * math.sin(t * 1.4)) if trees else "") + tree(1070, 1240, 0.5, False, 2 * math.sin(t * 1.4 + 1))
def cup(x, y, s=1.0, full=1.0, rot=0):
    """A mango smoothie in a clear cup; full is 0..1."""
    top = lerp(44, -34, full); w = lerp(25, 35, full)
    b = '<path d="M10 -40 L26 -112 L46 -118" stroke="#FF6FA8" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M-38 -48 L38 -48 L27 48 L-27 48 Z" fill="#F4FBFF" stroke="#7DB9DE" stroke-width="6" stroke-linejoin="round"/>'
    if full > 0.02: b += f'<path d="M{-w:.0f} {top:.0f} L{w:.0f} {top:.0f} L24 44 L-24 44 Z" fill="#FFB32E"/>'
    return g(x, y, s, b, rot=rot)
def mango(x, y, s=1.0):
    return g(x, y, s, '<ellipse rx="34" ry="27" fill="#FFB32E" transform="rotate(-20)"/><ellipse cx="14" cy="-6" rx="16" ry="13" fill="#FF8A4C" opacity="0.6"/><path d="M-4 -26 q14 -22 30 -12 q-12 16 -30 12" fill="#4E9A47"/>')
def duck(x, y, s=1.0, flip=True, t=0.0, walk=False, baby=True, open_=0.0):
    """A duck whose feet are at y. Faces right unless flipped."""
    col, k = ("#FFD93B" if baby else "#FFFFFF"), (12 * math.sin(t * 14) if walk else 0)
    b = (f'<path d="M{-14 + k} -20 v18 h20 M{18 - k} -20 v18 h20" stroke="#F28C28" stroke-width="9" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
         f'<path d="M-50 -62 L-88 -92 L-66 -38 Z" fill="{col}" stroke="#D9B64A" stroke-width="4"/><ellipse cx="0" cy="-58" rx="62" ry="46" fill="{col}" stroke="#D9B64A" stroke-width="4"/>'
         f'<ellipse cx="-12" cy="-58" rx="32" ry="20" fill="#F7C52B" opacity="0.55" transform="rotate({14 * math.sin(t * (14 if walk else 3)):.0f} 10 -58)"/>'
         f'<circle cx="36" cy="-126" r="42" fill="{col}" stroke="#D9B64A" stroke-width="4"/><circle cx="48" cy="-136" r="8" fill="{DARK}"/><circle cx="51" cy="-139" r="3" fill="#fff"/>'
         f'<path d="M72 -128 L112 {-120 - 8 * open_:.0f} L74 -114 Z" fill="#F28C28"/><path d="M72 -116 L102 {-112 + 16 * open_:.0f} L72 -106 Z" fill="#DE7416"/>')
    return g(x, y + bob(t, 3, 2), s, b, flip, rot=6 * math.sin(t * 14) if walk else 0)
def stand(c, face="smile", arms=None):
    """Mum's smoothie stand at the left edge, with Mum behind the counter."""
    t = c.t
    out = '<rect x="22" y="960" width="18" height="590" fill="#9C6B3C"/><rect x="292" y="960" width="18" height="590" fill="#9C6B3C"/>'
    out += mum(c, 165, 1235 + bob(t, 2.5, 4), 0.85, arms=arms, face=face)
    out += '<rect x="10" y="1340" width="312" height="34" rx="12" fill="#B98A55"/><rect x="24" y="1374" width="284" height="176" fill="#E3BE8C" stroke="#9C6B3C" stroke-width="6"/>'
    out += mango(166, 1464, 1.7)
    for k in range(6): out += f'<path d="M{54 * k} 900 h54 v80 a27 27 0 0 1 -54 0 Z" fill="{"#FF8A4C" if k % 2 == 0 else "#fff"}" stroke="#DE7A40" stroke-width="4"/>'
    return out
# characters standing on the ground line, facing the stand (left)
def L_tilly(c, x, s=0.5, dy=0, **k): return tilly(c, x, G - 100 * s + dy, s, True, **k)
def L_mo(c, x, s=0.75, dy=0, arms="down", face="smile", **k): return mo(c, x, G - 200 * s + dy, s, arms, face, look=k.pop("look", -8), **k)
def L_bongo(c, x, s=0.62, dy=0, face="grin", swish=None, **k):
    y = G - 215 * s + dy
    out = ""
    if swish is not None:
        ex, ey = swish; sx, sy = x + 130 * s, y + 50 * s
        out = f'<path d="M{sx:.0f} {sy:.0f} Q{(sx + ex) / 2:.0f} {max(sy, ey) + 50:.0f} {ex:.0f} {ey:.0f}" stroke="#8C97A5" stroke-width="13" fill="none" stroke-linecap="round"/><circle cx="{ex:.0f}" cy="{ey:.0f}" r="19" fill="#5F6875"/><circle cx="{ex + 13:.0f}" cy="{ey - 9:.0f}" r="12" fill="#5F6875"/>'
    b = bongo(c, x, y, s, face, True, lift=k.pop("lift", 0.15 + 0.08 * math.sin(c.t * 3)), **k)
    return b + out
def head(x, y, col, s=1.0):
    return g(x, y, s, f'<circle r="42" fill="{col}" stroke="#fff" stroke-width="6"/><circle cx="-14" cy="-6" r="6" fill="{DARK}"/><circle cx="14" cy="-6" r="6" fill="{DARK}"/><path d="M-14 12 Q0 26 14 12" stroke="{DARK}" stroke-width="5" fill="none" stroke-linecap="round"/>')
LINE = ["#4E9A47", "#A3AEBB", "#FFD93B"]
def arrow(x, y, s=1.0, col="#E24D8A"):
    return g(x, y, s, f'<path d="M-24 -90 H24 V-20 H58 L0 50 L-58 -20 H-24 Z" fill="{col}" stroke="#fff" stroke-width="8" stroke-linejoin="round"/>')

# ---- scenes ----
def s0(c):
    t = c.t
    w = lambda k: 34 * math.sin(t * 5 - k * 1.1)
    out = meadow(t) + sparkles(540, 960, t, 7, 300)
    out += cup(540, 940, 1.7, 1, 8 * math.sin(t * 4))
    out += duck(120, 1545 + w(0), 0.95, True, t, True)
    out += tilly(c, 330, 1470 + w(1), 0.62, True, walk=t * 9)
    out += bongo(c, 610, 1400 + w(2), 0.82, "grin", True, lift=0.6 + 0.3 * math.sin(t * 6), walk=t * 9)
    return out + mo(c, 900, 1380 + w(3), 0.98, "flapA" if math.sin(t * 6) > 0 else "flapB", "grin", look=-8, walk=t * 9)
def s1(c):
    t = c.t
    z = c.st(1) + 0.62 * (c.en(1) - c.st(1)); p = c.u(z, z + 0.7)
    there = p >= 1
    out = meadow(t, False) + stand(c, "o" if there and t < c.st(3) else "smile", "wave" if t < c.st(1) else None)
    sq = 14 * math.sin(math.pi * clamp((t - z - 0.3) / 0.9))
    out += duck(512 + sq, G, 0.8, True, t, open_=1 if there and t < c.st(2) + 0.5 else 0)
    out += L_tilly(c, 715 + sq, face="o" if there and t < c.st(3) else "smile")
    out += L_bongo(c, 940 + sq * 0.5, dy=-hop(t, c.op("BONGO") > 0, 12), face="o" if there and t < c.st(3) else "grin")
    if t >= z:
        x = lerp(1250, 350, p)
        if not there:
            out += "".join(f'<path d="M{x + 130 + 20 * k:.0f} {1380 + 50 * k} h{150 - 20 * k}" stroke="#fff" stroke-width="14" stroke-linecap="round" opacity="0.85"/>' for k in range(3))
        out += L_mo(c, x, 0.82, 25 - hop(t, c.op("MO") > 0, 24), "up" if c.op("MO") > 0 or c.st(2) <= t < c.en(2) else "down", "grin", walk=t * 22 if not there else None, rot=-12 * math.sin(math.pi * p), look=-8 if t < c.st(3) else 8)
        if t < c.st(2): out += word(640, 850, "ZOOM!", 1.4 * c.u(z, z + 0.15), "#E24D8A", 5 * math.sin(t * 9))
    if c.st(2) <= t < c.st(3): out += word(470, 850, "I'M FIRST!", 1.1 * c.u(c.st(2), c.st(2) + 0.2), "#8B5A2B", 4 * math.sin(t * 7))
    if t >= c.st(4): out += thought(560, 820, 0.85 * c.u(c.st(4), c.st(4) + 0.3), cup(0, 20, 1.5, 1, 6 * math.sin(t * 5)))
    return out
def s2(c):
    t = c.t
    talk, sorry = c.op("MO") > 0, c.st(1) <= t < c.st(2)
    out = meadow(t)
    out += mo(c, 230, MOY - hop(t, t >= c.st(3), 14), 1.2, pose("down", "hug", 0.9) if sorry and t < c.st(1) + 1.6 else (pose("down", "wide", 0.5 + 0.5 * math.sin(t * 6)) if talk else "down"), "o" if t < c.st(1) else "smile")
    out += bongo(c, 870, 1370 - hop(t, t >= c.st(3), 16), 0.85, "grin", True, lift=(0.6 + 0.3 * math.sin(t * 6)) if t >= c.st(3) else 0.3 + 0.15 * math.sin(t * 3))
    out += tilly(c, 530, 1490, 0.95, f=6 if c.op("TILLY") else 3)
    if t < c.st(1):
        p = c.u(c.st(0) + 0.3, c.st(0) + 0.7)
        for k, col in enumerate(LINE): out += g(290 + 250 * k, 700 + 10 * math.sin(t * 4 + k), p, '<circle r="105" fill="#fff" stroke="#4FA3E0" stroke-width="10"/>' + cup(38, 18, 0.9) + head(-38, 5, col, 0.85))
    if sorry: out += big_q(540, 720, "?", 1.1 * c.u(c.st(1) + 1.2, c.st(1) + 1.5) + 0.05 * math.sin(t * 6))
    if c.st(2) <= t < c.st(3):
        d = c.en(2) - c.st(2)
        rows = (head(-45, 0, LINE[1]) + arrow(50, 15, 0.75), head(-85, 0, LINE[0]) + head(85, 0, LINE[1]) + '<path d="M-28 0 H28 M-28 0 l12 -12 M-28 0 l12 12 M28 0 l-12 -12 M28 0 l-12 12" stroke="#E24D8A" stroke-width="9" stroke-linecap="round"/>',
                f'<circle r="68" fill="#fff" stroke="#F2A93B" stroke-width="12"/><path d="M0 0 V-46" stroke="{DARK}" stroke-width="9" stroke-linecap="round" transform="rotate({t * 120 % 360:.0f})"/><path d="M0 0 H30" stroke="{DARK}" stroke-width="9" stroke-linecap="round"/>')
        for k, (f, lab, col) in enumerate(((0.0, "END", "#4FA3E0"), (0.28, "SPACE", "#E24D8A"), (0.68, "WAIT", "#F2A93B"))):
            a = c.st(2) + f * d
            out += g(200 + 340 * k, 680, c.u(a, a + 0.3), f'<circle r="150" fill="#fff" stroke="{col}" stroke-width="12"/>{rows[k]}' + word(0, 190, f"{k + 1} {lab}", 0.7, col))
    if t >= c.st(3):
        p = c.u(c.st(3), c.st(3) + 0.4)
        cols = ["#4E9A47", "#A3AEBB", "#FFD93B", "#F2CFA5", "#86CF6E", "#FF9F68"]
        body = "".join(head(390 - 150 * k, 55 * math.sin(t * 5 - k * 0.9), cols[k], 1.75) for k in range(5, -1, -1))
        y0 = 55 * math.sin(t * 5)
        body += f'<path d="M462 {y0 + 14:.0f} h46 l22 -14 m-22 14 l22 14" stroke="#E24D4D" stroke-width="9" fill="none" stroke-linecap="round"/>'
        out += g(540, 760, p * 0.9, body)
    return out
def s3(c):
    t = c.t
    w = c.u(c.st(1), c.en(1) + 0.15); x = lerp(-150, 890, w)
    out = meadow(t)
    out += L_tilly(c, 190, 0.66, f=6 if c.op("TILLY") else 3)
    sw = (745 + 22 * math.sin(t * 5), 1400 + 14 * math.sin(t * 10))
    if c.st(3) <= t < c.st(4): sw = (745 + 35 * math.sin(t * 9), 1310 + 20 * math.sin(t * 18))
    out += L_bongo(c, 540, 0.95, -hop(t, c.op("BONGO") > 0, 12), swish=sw, lift=0.2 + 0.2 * math.sin(t * 3))
    if t >= c.st(1):
        out += L_mo(c, x, 1.0, 30 * math.sin(math.pi * clamp(w)), "wave" if c.op("MO") > 0 else "down", "smile", walk=t * 11 if w < 1 else None, look=8 if w < 1 else -8)
    if t < c.st(1) or t >= c.st(4): out += arrow(890, 1080 + 16 * math.sin(t * 6), 1.1 * (c.u(0.9, 1.2) if t < c.st(1) else c.u(c.st(4), c.st(4) + 0.3)))
    if t < c.st(1): out += word(880, 920, "THE END", 0.75 * c.u(0.9, 1.2), "#E24D8A")
    if c.st(2) <= t < c.st(3): out += big_q(890, 980, "?", 0.85 * c.u(c.st(2), c.st(2) + 0.3))
    if c.st(3) <= t < c.st(4): out += word(700, 900, "THE END OF ME!", 0.8 * c.u(c.st(3) + 1.3, c.st(3) + 1.6), "#8C97A5", 4 * math.sin(t * 7))
    if t >= c.st(4): out += word(600, 820, "IS THIS THE END?", 0.95 * c.u(c.st(4) + 2.0, c.st(4) + 2.3), "#4FA3E0", 2 * math.sin(t * 5))
    return out + badge(540, 210, 1, "FIND THE END", c.u(0.1, 0.6))
def s4(c):
    t = c.t
    d = c.en(1) - c.st(1)
    close = c.u(c.st(1), c.st(1) + 0.3 * d)
    tick = c.st(1) + 0.5 * d
    back = c.u(c.st(5) + 0.5, c.st(5) + 1.3)
    b = c.st(3)
    def wob(k):
        q = t - b - 0.18 * k
        return -15 * math.exp(-1.6 * q) * math.sin(q * 9) if q > 0 else 0
    x = lerp(lerp(900, 755, close), 925, back)
    out = meadow(t)
    mr, br, tr = wob(0), wob(1), wob(2)
    out += f'<g transform="rotate({tr:.2f} 190 {G})">' + L_tilly(c, 190, 0.66, f=6 if c.op("TILLY") else 3, face="o" if b <= t < c.st(4) else "smile") + '</g>'
    tickling = tick <= t < b
    my = G - 200 - 60
    sw = (x - 8 + 20 * math.sin(t * 16), my + 8 * math.sin(t * 9)) if tickling else (725 + 15 * math.sin(t * 4), 1420 + 8 * math.sin(t * 8))
    art_b = f'<g transform="rotate({br:.2f} 520 {G})">' + L_bongo(c, 520, 0.95, face="o" if b <= t < c.st(4) else "grin", swish=None if tickling else sw) + '</g>'
    laugh = c.st(2) <= t < b
    art_m = f'<g transform="rotate({mr:.2f} {x:.0f} {G})">' + L_mo(c, x, 1.0, -hop(t, laugh, 18, 12), "up" if laugh else ("wide" if b <= t < b + 1.2 else "down"), "grin" if tickling else ("o" if b <= t < c.st(4) else "smile"), rot=7 * math.sin(t * 14) if laugh else 0, walk=t * 10 if 0 < back < 1 or 0 < close < 1 else None) + '</g>'
    out += art_b + art_m
    if tickling:
        sx, sy = 645, 1390
        out += f'<path d="M{sx} {sy} Q{sx + 20} {sy - 130} {sw[0]:.0f} {sw[1]:.0f}" stroke="#8C97A5" stroke-width="13" fill="none" stroke-linecap="round"/><circle cx="{sw[0]:.0f}" cy="{sw[1]:.0f}" r="21" fill="#5F6875"/><circle cx="{sw[0] + 14:.0f}" cy="{sw[1] - 9:.0f}" r="13" fill="#5F6875"/>'
    if tick <= t < c.st(2): out += word(760, 960, "SWISH!", 1.1 * c.u(tick, tick + 0.2), "#8C97A5", 6 * math.sin(t * 9))
    if laugh: out += word(740, 930, "HEE HEE!", 1.1 * c.u(c.st(2), c.st(2) + 0.2), "#8B5A2B", 6 * math.sin(t * 11))
    if b <= t < c.st(4):
        for k, (wx, wy, tx) in enumerate(((800, 960, "BUMP!"), (500, 860, "BONK!"), (230, 1010, "BOING!"))): out += word(wx, wy, tx, 0.95 * c.u(b + 0.3 * k, b + 0.3 * k + 0.15), ("#E24D8A", "#F2A93B", "#4E9A47")[k], 6 * math.sin(t * 9 + k))
    if c.st(4) <= t < c.st(5):
        p = c.u(c.st(4), c.st(4) + 0.3)
        out += g(540, 780, p, '<rect x="-330" y="-120" width="660" height="240" rx="60" fill="#fff" stroke="#4E9A47" stroke-width="12"/>' + "".join(head(-210 + 210 * k, 0, LINE[k], 1.3) for k in range(3)) + "".join(f'<path d="M{x0 - 32} 0 H{x0 + 32}" stroke="#E24D8A" stroke-width="12" stroke-linecap="round" stroke-dasharray="2 20"/>' for x0 in (-105, 105)))
    if back > 0:
        q = c.u(c.st(5) + 1.2, c.st(5) + 1.6)
        out += word(540, 930, "A LITTLE SPACE", 0.9 * q, "#4E9A47", 2 * math.sin(t * 5)) + g(765, 1150, q, '<path d="M-60 0 H60 M-60 0 l22 -20 M-60 0 l22 20 M60 0 l-22 -20 M60 0 l-22 20" stroke="#E24D8A" stroke-width="14" fill="none" stroke-linecap="round"/>')
    return out + badge(540, 210, 2, "LEAVE SPACE", c.u(0.1, 0.6))
def s5(c):
    t = c.t
    d3 = c.en(3) - c.st(3)
    go = c.u(c.st(5) + 0.4, c.en(5)); mv = 0 < go < 1
    off = c.u(c.st(5) - 0.1, c.st(5) + 1.6)
    st_ = 130 * go
    step = hop(t, mv, 16, 8)
    out = meadow(t, False) + stand(c, arms="wave" if t >= c.st(5) else None)
    wig = c.st(1) <= t < c.st(2)
    out += L_tilly(c, 570 - st_, walk=t * 10 if mv else None, f=6 if c.op("TILLY") else 3)
    out += L_bongo(c, 785 - st_, dy=-hop(t, c.op("BONGO") > 0, 12) - step, face="o" if c.st(4) + 0.6 <= t < c.st(5) else "grin", walk=t * 10 if mv else None, lift=0.9 if c.st(4) + 0.6 <= t < c.st(5) else 0.2 + 0.1 * math.sin(t * 3))
    pt = c.st(4) <= t < c.st(5)
    out += L_mo(c, 990 - st_, 0.72, -step, ((-150, -10 + 8 * math.sin(t * 9)), (95, 110)) if pt else ("up" if wig else "down"), "grin" if pt else "smile", rot=9 * math.sin(t * 10) if wig else 0, walk=t * 10 if mv else None)
    dx = lerp(375, -160, off)
    out += duck(dx, G + 35 * clamp(off * 4), 0.8, True, t, off > 0) + (cup(dx - 75, G - 20, 0.6) if off > 0 else "")
    if wig: out += word(760, 930, "WIGGLE!", 1.0 * c.u(c.st(1), c.st(1) + 0.2), "#8B5A2B", 8 * math.sin(t * 10))
    if c.st(2) <= t < c.st(3):
        a = c.st(2) + 0.45 * (c.en(2) - c.st(2)); p = c.u(a, a + 0.3)
        out += g(610 + 60 * math.sin(t * 2), 830, p, '<path d="M70 70 L150 150" stroke="#8B5A2B" stroke-width="34" stroke-linecap="round"/><circle r="105" fill="#E4F5FF" stroke="#4FA3E0" stroke-width="18"/><ellipse rx="46" ry="34" fill="#A3AEBB"/>')
    if c.st(3) <= t < c.st(4):
        rock = '<path d="M-95 55 Q-105 -20 -40 -50 Q20 -75 70 -30 Q110 10 95 55 Z" fill="#A9A39A" stroke="#857F76" stroke-width="7"/>'
        rain = '<g fill="#98A4B3"><circle cx="-50" cy="-5" r="45"/><circle cx="10" cy="-30" r="55"/><circle cx="60" cy="0" r="42"/><rect x="-60" y="0" width="125" height="42" rx="20"/></g>' + "".join(f'<path d="M{-45 + 45 * k} {58 + 10 * math.sin(t * 9 + k):.0f} v22" stroke="#4FA3E0" stroke-width="9" stroke-linecap="round"/>' for k in range(3))
        out += thought(690, 850, 0.95 * c.u(c.st(3), c.st(3) + 0.25), rock if t < c.st(3) + 0.48 * d3 else rain, tail=0.4)
    if pt: out += word(690, 880, "IT'S YOU!", 1.2 * c.u(c.st(4) + 0.3, c.st(4) + 0.5), "#E24D8A", 5 * math.sin(t * 8))
    if t >= c.st(5): out += word(640, 900, "MOVE UP!", 1.1 * c.u(c.st(5) + 0.5, c.st(5) + 0.8), "#4E9A47", 3 * math.sin(t * 6))
    return out + badge(540, 210, 3, "WAIT NICELY", c.u(0.1, 0.6))
def s6(c):
    t = c.t
    run = c.u(c.st(0) + 0.8, c.en(0)); ret = c.u(c.st(2), c.en(2) - 0.5)
    out = meadow(t, False) + stand(c, "o" if run > 0.9 and t < c.st(1) else "smile")
    wv = c.st(1) <= t < c.st(2)
    out += L_tilly(c, 470, f=6 if c.op("TILLY") else 3) + L_bongo(c, 680, 0.58, lift=0.2 + 0.15 * math.sin(t * 3))
    out += L_mo(c, 865, 0.72, -hop(t, c.op("MO") > 0 or t >= c.st(3), 12), ((-95, 110), (140, -40 + 40 * math.sin(t * 8))) if wv else "down", "grin" if t >= c.st(3) else ("o" if run > 0.5 and t < c.st(1) else "smile"), look=-8 if t < c.st(2) else 8)
    x = lerp(lerp(1180, 345, run), 1020, ret); y = G + 40 * (1 - c.u(c.en(2) - 0.6, c.en(2)))
    hopin = 70 * math.sin(math.pi * clamp((t - c.en(2) + 0.6) / 0.6))
    out += duck(x, y - hopin, 0.62, not (0 < ret < 1), t, 0 < run < 1 or 0 < ret < 1, open_=1 if c.st(2) <= t < c.st(2) + 0.6 else 0)
    if wv: out += word(650, 900, "OVER HERE!", 1.0 * c.u(c.st(1) + 0.9, c.st(1) + 1.2), "#4FA3E0", 3 * math.sin(t * 6)) + arrow(1010, 1180 + 14 * math.sin(t * 6), 0.8 * c.u(c.st(1) + 0.9, c.st(1) + 1.2))
    if c.st(2) <= t < c.st(3): out += word(520, 900, "QUACK!", 1.1 * c.u(c.st(2), c.st(2) + 0.2), "#F28C28", 5 * math.sin(t * 9))
    if t >= c.st(3): out += g(690, 900, c.u(c.st(3), c.st(3) + 0.3), heart(0, 0, 2.4 + 0.2 * math.sin(t * 6)) + sparkles(0, -10, t, 6, 150))
    return out
def s7(c):
    t = c.t
    got = c.en(1) - 0.3
    have = t >= got
    out = meadow(t, False) + stand(c, "grin", "wave" if c.op("MUM") > 0 else ("offer" if c.st(1) < t < got else None))
    if t < got: out += cup(285, 1290, 0.75 * c.u(c.st(1), c.st(1) + 0.4))
    sip = t >= c.st(2)
    full = 1 - 0.75 * c.u(c.st(2), c.en(2)) if sip else 1
    extra = cup(-58, 30 - (22 if sip else 0), 0.95, full) if have else ""
    out += L_mo(c, 465, 0.9, 10 - hop(t, c.op("MO") > 0 or sip, 14), ((-58, 50 - (22 if sip else 0)), (95, 110)) if have else ("up" if c.op("MO") > 0 else "down"), "grin" if t >= c.st(1) else "smile", extra=extra)
    out += duck(665, G, 0.68, True, t)
    ar = c.u(c.st(3) - 0.5, c.st(3) + 0.9)
    bx = lerp(1250, 890, ar)
    if t >= c.st(3) - 0.5:
        out += L_bongo(c, bx, 0.72, -hop(t, c.op("BONGO") > 0, 12), lift=0.7, walk=t * 10 if ar < 1 else None, look=6)
        out += cup(bx - 106, G - 205, 0.8, 0, 18 * math.sin(t * 6))
        q = c.st(3) + 0.5 * (c.en(3) - c.st(3))
        out += big_q(890, 980, "?", 0.85 * c.u(q, q + 0.3))
    if c.st(0) <= t < c.st(1): out += word(620, 900, "YOUR TURN!", 1.1 * c.u(0.9, 1.2), "#E24D8A", 4 * math.sin(t * 6))
    if c.st(2) <= t < c.st(3): out += word(620, 900, "SLURP!", 1.3 * c.u(c.st(2), c.st(2) + 0.2), "#F2A93B", 6 * math.sin(t * 10))
    return out
def s8(c):
    t = c.t
    ans, think = t >= c.st(2), c.st(1) <= t < c.st(2)
    out = meadow(t)
    p = c.u(0.3, 0.7)
    brd = '<rect x="-450" y="-170" width="900" height="340" rx="60" fill="#fff" stroke="#4FA3E0" stroke-width="14"/>'
    brd += cup(-350, 20, 1.3) + "".join(head(-190 + 155 * k, 20 + 6 * math.sin(t * 4 + k), LINE[k], 1.3) for k in range(3))
    if ans:
        q = c.u(c.st(2), c.st(2) + 0.35)
        brd += head(lerp(520, 330, q), 20 - 60 * math.sin(math.pi * q), "#C98F55", 1.4) + arrow(330, -130 + 14 * math.sin(t * 7), 0.9 * q)
    else:
        brd += f'<circle cx="330" cy="20" r="62" fill="#FFF5D6" stroke="#E24D8A" stroke-width="9" stroke-dasharray="20 14"/><text x="330" y="50" font-family="sans-serif" font-weight="bold" font-size="84" fill="#E24D8A" text-anchor="middle">?</text>'
    out += g(540, 680, p, brd)
    if ans: out += confetti(t, 14) + word(540, 930, "AT THE END!", 1.1 * c.u(c.st(2), c.st(2) + 0.3), "#E24D8A", 3 * math.sin(t * 5))
    elif think: out += "".join(f'<circle cx="{480 + 60 * k}" cy="930" r="{12 + 8 * abs(math.sin(t * 4 + k)):.0f}" fill="#4FA3E0"/>' for k in range(3))
    tk = t >= c.st(3)
    out += mo(c, 240, MOY + 10 - hop(t, ans, 22), 1.15, pose("down", "hug", 0.6) if tk else ("up" if ans else "down"), "grin", rot=8 * math.sin(t * 12) if tk else (5 * math.sin(t * 3) if think else 0))
    out += bongo(c, 830, 1380 - hop(t + 0.2, ans, 20), 0.95, "grin", True, lift=0.7 + 0.3 * math.sin(t * 8) if ans else 0.35 + 0.2 * math.sin(t * 5))
    return out + tilly(c, 530, 1540, 0.62)
def s9(c):
    t = c.t
    out = meadow(t) + sparkles(540, 1080, t, 7, 260) + cup(540, 1090, 1.3, 1, 7 * math.sin(t * 4))
    out += duck(95, 1560 - hop(t, True, 18, 5), 0.85, True, t)
    out += tilly(c, 320, 1490 - hop(t + 0.15, True, 14, 5), 0.58, True)
    out += bongo(c, 610, 1400 - hop(t + 0.3, True, 24, 5), 0.8, "grin", True, lift=0.6 + 0.4 * math.sin(t * 5))
    return out + mo(c, 900, 1385 - hop(t + 0.45, True, 30, 5), 0.95, "flapA" if math.sin(t * 5) > 0 else "flapB", "grin", look=-8)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9]
