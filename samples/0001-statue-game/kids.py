"""Storybook cartoon Amay (9) and Anvi (5) in everyday clothes, and a sunny park.
Cartoon designs only. Feet stand at (x, y); every function returns SVG."""
from lab import *
INK2 = "#33202B"
SK, SKD, BL, HR, HRL = "#CB9064", "#AE7148", "#E8786E", "#231A20", "#5A4650"
RED, RED2, NAVY, JEAN, JEAN2 = "#A92C3B", "#861F2F", "#26305C", "#4C78AC", "#365B8C"
AQUA, AQUA2, AQUAD = "#5CC9C4", "#3FAAA8", "#1F7F86"
def s_(w=8, c=INK2): return f'fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"'
def o_(f, w=8): return f'fill="{f}" stroke="{INK2}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"'

# ---- faces ----
def keye(x, y, look, blink, expr, lash, side):
    if expr in ("laugh", "sneeze"):
        d = f"M{x-26} {y+8} Q{x} {y-24} {x+26} {y+8}" if expr == "laugh" else f"M{x-22*side} {y-14} L{x+20*side} {y+2} L{x-22*side} {y+18}"
        return f'<path d="{d}" {s_(10)}/>'
    if blink: return f'<path d="M{x-26} {y+2} Q{x} {y+18} {x+26} {y+2}" {s_(9)}/>'
    k = {"wow": 1.17, "tickle": .82}.get(expr, 1.0); rx, ry = 27 * k, 33 * k
    px, py = x + look[0] * 11, y + look[1] * 12
    o = (f'<ellipse cx="{x}" cy="{y}" rx="{rx:.0f}" ry="{ry:.0f}" fill="#fff"/><circle cx="{px:.1f}" cy="{py:.1f}" r="19" fill="#4A2A1C"/><circle cx="{px:.1f}" cy="{py:.1f}" r="11" fill="#1B0F12"/>'
         f'<circle cx="{px+7:.1f}" cy="{py-8:.1f}" r="7" fill="#fff"/><circle cx="{px-6:.1f}" cy="{py+8:.1f}" r="3.5" fill="#fff" opacity=".8"/>')
    o += f'<path d="M{x-rx:.0f} {y+ry*.15:.0f} C{x-rx:.0f} {y-ry*1.25:.0f} {x+rx:.0f} {y-ry*1.25:.0f} {x+rx:.0f} {y+ry*.15:.0f}" {s_(9)}/><path d="M{x-rx*.6:.0f} {y+ry*.86:.0f} Q{x} {y+ry*1.1:.0f} {x+rx*.6:.0f} {y+ry*.86:.0f}" {s_(4, SKD)}/>'
    if lash: o += "".join(f'<path d="M{x+side*rx*a:.0f} {y-ry*b:.0f} l{side*c} {-d}" {s_(6)}/>' for a, b, c, d in ((.98, .25, 13, 7), (.78, .68, 11, 12)))
    return o
def kmouth(expr, y, op):
    if op > .1:
        w, h = 22 + 13 * op, 8 + 36 * op
        return (f'<path d="M{-w:.0f} {y} Q0 {y-9} {w:.0f} {y} C{w:.0f} {y+h*1.25:.0f} {-w:.0f} {y+h*1.25:.0f} {-w:.0f} {y} Z" {o_("#6B1A2C", 7)}/>'
                f'<path d="M{-w*.72:.0f} {y+1} Q0 {y-5} {w*.72:.0f} {y+1} L{w*.62:.0f} {y+7} Q0 {y+3} {-w*.62:.0f} {y+7} Z" fill="#fff"/><ellipse cx="0" cy="{y+h*.74:.0f}" rx="{w*.5:.0f}" ry="{h*.17:.0f}" fill="#F27C86"/>')
    if expr in ("grin", "laugh"):
        return f'<path d="M-40 {y-6} Q0 {y+8} 40 {y-6} C34 {y+42} -34 {y+42} -40 {y-6} Z" {o_("#6B1A2C", 7)}/><path d="M-31 {y+1} Q0 {y+11} 31 {y+1} L27 {y+11} Q0 {y+20} -27 {y+11} Z" fill="#fff"/>'
    if expr == "wow": return f'<ellipse cx="0" cy="{y+12}" rx="17" ry="23" {o_("#6B1A2C", 7)}/>'
    if expr in ("hold", "tickle"): return f'<path d="M-26 {y+8} q9 -13 17 0 t17 0 t17 0" {s_(8)}/>'
    if expr == "sad": return f'<path d="M-26 {y+16} Q0 {y-8} 26 {y+16}" {s_(8)}/>'
    if expr == "smug": return f'<path d="M-24 {y+5} Q12 {y+20} 34 {y-8}" {s_(8)}/>'
    return f'<path d="M-30 {y-2} Q0 {y+24} 30 {y-2}" {s_(8)}/>'
