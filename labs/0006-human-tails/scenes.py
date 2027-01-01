"""Impossible Lab 5: What if humans had tails?"""
from lab import *
MOOD = "lab"
TAG = "ANVI & AMAY'S IMPOSSIBLE LAB"
FY = 1440
WOOD, WOOD2, LEAF, LEAF2, LEAF3 = "#C98A4E", "#9C6232", "#4FBF5B", "#2F9A50", "#1F7A4A"
BONE, FUR, FUR2 = "#FFF6DF", "#8A4B2A", "#F2C79A"
def tag(): return series_tag(TAG)
def title(s, size, u=1.0, col=YEL, rot=0, y=262): return txt(540, y, s, size, col, sw=30, pop=back(u), rot=rot)

# ---- the jungle treehouse ----
def leafy(x, y, r, col, t, seed=0):
    b = "".join(f'<circle cx="{r*.72*math.cos(i*1.05):.0f}" cy="{r*.5*math.sin(i*1.05):.0f}" r="{r*.5:.0f}"/>' for i in range(6))
    return G(x + 7 * math.sin(t * 1.3 + seed), y, 1, f'<g fill="{INK}" stroke="{INK}" stroke-width="18">{b}</g><g fill="{col}">{b}<circle r="{r*.6:.0f}"/></g>')
def jungle(t, deck=True, dx=0):
    """Green jungle with a wooden treehouse deck. dx slides the far trees for camera moves."""
    o = '<defs><linearGradient id="jg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0E8F86"/><stop offset="0.6" stop-color="#BDF0A0"/><stop offset="1" stop-color="#FFF0A8"/></linearGradient></defs><rect x="-300" y="-300" width="1680" height="2620" fill="url(#jg)"/>'
    o += "".join(f'<path d="M{200+i*260} -300 L{-100+i*300} 1500 L{60+i*300} 1500 L{280+i*260} -300 Z" fill="#fff" opacity="{.08+.04*math.sin(t+i):.2f}"/>' for i in range(4))
    for i, x in enumerate((90, 400, 720, 1010)):
        o += f'<path d="M{x-dx*.3-26:.0f} -300 V1500 H{x-dx*.3+34:.0f} V-300 Z" fill="#4E9E76" opacity="0.6"/>'
    for i in range(7): o += leafy(i * 190 - 40 - dx * .3, 1190 + 30 * (i % 2), 150, "#3DA868", t, i)
    for sd, x in ((-1, -20), (1, 1100)):
        o += f'<path d="M{x-70} -300 Q{x-40} 700 {x-90} 2300 H{x+90} Q{x+40} 700 {x+70} -300 Z" fill="{WOOD2}" {st(12)}/><path d="M{x-20} 300 q14 90 0 180 M{x+22} 700 q-14 90 0 180" fill="none" {st(8, "#7A4822")}/>'
    for i in range(8): o += leafy(i * 170 - 50, 20 + 46 * (i % 2), 175, [LEAF, LEAF2, LEAF3][i % 3], t, i * 2)
    if deck:
        o += f'<path d="M-300 1120 H1380 M-300 1230 H1380" {st(30)}/><path d="M-300 1120 H1380 M-300 1230 H1380" {st(14, "#F3D28B")}/>' + "".join(f'<path d="M{x} 1090 V1330" {st(46)}/><path d="M{x} 1090 V1330" {st(28, WOOD)}/>' for x in (-60, 220, 500, 780, 1060))
        o += f'<rect x="-300" y="1318" width="1680" height="1000" fill="{WOOD}"/><path d="M-300 1318 H1380" {st(12)}/>' + "".join(f'<path d="M-300 {y} H1380" {st(7, WOOD2)}/>' for y in (1400, 1500, 1620, 1760)) + "".join(f'<path d="M{x} {y} v{h}" {st(7, WOOD2)}/>' for x, y, h in ((180, 1324, 74), (760, 1324, 74), (420, 1404, 92), (940, 1404, 92), (200, 1504, 112), (700, 1504, 112), (460, 1624, 130)))
    return o

# ---- tails and props ----
def curve(P):
    """Smooth path through points."""
    d = f"M{P[0][0]:.1f} {P[0][1]:.1f}"; n = len(P)
    for i in range(n - 1):
        a, b, c_, e = P[max(0, i - 1)], P[i], P[i + 1], P[min(n - 1, i + 2)]
        d += f" C{b[0]+(c_[0]-a[0])/6:.1f} {b[1]+(c_[1]-a[1])/6:.1f} {c_[0]-(e[0]-b[0])/6:.1f} {c_[1]-(e[1]-b[1])/6:.1f} {c_[0]:.1f} {c_[1]:.1f}"
    return d
