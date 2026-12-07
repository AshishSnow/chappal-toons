"""'WE HAVE FOOD AT HOME'. Original, general-audience comedy short, 22s (cosy winter-evening kitchen).
Shape (winners in the 02:00 UTC / 07:30 IST slot: 'Santa is WATCHING... works on DAD too' 1169, 'Mom on the phone...
Mom does it too' 1119, loose tooth 1117): the kid escalates 3x -> twist: the PARENT secretly does the exact thing she
said no to -> the kid throws her own line back.
Hook:   kitchen medium: the kid on his knees-ish, arms up, teary sparkle eyes, waving a crayon PIZZA drawing; Mom by the
        OPEN fridge (one sad pickle inside), smug finger up. "But I'm STARVING!!" + caption 'WE HAVE FOOD AT HOME:'
Beat 1: medium #1 PUPPY EYES "Pizza? Pleeease?" -> Mom "We have food at HOME." -> *creak* fridge -> ONE pickle
        -> "...a PICKLE?"
Beat 2: low-angle Dutch #2 THE SIGN *FWIP!* "WILL DO CHORES 4 PIZZA" -> Mom holds up grey meatloaf (TUESDAY tag, stink
        lines, a fly) -> "EW."
Beat 3: wide #3 THE FAINT "...too... WEAK..." -> *THUD!* flat on the floor (cat '!')
Insert: macro: a big plate, Mom's fork drops ONE pea *plink.* "DINNER." (kid bubble shock)
Close-up (the one face shot): kid "ONE. PEA?!" (shout)
Medium: *DING DONG!* -> kid *ZOOM!* to the door -> a red sleeve hands a pizza box, tag "FOR: MOM" -> "For... MOM?!"
        Mom sweating behind him with cash. PLOT TWIST: MOM ORDERED PIZZA.
End:    Mom *SNATCH!* "This is for... GROWN-UPS." -> kid, arms crossed, holds up the pickle jar: "We have food at HOME."
        -> Mom twitch "...fair." -> hook loop."""
from eng3 import *
import doodle, sys, subprocess, random
import numpy as np, cv2
from doodle import INK, fl, ink, draw
from scenes6 import pop, sparkle, shake_at
from scenes32 import label, rect_r, face, rays
from scenes48 import label2
from scenes58 import sweat, twitch
import scenes144 as S
import scenes84
from scenes84 import FLOOR, GND
import scenes13
from scenes13 import card as _card13
import life
from life import blink, spring, breathe

_F = S._F
cam = S.cam
eio = S.eio

RED = hx('ff3b5c'); PINK = hx('ff5fa8'); ORANGE = hx('ff8a1f'); PURPLE = hx('8a3cff'); GREEN = hx('22b45a')
BLUE = hx('1f8bff'); YEL = hx('fff27a'); GOLD = hx('ffc93c'); WHITE = (1, 1, 1); CYAN = hx('7fe3ff'); MINT = hx('3fd6a0')
KRAFT = hx('e0b27a'); KRAFT_D = hx('b9844c'); PICK = hx('7cbf3a'); LOAF = hx('9a8a7a')
KID = S.KID
MOM = S.MOM
N = 660
KM, KK = 1.08, 0.98
MOMX, KIDX = 580, 1010
FX0, FX1, FY0, FY1 = 120, 400, 820, 1580      # fridge box (from the kitchen set)

CAPS = {'p1': [[("WE HAVE", OUT)], [("FOOD AT HOME:", ORANGE)]],
        'p2': [[("PLOT TWIST:", RED)], [("MOM ORDERED ", OUT), ("PIZZA.", ORANGE)]]}
scenes13.CAPS = CAPS
card = _card13


