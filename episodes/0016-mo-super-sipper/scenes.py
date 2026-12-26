"""Scene animations for episode 16: Mo and the Super Sippers. Each function draws one scene at time c.t (seconds)."""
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
WATER, DEEP = "#6EC6F5", "#2E8FD0"
def meadow(t):
    """The sunny playing field."""
    out = background("day", t) + tree(70, 1290, 0.85, True, 2 * math.sin(t * 1.4)) + tree(1020, 1270, 0.7, False, 2 * math.sin(t * 1.4 + 1))
    for k in range(9):
        x, y = 50 + 122 * k, 1610 + 24 * (k % 3)
        out += f'<path d="M{x - 14} {y} l{-6 + 4 * math.sin(t * 2 + k):.0f} -30 M{x} {y} l{4 * math.sin(t * 2 + k):.0f} -40 M{x + 14} {y} l{6 + 4 * math.sin(t * 2 + k):.0f} -30" stroke="#3E9E4A" stroke-width="7" stroke-linecap="round"/>'
    return out
def drop(x, y, s=1.0, rot=0):
    return g(x, y, s, f'<path d="M0 -36 Q30 4 24 18 A25 25 0 0 1 -24 18 Q-30 4 0 -36 Z" fill="{WATER}" stroke="{DEEP}" stroke-width="5"/><path d="M-11 16 Q-10 26 0 29" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round"/>', rot=rot)
def buddy(x, y, s, t):
    """A smiling water drop."""
    return drop(x, y, 2.6 * s, 5 * math.sin(t * 4)) + g(x, y + 24 * s, s, eyes(-4, 18, 0, False, t % 3 < 0.12, 9) + mouth("grin", 24, 0, 0.6))
def rain(x, y0, y1, t, n=16, w=300, s=0.6):
    out = ""
    for k in range(n):
        ph = (t * 1.3 + k * 0.618) % 1
        out += drop(x + w * (((k * 0.37) % 1) - 0.5), lerp(y0, y1, ph), s)
    return out
def flower(x, y, s=1.0, up=1.0, t=0.0):
    """A potted flower: up 0 droops, up 1 stands tall and smiles."""
    hx, hy = lerp(118, 5 * math.sin(t * 2), up), lerp(-150, -270, up)
    b = f'<path d="M0 -80 Q{lerp(10, 0, up):.0f} {lerp(-290, -180, up):.0f} {hx:.0f} {hy:.0f}" stroke="#3E9E4A" stroke-width="14" fill="none" stroke-linecap="round"/>'
    ly = lerp(-85, -185, up)
    b += f'<path d="M0 -120 Q-40 {ly - 25:.0f} -76 {ly:.0f} Q-40 {ly + 35:.0f} 0 -120 Z M0 -120 Q40 {ly - 25:.0f} 76 {ly:.0f} Q40 {ly + 35:.0f} 0 -120 Z" fill="#4E9A47"/>'
    petals = "".join(f'<ellipse cx="0" cy="-44" rx="23" ry="33" fill="#FF8FBB" stroke="#E24D8A" stroke-width="4" transform="rotate({60 * k})"/>' for k in range(6))
    face = '<path d="M-14 -4 v3 M14 -4 v3" stroke="#3A2414" stroke-width="8" stroke-linecap="round"/>' + (f'<path d="M-13 9 Q0 23 13 9" stroke="#3A2414" stroke-width="5" fill="none" stroke-linecap="round"/>' if up > 0.5 else '<path d="M-10 16 Q0 8 10 16" stroke="#3A2414" stroke-width="5" fill="none" stroke-linecap="round"/>')
    b += g(hx, hy, 1.0, petals + '<circle r="32" fill="#FFD93B" stroke="#E0A800" stroke-width="4"/>' + face, rot=lerp(75, 0, up))
    b += '<path d="M-62 -84 H62 L46 0 H-46 Z" fill="#D9793F" stroke="#A9552A" stroke-width="6"/><rect x="-72" y="-102" width="144" height="30" rx="8" fill="#E88C52" stroke="#A9552A" stroke-width="6"/>'
    return g(x, y, s, b)
