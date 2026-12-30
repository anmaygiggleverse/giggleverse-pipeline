"""Impossible Lab 3: What if the Moon disappeared?"""
from lab import *
MOOD = "lab"
TAG = "ANVI & AMAY'S IMPOSSIBLE LAB"
FY = 1440
MOON, MOON2, SEA, SEA2, SAND, SAND2 = "#FFF3C4", "#E9D48E", "#2F9BE8", "#1E6FC4", "#F6CF8B", "#DBA862"
def tag(): return series_tag(TAG)
def title(s, size, u=1.0, col=YEL, rot=0): return txt(540, 262, s, size, col, sw=30, pop=back(u), rot=rot)

# ---- props ----
def star(x, y, s=1.0, op=1.0): return f'<path d="M0 -20 Q3 -3 20 0 Q3 3 0 20 Q-3 3 -20 0 Q-3 -3 0 -20 Z" fill="#fff" opacity="{op:.2f}" transform="translate({x:.0f},{y:.0f}) scale({s:.2f})"/>'
def stars(t, many=0.0):
    """many = 0 is a moonlit sky with a few stars; 1 is a dark sky packed with them."""
    o = ""
    if many > 0:   # a soft milky band
        o += f'<g opacity="{.5*many:.2f}">' + "".join(glow(60 + i * 160, 900 - i * 100, 190, "#B9A6FF", .5) for i in range(7)) + '</g>'
    for i in range(18 + int(110 * many)):
        x, y = (i * 397 + i * i * 13) % 1240 - 80, 170 + (i * 211 + i * i * 7) % 760
        o += star(x, y, (.35 + .13 * (i % 5)) * (1 + .3 * math.sin(t * 3 + i)), .9 if i % 3 else .65)
    return o
def moon(x, y, s=1.0, t=0.0, expr="happy", op=1.0, look=(0, 0), arms=None):
    """The Moon, with a sleepy smile. arms: two hand positions in its own units, for pulling."""
    if op <= 0: return ""
    ar = "" if not arms else "".join(f'<path d="M{sd*120} 60 Q{sd*230} {(60+hy)/2:.0f} {hx:.0f} {hy:.0f}" fill="none" {st(48)}/><path d="M{sd*120} 60 Q{sd*230} {(60+hy)/2:.0f} {hx:.0f} {hy:.0f}" fill="none" {st(30, MOON)}/><circle cx="{hx:.0f}" cy="{hy:.0f}" r="32" fill="{MOON}" {st(9)}/>' for sd, (hx, hy) in zip((-1, 1), arms))
    ey = (f'<path d="M-80 -6 Q-56 18 -32 -6 M32 -6 Q56 18 80 -6" fill="none" {st(12)}/>' if expr == "sleep" else
          "".join(f'<ellipse cx="{e}" cy="-8" rx="{24 if expr=="wow" else 19}" ry="{32 if expr=="wow" else 26}" fill="{INK}"/><circle cx="{e+7+6*look[0]:.0f}" cy="{-18+7*look[1]:.0f}" r="8" fill="#fff"/>' for e in (-56, 56)))
    mt = f'<ellipse cx="0" cy="62" rx="20" ry="26" fill="#5A1030" {st(8)}/>' if expr == "wow" else f'<path d="M-40 48 Q0 90 40 48 Z" fill="#5A1030" {st(9)}/>' if expr == "happy" else f'<path d="M-24 52 Q0 74 24 52" fill="none" {st(10)}/>'
    b = f'<circle r="172" fill="{MOON}" {st(12)}/><path d="M60 -160 A172 172 0 0 1 60 160 A220 220 0 0 0 60 -160 Z" fill="{MOON2}"/>' + "".join(f'<circle cx="{a}" cy="{q}" r="{r}" fill="{MOON2}"/>' for a, q, r in ((-98, -84, 26), (-20, -122, 16), (72, -92, 22), (-112, 74, 18), (98, 78, 15), (4, 128, 20))) + ey + mt + f'<ellipse cx="-104" cy="36" rx="22" ry="14" fill="{PINK}" opacity="0.5"/><ellipse cx="104" cy="36" rx="22" ry="14" fill="{PINK}" opacity="0.5"/>'
    return f'<g opacity="{op:.2f}">' + glow(x, y, 440 * s, "#FFF6CF", .6) + G(x, y, s, ar + b, rot=3 * math.sin(t * 1.6)) + '</g>'
def ghost(x, y, s=1.0, t=0.0):
    """A dashed outline where the Moon used to be."""
    return G(x, y, s, f'<circle r="168" fill="none" stroke="#fff" stroke-width="9" stroke-dasharray="26 26" opacity="0.75"/>', rot=t * 12)
