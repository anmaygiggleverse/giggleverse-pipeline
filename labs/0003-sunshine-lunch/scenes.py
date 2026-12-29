"""Impossible Lab 2: What if humans could photosynthesize like plants?"""
import lab as RIG
from lab import *
MOOD = "lab"
TAG = "ANVI & AMAY'S IMPOSSIBLE LAB"
FY = 1440
LEAF, LEAF2, STEM = "#5CCB4B", "#3CA53A", "#2E8B3A"

# ---- props ----
def sprout(x, y, s=1.0, t=0.0):
    w = 7 * math.sin(t * 4)
    return G(x, y, s, f'<path d="M0 0 Q4 -40 0 -70" fill="none" {st(20)}/><path d="M0 0 Q4 -40 0 -70" fill="none" {st(9, LEAF)}/>'
             + "".join(G(0, -66, 1, f'<path d="M0 0 C{d*16} -52 {d*70} -60 {d*96} -34 C{d*76} 6 {d*32} 14 0 0 Z" fill="{LEAF}" {st(8)}/><path d="M{d*12} -6 Q{d*46} -28 {d*76} -30" fill="none" {st(5, LEAF2)}/>', rot=w * d) for d in (-1, 1)))
def amay(c, x, y, s, hands="down", expr="happy", green=True, pop=1.0, held="", **k):
    """Amay, with pretend green skin and a sprout on his head."""
    keep = RIG.SKIN, RIG.SKIN2
    if green: RIG.SKIN, RIG.SKIN2 = "#8EDB6B", "#6CBF4E"
    try: return person(c, "AMAY", x, y, s, hands, expr, held=held + (sprout(16, -696, 1.25 * pop, c.t) if green and pop > 0 else ""), **k)
    finally: RIG.SKIN, RIG.SKIN2 = keep
def sun(x, y, s, t, shades=True):
    rays = "".join(f'<path d="M-26 -150 L0 {-216 - 14*math.sin(t*4+i*2):.0f} L26 -150 Z" fill="{ORANGE if i % 2 else YEL}" {st(8)} transform="rotate({i*30 + t*16:.1f})"/>' for i in range(12))
    eyes = (f'<path d="M-92 -34 H92 V-14 Q84 34 44 34 Q8 34 4 -8 H-4 Q-8 34 -44 34 Q-84 34 -92 -14 Z" fill="{INK}"/><path d="M-68 -14 l18 -10 M28 -14 l18 -10" {st(8, "#8F84E0")}/>' if shades else
            "".join(f'<ellipse cx="{e}" cy="-10" rx="16" ry="22" fill="{INK}"/><circle cx="{e+5}" cy="-18" r="6" fill="#fff"/>' for e in (-46, 46)))
    return glow(x, y, 430 * s, "#FFF3A8", .75) + G(x, y, s, rays + f'<circle r="142" fill="{YEL}" {st(10)}/><circle cx="-10" cy="-12" r="118" fill="#FFE27A"/>{eyes}<path d="M-40 62 Q0 100 40 62" fill="none" {st(10)}/><ellipse cx="-86" cy="50" rx="20" ry="13" fill="{ORANGE}" opacity="0.6"/><ellipse cx="86" cy="50" rx="20" ry="13" fill="{ORANGE}" opacity="0.6"/>')
def plant(x, y, s, t, seed=0, col=PINK):
    w = 5 * math.sin(t * 1.9 + seed)
    o = f'<path d="M0 -90 Q{w*2:.0f} -200 {w*3:.0f} -300" fill="none" {st(24)}/><path d="M0 -90 Q{w*2:.0f} -200 {w*3:.0f} -300" fill="none" {st(11, STEM)}/>'
    for i, (yy, d, sc) in enumerate(((-140, -1, 1.1), (-170, 1, 1.15), (-225, -1, .95), (-255, 1, .9), (-296, -1, .7), (-300, 1, .7))):
        o += G(w * (-yy - 90) / 70, yy, sc, f'<path d="M0 0 C{d*20} -60 {d*84} -74 {d*120} -44 C{d*96} 8 {d*40} 18 0 0 Z" fill="{LEAF if i % 2 else "#74DA5E"}" {st(8)}/><path d="M{d*14} -8 Q{d*60} -34 {d*94} -38" fill="none" {st(5, LEAF2)}/>', rot=w * d)
    return G(x, y, s, o + f'<path d="M-66 -96 H66 L48 0 H-48 Z" fill="{col}" {st(10)}/><rect x="-78" y="-116" width="156" height="34" rx="12" fill="{col}" {st(10)}/>')
