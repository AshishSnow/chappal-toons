"""'SNOWBALL FIGHT WITH DAD'. Original, general-audience comedy short, 22s (snowy front yard, December).
Shape (winner in the 15:30 slot): Dad goes WAY over the top -> 3 escalating builds -> it backfires -> someone else
ends it in ONE move.
Hook:   snowy front-yard medium shot (yellow house with wreath door, pine, mailbox + red bird, snowman, falling snow):
        Dad behind his snow fort + loaded catapult, a GIANT snowball over his head, shouting "THIS. MEANS. WAR!!";
        the kid opposite holding one tiny snowball, deadpan. Caption 'SNOWBALL FIGHT WITH DAD:'.
Beat 1: '5 MINUTES EARLIER:' wide: Dad strolls with his coffee, kid flicks a tiny snowball *pat.* on his back ->
        Dad freezes, slowly turns, glare "...oh. It's ON."
Beat 2: low-angle Dutch build montage: #1 THE FORT (blocks slam down *THUNK x6*) / #2 100 SNOWBALLS (pyramid pops)
        / #3 THE CATAPULT (springs up) "MWAHAHA!" + kid bubble "...it was ONE snowball."
Insert: macro on the catapult spoon: a snowball the size of a beach ball, rope creaking *creeeak...* "LOADED."
Close-up (the one face shot): Dad "READY..." -> "FIRE!!!" (shout mouth)
Twist:  wide: *TWANG!* the arm flips the WRONG way, the snowball flies BACKWARDS over the house path -> the door
        opens, Mom steps out with two cocoas "Cocoa's re-" *SPLAT!!* PLOT TWIST: HE HIT MOM. Dad sweats "...honey?"
Payoff: Mom, snow sliding off, eye twitch -> one hand lifts a snowball the size of a CAR (spring overshoot) ->
        *WHUMP!!* Dad flattened under it, only his hat + boots stick out. Kid bubble "GAME. OVER." -> Dad bursts out
        of the pile with a snowball over his head "THIS. MEANS. WAR!!" -> hook loop."""
from eng3 import *
import doodle, sys, subprocess, random, os
import numpy as np, cv2
from doodle import INK, fl, ink, draw
from scenes6 import pop, sparkle, shake_at
from scenes32 import label, rect_r, face, rays
from scenes48 import label2
from scenes58 import sweat, twitch
import scenes85
from scenes85 import blob, hat, snow_fall
import scenes128 as Y
import scenes13
from scenes13 import card as _card13
import life
from life import blink, spring, breathe

_F = [0.0]
Y._F = _F


def cam(ctx, cx, cy, z, rot=0, shake=0, f=0, sx=W / 2, sy=H / 2):
    t = _F[0]
    dx = 5 * math.sin(t * 0.045) + shake * 0.55 * (math.sin(t * 2.3) + math.sin(t * 3.9 + 1.3))
    dy = 4 * math.sin(t * 0.06 + 2) + shake * 0.55 * (math.sin(t * 2.9 + 0.7) + math.sin(t * 4.3))
    rr = rot + 0.25 * math.sin(t * 0.035)
    ctx.translate(sx + dx, sy + dy); ctx.rotate(math.radians(rr)); ctx.scale(z, z); ctx.translate(-cx, -cy)


def eio(t):
    return 0.5 - 0.5 * math.cos(math.pi * clamp(t))


RED = hx('ff3b5c'); PINK = hx('ff5fa8'); ORANGE = hx('ff8a1f'); PURPLE = hx('8a3cff'); GREEN = hx('22b45a')
BLUE = hx('1f8bff'); YEL = hx('fff27a'); GOLD = hx('ffc93c'); WHITE = (1, 1, 1); CYAN = hx('7fe3ff'); MINT = hx('3fd6a0')
SNOW = hx('f7fbff'); SNOW_S = hx('cfe3f7'); WOOD = hx('b8743e'); WOOD_D = hx('8a5a3a')
KID = dict(doodle.BOY, hood=False, shades=False, shirt=hx('3fd6a0'), pants=hx('3d7bff'), shoes=hx('ff4d5e'), sleeve=1.0)
DAD = dict(doodle.DAD, shirt=hx('ff3b5c'), pants=hx('34477e'), shoes=hx('7a4a2c'), sleeve=1.0)
DAD_R = dict(DAD, skin=hx('eb9a80'))
MOM = dict(doodle.MOM_G, shirt=hx('ff5fa8'), pants=hx('3d5a9e'), shoes=hx('7a4a2c'), sleeve=1.0)
HATD, HATK, HATM = hx('1f8bff'), hx('ff8a1f'), hx('8a3cff')
N = 660
GND = 1560
KK, KM, KD = 0.95, 1.08, 1.12
DADX, CATX, WALL0, WALL1, KIDX, MOMX, PYRX = 1090, 1260, 1370, 1600, 1690, 800, 945
MOMG = 1490

