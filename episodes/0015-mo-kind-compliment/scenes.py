"""Scene animations for episode 15: Mo and the Kind Compliment. Each function draws one scene at time c.t (seconds)."""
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
def mo(c, x, y, s=1.0, arms="down", face="smile", **k):
    return monkey(x, y, s, arms, face, op=c.op("MO"), look=k.pop("look", 8), blink=c.blink(), **k)
def bongo(c, x, y, s=0.75, face="smile", flip=False, **k):
    return elephant(x, y, s, face, flip, op=c.op("BONGO"), blink=c.blink(1.1), **k)

# ---- new props for this episode ----
def meadow(t):
    """The sunny painting spot."""
    out = background("day", t) + tree(70, 1290, 0.85, True, 2 * math.sin(t * 1.4)) + tree(1020, 1270, 0.7, False, 2 * math.sin(t * 1.4 + 1))
    for k in range(7):
        x, y = 70 + 160 * k, 1600 + 26 * (k % 3)
        out += f'<path d="M{x} {y} v36" stroke="#3E9E4A" stroke-width="6"/>' + "".join(f'<circle cx="{x + 12 * math.cos(a * 1.257 + 0.2 * math.sin(t * 2 + k)):.0f}" cy="{y + 12 * math.sin(a * 1.257):.0f}" r="8" fill="{["#fff", "#FF9CC2", "#FFE066"][k % 3]}"/>' for a in range(5)) + f'<circle cx="{x}" cy="{y}" r="7" fill="#F2A93B"/>'
    return out
def art_rainbow(t=0.0, glow=0.0):
    """Bongo's painting: a rainbow, a sun and a smiley snail (glow 0..1 makes the snail pulse)."""
    b = '<rect x="-190" y="-150" width="380" height="300" fill="#DFF3FF"/><path d="M-190 90 Q0 50 190 90 V150 H-190 Z" fill="#86CF6E"/>'
    for i, col in enumerate(["#E24D4D", "#F2A93B", "#FFE066", "#4E9A47", "#4FA3E0", "#9B6BD0"]):
        r = 130 - 17 * i
        b += f'<path d="M{-55 - r} 90 A{r} {r} 0 0 1 {-55 + r} 90" stroke="{col}" stroke-width="18" fill="none"/>'
    rays = "".join(f'<path d="M0 -50 V-66" stroke="#F2A93B" stroke-width="8" stroke-linecap="round" transform="rotate({45 * k + 20 * t:.0f})"/>' for k in range(8))
    b += g(120, -84, 0.85, rays + '<circle r="42" fill="#FFD93B" stroke="#F2A93B" stroke-width="5"/>')
    return b + g(136, 96, 1 + glow * (0.2 + 0.08 * math.sin(t * 7)), '<path d="M34 26 H-20 Q-42 24 -36 -14" stroke="#F2C48D" stroke-width="18" fill="none" stroke-linecap="round"/><path d="M-42 -30 l-6 -20 M-28 -30 l5 -20" stroke="#C98F4E" stroke-width="4" stroke-linecap="round"/><circle cx="-36" cy="-20" r="18" fill="#F2C48D"/><circle cx="-43" cy="-23" r="3.5" fill="#3A2414"/><circle cx="-29" cy="-23" r="3.5" fill="#3A2414"/><path d="M-44 -14 Q-36 -5 -28 -14" stroke="#3A2414" stroke-width="3.5" fill="none" stroke-linecap="round"/><circle cx="10" cy="2" r="28" fill="#E24D8A" stroke="#B03068" stroke-width="4"/><path d="M10 2 q9 -9 10 3 q-3 15 -17 9 q-14 -13 2 -25" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round"/>')
