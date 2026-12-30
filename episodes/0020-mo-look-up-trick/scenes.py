"""Scene animations for episode 20: Mo and the Look-Up Trick. Each function draws one scene at time c.t (seconds)."""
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
FLOOR = 1240
TB = 1360
def meadow(t):
    return background("day", t) + tree(15, 1260, 0.6, True, 2 * math.sin(t * 1.4)) + tree(1070, 1240, 0.5, False, 2 * math.sin(t * 1.4 + 1))
def room(t, win=True):
    """Mo's sunny living room; win draws a window with drifting clouds."""
    out = f'<rect width="{W}" height="{FLOOR}" fill="#FBE6CF"/>' + "".join(f'<rect x="{x}" width="40" height="{FLOOR}" fill="#F5D8B8" opacity="0.7"/>' for x in range(20, 1080, 120))
    out += f'<rect y="{FLOOR}" width="{W}" height="{H - FLOOR}" fill="#C99A6B"/>' + "".join(f'<path d="M0 {y} H1080" stroke="#B5845A" stroke-width="5"/>' for y in range(FLOOR + 90, 1920, 110))
    out += f'<rect y="{FLOOR - 30}" width="{W}" height="34" fill="#9C6B3C"/><ellipse cx="540" cy="1590" rx="500" ry="110" fill="#7FC4C9"/><ellipse cx="540" cy="1590" rx="430" ry="84" fill="#A5DADC"/>'
    if win:
        cx = 790 + 40 * math.sin(t * 0.4)
        out += (f'<rect x="660" y="400" width="320" height="330" rx="16" fill="#9FDCFF"/><path d="M660 660 Q760 600 860 650 Q930 680 980 640 V730 H660 Z" fill="#86CF6E"/><circle cx="925" cy="455" r="34" fill="#FFE066"/>'
                f'<g fill="#fff"><ellipse cx="{cx:.0f}" cy="530" rx="58" ry="20"/><ellipse cx="{cx + 20:.0f}" cy="514" rx="34" ry="24"/></g>'
                '<rect x="660" y="400" width="320" height="330" rx="16" fill="none" stroke="#9C6B3C" stroke-width="18"/><path d="M820 400 V730 M660 565 H980" stroke="#9C6B3C" stroke-width="12"/>')
    return out
def tablet(x, y, s=1.0, t=0.0, rot=0, paused=False, off=False):
    """A tablet with a hopping-banana game; paused shows a big pause sign, off a dark screen."""
    b = '<rect x="-130" y="-90" width="260" height="180" rx="22" fill="#3B3B4F"/><rect x="-110" y="-72" width="220" height="144" rx="8" fill="#17214D"/>'
    if not off:
        j = 14 if paused else abs(math.sin(t * 6)) * 48
        bx = 20 if paused else 50 - (t * 90) % 150
        b += f'<rect x="-110" y="-72" width="220" height="144" rx="8" fill="#9FF0FF"/><rect x="-110" y="44" width="220" height="28" fill="#62B255"/><rect x="{bx:.0f}" y="16" width="30" height="28" rx="5" fill="#F2A93B"/>' + banana(-55, 24 - j, 0.5, -12) + star(76, -42, 0.45)
        if paused: b += '<rect x="-110" y="-72" width="220" height="144" rx="8" fill="#17214D" opacity="0.45"/><circle r="50" fill="#fff"/><path d="M-15 -22 V22 M15 -22 V22" stroke="#4FA3E0" stroke-width="16" stroke-linecap="round"/>'
    return g(x, y, s, b, rot=rot)