KB = {"wow": (-17, 0), "grin": (-5, 0), "laugh": (-10, 0), "hold": (-6, 3), "tickle": (-2, -13), "sneeze": (6, 14), "sad": (-4, -13), "smug": (-3, 6)}
def kbrow(expr, y, w):
    d, a = KB.get(expr, (0, 0))
    return "".join(f'<path d="M{sd*76} {y+d-a*.3:.0f} Q{sd*50} {y+d-15:.0f} {sd*22} {y+d+a:.0f}" {s_(w, HR)}/>' for sd in (-1, 1))
def nose(red=0): return f'<path d="M-10 46 Q0 56 12 45" {s_(6, SKD)}/>' + (f'<ellipse cx="0" cy="44" rx="20" ry="14" fill="#F0554D" opacity="{red:.2f}"/>' if red else "")
def skull(ear=True):
    e = "".join(f'<ellipse cx="{sd*114}" cy="20" rx="22" ry="29" {o_(SK)}/><path d="M{sd*120} 8 q{-sd*14} 10 {-sd*4} 24" {s_(5, SKD)}/>' for sd in (-1, 1)) if ear else ""
    return (e + f'<path d="M-112 -14 C-118 -132 118 -132 112 -14 C112 62 62 118 0 120 C-62 118 -112 62 -112 -14 Z" {o_(SK)}/>'
            + "".join(f'<ellipse cx="{sd*74}" cy="56" rx="22" ry="13" fill="{BL}" opacity=".45"/>' for sd in (-1, 1)))
def strands(ds, w=5): return "".join(f'<path d="{d}" {s_(w, HRL)}/>' for d in ds)
def amay_head(c, expr, look, op, blow, red):
    w = 4 * math.sin(c.t * 2.7) + blow * 40; up = blow * 46
    back_ = (f'<path d="M-117 26 C-140 -40 -136 -112 -104 -134 L{-116+w:.0f} {-158-up:.0f} L{-82+w:.0f} {-152-up:.0f} L{-78+w:.0f} {-182-up:.0f} L{-44+w:.0f} {-164-up:.0f} L{-22+w:.0f} {-196-up:.0f} L{8+w:.0f} {-168-up:.0f} L{44+w:.0f} {-190-up:.0f} L{54+w:.0f} {-160-up:.0f} L{92+w:.0f} {-166-up:.0f} L{92+w:.0f} {-142-up*.6:.0f} L{122+w:.0f} {-132-up*.5:.0f} L112 -112 C134 -84 134 -30 117 26 Z" {o_(HR, 11)}/>')
    f = blow * 34
    fringe = (f'<path d="M-117 8 C-126 -118 -40 -146 16 -140 C90 -138 124 -86 117 8 C110 -14 104 -34 92 -50 C88 {-42-f:.0f} 80 {-34-f:.0f} 70 {-30-f:.0f} C70 -46 66 -56 58 -66 C50 {-46-f:.0f} 30 {-28-f:.0f} 6 {-24-f:.0f} C14 -38 16 -50 14 -62 C-8 {-38-f:.0f} -34 {-26-f:.0f} -62 {-24-f:.0f} C-54 -36 -52 -46 -54 -56 C-84 -44 -108 -26 -117 8 Z" {o_(HR, 7)}/>'
              + strands(["M-66 -100 Q-30 -126 14 -116", "M30 -112 Q62 -104 80 -80", "M-88 -70 Q-80 -86 -66 -92", "M16 -90 Q28 -96 40 -90"]))
    ey = "".join(keye(sd * 47, 12, look, c.blink(.4), expr, False, sd) for sd in (-1, 1))
    return back_ + skull() + ey + nose(red) + kmouth(expr, 74, op) + fringe + kbrow(expr, -34, 12)
