"""Scene animations for episode 1. Each function draws one scene at time c.t (seconds)."""
import math
from rig import *

def s0(c):
    t = c.t; j = abs(math.sin(t * 5)) * 70
    return background("day", t) + tree(830, 1400, 1.2, sway=4 * math.sin(t * 1.5)) + "".join(banana(x, y, 0.9, r) for x, y, r in heap_pos(330, 1500, 0.9)) + \
        monkey(380, 1240 - j, 1.6, pose("up", "wide", (math.sin(t * 5) + 1) / 2), "grin", blink=c.blink())
def s1(c):
    t = c.t; mum_in = c.u(c.st(2) - 0.5, c.st(2) + 0.6); sp = c.op("MUM")
    shake = 7 * math.sin(t * 14) if sp > 0 else 0
    return background("night", t) + monkey(560, 1230 + bob(t, 3, 5), 1.9, "hug", "grin", rot=4 * math.sin(t * 2), blink=c.blink(1), extra="") + \
        banana(560, 1340 + bob(t, 3, 5), 1.3, -10 + 4 * math.sin(t * 2)) + \
        monkey(lerp(-260, 70, mum_in), 1120, 2.1, "down", "smug", look=10, bow=True, c="#7A4E26", rot=shake, op=sp, blink=c.blink(2))
def s2(c):
    t = c.t; hp = heap_pos(480, 1560, 1.0); out = background("day", t) + tree(820, 1420, 1.3, sway=5 * math.sin(t * 2))
    fall_end = c.st(1)
    for i, (x, y, r) in enumerate(hp):
        t0 = 0.3 + i * (fall_end - 1.0) / len(hp); u = clamp((t - t0) / 0.6)
        if t < t0: continue
        sx, sy = 820 + (i % 5 - 2) * 30, 760
        bx, by = lerp(sx, x, u), lerp(sy, y, u * u); bounce = 0 if u < 1 else 0
        out += banana(bx, by, 1.0, lerp(80, r, u) + (0 if u >= 1 else t * 300 % 360))
    d = c.u(c.st(1), c.st(1) + 0.6); sp = c.op("MO")
    mx, my = lerp(150, 440, d), lerp(1260, 1230, d) - math.sin(d * math.pi) * 160
    arms = "wide" if d > 0 else "down"
    return out + monkey(mx, my, 1.6, arms, "grin" if d > 0 else "smile", rot=-15 * d, op=sp, look=10 if d == 0 else 0, blink=c.blink())
def s3(c):
    t = c.t; w = c.u(0, c.en(0) + 0.3)
    tx = lerp(-200, 230, w); walking = w < 1
    tsp, msp = c.op("TILLY"), c.op("MO")
    return background("day", t) + tortoise(tx, 1470 + (bob(t, 8, 3) if walking else 0), 1.2, look=6, op=tsp, blink=c.blink(0.5), walk=t * 8 if walking else None, headbob=bob(t, 3, 4)) + \
        monkey(810, 1260 + bob(t, 2, 4), 1.6, "hug", "smug", flip=True, rot=(6 if msp > 0 else 0), op=msp, blink=c.blink(1.3)) + \
        "".join(banana(x, y + bob(t, 2, 4), 0.6, r) for x, y, r in heap_pos(810, 1330, 0.6))
def s4(c):
    t = c.t; n = int(clamp(t / (c.dur - 1.2)) * 30)
    tp = tower_pos(560, 1560, n)
    pa = "up" if int(t * 3) % 2 else "down"
    return background("day", t) + "".join(banana(x, y, 0.95, r) for x, y, r in tp) + \
        monkey(250, 1300 - abs(math.sin(t * 9.4)) * 25, 1.5, pa, "grin", look=8, blink=c.blink(), rot=bob(t, 3, 3))
