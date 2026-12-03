"""'DAD vs THE BLOW-UP SNOWMAN'. Original, general-audience comedy short, 22s (snowy front yard, December).
Shape (winner in the good slots: neighbor's lights 2292, frozen turkey 1726, frozen car 1550): Dad's confident
'EASY.' -> 3 escalating fails -> someone else fixes it in ONE move -> twist.
Hook:   snowy front-yard medium shot: a giant inflatable snowman sagging, its huge head flopped onto Dad, who pushes
        it up with both arms "STAND. UP!!" + caption 'DAD vs THE BLOW-UP SNOWMAN:'; the kid with cocoa, deadpan;
        the dog asleep on the little fan box.
Beat 0: '10 MINUTES EARLIER:' Dad with the plug "Giant snowman? EASY." *click* *FWOOOMP!* it inflates... the dog
        trots in and curls up on the warm fan -> *pffff...* it sags -> head flops on Dad *FLOMP!*
Beat 1: low-angle Dutch montage: #1 THE BROOM (props the chin, slips *BONK!*) / #2 THE ROPE (pulls, rope snaps
        *TWANG!*, Dad flies into the snow; Mom bubble laughs) / #3 HIS OWN LUNGS (*PFFFF* red face -> dizzy, faints)
Close-up (the one face shot): Dad "It's... BROKEN." -> "BUY A NEW ONE!!"
Reveal: wide: the kid puts down his cocoa, walks over, lifts the sleepy dog off the fan.
Insert: macro: the fan grille uncovered *WHIRRRR!*
Twist:  *FWOOOOMP!* the snowman shoots up to full size, Dad blown onto his back "...WHAT?!" PLOT TWIST: THE DOG
        WAS ON THE FAN. kid deadpan "One move." -> the dog wriggles down, trots back, flops on the fan *pffff...*
        -> Dad "NO NO NO!!" -> head flops on Dad -> hook loop."""
from eng3 import *
import doodle, sys, subprocess, random, os
import numpy as np, cv2
from doodle import INK, fl, ink, draw
from scenes6 import pop, sparkle, shake_at
from scenes32 import label, rect_r, face, rays
from scenes48 import label2
from scenes58 import sweat, twitch
from scenes65 import dog
from scenes85 import blob, hat, snow_fall
import scenes128 as Y
import scenes13
from scenes13 import card as _card13
import life
from life import blink, spring, breathe

_F = [0.0]
Y._F = _F


def cam(ctx, cx, cy, z, rot=0, shake=0, f=0, sx=W / 2, sy=H / 2):
    t = _F[0]
    dx = 5 * math.sin(t * 0.045) + shake * 0.55 * (math.sin(t * 2.3) + math.sin(t * 3.9 + 1.3))
    dy = 4 * math.sin(t * 0.06 + 2) + shake * 0.55 * (math.sin(t * 2.9 + 0.7) + math.sin(t * 4.3))
    rr = rot + 0.25 * math.sin(t * 0.035)
    ctx.translate(sx + dx, sy + dy); ctx.rotate(math.radians(rr)); ctx.scale(z, z); ctx.translate(-cx, -cy)


def eio(t):
    return 0.5 - 0.5 * math.cos(math.pi * clamp(t))


RED = hx('ff3b5c'); PINK = hx('ff5fa8'); ORANGE = hx('ff8a1f'); PURPLE = hx('8a3cff'); GREEN = hx('22b45a')
BLUE = hx('1f8bff'); YEL = hx('fff27a'); GOLD = hx('ffc93c'); WHITE = (1, 1, 1); CYAN = hx('7fe3ff'); MINT = hx('3fd6a0')
SNOW = hx('f7fbff'); SNOW_S = hx('cfe3f7')
KID = dict(doodle.BOY, hood=False, shades=False, shirt=hx('3fd6a0'), pants=hx('3d7bff'), shoes=hx('ff4d5e'), sleeve=1.0)
DAD = dict(doodle.DAD, shirt=hx('ff8a1f'), pants=hx('34477e'), shoes=hx('7a4a2c'), sleeve=1.0)
DAD_R = dict(DAD, skin=hx('f08a78'))
MOM = dict(doodle.MOM_G, shirt=hx('ff5fa8'), pants=hx('3d5a9e'), shoes=hx('7a4a2c'), sleeve=1.0)
HATD, HATK = hx('1f8bff'), hx('ff3b5c')
N = 660
GND = 1560
KK, KD = 0.95, 1.12
DADX, SNX, FANX, KIDX = 1020, 1370, 1570, 1700
DS = 0.5

CAPS = {'p1': [[("DAD vs THE", OUT)], [("BLOW-UP ", OUT), ("SNOWMAN:", BLUE)]],
        'p2': [[("PLOT TWIST:", RED)], [("THE DOG WAS ", OUT), ("ON THE FAN.", BLUE)]]}
scenes13.CAPS = CAPS
card = _card13

Y.bus_stop = lambda *a, **k: None
Y.mini_snowman = lambda *a, **k: None


