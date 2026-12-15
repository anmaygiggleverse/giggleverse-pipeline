"""Scene animations for episode 5: Mo and the Knock-Knock Door. Each function draws one scene at time c.t (seconds)."""
import math
from rig import *

MUMC = "#7A4E26"
# Bongo's hut: walls, roof, a round window and a door (hinged on its left edge)
HL, HR, HT, HB = 380, 920, 950, 1560
DX, DW, DT = 530, 240, 1200
WX, WY, WR = 650, 1080, 55

# ---- small props for this episode ----
def door_panel(x0, top, w, bot, o, col="#E07B39"):
    """A door hinged at x0; o 0..1 swings it open towards us."""
    th = o * 1.9
    fx = x0 + w * math.cos(th); dy = 30 * math.sin(th)
    kx = x0 + (w - 34) * math.cos(th)
    return (f'<path d="M{x0} {top} L{fx:.0f} {top - dy:.0f} L{fx:.0f} {bot + dy:.0f} L{x0} {bot} Z" fill="{col}" stroke="#8A4318" stroke-width="7" stroke-linejoin="round"/>'
            f'<path d="M{x0 + (fx - x0) * 0.2:.0f} {top + 40} L{x0 + (fx - x0) * 0.8:.0f} {top + 40 - dy * 0.6:.0f} L{x0 + (fx - x0) * 0.8:.0f} {top + (bot - top) * 0.45:.0f} L{x0 + (fx - x0) * 0.2:.0f} {top + (bot - top) * 0.45:.0f} Z" fill="#000" opacity="0.08"/>'
            f'<circle cx="{kx:.0f}" cy="{(top + bot) / 2 + 20:.0f}" r="{13 * max(0.3, abs(math.cos(th))):.0f}" fill="#FFD93B" stroke="#B8860B" stroke-width="3"/>')
def hut(t, o=0.0, inside="", window="", shake=0.0):
    """Bongo's hut. inside: SVG seen through the open doorway; window: SVG seen through the round window."""
    jx = shake * 8 * math.sin(t * 60)
    out = f'<g transform="translate({jx:.1f},0)">'
    out += (f'<rect x="{HL}" y="{HT}" width="{HR - HL}" height="{HB - HT}" rx="10" fill="#F4C27A" stroke="#A86A2C" stroke-width="8"/>'
            + "".join(f'<path d="M{HL + 10} {y} H{HR - 10}" stroke="#E0A85E" stroke-width="5"/>' for y in range(1010, HB, 70))
            + f'<path d="M{HL - 50} {HT + 15} L{(HL + HR) / 2} {HT - 200} L{HR + 50} {HT + 15} Z" fill="#E05A47" stroke="#A83A2C" stroke-width="8" stroke-linejoin="round"/>'
            + f'<path d="M{HL - 10} {HT - 20} L{(HL + HR) / 2} {HT - 180}" stroke="#fff" stroke-width="6" opacity="0.3"/>')
    # round window
    out += (f'<defs><clipPath id="wclip"><circle cx="{WX}" cy="{WY}" r="{WR}"/></clipPath>'
            f'<clipPath id="dclip"><rect x="{DX}" y="{DT}" width="{DW}" height="{HB - DT}"/></clipPath></defs>'
            f'<circle cx="{WX}" cy="{WY}" r="{WR}" fill="#FCE9C4"/><g clip-path="url(#wclip)">{window}</g>'
            f'<circle cx="{WX}" cy="{WY}" r="{WR}" fill="none" stroke="#A86A2C" stroke-width="10"/>'
            f'<path d="M{WX - WR} {WY} H{WX + WR}" stroke="#A86A2C" stroke-width="5" opacity="{0.3 if window else 0.9}"/>')
    if o > 0.01:
        out += (f'<rect x="{DX}" y="{DT}" width="{DW}" height="{HB - DT}" fill="#FBE3B8"/>'
                f'<rect x="{DX}" y="{HB - 60}" width="{DW}" height="60" fill="#D9A066"/>'
                f'<g clip-path="url(#dclip)">{inside}</g>')
    out += f'<rect x="{DX - 8}" y="{DT - 8}" width="{DW + 16}" height="{HB - DT + 8}" fill="none" stroke="#8A4318" stroke-width="8"/>'
    out += door_panel(DX, DT, DW, HB, o)
    return out + '</g>'