def tail(P, col, w=40, stripe=None, tip=None):
    d = curve(P); o = f'<path d="{d}" fill="none" {st(w+18)}/><path d="{d}" fill="none" {st(w, col)}/>'
    if stripe: o += f'<path d="{d}" fill="none" stroke="{stripe}" stroke-width="{w}" stroke-dasharray="16 34"/>'
    if tip: o += f'<path d="{curve(P[-2:])}" fill="none" {st(w, tip)}/>'
    return o
def banana(x, y, s=1.0, rot=0):
    return G(x, y, s, f'<path d="M-8 -70 Q-4 30 84 44 Q96 50 84 62 Q-60 84 -50 -66 Q-34 -84 -8 -70 Z" fill="{YEL}" {st(9)}/><path d="M-30 -60 Q-30 30 60 52" fill="none" {st(6, "#E0A91E")}/><path d="M-46 -72 L-40 -98 L-20 -96 L-12 -72 Z" fill="#7A5A1E" {st(7)}/>', rot=rot)
def juice(x, y, s=1.0):
    return G(x, y, s, f'<path d="M16 -60 L34 -128 L62 -134" fill="none" {st(20)}/><path d="M16 -60 L34 -128 L62 -134" fill="none" {st(9, PINK)}/><path d="M-40 -66 H40 L30 40 H-30 Z" fill="{ORANGE}" {st(9)}/><path d="M-46 -74 H46 V-54 H-46 Z" fill="#fff" {st(8)}/>')
def mango(x, y, s=1.0, rot=0):
    return G(x, y, s, f'<path d="M0 -50 C56 -56 72 20 24 52 C-30 76 -72 30 -56 -14 C-46 -40 -24 -50 0 -50 Z" fill="#FFB02E" {st(8)}/><path d="M6 -46 C50 -46 62 6 40 34" fill="none" {st(12, "#FF7A4A")}/><path d="M0 -50 q30 -44 62 -28 q-20 34 -62 28 Z" fill="{LEAF}" {st(6)}/>', rot=rot)
def spider_monkey(x, y, s, t, chew=0.0):
    """Hangs by its tail alone from a branch at (x, y), with both hands full of fruit."""
    sw = 7 * math.sin(t * 2.4); F = FUR
    limb_ = lambda d, w=40: f'<path d="{d}" fill="none" {st(w+18)}/><path d="{d}" fill="none" {st(w, F)}/>'
    b = tail([(-48, -16), (-20, -56), (34, -46), (44, 6), (30, 90), (70, 200), (150, 300), (120, 390)], F, 38)
    k = 8 * math.sin(t * 5)
    b += limb_(f"M110 420 Q{200+k:.0f} 470 {176+k:.0f} 570") + limb_(f"M70 440 Q{120-k:.0f} 520 {84-k:.0f} 600")
    b += "".join(f'<ellipse cx="{a:.0f}" cy="{q}" rx="34" ry="22" fill="{FUR2}" {st(8)}/>' for a, q in ((180 + k, 580), (88 - k, 610)))
    b += f'<ellipse cx="20" cy="400" rx="135" ry="92" fill="{F}" {st(11)} transform="rotate(12 20 400)"/><ellipse cx="6" cy="424" rx="92" ry="54" fill="{FUR2}" transform="rotate(12 6 424)"/>'
    hx = 5 * math.sin(t * 3)
    b += limb_(f"M-60 400 Q-70 560 {-190+hx:.0f} 540") + mango(-216 + hx, 560, .85, 10)
    lift = 26 * abs(math.sin(t * 4)) * chew
    head = f'<circle cx="-112" cy="6" r="34" fill="{FUR2}" {st(9)}/><circle cx="112" cy="6" r="34" fill="{FUR2}" {st(9)}/><path d="M-30 -104 Q-20 -150 8 -152 Q0 -130 24 -136 Q24 -116 36 -104 Z" fill="{F}" {st(8)}/><circle r="112" fill="{F}" {st(11)}/><path d="M0 -50 C40 -96 104 -46 78 14 C90 84 -90 84 -78 14 C-104 -46 -40 -96 0 -50 Z" fill="{FUR2}"/>'
    head += eye(-38, -10, .5, .1, 27, 33, blink=(t % 2.7) < .12) + eye(38, -10, .5, .1, 27, 33, blink=(t % 2.7) < .12) + mouth("grin", 46, 0) + f'<circle cx="-8" cy="26" r="5" fill="{INK}"/><circle cx="8" cy="26" r="5" fill="{INK}"/>'
    b += G(-120, 330, 1, head, rot=-8 + 4 * math.sin(t * 4))
    b += limb_(f"M20 440 Q40 560 {0:.0f} {520-lift:.0f}") + banana(6, 520 - lift, .9, 0)
    return G(x, y, s, b, rot=sw)
