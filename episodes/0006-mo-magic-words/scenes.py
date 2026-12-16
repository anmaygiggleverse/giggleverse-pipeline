"""Scene animations for episode 6: Mo and the Magic Words. Each function draws one scene at time c.t (seconds)."""
import math
from rig import *

MUMC = "#7A4E26"
MOY, BY, TY = 1340, 1390, 1500   # feet on the ground
TREEX = 880

# ---- small props for this episode ----
def basket(x, y, s=1.0, n=4):
    """A woven basket holding n bananas."""
    b = ""
    for i in range(n):
        b += banana(-45 + 30 * i, -55 - 8 * (i % 2), 0.6, -25 + 15 * i)
    b += ('<path d="M-95 -50 L-75 40 Q0 60 75 40 L95 -50 Z" fill="#D9A066" stroke="#9A6B2E" stroke-width="6" stroke-linejoin="round"/>'
          + "".join(f'<path d="M{-88 + 6 * k} {-30 + 22 * k} H{88 - 6 * k}" stroke="#B5813F" stroke-width="5"/>' for k in range(3))
          + '<path d="M-80 -50 Q0 -150 80 -50" stroke="#9A6B2E" stroke-width="10" fill="none"/>')
    return g(x, y, s, b)
def badge(x, y, num, label, pop=1.0):
    """A step-number badge with a short label."""
    if pop <= 0: return ""
    s = 0.6 + 0.4 * ease(pop) + 0.08 * math.sin(math.pi * clamp(pop * 1.2))
    fs = 62 if len(label) <= 8 else (46 if len(label) <= 11 else 40)
    b = (f'<rect x="-280" y="-70" width="560" height="140" rx="70" fill="#fff" stroke="#F2A93B" stroke-width="10"/>'
         f'<circle cx="-210" cy="0" r="56" fill="#F2A93B"/>'
         f'<text x="-210" y="22" font-family="sans-serif" font-weight="bold" font-size="66" fill="#fff" text-anchor="middle">{num}</text>'
         f'<text x="40" y="{fs * 0.36:.0f}" font-family="sans-serif" font-weight="bold" font-size="{fs}" fill="#3A2414" text-anchor="middle">{label}</text>')
    return g(x, y, s, b)
def word(x, y, txt, s=1.0, col="#E24D8A", rot=0):
    """A sparkly word cloud like PLEASE or THANK YOU."""
    w = 70 + 46 * len(txt)
    b = (f'<rect x="{-w / 2:.0f}" y="-62" width="{w:.0f}" height="124" rx="62" fill="#fff" stroke="{col}" stroke-width="10"/>'
         f'<text y="24" font-family="sans-serif" font-weight="bold" font-size="72" fill="{col}" text-anchor="middle">{txt}</text>'
         + star(-w / 2 + 6, -60, 0.6) + star(w / 2 - 6, 56, 0.5))
    return g(x, y, s, b, rot=rot)
def star(x, y, s=1.0, col="#FFD93B"):
    pts = " ".join(f"{x + (40 if i % 2 == 0 else 17) * s * math.cos(math.pi * i / 5 - math.pi / 2):.0f},{y + (40 if i % 2 == 0 else 17) * s * math.sin(math.pi * i / 5 - math.pi / 2):.0f}" for i in range(10))
    return f'<polygon points="{pts}" fill="{col}" stroke="#E0A800" stroke-width="3"/>'
def sparkles(x, y, t, n=6, r=90, on=1.0):
    if on <= 0: return ""
    return "".join(star(x + r * math.cos(t * 3 + k * 6.28 / n), y + r * 0.7 * math.sin(t * 3 + k * 6.28 / n), (0.35 + 0.2 * abs(math.sin(t * 5 + k))) * on) for k in range(n))
def bowl(x, y, s=1.0):
    """A bowl of orange slices."""
    b = ""
    for i in range(5):
        cx = -60 + 30 * i
        b += (f'<path d="M{cx - 30} -30 A30 30 0 0 1 {cx + 30} -30 Z" fill="#FF9F1C" stroke="#E07B00" stroke-width="4" transform="rotate({-20 + 10 * i} {cx} -30)"/>'
              f'<path d="M{cx - 20} -32 A20 20 0 0 1 {cx + 20} -32" stroke="#FFD08A" stroke-width="5" fill="none" transform="rotate({-20 + 10 * i} {cx} -30)"/>')
    b += '<path d="M-100 -30 H100 Q95 50 0 55 Q-95 50 -100 -30 Z" fill="#4FA3E0" stroke="#2E78B5" stroke-width="6"/><path d="M-70 0 H70" stroke="#fff" stroke-width="6" opacity="0.5"/>'
    return g(x, y, s, b)
