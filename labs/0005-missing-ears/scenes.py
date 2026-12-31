"""Impossible Lab 4: Why can't we see our own ears?"""
from lab import *
MOOD = "lab"
TAG = "ANVI & AMAY'S IMPOSSIBLE LAB"
FY = 1440
SEE, CREAM = "#FFE88A", "#FFF4DC"
def tag(): return series_tag(TAG)
def title(s, size, u=1.0, col=YEL, rot=0, y=262): return txt(540, y, s, size, col, sw=30, pop=back(u), rot=rot)

# ---- the funfair ----
def tent(x, y, s, a, b, t):
    n = 6; o = ""
    for i in range(n):
        x0, x1 = -170 + i * 340 / n, -170 + (i + 1) * 340 / n
        o += f'<path d="M{x0:.0f} -210 H{x1:.0f} L{x1:.0f} 0 H{x0:.0f} Z" fill="{a if i%2 else b}"/><path d="M0 -370 L{x0*1.16:.0f} -200 H{x1*1.16:.0f} Z" fill="{b if i%2 else a}"/>'
        o += f'<path d="M{x0*1.16:.0f} -204 a{19.7*1.67:.0f} 30 0 0 0 {340/n*1.16:.0f} 0 Z" fill="{b if i%2 else a}" {st(6)}/>'
    o += f'<path d="M-170 -200 V0 H170 V-200 M0 -370 L-198 -202 H198 Z" fill="none" {st(10)}/><path d="M-46 0 Q-40 -120 0 -160 Q40 -120 46 0 Z" fill="#4A2A80" {st(8)}/><path d="M0 -368 V-440" {st(9)}/><path d="M4 -438 q30 {-12+8*math.sin(t*6):.0f} 62 8 q-28 {12+6*math.sin(t*6):.0f} -62 30 Z" fill="{PINK}" {st(7)}/>'
    return G(x, y, s, o)
def wheel(x, y, r, t):
    o = f'<path d="M{x} {y} L{x-150} {y+r+220} M{x} {y} L{x+150} {y+r+220}" {st(34)}/><path d="M{x} {y} L{x-150} {y+r+220} M{x} {y} L{x+150} {y+r+220}" {st(18, "#fff")}/>'
    o += f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" {st(28)}/><circle cx="{x}" cy="{y}" r="{r}" fill="none" {st(13, PINK)}/>'
    P = [(x + r * math.cos(t * .5 + i * math.pi / 4), y + r * math.sin(t * .5 + i * math.pi / 4)) for i in range(8)]
    o += "".join(f'<path d="M{x} {y} L{a:.0f} {b:.0f}" {st(9, "#6A5CFF")}/>' for a, b in P) + f'<circle cx="{x}" cy="{y}" r="34" fill="{YEL}" {st(9)}/>'
    for i, (a, b) in enumerate(P):
        o += G(a, b, 1, f'<path d="M-36 14 H36 Q34 58 0 58 Q-34 58 -36 14 Z" fill="{[ORANGE, TEAL, YEL, "#6A5CFF"][i%4]}" {st(8)}/><path d="M-32 14 V-8 M32 14 V-8" {st(7)}/><path d="M-44 -6 Q0 -48 44 -6 Z" fill="#fff" {st(8)}/>', rot=6 * math.sin(t * 2 + i))
    return o
def fair(t, flags=True):
    o = '<defs><linearGradient id="fs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2E9BE6"/><stop offset="0.62" stop-color="#BDEEFF"/></linearGradient></defs><rect x="-300" y="-300" width="1680" height="2620" fill="url(#fs)"/>'
    for i in range(3):
        cx = (i * 520 + t * 24) % 1500 - 200; o += f'<g fill="#fff" opacity="0.8"><circle cx="{cx:.0f}" cy="{470+i*110}" r="42"/><circle cx="{cx+56:.0f}" cy="{450+i*110}" r="56"/><circle cx="{cx+112:.0f}" cy="{472+i*110}" r="38"/><rect x="{cx-36:.0f}" y="{470+i*110}" width="186" height="40" rx="20"/></g>'
    o += wheel(800, 730, 235, t)
    o += f'<path d="M-300 1130 Q200 1080 540 1120 T1380 1110 V2320 H-300 Z" fill="#6CCB5F" {st(12)}/>'
    o += tent(170, 1165, 1.0, "#E62117", "#fff", t) + tent(985, 1175, .72, "#6A5CFF", YEL, t + 1)
    o += f'<path d="M-300 1230 H1380 V2320 H-300 Z" fill="#F4D7A0"/><path d="M-300 1230 H1380" {st(11)}/>'
    o += "".join(f'<ellipse cx="{(i*317)%1240-80}" cy="{1290+(i*131)%620}" rx="{16+i%3*7}" ry="7" fill="#E2BD7E"/>' for i in range(24))
    if flags:
        o += f'<path d="M-60 400 Q540 {560+10*math.sin(t*2):.0f} 1140 400" fill="none" {st(8)}/>'
        for i in range(11):
            u = (i + .5) / 11; x = lerp(-60, 1140, u); y = 400 + 2 * u * (1 - u) * (160 + 10 * math.sin(t * 2))
            o += G(x, y, 1, f'<path d="M-32 0 H32 L0 58 Z" fill="{[PINK, YEL, TEAL, ORANGE][i%4]}" {st(7)}/>', rot=8 * math.sin(t * 3 + i))
    return o