def present(x, y, s=1.0, wrapped=1.0, open_=0.0):
    """A gift box. wrapped 0..1 covers it in paper; open_ lifts the lid."""
    b = '<rect x="-60" y="-80" width="120" height="80" rx="6" fill="#C9A26B" stroke="#8A6A3B" stroke-width="5"/>'
    if wrapped > 0:
        b += (f'<rect x="-60" y="-80" width="{120 * wrapped:.0f}" height="80" rx="6" fill="#4FA3E0"/>'
              f'<rect x="{-60 + 50 * min(1, wrapped * 1.2):.0f}" y="-80" width="20" height="80" fill="#FF6FA8" opacity="{min(1, wrapped * 2):.2f}"/>')
    lid = -90 - 120 * open_
    b += (f'<g transform="rotate({-25 * open_:.1f} -60 {lid + 10:.0f})"><rect x="-68" y="{lid:.0f}" width="136" height="22" rx="6" fill="#3A86C8"/>'
          f'<path d="M0 {lid:.0f} q-40 -40 -10 -40 q10 0 10 40 q0 -40 10 -40 q30 0 -10 40" fill="#FF6FA8" stroke="#D9558E" stroke-width="3"/></g>')
    return g(x, y, s, b)
def banana_hat():
    """A crown of bananas, in monkey local coordinates."""
    return (banana(-46, -150, 0.55, -55) + banana(46, -150, 0.55, 55) + banana(-20, -172, 0.55, -20) + banana(20, -172, 0.55, 20)
            + '<path d="M-62 -140 Q0 -165 62 -140" stroke="#F2A93B" stroke-width="12" fill="none" stroke-linecap="round"/>')
def knock_fx(x, y, t, times, loud=False):
    """Rings (and a word) that pop out where a knock lands."""
    out = ""
    for tk in times:
        u = (t - tk) / (0.5 if loud else 0.4)
        if 0 <= u < 1:
            for k in range(2 if not loud else 3):
                r = (30 + 70 * u + 30 * k) * (1.6 if loud else 1)
                out += (f'<path d="M{x + r * 0.5:.0f} {y - r:.0f} A{r:.0f} {r:.0f} 0 0 1 {x + r * 0.5:.0f} {y + r:.0f}" stroke="#fff" '
                        f'stroke-width="{12 if loud else 7}" fill="none" stroke-linecap="round" opacity="{1 - u:.2f}"/>')
            if loud:
                out += burst(x + 200, y - 300, 0.7 + 0.5 * u)
                out += g(x + 200, y - 300, 0.8 + 0.4 * u, '<text y="22" font-family="sans-serif" font-weight="bold" font-size="80" fill="#E24D8A" stroke="#fff" stroke-width="6" paint-order="stroke" text-anchor="middle">BOOM!</text>', rot=-8)
            else:
                out += g(x + 70, y - 90 - 30 * u, 1.0, f'<text font-family="sans-serif" font-weight="bold" font-size="46" fill="#4E9A47" stroke="#fff" stroke-width="5" paint-order="stroke" text-anchor="middle" opacity="{1 - u:.2f}">tap</text>')
    return out
def hit(t, times, w=0.15):
    return max([0.0] + [1 - abs(t - tk) / w for tk in times if abs(t - tk) < w])
def knock_arm(t, times):
    """Monkey arms with the right hand knocking at the given times."""
    k = hit(t, times)
    return ((-95, 110), (105 + 45 * k, 10 - 10 * k))
def taps(start, n=3, gap=0.4): return [start + gap * i for i in range(n)]
def badge(x, y, num, label, pop=1.0):
    """A step-number badge with a short label."""
    if pop <= 0: return ""
    s = 0.6 + 0.4 * ease(pop) + 0.08 * math.sin(math.pi * clamp(pop * 1.2))
    fs = 62 if len(label) <= 6 else 48
    b = (f'<rect x="-250" y="-70" width="500" height="140" rx="70" fill="#fff" stroke="#F2A93B" stroke-width="10"/>'
         f'<circle cx="-180" cy="0" r="56" fill="#F2A93B"/>'
         f'<text x="-180" y="22" font-family="sans-serif" font-weight="bold" font-size="66" fill="#fff" text-anchor="middle">{num}</text>'
         f'<text x="40" y="{fs * 0.36:.0f}" font-family="sans-serif" font-weight="bold" font-size="{fs}" fill="#3A2414" text-anchor="middle">{label}</text>')
    return g(x, y, s, b)