def anvi_head(c, expr, look, op, blow, red):
    w = 4 * math.sin(c.t * 2.3 + 1) + blow * 90; up = blow * 90
    back_ = f'<path d="M-104 -80 C-150 -30 -140 60 {-150+w:.0f} {122-up:.0f} C{-126+w:.0f} {146-up:.0f} {-84+w*.7:.0f} {150-up:.0f} -58 132 L58 132 C{84+w*.7:.0f} {150-up:.0f} {126+w:.0f} {146-up:.0f} {150+w:.0f} {122-up:.0f} C140 60 150 -30 104 -80 C70 -166 -70 -166 -104 -80 Z" {o_(HR)}/>' + strands([f"M-122 10 Q-132 60 {-128+w:.0f} {112-up:.0f}", f"M122 10 Q132 60 {128+w:.0f} {112-up:.0f}"])
    fringe = (f'<path d="M-118 48 C-134 -120 -40 -152 0 -148 C60 -152 134 -110 118 48 C112 10 104 -24 78 -52 C56 -74 34 -92 22 -108 C4 -70 -40 -50 -78 -32 C-102 -18 -112 14 -118 48 Z" {o_(HR, 7)}/>'
              + strands(["M8 -122 Q-40 -108 -78 -66", "M36 -120 Q78 -98 96 -46", "M-8 -98 Q-40 -76 -74 -56"]))
    clip = "".join(G(x, y, 1, f'<rect x="-22" y="-8" width="44" height="16" rx="8" {o_(col, 5)}/><circle cx="-13" cy="0" r="4" fill="#fff"/>', rot=r) for x, y, r, col in ((76, -76, 48, "#FF6FA8"), (93, -48, 58, "#FFD45C")))
    ey = "".join(keye(sd * 47, 16, look, c.blink(1.7), expr, True, sd) for sd in (-1, 1))
    return back_ + skull(False) + ey + nose(red) + kmouth(expr, 76, op) + fringe + kbrow(expr, -26, 8) + clip

# ---- limbs ----
def hand(x, y, dx, dy, kind="mitt"):
    a = math.degrees(math.atan2(dy, dx)) + 90
    F = {"mitt": "", "open": ((-22, -34), (-7, -44), (9, -42), (23, -30)), "peace": ((-12, -56), (14, -56)), "point": ((0, -58),)}[kind]
    ln = "".join(f'M{x0*.5:.0f} -10 L{x0} {y0} ' for x0, y0 in F) + "M12 4 L32 -12"
    return G(x, y, 1, f'<path d="{ln}" {s_(25)}/><circle cx="0" cy="-8" r="26" {o_(SK, 7)}/><path d="{ln}" {s_(13, SK)}/>', rot=a)
def quad(p0, p1, p2, u):
    a = [lerp(p0[i], p1[i], u) for i in (0, 1)]; b = [lerp(p1[i], p2[i], u) for i in (0, 1)]
    return (lerp(a[0], b[0], u), lerp(a[1], b[1], u)), b