EYES_DOWN = "".join(f'<circle cx="{x}" cy="-98" r="15" fill="#fff"/><circle cx="{x}" cy="-90" r="7.5" fill="{DARK}"/><circle cx="{x + 2}" cy="-93" r="2.5" fill="#fff"/>' for x in (-24, 24))
def ear_sock(side, on, t):
    """A stripy sock pulled over one of Mo's ears (Mo's own space)."""
    if on <= 0: return ""
    b = ('<path d="M-34 40 V-60 Q-34 -84 -6 -84 H46 Q74 -84 74 -58 Q74 -34 48 -34 H32 V40 Z" fill="#FF6FA8" stroke="#C9437C" stroke-width="5" stroke-linejoin="round"/>'
         '<path d="M-32 -20 H31 M-32 8 H31" stroke="#FFD93B" stroke-width="13"/><rect x="-39" y="26" width="76" height="24" rx="10" fill="#fff" stroke="#C9437C" stroke-width="4"/>')
    return g(side * 86, -112 - 160 * (1 - on), 0.85, b, flip=side < 0, rot=side * (14 + 5 * math.sin(t * 6)))
def gamer(c, x, y, s=1.1, down=True, extra="", rot=0, paused=False, face="smile", **k):
    """Mo holding the tablet; down=True points his eyes down at the screen."""
    out = mo(c, x, y, s, ((-88, 60), (88, 60)), face, look=0 if down else k.pop("look", 8), extra=(EYES_DOWN if down else "") + extra, rot=rot, **k)
    return out + tablet(x, y + 78 * s, 0.82 * s, c.t, rot, paused)
def ball(x, y, s=1.0, rot=0):
    return g(x, y, s, '<circle r="60" fill="#fff"/><path d="M0 0 L0 -60 A60 60 0 0 1 52 -30 Z M0 0 L52 30 A60 60 0 0 1 0 60 Z M0 0 L-52 30 A60 60 0 0 1 -52 -30 Z" fill="#E24D4D"/><path d="M0 0 L52 -30 A60 60 0 0 1 52 30 Z" fill="#4FA3E0"/><circle r="60" fill="none" stroke="#3A2414" stroke-opacity="0.35" stroke-width="5"/><circle r="11" fill="#FFD93B"/>', rot=rot)
def soap(x, y, s=1.0, rot=0):
    return g(x, y, s, '<rect x="-60" y="-36" width="120" height="72" rx="28" fill="#FF9FC6" stroke="#D9558E" stroke-width="6"/><path d="M-30 -14 H16" stroke="#fff" stroke-width="9" stroke-linecap="round" opacity="0.8"/><circle cx="-56" cy="-40" r="17" fill="#E8F6FF" stroke="#8FD0F5" stroke-width="4"/><circle cx="48" cy="-48" r="22" fill="#E8F6FF" stroke="#8FD0F5" stroke-width="4"/>', rot=rot)
def speaker(x, y, s, level, t):
    """Speaker sign with 0 to 3 sound waves."""
    b = '<circle r="125" fill="#fff" stroke="#4FA3E0" stroke-width="12"/><path d="M-72 -24 H-40 L-4 -58 V58 L-40 24 H-72 Z" fill="#4FA3E0"/>'
    for k in range(3):
        o = clamp(level - k)
        if o > 0: b += f'<path d="M{16 + 22 * k} {-24 - 14 * k} Q{38 + 28 * k} 0 {16 + 22 * k} {24 + 14 * k}" stroke="#F2A93B" stroke-width="12" fill="none" stroke-linecap="round" opacity="{o:.2f}"/>'
    return g(x, y, s * (1 + 0.03 * level * math.sin(t * 14)), b)
def note(x, y, s, col):
    return g(x, y, s, f'<path d="M0 30 V-46 L46 -58 V18" stroke="{col}" stroke-width="10" fill="none" stroke-linejoin="round"/><ellipse cx="-13" cy="32" rx="19" ry="14" fill="{col}"/><ellipse cx="33" cy="20" rx="19" ry="14" fill="{col}"/>')
def book(x, y, s=1.0, rot=0):
    return g(x, y, s, '<path d="M0 -56 Q-60 -84 -124 -60 V56 Q-60 32 0 60 Q60 32 124 56 V-60 Q60 -84 0 -56 Z" fill="#4E9A47" stroke="#3C7D37" stroke-width="7" stroke-linejoin="round"/><path d="M0 -56 V60" stroke="#3C7D37" stroke-width="7"/>' + heart(62, 0, 0.55, "#FFD93B"), rot=rot)