CAPS = {'p1': [[("SNOWBALL FIGHT", OUT)], [("WITH ", OUT), ("DAD:", BLUE)]],
        'p2': [[("PLOT TWIST:", RED)], [("HE HIT ", OUT), ("MOM.", PURPLE)]]}
scenes13.CAPS = CAPS
card = _card13


# ------------------------------------------------------------------ props
def sball(ctx, x, y, r, lw=None):
    ellipse(ctx, x, y, r, r * 0.97); fl(ctx, SNOW, lw or max(3, min(7, r * 0.12)))
    ctx.save(); ellipse(ctx, x, y, r * 0.97, r * 0.94); ctx.clip()
    ellipse(ctx, x + r * 0.35, y + r * 0.45, r * 0.95, r * 0.8); setc(ctx, SNOW_S); ctx.fill()
    ellipse(ctx, x + r * 0.2, y + r * 0.3, r * 0.75, r * 0.6); setc(ctx, SNOW); ctx.fill()
    ctx.restore()
    ellipse(ctx, x - r * 0.35, y - r * 0.38, r * 0.16, r * 0.1); setc(ctx, (1, 1, 1, 0.9)); ctx.fill()


def fort(ctx, u, lf=0, flat=0.0):
    """snow-block wall WALL0..WALL1, 3 rows; u 0..1 = how many blocks have slammed down"""
    bw, bh = 76, 58
    cols = int((WALL1 - WALL0) / bw)
    i = 0
    total = cols * 3
    for row in range(3):
        for c in range(cols - (1 if row % 2 else 0)):
            t = clamp(u * total - i)
            i += 1
            if t <= 0:
                continue
            x = WALL0 + c * bw + (bw / 2 if row % 2 else 0)
            y = GND - (row + 1) * bh * (1 - 0.8 * flat) + 6
            y -= (1 - spring(t * 8, 0, 3)) * 140 if t < 1 else 0
            rect_r(ctx, x + 2, y, bw - 4, bh * (1 - 0.8 * flat) - 2, 12); fl(ctx, SNOW, 5)
            ctx.move_to(x + 10, y + bh * (1 - 0.8 * flat) - 12); ctx.line_to(x + bw - 14, y + bh * (1 - 0.8 * flat) - 12)
            setc(ctx, SNOW_S); ctx.set_line_width(8); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    if u >= 1 and flat < 0.5:   # tiny flag on top
        fx = WALL1 - 40; fy = GND - 3 * bh
        ctx.move_to(fx, fy); ctx.line_to(fx, fy - 110); ink(ctx, 6); ctx.stroke()
        w = 6 * math.sin(lf * 0.3)
        poly(ctx, [(fx, fy - 110), (fx + 70, fy - 92 + w), (fx, fy - 72)]); fl(ctx, RED, 4)


def pyramid(ctx, u, x=PYRX, g=GND, r=20):
    rows = (5, 4, 3, 2, 1)
    total = sum(rows); i = 0
    for ri, n_ in enumerate(rows):
        for c in range(n_):
            t = clamp(u * total - i); i += 1
            if t <= 0:
                continue
            s = spring(t * 6, 0, 2.5) if t < 1 else 1
            cx = x + (c - (n_ - 1) / 2) * 2 * r
            cy = g - r - ri * r * 1.72
            sball(ctx, cx, cy, r * max(0.05, s), 3)


