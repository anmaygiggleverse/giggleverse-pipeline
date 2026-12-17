"""Scene animations for episode 7: Mo and the Sparkly Smile. Each function draws one scene at time c.t (seconds)."""
import math
from rig import *

MUMC = "#7A4E26"
MOY, BY, TY = 1340, 1390, 1500   # feet on the ground
TREEX = 880

# ---- small props for this episode ----
def toothbrush(x, y, s=1.0, rot=0, paste=0.0, col="#4FA3E0"):
    """A toothbrush whose bristle head is centred on (x, y); the handle points along +x."""
    b = (f'<rect x="30" y="-12" width="190" height="24" rx="12" fill="{col}" stroke="#2E78B5" stroke-width="4"/>'
         f'<rect x="-45" y="-14" width="90" height="26" rx="10" fill="{col}" stroke="#2E78B5" stroke-width="4"/>'
         + "".join(f'<rect x="{-40 + 14 * k}" y="-46" width="10" height="34" rx="4" fill="#fff" stroke="#BFD6E8" stroke-width="2"/>' for k in range(6)))
    if paste > 0:
        b += f'<g transform="translate(0,-48) scale({paste:.2f})"><path d="M-30 0 Q-34 -22 -10 -20 Q-6 -40 14 -30 Q34 -32 30 -8 Q40 4 24 4 H-24 Q-40 4 -30 0 Z" fill="#E8F8FF" stroke="#7CC8F2" stroke-width="4"/><path d="M-16 -10 Q0 -16 14 -10" stroke="#7CC8F2" stroke-width="4" fill="none"/></g>'
    return g(x, y, s, b, rot=rot)
def tube(x, y, s=1.0, squeeze=0.0, rot=0):
    """A toothpaste tube, cap pointing to -x. squeeze 0..1 pinches its middle."""
    p = 18 * squeeze
    b = (f'<path d="M-60 -34 Q0 {-34 + p:.0f} 90 -40 L100 -40 L100 40 L90 40 Q0 {34 - p:.0f} -60 34 Z" fill="#fff" stroke="#9AAAB8" stroke-width="5"/>'
         f'<rect x="96" y="-44" width="14" height="88" rx="4" fill="#E24D8A"/>'
         f'<path d="M-10 -12 H60 M-10 12 H60" stroke="#E24D8A" stroke-width="8" stroke-linecap="round"/>'
         f'<rect x="-92" y="-20" width="34" height="40" rx="8" fill="#E24D8A" stroke="#A8335F" stroke-width="4"/>')
    return g(x, y, s, b, rot=rot)
def paste_pile(x, y, h):
    """A swirly toothpaste heap of height h pixels sitting on (x, y)."""
    if h <= 2: return ""
    out = ""
    n = max(1, int(h / 40) + 1)
    for k in range(n):
        w = (1 - k / (n + 0.5)) * max(30, h * 0.75)
        yy = y - k * h / n - h / (2 * n)
        out += f'<ellipse cx="{x + 6 * math.sin(k * 1.7):.0f}" cy="{yy:.0f}" rx="{w:.0f}" ry="{h / n * 0.62 + 6:.0f}" fill="#E8F8FF" stroke="#7CC8F2" stroke-width="5"/>'
    return out + f'<path d="M{x - 6} {y - h - 4:.0f} q12 -24 22 -6" stroke="#7CC8F2" stroke-width="6" fill="#E8F8FF"/>'
