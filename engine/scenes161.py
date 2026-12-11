"""'WHEN UNCLE GIVES YOUR KID A DRUM'. Original, general-audience comedy short, 22s (cosy December living room).
Shape (02:00 UTC slot winners, 14 days: 'Batteries NOT included' 1968, 'Mom said NO... asked DAD' 1314,
'We have food at HOME' 1266): grown-up tries 3x, escalating -> fails every time -> twist: payback (the grown-up does
the exact same thing to the person who started it) -> loop.
Hook:   medium: the kid banging a red toy drum *BOOM! BOOM!*, Dad behind with his hands over his ears + eye twitch,
        Mom covering her ears. + 'WHEN UNCLE GIVES YOUR KID A DRUM:'
Beat 1: low-angle Dutch: #1 THE PILLOW "Drum? EASY." -> pillow on the drum *pff... pff...* -> the kid pulls out a POT
Insert: macro: the pot + wooden spoon *CLANG! CLANG!* "...LOUDER." (Dad bubble)
Beat 2: wide: #2 THE STICKS Dad holds the drumsticks up high "NO. MORE. STICKS." -> *SNAP! SNAP!* two candy canes off
        the tree -> *BOOM! BOOM!* (Mom bubble)
Beat 3: medium: #3 THE BOX *THUNK!* a big box dropped over kid + drum -> "...quiet." -> the box hops *BOOM! BOOM!*
Close-up (the one face shot): Dad "WHO GAVE HIM... THAT?!" (shout)
Wide:   Uncle by the armchair laughing "You're WELCOME!" -> Dad hands him a big gift "...for YOUR kids." -> *RRRIP!*
Medium: Uncle holding a giant gold TRUMPET, sweating "...a TRUMPET?!" PLOT TWIST: DAD'S REVENGE. -> hook loop."""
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
import scenes13
from scenes13 import card as _card13
import life
from life import blink, spring, breathe

_F = SF._F
cam = SF.cam
eio = SF.eio

RED = hx('ff3b5c'); PINK = hx('ff5fa8'); ORANGE = hx('ff8a1f'); PURPLE = hx('8a3cff'); GREEN = hx('22b45a')
BLUE = hx('1f8bff'); YEL = hx('fff27a'); GOLD = hx('ffc93c'); WHITE = (1, 1, 1); CYAN = hx('7fe3ff'); MINT = hx('3fd6a0')
TEAL = hx('2fbfb0'); STEEL = hx('c9d0dc'); WOOD = hx('c9874a'); CARD_B = hx('d9a45f'); BRASS = hx('ffcf3a')
KID = dict(A.KID, shirt=hx('3d7bff'))                    # blue pyjama top
DADC = dict(A.DADC, shirt=hx('22b45a'))                  # green sweater
MOM = dict(A.MOM, shirt=hx('8a3cff'))                    # purple sweater
UNC = dict(doodle.UNCLE, shirt=hx('e8364f'), pants=hx('3a4258'))   # red sweater
N = 660
KD, KK, KM, KU = 1.08, 0.9, 1.04, 1.08
KIDX, DADX, MOMX = 1150, 1500, 1770
TREEX = 160

CAPS = {'p1': [[("WHEN UNCLE GIVES", OUT)], [("YOUR KID A ", OUT), ("DRUM:", RED)]],
        'p2': [[("PLOT TWIST:", RED)], [("DAD'S ", OUT), ("REVENGE.", GOLD)]]}
scenes13.CAPS = CAPS
card = _card13


# ------------------------------------------------------------------ props
def rings(ctx, x, y, lf, a=1.0, s=1.0, col=None, period=8):
    """sound arcs either side of a hit, pulsing with each beat"""
    if a <= 0:
        return
    col = col or GOLD
    ph = (lf % period) / period
    for sd in (-1, 1):
        for j in range(3):
            r = (90 + 34 * j + 40 * ph) * s
            ctx.new_path(); ctx.arc(x, y, r, (0 if sd > 0 else math.pi) - 0.6, (0 if sd > 0 else math.pi) + 0.6)
            setc(ctx, col[:3] + ((0.95 - 0.28 * j) * a * (1 - 0.6 * ph),)); ctx.set_line_width((10 - 2 * j) * s); ctx.stroke()


