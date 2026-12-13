"""'UNTANGLING THE CHRISTMAS LIGHTS' (tangled_lights). Original, general-audience comedy short, 24 s, HYBRID look
(sketch characters with DAD / MOM / SON on their shirts) in the NEW vibrant 3D living room (set3d.living:
mint striped walls, snowy window, brick fireplace + stockings, floor lamp, bare tree with gifts, wall outlet).
Shape (14-day winners: Batteries NOT included / Dad raids the house 2085, star on top / Dad overbuilds 2493,
'Dad's confident EASY -> 3 escalating fails -> twist'): Dad says the lights take 5 minutes ->
#1 pull one end: the knot gets BIGGER, #2 spin it out: the lights wrap around HIM, #3 find the plug: it's the CAT,
Dad ends up wrapped like a mummy -> twist: the kid just plugs him in, Dad lights up, Mom puts the star on his head:
PLOT TWIST: DAD IS THE TREE NOW. -> loop.
Hook:   medium: Dad yanking a strand out of a giant tangled ball of lights, shouting '"5 MINUTES!! EASY!!"'
        + caption 'UNTANGLING THE CHRISTMAS LIGHTS:' (Mom deadpan with her mug)
Beat 1: wide: #1 PULL ONE END *ZIIIP!* -> *BOING!* the ball doubles -> '"...it got BIGGER."'
Beat 2: low-angle Dutch: #2 SPIN IT OUT *WHIRRRL!* -> Dad wrapped to the chest, dizzy '"...ALMOST."' (kid bubble)
Insert: macro: #3 FIND THE PLUG: Dad's hand digs in *tug... tug...* -> *YANK!* the CAT pops out *MROWR!!* (Dad bubble)
Close-up: Dad wrapped like a mummy '"...help."' -> Mom bubble '"5 MINUTES?!"'
Twist:  medium: kid picks up the plug -> *click.* -> Dad LIGHTS UP *BLINK! BLINK!* -> Mom puts the star on his head *ding!*
        '"...PERFECT."' PLOT TWIST: DAD IS THE TREE NOW. -> hook loop."""
from eng3 import *
import sys, subprocess, random
import numpy as np, cv2
import doodle
from doodle import INK, fl, ink
from scenes6 import pop, sparkle, shake_at
from scenes32 import label, rect_r, face
from scenes48 import label2
from scenes58 import sweat, twitch
import scenes167 as DB
import scenes164 as TA
import scenes13
from scenes13 import card as _card13
import life, soft3d, sketch, set3d
import hybrid3d as HY
HY.SAT = 1.0
from life import blink, spring
from set3d import mix

_F = DB._F
eio = DB.eio
shadows = DB.shadows

RED = hx('ff3b5c'); PINK = hx('ff5fa8'); ORANGE = hx('ff8a1f'); PURPLE = hx('8a3cff'); GREEN = hx('22b45a')
GOLD = hx('ffc93c'); WHITE = (1, 1, 1); CYAN = hx('7fe3ff'); WIRE = hx('1d5a2e')
BULBS = (hx('ff2d55'), hx('ffc93c'), hx('22d36a'), hx('2f8bff'), hx('ff5fd0'))
KIDC = DB.KIDC
MOM = DB.MOM
DADC = DB.DADC
N = 720
GND = DB.GND
DADX, MOMX = 1000, 690
OUTLET = (1250, 1440)

CAPS = {'p1': [[("UNTANGLING THE", OUT)], [("CHRISTMAS LIGHTS:", GOLD)]],
        'p2': [[("PLOT TWIST:", RED)], [("DAD IS THE", OUT)], [("TREE NOW.", GREEN)]]}
scenes13.CAPS = CAPS
card = _card13


# ------------------------------------------------------------------ people
def dad(ctx, lf, eye='normal', mouth='flat', p=None, x=DADX, f_=1):
    return DB.person(ctx, DADC, DB.KD, x, lf, 7, eye, mouth, p, f_)


def kid(ctx, lf, eye='normal', mouth='smile', p=None, x=1350, f_=-1):
    return DB.person(ctx, KIDC, DB.KK, x, lf, 2, eye, mouth, p, f_)


def mom(ctx, lf, eye='smug', mouth='flat', p=None, x=MOMX, f_=1, mug=True):
    b = DB.person(ctx, MOM, DB.KM, x, lf, 4, eye, mouth, dict(dict(rsh=60, rel=-120) if mug else {}, **(p or {})), f_)
    if mug:
        TA.mug(ctx, b['front'][0] + 12 * f_, b['front'][1] - 10, 0.9, lf)
    return b


PINNED = dict(lsh=4, lel=0, rsh=4, rel=0)


# ------------------------------------------------------------------ the lights
def bulb_level(i, lf, lit):
    if lit <= 0:
        return 0.0
    on = 0.5 + 0.5 * (1 if math.sin(lf * 0.45 + i * 2.1) > -0.2 else 0)
    return lit * on