# ---- animals and props ----
def owl(x, y, s, t):
    b = f'<path d="M-90 -70 L-104 -140 L-44 -108 Z M90 -70 L104 -140 L44 -108 Z" fill="#A9703F" {st(9)}/><ellipse cx="0" cy="0" rx="112" ry="120" fill="#C98A4E" {st(10)}/><ellipse cx="0" cy="62" rx="66" ry="54" fill="#F6DDB0"/>'
    b += "".join(f'<circle cx="{e}" cy="-26" r="46" fill="#fff" {st(9)}/><circle cx="{e}" cy="-26" r="25" fill="{ORANGE}"/><circle cx="{e}" cy="-26" r="15" fill="{INK}"/><circle cx="{e+6}" cy="-34" r="6" fill="#fff"/>' for e in (-46, 46))
    return G(x, y, s, b + f'<path d="M-15 6 H15 L0 40 Z" fill="{YEL}" {st(7)}/>', rot=4 * math.sin(t * 2))
def bunny_face(x, y, s, t):
    e = 5 * math.sin(t * 4)
    b = "".join(f'<g transform="rotate({sd*(12+e):.0f})"><ellipse cx="{sd*40}" cy="-150" rx="30" ry="84" fill="#F3EDFF" {st(9)}/><ellipse cx="{sd*40}" cy="-146" rx="13" ry="58" fill="#FF9CC2"/></g>' for sd in (-1, 1))
    b += f'<ellipse cx="0" cy="0" rx="100" ry="94" fill="#F3EDFF" {st(10)}/>' + "".join(f'<ellipse cx="{e_}" cy="-14" rx="17" ry="26" fill="{INK}"/><circle cx="{e_-4 if e_<0 else e_+4}" cy="-24" r="7" fill="#fff"/>' for e_ in (-76, 76))
    return G(x, y, s, b + f'<path d="M-13 18 H13 L0 34 Z" fill="{PINK}" {st(6)}/><path d="M0 34 Q-16 54 -30 40 M0 34 Q16 54 30 40" fill="none" {st(7)}/><path d="M-12 50 h24 v26 h-24 Z M0 50 v26" fill="#fff" {st(5)}/>')
def bunny_side(x, y, s, t, sign=0.0):
    """Rabbit seen from the side, looking right; the eye is on the side of its head."""
    F, F2 = "#F3EDFF", "#D5C9F2"; w = 4 * math.sin(t * 5); ny = 3 * math.sin(t * 16)
    b = f'<circle cx="-168" cy="-78" r="44" fill="#fff" {st(9)}/><path d="M-160 0 C-200 -190 -20 -260 70 -170 C120 -110 110 -30 96 0 Z" fill="{F}" {st(10)}/><path d="M-120 -4 C-150 -130 0 -140 6 -4 Z" fill="{F2}" {st(8)}/><ellipse cx="-50" cy="-10" rx="88" ry="24" fill="{F}" {st(9)}/>'
    b += f'<g transform="translate(66,-268) rotate({-16+w:.1f})"><ellipse cx="0" cy="-92" rx="30" ry="100" fill="{F2}" {st(9)}/></g><g transform="translate(24,-262) rotate({-30-w:.1f})"><ellipse cx="0" cy="-96" rx="33" ry="106" fill="{F}" {st(9)}/><ellipse cx="2" cy="-88" rx="14" ry="74" fill="#FF9CC2"/></g>'
    b += f'<path d="M-26 -230 C-30 -330 120 -330 170 -238 C196 -196 160 -150 100 -146 C30 -140 -22 -160 -26 -230 Z" fill="{F}" {st(10)}/><path d="M168 {-236+ny:.0f} q26 4 14 26 q-16 2 -22 -10 Z" fill="{PINK}" {st(6)}/><path d="M160 -190 Q140 -172 118 -182" fill="none" {st(7)}/>'
    b += f'<circle cx="62" cy="-236" r="33" fill="{INK}"/><circle cx="{50-3*math.sin(t*3):.0f}" cy="-248" r="11" fill="#fff"/><circle cx="74" cy="-224" r="5" fill="#fff"/><ellipse cx="96" cy="-184" rx="20" ry="12" fill="{PINK}" opacity="0.5"/>'
    if sign > 0:
        b += f'<g transform="translate(150,-86) scale({back(sign):.3f})"><path d="M0 40 V-60" {st(20)}/><path d="M0 40 V-60" {st(9, "#C98A4E")}/></g>'
    b += f'<path d="M70 -110 Q120 -70 150 -80" fill="none" {st(46)}/><path d="M70 -110 Q120 -70 150 -80" fill="none" {st(29, F)}/>'
    return G(x, y, s, b)
