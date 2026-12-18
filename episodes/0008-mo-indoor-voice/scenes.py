"""Scene animations for episode 8: Mo and the Indoor Voice. Each function draws one scene at time c.t (seconds)."""
import math
from rig import *

MUMC = "#7A4E26"
MOY, BY, TY = 1340, 1390, 1500   # feet on the floor
FLOOR = 1180

# ---- small props for this episode ----
def room(t, rain=True, shake=0.0):
    """Inside Mo's house: a wall, a wooden floor and a window with rain (or sun) outside."""
    dx = shake * 10 * math.sin(t * 60)
    out = f'<g transform="translate({dx:.1f},0)">'
    out += f'<rect x="-30" y="0" width="1140" height="{FLOOR}" fill="#F6E3C4"/>'
    out += "".join(f'<rect x="{x}" y="0" width="40" height="{FLOOR}" fill="#EED6B0" opacity="0.6"/>' for x in range(20, 1080, 120))
    out += f'<rect x="-30" y="{FLOOR}" width="1140" height="{1920 - FLOOR}" fill="#C99A6B"/>'
    out += "".join(f'<path d="M-30 {y} H1110" stroke="#B5845A" stroke-width="5"/>' for y in range(FLOOR + 90, 1920, 110))
    out += f'<rect x="-30" y="{FLOOR - 30}" width="1140" height="34" fill="#9C6B3C"/>'
    # window
    sky = "#8C9DB0" if rain else "#9FDCFF"
    out += f'<rect x="620" y="330" width="340" height="380" rx="16" fill="{sky}" stroke="#9C6B3C" stroke-width="18"/>'
    if rain:
        out += '<g fill="#E9EEF3"><ellipse cx="720" cy="400" rx="80" ry="34"/><ellipse cx="840" cy="390" rx="90" ry="40"/></g>'
        for k in range(12):
            x = 640 + (k * 53) % 300
            y = 420 + ((t * 420 + k * 97) % 280)
            out += f'<path d="M{x} {y:.0f} l-8 26" stroke="#D7E7F5" stroke-width="5" stroke-linecap="round"/>'
    else:
        out += f'<circle cx="880" cy="410" r="{50 + 3 * math.sin(t * 2):.1f}" fill="#FFE066"/>'
    out += '<path d="M790 330 V710 M620 520 H960" stroke="#9C6B3C" stroke-width="12"/>'
    # a little banana picture on the wall
    out += '<rect x="150" y="380" width="200" height="160" rx="10" fill="#FFF8E6" stroke="#B5813F" stroke-width="12"/>' + banana(250, 470, 0.9, -10)
    return out + '</g>'
def armchair_back(x, y, s=1.0):
    return g(x, y, s, '<rect x="-150" y="-260" width="300" height="300" rx="70" fill="#E46A6A" stroke="#B54848" stroke-width="7"/>'
                      '<rect x="-150" y="20" width="300" height="110" rx="30" fill="#D95B5B" stroke="#B54848" stroke-width="7"/>'
                      '<rect x="-130" y="130" width="26" height="50" fill="#7A5230"/><rect x="104" y="130" width="26" height="50" fill="#7A5230"/>')
def armchair_front(x, y, s=1.0):
    return g(x, y, s, '<rect x="-185" y="-60" width="70" height="180" rx="35" fill="#E46A6A" stroke="#B54848" stroke-width="7"/>'
                      '<rect x="115" y="-60" width="70" height="180" rx="35" fill="#E46A6A" stroke="#B54848" stroke-width="7"/>')
def book(x, y, s=1.0, rot=0, col="#4FA3E0"):
    """An open book seen from the front."""
    b = (f'<path d="M0 0 Q-50 -16 -100 -6 V60 Q-50 50 0 66 Z" fill="#fff" stroke="{col}" stroke-width="8" stroke-linejoin="round"/>'
         f'<path d="M0 0 Q50 -16 100 -6 V60 Q50 50 0 66 Z" fill="#fff" stroke="{col}" stroke-width="8" stroke-linejoin="round"/>'
         '<path d="M-80 14 H-20 M-80 30 H-20 M20 14 H80 M20 30 H80" stroke="#BFD6E8" stroke-width="5"/>')
    return g(x, y, s, b, rot=rot)
