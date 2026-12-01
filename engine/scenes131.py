"""'SLEDDING WITH KIDS: AGAIN!!'. Original, general-audience comedy short, 22s (snowy sledding hill).
Hook:   snowy sledding hill medium shot (pines, SLED HILL sign, cabin, snowman, falling snow): exhausted, sweaty
        Dad hauling the kid UP the hill on the sled by the rope, breath puffs; kid on the sled, arms up "AGAIN!!" +
        caption 'SLEDDING WITH KIDS:'.
Beat 1: 'RUN #1:' fresh Dad gives a push *WHOOSH!* kid flies down "WHEEE!" -> at the bottom "AGAIN!!"
Beat 2: 'RUN #12:' Dad drags him up, dripping, *huff... puff...* -> "AGAIN!!"
Beat 3: 'RUN #37:' zombie Dad bent double -> *FLOMP!* face-first in the snow -> "...last... one."
Close-up (the one face shot): Dad, sly: "Fine. MY turn."
Ride:   Dad on the sled, kid pushes -> tilted chase cam *WHOOOSH!* -> airborne over the bump "WHEEEEE!!" -> *THUMP*
Twist:  at the bottom Dad pops up with sparkly eyes "AGAIN!!!" PLOT TWIST: DAD IS THE KID NOW. -> the kid hauls
        Dad up the hill, sweating "...last one." -> hook loop."""
from eng3 import *
import doodle, sys, subprocess, random, os
from doodle import INK, fl, ink, draw, draw_hip
from scenes6 import pop, sparkle, shake_at
from scenes32 import label, rect_r, face, rays
from scenes48 import label2
from scenes58 import sweat
from scenes85 import hat, snow_fall
from scenes101 import pine, snowman
import scenes13
from scenes13 import card as _card13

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
SNOW = hx('f6fbff'); SNOWSH = hx('d4e6fb'); BROWN = hx('7a4a2c')
KID = dict(doodle.BOY, hood=False, shades=False, shirt=hx('3fd6a0'), pants=hx('3d7bff'), shoes=hx('ff4d5e'), sleeve=1.0)
DAD = dict(doodle.DAD, shirt=hx('ff3b5c'), pants=hx('34477e'), shoes=hx('7a4a2c'), sleeve=1.0)
DAD_R = dict(DAD, skin=hx('eb8f78'))      # red-faced, exhausted
N = 660
KD, KK = 1.05, 0.85
HATD, HATK = hx('1f8bff'), hx('ff8a1f')

CAPS = {'p1': [[("SLEDDING ", OUT), ("WITH KIDS:", BLUE)]],
        'p2': [[("PLOT TWIST:", RED)], [("DAD IS ", OUT), ("THE KID NOW.", PURPLE)]]}
scenes13.CAPS = CAPS
card = _card13

# ------------------------------------------------------------------ the hill
TOPX, BOTX = 300, 2400
TOPY, BOTY = 1150, 2050


def gy(x):
    if x <= TOPX:
        return TOPY
    if x >= BOTX:
        return BOTY
    u = (x - TOPX) / (BOTX - TOPX)
    return lerp(TOPY, BOTY, 0.5 - 0.5 * math.cos(math.pi * u))


def slope(x):
    return math.atan2(gy(x + 2) - gy(x - 2), 4)


def sky(ctx, lf):
    ctx.set_source(vgrad(ctx, 0, -400, 0, 2200, [(0, hx('8fc4ff')), (0.6, hx('cfe3ff')), (1, hx('ffe0ec'))]))
    ctx.rectangle(-4000, -3000, 12000, 9000); ctx.fill()
    ellipse(ctx, 2100, 420, 150, 150); setc(ctx, (1, 0.95, 0.7, 0.35)); ctx.fill()
    ellipse(ctx, 2100, 420, 90, 90); fl(ctx, hx('fff2a8'), 4)
    for cx_, cy_, s in ((-200, 420, 1.0), (900, 330, 0.85), (2900, 560, 1.0), (3800, 760, 0.9)):
        cloud(ctx, cx_ + 10 * math.sin(lf * 0.01), cy_, s)
    # far snowy mountains + valley hills
    for (x, y, w, h, c) in ((1300, 1500, 900, 700, hx('e4efff')), (2600, 1650, 1100, 800, hx('dce9fc')), (3900, 1700, 1000, 700, hx('e4efff'))):
        poly(ctx, [(x - w, y + 400), (x, y - h + 400), (x + w, y + 400)]); fl(ctx, c, 4)
        poly(ctx, [(x - w * 0.28, y - h * 0.72 + 400), (x, y - h + 400), (x + w * 0.28, y - h * 0.72 + 400),
                   (x + w * 0.12, y - h * 0.62 + 400), (x, y - h * 0.7 + 400), (x - w * 0.14, y - h * 0.6 + 400)]); fl(ctx, WHITE, 3)
    ctx.new_path(); ctx.move_to(-4000, 1900)
    ctx.curve_to(1000, 1700, 2500, 1820, 8000, 1760); ctx.line_to(8000, 4000); ctx.line_to(-4000, 4000); ctx.close_path()
    fl(ctx, hx('eaf3ff'), 4)
    rnd = random.Random(31)
    for k in range(18):
        x = rnd.uniform(1200, 5000); y = 1800 + rnd.uniform(-40, 60)
        poly(ctx, [(x - 24, y), (x, y - 70), (x + 24, y)]); fl(ctx, hx('8fc0aa'), 3)


