"""Scene animations for episode 11: Mo and the Big Squeeze. Each function draws one scene at time c.t (seconds)."""
import math
from rig import *

# ---- shared helpers (from earlier episodes) ----
MUMC = "#7A4E26"
MOY, BY, TY = 1340, 1390, 1500   # feet on the floor
FLOOR = 1180

# ---- shared helpers (from earlier episodes) ----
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
def no_mark(x, y, s=1.0, col="#E24D4D"):
    return g(x, y, s, f'<circle r="44" fill="#fff" stroke="{col}" stroke-width="8"/><path d="M-16 -16 L16 16 M16 -16 L-16 16" stroke="{col}" stroke-width="10" stroke-linecap="round"/>')
def flyto(x0, y0, x1, y1, u, h=200):
    return lerp(x0, x1, u), lerp(y0, y1, u) - h * math.sin(math.pi * u)
def arrow(x0, y0, x1, y1, col="#4FA3E0"):
    a = math.atan2(y1 - y0, x1 - x0)
    h1 = (x1 - 30 * math.cos(a - 0.5), y1 - 30 * math.sin(a - 0.5)); h2 = (x1 - 30 * math.cos(a + 0.5), y1 - 30 * math.sin(a + 0.5))
    return (f'<path d="M{x0:.0f} {y0:.0f} L{x1:.0f} {y1:.0f} M{h1[0]:.0f} {h1[1]:.0f} L{x1:.0f} {y1:.0f} L{h2[0]:.0f} {h2[1]:.0f}" '
            f'stroke="{col}" stroke-width="12" fill="none" stroke-linecap="round" stroke-dasharray="1 0"/>')
def panel(x, y, w, h):
    return f'<rect x="{x - w / 2:.0f}" y="{y - h / 2:.0f}" width="{w}" height="{h}" rx="40" fill="#fff" opacity="0.9" stroke="#BFD6E8" stroke-width="6"/>'

# ---- new props for this episode ----
HF = 1560            # hall floor line (feet of the front characters)
DOOR = (650, 990, 1200)   # doorway left, right, top (bottom is the floor)
def hall(t):
    """Mo's hallway: a long wall with a doorway on the right that looks out onto the sunny garden."""
    l, r, top = DOOR
    out = background("day", t)   # the garden, seen through the doorway
    wall = f'M-30 0 H1110 V{HF} H{r} V{top + 60} Q{r} {top} {r - 60} {top} H{l + 60} Q{l} {top} {l} {top + 60} V{HF} H-30 Z'
    out += f'<path d="{wall}" fill="#F6E3C4"/>'
    out += "".join(f'<rect x="{x}" y="0" width="40" height="{HF}" fill="#EED6B0" opacity="0.6"/>' for x in range(20, l - 40, 120))
    out += f'<path d="M{l} {HF} V{top + 60} Q{l} {top} {l + 60} {top} H{r - 60} Q{r} {top} {r} {top + 60} V{HF}" fill="none" stroke="#9C6B3C" stroke-width="22"/>'
    out += f'<rect x="-30" y="{HF}" width="1140" height="{1920 - HF}" fill="#C99A6B"/>'
    out += "".join(f'<path d="M-30 {y} H1110" stroke="#B5845A" stroke-width="5"/>' for y in range(HF + 90, 1920, 110))
    out += f'<rect x="-30" y="{HF - 30}" width="{l + 20}" height="34" fill="#9C6B3C"/>'
    # pictures on the wall
    out += '<rect x="90" y="1110" width="170" height="140" rx="10" fill="#FFF8E6" stroke="#B5813F" stroke-width="12"/>' + banana(175, 1190, 0.8, -10)
    out += '<rect x="400" y="390" width="140" height="170" rx="10" fill="#FFF8E6" stroke="#B5813F" stroke-width="12"/><circle cx="470" cy="455" r="34" fill="#FFD93B"/><path d="M415 545 Q470 495 525 545" fill="#86CF6E"/>'
    return out
