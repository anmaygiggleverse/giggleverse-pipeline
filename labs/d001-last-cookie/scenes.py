"""Five-Second Junior Detective 1: Who took the last cookie?"""
from lab import *
MOOD = "detective"
TAG = "5-SECOND JUNIOR DETECTIVE"
FY = 1330
BX = 830

def kitchen(t):
    o = '<defs><linearGradient id="kw" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0E5A6B"/><stop offset="1" stop-color="#17A398"/></linearGradient></defs><rect x="-300" y="-300" width="1680" height="2520" fill="url(#kw)"/>'
    for r in range(7):
        for q in range(9): o += f'<rect x="{-90+q*150+(75 if r%2 else 0)}" y="{180+r*96}" width="140" height="86" rx="12" fill="#fff" opacity="{.05+.03*((r*3+q)%3)}"/>'
    o += f'<path d="M700 -300 L240 -300 L-60 1180 H1140 Z" fill="#FFE9A8" opacity="0.13"/>'
    # window with a moon
    o += f'<rect x="90" y="330" width="300" height="300" rx="34" fill="#1D1250" {st(14)}/><circle cx="270" cy="440" r="52" fill="#FFF1B8"/><circle cx="250" cy="424" r="10" fill="#EBD88A"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="{3.5+1.5*math.sin(t*3+x):.1f}" fill="#fff"/>' for x, y in ((140, 390), (170, 520), (330, 560), (220, 580))) + f'<path d="M240 330 V630 M90 480 H390" {st(12, "#FF7A2F")}/><rect x="90" y="330" width="300" height="300" rx="34" fill="none" {st(14, "#FF7A2F")}/>'
    # shelf, jar and the empty plate
    o += f'<rect x="470" y="690" width="520" height="30" rx="12" fill="{ORANGE}" {st(10)}/>'
    o += f'<path d="M620 690 V520 Q620 490 650 490 H770 Q800 490 800 520 V690 Z" fill="#fff" fill-opacity="0.28" {st(10)}/><path d="M634 676 v-40" {st(8, "#fff")}/>' + G(850, 676, 1, f'<rect x="-10" y="-34" width="160" height="38" rx="16" fill="{PINK}" {st(10)}/>', rot=-10) + pill(710, 600, "COOKIES", 32, YEL, INK)
    o += "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#D08B45" {st(4)}/>' for x, y, r in ((596, 684, 6), (570, 682, 8), (680, 678, 6), (735, 680, 7)))
    # floor
    o += f'<rect x="-300" y="1140" width="1680" height="1200" fill="#F7B267"/>'
    for r, yy in enumerate((1140, 1210, 1320, 1490, 1740)):
        for q in range(-6, 8): 
            if (q + r) % 2: 
                y2 = (1210, 1320, 1490, 1740, 2300)[r]; f = lambda x, y: 540 + x * (.7 + (y - 1140) / 620)
                o += f'<path d="M{f(q*150,yy):.0f} {yy} L{f(q*150+150,yy):.0f} {yy} L{f(q*150+150,y2):.0f} {y2} L{f(q*150,y2):.0f} {y2} Z" fill="#F29A44"/>'
    return o + f'<path d="M-300 1140 H1380" {st(14)}/>'
def flour():
    """Spilled flour with one long wheel track running to GiggleBot."""
    o = f'<path d="M150 1400 Q210 1340 380 1368 Q560 1330 720 1372 Q900 1380 850 1440 Q760 1496 560 1474 Q360 1510 220 1470 Q90 1450 150 1400 Z" fill="#fff" stroke="#E6D9C4" stroke-width="8"/>'
    d = "M250 1446 Q470 1384 640 1424 T 830 1372"
    o += f'<path d="{d}" fill="none" {st(34, "#C9B79C")}/><path d="{d}" fill="none" stroke="#8D7A5E" stroke-width="22" stroke-dasharray="7 13"/>'
    return o + G(120, 1410, .9, f'<path d="M-60 0 L-70 -110 Q0 -130 66 -108 L60 0 Z" fill="#FFF6E5" {st(9)}/><path d="M-70 -110 l20 -26 22 20 22 -22 22 22 24 -20 26 28" fill="#FFF6E5" {st(9)}/>' + txt(0, -56, "FLOUR", 36, ORANGE, sw=0), rot=-12)
def choc(): return f'<circle cx="0" cy="0" r="13" fill="#5A2C1A"/><circle cx="17" cy="9" r="8" fill="#5A2C1A"/><circle cx="-12" cy="14" r="7" fill="#5A2C1A"/>'
HAND = (-190, -330)
def suspects(c, t, be="happy", ae="happy", ce="smug", hat=True, amay="hips", hands=None, blook=(0, 0), giggle=0.0, bhop=0.0, cx=520):
    hands = hands or (HAND, (165, -150)); hx, hy = hands[0]
    o = flour()
    o += cat(cx, FY, .95, t, ce, look=math.sin(t * 1.4))
    o += person(c, "AMAY", 235, FY, .86, amay, ae, look=(.3 * math.sin(t), 0))
    return o + bot(c, BX, FY + 34, .98, hands, be, look=blook, giggle=giggle, hop=bhop, held=G(hx, hy, 1, choc()), antenna=cookie(0, -8, .8) if hat else "")
