"""Scene animations for episode 4: Mo and the Bubble Hands. Each function draws one scene at time c.t (seconds)."""
import math
from rig import *

MUMC = "#7A4E26"
MUD = "#6B4423"
SX = 540  # the sink stands in the middle of every sink scene

# ---- small props for this episode ----
def sink(x=SX, y=1370, water=0.0, t=0.0):
    """Garden sink with a tap. water 0..1 is how hard the tap is running. y is the basin rim."""
    out = (f'<rect x="{x - 40}" y="{y + 60}" width="80" height="230" rx="18" fill="#DDE6EE" stroke="#9AAAB8" stroke-width="6"/>'
           f'<path d="M{x - 190} {y} Q{x} {y + 150} {x + 190} {y} Z" fill="#EEF3F7" stroke="#9AAAB8" stroke-width="7"/>'
           f'<rect x="{x - 205}" y="{y - 16}" width="410" height="30" rx="15" fill="#F7FAFC" stroke="#9AAAB8" stroke-width="6"/>'
           f'<path d="M{x + 150} {y - 16} V{y - 120} Q{x + 150} {y - 160} {x + 110} {y - 160} H{x + 60} V{y - 130}" stroke="#B8C4CF" stroke-width="26" fill="none" stroke-linecap="round"/>'
           f'<rect x="{x + 130}" y="{y - 150}" width="40" height="22" rx="8" fill="#5FB7E8"/>')
    if water > 0.02:
        w = 6 + 14 * water
        out += f'<rect x="{x + 60 - w / 2:.0f}" y="{y - 120}" width="{w:.0f}" height="125" rx="{w / 2:.0f}" fill="#7CC8F2" opacity="0.85"/>'
        for k in range(4):
            ph = (t * 2.5 + k / 4) % 1
            out += f'<circle cx="{x + 60 + (k - 1.5) * 18 * (1 + ph):.0f}" cy="{y - 10 - 30 * math.sin(ph * math.pi):.0f}" r="{6 * (1 - ph) + 2:.0f}" fill="#7CC8F2"/>'
    return out
def soap(x, y, s=1.0, press=0.0):
    """Soap pump bottle; press 0..1 pushes the top down."""
    d = 18 * press
    b = (f'<rect x="-34" y="-70" width="68" height="90" rx="16" fill="#FF9FC6" stroke="#D9558E" stroke-width="5"/>'
         f'<rect x="-22" y="-45" width="44" height="40" rx="8" fill="#fff" opacity="0.6"/>'
         f'<circle cx="0" cy="-25" r="10" fill="#FF9FC6"/>'
         f'<rect x="-8" y="{-100 + d:.0f}" width="16" height="32" fill="#9AAAB8"/>'
         f'<path d="M-16 {-104 + d:.0f} H30 V{-92 + d:.0f}" stroke="#9AAAB8" stroke-width="12" fill="none" stroke-linecap="round"/>')
    return g(x, y, s, b)
def bubble(x, y, r, op=0.9):
    return (f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.0f}" fill="#E8F6FF" fill-opacity="0.55" stroke="#8FD0F5" stroke-width="4" opacity="{op:.2f}"/>'
            f'<ellipse cx="{x - r * 0.35:.0f}" cy="{y - r * 0.4:.0f}" rx="{r * 0.28:.0f}" ry="{r * 0.15:.0f}" fill="#fff" opacity="{op:.2f}"/>')
def foam(x, y, n, t, spread=120, size=34, seed=0):
    """A cluster of n wobbling soap bubbles around (x, y)."""
    out = ""
    for k in range(n):
        a = k * 2.399 + seed
        rr = spread * math.sqrt((k + 0.5) / max(n, 1))
        out += bubble(x + rr * math.cos(a), y - abs(rr * math.sin(a)) * 0.8 + 4 * math.sin(t * 3 + k),
                      size * (0.6 + 0.4 * ((k * 7) % 5) / 4))
    return out
