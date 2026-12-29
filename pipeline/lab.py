"""Rig for Anvi & Amay's Impossible Lab and Junior Detective: characters, props, text and camera.
Every drawing function returns SVG. Characters stand with their feet at (x, y)."""
import math, os, functools
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from rig import clamp, lerp, ease, C

W, H = 1080, 1920
INK = "#1B1240"
SKIN, SKIN2, BLUSH, HAIR = "#C98A5B", "#B5744A", "#F0787A", "#2A1A3E"
ORANGE, YEL, TEAL, PINK, MINT, SKY = "#FF7A2F", "#FFD23F", "#17C3B2", "#FF4F9A", "#8DF5C8", "#5AC8FA"
FONT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "fonts", "Baloo2-ExtraBold.ttf")

# ---- text drawn as shapes, so it looks the same on every computer ----
_f = TTFont(FONT); _gs = _f.getGlyphSet(); _cm = _f.getBestCmap(); _upm = _f["head"].unitsPerEm
@functools.lru_cache(None)
def _glyph(ch):
    n = _cm.get(ord(ch), ".notdef"); p = SVGPathPen(_gs, ntos=lambda v: f"{v:.0f}"); _gs[n].draw(p)
    return p.getCommands(), _gs[n].width
def text_w(s, size): return sum(_glyph(ch)[1] for ch in s) * size / _upm
def txt(x, y, s, size=80, fill="#fff", ink=INK, sw=16, anchor="mid", rot=0, pop=1.0):
    """Outlined text; (x, y) is the middle of the line."""
    if pop <= 0: return ""
    k = size / _upm; w = text_w(s, size); cx = -w / 2 if anchor == "mid" else 0; d = ""
    for ch in s:
        p, a = _glyph(ch)
        if p: d += f'<path d="{p}" transform="translate({cx:.1f},{size * 0.3:.1f}) scale({k:.5f},{-k:.5f})"/>'
        cx += a * k
    o = f'<g fill="{ink}" stroke="{ink}" stroke-width="{sw / k:.0f}" stroke-linejoin="round">{d}</g>' if sw else ""
    return f'<g transform="translate({x:.1f},{y:.1f}) rotate({rot:.1f}) scale({pop:.3f})">{o}<g fill="{fill}">{d}</g></g>'
def back(u):
    """Pop-in easing with a little overshoot."""
    u = clamp(u); return 1 + 2.7 * (u - 1) ** 3 + 1.7 * (u - 1) ** 2
def pill(x, y, s, size=60, bg=PINK, fill="#fff", rot=0, pop=1.0):
    if pop <= 0: return ""
    w = text_w(s, size) + size * 1.1; h = size * 1.5
    return (f'<g transform="translate({x:.1f},{y:.1f}) rotate({rot:.1f}) scale({pop:.3f})"><rect x="{-w/2:.0f}" y="{-h/2+10:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{h/2:.0f}" fill="{INK}"/>'
            f'<rect x="{-w/2:.0f}" y="{-h/2:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{h/2:.0f}" fill="{bg}" stroke="{INK}" stroke-width="9"/></g>' + txt(x, y, s, size, fill, sw=0, rot=rot, pop=pop))

def G(x, y, s, body, rot=0, flip=False, sy=None):
    return f'<g transform="translate({x:.1f},{y:.1f}) rotate({rot:.2f}) scale({-s if flip else s:.4f},{s if sy is None else sy:.4f})">{body}</g>'
def camera(body, cx=540, cy=960, z=1.0, rot=0):
    return f'<g transform="translate(540,960) rotate({rot:.2f}) scale({z:.4f}) translate({-cx:.1f},{-cy:.1f})">{body}</g>'
