"""'DAD vs THE LOOSE TOOTH'. Original, general-audience comedy short, 22s (cosy winter kid's bedroom).
Shape (winner in the 06:00/10:00 UTC slots - lights / frozen turkey / frozen car / leaf pile): Dad's confident
'EASY.' -> 3 escalating fails -> someone else does it in ONE move.
Hook:   kid's bedroom medium shot (star wallpaper, snowy window + swaying curtains, bed with teddy, rocket poster, fairy
        lights, toy box, rug, dog bed): a string runs from the kid's wobbly tooth to the doorknob, kid squeezing his eyes
        shut, sweating; Dad in the doorway gripping the open door, grinning "ONE... TWO..." Caption 'DAD vs THE LOOSE
        TOOTH:'.
Beat 0: '1 MINUTE EARLIER:' kid wiggles his tooth "It's WIGGLY!" -> Dad whips out a string, smug "Loose tooth? EASY."
Beat 1: low-angle Dutch montage: #1 THE DOOR *SLAM!* -> the KNOB pops off, dangles from his tooth. NOPE!
        #2 THE TOY CAR *VROOOM* -> circles him, wraps him up like a mummy. NOPE!
        #3 THE DOG "FETCH!" -> the dog sprints off, the kid flies behind him on his tummy *WHOOSH* - tooth holds. NOPE!
Insert: macro on the tooth, string knotted on it, *wiggle wiggle* "STILL. THERE."
Close-up (the one face shot): Dad, sweaty, "Fine..." -> "PLAN D!!" (shout mouth)
Twist:  wide: Dad aims a toy ROCKET tied to the string "3... 2..." -> Mom strolls in with cookies "Cookie, sweetie?"
        -> *CRUNCH* -> *PING!* the tooth pops out in ONE bite. PLOT TWIST: MOM USED A COOKIE. Dad "...a COOKIE?!"
Payoff: gap-tooth kid holds up the tooth "IT'S OUT!!", Mom munching "You're welcome." -> kid: "Dad... THIS one's
        wiggly too!" -> Dad's eyes sparkle, string up "ONE... TWO..." -> hook loop."""
from eng3 import *
import doodle, sys, subprocess, random, os
import numpy as np, cv2
from doodle import INK, fl, ink, draw
from scenes6 import pop, sparkle, shake_at
from scenes32 import label, rect_r, face, rays
from scenes48 import label2
from scenes58 import sweat, twitch
from scenes65 import dog
import scenes130
import scenes13
from scenes13 import card as _card13
import life
from life import blink, spring, breathe

_F = [0.0]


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
STRING = hx('fff6e0')
KID = dict(doodle.BOY, hood=False, shades=False, shirt=hx('ffc93c'), pants=hx('3d7bff'), shoes=hx('ff4d5e'))
DAD = dict(doodle.DAD, shirt=hx('3fd6a0'), pants=hx('34477e'), shoes=hx('7a4a2c'))
MOM = dict(doodle.MOM_G, shirt=hx('ff5fa8'), pants=hx('3d5a9e'), shoes=hx('ffc93c'))
N = 660
FLOOR = 1560
GND = 1590
KK, KM, KD = 0.95, 1.08, 1.12
KIDX, DADX, MOMX = 1000, 1440, 1380
DX0, DW, DTOP = 1300, 250, 880          # door: hinge x, width, top
KNOBY = 1290

CAPS = {'p1': [[("DAD vs THE ", OUT), ("LOOSE TOOTH:", ORANGE)]],
        'p2': [[("PLOT TWIST:", RED)], [("MOM USED A ", OUT), ("COOKIE.", ORANGE)]]}
scenes13.CAPS = CAPS
card = _card13


# ------------------------------------------------------------------ props
def mouth_pt(d, f_):
    hx_, hy_ = d['head']; R = d['R']
    return (hx_ + f_ * R * 0.08, hy_ + R * 0.5)


def string(ctx, a, b, sag=0.0, w=5):
    mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + sag
    ctx.new_path(); ctx.move_to(*a); ctx.curve_to(lerp(a[0], mx, 0.7), lerp(a[1], my, 0.9), lerp(b[0], mx, 0.7), lerp(b[1], my, 0.9), *b)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ink(ctx, w + 5); ctx.stroke_preserve(); setc(ctx, STRING); ctx.set_line_width(w); ctx.stroke()


def knob(ctx, x, y, s=1.0):
    ellipse(ctx, x, y, 22 * s, 22 * s); fl(ctx, GOLD, 4)
    ellipse(ctx, x - 7 * s, y - 7 * s, 6 * s, 5 * s); setc(ctx, (1, 1, 1, 0.8)); ctx.fill()