def sun(x, y, s, t, arms=None):
    rays = "".join(f'<path d="M-26 -150 L0 {-214-12*math.sin(t*4+i*2):.0f} L26 -150 Z" fill="{ORANGE if i%2 else YEL}" {st(8)} transform="rotate({i*30+t*14:.1f})"/>' for i in range(12))
    ar = "" if not arms else "".join(f'<path d="M{sd*110} 80 Q{sd*220} {(80+hy)/2:.0f} {hx:.0f} {hy:.0f}" fill="none" {st(42)}/><path d="M{sd*110} 80 Q{sd*220} {(80+hy)/2:.0f} {hx:.0f} {hy:.0f}" fill="none" {st(25, YEL)}/><circle cx="{hx:.0f}" cy="{hy:.0f}" r="28" fill="{YEL}" {st(9)}/>' for sd, (hx, hy) in zip((-1, 1), arms))
    return glow(x, y, 430 * s, "#FFF3A8", .75) + G(x, y, s, rays + ar + f'<circle r="142" fill="{YEL}" {st(10)}/><circle cx="-10" cy="-12" r="118" fill="#FFE27A"/><path d="M-92 -34 H92 V-14 Q84 34 44 34 Q8 34 4 -8 H-4 Q-8 34 -44 34 Q-84 34 -92 -14 Z" fill="{INK}"/><path d="M-68 -14 l18 -10 M28 -14 l18 -10" {st(8, "#8F84E0")}/><path d="M-40 62 Q0 100 40 62" fill="none" {st(10)}/>')
def castle(x, y, s=1.0, flat=0.0, flag=True, t=0.0):
    """Sandcastle standing at (x, y). flat = 1 is squashed."""
    cren = lambda x0, w, y0: f'<path d="M{x0} {y0} v-34 h{w/5:.0f} v18 h{w/5:.0f} v-18 h{w/5:.0f} v18 h{w/5:.0f} v-18 h{w/5:.0f} v34 Z" fill="{SAND}" {st(8)}/>'
    f = f'<path d="M0 -268 V-350" {st(10)}/><path d="M4 -348 q34 {-14+8*math.sin(t*7):.0f} 66 6 q-28 {10+6*math.sin(t*7):.0f} -66 34 Z" fill="{PINK}" {st(7)}/>' if flag else ""
    b = f + f'<rect x="-52" y="-238" width="104" height="130" fill="{SAND}" {st(9)}/>' + cren(-60, 120, -234) + f'<rect x="-150" y="-140" width="84" height="140" fill="{SAND}" {st(9)}/><rect x="66" y="-140" width="84" height="140" fill="{SAND}" {st(9)}/>' + cren(-156, 96, -136) + cren(60, 96, -136) + f'<rect x="-90" y="-112" width="180" height="112" fill="{SAND}" {st(9)}/><path d="M-32 0 V-46 Q0 -92 32 -46 V0 Z" fill="#8F5F36" {st(8)}/><circle cx="-108" cy="-84" r="13" fill="#8F5F36"/><circle cx="108" cy="-84" r="13" fill="#8F5F36"/><circle cx="0" cy="-178" r="15" fill="#8F5F36"/>'
    return G(x, y, s * (1 + .35 * flat), b, sy=s * (1 - .8 * flat))
def crab(x, y, s, t, expr="happy"):
    w = 8 * math.sin(t * 14)
    b = "".join(f'<path d="M{d*50} -20 q{d*34} {-8+w*d*(1 if i%2 else -1):.0f} {d*(42+i*6)} {22-i*4}" fill="none" {st(10)}/>' for d in (-1, 1) for i in range(3))
    b += "".join(f'<path d="M{d*52} -50 Q{d*96} -60 {d*92} -98" fill="none" {st(20)}/><path d="M{d*52} -50 Q{d*96} -60 {d*92} -98" fill="none" {st(9, "#FF5A4F")}/><path d="M{d*92} -92 q{-d*34} -28 {-d*6} -62 l{d*6} 28 l{d*18} -26 q{d*20} 40 {-d*18} 60 Z" fill="#FF5A4F" {st(8)}/>' for d in (-1, 1))
    b += f'<ellipse cx="0" cy="-34" rx="72" ry="46" fill="#FF5A4F" {st(9)}/>' + "".join(f'<path d="M{e} -72 v-26" {st(10)}/><circle cx="{e}" cy="-104" r="17" fill="#fff" {st(7)}/><circle cx="{e}" cy="-104" r="8" fill="{INK}"/>' for e in (-24, 24)) + (f'<path d="M-18 -30 Q0 -12 18 -30" fill="none" {st(7)}/>' if expr == "happy" else f'<ellipse cx="0" cy="-22" rx="10" ry="12" fill="#5A1030" {st(6)}/>')
    return G(x, y, s, b)