def karm(who, side, h, sh, kind, ctrl=None):
    sx, sy = side * sh[0], sh[1]; hx, hy = h
    ct = ctrl or ((sx + hx) / 2 + side * 38, (sy + hy) / 2 + 34)
    n = math.hypot(hx - ct[0], hy - ct[1]) or 1; dx, dy = (hx - ct[0]) / n, (hy - ct[1]) / n
    Q = f"M{sx} {sy} Q{ct[0]:.0f} {ct[1]:.0f} {hx:.0f} {hy:.0f}"
    sub = lambda u: (lambda m, b: f"M{m[0]:.0f} {m[1]:.0f} Q{b[0]:.0f} {b[1]:.0f} {hx:.0f} {hy:.0f}")(*quad((sx, sy), ct, (hx, hy), u))
    H_ = hand(hx + dx * 20, hy + dy * 20, dx, dy, kind)
    if who == "AMAY":
        o = H_ + f'<path d="{Q}" {s_(66)}/><path d="{Q}" {s_(51, RED)}/><path d="{sub(.5)}" {s_(51, NAVY)}/>'
        for u in (.52, .64):
            m, _ = quad((sx, sy), ct, (hx, hy), u); m2, _ = quad((sx, sy), ct, (hx, hy), u + .02)
            q = math.hypot(m2[0]-m[0], m2[1]-m[1]) or 1; nx, ny = -(m2[1]-m[1]) / q, (m2[0]-m[0]) / q
            o += f'<path d="M{m[0]-nx*25:.0f} {m[1]-ny*25:.0f} L{m[0]+nx*25:.0f} {m[1]+ny*25:.0f}" stroke="#fff" stroke-width="9" fill="none"/>'
        return o + f'<path d="M{hx-dx*8+dy*26:.0f} {hy-dy*8-dx*26:.0f} L{hx-dx*8-dy*26:.0f} {hy-dy*8+dx*26:.0f}" {s_(6)}/>'
    m, _ = quad((sx, sy), ct, (hx, hy), .16)
    return H_ + f'<path d="{Q}" {s_(48)}/><path d="{Q}" {s_(34, SK)}/>' + G(sx + (m[0]-sx) * .5, sy + (m[1]-sy) * .5 + 2, 1, f'<ellipse rx="38" ry="34" {o_(AQUA)}/><path d="M-20 22 Q0 32 20 22 M-10 -14 q8 10 2 22 M10 -14 q4 10 -2 20" {s_(4, AQUA2)}/>')
def shoe(x, y, col, col2, sd):
    return G(x, y, 1, f'<path d="M-30 -2 Q-36 -48 -8 -50 L12 -48 Q22 -30 48 -26 Q60 -20 58 -2 Z" {o_(col)}/><path d="M-32 -2 H60 Q60 10 48 10 H-22 Q-32 10 -32 -2 Z" {o_("#fff", 7)}/><path d="M4 -36 l16 -8 M14 -27 l15 -8" {s_(6, "#fff")}/><path d="M-22 -18 q14 8 30 4" {s_(6, col2)}/>', flip=sd < 0)
def leg(who, sd, dx, up):
    x0, fx, fy = sd * (44 if who == "AMAY" else 34), sd * (52 if who == "AMAY" else 38) + dx, -10 - up
    if who == "AMAY":
        d = f"M{x0} -300 Q{(x0+fx)/2 + sd*(6+up*.35):.0f} {-160-up*.4:.0f} {fx:.0f} {fy-38:.0f}"
        return shoe(fx, fy, "#2F66D8", "#9CC0FF", sd) + f'<path d="{d}" {s_(82)}/><path d="{d}" {s_(66, JEAN)}/><path d="M{fx-31:.0f} {fy-28:.0f} h62" {s_(13, "#7FA5D0")}/><path d="M{x0+sd*8} -210 q{sd*8} 40 {sd*4} 80" {s_(4, JEAN2)}/>'
    d = f"M{x0} -170 Q{(x0+fx)/2 + sd*up*.3:.0f} {-110-up*.4:.0f} {fx:.0f} {fy-36:.0f}"; d2 = f"M{fx:.0f} {fy-66:.0f} L{fx:.0f} {fy-36:.0f}"
    return shoe(fx, fy, "#B9A0EC", "#fff", sd) + f'<path d="{d}" {s_(50)}/><path d="{d}" {s_(36, SK)}/><path d="{d2}" stroke="#FFC4D8" stroke-width="37" fill="none"/><path d="M{fx-20:.0f} {fy-68:.0f} h40" {s_(9, "#FF6FA8")}/>'
KP = {"down": ((-150, -285), (150, -285)), "hips": ((-108, -300), (108, -300)), "up": ((-190, -690), (190, -690)), "wide": ((-235, -480), (235, -480)),
      "point": ((-150, -285), (240, -470)), "statue": ((-215, -650), (112, -310)), "shrug": ((-205, -440), (205, -440)), "hero": ((-108, -300), (170, -760)), "hold": ((-150, -285), (150, -440))}
