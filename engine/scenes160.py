"""'WHEN THE SMOKE ALARM GOES OFF'. Original, general-audience comedy short, 22s (cosy winter-evening kitchen).
Shape (10:00 UTC slot, 14-day winners: neighbor's lights 2289, star on top 'Mom needed ONE move' 2261, frozen car 1622):
grown-up's confident 'EASY.' -> 3 escalating fails -> someone else fixes it in ONE move -> twist -> loop.
Hook:   medium: Mom on a chair frantically waving a towel at the beeping smoke alarm; the kid at the table with his
        hands over his ears; a toaster on the table pouring out smoke right under her nose. "*BEEP! BEEP! BEEP!*"
Beat 1: low-angle Dutch: #1 THE TOWEL "Smoke alarm? EASY." -> *FLAP! FLAP! FLAP!* -> "...STILL BEEPING." (kid bubble)
Beat 2: wide: #2 THE BROOM *poke... poke...* -> *wobble...* -> *CRASH!!* (kid bubble)
Insert: macro: #3 THE TRAY fanning the giant alarm *WHOOSH! WHOOSH!* -> *BEEEEEP!!* "...LOUDER." (kid bubble)
Close-up (the one face shot): Mom "WHY WON'T... IT STOP?!" (shout)
Wide:   kid *sigh.* -> *YANK!* pulls the toaster plug -> *POP!* two charcoal toasts fly up -> "*...beep.*" silence
        -> "ONE move, Mom."
Medium: Dad strolls in "Is my TOAST ready?" PLOT TWIST: IT WAS DAD'S TOAST. -> Dad plugs it back in, *click.*
        -> smoke -> *BEEP!* -> hook loop."""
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
from scenes84 import FLOOR, GND, TX0, TX1, TY
import scenes13
from scenes13 import card as _card13
import life
from life import blink, spring, breathe
from scenes159 import towel, stars

_F = S._F
cam = S.cam
eio = S.eio

RED = hx('ff3b5c'); PINK = hx('ff5fa8'); ORANGE = hx('ff8a1f'); PURPLE = hx('8a3cff'); GREEN = hx('22b45a')
BLUE = hx('1f8bff'); YEL = hx('fff27a'); GOLD = hx('ffc93c'); WHITE = (1, 1, 1); CYAN = hx('7fe3ff'); MINT = hx('3fd6a0')
CHAR = hx('3a2a24'); CHROME = hx('d9dee8'); WOOD = hx('c9874a'); TRAY = hx('b9c0cc')
KID = S.KID
MOM = dict(S.MOM, shirt=hx('ff5fa8'))
DAD = dict(doodle.DAD, shirt=hx('22b45a'))
N = 660
KIDX = 1000
MOMX = 1480
TOASTX = 1215
ALX, ALY = 1430, 740          # smoke alarm on the wall
CHAIR_H = 175

CAPS = {'p1': [[("WHEN THE SMOKE", OUT)], [("ALARM GOES OFF:", RED)]],
        'p2': [[("PLOT TWIST:", RED)], [("IT WAS ", OUT), ("DAD'S TOAST.", ORANGE)]]}
scenes13.CAPS = CAPS
card = _card13

fg_props = S.fg_props
kid = S.kid
stand = S.stand
KM = S.KM


def world(ctx, lf):
    S.world(ctx, lf)
    # wall outlet behind the table
    rect_r(ctx, TOASTX + 120, TY - 150, 60, 86, 10); fl(ctx, hx('fff8e8'), 4)
    for yy in (TY - 126, TY - 92):
        rect_r(ctx, TOASTX + 140, yy, 6, 14, 2); setc(ctx, INK); ctx.fill()
        rect_r(ctx, TOASTX + 156, yy, 6, 14, 2); setc(ctx, INK); ctx.fill()