def broccoli(x, y, s=1.0, rot=0, face="smile"):
    f = [(-56, -40, 40), (-24, -78, 44), (28, -80, 44), (58, -38, 40), (0, -40, 48)]
    b = (f'<path d="M-24 -20 L-20 62 Q0 78 20 62 L24 -20 Z" fill="#B8E986" {st(9)}/><g fill="{INK}">' + "".join(f'<circle cx="{a}" cy="{q}" r="{r+8}"/>' for a, q, r in f) + f'</g><g fill="{LEAF2}">' + "".join(f'<circle cx="{a}" cy="{q}" r="{r}"/>' for a, q, r in f) + '</g>'
         + "".join(f'<circle cx="{a-6}" cy="{q-10}" r="{r*.5:.0f}" fill="#58C152"/>' for a, q, r in f)
         + f'<circle cx="-20" cy="-34" r="8" fill="{INK}"/><circle cx="20" cy="-34" r="8" fill="{INK}"/>' + (f'<path d="M-14 -14 Q0 0 14 -14" fill="none" {st(7)}/>' if face == "smile" else f'<path d="M-14 -6 Q0 -20 14 -6" fill="none" {st(7)}/>'))
    return G(x, y, s, b, rot=rot)
def carrot(x, y, s=1.0, rot=0):
    return G(x, y, s, "".join(f'<path d="M0 -60 Q{d*30} -100 {d*44} -132" fill="none" {st(22)}/><path d="M0 -60 Q{d*30} -100 {d*44} -132" fill="none" {st(10, LEAF)}/>' for d in (-1, 0, 1)) + f'<path d="M-40 -50 Q0 -82 40 -50 Q36 40 0 96 Q-36 40 -40 -50 Z" fill="{ORANGE}" {st(9)}/><path d="M-32 -14 h22 M12 14 h16 M-20 38 h16" {st(6, "#D9571A")}/>', rot=rot)
def apple(x, y, s=1.0, rot=0):
    return G(x, y, s, f'<path d="M0 -46 Q6 -80 20 -92" fill="none" {st(12)}/><path d="M8 -70 q34 -34 60 -8 q-26 28 -60 8 Z" fill="{LEAF}" {st(7)}/><path d="M0 -46 C-40 -76 -88 -44 -76 14 C-66 62 -30 84 0 68 C30 84 66 62 76 14 C88 -44 40 -76 0 -46 Z" fill="#F0394F" {st(9)}/><path d="M-50 -14 Q-46 -34 -28 -36" fill="none" {st(9, "#FFB3BE")}/>', rot=rot)
def sandwich(x, y, s=1.0):
    return G(x, y, s, f'<path d="M-92 44 H92 V66 Q92 78 80 78 H-80 Q-92 78 -92 66 Z" fill="#F3BE74" {st(8)}/><path d="M-100 34 q20 26 40 4 q20 26 40 0 q20 26 40 0 q20 26 40 0 q22 22 40 -4 V16 H-100 Z" fill="{LEAF}" {st(7)}/><rect x="-96" y="-6" width="192" height="24" rx="6" fill="#F0394F" {st(7)}/><path d="M-100 -8 H100 L70 14 L40 -8 Z" fill="{YEL}" {st(6)}/><path d="M-92 -10 V-34 Q-84 -78 0 -78 Q84 -78 92 -34 V-10 Z" fill="#F3BE74" {st(8)}/><path d="M-50 -46 h8 M-8 -58 h8 M36 -44 h8" {st(7, "#FFF1CF")}/>')
def bites(x, y, s=1.0):
    """Three little bites of food."""
    return G(x, y, s, f'<g transform="translate(-52,2) scale(.42)">{carrot(0, 0, 1, 80)}</g><g transform="translate(4,-16) scale(.42)">{broccoli(0, 0)}</g><path d="M36 14 v-28 q14 -14 30 -2 q-4 8 4 12 q-6 6 0 18 Z" fill="#F3BE74" {st(6)}/>')
def feast(x, y, s=1.0):
    return G(x, y, s, sandwich(-48, 34, .62) + apple(56, 40, .62) + carrot(-62, -44, .62, 14) + broccoli(42, -50, .72) + apple(-4, -8, .4))
def cloche(x, y, s=1.0, rot=0):
    return G(x, y, s, f'<circle cy="-208" r="20" fill="{YEL}" {st(9)}/><path d="M-190 0 C-190 -250 190 -250 190 0 Z" fill="#DCE5FF" {st(11)}/><path d="M-140 -50 C-128 -120 -90 -150 -50 -164" fill="none" {st(16, "#fff")}/><rect x="-210" y="-16" width="420" height="30" rx="15" fill="#B9C3E6" {st(10)}/>', rot=rot)