def cupboard(x, y, s=1.0, door=0.0):
    """A small cupboard; door 0..1 swings open to show it is empty (just a sock)."""
    b = '<rect x="-120" y="-300" width="240" height="300" rx="12" fill="#B5813F" stroke="#7A5230" stroke-width="7"/>'
    b += '<rect x="-100" y="-280" width="200" height="260" fill="#6B4A1E"/>'
    if door > 0.3:
        b += '<path d="M-40 -60 v-40 h24 v28 h22 v12 Z" fill="#FF6FA8" stroke="#E24D8A" stroke-width="4"/>'
    w = 200 * (1 - 0.85 * door)
    b += f'<rect x="-100" y="-280" width="{w:.0f}" height="260" fill="#C9935A" stroke="#7A5230" stroke-width="6"/>'
    b += f'<circle cx="{-100 + w - 22:.0f}" cy="-150" r="10" fill="#F2C14E"/>'
    return g(x, y, s, b)
def voice_meter(x, y, s, level, t=0.0):
    """A voice-volume dial: WHISPER (left), INDOOR (middle), OUTDOOR (right). level 0..1 moves the needle."""
    def arc(a0, a1, col):
        r1, r2 = 230, 150
        p = lambda r, a: f"{r * math.cos(math.radians(a)):.1f} {-r * math.sin(math.radians(a)):.1f}"
        return f'<path d="M{p(r1, a0)} A{r1} {r1} 0 0 1 {p(r1, a1)} L{p(r2, a1)} A{r2} {r2} 0 0 0 {p(r2, a0)} Z" fill="{col}" stroke="#fff" stroke-width="6"/>'
    b = '<rect x="-290" y="-300" width="580" height="380" rx="40" fill="#fff" stroke="#4FA3E0" stroke-width="10"/>'
    b += arc(180, 120, "#8FD0F5") + arc(120, 60, "#86CF6E") + arc(60, 0, "#F2A93B")
    for txt, a in (("WHISPER", 150), ("INDOOR", 90), ("OUTDOOR", 30)):
        lx, ly = 190 * math.cos(math.radians(a)), -190 * math.sin(math.radians(a))
        b += f'<text x="{lx:.0f}" y="{ly + 10:.0f}" font-family="sans-serif" font-weight="bold" font-size="30" fill="#3A2414" text-anchor="middle">{txt}</text>'
    ang = lerp(170, 10, clamp(level)) + 2 * math.sin(t * 9)
    nx, ny = 200 * math.cos(math.radians(ang)), -200 * math.sin(math.radians(ang))
    b += f'<path d="M0 0 L{nx:.0f} {ny:.0f}" stroke="#3A2414" stroke-width="14" stroke-linecap="round"/><circle r="26" fill="#3A2414"/>'
    return g(x, y, s, b)
def waves(x, y, n=3, size=1.0, t=0.0, flip=False, col="#F2A93B"):
    """Sound-wave arcs coming out of a mouth at (x, y)."""
    out, sgn = "", (-1 if flip else 1)
    for k in range(n):
        r = (40 + 45 * k + 10 * math.sin(t * 10 + k)) * size
        out += (f'<path d="M{x + sgn * r * 0.55:.0f} {y - r * 0.8:.0f} Q{x + sgn * r * 1.1:.0f} {y:.0f} {x + sgn * r * 0.55:.0f} {y + r * 0.8:.0f}" '
                f'stroke="{col}" stroke-width="{10 * size + 2:.0f}" fill="none" stroke-linecap="round"/>')
    return out
def pillow(x, y, s=1.0, col="#FFD93B", rot=0):
    return g(x, y, s, f'<path d="M-90 -50 Q0 -70 90 -50 Q110 0 90 50 Q0 70 -90 50 Q-110 0 -90 -50 Z" fill="{col}" stroke="#3A2414" stroke-opacity="0.25" stroke-width="6"/>'
                      '<circle r="8" fill="#fff" opacity="0.6"/>', rot=rot)
def apple_plate(x, y, s=1.0):
    b = '<ellipse rx="120" ry="34" fill="#fff" stroke="#BFD6E8" stroke-width="6"/>'
    for k in range(5):
        b += f'<g transform="translate({-70 + 35 * k},-12) rotate({-20 + 10 * k})"><path d="M-26 0 A26 26 0 0 0 26 0 Z" fill="#FFF4C2" stroke="#E24D4D" stroke-width="7"/></g>'
    return g(x, y, s, b)
