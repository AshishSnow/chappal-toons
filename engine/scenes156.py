"""'CLEAN UP YOUR TOYS!'. Original, general-audience comedy short, 22s (cosy December living room).
Shape (14-day winners: Brussels sprouts 'reverse psychology' 2710, star on top 'Mom needed ONE move' 2261,
neighbor's lights 2289; Santa WATCHING 'works on Dad too' 1207): grown-up tries 3x, escalating fails -> someone
else does it with ONE sentence (reverse psychology) -> twist: it works on Dad too -> loop.
Hook:   medium: Mom pointing + shouting, eye twitch; the kid in a sea of toys zooming a toy car, oblivious.
        "CLEAN UP... YOUR TOYS!!" + 'CLEAN UP YOUR TOYS:'
Beat 1: low-angle Dutch: #1 ASK NICELY  "Sweetie... clean up?" -> "5 more MINUTES!" -> *toss toss* more mess (Dad bubble)
Beat 2: wide: #2 THE COOKIE  "A COOKIE if you clean up!" -> *ZOOM* *CHOMP!* -> back to the toys "...thanks!"
Insert: macro toy box: #3 HELPING  Mom's hand drops a block in *plink* -> kid's hand pulls it out *plink* x2 -> "...NOPE."
Close-up (the one face shot): Mom "THIS ROOM... IS A DISASTER!!" (shout)
Wide:   Dad strolls in with his mug "Bet you CAN'T do it... in 10 SECONDS." -> *ZING!* -> *ZOOOOM!* whirlwind -> spotless *ding!*
Twist:  medium: Mom takes Dad's mug, sly "Bet YOU can't do the dishes in 10 seconds." -> *ZING!* -> *ZOOOOM!*
        PLOT TWIST: IT WORKS ON DAD TOO. Mom "Works EVERY time." -> hook loop."""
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
TEAL = hx('2fbfb0')
KID = dict(A.KID, shirt=hx('1f8bff'))                  # blue sweater
DADC = dict(A.DADC, shirt=hx('22b45a'))                # green sweater
MOM = dict(A.MOM, shirt=hx('ff5fa8'))
N = 660
KD, KK, KM = 1.08, 0.9, 1.04
KIDX, MOMX, DADX = 1130, 1720, 1830
BOXX = 890                                             # toy box (left of the fireplace)

CAPS = {'p1': [[("CLEAN UP", OUT)], [("YOUR TOYS:", GOLD)]],
        'p2': [[("PLOT TWIST:", RED)], [("IT WORKS ON ", OUT), ("DAD", GREEN), (" TOO.", OUT)]]}
scenes13.CAPS = CAPS
card = _card13

# toys: (kind, scatter x, scatter y-offset from GND, colour, letter / seed)
TOYS = [('block', 700, 70, RED, 'A'), ('block', 800, 115, BLUE, 'B'), ('ball', 960, 120, ORANGE, 0),
        ('block', 1290, 130, GOLD, 'C'), ('teddy', 1380, 60, hx('c98a52'), 0), ('block', 1470, 95, GREEN, 'A'),
        ('train', 1010, 40, RED, 0), ('block', 1560, 140, PURPLE, 'B'), ('block', 1240, 60, PINK, 'D'),
        ('ball', 1620, 70, MINT, 1), ('block', 860, 150, ORANGE, 'E'), ('duck', 1520, 20, YEL, 0)]