def bubble_box(x, y, s, body):
    b = ('<rect x="-330" y="-190" width="660" height="380" rx="60" fill="#fff" stroke="#4E9A47" stroke-width="10"/>'
         '<path d="M-60 186 L-110 260 L10 186 Z" fill="#fff" stroke="#4E9A47" stroke-width="10" stroke-linejoin="round"/><rect x="-75" y="170" width="100" height="14" fill="#fff"/>' + body)
    return g(x, y, s, b)
def say(x, y, txt, size=58, col="#3A2414"):
    return f'<text x="{x}" y="{y}" font-family="sans-serif" font-weight="bold" font-size="{size}" fill="{col}" text-anchor="middle">{txt}</text>'
def mini_door(x, y, s=1.0, o=0.0):
    return g(x, y, s, door_panel(-60, -140, 120, 140, o) if o > 0 else
             '<rect x="-60" y="-140" width="120" height="280" rx="6" fill="#E07B39" stroke="#8A4318" stroke-width="7"/><circle cx="35" cy="10" r="11" fill="#FFD93B"/>')
def big_q(x, y, txt, s=1.0, col="#E24D8A", size=130):
    return g(x, y, s, f'<circle r="120" fill="#fff" stroke="{col}" stroke-width="14"/>'
                      f'<text y="{size * 0.35:.0f}" font-family="sans-serif" font-weight="bold" font-size="{size}" fill="{col}" text-anchor="middle">{txt}</text>')
def confetti(t, n=18, seed=0.0):
    out = ""
    cols = ["#FF6FA8", "#FFD93B", "#4FA3E0", "#86CF6E", "#F2A93B"]
    for k in range(n):
        ph = (t * 0.18 + k / n + seed) % 1
        x = 60 + 960 * ((k * 0.61 + seed) % 1) + 30 * math.sin(t * 2 + k)
        out += f'<rect x="{x:.0f}" y="{lerp(700, 1650, ph):.0f}" width="22" height="12" rx="3" fill="{cols[k % 5]}" transform="rotate({(t * 200 + k * 40) % 360:.0f} {x:.0f} {lerp(700, 1650, ph):.0f})"/>'
    return out
def mum(c, x, y=1330, s=1.3, arms=None, face="smile", flip=False, look=10, walk=None):
    sp = c.op("MUM")
    return monkey(x, y, s, arms or ("wave" if sp > 0 else "down"), face, flip=flip, look=look, bow=True, c=MUMC, op=sp, walk=walk, blink=c.blink(2))
# Bongo seen through the doorway / window, and Mo seen through the window
def bongo_in(c, face="smile", lift=0.3, x=650, look=0):
    return elephant(x, 1430, 0.62, face, flip=True, lift=lift, op=c.op("BONGO"), look=look, blink=c.blink(1))
def bongo_win(c, face="smile", t=0.0):
    return elephant(WX + 22, WY + 50 + bob(t, 3, 4), 0.55, face, flip=True, lift=0.25 + 0.15 * math.sin(t * 3), op=c.op("BONGO"), look=-4, blink=c.blink(1))
def mo_win(c, face="smile", t=0.0, jump=0.0):
    return monkey(WX, WY + 55 - jump + bob(t, 3, 3), 0.62, "down", face, op=c.op("MO"), look=6, blink=c.blink())
MOY, BY, TY = 1340, 1390, 1500   # feet on the ground in front of the hut

# ---- scenes ----
def s0(c):
    t = c.t
    kt = [1.0 + 2.0 * n + 0.35 * i for n in range(3) for i in range(3)]
    out = background("day", t)
    out += hut(t, 0.0, window=bongo_win(c, "grin" if hit(t, kt, 0.3) else "smile", t))
    out += monkey(370, MOY + bob(t, 3, 4), 1.2, knock_arm(t, kt), "grin", look=8, blink=c.blink())
    out += knock_fx(DX + 40, 1330, t, kt)
    out += tortoise(1000, TY, 0.58, flip=True, look=-6, blink=c.blink(2), headbob=bob(t, 3, 6))
    return out