def cat_erpillar(x, y, s, t, chew=0.0, fat=1.0, n=6):
    """Hungry caterpillar facing left; (x, y) is its mouth."""
    o = ""
    for i in range(n, 0, -1):
        sx, sy = 58 + i * 50 * fat ** .5, -8 - 16 * abs(math.sin(t * 6 + i * .8))
        o += f'<path d="M{sx:.0f} {sy+30:.0f} v28" {st(15)}/><circle cx="{sx:.0f}" cy="{sy:.0f}" r="{40*fat:.0f}" fill="{[YEL, "#FFB02E"][i % 2]}" {st(8)}/>'
    m = 10 + 16 * abs(math.sin(t * 16)) * chew
    o += f'<path d="M36 -60 Q26 -100 4 -112 M70 -62 Q76 -104 96 -112" fill="none" {st(9)}/><circle cx="4" cy="-112" r="10" fill="{PINK}" {st(6)}/><circle cx="96" cy="-112" r="10" fill="{PINK}" {st(6)}/><circle cx="52" cy="-12" r="58" fill="{PINK}" {st(9)}/>'
    o += "".join(f'<ellipse cx="{e}" cy="-28" rx="15" ry="19" fill="#fff" {st(6)}/><circle cx="{e-4}" cy="-26" r="8" fill="{INK}"/>' for e in (24, 66)) + f'<ellipse cx="38" cy="16" rx="18" ry="{m:.0f}" fill="#5A1030" {st(6)}/>'
    return G(x, y, s, o)

# ---- places ----
def garden(t, sunx=540, suny=520, suns=1.0, shades=True, pots=True):
    """A sunny glass greenhouse."""
    o = '<defs><linearGradient id="gs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2FA8E8"/><stop offset="1" stop-color="#BDF3E4"/></linearGradient></defs><rect x="-300" y="-300" width="1680" height="2520" fill="url(#gs)"/>'
    for i in range(3):
        cx = (i * 480 + t * 22) % 1500 - 200; o += f'<g fill="#fff" opacity="0.75"><circle cx="{cx:.0f}" cy="{400+i*170}" r="46"/><circle cx="{cx+56:.0f}" cy="{380+i*170}" r="60"/><circle cx="{cx+118:.0f}" cy="{402+i*170}" r="42"/><rect x="{cx-40:.0f}" y="{400+i*170}" width="200" height="46" rx="23"/></g>'
    o += '<path d="M-300 1130 Q100 960 420 1080 Q760 1180 1380 980 V1400 H-300 Z" fill="#7ED957"/>'
    if suns: o += sun(sunx, suny, suns, t, shades)
    frame = "M-300 330 L540 -40 L1380 330 M70 170 V1190 M390 30 V1190 M690 30 V1190 M1010 170 V1190 M-300 830 H1380"
    o += f'<path d="{frame}" fill="none" {st(28, "#0F7F86")}/><path d="{frame}" fill="none" {st(14, "#E9FFF8")}/><path d="M100 420 L190 330 M110 480 L230 360 M720 940 L820 840 M730 1000 L860 870" {st(12, "#fff")} opacity="0.4"/>'
    if pots:
        o += f'<rect x="-60" y="1010" width="380" height="28" rx="10" fill="{ORANGE}" {st(9)}/><rect x="760" y="1010" width="380" height="28" rx="10" fill="{ORANGE}" {st(9)}/>'
        o += plant(60, 1008, .72, t, 0, TEAL) + plant(235, 1008, .6, t, 2, PINK) + plant(850, 1008, .62, t, 1, YEL) + plant(1025, 1008, .74, t, 3, "#6A5CFF")
    o += f'<rect x="-300" y="1190" width="1680" height="1200" fill="#B8744A"/>' + "".join(f'<path d="M-300 {y} H1380" stroke="#8F5432" stroke-width="7"/>' for y in (1250, 1330, 1440, 1590, 1780)) + "".join(f'<path d="M{(i*263)%1200-60} {y0} V{y1}" stroke="#8F5432" stroke-width="7"/>' for i, (y0, y1) in enumerate(((1190, 1250), (1250, 1330), (1330, 1440), (1440, 1590), (1590, 1780), (1190, 1250), (1330, 1440), (1440, 1590))))
    return o + f'<path d="M-300 1190 H1380" {st(12)}/>'
def tag(): return series_tag(TAG)
def title(s, size, u=1.0, col=YEL, rot=0): return txt(540, 262, s, size, col, sw=30, pop=back(u), rot=rot)
def table(x, y, w=250):
    return f'<path d="M{x} {y} V{y+300}" {st(52)}/><path d="M{x} {y} V{y+300}" {st(32, "#6A5CFF")}/><path d="M{x-110} {y+320} Q{x} {y+240} {x+110} {y+320} Z" fill="#6A5CFF" {st(10)}/><rect x="{x-w}" y="{y-16}" width="{2*w}" height="42" rx="21" fill="{PINK}" {st(10)}/>'