def wedge(x, y, r, a0, a1, col, op=1.0):
    """Pie slice from angle a0 to a1 in degrees, 0 pointing up, clockwise."""
    p = lambda a: f"{x+r*math.sin(math.radians(a)):.1f} {y-r*math.cos(math.radians(a)):.1f}"
    return f'<path d="M{x} {y} L{p(a0)} A{r} {r} 0 {1 if a1-a0 > 180 else 0} 1 {p(a1)} Z" fill="{col}" opacity="{op}"/>'
def cake(x, y, s, t, hit=0.0):
    """Two-layer fair cake with its base at (x, y)."""
    if hit >= 1: return G(x, y, s, f'<path d="M-150 0 Q-140 -70 -80 -56 Q-40 -100 10 -60 Q60 -96 96 -50 Q150 -50 150 0 Z" fill="#FFB3D1" {st(10)}/><path d="M-60 -20 q30 -24 60 0 t60 0" fill="none" {st(8, "#fff")}/>')
    b = ""
    for y0, w, h, col in ((0, 150, 100, "#FFB3D1"), (-100, 106, 90, "#FFF4DC")):
        b += f'<path d="M{-w} {y0} V{y0-h} H{w} V{y0} Z" fill="{col}" {st(10)}/>' + f'<path d="M{-w} {y0-h} H{w} V{y0-h+26} ' + "".join(f'q{-w/6:.1f} 40 {-w/3:.1f} 0 ' for _ in range(6)) + f'Z" fill="{"#fff" if y0 == 0 else PINK}" {st(8)}/>'
    b += "".join(f'<circle cx="{i*50}" cy="-26" r="10" fill="{[YEL, TEAL, ORANGE][i%3]}" {st(5)}/>' for i in range(-2, 3))
    return G(x, y, s, b + f'<circle cx="0" cy="-214" r="26" fill="#E62117" {st(8)}/><path d="M0 -238 q8 -30 28 -36" fill="none" {st(7)}/>', rot=1.2 * math.sin(t * 7))
def ear_pal(x, y, sd, t, up):
    """An ear with a face, waving because nobody looks at it."""
    w = 30 * math.sin(t * 11)
    b = f'<path d="M{sd*30} 10 Q{sd*90} 10 {sd*(104+w*.3):.0f} {-50-abs(w):.0f}" fill="none" {st(26)}/><path d="M{sd*30} 10 Q{sd*90} 10 {sd*(104+w*.3):.0f} {-50-abs(w):.0f}" fill="none" {st(12, SKIN)}/>' if up else ""
    b += f'<ellipse cx="0" cy="0" rx="50" ry="62" fill="{SKIN}" {st(10)}/><circle cx="-15" cy="-14" r="8" fill="{INK}"/><circle cx="17" cy="-14" r="8" fill="{INK}"/>' + (f'<ellipse cx="1" cy="16" rx="12" ry="{9+7*abs(math.sin(t*9)):.0f}" fill="#5A1030" {st(5)}/>' if up else f'<path d="M-12 12 Q1 24 14 12" fill="none" {st(6)}/>')
    return G(x, y - (14 * abs(math.sin(t * 9)) if up else 0), 1, b)
def arrow_to(x, y, d, t):   # chunky side arrow whose tip is at (x, y); d = 1 points right
    x -= d * 14 * abs(math.sin(t * 7)); p = f"M{x-d*120:.0f} {y} H{x:.0f} M{x-d*42:.0f} {y-40} L{x:.0f} {y} L{x-d*42:.0f} {y+40}"
    return f'<path d="{p}" fill="none" {st(44)}/><path d="{p}" fill="none" {st(24, YEL)}/>'