def footprints(x0, x1, y, n, u):
    out = ""
    for k in range(n):
        if u * n < k + 0.5: break
        x = lerp(x0, x1, k / max(1, n - 1))
        out += f'<ellipse cx="{x:.0f}" cy="{y + (14 if k % 2 else -14)}" rx="20" ry="12" fill="#8B5A2B" opacity="0.45"/>'
    return out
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
def mum_in_chair(c, x, t, arms="hug", face="smile", look=-8, book_on=True):
    """Mum sitting in her comfy chair, facing left."""
    out = armchair_back(x, 1300, 1.0)
    extra = book(0, 50, 0.9, 0, "#E24D8A") if book_on else ""
    out += mum(c, x, 1190 + bob(t, 1.5, 3), 1.0, arms=arms, face=face, look=look, extra=extra)
    return out + armchair_front(x, 1300, 1.0)

# ---- scenes ----
def s0(c):
    t = c.t
    out = room(t, rain=True)
    out += voice_meter(540, 1010, 0.8, 0.5 + 0.45 * math.sin(t * 1.4), t)
    out += monkey(240, MOY - abs(math.sin(t * 3)) * 15, 1.1, "wave", "grin", look=8, blink=c.blink())
    out += tortoise(560, TY + 20, 0.55, flip=True, look=-6, blink=c.blink(2), headbob=bob(t, 3, 6))
    out += elephant(880, BY + 20, 0.75, "grin", flip=True, lift=0.5 + 0.2 * math.sin(t * 3), look=-8, blink=c.blink(1))
    return out
def s1(c):
    t = c.t
    shout = c.st(2) <= t < c.en(2)
    out = room(t, rain=True, shake=1.0 if shout else 0.0)
    # Tilly and Bongo walk in from the right during line 0
    arrive = c.u(0.2, c.en(0))
    walking = 0 < arrive < 1
    tx, bx = lerp(1250, 470, arrive), lerp(1400, 680, arrive)
    # pillows piled on the floor
    out += pillow(300, 1520, 0.8, "#FFD93B", -8) + pillow(420, 1560, 0.7, "#8FD0F5", 10)
    # Mum's book: flips up into the air on line 3, lands back in her lap
    fly_u = c.u(c.st(3), c.en(3))
    flying = 0 < fly_u < 1
    out += mum_in_chair(c, 880, t, arms="wide" if flying else "hug", face="o" if c.st(3) <= t < c.st(4) else "smile", book_on=not flying)
    if flying:
        out += book(880 - 60 * fly_u, 1240 - 420 * math.sin(math.pi * fly_u), 0.9, 720 * fly_u, "#E24D8A")
    mx = 180
    jump = abs(math.sin(t * 9)) * 40 if shout else 0
    out += monkey(mx, MOY - jump, 1.1, "up" if shout else "down", "grin" if shout else ("o" if t >= c.st(4) else "smile"),
                  op=c.op("MO"), look=8, blink=c.blink(), rot=(6 * math.sin(t * 12) if shout else 0))
    if shout:
        out += waves(mx + 60, MOY - 150 - jump, 4, 1.3, t)
        out += label(540, 860, "SO LOUD!", 70, "#E24D8A")
    out += tortoise(tx, TY, 0.55, "o" if shout else "smile", flip=True, look=-6, blink=c.blink(2), walk=t * 8 if walking else None, headbob=bob(t, 3, 6))
    out += elephant(bx, BY + 40, 0.65, "o" if shout else "smile", flip=True, lift=0.8 if shout else 0.3, look=-8, blink=c.blink(1), walk=t * 8 if walking else None)
    return out
