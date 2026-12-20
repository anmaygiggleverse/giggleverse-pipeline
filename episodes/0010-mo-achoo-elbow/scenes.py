"""Scene animations for episode 10: Mo and the Achoo Elbow. Each function draws one scene at time c.t (seconds)."""
import math
from rig import *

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
def toy_block(x, y, s=1.0, col="#E24D4D", letter="A", rot=0):
    b = (f'<rect x="-40" y="-40" width="80" height="80" rx="10" fill="{col}" stroke="#3A2414" stroke-opacity="0.3" stroke-width="5"/>'
         f'<text y="20" font-family="sans-serif" font-weight="bold" font-size="56" fill="#fff" text-anchor="middle">{letter}</text>')
    return g(x, y, s, b, rot=rot)
def tick(x, y, s=1.0, col="#4E9A47"):
    return g(x, y, s, f'<circle r="44" fill="#fff" stroke="{col}" stroke-width="8"/><path d="M-20 2 L-4 18 L22 -14" stroke="{col}" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
def no_mark(x, y, s=1.0, col="#E24D4D"):
    return g(x, y, s, f'<circle r="44" fill="#fff" stroke="{col}" stroke-width="8"/><path d="M-16 -16 L16 16 M16 -16 L-16 16" stroke="{col}" stroke-width="10" stroke-linecap="round"/>')
def flyto(x0, y0, x1, y1, u, h=200):
    return lerp(x0, x1, u), lerp(y0, y1, u) - h * math.sin(math.pi * u)
def sink(x=540, y=1370, water=0.0, t=0.0):
    """Sink with a tap. water 0..1 is how hard the tap is running. y is the basin rim."""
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
def soap_bubble(x, y, r, op=0.9):
    return (f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.0f}" fill="#E8F6FF" fill-opacity="0.55" stroke="#8FD0F5" stroke-width="4" opacity="{op:.2f}"/>'
            f'<ellipse cx="{x - r * 0.35:.0f}" cy="{y - r * 0.4:.0f}" rx="{r * 0.28:.0f}" ry="{r * 0.15:.0f}" fill="#fff" opacity="{op:.2f}"/>')
def foam(x, y, n, t, spread=120, size=34, seed=0):
    """A cluster of n wobbling soap bubbles around (x, y)."""
    out = ""
    for k in range(n):
        a = k * 2.399 + seed
        rr = spread * math.sqrt((k + 0.5) / max(n, 1))
        out += soap_bubble(x + rr * math.cos(a), y - abs(rr * math.sin(a)) * 0.8 + 4 * math.sin(t * 3 + k),
                      size * (0.6 + 0.4 * ((k * 7) % 5) / 4))
    return out

# ---- new props for this episode ----
BLOCKC = ["#E24D4D", "#FFD93B", "#86CF6E", "#4FA3E0", "#F2A93B", "#E24D8A"]
def castle(x, y, s=1.0, t=0.0, build=1.0, spots=0.0):
    """A toy block castle (bottom at y): 3 blocks, then 2, then 1 and a flag. build 0..1 stacks it; spots 0..1 shows sneeze drops on it."""
    out = ""
    slots = [(-80, -40), (0, -40), (80, -40), (-40, -120), (40, -120), (0, -200)]
    shown = int(round(build * 6))
    for k, (bx, by) in enumerate(slots[:shown]):
        out += toy_block(bx, by, 1.0, BLOCKC[k], "ABCDEF"[k])
    if shown == 6:
        out += f'<path d="M0 -240 V-330" stroke="#7A5230" stroke-width="8"/><path d="M0 -330 L{60 + 6 * math.sin(t * 6):.0f} -312 L0 -294 Z" fill="#FF6FA8"/>'
    if spots > 0:
        for k in range(9):
            sx, sy = -110 + (k * 37) % 220, -230 + (k * 61) % 200
            out += f'<circle cx="{sx}" cy="{sy}" r="{9 + (k % 3) * 3}" fill="#7CC8F2" opacity="{0.8 * spots:.2f}" stroke="#4FA3E0" stroke-width="2"/>'
    return g(x, y, s, out)
