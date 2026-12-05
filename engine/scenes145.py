"""'PUTTING THE STAR ON TOP'. Original, general-audience comedy short, 22s (cosy December living room).
Shape (winner of the 10:00 UTC / 15:30 IST slot: neighbor's lights 2289, frozen turkey 1726, frozen car 1622):
Dad's confident 'EASY.' -> 3 escalating fails -> someone else does it in ONE move + twist.
Hook:   medium: Dad on tiptoes on a wobbly chair + book tower, arm up with the gold star, one inch short of the tree
        top, sweating. "ALMOST... THERE...!!" + caption 'PUTTING THE STAR ON TOP:'
Beat 1: wide low-angle Dutch: #1 THE CHAIR "Star on top? EASY." -> *hop* -> *streeetch...* -> NOPE! (miles short)
Beat 2: medium: #2 THE BOOKS *thunk thunk thunk* -> *wobble...* -> *CRASH!!* (kid bubble laughs)
Insert: macro: #3 THE BROOM - star balanced on the broom tip, wobbling at the tree top -> *BOINK!* -> NOPE! (Mom bubble)
Close-up (the one face shot): Dad "THIS TREE... IS TOO TALL!!" (shout)
Wide:   Mom sets her cocoa down, grabs the trunk -> *TIIILT...* the tree leans down to the kid -> *plink!* star on ->
        *SWOOSH!* back up -> *ding!*
Twist:  PLOT TWIST: MOM TILTED THE TREE. Dad with the broom: "...oh."
Loop:   the star slowly tips over *clink.* -> kid "...it's CROOKED." -> Dad grabs the chair "I GOT THIS!!" -> hook."""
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
import scenes13
from scenes13 import card as _card13
import life
from life import blink, spring, breathe

_F = SF._F
cam = SF.cam
eio = SF.eio

RED = hx('ff3b5c'); PINK = hx('ff5fa8'); ORANGE = hx('ff8a1f'); PURPLE = hx('8a3cff'); GREEN = hx('22b45a')
BLUE = hx('1f8bff'); YEL = hx('fff27a'); GOLD = hx('ffc93c'); WHITE = (1, 1, 1); CYAN = hx('7fe3ff'); MINT = hx('3fd6a0')
PINE = hx('2fae5f'); PINE2 = hx('35b866'); PINE_D = hx('1f8a48'); BARK = hx('8a5a3a')
KID = dict(SF.KID)
DADC = dict(SF.DADC)
MOM = dict(doodle.MOM_G, shirt=hx('3fd6a0'), pants=hx('3d5a9e'), shoes=hx('ff5fa8'))
N = 660
KD, KK, KM = 1.1, 0.92, 1.06
TREEX, TG = 1760, GND + 10
TIPH = 870
CHX = 1430                 # chair
SEAT = GND - 240
BOOKH = 46
MOMX, KIDX = 1000, 1170

CAPS = {'p1': [[("PUTTING THE ", OUT), ("STAR", GOLD), (" ON TOP:", OUT)]],
        'p2': [[("PLOT TWIST:", RED)], [("MOM ", OUT), ("TILTED", PINK), (" THE TREE.", OUT)]]}
scenes13.CAPS = CAPS
card = _card13
ORN = (RED, GOLD, CYAN, PINK, PURPLE, ORANGE, BLUE)


# ------------------------------------------------------------------ props
def star(ctx, x, y, r, ang=0.0, glow=0.0):
    if glow > 0:
        ellipse(ctx, x, y, r * 1.9, r * 1.9); setc(ctx, (1, 0.95, 0.5, 0.4 * glow)); ctx.fill()
    pts = []
    for k in range(10):
        a = ang - math.pi / 2 + k * math.pi / 5
        rr = r if k % 2 == 0 else r * 0.46
        pts.append((x + rr * math.cos(a), y + rr * math.sin(a)))
    poly(ctx, pts); fl(ctx, GOLD, max(3, r * 0.09))
    ellipse(ctx, x - r * 0.2, y - r * 0.15, r * 0.16, r * 0.1, -0.5); setc(ctx, (1, 1, 1, 0.8)); ctx.fill()