# ------------------------------------------------------------------ props
def pickle_jar(ctx, x, y, s=1.0, a=0.0):
    """(x,y) bottom centre"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    rect_r(ctx, -46, -130, 92, 130, 20); fl(ctx, (0.82, 0.95, 0.8), 5)
    ctx.save(); rect_r(ctx, -42, -100, 84, 98, 16); ctx.clip()
    ctx.rectangle(-50, -100, 100, 110); setc(ctx, (0.75, 0.9, 0.55, 0.7)); ctx.fill()
    ctx.restore()
    ellipse(ctx, 0, -50, 16, 42, 0.15); fl(ctx, PICK, 4)          # the ONE pickle
    for j in range(4):
        ellipse(ctx, -6 + 8 * (j % 2), -80 + 20 * j, 3, 3); setc(ctx, hx('4f8a2a')); ctx.fill()
    rect_r(ctx, -50, -150, 100, 26, 8); fl(ctx, RED, 4)
    ellipse(ctx, -24, -80, 7, 24); setc(ctx, (1, 1, 1, 0.6)); ctx.fill()
    ctx.restore()


def meatloaf(ctx, x, y, lf, s=1.0):
    """grey leftover on a dish; (x,y) dish centre"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ellipse(ctx, 0, 10, 120, 26); fl(ctx, WHITE, 5)
    rect_r(ctx, -86, -76, 172, 84, 30); fl(ctx, LOAF, 5)
    for j in range(5):
        ellipse(ctx, -60 + 30 * j, -40 + 10 * (j % 2), 8, 5); setc(ctx, hx('7a6a5a')); ctx.fill()
    # sticky tag
    ctx.save(); ctx.translate(40, -96); ctx.rotate(0.12)
    ctx.rectangle(-70, -26, 140, 50); fl(ctx, YEL, 4)
    text(ctx, "TUESDAY", 0, 10, 28, RED, ow=0)
    ctx.restore()
    for j in range(3):   # stink lines
        ph = (lf * 0.05 + j / 3) % 1
        ctx.new_path(); ctx.move_to(-60 + 50 * j, -100 - 80 * ph)
        ctx.curve_to(-80 + 50 * j, -130 - 80 * ph, -40 + 50 * j, -150 - 80 * ph, -60 + 50 * j, -180 - 80 * ph)
        setc(ctx, (0.45, 0.7, 0.3, 0.8 * (1 - ph))); ctx.set_line_width(8); ctx.stroke()
    # a little fly
    fx_, fy_ = -40 + 60 * math.sin(lf * 0.3), -170 + 30 * math.sin(lf * 0.47)
    ellipse(ctx, fx_, fy_, 9, 7); setc(ctx, INK); ctx.fill()
    for sd in (-1, 1):
        ellipse(ctx, fx_ + sd * 8, fy_ - 8, 8, 5, sd * 0.5); setc(ctx, (1, 1, 1, 0.8)); ctx.fill()
    ctx.restore()


def pizza_box(ctx, x, y, s=1.0, a=0.0, open_=0.0, tag=True, lf=0):
    """(x,y) box centre; open_ lifts the lid"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    poly(ctx, [(-150, 0), (150, 0), (170, 40), (-130, 40)]); fl(ctx, KRAFT_D, 5)
    poly(ctx, [(-150, -30), (150, -30), (150, 10), (-150, 10)]); fl(ctx, KRAFT, 5)
    if open_ > 0:
        ellipse(ctx, 0, -34, 140, 26); fl(ctx, hx('ffcf5a'), 4)
        for (px, py) in ((-70, -36), (-10, -30), (50, -38), (20, -44), (-40, -44)):
            ellipse(ctx, px, py, 18, 7); setc(ctx, RED); ctx.fill()
        lift = 170 * open_
        poly(ctx, [(-150, -30), (150, -30), (140, -30 - lift), (-140, -30 - lift)]); fl(ctx, KRAFT, 5)
        for j in range(3):
            ph = (lf * 0.04 + j / 3) % 1
            ellipse(ctx, -60 + 60 * j, -70 - 120 * ph, 14 + 16 * ph, 10 + 10 * ph); setc(ctx, (1, 1, 1, 0.6 * (1 - ph))); ctx.fill()
    else:
        poly(ctx, [(-150, -30), (150, -30), (130, -60), (-130, -60)]); fl(ctx, hx('f0c48a'), 5)
        # a plain heart doodle on the lid (no logo)
        ctx.new_path(); ctx.move_to(0, -38); ctx.curve_to(-30, -50, -16, -66, 0, -56); ctx.curve_to(16, -66, 30, -50, 0, -38)
        setc(ctx, RED); ctx.fill()
    if tag:
        ctx.save(); ctx.translate(90, -6); ctx.rotate(-0.06)
        ctx.rectangle(-78, -28, 156, 56); fl(ctx, WHITE, 4)
        text(ctx, "FOR: MOM", 0, 10, 30, RED, ow=0)
        ctx.restore()
    ctx.restore()


def pizza_drawing(ctx, x, y, s=1.0, a=0.0):
    """crayon pizza on paper; (x,y) centre"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    ctx.rectangle(-90, -100, 180, 200); fl(ctx, WHITE, 5)
    poly(ctx, [(0, 70), (-62, -60), (62, -60)]); fl(ctx, hx('ffcf5a'), 4)
    ctx.new_path(); ctx.arc(0, -60, 62, math.pi, 2 * math.pi); setc(ctx, KRAFT_D); ctx.set_line_width(14); ctx.stroke()
    for (px, py) in ((-20, -30), (18, -20), (0, 20)):
        ellipse(ctx, px, py, 12, 12); setc(ctx, RED); ctx.fill()
    for j in range(3):
        sparkle(ctx, -70 + 70 * j, -84 + 8 * j, 10, PINK)
    ctx.restore()