def s1(c):
    t = c.t
    arrive = c.u(c.st(1), c.en(1))
    fling = c.u(c.st(2) + 0.3, c.st(2) + 0.7)
    mx = lerp(-180, 370, arrive)
    hop = abs(math.sin(t * 8)) * 50 if 0 < arrive < 1 else 0
    wrap_u = clamp(t / max(0.1, c.en(0))) * 0.7
    if fling < 0.05:
        win = bongo_win(c, "smile", t) + present(WX - 10, WY + 60, 0.4, wrap_u)
        out = background("day", t) + hut(t, 0.0, window=win)
    else:
        shock = t >= c.st(4)
        ins = bongo_in(c, "o" if shock and c.op("BONGO") == 0 else "smile", 0.9 if shock else 0.3, x=690) + present(605, 1555, 0.75, 0.7, 0)
        out = background("day", t) + hut(t, fling, inside=ins)
    arms = "up" if c.st(3) <= t < c.en(3) else ("offer" if c.st(2) <= t < c.st(3) else ("wide" if arrive >= 1 else "down"))
    out += monkey(mx, MOY - hop, 1.2, arms, "grin" if c.op("MO") == 0 else "smile", op=c.op("MO"), look=8, blink=c.blink(),
                  walk=t * 16 if 0 < arrive < 1 else None, rot=5 * math.sin(t * 6) if t >= c.st(3) else 0)
    if t < c.en(0):  # wrapping sparkles at the window
        out += "".join(f'<circle cx="{WX - 60 + 40 * k + 10 * math.sin(t * 5 + k):.0f}" cy="{WY - 80 - 15 * abs(math.sin(t * 4 + k)):.0f}" r="7" fill="#FFD93B"/>' for k in range(4))
    out += tortoise(1000, TY, 0.58, "o" if t >= c.st(4) else "smile", flip=True, look=-6, blink=c.blink(2), headbob=bob(t, 3, 6))
    return out
def s2(c):
    t = c.t
    shut = c.u(c.st(3), c.st(3) + 0.4)
    ti = c.u(0.0, c.en(0))
    if shut < 0.95:
        out = background("day", t) + hut(t, 1 - shut, inside=bongo_in(c, "smile", 0.3 + 0.2 * math.sin(t * 2), x=690) + present(605, 1555, 0.75, 0.7))
    else:
        out = background("day", t) + hut(t, 0.0, window=bongo_win(c, "grin" if t >= c.st(7) else "smile", t))
    joke = t >= c.st(3)
    arms = "wide" if c.st(2) <= t < c.en(2) else ("hug" if joke and t < c.st(7) else ("up" if t >= c.st(7) else "offer"))
    out += monkey(370, MOY - (abs(math.sin(t * 8)) * 30 if t >= c.st(7) else 0), 1.2, arms, "grin" if t >= c.st(7) else "smile", op=c.op("MO"),
                  look=8 if joke else 4, blink=c.blink(), rot=-6 * math.sin(t * 2) if c.st(0) <= t < c.en(0) else 0)
    if t >= c.st(7):
        out += burst(WX + 230, WY - 170, 0.35 + 0.05 * math.sin(t * 6), 10)
    out += tortoise(lerp(1200, 1000, ti), TY, 0.58, "smile", flip=True, look=-6, op=c.op("TILLY"), blink=c.blink(2),
                    walk=t * 8 if ti < 1 else None, headbob=bob(t, 3, 5))
    return out
def s3(c):
    t = c.t
    out = background("day", t)
    stage = 0 if t < c.st(1) else (1 if t < c.st(2) else (2 if t < c.st(3) else 3))
    pop = c.u(0.1, 0.6)
    if stage == 0:
        body = mini_door(-150, 20, 0.85) + say(130, 35, "Closed door", 60)
    elif stage == 1:
        kt = taps(c.st(1) + 0.3) + taps(c.st(1) + 2.0)
        body = mini_door(-150, 20, 0.85) + knock_fx(-140, 0, t, kt) + say(130, -10, "I'm here!", 56) + say(130, 70, "May I come in?", 46, "#4E9A47")
    elif stage == 2:
        body = mini_door(-150, 20, 0.85) + say(130, 10, "Just a minute!", 50, "#E24D8A")
    else:
        body = mini_door(-150, 20, 0.85, 0.15 + 0.05 * math.sin(t * 4)) + say(130, 30, "Hello!", 84, "#F2A93B")
    out += bubble_box(560, 650, 0.6 + 0.4 * pop + 0.03 * math.sin(t * 3), body)
    mo_q = t < c.en(0)
    out += monkey(250, MOY - (abs(math.sin(t * 8)) * 30 if stage == 3 else 0), 1.2, "hug" if mo_q else ("up" if stage == 3 else "down"),
                  "o" if 0 < stage < 3 else "grin", op=c.op("MO"), look=8, rot=6 * math.sin(t * 2) if mo_q else 0, blink=c.blink())
    out += tortoise(620, TY, 0.6, flip=True, look=-6, op=c.op("TILLY"), blink=c.blink(0.4), headbob=bob(t, 3, 6) - (10 if c.op("TILLY") > 0 else 0))
    out += elephant(930, BY, 0.75, "grin" if stage == 3 else "smile", flip=True, lift=0.3 + 0.3 * abs(math.sin(t * 2)), look=-8, blink=c.blink(1.2))
    return out