def plate(x, y, w=190): return f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="34" fill="#fff" {st(10)}/><ellipse cx="{x}" cy="{y-4}" rx="{w*.7:.0f}" ry="19" fill="#DCE5FF"/>'

# ---- scenes ----
def s0(c):
    t = c.t; a = c.st(1); g = t > a + .15
    o = garden(t, 540, 560, 1.0)
    k = clamp((t - a - .15) / .3); f = clamp((t - a - .3) / .7)
    if g and k < 1: o += G(195, 1130, 1, burst(0, 0, 330 * back(k), t, "#C8FF9A", LEAF))
    o += bot(c, 540, FY + 30, .8, ((-215, -340 + 24 * math.sin(t * 5)), blend(((0, 0), (190, -200)), ((0, 0), (175, -500)), c.u(.6, 1))[1]), "wow" if g else "happy", look=(-.9, .2) if g else (0, -.8), hop=26 * abs(math.sin(t * 5)) if t < .6 else 0)
    o += person(c, "ANVI", 890, FY, .8, blend("down", "chin", c.u(1.2, 1.6)), "wow" if g else "happy", look=(-.8, -.2), seed=1.3)
    o += amay(c, 195, FY, .84, blend("hold", "wide" if t < a + .9 else "up", c.u(a + .3, a + .5)), "grin" if g else "worried", green=g, pop=back(k), look=(.5, -.8) if g else (.4, .7), hop=50 * abs(math.sin((t - a) * 7)) if g else 0)
    if f < 1: o += broccoli(lerp(165, -330, f), 1290 - 1700 * f * (1 - f), 1.0, rot=-420 * f, face="smile" if f == 0 else "sad")
    return camera(o, 540, 930, 1 + .05 * ease(t / c.dur)) + tag() + title("CAN YOU EAT SUNSHINE?", 88, t / .25 + .3)
def card(x, y, letter, name, body, u, col, tilt=0):
    if u <= 0: return ""
    return G(x, y, back(u), f'<rect x="-152" y="-172" width="304" height="372" rx="44" fill="{INK}"/><rect x="-152" y="-188" width="304" height="372" rx="44" fill="#FFF8E8" {st(12)}/><path d="M-146 96 H146 V140 Q146 178 108 178 H-108 Q-146 178 -146 140 Z" fill="{col}"/>' + body + txt(0, 138, name, 48, "#fff", sw=12) + f'<circle cx="-116" cy="-160" r="46" fill="{col}" {st(10)}/>' + txt(-116, -158, letter, 62, "#fff", sw=0), rot=tilt)
def s1(c):
    t = c.t; q = c.st(1); left = 3 - (t - q); w = lambda p: 2.5 * math.sin(t * 5 + p)
    o = garden(t, suns=0, pots=False)
    o += bot(c, 540, FY + 40, .62, ((-200, -330 + 60 * math.sin(t * 6)), (200, -330 - 60 * math.sin(t * 6))), "wow", look=(math.sin(t * 3), -.9))
    o += amay(c, 190, FY, .78, "chin", "think", look=(.6, -.9), tilt=-5)
    o += person(c, "ANVI", 890, FY, .8, blend("point", "hips", c.u(q, q + .3)), "grin" if t < q else "smug", look=(0, 0) if t < q else (-.5, -.8), seed=1.3, flip=True)
    o = camera(o, 540, 930, 1.04) + tag() + title("HOW MUCH FOOD?", 116, t / .25)
    o += card(195, 580, "A", "A FEAST", feast(0, -36, 1.06), (t - .5) / .3, ORANGE, w(0)) + card(540, 580, "B", "A SANDWICH", sandwich(0, -40, 1.05), (t - .9) / .3, "#6A5CFF", w(2)) + card(885, 580, "C", "A FEW BITES", bites(0, -30, 1.3), (t - 1.3) / .3, TEAL, w(4))
    return o + (countdown(540, 945, max(.01, left), 3, 104) if t >= q else "")