AP = {"down": ((-122, -205), (122, -205)), "hips": ((-90, -240), (90, -240)), "up": ((-165, -540), (165, -540)), "wide": ((-200, -350), (200, -350)),
      "point": ((-122, -205), (195, -390)), "statue": ((-175, -470), (175, -470)), "shrug": ((-170, -330), (170, -330)), "hold": ((-122, -205), (130, -330))}
def kid(c, who, x, y, s=1.0, hands="down", expr="happy", look=(0, 0), tilt=0.0, hop=0.0, still=False, op=None, kinds=("mitt", "mitt"), legs=((0, 0), (0, 0)), blow=0.0, red=0.0, held="", on_head="", ctrl=(None, None), rot=0.0, flip=False, sq=0.0):
    A = who == "AMAY"; t = c.t; op = c.op(who) if op is None else op
    P = KP if A else AP; hs = P.get(hands, hands) if isinstance(hands, str) else hands
    live = 0 if still else 1; ph = 0 if A else 1.6
    br = live * .010 * math.sin(t * 2.6 + ph) - sq
    if live and op > .05: hs = tuple((p[0] + 6 * math.sin(t * 7 + i), p[1] - 13 * abs(math.sin(t * 5 + i + ph))) for i, p in enumerate(hs))
    tilt += live * (2 * math.sin(t * 1.7 + ph) + (3 * math.sin(t * 8) if op > .1 else 0))
    hb = -live * 3 * math.sin(t * 2.6 + ph) - 8 * op
    L = "".join(leg(who, sd, *lg) for sd, lg in zip((-1, 1), legs))
    if A:
        body = (f'<rect x="-28" y="-560" width="56" height="50" {o_(SKD)}/><path d="M-60 -532 Q0 -508 60 -532 Q106 -520 112 -480 L112 -300 Q112 -262 100 -258 Q0 -240 -100 -258 Q-112 -262 -112 -300 L-112 -480 Q-106 -520 -60 -532 Z" {o_(RED)}/>'
                f'<path d="M66 -524 Q102 -512 106 -478 L106 -300 Q104 -268 96 -264 L62 -256 Q86 -390 66 -524 Z" fill="{RED2}" opacity=".7"/><path d="M-58 -530 Q0 -494 58 -530" {s_(24)}/><path d="M-58 -530 Q0 -494 58 -530" {s_(11, NAVY)}/>'
                f'<path d="M-102 -276 Q0 -258 102 -276" {s_(6, RED2)}/>' + G(0, -400, 1.25, f'<path d="M0 -40 L11 -13 L40 -11 L18 8 L25 36 L0 21 L-25 36 L-18 8 L-40 -11 L-11 -13 Z" {o_(NAVY, 5)}/><path d="M0 -26 L7 -7 L27 -6" {s_(4, "#8C97CC")}/>'))
        sh, hy, hd = (92, -492), -648, amay_head(c, expr, look, op, blow, red)
    else:
        sw = live * 5 * math.sin(t * 2.2) + blow * 40
        leaf = "".join(f'<path d="M{a} {b} q10 -14 20 0 q-10 14 -20 0 M{a+10} {b+8} v12" fill="{AQUAD}" stroke="{AQUAD}" stroke-width="3" opacity=".6"/>' for a, b in ((-92, -170), (-52, -198), (-20, -158), (24, -196), (56, -164), (-62, -140), (12, -226), (-40, -240), (88, -146)))
        body = (f'<rect x="-22" y="-412" width="44" height="40" {o_(SKD)}/><path d="M-66 -286 C{-90+sw:.0f} -230 {-116+sw:.0f} -170 {-130+sw:.0f} -122 Q{-60+sw:.0f} -98 {sw:.0f} -106 Q{66+sw:.0f} -96 {130+sw:.0f} -122 C{116+sw:.0f} -170 90 -230 66 -286 Z" {o_(AQUA)}/>{leaf}'
                f'<path d="M-52 -262 Q{-72+sw:.0f} -190 {-76+sw:.0f} -124 M0 -262 Q{4+sw:.0f} -190 {sw:.0f} -122 M52 -262 Q{70+sw:.0f} -190 {74+sw:.0f} -124" {s_(5, AQUA2)}/>'
                f'<path d="M-68 -386 Q0 -366 68 -386 L70 -284 Q0 -266 -70 -284 Z" {o_(AQUA)}/>' + "".join(f'<path d="M-62 {yy} q10 9 20.7 0 t20.7 0 t20.7 0 t20.7 0 t20.7 0 t20.7 0" {s_(4, AQUA2)}/>' for yy in (-358, -338, -318, -298)))
        sh, hy, hd = (66, -366), -498, anvi_head(c, expr, look, op, blow, red)
    ar = [karm(who, sd, h, sh, k, ct) for sd, h, k, ct in zip((-1, 1), hs, kinds, ctrl)]
    fr = [h[1] < sh[1] - 30 or ct is not None for h, ct in zip(hs, ctrl)]
    inner = L + body + "".join(a for a, f in zip(ar, fr) if not f) + G(0, hy + hb, 1, hd + on_head, rot=tilt) + "".join(a for a, f in zip(ar, fr) if f) + held
    r = (150 if A else 125) * s * (1 - min(hop, 300) / 520)
    return f'<ellipse cx="{x:.0f}" cy="{y+6}" rx="{r:.0f}" ry="{24*s:.0f}" fill="#1E5B3A" opacity=".35"/>' + G(x, y - hop, s, inner, rot=rot, flip=flip, sy=s * (1 + br))