# ---- scenes ----
def s0(c):
    t = c.t; a = c.st(1); lost = t > a; sw = math.sin(t * 7)
    o = fair(t, False) + bot(c, 170, FY + 30, .66, ((-170, -200), (190, -330)), "happy" if not lost else "laugh", look=(.8, -.1), giggle=.2 if not lost else .6)
    o += person(c, "ANVI", 915, FY, .84, blend("down", "chin", c.u(a, a + .3)), "happy" if not lost else "smug", look=(-.8, -.1), seed=1.3)
    h = ((-60 + 100 * sw, -330), (60 + 100 * sw, -330)) if not lost else ((-215, -300 + 26 * sw), (215, -300 - 26 * sw))   # patting about, then arms thrown wide
    o += person(c, "AMAY", 540, FY, 1.08, h, "think" if not lost else "worried", look=(1.0 * math.sin(t * 5), -.1), hop=46 * abs(math.sin((t - a) * 7)) if lost else 0)
    if lost and t > a + .35:
        hop = 46 * abs(math.sin((t - a) * 7)); o += arrow_to(352, 958 - hop, 1, t) + arrow_to(728, 958 - hop, -1, t)
    o = camera(o, 540, 945, 1 + .05 * ease(t / c.dur)) + tag() + title("WHY CAN'T YOU SEE", 104, t / .2 + .4) + title("YOUR OWN EARS?", 122, t / .2 + .3, "#fff", y=390)
    return o + (pill(540, 560, "PSST! THEY'RE RIGHT THERE!", 52, PINK, pop=back((t - a - .35) / .25)) if t > a + .35 else "")
def s1(c):
    t = c.t; v = c.st(1); sl = ease((t - 1.0) / max(.5, v - 1.15)); gone = t > v
    h = lambda k: ((lerp(-118, -196, sl), lerp(-300, -432, sl) + 6 * math.sin(t * 16 + k)), (lerp(118, 196, sl), lerp(-300, -432, sl) + 6 * math.sin(t * 16 + 1 + k)))
    o = fair(t, False) + person(c, "ANVI", 800, FY, .98, h(0), "happy", look=(0, 0), seed=1.3) + person(c, "AMAY", 285, FY, .86, h(2), "think" if not gone else "wow", look=(0, 0), hop=30 * abs(math.sin((t - v) * 8)) if gone else 0)
    o = camera(o, 540, 945, 1.0)
    # what Amay sees: his two wiggling hands slide out of both edges
    off = lerp(130, 600, sl); fg = ""
    for sd in (-1, 1):
        x = sd * off; wg = 9 * math.sin(t * 15 + sd)
        F = [(f * 24, -78 - (10 if abs(f) < 1 else 0), math.radians(f * 11 + 7 * math.sin(t * 15 + f * 2))) for f in (-1.5, -.5, .5, 1.5)]
        fingers = lambda w_, col: "".join(f'<path d="M{fx:.0f} 20 L{fx+90*math.sin(a):.0f} {20-(90+(12 if abs(fx)<20 else 0))*math.cos(a):.0f}" {st(w_, col)}/>' for fx, _, a in F) + f'<path d="M{-sd*30} 40 L{-sd*78} 4" {st(w_, col)}/>'
        fg += G(x, 50, 1.2, f'<path d="M0 170 V74" {st(88)}/><path d="M0 170 V74" {st(68, ORANGE)}/><rect x="-50" y="0" width="100" height="84" rx="34" fill="{SKIN}" {st(20)}/>' + fingers(38, INK) + fingers(22, SKIN) + f'<rect x="-50" y="0" width="100" height="84" rx="34" fill="{SKIN}"/>', rot=wg)
    o += f'<defs><clipPath id="pov"><rect x="-450" y="-205" width="900" height="410" rx="190"/></clipPath></defs>' + G(540, 600, back(t / .3), f'<rect x="-450" y="-193" width="900" height="410" rx="190" fill="{INK}" {st(30)}/><g clip-path="url(#pov)"><g transform="translate(-600,-690)">{fair(t, False)}</g>{fg}</g><rect x="-450" y="-205" width="900" height="410" rx="190" fill="none" {st(30)}/><rect x="-450" y="-205" width="900" height="410" rx="190" fill="none" {st(14, YEL)}/>')
    o += pill(540, 402, "WHAT AMAY SEES", 44, "#6A5CFF", pop=back((t - .15) / .25))
    return o + tag() + (title("TRY IT! EYES FORWARD!", 88, t / .25) if not gone else title("ALL GONE!", 130, (t - v) / .2, ORANGE, -3))
