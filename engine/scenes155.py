"""'THE CHRISTMAS CARD PHOTO'. Original, general-audience comedy short, 22s (cosy December living room).
Shape (winners: star on top 'Mom needed ONE move' 2261, neighbor's lights 2289, Brussels sprouts 2710):
grown-up tries 3x, escalating fails -> someone else does it in ONE move + twist -> loop.
Hook:   medium-wide: Mom behind an instant camera on a tripod, shouting, arm up; the family in front of the fireplace
        in chaos (Dad mid-sneeze, kid pulling a face, puppy hopping). "EVERYBODY... SMILE!!" + 'THE CHRISTMAS CARD PHOTO:'
Beat 1: low-angle Dutch medium: #1 SAY CHEESE  "Say CHEESE!" -> *FLASH!* -> polaroid: Dad's eyes CLOSED "...DAD BLINKED."
        -> Mom bubble "AGAIN!!"
Beat 2: wide: #2 THE DOG  "Okay... SMILE!" -> *BOING!* the puppy leaps on Dad -> *THUD!* -> *FLASH!* -> polaroid:
        Dad on the floor, puppy licking his face *LICK LICK!*
Insert: macro: #3 THE TIMER  Mom's finger *click* -> *beep... beep... beep...* -> *FLASH!* -> polaroid: Mom face-planted
        in front of the family "...MOM FELL."
Close-up (the one face shot): Mom, holding 3 bad photos, eye twitch "ONE. NORMAL. PHOTO!!" (shout)
Wide:   the kid *sigh* "...let ME try." -> lifts the cookie jar above the camera "Who wants... COOKIES?!" -> *ZING!*
        Mom, Dad + puppy snap into perfect smiles -> *FLASH!* PLOT TWIST: JUST SAY 'COOKIES'.
Insert: the perfect polaroid (everyone beaming, a little drool) "...PERFECT." kid bubble smug -> hook loop."""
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
KID = dict(A.KID, shirt=hx('e8364f'))                  # red holiday sweater
DADC = dict(A.DADC, shirt=hx('22b45a'))                # green holiday sweater
MOM = dict(A.MOM, shirt=hx('ff5fa8'))
N = 660
KD, KK, KM = 1.08, 0.9, 1.04
MOMIN, DADX, KIDX, PUPX = 840, 1010, 1190, 1360      # the family line-up in front of the fireplace
CAMX = 1590                                           # tripod
MOMX = 1770                                           # Mom behind the camera (facing left)
PHC = (1090, 1290)                                    # what the camera sees (world centre)
PHW = 920                                             # ... and its world width

CAPS = {'p1': [[("THE CHRISTMAS", OUT)], [("CARD PHOTO:", GREEN)]],
        'p2': [[("PLOT TWIST:", RED)], [("JUST SAY ", OUT), ("\"COOKIES.\"", GOLD)]]}
scenes13.CAPS = CAPS
card = _card13


# ------------------------------------------------------------------ props
def instant_cam(ctx, x, g=GND, lf=0, led=0.0, flash=0.0, s=1.0, legs=True):
    """instant camera on a tripod; (x, g) = tripod foot centre. Lens faces left (towards the family)."""
    ctx.save(); ctx.translate(x, g); ctx.scale(s, s)
    if legs:
        for (ax, bx) in ((-10, -110), (10, 110), (0, 20)):
            ctx.new_path(); ctx.move_to(ax, -400); ctx.line_to(bx, 0); ink(ctx, 16); ctx.stroke()
            ctx.new_path(); ctx.move_to(ax, -400); ctx.line_to(bx, 0); setc(ctx, hx('5a5a6e')); ctx.set_line_width(9); ctx.stroke()
        rect_r(ctx, -30, -420, 60, 30, 8); fl(ctx, hx('3a3a4a'), 4)
    # body
    rect_r(ctx, -130, -580, 260, 170, 34); fl(ctx, TEAL, 6)
    rect_r(ctx, -130, -580, 260, 46, 20); setc(ctx, WHITE); ctx.fill()
    for j in range(5):                                   # rainbow stripe
        ctx.rectangle(-20 + 9 * j, -534, 9, 124); setc(ctx, (RED, ORANGE, GOLD, GREEN, BLUE)[j]); ctx.fill()
    rect_r(ctx, -130, -580, 260, 170, 34); ink(ctx, 5); ctx.stroke()
    # big lens (facing left)
    ellipse(ctx, -60, -486, 62, 62); fl(ctx, hx('3a3a4a'), 5)
    ellipse(ctx, -60, -486, 40, 40); setc(ctx, hx('5a7ad8')); ctx.fill()
    ellipse(ctx, -74, -500, 12, 12); setc(ctx, WHITE); ctx.fill()
    # flash window
    rect_r(ctx, 52, -566, 60, 34, 8); fl(ctx, (1, 1, 0.85) if flash <= 0 else (1, 1, 1), 4)
    if flash > 0:
        rays(ctx, 82, -549, 50, 260 * flash, flash, WHITE, 0.6)
    # timer LED + button
    ellipse(ctx, 92, -460, 14, 14); fl(ctx, RED if led > 0.5 else hx('7a2030'), 3)
    if led > 0.5:
        ellipse(ctx, 92, -460, 30, 30); setc(ctx, (1, 0.2, 0.3, 0.35)); ctx.fill()
    rect_r(ctx, 70, -606, 50, 28, 8); fl(ctx, RED, 4)
    ctx.restore()


