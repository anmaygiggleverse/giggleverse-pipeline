"""Scene animations for episode 18: Mo and the Borrowed Kite. Each function draws one scene at time c.t (seconds)."""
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
RED = "#E24D4D"
def meadow(t):
    """A wide open field: trees only at the far edges."""
    out = background("day", t) + tree(20, 1260, 0.6, True, 2 * math.sin(t * 1.4)) + tree(1065, 1240, 0.5, False, 2 * math.sin(t * 1.4 + 1))
    for k in range(7):
        x, y = 70 + 160 * k, 1600 + 26 * (k % 3)
        out += f'<path d="M{x} {y} v36" stroke="#3E9E4A" stroke-width="6"/>' + "".join(f'<circle cx="{x + 12 * math.cos(a * 1.257 + 0.2 * math.sin(t * 2 + k)):.0f}" cy="{y + 12 * math.sin(a * 1.257):.0f}" r="8" fill="{["#fff", "#FF9CC2", "#FFE066"][k % 3]}"/>' for a in range(5)) + f'<circle cx="{x}" cy="{y}" r="7" fill="#F2A93B"/>'
    return out
def bow(x, y, s=1.0, col="#FFD93B", rot=0):
    return g(x, y, s, f'<path d="M0 0 L-34 -20 V20 Z M0 0 L34 -20 V20 Z" fill="{col}" stroke="#3A2414" stroke-opacity="0.35" stroke-width="4" stroke-linejoin="round"/><circle r="8" fill="{col}" stroke="#3A2414" stroke-opacity="0.35" stroke-width="4"/>', rot=rot)
def sock(x, y, s=1.0, rot=0):
    """Bongo's stripy sock, hanging from its cuff."""
    shape = 'M-22 0 H22 V62 Q24 74 44 80 Q66 92 50 110 Q30 120 -4 108 Q-24 98 -22 70 Z'
    b = f'<path d="{shape}" fill="#fff" stroke="#4FA3E0" stroke-width="6" stroke-linejoin="round"/>' + "".join(f'<path d="M-19 {y0} H19" stroke="{col}" stroke-width="11"/>' for y0, col in ((8, "#4FA3E0"), (30, "#E24D8A"), (52, "#4FA3E0"))) + '<path d="M30 82 Q58 92 44 108 Q32 112 24 110 Q38 98 30 82 Z" fill="#E24D8A"/>'
    return g(x, y, s, b, rot=rot)
TAIL = [("#FFD93B", 70), ("#4FA3E0", 140), ("#B07CE8", 210)]
def kite(x, y, t, s=1.0, rot=0, last=1, hand=None, tail=True):
    """Tilly's kite, centred on (x, y). last: 1 = all bows, 0 = the end bow is missing, 2 = a sock instead. hand = where its string is held."""
    out = ""
    if hand:
        hx, hy = hand
        out += f'<path d="M{x:.0f} {y:.0f} Q{(x + hx) / 2 + 20 * math.sin(t * 2):.0f} {(y + hy) / 2 + 70:.0f} {hx:.0f} {hy:.0f}" stroke="#fff" stroke-width="6" fill="none"/>'
    b = ""
    if tail:
        px = lambda d: 22 * math.sin(d / 38 - t * 5) * (d / 210)
        b += '<path d="M0 135 ' + " ".join(f'L{px(d):.0f} {135 + d}' for d in range(10, 216, 12)) + '" stroke="#6B4A1E" stroke-width="6" fill="none" stroke-linejoin="round"/>'
        for i, (col, d) in enumerate(TAIL):
            if i < 2 or last == 1: b += bow(px(d), 135 + d, 0.95, col, 12 * math.sin(t * 5 - i))
            elif last == 2: b += sock(px(d), 135 + d - 8, 0.95, 14 * math.sin(t * 5 - 2))
    b += f'<path d="M0 -150 L105 -20 L0 135 L-105 -20 Z" fill="{RED}" stroke="#A82E2E" stroke-width="7" stroke-linejoin="round"/><path d="M0 -150 L105 -20 H0 Z M0 135 L-105 -20 H0 Z" fill="#FFB24D"/><path d="M0 -150 V135 M-105 -20 H105" stroke="#A82E2E" stroke-width="6"/>'
    b += '<circle cx="-30" cy="-30" r="12" fill="#fff"/><circle cx="30" cy="-30" r="12" fill="#fff"/><circle cx="-28" cy="-28" r="6" fill="#3A2414"/><circle cx="32" cy="-28" r="6" fill="#3A2414"/><path d="M-24 6 Q0 32 24 6" stroke="#3A2414" stroke-width="7" fill="none" stroke-linecap="round"/>'
    return out + g(x, y, s, b, rot=rot)