def s2(c):
    t = c.t; T = c.dur; b = c.st(0) + (c.en(0) - c.st(0)) * .42; op = ease((t - .1) / .9); far = t > b
    o = f'<rect x="-300" y="-300" width="1680" height="2620" fill="#4A35C4"/>' + burst(540, 945, 1500, t * .25, "#5641D6", "#4A35C4", 18)
    A = 105 * op; ex, ey = 540, 945
    o += glow(ex, ey, 620, SEE, .35) + wedge(ex, ey, 430, -A, A, SEE)
    p = lambda a, r=430: (ex + r * math.sin(math.radians(a)), ey - r * math.cos(math.radians(a)))
    (x0, y0), (x1, y1) = p(-A), p(A); o += f'<path d="M{ex} {ey} L{x0:.0f} {y0:.0f} A430 430 0 {1 if A > 90 else 0} 1 {x1:.0f} {y1:.0f} Z" fill="none" stroke="#fff" stroke-width="12" stroke-dasharray="30 20"/>'
    if op > .5:
        k = back((t - .6) / .3); o += G(300, 790, .9 * k, f'<ellipse rx="50" ry="60" fill="{PINK}" {st(9)}/><path d="M0 60 q14 40 -6 84" fill="none" {st(7)}/>', rot=8 * math.sin(t * 3)) + G(775, 790, k, "".join(f'<g transform="scale({sd*(.8+.25*math.sin(t*12)):.2f},1)"><path d="M0 0 C20 -80 100 -80 84 -20 C80 4 40 8 0 4 Z" fill="{TEAL}" {st(8)}/><path d="M0 6 C40 6 76 20 60 50 C44 76 10 50 0 14 Z" fill="{ORANGE}" {st(8)}/></g>' for sd in (-1, 1)) + f'<path d="M0 -22 V44" {st(18)}/><path d="M0 -20 q-8 -30 -24 -36 M0 -20 q8 -30 24 -36" fill="none" {st(6)}/>', rot=10 * math.sin(t * 2)) + txt(540, 645, "WE SEE THIS", 76, INK, sw=0, pop=k)
    # Amay's head seen from above, nose pointing up
    hy = 1125
    o += ear_pal(540 - 196, hy + 25, -1, t, far) + ear_pal(540 + 196, hy + 25, 1, t, far)
    o += G(540, hy, 1, f'<path d="M-24 -176 Q0 -236 24 -176 Z" fill="{SKIN}" {st(10)}/><ellipse rx="172" ry="184" fill="{SKIN}" {st(11)}/>'
           + "".join(f'<circle cx="{e}" cy="-158" r="34" fill="#fff" {st(9)}/><circle cx="{e+4*math.sin(t*2):.0f}" cy="-176" r="17" fill="{INK}"/>' for e in (-72, 72))
           + f'<path d="M-168 10 C-190 -90 -110 -146 -66 -122 C-40 -150 34 -150 62 -122 C116 -146 190 -90 168 10 C176 130 90 192 0 188 C-90 192 -176 130 -168 10 Z" fill="{HAIR}" {st(11)}/><path d="M-26 -132 C-50 -60 -10 -20 -30 70 C10 30 40 -40 20 -134 Z" fill="{ORANGE}"/><path d="M80 -60 Q120 0 96 80 M-90 -50 Q-124 20 -92 90" fill="none" {st(9, "#5B3F86")}/>')
    o = camera(o, 540, 960, 1 + .03 * ease(t / T)) + tag()
    o += title("EYES FACE FORWARD", 104, t / .25) if not far else title("EARS SIT TOO FAR BACK", 88, (t - b) / .25)
    return o + (pill(540, 1405, "HELLO! WE'RE BACK HERE!", 54, PINK, rot=2 * math.sin(t * 6), pop=back((t - b - .2) / .25)) if t > b + .2 else pill(540, 395, "AMAY FROM ABOVE", 44, "#0FA294", pop=back((t - .2) / .25)) if t < b else "")
def port(x, y, letter, name, col, body, u, tilt):
    if u <= 0: return ""
    i = "pt" + letter
    return G(x, y, back(u), f'<defs><clipPath id="{i}"><circle r="140"/></clipPath></defs><circle r="168" cy="12" fill="{INK}"/><circle r="164" fill="{col}" {st(9)}/><g clip-path="url(#{i})"><rect x="-150" y="-150" width="300" height="300" fill="#BDEEFF"/>{body}</g><circle r="138" fill="none" {st(9)}/>' + f'<circle cx="-112" cy="-126" r="44" fill="{col}" {st(10)}/>' + txt(-112, -124, letter, 60, "#fff", sw=0) + pill(0, 196, name, 46, col), rot=tilt)