def boat(x, y, s, t, rot=0):
    """Pickle's little boat; (x, y) is on the water line."""
    return G(x, y, s, cat(0, -20, .62, t, "smug") + f'<path d="M-170 -44 H170 Q140 50 90 50 H-90 Q-140 50 -170 -44 Z" fill="{PINK}" {st(11)}/><path d="M-158 -14 H158" {st(12, "#fff")}/>', rot=rot)
def arrow(x, y, L, col, up=True, s=1.0, op=1.0):
    d = -1 if up else 1; p = f"M0 0 V{d*L:.0f} M-34 {d*(L-36):.0f} L0 {d*L:.0f} L34 {d*(L-36):.0f}"
    return f'<g transform="translate({x:.0f},{y:.0f}) scale({s:.2f})" opacity="{op:.2f}"><path d="{p}" fill="none" {st(36)}/><path d="{p}" fill="none" {st(19, col)}/></g>'
def wave(y, t, amp=12, x0=-300, x1=1380, bulge=0.0, bx=540, bw=330, k=.02):
    pts = []
    for i in range(57):
        x = lerp(x0, x1, i / 56); pts.append(f"{x:.0f} {y - bulge*math.exp(-((x-bx)/bw)**2) + amp*math.sin(x*k + t*2.6):.0f}")
    return "M" + " L".join(pts)
def water(y, t, bottom=2300, col=SEA, op=1.0, **k):
    w = wave(y, t, **k); x0, x1 = k.get("x0", -300), k.get("x1", 1380)
    return f'<g opacity="{op:.2f}"><path d="{w} L{x1} {bottom} L{x0} {bottom} Z" fill="{col}"/><path d="{w}" fill="none" {st(30)}/><path d="{w}" fill="none" {st(15, "#D8F4FF")}/></g>'

# ---- places ----
def night(t, dark=0.0, many=None):
    """Sky only. dark = 0 is moonlit blue, 1 is a moonless night."""
    o = '<defs><linearGradient id="nn" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1F2C8F"/><stop offset="1" stop-color="#4F86E0"/></linearGradient><linearGradient id="nd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#070420"/><stop offset="1" stop-color="#1D1A58"/></linearGradient></defs><rect x="-300" y="-300" width="1680" height="2620" fill="url(#nn)"/>'
    if dark > 0: o += f'<rect x="-300" y="-300" width="1680" height="2620" fill="url(#nd)" opacity="{dark:.2f}"/>'
    return o + stars(t, dark * .35 if many is None else many)
def beach(t, dark=0.0, many=None, sky_body="", glitter=0.0):
    """Night beach from the front: sky, sea, sand."""
    o = night(t, dark, many) + sky_body
    o += f'<rect x="-300" y="935" width="1680" height="400" fill="{SEA2}"/><path d="M-300 935 H1380" {st(11)}/>'
    for r in range(5):
        yy = 975 + r * 42; o += "".join(f'<path d="M{(q*230+r*97+t*(26+r*9))%1700-300:.0f} {yy} q22 -16 44 0 t44 0" fill="none" {st(8, "#7CC8FF")} opacity="0.6"/>' for q in range(8))
    if glitter > 0: o += f'<g opacity="{glitter:.2f}">' + "".join(f'<rect x="{540-w/2+18*math.sin(t*4+i):.0f}" y="{955+i*30}" width="{w}" height="14" rx="7" fill="{MOON}"/>' for i, w in enumerate((150, 210, 170, 250, 200, 280))) + '</g>'
    sh = 1165 + 12 * math.sin(t * 1.8)
    o += f'<path d="{wave(sh, t, 14, k=.011)} L1380 2300 L-300 2300 Z" fill="{SAND}" {st(30)}/><path d="{wave(sh, t, 14, k=.011)}" fill="none" {st(18, "#fff")}/>'
    o += "".join(f'<ellipse cx="{(i*317)%1240-80}" cy="{1240+(i*131)%620}" rx="{12+i%3*6}" ry="5" fill="{SAND2}"/>' for i in range(26))
    o += G(985, 1690, 1, f'<path d="M0 -40 L12 -12 L42 -10 L18 8 L28 38 L0 20 L-28 38 L-18 8 L-42 -10 L-12 -12 Z" fill="{ORANGE}" {st(8)}/>', rot=14) + G(110, 1715, 1, f'<path d="M-44 16 Q-40 -40 0 -40 Q40 -40 44 16 Z M0 -38 V14 M-22 -34 L-14 14 M22 -34 L14 14" fill="#FFB3D1" {st(8)}/>')
    if dark > 0: o += f'<rect x="-300" y="935" width="1680" height="1400" fill="#0B0733" opacity="{.52*dark:.2f}"/>'
    return o