def drum(ctx, x, y, s=1.0, hit=0.0, pillow=False):
    """toy drum, (x, y) = centre of the top skin"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rect_r(ctx, -88, 0, 176, 120, 18); fl(ctx, RED, 5)
    ctx.new_path()
    for j in range(7):   # gold zig-zag cord
        ctx.line_to(-80 + j * 26.6, 18 if j % 2 == 0 else 100)
    setc(ctx, GOLD); ctx.set_line_width(8); ctx.stroke()
    rect_r(ctx, -94, -6, 188, 22, 10); fl(ctx, WHITE, 4)
    rect_r(ctx, -94, 106, 188, 22, 10); fl(ctx, WHITE, 4)
    ellipse(ctx, 0, 0, 92, 26 - 6 * hit); fl(ctx, hx('fff8e8'), 5)
    ellipse(ctx, -24, -4, 30, 7); setc(ctx, (1, 1, 1, 0.7)); ctx.fill()
    if pillow:
        ellipse(ctx, 0, -26, 118, 46); fl(ctx, hx('ffd0e6'), 5)
        ellipse(ctx, -30, -36, 40, 12); setc(ctx, (1, 1, 1, 0.6)); ctx.fill()
        for sx in (-110, 110):
            ellipse(ctx, sx, -26, 14, 14); fl(ctx, hx('ffd0e6'), 3)
    ctx.restore()


def stick(ctx, x0, y0, x1, y1, col=None, cane=False, w=10):
    if cane:   # candy cane: white with red stripes and a hook at the hand end
        ctx.new_path(); ctx.move_to(x1, y1); ctx.line_to(x0, y0)
        ctx.arc_negative(x0 - 18, y0, 18, 0, math.pi)
        setc(ctx, INK); ctx.set_line_width(w + 6); ctx.stroke()
        ctx.new_path(); ctx.move_to(x1, y1); ctx.line_to(x0, y0); ctx.arc_negative(x0 - 18, y0, 18, 0, math.pi)
        setc(ctx, WHITE); ctx.set_line_width(w); ctx.stroke()
        ctx.new_path(); ctx.move_to(x1, y1); ctx.line_to(x0, y0); ctx.arc_negative(x0 - 18, y0, 18, 0, math.pi)
        setc(ctx, RED); ctx.set_line_width(w); ctx.set_dash([9, 9]); ctx.stroke(); ctx.set_dash([])
        return
    ctx.new_path(); ctx.move_to(x0, y0); ctx.line_to(x1, y1)
    setc(ctx, INK); ctx.set_line_width(w + 6); ctx.stroke()
    ctx.move_to(x0, y0); ctx.line_to(x1, y1); setc(ctx, col or WOOD); ctx.set_line_width(w); ctx.stroke()
    ellipse(ctx, x1, y1, w * 0.95, w * 0.95); fl(ctx, hx('fff2d0'), 3)


def pot(ctx, x, y, s=1.0, a=0.0):
    """cooking pot, (x, y) = centre of the rim"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    for sd in (-1, 1):
        rect_r(ctx, sd * 150 - 30, 10, 60, 24, 10); fl(ctx, INK, 3)
    ctx.new_path(); ctx.move_to(-130, 0); ctx.line_to(-118, 150); ctx.curve_to(-110, 180, 110, 180, 118, 150); ctx.line_to(130, 0)
    ctx.close_path(); fl(ctx, STEEL, 6)
    rect_r(ctx, -90, 30, 26, 110, 12); setc(ctx, (1, 1, 1, 0.6)); ctx.fill()
    ellipse(ctx, 0, 0, 134, 26); fl(ctx, hx('8a93a3'), 5)
    ctx.restore()


def spoon(ctx, x, y, a, s=1.0):
    """wooden spoon held at (x, y) (end of the handle), bowl pointing along angle a"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    rect_r(ctx, -10, -10, 220, 20, 10); fl(ctx, WOOD, 4)
    ellipse(ctx, 250, 0, 50, 34); fl(ctx, WOOD, 5)
    ellipse(ctx, 255, -4, 30, 18); setc(ctx, (0, 0, 0, 0.12)); ctx.fill()
    ctx.restore()


def cbox(ctx, x, y, s=1.0, a=0.0, sq=0.0):
    """big cardboard box, (x, y) = bottom centre"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s * (1 + 0.05 * sq), s * (1 - 0.07 * sq))
    rect_r(ctx, -190, -420, 380, 420, 10); fl(ctx, CARD_B, 7)
    ctx.rectangle(-190, -420, 380, 46); setc(ctx, hx('c48d4a')); ctx.fill()
    rect_r(ctx, -30, -420, 60, 140, 4); setc(ctx, hx('efd29b')); ctx.fill()   # tape
    # 'THIS SIDE UP' arrows
    for sx in (-110, 110):
        poly(ctx, [(sx - 24, -200), (sx + 24, -200), (sx, -250)]); setc(ctx, INK); ctx.fill()
        rect_r(ctx, sx - 7, -202, 14, 40, 3); setc(ctx, INK); ctx.fill()
    ctx.restore()


