"""Scene animations for episode 13: Mo and the Sleepy Steps. Each function draws one scene at time c.t (seconds)."""
import math
from rig import *

# ---- shared helpers (from earlier episodes) ----
MUMC = "#7A4E26"
FLOOR = 1180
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
def heart(x, y, s=1.0, col="#FF6FA8"):
    return g(x, y, s, f'<path d="M0 30 C-60 -10 -40 -60 0 -30 C40 -60 60 -10 0 30 Z" fill="{col}"/>')
def thought(x, y, s, body, tail=-1):
    b = ('<g fill="#fff" stroke="#BFD6E8" stroke-width="10"><circle cx="-130" cy="0" r="85"/><circle cx="130" cy="0" r="85"/><circle cx="-60" cy="-80" r="95"/><circle cx="65" cy="-80" r="95"/><circle cx="-55" cy="70" r="95"/><circle cx="60" cy="70" r="95"/>'
         f'<circle cx="{120 * tail}" cy="205" r="28"/><circle cx="{165 * tail}" cy="265" r="16"/></g><ellipse rx="185" ry="135" fill="#fff"/>')
    return g(x, y, s, b + body)
def sock(x, y, s=1.0, rot=0):
    b = ('<path d="M-40 -90 H30 V10 Q34 30 70 40 Q100 52 88 78 Q78 92 40 88 L-10 78 Q-40 68 -40 30 Z" fill="#FF6FA8" stroke="#C94B80" stroke-width="6" stroke-linejoin="round"/>'
         '<path d="M-40 -60 H30 M-40 -25 H30 M-40 10 H30" stroke="#fff" stroke-width="12"/><rect x="-46" y="-104" width="82" height="28" rx="12" fill="#FFD93B" stroke="#E0A800" stroke-width="5"/>')
    return g(x, y, s, b, rot=rot)
def tilly(c, x, y, s=0.5, flip=False, **k):
    return tortoise(x, y, s, flip=flip, look=k.pop("look", 7), op=c.op("TILLY"), blink=c.blink(0.4), headbob=bob(c.t, k.pop("f", 3), 6), **k)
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
def pillow(x, y, s=1.0, col="#FFD93B", rot=0):
    return g(x, y, s, f'<path d="M-90 -50 Q0 -70 90 -50 Q110 0 90 50 Q0 70 -90 50 Q-110 0 -90 -50 Z" fill="{col}" stroke="#3A2414" stroke-opacity="0.25" stroke-width="6"/>'
                      '<circle r="8" fill="#fff" opacity="0.6"/>', rot=rot)
def toothbrush(x, y, s=1.0, rot=0, paste=0.0, col="#4FA3E0"):
    """A toothbrush whose bristle head is centred on (x, y); the handle points along +x."""
    b = (f'<rect x="30" y="-12" width="190" height="24" rx="12" fill="{col}" stroke="#2E78B5" stroke-width="4"/>'
         f'<rect x="-45" y="-14" width="90" height="26" rx="10" fill="{col}" stroke="#2E78B5" stroke-width="4"/>'
         + "".join(f'<rect x="{-40 + 14 * k}" y="-46" width="10" height="34" rx="4" fill="#fff" stroke="#BFD6E8" stroke-width="2"/>' for k in range(6)))
    if paste > 0:
        b += f'<g transform="translate(0,-48) scale({paste:.2f})"><path d="M-30 0 Q-34 -22 -10 -20 Q-6 -40 14 -30 Q34 -32 30 -8 Q40 4 24 4 H-24 Q-40 4 -30 0 Z" fill="#E8F8FF" stroke="#7CC8F2" stroke-width="4"/><path d="M-16 -10 Q0 -16 14 -10" stroke="#7CC8F2" stroke-width="4" fill="none"/></g>'
    return g(x, y, s, b, rot=rot)

# ---- new props for this episode ----
MOY = 1340
def room(t, dim=0.0, wy=0):
    """Mo's bedroom at night: a wall, a wooden floor and a window with the moon outside. dim 0..1 turns the lights low; wy moves the window down (None: no window)."""
    out = f'<rect width="{W}" height="{FLOOR}" fill="#C9D6F2"/>'
    out += "".join(star(70 + 135 * k, 90 + 235 * j + (110 if k % 2 else 0), 0.35, "#DDE6F8").replace("#E0A800", "#DDE6F8") for k in range(8) for j in range(5))
    out += f'<rect y="{FLOOR}" width="{W}" height="{H - FLOOR}" fill="#C99A6B"/>' + "".join(f'<path d="M0 {y} H1080" stroke="#B5845A" stroke-width="5"/>' for y in range(FLOOR + 90, 1920, 110))
    out += f'<rect y="{FLOOR - 30}" width="{W}" height="34" fill="#9C6B3C"/>'
    if wy is None: return out + shade(dim)
    out += f'<g transform="translate(0,{wy})">'
    out += '<rect x="680" y="380" width="320" height="340" rx="16" fill="#26356E" stroke="#9C6B3C" stroke-width="18"/>'
    out += "".join(f'<circle cx="{x}" cy="{y}" r="{5 + 2 * math.sin(t * 3 + x):.1f}" fill="#fff"/>' for x, y in [(730, 440), (770, 640), (900, 660), (950, 560), (735, 545)])
    out += '<circle cx="905" cy="475" r="48" fill="#FFF4C2"/><circle cx="888" cy="462" r="9" fill="#EEDF9C"/><circle cx="920" cy="492" r="7" fill="#EEDF9C"/><path d="M840 380 V720 M680 550 H1000" stroke="#9C6B3C" stroke-width="12"/></g>'
    return out + shade(dim)
