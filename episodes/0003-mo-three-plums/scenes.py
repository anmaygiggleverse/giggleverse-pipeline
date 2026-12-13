"""Scene animations for episode 3: Mo and the Three Plums. Each function draws one scene at time c.t (seconds)."""
import math
from rig import *

MUMC = "#7A4E26"

# ---- small props for this episode ----
def plum(x, y, s=1, rot=0):
    b = ('<circle r="30" fill="#7B3FA0" stroke="#4E2468" stroke-width="5"/>'
         '<ellipse cx="-10" cy="-10" rx="8" ry="5" fill="#fff" opacity="0.45" transform="rotate(-30)"/>'
         '<path d="M0 -28 q2 -12 8 -16" stroke="#6B4A1E" stroke-width="5" fill="none" stroke-linecap="round"/>'
         '<path d="M6 -40 q20 -10 30 4 q-18 8 -30 -4z" fill="#5CC25E" stroke="#2F7A39" stroke-width="3"/>')
    return g(x, y, s, b, rot=rot)
def coconut(x, y, s=1, rot=0):
    b = '<circle r="46" fill="#7A4E26" stroke="#4E3016" stroke-width="5"/>'
    for a in range(0, 360, 30):  # hairy bits
        b += f'<path d="M0 -44 l{-4 + (a % 60) / 10:.0f} -12" stroke="#4E3016" stroke-width="4" stroke-linecap="round" transform="rotate({a})"/>'
    b += '<circle cx="-12" cy="-8" r="6" fill="#3A2414"/><circle cx="12" cy="-8" r="6" fill="#3A2414"/><circle cx="0" cy="12" r="6" fill="#3A2414"/>'
    return g(x, y, s, b, rot=rot)
def basket(x, y, s=1, n=0):
    b = ''
    for k in range(n):
        b += plum((k - (n - 1) / 2) * 48, -38 - (12 if k == 1 else 0), 0.85, -10 + 10 * k)
    b += ('<path d="M-80 -30 L80 -30 L60 50 L-60 50 Z" fill="#D9A55B" stroke="#9A6B2E" stroke-width="6" stroke-linejoin="round"/>'
          '<path d="M-72 0 H72 M-66 25 H66 M-40 -30 L-30 50 M0 -30 V50 M40 -30 L30 50" stroke="#9A6B2E" stroke-width="5"/>'
          '<path d="M-70 -30 Q0 -130 70 -30" stroke="#9A6B2E" stroke-width="10" fill="none"/>')
    return g(x, y, s, b)
def zoom_lines(x, y, d=1, op=1.0):
    """Speed lines behind a zooming monkey. d=1 means moving right."""
    out = ""
    for k in range(5):
        L = 160 + 50 * (k % 3); yy = y - 160 + k * 70
        out += f'<path d="M{x - d * 90:.0f} {yy:.0f} h{-d * L}" stroke="#fff" stroke-width="12" stroke-linecap="round" opacity="{op * 0.9:.2f}"/>'
    return out
def dust(x, y, u):
    """Little dust cloud left behind; u goes 0..1 as it fades."""
    if u <= 0 or u >= 1: return ""
    return "".join(f'<circle cx="{x + 60 * k * (1 + u):.0f}" cy="{y - 20 * k - 40 * u:.0f}" r="{(50 - 8 * k) * (1 + u * 0.6):.0f}" fill="#E8DCC0" opacity="{0.9 * (1 - u):.2f}"/>' for k in range(-2, 3))
def splat_body(op=1.0):
    """A purple plum-juice splodge on the monkey's tummy (monkey local coordinates)."""
    return (f'<g opacity="{op:.2f}"><path d="M-40 40 Q-55 70 -35 95 Q-20 125 10 110 Q45 120 45 85 Q65 55 30 40 Q0 20 -40 40Z" fill="#7B3FA0"/>'
            '<circle cx="-50" cy="20" r="9" fill="#7B3FA0"/><circle cx="55" cy="110" r="8" fill="#7B3FA0"/><circle cx="10" cy="-30" r="7" fill="#7B3FA0"/></g>')
def splat_star(x, y, sc):
    pts = []
    for i in range(20):
        a = math.pi * i / 10; r = (150 if i % 2 == 0 else 80) * sc
        pts.append(f"{x + r * math.cos(a):.0f},{y + r * math.sin(a):.0f}")
    return f'<polygon points="{" ".join(pts)}" fill="#9B59C6" stroke="#4E2468" stroke-width="8"/>'