def mom(ctx, lf, eye='happy', mouth='smile', p=None, x=MOMX, f_=-1, g=GND):
    br = breathe(lf, 4)
    q = dict(eye=blink(eye, lf, 4), mouth=mouth, torso=br['torso'], head=br['head'] - 2, lsh=14, lel=-20, rsh=40, rel=-30)
    q.update(p or {})
    return stand(ctx, MOM, x, KM, P(**q), f_, g)


def dadp(ctx, lf, eye='happy', mouth='smile', p=None, x=1700, f_=-1, g=GND):
    br = breathe(lf, 1)
    q = dict(eye=blink(eye, lf, 1), mouth=mouth, torso=br['torso'], head=br['head'], lsh=14, lel=-10, rsh=14, rel=-10)
    q.update(p or {})
    return stand(ctx, DAD, x, 1.1, P(**q), f_, g)


EARS = dict(rsh=150, rel=-150, lsh=150, lel=-150)


# ------------------------------------------------------------------ props
def chair(ctx, x, g=GND, rot=0.0):
    ctx.save(); ctx.translate(x, g); ctx.rotate(rot)
    for sx in (-95, 85):
        rect_r(ctx, sx, -CHAIR_H, 16, CHAIR_H, 6); fl(ctx, hx('a8693a'), 4)
    rect_r(ctx, -115, -CHAIR_H - 26, 230, 32, 10); fl(ctx, WOOD, 5)
    rect_r(ctx, 70, -CHAIR_H - 190, 22, 180, 8); fl(ctx, hx('a8693a'), 4)
    rect_r(ctx, 40, -CHAIR_H - 200, 80, 40, 10); fl(ctx, WOOD, 4)
    ctx.restore()