def gift(ctx, x, y, s=1.0, lid=0.0, lf=0, tag=True):
    """green gift with a gold bow, (x, y) = bottom centre"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rect_r(ctx, -150, -230, 300, 230, 14); fl(ctx, GREEN, 6)
    ctx.rectangle(-22, -230, 44, 230); setc(ctx, GOLD); ctx.fill()
    if tag:
        ctx.save(); ctx.translate(92, -90); ctx.rotate(0.12)
        rect_r(ctx, -70, -34, 140, 68, 10); fl(ctx, WHITE, 4)
        text(ctx, "FOR YOUR", 0, -8, 22, RED, ow=0); text(ctx, "KIDS!", 0, 20, 26, RED, ow=0)
        ctx.restore()
    ctx.save(); ctx.translate(-80 * lid, -230 - 360 * lid + 260 * lid * lid); ctx.rotate(-0.9 * lid)
    rect_r(ctx, -168, -50, 336, 56, 12); fl(ctx, MINT, 6)
    ctx.rectangle(-22, -50, 44, 56); setc(ctx, GOLD); ctx.fill()
    for sd in (-1, 1):
        ellipse(ctx, sd * 44, -68, 48, 26, sd * 0.4); fl(ctx, GOLD, 5)
    ellipse(ctx, 0, -62, 18, 18); fl(ctx, GOLD, 4)
    ctx.restore()
    ctx.restore()


def trumpet(ctx, x, y, s=1.0, a=0.0, lf=0):
    """shiny brass toy trumpet, (x, y) = middle of the tube, bell to the right"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    rect_r(ctx, -200, -14, 300, 28, 14); fl(ctx, BRASS, 5)
    rect_r(ctx, -120, -64, 170, 50, 24); fl(ctx, BRASS, 5)       # loop
    rect_r(ctx, -100, -50, 130, 22, 10); setc(ctx, hx('fff2c4')); ctx.fill()
    for j in range(3):   # valves
        rect_r(ctx, -70 + 36 * j, -100, 22, 50, 6); fl(ctx, BRASS, 4)
        ellipse(ctx, -59 + 36 * j, -104, 16, 8); fl(ctx, hx('fff2c4'), 3)
    ctx.new_path(); ctx.move_to(90, -14); ctx.curve_to(150, -18, 180, -70, 220, -90); ctx.line_to(220, 90)
    ctx.curve_to(180, 70, 150, 18, 90, 14); ctx.close_path(); fl(ctx, BRASS, 6)
    ellipse(ctx, 220, 0, 26, 90); fl(ctx, hx('e0a400'), 5)
    rect_r(ctx, -230, -18, 40, 36, 10); fl(ctx, hx('e0a400'), 4)   # mouthpiece
    ctx.new_path(); ctx.move_to(-150, -6); ctx.line_to(60, -6); setc(ctx, (1, 1, 1, 0.7)); ctx.set_line_width(6); ctx.stroke()
    ctx.restore()
    sparkle(ctx, x + 180 * s, y - 120 * s, 22 + 6 * math.sin(lf * 0.7), WHITE)
    sparkle(ctx, x - 160 * s, y - 100 * s, 16 + 5 * math.sin(lf * 0.9 + 1), YEL)


def canes_on_tree(ctx, n=2):
    for j in range(n):
        cx, cy = TREEX - 20 + 70 * j, GND - 330 + 50 * j
        stick(ctx, cx, cy, cx, cy + 70, cane=True, w=8)


# ------------------------------------------------------------------ people
def person(ctx, ch, k, x, lf, seed, eye, mouth, p=None, f_=1, g=GND):
    br = breathe(lf, seed)
    q = dict(eye=blink(eye, lf, seed), mouth=mouth, torso=br['torso'], head=br['head'], lsh=14, lel=-10, rsh=14, rel=-10)
    q.update(p or {})
    return A.stand(ctx, ch, x, k, P(**q), f_, g)


EARS = dict(rsh=150, rel=-150, lsh=150, lel=-150)


