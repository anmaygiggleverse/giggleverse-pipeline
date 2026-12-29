"""Impossible Lab 1: Can a cloud be heavier than an elephant?"""
from lab import *
MOOD = "lab"
TAG = "ANVI & AMAY'S IMPOSSIBLE LAB"
FY = 1440

def scales(t, a, elephant_on=True, ex="happy", cx="happy", dy=0, lift=0.0):
    """Balance scales. a is the tilt in degrees; positive sinks the cloud side (right)."""
    px, py, R = 540, 520, 300; r = math.radians(a); o = f'<path d="M{px} {py} V1160" fill="none" {st(44)}/><path d="M{px} {py} V1160" fill="none" {st(26, YEL)}/><path d="M{px-130} 1186 Q{px} 1110 {px+130} 1186 Z" fill="{ORANGE}" {st(10)}/>'
    lx, ly, rx, ry = px - R*math.cos(r), py - R*math.sin(r), px + R*math.cos(r), py + R*math.sin(r)
    for x, y in ((lx, ly), (rx, ry)): o += f'<path d="M{x:.0f} {y:.0f} L{x-130:.0f} {y+330:.0f} M{x:.0f} {y:.0f} L{x+130:.0f} {y+330:.0f}" {st(9, "#FFE9A8")}/>'
    if elephant_on: o += elephant(lx, ly + 330 - lift, 0.66, t, ex, rot=8 * math.sin(t * 20) if lift else 0, legs=25 * math.sin(t * 18) if lift else 0)
    o += cloud(rx, ry + 326, 0.72, t, cx, squish=0.05 * math.sin(t * 5))
    for x, y in ((lx, ly), (rx, ry)): o += f'<path d="M{x-165:.0f} {y+330:.0f} H{x+165:.0f} Q{x+140:.0f} {y+392:.0f} {x:.0f} {y+392:.0f} Q{x-140:.0f} {y+392:.0f} {x-165:.0f} {y+330:.0f} Z" fill="{PINK}" {st(10)}/>'
    o += f'<path d="M{lx:.0f} {ly:.0f} L{rx:.0f} {ry:.0f}" {st(46)}/><path d="M{lx:.0f} {ly:.0f} L{rx:.0f} {ry:.0f}" {st(28, YEL)}/><circle cx="{px}" cy="{py}" r="36" fill="{ORANGE}" {st(10)}/>'
    return o
def head(t, a="ELEPHANT", b="CLOUD", u=1.0):
    return txt(540, 262, "WHICH IS HEAVIER?", 100, YEL, sw=30, pop=back(u))

def s0(c):
    t = c.t; am = c.st(1)
    o = lab(t) + scales(t, 5 * math.sin(t * 2.4))
    o += bot(c, 540, FY + 30, .72, ((-215, -330 + 20 * math.sin(t * 5)), (215, -330 - 20 * math.sin(t * 5))), "happy", look=(.8 * math.sin(t * 2.4), -.7), hop=26 * abs(math.sin(t * 5)) if t < .6 else 0)
    o += person(c, "AMAY", 190, FY, .78, blend("down", "wide", c.u(am, am + .25)), "grin" if t > am else "think", look=(.5, -.8), hop=34 * abs(math.sin((t - am) * 7)) if am < t < am + .9 else 0)
    o += person(c, "ANVI", 890, FY, .78, blend("down", "chin", c.u(am + .3, am + .7)), "smug" if t > am + .3 else "happy", look=(-.5, -.7), seed=1.3)
    z = 1.0 + .05 * ease(t / c.dur)
    return camera(o, 540, 930, z) + series_tag(TAG) + head(t, u=t / .25 if t < .25 else 1)