def catapult(ctx, theta, load=0.0, u=1.0, x=CATX, g=GND, lf=0):
    """wooden catapult; theta = arm angle in degrees (0 = pointing right). load = radius of the loaded snowball."""
    if u <= 0:
        return None
    ctx.save(); ctx.translate(x, g); s = spring(u * 8, 0, 3) if u < 1 else 1
    ctx.scale(s, s)
    rect_r(ctx, -130, -70, 260, 34, 10); fl(ctx, WOOD, 5)
    for wx in (-92, 92):
        ellipse(ctx, wx, -28, 34, 34); fl(ctx, WOOD_D, 5)
        ellipse(ctx, wx, -28, 9, 9); setc(ctx, INK); ctx.fill()
    poly(ctx, [(-70, -62), (0, -200), (70, -62)]); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ink(ctx, 26); ctx.stroke_preserve(); setc(ctx, WOOD); ctx.set_line_width(16); ctx.stroke()
    a = math.radians(theta)
    px, py = 0, -200
    L, Lb = 250, 80
    ex, ey = px + L * math.cos(a), py - L * math.sin(a)
    bx, by = px - Lb * math.cos(a), py + Lb * math.sin(a)
    ctx.move_to(bx, by); ctx.line_to(ex, ey); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ink(ctx, 26); ctx.stroke_preserve(); setc(ctx, WOOD); ctx.set_line_width(16); ctx.stroke()
    rect_r(ctx, bx - 32, by - 32, 64, 64, 10); fl(ctx, hx('8a8fa3'), 5)            # counterweight
    ellipse(ctx, px, py, 14, 14); fl(ctx, hx('ffc93c'), 4)
    # cup
    ctx.save(); ctx.translate(ex, ey); ctx.rotate(-a)
    ctx.new_path(); ctx.arc(0, -18, 46, 0, math.pi); ctx.close_path(); fl(ctx, WOOD_D, 5)
    ctx.restore()
    cup = ctx.user_to_device(ex - 60 * math.sin(a), ey - 60 * math.cos(a))
    ctx.restore()
    cup = ctx.device_to_user(*cup)
    if load > 0:
        sball(ctx, cup[0], cup[1] - load * 0.6, load)
    return cup


def stand(ctx, ch, x, k, p, f_=1, g=GND, lift=0.0):
    p = dict(p); p['head'] = p.get('head', 0) + 1.5 * math.sin(_F[0] * 0.11 + x * 0.013)
    return draw(ctx, x, g - 186 * k - lift, k, f_, ch, p)


def mid(a, b):
    return ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)


def dad_over(ctx, lf, x=DADX, eye='glare', mouth='shout', r=72, g=GND, lift=0.0):
    """Dad with a giant snowball held over his head"""
    br = breathe(lf, 1)
    shk = 3 * math.sin(lf * 1.7)
    d = stand(ctx, DAD_R, x, KD, P(eye=eye, mouth=mouth, torso=-4 + br['torso'], head=-6 + br['head'],
                                    lsh=-50 + shk, lel=-40, rsh=118 - shk, rel=-30, lhip=10, rhip=-12), 1, g, lift)
    hat(ctx, d, HATD)
    hd = d['front']
    sball(ctx, max(hd[0] + r * 0.45, d['head'][0] + d['R'] + r * 0.75), hd[1] - r * 0.35, r)
    return d


def kid_tiny(ctx, lf, x=KIDX, eye='normal', mouth='flat', p=None):
    br = breathe(lf, 3)
    q = dict(eye=blink(eye, lf, 2), mouth=mouth, torso=br['torso'], head=br['head'], rsh=60, rel=-80, lsh=10, lel=-15)
    q.update(p or {})
    d = stand(ctx, KID, x, KK, P(**q), -1)
    hat(ctx, d, HATK)
    return d


def mom_at(ctx, lf, eye='happy', mouth='smile', p=None, x=MOMX, mugs=True):
    q = dict(eye=blink(eye, lf, 4), mouth=mouth, rsh=70, rel=-70, lsh=70, lel=-70, head=-2)
    q.update(p or {})
    d = stand(ctx, MOM, x, KM, P(**q), 1, MOMG)
    hat(ctx, d, HATM)
    if mugs:
        Y.mug(ctx, d['front'][0] + 6, d['front'][1] - 14, 0.9, lf)
        Y.mug(ctx, d['back'][0] - 6, d['back'][1] - 14, 0.9, lf + 20)
    return d


_snowman0 = Y.mini_snowman
Y.bus_stop = lambda *a, **k: None
Y.mini_snowman = lambda ctx, sx, sy, lf: _snowman0(ctx, 1500, 1500, lf)


def world(ctx, lf, door=0.0):
    Y.world(ctx, lf, door)


