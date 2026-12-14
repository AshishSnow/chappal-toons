"""'DAD GETS UP FOR ONE SECOND' (dad_spot). Original, general-audience comedy short, 24 s, HYBRID look
(sketch characters with DAD / SON / MOM on their shirts) in the 3D living room (set3d.living) with the 3D couch
(set3d.couch). NEW: SITTING characters on the couch, a glowing 'warm spot', a hand-made 'DAD'S SPOT' sign, a curled
cat that hisses, a treat bag.
Shape (14-day same-slot winners: 'Dad built a TOWER -> Mom needed ONE move' 2493, 'Batteries NOT included' 2085):
grown-up tries 3x, escalating -> someone else solves it in ONE move -> twist (the solver wanted it all along).
Hook:   medium: the kid lounging smugly in Dad's spot on the couch, Dad holding his mug, pointing + shouting
        '"THAT'S MY SPOT!!"' + caption 'DAD GETS UP / FOR ONE SECOND:'
Beat 1: wide: #1 GRABBED THE REMOTE Dad walks back with the remote -> MOM is in his spot under a blanket
        '"You got UP."' -> Dad '"...for ONE second!"' (kid bubble giggles)
Beat 2: low-angle Dutch: #2 THE SIGN Dad props up a 'DAD'S SPOT' sign *slap* -> goes for snacks -> the CAT hops up
        and curls on the cushion in front of it *purrr...* -> Dad '"It's a SIGN!!"'
Insert: macro: #3 THE SLIDE Dad's hand creeping under the cat -> one eye opens -> *HISS!* swipe -> '"...nope."'
Close-up: Dad '"IT'S... MY... SPOT!!"' (shout) (kid bubble)
Twist:  medium: the kid *shake shake* a treat bag -> 'ONE MOVE.' the cat leaps after him -> Dad sits *AHHH...* ->
        *DING-DONG!* Dad stands up for ONE second -> *ZIP!* the kid slides into the spot -> '"...HEY!!"'
        PLOT TWIST: THE KID WAS WAITING. -> hook loop."""
from eng3 import *
import sys, subprocess
import numpy as np, cv2
import doodle
from doodle import INK, fl, ink, draw_hip
from scenes6 import pop, sparkle, shake_at
from scenes32 import label, rect_r, face, eye_pos
from scenes48 import label2
from scenes58 import sweat, twitch
import scenes167 as DB
import scenes170 as TL
import scenes171 as FS
import scenes13
from scenes13 import card as _card13
import life, soft3d, sketch, set3d
import hybrid3d as HY
HY.SAT = 1.0
from life import blink, spring, breathe
from set3d import mix

_F = DB._F
eio = DB.eio
shadows = DB.shadows

RED = hx('ff3b5c'); PINK = hx('ff5fa8'); ORANGE = hx('ff8a1f'); PURPLE = hx('8a3cff'); GREEN = hx('22b45a')
GOLD = hx('ffc93c'); WHITE = (1, 1, 1); CYAN = hx('7fe3ff'); BLUE = hx('6fa8ff')
KIDC = DB.KIDC
MOM = DB.MOM
DADC = DB.DADC
N = 720
GND = DB.GND
SEAT = 1445
CX0, CW = 640, 720
SPOTX = 1150          # Dad's spot: the right cushion
LEFTX = 860
HIPY = SEAT + 12
CATORANGE = hx('ffa53d')

CAPS = {'p1': [[("DAD GETS UP", OUT)], [("FOR ONE SECOND:", GOLD)]],
        'p2': [[("PLOT TWIST:", RED)], [("THE KID WAS", OUT)], [("WAITING.", GREEN)]]}
scenes13.CAPS = CAPS
card = _card13

SIT = dict(lhip=78, rhip=86, lkn=-84, rkn=-90)


# ------------------------------------------------------------------ people
def sit(ctx, ch, k, x, lf, seed, eye, mouth, p=None, f_=1, hipy=HIPY):
    br = breathe(lf, seed)
    q = dict(eye=blink(eye, lf, seed), mouth=mouth, torso=br['torso'] - 4, head=br['head'], lsh=14, lel=-15, rsh=14, rel=-15)
    q.update(SIT)
    q.update(p or {})
    q['head'] = q.get('head', 0) + 1.5 * math.sin(_F[0] * 0.09 + x * 0.013)
    return draw_hip(ctx, x, hipy, k, f_, ch, P(**q))


def kid_sit(ctx, lf, eye='smug', mouth='grin', p=None, x=SPOTX, f_=-1, hipy=HIPY):
    return sit(ctx, KIDC, DB.KK, x, lf, 2, eye, mouth, p, f_, hipy)


