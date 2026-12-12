import math
W, H = 1080, 1920
BROWN, LIGHT, DARK = "#8B5A2B", "#F2CFA5", "#3A2414"
def clamp(u, a=0.0, b=1.0): return max(a, min(b, u))
def lerp(a, b, u): return a + (b - a) * u
def ease(u): u = clamp(u); return u * u * (3 - 2 * u)
def g(x, y, s, body, flip=False, rot=0):
    sx = -s if flip else s
    return f'<g transform="translate({x:.1f},{y:.1f}) rotate({rot:.2f}) scale({sx},{s})">{body}</g>'
def eyes(y, dx, look=0, wide=False, blink=False, r=13):
    if wide: r += 3
    if blink:
        return (f'<path d="M{-dx-r} {y} Q{-dx} {y+8} {-dx+r} {y}" stroke="{DARK}" stroke-width="5" fill="none" stroke-linecap="round"/>'
                f'<path d="M{dx-r} {y} Q{dx} {y+8} {dx+r} {y}" stroke="{DARK}" stroke-width="5" fill="none" stroke-linecap="round"/>')
    return (f'<circle cx="{-dx}" cy="{y}" r="{r}" fill="#fff"/><circle cx="{dx}" cy="{y}" r="{r}" fill="#fff"/>'
            f'<circle cx="{-dx+look:.1f}" cy="{y+2}" r="{r*0.54:.1f}" fill="{DARK}"/><circle cx="{dx+look:.1f}" cy="{y+2}" r="{r*0.54:.1f}" fill="{DARK}"/>'
            f'<circle cx="{-dx+look+2:.1f}" cy="{y-1}" r="2.5" fill="#fff"/><circle cx="{dx+look+2:.1f}" cy="{y-1}" r="2.5" fill="#fff"/>')
def mouth(kind, y, op=0.0, sc=1.0):
    if op > 0.12:
        rx, ry = (14 + 8 * op) * sc, (5 + 16 * op) * sc
        return f'<ellipse cx="0" cy="{y+2}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{DARK}"/><ellipse cx="0" cy="{y+2+ry*0.5:.1f}" rx="{rx*0.55:.1f}" ry="{ry*0.4:.1f}" fill="#E46A6A"/>'
    if kind == "o":
        return f'<ellipse cx="0" cy="{y+2}" rx="{12*sc}" ry="{15*sc}" fill="{DARK}"/>'
    if kind == "grin":
        return f'<path d="M{-28*sc} {y-6} Q0 {y+28*sc} {28*sc} {y-6} Z" fill="{DARK}"/><path d="M{-16*sc} {y+6*sc} Q0 {y+16*sc} {16*sc} {y+6*sc} Z" fill="#E46A6A"/>'
    if kind == "smug":
        return f'<path d="M{-20*sc} {y} Q{5*sc} {y+14*sc} {26*sc} {y-8*sc}" stroke="{DARK}" stroke-width="6" fill="none" stroke-linecap="round"/>'
    return f'<path d="M{-24*sc} {y-4} Q0 {y+20*sc} {24*sc} {y-4}" stroke="{DARK}" stroke-width="6" fill="none" stroke-linecap="round"/>'
def limb(x1, y1, x2, y2, c, w=24, hc=None):
    return f'<path d="M{x1:.1f} {y1:.1f} L{x2:.1f} {y2:.1f}" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/><circle cx="{x2:.1f}" cy="{y2:.1f}" r="{w*0.75}" fill="{hc or c}"/>'
POSES = {"down": ((-95, 110), (95, 110)), "up": ((-120, -90), (120, -90)), "wide": ((-160, -10), (160, -10)),
         "hug": ((-20, 70), (20, 70)), "flapA": ((-150, -110), (150, 60)), "flapB": ((-150, 60), (150, -110)),
         "wave": ((-95, 110), (130, -100)), "offer": ((-95, 110), (150, 30)), "climbA": ((-90, -110), (90, -20)), "climbB": ((-90, -20), (90, -110))}
def pose(a, b=None, u=0.0):
    pa = POSES[a] if isinstance(a, str) else a
    if b is None: return pa
    pb = POSES[b] if isinstance(b, str) else b
    return tuple((lerp(p[0], q[0], u), lerp(p[1], q[1], u)) for p, q in zip(pa, pb))
def banana(x, y, s=1, rot=0):
    b = ('<path d="M-60 -10 Q0 50 60 -10 Q0 22 -60 -10 Z" fill="#FFD93B" stroke="#C9A21A" stroke-width="4" stroke-linejoin="round"/>'
         '<path d="M-60 -10 l-10 -6" stroke="#6B4A1E" stroke-width="7" stroke-linecap="round"/><circle cx="60" cy="-10" r="4" fill="#6B4A1E"/>')
    return g(x, y, s, b, rot=rot)