def kid(ctx, lf, eye='normal', mouth='flat', p=None, x=KIDX, f_=1, g=GND):
    return person(ctx, KID, KK, x, lf, 2, eye, mouth, p, f_, g)


def mom(ctx, lf, eye='closed', mouth='wavy', p=None, x=MOMX, f_=-1, g=GND):
    return person(ctx, MOM, KM, x, lf, 4, eye, mouth, p, f_, g)


def dad(ctx, lf, eye='glare', mouth='flat', p=None, x=DADX, f_=-1, g=GND, k=KD):
    return person(ctx, DADC, k, x, lf, 1, eye, mouth, p, f_, g)


def uncle(ctx, lf, eye='happy', mouth='grin', p=None, x=2150, f_=-1, g=GND):
    return person(ctx, UNC, KU, x, lf, 6, eye, mouth, p, f_, g)


def beat(lf, sp=0.55):
    return math.sin(lf * sp)


def drummer(ctx, lf, x=KIDX, eye='happy', mouth='shout', canes=False, pillow=False, playing=True, g=GND, f_=1):
    """kid with the drum strapped on, banging away; returns body"""
    b = beat(lf) if playing else 0.0
    k = kid(ctx, lf, eye, mouth, dict(rsh=55 + 35 * b, rel=-70, lsh=55 - 35 * b, lel=-70, head=5 * b,
                                     lhip=6 * b, rhip=-6 * b), x=x, f_=f_, g=g - (8 * abs(b) if playing else 0))
    dy = g - 0.9 * 92 * KK - 100 - (8 * abs(b) if playing else 0)
    hit = max(0, b) if playing else 0
    drum(ctx, x + f_ * 6, dy, 0.86, hit, pillow)
    # strap
    ctx.new_path(); ctx.move_to(x - 50, dy + 4); ctx.curve_to(x - 40, dy - 90, x + 40, dy - 90, x + 50, dy + 4)
    setc(ctx, GOLD); ctx.set_line_width(7); ctx.stroke()
    for side, key in ((1, 'front'), (-1, 'back')):
        hx_, hy = k[key]
        tx = x + f_ * 6 + side * 36
        ty = dy - (10 if pillow else 0) - (24 * max(0, side * b) if playing else 0)
        stick(ctx, hx_, hy, tx, ty, cane=canes, w=8)
    if playing and not pillow:
        rings(ctx, x + f_ * 6, dy + 10, lf, 1.0, 1.15)
    return k, (x + f_ * 6, dy)


# ------------------------------------------------------------------ set
def room(ctx, lf, canes=2):
    A.room(ctx, lf)
    canes_on_tree(ctx, canes)