# ---- props ----
def butterfly(x, y, s=1.0, t=0.0, flap=9.0, rot=0):
    k = .35 + .65 * abs(math.sin(t * flap)); w = ""
    for sd in (-1, 1): w += f'<g transform="scale({sd*k:.2f},1)"><path d="M4 0 C20 -62 86 -58 74 -14 C70 4 40 8 4 4 Z" {o_("#FF9A3C", 6)}/><path d="M4 4 C44 6 60 26 46 44 C30 58 10 34 4 8 Z" {o_("#FF6FA8", 6)}/><circle cx="50" cy="-26" r="10" fill="#FFE08A"/></g>'
    return G(x, y, s, w + f'<path d="M-3 -26 Q-12 -48 -22 -50 M3 -26 Q12 -48 22 -50" {s_(5)}/><ellipse cx="0" cy="4" rx="9" ry="28" {o_("#6B4BA8", 5)}/><circle cx="0" cy="-24" r="13" {o_("#6B4BA8", 5)}/><circle cx="-5" cy="-25" r="3.4" fill="#fff"/><circle cx="5" cy="-25" r="3.4" fill="#fff"/>', rot=rot)
def icepop(x, y, s=1.0, rot=0, melt=0.0, t=0.0, col="#FFB02E", hi="#FFD98A", side=0):
    """Ice pop with the bottom of its stick at (x, y). side -1 or 1 draws half of a twin pop."""
    h = lerp(150, 22, melt); w = lerp(48, 38, melt); top = -62 - h
    b = f'<rect x="-9" y="-74" width="18" height="76" rx="8" {o_("#E9C48F", 6)}/><path d="M{-w} -62 V{top+w*.9:.0f} C{-w} {top-14:.0f} {w} {top-14:.0f} {w} {top+w*.9:.0f} V-62 Q{w} -54 {w-10} -54 H{-w+10} Q{-w} -54 {-w} -62 Z" {o_(col, 7)}/>'
    if melt < .7: b += f'<path d="M{-w*.5:.0f} {top+42:.0f} V-86 M{w*.2:.0f} {top+36:.0f} V-86" {s_(9, hi)}/>'
    if melt > .02:
        for i, dx in enumerate((-26, 6, 30)):
            q = (t * .9 + i * .37) % 1; b += f'<path d="M{dx} -58 v{10+12*q:.0f}" {s_(12, col)}/>' + (drop(dx, -40 + 40 * q * q, .32, col) if q > .3 else "")
    return G(x, y, s, b, rot=rot)