def shade(dim):
    return f'<rect width="{W}" height="{H}" fill="#17214D" opacity="{0.5 * dim:.2f}"/>' if dim > 0 else ""
def nightcap(x, y, s, t, col="#4FA3E0"):
    """A floppy night cap; (x, y) is the middle of its brim."""
    sw = 8 * math.sin(t * 2.5)
    return g(x, y, s, f'<path d="M-66 0 Q-50 -100 20 -96 Q100 -90 {118 + sw:.0f} 6 Q80 -46 62 0 Z" fill="{col}" stroke="#2E78B5" stroke-width="5" stroke-linejoin="round"/>'
                      f'<circle cx="{118 + sw:.0f}" cy="14" r="20" fill="#fff" stroke="#BFD6E8" stroke-width="4"/><rect x="-76" y="-16" width="150" height="34" rx="17" fill="#fff" stroke="#BFD6E8" stroke-width="4"/>')
def pj_top(col="#4FA3E0"):
    """A striped pyjama shirt, drawn over Mo's body."""
    return (f'<path d="M-62 22 Q0 2 62 22 Q78 70 60 124 Q0 146 -60 124 Q-78 70 -62 22 Z" fill="{col}" stroke="#2E78B5" stroke-width="5"/>'
            '<path d="M-68 52 Q0 38 68 52 M-70 82 Q0 70 70 82 M-65 110 Q0 104 65 110" stroke="#fff" stroke-width="8" fill="none" opacity="0.75"/>'
            '<circle cy="36" r="6" fill="#FFD93B"/><circle cy="64" r="6" fill="#FFD93B"/><circle cy="96" r="6" fill="#FFD93B"/>')
def mo(c, x, y, s=1.0, arms="down", face="smile", pj=False, **k):
    ex = k.pop("extra", "") + ((pj_top() + nightcap(0, -140, 0.95, c.t)) if pj else "")
    return monkey(x, y, s, arms, face, op=c.op("MO"), look=k.pop("look", 8), blink=k.pop("blink", c.blink()), extra=ex, **k)
def ears(wig=0.0):
    """Pyjama trousers worn on the head: two striped legs flopping up like bunny ears."""
    out = ""
    for sx, a in ((-34, -14 - wig), (34, 14 + wig)):
        out += (f'<g transform="translate({sx},0) rotate({a:.1f})"><rect x="-30" y="-190" width="60" height="200" rx="16" fill="#FF6FA8" stroke="#C94B80" stroke-width="5"/>'
                '<path d="M-28 -150 H28 M-28 -110 H28 M-28 -70 H28 M-28 -30 H28" stroke="#fff" stroke-width="10" opacity="0.8"/></g>')
    return out + '<path d="M-76 22 Q0 -34 76 22 L70 -12 Q0 -62 -70 -12 Z" fill="#FF6FA8" stroke="#C94B80" stroke-width="5" stroke-linejoin="round"/>'
def bongo(c, x, y, s=0.75, face="smile", flip=False, hat="", legs=False, **k):
    """Bongo, with an optional hat ('ears' or 'cap') and pyjama trousers on his legs."""
    b = elephant(0, 0, 1, face, op=c.op("BONGO"), blink=k.pop("blink", c.blink(1.1)), **k)
    if legs:
        b += ('<path d="M-126 118 Q-30 150 76 118 V190 H18 V166 H8 V190 H-42 V166 H-64 V190 H-122 Z" fill="#FF6FA8" stroke="#C94B80" stroke-width="5" stroke-linejoin="round"/>'
              '<path d="M-120 146 Q-30 172 72 146" stroke="#fff" stroke-width="9" fill="none" opacity="0.8"/>')
    if hat == "ears": b += g(40, -112, 0.95, ears(4 * math.sin(c.t * 6)))
    if hat == "cap": b += nightcap(36, -118, 0.95, c.t, "#FF6FA8")
    return g(x, y, s, b, flip)