def monkey(x, y, s=1, arms="down", face="smile", flip=False, rot=0, look=0, bow=False, c=BROWN, op=0.0, blink=False, walk=None, extra=""):
    tail = f'<path d="M50 110 C140 130 150 30 110 20 C80 12 80 60 105 55" stroke="{c}" stroke-width="16" fill="none" stroke-linecap="round"/>'
    k = 0 if walk is None else 25 * math.sin(walk)
    legs = limb(-35, 120, -45 + k, 185 - max(0, k) * 0.6, c, 26, LIGHT) + limb(35, 120, 45 - k, 185 - max(0, -k) * 0.6, c, 26, LIGHT)
    body = f'<ellipse cx="0" cy="60" rx="70" ry="85" fill="{c}"/><ellipse cx="0" cy="72" rx="45" ry="58" fill="{LIGHT}"/>'
    (lx, ly), (rx, ry) = pose(arms)
    arm_svg = limb(-60, 20, lx, ly, c, 22, LIGHT) + limb(60, 20, rx, ry, c, 22, LIGHT)
    head = (f'<circle cx="-80" cy="-85" r="30" fill="{c}"/><circle cx="80" cy="-85" r="30" fill="{c}"/>'
            f'<circle cx="-80" cy="-85" r="17" fill="{LIGHT}"/><circle cx="80" cy="-85" r="17" fill="{LIGHT}"/>'
            f'<circle cx="0" cy="-80" r="78" fill="{c}"/>'
            f'<ellipse cx="0" cy="-58" rx="56" ry="44" fill="{LIGHT}"/><circle cx="-24" cy="-94" r="30" fill="{LIGHT}"/><circle cx="24" cy="-94" r="30" fill="{LIGHT}"/>'
            f'<circle cx="-7" cy="-72" r="4" fill="{DARK}"/><circle cx="7" cy="-72" r="4" fill="{DARK}"/>'
            f'<circle cx="-45" cy="-60" r="10" fill="#F4A6A6" opacity="0.6"/><circle cx="45" cy="-60" r="10" fill="#F4A6A6" opacity="0.6"/>'
            + eyes(-98, 24, look, face == "o", blink) + mouth(face, -50, op))
    if bow:
        head += '<path d="M30 -150 l40 -25 l0 50 Z M30 -150 l-40 -25 l0 50 Z" fill="#FF6FA8"/><circle cx="30" cy="-150" r="12" fill="#E24D8A"/>'
    hug = isinstance(arms, str) and arms == "hug"
    return g(x, y, s, tail + legs + body + ("" if hug else arm_svg) + head + extra + (arm_svg if hug else ""), flip, rot)
def tortoise(x, y, s=1, face="smile", flip=False, look=0, op=0.0, blink=False, walk=None, headbob=0):
    G1, G2, SK = "#4E9A47", "#3C7D37", "#A8D08D"
    k = 0 if walk is None else 10 * math.sin(walk)
    b = (f'<ellipse cx="{-80+k}" cy="70" rx="26" ry="20" fill="{SK}"/><ellipse cx="{70-k}" cy="75" rx="26" ry="20" fill="{SK}"/>'
         f'<ellipse cx="{-30-k}" cy="80" rx="24" ry="20" fill="{SK}"/><ellipse cx="{25+k}" cy="82" rx="24" ry="20" fill="{SK}"/>'
         f'<path d="M-130 60 Q-120 -90 0 -95 Q120 -90 130 60 Z" fill="{G1}" stroke="{G2}" stroke-width="6"/>'
         f'<path d="M-40 -60 L40 -60 L60 0 L0 40 L-60 0 Z" fill="none" stroke="{G2}" stroke-width="6"/>'
         f'<path d="M-40 -60 L-90 -30 M40 -60 L90 -30 M-60 0 L-125 20 M60 0 L125 20 M0 40 L0 60" stroke="{G2}" stroke-width="6"/>'
         f'<rect x="-135" y="50" width="270" height="22" rx="11" fill="{G2}"/>'
         f'<path d="M115 30 Q150 -10 175 {-30+headbob:.1f}" stroke="{SK}" stroke-width="36" stroke-linecap="round" fill="none"/>'
         f'<g transform="translate(190,{-60+headbob:.1f})"><circle r="52" fill="{SK}"/>'
         + eyes(-12, 14, look, face == "o", blink, 12)
         + f'<g transform="translate(4,0)">{mouth(face, 16, op, 0.7)}</g>'
         + '<circle cx="-28" cy="10" r="8" fill="#F4A6A6" opacity="0.6"/></g>')
    return g(x, y, s, b, flip)