def flash_fx(ctx, c, at, dur=9):
    if at <= c < at + dur:
        a = 1 - (c - at) / dur
        ctx.save(); ctx.identity_matrix(); ctx.rectangle(0, 0, W, H); setc(ctx, (1, 1, 1, min(1, a * 1.3))); ctx.fill(); ctx.restore()


def drool(ctx, d, lf, a=1.0):
    hx_, hy = d['head']; R = d['R']
    ellipse(ctx, hx_ - R * 0.12, hy + R * 0.78 + 6 * math.sin(lf * 0.4), 8 * a, 16 * a); setc(ctx, CYAN); ctx.fill()


def sparkles_on(ctx, d, lf):
    hx_, hy = d['head']; R = d['R']
    sparkle(ctx, hx_ - R * 1.15, hy - R * 0.6, 16 + 4 * math.sin(lf * 0.6), GOLD)
    sparkle(ctx, hx_ + R * 1.2, hy - R * 0.9, 12 + 4 * math.cos(lf * 0.5), YEL)


# ------------------------------------------------------------------ people
def stand(ctx, ch, x, k, p, f_=1, g=GND):
    return A.stand(ctx, ch, x, k, p, f_, g)


def person(ctx, ch, k, x, lf, seed, eye, mouth, p=None, f_=1, g=GND):
    br = breathe(lf, seed)
    q = dict(eye=blink(eye, lf, seed), mouth=mouth, torso=br['torso'], head=br['head'], lsh=14, lel=-10, rsh=14, rel=-10)
    q.update(p or {})
    return stand(ctx, ch, x, k, P(**q), f_, g)


def dad(ctx, lf, eye='happy', mouth='grin', p=None, x=DADX, f_=1, g=GND):
    return person(ctx, DADC, KD, x, lf, 1, eye, mouth, p, f_, g)


def kid(ctx, lf, eye='happy', mouth='grin', p=None, x=KIDX, f_=1, g=GND):
    return person(ctx, KID, KK, x, lf, 2, eye, mouth, p, f_, g)


def mom(ctx, lf, eye='glare', mouth='shout', p=None, x=MOMX, f_=-1, g=GND):
    return person(ctx, MOM, KM, x, lf, 4, eye, mouth, p, f_, g)


def pup(ctx, x, lf, hop=0.0, s=0.95, happy=True, f_=-1, g=GND):
    A.pup(ctx, x, g - hop, s, lf, happy, f_)


def tipped(ctx, x, ang, fn):
    """draw a character rotated about its feet (x, GND)"""
    ctx.save(); ctx.translate(x, GND); ctx.rotate(ang); ctx.translate(-x, -GND)
    d = fn()
    ctx.restore()
    ca, sa = math.cos(ang), math.sin(ang)
    out = {}
    for k_, v in d.items():
        if isinstance(v, tuple):
            dx, dy = v[0] - x, v[1] - GND
            out[k_] = (x + dx * ca - dy * sa, GND + dx * sa + dy * ca)
        else:
            out[k_] = v
    return out