# ------------------------------------------------------------------ props
def block(ctx, x, y, col, ch, s=1.0, a=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    rect_r(ctx, -34, -34, 68, 68, 8); fl(ctx, col, 4)
    rect_r(ctx, -24, -24, 48, 48, 6); setc(ctx, (1, 1, 1, 0.35)); ctx.fill()
    text(ctx, ch, 0, 2, 40, WHITE, ow=5, shadow=False)
    ctx.restore()


def ball(ctx, x, y, col, s=1.0, a=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    ellipse(ctx, 0, 0, 40, 40); fl(ctx, col, 4)
    ctx.new_path(); ctx.arc(0, 0, 40, -0.6, 0.6); ctx.arc_negative(0, 0, 20, 0.6, -0.6); ctx.close_path(); setc(ctx, WHITE); ctx.fill()
    ellipse(ctx, -14, -16, 8, 6); setc(ctx, (1, 1, 1, 0.8)); ctx.fill()
    ctx.restore()


def teddy(ctx, x, y, col, s=1.0, a=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    for sx in (-1, 1):
        ellipse(ctx, sx * 30, 26, 20, 16); fl(ctx, col, 3)
    ellipse(ctx, 0, 0, 42, 46); fl(ctx, col, 4)
    ellipse(ctx, 0, 6, 24, 26); setc(ctx, hx('f3d9a8')); ctx.fill()
    for sx in (-1, 1):
        ellipse(ctx, sx * 30, -82, 15, 15); fl(ctx, col, 3)
    ellipse(ctx, 0, -60, 38, 34); fl(ctx, col, 4)
    ellipse(ctx, 0, -50, 15, 11); setc(ctx, hx('f3d9a8')); ctx.fill()
    for sx in (-1, 1):
        ellipse(ctx, sx * 13, -66, 5, 6); setc(ctx, INK); ctx.fill()
    ellipse(ctx, 0, -54, 6, 4); setc(ctx, INK); ctx.fill()
    ctx.restore()


def train(ctx, x, y, col, s=1.0, a=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    rect_r(ctx, -60, -50, 80, 46, 8); fl(ctx, col, 4)
    rect_r(ctx, 10, -80, 46, 76, 8); fl(ctx, BLUE, 4)
    rect_r(ctx, 20, -70, 26, 22, 4); setc(ctx, CYAN); ctx.fill()
    rect_r(ctx, -46, -76, 18, 28, 4); fl(ctx, INK, 2)
    for wx in (-40, 0, 36):
        ellipse(ctx, wx, 0, 15, 15); fl(ctx, GOLD, 3)
    ctx.restore()


def duck(ctx, x, y, col, s=1.0, a=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    ellipse(ctx, 0, 0, 44, 30); fl(ctx, col, 4)
    ellipse(ctx, 22, -34, 24, 22); fl(ctx, col, 4)
    poly(ctx, [(40, -36), (64, -30), (40, -24)]); fl(ctx, ORANGE, 3)
    ellipse(ctx, 26, -40, 4, 5); setc(ctx, INK); ctx.fill()
    ctx.restore()


def toy_car(ctx, x, y, s=1.0, a=0.0, col=RED):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    rect_r(ctx, -50, -30, 100, 34, 12); fl(ctx, col, 4)
    rect_r(ctx, -26, -54, 52, 28, 10); fl(ctx, col, 4)
    rect_r(ctx, -18, -48, 36, 18, 6); setc(ctx, CYAN); ctx.fill()
    for wx in (-28, 28):
        ellipse(ctx, wx, 6, 14, 14); fl(ctx, hx('3a3a4a'), 3)
        ellipse(ctx, wx, 6, 5, 5); setc(ctx, WHITE); ctx.fill()
    ctx.restore()


def toy(ctx, t, x, y, s=1.0, a=0.0):
    kind, _, _, col, ch = t
    if kind == 'block':
        block(ctx, x, y, col, ch, s, a)
    elif kind == 'ball':
        ball(ctx, x, y, col, s, a)
    elif kind == 'teddy':
        teddy(ctx, x, y, col, s, a)
    elif kind == 'train':
        train(ctx, x, y, col, s, a)
    else:
        duck(ctx, x, y, col, s, a)


def box_back(ctx, x, g, s=1.0):
    ctx.save(); ctx.translate(x, g); ctx.scale(s, s)
    rect_r(ctx, -130, -190, 260, 26, 8); fl(ctx, hx('7a4a2c'), 4)       # inside rim
    ctx.restore()


def box_front(ctx, x, g, s=1.0, full=0.0, lid=1.0):
    ctx.save(); ctx.translate(x, g); ctx.scale(s, s)
    if full > 0:   # toys poking out of the top
        rnd = random.Random(7)
        for j, tt in enumerate(TOYS[:7]):
            if j / 7 < full:
                toy(ctx, tt, -95 + 32 * j, -190 + rnd.uniform(-8, 14), 0.75, rnd.uniform(-0.4, 0.4))
    rect_r(ctx, -140, -180, 280, 180, 18); fl(ctx, hx('ffb347'), 6)
    for j in range(3):
        rect_r(ctx, -116 + 84 * j, -150, 64, 120, 10); setc(ctx, (RED, TEAL, PURPLE)[j]); ctx.fill()
    text(ctx, "TOYS", 0, -88, 56, WHITE, ow=8, shadow=False)
    ctx.restore()


def mess_draw(ctx, mess, lf, whirl=None):
    """mess 1 = toys scattered, 0 = all in the box. whirl=(x, y, u) - toys orbiting a whirlwind"""
    for i, t in enumerate(TOYS):
        sx, sy = t[1], GND + t[2]
        if whirl is not None:
            wx, wy, u = whirl
            k = clamp(u * 1.6 - i * 0.05)
            if k <= 0:
                toy(ctx, t, sx, sy - 20, 1.0, 0.1 * math.sin(i))
            elif k < 1:
                ang = lf * 0.7 + i * 0.9
                r = 180 * (1 - k) + 40
                px = lerp(wx + r * math.cos(ang), BOXX, eio(k))
                py = lerp(wy - 160 + 0.4 * r * math.sin(ang) - 160 * k, GND - 200, eio(k))
                toy(ctx, t, px, py, 1.0 - 0.3 * k, ang)
            continue
        if mess >= 1:
            toy(ctx, t, sx, sy - 20, 1.0, 0.25 * math.sin(i * 2.1))


def whirlwind(ctx, x, y, lf, a=1.0):
    for j in range(7):
        yy = y - 40 - 70 * j
        r = 70 + 28 * j
        ph = lf * 0.9 + j
        ctx.new_path()
        ellipse(ctx, x + 18 * math.sin(ph), yy, r, r * 0.28)
        setc(ctx, (1, 1, 1, 0.75 * a)); ctx.set_line_width(12); ctx.stroke()
        ctx.new_path(); ctx.arc(x + 18 * math.sin(ph), yy, r, ph % 6.28, ph % 6.28 + 1.4)
        setc(ctx, (0.7, 0.85, 1.0, 0.9 * a)); ctx.set_line_width(8); ctx.stroke()
    for j in range(6):
        ang = lf * 0.5 + j
        sparkle(ctx, x + 220 * math.cos(ang), y - 220 + 140 * math.sin(ang * 1.3), 14, YEL)


def mug(ctx, x, y, s=1.0, lf=0, steam=True):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rect_r(ctx, -26, -50, 52, 56, 10); fl(ctx, hx('ffffff'), 4)
    ctx.new_path(); ctx.arc(30, -24, 14, -1.4, 1.4); ink(ctx, 6); ctx.stroke()
    ellipse(ctx, 0, -10, 10, 8); setc(ctx, RED); ctx.fill()
    if steam:
        for j in range(2):
            ctx.new_path(); ctx.move_to(-8 + 16 * j, -60)
            ctx.curve_to(-20 + 16 * j, -80 + 4 * math.sin(lf * 0.3 + j), 4 + 16 * j, -100, -8 + 16 * j, -120)
            setc(ctx, (1, 1, 1, 0.7)); ctx.set_line_width(5); ctx.stroke()
    ctx.restore()


def dishes(ctx, x, y, n, s=1.0, lf=0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for j in range(n):
        ellipse(ctx, 0, -16 * j, 90, 18); fl(ctx, (WHITE, CYAN)[j % 2], 4)
    for j in range(3):
        sparkle(ctx, -80 + 80 * j, -16 * n - 30 + 10 * math.sin(lf * 0.4 + j), 16, YEL)
    ctx.restore()


# ------------------------------------------------------------------ people
def stand(ctx, ch, x, k, p, f_=1, g=GND):
    return A.stand(ctx, ch, x, k, p, f_, g)


def person(ctx, ch, k, x, lf, seed, eye, mouth, p=None, f_=1, g=GND):
    br = breathe(lf, seed)
    q = dict(eye=blink(eye, lf, seed), mouth=mouth, torso=br['torso'], head=br['head'], lsh=14, lel=-10, rsh=14, rel=-10)
    q.update(p or {})
    return stand(ctx, ch, x, k, P(**q), f_, g)


def kid(ctx, lf, eye='happy', mouth='grin', p=None, x=KIDX, f_=1, g=GND):
    return person(ctx, KID, KK, x, lf, 2, eye, mouth, p, f_, g)


def mom(ctx, lf, eye='glare', mouth='shout', p=None, x=MOMX, f_=-1, g=GND):
    return person(ctx, MOM, KM, x, lf, 4, eye, mouth, p, f_, g)


def dad(ctx, lf, eye='happy', mouth='smile', p=None, x=DADX, f_=-1, g=GND):
    return person(ctx, DADC, KD, x, lf, 1, eye, mouth, p, f_, g)


def kid_playing(ctx, lf, eye='happy', mouth='grin', x=KIDX):
    """kid zooming the toy car through the air, bobbing"""
    k = kid(ctx, lf, eye, mouth, dict(rsh=110 + 25 * math.sin(lf * 0.35), rel=-30, lsh=40, lel=-60, head=6 * math.sin(lf * 0.35)),
            x=x, g=GND - 12 * abs(math.sin(lf * 0.35)))
    hx_, hy = k['front']
    toy_car(ctx, hx_ + 20, hy - 10, 0.9, 0.25 * math.sin(lf * 0.35))
    return k


# ------------------------------------------------------------------ set
def room(ctx, lf, mess=1.0, full=0.0, whirl=None):
    SF.room(ctx, lf, fire=0.5)
    for j in range(13):   # paper snowflake garland
        t = j / 12
        bx = 820 + 1300 * t; by = 360 + 70 * math.sin(math.pi * t)
        ellipse(ctx, bx, by, 14, 18); fl(ctx, (RED, GOLD, GREEN, CYAN)[j % 4], 3)
    box_back(ctx, BOXX, GND - 20)
    box_front(ctx, BOXX, GND - 20, 1.0, full)
    mess_draw(ctx, mess, lf, whirl)


def blurred_room(ctx, cx, cy, z, lf, **kw):
    tmp = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    t = cairo.Context(tmp); cam(t, cx, cy, z, 0, 0, lf); room(t, lf, **kw)
    tmp.flush()
    a = np.ndarray((H, tmp.get_stride() // 4, 4), np.uint8, tmp.get_data())
    a[...] = cv2.GaussianBlur(a, (0, 0), 14); tmp.mark_dirty()
    ctx.set_source_surface(tmp, 0, 0); ctx.paint()


fg_props = SF.fg_props


# ------------------------------------------------------------------ shot 1: hook
HOOKCAM = (1380, 1390, 0.95)


def hook_scene(ctx, lf):
    room(ctx, lf)
    kid_playing(ctx, lf, 'happy', 'grin')
    sh = 3 * math.sin(lf * 1.3)
    m = mom(ctx, lf, 'glare', 'shout', dict(rsh=95, rel=5, lsh=150, lel=-40 + 10 * math.sin(lf * 0.7), head=-8 + sh, torso=-4))
    twitch(ctx, m['head'][0] - m['R'] * 0.75, m['head'][1] - m['R'] * 0.8, lf, 1.0)
    return m


def s1(ctx, f, lf=None):
    lf = f if lf is None else lf
    z = HOOKCAM[2] + 0.05 * eio(pop(lf, 0, 60))
    cam_ = (HOOKCAM[0], HOOKCAM[1], z)
    ctx.save(); cam(ctx, *cam_, 0, shake_at(lf, [0], 6, 8), f)
    hook_scene(ctx, lf)
    ctx.restore()
    card(ctx, 'p1', f, -6 if lf == f else f - lf - 6)
    t = 1 if lf == f else pop(lf, 0, 3)
    label2(ctx, "\"CLEAN UP...", "YOUR TOYS!!\"", WHITE, t, 140, col2=GOLD, y=1440)
    return cam_


# ------------------------------------------------------------------ shot 2: low-angle Dutch - #1 ASK NICELY
MIN2, TOSS2 = 40, 66


def s2(ctx, f):
    c = f - 60   # 0..99
    cam_ = (1420, 1330, 1.12 + 0.04 * c / 100)
    ctx.save(); cam(ctx, *cam_, -5, shake_at(c, [MIN2], 5, 6), f, sy=H / 2 + 80)
    room(ctx, c)
    if c < MIN2:
        kid_playing(ctx, c, 'happy', 'grin')
    elif c < TOSS2:
        kid(ctx, c, 'smug', 'grin', dict(lsh=150, lel=-20, rsh=14, rel=-10, head=-4))     # one finger: 5 more minutes
    else:
        u = (c - TOSS2) % 10 / 10
        kid(ctx, c, 'happy', 'grin', dict(rsh=lerp(40, 170, eio(u)), rel=-20, lsh=40, lel=-60))
        rnd = random.Random(c // 10)
        for j in range(2):   # tossed blocks over his shoulder
            uu = clamp(((c - TOSS2) % 10 + j * 4) / 10)
            block(ctx, KIDX - 60 - 380 * uu, GND - 260 - 260 * math.sin(math.pi * uu), (RED, GOLD, GREEN, PURPLE)[(c // 10 + j) % 4],
                  'ABCDE'[(c // 10 + j) % 5], 1.0, 6 * uu)
    sweet = c < MIN2
    mom(ctx, c, 'happy' if sweet else 'shock', 'smile' if sweet else 'o',
        dict(lsh=60, lel=-120, rsh=60, rel=-120, head=8 if sweet else -6))
    ctx.restore()
    if c >= TOSS2:
        life.react_bubble(ctx, DADC, P(eye='closed', mouth='grin', head=4 * math.sin(c * 0.9)), c, TOSS2 + 4, x=880, y=520, r=100, ring=GREEN)
    label(ctx, "#1: ASK NICELY", 540, 340, 96, WHITE, 0.03, pop(c, 0, 4))
    if c < MIN2:
        label(ctx, "\"Sweetie... clean up?\"", 540, 1440, 112, PINK, -0.03, pop(c, 4, 7))
    elif c < TOSS2:
        label(ctx, "\"5 more MINUTES!\"", 540, 1440, 130, GOLD, 0.03, pop(c, MIN2, MIN2 + 3))
    else:
        label(ctx, "*toss! toss! toss!*", 540, 1440, 120, WHITE, -0.03, pop(c, TOSS2, TOSS2 + 3))
    return cam_


# ------------------------------------------------------------------ shot 3: wide - #2 THE COOKIE
ZOOM3, CHOMP3, BACK3 = 26, 36, 56


def s3(ctx, f):
    c = f - 160   # 0..89
    cam_ = (1360, 1250, 0.86 + 0.03 * c / 90)
    ctx.save(); cam(ctx, *cam_, 2, shake_at(c, [CHOMP3], 6, 8), f)
    room(ctx, c)
    cx_ = 1580
    if c < ZOOM3:
        k = kid_playing(ctx, c, 'happy', 'grin')
    elif c < BACK3:
        kx = lerp(KIDX, cx_, eio(clamp((c - ZOOM3) / 6)))
        kid(ctx, c, 'happy', 'open' if c < CHOMP3 else 'grin', dict(rsh=90, rel=-80, head=-4), x=kx, f_=1)
        if c < CHOMP3 + 4:
            A.speed_lines(ctx, kx - 40, GND - 200, 1, 1 - clamp((c - ZOOM3) / 10))
    else:
        kx = lerp(cx_, KIDX, eio(clamp((c - BACK3) / 6)))
        if c < BACK3 + 6:
            kid(ctx, c, 'happy', 'grin', dict(head=-4), x=kx, f_=-1)
            A.speed_lines(ctx, kx + 40, GND - 200, -1, 1.0)
        else:
            kid_playing(ctx, c, 'happy', 'grin')
    held = c < CHOMP3
    m = mom(ctx, c, 'happy' if c < CHOMP3 else 'shock', 'smile' if c < CHOMP3 else 'o',
            dict(rsh=80, rel=-30, lsh=14, lel=-10))
    if held:
        A.cookie(ctx, m['front'][0] - 26, m['front'][1] - 20, 30)
    elif c < BACK3:
        for j in range(4):   # crumbs
            ellipse(ctx, cx_ + 60 + 30 * j, GND - 300 + 40 * j + 5 * (c - CHOMP3), 6, 5); setc(ctx, A.TAN); ctx.fill()
    ctx.restore()
    label(ctx, "#2: THE COOKIE", 540, 340, 100, WHITE, -0.03, pop(c, 0, 4))
    if c < ZOOM3:
        label2(ctx, "\"A COOKIE if", "you clean up!\"", GOLD, pop(c, 2, 5), 112, col2=WHITE, y=1430)
    elif c < BACK3:
        label(ctx, "*CHOMP!*", 540, 1440, 170, ORANGE, 0.03, pop(c, CHOMP3 - 4, CHOMP3 - 1))
    else:
        label(ctx, "\"...thanks!\"", 540, 1440, 150, WHITE, -0.03, pop(c, BACK3, BACK3 + 3))
    return cam_


# ------------------------------------------------------------------ shot 4: macro insert - #3 HELPING
IN1, OUT1, IN2, OUT2, NOPE4 = 6, 18, 32, 44, 60


def hand(ctx, x, y, ch, a=0.0, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    rect_r(ctx, -70, -560, 140, 420, 50); fl(ctx, ch['shirt'], 6)
    rect_r(ctx, -56, -180, 112, 190, 50); fl(ctx, ch['skin'], 6)
    ctx.restore()


def s4(ctx, f):
    c = f - 250   # 0..89
    blurred_room(ctx, 1100, 1350, 1.6, c)
    ctx.save(); cam(ctx, 540, 960, 1.0 + 0.04 * c / 90, 3, shake_at(c, [NOPE4], 5, 6), f)
    S = 2.4; bx, bg = 540, 1270
    ctx.save(); ctx.translate(bx, bg); ctx.scale(S, S)
    rect_r(ctx, -140, -196, 280, 30, 10); fl(ctx, hx('5a3420'), 4)
    ctx.restore()
    # the toy going in / out
    blk = TOYS[0]; ted = TOYS[4]
    def drop(t0, t1):   # in: from top -> into box; out: box -> up
        if c < t0:
            return None
        if c < t1:
            u = eio(clamp((c - t0) / 8)); return lerp(250, bg - 180 * S - 10, u)
        u = eio(clamp((c - t1) / 7)); return lerp(bg - 180 * S - 10, 200, u)
    for (t0, t1, tt) in ((IN1, OUT1, blk), (IN2, OUT2, ted)):
        y = drop(t0, t1)
        if y is not None and (c < t1 + 10 or tt is ted):
            if c < t1 + 14:
                toy(ctx, tt, bx - 40, y, 2.2, 0.15)
    ctx.save(); ctx.translate(bx, bg); ctx.scale(S, S)
    rect_r(ctx, -140, -180, 280, 180, 18); fl(ctx, hx('ffb347'), 6)
    for j in range(3):
        rect_r(ctx, -116 + 84 * j, -150, 64, 120, 10); setc(ctx, (RED, TEAL, PURPLE)[j]); ctx.fill()
    text(ctx, "TOYS", 0, -88, 56, WHITE, ow=8, shadow=False)
    ctx.restore()
    # Mom's hand (from the top-right) and the kid's hand (from the left)
    for (t0, t1) in ((IN1, OUT1), (IN2, OUT2)):
        if t0 - 4 <= c < t1 - 2:
            u = spring(c, t0 - 4, 6) * (1 - spring(c, t1 - 6, 5))
            hand(ctx, 640, lerp(-100, 600, u), MOM, 0.15)
        if t1 - 4 <= c < t1 + 12:
            u = spring(c, t1 - 4, 5) * (1 - spring(c, t1 + 6, 5))
            hand(ctx, lerp(-200, 380, u), 640 - 300 * clamp((c - t1) / 7), KID, -0.9, 0.85)
    ctx.restore()
    if c >= NOPE4:
        life.react_bubble(ctx, MOM, P(eye='glare', mouth='flat', head=3 * math.sin(c * 0.6)), c, NOPE4, x=820, y=520, r=100, ring=PINK)
    label(ctx, "#3: HELPING", 540, 340, 100, WHITE, 0.03, pop(c, 0, 4))
    if c < OUT1:
        label(ctx, "*plink.*", 540, 1440, 140, WHITE, -0.03, pop(c, IN1 + 6, IN1 + 9))
    elif c < IN2:
        label(ctx, "*plink.*", 540, 1440, 140, GOLD, 0.03, pop(c, OUT1, OUT1 + 3))
    elif c < NOPE4:
        label(ctx, "*plink.* *plink.*", 540, 1440, 124, WHITE, -0.03, pop(c, IN2 + 6, IN2 + 9))
    else:
        label(ctx, "\"...NOPE.\"", 540, 1440, 170, RED, 0.03, pop(c, NOPE4, NOPE4 + 3))
    return (540, 960, 1.0)


# ------------------------------------------------------------------ shot 5: close-up - Mom loses it
SHOUT5 = 8


def s5(ctx, f):
    c = f - 340   # 0..69
    blurred_room(ctx, 1300, 1300, 1.7, c)
    ctx.save(); cam(ctx, 540, 960, 1.02 + 0.06 * c / 70, 0, shake_at(c, [SHOUT5], 8, 10), f)
    sh = c >= SHOUT5
    face(ctx, MOM, P(eye='glare' if sh else blink('shock', c, 4), mouth='shout' if sh else 'flat',
                     head=(5 * math.sin(c * 1.4) if sh else 0), lsh=20, lel=-20, rsh=20, rel=-20), 540, 920, 205, 0, -1)
    ctx.restore()
    if sh:
        twitch(ctx, 700, 660, c, 1.3)
    if c < SHOUT5:
        label(ctx, "*twitch*", 540, 1440, 120, WHITE, 0.03, pop(c, 1, 4))
    else:
        label2(ctx, "\"THIS ROOM...", "IS A DISASTER!!\"", WHITE, pop(c, SHOUT5, SHOUT5 + 3), 128, col2=RED, y=1420)
    return (540, 960, 1.0)


# ------------------------------------------------------------------ shot 6: wide - Dad's ONE sentence
BET6, TEN6, ZING6, ZOOM6, DONE6 = 14, 38, 56, 64, 98


def s6(ctx, f):
    c = f - 410   # 0..129
    cam_ = (1500, 1300, 0.74 + 0.05 * eio(clamp((c - DONE6) / 10)))
    ctx.save(); cam(ctx, *cam_, 0, shake_at(c, [ZING6, DONE6], 6, 8), f)
    u = clamp((c - ZOOM6) / (DONE6 - ZOOM6))
    whirl = (KIDX, GND, u) if ZOOM6 <= c < DONE6 + 2 else None
    room(ctx, c, mess=1.0 if c < ZOOM6 else 0.0, full=0.0 if c < ZOOM6 else (u if c < DONE6 else 1.0), whirl=whirl)
    if c < ZING6:
        kid_playing(ctx, c, 'happy', 'grin')
    elif c < ZOOM6:
        k = kid(ctx, c, 'shock', 'o', dict(head=-8, lsh=40, lel=-60, rsh=40, rel=-60))
        rays(ctx, k['head'][0], k['head'][1], 80, 220, spring(c, ZING6, 4), YEL, 0.4)
    elif c < DONE6:
        whirlwind(ctx, KIDX + 160 * math.sin(c * 0.4), GND, c)
    else:
        k = kid(ctx, c, 'happy', 'grin', dict(lsh=160, lel=-20, rsh=160, rel=-20), g=GND - 30 * spring(c, DONE6, 5) * (1 - spring(c, DONE6 + 8, 6)))
        sparkles_ = [sparkle(ctx, 700 + 180 * j, GND + 40 + 30 * math.sin(c * 0.3 + j), 18 + 6 * math.sin(c * 0.5 + j), YEL) for j in range(6)]
    # Mom (shocked) + Dad strolling in with his coffee
    mom(ctx, c, 'shock' if c >= ZOOM6 else 'glare', 'o' if c >= ZOOM6 else 'flat', dict(lsh=60, lel=-120, rsh=60, rel=-120), x=1580)
    dx = lerp(2350, DADX, eio(clamp(c / 12)))
    d = dad(ctx, c, 'smug', 'smile', dict(rsh=70, rel=-120, lsh=14, lel=-10, head=-4), x=dx)
    mug(ctx, d['front'][0] - 18, d['front'][1] + 10, 1.0, c)
    ctx.restore()
    if c < BET6:
        label(ctx, "*sip.*", 540, 1440, 130, WHITE, -0.03, pop(c, 4, 7))
    elif c < TEN6:
        label2(ctx, "\"Bet you CAN'T", "clean it up...\"", WHITE, pop(c, BET6, BET6 + 3), 116, col2=WHITE, y=1430)
    elif c < ZING6:
        label(ctx, "\"...in 10 SECONDS.\"", 540, 1440, 126, GOLD, 0.03, pop(c, TEN6, TEN6 + 3))
    elif c < ZOOM6:
        label(ctx, "*ZING!*", 540, 1440, 180, YEL, -0.03, pop(c, ZING6, ZING6 + 3))
    elif c < DONE6:
        label(ctx, "*ZOOOOOM!*", 540, 1440, 170, CYAN, 0.03, pop(c, ZOOM6, ZOOM6 + 3))
    else:
        label(ctx, "*ding!* \"DONE!!\"", 540, 1440, 140, GOLD, -0.03, pop(c, DONE6, DONE6 + 3))
    return cam_


# ------------------------------------------------------------------ shot 7: medium - Mom uses it on Dad (twist)
BET7, ZING7, ZOOM7, CARD7, EVERY7 = 4, 28, 36, 42, 50


def s7(ctx, f):
    c = f - 540   # 0..74
    cam_ = (1770, 1330, 1.1 + 0.03 * c / 75)
    ctx.save(); cam(ctx, *cam_, -3, shake_at(c, [ZING7], 6, 8), f, sy=H / 2 + 40)
    room(ctx, c, mess=0.0, full=1.0)
    m = mom(ctx, c, 'smug', 'smile', dict(rsh=70, rel=-120, lsh=14, lel=-10, head=-6), x=1620, f_=1)
    mug(ctx, m['front'][0] + 18, m['front'][1] + 10, 1.0, c)
    if c < ZING7:
        d = dad(ctx, c, 'happy', 'smile', dict(lsh=60, lel=-120, rsh=60, rel=-120), x=1940)
    elif c < ZOOM7:
        d = dad(ctx, c, 'shock', 'o', dict(lsh=40, lel=-60, rsh=40, rel=-60, head=-8), x=1940)
        rays(ctx, d['head'][0], d['head'][1], 90, 240, spring(c, ZING7, 4), YEL, 0.4)
    else:
        if c < ZOOM7 + 12:
            whirlwind(ctx, 1940 + 60 * math.sin(c * 0.5), GND, c)
        else:
            u = spring(c, ZOOM7 + 12, 5)
            d = dad(ctx, c, 'happy', 'grin', dict(lsh=60, lel=-120, rsh=60, rel=-120, head=-6), x=1940,
                    g=GND - 40 * u * (1 - spring(c, ZOOM7 + 20, 6)))
            dishes(ctx, d['front'][0] - 10, d['front'][1] + 10, 7, 1.0, c)
    ctx.restore()
    if c >= CARD7:
        card(ctx, 'p2', c, CARD7, 200)
    if c < ZING7:
        label2(ctx, "\"Bet YOU can't do", "the dishes in 10 seconds.\"", WHITE, pop(c, BET7, BET7 + 3), 96, col2=GOLD, y=1430)
    elif c < ZOOM7:
        label(ctx, "*ZING!*", 540, 1440, 180, YEL, -0.03, pop(c, ZING7, ZING7 + 3))
    elif c < EVERY7:
        label(ctx, "*ZOOOOOM!*", 540, 1440, 170, CYAN, 0.03, pop(c, ZOOM7, ZOOM7 + 3))
    else:
        label(ctx, "\"Works EVERY time.\"", 540, 1440, 124, PINK, -0.03, pop(c, EVERY7, EVERY7 + 3))
    return cam_


def s_loop(ctx, f):
    return s1(ctx, f, f - 615 + 2)


SHOTS = [(0, s1), (60, s2), (160, s3), (250, s4), (340, s5), (410, s6), (540, s7), (615, s_loop)]
CUTS = [60, 160, 250, 340, 410, 540, 615]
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
    else:
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", "30", "-i", "-",
                              "-i", "out/clean_up_toys_audio.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-profile:v", "high", "-level", "4.2",
                              "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-g", "30", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                              "-shortest", "-movflags", "+faststart", sys.argv[2]], stdin=subprocess.PIPE)
        for f in range(N):
            p.stdin.write(bytes(render1(f).get_data()))
        p.stdin.close(); p.wait()