def can(x, y, s=1.0, rot=0, flip=False):
    """A watering can; the spout points right."""
    b = '<path d="M-60 -40 C-150 -70 -140 60 -60 40" stroke="#3A7F4A" stroke-width="16" fill="none"/><path d="M50 40 L130 -50" stroke="#4FA862" stroke-width="26"/><path d="M108 -74 L156 -36" stroke="#3A7F4A" stroke-width="22" stroke-linecap="round"/><rect x="-66" y="-62" width="132" height="130" rx="16" fill="#5FBF74" stroke="#3A7F4A" stroke-width="7"/><path d="M-40 -62 Q0 -112 40 -62" stroke="#3A7F4A" stroke-width="14" fill="none"/>'
    return g(x, y, s, b, flip, rot)
def cup(x, y, s=1.0, rot=0, fill=0.7):
    top = lerp(44, -44, fill)
    return g(x, y, s, f'<path d="M-36 -50 H36 L28 50 H-28 Z" fill="#fff" opacity="0.75"/><path d="M{-28 - 8 * (50 - top) / 100:.0f} {top:.0f} H{28 + 8 * (50 - top) / 100:.0f} L28 50 H-28 Z" fill="{WATER}"/><path d="M-36 -50 H36 L28 50 H-28 Z" fill="none" stroke="{DEEP}" stroke-width="6" stroke-linejoin="round"/>', rot=rot)
def bottle(x, y, s=1.0, rot=0, water=1.0, ban=False, cap=True):
    """A see-through water bottle, about 210 tall."""
    b = '<rect x="-44" y="-70" width="88" height="170" rx="20" fill="#fff" opacity="0.8"/>'
    if water > 0: b += f'<rect x="-40" y="{lerp(94, -56, water):.0f}" width="80" height="{lerp(0, 150, water):.0f}" rx="14" fill="{WATER}"/>'
    if ban: b += banana(4, 18, 1.0, 80)
    b += '<rect x="-44" y="-70" width="88" height="170" rx="20" fill="none" stroke="#2E8FD0" stroke-width="7"/><path d="M-26 -40 V20" stroke="#fff" stroke-width="8" stroke-linecap="round" opacity="0.8"/><rect x="-24" y="-94" width="48" height="26" fill="#fff" stroke="#2E8FD0" stroke-width="6"/>'
    if cap: b += '<rect x="-32" y="-120" width="64" height="32" rx="8" fill="#F2A93B" stroke="#C27F1A" stroke-width="5"/>'
    return g(x, y, s, b, rot=rot)
def ball(x, y, s=1.0, rot=0):
    return g(x, y, s, '<circle r="58" fill="#fff" stroke="#E24D4D" stroke-width="6"/><path d="M0 0 L-58 0 A58 58 0 0 1 -29 -50 Z M0 0 L29 -50 A58 58 0 0 1 58 0 Z M0 0 L29 50 A58 58 0 0 1 -29 50 Z" fill="#E24D4D"/><circle r="13" fill="#FFD93B"/>', rot=rot)
def tap(x, y, base, on=False, t=0.0):
    """An outdoor drinking-water tap on a post; the water comes out at (x, y)."""
    out = f'<rect x="{x + 88}" y="{y - 70}" width="40" height="{base - y + 70}" rx="10" fill="#B5813F" stroke="#7A5230" stroke-width="6"/><path d="M{x + 100} {y - 40} H{x + 14} Q{x} {y - 40} {x} {y - 24} V{y}" stroke="#9AA7B5" stroke-width="28" fill="none"/><path d="M{x + 48} {y - 50} V{y - 76} M{x + 20} {y - 80} H{x + 76}" stroke="#E24D4D" stroke-width="16" stroke-linecap="round"/>'
    return (f'<path d="M{x} {y} V{y + 50}" stroke="{WATER}" stroke-width="{13 + 2 * math.sin(t * 20):.1f}"/>' if on else "") + out
def hold(px, py, body):
    """Mo's right hand at (px, py) in his own space, drawn in front holding a prop. Use as mo(c, x, y, s, **hold(...))."""
    return dict(arms=((-95, 110), (px, py)), extra=body + limb(60, 20, px, py, BROWN, 22, LIGHT))
def sipping(t, prop="cup", fill=0.6):
    """Lift a cup or bottle to Mo's mouth."""
    k = 3 * math.sin(t * 7)
    return hold(64, -22 + k * 0.5, cup(38, -42 + k, 0.75, -38, fill) if prop == "cup" else bottle(68, -42 + k, 0.62, -68, fill, cap=False))