def floaters(t, n=8, x0=60, x1=1020, y0=1500, y1=200, seed=0):
    """Bubbles drifting up the screen."""
    out = ""
    for k in range(n):
        ph = (t * 0.12 + k / n + seed) % 1
        x = x0 + (x1 - x0) * ((k * 0.37 + seed) % 1) + 30 * math.sin(t * 2 + k)
        out += bubble(x, lerp(y0, y1, ph), 18 + (k % 3) * 10, 0.9 * math.sin(math.pi * ph))
    return out
def mud_spots(op=1.0):
    """Mud splodges on the monkey (monkey local coordinates)."""
    return (f'<g fill="{MUD}" opacity="{op:.2f}"><ellipse cx="-30" cy="60" rx="20" ry="14"/><ellipse cx="25" cy="100" rx="16" ry="12"/>'
            '<circle cx="40" cy="-140" r="10"/><ellipse cx="-50" cy="-40" rx="12" ry="9"/><circle cx="-40" cy="160" r="12"/><circle cx="45" cy="165" r="11"/></g>')
def mud_hands(arms, op=1.0):
    (lx, ly), (rx, ry) = pose(arms)
    return f'<g fill="{MUD}" opacity="{op:.2f}"><circle cx="{lx:.0f}" cy="{ly:.0f}" r="18"/><circle cx="{rx:.0f}" cy="{ry:.0f}" r="18"/></g>'
def scrub_arms(t, sp=14):
    w = math.sin(t * sp)
    return ((-25 + 22 * w, 70 - 8 * w), (25 + 22 * w, 70 + 8 * w))
def badge(x, y, num, label, pop=1.0):
    """A step-number badge with a short label."""
    if pop <= 0: return ""
    s = 0.6 + 0.4 * ease(pop) + 0.08 * math.sin(math.pi * clamp(pop * 1.2))
    b = (f'<rect x="-250" y="-70" width="500" height="140" rx="70" fill="#fff" stroke="#F2A93B" stroke-width="10"/>'
         f'<circle cx="-180" cy="0" r="56" fill="#F2A93B"/>'
         f'<text x="-180" y="22" font-family="sans-serif" font-weight="bold" font-size="66" fill="#fff" text-anchor="middle">{num}</text>'
         f'<text x="40" y="{22 if len(label) <= 6 else 16}" font-family="sans-serif" font-weight="bold" font-size="{62 if len(label) <= 6 else 44}" fill="#3A2414" text-anchor="middle">{label}</text>')
    return g(x, y, s, b)
def big_number(x, y, txt, s=1.0, col="#F2A93B"):
    return g(x, y, s, f'<circle r="120" fill="#fff" stroke="{col}" stroke-width="14"/>'
                      f'<text y="45" font-family="sans-serif" font-weight="bold" font-size="130" fill="{col}" text-anchor="middle">{txt}</text>')
def germ(x, y, s, t, col, k):
    """A tiny, friendly cartoon germ: a wobbly blob with eyes."""
    wob = 1 + 0.08 * math.sin(t * 6 + k)
    b = (f'<ellipse rx="{30 * wob:.1f}" ry="{30 / wob:.1f}" fill="{col}"/>'
         + "".join(f'<circle cx="{38 * math.cos(a):.0f}" cy="{38 * math.sin(a):.0f}" r="6" fill="{col}"/>' for a in [i * 1.05 for i in range(6)])
         + '<circle cx="-9" cy="-5" r="7" fill="#fff"/><circle cx="9" cy="-5" r="7" fill="#fff"/><circle cx="-8" cy="-4" r="3.5" fill="#000"/><circle cx="10" cy="-4" r="3.5" fill="#000"/>')
    return g(x, y, s, b, rot=10 * math.sin(t * 3 + k))