def s3(c):
    t = c.t; q = c.st(1); left = 3 - (t - q); w = lambda p: 2.5 * math.sin(t * 5 + p)
    o = fair(t, False) + bot(c, 540, FY + 60, .6, ((-200, -330 + 60 * math.sin(t * 6)), (200, -330 - 60 * math.sin(t * 6))), "wow", look=(math.sin(t * 3), -.9))
    o += person(c, "AMAY", 185, FY, .78, "chin", "think", look=(.6, -.9), tilt=-5) + person(c, "ANVI", 890, FY, .84, blend("point", "hips", c.u(q, q + .3)), "happy" if t < q else "smug", look=(0, 0) if t < q else (-.5, -.8), seed=1.3, flip=True)
    o = camera(o, 540, 945, 1.04) + tag() + title("WHO SEES NEARLY ALL AROUND?", 68, t / .25) + pill(540, 366, "NO HEAD TURNING!", 44, PINK, pop=back((t - .3) / .25))
    o += port(200, 590, "A", "OWL", ORANGE, owl(0, 22, .84, t), (t - .5) / .3, w(0)) + port(540, 590, "B", "RABBIT", "#6A5CFF", bunny_face(0, 62, .78, t), (t - .9) / .3, w(2)) + port(880, 590, "C", "CAT", "#0FA294", cat(0, 200, .78, t, "smug", math.sin(t * 3)), (t - 1.3) / .3, w(4))
    return o + (countdown(540, 958, max(.01, left), 3, 100) if t >= q else "")
def s4(c):
    t = c.t; b = c.st(1); e = c.st(2); T = c.dur; seen = e + .9; sg = clamp((t - seen) / .3)
    o = fair(t, False)
    ax = lerp(-120, 190, ease(t / max(.1, seen - .2))); wk = t * 9 if t < seen else None
    leaf = '<g transform="translate(0,-650)">' + "".join(f'<circle cx="{x}" cy="{y}" r="62" fill="#3FA34D" {st(9)}/>' for x, y in ((-100, 0), (100, 0), (-50, -50), (54, -54))) + '<ellipse cx="0" cy="-6" rx="130" ry="50" fill="#3FA34D"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="15" fill="{PINK}" {st(6)}/>' for x, y in ((-80, -30), (20, -60), (96, -14))) + '</g>'
    o += person(c, "AMAY", ax, FY, .82, "hold" if t < seen else "shrug", "smug" if t < seen else "wow", look=(.9, 0), held=leaf, walk=wk, hop=70 * math.sin(math.pi * clamp((t - seen) / .4)))
    o += bunny_side(600, FY + 10, 1.22, t, 1 if sg else 0)
    if sg: o += pill(890, 1305, "HI, AMAY!", 60, "#fff", INK, rot=3 * math.sin(t * 5), pop=back(sg))
    o = camera(o, 540, 945, 1.0)
    # the view from above: rabbit's nose points right, small gaps in front and behind
    u = back((t - b) / .3) if t > b else 0
    if u > 0:
        sp = 170 * ease((t - b - .2) / .7); d = f'<circle r="236" cy="12" fill="{INK}"/><circle r="232" fill="#4A35C4" {st(12)}/>'
        if sp > 1: d += wedge(0, 0, 212, 90 - sp - 0, 90 - 7, SEE) + wedge(0, 0, 212, 90 + 7, 90 + sp, SEE)
        d += '<g transform="scale(1.25)">' + f'<ellipse cx="-34" cy="0" rx="74" ry="46" fill="#F3EDFF" {st(9)}/><path d="M-10 -40 Q50 -48 88 0 Q50 48 -10 40 Z" fill="#F3EDFF" {st(9)}/><ellipse cx="-36" cy="-19" rx="54" ry="14" fill="#FF9CC2" {st(7)}/><ellipse cx="-36" cy="19" rx="54" ry="14" fill="#FF9CC2" {st(7)}/><circle cx="36" cy="-38" r="14" fill="{INK}"/><circle cx="36" cy="38" r="14" fill="{INK}"/><circle cx="88" cy="0" r="9" fill="{PINK}" {st(5)}/>' + '</g>'
        k = 1 + .12 * math.sin(t * 10); d += G(-130, 118, k, f'<circle r="32" fill="{ORANGE}" {st(8)}/>') + txt(-130, 119, "A", 40, "#fff", sw=0)
        o += G(540, 585, u * .95, d) + (pill(540, 822, "EYES ON THE SIDES", 46, "#0FA294", pop=back((t - e) / .25)) if t > e else "")
    return o + tag() + (title("THE RABBIT!", 140, (t - b) / .22, rot=-2) if t > b else "")