def art_moon(t=0.0, smile=0.0):
    """Mo's painting: a big yellow crescent that is really a banana (smile 0..1 adds its stalk and face)."""
    b = '<rect x="-190" y="-150" width="380" height="300" fill="#2B3A78"/>' + "".join(star(x, y, 0.32 + 0.06 * math.sin(t * 4 + x), "#FFF4C2") for x, y in [(-140, -100), (-120, 90), (140, -104), (150, 84), (0, -122)])
    b += g(0, -22, 1.75, '<path d="M-60 -18 Q0 96 60 -18 Q0 26 -60 -18 Z" fill="#FFD93B" stroke="#C9A21A" stroke-width="4" stroke-linejoin="round"/>' + (f'<path d="M-60 -18 l{-13 * smile:.0f} {-11 * smile:.0f}" stroke="#6B4A1E" stroke-width="8" stroke-linecap="round"/><circle cx="60" cy="-18" r="{4.5 * smile:.1f}" fill="#6B4A1E"/>' if smile > 0 else ""), rot=-10)
    if smile > 0: b += g(3, 14, 0.9 * smile, '<circle cx="-22" cy="-8" r="6" fill="#3A2414"/><circle cx="22" cy="-8" r="6" fill="#3A2414"/><path d="M-14 6 Q0 20 14 6" stroke="#3A2414" stroke-width="5" fill="none" stroke-linecap="round"/>')
    return b
def easel(x, y, art, s=1.0, rot=0):
    """A painting on an easel; (x, y) is the ground between its feet, art is centred 330 above it."""
    return g(x, y, s, '<path d="M-60 -480 L-170 0 M60 -480 L170 0 M0 -480 V-30" stroke="#9C6B3C" stroke-width="20" stroke-linecap="round"/><rect x="-206" y="-502" width="412" height="332" rx="10" fill="#fff" stroke="#C9A06A" stroke-width="8"/>'
                      f'<g transform="translate(0,-336)">{art}</g><rect x="-215" y="-176" width="430" height="24" rx="10" fill="#B5813F" stroke="#7A5230" stroke-width="5"/>', rot=rot)
def brush(x, y, s=1.0, rot=0, col="#E24D4D"):
    return g(x, y, s, f'<rect x="-8" y="-20" width="16" height="130" rx="8" fill="#F2A93B" stroke="#A8651A" stroke-width="4"/><rect x="-12" y="-42" width="24" height="26" fill="#BFC9D4"/><path d="M-14 -42 Q-18 -72 0 -92 Q18 -72 14 -42 Z" fill="{col}"/>', rot=rot)
def button(x, y, s=1.0, col="#4FA3E0", rot=0):
    return g(x, y, s, f'<circle r="36" fill="{col}" stroke="#3A2414" stroke-opacity="0.4" stroke-width="6"/><circle r="24" fill="none" stroke="#fff" stroke-opacity="0.6" stroke-width="4"/>' + "".join(f'<circle cx="{a}" cy="{b}" r="5" fill="#3A2414"/>' for a in (-9, 9) for b in (-9, 9)), rot=rot)
def piggy(x, y, s=1.0, rot=0):
    b = '<rect x="-62" y="38" width="28" height="42" rx="10" fill="#E77FA5"/><rect x="32" y="38" width="28" height="42" rx="10" fill="#E77FA5"/><path d="M-96 0 q-26 -6 -18 -26" stroke="#E77FA5" stroke-width="9" fill="none" stroke-linecap="round"/>'
    b += '<ellipse rx="100" ry="66" fill="#FF9CC2" stroke="#E24D8A" stroke-width="6"/><path d="M40 -54 L58 -92 L82 -42 Z" fill="#FF9CC2" stroke="#E24D8A" stroke-width="6" stroke-linejoin="round"/><ellipse cx="98" cy="6" rx="22" ry="26" fill="#FFC4DA" stroke="#E24D8A" stroke-width="5"/><circle cx="94" cy="6" r="4" fill="#B03068"/><circle cx="106" cy="6" r="4" fill="#B03068"/><circle cx="58" cy="-18" r="8" fill="#3A2414"/><rect x="-34" y="-62" width="54" height="10" rx="5" fill="#B03068"/>'
    return g(x, y, s, b, rot=rot)
def tubes():
    """Cardboard tube binoculars, held up to the monkey's eyes (drawn in the monkey's own space)."""
    b = limb(-62, 20, -66, -82, BROWN, 22, LIGHT) + limb(62, 20, 66, -82, BROWN, 22, LIGHT)
    for dx in (-31, 31):
        b += f'<circle cx="{dx}" cy="-98" r="33" fill="#C99A5B" stroke="#8F6430" stroke-width="7"/><circle cx="{dx}" cy="-98" r="22" fill="#fff"/><circle cx="{dx + 5}" cy="-97" r="12" fill="{DARK}"/><circle cx="{dx + 9}" cy="-102" r="4" fill="#fff"/>'
    return b