def s5(c):
    t = c.t; sway = 1.5 * math.sin(t * 1.7); w = c.u(0, c.en(0))
    bsp, msp = c.op("BONGO"), c.op("MO")
    tw = "".join(banana(x, y, 0.95, r) for x, y, r in tower_pos(320, 1560, 30))
    return background("day", t) + f'<g transform="rotate({sway:.2f},320,1560)">{tw}</g>' + \
        monkey(470, 1360 + bob(t, 2, 4), 1.4, "wide" if msp > 0 or t > c.st(2) else "down", "smug", op=msp, blink=c.blink(0.4)) + \
        elephant(lerp(1300, 840, w), 1350 + (bob(t, 8, 4) if w < 1 else 0), 1.5, "o" if t > c.st(1) and bsp == 0 and t < c.st(2) else "smile", flip=True,
                 lift=0.3 + 0.7 * c.u(c.st(1) - 0.3, c.st(1) + 0.3), look=-8, op=bsp, blink=c.blink(1.9), walk=t * 8 if w < 1 else None)
def s6(c):
    t = c.t; cl = c.u(0.2, c.en(0) + 1.5)
    tw = "".join(banana(x, y, 0.95, r) for x, y, r in tower_pos(380, 1700, 30))
    my = lerp(1450, 1700 - 30 * 38 * 0.95 - 150, cl)
    climbing = 0 < cl < 1
    arms = ("climbA" if int(t * 4) % 2 else "climbB") if climbing else "down"
    fl = c.u(c.st(1) + 1.5, c.en(1))
    flies = ""
    for i, (fx, fy) in enumerate([(760, 260), (830, 330), (900, 240), (720, 380), (870, 420), (960, 330), (800, 190)]):
        x = lerp(fx + 600, fx, fl) + 14 * math.sin(t * 9 + i); y = fy + 14 * math.cos(t * 11 + i * 2)
        flies += fly(x, y, 1.6, t * 40 + i)
    return background("day", t) + tw + monkey(390 + (bob(t, 8, 10) if climbing else 0), my, 1.1, arms, "o" if fl > 0.2 else "smile", look=10 if fl > 0 else 0, blink=c.blink()) + flies
def s7(c):
    t = c.t; base = 1700; out = background("day", t)
    ang = 0.0
    if c.st(1) <= t < c.st(2): ang = -7 * math.sin(min(1, (t - c.st(1)) / 0.6) * math.pi / 2)
    elif c.st(2) <= t < c.st(3): ang = lerp(-7, 9, c.u(c.st(2), c.st(2) + 0.6))
    elif t >= c.st(3): ang = 9
    fall = c.u(c.st(3) + 0.3, c.st(3) + 0.9)
    tp = tower_pos(380, base, 30); hp = heap_pos(540, 1450, 1.0) + heap_pos(560, 1470, 0.9, 7) + heap_pos(520, 1430, 0.7, 3)
    msp = c.op("MO")
    if fall == 0:
        tw = "".join(banana(x, y, 0.95, r) for x, y, r in tp)
        arms = ("flapA" if int(t * 6) % 2 else "flapB") if t < c.en(0) + 0.3 else "wide"
        mo = monkey(390, 1700 - 30 * 38 * 0.95 - 150, 1.1, arms, "o", op=msp, blink=False)
        flies = "".join(fly(560 + 120 * math.cos(t * 3 + i) + 10 * math.sin(t * 13 + i), 380 + 90 * math.sin(t * 4 + i * 1.3), 1.5, t * 40 + i) for i in range(6))
        return out + f'<g transform="rotate({ang:.2f},380,{base})">{tw}{mo}</g>' + flies
    landed = fall >= 1
    if landed:
        sc = ease(clamp((t - (c.st(3) + 0.9)) / 0.25)) * (1 + 0.08 * math.sin(t * 20) * max(0, 1 - (t - c.st(3) - 0.9)))
        out += burst(540, 1150, sc)
    for i in range(30):
        x0, y0, r0 = tp[i]; x1, y1, r1 = hp[i % len(hp)]
        out += banana(lerp(x0 + (y0 - base) * math.sin(math.radians(ang)) * -1, x1, fall), lerp(y0, y1, fall * fall), lerp(0.95, 1.0, fall), lerp(r0, r1 + 360 * (i % 2), fall))
    my = lerp(1700 - 30 * 38 * 0.95 - 150, 1170, fall * fall)
    mo = monkey(lerp(390, 540, fall), my, lerp(1.1, 1.4, fall), "flapA" if not landed else ("flapA" if int(t * 3) % 2 else "flapB"), "o", rot=12 * fall + (360 * fall if not landed else 0), blink=False)
    out += mo + (banana(560, 905, 0.9, 20) if landed else "")
    run = c.u(c.st(4), c.st(4) + 1.6)
    out += tortoise(lerp(-250, 150, run), 1450 + (bob(t, 10, 4) if run < 1 else 0), 0.85, "o", look=8, walk=t * 12 if run < 1 else None, blink=c.blink(0.6))
    sprayon = t > c.st(4) + 2.0
    out += elephant(lerp(1350, 910, run), 1400 + (bob(t, 10, 5) if run < 1 else 0), 1.0, "smile", flip=True, spray=1 if sprayon else 0, walk=t * 10 if run < 1 else None, blink=c.blink(1.1))
    if sprayon:
        for k in range(10):
            ph = ((t * 1.6 + k / 10) % 1)
            x = lerp(710, 560, ph) + 30 * math.sin(k * 2.1); y = lerp(1290, 1000, ph) - math.sin(ph * math.pi) * 120
            out += f'<path d="M{x:.0f} {y:.0f} q-12 22 0 30 q12 -8 0 -30z" fill="#6EC6FF" opacity="{1-ph*0.5:.2f}"/>'
    return out