def net(x, y, s=1.0, rot=0, inside=""):
    """A butterfly net; (x, y) is the hand end of the pole."""
    b = ('<path d="M0 30 V-200" stroke="#9C6B3C" stroke-width="16" stroke-linecap="round"/>'
         '<path d="M-80 -270 Q-70 -110 20 -90 Q90 -130 80 -270 Z" fill="#fff" opacity="0.65"/><path d="M-50 -270 L10 -95 M0 -270 L20 -95 M50 -270 L30 -95 M-74 -220 H76 M-60 -165 H62" stroke="#BFD6E8" stroke-width="5"/>'
         + inside + '<ellipse cy="-270" rx="82" ry="24" fill="none" stroke="#4E9A47" stroke-width="12"/>')
    return g(x, y, s, b, rot=rot)
def tablet(x, y, s=1.0, on=1.0, t=0.0, rot=0, sleepy=False):
    """A tablet with a bright game on it (on=1), or a dark screen (on=0) that can wear a sleepy face."""
    b = '<rect x="-130" y="-90" width="260" height="180" rx="22" fill="#3B3B4F"/><rect x="-110" y="-72" width="220" height="144" rx="8" fill="#17214D"/>'
    if on > 0:
        j = abs(math.sin(t * 6)) * 40
        b += (f'<g opacity="{on:.2f}"><rect x="-110" y="-72" width="220" height="144" rx="8" fill="#9FF0FF"/><rect x="-110" y="42" width="220" height="30" fill="#62B255"/>'
              f'<circle cx="-40" cy="{24 - j:.0f}" r="20" fill="#E24D4D"/><rect x="{30 - 30 * math.sin(t * 2):.0f}" y="6" width="34" height="36" fill="#F2A93B"/></g>')
        b += star(70, -44, 0.5)
    if sleepy:
        b += '<path d="M-50 -10 Q-34 4 -18 -10 M18 -10 Q34 4 50 -10 M-16 26 Q0 38 16 26" stroke="#9FDCFF" stroke-width="7" fill="none" stroke-linecap="round"/>'
    return g(x, y, s, b, rot=rot)
def glow(x, y, r, on, col="#9FF0FF"):
    return "".join(f'<circle cx="{x}" cy="{y}" r="{r * k:.0f}" fill="{col}" opacity="{0.16 * on:.2f}"/>' for k in (1.0, 0.75, 0.5)) if on > 0 else ""
def cot_back(x, y, s=1.0):
    return g(x, y, s, '<path d="M-190 60 V-120 Q-190 -150 -160 -150 H-130 V60 Z" fill="#9C6B3C" stroke="#7A5230" stroke-width="6"/><rect x="-170" y="-20" width="350" height="80" rx="20" fill="#fff" stroke="#BFD6E8" stroke-width="5"/>') + pillow(x - 80 * s, y - 40 * s, 0.75 * s, "#FFF5D6")