def dad(ctx, lf, eye='glare', mouth='flat', p=None, x=800, f_=1):
    return DB.person(ctx, DADC, DB.KD, x, lf, 7, eye, mouth, p, f_)


def dad_sit(ctx, lf, eye='happy', mouth='grin', p=None, x=SPOTX, f_=-1):
    return sit(ctx, DADC, DB.KD, x, lf, 7, eye, mouth, p, f_)


def mom_sit(ctx, lf, eye='smug', mouth='flat', p=None, x=SPOTX, f_=-1):
    b = sit(ctx, MOM, DB.KM, x, lf, 4, eye, mouth, dict(dict(rsh=60, rel=-120), **(p or {})), f_)
    return b


def kid(ctx, lf, eye='normal', mouth='smile', p=None, x=600, f_=1):
    return DB.person(ctx, KIDC, DB.KK, x, lf, 2, eye, mouth, p, f_)


def mug(ctx, b, f_, lf):
    DB.TA.mug(ctx, b['front'][0] + 12 * f_, b['front'][1] - 10, 0.9, lf)


# ------------------------------------------------------------------ props
def warm_spot(ctx, lf, a=1.0, x=SPOTX):
    """a cosy glow + sparkles on the empty cushion"""
    if a <= 0:
        return
    g = cairo.RadialGradient(x, SEAT - 40, 10, x, SEAT - 40, 190)
    g.add_color_stop_rgba(0, 1, 0.92, 0.55, 0.55 * a); g.add_color_stop_rgba(1, 1, 0.85, 0.4, 0)
    ctx.save(); ctx.translate(0, 0); ctx.rectangle(x - 220, SEAT - 240, 440, 320); ctx.set_source(g); ctx.fill(); ctx.restore()
    for j in range(3):
        ph = lf * 0.2 + j * 2.1
        sparkle(ctx, x - 90 + 90 * j, SEAT - 110 - 30 * math.sin(ph), 12 + 5 * math.sin(ph), GOLD)


