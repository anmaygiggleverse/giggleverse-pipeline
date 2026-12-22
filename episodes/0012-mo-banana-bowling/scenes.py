"""Scene animations for episode 12: Mo and the Banana Bowling. Each function draws one scene at time c.t (seconds)."""
import math
from rig import *

# ---- shared helpers (from earlier episodes) ----
MUMC = "#7A4E26"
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
    w = 70 + 46 * len(txt)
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
def tick(x, y, s=1.0, col="#4E9A47"):
    return g(x, y, s, f'<circle r="44" fill="#fff" stroke="{col}" stroke-width="8"/><path d="M-20 2 L-4 18 L22 -14" stroke="{col}" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
def heart(x, y, s=1.0, col="#FF6FA8"):
    return g(x, y, s, f'<path d="M0 30 C-60 -10 -40 -60 0 -30 C40 -60 60 -10 0 30 Z" fill="{col}"/>')
def keys(t, pts):
    """Piecewise eased path through (time, value) points."""
    if t <= pts[0][0]: return pts[0][1]
    for (t0, v0), (t1, v1) in zip(pts, pts[1:]):
        if t < t1: return lerp(v0, v1, ease((t - t0) / max(1e-3, t1 - t0)))
    return pts[-1][1]
def note(x, y, s=1.0, col="#E24D8A"):
    return g(x, y, s, f'<ellipse cx="0" cy="0" rx="18" ry="13" fill="{col}" transform="rotate(-20)"/><path d="M16 -4 V-60 L40 -48" stroke="{col}" stroke-width="7" fill="none" stroke-linecap="round"/>')

# ---- new props for this episode ----
SPOTS = [(790, 1455), (870, 1455), (950, 1455), (830, 1500), (910, 1500), (870, 1545)]   # back row first
MOY, BY, TY = 1365, 1400, 1510   # characters standing at the bowling lane
BALL = 1510
def skittle(x, y, s=1.0, fall=0.0, side=1, happy=True):
    """A banana-yellow bowling skittle with a face, standing on (x, y). fall 0..1 tips it over."""
    b = ('<path d="M-30 0 Q-46 -60 -20 -95 Q-28 -140 0 -145 Q28 -140 20 -95 Q46 -60 30 0 Z" fill="#FFD93B" stroke="#C9A21A" stroke-width="5" stroke-linejoin="round"/>'
         '<path d="M-19 -136 Q0 -160 19 -136 Q0 -126 -19 -136 Z" fill="#6B4A1E"/>'
         '<path d="M-37 -48 H37" stroke="#F25F5C" stroke-width="12"/>'
         '<circle cx="-9" cy="-104" r="4" fill="#3A2414"/><circle cx="9" cy="-104" r="4" fill="#3A2414"/>')
    b += '<path d="M-8 -90 Q0 -80 8 -90" stroke="#3A2414" stroke-width="4" fill="none" stroke-linecap="round"/>' if happy and fall < 0.3 else '<circle cx="0" cy="-86" r="5" fill="#3A2414"/>'
    return g(x + 14 * side * fall, y - 22 * fall, s, b, rot=84 * side * fall)
def skittles(t, down=(), t0=1e9, gap=0.09, s=0.8):
    """Six skittles. Those listed in down fall one after another from time t0."""
    out = ""
    for k, (x, y) in enumerate(SPOTS):
        f = 0.0
        if k in down:
            p = clamp((t - t0 - gap * list(down).index(k)) / 0.35)
            f = p * p
        out += skittle(x, y, s, f, 1 if k % 2 else -1)
    return out
def ball(x, y=BALL, rot=0.0, s=1.0):
    b = ('<circle r="42" fill="#4FA3E0" stroke="#2E6E9E" stroke-width="6"/><path d="M-38 -12 Q0 14 38 -12" stroke="#fff" stroke-width="11" fill="none"/>'
         '<circle cx="-12" cy="-22" r="7" fill="#fff" opacity="0.6"/>')
    return g(x, y, s, b, rot=rot)
def roll(x0, x1, u, y=BALL):
    x = lerp(x0, x1, u)
    return ball(x, y, (x - x0) * 1.4)
def field(t, lane=True):
    out = background("day", t) + tree(120, 1260, 0.95, bunch=True, sway=3 * math.sin(t * 1.5))
    if lane:
        out += '<path d="M60 1420 H1040 L1075 1580 H10 Z" fill="#E9C58F" stroke="#C99A6B" stroke-width="8" stroke-linejoin="round"/>'
        out += '<path d="M45 1472 H1052 M30 1524 H1063" stroke="#D8AE74" stroke-width="5"/>'
    return out
def grumpy(op=0.0, puff=0.0):
    """Drawn over Mo's face: cross eyebrows, a frown (when he isn't talking) and puffed-up cheeks."""
    out = f'<path d="M-46 -130 L-12 -116 M46 -130 L12 -116" stroke="{DARK}" stroke-width="8" stroke-linecap="round"/>'
    if op <= 0.12:
        out += f'<ellipse cx="0" cy="-45" rx="34" ry="17" fill="{LIGHT}"/><path d="M-18 -38 Q0 -56 18 -38" stroke="{DARK}" stroke-width="6" fill="none" stroke-linecap="round"/>'
    if puff > 0:
        out += "".join(f'<circle cx="{x}" cy="-52" r="{10 + 20 * puff:.1f}" fill="#F4A6A6" stroke="#E08A8A" stroke-width="3"/>' for x in (-50, 50))
    return out
def sorry_brows():
    return f'<path d="M-44 -120 L-14 -132 M44 -120 L14 -132" stroke="{DARK}" stroke-width="7" stroke-linecap="round"/>'
def sad_elephant(c, x, y, s, u, flip=True, look=-6):
    """Bongo with his ears drooping (u 0..1), trunk down and a small frown."""
    b = elephant(0, 0, 1, "smile", lift=0.25 * (1 - u), look=look, op=c.op("BONGO"), blink=c.blink(1.1))
    b = b.replace('cx="-40" cy="-40" rx="70" ry="85"', f'cx="-46" cy="{-40 + 55 * u:.0f}" rx="{70 - 12 * u:.0f}" ry="{85 + 10 * u:.0f}"')
    b = b.replace('cx="-40" cy="-40" rx="45" ry="60"', f'cx="-46" cy="{-40 + 55 * u:.0f}" rx="{45 - 8 * u:.0f}" ry="{60 + 10 * u:.0f}"')
    if u > 0.5:
        b += '<ellipse cx="26" cy="-17" rx="24" ry="14" fill="#A3AEBB"/><path d="M12 -12 Q26 -26 40 -12" stroke="#3A2414" stroke-width="6" fill="none" stroke-linecap="round"/>'
        b += '<path d="M12 -102 L36 -112 M88 -102 L64 -112" stroke="#3A2414" stroke-width="6" stroke-linecap="round"/>'
    return g(x, y, s, b, flip)
def thought(x, y, s, body, tail=-1):
    b = ('<g fill="#fff" stroke="#BFD6E8" stroke-width="10"><circle cx="-130" cy="0" r="85"/><circle cx="130" cy="0" r="85"/><circle cx="-60" cy="-80" r="95"/><circle cx="65" cy="-80" r="95"/><circle cx="-55" cy="70" r="95"/><circle cx="60" cy="70" r="95"/>'
         f'<circle cx="{120 * tail}" cy="205" r="28"/><circle cx="{165 * tail}" cy="265" r="16"/></g><ellipse rx="185" ry="135" fill="#fff"/>')
    return g(x, y, s, b + body)
def volcano(t, power=1.0):
    """A cartoon volcano with a grumpy (or sleepy) face; power 1 bubbles over, 0 is calm."""
    b = ""
    if power > 0.1:
        for k in range(6):
            ph = (t * 1.1 + k / 6) % 1
            b += f'<circle cx="{(k - 2.5) * 34 * ph:.0f}" cy="{-60 - 90 * math.sin(math.pi * ph) * power:.0f}" r="{12 * power:.1f}" fill="#F2A93B"/>'
    else:
        b += "".join(f'<circle cx="{8 * math.sin(t * 2 + k):.0f}" cy="{-75 - 22 * k}" r="{8 + 4 * k}" fill="#C9D3DC" opacity="0.7"/>' for k in range(3))
    b += '<path d="M-110 90 L-40 -55 H40 L110 90 Z" fill="#A5714A" stroke="#7A5230" stroke-width="6" stroke-linejoin="round"/>'
    b += f'<path d="M-42 -55 H42 L48 {-40 + 40 * power:.0f} Q34 {-20 + 40 * power:.0f} 22 -28 Q8 {-10 + 40 * power:.0f} -8 -26 Q-30 {-15 + 35 * power:.0f} -48 -40 Z" fill="#E24D4D"/>'
    if power > 0.1:
        b += '<path d="M-38 18 L-12 28 M38 18 L12 28" stroke="#3A2414" stroke-width="7" stroke-linecap="round"/><circle cx="-22" cy="38" r="7" fill="#3A2414"/><circle cx="22" cy="38" r="7" fill="#3A2414"/><path d="M-18 68 Q0 52 18 68" stroke="#3A2414" stroke-width="6" fill="none" stroke-linecap="round"/>'
    else:
        b += '<path d="M-32 36 Q-22 44 -12 36 M12 36 Q22 44 32 36 M-18 56 Q0 72 18 56" stroke="#3A2414" stroke-width="6" fill="none" stroke-linecap="round"/>'
    return b
def sock(x, y, s=1.0, rot=0):
    b = ('<path d="M-40 -90 H30 V10 Q34 30 70 40 Q100 52 88 78 Q78 92 40 88 L-10 78 Q-40 68 -40 30 Z" fill="#FF6FA8" stroke="#C94B80" stroke-width="6" stroke-linejoin="round"/>'
         '<path d="M-40 -60 H30 M-40 -25 H30 M-40 10 H30" stroke="#fff" stroke-width="12"/><rect x="-46" y="-104" width="82" height="28" rx="12" fill="#FFD93B" stroke="#E0A800" stroke-width="5"/>')
    return g(x, y, s, b, rot=rot)
def cross_out(x, y, s=1.0):
    return g(x, y, s, '<path d="M-100 -100 L100 100 M100 -100 L-100 100" stroke="#E24D4D" stroke-width="20" stroke-linecap="round"/>')
def cup_trophy(x, y, s=1.0, rot=0):
    b = ('<path d="M-60 -70 Q-120 -70 -100 -20 Q-90 10 -45 10 M60 -70 Q120 -70 100 -20 Q90 10 45 10" stroke="#E0A800" stroke-width="14" fill="none"/>'
         '<path d="M-65 -90 H65 Q65 20 0 35 Q-65 20 -65 -90 Z" fill="#FFD93B" stroke="#E0A800" stroke-width="6"/><rect x="-12" y="30" width="24" height="36" fill="#E0A800"/><rect x="-50" y="62" width="100" height="26" rx="8" fill="#9C6B3C"/>')
    return g(x, y, s, b, rot=rot) + star(x, y - 38 * s, 0.7 * s, "#fff")
def crown(s=1.0):
    return g(0, -150, s, '<path d="M-60 20 L-66 -46 L-30 -14 L0 -62 L30 -14 L66 -46 L60 20 Z" fill="#FFD93B" stroke="#E0A800" stroke-width="6" stroke-linejoin="round"/><circle cy="0" r="9" fill="#E24D4D"/>')
def score(x, y, a, b, pop=1.0):
    """A scoreboard: Mo's skittles against Bongo's."""
    if pop <= 0: return ""
    T = lambda px, py, s_, txt, col: f'<text x="{px}" y="{py}" font-family="sans-serif" font-weight="bold" font-size="{s_}" fill="{col}" text-anchor="middle">{txt}</text>'
    return g(x, y, pop, '<rect x="-300" y="-120" width="600" height="240" rx="36" fill="#3C7D37" stroke="#9C6B3C" stroke-width="16"/><path d="M0 -100 V100" stroke="#fff" stroke-width="6"/>'
             + T(-150, -44, 54, "MO", "#FFF5D6") + T(150, -44, 54, "BONGO", "#FFF5D6") + T(-150, 82, 120, a, "#FFD93B") + T(150, 82, 120, b, "#FFD93B"))
def wind(x, y, t, n=5):
    out = ""
    for k in range(n):
        ph = (t * 1.6 + k / n) % 1
        out += f'<path d="M{x + 260 * ph:.0f} {y + 34 * (k - n // 2)} q40 -22 80 0 t80 0" stroke="#fff" stroke-width="10" fill="none" stroke-linecap="round" opacity="{math.sin(math.pi * ph):.2f}"/>'
    return out
def breath(x, y, t0, t1, t2, t):
    """A balloon that grows while the word IN shows, then shrinks on OUT."""
    if t < t0: return ""
    inn = t < t1
    u = ease((t - t0) / (t1 - t0)) if inn else 1 - ease((t - t1) / (t2 - t1))
    r = 90 + 85 * u
    col = "#4FA3E0" if inn else "#4E9A47"
    return (f'<circle cx="{x}" cy="{y}" r="{r + 26:.0f}" fill="{col}" opacity="0.25"/><circle cx="{x}" cy="{y}" r="{r:.0f}" fill="#fff" stroke="{col}" stroke-width="12"/>'
            f'<text x="{x}" y="{y + 24}" font-family="sans-serif" font-weight="bold" font-size="68" fill="{col}" text-anchor="middle">{"IN" if inn else "OUT"}</text>')
def log(x, y):
    return (f'<rect x="{x - 170}" y="{y}" width="340" height="90" rx="45" fill="#9C6B3C" stroke="#7A5230" stroke-width="6"/><ellipse cx="{x + 135}" cy="{y + 45}" rx="28" ry="38" fill="#E9C58F" stroke="#7A5230" stroke-width="6"/>'
            f'<path d="M{x - 120} {y + 30} h130 M{x - 90} {y + 58} h150" stroke="#7A5230" stroke-width="5" stroke-linecap="round"/>')
def tilly(c, x, y, s=0.5, flip=False, **k):
    return tortoise(x, y, s, flip=flip, look=k.pop("look", 7), op=c.op("TILLY"), blink=c.blink(0.4), headbob=bob(c.t, k.pop("f", 3), 6), **k)

# ---- scenes ----
def s0(c):
    t = c.t
    out = field(t) + skittles(t)
    out += monkey(300, 1330 - abs(math.sin(t * 3)) * 15, 1.0, "wave", "grin", look=8, blink=c.blink())
    out += elephant(600, 1230, 0.7, "grin", flip=True, lift=0.5 + 0.2 * math.sin(t * 3), look=-8, blink=c.blink(1))
    out += tortoise(560, 1530, 0.45, look=6, blink=c.blink(2), headbob=bob(t, 3, 6))
    return out + ball(120, 1530, 60 * math.sin(t * 2))
def s1(c):
    t = c.t
    out = field(t)
    # skittles: Mo knocks down three, they are stood up again, then Bongo gets all six
    hit1, hit2 = c.st(1) + 1.3, c.st(3)
    reset = c.st(2) - 0.1
    out += skittles(t, (5, 3, 4), hit1) if t < reset else skittles(t, (5, 3, 4, 0, 1, 2), hit2)
    out += tilly(c, 560, 1330, 0.4)
    bongo_up = c.u(reset, reset + 0.8)
    # Mo bowls first, then steps back up the lane
    mx, my, ms = lerp(210, 160, bongo_up), lerp(MOY, 1180, bongo_up), lerp(0.95, 0.75, bongo_up)
    cross = t >= c.st(5) - 0.1
    if t < c.st(1): arms = "wide" if t < 1.5 else ((-95, 110), (120, 100))
    elif t < c.st(1) + 0.4: arms = pose(((-95, 110), (-130, 90)), ((-95, 110), (150, 20)), c.u(c.st(1), c.st(1) + 0.4))
    elif t < reset: arms = "up"
    else: arms = "hug" if cross else "down"
    # Bongo turns his back to the ball and nudges it
    bx, by, bs = lerp(370, 260, bongo_up), lerp(1190, BY, bongo_up), lerp(0.55, 0.75, bongo_up)
    kick = c.st(2) + 2.3
    nud = 60 * math.sin(math.pi * clamp((t - kick + 0.3) / 0.6))
    wig = 14 * math.sin(t * 14) if reset + 0.8 < t < kick - 0.3 else 0
    party = c.st(4) <= t < c.en(4) + 0.2
    bongo = elephant(bx + nud + wig, by - (abs(math.sin(t * 7)) * 35 if party else 0), bs, "grin", flip=True, lift=0.9 if party else 0.4 + 0.15 * math.sin(t * 3),
                     look=-6, op=c.op("BONGO"), blink=c.blink(1.1), walk=t * 10 if 0 < bongo_up < 1 else None)
    stomp = abs(math.sin(t * 9)) * 14 if cross else 0
    mo = monkey(mx, my - stomp, ms, arms, "o" if hit2 <= t < c.st(5) else "grin", op=c.op("MO"), look=8, blink=c.blink(),
                walk=t * 10 if 0 < bongo_up < 1 else None, extra=grumpy(c.op("MO"), 0.4) if cross else "")
    out += mo + bongo if bongo_up > 0.5 else bongo + mo
    # the ball
    if t < c.st(1) + 0.3: out += ball(lerp(330, 340, 0.5 + 0.5 * math.sin(t * 3)))
    elif t < reset: out += roll(340, 1180, clamp((t - c.st(1) - 0.3) / 1.5))
    elif t < kick: out += ball(445)
    else: out += roll(445, 1180, clamp((t - kick) / (hit2 - kick) * 0.52))
    if hit1 <= t < reset: out += word(700, 1090, "3 DOWN!", 0.65 * c.u(hit1 + 0.2, hit1 + 0.5), "#4FA3E0", -4)
    if hit2 <= t < c.st(5):
        p = c.u(hit2 + 0.4, hit2 + 0.8)
        out += g(720, 780, 0.8 * p, burst(0, 0, 0.9)) + g(720, 780, p, label(0, 10, "ALL 6!", 100, "#E24D4D"))
    if party: out += confetti(t, 14)
    if cross: out += word(330, 930, "HMPH!", 0.7 * c.u(c.st(5), c.st(5) + 0.25), "#E24D4D", -6)
    return out
def s2(c):
    t = c.t
    out = field(t, lane=False) + log(300, 1500)
    puff = c.u(1.2, c.en(0)) if t < c.st(1) else 0.25
    settled = t >= c.st(4)
    sit = c.u(0.1, 1.0)
    arms = "wide" if c.st(4) <= t < c.en(4) else "hug"
    out += monkey(300, lerp(1290, 1355, sit) + bob(t, 2, 3), 1.05, arms, "smile", op=c.op("MO"), look=8, blink=c.blink(), rot=2 * math.sin(t * 2),
                  extra="" if settled else grumpy(c.op("MO"), puff))
    arrive = c.u(0.6, c.st(1) + 1.2)
    out += tilly(c, lerp(1300, 760, arrive), 1500, 0.75, flip=True, walk=t * 8 if arrive < 1 else None)
    if c.st(1) <= t < c.st(2):
        p = c.u(c.st(1), c.st(1) + 0.4)
        out += thought(620, 760, 1.15 * p, volcano(t, 1.0))
    if c.st(2) <= t < c.st(3):
        p = c.u(c.st(2), c.st(2) + 0.4)
        out += word(540, 640, "IT'S OKAY", 0.8 * p, "#4E9A47") + "".join(heart(540 + 330 * math.cos(t * 1.4 + k * 1.57), 640 + 150 * math.sin(t * 1.4 + k * 1.57), 0.7 * p) for k in range(4))
    if c.st(3) <= t < c.st(4):
        p = c.u(c.st(3), c.st(3) + 0.4)
        out += word(540, 640, "A GOOD SPORT", 0.85 * p + 0.02 * math.sin(t * 5), "#4FA3E0") + sparkles(540, 640, t, 8, 400)
    if c.st(4) <= t < c.st(5) + 0.9:
        p = c.u(c.st(4) + 0.6, c.st(4) + 1.0)
        out += thought(620, 760, 1.15 * p, sock(-10, 10, 1.0, 8 * math.sin(t * 4)))
        q = c.u(c.st(5), c.st(5) + 0.3)
        if q > 0: out += cross_out(610, 765, 1.3 * q)
    if t >= c.st(5) + 0.9:
        p = c.u(c.st(5) + 0.9, c.st(5) + 1.3)
        out += word(540, 480, "PLAY KINDLY", 0.8 * p, "#4E9A47")
        q = c.u(c.st(5) + 1.7, c.st(5) + 2.0)
        out += g(320, 760, q, cup_trophy(0, 0, 0.9)) + g(320, 920, q, label(0, 0, "WIN", 64)) + g(760, 760, q, heart(0, 20, 2.0)) + g(760, 920, q, label(0, 0, "LOSE", 64)) + g(540, 800, q, label(0, 0, "or", 56))
    return out
def s3(c):
    t = c.t
    step2 = t >= c.st(4)
    out = field(t)
    if not step2: out += badge(540, 240, 1, "SLOW BREATH", c.u(0.1, 0.6))
    else: out += badge(540, 240, 2, "GOOD GAME!", c.u(c.st(4), c.st(4) + 0.5))
    blow = c.st(2) + 1.6
    out += skittles(t, (3, 0, 5, 4, 1, 2), blow + 0.4, 0.13)
    if t < c.st(1): out += breath(560, 720, 1.4, 2.8, 4.2, t)
    # Mo breathes: he swells gently on the way in
    b1 = 0.0
    if t < c.st(1): b1 = math.sin(math.pi * clamp((t - 1.4) / 2.8))
    elif t < c.st(2): b1 = math.sin(math.pi * clamp((t - c.st(1)) / 1.9))
    calm = t >= c.st(1) + 1.9
    if c.st(1) <= t < c.st(2):
        out += thought(600, 760, 1.05, volcano(t, 1 - c.u(c.st(1) + 0.6, c.st(1) + 2.0)))
    # Bongo steps up for his big breath, then turns to Mo
    face = t >= c.st(3) - 0.05
    puff = math.sin(math.pi / 2 * c.u(c.st(2), blow)) if c.st(2) <= t < blow else 0
    blowing = blow <= t < c.st(3) - 0.1
    out += elephant(510 - 30 * puff, 1350, 0.72 + 0.07 * puff, "o" if blowing or (t >= c.st(3) and t < c.st(4)) else "smile", flip=face,
                    lift=0.75 if blowing else (0.55 if step2 else 0.35 + 0.1 * math.sin(t * 3)), look=8 if not face else 0, op=c.op("BONGO"), blink=c.blink(1.1))
    if blowing:
        out += wind(650, 1330, t) + word(760, 1000, "WHOOSH!", 0.7 * c.u(blow, blow + 0.3), "#4FA3E0", -6)
    if c.st(3) <= t < c.st(4):
        out += big_q(760, 960, "?", 0.8 * c.u(c.st(3), c.st(3) + 0.3) + 0.04 * math.sin(t * 6))
    talk = t >= c.st(5)
    arms = "offer" if talk else ("hug" if not calm else "down")
    out += monkey(185, MOY - 12 * b1, 0.92 + 0.06 * b1, arms, "grin" if talk else "smile", op=c.op("MO"), look=8, blink=c.blink() or b1 > 0.6,
                  extra=grumpy(0) if t < 1.2 else "")
    if talk:
        out += word(420, 860, "GOOD GAME!", 0.8 * c.u(c.st(5), c.st(5) + 0.3), "#4E9A47", -3) + sparkles(420, 860, t, 8, 340)
    if t >= c.st(6):
        out += "".join(heart(330 + 60 * math.sin(t * 2 + k), 1130 - 90 * ((t * 0.6 + k / 3) % 1), 0.7) for k in range(3))
    return out + tilly(c, 660, 1540, 0.42, flip=True)
def s4(c):
    t = c.t
    cut = c.st(2) - 0.1
    if t < cut:
        out = field(t)
        hit = c.st(0) + 1.7
        out += skittles(t, (5, 3, 4, 0, 1, 2), hit)
        out += elephant(560, 1210, 0.6, "smile", flip=True, lift=0.4 + 0.1 * math.sin(t * 3), look=-6, blink=c.blink(1.1))
        go = c.st(0) + 0.5
        brag = t >= c.st(1)
        arms = pose(((-95, 110), (-130, 90)), ((-95, 110), (150, 20)), c.u(go - 0.3, go + 0.1)) if t < hit else "up"
        out += monkey(230, MOY - (abs(math.sin(t * 7)) * 45 if t >= hit else 0), 0.95, arms, "grin", op=c.op("MO"), look=8, blink=c.blink(), rot=5 * math.sin(t * 6) if brag else 0,
                      extra=crown(c.u(c.st(1) + 0.5, c.st(1) + 0.8)) if brag else "")
        out += ball(340) if t < go else roll(340, 1180, clamp((t - go) / 1.9))
        if t >= hit: out += score(560, 640, 6, 2, 1.1 * c.u(hit + 0.3, hit + 0.7))
        return out
    out = field(t, lane=False)
    kind = t >= c.st(6)
    droop = c.u(c.st(2), c.en(2)) * (1 - c.u(c.st(6) + 0.8, c.st(6) + 1.4))
    if t >= c.st(5): out += badge(540, 240, 3, "BE KIND", c.u(c.st(5), c.st(5) + 0.5))
    out += mum(c, lerp(1260, 900, c.u(cut + 0.6, c.st(3) + 0.3)), 1290, 1.0, flip=True, walk=t * 10 if t < c.st(3) + 0.3 else None)
    realise = c.st(3) <= t < c.st(6)
    out += monkey(210, 1330, 1.05, "offer" if kind else ("hug" if t >= c.st(4) else "down"), "grin" if kind else ("o" if c.st(2) <= t < c.st(4) else "smile"), op=c.op("MO"), look=8, blink=c.blink(),
                  rot=0 if kind else 2 * math.sin(t * 2), extra=(sorry_brows() if realise or kind and t < c.st(6) + 0.9 else ""))
    happy = t >= c.st(6) + 1.4
    out += sad_elephant(c, 560, 1430 - (abs(math.sin(t * 6)) * 24 if happy else 0), 0.75, droop) if not happy else \
        elephant(560, 1430 - abs(math.sin(t * 6)) * 24, 0.75, "grin", flip=True, lift=0.5 + 0.2 * math.sin(t * 4), look=-6, blink=c.blink(1.1))
    if c.st(3) <= t < c.st(5): out += thought(560, 800, 0.85 * c.u(c.st(3), c.st(3) + 0.4), heart(0, 20, 1.8, "#8FB4DE") + '<path d="M-22 26 Q0 6 22 26" stroke="#3A2414" stroke-width="7" fill="none" stroke-linecap="round"/><circle cx="-22" cy="-8" r="7" fill="#3A2414"/><circle cx="22" cy="-8" r="7" fill="#3A2414"/>')
    if c.st(5) <= t < c.st(6):
        d = c.en(5) - c.st(5)
        p1, p2, p3 = (c.u(c.st(5) + d * f, c.st(5) + d * f + 0.3) for f in (0.3, 0.55, 0.78))
        out += f'<rect x="50" y="490" width="980" height="370" rx="40" fill="#fff" opacity="{0.9 * p1:.2f}" stroke="#BFD6E8" stroke-width="6"/>'
        out += g(210, 640, p1, cup_trophy(0, 0, 0.85)) + g(210, 805, p1, label(0, 0, "BE HAPPY", 42))
        out += g(540, 650, p2, crown(1.2).replace("translate(0.0,-150.0)", "translate(0,10)")) + (cross_out(540, 645, 0.95 * p2) if p2 > 0 else "") + g(540, 805, p2, label(0, 0, "NO BRAGGING", 42))
        out += g(870, 640, p3, heart(0, 20, 1.8)) + g(870, 805, p3, label(0, 0, "KIND WORDS", 42))
    if kind:
        out += word(540, 760, "BRILLIANT!", 0.8 * c.u(c.st(6) + 1.6, c.st(6) + 1.9), "#4E9A47", -3)
        if happy: out += "".join(heart(560 + 170 * math.cos(t * 2 + k * 2.1), 1130 + 50 * math.sin(t * 2 + k * 2.1), 0.7) for k in range(3))
    return out
def s5(c):
    t = c.t
    out = field(t)
    if t >= c.st(1): out += badge(540, 240, 4, "CHEER!", c.u(c.st(1), c.st(1) + 0.5))
    tip = c.st(5)
    # one wobble, then one little skittle falls
    wob = 0.12 * math.sin(t * 16) if tip - 0.5 <= t < tip else 0
    for k, (x, y) in enumerate(SPOTS):
        f = (wob if t < tip else clamp((t - tip) / 0.9) ** 2) if k == 5 else 0
        out += skittle(x, y, 0.8, f, 1)
    cheer = c.st(2) <= t < c.en(2) or t >= c.st(6)
    j = abs(math.sin(t * 7)) * 40 if cheer else 0
    out += monkey(230, 1140 - j, 0.8, "up" if cheer else "down", "grin", op=c.op("MO"), look=8, blink=c.blink())
    nap = c.st(4) <= t < tip
    out += elephant(560, 1190 - (j if t >= c.st(6) else 0), 0.62, "o" if nap and c.op("BONGO") == 0 else "smile", lift=0.1 if nap else (0.9 if t >= c.st(6) else 0.4 + 0.1 * math.sin(t * 3)), look=8, op=c.op("BONGO"),
                    blink=c.blink(1.1) or (nap and t > c.st(4) + 1.3))
    if nap: out += "".join(label(680 + 45 * k, 1060 - 60 * k + 8 * math.sin(t * 3 + k), "Z", 50 + 14 * k, "#4FA3E0") for k in range(int(clamp((t - c.st(4)) / 1.4) * 3)))
    push = c.st(2)
    out += tilly(c, 190 + 35 * math.sin(math.pi * clamp((t - push + 0.3) / 0.8)), TY, 0.62, look=9, f=5 if t >= c.st(6) else 3)
    # the slowest ball in the world
    u = clamp((t - push) / (tip - push))
    out += roll(385, 800, u)
    if c.st(3) <= t < c.st(4): out += word(560, 820, "S L O W", 0.8 * c.u(c.st(3), c.st(3) + 0.3), "#8C97A5")
    if c.st(2) <= t < c.st(3): out += word(400, 820, "GO TILLY!", 0.8 * c.u(c.st(2), c.st(2) + 0.3), "#E24D8A", -4)
    if tip <= t < c.st(6): out += word(860, 1230, "TIP!", 0.7 * c.u(tip, tip + 0.2), "#F2A93B", 5)
    if t >= c.st(6): out += confetti(t, 18) + word(540, 760, "HOORAY!", 0.95 * c.u(c.st(6), c.st(6) + 0.3), "#E24D4D", -4)
    return out
def s6(c):
    t = c.t
    out = field(t)
    end = t >= c.st(3)
    for k, (x, y) in enumerate(SPOTS):   # the skittles stand up again one by one
        up = c.u(c.st(3) + 0.8 + 0.25 * k, c.st(3) + 1.2 + 0.25 * k) if end else 0
        out += skittle(x, y, 0.8, 1 - up, 1 if k % 2 else -1)
    j = abs(math.sin(t * 5)) * 18 if end else 0
    wobble = 7 * math.sin(t * 6) if t < c.en(0) else 0
    out += monkey(190, MOY - j, 0.95, ("wide" if t < c.en(0) else "up" if end else "down"), "grin", op=c.op("MO"), look=8, blink=c.blink(), rot=wobble)
    ask = c.st(2) <= t < c.st(3)
    out += elephant(540 + (24 * math.sin(t * 12) if ask else 0), 1310 - j, 0.75, "grin", flip=ask or t >= c.st(2), lift=0.6 if ask else 0.4 + 0.15 * math.sin(t * 3), look=0, op=c.op("BONGO"), blink=c.blink(1.1))
    out += tilly(c, 480, 1540, 0.45, f=5 if end else 3)
    if c.st(1) <= t < c.st(2):
        p = c.u(c.st(1) + 1.0, c.st(1) + 1.4)
        out += word(540, 700, "PLAY TOGETHER", 0.8 * p, "#FF6FA8") + "".join(heart(540 + 400 * math.cos(t * 1.4 + k * 1.05), 700 + 170 * math.sin(t * 1.4 + k * 1.05), 0.7 * p) for k in range(6))
    if ask: out += word(600, 860, "BOTTOM BOWLING!", 0.7 * c.u(c.st(2), c.st(2) + 0.3), "#F2A93B", 4)
    return out + (confetti(t, 14, 0.2) if end else "")
def s7(c):
    t = c.t
    ans = t >= c.st(2)
    out = field(t, lane=False)
    if not ans:
        p = c.u(1.2, 1.6)
        out += cup_trophy(300, 640 + bob(t, 3, 8), 1.1 * p) + big_q(700, 620, "?", 1.0 + 0.1 * math.sin(t * 6))
        if c.st(1) <= t:
            out += "".join(f'<circle cx="{420 + 120 * k}" cy="960" r="{14 + 8 * abs(math.sin(t * 4 + k)):.0f}" fill="#fff" stroke="#BFD6E8" stroke-width="4"/>' for k in range(3))
    else:
        pop = c.u(c.st(2), c.st(2) + 0.3); pop2 = c.u(c.st(2) + 1.4, c.st(2) + 1.7)
        out += word(540, 500, "SLOW BREATH", 0.85 * pop, "#4FA3E0") + word(540, 720, "GOOD GAME!", 0.95 * pop2, "#4E9A47") + confetti(t, 14, 0.3)
    think = c.st(1) <= t < c.st(2)
    out += elephant(560, 1370 - (abs(math.sin(t * 7)) * 30 if ans else 0), 0.85, "grin" if ans or c.op("BONGO") else "o", lift=0.3 + (0.5 if ans else 0.15 * math.sin(t * 3)),
                    look=6 * math.sin(t * 2) if think else 0, op=c.op("BONGO"), blink=c.blink(1))
    out += tilly(c, 170, 1530, 0.55)
    return out + monkey(920, 1360, 0.85, "up" if ans else "hug", "grin", flip=True, look=-6, blink=c.blink(), rot=6 * math.sin(t * 3) if think else 0)
def s8(c):
    t = c.t; j = abs(math.sin(t * 4)) * 25
    wave = ((-95, 110), (130 + 30 * math.sin(t * 8), -100))
    return field(t, lane=False) + confetti(t, 16) + \
        tortoise(150, 1540, 0.65, look=6, blink=c.blink(), headbob=bob(t, 4, 6)) + \
        monkey(470, 1270 - j, 1.15, wave, "grin", blink=c.blink(0.7)) + \
        elephant(850, 1390 - j * 0.7, 0.85, "grin", flip=True, lift=0.6 + 0.4 * math.sin(t * 3), blink=c.blink(1.5)) + \
        skittle(660, 1590, 0.8, 0) + ball(320, 1570, 60 * math.sin(t * 2), 0.9)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8]