def quilt(x, y, w, h, t=0.0, a=0.0):
    """A patchwork quilt, top edge at y; a makes it rise and fall with slow breathing."""
    r = a * math.sin(t * 1.8)
    out = f'<path d="M{x} {y + 20} Q{x + w / 2} {y - 24 - r:.1f} {x + w} {y + 20} V{y + h} H{x} Z" fill="#6C7FD0" stroke="#4B5CA0" stroke-width="7" stroke-linejoin="round"/>'
    n = max(2, w // 130)
    for i in range(n):
        for j in range(max(1, int(h // 120))):
            out += star(x + w * (i + 0.5) / n, y + min(80, h * 0.6) + 120 * j - r * 0.5, min(0.75, h / 170), ["#FFD93B", "#FF9CC2", "#9FDCFF"][(i + j) % 3])
    return out + f'<path d="M{x} {y + 20} Q{x + w / 2} {y - 24 - r:.1f} {x + w} {y + 20}" stroke="#fff" stroke-width="30" fill="none" stroke-linecap="round"/>'
def bed_back(x, y, w=820):
    """A big bed seen from its foot: headboard and pillows. (x, y) is the headboard's top-left."""
    return (f'<path d="M{x} {y + 520} V{y + 80} Q{x} {y} {x + 80} {y} H{x + w - 80} Q{x + w} {y} {x + w} {y + 80} V{y + 520} Z" fill="#9C6B3C" stroke="#7A5230" stroke-width="9"/>'
            + pillow(x + w * 0.27, y + 210, 1.75, "#FFF5D6") + pillow(x + w * 0.73, y + 210, 1.75, "#FFF5D6"))
def bedside_lamp(x, y, on, s=1.0):
    return glow(x, y - 170, 230 * s, on, "#FFE066") + g(x, y, s, '<rect x="-70" y="0" width="140" height="190" rx="10" fill="#B5813F" stroke="#7A5230" stroke-width="6"/><circle cy="70" r="10" fill="#F2C14E"/><path d="M-70 110 H70" stroke="#7A5230" stroke-width="6"/><rect x="-10" y="-110" width="20" height="100" fill="#8C97A5"/><ellipse cy="-6" rx="44" ry="14" fill="#8C97A5"/>'
                      f'<path d="M-76 -100 L-46 -210 H46 L76 -100 Z" fill="{"#FFE066" if on > 0.4 else "#B9A668"}" stroke="#E0A800" stroke-width="6" stroke-linejoin="round"/>')
def biscuit(x, y, s=1.0, rot=0):
    return g(x, y, s, '<circle r="50" fill="#D9A25F" stroke="#A8743A" stroke-width="6"/>' + "".join(f'<circle cx="{a}" cy="{b}" r="8" fill="#6B3E12"/>' for a, b in [(-20, -18), (16, -24), (26, 12), (-6, 8), (-26, 22), (8, 32)]), rot=rot)
def sleep_puff(x, y, s, t):
    """'Sleep' as a soft little cloud with closed eyes."""
    return g(x, y + 10 * math.sin(t * 2), s, '<g fill="#fff" stroke="#BFD6E8" stroke-width="8"><circle cx="-60" r="48"/><circle cx="60" r="48"/><circle cy="-30" r="62"/><circle cy="22" r="52"/></g><ellipse rx="86" ry="44" fill="#fff"/>'
             '<path d="M-36 -8 Q-24 4 -12 -8 M12 -8 Q24 4 36 -8 M-10 18 Q0 28 10 18" stroke="#3A2414" stroke-width="6" fill="none" stroke-linecap="round"/><circle cx="-44" cy="12" r="9" fill="#F4A6A6" opacity="0.7"/><circle cx="44" cy="12" r="9" fill="#F4A6A6" opacity="0.7"/>')
def zzz(x, y, t, s=1.0):
    out = ""
    for k in range(3):
        ph = (t * 0.35 + k / 3) % 1
        out += f'<g opacity="{math.sin(math.pi * ph):.2f}">' + label(x + 70 * ph * s + 10 * math.sin(t * 2 + k), y - 190 * ph * s, "Z", int((40 + 40 * ph) * s), "#4FA3E0") + '</g>'
    return out
def brain(x, y, s=1.0):
    return g(x, y, s, '<g fill="#F7B8C8" stroke="#D98AA0" stroke-width="7"><circle cx="-38" cy="-16" r="42"/><circle cx="38" cy="-16" r="42"/><circle cx="-30" cy="28" r="36"/><circle cx="30" cy="28" r="36"/></g><rect x="-34" y="-36" width="68" height="72" fill="#F7B8C8"/><path d="M0 -50 V54 M-52 -14 Q-34 -30 -20 -8 M52 -14 Q34 -30 20 -8 M-44 30 Q-28 14 -14 32 M44 30 Q28 14 14 32" stroke="#D98AA0" stroke-width="7" fill="none" stroke-linecap="round"/>')
def clock(x, y, s, u):
    """A clock whose big hand goes once round as u runs 0..1 (one hour, 7 to 8)."""
    a, b = math.radians(360 * u - 90), math.radians(210 + 30 * u - 90)
    return g(x, y, s, '<circle r="110" fill="#fff" stroke="#4FA3E0" stroke-width="14"/>' + "".join(f'<circle cx="{88 * math.cos(k * math.pi / 6):.0f}" cy="{88 * math.sin(k * math.pi / 6):.0f}" r="6" fill="#3A2414"/>' for k in range(12))
             + f'<path d="M0 0 L{74 * math.cos(a):.0f} {74 * math.sin(a):.0f}" stroke="#E24D4D" stroke-width="10" stroke-linecap="round"/><path d="M0 0 L{48 * math.cos(b):.0f} {48 * math.sin(b):.0f}" stroke="#3A2414" stroke-width="13" stroke-linecap="round"/><circle r="11" fill="#3A2414"/>')
def bubbles(x, y, t, n=6):
    return "".join(f'<circle cx="{x + 60 * math.sin(k * 2.1 + t):.0f}" cy="{y - 130 * ((t * 0.6 + k / n) % 1):.0f}" r="{8 + 3 * (k % 3)}" fill="#E8F8FF" stroke="#7CC8F2" stroke-width="3" opacity="0.9"/>' for k in range(n))

# ---- scenes ----
def s0(c):
    t = c.t
    a = 12 * math.sin(t * 3)
    out = room(t, wy=330) + sleep_puff(230, 860, 0.95, t) + zzz(310, 850, t, 0.7)
    out += bongo(c, 800, 1370, 0.8, "grin", True, "cap", lift=0.4 + 0.2 * math.sin(t * 3), look=-6)
    out += net(410, 1250, 0.95, 24 + a)
    out += mo(c, 260, MOY - abs(math.sin(t * 3)) * 15, 1.05, ((-95, 110), (138, -85)), "grin", pj=True)
    return out + tilly(c, 480, 1530, 0.45)
def s1(c):
    t = c.t
    sw = c.st(2)
    out = room(t)
    swing = c.u(sw, sw + 0.45)
    caught = t >= sw + 0.35
    if t < c.st(1): x, arms, rot = 260 + 90 * math.sin(t * 2.2), "down", 0
    else: x, arms, rot = 260, ((-95, 110), (138, -60 + 60 * swing)), lerp(-8 + 10 * math.sin(t * 5), 52, swing)
    out += bongo(c, 870, 1330 - (abs(math.sin(t * 7)) * 20 if t >= c.st(5) else 0), 0.72, "smile", True, lift=0.7 if t >= c.st(5) else 0.35 + 0.1 * math.sin(t * 3), look=-6)
    # the sock flies past, then lands in the net
    if c.st(1) + 0.4 <= t and not caught:
        u = clamp((t - c.st(1) - 0.4) / (sw + 0.35 - c.st(1) - 0.4))
        out += sock(lerp(1150, 640, u), 1110 - 120 * math.sin(math.pi * u), 0.6, 200 * u)
    if t >= c.st(1) - 0.2:
        p = c.u(c.st(1) - 0.2, c.st(1) + 0.2)
        hy = MOY + (-60 + 60 * swing) * 1.05
        out += net(x + 146, hy, 0.95 * max(p, 0.01), rot, sock(-4, -190, 0.62, -20) if caught else "")
    talk3 = t >= c.st(3)
    out += mo(c, x, MOY, 1.05, arms, "o" if caught and not talk3 else "smile", walk=t * 10 if t < c.st(1) else None, rot=3 * math.sin(t * 8) if t < c.st(1) else 0)
    out += tilly(c, lerp(-250, 380, c.u(c.st(2), c.st(3) + 0.3)), 1530, 0.55, walk=t * 9 if c.st(2) < t < c.st(3) + 0.3 else None)
    if t < c.st(1): out += word(390, 900, "WIDE AWAKE!", 0.75 * c.u(1.0, 1.4), "#F2A93B", -4)
    if sw <= t < c.st(3): out += word(560, 840, "SWISH!", 0.9 * c.u(sw, sw + 0.25), "#4FA3E0", -6)
    if c.st(4) <= t < c.st(5):
        u = c.u(c.st(4), c.en(4))
        out += sleep_puff(lerp(1000, 520, u), lerp(620, 850, u), 1.0, t) + sparkles(lerp(1000, 520, u), lerp(620, 850, u), t, 6, 170, 0.8)
    if t >= c.st(5):
        p = c.u(c.st(5), c.st(5) + 0.35)
        out += "".join(biscuit(340 + 170 * k, 860 + 14 * math.sin(t * 4 + k), 1.0 * p, 20 * math.sin(t * 2 + k)) for k in range(3))
    return out
def s2(c):
    t = c.t
    out = room(t)
    m = c.u(c.st(0) + 0.8, c.st(1) + 0.4)
    out += mum(c, lerp(1260, 880, m), 1290, 1.05, flip=True, walk=t * 10 if 0 < m < 1 else None, arms="offer" if c.op("MUM") else "down")
    out += mo(c, 190, MOY, 1.0, "wide" if t < c.en(0) else "hug", "smile", rot=4 * math.sin(t * 3) if t < c.en(0) else 0)
    if t < c.st(1): out += big_q(400, 860, "?", 0.95 * c.u(0.3, 0.7) + 0.04 * math.sin(t * 6))
    if c.st(1) <= t < c.st(2):
        d = c.en(1) - c.st(1)
        p1, p2 = c.u(c.st(1) + d * 0.42, c.st(1) + d * 0.42 + 0.35), c.u(c.st(1) + d * 0.72, c.st(1) + d * 0.72 + 0.35)
        out += f'<rect x="60" y="390" width="580" height="420" rx="40" fill="#fff" opacity="{0.93 * p1:.2f}" stroke="#BFD6E8" stroke-width="6"/>'
        gr = 0.36 + 0.3 * c.u(c.st(1) + d * 0.45, c.st(1) + d * 0.7)
        out += g(205, 600, p1, monkey(0, 90 - 185 * gr, gr, "up", "grin") + f'<path d="M120 90 V-70 M95 -40 L120 -74 L145 -40" stroke="#4E9A47" stroke-width="13" fill="none" stroke-linecap="round" stroke-linejoin="round"/>' + label(0, 165, "GROW", 56))
        out += g(490, 600, p2, brain(0, 0, 1.0 + 0.06 * math.sin(t * 5)) + label(0, 165, "LEARN", 56)) + sparkles(490, 600, t, 6, 110, p2)
    # Bongo practises "falling" onto a heap of pillows
    flop = c.en(2) - 0.55
    out += pillow(560, 1560, 1.35, "#9FDCFF") + pillow(480, 1520, 1.1, "#FFD93B", -8) + pillow(640, 1515, 1.1, "#FF9CC2", 8)
    worry = c.st(2) <= t < flop
    hop = math.sin(math.pi * clamp((t - flop) / 0.55)) * 130
    out += bongo(c, 560, 1350 - hop + (14 * math.sin(t * 9) * math.exp(-2 * (t - flop - 0.55)) if t > flop + 0.55 else 0), 0.68, "o" if worry else "grin", True, lift=0.9 if t >= flop else 0.35 + 0.15 * math.sin(t * (9 if worry else 3)), look=-6)
    out += tilly(c, lerp(-250, 180, c.u(c.st(2), c.st(3))), 1540, 0.5, walk=t * 9 if c.st(2) < t < c.st(3) else None)
    if flop + 0.4 <= t < c.st(3) + 1.0: out += word(560, 1020, "BOING!", 0.8 * c.u(flop + 0.4, flop + 0.6), "#F2A93B", -5)
    if t >= c.st(3) + 1.0:
        for k in range(4):
            q = c.u(c.st(3) + 1.2 + 0.3 * k, c.st(3) + 1.5 + 0.3 * k)
            out += big_q(190 + 155 * k, 800 - 75 * k, str(k + 1), 0.55 * q, ["#4FA3E0", "#4E9A47", "#F2A93B", "#E24D8A"][k])
    return out
def s3(c):
    t = c.t
    out = room(t) + badge(540, 240, 1, "SCREENS OFF", c.u(0.1, 0.6))
    tuck = t >= c.st(3) - 0.1
    if not tuck:
        out += glow(330, 1310, 330, 1.0)
        play = t < c.st(2)
        out += mo(c, 330, MOY, 1.1, ((-85, 50), (85, 50)), "grin", look=0, rot=3 * math.sin(t * 6) if play else 0)
        out += tablet(330, 1410, 0.85, 1.0, t, 3 * math.sin(t * 6))
        out += tilly(c, 770, 1510, 0.75, flip=True)
        if t < c.st(1): out += g(300, 850, c.u(1.3, 1.7), clock(0, 0, 1.25, c.u(1.6, c.en(0) + 0.1)) + label(0, 205, "1 HOUR", 66))
        elif t < c.st(2): out += word(330, 900, "BEEP BOOP!", 0.75 * c.u(c.st(1), c.st(1) + 0.3), "#E24D4D", 4 * math.sin(t * 8))
        else:
            p = c.u(c.st(2), c.st(2) + 0.4)
            out += thought(340, 780, 1.05 * p, brain(0, 0, 1.0 + 0.1 * abs(math.sin(t * 7))) + '<circle cx="-28" cy="-8" r="19" fill="#fff"/><circle cx="28" cy="-8" r="19" fill="#fff"/><circle cx="-28" cy="-8" r="9" fill="#3A2414"/><circle cx="28" cy="-8" r="9" fill="#3A2414"/><ellipse cy="28" rx="11" ry="13" fill="#3A2414"/>' + sparkles(0, 0, t * 2, 6, 125))
        return out
    # the tablet goes to bed in a tiny cot in the living room
    lay = c.u(c.st(3) + 0.2, c.st(3) + 1.4)
    out = f'<rect width="{W}" height="{FLOOR}" fill="#F6E3C4"/>' + "".join(f'<rect x="{x}" width="40" height="{FLOOR}" fill="#EED6B0" opacity="0.6"/>' for x in range(20, 1080, 120))
    out += f'<rect y="{FLOOR}" width="{W}" height="{H - FLOOR}" fill="#C99A6B"/><rect y="{FLOOR - 30}" width="{W}" height="34" fill="#9C6B3C"/>'
    out += '<rect x="700" y="420" width="240" height="190" rx="10" fill="#FFF8E6" stroke="#B5813F" stroke-width="12"/>' + banana(820, 520, 1.0, -10)
    out += badge(540, 240, 1, "SCREENS OFF")
    out += cot_back(740, 1400, 1.35)
    out += tablet(lerp(330, 745, lay), lerp(1340, 1335, lay) - 90 * math.sin(math.pi * lay), 0.95, 1 - c.u(c.st(3), c.st(3) + 0.6), t, 0, sleepy=t > c.st(3) + 0.6)
    q = c.u(c.st(3) + 1.4, c.st(3) + 2.1)
    if q > 0: out += quilt(545, lerp(1500, 1385, q), 430, lerp(30, 145, q), t, 5)
    out += mo(c, 280, MOY, 1.1, pose(((-85, 40), (110, 10)), "wave" if t >= c.st(4) else ((-85, 40), (150, 20)), c.u(c.st(3) + 1.4, c.st(3) + 1.8) if t < c.st(4) else c.u(c.st(4), c.st(4) + 0.3)), "grin", rot=4 * math.sin(t * 4) if t >= c.st(4) else 0)
    if t >= c.st(4) - 0.3: out += zzz(830, 1210, t) + "".join(heart(620 + 70 * k, 1080 - 80 * ((t * 0.5 + k / 3) % 1), 0.6) for k in range(2))
    return out
def s4(c):
    t = c.t
    out = room(t) + badge(540, 240, 2, "PJs + BRUSH", c.u(0.1, 0.6))
    pj = t >= c.st(0) + 1.5
    brush = t >= c.st(0) + 2.6
    osc = 12 * math.sin(t * 14) if brush and t < c.st(3) else 0
    arms = ((-95, 110), (112 + osc, -20)) if brush else ("up" if t < c.st(0) + 1.5 else "wide")
    out += mo(c, 250, MOY, 1.12, arms, "grin", pj=pj, look=8)
    if brush:
        out += toothbrush(250 + osc, MOY - 40 + 6 * math.cos(t * 14), 0.62, 6, 0.6)
        if t < c.st(3): out += bubbles(400, MOY - 100, t)
    if c.st(0) + 1.3 <= t < c.st(0) + 2.1: out += sparkles(250, 1330, t, 10, 190)
    if c.st(1) <= t < c.st(2): out += word(330, 860, "SCRUB SCRUB!", 0.75 * c.u(c.st(1), c.st(1) + 0.3), "#4FA3E0", 3 * math.sin(t * 8))
    on, legs = t >= c.st(2) + 0.9, t >= c.st(4) + 1.6
    jump = abs(math.sin(t * 7)) * 30 if c.st(3) <= t < c.st(4) or legs else 0
    out += bongo(c, 780, 1360 - jump, 0.85, "grin", True, "ears" if on and not legs else ("cap" if legs else ""), legs, lift=0.75 if c.st(3) <= t < c.st(4) else 0.35 + 0.15 * math.sin(t * 3), look=-6)
    if not on and t >= c.st(2): out += g(746, lerp(700, 1265, c.u(c.st(2), c.st(2) + 0.9)), 0.81, ears())
    if c.st(3) <= t < c.st(4): out += word(700, 880, "BUNNY!", 0.85 * c.u(c.st(3) + 0.5, c.st(3) + 0.8), "#E24D8A", 5 * math.sin(t * 6))
    if t >= c.st(4) + 1.4 and t < c.st(4) + 2.4: out += sparkles(790, 1450, t, 10, 190)
    return out + tilly(c, 480, 1545, 0.45, flip=t < c.st(2))
def s5(c):
    t = c.t
    out = room(t, 0.15) + badge(540, 240, 3, "QUIET BOOK", c.u(0.1, 0.6))
    out += bedside_lamp(985, 1190, 1.0, 0.9)
    out += armchair_back(740, 1310, 1.1)
    out += mum(c, 740, 1250, 1.0, flip=True, arms=((-70, 100), (70, 100)), look=-4 if c.op("MUM") else 4)
    out += armchair_front(740, 1310, 1.1) + book(740, 1355 + 4 * math.sin(t * 2), 0.95, 0, "#E24D4D")
    yawn = c.st(4) <= t
    ya = math.sin(math.pi * clamp((t - c.st(4) - 0.2) / 1.7)) if yawn else 0
    out += mo(c, 200, 1370, 0.95 + 0.05 * ya, pose("hug", ((-150, -70), (150, -70)), ya) if ya > 0.05 else "hug", "o" if ya > 0.2 else "smile", pj=True, blink=ya > 0.4 or c.blink(), rot=2 * math.sin(t * 1.5))
    out += bongo(c, 445, 1465, 0.62, "smile", False, "cap", True, lift=0.6 if c.st(2) <= t < c.st(3) else 0.25 + 0.08 * math.sin(t * 2), look=6)
    out += tilly(c, 760, 1555, 0.42, flip=True)
    if c.st(1) <= t < c.st(4):
        p = c.u(c.st(1) + 0.3, c.st(1) + 0.8)
        inner = sleep_puff(0, 20, 1.05, t)
        if t >= c.st(2): inner = sleep_puff(-20, 20, 1.0, t) + (biscuit(105, 10, 0.6 * c.u(c.st(2), c.st(2) + 0.3), 20 * math.sin(t * 3)) if t < c.st(3) + 1.6 else toothbrush(-20 + 14 * math.sin(t * 12), 64, 0.5, 8, 0.5))
        out += thought(340, 700, 1.2 * p, inner, tail=1)
    if yawn: out += word(300, 880, "Yaaawn", 0.8 * c.u(c.st(4) + 0.3, c.st(4) + 0.8), "#8C97A5", -4)
    return out
def s6(c):
    t = c.t
    dim = c.u(c.st(0) + 0.9, c.st(0) + 2.0)
    asleep = t >= c.en(2) - 0.6
    out = room(t)
    out += bed_back(60, 860, 800)
    out += bedside_lamp(975, 1230, 1 - 0.75 * dim, 0.95)
    settle = c.u(0.2, 1.6)
    nod = 5 * math.sin(t * 1.8)
    dy = lerp(-180, 0, settle) - 60 * math.sin(math.pi * settle)
    out += mo(c, 270, 1230 + dy + (nod if t > c.st(2) else 0), 1.0, "wave" if c.st(1) <= t < c.en(1) else "down", "smile", pj=True, blink=asleep or c.blink(), rot=lerp(0, -5, c.u(c.st(2), c.en(2))))
    out += sock(420, 1210 + nod, 0.55, 8)
    out += bongo(c, 640, 1215 + dy + nod, 0.8, "smile", True, "cap", lift=0.25, look=-6, blink=t >= c.st(2) or c.blink(1.1))
    out += quilt(70, 1290, 780, 300, t, 8)
    out += tilly(c, 880, 1545, 0.5, flip=True, f=2)
    # lights low, keeping the friends easy to see
    out += shade(0.75 * dim)
    if t < c.st(1):
        out += g(330, 610, c.u(c.st(0) + 2.6, c.st(0) + 3.0), clock(0, 0, 1.15, 1.0) + label(0, 195, "SAME TIME", 58))
    if c.st(3) <= t:
        u = c.u(c.st(3), c.en(3))
        out += sleep_puff(lerp(1000, 300, u), lerp(520, 890, u) - 60 * math.sin(math.pi * u), 0.85, t)
        if t < c.st(4): out += sparkles(lerp(1000, 300, u), lerp(520, 890, u) - 60 * math.sin(math.pi * u), t, 6, 150, 0.7)
    if asleep and t < c.st(4): out += zzz(560, 960, t)
    if t >= c.st(4):
        p = c.u(c.st(4), c.st(4) + 0.4)
        out += thought(600, 700, 0.95 * p, "".join(biscuit(-75 + 75 * k, 12 * math.sin(t * 3 + k), 0.75, 25 * math.sin(t + k)) for k in range(3)), tail=1)
    return out + badge(540, 240, 4, "BED", c.u(0.1, 0.6))
def s7(c):
    t = c.t
    ans = t >= c.st(2)
    out = room(t, wy=None)
    if not ans:
        out += big_q(540, 720 + bob(t, 3, 8), "?", 1.5 * c.u(0.8, 1.2) + 0.06 * math.sin(t * 6))
        if t >= c.st(1): out += "".join(f'<circle cx="{420 + 120 * k}" cy="980" r="{14 + 8 * abs(math.sin(t * 4 + k)):.0f}" fill="#fff" stroke="#BFD6E8" stroke-width="4"/>' for k in range(3))
    else:
        d = c.en(2) - c.st(2)
        p = [c.u(c.st(2) + d * f, c.st(2) + d * f + 0.3) for f in (0.0, 0.45, 0.62, 0.82)]
        out += '<rect x="50" y="360" width="980" height="620" rx="44" fill="#fff" opacity="0.94" stroke="#BFD6E8" stroke-width="6"/>'
        out += g(290, 480, p[0], tablet(0, 0, 0.75, 0, t, 0, True) + label(0, 145, "SCREENS OFF", 46)) + g(790, 480, p[1], toothbrush(-50 + 8 * math.sin(t * 10), 10, 0.85, -12, 0.7) + label(0, 145, "BRUSH", 46))
        out += g(290, 780, p[2], book(0, -30, 1.0, 0, "#E24D4D") + label(0, 145, "BOOK", 46)) + g(790, 780, p[3], cot_back(0, 10, 0.7) + quilt(-85, -10, 210, 65) + label(0, 145, "BED", 46))
    think = c.st(1) <= t < c.st(2)
    out += bongo(c, 560, 1370 - (abs(math.sin(t * 7)) * 26 if ans else 0), 0.82, "grin", False, "cap", True, lift=0.8 if ans else 0.35 + 0.15 * math.sin(t * 3), look=6 * math.sin(t * 2) if think else 0)
    out += tilly(c, 160, 1535, 0.5)
    return out + mo(c, 910, 1350, 0.88, "up" if ans else "hug", "grin", pj=True, flip=True, look=-6, rot=6 * math.sin(t * 3) if think else 0)
def s8(c):
    t = c.t; j = abs(math.sin(t * 3)) * 18
    out = room(t, wy=430) + sleep_puff(210, 970, 0.9, t) + zzz(285, 950, t, 0.55)
    out += tilly(c, 150, 1545, 0.62) + mo(c, 470, 1290 - j, 1.1, ((-95, 110), (130 + 30 * math.sin(t * 8), -100)), "grin", pj=True, look=0)
    return out + bongo(c, 850, 1390 - j * 0.7, 0.82, "grin", True, "cap", True, lift=0.6 + 0.4 * math.sin(t * 3)) + "".join(star(120 + 210 * k, 800 + 40 * math.sin(t * 2 + k), 0.6 + 0.15 * math.sin(t * 4 + k)) for k in range(5))
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8]