# ------------------------------------------------------------------ the family line-up (live set + inside photos)
def family(ctx, lf, v, t=1.0):
    """v: 'chaos' (hook), 'pose', 'blink', 'jump' (t = pup leap 0..1), 'dog' (t = tip 0..1), 'trip', 'slump', 'snap' (t), 'perfect'"""
    hop = 0.0
    if v == 'perfect' or v == 'snap' and t > 0.5:
        u = 1.0 if v == 'perfect' else spring(t * 20, 10, 6)
        m = person(ctx, MOM, KM, MOMIN, lf, 4, 'happy', 'grin', dict(lsh=lerp(14, 150, u), lel=lerp(-10, -150, u), head=-6), 1)
        d = dad(ctx, lf, 'happy', 'grin', dict(rsh=lerp(14, 150, u), rel=lerp(-10, -150, u), head=-6))
        pup(ctx, PUPX - 40, lf, 50 * abs(math.sin(lf * 0.5)), f_=-1)
        for q in (m, d):
            drool(ctx, q, lf, 0.8); sparkles_on(ctx, q, lf)
        return
    if v == 'snap' or v == 'slump':
        m = tipped(ctx, MOMIN, -0.12, lambda: person(ctx, MOM, KM, MOMIN, lf, 4, 'closed', 'wavy', dict(head=14, lsh=10, rsh=10), 1))
        d = dad(ctx, lf, 'closed', 'flat', dict(head=12, torso=10))
        pup(ctx, PUPX - 40, lf, 0, happy=False, f_=-1)
        return
    if v == 'chaos':
        d = dad(ctx, lf, 'closed', 'o', dict(head=-18 + 6 * math.sin(lf * 0.9), torso=-8, rsh=80, rel=-130))
        ellipse(ctx, d['head'][0] - 20, d['head'][1] + d['R'] * 0.9, 26, 14); setc(ctx, (1, 1, 1, 0.7)); ctx.fill()   # sneeze puff
        k = kid(ctx, lf, 'happy', 'grin', dict(lsh=150 + 20 * math.sin(lf * 0.8), lel=-40, rsh=150 - 20 * math.sin(lf * 0.8), rel=-40,
                                                 head=10 * math.sin(lf * 0.5)), g=GND - 30 * abs(math.sin(lf * 0.45)))
        pup(ctx, PUPX, lf, 70 * abs(math.sin(lf * 0.5)))
        return
    if v in ('pose', 'blink'):
        d = dad(ctx, lf, 'closed' if v == 'blink' else 'happy', 'grin', dict(lsh=60, lel=-100))
        k = kid(ctx, lf, 'happy', 'grin', dict(rsh=60, rel=-100))
        pup(ctx, PUPX, lf, 0)
        return
    if v == 'jump':
        d = dad(ctx, lf, 'shock', 'o', dict(lsh=60, lel=-100))
        k = kid(ctx, lf, 'shock', 'o', dict(rsh=60, rel=-100))
        px = lerp(PUPX, DADX + 60, t); hop = 420 * math.sin(math.pi * t)
        pup(ctx, px, lf, hop + 120 * t)
        return
    if v == 'dog':
        d = tipped(ctx, DADX, -1.25 * t, lambda: dad(ctx, lf, 'closed', 'grin', dict(lsh=150, lel=-60, rsh=150, rel=-60)))
        k = kid(ctx, lf, 'closed', 'grin', dict(rsh=120, rel=-150, lsh=40, lel=-60, head=6 * math.sin(lf * 0.9)))
        hx_, hy = d['head']
        pup(ctx, hx_ + 40, lf, GND - hy - 40 + 8 * math.sin(lf * 1.1), f_=-1)
        if t >= 1:
            for j in range(3):   # lick marks
                ctx.new_path(); ctx.arc(hx_ + 10, hy + 10, 60 + 18 * j, -0.6, 0.4); setc(ctx, (1, 1, 1, 0.8)); ctx.set_line_width(5); ctx.stroke()
        return
    if v == 'trip':
        d = dad(ctx, lf, 'shock', 'o', dict(lsh=60, lel=-100))
        k = kid(ctx, lf, 'shock', 'o', dict(rsh=60, rel=-100))
        pup(ctx, PUPX, lf, 30)
        ctx.save(); ctx.translate(0, 70)
        tipped(ctx, 1400, -1.45, lambda: person(ctx, MOM, KM, 1400, lf, 4, 'closed', 'o', dict(lsh=170, lel=-20, rsh=170, rel=-20), -1))
        ctx.restore()
        stars_ko_ = __import__('eng').stars_ko
        stars_ko_(ctx, 760, GND - 40, lf * 0.05, 4, 70)