def hall_front():
    """The wall to the right of the doorway, drawn last so that whoever walks out of the door disappears behind it."""
    l, r, top = DOOR
    return (f'<rect x="{r}" y="0" width="140" height="{HF}" fill="#F6E3C4"/>'
            f'<path d="M{r} {HF} V{top + 40}" stroke="#9C6B3C" stroke-width="22"/>'
            f'<rect x="{r - 11}" y="{HF - 30}" width="140" height="34" fill="#9C6B3C"/>')
def apple(x, y, s=1.0, bites=0, rot=0):
    b = ('<circle cx="-16" cy="0" r="30" fill="#E24D4D"/><circle cx="16" cy="0" r="30" fill="#E24D4D"/>'
         '<ellipse cx="-14" cy="-10" rx="8" ry="12" fill="#fff" opacity="0.4"/>'
         '<path d="M0 -26 q4 -18 10 -24" stroke="#6B4A1E" stroke-width="6" fill="none" stroke-linecap="round"/>'
         '<path d="M6 -40 q22 -12 30 4 q-18 8 -30 -4 Z" fill="#62B255"/>')
    for k in range(min(bites, 3)):
        b += f'<circle cx="{44 - 6 * k}" cy="{-14 + 18 * k}" r="14" fill="#FFF5D6"/>'
    return g(x, y, s, b, rot=rot)
def magic_button(x, y, s=1.0, press=0.0):
    d = 16 * press
    b = ('<rect x="-90" y="10" width="180" height="50" rx="16" fill="#8C97A5" stroke="#5E6874" stroke-width="6"/>'
         f'<ellipse cx="0" cy="{14 + d:.0f}" rx="66" ry="22" fill="#B8323A"/>'
         f'<rect x="-66" y="{-20 + d:.0f}" width="132" height="{34 - d:.0f}" fill="#E24D4D"/>'
         f'<ellipse cx="0" cy="{-20 + d:.0f}" rx="66" ry="22" fill="#FF7070"/>'
         f'<ellipse cx="-20" cy="{-26 + d:.0f}" rx="18" ry="6" fill="#fff" opacity="0.6"/>')
    return g(x, y, s, b)
def cup(x, y, s=1.0, rot=0, col="#4FA3E0", water=True):
    b = (f'<path d="M-34 -50 H34 L26 40 Q0 50 -26 40 Z" fill="{col}" stroke="#2E6E9E" stroke-width="5" stroke-linejoin="round"/>'
         '<path d="M34 -30 Q62 -24 56 0 Q52 18 30 18" stroke="#2E6E9E" stroke-width="8" fill="none" stroke-linecap="round"/>'
         '<rect x="-22" y="-34" width="10" height="56" rx="5" fill="#fff" opacity="0.35"/>')
    if water:
        b += '<ellipse cx="0" cy="-48" rx="32" ry="8" fill="#BFE6FF"/>'
    return g(x, y, s, b, rot=rot)
def chat(x, y, s=1.0, t=0.0, flip=False, txt="..."):
    """A speech bubble with a tail. With txt '...' the dots bounce (someone chatting)."""
    b = ('<path d="M-110 -70 H110 Q140 -70 140 -40 V30 Q140 60 110 60 H-30 L-80 110 L-70 60 H-110 Q-140 60 -140 30 V-40 Q-140 -70 -110 -70 Z" '
         'fill="#fff" stroke="#BFD6E8" stroke-width="7" stroke-linejoin="round"/>')
    if txt == "...":
        b += "".join(f'<circle cx="{-50 + 50 * k}" cy="{-5 - 10 * abs(math.sin(t * 6 + k)):.0f}" r="16" fill="#8C97A5"/>' for k in range(3))
    else:
        b += f'<text x="0" y="16" font-family="sans-serif" font-weight="bold" font-size="54" fill="#3A2414" text-anchor="middle">{txt}</text>'
    return g(x, y, s, b, flip=flip)
def pause_icon(x, y, s=1.0, col="#F2A93B"):
    return g(x, y, s, f'<circle r="62" fill="#fff" stroke="{col}" stroke-width="9"/><rect x="-28" y="-30" width="18" height="60" rx="6" fill="{col}"/><rect x="10" y="-30" width="18" height="60" rx="6" fill="{col}"/>')
