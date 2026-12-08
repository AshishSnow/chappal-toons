"""'BATTERIES NOT INCLUDED'. Original, general-audience comedy short, 22s (cosy December living room).
Shape (winners in the good slots: neighbor's lights 2289, frozen turkey 1726, frozen car 1622, loose tooth 'Mom needed
ONE bite' 1117): Dad's confident 'EASY.' -> 3 escalating fails (raids the house) -> someone else does it in ONE move
-> twist + loop.
Hook:   medium: Dad holding a cracked-open TV remote, batteries flying, shouting "BATTERIES... NOT INCLUDED?!"; the kid
        holding up his dead toy robot (X eyes), the open toy box behind + caption 'BATTERIES NOT INCLUDED:'
Beat 1: medium #1 THE TV REMOTE  "Batteries? EASY." -> *pop!* -> robot *beep boop!* 2 steps -> *bzzzt...*
Beat 2: low-angle Dutch #2 THE WALL CLOCK  Dad on tiptoe *pop!* -> the clock hands droop *clunk.* -> robot -> *bzzzt...*
        (Mom bubble)
Insert: macro #3 THE SMOKE ALARM  3 AA in the robot's battery slot, the 4th slot empty -> a square 9-volt jammed in
        *SCRUNCH!* -> "...WRONG SIZE."
Close-up (the one face shot): Dad "WHO SELLS TOYS... WITHOUT BATTERIES?!" (shout)
Wide:   Mom walks in *sigh.* -> opens the junk drawer *creeeak* -> it is FULL of batteries, glowing *TA-DA!*
        PLOT TWIST: MOM HAD A WHOLE DRAWER.  "Junk drawer."
End:    the robot zooms around *beep boop!* ... but the kid is sitting in the cardboard box "VROOM VROOM!" -> Dad
        deadpan "...he wants the BOX." (Mom bubble laughs) -> hook loop."""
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
CARD_ = hx('d9a066'); CARD_D = hx('b47a40')
KID = dict(SF.KID, shirt=hx('ff5fa8'), pants=hx('3d7bff'))
DADC = dict(SF.DADC, shirt=hx('3f8cff'), pants=hx('34477e'))
MOM = dict(doodle.MOM_G, shirt=hx('22b45a'), pants=hx('3d5a9e'), shoes=hx('8a3cff'))
N = 660
KD, KK, KM = 1.1, 0.92, 1.06
DADX, KIDX, BOXX = 1020, 1440, 1700
CLX, CLY = 1930, 1050          # wall clock
CABX = 560                     # junk-drawer cabinet

CAPS = {'p1': [[("BATTERIES ", OUT), ("NOT", RED)], [("INCLUDED:", GOLD)]],
        'p2': [[("PLOT TWIST:", RED)], [("MOM HAD A ", OUT), ("WHOLE DRAWER.", GOLD)]]}
scenes13.CAPS = CAPS
card = _card13


