"""Scene animations for episode 2: Mo and the Speedy Seed. Each function draws one scene at time c.t (seconds)."""
import math
from rig import *

# ---- small props for this episode ----
def seed(x, y, s=1, rot=0):
    b = ('<ellipse rx="34" ry="24" fill="#A0703A" stroke="#6B4A1E" stroke-width="5"/>'
         '<path d="M-18 -4 Q0 -14 18 -4" stroke="#C99A5E" stroke-width="4" fill="none" stroke-linecap="round"/>')
    return g(x, y, s, b, rot=rot)
def mound(x, y, s=1, h=1.0):
    return g(x, y, s, f'<ellipse cx="0" cy="0" rx="120" ry="{14 + 26 * h:.1f}" fill="#8A5A33"/>'
                      f'<ellipse cx="-10" cy="{-6 * h:.1f}" rx="80" ry="{6 + 14 * h:.1f}" fill="#A06B3E"/>'
                      '<circle cx="70" cy="-4" r="7" fill="#6E4526"/><circle cx="-80" cy="2" r="6" fill="#6E4526"/>')
def hole(x, y, s=1):
    return g(x, y, s, '<ellipse rx="70" ry="22" fill="#5A3A20"/><ellipse cy="-4" rx="54" ry="14" fill="#3E2714"/>')
def sprout(x, y, s=1, grow=1.0, sway=0.0):
    if grow <= 0: return ""
    h = 110 * grow; lf = clamp((grow - 0.4) / 0.6)
    b = (f'<path d="M0 0 Q{6 + sway:.1f} {-h / 2:.1f} {sway:.1f} {-h:.1f}" stroke="#3E9E4A" stroke-width="12" fill="none" stroke-linecap="round"/>'
         f'<g transform="translate({sway:.1f},{-h:.1f}) scale({lf:.2f})">'
         '<path d="M0 0 Q-40 -40 -80 -10 Q-40 10 0 0 Z" fill="#5CC25E" stroke="#2F7A39" stroke-width="4"/>'
         '<path d="M0 0 Q40 -50 85 -20 Q40 8 0 0 Z" fill="#5CC25E" stroke="#2F7A39" stroke-width="4"/></g>')
    return g(x, y, s, b)
def note(x, y, s=1, rot=0, op=1.0):
    b = (f'<g opacity="{op:.2f}"><ellipse cx="0" cy="0" rx="18" ry="13" fill="#7A4FC9" transform="rotate(-20)"/>'
         '<path d="M15 -4 L15 -70 Q30 -60 40 -45" stroke="#7A4FC9" stroke-width="7" fill="none" stroke-linecap="round"/></g>')
    return g(x, y, s, b, rot=rot)
def drop(x, y, s=1, op=1.0):
    return f'<path transform="translate({x:.0f},{y:.0f}) scale({s})" d="M0 -16 q-12 22 0 30 q12 -8 0 -30z" fill="#6EC6FF" opacity="{op:.2f}"/>'
def puddle(x, y, w):
    if w <= 0: return ""
    return f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{w:.0f}" ry="{w * 0.22:.0f}" fill="#6EC6FF" opacity="0.75"/><ellipse cx="{x - w * 0.3:.0f}" cy="{y - w * 0.05:.0f}" rx="{w * 0.25:.0f}" ry="{w * 0.05:.0f}" fill="#fff" opacity="0.6"/>'
def spray(x0, y0, x1, y1, t, n=10, arc=120):
    out = ""
    for k in range(n):
        ph = (t * 1.6 + k / n) % 1
        x = lerp(x0, x1, ph) + 25 * math.sin(k * 2.1); y = lerp(y0, y1, ph) - math.sin(ph * math.pi) * arc
        out += drop(x, y, 1.2, 1 - ph * 0.5)
    return out
def drips(x, y, t, w=140, n=6):
    out = ""
    for k in range(n):
        ph = (t * 1.2 + k / n) % 1
        out += drop(x - w / 2 + k * w / (n - 1), y + ph * 160, 0.8, 1 - ph)
    return out