def puddle(x, y, w=1.0):
    return f'<ellipse cx="{x}" cy="{y}" rx="{170 * w:.0f}" ry="{30 * w:.0f}" fill="{WATER}" opacity="0.85"/><ellipse cx="{x - 40 * w:.0f}" cy="{y - 6 * w:.0f}" rx="{50 * w:.0f}" ry="{8 * w:.0f}" fill="#fff" opacity="0.6"/>' if w > 0 else ""

# ---- scenes ----
def s0(c):
    t = c.t
    j = abs(math.sin(t * 3)) * 18
    out = meadow(t) + buddy(540, 1010 + 14 * math.sin(t * 3), 1.5, t)
    out += mo(c, 210, MOY + 20 - j, 1.1, face="grin", **hold(130, -40 + 14 * math.sin(t * 6), cup(130, -84 + 14 * math.sin(t * 6), 0.85, 6 * math.sin(t * 6))))
    out += bongo(c, 870, 1410 - j * 0.6, 0.82, "grin", True, lift=0.6 + 0.4 * math.sin(t * 3), look=-6)
    return out + tilly(c, 530, 1540, 0.6) + "".join(drop(330 + 420 * k, 860 + 26 * math.sin(t * 3 + k * 2), 0.9) for k in (0, 1))
def s1(c):
    t = c.t
    u = c.u(0, c.en(0))
    run = t < c.en(0)
    hot = c.st(2) <= t
    out = meadow(t)
    out += flower(540, 1385, 0.95, 0.0, t)
    bx = lerp(520, 850, u) if run else 850
    out += bongo(c, bx, 1330 - (abs(math.sin(t * 9)) * 16 if run else 0), 0.75, "grin", not run, lift=0.4 + 0.3 * math.sin(t * 4), look=-6 if not run else 6, walk=t * 12 if run else None)
    mx = lerp(-60, 240, u)
    out += mo(c, mx, MOY + 30 - (abs(math.sin(t * 9 + 1)) * 20 if run else 0), 1.1, pose("flapA", "flapB", 0.5 + 0.5 * math.sin(t * 9)) if run else ("down" if hot else "wide"), "o" if hot and not c.op("MO") else "grin", rot=(6 + 2 * math.sin(t * 5)) if hot else 0, walk=t * 12 if run else None, look=10)
    if hot: out += "".join(drop(mx + dx, 1160 + 90 * ((t * 0.8 + k * 0.4) % 1), 0.45) for k, dx in enumerate((-125, 125)))
    if c.st(1) <= t < c.st(2): out += big_q(540, 700, "?", 0.9 * c.u(c.st(1) + 0.7, c.st(1) + 1.0) + 0.04 * math.sin(t * 6))
    if c.st(2) <= t < c.st(3): out += word(540, 680, "SO DRY!", 1.0 * c.u(c.st(2) + 0.8, c.st(2) + 1.1), "#F2A93B", 4 * math.sin(t * 5))
    if c.st(3) <= t < c.st(4): out += word(540, 680, "DROOP...", 0.95 * c.u(c.st(3) + 1.0, c.st(3) + 1.3), "#E24D8A", 4 * math.sin(t * 3))
    if t >= c.st(4): out += buddy(540, 720, 1.1 * c.u(c.st(4) + 0.5, c.st(4) + 0.9), t)
    return out + tilly(c, lerp(1250, 830, c.u(c.st(3) + 0.6, c.st(4))), 1560, 0.68, flip=True, f=6 if c.op("TILLY") else 3, walk=t * 9 if c.st(3) + 0.6 < t < c.st(4) else None)