def s2(c):
    t = c.t
    out = room(t, rain=True)
    door = c.u(c.st(1), c.st(1) + 0.8) * (1 - c.u(c.en(2), c.en(2) + 0.6))
    out += cupboard(200, FLOOR + 10, 0.9, door)
    if c.st(1) <= t < c.en(2):
        out += big_q(200, 640, "?", 0.5 + 0.04 * math.sin(t * 5))
    meter = c.u(c.st(3), c.st(3) + 0.6)
    if meter > 0:
        out += voice_meter(540, 880, 0.75 * meter, 0.5, t)
    if c.st(4) <= t < c.en(4):
        out += label(540, 600, "THINK  READ  REST", 54, "#4E9A47")
    ask = t < c.en(1)
    out += monkey(300, MOY, 1.1, "wide" if ask else "hug", "o" if c.st(1) <= t < c.en(1) and c.op("MO") == 0 else "smile", op=c.op("MO"),
                  look=-10 if c.st(1) <= t < c.en(1) else 8, blink=c.blink(), rot=(5 * math.sin(t * 3) if ask else 0))
    laugh = c.st(2) <= t < c.en(2)
    out += tortoise(600, TY, 0.6, flip=True, look=-6, op=c.op("TILLY"), blink=c.blink(0.4), headbob=bob(t, 9 if laugh else 3, 10 if laugh else 6))
    happy = t >= c.st(5)
    out += elephant(900, BY - (abs(math.sin(t * 7)) * 30 if happy else 0), 0.75, "grin", flip=True,
                    lift=(0.5 + 0.3 * math.sin(t * 5)) if happy else 0.3, op=c.op("BONGO"), look=-8, blink=c.blink(1.1))
    return out
def s3(c):
    t = c.t
    out = room(t, rain=True)
    out += badge(540, 240, 1, "INSIDE?", c.u(0.1, 0.6))
    look = c.st(1) <= t < c.en(2)
    spot = [(c.st(2), 540, 10, "ROOF"), (c.st(2) + 0.7, 790, 760, "WINDOW"), (c.st(2) + 1.4, 880, 1060, "CHAIR")]
    out += armchair_back(880, 1300, 0.7) + armchair_front(880, 1300, 0.7)
    for st, x, y, txt in spot:
        if t >= st and t < c.en(3):
            out += word(x, y + 60 if txt == "ROOF" else y, txt, 0.6 * c.u(st, st + 0.3), "#E24D8A")
    if c.st(0) <= t < c.en(0):
        out += big_q(300, 640, "?", 0.5 + 0.04 * math.sin(t * 5))
    happy = t >= c.st(3)
    blook = 14 * math.sin(t * 3) if look else -8
    out += elephant(560, BY - (abs(math.sin(t * 8)) * 40 if happy else 0), 0.8, "grin" if happy else "smile", flip=bool(look and math.sin(t * 1.5) > 0),
                    lift=0.8 if happy else 0.3 + 0.2 * abs(math.sin(t * 2)), op=c.op("BONGO"), look=blook, blink=c.blink(1.1))
    out += monkey(200, MOY, 1.05, "up" if happy else "down", "smile", look=8, blink=c.blink(), rot=3 * math.sin(t * 2))
    out += tortoise(880, TY + 40, 0.55, flip=True, look=-6, op=c.op("TILLY"), blink=c.blink(0.4), headbob=bob(t, 3, 6))
    return out
def s4(c):
    t = c.t
    out = room(t, rain=True)
    out += badge(540, 240, 2, "JUST RIGHT", c.u(0.1, 0.6))
    if t < c.st(1): lvl = 0.5
    elif t < c.st(3): lvl = lerp(0.5, 0.0, c.u(c.st(1), c.st(1) + 0.6))
    else: lvl = lerp(0.0, 0.5, c.u(c.st(3), c.en(3)))
    if c.st(3) <= t < c.en(3):  # "not a big shout": needle swings right then back
        lvl = 0.5 + 0.45 * math.sin(math.pi * c.u(c.st(3), c.en(3)))
    out += voice_meter(540, 900, 0.8, lvl, t)
    whisper = c.st(1) <= t < c.en(2)
    hello = c.st(5) <= t < c.en(5)
    right = t >= c.st(6)
    bx = 840
    out += elephant(bx, BY - (abs(math.sin(t * 8)) * 30 if right else 0), 0.8, "smile" if whisper else "grin", flip=True,
                    lift=0.2 if whisper else 0.5 + 0.1 * math.sin(t * 3), op=c.op("BONGO"), look=-8, blink=c.blink(1.1))
    if whisper:
        out += "".join(f'<circle cx="{bx - 170 - 22 * k}" cy="{1180 + 4 * math.sin(t * 6 + k):.0f}" r="5" fill="#8C97A5"/>' for k in range(3))
        out += label(bx - 170, 1060, "psst...", 48, "#8C97A5")
    if hello:
        out += waves(bx - 150, 1190, 2, 0.6, t, flip=True, col="#86CF6E")
    if right:
        out += sparkles(bx, 1150, t, 5, 110, 0.8)
    puzzled = c.st(2) <= t < c.en(2)
    # Mo cups an ear (a hand up by his head) while puzzled
    arms = ((-95, 110), (100, -120)) if puzzled else ("wave" if hello else "down")
    out += monkey(220, MOY, 1.1, arms, "o" if puzzled and c.op("MO") == 0 else "smile", op=c.op("MO"), look=10,
                  blink=c.blink(), rot=(-10 if puzzled else 2 * math.sin(t * 2)))
    out += tortoise(520, TY + 30, 0.58, flip=True, look=6 if t < c.st(3) else -6, op=c.op("TILLY"), blink=c.blink(0.4), headbob=bob(t, 3, 6))
    return out