def big_tooth(x, y, s, t, dirt=0.0, holes=0.0, shine=0.0, face="smile", op=0.0, laugh=False):
    """A friendly cartoon tooth. dirt shows food bits and germs, holes shows little cavities, shine shows sparkles."""
    body = ('<path d="M-80 -70 Q-95 -130 -40 -125 Q0 -110 40 -125 Q95 -130 80 -70 L68 40 Q62 110 30 95 L16 30 Q0 18 -16 30 L-30 95 Q-62 110 -68 40 Z" '
            'fill="#FFFFFF" stroke="#9AAAB8" stroke-width="7" stroke-linejoin="round"/>'
            '<path d="M-55 -95 Q-40 -110 -20 -105" stroke="#E8EEF4" stroke-width="10" fill="none" stroke-linecap="round"/>')
    if holes > 0:
        body += f'<g opacity="{holes:.2f}"><ellipse cx="-40" cy="20" rx="12" ry="9" fill="#5A4636"/><ellipse cx="45" cy="-5" rx="9" ry="7" fill="#5A4636"/></g>'
    body += eyes(-60, 28, 0, False, (t % 3.1) < 0.12, 13)
    body += mouth("grin" if laugh else face, -20, op, 0.9)
    body += '<circle cx="-50" cy="-30" r="10" fill="#F4A6A6" opacity="0.6"/><circle cx="50" cy="-30" r="10" fill="#F4A6A6" opacity="0.6"/>'
    if dirt > 0:
        d = ""
        for k, (gx, gy) in enumerate([(-60, -100), (55, -95), (-45, 50), (50, 40), (0, -120)]):
            wob = 4 * math.sin(t * 6 + k)
            col = ["#7BC74D", "#B57EDC", "#7BC74D", "#F29A4A", "#B57EDC"][k]
            d += (f'<circle cx="{gx + wob:.0f}" cy="{gy:.0f}" r="16" fill="{col}"/>'
                  f'<circle cx="{gx + wob - 5:.0f}" cy="{gy - 3}" r="4" fill="#fff"/><circle cx="{gx + wob + 5:.0f}" cy="{gy - 3}" r="4" fill="#fff"/>'
                  f'<circle cx="{gx + wob - 5:.0f}" cy="{gy - 3}" r="2" fill="#000"/><circle cx="{gx + wob + 5:.0f}" cy="{gy - 3}" r="2" fill="#000"/>')
        d += '<path d="M-20 70 q10 -8 20 0" stroke="#FFD93B" stroke-width="10" fill="none" stroke-linecap="round"/><circle cx="30" cy="-60" r="7" fill="#FFD93B"/>'
        body += f'<g opacity="{dirt:.2f}">{d}</g>'
    if shine > 0:
        body += "".join(star(sx, sy, (0.5 + 0.2 * math.sin(t * 6 + k)) * shine) for k, (sx, sy) in enumerate([(-95, -120), (95, -60), (85, 70)]))
    return g(x, y, s, body)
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
def sun_icon(x, y, s, t):
    rays = "".join(f'<path d="M{70 * math.cos(a):.0f} {70 * math.sin(a):.0f} L{100 * math.cos(a):.0f} {100 * math.sin(a):.0f}" stroke="#F2A93B" stroke-width="12" stroke-linecap="round"/>'
                   for a in [k * math.pi / 4 + t * 0.6 for k in range(8)])
    return g(x, y, s, rays + '<circle r="58" fill="#FFD93B" stroke="#F2A93B" stroke-width="6"/><path d="M-20 10 Q0 30 20 10" stroke="#6B3E12" stroke-width="6" fill="none" stroke-linecap="round"/><circle cx="-18" cy="-10" r="6" fill="#6B3E12"/><circle cx="18" cy="-10" r="6" fill="#6B3E12"/>')
def moon_icon(x, y, s, t):
    b = ('<circle r="100" fill="#2B3A73"/><path d="M10 -62 A62 62 0 1 0 50 40 A50 50 0 1 1 10 -62 Z" fill="#FFF4C2" stroke="#E5CF7A" stroke-width="5"/>'
         + "".join(f'<circle cx="{cx}" cy="{cy}" r="{5 + 2 * math.sin(t * 4 + cx):.1f}" fill="#fff"/>' for cx, cy in [(45, -50), (60, 10), (-60, 60)]))
    return g(x, y, s, b)