def side_eyes(t, k=1.0):
    """Headband with two eyeballs on springs, in GiggleBot's own units."""
    o = f'<path d="M-150 -470 Q0 -560 150 -470" fill="none" {st(34)}/><path d="M-150 -470 Q0 -560 150 -470" fill="none" {st(18, ORANGE)}/>'
    for sd in (-1, 1):
        a = 14 * math.sin(t * 9 + sd) * k; X, Y = sd * 262, -500 + a
        o += f'<path d="M{sd*150} -470 q{sd*18} -36 {sd*32} 0 t{sd*32} {a*.4:.0f} L{X-sd*30:.0f} {Y:.0f}" fill="none" {st(12)}/><circle cx="{X}" cy="{Y:.0f}" r="56" fill="#fff" {st(10)}/><circle cx="{X+sd*20:.0f}" cy="{Y+10*math.sin(t*6):.0f}" r="27" fill="{TEAL}"/><circle cx="{X+sd*26:.0f}" cy="{Y+10*math.sin(t*6):.0f}" r="15" fill="{INK}"/>'
    return o
def s5(c):
    t = c.t; hit = c.en(0) + .3; n = c.st(2); go = clamp((t - .5) / (hit - .5)) ** 1.7; boom = t > hit
    o = fair(t, False); s = lerp(.62, .92, go); y = lerp(1250, 1440, go); x = 540 + 16 * math.sin(t * 5) * (1 - go)
    frost = ""
    if boom: frost = f'<g transform="translate(0,-394)"><path d="M-140 -60 Q-150 -140 -60 -136 Q0 -172 66 -136 Q150 -138 140 -50 Q146 10 110 4 Q96 60 62 14 Q36 -8 20 34 Q-6 96 -34 26 Q-56 -4 -78 40 Q-112 66 -112 6 Q-150 6 -140 -60 Z" fill="#fff" {st(10)}/><path d="M-90 -96 Q0 -126 90 -92" fill="none" {st(12, "#FFB3D1")}/><circle cx="0" cy="-160" r="30" fill="#E62117" {st(8)}/><path d="M0 -190 q8 -30 28 -36" fill="none" {st(7)}/></g>'
    bt = bot(c, x, y, s, ((-215, -330), (215, -330)) if not boom else ((-200, -190), (200, -190)), "happy" if not boom else "worried", held=frost + side_eyes(t, 1 if not boom else 2), giggle=.2 if t < n else .7, roll=t * 200)
    o += bt
    o += person(c, "AMAY", 160, FY, .8, "wide" if t < hit - .6 else "head" if t < n else "point", "grin" if t < hit - .6 else "wow" if t < n else "laugh", look=(.8, -.1)) + person(c, "ANVI", 925, FY, .84, "down" if t < hit - .6 else "head" if t < n else "shrug", "happy" if t < hit - .6 else "wow" if t < n else "laugh", look=(-.8, -.1), seed=1.3)
    # the table stands right in front of GiggleBot
    o += f'<path d="M318 1420 H762 L742 1620 H338 Z" fill="{SKY}" {st(11)}/><path d="M306 1400 H774 V1436 ' + "".join('q-19.5 34 -39 0 ' for _ in range(12)) + f'Z" fill="#fff" {st(9)}/>' + cake(490, 1402, .9, t, 1 if boom else 0)
    o += cat(690, 1404, .52, t, "wow" if hit - .5 < t < hit + .5 else "smug", -.8)
    if boom:
        o += G(690, 1404 - 336 * .52, .52, f'<path d="M-84 40 Q-90 -10 -40 -10 Q0 -80 40 -10 Q90 -10 84 40 Q40 62 0 40 Q-40 62 -84 40 Z" fill="#FFB3D1" {st(11)}/>')
        k = t - hit
        if k < .14: o += G(540, 1180, back(k / .1), burst(0, 0, 520, 0, "#fff", "#FFB3D1", 14))
        for i in range(18):
            a = i * 2.4; v = 420 + 60 * (i % 5); px, py = 540 + math.cos(a) * v * k * 1.5, 1180 + math.sin(a) * v * k * 1.3 + 900 * k * k
            if k < 1.1: o += f'<circle cx="{px:.0f}" cy="{py:.0f}" r="{14+i%4*8}" fill="{["#fff", "#FFB3D1", "#FFF4DC"][i%3]}" {st(7)}/>'
    sh = 14 * math.sin(t * 60) * max(0, 1 - (t - hit) * 3) if boom else 0
    o = camera(o, 540 + sh, 945, 1.0) + tag()
    if not boom: return o + title("GIGGLEBOT'S SIDE EYES!", 84, t / .25)
    if t < n: return o + title("SPLAT!", 170, (t - hit) / .15, ORANGE, -4)
    return o + title("OOPS! BLIND SPOT!", 108, (t - n) / .2) + pill(540, 390, "RABBITS HAVE A TINY ONE IN FRONT TOO", 42, "#6A5CFF", pop=back((t - n - .15) / .25))