# ------------------------------------------------------------------ props
def battery(ctx, x, y, s=1.0, a=0.0, col=ORANGE):
    """AA battery centred at (x,y), vertical, + end up"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    rect_r(ctx, -6, -40, 12, 8, 3); fl(ctx, hx('d9d4c8'), 2)
    rect_r(ctx, -14, -34, 28, 68, 7); fl(ctx, INK, 3)
    ctx.rectangle(-12, -32, 24, 26); setc(ctx, col); ctx.fill()
    ctx.rectangle(-12, -6, 24, 38); setc(ctx, hx('2a2a3a')); ctx.fill()
    ctx.restore()


def nine_volt(ctx, x, y, s=1.0, a=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    for dx in (-14, 14):
        rect_r(ctx, dx - 9, -58, 18, 14, 4); fl(ctx, hx('d9d4c8'), 3)
    rect_r(ctx, -40, -46, 80, 92, 10); fl(ctx, hx('2a2a3a'), 4)
    ctx.rectangle(-36, -42, 72, 30); setc(ctx, GOLD); ctx.fill()
    text(ctx, "9V", 0, 14, 30, WHITE, ow=0, shadow=False)
    ctx.restore()


def remote(ctx, x, y, s=1.0, a=0.0, open_=False):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    rect_r(ctx, -26, -80, 52, 160, 16); fl(ctx, hx('34344a'), 4)
    if open_:
        ctx.rectangle(-18, 0, 36, 70); setc(ctx, hx('15151f')); ctx.fill()
    else:
        for j in range(3):
            for i in range(2):
                ellipse(ctx, -10 + 20 * i, -20 + 24 * j, 7, 6); setc(ctx, hx('9aa0c0')); ctx.fill()
    ellipse(ctx, 0, -54, 11, 11); fl(ctx, RED, 2)
    ctx.restore()


def robot(ctx, x, y, s=1.0, lf=0, on=True, dead=False, a=0.0, f_=1):
    """little toy robot; (x,y) = floor point"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s * f_, s)
    bob = 4 * math.sin(lf * 1.1) if on else 0
    slump = 18 if dead else 0
    for dx in (-30, 30):                                   # feet
        rect_r(ctx, dx - 22, -26 + (bob if dx < 0 else -bob) * 0.5, 44, 26, 8); fl(ctx, hx('5a6a9a'), 4)
    rect_r(ctx, -60, -150 + slump * 0.4, 120, 128, 22); fl(ctx, hx('9fc3ff'), 5)    # body
    rect_r(ctx, -34, -126 + slump * 0.4, 68, 50, 10); fl(ctx, hx('dff0ff'), 3)
    for j, c in enumerate((RED, GOLD, GREEN)):
        ellipse(ctx, -18 + 18 * j, -101 + slump * 0.4, 7, 7); setc(ctx, c if (on and (int(lf) // 5 + j) % 2) else dark(c, 0.5)); ctx.fill()
    for sd in (-1, 1):                                     # arms
        ang = (0.6 + 0.4 * math.sin(lf * 0.9 + sd)) * sd if on else sd * 0.15
        ctx.save(); ctx.translate(sd * 60, -120 + slump * 0.4); ctx.rotate(-ang)
        rect_r(ctx, -12, 0, 24, 64, 10); fl(ctx, hx('7fa8ff'), 4)
        ellipse(ctx, 0, 70, 15, 15); fl(ctx, hx('5a6a9a'), 3)
        ctx.restore()
    hy = -200 + slump + bob
    ctx.save(); ctx.translate(0, hy); ctx.rotate(0.35 if dead else 0)
    ctx.move_to(0, -44); ctx.line_to(0, -84); ink(ctx, 5); ctx.stroke()
    ellipse(ctx, 0, -88, 12, 12); fl(ctx, RED if (on and (int(lf) // 4) % 2) else dark(RED, 0.6), 3)
    rect_r(ctx, -66, -48, 132, 92, 24); fl(ctx, hx('b5d4ff'), 5)
    for sd in (-1, 1):
        if dead:
            for k in (-1, 1):
                ctx.move_to(sd * 30 - 14, -14 * k - 2); ctx.line_to(sd * 30 + 14, 14 * k - 2)
            ink(ctx, 6); ctx.stroke()
        else:
            ellipse(ctx, sd * 30, -2, 18, 18); fl(ctx, CYAN if on else hx('6a7090'), 3)
            if on:
                ellipse(ctx, sd * 30 - 5, -8, 6, 6); setc(ctx, WHITE); ctx.fill()
    if on:
        ctx.new_path(); ctx.arc(0, 20, 18, 0.2, math.pi - 0.2); ink(ctx, 5); ctx.stroke()
    else:
        ctx.move_to(-16, 26); ctx.line_to(16, 26); ink(ctx, 5); ctx.stroke()
    ctx.restore()
    ctx.restore()


def toy_box(ctx, x, lf, flaps=1.0, front=True, back=True, s=1.0):
    """open cardboard box; x = centre, sits on the floor"""
    w, h = 300 * s, 210 * s
    y = GND + 20
    if back:
        for sd in (-1, 1):   # back flaps
            poly(ctx, [(x + sd * w / 2, y - h), (x + sd * w / 2 * 0.6, y - h), (x + sd * (w / 2 + 40 * s), y - h - 90 * s * flaps)])
            fl(ctx, CARD_D, 4)
        rect_r(ctx, x - w / 2, y - h - 10 * s, w, 30 * s, 4); fl(ctx, hx('8a5a30'), 3)
    if front:
        rect_r(ctx, x - w / 2, y - h, w, h, 6); fl(ctx, CARD_, 5)
        ctx.save(); ctx.translate(x, y - h * 0.5); ctx.rotate(-0.04)
        rect_r(ctx, -w * 0.42, -32 * s, w * 0.84, 64 * s, 6); fl(ctx, WHITE, 3)
        text(ctx, "BATTERIES", 0, -8 * s, 26 * s, RED, ow=0, shadow=False)
        text(ctx, "NOT INCLUDED", 0, 20 * s, 24 * s, RED, ow=0, shadow=False)
        ctx.restore()
        for sd in (-1, 1):   # front flaps flopped out
            poly(ctx, [(x - w / 2 + 10, y - h), (x + w / 2 - 10, y - h), (x + w / 2 - 30, y - h + 40 * s), (x - w / 2 + 30, y - h + 40 * s)]) if False else None
        poly(ctx, [(x - w / 2, y - h), (x + w / 2, y - h), (x + w / 2 + 20 * s, y - h + 36 * s), (x - w / 2 - 20 * s, y - h + 36 * s)])
        fl(ctx, CARD_D, 4)


def wall_clock(ctx, x, y, R, lf, dead=0.0):
    ellipse(ctx, x, y, R + 14, R + 14); fl(ctx, ORANGE, 6)
    ellipse(ctx, x, y, R, R); fl(ctx, hx('fffaf0'), 4)
    for k in range(12):
        a = k * math.pi / 6
        ellipse(ctx, x + R * 0.8 * math.sin(a), y - R * 0.8 * math.cos(a), 5, 5); setc(ctx, INK); ctx.fill()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    am = (lf * 0.05) * (1 - dead) + dead * math.pi * 1.02     # ticking -> droops down
    ah = 1.9 * (1 - dead) + dead * math.pi * 0.96
    ctx.move_to(x, y); ctx.line_to(x + R * 0.45 * math.sin(ah), y - R * 0.45 * math.cos(ah)); ink(ctx, 10); ctx.stroke()
    ctx.move_to(x, y); ctx.line_to(x + R * 0.7 * math.sin(am), y - R * 0.7 * math.cos(am)); ink(ctx, 6); ctx.stroke()
    ellipse(ctx, x, y, 8, 8); fl(ctx, RED, 2)


def cabinet(ctx, x, lf, open_=0.0, glow=0.0):
    y = GND - 10
    rect_r(ctx, x - 170, y - 330, 340, 330, 12); fl(ctx, hx('ffd2a8'), 6)
    rect_r(ctx, x - 185, y - 350, 370, 32, 8); fl(ctx, hx('c98450'), 5)
    # plant on top
    rect_r(ctx, x + 60, y - 430, 70, 80, 10); fl(ctx, RED, 4)
    for j in range(5):
        a = -1.0 + 0.5 * j + 0.06 * math.sin(lf * 0.07 + j)
        ellipse(ctx, x + 95 + 60 * math.sin(a), y - 460 - 40 * math.cos(a), 18, 34, a); fl(ctx, GREEN, 3)
    # frame on top
    rect_r(ctx, x - 140, y - 470, 120, 120, 6); fl(ctx, GOLD, 5)
    rect_r(ctx, x - 126, y - 456, 92, 92, 4); fl(ctx, hx('bfe0ff'), 3)
    ellipse(ctx, x - 80, y - 400, 20, 20); fl(ctx, hx('f3c29a'), 3)
    # lower door
    rect_r(ctx, x - 150, y - 170, 300, 150, 8); fl(ctx, hx('ffc58f'), 4)
    ellipse(ctx, x, y - 95, 10, 10); fl(ctx, GOLD, 3)
    # top drawer (slides out toward the camera = grows + drops)
    dx = 0; dy = 70 * open_; sw = 1 + 0.25 * open_
    if glow > 0:
        g = cairo.RadialGradient(x, y - 280 + dy, 10, x, y - 280 + dy, 420)
        g.add_color_stop_rgba(0, 1, 0.95, 0.5, 0.75 * glow); g.add_color_stop_rgba(1, 1, 0.9, 0.4, 0)
        ctx.set_source(g); ctx.arc(x, y - 280 + dy, 420, 0, 7); ctx.fill()
    if open_ > 0:
        # inside of the drawer: batteries
        rect_r(ctx, x - 150 * sw, y - 300 + dy - 110 * open_, 300 * sw, 110 * open_ + 10, 6); fl(ctx, hx('8a5a30'), 4)
        rnd = random.Random(7)
        for j in range(int(34 * open_)):
            bx = x - 135 * sw + rnd.uniform(0, 270 * sw); by = y - 300 + dy - 20 - rnd.uniform(0, 80) * open_
            battery(ctx, bx, by, 1.1, rnd.uniform(-1.6, 1.6), (ORANGE, RED, GOLD, BLUE, GREEN)[j % 5])
    rect_r(ctx, x - 160 * sw, y - 300 + dy, 320 * sw, 110, 8); fl(ctx, hx('ffc58f'), 5)
    rect_r(ctx, x - 40, y - 255 + dy, 80, 20, 8); fl(ctx, GOLD, 3)
    if glow > 0:
        for j in range(4):
            a = -2.6 + 0.6 * j
            sparkle(ctx, x + 230 * math.cos(a), y - 330 + dy + 170 * math.sin(a), (20 + 6 * math.sin(lf * 0.5 + j)) * glow, GOLD)


# ------------------------------------------------------------------ set
def room(ctx, lf, clock_dead=0.0, drawer=0.0, glow=0.0, box=True):
    SF.room(ctx, lf, fire=0.55)
    for j in range(13):   # paper snowflake garland
        t = j / 12
        bx = 820 + 1300 * t; by = 360 + 70 * math.sin(math.pi * t)
        ellipse(ctx, bx, by, 14, 18); fl(ctx, (RED, GOLD, GREEN, CYAN)[j % 4], 3)
    wall_clock(ctx, CLX, CLY, 90, lf, clock_dead)
    cabinet(ctx, CABX, lf, drawer, glow)
    # wrapping-paper scraps on the floor
    for (px, py, a, c) in ((1260, GND + 70, 0.3, RED), (1880, GND + 90, -0.4, GREEN), (1560, GND + 120, 0.8, GOLD)):
        ctx.save(); ctx.translate(px, py); ctx.rotate(a)
        poly(ctx, [(-50, -20), (40, -30), (55, 18), (-40, 26)]); fl(ctx, c, 4)
        ctx.restore()
    if box:
        toy_box(ctx, BOXX, lf)


def blurred_room(ctx, cx, cy, z, lf, **kw):
    tmp = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    t = cairo.Context(tmp); cam(t, cx, cy, z, 0, 0, lf); room(t, lf, **kw)
    tmp.flush()
    a = np.ndarray((H, tmp.get_stride() // 4, 4), np.uint8, tmp.get_data())
    a[...] = cv2.GaussianBlur(a, (0, 0), 14); tmp.mark_dirty()
    ctx.set_source_surface(tmp, 0, 0); ctx.paint()


fg_props = SF.fg_props


# ------------------------------------------------------------------ people
def stand(ctx, ch, x, k, p, f_=1, g=GND):
    p = dict(p); p['head'] = p.get('head', 0) + 1.5 * math.sin(_F[0] * 0.11 + x * 0.013)
    return draw(ctx, x, g - 186 * k, k, f_, ch, p)


def dad(ctx, lf, eye='happy', mouth='grin', p=None, x=DADX, f_=1, g=GND):
    br = breathe(lf, 1)
    q = dict(eye=blink(eye, lf, 1), mouth=mouth, torso=br['torso'], head=br['head'], lsh=14, lel=-10, rsh=14, rel=-10)
    q.update(p or {})
    return stand(ctx, DADC, x, KD, P(**q), f_, g)


def kid(ctx, lf, eye='normal', mouth='smile', p=None, x=KIDX, f_=-1, g=GND):
    br = breathe(lf, 3)
    q = dict(eye=blink(eye, lf, 2), mouth=mouth, torso=br['torso'], head=br['head'], lsh=14, lel=-10, rsh=14, rel=-10)
    q.update(p or {})
    return stand(ctx, KID, x, KK, P(**q), f_, g)


def mom(ctx, lf, eye='smug', mouth='flat', p=None, x=CABX + 260, f_=-1, g=GND):
    br = breathe(lf, 4)
    q = dict(eye=blink(eye, lf, 4), mouth=mouth, torso=br['torso'], head=br['head'] - 4, lsh=14, lel=-10, rsh=14, rel=-10)
    q.update(p or {})
    return stand(ctx, MOM, x, KM, P(**q), f_, g)


def flying_batts(ctx, x0, y0, x1, y1, u, n=2):
    for j in range(n):
        uu = clamp(u * 1.2 - 0.15 * j)
        if 0 < uu < 1:
            bx = lerp(x0, x1, uu); by = lerp(y0, y1, uu) - 260 * math.sin(math.pi * uu)
            battery(ctx, bx + 30 * j, by, 1.0, uu * 9 + j, (ORANGE, GOLD)[j % 2])


def held_robot(ctx, d, lf, dead=True):
    robot(ctx, d['front'][0], d['front'][1] + 150, 0.8, lf, on=not dead, dead=dead, a=0.15 * math.sin(lf * 0.3))


# ------------------------------------------------------------------ shot 1: hook
HOOKCAM = (1300, 1300, 0.98)


def hook_scene(ctx, lf):
    room(ctx, lf)
    d = dad(ctx, lf, 'shock', 'shout', x=DADX + 40,
            p=dict(rsh=150 + 8 * math.sin(lf * 0.7), rel=-30, lsh=110 + 10 * math.sin(lf * 0.9 + 1), lel=-20, torso=-6, head=-8))
    remote(ctx, d['front'][0], d['front'][1] - 40, 1.0, 0.3 + 0.1 * math.sin(lf * 0.7), True)
    for j in range(2):   # batteries popping out of the remote
        ph = (lf * 0.035 + j * 0.5) % 1
        battery(ctx, d['front'][0] + 40 + 160 * ph + 60 * j, d['front'][1] - 120 - 240 * ph + 380 * ph * ph, 1.0, ph * 8 + j, (ORANGE, GOLD)[j])
    k = kid(ctx, lf, 'shock', 'wavy', x=KIDX, f_=-1,
            p=dict(rsh=120 + 8 * math.sin(lf * 0.5), rel=-20, lsh=60, lel=-60, head=6 * math.sin(lf * 0.4)))
    held_robot(ctx, k, lf, True)
    sweat(ctx, d['head'][0] - d['R'] * 0.9, d['head'][1] - d['R'] * 0.5, lf, 0.8)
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
    label2(ctx, "\"BATTERIES...", "NOT INCLUDED?!\"", WHITE, t, 116, col2=ORANGE, y=1420)
    return cam_


# ------------------------------------------------------------------ shot 2: medium - #1 THE TV REMOTE
EASY2, POP2, ON2, DIE2 = 4, 26, 42, 66
RB2 = 1250


def s2(ctx, f):
    c = f - 60   # 0..89
    cam_ = (1220, 1320, 1.25 + 0.04 * c / 90)
    ctx.save(); cam(ctx, *cam_, 0, shake_at(c, [POP2, DIE2], 5, 6), f)
    room(ctx, c)
    on = ON2 <= c < DIE2
    rx = RB2 + (6 * (c - ON2) if on else (6 * (DIE2 - ON2) if c >= DIE2 else 0))
    robot(ctx, rx, GND + 40, 0.7, c, on=on, dead=c >= DIE2 or c < ON2)
    pp = spring(c, POP2, 6)
    d = dad(ctx, c, 'smug' if c < POP2 else ('happy' if c < DIE2 else 'shock'), 'grin' if c < DIE2 else 'o', x=DADX - 40,
            p=dict(rsh=lerp(60, 110, pp), rel=-90, lsh=40, lel=-60, head=-6))
    remote(ctx, d['front'][0] + 10, d['front'][1] - 30, 0.9, 0.4, c >= POP2)
    if POP2 <= c < POP2 + 16:
        flying_batts(ctx, d['front'][0] + 20, d['front'][1] - 40, rx, GND - 60, (c - POP2) / 14)
    kid(ctx, c, 'sparkle' if on else ('normal' if c < DIE2 else 'shock'), 'grin' if on else ('smile' if c < DIE2 else 'wavy'), x=1560, f_=-1,
        p=dict(rsh=150 if on else 20, rel=-20 if on else -40, lsh=150 if on else 20, lel=-20 if on else -40),
        g=GND - (30 * abs(math.sin(c * 0.4)) if on else 0))
    ctx.restore()
    label(ctx, "#1: THE TV REMOTE", 540, 340, 92, WHITE, 0.03, pop(c, 0, 4))
    if c < POP2:
        label2(ctx, "\"Batteries?", "EASY.\"", WHITE, pop(c, EASY2, EASY2 + 3), 120, col2=GOLD, y=1420)
    elif c < ON2:
        label(ctx, "*pop!*", 540, 1440, 160, ORANGE, 0.03, pop(c, POP2, POP2 + 3))
    elif c < DIE2:
        label(ctx, "*beep boop!*", 540, 1440, 150, CYAN, -0.03, pop(c, ON2, ON2 + 3))
    else:
        label(ctx, "*bzzzt...*", 540, 1440, 150, PURPLE, 0.03, pop(c, DIE2, DIE2 + 3))
    return cam_


# ------------------------------------------------------------------ shot 3: low-angle Dutch - #2 THE WALL CLOCK
POP3, CLUNK3, ON3, DIE3 = 14, 26, 44, 66


def s3(ctx, f):
    c = f - 150   # 0..89
    cam_ = (1760, 1250, 1.12 + 0.04 * c / 90)
    ctx.save(); cam(ctx, *cam_, -6, shake_at(c, [POP3, DIE3], 6, 6), f, sy=H / 2 + 80)
    dead = eio(clamp((c - CLUNK3) / 6))
    room(ctx, c, clock_dead=dead)
    reach = spring(c, 2, 7)
    d = dad(ctx, c, 'glare' if c < POP3 else ('happy' if c < DIE3 else 'shock'), 'o' if c < POP3 else ('grin' if c < DIE3 else 'wavy'),
            x=1790, f_=1, g=GND - 40 * reach,
            p=dict(rsh=lerp(20, 140, reach), rel=lerp(-10, 25, reach), lsh=lerp(14, 60, reach), lel=-40, torso=-4, head=-14 * reach,
                   lhip=-6, rhip=6))
    if POP3 <= c < POP3 + 16:
        flying_batts(ctx, CLX, CLY, 1500, GND - 60, (c - POP3) / 14, 1)
    on = ON3 <= c < DIE3
    robot(ctx, 1560 + (5 * (c - ON3) if on else (5 * (DIE3 - ON3) if c >= DIE3 else 0)), GND - 10, 0.75, c, on=on, dead=not on, f_=1)
    ctx.restore()
    if c >= DIE3:
        life.react_bubble(ctx, MOM, P(eye='glare', mouth='flat', head=4 * math.sin(c * 0.3)), c, DIE3 + 2, x=250, y=760, r=115, ring=GREEN)
    label(ctx, "#2: THE WALL CLOCK", 540, 340, 92, WHITE, -0.03, pop(c, 0, 4))
    if c < POP3:
        label(ctx, "*streeetch...*", 540, 1440, 130, WHITE, -0.03, pop(c, 3, 6))
    elif c < CLUNK3:
        label(ctx, "*pop!*", 540, 1440, 160, ORANGE, 0.03, pop(c, POP3, POP3 + 3))
    elif c < ON3:
        label(ctx, "*clunk.*", 540, 1440, 150, GOLD, -0.03, pop(c, CLUNK3, CLUNK3 + 3))
    elif c < DIE3:
        label(ctx, "*beep boop!*", 540, 1440, 150, CYAN, 0.03, pop(c, ON3, ON3 + 3))
    else:
        label(ctx, "*bzzzt...*", 540, 1440, 150, PURPLE, -0.03, pop(c, DIE3, DIE3 + 3))
    return cam_


# ------------------------------------------------------------------ shot 4: macro insert - #3 THE SMOKE ALARM
JAM4, WRONG4 = 26, 46


def s4(ctx, f):
    c = f - 240   # 0..69
    blurred_room(ctx, SF.ALX, SF.ALY + 300, 1.6, c)
    ctx.save(); cam(ctx, 540, 960, 1.0 + 0.05 * c / 70, 3, shake_at(c, [JAM4], 9, 10), f)
    # the robot's back, battery compartment open
    rect_r(ctx, 120, 560, 840, 1000, 80); fl(ctx, hx('9fc3ff'), 8)
    rect_r(ctx, 230, 700, 620, 640, 30); fl(ctx, hx('2a3350'), 6)
    for j in range(4):
        sx = 320 + 145 * j
        rect_r(ctx, sx - 56, 760, 112, 520, 20); fl(ctx, hx('3e4a70'), 4)
        text(ctx, "+", sx, 800, 40, hx('9aa0c0'), ow=0, shadow=False)
        if j < 3:
            battery(ctx, sx, 1020, 6.0, 0.0, (ORANGE, GOLD, RED)[j])
    # the smoke alarm it came from, lid hanging open
    ctx.save(); ctx.translate(800, 600); ctx.rotate(0.2)
    ellipse(ctx, 0, 0, 120, 120); fl(ctx, WHITE, 6)
    ellipse(ctx, 0, 0, 80, 80); fl(ctx, hx('e8e4dc'), 4)
    rect_r(ctx, -40, -26, 80, 52, 8); fl(ctx, hx('3a3440'), 3)
    ellipse(ctx, 60, -60, 12, 12); setc(ctx, RED); ctx.fill()
    ctx.restore()
    # 9V coming in to slot 4
    sx = 320 + 145 * 3
    u = eio(clamp((c - 4) / 20))
    jit = (14 * math.sin(c * 2.1) if JAM4 <= c < WRONG4 else 0)
    bx, by = lerp(1250, sx + jit, u), lerp(1400, 1000, u)
    # hand + sleeve
    ctx.save(); ctx.translate(bx + 70, by + 160); ctx.rotate(-0.5)
    rect_r(ctx, -70, 40, 140, 700, 60); fl(ctx, DADC['shirt'], 7)
    ellipse(ctx, 0, 0, 100, 90); fl(ctx, DADC['skin'], 6)
    ctx.restore()
    nine_volt(ctx, bx, by, 2.4, 0.1 * math.sin(c * 2.3) if JAM4 <= c else 0.0)
    if JAM4 <= c < JAM4 + 8:
        rays(ctx, sx, 1000, 140, 330, 1 - (c - JAM4) / 8, YEL, 0.5)
    ctx.restore()
    label(ctx, "#3: THE SMOKE ALARM", 540, 340, 88, WHITE, 0.03, pop(c, 0, 4))
    if c < JAM4:
        label(ctx, "*squeak...*", 540, 1440, 130, WHITE, -0.03, pop(c, 6, 9))
    elif c < WRONG4:
        label(ctx, "*SCRUNCH!*", 540, 1440, 160, ORANGE, 0.03, pop(c, JAM4, JAM4 + 3))
    else:
        label(ctx, "\"...WRONG SIZE.\"", 540, 1440, 140, RED, -0.03, pop(c, WRONG4, WRONG4 + 3))
    return (540, 960, 1.0)


# ------------------------------------------------------------------ shot 5: close-up Dad - WHO SELLS TOYS...
SHOUT5 = 14


def s5(ctx, f):
    c = f - 310   # 0..59
    blurred_room(ctx, DADX, 1150, 1.8, c)
    ctx.save(); cam(ctx, 540, 960, 1.04 + 0.06 * c / 60, 0, shake_at(c, [SHOUT5], 8, 8), f)
    rect_r(ctx, 540 - 46, 980, 92, 140, 20); fl(ctx, DADC['skin'], 6)
    rect_r(ctx, 540 - 330, 1080, 660, 1000, 230); fl(ctx, DADC['shirt'], 7)
    R = 205
    ctx.save(); ctx.translate(540, 860); ctx.rotate(math.radians(3 * math.sin(c * 0.6) if c >= SHOUT5 else -4))
    if c < SHOUT5:
        doodle.head(ctx, R, DADC, P(eye=blink('glare', c, 4), mouth='wavy'), 1, 6)
    else:
        doodle.head(ctx, R, DADC, P(eye='glare', mouth='shout'), 1, 6)
    ctx.restore()
    if c < SHOUT5:
        twitch(ctx, 540 + R * 0.75, 860 - R * 0.95, c, 1.0)
    else:
        twitch(ctx, 540 + R * 0.75, 860 - R * 0.95, c, 1.3)
        rays(ctx, 540, 860, 260, 460, 0.5 + 0.2 * math.sin(c), RED, 0.35)
    ctx.restore()
    if c < SHOUT5:
        label(ctx, "*twitch*", 540, 1440, 140, WHITE, -0.03, pop(c, 1, 4))
    else:
        label2(ctx, "\"WHO SELLS TOYS...", "...WITHOUT BATTERIES?!\"", WHITE, pop(c, SHOUT5, SHOUT5 + 3), 88, col2=RED, y=1420)
    return (540, 960, 1.0)


# ------------------------------------------------------------------ shot 6: wide - Mom's junk drawer
OPEN6, TADA6, CARD6, JUNK6 = 30, 44, 64, 92


def s6(ctx, f):
    c = f - 370   # 0..119
    cam_ = (850, 1320, 0.92 + 0.1 * eio(clamp((c - TADA6) / 10)))
    ctx.save(); cam(ctx, *cam_, 0, shake_at(c, [TADA6], 6, 7), f)
    op = eio(clamp((c - OPEN6) / 12))
    gl = clamp((c - TADA6 + 4) / 6)
    room(ctx, c, drawer=op, glow=gl)
    # Mom walks in from the left to the drawer
    wu = eio(clamp(c / 24))
    mx = lerp(-80, CABX + 300, wu)
    walk = math.sin(c * 0.5) * (1 - wu) * 22
    tada = spring(c, TADA6, 6)
    mom(ctx, c, 'closed' if c < OPEN6 else 'smug', 'flat' if c < TADA6 else 'grin', x=mx, f_=-1 if c >= 26 else 1,
        p=dict(lhip=walk, rhip=-walk, rsh=lerp(20, 120, tada), rel=lerp(-10, -60, tada), lsh=14, lel=-10))
    shock = c >= TADA6 + 4
    dd = dad(ctx, c, 'shock' if shock else 'glare', 'scream' if shock else 'wavy', x=1080, f_=-1,
             p=dict(rsh=150 if shock else 30, rel=-30 if shock else -60, lsh=140 if shock else 14, lel=-30, torso=-8 if shock else 0))
    k = kid(ctx, c, 'shock' if shock else 'normal', 'o' if shock else 'frown', x=1340, f_=-1,
            p=dict(rsh=120, rel=-20, lsh=60, lel=-60))
    held_robot(ctx, k, c, True)
    if shock:
        sweat(ctx, dd['head'][0] - dd['R'] * 0.9, dd['head'][1] - dd['R'] * 0.5, c, 0.8)
    ctx.restore()
    if c >= CARD6:
        card(ctx, 'p2', c, CARD6, 200)
    if c < OPEN6:
        label(ctx, "*sigh.*", 540, 1440, 140, WHITE, -0.03, pop(c, 6, 9))
    elif c < TADA6:
        label(ctx, "*creeeak...*", 540, 1440, 140, GOLD, 0.03, pop(c, OPEN6, OPEN6 + 3))
    elif c < JUNK6:
        label(ctx, "*TA-DA!*", 540, 1440, 170, GOLD, -0.03, pop(c, TADA6, TADA6 + 3))
    else:
        label(ctx, "\"Junk drawer.\"", 540, 1440, 140, MINT, 0.03, pop(c, JUNK6, JUNK6 + 3))
    return cam_


# ------------------------------------------------------------------ shot 7: medium - he wants the BOX
VROOM7, BOX7 = 30, 72


def s7(ctx, f):
    c = f - 490   # 0..124
    cam_ = (1480, 1330, 1.2 + 0.04 * c / 125)
    ctx.save(); cam(ctx, *cam_, 3, shake_at(c, [VROOM7], 4, 6), f, sy=H / 2 + 40)
    room(ctx, c, drawer=1.0, glow=0.0, box=False)
    # the robot zooms around, happy, nobody watching
    ph = c * 0.08
    robot(ctx, 1380 + 110 * math.sin(ph), GND + 30, 0.72, c, on=True, f_=1 if math.cos(ph) > 0 else -1)
    toy_box(ctx, BOXX, c, front=False)
    vr = c >= VROOM7
    kid(ctx, c, 'sparkle' if vr else 'happy', 'grin' if vr else 'smile', x=BOXX, f_=-1, g=GND - 30 + (6 * math.sin(c * 1.3) if vr else 0),
        p=dict(rsh=80 + (20 * math.sin(c * 0.5) if vr else 0), rel=-90, lsh=80 - (20 * math.sin(c * 0.5) if vr else 0), lel=-90,
               rot=3 * math.sin(c * 0.5) if vr else 0))
    toy_box(ctx, BOXX, c, back=False)
    if vr:
        for j in range(3):   # speed puffs behind the box
            ph2 = (c * 0.08 + j / 3) % 1
            ellipse(ctx, BOXX + 190 + 120 * ph2, GND - 30 - 30 * j, 20 + 20 * ph2, 16 + 16 * ph2); setc(ctx, (1, 1, 1, 0.8 * (1 - ph2))); ctx.fill()
    dead = c >= BOX7
    dad(ctx, c, 'normal' if not dead else blink('closed', c, 1), 'flat', x=1130, f_=1,
        p=dict(rsh=40, rel=-110, lsh=40, lel=-110, head=-4 if not dead else 6))
    ctx.restore()
    if c >= BOX7 + 4:
        life.react_bubble(ctx, MOM, P(eye='happy', mouth='grin', head=4 * math.sin(c * 0.6)), c, BOX7 + 4, x=560, y=560, r=110, ring=GREEN)
    if c < VROOM7:
        label(ctx, "*beep boop!*", 540, 1440, 150, CYAN, 0.03, pop(c, 2, 5))
    elif c < BOX7:
        label(ctx, "\"VROOM VROOM!\"", 540, 1440, 150, ORANGE, -0.03, pop(c, VROOM7, VROOM7 + 3))
    else:
        label2(ctx, "\"...he wants", "the BOX.\"", WHITE, pop(c, BOX7, BOX7 + 3), 120, col2=GOLD, y=1420)
    return cam_


def s_loop(ctx, f):
    return s1(ctx, f, f - 615 + 2)


SHOTS = [(0, s1), (60, s2), (150, s3), (240, s4), (310, s5), (370, s6), (490, s7), (615, s_loop)]
CUTS = [60, 150, 240, 310, 370, 490, 615]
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
                              "-i", "out/batteries_audio.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-profile:v", "high", "-level", "4.2",
                              "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-g", "30", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                              "-shortest", "-movflags", "+faststart", sys.argv[2]], stdin=subprocess.PIPE)
        for f in range(N):
            p.stdin.write(bytes(render1(f).get_data()))
        p.stdin.close(); p.wait()