def reel(x, y, s=1.0):
    return g(x, y, s, '<rect x="-30" y="-20" width="60" height="40" fill="#fff" stroke="#BFD6E8" stroke-width="4"/><path d="M-30 -8 H30 M-30 6 H30" stroke="#BFD6E8" stroke-width="4"/><rect x="-42" y="-30" width="16" height="60" rx="7" fill="#F2A93B" stroke="#A8651A" stroke-width="4"/><rect x="26" y="-30" width="16" height="60" rx="7" fill="#F2A93B" stroke="#A8651A" stroke-width="4"/>')
HX, HY = 300, 1530
def in_hole(body, x=HX, y=HY, w=190, h=52):
    """Draw body poking out of a hole in the ground at (x, y)."""
    return (f'<ellipse cx="{x}" cy="{y}" rx="{w + 34}" ry="{h + 22}" fill="#A9794A"/><ellipse cx="{x}" cy="{y}" rx="{w}" ry="{h}" fill="#5A3A1E"/>'
            f'<defs><clipPath id="hole"><path d="M-300 0 H1400 V{y} H{x + w} A{w} {h} 0 0 1 {x - w} {y} H-300 Z"/></clipPath></defs><g clip-path="url(#hole)">{body}</g>')
def dirt(x, y, t, on=1.0):
    out = ""
    for k in range(12):
        p = (t * 1.3 + k / 12) % 1
        d = (-1 if k % 2 else 1) * (110 + 37 * (k % 5))
        out += f'<circle cx="{x + d * p:.0f}" cy="{y - 1300 * p * (1 - p) * (0.7 + 0.1 * (k % 4)):.0f}" r="{(10 + 4 * (k % 3)) * on:.1f}" fill="{["#8A5C33", "#A9794A", "#6E4826"][k % 3]}"/>'
    return out
BUNNY = '<ellipse cx="-32" cy="-88" rx="19" ry="56" fill="#fff" stroke="#BFC9D4" stroke-width="6" transform="rotate(-9 -32 -88)"/><ellipse cx="32" cy="-88" rx="19" ry="56" fill="#fff" stroke="#BFC9D4" stroke-width="6" transform="rotate(9 32 -88)"/><ellipse cx="-32" cy="-86" rx="8" ry="36" fill="#F7B8C8" transform="rotate(-9 -32 -88)"/><ellipse cx="32" cy="-86" rx="8" ry="36" fill="#F7B8C8" transform="rotate(9 32 -88)"/><ellipse cy="10" rx="70" ry="62" fill="#fff" stroke="#BFC9D4" stroke-width="6"/><circle cx="-24" cy="0" r="8" fill="#3A2414"/><circle cx="24" cy="0" r="8" fill="#3A2414"/><ellipse cy="20" rx="9" ry="6" fill="#F48AA8"/><path d="M0 26 Q-12 40 -22 30 M0 26 Q12 40 22 30" stroke="#3A2414" stroke-width="5" fill="none" stroke-linecap="round"/><rect x="-9" y="38" width="18" height="16" rx="3" fill="#fff" stroke="#BFC9D4" stroke-width="3"/>'
BEARD = '<path d="M-58 -52 Q-66 40 0 74 Q66 40 58 -52 Q30 -18 0 -24 Q-30 -18 -58 -52 Z" fill="#fff" stroke="#D5DDE6" stroke-width="5"/><path d="M-46 -132 q22 -16 38 0 M8 -132 q22 -16 38 0" stroke="#fff" stroke-width="12" fill="none" stroke-linecap="round"/>'
def ball(x, y, s=1.0, rot=0):
    return g(x, y, s, '<circle r="62" fill="#4FA3E0" stroke="#2F78B0" stroke-width="6"/><path d="M-58 -20 Q0 -52 58 -20 L58 20 Q0 -12 -58 20 Z" fill="#FFE066"/>', rot=rot)