def tree_local(ctx, lf, starred=False, sang=0.0, glow=0.0):
    """tree in local coords: base (pot bottom) at (0,0), tip at (0,-TIPH)"""
    poly(ctx, [(-110, -80), (110, -80), (90, 0), (-90, 0)]); fl(ctx, RED, 6)
    ctx.rectangle(-104, -60, 208, 12); setc(ctx, GOLD); ctx.fill()
    ctx.rectangle(-24, -140, 48, 62); fl(ctx, BARK, 5)
    for i in range(4):
        y0 = -120 - i * 170
        top = -TIPH if i == 3 else y0 - 270
        w = 290 * (1 - i * 0.2)
        ctx.new_path(); ctx.move_to(-w, y0)
        for j in range(7):
            ctx.line_to(-w + 2 * w * (j + 0.5) / 7, y0 + 24)
            ctx.line_to(-w + 2 * w * (j + 1) / 7, y0)
        ctx.line_to(0, top); ctx.close_path(); fl(ctx, PINE if i % 2 == 0 else PINE2, 7)
        ctx.move_to(-w * 0.45, y0 - 30); ctx.line_to(-w * 0.15, (y0 + top) / 2 + 10); setc(ctx, PINE_D); ctx.set_line_width(5); ctx.stroke()
    rnd = random.Random(5)
    for k in range(13):      # baubles
        v = (k + 0.5) / 13
        y = -170 - 600 * v
        hw = 230 * (1 - v) * 0.85
        x = hw * math.sin(k * 2.3)
        ellipse(ctx, x, y, 20, 20); fl(ctx, ORN[k % len(ORN)], 4)
        ellipse(ctx, x - 6, y - 7, 6, 4); setc(ctx, (1, 1, 1, 0.8)); ctx.fill()
    for k in range(20):      # twinkle lights
        v = (k + 0.3) / 20
        y = -150 - 660 * v
        hw = 250 * (1 - v) * 0.9
        x = hw * math.sin(k * 1.7 + 1)
        on = (int(lf) // 6 + k) % 3 != 0
        c = (YEL, PINK, CYAN)[k % 3]
        ellipse(ctx, x, y, 7, 7); setc(ctx, c if on else dark(c, 0.6)); ctx.fill()
    if starred:
        ctx.save(); ctx.translate(0, -TIPH); ctx.rotate(sang)
        star(ctx, 0, -46, 62, 0, glow)
        ctx.restore()


def tree(ctx, lf, tilt=0.0, starred=False, sang=0.0, glow=0.0, x=TREEX, g=TG):
    ctx.save(); ctx.translate(x, g); ctx.rotate(tilt)
    tree_local(ctx, lf, starred, sang, glow)
    ctx.restore()


def tip_pos(tilt, x=TREEX, g=TG):
    return x + TIPH * math.sin(tilt), g - TIPH * math.cos(tilt)


def chair(ctx, x, g=GND, a=0.0, s=1.0):
    ctx.save(); ctx.translate(x, g); ctx.rotate(a); ctx.scale(s, s)
    for lx in (-95, 85):
        rect_r(ctx, lx, -240, 20, 240, 6); fl(ctx, hx('b5743f'), 4)
    rect_r(ctx, 85, -480, 22, 250, 6); fl(ctx, hx('b5743f'), 4)
    rect_r(ctx, 60, -470, 52, 40, 10); fl(ctx, hx('c98450'), 4)
    rect_r(ctx, -115, -262, 240, 30, 10); fl(ctx, hx('c98450'), 5)
    rect_r(ctx, -105, -275, 220, 18, 8); fl(ctx, PINK, 3)
    ctx.restore()


BOOKC = (BLUE, RED, GOLD, MINT, PURPLE, ORANGE)


def books(ctx, x, y, n, wob=0.0, lf=0):
    """stack of n books from surface y upward; returns top y"""
    top = y
    for j in range(n):
        dx = wob * (j + 1) * 6 * math.sin(lf * 0.5 + j)
        w = 200 - 14 * (j % 3)
        rect_r(ctx, x - w / 2 + dx + 8 * ((j % 2) * 2 - 1), top - BOOKH, w, BOOKH, 6); fl(ctx, BOOKC[j % 6], 4)
        ctx.rectangle(x - w / 2 + dx + 8 * ((j % 2) * 2 - 1) + 14, top - BOOKH + 10, w - 28, 6); setc(ctx, (1, 1, 1, 0.6)); ctx.fill()
        top -= BOOKH
    return top


def book_flat(ctx, x, y, a, j):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a)
    rect_r(ctx, -90, -22, 180, 44, 6); fl(ctx, BOOKC[j % 6], 4)
    ctx.restore()


def broom(ctx, x0, y0, x1, y1):
    """handle from the hand (x0,y0) up to the tip (x1,y1); bristles at the bottom end"""
    a = math.atan2(y1 - y0, x1 - x0)
    bx, by = x0 - 140 * math.cos(a), y0 - 140 * math.sin(a)
    ctx.new_path(); ctx.move_to(bx, by); ctx.line_to(x1, y1); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    setc(ctx, INK); ctx.set_line_width(20); ctx.stroke_preserve(); setc(ctx, hx('e0a860')); ctx.set_line_width(12); ctx.stroke()
    ctx.save(); ctx.translate(bx, by); ctx.rotate(a + math.pi / 2)
    poly(ctx, [(-20, 0), (20, 0), (50, 110), (-50, 110)]); fl(ctx, hx('ffd23f'), 5)
    for j in range(5):
        ctx.move_to(-36 + 18 * j, 40); ctx.line_to(-44 + 22 * j, 104)
    ink(ctx, 3); ctx.stroke()
    ctx.restore()