def sign(ctx, x, y, s=1.0, a=0.0):
    """cardboard sign; (x,y) centre"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    rect_r(ctx, -10, 60, 20, 200, 6); fl(ctx, hx('a0603a'), 4)
    rect_r(ctx, -200, -110, 400, 190, 10); fl(ctx, KRAFT, 6)
    text(ctx, "WILL DO", 0, -50, 50, hx('3a2a2a'), ow=0)
    text(ctx, "CHORES", 0, 4, 50, hx('3a2a2a'), ow=0)
    text(ctx, "4 PIZZA!", 0, 60, 54, RED, ow=0)
    ctx.restore()


def pea_plate(ctx, x, y, s, peas=1, roll=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ellipse(ctx, 0, 0, 300, 90); fl(ctx, WHITE, 6)
    ellipse(ctx, 0, -4, 220, 60); setc(ctx, hx('e8f4ff')); ctx.fill()
    for j in range(peas):
        px = 30 * roll * math.sin(roll * 3)
        ellipse(ctx, px, -16, 22, 21); fl(ctx, hx('6fcf3a'), 4)
        ellipse(ctx, px - 7, -24, 7, 5); setc(ctx, (1, 1, 1, 0.7)); ctx.fill()
    ctx.restore()


def fridge_open(ctx, lf, items=('pickle',), glow=1.0):
    """open fridge: lit interior + door swung open to the right"""
    rect_r(ctx, FX0 + 14, FY0 + 14, FX1 - FX0 - 28, FY1 - FY0 - 28, 20); fl(ctx, hx('fffbe8'), 5)
    for yy in (1000, 1180, 1360):
        ctx.rectangle(FX0 + 20, yy, FX1 - FX0 - 40, 10); setc(ctx, hx('bfe6ff')); ctx.fill()
    ctx.move_to(FX0 + 20, 1080); ctx.line_to(FX1 - 20, 1080); ink(ctx, 4); ctx.stroke()
    if 'pickle' in items:
        pickle_jar(ctx, 260, 1180, 0.8)
    if 'ice' in items:
        rect_r(ctx, 200, 1336, 50, 24, 6); fl(ctx, hx('d8f3ff'), 3)
    # light rays
    if glow > 0:
        g = cairo.RadialGradient(260, 1100, 20, 260, 1100, 420)
        g.add_color_stop_rgba(0, 1, 0.97, 0.75, 0.45 * glow); g.add_color_stop_rgba(1, 1, 0.97, 0.75, 0)
        ctx.set_source(g); ctx.arc(260, 1100, 420, 0, 2 * math.pi); ctx.fill()
    # door (swung open, seen edge-on-ish)
    poly(ctx, [(FX1, FY0), (FX1 + 110, FY0 - 40), (FX1 + 110, FY1 + 30), (FX1, FY1)]); fl(ctx, hx('dff3ff'), 6)
    for yy in (1040, 1260):
        ctx.rectangle(FX1 + 16, yy, 80, 10); setc(ctx, hx('bfe6ff')); ctx.fill()
    ellipse(ctx, FX1 + 70, FY0 + 60, 12, 12); fl(ctx, GOLD, 3)


def world(ctx, lf, fridge=None, cat_alarm=0.0):
    S.world(ctx, lf, cat_alarm)
    if fridge is not None:
        fridge_open(ctx, lf, fridge)


fg_props = S.fg_props


def blurred(ctx, cx, cy, z, lf, fridge=('ice',)):
    tmp = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    t = cairo.Context(tmp); cam(t, cx, cy, z, 0, 0, lf); world(t, lf, fridge)
    tmp.flush()
    a = np.ndarray((H, tmp.get_stride() // 4, 4), np.uint8, tmp.get_data())
    a[...] = cv2.GaussianBlur(a, (0, 0), 14); tmp.mark_dirty()
    ctx.set_source_surface(tmp, 0, 0); ctx.paint()


# ------------------------------------------------------------------ people
stand = S.stand


def kid(ctx, lf, eye='normal', mouth='smile', p=None, x=KIDX, f_=-1, g=GND):
    br = breathe(lf, 2)
    q = dict(eye=blink(eye, lf, 2), mouth=mouth, torso=br['torso'], head=br['head'] - 3, lsh=30, lel=-60, rsh=40, rel=-60)
    q.update(p or {})
    return stand(ctx, KID, x, KK, P(**q), f_, g)


def mom(ctx, lf, eye='happy', mouth='smile', p=None, x=MOMX, f_=1):
    br = breathe(lf, 4)
    q = dict(eye=blink(eye, lf, 4), mouth=mouth, torso=br['torso'], head=br['head'] - 2, lsh=14, lel=-20, rsh=40, rel=-30)
    q.update(p or {})
    return stand(ctx, MOM, x, KM, P(**q), f_)


def tears(ctx, d, lf, s=1.0):
    hx_, hy = d['head']; R = d['R']
    for sd in (-1, 1):
        for j in range(2):
            ph = (lf * 0.06 + j / 2 + (sd + 1) * 0.13) % 1
            ellipse(ctx, hx_ + sd * R * (0.55 + 0.25 * ph), hy + R * (0.05 + 0.9 * ph), 9 * s, 13 * s); fl(ctx, CYAN, 3)


def beg(ctx, lf, x=KIDX, eye='sparkle', mouth='wavy', hold=True):
    """pleading: both arms up, bouncing, waving the pizza drawing"""
    bob = 6 * math.sin(lf * 0.7)
    d = kid(ctx, lf, eye, mouth, x=x, p=dict(rsh=150 + 12 * math.sin(lf * 0.9), rel=-30, lsh=150 - 12 * math.sin(lf * 0.9), lel=-30,
                                            head=-8 + bob * 0.5, torso=-3))
    if hold:
        hx_, hy = d['front']
        pizza_drawing(ctx, d['head'][0] - d['R'] * 1.3, d['head'][1] - d['R'] * 1.25, 0.7, 0.12 * math.sin(lf * 0.9))
    return d


# ------------------------------------------------------------------ shot 1: hook
HOOKCAM = (800, 1180, 1.02)


def hook_scene(ctx, lf):
    world(ctx, lf, ('pickle',))
    m = mom(ctx, lf, 'smug', 'grin', p=dict(rsh=150, rel=10, lsh=-60, lel=-20, torso=-4, head=6))
    d = beg(ctx, lf)
    tears(ctx, d, lf)
    return d, m


def s1(ctx, f, lf=None):
    lf = f if lf is None else lf
    z = HOOKCAM[2] + 0.04 * eio(pop(lf, 0, 60))
    cam_ = (HOOKCAM[0], HOOKCAM[1], z)
    ctx.save(); cam(ctx, *cam_, 0, shake_at(lf, [0], 5, 8), f)
    hook_scene(ctx, lf)
    ctx.restore()
    card(ctx, 'p1', f, -6 if lf == f else f - lf - 6)
    t = 1 if lf == f else pop(lf, 0, 3)
    label2(ctx, "\"But I'm", "STARVING!!\"", WHITE, t, 130, col2=GOLD, y=1440)
    return cam_


# ------------------------------------------------------------------ shot 2: medium - #1 PUPPY EYES
ASK2, HOME2, OPEN2, PICK2 = 4, 26, 46, 64


def s2(ctx, f):
    c = f - 60   # 0..89
    cam_ = (800, 1170, 1.12 + 0.04 * c / 90)
    ctx.save(); cam(ctx, *cam_, 0, shake_at(c, [OPEN2], 3, 5), f)
    opened = c >= OPEN2
    world(ctx, c, ('ice',) if opened else None)
    turn = c >= OPEN2 - 6
    m = mom(ctx, c, 'smug' if c >= HOME2 else 'normal', 'smile' if c < HOME2 else 'grin',
            p=dict(rsh=lerp(40, 150, spring(c, OPEN2 - 4, 6)) if turn else 40, rel=10 if turn else -30,
                   lsh=(110 if HOME2 <= c < OPEN2 - 6 else 14), lel=(-150 if HOME2 <= c < OPEN2 - 6 else -20), head=4))
    if c >= PICK2 - 8:
        jx, jy = m['front']
        pickle_jar(ctx, jx + 20, jy + 40, 1.1 * spring(c, PICK2 - 8, 5) + 0.01)
    if c < PICK2:
        d = kid(ctx, c, 'sparkle', 'wavy', p=dict(rsh=60, rel=-120, lsh=60, lel=-120, head=-12 + 3 * math.sin(c * 0.5)))
        for j in range(2):
            sparkle(ctx, d['head'][0] - 70 + 140 * j, d['head'][1] - d['R'] * 1.2 + 10 * math.sin(c * 0.4 + j), 18, GOLD)
    else:
        d = kid(ctx, c, 'shock', 'o', p=dict(rsh=20, rel=-10, lsh=20, lel=-10, head=-4, torso=4))
    ctx.restore()
    label(ctx, "#1", 240, 330, 100, WHITE, 0.03, pop(c, 0, 4))
    label(ctx, "PUPPY EYES", 540, 440, 80, PINK, -0.02, pop(c, 2, 6))
    if c < HOME2:
        label2(ctx, "\"Pizza?", "Pleeease?\"", WHITE, pop(c, ASK2, ASK2 + 3), 120, col2=PINK, y=1440)
    elif c < OPEN2:
        label2(ctx, "\"We have food", "at HOME.\"", WHITE, pop(c, HOME2, HOME2 + 3), 116, col2=GOLD, y=1440)
    elif c < PICK2:
        label(ctx, "*creeeak...*", 540, 1460, 120, CYAN, -0.03, pop(c, OPEN2, OPEN2 + 3))
    else:
        label(ctx, "\"...a PICKLE?\"", 540, 1460, 140, GREEN, 0.03, pop(c, PICK2, PICK2 + 3))
    return cam_


# ------------------------------------------------------------------ shot 3: low-angle Dutch - #2 THE SIGN
FWIP3, LOAF3, EW3 = 4, 30, 58


def s3(ctx, f):
    c = f - 150   # 0..84
    cam_ = (880, 1220, 1.06 + 0.04 * c / 85)
    ctx.save(); cam(ctx, *cam_, -5, shake_at(c, [FWIP3, EW3], 5, 6), f, sy=H / 2 + 60)
    world(ctx, c, ('ice',))
    up = c >= LOAF3
    m = mom(ctx, c, 'happy' if c < LOAF3 else 'smug', 'smile' if c < LOAF3 else 'grin',
            p=dict(rsh=lerp(40, 120, spring(c, LOAF3, 6)) if up else 40, rel=-20 if up else -30, head=4))
    ew = c >= EW3
    d = kid(ctx, c, 'glare' if ew else 'sparkle', 'wavy' if ew else 'grin', x=KIDX + 80,
            p=dict(rsh=lerp(20, 150, spring(c, FWIP3, 5)), rel=-10, lsh=150, lel=-10, head=-6 + (6 * math.sin(c * 0.9) if ew else 0),
                   torso=6 if ew else -2))
    hx_, hy = d['front']
    sign(ctx, hx_ - 30, hy - 230, 0.82 * spring(c, FWIP3, 5) + 0.01, 0.05 * math.sin(c * 0.3) + (0.2 if ew else 0))
    if up:
        mx, my = m['front']
        meatloaf(ctx, mx + 10, my - 60, c, 0.8 * spring(c, LOAF3, 6) + 0.01)
    ctx.restore()
    label(ctx, "#2", 240, 330, 100, WHITE, 0.03, pop(c, 0, 4))
    label(ctx, "THE SIGN", 540, 440, 80, GOLD, -0.02, pop(c, 2, 6))
    if c < LOAF3:
        label(ctx, "*FWIP!*", 540, 1470, 150, ORANGE, -0.03, pop(c, FWIP3, FWIP3 + 3))
    elif c < EW3:
        label2(ctx, "\"Meatloaf from", "TUESDAY.\"", WHITE, pop(c, LOAF3, LOAF3 + 3), 108, col2=GREEN, y=1440)
    else:
        label(ctx, "\"EW.\"", 540, 1460, 180, GREEN, 0.04, pop(c, EW3, EW3 + 3))
    return cam_


# ------------------------------------------------------------------ shot 4: wide - #3 THE FAINT
THUD4 = 34


def s4(ctx, f):
    c = f - 235   # 0..69
    cam_ = (940, 1150, 0.92 + 0.03 * c / 70)
    ctx.save(); cam(ctx, *cam_, 2, shake_at(c, [THUD4], 8, 9), f)
    world(ctx, c, ('ice',), cat_alarm=clamp((c - THUD4) / 5) if c >= THUD4 else 0.0)
    m = mom(ctx, c, 'normal' if c < THUD4 + 8 else 'closed', 'flat' if c < THUD4 + 8 else 'smile',
            p=dict(lsh=60, lel=-110, rsh=60, rel=-110, head=4))   # arms crossed, unbothered
    gx = KIDX + 300
    if c < THUD4:
        sway = -0.12 * math.sin(c * 0.25) * clamp(c / 10)
        ctx.save(); ctx.translate(gx, GND); ctx.rotate(sway); ctx.translate(-gx, -GND)
        d = kid(ctx, c, 'closed', 'wavy', x=gx, p=dict(lsh=-20, lel=-60, rsh=150, rel=60, head=-14, torso=-8))
        ctx.restore()
    else:
        u = spring(c, THUD4 - 6, 4)
        ctx.save(); ctx.translate(gx, GND); ctx.rotate(lerp(-0.12, -math.pi / 2 + 0.05, min(1.0, u))); ctx.translate(-gx, -GND + 40 * u)
        d = kid(ctx, c, 'closed', 'o', x=gx, p=dict(lsh=150, lel=0, rsh=150, rel=0, head=0, torso=0))
        ctx.restore()
        for j in range(4):   # dust puffs
            ph = clamp((c - THUD4) / 14)
            ellipse(ctx, gx + 200 - 120 * j + 30 * ph * (j - 1.5), GND - 10 - 20 * ph, 30 + 30 * ph, 16 + 10 * ph)
            setc(ctx, (1, 1, 1, 0.7 * (1 - ph))); ctx.fill()
    ctx.restore()
    label(ctx, "#3", 240, 330, 100, WHITE, 0.03, pop(c, 0, 4))
    label(ctx, "THE FAINT", 540, 440, 80, CYAN, -0.02, pop(c, 2, 6))
    if c < THUD4:
        label2(ctx, "\"...too...", "WEAK...\"", WHITE, pop(c, 4, 7), 120, col2=CYAN, y=1440)
    else:
        label(ctx, "*THUD!*", 540, 1460, 170, ORANGE, -0.04, pop(c, THUD4, THUD4 + 3))
    return cam_


# ------------------------------------------------------------------ shot 5: macro insert - ONE pea
PLINK5, DIN5 = 14, 32


def s5(ctx, f):
    c = f - 305   # 0..59
    blurred(ctx, 760, 1300, 1.8, c)
    ctx.save(); cam(ctx, 540, 960, 1.0 + 0.05 * c / 60, -2, shake_at(c, [PLINK5], 4, 5), f)
    pea_plate(ctx, 540, 1180, 1.9, 1 if c >= PLINK5 else 0, clamp((c - PLINK5) / 20))
    # fork from the top-left drops the pea
    fy = lerp(700, 1040, eio(clamp(c / PLINK5)))
    if c >= PLINK5:
        fy = lerp(1040, 760, eio(clamp((c - PLINK5) / 10)))
    S.fork(ctx, 120, fy - 380, 480, fy, False)
    if c < PLINK5:
        ellipse(ctx, 540, fy + 30, 22 * 1.9, 21 * 1.9); fl(ctx, hx('6fcf3a'), 4)
    if c >= DIN5:
        sparkle(ctx, 420, 1060, 26, GOLD); sparkle(ctx, 680, 1030, 20, GOLD)
    ctx.restore()
    if c >= DIN5 + 4:
        life.react_bubble(ctx, KID, P(eye='shock', mouth='o', head=3 * math.sin(c * 0.5)), c, DIN5 + 4, x=830, y=640, r=110, ring=ORANGE)
    if c < DIN5:
        label(ctx, "*plink.*", 540, 1460, 130, GREEN, -0.03, pop(c, PLINK5, PLINK5 + 3))
    else:
        label(ctx, "\"DINNER.\"", 540, 1460, 160, WHITE, 0.03, pop(c, DIN5, DIN5 + 3))
    return (540, 960, 1.0)


# ------------------------------------------------------------------ shot 6: close-up kid - ONE PEA?!
SHOUT6 = 10


def s6(ctx, f):
    c = f - 365   # 0..54
    blurred(ctx, KIDX, 1150, 1.8, c)
    ctx.save(); cam(ctx, 540, 960, 1.04 + 0.06 * c / 55, 0, shake_at(c, [SHOUT6], 8, 8), f)
    rect_r(ctx, 540 - 46, 980, 92, 140, 20); fl(ctx, KID['skin'], 6)
    rect_r(ctx, 540 - 330, 1080, 660, 1000, 230); fl(ctx, KID['shirt'], 7)
    R = 205
    ctx.save(); ctx.translate(540, 860); ctx.rotate(math.radians(3 * math.sin(c * 0.6) if c >= SHOUT6 else 0))
    if c < SHOUT6:
        doodle.head(ctx, R, KID, P(eye=blink('shock', c, 4), mouth='o'), 1, 6)
    else:
        doodle.head(ctx, R, KID, P(eye='glare', mouth='shout'), 1, 6)
    ctx.restore()
    if c >= SHOUT6:
        twitch(ctx, 540 + R * 0.75, 860 - R * 0.95, c, 1.2)
        rays(ctx, 540, 860, 260, 460, 0.5 + 0.2 * math.sin(c), ORANGE, 0.35)
    ctx.restore()
    if c < SHOUT6:
        label(ctx, "*gasp!*", 540, 1460, 140, WHITE, -0.03, pop(c, 1, 4))
    else:
        label2(ctx, "\"ONE.", "PEA?!\"", WHITE, pop(c, SHOUT6, SHOUT6 + 3), 150, col2=GREEN, y=1440)
    return (540, 960, 1.0)


# ------------------------------------------------------------------ shot 7: medium - DING DONG / the pizza is for MOM
DING7, ZOOM7, HAND7, READ7, CARD7 = 4, 26, 40, 60, 74
DOORX = 1830


def delivery_arm(ctx, x, y, u):
    """a red sleeve reaching in from the doorway's right edge"""
    ex = lerp(2060, x + 120, u)
    ctx.new_path(); ctx.move_to(2100, y + 30); ctx.line_to(ex, y + 10); ink(ctx, 64); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    ctx.new_path(); ctx.move_to(2100, y + 30); ctx.line_to(ex, y + 10); setc(ctx, RED); ctx.set_line_width(50); ctx.stroke()
    ellipse(ctx, ex - 20, y + 6, 26, 22); fl(ctx, hx('f2c79a'), 4)