def bubble(x, y, s, tx, ty, body):
    """A speech bubble pointing at (tx, ty) in the bubble's own space."""
    return g(x, y, s, f'<path d="M-60 110 L{tx} {ty} L60 110 Z" fill="#fff" stroke="#BFD6E8" stroke-width="10" stroke-linejoin="round"/><rect x="-230" y="-140" width="460" height="270" rx="90" fill="#fff" stroke="#BFD6E8" stroke-width="10"/><path d="M-52 112 L52 112 L48 128 L-48 128 Z" fill="#fff"/>' + body)
def castle(x, y, s=1.0, t=0.0):
    b = ""
    for dx, h in ((-130, 250), (130, 250), (0, 360)):
        b += f'<rect x="{dx - 55}" y="{-h}" width="110" height="{h}" fill="#F0CB82" stroke="#C99A4B" stroke-width="7"/>' + "".join(f'<rect x="{dx - 62 + 46 * k}" y="{-h - 30}" width="32" height="36" fill="#F0CB82" stroke="#C99A4B" stroke-width="6"/>' for k in range(3))
        b += f'<path d="M{dx - 16} {-h + 100} v-26 q16 -26 32 0 v26 Z" fill="#A87A35"/>'
    b += '<rect x="-190" y="-120" width="380" height="120" fill="#F7D998" stroke="#C99A4B" stroke-width="7"/><path d="M-40 0 V-50 Q0 -104 40 -50 V0 Z" fill="#A87A35"/><path d="M0 -390 V-480" stroke="#7A5230" stroke-width="8"/>'
    return g(x, y, s, b + f'<path d="M4 -478 Q40 {-470 + 10 * math.sin(t * 6):.0f} 84 {-456 + 14 * math.sin(t * 6):.0f} L4 -426 Z" fill="#E24D4D"/>')
def hearts(x, y, t, n=3, gap=140, s=0.9, on=1.0):
    return "".join(heart(x + gap * (k - (n - 1) / 2), y - 110 * ((t * 0.5 + k / n) % 1), s * on) for k in range(n)) if on > 0 else ""

# ---- scenes ----
def s0(c):
    t = c.t
    j = abs(math.sin(t * 3)) * 18
    out = meadow(t) + easel(540, 1330, art_rainbow(t), 1.0)
    out += mo(c, 200, MOY + 20 - j, 1.1, ((-95, 110), (130 + 25 * math.sin(t * 8), -100)), "grin")
    out += bongo(c, 880, 1410 - j * 0.6, 0.82, "grin", True, lift=0.6 + 0.4 * math.sin(t * 3), look=-6) + tilly(c, 530, 1540, 0.6)
    return out + "".join(heart(330 + 420 * k, 820 + 24 * math.sin(t * 3 + k * 2), 0.9 + 0.12 * math.sin(t * 5 + k)) for k in (0, 1))