def blurred_room(ctx, cx, cy, z, lf):
    tmp = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    t = cairo.Context(tmp); cam(t, cx, cy, z, 0, 0, lf); room(t, lf)
    tmp.flush()
    a = np.ndarray((H, tmp.get_stride() // 4, 4), np.uint8, tmp.get_data())
    a[...] = cv2.GaussianBlur(a, (0, 0), 14); tmp.mark_dirty()
    ctx.set_source_surface(tmp, 0, 0); ctx.paint()


fg_props = SF.fg_props


def ears_dad(ctx, lf, x=DADX, eye='glare', mouth='wavy'):
    d = dad(ctx, lf, eye, mouth, dict(EARS, head=3 * math.sin(lf * 1.3)), x=x)
    twitch(ctx, d['head'][0] + d['R'] * 0.2, d['head'][1] - d['R'] * 0.25, lf, 0.8)
    sweat(ctx, d['head'][0] - d['R'] * 0.95, d['head'][1] - d['R'] * 0.4, lf, 0.8)
    return d


# ------------------------------------------------------------------ shot 1: hook
HOOKCAM = (1400, 1330, 0.98)


def hook_scene(ctx, lf):
    room(ctx, lf)
    mom(ctx, lf, 'closed', 'wavy', dict(EARS, head=4 * math.sin(lf * 0.9)))
    ears_dad(ctx, lf)
    drummer(ctx, lf * 1.3)


def s1(ctx, f, lf=None):
    lf = f if lf is None else lf
    z = HOOKCAM[2] + 0.05 * eio(pop(lf, 0, 60))
    cam_ = (HOOKCAM[0], HOOKCAM[1], z)
    ctx.save(); cam(ctx, *cam_, 0, shake_at(lf, [0], 6, 8), f)
    hook_scene(ctx, lf)
    ctx.restore()
    card(ctx, 'p1', f, -6 if lf == f else f - lf - 6)
    t = 1 if lf == f else pop(lf, 0, 3)
    label(ctx, "*BOOM! BOOM! BOOM!*", 540, 1440, 110, GOLD, -0.03, t)
    return cam_


# ------------------------------------------------------------------ shot 2: low-angle Dutch - #1 THE PILLOW
PIL2, POT2 = 26, 58


def s2(ctx, f):
    c = f - 60   # 0..89
    cam_ = (1340, 1400, 1.16 + 0.04 * c / 90)
    ctx.save(); cam(ctx, *cam_, -6, shake_at(c, [PIL2], 5, 6), f, sy=H / 2 + 80)
    room(ctx, c)
    if c < PIL2:   # smug Dad holding a pillow
        u = spring(c, 2, 7)
        d = dad(ctx, c, 'smug', 'grin', dict(rsh=lerp(30, 110, u), rel=lerp(-20, -80, u), lsh=20, lel=-20, head=-4), x=1480)
        ellipse(ctx, d['front'][0] - 30, d['front'][1] - 20, 90, 40); fl(ctx, hx('ffd0e6'), 5)
        sparkle(ctx, d['head'][0] - d['R'] * 1.2, d['head'][1] - d['R'] * 0.9, 20 + 5 * math.sin(c * 0.6), GOLD)
        drummer(ctx, c * 1.3, eye='happy', mouth='shout')
    elif c < POT2:
        d = dad(ctx, c, 'happy', 'smile', dict(rsh=20, rel=-20, lsh=150, lel=-160, head=6), x=1480)   # wipes his brow
        drummer(ctx, c * 0.9, eye='flat', mouth='flat', pillow=True)
    else:   # the kid swings a pot + spoon out from behind his back
        d = dad(ctx, c, 'shock', 'o', dict(rsh=40, rel=-60, lsh=40, lel=-60, head=-4), x=1480)
        u = spring(c, POT2, 7)
        k, dp = drummer(ctx, c, eye='smug', mouth='grin', pillow=True, playing=False)
        pot(ctx, k['back'][0] - 30, lerp(k['back'][1] + 60, k['back'][1] - 120, u), 0.42, -0.2)
        spoon(ctx, k['front'][0], k['front'][1], lerp(1.2, -1.9, u), 0.5)
        sparkle(ctx, k['head'][0] + k['R'] * 1.4, k['head'][1] - k['R'], 24, YEL)
    ctx.restore()
    label(ctx, "#1: THE PILLOW", 540, 340, 92, WHITE, 0.03, pop(c, 0, 4))
    if c < PIL2:
        label2(ctx, "\"Drum?", "EASY.\"", WHITE, pop(c, 3, 6), 130, col2=GOLD, y=1430)
    elif c < POT2:
        label(ctx, "*pff... pff...*", 540, 1440, 120, PINK, -0.03, pop(c, PIL2, PIL2 + 3))
    else:
        label(ctx, "*ding!*", 540, 1440, 150, YEL, 0.03, pop(c, POT2, POT2 + 3))
    return cam_


# ------------------------------------------------------------------ shot 3: macro insert - the pot
LOUD3 = 34


def s3(ctx, f):
    c = f - 150   # 0..64
    blurred_room(ctx, 1150, 1300, 1.9, c)
    b = beat(c, 0.9)
    ctx.save(); cam(ctx, 540, 960, 1.0 + 0.05 * c / 65, 3, shake_at(c, [0, LOUD3], 8, 8) + (6 * max(0, b) if c >= LOUD3 else 0), f)
    pot(ctx, 540, 1150, 2.3, -0.05)
    rings(ctx, 540, 1110, c * 1.6, 1.0, 2.6 if c >= LOUD3 else 2.0, ORANGE if c >= LOUD3 else GOLD, 9)
    for sd, ph in ((1, 0.0), (-1, math.pi)):
        sw = max(0, math.sin(c * 0.9 + ph))
        x0, y0 = 540 + sd * 470, 520
        a0 = math.atan2(1090 - y0, 540 + sd * 70 - x0)
        spoon(ctx, x0, y0, a0 + sd * 0.45 * sw, 1.55)
    ctx.restore()
    if c >= LOUD3 + 4:
        life.react_bubble(ctx, DADC, P(eye='closed', mouth='shout', **EARS), c, LOUD3 + 6, x=230, y=640, r=105, ring=GREEN)
    if c < LOUD3:
        label(ctx, "*CLANG! CLANG!*", 540, 1460, 124, ORANGE, -0.03, pop(c, 1, 4))
    else:
        label(ctx, "\"...LOUDER.\"", 540, 1460, 140, WHITE, 0.03, pop(c, LOUD3, LOUD3 + 3))
    return (540, 960, 1.0)


# ------------------------------------------------------------------ shot 4: wide - #2 THE STICKS -> candy canes
SNAP4, BOOM4 = 36, 60


def s4(ctx, f):
    c = f - 215   # 0..99
    cam_ = (700, 1300, 0.88 + 0.03 * c / 100)
    ctx.save(); cam(ctx, *cam_, 2, shake_at(c, [BOOM4], 6, 7), f)
    room(ctx, c, 2 if c < SNAP4 else 0)
    # Dad holding the sticks high
    smug = c < BOOM4
    d = dad(ctx, c, 'smug' if smug else 'shock', 'grin' if smug else 'o',
            dict(rsh=100, rel=-20, lsh=100, lel=-20, head=-4) if smug else dict(EARS), x=1000)
    if smug:
        for key in ('front', 'back'):
            hx_, hy = d[key]
            stick(ctx, hx_, hy, hx_ + (-50 if key == 'front' else 50), hy - 160, w=9)
    mom(ctx, c, 'closed' if c >= BOOM4 else 'happy', 'wavy' if c >= BOOM4 else 'smile',
        dict(EARS) if c >= BOOM4 else None, x=1400)
    if c < SNAP4:   # kid walks to the tree
        kx = lerp(860, 420, eio(clamp((c - 6) / 24)))
        kid(ctx, c, 'smug', 'flat', dict(lsh=20, lel=-30, rsh=20, rel=-30, lhip=14 * math.sin(c * 0.7), rhip=-14 * math.sin(c * 0.7)), x=kx, f_=-1)
        dk = None
    elif c < BOOM4:   # snapped the canes, holds them up
        u = spring(c, SNAP4, 7)
        k = kid(ctx, c, 'happy', 'grin', dict(rsh=lerp(40, 105, u), rel=-20, lsh=lerp(40, 105, u), lel=-20), x=420, f_=1)
        for key in ('front', 'back'):
            hx_, hy = k[key]
            stick(ctx, hx_, hy, hx_ + (90 if key == 'front' else -90), hy - 70, cane=True, w=8)
        drum(ctx, 470, GND - 120, 0.86, 0)
    else:
        drummer(ctx, c * 1.5, x=430, eye='happy', mouth='shout', canes=True)
    ctx.restore()
    if c >= BOOM4 + 4:
        life.react_bubble(ctx, MOM, P(eye='closed', mouth='wavy', **EARS), c, BOOM4 + 6, x=850, y=640, r=105, ring=PURPLE)
    label(ctx, "#2: THE STICKS", 540, 340, 96, WHITE, -0.03, pop(c, 0, 4))
    if c < SNAP4:
        label2(ctx, "\"NO. MORE.", "STICKS.\"", WHITE, pop(c, 3, 6), 124, col2=GOLD, y=1430)
    elif c < BOOM4:
        label(ctx, "*SNAP! SNAP!*", 540, 1440, 140, RED, 0.03, pop(c, SNAP4, SNAP4 + 3))
    else:
        label(ctx, "*BOOM! BOOM!*", 540, 1440, 150, GOLD, -0.03, pop(c, BOOM4, BOOM4 + 3))
    return cam_


# ------------------------------------------------------------------ shot 5: medium - #3 THE BOX
THUNK5, QUIET5, HOP5 = 14, 20, 44


def s5(ctx, f):
    c = f - 315   # 0..79
    cam_ = (1290, 1300, 1.04 + 0.03 * c / 80)
    ctx.save(); cam(ctx, *cam_, 0, shake_at(c, [THUNK5, HOP5], 7, 7), f)
    room(ctx, c)
    hopping = c >= HOP5
    d = dad(ctx, c, ('smug' if c < HOP5 else 'shock') if c >= QUIET5 else 'glare',
            ('smile' if c < HOP5 else 'o') if c >= QUIET5 else 'flat',
            dict(rsh=150, rel=-160, lsh=20, lel=-20, head=6) if QUIET5 <= c < HOP5 else
            (dict(EARS) if hopping else dict(rsh=160, rel=-10, lsh=160, lel=-10, head=-8)), x=1500)
    if c < THUNK5:   # the kid drums, the box comes down from above
        drummer(ctx, c * 1.4, x=1150)
        u = clamp(c / THUNK5) ** 2
        cbox(ctx, 1150, lerp(GND - 520, GND + 10, u), 0.95)
    else:
        b = max(0, beat(c * 1.4)) if hopping else 0.0
        sq = spring(c, THUNK5, 8) * (1 - clamp((c - THUNK5) / 14)) if c < HOP5 else 0.0
        cbox(ctx, 1150, GND + 10 - 46 * b, 0.95, 0.06 * math.sin(c * 0.8) * (1 if hopping else 0), sq)
        if hopping:
            rings(ctx, 1150, GND - 200, c * 1.4, 1.0, 1.4)
    if c >= HOP5 + 4:
        twitch(ctx, d['head'][0] + d['R'] * 0.2, d['head'][1] - d['R'] * 0.25, c, 0.9)
    ctx.restore()
    label(ctx, "#3: THE BOX", 540, 340, 96, WHITE, 0.03, pop(c, 0, 4))
    if c < QUIET5:
        label(ctx, "*THUNK!*", 540, 1440, 170, ORANGE, 0.03, pop(c, THUNK5, THUNK5 + 3))
    elif c < HOP5:
        label(ctx, "\"...quiet.\"", 540, 1440, 140, WHITE, -0.03, pop(c, QUIET5, QUIET5 + 3))
    else:
        label(ctx, "*BOOM! BOOM!*", 540, 1440, 150, GOLD, 0.03, pop(c, HOP5, HOP5 + 3))
    return cam_


# ------------------------------------------------------------------ shot 6: close-up - Dad loses it
SHOUT6 = 6


def s6(ctx, f):
    c = f - 395   # 0..54
    blurred_room(ctx, 1450, 1200, 1.8, c)
    ctx.save(); cam(ctx, 540, 960, 1.02 + 0.06 * c / 55, 0, shake_at(c, [SHOUT6], 8, 10), f)
    sh = c >= SHOUT6
    rect_r(ctx, 540 - 50, 1080, 100, 140, 20); fl(ctx, DADC['skin'], 6)
    rect_r(ctx, 540 - 320, 1180, 640, 1000, 220); fl(ctx, DADC['shirt'], 7)
    hd = 5 * math.sin(c * 1.4) if sh else 0
    face(ctx, DADC, P(eye='glare' if sh else 'closed', mouth='shout' if sh else 'wavy', head=hd), 540, 960, 205, 0, -1)
    rings(ctx, 540, 960, c * 1.4, 0.5, 2.6, GOLD)
    ctx.restore()
    if sh:
        twitch(ctx, 330, 720, c, 1.3)
        sweat(ctx, 780, 760, c, 1.3)
        label2(ctx, "\"WHO GAVE HIM...", "THAT?!\"", WHITE, pop(c, SHOUT6, SHOUT6 + 3), 118, col2=RED, y=1440)
    else:
        label(ctx, "*BOOM!*", 540, 1460, 140, GOLD, 0.03, pop(c, 0, 3))
    return (540, 960, 1.0)


# ------------------------------------------------------------------ shot 7: wide - Uncle laughs -> Dad's gift
GIVE7, RIP7 = 34, 76


def s7(ctx, f):
    c = f - 450   # 0..94
    cam_ = (1800, 1330, 0.94 + 0.04 * c / 95)
    ctx.save(); cam(ctx, *cam_, 0, shake_at(c, [RIP7], 5, 6), f)
    room(ctx, c)
    # the kid drumming in the background
    drummer(ctx, c * 1.2, x=1250, eye='happy', mouth='grin')
    ripped = c >= RIP7
    laugh = c < GIVE7
    u = uncle(ctx, c, 'happy' if laugh else ('shock' if ripped else 'normal'), 'grin' if laugh else ('o' if ripped else 'smile'),
              dict(rsh=150, rel=-40 + 20 * math.sin(c * 0.6), lsh=20, lel=-30, head=5 * math.sin(c * 0.9)) if laugh
              else dict(rsh=70, rel=-60, lsh=70, lel=-60, head=-4), x=2100)
    # Dad strolls in with the gift
    w = eio(clamp((c - 8) / 22))
    walk = 16 * math.sin(c * 0.6) * (1 - w)
    d = dad(ctx, c, 'smug', 'grin', dict(rsh=70, rel=-70, lsh=70, lel=-70, lhip=walk, rhip=-walk, head=-4), x=lerp(1450, 1720, w), f_=1)
    if c < GIVE7:
        gift(ctx, d['front'][0] + 40, d['front'][1] + 90, 0.55, 0, c)
    else:
        lid = spring(c, RIP7, 6) if ripped else 0.0
        gift(ctx, 1950, GND + 30, 0.62, lid, c)
        if ripped:
            rays(ctx, 1950, GND - 140, 40, 200, pop(c, RIP7, RIP7 + 4), YEL, 0.5)
            trumpet(ctx, 1950, lerp(GND - 30, GND - 200, spring(c, RIP7, 7)), 0.45, -0.3, c)
    ctx.restore()
    if laugh:
        label2(ctx, "UNCLE: \"HA HA!", "You're WELCOME!\"", WHITE, pop(c, 2, 5), 104, col2=GOLD, y=1430)
    elif not ripped:
        label2(ctx, "DAD: \"And THIS...", "...is for YOUR kids!\"", WHITE, pop(c, GIVE7, GIVE7 + 3), 100, col2=GREEN, y=1430)
    else:
        label(ctx, "*RRRIP!*", 540, 1440, 170, RED, 0.03, pop(c, RIP7, RIP7 + 3))
    return cam_


# ------------------------------------------------------------------ shot 8: medium - the trumpet (twist) -> loop
CARD8, MERRY8 = 6, 40


def s8(ctx, f):
    c = f - 545   # 0..69
    cam_ = (2020, 1320, 1.1 + 0.05 * eio(clamp(c / 60)))
    ctx.save(); cam(ctx, *cam_, -3, shake_at(c, [0], 5, 6), f, sy=H / 2 + 40)
    room(ctx, c)
    d = dad(ctx, c, 'smug', 'grin', dict(rsh=150, rel=-160, lsh=150, lel=-160, head=4 * math.sin(c * 0.5)) if c >= MERRY8
            else dict(rsh=60, rel=-90, lsh=20, lel=-20, head=-4), x=1800, f_=1)
    u = uncle(ctx, c, 'shock', 'wavy', dict(rsh=95, rel=-40, lsh=95, lel=-40, head=3 * math.sin(c * 1.1)), x=2230)
    hx_, hy = u['front']
    trumpet(ctx, (hx_ + u['back'][0]) / 2 - 30, hy - 30, 0.62, -0.15, c)
    sweat(ctx, u['head'][0] + u['R'] * 0.9, u['head'][1] - u['R'] * 0.4, c, 1.0)
    ctx.restore()
    card(ctx, 'p2', c, CARD8)
    if c < MERRY8:
        label(ctx, "\"...a TRUMPET?!\"", 540, 1440, 130, GOLD, -0.03, pop(c, 1, 4))
    else:
        label(ctx, "\"MERRY CHRISTMAS!\"", 540, 1440, 120, GREEN, 0.03, pop(c, MERRY8, MERRY8 + 3))
    return cam_


def s_loop(ctx, f):
    return s1(ctx, f, f - 615 + 2)


SHOTS = [(0, s1), (60, s2), (150, s3), (215, s4), (315, s5), (395, s6), (450, s7), (545, s8), (615, s_loop)]
CUTS = [60, 150, 215, 315, 395, 450, 545, 615]
FG = (s1, s4, s7, s_loop)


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
    elif sys.argv[1] == 'chunk':   # chunk <out.mp4> <f0> <f1>  (video only, for parallel rendering)
        f0, f1 = int(sys.argv[3]), int(sys.argv[4])
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", "30", "-i", "-",
                              "-c:v", "libx264", "-profile:v", "high", "-level", "4.2", "-preset", "medium", "-crf", "17",
                              "-pix_fmt", "yuv420p", "-g", "30", sys.argv[2]], stdin=subprocess.PIPE)
        for f in range(f0, f1):
            p.stdin.write(bytes(render1(f).get_data()))
        p.stdin.close(); p.wait()
    else:
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", "30", "-i", "-",
                              "-i", "out/uncle_drum_audio.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-profile:v", "high", "-level", "4.2",
                              "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-g", "30", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                              "-shortest", "-movflags", "+faststart", sys.argv[2]], stdin=subprocess.PIPE)
        for f in range(N):
            p.stdin.write(bytes(render1(f).get_data()))
        p.stdin.close(); p.wait()