def s2(c):
    t = c.t; hit = .55; h = c.st(2); up = ease((t - hit) / .25); hung = t > h - .05
    o = garden(t, suns=0)
    if up: o += G(540, 1010, 1, burst(0, 0, 340 * back((t - hit) / .25), t, "#FFF3A8", YEL))
    o += bot(c, 885, FY + 20, .86, ((-190, lerp(-300, -560, up)), (190, -300 + 40 * math.sin(t * 6))), "laugh" if up else "happy", look=(-.8, 0), giggle=.9 if up else .3)
    rum = 7 * math.sin(t * 45) if hung else 0
    o += amay(c, 200 + rum, FY, .86, blend("down", "hold", c.u(h, h + .25)) if hung else "up" if t < hit else "wide", "worried" if hung else "wow" if up else "grin", look=(.8, .3))
    if hung:
        for i in range(3):
            r = 60 + ((t * 120 + i * 40) % 120); o += f'<path d="M{200+r+50:.0f} {1235-r*.5:.0f} q{16+r*.1:.0f} {r*.5:.0f} 0 {r:.0f}" fill="none" {st(12, YEL)} opacity="{1-(r-60)/130:.2f}"/>'
    o += table(540, 1100) + plate(540, 1082) + (bites(540, 1052, 1.0) if t > hit else "")
    sh = 9 * math.sin(t * 50) if t < hit else 0
    o += cloche(lerp(540, 690, up) + sh, lerp(1076, 800, up) - 8 * math.sin(t * 6) * up, .98, 26 * up)
    z = ease((t - hit - .1) / .4); k = ease((t - h + .1) / .3)
    o = camera(o, lerp(lerp(540, 545, z), 400, k), lerp(lerp(930, 1000, z), 1040, k), lerp(lerp(1.02, 1.18, z), 1.4, k))
    return o + tag() + (title("JUST A FEW BITES!", 108, (t - c.st(1)) / .22, rot=-2) if c.st(1) < t < h - .05 else title("RUMBLE... RUMBLE...", 94, (t - h) / .2, ORANGE, 2 * math.sin(t * 20)) if hung else "")
BL = "M-380 0 C-300 -190 60 -230 400 0 C60 230 -300 190 -380 0 Z"
def bigleaf(x, y, s, body="", rot=0, sy=None, clip=None):
    veins = f'<path d="M-380 0 H380" {st(14, LEAF2)}/>' + "".join(f'<path d="M{vx} 0 q40 {d*50} 90 {d*(100 - abs(vx+20)*.13):.0f}" fill="none" {st(10, LEAF2)}/>' for vx in (-270, -130, 10, 150) for d in (-1, 1))
    leaf = f'<path d="{BL}" fill="{LEAF}" {st(13)}/>{veins}'
    if clip is not None:      # eaten from the right, with a scalloped edge at clip
        e = "".join(f"q-52 32 0 64 " for _ in range(8)); edge = f"M{clip} -256 {e}"
        leaf = (f'<defs><clipPath id="eat"><path d="{edge} L-460 256 V-256 Z"/></clipPath><clipPath id="lf"><path d="{BL}"/></clipPath></defs><path d="M-380 0 H400" {st(26)}/><path d="M-380 0 H396" {st(12, LEAF2)}/><g clip-path="url(#eat)">{leaf}</g><g clip-path="url(#lf)"><path d="{edge}" fill="none" {st(14)}/></g>')
    return G(x, y, s, leaf + body, rot=rot, sy=sy)