def s5(c):
    t = c.t
    out = room(t, rain=True)
    out += badge(540, 240, 3, "WALK OVER", c.u(0.1, 0.6))
    snack = t >= c.st(6)
    out += mum_in_chair(c, 870, t, arms="offer" if snack else "hug", look=-10, book_on=not snack)
    if snack:
        out += apple_plate(760, 1240, 0.9 * c.u(c.st(6), c.st(6) + 0.5))
    out += elephant(100, BY - 60, 0.55, "grin" if snack else "smile", lift=0.6 if snack else 0.3 + 0.1 * math.sin(t * 2), look=8, blink=c.blink(1.1))
    out += tortoise(215, TY - 40, 0.45, flip=False, look=8, op=c.op("TILLY"), blink=c.blink(0.4), headbob=bob(t, 3, 6))
    breath = c.u(c.st(2), c.st(2) + 1.0) * (1 - c.u(c.st(2) + 1.6, c.en(2)))
    walk_u = c.u(c.st(4), c.en(4))
    mx = lerp(340, 600, walk_u)
    walking = 0 < walk_u < 1
    out += footprints(340, mx, MOY + 230, 6, walk_u)
    oops = c.st(3) <= t < c.en(3)
    if breath > 0.05:
        arms = "up"
    elif oops:
        arms = ((-20, -40), (20, -40))   # hands over his mouth
    elif t >= c.st(5):
        arms = "offer"
    else:
        arms = "down"
    out += monkey(mx, MOY, 1.1 * (1 + 0.08 * breath), arms, "o" if breath > 0.3 else ("grin" if snack else "smile"), op=c.op("MO"),
                  look=10, blink=c.blink(), walk=t * 9 if walking else None)
    if 0.3 < breath:
        out += label(mx, MOY - 290, "BIG BREATH...", 46, "#E24D8A")
    if t >= c.st(5) and not snack:
        out += waves(mx + 100, MOY - 150, 2, 0.6, t, col="#86CF6E")
    if c.st(1) <= t < c.st(4):  # far away: show the distance
        out += '<path d="M420 1000 H700" stroke="#4FA3E0" stroke-width="8" stroke-dasharray="20 16" stroke-linecap="round"/>'
        out += '<path d="M700 1000 l-26 -18 M700 1000 l-26 18" stroke="#4FA3E0" stroke-width="8" stroke-linecap="round"/>' + label(560, 970, "FAR AWAY", 40, "#2E78B5")
    return out