def hic(x, y, t0, t):
    """Little bubbles that pop up for a hiccup."""
    u = clamp((t - t0) / 0.8)
    if u <= 0 or u >= 1: return ""
    return "".join(f'<circle cx="{x + 30 * k:.0f}" cy="{y - 140 * u - 40 * k:.0f}" r="{(14 - 3 * k) * (1 - u * 0.3):.1f}" fill="#fff" stroke="#9FDCFF" stroke-width="4" opacity="{1 - u:.2f}"/>' for k in range(3))

GROUND = 1560  # where the seed is planted

def s0(c):
    t = c.t; j = abs(math.sin(t * 5)) * 60
    return background("day", t) + mound(540, GROUND + 40, 1.1) + sprout(540, GROUND + 20, 1.3, 0.5 + 0.5 * ease(t / 2), 6 * math.sin(t * 2)) + \
        monkey(250, 1260 - j, 1.4, pose("up", "wide", (math.sin(t * 5) + 1) / 2), "grin", blink=c.blink()) + \
        seed(250 + 150 * math.cos(t * 3), 1000 - j - 60 * abs(math.sin(t * 3)), 1.2, t * 200) + \
        elephant(900, 1380 + bob(t, 4, 6), 1.0, flip=True, lift=0.5 + 0.4 * math.sin(t * 3), blink=c.blink(1)) + \
        tortoise(700, 1700, 0.8, look=-4, blink=c.blink(2), headbob=bob(t, 3, 6))
def s1(c):
    t = c.t; sp_mo, sp_mum = c.op("MO"), c.op("MUM")
    find = c.u(0.3, 1.2)  # Mo picks the seed up off the ground
    mum_in = c.u(c.st(1) - 0.4, c.st(1) + 0.8)
    excited = t >= c.st(3)
    j = abs(math.sin(t * 7)) * 50 if excited else 0
    sx, sy = lerp(460, 480, find), lerp(1580, 1235, find) - j
    out = background("day", t) + tree(950, 1350, 0.9, bunch=False, sway=3 * math.sin(t * 1.5))
    out += monkey(lerp(-280, 150, mum_in), 1160, 2.0, "wave" if sp_mum > 0 else "down", "smile", look=10, bow=True, c="#7A4E26", op=sp_mum,
                  walk=t * 8 if 0 < mum_in < 1 else None, blink=c.blink(2))
    arms = "up" if excited else ("offer" if find >= 1 else "down")
    out += monkey(640, 1250 - j + (40 * (1 - find) if find < 1 else 0), 1.6, arms, "grin" if excited else ("o" if 0 < find < 1 else "smile"),
                  flip=True, rot=-10 * (1 - find) if find < 1 else (6 * math.sin(t * 7) if excited else 0), look=-8, op=sp_mo, blink=c.blink())
    hx = 640 - 150 * 1.6 if arms == "offer" else (640 - 120 * 1.6 if excited else sx)
    hy = 1250 - j + 30 * 1.6 if arms == "offer" else (1250 - j - 90 * 1.6 if excited else sy)
    return out + seed(hx if find >= 1 else sx, hy if find >= 1 else sy, 1.3, 20 * math.sin(t * 4))
