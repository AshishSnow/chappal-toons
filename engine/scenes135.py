"""'HIDING THE CHRISTMAS PRESENTS'. Original, general-audience comedy short, 22s (cosy parents' bedroom, December).
Shape (winner shapes this fortnight: 'Mom/Dad confident -> 3 escalating beats -> twist where the kid was one step
ahead', e.g. "Can't wake up for school... SATURDAY?" 1942, "We ONLY need milk" 1790, Grandma's house 1055):
Hook:   medium shot of the parents' bedroom (striped wallpaper with hearts, snowy window + swaying curtains, fairy lights,
        big bed with a sleeping cat, lamp, mini tree, laundry basket): Mom on a step stool pushing a present onto the
        TOP shelf of the wardrobe - the kid is ALREADY sitting up there among the presents with a candy cane, deadpan
        "...hi, Mom." Mom shocked. Caption 'HIDING THE CHRISTMAS PRESENTS:'.
Beat 1: low-angle wide '#1: UNDER THE BED' - Mom slides a present under the bed -> *CLICK* a flashlight comes on
        under there: the kid's face "FOUND IT!" -> Mom jumps.
Beat 2: Dutch medium '#2: THE LAUNDRY' "NOBODY touches the laundry." -> *POP!* the kid bursts out of the basket with
        a sock on his head "FOUND IT!"
Insert: macro prop: the present lowered into a cardboard box marked TAXES, flaps fold, *SKRRRT!* tape. '#3: THE TAXES BOX'
Close-up (the one face shot): smug Mom "No kid EVER..." "...opens the TAXES box."
Beat 3: 'CHRISTMAS EVE:' wide, the room torn apart, Mom flinging clothes "WHERE did I HIDE them?!" (Dad bubble shrugs)
Twist:  the kid strolls in, *FWOOOP!* unrolls a hand-drawn treasure map with red X's "Need a MAP?"
        PLOT TWIST: HE KNEW EVERY SPOT.
Payoff: *SNATCH!* Mom grabs the map "Thanks." -> "...now where do I hide the MAP?" -> hook loop (the wardrobe,
        the kid already up there)."""
from eng3 import *
import doodle, sys, subprocess, random, os
import numpy as np, cv2
from doodle import INK, fl, ink, draw
from scenes6 import pop, sparkle, shake_at
from scenes32 import label, rect_r, face, rays
from scenes48 import label2
from scenes58 import sweat, twitch
import scenes134 as T
import scenes13
from scenes13 import card as _card13
import life
from life import blink, spring, breathe

_F = T._F
cam = T.cam
eio = T.eio
window = T.window
fairy_lights = T.fairy_lights

RED = hx('ff3b5c'); PINK = hx('ff5fa8'); ORANGE = hx('ff8a1f'); PURPLE = hx('8a3cff'); GREEN = hx('22b45a')
BLUE = hx('1f8bff'); YEL = hx('fff27a'); GOLD = hx('ffc93c'); WHITE = (1, 1, 1); CYAN = hx('7fe3ff'); MINT = hx('3fd6a0')
KID = dict(doodle.BOY, hood=False, shades=False, shirt=hx('3fd6a0'), pants=hx('3d7bff'), shoes=hx('ff4d5e'))
DAD = dict(doodle.DAD, shirt=hx('1f8bff'), pants=hx('34477e'), shoes=hx('7a4a2c'))
MOM = dict(doodle.MOM_G, shirt=hx('ff5fa8'), pants=hx('3d5a9e'), shoes=hx('ffc93c'))
N = 660
FLOOR = 1560
GND = 1590
KK, KM = 0.95, 1.08
WX0, WX1, WTOP, SHELF = 1260, 1640, 700, 1150      # wardrobe
BASKX = 1000

CAPS = {'p1': [[("HIDING THE ", OUT)], [("CHRISTMAS PRESENTS:", RED)]],
        'p2': [[("PLOT TWIST:", RED)], [("HE KNEW ", OUT), ("EVERY SPOT.", GREEN)]]}
scenes13.CAPS = CAPS
card = _card13