def s1(c):
    t = c.t
    joy = c.u(c.st(2), c.st(2) + 0.4) * (1 - c.u(c.st(3), c.st(3) + 0.6))
    out = meadow(t) + easel(600, 1310, art_rainbow(t, c.u(c.st(1), c.st(1) + 0.4) * (1 - c.u(c.en(1), c.en(1) + 0.4))), 1.0)
    paint = t < c.st(1)
    ears = "".join(f'<ellipse cx="{-40 - 25 * joy:.0f}" cy="-55" rx="{34 + 46 * abs(math.sin(t * 9)):.0f}" ry="82" fill="#8C97A5"/><ellipse cx="{-40 - 25 * joy:.0f}" cy="-55" rx="{20 + 32 * abs(math.sin(t * 9)):.0f}" ry="58" fill="#F7B8C8"/>' for _ in range(1)) if joy > 0.3 else ""
    bx, by = 880, 1390 - abs(math.sin(t * 8)) * 34 * joy
    out += (g(bx, by, 0.8, ears, True) if ears else "")
    out += bongo(c, bx, by, 0.8, "grin", True, lift=0.75 + 0.2 * math.sin(t * 7) if paint else 0.3 + 0.6 * joy, look=-6)
    if paint: out += brush(bx - 128 - 6 * math.sin(t * 7), 1262 - 22 * math.sin(t * 7), 0.8, -35, "#4FA3E0")
    ask = c.st(3) <= t < c.st(4)
    out += mo(c, 180, MOY, 1.05, pose("offer", "wave", 0.5 + 0.5 * math.sin(t * 5)) if paint else ("wide" if ask else "down"), "o" if joy > 0.5 else "grin", rot=4 * math.sin(t * 4) if ask else 0)
    if paint: out += brush(180 + 1.05 * lerp(150, 130, 0.5 + 0.5 * math.sin(t * 5)), MOY - 30 + 1.05 * lerp(30, -100, 0.5 + 0.5 * math.sin(t * 5)), 0.8, 20)
    out += tilly(c, 510, 1545, 0.66, flip=t >= c.st(3), f=6 if c.op("TILLY") else 3)
    if joy > 0: out += word(540, 680, "FLAP FLAP!", 0.85 * joy, "#8C97A5", 5 * math.sin(t * 9)) + hearts(850, 1190, t, 3, 120, 0.8, joy)
    if t >= c.st(4): out += word(540, 680, "COMPLIMENT", 0.95 * c.u(c.st(4) + 0.7, c.st(4) + 1.1), "#E24D8A", 3 * math.sin(t * 5))
    return out