def s2(c):
    t = c.t; sp = c.op("MO")
    dig = t < c.en(0) - 0.8; plant = c.u(c.en(0) - 1.6, c.en(0) - 0.9)
    h = c.u(c.en(0) - 0.9, c.en(0) - 0.2)  # mound grows as he pats the soil
    out = background("day", t)
    out += hole(560, GROUND + 30, 1.0) if h < 0.5 else mound(560, GROUND + 30, 1.0, h)
    if dig:
        for k in range(6):  # dirt flying out of the hole
            ph = (t * 1.8 + k / 6) % 1
            out += f'<circle cx="{560 - 40 + k * 15 + ph * (k - 2.5) * 70:.0f}" cy="{GROUND - math.sin(ph * math.pi) * 200:.0f}" r="10" fill="#8A5A33"/>'
    if 0 < plant < 1:
        out += seed(lerp(380, 560, plant), lerp(1300, GROUND + 20, plant) - math.sin(plant * math.pi) * 150, 1.0, plant * 360)
    stomp = t >= c.st(3) and t < c.en(3)
    j = abs(math.sin(t * 12)) * 30 if stomp else 0
    if dig:
        arms = "climbA" if int(t * 6) % 2 else "climbB"
        rot = 18
    elif h < 1:
        arms = "flapA" if int(t * 8) % 2 else "flapB"; rot = 12
    else:
        arms = "up" if sp > 0 else ("wide" if t > c.st(4) else "down"); rot = 0
    face = "o" if (c.st(2) <= t < c.st(3)) or t >= c.st(4) else ("grin" if sp > 0 else "smile")
    out += monkey(330, 1250 - j, 1.6, arms, face, rot=rot + (5 * math.sin(t * 20) if stomp else 0), look=10, op=sp, blink=c.blink())
    if t >= c.st(2):  # Mo stares at the mound and stares at the mound, which does... nothing
        out += "".join(f'<circle cx="{520 + 40 * k}" cy="1440" r="11" fill="#3A2414" opacity="{c.u(c.st(4) + 0.3 * k, c.st(4) + 0.3 * k + 0.2):.2f}"/>' for k in range(3))
    return out
def s3(c):
    t = c.t; bsp, msp = c.op("BONGO"), c.op("MO")
    w = c.u(0, c.en(0))
    spraying = c.st(2) + 0.6 <= t < c.en(4)
    wet = t >= c.st(3)
    pw = 160 * c.u(c.st(2) + 0.6, c.st(4))
    out = background("day", t) + puddle(560, GROUND + 40, pw) + mound(560, GROUND + 30, 1.0)
    shake = 8 * math.sin(t * 25) if t >= c.st(5) else 0
    out += monkey(330 + shake, 1250, 1.6, "offer" if not wet else ("wide" if t >= c.st(5) else "hug"), "o" if wet and t < c.st(5) else "smile",
                  op=msp, look=12, blink=c.blink(0.5) if not wet else False, rot=shake * 0.5)
    out += banana(330 + 150 * 1.6 + shake, 1250 + 30 * 1.6, 0.9, -20) if not wet else (banana(330 + 160 * 1.6 + shake, 1250 - 10 * 1.6, 0.9, 70) if t >= c.st(5) else banana(330 + shake, 1350, 0.8, -10))
    if wet:
        out += drips(330 + shake, 1110, t, 220, 7)
    ex = lerp(1300, 860, w)
    trunk_up = 0.3 + 0.7 * c.u(c.st(1) - 0.3, c.st(1) + 0.3)
    out += elephant(ex, 1380 + (bob(t, 9, 5) if w < 1 else 0), 1.1, "grin" if spraying else "smile", flip=True, lift=trunk_up,
                    spray=1 if spraying else 0, op=bsp, look=-8, walk=t * 8 if w < 1 else None, blink=c.blink(1.9))
    if spraying:
        out += spray(ex - 220, 1380 - 121, 380, 1130, t, 12, 160)
    return out
def s4(c):
    t = c.t; msp, tsp = c.op("MO"), c.op("TILLY")
    singing = t < c.st(2) or msp > 0
    w = c.u(c.st(2), c.en(2) + 0.6)
    sway = 10 * math.sin(t * 4) if singing else 0
    out = background("day", t) + mound(560, GROUND + 30, 1.0)
    out += monkey(750, 1250 + bob(t, 4, 6), 1.6, pose("up", "wide", (math.sin(t * 4) + 1) / 2) if singing else "down", "grin" if singing else "smile",
                  flip=True, rot=sway, op=msp, look=-8, blink=c.blink())
    for k in range(4):
        ph = (t * 0.6 + k / 4) % 1
        if singing or ph > 0.3:
            out += note(700 - ph * 200 + 30 * math.sin(t * 3 + k), 1000 - ph * 400, 1.0 + 0.3 * k % 2, 15 * math.sin(t * 5 + k), 1 - ph)
    out += tortoise(lerp(-260, 170, w), 1480 + (bob(t, 8, 3) if 0 < w < 1 else 0), 1.0, "smile", look=6, op=tsp,
                    walk=t * 8 if 0 < w < 1 else None, blink=c.blink(0.7), headbob=bob(t, 3, 4))
    return out