def crayon(x, y, s=1.0, rot=0):
    return g(x, y, s, f'<path d="M-46 -150 L-14 -236 H14 L46 -150 Z" fill="{RED}" stroke="#A82E2E" stroke-width="7" stroke-linejoin="round"/><rect x="-60" y="-152" width="120" height="330" rx="12" fill="{RED}" stroke="#A82E2E" stroke-width="7"/><path d="M-60 -110 H60 M-60 136 H60" stroke="#3A2414" stroke-width="12"/><ellipse cy="14" rx="40" ry="76" fill="#fff"/>' + eyes(-4, 17, 0, False, False, 11) + mouth("smile", 36, 0, 0.7), rot=rot)
def held(x, y, s, px, py): return (x + s * px, y + s * py)

# ---- scenes ----
def s0(c):
    t = c.t
    j = abs(math.sin(t * 3)) * 18
    px, py = 125, -70 + 12 * math.sin(t * 3)
    out = meadow(t) + kite(560 + 40 * math.sin(t * 1.4), 950 + 22 * math.sin(t * 2), t, 1.15, 10 * math.sin(t * 1.4), hand=held(230, MOY - j, 1.15, px, py))
    out += mo(c, 230, MOY - j, 1.15, ((-95, 110), (px, py)), "grin")
    return out + bongo(c, 870, 1380 - j * 0.6, 0.85, "grin", True, lift=0.6 + 0.4 * math.sin(t * 3), look=-6) + tilly(c, 520, 1560, 0.6)
def s1(c):
    t = c.t
    run = c.u(c.st(1), c.en(1)) * (1 - c.u(c.st(2) + 0.2, c.st(2) + 0.9))
    dig = c.u(c.st(4), c.st(4) + 0.6)
    kx, ky = 790 + 60 * math.sin(t * 1.5), 800 + 40 * math.sin(t * 2.3)
    tx, ty = 660, 1530
    out = meadow(t) + kite(kx, ky, t, 1.1, 14 * math.sin(t * 1.5), hand=(tx - 66, ty + 40))
    out += bongo(c, 890, 1330, 0.7, "o" if dig else "grin", True, lift=0.4 + 0.2 * math.sin(t * 3), look=-6)
    bun = c.st(3) <= t < c.st(4)
    arms = ((-60 - 40 * math.sin(t * 16), 60), (60 - 40 * math.sin(t * 16), 60)) if dig else "up" if c.st(1) <= t < c.st(2) else ((-110, -70), (110, -70)) if bun else pose("down", "wave", 0.5 + 0.5 * math.sin(t * 3))
    m = mo(c, HX - 60 + 130 * run + 60 * dig, MOY - 10 + 215 * dig - (abs(math.sin(t * 6)) * 24 if bun else 0), 1.1, arms, "grin", rot=5 * math.sin(t * 12) * dig, walk=t * 11 if 0.02 < run < 0.98 else None)
    out += (in_hole(m) + dirt(HX, HY - 20, t, dig)) if dig > 0 else m
    out += tilly(c, tx, ty, 0.8, f=6 if c.op("TILLY") else 3, flip=True) + reel(tx - 66, ty + 46, 0.8)
    if t < c.st(1): out += word(400, 560, "WHEE!", 1.1 * c.u(0.8, 1.1), RED, 5 * math.sin(t * 5))
    if c.st(2) <= t < c.st(3): out += word(540, 500, "BORROW", 1.25 * c.u(c.en(2) - 1.0, c.en(2) - 0.7), "#4E9A47", 3 * math.sin(t * 5))
    if bun: out += thought(390, 800, 1.25 * c.u(c.st(3) + 0.2, c.st(3) + 0.5), g(0, 34, 0.95, BUNNY, rot=6 * math.sin(t * 7)), tail=-0.3)
    if t >= c.st(4): out += word(400, 560, "DIG DIG DIG!", 0.95 * c.u(c.st(4) + 0.5, c.st(4) + 0.8), "#8A5C33", 5 * math.sin(t * 12))
    return out