def bulb(ctx, x, y, a, col, s=1.0, lv=0.0):
    if lv > 0:
        g = cairo.RadialGradient(x, y, 2, x, y, 46 * s)
        g.add_color_stop_rgba(0, *mix(col, (1, 1, 1), 0.5), 0.75 * lv); g.add_color_stop_rgba(1, *col, 0)
        ctx.set_source(g); ctx.arc(x, y, 46 * s, 0, 2 * math.pi); ctx.fill()
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    ctx.rectangle(-5, -18, 10, 9); ctx.set_source_rgb(*mix(WIRE, (0, 0, 0), 0.2)); ctx.fill()
    ctx.new_path(); ctx.move_to(-6, -9); ctx.curve_to(-11, 0, -9, 14, 0, 17); ctx.curve_to(9, 14, 11, 0, 6, -9); ctx.close_path()
    c0 = mix(col, (1, 1, 1), 0.55 + 0.35 * lv); c1 = mix(col, (0.15, 0, 0.1), 0.3 * (1 - lv))
    g = cairo.LinearGradient(-8, -8, 8, 14); g.add_color_stop_rgb(0, *c0); g.add_color_stop_rgb(1, *c1)
    ctx.set_source(g); ctx.fill_preserve()
    ctx.set_source_rgba(0.25, 0.1, 0.15, 0.6); ctx.set_line_width(1.6); ctx.stroke()
    ctx.arc(-3, -2, 2.6, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.85); ctx.fill()
    ctx.restore()


def catmull(pts, n=10):
    out = []
    P_ = [pts[0]] + list(pts) + [pts[-1]]
    for i in range(1, len(P_) - 2):
        p0, p1, p2, p3 = P_[i - 1], P_[i], P_[i + 1], P_[i + 2]
        for k in range(n):
            t = k / n; t2 = t * t; t3 = t2 * t
            out.append(tuple(0.5 * (2 * p1[j] + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t2
                                    + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t3) for j in (0, 1)))
    out.append(pts[-1])
    return out


def strand(ctx, pts, lf, lit=0.0, gap=62, s=1.0, i0=0, lw=5):
    """a wire through pts (smooth) with bulbs every `gap` px"""
    pp = catmull(pts)
    ctx.new_path(); ctx.move_to(*pp[0])
    for p in pp[1:]:
        ctx.line_to(*p)
    ctx.set_source_rgb(*WIRE); ctx.set_line_width(lw * s); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    ctx.set_line_cap(cairo.LINE_CAP_BUTT)
    acc, i = gap * 0.5, i0
    for a, b in zip(pp, pp[1:]):
        d = math.hypot(b[0] - a[0], b[1] - a[1])
        acc += d
        if acc >= gap:
            acc = 0
            ang = math.atan2(b[1] - a[1], b[0] - a[0]) + (0.6 if i % 2 else -0.6) + math.pi / 2
            bulb(ctx, b[0], b[1], ang, BULBS[i % len(BULBS)], s, bulb_level(i, lf, lit))
            i += 1
    return i


def light_ball(ctx, cx, cy, r, lf, seed=1, lit=0.0, spin=0.0):
    """giant tangled ball of Christmas lights"""
    rnd = random.Random(seed)
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(spin + 0.05 * math.sin(lf * 0.2))
    g = cairo.RadialGradient(-r * 0.3, -r * 0.3, r * 0.1, 0, 0, r * 1.05)
    g.add_color_stop_rgba(0, 0.2, 0.45, 0.25, 0.55); g.add_color_stop_rgba(1, 0.05, 0.18, 0.1, 0.85)
    ctx.arc(0, 0, r * 0.88, 0, 2 * math.pi); ctx.set_source(g); ctx.fill()
    for k in range(int(10 + r / 8)):
        pts = []
        for j in range(5):
            a = rnd.uniform(0, 2 * math.pi); d = r * math.sqrt(rnd.uniform(0.15, 1.0)) * 0.95
            pts.append((d * math.cos(a), d * math.sin(a)))
        ctx.new_path(); ctx.move_to(*pts[0])
        for j in range(1, 4, 2):
            ctx.curve_to(*pts[j], *pts[j], *pts[j + 1])
        ctx.curve_to(*pts[0], *pts[0], *pts[0])
        sh = 0.55 + 0.45 * rnd.random()
        ctx.set_source_rgb(*mix(WIRE, (0.5, 0.9, 0.5), 0.25 * sh)); ctx.set_line_width(rnd.uniform(3.5, 6)); ctx.stroke()
    for i in range(int(14 + r / 6)):
        a = rnd.uniform(0, 2 * math.pi); d = r * math.sqrt(rnd.random()) * 0.95
        bulb(ctx, d * math.cos(a), d * math.sin(a), rnd.uniform(0, 6.3), BULBS[i % len(BULBS)], 1.0, bulb_level(i, lf, lit))
    # loose loops sticking out
    for k in range(5):
        a = rnd.uniform(0, 2 * math.pi)
        ctx.new_path(); ctx.arc(r * 0.98 * math.cos(a), r * 0.98 * math.sin(a), r * 0.16, a - 2.2, a + 2.2)
        ctx.set_source_rgb(*WIRE); ctx.set_line_width(5); ctx.stroke()
    ctx.restore()