def remote(ctx, x, y, s=1.0, a=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    rect_r(ctx, -20, -64, 40, 128, 14); fl(ctx, hx('3a3f55'), 4)
    ellipse(ctx, 0, -42, 9, 9); setc(ctx, RED); ctx.fill()
    for j in range(3):
        for i in (-1, 1):
            ellipse(ctx, i * 8, -14 + 18 * j, 5, 5); setc(ctx, hx('c8d0ff')); ctx.fill()
    ctx.restore()


def sign(ctx, x, y, s=1.0, a=-0.06, crumple=0.0):
    """hand-made paper sign 'DAD'S SPOT' leaning on the back cushion"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    poly(ctx, [(-120, -80), (118, -86), (124, 78), (-116, 84)]); fl(ctx, hx('fffdf2'), 4)
    for j in range(4):
        ctx.move_to(-110, -50 + 34 * j); ctx.line_to(112, -52 + 34 * j)
    ctx.set_source_rgba(0.5, 0.7, 1, 0.45); ctx.set_line_width(2); ctx.stroke()
    ctx.select_font_face(TITLE_FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    for t, yy, sz in (("DAD'S", -14, 64), ("SPOT", 56, 64)):
        ctx.set_font_size(sz); e = ctx.text_extents(t)
        ctx.move_to(-e.x_advance / 2, yy); ctx.text_path(t); setc(ctx, RED); ctx.fill()
    ctx.move_to(-96, 70); ctx.line_to(96, 66); setc(ctx, RED); ctx.set_line_width(5); ctx.stroke()
    ctx.restore()


def cat(ctx, x, y, s, lf, eye=0.0, hiss=0.0, f_=1):
    """curled orange cat (x, y = bottom centre). eye: 0 closed .. 1 one eye open glaring; hiss: 0..1"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s * f_, s)
    br = 1 + 0.03 * math.sin(lf * 0.15)
    t = math.sin(lf * 0.12)
    # tail curling round the front, tip flicking
    ctx.move_to(-80, -14); ctx.curve_to(-140, -10 + 18 * t, -60, 22, 40, 6 - 10 * t)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); setc(ctx, INK); ctx.set_line_width(30); ctx.stroke_preserve()
    setc(ctx, hx('f08a20')); ctx.set_line_width(22); ctx.stroke(); ctx.set_line_cap(cairo.LINE_CAP_BUTT)
    ctx.save(); ctx.translate(0, -48 - 6 * hiss); ctx.scale(br, (0.62 + 0.2 * hiss) * br)
    ellipse(ctx, 0, 0, 92, 92); fl(ctx, CATORANGE, 4)
    for k in (-40, 0, 40):
        ctx.move_to(k - 14, -80); ctx.curve_to(k - 4, -60, k + 4, -60, k + 14, -80)
    ctx.set_source_rgba(0.85, 0.45, 0.1, 0.8); ctx.set_line_width(6); ctx.stroke()
    ctx.restore()
    hx_, hy = 72, -70 - 20 * hiss
    for ex in (-1, 1):
        poly(ctx, [(hx_ + ex * 18 - 14, hy - 26), (hx_ + ex * 32, hy - 64 + (14 * hiss if ex < 0 else 0)), (hx_ + ex * 40, hy - 20)])
        fl(ctx, hx('f08a20'), 3)
    ellipse(ctx, hx_, hy, 50, 46); fl(ctx, hx('ffb355'), 4)
    ellipse(ctx, hx_ + 6, hy + 14, 7, 5); setc(ctx, PINK); ctx.fill()
    for ex in (-1, 1):
        cx_, cy_ = hx_ + ex * 20, hy - 4
        if eye > 0.5 and ex > 0 or hiss > 0.3:
            ellipse(ctx, cx_, cy_, 11, 12 * min(1, eye + hiss)); fl(ctx, hx('c8ff5a'), 2.5)
            ellipse(ctx, cx_, cy_, 3, 9 * min(1, eye + hiss)); setc(ctx, INK); ctx.fill()
            ctx.move_to(cx_ - 14, cy_ - 16 + (4 if ex > 0 else 0)); ctx.line_to(cx_ + 12, cy_ - 12 - (4 if ex > 0 else 0)); ink(ctx, 4); ctx.stroke()
        else:
            ctx.move_to(cx_ - 9, cy_); ctx.curve_to(cx_ - 4, cy_ + 6, cx_ + 4, cy_ + 6, cx_ + 9, cy_); ink(ctx, 3.5); ctx.stroke()
    if hiss > 0.3:
        ellipse(ctx, hx_ + 6, hy + 30, 16, 12 * hiss); fl(ctx, hx('a0204a'), 3)
        for ex in (-1, 1):
            poly(ctx, [(hx_ + 6 + ex * 10 - 3, hy + 20), (hx_ + 6 + ex * 10 + 3, hy + 20), (hx_ + 6 + ex * 10, hy + 30)]); setc(ctx, WHITE); ctx.fill()
    # whiskers
    for ex in (-1, 1):
        for j in (-1, 1):
            ctx.move_to(hx_ + ex * 26, hy + 14); ctx.line_to(hx_ + ex * 62, hy + 10 + j * 10)
    ink(ctx, 2); ctx.stroke()
    ctx.restore()