def s2(c):
    t = c.t
    out = meadow(t)
    kx, ky = 800 + 40 * math.sin(t * 1.5), 760 + 26 * math.sin(t * 2.3)
    hop = clamp((t - c.st(1)) / 0.8)
    pop = c.u(c.st(4) - 0.1, c.st(4) + 0.3)
    tx, ty = 690, 1550
    out += kite(kx, ky, t, 0.95, 12 * math.sin(t * 1.5), hand=(tx - 60, ty + 40))
    m = mo(c, lerp(HX, 880, ease(hop)), lerp(MOY + 180 + 8 * math.sin(t * 4), MOY - 10, ease(hop)) - 420 * hop * (1 - hop), 1.1, "up" if 0 < hop < 1 else ("wide" if c.op("MO") else "down"), "o" if pop > 0 else "grin", look=-8 if hop == 1 else 8)
    b = ""
    if hop < 0.35: b = m
    elif pop > 0:
        b = bongo(c, HX + 10, lerp(1800, 1400, pop) + 10 * math.sin(t * 5), 1.0, "grin", lift=0.7 + 0.3 * math.sin(t * 6), look=6)
        b += "".join(f'<ellipse cx="{HX + 10 + dx}" cy="{lerp(1800, 1400, pop) - 128 + dy + 10 * math.sin(t * 5):.0f}" rx="32" ry="18" fill="#8A5C33"/>' for dx, dy in ((10, 0), (50, -8), (78, 6)))
    out += in_hole(b)
    if pop > 0: out += dirt(HX, HY - 20, t, 1 - c.u(c.st(4) + 0.6, c.st(4) + 1.4))
    if hop >= 0.35: out += m
    out += tilly(c, tx, ty, 0.74, flip=True, f=6 if c.op("TILLY") else 3) + reel(tx - 60, ty + 44, 0.75)
    if t < c.st(1): out += word(400, 420, "BURROW", 1.0 * c.u(0.5, 0.8), "#8A5C33") + (f'<path d="M240 460 L560 380" stroke="{RED}" stroke-width="16" stroke-linecap="round"/>' if t > c.en(0) - 1.1 else "") + word(400, 580, "BORROW", 1.15 * c.u(c.en(0) - 0.8, c.en(0) - 0.5), "#4E9A47", 3 * math.sin(t * 5))
    if c.st(1) <= t < c.st(2):
        mid = lerp(c.st(1), c.en(1), 0.62)
        out += word(400, 420, "USE IT", 1.05 * c.u(c.st(1) + 0.6, c.st(1) + 0.9), "#4FA3E0", 2 * math.sin(t * 4)) + word(400, 580, "GIVE IT BACK", 0.95 * c.u(mid, mid + 0.3), "#4E9A47", 2 * math.sin(t * 4 + 1))
    if c.st(3) <= t < c.st(4): out += word(400, 480, "NO DIGGING!", 1.0 * c.u(c.st(3), c.st(3) + 0.3), RED, 4 * math.sin(t * 8))
    if pop > 0: out += word(400, 480, "TUESDAY!", 1.05 * c.u(c.en(4) - 0.9, c.en(4) - 0.6), "#6C7FD0", 5 * math.sin(t * 7))
    return out