def door(ctx, ang, has_knob=True, lf=0):
    """ang 0 = closed, 1 = wide open (swung toward camera). returns knob position"""
    a = math.radians(80 * ang)
    # frame + dark hallway behind
    rect_r(ctx, DX0 - 26, DTOP - 26, DW + 52, FLOOR - DTOP + 26, 8); fl(ctx, WHITE, 5)
    ctx.rectangle(DX0, DTOP, DW, FLOOR - DTOP); fl(ctx, hx('6a5a8a'), 4)
    ctx.rectangle(DX0, FLOOR - 80, DW, 80); setc(ctx, hx('8a6a5a')); ctx.fill()
    # hallway lamp glow
    ellipse(ctx, DX0 + DW * 0.6, DTOP + 120, 70, 70); setc(ctx, (1, 0.9, 0.6, 0.35)); ctx.fill()
    ex = DX0 + DW * math.cos(a)
    lift = 36 * math.sin(a)
    pts = [(DX0, DTOP), (ex, DTOP - lift), (ex, FLOOR + lift * 0.6), (DX0, FLOOR)]
    poly(ctx, pts); fl(ctx, hx('ffb35c'), 5)
    # two panels
    for (t0, t1) in ((0.12, 0.42), (0.52, 0.9)):
        q = [(lerp(DX0, ex, 0.18), lerp(DTOP, DTOP - lift, 0.18) + (FLOOR - DTOP) * t0),
             (lerp(DX0, ex, 0.82), lerp(DTOP, DTOP - lift, 0.82) + (FLOOR - DTOP) * t0),
             (lerp(DX0, ex, 0.82), lerp(DTOP, DTOP - lift, 0.82) + (FLOOR - DTOP) * t1),
             (lerp(DX0, ex, 0.18), lerp(DTOP, DTOP - lift, 0.18) + (FLOOR - DTOP) * t1)]
        poly(ctx, q); fl(ctx, hx('ffc98a'), 3)
    # little name sign
    sx = lerp(DX0, ex, 0.5)
    if math.cos(a) > 0.35:
        rect_r(ctx, sx - 60 * math.cos(a), DTOP + 60, 120 * math.cos(a), 50, 10); fl(ctx, MINT, 3)
        for j in range(3):
            sparkle(ctx, sx + (j - 1) * 34 * math.cos(a), DTOP + 85, 10, WHITE)
    kp = (ex - 30 * math.cos(a) * (1 if ang < 0.5 else 0.6) - 8 * (ang >= 0.5), KNOBY - lift * 0.2)
    if has_knob:
        knob(ctx, *kp)
    return kp


def star_wall(ctx):
    ctx.rectangle(-3000, -3000, 9000, 9000); setc(ctx, hx('cfe6ff')); ctx.fill()
    rnd = random.Random(134)
    for k in range(110):
        x, y = rnd.uniform(-400, 2500), rnd.uniform(150, FLOOR - 40)
        if k % 3:
            sparkle(ctx, x, y, 11, hx('fff3b0'))
        else:
            ellipse(ctx, x, y, 6, 6); setc(ctx, hx('a9cdf5')); ctx.fill()


def window(ctx, lf):
    x0, x1, y0, y1 = 760, 1100, 640, 1010
    rect_r(ctx, x0 - 20, y0 - 20, x1 - x0 + 40, y1 - y0 + 40, 12); fl(ctx, WHITE, 5)
    ctx.rectangle(x0, y0, x1 - x0, y1 - y0); fl(ctx, hx('27325e'), 4)
    ctx.save(); ctx.rectangle(x0, y0, x1 - x0, y1 - y0); ctx.clip()
    ellipse(ctx, x0 + 260, y0 + 80, 36, 36); setc(ctx, hx('fff6c8')); ctx.fill()                 # moon
    for k in range(30):                                                                       # falling snow
        rr = random.Random(k)
        x = x0 + (rr.uniform(0, 1) * (x1 - x0) + 12 * math.sin(lf * 0.05 + k)) % (x1 - x0)
        y = y0 + (rr.uniform(0, 1) * (y1 - y0) + lf * (1.6 + rr.uniform(0, 1.2))) % (y1 - y0)
        ellipse(ctx, x, y, 5, 5); setc(ctx, (1, 1, 1, 0.9)); ctx.fill()
    ellipse(ctx, x0 + 40, y1 + 40, 200, 90); setc(ctx, hx('f2f7ff')); ctx.fill()               # snowy roofs
    ellipse(ctx, x1 - 20, y1 + 50, 220, 100); setc(ctx, hx('e3ecfa')); ctx.fill()
    ctx.restore()
    ctx.move_to((x0 + x1) / 2, y0); ctx.line_to((x0 + x1) / 2, y1); ctx.move_to(x0, (y0 + y1) / 2); ctx.line_to(x1, (y0 + y1) / 2)
    ink(ctx, 12); ctx.stroke()
    ctx.move_to((x0 + x1) / 2, y0); ctx.line_to((x0 + x1) / 2, y1); ctx.move_to(x0, (y0 + y1) / 2); ctx.line_to(x1, (y0 + y1) / 2)
    setc(ctx, WHITE); ctx.set_line_width(6); ctx.stroke()
    rect_r(ctx, x0 - 50, y1 + 10, x1 - x0 + 100, 30, 10); fl(ctx, WHITE, 4)                    # sill
    # swaying curtains
    sw = 10 * math.sin(lf * 0.07)
    for side, xx in ((-1, x0 - 40), (1, x1 + 40)):
        poly(ctx, [(xx - 40, y0 - 50), (xx + 40, y0 - 50), (xx + 50 + side * sw * 0.3 + side * 10, y1 + 60), (xx - 50 + side * sw, y1 + 70)])
        fl(ctx, hx('ff8ab8'), 5)
        for j in (-15, 15):
            ctx.move_to(xx + j, y0 - 40); ctx.line_to(xx + j * 1.6 + side * sw * 0.6, y1 + 50)
        setc(ctx, hx('ff6fa6')); ctx.set_line_width(5); ctx.stroke()
    rect_r(ctx, x0 - 110, y0 - 66, x1 - x0 + 220, 22, 10); fl(ctx, hx('a8683e'), 4)
    # little cactus on the sill
    rect_r(ctx, x1 - 80, y1 - 20, 50, 34, 8); fl(ctx, ORANGE, 3)
    rect_r(ctx, x1 - 70, y1 - 74, 30, 60, 14); fl(ctx, GREEN, 3)


def fairy_lights(ctx, lf):
    ctx.new_path(); ctx.move_to(180, 560)
    ctx.curve_to(380, 660, 520, 660, 700, 570)
    ink(ctx, 4); ctx.stroke()
    cols = (RED, GOLD, BLUE, MINT, PINK)
    for j in range(9):
        t = j / 8
        x = (1 - t) ** 3 * 180 + 3 * (1 - t) ** 2 * t * 380 + 3 * (1 - t) * t * t * 520 + t ** 3 * 700
        y = (1 - t) ** 3 * 560 + 3 * (1 - t) ** 2 * t * 660 + 3 * (1 - t) * t * t * 660 + t ** 3 * 570
        on = 0.55 + 0.45 * math.sin(lf * 0.2 + j * 1.3)
        ellipse(ctx, x, y + 16, 16, 16); setc(ctx, cols[j % 5] + (0.25 * on,)); ctx.fill()
        ellipse(ctx, x, y + 14, 8, 11); fl(ctx, cols[j % 5], 3)