def s4(c):
    t = c.t
    walk_u = c.u(0.2, c.en(0))
    booms = [c.st(3) + 0.1 + 0.4 * i for i in range(3)]
    k = hit(t, booms, 0.2)
    shake = max([0.0] + [1 - (t - b) / 0.35 for b in booms if 0 <= t - b < 0.35])
    jump = 40 * shake
    out = background("day", t)
    out += badge(540, 250, 1, "STOP", c.u(0.1, 0.6)) + badge(540, 420, 2, "KNOCK", c.u(c.st(1), c.st(1) + 0.5))
    out += hut(t, 0.0, window=mo_win(c, "o" if c.st(3) <= t < c.en(4) else "smile", t, jump), shake=shake)
    bx = lerp(1250, 845, walk_u) - 25 * k
    trying = c.st(2) <= t < c.en(3)
    oops = c.st(4) <= t < c.en(4)
    out += elephant(bx, BY, 0.8, "o" if oops and c.op("BONGO") == 0 else "grin", flip=True,
                    lift=(0.55 + 0.15 * k) if trying else (0.2 + 0.1 * math.sin(t * 3)), op=c.op("BONGO"), look=-8, blink=c.blink(1.1),
                    walk=t * 10 if 0 < walk_u < 1 else None)
    out += knock_fx(DX + 200, 1310, t, booms, loud=True)
    if t >= c.st(5):  # soft raindrops
        for i in range(6):
            ph = (t * 0.9 + i / 6) % 1
            out += g(120 + 170 * i, lerp(600, 950, ph), 2.2, '<path d="M0 0 q-14 26 0 32 q14 -6 0 -32Z" fill="#5FB7E8"/>').replace('<g ', f'<g opacity="{math.sin(math.pi * ph):.2f}" ', 1)
    out += tortoise(150, TY, 0.6, look=8, op=c.op("TILLY"), blink=c.blink(0.4), headbob=bob(t, 3, 5))
    return out
def s5(c):
    t = c.t
    kt = taps(c.st(1) + 0.3)
    march = c.u(c.st(2) + 0.2, c.en(2))
    o = c.u(c.st(2) + 0.2, c.st(2) + 0.6)
    out = background("day", t)
    out += badge(540, 300, 3, "WAIT", c.u(0.1, 0.6))
    surprised = t >= c.st(2)
    ins = monkey(650, 1400, 0.8, "wide" if surprised else "down", "o" if surprised and t < c.st(4) else "smile", look=8, blink=c.blink())
    win = "" if o > 0 else mo_win(c, "smile", t)
    out += hut(t, o, inside=ins, window=win)
    k = hit(t, kt)
    bx = lerp(845, 760, march) - 12 * k
    happy = t >= c.st(4)
    out += elephant(bx, BY - (abs(math.sin(t * 7)) * 25 if happy else 0), 0.8, "grin" if happy else "smile", flip=True,
                    lift=(0.5 + 0.08 * k) if c.st(1) <= t < c.en(1) else (0.8 if happy else 0.25), op=c.op("BONGO"), look=-8,
                    blink=c.blink(1.1), walk=t * 12 if 0 < march < 1 else None)
    out += knock_fx(DX + 200, 1310, t, kt)
    out += tortoise(150, TY, 0.6, "o" if c.st(2) <= t < c.st(3) else "smile", look=8, op=c.op("TILLY"), blink=c.blink(0.4), headbob=bob(t, 3, 5))
    return out