# ------------------------------------------------------------------ the set
def room(ctx, lf, jar_n=4):
    A.room(ctx, lf, jar_n)


def blurred_room(ctx, cx, cy, z, lf):
    tmp = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    t = cairo.Context(tmp); cam(t, cx, cy, z, 0, 0, lf); room(t, lf)
    tmp.flush()
    a = np.ndarray((H, tmp.get_stride() // 4, 4), np.uint8, tmp.get_data())
    a[...] = cv2.GaussianBlur(a, (0, 0), 14); tmp.mark_dirty()
    ctx.set_source_surface(tmp, 0, 0); ctx.paint()


fg_props = SF.fg_props


def photo(ctx, cx, cy, w, v, lf, a=0.0, s=1.0, t=1.0, dev=1.0):
    """polaroid of the family; dev = development (0 = blank grey, 1 = full colour)"""
    if s <= 0.01:
        return
    h = w * 0.86
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(a); ctx.scale(s, s)
    rect_r(ctx, -w / 2 - 30 + 12, -h / 2 - 30 + 16, w + 60, h + 150, 10); setc(ctx, (0, 0, 0, 0.3)); ctx.fill()
    rect_r(ctx, -w / 2 - 30, -h / 2 - 30, w + 60, h + 150, 10); fl(ctx, hx('fffdf6'), 6)
    ctx.save(); ctx.rectangle(-w / 2, -h / 2, w, h); ctx.clip()
    sc = w / PHW
    ctx.save(); ctx.scale(sc, sc); ctx.translate(-PHC[0], -PHC[1])
    room(ctx, lf)
    family(ctx, lf, v, t)
    ctx.restore()
    if dev < 1:
        ctx.rectangle(-w / 2, -h / 2, w, h); setc(ctx, (0.25, 0.27, 0.3, 1 - dev)); ctx.fill()
    ctx.restore()
    ctx.rectangle(-w / 2, -h / 2, w, h); ink(ctx, 4); ctx.stroke()
    ctx.restore()


def photo_pop(ctx, c, t0, v, lf, a=-0.05, y=880, w=600):
    u = spring(c, t0, 7)
    if c < t0:
        return
    photo(ctx, 540, y + 260 * (1 - u), w, v, lf, a * u, 0.35 + 0.65 * u, dev=clamp((c - t0) / 10))


# ------------------------------------------------------------------ shot 1: hook
HOOKCAM = (1250, 1260, 0.9)


def hook_scene(ctx, lf):
    room(ctx, lf)
    family(ctx, lf, 'chaos')
    instant_cam(ctx, CAMX, GND, lf, led=0)
    sh = 3 * math.sin(lf * 1.3)
    m = mom(ctx, lf, 'glare', 'shout', dict(lsh=160, lel=-30 + 10 * math.sin(lf * 0.7), rsh=60, rel=-120, head=-8 + sh, torso=-4))
    twitch(ctx, m['head'][0] + m['R'] * 0.75, m['head'][1] - m['R'] * 0.8, lf, 1.0)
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
    label2(ctx, "\"EVERYBODY...", "SMILE!!\"", WHITE, t, 140, col2=GOLD, y=1430)
    return cam_


# ------------------------------------------------------------------ shot 2: low-angle Dutch - #1 SAY CHEESE
FLASH2, PH2, AGAIN2 = 22, 28, 62


def s2(ctx, f):
    c = f - 60   # 0..99
    cam_ = (1100, 1330, 1.12 + 0.04 * c / 100)
    ctx.save(); cam(ctx, *cam_, -5, shake_at(c, [AGAIN2], 6, 6), f, sy=H / 2 + 80)
    room(ctx, c)
    family(ctx, c, 'blink' if FLASH2 - 3 <= c < FLASH2 + 8 else 'pose')
    instant_cam(ctx, CAMX, GND, c, flash=1 - (c - FLASH2) / 8 if FLASH2 <= c < FLASH2 + 8 else 0)
    ctx.restore()
    flash_fx(ctx, c, FLASH2)
    photo_pop(ctx, c, PH2, 'blink', c, -0.05)
    if c >= AGAIN2:
        life.react_bubble(ctx, MOM, P(eye='glare', mouth='shout', head=4 * math.sin(c * 0.9)), c, AGAIN2, x=900, y=540, r=105, ring=PINK)
    label(ctx, "#1: SAY CHEESE", 540, 340, 96, WHITE, 0.03, pop(c, 0, 4))
    if c < FLASH2:
        label(ctx, "\"Say CHEESE!\"", 540, 1440, 140, GOLD, -0.03, pop(c, 3, 6))
    elif c < PH2:
        label(ctx, "*FLASH!*", 540, 1440, 170, WHITE, 0.03, pop(c, FLASH2, FLASH2 + 3))
    elif c < AGAIN2:
        label(ctx, "\"...DAD BLINKED.\"", 540, 1440, 124, WHITE, -0.03, pop(c, PH2 + 6, PH2 + 9))
    else:
        label(ctx, "\"AGAIN!!\"", 540, 1440, 180, RED, 0.04, pop(c, AGAIN2, AGAIN2 + 3))
    return cam_


# ------------------------------------------------------------------ shot 3: wide - #2 THE DOG
LEAP3, THUD3, FLASH3, PH3, SER3 = 14, 30, 40, 46, 70


def s3(ctx, f):
    c = f - 160   # 0..89
    cam_ = (1250, 1250, 0.86 + 0.03 * c / 90)
    ctx.save(); cam(ctx, *cam_, 2, shake_at(c, [THUD3], 8, 12), f)
    room(ctx, c)
    if c < LEAP3:
        family(ctx, c, 'pose')
    elif c < THUD3 - 4:
        family(ctx, c, 'jump', eio(clamp((c - LEAP3) / 12)))
    else:
        family(ctx, c, 'dog', spring(c, THUD3 - 4, 6))
    instant_cam(ctx, CAMX, GND, c, flash=1 - (c - FLASH3) / 8 if FLASH3 <= c < FLASH3 + 8 else 0)
    mom(ctx, c, 'shock' if c >= LEAP3 else 'happy', 'o' if c >= LEAP3 else 'grin', dict(lsh=100, lel=-60, rsh=60, rel=-120))
    ctx.restore()
    flash_fx(ctx, c, FLASH3)
    photo_pop(ctx, c, PH3, 'dog', c, 0.05)
    if c >= SER3:
        life.react_bubble(ctx, MOM, P(eye='glare', mouth='flat', head=3 * math.sin(c * 0.6)), c, SER3, x=230, y=470, r=110, ring=PINK)
    label(ctx, "#2: THE DOG", 540, 340, 100, WHITE, -0.03, pop(c, 0, 4))
    if c < LEAP3:
        label(ctx, "\"Okay... SMILE!\"", 540, 1440, 130, GOLD, 0.03, pop(c, 2, 5))
    elif c < THUD3:
        label(ctx, "*BOING!*", 540, 1440, 170, CYAN, -0.03, pop(c, LEAP3, LEAP3 + 3))
    elif c < PH3:
        label(ctx, "*THUD!*", 540, 1440, 170, ORANGE, 0.03, pop(c, THUD3, THUD3 + 3))
    elif c < SER3:
        label(ctx, "*LICK LICK!*", 540, 1440, 150, PINK, -0.03, pop(c, PH3 + 6, PH3 + 9))
    else:
        label(ctx, "\"...SERIOUSLY?!\"", 540, 1440, 130, WHITE, 0.03, pop(c, SER3, SER3 + 3))
    return cam_


# ------------------------------------------------------------------ shot 4: macro insert - #3 THE TIMER
PRESS4, RUN4, FLASH4, PH4, FELL4 = 6, 20, 50, 56, 64


def s4(ctx, f):
    c = f - 250   # 0..89
    blurred_room(ctx, 1200, 1150, 1.6, c)
    ctx.save(); cam(ctx, 540, 960, 1.0 + 0.04 * c / 90, 3, shake_at(c, [FLASH4], 6, 8), f)
    # blink faster and faster
    if PRESS4 <= c < FLASH4:
        per = max(3, int(12 - 9 * (c - PRESS4) / (FLASH4 - PRESS4)))
        led = 1.0 if ((c - PRESS4) // per) % 2 == 0 else 0.0
    else:
        led = 0.0
    instant_cam(ctx, 540, 2560, c, led=led, flash=1 - (c - FLASH4) / 8 if FLASH4 <= c < FLASH4 + 8 else 0, s=3.0, legs=True)
    # Mom's finger pressing the red button, then gone
    if c < RUN4:
        push = spring(c, 2, 5) * (1 - spring(c, PRESS4 + 6, 5))
        fx_, fy_ = 540 + 95 * 3, 2560 - 606 * 3 - 40 + 50 * push
        rect_r(ctx, fx_ - 46, fy_ - 300, 92, 300, 44); fl(ctx, MOM['skin'], 6)
        rect_r(ctx, fx_ - 60, fy_ - 520, 120, 240, 40); fl(ctx, MOM['shirt'], 6)
    ctx.restore()
    flash_fx(ctx, c, FLASH4)
    photo_pop(ctx, c, PH4, 'trip', c, -0.04, y=860)
    label(ctx, "#3: THE TIMER", 540, 340, 96, WHITE, 0.03, pop(c, 0, 4))
    if c < RUN4:
        label(ctx, "*click.*", 540, 1440, 150, WHITE, -0.03, pop(c, PRESS4, PRESS4 + 3))
    elif c < FLASH4:
        label(ctx, "*beep... beep...*", 540, 1440, 120, RED, 0.03, pop(c, RUN4, RUN4 + 3))
    elif c < FELL4:
        label(ctx, "*FLASH!*", 540, 1440, 170, WHITE, 0.03, pop(c, FLASH4, FLASH4 + 3))
    else:
        label(ctx, "\"...MOM FELL.\"", 540, 1440, 140, WHITE, -0.03, pop(c, FELL4, FELL4 + 3))
    return (540, 960, 1.0)


# ------------------------------------------------------------------ shot 5: close-up - Mom loses it
SHOUT5 = 8


def s5(ctx, f):
    c = f - 340   # 0..69
    blurred_room(ctx, 1500, 1150, 1.7, c)
    ctx.save(); cam(ctx, 540, 960, 1.02 + 0.06 * c / 70, 0, shake_at(c, [SHOUT5], 8, 10), f)
    sh = c >= SHOUT5
    face(ctx, MOM, P(eye='glare' if sh else blink('shock', c, 4), mouth='shout' if sh else 'flat',
                     head=(5 * math.sin(c * 1.4) if sh else 0), lsh=20, lel=-20, rsh=20, rel=-20), 540, 900, 205, 0, -1)
    # the three bad photos, fanned in her hand
    for j, (v, a) in enumerate((('blink', -0.3), ('dog', 0.0), ('trip', 0.3))):
        photo(ctx, 220 + 80 * j, 1210 - 20 * abs(j - 1) + 6 * math.sin(c * 0.8 + j), 170, v, c, a, 1.0)
    ctx.restore()
    if sh:
        twitch(ctx, 690, 650, c, 1.3)
    if c < SHOUT5:
        label(ctx, "*twitch*", 540, 1440, 120, WHITE, 0.03, pop(c, 1, 4))
    else:
        label2(ctx, "\"ONE. NORMAL.", "PHOTO!!\"", WHITE, pop(c, SHOUT5, SHOUT5 + 3), 140, col2=RED, y=1420)
    return (540, 960, 1.0)


# ------------------------------------------------------------------ shot 6: wide - COOKIES (twist)
ME6, LIFT6, COOK6, SNAP6, FLASH6, CARD6 = 4, 26, 40, 54, 76, 84


def s6(ctx, f):
    c = f - 410   # 0..129
    cam_ = (1340, 1260, 0.82 + 0.06 * eio(clamp((c - SNAP6) / 10)))
    ctx.save(); cam(ctx, *cam_, 0, shake_at(c, [SNAP6], 6, 8), f)
    held = c >= LIFT6
    room(ctx, c, 0 if held else 4)
    family(ctx, c, 'snap', clamp((c - SNAP6 + 10) / 20) if c >= SNAP6 - 10 else 0.0)
    instant_cam(ctx, CAMX, GND, c, flash=1 - (c - FLASH6) / 8 if FLASH6 <= c < FLASH6 + 8 else 0)
    lift = spring(c, LIFT6, 6)
    kx = lerp(1930, MOMX, eio(clamp((c - 10) / 14)))
    k = kid(ctx, c, 'smug' if c < COOK6 else 'happy', 'flat' if c < LIFT6 else 'grin',
            dict(lsh=lerp(14, 165, lift), lel=lerp(-10, -10, lift), rsh=lerp(14, 165, lift), rel=-10, head=-4), x=kx, f_=-1)
    if held:
        jx = (k['front'][0] + k['back'][0]) / 2 if 'back' in k else k['front'][0]
        jy = min(k['front'][1], k.get('back', k['front'])[1]) + 40
        A.jar(ctx, jx, jy, 4)
        if c >= COOK6:
            rays(ctx, jx, jy - 70, 90, 220, 0.7, GOLD, 0.25)
    ctx.restore()
    flash_fx(ctx, c, FLASH6)
    if c >= CARD6:
        card(ctx, 'p2', c, CARD6, 200)
    if c < LIFT6:
        label(ctx, "*sigh.* \"Let ME try.\"", 540, 1440, 110, WHITE, -0.03, pop(c, ME6, ME6 + 3))
    elif c < COOK6:
        label(ctx, "\"Who wants...\"", 540, 1440, 140, WHITE, 0.03, pop(c, LIFT6, LIFT6 + 3))
    elif c < SNAP6:
        label(ctx, "\"...COOKIES?!\"", 540, 1440, 160, GOLD, -0.03, pop(c, COOK6, COOK6 + 3))
    elif c < FLASH6:
        label(ctx, "*ZING!*", 540, 1440, 180, YEL, 0.03, pop(c, SNAP6, SNAP6 + 3))
    else:
        label(ctx, "*FLASH!*", 540, 1440, 170, WHITE, 0.03, pop(c, FLASH6, FLASH6 + 3))
    return cam_


# ------------------------------------------------------------------ shot 7: insert - the perfect photo
PERF7, BEST7 = 10, 40


def s7(ctx, f):
    c = f - 540   # 0..74
    blurred_room(ctx, 1200, 1250, 1.3, c)
    ctx.save(); ctx.translate(540, 900); ctx.scale(1 + 0.04 * c / 75, 1 + 0.04 * c / 75); ctx.translate(-540, -900)
    u = spring(c, 0, 7)
    photo(ctx, 540, 960 + 200 * (1 - u), 740, 'perfect', c, -0.03, 0.5 + 0.5 * u, dev=clamp(c / 10))
    if c >= PERF7:
        for j in range(5):
            sparkle(ctx, 540 + 380 * math.cos(j * 1.3 + c * 0.05), 900 + 380 * math.sin(j * 1.3 + c * 0.05), 22 + 6 * math.sin(c * 0.4 + j), GOLD)
    ctx.restore()
    if c >= BEST7:
        life.react_bubble(ctx, KID, P(eye='smug', mouth='smile', head=3 * math.sin(c * 0.4)), c, BEST7, x=850, y=430, r=95, ring=GOLD)
    if c < BEST7:
        label(ctx, "\"...PERFECT.\"", 540, 1470, 150, GOLD, -0.03, pop(c, PERF7, PERF7 + 3))
    else:
        label(ctx, "\"Best card. EVER.\"", 540, 1470, 124, WHITE, 0.03, pop(c, BEST7, BEST7 + 3))
    return (540, 960, 1.0)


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
                              "-i", "out/christmas_card_photo_audio.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-profile:v", "high", "-level", "4.2",
                              "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-g", "30", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                              "-shortest", "-movflags", "+faststart", sys.argv[2]], stdin=subprocess.PIPE)
        for f in range(N):
            p.stdin.write(bytes(render1(f).get_data()))
        p.stdin.close(); p.wait()