def heart(x, y, s=1.0, col="#FF6FA8"):
    return g(x, y, s, f'<path d="M0 30 C-60 -10 -40 -60 0 -30 C40 -60 60 -10 0 30 Z" fill="{col}"/>')
def sandwich(x, y, s=1.0, rot=0):
    b = ('<path d="M-60 20 L0 -50 L60 20 Z" fill="#F6D18B" stroke="#C99A4B" stroke-width="5" stroke-linejoin="round"/>'
         '<path d="M-50 12 L0 -40 L50 12" fill="none" stroke="#86CF6E" stroke-width="10" stroke-linejoin="round"/>'
         '<path d="M-60 26 H60" stroke="#C99A4B" stroke-width="8" stroke-linecap="round"/>')
    return g(x, y, s, b, rot=rot)
def plate(x, y, s=1.0):
    return g(x, y, s, '<ellipse rx="130" ry="34" fill="#fff" stroke="#BFD6E8" stroke-width="6"/><ellipse rx="90" ry="20" fill="none" stroke="#DCE8F2" stroke-width="4"/>')
def basket(x, y, s=1.0):
    b = ('<path d="M-80 -100 Q0 -190 80 -100" stroke="#9C6B3C" stroke-width="12" fill="none"/>'
         '<path d="M-100 -100 H100 L80 0 H-80 Z" fill="#D9A15A" stroke="#9C6B3C" stroke-width="6" stroke-linejoin="round"/>'
         '<path d="M-90 -66 H90 M-84 -33 H84" stroke="#9C6B3C" stroke-width="5"/>'
         '<path d="M-100 -100 L-60 -126 L-20 -100 L20 -126 L60 -100 L100 -126 V-100 Z" fill="#F25F5C"/>')
    return g(x, y, s, b)
def counter(t):
    """A kitchen counter with a cup shelf on the back wall (inside the room)."""
    out = '<rect x="700" y="780" width="360" height="20" rx="6" fill="#9C6B3C"/>'
    out += "".join(cup(760 + 95 * k, 750, 0.7, 0, ["#4FA3E0", "#FF6FA8", "#86CF6E"][k], False) for k in range(3))
    return out
def trunk_tip(x, y, s, lift, flip):
    tx, ty = lerp(70, 160, lift), lerp(120, -150, lift)
    return x + (-tx if flip else tx) * s, y + ty * s
def keys(t, pts):
    """Piecewise eased path through (time, value) points."""
    if t <= pts[0][0]: return pts[0][1]
    for (t0, v0), (t1, v1) in zip(pts, pts[1:]):
        if t < t1: return lerp(v0, v1, ease((t - t0) / max(1e-3, t1 - t0)))
    return pts[-1][1]
def note(x, y, s=1.0, col="#E24D8A"):
    return g(x, y, s, f'<ellipse cx="0" cy="0" rx="18" ry="13" fill="{col}" transform="rotate(-20)"/><path d="M16 -4 V-60 L40 -48" stroke="{col}" stroke-width="7" fill="none" stroke-linecap="round"/>')
def garden(t):
    return background("day", t) + tree(900, 1250, 1.0, bunch=False, sway=3 * math.sin(t * 1.5)) + blanket(120, 1400)
MOH = HF - 185        # Mo's y so his feet are on the hall floor
BOH = HF - 194        # Bongo (scale 0.9) in the hall
TOH = HF - 50         # Tilly (scale 0.5) in the hall

# ---- scenes ----
def s0(c):
    t = c.t
    out = garden(t) + basket(560, 1520, 0.8)
    out += apple(540, 880 + 20 * math.sin(t * 3), 0.9, 0, 10 * math.sin(t * 2))
    out += monkey(300, 1330 - abs(math.sin(t * 3)) * 15, 1.05, "wave", "grin", look=8, blink=c.blink())
    out += tortoise(560, 1660, 0.42, flip=True, look=-6, blink=c.blink(2), headbob=bob(t, 3, 6))
    out += elephant(820, 1380, 0.7, "grin", flip=True, lift=0.5 + 0.2 * math.sin(t * 3), look=-8, blink=c.blink(1))
    return out