def stump(x, y, melt=0.0, t=0.0, pop=True):
    o = f'<ellipse cx="{x}" cy="{y+4}" rx="170" ry="26" fill="#1E5B3A" opacity=".35"/>'
    pd = ""
    if melt > .05:
        k = melt; pd = f'<path d="M{-96*k:.0f} 0 Q{-120*k:.0f} {-16*k:.0f} {-50*k:.0f} {-20*k:.0f} Q{10*k:.0f} {-30*k:.0f} {70*k:.0f} {-18*k:.0f} Q{128*k:.0f} {-8*k:.0f} {92*k:.0f} {10*k:.0f} L{84*k:.0f} {60*k:.0f} Q{74*k:.0f} {76*k:.0f} {64*k:.0f} {60*k:.0f} L{58*k:.0f} {16*k:.0f} Q0 {30*k:.0f} {-60*k:.0f} {16*k:.0f} Z" {o_("#FFB02E", 6)}/><path d="M{-60*k:.0f} {-6*k:.0f} Q{-20*k:.0f} {-16*k:.0f} {24*k:.0f} {-12*k:.0f}" {s_(6, "#FFE3A6")}/>'
    b = (f'<path d="M-124 -180 C-118 -90 -126 -40 -160 0 Q-90 14 -60 -4 Q0 18 60 -4 Q100 14 160 0 C126 -40 118 -90 124 -180 Z" {o_("#A56A3C", 9)}/><path d="M-70 -120 q-6 50 4 80 M10 -110 q8 40 -4 84 M74 -124 q-8 40 6 76" {s_(6, "#7F4C28")}/>'
         f'<ellipse cx="0" cy="-184" rx="128" ry="40" {o_("#E8BE86", 9)}/><ellipse cx="0" cy="-184" rx="78" ry="22" {s_(5, "#C08F56")}/>')
    o += G(x, y, 1, b) + G(x, y - 184, 1.25, pd)
    if pop: o += icepop(x, y - 184, 1.18, 4 * math.sin(t * 2) if melt < .02 else lerp(0, 7, melt), melt, t) if melt < .97 else G(x, y - 190, 1.18, f'<rect x="-46" y="-12" width="92" height="17" rx="8" {o_("#E9C48F", 6)}/>', rot=-10)
    return o
def sun(x, y, s, t, expr="happy"):
    ray = "".join(f'<path d="M-15 -104 L0 {-150-10*math.sin(t*4+i):.0f} L15 -104 Z" {o_("#FFC02E", 6)} transform="rotate({i*30+t*12:.1f})"/>' for i in range(12))
    e = "".join(f'<circle cx="{a}" cy="-12" r="10" fill="{INK2}"/><circle cx="{a+3}" cy="-16" r="4" fill="#fff"/>' for a in (-32, 32)) if expr == "happy" else f'<path d="M-48 -10 Q-32 -30 -16 -10 M16 -10 Q32 -30 48 -10" {s_(8)}/>'
    m = f'<path d="M-24 20 Q0 42 24 20" {s_(8)}/>' if expr == "happy" else f'<path d="M-36 14 Q0 26 36 14 Q30 58 0 58 Q-30 58 -36 14 Z" {o_("#6B1A2C", 7)}/><path d="M4 40 Q30 36 34 60 Q36 82 20 82 Q6 80 4 40 Z" {o_("#F27C86", 6)}/>'
    return glow(x, y, 330 * s, "#FFF0A0", .8) + G(x, y, s, ray + f'<circle r="94" {o_("#FFD84D", 8)}/>{e}<ellipse cx="-56" cy="18" rx="14" ry="9" fill="#FF8A5C" opacity=".7"/><ellipse cx="56" cy="18" rx="14" ry="9" fill="#FF8A5C" opacity=".7"/>{m}')