# ------------------------------------------------------------------ props
def ball(ctx, x, y, rx, ry, a=0.0, sag=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a)
    ellipse(ctx, 0, 0, rx, ry); fl(ctx, SNOW, 6)
    ctx.new_path(); ctx.arc(0, 0, max(rx, ry) * 0.82, 0.3, 1.5)
    setc(ctx, SNOW_S + (0.9,)); ctx.set_line_width(max(rx, ry) * 0.12); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    if sag > 0.05:   # wrinkles when under-inflated
        for j in range(3):
            yy = -ry * 0.4 + j * ry * 0.35
            ctx.move_to(-rx * 0.5, yy); ctx.curve_to(-rx * 0.2, yy - 12, rx * 0.1, yy + 12, rx * 0.45, yy)
        setc(ctx, INK + (0.45 * sag,)); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()


def snowman(ctx, lf, u, droop=0.0, side=-1, x=SNX, g=GND, sway=0.0):
    """giant inflatable snowman. u = inflation 0..1 (overshoot ok), droop 0..1.3 folds the top toward `side`"""
    u = max(u, 0.0)
    if u < 0.08:   # flat on the lawn
        ellipse(ctx, x - 20, g - 14, 240, 30); fl(ctx, SNOW, 5)
        for j in range(4):
            ctx.move_to(x - 200 + 100 * j, g - 20); ctx.line_to(x - 160 + 100 * j, g - 8)
        setc(ctx, INK + (0.4,)); ctx.set_line_width(4); ctx.stroke()
        ctx.save(); ctx.translate(x - 210, g - 40); ctx.rotate(-0.5)
        rect_r(ctx, -40, -60, 80, 70, 8); fl(ctx, hx('2b2b3a'), 4); rect_r(ctx, -62, 2, 124, 16, 6); fl(ctx, hx('2b2b3a'), 4)
        ctx.restore()
        poly(ctx, [(x - 120, g - 30), (x - 60, g - 22), (x - 120, g - 16)]); fl(ctx, ORANGE, 3)
        return None
    sag = clamp(1 - u)
    wob = 0.03 * math.sin(lf * 0.2) * u + sway
    rb, rm, rh = 215 * u, 160 * u, 118 * u
    wx = 1 + 0.35 * sag
    # tether lines
    for sx in (-1, 1):
        ctx.move_to(x + sx * 60, g - rb * 1.2); ctx.line_to(x + sx * 230, g)
    setc(ctx, hx('8a8a9a')); ctx.set_line_width(3); ctx.stroke()
    a1 = side * droop * 0.95 + wob
    a2 = a1 + side * droop * 1.25 + wob
    cb = (x, g - rb * 0.95)
    j1 = (x + 0.0, g - rb * 1.8)
    cm = (j1[0] + rm * 0.85 * math.sin(a1), j1[1] - rm * 0.85 * math.cos(a1))
    j2 = (cm[0] + rm * 0.85 * math.sin(a1), cm[1] - rm * 0.85 * math.cos(a1))
    ch = (j2[0] + rh * 0.9 * math.sin(a2), j2[1] - rh * 0.9 * math.cos(a2))
    ball(ctx, cb[0], cb[1], rb * wx, rb * 0.95, 0, sag)
    # puffy arms on the middle ball
    for sd in (-1, 1):
        ctx.save(); ctx.translate(cm[0], cm[1]); ctx.rotate(a1)
        ellipse(ctx, sd * rm * 1.0, -rm * 0.05, rm * 0.42, rm * 0.22, sd * (0.5 + 0.6 * sag)); fl(ctx, SNOW, 5)
        ellipse(ctx, sd * rm * 1.35, rm * (0.12 + 0.3 * sag), rm * 0.18, rm * 0.16); fl(ctx, RED, 4)
        ctx.restore()
    ball(ctx, cm[0], cm[1], rm * wx, rm * 0.95, a1, sag)
    ctx.save(); ctx.translate(cm[0], cm[1]); ctx.rotate(a1)
    for j in range(3):
        ellipse(ctx, 0, -rm * 0.4 + j * rm * 0.38, rm * 0.09, rm * 0.09); setc(ctx, hx('2b2b3a')); ctx.fill()
    ctx.restore()
    # scarf at the neck
    ctx.save(); ctx.translate(j2[0], j2[1]); ctx.rotate(a1)
    rect_r(ctx, -rm * 0.75, -rm * 0.13, rm * 1.5, rm * 0.28, rm * 0.12); fl(ctx, RED, 5)
    rect_r(ctx, rm * 0.3, 0, rm * 0.26, rm * 0.75, rm * 0.1); fl(ctx, RED, 5)
    ctx.restore()
    ball(ctx, ch[0], ch[1], rh * (1 + 0.15 * sag), rh, a2, sag)
    # face + hat (rotate with the head)
    ctx.save(); ctx.translate(ch[0], ch[1]); ctx.rotate(a2)
    sad = sag > 0.25
    for ex in (-1, 1):
        if sad:
            ctx.move_to(ex * rh * 0.36 - rh * 0.14, -rh * 0.2); ctx.line_to(ex * rh * 0.36 + rh * 0.14, -rh * 0.2)
            setc(ctx, hx('2b2b3a')); ctx.set_line_width(rh * 0.08); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
        else:
            ellipse(ctx, ex * rh * 0.36, -rh * 0.2, rh * 0.12, rh * 0.14); setc(ctx, hx('2b2b3a')); ctx.fill()
            ellipse(ctx, ex * rh * 0.36 + rh * 0.04, -rh * 0.25, rh * 0.04, rh * 0.04); setc(ctx, WHITE); ctx.fill()
    poly(ctx, [(0, -rh * 0.02), (rh * 0.62, rh * 0.06), (0, rh * 0.16)]); fl(ctx, ORANGE, 4)
    for j in range(5):
        aa = math.pi * (0.25 + 0.125 * j)
        yy = rh * 0.55 * math.sin(aa) * (1 if not sad else -0.6) + (0 if not sad else rh * 0.75)
        ellipse(ctx, rh * 0.45 * math.cos(aa), yy, rh * 0.05, rh * 0.05); setc(ctx, hx('2b2b3a')); ctx.fill()
    for bx in (-1, 1):
        ellipse(ctx, bx * rh * 0.6, rh * 0.15, rh * 0.13, rh * 0.08); setc(ctx, hx('ff9fb0') + (0.7,)); ctx.fill()
    rect_r(ctx, -rh * 0.55, -rh * 1.55, rh * 1.1, rh * 0.75, rh * 0.06); fl(ctx, hx('2b2b3a'), 5)
    rect_r(ctx, -rh * 0.85, -rh * 0.88, rh * 1.7, rh * 0.18, rh * 0.06); fl(ctx, hx('2b2b3a'), 5)
    rect_r(ctx, -rh * 0.55, -rh * 1.05, rh * 1.1, rh * 0.16, 4); setc(ctx, GREEN); ctx.fill()
    ctx.restore()
    return dict(head=ch, rh=rh, neck=j2)