def s6(c):
    t = c.t; b = c.st(1); tg = c.en(1) - .1; got = t > b; z = ease((t - tg) * 4); wg = 7 * math.sin(t * 8)
    E = "".join(f'<g transform="rotate({sd*(8+wg):.1f} {sd*130} 0)"><ellipse cx="{sd*196}" cy="-14" rx="92" ry="142" fill="{SKIN2}" {st(10)}/><path d="M{sd*170} 40 C{sd*150} -90 {sd*250} -120 {sd*244} -10 Q{sd*236} 50 {sd*204} 44" fill="none" {st(15, "#8F5434")}/></g>' for sd in (-1, 1))
    gx = 540 if t > .7 else lerp(1000, 540, back(t / .7)); rs = 1.12
    hand = ((-190, -300 + 20 * math.sin(t * 9)), (190, -300 - 20 * math.sin(t * 9)))
    refl = G(0, -440 * rs - 30, rs, E) + person(c, "AMAY", 0, 0, rs, hand, "wow" if not got else "laugh", look=(0, 0))
    m = f'<defs><clipPath id="mir"><rect x="-335" y="-840" width="670" height="830" rx="150"/></clipPath></defs><rect x="-335" y="-840" width="670" height="830" rx="150" fill="{INK}" {st(70)}/><g clip-path="url(#mir)"><rect x="-340" y="-850" width="680" height="860" fill="#CDEBFF"/><path d="M-340 -200 L340 -760 V-560 L-340 0 Z" fill="#fff" opacity="0.5"/>{refl}<path d="M-300 -640 L-200 -760" {st(16, "#fff")} opacity="0.9"/></g><rect x="-335" y="-840" width="670" height="830" rx="150" fill="none" {st(64)}/><rect x="-335" y="-840" width="670" height="830" rx="150" fill="none" {st(42, YEL)}/>'
    m += "".join(f'<circle cx="{x}" cy="{y}" r="13" fill="{"#fff" if (i+int(t*6))%2 else PINK}" {st(5)}/>' for i, (x, y) in enumerate([(-335, -650 + k * 118) for k in range(5)] + [(335, -650 + k * 118) for k in range(5)] + [(-170 + k * 113, -840) for k in range(4)]))
    o = fair(t, False) + G(gx, 1450, lerp(1, .76, z), m)
    j = lambda p: 42 * abs(math.sin(t * 5 + p)) if got else 0
    o += person(c, "AMAY", 128, FY + 30, .66, "wide" if not got else "up", "wow" if not got else "laugh", look=(.9, -.5), hop=j(0)) + person(c, "ANVI", 962, FY + 30, .76, blend("point", "up", c.u(b, b + .3)), "happy" if not got else "laugh", look=(0, 0) if not got else (-.8, -.4), hop=j(2), seed=1.3, flip=True)
    o = camera(o, 540, 960, 1.0) + (confetti(t) if got else "") + tag()
    if t < tg: return o + (title("USE A MIRROR!", 124, t / .3) if not got else title("WOBBLY FAIR MIRROR!", 92, (t - b) / .2))
    return o + txt(540, 330, "LITTLE GIGGLES.", 118, YEL, sw=32, pop=back((t - tg) / .25)) + txt(540, 460, "BIG DISCOVERIES.", 118, "#fff", sw=32, pop=back((t - tg - .2) / .25) if t > tg + .2 else 0) + pill(540, 630, "LIKE & SUBSCRIBE!", 74, "#E62117", pop=back((t - tg - .4) / .25) * (1 + .04 * math.sin(t * 9)) if t > tg + .4 else 0)
SCENES = [s0, s1, s2, s3, s4, s5, s6]
def sfx(i, c):
    if i == 0: return [(0, "ding", .7), (c.st(1), "boing", .7), (c.st(1) + .35, "pop", 1)]
    if i == 1: return [(.05, "pop", .8), (1.0, "slideup", .4), (c.st(1), "pop", 1.2)]
    if i == 2: return [(.1, "slideup", .5), (c.st(0) + (c.en(0) - c.st(0)) * .42, "boing", .6)]
    if i == 3: return [(k, "pop", .9) for k in (.5, .9, 1.3)] + [(c.st(1) + k * .5, "tick", 1.2 if k % 2 == 0 else .5) for k in range(6)]
    if i == 4: return [(.02, "sneak", .7), (c.st(1), "tada", .8), (c.st(2) + .9, "pop", 1.2)]
    if i == 5: return [(.05, "ding", .7), (c.en(0) - .3, "whoosh", .8), (c.en(0) + .3, "slam", 1.3), (c.en(0) + .75, "slidedown", .5)]
    return [(.05, "whoosh", .7), (c.st(1), "tada", .8), (c.en(1) + .1, "pop", 1), (c.en(1) + .3, "ding", .8)]