def side_cat(x, y, s, t, bal):
    """Pickle walking on a rope, seen from the side, facing right. The tail swings against the wobble."""
    P, P2 = "#7A6BD8", "#5B4DB8"; tl = -bal
    b = tail([(-150, -190), (-230, -230), (-270 + 60 * tl, -340), (-250 + 190 * tl, -450)], P, 34, tip="#E9E4FF")
    for i, lx in enumerate((-112, -62, 84, 130)):
        k = 20 * math.sin(t * 7 + i * 1.7); up = max(0, math.cos(t * 7 + i * 1.7)) * 14
        b += f'<path d="M{lx} -120 L{lx+k:.0f} {-16-up:.0f}" fill="none" {st(54)}/><path d="M{lx} -120 L{lx+k:.0f} {-16-up:.0f}" fill="none" {st(36, P2 if i % 2 else P)}/><ellipse cx="{lx+k+6:.0f}" cy="{-12-up:.0f}" rx="28" ry="16" fill="#E9E4FF" {st(7)}/>'
    b += f'<path d="M-170 -150 C-180 -250 -60 -236 20 -232 C130 -240 180 -200 170 -130 C160 -70 -160 -70 -170 -150 Z" fill="{P}" {st(10)}/>' + "".join(f'<path d="M{a} -228 q10 30 0 56" fill="none" {st(11, P2)}/>' for a in (-80, -30, 20))
    h = (f'<path d="M-84 -60 L-92 -164 L-26 -112 Z M84 -60 L92 -164 L26 -112 Z" fill="{P}" {st(9)}/><path d="M-74 -96 L-78 -140 L-48 -116 Z M74 -96 L78 -140 L48 -116 Z" fill="#FF9CC2"/><ellipse rx="112" ry="90" fill="{P}" {st(10)}/><path d="M-14 -84 v30 M0 -88 v40 M14 -84 v30" {st(8, P2)}/>'
         + "".join(f'<ellipse cx="{e}" cy="-6" rx="27" ry="24" fill="{YEL}" {st(8)}/><ellipse cx="{e+8}" cy="-4" rx="8" ry="18" fill="{INK}"/><path d="M{e-30} -22 H{e+30}" {st(17)}/><path d="M{e-26} -28 H{e+26}" {st(9, P)}/>' for e in (-44, 48))
         + f'<path d="M-8 24 H12 L2 36 Z" fill="{PINK}" {st(6)}/><path d="M2 36 Q-12 54 -26 44 M2 36 Q16 54 30 44" fill="none" {st(7)}/><path d="M-76 30 l-52 -8 M-76 44 l-50 10 M80 30 l52 -8 M80 44 l50 10" {st(6)}/>')
    return G(x, y, s, b + G(186, -262, 1, h, rot=-6 * bal), rot=9 * bal)

# ---- the skeleton, seen from the side ----
def bone(x0, y0, x1, y1, w=26):
    a = math.atan2(y1 - y0, x1 - x0); nx, ny = -math.sin(a) * w * .5, math.cos(a) * w * .5
    K = [(x0 + nx, y0 + ny), (x0 - nx, y0 - ny), (x1 + nx, y1 + ny), (x1 - nx, y1 - ny)]
    ln = f'M{x0:.0f} {y0:.0f} L{x1:.0f} {y1:.0f}'
    return f'<path d="{ln}" {st(w+16)}/>' + "".join(f'<circle cx="{a_:.0f}" cy="{b_:.0f}" r="{w*.62+8:.0f}" fill="{INK}"/>' for a_, b_ in K) + f'<path d="{ln}" {st(w, BONE)}/>' + "".join(f'<circle cx="{a_:.0f}" cy="{b_:.0f}" r="{w*.62:.0f}" fill="{BONE}"/>' for a_, b_ in K)