def elephant(x, y, s=1, face="smile", flip=False, lift=0.0, spray=0.0, look=0, op=0.0, blink=False, walk=None):
    GR, GR2, PK = "#A3AEBB", "#8C97A5", "#F7B8C8"
    k = 0 if walk is None else 14 * math.sin(walk)
    if spray > 0:
        tp = "M60 -20 C120 -10 170 -60 200 -110"
    else:
        c1 = (lerp(70, 110, lift), lerp(60, -40, lift)); c2 = (lerp(40, 120, lift), lerp(90, -120, lift)); e = (lerp(70, 160, lift), lerp(120, -150, lift))
        tp = f"M60 -20 C{c1[0]:.0f} {c1[1]:.0f} {c2[0]:.0f} {c2[1]:.0f} {e[0]:.0f} {e[1]:.0f}"
    b = (f'<ellipse cx="-30" cy="80" rx="120" ry="90" fill="{GR}"/>'
         f'<rect x="{-120+k}" y="120" width="50" height="90" rx="22" fill="{GR2}"/><rect x="{-40-k}" y="130" width="50" height="85" rx="22" fill="{GR}"/>'
         f'<rect x="{20-k}" y="120" width="50" height="90" rx="22" fill="{GR2}"/>'
         f'<path d="M-150 60 Q-200 40 -185 20" stroke="{GR2}" stroke-width="10" fill="none" stroke-linecap="round"/>'
         f'<ellipse cx="-40" cy="-40" rx="70" ry="85" fill="{GR2}"/><ellipse cx="-40" cy="-40" rx="45" ry="60" fill="{PK}"/>'
         f'<circle cx="40" cy="-50" r="85" fill="{GR}"/>'
         f'<path d="{tp}" stroke="{GR}" stroke-width="40" fill="none" stroke-linecap="round"/>'
         + f'<g transform="translate(50,0)">{eyes(-80, 25, look, face == "o", blink, 15)}</g>'
         + f'<g transform="translate(26,0)">{mouth(face, -22, op, 0.7)}</g>'
         + '<circle cx="0" cy="-40" r="10" fill="#F4A6A6" opacity="0.7"/>')
    return g(x, y, s, b, flip)
def fly(x, y, s=1, wing=0.0):
    a = 30 + 25 * math.sin(wing)
    b = (f'<ellipse cx="-10" cy="-18" rx="16" ry="10" fill="#E8F4FF" opacity="0.85" transform="rotate({-a:.0f})"/>'
         f'<ellipse cx="12" cy="-18" rx="16" ry="10" fill="#E8F4FF" opacity="0.85" transform="rotate({a:.0f})"/>'
         '<ellipse cx="0" cy="0" rx="18" ry="14" fill="#3B3B4F"/>'
         '<circle cx="-6" cy="-3" r="5" fill="#fff"/><circle cx="7" cy="-3" r="5" fill="#fff"/><circle cx="-6" cy="-2" r="2.5" fill="#000"/><circle cx="7" cy="-2" r="2.5" fill="#000"/>'
         '<path d="M-6 5 Q0 10 6 5" stroke="#fff" stroke-width="2" fill="none"/>')
    return g(x, y, s, b)
def tree(x, y, s=1, bunch=True, sway=0.0):
    b = ('<path d="M-30 0 Q-20 -300 -10 -560 L20 -560 Q30 -300 40 0 Z" fill="#9C6B3C"/>'
         '<path d="M-20 -100 h50 M-18 -220 h46 M-15 -340 h40 M-12 -460 h34" stroke="#7A5230" stroke-width="6"/>')
    for a in (-178, -150, -120, -95, -65, -35, -5, 25, 155):
        b += f'<path d="M0 0 Q140 -60 260 10 Q140 -10 0 0 Z" fill="#3E9E4A" stroke="#2F7A39" stroke-width="5" transform="translate(5,-560) rotate({a + sway * (1 if a > -90 else -1):.1f})"/>'
    if bunch:
        for i, (bx, by) in enumerate([(-40, -500), (-10, -490), (20, -500), (-25, -460), (10, -455)]):
            b += banana(bx, by, 0.55, 80 + i * 8)
    return g(x, y, s, b)
