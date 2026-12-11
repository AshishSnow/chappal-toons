"""'THE CAT vs THE CHRISTMAS TREE'. Original, general-audience comedy short, 22s (cosy December living room).
Shape (10:00 UTC / 15:30 IST slot winners, 14 days: star on top / Mom ONE move 2485, frozen car 1622,
Christmas 5 AM 1198): Dad's confident 'EASY.' -> 3 escalating fails -> someone else does it in ONE move ->
twist: Dad falls for the exact same trick -> loop.
Hook:   medium: the cat sitting smugly on TOP of the swaying tree (the star + baubles knocked onto the floor), Dad below
        reaching up, shouting "GET DOWN... FROM THERE!!", the kid deadpan. + 'THE CAT vs THE CHRISTMAS TREE:'
Beat 1: low-angle Dutch: #1 KITTY KITTY "Cat? EASY." -> *psst psst...* -> the cat *YAAAWN* -> "...NOPE." (kid bubble)
Beat 2: wide: #2 THE BROOM *poke... poke...* -> the tree wobbles -> baubles rain *BONK!* on Dad's head (Mom bubble)
Insert: macro: #3 THE FEATHER TOY a feather wand rises to the cat -> giant paw *SWAT!* -> feather in the cat's mouth
        "...thanks." (Dad bubble)
Close-up (the one face shot): Dad "GET... DOWN... NOW!!" (shout)
Wide:   the kid *sigh.* -> *shake shake* the TREATS bag -> ears up *ZING!* -> the cat *ZOOM!* down in one leap ->
        *crunch crunch* "One shake, Dad."
Twist:  medium: Mom crinkles a COOKIE bag *crinkle crinkle* -> Dad *ZING!* -> *ZOOM!* sits begging at her feet.
        PLOT TWIST: DAD WORKS THE SAME WAY. "Good... boy." -> the cat scrambles back up the tree -> hook loop."""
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
import scenes145 as T
import scenes146 as A
import scenes161 as B
import scenes111 as C
import scenes13
from scenes13 import card as _card13
import life
from life import blink, spring, breathe

_F = SF._F
cam = SF.cam
eio = SF.eio

RED = hx('ff3b5c'); PINK = hx('ff5fa8'); ORANGE = hx('ff8a1f'); PURPLE = hx('8a3cff'); GREEN = hx('22b45a')
BLUE = hx('1f8bff'); YEL = hx('fff27a'); GOLD = hx('ffc93c'); WHITE = (1, 1, 1); CYAN = hx('7fe3ff'); MINT = hx('3fd6a0')
KID = dict(A.KID, shirt=hx('ff8a1f'))                    # orange sweater
DADC = dict(A.DADC, shirt=hx('1f8bff'))                  # blue sweater
MOM = dict(A.MOM, shirt=hx('ff5fa8'))                    # pink sweater
N = 660
KD, KK, KM = 1.08, 0.9, 1.04
KIDX, DADX, MOMX = 1130, 1440, 2080
T.TIPH = 760
TREEX, TG = T.TREEX, T.TG
CS = 0.95                                              # cat scale on the tree

CAPS = {'p1': [[("THE ", OUT), ("CAT", PURPLE), (" vs", OUT)], [("THE CHRISTMAS TREE:", GREEN)]],
        'p2': [[("PLOT TWIST:", RED)], [("DAD WORKS THE", OUT)], [("SAME WAY.", GOLD)]]}
scenes13.CAPS = CAPS
card = _card13