SPINE = [(6, -300), (-14, -262), (-30, -224), (-38, -186), (-36, -148), (-24, -110), (-10, -72), (-6, -34)]
def vert(x, y, rot, w=46, h=27, col=BONE): return G(x, y, 1, f'<rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" rx="10" fill="{col}" {st(8)}/>', rot=rot)
def bones(x, y, s, t, lit=0.0, wag=0.0):
    """A friendly skeleton facing right, hip at (x, y). lit (0 to 1) turns the tailbone pink."""
    k = 10 * math.sin(t * 4); hd = 5 * math.sin(t * 3)
    b = bone(14, 20, 34, 170) + bone(34, 196, 14, 330) + f'<path d="M-16 372 q0 -36 34 -34 q66 4 82 34 Z" fill="{BONE}" {st(8)}/>'      # leg and foot
    b += "".join(vert(*SPINE[i], -14 + i * 5) for i in range(len(SPINE)))
    b += "".join(f'<path d="M{-30+i*-1} {-262+i*34} Q{96-i*6} {-280+i*34} {84-i*7} {-226+i*34}" fill="none" {st(28)}/><path d="M{-30+i*-1} {-262+i*34} Q{96-i*6} {-280+i*34} {84-i*7} {-226+i*34}" fill="none" {st(13, BONE)}/>' for i in range(4))
    b += f'<path d="M-44 -18 C-50 -60 60 -70 62 -16 C64 30 40 44 12 42 C-12 40 -40 30 -44 -18 Z" fill="{BONE}" {st(9)}/><circle cx="16" cy="6" r="17" fill="#2A5B8C" {st(7)}/>'
    col = BONE if lit <= 0 else PINK; r = wag * 16 * math.sin(t * 14)
    b += f'<g transform="translate(-40,14) rotate({r:.1f})">' + vert(-8, 4, 22, 32, 21, col) + vert(-11, 24, 8, 27, 19, col) + vert(-9, 42, -10, 21, 17, col) + '</g>'
    b += bone(10, -262, -26, -136, 20) + bone(-26, -118, 74, -74 + k, 20) + f'<circle cx="96" cy="{-70+k:.0f}" r="21" fill="{BONE}" {st(8)}/>'   # arm, bent at the elbow
    sk = f'<path d="M-84 -60 C-90 -160 80 -170 88 -70 C92 -40 84 -28 74 -20 V14 Q70 32 40 32 H-4 Q-20 30 -24 8 C-60 4 -80 -20 -84 -60 Z" fill="{BONE}" {st(10)}/><ellipse cx="34" cy="-58" rx="27" ry="31" fill="{INK}"/><circle cx="42" cy="-68" r="9" fill="#fff"/><path d="M82 -34 q-14 0 -12 12" fill="none" {st(8)}/><path d="M8 2 Q40 22 74 0 M26 4 v13 M46 6 v13" fill="none" {st(7)}/><ellipse cx="-14" cy="-22" rx="18" ry="11" fill="{PINK}" opacity="0.6"/>'
    return G(x, y, s, b + G(10, -336, 1, sk, rot=hd))
def screen(t, body, u=1.0):
    """The big X-ray screen."""
    g = "".join(f'<path d="M-430 {y} H430" stroke="#4C86BD" stroke-width="4" opacity="0.5"/>' for y in range(-440, 480, 110)) + "".join(f'<path d="M{x} -500 V500" stroke="#4C86BD" stroke-width="4" opacity="0.5"/>' for x in range(-385, 430, 110))
    y = -470 + (t * 300) % 940
    return G(540, 885, back(u), f'<defs><clipPath id="xr"><rect x="-430" y="-490" width="860" height="980" rx="60"/></clipPath></defs><rect x="-452" y="-500" width="904" height="1024" rx="76" fill="{INK}"/><rect x="-430" y="-490" width="860" height="980" rx="60" fill="#2A5B8C"/><g clip-path="url(#xr)">{glow(0, 0, 560, "#7FD0FF", .5)}{g}{body}<rect x="-430" y="{y:.0f}" width="860" height="14" fill="{MINT}" opacity="0.35"/></g><rect x="-430" y="-490" width="860" height="980" rx="60" fill="none" {st(40)}/><rect x="-430" y="-490" width="860" height="980" rx="60" fill="none" {st(22, TEAL)}/>')
def spot(x, y, tx, ty, letter, name, col, u, t, ph, r=46):
    """A pulsing ring on the clue at (x, y), with its label at (tx, ty)."""
    if u <= 0: return ""
    a = math.atan2(ty - y, tx - x); k = 1 + .14 * math.sin(t * 7 + ph); w = text_w(name, 44) + 60
    x0, y0 = x + r * math.cos(a), y + r * math.sin(a); ln = f'<path d="M{x0:.0f} {y0:.0f} L{tx} {ty}" {st(20)}/><path d="M{x0:.0f} {y0:.0f} L{tx} {ty}" {st(9, col)}/>'
    return ln + G(x, y, k * back(u), f'<circle r="{r}" fill="{col}" fill-opacity="0.12" {st(20)}/><circle r="{r}" fill="none" {st(10, col)}/>') + pill(tx + 32, ty, name, 44, col, pop=back(u)) + G(tx + 32 - w / 2 - 20, ty, back(u), f'<circle r="42" fill="#fff" {st(9)}/>') + txt(tx + 32 - w / 2 - 20, ty + 1, letter, 54, INK, sw=0, pop=back(u))