def s6(c):
    t = c.t
    out = background("day", t) + tree(900, 1420, 1.2, sway=4 * math.sin(t * 1.5))
    out += badge(540, 240, 4, "OUTSIDE PLAY", c.u(0.1, 0.6))
    run = c.u(c.st(2), c.en(2))
    play = t >= c.st(3)
    j1 = abs(math.sin(t * 8)) * 50 if play else 0
    j2 = abs(math.sin(t * 7 + 1)) * 40 if play else 0
    mx, bx = lerp(-200, 260, run), lerp(-400, 620, run)
    walking = 0 < run < 1
    if c.st(1) <= t < c.st(2):
        out += word(540, 620, "SUNNY!", 0.8 * c.u(c.st(1), c.st(1) + 0.4), "#F2A93B", -4)
    out += monkey(mx, MOY - j1, 1.1, ("flapA" if int(t * 4) % 2 else "flapB") if play else "down", "grin", op=c.op("MO"), look=8,
                  blink=c.blink(), walk=t * 14 if walking else None, rot=(8 * math.sin(t * 6) if play else 0))
    if c.st(3) <= t < c.en(3):
        out += waves(mx + 80, MOY - 160 - j1, 3, 1.0, t)
    out += elephant(bx, BY - j2, 0.8, "grin", flip=False, lift=0.9 if play else 0.3, op=c.op("BONGO"), look=8, blink=c.blink(1.1),
                    walk=t * 12 if walking else None, spray=0.0)
    if c.st(4) <= t < c.en(4):
        out += waves(bx + 150, BY - 260 - j2, 3, 1.0, t)
    if play:
        out += sparkles(540, 820, t, 6, 160, 0.6)
    help_line = t >= c.st(6)
    mumx = lerp(1250, 820, c.u(c.st(5), c.st(6)))
    out += mum(c, mumx, MOY + 20, 1.05, arms="wave" if help_line else None, flip=True, look=-10, walk=t * 9 if c.st(5) <= t < c.st(6) else None)
    if help_line:
        out += word(540, 380, "HELP = BIG VOICE OK", 0.62 * c.u(c.st(6), c.st(6) + 0.4), "#E24D8A")
    out += tortoise(440, TY + 60, 0.55, flip=False, look=8, op=c.op("TILLY"), blink=c.blink(0.4), headbob=bob(t, 3, 6))
    return out
def s7(c):
    t = c.t
    ans = t >= c.st(2)
    out = room(t, rain=False)
    if not ans:
        out += big_q(540, 560, "?", 1.0 + 0.1 * math.sin(t * 6))
        out += label(330, 820, "SHOUT?", 64, "#F2A93B") + label(750, 820, "WALK?", 64, "#86CF6E")
        if c.st(1) <= t: out += "".join(f'<circle cx="{420 + 120 * k}" cy="960" r="{14 + 8 * abs(math.sin(t * 4 + k)):.0f}" fill="#fff" stroke="#BFD6E8" stroke-width="4"/>' for k in range(3))
    else:
        pop = c.u(c.st(2), c.st(2) + 0.4)
        out += word(540, 500, "WALK OVER!", 0.5 + 0.5 * pop, "#4E9A47", -3)
        out += voice_meter(540, 900, 0.6 * c.u(c.st(2) + 0.5, c.st(2) + 0.9), 0.5, t)
        out += confetti(t, 14, 0.3)
    think = c.st(1) <= t < c.st(2)
    out += monkey(540, 1300 - (abs(math.sin(t * 8)) * 30 if ans else 0), 1.2, "up" if ans else ("hug" if think else "wave"), "grin", op=c.op("MO"),
                  look=6 * math.sin(t * 2), rot=8 * math.sin(t * 3) if think else 0, blink=c.blink())
    out += tortoise(150, TY + 40, 0.6, look=8, blink=c.blink(0.4), headbob=bob(t, 3, 6))
    out += elephant(890, BY + 30 - (abs(math.sin(t * 7)) * 30 if ans else 0), 0.8, "grin" if ans else "o", flip=True, lift=0.3 + (0.5 if ans else 0.1), look=-8, blink=c.blink(1))
    return out
def s8(c):
    t = c.t; j = abs(math.sin(t * 4)) * 25
    wave = ((-95, 110), (130 + 30 * math.sin(t * 8), -100))
    return room(t, rain=False) + confetti(t, 16) + \
        tortoise(150, 1660, 0.7, look=6, blink=c.blink(), headbob=bob(t, 4, 6)) + \
        monkey(470, 1250 - j, 1.2, wave, "grin", blink=c.blink(0.7)) + \
        elephant(860, 1420 - j * 0.7, 0.9, "grin", flip=True, lift=0.6 + 0.4 * math.sin(t * 3), blink=c.blink(1.5)) + \
        sparkles(470, 1040 - j, t, 5, 110, 0.7)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8]