def sand_timer(x, y, s, u, t=0.0):
    """A sand timer; u 0..1 is how much sand has run to the bottom."""
    u = clamp(u)
    top_h, bot_h = 70 * (1 - u), 70 * u
    b = ('<rect x="-70" y="-110" width="140" height="20" rx="8" fill="#B5813F"/><rect x="-70" y="90" width="140" height="20" rx="8" fill="#B5813F"/>'
         '<path d="M-55 -90 L55 -90 L8 0 L55 90 L-55 90 L-8 0 Z" fill="#E8F6FF" fill-opacity="0.7" stroke="#8FD0F5" stroke-width="5"/>')
    if top_h > 1:
        w = 47 * top_h / 80 + 6
        b += f'<path d="M{-w:.0f} {-top_h - 6:.0f} L{w:.0f} {-top_h - 6:.0f} L4 -4 L-4 -4 Z" fill="#F2C14E"/>'
    if bot_h > 1:
        b += f'<path d="M-50 88 L50 88 L{8 + 30 * (1 - u):.0f} {88 - bot_h:.0f} L{-8 - 30 * (1 - u):.0f} {88 - bot_h:.0f} Z" fill="#F2C14E"/>'
    if 0 < u < 1:
        b += f'<rect x="-2" y="0" width="4" height="{88 - bot_h:.0f}" fill="#F2C14E"/>'
    return g(x, y, s, b)
def basin(x, y, s=1.0):
    """A little outdoor sink on a stump. (x, y) is the middle of the rim."""
    b = ('<rect x="-50" y="40" width="100" height="200" rx="14" fill="#9C6B3C" stroke="#7A5230" stroke-width="6"/>'
         '<path d="M-160 0 Q0 130 160 0 Z" fill="#EEF3F7" stroke="#9AAAB8" stroke-width="7"/>'
         '<rect x="-175" y="-16" width="350" height="30" rx="15" fill="#F7FAFC" stroke="#9AAAB8" stroke-width="6"/>'
         '<path d="M120 -16 V-110 Q120 -150 80 -150 H40 V-120" stroke="#B8C4CF" stroke-width="24" fill="none" stroke-linecap="round"/>')
    return g(x, y, s, b)
def pea(x, y, s=1.0):
    return g(x, y, s, '<circle r="26" fill="#7BC74D" stroke="#4E9A47" stroke-width="5"/><circle cx="-8" cy="-8" r="7" fill="#B6E59A"/>')
def pumpkin(x, y, s=1.0):
    return g(x, y, s, '<ellipse cx="-40" rx="50" ry="70" fill="#F29A4A" stroke="#C96D1E" stroke-width="5"/><ellipse cx="40" rx="50" ry="70" fill="#F29A4A" stroke="#C96D1E" stroke-width="5"/>'
                      '<ellipse rx="50" ry="74" fill="#F7A85C" stroke="#C96D1E" stroke-width="5"/><path d="M0 -70 q4 -30 18 -36" stroke="#4E9A47" stroke-width="12" fill="none" stroke-linecap="round"/>')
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
def scene_bg(t):
    return background("day", t) + tree(TREEX, 1420, 1.35, sway=4 * math.sin(t * 1.5))
def trunk_tip(x, y, s, lift, flip):
    tx, ty = lerp(70, 160, lift), lerp(120, -150, lift)
    return x + (-tx if flip else tx) * s, y + ty * s
def brushing(t, speed=6.0, amp=12):
    """Arms for a monkey brushing: right hand near the mouth moving in small circles. Returns (arms, extra)."""
    hx, hy = 112 + amp * math.cos(t * speed), -48 + amp * 0.6 * math.sin(t * speed)
    return ((-95, 110), (hx, hy)), toothbrush(hx - 92, hy - 4, 0.55, 0, 0.6)
def mum(c, x, y=1330, s=1.15, arms=None, face="smile", flip=False, look=10, walk=None, extra=""):
    sp = c.op("MUM")
    return monkey(x, y, s, arms or ("wave" if sp > 0 else "down"), face, flip=flip, look=look, bow=True, c=MUMC, op=sp, walk=walk, blink=c.blink(2), extra=extra)
def bongo_brush(x, y, s, lift, flip, t, fast=False, paste=0.6):
    """A toothbrush held at the tip of Bongo's trunk."""
    tx, ty = trunk_tip(x, y, s, lift, flip)
    wig = (14 * math.sin(t * 40) if fast else 6 * math.sin(t * 6))
    return toothbrush(tx + wig, ty - 10, 0.5, -70 if flip else -110, paste, "#86CF6E")