def wrap_body(ctx, b, amt, lf, lit=0.0, hw=None):
    """lights coiled around a standing character, filling from the feet up (amt 0..1)"""
    if amt <= 0:
        return
    hx_, hy = b['head']; R = b['R']
    top = hy + R * 0.9; bot = GND - 30
    hw = hw or R * 0.95
    n_ = 7
    y_lim = bot - (bot - top) * amt
    i = 0
    for k in range(n_):
        yc = bot - (bot - top) * (k + 0.5) / n_
        if yc < y_lim:
            break
        w = hw * (1.05 - 0.15 * k / n_)
        pts = [(hx_ - w, yc - 12), (hx_ - w * 0.5, yc + 16), (hx_ + w * 0.3, yc + 18), (hx_ + w, yc + 2)]
        i = strand(ctx, pts, lf, lit, gap=46, s=1.0, i0=i + 3 * k)
        ctx.new_path(); ctx.move_to(hx_ + w, yc + 2); ctx.line_to(hx_ - w, yc - 26 - (bot - top) / n_ * 0.5)
        ctx.set_source_rgba(*WIRE, 0.45); ctx.set_line_width(4); ctx.stroke()


def plug(ctx, x, y, a=0.0, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    for dx in (-8, 8):
        ctx.rectangle(dx - 3, -38, 6, 20); ctx.set_source_rgb(*hx('d8d8e0')); ctx.fill()
    rect_r(ctx, -18, -22, 36, 40, 8); fl(ctx, hx('f4f4f8'), 3)
    ctx.restore()


def star(ctx, x, y, r, a=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a)
    poly(ctx, [(r * math.cos(math.radians(-90 + 36 * i)) * (1 if i % 2 == 0 else 0.45),
                r * math.sin(math.radians(-90 + 36 * i)) * (1 if i % 2 == 0 else 0.45)) for i in range(10)])
    fl(ctx, GOLD, 4)
    ctx.restore()


def glow_room(s, a):
    """dim the room a touch so the lit bulbs pop"""
    if a <= 0:
        return
    ctx = cairo.Context(s); ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0.12, 0.05, 0.2, a); ctx.fill()


def room(lf, cat=True, star_=False, dim=0.0):
    def fn(c):
        set3d.living(c, lf, cat=cat, star=star_)
        if dim > 0:
            c.save(); c.identity_matrix(); c.rectangle(0, 0, W, H); c.set_source_rgba(0.1, 0.04, 0.22, dim); c.fill(); c.restore()
    return fn


def set_fg(c):
    # out-of-focus red armchair arm bottom-right + a poinsettia bottom-left
    rect_r(c, 1480, 1640, 420, 420, 90); c.set_source_rgba(0.85, 0.15, 0.25, 1); c.fill()
    rect_r(c, 1440, 1600, 200, 520, 80); c.set_source_rgba(0.95, 0.3, 0.35, 1); c.fill()
    rect_r(c, 300, 1760, 200, 300, 30); c.set_source_rgba(0.95, 0.75, 0.3, 1); c.fill()
    for a in range(6):
        aa = a / 6 * 2 * math.pi
        c.save(); c.translate(400 + 110 * math.cos(aa), 1700 + 60 * math.sin(aa)); c.rotate(aa); c.scale(2.2, 1); c.arc(0, 0, 45, 0, 2 * math.pi); c.restore()
        c.set_source_rgba(0.95, 0.12, 0.2, 1); c.fill()


def hybrid(f, cam_, set_fn, chars_fn, rot=0.0, shake=0.0, sy=H / 2, fg=True, blur_bg=0):
    old = DB.set_fg
    DB.set_fg = set_fg
    try:
        return DB.hybrid(f, cam_, set_fn, chars_fn, lambda c: None, rot=rot, shake=shake, sy=sy, fg=fg, blur_bg=blur_bg)
    finally:
        DB.set_fg = old


def lights_box(ctx, x=1330):
    DB.parcel(ctx, x, GND + 6, 170, 110, "LIGHTS", flap=1.0, sub="XMAS")


# ------------------------------------------------------------------ shot 1: hook (also the loop)
HOOKCAM = (1010, 1300, 1.18)
YANK = dict(rsh=125, rel=-15, lsh=50, lel=-95, torso=-8)