def fan(ctx, lf, on=True, blocked=False, x=FANX, g=GND, s=1.0):
    ctx.save(); ctx.translate(x, g); ctx.scale(s, s)
    # tube into the snowman's base
    ctx.new_path(); ctx.move_to(-40, -40); ctx.curve_to(-90, -40, -110, -20, -150, -30)
    ink(ctx, 34); ctx.stroke()
    ctx.new_path(); ctx.move_to(-40, -40); ctx.curve_to(-90, -40, -110, -20, -150, -30)
    setc(ctx, hx('9fb3c8')); ctx.set_line_width(24); ctx.stroke()
    rect_r(ctx, -60, -80, 120, 80, 14); fl(ctx, hx('3d5a9e'), 5)
    ellipse(ctx, 0, -40, 32, 32); fl(ctx, hx('2b3b6a'), 4)
    if on and not blocked:
        ctx.save(); ctx.translate(0, -40); ctx.rotate(lf * 0.9)
        for j in range(3):
            ctx.rotate(2 * math.pi / 3); ellipse(ctx, 0, -16, 7, 15); setc(ctx, hx('cfe3f7')); ctx.fill()
        ctx.restore()
    for j in range(4):
        ctx.move_to(-26, -64 + 16 * j); ctx.line_to(26, -64 + 16 * j)
    setc(ctx, hx('6f8fc0')); ctx.set_line_width(3); ctx.stroke()
    ellipse(ctx, 40, -16, 7, 7); setc(ctx, GREEN if on else RED); ctx.fill()
    ctx.restore()
    # power cord to the left along the lawn
    ctx.move_to(x + 60, g - 10); ctx.curve_to(x + 120, g + 10, x + 140, g + 40, x + 90, g + 60)
    ctx.curve_to(x - 200, g + 90, x - 600, g + 50, x - 760, g + 40)
    setc(ctx, hx('2b2b3a')); ctx.set_line_width(6); ctx.stroke()


def air(ctx, x, y, lf, a=1.0, s=1.0, up=True):
    for j in range(4):
        ph = (lf * 0.12 + j / 4) % 1
        yy = y - (180 * ph * s if up else 0)
        ctx.move_to(x - 40 * s + 26 * s * j, yy); ctx.curve_to(x - 50 * s + 26 * s * j, yy - 30 * s, x - 30 * s + 26 * s * j, yy - 50 * s, x - 40 * s + 26 * s * j, yy - 80 * s)
    setc(ctx, (1, 1, 1, 0.8 * a)); ctx.set_line_width(6 * s); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()


def sleepy_dog(ctx, lf, x=FANX, g=GND - 80, s=DS, f_=-1, sleep=True):
    dog(ctx, x, g, s, f_, lf * (0.2 if sleep else 1.5), sleep=sleep)
    if sleep:
        for j in range(3):
            ph = (lf * 0.03 + j / 3) % 1
            text(ctx, "z", x + f_ * -40 + 30 * ph, g - 220 * s - 120 * ph, 30 + 16 * j, (1, 1, 1, 1 - ph), ow=0)


def broom(ctx, x0, y0, x1, y1):
    ctx.move_to(x0, y0); ctx.line_to(x1, y1); ink(ctx, 20); ctx.stroke()
    ctx.move_to(x0, y0); ctx.line_to(x1, y1); setc(ctx, hx('c08850')); ctx.set_line_width(11); ctx.stroke()
    a = math.atan2(y1 - y0, x1 - x0)
    ctx.save(); ctx.translate(x1, y1); ctx.rotate(a)
    poly(ctx, [(0, -16), (60, -40), (60, 40), (0, 16)]); fl(ctx, GOLD, 4)
    ctx.restore()


def world(ctx, lf):
    Y.world(ctx, lf, 0.0)


def fg_props(c):
    blob(c, 640, 1060, 2000, 260, 77, lw=6)
    rect_r(c, 1780, 1380, 70, 700, 10); c.set_source_rgba(0.55, 0.36, 0.22, 1); c.fill()
    ellipse(c, 1815, 1380, 60, 26); c.set_source_rgba(0.97, 0.98, 1, 1); c.fill()