def s3(c):
    t = c.t
    give = c.u(c.st(2) + 0.3, c.st(2) + 1.3)
    tx, ty, mx, my = 630, 1535, 230, MOY
    hand = (lerp(tx - 64, held(mx, my, 1.15, 130, -20)[0], give) - 120 * math.sin(math.pi * give), lerp(ty + 42, held(mx, my, 1.15, 130, -20)[1], give))
    kx, ky = lerp(620, 480, give) + 24 * math.sin(t * 1.6), 860 + 20 * math.sin(t * 2.2)
    out = meadow(t) + kite(kx, ky, t, 0.95, 9 * math.sin(t * 1.6), hand=hand)
    no = c.st(3) <= t
    out += bongo(c, 880, 1330, 0.78, "o" if c.st(3) - 0.2 <= t < c.st(3) else "grin", True, lift=0.75 if c.op("BONGO") else 0.35 + 0.15 * math.sin(t * 3), look=6)
    ask = c.st(1) <= t < c.st(2)
    out += mo(c, mx, my - (abs(math.sin(t * 7)) * 20 if c.st(2) <= t < c.st(3) else 0), 1.15, ((-95, 110), (130, -20)) if give > 0.05 else ("hug" if ask else pose("down", "wave", 0.5 + 0.5 * math.sin(t * 4))), "grin", rot=4 * math.sin(t * 4) if ask else 0)
    out += tilly(c, tx, ty, 0.78, flip=True, f=6 if c.op("TILLY") else 3) + reel(*hand, 0.8)
    if ask: out += word(540, 520, "PLEASE MAY I?", 1.0 * c.u(c.st(1) + 0.4, c.st(1) + 0.7), "#E24D8A", 3 * math.sin(t * 5))
    if c.st(2) <= t < c.st(3): out += word(540, 520, "YES!", 1.35 * c.u(c.st(2), c.st(2) + 0.25), "#4E9A47", 4 * math.sin(t * 6)) + sparkles(540, 520, t, 8, 270, c.u(c.st(2) + 0.2, c.st(2) + 0.5))
    if c.st(3) <= t < c.st(4): out += word(540, 520, "NO?", 1.25 * c.u(c.en(3) - 0.7, c.en(3) - 0.4), "#8C97A5", 5 * math.sin(t * 6))
    if t >= c.st(4):
        p = c.u(c.st(4) + 1.0, c.st(4) + 1.6)
        out += word(540, 520, "OKAY!", 1.25 * c.u(c.st(4) + 0.3, c.st(4) + 0.6), "#4FA3E0", 4 * math.sin(t * 6)) + ball(lerp(1200, 850, p), 1162 - 230 * abs(math.sin(t * 4)), 1.0, -t * 150)
    return out + badge(540, 240, 1, "ASK FIRST", c.u(0.1, 0.6))