def magnifier(x, y, s, t, germs=1.0):
    out = ""
    if germs > 0:
        for k, (dx, dy, col) in enumerate([(-60, -40, "#9AD86B"), (50, -60, "#C38BE8"), (10, 50, "#F7B267"), (-50, 60, "#9AD86B"), (70, 30, "#C38BE8")]):
            out += germ(x + dx * s + 10 * math.sin(t * 2 + k), y + dy * s + 8 * math.cos(t * 3 + k), 0.9 * s * germs, t, col, k)
    return (f'<circle cx="{x}" cy="{y}" r="{170 * s:.0f}" fill="#FDF3E2" opacity="0.92"/>{out}'
            f'<circle cx="{x}" cy="{y}" r="{170 * s:.0f}" fill="none" stroke="#5B6B7A" stroke-width="{18 * s:.0f}"/>'
            f'<path d="M{x + 120 * s:.0f} {y + 120 * s:.0f} L{x + 250 * s:.0f} {y + 250 * s:.0f}" stroke="#8B5A2B" stroke-width="{40 * s:.0f}" stroke-linecap="round"/>')
def big_hand(x, y, s, t, spot):
    """A big cartoon hand; a sparkle shows where to scrub (0 back, 1 between fingers, 2 nails)."""
    b = '<path d="M-90 40 Q-100 -40 -80 -70 L-80 -190 Q-60 -215 -40 -190 L-35 -90 L-25 -230 Q-3 -255 18 -230 L20 -95 L35 -215 Q57 -238 77 -212 L72 -90 L95 -170 Q118 -188 130 -160 L110 -10 Q100 90 10 110 Q-70 110 -90 40Z" fill="#F2CFA5" stroke="#8B5A2B" stroke-width="8" stroke-linejoin="round"/>'
    b += '<path d="M-90 40 Q-140 -20 -150 -60 Q-140 -90 -110 -60 L-82 -20" fill="#F2CFA5" stroke="#8B5A2B" stroke-width="8" stroke-linejoin="round"/>'
    pts = {0: [(10, 10)], 1: [(-37, -130), (5, -150), (55, -140)], 2: [(-60, -200), (-3, -240), (56, -222), (115, -175)]}[spot]
    for k, (px, py) in enumerate(pts):
        r = 22 + 8 * math.sin(t * 8 + k)
        b += f'<path d="M{px} {py - r:.0f} L{px + r * 0.3:.0f} {py - r * 0.3:.0f} L{px + r:.0f} {py} L{px + r * 0.3:.0f} {py + r * 0.3:.0f} L{px} {py + r:.0f} L{px - r * 0.3:.0f} {py + r * 0.3:.0f} L{px - r:.0f} {py} L{px - r * 0.3:.0f} {py - r * 0.3:.0f}Z" fill="#FFE14D" stroke="#F2A93B" stroke-width="3"/>'
    return g(x, y, s, b)
def towel_rail(x, y, hang=1.0):
    out = f'<rect x="{x - 110}" y="{y - 10}" width="220" height="20" rx="10" fill="#B8C4CF"/>'
    if hang > 0:
        out += (f'<rect x="{x - 80}" y="{y}" width="160" height="{190 * hang:.0f}" rx="14" fill="#5FB7E8"/>'
                f'<rect x="{x - 80}" y="{y + 150 * hang:.0f}" width="160" height="16" fill="#fff" opacity="0.6"/>')
    return out
def banana_bowl(x, y, s=1.0):
    b = '<path d="M-90 0 Q0 110 90 0 Z" fill="#F25F5C" stroke="#B83B3B" stroke-width="6"/>'
    return banana(x - 30 * s, y - 15 * s, 0.8 * s, -20) + banana(x + 30 * s, y - 20 * s, 0.8 * s, 15) + g(x, y, s, b)
def ear_wiggle(x, y, s, t, flip=False):
    out = ""
    for side in (-1, 1):
        ex, ey = x + side * 118 * s, y - 85 * s
        for k in range(2):
            r = (22 + 16 * k) * s; a = 0.5 + 0.2 * math.sin(t * 14 + k)
            out += (f'<path d="M{ex + side * r * math.cos(a):.0f} {ey - r * math.sin(a):.0f} A{r:.0f} {r:.0f} 0 0 {1 if side > 0 else 0} '
                    f'{ex + side * r * math.cos(a):.0f} {ey + r * math.sin(a):.0f}" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round"/>')
    return out