def s2(c):
    t = c.t
    out = meadow(t)
    tip = c.u(c.st(1) + 0.6, c.st(1) + 1.6)
    pour = c.st(1) + 1.3 <= t < c.st(3)
    away = c.u(c.st(3), c.st(3) + 0.5)
    mx, my = 250, MOY + 20
    cool = t >= c.st(4)
    if t >= c.st(1) + 1.6: out += puddle(mx, 1555, c.u(c.st(1) + 1.6, c.st(2) + 0.5))
    up = tip * (1 - away)
    hy = lerp(20, -160, up)
    grown = c.st(2) <= t < c.st(3)
    out += mo(c, mx, my - (12 * abs(math.sin(t * 6)) if grown else 0), 1.1, ((-95, 110), (120, lerp(110, hy, 1 - away))), "o" if pour and t < c.st(2) else "grin", rot=3 * math.sin(t * 7) if pour else 0)
    if away < 1: out += g(0, 0, 1, can(mx + lerp(175, 165, up), my + 1.1 * hy + lerp(20, -30, up), 1.0, -42 * up, flip=up > 0))
    else: out += can(mx + 215, 1500, 0.9)
    if pour: out += rain(mx - 10, my - 290, my + 170, t, 16, 250, 0.55)
    out += flower(645, 1390, 0.75, 0.0, t)
    out += bongo(c, 890, 1330, 0.7, "o" if pour and t < c.st(2) else "grin", True, lift=0.35 + 0.15 * math.sin(t * 3), look=-6)
    out += tilly(c, 800, 1565, 0.68, flip=True, f=6 if c.op("TILLY") else 3)
    if t < c.st(1): out += buddy(540, 740, 1.2 * c.u(0.4, 0.8), t)
    if c.st(1) <= t < c.st(2): out += word(540, 680, "SPLOSH!", 1.1 * c.u(c.en(1) - 0.8, c.en(1) - 0.5), DEEP, 6 * math.sin(t * 8))
    if grown: out += "".join(f'<path d="M{75 + 555 * k} {1120 - 30 * ((t * 2) % 1):.0f} v-120 m-34 40 l34 -44 l34 44" stroke="#4E9A47" stroke-width="16" fill="none" stroke-linecap="round" stroke-linejoin="round"/>' for k in (0, 1)) + big_q(540, 680, "?", 0.85)
    if c.st(3) <= t < c.st(4): out += word(540, 680, "DRINK IT!", 1.0 * c.u(c.st(3) + 0.8, c.st(3) + 1.1), DEEP, 4 * math.sin(t * 5))
    if cool: out += buddy(280, 740, 1.0 * c.u(c.st(4), c.st(4) + 0.3), t) + word(660, 660, "COOL", 0.9 * c.u(c.st(4) + 1.2, c.st(4) + 1.5), DEEP, 3 * math.sin(t * 5)) + word(660, 820, "WORK WELL", 0.8 * c.u(c.st(4) + 1.9, c.st(4) + 2.2), "#4E9A47", 3 * math.sin(t * 5 + 1))
    return out
def s3(c):
    t = c.t
    out = meadow(t) + blanket(200, 1440, 740, 150)
    got = t >= c.en(1) - 0.3
    drink = lerp(c.st(2), c.en(2), 0.45)
    sip = drink <= t < lerp(c.st(2), c.en(2), 0.85)
    out += mum(c, 520, 1300, 1.05, arms="offer" if c.op("MUM") else "down", look=-8 if t < c.st(2) else 8, flip=True)
    if not got: out += cup(520 - 1.05 * 160, lerp(1240, 1250, 0.5 + 0.5 * math.sin(t * 3)) + (45 if c.op("MUM") else 0) * 1, 0.95) if c.st(1) - 0.1 <= t else ""
    k = sipping(t, "cup", 0.55) if sip else (hold(112, 10, cup(112, -30, 0.85, 4 * math.sin(t * 4), 0.4 if t > drink else 0.7)) if got else dict(arms="down" if t < c.st(1) else "offer"))
    out += mo(c, 190, MOY + 20, 1.05, face="grin", rot=-4 if sip else 2 * math.sin(t * 3), **k)
    burp = c.st(3) + 1.1
    lift = 0.9 if c.st(3) <= t < burp else 0.35 + 0.15 * math.sin(t * 3)
    hop = 24 * abs(math.sin((t - burp) * 9)) if burp < t < burp + 0.5 else 0
    out += bongo(c, 880, 1370 - hop, 0.78, "o" if burp < t < burp + 0.8 else "grin", True, lift=lift, look=-6)
    for i, (x, col) in enumerate([(400, "#F2A93B"), (540, "#E24D4D"), (680, "#86CF6E")]):
        out += f'<ellipse cx="{x}" cy="1500" rx="62" ry="18" fill="#fff" stroke="#BFD6E8" stroke-width="5"/>' + (banana(x, 1486, 0.8, 0) if i == 0 else f'<circle cx="{x - 18}" cy="1482" r="22" fill="{col}"/><circle cx="{x + 18}" cy="1482" r="22" fill="{col}"/>')
    out += tilly(c, 500, 1585, 0.55, f=6 if c.op("TILLY") else 3)
    if t < c.st(1): out += buddy(540, 760, 1.1 * c.u(0.8, 1.2), t)
    if c.st(2) <= t < c.st(3): out += word(330, 700, "SIP, SIP", 0.95 * c.u(drink, drink + 0.2), DEEP, 4 * math.sin(t * 7))
    if t >= burp: out += word(690, 700, "BURP!", 1.15 * c.u(burp, burp + 0.2), "#8C97A5", 6 * math.sin(t * 8))
    return out + badge(540, 240, 1, "MEALS", c.u(0.1, 0.6))