def s4(c):
    t = c.t
    a, b = c.st(2), c.en(2) - 0.35
    q = clamp((t - a) / (b - a))
    mx, my, bx, by, bs = 240, MOY, 830, 1400, 0.92
    top = (bx - 40 * bs, by - 238 * bs)
    if t < a: kx, ky, rot = 560 + 70 * math.sin(t * 1.5), 830 + 26 * math.sin(t * 2.4), 14 * math.sin(t * 1.5)
    elif q < 0.6:
        w = q / 0.6; f = ease(min(1, w * 6)); an = 6.283 * 2 * ease(w)
        kx = lerp(560 + 70 * math.sin(a * 1.5), 560 + 210 * math.sin(an), f); ky = lerp(830 + 26 * math.sin(a * 2.4), 820 - 130 * math.sin(an * 2) * 0.7, f); rot = 30 * math.cos(an)
    else:
        w = ease((q - 0.6) / 0.4); kx, ky, rot = lerp(560, top[0], w), lerp(820, top[1], w) - 150 * math.sin(math.pi * w), lerp(30, -8, w)
    land = q >= 1
    sway = 7 * math.sin(t * 5) if land and c.op("BONGO") else 0
    if land: kx, rot = top[0] + sway * 2, -8 + sway
    hp = (130, -60 + 20 * math.sin(t * 4))
    hand = held(mx, my, 1.15, *hp)
    out = meadow(t)
    if t >= c.st(1) and t < a: out += word(540, 540, "OPEN SPACE", 1.0 * c.u(c.st(1) + 0.5, c.st(1) + 0.8), "#4E9A47", 2 * math.sin(t * 4))
    if land:
        out += f'<path d="M{kx:.0f} {ky:.0f} Q560 1420 {hand[0]:.0f} {hand[1]:.0f}" stroke="#fff" stroke-width="6" fill="none"/>'
    out += bongo(c, bx, by, bs, "o" if 0.6 < q < 1 else "grin", True, lift=0.85 + 0.15 * math.sin(t * 7) if land else 0.35 + 0.15 * math.sin(t * 3), look=6, )
    if not land: out += kite(kx, ky, t, 1.0, rot, hand=hand)
    else: out += kite(kx, ky, t, 1.0, rot, tail=False)
    out += mo(c, mx, my, 1.15, ((-95, 110) if not (land and c.op("MO")) else (-150, -20), hp), "o" if 0.6 < q < 1.0 else "grin", rot=5 * math.sin(t * 3) if 0 < q < 1 else 0) + reel(*hand, 0.8)
    out += tilly(c, 520, 1555, 0.68, f=6 if c.op("TILLY") else 3)
    if t < c.st(1): out += word(540, 540, "GENTLY...", 1.0 * c.u(0.9, 1.2), "#E24D8A", 3 * math.sin(t * 4))
    if 0 < q < 0.6: out += word(540, 460, "SWOOSH!", 1.1 * c.u(a, a + 0.3), "#4FA3E0", 6 * math.sin(t * 7))
    if c.st(3) <= t < c.st(4): out += word(540, 620, "PARTY HAT!", 1.05 * c.u(c.st(3) + 0.7, c.st(3) + 1.0), "#F2A93B", 5 * math.sin(t * 6)) + confetti(t)
    if t >= c.st(4): out += word(540, 620, "CAREFUL!", 1.1 * c.u(c.st(4), c.st(4) + 0.3), RED, 4 * math.sin(t * 7))
    return out + badge(540, 240, 2, "TAKE CARE", c.u(0.1, 0.6))
