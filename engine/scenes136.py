"""'PUTTING A SWEATER ON THE DOG'. Original, general-audience comedy short, 22s (cosy Christmas-card photo living room).
Shape (winner in the 02:00/06:00/10:00 UTC slots - neighbor's lights / leaf pile / frozen turkey / frozen car):
Dad's confident 'EASY.' -> 3 escalating fails -> twist reversal (here: the dog wanted DAD's sweater all along).
Hook:   living-room medium shot (mint striped wallpaper, snowy window, fireplace + stockings, tree, armchair, tripod
        camera, present pile, dog bed): Dad lunging, the TINY green dog sweater stuck on his OWN head (sleeves flopping
        like ears), the dog hopping away with a smug tongue. "HOLD. STILL." + caption 'PUTTING A SWEATER ON THE DOG:'.
Beat 0: '5 MINUTES EARLIER:' wide: Mom at the tripod "Christmas card PHOTO!" -> Dad holds up the tiny sweater, smug
        "Dog sweater?" "EASY."
Beat 1: low-angle Dutch montage: #1 THE TREAT *CHOMP!* treat gone, dog zooms off. NOPE!
        #2 THE DIVE: Dad dives, dog hops over him, Dad crashes into the presents *CRASH!* NOPE!
        #3 "GOT HIM!" sweater on -> *SHAKE SHAKE SHAKE!* it flies off onto Dad's head. NOPE! (Mom bubble laughs)
Insert: macro: Dad's hands stretch the tiny neck hole *streeetch...* tag 'XXS' "ONE. MORE. TRY."
Close-up (the one face shot): sweaty Dad "Fine..." -> "YOU WIN!!" (shout mouth)
Twist:  wide: Dad whips off his own red sweater *FWIP!* "Phew... SO hot." -> the dog's ears go up, he trots over,
        wriggles INTO Dad's big sweater *wriggle wriggle* -> pops out proud, sleeves dragging. PLOT TWIST: HE WANTED
        DAD'S. -> Mom (bubble) "SAY CHEESE!" *FLASH!*
Payoff: the Christmas card: the dog beaming in Dad's huge sweater, Dad in his undershirt behind, deadpan.
        -> Dad looks at the tiny sweater "...fine." pulls it onto his own head "HOLD. STILL." -> hook loop."""
from eng3 import *
import doodle, sys, subprocess, random, os
import numpy as np, cv2
from doodle import INK, fl, ink, draw
from scenes6 import pop, sparkle, shake_at
from scenes32 import label, rect_r, face, rays
from scenes48 import label2
from scenes58 import sweat, twitch
from scenes65 import dog
import scenes132 as S132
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
SWG = hx('2fbf6a')          # the tiny dog sweater (green)
SWR = hx('e8364f')          # Dad's big Christmas sweater (red)
KID = dict(doodle.BOY, hood=False, shades=False)
DAD_S = dict(doodle.DAD, shirt=SWR, pants=hx('34477e'), shoes=hx('7a4a2c'), sleeve=1.0)
DAD_T = dict(doodle.DAD, shirt=hx('fbfbf6'), pants=hx('34477e'), shoes=hx('7a4a2c'), sleeve=0.45)
MOM = dict(doodle.MOM_G, shirt=hx('ff5fa8'), pants=hx('3d5a9e'), shoes=hx('ffc93c'))
N = 660
FLOORY = S132.FLOORY      # 1470
GND = S132.GND            # 1600
KD, KM = 1.12, 1.08
DS = 0.72                 # dog scale

CAPS = {'p1': [[("PUTTING A SWEATER", OUT)], [("ON THE ", OUT), ("DOG:", GREEN)]],
        'p2': [[("PLOT TWIST:", RED)], [("HE WANTED ", OUT), ("DAD'S.", RED)]]}
scenes13.CAPS = CAPS
card = _card13


# ------------------------------------------------------------------ props
def knit(ctx, x0, x1, y, col=WHITE, amp=10, n=8, w=6):
    ctx.new_path(); ctx.move_to(x0, y)
    for j in range(n):
        ctx.line_to(x0 + (x1 - x0) * (j + 0.5) / n, y - amp); ctx.line_to(x0 + (x1 - x0) * (j + 1) / n, y)
    setc(ctx, col); ctx.set_line_width(w); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke()