# ---- scenes ----
def s0(c):
    t = c.t; a = c.st(1); g = ease((t - a + .1) / .35); got = t > a + .25; w = math.sin(t * 4)
    o = jungle(t)
    # bananas hanging from a vine on the right
    o += f'<path d="M700 380 V560" {st(20)}/><path d="M700 380 V560" {st(9, LEAF2)}/>' + "".join(banana(700 + i * 46, 640 + 8 * abs(i), .95, i * 22 + 2 * w) for i in (-1, 1)) + ("" if got else banana(700, 650, 1, 0))
    tx, ty = lerp(760, 712, g), lerp(880, 690, g)
    if got: q = ease((t - a - .25) / .4); tx, ty = lerp(712, 690, q), lerp(690, 830, q)
    tx += 20 * w * (1 - g); P = [(500, 1270), (620, 1335), (710, 1260), (738 + 10 * w, 1080), (tx + 34, ty + 90), (tx, ty)]
    at = tail(P, FUR, 42, tip=FUR2)
    if got: at += banana(tx - 4, ty - 8, .95, 20 * math.sin(t * 9)) + tail([(tx + 52, ty + 60), (tx + 46, ty + 6), (tx - 20, ty + 4), (tx - 48, ty + 26)], FUR, 34)
    av = tail([(930, 1330), (1010, 1330), (1040, 1230 + 20 * w), (1000 + 40 * w, 1120)], "#FF9F43", 34, "#E0701E", "#fff")
    held = juice(-168, -292, .8) + cookie(196, -292, .8)
    o += av + person(c, "ANVI", 930, FY + 20, .74, "down" if t < a else "wide", "wow" if t < .8 or t > a + .25 else "grin", look=(-.7, -.5), seed=1.3, hop=30 * abs(math.sin((t - a) * 7)) if t > a else 0)
    o += at + person(c, "AMAY", 410, FY, 1.0, ((-170, -240), (190, -240)), "wow" if t < a else "grin", look=(.9, -.1 if t < a else -.6), held=held, tilt=4)
    o += bot(c, 110, FY + 70, .56, ((-170, -200), (190, -330)), "wow", look=(.8, -.1), giggle=.2)
    return camera(o, 540, 945, 1 + .05 * ease(t / c.dur)) + tag() + title("WHAT IF HUMANS", 116, t / .2 + .4) + title("HAD TAILS?", 150, t / .2 + .3, "#fff", y=400)
def s1(c):
    t = c.t; b = c.st(1); p = ease((t - b + .2) / .5); dx = 1080 * p; bal = math.sin(t * 3.4)
    o = jungle(t, False, dx)
    m = f'<path d="M-200 520 Q400 470 1000 540" fill="none" {st(74)}/><path d="M-200 520 Q400 470 1000 540" fill="none" {st(54, WOOD2)}/>' + leafy(120, 520, 90, LEAF, t) + leafy(930, 540, 110, LEAF2, t, 3)
    m += spider_monkey(600, 500, 1.06, t, 1)
    X = 1080; ry = lambda x: 1180 + 70 * math.sin(math.pi * clamp((x + 100) / 1280)) + 8 * math.sin(t * 7)
    cx = lerp(380, 620, clamp((t - b) / max(.1, c.dur - b)))
    m += f'<path d="M{X-20} 1180 Q{X+540} {1320+16*math.sin(t*7):.0f} {X+1180} 1180" fill="none" {st(30)}/><path d="M{X-20} 1180 Q{X+540} {1320+16*math.sin(t*7):.0f} {X+1180} 1180" fill="none" {st(15, "#F3D28B")}/>'
    m += side_cat(X + cx, ry(cx) + 6, 1.22, t, bal)
    o += G(-dx, 0, 1, m)
    o = camera(o, 540, 945, 1.03) + tag()
    o += (title("IT CAN GRIP!", 136, (t - .2) / .25, rot=-2) if t < b - .1 else title("IT HELPS BALANCE!", 112, (t - b) / .25, rot=2))
    if t < b - .1: return o + pill(540, 1290, "LOOK! NO HANDS!", 62, PINK, rot=3 * math.sin(t * 5), pop=back((t - .8) / .25))
    return o + pill(540, 400, "WOBBLE... SWISH... STEADY!", 50, "#6A5CFF", pop=back((t - b - .4) / .25))