def cat_leap(ctx, x, y, s, lf, f_=1):
    """stretched flying cat (x, y = body centre)"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s * f_, s)
    for ex in (-1, 1):
        ctx.move_to(-70, 20); ctx.line_to(-120, 40 + 14 * ex)
        ctx.move_to(70, 20); ctx.line_to(120, 30 + 14 * ex)
    setc(ctx, INK); ctx.set_line_width(26); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke_preserve()
    ctx.move_to(-90, -10); ctx.curve_to(-160, -40, -170, -90, -140, -110)
    ink(ctx, 26); ctx.stroke()
    for (a, b, c_, d) in ((-70, 20, -120, 54), (-70, 20, -120, 26), (70, 20, 120, 44), (70, 20, 120, 16)):
        ctx.move_to(a, b); ctx.line_to(c_, d)
    ctx.move_to(-90, -10); ctx.curve_to(-160, -40, -170, -90, -140, -110)
    setc(ctx, hx('f08a20')); ctx.set_line_width(18); ctx.stroke(); ctx.set_line_cap(cairo.LINE_CAP_BUTT)
    ellipse(ctx, 0, 0, 110, 52); fl(ctx, CATORANGE, 4)
    hx_, hy = 120, -40
    for ex in (-1, 1):
        poly(ctx, [(hx_ + ex * 18 - 14, hy - 26), (hx_ + ex * 32, hy - 64), (hx_ + ex * 40, hy - 20)]); fl(ctx, hx('f08a20'), 3)
    ellipse(ctx, hx_, hy, 50, 46); fl(ctx, hx('ffb355'), 4)
    for ex in (-1, 1):
        ellipse(ctx, hx_ + ex * 20, hy - 4, 12, 14); fl(ctx, WHITE, 2.5)
        ellipse(ctx, hx_ + ex * 20 + 3, hy - 2, 7, 9); setc(ctx, INK); ctx.fill()
        ellipse(ctx, hx_ + ex * 20 + 5, hy - 6, 2.5, 2.5); setc(ctx, WHITE); ctx.fill()
    ellipse(ctx, hx_ + 6, hy + 16, 9, 7); fl(ctx, hx('a0204a'), 2)
    ctx.restore()


def treat_bag(ctx, x, y, s=1.0, a=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    poly(ctx, [(-44, -60), (44, -60), (52, 66), (-52, 66)]); fl(ctx, hx('2fbfa0'), 4)
    rect_r(ctx, -46, -74, 92, 20, 6); fl(ctx, hx('1f8f78'), 3)
    # little fish icon
    ellipse(ctx, -6, 10, 26, 15); fl(ctx, GOLD, 3)
    poly(ctx, [(18, 10), (36, -4), (36, 24)]); fl(ctx, GOLD, 3)
    ellipse(ctx, -18, 6, 3, 3); setc(ctx, INK); ctx.fill()
    ctx.restore()


def blanket_lap(ctx, b, w=210):
    """yellow knitted blanket over a sitting character's lap"""
    hx_, hy = b['head']; R = b['R']
    x0 = hx_ - w / 2 - 20; y0 = HIPY - 30
    with HY.prop3d():
        ctx.new_path(); ctx.move_to(x0, y0 + 10); ctx.curve_to(x0 + w * 0.4, y0 - 20, x0 + w * 0.8, y0 + 6, x0 + w + 40, y0)
        ctx.line_to(x0 + w + 30, SEAT + 100); ctx.curve_to(x0 + w * 0.6, SEAT + 115, x0 + w * 0.3, SEAT + 95, x0 - 10, SEAT + 105); ctx.close_path()
        fl(ctx, hx('ffc93c'), 5)
        for k in range(3):
            yy = y0 + 30 + 40 * k
            ctx.move_to(x0 + 6, yy + 6); ctx.line_to(x0 + w + 26, yy)
        ctx.set_source_rgba(1, 1, 1, 0.5); ctx.set_line_width(6); ctx.stroke()


# ------------------------------------------------------------------ set
def room(lf, cat_bed=True):
    def fn(c):
        set3d.living(c, lf, cat=cat_bed, star=True)
        set3d.couch(c, lf, x=CX0, w=CW, seat=SEAT, pillow=False)
    return fn


hybrid = TL.hybrid


# ------------------------------------------------------------------ shot 1: hook (also the loop)
HOOKCAM = (1000, 1300, 1.1)
POINT = dict(rsh=-100, rel=-8, torso=-6)


def s1(f, lf=None):
    lf = f if lf is None else lf

    def chars(ctx):
        with HY.prop3d():
            remote(ctx, SPOTX + 120, SEAT - 6, 0.8, 1.3)
        k = kid_sit(ctx, lf, blink('smug', lf, 2), 'grin', dict(lsh=-160, lel=-150, rsh=-160, rel=-150, head=-8 + 4 * math.sin(lf * 0.2), rkn=-60 + 6 * math.sin(lf * 0.35)))
        shadows(ctx, [(800, 150)])
        d = dad(ctx, lf, 'glare', 'shout', dict(rsh=lerp(30, 100, spring(lf, 0, 8)), rel=-8, torso=-6 + 3 * math.sin(lf * 0.6),
                                                lsh=10, lel=-20, head=-6 + 3 * math.sin(lf * 0.5)), x=800 + 3 * math.sin(lf * 1.7), f_=1)
        with HY.prop3d():
            mug(ctx, {'front': (d['back'][0] - 20, d['back'][1] + 10)}, 1, lf)
        twitch(ctx, d['head'][0] - d['R'] * 1.15, d['head'][1] - d['R'] * 1.1, lf, 1.0)
        sparkle(ctx, k['head'][0] + k['R'] * 1.2, k['head'][1] - k['R'] * 0.9, 16 + 4 * math.sin(lf * 0.3), GOLD)

    s = hybrid(f, (HOOKCAM[0], HOOKCAM[1], HOOKCAM[2] + 0.03 * eio(lf / 90)), room(lf), chars, shake=shake_at(lf, [0], 5, 6))
    ctx = cairo.Context(s)
    card(ctx, 'p1', f, -6 if lf == f else f - lf - 6)
    t = 1 if lf == f else pop(lf, 0, 5)
    label2(ctx, "\"THAT'S", "MY SPOT!!\"", WHITE, t, 130, col2=GOLD, y=1440)
    return s