def poster(ctx):
    rect_r(ctx, 260, 720, 220, 290, 8); fl(ctx, hx('27325e'), 5)
    ctx.save(); ctx.translate(370, 860); ctx.rotate(0.35)
    rect_r(ctx, -26, -80, 52, 150, 24); fl(ctx, WHITE, 4)
    poly(ctx, [(-26, -50), (0, -120), (26, -50)]); fl(ctx, RED, 4)
    poly(ctx, [(-26, 40), (-56, 90), (-26, 70)]); fl(ctx, RED, 3)
    poly(ctx, [(26, 40), (56, 90), (26, 70)]); fl(ctx, RED, 3)
    ellipse(ctx, 0, -20, 14, 14); fl(ctx, CYAN, 3)
    poly(ctx, [(-16, 74), (0, 130), (16, 74)]); fl(ctx, GOLD, 3)
    ctx.restore()
    for (x, y) in ((300, 760), (450, 960), (440, 770)):
        sparkle(ctx, x, y, 12, YEL)


def bed(ctx, lf):
    # headboard
    rect_r(ctx, 120, FLOOR - 470, 70, 470, 20); fl(ctx, hx('8fd3ff'), 5)
    # mattress + blanket
    rect_r(ctx, 150, FLOOR - 270, 520, 150, 24); fl(ctx, WHITE, 5)
    rect_r(ctx, 300, FLOOR - 290, 400, 200, 30); fl(ctx, hx('8a7cff'), 5)
    for j in range(4):
        sparkle(ctx, 360 + j * 90, FLOOR - 200 + 20 * (j % 2), 14, YEL)
    ellipse(ctx, 240, FLOOR - 300, 90, 46); fl(ctx, hx('fff1c4'), 5)                       # pillow
    rect_r(ctx, 160, FLOOR - 130, 520, 30, 10); fl(ctx, hx('a8683e'), 4)
    for lx in (175, 650):
        rect_r(ctx, lx - 14, FLOOR - 110, 28, 110, 8); fl(ctx, hx('8a5a3a'), 4)
    # teddy on the pillow
    tx, ty = 250, FLOOR - 360
    for ex in (-34, 34):
        ellipse(ctx, tx + ex, ty - 44, 20, 20); fl(ctx, hx('c98a52'), 4)
    ellipse(ctx, tx, ty + 34, 46, 40); fl(ctx, hx('c98a52'), 4)
    ellipse(ctx, tx, ty, 44, 40); fl(ctx, hx('c98a52'), 4)
    ellipse(ctx, tx, ty + 12, 18, 13); fl(ctx, hx('f3d2a8'), 3)
    for ex in (-14, 14):
        ellipse(ctx, tx + ex, ty - 6, 5, 6); setc(ctx, INK); ctx.fill()


def toybox(ctx):
    x = 1700
    rect_r(ctx, x - 130, FLOOR - 170, 260, 170, 16); fl(ctx, hx('ff8a5c'), 5)
    ellipse(ctx, x - 40, FLOOR - 190, 46, 46); fl(ctx, BLUE, 4)                             # ball
    rect_r(ctx, x + 10, FLOOR - 260, 30, 100, 10); fl(ctx, GREEN, 4)                       # toy sword
    poly(ctx, [(x + 70, FLOOR - 170), (x + 100, FLOOR - 250), (x + 130, FLOOR - 170)]); fl(ctx, YEL, 4)
    for j in range(3):
        sparkle(ctx, x - 80 + j * 80, FLOOR - 90, 16, WHITE)


def dogbed(ctx, x, lf, dog_on=True):
    ellipse(ctx, x, FLOOR + 70, 150, 50); fl(ctx, hx('ff8ab8'), 5)
    ellipse(ctx, x, FLOOR + 56, 112, 30); setc(ctx, hx('ffd0e4')); ctx.fill()
    if dog_on:
        dog(ctx, x - 10, FLOOR + 80, 0.38, 1, lf, sleep=True)


def room(ctx, lf, door_ang=0.0, has_knob=True, dog_on=True):
    star_wall(ctx)
    # baseboard + floor
    ctx.rectangle(-3000, FLOOR - 26, 9000, 26); fl(ctx, WHITE, 4)
    ctx.rectangle(-3000, FLOOR, 9000, 3000); setc(ctx, hx('d9a46a')); ctx.fill()
    ctx.move_to(-3000, FLOOR); ctx.line_to(6000, FLOOR); ink(ctx, 6); ctx.stroke()
    for k in range(-30, 60):
        ctx.move_to(k * 120, FLOOR); ctx.line_to(k * 120 - 260, FLOOR + 900)
    setc(ctx, hx('c78f58')); ctx.set_line_width(4); ctx.stroke()
    life.light_shaft(ctx, [(780, FLOOR + 10), (1120, FLOOR + 10), (1380, FLOOR + 330), (900, FLOOR + 330)], 0.2)
    fairy_lights(ctx, lf)
    poster(ctx)
    window(ctx, lf)
    bed(ctx, lf)
    toybox(ctx)
    # rug
    ellipse(ctx, 1020, FLOOR + 120, 380, 66); fl(ctx, hx('3fd6a0'), 5)
    ellipse(ctx, 1020, FLOOR + 120, 300, 44); setc(ctx, hx('9df0d0')); ctx.fill()
    kp = door(ctx, door_ang, has_knob, lf)
    if dog_on:
        dogbed(ctx, 560, lf)
    return kp