SX, SY, SS = 540, 930, 1.0
def spots(t, u):
    # elbow, tailbone, toe in screen units (centre of the screen is 0, 0; the skeleton's hip is at 0, 50)
    return (spot(-26, -78, -250, -210, "A", "ELBOW", ORANGE, u(0), t, 0) + spot(-50, 88, -262, 100, "B", "BACK", "#6A5CFF", u(1), t, 2) + spot(86, 410, 205, 105, "C", "BIG TOE", "#0FA294", u(2), t, 4))
def kids(c, e1, e2, h1, h2, l1=(.7, -.6), l2=(-.7, -.6), hop=(0, 0)):
    return person(c, "AMAY", 128, FY + 50, .62, h1, e1, look=l1, hop=hop[0]) + person(c, "ANVI", 955, FY + 50, .72, h2, e2, look=l2, seed=1.3, flip=True, hop=hop[1])
def s2(c):
    t = c.t; q = c.st(1); left = 3 - (t - q); n = max(.1, c.en(0) - 1.2)
    o = jungle(t) + screen(t, bones(0, 50, 1, t) + spots(t, lambda i: (t - n - i * .3) / .3), t / .3 + .3)
    o += kids(c, "think" if t > q else "wow", "happy" if t < q else "smug", "chin" if t > q else "head", "point")
    o = camera(o, 540, 945, 1.0) + tag() + title("YOU HAVE A BIT OF TAIL!", 88, t / .25)
    return o + (countdown(830, 560, max(.01, left), 3, 96) if t >= q else "")
def s3(c):
    t = c.t; b = c.st(1); a = c.st(2); T = c.en(2); z = ease((t - b + .25) / .6); gr = ease((t - a - .7) / 1.0); fade = 1 - ease((t - T + .25) / .5)
    k = lerp(1, 2.5, z); wv = math.sin(t * 4)
    body = bones(0, 50, 1, t, 1 if t > b - .1 else 0, z)
    if gr > 0 and fade > 0:   # the long-ago tail, drawn as a dashed ghost
        d = curve([(-54, 112), (-82, 130), (-110, 110 + 6 * wv), (-122, 62), (-106 + 8 * wv, 20), (-124 + 10 * wv, -14)])
        body += f'<g opacity="{fade:.2f}"><path d="{d}" fill="none" stroke="#fff" stroke-width="{24*gr:.1f}" stroke-linecap="round" opacity="0.35"/><path d="{d}" fill="none" stroke="#fff" stroke-width="5" stroke-dasharray="12 11"/></g>'
    inner = f'<g transform="scale({k:.3f}) translate({40*z*.9:.1f},{-102*z:.1f})">{body}</g>'
    o = jungle(t) + screen(t, inner)
    o += kids(c, "wow" if t < T - .8 else "grin", "happy", "head" if t > b else "chin", "point", hop=(34 * abs(math.sin((t - b) * 7)) if b < t < b + 1 else 0, 0))
    if t > b + .45: o += pill(330, 1050, "TAILBONE", 60, PINK, pop=back((t - b - .45) / .25)) + f'<path d="M440 1000 V935 M414 962 L440 932 L466 962" fill="none" {st(30)}/><path d="M440 1000 V935 M414 962 L440 932 L466 962" fill="none" {st(14, PINK)}/>'
    o = camera(o, 540, 945, 1.0) + tag()
    o += title("B! YOUR TAILBONE!", 112, (t - b) / .22, rot=-2) if t > b else title("IT'S HIDING AT...", 104, t / .2)
    return o + (pill(330, 520, "LONG, LONG AGO", 46, "#6A5CFF", pop=back((t - a - .9) / .25) * max(.001, fade)) if gr > 0 and fade > .02 else "")