def s3(c):
    t = c.t; d = c.en(0) - c.st(0); T = [c.st(0) + d * f for f in (.42, .66, .84)]; fin = T[2] + .35
    o = garden(t, 230, 480, .85, pots=False)
    # the leaf kitchen: a leaf in a chef's hat
    o += f'<path d="M540 900 Q560 1120 540 1300" fill="none" {st(52)}/><path d="M540 900 Q560 1120 540 1300" fill="none" {st(32, STEM)}/>'
    o += f'<path d="M400 1290 H680 L640 1480 H440 Z" fill="{ORANGE}" {st(12)}/><rect x="376" y="1256" width="328" height="58" rx="18" fill="{ORANGE}" {st(12)}/>'
    wob = .03 * math.sin(t * 9)
    ey = "".join(f'<ellipse cx="{e}" cy="-14" rx="26" ry="33" fill="#fff" {st(8)}/><circle cx="{e+7*math.sin(t*2):.0f}" cy="-8" r="15" fill="{INK}"/>' for e in (-56, 56)) + f'<path d="M-40 38 Q0 {76+18*abs(math.sin(t*8)):.0f} 40 38 Z" fill="#5A1030" {st(8)}/><ellipse cx="-108" cy="34" rx="22" ry="14" fill="{PINK}" opacity="0.6"/><ellipse cx="108" cy="34" rx="22" ry="14" fill="{PINK}" opacity="0.6"/>'
    hat = G(0, -168, .95, f'<path d="M-84 0 V-54 C-160 -70 -140 -160 -70 -146 C-50 -200 50 -200 70 -146 C140 -160 160 -70 84 -54 V0 Z" fill="#fff" {st(11)}/><path d="M-84 -26 H84" {st(8, "#C9CEDB")}/>')
    o += bigleaf(540, 850 + 8 * math.sin(t * 3), 1.0 + wob, hat + ey, rot=2 * math.sin(t * 2.4), sy=1.0 - wob)
    if t > T[0]:
        for i in range(8):
            ph = (t * 1.2 + i / 8) % 1; x, y = lerp(345, 425, ph) + 44 * (i % 3 - 1), lerp(600, 840, ph) - 16 * (i % 3 - 1); o += G(x, y, .75 * math.sin(math.pi * ph), f'<path d="M-46 0 H40 M14 -24 L42 0 L14 24" fill="none" {st(30)}/><path d="M-46 0 H40 M14 -24 L42 0 L14 24" fill="none" {st(16, YEL)}/>', rot=70)
    if t > T[1]:
        for i in range(6):
            ph = (t * .9 + i / 6) % 1; o += drop(540 + 22 * math.sin(ph * 9 + i), lerp(1290, 990, ph), .95 * math.sin(math.pi * min(1, ph + .15)), face=True)
    if t > T[2]:
        for i in range(6):
            ph = (t * .9 + i / 6) % 1; x, y = lerp(1130, 850, ph), 760 + 45 * (i % 3) + 20 * math.sin(ph * 6 + i); o += f'<path d="M{x:.0f} {y:.0f} q26 -22 52 0 t52 0" fill="none" {st(28)}/><path d="M{x:.0f} {y:.0f} q26 -22 52 0 t52 0" fill="none" {st(14, "#fff")}/>'
    o += person(c, "ANVI", 905, FY + 10, .62, "point", "happy", look=(-.7, -.8), seed=1.3, flip=True) + amay(c, 170, FY + 10, .64, "chin", "wow", look=(.8, -.8))
    o = camera(o, 540, 950, 1.0 + .04 * ease(t / c.dur)) + tag()
    for tt_, x, y, s_, bg, fg in ((T[0], 195, 672, "SUNLIGHT", YEL, INK), (T[1], 385, 1170, "WATER", "#2F8CE8", "#fff"), (T[2], 900, 660, "AIR", "#fff", INK)): o += pill(x, y, s_, 58, bg, fg, pop=back((t - tt_) / .25) if t > tt_ else 0)
    return o + title("THE LEAF KITCHEN", 108, t / .25)
def court(u):
    """A tennis court going off into the distance, covered by u (0 to 1) of green, from the back."""
    P = lambda a, b: (540 + (a - .5) * lerp(520, 1240, b), lerp(700, 1440, b ** 1.25))     # a across, b towards us
    q = lambda *p: "M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in p)
    o = f'<path d="{q(P(-.14,-.0),P(1.14,-.0),P(1.14,1.12),P(-.14,1.12))} Z" fill="#E8703A" {st(12)}/><path d="{q(P(0,.05),P(1,.05),P(1,1),P(0,1))} Z" fill="#3B7DDD"/>'
    if u > 0:
        n = 14; e = [P(1 - i / n, lerp(.05, 1, u) + .012 * math.sin(i * 2.1 + u * 20)) for i in range(n + 1)]
        o += f'<path d="{q(P(0,.05),P(1,.05),*e)} Z" fill="#8EDB6B" {st(12)}/>' + "".join(f'<ellipse cx="{P(a,b)[0]:.0f}" cy="{P(a,b)[1]:.0f}" rx="{8+14*b:.0f}" ry="{4+7*b:.0f}" fill="#6CBF4E"/>' for a, b in ((.2, .2), (.75, .15), (.45, .35), (.15, .5), (.85, .45), (.6, .62), (.28, .75), (.82, .82), (.5, .9)) if b < .05 + .9 * u)
    ln = [(P(0,.05), P(1,.05), P(1,1), P(0,1), P(0,.05)), (P(.12,.05), P(.12,1)), (P(.88,.05), P(.88,1)), (P(.12,.27), P(.88,.27)), (P(.12,.76), P(.88,.76)), (P(.5,.27), P(.5,.76))]
    o += "".join(f'<path d="{q(*l)}" fill="none" stroke="#fff" stroke-width="10" stroke-linejoin="round" opacity="{.95 if u < 1 else .8}"/>' for l in ln)
    (x0, y0), (x1, _) = P(-.06, .5), P(1.06, .5)
    net = "".join(f"M{x:.0f} {y0-84:.0f} V{y0:.0f} " for x in range(int(x0), int(x1), 34)) + "".join(f"M{x0:.0f} {y0-k:.0f} H{x1:.0f} " for k in (22, 44, 66))
    return o + f'<path d="{net}" stroke="#1B1240" stroke-width="4" opacity="0.5"/><path d="M{x0:.0f} {y0-86:.0f} H{x1:.0f}" {st(26)}/><path d="M{x0:.0f} {y0-86:.0f} H{x1:.0f}" {st(12, "#fff")}/><path d="M{x0:.0f} {y0-90:.0f} V{y0+6:.0f} M{x1:.0f} {y0-90:.0f} V{y0+6:.0f}" {st(22)}/>'