def juice_drips(x, y, t, w=120, n=5):
    out = ""
    for k in range(n):
        ph = (t * 1.1 + k / n) % 1
        out += f'<path transform="translate({x - w / 2 + k * w / (n - 1):.0f},{y + ph * 170:.0f}) scale(0.8)" d="M0 -16 q-12 22 0 30 q12 -8 0 -30z" fill="#7B3FA0" opacity="{1 - ph:.2f}"/>'
    return out
def pond(x, y, s=1):
    return g(x, y, s, '<ellipse rx="230" ry="60" fill="#5FB7E8" stroke="#3E8FC2" stroke-width="6"/>'
                      '<ellipse cx="-60" cy="-12" rx="80" ry="12" fill="#fff" opacity="0.5"/>'
                      '<ellipse cx="120" cy="-20" rx="26" ry="10" fill="#4E9A47"/>')
def plum_tree(x, y, s=1, sway=0.0, left=3):
    out = tree(x, y, s, bunch=False, sway=sway)
    spots = [(-60, -500), (40, -505), (-15, -470), (70, -470), (-80, -455)]
    for k, (px, py) in enumerate(spots):
        if k < 2 or k - 2 < left:  # two plums always stay on the tree
            out += plum(x + px * s, y + py * s, 0.8 * s)
    return out
def coco_tree(x, y, s=1, sway=0.0, left=3):
    out = tree(x, y, s, bunch=False, sway=sway)
    for k, (px, py) in enumerate([(-40, -505), (25, -505), (-8, -470)][:left]):
        out += coconut(x + px * s, y + py * s, 0.7 * s)
    return out
def ear_wiggle(x, y, s, t):
    """Little motion arcs beside both ears so they look like they are wiggling."""
    out = ""
    for side in (-1, 1):
        ex, ey = x + side * 118 * s, y - 85 * s
        for k in range(2):
            r = (22 + 16 * k) * s; a = 0.5 + 0.2 * math.sin(t * 14 + k)
            out += (f'<path d="M{ex + side * r * math.cos(a):.0f} {ey - r * math.sin(a):.0f} A{r:.0f} {r:.0f} 0 0 {1 if side > 0 else 0} '
                    f'{ex + side * r * math.cos(a):.0f} {ey + r * math.sin(a):.0f}" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round"/>')
    return out
def picnic(t):
    return background("day", t) + blanket(250, 1440, 640, 130)
def mum(c, x, y=1170, s=1.8, arms=None, face="smile", flip=False, look=10, walk=None):
    sp = c.op("MUM")
    return monkey(x, y, s, arms or ("wave" if sp > 0 else "down"), face, flip=flip, look=look, bow=True, c=MUMC, op=sp, walk=walk, blink=c.blink(2))

def s0(c):
    t = c.t; j = abs(math.sin(t * 5)) * 50
    out = picnic(t) + basket(560, 1520, 1.1, 3)
    out += monkey(330, 1230 - j, 1.35, pose("up", "wide", (math.sin(t * 5) + 1) / 2), "grin", blink=c.blink())
    for k in range(3):  # Mo juggles three plums
        a = t * 4 + k * 2.1
        out += plum(330 + 150 * math.cos(a), 900 - j - 120 * abs(math.sin(a)), 1.2, t * 150)
    out += elephant(880, 1380 + bob(t, 4, 6), 1.0, flip=True, lift=0.5 + 0.4 * math.sin(t * 3), blink=c.blink(1))
    out += tortoise(660, 1680, 0.75, look=-4, flip=False, blink=c.blink(2), headbob=bob(t, 3, 6))
    return out
def s1(c):
    t = c.t; msp = c.op("MO")
    zoom = c.u(c.st(3) - 0.2, c.st(3) + 0.5)
    gone = zoom >= 1
    hop = abs(math.sin(t * 8)) * 45 if t < c.st(2) else (abs(math.sin(t * 10)) * 25 if zoom == 0 else 0)
    out = picnic(t)
    out += mum(c, 230, arms="offer" if c.st(1) <= t < c.en(1) else ("wide" if gone else None), face="o" if gone else "smile")
    mx = lerp(720, 1500, zoom)
    if not gone:
        arms = "wave" if c.st(2) <= t < c.en(2) + 0.3 else pose("up", "wide", (math.sin(t * 8) + 1) / 2)
        out += monkey(mx, 1240 - hop, 1.5, arms, "grin", flip=True, look=-8, op=msp, rot=-20 * zoom, blink=c.blink(), walk=t * 20 if zoom > 0 else None)
        if zoom > 0: out += zoom_lines(mx, 1280, 1, 1 - zoom * 0.5)
    out += dust(780, 1520, c.u(c.st(3), c.st(3) + 1.6) * 0.999 if zoom > 0 else 0)
    return out