def s1(c):
    t = c.t
    out = hall(t)
    # Bongo fills the doorway, munching his apple
    lift = 0.55 + 0.15 * math.sin(t * 3)
    bites = 0 if t < c.st(1) else (1 if t < c.st(2) else (2 if t < c.st(3) else 3))
    out += elephant(815, BOH, 0.9, "smile" if t < c.st(4) else "o", flip=True, lift=lift, look=-10, blink=c.blink(1.1))
    tx, ty = trunk_tip(815, BOH, 0.9, lift, True)
    out += apple(tx - 10, ty - 20, 0.8, bites)
    if c.st(1) <= t < c.st(3) and (t * 2) % 1 < 0.5:
        out += label(tx - 40, ty - 110, "CRUNCH", 44, "#E24D4D")
    if c.st(2) <= t < c.st(3):
        p = c.u(c.st(2), c.st(2) + 0.4)
        out += f'<g opacity="{p:.2f}">' + arrow(605, 1380, 605, 1215, "#E24D8A") + arrow(605, 1380, 605, 1545, "#E24D8A") + '</g>'
    out += hall_front()
    # Mo runs in from the left and skids to a stop
    run = c.u(0.1, c.en(0))
    mx = lerp(-160, 420, run)
    skid = 6 * math.sin(math.pi * clamp((t - c.en(0)) / 0.5)) if t >= c.en(0) else 0
    if t >= c.st(3):
        arms = "wide" if t < c.st(4) else ("hug" if c.op("MO") == 0 else "up")
    else:
        arms = "flapA" if run < 1 and int(t * 6) % 2 else ("flapB" if run < 1 else "down")
    out += monkey(mx, MOH - (abs(math.sin(t * 10)) * 18 if run < 1 else 0), 1.0, arms, "o" if c.st(1) <= t < c.st(3) else "grin",
                  rot=-skid, op=c.op("MO"), look=10, blink=c.blink(), walk=t * 14 if run < 1 else None)
    if c.st(3) <= t < c.st(4):
        out += word(420, 1000, "BIG GREY WALL!", 0.6 * c.u(c.st(3), c.st(3) + 0.3), "#8C97A5", -4)
    if t >= c.st(4):
        p = c.u(c.st(4), c.st(4) + 0.4)
        out += big_q(300, 700, "?", 0.5 * p + 0.04 * math.sin(t * 5)) + magic_button(560, 760, 0.9 * p, abs(math.sin(t * 4)) * 0.5)
        out += label(470, 920, "MAGIC BUTTON?", 56, "#E24D4D")
    return out
def s2(c):
    t = c.t
    out = hall(t)
    lift = 0.55 + 0.15 * math.sin(t * 3)
    out += elephant(815, BOH, 0.9, "smile", flip=True, lift=lift, look=-10, blink=c.blink(1.1))
    tx, ty = trunk_tip(815, BOH, 0.9, lift, True)
    out += apple(tx - 10, ty - 20, 0.8, 3)
    out += hall_front()
    # Tilly walks in from the left
    arrive = c.u(0.1, c.st(0) + 1.6)
    tlx = lerp(-260, 150, arrive)
    if t < c.st(1):
        p1 = c.u(c.st(0) + 1.2, c.st(0) + 1.6); p2 = c.u(c.st(0) + 1.8, c.st(0) + 2.2)
        out += word(380, 520, "EXCUSE", 0.75 * p1, "#4FA3E0", -4) + word(700, 640, "ME", 0.75 * p2, "#4FA3E0", 4)
        if p2 > 0.5: out += sparkles(540, 580, t, 6, 300, 0.6)
    elif t < c.st(2):
        p = c.u(c.st(1), c.st(1) + 0.4)
        out += panel(540, 640, 900, 460)
        out += word(540, 470, "EXCUSE ME", 0.6 * p, "#4FA3E0")
        # asking for space: two arrows pushing apart
        q1 = c.u(c.st(1) + 0.6, c.st(1) + 1.0)
        out += f'<g opacity="{q1:.2f}">' + arrow(300, 620, 160, 620, "#4E9A47") + arrow(360, 620, 500, 620, "#4E9A47") + label(330, 740, "SPACE", 56, "#4E9A47") + '</g>'
        # asking for attention: a little speech bubble
        q2 = c.u(c.st(1) + 1.8, c.st(1) + 2.2)
        out += chat(760, 610, 0.6 * q2, t, False, "!") + (label(760, 740, "ATTENTION", 56, "#E24D8A") if q2 > 0.5 else "")
    else:
        out += word(470, 760, "2 WORDS!", 0.7 * c.u(c.st(2), c.st(2) + 0.3), "#4E9A47") + sparkles(470, 760, t, 6, 240, 0.6)
    out += monkey(470, MOH, 1.0, "up" if t >= c.st(2) else ("hug" if t >= c.st(1) else "down"), "grin" if t >= c.st(2) else "smile",
                  op=c.op("MO"), look=-10 if t < c.st(2) else 0, blink=c.blink(), rot=5 * math.sin(t * 5) if t >= c.st(2) else 0)
    out += tortoise(tlx, TOH + (bob(t, 8, 3) if arrive < 1 else 0), 0.5, look=8, op=c.op("TILLY"), blink=c.blink(0.4),
                    walk=t * 8 if arrive < 1 else None, headbob=bob(t, 3, 6))
    return out