def mum(c, x, y=1180, s=1.6, arms=None, face="smile", flip=False, look=10, walk=None):
    sp = c.op("MUM")
    return monkey(x, y, s, arms or ("wave" if sp > 0 else "down"), face, flip=flip, look=look, bow=True, c=MUMC, op=sp, walk=walk, blink=c.blink(2))

# ---- scenes ----
def s0(c):
    t = c.t
    out = background("day", t) + floaters(t, 7, seed=0.1)
    arms = scrub_arms(t)
    out += monkey(SX - 30, 1250 + bob(t, 4, 6), 1.3, arms, "grin", blink=c.blink(), look=4)
    out += sink(SX, 1380, 0.6, t) + foam(SX - 30, 1340, 9, t, 110, 30)
    out += tortoise(160, 1560, 0.65, look=6, blink=c.blink(2), headbob=bob(t, 3, 6))
    out += elephant(900, 1420 + bob(t, 4, 6), 0.85, "grin", flip=True, lift=0.5 + 0.4 * math.sin(t * 3), blink=c.blink(1))
    return out
def s1(c):
    t = c.t
    run = c.u(0.2, 2.6)
    out = background("day", t)
    # a mud puddle where Mo was playing
    out += f'<ellipse cx="230" cy="1560" rx="200" ry="45" fill="{MUD}" opacity="0.85"/><ellipse cx="200" cy="1550" rx="70" ry="12" fill="#8E6A45"/>'
    out += banana_bowl(800, 1470, 1.0) + '<rect x="680" y="1480" width="240" height="30" rx="10" fill="#C98E4F"/><rect x="750" y="1500" width="20" height="120" fill="#9A6B2E"/><rect x="850" y="1500" width="20" height="120" fill="#9A6B2E"/>'
    hungry = c.st(1) <= t < c.en(1)
    excited = c.st(2) <= t < c.en(3)
    stop = c.u(c.st(3), c.st(3) + 0.4)
    mx = lerp(200, 520, run) + (lerp(0, 60, c.u(c.st(2), c.en(2))) if excited else 0) - 80 * stop
    j = abs(math.sin(t * 9)) * 40 if c.st(2) <= t < c.en(2) else (abs(math.sin(t * 7)) * 20 if run < 1 else 0)
    arms = "up" if c.st(2) <= t < c.en(2) else ("hug" if hungry else ("wide" if stop > 0 else "down"))
    out += monkey(mx, 1260 - j, 1.3, arms, "o" if stop > 0 else ("grin" if t < c.st(1) or excited else "smile"), op=c.op("MO"),
                  look=8, blink=c.blink(), walk=t * 16 if run < 1 else None, rot=-6 * stop,
                  extra=mud_spots() + mud_hands(arms))
    if hungry:  # rumble lines
        for k in range(3):
            out += f'<path d="M{mx - 60 + 40 * k:.0f} {1360 + 6 * math.sin(t * 30 + k):.0f} q10 -10 20 0 t20 0" stroke="#fff" stroke-width="6" fill="none"/>'
    mu = c.u(c.st(3) - 1.0, c.st(3))
    out += mum(c, lerp(1300, 940, mu), 1150, 1.4, arms="wave" if t >= c.st(3) else "down", flip=True, look=-10, walk=t * 10 if 0 < mu < 1 else None)
    return out