def fg_props(c):
    # out-of-focus foreground: desk-chair back bottom-left + plant bottom-right
    rect_r(c, 640, 1880, 200, 700, 40); c.set_source_rgba(0.95, 0.42, 0.36, 1); c.fill()
    rect_r(c, 1500, 1980, 160, 300, 24); c.set_source_rgba(0.98, 0.62, 0.25, 1); c.fill()
    for a in (-0.8, -0.3, 0.2, 0.7):
        ellipse(c, 1580 + 120 * math.sin(a), 1920 - 90 * math.cos(a), 44, 110, a); c.set_source_rgba(0.16, 0.65, 0.33, 1); c.fill()


def blurred_room(ctx, cx, cy, z, lf):
    tmp = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    t = cairo.Context(tmp); cam(t, cx, cy, z, 0, 0, lf); room(t, lf, 0.0)
    tmp.flush()
    a = np.ndarray((H, tmp.get_stride() // 4, 4), np.uint8, tmp.get_data())
    a[...] = cv2.GaussianBlur(a, (0, 0), 14); tmp.mark_dirty()
    ctx.set_source_surface(tmp, 0, 0); ctx.paint()


# ------------------------------------------------------------------ people
def stand(ctx, ch, x, k, p, f_=1, g=GND):
    p = dict(p); p['head'] = p.get('head', 0) + 1.5 * math.sin(_F[0] * 0.11 + x * 0.013)
    return draw(ctx, x, g - 186 * k, k, f_, ch, p)


def kid(ctx, lf, eye='normal', mouth='open', p=None, x=KIDX, f_=1, gp=False):
    br = breathe(lf, 3)
    q = dict(eye=blink(eye, lf, 2), mouth=mouth, torso=br['torso'], head=br['head'], lsh=14, lel=-10, rsh=14, rel=-10)
    q.update(p or {})
    d = stand(ctx, KID, x, KK, P(**q), f_)
    if gp:
        scenes130.gap(ctx, d, f_)
    return d


def dad(ctx, lf, eye='happy', mouth='grin', p=None, x=DADX, f_=-1):
    br = breathe(lf, 1)
    q = dict(eye=blink(eye, lf, 1), mouth=mouth, torso=br['torso'], head=br['head'], lsh=14, lel=-10, rsh=14, rel=-10)
    q.update(p or {})
    return stand(ctx, DAD, x, KD, P(**q), f_)


def mom(ctx, lf, eye='happy', mouth='smile', p=None, x=MOMX, f_=-1):
    br = breathe(lf, 4)
    q = dict(eye=blink(eye, lf, 4), mouth=mouth, torso=br['torso'], head=br['head'] - 2, lsh=14, lel=-10, rsh=70, rel=-80)
    q.update(p or {})
    return stand(ctx, MOM, x, KM, P(**q), f_)


def cookie(ctx, x, y, s=1.0, bite=False):
    ellipse(ctx, x, y, 34 * s, 32 * s); fl(ctx, hx('e0a35c'), 4)
    if bite:
        ellipse(ctx, x + 26 * s, y - 18 * s, 18 * s, 16 * s); setc(ctx, (0, 0, 0, 0)); ctx.save(); ctx.set_operator(cairo.OPERATOR_SOURCE); ctx.restore()
    for (ox, oy) in ((-12, -8), (10, 6), (-4, 14), (14, -12)):
        ellipse(ctx, x + ox * s, y + oy * s, 5 * s, 5 * s); setc(ctx, hx('6a3a1a')); ctx.fill()


def plate(ctx, x, y, n=3):
    ellipse(ctx, x, y, 80, 22); fl(ctx, WHITE, 4)
    for j in range(n):
        cookie(ctx, x - 34 + j * 34, y - 18 - 8 * (j % 2), 0.8)


def tooth(ctx, x, y, s=1.0, a=0.0, glow=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    if glow > 0:
        ellipse(ctx, 0, 0, 40, 40); setc(ctx, (1, 1, 0.8, 0.4 * glow)); ctx.fill()
    ctx.new_path(); ctx.move_to(-14, -16); ctx.curve_to(-16, 6, -12, 20, -6, 20); ctx.line_to(-2, 8); ctx.line_to(2, 8)
    ctx.line_to(6, 20); ctx.curve_to(12, 20, 16, 6, 14, -16); ctx.curve_to(6, -22, -6, -22, -14, -16); ctx.close_path()
    fl(ctx, WHITE, 3)
    ctx.restore()


def rocket(ctx, x, y, s=1.0, a=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    poly(ctx, [(-26, 40), (-56, 90), (-26, 70)]); fl(ctx, BLUE, 4)
    poly(ctx, [(26, 40), (56, 90), (26, 70)]); fl(ctx, BLUE, 4)
    rect_r(ctx, -28, -70, 56, 150, 24); fl(ctx, WHITE, 4)
    poly(ctx, [(-28, -46), (0, -120), (28, -46)]); fl(ctx, RED, 4)
    ellipse(ctx, 0, -10, 15, 15); fl(ctx, CYAN, 3)
    rect_r(ctx, -28, 30, 56, 16, 4); fl(ctx, RED, 3)
    ctx.restore()


def car(ctx, x, y, s=1.0, f_=1, lf=0):
    ctx.save(); ctx.translate(x, y); ctx.scale(f_ * s, s)
    rect_r(ctx, -70, -50, 140, 40, 16); fl(ctx, RED, 4)
    rect_r(ctx, -36, -80, 70, 36, 12); fl(ctx, RED, 4)
    rect_r(ctx, -26, -74, 24, 22, 5); fl(ctx, CYAN, 3)
    rect_r(ctx, 6, -74, 22, 22, 5); fl(ctx, CYAN, 3)
    for wx in (-40, 40):
        ellipse(ctx, wx, -10, 20, 20); fl(ctx, hx('3a2a40'), 4)
        ellipse(ctx, wx + 6 * math.cos(lf), -10 + 6 * math.sin(lf), 5, 5); setc(ctx, WHITE); ctx.fill()
    ctx.restore()


def speed_h(ctx, x, y, n=6, L=220, a=0.7, d=-1):
    for j in range(n):
        yy = y + (j - n / 2) * 26
        ctx.move_to(x, yy); ctx.line_to(x + d * L * (0.6 + 0.4 * ((j * 7) % 3) / 2), yy)
    setc(ctx, (1, 1, 1, a)); ctx.set_line_width(7); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()


def nope(ctx, t, y=1440):
    label(ctx, "NOPE!", 540, y, 150, RED, -0.06, t)


# ------------------------------------------------------------------ shot 1: hook
HOOKCAM = (1190, 1300, 1.0)


def hook_scene(ctx, lf):
    ang = 0.82 + 0.04 * math.sin(lf * 0.3)
    kp = room(ctx, lf, ang)
    k = kid(ctx, lf, eye='closed', mouth='open', p=dict(lsh=-30, lel=-110, rsh=-20, rel=-120, head=-3 + 2 * math.sin(lf * 1.3)))
    string(ctx, mouth_pt(k, 1), kp, 6, 5)
    knob(ctx, *kp)
    shk = 3 * math.sin(lf * 1.1)
    d = dad(ctx, lf, eye='happy', mouth='shout' if (lf // 18) % 2 == 0 else 'grin',
            p=dict(lsh=70 + shk, lel=-60, rsh=120 + shk, rel=-20, torso=-6, head=4), x=DADX + 20, f_=-1)
    sweat(ctx, k['head'][0] - k['R'] * 1.1, k['head'][1] - k['R'] * 0.3, lf, 0.6)
    sweat(ctx, k['head'][0] + k['R'] * 0.9, k['head'][1] - k['R'] * 0.5, lf + 40, 0.5)


def s1(ctx, f, lf=None):
    lf = f if lf is None else lf
    z = HOOKCAM[2] + 0.05 * eio(pop(lf, 0, 70))
    cam_ = (HOOKCAM[0], HOOKCAM[1], z)
    ctx.save(); cam(ctx, *cam_, 0, shake_at(lf, [0], 6, 8), f)
    hook_scene(ctx, lf)
    ctx.restore()
    card(ctx, 'p1', f, -6 if lf == f else f - lf - 6)
    t = 1 if lf == f else pop(lf, 0, 3)
    label(ctx, "\"ONE... TWO...\"", 540, 1420, 124, WHITE, -0.03, t)
    return cam_


# ------------------------------------------------------------------ shot 2: 1 minute earlier - "EASY."
def s2(ctx, f):
    c = f - 70   # 0..95
    cam_ = (1150 - 10 * c / 95, 1260, 1.22 + 0.06 * c / 95)
    ctx.save(); cam(ctx, *cam_, 0, 0, f)
    room(ctx, c, 0.0)
    wig = math.sin(c * 0.9)
    k = kid(ctx, c, eye='happy' if c < 44 else 'shock', mouth='open', x=KIDX + 20,
            p=dict(rsh=150 + 6 * wig, rel=40, lsh=14, lel=-10, head=-4 + 3 * wig))
    pull = spring(c, 44, 6)
    d = dad(ctx, c, eye='smug' if c >= 44 else 'normal', mouth='grin' if c >= 44 else 'smile', x=1330,
            p=dict(rsh=lerp(14, 150, pull), rel=lerp(-10, -30, pull), lsh=lerp(14, 60, pull), lel=-60))
    if c >= 44:
        a = d['front']; b = d['back']
        string(ctx, a, (a[0] + 30, a[1] + 260 * (1 - 0.3 * pull)), 0, 5)
        for j in range(3):
            sparkle(ctx, a[0] + 80 * math.cos(j * 2.1 + c * 0.2), a[1] - 40 + 60 * math.sin(j * 2.1 + c * 0.2), 16, GOLD)
    ctx.restore()
    label(ctx, "1 MINUTE EARLIER:", 540, 330, 92, GOLD, -0.02, pop(c, 0, 5))
    if c < 44:
        label(ctx, "\"My tooth is WIGGLY!\"", 540, 1420, 92, WHITE, 0.03, pop(c, 4, 8))
    else:
        label2(ctx, "\"Loose tooth?\"", "\"EASY.\"", WHITE, pop(c, 46, 50), 110, col2=GOLD, y=1420)
    return cam_


# ------------------------------------------------------------------ shot 3: montage (low angle, Dutch)
def s3(ctx, f):
    c = f - 165   # 0..135
    sub = 0 if c < 45 else (1 if c < 90 else 2)
    lc = c - (0, 45, 90)[sub]
    rot = (5, -5, 6)[sub]
    cams = ((1300, 1330, 1.2), (1080, 1370, 1.3), (1150, 1370, 1.15))
    cx, cy, z = cams[sub]
    cam_ = (cx, cy, z + 0.05 * lc / 45)
    hit = (12, 30, 22)[sub]
    ctx.save(); cam(ctx, *cam_, rot, shake_at(lc, [hit], 7, 12), f, sy=H / 2 + 100)
    if sub == 0:
        slam = clamp((lc - 6) / 6)
        ang = lerp(0.82, 0.0, slam * slam)
        kp = room(ctx, c, ang, has_knob=False)
        k = kid(ctx, c, eye='closed' if lc < hit else ('shock' if lc < 30 else 'glare'), mouth='open' if lc < hit else 'flat',
                p=dict(lsh=-30, lel=-110, rsh=-20, rel=-120) if lc < hit else dict(lsh=20, lel=-10, rsh=20, rel=-10))
        mp = mouth_pt(k, 1)
        if lc < hit:
            string(ctx, mp, kp, 4, 5); knob(ctx, *kp)
        else:
            sw = 30 * math.sin((lc - hit) * 0.45) * math.exp(-(lc - hit) * 0.06)
            kb = (mp[0] + sw, mp[1] + 150)
            string(ctx, mp, kb, 0, 5); knob(ctx, *kb, 1.1)
        dad(ctx, c, eye='happy' if lc < hit else 'shock', mouth='grin' if lc < hit else 'open', x=DX0 + DW + 30,
            p=dict(rsh=lerp(110, 60, slam), rel=-30, lsh=40, lel=-30))
    elif sub == 1:
        room(ctx, c, 0.0)
        u = clamp((lc - 4) / 34)
        wraps = int(u * 5.99)
        w = lc * 0.45
        cxr, cyr = KIDX, GND + 30
        behind = math.sin(w) < 0
        carp = (cxr + 260 * math.cos(w) * (1 - 0.5 * u), cyr + 50 * math.sin(w))
        if behind and lc < 38:
            car(ctx, *carp, 1.3, 1 if math.cos(w + 1.57) > 0 else -1, lc)
        k = kid(ctx, c, eye='shock', mouth='open', p=dict(lsh=-6, lel=0, rsh=-6, rel=0, head=4 * math.sin(lc * 0.7)))
        hx_, hy_ = k['head']; R = k['R']
        for j in range(wraps):
            yy = GND - 30 - j * 46
            ellipse(ctx, KIDX, yy, 86, 16); ink(ctx, 11); ctx.stroke()
            ellipse(ctx, KIDX, yy, 86, 16); setc(ctx, STRING); ctx.set_line_width(5); ctx.stroke()
        mp = mouth_pt(k, 1)
        if lc < 38:
            string(ctx, mp, (carp[0], carp[1] - 40), 10, 5)
            if not behind:
                car(ctx, *carp, 1.3, 1 if math.cos(w + 1.57) > 0 else -1, lc)
        else:
            car(ctx, KIDX + 150, GND + 40, 1.3, -1, 0)
            for j in range(3):
                sparkle(ctx, KIDX + 130 + 60 * math.cos(j * 2 + lc * 0.3), GND - 60 + 30 * math.sin(j * 2 + lc * 0.3), 14, YEL)
        dad(ctx, c, eye='happy' if lc < 30 else 'shock', mouth='grin' if lc < 30 else 'wavy', x=1340,
            p=dict(rsh=120, rel=-40, lsh=60, lel=-40))
    else:
        room(ctx, c, 0.0, dog_on=False)
        run = clamp((lc - 8) / 26)
        dxp = lerp(1120, 1230, run) if lc >= 8 else 1120
        # dad throwing
        th = spring(lc, 2, 5)
        dad(ctx, c, eye='happy' if lc < 30 else 'shock', mouth='shout' if lc < 14 else 'open', x=800,
            p=dict(rsh=lerp(160, 40, th), rel=lerp(-40, 0, th), lsh=30, lel=-20), f_=1)
        # kid: standing, then yanked flat on his tummy and sliding
        if lc < 12:
            k = kid(ctx, c, eye='shock', mouth='open', x=960)
            mp = mouth_pt(k, 1)
        else:
            kxp = lerp(720, 800, clamp((lc - 12) / 24))
            ctx.save(); ctx.translate(kxp, GND - 70); ctx.rotate(math.radians(80))
            k = draw(ctx, 0, -186 * KK + 40, KK, 1, KID, P(eye='shock', mouth='scream', lsh=170, lel=0, rsh=165, rel=0, lhip=10, rhip=-10))
            dv = ctx.user_to_device(*mouth_pt(k, 1))
            ctx.restore()
            mp = ctx.device_to_user(*dv)
            speed_h(ctx, kxp - 60, GND - 90, 6, 260, 0.8, -1)
        # dog sprinting with the ball
        bob = 10 * abs(math.sin(lc * 0.8))
        dg = (dxp + 120, GND + 30 - bob)
        dog(ctx, dg[0], dg[1], 0.6, 1, lc * 2)
        ball = (dg[0] + 0.6 * 236, dg[1] - 0.6 * 190)
        ellipse(ctx, ball[0], ball[1], 22, 22); fl(ctx, hx('c6f03c'), 4)
        string(ctx, mp, ball, 0 if lc >= 12 else 30, 5)
        if lc >= 8:
            speed_h(ctx, dg[0] - 80, dg[1] - 60, 5, 200, 0.7, -1)
    ctx.restore()
    titles = ("#1: THE DOOR", "#2: THE TOY CAR", "#3: THE DOG")
    label(ctx, titles[sub], 540, 560, 104, WHITE, (0.03, -0.03, 0.03)[sub], pop(lc, 0, 4))
    if sub == 0:
        if hit <= lc < 26:
            label(ctx, "*SLAM!*", 540, 1420, 140, CYAN, -0.03, pop(lc, hit, hit + 3))
        elif lc >= 26:
            nope(ctx, pop(lc, 26, 29))
    elif sub == 1:
        if 4 <= lc < 34:
            label(ctx, "*VROOOM!*", 540, 1420, 120, CYAN, 0.03, pop(lc, 4, 7))
        elif lc >= 34:
            nope(ctx, pop(lc, 34, 37))
    else:
        if lc < 12:
            label(ctx, "\"FETCH!!\"", 540, 1420, 130, GOLD, -0.03, pop(lc, 1, 4))
        elif lc < 32:
            label(ctx, "*WHOOOSH!*", 540, 1420, 124, CYAN, 0.03, pop(lc, 12, 15))
        else:
            nope(ctx, pop(lc, 32, 35))
        life.react_bubble(ctx, MOM, P(eye='shock', mouth='open', head=0), lc, 16, x=230, y=820, r=120, ring=PINK)
    return cam_


# ------------------------------------------------------------------ shot 4: macro prop insert - the tooth
def s4(ctx, f):
    c = f - 300   # 0..60
    blurred_room(ctx, 1000, 1150, 2.2, c)
    ctx.save(); cam(ctx, 540, 960, 1.0 + 0.08 * c / 60, -4, shake_at(c, [30], 6, 8), f)
    # giant cartoon mouth (lips ring)
    ellipse(ctx, 540, 1000, 430, 300); fl(ctx, hx('f3c29a'), 6)                      # skin patch
    ellipse(ctx, 540, 1010, 330, 200); fl(ctx, hx('ff6f86'), 7)                      # lips
    ellipse(ctx, 540, 1020, 280, 150); setc(ctx, hx('5a1020')); ctx.fill()           # inside
    ellipse(ctx, 540, 1100, 170, 60); setc(ctx, hx('ff8aa0')); ctx.fill()            # tongue
    wob = (8 + 10 * spring(c, 30, 4)) * math.sin(c * 1.2)
    for j in range(-2, 3):
        x = 540 + j * 92
        if j == 0:
            continue
        rect_r(ctx, x - 40, 880, 80, 100, 20); fl(ctx, WHITE, 5)
    ctx.save(); ctx.translate(540, 880); ctx.rotate(math.radians(wob))
    rect_r(ctx, -40, 0, 80, 110, 20); fl(ctx, WHITE, 5)
    ctx.restore()
    # the string knot + string leaving frame
    kx = 540 + 60 * math.sin(math.radians(wob)); ky = 960
    ellipse(ctx, kx, ky, 26, 16); fl(ctx, STRING, 4)
    string(ctx, (kx + 10, ky), (1300, 700 + 20 * math.sin(c * 0.3)), 60, 9)
    for side in (-1, 1):
        ctx.move_to(540 + side * 70, 820); ctx.line_to(540 + side * 110, 790)
    ink(ctx, 6); ctx.stroke()
    ctx.restore()
    if c < 30:
        label(ctx, "*wiggle wiggle*", 540, 1420, 112, CYAN, 0.03, pop(c, 3, 7))
    else:
        label(ctx, "STILL. THERE.", 540, 1420, 140, GOLD, -0.03, pop(c, 30, 33))
    return (540, 960, 1.0)


# ------------------------------------------------------------------ shot 5: close-up PLAN D!!
def s5(ctx, f):
    c = f - 360   # 0..60
    blurred_room(ctx, 1150, 1150, 1.7, c)
    sh = spring(c, 28, 6)
    ctx.save(); cam(ctx, 540, 900, 1.15 + 0.06 * c / 60, 0, 3 + shake_at(c, [28], 10, 14), f)
    p = P(eye=blink('glare', c, 5), mouth='wavy' if c < 28 else 'shout', head=-6 * sh)
    face(ctx, DAD, p, 540, 900 - 30 * sh, 200 + 14 * sh, 0, 1)
    if c < 28:
        sweat(ctx, 760, 700, c, 1.2)
    else:
        twitch(ctx, 760, 700, c, 1.4)
    ctx.restore()
    if c < 28:
        label(ctx, "\"Fine...\"", 540, 1420, 130, WHITE, -0.03, pop(c, 2, 6))
    else:
        label(ctx, "\"PLAN D!!\"", 540, 1420, 170, RED, 0.03, pop(c, 28, 31))
    return (540, 900, 1.0)


# ------------------------------------------------------------------ shot 6: rocket -> Mom's cookie -> PING
BITE = 64


def s6(ctx, f):
    c = f - 420   # 0..120
    cam_ = (1040 + 30 * eio(pop(c, 10, 40)), 1300, 1.02 + 0.03 * c / 120)
    ctx.save(); cam(ctx, *cam_, 0, shake_at(c, [BITE], 8, 12), f)
    ang = eio(pop(c, 10, 22)) * 0.85
    room(ctx, c, ang)
    # Dad, left, holding the rocket up
    rk = spring(c, 0, 6)
    d = dad(ctx, c, eye='glare' if c < BITE else 'shock', mouth='grin' if c < BITE else ('scream' if c < BITE + 20 else 'open'),
            x=800, f_=1, p=dict(rsh=lerp(60, 160, rk), rel=-20, lsh=lerp(30, 150, rk), lel=-30, torso=-6))
    rp = ((d['front'][0] + d['back'][0]) / 2, (d['front'][1] + d['back'][1]) / 2 - 40)
    rocket(ctx, rp[0], rp[1], 0.9, 0.5)
    # kid, centre
    turn = c >= 40
    bite = c >= BITE
    kf = 1 if turn else -1
    k = kid(ctx, c, eye=('happy' if c >= 40 else 'closed') if c < BITE else ('shock' if c < BITE + 16 else 'happy'),
            mouth='open' if c < BITE else ('scream' if c < BITE + 16 else 'grin'), x=1010, f_=kf,
            p=dict(rsh=lerp(14, 120, spring(c, 50, 5)) if c < BITE + 30 else 14, rel=lerp(-10, 60, spring(c, 50, 5)) if c < BITE + 30 else -10),
            gp=c >= BITE + 16)
    mp = mouth_pt(k, kf)
    if c < BITE:
        string(ctx, mp, (rp[0] + 30, rp[1] + 40), 40, 5)
    else:
        # the string now hangs from the rocket only
        string(ctx, (rp[0] + 30, rp[1] + 40), (rp[0] + 60, rp[1] + 300), 0, 5)
    # Mom strolls in from the door with cookies
    if c >= 14:
        mw = clamp((c - 14) / 24)
        mx = lerp(1430, 1240, mw)
        walk = math.sin(c * 0.5) * (1 - clamp((c - 38) / 4))
        m = mom(ctx, c, eye='happy' if c < BITE + 20 else 'smug', mouth='smile' if c < BITE + 20 else 'grin', x=mx,
                p=dict(lhip=14 * walk, rhip=-14 * walk, rsh=lerp(70, 110, spring(c, 44, 5)), rel=lerp(-80, -40, spring(c, 44, 5))))
        hp = m['front']
        plate(ctx, hp[0] - 10, hp[1] - 6, 3 if c < 46 else 2)
    if 46 <= c < BITE:
        cookie(ctx, k['front'][0] + 4, k['front'][1] - 10, 1.0)
    elif BITE <= c < BITE + 30:
        cookie(ctx, k['front'][0] + 4, k['front'][1] - 10, 1.0)
    # the tooth pops out
    if c >= BITE:
        u = clamp((c - BITE) / 18)
        tx_ = lerp(mp[0], mp[0] + 60, u); ty_ = lerp(mp[1], mp[1] - 20, u) - 260 * math.sin(math.pi * u * 0.9)
        if c >= BITE + 18:
            tx_, ty_ = k['front'][0] if c >= BITE + 30 else mp[0] + 60, (k['front'][1] - 40) if c >= BITE + 30 else mp[1] - 20
        tooth(ctx, tx_, ty_, 1.8, c * 0.4 if u < 1 else 0, 1.0)
        if c < BITE + 8:
            rays(ctx, mp[0], mp[1], 40, 220, pop(c, BITE, BITE + 4), (1, 1, 0.8), 0.7)
        for j in range(3):
            sparkle(ctx, tx_ + 50 * math.cos(j * 2.1 + c * 0.3), ty_ + 50 * math.sin(j * 2.1 + c * 0.3), 14, YEL)
    ctx.restore()
    if c < 14:
        label(ctx, "\"3... 2...\"", 540, 1420, 130, WHITE, -0.03, pop(c, 2, 5))
    elif c < BITE:
        if c >= 30:
            label(ctx, "\"Cookie, sweetie?\"", 540, 1420, 110, PINK, 0.02, pop(c, 30, 34))
    elif c < BITE + 24:
        label(ctx, "*CRUNCH!* *PING!*", 540, 1420, 120, GOLD, -0.03, pop(c, BITE, BITE + 3))
    if c >= BITE + 24:
        card(ctx, 'p2', c, BITE + 24)
        label(ctx, "\"...a COOKIE?!\"", 540, 1420, 124, WHITE, 0.03, pop(c, BITE + 30, BITE + 34))
    return cam_


# ------------------------------------------------------------------ shot 7: IT'S OUT -> another wiggly one -> loop
def s7(ctx, f):
    c = f - 540   # 0..100 (loop at 640)
    cam_ = (1060, 1270, 1.12 - 0.08 * eio(pop(c, 60, 100)))
    ctx.save(); cam(ctx, *cam_, -3, shake_at(c, [62], 6, 8), f)
    room(ctx, c, 0.85)
    up = spring(c, 2, 6)
    k = kid(ctx, c, eye='happy' if c < 56 else 'normal', mouth='grin' if c < 56 else 'open', x=1000, f_=1, gp=c < 56,
            p=dict(rsh=lerp(14, 160, up) if c < 56 else 150, rel=-10 if c < 56 else 40, lsh=30, lel=-20))
    if c < 56:
        tooth(ctx, k['front'][0], k['front'][1] - 50, 1.7, 0, 1.0)
        for j in range(3):
            sparkle(ctx, k['front'][0] + 70 * math.cos(j * 2.1 + c * 0.25), k['front'][1] - 40 + 60 * math.sin(j * 2.1 + c * 0.25), 16, YEL)
    m = mom(ctx, c, eye='smug', mouth='grin' if (c // 6) % 2 else 'smile', x=1330,
            p=dict(rsh=120 if c < 56 else 70, rel=-110 if c < 56 else -80))
    if c < 56:
        cookie(ctx, m['front'][0], m['front'][1] - 10, 0.9)
    sp = spring(c, 62, 6)
    d = dad(ctx, c, eye='shock' if c < 62 else 'happy', mouth='wavy' if c < 62 else 'shout', x=790, f_=1,
            p=dict(rsh=lerp(20, 150, sp), rel=-30, lsh=lerp(20, 120, sp), lel=-40))
    if c >= 62:
        a = d['front']
        string(ctx, a, d['back'], 50, 5)
        for j in range(4):
            sparkle(ctx, d['head'][0] + 110 * math.cos(j * 1.6 + c * 0.2), d['head'][1] - 20 + 90 * math.sin(j * 1.6 + c * 0.2), 18, GOLD)
    else:
        rocket(ctx, d['front'][0] + 10, d['front'][1] + 10, 0.7, 2.2)
        sweat(ctx, d['head'][0] + d['R'], d['head'][1] - d['R'] * 0.4, c, 0.7)
    ctx.restore()
    if c < 28:
        label(ctx, "\"IT'S OUT!!\"", 540, 1420, 140, GOLD, -0.03, pop(c, 2, 5))
    elif c < 56:
        label(ctx, "\"You're welcome.\"", 540, 1420, 116, PINK, 0.02, pop(c, 28, 32))
    elif c < 62:
        label2(ctx, "\"Dad... THIS one's", "wiggly TOO!\"", WHITE, pop(c, 56, 59), 92, col2=CYAN, y=1420)
    else:
        label2(ctx, "\"Dad... THIS one's", "wiggly TOO!\"", WHITE, 1, 92, col2=CYAN, y=1420)
    return cam_


def s_loop(ctx, f):
    return s1(ctx, f, f - 640 + 2)


SHOTS = [(0, s1), (70, s2), (165, s3), (300, s4), (360, s5), (420, s6), (540, s7), (640, s_loop)]
CUTS = [70, 165, 210, 255, 300, 360, 420, 540, 640]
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
                              "-i", "out/loose_tooth_audio.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-profile:v", "high", "-level", "4.2",
                              "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-g", "30", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                              "-shortest", "-movflags", "+faststart", sys.argv[2]], stdin=subprocess.PIPE)
        for f in range(N):
            p.stdin.write(bytes(render1(f).get_data()))
        p.stdin.close(); p.wait()