def s5(c):
    t = c.t; msp, tsp = c.op("MO"), c.op("TILLY")
    sit = c.u(c.st(1), c.st(1) + 1.0)
    hen = t >= c.st(2)
    out = background("day", t) + mound(540, GROUND + 30, 1.0)
    mx = lerp(420, 540, sit); my = lerp(1250, 1300, sit) - math.sin(sit * math.pi) * 180
    if hen:
        my += -abs(math.sin(t * 6)) * 15
        arms = "flapA" if int(t * 6) % 2 else "flapB"
    else:
        arms = "up" if t < c.en(0) else "wide"
    out += monkey(mx, my, 1.5, arms, "grin" if hen else "smile", op=msp, blink=c.blink(), rot=4 * math.sin(t * 6) if hen else 0)
    out += tortoise(110, 1500, 0.9, "o" if c.st(3) - 0.4 < t < c.st(3) and tsp == 0 else "smile", look=8, op=tsp, blink=c.blink(0.4), headbob=bob(t, 3, 4))
    hics = [c.st(5) + 1.0, c.st(5) + 2.2, c.st(5) + 3.0]
    hj = sum(max(0, 1 - abs(t - h) * 5) for h in hics) * 50
    laugh = t >= c.st(5)
    out += elephant(870, 1390 - hj - (abs(math.sin(t * 10)) * 10 if laugh else 0), 1.0, "grin" if laugh else "smile", flip=True,
                    lift=0.8 if laugh else 0.2, blink=laugh or c.blink(1.4))
    for h in hics:
        out += hic(800, 1180 - hj, h, t)
    return out
def s6(c):
    t = c.t; tsp = c.op("TILLY")
    out = background("day", t) + mound(700, GROUND + 30, 0.8)
    if t < c.st(2):
        # leapfrog: Mo hops back and forth over Tilly, Bongo bounces and cheers
        p = t / 1.4; k = int(p); u = p - k
        a, b = (180, 620) if k % 2 == 0 else (620, 180)
        mx = lerp(a, b, ease(u)); my = 1290 - math.sin(u * math.pi) * 330
        out += tortoise(400, 1500, 0.95, "o" if tsp == 0 and 0.3 < u < 0.7 else "smile", look=6, op=tsp, blink=c.blink(0.3), headbob=-12 * math.sin(u * math.pi))
        out += monkey(mx, my, 1.25, "up" if 0.1 < u < 0.9 else "down", "grin", flip=(k % 2 == 1), rot=(-15 if k % 2 == 0 else 15) * math.sin(u * math.pi), blink=c.blink())
        out += elephant(890, 1390 - abs(math.sin(t * 5)) * 30, 0.95, "grin", flip=True, lift=0.6 + 0.4 * math.sin(t * 5), blink=c.blink(1.2))
    else:
        # each "morning" Mo scampers to the seed, peeks, then waits more calmly
        per = (c.dur - c.st(2)) / 3; tt = t - c.st(2); k = min(2, int(tt / per)); u = (tt - k * per) / per
        run = ease(clamp(u / 0.35))
        mx = lerp(250, 520, run); my = 1260 - (abs(math.sin(tt * 12)) * 25 if run < 1 else 0)
        calm = k >= 1 and u > 0.45
        out += monkey(mx, my, 1.4, "hug" if calm else ("down" if run < 1 else "wide"), "smile" if calm else ("o" if run >= 1 else "grin"),
                      look=10, blink=c.blink(), rot=10 if run >= 1 and not calm else 0, walk=tt * 10 if run < 1 else None)
        out += tortoise(60, 1500, 0.75, look=6, blink=c.blink(0.4), headbob=bob(t, 3, 4))
        out += elephant(960, 1400 + bob(t, 3, 4), 0.85, flip=True, lift=0.3 + 0.2 * math.sin(t * 2), blink=c.blink(1.2))
        night = (0.55 * clamp((u - 0.82) / 0.13) if k < 2 else 0) + (0.55 * clamp(1 - u / 0.12) if k >= 1 else 0)
        if night > 0:
            out += f'<rect width="1080" height="1920" fill="#17214D" opacity="{night:.2f}"/>'
    return out
