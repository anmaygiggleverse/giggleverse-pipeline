"""Sample reel: Amay, Anvi and the Statue Game."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kids import *
AX, NX, FY = 250, 835, 1430
AS, NS = .98, .98
def head(s, size, t0, t, fill="#FFE04A", rot=0): return txt(540, 270, s, size, fill, ink=INK2, sw=32, pop=back((t - t0) / .25), rot=rot) if t > t0 else ""
def world(t, melt=0, pop=True, **k): return park(t, **k) + stump(540, 1350, melt, t, pop)
STAT = dict(hands="statue", kinds=("open", "mitt"), legs=((0, 0), (30, 120)))
STAN = dict(hands="statue", kinds=("open", "open"), legs=((0, 0), (0, 0)))
def nosexy(rot=0): return AX, FY + (-648 + 42) * AS

def s0(c):
    t = c.t; k = c.st(1); m = c.st(2)
    a = kid(c, "AMAY", AX, FY, AS, "point" if t < k + .2 else ((-150, -285), (212, -430)), "wow" if t < k else "grin", (.9, .5), hop=30 * abs(math.sin(t * 9)) if t < .5 else 0, kinds=("mitt", "point"), tilt=5)
    n = kid(c, "ANVI", NX, FY, NS, ((-195, -390), (122, -205)) if t > k - .1 else "up", "grin" if t < m else "smug", (-.9, .3), hop=45 * abs(math.sin((t - k) * 9)) if k < t < k + .7 else 0, kinds=("point", "mitt") if t > k - .1 else ("open", "open"), tilt=-5)
    z = ease(t / .5)
    return camera(world(t) + a + n, 540, lerp(1140, 965, z), lerp(1.75, 1.0, z)) + head("ONE ICE POP. TWO KIDS.", 84, .15, t, "#fff")
def s1(c):
    t = c.t; g = c.st(1)
    a = kid(c, "AMAY", AX, FY, AS, blend(KP["hips"], KP["hero"], c.u(.05, .4)), "grin" if t < g else "smug", (.6, 0), kinds=("mitt", "point"))
    n = kid(c, "ANVI", NX, FY, NS, "hips", "happy" if t < g else "grin", (-.8, -.3), hop=30 * abs(math.sin((t - g) * 9)) if t > g else 0, tilt=-4)
    return camera(world(t) + a + n, 540, 960, 1.0 + .03 * t / c.dur) + head("THE STATUE GAME!", 108, .1, t)
def s2(c):
    t = c.t; s = .35; f = c.dur; wob = 2.2 * ease((t - 1.4) / 1) * math.sin(t * 22)
    a_in = ease(t / .18); land = 2.75
    nx, ny = nosexy(); u = ease((t - .9) / (land - .9))
    bx, by = lerp(1150, nx, u) + 70 * math.sin(t * 5) * (1 - u), lerp(620, ny, u) + 90 * math.sin(t * 6.5) * (1 - u)
    look = (lerp(0, 1, clamp((bx - AX) / 500)), clamp((by - 830) / 200, -1, 1)) if t < land - .1 else (0, .9)
    L = tuple((lerp(p[0], q[0], a_in), lerp(p[1], q[1], a_in)) for p, q in zip(((0, 0), (0, 0)), STAT["legs"]))
    a = kid(c, "AMAY", AX, FY, AS, blend("down", "down", 0) if 0 else tuple((lerp(p[0], q[0], a_in), lerp(p[1], q[1], a_in)) for p, q in zip(KP["hips"], KP["statue"])), "hold" if t < land else "tickle", look, still=True, rot=wob, kinds=STAT["kinds"], legs=L)
    n = kid(c, "ANVI", NX, FY, NS, tuple((lerp(p[0], q[0], a_in), lerp(p[1], q[1], a_in)) for p, q in zip(AP["hips"], AP["statue"])), "hold", (-.9, -.2) if t > 1 else (0, 0), still=True, kinds=STAN["kinds"])
    w = world(t, melt=.55 * ease((t - .6) / (f - .6)), sx=850 - 10 * t / f, sy=470 + 110 * t / f, ss=.8 + .25 * t / f) + a + n + (butterfly(bx, by, lerp(.95, .56, u), t, 13 if t < land else 3, rot=12 * math.sin(t * 5) * (1 - u)) if t > .9 else "")
    z = ease((t - land + .2) / .4)
    return camera(w, lerp(540, 330, z), lerp(960, 900, z), lerp(1.03, 1.45, z)) + (head("FREEZE!", 170, 0, t, "#BFF0FF", rot=-3) if t < 1.5 else head("DON'T... MOVE...", 100, 1.5, t, "#fff"))
def s3(c):
    t = c.t; a0, b0 = c.st(1), c.st(2)
    nx, ny = nosexy(); wob = 2.6 * math.sin(t * 20) * (.5 + .5 * math.sin(t * 2))
    a = kid(c, "AMAY", AX, FY, AS, STAT["hands"], "tickle" if t < b0 else "wow", (0, .9) if t < b0 else (.9, .2), still=True, rot=wob, kinds=STAT["kinds"], legs=STAT["legs"])
    n = kid(c, "ANVI", NX, FY, NS, STAN["hands"], "smug", (-.9, -.2), still=True, kinds=STAN["kinds"], tilt=-3)
    w = world(t, melt=lerp(.55, .85, t / c.dur), sx=865, sy=610, ss=.95) + a + n + butterfly(nx + 3 * math.sin(t * 20), ny, .56, t, 3)
    z1, z2 = ease((t - a0 + .1) / .25), ease((t - b0 + .1) / .25)
    cx, cy, zz = lerp(lerp(560, 350, z1), 660, z2), lerp(lerp(940, 860, z1), 1000, z2), lerp(lerp(1.08, 1.6, z1), 1.25, z2)
    return camera(w, cx, cy, zz) + (head("STATUES DON'T TALK!", 92, b0, t) if t > b0 else head("STATUES HAVE NO NOSES!", 80, a0, t, "#fff"))
def s4(c):
    t = c.t; e = c.en(0); bang = lerp(c.st(0), e, .78); r = c.st(2)
    nx, ny = nosexy(); q = clamp((t - bang) / .55)
    pre = t < bang; bl = 0 if pre else max(0, 1 - q)
    ntop = FY + (-498 - 150) * NS
    if pre:
        k = clamp((t - .1) / (bang - .1)); H_ = tuple((lerp(p[0], q_[0], ease(k * 1.3 - .3)), lerp(p[1], q_[1], ease(k * 1.3 - .3))) for p, q_ in zip(KP["statue"], ((-150, -330), (-70, -600))))
        a = kid(c, "AMAY", AX, FY, AS, KP["statue"], "tickle", (0, .8), still=True, op=.25 + .7 * k, red=.7 * k, tilt=-14 * k, kinds=("open", "mitt"), legs=((0, 0), (30, 120 * (1 - k))), rot=2 * math.sin(t * 30) * k)
    else:
        el = t < r - .05      # a polite sneeze, into the elbow
        a = kid(c, "AMAY", AX, FY, AS, ((-190, -330), (-128, -650)) if el else "shrug", "sneeze" if el else "wow", (.8, 0), still=el, op=0, red=.7, tilt=16 * (1 - q) + 6, blow=bl, hop=70 * math.sin(math.pi * q), ctrl=(None, (150, -590)) if el else (None, None), kinds=("open", "mitt") if el else ("open", "open"), sq=.05 * (1 - q))
    w = t > r
    bxy = (lerp(nx, NX, q), lerp(ny, ntop, q) - 260 * math.sin(math.pi * q))
    n = kid(c, "ANVI", NX, FY, NS, "up" if w else STAN["hands"], "laugh" if w else ("smug" if pre else "wow"), (-.8, 0), still=not w, blow=bl, kinds=("open", "open"), hop=70 * abs(math.sin((t - r) * 8)) if w else 0, on_head=butterfly(0, -152, .85, t, 3) if q >= 1 else "")
    sh = 0 if pre else 16 * math.sin(t * 60) * max(0, 1 - q)
    o = world(t, melt=lerp(.85, .97, t / c.dur), sx=840, sy=580, ss=1.05) + a + n + (butterfly(*bxy, .56 if pre else lerp(.56, .85, q), t, 16, rot=q * 720) if pre or q < 1 else "")
    if not pre and t < bang + .5: o += "".join(f'<path d="M{AX+190+80*q} {815+i*44} q50 {-14+i*7} 110 {i*8-12} t110 0" {s_(12, "#fff")} opacity="{1-q:.2f}"/>' for i in range(4))
    k = ease(t / max(.1, bang - .1))
    cam = camera(o, lerp(460, 340, k) + sh, lerp(920, 860, k), lerp(1.2, 1.7, k)) if pre else camera(o, lerp(340, 540, ease(q * 1.6)) + sh, lerp(860, 950, ease(q * 1.6)), lerp(1.7, 1.02, ease(q * 1.6)))
    return cam + ("" if pre else head("AH-CHOO!", 170, bang, t, "#fff", rot=-5) if t < r else head("ANVI WINS!", 140, r, t))
def s5(c):
    t = c.t; u = c.st(2); d = t < c.st(1)
    a = kid(c, "AMAY", AX, FY, AS, "down" if t < u else ((-150, -285), (195, -745)), "wow" if t < u else "grin", (.8, .9) if t < u else (.8, -1), tilt=10 if t < u else 0, kinds=("mitt", "mitt" if t < u else "point"))
    n = kid(c, "ANVI", NX, FY, NS, "down" if d else "shrug", "wow" if d else ("sad" if t < u + .5 else "wow"), (-.9, .8) if t < u + .3 else (-.1, -1), tilt=-8, kinds=("open", "open"), on_head=butterfly(0, -152, .85, t, 2))
    z, y = ease(t / .3), ease((t - u + .05) / .35)
    o = world(t, melt=1, sx=800, sy=570, ss=1.1, se="happy" if t < u else "yum") + a + n
    zo = ease((t - .95) / .3)
    return camera(o, 540, lerp(lerp(1160, 1010, zo), 800, y), lerp(lerp(lerp(1.0, 1.6, z), 1.12, zo), 1.18, y)) + (head("UH-OH.", 150, .15, t, "#fff") if t < u else head("SLURP!", 160, u + .2, t, rot=-4))
def twin(x, y, s, gap, t, rot=0): return G(x, y, s, icepop(-46 - gap, 0, 1, -gap * .12, 0, t, "#FF6F91", "#FFC1CF") + icepop(46 + gap, 0, 1, gap * .12, 0, t, "#FF6F91", "#FFC1CF"), rot=rot)
def s6(c):
    t = c.t; sn = c.en(0) + .12; g = c.st(2); up = ease((t - .35) / .4)
    lid = ease((t - .05) / .25); q = ease((t - sn) / .2); h = ease((t - g + .1) / .45)
    o = park(t, 850, 540, .85) + cooler(540, 1385, 1.1, lid)
    ho = ease((t - .5) / .3)
    HA = ((-150, -285), (lerp(150, 238, ho), lerp(-285, -440, ho))); HN = ((lerp(-122, -190, ho), lerp(-205, -390, ho)), (122, -205))
    a = kid(c, "AMAY", AX, FY, AS, HA, "wow" if t < sn else "laugh" if t > g else "grin", (.8, .2), hop=36 * abs(math.sin(t * 9)) if t < .7 else 0)
    n = kid(c, "ANVI", NX, FY, NS, HN, "wow" if t < sn else "grin", (-.8, 0), hop=36 * abs(math.sin(t * 9 + 1)) if t < .7 else 0, on_head=butterfly(0, -152, .85, t, 3))
    ax, ay, nx, ny = AX + 238 * AS + 12, FY - 440 * AS - 20, NX - 190 * NS - 12, FY - 390 * NS - 20
    yy = lerp(1300, 1010, up)
    if t < g - .1: tp = twin(540, yy, 1.15, 26 * q, t)
    else: tp = icepop(lerp(540 - 83, ax, h), lerp(yy, ay, h), 1.12, lerp(-3, -9, h), 0, t, "#FF6F91", "#FFC1CF") + icepop(lerp(540 + 83, nx, h), lerp(yy, ny, h), 1.12, lerp(3, 10, h), 0, t, "#FF6F91", "#FFC1CF")
    fl = burst(540, 880, 300 * ease((t - .4) / .3), t, "#FFF3A8", "#FFE04A") if .4 < t < g else ""
    z = ease(t / .4)
    return camera(o + fl + a + n + tp, 540, 990, lerp(1.0, 1.1, z)) + (head("A TWIN POP!", 130, .5, t) if t < sn else head("SNAP!", 170, sn, t, "#fff", rot=-4) if t < g else head("SHARE IT!", 150, g, t))
def s7(c):
    t = c.t; n0 = c.st(1); e = c.en(1) + .15; ch = t > n0
    o = park(t, 890, 590, .75) + cooler(540, 1360, .95, 0)
    bite = .5 + .5 * math.sin(t * 9) if t > e else 0
    HA = ((-150, -285), (lerp(195, 70, bite), lerp(-470, -425, bite))); HN = ((lerp(-172, -66, bite), lerp(-360, -268, bite)), (122, -205) if not n0 < t < e else (190, -430))
    pop_ = lambda x, y, r: icepop(x, y, .88, r, 0, t, "#FF6F91", "#FFC1CF")
    a = kid(c, "AMAY", AX + 10, FY, AS, HA, "smug" if t < n0 else "wow" if t < n0 + .5 else "laugh", (.8, .1), held=pop_(HA[1][0] + 10, HA[1][1] - 6, lerp(-6, -24, bite)))
    n = kid(c, "ANVI", NX, FY, NS, HN, "smug" if t < n0 else "grin" if t < e else "laugh", (-.8, -.1), held=pop_(HN[0][0] - 10, HN[0][1] - 6, lerp(8, 26, bite)), kinds=("mitt", "open"), hop=40 * abs(math.sin((t - n0) * 10)) if n0 < t < e else 0, on_head=butterfly(0, -152, .85, t, 3))
    r = camera(o + a + n, 540, 960, 1.02)
    if t < e: return r + (head("AGAIN?", 140, 0, t, "#fff") if not ch else head("EAT IT, QUICK!", 124, n0, t, rot=-3))
    return r + head("SHARE FAST.", 128, e, t, "#fff") + (txt(540, 410, "MELT LESS!", 128, "#FFE04A", ink=INK2, sw=32, pop=back((t - e - .45) / .25)) if t > e + .45 else "") + (pill(540, 1720, "LIKE & SUBSCRIBE!", 74, "#E62117", pop=back((t - e - .9) / .3) * (1 + .03 * math.sin(t * 9))) if t > e + .9 else "")
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7]
def sfx(i, c):
    if i == 0: return [(.02, "whoosh", .7), (.15, "pop", 1), (c.st(1), "boing", .4)]
    if i == 1: return [(.1, "tada", .6), (c.st(1), "pop", .7)]
    if i == 2: return [(.02, "slam", .9), (.95, "slideup", .25)] + [(1.4 + k * .4, "tick", .7) for k in range(4)] + [(2.75, "ding", .7)]
    if i == 3: return [(c.st(1) - .1, "whoosh", .4), (c.st(2) - .1, "whoosh", .4)]
    if i == 4: b = lerp(c.st(0), c.en(0), .78); return [(b, "slam", 1), (b, "whoosh", 1), (c.st(2), "tada", .8)]
    if i == 5: return [(.05, "slidedown", .7), (.7, "pop", .5), (c.st(2) + .2, "boing", .7)]
    if i == 6: return [(.05, "pop", .8), (.4, "ding", .9), (c.en(0) + .12, "slam", .7), (c.st(2) + .2, "pop", .8)]
    return [(c.st(1), "boing", .6), (c.en(1) + .15, "tada", .6), (c.en(1) + 1.05, "pop", .9)]
