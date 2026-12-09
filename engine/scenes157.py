"""'WHERE ARE MY GLASSES?!'. Original, general-audience comedy short, 22s (cosy December living room).
Shape (14-day winners: Brussels sprouts 2710, star on top 'Mom needed ONE move' 2261, neighbor's lights 2289;
'works on Dad too' 1207): grown-up tries 3x, escalating -> someone else solves it in ONE move -> twist: the other
parent does the exact same thing -> loop.
Hook:   medium: Mom squinting at a Christmas card held at arm's length, glasses ON TOP OF HER HEAD (sparkle);
        the kid deadpan, pointing at his own head. "WHERE ARE... MY GLASSES?!" + 'MOM LOOKING FOR HER GLASSES:'
Beat 1: low-angle Dutch: #1 THE CUSHIONS  *FWUMP! FWUMP!* cushions fly -> "...a SOCK." (kid bubble points up)
Beat 2: wide: #2 THE TRASH  bin upended over her head *RUSTLE!* -> bin stuck on her head "...NOPE."
Insert: macro: #3 MAGNIFYING GLASS  giant eye sweeping the rug *squint...* -> "...a CRUMB."
Close-up (the one face shot): Mom "I LOOKED... EVERYWHERE!!" (shout) - glasses still on her head
Wide:   kid *sigh.* -> walks over, hops *tap tap* -> glasses drop onto her nose *ding!* -> "...oh." / "ONE move."
Twist:  medium: Dad gropes in, squinting, glasses on HIS head "Honey... seen MY glasses?" -> Mom + kid point up
        PLOT TWIST: DAD'S ARE ON HIS HEAD. -> hook loop."""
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
GLR = hx('d0263a')                                       # Mom's red frames
GLD = hx('2a2026')                                       # Dad's dark frames
KID = dict(A.KID, shirt=hx('ff8a1f'))                    # orange sweater
DADC = dict(A.DADC, shirt=hx('1f8bff'))                  # blue sweater
MOM = dict(A.MOM, shirt=hx('8a3cff'))                    # purple sweater
MOM_ON = dict(MOM, glasses=GLR)
DAD_ON = dict(DADC, glasses=GLD)
N = 660
KD, KK, KM = 1.08, 0.9, 1.04
KIDX, MOMX, DADX = 1080, 1560, 1900

CAPS = {'p1': [[("MOM LOOKING FOR", OUT)], [("HER GLASSES:", PURPLE)]],
        'p2': [[("PLOT TWIST:", RED)], [("DAD'S ARE ON ", OUT), ("HIS HEAD.", BLUE)]]}
scenes13.CAPS = CAPS
card = _card13


# ------------------------------------------------------------------ props
def specs(ctx, x, y, w, col, a=0.0, shine=0.0, lf=0):
    """a pair of glasses seen from the front, centred at x,y, total width w"""
    r = w * 0.24
    ctx.save(); ctx.translate(x, y); ctx.rotate(a)
    for sx in (-1, 1):
        ellipse(ctx, sx * w * 0.26, 0, r, r * 0.86); setc(ctx, (0.85, 0.95, 1.0, 0.55)); ctx.fill()
        ellipse(ctx, sx * w * 0.26 - r * 0.3, -r * 0.3, r * 0.22, r * 0.16); setc(ctx, (1, 1, 1, 0.9)); ctx.fill()
        ellipse(ctx, sx * w * 0.26, 0, r, r * 0.86); setc(ctx, col); ctx.set_line_width(max(4, w * 0.06)); ctx.stroke()
    ctx.move_to(-w * 0.26 + r, -r * 0.1); ctx.curve_to(-w * 0.05, -r * 0.5, w * 0.05, -r * 0.5, w * 0.26 - r, -r * 0.1)
    setc(ctx, col); ctx.set_line_width(max(4, w * 0.06)); ctx.stroke()
    ctx.restore()
    if shine > 0:
        sparkle(ctx, x + w * 0.5, y - w * 0.25, 14 + 6 * math.sin(lf * 0.5), YEL)


def on_head(ctx, b, col, lf, shine=1.0, a=-0.12):
    hx_, hy = b['head']; R = b['R']
    specs(ctx, hx_ - R * 0.02, hy - R * 0.86, R * 1.25, col, a, shine, lf)