# ------------------------------------------------------------------ props
def present(ctx, x, y, s=1.0, col=RED, rib=GOLD, a=0.0):
    """centre-bottom at (x, y)"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    rect_r(ctx, -60, -100, 120, 100, 10); fl(ctx, col, 4)
    ctx.rectangle(-11, -100, 22, 100); fl(ctx, rib, 3)
    rect_r(ctx, -66, -112, 132, 26, 8); fl(ctx, col, 4)
    ctx.rectangle(-11, -112, 22, 26); fl(ctx, rib, 3)
    for sd in (-1, 1):
        ctx.new_path(); ctx.move_to(0, -112); ctx.curve_to(sd * 30, -150, sd * 56, -128, sd * 6, -112); fl(ctx, rib, 3)
    ctx.restore()


def candy_cane(ctx, x, y, s=1.0, a=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    ctx.new_path(); ctx.move_to(0, 70); ctx.line_to(0, -30); ctx.arc(-22, -30, 22, 0, math.pi)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ink(ctx, 20); ctx.stroke_preserve(); setc(ctx, WHITE); ctx.set_line_width(13); ctx.stroke()
    for j in range(5):
        ctx.move_to(-7, 60 - j * 22); ctx.line_to(7, 50 - j * 22)
    setc(ctx, RED); ctx.set_line_width(6); ctx.stroke()
    ctx.restore()


def stool(ctx, x, h=110):
    rect_r(ctx, x - 90, FLOOR - h, 180, 26, 8); fl(ctx, hx('ffb35c'), 4)
    for sx in (-70, 70):
        poly(ctx, [(x + sx - 10, FLOOR - h + 20), (x + sx + 10, FLOOR - h + 20), (x + sx * 1.15 + 10, FLOOR + 30), (x + sx * 1.15 - 10, FLOOR + 30)])
        fl(ctx, hx('e08a3c'), 4)
    rect_r(ctx, x - 70, FLOOR - h / 2, 140, 16, 6); fl(ctx, hx('e08a3c'), 3)


def wallpaper(ctx):
    ctx.rectangle(-3000, -3000, 9000, 9000); setc(ctx, hx('ffe3d6')); ctx.fill()
    for k in range(-30, 60):
        ctx.rectangle(k * 90, -3000, 36, 9000)
    setc(ctx, hx('ffd2c2')); ctx.fill()
    rnd = random.Random(135)
    for k in range(70):
        x, y = rnd.uniform(-400, 2500), rnd.uniform(150, FLOOR - 60)
        ctx.new_path(); ctx.move_to(x, y + 8); ctx.curve_to(x - 16, y - 4, x - 8, y - 16, x, y - 6); ctx.curve_to(x + 8, y - 16, x + 16, y - 4, x, y + 8)
        setc(ctx, hx('ffb3c6')); ctx.fill()


def frames(ctx):
    rect_r(ctx, 230, 640, 170, 140, 6); fl(ctx, GOLD, 5)
    ctx.rectangle(250, 660, 130, 100); fl(ctx, hx('bfe8ff'), 3)
    ellipse(ctx, 315, 720, 22, 22); fl(ctx, hx('f3c29a'), 3)            # tiny family photo blobs
    ellipse(ctx, 285, 730, 14, 14); fl(ctx, hx('f3c29a'), 3)
    rect_r(ctx, 440, 690, 120, 150, 6); fl(ctx, MINT, 5)
    ctx.rectangle(458, 708, 84, 114); fl(ctx, hx('fff6e0'), 3)
    ctx.new_path(); ctx.move_to(500, 790); ctx.curve_to(470, 760, 480, 730, 500, 750); ctx.curve_to(520, 730, 530, 760, 500, 790)
    setc(ctx, RED); ctx.fill()


def cat(ctx, x, y, lf):
    ellipse(ctx, x, y, 70, 38); fl(ctx, hx('ffa64d'), 4)
    ellipse(ctx, x - 52, y - 14, 34, 30); fl(ctx, hx('ffa64d'), 4)
    for ex in (-74, -36):
        poly(ctx, [(x + ex - 12, y - 34), (x + ex, y - 60), (x + ex + 12, y - 34)]); fl(ctx, hx('ffa64d'), 3)
    for ex in (-62, -42):
        ctx.move_to(x + ex - 6, y - 14); ctx.curve_to(x + ex - 2, y - 9, x + ex + 2, y - 9, x + ex + 6, y - 14)
    ink(ctx, 3); ctx.stroke()
    sw = 0.5 * math.sin(lf * 0.12)
    ctx.new_path(); ctx.move_to(x + 64, y + 10)
    ctx.curve_to(x + 110, y + 10, x + 120 + 30 * sw, y - 30, x + 100 + 50 * sw, y - 50)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ink(ctx, 20); ctx.stroke_preserve(); setc(ctx, hx('ffa64d')); ctx.set_line_width(13); ctx.stroke()
    # zzz
    for j in range(2):
        u = ((lf * 0.02 + j * 0.5) % 1)
        ctx.save(); ctx.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(30 + 14 * u)
        ctx.move_to(x - 70 + 30 * u, y - 70 - 80 * u); setc(ctx, hx('8a7cff') + (1 - u,)); ctx.show_text('z'); ctx.restore()


def bigbed(ctx, lf, cat_on=True):
    rect_r(ctx, 110, FLOOR - 520, 80, 520, 26); fl(ctx, hx('a8683e'), 5)                 # headboard
    rect_r(ctx, 150, FLOOR - 300, 600, 170, 24); fl(ctx, WHITE, 5)                     # mattress
    rect_r(ctx, 330, FLOOR - 320, 440, 220, 30); fl(ctx, hx('ff8a5c'), 5)               # duvet
    for j in range(5):
        for i in range(2):
            ellipse(ctx, 380 + j * 80, FLOOR - 270 + i * 70, 10, 10); setc(ctx, hx('ffd0b0')); ctx.fill()
    ellipse(ctx, 240, FLOOR - 330, 80, 42); fl(ctx, hx('fff1c4'), 5)
    ellipse(ctx, 250, FLOOR - 296, 84, 40); fl(ctx, hx('bfe8ff'), 5)
    rect_r(ctx, 150, FLOOR - 140, 610, 34, 10); fl(ctx, hx('a8683e'), 4)
    # dark gap under the bed
    ctx.rectangle(170, FLOOR - 108, 570, 108); setc(ctx, hx('3a2a40')); ctx.fill()
    for lx in (170, 735):
        rect_r(ctx, lx - 16, FLOOR - 112, 32, 118, 8); fl(ctx, hx('8a5a3a'), 4)
    if cat_on:
        cat(ctx, 560, FLOOR - 340, lf)


def lamp(ctx, lf):
    x = 820
    rect_r(ctx, x - 70, FLOOR - 190, 140, 190, 12); fl(ctx, hx('8fd3ff'), 5)              # nightstand
    ctx.move_to(x - 60, FLOOR - 110); ctx.line_to(x + 60, FLOOR - 110); ink(ctx, 4); ctx.stroke()
    ellipse(ctx, x, FLOOR - 145, 10, 8); fl(ctx, GOLD, 3)
    rect_r(ctx, x - 10, FLOOR - 290, 20, 100, 6); fl(ctx, GOLD, 3)
    ellipse(ctx, x, FLOOR - 330, 110, 70); setc(ctx, (1, 0.92, 0.6, 0.25 + 0.03 * math.sin(lf * 0.3))); ctx.fill()
    poly(ctx, [(x - 46, FLOOR - 370), (x + 46, FLOOR - 370), (x + 70, FLOOR - 290), (x - 70, FLOOR - 290)]); fl(ctx, YEL, 4)


def mini_tree(ctx, x, lf):
    rect_r(ctx, x - 50, FLOOR - 80, 100, 80, 10); fl(ctx, RED, 4)
    for j, (w, y) in enumerate(((150, FLOOR - 80), (120, FLOOR - 190), (86, FLOOR - 290))):
        poly(ctx, [(x - w, y), (x, y - 160), (x + w, y)]); fl(ctx, GREEN, 4)
    for j in range(7):
        on = 0.55 + 0.45 * math.sin(lf * 0.25 + j * 1.7)
        bx = x + ((j * 53) % 160 - 80) * 0.8; by = FLOOR - 120 - j * 40
        ellipse(ctx, bx, by, 12, 12); fl(ctx, (RED, GOLD, BLUE, PINK)[j % 4], 3)
        ellipse(ctx, bx, by, 22, 22); setc(ctx, (1, 1, 0.7, 0.25 * on)); ctx.fill()
    sparkle(ctx, x, FLOOR - 460, 30, GOLD)


def basket_back(ctx, x):
    ellipse(ctx, x, FLOOR - 170, 130, 30); fl(ctx, hx('c98a52'), 5)
    ellipse(ctx, x, FLOOR - 170, 110, 20); setc(ctx, hx('6b4a3a')); ctx.fill()


def basket_front(ctx, x, full=True):
    poly(ctx, [(x - 130, FLOOR - 170), (x + 130, FLOOR - 170), (x + 110, FLOOR + 20), (x - 110, FLOOR + 20)]); fl(ctx, hx('e0a35c'), 5)
    for j in range(5):
        ctx.move_to(x - 120 + j * 2, FLOOR - 140 + j * 34); ctx.line_to(x + 120 - j * 2, FLOOR - 140 + j * 34)
    setc(ctx, hx('c98a52')); ctx.set_line_width(5); ctx.stroke()
    if full:   # clothes poking out
        for (ox, col, a) in ((-70, BLUE, -0.4), (10, PINK, 0.1), (80, MINT, 0.5)):
            ctx.save(); ctx.translate(x + ox, FLOOR - 180); ctx.rotate(a)
            rect_r(ctx, -26, -50, 52, 70, 14); fl(ctx, col, 4); ctx.restore()


def hanging_clothes(ctx, lf, n=5):
    ctx.move_to(WX0 + 30, SHELF + 60); ctx.line_to(WX1 - 30, SHELF + 60); ink(ctx, 7); ctx.stroke()
    cols = (PURPLE, GOLD, BLUE, PINK, MINT)
    for j in range(n):
        x = WX0 + 75 + j * 62 + 4 * math.sin(lf * 0.05 + j)
        ctx.move_to(x, SHELF + 60); ctx.line_to(x - 26, SHELF + 84); ctx.line_to(x + 26, SHELF + 84); ink(ctx, 4); ctx.stroke()
        rect_r(ctx, x - 30, SHELF + 80, 60, 240 - 30 * (j % 2), 12); fl(ctx, cols[j % 5], 4)


def wardrobe(ctx, lf, open_=1.0, inner=None, stuff=True, clothes=True):
    rect_r(ctx, WX0, WTOP, WX1 - WX0, FLOOR - 30 - WTOP, 10); fl(ctx, hx('c98a52'), 6)
    rect_r(ctx, WX0 - 20, WTOP - 30, WX1 - WX0 + 40, 40, 10); fl(ctx, hx('a8683e'), 5)
    for fx in (WX0 + 30, WX1 - 30):
        rect_r(ctx, fx - 16, FLOOR - 40, 32, 40, 6); fl(ctx, hx('8a5a3a'), 4)
    if open_ > 0.05:
        ctx.rectangle(WX0 + 22, WTOP + 30, WX1 - WX0 - 44, FLOOR - 82 - WTOP); fl(ctx, hx('6b4a3a'), 4)
        if clothes:
            hanging_clothes(ctx, lf)
        if inner:
            ctx.save(); ctx.rectangle(WX0 + 22, WTOP + 30, WX1 - WX0 - 44, SHELF - WTOP - 30); ctx.clip(); inner(); ctx.restore()
        if stuff:
            present(ctx, WX0 + 100, SHELF, 0.8, BLUE, WHITE)
            present(ctx, WX0 + 190, SHELF, 0.6, GREEN, RED, 0.08)
            present(ctx, WX1 - 90, SHELF, 0.7, PURPLE, GOLD, -0.05)
        rect_r(ctx, WX0 + 16, SHELF, WX1 - WX0 - 32, 22, 4); fl(ctx, hx('e0a35c'), 4)
        # doors swung out
        dw = (WX1 - WX0) / 2 * (1 - 0.7 * open_)
        for side, hxp in ((-1, WX0), (1, WX1)):
            pts = [(hxp, WTOP + 6), (hxp + side * dw, WTOP - 30 * open_), (hxp + side * dw, FLOOR - 30 + 30 * open_), (hxp, FLOOR - 36)]
            poly(ctx, pts); fl(ctx, hx('e0a35c'), 5)
            ellipse(ctx, hxp + side * dw * 0.8, (WTOP + FLOOR) / 2, 10, 14); fl(ctx, GOLD, 3)
    else:
        mx = (WX0 + WX1) / 2
        for x0 in (WX0 + 18, mx + 4):
            rect_r(ctx, x0, WTOP + 24, (WX1 - WX0) / 2 - 22, FLOOR - 84 - WTOP, 8); fl(ctx, hx('e0a35c'), 4)
        for kx in (mx - 20, mx + 20):
            ellipse(ctx, kx, (WTOP + FLOOR) / 2, 10, 14); fl(ctx, GOLD, 3)
    # wreath on top
    ellipse(ctx, (WX0 + WX1) / 2, WTOP - 70, 48, 48); ctx.set_line_width(22); setc(ctx, GREEN); ctx.stroke()
    for j in range(5):
        a = j * 1.26 + 0.3
        ellipse(ctx, (WX0 + WX1) / 2 + 48 * math.cos(a), WTOP - 70 + 48 * math.sin(a), 7, 7); setc(ctx, RED); ctx.fill()


def room(ctx, lf, wd_open=0.0, inner=None, stuff=True, clothes=True, basket=True, cat_on=True, mess=False):
    wallpaper(ctx)
    ctx.rectangle(-3000, FLOOR - 26, 9000, 26); fl(ctx, WHITE, 4)
    ctx.rectangle(-3000, FLOOR, 9000, 3000); setc(ctx, hx('c98f6a')); ctx.fill()
    ctx.move_to(-3000, FLOOR); ctx.line_to(6000, FLOOR); ink(ctx, 6); ctx.stroke()
    for k in range(-30, 60):
        ctx.move_to(k * 120, FLOOR); ctx.line_to(k * 120 - 260, FLOOR + 900)
    setc(ctx, hx('b57d58')); ctx.set_line_width(4); ctx.stroke()
    life.light_shaft(ctx, [(780, FLOOR + 10), (1120, FLOOR + 10), (1380, FLOOR + 330), (900, FLOOR + 330)], 0.2)
    fairy_lights(ctx, lf)
    frames(ctx)
    window(ctx, lf)
    ellipse(ctx, 980, FLOOR + 130, 420, 70); fl(ctx, hx('8a7cff'), 5)                   # rug
    ellipse(ctx, 980, FLOOR + 130, 330, 46); setc(ctx, hx('c9c0ff')); ctx.fill()
    bigbed(ctx, lf, cat_on)
    lamp(ctx, lf)
    wardrobe(ctx, lf, wd_open, inner, stuff, clothes)
    mini_tree(ctx, 1840, lf)
    if basket:
        basket_back(ctx, BASKX); basket_front(ctx, BASKX)
    if mess:
        rnd = random.Random(7)
        for j in range(16):
            x = rnd.uniform(250, 1800); y = FLOOR + rnd.uniform(20, 200)
            ctx.save(); ctx.translate(x, y); ctx.rotate(rnd.uniform(-1, 1))
            rect_r(ctx, -40, -18, 80, 36, 12); fl(ctx, (PURPLE, GOLD, BLUE, PINK, MINT, RED)[j % 6], 3); ctx.restore()


def fg_props(c):
    rect_r(c, 560, 1880, 220, 700, 40); c.set_source_rgba(0.55, 0.45, 0.95, 1); c.fill()          # armchair edge
    rect_r(c, 1520, 1980, 160, 300, 24); c.set_source_rgba(0.98, 0.62, 0.25, 1); c.fill()          # plant
    for a in (-0.8, -0.3, 0.2, 0.7):
        ellipse(c, 1600 + 120 * math.sin(a), 1920 - 90 * math.cos(a), 44, 110, a); c.set_source_rgba(0.16, 0.65, 0.33, 1); c.fill()


def blurred_room(ctx, cx, cy, z, lf):
    tmp = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    t = cairo.Context(tmp); cam(t, cx, cy, z, 0, 0, lf); room(t, lf, 1.0)
    tmp.flush()
    a = np.ndarray((H, tmp.get_stride() // 4, 4), np.uint8, tmp.get_data())
    a[...] = cv2.GaussianBlur(a, (0, 0), 14); tmp.mark_dirty()
    ctx.set_source_surface(tmp, 0, 0); ctx.paint()


# ------------------------------------------------------------------ people
def stand(ctx, ch, x, k, p, f_=1, g=GND):
    p = dict(p); p['head'] = p.get('head', 0) + 1.5 * math.sin(_F[0] * 0.11 + x * 0.013)
    return draw(ctx, x, g - 186 * k, k, f_, ch, p)


def kid(ctx, lf, eye='normal', mouth='smile', p=None, x=900, f_=1, g=GND, k=KK):
    br = breathe(lf, 3)
    q = dict(eye=blink(eye, lf, 2), mouth=mouth, torso=br['torso'], head=br['head'], lsh=14, lel=-10, rsh=14, rel=-10)
    q.update(p or {})
    return stand(ctx, KID, x, k, P(**q), f_, g)


def mom(ctx, lf, eye='happy', mouth='smile', p=None, x=1200, f_=-1, g=GND):
    br = breathe(lf, 4)
    q = dict(eye=blink(eye, lf, 4), mouth=mouth, torso=br['torso'], head=br['head'] - 2, lsh=14, lel=-10, rsh=14, rel=-10)
    q.update(p or {})
    return stand(ctx, MOM, x, KM, P(**q), f_, g)


def flashlight(ctx, x, y, on=1.0, a=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a)
    if on > 0:
        poly(ctx, [(30, -10), (420, -110), (420, 110), (30, 10)]); setc(ctx, (1, 0.97, 0.6, 0.45 * on)); ctx.fill()
    rect_r(ctx, -30, -12, 60, 24, 6); fl(ctx, BLUE, 3)
    rect_r(ctx, 24, -18, 16, 36, 4); fl(ctx, GOLD, 3)
    ctx.restore()


# ------------------------------------------------------------------ shot 1: hook
HOOKCAM = (1290, 1220, 1.08)


def hook_scene(ctx, lf, kid_eye='smug', kid_mouth='flat'):
    def inner():
        kd = kid(ctx, lf, eye=kid_eye, mouth=kid_mouth, x=1480, f_=-1, g=SHELF + 20, k=0.8,
                 p=dict(rsh=150 + 18 * math.sin(lf * 0.5), rel=10, lsh=60, lel=-90))
        candy_cane(ctx, kd['back'][0] + 6, kd['back'][1] - 10, 0.9, 0.2)
        present(ctx, 1400, SHELF, 0.75, RED, GOLD, -0.05)
        present(ctx, 1560, SHELF, 0.6, GOLD, RED, 0.1)
    room(ctx, lf, 1.0, inner, stuff=False)
    present(ctx, WX0 + 70, SHELF, 0.8, BLUE, WHITE)
    stool(ctx, 1150)
    jump = 30 * math.exp(-lf * 0.15) * abs(math.sin(lf * 0.5))
    d = mom(ctx, lf, eye='shock', mouth='scream' if (lf // 14) % 2 == 0 else 'open', x=1150, f_=1, g=GND - 110 - jump,
            p=dict(rsh=150, rel=-10, lsh=170, lel=-20, torso=-4, head=6))
    present(ctx, d['front'][0] + 10, d['front'][1] + 50, 0.85, PINK, MINT, 0.15)
    sweat(ctx, d['head'][0] - d['R'] * 1.05, d['head'][1] - d['R'] * 0.3, lf, 0.7)


def s1(ctx, f, lf=None):
    lf = f if lf is None else lf
    z = HOOKCAM[2] + 0.05 * eio(pop(lf, 0, 75))
    cam_ = (HOOKCAM[0], HOOKCAM[1], z)
    ctx.save(); cam(ctx, *cam_, 0, shake_at(lf, [0], 6, 8), f)
    hook_scene(ctx, lf)
    ctx.restore()
    card(ctx, 'p1', f, -6 if lf == f else f - lf - 6)
    t = 1 if lf == f else pop(lf, 0, 3)
    label(ctx, "\"...hi, Mom.\"", 540, 1440, 130, WHITE, -0.03, t)
    return cam_


# ------------------------------------------------------------------ shot 2: #1 under the bed (low angle wide)
def s2(ctx, f):
    c = f - 75   # 0..90
    cam_ = (560, 1330, 1.22 + 0.05 * c / 90)
    ctx.save(); cam(ctx, *cam_, 4, shake_at(c, [36], 8, 12), f, sy=H / 2 + 100)
    room(ctx, c, 0.0)
    slide = eio(clamp((c - 4) / 24))
    # the kid under the bed (clipped to the gap)
    if c >= 34:
        ctx.save(); ctx.rectangle(170, FLOOR - 108, 570, 108); ctx.clip()
        lit = spring(c, 34, 4)
        ellipse(ctx, 420, FLOOR - 50, 200, 90); setc(ctx, (1, 0.95, 0.6, 0.35 * lit)); ctx.fill()
        face(ctx, KID, P(eye=blink('happy', c, 3), mouth='grin', head=-6), 400, FLOOR - 30, 78, 0, 1)
        ctx.restore()
        flashlight(ctx, 470, FLOOR - 40, lit, -0.08)
    present(ctx, lerp(820, 560, slide), FLOOR + 4, 0.7, PINK, MINT)
    jump = spring(c, 36, 7)
    d = mom(ctx, c, eye='happy' if c < 34 else 'shock', mouth='smile' if c < 34 else 'scream', x=900, f_=-1,
            g=GND - 90 * jump * (1 if c < 52 else max(0, 1 - (c - 52) / 8)),
            p=dict(torso=lerp(24, -6, jump) if c >= 34 else 24, rsh=lerp(40, 160, jump), rel=-20, lsh=lerp(30, 150, jump), lel=-30,
                   rhip=lerp(-30, 20, jump) if c < 34 else 20, rkn=lerp(-40, -60, jump)))
    if c >= 40:
        sweat(ctx, d['head'][0] + d['R'] * 0.9, d['head'][1] - d['R'] * 0.5, c, 0.6)
    ctx.restore()
    label(ctx, "#1: UNDER THE BED", 540, 560, 100, WHITE, 0.03, pop(c, 0, 4))
    if c < 34:
        label(ctx, "*slide...*", 540, 1440, 110, CYAN, -0.02, pop(c, 4, 8))
    else:
        label(ctx, "\"FOUND IT!\"", 540, 1440, 150, GOLD, -0.03, pop(c, 36, 39))
    return cam_


# ------------------------------------------------------------------ shot 3: #2 the laundry (Dutch medium)
POPF = 46


def s3(ctx, f):
    c = f - 165   # 0..85
    cam_ = (1060, 1310, 1.3 + 0.05 * c / 85)
    ctx.save(); cam(ctx, *cam_, -5, shake_at(c, [POPF], 8, 14), f, sy=H / 2 + 60)
    room(ctx, c, 0.0, basket=False)
    basket_back(ctx, BASKX)
    up = spring(c, POPF, 6)
    if c >= POPF - 2:
        ctx.save(); ctx.rectangle(-3000, -3000, 9000, 3000 + FLOOR); ctx.clip()
        kd = kid(ctx, c, eye='happy', mouth='grin', x=BASKX, f_=1, g=lerp(GND + 420, GND - 40, up),
                 p=dict(rsh=lerp(14, 165, up), rel=10, lsh=lerp(14, 160, up), lel=-10))
        ctx.restore()
        # sock on his head
        hxp, hyp = kd['head']; R = kd['R']
        ctx.save(); ctx.translate(hxp + 10, hyp - R * 0.95); ctx.rotate(0.3)
        rect_r(ctx, -60, -26, 120, 44, 20); fl(ctx, hx('ff4d5e'), 4)
        ctx.rectangle(-60, -26, 26, 44); setc(ctx, WHITE); ctx.fill()
        rect_r(ctx, 40, -26, 40, 70, 18); fl(ctx, hx('ff4d5e'), 4)
        ctx.restore()
    # present drops in
    if c < 20:
        u = clamp(c / 12)
        present(ctx, BASKX + 20, lerp(1250, FLOOR - 150, u * u), 0.7, GOLD, RED, 0.3 * u)
    basket_front(ctx, BASKX, full=True)
    if c >= POPF:
        for j in range(5):   # clothes flying out
            u = clamp((c - POPF) / 26)
            a = -1.2 + j * 0.6
            ctx.save(); ctx.translate(BASKX + 380 * u * math.sin(a), FLOOR - 200 - 520 * u * math.cos(a) * 0.7 + 600 * u * u); ctx.rotate(c * 0.2 + j)
            rect_r(ctx, -30, -16, 60, 32, 10); fl(ctx, (BLUE, PINK, MINT, PURPLE, GOLD)[j], 3); ctx.restore()
    pat = c < POPF and 14 <= c
    d = mom(ctx, c, eye=('smug' if c < POPF else ('shock' if c < POPF + 20 else 'glare')),
            mouth=('grin' if c < POPF else ('scream' if c < POPF + 20 else 'flat')), x=1300, f_=-1,
            p=dict(rsh=lerp(90, 160, spring(c, POPF, 5)) if c >= POPF else (70 + 20 * math.sin(c * 0.8) if pat else 80),
                   rel=-40, lsh=lerp(30, 140, spring(c, POPF, 5)), lel=-30, torso=10 if c < POPF else -8))
    if c >= POPF + 20:
        twitch(ctx, d['head'][0] + d['R'] * 0.9, d['head'][1] - d['R'] * 0.6, c, 1.0)
    ctx.restore()
    label(ctx, "#2: THE LAUNDRY", 540, 560, 104, WHITE, -0.03, pop(c, 0, 4))
    if c < POPF:
        label2(ctx, "\"NOBODY touches", "the LAUNDRY.\"", WHITE, pop(c, 10, 14), 96, col2=PINK, y=1420)
    else:
        label(ctx, "*POP!* \"FOUND IT!\"", 540, 1440, 124, GOLD, 0.03, pop(c, POPF, POPF + 3))
    return cam_


# ------------------------------------------------------------------ shot 4: macro insert - the TAXES box
def s4(ctx, f):
    c = f - 250   # 0..60
    blurred_room(ctx, 1000, 1200, 2.0, c)
    ctx.save(); cam(ctx, 540, 1000, 1.0 + 0.06 * c / 60, 3, shake_at(c, [34], 6, 8), f)
    bx0, bx1, by0, by1 = 200, 880, 900, 1300
    # back flaps
    fold = eio(clamp((c - 20) / 10))
    poly(ctx, [(bx0 + 20, by0), (bx1 - 20, by0), (bx1 - 60, by0 - 120 * (1 - fold)), (bx0 + 60, by0 - 120 * (1 - fold))]); fl(ctx, hx('c98a52'), 5)
    ctx.rectangle(bx0 + 10, by0 - 6, bx1 - bx0 - 20, 40); setc(ctx, hx('6b4a3a')); ctx.fill()
    # present + Mom's arm coming down
    u = eio(clamp(c / 16))
    py = lerp(560, by0 + 120, u)
    if c < 22:
        present(ctx, 540, py, 1.6, PINK, MINT)
        ctx.save(); ctx.new_path(); ctx.move_to(700, -200); ctx.curve_to(760, py - 400, 700, py - 260, 640, py - 140)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND); ink(ctx, 74); ctx.stroke_preserve(); setc(ctx, PINK); ctx.set_line_width(64); ctx.stroke()
        ellipse(ctx, 640, py - 140, 42, 36); fl(ctx, hx('e9b08c'), 4); ctx.restore()
    # box front
    rect_r(ctx, bx0, by0 + 20, bx1 - bx0, by1 - by0 - 20, 10); fl(ctx, hx('e0a35c'), 6)
    ctx.save(); ctx.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(150)
    ext = ctx.text_extents("TAXES"); ctx.translate(540, 1190); ctx.rotate(-0.04)
    ctx.move_to(-ext.x_advance / 2, 0); ctx.text_path("TAXES"); setc(ctx, hx('2a1a20')); ctx.fill()
    ctx.restore()
    for j in range(3):
        ctx.rectangle(bx0 + 40 + j * 22, by1 - 70, 14, 40)
    setc(ctx, hx('c98a52')); ctx.fill()
    # front flaps fold down
    if fold > 0:
        poly(ctx, [(bx0, by0 + 20), (bx1, by0 + 20), (bx1 - 20, by0 + 20 - 30 * fold), (bx0 + 20, by0 + 20 - 30 * fold)]); fl(ctx, hx('d99a55'), 5)
    else:
        poly(ctx, [(bx0, by0 + 20), (bx1, by0 + 20), (bx1 + 40, by0 + 140), (bx0 - 40, by0 + 140)]); fl(ctx, hx('d99a55'), 5)
    # tape *SKRRRT*
    tp = eio(clamp((c - 32) / 8))
    if tp > 0:
        ctx.rectangle(bx0 - 10, by0 - 6, (bx1 - bx0 + 20) * tp, 44); fl(ctx, (0.85, 0.75, 0.55), 3)
    if c >= 42:
        for j in range(3):
            sparkle(ctx, 540 + 300 * math.cos(j * 2.1 + c * 0.2), 860 + 60 * math.sin(j * 2.1 + c * 0.2), 22, GOLD)
    ctx.restore()
    label(ctx, "#3: THE \"TAXES\" BOX", 540, 560, 100, WHITE, 0.03, pop(c, 0, 4))
    if c >= 32:
        label(ctx, "*SKRRRT!*", 540, 1460, 130, CYAN, -0.03, pop(c, 32, 35))
    return (540, 1000, 1.0)


# ------------------------------------------------------------------ shot 5: close-up smug Mom
def s5(ctx, f):
    c = f - 310   # 0..60
    blurred_room(ctx, 1200, 1150, 1.7, c)
    sh = spring(c, 28, 6)
    ctx.save(); cam(ctx, 540, 900, 1.12 + 0.06 * c / 60, 0, 2, f)
    p = P(eye=blink('smug', c, 5), mouth='grin' if c < 28 else 'smile', head=-5 + 8 * sh)
    face(ctx, MOM, p, 540, 900 - 20 * sh, 200, 0, -1)
    for j in range(4):
        sparkle(ctx, 540 + 300 * math.cos(j * 1.6 + c * 0.15), 860 + 220 * math.sin(j * 1.6 + c * 0.15), 20, GOLD)
    ctx.restore()
    if c < 28:
        label(ctx, "\"No kid EVER...\"", 540, 1440, 120, WHITE, -0.03, pop(c, 2, 6))
    else:
        label2(ctx, "\"...opens the", "TAXES box.\"", WHITE, pop(c, 28, 31), 120, col2=GOLD, y=1420)
    return (540, 900, 1.0)


# ------------------------------------------------------------------ shot 6: CHRISTMAS EVE - where did I hide them?!
def s6(ctx, f):
    c = f - 370   # 0..100
    cam_ = (1150 - 30 * c / 100, 1240, 0.95)
    ctx.save(); cam(ctx, *cam_, 0, 2 + shake_at(c, [20], 6, 8), f)
    room(ctx, c, 1.0, stuff=False, clothes=False, mess=True, cat_on=False)
    basket_back(ctx, BASKX)
    # flying clothes from her hands
    for j in range(8):
        u = ((c + j * 6) % 24) / 24
        a = -1.4 + (j * 0.83) % 2.8
        x = 1100 + 520 * u * math.sin(a); y = 1050 - 500 * u * math.cos(a) * 0.8 + 700 * u * u
        ctx.save(); ctx.translate(x, y); ctx.rotate(c * 0.25 + j)
        rect_r(ctx, -36, -20, 72, 40, 12); fl(ctx, (BLUE, PINK, MINT, PURPLE, GOLD, RED)[j % 6], 3); ctx.restore()
    fl_ = (c // 7) % 2
    d = mom(ctx, c, eye='shock' if c < 50 else 'glare', mouth='shout' if (c // 10) % 2 == 0 else 'scream', x=1100, f_=-1 if (c // 20) % 2 else 1,
            p=dict(rsh=60 + 100 * fl_, rel=-40, lsh=160 - 100 * fl_, lel=-30, torso=6 * math.sin(c * 0.6)))
    sweat(ctx, d['head'][0] + d['R'] * 0.95, d['head'][1] - d['R'] * 0.5, c, 0.7)
    sweat(ctx, d['head'][0] - d['R'] * 1.0, d['head'][1] - d['R'] * 0.2, c + 30, 0.6)
    ctx.restore()
    # the cat on the bed? gone. Dad bubble shrug
    life.react_bubble(ctx, DAD, P(eye='shock', mouth='wavy', head=0), c, 46, x=830, y=740, r=105, ring=BLUE)
    label(ctx, "CHRISTMAS EVE:", 540, 330, 96, GOLD, -0.02, pop(c, 0, 5))
    label2(ctx, "\"WHERE did I", "HIDE them?!\"", WHITE, pop(c, 8, 12), 116, col2=RED, y=1420)
    return cam_


# ------------------------------------------------------------------ shot 7: the kid's treasure map (twist)
UNROLL = 26


def map_paper(ctx, x, y, L, s=1.0):
    """hanging map, top edge centred at (x, y), unrolled length L (0..1)"""
    w = 300 * s; h = 420 * s * L
    if L > 0.02:
        ctx.save()
        rect_r(ctx, x - w / 2, y, w, h, 8); fl(ctx, hx('fff1c4'), 5)
        ctx.rectangle(x - w / 2, y, w, h); ctx.clip()
        # little floor plan
        ctx.rectangle(x - w / 2 + 24, y + 30 * s, w - 48, 340 * s); ink(ctx, 5); ctx.stroke()
        ctx.move_to(x, y + 30 * s); ctx.line_to(x, y + 370 * s); ctx.move_to(x - w / 2 + 24, y + 200 * s); ctx.line_to(x + w / 2 - 24, y + 200 * s)
        ink(ctx, 4); ctx.stroke()
        ctx.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
        spots = ((-0.25, 0.22, "BED"), (0.25, 0.22, "CLOSET"), (-0.25, 0.62, "SOCKS"), (0.25, 0.62, "TAXES"))
        for (ox, oy, t) in spots:
            cx_, cy_ = x + ox * w, y + (oy * 420 + 30) * s
            for sd in (-1, 1):
                ctx.move_to(cx_ - 22 * s, cy_ - 22 * s * sd); ctx.line_to(cx_ + 22 * s, cy_ + 22 * s * sd)
            setc(ctx, RED); ctx.set_line_width(9 * s); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
            ctx.set_font_size(26 * s); ext = ctx.text_extents(t)
            ctx.move_to(cx_ - ext.x_advance / 2, cy_ + 54 * s); setc(ctx, hx('2a1a20')); ctx.show_text(t)
        # dotted path
        ctx.set_dash([10, 12]); ctx.move_to(x - 0.25 * w, y + 122 * s); ctx.curve_to(x, y + 60 * s, x + 0.1 * w, y + 300 * s, x + 0.25 * w, y + 290 * s)
        setc(ctx, BLUE); ctx.set_line_width(5); ctx.stroke(); ctx.set_dash([])
        ctx.restore()
    # rolled tube at the bottom
    ctx.save(); rect_r(ctx, x - w / 2 - 16, y + h - 20 * s, w + 32, 40 * s, 18 * s); fl(ctx, hx('ffe39a'), 4); ctx.restore()
    rect_r(ctx, x - w / 2 - 16, y - 20 * s, w + 32, 40 * s, 18 * s); fl(ctx, hx('ffe39a'), 4)


def s7(ctx, f):
    c = f - 470   # 0..100
    cam_ = (1000, 1250, 1.12 + 0.05 * eio(pop(c, UNROLL, UNROLL + 30)))
    ctx.save(); cam(ctx, *cam_, 0, shake_at(c, [UNROLL], 6, 10), f)
    room(ctx, c, 1.0, stuff=False, clothes=False, mess=True, cat_on=False)
    walk = clamp(c / 22)
    kx = lerp(560, 740, walk)
    wk = math.sin(c * 0.6) * (1 - walk ** 4)
    raise_ = spring(c, UNROLL - 4, 6)
    kd = kid(ctx, c, eye='smug' if c < 60 else 'happy', mouth='grin' if c < 60 else 'smile', x=kx, f_=1,
             p=dict(lhip=16 * wk, rhip=-16 * wk, rsh=lerp(60, 150, raise_), rel=lerp(-60, 10, raise_), lsh=lerp(40, 140, raise_), lel=-10))
    L = eio(clamp((c - UNROLL) / 10))
    mx_ = kd['front'][0] + 170
    map_paper(ctx, mx_, kd['front'][1] - 40, L, 1.0)
    mm = mom(ctx, c, eye='shock' if c < 64 else 'flat' if False else ('shock' if c < 64 else 'glare'),
             mouth='open' if c < 64 else 'flat', x=1270, f_=-1,
             p=dict(rsh=lerp(160, 30, spring(c, 10, 6)), rel=-30, lsh=lerp(150, 20, spring(c, 10, 6)), lel=-20))
    if c >= 64:
        twitch(ctx, mm['head'][0] - mm['R'] * 0.9, mm['head'][1] - mm['R'] * 0.6, c, 1.0)
    ctx.restore()
    if c < UNROLL:
        label(ctx, "*tap tap*", 540, 1440, 104, CYAN, 0.02, pop(c, 4, 8))
    elif c < 58:
        label(ctx, "\"Need a MAP?\"", 540, 1440, 140, GOLD, -0.03, pop(c, UNROLL + 2, UNROLL + 5))
    else:
        card(ctx, 'p2', c, 58)
        label(ctx, "\"...ALL of them?!\"", 540, 1440, 120, WHITE, 0.03, pop(c, 66, 70))
    return cam_


# ------------------------------------------------------------------ shot 8: SNATCH -> where do I hide the MAP -> loop
def s8(ctx, f):
    c = f - 570   # 0..70
    cam_ = (1060, 1250, 1.16 - 0.06 * eio(pop(c, 30, 70)))
    ctx.save(); cam(ctx, *cam_, 3, shake_at(c, [4], 6, 10), f)
    room(ctx, c, 1.0, stuff=False, clothes=False, mess=True, cat_on=False)
    kd = kid(ctx, c, eye='shock' if c < 20 else 'smug', mouth='open' if c < 20 else 'grin', x=860, f_=1,
             p=dict(rsh=lerp(150, 30, spring(c, 4, 5)), rel=-40, lsh=lerp(140, 30, spring(c, 4, 5)), lel=-40))
    sn = spring(c, 3, 5)
    look = 1 if (c // 12) % 2 == 0 or c < 30 else -1
    mm = mom(ctx, c, eye='glare' if c < 30 else 'smug', mouth='flat' if c < 30 else 'grin', x=lerp(1290, 1160, sn), f_=-1 if c < 30 else look,
             p=dict(rsh=lerp(30, 110, sn), rel=-110, lsh=lerp(20, 100, sn), lel=-110, head=4 * math.sin(c * 0.4)))
    # the rolled-up map hugged by Mom
    cx_ = (mm['front'][0] + mm['back'][0]) / 2; cy_ = (mm['front'][1] + mm['back'][1]) / 2
    ctx.save(); ctx.translate(cx_, cy_ - 10); ctx.rotate(0.9)
    rect_r(ctx, -26, -120, 52, 240, 22); fl(ctx, hx('ffe39a'), 4)
    ctx.move_to(-26, -60); ctx.line_to(26, -60); ctx.move_to(-26, 60); ctx.line_to(26, 60); setc(ctx, RED); ctx.set_line_width(6); ctx.stroke()
    ctx.restore()
    if c < 10:
        speed = 1 - c / 10
        for j in range(4):
            ctx.move_to(cx_ + 40, cy_ - 60 + j * 40); ctx.line_to(cx_ + 40 + 200 * speed, cy_ - 60 + j * 40)
        setc(ctx, (1, 1, 1, 0.8)); ctx.set_line_width(7); ctx.stroke()
    ctx.restore()
    if c < 24:
        label(ctx, "*SNATCH!* \"Thanks.\"", 540, 1440, 116, GOLD, -0.03, pop(c, 3, 6))
    else:
        label2(ctx, "\"...now where do", "I hide the MAP?\"", WHITE, pop(c, 24, 28), 100, col2=CYAN, y=1420)
    return cam_


def s_loop(ctx, f):
    return s1(ctx, f, f - 640 + 2)


SHOTS = [(0, s1), (75, s2), (165, s3), (250, s4), (310, s5), (370, s6), (470, s7), (570, s8), (640, s_loop)]
CUTS = [75, 165, 250, 310, 370, 470, 570, 640]
FG = (s1, s3, s6, s7, s8, s_loop)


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
                              "-i", "out/hiding_presents_audio.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-profile:v", "high", "-level", "4.2",
                              "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-g", "30", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                              "-shortest", "-movflags", "+faststart", sys.argv[2]], stdin=subprocess.PIPE)
        for f in range(N):
            p.stdin.write(bytes(render1(f).get_data()))
        p.stdin.close(); p.wait()