# ---- scenes ----
def s0(c):
    t = c.t
    out = scene_bg(t)
    out += big_tooth(540, 860 + bob(t, 2, 14), 1.3, t, shine=1.0, face="grin")
    arms, brush = brushing(t)
    out += monkey(260, MOY - abs(math.sin(t * 3)) * 15, 1.15, arms, "grin", look=8, blink=c.blink(), extra=brush)
    out += tortoise(560, TY + 20, 0.55, flip=True, look=-6, blink=c.blink(2), headbob=bob(t, 3, 6))
    lift = 0.55 + 0.15 * math.sin(t * 3)
    out += elephant(900, BY + 20, 0.75, "grin", flip=True, lift=lift, look=-8, blink=c.blink(1))
    out += bongo_brush(900, BY + 20, 0.75, lift, True, t)
    return out
def s1(c):
    t = c.t
    arrive = c.u(0.2, c.en(0))
    mx = lerp(-180, 300, arrive)
    hop = abs(math.sin(t * 8)) * 40 if 0 < arrive < 1 else 0
    out = scene_bg(t)
    # banana peels from breakfast
    out += banana(420, 1600, 0.8, 160) + banana(470, 1620, 0.7, 20)
    grin = c.st(1) <= t < c.en(1)
    ask = c.st(2) <= t < c.en(3)
    goo = '<circle cx="-30" cy="-40" r="9" fill="#FFD93B"/><circle cx="22" cy="-36" r="7" fill="#FFD93B"/><circle cx="2" cy="-26" r="6" fill="#FFD93B"/>'
    eating = t < c.en(0)
    extra = (banana(140, 20, 0.8, -60) if eating else "") + goo
    arms = "wave" if eating else ("wide" if ask else ("up" if grin else "down"))
    out += monkey(mx, MOY - hop, 1.2, arms, "grin" if grin else "smile", op=c.op("MO"), look=8, blink=c.blink(),
                  walk=t * 16 if 0 < arrive < 1 else None, rot=(5 * math.sin(t * 4) if ask else 0), extra=extra)
    if c.st(3) <= t < c.en(4):  # a tooth trying to lick itself
        out += big_tooth(380, 820 + bob(t, 3, 10), 0.9, t, dirt=0.8, face="o")
        out += f'<ellipse cx="{420 + 10 * math.sin(t * 9):.0f}" cy="840" rx="22" ry="30" fill="#E46A6A"/>'
        out += big_q(600, 680, "?", 0.45 + 0.04 * math.sin(t * 5))
    laugh = c.st(4) <= t < c.en(4)
    out += tortoise(600, TY, 0.6, "grin" if laugh and c.op("TILLY") == 0 else "smile", flip=True, look=-6, op=c.op("TILLY"),
                    blink=c.blink(2), headbob=bob(t, 9 if laugh else 3, 10 if laugh else 6))
    out += elephant(920, BY, 0.75, "smile", flip=True, lift=0.3 + 0.1 * math.sin(t * 2), look=-8, blink=c.blink(1))
    return out
def s2(c):
    t = c.t
    out = background("day", t)
    holes = c.u(c.st(1) + 0.5, c.st(1) + 1.2) * (1 - c.u(c.st(2), c.st(2) + 1.5))
    sweep = c.u(c.st(2), c.st(2) + 1.8)
    dirt = 1 - sweep
    shine = c.u(c.st(2) + 1.2, c.st(2) + 2.0)
    out += big_tooth(540, 760 + bob(t, 2, 10), 1.5, t, dirt=dirt, holes=holes, shine=shine, face="o" if holes > 0.3 and shine == 0 else "smile")
    if 0 < sweep < 1:
        out += toothbrush(lerp(330, 760, sweep) + 30 * math.sin(t * 20), 700 + 80 * math.sin(sweep * 6.28), 1.0, 160, 0.8)
    if t >= c.st(1) and shine < 0.5:
        out += label(540, 1060, "CAVITIES", 56, "#8C5A3C")
    star_teeth = t >= c.st(3)
    out += monkey(250, MOY, 1.2, "hug" if holes > 0.3 else ("up" if shine > 0.5 else "down"), "o" if holes > 0.3 else "grin", look=8, blink=c.blink(), rot=3 * math.sin(t * 2))
    out += tortoise(560, TY, 0.6, flip=True, look=-6, op=c.op("TILLY"), blink=c.blink(0.4), headbob=bob(t, 3, 6))
    out += elephant(900, BY - (abs(math.sin(t * 7)) * 35 if star_teeth else 0), 0.8, "grin", flip=True,
                    lift=(0.5 + 0.4 * math.sin(t * 6)) if star_teeth else 0.3, op=c.op("BONGO"), look=-8, blink=c.blink(1.1))
    if star_teeth:
        out += sparkles(900, BY - 150, t, 5, 110, 0.9)
    return out