def s1(f, lf=None):
    lf = f if lf is None else lf

    def chars(ctx):
        shadows(ctx, [(DADX, 150)])
        lights_box(ctx)
        tug = 6 * math.sin(lf * 0.9)
        d = dad(ctx, lf, 'glare', 'shout', dict(YANK, rsh=lerp(95, 125, spring(lf, 0, 10)) + tug, head=-6 + 3 * math.sin(lf * 0.6)),
                x=DADX + 3 * math.sin(lf * 1.9))
        bx, by = d['back']; fx, fy = d['front']
        with HY.prop3d():
            strand(ctx, [(bx + 40, by - 30), ((bx + fx) / 2 + 30, fy + 50 + 20 * math.sin(lf * 0.9)), (fx, fy)], lf)
            strand(ctx, [(bx + 60, by + 90), (bx + 220, GND - 30), (1300, GND - 70)], lf, gap=70, i0=5)
            light_ball(ctx, bx + 20, by + 10, 150, lf, seed=3, spin=0.08 * math.sin(lf * 0.9))
        twitch(ctx, d['head'][0] + d['R'] * 1.15, d['head'][1] - d['R'] * 1.1, lf, 1.0)
        sweat(ctx, d['head'][0] - d['R'] * 1.05, d['head'][1] - d['R'] * 0.3, lf, 1.0)

    s = hybrid(f, (HOOKCAM[0], HOOKCAM[1], HOOKCAM[2] + 0.03 * eio(lf / 90)), room(lf), chars, shake=shake_at(lf, [0], 6, 6))
    ctx = cairo.Context(s)
    card(ctx, 'p1', f, -6 if lf == f else f - lf - 6)
    t = 1 if lf == f else pop(lf, 0, 5)
    label2(ctx, "\"5 MINUTES!!", "EASY!!\"", WHITE, t, 130, col2=GOLD, y=1440)
    return s


# ------------------------------------------------------------------ shot 2: wide - #1 pull one end
PULL2, BOING2, SIP2, BIG2 = 14, 42, 60, 80


def s2(f):
    c = f - 90   # 0..149
    grow = spring(c, BOING2, 10) if c >= BOING2 else 0

    def chars(ctx):
        shadows(ctx, [(DADX, 150), (MOMX - 40, 110)])
        mom(ctx, c, 'smug' if c < SIP2 else blink('smug', c, 4), 'flat', dict(head=6, rel=-120 - (25 if SIP2 <= c < SIP2 + 20 else 0)), x=MOMX - 40)
        lights_box(ctx)
        if c < PULL2:
            d = dad(ctx, c, 'happy', 'grin', dict(rsh=60, rel=-110, lsh=50, lel=-95, head=-4))
        elif c < BOING2:
            u = spring(c, PULL2, 10)
            d = dad(ctx, c, 'glare', 'shout', dict(rsh=lerp(60, 150, u), rel=lerp(-110, -5, u), lsh=50, lel=-95, torso=-10 * u, head=-8),
                    x=DADX + 3 * math.sin(c * 2.1))
        else:
            d = dad(ctx, c, 'shock', 'open' if c < BIG2 else 'wavy', dict(rsh=150, rel=60, lsh=70, lel=-60, torso=8 * (1 - grow) + 6, head=10),
                    x=DADX - 20 * grow)
        bx, by = d['back']; fx, fy = d['front']
        r = 150 + 70 * grow
        cy = by + 10 + 70 * grow
        with HY.prop3d():
            if c < BOING2:
                strand(ctx, [(bx + 40, by - 30), (fx - 40, fy + (40 if c < PULL2 else 4)), (fx, fy)], c)
            else:
                strand(ctx, [(bx + r * 0.5, cy - r * 0.6), (fx - 20, fy - 60), (fx, fy)], c)
            strand(ctx, [(bx + 60, by + 90), (bx + 220, GND - 30), (1300, GND - 70)], c, gap=70, i0=5)
            light_ball(ctx, bx + 20 + 110 * grow, cy, r, c, seed=3, spin=0.6 * clamp((c - PULL2) / 28) + 1.4 * grow)
        if c >= BOING2:
            for j in range(3):
                sparkle(ctx, bx + 20 + 110 * grow + r * 1.1 * math.cos(c * 0.3 + j * 2.1), cy - r * 0.9 + 20 * math.sin(c * 0.4 + j), 16, GOLD)
        if PULL2 <= c < BOING2:
            DB.zoom_lines(ctx, fx + 40, fy + 80, clamp((c - PULL2) / 28), -1, 0.7, 0.6)

    s = hybrid(f, (1050, 1300, 0.93 + 0.04 * eio(c / 150)), room(c), chars, shake=shake_at(c, [BOING2], 6, 8))
    ctx = cairo.Context(s)
    label(ctx, "#1: PULL ONE END", 540, 330, 96, WHITE, 0.02, pop(c, 0, 6))
    if PULL2 <= c < BOING2:
        label(ctx, "*ZIIIIP!*", 540, 1450, 140, CYAN, -0.03, pop(c, PULL2, PULL2 + 5))
    elif BOING2 <= c < BIG2:
        label(ctx, "*BOING!*", 540, 1450, 150, ORANGE, 0.03, pop(c, BOING2, BOING2 + 4))
    elif c >= BIG2:
        label2(ctx, "\"...it got", "BIGGER.\"", WHITE, pop(c, BIG2, BIG2 + 5), 125, col2=PINK, y=1440)
    return s