def fg_props(c):
    # out-of-focus foreground: snowy bush bottom-left + fence post right
    blob(c, 640, 1060, 2000, 260, 77, lw=6)
    rect_r(c, 1780, 1380, 70, 700, 10); c.set_source_rgba(0.55, 0.36, 0.22, 1); c.fill()
    ellipse(c, 1815, 1380, 60, 26); c.set_source_rgba(0.97, 0.98, 1, 1); c.fill()


def blurred_world(ctx, cx, cy, z, lf, door=0.0):
    tmp = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    t = cairo.Context(tmp); cam(t, cx, cy, z, 0, 0, lf); world(t, lf, door); fort(t, 1, lf); catapult(t, -15, 0, 1)
    tmp.flush()
    a = np.ndarray((H, tmp.get_stride() // 4, 4), np.uint8, tmp.get_data())
    a[...] = cv2.GaussianBlur(a, (0, 0), 14); tmp.mark_dirty()
    ctx.set_source_surface(tmp, 0, 0); ctx.paint()


# ------------------------------------------------------------------ shot 1: hook
def hook_scene(ctx, lf):
    world(ctx, lf)
    pyramid(ctx, 1)
    catapult(ctx, -15, 58, 1, lf=lf)
    d = dad_over(ctx, lf)
    fort(ctx, 1, lf)
    k = kid_tiny(ctx, lf)
    sball(ctx, k['front'][0], k['front'][1] - 14, 13, 3)
    sweat(ctx, d['head'][0] - d['R'] * 1.1, d['head'][1] - d['R'] * 0.2, lf, 0.6)
    snow_fall(ctx, lf, 26, 0.85)


HOOKCAM = (1330, 1320, 1.0)


def s1(ctx, f, lf=None):
    lf = f if lf is None else lf
    z = HOOKCAM[2] + 0.05 * eio(pop(lf, 0, 70))
    cam_ = (HOOKCAM[0], HOOKCAM[1], z)
    ctx.save(); cam(ctx, *cam_, 0, shake_at(lf, [0], 6, 8), f)
    hook_scene(ctx, lf)
    ctx.restore()
    card(ctx, 'p1', f, -6 if lf == f else f - lf - 6)
    t = 1 if lf == f else pop(lf, 0, 3)
    label2(ctx, "\"THIS. MEANS.", "WAR!!\"", WHITE, t, 118, col2=RED, y=1420)
    return cam_


# ------------------------------------------------------------------ shot 2: 5 minutes earlier - *pat.*
def s2(ctx, f):
    c = f - 75   # 0..95
    cam_ = (1340 - 20 * c / 95, 1310, 1.0 + 0.06 * c / 95)
    ctx.save(); cam(ctx, *cam_, 0, shake_at(c, [34], 4, 6), f)
    world(ctx, c)
    turn = spring(c, 46, 9)
    walk = math.sin(c * 0.3) * (1 - clamp((c - 30) / 4))
    dx = DADX - 60 + 40 * min(c, 32) / 32
    eye = 'happy' if c < 34 else ('shock' if c < 46 else 'glare')
    d = stand(ctx, DAD, dx, KD, P(eye=blink(eye, c, 1), mouth='smile' if c < 34 else ('open' if c < 46 else 'flat'),
                                  rsh=100, rel=-110, lsh=14, lel=-20, head=-2 + 6 * turn, lhip=20 * walk, rhip=-20 * walk),
              1 if turn < 0.5 else -1)
    hat(ctx, d, HATD)
    Y.mug(ctx, d['front'][0] + 6 * (1 if turn < 0.5 else -1), d['front'][1] - 16, 0.95, c)
    if c >= 34:
        blob(ctx, d['back'][0] - 30, d['back'][0] + 30, d['head'][1] + 120, 18, 4, lw=3)
    throw = spring(c, 18, 6)
    k = kid_tiny(ctx, c, eye='smug' if c < 46 else 'shock', mouth='grin' if c < 46 else 'frown',
                 p=dict(rsh=lerp(-40, 150, throw), rel=lerp(-60, 0, throw)))
    if c < 22:
        sball(ctx, k['front'][0], k['front'][1] - 12, 13, 3)
    elif c < 34:
        u = (c - 22) / 12
        sball(ctx, lerp(k['front'][0], dx + 40, u), lerp(k['front'][1], d['head'][1] + 130, u) - 160 * math.sin(math.pi * u), 13, 3)
    if c >= 46:
        sweat(ctx, k['head'][0] + k['R'], k['head'][1] - k['R'] * 0.4, c, 0.6)
    snow_fall(ctx, c, 26, 0.85)
    ctx.restore()
    label(ctx, "5 MINUTES EARLIER:", 540, 330, 92, GOLD, -0.02, pop(c, 0, 5))
    if 34 <= c < 50:
        label(ctx, "*pat.*", 540, 1420, 120, CYAN, 0.04, pop(c, 34, 37))
    elif c >= 50:
        if c < 70:
            label(ctx, "\"...oops.\"", 540, 1420, 120, WHITE, -0.03, pop(c, 50, 54))
        else:
            label(ctx, "\"...oh. It's ON.\"", 540, 1420, 116, RED, 0.03, pop(c, 70, 74))
    return cam_


# ------------------------------------------------------------------ shot 3: build montage (low angle, Dutch)
def s3(ctx, f):
    c = f - 170   # 0..130
    sub = 0 if c < 43 else (1 if c < 86 else 2)
    lc = c - (0, 43, 86)[sub]
    rot = (5, -5, 6)[sub]
    cams = ((1430, 1380, 1.4), (1020, 1380, 1.5), (1180, 1330, 1.3))
    cx, cy, z = cams[sub]
    cam_ = (cx, cy, z + 0.05 * lc / 43)
    ctx.save(); cam(ctx, *cam_, rot, shake_at(lc, [8, 15, 22, 29] if sub == 0 else ([30] if sub == 2 else []), 5, 7), f, sy=H / 2 + 120)
    world(ctx, c)
    fu = clamp((lc - 4) / 32) if sub == 0 else 1
    pu = 0 if sub == 0 else (clamp((lc - 4) / 30) if sub == 1 else 1)
    cu = 0 if sub < 2 else clamp((lc - 6) / 10)
    pyramid(ctx, pu)
    catapult(ctx, -15, 0, cu, lf=c)
    work = math.sin(c * 1.1)
    if sub == 0:
        d = stand(ctx, DAD_R, WALL0 - 70, KD, P(eye='glare', mouth='grin', torso=14, lsh=120 + 30 * work, lel=-30, rsh=110 - 30 * work, rel=-20), 1)
    elif sub == 1:
        d = stand(ctx, DAD_R, PYRX + 140, KD, P(eye='glare', mouth='grin', torso=10, lsh=90 + 40 * work, lel=-60, rsh=90 - 40 * work, rel=-60), -1)
        sball(ctx, d['front'][0], d['front'][1] - 10, 22, 3)
    else:
        sp = spring(lc, 18, 6)
        d = stand(ctx, DAD_R, DADX, KD, P(eye='glare' if lc < 18 else 'happy', mouth='grin' if lc < 18 else 'shout',
                                         lsh=lerp(20, 160, sp), lel=-10, rsh=lerp(20, 165, sp), rel=-10, head=-8 * sp), 1)
        for j in range(3):
            sparkle(ctx, CATX + 160 * math.cos(j * 2.1 + lc * 0.1), GND - 280 + 90 * math.sin(j * 2.1 + lc * 0.1), 22, GOLD)
    hat(ctx, d, HATD)
    fort(ctx, fu, c)
    snow_fall(ctx, c, 22, 0.8)
    ctx.restore()
    titles = ("#1: THE FORT", "#2: 100 SNOWBALLS", "#3: THE CATAPULT")
    label(ctx, titles[sub], 540, 560, 104, WHITE, (0.03, -0.03, 0.03)[sub], pop(lc, 0, 4))
    if sub == 0 and lc >= 8:
        label(ctx, "*THUNK! THUNK!*", 540, 1420, 104, CYAN, -0.03, pop(lc, 8, 11))
    if sub == 1 and lc >= 6:
        label(ctx, "*pat pat pat pat*", 540, 1420, 104, CYAN, 0.03, pop(lc, 6, 9))
    if sub == 2 and lc >= 18:
        label(ctx, "\"MWAHAHA!!\"", 540, 1420, 124, GOLD, -0.03, pop(lc, 18, 21))
        life.react_bubble(ctx, KID, P(eye='normal', mouth='flat', head=0), lc, 22, x=830, y=820, r=125)
        if lc >= 26:
            label(ctx, "\"...it was ONE snowball.\"", 540, 1010, 62, WHITE, 0.0, pop(lc, 26, 29))
    return cam_


# ------------------------------------------------------------------ shot 4: prop insert - the loaded spoon
def s4(ctx, f):
    c = f - 300   # 0..60
    blurred_world(ctx, 1300, 1150, 2.4, c)
    cam_ = (CATX + 150, GND - 250, 1.9 + 0.12 * c / 60)
    ctx.save(); cam(ctx, *cam_, -6, shake_at(c, [30], 6, 6), f)
    creak = 2.5 * math.sin(c * 0.9) * (1 if c > 8 else 0)
    load = 58 + 26 * spring(c, 30, 6)
    catapult(ctx, -15 - creak - 4 * spring(c, 30, 6), load, 1, lf=c)
    # the rope to the trigger, pulled tight, Dad's mitten on the end
    ctx.move_to(CATX - 120, GND - 60); ctx.line_to(CATX - 330, GND - 230 - 6 * creak)
    ink(ctx, 12); ctx.stroke_preserve(); setc(ctx, hx('ffd23f')); ctx.set_line_width(6); ctx.stroke()
    ellipse(ctx, CATX - 340, GND - 236 - 6 * creak, 34, 30); fl(ctx, HATD, 5)
    ctx.restore()
    if c < 30:
        label(ctx, "*creeeak...*", 540, 1420, 112, CYAN, 0.03, pop(c, 4, 8))
    else:
        label(ctx, "LOADED.", 540, 1420, 140, GOLD, -0.03, pop(c, 30, 33))
    return cam_


# ------------------------------------------------------------------ shot 5: close-up FIRE!!!
def s5(ctx, f):
    c = f - 360   # 0..60
    blurred_world(ctx, 1150, 1150, 1.7, c)
    sh = spring(c, 28, 6)
    ctx.save(); cam(ctx, 540, 900, 1.15 + 0.06 * c / 60, 0, 3 + shake_at(c, [28], 10, 14), f)
    p = P(eye=blink('glare', c, 5), mouth='grin' if c < 28 else 'shout', head=-6 * sh)
    face(ctx, DAD_R, p, 540, 900 - 30 * sh, 200 + 14 * sh, 0, 1)
    hat(ctx, {'head': (540, 900 - 30 * sh), 'R': 200 + 14 * sh}, HATD)
    if c >= 28:
        twitch(ctx, 760, 700, c, 1.4)
    ctx.restore()
    if c < 28:
        label(ctx, "\"READY...\"", 540, 1420, 130, WHITE, -0.03, pop(c, 2, 6))
    else:
        label(ctx, "\"FIRE!!!\"", 540, 1420, 170, RED, 0.03, pop(c, 28, 31))
    return (540, 900, 1.0)


# ------------------------------------------------------------------ shot 6: it fires BACKWARDS -> SPLAT on Mom
REL, HIT = 10, 32       # local frames: release, impact


def s6(ctx, f):
    c = f - 420   # 0..120
    cam_ = (1160 - 80 * eio(pop(c, 6, 30)), 1320, 1.0 + 0.03 * c / 120)
    ctx.save(); cam(ctx, *cam_, 0, shake_at(c, [HIT], 10, 16), f)
    door = eio(pop(c, 8, 18))
    world(ctx, c, door)
    pyramid(ctx, 1)
    sw = spring(c, 4, 4)
    theta = lerp(-15, 118, sw)
    load = 84 if c < REL else 0
    cup = catapult(ctx, theta, load, 1, lf=c)
    # Mom on the porch
    if c >= 12:
        hit = c >= HIT
        m = mom_at(ctx, c, eye='happy' if not hit else ('closed' if c < HIT + 30 else 'glare'),
                   mouth='open' if not hit else 'flat', mugs=True)
        if hit:
            hx_, hy_ = m['head']; R = m['R']
            blob(ctx, hx_ - R * 1.4, hx_ + R * 1.4, hy_ - R * 0.35, R * 1.05, 31, lw=5)
            for (ox, oy, rr) in ((-1.2, 0.5, 0.45), (1.1, 0.7, 0.4), (-0.4, 1.6, 0.55), (0.6, 2.2, 0.5)):
                ellipse(ctx, hx_ + ox * R, hy_ + oy * R, rr * R, rr * R * 0.8); fl(ctx, SNOW, 4)
            if c < HIT + 8:
                rays(ctx, hx_, hy_, R * 1.2, R * 3.0, pop(c, HIT, HIT + 4), (1, 1, 1), 0.7)
    # the snowball flies backwards in an arc to the door
    if REL <= c < HIT:
        u = (c - REL) / (HIT - REL)
        sx, sy = CATX - 200, GND - 520
        tx, ty = MOMX + 10, MOMG - 400
        bx_ = lerp(sx, tx, u); by_ = lerp(sy, ty, u) - 380 * math.sin(math.pi * u)
        for j in range(4):
            uu = max(0, u - 0.05 * (j + 1))
            ellipse(ctx, lerp(sx, tx, uu), lerp(sy, ty, uu) - 380 * math.sin(math.pi * uu), 40 - 7 * j, 40 - 7 * j)
            setc(ctx, (1, 1, 1, 0.5 - 0.1 * j)); ctx.fill()
        sball(ctx, bx_, by_, 84)
    turn = c >= 18
    d = stand(ctx, DAD_R, DADX, KD, P(eye='shock' if c < HIT + 14 else blink('normal', c, 2),
                                      mouth='scream' if c < HIT + 14 else 'wavy',
                                      rsh=lerp(60, 150, spring(c, 0, 5)) if c < 20 else 40, rel=-30, lsh=20, lel=-20,
                                      head=4 if turn else -4), -1 if turn else 1)
    hat(ctx, d, HATD)
    if c >= HIT + 14:
        sweat(ctx, d['head'][0] + d['R'], d['head'][1] - d['R'] * 0.4, c, 0.8)
        sweat(ctx, d['head'][0] - d['R'] * 1.1, d['head'][1] - d['R'] * 0.1, c + 30, 0.6)
    fort(ctx, 1, c)
    snow_fall(ctx, c, 26, 0.85)
    ctx.restore()
    if c >= HIT + 4:
        life.react_bubble(ctx, KID, P(eye='shock', mouth='scream', head=0), c, HIT + 4, x=850, y=760, r=120)
    if c < 4:
        pass
    elif c < HIT:
        label(ctx, "*TWANG!*", 540, 560, 120, GOLD, 0.03, pop(c, 4, 7))
    if HIT <= c < HIT + 30:
        label(ctx, "*SPLAT!!*", 540, 1420, 160, WHITE, -0.04, pop(c, HIT, HIT + 3))
    if c >= 14 and c < HIT:
        label(ctx, "\"Cocoa's re-\"", 540, 1420, 104, PINK, 0.0, pop(c, 14, 17))
    if c >= HIT + 30:
        card(ctx, 'p2', c, HIT + 30)
        label(ctx, "\"...honey?\"", 540, 1420, 124, WHITE, 0.03, pop(c, HIT + 46, HIT + 50))
    return cam_


# ------------------------------------------------------------------ shot 7: Mom's one move -> WHUMP -> loop
def s7(ctx, f):
    c = f - 540   # 0..100 (then hook loop at 640)
    LIFT, DROP = 26, 52
    cam_ = (980, 1150, 1.05 - 0.05 * eio(pop(c, LIFT, DROP)))
    ctx.save(); cam(ctx, *cam_, -3, shake_at(c, [DROP], 14, 22), f)
    world(ctx, c, 1)
    pyramid(ctx, 1)
    catapult(ctx, 118, 0, 1, lf=c)
    fort(ctx, 1, c)
    lift = spring(c, LIFT, 7)
    R0 = 175 * spring(c, LIFT, 7)
    m = mom_at(ctx, c, eye='glare' if c < LIFT else 'smug', mouth='flat' if c < LIFT else 'grin', mugs=False,
               p=dict(rsh=lerp(20, 150, lift), rel=lerp(-10, 30, lift), lsh=40, lel=-90, head=-4))
    hx_, hy_ = m['head']; R = m['R']
    melt = clamp(c / 24)
    if melt < 1:
        blob(ctx, hx_ - R * 1.3, hx_ + R * 1.3, hy_ - R * 0.4 + R * 2.2 * melt, R * 1.0 * (1 - melt), 31, lw=5)
    Y.mug(ctx, m['back'][0] - 6, m['back'][1] - 14, 0.9, c)
    if c < 24:
        twitch(ctx, hx_ + R * 0.9, hy_ - R * 0.6, c, 1.0)
    # Dad: sweating, then buried, then bursting out
    if c < DROP:
        d = stand(ctx, DAD_R, DADX + 20, KD, P(eye='shock', mouth='wavy', rsh=40, rel=-30, lsh=20, lel=-20, head=4), -1)
        hat(ctx, d, HATD)
        sweat(ctx, d['head'][0] + d['R'], d['head'][1] - d['R'] * 0.4, c, 0.9)
    if c >= LIFT + 1 and c < DROP:
        hd = m['front']
        u = clamp((c - DROP + 10) / 10)
        bx_ = lerp(hx_ + 30, DADX + 20, u); by_ = lerp(hy_ - R * 1.2 - R0 * 0.95, GND - R0 * 0.9, u * u)
        sball(ctx, bx_, by_, R0)
    if c >= DROP:
        burst = spring(c, 82, 6)
        if c < 82:
            blob(ctx, DADX - 260, DADX + 300, GND + 20, 330, 12, lw=7)
            hat(ctx, {'head': (DADX + 10, GND - 330), 'R': 70}, HATD)
            for bx in (DADX - 120, DADX + 160):
                rect_r(ctx, bx - 30, GND - 30, 60, 46, 14); fl(ctx, hx('7a4a2c'), 4)
            for j in range(3):
                sparkle(ctx, DADX - 150 + 150 * j, GND - 420 - 30 * math.sin(c * 0.3 + j), 18, WHITE)
        else:
            blob(ctx, DADX - 300, DADX + 340, GND + 20, 160, 12, lw=7)
            dad_over(ctx, c, DADX + 20, 'glare', 'shout', 60, GND, -40 + 40 * burst)
            for j in range(8):
                a = j * 0.8
                ellipse(ctx, DADX + 20 + 260 * burst * math.cos(a), GND - 300 - 200 * burst * math.sin(a), 26, 22); fl(ctx, SNOW, 3)
    snow_fall(ctx, c, 26, 0.85)
    ctx.restore()
    if c < LIFT:
        label(ctx, "\"...\"", 540, 1420, 130, WHITE, 0.0, pop(c, 6, 9))
    elif c < DROP:
        label(ctx, "*HNNNG!*", 540, 1420, 120, PINK, -0.03, pop(c, LIFT, LIFT + 3))
    elif c < 82:
        label(ctx, "*WHUMP!!*", 540, 560, 150, WHITE, 0.04, pop(c, DROP, DROP + 3))
        life.react_bubble(ctx, KID, P(eye='happy', mouth='grin', head=0), c, DROP + 6, x=850, y=760, r=120)
        if c >= DROP + 10:
            label(ctx, "\"GAME. OVER.\"", 540, 1420, 130, GOLD, -0.03, pop(c, DROP + 10, DROP + 13))
    else:
        label2(ctx, "\"THIS. MEANS.", "WAR!!\"", WHITE, pop(c, 82, 85), 118, col2=RED, y=1420)
    return cam_


def s_loop(ctx, f):
    return s1(ctx, f, f - 640 + 2)


SHOTS = [(0, s1), (75, s2), (170, s3), (300, s4), (360, s5), (420, s6), (540, s7), (640, s_loop)]
CUTS = [75, 170, 213, 256, 300, 360, 420, 540, 640]
FG = (s1, s2, s6, s7, s_loop)


def render1(f):
    import sketch
    _F[0] = f
    sketch.BOIL[0] = int(f) // 4
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    ctx = cairo.Context(s)
    fn = [fn for st, fn in SHOTS if st <= f][-1]
    cam_ = fn(ctx, f)
    if fn in FG:
        life.fg_layer(s, fg_props, cam_[0], cam_[1], cam_[2], par=1.25, blur=26, oy=0)
    g = cairo.RadialGradient(W / 2, H / 2, 600, W / 2, H / 2, 1250)
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0.1, 0.05, 0.15, 0.12)
    ctx.set_source(g); ctx.paint()
    sketch.paper(s)
    k, d = life.whip_k(int(f), CUTS)
    life.whip(s, k, d)
    return s


if __name__ == '__main__':
    if sys.argv[1] == 'test':
        for f in map(int, sys.argv[2:]):
            render1(f).write_to_png(f'out/v{f:04d}.png')
    else:
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", "30", "-i", "-",
                              "-i", "out/snowball_fight_audio.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-profile:v", "high", "-level", "4.2",
                              "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-g", "30", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                              "-shortest", "-movflags", "+faststart", sys.argv[2]], stdin=subprocess.PIPE)
        for f in range(N):
            p.stdin.write(bytes(render1(f).get_data()))
        p.stdin.close(); p.wait()