def s1(c):
    t = c.t; g = c.st(1); left = 3 - (t - g)
    o = lab(t) + scales(t, 3 * math.sin(t * 9))
    o += bot(c, 540, FY + 30, .72, ((-150, -420), (150, -420)), "wow", look=(0, .2), giggle=.3)
    o += person(c, "AMAY", 190, FY, .78, "chin", "think", look=(.7, -.8), tilt=-5)
    o += person(c, "ANVI", 890, FY, .78, blend("point", "hips", c.u(g, g + .3)), "grin" if t < g else "smug", look=(0, .3), seed=1.3, flip=True)
    o = camera(o, 540, 930, 1.05)
    o += series_tag(TAG) + head(t)
    if t >= g: o += countdown(540, 800, left, 3, 128)
    return o
def s2(c):
    t = c.t; hit = .42; w = c.st(2)
    a = lerp(0, 27, clamp(t / hit) ** 2) + (7 * math.exp(-5 * (t - hit)) * math.sin((t - hit) * 26) if t > hit else 0)
    fly = clamp((t - hit + .06) / 1.5); lift = 320 * fly * (1 - fly) if 0 < fly < 1 else 0
    sh = 22 * math.exp(-6 * (t - hit)) * math.sin(t * 70) if t > hit else 0
    o = lab(t) + (G(840, 1000, 1, burst(0, 0, 330 * back((t - hit) / .2), t)) if t > hit else "") + scales(t, a, True, "wow", "smug" if t > hit else "happy", lift=lift)
    o += bot(c, 540, FY + 30, .72, ((-190, -500), (190, -500)), "laugh", giggle=1 if t > hit else 0, hop=40 * abs(math.sin(t * 8)) if t > hit else 0)
    o += person(c, "AMAY", 190, FY, .78, "head" if t > hit else "chin", "wow" if t > hit else "think", look=(.8, -.4), hop=70 * abs(math.sin((t - w) * 6)) if w < t < w + .52 else 0)
    o += person(c, "ANVI", 890, FY, .78, "hips", "laugh" if t > hit else "smug", look=(-.6, -.6), seed=1.3)
    z = 1.05 + .1 * ease((t - hit) * 3)
    if t > w: z += .2 * ease((t - w) * 4)
    u = ease((t - w) * 4) if t > w else 0
    o = camera(o, lerp(540, 410, u) + sh, lerp(930, 1010, u) + sh * .6, z)
    return o + (series_tag(TAG) if t < w else "") + (txt(540, 262, "THE CLOUD WINS!", 116, YEL, sw=32, pop=back((t - c.st(1)) / .22), rot=-3) if t > c.st(1) and t < w else "")
N = 72
def s3(c):
    t = c.t; b = c.st(1) + .55; end = c.en(1) - 1.1
    o = sky(t)
    up = ease((t - c.st(1)) * 3)
    cy = lerp(740, 640, up); cs = lerp(1.6, 1.35, up)
    o += cloud(540, cy + 10 * math.sin(t * 2), cs * back(clamp(t / .3 + .5)), t, "smug" if up else "happy")
    if t < c.st(1) + .3:                                # look inside: drops swirl out of the cloud
        k = clamp((t - c.en(0) + 1.7) / .3)
        o += lens(540, 1150, 290, t, k)
        if k: o += txt(540, 262, "TINY WATER DROPS", 104, "#fff", sw=30, pop=back(k))
    else:
        n = int(N * clamp((t - b) / (end - b)))
        for i in range(n):
            r, q = i // 12, i % 12
            land = b + (i + 1) / N * (end - b); f = clamp((t - land) / .22)
            x = 70 + q * 85 + (0 if r % 2 else 14); y = 1475 - r * 92
            o += mini_elephant(x, y - 700 * (1 - f) ** 2, .79 * (1 + .12 * math.sin(f * 3.14)), rot=6 * math.sin(i * 7), col=["#8FA6FF", "#B79BFF", "#7FC8FF"][(i * 5 + r) % 3])
        lab_ = "1 CLOUD" if t < b else f"{n} ELEPHANTS" if n < N else "70+ ELEPHANTS!"
        o += txt(540, 262, lab_, 120 if n < N else 128, YEL, sw=32, pop=1 if n < N else 1 + .06 * math.sin(t * 14))
    return camera(o, 540, 960, 1.0 + .03 * ease(t / c.dur)) + series_tag(TAG)