def s5(c):
    t = c.t
    has = c.u(c.st(1) + 0.1, c.st(1) + 0.8)
    ping = lerp(c.st(2), c.en(2), 0.5)
    down = c.u(c.st(4) - 0.2, c.st(4) + 0.7)
    tie = c.st(6) + 0.9
    up = c.u(tie + 0.6, tie + 1.5)
    bx, by, bs = 840, 1350, 0.85
    lift = 0.6 + 0.12 * math.sin(t * 5) if has > 0 else 0.35 + 0.15 * math.sin(t * 3)
    tip = (bx - lerp(70, 160, lift) * bs, by + lerp(120, -150, lift) * bs)
    paw = held(230, MOY, 1.05, 130, -20)
    hand = (lerp(paw[0], tip[0], has), lerp(paw[1], tip[1], has))
    low = down * (1 - up)
    kx = lerp(500, 440, low) + (60 * math.sin(t * 2.4) if has == 1 and low == 0 else 20 * math.sin(t * 1.6)) * (1 - low * 0.7)
    ky = lerp(840, 960, low) + 26 * math.sin(t * 2.4) * (1 - low * 0.7)
    out = meadow(t) + kite(kx, ky, t, 1.0, 12 * math.sin(t * 2.4) * (1 - low * 0.7), last=1 if t < ping else (2 if t >= tie else 0), hand=hand)
    sad = ping <= t < c.st(5)
    out += bongo(c, bx, by - (abs(math.sin(t * 8)) * 26 if c.st(2) <= t < ping else 0), bs, "o" if ping <= t < c.st(4) else ("smile" if sad else "grin"), True, lift=lift, look=6)
    out += mo(c, 200, MOY, 1.05, "wave" if up > 0 else (((-95, 110), (130, -20)) if has < 1 else ("up" if c.st(2) <= t < ping else "down")), "o" if ping <= t < c.st(4) else "grin")
    out += tilly(c, 480, 1545, 0.76, flip=False, f=6 if c.op("TILLY") else 3) + reel(*hand, 0.75)
    if t < c.st(1): out += word(540, 460, "PLEASE MAY I?", 1.0 * c.u(0.6, 0.9), "#E24D8A", 3 * math.sin(t * 5))
    if c.st(1) <= t < c.st(2): out += word(540, 460, "YES!", 1.3 * c.u(c.st(1), c.st(1) + 0.25), "#4E9A47", 4 * math.sin(t * 6))
    if t >= ping:
        p = clamp((t - ping) / 1.0)
        lx, ly = lerp(500, 742, p), lerp(1180, 1596, p * p) - 500 * p * (1 - p)
        if t < c.st(6): out += bow(lx, ly, 1.3, "#B07CE8", 720 * p)
    if ping <= t < c.st(3): out += word(540, 460, "PING!", 1.3 * c.u(ping, ping + 0.15), "#F2A93B", 7 * math.sin(t * 9))
    if c.st(3) <= t < c.st(4):
        m = lerp(c.st(3), c.en(3), 0.66)
        out += word(320, 460, "SAY SO", 1.0 * c.u(m - 0.6, m - 0.3), "#4FA3E0", 2 * math.sin(t * 5)) + word(790, 460, "HELP!", 1.0 * c.u(m + 0.3, m + 0.6), "#4E9A47", 2 * math.sin(t * 5 + 1))
    if c.st(4) <= t < c.st(5): out += word(540, 460, "SORRY!", 1.1 * c.u(c.st(4) + 1.3, c.st(4) + 1.6), "#6C7FD0", 3 * math.sin(t * 5))
    if c.st(5) <= t < c.st(6): out += hearts(540, 520, t, 4, 220, 1.0, c.u(c.st(5), c.st(5) + 0.3))
    if t >= c.st(6):
        p = c.u(c.st(6), tie)
        if t < tie: out += sock(lerp(tip[0], kx, p), lerp(tip[1], ky + 337, p), 1.2, 15 * math.sin(t * 9))
        else: out += word(540, 460, "SOCK KITE!", 1.05 * c.u(tie, tie + 0.3), "#E24D8A", 5 * math.sin(t * 6)) + sparkles(kx, ky + 60, t, 8, 260, c.u(tie, tie + 0.3))
    return out + badge(540, 240, 3, "HELP FIX IT", c.u(c.st(3), c.st(3) + 0.5))
def hearts(x, y, t, n=3, gap=140, s=0.9, on=1.0):
    return "".join(heart(x + gap * (k - (n - 1) / 2), y - 110 * ((t * 0.5 + k / n) % 1), s * on) for k in range(n)) if on > 0 else ""