# ------------------------------------------------------------------ shot 2: wide - #1 grabbed the remote
WALK2, STOP2, GOTUP2, ONE2, KIDB2 = 0, 40, 52, 96, 104


def s2(f):
    c = f - 90   # 0..149

    def chars(ctx):
        m = mom_sit(ctx, c, 'smug' if c < GOTUP2 else blink('smug', c, 4), 'smile' if c < GOTUP2 else 'flat',
                    dict(head=6 + 2 * math.sin(c * 0.2), rel=-120 - (25 if (c // 30) % 2 else 0)))
        with HY.prop3d():
            mug(ctx, m, -1, c)
        blanket_lap(ctx, m, 170)
        dx = lerp(1760, 1450, eio(clamp(c / STOP2)))
        shadows(ctx, [(dx, 150)])
        walking = c < STOP2
        pose = dict(rsh=40, rel=-60, lsh=14, lel=-15, head=-2)
        if walking:
            pose.update({kk: v for kk, v in DB.run_pose(c, 0.45, 4).items() if kk in ('lhip', 'rhip', 'lkn', 'rkn', 'torso')})
        u = spring(c, STOP2, 8) if c >= STOP2 else 0
        if c >= ONE2:
            u2 = spring(c, ONE2, 9)
            pose.update(rsh=lerp(70, 150, u2), rel=lerp(-70, 10, u2), torso=-6)
        eye = 'happy' if c < STOP2 else ('shock' if c < ONE2 else 'glare')
        mouth = 'grin' if c < STOP2 else ('open' if c < ONE2 else 'shout')
        d = dad(ctx, c, eye, mouth, pose, x=dx, f_=-1)
        with HY.prop3d():
            remote(ctx, d['front'][0], d['front'][1] - 30, 0.9, 0.2)
        if c >= STOP2 + 6:
            sweat(ctx, d['head'][0] + d['R'] * 1.05, d['head'][1] - d['R'] * 0.3, c, 1.0)

    s = hybrid(f, (1140, 1300, 1.0 + 0.04 * eio(c / 150)), room(c), chars, shake=shake_at(c, [ONE2], 4, 5))
    ctx = cairo.Context(s)
    if c >= KIDB2:
        life.react_bubble(ctx, KIDC, P(eye='happy', mouth='grin', head=6 + 6 * math.sin(c * 0.9)), c, KIDB2, x=230, y=640, r=95, ring=GREEN)
    label(ctx, "#1: GRABBED THE REMOTE", 540, 330, 86, WHITE, 0.02, pop(c, 0, 6))
    if GOTUP2 <= c < ONE2:
        label2(ctx, "\"You", "got UP.\"", WHITE, pop(c, GOTUP2, GOTUP2 + 5), 125, col2=PURPLE, y=1440)
    elif c >= ONE2:
        label2(ctx, "\"...for ONE", "SECOND!!\"", WHITE, pop(c, ONE2, ONE2 + 5), 120, col2=RED, y=1440)
    return s


# ------------------------------------------------------------------ shot 3: low-angle Dutch - #2 the sign
SLAP3, LEAVE3, HOP3, LAND3, BACK3, SIGN3 = 10, 30, 52, 64, 82, 98


def s3(f):
    c = f - 240   # 0..134

    def chars(ctx):
        with HY.prop3d():
            ss = spring(c, SLAP3, 6) if c >= SLAP3 else 0.0
            if ss > 0.02:
                sign(ctx, SPOTX + 10, SEAT - 110, 0.9 * ss)
        # the cat: from the armrest to the cushion
        if c >= HOP3:
            if c < LAND3:
                u = (c - HOP3) / (LAND3 - HOP3)
                with HY.prop3d():
                    cat_leap(ctx, lerp(1360, SPOTX + 20, u), lerp(SEAT - 150, SEAT - 40, u) - 120 * math.sin(u * math.pi), 0.75, c, -1)
            else:
                sq = 1 - 0.12 * math.exp(-(c - LAND3) * 0.3) * math.cos((c - LAND3) * 0.8)
                with HY.prop3d():
                    cat(ctx, SPOTX + 10, SEAT + 30, 0.95 * sq, c, eye=0.0, f_=-1)
        if c < LEAVE3 + 18:
            # Dad props up the sign, then strides off to the right for snacks
            dx = 1350 + (0 if c < LEAVE3 else 14 * (c - LEAVE3))
            shadows(ctx, [(dx, 150)])
            pose = dict(rsh=lerp(14, 70, spring(c, 0, 8)) if c < LEAVE3 else 14, rel=-40, head=10, torso=8 if c < LEAVE3 else 0)
            if c >= LEAVE3:
                pose.update({kk: v for kk, v in DB.run_pose(c, 0.5, 6).items() if kk in ('lhip', 'rhip', 'lkn', 'rkn')})
            dad(ctx, c, 'happy', 'grin', pose, x=dx, f_=-1 if c < LEAVE3 else 1)
        elif c >= BACK3:
            u = spring(c, BACK3, 10)
            dx = lerp(1760, 1440, u)
            shadows(ctx, [(dx, 150)])
            e = 'shock' if c < SIGN3 else 'glare'
            d = dad(ctx, c, e, 'open' if c < SIGN3 else 'shout',
                    dict(rsh=lerp(14, -110, spring(c, SIGN3, 8)) if c >= SIGN3 else 60, rel=-10 if c >= SIGN3 else -120, lsh=60, lel=-120, torso=-6), x=dx, f_=-1)
            with HY.prop3d():
                FS.popcorn(ctx, d['back'][0] - 10, d['back'][1] + 10, 0.8, -0.1)
            if c >= SIGN3:
                twitch(ctx, d['head'][0] + d['R'] * 1.15, d['head'][1] - d['R'] * 1.1, c, 1.0)

    s = hybrid(f, (1220, 1360, 1.1 + 0.04 * c / 135), room(c, cat_bed=c < HOP3 - 10), chars, rot=-4, sy=H / 2 + 60,
               shake=shake_at(c, [SLAP3, LAND3], 4, 5))
    ctx = cairo.Context(s)
    label(ctx, "#2: THE SIGN", 540, 330, 96, WHITE, -0.02, pop(c, 0, 6))
    if SLAP3 <= c < HOP3:
        label(ctx, "*SLAP!*", 540, 1460, 140, ORANGE, 0.03, pop(c, SLAP3, SLAP3 + 4))
    elif LAND3 <= c < SIGN3:
        label(ctx, "*purrr...*", 540, 1460, 140, PINK, -0.02, pop(c, LAND3, LAND3 + 5))
    elif c >= SIGN3:
        label2(ctx, "\"It's a", "SIGN!!\"", WHITE, pop(c, SIGN3, SIGN3 + 5), 125, col2=RED, y=1450)
    return s


# ------------------------------------------------------------------ shot 4: macro insert - the slide
EYE4, HISS4, NOPE4, DADB4 = 34, 46, 62, 64


def s4(f):
    c = f - 375   # 0..89
    s = hybrid(f, (SPOTX, 1380, 2.0), room(c, cat_bed=False), lambda ctx: None, fg=False, blur_bg=13)
    ctx = cairo.Context(s)
    old = (soft3d.ON[0], sketch.ON[0]); soft3d.ON[0], sketch.ON[0] = False, True
    # cushion
    with HY.prop3d():
        rect_r(ctx, -40, 1060, 1160, 900, 120); fl(ctx, hx('6fa3ec'), 6)
        ctx.move_to(-40, 1150); ctx.curve_to(300, 1120, 700, 1140, 1120, 1120); ctx.set_source_rgba(1, 1, 1, 0.35); ctx.set_line_width(8); ctx.stroke()
        sign(ctx, 560, 790, 1.8, -0.05)
    hiss = clamp((c - HISS4) / 4) if c >= HISS4 else 0
    if c >= NOPE4:
        hiss = max(0, 1 - (c - NOPE4) / 10)
    eye = clamp((c - EYE4) / 4) if c >= EYE4 else 0
    sh = 6 * math.sin(c * 2.5) * hiss
    with HY.prop3d():
        cat(ctx, 480 + sh, 1330, 2.5, c, eye=eye, hiss=hiss, f_=1)
    # Dad's hand creeping in from the right, recoils at the hiss
    inn = clamp(c / 34) if c < HISS4 else 1
    inn = eio(inn)
    rec = spring(c, HISS4 + 2, 6) if c >= HISS4 + 2 else 0
    hx_ = lerp(1250, 900, inn) + 420 * rec
    hy = 1250 - 30 * rec
    ctx.new_path(); ctx.move_to(hx_ + 40, hy + 30); ctx.line_to(hx_ + 600, hy + 200); ctx.line_to(hx_ + 620, hy - 60); ctx.line_to(hx_ + 60, hy - 70); ctx.close_path()
    fl(ctx, DADC['shirt'], 6)
    for j in range(4):
        rect_r(ctx, hx_ - 70 - 8 * j, hy - 50 + 26 * j, 120, 26, 13); fl(ctx, DADC['skin'], 4)
    ellipse(ctx, hx_ + 30, hy - 10, 80, 64); fl(ctx, DADC['skin'], 6)
    if HISS4 <= c < HISS4 + 12:
        # swipe streaks
        for j in range(3):
            ctx.move_to(760 + 30 * j, 1040 + 40 * j); ctx.line_to(960 + 30 * j, 1140 + 40 * j)
        setc(ctx, (1, 1, 1, 1 - (c - HISS4) / 12)); ctx.set_line_width(10); ctx.stroke()
    soft3d.ON[0], sketch.ON[0] = old
    if c >= DADB4:
        life.react_bubble(ctx, DADC, P(eye='shock', mouth='wavy', head=6), c, DADB4, x=860, y=620, r=100, ring=ORANGE)
    label(ctx, "#3: THE SLIDE", 540, 330, 92, WHITE, 0.02, pop(c, 0, 6))
    if 6 <= c < HISS4:
        label(ctx, "*sliiide...*", 540, 1500, 130, WHITE, -0.02, pop(c, 6, 11))
    elif HISS4 <= c < NOPE4:
        label(ctx, "*HISSS!!*", 540, 1500, 150, RED, 0.03, pop(c, HISS4, HISS4 + 4))
    elif c >= NOPE4:
        label(ctx, "\"...nope.\"", 540, 1500, 130, CYAN, -0.02, pop(c, NOPE4, NOPE4 + 5))
    return s


# ------------------------------------------------------------------ shot 5: close-up - Dad
SHOUT5, KIDB5 = 8, 34


def s5(f):
    c = f - 465   # 0..74
    s = hybrid(f, (1300, 1150, 1.9), room(c, cat_bed=False), lambda ctx: None, fg=False, blur_bg=14)
    ctx = cairo.Context(s)
    old = (soft3d.ON[0], sketch.ON[0]); soft3d.ON[0], sketch.ON[0] = False, True
    cx, cy, Rt = 540 + 3 * math.sin(c * 0.3), 1000, 200
    u = spring(c, SHOUT5, 10) if c >= SHOUT5 else 0
    with HY.prop3d():
        ctx.new_path(); ctx.move_to(cx - 230, H); ctx.curve_to(cx - 240, 1350, cx - 160, 1180, cx, 1170); ctx.curve_to(cx + 160, 1180, cx + 240, 1350, cx + 230, H)
        ctx.close_path(); setc(ctx, DADC['shirt']); ctx.fill()
    face(ctx, DADC, P(eye='glare', mouth='shout' if c >= SHOUT5 else 'flat', head=-6 * u + 3 * math.sin(c * 0.25)), cx, cy - 10 * u, Rt * (1 + 0.04 * u))
    twitch(ctx, cx + Rt * 1.1, cy - Rt * 1.05, c, 1.6)
    soft3d.ON[0], sketch.ON[0] = old
    if c >= KIDB5:
        life.react_bubble(ctx, KIDC, P(eye='smug', mouth='grin', head=8), c, KIDB5, x=860, y=620, r=100, ring=GREEN)
    if c >= SHOUT5:
        label2(ctx, "\"IT'S... MY...", "SPOT!!\"", WHITE, pop(c, SHOUT5, SHOUT5 + 5), 125, col2=RED, y=1480)
    return s


# ------------------------------------------------------------------ shot 6: medium - twist
SHAKE6, ONE6, LEAP6, SIT6, AHH6, DING6, UP6, ZIP6, HEY6, TW6 = 6, 22, 24, 50, 56, 78, 86, 94, 104, 108


def s6(f):
    c = f - 540   # 0..134

    def chars(ctx):
        # Dad: standing by the couch -> sits in his spot -> stands up at the doorbell
        if c < SIT6 - 8:
            shadows(ctx, [(1400, 150)])
            dad(ctx, c, 'glare' if c < LEAP6 else 'shock', 'flat' if c < LEAP6 else 'open', dict(lsh=-38, lel=-128, rsh=-38, rel=-128, head=4) if c < LEAP6
                else dict(rsh=60, rel=-90, head=-6), x=1400, f_=-1)
        elif c < UP6:
            u = spring(c, SIT6 - 8, 8)
            d = dad_sit(ctx, c, 'happy' if c < DING6 else 'shock', 'grin' if c < DING6 else 'open',
                        dict(lsh=lerp(14, -160, u), lel=-150, rsh=lerp(14, -160, u), rel=-150, head=-8), x=lerp(1380, SPOTX, u))
            if AHH6 <= c < DING6:
                for j in range(3):
                    sparkle(ctx, d['head'][0] - 120 + 120 * j, d['head'][1] - d['R'] * 1.4 - 10 * math.sin(c * 0.3 + j), 14, GOLD)
        else:
            u = spring(c, UP6, 6)
            dx = lerp(SPOTX + 60, 1410, u)
            shadows(ctx, [(dx, 150)])
            e = 'normal' if c < ZIP6 + 4 else ('shock' if c < HEY6 else 'glare')
            d = dad(ctx, c, e, 'flat' if c < ZIP6 + 4 else ('open' if c < HEY6 else 'shout'),
                    dict(rsh=lerp(14, -100, spring(c, HEY6, 8)) if c >= HEY6 else 14, rel=-8, torso=-4), x=dx, f_=1 if c < ZIP6 + 4 else -1)
            if c >= HEY6:
                twitch(ctx, d['head'][0] + d['R'] * 1.15, d['head'][1] - d['R'] * 1.1, c, 1.0)
        # the cat: curled in the spot, then leaps after the treats
        if c < LEAP6:
            with HY.prop3d():
                cat(ctx, SPOTX + 10, SEAT + 30, 0.95, c, eye=1.0 if c >= SHAKE6 + 6 else 0.0, f_=-1)
        elif c < LEAP6 + 22:
            u = (c - LEAP6) / 22
            with HY.prop3d():
                cat_leap(ctx, lerp(SPOTX, 520, u), lerp(SEAT - 40, GND - 60, u) - 160 * math.sin(u * math.pi), 0.75, c, -1)
        # the kid: shakes the treat bag at the left, runs off; then zips into the spot
        if c < LEAP6 + 26:
            kx = lerp(560, 740, eio(clamp(c / 12))) if c < LEAP6 + 6 else 740 - 18 * (c - LEAP6 - 6)
            shadows(ctx, [(kx, 110)])
            pose = dict(rsh=lerp(14, 150, spring(c, SHAKE6, 6)) + 14 * math.sin(c * 1.6), rel=-20, head=-4)
            if c >= LEAP6 + 6:
                pose.update({kk: v for kk, v in DB.run_pose(c, 0.6, 14).items() if kk in ('lhip', 'rhip', 'lkn', 'rkn', 'torso')})
            k = kid(ctx, c, blink('smug', c, 2), 'grin', pose, x=kx, f_=1 if c < LEAP6 + 6 else -1)
            with HY.prop3d():
                treat_bag(ctx, k['front'][0], k['front'][1] - 50, 0.7, 0.3 * math.sin(c * 1.6))
        elif c >= ZIP6:
            u = spring(c, ZIP6, 5)
            if u < 0.9:
                DB.zoom_lines(ctx, lerp(600, SPOTX, u) - 60, HIPY - 120, u, 1)
            kid_sit(ctx, c, blink('smug', c, 2), 'grin', dict(lsh=-160, lel=-150, rsh=-160, rel=-150, head=-8), x=lerp(560, SPOTX, u))

    s = hybrid(f, (1100, 1300, 1.04 + 0.04 * eio(c / 135)), room(c, cat_bed=False), chars, shake=shake_at(c, [SIT6, ZIP6 + 4], 5, 6))
    ctx = cairo.Context(s)
    if SHAKE6 <= c < ONE6:
        label(ctx, "*shake shake*", 540, 1450, 130, CYAN, -0.02, pop(c, SHAKE6, SHAKE6 + 5))
    elif ONE6 <= c < SIT6:
        label(ctx, "ONE MOVE.", 540, 1450, 140, GREEN, 0.02, pop(c, ONE6, ONE6 + 5))
    elif AHH6 <= c < DING6:
        label(ctx, "*AHHH...*", 540, 1450, 140, GOLD, -0.02, pop(c, AHH6, AHH6 + 5))
    elif DING6 <= c < ZIP6:
        label(ctx, "*DING-DONG!*", 540, 1450, 130, WHITE, 0.03, pop(c, DING6, DING6 + 4))
    elif ZIP6 <= c < HEY6:
        label(ctx, "*ZIP!*", 540, 1450, 150, ORANGE, 0.03, pop(c, ZIP6, ZIP6 + 4))
    elif c >= HEY6:
        label(ctx, "\"...HEY!!\"", 540, 1450, 140, RED, 0.02, pop(c, HEY6, HEY6 + 5))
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
                        "-i", "out/dad_spot_audio.wav", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest",
                        "-movflags", "+faststart", out], check=True)