def say(x, y, txt, size=58, col="#3A2414"):
    return f'<text x="{x}" y="{y}" font-family="sans-serif" font-weight="bold" font-size="{size}" fill="{col}" text-anchor="middle">{txt}</text>'
def big_q(x, y, txt, s=1.0, col="#E24D8A", size=130):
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
def toys(x, y, t):
    """A little toy box with a ball and blocks, for the quiz."""
    return (f'<rect x="{x - 110}" y="{y - 90}" width="220" height="120" rx="12" fill="#E05A47" stroke="#A83A2C" stroke-width="6"/>'
            f'<circle cx="{x - 40}" cy="{y - 110 + 6 * math.sin(t * 4):.0f}" r="40" fill="#4FA3E0" stroke="#2E78B5" stroke-width="5"/>'
            f'<rect x="{x + 10}" y="{y - 150}" width="60" height="60" rx="6" fill="#FFD93B" stroke="#C9A21A" stroke-width="5" transform="rotate({8 * math.sin(t * 3):.0f} {x + 40} {y - 120})"/>'
            f'<rect x="{x + 30}" y="{y - 205}" width="46" height="46" rx="6" fill="#86CF6E" stroke="#4E9A47" stroke-width="5"/>')
def scene_bg(t, sway=None):
    return background("day", t) + tree(TREEX, 1420, 1.35, sway=4 * math.sin(t * 1.5) if sway is None else sway)
def mum(c, x, y=1330, s=1.2, arms=None, face="smile", flip=False, look=10, walk=None, extra=""):
    sp = c.op("MUM")
    return monkey(x, y, s, arms or ("wave" if sp > 0 else "down"), face, flip=flip, look=look, bow=True, c=MUMC, op=sp, walk=walk, blink=c.blink(2), extra=extra)
def held_banana():
    """A banana in the monkey's raised right hand (local coordinates)."""
    return banana(140, 20, 0.8, -60)

# ---- scenes ----
def s0(c):
    t = c.t
    out = scene_bg(t)
    out += basket(720, 1520, 1.0)
    out += word(300, 820 + bob(t, 2, 12), "PLEASE", 0.9, "#E24D8A", -6) + word(760, 900 + bob(t, 2, 12, 1.5), "THANK YOU", 0.8, "#4E9A47", 5)
    out += monkey(260, MOY - abs(math.sin(t * 5)) * 30, 1.15, "wave", "grin", look=8, blink=c.blink())
    out += tortoise(560, TY + 20, 0.55, flip=True, look=-6, blink=c.blink(2), headbob=bob(t, 3, 6))
    out += elephant(900, BY + 20, 0.75, "grin", flip=True, lift=0.4 + 0.3 * math.sin(t * 3), look=-8, blink=c.blink(1))
    return out
def s1(c):
    t = c.t
    arrive = c.u(c.st(1), c.en(1))
    mx = lerp(-180, 300, arrive)
    hop = abs(math.sin(t * 8)) * 50 if 0 < arrive < 1 else 0
    demand = c.st(2) <= t < c.en(2)
    out = scene_bg(t)
    out += basket(720, 1520, 1.0)
    if demand:  # grabby hands and a shouty burst
        out += g(330, 900, 0.85 + 0.05 * math.sin(t * 20), '<text y="30" font-family="sans-serif" font-weight="bold" font-size="120" fill="#E24D8A" stroke="#fff" stroke-width="8" paint-order="stroke" text-anchor="middle">NOW!</text>', rot=-8)
    arms = "wide" if demand else ("down" if arrive >= 1 else "down")
    out += monkey(mx + (8 * math.sin(t * 30) if demand else 0), MOY - hop, 1.2, "offer" if demand else arms, "o" if demand and c.op("MO") == 0 else "grin",
                  op=c.op("MO"), look=8, blink=c.blink(), walk=t * 16 if 0 < arrive < 1 else None)
    slow_blink = c.st(3) <= t < c.en(3) and (t - c.st(3)) % 1.2 < 0.5
    tface = "o" if demand else "smile"
    out += tortoise(560, TY, 0.6, tface, flip=True, look=-6, op=c.op("TILLY"), blink=slow_blink or c.blink(2), headbob=bob(t, 3, 6))
    if t >= c.st(4):
        out += big_q(480, 1000, "?", 0.5 + 0.05 * math.sin(t * 5), "#4E9A47", 140)
    return out