def s3(c):
    t = c.t
    out = scene_bg(t)
    out += badge(540, 260, 1, "TWICE A DAY", c.u(0.1, 0.6))
    fast = c.st(1) <= t < c.en(2)
    if fast:
        arms, brush = brushing(t, 22, 16)
    elif t >= c.st(4):
        arms, brush = "up", toothbrush(-110, -120, 0.55, -40, 0.0)
    else:
        arms, brush = "offer", toothbrush(80, 25, 0.55, 0, 0.6)
    proud = c.st(2) <= t < c.en(2)
    out += monkey(280, MOY - (abs(math.sin(t * 8)) * 30 if proud or t >= c.st(4) else 0), 1.2, arms, "grin", op=c.op("MO"),
                  look=8, blink=c.blink(), extra=brush, rot=(4 * math.sin(t * 15) if fast else 0))
    if fast:
        n = 1 if t < c.st(1) + (c.en(1) - c.st(1)) / 2 else 2
        out += word(300, 720, f"x{n}", 0.7, "#E24D8A", -6)
    if t >= c.st(3):
        out += sun_icon(200, 640, 0.9 * c.u(c.st(3), c.st(3) + 0.5), t) + label(200, 810, "MORNING")
        mpop = c.u(c.st(3) + 1.2, c.st(3) + 1.7)
        if mpop > 0:
            out += moon_icon(480, 640, 0.9 * mpop, t) + label(480, 810, "NIGHT")
    out += tortoise(580, TY, 0.6, flip=True, look=-6, op=c.op("TILLY"), blink=c.blink(0.4), headbob=bob(t, 3, 6))
    out += elephant(920, BY, 0.75, "grin" if t >= c.st(4) else "smile", flip=True, lift=0.3 + 0.2 * abs(math.sin(t * 2)), look=-8, blink=c.blink(1.1))
    return out
def s4(c):
    t = c.t
    out = background("day", t)
    out += badge(540, 260, 2, "PEA-SIZED", c.u(0.1, 0.6))
    grow = c.u(c.st(1), c.en(2))
    shrink = c.u(c.st(4) + 1.0, c.st(4) + 2.0)
    h = 300 * grow * (1 - shrink)
    # a big toothbrush lying on a stump, bristles up
    out += '<rect x="330" y="1020" width="200" height="40" rx="12" fill="#9C6B3C"/>'
    out += toothbrush(400, 1000, 1.3, 0, 0.0, "#86CF6E")
    out += paste_pile(400, 945, h)
    if shrink >= 1:
        out += toothbrush(400, 1000, 1.3, 0, 0.9, "#86CF6E")
    if t >= c.st(4):
        out += pumpkin(760, 720, 0.8 * c.u(c.st(4), c.st(4) + 0.4) * (1 - shrink))
        if shrink > 0:
            out += pea(560, 900, 1.3 * shrink) + label(560, 980, "PEA", 46)
    squeezing = c.st(1) <= t < c.en(2)
    lift = 0.75 if squeezing else 0.4
    bx = 880
    out += elephant(bx, BY, 0.8, "o" if c.st(2) <= t < c.st(3) else "grin", flip=True, lift=lift, op=c.op("BONGO"), look=-8, blink=c.blink(1.1))
    tx, ty = trunk_tip(bx, BY, 0.8, lift, True)
    out += tube(tx - 40, ty - 10, 0.8, abs(math.sin(t * 6)) if squeezing else 0, 15)
    if c.st(2) <= t < c.en(2):
        out += label(620, 650, "SQUISH!", 80, "#2E78B5")
    out += monkey(200, MOY, 1.1, "wide" if c.st(2) <= t < c.en(3) else "down", "o" if c.st(2) <= t < c.en(3) else "smile", look=8, blink=c.blink(),
                  rot=-5 * math.sin(t * 3) if t >= c.st(2) else 0)
    out += tortoise(560, TY + 40, 0.55, flip=True, look=-6, op=c.op("TILLY"), blink=c.blink(0.4), headbob=bob(t, 3, 6))
    return out