def s6(c):
    t = c.t
    walk = c.u(0.1, c.en(0))
    back = c.u(c.st(3) + 0.1, c.st(3) + 1.0)
    hug = c.st(1) <= t < c.st(2)
    mx, my, tx, ty = 230, MOY, 540, 1545
    p = held(mx, my, 1.1, 130, -20)
    hand = (lerp(p[0], tx + 58, back), lerp(p[1], ty + 40, back))
    kx, ky = lerp(500, 560, back) + 24 * math.sin(t * 1.6), 900 + 20 * math.sin(t * 2.2)
    if hug: kx = 780 + 24 * math.sin(t * 1.6)
    elif t >= c.st(2): kx = lerp(780, kx, c.u(c.st(2), c.st(2) + 0.8))
    elif t < c.st(1): kx = lerp(kx, 780, c.u(c.st(1) - 0.7, c.st(1)))
    out = meadow(t) + kite(kx, ky, t, 0.95, 10 * math.sin(t * 1.6), last=2, hand=hand)
    out += mum(c, lerp(1250, 930, walk), 1280, 0.95, arms="offer" if c.op("MUM") else "down", flip=True, walk=t * 9 if walk < 1 else None)
    out += bongo(c, 750, 1440, 0.68, "grin", True, lift=0.8 + 0.2 * math.sin(t * 6) if c.op("BONGO") else 0.3 + 0.1 * math.sin(t * 3), look=6)
    out += mo(c, mx, my - (abs(math.sin(t * 7)) * 18 if c.st(4) <= t < c.st(5) else 0), 1.1, ((-95, 110), (130, -20)) if back < 0.9 else ("up" if c.st(4) <= t < c.st(5) else "offer"), "grin", rot=5 * math.sin(t * 4) if hug else 0)
    out += tilly(c, tx - 30, ty, 0.68, flip=t < c.st(3), f=6 if c.op("TILLY") else 3) + reel(*hand, 0.75)
    if hug:
        m = c.st(1) + 1.6
        out += thought(340, 800, 1.3 * c.u(m, m + 0.4), monkey(0, 18, 0.62, "hug", "smile", rot=4 * math.sin(t * 5), extra=BEARD), tail=-0.4) + word(540, 440, "100 YEARS?", 1.0 * c.u(m + 0.5, m + 0.8), "#F2A93B", 4 * math.sin(t * 5))
    if c.st(3) <= t < c.st(4): out += word(540, 500, "THANK YOU!", 1.05 * c.u(c.st(3) + 1.2, c.st(3) + 1.5), "#E24D8A", 3 * math.sin(t * 5))
    if c.st(4) <= t < c.st(5): out += hearts(540, 560, t, 4, 220, 1.0, c.u(c.st(4), c.st(4) + 0.3))
    if t >= c.st(5): out += word(540, 500, "MY SOCK!", 1.1 * c.u(c.en(5) - 0.9, c.en(5) - 0.6), "#4FA3E0", 5 * math.sin(t * 7))
    return out + badge(540, 240, 4, "GIVE IT BACK", c.u(c.st(2), c.st(2) + 0.5))
def s7(c):
    t = c.t
    ans, think = t >= c.st(3), c.st(2) <= t < c.st(3)
    j = abs(math.sin(t * 7)) * 22 if ans else 0
    out = meadow(t) + crayon(540, 1000 - j, 1.15, 6 * math.sin(t * 2.5)) + (sparkles(540, 980, t, 8, 300) if ans else "")
    if not ans:
        out += big_q(540, 480, "?", 1.0 * c.u(c.st(1), c.st(1) + 0.4) + (0.05 * math.sin(t * 6) if t > c.st(1) + 0.4 else 0)) if t > c.st(1) else ""
        if think: out += "".join(f'<circle cx="{sx * 60 + 540 + sx * 130}" cy="480" r="{16 + 9 * abs(math.sin(t * 4 + sx)):.0f}" fill="#4FA3E0"/>' for sx in (-1, 1))
    else:
        out += word(540, 460, "ASK FIRST!", 1.1 * c.u(c.st(3), c.st(3) + 0.3), "#4E9A47", 3 * math.sin(t * 5))
    out += bongo(c, 850, 1420 - j, 0.85, "grin", True, lift=0.8 if ans else 0.35 + 0.15 * math.sin(t * 3), look=6)
    out += mo(c, 220, MOY + 20 - j, 1.1, "up" if ans else ("hug" if think else "down"), "grin", rot=5 * math.sin(t * 3) if think else 0)
    return out + tilly(c, 520, 1570, 0.5)
def s8(c):
    t = c.t
    j = abs(math.sin(t * 3)) * 18
    px, py = 125, -40 + 12 * math.sin(t * 3)
    out = meadow(t) + kite(570 + 50 * math.sin(t * 1.4), 1060 + 18 * math.sin(t * 2), t, 0.9, 10 * math.sin(t * 1.4), last=2, hand=held(200, MOY + 10 - j, 1.05, px, py))
    out += mo(c, 200, MOY + 10 - j, 1.05, ((-95, 110), (px, py)), "grin")
    return out + bongo(c, 880, 1400 - j * 0.7, 0.8, "grin", True, lift=0.6 + 0.4 * math.sin(t * 3), look=-6) + tilly(c, 530, 1540, 0.55)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8]