def s7(ctx, f):
    c = f - 420   # 0..124
    pan = eio(clamp((c - ZOOM7) / 16))
    cam_ = (lerp(1180, 1460, pan), 1170, 0.95 + 0.03 * eio(c / 125))
    ctx.save(); cam(ctx, *cam_, 0, shake_at(c, [DING7, ZOOM7], 5, 6), f)
    world(ctx, c, ('ice',))
    # Mom: frozen at the ding, then sweating with the cash behind the kid
    caught = c >= READ7 + 4
    mx = lerp(MOMX + 120, 1250, eio(clamp((c - ZOOM7 - 6) / 20)))
    m = mom(ctx, c, 'shock' if c >= DING7 and c < ZOOM7 + 10 else ('shock' if caught else 'happy'), 'o' if c >= DING7 else 'smile', x=mx,
            p=dict(rsh=95 if c >= ZOOM7 + 10 else 40, rel=-10, lsh=14, lel=-20, head=-4))
    if c >= ZOOM7 + 10:
        cx_, cy_ = m['front']
        rect_r(ctx, cx_ - 10, cy_ - 60, 90, 50, 8); fl(ctx, hx('8fe08a'), 4)   # cash
        text(ctx, "$", cx_ + 35, cy_ - 24, 34, hx('2f7a2a'), ow=0)
    if c >= READ7:
        sweat(ctx, m['head'][0] + m['R'] * 0.9, m['head'][1] - m['R'] * 0.6, c, 1.0)
    # kid zooms to the door
    kx = lerp(KIDX, 1640, eio(clamp((c - ZOOM7) / 8)))
    got = c >= HAND7 + 10
    d = kid(ctx, c, 'sparkle' if c < READ7 else 'shock', 'grin' if c < READ7 else 'o', x=kx, f_=1 if c >= ZOOM7 else -1,
            p=dict(rsh=95 if c >= HAND7 else 40, rel=-10 if c >= HAND7 else -60, lsh=95 if got else 30, lel=-10 if got else -60, head=-4))
    if ZOOM7 <= c < ZOOM7 + 10:
        for j in range(4):
            ctx.move_to(kx - 80 - 60 * j, d['head'][1] + 60 + 50 * j); ctx.line_to(kx - 260 - 60 * j, d['head'][1] + 60 + 50 * j)
        setc(ctx, (1, 1, 1, 0.85)); ctx.set_line_width(8); ctx.stroke()
    # box comes in from the doorway
    if c >= HAND7 - 10:
        u = eio(clamp((c - HAND7 + 10) / 10))
        bx = lerp(2050, 1800, u) if not got else d['front'][0] + 40
        by = 1220 if not got else d['front'][1] - 20
        if not got:
            delivery_arm(ctx, bx, by, 1.0)
        pizza_box(ctx, bx, by, 0.95 if got else 0.75, -0.08 if got else 0.0)
    ctx.restore()
    if c >= DING7 and c < ZOOM7 + 6:
        life.react_bubble(ctx, MOM, P(eye='shock', mouth='o', head=3 * math.sin(c * 0.5)), c, DING7 + 6, x=250, y=700, r=105, ring=PINK)
    if c >= CARD7:
        card(ctx, 'p2', c, CARD7, 200)
    if c < ZOOM7:
        label(ctx, "*DING DONG!*", 540, 1460, 140, GOLD, -0.03, pop(c, DING7, DING7 + 3))
    elif c < HAND7:
        label(ctx, "*ZOOM!*", 540, 1460, 160, CYAN, 0.03, pop(c, ZOOM7, ZOOM7 + 3))
    elif c < READ7:
        label(ctx, "\"PIZZA?!\"", 540, 1460, 160, ORANGE, -0.03, pop(c, HAND7, HAND7 + 3))
    else:
        label2(ctx, "\"For...", "MOM?!\"", WHITE, pop(c, READ7, READ7 + 3), 140, col2=PINK, y=1440)
    return cam_