# ---- scenes ----
def s0(c):
    t = c.t; a = c.st(1); off = c.en(0) + .02; d = ease((t - off) / .16); pull = math.sin(math.pi * clamp((t - off + .22) / .4)) * 60
    mx, my = 540, 560; body = moon(mx, my, 1.0, t, "wow" if t > off - .2 else "sleep", 1 - d)
    if d > 0: body += ghost(mx, my, 1.0, t) + (G(mx, my, 1, burst(0, 0, 250 * back((t - off) / .2), t, "#fff", MOON)) if t < off + .22 else "")
    o = beach(t, d, sky_body=body, glitter=1 - d)
    hy = 1010 + pull   # the light-switch cord hangs from the Moon to GiggleBot's claw
    if t < off + .3: o += f'<path d="M{mx+120} {my+130} Q{mx+175} {hy-150:.0f} {mx+152} {hy:.0f}" fill="none" {st(20)}/><path d="M{mx+120} {my+130} Q{mx+175} {hy-150:.0f} {mx+152} {hy:.0f}" fill="none" {st(9, YEL)}/>'
    o += bot(c, 540, FY + 40, .8, ((-190, -200), (190, (hy - FY - 40) / .8 + 4) if t < off + .3 else (170, -430)), "worried" if t > off + .25 else "happy", look=(.2, -.9), giggle=.2)
    o += amay_(c, 180, .82, blend("down", "head", c.u(off, off + .25)), "wow" if t > off else "happy", (.5, -.9), hop=40 * abs(math.sin((t - off) * 8)) if off < t < off + .4 else 0)
    o += person(c, "ANVI", 900, FY, .84, blend("down", "chin", c.u(off + .2, off + .5)), "wow" if t > off else "happy", look=(-.5, -.9), seed=1.3)
    return camera(o, 540, 945, 1 + .05 * ease(t / c.dur)) + tag() + title("WHAT IF... NO MOON?", 96, t / .25 + .3)
def amay_(c, x, s, hands="down", expr="happy", look=(0, 0), **k): return person(c, "AMAY", x, FY, s, hands, expr, look=look, **k)
def port(x, y, letter, name, col, body, u, tilt):
    if u <= 0: return ""
    i = "pt" + letter
    return G(x, y, back(u), f'<defs><clipPath id="{i}"><circle r="140"/></clipPath></defs><circle r="168" cy="12" fill="{INK}"/><circle r="164" fill="{col}" {st(9)}/><g clip-path="url(#{i})"><rect x="-150" y="-150" width="300" height="300" fill="#2A2F8F"/>{body}</g><circle r="138" fill="none" {st(9)}/>' + f'<circle cx="-112" cy="-126" r="44" fill="{col}" {st(10)}/>' + txt(-112, -124, letter, 60, "#fff", sw=0) + pill(0, 196, name, 42, col), rot=tilt)
def face(y, e=1): return f'<circle cx="-26" cy="{y}" r="9" fill="{INK}"/><circle cx="26" cy="{y}" r="9" fill="{INK}"/>' + (f'<path d="M-16 {y+20} Q0 {y+36} 16 {y+20}" fill="none" {st(7)}/>' if e == 1 else f'<path d="M-16 {y+26} H16" {st(7)}/>' if e == 0 else f'<ellipse cx="0" cy="{y+30}" rx="11" ry="14" fill="#5A1030" {st(6)}/>')
def s1(c):
    t = c.t; q = c.st(1); left = 3 - (t - q); w = lambda p: 2.5 * math.sin(t * 5 + p)
    o = beach(t, 1) + bot(c, 540, FY + 60, .6, ((-200, -330 + 60 * math.sin(t * 6)), (200, -330 - 60 * math.sin(t * 6))), "wow", look=(math.sin(t * 3), -.9))
    o += amay_(c, 185, .78, "chin", "think", (.6, -.9), tilt=-5) + person(c, "ANVI", 890, FY, .84, blend("point", "hips", c.u(q, q + .3)), "grin" if t < q else "smug", look=(0, 0) if t < q else (-.5, -.8), seed=1.3, flip=True)
    o = camera(o, 540, 945, 1.04) + tag() + title("WHAT WOULD THE SEA DO?", 78, t / .25)
    fly = -14 + 16 * math.sin(t * 4)
    A = "".join(star(x, y, .6) for x, y in ((-90, 60), (80, 90), (96, -70), (-20, 110))) + G(0, fly, 1, f'<path d="M-46 -20 C-120 -80 -130 0 -60 10 M46 -20 C120 -80 130 0 60 10" fill="#fff" {st(8)}/><path d="M-76 30 Q-90 -50 -40 -40 Q-20 -76 14 -52 Q60 -70 66 -18 Q92 30 40 50 Q0 74 -40 54 Q-66 56 -76 30 Z" fill="{SEA}" {st(9)}/>' + face(-10, 2))
    B = f'<path d="M-160 0 q26 -40 52 0 t52 0 t52 0 t52 0 t52 0 t52 0 V160 H-160 Z" fill="{SEA}" {st(9)}/>' + face(48, 0)
    lv = 50 + 14 * math.sin(t * 3)
    C_ = f'<path d="M-160 {lv:.0f} q26 -22 52 0 t52 0 t52 0 t52 0 t52 0 t52 0 V160 H-160 Z" fill="{SEA}" {st(9)}/><path d="M-160 -62 H160" stroke="#fff" stroke-width="9" stroke-dasharray="20 18"/>' + arrow(0, -44, 60, YEL, False, .8) + G(0, lv + 34, .8, face(0))
    o += port(200, 560, "A", "FLIES AWAY", ORANGE, A, (t - .4) / .3, w(0)) + port(540, 560, "B", "STOPS", "#6A5CFF", B, (t - .9) / .3, w(2)) + port(880, 560, "C", "SMALL TIDES", "#0FA294", C_, (t - 1.4) / .3, w(4))
    return o + (countdown(540, 915, max(.01, left), 3, 100) if t >= q else "")