def spray(x0, y0, dirx, u, t, n=16, L=420, spread=0.6, landed=False):
    """Sneeze drops flying out from (x0, y0) toward dirx (+1 right, -1 left). u 0..1 is how far they have gone."""
    if u <= 0: return ""
    out = ""
    for k in range(n):
        f = ((k * 0.618) % 1)
        a = (f - 0.5) * 2 * spread
        d = u * L * (0.35 + 0.65 * ((k * 0.43 + 0.29 * math.sin(k * 2.3)) % 1))
        x = x0 + dirx * d * math.cos(a)
        y = y0 + d * math.sin(a) + 40 * u * u
        r = 7 + (k % 3) * 4
        op = 0.85 if landed else 0.85 * (1 - 0.3 * u)
        out += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="#9FD8F7" opacity="{op:.2f}" stroke="#4FA3E0" stroke-width="2"/>'
    return out
def germ(x, y, s, t, k=0):
    """A small, friendly cartoon germ: a fuzzy blob with dot eyes."""
    col = ["#86CF6E", "#B38CE0", "#F2A93B"][k % 3]
    wob = 1 + 0.06 * math.sin(t * 6 + k)
    bumps = "".join(f'<circle cx="{34 * math.cos(i * 0.785):.0f}" cy="{34 * math.sin(i * 0.785):.0f}" r="10" fill="{col}"/>' for i in range(8))
    b = (bumps + f'<circle r="34" fill="{col}"/>'
         '<circle cx="-11" cy="-6" r="6" fill="#fff"/><circle cx="11" cy="-6" r="6" fill="#fff"/>'
         '<circle cx="-11" cy="-5" r="3" fill="#3A2414"/><circle cx="11" cy="-5" r="3" fill="#3A2414"/>'
         '<path d="M-8 10 Q0 16 8 10" stroke="#3A2414" stroke-width="3" fill="none" stroke-linecap="round"/>')
    return g(x, y + 6 * math.sin(t * 3 + k), s * wob, b)
def tissue(x, y, s=1.0, rot=0, puff=0.0):
    """A soft white tissue. puff 0..1 makes it billow out (a sneeze caught)."""
    p = 1 + 0.35 * puff
    b = (f'<path d="M-50 -40 Q-25 -55 0 -40 Q25 -55 50 -40 Q{58 * p:.0f} 0 50 40 Q25 55 0 40 Q-25 55 -50 40 Q{-58 * p:.0f} 0 -50 -40 Z" '
         'fill="#FFFFFF" stroke="#BFD6E8" stroke-width="5" stroke-linejoin="round"/>'
         '<path d="M-30 -10 Q0 0 30 -14 M-28 16 Q0 24 26 12" stroke="#DCE8F2" stroke-width="4" fill="none" stroke-linecap="round"/>')
    return g(x, y, s * p, b, rot=rot)
def tissue_box(x, y, s=1.0, full=True, t=0.0):
    b = ""
    if full:
        b += f'<path d="M-30 -60 Q-10 {-120 + 6 * math.sin(t * 3):.0f} 10 -100 Q30 -130 34 -60 Z" fill="#fff" stroke="#BFD6E8" stroke-width="5" stroke-linejoin="round"/>'
    b += ('<rect x="-100" y="-70" width="200" height="110" rx="14" fill="#7DC3E8" stroke="#3E8FBF" stroke-width="7"/>'
          '<ellipse cx="0" cy="-56" rx="50" ry="12" fill="#3E8FBF"/>'
          '<circle cx="-50" cy="0" r="12" fill="#fff" opacity="0.7"/><circle cx="0" cy="8" r="12" fill="#fff" opacity="0.7"/><circle cx="50" cy="0" r="12" fill="#fff" opacity="0.7"/>')
    return g(x, y, s, b)
def bin_(x, y, s=1.0, lid=0.0):
    """A pedal bin (bottom at y). lid 0..1 opens it."""
    b = ('<path d="M-80 -200 H80 L66 0 H-66 Z" fill="#86CF6E" stroke="#4E9A47" stroke-width="7" stroke-linejoin="round"/>'
         '<path d="M-40 -160 V-40 M0 -160 V-40 M40 -160 V-40" stroke="#4E9A47" stroke-width="6" opacity="0.6"/>'
         '<rect x="-30" y="-6" width="60" height="16" rx="6" fill="#4E9A47"/>')
    b += g(-90, -206, 1, '<rect x="0" y="-14" width="180" height="26" rx="12" fill="#6BB85A" stroke="#4E9A47" stroke-width="6"/><rect x="74" y="-30" width="32" height="18" rx="6" fill="#4E9A47"/>', rot=-70 * lid)
    return g(x, y, s, b)