def s3(c):
    t = c.t
    out = hall(t)
    out += badge(540, 240, 1, "GET PAST", c.u(0.1, 0.6))
    s3_, e3 = c.st(3), c.en(3)
    d = (e3 - s3_) / 3
    s5 = c.st(5)
    # Bongo: in the door, then left-right-left, a little dance, then steps forward out of the way
    bx = keys(t, [(s3_, 815), (s3_ + d, 700), (s3_ + 2 * d, 930), (e3, 700), (c.st(4), 815), (s5, 815), (s5 + 1.2, 560)])
    if c.st(4) <= t < s5:
        bx = 815 + 60 * math.sin((t - c.st(4)) * 7)
    stepping = s3_ <= t < s5 + 1.2
    fwd = c.u(s5, s5 + 1.2)
    bys, bss = lerp(BOH, 1600 - 194 * 0.95, fwd), lerp(0.9, 0.95, fwd)
    bounce = abs(math.sin(t * 7)) * 18 if stepping else 0
    happy = c.st(2) <= t
    bongo = elephant(bx, bys - bounce, bss, "grin" if happy else "smile", flip=True, lift=0.3 + 0.15 * math.sin(t * 3),
                     look=-10, op=c.op("BONGO"), blink=c.blink(1.1), walk=t * 12 if stepping else None)
    if c.st(4) <= t < s5:
        bongo += "".join(note(bx - 180 + 180 * k, 1060 + 20 * math.sin(t * 5 + k), 0.9) for k in range(3))
    if fwd <= 0: out += bongo
    # Mo waits, says excuse me, then walks through the door once Bongo moves
    walk1 = c.u(s5 + 1.0, c.en(5))
    walk2 = c.u(c.en(6) + 0.2, c.en(6) + 1.6)
    mx = lerp(lerp(330, 815, walk1), 1260, walk2)
    walking = 0 < walk1 < 1 or 0 < walk2 < 1
    back = c.st(6) <= t < c.en(6) + 0.2
    arms = "wave" if back else ("offer" if c.st(1) <= t < c.en(1) else "down")
    out += monkey(mx, MOH - (abs(math.sin(t * 9)) * 10 if walking else 0), 1.0, arms, "grin" if t >= c.st(2) else "smile",
                  flip=back, look=10 if not back else 10, op=c.op("MO"), blink=c.blink(), walk=t * 12 if walking else None)
    out += hall_front()
    if fwd > 0: out += bongo
    if c.st(1) <= t < c.st(3):
        out += word(330, 960, "EXCUSE ME!", 0.6 * c.u(c.st(1), c.st(1) + 0.3), "#4FA3E0", -4)
    if c.st(4) <= t < s5:
        out += word(560, 700, "DOORWAY DANCE!", 0.55 * c.u(c.st(4), c.st(4) + 0.3), "#E24D8A", 4)
    if t >= c.st(6):
        out += word(540, 700, "THANK YOU!", 0.6 * c.u(c.st(6), c.st(6) + 0.3), "#4E9A47") + tick(780, 560, 0.7 * c.u(c.st(6) + 0.3, c.st(6) + 0.6))
    out += tortoise(130, TOH + 30, 0.45, look=8, op=c.op("TILLY"), blink=c.blink(0.4), headbob=bob(t, 3, 6))
    return out