def slope(t):   # the beach from the side: dry sand on the left, sea bed on the right
    return f'<path d="M-300 1290 L470 1290 Q640 1300 760 1420 T1380 1720 V2300 H-300 Z" fill="{SAND}" {st(14)}/>' + "".join(f'<ellipse cx="{(i*317)%760-160}" cy="{1345+(i*131)%560}" rx="{12+i%3*6}" ry="5" fill="{SAND2}"/>' for i in range(20))
def s2(c):
    t = c.t; b = c.st(1); a = c.st(2); e = c.en(2); jump = clamp((t - e + .1) / .42); sq = ease((t - e - .3) / .1)
    o = night(t, 1) + ghost(800, 560, .7, t)
    rise = ease(t / .9); lv = lerp(1590, 1395, rise) + 10 * math.sin(t * 2)
    o += water(lv, t, amp=9, x0=440) + bot(c, 885, 1560 + (lv - 1395) * .6, .7, ((-190, -330 + 40 * math.sin(t * 6)), (190, -420)), "laugh" if t > b else "happy", look=(-.9, 0), giggle=.8 if t > e + .3 else .2)
    o += f'<clipPath id="ws"><path d="M440 {lv:.0f} H1380 V2300 H440 Z"/></clipPath><g clip-path="url(#ws)" opacity="0.8">' + water(lv, t, amp=9, x0=440) + '</g>'
    o += slope(t)
    if t > .25: o += f'<g opacity="{ease((t-.25)*4):.2f}"><path d="M-300 1130 H1380" stroke="{YEL}" stroke-width="12" stroke-dasharray="34 26"/></g>'
    o += castle(440, 1296, .86, sq, flag=sq < .5, t=t) + (crab(655, 1335, .62, t, "wow" if sq else "happy") if t > b else "")
    if sq: o += "".join(G(440 + (i - 5) * 46 * (1 + 1.2 * (t - e - .3)), 1240 - 190 * math.sin(math.pi * clamp((t - e - .3) / .6)) * (1 - abs(i - 5) / 8), 1, f'<circle r="{12+i%3*5}" fill="{SAND}" {st(6)}/>') for i in range(11) if t < e + .9)
    ax = lerp(178, 440, ease(jump)); hop = 330 * math.sin(math.pi * jump) if jump < 1 else 0
    by = lerp(1300, 1262, jump)
    bucket = f'<g transform="translate(0,-640)"><path d="M-104 0 L-78 -120 H78 L104 0 Z" fill="{SKY}" {st(10)}/><path d="M-112 0 H112" {st(26)}/><path d="M-112 0 H112" {st(12, "#fff")}/></g>'
    o += person(c, "AMAY", ax, by, .8, "wide" if t < b else "up" if t < e + .3 else "shrug", "worried" if t < b or sq else "laugh", look=(.8, .4) if t < e else (0, .8), hop=hop + (24 * abs(math.sin(t * 9)) if a < t < e - .1 else 0), held=bucket)
    z = ease((t - e + .1) * 3)
    o = camera(o, lerp(540, 440, z), lerp(980, 1060, z), lerp(1.0, 1.22, z))
    return o + tag() + (pill(800, 1052, "OLD HIGH TIDE", 46, YEL, INK, pop=back((t - .35) / .25)) if .35 < t < e - .15 else "") + (title("SMALLER TIDES!", 118, (t - b) / .22, rot=-2) if b < t < e + .25 else title("OOPS!", 150, (t - e - .3) / .2, ORANGE, -3) if t > e + .3 else title("HERE COMES THE TIDE...", 88, t / .2))
