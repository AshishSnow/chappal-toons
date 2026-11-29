"""'STAYING UP TILL MIDNIGHT'. Original, general-audience comedy short, 22s (New Year's Eve).
Hook:   cosy New Year's Eve living-room medium shot (HAPPY NEW YEAR bunting, balloons, TV showing 11:58, wall clock,
        snowy night window, sleeping dog): the kid on the sofa in a party hat PROPPING HIS EYES OPEN with his fingers,
        head wobbling -> "I'M... AWAKE!!" + caption 'STAYING UP TILL MIDNIGHT:', Dad next to him with a party horn.
Beat 1: "8 PM:" kid bouncing on the sofa *BOING! BOING!* "I'm NOT even TIRED!" -> "10 PM:" mega *YAAAWN!* -> "...not TIRED."
Beat 2: Dutch-tilt trick montage: TRICK #1: JUMPING JACKS. -> *FLOMP!* asleep on the rug *snore~* /
        TRICK #2: SNACK POWER. *crunch crunch* -> face-first into the popcorn *snore~* /
        TRICK #3: EYES OPEN. snoring with his eyes held open -> Dad waves "...is he ASLEEP?!"
Close-up (the one face shot): eyelids sliding shut "Must... stay..." "...AWAKE..." *snore*
Twist:  TV countdown 5..4..3..2..1 -> eyes SNAP open -> *BOOM!* fireworks + confetti -> "HAPPY NEW YEAR!!" "I DID IT!!"
        -> pan: Dad fast asleep with the party horn in his mouth, *SNOOORE* -> PLOT TWIST: DAD FELL ASLEEP.
        -> kid *TOOOOT!* in his ear -> Dad jolts up propping HIS eyes open "I'M... AWAKE!!" -> hook loop."""
from eng3 import *
import doodle, sys, subprocess, random
from doodle import INK, fl, ink, draw, draw_hip
from scenes6 import pop, sparkle, shake_at
from scenes32 import label, rect_r, face, rays, lids, zzz, yawn_mouth
from scenes48 import label2
from scenes58 import sweat, twitch
from scenes65 import dog
from scenes117 import party_hat, balloon, stars
from scenes118 import popcorn
import scenes13
from scenes13 import card as _card13


_F = [0.0]


def cam(ctx, cx, cy, z, rot=0, shake=0, f=0, sx=W / 2, sy=H / 2):
    """smooth camera: gentle handheld float + sine-based shake (no per-frame random jitter)"""
    t = _F[0]
    dx = 5 * math.sin(t * 0.045) + shake * 0.55 * (math.sin(t * 2.3) + math.sin(t * 3.9 + 1.3))
    dy = 4 * math.sin(t * 0.06 + 2) + shake * 0.55 * (math.sin(t * 2.9 + 0.7) + math.sin(t * 4.3))
    rr = rot + 0.25 * math.sin(t * 0.035)
    ctx.translate(sx + dx, sy + dy); ctx.rotate(math.radians(rr)); ctx.scale(z, z); ctx.translate(-cx, -cy)


def eio(t):
    return 0.5 - 0.5 * math.cos(math.pi * clamp(t))


RED = hx('ff3b5c'); PINK = hx('ff5fa8'); ORANGE = hx('ff8a1f'); PURPLE = hx('8a3cff'); GREEN = hx('22b45a')
BLUE = hx('1f8bff'); YEL = hx('fff27a'); GOLD = hx('ffc93c'); WHITE = (1, 1, 1); CYAN = hx('7fe3ff'); MINT = hx('3fd6a0')
SILVER = hx('d8dcf0')
DAD = dict(doodle.DAD, shirt=hx('3a5ad8'), pants=hx('3d4a6e'), shoes=hx('ffffff'))
KID = dict(doodle.BOY, hood=False, shades=False, shirt=hx('ff3b5c'), pants=hx('22b45a'), shoes=hx('ffc93c'))
N = 660
FLOOR, GND = 1560, 1595
SEAT = 1400
KD, KK = 1.05, 0.86
SX0, SX1 = 560, 1230          # sofa
DADX, KIDX = 770, 1040
TVX0, TVX1, TVY0, TVY1 = 1280, 1490, 1210, 1370
CLX, CLY, CLR = 1385, 1045, 70
WX0, WX1, WY0, WY1 = 1560, 1790, 800, 1160   # window (far right)
DOGX = 400

CAPS = {'p1': [[("STAYING UP", OUT)], [("TILL ", OUT), ("MIDNIGHT:", PURPLE)]],
        'p2': [[("PLOT TWIST:", RED)], [("DAD FELL ", OUT), ("ASLEEP.", BLUE)]]}
scenes13.CAPS = CAPS
card = _card13


# ------------------------------------------------------------------ props
def firework(ctx, x, y, r, col, t, n=14):
    if t <= 0 or t >= 1:
        return
    rr = r * eout(t); a = 1 - t ** 2
    for k in range(n):
        ang = k * 2 * math.pi / n
        x0, y0 = x + math.cos(ang) * rr * 0.45, y + math.sin(ang) * rr * 0.45
        x1, y1 = x + math.cos(ang) * rr, y + math.sin(ang) * rr + 30 * t * t
        ctx.move_to(x0, y0); ctx.line_to(x1, y1)
        setc(ctx, col + (a,)); ctx.set_line_width(7); ctx.stroke()
        ellipse(ctx, x1, y1, 7, 7); setc(ctx, light(col, 0.5) + (a,)); ctx.fill()
    ellipse(ctx, x, y, 12 * (1 - t) + 2, 12 * (1 - t) + 2); setc(ctx, (1, 1, 1, a)); ctx.fill()