def s4(c):
    t = c.t
    d = c.en(2) - c.st(2)
    out = meadow(t) + tap(459, 1150, 1430, c.st(3) + 1.0 <= t < c.en(3) + 0.1, t)
    tilt = c.u(c.st(2) + 0.2, c.st(2) + 0.9) * (1 - c.u(c.st(3), c.st(3) + 0.5))
    fall = clamp((t - c.st(2) - d * 0.45) / 0.6)
    fill = c.u(c.st(3) + 1.2, c.en(3))
    done = t >= c.st(4)
    mx, my, s = 300, MOY + 20, 1.15
    eat = t >= c.st(4) + 1.2
    px, py = 128, -60
    body = bottle(px + 10, py - 10, 0.85, 150 * tilt + 4 * math.sin(t * 5) * (1 - tilt), fill, fall <= 0 and not done, cap=t < c.st(2) or done)
    if t < c.st(1) - 0.1: k = dict(arms=pose("down", "wave", 0.5 + 0.5 * math.sin(t * 4)))
    else: k = hold(px, py, body)
    out += mo(c, mx, my, s, face="o" if c.st(2) + d * 0.45 < t < c.st(3) else "grin", rot=2 * math.sin(t * 4), **k)
    if t < c.st(1) - 0.1: out += bottle(700, 900 + 14 * math.sin(t * 4), 1.6 * c.u(0.3, 0.7), 5 * math.sin(t * 3), 0.9) + sparkles(700, 900, t, 6, 230, c.u(0.6, 0.9))
    if fall > 0 and not eat:
        x, y = lerp(mx + s * 175, 500, fall), lerp(my - 20, 1530, fall * fall)
        out += g(x, y, 1.0, f'<g transform="scale(1.15,{lerp(1.0, 0.7, fall):.2f})">{banana(0, 0, 1.1, 0)}</g>')
    if eat: out += g(mx - s * 95, my + s * 95, 1, banana(-10, -14, 0.95, -50))
    out += bongo(c, 900, 1350, 0.72, "o" if c.st(2) + d * 0.6 < t < c.st(3) else "grin", True, lift=0.35 + 0.2 * math.sin(t * 3), look=-6)
    out += tilly(c, 800, 1565, 0.68, flip=True, f=6 if c.op("TILLY") else 3)
    if c.st(1) <= t < c.st(2): out += word(600, 660, "FULL!", 1.05 * c.u(c.st(1) + 1.0, c.st(1) + 1.3), "#F2A93B", 4 * math.sin(t * 6))
    if c.st(2) + d * 0.5 <= t < c.st(3): out += word(560, 660, "SPLAT!", 1.05 * c.u(c.st(2) + d * 0.6, c.st(2) + d * 0.6 + 0.2), "#F2A93B", 6 * math.sin(t * 7))
    if done: out += word(560, 660, "READY!", 1.05 * c.u(c.st(4), c.st(4) + 0.3), "#4E9A47", 4 * math.sin(t * 6))
    return out + badge(540, 240, 2, "BOTTLE", c.u(0.1, 0.6))