def post(x, y0, y1, hi):   # striped tide post
    n = 7; h = (y1 - y0) / n
    return f'<rect x="{x-24}" y="{y0}" width="48" height="{y1-y0}" fill="#fff" {st(11)}/>' + "".join(f'<rect x="{x-24}" y="{y0+i*h:.0f}" width="48" height="{h:.0f}" fill="#E62117"/>' for i in range(0, n, 2)) + f'<rect x="{x-24}" y="{y0}" width="48" height="{y1-y0}" fill="none" {st(11)}/>'
def tides(c, base, swing, u, body, sky_, pull_col, my):
    """Sea with a post and Pickle's boat. u (0 to 1) is how far the tide is up."""
    t = c.t; y = base - swing * u; o = sky_ + body
    for i in range(3):
        ph = (t * .9 + i / 3) % 1; o += arrow((300, 540, 780)[i], y - 40 - 70 * ph, 70, pull_col, True, .95, math.sin(math.pi * ph) * clamp(u * 3))
    o += post(935, 860, 1500, 0) + boat(420, y - 26, .92, t, 4 * math.sin(t * 2.2)) + water(y, t, amp=10, col=SEA)
    for i, fx in enumerate((160, 560, 800)):
        x = (fx + t * 40 * (1 if i % 2 else -1)) % 1200 - 60; fl = -1 if i % 2 else 1
        o += G(x, 1660 + 60 * (i % 2) + 10 * math.sin(t * 3 + i), .8, f'<path d="M50 0 l46 -34 v68 Z" fill="{[ORANGE, PINK, YEL][i]}" {st(8)}/><ellipse rx="64" ry="38" fill="{[ORANGE, PINK, YEL][i]}" {st(8)}/><circle cx="-30" cy="-8" r="8" fill="{INK}"/>', flip=fl < 0)
    return o, y
def s3(c):
    t = c.t; T = c.dur; u = .5 - .5 * math.cos(2 * math.pi * clamp((t - .35) / (T - .5)) * 1.5) if t > .35 else 0
    g = 14 * math.sin(t * 5)
    o, y = tides(c, 1330, 290, u, moon(540, 540, .98, t, "happy", look=(0, 1), arms=((-225, 205 - 55 * u + g), (225, 205 - 55 * u - g))), night(t, 0), MOON, 540)
    o = camera(o, 540, 960, 1.0 + .03 * ease(t / T)) + tag() + title("THE MOON PULLS THE SEA", 80, t / .25)
    return o + pill(760, 1420, "HIGH TIDE" if u > .55 else "LOW TIDE", 58, YEL if u > .55 else "#6A5CFF", INK if u > .55 else "#fff")
def day(t):
    o = '<defs><linearGradient id="dy" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2FA8E8"/><stop offset="1" stop-color="#C9F3FF"/></linearGradient></defs><rect x="-300" y="-300" width="1680" height="2620" fill="url(#dy)"/>'
    for i in range(3):
        cx = (i * 520 + t * 24) % 1500 - 200; o += f'<g fill="#fff" opacity="0.85"><circle cx="{cx:.0f}" cy="{430+i*150}" r="46"/><circle cx="{cx+56:.0f}" cy="{410+i*150}" r="60"/><circle cx="{cx+118:.0f}" cy="{432+i*150}" r="42"/><rect x="{cx-40:.0f}" y="{430+i*150}" width="200" height="46" rx="23"/></g>'
    return o
def s4(c):
    t = c.t; T = c.dur; u = .5 - .5 * math.cos(2 * math.pi * clamp((t - .3) / (T - .4)) * 1.5) if t > .3 else 0; g = 12 * math.sin(t * 5)
    o, y = tides(c, 1330, 97, u, ghost(860, 520, .62, t) + sun(400, 580, .85, t, ((-215, 235 + g), (215, 235 - g))), day(t), YEL, 540)
    o += f'<path d="M720 1040 H1160" stroke="{INK}" stroke-width="12" stroke-dasharray="30 22"/>'
    o = camera(o, 540, 960, 1.0 + .03 * ease(t / T)) + tag() + title("THE SUN PULLS TOO!", 104, t / .25)
    return o + (pill(790, 985, "MOON TIDE", 46, MOON, INK, pop=back((t - .5) / .25)) if t > .5 else "") + (pill(770, 1420, "ABOUT 1/3 AS HIGH", 50, YEL, INK, pop=back((t - 1.6) / .25)) if t > 1.6 else "")