def sandwich(x, y, s=1.0, rot=0):
    return g(x, y, s, '<path d="M-84 34 Q-78 48 0 48 Q78 48 84 34 V20 H-84 Z" fill="#E7B36A" stroke="#B5813F" stroke-width="5"/><path d="M-90 20 q15 20 30 0 q15 20 30 0 q15 20 30 0 q15 20 30 0 q15 20 30 0 q15 20 30 0 V6 H-90 Z" fill="#7CC46C"/><rect x="-82" y="-6" width="164" height="14" fill="#FFD93B"/><path d="M-84 -6 Q-84 -52 0 -52 Q84 -52 84 -6 Z" fill="#F0C383" stroke="#B5813F" stroke-width="5"/>', rot=rot)
def plate(x, y, s=1.0):
    return g(x, y, s, '<ellipse cy="6" rx="112" ry="28" fill="#CFE0EC"/><ellipse rx="112" ry="26" fill="#fff" stroke="#BFD6E8" stroke-width="6"/>')
def shelf(x, y, w=470):
    return f'<path d="M{x - w / 2 + 50} {y + 14} v50 h34 M{x + w / 2 - 50} {y + 14} v50 h-34" stroke="#7A5230" stroke-width="14" fill="none"/><rect x="{x - w / 2}" y="{y}" width="{w}" height="28" rx="8" fill="#9C6B3C" stroke="#7A5230" stroke-width="5"/>'
def table():
    out = "".join(f'<rect x="{x}" y="1520" width="36" height="150" fill="#8A5C33"/>' for x in (100, 944))
    out += f'<path d="M70 {TB} H1010 L1040 {TB + 80} V{TB + 180} H40 V{TB + 80} Z" fill="#F28C6A"/><path d="M70 {TB} H1010 L1040 {TB + 80} H40 Z" fill="#F9B79E"/>'
    return out + "".join(f'<path d="M{40 + 100 * k} {TB + 178} a50 34 0 0 0 100 0 Z" fill="{"#F28C6A" if k % 2 else "#fff"}"/>' for k in range(10))
def tip(bx, by, bs, lift):
    """Where the end of Bongo's trunk is when he faces left."""
    return bx - lerp(70, 160, lift) * bs, by + lerp(120, -150, lift) * bs
def hop(t, on, a=22, f=7): return abs(math.sin(t * f)) * a if on else 0

# ---- scenes ----
def s0(c):
    t = c.t
    up = 0.5 + 0.5 * math.sin(t * 2.4 - 1.2) > 0.45
    j = hop(t, up, 16)
    out = meadow(t)
    out += gamer(c, 270, MOY - 10 - j, 1.3, down=not up, face="grin" if up else "smile", paused=up, extra=ear_sock(-1, 1, t) + ear_sock(1, 1, t))
    out += bongo(c, 850, 1390 - j * 0.6, 0.88, "grin", True, lift=0.6 + 0.35 * math.sin(t * 3), look=6)
    return out + tilly(c, 550, 1560, 0.55) + (sparkles(270, 1190, t, 8, 240) if up else "")