def s5(c):
    t = c.t
    out = background("day", t)
    out += badge(540, 240, 3, "GENTLE CIRCLES", c.u(0.1, 0.6))
    zoom = c.st(2) <= t < c.en(2)
    giggle = t >= c.st(4)
    out += big_tooth(540, 660, 1.2, t, shine=0.8 if giggle else 0.0, face="o" if zoom else "smile", laugh=giggle)
    if t < c.st(2) or c.st(3) <= t < c.st(4):
        a = t * 3
        out += toothbrush(540 + 120 * math.cos(a), 640 + 70 * math.sin(a), 0.8, 180, 0.6)
        out += '<path d="M420 560 A130 80 0 1 1 420 720" stroke="#4FA3E0" stroke-width="8" fill="none" stroke-dasharray="18 14" opacity="0.7"/>'
    if c.st(1) <= t < c.st(2):
        out += label(260, 560, "FRONTS", 46) + label(820, 560, "BACKS", 46) + label(540, 450, "TOPS", 46)
    if giggle:
        out += "".join(label(380 + 140 * k, 470 - 30 * abs(math.sin(t * 5 + k)), "hee", 44, "#E24D8A") for k in range(3))
    lift = 0.7 if zoom else 0.55
    bx = 880
    out += elephant(bx + (8 * math.sin(t * 30) if zoom else 0), BY - (abs(math.sin(t * 9)) * 30 if giggle else 0), 0.8, "grin",
                    flip=True, lift=lift, op=c.op("BONGO"), look=-8, blink=c.blink(1.1))
    out += bongo_brush(bx, BY - (abs(math.sin(t * 9)) * 30 if giggle else 0), 0.8, lift, True, t, fast=zoom)
    if zoom:
        out += label(700, 1020, "ZOOM! ZOOM!", 72, "#E24D8A")
        out += "".join(f'<path d="M{600 + 30 * k} {1060 + 40 * k} h-80" stroke="#fff" stroke-width="8" stroke-linecap="round"/>' for k in range(3))
    arms, brush = brushing(t, 4, 10)
    out += monkey(220, MOY, 1.1, arms, "smile", look=8, blink=c.blink(), extra=brush)
    out += tortoise(540, TY + 40, 0.55, flip=True, look=-6, op=c.op("TILLY"), blink=c.blink(0.4), headbob=bob(t, 3, 6))
    return out