def trunk_tip(x, y, s, lift, flip):
    tx, ty = lerp(70, 160, lift), lerp(120, -150, lift)
    return x + (-tx if flip else tx) * s, y + ty * s
def ear_spot(x, y, s, flip):
    return x + (40 if flip else -40) * s, y - 70 * s
def eye_spot(x, y, s, flip):
    return x + (-50 if flip else 50) * s, y - 80 * s
def elbow_arm(c=BROWN):
    """Mo's right arm bent so the crook of the elbow covers his nose and mouth (drawn over the head)."""
    return (f'<path d="M62 18 L-22 -46 L58 -112" stroke="{c}" stroke-width="26" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<circle cx="58" cy="-112" r="18" fill="{LIGHT}"/>')
ELBOW_ARMS = ((-95, 110), (62, 18))
def tickle(x, y, t):
    """Little wiggly lines by a tickly nose."""
    return "".join(f'<path d="M{x + 20 * k} {y - 10 * k:.0f} q10 {-8 + 3 * math.sin(t * 12 + k):.0f} 20 0 q10 8 20 0" stroke="#E24D8A" stroke-width="5" fill="none" stroke-linecap="round"/>' for k in range(3))
def arrow(x0, y0, x1, y1, col="#4FA3E0"):
    a = math.atan2(y1 - y0, x1 - x0)
    h1 = (x1 - 30 * math.cos(a - 0.5), y1 - 30 * math.sin(a - 0.5)); h2 = (x1 - 30 * math.cos(a + 0.5), y1 - 30 * math.sin(a + 0.5))
    return (f'<path d="M{x0:.0f} {y0:.0f} L{x1:.0f} {y1:.0f} M{h1[0]:.0f} {h1[1]:.0f} L{x1:.0f} {y1:.0f} L{h2[0]:.0f} {h2[1]:.0f}" '
            f'stroke="{col}" stroke-width="12" fill="none" stroke-linecap="round" stroke-dasharray="1 0"/>')
def note(x, y, s=1.0, col="#E24D8A"):
    return g(x, y, s, f'<ellipse cx="0" cy="0" rx="18" ry="13" fill="{col}" transform="rotate(-20)"/><path d="M16 -4 V-60 L40 -48" stroke="{col}" stroke-width="7" fill="none" stroke-linecap="round"/>')
def panel(x, y, w, h):
    return f'<rect x="{x - w / 2:.0f}" y="{y - h / 2:.0f}" width="{w}" height="{h}" rx="40" fill="#fff" opacity="0.9" stroke="#BFD6E8" stroke-width="6"/>'
def mo_sneeze_rot(t, a, b):
    """Head back on 'ah... ah...', then forward on 'choo!' between times a and b."""
    if t < a or t >= b + 0.4: return 0
    if t < b - 0.35: return -14 * ease((t - a) / max(0.1, b - 0.35 - a)) + 2 * math.sin(t * 10)
    return lerp(-14, 12, ease((t - (b - 0.35)) / 0.25)) if t < b else 12 * (1 - (t - b) / 0.4)

# ---- scenes ----
def s0(c):
    t = c.t
    out = room(t, rain=False)
    out += castle(540, 1560, 0.8, t)
    out += tissue_box(180, 1560, 0.7, True, t)
    for k in range(3):
        out += tissue(300 + 240 * k, 880 + 20 * math.sin(t * 3 + k), 0.6, 12 * math.sin(t * 2 + k))
    out += monkey(310, MOY - abs(math.sin(t * 3)) * 15, 1.05, "wave", "grin", look=8, blink=c.blink())
    out += tortoise(560, TY + 120, 0.42, flip=True, look=-6, blink=c.blink(2), headbob=bob(t, 3, 6))
    out += elephant(820, BY - 10, 0.7, "grin", flip=True, lift=0.5 + 0.2 * math.sin(t * 3), look=-8, blink=c.blink(1))
    return out