def pickle_stars(x, y, s, u, t):
    """A pretend constellation shaped like Pickle's head."""
    P = [(-120, -40), (-110, -170), (-45, -110), (45, -110), (110, -170), (120, -40), (70, 60), (0, 85), (-70, 60), (-120, -40)]
    n = clamp(u) * (len(P) - 1); L = "".join(f'M{P[i][0]} {P[i][1]} L{lerp(P[i][0],P[i+1][0],min(1,n-i)):.0f} {lerp(P[i][1],P[i+1][1],min(1,n-i)):.0f} ' for i in range(len(P) - 1) if n > i)
    fc = f'<path d="M-62 -30 H-26 M26 -30 H62 M-14 10 L0 22 L14 10 M-60 20 l-50 -6 M60 20 l50 -6" fill="none" {st(8, "#BFE6FF")}/>' if u >= 1 else ""
    return G(x, y, s, f'<path d="{L}" fill="none" {st(6, "#BFE6FF")}/>' + fc + "".join(G(a, b, .75 + .15 * math.sin(t * 6 + i), sparkle(0, 0, 1)) for i, (a, b) in enumerate(P[:-1]) if n >= i), rot=2 * math.sin(t))
def s5(c):
    t = c.t; b = c.st(1); m = ease((t - b) / .5); f = 1 - ease((t - b + .1) / .3)
    o = beach(t, 1, .12 + .88 * m) + (pickle_stars(540, 620, 1.35, (t - b - .25) / .8, t) if t > b else "")
    if t < b and t > .15:   # Amay's torch
        a = 200 * math.sin(t * 3); o += f'<path d="M330 1100 L{620+a:.0f} 560 L{900+a:.0f} 700 Z" fill="#FFF3A8" opacity="{.4*f:.2f}"/>'
    torch = G(165, -400, 1, f'<rect x="-22" y="-30" width="44" height="100" rx="12" fill="#E62117" {st(9)}/><path d="M-36 -30 L-28 -72 H28 L36 -30 Z" fill="{YEL}" {st(9)}/>', rot=35)
    o += bot(c, 560, FY + 50, .7, ((-190, -250), (190, -250)), "worried" if t < b else "wow", look=(0, -.9))
    o += amay_(c, 200, .88, ((-128, -165), (150, -365)), "worried" if t < b else "wow", (.6, -.6), held=torch) + person(c, "ANVI", 890, FY, .88, blend("down", "point", c.u(b - .1, b + .2)), "happy" if t < b else "laugh", look=(-.5, -.9), seed=1.3, flip=True)
    return camera(o, 540, 945, 1.0 + .04 * ease(t / c.dur)) + tag() + (title("SO MANY STARS!", 116, (t - b) / .25) if t > b else title("DARKER NIGHTS...", 110, t / .25, "#BFE6FF"))
def s6(c):
    t = c.t; off = c.en(0) + .35; d = ease((t - off) / .12) ; fl = (0 if math.sin(t * 40) > 0 else .7) if off - .35 < t < off else 0; k = max(d, fl); n = c.st(2)
    y = lerp(1500, 1190, ease(t / 1.0)) + 14 * math.sin(t * 2.4) + 150 * ease((t - off) / .5); x = 540 + 26 * math.sin(t * 1.7)
    o = beach(t, 1, .35)
    if k < 1: o += f'<g opacity="{1-k:.2f}">' + glow(x, y - 260, 620, "#FFF6CF", .8) + '</g>'
    # balloons lift GiggleBot, who is wearing a cardboard moon with a lamp inside
    for i, (bx, by, col) in enumerate(((-150, -760, PINK), (150, -760, TEAL), (0, -815, ORANGE))):
        w = 12 * math.sin(t * 2 + i)
        if i == 2 and t > off: continue
        o += f'<path d="M{x+bx+w:.0f} {y+by+100:.0f} L{x:.0f} {y-490:.0f}" {st(6, "#E9E4FF")}/>' + G(x + bx + w, y + by, 1, f'<path d="M0 86 l-14 20 h28 Z" fill="{col}" {st(8)}/><ellipse rx="74" ry="88" fill="{col}" {st(10)}/><path d="M-36 -26 Q-30 -54 -8 -58" fill="none" {st(10, "#fff")}/>')
    col, col2 = (MOON, MOON2) if k < .5 else ("#4B4672", "#3A355E")
    o += G(x, y - 245, 1, f'<circle r="262" fill="{col}" {st(13)}/>' + "".join(f'<circle cx="{a}" cy="{b}" r="{r}" fill="{col2}"/>' for a, b, r in ((-195, -90, 30), (-150, 160, 24), (190, 110, 32), (150, -170, 22), (-60, -218, 18), (215, -20, 16))), rot=4 * math.sin(t * 2))
    o += bot(c, x, y, .74, ((-215, -330), (215, -330)) if t < off else ((-190, -180), (190, -180)), "happy" if t < off - .3 else "worried", look=(0, 0) if t < off else (.8 * math.sin(t * 5), -.3), giggle=.3 if t < off else 0)
    if t > off:
        for i in range(4):
            ph = ((t - off) * .7 + i / 4) % 1; o += f'<circle cx="{x+120+30*math.sin(ph*7+i):.0f}" cy="{y-500-190*ph:.0f}" r="{16+34*ph:.0f}" fill="#B9B4D9" opacity="{.7*(1-ph):.2f}"/>'
    o += amay_(c, 170, .8, "up" if t < off else "head", "grin" if t < off - .3 else "wow", (.7, -.8)) + person(c, "ANVI", 915, FY, .86, blend("down", "shrug", c.u(n - .1, n + .2)), "happy" if t < off else "smug", look=(-.7, -.8) if t < n + .2 else (0, 0), seed=1.3)
    return camera(o, 540, 945, 1.0) + tag() + (title("THE NEW MOON?!", 116, t / .25) if t < off - .1 else title("FZZT!", 150, (t - off) / .15, ORANGE, 3 * math.sin(t * 20)) if t < n - .05 else title("NEW MOON = DARK MOON", 80, (t - n) / .25, "#BFE6FF"))