def s4(c):
    t = c.t; a, b, e = c.st(1), c.st(2), c.en(2); hit = a - .35
    rate = 7 if t < hit else 13; ph = 7 * min(t, hit) + 13 * max(0, t - hit); amp = lerp(.45, 1, ease((t - .6) / max(.1, hit - .6)))
    fly = ease((t - e + .15) / .9); sw = math.sin(ph) * amp; X = 540; up = 560 * fly
    o = jungle(t)
    # fruit on a vine, knocked off by the tail
    vy = lambda x: 400 + 70 * math.sin(math.pi * x / 1080)
    o += f'<path d="M-20 390 Q540 {540 + 8 * math.sin(t * 2):.0f} 1100 390" fill="none" {st(22)}/><path d="M-20 390 Q540 {540 + 8 * math.sin(t * 2):.0f} 1100 390" fill="none" {st(10, LEAF2)}/>'
    FR = [(130, 0), (255, 1), (385, 0), (700, 1), (825, 0), (950, 1)]
    for i, (fx, kd) in enumerate(FR):
        k = t - hit - .09 * i
        if k < 0: px, py, r = fx, vy(fx) + 72, 4 * math.sin(t * 6 + i)
        else: vx = (-1 if fx < 540 else 1) * (240 + 70 * (i % 3)); px, py, r = fx + vx * k, vy(fx) + 72 - (300 + 90 * (i % 2)) * k + 1500 * k * k, 500 * k
        if py < 2050: o += banana(px, py, .8, r) if kd == 0 else mango(px, py, .9, r)
    # the tail itself: sways behind GiggleBot, or spins like a propeller when it takes off
    if fly <= 0:
        pt = lambda r_, lag: (X + r_ * math.sin(.62 * math.sin(ph - lag) * amp), 1330 - r_ * math.cos(.62 * math.sin(ph - lag) * amp))   # a big metronome
        P = [(X, 1330), pt(200, 0), pt(420, .25), pt(600, .5), pt(700, .65)]; tip = P[-1]
        tl = tail(P, "#FF9F43", 52, "#E0701E", "#fff") + cat(tip[0], tip[1] + 24, .5, t, "smug" if t < hit else "wow", math.sin(ph - .65))
    else:
        cy = 1340 - up; rr = 330
        tl = "".join(f'<ellipse cx="{X}" cy="{cy:.0f}" rx="{rr-i*50}" ry="{70-i*12}" fill="none" stroke="{["#FF9F43", "#E0701E", "#fff"][i]}" stroke-width="22" stroke-dasharray="{190-i*30} 90" stroke-dashoffset="{t*2600:.0f}" opacity="0.9"/>' for i in range(3)) + f'<path d="M{X} {cy-60:.0f} L{X+rr*math.cos(t*26):.0f} {cy+70*math.sin(t*26):.0f}" {st(56)}/><path d="M{X} {cy-60:.0f} L{X+rr*math.cos(t*26):.0f} {cy+70*math.sin(t*26):.0f}" {st(38, "#FF9F43")}/>'
    o += tl
    lean = 12 * sw if t > hit else 4 * sw
    o += G(X, FY + 20, 1, bot(c, 0, 0, .95, ((-215, -330), (215, -330)) if t < a or t > b else ((-200, -240), (200, -240)), "happy" if t < hit else "laugh", giggle=.1 if t < hit else .9, roll=t * 120, hop=up), rot=lean * .5 * (1 - fly))
    h1, h2 = ("wide", "down") if t < hit else ("head", "head")
    duck = lambda p: 20 * abs(math.sin(t * 8 + p)) if t > hit else 0
    o += person(c, "AMAY", 150, FY + 60, .74, h1 if t < a else "wide" if t < b else "head", "grin" if t < hit else "worried", look=(.8, -.2 - .8 * fly), hop=duck(0)) + person(c, "ANVI", 935, FY + 60, .8, h2, "happy" if t < hit else "wow" if t < b else "laugh", look=(-.8, -.2 - .8 * fly), seed=1.3, hop=duck(1))
    if fly > 0: o += cat(lerp(700, 560, ease(fly * 1.5)), lerp(620, FY + 24, clamp(fly * 1.5) ** 2), .5, t, "wow" if fly < .66 else "smug", 0)
    sh = 9 * math.sin(t * 50) * clamp(1 - (t - hit) * 1.5) if t > hit else 0
    o = camera(o, 540 + sh, 945, 1.0) + tag()
    if t < hit: return o + title("GIGGLEBOT'S WAGGY TAIL!", 78, t / .25)
    if fly <= 0: return o + title("WAG ATTACK!", 148, (t - hit) / .18, ORANGE, -3)
    return o + title("TOO HAPPY!", 156, (t - e + .15) / .2, rot=-3)