def s1(c):
    t = c.t
    out = room(t, rain=False)
    a0, a1 = c.st(2), c.en(2)
    build = c.u(0.2, c.en(0))
    spray_u = c.u(a1 - 0.1, a1 + 0.8)
    out += castle(600, 1560, 0.8, t, build=build, spots=c.u(a1 + 0.5, a1 + 0.9))
    out += tissue_box(150, 1590, 0.55, True, t)
    rot = mo_sneeze_rot(t, a0, a1 - 0.1)
    tickly = c.st(1) <= t < a1
    up = t >= c.st(4)
    out += monkey(330, MOY, 1.0, "up" if up else ("hug" if t < c.en(0) else "down"), "o" if tickly else ("grin" if up else "smile"),
                  rot=rot, op=c.op("MO"), look=(-4 if up else 10), blink=c.blink() and not tickly)
    if tickly: out += tickle(390, 1250, t)
    if a1 - 0.15 <= t < c.en(3):
        out += word(330, 900, "ACHOO!", 0.7 * c.u(a1 - 0.15, a1 + 0.1), "#E24D8A", -6)
    if t >= a1 - 0.1:
        out += spray(410, 1270, 1, spray_u, t, 18, 360, 0.5, landed=spray_u >= 1)
    if up:
        out += big_q(330, 820, "?", 0.45 + 0.04 * math.sin(t * 5)) + label(330, 640, "TO THE MOON?", 50, "#8B5A2B")
    surprised = t >= a1
    out += elephant(880, BY + 20 - (abs(math.sin(t * 6)) * 20 if t < c.en(0) else 0), 0.66, "o" if surprised and t < c.st(4) else "smile", flip=True,
                    lift=0.3 + 0.2 * math.sin(t * 2), look=-8, blink=c.blink(1.1))
    return out
def s2(c):
    t = c.t
    out = room(t, rain=False)
    arrive = c.u(0.1, c.st(0) + 1.2)
    tx = lerp(1250, 820, arrive)
    out += castle(560, 1580, 0.7, t, spots=1.0)
    if c.st(0) <= t < c.st(1):
        out += arrow(560, 1150, 560, 1330, "#4FA3E0")
    if c.st(1) <= t < c.st(3):
        p = c.u(c.st(1), c.st(1) + 0.4)
        out += panel(540, 620, 880, 440)
        out += word(540, 470, "TINY DROPS", 0.6 * p, "#4FA3E0")
        # a big cartoon nose and mouth sneezing out drops
        out += g(230, 660, p, '<circle r="70" fill="#F2CFA5" stroke="#C98B4F" stroke-width="6"/><ellipse cx="30" cy="-6" rx="24" ry="16" fill="#C98B4F" opacity="0.5"/>'
                               '<ellipse cx="34" cy="36" rx="18" ry="12" fill="#3A2414"/>')
        out += spray(300, 670, 1, ((t - c.st(1)) * 0.6) % 1, t, 20, 600, 0.35)
        if t >= c.st(2):
            for k in range(3):
                out += germ(560 + 150 * k, 640 + 40 * math.sin(k * 2), 0.9 * c.u(c.st(2) + 0.3 * k, c.st(2) + 0.3 * k + 0.4), t, k)
    worried = c.st(3) <= t < c.en(3)
    out += monkey(270, MOY, 1.0, ((-40, -60), (40, -60)) if worried else "down", "o" if worried and c.op("MO") == 0 else "smile",
                  op=c.op("MO"), look=10, blink=c.blink(), rot=(5 * math.sin(t * 6) if worried else 0))
    catch = t >= c.st(4)
    if catch:
        out += word(540, 700, "CATCH IT!", 0.65 * c.u(c.st(4), c.st(4) + 0.4), "#4E9A47") + sparkles(540, 700, t, 6, 260, 0.6)
    out += tortoise(tx, TY + 20, 0.5, flip=True, look=-6, op=c.op("TILLY"), blink=c.blink(0.4), walk=t * 8 if arrive < 1 else None,
                    headbob=bob(t, 6 if catch else 3, 8))
    return out