def st(w=9, c=INK): return f'stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"'
def glow(x, y, r, col, a=0.5):
    i = f"g{abs(hash((col, round(a, 2)))) % 10**8}"
    return (f'<defs><radialGradient id="{i}"><stop offset="0" stop-color="{col}" stop-opacity="{a:.2f}"/><stop offset="1" stop-color="{col}" stop-opacity="0"/></radialGradient></defs>'
            f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.0f}" fill="url(#{i})"/>')

# ---- faces ----
def eye(x, y, lx, ly, rx=33, ry=41, blink=False, happy=False):
    if happy: return f'<path d="M{x-rx+4} {y+10} Q{x} {y-ry+4} {x+rx-4} {y+10}" fill="none" {st(12)}/>'
    if blink: return f'<path d="M{x-rx+2} {y} Q{x} {y+16} {x+rx-2} {y}" fill="none" {st(10)}/>'
    px, py = x + lx * 12, y + ly * 14
    return (f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#fff" {st(8)}/><circle cx="{px:.1f}" cy="{py:.1f}" r="21" fill="#3B1F1A"/>'
            f'<circle cx="{px+8:.1f}" cy="{py-9:.1f}" r="8" fill="#fff"/><circle cx="{px-7:.1f}" cy="{py+9:.1f}" r="4" fill="#fff" opacity="0.8"/>')
def mouth(expr, y, op):
    if op > 0.1:
        rx, ry = 24 + 12 * op, 8 + 32 * op
        return (f'<path d="M{-rx:.1f} {y-4} Q0 {y-14:.1f} {rx:.1f} {y-4} Q{rx:.1f} {y+ry*1.5:.1f} 0 {y+ry*1.5:.1f} Q{-rx:.1f} {y+ry*1.5:.1f} {-rx:.1f} {y-4} Z" fill="#5A1030" {st(8)}/>'
                f'<ellipse cx="0" cy="{y+ry*1.05:.1f}" rx="{rx*0.55:.1f}" ry="{ry*0.32:.1f}" fill="#FF6B7D"/>')
    if expr in ("laugh", "grin"):
        return (f'<path d="M-46 {y-10} Q0 {y+4} 46 {y-10} Q40 {y+44} 0 {y+44} Q-40 {y+44} -46 {y-10} Z" fill="#5A1030" {st(8)}/><path d="M-37 {y-4} Q0 {y+8} 37 {y-4} L34 {y+9} Q0 {y+19} -34 {y+9} Z" fill="#fff"/>'
                f'<ellipse cx="0" cy="{y+33}" rx="20" ry="8" fill="#FF6B7D"/>')
    if expr == "wow": return f'<ellipse cx="0" cy="{y+14}" rx="24" ry="32" fill="#5A1030" {st(8)}/>'
    if expr == "smug": return f'<path d="M-26 {y+6} Q14 {y+22} 38 {y-8}" fill="none" {st(10)}/>'
    if expr == "worried": return f'<path d="M-30 {y+14} Q-15 {y-4} 0 {y+8} Q15 {y+20} 30 {y+4}" fill="none" {st(10)}/>'
    return f'<path d="M-32 {y} Q0 {y+28} 32 {y}" fill="none" {st(10)}/>'
BROW = {"happy": (0, 0, 0), "grin": (-8, 0, 0), "laugh": (-8, 0, 0), "wow": (-22, 0, 0), "think": (-14, 12, -6), "smug": (-6, 10, -12), "worried": (-6, -14, -14)}
def brows(expr, y, col=HAIR):
    d, a, b = BROW.get(expr, (0, 0, 0))
    return (f'<path d="M-82 {y+d+a} Q-52 {y+d-16} -26 {y+d-a*0.6:.0f}" fill="none" {st(13, col)}/><path d="M26 {y+d-b*0.6:.0f} Q52 {y+d-16+b:.0f} 82 {y+d+b}" fill="none" {st(13, col)}/>')

# ---- people ----
HANDS = {"down": ((-128, -165), (128, -165)), "up": ((-175, -520), (175, -520)), "wide": ((-215, -330), (215, -330)), "hips": ((-92, -190), (92, -190)),
         "point": ((-128, -165), (205, -420)), "chin": ((-128, -165), (62, -345)), "shrug": ((-190, -270), (190, -270)), "head": ((-150, -500), (150, -500)), "hold": ((-40, -235), (120, -260))}
def blend(a, b, u):
    a, b = HANDS.get(a, a), HANDS.get(b, b)
    return tuple((lerp(p[0], q[0], u), lerp(p[1], q[1], u)) for p, q in zip(a, b))
def arm(side, hx, hy, col, cuff):
    sx, sy = side * 74, -292
    ex, ey = (sx + hx) / 2 + side * 34, (sy + hy) / 2 + 26
    d = f"M{sx} {sy} Q{ex:.0f} {ey:.0f} {hx:.0f} {hy:.0f}"
    dx, dy = hx - ex, hy - ey; n = math.hypot(dx, dy) or 1; dx, dy = dx / n, dy / n
    return (f'<path d="{d}" fill="none" {st(66)}/><circle cx="{hx+dx*24:.0f}" cy="{hy+dy*24:.0f}" r="29" fill="{SKIN}" {st(9)}/><path d="{d}" fill="none" {st(49, col)}/>'
            f'<path d="M{hx-dx*6:.0f} {hy-dy*6:.0f} L{hx:.0f} {hy:.0f}" fill="none" {st(49, cuff)}/>')
def person(c, who, x, y, s=1.0, hands="down", expr="happy", look=(0, 0), tilt=0.0, flip=False, hop=0.0, op=None, seed=0.0, held="", wet=False, walk=None):
    t = c.t; A = who == "AMAY"
    if not A: s *= 0.86   # Anvi is 5, Amay is 9
    op = c.op(who) if op is None else op
    coat, coat2, cuff = (ORANGE, "#E55F18", YEL) if A else (TEAL, "#0FA294", "#fff")
    br = math.sin(t * 2.6 + seed) * 0.012
    hb = -4 * math.sin(t * 2.6 + seed) - 9 * op
    tilt = tilt + 2.2 * math.sin(t * 1.7 + seed) + (3 * math.sin(t * 9) if op > 0.1 else 0)
    hands = HANDS.get(hands, hands)
    if op > 0.05: hands = tuple((p[0] + 7 * math.sin(t * 8 + i), p[1] - 14 * abs(math.sin(t * 5 + i))) for i, p in enumerate(hands))
    k = 0 if walk is None else 26 * math.sin(walk)
    b1, b2 = ("#6A5CFF", "#FF4F9A") if A else ("#FFD23F", "#FFD23F")   # Amay's boots never match
    legs = ""
    for sx, kk, bc in ((-42, k, b1), (42, -k, b2)):
        lift = max(0, kk) * 0.5
        legs += f'<path d="M{sx} -130 L{sx+kk:.0f} {-34-lift:.0f}" fill="none" {st(58)}/><path d="M{sx} -130 L{sx+kk:.0f} {-34-lift:.0f}" fill="none" {st(41, "#3D2C8D" if A else "#7A3FF2")}/>'
        legs += f'<path d="M{sx+kk-34:.0f} {-lift:.0f} Q{sx+kk-40:.0f} {-58-lift:.0f} {sx+kk:.0f} {-58-lift:.0f} Q{sx+kk+36:.0f} {-56-lift:.0f} {sx+kk+38:.0f} {-lift:.0f} Z" fill="{bc}" {st(9)}/>'
    body = (f'<path d="M-72 -322 Q0 -346 72 -322 Q104 -210 116 -92 Q0 -62 -116 -92 Q-104 -210 -72 -322 Z" fill="{coat}" {st(10)}/>'
            f'<path d="M48 -322 Q78 -315 74 -318 Q102 -210 112 -96 Q86 -86 58 -82 Q74 -200 48 -322 Z" fill="{coat2}"/>'
            f'<path d="M0 -330 L0 -76" {st(8)}/>')
    if A: body += f'<path d="M-34 -334 L0 -282 L34 -334 Z" fill="#fff" {st(8)}/><path d="M-66 -230 l26 -10 -8 26 22 -4 -36 46 6 -30 -20 4 Z" fill="{YEL}" {st(6)}/><rect x="28" y="-178" width="54" height="50" rx="10" fill="{coat2}" {st(7)}/><path d="M42 -178 v-34 M62 -178 v-24" {st(11, "#C9CEDB")}/>'
    else: body += f'<path d="M-34 -334 L0 -282 L34 -334 Z" fill="{PINK}" {st(8)}/><circle cx="-18" cy="-232" r="8" fill="{YEL}" {st(5)}/><circle cx="-18" cy="-170" r="8" fill="{YEL}" {st(5)}/><rect x="28" y="-190" width="58" height="56" rx="10" fill="{coat2}" {st(7)}/><path d="M57 -176 l6 13 14 1 -11 9 4 14 -13 -8 -13 8 4 -14 -11 -9 14 -1 Z" fill="{YEL}"/>'
    bl = c.blink(seed); happy = expr == "laugh"
    ears = f'<circle cx="-138" cy="6" r="30" fill="{SKIN2}" {st(9)}/><circle cx="138" cy="6" r="30" fill="{SKIN2}" {st(9)}/>'
    face = f'<path d="M-140 -20 C-140 -140 140 -140 140 -20 C140 80 72 124 0 124 C-72 124 -140 80 -140 -20 Z" fill="{SKIN}" {st(10)}/><ellipse cx="-92" cy="50" rx="24" ry="15" fill="{BLUSH}" opacity="0.55"/><ellipse cx="92" cy="50" rx="24" ry="15" fill="{BLUSH}" opacity="0.55"/><path d="M-8 34 Q0 44 10 34" fill="none" {st(8, SKIN2)}/>'
    big = 1.12 if expr == "wow" else 1.0
    ey = eye(-53, 2, *look, rx=33 * big, ry=41 * big, blink=bl, happy=happy) + eye(53, 2, *look, rx=33 * big, ry=41 * big, blink=bl, happy=happy)
    if A:
        w = 5 * math.sin(t * 3.1)
        droop = 60 if wet else 0
        hb_ = f'<path d="M-146 0 C-176 -120 -120 -176 -84 -170 C-96 {-214+droop} -52 {-262+droop} {14+w:.0f} {-272+droop} C{-8+w:.0f} {-240+droop} 6 {-222+droop} 34 {-222+droop} C{62+w:.0f} {-262+droop} {110+w:.0f} {-262+droop} {136+w:.0f} {-240+droop} C108 {-232+droop} 100 -206 108 -186 C158 -168 172 -100 146 0 Z" fill="{HAIR}" {st(10)}/><path d="M-6 {-262+droop+4} C-34 {-226+droop} -30 -190 -14 -166 L20 -166 C2 -190 -8 {-222+droop} -6 {-258+droop} Z" fill="{ORANGE}"/>'
        fringe = f'<path d="M-142 -20 C-146 -150 146 -150 142 -20 C124 -66 96 -82 66 -84 C62 -70 50 -62 38 -60 C40 -72 36 -82 28 -88 C4 -70 -26 -62 -50 -62 C-46 -72 -48 -80 -54 -84 C-96 -76 -126 -60 -142 -20 Z" fill="{HAIR}" {st(8)}/>'
        gog = (f'<path d="M-146 -78 Q0 -158 146 -78" fill="none" {st(38)}/><path d="M-146 -78 Q0 -158 146 -78" fill="none" {st(22, "#6A5CFF")}/>'
               + "".join(f'<circle cx="{gx}" cy="-126" r="49" fill="{YEL}" {st(9)}/><circle cx="{gx}" cy="-126" r="31" fill="{SKY}" {st(7)}/><path d="M{gx-16} -132 Q{gx-10} -148 {gx+6} -148" fill="none" {st(8, "#fff")}/>' for gx in (-54, 54)))
        head = hb_ + ears + face + ey + mouth(expr, 66, op) + fringe + brows(expr, -62, "#6B4A9E") + gog
    else:
        w = 3 * math.sin(t * 3.1)
        buns = "".join(f'<circle cx="{bx+w:.0f}" cy="-142" r="66" fill="{HAIR}" {st(10)}/><path d="M{bx-30+w:.0f} -150 Q{bx+w:.0f} -186 {bx+30+w:.0f} -150 M{bx-20+w:.0f} -122 Q{bx+4+w:.0f} -146 {bx+24+w:.0f} -118" fill="none" {st(7, "#5B3F86")}/><path d="M{bx-44} -96 Q{bx} -70 {bx+44} -100" fill="none" {st(22)}/><path d="M{bx-44} -96 Q{bx} -70 {bx+44} -100" fill="none" {st(12, PINK)}/>' for bx in (-112, 112))
        pencil = G(146 + w, -176, 1, f'<path d="M-12 40 V-62 L0 -92 L12 -62 V40 Z" fill="{YEL}" {st(7)}/><path d="M-6 -78 L0 -92 L6 -78 Z" fill="{INK}"/><rect x="-12" y="30" width="24" height="18" fill="{PINK}" {st(6)}/>', rot=38)
        hb_ = f'<path d="M-150 30 C-176 -160 176 -160 150 30 C140 74 -140 74 -150 30 Z" fill="{HAIR}" {st(10)}/>'
        fringe = f'<path d="M-142 -14 C-150 -152 150 -152 142 -14 C120 -52 70 -76 10 -104 C-20 -72 -84 -52 -142 -14 Z" fill="{HAIR}" {st(8)}/><path d="M-60 -98 Q-20 -124 40 -112" fill="none" {st(8, "#5B3F86")}/>'
        gl = f'<circle cx="-55" cy="4" r="53" fill="#fff" fill-opacity="0.12" {st(17)}/><circle cx="55" cy="4" r="53" fill="#fff" fill-opacity="0.12" {st(17)}/><circle cx="-55" cy="4" r="53" fill="none" {st(9, PINK)}/><circle cx="55" cy="4" r="53" fill="none" {st(9, PINK)}/><path d="M-4 0 Q0 -6 4 0" fill="none" {st(12, PINK)}/>'
        head = pencil + buns + hb_ + ears + face + ey + mouth(expr, 72, op) + fringe + brows(expr, -66, "#5B3F86") + gl
    (lx, ly), (rx, ry) = hands
    front = lambda hy: hy < -340
    aL, aR = arm(-1, lx, ly, coat, cuff), arm(1, rx, ry, coat, cuff)
    inner = legs + body + ("" if front(ly) else aL) + ("" if front(ry) else aR) + G(0, -440 + hb, 1, head, rot=tilt) + (aL if front(ly) else "") + (aR if front(ry) else "") + held
    sq = 1 + br - 0.03 * min(1, hop / 60)
    sh = f'<ellipse cx="{x}" cy="{y+4}" rx="{135*s*(1-min(hop,300)/500):.0f}" ry="{22*s:.0f}" fill="{INK}" opacity="0.35"/>'
    return sh + G(x, y - hop, s, inner, flip=flip, sy=s * sq)

def bot(c, x, y, s=1.0, hands=((-190, -150), (190, -150)), expr="happy", look=(0, 0), tilt=0.0, hop=0.0, giggle=0.0, op=None, held="", antenna="", flip=False, roll=0.0):
    """GiggleBot. giggle (0 to 1) fills the laugh meter on its tummy."""
    t = c.t; op = c.op("BOT") if op is None else op
    shake = giggle * 5 * math.sin(t * 34)
    tilt = tilt + 3 * math.sin(t * 2.1) + shake
    wheel = f'<circle cx="0" cy="-52" r="50" fill="#3D2C8D" {st(10)}/>' + G(0, -52, 1, f'<circle r="24" fill="{YEL}" {st(7)}/><path d="M-24 0 H24 M0 -24 V24" {st(7)}/>', rot=roll) + f'<path d="M-44 -96 H44" {st(26)}/>'
    arms = ""
    for sd, (hx, hy) in zip((-1, 1), hands):
        hy += -10 * abs(math.sin(t * 6)) if op > 0.05 else 0
        d = f"M{sd*122} -215 Q{sd*215} {(-215+hy)/2+30:.0f} {hx:.0f} {hy:.0f}"
        arms += f'<path d="{d}" fill="none" {st(40)}/><path d="{d}" fill="none" {st(24, "#B9C3E6")}/><path d="{d}" fill="none" stroke="{INK}" stroke-width="24" stroke-dasharray="4 14" opacity="0.55"/>'
        arms += f'<circle cx="{hx:.0f}" cy="{hy:.0f}" r="30" fill="{PINK}" {st(9)}/><path d="M{hx-12:.0f} {hy-26:.0f} L{hx-20:.0f} {hy-50:.0f} M{hx+12:.0f} {hy-26:.0f} L{hx+20:.0f} {hy-50:.0f}" {st(24)}/><path d="M{hx-12:.0f} {hy-26:.0f} L{hx-20:.0f} {hy-50:.0f} M{hx+12:.0f} {hy-26:.0f} L{hx+20:.0f} {hy-50:.0f}" {st(11, PINK)}/>'
    a = 8 * math.sin(t * 5) + shake * 2
    ant = f'<path d="M0 -508 Q{a:.0f} -548 {a*1.6:.0f} -584" fill="none" {st(18)}/><path d="M0 -508 Q{a:.0f} -548 {a*1.6:.0f} -584" fill="none" {st(8, "#B9C3E6")}/>' + (G(a * 1.6, -600, 1, antenna) if antenna else glow(a * 1.6, -600, 85, YEL, 0.35 + 0.25 * math.sin(t * 5)) + f'<circle cx="{a*1.6:.0f}" cy="-600" r="25" fill="{YEL}" {st(9)}/>')
    body = f'<path d="M-122 -250 C-142 -80 142 -80 122 -250 Z" fill="{MINT}" {st(10)}/><path d="M70 -250 H118 C124 -160 90 -130 40 -120 C70 -150 80 -200 70 -250 Z" fill="#5ED9A8"/>'
    m = clamp(0.25 + 0.1 * math.sin(t * 3) + 0.65 * giggle)
    body += f'<rect x="-66" y="-212" width="132" height="42" rx="21" fill="{INK}" {st(8)}/><rect x="-60" y="-206" width="{max(30, 120*m):.0f}" height="30" rx="15" fill="{PINK if m > 0.6 else YEL}"/>' + txt(0, -191, "HA HA", 27, "#fff", sw=7)
    lx, ly = look[0] * 14, look[1] * 12
    scr = "#241A5E"
    if c.blink(1.9): eyes = "".join(f'<rect x="{ex-26+lx:.0f}" y="{-6+ly:.0f}" width="52" height="11" rx="5" fill="{MINT}"/>' for ex in (-56, 56))
    elif expr == "laugh": eyes = "".join(f'<path d="M{ex-28} {12} L{ex} {-18} L{ex+28} {12}" fill="none" {st(15, MINT)}/>' for ex in (-56, 56))
    elif expr == "wow": eyes = "".join(f'<circle cx="{ex+lx:.0f}" cy="{-4+ly:.0f}" r="30" fill="none" {st(13, MINT)}/>' for ex in (-56, 56))
    elif expr == "worried": eyes = "".join(f'<ellipse cx="{ex+lx:.0f}" cy="{2+ly:.0f}" rx="20" ry="24" fill="{MINT}"/><path d="M{ex-26} {-34+dy} L{ex+26} {-34-dy}" {st(10, MINT)}/>' for ex, dy in ((-56, 9), (56, -9)))
    else: eyes = "".join(f'<rect x="{ex-22+lx:.0f}" y="{-34+ly:.0f}" width="44" height="60" rx="22" fill="{MINT}"/><circle cx="{ex+8+lx:.0f}" cy="{-16+ly:.0f}" r="8" fill="#fff"/>' for ex in (-56, 56))
    if op > 0.08: mt = f'<rect x="{-34-14*op:.0f}" y="38" width="{68+28*op:.0f}" height="{10+34*op:.0f}" rx="{5+16*op:.0f}" fill="{PINK}"/>'
    elif expr in ("laugh", "happy"): mt = f'<path d="M-44 36 H44 Q38 74 0 74 Q-38 74 -44 36 Z" fill="{PINK}"/>'
    elif expr == "wow": mt = f'<ellipse cx="0" cy="54" rx="18" ry="20" fill="{PINK}"/>'
    else: mt = f'<path d="M-40 56 l16 -12 16 12 16 -12 16 12 16 -12" fill="none" {st(10, PINK)}/>'
    head = (f'<path d="M-158 -46 h-22 v84 h22 Z M158 -46 h22 v84 h-22 Z" fill="{PINK}" {st(9)}/><rect x="-156" y="-128" width="312" height="244" rx="86" fill="{MINT}" {st(10)}/><path d="M-110 -104 Q-60 -116 0 -116" fill="none" {st(12, "#D9FFEF")}/>'
            f'<rect x="-124" y="-88" width="248" height="180" rx="58" fill="{scr}" {st(8)}/><path d="M-96 -52 Q-88 -72 -62 -74" fill="none" {st(8, "#6A5CFF")}/>{eyes}{mt}')
    neck = f'<path d="M0 -300 V-236" {st(64)}/><path d="M0 -300 V-236" {st(46, "#B9C3E6")}/><path d="M-22 -262 H22" {st(6)}/>'
    inner = wheel + neck + body + ant + G(0, -386 - 8 * op, 1, head, rot=tilt * 0.8) + arms + held
    sh = f'<ellipse cx="{x}" cy="{y+4}" rx="{105*s*(1-min(hop,300)/500):.0f}" ry="{20*s:.0f}" fill="{INK}" opacity="0.35"/>'
    return sh + G(x, y - hop, s, inner, rot=shake * 0.4, flip=flip)

# ---- creatures and props ----
def elephant(x, y, s=1.0, t=0.0, expr="happy", rot=0, legs=0.0, op=0.0):
    """Front view elephant sitting with its bottom at (x, y)."""
    B, B2 = "#8FA6FF", "#6F86E6"
    e = 12 * math.sin(t * 4)
    b = (f'<path d="M-60 0 C-150 -20 -140 -190 0 -190 C140 -190 150 -20 60 0 Z" fill="{B}" {st(10)}/><ellipse cx="0" cy="-70" rx="62" ry="56" fill="#C3CFFF"/>'
         + "".join(f'<g transform="translate({sx},-8) rotate({sd*legs:.0f})"><ellipse rx="44" ry="36" fill="{B2}" {st(10)}/><path d="M-20 6 q6 -12 12 0 M8 6 q6 -12 12 0" fill="none" {st(6)}/></g>' for sx, sd in ((-78, 1), (78, -1)))
         + "".join(f'<path d="M{sd*70} -270 C{sd*(150+e)} -370 {sd*(250+e)} -300 {sd*(228+e)} -200 C{sd*(214+e)} -130 {sd*120} -140 {sd*74} -190 Z" fill="{B}" {st(10)}/><path d="M{sd*92} -256 C{sd*(150+e)} -318 {sd*(206+e)} -282 {sd*(194+e)} -214 C{sd*(184+e)} -170 {sd*130} -172 {sd*96} -200 Z" fill="#FF9CC2"/>' for sd in (-1, 1))
         + f'<path d="M-104 -230 C-104 -350 104 -350 104 -230 C104 -150 50 -140 0 -140 C-50 -140 -104 -150 -104 -230 Z" fill="{B}" {st(10)}/>'
         + ("".join(f'<ellipse cx="{ex}" cy="-244" rx="{22 if expr != "wow" else 28}" ry="{27 if expr != "wow" else 34}" fill="#fff" {st(7)}/><circle cx="{ex}" cy="-240" r="13" fill="{INK}"/><circle cx="{ex+5}" cy="-246" r="5" fill="#fff"/>' for ex in (-46, 46)))
         + (f'<ellipse cx="0" cy="-152" rx="18" ry="22" fill="#5A1030" {st(7)}/>' if expr == "wow" else "")
         + f'<path d="M0 -214 C-6 -150 {4+e*.4} -110 {34+e} -108 C{58+e} -106 {70+e} -118 {78+e} -134" fill="none" {st(52)}/><path d="M0 -214 C-6 -150 {4+e*.4} -110 {34+e} -108 C{58+e} -106 {70+e} -118 {78+e} -134" fill="none" {st(34, B)}/>'
         + f'<ellipse cx="-74" cy="-200" rx="17" ry="10" fill="{PINK}" opacity="0.6"/><ellipse cx="78" cy="-200" rx="17" ry="10" fill="{PINK}" opacity="0.6"/>')
    return G(x, y, s, b, rot=rot)
def mini_elephant(x, y, s=1.0, rot=0, col="#8FA6FF"):
    return G(x, y, s, f'<path d="M-34 0 v-22 q-8 -44 34 -44 q50 0 50 40 v26 h-18 v-18 h-26 v18 Z" fill="{col}" {st(6)}/><circle cx="-28" cy="-52" r="25" fill="{col}" {st(6)}/><path d="M-48 -44 q-20 14 -12 36" fill="none" {st(16)}/><path d="M-48 -44 q-20 14 -12 36" fill="none" {st(7, col)}/><ellipse cx="-14" cy="-50" rx="13" ry="17" fill="#FF9CC2" {st(5)}/><circle cx="-38" cy="-58" r="4" fill="{INK}"/>', rot=rot)
def cloud(x, y, s=1.0, t=0.0, expr="happy", squish=0.0, col="#fff", shade="#C9D6FF"):
    b1, b2 = 5 * math.sin(t * 2), 5 * math.sin(t * 2 + 2)
    L = [(-130, -60, 74 + b1), (-50, -120, 92 + b2), (62, -112, 86 + b1), (140, -56, 68 + b2), (0, -56, 92)]
    ink = "".join(f'<circle cx="{a}" cy="{b}" r="{r+9:.1f}"/>' for a, b, r in L); fl = "".join(f'<circle cx="{a}" cy="{b}" r="{r:.1f}"/>' for a, b, r in L)
    face = "".join(f'<ellipse cx="{ex}" cy="-86" rx="15" ry="20" fill="{INK}"/><circle cx="{ex+5}" cy="-93" r="6" fill="#fff"/>' for ex in (-42, 42)) if expr != "smug" else f'<path d="M-62 -84 Q-42 -104 -22 -84 M22 -84 Q42 -104 62 -84" fill="none" {st(10)}/>'
    mth = f'<path d="M-22 -54 Q0 -30 22 -54" fill="none" {st(9)}/>' if expr != "wow" else f'<ellipse cx="0" cy="-44" rx="13" ry="16" fill="{INK}"/>'
    b = (f'<g fill="{INK}">{ink}<rect x="-190" y="-70" width="390" height="79" rx="39"/></g><g fill="{shade}">{fl}<rect x="-181" y="-61" width="372" height="61" rx="30"/></g>'
         f'<g fill="{col}" transform="translate(-6,-14) scale(0.96)">{fl}</g>{face}{mth}<ellipse cx="-74" cy="-58" rx="17" ry="10" fill="{PINK}" opacity="0.45"/><ellipse cx="74" cy="-58" rx="17" ry="10" fill="{PINK}" opacity="0.45"/>')
    return G(x, y, s * (1 + squish), b, sy=s * (1 - squish))
def drop(x, y, s=1.0, col=SKY, face=False):
    b = f'<path d="M0 -44 C28 -8 30 8 30 18 A30 30 0 0 1 -30 18 C-30 8 -28 -8 0 -44 Z" fill="{col}" {st(7)}/><path d="M-16 18 Q-16 32 -2 36" fill="none" {st(6, "#fff")}/>'
    if face: b += f'<circle cx="-9" cy="10" r="4.5" fill="{INK}"/><circle cx="11" cy="10" r="4.5" fill="{INK}"/><path d="M-6 20 Q1 27 8 20" fill="none" {st(4)}/>'
    return G(x, y, s, b)
def cat(x, y, s=1.0, t=0.0, expr="smug", look=0.0):
    """Pickle, the lab cat."""
    P, P2 = "#7A6BD8", "#5B4DB8"; w = 26 * math.sin(t * 2.2)
    b = (f'<path d="M80 -30 C190 -20 {170+w:.0f} -150 {130+w:.0f} -190" fill="none" {st(46)}/><path d="M80 -30 C190 -20 {170+w:.0f} -150 {130+w:.0f} -190" fill="none" {st(28, P)}/>'
         f'<path d="M-84 0 C-104 -150 -50 -190 0 -190 C50 -190 104 -150 84 0 Z" fill="{P}" {st(10)}/><path d="M-40 -4 C-48 -90 48 -90 40 -4 Z" fill="#E9E4FF"/><ellipse cx="-44" cy="-8" rx="32" ry="20" fill="#E9E4FF" {st(8)}/><ellipse cx="44" cy="-8" rx="32" ry="20" fill="#E9E4FF" {st(8)}/>'
         f'<path d="M-104 -250 L-108 -372 L-36 -322 Z M104 -250 L108 -372 L36 -322 Z" fill="{P}" {st(10)}/><path d="M-90 -290 L-92 -340 L-58 -314 Z M90 -290 L92 -340 L58 -314 Z" fill="#FF9CC2"/>'
         f'<ellipse cx="0" cy="-240" rx="122" ry="96" fill="{P}" {st(10)}/><path d="M-16 -330 v34 M0 -334 v44 M16 -330 v34" {st(9, P2)}/>'
         + "".join(f'<ellipse cx="{ex}" cy="-246" rx="28" ry="{30 if expr == "wow" else 24}" fill="{YEL}" {st(8)}/><ellipse cx="{ex+look*10:.0f}" cy="-246" rx="{13 if expr == "wow" else 8}" ry="19" fill="{INK}"/>' + ("" if expr == "wow" else f'<path d="M{ex-32} -262 H{ex+32}" {st(17)}/><path d="M{ex-28} -268 H{ex+28}" {st(9, P)}/>') for ex in (-50, 50))
         + f'<path d="M-10 -212 H10 L0 -200 Z" fill="{PINK}" {st(6)}/><path d="M0 -200 Q-14 -180 -28 -192 M0 -200 Q14 -180 28 -192" fill="none" {st(7)}/><path d="M-84 -206 l-54 -10 M-84 -192 l-52 8 M84 -206 l54 -10 M84 -192 l52 8" {st(6)}/>')
    return G(x, y, s, b)
def cookie(x, y, s=1.0, rot=0, bite=False):
    chips = "".join(f'<circle cx="{a}" cy="{b}" r="{r}" fill="#5A2C1A"/>' for a, b, r in ((-24, -20, 10), (18, -28, 8), (28, 12, 11), (-12, 24, 10), (-34, 10, 6), (4, -2, 8)))
    return G(x, y, s, f'<circle r="58" fill="#E5A65A" {st(9)}/><circle cx="-4" cy="-5" r="48" fill="#F3BE74"/>{chips}', rot=rot)
def sparkle(x, y, s=1.0, col=YEL):
    return G(x, y, s, f'<path d="M0 -40 Q6 -6 40 0 Q6 6 0 40 Q-6 6 -40 0 Q-6 -6 0 -40 Z" fill="{col}" {st(6)}/>')
def burst(x, y, r, t=0.0, a="#FFD23F", b="#FF7A2F", n=16):
    d = "".join(f'M0 0 L{r*math.cos(2*math.pi*(i-.25)/n):.0f} {r*math.sin(2*math.pi*(i-.25)/n):.0f} L{r*math.cos(2*math.pi*(i+.25)/n):.0f} {r*math.sin(2*math.pi*(i+.25)/n):.0f} Z ' for i in range(n))
    return G(x, y, 1, f'<circle r="{r}" fill="{b}"/><path d="{d}" fill="{a}"/>', rot=t * 14)
def confetti(t, n=34, top=0):
    out = ""
    for k in range(n):
        ph = (t * (0.24 + 0.05 * (k % 4)) + k * 0.137) % 1
        x = (k * 173) % 1080 + 34 * math.sin(t * 3 + k); y = lerp(top - 60, 1700, ph)
        out += f'<rect x="-15" y="-8" width="30" height="16" rx="4" fill="{[PINK, YEL, TEAL, ORANGE, SKY][k % 5]}" transform="translate({x:.0f},{y:.0f}) rotate({(t*220+k*47)%360:.0f})"/>'
    return out
def countdown(x, y, left, total, r=120):
    """Ring timer with the seconds left."""
    f = clamp(left / total); a = 2 * math.pi * f; n = max(1, math.ceil(left - 1e-6)); k = 1 + 0.18 * (1 - ease((n - left) * 4)) if left > 0 else 1
    arc = "" if f <= 0.001 else (f'<circle r="{r}" fill="none" stroke="{YEL}" stroke-width="26"/>' if f > 0.999 else f'<path d="M0 {-r} A{r} {r} 0 {1 if f > 0.5 else 0} 1 {r*math.sin(a):.1f} {-r*math.cos(a):.1f}" fill="none" stroke="{YEL}" stroke-width="26" stroke-linecap="round"/>')
    return G(x, y, 1, f'<circle r="{r+22}" fill="{INK}"/><circle r="{r}" fill="none" stroke="#5B4DB8" stroke-width="26"/>{arc}') + txt(x, y, str(n), r * 1.3, "#fff", sw=0, pop=k)

def lens(x, y, r, t, u=1.0, n=12):
    """A close-up circle full of smiling water drops, spread out inside a cloud."""
    if u <= 0: return ""
    d = "".join(drop((r * (-.57 + (i % 3) * .5 + (.14 if (i // 3) % 2 else 0))) + 9 * math.sin(t * 2 + i * 2), r * (-.62 + (i // 3) * .42) + 11 * math.sin(t * 3 + i), .8 + .1 * math.sin(i * 5), face=True) for i in range(n))
    return G(x, y, back(u), f'<defs><clipPath id="lens"><circle r="{r}"/></clipPath></defs><circle r="{r}" fill="#E9F2FF" {st(44)}/><g clip-path="url(#lens)">{d}</g><circle r="{r}" fill="none" {st(24, YEL)}/>')

# ---- places ----
def flask(x, y, s, col, t, kind=0):
    bub = "".join(f'<circle cx="{-18+18*i}" cy="{-24-((t*50+i*31)%60):.0f}" r="{5+i}" fill="#fff" opacity="0.7"/>' for i in range(3))
    shape = "M-20 -150 V-96 L-66 -14 Q-70 0 -54 0 H54 Q70 0 66 -14 L20 -96 V-150 Z" if kind == 0 else "M-34 -150 V-14 Q-34 0 -20 0 H20 Q34 0 34 -14 V-150 Z"
    liq = "M-46 -52 L-62 -14 Q-64 -5 -54 -5 H54 Q64 -5 62 -14 L46 -52 Z" if kind == 0 else "M-30 -86 V-14 Q-30 -5 -20 -5 H20 Q30 -5 30 -14 V-86 Z"
    return glow(x, y - 50 * s, 150 * s, col, 0.4) + G(x, y, s, f'<path d="{shape}" fill="#fff" fill-opacity="0.16" {st(9)}/><path d="{liq}" fill="{col}"/>{bub}<path d="M-28 -152 H28" {st(16)}/>')
def lab(t, sign=True):
    """The Impossible Lab: midnight purple with candy-bright glows."""
    o = f'<defs><linearGradient id="lw" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2B1B6B"/><stop offset="1" stop-color="#5A32B8"/></linearGradient><linearGradient id="lf" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#33207A"/><stop offset="1" stop-color="#1D1250"/></linearGradient></defs><rect x="-200" y="-200" width="1480" height="2320" fill="url(#lw)"/>'
    for r in range(8):
        for q in range(7):
            hx, hy = q * 190 + (95 if r % 2 else 0) - 60, r * 164 + 30
            o += f'<path d="M{hx} {hy-92} l80 46 v92 l-80 46 l-80 -46 v-92 Z" fill="#fff" fill-opacity="{0.03 + 0.025 * (0.5 + 0.5 * math.sin(t * 0.8 + q * 1.7 + r * 2.3)):.3f}"/>'
    o += glow(540, 620, 720, "#A855F7", 0.42)
    for sx, items in ((-40, ((60, TEAL, 0), (165, PINK, 1))), (850, ((70, YEL, 1), (180, SKY, 0)))):
        for sy in (760,):
            o += "".join(flask(sx + ix, sy, 0.8, col, t + ix, k) for ix, col, k in items) + f'<rect x="{sx}" y="{sy}" width="270" height="26" rx="10" fill="{ORANGE}" {st(9)}/>'
    o += f'<rect x="-200" y="1180" width="1480" height="1000" fill="url(#lf)"/><path d="M-200 1180 H1280" {st(12)}/>'
    for i in range(-7, 8): o += f'<path d="M{540+i*110} 1186 L{540+i*330} 2120" stroke="#6A4BD6" stroke-width="5" opacity="0.4"/>'
    for yy in (1250, 1350, 1500, 1710): o += f'<path d="M-200 {yy} H1280" stroke="#6A4BD6" stroke-width="5" opacity="0.4"/>'
    return o
def sky(t):
    o = '<defs><linearGradient id="sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3E2BB8"/><stop offset="0.6" stop-color="#FF7FB6"/><stop offset="1" stop-color="#FFD98A"/></linearGradient></defs><rect x="-200" y="-200" width="1480" height="2320" fill="url(#sk)"/>'
    for i in range(16): o += f'<circle cx="{(i*271)%1080}" cy="{(i*157)%700}" r="{3+2*math.sin(t*3+i):.1f}" fill="#fff" opacity="0.7"/>'
    o += f'<path d="M-200 1330 Q160 1180 480 1300 Q800 1400 1280 1220 V2200 H-200 Z" fill="#17A398" {st(10)}/><path d="M-200 1480 Q300 1390 620 1470 Q900 1530 1280 1440 V2200 H-200 Z" fill="#0F7F86"/>'
    return o
def series_tag(name, bg=PINK): return pill(540, 118, name, 46, bg)