def s7(c):
    t = c.t; msp, tsp, bsp = c.op("MO"), c.op("TILLY"), c.op("BONGO")
    grow = c.u(c.st(1) + 0.2, c.st(1) + 0.9)
    pop = 1 + 0.25 * math.sin(clamp((t - c.st(1) - 0.9) / 0.4) * math.pi)
    happy = t >= c.st(2)
    j = abs(math.sin(t * 6)) * 45 if c.st(2) <= t < c.st(3) + 1 else 0
    sprinkling = t >= c.st(5)
    out = background("day", t) + mound(600, GROUND + 30, 1.0)
    out += sprout(600, GROUND + 10, 1.3 * pop, grow, 4 * math.sin(t * 2))
    out += monkey(340, 1260 - j, 1.3, "up" if happy and j else ("wide" if happy else "hug"), "grin" if happy else "o", op=msp, look=10, blink=c.blink())
    out += tortoise(90, 1520, 0.6, look=8, op=tsp, blink=c.blink(0.6), headbob=bob(t, 3, 4))
    out += elephant(900, 1380, 1.0, "grin" if sprinkling else "smile", flip=True, lift=0.3 + 0.6 * c.u(c.st(4), c.st(4) + 0.5),
                    spray=1 if sprinkling else 0, op=bsp, look=-8, blink=c.blink(1.5))
    if sprinkling:
        for k in range(5):  # a teeny tiny sprinkle
            ph = (t * 1.3 + k / 5) % 1
            out += drop(lerp(700, 620, ph) + 8 * math.sin(k * 3), lerp(1270, 1430, ph) - math.sin(ph * math.pi) * 60, 0.7, 1 - ph * 0.6)
    return out
def s8(c):
    t = c.t; msp, musp = c.op("MO"), c.op("MUM")
    mum_in = c.u(0, 0.9)
    shock = c.st(3) <= t < c.st(4) + 0.3
    breath = c.u(c.st(4), c.en(4))
    snack = t >= c.st(5)
    out = background("day", t) + mound(540, GROUND + 30, 1.0) + sprout(540, GROUND + 10, 1.3, 1, 4 * math.sin(t * 2))
    out += monkey(lerp(1350, 860, mum_in), 1170, 1.9, "wave" if musp > 0 else "down", "smile", flip=True, look=-10, bow=True, c="#7A4E26", op=musp,
                  walk=t * 8 if mum_in < 1 else None, blink=c.blink(2))
    j = 50 * math.sin(clamp((t - c.st(3)) / 0.4) * math.pi) if shock else 0
    sc = 1.55 * (1 + 0.04 * math.sin(breath * math.pi))  # big deep breath
    arms = "wide" if shock else ("offer" if snack else ("hug" if 0 < breath < 1 else "down"))
    face = "o" if shock else ("grin" if snack or t < c.st(3) else "smile")
    out += monkey(260, 1250 - j, sc, arms, face, look=10, op=msp, blink=c.blink() if not shock else False, rot=-8 if shock else 0)
    if snack:
        out += banana(260 + 150 * sc, 1250 + 30 * sc, 0.9, -15 + 8 * math.sin(t * 4))
    return out
def s9(c):
    t = c.t; j = abs(math.sin(t * 4)) * 25
    wave = ((-95, 110), (130 + 30 * math.sin(t * 8), -100))
    return background("day", t) + mound(640, 1620, 1.0) + sprout(640, 1600, 1.3, 1, 6 * math.sin(t * 2)) + \
        tortoise(130, 1470 - j * 0.5, 0.8, look=6, blink=c.blink(), headbob=bob(t, 4, 6)) + \
        monkey(420, 1250 - j, 1.2, wave, "grin", blink=c.blink(0.7)) + \
        elephant(910, 1400 - j * 0.7, 1.0, flip=True, lift=0.6 + 0.4 * math.sin(t * 3), blink=c.blink(1.5))
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9]