def s1(c):
    t = c.t
    pop1, pop2 = c.st(6) + 0.05, c.st(6) + 0.55
    end = t >= c.st(7)
    out = room(t)
    bx = lerp(1300, 830, c.u(c.st(1) + 0.4, c.st(2)))
    by, bs = 1340 - hop(t, c.op("BONGO") > 0, 12), 0.92
    lift = 0.75 + 0.2 * math.sin(t * 6) if c.op("BONGO") else 0.45 + 0.1 * math.sin(t * 3)
    if c.st(4) <= t < c.st(6): lift = 0.85 + 0.08 * math.sin(t * 6)
    if c.st(6) <= t: lift = 0.95 if not end else 0.4 + 0.1 * math.sin(t * 5)
    out += bongo(c, bx, by, bs, "grin", True, lift=lift, look=6, walk=t * 10 if c.st(1) + 0.4 < t < c.st(2) else None)
    tx, ty = tip(bx, by, bs, lift)
    if c.st(2) <= t < c.st(4): out += ball(tx, ty - 40, 1.1 * c.u(c.st(2), c.st(2) + 0.3), t * 60)
    socks = ear_sock(-1, c.u(pop1, pop1 + 0.2), t) + ear_sock(1, c.u(pop2, pop2 + 0.2), t)
    if end: out += gamer(c, 310, MOY - hop(t, True, 14, 9), 1.3, down=False, face="o", extra=socks, look=8 * math.sin(t * 6), paused=True)
    else: out += gamer(c, 310, MOY + 6 * math.sin(t * 6), 1.3, extra=socks, rot=3 * math.sin(t * 6))
    m = c.st(4) + 0.5 * (c.en(4) - c.st(4))
    if m <= t < c.st(6):
        p = c.u(m, m + 0.3)
        for k in (0, 1): out += g(tx + 90 * k - 20, ty - 60 + 8 * math.sin(t * 7 + k), 1.1 * p, ear_sock(1, 1, t).replace('translate(86.0,-112.0)', 'translate(0,0)'))
    if t < c.st(2): out += word(330, 850, "HOP HOP!", 0.95 * c.u(c.st(1), c.st(1) + 0.3), "#F2A93B", 5 * math.sin(t * 7))
    for i in (3, 5):
        if c.st(i) <= t < c.st(i + 1): out += word(330, 850, "UH HUH", 0.95 * c.u(c.st(i), c.st(i) + 0.2), "#8C97A5", 3 * math.sin(t * 5))
    if c.st(6) <= t < c.st(7): out += word(330, 800, "POP! POP!", 1.0 * c.u(pop1, pop1 + 0.2), "#E24D8A", 6 * math.sin(t * 9))
    if end: out += big_q(310, 820, "?", 0.9 * c.u(c.st(7), c.st(7) + 0.3) + 0.05 * math.sin(t * 7))
    return out
def s2(c):
    t = c.t
    off = c.u(c.st(1), c.st(1) + 0.5)
    out = room(t)
    fetch = c.u(c.st(2), c.st(2) + 0.35) * (1 - c.u(c.st(3) + 1.2, c.st(3) + 1.6))
    lift = 0.85 + 0.12 * math.sin(t * 8) if fetch > 0.1 else (0.5 + 0.2 * math.sin(t * 5) if c.op("BONGO") else 0.35 + 0.1 * math.sin(t * 3))
    bx, by, bs = 860, 1330 - hop(t, fetch > 0.1, 24), 0.85
    out += bongo(c, bx, by, bs, "grin" if t >= c.st(1) else "smile", True, lift=lift, look=6)
    if fetch > 0:
        tx, ty = tip(bx, by, bs, lift)
        out += soap(tx, ty - 40, 1.3 * fetch, 10 * math.sin(t * 7))
        out += "".join(f'<circle cx="{tx + 80 * math.sin(k * 2.4):.0f}" cy="{ty - 60 - 260 * ((t * 0.6 + k / 7) % 1):.0f}" r="{(12 + 4 * (k % 3)) * fetch:.0f}" fill="#E8F6FF" fill-opacity="0.8" stroke="#8FD0F5" stroke-width="4"/>' for k in range(7))
    socks = "" if off >= 1 else ear_sock(-1, 1 - off, t) + ear_sock(1, 1 - off, t)
    out += gamer(c, 280, MOY - hop(t, c.op("MO") > 0, 10), 1.2, down=False, face="o" if t < c.st(1) else "smile", extra=socks, paused=True)
    if c.st(1) + 1.0 <= t < c.st(3):
        p = c.u(c.st(1) + 1.2, c.st(1) + 1.6)
        w = 12 * math.sin(t * 8)
        scr = '<rect x="-92" y="-72" width="184" height="132" rx="14" fill="#9FF0FF" stroke="#3B3B4F" stroke-width="12"/>'
        for x in (-40, 40): scr += f'<circle cx="{x}" cy="-6" r="33" fill="#fff" stroke="{DARK}" stroke-width="4"/><circle cx="{x + w * 0.6:.1f}" cy="-2" r="15" fill="{DARK}"/>'
        out += thought(330, 800, 1.1 * p, scr, tail=-0.6)
    if t >= c.st(3): out += word(330, 780, "LOOK UP!", 1.0 * c.u(c.en(3) - 0.9, c.en(3) - 0.6), "#4FA3E0", 3 * math.sin(t * 5))
    if t >= c.st(4): out += "".join(heart(430 + 110 * k, 1010 - 130 * ((t * 0.5 + k / 3) % 1), 0.9 * c.u(c.st(4) + 0.5, c.st(4) + 0.9)) for k in range(3))
    return out + tilly(c, 560, 1550, 0.7, f=6 if c.op("TILLY") else 3, flip=c.st(3) <= t < c.st(4))