def blurred_world(ctx, cx, cy, z, lf, u=0.6, droop=1.0):
    tmp = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    t = cairo.Context(tmp); cam(t, cx, cy, z, 0, 0, lf); world(t, lf); snowman(t, lf, u, droop); fan(t, lf)
    tmp.flush()
    a = np.ndarray((H, tmp.get_stride() // 4, 4), np.uint8, tmp.get_data())
    a[...] = cv2.GaussianBlur(a, (0, 0), 14); tmp.mark_dirty()
    ctx.set_source_surface(tmp, 0, 0); ctx.paint()


# ------------------------------------------------------------------ people
def stand(ctx, ch, x, k, p, f_=1, g=GND):
    p = dict(p); p['head'] = p.get('head', 0) + 1.5 * math.sin(_F[0] * 0.11 + x * 0.013)
    return draw(ctx, x, g - 186 * k, k, f_, ch, p)


def dadp(ctx, lf, eye='happy', mouth='smile', p=None, x=DADX, f_=1, g=GND, red=False):
    br = breathe(lf, 1)
    q = dict(eye=blink(eye, lf, 1), mouth=mouth, torso=br['torso'], head=br['head'], lsh=14, lel=-20, rsh=14, rel=-20)
    q.update(p or {})
    d = stand(ctx, DAD_R if red else DAD, x, KD, P(**q), f_, g)
    hat(ctx, d, HATD)
    return d


def kidp(ctx, lf, eye='normal', mouth='flat', p=None, x=KIDX, f_=-1, g=GND, mug=True):
    br = breathe(lf, 3)
    q = dict(eye=blink(eye, lf, 2), mouth=mouth, torso=br['torso'], head=br['head'], rsh=60, rel=-80, lsh=10, lel=-15)
    q.update(p or {})
    d = stand(ctx, KID, x, KK, P(**q), f_, g)
    hat(ctx, d, HATK)
    if mug:
        Y.mug(ctx, d['front'][0] - 6, d['front'][1] - 14, 0.9, lf)
    return d


def push_up(ctx, lf, x=DADX, red=True):
    """Dad under the flopped head, both arms up, straining"""
    shk = 3 * math.sin(lf * 1.7)
    d = dadp(ctx, lf, eye='glare' if (lf // 18) % 2 == 0 else 'closed', mouth='shout', x=x, red=red,
             p=dict(lsh=160 + shk, lel=-10, rsh=160 - shk, rel=-10, torso=-4, head=-8, lhip=12, rhip=-14))
    sweat(ctx, d['head'][0] - d['R'] * 1.1, d['head'][1] - d['R'] * 0.2, lf, 0.7)
    return d


# ------------------------------------------------------------------ shot 1: hook
HOOKCAM = (1350, 1250, 0.92)


def hook_scene(ctx, lf):
    world(ctx, lf)
    fan(ctx, lf, True, True)
    sleepy_dog(ctx, lf)
    d = push_up(ctx, lf)
    snowman(ctx, lf, 0.78, 1.0 + 0.03 * math.sin(lf * 0.4))
    k = kidp(ctx, lf, eye='normal', mouth='flat')
    snow_fall(ctx, lf, 26, 0.85)
    return d, k


def s1(ctx, f, lf=None):
    lf = f if lf is None else lf
    z = HOOKCAM[2] + 0.05 * eio(pop(lf, 0, 70))
    cam_ = (HOOKCAM[0], HOOKCAM[1], z)
    ctx.save(); cam(ctx, *cam_, 0, shake_at(lf, [0], 6, 8), f)
    hook_scene(ctx, lf)
    ctx.restore()
    card(ctx, 'p1', f, -6 if lf == f else f - lf - 6)
    t = 1 if lf == f else pop(lf, 0, 3)
    label(ctx, "\"STAND. UP!!\"", 540, 1440, 150, WHITE, -0.03, t)
    return cam_


# ------------------------------------------------------------------ shot 2: 10 minutes earlier - EASY -> inflate -> sag
CLICK, DOGIN, SAG, FLOMP = 46, 58, 80, 94


def s2(ctx, f):
    c = f - 70   # 0..104
    cam_ = (1360, 1230, 0.84 + 0.06 * c / 105)
    ctx.save(); cam(ctx, *cam_, 0, shake_at(c, [FLOMP], 6, 8), f)
    world(ctx, c)
    on = c >= CLICK
    dog_on = c >= DOGIN + 14
    fan(ctx, c, on, dog_on)
    if c < CLICK:
        u, dr = 0.0, 0.0
    elif c < SAG:
        u, dr = 0.85 * spring(c, CLICK, 10), 0.0
    else:
        u, dr = 0.85 - 0.07 * clamp((c - SAG) / 14), 1.0 * eio((c - SAG) / 14)
    if on and not dog_on:
        air(ctx, SNX - 40, GND - 60, c, 0.8)
    # the dog trots in from the right and curls up on the warm fan
    if c >= DOGIN:
        if dog_on:
            sleepy_dog(ctx, c)
        else:
            w = clamp((c - DOGIN) / 14)
            sleepy_dog(ctx, c, x=lerp(1900, FANX, w), g=lerp(GND, GND - 80, w ** 3), sleep=False)
    if c < FLOMP:
        stretch_ = spring(c, CLICK - 4, 6)
        d = dadp(ctx, c, eye='smug' if c < CLICK else 'happy', mouth='grin' if c < SAG else 'open', x=DADX - 40,
                 p=dict(rsh=lerp(30, 100, stretch_), rel=-60, lsh=14, lel=-20, head=-4))
        if c < CLICK + 6:
            # plug in hand
            px, py = d['front']
            rect_r(ctx, px - 14, py - 34, 28, 34, 6); fl(ctx, hx('2b2b3a'), 3)
        if c >= SAG:
            sweat(ctx, d['head'][0] + d['R'] * 1.0, d['head'][1] - d['R'] * 0.3, c, 0.6)
        snowman(ctx, c, u, dr)
    else:
        push_up(ctx, c, x=DADX)
        snowman(ctx, c, u, dr)
    if c >= CLICK and c < CLICK + 30:
        for j in range(5):
            sparkle(ctx, SNX + 200 * math.cos(j * 1.3 + c * 0.2), GND - 400 + 200 * math.sin(j * 1.3 + c * 0.2), 16, YEL)
    snow_fall(ctx, c, 26, 0.85)
    ctx.restore()
    label(ctx, "10 MINUTES EARLIER:", 540, 330, 84, GOLD, -0.02, pop(c, 0, 5))
    if c < 22:
        label(ctx, "\"Giant snowman?\"", 540, 1440, 112, WHITE, -0.02, pop(c, 2, 6))
    elif c < CLICK:
        label(ctx, "\"EASY.\"", 540, 1440, 170, GOLD, 0.03, pop(c, 22, 25))
    elif c < SAG:
        label(ctx, "*FWOOOMP!*", 540, 1440, 140, CYAN, -0.03, pop(c, CLICK, CLICK + 3))
    elif c < FLOMP:
        label(ctx, "*pffffff...*", 540, 1440, 120, WHITE, 0.02, pop(c, SAG, SAG + 3))
    else:
        label(ctx, "*FLOMP!*", 540, 1440, 160, RED, -0.03, pop(c, FLOMP, FLOMP + 3))
    return cam_


# ------------------------------------------------------------------ shot 3: montage (low angle, Dutch)
def s3(ctx, f):
    c = f - 175   # 0..134
    sub = 0 if c < 45 else (1 if c < 90 else 2)
    lc = c - (0, 45, 90)[sub]
    rot = (5, -6, 5)[sub]
    cams = ((1260, 1250, 1.0), (1280, 1250, 0.96), (1300, 1280, 1.02))
    cx, cy, z = cams[sub]
    cam_ = (cx, cy, z + 0.05 * lc / 45)
    hit = (22, 24, 30)[sub]
    ctx.save(); cam(ctx, *cam_, rot, shake_at(lc, [hit], 7, 10), f, sy=H / 2 + 100)
    world(ctx, c)
    fan(ctx, c, True, True)
    sleepy_dog(ctx, c)
    if sub == 0:
        # THE BROOM: props the chin up... it slips -> BONK
        if lc < hit:
            info = snowman(ctx, c, 0.8, 0.55)
            d = dadp(ctx, lc, eye='smug', mouth='grin', x=DADX, p=dict(rsh=120, rel=-20, lsh=110, lel=-20, torso=4))
            hx_, hy_ = info['head']
            broom(ctx, d['front'][0] - 40, d['front'][1] + 60, hx_ + 10, hy_ + info['rh'] * 0.95)
        else:
            dr = 0.55 + 0.5 * spring(lc, hit, 5)
            d = dadp(ctx, lc, eye='closed', mouth='open', x=DADX, p=dict(rsh=60, rel=-20, lsh=60, lel=-20, torso=-10, head=10))
            snowman(ctx, c, 0.8, dr)
            broom(ctx, DADX + 120, GND - 10, DADX + 420, GND - 60)
            if lc >= hit + 2:
                for j in range(5):
                    sparkle(ctx, d['head'][0] + 90 * math.cos(j * 1.25 + lc * 0.4), d['head'][1] - d['R'] * 1.2 + 26 * math.sin(j * 1.25 + lc * 0.4), 14, YEL)
    elif sub == 1:
        # THE ROPE: Dad leans back pulling the head up... SNAP -> flies into the snow
        if lc < hit:
            info = snowman(ctx, c, 0.8, lerp(1.0, 0.45, clamp(lc / 16)), side=-1)
            lean = clamp(lc / 10)
            d = dadp(ctx, lc, eye='glare', mouth='shout', x=DADX - 120, red=True,
                     p=dict(rsh=70, rel=10, lsh=60, lel=10, torso=-18 * lean, head=-10, lhip=20, rhip=-20))
            hx_, hy_ = info['head']
            ctx.move_to(d['front'][0], d['front'][1]); ctx.line_to(hx_, hy_ - info['rh'] * 0.2)
            setc(ctx, hx('c08850')); ctx.set_line_width(7); ctx.stroke()
        else:
            snowman(ctx, c, 0.8, lerp(0.45, 1.0, spring(lc, hit, 5)), side=-1)
            fly = clamp((lc - hit) / 8)
            if fly < 1:
                d = dadp(ctx, lc, eye='shock', mouth='open', x=lerp(DADX - 120, DADX - 400, fly), g=GND - 160 * math.sin(math.pi * fly),
                         p=dict(rsh=150, rel=0, lsh=150, lel=0, torso=-30, lhip=40, rhip=-40))
            else:
                # face-down in a snow pile, legs sticking out
                blob(ctx, DADX - 420, GND - 60, 190, 90, 11, lw=6)
                for lx in (-30, 30):
                    rect_r(ctx, DADX - 420 + lx - 16, GND - 230, 32, 120, 12); fl(ctx, DAD['pants'], 5)
                    ellipse(ctx, DADX - 420 + lx, GND - 236, 26, 18); fl(ctx, DAD['shoes'], 4)
                blob(ctx, DADX - 420, GND - 60, 190, 90, 11, lw=6)
            ctx.move_to(SNX - 200, GND - 400); ctx.line_to(SNX - 260, GND - 260 + 30 * math.sin(lc))
            setc(ctx, hx('c08850')); ctx.set_line_width(7); ctx.stroke()
    else:
        # HIS OWN LUNGS: blows into the valve - red face, cheeks puffed -> dizzy -> faints
        puff = 0.5 + 0.5 * math.sin(lc * 0.5)
        u = 0.55 + 0.05 * puff if lc < hit else 0.5
        snowman(ctx, c, u, 1.2)
        if lc < hit:
            d = dadp(ctx, lc, eye='closed', mouth='o', x=SNX - 210, f_=1, red=lc > 8,
                     p=dict(rsh=60, rel=-90, lsh=50, lel=-90, torso=14, head=8))
            for sd in (-1, 1):
                ellipse(ctx, d['head'][0] + sd * d['R'] * 0.45 + d['R'] * 0.15, d['head'][1] + d['R'] * 0.25, d['R'] * (0.24 + 0.08 * puff), d['R'] * (0.2 + 0.06 * puff))
                fl(ctx, hx('ff6f6f'), 3)
            air(ctx, SNX - 130, GND - 220, lc, 0.6, 0.5)
        else:
            fall = spring(lc, hit, 6)
            d = dadp(ctx, lc, eye='closed', mouth='wavy', x=SNX - 260, g=GND + 20 * fall,
                     p=dict(rsh=40, rel=-20, lsh=40, lel=-20, torso=-70 * fall, head=-10 * fall, lhip=20, rhip=-20))
            for j in range(4):
                sparkle(ctx, d['head'][0] + 80 * math.cos(j * 1.6 + lc * 0.4), d['head'][1] - d['R'] * 1.1 + 24 * math.sin(j * 1.6 + lc * 0.4), 14, YEL)
        life.react_bubble(ctx, MOM, P(eye='happy', mouth='open' if (lc // 5) % 2 else 'grin', head=0), lc, 4, x=230, y=820, r=115, ring=PINK)
    kidp(ctx, c, eye='normal' if sub < 2 else 'smug', mouth='flat')
    snow_fall(ctx, c, 22, 0.85)
    ctx.restore()
    titles = ("#1: THE BROOM", "#2: THE ROPE", "#3: HIS OWN LUNGS")
    label(ctx, titles[sub], 540, 560, 100, WHITE, (0.03, -0.03, 0.03)[sub], pop(lc, 0, 4))
    if sub == 0:
        if lc < hit:
            label(ctx, "\"See? EASY.\"", 540, 1440, 120, GOLD, 0.03, pop(lc, 4, 7))
        else:
            label(ctx, "*BONK!*", 540, 1440, 160, RED, -0.03, pop(lc, hit, hit + 3))
    elif sub == 1:
        if lc < hit:
            label(ctx, "\"HNNNNG!!\"", 540, 1440, 140, WHITE, 0.03, pop(lc, 4, 7))
        else:
            label(ctx, "*TWANG!*", 540, 1440, 160, CYAN, -0.03, pop(lc, hit, hit + 3))
    else:
        if lc < hit:
            label(ctx, "*PFFFFFF...*", 540, 1440, 130, PINK, -0.03, pop(lc, 4, 7))
        else:
            label(ctx, "*thud.*", 540, 1440, 140, WHITE, 0.03, pop(lc, hit, hit + 3))
    return cam_


# ------------------------------------------------------------------ shot 4: close-up - BUY A NEW ONE!!
YELL = 26


def s4(ctx, f):
    c = f - 310   # 0..54
    blurred_world(ctx, 1150, 1150, 1.7, c, 0.6, 1.1)
    sh = spring(c, YELL, 6)
    ctx.save(); cam(ctx, 540, 900, 1.08 + 0.06 * c / 55, 0, shake_at(c, [YELL], 7, 10), f)
    p = P(eye=blink('normal', c, 5) if c < YELL else 'glare', mouth='wavy' if c < YELL else 'shout', head=-5 * sh)
    fc = face(ctx, DAD_R, p, 540, 900 - 20 * sh, 200 + 10 * sh, 0, 1)
    # snow on his hat brim
    ctx.save(); ctx.translate(540, 900 - 20 * sh - 175)
    ctx.new_path(); ctx.arc(0, 40, 200, math.pi * 1.08, math.pi * 1.92); ctx.close_path(); fl(ctx, HATD, 6)
    rect_r(ctx, -215, 0, 430, 66, 30); fl(ctx, WHITE, 6)
    blob(ctx, -60, -150, 70, 40, 5, lw=5)
    ctx.restore()
    if c < YELL:
        sweat(ctx, 760, 760, c, 1.0)
    else:
        twitch(ctx, 770, 720, c, 1.2)
    ctx.restore()
    if c < YELL:
        label(ctx, "\"It's... BROKEN.\"", 540, 1440, 124, WHITE, -0.03, pop(c, 2, 6))
    else:
        label2(ctx, "\"BUY A", "NEW ONE!!\"", WHITE, pop(c, YELL, YELL + 3), 130, col2=RED, y=1420)
    return (540, 900, 1.0)


# ------------------------------------------------------------------ shot 5: the kid walks over and lifts the dog
PUT, LIFT = 14, 56


def s5(ctx, f):
    c = f - 365   # 0..79
    cam_ = (1420, 1250, 1.02 + 0.06 * eio(c / 80))
    ctx.save(); cam(ctx, *cam_, -2, 0, f)
    world(ctx, c)
    snowman(ctx, c, 0.5, 1.25)
    fan(ctx, c, True, c < LIFT)
    # Dad lying flat in the snow behind
    dadp(ctx, c, eye='closed', mouth='wavy', x=SNX - 280, g=GND + 30,
         p=dict(rsh=40, rel=-20, lsh=40, lel=-20, torso=-75, head=-10, lhip=20, rhip=-20))
    # mug left on the lawn
    if c >= PUT:
        Y.mug(ctx, KIDX + 10, GND - 30, 0.9, c)
    walk = clamp((c - PUT) / 30)
    kx = lerp(KIDX, FANX + 110, eio(walk))
    stp = math.sin(c * 0.6) * (1 - clamp((c - PUT - 30) / 4)) * (1 if c > PUT else 0)
    lift = spring(c, LIFT, 6)
    if c < LIFT:
        k = kidp(ctx, c, eye='flat', mouth='flat', x=kx, mug=c < PUT,
                 p=dict(lhip=18 * stp, rhip=-18 * stp, rsh=60 if c < PUT else lerp(20, 80, clamp((c - 40) / 10)), rel=-60 if c < PUT else -10, lsh=lerp(10, 70, clamp((c - 40) / 10)), lel=-10,
                        torso=10 * clamp((c - 44) / 8)))
        sleepy_dog(ctx, c)
    else:
        k = kidp(ctx, c, eye='flat', mouth='flat', x=kx, mug=False,
                 p=dict(rsh=lerp(80, 110, lift), rel=-60, lsh=lerp(70, 100, lift), lel=-60, torso=-4))
        sleepy_dog(ctx, c, x=k['front'][0] - 30, g=lerp(GND - 80, k['front'][1] + 70, lift), f_=-1)
    snow_fall(ctx, c, 20, 0.85)
    ctx.restore()
    if c < PUT + 8:
        label(ctx, "*sigh.*", 540, 1440, 140, WHITE, -0.03, pop(c, 2, 5))
    elif c < LIFT:
        label(ctx, "*crunch... crunch...*", 540, 1440, 104, CYAN, 0.02, pop(c, PUT + 8, PUT + 11))
    else:
        label(ctx, "*lift.*", 540, 1440, 150, GOLD, -0.03, pop(c, LIFT, LIFT + 3))
    return cam_


# ------------------------------------------------------------------ shot 6: macro insert - the fan grille uncovered
def s6(ctx, f):
    c = f - 445   # 0..49
    blurred_world(ctx, FANX - 100, GND - 200, 2.0, c, 0.5, 1.25)
    ctx.save(); cam(ctx, 540, 1050, 1.0 + 0.08 * c / 50, 4, shake_at(c, [10], 5, 8), f)
    # giant fan box filling the frame
    ctx.save(); ctx.translate(540, 1300); ctx.scale(4.2, 4.2)
    rect_r(ctx, -90, -110, 180, 130, 18); fl(ctx, hx('3d5a9e'), 3)
    ellipse(ctx, 0, -45, 56, 56); fl(ctx, hx('2b3b6a'), 3)
    ctx.save(); ctx.translate(0, -45); ctx.rotate(c * (0.15 + 0.9 * clamp((c - 8) / 10)))
    for j in range(3):
        ctx.rotate(2 * math.pi / 3); ellipse(ctx, 0, -26, 11, 25); setc(ctx, hx('cfe3f7')); ctx.fill()
    ctx.restore()
    for j in range(6):
        ctx.move_to(-56, -95 + 20 * j); ctx.line_to(56, -95 + 20 * j)
    setc(ctx, hx('6f8fc0')); ctx.set_line_width(1.5); ctx.stroke()
    ellipse(ctx, 70, -10, 8, 8); setc(ctx, GREEN); ctx.fill()
    ctx.restore()
    # dog's fluffy belly lifting off the top
    up = spring(c, 0, 6)
    ctx.save(); ctx.translate(540, 820 - 900 * up)
    ellipse(ctx, 0, 0, 380, 170); fl(ctx, hx('e8b878'), 8)
    for j in range(7):
        ctx.move_to(-300 + 100 * j, 120); ctx.line_to(-280 + 100 * j, 165)
    setc(ctx, INK); ctx.set_line_width(5); ctx.stroke()
    ctx.restore()
    if c >= 8:
        for j in range(6):
            ph = (c * 0.1 + j / 6) % 1
            x0 = 260 + 110 * j
            ctx.move_to(x0, 760 - 500 * ph); ctx.curve_to(x0 - 30, 700 - 500 * ph, x0 + 30, 640 - 500 * ph, x0, 580 - 500 * ph)
        setc(ctx, (1, 1, 1, 0.9)); ctx.set_line_width(12); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    ctx.restore()
    label(ctx, "*WHIRRRRR!*", 540, 1520, 140, CYAN, 0.03, pop(c, 8, 11))
    return (540, 1050, 1.0)


# ------------------------------------------------------------------ shot 7: FWOOOOMP -> PLOT TWIST -> dog goes back -> sag
BOOM, HOP, FLOP_ = 4, 56, 84


def s7(ctx, f):
    c = f - 495   # 0..114
    cam_ = (1350, 1150 - 40 * eio(c / 30), 0.78 + 0.05 * eio(c / 110))
    ctx.save(); cam(ctx, *cam_, 0, shake_at(c, [BOOM, FLOP_], 8, 10), f)
    world(ctx, c)
    blocked = c >= FLOP_
    fan(ctx, c, True, blocked)
    if c < FLOP_:
        u = 0.5 + 0.62 * spring(c, BOOM, 7)
        dr = 1.25 * (1 - spring(c, BOOM, 6))
    else:
        u = 1.12 - 0.3 * clamp((c - FLOP_) / 26)
        dr = 1.0 * eio((c - FLOP_ - 4) / 22)
    if not blocked:
        air(ctx, SNX - 40, GND - 60, c, 0.6)
    # Dad: blown onto his back, then sits up gaping, then "NO NO NO"
    if c < 30:
        dadp(ctx, c, eye='shock', mouth='open', x=SNX - 330, g=GND + 30,
             p=dict(rsh=150, rel=0, lsh=150, lel=0, torso=-75 + 20 * clamp(c / 30), head=-10, lhip=40, rhip=-30))
    elif c < FLOP_:
        d = dadp(ctx, c, eye='shock', mouth='open', x=SNX - 330, g=GND + 70,
                 p=dict(rsh=40, rel=-20, lsh=40, lel=-20, torso=-6, lhip=80, lkn=-80, rhip=80, rkn=-80))
    else:
        d = dadp(ctx, c, eye='shock', mouth='shout', x=SNX - 330, red=True,
                 p=dict(rsh=160 + 10 * math.sin(c * 1.2), rel=-10, lsh=160 - 10 * math.sin(c * 1.2), lel=-10, head=-6))
        sweat(ctx, d['head'][0] - d['R'] * 1.1, d['head'][1] - d['R'] * 0.2, c, 0.8)
    snowman(ctx, c, u, dr)
    # kid holding the dog -> dog hops down, trots back, flops on the fan
    kx = FANX + 110
    if c < HOP:
        k = kidp(ctx, c, eye='flat' if c < 34 else 'smug', mouth='flat', x=kx, mug=False, p=dict(rsh=110, rel=-60, lsh=100, lel=-60))
        sleepy_dog(ctx, c, x=k['front'][0] - 30, g=k['front'][1] + 70, f_=-1, sleep=False)
    else:
        k = kidp(ctx, c, eye='flat', mouth='flat' if c < FLOP_ else 'open', x=kx, mug=False,
                 p=dict(rsh=lerp(110, 30, spring(c, HOP, 5)), rel=-30, lsh=lerp(100, 20, spring(c, HOP, 5)), lel=-30))
        if c < FLOP_:
            w = clamp((c - HOP) / (FLOP_ - HOP))
            hop = abs(math.sin(w * math.pi * 3)) * 40
            sleepy_dog(ctx, c, x=lerp(kx - 60, FANX, w), g=lerp(GND, GND - 80, w ** 4) - hop, sleep=False, f_=-1)
        else:
            sleepy_dog(ctx, c)
    if BOOM <= c < BOOM + 20:
        rays(ctx, SNX, GND - 500, 80, 520, 1 - (c - BOOM) / 20, (1, 1, 0.8), 0.6)
    snow_fall(ctx, c, 26, 0.85)
    ctx.restore()
    if c < 14:
        label(ctx, "*FWOOOOMP!!*", 540, 1440, 140, CYAN, -0.03, pop(c, BOOM, BOOM + 3))
    elif c < 34:
        label(ctx, "\"...WHAT?!\"", 540, 1440, 150, WHITE, 0.03, pop(c, 14, 17))
    elif c < HOP + 10:
        label(ctx, "\"One move.\"", 540, 1440, 140, GOLD, -0.03, pop(c, 34, 37))
    elif c < FLOP_:
        label(ctx, "*hop hop hop*", 540, 1440, 120, WHITE, 0.02, pop(c, HOP + 10, HOP + 13))
    else:
        label(ctx, "\"NO NO NO!!\"", 540, 1440, 150, RED, -0.03, pop(c, FLOP_, FLOP_ + 3))
    if 14 <= c < HOP + 10:
        card(ctx, 'p2', c, 14)
    return cam_


def s_loop(ctx, f):
    return s1(ctx, f, f - 610 + 2)


SHOTS = [(0, s1), (70, s2), (175, s3), (310, s4), (365, s5), (445, s6), (495, s7), (610, s_loop)]
CUTS = [70, 175, 220, 265, 310, 365, 445, 495, 610]
FG = (s1, s2, s5, s7, s_loop)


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
                              "-i", "out/blowup_snowman_audio.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-profile:v", "high", "-level", "4.2",
                              "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-g", "30", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                              "-shortest", "-movflags", "+faststart", sys.argv[2]], stdin=subprocess.PIPE)
        for f in range(N):
            p.stdin.write(bytes(render1(f).get_data()))
        p.stdin.close(); p.wait()