def pajamas(x, y, s, rot=0):
    b = f'<path d="M-70 -90 L-150 -40 L-120 20 L-80 -4 V110 H80 V-4 L120 20 L150 -40 L70 -90 Q0 -50 -70 -90 Z" fill="#8FA6FF" {st(10)}/>' + f'<path d="M0 -66 V106" {st(7)}/>' + "".join(f'<circle cx="16" cy="{k}" r="7" fill="{YEL}" {st(4)}/>' for k in (-30, 20, 70)) + sparkle(-44, -10, .45) + sparkle(-40, 66, .45) + sparkle(54, 44, .4) + sparkle(-112, -24, .3) + sparkle(112, -24, .3)
    return G(x, y, s, b, rot=rot)
def s4(c):
    t = c.t; d = c.en(0) - c.st(0); b0 = c.st(0) + d * .32; j = c.st(1); u = ease((t - b0) / (d * .62)); k = ease((t - j + .1) / .3)
    o = f'<defs><linearGradient id="cs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2FA8E8"/><stop offset="1" stop-color="#BDF3E4"/></linearGradient></defs><rect x="-400" y="-400" width="1880" height="1200" fill="url(#cs)"/><rect x="-400" y="690" width="1880" height="1800" fill="#7ED957"/>'
    o += "".join(f'<circle cx="{i*120-60}" cy="{668+10*math.sin(i*3)}" r="80" fill="{LEAF2 if i % 2 else "#49B24A"}"/>' for i in range(11)) + f'<rect x="-400" y="690" width="1880" height="120" fill="#7ED957"/>'
    o += sun(850, 480, .6, t) + court(u)
    if u > 0:   # GiggleBot rolls the green out like a carpet
        o += bot(c, 540, lerp(740, 1450, u ** 1.25) , lerp(.42, .72, u), ((-150, -180), (150, -180)), "laugh", giggle=.5, roll=t * 400) if k < 1 else ""
    o += person(c, "ANVI", 905, 1470, .8, "point" if k < 1 else "hips", "wow" if u < .9 else "laugh", look=(-.8, -.4), seed=1.3, flip=True)
    if k: o += amay(c, 420, lerp(2300, 1490, k), 1.12, ((-150, -300), (150, -300)), "worried", look=(0, .7), held=pajamas(0, -215, 1.0, 5 * math.sin(t * 5)))
    else: o += amay(c, 170, 1470, .8, "head", "wow", look=(.8, -.4))
    o = camera(o, 540, 960, 1.0 + .05 * k)
    return o + tag() + (title("1 TENNIS COURT!", 120, (t - c.en(0) + .75) / .25) if c.en(0) - .75 < t < j - .05 else title("TOO BIG FOR PAJAMAS!", 92, (t - j) / .25, rot=-2) if t >= j - .05 else title("HOW MUCH SKIN?", 116, t / .25))
def s5(c):
    t = c.t; m = c.st(1) - .1; r = c.st(2); N = 7; tot = c.dur - m - .35
    n = clamp((t - m) / tot) * N if t > m else 0; cl = 380 - 94 * (math.floor(n) + ease((n % 1) * 4)) if n > 0 else 520
    cl = max(cl, -290); cater = ease((t - .7) / (m - .7))
    o = garden(t, 540, 530, .62)
    o += person(c, "ANVI", 900, FY, .8, "chin" if t < r else "hips", "smug" if t < r else "laugh", look=(-.3, -.9), seed=1.3)
    o += amay(c, 185, FY, .84, "down" if t < m else "point" if t > r - .2 else "chin", "grin" if t < m else "wow", look=(.7, -.9))
    o += bot(c, 540, FY + 30, .84, ((-165, -650), (165, -650)), "worried" if t > r + .5 else "wow" if t > m + .9 else "happy", look=(.8, -1) if t > m + .5 else (0, -.8), hop=0, giggle=.2)
    ly = 790 + 7 * math.sin(t * 3); lr = 2 * math.sin(t * 2.2)
    body = cat_erpillar(max(cl, -290) - 22 if n > 0 else lerp(760, 372, cater), -44, .92, t, 1 if n > 0 else 0, 1 + .05 * n, 5) if t > .7 else ""
    o += bigleaf(540, ly, 1.12, body, rot=lr, clip=cl)
    if n > 0:
        for i in range(12):
            ph = (t * 1.7 + i * .29) % 1; x = 540 + 1.12 * (cl - 30) + 90 * math.sin(i * 4) * ph; y = ly + lerp(0, 300, ph * ph); o += G(x, y, 1 - ph, f'<path d="M-14 0 L0 -12 L14 2 L2 12 Z" fill="{LEAF}" {st(5)}/>', rot=t * 300 + i * 40)
    z = ease((t - m) * 2.5) * (1 - ease((t - r + .1) * 3))
    return camera(o, lerp(540, 640, z), lerp(945, 860, z), lerp(1.0, 1.3, z)) + tag() + (title("MUNCH! MUNCH!", 118, (t - m) / .2, "#C8FF9A", 3 * math.sin(t * 16)) if m < t < r - .05 else title("IT IS LUNCH!", 124, (t - r) / .25, rot=-2) if t > r else title("GIGGLEBOT'S GIANT LEAF", 86, t / .25))