def s4(c):
    t = c.t
    out = room(t, rain=False) + counter(t)
    if t >= c.st(3):
        out += badge(540, 240, 2, "WAIT, THEN", c.u(c.st(3), c.st(3) + 0.5))
    interrupt = c.st(2) <= t < c.en(2)
    chatting = t < c.st(1) or (c.st(5) <= t < c.st(5) + 2.0)
    paused = c.st(5) + 2.0 <= t < c.st(6) + 0.3
    if chatting:
        side = int(t * 1.2) % 2
        out += chat(760 if side else 560, 860, 0.7, t, side == 0)
    if paused:
        out += pause_icon(660, 860, 0.9 * c.u(c.st(5) + 2.0, c.st(5) + 2.3))
    # step-two diagram
    if c.st(4) <= t < c.st(5):
        p = c.u(c.st(4), c.st(4) + 0.4)
        out += panel(540, 640, 940, 380)
        out += chat(230, 620, 0.6 * p, t)
        q = c.u(c.st(4) + 1.2, c.st(4) + 1.6)
        out += arrow(360, 620, 430, 620, "#BFD6E8") + pause_icon(520, 620, 0.9 * q)
        r_ = c.u(c.st(4) + 2.6, c.st(4) + 3.0)
        out += arrow(600, 620, 660, 620, "#BFD6E8") + word(800, 620, "EXCUSE ME", 0.5 * r_, "#4FA3E0")
        out += label(230, 780, "TALKING", 44) + (label(520, 780, "PAUSE", 44, "#F2A93B") if q > 0.5 else "") + (label(800, 780, "THEN SPEAK", 44, "#4FA3E0") if r_ > 0.5 else "")
    # Bongo: waving and calling, then a (wobbly) statue
    statue = c.st(5) <= t < c.st(6)
    wave = interrupt or (c.st(1) <= t < c.st(2))
    lift = 0.6 + 0.35 * math.sin(t * 12) if wave else (0.3 if statue else 0.35 + 0.1 * math.sin(t * 2))
    jump = abs(math.sin(t * 8)) * 25 if interrupt else 0
    brot = 3 * math.sin(t * 2.5) if statue else 0
    bx, by = 230, 1390 - jump
    gotcup = c.u(c.st(7) + 0.5, c.st(7) + 1.3)
    out += g(bx, by + 200 * 0.7, 1, elephant(0, -200 * 0.7, 0.7, "grin" if t >= c.st(7) + 1.3 else ("o" if statue else "smile"), lift=lift,
                                        op=c.op("BONGO"), look=6, blink=c.blink(1.1) and not statue), rot=brot)
    tx, ty = trunk_tip(bx, by, 0.7, lift, False)
    if interrupt:
        for k in range(4):
            if t >= c.st(2) + 0.45 * k:
                out += word(300 + 150 * (k % 2), 640 + 120 * k, "CUP!", 0.45, "#E24D8A", 10 * (k % 2 * 2 - 1))
    if statue:
        out += label(230, 1080, "STATUE...", 50, "#8C97A5")
    if gotcup > 0:
        x, y = flyto(800, 1270, tx, ty - 20, gotcup, 160)
        out += cup(x, y, 0.8, 20 * math.sin(math.pi * gotcup), "#FF6FA8", False)
        if gotcup >= 1: out += tick(tx + 110, ty - 80, 0.6 * c.u(c.st(7) + 1.3, c.st(7) + 1.6))
    # Tilly and Mum chatting; Mum turns to Bongo when she speaks to him
    tl = interrupt or t >= c.st(3)
    out += tortoise(520, TY + 10, 0.42, face="o" if interrupt else "smile", flip=tl, look=-6 if tl else 6, op=c.op("TILLY"), blink=c.blink(0.4),
                    headbob=bob(t, 3 if not interrupt else 8, 6))
    marms = "offer" if c.st(7) <= t < c.st(7) + 0.6 else None
    out += mum(c, 820, MOY - 20, 1.0, arms=marms or (None if c.op("MUM") > 0 else ("hug" if interrupt else "down")), face="o" if interrupt else "smile",
               flip=True, look=-10)
    if c.st(7) - 0.1 <= t < c.st(7) + 0.5:
        out += cup(820 - 150, MOY - 20 + 30, 0.8, 0, "#FF6FA8", False)
    return out