def s2(c):
    t = c.t
    out = meadow(t)
    shake = c.st(1) - 0.1 <= t < c.en(1)
    hold = 1 - c.u(c.st(2), c.st(2) + 0.6)
    pop = c.u(0.1, 0.5) * hold
    up = c.u(c.st(1) - 0.2, c.st(1) + 0.3)
    take = c.st(4) <= t < c.st(5)
    if t < c.st(1): out += word(540, 640, "HOW MUCH?", 0.9 * c.u(0.6, 0.9), "#F2A93B", 4 * math.sin(t * 5)) + "".join(big_q(230 + 310 * k, 870 + 18 * math.sin(t * 4 + k), "?", 0.5 * c.u(0.9 + 0.2 * k, 1.2 + 0.2 * k)) for k in range(3))
    arms = ((-88, lerp(30, -165, up)), (88, lerp(30, -165, up))) if pop > 0.4 else ("up" if take else "down")
    mx, my = 330, MOY + 10 - (abs(math.sin(t * 8)) * 24 if take else 0)
    out += mo(c, mx, my, 1.1, arms, "grin" if take or t < c.st(1) else "o" if shake else "smile")
    if pop > 0: out += piggy(mx + (16 * math.sin(t * 22) if shake else 0), lerp(my + 40, my - 250, up), 0.98 * pop, 180 * up + (8 * math.sin(t * 18) if shake else 0))
    if t < c.st(1) and pop > 0.4: out += limb(mx - 100, my + 40, mx - 82, my + 44, BROWN, 22, LIGHT) + limb(mx + 100, my + 40, mx + 82, my + 44, BROWN, 22, LIGHT)
    d = c.en(1) - c.st(1)
    for k, (tx, f) in enumerate([(130, 0.52), (520, 0.62), (330, 0.84)]):
        a = c.st(1) + d * f
        u = clamp((t - a) / 0.55)
        if u > 0:
            x, y = lerp(mx, tx, u), lerp(my - 200, 1590, u * u) - 90 * math.sin(math.pi * u)
            out += banana(x, y, 1.0 , 360 * u) if k == 2 else button(x, y, 0.9, ["#4FA3E0", "#E24D4D"][k], 300 * u)
    out += bongo(c, 880, 1330, 0.7, "smile", True, lift=0.35 + 0.15 * math.sin(t * 3), look=-6)
    out += tilly(c, 770, 1560, 0.68, flip=True, f=6 if c.op("TILLY") else 3)
    if c.st(2) <= t < c.st(3): out += word(540, 680, "FREE!", 1.2 * c.u(c.st(2) + 1.5, c.st(2) + 1.8), "#4E9A47", 5 * math.sin(t * 6))
    if c.st(3) <= t < c.st(4):
        p = c.u(c.st(3), c.st(3) + 0.4)
        out += bubble(540, 760, 1.35 * p, 130, 250, label(0, -40, "KIND WORDS", 56, "#E24D8A") + "".join(heart(-90 + 90 * k, 62, 0.8 + 0.15 * math.sin(t * 5 + k)) for k in range(3)))
    if take: out += word(540, 640, "100!", 1.2 * c.u(c.st(4) + 0.4, c.st(4) + 0.7), "#F2A93B", 6 * math.sin(t * 8)) + "".join(heart(100 + 176 * (k % 6), 800 + 130 * (k // 6) + 18 * math.sin(t * 5 + k), 0.75 * c.u(c.st(4) + 0.3 + 0.06 * k, c.st(4) + 0.6 + 0.06 * k)) for k in range(12))
    if t >= c.st(5): out += "".join(big_q(180 + 240 * k, 780 + 16 * math.sin(t * 4 + k), str(k + 1), 0.8 * c.u(c.st(5) + 0.2 * k, c.st(5) + 0.3 + 0.2 * k), ["#4FA3E0", "#4E9A47", "#F2A93B", "#E24D8A"][k]) for k in range(4))
    return out
def s3(c):
    t = c.t
    see = c.u(c.st(2), c.st(2) + 0.5)
    mine = c.u(c.st(3), c.st(3) + 0.4)
    out = meadow(t) + easel(620, 1310, art_rainbow(t, see), 1.05)
    if c.st(2) <= t < c.st(3): out += f'<circle cx="763" cy="1057" r="{84 + 6 * math.sin(t * 7):.0f}" fill="none" stroke="#E24D8A" stroke-width="12"/>' + sparkles(763, 1057, t, 6, 135, see)
    out += bongo(c, 890, 1400, 0.8, "o" if mine and not c.op("BONGO") else "grin", True, lift=lerp(0.3 + 0.15 * math.sin(t * 3), 0.8 + 0.2 * math.sin(t * 6), mine), look=lerp(-6, 9, mine))
    tube = t >= c.st(1)
    out += mo(c, 220 + 10 * math.sin(t * 2), MOY, 1.15, "down" if not tube else ((-66, -82), (66, -82)), "grin", rot=(7 * math.sin(t * 2.2) if c.st(1) <= t < c.st(2) else 5) if tube else 3 * math.sin(t * 3), extra=tubes() if tube else "")
    out += tilly(c, 520, 1560, 0.64, f=6 if c.op("TILLY") else 3)
    if c.st(1) <= t < c.st(2): out += word(330, 640, "LOOK, LOOK", 0.8 * c.u(c.st(1), c.st(1) + 0.3), "#4FA3E0", 4 * math.sin(t * 5))
    if mine > 0: out += word(700, 640, "MY TRUNK!", 0.85 * mine, "#8C97A5", 5 * math.sin(t * 7))
    return out + badge(540, 240, 1, "LOOK", c.u(0.1, 0.6))
def s4(c):
    t = c.t
    out = meadow(t)
    warm = c.u(c.st(4) + 0.8, c.st(4) + 1.6)
    jb = abs(math.sin(t * 8)) * 22 if c.en(1) < t < c.en(1) + 0.9 or t > c.st(5) else 0
    if warm > 0:
        out += f'<circle cx="270" cy="1310" r="{(290 + 16 * math.sin(t * 5)) * warm:.0f}" fill="#FFE066" opacity="0.45"/><circle cx="270" cy="1310" r="{(215 + 12 * math.sin(t * 5 + 1)) * warm:.0f}" fill="#FFD93B" opacity="0.45"/>'
    out += easel(580, 1270, art_rainbow(t, 1 if c.st(1) <= t < c.st(2) else 0), 0.8)
    talk = c.st(1) <= t < c.st(2)
    out += mo(c, 270, MOY, 1.15, "offer" if talk else (pose("hug", ((-30, 50), (30, 50)), 0.5 + 0.5 * math.sin(t * 4)) if warm > 0 else "down"), "o" if c.st(3) - 0.5 < t < c.st(4) else "grin", rot=5 * math.sin(t * 4) if warm > 0 else 0)
    out += bongo(c, 840, 1390 - jb, 0.9, "grin", True, lift=0.75 + 0.2 * math.sin(t * 6) if c.op("BONGO") else 0.3, look=-7)
    out += tilly(c, 560, 1570, 0.6, flip=False, f=6 if c.op("TILLY") else 3)
    if t < c.st(1): out += word(540, 620, "I LIKE...", 0.95 * c.u(c.st(0) + 1.8, c.st(0) + 2.2), "#E24D8A", 3 * math.sin(t * 5))
    if talk: out += word(540, 620, "SMILEY SNAIL!", 0.85 * c.u(c.st(1) + 0.8, c.st(1) + 1.1), "#F2A93B", 3 * math.sin(t * 5))
    if c.st(2) <= t < c.st(3): out += word(600, 620, "MONKEY?", 0.95 * c.u(c.en(2) - 0.9, c.en(2) - 0.6), "#8B5A2B", 6 * math.sin(t * 7))
    if c.st(3) <= t < c.st(4): out += big_q(540, 640, "?", 0.9 * c.u(c.st(3) + 0.8, c.st(3) + 1.1) + 0.04 * math.sin(t * 6))
    if t >= c.st(4): out += word(540, 620, "HA HA HA!", 0.9 * c.u(c.st(4) + 1.2, c.st(4) + 1.5), "#4E9A47", 5 * math.sin(t * 7)) + hearts(270, 1080, t, 3, 150, 0.9, warm)
    return out + badge(540, 240, 2, "SAY IT", c.u(0.1, 0.6))
def s5(c):
    t = c.t
    out = meadow(t)
    fast = c.st(1) <= t < c.st(3)
    true = t >= c.st(3) + 1.5
    out += bongo(c, 880, 1350, 0.72, "o" if fast else "grin", True, lift=0.35 + 0.2 * math.sin(t * 3), look=-6)
    if fast:
        p = c.u(c.st(1) + 0.4, c.st(1) + 0.8) * (1 - c.u(c.st(3) - 0.3, c.st(3)))
        run = "".join(f'<path d="M{-190 - 30 * ((t * 5 + k * 0.4) % 1):.0f} {-50 + 42 * k} h70" stroke="#4FA3E0" stroke-width="10" stroke-linecap="round"/>' for k in range(4))
        out += thought(480, 780, 1.45 * p, run + tortoise(16 + 6 * math.sin(t * 20), 10 - 7 * abs(math.sin(t * 16)), 0.66, "grin", walk=t * 26) + star(60, -118, 0.7), tail=-1)
    arms = "wave" if c.st(1) <= t < c.en(1) else ("up" if c.st(3) <= t < c.st(3) + 1.2 else ("offer" if c.op("MO") else "down"))
    out += mo(c, 260, MOY, 1.15, arms, "o" if c.st(3) - 0.4 <= t < c.st(3) + 1.4 else "grin", rot=4 * math.sin(t * 3) if fast else 0)
    glow = c.u(c.st(4), c.st(4) + 0.4)
    out += tilly(c, 690, 1540 - 14 * abs(math.sin(t * 6)) * glow, 0.95, flip=True, f=8 if c.st(2) <= t < c.en(2) else 3)
    if t < c.st(1): out += word(540, 640, "TRUE + KIND", 0.9 * c.u(c.st(0) + 1.6, c.st(0) + 2.0), "#4E9A47", 3 * math.sin(t * 5)) + hearts(540, 900, t, 3, 200, 0.9, c.u(c.st(0) + 1.8, c.st(0) + 2.2))
    if true: out += word(540, 640, "SO PATIENT!", 0.9 * c.u(c.st(3) + 2.2, c.st(3) + 2.5), "#E24D8A", 3 * math.sin(t * 5)) + hearts(690, 1240, t, 3, 150, 0.9, glow)
    return out + badge(540, 240, 3, "MEAN IT", c.u(0.1, 0.6))
def s6(c):
    t = c.t
    walk = c.u(0.2, c.en(0) + 0.2)
    ban = c.u(c.st(3) + 1.3, c.st(3) + 1.7)
    end = t >= c.st(5)
    j = abs(math.sin(t * 7)) * 20 if end else 0
    out = meadow(t) + easel(540, 1310, art_moon(t, ban), 1.05, 2 * math.sin(t * 8) if end else 0)
    out += mum(c, lerp(1280, 900, walk), 1330 - j, 1.05, arms="offer" if c.op("MUM") else ("up" if end else "down"), flip=True, walk=t * 9 if walk < 1 else None)
    arms = "wide" if c.st(3) <= t < c.st(4) else ("up" if end else ("hug" if c.st(1) <= t < c.st(2) else "down"))
    out += mo(c, 190, MOY - j, 1.05, arms, "grin", rot=3 * math.sin(t * 3))
    out += bongo(c, 660, 1490 - j * 0.6, 0.62, "grin", True, lift=0.8 + 0.2 * math.sin(t * 6) if t >= c.st(4) else 0.3 + 0.1 * math.sin(t * 3), look=-6)
    out += tilly(c, 390, 1550, 0.5, f=6 if c.op("TILLY") else 3)
    if c.st(1) <= t < c.st(2): out += word(540, 620, "MOON!", 0.95 * c.u(c.en(1) - 0.7, c.en(1) - 0.4), "#4B5CA0", 3 * math.sin(t * 5))
    if c.st(3) <= t < c.st(4):
        out += word(540, 620, "THANK YOU!", 0.9 * c.u(c.st(3), c.st(3) + 0.3), "#E24D8A", 3 * math.sin(t * 5)) if ban <= 0 else word(540, 620, "BANANA!", 0.95 * ban, "#F2A93B", 5 * math.sin(t * 7))
    if c.st(4) <= t < c.st(5): out += hearts(540, 700, t, 4, 230, 1.0, c.u(c.st(4), c.st(4) + 0.3))
    if end: out += word(540, 620, "HA HA HA!", 0.9 * c.u(c.st(5), c.st(5) + 0.3), "#4E9A47", 5 * math.sin(t * 7)) + confetti(t)
    return out + badge(540, 240, 4, "THANK YOU", c.u(c.st(2), c.st(2) + 0.5))
def s7(c):
    t = c.t
    ans = t >= c.st(2)
    think = c.st(1) <= t < c.st(2)
    out = meadow(t) + '<ellipse cx="540" cy="1190" rx="330" ry="56" fill="#F7E3B0"/>' + castle(540, 1190, 1.1, t)
    if not ans:
        out += big_q(850, 560, "?", 0.95 * c.u(0.8, 1.2) + 0.05 * math.sin(t * 6))
        if think: out += "".join(f'<circle cx="{420 + 120 * k}" cy="560" r="{16 + 9 * abs(math.sin(t * 4 + k)):.0f}" fill="#4FA3E0"/>' for k in range(3))
    else:
        out += word(540, 500, "TALL TOWERS!", 0.95 * c.u(c.st(2) + 0.8, c.st(2) + 1.1), "#E24D8A", 3 * math.sin(t * 5)) + sparkles(540, 900, t, 8, 300)
    j = abs(math.sin(t * 7)) * 22 if ans else 0
    out += bongo(c, 850, 1420 - j, 0.85, "grin", True, lift=0.8 if ans else 0.35 + 0.15 * math.sin(t * 3), look=-6)
    out += mo(c, 220, MOY + 20 - j, 1.1, "up" if ans else ("hug" if think else "down"), "grin", rot=5 * math.sin(t * 3) if think else 0)
    return out + tilly(c, 520, 1560, 0.5)
def s8(c):
    t = c.t
    j = abs(math.sin(t * 3)) * 18
    out = meadow(t) + easel(540, 1370, art_moon(t, 1.0) if math.sin(t * 1.2) < 0 else art_rainbow(t, 0.5), 0.95)
    out += mo(c, 200, MOY + 10 - j, 1.05, ((-95, 110), (130 + 30 * math.sin(t * 8), -100)), "grin")
    out += bongo(c, 880, 1400 - j * 0.7, 0.8, "grin", True, lift=0.6 + 0.4 * math.sin(t * 3), look=-6)
    return out + tilly(c, 530, 1530, 0.55) + "".join(heart(130 + 820 * k, 880 + 30 * math.sin(t * 2 + k), 1.0 + 0.15 * math.sin(t * 4 + k)) for k in (0, 1))
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8]