def s4(c):
    t = c.t; a = c.st(1); m = c.u(a, a + .5)
    o = sky(t)
    bobb = 14 * math.sin(t * 2.2)
    if m:
        for i in range(9):
            x = 300 + (i % 5) * 120; ph = (t * .9 + i * .37) % 1; y = lerp(1330, 880, ph)
            o += f'<g opacity="{m * math.sin(math.pi * ph):.2f}"><path d="M{x} {y+90:.0f} q16 -26 0 -50 q-16 -26 0 -46" fill="none" {st(15, "#fff")}/><path d="M{x-24} {y+14:.0f} L{x} {y-18:.0f} L{x+24} {y+14:.0f}" fill="none" {st(15, "#fff")}/></g>'
    o += cloud(540, 760 + bobb, 1.75, t, "happy" if m else "smug")
    if m:
        for i in range(26):
            x = 540 + 300 * math.sin(i * 2.4) * (.35 + .65 * ((i * 37) % 10) / 10); y = 570 + 130 * math.cos(i * 1.7) + bobb + 9 * math.sin(t * 4 + i)
            if abs(x - 540) < 130 and y > 540: continue
            o += drop(x, y, .26 * m)
        o += txt(540, 262, "TINY + SPREAD OUT = FLOATS", 72, "#fff", sw=28, pop=back((t - a - .8) / .3)) if t > a + .8 else ""
    o += person(c, "AMAY", 195, FY + 10, .84, "head" if t < a else blend("head", "down", c.u(a, a + .4)), "worried" if t < a else "happy", look=(.3, -1), hop=0)
    o += person(c, "ANVI", 885, FY + 10, .84, "hips" if t < a else "point", "happy", look=(-.5, 0) if t < a + .7 else (0, -.6), seed=1.3)
    return camera(o, 540, 960, 1.02) + series_tag(TAG)
def s5(c):
    t = c.t; r0 = c.st(1); rain = t > r0; q = c.st(3)
    o = lab(t)
    cx = 540; cyy = 620 + 8 * math.sin(t * 3); s = .8 * back(t / .35)
    if rain:
        for i in range(46):
            ph = (t * 1.9 + i * .173) % 1; x = cx - 160 + (i * 67) % 320; y = lerp(cyy, 1470, ph)
            if y < 1470 and t - r0 > ph / 1.9: o += f'<path d="M{x} {y:.0f} v34" {st(9, SKY)}/>'
        pud = c.u(r0 + .3, r0 + 1.8); o += f'<ellipse cx="540" cy="1478" rx="{420*pud:.0f}" ry="{44*pud:.0f}" fill="{SKY}" {st(9)}/><ellipse cx="470" cy="1470" rx="{130*pud:.0f}" ry="{12*pud:.0f}" fill="#fff" opacity="0.6"/>'
    dance = t > q
    o += bot(c, 540, 1475, 1.0, ((-190, -520), (190, -520)) if not dance else ((-215, -420 + 110 * math.sin(t * 9)), (215, -420 - 110 * math.sin(t * 9))), "laugh" if dance or not rain else "wow", look=(0, -.8) if not dance else (0, 0), giggle=.95 if dance else 0, roll=t * 200 if dance else 0)
    o += cloud(cx, cyy, s, t, "wow" if rain and not dance else "happy", col="#fff" if not rain else "#DCE5FF", shade="#C9D6FF" if not rain else "#97A9E8", squish=.06 * math.sin(t * 18) if r0 < t < r0 + .6 else 0)
    o += person(c, "AMAY", 170, FY - 40, .74, "wide" if rain else "up", "wow" if rain and not dance else "laugh" if dance else "grin", look=(.9, -.3), wet=t > c.st(2) + .5)
    o += person(c, "ANVI", 915, FY - 40, .74, blend("down", "head", c.u(r0, r0 + .3)) if not dance else "hips", "laugh" if dance else "wow" if rain else "happy", look=(-.9, -.3), seed=1.3)
    if dance: o += txt(540, 262, "SPLISH SPLASH!", 116, SKY, sw=32, pop=back((t - q) / .25), rot=3 * math.sin(t * 6))
    return camera(o, 540, 960, 1.0 + .04 * ease((t - q) * 2)) + series_tag(TAG)