def s5(c):
    t = c.t
    out = garden(t) + basket(560, 1470, 0.6)
    if t >= c.st(3):
        out += badge(540, 240, 3, "BURP OR BUMP", c.u(c.st(3), c.st(3) + 0.5))
    # Mo gulps his water, then burps
    gulp = t < c.st(1)
    burp = c.st(1) <= t < c.st(2) + 0.3
    marms = ((-95, 110), (30, -40)) if gulp else ("hug" if t >= c.st(2) else "down")
    out += monkey(260, 1350 - (abs(math.sin(t * 5)) * 12 if c.st(2) <= t < c.en(2) else 0), 1.0, marms,
                  "o" if burp and c.op("MO") == 0 else "grin", op=c.op("MO"), look=6, blink=c.blink(), rot=-8 * math.sin(t * 8) if gulp else 0)
    if gulp:
        out += cup(260 + 40, 1350 - 70, 0.75, -50 - 15 * math.sin(t * 9), "#4FA3E0")
    else:
        out += cup(400, 1530, 0.6, 0, "#4FA3E0", False)
    if burp:
        p = c.u(c.st(1), c.st(1) + 0.25)
        out += word(300, 980, "BURP!", 0.7 * p, "#B38CE0", -6)
        out += "".join(f'<circle cx="{280 + 30 * k}" cy="{1220 - 120 * ((t - c.st(1)) * 0.8 + k * 0.3) % 160:.0f}" r="{10 + 4 * k}" fill="none" stroke="#B38CE0" stroke-width="4"/>' for k in range(3))
    if c.st(4) <= t < c.st(5):
        out += word(260, 980, "EXCUSE ME!", 0.55 * c.u(c.st(4), c.st(4) + 0.3), "#4FA3E0", -4)
    # Bongo faces Tilly, turns around, and his bottom bumps her
    bump = c.st(5) + 2.0
    turned = c.st(5) + 0.8 <= t < c.st(6)
    bx = 660 + (75 * math.sin(math.pi * clamp((t - bump + 0.3) / 0.6)) if turned else 0)
    out += elephant(bx, 1400, 0.66, "o" if t >= bump and t < c.st(7) and c.op("BONGO") == 0 else "smile", flip=turned,
                    lift=0.3 + 0.15 * math.sin(t * 3), look=8 if not turned else -8, op=c.op("BONGO"), blink=c.blink(1.1), walk=t * 10 if c.st(5) + 0.4 <= t < c.st(5) + 1.0 else None)
    slide = c.u(bump, bump + 0.5) if t >= bump else 0
    trot = -14 * math.sin(math.pi * clamp((t - bump) / 0.8)) if t >= bump else 0
    out += g(870 + 70 * slide, 1580, 1, tortoise(0, 0, 0.42, face="o" if bump <= t < c.st(7) and c.op("TILLY") == 0 else "smile", flip=True, look=-6,
                                         op=c.op("TILLY"), blink=c.blink(0.4), headbob=bob(t, 3, 6)), rot=trot)
    if bump <= t < c.st(6) + 0.5:
        out += word(860, 1150, "BONK!", 0.6 * c.u(bump, bump + 0.2), "#F2A93B", 8)
    if t >= c.st(7):
        out += "".join(heart(940 + 120 * math.cos(t * 2 + k * 2.1), 1400 + 40 * math.sin(t * 2 + k * 2.1), 0.6) for k in range(3))
    return out