def s6(c):
    t = c.t; b = c.st(1); tg = c.en(1) - .25
    o = garden(t, 540, 560, 0, pots=False) + burst(540, 760, 1700, t * .5, "#FFE27A", "#FFC93C", 16)
    o += f'<rect x="-300" y="1190" width="1680" height="1200" fill="#7ED957"/><path d="M-300 1190 H1380" {st(12)}/>' + confetti(t)
    if t < tg:
        o += sun(540, 640, .95, t, shades=t > .9)
        for i, f in enumerate((broccoli, carrot, apple, broccoli, carrot, apple)):
            a = t * 1.1 + i * math.pi / 3; o += f(540 + 390 * math.cos(a), 640 + 215 * math.sin(a), .85, rot=10 * math.sin(t * 5 + i))
    j = lambda p: 42 * abs(math.sin(t * 5 + p)); g = t < b
    o += bot(c, 540, FY + 20, .8, ((-190, -500), (190, -500)), "laugh", giggle=.6, hop=j(1) * .6)
    if not g and t < b + .3: o += G(195, 1130, 1, burst(0, 0, 330 * back((t - b) / .3), t, "#fff", YEL))
    o += amay(c, 195, FY - 10, .86, "wide" if g else ((-175, -520), (70, -190)), "grin", green=g, hop=j(0), held="" if g else broccoli(52, -215, .92, 8))
    o += person(c, "ANVI", 890, FY - 10, .86, blend("point", "up", c.u(b, b + .3)), "laugh" if t > b else "happy", hop=j(2) if t > b else 0, seed=1.3, flip=True)
    o = camera(o, 540, 960, 1.0) + tag()
    if t < tg: return o + title("EAT PLANTS = SUN POWER!", 84, t / .3)
    return o + txt(540, 330, "LITTLE GIGGLES.", 118, YEL, sw=32, pop=back((t - tg) / .25)) + txt(540, 460, "BIG DISCOVERIES.", 118, "#fff", sw=32, pop=back((t - tg - .2) / .25) if t > tg + .2 else 0) + pill(540, 640, "LIKE & SUBSCRIBE!", 74, "#E62117", pop=back((t - tg - .4) / .25) * (1 + .04 * math.sin(t * 9)) if t > tg + .4 else 0)
SCENES = [s0, s1, s2, s3, s4, s5, s6]
def sfx(i, c):
    if i == 0: return [(0, "ding", .7), (c.st(1) + .15, "pop", 1.3), (c.st(1) + .35, "slideup", .5)]
    if i == 1: return [(k, "pop", .9) for k in (.5, .9, 1.3)] + [(c.st(1) + k * .5, "tick", 1.2 if k % 2 == 0 else .5) for k in range(6)]
    if i == 2: return [(.05, "tick", 1), (.2, "tick", 1), (.35, "tick", 1), (.55, "tada", 1), (c.st(2), "bzzt", .8), (c.st(2) + .5, "bzzt", .7)]
    if i == 3: d = c.en(0) - c.st(0); return [(c.st(0) + d * f, "pop", 1.1) for f in (.42, .66, .84)]
    if i == 4: return [(c.st(0) + (c.en(0) - c.st(0)) * .32, "slideup", .6), (c.en(0) - .75, "ding", .8), (c.st(1) - .1, "boing", .7)]
    if i == 5: return [(.7, "sneak", .7)] + [(c.st(1) - .1 + k * .26, "tick" if k % 2 else "pop", 1) for k in range(7)] + [(c.st(2), "slidedown", .7)]
    return [(.02, "tada", .8), (c.st(1), "pop", 1.2), (c.en(1) - .25, "pop", 1), (c.en(1) + .15, "ding", .8)]