def s3(c):
    t = c.t
    d = c.en(0) - c.st(0)
    out = room(t, False)
    pic = [c.st(0) + d * f for f in (0.5, 0.65, 0.78)]
    looking = t >= c.st(1) + 0.75
    statue = c.st(3) + 0.8 <= t < c.st(4) + 1.0
    bx, by = 840, 1330
    if statue: out += bongo_still(bx, by, 0.9)
    else: out += bongo(c, bx, by - hop(t, c.op("BONGO") > 0, 18), 0.9, "grin", True, lift=0.65 + 0.3 * math.sin(t * 6) if c.op("BONGO") else 0.35 + 0.12 * math.sin(t * 3), look=6)
    m = t >= c.st(1)
    if t < c.st(4): out += gamer(c, 280, MOY - hop(t, looking and c.op("MO") > 0, 14), 1.25, down=not looking, face="grin" if looking else "smile", paused=m, rot=0 if m else 3 * math.sin(t * 6))
    else: out += mo(c, 280, MOY - hop(t, True, 10), 1.25, pose("down", "wave", 0.6 + 0.4 * math.sin(t * 9)), "grin")
    if t < c.st(1) + 0.5:
        for k, lab in enumerate(("PAUSE", "LOOK", "LISTEN")):
            p = c.u(pic[k], pic[k] + 0.25)
            if p <= 0: continue
            icon = ['<path d="M-24 -38 V38 M24 -38 V38" stroke="#4FA3E0" stroke-width="26" stroke-linecap="round"/>',
                    eyes(0, 42, 7 * math.sin(t * 4), r=36).replace('r="36" fill="#fff"', f'r="36" fill="#fff" stroke="{DARK}" stroke-width="5"'),
                    f'<path d="M-30 -10 A36 36 0 1 1 34 14 Q14 28 12 46 Q0 72 -20 52 M-8 -8 A16 16 0 1 1 16 8" stroke="#B97A45" stroke-width="13" fill="none" stroke-linecap="round"/>'][k]
            out += g(200 + 340 * k, 640, p * (1 + 0.04 * math.sin(t * 5 + k)), f'<circle r="130" fill="#fff" stroke="#4FA3E0" stroke-width="12"/><g transform="translate(0,-18)">{icon}</g>') + word(200 + 340 * k, 820, lab, 0.62 * p, "#4FA3E0")
    elif t < c.st(3): out += sparkles(280, 1210, t, 8, 260, c.u(c.st(1) + 0.75, c.st(1) + 1.1)) + (heart(560, 1000 + 12 * math.sin(t * 5), 2.0 * c.u(c.st(2), c.st(2) + 0.3)) if t >= c.st(2) else "")
    elif statue: out += g(840, 870, c.u(c.st(3) + 0.8, c.st(3) + 1.1), '<circle r="85" fill="#fff" stroke="#8C97A5" stroke-width="10"/><path d="M-22 -32 V32 M22 -32 V32" stroke="#8C97A5" stroke-width="22" stroke-linecap="round"/>')
    return out + tilly(c, 560, 1560, 0.65, f=6 if c.op("TILLY") else 3) + badge(540, 240, 1, "LOOK UP", c.u(0.1, 0.6))