def cabin(ctx, x, y):
    rect_r(ctx, x - 200, y - 260, 400, 260, 6); fl(ctx, hx('b8743e'), 6)
    for k in range(5):
        ctx.move_to(x - 196, y - 230 + k * 50); ctx.line_to(x + 196, y - 230 + k * 50)
    setc(ctx, hx('9a5a2c')); ctx.set_line_width(4); ctx.stroke()
    poly(ctx, [(x - 250, y - 250), (x, y - 430), (x + 250, y - 250)]); fl(ctx, hx('c0504a'), 6)
    ctx.new_path(); ctx.move_to(x - 270, y - 238); ctx.line_to(x, y - 450); ctx.line_to(x + 270, y - 238)
    ctx.curve_to(x + 150, y - 200, x - 150, y - 200, x - 270, y - 238); ctx.close_path(); fl(ctx, SNOW, 5)
    rect_r(ctx, x + 60, y - 190, 100, 90, 8); fl(ctx, hx('ffe28a'), 5)
    ctx.move_to(x + 110, y - 190); ctx.line_to(x + 110, y - 100); ink(ctx, 4); ctx.stroke()
    rect_r(ctx, x - 140, y - 170, 90, 170, 8); fl(ctx, hx('3fb8a0'), 5)
    rect_r(ctx, x + 120, y - 520, 60, 150, 4); fl(ctx, hx('8a8a96'), 5)
    for k in range(3):     # chimney smoke
        t = (_F[0] * 0.02 + k / 3) % 1
        ellipse(ctx, x + 150 + 30 * math.sin(t * 6), y - 560 - t * 260, 26 + 30 * t, 22 + 24 * t); setc(ctx, (1, 1, 1, 0.7 * (1 - t))); ctx.fill()


def sign(ctx, x, y):
    rect_r(ctx, x - 12, y - 300, 24, 300, 8); fl(ctx, hx('8a5a3a'), 4)
    ctx.save(); ctx.translate(x, y - 300); ctx.rotate(-0.05)
    rect_r(ctx, -170, -60, 340, 110, 16); fl(ctx, hx('c98450'), 6)
    text(ctx, "SLED HILL", 0, 12, 60, WHITE, ow=7, shadow=False)
    ctx.new_path(); ctx.move_to(-170, -50); ctx.curve_to(-60, -90, 60, -90, 170, -50); ctx.close_path(); fl(ctx, SNOW, 4)
    ctx.restore()


def bird(ctx, x, y, lf):
    hop = abs(math.sin(lf * 0.21)) * 10
    ellipse(ctx, x, y - hop, 30, 24); fl(ctx, RED, 4)
    ellipse(ctx, x + 22, y - 22 - hop, 18, 18); fl(ctx, RED, 4)
    poly(ctx, [(x + 38, y - 26 - hop), (x + 54, y - 20 - hop), (x + 38, y - 14 - hop)]); fl(ctx, ORANGE, 2)
    ellipse(ctx, x + 26, y - 28 - hop, 4, 4); setc(ctx, INK); ctx.fill()


def ramp(ctx, x):
    y = gy(x)
    ctx.new_path(); ctx.move_to(x - 150, gy(x - 150) + 4)
    ctx.curve_to(x - 60, gy(x - 60) - 30, x + 20, y - 70, x + 60, y - 60); ctx.line_to(x + 70, gy(x + 70) + 4); ctx.close_path()
    fl(ctx, SNOW, 5)