# ------------------------------------------------------------------ set
def room(ctx, lf):
    """SF.room without its little tree and sleeping cat (the cat is the star of this one)"""
    ctx.set_source(vgrad(ctx, 0, 300, 0, FLOORY, [(0, hx('e6f0ff')), (1, hx('d6e4ff'))]))
    ctx.rectangle(-2000, -2000, 6000, FLOORY + 2000); ctx.fill()
    rnd = random.Random(142)
    for k in range(80):
        sparkle(ctx, rnd.uniform(-600, 2600), rnd.uniform(-300, FLOORY - 80), 9, hx('ffffff'))
    for j in range(-20, 50):
        ctx.move_to(j * 160, -2000); ctx.line_to(j * 160, FLOORY)
    setc(ctx, hx('c8d8f8')); ctx.set_line_width(5); ctx.stroke()
    ctx.set_source(vgrad(ctx, 0, FLOORY, 0, FLOORY + 900, [(0, hx('c98450')), (1, hx('b0703e'))]))
    ctx.rectangle(-2000, FLOORY, 6000, 2000); ctx.fill()
    for j in range(40):
        ctx.move_to(-1500 + j * 130, FLOORY); ctx.line_to(-1900 + j * 150, FLOORY + 1000)
    setc(ctx, hx('a8642e')); ctx.set_line_width(4); ctx.stroke()
    ctx.rectangle(-2000, FLOORY - 30, 6000, 36); fl(ctx, hx('fffaf0'), 5)
    SF.S132.window(ctx, 560, 900, lf)
    life.light_shaft(ctx, [(440, FLOORY + 10), (760, FLOORY + 10), (980, FLOORY + 330), (560, FLOORY + 330)], 0.18)
    SF.fireplace(ctx, SF.FX, lf, 0.45)
    SF.S132.armchair(ctx, 2140)
    ellipse(ctx, 1150, GND + 40, 620, 90); fl(ctx, hx('ffb347'), 6)
    ellipse(ctx, 1150, GND + 40, 500, 62); setc(ctx, hx('ffd98a')); ctx.fill()
    ellipse(ctx, 1150, GND + 40, 360, 40); setc(ctx, hx('ffb347')); ctx.fill()
    # empty purple cat bed (with a little fish toy)
    ellipse(ctx, 640, GND + 70, 120, 32); fl(ctx, hx('c7a2ff'), 5)
    ellipse(ctx, 640, GND + 58, 84, 16); setc(ctx, hx('e6d6ff')); ctx.fill()
    fish(ctx, 690, GND + 52, 0.6, -0.2)
    for j in range(13):   # paper snowflake garland
        t = j / 12
        bx = 820 + 1300 * t; by = 360 + 70 * math.sin(math.pi * t)
        ellipse(ctx, bx, by, 14, 18); fl(ctx, (RED, GOLD, GREEN, CYAN)[j % 4], 3)


def fish(ctx, x, y, s=1.0, a=0.0, col=None):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    poly(ctx, [(30, 0), (58, -22), (58, 22)]); fl(ctx, col or ORANGE, 3)
    ellipse(ctx, 0, 0, 40, 22); fl(ctx, col or ORANGE, 4)
    ellipse(ctx, -20, -4, 5, 5); setc(ctx, INK); ctx.fill()
    ctx.restore()


def floor_mess(ctx, lf):
    """star + baubles the cat knocked off"""
    T.star(ctx, 1990, GND + 40, 44, 0.5)
    for j, (bx, col) in enumerate(((1560, RED), (1650, CYAN), (1900, PINK), (2010, PURPLE))):
        ellipse(ctx, bx, GND + 44 + 6 * (j % 2), 20, 20); fl(ctx, col, 4)
        ellipse(ctx, bx - 6, GND + 37 + 6 * (j % 2), 6, 4); setc(ctx, (1, 1, 1, 0.8)); ctx.fill()


def tree(ctx, lf, tilt=0.0, cat=True, eye='smug', yawn=False, ears=0.0):
    T.tree(ctx, lf, tilt, False)
    if cat:
        tx, ty = T.tip_pos(tilt)
        ctx.save(); ctx.translate(tx, ty + 52); ctx.rotate(tilt * 1.6)
        C.cat(ctx, 0, 0, CS, 1, lf, 'sit', eye, hiss=yawn)
        if ears > 0:   # perked ears: '!' above
            label(ctx, "!", 0, -330, 100, YEL, 0.0, ears)
        ctx.restore()