def bongo_still(x, y, s):
    """Bongo pretending to be a statue on a little plinth."""
    return f'<rect x="{x - 150}" y="{y + 180}" width="290" height="46" rx="10" fill="#D8D2C6" stroke="#A9A293" stroke-width="6"/>' + elephant(x, y - 6, s, "o", True, lift=1.0, look=0)
def s4(c):
    t = c.t
    d = c.en(3) - c.st(3)
    lv = 3.0
    if t >= c.st(3): lv = 3 - 2 * c.u(c.st(3) + 0.35 * d, c.en(3))
    loud = lv > 2.5
    game = c.st(1) <= t < c.st(3)
    out = room(t, False) + speaker(540, 560, 1.25 * c.u(0.4, 0.8), lv, t if not (lv < 1.2) else 0)
    shake = 6 * math.sin(t * 40) if game and t < c.en(1) else 0
    out += mum(c, 800, 1290, 1.12, arms=((-60, 60), (60, 60)), flip=False, look=-8, face="smile")
    out += book(800 + shake, 1365 + shake, 0.95, 2 * math.sin(t * 2))
    talk = c.op("MO") > 0 or c.st(2) <= t < c.st(4)
    out += gamer(c, 250, MOY - 10, 1.15, down=not talk, rot=4 * math.sin(t * 7) if game and not talk else 0, paused=False)
    if loud:
        for k in range(7 if game else 3):
            p = (t * 0.55 + k / 7) % 1
            out += f'<g opacity="{1 - p:.2f}">' + note(250 + (k - 3) * 60 + 380 * p * math.sin(k * 1.7), 1180 - 420 * p, 0.9 + 0.5 * p, ["#E24D8A", "#4FA3E0", "#F2A93B", "#4E9A47"][k % 4]) + "</g>"
    if c.st(1) <= t < c.st(2):
        dd = c.en(1) - c.st(1)
        for k, w_ in enumerate(("BEEP!", "BOOP!", "BOING!")):
            a = c.st(1) + dd * 0.21 * k
            out += word((250, 760, 480)[k], (900, 850, 1010)[k], w_, 0.95 * c.u(a, a + 0.15), ["#E24D8A", "#4FA3E0", "#F2A93B"][k], 8 * math.sin(t * 9 + k))
    if t >= c.st(3): out += word(540, 805, "SOFTER", 0.9 * c.u(c.st(3) + 0.5 * d, c.st(3) + 0.5 * d + 0.3), "#4E9A47", 2 * math.sin(t * 4))
    bin_ = c.u(c.en(3) - 0.3, c.st(4) + 0.3)
    if bin_ > 0:
        j = hop(t, c.op("BONGO") > 0, 14)
        out += bongo(c, lerp(1350, 565, bin_), 1450 - j, 0.7, "grin", True, lift=0.3 + 0.2 * math.sin(t * 5), look=6, walk=t * 10 if bin_ < 1 else None)
        if t > c.en(4) - 1.3: out += word(560, 1010, "RUMBLE!", 0.9 * c.u(c.en(4) - 1.3, c.en(4) - 1.0), "#F2A93B", 5 * math.sin(t * 12))
    return out + tilly(c, lerp(520, 190, bin_), 1570, 0.6, f=6 if c.op("TILLY") else 3, flip=True) + badge(540, 240, 2, "SOUND LOW", c.u(0.1, 0.6))