def s2(c):
    t = c.t; msp, bsp, musp = c.op("MO"), c.op("BONGO"), c.op("MUM")
    run = c.u(0.2, 1.0); w = c.u(0.4, c.en(0))
    three = c.st(1) <= t < c.en(1)
    out = picnic(t)
    out += mum(c, 190, 1180, 1.6, arms="wide" if musp > 0 else "down", face="o" if t < c.st(3) and t > c.st(1) else "smile")
    if run < 1: out += zoom_lines(lerp(1400, 560, run), 1280, -1)
    j = abs(math.sin(t * 7)) * 40 if three else 0
    arms = "up" if three else ("wave" if t < c.st(1) else "down")
    out += monkey(lerp(1400, 560, run), 1260 - j, 1.35, arms, "grin" if t < c.st(3) else "o", flip=True, look=-8, op=msp, blink=c.blink(),
                  walk=t * 18 if run < 1 else None, rot=-12 * math.sin(math.pi * run))
    trunk = 0.3 + 0.6 * c.u(c.st(2) - 0.2, c.st(2) + 0.3)
    out += elephant(lerp(1400, 900, w), 1380, 0.95, "grin" if bsp > 0 else "smile", flip=True, lift=trunk, op=bsp, look=-8,
                    walk=t * 8 if w < 1 else None, blink=c.blink(1.3))
    out += tortoise(lerp(1300, 620, w), 1560, 0.6, look=-6, flip=True, walk=t * 8 if w < 1 else None, blink=c.blink(0.6), headbob=bob(t, 3, 4))
    return out
def s3(c):
    t = c.t; msp = c.op("MO")
    out = ""
    if t < c.st(2):  # at the picnic: Mo shouts "Got it!" and zooms away
        zoom = c.u(c.st(1), c.st(1) + 0.6)
        out += picnic(t) + mum(c, 200, 1180, 1.6, face="o" if zoom > 0 else "smile")
        j = abs(math.sin(t * 9)) * 40 if t < c.en(0) else 0
        mx = lerp(620, -400, zoom)
        out += monkey(mx, 1250 - j, 1.4, "up" if t < c.en(0) else "down", "grin", op=msp, rot=20 * zoom, blink=c.blink(), walk=t * 20 if zoom > 0 else None)
        if zoom > 0: out += zoom_lines(mx, 1290, -1, 1 - zoom * 0.5) + dust(620, 1520, c.u(c.st(1), c.st(1) + 1.4) * 0.999)
    else:  # at the coconut tree: Mo climbs and searches
        climb = c.u(c.st(3), c.en(3))
        out += background("day", t) + coco_tree(600, 1500, 1.25, 3 * math.sin(t * 1.5))
        mx = lerp(400, 470, climb) if climb < 1 else 470
        my = lerp(1300, 820, climb)
        if t < c.st(3):  # scamper in from the left
            u = c.u(c.st(2), c.st(3)); mx = lerp(-200, 400, u)
            out += monkey(mx, 1300 - abs(math.sin(t * 14)) * 20, 1.2, "down", "grin", blink=c.blink(), walk=t * 16)
        elif climb < 1:
            out += monkey(mx, my, 1.2, "climbA" if int(t * 6) % 2 else "climbB", "smile", rot=8, look=10, blink=c.blink())
        else:
            look = 12 * math.sin(t * 3)
            out += monkey(mx, my, 1.2, "wave" if msp > 0 else "climbA", "grin" if msp > 0 else "smile", look=look, op=msp, rot=6 * math.sin(t * 3), blink=c.blink())
    return out
