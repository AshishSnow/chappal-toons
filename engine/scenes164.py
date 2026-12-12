"""'DAD BUILDING THE TOY ON CHRISTMAS EVE'. Original, general-audience comedy short, 22s (cosy living room at NIGHT).
Shape (02:00 UTC / 07:30 IST slot winners, 14 days: 'Batteries NOT included' 2085 (Dad 'EASY' -> fails -> Mom ONE move),
ask Dad 1336, food at home 1261; 06:00/10:00: sprouts 2709, star on top / Mom ONE move 2493): Dad's confident
'EASY.' -> 3 escalating fails -> someone else does it in ONE move -> twist (there's a SECOND, bigger box) -> loop.
Hook:   medium: Christmas Eve night, Dad in a heap of tricycle parts holding a wheel over his head, shouting
        "WHERE DOES... THIS GO?!", Mom by the side table with a mug of cocoa, deadpan. + caption
Beat 1: low-angle Dutch: #1 THE INSTRUCTIONS "Instructions? EASY." -> *FWIP!* tossed over his shoulder -> lands in
        the fireplace *FWOOSH!* (Mom bubble shock) -> "...oops."
Beat 2: wide: #2 THE HAMMER *BONK! BONK!* the wheel -> *CLATTER!* the whole trike collapses (Mom bubble laughs)
Insert: macro: #3 'DONE!' a giant palm: screws drop in *clink clink clink...* "...EXTRA screws?!" (Mom bubble)
Close-up (the one face shot): Dad "WHO DESIGNED... THIS THING?!" (shout)
Wide:   Dad *TA-DA!* the finished trike is UPSIDE DOWN (wheels in the air) -> Mom *sigh.* -> *FLIP!* -> perfect *ding!*
        "ONE flip, honey."
Twist:  medium: Dad smug "Told you. EASY." -> *THUNK!* Mom slides in a HUGE box: DOLLHOUSE - 500 PIECES
        "Great. Now THIS one." PLOT TWIST: THERE'S A SECOND BOX. Dad "...500?!" -> hook loop."""
from eng3 import *
import doodle, sys, subprocess, random
import numpy as np, cv2
from doodle import INK, fl, ink, draw
from scenes6 import pop, sparkle, shake_at
from scenes32 import label, rect_r, face, rays
from scenes48 import label2
from scenes58 import sweat, twitch
import scenes142 as SF
from scenes142 import GND, FLOORY
import scenes146 as A
import scenes161 as B
import scenes13
from scenes13 import card as _card13
import life
from life import blink, spring, breathe

_F = SF._F
cam = SF.cam
eio = SF.eio

RED = hx('ff3b5c'); PINK = hx('ff5fa8'); ORANGE = hx('ff8a1f'); PURPLE = hx('8a3cff'); GREEN = hx('22b45a')
BLUE = hx('1f8bff'); YEL = hx('fff27a'); GOLD = hx('ffc93c'); WHITE = (1, 1, 1); CYAN = hx('7fe3ff'); MINT = hx('3fd6a0')
STEEL = hx('c9d0dc'); TIRE = hx('3a3440'); CARD_B = hx('d9a45f'); TRED = hx('ff3b3b')
DADC = dict(A.DADC, shirt=hx('2fae5f'), pants=hx('3a4258'))       # green PJ sweater
MOM = dict(A.MOM, shirt=hx('8a3cff'))                            # purple robe-sweater
N = 660
KD, KM = 1.08, 1.04
DADX, MOMX, TRX = 1210, 1800, 1500
FX = SF.FX

CAPS = {'p1': [[("CHRISTMAS EVE,", GREEN)], [("DAD BUILDING ", OUT), ("THE TOY:", RED)]],
        'p2': [[("PLOT TWIST:", RED)], [("THERE'S A", OUT)], [("SECOND BOX.", GOLD)]]}
scenes13.CAPS = CAPS
card = _card13