def s2(c):
    t = c.t
    bin_ = c.u(c.st(2) - 0.8, c.st(2) + 0.2)
    wave = c.st(3) <= t < c.en(5)
    out = scene_bg(t)
    out += basket(720, 1520, 1.0)
    # Mo checks his tail
    check = c.st(0) <= t < c.en(0)
    out += monkey(300, MOY, 1.2, "wide" if check else "down", "o" if check and t < c.st(0) + 1.2 else "grin", op=c.op("MO"),
                  look=-10 if check and t < c.st(0) + 1.4 else 8, blink=c.blink(), rot=-10 * math.sin(t * 4) if check else 0)
    out += tortoise(560, TY, 0.6, flip=True, look=8 if t >= c.st(2) else -6, op=c.op("TILLY"), blink=c.blink(2), headbob=bob(t, 3, 6))
    bx = lerp(1250, 900, bin_)
    lift = (0.6 + 0.35 * math.sin(t * 9)) if wave else 0.3
    out += elephant(bx, BY, 0.8, "o" if c.st(4) <= t < c.en(4) else "grin", flip=True, lift=lift, op=c.op("BONGO"), look=-8, blink=c.blink(1.1),
                    walk=t * 10 if 0 < bin_ < 1 else None)
    if c.st(2) <= t < c.en(2):
        out += word(820, 820, "ABRACADABRA!", 0.6 + 0.03 * math.sin(t * 6), "#8C5BD6", -4)
    if c.st(3) <= t < c.en(3):
        out += sparkles(780, 1060, t, 6, 80)
    if c.st(4) <= t < c.en(4):  # a sad little puff
        u = (t - c.st(4)) / max(0.1, c.en(4) - c.st(4))
        out += f'<circle cx="760" cy="{1050 - 60 * u:.0f}" r="{30 + 30 * u:.0f}" fill="#fff" opacity="{0.8 * (1 - u):.2f}"/>'
    return out
def s3(c):
    t = c.t
    out = scene_bg(t)
    out += basket(720, 1520, 1.0)
    pop1 = c.u(0.3, 0.8)
    if t < c.st(1) or t >= c.st(2):
        out += word(300, 760, "PLEASE", 0.5 + 0.4 * pop1, "#E24D8A", -5) + word(760, 900, "THANK YOU", 0.5 + 0.3 * c.u(0.8, 1.3), "#4E9A47", 5)
    if c.st(1) <= t < c.st(2):  # no bananas from thin air
        out += banana(540, 800 + 20 * math.sin(t * 3), 2.0, 10) + f'<path d="M380 640 L700 960 M700 640 L380 960" stroke="#E24D8A" stroke-width="22" stroke-linecap="round" opacity="0.85"/>'
    if t >= c.st(2):  # hearts for kindness
        for k in range(4):
            ph = (t * 0.5 + k / 4) % 1
            out += g(200 + 220 * k, lerp(1150, 650, ph), 1.0, '<path d="M0 30 C-60 -10 -30 -60 0 -30 C30 -60 60 -10 0 30 Z" fill="#FF6FA8"/>').replace('<g ', f'<g opacity="{math.sin(math.pi * ph):.2f}" ', 1)
    happy = t >= c.st(3)
    out += monkey(250, MOY - (abs(math.sin(t * 7)) * 30 if happy else 0), 1.2, "up" if happy else "hug", "grin" if happy else "smile",
                  op=c.op("MO"), look=8, blink=c.blink(), rot=5 * math.sin(t * 2))
    out += tortoise(560, TY, 0.6, flip=True, look=-6, op=c.op("TILLY"), blink=c.blink(0.4), headbob=bob(t, 3, 6) - (10 if c.op("TILLY") > 0 else 0))
    out += elephant(900, BY, 0.8, "grin" if happy else "smile", flip=True, lift=0.3 + 0.3 * abs(math.sin(t * 2)), look=-8, blink=c.blink(1.2))
    return out