# ------------------------------------------------------------------ shot 8: medium - SNATCH / we have food at home
SNATCH8, BACK8, FAIR8 = 4, 28, 54


def s8(ctx, f):
    c = f - 545   # 0..69
    cam_ = (1490, 1150, 1.12 + 0.03 * eio(c / 70))
    ctx.save(); cam(ctx, *cam_, 3, shake_at(c, [SNATCH8], 5, 6), f)
    world(ctx, c, ('ice',))
    sn = c >= SNATCH8
    fair = c >= FAIR8
    m = mom(ctx, c, ('closed' if fair else 'smug') if sn else 'shock', ('wavy' if fair else 'grin') if sn else 'o', x=1210,
            p=dict(rsh=lerp(30, 95, spring(c, SNATCH8, 4)), rel=-10, lsh=60, lel=-60, head=4))
    mx, my = m['front']
    if sn:
        pizza_box(ctx, mx + 30, my - 20, 0.72, -0.04, tag=True)
    if fair:
        twitch(ctx, m['head'][0] + m['R'] * 0.75, m['head'][1] - m['R'] * 0.95, c, 1.0)
    back = c >= BACK8
    d = kid(ctx, c, 'smug' if back else 'sad', 'grin' if back else 'wavy', x=1680, f_=-1,
            p=dict(rsh=lerp(40, 90, spring(c, BACK8, 6)) if back else 40, rel=-30 if back else -60, lsh=60, lel=-110, head=-4 + (6 if back else 0)))
    if back:
        hx_, hy = d['front']
        pickle_jar(ctx, hx_ - 30, hy - 10, 0.8 * spring(c, BACK8, 5) + 0.01, -0.1)
        sparkle(ctx, hx_ - 80, hy - 140, 24, GOLD)
    ctx.restore()
    if c < BACK8:
        label2(ctx, "\"This is for...", "GROWN-UPS.\"", WHITE, pop(c, SNATCH8, SNATCH8 + 3), 108, col2=ORANGE, y=1440)
    elif c < FAIR8:
        label2(ctx, "\"We have food", "at HOME.\"", WHITE, pop(c, BACK8, BACK8 + 3), 116, col2=GOLD, y=1440)
    else:
        label(ctx, "\"...fair.\"", 540, 1460, 150, WHITE, -0.03, pop(c, FAIR8, FAIR8 + 3))
    return cam_


def s_loop(ctx, f):
    return s1(ctx, f, f - 615 + 2)


SHOTS = [(0, s1), (60, s2), (150, s3), (235, s4), (305, s5), (365, s6), (420, s7), (545, s8), (615, s_loop)]
CUTS = [60, 150, 235, 305, 365, 420, 545, 615]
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
    else:
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", "30", "-i", "-",
                              "-i", "out/food_at_home_audio.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-profile:v", "high", "-level", "4.2",
                              "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-g", "30", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                              "-shortest", "-movflags", "+faststart", sys.argv[2]], stdin=subprocess.PIPE)
        for f in range(N):
            p.stdin.write(bytes(render1(f).get_data()))
        p.stdin.close(); p.wait()