def s6(c):
    t = c.t
    out = background("day", t)
    out += badge(540, 240, 4, "TWO MINUTES", c.u(0.1, 0.6))
    out += basin(650, 1190, 0.8)
    mu = c.u(c.st(2), c.en(2))
    mumx = lerp(-180, 90, mu)
    timer_on = t >= c.st(3)
    run = c.u(c.st(3), c.en(4))
    if timer_on:
        out += sand_timer(650, 680, 1.4, run, t)
    else:
        out += label(650, 700, "2:00", 120, "#4FA3E0")
    brush_now = c.st(3) <= t < c.st(5)
    if brush_now:
        arms, brush = brushing(t, 5, 10)
    else:
        arms, brush = ("wide" if c.st(1) <= t < c.en(1) else "offer"), toothbrush(80, 25, 0.55, 0, 0.6)
    spit = c.u(c.st(5), c.en(5))
    out += monkey(400, MOY - 20, 1.1, arms, "o" if c.st(1) <= t < c.en(1) and c.op("MO") == 0 else "grin", op=c.op("MO"), look=10,
                  blink=c.blink(), extra=brush, rot=(-12 * math.sin(math.pi * spit) if 0 < spit < 1 else 0))
    out += mum(c, mumx, MOY - 20, 1.1, arms="offer" if mu >= 1 else None, walk=t * 10 if 0 < mu < 1 else None, look=10)
    if 0 < spit < 1:
        for k in range(5):
            out += f'<circle cx="{lerp(450, 620, spit) + 20 * k:.0f}" cy="{lerp(1100, 1200, spit) + 10 * math.sin(k):.0f}" r="9" fill="#E8F8FF" stroke="#7CC8F2" stroke-width="3"/>'
    lift = 0.55
    bob_b = abs(math.sin(t * 7)) * 30 if t >= c.st(7) else 0
    out += elephant(910, BY - bob_b, 0.78, "grin", flip=True, lift=lift, op=c.op("BONGO"), look=-8, blink=c.blink(1.1))
    out += bongo_brush(910, BY - bob_b, 0.78, lift, True, t, paste=0.6 if t < c.st(5) else 0)
    out += tortoise(650, TY + 70, 0.5, flip=True, look=-6, op=c.op("TILLY"), blink=c.blink(0.4), headbob=bob(t, 3, 6))
    if t >= c.st(6):
        out += sparkles(400, 1130, t, 5, 90, 0.8) + sparkles(910, 1260, t, 5, 100, 0.8)
    return out
def s7(c):
    t = c.t
    ans = t >= c.st(2)
    out = background("day", t)
    if not ans:
        out += big_q(540, 560, "?", 1.0 + 0.1 * math.sin(t * 6))
        out += toothbrush(520, 860, 1.0, 0, 0.8)
        if c.st(1) <= t: out += "".join(f'<circle cx="{420 + 120 * k}" cy="1000" r="{14 + 8 * abs(math.sin(t * 4 + k)):.0f}" fill="#fff"/>' for k in range(3))
    else:
        pop = c.u(c.st(2), c.st(2) + 0.4)
        out += word(540, 470, "2 TIMES!", 0.5 + 0.5 * pop, "#4FA3E0", -3)
        out += sun_icon(330, 760, 0.8 * pop, t) + moon_icon(750, 760, 0.8 * c.u(c.st(2) + 0.8, c.st(2) + 1.2), t)
        out += confetti(t, 14, 0.3)
    think = c.st(1) <= t < c.st(2)
    out += monkey(540, 1300 - (abs(math.sin(t * 8)) * 30 if ans else 0), 1.25, "up" if ans else ("hug" if think else "wave"), "grin", op=c.op("MO"),
                  look=6 * math.sin(t * 2), rot=8 * math.sin(t * 3) if think else 0, blink=c.blink())
    out += tortoise(150, TY + 40, 0.6, look=8, blink=c.blink(0.4), headbob=bob(t, 3, 6))
    out += elephant(890, BY + 30 - (abs(math.sin(t * 7)) * 30 if ans else 0), 0.8, "grin" if ans else "o", flip=True, lift=0.3 + (0.5 if ans else 0.1), look=-8, blink=c.blink(1))
    return out
def s8(c):
    t = c.t; j = abs(math.sin(t * 4)) * 25
    wave = ((-95, 110), (130 + 30 * math.sin(t * 8), -100))
    return background("day", t) + confetti(t, 16) + \
        tortoise(150, 1660, 0.7, look=6, blink=c.blink(), headbob=bob(t, 4, 6)) + \
        monkey(470, 1250 - j, 1.2, wave, "grin", blink=c.blink(0.7), extra=toothbrush(150, -150, 0.55, -60, 0.0)) + \
        elephant(860, 1420 - j * 0.7, 0.9, "grin", flip=True, lift=0.6 + 0.4 * math.sin(t * 3), blink=c.blink(1.5)) + \
        sparkles(470, 1040 - j, t, 5, 110, 0.7)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8]