def s4(c):
    t = c.t; msp, tsp, bsp = c.op("MO"), c.op("TILLY"), c.op("BONGO")
    stag = c.u(0, c.en(0))
    shrug = t >= c.st(4)
    drop_u = c.u(c.st(4), c.st(4) + 0.7)
    out = picnic(t)
    sway = 10 * math.sin(t * 6) if stag < 1 else 0
    mx = lerp(-300, 520, stag)
    proud = c.st(1) <= t < c.st(3)
    pj = abs(math.sin(t * 6)) * 25 if proud else 0
    out += monkey(mx, 1250 - pj, 1.4, "wide" if shrug else "up", "grin" if t < c.st(3) or shrug else "o", look=6, op=msp,
                  rot=sway, walk=t * 6 if stag < 1 else None, blink=c.blink())
    # three coconuts balanced over his head, then tumbling gently to the grass
    for k, (dx, dy) in enumerate([(-55, -280), (55, -280), (0, -350)]):
        if drop_u <= 0:
            out += coconut(mx + dx + sway, 1250 - pj + dy, 1.0, 10 * k)
        else:
            gx = mx - 160 + k * 140; gy = 1560
            bounce = abs(math.sin(drop_u * math.pi * 2)) * 60 * (1 - drop_u)
            out += coconut(lerp(mx + dx, gx, drop_u), lerp(1250 + dy, gy, ease(drop_u)) - bounce, 1.0, 10 * k + drop_u * 360)
    out += tortoise(90, 1570, 0.7, "o" if c.st(2) < t < c.st(3) else "smile", look=8, op=tsp, blink=c.blink(0.4), headbob=bob(t, 3, 4))
    laugh = t >= c.st(5)
    out += elephant(950, 1390 - (abs(math.sin(t * 10)) * 15 if laugh else 0), 0.9, "grin" if laugh else "smile", flip=True,
                    lift=0.8 if laugh else 0.3, op=bsp, look=-8, blink=c.blink(1.4))
    return out
def s5(c):
    t = c.t; msp = c.op("MO")
    zoom = c.u(c.st(2) - 0.1, c.st(2) + 0.5)
    out = picnic(t) + pond(1000, 1180, 0.8)
    out += mum(c, 230, arms="offer" if t < c.en(0) else ("wide" if zoom > 0 else "down"), face="o" if zoom > 0 else "smile")
    j = abs(math.sin(t * 9)) * 40 if c.st(1) <= t < c.en(1) else 0
    mx = lerp(700, 1500, zoom)
    if zoom < 1:
        out += monkey(mx, 1250 - j, 1.45, "up" if j else "down", "grin" if j else "smile", flip=True, look=-8, op=msp, rot=-20 * zoom,
                      blink=c.blink(), walk=t * 20 if zoom > 0 else None)
        if zoom > 0: out += zoom_lines(mx, 1290, 1, 1 - zoom * 0.5)
    out += dust(760, 1530, c.u(c.st(2), c.st(2) + 1.4) * 0.999 if zoom > 0 else 0)
    return out
def s6(c):
    t = c.t; msp = c.op("MO")
    pick = c.u(0.6, c.en(0))
    picked = int(3 * pick + 0.001) if pick < 1 else 3
    run = c.u(c.st(1), c.en(1))
    squish = c.st(2) <= t
    out = background("day", t) + pond(820, 1480, 1.0) + plum_tree(860, 1350, 1.0, 3 * math.sin(t * 1.5), left=3 - picked)
    if t < c.st(1):
        mx, my = 620, 1220
        arms = "climbA" if int(t * 4) % 2 else "climbB"
        out += monkey(mx, my, 1.4, arms, "grin", look=10, blink=c.blink())
        for k in range(picked):
            out += plum(mx - 30 + 30 * k, my + 60 - 10 * (k == 1), 1.0)
    else:
        mx = lerp(620, 360, run)
        jolt = sum(max(0, 1 - abs(t - (c.st(2) + 0.35 * k)) * 6) for k in range(3))
        sc = 1.4 * (1 - 0.05 * jolt)
        juicy = t >= c.st(2) + 0.7
        out += monkey(mx, 1250 - (abs(math.sin(t * 14)) * 20 if run < 1 else 0), sc, "wide" if t >= c.st(4) else "hug",
                      "o" if squish and t < c.st(4) else "grin", flip=run < 1, look=-6 if run < 1 else 8, op=msp, walk=t * 18 if run < 1 else None,
                      blink=c.blink(), extra=splat_body(c.u(c.st(2) + 0.6, c.st(2) + 1.0)) if juicy else "")
        if not juicy:
            for k in range(3):
                out += plum(mx - 30 + 30 * k, 1250 + 70 * sc - 10 * (k == 1), 1.0)
        if c.st(2) + 0.6 <= t < c.st(2) + 1.3:
            out += splat_star(mx, 1300, 0.6 + 0.6 * c.u(c.st(2) + 0.6, c.st(2) + 0.9))
        if t >= c.st(3):
            out += juice_drips(mx, 1330, t, 150, 6)
    return out