def s6(c):
    t = c.t
    out = garden(t) + plate(560, 1520, 0.9)
    eaten = t >= c.st(3) + 0.6
    if not eaten:
        out += sandwich(500, 1490, 0.8) + sandwich(620, 1495, 0.8, 8)
    happy = t >= c.st(3)
    j = abs(math.sin(t * 5)) * 22 if happy else 0
    out += monkey(250, 1350 - j - (abs(math.sin(t * 6)) * 12 if t < c.en(0) else 0), 1.0, "up" if t < c.en(0) or happy else "down", "grin",
                  op=c.op("MO"), look=8, blink=c.blink())
    if t < c.st(1) + 0.3:
        p = c.u(c.st(0), c.st(0) + 0.3)
        out += magic_button(540, 820, 0.9 * p, abs(math.sin(t * 5))) + label(540, 980, "EXCUSE ME", 60, "#E24D4D")
    if c.st(1) <= t < c.st(2):
        out += "".join(heart(540 + 260 * math.cos(t * 1.5 + k * 1.57), 760 + 140 * math.sin(t * 1.5 + k * 1.57), 0.8) for k in range(4))
        out += word(540, 760, "WE CARE", 0.6 * c.u(c.st(1), c.st(1) + 0.3), "#FF6FA8")
    reach = c.st(2) <= t < c.st(3) + 0.6
    lift = 0.15 if reach else 0.4 + 0.2 * math.sin(t * 3)
    out += elephant(850, 1390 - j, 0.66, "grin", flip=True, lift=lift, look=-8, op=c.op("BONGO"), blink=c.blink(1.1))
    if reach:
        out += word(820, 900, "SANDWICHES?", 0.55 * c.u(c.st(2), c.st(2) + 0.3), "#F2A93B", 4)
    out += tortoise(540, 1680, 0.4, look=6, op=c.op("TILLY"), blink=c.blink(0.4), headbob=bob(t, 4 if happy else 3, 6))
    if eaten:
        out += sandwich(380, 1250 - j, 0.5) + sandwich(850 - 170, 1390 - j - 10, 0.5, -10)
        out += confetti(t, 14, 0.2)
    return out
def s7(c):
    t = c.t
    ans = t >= c.st(2)
    out = garden(t)
    if not ans:
        out += big_q(540, 560, "?", 1.0 + 0.1 * math.sin(t * 6))
        out += mum(c, 330, 1300, 0.6, arms="down", flip=False, look=10) + chat(500, 1060, 0.55, t, True)
        if c.st(1) <= t:
            out += "".join(f'<circle cx="{420 + 120 * k}" cy="1160" r="{14 + 8 * abs(math.sin(t * 4 + k)):.0f}" fill="#fff" stroke="#BFD6E8" stroke-width="4"/>' for k in range(3))
    else:
        pop = c.u(c.st(2), c.st(2) + 0.4)
        out += pause_icon(540, 470, 0.9 * pop) + word(540, 680, "THEN EXCUSE ME!", 0.55 + 0.1 * pop, "#4E9A47") + confetti(t, 14, 0.3)
    think = c.st(1) <= t < c.st(2)
    out += elephant(560, 1390 - (abs(math.sin(t * 7)) * 30 if ans else 0), 0.85, "grin" if ans or c.op("BONGO") else "o", lift=0.3 + (0.5 if ans else 0.15 * math.sin(t * 3)),
                    look=6 * math.sin(t * 2) if think else 0, op=c.op("BONGO"), blink=c.blink(1))
    out += tortoise(140, 1680, 0.5, look=8, blink=c.blink(0.4), headbob=bob(t, 3, 6))
    out += monkey(920, 1380, 0.85, "up" if ans else "hug", "grin", flip=True, look=-6, blink=c.blink(), rot=6 * math.sin(t * 3) if think else 0)
    return out
def s8(c):
    t = c.t; j = abs(math.sin(t * 4)) * 25
    wave = ((-95, 110), (130 + 30 * math.sin(t * 8), -100))
    return garden(t) + confetti(t, 16) + \
        tortoise(150, 1660, 0.7, look=6, blink=c.blink(), headbob=bob(t, 4, 6)) + \
        monkey(470, 1250 - j, 1.2, wave, "grin", blink=c.blink(0.7)) + \
        elephant(860, 1420 - j * 0.7, 0.9, "grin", flip=True, lift=0.6 + 0.4 * math.sin(t * 3), blink=c.blink(1.5)) + \
        sparkles(470, 1040 - j, t, 5, 110, 0.7)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8]