def s5(c):
    t = c.t
    out = meadow(t)
    d = c.en(2) - c.st(2)
    blow = c.st(2) + d * 0.8
    wet = blow <= t < c.en(3) + 0.1
    bx, by, bs = 820, 1360, 0.9
    tick = c.st(2) + 0.4 <= t < blow
    play = t < c.st(1)
    fx = 540 + 130 * math.sin(t * 2.6)
    out += flower(455, 1390, 0.7, 0.0, t) + ball(lerp(fx, 975, c.u(c.st(1), c.st(1) + 0.5)), lerp(1500, 1530, c.u(c.st(1), c.st(1) + 0.5)) - (abs(math.sin(t * 5.2)) * 130 if play else 0), 1.0, t * 150 if play else 20)
    dip = c.st(1) <= t < c.st(1) + 1.4
    out += g(630, 1555, 1, f'<path d="M-90 -50 H90 L72 26 H-72 Z" fill="#F2A93B" stroke="#C27F1A" stroke-width="6"/><ellipse cy="-50" rx="90" ry="20" fill="{WATER}" stroke="#C27F1A" stroke-width="6"/>') if t >= c.st(1) - 0.3 else ""
    out += g(0, 0, 1, bongo(c, bx + (7 * math.sin(t * 30) if tick else 0), by, bs, "o" if tick or wet else "grin", True, lift=0.0 if dip else (0.7 + 0.15 * math.sin(t * 9) if tick else 0.4 + 0.2 * math.sin(t * 3)), spray=1.0 if wet else 0.0, look=-6))
    mx, my = 230, MOY + 20
    sip = t >= c.st(4) + 0.4
    k = sipping(t, "bottle", 0.6) if sip else dict(arms="up" if wet else (pose("flapA", "flapB", 0.5 + 0.5 * math.sin(t * 5)) if play else "down"))
    out += mo(c, mx, my - (abs(math.sin(t * 8)) * 18 if wet else 0), 1.1, face="o" if wet else "grin", rot=4 * math.sin(t * 9) if wet else 0, **k)
    if wet:
        sx, sy = bx - 200 * bs, by - 115 * bs
        for i in range(26):
            p = (t * 1.1 + i * 0.618) % 1
            out += drop(lerp(sx, 60 + 420 * ((i * 0.37) % 1), p), lerp(sy, 1480, p) - 420 * 4 * p * (1 - p) * 0.8, 0.35 + 0.35 * p)
        out += puddle(mx, 1560, c.u(blow, blow + 1.5))
    elif sip or t >= c.en(3): out += puddle(mx, 1560, 1 - 0.4 * c.u(c.st(4), c.en(4)))
    out += tilly(c, 375, 1580, 0.55, f=6 if c.op("TILLY") else 3)
    if play:
        for i, w in enumerate(("BEFORE", "DURING", "AFTER")): out += word(540, 540 + 165 * i, w, 0.9 * c.u(lerp(c.st(0), c.en(0), 0.4 + 0.15 * i), lerp(c.st(0), c.en(0), 0.4 + 0.15 * i) + 0.25), [DEEP, "#4E9A47", "#E24D8A"][i], 3 * math.sin(t * 5 + i))
    if c.st(1) <= t < c.st(2): out += word(540, 660, "SIP BREAK!", 1.0 * c.u(c.st(1), c.st(1) + 0.3), DEEP, 4 * math.sin(t * 5))
    if tick: out += word(540, 660, "AH... AH...", 0.95 * c.u(c.st(2) + d * 0.45, c.st(2) + d * 0.5), "#8C97A5", 5 * math.sin(t * 12))
    if wet: out += word(540, 560, "WHOOSH!", 1.15 * c.u(blow, blow + 0.2), DEEP, 6 * math.sin(t * 8))
    if t >= c.st(4): out += buddy(560, 740, 1.15 * c.u(c.st(4), c.st(4) + 0.3), t)
    return out + badge(540, 240, 3, "PLAY", c.u(0.1, 0.6))