def cooler(x, y, s=1.0, lid=0.0):
    b = f'<ellipse cx="0" cy="4" rx="170" ry="24" fill="#1E5B3A" opacity=".35"/><rect x="-130" y="-130" width="260" height="134" rx="20" {o_("#3E7BE0", 9)}/><path d="M-126 -84 H126" {s_(16, "#fff")}/>' + G(0, -34, 1, f'<path d="M0 -26 V26 M-22 -13 L22 13 M-22 13 L22 -13" {s_(8, "#CFE6FF")}/>')
    b += (f'<path d="M-118 -130 H118" {s_(20, "#CFEFFF")}/>' if lid > .1 else "") + G(-130, -130, 1, f'<rect x="-8" y="-38" width="276" height="42" rx="16" {o_("#fff", 9)}/>', rot=-70 * lid)
    return G(x, y, s, b)
def tree_(x, y, s, t, col="#4DAF5B", col2="#37934A"):
    w = 5 * math.sin(t * 1.2 + x)
    return G(x, y, s, f'<path d="M-26 0 Q-12 -110 -22 -220 H22 Q12 -110 28 0 Z" {o_("#96623A")}/><g transform="translate({w:.1f},0)"><path d="M-150 -240 C-210 -330 -140 -420 -80 -410 C-60 -500 70 -510 90 -420 C170 -420 200 -320 146 -250 C110 -190 -100 -180 -150 -240 Z" {o_(col)}/><path d="M-90 -260 q30 26 60 4 M30 -250 q34 22 66 -8 M-60 -350 q26 22 54 0 M40 -360 q22 20 48 -2" {s_(7, col2)}/></g>')
def flower(x, y, s, col, t):
    p = "".join(f'<circle cx="{17*math.cos(a*1.2566):.0f}" cy="{17*math.sin(a*1.2566):.0f}" r="12" fill="{col}" stroke="{INK2}" stroke-width="4"/>' for a in range(5))
    return G(x, y, s, f'<path d="M0 0 Q4 -30 0 -56" {s_(7, "#2F8A44")}/><g transform="translate(0,-60)">{p}<circle r="10" fill="#FFE08A" stroke="{INK2}" stroke-width="4"/></g>', rot=5 * math.sin(t * 2 + x))
def puff(x, y, s): return G(x, y, s, f'<path d="M-120 0 C-160 -50 -100 -90 -70 -70 C-50 -130 40 -130 56 -76 C110 -100 150 -40 116 0 Z" fill="#fff" stroke="#9CCBE8" stroke-width="7" stroke-linejoin="round"/>')
def park(t, sx=850, sy=470, ss=.8, se="happy"):
    o = '<defs><linearGradient id="pk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#58BDF2"/><stop offset="1" stop-color="#D9F4FF"/></linearGradient><linearGradient id="gr" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8FD862"/><stop offset="1" stop-color="#4FAF4C"/></linearGradient></defs><rect x="-600" y="-600" width="2280" height="1900" fill="url(#pk)"/>'
    o += puff(180 + 12 * t % 1400, 520, .9) + puff(640 + 7 * t, 690, .65) + sun(sx, sy, ss, t, se)
    o += f'<path d="M-600 1060 Q-160 860 260 1000 Q620 830 960 960 Q1300 860 1700 1040 V1500 H-600 Z" {o_("#A9DE86")}/>' + tree_(60, 1130, .95, t) + tree_(1010, 1120, 1.0, t, "#5DBB63", "#419A50") + tree_(560, 1050, .5, t, "#69C06C", "#4AA257")
    o += f'<path d="M-600 1150 Q200 1080 540 1120 Q900 1160 1700 1090 V2600 H-600 Z" fill="url(#gr)" stroke="{INK2}" stroke-width="8"/>'
    o += "".join(f'<path d="M{a} {b} l-10 -26 M{a} {b} v-34 M{a} {b} l11 -25" {s_(6, "#3C9242")}/>' for a, b in ((90, 1230), (420, 1210), (700, 1230), (1000, 1260), (60, 1520), (390, 1600), (980, 1640), (640, 1760), (200, 1790), (860, 1840)))
    return o + "".join(flower(a, b, q, col, t) for a, b, q, col in ((40, 1330, .9, "#fff"), (1045, 1370, 1, "#FF8FB8"), (440, 1260, .7, "#C9A6FF"), (120, 1690, 1.2, "#FF8FB8"), (930, 1740, 1.25, "#fff"), (560, 1850, 1.2, "#C9A6FF")))