def s4(c):
    t = c.t
    out = scene_bg(t, sway=(14 * math.sin(t * 2.5)) if c.st(5) <= t < c.en(5) else None)
    out += badge(540, 260, 1, "PLEASE", c.u(0.1, 0.6))
    give = c.u(c.st(2) + 0.2, c.st(2) + 1.0)
    out += basket(720, 1520, 1.0, 4 if give < 0.5 else 3)
    if 0 < give < 1:
        out += banana(lerp(660, 400, give), lerp(1450, 1150, give) - 120 * math.sin(math.pi * give), 1.0, 360 * give)
    asking = c.st(1) <= t < c.en(1)
    out += monkey(300, MOY, 1.2, "offer" if asking else ("wave" if give >= 1 else "down"), "grin" if give >= 1 else "smile", op=c.op("MO"),
                  look=8, blink=c.blink(), extra=held_banana() if give >= 1 else "", rot=-6 if asking else 0)
    out += tortoise(560, TY, 0.6, flip=True, look=-6, op=c.op("TILLY"), blink=c.blink(0.4), headbob=bob(t, 3, 6))
    up = c.st(3) <= t < c.en(5)
    if c.st(4) <= t < c.en(4):
        out += word(800, 980, "PLEASE?", 0.55, "#E24D8A", 6)
    if t >= c.st(6):
        out += sparkles(860, 1100, t, 5, 70, 0.8)
    out += elephant(940, BY, 0.8, "o" if c.st(5) <= t < c.en(5) else "grin", flip=False if up else True, lift=0.8 if up else 0.3 + 0.2 * math.sin(t * 2),
                    op=c.op("BONGO"), look=0 if up else -8, blink=c.blink(1.1))
    return out
def s5(c):
    t = c.t
    out = scene_bg(t)
    out += badge(540, 260, 2, "THANK YOU", c.u(0.1, 0.6))
    give = c.u(c.st(1) + 0.2, c.st(1) + 1.0)
    out += basket(720, 1520, 1.0, 3 if give < 0.5 else 2)
    if 0 < give < 1:
        out += banana(lerp(700, 860, give), lerp(1450, 1260, give) - 100 * math.sin(math.pi * give), 0.9, 200 * give)
    spin = c.u(c.st(2), c.st(2) + 0.8)
    facing_basket = spin > 0.5 and t < c.en(4)
    wrong = c.st(3) <= t < c.en(3)
    if wrong:
        out += word(720, 1180, "THANK YOU!", 0.5, "#4E9A47", -4)
    bx = 920 + 30 * math.sin(math.pi * spin)
    out += elephant(bx, BY - 60 * math.sin(math.pi * spin), 0.8, "grin", flip=not facing_basket if spin < 1 else True,
                    lift=0.6 if give >= 1 else 0.3, op=c.op("BONGO"), look=-8, blink=c.blink(1.1))
    if give >= 1:
        out += banana(bx - 130, BY - 30, 0.8, -30)
    out += monkey(260, MOY - (abs(math.sin(t * 6)) * 20 if wrong else 0), 1.2, "hug" if wrong else "wave", "grin", op=c.op("MO"), look=8,
                  blink=c.blink(), extra=held_banana())
    close = t >= c.st(4)
    out += tortoise(560, TY, 0.6, "smile", flip=True, look=-6, op=c.op("TILLY"), blink=c.blink(0.4), headbob=bob(t, 3, 6) - (10 if close and c.op("TILLY") else 0))
    return out
def s6(c):
    t = c.t
    out = scene_bg(t)
    step4 = t >= c.st(3)
    out += badge(540, 230, 3, "KIND VOICE", c.u(0.1, 0.6))
    if step4: out += badge(540, 400, 4, "YOU'RE WELCOME", c.u(c.st(3), c.st(3) + 0.5))
    out += basket(720, 1520, 1.0, 2)
    turn = c.u(c.st(1), c.st(1) + 0.8)
    gentle = c.st(2) <= t < c.en(2)
    if gentle:
        out += sparkles(700, 1150, t, 5, 70, 0.7)
    if c.st(4) <= t < c.en(4):
        out += "".join(g(560 + 120 * k, 1100 - 40 * abs(math.sin(t * 3 + k)), 0.8, '<path d="M0 30 C-60 -10 -30 -60 0 -30 C30 -60 60 -10 0 30 Z" fill="#FF6FA8"/>') for k in range(3))
    yum = t >= c.st(5)
    bx = lerp(920, 860, turn)
    out += elephant(bx, BY - (abs(math.sin(t * 6)) * 25 if yum else 0), 0.8, "grin", flip=True, lift=0.6 if not yum else 0.4 + 0.4 * abs(math.sin(t * 4)),
                    op=c.op("BONGO"), look=-10 if turn > 0.5 else 4, blink=c.blink(1.1))
    out += banana(bx - 130, BY - 30 - (abs(math.sin(t * 6)) * 25 if yum else 0), 0.8, -30)
    out += monkey(260, MOY, 1.2, "wave" if yum else "down", "grin", op=c.op("MO"), look=8, blink=c.blink(), extra=held_banana(), rot=4 * math.sin(t * 2))
    out += tortoise(560, TY, 0.6, flip=True, look=-6, op=c.op("TILLY"), blink=c.blink(0.4), headbob=bob(t, 3, 6) - (10 if c.op("TILLY") > 0 else 0))
    return out