def s3(c):
    t = c.t
    out = room(t, rain=False)
    out += badge(540, 240, 1, "TISSUE", c.u(0.1, 0.6))
    out += tissue_box(540, 1590, 0.65, True, t)
    bx, by, bs = 640, BY + 20, 0.72
    on_eyes = c.st(1) <= t < c.st(4)
    on_trunk = t >= c.st(4)
    lift = lerp(0.3, 0.85, c.u(c.st(4), c.st(4) + 0.6)) if on_trunk else 0.3 + 0.1 * math.sin(t * 2)
    sneeze = c.st(5) <= t
    jump = abs(math.sin(t * 6)) * 20 if (c.st(2) <= t < c.en(2)) or t >= c.en(5) else 0
    out += elephant(bx, by - jump, bs, "grin" if c.st(2) <= t < c.en(2) or t >= c.en(5) else "smile", flip=True, lift=lift,
                    op=c.op("BONGO"), look=-8, blink=c.blink(1.1) and not on_eyes)
    # the tissue: out of the box (line 0), onto Bongo's eyes (lines 1-3), then the tip of his trunk
    ex, ey = eye_spot(bx, by - jump, bs, True)
    tx, ty = trunk_tip(bx, by - jump, bs, lift, True)
    if t < c.st(1):
        u = c.u(c.st(0) + 0.6, c.en(0))
        x, y = flyto(560, 1470, ex, ey, u, 160)
        if u > 0: out += tissue(x, y, 0.8, 20 * u)
    elif on_eyes:
        out += tissue(ex, ey, 1.0, -8 + 4 * math.sin(t * 4))
        if c.st(3) <= t: out += no_mark(ex - 120, ey - 120, 0.7 * c.u(c.st(3), c.st(3) + 0.3))
    else:
        u = c.u(c.st(4), c.st(4) + 0.6)
        x, y = lerp(ex, tx, u), lerp(ey, ty, u)
        puff = math.sin(math.pi * clamp((t - c.st(5)) / 0.6)) if sneeze else 0
        out += tissue(x - 10, y, 0.9, 0, puff)
        if sneeze:
            out += word(tx - 40, ty - 170, "CAUGHT IT!", 0.55 * c.u(c.st(5), c.st(5) + 0.3), "#4E9A47") + tick(tx + 170, ty, 0.7 * c.u(c.st(5) + 0.3, c.st(5) + 0.6))
    out += monkey(220, MOY + 20, 0.95, "up" if t >= c.en(5) else ("hug" if on_eyes else "down"), "grin" if on_eyes or t >= c.en(5) else "smile",
                  look=10, blink=c.blink(), rot=4 * math.sin(t * 3) if on_eyes else 0)
    out += tortoise(140, TY + 100, 0.4, flip=False, look=8, op=c.op("TILLY"), blink=c.blink(0.4), headbob=bob(t, 3, 6))
    return out
def s4(c):
    t = c.t
    out = room(t, rain=False)
    out += badge(540, 240, 2, "ELBOW", c.u(0.1, 0.6))
    out += tissue_box(800, 1600, 0.6, False, t)
    if t < c.en(0):
        out += big_q(800, 1380, "?", 0.4 + 0.04 * math.sin(t * 5))
    if c.st(1) <= t < c.st(3):
        p = c.u(c.st(1), c.st(1) + 0.4)
        out += panel(540, 640, 860, 420)
        # a big bent arm: the crook of the elbow is where the sneeze goes
        out += g(370, 680, p, f'<path d="M-120 80 L40 40 L-60 -110" stroke="{BROWN}" stroke-width="54" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
                               f'<circle cx="-60" cy="-110" r="36" fill="{LIGHT}"/>')
        out += arrow(560, 560, 440, 690, "#E24D8A") + label(680, 560, "ELBOW", 64, "#E24D8A")
        if t >= c.st(2):
            q = c.u(c.st(2), c.st(2) + 0.4)
            out += g(700, 740, q, f'<ellipse rx="56" ry="62" fill="{LIGHT}" stroke="{BROWN}" stroke-width="8"/>'
                                   + "".join(f'<rect x="{-48 + 26 * k}" y="-110" width="22" height="60" rx="11" fill="{LIGHT}" stroke="{BROWN}" stroke-width="6"/>' for k in range(4)))
            out += no_mark(800, 640, 0.8 * q) + germ(620, 820, 0.5 * q, t, 0) + germ(790, 830, 0.45 * q, t, 1)
    elbow = t >= c.st(3)
    a = c.st(4)
    sneeze_rot = 0
    if elbow:
        sneeze_rot = 10 if c.st(3) + 0.4 <= t < a + 0.6 else 0
    out += monkey(330, MOY, 1.0, ELBOW_ARMS if elbow and t < c.st(5) else ("wide" if t < c.st(1) else ("up" if t >= c.st(5) else "down")),
                  "grin" if t >= c.st(5) else "smile", rot=sneeze_rot if t < c.st(5) else 4 * math.sin(t * 4), op=c.op("MO") if not (elbow and t < c.st(5)) else 0,
                  look=10, blink=c.blink(), extra=elbow_arm() if elbow and t < c.st(5) else "")
    if a <= t < a + 1.0:
        out += word(330, 880, "ACHOO!", 0.6 * c.u(a, a + 0.2), "#E24D8A", -6)
    if t >= a + 0.6:
        out += tick(480, 1080, 0.8 * c.u(a + 0.6, a + 0.9))
    if t >= c.st(5):
        out += word(540, 700, "ACHOO ELBOW!", 0.6 * c.u(c.st(5), c.st(5) + 0.4), "#4E9A47") + sparkles(330, 1180, t, 5, 160, 0.6)
    out += elephant(620, BY + 40 - (abs(math.sin(t * 7)) * 25 if t >= c.st(5) else 0), 0.6, "grin" if t >= c.st(4) else "smile", flip=True,
                    lift=0.3 + 0.2 * math.sin(t * 2), look=-8, blink=c.blink(1.1))
    out += tortoise(900, TY + 20, 0.42, flip=True, look=-6, op=c.op("TILLY"), blink=c.blink(0.4), headbob=bob(t, 3, 6))
    return out