# ------------------------------------------------------------------ set (night version of the living room)
def room(ctx, lf, paper_burn=0.0):
    A.room(ctx, lf)
    # night: deep blue wash over the set + warm fire/lamp glows
    ctx.rectangle(-3000, -3000, 9000, 9000); setc(ctx, (0.10, 0.10, 0.32, 0.30)); ctx.fill()
    for (gx, gy, gr, a) in ((FX, FLOORY - 120, 700, 0.30 + 0.05 * math.sin(lf * 0.4) + 0.25 * paper_burn),
                            (2040, GND - 330, 420, 0.22)):
        g = cairo.RadialGradient(gx, gy, 0, gx, gy, gr)
        g.add_color_stop_rgba(0, 1.0, 0.72, 0.35, a); g.add_color_stop_rgba(1, 1.0, 0.72, 0.35, 0)
        ctx.set_source(g); ctx.rectangle(gx - gr, gy - gr, 2 * gr, 2 * gr); ctx.fill()
    lamp(ctx, 2040, GND - 200, lf)
    # string-light twinkle along the top
    for j in range(16):
        bx = 500 + 130 * j; by = 230 + 30 * math.sin(j * 1.3)
        on = 0.5 + 0.5 * math.sin(lf * 0.3 + j * 1.7)
        ellipse(ctx, bx, by, 13, 17); fl(ctx, (RED, GOLD, GREEN, CYAN)[j % 4], 3)
        ellipse(ctx, bx, by, 34, 34); setc(ctx, (1, 0.9, 0.5, 0.18 * on)); ctx.fill()
    # empty toy box on the rug (open flaps)
    tbox(ctx, 1020, GND + 20, 0.8)


def lamp(ctx, x, y, lf):
    rect_r(ctx, x - 8, y - 160, 16, 160, 6); fl(ctx, hx('a8642e'), 3)
    poly(ctx, [(x - 70, y - 160), (x + 70, y - 160), (x + 46, y - 260), (x - 46, y - 260)]); fl(ctx, hx('ffe08a'), 5)


def tbox(ctx, x, y, s=1.0, a=0.0, big=False, lf=0):
    """cardboard box, (x, y) = bottom centre"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    if big:   # the DOLLHOUSE box
        rect_r(ctx, -230, -430, 460, 430, 14); fl(ctx, hx('ff8fc2'), 7)
        rect_r(ctx, -200, -400, 400, 250, 10); fl(ctx, hx('fff1dc'), 4)
        # little house picture
        poly(ctx, [(-120, -200), (-120, -300), (0, -370), (120, -300), (120, -200)]); fl(ctx, hx('ffd0e6'), 4)
        poly(ctx, [(-140, -295), (0, -385), (140, -295)]); fl(ctx, PURPLE, 4)
        for wx in (-70, 40):
            rect_r(ctx, wx, -290, 34, 34, 4); fl(ctx, CYAN, 3)
        rect_r(ctx, -16, -250, 34, 50, 4); fl(ctx, hx('a8642e'), 3)
        text(ctx, "DOLLHOUSE", 0, -96, 56, WHITE, ow=6)
        ctx.save(); ctx.rotate(-0.06)
        rect_r(ctx, -200, -470, 400, 70, 12); fl(ctx, YEL, 5)
        text(ctx, "500 PIECES!", 0, -420, 52, RED, ow=0)
        ctx.restore()
    else:
        rect_r(ctx, -150, -180, 300, 180, 6); fl(ctx, CARD_B, 6)
        poly(ctx, [(-150, -180), (-200, -250), (-40, -230), (0, -180)]); fl(ctx, hx('e8b878'), 5)
        poly(ctx, [(150, -180), (200, -245), (40, -228), (0, -180)]); fl(ctx, hx('e8b878'), 5)
        wheel(ctx, -60, -90, 40, 0, 0.6)
        text(ctx, "TRIKE", 50, -84, 40, RED, ow=0)
    ctx.restore()


def blurred(ctx, cx, cy, z, lf):
    tmp = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    t = cairo.Context(tmp); cam(t, cx, cy, z, 0, 0, lf); room(t, lf)
    tmp.flush()
    a = np.ndarray((H, tmp.get_stride() // 4, 4), np.uint8, tmp.get_data())
    a[...] = cv2.GaussianBlur(a, (0, 0), 14); tmp.mark_dirty()
    ctx.set_source_surface(tmp, 0, 0); ctx.paint()


fg_props = SF.fg_props


# ------------------------------------------------------------------ props
def wheel(ctx, x, y, r, rot=0.0, lw=1.0):
    ellipse(ctx, x, y, r, r); fl(ctx, TIRE, 6 * lw)
    ellipse(ctx, x, y, r * 0.72, r * 0.72); fl(ctx, STEEL, 4 * lw)
    for j in range(4):
        a = rot + j * math.pi / 4
        ctx.move_to(x - r * 0.7 * math.cos(a), y - r * 0.7 * math.sin(a)); ctx.line_to(x + r * 0.7 * math.cos(a), y + r * 0.7 * math.sin(a))
    ink(ctx, 3 * lw); ctx.stroke()
    ellipse(ctx, x, y, r * 0.18, r * 0.18); fl(ctx, TRED, 3 * lw)


def tube(ctx, pts, w=22, col=None):
    ctx.new_path(); ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    setc(ctx, INK); ctx.set_line_width(w + 10); ctx.stroke_preserve()
    setc(ctx, col or TRED); ctx.set_line_width(w); ctx.stroke()
    ctx.set_line_cap(cairo.LINE_CAP_BUTT)


def trike(ctx, x, y, s=1.0, flip=0.0, lf=0, spin=0.0):
    """kid's red tricycle, (x, y) = ground point. flip 0 upright -> 1 upside down (rotates about its middle)"""
    ctx.save(); ctx.translate(x, y - 110 * s); ctx.rotate(math.pi * flip); ctx.translate(0, 110 * s); ctx.scale(s, s)
    # back wheel (far) + back axle
    wheel(ctx, -100, -48, 46, spin + 0.4, 0.9)
    tube(ctx, [(-150, -48), (-40, -48)], 14, STEEL)
    # frame
    tube(ctx, [(-100, -48), (-20, -110), (70, -150)])
    tube(ctx, [(-20, -110), (-20, -150)], 16)
    ellipse(ctx, -24, -160, 52, 18); fl(ctx, hx('3a3440'), 5)               # seat
    tube(ctx, [(60, -215), (100, -76)], 18)                                   # fork
    wheel(ctx, 100, -76, 76, spin, 1.0)                                      # big front wheel
    tube(ctx, [(30, -222), (100, -212)], 14, STEEL)                          # handlebar
    for hx_ in (30, 100):
        ellipse(ctx, hx_, -217, 14, 14); fl(ctx, PINK, 3)
    for j in range(3):   # streamers
        ctx.move_to(30, -217); ctx.curve_to(10, -205 + 6 * j, 0, -190 + 10 * j, -14 + 5 * math.sin(lf * 0.4 + j), -178 + 12 * j)
        setc(ctx, (PINK, YEL, CYAN)[j]); ctx.set_line_width(6); ctx.stroke()
    ellipse(ctx, 74, -236, 14, 10); fl(ctx, GOLD, 3)                         # bell
    # pedal on the front hub
    a = spin
    tube(ctx, [(100, -76), (100 + 34 * math.cos(a), -76 + 34 * math.sin(a))], 8, STEEL)
    rect_r(ctx, 100 + 34 * math.cos(a) - 16, -76 + 34 * math.sin(a) - 7, 32, 14, 4); fl(ctx, TIRE, 3)
    # near back wheel
    wheel(ctx, -150, -48, 46, spin + 0.9, 0.9)
    ctx.restore()