def s7(c):
    t = c.t
    arrive = c.u(0.3, c.en(0))
    mumx = lerp(-150, 160, arrive)
    out = scene_bg(t)
    out += basket(720, 1520, 1.0, 2)
    offered = t >= c.st(1)
    give_mo = c.u(c.st(3), c.st(3) + 0.8)
    give_b = c.u(c.st(7), c.st(7) + 0.8)
    out += mum(c, mumx, 1330, 1.15, arms="offer" if offered else None, walk=t * 10 if 0 < arrive < 1 else None, look=10)
    out += bowl(mumx + 170, 1290, 0.8)
    if 0 < give_mo < 1:
        out += f'<path d="M{lerp(mumx + 170, 520, give_mo) - 22:.0f} {1260 - 60 * math.sin(math.pi * give_mo):.0f} a22 22 0 0 1 44 0 Z" fill="#FF9F1C"/>'
    if 0 < give_b < 1:
        out += f'<path d="M{lerp(mumx + 170, 900, give_b) - 22:.0f} {1240 - 140 * math.sin(math.pi * give_b):.0f} a22 22 0 0 1 44 0 Z" fill="#FF9F1C"/>'
    orange = '<path d="M118 20 a26 26 0 0 1 52 0 Z" fill="#FF9F1C" stroke="#E07B00" stroke-width="4"/>' if give_mo >= 1 else ""
    yes = c.st(2) <= t < c.en(2)
    out += monkey(520, MOY - (abs(math.sin(t * 7)) * 30 if yes else 0), 1.15, "offer" if give_mo >= 1 else ("up" if yes else "down"), "grin",
                  op=c.op("MO"), look=-10, blink=c.blink(), extra=orange, flip=False)
    if c.st(5) <= t < c.en(5):
        out += sparkles(520, 1050, t, 6, 110, 0.8)
    out += tortoise(720, TY + 10, 0.5, flip=True, look=-6, blink=c.blink(0.4), headbob=bob(t, 3, 6))
    ask = c.st(6) <= t < c.en(6)
    out += elephant(940, BY - (abs(math.sin(t * 6)) * 20 if give_b >= 1 else 0), 0.78, "grin", flip=True, lift=0.7 if ask or give_b >= 1 else 0.3 + 0.15 * math.sin(t * 2),
                    op=c.op("BONGO"), look=-10, blink=c.blink(1.1))
    return out
def s8(c):
    t = c.t
    ans = t >= c.st(2)
    out = background("day", t)
    if not ans:
        out += big_q(540, 520, "?", 1.0 + 0.1 * math.sin(t * 6))
        out += toys(540, 900, t)
        if c.st(1) <= t: out += "".join(f'<circle cx="{420 + 120 * k}" cy="1000" r="{14 + 8 * abs(math.sin(t * 4 + k)):.0f}" fill="#fff"/>' for k in range(3))
    else:
        pop = c.u(c.st(2), c.st(2) + 0.4)
        out += word(540, 560, "THANK YOU!", 0.5 + 0.5 * pop, "#4E9A47", -3) + toys(540, 900, t)
        out += confetti(t, 14, 0.3)
    think = c.st(1) <= t < c.st(2)
    out += monkey(540, 1300 - (abs(math.sin(t * 8)) * 30 if ans else 0), 1.25, "up" if ans else ("hug" if think else "wave"), "grin", op=c.op("MO"),
                  look=6 * math.sin(t * 2), rot=8 * math.sin(t * 3) if think else 0, blink=c.blink())
    out += tortoise(150, TY + 40, 0.6, look=8, blink=c.blink(0.4), headbob=bob(t, 3, 6))
    out += elephant(890, BY + 30 - (abs(math.sin(t * 7)) * 30 if ans else 0), 0.8, "grin" if ans else "o", flip=True, lift=0.3 + (0.5 if ans else 0.1), look=-8, blink=c.blink(1))
    return out
def s9(c):
    t = c.t; j = abs(math.sin(t * 4)) * 25
    wave = ((-95, 110), (130 + 30 * math.sin(t * 8), -100))
    return background("day", t) + confetti(t, 16) + \
        tortoise(150, 1660, 0.7, look=6, blink=c.blink(), headbob=bob(t, 4, 6)) + \
        monkey(470, 1250 - j, 1.2, wave, "grin", blink=c.blink(0.7)) + \
        elephant(860, 1420 - j * 0.7, 0.9, "grin", flip=True, lift=0.6 + 0.4 * math.sin(t * 3), blink=c.blink(1.5))
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9]