def s2(c):
    t = c.t; mop = c.op("MO")
    arrive = c.u(0.2, c.en(0))
    splash = c.st(1) + 0.4 <= t < c.st(1) + 1.0
    show = t >= c.st(2)
    mx = lerp(-200, SX - 20, arrive)
    arms = "up" if c.st(2) <= t < c.en(2) else ("offer" if show else ("hug" if splash else "down"))
    proud = c.st(4) <= t
    out = background("day", t)
    out += tortoise(150, 1560, 0.65, "o" if c.op("TILLY") == 0 and c.st(3) <= t < c.en(3) else "smile", look=8, op=c.op("TILLY"), blink=c.blink(0.4), headbob=bob(t, 3, 5))
    out += monkey(mx, 1250 - (abs(math.sin(t * 14)) * 20 if arrive < 1 else 0), 1.3, arms, "grin" if mop == 0 else "smile", op=mop,
                  walk=t * 18 if arrive < 1 else None, blink=c.blink(), rot=6 * math.sin(t * 5) if proud else 0,
                  extra=mud_spots() + mud_hands(arms))
    out += sink(SX, 1380, 1.0 if splash else 0.0, t)
    if splash:
        for k in range(5):
            u = (t - c.st(1) - 0.4) / 0.6
            out += f'<circle cx="{SX - 30 + (k - 2) * 50 * (1 + u):.0f}" cy="{1300 - 120 * math.sin(u * math.pi):.0f}" r="12" fill="#7CC8F2"/>'
    out += elephant(900, 1430, 0.8, "grin" if proud else "smile", flip=True, lift=0.3 + (0.5 if proud else 0) * abs(math.sin(t * 4)), look=-8, blink=c.blink(1.2))
    return out
def s3(c):
    t = c.t
    zoom = c.u(c.st(1) - 0.3, c.st(1) + 0.5)
    gone = c.u(c.st(3), c.st(3) + 1.2)
    out = background("day", t)
    out += monkey(330, 1260, 1.3, "offer" if t >= c.st(1) else ("hug" if c.op("MO") > 0 else "down"), "o" if c.op("MO") == 0 and zoom > 0 else "smile",
                  op=c.op("MO"), look=8, rot=4 * math.sin(t * 2), blink=c.blink(), extra=mud_spots(1 - gone) + mud_hands("offer", 1 - gone))
    out += tortoise(700, 1560, 0.62, look=-6, flip=True, op=c.op("TILLY"), blink=c.blink(0.5), headbob=bob(t, 3, 5))
    bsp = c.op("BONGO")
    out += elephant(920, 1440, 0.75, "grin" if t >= c.st(4) else "smile", flip=True, lift=0.3 + (0.6 * abs(math.sin(t * 5)) if t >= c.st(4) else 0), op=bsp, look=-8, blink=c.blink(1))
    if zoom > 0:
        out += magnifier(lerp(560, 600, zoom), lerp(1320, 720, zoom), 0.4 + 1.0 * zoom, t, 1 - gone)
        if gone > 0: out += foam(600, 760, int(10 * min(1, gone * 2)), t, 140, 34)
    return out
def s4(c):
    t = c.t; bsp = c.op("BONGO")
    pump_u = c.u(c.st(2), c.en(2))
    presses = int(pump_u * 10) if pump_u < 1 else 10
    press = abs(math.sin(t * 9)) if 0 < pump_u < 1 else 0
    pile = min(1.0, presses / 10)
    shrink = c.u(c.st(4), c.en(4))
    out = background("day", t)
    out += badge(540, 300, 1, "WET", c.u(0.1, 0.6)) + badge(540, 470, 2, "SOAP", c.u(c.st(1), c.st(1) + 0.5))
    out += monkey(SX - 60, 1250 + bob(t, 3, 4), 1.25, scrub_arms(t, 6) if t >= c.st(1) else "hug", "o" if pile > 0.5 else "smile", look=6, blink=c.blink())
    out += sink(SX, 1380, 0.8 if t < c.st(2) else 0.2, t)
    out += soap(SX - 150, 1355, 1.0, press)
    n = int(4 + 22 * pile * (1 - 0.7 * shrink))
    out += foam(SX - 40, 1330, n, t, 80 + 230 * pile * (1 - 0.6 * shrink), 30 + 18 * pile, 0.5)
    out += elephant(870, 1430, 0.85, "grin" if bsp > 0 else "smile", flip=True, lift=0.3 + 0.25 * press, op=bsp, look=-8,
                    blink=c.blink(1.1))
    out += tortoise(150, 1560, 0.62, look=8, op=c.op("TILLY"), blink=c.blink(0.4), headbob=bob(t, 3, 5))
    return out