def s6(c):
    t = c.t
    go = c.st(2)
    o = c.u(go, go + 0.4) - c.u(go + 1.9, go + 2.3)
    bwalk = c.u(go + 0.2, go + 1.6)
    inside_now = t >= go + 1.6
    kt = taps(c.st(3) + 0.3)
    wait = c.st(5) <= t
    out = background("day", t)
    if t < c.st(2):
        out += badge(540, 300, 4, "COME IN", c.u(0.1, 0.6))
        if t >= c.st(1): out += bubble_box(540, 620, 0.55 + 0.02 * math.sin(t * 4), mini_door(-160, 10, 0.8) + say(110, 30, "Just a minute!", 54, "#E24D8A"))
    ins = bongo_in(c, "smile", 0.3, x=lerp(660, 720, c.u(go + 1.6, go + 2.2))) if inside_now else ""
    win = bongo_win(c, "smile", t) if inside_now and o < 0.05 else ""
    out += hut(t, max(0.0, o), inside=ins, window=win)
    if not inside_now:
        out += elephant(lerp(900, 680, bwalk), BY, 0.8, "smile", flip=True, lift=0.25 + 0.15 * math.sin(t * 2), op=c.op("BONGO"), look=-8,
                        blink=c.blink(1.1), walk=t * 10 if 0 < bwalk < 1 else None)
    wig = 10 * math.sin(t * 9) if wait else 0
    out += monkey(lerp(300, 370, c.u(c.st(3) - 0.6, c.st(3))), MOY - (abs(math.sin(t * 5)) * 18 if wait else 0), 1.2,
                  knock_arm(t, kt) if c.st(3) <= t < c.st(4) else ("hug" if wait else "down"), "grin" if wait else "smile",
                  op=c.op("MO"), look=8, blink=c.blink(), rot=wig)
    out += knock_fx(DX + 40, 1330, t, kt)
    out += tortoise(130, TY, 0.55, look=8, op=c.op("TILLY"), blink=c.blink(0.4), headbob=bob(t, 3, 5))
    return out
# inside Bongo's hut for scene 7
def room(t):
    out = (f'<rect width="{W}" height="{H}" fill="#F6E3C0"/>'
           + "".join(f'<path d="M0 {y} H{W}" stroke="#EBCF9F" stroke-width="6"/>' for y in range(120, 1500, 110))
           + f'<rect y="1520" width="{W}" height="{H - 1520}" fill="#C98E4F"/><path d="M0 1520 H{W}" stroke="#9A6B2E" stroke-width="10"/>'
           + '<rect x="720" y="560" width="260" height="230" rx="20" fill="#9FDCFF" stroke="#A86A2C" stroke-width="12"/><path d="M850 560 V790 M720 675 H980" stroke="#A86A2C" stroke-width="8"/>'
           + f'<circle cx="{900 + 6 * math.sin(t):.0f}" cy="620" r="30" fill="#FFE066"/>')
    # a lamp and a little rug
    out += '<ellipse cx="620" cy="1580" rx="300" ry="40" fill="#E05A47" opacity="0.6"/>'
    out += '<rect x="230" y="560" width="300" height="230" rx="12" fill="#FFF5D6" stroke="#A86A2C" stroke-width="14"/>' + banana(380, 680, 1.3, -10 + 5 * math.sin(t * 1.5))
    out += '<path d="M540 0 V300" stroke="#7A4E26" stroke-width="6"/><path d="M470 300 H610 L580 230 H500 Z" fill="#FFD93B" stroke="#C9A21A" stroke-width="5"/>'
    out += f'<ellipse cx="540" cy="330" rx="60" ry="20" fill="#FFE066" opacity="{0.3 + 0.1 * math.sin(t * 3):.2f}"/>'
    return out