def sweater_prop(ctx, x, y, s=1.0, a=0.0, col=SWG, flop=0.0, tag=False):
    """little flat knitted sweater, centre (x, y)"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    for sd in (-1, 1):
        ctx.save(); ctx.translate(sd * 62, -34); ctx.rotate(sd * (0.9 + 0.25 * flop))
        rect_r(ctx, -20, 0, 40, 74, 16); fl(ctx, col, 4)
        rect_r(ctx, -20, 58, 40, 16, 6); fl(ctx, WHITE, 3)
        ctx.restore()
    rect_r(ctx, -66, -52, 132, 112, 30); fl(ctx, col, 5)
    knit(ctx, -56, 56, -6, WHITE, 10, 7, 6)
    knit(ctx, -56, 56, 22, RED, 8, 7, 5)
    sparkle(ctx, 0, 40, 12, WHITE)
    rect_r(ctx, -66, 46, 132, 16, 6); fl(ctx, WHITE, 3)
    ellipse(ctx, 0, -52, 30, 11); fl(ctx, WHITE, 4)
    if tag:
        rect_r(ctx, 26, -60, 34, 24, 4); fl(ctx, WHITE, 3)
    ctx.restore()


def head_sweater(ctx, d, lf, f_=1):
    """the tiny sweater stuck on someone's head, sleeves hanging like floppy ears"""
    hx_, hy_ = d['head']; R = d['R']
    for sd in (-1, 1):
        ctx.save(); ctx.translate(hx_ + sd * R * 1.0, hy_ - R * 0.3); ctx.rotate(sd * (0.12 + 0.12 * math.sin(lf * 0.5 + sd)))
        rect_r(ctx, -R * 0.17, 0, R * 0.34, R * 0.72, R * 0.14); fl(ctx, SWG, 4)
        rect_r(ctx, -R * 0.17, R * 0.6, R * 0.34, R * 0.14, 6); fl(ctx, WHITE, 3)
        ctx.restore()
    ctx.new_path(); ctx.move_to(hx_ - R * 0.95, hy_ - R * 0.1)
    ctx.curve_to(hx_ - R * 1.05, hy_ - R * 1.25, hx_ + R * 1.05, hy_ - R * 1.25, hx_ + R * 0.95, hy_ - R * 0.1)
    ctx.curve_to(hx_ + R * 0.4, hy_ - R * 0.26, hx_ - R * 0.4, hy_ - R * 0.26, hx_ - R * 0.95, hy_ - R * 0.1)
    ctx.close_path(); fl(ctx, SWG, 5)
    ctx.save(); ctx.translate(hx_, hy_ - R * 0.62)
    knit(ctx, -R * 0.8, R * 0.8, 0, WHITE, R * 0.1, 7, 6)
    knit(ctx, -R * 0.7, R * 0.7, R * 0.26, RED, R * 0.08, 6, 5)
    ctx.restore()
    ctx.move_to(hx_ - R * 0.95, hy_ - R * 0.1); ctx.curve_to(hx_ - R * 0.4, hy_ - R * 0.26, hx_ + R * 0.4, hy_ - R * 0.26, hx_ + R * 0.95, hy_ - R * 0.1)
    setc(ctx, WHITE); ctx.set_line_width(12); ctx.stroke()