def s7(c):
    t = c.t; msp, tsp = c.op("MO"), c.op("TILLY")
    sit = c.u(c.st(2), c.st(2) + 0.8)
    out = picnic(t)
    out += mum(c, 200, 1180, 1.6, face="smile")
    out += tortoise(380, 1550, 0.7, look=8, op=tsp, blink=c.blink(0.4), headbob=bob(t, 3, 4) + (-10 if tsp > 0 else 0))
    my = lerp(1250, 1320, sit); still = sit >= 1
    wob = 0 if still else 6 * math.sin(t * 5)
    out += monkey(760, my, 1.4, "hug" if still else "down", "smile" if not msp else "grin", flip=True, look=-8, op=msp, rot=wob,
                  blink=c.blink(), extra=splat_body())
    if still: out += ear_wiggle(760, my, 1.4, t)
    return out
def s8(c):
    t = c.t; msp, musp, bsp = c.op("MO"), c.op("MUM"), c.op("BONGO")
    give = c.u(c.en(0) - 0.6, c.en(0))
    tip0, tip1 = c.st(2), c.st(3)
    happy = t >= c.st(4)
    out = picnic(t) + pond(1000, 1180, 0.8)
    out += mum(c, 200, 1180, 1.6, arms="up" if happy else ("offer" if t < c.en(0) + 0.2 else "down"), face="grin" if happy else "smile")
    if give < 1:
        out += basket(lerp(200 + 150 * 1.6, 560 - 150 * 1.4, give), 1180 + 50 * 1.6, 0.9)
    # Mo: nods, tiptoes away with the basket, tiptoes back with three plums
    if t < tip0:
        mx = 560; nod = 8 * math.sin(t * 10) if msp > 0 else 0
        out += monkey(mx, 1250, 1.4, "offer" if give >= 1 else "down", "grin" if msp > 0 else "smile", flip=True, look=-8, op=msp, rot=nod, blink=c.blink())
        if give >= 1: out += basket(mx - 150 * 1.4, 1250 + 50 * 1.4, 0.9)
        n = 0
    else:
        u = clamp((t - tip0) / max(0.1, tip1 - tip0))
        if u < 0.5: mx, fl, n = lerp(560, 1350, u * 2), False, 0
        else: mx, fl, n = lerp(1350, 620, (u - 0.5) * 2) if u < 1 else 620, True, 3
        if t >= tip1: mx = 620
        step = abs(math.sin(t * 4)) * 35 if 0 < u < 1 else 0
        out += monkey(mx, 1240 - step, 1.4, "offer", "smile" if 0 < u < 1 else ("grin" if happy or msp else "smile"), flip=fl, look=-8 if fl else 8,
                      op=msp, walk=t * 4 if 0 < u < 1 else None, blink=c.blink(), rot=(-5 if fl else 5) * math.sin(t * 4) if 0 < u < 1 else 0)
        out += basket(mx + (-1 if fl else 1) * 150 * 1.4, 1250 + 50 * 1.4 - step, 0.9, n)
    bj = abs(math.sin(t * 7)) * 40 if t >= c.st(5) else 0
    out += elephant(930, 1390 - bj, 0.85, "grin" if t >= c.st(5) else "smile", flip=True, lift=0.3 + 0.6 * (t >= c.st(5)), op=bsp, look=-8, blink=c.blink(1.2))
    return out
def s9(c):
    t = c.t; j = abs(math.sin(t * 4)) * 25
    wave = ((-95, 110), (130 + 30 * math.sin(t * 8), -100))
    return picnic(t) + basket(560, 1520, 1.1, 3) + \
        tortoise(110, 1660, 0.75, look=6, blink=c.blink(), headbob=bob(t, 4, 6)) + \
        monkey(330, 1250 - j, 1.2, wave, "grin", blink=c.blink(0.7)) + \
        elephant(900, 1400 - j * 0.7, 0.95, flip=True, lift=0.6 + 0.4 * math.sin(t * 3), blink=c.blink(1.5))
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9]