def ring(x, y, r, u, t): return f'<g transform="translate({x},{y}) scale({back(u):.3f})"><circle r="{r}" fill="none" {st(30)}/><circle r="{r}" fill="none" stroke="{YEL}" stroke-width="16" stroke-dasharray="40 18" stroke-dashoffset="{-t*90:.0f}"/></g>' if u > 0 else ""
def glass(x, y, s=1.0, rot=0):
    return G(x, y, s, f'<path d="M66 66 L150 150" {st(46)}/><path d="M74 74 L150 150" {st(26, PINK)}/><circle r="92" fill="#BFF3FF" fill-opacity="0.28" {st(26)}/><circle r="92" fill="none" {st(12, YEL)}/><path d="M-56 -20 Q-46 -56 -10 -62" fill="none" {st(12, "#fff")}/>', rot=rot)
def found(n, t=0, y=1740):
    """Three stars that light up as clues are found."""
    return "".join(G(400 + i * 140, y, .92 + (.12 * math.sin(t * 8) if i == n - 1 else 0), f'<circle r="56" fill="{INK}"/><circle r="45" fill="{YEL if i < n else "#5B4DB8"}"/>') + txt(400 + i * 140, y + 2, str(i + 1), 62, INK if i < n else "#8F84E0", sw=0) for i in range(3))

def s0(c):
    t = c.t; g = c.st(1)
    # Anvi at the empty jar, then pull back to the suspects
    u = ease((t - c.en(0) + .1) / .45)
    w = kitchen(t) + (person(c, "ANVI", 350 - 700 * u, 1190, .84, "point", "wow", look=(.8, -.6), seed=1.3) if u < 1 else "")
    if u > 0: w += G(0, 1300 * (1 - u), 1, suspects(c, t, "happy", "worried", "smug"))
    o = camera(w, lerp(560, 540, u), lerp(850, 930, u), lerp(1.45, 1.0, u))
    head = txt(540, 262, "WHO TOOK THE COOKIE?", 88, YEL, sw=30, pop=back(t / .25)) if t < g else txt(540, 262, "FIND 3 CLUES!", 122, YEL, sw=32, pop=back((t - g) / .25))
    return o + series_tag(TAG, "#6A5CFF") + head
def s1(c):
    t = c.t; left = 5 - (t - c.st(0))
    o = camera(kitchen(t) + suspects(c, t, "happy", "worried", "smug"), 540, 930, 1.0)
    return o + series_tag(TAG, "#6A5CFF") + txt(540, 262, "FIND 3 CLUES!", 122, YEL, sw=32) + countdown(540, 1730, max(0.01, left), 5, 104)
def s2(c):
    t = c.t; z = ease(t / .45); m = lerp(c.st(0), c.en(0), .5)
    w = kitchen(t) + suspects(c, t, "worried", "happy", "smug" if t < m else "wow", blook=(-.6, .6))
    k = ease((t - m) * 3)
    o = camera(w, lerp(lerp(540, 560, z), 500, k), lerp(lerp(930, 1400, z), 1250, k), lerp(lerp(1, 1.75, z), 1.25, k))
    if t < m: o += glass(lerp(180, 850, ease((t - .3) / 1.6)), 960 + 24 * math.sin(t * 5), 1.35)
    return o + series_tag(TAG, "#6A5CFF") + txt(540, 262, "ONE WHEEL TRACK", 100, YEL, sw=30, pop=back((t - .7) / .25) if t > .7 else 0) + found(1 if t > .7 else 0, t)
def s3(c):
    t = c.t; z = ease(t / .4)
    w = kitchen(t) + suspects(c, t, "worried", "wow", "wow", blook=(-1, .8))
    hx, hy = BX + HAND[0] * .98, FY + 34 + HAND[1] * .98
    o = camera(w, lerp(540, hx + 40, z), lerp(930, hy + 60, z), lerp(1, 2.9, z)) + ring(424, 786, 190, (t - .5) / .25, t)
    return o + series_tag(TAG, "#6A5CFF") + txt(540, 262, "CHOCOLATE HAND", 104, YEL, sw=30, pop=back((t - .6) / .25) if t > .6 else 0) + found(2 if t > .6 else 1, t)
def s4(c):
    t = c.t; z = ease(t / .3)
    sw = 150 * math.sin(t * 7)
    w = kitchen(t) + suspects(c, t, "worried", "think", "smug", amay="chin", hands=((-215, -330 + sw * .5), (215, -330 - sw * .5)), blook=(math.sin(t * 5), .2))
    return camera(w, lerp(600, 680, z), lerp(930, 1010, z), lerp(1.2, 1.5, z)) + series_tag(TAG, "#6A5CFF") + found(2)