def s5(c):
    t = c.t
    spot = 0 if t < c.st(1) + 1.6 else (1 if t < c.st(1) + 3.0 else 2)
    out = background("day", t)
    out += badge(540, 260, 3, "SCRUB", c.u(0.1, 0.6))
    if c.st(1) <= t < c.en(1) + 0.3:
        out += big_hand(540, 700, 1.4, t, spot)
    elif t >= c.st(2):
        out += big_number(540, 640, "20", 1.0 + 0.06 * math.sin(t * 5))
    moa = c.st(3) <= t < c.en(3)
    out += monkey(SX - 40, 1250 - (abs(math.sin(t * 8)) * 25 if moa else 0), 1.25, "wide" if moa else scrub_arms(t, 10),
                  "o" if moa and c.op("MO") == 0 else "grin", op=c.op("MO"), look=6, rot=8 * math.sin(t * 6) if moa else 0, blink=c.blink())
    out += sink(SX, 1380, 0.3, t) + foam(SX - 40, 1330, 10, t, 120, 30)
    out += tortoise(150, 1560, 0.62, look=8, op=c.op("TILLY"), blink=c.blink(0.4), headbob=bob(t, 3, 5) - (12 if c.op("TILLY") > 0 else 0))
    out += elephant(880, 1430, 0.8, "smile", flip=True, lift=0.3 + 0.3 * abs(math.sin(t * 3)), look=-8, blink=c.blink(1.1))
    return out
def s6(c):
    t = c.t
    count = int(clamp((t - 0.3) / max(0.1, c.en(2) - 0.3)) * 20 * 0.999) + 1 if t >= 0.3 else 0
    if t >= c.en(2): count = 20
    wig = t >= c.st(3)
    out = background("day", t) + floaters(t, 6, seed=0.3)
    if count: out += big_number(540, 450, str(count), 1.0 + 0.1 * abs(math.sin(t * math.pi * 20 / max(1, c.en(2)))), "#4E9A47" if count == 20 else "#F2A93B")
    out += monkey(SX - 70, 1250 + bob(t, 6, 6), 1.25, scrub_arms(t, 18 if wig else 12), "grin", op=c.op("MO"), look=4, blink=c.blink(),
                  rot=3 * math.sin(t * 10) if wig else 0)
    if wig: out += ear_wiggle(SX - 70, 1250, 1.25, t)
    out += sink(SX, 1380, 0.2, t) + foam(SX - 50, 1330, 14, t, 140, 32, 1.0)
    bsp = c.op("BONGO")
    out += elephant(870, 1420 - (abs(math.sin(t * 8)) * 20 if bsp > 0 else 0), 0.85, "grin", flip=True, lift=0.4 + 0.4 * abs(math.sin(t * 4)), op=bsp, look=-8, blink=c.blink(1.3))
    out += tortoise(150, 1560, 0.62, look=8, blink=c.blink(0.4), headbob=bob(t, 4, 6))
    return out