def mug(ctx, x, y, s=1.0, lf=0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rect_r(ctx, -32, -70, 64, 70, 12); fl(ctx, RED, 4)
    ctx.new_path(); ctx.arc(34, -36, 16, -1.6, 1.6); ink(ctx, 10); ctx.stroke()
    ctx.new_path(); ctx.arc(34, -36, 16, -1.6, 1.6); setc(ctx, RED); ctx.set_line_width(5); ctx.stroke()
    for j in range(2):
        ph = (lf * 0.03 + j / 2) % 1
        ellipse(ctx, -10 + 20 * j + 8 * math.sin(ph * 6), -90 - 80 * ph, 8 + 10 * ph, 6 + 8 * ph); setc(ctx, (1, 1, 1, 0.6 * (1 - ph))); ctx.fill()
    ctx.restore()


def room(ctx, lf):
    SF.room(ctx, lf, fire=0.45)
    # paper snowflake garland across the wall (new detail for this set)
    for j in range(13):
        t = j / 12
        bx = 820 + 1300 * t; by = 360 + 70 * math.sin(math.pi * t)
        ellipse(ctx, bx, by, 14, 18); fl(ctx, (RED, GOLD, GREEN, CYAN)[j % 4], 3)


def blurred_room(ctx, cx, cy, z, lf, tilt=0.0, starred=False):
    tmp = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    t = cairo.Context(tmp); cam(t, cx, cy, z, 0, 0, lf); room(t, lf); tree(t, lf, tilt, starred)
    tmp.flush()
    a = np.ndarray((H, tmp.get_stride() // 4, 4), np.uint8, tmp.get_data())
    a[...] = cv2.GaussianBlur(a, (0, 0), 14); tmp.mark_dirty()
    ctx.set_source_surface(tmp, 0, 0); ctx.paint()


fg_props = SF.fg_props


# ------------------------------------------------------------------ people
def stand(ctx, ch, x, k, p, f_=1, g=GND):
    p = dict(p); p['head'] = p.get('head', 0) + 1.5 * math.sin(_F[0] * 0.11 + x * 0.013)
    return draw(ctx, x, g - 186 * k, k, f_, ch, p)


def dad(ctx, lf, eye='glare', mouth='o', p=None, x=CHX, f_=1, g=GND):
    br = breathe(lf, 1)
    q = dict(eye=blink(eye, lf, 1), mouth=mouth, torso=br['torso'], head=br['head'], lsh=14, lel=-10, rsh=14, rel=-10)
    q.update(p or {})
    return stand(ctx, DADC, x, KD, P(**q), f_, g)


def kid(ctx, lf, eye='normal', mouth='smile', p=None, x=KIDX, f_=1, g=GND):
    br = breathe(lf, 3)
    q = dict(eye=blink(eye, lf, 2), mouth=mouth, torso=br['torso'], head=br['head'] - 6, lsh=14, lel=-10, rsh=14, rel=-10)
    q.update(p or {})
    return stand(ctx, KID, x, KK, P(**q), f_, g)


def mom(ctx, lf, eye='smug', mouth='flat', p=None, x=MOMX, f_=1, cocoa=True):
    br = breathe(lf, 4)
    q = dict(eye=blink(eye, lf, 4), mouth=mouth, torso=br['torso'], head=br['head'] - 4, lsh=14, lel=-10, rsh=40, rel=-110)
    q.update(p or {})
    d = stand(ctx, MOM, x, KM, P(**q), f_)
    if cocoa:
        mug(ctx, d['front'][0] + 10 * f_, d['front'][1] + 30, 1.0, lf)
    return d


def reach_up(ctx, lf, g, x=CHX, eye='glare', mouth='o', strain=1.0, f_=1):
    """Dad on tiptoe, arm stretched to the tree top, star in hand"""
    tt = 6 * math.sin(lf * 0.9) * strain
    d = dad(ctx, lf, eye, mouth, x=x, g=g - 10 * strain,
            p=dict(rsh=150 + tt * 0.5, rel=-4, lsh=60, lel=-30, torso=30 + tt, head=-25, lhip=-4, rhip=4))
    hx_, hy = d['front']
    star(ctx, hx_ + 70, hy - 40, 42, 0.15 * math.sin(lf * 0.7))
    sweat(ctx, d['head'][0] - d['R'] * 1.1, d['head'][1] - d['R'] * 0.3, lf, 0.7)
    return d


def strain_marks(ctx, d, lf):
    return
    for sd in (-1, 1):
        x = d['front'][0] + sd * 40
        ctx.move_to(x, d['front'][1] + 40); ctx.line_to(x + sd * 12 * math.sin(lf), d['front'][1] - 30)
    setc(ctx, WHITE); ctx.set_line_width(6); ctx.stroke()


def nope(ctx, t, y=1440):
    label(ctx, "NOPE!", 540, y, 160, RED, -0.06, t)


# ------------------------------------------------------------------ shot 1: hook
HOOKCAM = (1400, 1120, 0.98)


def hook_scene(ctx, lf):
    room(ctx, lf)
    tree(ctx, lf)
    m = mom(ctx, lf, 'smug', 'flat', p=dict(head=-14))
    k = kid(ctx, lf, 'shock', 'o', p=dict(head=-16, rsh=40, rel=-90))
    wob = math.sin(lf * 0.45)
    ctx.save(); ctx.translate(CHX, GND); ctx.rotate(0.03 * wob); ctx.translate(-CHX, -GND)
    chair(ctx, CHX)
    top = books(ctx, CHX + 10, SEAT, 5, 0.6, lf)
    d = reach_up(ctx, lf, top + 2, x=CHX + 10)
    ctx.restore()
    strain_marks(ctx, d, lf)
    # the gap: red dashed line between the star and the tree top
    tx, ty = tip_pos(0)
    ctx.move_to(d['front'][0] + 100, d['front'][1] - 70); ctx.line_to(tx - 14, ty + 14)
    setc(ctx, RED); ctx.set_line_width(7); ctx.set_dash([12, 10]); ctx.stroke(); ctx.set_dash([])
    return d


def s1(ctx, f, lf=None):
    lf = f if lf is None else lf
    z = HOOKCAM[2] + 0.05 * eio(pop(lf, 0, 60))
    cam_ = (HOOKCAM[0], HOOKCAM[1], z)
    ctx.save(); cam(ctx, *cam_, 0, shake_at(lf, [0], 6, 8), f)
    hook_scene(ctx, lf)
    ctx.restore()
    card(ctx, 'p1', f, -6 if lf == f else f - lf - 6)
    t = 1 if lf == f else pop(lf, 0, 3)
    label2(ctx, "\"ALMOST...", "THERE...!!\"", WHITE, t, 130, col2=GOLD, y=1420)
    return cam_


# ------------------------------------------------------------------ shot 2: wide low-angle Dutch - #1 THE CHAIR
HOP2, STR2, NOPE2 = 30, 40, 68


def s2(ctx, f):
    c = f - 60   # 0..89
    cam_ = (1400, 1170, 0.9 + 0.04 * c / 90)
    ctx.save(); cam(ctx, *cam_, -5, shake_at(c, [HOP2], 5, 6), f, sy=H / 2 + 60)
    room(ctx, c)
    tree(ctx, c)
    mom(ctx, c, 'smug', 'flat', p=dict(head=-8))
    kid(ctx, c, 'normal' if c < NOPE2 else 'smug', 'smile' if c < NOPE2 else 'flat', p=dict(head=-10))
    chair(ctx, CHX)
    if c < HOP2:
        d = dad(ctx, c, 'happy', 'grin', x=CHX - 180, p=dict(rsh=150, rel=-20, lsh=30, lel=-60))
        star(ctx, d['front'][0] + 10, d['front'][1] - 50, 46, 0.1 * math.sin(c * 0.4))
        sparkle(ctx, d['head'][0] + 120, d['head'][1] - 120, 26, GOLD)
    else:
        u = spring(c, HOP2, 6)
        x = lerp(CHX - 180, CHX, u)
        g = lerp(GND, SEAT, u) - 120 * math.sin(math.pi * clamp((c - HOP2) / 6))
        if c < STR2:
            d = dad(ctx, c, 'happy', 'grin', x=x, g=g, p=dict(rsh=150, rel=-20, lsh=30, lel=-60))
            star(ctx, d['front'][0] + 10, d['front'][1] - 50, 46)
        else:
            d = reach_up(ctx, c, SEAT, eye='glare' if c < NOPE2 else 'shock', mouth='o', strain=1.0)
            strain_marks(ctx, d, c)
            if c >= NOPE2:   # measuring arrow: way too short
                tx, ty = tip_pos(0)
                ctx.move_to(d['front'][0] + 60, d['front'][1] - 110); ctx.line_to(tx - 40, ty + 40)
                setc(ctx, RED); ctx.set_line_width(8); ctx.set_dash([18, 14]); ctx.stroke(); ctx.set_dash([])
    ctx.restore()
    label(ctx, "#1: THE CHAIR", 540, 340, 100, WHITE, 0.03, pop(c, 0, 4))
    if c < HOP2:
        label(ctx, "\"Star on top? EASY.\"", 540, 1440, 110, GOLD, -0.03, pop(c, 3, 6))
    elif c < NOPE2:
        label(ctx, "*streeeetch...*", 540, 1440, 130, WHITE, 0.03, pop(c, STR2, STR2 + 3))
    else:
        nope(ctx, pop(c, NOPE2, NOPE2 + 3))
    return cam_


# ------------------------------------------------------------------ shot 3: medium - #2 THE BOOKS
WOB3, CRASH3, LAUGH3 = 26, 54, 64


def s3(ctx, f):
    c = f - 150   # 0..89
    cam_ = (1500, 1100, 1.12 + 0.03 * c / 90)
    ctx.save(); cam(ctx, *cam_, 2, shake_at(c, [CRASH3], 9, 10), f)
    room(ctx, c)
    tree(ctx, c, 0.02 * math.sin(c * 0.4) if c >= CRASH3 else 0)
    kid(ctx, c, 'shock' if c >= CRASH3 else 'normal', 'o' if c >= CRASH3 else 'smile', p=dict(head=-10))
    if c < CRASH3:
        nb = min(5, 1 + c // 5)
        wob = 0 if c < WOB3 else 1.6 * (c - WOB3) / (CRASH3 - WOB3)
        ang = 0.06 * wob * math.sin(c * 0.55)
        ctx.save(); ctx.translate(CHX, GND); ctx.rotate(ang); ctx.translate(-CHX, -GND)
        chair(ctx, CHX)
        top = books(ctx, CHX + 10, SEAT, nb, wob, c)
        if c < WOB3:
            d = dad(ctx, c, 'smug', 'grin', x=CHX + 10, g=SEAT - 5 * BOOKH if nb >= 5 else top,
                    p=dict(rsh=60, rel=-40, lsh=20, lel=-20)) if nb >= 5 else None
            if d is None:   # Dad stacks books (stands beside)
                d = dad(ctx, c, 'smug', 'grin', x=CHX - 230, p=dict(rsh=120, rel=-50, lsh=110, lel=-50))
                book_flat(ctx, d['front'][0] + 30, d['front'][1] - 20, 0.1, nb)
        else:
            d = reach_up(ctx, c, top + 2, x=CHX + 10, eye='shock', mouth='wavy', strain=1.6)
        ctx.restore()
    else:
        u = clamp((c - CRASH3) / 10)
        chair(ctx, CHX + 60 * u, GND, 0.5 * eio(u))
        for j in range(5):   # books flying
            bx = CHX + (j - 2) * 140 * u + 40
            by = lerp(SEAT - 30 - j * BOOKH, GND + 20 - 10 * (j % 2), u) - 260 * math.sin(math.pi * u) * (0.5 + 0.2 * j)
            book_flat(ctx, bx, by, (j - 2) * 1.3 * u, j)
        dy = lerp(SEAT - 240, GND + 60, eio(u))
        d = dad(ctx, c, 'closed' if c >= CRASH3 + 10 else 'shock', 'wavy', x=CHX - 120 * u, g=dy,
                p=dict(torso=-80 * eio(u), rsh=160, rel=-20, lsh=150, lel=-30, lhip=70 * u, rhip=40 * u))
        if c >= CRASH3 + 10:
            for j in range(3):
                a = c * 0.25 + j * 2.1
                star(ctx, d['head'][0] + 90 * math.cos(a), d['head'][1] - 60 + 30 * math.sin(a), 18, a)
    ctx.restore()
    if c >= LAUGH3:
        life.react_bubble(ctx, KID, P(eye='happy', mouth='grin', head=6 * math.sin(c * 0.8)), c, LAUGH3, x=300, y=760, r=120, ring=ORANGE)
    label(ctx, "#2: THE BOOKS", 540, 340, 100, WHITE, -0.03, pop(c, 0, 4))
    if c < WOB3:
        label(ctx, "*thunk! thunk! thunk!*", 540, 1440, 100, WHITE, 0.03, pop(c, 2, 5))
    elif c < CRASH3:
        label(ctx, "*wobble... wobble...*", 540, 1440, 110, CYAN, -0.03, pop(c, WOB3, WOB3 + 3))
    else:
        label(ctx, "*CRASH!!*", 540, 1440, 180, RED, 0.04, pop(c, CRASH3, CRASH3 + 3))
    return cam_


# ------------------------------------------------------------------ shot 4: macro insert - #3 THE BROOM
BOINK4, NOPE4 = 34, 44


def s4(ctx, f):
    c = f - 240   # 0..69
    blurred_room(ctx, CHX - 100, 950, 1.9, c)
    ctx.save(); cam(ctx, 540, 960, 1.0 + 0.05 * c / 70, -3, shake_at(c, [BOINK4], 7, 8), f)
    # giant tree tip on the right
    ctx.save(); ctx.translate(760, 1020); ctx.scale(2.4, 2.4); ctx.translate(0, TIPH)
    tree_local(ctx, c)
    ctx.restore()
    tipx, tipy = 760, 1020
    # broom handle from the lower left with the star on its tip
    wob = math.sin(c * 0.45) * (1 + c / 30)
    hx1, hy1 = tipx - 260 + 30 * wob, tipy - 60 + 10 * wob
    broom(ctx, -60, 1700, hx1, hy1)
    if c < BOINK4:
        star(ctx, hx1 + 10, hy1 - 110, 130, 0.25 * wob)
        for j in range(2):
            ctx.new_path(); ctx.arc(hx1 + 10, hy1 - 110, 180 + 24 * j, -2.6 - 0.2 * wob, -1.9 - 0.2 * wob); setc(ctx, WHITE); ctx.set_line_width(7); ctx.stroke()
    else:
        u = clamp((c - BOINK4) / 22)
        sx_ = lerp(hx1 + 10, -150, u); sy_ = lerp(hy1 - 110, 600, u) - 600 * math.sin(math.pi * u)
        star(ctx, sx_, sy_, 130, c * 0.6)
        if c < BOINK4 + 8:
            rays(ctx, tipx - 60, tipy - 80, 80, 260, 1 - (c - BOINK4) / 8, WHITE, 0.6)
    ctx.restore()
    if c >= NOPE4:
        life.react_bubble(ctx, MOM, P(eye='smug', mouth='flat', head=4 * math.sin(c * 0.3)), c, NOPE4, x=820, y=780, r=120, ring=MINT)
    label(ctx, "#3: THE BROOM", 540, 340, 100, WHITE, 0.03, pop(c, 0, 4))
    if c < BOINK4:
        label(ctx, "*wobble...*", 540, 1440, 140, CYAN, -0.03, pop(c, 3, 6))
    elif c < NOPE4:
        label(ctx, "*BOINK!*", 540, 1440, 180, GOLD, 0.04, pop(c, BOINK4, BOINK4 + 3))
    else:
        nope(ctx, pop(c, NOPE4, NOPE4 + 3))
    return (540, 960, 1.0)


# ------------------------------------------------------------------ shot 5: close-up Dad - TOO TALL!!
SHOUT5 = 12


def s5(ctx, f):
    c = f - 310   # 0..59
    blurred_room(ctx, CHX, 1100, 1.8, c)
    ctx.save(); cam(ctx, 540, 960, 1.04 + 0.06 * c / 60, 0, shake_at(c, [SHOUT5], 8, 8), f)
    rect_r(ctx, 540 - 46, 980, 92, 140, 20); fl(ctx, DADC['skin'], 6)
    rect_r(ctx, 540 - 340, 1080, 680, 1000, 230); fl(ctx, DADC['shirt'], 7)
    R = 205
    ctx.save(); ctx.translate(540, 860); ctx.rotate(math.radians(-3 + 3 * math.sin(c * 0.6 if c >= SHOUT5 else 0)))
    if c < SHOUT5:
        doodle.head(ctx, R, DADC, P(eye='glare', mouth='wavy'), 1, 6)
    else:
        doodle.head(ctx, R, DADC, P(eye='glare', mouth='shout'), 1, 6)
    ctx.restore()
    # a book stuck on his head + pine needles
    book_flat(ctx, 560, 610, -0.25, 1)
    for j in range(5):
        ctx.move_to(380 + 90 * j, 700 + 20 * (j % 2)); ctx.line_to(400 + 90 * j, 660 + 20 * (j % 2))
    setc(ctx, PINE_D); ctx.set_line_width(7); ctx.stroke()
    if c >= SHOUT5:
        twitch(ctx, 540 + R * 0.7, 860 - R * 0.9, c, 1.2)
        rays(ctx, 540, 860, 260, 460, 0.5 + 0.2 * math.sin(c), RED, 0.35)
    sweat(ctx, 300, 780, c, 1.2)
    ctx.restore()
    if c < SHOUT5:
        label(ctx, "*pant... pant...*", 540, 1440, 120, WHITE, -0.03, pop(c, 1, 4))
    else:
        label2(ctx, "\"THIS TREE...", "IS TOO TALL!!\"", WHITE, pop(c, SHOUT5, SHOUT5 + 3), 130, col2=RED, y=1420)
    return (540, 960, 1.0)


# ------------------------------------------------------------------ shot 6: wide - Mom tilts the tree
WALK6, TILT6, PLINK6, BACK6, DING6 = 0, 26, 56, 64, 80
TILTMAX = -1.25


def s6(ctx, f):
    c = f - 370   # 0..109
    cam_ = (1300, 1180, 0.88 + 0.03 * eio(c / 110))
    ctx.save(); cam(ctx, *cam_, 0, shake_at(c, [BACK6 + 8], 5, 6), f)
    room(ctx, c)
    # chair + books on the floor (aftermath)
    chair(ctx, CHX + 300, GND, 1.45, 0.9)
    for j in range(4):
        book_flat(ctx, 1150 + 120 * j, GND + 30 + 10 * (j % 2), 0.2 * (j - 1.5), j)
    if c < TILT6:
        tilt = 0.0
    elif c < PLINK6:
        tilt = TILTMAX * eio((c - TILT6) / (PLINK6 - TILT6 - 6))
    elif c < BACK6:
        tilt = TILTMAX
    else:
        u = spring(c, BACK6, 9)
        tilt = lerp(TILTMAX, 0, u)
    starred = c >= PLINK6
    glow = 0 if c < DING6 else 1
    # Mom: walks over, puts the mug on the mantel, grabs the trunk
    u = eio(clamp(c / 22))
    mx = lerp(MOMX, TREEX - 150, u)
    walk = math.sin(c * 0.7) * 22 * (1 - u) if c < 22 else 0
    if c < TILT6:
        m = mom(ctx, c, 'smug', 'flat', x=mx, cocoa=c < 18, p=dict(lhip=walk, rhip=-walk, rsh=40 if c < 18 else 90, rel=-110 if c < 18 else -30))
        if c >= 18:
            mug(ctx, 1220, 1155, 1.0, c)
    else:
        mug(ctx, 1220, 1155, 1.0, c)
        tx, ty = TREEX + 380 * math.sin(tilt), TG - 380 * math.cos(tilt)
        m = mom(ctx, c, 'smug' if c < DING6 else 'happy', 'flat' if c < DING6 else 'grin', x=TREEX - 150, cocoa=False,
                p=dict(rsh=95, rel=-40, lsh=80, lel=-40, torso=-10 + 12 * (tilt / TILTMAX)))
    tree(ctx, c, tilt, starred, 0.0, glow)
    # kid waits where the tip lands
    kx = 900
    tpx, tpy = tip_pos(TILTMAX)
    if c < PLINK6:
        k = kid(ctx, c, 'happy', 'grin', x=kx, p=dict(rsh=150 if c >= PLINK6 - 14 else 40, rel=-20, lsh=150 if c >= PLINK6 - 14 else 30, lel=-20))
        if c >= PLINK6 - 14:
            star(ctx, k['front'][0] + 10, k['front'][1] - 40, 40)
        else:
            star(ctx, k['front'][0] + 10, k['front'][1] - 10, 40)
    else:
        k = kid(ctx, c, 'happy', 'grin', x=kx, p=dict(rsh=170 if c < BACK6 + 6 else 160, rel=-10, lsh=160, lel=-10, torso=4 * math.sin(c * 0.6)))
    if c >= DING6:
        tx, ty = tip_pos(0)
        rays(ctx, tx, ty - 46, 90, 300, 0.6 + 0.2 * math.sin(c * 0.5), GOLD, 0.6)
        for j in range(4):
            sparkle(ctx, tx - 160 + 110 * j, ty - 160 + 50 * (j % 2), 22 + 6 * math.sin(c * 0.4 + j), WHITE)
    ctx.restore()
    if c >= TILT6 + 6:
        life.react_bubble(ctx, DADC, P(eye='shock', mouth='o', head=3 * math.sin(c * 0.5)), c, TILT6 + 6, x=260, y=760, r=120, ring=RED)
    if c < TILT6:
        label(ctx, "*sigh.*", 540, 1440, 140, WHITE, 0.03, pop(c, 4, 7))
    elif c < PLINK6:
        label(ctx, "*TIIIIILT...*", 540, 1440, 150, MINT, -0.03, pop(c, TILT6, TILT6 + 3))
    elif c < BACK6:
        label(ctx, "*plink!*", 540, 1440, 160, GOLD, 0.03, pop(c, PLINK6, PLINK6 + 3))
    elif c < DING6:
        label(ctx, "*SWOOSH!*", 540, 1440, 160, CYAN, -0.03, pop(c, BACK6, BACK6 + 3))
    else:
        label(ctx, "*ding!*", 540, 1440, 160, GOLD, 0.03, pop(c, DING6, DING6 + 3))
    return cam_


# ------------------------------------------------------------------ shot 7: medium twist - "...oh."
CARD7, OH7 = 4, 40


def s7(ctx, f):
    c = f - 480   # 0..79
    cam_ = (1370, 1130, 0.98 + 0.03 * eio(c / 80))
    ctx.save(); cam(ctx, *cam_, 2, 0, f)
    room(ctx, c)
    tree(ctx, c, 0, True, 0, 1.0)
    # Mom + kid high five
    hf = spring(c, 10, 5)
    mom(ctx, c, 'happy', 'grin', x=1440, f_=-1, cocoa=False, p=dict(rsh=lerp(60, 160, hf), rel=-10, lsh=20, lel=-20))
    kid(ctx, c, 'happy', 'grin', x=1220, p=dict(rsh=lerp(60, 160, hf), rel=-10, lsh=40, lel=-30, torso=3 * math.sin(c * 0.7)))
    if c >= 10 and c < 18:
        rays(ctx, 1330, 1080, 40, 160, 1 - (c - 10) / 8, YEL, 0.6)
    d = dad(ctx, c, 'shock' if c < OH7 else 'normal', 'o' if c < OH7 else 'flat', x=960,
            p=dict(rsh=20, rel=-60, lsh=10, lel=-10, head=-6))
    broom(ctx, d['front'][0], d['front'][1], d['front'][0] + 40, d['front'][1] - 300)
    ctx.restore()
    card(ctx, 'p2', c, CARD7, 200)
    if c >= OH7:
        label(ctx, "\"...oh.\"", 540, 1440, 170, WHITE, -0.03, pop(c, OH7, OH7 + 3))
    else:
        label(ctx, "*high five!*", 540, 1440, 130, PINK, 0.03, pop(c, 10, 13))
    return cam_


# ------------------------------------------------------------------ shot 8: low angle - the star tips over
CLINK8, CROOK8, GOT8 = 14, 24, 40


def s8(ctx, f):
    c = f - 560   # 0..54
    cam_ = (1450, 1060, 0.98)
    ctx.save(); cam(ctx, *cam_, -4, shake_at(c, [GOT8], 5, 6), f, sy=H / 2 + 80)
    room(ctx, c)
    sang = 0.0 if c < CLINK8 - 8 else -1.1 * eio(clamp((c - CLINK8 + 8) / 8))
    tree(ctx, c, 0, True, sang, 0.3)
    kid(ctx, c, 'smug', 'flat', x=1130, p=dict(head=-14, rsh=150 if c >= CROOK8 else 30, rel=-30))
    mom(ctx, c, 'smug', 'flat', x=920, cocoa=True, p=dict(head=-14))
    if c < GOT8:
        d = dad(ctx, c, 'shock', 'o', x=1420, p=dict(head=-14))
    else:
        u = spring(c, GOT8, 5)
        d = dad(ctx, c, 'glare', 'grin', x=1420, p=dict(rsh=lerp(20, 120, u), rel=-40, lsh=lerp(10, 110, u), lel=-40, torso=10))
        chair(ctx, d['front'][0] + 60, d['front'][1] + 260, 0.1, 0.9)
        sparkle(ctx, d['head'][0] - 120, d['head'][1] - 140, 30, GOLD)
    ctx.restore()
    if c < CLINK8:
        label(ctx, "...", 540, 1440, 160, WHITE, 0.0, pop(c, 1, 4))
    elif c < CROOK8:
        label(ctx, "*clink.*", 540, 1440, 150, GOLD, 0.03, pop(c, CLINK8, CLINK8 + 3))
    elif c < GOT8:
        label(ctx, "\"...it's CROOKED.\"", 540, 1440, 120, ORANGE, -0.03, pop(c, CROOK8, CROOK8 + 3))
    else:
        label(ctx, "\"I GOT THIS!!\"", 540, 1440, 150, RED, 0.03, pop(c, GOT8, GOT8 + 3))
    return cam_


def s_loop(ctx, f):
    return s1(ctx, f, f - 615 + 2)


SHOTS = [(0, s1), (60, s2), (150, s3), (240, s4), (310, s5), (370, s6), (480, s7), (560, s8), (615, s_loop)]
CUTS = [60, 150, 240, 310, 370, 480, 560, 615]
FG = (s1, s2, s6, s_loop)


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
                              "-i", "out/star_on_top_audio.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-profile:v", "high", "-level", "4.2",
                              "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-g", "30", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                              "-shortest", "-movflags", "+faststart", sys.argv[2]], stdin=subprocess.PIPE)
        for f in range(N):
            p.stdin.write(bytes(render1(f).get_data()))
        p.stdin.close(); p.wait()