def parts_pile(ctx, x, y, s=1.0, lf=0, wheel_there=True, scatter=0.0):
    """the trike in pieces on the rug"""
    rnd = random.Random(7)
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    sx = 1 + 0.8 * scatter
    tube(ctx, [(-160 * sx, -20), (-40 * sx, -70), (60 * sx, -40)])
    ellipse(ctx, 150 * sx, -24, 52, 18); fl(ctx, hx('3a3440'), 5)
    tube(ctx, [(-220 * sx, -12), (-120 * sx, -14)], 14, STEEL)
    tube(ctx, [(10 * sx, -100), (90 * sx, -90)], 14, STEEL)
    ellipse(ctx, 10 * sx, -100, 14, 14); fl(ctx, PINK, 3); ellipse(ctx, 90 * sx, -90, 14, 14); fl(ctx, PINK, 3)
    wheel(ctx, -250 * sx, -40, 42, 0.5, 0.9)
    if wheel_there:
        wheel(ctx, 230 * sx, -44, 46, 1.1, 0.9)
    for j in range(9):   # screws + nuts
        screw(ctx, rnd.uniform(-260, 260) * sx, rnd.uniform(-6, 26), 0.8, rnd.uniform(0, 3))
    ctx.restore()


def screw(ctx, x, y, s=1.0, a=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    rect_r(ctx, -5, -2, 10, 34, 3); fl(ctx, STEEL, 3)
    for j in range(3):
        ctx.move_to(-5, 8 + 8 * j); ctx.line_to(5, 4 + 8 * j)
    ink(ctx, 2); ctx.stroke()
    rect_r(ctx, -12, -10, 24, 10, 4); fl(ctx, STEEL, 3)
    ctx.restore()


def booklet(ctx, x, y, s=1.0, a=0.0, burn=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    rect_r(ctx, -60, -80, 120, 160, 6); fl(ctx, WHITE, 5)
    text(ctx, "HOW TO", 0, -46, 20, BLUE, ow=0)
    text(ctx, "BUILD", 0, -22, 20, BLUE, ow=0)
    for j in range(4):
        ctx.move_to(-40, 10 + 18 * j); ctx.line_to(40 - 18 * (j % 2), 10 + 18 * j)
    setc(ctx, hx('b8c0d0')); ctx.set_line_width(5); ctx.stroke()
    if burn > 0:
        rect_r(ctx, -60, -80, 120, 160, 6); setc(ctx, (0.2, 0.1, 0.05, 0.8 * burn)); ctx.fill()
    ctx.restore()


def hammer(ctx, x0, y0, a, s=1.0):
    """handle starts at the hand (x0, y0), points along angle a"""
    ctx.save(); ctx.translate(x0, y0); ctx.rotate(a); ctx.scale(s, s)
    rect_r(ctx, -10, -14, 150, 28, 10); fl(ctx, hx('ffb347'), 5)
    rect_r(ctx, 130, -48, 46, 96, 8); fl(ctx, STEEL, 5)
    ctx.restore()


def mug(ctx, x, y, s=1.0, lf=0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rect_r(ctx, -30, -30, 60, 64, 10); fl(ctx, RED, 4)
    ctx.arc(32, 2, 16, -1.4, 1.4); ink(ctx, 6); ctx.stroke()
    for j in range(2):
        ph = lf * 0.15 + j * 2
        ctx.move_to(-10 + 20 * j, -40); ctx.curve_to(-20 + 20 * j + 8 * math.sin(ph), -70, 0 + 20 * j, -90, -10 + 20 * j + 8 * math.sin(ph + 1), -120)
        setc(ctx, (1, 1, 1, 0.6)); ctx.set_line_width(5); ctx.stroke()
    ctx.restore()


# ------------------------------------------------------------------ people
def mom(ctx, lf, eye='flat', mouth='flat', p=None, x=MOMX, f_=-1, cup=True, g=GND):
    m = B.person(ctx, MOM, KM, x, lf, 4, eye, mouth, dict(dict(rsh=60, rel=-120) if cup else {}, **(p or {})), f_, g)
    if cup:
        mug(ctx, m['front'][0] + 10 * f_, m['front'][1] - 10, 0.9, lf)
    return m


def dad(ctx, lf, eye='glare', mouth='flat', p=None, x=DADX, f_=1, g=GND):
    return B.person(ctx, DADC, KD, x, lf, 1, eye, mouth, p, f_, g)


# ------------------------------------------------------------------ shot 1: hook
HOOKCAM = (1500, 1290, 0.95)


def hook_scene(ctx, lf):
    room(ctx, lf)
    parts_pile(ctx, TRX, GND + 50, 1.0, lf, wheel_there=False)
    mom(ctx, lf, 'flat', 'flat', dict(head=4 * math.sin(lf * 0.2)))
    hop = abs(math.sin(lf * 0.35))
    d = dad(ctx, lf, 'glare', 'shout', dict(rsh=150, rel=-40, lsh=40, lel=-60, head=-8 + 3 * math.sin(lf * 1.1)),
            g=GND - 24 * hop)
    hx_, hy = d['front']
    wheel(ctx, hx_ + 75, hy - 70, 58, lf * 0.3)
    sweat(ctx, d['head'][0] - d['R'] * 0.95, d['head'][1] - d['R'] * 0.4, lf, 0.8)
    twitch(ctx, d['head'][0] + d['R'] * 0.25, d['head'][1] - d['R'] * 0.3, lf, 0.8)


def s1(ctx, f, lf=None):
    lf = f if lf is None else lf
    z = HOOKCAM[2] + 0.04 * eio(pop(lf, 0, 60))
    cam_ = (HOOKCAM[0], HOOKCAM[1], z)
    ctx.save(); cam(ctx, *cam_, 0, shake_at(lf, [0], 6, 8), f)
    hook_scene(ctx, lf)
    ctx.restore()
    card(ctx, 'p1', f, -6 if lf == f else f - lf - 6)
    t = 1 if lf == f else pop(lf, 0, 3)
    label2(ctx, "\"WHERE DOES...", "THIS GO?!\"", WHITE, t, 116, col2=RED, y=1440)
    return cam_


# ------------------------------------------------------------------ shot 2: low-angle Dutch - #1 THE INSTRUCTIONS
TOSS2, BURN2, OOPS2 = 28, 46, 64


def s2(ctx, f):
    c = f - 60   # 0..89
    cam_ = (1500, 1240, 0.98 + 0.04 * c / 90)
    burn = clamp((c - BURN2) / 6) if c >= BURN2 else 0.0
    ctx.save(); cam(ctx, *cam_, -6, shake_at(c, [BURN2], 5, 6), f, sy=H / 2 + 80)
    room(ctx, c, burn * (1 - clamp((c - BURN2 - 20) / 20)))
    parts_pile(ctx, 1900, GND + 50, 0.9, c)
    dx = 1640
    if c < TOSS2:
        u = spring(c, 2, 7)
        d = dad(ctx, c, 'smug', 'grin', dict(rsh=lerp(20, 120, u), rel=lerp(-20, -150, u), lsh=20, lel=-20, head=-4), x=dx)
        sparkle(ctx, d['head'][0] + d['R'] * 1.2, d['head'][1] - d['R'] * 0.9, 20 + 5 * math.sin(c * 0.6), GOLD)
        booklet(ctx, d['back'][0], d['back'][1] - 30, 0.9, 0.2)
    else:
        u = spring(c, TOSS2, 6)
        d = dad(ctx, c, 'smug' if c < BURN2 + 4 else 'shock', 'smile' if c < BURN2 + 4 else 'o',
                dict(rsh=lerp(20, 170, u), rel=-10, lsh=20, lel=-20, head=-4 if c < BURN2 + 4 else 6), x=dx,
                f_=1 if c < BURN2 + 4 else -1)
        t = clamp((c - TOSS2) / (BURN2 - TOSS2))
        if t < 1:   # the booklet arcs over his shoulder into the fireplace
            bx = lerp(dx + 20, FX, t); by = lerp(GND - 420, FLOORY - 90, t) - 380 * math.sin(math.pi * t)
            booklet(ctx, bx, by, 0.8, c * 0.5)
        elif c < BURN2 + 14:
            booklet(ctx, FX, FLOORY - 90, 0.75, 0.3, burn)
        if c >= BURN2:   # big flare-up
            fu = 1 - clamp((c - BURN2) / 22)
            SF.flames(ctx, FX, FLOORY, c, 0.5 + 1.0 * fu)
    ctx.restore()
    if c >= BURN2 + 4:
        life.react_bubble(ctx, MOM, P(eye='shock', mouth='o'), c, BURN2 + 6, x=860, y=640, r=105, ring=PURPLE)
    label(ctx, "#1: THE INSTRUCTIONS", 540, 340, 80, WHITE, 0.03, pop(c, 0, 4))
    if c < TOSS2:
        label2(ctx, "\"Instructions?", "EASY.\"", WHITE, pop(c, 3, 6), 120, col2=GOLD, y=1430)
    elif c < BURN2:
        label(ctx, "*FWIP!*", 540, 1440, 160, CYAN, -0.03, pop(c, TOSS2, TOSS2 + 3))
    elif c < OOPS2:
        label(ctx, "*FWOOSH!*", 540, 1440, 160, ORANGE, 0.03, pop(c, BURN2, BURN2 + 3))
    else:
        label(ctx, "\"...oops.\"", 540, 1440, 150, WHITE, -0.03, pop(c, OOPS2, OOPS2 + 3))
    return cam_


# ------------------------------------------------------------------ shot 3: wide - #2 THE HAMMER
BONK3, CRASH3 = (14, 28), 44


def s3(ctx, f):
    c = f - 150   # 0..84
    cam_ = (1560, 1200, 0.84 + 0.03 * c / 85)
    ctx.save(); cam(ctx, *cam_, 2, shake_at(c, [BONK3[0], BONK3[1], CRASH3], 8, 8), f)
    room(ctx, c)
    mom(ctx, c, 'happy' if c >= CRASH3 + 4 else 'flat', 'grin' if c >= CRASH3 + 4 else 'flat', None, x=2120)
    tx = 1640
    if c < CRASH3:
        sq = sum(max(0, 1 - abs(c - b - 1) / 3) for b in BONK3)
        trike(ctx, tx, GND + 30, 1.25 * (1 + 0.03 * sq), 0.0, c)
    else:   # collapsed into a heap, one wheel rolling away
        parts_pile(ctx, tx, GND + 40, 1.1, c, wheel_there=False, scatter=0.3 * eio(clamp((c - CRASH3) / 6)))
        rx = tx + 250 + 14 * (c - CRASH3)
        wheel(ctx, rx, GND - 20, 50, (c - CRASH3) * 0.3)
    stunned = c >= CRASH3
    d = dad(ctx, c, 'shock' if stunned else 'glare', 'o' if stunned else 'flat',
            dict(rsh=150, rel=-20, lsh=40, lel=-40, head=-6) if not stunned else dict(rsh=40, rel=-40, lsh=40, lel=-40, head=6),
            x=1330)
    if not stunned:   # hammer swings
        sw = max(math.cos((c - b) * 0.45) if c >= b - 7 else 1.0 for b in BONK3) if c < CRASH3 else 0
        hx_, hy = d['front']
        hammer(ctx, hx_, hy, lerp(0.4, -1.1, max(0, sw)) + 0.0, 1.0)
        for b in BONK3:
            if b <= c < b + 6:
                rays(ctx, tx + 100, GND - 230, 26, 150, pop(c, b, b + 2), YEL, 0.5)
    else:
        hammer(ctx, 1460, GND + 10, -0.1)
    ctx.restore()
    if c >= CRASH3 + 6:
        life.react_bubble(ctx, MOM, P(eye='happy', mouth='grin'), c, CRASH3 + 8, x=860, y=700, r=105, ring=PURPLE)
    label(ctx, "#2: THE HAMMER", 540, 340, 96, WHITE, -0.03, pop(c, 0, 4))
    if c < CRASH3:
        label(ctx, "*BONK! BONK!*", 540, 1440, 140, YEL, 0.03, pop(c, BONK3[0], BONK3[0] + 3) if c >= BONK3[0] else pop(c, 2, 5))
    else:
        label(ctx, "*CLATTER!*", 540, 1440, 160, RED, -0.03, pop(c, CRASH3, CRASH3 + 3))
    return cam_


# ------------------------------------------------------------------ shot 4: macro insert - #3 'DONE!' + the screws
DROPS4, EXTRA4 = [10, 16, 21, 25, 28, 31, 34, 36, 38, 40], 46


def s4(ctx, f):
    c = f - 235   # 0..74
    blurred(ctx, 1600, 1300, 2.2, c)
    ctx.save(); cam(ctx, 540, 960, 1.0 + 0.05 * c / 75, 3, shake_at(c, [EXTRA4], 6, 6), f)
    # giant open palm (Dad's skin), sleeve from the bottom right
    sk = DADC['skin']
    rect_r(ctx, 700, 1250, 520, 400, 120); fl(ctx, DADC['shirt'], 8)
    for j, (fx, fy, a) in enumerate(((300, 930, -0.45), (410, 860, -0.18), (550, 845, 0.04), (690, 880, 0.28))):
        ctx.save(); ctx.translate(fx, fy); ctx.rotate(a)
        rect_r(ctx, -44, -150, 88, 330, 44); fl(ctx, sk, 7)
        ctx.restore()
    ctx.save(); ctx.translate(830, 1080); ctx.rotate(0.95); rect_r(ctx, -46, -170, 92, 300, 46); fl(ctx, sk, 7); ctx.restore()
    ellipse(ctx, 545, 1100, 320, 230); fl(ctx, sk, 8)
    ellipse(ctx, 540, 1100, 220, 150); setc(ctx, (0.85, 0.55, 0.4, 0.25)); ctx.fill()
    rnd = random.Random(4)
    for j, t0 in enumerate(DROPS4):
        if c < t0 - 6:
            continue
        u = clamp((c - (t0 - 6)) / 6)
        px = 330 + rnd.uniform(0, 420); py = 1000 + rnd.uniform(0, 180)
        screw(ctx, px, lerp(300, py, u * u), 2.4, rnd.uniform(-1.2, 1.2) + (1 - u) * 3)
    ctx.restore()
    if c >= EXTRA4 + 2:
        life.react_bubble(ctx, MOM, P(eye='smug', mouth='smile'), c, EXTRA4 + 4, x=880, y=640, r=105, ring=PURPLE)
    label(ctx, "#3: \"DONE!\"", 540, 340, 100, WHITE, 0.03, pop(c, 0, 4))
    if c < EXTRA4:
        label(ctx, "*clink clink clink...*", 540, 1440, 100, STEEL, -0.03, pop(c, DROPS4[0], DROPS4[0] + 3) if c >= DROPS4[0] else 0)
    else:
        label2(ctx, "\"...EXTRA", "SCREWS?!\"", WHITE, pop(c, EXTRA4, EXTRA4 + 3), 124, col2=GOLD, y=1430)
    return (540, 960, 1.0)


# ------------------------------------------------------------------ shot 5: close-up - Dad loses it
SHOUT5 = 5


def s5(ctx, f):
    c = f - 310   # 0..54
    blurred(ctx, 1400, 1150, 1.8, c)
    ctx.save(); cam(ctx, 540, 960, 1.02 + 0.06 * c / 55, 0, shake_at(c, [SHOUT5], 8, 10), f)
    sh = c >= SHOUT5
    rect_r(ctx, 540 - 50, 1080, 100, 140, 20); fl(ctx, DADC['skin'], 6)
    rect_r(ctx, 540 - 320, 1180, 640, 1000, 220); fl(ctx, DADC['shirt'], 7)
    hd = 5 * math.sin(c * 1.4) if sh else 0
    face(ctx, DADC, P(eye='glare' if sh else 'shock', mouth='shout' if sh else 'o', head=hd), 540, 960, 205, 0, -1)
    ctx.restore()
    if sh:
        twitch(ctx, 330, 720, c, 1.3)
        sweat(ctx, 780, 760, c, 1.3)
        label2(ctx, "\"WHO DESIGNED...", "THIS THING?!\"", WHITE, pop(c, SHOUT5, SHOUT5 + 3), 112, col2=RED, y=1440)
    return (540, 960, 1.0)


# ------------------------------------------------------------------ shot 6: wide - TA-DA (upside down) -> Mom's ONE flip
TADA6, SIGH6, FLIP6, DING6, ONE6 = 4, 30, 46, 58, 70


def s6(ctx, f):
    c = f - 365   # 0..104
    cam_ = (1600, 1210, 0.86 + 0.03 * c / 105)
    ctx.save(); cam(ctx, *cam_, 0, shake_at(c, [FLIP6 + 6], 5, 6), f)
    room(ctx, c)
    tx = 1640
    fp = 1.0 - eio(clamp((c - FLIP6) / 8)) if c >= FLIP6 else 1.0
    hop_ = 60 * math.sin(math.pi * clamp((c - FLIP6) / 8)) if c >= FLIP6 else 0
    spin = (c - TADA6) * 0.25 if c < FLIP6 else (c - FLIP6) * 0.05
    trike(ctx, tx, GND + 30 - hop_, 1.45, fp, c, spin)
    if c >= DING6:
        sparkle(ctx, tx - 60, GND - 330, 26 + 6 * math.sin(c * 0.7), GOLD)
        sparkle(ctx, tx + 170, GND - 260, 20 + 6 * math.cos(c * 0.6), GOLD)
    # Dad, proud ta-da -> deflated
    proud = c < FLIP6 + 4
    u = spring(c, TADA6, 7)
    dad(ctx, c, 'happy' if proud else 'shock', 'grin' if proud else 'o',
        dict(rsh=lerp(30, 150, u), rel=-20, lsh=lerp(30, 150, u), lel=-20, head=-6) if proud else dict(rsh=30, rel=-30, lsh=30, lel=-30, head=4),
        x=1300)
    # Mom walks over, sets the mug down, flips it
    mx = lerp(2150, 1900, eio(clamp((c - SIGH6) / 12)))
    flipping = FLIP6 - 2 <= c < FLIP6 + 10
    mom(ctx, c, 'closed' if SIGH6 <= c < FLIP6 else ('smug' if c >= FLIP6 else 'flat'), 'flat' if c < DING6 else 'smile',
        dict(rsh=lerp(60, 140, spring(c, FLIP6 - 2, 6)), rel=-10, lsh=60, lel=-40) if flipping else
        (dict(rsh=30, rel=-30, lsh=60, lel=-120) if c >= FLIP6 + 10 else None), x=mx, cup=c < SIGH6 + 6)
    if c >= SIGH6 + 6:
        mug(ctx, 2010, GND - 300, 0.8, c)   # put down on the side table
    if c >= FLIP6:
        rays(ctx, tx, GND - 160, 20, 200, pop(c, FLIP6 + 6, FLIP6 + 9), YEL, 0.4)
    ctx.restore()
    if c < SIGH6:
        label(ctx, "*TA-DA!*", 540, 1440, 160, GOLD, 0.03, pop(c, TADA6, TADA6 + 3))
        if c >= TADA6 + 10:
            label(ctx, "...UPSIDE DOWN?", 540, 560, 90, YEL, -0.04, pop(c, TADA6 + 10, TADA6 + 13))
    elif c < FLIP6:
        label(ctx, "*sigh.*", 540, 1440, 140, WHITE, 0.03, pop(c, SIGH6, SIGH6 + 3))
    elif c < DING6:
        label(ctx, "*FLIP!*", 540, 1440, 170, CYAN, -0.03, pop(c, FLIP6, FLIP6 + 3))
    elif c < ONE6:
        label(ctx, "*ding!*", 540, 1440, 150, GOLD, 0.03, pop(c, DING6, DING6 + 3))
    else:
        label2(ctx, "\"ONE flip,", "honey.\"", WHITE, pop(c, ONE6, ONE6 + 3), 128, col2=PINK, y=1430)
    return cam_


# ------------------------------------------------------------------ shot 7: medium - the SECOND box (twist) -> loop
EASY7, THUNK7, NOW7, CARD7, FIVE7 = 4, 34, 46, 60, 96


def s7(ctx, f):
    c = f - 470   # 0..144
    cam_ = (1700, 1260, 1.0 + 0.05 * eio(clamp(c / 100)))
    ctx.save(); cam(ctx, *cam_, -3, shake_at(c, [THUNK7], 7, 7), f, sy=H / 2 + 40)
    room(ctx, c)
    trike(ctx, 1290, GND + 40, 1.0, 0.0, c)
    smug = c < THUNK7 + 6
    d = dad(ctx, c, 'smug' if smug else ('shock' if c < FIVE7 else 'closed'), 'grin' if smug else ('o' if c < FIVE7 else 'wavy'),
            dict(rsh=lerp(20, 120, spring(c, EASY7, 7)), rel=-150, lsh=20, lel=-20, head=-4) if smug else
            dict(rsh=20, rel=-20, lsh=20, lel=-20, head=8 + (4 * math.sin(c * 0.9) if c >= FIVE7 else 0)), x=1470)
    if smug:
        sparkle(ctx, d['head'][0] - d['R'] * 1.2, d['head'][1] - d['R'] * 0.9, 20 + 5 * math.sin(c * 0.6), GOLD)
    else:
        sweat(ctx, d['head'][0] - d['R'] * 0.95, d['head'][1] - d['R'] * 0.4, c, 1.0)
    # the big box slides in from the right
    u = eio(clamp((c - (THUNK7 - 10)) / 10))
    bx = lerp(2600, 1850, u)
    mom(ctx, c, 'smug', 'smile' if c < NOW7 else 'grin', dict(rsh=150, rel=-30, lsh=20, lel=-20), x=bx + 140, cup=False, g=GND - 60)
    tbox(ctx, bx, GND + 40 - (50 * math.sin(math.pi * u) if u < 1 else 0), 1.08, big=True, lf=c)
    ctx.restore()
    card(ctx, 'p2', c, CARD7, 140)
    if c < THUNK7:
        label2(ctx, "\"Told you.", "EASY.\"", WHITE, pop(c, EASY7, EASY7 + 3), 128, col2=GOLD, y=1430)
    elif c < NOW7:
        label(ctx, "*THUNK!*", 540, 1440, 170, ORANGE, 0.03, pop(c, THUNK7, THUNK7 + 3))
    elif c < FIVE7:
        label2(ctx, "MOM: \"Great.", "Now THIS one.\"", WHITE, pop(c, NOW7, NOW7 + 3), 112, col2=PINK, y=1430)
    else:
        label(ctx, "\"...500?!\"", 540, 1440, 170, RED, -0.03, pop(c, FIVE7, FIVE7 + 3))
    return cam_


def s_loop(ctx, f):
    return s1(ctx, f, f - 615 + 2)


SHOTS = [(0, s1), (60, s2), (150, s3), (235, s4), (310, s5), (365, s6), (470, s7), (615, s_loop)]
CUTS = [60, 150, 235, 310, 365, 470, 615]
FG = (s1, s3, s6, s_loop)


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
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0.05, 0.05, 0.2, 0.18)
    ctx.set_source(g); ctx.paint()
    sketch.paper(s)
    k, d = life.whip_k(int(f), CUTS)
    life.whip(s, k, d)
    return s


if __name__ == '__main__':
    if sys.argv[1] == 'test':
        for f in map(int, sys.argv[2:]):
            render1(f).write_to_png(f'out/v{f:04d}.png')
    elif sys.argv[1] == 'chunk':   # chunk <out.mp4> <f0> <f1>  (video only, for parallel rendering)
        f0, f1 = int(sys.argv[3]), int(sys.argv[4])
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", "30", "-i", "-",
                              "-c:v", "libx264", "-profile:v", "high", "-level", "4.2", "-preset", "medium", "-crf", "17",
                              "-pix_fmt", "yuv420p", "-g", "30", sys.argv[2]], stdin=subprocess.PIPE)
        for f in range(f0, f1):
            p.stdin.write(bytes(render1(f).get_data()))
        p.stdin.close(); p.wait()