def smoke_alarm(ctx, x, y, s, lf, beep=True, loud=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    if beep:   # sound arcs either side, pulsing
        ph = (lf % 6) / 6
        for sd in (-1, 1):
            for j in range(3):
                r = 70 + 26 * j + 18 * ph + 30 * loud
                ctx.new_path(); ctx.arc(0, 0, r, (0 if sd > 0 else math.pi) - 0.55, (0 if sd > 0 else math.pi) + 0.55)
                setc(ctx, (1, 0.23, 0.36, 0.9 - 0.25 * j)); ctx.set_line_width(9 + 4 * loud); ctx.stroke()
    ellipse(ctx, 0, 0, 62, 62); fl(ctx, hx('f4f4f0'), 5)
    ellipse(ctx, 0, 0, 44, 44); fl(ctx, hx('e3e3dc'), 3)
    for j in range(-2, 3):
        ctx.move_to(-30, j * 11); ctx.line_to(30, j * 11); setc(ctx, (0, 0, 0, 0.25)); ctx.set_line_width(4); ctx.stroke()
    on = beep and (lf % 6) < 3
    ellipse(ctx, 34, -34, 11 + 4 * loud, 11 + 4 * loud); fl(ctx, RED if on else hx('7a3a3a'), 3)
    if on:
        ellipse(ctx, 34, -34, 26 + 12 * loud, 26 + 12 * loud); setc(ctx, (1, 0.2, 0.3, 0.3)); ctx.fill()
    ctx.restore()


def puffs(ctx, x, y, lf, a=1.0, n=7, spread=1.0, tx=0.0, seed=0, s=1.0):
    """smoke puffs rising from (x, y), drifting toward +tx"""
    if a <= 0:
        return
    for j in range(n):
        u = ((lf * 0.018 + j / n + seed * 0.13) % 1.0)
        px = x + (tx * u) + 40 * math.sin(lf * 0.07 + j * 1.7) * spread
        py = y - 520 * u * s
        r = (34 + 95 * u) * s
        al = a * 0.85 * math.sin(math.pi * min(1, u * 1.2))
        ellipse(ctx, px, py, r, r * 0.85); setc(ctx, (0.5, 0.48, 0.5, al)); ctx.fill()
        ellipse(ctx, px - r * 0.3, py - r * 0.3, r * 0.45, r * 0.4); setc(ctx, (0.7, 0.68, 0.7, al * 0.8)); ctx.fill()


def toast(ctx, x, y, s, a):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    ctx.new_path(); ctx.move_to(-46, 50); ctx.line_to(-46, -20); ctx.curve_to(-60, -70, -10, -78, 0, -55)
    ctx.curve_to(10, -78, 60, -70, 46, -20); ctx.line_to(46, 50); ctx.close_path(); fl(ctx, CHAR, 5)
    ellipse(ctx, -12, 0, 8, 6); setc(ctx, (0, 0, 0, 0.4)); ctx.fill()
    ellipse(ctx, 16, 22, 6, 5); setc(ctx, (0, 0, 0, 0.4)); ctx.fill()
    ctx.restore()


def toaster(ctx, x, y, s, lf, smoke=1.0, popt=-1.0, plugged=True, plug_xy=None):
    """toaster standing on y (bottom); popt>=0: seconds-ish phase of the toast jump"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    # cord to the outlet / to a hand
    ctx.new_path(); ctx.move_to(90, -30)
    if plugged:
        ctx.curve_to(140, -10, 150, -90, 150 + 2, -112)
    elif plug_xy:
        ex, ey = (plug_xy[0] - x) / s, (plug_xy[1] - y) / s
        ctx.curve_to(150, 0, ex + 40, ey + 80, ex, ey)
    else:
        ctx.curve_to(150, 0, 200, 10, 230, -5)
    setc(ctx, INK); ctx.set_line_width(9); ctx.stroke()
    ty = 0
    if popt >= 0:
        ty = -260 * math.sin(math.pi * min(1, popt / 18)) if popt < 18 else 0
    if popt < 0:   # toast tops peeking out of the slots
        toast(ctx, -30, -150, 0.8, -0.05); toast(ctx, 34, -150, 0.8, 0.05)
    rect_r(ctx, -110, -170, 220, 170, 40); fl(ctx, CHROME, 6)
    rect_r(ctx, -88, -168, 70, 14, 6); setc(ctx, INK); ctx.fill()
    rect_r(ctx, 0, -168, 70, 14, 6); setc(ctx, INK); ctx.fill()
    rect_r(ctx, -80, -140, 22, 110, 10); setc(ctx, (1, 1, 1, 0.6)); ctx.fill()
    rect_r(ctx, 110, -110, 26, 16, 6); fl(ctx, RED, 3)    # lever
    ellipse(ctx, 0, -60, 16, 16); fl(ctx, ORANGE if plugged else hx('8a8a8a'), 3)
    if popt >= 0 and popt < 30:
        toast(ctx, -50 - 2 * popt, -150 + ty, 0.8, -0.04 * popt); toast(ctx, 50 + 2 * popt, -160 + ty * 1.1, 0.8, 0.05 * popt)
    ctx.restore()
    if smoke > 0:
        puffs(ctx, x, y - 170 * s, lf, smoke, 7, 1.0, (ALX - x) * 0.7, s=s)


def plug(ctx, x, y, s=1.0, a=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    rect_r(ctx, -26, -22, 52, 44, 10); fl(ctx, hx('fff8e8'), 4)
    for sx in (-12, 6):
        rect_r(ctx, sx, -48, 7, 28, 2); fl(ctx, hx('ffc93c'), 2)
    ctx.restore()


def broom(ctx, x, y, a, s=1.0):
    """broom held at (x, y), pointing up at angle a (0 = straight up)"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    rect_r(ctx, -9, -420, 18, 560, 8); fl(ctx, WOOD, 4)
    ctx.new_path(); ctx.move_to(-30, 140); ctx.line_to(30, 140); ctx.line_to(60, 260); ctx.line_to(-60, 260); ctx.close_path(); fl(ctx, GOLD, 5)
    ctx.restore()


def tray(ctx, x, y, a, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    rect_r(ctx, -180, -120, 360, 240, 30); fl(ctx, TRAY, 6)
    rect_r(ctx, -150, -92, 300, 184, 20); setc(ctx, (1, 1, 1, 0.35)); ctx.fill()
    ctx.restore()


def blurred(ctx, cx, cy, z, lf):
    tmp = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    t = cairo.Context(tmp); cam(t, cx, cy, z, 0, 0, lf); world(t, lf); scenes84.table(t, plate=False)
    tmp.flush()
    a = np.ndarray((H, tmp.get_stride() // 4, 4), np.uint8, tmp.get_data())
    a[...] = cv2.GaussianBlur(a, (0, 0), 14); tmp.mark_dirty()
    ctx.set_source_surface(tmp, 0, 0); ctx.paint()


def red_flash(ctx, lf, a=0.08):
    if (lf % 6) < 3:
        setc(ctx, (1, 0.1, 0.2, a)); ctx.paint()


def frantic_mom(ctx, lf, amp=1.0, eye='closed', mouth='shout', x=MOMX):
    """on the chair, waving the towel at the alarm"""
    chair(ctx, x)
    sw = math.sin(lf * 1.3 * amp)
    m = mom(ctx, lf, eye, mouth, x=x + 6 * sw, g=GND - CHAIR_H - 10,
            p=dict(rsh=165 + 18 * sw, rel=-15 + 35 * sw, lsh=120, lel=-60, head=-10 + 4 * sw))
    towel(ctx, m['head'][0] - 30 + 60 * sw, m['head'][1] - m['R'] * 1.9, 0.55, 0.7 * sw)
    sweat(ctx, m['head'][0] - m['R'] * 0.95, m['head'][1] - m['R'] * 0.4, lf, 0.9)
    return m


# ------------------------------------------------------------------ shot 1: hook
HOOKCAM = (1230, 1150, 0.97)


def hook_scene(ctx, lf):
    world(ctx, lf)
    smoke_alarm(ctx, ALX, ALY, 1.0, lf)
    kid(ctx, lf, 'closed', 'wavy', p=dict(EARS, head=4 * math.sin(lf * 0.9)), x=KIDX)
    scenes84.table(ctx, plate=False)
    toaster(ctx, TOASTX, TY + 4, 0.7, lf, 1.0)
    frantic_mom(ctx, lf)


def s1(ctx, f, lf=None):
    lf = f if lf is None else lf
    z = HOOKCAM[2] + 0.05 * eio(pop(lf, 0, 60))
    cam_ = (HOOKCAM[0], HOOKCAM[1], z)
    ctx.save(); cam(ctx, *cam_, 0, shake_at(lf, [0], 6, 8), f)
    hook_scene(ctx, lf)
    ctx.restore()
    red_flash(ctx, lf, 0.06)
    card(ctx, 'p1', f, -6 if lf == f else f - lf - 6)
    t = 1 if lf == f else pop(lf, 0, 3)
    label(ctx, "*BEEP! BEEP! BEEP!*", 540, 1440, 104, RED, -0.03, t)
    return cam_


# ------------------------------------------------------------------ shot 2: low-angle Dutch - #1 THE TOWEL
FLAP2, NOPE2 = 26, 62


def s2(ctx, f):
    c = f - 60   # 0..89
    cam_ = (1380, 1080, 1.16 + 0.04 * c / 90)
    ctx.save(); cam(ctx, *cam_, -6, shake_at(c, [FLAP2, NOPE2], 5, 6), f, sy=H / 2 + 80)
    world(ctx, c)
    smoke_alarm(ctx, ALX, ALY, 1.0, c)
    kid(ctx, c, 'closed', 'wavy', p=dict(EARS), x=KIDX)
    scenes84.table(ctx, plate=False)
    toaster(ctx, TOASTX, TY + 4, 0.7, c, 1.0)
    if c < FLAP2:   # smug, towel over the shoulder
        chair(ctx, MOMX)
        u = spring(c, 2, 7)
        m = mom(ctx, c, 'smug', 'grin', g=GND - CHAIR_H - 10, p=dict(rsh=lerp(40, 120, u), rel=lerp(-30, -110, u), lsh=20, lel=-20, head=-4))
        towel(ctx, m['front'][0], m['front'][1] - 10, 0.5, 0.3)
        sparkle(ctx, m['head'][0] - m['R'] * 1.2, m['head'][1] - m['R'] * 0.9, 20 + 5 * math.sin(c * 0.6), GOLD)
    elif c < NOPE2:
        frantic_mom(ctx, c * 1.6, 1.0)
    else:
        chair(ctx, MOMX)
        m = mom(ctx, c, 'sad', 'wavy', g=GND - CHAIR_H - 10, p=dict(rsh=20, rel=-10, lsh=20, lel=-10, head=8, torso=6))
        towel(ctx, m['front'][0], m['front'][1] + 60, 0.5, 1.4)
    ctx.restore()
    red_flash(ctx, c, 0.05)
    if c >= NOPE2:
        life.react_bubble(ctx, KID, P(eye='closed', mouth='wavy', **EARS), c, NOPE2 + 2, x=230, y=640, r=105, ring=ORANGE)
    label(ctx, "#1: THE TOWEL", 540, 340, 92, WHITE, 0.03, pop(c, 0, 4))
    if c < FLAP2:
        label2(ctx, "\"Smoke alarm?", "EASY.\"", WHITE, pop(c, 3, 6), 120, col2=GOLD, y=1430)
    elif c < NOPE2:
        label(ctx, "*FLAP! FLAP! FLAP!*", 540, 1440, 108, CYAN, -0.03, pop(c, FLAP2, FLAP2 + 3))
    else:
        label2(ctx, "\"...STILL", "BEEPING.\"", WHITE, pop(c, NOPE2, NOPE2 + 3), 124, col2=RED, y=1430)
    return cam_


# ------------------------------------------------------------------ shot 3: wide - #2 THE BROOM -> CRASH
WOB3, CRASH3 = 30, 50


def s3(ctx, f):
    c = f - 150   # 0..89
    cam_ = (1230, 1130, 0.86 + 0.03 * c / 90)
    ctx.save(); cam(ctx, *cam_, 2, shake_at(c, [CRASH3], 9, 8), f)
    world(ctx, c)
    smoke_alarm(ctx, ALX, ALY, 1.0, c)
    kid(ctx, c, 'happy' if c >= CRASH3 else 'closed', 'grin' if c >= CRASH3 else 'wavy',
        p=dict(EARS) if c < CRASH3 else dict(rsh=60, rel=-90, lsh=30, lel=-60, head=4 * math.sin(c * 0.8)), x=KIDX)
    scenes84.table(ctx, plate=False)
    toaster(ctx, TOASTX, TY + 4, 0.7, c, 1.0)
    if c < CRASH3:
        wob = 0.0 if c < WOB3 else math.sin((c - WOB3) * 0.9) * (0.05 + 0.1 * (c - WOB3) / 20)
        ctx.save(); ctx.translate(MOMX, GND); ctx.rotate(wob); ctx.translate(-MOMX, -GND)
        chair(ctx, MOMX)
        jig = 0.18 * math.sin(c * 1.1) if c < WOB3 else 0.4 * math.sin(c * 0.7)
        m = mom(ctx, c, 'glare' if c < WOB3 else 'shock', 'flat' if c < WOB3 else 'o', g=GND - CHAIR_H - 10,
                p=dict(rsh=170, rel=-5, lsh=160, lel=-10, head=-12))
        hxp, hyp = m['front']
        broom(ctx, hxp, hyp + 80, -0.12 + jig, 0.75)
        ctx.restore()
    else:   # flat on the floor, chair tipped over, broom on top
        chair(ctx, MOMX + 220, GND, 1.45)
        ctx.save(); ctx.translate(MOMX, GND); ctx.rotate(-1.45); ctx.translate(-MOMX, -GND)
        m = mom(ctx, c, 'closed', 'wavy', x=MOMX, p=dict(rsh=150, rel=-20, lsh=150, lel=-20, head=4))
        ctx.restore()
        broom(ctx, MOMX - 60, GND - 70, 1.35, 0.75)
        stars(ctx, MOMX - 330, GND - 110, c)
    ctx.restore()
    red_flash(ctx, c, 0.05)
    if c >= CRASH3 + 4:
        life.react_bubble(ctx, KID, P(eye='happy', mouth='grin', head=4 * math.sin(c * 0.8)), c, CRASH3 + 6, x=230, y=640, r=105, ring=ORANGE)
    label(ctx, "#2: THE BROOM", 540, 340, 96, WHITE, -0.03, pop(c, 0, 4))
    if c < WOB3:
        label(ctx, "*poke... poke...*", 540, 1440, 120, WHITE, 0.03, pop(c, 3, 6))
    elif c < CRASH3:
        label(ctx, "*wobble... wobble...*", 540, 1440, 100, GOLD, -0.03, pop(c, WOB3, WOB3 + 3))
    else:
        label(ctx, "*CRASH!!*", 540, 1440, 180, ORANGE, 0.03, pop(c, CRASH3, CRASH3 + 3))
    return cam_


# ------------------------------------------------------------------ shot 4: macro insert - #3 THE TRAY
LOUD4 = 46


def s4(ctx, f):
    c = f - 240   # 0..79
    blurred(ctx, ALX, ALY + 100, 1.9, c)
    loud = spring(c, LOUD4, 8) if c >= LOUD4 else 0.0
    ctx.save(); cam(ctx, 540, 960, 1.0 + 0.04 * c / 80, 3, shake_at(c, [LOUD4], 9, 10), f)
    puffs(ctx, 540, 1500, c * 1.5, 0.9, 6, 2.5, 0, 2, 1.6)
    smoke_alarm(ctx, 540, 860, 3.2 + 0.25 * loud, c, True, loud)
    if c < LOUD4 + 10:   # the tray fans up from below
        a = 0.6 * math.sin(c * 0.55)
        tray(ctx, 560 + 160 * math.sin(c * 0.55), 1420, a, 1.15)
        for j in range(3):
            ctx.new_path(); ctx.arc(560, 1250, 240 + 40 * j, math.pi * 1.15 + a * 0.5, math.pi * 1.85 + a * 0.5)
            setc(ctx, (1, 1, 1, 0.7)); ctx.set_line_width(9); ctx.stroke()
    ctx.restore()
    red_flash(ctx, c, 0.07 + 0.08 * loud)
    if c >= LOUD4 + 8:
        life.react_bubble(ctx, KID, P(eye='closed', mouth='shout', **EARS), c, LOUD4 + 10, x=230, y=640, r=105, ring=ORANGE)
    label(ctx, "#3: THE TRAY", 540, 340, 96, WHITE, 0.03, pop(c, 0, 4))
    if c < LOUD4:
        label(ctx, "*WHOOSH! WHOOSH!*", 540, 1460, 112, CYAN, -0.03, pop(c, 4, 7))
    else:
        label2(ctx, "*BEEEEEP!!*", "\"...LOUDER.\"", RED, pop(c, LOUD4, LOUD4 + 3), 130, col2=WHITE, y=1430)
    return (540, 960, 1.0)


# ------------------------------------------------------------------ shot 5: close-up - Mom loses it
SHOUT5 = 8


def s5(ctx, f):
    c = f - 320   # 0..69
    blurred(ctx, 1450, 1000, 1.8, c)
    ctx.save(); cam(ctx, 540, 960, 1.02 + 0.06 * c / 70, 0, shake_at(c, [SHOUT5], 8, 10), f)
    sh = c >= SHOUT5
    puffs(ctx, 300, 1500, c, 0.6, 5, 2.0, 300, 4, 1.4)
    rect_r(ctx, 540 - 50, 1080, 100, 140, 20); fl(ctx, MOM['skin'], 6)
    rect_r(ctx, 540 - 320, 1180, 640, 1000, 220); fl(ctx, MOM['shirt'], 7)
    hd = 5 * math.sin(c * 1.4) if sh else 0
    face(ctx, MOM, P(eye='glare' if sh else 'sad', mouth='shout' if sh else 'wavy', head=hd), 540, 960, 205, 0, -1)
    towel(ctx, 820, 1250, 0.8, 0.5 + 0.2 * math.sin(c * 0.5))
    ctx.restore()
    red_flash(ctx, c, 0.06)
    if sh:
        twitch(ctx, 330, 720, c, 1.3)
        sweat(ctx, 780, 760, c, 1.3)
    if c < SHOUT5:
        label(ctx, "*cough... cough...*", 540, 1460, 104, WHITE, 0.03, pop(c, 1, 4))
    else:
        label2(ctx, "\"WHY WON'T...", "IT STOP?!\"", WHITE, pop(c, SHOUT5, SHOUT5 + 3), 124, col2=RED, y=1440)
    return (540, 960, 1.0)


# ------------------------------------------------------------------ shot 6: wide - the kid, ONE move
SIGH6, REACH6, YANK6, POP6, ONE6 = 2, 18, 34, 40, 72


def s6(ctx, f):
    c = f - 390   # 0..124
    cam_ = (1200, 1150, 0.92 + 0.05 * eio(clamp((c - YANK6) / 20)))
    beeping = c < POP6
    ctx.save(); cam(ctx, *cam_, 0, shake_at(c, [YANK6], 6, 7), f)
    world(ctx, c)
    smoke_alarm(ctx, ALX, ALY, 1.0, c, beeping)
    yanked = c >= YANK6
    reach = spring(c, REACH6, 7) if c >= REACH6 else 0.0
    if not yanked:
        p = dict(rsh=lerp(150, 70, reach), rel=lerp(-150, -10, reach), lsh=150, lel=-150, head=-4)
    else:
        p = dict(rsh=100, rel=-40, lsh=60, lel=-60, head=-6)
    k = kid(ctx, c, 'flat' if c < POP6 else 'smug', 'flat' if c < ONE6 else 'smile', p=p, x=KIDX)
    scenes84.table(ctx, plate=False)
    toaster(ctx, TOASTX, TY + 4, 0.7, c, 1.0 if not yanked else max(0, 1 - (c - YANK6) / 25),
            popt=(c - POP6) if c >= POP6 else -1, plugged=not yanked, plug_xy=k['front'] if yanked else None)
    if yanked:
        plug(ctx, k['front'][0], k['front'][1] - 10, 1.0, -0.3)
        if c < YANK6 + 10:
            rays(ctx, k['front'][0], k['front'][1], 30, 110, pop(c, YANK6, YANK6 + 3), YEL, 0.5)
    # Mom, exhausted on the floor-standing, then gaping
    gape = c >= POP6 + 4
    m = mom(ctx, c, 'shock' if gape else 'sad', 'o' if gape else 'wavy',
            p=dict(rsh=20, rel=-10, lsh=20, lel=-10, head=-8 if gape else 10, torso=-6 if gape else 10), x=MOMX - 40)
    towel(ctx, m['front'][0], m['front'][1] + 60, 0.5, 1.4)
    ctx.restore()
    if beeping:
        red_flash(ctx, c, 0.05)
    if c < REACH6:
        label(ctx, "*sigh.*", 540, 1440, 140, WHITE, -0.03, pop(c, SIGH6, SIGH6 + 3))
    elif c < POP6:
        label(ctx, "*YANK!*", 540, 1440, 170, GOLD, 0.03, pop(c, YANK6, YANK6 + 3))
    elif c < POP6 + 16:
        label(ctx, "*POP!*", 540, 1440, 180, ORANGE, -0.03, pop(c, POP6, POP6 + 3))
    elif c < ONE6:
        label(ctx, "*...beep.*", 540, 1440, 130, WHITE, 0.03, pop(c, POP6 + 16, POP6 + 19))
    else:
        label2(ctx, "\"ONE move,", "Mom.\"", WHITE, pop(c, ONE6, ONE6 + 3), 124, col2=GREEN, y=1430)
    return cam_


# ------------------------------------------------------------------ shot 7: medium - Dad's toast (twist) -> loop
ASK7, CARD7, CLICK7, BEEP7 = 14, 40, 70, 84


def s7(ctx, f):
    c = f - 515   # 0..99
    cam_ = (1360, 1150, 0.94 + 0.03 * c / 100)
    ctx.save(); cam(ctx, *cam_, 2, shake_at(c, [BEEP7], 6, 7), f)
    world(ctx, c)
    smoke_alarm(ctx, ALX, ALY, 1.0, c, c >= BEEP7)
    k = kid(ctx, c, 'flat', 'flat', p=dict(rsh=100, rel=-40, lsh=40, lel=-60, head=6), x=KIDX)
    plug(ctx, k['front'][0], k['front'][1] - 10, 1.0, -0.3)
    scenes84.table(ctx, plate=False)
    plugged = c >= CLICK7
    toaster(ctx, TOASTX, TY + 4, 0.7, c, clamp((c - CLICK7) / 10) if plugged else 0.0, popt=-1 if plugged else 40,
            plugged=plugged, plug_xy=k['front'] if not plugged else None)
    if not plugged:   # the two charcoal toasts on the table
        toast(ctx, TOASTX - 120, TY - 20, 0.55, -1.4); toast(ctx, TOASTX + 70, TY - 26, 0.55, 1.5)
    # Mom glaring at Dad
    tw = c >= CARD7
    m = mom(ctx, c, 'glare' if tw else 'shock', 'flat' if tw else 'o', p=dict(rsh=60, rel=-120, lsh=60, lel=-120, head=-4), x=1680, f_=-1)
    # Dad strolls in from the right with an empty plate
    u = eio(clamp(c / 14))
    walk = 18 * math.sin(c * 0.6) * (1 - clamp((c - 14) / 4))
    reach = spring(c, CLICK7 - 8, 7) if c >= CLICK7 - 8 else 0.0
    d = dadp(ctx, c, 'happy' if c < CARD7 else 'smug', 'grin', x=lerp(1900, 1370, u),
             p=dict(rsh=lerp(110, 80, reach), rel=lerp(-40, 0, reach), lsh=20, lel=-20, lhip=walk, rhip=-walk, head=-4 + 3 * math.sin(c * 0.7)))
    if c < CLICK7 - 8:
        ellipse(ctx, d['front'][0] - 20, d['front'][1] - 10, 70, 16); fl(ctx, WHITE, 4)
    ctx.restore()
    if c >= CARD7:
        card(ctx, 'p2', c, CARD7)
        twitch(ctx, 860, 860, c, 1.0)
    if c >= BEEP7:
        red_flash(ctx, c, 0.06)
    if c < CARD7:
        label2(ctx, "DAD: \"Is my TOAST", "...ready?\"", WHITE, pop(c, ASK7, ASK7 + 3), 104, col2=GOLD, y=1430)
    elif c < CLICK7:
        label(ctx, "\"...TOAST?!\"", 540, 1440, 150, ORANGE, 0.03, pop(c, CARD7 + 6, CARD7 + 9))
    elif c < BEEP7:
        label(ctx, "*click.*", 540, 1440, 150, WHITE, -0.03, pop(c, CLICK7, CLICK7 + 3))
    else:
        label(ctx, "*BEEP!*", 540, 1440, 180, RED, 0.03, pop(c, BEEP7, BEEP7 + 3))
    return cam_


def s_loop(ctx, f):
    return s1(ctx, f, f - 615 + 2)


SHOTS = [(0, s1), (60, s2), (150, s3), (240, s4), (320, s5), (390, s6), (515, s7), (615, s_loop)]
CUTS = [60, 150, 240, 320, 390, 515, 615]
FG = (s1, s3, s6, s7, s_loop)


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