def sway(lf, a=0.035):
    return a * math.sin(lf * 0.22)


def scene(ctx, lf, tilt=None, **kw):
    room(ctx, lf)
    floor_mess(ctx, lf)
    tree(ctx, lf, sway(lf) if tilt is None else tilt, **kw)


def blurred(ctx, cx, cy, z, lf, **kw):
    tmp = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    t = cairo.Context(tmp); cam(t, cx, cy, z, 0, 0, lf); scene(t, lf, **kw)
    tmp.flush()
    a = np.ndarray((H, tmp.get_stride() // 4, 4), np.uint8, tmp.get_data())
    a[...] = cv2.GaussianBlur(a, (0, 0), 14); tmp.mark_dirty()
    ctx.set_source_surface(tmp, 0, 0); ctx.paint()


fg_props = SF.fg_props


# ------------------------------------------------------------------ props
def treat_bag(ctx, x, y, s=1.0, a=0.0, cookie=False):
    """crinkly bag, (x, y) = top centre (where it's held)"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    poly(ctx, [(-60, 0), (60, 0), (72, 170), (-72, 170)]); fl(ctx, BLUE if cookie else PURPLE, 5)
    for j in range(5):
        poly(ctx, [(-60 + 24 * j, 0), (-48 + 24 * j, -16), (-36 + 24 * j, 0)]); fl(ctx, BLUE if cookie else PURPLE, 3)
    if cookie:
        ellipse(ctx, 0, 82, 38, 38); fl(ctx, hx('e0a862'), 4)
        for (dx, dy) in ((-12, -10), (10, 4), (-4, 16), (14, -14)):
            ellipse(ctx, dx, 82 + dy, 6, 6); setc(ctx, hx('6b3a1f')); ctx.fill()
        text(ctx, "COOKIES", 0, 148, 26, WHITE, ow=0)
    else:
        fish(ctx, 0, 76, 0.9)
        text(ctx, "TREATS", 0, 148, 28, WHITE, ow=0)
    ctx.restore()


def feather_wand(ctx, x0, y0, x1, y1, lf, has=True):
    ctx.new_path(); ctx.move_to(x0, y0); ctx.line_to(x1, y1)
    setc(ctx, INK); ctx.set_line_width(16); ctx.stroke()
    ctx.move_to(x0, y0); ctx.line_to(x1, y1); setc(ctx, hx('ffd23f')); ctx.set_line_width(9); ctx.stroke()
    if has:
        feather(ctx, x1, y1, 1.0, math.atan2(y1 - y0, x1 - x0) + 0.3 * math.sin(lf * 0.6), lf)


def feather(ctx, x, y, s, a, lf):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    for j, col in enumerate((PINK, PURPLE, CYAN)):
        ctx.save(); ctx.rotate((j - 1) * 0.45)
        ellipse(ctx, 70, 0, 72, 24); fl(ctx, col, 4)
        ctx.move_to(4, 0); ctx.line_to(136, 0); setc(ctx, (1, 1, 1, 0.7)); ctx.set_line_width(4); ctx.stroke()
        ctx.restore()
    ctx.restore()


# ------------------------------------------------------------------ people
def kid(ctx, lf, eye='flat', mouth='flat', p=None, x=KIDX, f_=1, g=GND):
    return B.person(ctx, KID, KK, x, lf, 2, eye, mouth, p, f_, g)


def mom(ctx, lf, eye='smug', mouth='smile', p=None, x=MOMX, f_=-1, g=GND):
    return B.person(ctx, MOM, KM, x, lf, 4, eye, mouth, p, f_, g)


def dad(ctx, lf, eye='glare', mouth='flat', p=None, x=DADX, f_=1, g=GND, k=KD):
    return B.person(ctx, DADC, k, x, lf, 1, eye, mouth, p, f_, g)


REACH = dict(rsh=165, rel=-10, lsh=150, lel=-20)


# ------------------------------------------------------------------ shot 1: hook
HOOKCAM = (1560, 1110, 0.92)


def hook_scene(ctx, lf):
    scene(ctx, lf)
    kid(ctx, lf, "flat", "flat", dict(rsh=30, rel=-80, lsh=30, lel=-80), x=1200)
    hop = abs(math.sin(lf * 0.35))
    d = dad(ctx, lf, 'glare', 'shout', dict(REACH, head=-8 + 3 * math.sin(lf * 1.1)), g=GND - 30 * hop)
    sweat(ctx, d['head'][0] - d['R'] * 0.95, d['head'][1] - d['R'] * 0.4, lf, 0.8)


def s1(ctx, f, lf=None):
    lf = f if lf is None else lf
    z = HOOKCAM[2] + 0.04 * eio(pop(lf, 0, 60))
    cam_ = (HOOKCAM[0], HOOKCAM[1], z)
    ctx.save(); cam(ctx, *cam_, 0, shake_at(lf, [0], 6, 8), f)
    hook_scene(ctx, lf)
    ctx.restore()
    card(ctx, 'p1', f, -6 if lf == f else f - lf - 6)
    t = 1 if lf == f else pop(lf, 0, 3)
    label2(ctx, "\"GET DOWN...", "FROM THERE!!\"", WHITE, t, 116, col2=RED, y=1440)
    return cam_


# ------------------------------------------------------------------ shot 2: low-angle Dutch - #1 KITTY KITTY
PSST2, YAWN2, NOPE2 = 26, 52, 70


def s2(ctx, f):
    c = f - 60   # 0..89
    cam_ = (1600, 1250, 0.98 + 0.04 * c / 90)
    ctx.save(); cam(ctx, *cam_, -6, 0, f, sy=H / 2 + 80)
    yawn = YAWN2 <= c < NOPE2 + 4
    scene(ctx, c, eye='closed' if yawn else ('smug' if c >= NOPE2 else 'normal'), yawn=yawn)
    if c < PSST2:   # confident Dad, thumb up
        u = spring(c, 2, 7)
        d = dad(ctx, c, 'smug', 'grin', dict(rsh=lerp(20, 120, u), rel=lerp(-20, -150, u), lsh=20, lel=-20, head=-4), x=1420)
        sparkle(ctx, d['head'][0] - d['R'] * 1.2, d['head'][1] - d['R'] * 0.9, 20 + 5 * math.sin(c * 0.6), GOLD)
    else:   # crouched sweet-talking: hands cupped
        d = dad(ctx, c, 'happy' if c < NOPE2 else 'shock', 'smile' if c < NOPE2 else 'o',
                dict(rsh=70, rel=-60 + 20 * math.sin(c * 0.8), lsh=70, lel=-60, head=-10, torso=8), x=1420)
    ctx.restore()
    if c >= NOPE2 + 2:
        life.react_bubble(ctx, KID, P(eye='flat', mouth='flat'), c, NOPE2 + 4, x=210, y=700, r=105, ring=ORANGE)
    label(ctx, "#1: KITTY KITTY", 540, 340, 92, WHITE, 0.03, pop(c, 0, 4))
    if c < PSST2:
        label2(ctx, "\"Cat?", "EASY.\"", WHITE, pop(c, 3, 6), 130, col2=GOLD, y=1430)
    elif c < YAWN2:
        label(ctx, "*psst psst...*", 540, 1440, 120, PINK, -0.03, pop(c, PSST2, PSST2 + 3))
    elif c < NOPE2:
        label(ctx, "*YAAAWN...*", 540, 1440, 130, PURPLE, 0.03, pop(c, YAWN2, YAWN2 + 3))
    else:
        label(ctx, "\"...NOPE.\"", 540, 1440, 150, WHITE, -0.03, pop(c, NOPE2, NOPE2 + 3))
    return cam_


# ------------------------------------------------------------------ shot 3: wide - #2 THE BROOM
POKE3, CRASH3 = 18, 50


def s3(ctx, f):
    c = f - 150   # 0..84
    cam_ = (1500, 1200, 0.84 + 0.03 * c / 85)
    ctx.save(); cam(ctx, *cam_, 2, shake_at(c, [CRASH3], 8, 8), f)
    wob = 0.0
    if c >= POKE3:
        wob = 0.09 * math.sin((c - POKE3) * 0.55) * (1 + clamp((c - POKE3) / 30)) * (1 - 0.6 * clamp((c - CRASH3 - 10) / 25))
    room(ctx, c); floor_mess(ctx, c)
    tree(ctx, c, wob, eye='smug' if c < CRASH3 else 'closed')
    mom(ctx, c, 'happy' if c >= CRASH3 else 'smug', 'grin' if c >= CRASH3 else 'smile', None, x=2120)
    kid(ctx, c, 'flat', 'flat', None, x=980)
    stunned = c >= CRASH3
    d = dad(ctx, c, 'closed' if stunned else 'glare', 'wavy' if stunned else 'flat',
            dict(rsh=150, rel=-10, lsh=140, lel=-10, head=-10) if not stunned else dict(rsh=20, rel=-20, lsh=20, lel=-20, head=8 * math.sin(c * 0.5)),
            x=1370)
    if not stunned:
        pk = 30 * max(0, math.sin(c * 0.6)) if c >= POKE3 else 0
        hx_, hy = d['front']
        tx, ty = T.tip_pos(wob)
        T.broom(ctx, hx_, hy, lerp(hx_, tx - 40, 0.8) + pk, lerp(hy, ty + 140, 0.8) - pk)
    else:
        T.broom(ctx, 1500, GND + 30, 1760, GND + 10)   # dropped
        # falling baubles -> one bonks Dad
        for j, col in enumerate((RED, GOLD, CYAN, PINK)):
            t = clamp((c - CRASH3 + 4 * j) / 12)
            bx = d['head'][0] + (-90 + 60 * j)
            by = lerp(900, d['head'][1] - d['R'] * (1.1 if j == 1 else 0.2) if j == 1 else GND + 40, t * t)
            ellipse(ctx, bx, by, 22, 22); fl(ctx, col, 4)
        hx_, hy = d['head']
        for j in range(3):   # dizzy stars
            a = c * 0.3 + j * 2.1
            sparkle(ctx, hx_ + 1.3 * d['R'] * math.cos(a), hy - d['R'] * 1.2 + 20 * math.sin(a), 18, YEL)
    ctx.restore()
    if c >= CRASH3 + 6:
        life.react_bubble(ctx, MOM, P(eye='happy', mouth='grin'), c, CRASH3 + 8, x=860, y=700, r=105, ring=PINK)
    label(ctx, "#2: THE BROOM", 540, 340, 96, WHITE, -0.03, pop(c, 0, 4))
    if c < CRASH3:
        label(ctx, "*poke... poke...*", 540, 1440, 120, WHITE, 0.03, pop(c, POKE3, POKE3 + 3) if c >= POKE3 else pop(c, 2, 5))
    else:
        label(ctx, "*BONK!*", 540, 1440, 170, RED, -0.03, pop(c, CRASH3, CRASH3 + 3))
    return cam_


# ------------------------------------------------------------------ shot 4: macro insert - #3 THE FEATHER TOY
SWAT4, THX4 = 34, 48


def s4(ctx, f):
    c = f - 235   # 0..74
    blurred(ctx, TREEX, 760, 2.2, c)
    ctx.save(); cam(ctx, 540, 960, 1.0 + 0.05 * c / 75, 3, shake_at(c, [SWAT4], 9, 8), f)
    # pine branch tips across the bottom of the frame + the cat's giant head
    for j in range(6):
        x0 = -60 + 230 * j
        poly(ctx, [(x0, 1500), (x0 + 120, 1180 + 30 * (j % 2)), (x0 + 240, 1500)]); fl(ctx, T.PINE if j % 2 else T.PINE2, 6)
    ctx.save(); ctx.translate(560, 820); ctx.scale(3.4, 3.4)
    took = c >= SWAT4 + 2
    C.cat_head(ctx, 'smug' if took else ('glare' if c > 20 else 'normal'))
    ctx.restore()
    if took:
        feather(ctx, 560, 900, 1.6, 0.6 + 0.1 * math.sin(c * 0.5), c)   # in its mouth
    else:
        rise = eio(clamp(c / 18))
        feather_wand(ctx, 1000, 1700, 620, lerp(1500, 1110, rise) + 20 * math.sin(c * 0.7), c)
    if SWAT4 - 6 <= c < SWAT4 + 6:   # the paw swipes
        u = clamp((c - (SWAT4 - 6)) / 12)
        C.paw(ctx, lerp(160, 820, eio(u)), lerp(960, 1150, u), 90)
        rays(ctx, 640, 1130, 30, 180, pop(c, SWAT4, SWAT4 + 3), YEL, 0.5)
    ctx.restore()
    if c >= THX4:
        life.react_bubble(ctx, DADC, P(eye='shock', mouth='o'), c, THX4 + 2, x=880, y=640, r=105, ring=BLUE)
    label(ctx, "#3: THE FEATHER", 540, 340, 92, WHITE, 0.03, pop(c, 0, 4))
    if c < SWAT4 - 2:
        label(ctx, "*wiggle wiggle...*", 540, 1440, 110, PINK, -0.03, pop(c, 4, 7))
    elif c < THX4:
        label(ctx, "*SWAT!*", 540, 1440, 180, ORANGE, 0.03, pop(c, SWAT4 - 2, SWAT4 + 1))
    else:
        label(ctx, "\"...thanks.\"", 540, 1440, 140, WHITE, -0.03, pop(c, THX4, THX4 + 3))
    return (540, 960, 1.0)


# ------------------------------------------------------------------ shot 5: close-up - Dad loses it
SHOUT5 = 5


def s5(ctx, f):
    c = f - 310   # 0..54
    blurred(ctx, 1450, 1150, 1.8, c)
    ctx.save(); cam(ctx, 540, 960, 1.02 + 0.06 * c / 55, 0, shake_at(c, [SHOUT5], 8, 10), f)
    sh = c >= SHOUT5
    rect_r(ctx, 540 - 50, 1080, 100, 140, 20); fl(ctx, DADC['skin'], 6)
    rect_r(ctx, 540 - 320, 1180, 640, 1000, 220); fl(ctx, DADC['shirt'], 7)
    hd = 5 * math.sin(c * 1.4) if sh else 0
    face(ctx, DADC, P(eye='glare' if sh else 'shock', mouth='shout' if sh else 'o', head=hd), 540, 960, 205, 0, -1)
    # a pine needle + bauble hook stuck in his hair
    ellipse(ctx, 660, 700, 22, 22); fl(ctx, GOLD, 4)
    ctx.restore()
    if sh:
        twitch(ctx, 330, 720, c, 1.3)
        sweat(ctx, 780, 760, c, 1.3)
        label2(ctx, "\"GET... DOWN...", "NOW!!\"", WHITE, pop(c, SHOUT5, SHOUT5 + 3), 124, col2=RED, y=1440)
    return (540, 960, 1.0)


# ------------------------------------------------------------------ shot 6: wide - the kid shakes the treats
SHAKE6, ZING6, JUMP6, LAND6, ONE6 = 18, 42, 50, 66, 78


def s6(ctx, f):
    c = f - 365   # 0..104
    cam_ = (1480, 1210, 0.86 + 0.03 * c / 105)
    ctx.save(); cam(ctx, *cam_, 0, shake_at(c, [LAND6], 5, 6), f)
    room(ctx, c); floor_mess(ctx, c)
    jumped = c >= JUMP6
    tree(ctx, c, sway(c) + (0.05 * math.sin((c - JUMP6) * 0.7) * max(0, 1 - (c - JUMP6) / 30) if jumped else 0),
         cat=not jumped, eye='normal' if c >= ZING6 else 'smug', ears=pop(c, ZING6, ZING6 + 3) if c >= ZING6 else 0)
    d = dad(ctx, c, 'shock' if c >= JUMP6 else 'glare', 'o' if c >= JUMP6 else 'flat',
            dict(rsh=40, rel=-60, lsh=40, lel=-60, head=-4), x=1420, f_=-1 if c >= JUMP6 else 1)
    shaking = SHAKE6 <= c < JUMP6
    kx = 1060
    sh = 18 * math.sin(c * 2.2) if shaking else 0
    k = kid(ctx, c, 'flat' if c < LAND6 else 'smug', 'flat' if c < LAND6 else 'smile',
            dict(rsh=110 if c >= SHAKE6 else 40, rel=-30 + sh, lsh=20, lel=-30), x=kx)
    hx_, hy = k['front']
    treat_bag(ctx, hx_ + sh * 0.6, hy - 20, 0.8, 0.25 * math.sin(c * 2.2) if shaking else 0.1)
    if shaking:
        B.rings(ctx, hx_, hy + 50, c * 1.5, 0.8, 0.8, PURPLE)
    if jumped:   # the cat's leap from the tree top to the kid's feet
        tx, ty = T.tip_pos(0)
        u = clamp((c - JUMP6) / (LAND6 - JUMP6))
        cx_ = lerp(tx, kx + 170, eio(u)); cy_ = lerp(ty + 52, GND + 10, u) - 260 * math.sin(math.pi * u)
        if u < 1:
            ctx.save(); ctx.translate(cx_, cy_); ctx.rotate(-1.2 * math.sin(math.pi * u))
            C.cat(ctx, 0, 0, 0.75, -1, c, 'sit', 'happy')
            ctx.restore()
            A.speed_lines(ctx, cx_ + 60, cy_ - 60, -1, 1.0)
        else:
            C.cat(ctx, kx + 170, GND + 10, 0.75, -1, c, 'sit', 'closed', munch=True)
    ctx.restore()
    if c < SHAKE6:
        label(ctx, "*sigh.*", 540, 1440, 140, WHITE, 0.03, pop(c, 3, 6))
    elif c < ZING6:
        label(ctx, "*shake shake*", 540, 1440, 130, PURPLE, -0.03, pop(c, SHAKE6, SHAKE6 + 3))
    elif c < JUMP6:
        label(ctx, "*ZING!*", 540, 1440, 170, YEL, 0.03, pop(c, ZING6, ZING6 + 3))
    elif c < LAND6 + 4:
        label(ctx, "*ZOOM!*", 540, 1440, 170, ORANGE, -0.03, pop(c, JUMP6, JUMP6 + 3))
    elif c < ONE6:
        label(ctx, "*crunch crunch*", 540, 1440, 120, ORANGE, 0.03, pop(c, LAND6 + 4, LAND6 + 7))
    else:
        label2(ctx, "\"One shake,", "Dad.\"", WHITE, pop(c, ONE6, ONE6 + 3), 128, col2=GOLD, y=1430)
    return cam_


# ------------------------------------------------------------------ shot 7: medium - Mom's cookie bag (twist) -> loop
CRINK7, ZING7, ZOOM7, CARD7, GOOD7, UP7 = 8, 30, 38, 54, 74, 112


def s7(ctx, f):
    c = f - 470   # 0..144
    cam_ = (1720, 1250, 1.0 + 0.05 * eio(clamp(c / 100)))
    ctx.save(); cam(ctx, *cam_, -3, shake_at(c, [ZOOM7], 5, 6), f, sy=H / 2 + 40)
    room(ctx, c); floor_mess(ctx, c)
    # the cat: munching by the tree, then scrambles back up
    if c < UP7:
        T.tree(ctx, c, sway(c), False)
        C.cat(ctx, 1560, GND + 10, 0.7, 1, c, 'sit', 'closed', munch=True)
    else:
        u = clamp((c - UP7) / 14)
        T.tree(ctx, c, sway(c) + 0.04 * math.sin(c * 1.3), False)
        tx, ty = T.tip_pos(sway(c))
        ctx.save(); ctx.translate(lerp(TREEX - 40, tx, u), lerp(GND - 80, ty + 52, eio(u))); ctx.rotate(-0.4 * (1 - u))
        C.cat(ctx, 0, 0, lerp(0.7, CS, u), 1, c, 'sit', 'smug')
        ctx.restore()
    crinkling = c >= CRINK7
    m = mom(ctx, c, 'smug', 'grin' if c >= GOOD7 else 'smile',
            dict(rsh=120, rel=-40 + (14 * math.sin(c * 2.0) if crinkling and c < ZOOM7 + 20 else 0), lsh=20, lel=-20), x=2150)
    hx_, hy = m['front']
    treat_bag(ctx, hx_, hy - 20, 0.75, -0.2 + (0.2 * math.sin(c * 2.0) if crinkling else 0), cookie=True)
    if crinkling and c < ZOOM7 + 20:
        B.rings(ctx, hx_, hy + 50, c * 1.5, 0.8, 0.8, BLUE)
    if c < ZOOM7:   # Dad slumped by the tree, then his head snaps round
        d = dad(ctx, c, 'closed' if c < ZING7 else 'shock', 'wavy' if c < ZING7 else 'o',
                dict(rsh=10, rel=-10, lsh=10, lel=-10, head=12 if c < ZING7 else -6, torso=6 if c < ZING7 else 0),
                x=1420, f_=1)
        if c >= ZING7:
            label(ctx, "!", d['head'][0], d['head'][1] - d['R'] * 1.9, 110, YEL, 0.0, pop(c, ZING7, ZING7 + 3))
    else:   # zoomed over: begging at her feet, sparkly eyes
        u = clamp((c - ZOOM7) / 6)
        x = lerp(1420, 1880, eio(u))
        d = dad(ctx, c, 'happy', 'grin', dict(rsh=95, rel=-60, lsh=95, lel=-60, head=-6 + 3 * math.sin(c * 0.9)),
                x=x, f_=1, g=GND - 20 * abs(math.sin(c * 0.5)) * (c > ZOOM7 + 8))
        if u < 1:
            A.speed_lines(ctx, x - 40, GND - 300, 1, 1.0)
        else:
            sparkle(ctx, d['head'][0] - d['R'] * 1.3, d['head'][1] - d['R'], 22 + 6 * math.sin(c * 0.7), GOLD)
    ctx.restore()
    card(ctx, 'p2', c, CARD7, UP7 - 2)
    if c >= GOOD7 + 6 and c < UP7:
        life.react_bubble(ctx, KID, P(eye='flat', mouth='flat'), c, GOOD7 + 8, x=210, y=1150, r=100, ring=ORANGE)
    if c < ZING7:
        label(ctx, "*crinkle crinkle*", 540, 1440, 120, BLUE, 0.03, pop(c, CRINK7, CRINK7 + 3))
    elif c < ZOOM7:
        label(ctx, "*ZING!*", 540, 1440, 170, YEL, -0.03, pop(c, ZING7, ZING7 + 3))
    elif c < GOOD7:
        label(ctx, "*ZOOM!*", 540, 1440, 170, ORANGE, 0.03, pop(c, ZOOM7, ZOOM7 + 3))
    elif c < UP7:
        label2(ctx, "MOM: \"Good...", "...boy.\"", WHITE, pop(c, GOOD7, GOOD7 + 3), 118, col2=PINK, y=1430)
    else:
        label(ctx, "*scramble...*", 540, 1440, 130, PURPLE, -0.03, pop(c, UP7, UP7 + 3))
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