def s6(c):
    t = c.t; b = c.st(1)
    o = lab(t) + burst(540, 760, 1500, t * .5, "#6B3FD0", "#5A32B8", 14) + f'<rect x="-200" y="1180" width="1480" height="1000" fill="#33207A"/><path d="M-200 1180 H1280" {st(12)}/>'
    o += glow(540, 760, 620, "#FF4F9A", .35) + confetti(t)
    o += cloud(540, 560 + 16 * math.sin(t * 2.4), 1.0, t, "smug") if t < b else ""
    if t < b: o += txt(540, 262, "HEAVY... BUT IT FLOATS!", 88, YEL, sw=30, pop=back((t - .5) / .3) if t > .5 else 0)
    else:
        u = back((t - b) / .3)
        o += txt(540, 330, "LITTLE GIGGLES.", 118, YEL, sw=32, pop=u) + txt(540, 460, "BIG DISCOVERIES.", 118, "#fff", sw=32, pop=back((t - b - .25) / .3) if t > b + .25 else 0)
        o += pill(540, 640, "LIKE & SUBSCRIBE!", 74, "#E62117", pop=back((t - b - .5) / .3) * (1 + .04 * math.sin(t * 9)) if t > b + .5 else 0)
    j = lambda p: 46 * abs(math.sin(t * 5 + p))
    o += bot(c, 540, FY + 20, .84, ((-190, -520), (190, -520)), "laugh", giggle=.6, hop=j(1) * .6)
    o += person(c, "AMAY", 190, FY - 10, .82, "up" if t < b else "wide", "grin", hop=j(0), look=(0, 0))
    o += person(c, "ANVI", 890, FY - 10, .82, "up", "laugh" if t > b else "grin", hop=j(2), seed=1.3)
    return camera(o, 540, 960, 1.0) + series_tag(TAG)
SCENES = [s0, s1, s2, s3, s4, s5, s6]
def sfx(i, c):
    if i == 0: return [(0, "bzzt", .5), (.05, "pop", 1), (c.st(1), "boing", .6)]
    if i == 1: return [(c.st(1) + k, "tick", 1.2) for k in range(3)] + [(c.st(1) + k + .5, "tick", .5) for k in range(3)]
    if i == 2: return [(.02, "whoosh", .9), (.42, "slam", 2.2), (.5, "slideup", .6), (1.15, "slidedown", .4), (c.st(1), "tada", .8)]
    if i == 3: return [(.02, "whoosh", .6), (c.en(0) - 1.7, "pop", 1), (c.st(1), "pop", 1)] + [(c.st(1) + .6 + k * .24, "pop", .5) for k in range(int((c.en(1) - 1.7 - c.st(1)) / .24))] + [(c.en(1) - 1.1, "tada", .7)]
    if i == 4: return [(.02, "whoosh", .5), (c.st(1), "ding", .5)]
    if i == 5: return [(.05, "pop", 1.2), (c.st(1), "slidedown", .5), (c.st(1), "rain", .9), (c.st(3), "boing", .8)]
    return [(.02, "tada", .8), (c.st(1), "pop", 1), (c.st(1) + .25, "pop", 1), (c.st(1) + .5, "ding", .8)]