def background(kind="day", t=0.0):
    if kind == "night":
        sky = '<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#17214D"/><stop offset="1" stop-color="#4B5CA0"/></linearGradient>'
        extra = '<circle cx="820" cy="300" r="110" fill="#FFF4C2"/><circle cx="780" cy="270" r="20" fill="#EEDF9C"/><circle cx="860" cy="340" r="14" fill="#EEDF9C"/>'
        for i, (sx, sy) in enumerate([(120, 200), (300, 420), (520, 150), (650, 520), (950, 600), (200, 700), (420, 620), (90, 480), (700, 120)]):
            extra += f'<circle cx="{sx}" cy="{sy}" r="{5 + 2.5 * math.sin(t * 3 + i * 1.7):.1f}" fill="#fff" opacity="{0.6 + 0.4 * math.sin(t * 2.3 + i):.2f}"/>'
        h1, h2 = "#2E5A3A", "#24482F"
    else:
        sky = '<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9FDCFF"/><stop offset="1" stop-color="#FFF5D6"/></linearGradient>'
        cx1, cx2 = 220 + 12 * t, 600 + 8 * t
        extra = (f'<circle cx="880" cy="230" r="{95 + 4 * math.sin(t * 2):.1f}" fill="#FFE066"/>'
                 f'<g fill="#fff" opacity="0.9"><ellipse cx="{cx1:.0f}" cy="260" rx="110" ry="40"/><ellipse cx="{cx1+70:.0f}" cy="235" rx="70" ry="45"/>'
                 f'<ellipse cx="{cx2:.0f}" cy="420" rx="90" ry="32"/><ellipse cx="{cx2+50:.0f}" cy="400" rx="55" ry="35"/></g>')
        h1, h2 = "#86CF6E", "#62B255"
    return (f'<defs>{sky}</defs><rect width="{W}" height="{H}" fill="url(#sky)"/>{extra}'
            f'<path d="M0 1150 Q270 1030 540 1120 Q810 1210 1080 1080 L1080 {H} L0 {H} Z" fill="{h1}"/>'
            f'<path d="M0 1300 Q300 1220 600 1290 Q850 1350 1080 1270 L1080 {H} L0 {H} Z" fill="{h2}"/>'
            + "".join(f'<circle cx="{bx}" cy="{by}" r="{r}" fill="{h1}" stroke="{h2}" stroke-width="4"/>' for bx, by, r in [(60, 1260, 70), (130, 1290, 55), (1010, 1240, 75), (950, 1280, 50)]))
def heap_pos(x, y, s=0.8, seed=1):
    out, k = [], seed
    for r, cnt in enumerate([7, 6, 4, 2]):
        for j in range(cnt):
            k = (k * 37 + 11) % 97
            out.append((x + (j - (cnt - 1) / 2) * 85 * s, y - r * 42 * s, (k % 50) - 25))
    return out
def tower_pos(x, base, n, s=0.95):
    return [(x + (12 if i % 2 else -12), base - i * 38 * s, 8 if i % 2 else -8) for i in range(n)]
def burst(x, y, sc=1.0, n=14):
    pts = []
    for i in range(n * 2):
        a = math.pi * i / n; r = (330 if i % 2 == 0 else 200) * sc
        pts.append(f"{x + r * math.cos(a):.0f},{y + r * math.sin(a):.0f}")
    return f'<polygon points="{" ".join(pts)}" fill="#FFE14D" stroke="#F2A93B" stroke-width="10"/>'
def blanket(x, y, w=760, h=170):
    out = f'<g transform="translate({x},{y}) skewX(-12)"><rect width="{w}" height="{h}" fill="#F25F5C"/>'
    for i in range(0, w, 60): out += f'<rect x="{i}" width="30" height="{h}" fill="#fff" opacity="0.35"/>'
    for j in range(0, h, 56): out += f'<rect y="{j}" width="{w}" height="28" fill="#fff" opacity="0.35"/>'
    return out + '</g>'

class C:
    """Per-frame context handed to every scene function."""
    def __init__(s, scene, t):
        s.L, s.t, s.dur = scene["lines"], t, scene["dur"]
    def op(s, spk):
        """Mouth openness 0..1 for a speaker at this moment (0 if not speaking)."""
        for l in s.L:
            if l["spk"] == spk and l["start"] <= s.t < l["end"]:
                i = int((s.t - l["start"]) * 30); e = l["env"]
                return e[min(i, len(e) - 1)] if e else 0
        return 0.0
    def st(s, i): return s.L[i]["start"]
    def en(s, i): return s.L[i]["end"]
    def blink(s, seed=0): return ((s.t + seed) % 3.4) < 0.13
    def u(s, a, b): return ease((s.t - a) / max(1e-3, b - a))

def bob(t, f=2.0, a=6, ph=0): return a * math.sin(t * f + ph)