def s5(c):
    t = c.t
    SX, SY = 540, 640
    up1 = c.u(c.st(1) + 0.2, c.en(1))
    up2 = c.u(c.st(2) + 0.3, c.en(2) - 0.3)
    back = c.u(c.st(3) + 1.6, c.en(3))
    laugh = t >= c.st(6)
    out = room(t, False) + shelf(SX, SY)
    mj = hop(t, laugh or c.op("MO") > 0, 20, 9)
    marms = ((-95, 110), (lerp(80, 130, up1), lerp(60, -100, up1))) if t < c.st(2) else ("up" if laugh else "down")
    out += mo(c, 200, 1200 - mj, 1.1, marms, "grin", rot=5 * math.sin(t * 8) if laugh else 0)
    out += tilly(c, 530, 1290, 0.75, f=6 if c.op("TILLY") else 3)
    bx, by, bs = 885, 1215 - hop(t, c.op("BONGO") > 0 or laugh, 14), 0.85
    lift = 0.35 + 0.12 * math.sin(t * 3)
    if c.st(2) <= t < c.en(3): lift = max(lift, math.sin(math.pi * clamp((t - c.st(2)) / (c.en(3) - c.st(2)))) ** 0.5)
    elif c.op("BONGO"): lift = 0.6 + 0.25 * math.sin(t * 6)
    out += bongo(c, bx, by, bs, "grin", True, lift=lift, look=6)
    out += table() + plate(210, 1410) + sandwich(210, 1375, 0.9) + plate(540, 1410) + sandwich(540, 1375, 0.9) + plate(860, 1410)
    # the tablet flies up to the shelf, and so does Bongo's sandwich
    out += tablet(lerp(330, 430, up1) + 130 * math.sin(math.pi * up1), lerp(1260, SY - 82, up1) - 80 * math.sin(math.pi * up1), 0.9, t, 0, off=up1 > 0.3, paused=True)
    p = up2 * (1 - back)
    out += sandwich(lerp(860, 660, p) - 90 * math.sin(math.pi * p), lerp(1375, SY - 44, p) - 60 * math.sin(math.pi * p), 0.9, 10 * math.sin(math.pi * p))
    if c.en(2) - 0.3 < t < c.st(3) + 1.0: out += big_q(870, 560, "?", 0.75 * c.u(c.en(2) - 0.3, c.en(2)), "#8C97A5")
    if c.st(4) <= t < c.st(6):
        q = c.u(c.st(4) + 0.8, c.st(4) + 1.2)
        doc = banana(0, 10, 2.1, 0) + eyes(20, 22, 0, False, (t % 2.5) < 0.12, 12) + '<path d="M-16 52 Q0 42 16 52" stroke="#3A2414" stroke-width="5" fill="none" stroke-linecap="round"/><g transform="translate(95,-60)"><rect x="-32" y="-32" width="64" height="64" rx="14" fill="#fff" stroke="#E24D4D" stroke-width="6"/><path d="M0 -18 V18 M-18 0 H18" stroke="#E24D4D" stroke-width="12"/></g>'
        out += thought(500, 900, 0.92 * q, doc, tail=0.9)
    if laugh:
        out += word(300, 860, "HA HA!", 1.1 * c.u(c.st(6), c.st(6) + 0.2), "#F2A93B", 7 * math.sin(t * 9)) + word(790, 920, "HEE HEE!", 0.85 * c.u(c.st(6) + 0.4, c.st(6) + 0.6), "#4E9A47", 6 * math.sin(t * 9 + 1))
    return out + badge(540, 240, 3, "SCREEN AWAY", c.u(0.1, 0.6))