RAMPX = 1700


def hill(ctx, lf):
    sky(ctx, lf)
    cabin(ctx, -420, TOPY + 10)
    for px, s in ((-760, 1.3), (60, 1.1)):
        pine(ctx, px, TOPY - 10, s)
    # snow body of the hill
    ctx.new_path(); ctx.move_to(-4000, TOPY)
    for i in range(81):
        x = TOPX - 100 + i * (BOTX - TOPX + 200) / 80
        ctx.line_to(x, gy(x))
    ctx.line_to(8000, BOTY); ctx.line_to(8000, 6000); ctx.line_to(-4000, 6000); ctx.close_path(); fl(ctx, SNOW, 6)
    rnd = random.Random(131)
    for k in range(70):    # soft drifts + sparkles
        x = rnd.uniform(-1500, 4500); y = gy(x) + rnd.uniform(40, 700)
        ellipse(ctx, x, y, rnd.uniform(40, 80), 9, slope(x)); setc(ctx, SNOWSH); ctx.fill()
    for off in (30, 60):   # old sled tracks
        ctx.new_path()
        for i in range(60):
            x = TOPX + i * 45
            ctx.line_to(x, gy(x) + off)
        setc(ctx, (0.72, 0.82, 0.96, 0.8)); ctx.set_line_width(5); ctx.stroke()
    ramp(ctx, RAMPX)
    # pines along the hill
    for px, s, dy in ((700, 0.9, 40), (1250, 1.0, 120), (2050, 1.2, 200), (2900, 1.3, 30), (3350, 1.0, 60), (-1200, 1.2, 0)):
        pine(ctx, px, gy(px) + dy, s)
    sign(ctx, 520, gy(520) + 30)
    snowman(ctx, 2750, BOTY + 60, lf)
    bird(ctx, 2930, BOTY - 410, lf)
    # bottom fence with a red scarf hung on it
    for k in range(30):
        fx = 3150 + k * 90
        poly(ctx, [(fx - 26, BOTY + 40), (fx - 26, BOTY - 160), (fx, BOTY - 195), (fx + 26, BOTY - 160), (fx + 26, BOTY + 40)]); fl(ctx, hx('fffaf0'), 3)
    ctx.rectangle(3100, BOTY - 120, 3000, 20); fl(ctx, hx('fffaf0'), 3)
    # a lost mitten + a cocoa thermos at the top
    ellipse(ctx, 980, gy(980) + 70, 30, 22, slope(980)); fl(ctx, PINK, 4)
    rect_r(ctx, -60, TOPY - 90, 60, 100, 14); fl(ctx, hx('8a3cff'), 4)
    rect_r(ctx, -66, TOPY - 112, 72, 30, 8); fl(ctx, GOLD, 4)


# ------------------------------------------------------------------ sled + riders
def sled_body(ctx, f_, s=1.0, col=RED):
    """in local frame: runners at y=0, seat top at y=-56*s; front at +f_ side"""
    ctx.save(); ctx.scale(s * f_, s)
    rect_r(ctx, -120, -56, 240, 40, 14); fl(ctx, col, 4)
    for k in range(4):
        ctx.move_to(-90 + k * 60, -54); ctx.line_to(-90 + k * 60, -18)
    setc(ctx, dark(col, 0.8)); ctx.set_line_width(4); ctx.stroke()
    for sx_ in (-80, 70):
        ctx.move_to(sx_, -18); ctx.line_to(sx_, -2)
    ink(ctx, 8); ctx.stroke()
    ctx.new_path(); ctx.move_to(-130, 0); ctx.line_to(110, 0); ctx.curve_to(160, 0, 160, -50, 125, -56)
    ink(ctx, 16); ctx.stroke()
    ctx.new_path(); ctx.move_to(-130, 0); ctx.line_to(110, 0); ctx.curve_to(160, 0, 160, -50, 125, -56)
    setc(ctx, GOLD); ctx.set_line_width(8); ctx.stroke()
    ctx.restore()


def to_world(ctx, pt):
    return ctx.user_to_device(*pt)