def s5(c):
    t = c.t
    out = room(t, rain=False)
    out += badge(540, 240, 3, "BIN IT", c.u(0.1, 0.6))
    BIN = (850, 1560)
    drop = c.u(c.st(4), c.st(4) + 0.8)
    lid = c.u(c.st(4) - 0.3, c.st(4)) * (1 - c.u(c.en(4) + 0.2, c.en(4) + 0.6))
    out += bin_(*BIN, 0.85, lid)
    bx, by, bs = 470, BY + 20, 0.72
    lift = 0.35 + 0.1 * math.sin(t * 2)
    happy = c.st(2) <= t < c.en(2) or t >= c.st(5)
    jump = abs(math.sin(t * 6)) * 20 if happy else 0
    out += elephant(bx, by - jump, bs, "grin" if happy else "smile", flip=False, lift=lift, op=c.op("BONGO"), look=8, blink=c.blink(1.1))
    tx, ty = trunk_tip(bx, by - jump, bs, lift, False)
    ex, ey = ear_spot(bx, by - jump, bs, False)
    if t < c.st(1):
        out += tissue(tx, ty - 10, 0.8, 0)
        if t >= c.st(0) + 0.4: out += arrow(tx + 60, ty - 30, BIN[0] - 60, BIN[1] - 230, "#4E9A47")
    elif t < c.st(4):
        u = c.u(c.st(1), c.st(1) + 0.7)
        x, y = flyto(tx, ty - 10, ex, ey, u, 80)
        out += tissue(x, y, 0.8, -20 * u)
        if c.st(3) <= t: out += arrow(ex + 40, ey - 60, BIN[0] - 60, BIN[1] - 230, "#4E9A47")
    elif drop < 1:
        x, y = flyto(ex, ey, BIN[0], BIN[1] - 190, drop, 260)
        out += tissue(x, y, 0.8 * (1 - 0.3 * drop), 200 * drop)
    if c.st(4) + 0.7 <= t < c.en(4) + 0.6:
        out += word(BIN[0], 1120, "PLOP!", 0.55 * c.u(c.st(4) + 0.7, c.st(4) + 0.9), "#4E9A47")
    if t >= c.st(5):
        for k in range(3):
            u = clamp((t - c.st(5)) / 1.4 - k * 0.15)
            if u < 1: out += f'<g opacity="{1 - u:.2f}">' + germ(BIN[0] - 70 + 70 * k, 1180 - 260 * u, 0.6, t, k) + '</g>'
        out += word(540, 640, "BYE-BYE, GERMS!", 0.55 * c.u(c.st(5), c.st(5) + 0.4), "#4E9A47")
    out += monkey(170, MOY + 20, 0.9, "up" if t >= c.st(5) else "down", "grin" if t >= c.st(4) else "smile", look=10, blink=c.blink(), rot=2 * math.sin(t * 2))
    out += tortoise(690, TY + 130, 0.38, flip=False, look=8, op=c.op("TILLY"), blink=c.blink(0.4), headbob=bob(t, 3, 6))
    return out