def s7(c):
    t = c.t
    rinse = c.u(0.6, c.st(0) + 2.6)
    grab = c.u(c.st(1), c.en(1))
    tail = c.st(2) <= t < c.st(4)
    jump = abs(math.sin((t - c.st(3)) * 8)) * 60 if c.st(3) <= t < c.en(3) else 0
    dry = c.u(c.st(4), c.en(4))
    happy = t >= c.st(5)
    out = background("day", t)
    if t < c.st(1):
        out += badge(540, 300, 4, "RINSE + DRY", c.u(0.1, 0.6))
    out += towel_rail(160, 1060, 1 - dry if t >= c.st(4) else 1.0)
    musp = c.op("MUM")
    if happy:
        out += mum(c, lerp(1250, 930, c.u(c.st(5), c.st(5) + 1.0)), 1160, 1.4, flip=True, look=-10, walk=t * 10 if t < c.st(5) + 1 else None)
    out += monkey(SX - 40, 1250 - jump, 1.25, "up" if jump else ("wave" if happy else (scrub_arms(t, 8) if rinse < 1 else "offer")),
                  "o" if jump and c.op("MO") == 0 else "grin", op=c.op("MO"), look=6, blink=c.blink(),
                  extra='<path d="M50 110 C140 130 150 30 110 20" stroke="#fff" stroke-width="6" fill="none" opacity="0.5"/>' if tail else "")
    out += sink(SX, 1380, 1.0 if rinse < 1 else 0, t)
    if rinse < 1: out += foam(SX - 40, 1330, int(12 * (1 - rinse)) + 1, t, 120 * (1 - rinse) + 20, 30)
    # Bongo reaches for the towel, but finds Mo's tail
    bx = lerp(880, 700, grab) if t < c.st(4) else lerp(700, 300, dry)
    out += elephant(bx, 1430, 0.8, "o" if c.st(3) <= t < c.st(4) else "grin", flip=True, lift=0.15 + 0.3 * grab if t < c.st(4) else 0.6,
                    op=c.op("BONGO"), look=-8, blink=c.blink(1.2), walk=t * 8 if (0 < grab < 1 or 0 < dry < 1) else None)
    if tail:
        for k in range(3):
            out += f'<circle cx="{SX + 150 + 30 * math.sin(t * 12 + k):.0f}" cy="{1330 + 20 * k:.0f}" r="10" fill="#fff" opacity="0.8"/>'
    if dry > 0 and t < c.st(5) + 0.5:  # towel held in the trunk
        out += f'<rect x="{bx - 190:.0f}" y="{1260 + 10 * math.sin(t * 8):.0f}" width="120" height="150" rx="14" fill="#5FB7E8"/>'
    return out
def s8(c):
    t = c.t
    ans = t >= c.st(2)
    out = background("day", t)
    if not ans:
        out += big_number(540, 520, "?", 1.0 + 0.1 * math.sin(t * 6), "#E24D8A")
        if c.st(1) <= t: out += "".join(f'<circle cx="{420 + 120 * k}" cy="760" r="{14 + 8 * abs(math.sin(t * 4 + k)):.0f}" fill="#fff"/>' for k in range(3))
    else:
        out += big_number(540, 520, "20", 1.0 + 0.2 * c.u(c.st(2), c.st(2) + 0.4) - 0.2 * c.u(c.st(2) + 0.4, c.st(2) + 0.8), "#4E9A47")
        out += floaters(t, 8, seed=0.6)
    think = c.st(1) <= t < c.st(2)
    out += monkey(540, 1250 - (abs(math.sin(t * 8)) * 30 if ans else 0), 1.3, "up" if ans else ("hug" if think else "wave"), "grin", op=c.op("MO"),
                  look=6 * math.sin(t * 2), rot=8 * math.sin(t * 3) if think else 0, blink=c.blink())
    out += tortoise(150, 1560, 0.62, look=8, blink=c.blink(0.4), headbob=bob(t, 3, 6))
    out += elephant(880, 1430 - (abs(math.sin(t * 7)) * 30 if ans else 0), 0.8, "grin" if ans else "o", flip=True, lift=0.3 + (0.5 if ans else 0.1), look=-8, blink=c.blink(1))
    return out
def s9(c):
    t = c.t; j = abs(math.sin(t * 4)) * 25
    wave = ((-95, 110), (130 + 30 * math.sin(t * 8), -100))
    return background("day", t) + floaters(t, 8, y0=1700, y1=800, seed=0.2) + \
        tortoise(150, 1660, 0.7, look=6, blink=c.blink(), headbob=bob(t, 4, 6)) + \
        monkey(470, 1250 - j, 1.2, wave, "grin", blink=c.blink(0.7)) + \
        elephant(860, 1420 - j * 0.7, 0.9, "grin", flip=True, lift=0.6 + 0.4 * math.sin(t * 3), blink=c.blink(1.5))
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9]