def rider(ctx, x, lf, ch, k, f_, p, hatc, air=0.0, s=1.0, extra=None):
    """sled at hill position x (+air lift) with a seated rider; returns world points: rope (front tip), head, R"""
    a = slope(x)
    ctx.save()
    ctx.translate(x, gy(x) - air); ctx.rotate(a)
    dev_rope = ctx.user_to_device(f_ * 150 * s, -40 * s)
    q = dict(torso=-8, head=0, lhip=84, lkn=4, rhip=80, rkn=8, lsh=60, lel=-30, rsh=60, rel=-30)
    q.update(p)
    d = draw_hip(ctx, -f_ * 30 * s, -56 * s - 18 * k, k, f_, ch, P(**q))
    hat(ctx, d, hatc)
    if extra:
        extra(ctx, d)
    dev_head = ctx.user_to_device(*d['head']); dev_front = ctx.user_to_device(*d['front']); R = d['R']
    sled_body(ctx, f_, s)
    ctx.restore()
    tw = lambda dv: ctx.device_to_user(*dv)
    return {'rope': tw(dev_rope), 'head': tw(dev_head), 'front': tw(dev_front), 'R': R}


def walker(ctx, ch, x, k, p, f_=1, lift=0.0, hatc=None):
    p = dict(p); p['head'] = p.get('head', 0) + 1.5 * math.sin(_F[0] * 0.11 + x * 0.013)
    d = draw(ctx, x, gy(x) - 186 * k - lift + 6, k, f_, ch, p)
    if hatc:
        hat(ctx, d, hatc)
    return d


def rope(ctx, a, b, sag=50):
    (x0, y0), (x1, y1) = a, b
    ctx.new_path(); ctx.move_to(x0, y0)
    ctx.curve_to(lerp(x0, x1, 0.33), lerp(y0, y1, 0.33) + sag, lerp(x0, x1, 0.66), lerp(y0, y1, 0.66) + sag, x1, y1)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    setc(ctx, INK); ctx.set_line_width(12); ctx.stroke_preserve(); setc(ctx, hx('ffd23f')); ctx.set_line_width(6); ctx.stroke()


def puff(ctx, d, f_, lf, s=1.0):
    """frosty breath puffs from the mouth"""
    x, y, R = d['head'][0], d['head'][1], d['R']
    for k in range(2):
        t = ((lf * 0.06) + k * 0.5) % 1
        ellipse(ctx, x + f_ * R * (1.0 + 0.9 * t), y + R * 0.3 - R * 0.3 * t, R * (0.18 + 0.25 * t) * s, R * (0.14 + 0.2 * t) * s)
        setc(ctx, (1, 1, 1, 0.85 * (1 - t))); ctx.fill()