def pup(ctx, x, y, f_=1, lf=0, sweater=None, wig=0.0, sleep=False, ears=0.0, s=DS):
    """dog (feet line x, y) + optional sweater: None | 'tiny' | 'big'"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(wig)
    dog(ctx, 0, 0, s, f_, lf * 1.5, sleep=sleep)
    if ears > 0:
        for j in range(2):
            sparkle(ctx, f_ * (140 + 50 * j) * s, -330 * s - 30 * j, 14, YEL)
    if sweater:
        ctx.save(); ctx.scale(f_ * s, s)
        big = sweater == 'big'
        col = SWR if big else SWG
        if big:
            # sleeves dragging on the floor
            for lx in (-70, 70):
                rect_r(ctx, lx - 34, -110, 68, 130, 26); fl(ctx, col, 6)
                rect_r(ctx, lx - 50, 0, 120, 34, 14); fl(ctx, col, 6)
                knit(ctx, lx - 44, lx + 64, 18, WHITE, 8, 4, 5)
            ctx.save(); ellipse(ctx, -20, -150, 190, 112); fl(ctx, col, 7)
            ellipse(ctx, -20, -150, 190, 112); ctx.clip()
            knit(ctx, -220, 180, -150, WHITE, 16, 9, 9)
            knit(ctx, -220, 180, -100, GOLD, 12, 9, 7)
            for (sx_, sy_) in ((-100, -200), (0, -210), (60, -190)):
                sparkle(ctx, sx_, sy_, 16, WHITE)
            ctx.restore()
            ellipse(ctx, 125, -205, 58, 34); fl(ctx, col, 6)                 # roll neck
            knit(ctx, 75, 175, -205, WHITE, 8, 4, 5)
        else:
            ctx.save(); ellipse(ctx, -20, -145, 135, 70); fl(ctx, col, 6)
            ellipse(ctx, -20, -145, 135, 70); ctx.clip()
            knit(ctx, -160, 120, -150, WHITE, 12, 8, 8)
            knit(ctx, -160, 120, -112, RED, 10, 8, 6)
            ctx.restore()
            ellipse(ctx, 104, -180, 30, 44); fl(ctx, WHITE, 5)
        ctx.restore()
    ctx.restore()


def treat(ctx, x, y, s=1.0, a=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    rect_r(ctx, -34, -9, 68, 18, 8); fl(ctx, hx('f2d3a0'), 4)
    for sx_ in (-34, 34):
        for sy_ in (-9, 9):
            ellipse(ctx, sx_, sy_, 12, 12); fl(ctx, hx('f2d3a0'), 4)
    ctx.restore()


def tripod_cam(ctx, x, lf, flash=0.0):
    y = GND
    for a in (-0.25, 0.0, 0.25):
        ctx.move_to(x, y - 330); ctx.line_to(x + 520 * math.sin(a), y + 10 - (0 if a else 20))
    ink(ctx, 14); ctx.stroke()
    for a in (-0.25, 0.0, 0.25):
        ctx.move_to(x, y - 330); ctx.line_to(x + 520 * math.sin(a), y + 10 - (0 if a else 20))
    setc(ctx, hx('5a5a6a')); ctx.set_line_width(8); ctx.stroke()
    rect_r(ctx, x - 80, y - 440, 160, 110, 20); fl(ctx, hx('3a3a4e'), 5)
    ellipse(ctx, x + 10, y - 385, 40, 40); fl(ctx, hx('6a6a80'), 5)
    ellipse(ctx, x + 10, y - 385, 22, 22); fl(ctx, hx('7fb2ff'), 3)
    ellipse(ctx, x + 2, y - 393, 7, 7); setc(ctx, (1, 1, 1, 0.8)); ctx.fill()
    rect_r(ctx, x - 64, y - 466, 50, 26, 6); fl(ctx, hx('fffaf0') if flash <= 0 else YEL, 4)
    ellipse(ctx, x + 60, y - 425, 8, 8); setc(ctx, RED if (int(lf) // 8) % 2 else hx('ff9aa8')); ctx.fill()
    if flash > 0:
        rays(ctx, x - 40, y - 455, 40, 260, flash, (1, 1, 0.85), 0.8)


def presents(ctx, x, lf, fly=0.0):
    rnd = random.Random(5)
    boxes = ((-110, 0, 120, 100, RED, GOLD), (20, 0, 140, 120, BLUE, WHITE), (150, 0, 90, 80, PURPLE, YEL),
             (-50, -100, 100, 90, GOLD, RED), (80, -120, 80, 70, MINT, PINK))
    for j, (bx, by, w, h, c, rb) in enumerate(boxes):
        dxf = (j - 2) * 180 * fly; dyf = -500 * math.sin(math.pi * clamp(fly * 1.4)) * (0.6 + 0.2 * j % 3) if 0 < fly < 1 else 0
        ctx.save(); ctx.translate(x + bx + dxf, GND - 8 + by + dyf); ctx.rotate(fly * (j - 2) * 1.5)
        rect_r(ctx, -w / 2, -h, w, h, 8); fl(ctx, c, 5)
        ctx.rectangle(-9, -h, 18, h); setc(ctx, rb); ctx.fill()
        ctx.rectangle(-w / 2, -h * 0.55, w, 16); setc(ctx, rb); ctx.fill()
        ellipse(ctx, -16, -h - 10, 18, 12, -0.4); fl(ctx, rb, 3); ellipse(ctx, 16, -h - 10, 18, 12, 0.4); fl(ctx, rb, 3)
        ctx.restore()


def wallpaper(ctx):
    ctx.set_source(vgrad(ctx, 0, 300, 0, FLOORY, [(0, hx('d6f5e6')), (1, hx('c3eedb'))]))
    ctx.rectangle(-2000, -2000, 6000, FLOORY + 2000); ctx.fill()
    for j in range(-20, 50):
        ctx.rectangle(j * 120, -2000, 44, FLOORY + 2000)
    setc(ctx, hx('b8e8d2')); ctx.fill()
    rnd = random.Random(136)
    for k in range(70):
        x, y = rnd.uniform(-600, 2600), rnd.uniform(-300, FLOORY - 80)
        sparkle(ctx, x, y, 9, hx('ffffff'))


def dogbed(ctx, x, lf, dog_on=True, sleep=True):
    ellipse(ctx, x, GND + 60, 150, 40); fl(ctx, hx('ff9ec8'), 5)
    ellipse(ctx, x, GND + 46, 112, 22); setc(ctx, hx('ffd0e4')); ctx.fill()
    if dog_on:
        pup(ctx, x, GND + 56, -1, lf, sleep=sleep, s=0.58)


def room(ctx, lf, dog_bed=False, bed_sleep=True, fly=0.0, flash=0.0, tripod=True, tri_x=-60):
    wallpaper(ctx)
    ctx.set_source(vgrad(ctx, 0, FLOORY, 0, FLOORY + 900, [(0, hx('d9a46a')), (1, hx('c08850'))]))
    ctx.rectangle(-2000, FLOORY, 6000, 2000); ctx.fill()
    for j in range(40):
        ctx.move_to(-1500 + j * 130, FLOORY); ctx.line_to(-1900 + j * 150, FLOORY + 1000)
    setc(ctx, hx('b47a42')); ctx.set_line_width(4); ctx.stroke()
    ctx.rectangle(-2000, FLOORY - 30, 6000, 36); fl(ctx, hx('fffaf0'), 5)
    life.light_shaft(ctx, [(560, FLOORY + 10), (900, FLOORY + 10), (1180, FLOORY + 330), (700, FLOORY + 330)], 0.2)
    S132.window(ctx, 700, 880, lf)
    S132.fireplace(ctx, 1460, lf)
    S132.little_tree(ctx, 2030, lf)
    S132.armchair(ctx, 220)
    # string of paper snowflakes + 'MERRY' bunting across the top
    ctx.new_path(); ctx.move_to(300, 520); ctx.curve_to(700, 640, 1300, 640, 1900, 520); ink(ctx, 4); ctx.stroke()
    for j in range(9):
        t = (j + 0.5) / 9
        bx = (1 - t) ** 3 * 300 + 3 * (1 - t) ** 2 * t * 700 + 3 * (1 - t) * t * t * 1300 + t ** 3 * 1900
        by = (1 - t) ** 3 * 520 + 3 * (1 - t) ** 2 * t * 640 + 3 * (1 - t) * t * t * 640 + t ** 3 * 520
        sw = 0.08 * math.sin(lf * 0.08 + j)
        ctx.save(); ctx.translate(bx, by); ctx.rotate(sw)
        poly(ctx, [(-34, 0), (34, 0), (0, 64)]); fl(ctx, (RED, GOLD, SWG)[j % 3], 4)
        ctx.restore()
    # rug
    ellipse(ctx, 1150, GND + 40, 640, 92); fl(ctx, hx('ff8a8a'), 6)
    ellipse(ctx, 1150, GND + 40, 520, 66); setc(ctx, hx('ffc0b0')); ctx.fill()
    ellipse(ctx, 1150, GND + 40, 380, 44); setc(ctx, hx('ff8a8a')); ctx.fill()
    presents(ctx, 1790, lf, fly)
    if dog_bed:
        dogbed(ctx, 760, lf, True, bed_sleep)
    else:
        dogbed(ctx, 760, lf, False)
    if tripod:
        tripod_cam(ctx, tri_x, lf, flash)


def fg_props(c):
    # out-of-focus foreground: floor lamp left + a big plant right
    rect_r(c, 140, 1500, 40, 1200, 16); c.set_source_rgba(0.55, 0.38, 0.25, 1); c.fill()
    poly(c, [(20, 1520), (300, 1520), (240, 1340), (80, 1340)]); c.set_source_rgba(1.0, 0.8, 0.4, 1); c.fill()
    rect_r(c, 1560, 2000, 180, 300, 24); c.set_source_rgba(0.98, 0.55, 0.3, 1); c.fill()
    for a in (-0.9, -0.4, 0.1, 0.6, 1.0):
        ellipse(c, 1650 + 130 * math.sin(a), 1940 - 110 * math.cos(a), 46, 120, a); c.set_source_rgba(0.16, 0.65, 0.33, 1); c.fill()


def blurred_room(ctx, cx, cy, z, lf):
    tmp = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    t = cairo.Context(tmp); cam(t, cx, cy, z, 0, 0, lf); room(t, lf)
    tmp.flush()
    a = np.ndarray((H, tmp.get_stride() // 4, 4), np.uint8, tmp.get_data())
    a[...] = cv2.GaussianBlur(a, (0, 0), 14); tmp.mark_dirty()
    ctx.set_source_surface(tmp, 0, 0); ctx.paint()


def speed_h(ctx, x, y, n=6, L=220, a=0.7, d=-1):
    for j in range(n):
        yy = y + (j - n / 2) * 26
        ctx.move_to(x, yy); ctx.line_to(x + d * L * (0.6 + 0.4 * ((j * 7) % 3) / 2), yy)
    setc(ctx, (1, 1, 1, a)); ctx.set_line_width(7); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()


def shake_arcs(ctx, x, y, lf, r=150):
    for sd in (-1, 1):
        for j in range(2):
            ctx.new_path(); ctx.arc(x, y, r + j * 40, math.pi * (0.5 + sd * 0.5) - 0.5, math.pi * (0.5 + sd * 0.5) + 0.5) if sd < 0 else \
                ctx.arc(x, y, r + j * 40, -0.5, 0.5)
            setc(ctx, (1, 1, 1, 0.85)); ctx.set_line_width(8); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()


def nope(ctx, t, y=1440):
    label(ctx, "NOPE!", 540, y, 150, RED, -0.06, t)


# ------------------------------------------------------------------ people
def stand(ctx, ch, x, k, p, f_=1, g=GND):
    p = dict(p); p['head'] = p.get('head', 0) + 1.5 * math.sin(_F[0] * 0.11 + x * 0.013)
    return draw(ctx, x, g - 186 * k, k, f_, ch, p)


def dad(ctx, lf, eye='happy', mouth='grin', p=None, x=1300, f_=-1, ch=DAD_S):
    br = breathe(lf, 1)
    q = dict(eye=blink(eye, lf, 1), mouth=mouth, torso=br['torso'], head=br['head'], lsh=14, lel=-10, rsh=14, rel=-10)
    q.update(p or {})
    return stand(ctx, ch, x, KD, P(**q), f_)


def mom(ctx, lf, eye='happy', mouth='smile', p=None, x=300, f_=1):
    br = breathe(lf, 4)
    q = dict(eye=blink(eye, lf, 4), mouth=mouth, torso=br['torso'], head=br['head'] - 2, lsh=14, lel=-10, rsh=70, rel=-80)
    q.update(p or {})
    return stand(ctx, MOM, x, KM, P(**q), f_)


# ------------------------------------------------------------------ shot 1: hook
HOOKCAM = (1080, 1290, 1.2)


def hook_scene(ctx, lf, ch=DAD_S):
    room(ctx, lf)
    hop = abs(math.sin(lf * 0.32))
    dgx = 960 - 30 * math.sin(lf * 0.16)
    pup(ctx, dgx, GND + 30 - 90 * hop, -1, lf, wig=0.12 * math.sin(lf * 0.32))
    lunge = 0.5 + 0.5 * math.sin(lf * 0.32 + 1.0)
    d = dad(ctx, lf, eye='glare' if (lf // 20) % 2 == 0 else 'shock', mouth='shout' if (lf // 14) % 2 == 0 else 'open',
            x=1260, f_=-1, ch=ch, p=dict(torso=16 + 8 * lunge, lsh=60 + 20 * lunge, lel=-40, rsh=80 + 20 * lunge, rel=-30, head=-4,
                                       lhip=20, lkn=-30, rhip=-20, rkn=-10))
    head_sweater(ctx, d, lf, -1)
    sweat(ctx, d['head'][0] + d['R'] * 0.9, d['head'][1] - d['R'] * 0.2, lf, 0.6)
    sweat(ctx, d['head'][0] - d['R'] * 1.05, d['head'][1], lf + 40, 0.5)
    speed_h(ctx, dgx + 140, GND - 80 - 90 * hop, 4, 120, 0.6, 1)


def s1(ctx, f, lf=None):
    lf = f if lf is None else lf
    z = HOOKCAM[2] + 0.05 * eio(pop(lf, 0, 66))
    cam_ = (HOOKCAM[0], HOOKCAM[1], z)
    ctx.save(); cam(ctx, *cam_, 0, shake_at(lf, [0], 6, 8), f)
    hook_scene(ctx, lf)
    ctx.restore()
    card(ctx, 'p1', f, -6 if lf == f else f - lf - 6)
    t = 1 if lf == f else pop(lf, 0, 3)
    label(ctx, "\"HOLD. STILL.\"", 540, 1420, 140, WHITE, -0.03, t)
    return cam_


# ------------------------------------------------------------------ shot 2: 5 minutes earlier - wide - "EASY."
def s2(ctx, f):
    c = f - 66   # 0..94
    cam_ = (880 + 40 * c / 94, 1250, 0.8 + 0.06 * eio(c / 94))
    ctx.save(); cam(ctx, *cam_, 0, 0, f)
    room(ctx, c, dog_bed=True, bed_sleep=c < 60, tri_x=300)
    m = mom(ctx, c, eye='happy', mouth='grin' if c < 44 else 'smile', x=500, f_=1,
            p=dict(rsh=lerp(20, 120, spring(c, 4, 6)), rel=-60, lsh=40, lel=-30))
    up = spring(c, 44, 6)
    d = dad(ctx, c, eye='smug' if c >= 44 else 'happy', mouth='grin', x=1240, f_=-1,
            p=dict(rsh=lerp(14, 115, up), rel=lerp(-10, -40, up), lsh=30, lel=-20))
    if c >= 44:
        hp = d['front']
        sweater_prop(ctx, hp[0] - 60, hp[1] - 30, 0.8, -0.1 + 0.06 * math.sin(c * 0.4), SWG, 0.3 * math.sin(c * 0.5), True)
        for j in range(3):
            sparkle(ctx, hp[0] + 100 * math.cos(j * 2.1 + c * 0.2), hp[1] - 40 + 80 * math.sin(j * 2.1 + c * 0.2), 16, GOLD)
    if c >= 66:
        # dog opens one eye... '?'
        label(ctx, "?", 860, GND - 170, 80, WHITE, 0.1, pop(c, 66, 70))
    ctx.restore()
    label(ctx, "5 MINUTES EARLIER:", 540, 330, 92, GOLD, -0.02, pop(c, 0, 5))
    if c < 44:
        label2(ctx, "\"Christmas card", "PHOTO!\"", PINK, pop(c, 4, 8), 104, col2=GOLD, y=1400)
    else:
        label2(ctx, "\"Dog sweater?\"", "\"EASY.\"", WHITE, pop(c, 46, 50), 110, col2=GOLD, y=1400)
    return cam_


# ------------------------------------------------------------------ shot 3: montage (low angle, Dutch)
def s3(ctx, f):
    c = f - 160   # 0..139
    sub = 0 if c < 46 else (1 if c < 92 else 2)
    lc = c - (0, 46, 92)[sub]
    rot = (5, -6, 5)[sub]
    cams = ((1080, 1340, 1.2), (1480, 1360, 1.1), (1060, 1350, 1.2))
    cx, cy, z = cams[sub]
    cam_ = (cx, cy, z + 0.05 * lc / 46)
    hit = (12, 22, 24)[sub]
    ctx.save(); cam(ctx, *cam_, rot, shake_at(lc, [hit], 7, 14), f, sy=H / 2 + 100)
    if sub == 0:
        room(ctx, c)
        # Dad crouched, treat in the front hand, sweater in the back hand
        d = dad(ctx, c, eye='happy' if lc < hit else 'shock', mouth='grin' if lc < hit else 'open', x=1300, f_=-1,
                p=dict(torso=24, lsh=70, lel=-10, rsh=lerp(80, 60, spring(lc, hit, 4)), rel=-10, lhip=30, lkn=-50, rhip=-10, rkn=-30))
        if lc < hit:
            treat(ctx, d['front'][0] - 30, d['front'][1], 1.0, 0.3)
            dgx = lerp(760, 940, clamp((lc - 2) / 10) ** 2)
            pup(ctx, dgx, GND + 30, 1, c)
        elif lc < hit + 10:
            pup(ctx, 940, GND + 30, 1, c, wig=0.05 * math.sin(lc * 1.5), ears=1)
        else:
            dgx = lerp(940, 300, clamp((lc - hit - 10) / 10))
            pup(ctx, dgx, GND + 30 - 30 * abs(math.sin(lc * 0.8)), -1, c * 2)
            speed_h(ctx, dgx + 160, GND - 120, 6, 260, 0.8, 1)
        sweater_prop(ctx, d['back'][0], d['back'][1] + 30, 0.6, 0.3, SWG, 0.5)
    elif sub == 1:
        room(ctx, c, fly=clamp((lc - hit) / 18) if lc >= hit else 0.0)
        u = clamp((lc - 4) / (hit - 4))
        # dog hops over the diving dad
        dgx = 1380
        hop = math.sin(math.pi * clamp((lc - 8) / 14)) if 8 <= lc < 22 else 0
        dgx = lerp(1380, 1110, clamp((lc - 8) / 14))
        pup(ctx, dgx, GND + 30 - 320 * hop, -1, c, wig=-0.2 * hop, ears=1 if lc >= 22 else 0)
        if lc < 4:
            d = dad(ctx, c, eye='glare', mouth='grin', x=1000, f_=1, p=dict(torso=20, lsh=150, lel=0, rsh=150, rel=0))
        else:
            xx = lerp(640, 1420, u)
            ctx.save(); ctx.translate(xx, GND - 110 + (0 if lc < hit else 20)); ctx.rotate(math.radians(80))
            d = draw(ctx, 0, -186 * KD + 40, KD, 1, DAD_S,
                     P(eye='glare' if lc < hit else 'closed', mouth='shout' if lc < hit else 'scream', lsh=170, lel=0, rsh=165, rel=0, lhip=-10, rhip=10))
            ctx.restore()
            if lc < hit:
                speed_h(ctx, xx - 60, GND - 140, 6, 280, 0.8, -1)
            else:
                for j in range(5):
                    sparkle(ctx, 1760 + 120 * math.cos(j * 1.3 + lc * 0.4), GND - 280 + 60 * math.sin(j * 1.3 + lc * 0.4), 16, YEL)
        sweater_prop(ctx, lerp(1100, 1240, u), GND + 60, 0.55, 0.8, SWG, 0.8)
    else:
        room(ctx, c)
        sh = lc >= 14
        on = lc < hit
        wig = 0.25 * math.sin(lc * 2.4) if 14 <= lc < hit + 4 else 0
        dgx = 820
        pup(ctx, dgx, GND + 30, 1, c, sweater='tiny' if on else None, wig=wig)
        if sh:
            shake_arcs(ctx, dgx + 40, GND - 120, lc, 170)
        d = dad(ctx, c, eye='happy' if lc < hit else 'shock', mouth='grin' if lc < 14 else ('open' if lc < hit else 'flat'),
                x=1240, f_=-1, p=dict(rsh=lerp(14, 160, spring(lc, 2, 5)), rel=-10, lsh=lerp(14, 150, spring(lc, 2, 5)), lel=-10))
        if lc >= hit:
            u = clamp((lc - hit) / 10)
            if u < 1:
                sx_ = lerp(dgx + 40, d['head'][0], u); sy_ = lerp(GND - 120, d['head'][1] - d['R'] * 0.5, u) - 260 * math.sin(math.pi * u)
                sweater_prop(ctx, sx_, sy_, 0.7, lc * 0.8, SWG, 1.0)
            else:
                head_sweater(ctx, d, lc, -1)
                if lc >= hit + 10 and lc < hit + 16:
                    rays(ctx, d['head'][0], d['head'][1] - d['R'] * 0.6, 40, 200, pop(lc, hit + 10, hit + 13), (1, 1, 0.8), 0.6)
    ctx.restore()
    titles = ("#1: THE TREAT", "#2: THE DIVE", "#3: GOT HIM!")
    label(ctx, titles[sub], 540, 560, 104, WHITE, (0.03, -0.03, 0.03)[sub], pop(lc, 0, 4))
    if sub == 0:
        if lc < hit:
            label(ctx, "\"Good boy...\"", 540, 1420, 110, WHITE, 0.03, pop(lc, 2, 5))
        elif lc < 32:
            label(ctx, "*CHOMP!* *ZOOM!*", 540, 1420, 120, CYAN, -0.03, pop(lc, hit, hit + 3))
        else:
            nope(ctx, pop(lc, 32, 35))
    elif sub == 1:
        if lc < hit:
            label(ctx, "\"GOTCHA!!\"", 540, 1420, 130, GOLD, -0.03, pop(lc, 2, 5))
        elif lc < 34:
            label(ctx, "*CRASH!*", 540, 1420, 150, CYAN, 0.03, pop(lc, hit, hit + 3))
        else:
            nope(ctx, pop(lc, 34, 37))
    else:
        if lc < 14:
            label(ctx, "\"YES!! GOT HIM!\"", 540, 1420, 112, GOLD, -0.03, pop(lc, 2, 5))
        elif lc < hit + 12:
            label(ctx, "*SHAKE SHAKE SHAKE!*", 540, 1420, 96, CYAN, 0.03, pop(lc, 14, 17))
        else:
            nope(ctx, pop(lc, hit + 12, hit + 15))
        life.react_bubble(ctx, MOM, P(eye='happy', mouth='scream', head=0), lc, 30, x=230, y=820, r=120, ring=PINK)
    return cam_


# ------------------------------------------------------------------ shot 4: macro prop insert - the tiny sweater
def s4(ctx, f):
    c = f - 300   # 0..60
    blurred_room(ctx, 1100, 1150, 2.0, c)
    st = clamp(c / 34) ** 1.3
    snap = c >= 38
    ctx.save(); cam(ctx, 540, 960, 1.0 + 0.06 * c / 60, -4, shake_at(c, [38], 8, 10), f)
    # the sweater, huge in frame
    sweater_prop(ctx, 540, 1000, 3.6, 0.0, SWG, 0.2 * math.sin(c * 0.3), True)
    # tag 'XXS'
    ctx.save(); ctx.translate(800, 1250); ctx.rotate(0.18)
    ctx.move_to(-60, -60); ctx.line_to(-90, -110); ink(ctx, 5); ctx.stroke()
    rect_r(ctx, -70, -60, 150, 90, 12); fl(ctx, WHITE, 5)
    text(ctx, "XXS", 5, 10, 60, RED, ow=0)
    ctx.restore()
    # neck hole being stretched by two big hands
    nw = 30 * 3.6 * (1 + 1.6 * st) * (1 - 0.55 * spring(c, 38, 4) if snap else 1)
    ny = 1000 - 52 * 3.6
    ellipse(ctx, 540, ny, nw, 40 + 30 * st); fl(ctx, WHITE, 6)
    ellipse(ctx, 540, ny, nw * 0.82, 24 + 22 * st); setc(ctx, hx('1d2a22')); ctx.fill()
    for sd in (-1, 1):
        hxp = 540 + sd * (nw + 30)
        ellipse(ctx, hxp, ny, 80, 70); fl(ctx, doodle.DAD['skin'], 6)
        for j in range(3):
            ellipse(ctx, hxp - sd * 50, ny - 40 + j * 36, 34, 18); fl(ctx, doodle.DAD['skin'], 4)
        rect_r(ctx, hxp + sd * 40 - 70, ny - 60, 140, 120, 40) if False else None
        ctx.save(); ctx.translate(hxp + sd * 70, ny + 10); ctx.rotate(sd * 0.3)
        rect_r(ctx, -60 + sd * 40, -70, 140, 140, 50); fl(ctx, SWR, 6)
        ctx.restore()
    if not snap:
        for j in range(4):
            ctx.move_to(540 - nw - 140 - 30 * j, ny - 60 + 40 * j); ctx.line_to(540 - nw - 200 - 30 * j, ny - 60 + 40 * j)
            ctx.move_to(540 + nw + 140 + 30 * j, ny - 60 + 40 * j); ctx.line_to(540 + nw + 200 + 30 * j, ny - 60 + 40 * j)
        setc(ctx, (1, 1, 1, 0.8)); ctx.set_line_width(7); ctx.stroke()
    ctx.restore()
    if c < 38:
        label(ctx, "*streeetch...*", 540, 1460, 112, CYAN, 0.03, pop(c, 3, 7))
    else:
        label(ctx, "*SNAP!* \"...it's TINY.\"", 540, 1460, 100, GOLD, -0.03, pop(c, 38, 41))
    return (540, 960, 1.0)


# ------------------------------------------------------------------ shot 5: close-up YOU WIN!!
def s5(ctx, f):
    c = f - 360   # 0..60
    blurred_room(ctx, 1150, 1150, 1.7, c)
    sh = spring(c, 28, 6)
    ctx.save(); cam(ctx, 540, 900, 1.12 + 0.06 * c / 60, 0, 3 + shake_at(c, [28], 10, 14), f)
    p = P(eye=blink('glare', c, 5) if c < 28 else 'closed', mouth='wavy' if c < 28 else 'shout', head=-6 * sh)
    face(ctx, DAD_S, p, 540, 900 - 30 * sh, 200 + 14 * sh, 0, 1)
    if c < 28:
        sweat(ctx, 760, 700, c, 1.2)
        sweat(ctx, 330, 760, c + 30, 0.9)
    else:
        twitch(ctx, 760, 700, c, 1.4)
    ctx.restore()
    if c < 28:
        label(ctx, "\"Fine...\"", 540, 1420, 130, WHITE, -0.03, pop(c, 2, 6))
    else:
        label(ctx, "\"YOU WIN!!\"", 540, 1420, 170, RED, 0.03, pop(c, 28, 31))
    return (540, 900, 1.0)


# ------------------------------------------------------------------ shot 6: Dad's sweater off -> dog wriggles in -> FLASH
OFF, IN_, OUT_ = 8, 58, 80


def s6(ctx, f):
    c = f - 420   # 0..120
    cam_ = (1100 + 20 * eio(c / 120), 1300, 0.98 + 0.06 * eio(pop(c, 60, 100)))
    flash = pop(c, 104, 107) * (1 - pop(c, 107, 116))
    ctx.save(); cam(ctx, *cam_, 0, shake_at(c, [OUT_], 6, 10), f)
    room(ctx, c, flash=flash, dog_bed=c < 40, bed_sleep=c < 34)
    # dad: whips his sweater off
    ch = DAD_S if c < OFF else DAD_T
    th = spring(c, OFF, 5)
    if c < 40:
        d = dad(ctx, c, eye='closed' if c < OFF else 'happy', mouth='open' if c < OFF else 'smile', x=1380, f_=-1, ch=ch,
                p=dict(rsh=lerp(170, 120, th) if c < 26 else lerp(120, 60, spring(c, 26, 5)), rel=-10, lsh=lerp(170, 30, th), lel=-30))
        if OFF <= c < 26:
            sweater_prop(ctx, d['front'][0], d['front'][1] - 30, 1.15, 0.5 * math.sin(c * 0.6), SWR, 0.6)
        if c >= OFF:
            sweat(ctx, d['head'][0] - d['R'] * 0.9, d['head'][1] - d['R'] * 0.3, c, 0.6)
    else:
        d = dad(ctx, c, eye='shock' if c >= OUT_ else ('normal' if c < IN_ else 'shock'), mouth='open' if c < OUT_ else 'scream',
                x=1380, f_=-1, ch=ch, p=dict(rsh=lerp(30, 120, spring(c, OUT_, 5)), rel=-60, lsh=20, lel=-20))
    # the sweater lands on the rug
    if 26 <= c < IN_:
        u = clamp((c - 26) / 8)
        sx_ = lerp(1300, 1040, u); sy_ = lerp(1180, GND + 10, u) - 120 * math.sin(math.pi * u)
        sweater_prop(ctx, sx_, sy_, 1.15 if u < 1 else 1.2, lerp(0.4, 0.05, u), SWR, 0.9 * u)
    # dog: from his bed, ears up, trots over
    if c < 40:
        pass
    if 40 <= c < IN_:
        dgx = lerp(760, 880, clamp((c - 40) / 16))
        pup(ctx, dgx, GND + 30 - 20 * abs(math.sin(c * 0.7)), 1, c * 2, ears=1)
    elif IN_ <= c < OUT_:
        # wriggling lump inside the sweater
        wq = math.sin(c * 1.6)
        ctx.save(); ctx.translate(1040, GND + 10); ctx.scale(1 + 0.15 * wq, 1 - 0.12 * wq)
        sweater_prop(ctx, 0, -40, 1.6, 0.1 * wq, SWR, 1.0)
        ctx.restore()
        tl = (1040 - 150, GND - 20)
        ctx.save(); ctx.translate(*tl); ctx.rotate(-0.8 + 0.6 * math.sin(c * 0.9))
        ctx.new_path(); ctx.move_to(0, 0); ctx.curve_to(-20, -25, -25, -50, -10, -70); ink(ctx, 20); ctx.stroke()
        ctx.new_path(); ctx.move_to(0, 0); ctx.curve_to(-20, -25, -25, -50, -10, -70); setc(ctx, hx('e8b878')); ctx.set_line_width(12); ctx.stroke()
        ctx.restore()
    elif c >= OUT_:
        pp = spring(c, OUT_, 6)
        pup(ctx, 1000, GND + 30 - 40 * (1 - pp), 1, c, sweater='big', wig=0.04 * math.sin(c * 0.3))
        for j in range(5):
            sparkle(ctx, 1040 + 230 * math.cos(j * 1.25 + c * 0.12), GND - 160 + 120 * math.sin(j * 1.25 + c * 0.12), 18, GOLD)
    ctx.restore()
    if flash > 0:
        ctx.rectangle(0, 0, W, H); setc(ctx, (1, 1, 1, 0.85 * flash)); ctx.fill()
    if c < 26:
        label(ctx, "*FWIP!*", 540, 1420, 140, CYAN, -0.03, pop(c, OFF, OFF + 3))
    elif c < IN_:
        if c < 42:
            label(ctx, "\"Phew... SO hot.\"", 540, 1420, 116, WHITE, 0.02, pop(c, 28, 32))
        else:
            label(ctx, "*perk!*", 540, 1420, 130, GOLD, 0.03, pop(c, 42, 45))
    elif c < OUT_:
        label(ctx, "*wriggle wriggle*", 540, 1420, 112, CYAN, -0.03, pop(c, IN_, IN_ + 3))
    else:
        card(ctx, 'p2', c, OUT_ + 2)
        if c < 100:
            label(ctx, "\"...MY sweater?!\"", 540, 1420, 120, WHITE, 0.03, pop(c, OUT_ + 6, OUT_ + 10))
        else:
            label(ctx, "\"SAY CHEESE!\" *FLASH!*", 540, 1420, 100, PINK, -0.02, pop(c, 98, 101))
    if c >= 92:
        life.react_bubble(ctx, MOM, P(eye='happy', mouth='grin', head=0), c, 92, x=230, y=800, r=120, ring=PINK)
    return cam_


# ------------------------------------------------------------------ shot 7a: the Christmas card (prop insert)
def s7(ctx, f):
    c = f - 540   # 0..50
    ctx.set_source(vgrad(ctx, 0, 0, 0, H, [(0, hx('ff9e6b')), (1, hx('ff6f86'))])); ctx.paint()
    for j in range(40):
        rr = random.Random(j)
        sparkle(ctx, rr.uniform(0, W), (rr.uniform(0, H) + c * 3) % H, rr.uniform(8, 18), (1, 1, 1))
    ctx.save(); cam(ctx, 540, 1000, 1.0 + 0.05 * c / 50, -5 + 3 * eio(c / 20), 0, f)
    ctx.translate(0, -60 * (1 - spring(c, 0, 6)))
    # card
    rect_r(ctx, 120 + 10, 620 + 14, 840, 900, 18); setc(ctx, (0, 0, 0, 0.3)); ctx.fill()
    rect_r(ctx, 120, 620, 840, 900, 18); fl(ctx, hx('fffaf0'), 6)
    ctx.save(); rect_r(ctx, 170, 670, 740, 640, 10); ctx.clip()
    ctx.restore()
    # photo content (render the room into the photo window)
    ctx.save(); rect_r(ctx, 170, 670, 740, 640, 10); ctx.clip()
    ctx.translate(540, 990); ctx.scale(0.85, 0.85); ctx.translate(-1240, -1330)
    room(ctx, c, tripod=False)
    dad(ctx, c, eye='flat' if False else 'normal', mouth='flat', x=1420, f_=-1, ch=DAD_T, p=dict(lsh=14, lel=-10, rsh=14, rel=-10))
    pup(ctx, 1060, GND + 30, 1, c, sweater='big')
    for j in range(4):
        sparkle(ctx, 1040 + 240 * math.cos(j * 1.6), GND - 170 + 120 * math.sin(j * 1.6), 18, GOLD)
    ctx.restore()
    rect_r(ctx, 170, 670, 740, 640, 10); ink(ctx, 5); ctx.stroke()
    text(ctx, "MERRY CHRISTMAS!", 540, 1420, 70, RED, ow=0)
    ctx.restore()
    label(ctx, "THE CHRISTMAS CARD:", 540, 400, 92, WHITE, -0.02, pop(c, 2, 6))
    return (540, 960, 1.0)


# ------------------------------------------------------------------ shot 7b: Dad + the tiny sweater -> his head -> loop
def s8(ctx, f):
    c = f - 590   # 0..50 (loop at 640)
    cam_ = (1120, 1300, 1.2 - 0.12 * eio(c / 50))
    ctx.save(); cam(ctx, *cam_, 3, shake_at(c, [34], 6, 8), f)
    room(ctx, c)
    pup(ctx, 860, GND + 30, 1, c, sweater='big')
    up = spring(c, 22, 5)
    d = dad(ctx, c, eye='flat' if False else ('normal' if c < 22 else 'glare'), mouth='flat' if c < 22 else 'grin', x=1300, f_=-1, ch=DAD_T,
            p=dict(rsh=lerp(60, 170, up), rel=lerp(-60, 0, up), lsh=lerp(30, 170, up), lel=0))
    if c < 34:
        hp = d['front'] if c < 22 else ((d['front'][0] + d['back'][0]) / 2, min(d['front'][1], d['back'][1]) - 20)
        sweater_prop(ctx, hp[0], hp[1] - (10 if c < 22 else 90), 0.75, 0.1 * math.sin(c * 0.4), SWG, 0.4, True)
    else:
        head_sweater(ctx, d, c, -1)
    ctx.restore()
    if c < 22:
        label(ctx, "\"...fine.\"", 540, 1420, 130, WHITE, -0.03, pop(c, 3, 6))
    else:
        label(ctx, "\"MY turn.\"", 540, 1420, 140, GOLD, 0.03, pop(c, 22, 25))
    return cam_


def s_loop(ctx, f):
    return s1(ctx, f, f - 640 + 2)


SHOTS = [(0, s1), (66, s2), (160, s3), (300, s4), (360, s5), (420, s6), (540, s7), (590, s8), (640, s_loop)]
CUTS = [66, 160, 206, 252, 300, 360, 420, 540, 590, 640]
FG = (s1, s2, s6, s8, s_loop)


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
                              "-i", "out/dog_sweater_audio.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-profile:v", "high", "-level", "4.2",
                              "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-g", "30", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                              "-shortest", "-movflags", "+faststart", sys.argv[2]], stdin=subprocess.PIPE)
        for f in range(N):
            p.stdin.write(bytes(render1(f).get_data()))
        p.stdin.close(); p.wait()