def s5(c):
    t = c.t; a = lerp(c.st(0), c.en(0), .55); r = c.st(1); w_ = c.st(2)
    up = ease((t - a) / .7)
    w = kitchen(t) + suspects(c, t, "wow" if t > r else "worried", "wow", "wow", blook=(0, -1) if t > a else (0, 0), amay="point" if t > w_ else "down")
    back_ = ease((t - w_ + .05) * 5)
    o = camera(w, lerp(BX, 560, back_), lerp(lerp(1010, 768, up), 940, back_), lerp(lerp(1.5, 2.3, up), 1.08, back_))
    if r < t < w_: o = o + ring(540, 960, 200, (t - r) / .2, t)
    return o + series_tag(TAG, "#6A5CFF") + (txt(540, 262, "IT'S A COOKIE HAT!", 104, YEL, sw=30, pop=back((t - w_) / .25), rot=-2) if t > w_ else "") + found(3 if t > r else 2, t)
def s6(c):
    t = c.t; a = c.st(2); lift = c.st(1)
    w = kitchen(t); hat = t < a
    hp = ((-190, -330), blend(((0, 0), (165, -150)), ((0, 0), (60, -560)), c.u(.2, .7))[1])
    w += suspects(c, t, "wow" if t < c.en(0) else "laugh", "laugh", "wow" if t > a else "smug", hat=hat, amay="up" if t > a else "wide", hands=hp if hat else ((-190, -480), (190, -480)), giggle=1 if t > lift else 0, bhop=30 * abs(math.sin(t * 8)) if t > lift else 0)
    if not hat:
        q = ease((t - a) * 2.2)
        for i, (tx, ty) in enumerate(((385, 860), (650, 860))):     # two halves, one each (no chocolate for Pickle!)
            sg = -1 if i == 0 else 1; half = f"M0 -66 A66 66 0 0 {0 if i == 0 else 1} 0 66 Z"
            w += G(lerp(830, tx, q), lerp(740, ty, q) - 160 * math.sin(math.pi * q), 1.15, f'<defs><clipPath id="ck{i}"><path d="{half}"/></clipPath></defs><g clip-path="url(#ck{i})">{cookie(0, 0, 1.12)}</g><path d="{half}" fill="none" {st(9)}/>', rot=sg * (14 + 6 * math.sin(t * 6)))
    z = ease(t / .3)
    return camera(w, lerp(BX - 60, 540, c.u(a - .1, a + .3)), lerp(920, 930, z), lerp(1.45, 1.0, c.u(a - .1, a + .3))) + (confetti(t) if t > a else "") + series_tag(TAG, "#6A5CFF") + (txt(540, 262, "CASE CLOSED!", 124, YEL, sw=32, pop=back((t - a) / .25), rot=-2) if t > a else "")
def s7(c):
    t = c.t; b = c.st(1)
    o = kitchen(t) + burst(540, 760, 1600, t * .5, "#20B8AC", "#17A398", 14) + f'<rect x="-300" y="1180" width="1680" height="1200" fill="#F7B267"/><path d="M-300 1180 H1380" {st(14)}/>' + confetti(t)
    j = lambda p: 40 * abs(math.sin(t * 5 + p))
    o += person(c, "AMAY", 185, 1430, .8, "up", "grin", hop=j(0)) + bot(c, 895, 1455, .8, ((-190, -480), (190, -480)), "laugh", giggle=.7, hop=j(1) * .6)
    o += person(c, "ANVI", 540, 1450, .98, ((-128, -165), (185, -395)), "grin" if t < b else "wow", seed=1.3, look=(0, 0), held=glass(185, -455, .62, rot=0))
    if t < b: o += txt(540, 300, "LOOK FIRST.", 126, "#fff", sw=32, pop=back(t / .3)) + txt(540, 440, "THEN THINK!", 126, YEL, sw=32, pop=back((t - 1.1) / .3) if t > 1.1 else 0)
    else: o += found(3, t, 275) + txt(540, 440, "DID YOU FIND ALL 3?", 100, YEL, sw=30, pop=back((t - b) / .3)) + pill(540, 610, "LIKE & SUBSCRIBE!", 74, "#E62117", pop=back((t - b - .5) / .3) * (1 + .04 * math.sin(t * 9)) if t > b + .5 else 0)
    return o + series_tag(TAG, "#6A5CFF")
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7]
def sfx(i, c):
    if i == 0: return [(0, "sneak", .9), (c.en(0) - .1, "whoosh", .7), (c.st(1), "pop", 1)]
    if i == 1: return [(c.st(0) + k * .5, "tick", 1.1 if k % 2 == 0 else .5) for k in range(10)]
    if i in (2, 3): return [(.02, "whoosh", .7), (.7 if i == 2 else .6, "ding", .9)]
    if i == 4: return [(.02, "boing", .8)]
    if i == 5: return [(lerp(c.st(0), c.en(0), .55), "slideup", .6), (c.st(1), "ding", 1), (c.st(2), "slam", 1)]
    if i == 6: return [(.3, "boing", .5), (c.st(1), "pop", 1), (c.st(2), "tada", .9)]
    return [(.02, "pop", 1), (1.1, "pop", 1), (c.st(1), "ding", .8)]