def s7(c):
    t = c.t; b = c.st(1); tg = c.en(1) - .25; hug = t >= b
    my = lerp(1050, 640, back(t / .55)) if t < tg else lerp(640, 806, ease((t - tg) * 4))
    ms = 1.0 if t < tg else lerp(1.0, .5, ease((t - tg) * 4))
    o = beach(t, 0, .2, sky_body=burst(540, my, 1500, t * .4, "#3E57C9", "#3450BE", 18) + moon(540, my, ms, t, "happy", look=(0, .5), arms=((-250, 60 - 80 * abs(math.sin(t * 6))), (250, 60 - 80 * abs(math.sin(t * 6 + 1))))), glitter=1) + confetti(t)
    j = lambda p: 42 * abs(math.sin(t * 5 + p))
    o += bot(c, 540, FY + 50, .72, ((-190, -480), (190, -480)), "laugh", giggle=.7, hop=j(1) * .5) + crab(740, 1790, .8, t)
    o += amay_(c, 185, .86, "wide" if not hug else "up", "grin" if not hug else "laugh", (.5, -.8), hop=j(0) if hug else 0) + person(c, "ANVI", 895, FY, .88, blend("point", "up", c.u(b, b + .3)), "happy" if not hug else "laugh", hop=j(2) if hug else 0, seed=1.3, flip=True)
    o = camera(o, 540, 960, 1.0) + tag()
    if t < tg: return o + title("THANK YOU, MOON!", 112, t / .3)
    return o + txt(540, 330, "LITTLE GIGGLES.", 118, YEL, sw=32, pop=back((t - tg) / .25)) + txt(540, 460, "BIG DISCOVERIES.", 118, "#fff", sw=32, pop=back((t - tg - .2) / .25) if t > tg + .2 else 0) + pill(540, 630, "LIKE & SUBSCRIBE!", 74, "#E62117", pop=back((t - tg - .4) / .25) * (1 + .04 * math.sin(t * 9)) if t > tg + .4 else 0)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7]
def sfx(i, c):
    if i == 0: return [(0, "ding", .7), (c.en(0) - .02, "tick", 1.6), (c.en(0) + .05, "slidedown", .8)]
    if i == 1: return [(k, "pop", .9) for k in (.4, .9, 1.4)] + [(c.st(1) + k * .5, "tick", 1.2 if k % 2 == 0 else .5) for k in range(6)]
    if i == 2: return [(.05, "whoosh", 1), (c.st(1), "tada", .8), (c.en(2) - .1, "slideup", .5), (c.en(2) + .3, "slam", 1.2)]
    if i == 3: return [(.35, "slideup", .5), (c.dur * .5, "slidedown", .4)]
    if i == 4: return [(.02, "ding", .8), (1.6, "pop", 1)]
    if i == 5: return [(.05, "sneak", .7), (c.st(1), "tada", .7)]
    if i == 6: return [(0, "slideup", .7), (c.en(0) + .0, "bzzt", .8), (c.en(0) + .35, "slidedown", .7), (c.st(2), "pop", .8)]
    return [(.02, "tada", .8), (c.st(1), "pop", 1.2), (c.en(1) - .25, "pop", 1), (c.en(1) + .15, "ding", .8)]