def s8(c):
    t = c.t; out = background("day", t) + tree(880, 1250, 1.0, bunch=False, sway=3 * math.sin(t * 1.5)) + blanket(140, 1380)
    msp, tsp = c.op("MO"), c.op("TILLY"); happy = t > c.st(4)
    jump = abs(math.sin(t * 6)) * 30 if happy else 0
    a1, a2 = c.st(1), c.en(1); seg = (a2 - a1) / 3
    pile = [(420 + (i % 6) * 40, 1500 + (i // 6) * 30, (i * 23) % 40 - 20) for i in range(12)]
    dest = [(250 + (i % 3) * 30, 1510, -10) for i in range(3)] + [(800 + (i % 3) * 30, 1510, 10) for i in range(3)] + [(500 + (i % 3) * 35, 1530, 0) for i in range(3)] + [(600 + (i % 3) * 35, 1580, 15) for i in range(3)]
    for i in range(12):
        grp = i // 3
        u = c.u(a1 + grp * seg, a1 + grp * seg + 0.7) if grp < 3 else c.u(c.st(3), c.st(3) + 1.0)
        x, y = lerp(pile[i][0], dest[i][0], u), lerp(pile[i][1], dest[i][1], u) - math.sin(u * math.pi) * 120
        out += banana(x, y, 0.6, lerp(pile[i][2], dest[i][2], u))
    out += monkey(540, 1230 - jump, 1.3, "offer" if a1 <= t < a2 else ("up" if happy else "down"), "grin" if happy else "smile", op=msp, blink=c.blink())
    out += tortoise(210, 1430 - jump * 0.5, 0.95, look=8, op=tsp, blink=c.blink(0.8))
    out += elephant(860, 1400 - jump * 0.7, 1.05, flip=True, lift=0.8 if happy else 0, blink=c.blink(1.7))
    fd = c.u(c.st(3), c.st(3) + 1.2)
    for i, (fx, fy) in enumerate([(470, 900), (560, 860), (650, 900)]):
        out += fly(lerp(fx, 600 + i * 35, fd) + 8 * math.sin(t * 9 + i), lerp(fy, 1530, fd) + 8 * math.cos(t * 11 + i), 1.2, t * 40 + i)
    return out
def s9(c):
    t = c.t; j = abs(math.sin(t * 4)) * 25
    wave = ((-95, 110), (130 + 30 * math.sin(t * 8), -100))
    return background("day", t) + tortoise(220, 1450 - j * 0.5, 1.0, look=6, blink=c.blink(), headbob=bob(t, 4, 6)) + \
        monkey(540, 1270 - j, 1.4, wave, "grin", blink=c.blink(0.7)) + elephant(860, 1420 - j * 0.7, 1.1, flip=True, lift=0.6 + 0.4 * math.sin(t * 3), blink=c.blink(1.5)) + \
        "".join(banana(bx, 1600, 0.6, r) for bx, r in [(380, -10), (540, 10), (700, -5)])
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9]