def s5(c):
    t = c.t; a = c.st(1); tg = c.en(1) + .15; sec = c.st(0) + (c.en(0) - c.st(0)) * .56; z = ease((t - tg) * 4); got = t > a
    sw = 3.2 * math.sin(t * 2.2); S = 1.08; hp = 70 * math.sin(math.pi * clamp((t - a - .5) / .45)) if got else 0
    o = jungle(t)
    o += f'<path d="M-200 300 Q540 250 1280 310" fill="none" {st(84)}/><path d="M-200 300 Q540 250 1280 310" fill="none" {st(64, WOOD2)}/>'
    sy = 1330   # top of the swing seat, in swing units
    seat = "".join(f'<path d="M{x} 300 V{sy}" {st(30)}/><path d="M{x} 300 V{sy}" {st(15, "#F3D28B")}/>' for x in (130, 950)) + f'<rect x="80" y="{sy}" width="920" height="56" rx="20" fill="{ORANGE}" {st(12)}/><path d="M120 {sy+18} H960" {st(8, "#FFB27A")}/>'
    k = 9 * math.sin(t * 3)
    am = person(c, "AMAY", 340, sy + 108 * S, S, ((-225, -560), (128, -165)) if not got else ((-165, -130), (165, -130)) if t < a + 1.5 else "up", "happy" if not got else "wow" if t < tg else "laugh", look=(.7, .2) if not got else (.4, .9) if t < tg else (0, 0), walk=t * 3, hop=hp)
    an = person(c, "ANVI", 735, sy + 108 * S * .86, S, "down" if t < sec else ((-128, -165), (190, -330)), "happy" if not got else "laugh", look=(0, 0) if not got else (-.8, 0), walk=t * 3 + 1.5, seed=1.3)
    sg = seat + re_shadow(am) + re_shadow(an)
    o += f'<g transform="rotate({sw:.2f} 540 300)">{sg}</g>'
    o = camera(o, 540, 960, 1.0) + (confetti(t) if t > tg else "") + tag()
    if t < tg:
        if t < sec:
            o += title("TAILS GRIP AND BALANCE!", 80, t / .25) + G(330, 490 + 6 * math.sin(t * 4), .52 * back((t - .2) / .3), f'<circle r="150" fill="{SKY}" {st(14)}/><g transform="translate(20,-230) scale(.72)">{spider_monkey(0, 60, 1, t)}</g>') + G(750, 520 + 6 * math.sin(t * 4 + 2), .62 * back((t - .5) / .3), f'<circle r="150" fill="{MINT}" {st(14)}/><g transform="translate(0,120) scale(.6)">{side_cat(0, 0, 1, t, math.sin(t*4))}</g>')
        else: o += title("YOUR TAILBONE HELPS YOU SIT!" if not got else "YES, YOU ARE!", 66 if not got else 140, (t - (sec if not got else a + .9)) / .25)
        return o
    return o + txt(540, 330, "LITTLE GIGGLES.", 118, YEL, sw=32, pop=back((t - tg) / .25)) + txt(540, 460, "BIG DISCOVERIES.", 118, "#fff", sw=32, pop=back((t - tg - .2) / .25) if t > tg + .2 else 0) + pill(540, 630, "LIKE & SUBSCRIBE!", 74, "#E62117", pop=back((t - tg - .4) / .25) * (1 + .04 * math.sin(t * 9)) if t > tg + .4 else 0)
def re_shadow(svg):
    """Sitting on a swing: drop the floor shadow that person() draws first."""
    return svg[svg.index("/>") + 2:]
SCENES = [s0, s1, s2, s3, s4, s5]
def sfx(i, c):
    if i == 0: return [(0, "boing", .8), (.25, "ding", .5), (c.st(1) + .2, "pop", 1.2)]
    if i == 1: return [(.1, "slideup", .4), (.8, "pop", .9), (c.st(1) - .2, "whoosh", .8), (c.st(1) + .4, "sneak", .6)]
    if i == 2: return [(.02, "whoosh", .5)] + [(max(.1, c.en(0) - 1.2) + k * .3, "pop", .8) for k in range(3)] + [(c.st(1) + k * .5, "tick", 1.2 if k % 2 == 0 else .5) for k in range(6)]
    if i == 3: return [(.02, "sneak", .6), (c.st(1), "tada", .8), (c.st(2) + .7, "slideup", .35)]
    if i == 4: h = c.st(1) - .35; return [(.05, "boing", .6), (h, "slam", 1), (h + .2, "boing", .7), (h + .5, "pop", .8), (c.st(2) - .1, "boing", .6), (c.en(2) - .1, "slideup", 1), (c.en(2), "whoosh", .9)]
    return [(.05, "pop", .7), (.4, "pop", .7), (c.st(1) + .5, "boing", .7), (c.en(1) + .15, "tada", .8), (c.en(1) + .55, "ding", .8)]