# ------------------------------------------------------------------ shot 3: low-angle Dutch - #2 spin it out
SPIN3, STOP3, ALM3, PEEK3 = 10, 72, 88, 98


def s3(f):
    c = f - 240   # 0..134
    spin = SPIN3 <= c < STOP3
    amt = 0.0 if c < SPIN3 else 0.6 * clamp((c - SPIN3) / (STOP3 - SPIN3))

    def chars(ctx):
        shadows(ctx, [(DADX, 150)])
        lights_box(ctx)
        f_ = (1 if (c // 5) % 2 == 0 else -1) if spin else 1
        if c < SPIN3:
            d = dad(ctx, c, 'happy', 'grin', dict(rsh=150, rel=20, lsh=20, lel=-20, head=-6))
        elif spin:
            d = dad(ctx, c, 'closed', 'grin', dict(rsh=160, rel=10, lsh=-120, lel=-10, head=4 * math.sin(c)), f_=f_)
        else:
            u = c - STOP3
            d = dad(ctx, c, 'closed' if c < ALM3 else 'happy', 'wavy' if c < ALM3 else 'forced',
                    dict(lsh=8, lel=0, rsh=10 + 50 * spring(c, ALM3, 10), rel=-40, torso=6 * math.sin(u * 0.25), head=8 * math.sin(u * 0.3)),
                    x=DADX + 10 * math.sin(u * 0.25))
        hx_, hy = d['head']
        with HY.prop3d():
            r = 150 - 40 * amt / 0.6
            light_ball(ctx, 1250, GND - r * 0.85, r, c, seed=3, spin=c * 0.25 if spin else 0)
            strand(ctx, [(1250 - r * 0.6, GND - r), (1130, GND - 140 - 60 * math.sin(c * 0.6) * spin), (hx_ + 80, GND - 60 - 600 * amt)], c, gap=60, i0=2)
            wrap_body(ctx, d, amt, c)
        if spin:
            for j in range(3):
                yy = hy - 60 + 160 * j
                ctx.new_path(); ctx.arc(hx_, yy, 150 + 20 * j, (c * 0.5 + j) % 6.28, (c * 0.5 + j) % 6.28 + 1.6)
                setc(ctx, (1, 1, 1, 0.8)); ctx.set_line_width(8); ctx.stroke()
        elif c >= STOP3:
            DB.dizzy(ctx, hx_, hy - d['R'] * 1.15, c)

    s = hybrid(f, (1050, 1340, 1.12 + 0.04 * c / 135), room(c), chars, rot=-4, sy=H / 2 + 60, shake=shake_at(c, [STOP3], 5, 6))
    ctx = cairo.Context(s)
    if c >= PEEK3:
        life.react_bubble(ctx, KIDC, P(eye='shock', mouth='open', head=-8), c, PEEK3, x=860, y=640, r=100, ring=GREEN)
    label(ctx, "#2: SPIN IT OUT", 540, 330, 96, WHITE, -0.02, pop(c, 0, 6))
    if SPIN3 <= c < ALM3:
        label(ctx, "*WHIRRRL!*", 540, 1460, 150, CYAN, 0.03, pop(c, SPIN3, SPIN3 + 4))
    elif c >= ALM3:
        label(ctx, "\"...ALMOST.\"", 540, 1460, 135, PINK, -0.02, pop(c, ALM3, ALM3 + 5))
    return s


# ------------------------------------------------------------------ shot 4: macro insert - find the plug
DIG4, TUG4, YANK4 = 4, 16, 62


def cat_head(ctx, x, y, s, lf):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for e in (-1, 1):   # paws flailing
        ellipse(ctx, e * 105, 80 + 10 * math.sin(lf * 1.3 + e), 34, 30); fl(ctx, hx('ffa53d'), 5)
    for e in (-1, 1):
        poly(ctx, [(e * 40, -70), (e * 95, -140), (e * 100, -40)]); fl(ctx, hx('ff9a2e'), 5)
        poly(ctx, [(e * 55, -78), (e * 88, -118), (e * 88, -60)]); setc(ctx, hx('ffb0c0')); ctx.fill()
    ellipse(ctx, 0, 0, 115, 100); fl(ctx, hx('ffa53d'), 5)
    for k in range(3):
        ctx.move_to(-30 + 30 * k, -98); ctx.line_to(-24 + 30 * k, -66); setc(ctx, hx('e07a1a')); ctx.set_line_width(7); ctx.stroke()
    for e in (-1, 1):   # angry slanted eyes
        ellipse(ctx, e * 42, -8, 20, 18); fl(ctx, WHITE, 4)
        ellipse(ctx, e * 40, -4, 9, 12); setc(ctx, INK); ctx.fill()
        ctx.move_to(e * 70, -38); ctx.line_to(e * 18, -24); ink(ctx, 7); ctx.stroke()
    ctx.new_path(); ctx.move_to(-30, 34); ctx.curve_to(-20, 80, 20, 80, 30, 34); ctx.close_path(); fl(ctx, hx('8a1f3a'), 4)
    poly(ctx, [(-22, 36), (-14, 52), (-6, 36)]); setc(ctx, WHITE); ctx.fill()
    poly(ctx, [(22, 36), (14, 52), (6, 36)]); setc(ctx, WHITE); ctx.fill()
    ellipse(ctx, 0, 20, 10, 7); setc(ctx, hx('ff6a8a')); ctx.fill()
    for e in (-1, 1):
        for k in (-1, 0, 1):
            ctx.move_to(e * 50, 28 + k * 10); ctx.line_to(e * 120, 20 + k * 22)
    ink(ctx, 3); ctx.stroke()
    ctx.restore()


def s4(f):
    c = f - 375   # 0..89
    s = hybrid(f, (1180, 1350, 2.0), room(c, cat=False), lambda ctx: None, fg=False, blur_bg=13)
    ctx = cairo.Context(s)
    old = (soft3d.ON[0], sketch.ON[0]); soft3d.ON[0], sketch.ON[0] = False, True
    tug = 18 * math.sin(c * 1.4) * (1 if TUG4 <= c < YANK4 else 0)
    yank = spring(c, YANK4, 8) if c >= YANK4 else 0
    bx, by = 540 + 0.4 * tug, 1100 + tug * 0.5
    with HY.prop3d():
        light_ball(ctx, bx, by, 420, c, seed=9, spin=0.03 * tug / 18)
    # the cat comes out of the top of the ball, wrapped in a strand
    if c >= YANK4:
        cy = lerp(by - 300, by - 520, yank)
        cat_head(ctx, 480, cy, 1.15, c)
        with HY.prop3d():
            strand(ctx, [(330, cy + 40), (480, cy + 90), (640, cy + 20), (700, cy + 150)], c, gap=50, i0=1)
    # Dad's hand: sleeve from the bottom right, fist gripping a wire in the ball
    dig = clamp((c - DIG4) / 10) if c >= DIG4 else 0
    hx_, hy = lerp(1100, 700, dig) - 60 * yank + tug, lerp(1900, 1250, dig) + 260 * yank + tug * 0.3
    ctx.new_path(); ctx.move_to(hx_ + 40, hy + 20); ctx.line_to(hx_ + 520, hy + 520); ctx.line_to(hx_ + 700, hy + 300); ctx.line_to(hx_ + 160, hy - 70); ctx.close_path()
    fl(ctx, DADC['shirt'], 6)
    ellipse(ctx, hx_, hy, 95, 80); fl(ctx, DADC['skin'], 6)
    for k in range(4):
        ellipse(ctx, hx_ - 70 + 10 * k, hy - 50 + 32 * k, 34, 22); fl(ctx, DADC['skin'], 5)
    soft3d.ON[0], sketch.ON[0] = old
    if c >= YANK4 + 4:
        life.react_bubble(ctx, DADC, P(eye='shock', mouth='open', head=6), c, YANK4 + 4, x=880, y=600, r=100, ring=ORANGE)
    label(ctx, "#3: FIND THE PLUG", 540, 330, 92, WHITE, 0.02, pop(c, 0, 6))
    if TUG4 <= c < YANK4:
        label(ctx, "*tug... tug...*", 540, 1470, 120, WHITE, -0.02, pop(c, TUG4, TUG4 + 5))
    elif c >= YANK4:
        label(ctx, "*MROWR!!*", 540, 1470, 150, ORANGE, 0.03, pop(c, YANK4, YANK4 + 4))
    return s


# ------------------------------------------------------------------ shot 5: close-up - the mummy
HELP5, MOM5, FIVE5 = 10, 30, 38


def s5(f):
    c = f - 465   # 0..74
    s = hybrid(f, (DADX, 1200, 1.9), room(c), lambda ctx: None, fg=False, blur_bg=14)
    ctx = cairo.Context(s)
    old = (soft3d.ON[0], sketch.ON[0]); soft3d.ON[0], sketch.ON[0] = False, True
    cx, cy, Rt = 540 + 3 * math.sin(c * 0.3), 980, 200
    # wrapped body below the face
    with HY.prop3d():
        ctx.new_path(); ctx.move_to(cx - 230, H); ctx.curve_to(cx - 240, 1350, cx - 160, 1180, cx, 1170); ctx.curve_to(cx + 160, 1180, cx + 240, 1350, cx + 230, H)
        ctx.close_path(); setc(ctx, DADC['shirt']); ctx.fill()
    face(ctx, DADC, P(eye=blink('shock', c, 7) if c < MOM5 else 'closed', mouth='wavy', head=4 * math.sin(c * 0.25)), cx, cy, Rt)
    with HY.prop3d():
        i = 0
        for k in range(6):
            yy = 1210 + 105 * k
            w = 250 + 12 * k
            i = strand(ctx, [(cx - w, yy - 20), (cx - w * 0.4, yy + 22), (cx + w * 0.4, yy + 26), (cx + w, yy - 6)], c, gap=58, s=1.6, i0=i + k, lw=6)
        strand(ctx, [(cx - 250, 1240), (cx - 230, cy + 60), (cx - 150, cy - 170), (cx + 30, cy - 230), (cx + 200, cy - 120), (cx + 250, 1230)], c, gap=70, s=1.6, i0=2, lw=6)
    sweat(ctx, cx + Rt * 1.05, cy - Rt * 0.4, c, 1.6)
    soft3d.ON[0], sketch.ON[0] = old
    if c >= MOM5:
        life.react_bubble(ctx, MOM, P(eye='smug', mouth='flat', head=6), c, MOM5, x=860, y=600, r=100, ring=PURPLE)
    if HELP5 <= c < FIVE5:
        label(ctx, "\"...help.\"", 540, 1480, 130, WHITE, -0.02, pop(c, HELP5, HELP5 + 5))
    elif c >= FIVE5:
        label(ctx, "\"5 MINUTES?!\"", 540, 1480, 130, PINK, 0.02, pop(c, FIVE5, FIVE5 + 5))
    return s


# ------------------------------------------------------------------ shot 6: medium - twist
WALK6, GRAB6, CLICK6, LIT6, STAR6, PERF6, TW6 = 0, 22, 46, 48, 72, 86, 100


def s6(f):
    c = f - 540   # 0..134
    lit = spring(c, LIT6, 6) if c >= LIT6 else 0
    lit = min(1.0, lit)

    def chars(ctx):
        shadows(ctx, [(DADX, 150), (MOMX - 30, 110), (1380, 90)])
        # Mom with the tree star
        if c < LIT6:
            mm = mom(ctx, c, blink('smug', c, 4), 'flat', dict(rsh=60, rel=-120, head=6), mug=False, x=MOMX - 30)
        elif c < STAR6:
            mm = mom(ctx, c, 'shock', 'open', dict(rsh=60, rel=-120, head=-4), mug=False, x=MOMX - 30)
        else:
            u = spring(c, STAR6, 10)
            mm = mom(ctx, c, 'happy', 'grin', dict(rsh=lerp(60, 160, u), rel=lerp(-120, -20, u), head=-6), mug=False, x=MOMX - 30)
        d = dad(ctx, c, ('shock' if c < LIT6 + 26 else 'glare') if c >= LIT6 else blink('normal', c, 7), 'wavy' if c < LIT6 else ('open' if c < LIT6 + 26 else 'flat'),
                dict(PINNED, head=4 * math.sin(c * 0.3)), x=DADX + (4 * math.sin(c * 2.0) if LIT6 <= c < LIT6 + 12 else 0))
        hx_, hy = d['head']; R = d['R']
        # kid walks in, grabs the plug, plugs Dad in
        kx = lerp(1600, 1380, clamp(c / 18))
        reach = spring(c, GRAB6, 8) if c >= GRAB6 else 0
        kid(ctx, c, 'happy' if c < CLICK6 else ('smug' if c >= LIT6 + 20 else 'happy'), 'grin' if c >= CLICK6 else 'smile',
            dict(DB.run_pose(c, 0.6, 6) if c < 18 else dict(torso=14 * reach * (1 if c < CLICK6 + 6 else 0), rsh=lerp(10, 70, reach), rel=-20)), x=kx)
        if c < GRAB6:
            px, py, pa = 1200, GND - 6, -1.4
        else:
            u = clamp((c - GRAB6) / (CLICK6 - GRAB6))
            u = u * u * (3 - 2 * u)
            px, py, pa = lerp(1200, OUTLET[0] + 34, u), lerp(GND - 6, OUTLET[1], u) - 70 * math.sin(u * math.pi), lerp(-1.4, -1.5708, u)
        with HY.prop3d():
            wrap_body(ctx, d, 1.0, c, lit)
            strand(ctx, [(hx_ + R * 0.8, GND - 40), (1100, GND - 20), (px + 30, py + 10)], c, lit=lit, gap=60, i0=4)
            plug(ctx, px, py, pa, 1.2)
            if c < STAR6:
                star(ctx, mm['front'][0] + 10, mm['front'][1] - 30, 44, 0.1 * math.sin(c * 0.2))
            else:
                u = clamp((c - STAR6) / 12)
                sx_ = lerp(mm['front'][0] + 10, hx_, u); sy_ = lerp(mm['front'][1] - 30, hy - R * 1.15, u) - 140 * math.sin(u * math.pi)
                star(ctx, sx_, sy_, 44 + 10 * u, 0.3 * (1 - u))
        if lit > 0:
            g = cairo.RadialGradient(hx_, hy + R * 1.6, 20, hx_, hy + R * 1.6, 420)
            g.add_color_stop_rgba(0, 1, 0.85, 0.5, 0.35 * lit); g.add_color_stop_rgba(1, 1, 0.6, 0.8, 0)
            ctx.set_source(g); ctx.arc(hx_, hy + R * 1.6, 420, 0, 2 * math.pi); ctx.fill()
        if c >= LIT6:
            for j in range(4):
                sparkle(ctx, hx_ + 260 * math.cos(c * 0.15 + j * 1.57), hy + 220 + 300 * math.sin(c * 0.15 + j * 1.57), 14 + 6 * math.sin(c * 0.5 + j), GOLD)
        if c >= STAR6 + 12:
            g = cairo.RadialGradient(hx_, hy - R * 1.15, 4, hx_, hy - R * 1.15, 120)
            g.add_color_stop_rgba(0, 1, 0.95, 0.5, 0.6); g.add_color_stop_rgba(1, 1, 0.95, 0.5, 0)
            ctx.set_source(g); ctx.arc(hx_, hy - R * 1.15, 120, 0, 2 * math.pi); ctx.fill()

    z = 0.9 + 0.04 * eio(c / 135)
    s = hybrid(f, (1020, 1290, z), room(c, cat=False, dim=0.28 * lit), chars, shake=shake_at(c, [LIT6], 6, 8))
    ctx = cairo.Context(s)
    if CLICK6 - 2 <= c < LIT6 + 18:
        label(ctx, "*click.*", 540, 1450, 130, WHITE, -0.02, pop(c, CLICK6 - 2, CLICK6 + 3))
    elif LIT6 + 18 <= c < PERF6:
        label(ctx, "*BLINK! BLINK!*", 540, 1450, 130, GOLD, 0.02, pop(c, LIT6 + 18, LIT6 + 23))
    elif c >= PERF6:
        label(ctx, "\"...PERFECT.\"", 540, 1450, 135, PINK, -0.02, pop(c, PERF6, PERF6 + 5))
    if c >= TW6:
        card(ctx, 'p2', f, 540 + TW6)
    return s


def s_loop(f):
    return s1(f, f - 675 + 2)


SHOTS = [(0, s1), (90, s2), (240, s3), (375, s4), (465, s5), (540, s6), (675, s_loop)]
CUTS = [90, 240, 375, 465, 540, 675]


def render1(f):
    sketch.BOIL[0] = int(f) // 5
    fn = [fn for st, fn in SHOTS if st <= f][-1]
    s = fn(f)
    sketch.paper(s)
    k, d = life.whip_k(int(f), CUTS)
    life.whip(s, k, d)
    return s


def chunk(path, f0, f1):
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", "30", "-i", "-",
                          "-c:v", "libx264", "-profile:v", "high", "-level", "4.2", "-preset", "medium", "-crf", "17",
                          "-pix_fmt", "yuv420p", "-g", "30", path], stdin=subprocess.PIPE)
    for f in range(f0, f1):
        p.stdin.write(bytes(render1(f).get_data()))
    p.stdin.close(); p.wait()


if __name__ == '__main__':
    if sys.argv[1] == 'test':
        for f in map(int, sys.argv[2:]):
            render1(f).write_to_png(f'out/v{f:04d}.png')
    elif sys.argv[1] == 'chunk':
        chunk(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]))
    elif sys.argv[1] == 'render':
        import os
        out = sys.argv[2]; nj = max(1, min(8, os.cpu_count() or 2)); step = (N + nj - 1) // nj
        procs, parts = [], []
        for i in range(nj):
            a, b = i * step, min(N, (i + 1) * step)
            if a >= b:
                break
            pth = f'out/_part{i}.mp4'; parts.append(pth)
            procs.append(subprocess.Popen([sys.executable, __file__, 'chunk', pth, str(a), str(b)]))
        for p in procs:
            p.wait()
        with open('out/_parts.txt', 'w') as fh:
            fh.writelines(f"file '{os.path.basename(p)}'\n" for p in parts)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", "out/_parts.txt",
                        "-i", "out/tangled_lights_audio.wav", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest",
                        "-movflags", "+faststart", out], check=True)