def s6(c):
    t = c.t
    out = room(t, rain=False)
    out += badge(540, 240, 4, "WASH HANDS", c.u(0.1, 0.6))
    SY = 1250
    water = c.u(c.st(1), c.st(1) + 0.5)
    scrub = t >= c.st(1) + 0.5
    # Mo stands behind the sink, scrubbing over the basin
    sp = 14 * math.sin(t * 14) if scrub else 0
    arms = ((-40 + sp, 90), (40 - sp, 90)) if scrub and t < c.st(5) else ("up" if t >= c.st(5) else "down")
    out += monkey(510, 1130, 0.95, arms, "grin" if t >= c.st(4) else "smile", op=c.op("MO"), look=0, blink=c.blink(), rot=(3 * math.sin(t * 7) if scrub else 0))
    out += sink(590, SY, water, t)
    out += soap(420, SY - 30, 0.8, abs(math.sin(t * 3)) if c.st(1) <= t < c.st(1) + 1.2 else 0)
    if scrub:
        out += foam(520, SY - 50, 10, t, 90, 26, 0)
        for k in range(8):
            ph = (t * 0.25 + k / 8) % 1
            out += soap_bubble(200 + (k * 113) % 700 + 30 * math.sin(t + k), lerp(1200, 500, ph), 16 + (k % 3) * 8, 0.8 * (1 - ph))
    # the twenty-second song
    if c.st(2) <= t < c.en(2):
        p = c.u(c.st(2), c.st(2) + 0.4)
        out += word(540, 470, "20 SECONDS", 0.6 * p, "#F2A93B")
        out += label(540, 640, "HAPPY BIRTHDAY x2", 52, "#E24D8A")
        out += "".join(note(280 + 260 * k, 760 + 20 * math.sin(t * 4 + k), 0.9 * p) for k in range(3))
    # Bongo on the left, trunk over the sink
    blift = 0.55 + 0.08 * math.sin(t * 3) if t >= c.st(3) else 0.35
    bj = abs(math.sin(t * 6)) * 18 if c.st(4) <= t < c.en(4) else 0
    out += elephant(190, BY + 10 - bj, 0.6, "grin" if t >= c.st(3) else "smile", flip=False, lift=blift, op=c.op("BONGO"), look=8, blink=c.blink(1.1))
    if t >= c.st(3):
        tx, ty = trunk_tip(190, BY + 10 - bj, 0.6, blift, False)
        out += foam(tx, ty + 10, 5, t, 40, 18, 2)
    if t >= c.st(4):
        out += sparkles(190, 1250, t, 5, 140, 0.7)
    if t >= c.st(5):
        out += word(540, 640, "SAFE CASTLE!", 0.55 * c.u(c.st(5), c.st(5) + 0.4), "#4E9A47")
    # Mum walks in from the right on line 0
    mx = lerp(1250, 890, c.u(0, c.st(0) + 0.8))
    out += mum(c, mx, MOY - 40, 1.0, arms=None if c.op("MUM") > 0 else ("offer" if t < c.st(2) else "hug"), flip=True, look=-10,
               walk=t * 9 if mx > 895 else None)
    out += tortoise(880, TY + 120, 0.38, flip=True, look=-6, op=c.op("TILLY"), blink=c.blink(0.4), headbob=bob(t, 3, 6))
    return out
def s7(c):
    t = c.t
    ans = t >= c.st(2)
    out = room(t, rain=False)
    if not ans:
        out += big_q(540, 560, "?", 1.0 + 0.1 * math.sin(t * 6))
        out += tissue_box(540, 820, 0.6, False, t)
        if c.st(1) <= t:
            out += "".join(f'<circle cx="{420 + 120 * k}" cy="960" r="{14 + 8 * abs(math.sin(t * 4 + k)):.0f}" fill="#fff" stroke="#BFD6E8" stroke-width="4"/>' for k in range(3))
    else:
        pop = c.u(c.st(2), c.st(2) + 0.4)
        out += word(540, 560, "ELBOW!", 0.75 + 0.25 * pop, "#4E9A47") + confetti(t, 14, 0.3)
    think = c.st(1) <= t < c.st(2)
    if ans:
        out += monkey(540, 1300, 1.2, ELBOW_ARMS, "grin", look=6, blink=c.blink(), rot=6 * math.sin(t * 3), extra=elbow_arm())
    else:
        out += monkey(540, 1300, 1.2, "hug" if think else "wave", "grin", op=c.op("MO"), look=6 * math.sin(t * 2), rot=8 * math.sin(t * 3) if think else 0, blink=c.blink())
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