def s7(c):
    t = c.t
    dx0, dtop, dw, dbot = 60, 1000, 260, 1540
    moin = c.u(0.2, c.st(1))
    o_mo = c.u(0.1, 0.5) - c.u(c.st(1) + 0.3, c.st(1) + 0.8)
    o_mum = c.u(c.en(6), c.en(6) + 0.4)
    o = max(o_mo, o_mum)
    hat_u = c.u(c.st(2) + 0.6, c.st(2) + 1.6)
    out = room(t)
    out += f'<rect x="{dx0}" y="{dtop}" width="{dw}" height="{dbot - dtop}" fill="#9FDCFF"/><rect x="{dx0}" y="{dbot - 80}" width="{dw}" height="80" fill="#86CF6E"/>'
    if o_mum > 0:
        out += mum(c, lerp(-60, 190, c.u(c.en(6) + 0.2, c.st(7) + 0.4)), 1350, 1.2, walk=t * 10 if t < c.st(7) + 0.4 else None)
    out += door_panel(dx0, dtop, dw, dbot, o)
    kt = taps(c.st(4) + 0.4)
    out += knock_fx(dx0 + dw - 20, 1250, t, kt)
    # the table with the present
    out += '<rect x="560" y="1330" width="240" height="26" rx="10" fill="#9A6B2E"/><rect x="590" y="1350" width="20" height="170" fill="#7A4E26"/><rect x="750" y="1350" width="20" height="170" fill="#7A4E26"/>'
    out += present(680, 1330, 0.9, 1.0, c.u(c.st(2), c.st(2) + 0.5))
    mx = lerp(150, 420, moin) + 110 * c.u(c.st(6), c.en(6))
    hop = abs(math.sin(t * 7)) * 40 if c.st(3) <= t < c.en(3) else 0
    hat = ""
    if hat_u > 0:
        if hat_u < 1:  # hat flies from the box onto Mo's head
            hx, hy = lerp(680, mx, hat_u), lerp(1220, 1340 - 1.2 * 160, hat_u) - 200 * math.sin(math.pi * hat_u)
            out_hat = g(hx, hy, 1.2, banana_hat(), rot=360 * hat_u)
        else:
            out_hat = ""; hat = banana_hat()
    else:
        out_hat = ""
    turn = c.st(4) <= t < c.en(6)
    out += monkey(mx, 1340 - hop, 1.2, "wave" if c.st(1) <= t < c.en(1) else ("up" if hop else ("wave" if c.st(6) <= t < c.en(6) else "down")),
                  "grin" if t >= c.st(3) else "smile", op=c.op("MO"), look=-8 if turn else 8, blink=c.blink(),
                  walk=t * 14 if 0 < moin < 1 else None, extra=hat)
    out += out_hat
    out += elephant(900, 1390 - (abs(math.sin(t * 6)) * 20 if c.st(2) <= t < c.en(3) else 0), 0.8, "grin", flip=True,
                    lift=0.3 + 0.4 * abs(math.sin(t * 3)), op=c.op("BONGO"), look=-10, blink=c.blink(1.2))
    return out
def s8(c):
    t = c.t
    ans = t >= c.st(2)
    out = background("day", t)
    if not ans:
        out += big_q(540, 520, "?", 1.0 + 0.1 * math.sin(t * 6))
        if c.st(1) <= t: out += "".join(f'<circle cx="{420 + 120 * k}" cy="760" r="{14 + 8 * abs(math.sin(t * 4 + k)):.0f}" fill="#fff"/>' for k in range(3))
    else:
        pop = c.u(c.st(2), c.st(2) + 0.4)
        out += badge(540, 330, 3, "WAIT", pop) + bubble_box(540, 680, 0.85 * pop, mini_door(-160, 10, 0.8) + say(110, 30, "Come in!", 76, "#4E9A47"))
        out += confetti(t, 14, 0.3)
    think = c.st(1) <= t < c.st(2)
    out += monkey(540, 1300 - (abs(math.sin(t * 8)) * 30 if ans else 0), 1.25, "up" if ans else ("hug" if think else "wave"), "grin", op=c.op("MO"),
                  look=6 * math.sin(t * 2), rot=8 * math.sin(t * 3) if think else 0, blink=c.blink(), extra=banana_hat())
    out += tortoise(150, TY + 40, 0.6, look=8, blink=c.blink(0.4), headbob=bob(t, 3, 6))
    out += elephant(890, BY + 30 - (abs(math.sin(t * 7)) * 30 if ans else 0), 0.8, "grin" if ans else "o", flip=True, lift=0.3 + (0.5 if ans else 0.1), look=-8, blink=c.blink(1))
    return out
def s9(c):
    t = c.t; j = abs(math.sin(t * 4)) * 25
    wave = ((-95, 110), (130 + 30 * math.sin(t * 8), -100))
    return background("day", t) + confetti(t, 16) + \
        tortoise(150, 1660, 0.7, look=6, blink=c.blink(), headbob=bob(t, 4, 6)) + \
        monkey(470, 1250 - j, 1.2, wave, "grin", blink=c.blink(0.7), extra=banana_hat()) + \
        elephant(860, 1420 - j * 0.7, 0.9, "grin", flip=True, lift=0.6 + 0.4 * math.sin(t * 3), blink=c.blink(1.5))
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9]