def s6(c):
    t = c.t
    catch = lerp(c.st(2), c.en(2), 0.72)
    thr = c.st(1) + 0.1
    got = t >= catch
    out = meadow(t)
    out += mum(c, 560, 1235, 0.85, arms="wave" if t >= c.st(4) else ("up" if got else "down"), look=0, face="grin")
    j = hop(t, got, 26)
    mx, my = 230, MOY - 10 - j
    bx, by, bs = 860, 1370 - hop(t, got, 16), 0.9
    lift = 0.6 + 0.15 * math.sin(t * 4) if t < thr else (1.0 if not got else 0.6 + 0.4 * math.sin(t * 6))
    out += bongo(c, bx, by, bs, "grin", True, lift=lift, look=6)
    tx, ty = tip(bx, by, bs, lift)
    ready = c.u(c.st(1) + 0.4, c.st(1) + 0.9)
    arms = pose(((-95, 110), (95, 110)), ((-62, -215), (62, -215)), ready)
    out += mo(c, mx, my, 1.15, arms, "grin" if got or t < thr else "o", look=8)
    if t < thr: out += ball(tx, ty - 45, 1.15, 20 * math.sin(t * 4))
    else:
        u = clamp((t - thr) / (catch - thr))
        hx, hy = mx, my - 260 * 1.15
        out += ball(lerp(tx, hx, u), lerp(1185, hy, u) - 4 * 380 * u * (1 - u), 1.15, -500 * u)
    out += tilly(c, 540, 1570, 0.7, flip=not got, f=6 if got else 3)
    if thr <= t < c.st(2) + 0.5: out += word(540, 420, "LOOK UP!", 1.3 * c.u(c.st(1) + 0.3, c.st(1) + 0.5), "#4FA3E0", 5 * math.sin(t * 9))
    if got: out += word(540, 420, "GOT IT!", 1.25 * c.u(catch, catch + 0.2), "#4E9A47", 4 * math.sin(t * 6)) + confetti(t, 16) + sparkles(mx, my - 290, t, 8, 170)
    return out
def s7(c):
    t = c.t
    ans, think = t >= c.st(2), c.st(1) <= t < c.st(2)
    d = c.en(2) - c.st(2)
    j = hop(t, ans)
    out = meadow(t)
    if not ans:
        p = c.u(0.3, 0.7)
        pic = '<rect x="-330" y="-240" width="660" height="480" rx="50" fill="#fff" stroke="#4FA3E0" stroke-width="14"/>' + monkey(-150, 20, 0.85, ((-88, 60), (88, 60)), "smile", extra=EYES_DOWN, rot=2 * math.sin(t * 5)) + tablet(-150, 88, 0.68, t) + elephant(180, 60, 0.55, "grin", True, lift=0.5 + 0.4 * math.sin(t * 5), op=0.5 + 0.5 * math.sin(t * 11), look=5)
        out += g(540, 640, 1.15 * p, pic) + big_q(900, 340, "?", 0.8 * p + 0.05 * math.sin(t * 6))
        if think: out += "".join(f'<circle cx="{480 + 60 * k}" cy="1010" r="{12 + 8 * abs(math.sin(t * 4 + k)):.0f}" fill="#4FA3E0"/>' for k in range(3))
    else:
        for k, (lab, col) in enumerate((("PAUSE", "#4FA3E0"), ("LOOK UP", "#F2A93B"), ("LISTEN", "#4E9A47"))):
            a = c.st(2) + d * 0.3 * k
            out += word(540, 400 + 205 * k, lab, 1.3 * c.u(a, a + 0.25), col, 3 * math.sin(t * 6 + k))
        out += confetti(t, 16)
    out += mo(c, 260, MOY + 20 - j, 1.2, "up" if ans else ("hug" if think else pose("down", "wave", 0.5 + 0.5 * math.sin(t * 4))), "grin", rot=5 * math.sin(t * 3) if think else 0)
    out += bongo(c, 850, 1400 - j, 0.85, "grin", True, lift=0.8 if ans else 0.35 + 0.15 * math.sin(t * 3), look=6)
    return out + tilly(c, 550, 1570, 0.55)
def s8(c):
    t = c.t
    j = hop(t, True, 18, 3)
    out = meadow(t)
    out += "".join(heart(330 + 210 * k, 1060 - 150 * ((t * 0.35 + k / 3) % 1), 0.8) for k in range(3))
    out += mo(c, 220, MOY + 20 - j, 1.1, pose("down", "wave", 0.5 + 0.5 * math.sin(t * 5)), "grin")
    out += bongo(c, 870, 1400 - j * 0.7, 0.82, "grin", True, lift=0.6 + 0.4 * math.sin(t * 3), look=6)
    return out + ball(560, 1400 - abs(math.sin(t * 3.4)) * 190, 1.0, t * 120) + tilly(c, 530, 1555, 0.55)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8]