def xmas_card(ctx, x, y, s=1.0, a=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    rect_r(ctx, -54, -70, 108, 140, 8); fl(ctx, hx('fffaf0'), 4)
    poly(ctx, [(0, -50), (34, 22), (-34, 22)]); fl(ctx, GREEN, 3)
    rect_r(ctx, -8, 22, 16, 16, 3); setc(ctx, hx('8a5a3a')); ctx.fill()
    sparkle(ctx, 0, -54, 12, GOLD)
    for j in range(3):
        ctx.move_to(-36, 48 + 0 * j); ctx.line_to(36, 48)
    ellipse(ctx, -20, -8, 5, 5); setc(ctx, RED); ctx.fill()
    ellipse(ctx, 14, 6, 5, 5); setc(ctx, GOLD); ctx.fill()
    ctx.restore()


def cushion(ctx, x, y, col, s=1.0, a=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    ctx.new_path(); ctx.move_to(-70, -50); ctx.curve_to(-20, -40, 20, -40, 70, -50); ctx.curve_to(60, 0, 60, 0, 70, 50)
    ctx.curve_to(20, 40, -20, 40, -70, 50); ctx.curve_to(-60, 0, -60, 0, -70, -50); ctx.close_path(); fl(ctx, col, 5)
    ellipse(ctx, 0, 0, 10, 8); setc(ctx, (1, 1, 1, 0.6)); ctx.fill()
    ctx.restore()


def sock(ctx, x, y, s=1.0, a=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    ctx.new_path(); ctx.move_to(-18, -60); ctx.line_to(18, -60); ctx.line_to(18, 10); ctx.curve_to(18, 40, 60, 30, 60, 50)
    ctx.curve_to(60, 70, 0, 70, -18, 40); ctx.close_path(); fl(ctx, hx('7fe3ff'), 4)
    for j in range(3):
        rect_r(ctx, -18, -54 + 16 * j, 36, 7, 2); setc(ctx, RED); ctx.fill()
    ctx.restore()


def couch(ctx, x, lf):
    """little teal loveseat (left of the hook) - cushions get thrown off it"""
    ctx.save(); ctx.translate(x, GND)
    rect_r(ctx, -250, -280, 500, 200, 50); fl(ctx, TEAL, 6)
    rect_r(ctx, -270, -170, 540, 150, 40); fl(ctx, hx('27a898'), 6)
    for sx in (-1, 1):
        rect_r(ctx, sx * 250 - 45, -220, 90, 200, 40); fl(ctx, hx('2fbfb0'), 6)
        rect_r(ctx, sx * 210 - 12, -20, 24, 30, 6); setc(ctx, hx('6b4a2a')); ctx.fill()
    ctx.restore()


def trash_bin(ctx, x, y, s=1.0, a=0.0, flip=False):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a + (math.pi if flip else 0)); ctx.scale(s, s)
    poly(ctx, [(-70, -110), (70, -110), (55, 30), (-55, 30)]); fl(ctx, hx('ff5fa8'), 5)
    for j in range(4):
        ctx.move_to(-45 + 30 * j, -95); ctx.line_to(-38 + 25 * j, 18)
    setc(ctx, hx('d94a8a')); ctx.set_line_width(5); ctx.stroke()
    rect_r(ctx, -80, -122, 160, 22, 8); fl(ctx, hx('ff8ac0'), 4)
    ctx.restore()


def paper_ball(ctx, x, y, r, col, a=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a)
    ctx.new_path()
    for j in range(9):
        ang = j / 9 * 6.283; rr = r * (0.85 + 0.15 * ((j * 37) % 5) / 4)
        (ctx.move_to if j == 0 else ctx.line_to)(rr * math.cos(ang), rr * math.sin(ang))
    ctx.close_path(); fl(ctx, col, 3)
    ctx.move_to(-r * 0.4, -r * 0.2); ctx.line_to(r * 0.2, r * 0.3); ink(ctx, 2); ctx.stroke()
    ctx.restore()


def magnifier(ctx, x, y, r, a=0.6):
    ctx.save(); ctx.translate(x, y)
    ctx.save(); ctx.rotate(a)
    rect_r(ctx, -28, r + 4, 56, r * 1.3, 24); fl(ctx, hx('8a3cff'), 6)
    ctx.restore()
    ellipse(ctx, 0, 0, r + 22, r + 22); fl(ctx, GOLD, 7)
    ctx.restore()


def big_eye(ctx, x, y, s, lf, look=0.0, blink_=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ellipse(ctx, 0, 0, 230, 150 * (1 - 0.9 * blink_)); fl(ctx, WHITE, 6)
    if blink_ < 0.6:
        ctx.save(); ellipse(ctx, 0, 0, 230, 150 * (1 - 0.9 * blink_)); ctx.clip()
        ellipse(ctx, 60 * look, 10, 110, 110); fl(ctx, hx('6b3a1f'), 5)
        ellipse(ctx, 60 * look, 10, 56, 56); setc(ctx, INK); ctx.fill()
        ellipse(ctx, 60 * look - 30, -26, 22, 18); setc(ctx, WHITE); ctx.fill()
        ellipse(ctx, 60 * look + 26, 36, 9, 8); setc(ctx, WHITE); ctx.fill()
        ctx.restore()
    for j in range(5):   # lashes
        ang = -2.6 + j * 0.27
        ctx.move_to(250 * math.cos(ang) * 0.92, 160 * math.sin(ang) * 0.92 * (1 - 0.9 * blink_))
        ctx.line_to(300 * math.cos(ang), 215 * math.sin(ang) * (1 - 0.6 * blink_))
    ink(ctx, 10); ctx.stroke()
    # squint brow
    ctx.move_to(-230, -200 + 30 * math.sin(lf * 0.3)); ctx.curve_to(-80, -250, 80, -250, 230, -170); ink(ctx, 16); ctx.stroke()
    ctx.restore()


def rug_closeup(ctx, lf):
    ctx.set_source(vgrad(ctx, 0, 0, 0, H, [(0, hx('ffd98a')), (1, hx('ffb347'))])); ctx.paint()
    rnd = random.Random(5)
    for j in range(40):
        x = rnd.uniform(0, W); y = rnd.uniform(0, H)
        ctx.move_to(x, y); ctx.line_to(x + rnd.uniform(-30, 30), y + 40)
    setc(ctx, (0.85, 0.55, 0.2, 0.6)); ctx.set_line_width(6); ctx.stroke()
    for j in range(6):
        ellipse(ctx, 540, 960, 300 + 180 * j, 130 + 80 * j); setc(ctx, (0.9, 0.6, 0.25, 0.25)); ctx.set_line_width(14); ctx.stroke()


def arrow_at(ctx, x, y, lf, ang=-2.4, col=None, L=150):
    """bouncing hand-drawn arrow pointing at (x, y), coming from direction ang"""
    col = col or YEL
    b = 14 * abs(math.sin(lf * 0.35))
    ctx.save(); ctx.translate(x + math.cos(ang) * (40 + b), y + math.sin(ang) * (40 + b)); ctx.rotate(ang)
    ctx.scale(1.5, 1.5); poly(ctx, [(0, 0), (52, -38), (52, -14), (L, -14), (L, 14), (52, 14), (52, 38)]); fl(ctx, col, 4)
    ctx.restore()


# ------------------------------------------------------------------ people
def person(ctx, ch, k, x, lf, seed, eye, mouth, p=None, f_=1, g=GND):
    br = breathe(lf, seed)
    q = dict(eye=blink(eye, lf, seed), mouth=mouth, torso=br['torso'], head=br['head'], lsh=14, lel=-10, rsh=14, rel=-10)
    q.update(p or {})
    return A.stand(ctx, ch, x, k, P(**q), f_, g)


def kid(ctx, lf, eye='normal', mouth='flat', p=None, x=KIDX, f_=1, g=GND):
    return person(ctx, KID, KK, x, lf, 2, eye, mouth, p, f_, g)


def mom(ctx, lf, eye='glare', mouth='flat', p=None, x=MOMX, f_=-1, g=GND, on=False):
    return person(ctx, MOM_ON if on else MOM, KM, x, lf, 4, eye, mouth, p, f_, g)


def dad(ctx, lf, eye='glare', mouth='o', p=None, x=DADX, f_=-1, g=GND, on=False):
    return person(ctx, DAD_ON if on else DADC, KD, x, lf, 1, eye, mouth, p, f_, g)


POINT_UP = dict(rsh=140, rel=30, lsh=14, lel=-10)


def mom_squint(ctx, lf, x=MOMX, mouth='shout', shine=1.0, head_amp=1.0):
    """Mom holding the card at arm's length, squinting, glasses up on her head"""
    sh = 3 * math.sin(lf * 1.3) * head_amp
    m = mom(ctx, lf, 'glare', mouth, dict(rsh=100, rel=10, lsh=150, lel=-50 + 12 * math.sin(lf * 0.6), head=-10 + sh, torso=-6), x=x)
    xmas_card(ctx, m['front'][0] - 40, m['front'][1] + 30, 0.95, 0.15 + 0.05 * math.sin(lf * 0.6))
    on_head(ctx, m, GLR, lf, shine)
    return m


# ------------------------------------------------------------------ set
def room(ctx, lf):
    A.room(ctx, lf)
    couch(ctx, 620, lf)


def blurred_room(ctx, cx, cy, z, lf):
    tmp = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    t = cairo.Context(tmp); cam(t, cx, cy, z, 0, 0, lf); room(t, lf)
    tmp.flush()
    a = np.ndarray((H, tmp.get_stride() // 4, 4), np.uint8, tmp.get_data())
    a[...] = cv2.GaussianBlur(a, (0, 0), 14); tmp.mark_dirty()
    ctx.set_source_surface(tmp, 0, 0); ctx.paint()


fg_props = SF.fg_props


# ------------------------------------------------------------------ shot 1: hook
HOOKCAM = (1340, 1390, 0.95)


def hook_scene(ctx, lf):
    room(ctx, lf)
    k = kid(ctx, lf, 'smug' if (lf // 20) % 2 else 'normal', 'flat', dict(POINT_UP, head=-4 + 2 * math.sin(lf * 0.4)))
    m = mom_squint(ctx, lf)
    sweat(ctx, m['head'][0] + m['R'] * 0.9, m['head'][1] - m['R'] * 0.4, lf, 0.8)
    arrow_at(ctx, m['head'][0] - m['R'] * 0.5, m['head'][1] - m['R'] * 1.0, lf, -2.5)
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
    label2(ctx, "\"WHERE ARE...", "MY GLASSES?!\"", WHITE, t, 140, col2=GOLD, y=1440)
    return cam_


# ------------------------------------------------------------------ shot 2: low-angle Dutch - #1 THE CUSHIONS
SOCK2 = 62
CUSH = [(PINK, 8), (GOLD, 18), (RED, 28), (MINT, 38), (PURPLE, 48)]


def s2(ctx, f):
    c = f - 60   # 0..99
    cam_ = (820, 1330, 1.1 + 0.04 * c / 100)
    ctx.save(); cam(ctx, *cam_, -5, shake_at(c, [t for _, t in CUSH], 4, 4), f, sy=H / 2 + 80)
    room(ctx, c)
    mx = 860
    if c < SOCK2:
        u = (c % 10) / 10
        m = mom(ctx, c, 'glare', 'o', dict(lsh=lerp(60, 170, eio(u)), lel=-30, rsh=lerp(170, 60, eio(u)), rel=-30, torso=-18, head=-8), x=mx, f_=-1)
    else:
        m = mom(ctx, c, 'shock', 'flat', dict(rsh=160, rel=-20, lsh=14, lel=-10, head=-6), x=mx, f_=-1)
        sock(ctx, m['front'][0] - 60, m['front'][1] - 120 + 6 * math.sin(c * 0.5), 1.3, 0.2)
    on_head(ctx, m, GLR, c, 1.0)
    for col, t0 in CUSH:   # cushions flying over her shoulder
        if c >= t0:
            u = clamp((c - t0) / 14)
            cushion(ctx, lerp(620, 1350, u), GND - 200 - 420 * math.sin(math.pi * u) + 260 * u * u, col, 1.0, 5 * u)
    ctx.restore()
    if c >= SOCK2 - 2:
        life.react_bubble(ctx, KID, P(eye='smug', mouth='flat', **POINT_UP, head=3 * math.sin(c * 0.6)), c, SOCK2 + 6, x=820, y=560, r=100, ring=ORANGE)
    label(ctx, "#1: THE CUSHIONS", 540, 340, 96, WHITE, 0.03, pop(c, 0, 4))
    if c < SOCK2:
        label(ctx, "*FWUMP! FWUMP!*", 540, 1440, 124, WHITE, -0.03, pop(c, 8, 11))
    else:
        label(ctx, "\"...a SOCK.\"", 540, 1440, 150, CYAN, 0.03, pop(c, SOCK2, SOCK2 + 3))
    return cam_


# ------------------------------------------------------------------ shot 3: wide - #2 THE TRASH
FLIP3, STUCK3, NOPE3 = 18, 52, 64


def s3(ctx, f):
    c = f - 160   # 0..89
    cam_ = (1360, 1250, 0.86 + 0.03 * c / 90)
    ctx.save(); cam(ctx, *cam_, 2, shake_at(c, [STUCK3], 7, 9), f)
    room(ctx, c)
    kid(ctx, c, 'smug', 'flat', dict(lsh=60, lel=-120, rsh=60, rel=-120), x=900)
    mx = 1450
    if c < STUCK3:
        m = mom(ctx, c, 'glare', 'o' if c >= FLIP3 else 'flat', dict(lsh=170, lel=-10, rsh=170, rel=-10, head=-8), x=mx)
        on_head(ctx, m, GLR, c, 1.0)
        hx_, hy = m['head']
        u = spring(c, 2, 8)
        by = hy - m['R'] * 2.4
        trash_bin(ctx, hx_, by, 1.0, 0.0, flip=(c >= FLIP3))
        if c >= FLIP3:   # paper balls raining out
            rnd = random.Random(3)
            for j in range(14):
                t0 = FLIP3 + j * 2
                if c >= t0:
                    uu = (c - t0) / 14
                    px = hx_ + rnd.uniform(-60, 60) + rnd.uniform(-260, 260) * uu
                    py = by + 60 + 900 * uu * uu
                    if py < GND + 80:
                        paper_ball(ctx, px, py, rnd.uniform(22, 34), (WHITE, RED, GOLD, GREEN, CYAN)[j % 5], uu * 6)
    else:
        bob = 10 * math.sin(c * 0.7)
        m = mom(ctx, c, 'glare', 'flat', dict(lsh=60, lel=-60 + 30 * math.sin(c * 0.5), rsh=60, rel=-60 - 30 * math.sin(c * 0.5), head=bob * 0.5), x=mx)
        hx_, hy = m['head']
        trash_bin(ctx, hx_, hy - m['R'] * 0.2 - 30 * (1 - spring(c, STUCK3, 5)), 1.25, 0.08 * math.sin(c * 0.4), flip=True)
    rnd = random.Random(9)
    for j in range(14):   # paper on the floor
        if c >= FLIP3 + 14 + j * 2:
            paper_ball(ctx, 1150 + rnd.uniform(-60, 660), GND + rnd.uniform(10, 90), rnd.uniform(22, 32), (WHITE, RED, GOLD, GREEN, CYAN)[j % 5], j)
    ctx.restore()
    label(ctx, "#2: THE TRASH", 540, 340, 100, WHITE, -0.03, pop(c, 0, 4))
    if c < FLIP3:
        label(ctx, "\"MAYBE... in here?\"", 540, 1440, 112, WHITE, 0.02, pop(c, 2, 5))
    elif c < STUCK3:
        label(ctx, "*RUSTLE! RUSTLE!*", 540, 1440, 124, GOLD, 0.03, pop(c, FLIP3, FLIP3 + 3))
    elif c < NOPE3:
        label(ctx, "*THUNK.*", 540, 1440, 170, PINK, -0.03, pop(c, STUCK3, STUCK3 + 3))
    else:
        label(ctx, "\"...NOPE.\"", 540, 1440, 170, RED, 0.03, pop(c, NOPE3, NOPE3 + 3))
    return cam_


# ------------------------------------------------------------------ shot 4: macro insert - #3 MAGNIFYING GLASS
CRUMB4 = 56


def s4(ctx, f):
    c = f - 250   # 0..89
    rug_closeup(ctx, c)
    ctx.save(); cam(ctx, 540, 960, 1.0 + 0.04 * c / 90, 3, shake_at(c, [CRUMB4], 5, 6), f)
    # a crumb on the rug, then the lens sweeps
    ellipse(ctx, 640, 1080, 26, 20); fl(ctx, A.TAN, 4)
    for j in range(3):
        ellipse(ctx, 610 + 30 * j, 1062 + 10 * (j % 2), 5, 4); setc(ctx, A.CHIP); ctx.fill()
    if c < CRUMB4:
        lx = 540 + 220 * math.sin(c * 0.13); ly = 960 + 90 * math.cos(c * 0.17); look = math.sin(c * 0.25)
    else:
        u = spring(c, CRUMB4, 6)
        lx = lerp(540 + 220 * math.sin(CRUMB4 * 0.13), 640, u); ly = lerp(960 + 90 * math.cos(CRUMB4 * 0.17), 1080, u); look = 0
    r = 300
    magnifier(ctx, lx, ly, r)
    ctx.save(); ellipse(ctx, lx, ly, r, r); ctx.clip()
    ctx.set_source_rgb(*hx('ffe2a8')); ctx.paint()
    big_eye(ctx, lx, ly, 0.95, c, look, 1.0 if (c % 40) in (20, 21, 22) else 0.0)
    ctx.restore()
    ellipse(ctx, lx, ly, r, r); ink(ctx, 8); ctx.stroke()
    ellipse(ctx, lx - r * 0.45, ly - r * 0.5, 60, 30); setc(ctx, (1, 1, 1, 0.45)); ctx.fill()
    ctx.restore()
    if c >= CRUMB4:
        life.react_bubble(ctx, KID, P(eye='closed', mouth='flat', lsh=170, lel=-150, head=4), c, CRUMB4 + 4, x=860, y=560, r=100, ring=ORANGE)
    label(ctx, "#3: MAGNIFYING GLASS", 540, 340, 84, WHITE, 0.03, pop(c, 0, 4))
    if c < CRUMB4:
        label(ctx, "*squint... squint...*", 540, 1460, 112, WHITE, -0.03, pop(c, 6, 9))
    else:
        label(ctx, "\"...a CRUMB.\"", 540, 1460, 160, GOLD, 0.03, pop(c, CRUMB4, CRUMB4 + 3))
    return (540, 960, 1.0)


# ------------------------------------------------------------------ shot 5: close-up - Mom loses it
SHOUT5 = 8


def s5(ctx, f):
    c = f - 340   # 0..69
    blurred_room(ctx, 1300, 1300, 1.7, c)
    ctx.save(); cam(ctx, 540, 960, 1.02 + 0.06 * c / 70, 0, shake_at(c, [SHOUT5], 8, 10), f)
    sh = c >= SHOUT5
    hd = (5 * math.sin(c * 1.4) if sh else 0)
    face(ctx, MOM, P(eye='glare', mouth='shout' if sh else 'flat', head=hd, lsh=20, lel=-20, rsh=20, rel=-20), 540, 960, 200, 0, -1)
    specs(ctx, 540, 960 - 200 * 0.88, 250, GLR, -0.12, 1.0, c)
    ctx.restore()
    if sh:
        twitch(ctx, 330, 720, c, 1.3)
    if c < SHOUT5:
        label(ctx, "*twitch*", 540, 1460, 120, WHITE, 0.03, pop(c, 1, 4))
    else:
        label2(ctx, "\"I LOOKED...", "EVERYWHERE!!\"", WHITE, pop(c, SHOUT5, SHOUT5 + 3), 132, col2=RED, y=1440)
    return (540, 960, 1.0)


# ------------------------------------------------------------------ shot 6: wide - the kid, ONE move
SIGH6, WALK6, TAP6, DROP6, OH6, ONE6 = 4, 16, 40, 56, 74, 96


def s6(ctx, f):
    c = f - 410   # 0..129
    cam_ = (1360, 1300, 0.78 + 0.08 * eio(clamp((c - DROP6) / 14)))
    ctx.save(); cam(ctx, *cam_, 0, shake_at(c, [DROP6], 5, 6), f)
    room(ctx, c)
    mx = MOMX
    on = c >= DROP6 + 6
    if not on:
        m = mom_squint(ctx, c, mx, 'o', 1.0, 0.4)
    else:
        m = mom(ctx, c, 'happy' if c < OH6 else 'shock', 'smile' if c < OH6 else 'o',
                dict(rsh=100, rel=10, lsh=150, lel=-40, head=-4), x=mx, on=True)
        xmas_card(ctx, m['front'][0] - 10, m['front'][1] - 10, 0.95, 0.15)
    kx = lerp(KIDX, mx - 190, eio(clamp((c - WALK6) / 16)))
    hop = 0.0
    if TAP6 <= c < DROP6 + 6:
        hop = 70 * abs(math.sin((c - TAP6) * 0.35))
    if c < TAP6:
        kid(ctx, c, 'closed' if c < WALK6 else 'normal', 'flat', dict(lsh=14, lel=-10, rsh=14, rel=-10, head=6 if c < WALK6 else 0), x=kx)
    elif c < DROP6 + 6:
        kid(ctx, c, 'normal', 'flat', dict(rsh=150, rel=-30), x=kx, g=GND - hop)
    else:
        kid(ctx, c, 'smug', 'smile', dict(lsh=60, lel=-120, rsh=60, rel=-120), x=kx)
    if DROP6 <= c < DROP6 + 6:   # glasses sliding down onto her nose
        u = eio((c - DROP6) / 6)
        hx_, hy = m['head']; R = m['R']
        specs(ctx, hx_, lerp(hy - R * 0.86, hy - R * 0.1, u), R * 1.25, GLR, -0.12 * (1 - u), 0, c)
    if c >= DROP6 + 6:
        rays(ctx, m['head'][0], m['head'][1], 90, 230, spring(c, DROP6 + 6, 4), YEL, 0.35)
        for j in range(4):
            sparkle(ctx, m['head'][0] - 160 + 110 * j, m['head'][1] - 170 + 20 * math.sin(c * 0.4 + j), 16, YEL)
    ctx.restore()
    if c < WALK6:
        label(ctx, "*sigh.*", 540, 1440, 140, WHITE, -0.03, pop(c, SIGH6, SIGH6 + 3))
    elif c < TAP6:
        label(ctx, "*step step step*", 540, 1440, 120, WHITE, 0.02, pop(c, WALK6, WALK6 + 3))
    elif c < DROP6:
        label(ctx, "*tap tap*", 540, 1440, 150, ORANGE, 0.03, pop(c, TAP6, TAP6 + 3))
    elif c < OH6:
        label(ctx, "*ding!*", 540, 1440, 170, GOLD, -0.03, pop(c, DROP6 + 4, DROP6 + 7))
    elif c < ONE6:
        label(ctx, "\"...oh.\"", 540, 1440, 170, PINK, 0.03, pop(c, OH6, OH6 + 3))
    else:
        label(ctx, "\"ONE move, Mom.\"", 540, 1440, 130, ORANGE, -0.03, pop(c, ONE6, ONE6 + 3))
    return cam_


# ------------------------------------------------------------------ shot 7: medium - Dad (twist)
ASK7, POINT7, CARD7 = 4, 34, 40


def s7(ctx, f):
    c = f - 540   # 0..74
    cam_ = (1560, 1330, 1.04 + 0.03 * c / 75)
    ctx.save(); cam(ctx, *cam_, -3, shake_at(c, [POINT7], 5, 6), f, sy=H / 2 + 40)
    room(ctx, c)
    pt = c >= POINT7
    k = kid(ctx, c, 'smug' if pt else 'normal', 'flat', dict(POINT_UP) if pt else dict(lsh=60, lel=-120, rsh=60, rel=-120), x=1240)
    m = mom(ctx, c, 'smug' if pt else 'shock', 'smile' if pt else 'o',
            dict(rsh=140, rel=30, lsh=14, lel=-10, head=-4) if pt else dict(lsh=14, lel=-10, rsh=14, rel=-10), x=1480, on=True)
    dx = lerp(2300, 1800, eio(clamp(c / 12)))
    d = dad(ctx, c, 'glare', 'o', dict(lsh=150, lel=-30 + 15 * math.sin(c * 0.5), rsh=110, rel=-10 + 15 * math.cos(c * 0.5), head=-8 + 3 * math.sin(c * 0.9)), x=dx)
    on_head(ctx, d, GLD, c, 1.0)
    if pt:
        arrow_at(ctx, d['head'][0] - d['R'] * 0.5, d['head'][1] - d['R'] * 1.0, c, -2.6)
        for j in range(3):
            sparkle(ctx, d['head'][0] - 80 + 80 * j, d['head'][1] - d['R'] * 1.5 + 10 * math.sin(c * 0.5 + j), 16, YEL)
    ctx.restore()
    if c >= CARD7:
        card(ctx, 'p2', c, CARD7, 200)
    if c < POINT7:
        label2(ctx, "\"Honey... have you", "seen MY glasses?\"", WHITE, pop(c, ASK7, ASK7 + 3), 104, col2=BLUE, y=1430)
    else:
        label(ctx, "*point.* *point.*", 540, 1440, 130, GOLD, 0.03, pop(c, POINT7, POINT7 + 3))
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
                              "-i", "out/mom_glasses_audio.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-profile:v", "high", "-level", "4.2",
                              "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-g", "30", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                              "-shortest", "-movflags", "+faststart", sys.argv[2]], stdin=subprocess.PIPE)
        for f in range(N):
            p.stdin.write(bytes(render1(f).get_data()))
        p.stdin.close(); p.wait()