def s6(c):
    t = c.t
    end = t >= c.st(4)
    sip = c.st(3) <= t < c.st(3) + 1.3
    j = abs(math.sin(t * 7)) * 18 if t >= c.st(5) else 0
    out = meadow(t)
    walk = c.u(c.st(1), c.st(2))
    out += mum(c, lerp(1280, 900, walk), 1290, 1.0, arms="offer" if c.op("MUM") else ("up" if t >= c.st(5) else "down"), flip=True, look=8, walk=t * 9 if 0 < walk < 1 else None)
    out += flower(560, 1370, 1.0, c.u(c.st(4) + 1.4, c.st(4) + 2.8), t)
    if end: out += sparkles(560, 1110, t, 8, 170, c.u(c.st(4) + 2.2, c.st(4) + 2.8))
    play = t < c.st(2)
    mx, my = 220, MOY + 20
    if t >= c.st(3): k = sipping(t, "bottle", 0.6) if sip else hold(125, -20 - (50 if t >= c.st(5) else 0), bottle(130, -35 - (50 if t >= c.st(5) else 0), 0.7, 6 * math.sin(t * 5), 0.45))
    else: k = dict(arms=((-120, -60), (120, -60)) if play else "down")
    out += mo(c, mx, my - j, 1.1, face="grin", rot=3 * math.sin(t * 4), **k)
    if play: out += ball(mx, my - 260 - abs(math.sin(t * 5)) * 170, 0.95, t * 120)
    else: out += ball(390, 1530, 0.8, 20)
    out += bongo(c, 850, 1480 - j * 0.6, 0.62, "grin", True, lift=0.8 + 0.2 * math.sin(t * 6) if t >= c.st(5) else 0.3 + 0.1 * math.sin(t * 3), look=-6)
    out += tilly(c, 650, 1580, 0.55, flip=True, f=6 if c.op("TILLY") else 3)
    if t < c.st(1): out += word(650, 640, "THIRSTY?", 0.95 * c.u(c.st(0) + 1.3, c.st(0) + 1.6), DEEP, 4 * math.sin(t * 5))
    if c.st(3) <= t < c.st(4): out += word(600, 660, "AHH!", 1.15 * c.u(c.st(3) + 1.0, c.st(3) + 1.3), DEEP, 4 * math.sin(t * 6))
    if t >= c.st(5): out += word(540, 640, "CHEERS!", 1.1 * c.u(c.st(5), c.st(5) + 0.3), "#E24D8A", 4 * math.sin(t * 7)) + confetti(t)
    return out + badge(540, 240, 4, "STOP + SIP", c.u(0.1, 0.6))
def s7(c):
    t = c.t
    ans = t >= c.st(3)
    think = c.st(2) <= t < c.st(3)
    out = meadow(t)
    d = c.en(1) - c.st(1)
    for i, w in enumerate(("BEFORE", "DURING", "AFTER")):
        p = c.u(c.st(1) + d * 0.32 * i, c.st(1) + d * 0.32 * i + 0.3)
        out += word(500, 330 + 190 * i, w, 1.0 * p, [DEEP, "#4E9A47", "#E24D8A"][i], 2 * math.sin(t * 4 + i))
        if ans:
            q = c.u(c.st(3) + 0.2 * i, c.st(3) + 0.2 * i + 0.25)
            if q > 0: out += g(850, 330 + 190 * i, q, '<circle r="62" fill="#4E9A47" stroke="#fff" stroke-width="8"/><path d="M-28 2 L-8 24 L30 -22" stroke="#fff" stroke-width="16" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
    if think: out += "".join(f'<circle cx="{420 + 120 * k}" cy="880" r="{16 + 9 * abs(math.sin(t * 4 + k)):.0f}" fill="{DEEP}"/>' for k in range(3))
    j = abs(math.sin(t * 7)) * 22 if ans else 0
    out += buddy(540, 1130 - j, 1.2, t)
    out += bongo(c, 850, 1410 - j, 0.88, "grin", True, lift=0.8 if ans else 0.35 + 0.15 * math.sin(t * 3), look=-6)
    k = hold(130, -70, bottle(135, -85, 0.7, 6 * math.sin(t * 6), 0.7)) if ans else dict(arms="hug" if think else "down")
    out += mo(c, 220, MOY + 20 - j, 1.1, face="grin", rot=5 * math.sin(t * 3) if think else 0, **k)
    return out + tilly(c, 520, 1560, 0.52) + (confetti(t) if ans else "")
def s8(c):
    t = c.t
    j = abs(math.sin(t * 3)) * 18
    out = meadow(t) + flower(560, 1390, 0.95, 1.0, t)
    out += mo(c, 200, MOY + 10 - j, 1.05, face="grin", **hold(130, -40 + 16 * math.sin(t * 6), bottle(135, -55 + 16 * math.sin(t * 6), 0.7, 6 * math.sin(t * 6), 0.7)))
    out += bongo(c, 880, 1400 - j * 0.7, 0.8, "grin", True, lift=0.6 + 0.4 * math.sin(t * 3), look=-6)
    return out + tilly(c, 530, 1545, 0.55) + "".join(buddy(310 + 460 * k, 950 + 30 * math.sin(t * 2 + k), 0.7, t + k) for k in (0, 1))
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8]