def speed_lines(ctx, x, y, a, lf, n=8, L=420, col=(1, 1, 1, 0.85)):
    rnd = random.Random(int(lf) // 2)
    ca, sa = math.cos(a), math.sin(a)
    for k in range(n):
        off = rnd.uniform(-170, 120); back = rnd.uniform(160, 420)
        px, py = x - ca * back - sa * off, y - sa * back + ca * off
        ctx.new_path(); ctx.move_to(px, py); ctx.line_to(px - ca * L * rnd.uniform(0.5, 1), py - sa * L * rnd.uniform(0.5, 1))
        setc(ctx, col); ctx.set_line_width(7); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()


def spray(ctx, x, lf, a=1.0):
    rnd = random.Random(int(lf))
    for k in range(10):
        ellipse(ctx, x - rnd.uniform(60, 260), gy(x) - rnd.uniform(0, 120), rnd.uniform(10, 24), rnd.uniform(10, 20))
        setc(ctx, (1, 1, 1, 0.9 * a)); ctx.fill()


# ------------------------------------------------------------------ shot 1: hook - Dad hauling the kid up
HDX, HKX = 1060, 1380


def haul(ctx, lf, puller='dad'):
    """puller drags the sled up the hill (to the left); rider on the sled"""
    step = math.sin(lf * 0.32)
    if puller == 'dad':
        d = walker(ctx, DAD_R, HDX + 4 * step, KD, P(eye='closed', mouth='open', torso=24, head=8, lsh=-40, lel=-20,
                                                         rsh=-70, rel=-10, lhip=-28 * step, lkn=-10, rhip=28 * step, rkn=-14), -1, hatc=HATD)
        r = rider(ctx, HKX, lf, KID, KK, -1, dict(eye='happy', mouth='grin', lsh=170 + 10 * step, lel=-10, rsh=160 - 10 * step, rel=-15), HATK)
        rope(ctx, d['front'], r['rope'], 40)
        sweat(ctx, d['head'][0] + d['R'] * 1.0, d['head'][1] - d['R'] * 0.5, lf, 0.8)
        sweat(ctx, d['head'][0] - d['R'] * 1.1, d['head'][1] - d['R'] * 0.1, lf + 40, 0.6)
        puff(ctx, d, -1, lf)
        return d, r
    # twist: the kid hauls Dad
    d = walker(ctx, KID, HDX + 4 * step, KK, P(eye='closed', mouth='open', torso=26, head=8, lsh=-40, lel=-20,
                                                  rsh=-70, rel=-10, lhip=-28 * step, lkn=-10, rhip=28 * step, rkn=-14), -1, hatc=HATK)
    r = rider(ctx, HKX + 30, lf, DAD, KD, -1, dict(eye='happy', mouth='grin', lsh=170 + 10 * step, lel=-10, rsh=160 - 10 * step, rel=-15), HATD)
    rope(ctx, d['front'], r['rope'], 40)
    sweat(ctx, d['head'][0] + d['R'] * 1.0, d['head'][1] - d['R'] * 0.5, lf, 0.7)
    puff(ctx, d, -1, lf, 0.8)
    return d, r


def s1(ctx, f, lf=None):
    lf = f if lf is None else lf
    z = 1.0 + 0.04 * eio(pop(lf, 0, 54))
    ctx.save(); cam(ctx, 1230, 1270, z * 0.84, 4, shake_at(lf, [0], 6, 8), f)
    hill(ctx, lf)
    haul(ctx, lf)
    ctx.restore()
    snow_fall(ctx, lf, 22, 0.75)
    card(ctx, 'p1', f, -6 if lf == f else f - lf - 6)
    t = 1 if lf == f else pop(lf, 0, 3)
    label(ctx, "\"AGAIN!!\"", 540, 1470, 160, GOLD, -0.03 + 0.02 * math.sin(lf * 0.4), t)


# ------------------------------------------------------------------ shot 2: RUN #1 - push, WHEEE, AGAIN
def s2(ctx, f):
    c = f - 60   # 0..105
    go = 22
    if c < go:   # top of the hill: fresh Dad pushes
        ctx.save(); cam(ctx, 380, 1000, 0.95, 0, 0, f)
        hill(ctx, c)
        push = eio(pop(c, 10, go))
        sx = 420 + 60 * push
        rider(ctx, sx, c, KID, KK, 1, dict(eye='happy', mouth='grin', lsh=150, lel=-20, rsh=40, rel=-60), HATK)
        walker(ctx, DAD, sx - 270 + 40 * push, KD, P(eye='happy', mouth='grin', torso=16 + 10 * push, rsh=-80 - 20 * push, rel=-10,
                                                     lsh=-70, lel=-10, lhip=-20, rhip=20), 1, hatc=HATD)
        ctx.restore()
        label(ctx, "RUN #1:", 540, 560, 110, WHITE, -0.03, pop(c, 0, 4))
        label(ctx, "*push!*", 540, 1470, 120, CYAN, 0.03, pop(c, 12, 16))
        return
    u = c - go   # 0..83
    ride = eio(clamp(u / 44)) if u < 44 else 1
    x = lerp(480, 2650, ride ** 1.4)
    stop = u >= 44
    camx = x + 60
    ctx.save(); cam(ctx, camx, gy(x) - 260, 0.9, 5 if not stop else 0, 3 if not stop else 0, f)
    hill(ctx, c)
    if not stop:
        speed_lines(ctx, x, gy(x) - 120, slope(x), c)
        spray(ctx, x, c)
        rider(ctx, x, c, KID, KK, 1, dict(eye='happy', mouth='scream', lsh=170, lel=-10, rsh=160, rel=-10, torso=-14), HATK)
    else:
        v = u - 44
        jump = abs(math.sin(v * 0.35)) * 40
        ctx.save(); ctx.translate(2800, BOTY + 10); sled_body(ctx, 1, 1.0); ctx.restore()
        walker(ctx, KID, 2560, KK, P(eye='happy', mouth='grin', lsh=165, lel=-10, rsh=160, rel=-10, lhip=-10, rhip=10), 1,
               lift=jump, hatc=HATK)
    ctx.restore()
    if not stop:
        label(ctx, "*WHOOSH!*", 540, 560, 120, WHITE, -0.04, pop(u, 0, 4))
        label(ctx, "\"WHEEE!\"", 540, 1470, 150, GOLD, 0.03, pop(u, 8, 12))
    else:
        label(ctx, "\"AGAIN!!\"", 540, 1470, 160, GOLD, -0.03, pop(u, 46, 50))


# ------------------------------------------------------------------ shot 3: RUN #12 drag -> RUN #37 FLOMP
def s3(ctx, f):
    il = f - 165
    if il < 70:   # RUN #12: dragging, dripping
        c = il
        ctx.save(); cam(ctx, 1200, 1270, 0.86 + 0.03 * eio(c / 70), 4, 0, f)
        hill(ctx, c)
        step = math.sin(c * 0.22)
        dx = -c * 1.2
        d = walker(ctx, DAD_R, HDX + dx, KD, P(eye='closed', mouth='open', torso=32, head=14, lsh=-30, lel=-10,
                                                  rsh=-70, rel=-10, lhip=-22 * step, lkn=-14, rhip=22 * step, rkn=-18), -1, hatc=HATD)
        r = rider(ctx, HKX + dx, c, KID, KK, -1, dict(eye='happy', mouth='grin', lsh=60, lel=-40, rsh=100, rel=-60), HATK)
        rope(ctx, d['front'], r['rope'], 40)
        for j in range(3):
            sweat(ctx, d['head'][0] + d['R'] * (1.0 - 0.9 * j), d['head'][1] - d['R'] * (0.6 - 0.2 * j), c + j * 37, 0.8)
        puff(ctx, d, -1, c, 1.3)
        ctx.restore()
        label(ctx, "RUN #12:", 540, 560, 110, WHITE, -0.03, pop(c, 0, 4))
        if c < 40:
            label(ctx, "*huff... puff...*", 540, 1470, 104, CYAN, 0.03, pop(c, 6, 10))
        else:
            label(ctx, "\"AGAIN!!\"", 540, 1470, 160, GOLD, -0.03, pop(c, 40, 44))
        return
    c = il - 70   # 0..75 RUN #37: zombie Dad -> FLOMP
    fall = 34
    ctx.save(); cam(ctx, 1170, 1270, 0.88, 4, shake_at(c, [fall], 10, 12), f)
    hill(ctx, c)
    if c < fall:
        step = math.sin(c * 0.15)
        d = walker(ctx, DAD_R, HDX - c * 0.5, KD, P(eye='wavy', mouth='open', torso=58, head=20, lsh=10, lel=0, rsh=-10, rel=0,
                                                     lhip=-30 - 10 * step, lkn=30, rhip=-20 + 10 * step, rkn=34), -1, lift=30, hatc=HATD)
        fx = d['front']
        puff(ctx, d, -1, c, 1.0)
        sweat(ctx, d['head'][0] + d['R'] * 0.6, d['head'][1] - d['R'] * 0.8, c, 0.8)
    else:
        x = HDX - fall * 0.5 - 60
        ang = slope(x)
        ctx.save(); ctx.translate(x, gy(x)); ctx.rotate(ang)
        d = draw(ctx, 0, -186 * KD + 70, KD, -1, DAD_R,
                 P(eye='closed', mouth='flat', rot=82, torso=0, head=0, lsh=175, lel=0, rsh=170, rel=0, lhip=0, rhip=6))
        hat(ctx, d, HATD)
        fx = ctx.user_to_device(*d['front'])
        ctx.restore()
        fx = ctx.device_to_user(*fx)
        if c < fall + 10:
            for k in range(8):
                a = math.pi + k * math.pi / 7
                ellipse(ctx, x - 80 + math.cos(a) * (120 + 14 * (c - fall)), gy(x) - 40 + math.sin(a) * (60 + 10 * (c - fall)), 20, 16)
                setc(ctx, WHITE); ctx.fill()
    r = rider(ctx, HKX, c, KID, KK, -1, dict(eye='happy', mouth='grin', lsh=170, lel=-10, rsh=160, rel=-15), HATK)
    rope(ctx, fx, r['rope'], 30 if c < fall else 10)
    ctx.restore()
    label(ctx, "RUN #37:", 540, 560, 110, WHITE, -0.03, pop(c, 0, 4))
    if c < fall:
        label(ctx, "\"AGAIN!!!\"", 540, 1470, 160, GOLD, 0.03, pop(c, 6, 10))
    elif c < fall + 16:
        label(ctx, "*FLOMP!*", 540, 1470, 150, CYAN, -0.04, pop(c, fall, fall + 3))
    else:
        label(ctx, "\"...last... one.\"", 540, 1470, 120, WHITE, -0.03, pop(c, fall + 16, fall + 20))


# ------------------------------------------------------------------ shot 4: close-up "Fine. MY turn." -> Dad rides
def s4(ctx, f):
    il = f - 310
    if il < 60:
        c = il
        ctx.set_source(vgrad(ctx, 0, 0, 0, H, [(0, hx('bfe0ff')), (1, hx('f2f8ff'))])); ctx.paint()
        rays(ctx, 540, 820, 100, 1700, c * 0.01, (1, 1, 1), 0.5, 14)
        snow_fall(ctx, c, 18, 0.8)
        ctx.save(); cam(ctx, 540, 900, 1.0 + 0.06 * eio(c / 60), 0, shake_at(c, [24], 6, 8), f)
        sly = c >= 24
        face(ctx, DAD_R, P(eye='smug' if sly else 'closed', mouth='grin' if sly else 'open', head=0), 540, 900, 205, 0, -1)
        hat(ctx, {'head': (540, 900), 'R': 205 * 1.0}, HATD)
        if not sly:
            sweat(ctx, 330, 760, c, 1.3); sweat(ctx, 760, 700, c + 50, 1.1)
        else:
            for k in range(3):
                sparkle(ctx, 300 + k * 230, 600 + 40 * (k % 2), 26 + 6 * math.sin(c * 0.4 + k), GOLD)
        ctx.restore()
        if not sly:
            label(ctx, "*pant... pant...*", 540, 1470, 104, WHITE, 0.03, pop(c, 2, 6))
        else:
            label2(ctx, "\"Fine.", "MY turn.\"", WHITE, pop(c, 24, 28), 130, col2=ORANGE, y=1430)
        return
    c = il - 60   # 0..100 Dad rides
    go = 16
    if c < go:   # kid pushes Dad off at the top
        ctx.save(); cam(ctx, 400, 980, 0.95, 0, 0, f)
        hill(ctx, c)
        push = eio(pop(c, 4, go))
        sx = 420 + 60 * push
        rider(ctx, sx, c, DAD, KD, 1, dict(eye='smug', mouth='grin', lsh=40, lel=-60, rsh=50, rel=-70), HATD)
        walker(ctx, KID, sx - 230 + 30 * push, KK, P(eye='happy', mouth='open', torso=20, rsh=-80, rel=-10, lsh=-70, lel=-10,
                                                     lhip=-20, rhip=20), 1, hatc=HATK)
        ctx.restore()
        label(ctx, "*push!*", 540, 1470, 120, CYAN, 0.03, pop(c, 4, 8))
        return
    u = c - go   # 0..84
    jump0, jump1, stopf = 30, 46, 62
    ride = clamp(u / stopf)
    x = lerp(480, 2600, eio(ride) * 0.35 + ride * 0.65)
    air = 0.0
    if jump0 <= u < jump1:
        t = (u - jump0) / (jump1 - jump0)
        air = 300 * math.sin(math.pi * t)
    land = u >= jump1
    stop = u >= stopf
    camx = x + 40
    rot = 8 * math.sin(u * 0.08) if not stop else 0
    ctx.save(); cam(ctx, camx, gy(x) - 300 - air * 0.5, 0.92, rot, (4 if not stop else 0) + shake_at(u, [jump1], 10, 12), f)
    hill(ctx, c)
    if not stop:
        speed_lines(ctx, x, gy(x) - 160 - air, slope(x), u, 10)
        if air < 20:
            spray(ctx, x, u)
    scared = u < 12
    happy = u >= 20
    p = dict(eye='shock' if not happy else 'happy', mouth='scream' if scared else ('grin' if not happy else 'scream'),
             lsh=170, lel=-10, rsh=165, rel=-10, torso=-16)
    if stop:
        p = dict(eye='happy', mouth='grin', lsh=170, lel=-10, rsh=160, rel=-10, torso=-6)
    r = rider(ctx, x, u, DAD, KD, 1, p, HATD, air=air)
    if air > 40:
        for k in range(3):
            sparkle(ctx, r['head'][0] - 200 + k * 200, r['head'][1] - 220 - 40 * (k % 2), 30, (GOLD, PINK, CYAN)[k])
    ctx.restore()
    if not land:
        if u < 14:
            label(ctx, "*WHOOOSH!*", 540, 560, 120, WHITE, -0.04, pop(u, 0, 4))
        else:
            label(ctx, "\"WHEEEEE!!\"", 540, 1470, 150, GOLD, 0.03, pop(u, 14, 18))
    else:
        label(ctx, "*THUMP!*", 540, 560, 130, ORANGE, -0.04, pop(u, jump1, jump1 + 3))


# ------------------------------------------------------------------ shot 5: Dad AGAIN!!! twist -> kid hauls Dad
def s5(ctx, f):
    lf = f - 470
    if lf >= 150:
        return s1(ctx, f, f - 620)
    if lf < 62:   # bottom of the hill: Dad pops up sparkling
        c = lf
        ctx.save(); cam(ctx, 2620, BOTY - 330, 1.0 + 0.05 * eio(c / 62), -2, shake_at(c, [8], 8, 10), f)
        hill(ctx, c)
        ctx.save(); ctx.translate(2860, BOTY + 10); sled_body(ctx, 1, 1.0); ctx.restore()
        jump = abs(math.sin(c * 0.3)) * 50 if c >= 8 else 0
        d = walker(ctx, DAD, 2560, KD, P(eye='happy', mouth='scream', lsh=168, lel=-10, rsh=165, rel=-10, lhip=-12, rhip=12, head=-6), 1,
                   lift=jump, hatc=HATD)
        for k in range(5):
            a = c * 0.12 + k * 1.256
            sparkle(ctx, d['head'][0] + math.cos(a) * 300, d['head'][1] + math.sin(a) * 200, 28, (GOLD, PINK, CYAN, MINT, WHITE)[k])
        ctx.restore()
        label(ctx, "\"AGAIN!!!\"", 540, 1470, 170, GOLD, -0.03 + 0.02 * math.sin(c * 0.5), pop(c, 8, 12))
        card(ctx, 'p2', c, 26)
        return
    c = lf - 62   # 0..88 the kid hauls Dad up the hill
    ctx.save(); cam(ctx, 1300, 1290, 0.84, 4, 0, f)
    hill(ctx, c)
    haul(ctx, c, 'kid')
    ctx.restore()
    snow_fall(ctx, c, 18, 0.7)
    card(ctx, 'p2', c + 62, 26)
    if c < 44:
        label(ctx, "\"AGAIN!! AGAIN!!\"", 540, 1470, 130, GOLD, 0.03, pop(c, 4, 8))
    else:
        label(ctx, "\"...last one.\"", 540, 1470, 140, WHITE, -0.03, pop(c, 44, 48))


SHOTS = [(0, s1), (60, s2), (165, s3), (310, s4), (470, s5)]
CUTS = (60, 82, 165, 235, 310, 370, 386, 470, 532, 620)


def render1(f):
    import sketch
    _F[0] = f
    sketch.BOIL[0] = int(f) // 4
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    ctx = cairo.Context(s)
    fn = [fn for st, fn in SHOTS if st <= f][-1]
    fn(ctx, f)
    g = cairo.RadialGradient(W / 2, H / 2, 600, W / 2, H / 2, 1250)
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0.1, 0.05, 0.15, 0.12)
    ctx.set_source(g); ctx.paint()
    for c in CUTS:
        if c <= f < c + 3:
            ctx.rectangle(0, 0, W, H); setc(ctx, (1, 1, 1, 0.22 * (1 - (f - c) / 3))); ctx.fill()
    sketch.paper(s)
    return s


CUTSET = set(CUTS) | {s_ for s_, _ in SHOTS}


def render(f):
    a = render1(f)
    if (f + 1) in CUTSET or f == N - 1:
        return a
    b = render1(f + 0.5)
    import numpy as np
    A = np.ndarray((H, a.get_stride() // 4, 4), np.uint8, a.get_data())
    B = np.ndarray((H, b.get_stride() // 4, 4), np.uint8, b.get_data())
    A[...] = ((A.astype(np.uint16) * 3 + B.astype(np.uint16)) // 4).astype(np.uint8)
    a.mark_dirty()
    return a


if __name__ == '__main__':
    if sys.argv[1] == 'test':
        for f in map(int, sys.argv[2:]):
            render1(f).write_to_png(f'out/v{f:04d}.png')
    else:
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", "30", "-i", "-",
                              "-i", "out/sledding_again_audio.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-profile:v", "high", "-level", "4.2",
                              "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-g", "30", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                              "-shortest", "-movflags", "+faststart", sys.argv[2]], stdin=subprocess.PIPE)
        for f in range(N):
            p.stdin.write(bytes(render(f).get_data()))
        p.stdin.close(); p.wait()