def horn(ctx, x, y, ext, ang=0.0, s=1.0, col=PINK):
    """party blower: mouthpiece at (x, y) pointing along ang; ext 0 = curled, 1 = fully out"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    rect_r(ctx, -6, -9, 34, 18, 6); fl(ctx, GOLD, 3)
    L = 40 + 190 * ext
    rect_r(ctx, 26, -14, L, 28, 10); fl(ctx, col, 4)
    for k in range(int(L // 26)):
        ctx.rectangle(34 + k * 26, -14, 10, 28); setc(ctx, (1, 1, 1, 0.7)); ctx.fill()
    if ext < 0.95:   # the rest stays curled up at the tip
        r = 30 * (1 - ext) + 10
        ctx.new_path(); ctx.arc(26 + L, -r + 14, r, math.pi * 0.5, math.pi * 2.3); ink(ctx, 22); ctx.stroke()
        ctx.new_path(); ctx.arc(26 + L, -r + 14, r, math.pi * 0.5, math.pi * 2.3); setc(ctx, col); ctx.set_line_width(14); ctx.stroke()
    else:
        poly(ctx, [(26 + L, -18), (26 + L + 30, 0), (26 + L, 18)]); fl(ctx, GOLD, 3)
    ctx.restore()


def bowl(ctx, x, y, s=1.0, n=8, seed=0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for k in range(n):
        popcorn(ctx, -50 + k * 14, -34 - 10 * math.sin(k * 1.7), 1.2, k + seed)
    ctx.new_path(); ctx.move_to(-70, -30); ctx.curve_to(-62, 40, 62, 40, 70, -30); ctx.close_path(); fl(ctx, CYAN, 5)
    for k in range(3):
        sparkle(ctx, -36 + k * 36, 0, 8, WHITE)
    ctx.restore()


def confetti(ctx, lf0, x0, x1, y0, n=50, seed=3, sp=1.0):
    rnd = random.Random(seed)
    for k in range(n):
        x = rnd.uniform(x0, x1) + 30 * math.sin(lf0 * 0.15 + k)
        y = y0 + ((rnd.uniform(0, 1400) + lf0 * 14 * sp * rnd.uniform(0.7, 1.3)) % 1400)
        ctx.save(); ctx.translate(x, y); ctx.rotate(rnd.uniform(0, 6) + lf0 * 0.2 * rnd.uniform(-1, 1))
        ctx.rectangle(-10, -5, 20, 10); setc(ctx, (PINK, GOLD, MINT, CYAN, ORANGE, PURPLE)[k % 6]); ctx.fill(); ctx.restore()


def body_lids(ctx, ch, d, p, f_, droop):
    a = math.radians(p['rot'] + p['torso'] + p.get('head', 0)) * f_
    lids(ctx, ch, d['head'][0], d['head'][1], d['R'], droop, f_, a)


def eye_props(ctx, ch, d, p, f_, lf, wob=0.0):
    """fingers holding the eyes open: little hands at the temples with fingers on the lids"""
    R = d['R']; hx_, hy_ = d['head']
    a = math.radians(p['rot'] + p['torso'] + p.get('head', 0)) * f_
    ca, sa = math.cos(-a), math.sin(-a)
    starts = [((px - hx_) * ca - (py - hy_) * sa, (px - hx_) * sa + (py - hy_) * ca) for px, py in (d['front'], d['back'])]
    ctx.save(); ctx.translate(hx_, hy_); ctx.rotate(a)
    for ex, sx in ((-0.2 * R * f_, -1), (0.42 * R * f_, 1)):
        side = sx * f_ if f_ < 0 else sx
        hxp = ex + side * 0.42 * R
        hyp = -0.05 * R
        st = min(starts, key=lambda q: (q[0] - hxp) ** 2)
        ctx.new_path(); ctx.move_to(*st); ctx.line_to(hxp + side * 0.05 * R, hyp + 0.35 * R)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ink(ctx, R * 0.3 + 8); ctx.stroke_preserve(); setc(ctx, ch['skin']); ctx.set_line_width(R * 0.3); ctx.stroke()
        # stretched lid lines
        ctx.new_path(); ctx.arc(ex, 0.06 * R, 0.2 * R, math.pi * 1.15, math.pi * 1.85); ink(ctx, R * 0.03); ctx.stroke()
        # finger pulling the brow up
        ctx.new_path(); ctx.move_to(hxp, hyp + 0.15 * R); ctx.curve_to(hxp - side * 0.1 * R, -0.25 * R, ex + side * 0.05 * R, -0.3 * R, ex, -0.2 * R)
        ink(ctx, R * 0.16 + 6); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke_preserve()
        setc(ctx, ch['skin']); ctx.set_line_width(R * 0.16); ctx.stroke()
        ellipse(ctx, hxp, hyp + 0.25 * R, 0.2 * R, 0.18 * R); fl(ctx, ch['skin'], R * 0.03)
    ctx.restore()


# ------------------------------------------------------------------ set: New Year's Eve living room
def room(ctx, lf, tv='11:58', hh=11, mm=58, boom=-1.0, dog_on=True):
    wall = hx('6a5ad8')
    ctx.rectangle(-3000, -3000, 9000, 9000); setc(ctx, wall); ctx.fill()
    rnd = random.Random(119)
    for k in range(90):   # little gold star wallpaper
        x, y = rnd.uniform(-300, 2400), rnd.uniform(300, 1520)
        tw = 0.75 + 0.25 * math.sin(lf * 0.18 + k * 1.7)
        sparkle(ctx, x, y, (10 if k % 3 else 14) * tw, light(wall, 0.2) if k % 4 else hx('ffd96a'))
    # fireworks light flash
    if boom >= 0 and boom < 0.4:
        ctx.rectangle(-3000, -3000, 9000, 9000); setc(ctx, (1, 0.9, 0.6, 0.35 * (1 - boom / 0.4))); ctx.fill()
    # floor + skirting
    ctx.rectangle(-3000, FLOOR, 9000, 3000); setc(ctx, hx('c98f5e')); ctx.fill()
    for k in range(-30, 60):
        ctx.move_to(k * 110, FLOOR); ctx.line_to(k * 110 - 300, FLOOR + 900)
    setc(ctx, hx('b47c4c')); ctx.set_line_width(4); ctx.stroke()
    rect_r(ctx, -3000, FLOOR - 22, 9000, 24, 4); fl(ctx, WHITE, 4)
    # window (far right): snowy night, moon, rooftops, fireworks
    rect_r(ctx, WX0 - 18, WY0 - 18, WX1 - WX0 + 36, WY1 - WY0 + 36, 12); fl(ctx, WHITE, 6)
    ctx.save(); ctx.rectangle(WX0, WY0, WX1 - WX0, WY1 - WY0); ctx.clip()
    ctx.set_source(vgrad(ctx, 0, WY0, 0, WY1, [(0, hx('141a4a')), (1, hx('3a3a8a'))])); ctx.paint()
    ellipse(ctx, WX0 + 60, WY0 + 70, 34, 34); setc(ctx, hx('fff6c8')); ctx.fill()
    ellipse(ctx, WX0 + 74, WY0 + 62, 30, 30); setc(ctx, hx('141a4a')); ctx.fill()
    for k in range(10):
        sparkle(ctx, WX0 + 20 + (k * 53) % 230, WY0 + 30 + (k * 37) % 180, 5 + (k % 3) * 2, hx('fff6c8'))
    if boom >= 0:
        for j, (fx, fy, c, d0) in enumerate(((WX0 + 120, WY0 + 120, PINK, 0.0), (WX0 + 60, WY0 + 200, GOLD, 0.12),
                                             (WX0 + 190, WY0 + 70, CYAN, 0.22), (WX0 + 150, WY0 + 210, MINT, 0.4))):
            firework(ctx, fx, fy, 90, c, ((boom - d0) * 1.6) % 1.2 if boom > d0 else 0)
    poly(ctx, [(WX0, WY1), (WX0, WY1 - 70), (WX0 + 60, WY1 - 120), (WX0 + 120, WY1 - 70), (WX0 + 180, WY1 - 110), (WX1, WY1 - 60), (WX1, WY1)])
    setc(ctx, hx('252a60')); ctx.fill()
    for k in range(5):
        ctx.rectangle(WX0 + 30 + k * 42, WY1 - 50 - (k % 2) * 30, 16, 20); setc(ctx, GOLD); ctx.fill()
    ctx.restore()
    ctx.move_to((WX0 + WX1) / 2, WY0); ctx.line_to((WX0 + WX1) / 2, WY1); ctx.move_to(WX0, (WY0 + WY1) / 2); ctx.line_to(WX1, (WY0 + WY1) / 2)
    ink(ctx, 5); ctx.stroke()
    for k in range(9):   # snow on the sill
        ellipse(ctx, WX0 + 10 + k * 28, WY1 + 4, 18, 10); fl(ctx, WHITE, 2.5)
    # HAPPY NEW YEAR bunting
    word = "HAPPY NEW YEAR!"
    x0, x1, y0 = 380, 1700, 700
    ctx.move_to(x0, y0); ctx.curve_to(x0 + 400, y0 + 90, x1 - 400, y0 + 90, x1, y0); ink(ctx, 3); ctx.stroke()
    n = len(word)
    for k, ch in enumerate(word):
        if ch == ' ':
            continue
        u = (k + 0.5) / n
        x = lerp(x0, x1, u); y = y0 + 270 * u * (1 - u)
        ctx.save(); ctx.translate(x, y); ctx.rotate(0.06 * math.sin(lf * 0.1 + k))
        poly(ctx, [(-30, 0), (30, 0), (0, 80)]); fl(ctx, (GOLD, PINK, MINT, CYAN, ORANGE)[k % 5], 3)
        text(ctx, ch, 0, 40, 34, WHITE, ow=0, shadow=False)
        ctx.restore()
    # wall clock (above the TV)
    ellipse(ctx, CLX, CLY, CLR + 10, CLR + 10); fl(ctx, GOLD, 5)
    ellipse(ctx, CLX, CLY, CLR, CLR); fl(ctx, WHITE, 4)
    for k in range(12):
        a = k * math.pi / 6
        ctx.move_to(CLX + math.cos(a) * CLR * 0.78, CLY + math.sin(a) * CLR * 0.78); ctx.line_to(CLX + math.cos(a) * CLR * 0.9, CLY + math.sin(a) * CLR * 0.9)
    ink(ctx, 4); ctx.stroke()
    am = math.radians(mm * 6 - 90); ah = math.radians((hh % 12 + mm / 60) * 30 - 90)
    ctx.move_to(CLX, CLY); ctx.line_to(CLX + math.cos(ah) * CLR * 0.5, CLY + math.sin(ah) * CLR * 0.5); ink(ctx, 9); ctx.stroke()
    ctx.move_to(CLX, CLY); ctx.line_to(CLX + math.cos(am) * CLR * 0.76, CLY + math.sin(am) * CLR * 0.76); ink(ctx, 6); ctx.stroke()
    ellipse(ctx, CLX, CLY, 7, 7); setc(ctx, RED); ctx.fill()
    # TV on a cabinet
    rect_r(ctx, TVX0 - 20, FLOOR - 160, TVX1 - TVX0 + 40, 160, 14); fl(ctx, hx('c98a52'), 5)
    for xx in (TVX0 + 10, (TVX0 + TVX1) / 2 + 10):
        rect_r(ctx, xx, FLOOR - 140, (TVX1 - TVX0) / 2 - 30, 100, 10); fl(ctx, hx('dca066'), 3)
        ellipse(ctx, xx + (TVX1 - TVX0) / 4 - 15, FLOOR - 90, 6, 6); fl(ctx, GOLD, 2)
    rect_r(ctx, (TVX0 + TVX1) / 2 - 16, TVY1, 32, FLOOR - 160 - TVY1, 4); fl(ctx, hx('3a3a4a'), 3)
    rect_r(ctx, TVX0, TVY0, TVX1 - TVX0, TVY1 - TVY0, 14); fl(ctx, hx('2a2a3a'), 5)
    ctx.save(); rect_r(ctx, TVX0 + 12, TVY0 + 12, TVX1 - TVX0 - 24, TVY1 - TVY0 - 24, 8); ctx.clip()
    ctx.set_source(vgrad(ctx, 0, TVY0, 0, TVY1, [(0, hx('2b1d6a')), (1, hx('7a3cc8'))])); ctx.paint()
    for k in range(8):
        sparkle(ctx, TVX0 + 20 + k * 26, TVY0 + 26 + (k % 3) * 10, 6, GOLD)
    cx_, cy_ = (TVX0 + TVX1) / 2, (TVY0 + TVY1) / 2 + 12
    if tv:
        big = len(tv) <= 2
        text(ctx, tv, cx_, cy_ + (6 if big else 0), 96 if big else (54 if len(tv) <= 5 else 30), GOLD if big else WHITE, ow=6, shadow=False)
    ctx.restore()
    # balloons + plant (left) and a little lamp
    for k, (x, y, c, r) in enumerate(((330, 1030, GOLD, 52), (420, 980, PURPLE, 50), (380, 1120, SILVER, 48), (470, 1090, PINK, 46))):
        balloon(ctx, x, y, c, r, 400, 1440, lf, k)
    rect_r(ctx, 1840, 1440, 110, 120, 16); fl(ctx, hx('ff8a5c'), 5)
    for a in (-0.9, -0.4, 0.1, 0.6, 1.0):
        ellipse(ctx, 1895 + 80 * math.sin(a), 1390 - 60 * math.cos(a), 22, 54, a); fl(ctx, GREEN, 3)
    # rug + dog bed + dog
    ellipse(ctx, 900, FLOOR + 110, 520, 70); fl(ctx, hx('ffb3cf'), 5)
    ellipse(ctx, 900, FLOOR + 110, 420, 48); setc(ctx, hx('ffd6e6')); ctx.fill()
    ellipse(ctx, DOGX, FLOOR + 40, 120, 32); fl(ctx, hx('3fd6a0'), 5)
    ellipse(ctx, DOGX, FLOOR + 30, 88, 18); setc(ctx, hx('a8f0d6')); ctx.fill()
    if dog_on:
        dog(ctx, DOGX, FLOOR + 50, 0.42, 1, lf, sleep=True)
        party_hat(ctx, DOGX + 0.42 * 150, FLOOR + 50 - 0.42 * 230, 0.42 * 80 * 1.2, MINT, 0.5)
        zzz(ctx, DOGX + 90, FLOOR - 70, lf, 0.6)


def sofa_back(ctx):
    rect_r(ctx, SX0, 1170, SX1 - SX0, 260, 46); fl(ctx, hx('ff8a5c'), 6)
    for k in range(5):   # tufted buttons
        ellipse(ctx, SX0 + 90 + k * (SX1 - SX0 - 180) / 4, 1250, 7, 7); setc(ctx, dark(hx('ff8a5c'), 0.8)); ctx.fill()


def sofa_front(ctx, cush=True):
    if cush:
        for k, (c, x) in enumerate(((GOLD, SX0 + 50), (MINT, SX1 - 160))):
            rect_r(ctx, x, 1220 + k * 8, 110, 100, 28); fl(ctx, c, 5)
            sparkle(ctx, x + 55, 1270 + k * 8, 14, WHITE)
    rect_r(ctx, SX0 + 20, SEAT, SX1 - SX0 - 40, 100, 26); fl(ctx, hx('ffa77f'), 5)
    for xx in (SX0 - 30, SX1 - 50):
        rect_r(ctx, xx, 1300, 80, 230, 30); fl(ctx, hx('f2734a'), 5)
    for xx in (SX0 + 10, SX1 - 30):
        rect_r(ctx, xx, 1525, 20, 40, 6); fl(ctx, hx('8a5a3a'), 3)


# ------------------------------------------------------------------ people
SIT = dict(lhip=85, lkn=-88, rhip=80, rkn=-84)


def sit(ctx, ch, x, k, f_=1, sink=0.0, **kw):
    p = P(**dict(SIT, **kw))
    b = math.sin(_F[0] * 0.16 + x * 0.01)
    p['torso'] += 1.6 * b; p['head'] = p.get('head', 0) + 1.8 * math.sin(_F[0] * 0.12 + x * 0.02)
    sink += 2.5 * b
    d = draw_hip(ctx, x, SEAT + 6 + sink, k, f_, ch, p)
    return d, p


def stand(ctx, ch, x, k, p, f_=1, g=GND):
    return draw(ctx, x, g - 186 * k, k, f_, ch, p)


def hat(ctx, d, p, f_, col=GOLD, extra=0.0):
    a = math.radians(p['rot'] + p['torso'] + p.get('head', 0)) * f_
    party_hat(ctx, d['head'][0], d['head'][1], d['R'], col, a - 0.08 * f_ + extra)


def kid_prop(ctx, lf, x=KIDX, jig=None):
    """the hook pose: sitting, fingers propping the eyes open, head wobbling"""
    j = 6 * math.sin(lf * 0.5) if jig is None else jig
    d, p = sit(ctx, KID, x, KK, -1, eye='shock', mouth='wavy', lsh=150, lel=30, rsh=150, rel=30, torso=-3, head=j, rot=0)
    eye_props(ctx, KID, d, p, -1, lf)
    hat(ctx, d, p, -1, PINK)
    sweat(ctx, d['head'][0] - d['R'] * 1.1, d['head'][1] - d['R'] * 0.3, lf, 0.8)
    return d


def dad_sit(ctx, lf, eye='happy', mouth='grin', blow=0.0, asleep=False, x=DADX):
    if asleep:
        bob = 3 * math.sin(lf * 0.25)
        d, p = sit(ctx, DAD, x, KD, 1, eye='closed', mouth='open', lsh=10, lel=-20, rsh=-10, rel=-30, torso=-12, head=-18 + bob, sink=10)
        hat(ctx, d, p, 1, CYAN, -0.5)
        mx, my = d['head'][0] + d['R'] * 0.2, d['head'][1] + d['R'] * 0.5
        horn(ctx, mx, my, 0.5 + 0.5 * math.sin(lf * 0.25) ** 2, 0.5, 1.2, MINT)
        zzz(ctx, d['head'][0] - 40, d['head'][1] - d['R'] * 1.4, lf, 1.0)
        return d
    d, p = sit(ctx, DAD, x, KD, 1, eye=eye, mouth=mouth, lsh=20, lel=-40, rsh=70, rel=-90, torso=4, head=4)
    hat(ctx, d, p, 1, CYAN)
    horn(ctx, d['front'][0], d['front'][1] - 10, blow, -1.3, 0.8, MINT)
    return d


def zline(ctx, x0, y0, s=1.0):
    """snore bubble"""
    ellipse(ctx, x0, y0, 26 * s, 26 * s); setc(ctx, (0.8, 0.92, 1, 0.75)); ctx.fill_preserve(); ink(ctx, 3); ctx.stroke()
    ellipse(ctx, x0 - 8 * s, y0 - 8 * s, 7 * s, 7 * s); setc(ctx, (1, 1, 1, 0.9)); ctx.fill()


# ------------------------------------------------------------------ shot 1: hook
def hook_scene(ctx, lf):
    room(ctx, lf, '11:58', 11, 58)
    sofa_back(ctx)
    sofa_front(ctx)
    dad_sit(ctx, lf, 'happy', 'grin', 0.15)
    kid_prop(ctx, lf)


def s1(ctx, f, lf=None):
    lf = f if lf is None else lf
    z = 1.25 + 0.03 * eio(pop(lf, 0, 54))
    ctx.save(); cam(ctx, 1030, 1235, z, 0, shake_at(lf, [0], 6, 8), f)
    hook_scene(ctx, lf)
    ctx.restore()
    card(ctx, 'p1', f, -6 if lf == f else f - lf - 6)
    t = 1 if lf == f else pop(lf, 0, 3)
    label2(ctx, "\"I'M...", "AWAKE!!\"", WHITE, t, 130, col2=GOLD, y=1440)


# ------------------------------------------------------------------ shot 2: 8 PM bounce -> 10 PM yawn
def s2(ctx, f):
    il = f - 60   # 0..100
    late = il >= 50
    z = 1.25 + (0.08 * eio((il - 50) / 50) if late else 0.0)
    ctx.save(); cam(ctx, 980, 1215, z, 0, shake_at(il, [8, 22, 36], 6, 10) if not late else 0, f)
    room(ctx, il, '10:00 PM' if late else '8:00 PM', 10 if late else 8, 0)
    sofa_back(ctx)
    sofa_front(ctx)
    dad_sit(ctx, il, 'happy' if not late else 'smug', 'grin' if not late else 'smile')
    if not late:
        hop = 150 * abs(math.sin(il * math.pi / 14))
        j = 14 * math.sin(il * 0.45)
        d = stand(ctx, KID, KIDX, KK, P(eye='happy', mouth='scream', lsh=160 + j, lel=10, rsh=160 - j, rel=-10, head=-4,
                                         lhip=-10, lkn=20 if hop > 40 else -4, rhip=10, rkn=-20 if hop > 40 else -4), -1, SEAT + 20 - hop)
        hat(ctx, d, P(head=-4), -1, PINK)
        sparkle(ctx, d['head'][0] + 160, d['head'][1] - 40, 18 + 6 * math.sin(il), YEL)
        sparkle(ctx, d['head'][0] - 170, d['head'][1] + 30, 14, YEL)
    else:
        c = il - 50
        if c < 26:
            g = eio(pop(c, 2, 12)) * (1 - pop(c, 22, 26))
            d, p = sit(ctx, KID, KIDX, KK, -1, eye='closed', mouth='flat', lsh=170, lel=10, rsh=160, rel=-20, torso=-6, head=-10)
            ctx.save(); hdx, hdy = d['head']; R = d['R']
            yawn_mouth(ctx, hdx - 0.04 * R, hdy, R, g)
            ctx.restore()
            hat(ctx, d, p, -1, PINK)
        else:
            nod = 10 * eio(pop(c, 30, 44))
            d, p = sit(ctx, KID, KIDX, KK, -1, eye='closed', mouth='flat', lsh=20, lel=-20, rsh=30, rel=-30, torso=-4, head=nod)
            hat(ctx, d, p, -1, PINK)
            zzz(ctx, d['head'][0] - 60, d['head'][1] - d['R'] * 1.5, c, 0.8)
    ctx.restore()
    tag = "10 PM:" if late else "8 PM:"
    label(ctx, tag, 540, 560, 100, GOLD, -0.04, pop(il - (50 if late else 0), 0, 4))
    if not late:
        if il < 20:
            label(ctx, "*BOING! BOING!*", 540, 1440, 104, CYAN, -0.03, pop(il, 1, 4))
        else:
            label2(ctx, "\"I'm NOT", "even TIRED!\"", WHITE, pop(il, 20, 24), 116, col2=MINT, y=1440)
    else:
        c = il - 50
        if c < 26:
            label(ctx, "*YAAAWN!*", 540, 1440, 140, YEL, 0.03, pop(c, 4, 8))
        else:
            label2(ctx, "\"...not", "TIRED.\"", WHITE, pop(c, 26, 30), 120, col2=PINK, y=1440)


# ------------------------------------------------------------------ shot 3: trick montage (Dutch tilt)
TRICKS = [("TRICK #1:", "JUMPING JACKS."), ("TRICK #2:", "SNACK POWER."), ("TRICK #3:", "EYES OPEN.")]
TIMES = [('10:30 PM', 10, 30), ('11:00 PM', 11, 0), ('11:30 PM', 11, 30)]


def s3(ctx, f):
    il = f - 160   # 0..150
    i = int(min(2, il // 50)); c = il - 50 * i
    rot = (7, -7, 7)[i]
    hits = ([28], [26], [])[i]
    cx_ = (1000, 1000, 940)[i]
    ctx.save(); cam(ctx, cx_, (1330, 1230, 1230)[i], 1.25, rot, shake_at(c, hits, 8, 16), f)
    tv, hh, mm = TIMES[i]
    room(ctx, il + 160, tv, hh, mm)
    sofa_back(ctx)
    sofa_front(ctx)
    if i == 0:
        dad_sit(ctx, il, 'happy', 'grin')
        if c < 28:
            u = 0.5 + 0.5 * math.cos(c * math.pi / 5)       # 0 = closed, 1 = open
            slow = 1 - 0.5 * pop(c, 14, 28)
            u = 0.5 + (u - 0.5) * slow
            d = stand(ctx, KID, 1060, KK, P(eye='shock' if c < 16 else 'closed', mouth='open' if c < 16 else 'flat',
                                            lsh=lerp(10, 170, u), lel=0, rsh=lerp(10, 170, u), rel=0,
                                            lhip=lerp(0, -22, u), rhip=lerp(0, 22, u), lkn=0, rkn=0), -1, GND + 20 - 30 * u)
            hat(ctx, d, P(), -1, PINK)
        else:
            # flat on the rug, asleep
            ctx.save(); ctx.translate(1060, GND + 10); ctx.rotate(-math.pi / 2 * eout(pop(c, 28, 32)))
            p = P(eye='closed', mouth='open', lsh=150, lel=20, rsh=-20, rel=-20, lhip=-8, rhip=10)
            d = stand(ctx, KID, 0, KK, p, -1, 0)
            hat(ctx, d, p, -1, PINK, 0.3)
            ctx.restore()
            zzz(ctx, 1220, GND - 80, c, 0.8)
    elif i == 1:
        dad_sit(ctx, il, 'happy', 'grin')
        if c < 26:
            munch = math.sin(c * 1.2)
            d, p = sit(ctx, KID, KIDX, KK, -1, eye='happy', mouth='scream' if munch > 0 else 'grin', lsh=30, lel=-110,
                       rsh=40 + 40 * max(0, munch), rel=-130, torso=-4)
            bowl(ctx, d['back'][0] - 20, SEAT - 20, 0.9, 8, 1)
            hat(ctx, d, p, -1, PINK)
        else:
            fall = eout(pop(c, 26, 30))
            d, p = sit(ctx, KID, KIDX, KK, -1, eye='closed', mouth='flat', lsh=30, lel=-110, rsh=30, rel=-110,
                       torso=lerp(-4, 34, fall), head=lerp(0, 16, fall))
            bowl(ctx, KIDX - 60, SEAT - 20, 0.9, 8, 1)
            hat(ctx, d, p, -1, PINK)
            if c >= 30:
                for k in range(6):
                    popcorn(ctx, KIDX - 200 + k * 50, SEAT - 120 - 60 * math.sin(k * 1.9) + (c - 30) * 9, 1.2, k + 30)
                zzz(ctx, d['head'][0] + 40, d['head'][1] - d['R'], c, 0.8)
    else:
        wave = c >= 22
        if wave:
            d = dad_sit(ctx, il, 'shock', 'open')
        else:
            d = dad_sit(ctx, il, 'happy', 'grin')
        k = kid_prop(ctx, c, jig=0 if c >= 14 else None)
        if c >= 14:
            zline(ctx, k['head'][0] - k['R'] * 0.2, k['head'][1] + k['R'] * 1.0, 0.6 + 0.5 * abs(math.sin(c * 0.25)))
            zzz(ctx, k['head'][0] - 80, k['head'][1] - k['R'] * 1.6, c, 0.8)
        if wave:   # Dad waving a hand in front of the kid's face
            wx = k['head'][0] + 180 + 40 * math.sin(c * 0.9)
            ellipse(ctx, wx, k['head'][1] + 10, 34, 40); fl(ctx, DAD['skin'], 4)
            for j in range(3):
                ctx.move_to(wx + 20 + j * 10, k['head'][1] - 30 + j * 30); ctx.line_to(wx + 40 + j * 10, k['head'][1] - 30 + j * 30)
            ink(ctx, 4); ctx.stroke()
    ctx.restore()
    label2(ctx, TRICKS[i][0], TRICKS[i][1], GOLD, pop(c, 0, 4), 88, col2=WHITE, y=560)
    if i == 0:
        if c < 28:
            label(ctx, "*jump! jump!...*", 540, 1440, 104, CYAN, -0.03, pop(c, 2, 6))
        else:
            label(ctx, "*FLOMP!* *snore~*", 540, 1440, 104, PINK, 0.03, pop(c, 28, 31))
    elif i == 1:
        if c < 26:
            label(ctx, "*crunch crunch*", 540, 1440, 110, CYAN, -0.03, pop(c, 2, 6))
        else:
            label(ctx, "*FLUMP!* *snore~*", 540, 1440, 104, PINK, 0.03, pop(c, 26, 29))
    else:
        if c < 14:
            label(ctx, "\"Wide... AWAKE!\"", 540, 1440, 110, WHITE, -0.03, pop(c, 2, 6))
        elif c < 22:
            label(ctx, "*snore~*", 540, 1440, 130, CYAN, 0.03, pop(c, 14, 17))
        else:
            label2(ctx, "\"...is he", "ASLEEP?!\"", WHITE, pop(c, 22, 26), 116, col2=CYAN, y=1440)


# ------------------------------------------------------------------ shot 4: the one close-up
def s4(ctx, f):
    il = f - 310   # 0..70
    z = 1.0 + 0.07 * eio(il / 70)
    ctx.set_source(vgrad(ctx, 0, 0, 0, H, [(0, hx('3a2a8a')), (1, hx('1a1450'))])); ctx.paint()
    ctx.save(); cam(ctx, 540, 960, z, 0, 0, f)
    rays(ctx, 540, 1000, 200, 1100, il * 0.01, (1, 0.95, 0.7), 0.12, 16)
    rnd = random.Random(4)
    for k in range(14):
        x, y = rnd.uniform(60, 1020), rnd.uniform(520, 1550)
        sparkle(ctx, x, y, 10 + 6 * math.sin(il * 0.2 + k), (GOLD, PINK, CYAN)[k % 3])
    # a big clock behind him, hands at 11:59
    ctx.save(); ctx.translate(540, 980); ctx.scale(4.2, 4.2); ctx.translate(-CLX, -CLY)
    ellipse(ctx, CLX, CLY, CLR + 10, CLR + 10); setc(ctx, (1, 0.85, 0.3, 0.25)); ctx.fill()
    ctx.move_to(CLX, CLY); ctx.line_to(CLX, CLY - CLR * 0.5); setc(ctx, (1, 1, 1, 0.22)); ctx.set_line_width(9); ctx.stroke()
    ctx.move_to(CLX, CLY); ctx.line_to(CLX - CLR * 0.08, CLY - CLR * 0.76); setc(ctx, (1, 1, 1, 0.22)); ctx.set_line_width(6); ctx.stroke()
    ctx.restore()
    Rt = 200
    droop = 0.25 + 0.75 * eio(pop(il, 6, 56)) - 0.15 * math.sin(il * 0.5) * (1 - pop(il, 40, 56))
    head = 4 * math.sin(il * 0.3) + 10 * eio(pop(il, 40, 60))
    p = P(eye='shock' if droop < 0.98 else 'closed', mouth='wavy' if il < 56 else 'open', head=0)
    rot = math.radians(head)
    face(ctx, KID, p, 540, 1000, Rt, rot, -1)
    if droop < 0.98:
        lids(ctx, KID, 540, 1000, Rt, droop, -1, rot)
    party_hat(ctx, 540, 1000, Rt, PINK, rot - 0.12)
    if il >= 56:
        zzz(ctx, 700, 760, il, 1.4)
    ctx.restore()
    label(ctx, "\"Must... stay...", 540, 1440, 110, WHITE, -0.03, pop(il, 3, 7))
    if il >= 30:
        label(ctx, "...AWAKE...\"", 540, 1550, 110, GOLD, 0.03, pop(il, 30, 34))


# ------------------------------------------------------------------ shot 5: countdown -> BOOM -> Dad asleep -> TOOT
def s5(ctx, f):
    lf = f - 380
    if lf >= 250:
        return s1(ctx, f, f - 630)
    if lf < 60:   # countdown on the kid (Dad out of frame)
        n = int(5 - min(4, lf // 10))
        snap = lf >= 50
        tv = str(n) if not snap else '12:00'
        z = 1.42 + 0.05 * eio(lf / 50)
        ctx.save(); cam(ctx, 1250, 1240, z, 0, shake_at(lf, [50], 10, 16), f)
        room(ctx, lf, tv, 11 if not snap else 12, 59 if not snap else 0)
        sofa_back(ctx); sofa_front(ctx)
        if not snap:
            d, p = sit(ctx, KID, KIDX, KK, -1, eye='closed', mouth='open', lsh=20, lel=-20, rsh=30, rel=-30, torso=-6, head=-14 + 3 * math.sin(lf * 0.3))
            hat(ctx, d, p, -1, PINK)
            zline(ctx, d['head'][0] - d['R'] * 0.1, d['head'][1] + d['R'] * 0.9, 0.6 + 0.4 * abs(math.sin(lf * 0.2)))
        else:
            d, p = sit(ctx, KID, KIDX, KK, -1, eye='shock', mouth='scream', lsh=60, lel=-20, rsh=60, rel=-20, torso=-2, head=4)
            hat(ctx, d, p, -1, PINK, 0.2)
            rays(ctx, d['head'][0], d['head'][1], 150, 260, 0.1, YEL, 0.7, 10)
        ctx.restore()
        if not snap:
            label(ctx, f"\"{n}...\"", 540, 1440, 160, GOLD, -0.04 if n % 2 else 0.04, pop(lf % 10, 0, 3))
        else:
            label(ctx, "\"MIDNIGHT?!\"", 540, 1440, 140, WHITE, 0.03, pop(lf, 50, 53))
        return
    if lf < 120:  # BOOM! fireworks + confetti, kid celebrates on the sofa
        il = lf - 60
        boom = il / 60
        ctx.save(); cam(ctx, 1250, 1220, 1.3, 0, shake_at(il, [0, 18], 12, 22), f)
        room(ctx, lf, 'YAY!', 12, 0, boom)
        sofa_back(ctx); sofa_front(ctx)
        hop = 120 * abs(math.sin(il * math.pi / 15))
        j = 16 * math.sin(il * 0.5)
        d = stand(ctx, KID, KIDX, KK, P(eye='happy', mouth='scream', lsh=165 + j, lel=10, rsh=160 - j, rel=-10, head=-4,
                                         lhip=-10, lkn=-4, rhip=10, rkn=-4), -1, SEAT + 20 - hop)
        hat(ctx, d, P(head=-4), -1, PINK)
        confetti(ctx, il, 800, 1700, 500, 60, 5)
        ctx.restore()
        if il < 30:
            label(ctx, "*BOOM!*", 540, 420, 150, ORANGE, -0.05, pop(il, 0, 3))
            label2(ctx, "\"HAPPY", "NEW YEAR!!\"", WHITE, pop(il, 4, 8), 130, col2=GOLD, y=1440)
        else:
            label2(ctx, "\"I DID IT!!", "I STAYED UP!!\"", WHITE, pop(il, 30, 34), 112, col2=MINT, y=1440)
        return
    # 120..250: pan to Dad asleep -> TOOT -> Dad jolts awake
    il = lf - 120
    pan = eio(pop(il, 0, 22))
    cx_ = lerp(1250, 900, pan)
    ctx.save(); cam(ctx, cx_, 1240, lerp(1.3, 1.22, pan), 0, shake_at(il, [62], 14, 24), f)
    room(ctx, lf, 'YAY!', 12, 1, 0.6 + il / 60)
    sofa_back(ctx); sofa_front(ctx)
    if il < 62:
        dad_sit(ctx, il, asleep=True)
    else:
        jolt = 1 - eout(pop(il, 62, 70))
        d, p = sit(ctx, DAD, DADX, KD, 1, eye='shock', mouth='wavy', lsh=150, lel=30, rsh=150, rel=30, torso=2, head=-4 + 4 * math.sin(il * 0.6),
                   sink=-60 * jolt)
        eye_props(ctx, DAD, d, p, 1, il)
        hat(ctx, d, p, 1, CYAN, -0.6)
        sweat(ctx, d['head'][0] + d['R'] * 1.1, d['head'][1] - d['R'] * 0.3, il, 0.9)
        if il < 74:
            for k in range(4):   # jolt lines
                a = -math.pi / 2 + (k - 1.5) * 0.5
                ctx.move_to(d['head'][0] + math.cos(a) * d['R'] * 1.5, d['head'][1] + math.sin(a) * d['R'] * 1.5)
                ctx.line_to(d['head'][0] + math.cos(a) * d['R'] * 2.0, d['head'][1] + math.sin(a) * d['R'] * 2.0)
            ink(ctx, 7); ctx.stroke()
    # the kid
    if il < 40:
        k = stand(ctx, KID, 1060, KK, P(eye='shock', mouth='open', lsh=40, lel=-30, rsh=20, rel=-20, head=6), -1)
        hat(ctx, k, P(head=6), -1, PINK)
    else:
        lean = eio(pop(il, 40, 50))
        blow = eout(pop(il, 50, 58))
        kp = P(eye='glare' if il < 62 else 'happy', mouth='flat' if il < 62 else 'scream', lsh=60, lel=-100, rsh=70, rel=-110,
               torso=lerp(0, 18, lean), head=6)
        back = eio(pop(il, 64, 74))
        k = stand(ctx, KID, lerp(1060, 990, lean) + 120 * back, KK, kp, -1)
        hat(ctx, k, kp, -1, PINK)
        a = math.radians(kp['torso'] + kp['head']) * -1
        mx = k['head'][0] - math.cos(a) * k['R'] * 0.3 + math.sin(a) * 0
        my = k['head'][1] + k['R'] * 0.5
        horn(ctx, mx - 10, my, blow * (1 - back), math.pi + 0.6, 1.15, GOLD)
        if blow > 0.5 and il < 74:
            for j in range(3):
                ctx.new_path(); ctx.arc(mx - 330, my + 30, 40 + j * 30, math.pi * 0.7, math.pi * 1.3); ink(ctx, 6); ctx.stroke()
    ctx.restore()
    if il >= 14:
        card(ctx, 'p2', il, 14)
    if il < 40:
        label(ctx, "*SNOOORE~*", 540, 1440, 130, CYAN, -0.03, pop(il, 4, 8))
    elif il < 62:
        label(ctx, "*TOOOOT!*", 540, 1440, 150, GOLD, 0.04, pop(il, 50, 53))
    else:
        label2(ctx, "\"I'M...", "AWAKE!!\"", WHITE, pop(il, 64, 68), 130, col2=GOLD, y=1440)


SHOTS = [(0, s1), (60, s2), (160, s3), (310, s4), (380, s5)]
CUTS = (60, 110, 160, 210, 260, 310, 380, 440, 630)


def render1(f):
    import sketch
    _F[0] = f
    sketch.BOIL[0] = int(f) // 4
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    ctx = cairo.Context(s)
    fn = [fn for st, fn in SHOTS if st <= f][-1]
    fn(ctx, f)
    g = cairo.RadialGradient(W / 2, H / 2, 600, W / 2, H / 2, 1250)
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0.1, 0.05, 0.15, 0.14)
    ctx.set_source(g); ctx.paint()
    for c in CUTS:
        if c <= f < c + 3:
            ctx.rectangle(0, 0, W, H); setc(ctx, (1, 1, 1, 0.22 * (1 - (f - c) / 3))); ctx.fill()
    sketch.paper(s)
    return s


CUTSET = set(CUTS) | {s_ for s_, _ in SHOTS}


def render(f):
    """2-sub-frame temporal blend (soft motion blur) except on hard cuts"""
    a = render1(f)
    if (f + 1) in CUTSET or f == N - 1:
        return a
    b = render1(f + 0.5)
    import numpy as np
    A = np.ndarray((H, a.get_stride() // 4, 4), np.uint8, a.get_data())
    B = np.ndarray((H, b.get_stride() // 4, 4), np.uint8, b.get_data())
    A[...] = ((A.astype(np.uint16) * 3 + B.astype(np.uint16)) // 4).astype(np.uint8)
    a.mark_dirty()
    return a


if __name__ == '__main__':
    if sys.argv[1] == 'test':
        for f in map(int, sys.argv[2:]):
            render(f).write_to_png(f'out/v{f:04d}.png')
    else:
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", "30", "-i", "-",
                              "-i", "out/staying_up_till_midnight_audio.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-profile:v", "high", "-level", "4.2",
                              "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-g", "30", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                              "-shortest", "-movflags", "+faststart", sys.argv[2]], stdin=subprocess.PIPE)
        for f in range(N):
            p.stdin.write(bytes(render(f).get_data()))
        p.stdin.close(); p.wait()
