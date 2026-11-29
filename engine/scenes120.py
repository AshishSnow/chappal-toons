"""'AT GRANDMA'S HOUSE'. Original, general-audience comedy short, 22s.
Hook:   cosy Grandma's-kitchen medium shot (flowery wallpaper, gingham table, fridge with drawings, wall clock, sleeping cat):
        the kid at the table, sugar-high grin, behind a wobbly 6-scoop sundae tower while Grandma plops on ANOTHER scoop
        -> "NO RULES?!" "YESSS!!" + caption 'AT GRANDMA'S HOUSE:'.
Beat 1: drop-off at the front door: Mom with her list "NO sugar!" "BED by 8!" -> Grandma sweetly "Of COURSE, dear!" (halo)
        -> *CLICK* door shuts -> Grandma's smug grin, cookie jar lid off "...COOKIE?" -> kid *GASP!*
Beat 2: Dutch-tilt rule montage: RULE #1: VEGGIES. broccoli -> *POOF!* cupcake "What broccoli?" /
        RULE #2: NO MESS. *POOF!* flour explosion, both white, Grandma "MORE flour!" /
        RULE #3: BED BY 8. Grandma pushes the clock hands back with a wooden spoon *tick tick tick* "Look! It's only SIX!"
Close-up (the one face shot): chocolate-smeared kid "I LOVE..." "...GRANDMA'S HOUSE!!"
Twist:  *DING-DONG!* Mom's back, the kid zooms around the kitchen like a rocket, Grandma with a halo "He was an ANGEL!"
        -> *ZOOM!* kid into Mom's arms, vibrating "MOM! MOM! MOM!" -> Mom twitch "...NO sugar?!" -> "BYE-BYE!" *SLAM!*
        -> PLOT TWIST: SHE GETS TO GIVE HIM BACK. Grandma in her rocking chair, cat + tea *ahhh~* "...PEACE."
        -> phone "Same time NEXT week?" -> hook loop."""
from eng3 import *
import doodle, sys, subprocess, random
from doodle import INK, fl, ink, draw, draw_hip
from scenes6 import pop, sparkle, shake_at, puff
from scenes32 import label, rect_r, face, rays, clock
from scenes48 import label2
from scenes58 import sweat, twitch
from scenes65 import choc_smear
from scenes13 import cookie, jar
from scenes34 import broccoli
from scenes112 import heart, mug, phone
import scenes111
import scenes13
from scenes13 import card as _card13

_F = [0.0]


def cam(ctx, cx, cy, z, rot=0, shake=0, f=0, sx=W / 2, sy=H / 2):
    """smooth camera: gentle handheld float + sine-based shake"""
    t = _F[0]
    dx = 5 * math.sin(t * 0.045) + shake * 0.55 * (math.sin(t * 2.3) + math.sin(t * 3.9 + 1.3))
    dy = 4 * math.sin(t * 0.06 + 2) + shake * 0.55 * (math.sin(t * 2.9 + 0.7) + math.sin(t * 4.3))
    rr = rot + 0.25 * math.sin(t * 0.035)
    ctx.translate(sx + dx, sy + dy); ctx.rotate(math.radians(rr)); ctx.scale(z, z); ctx.translate(-cx, -cy)


def eio(t):
    return 0.5 - 0.5 * math.cos(math.pi * clamp(t))


RED = hx('ff3b5c'); PINK = hx('ff5fa8'); ORANGE = hx('ff8a1f'); PURPLE = hx('8a3cff'); GREEN = hx('22b45a')
BLUE = hx('1f8bff'); YEL = hx('fff27a'); GOLD = hx('ffc93c'); WHITE = (1, 1, 1); CYAN = hx('7fe3ff'); MINT = hx('3fd6a0')
CHOCO = hx('7a4426'); CREAM = hx('fff4dc')
KID = dict(doodle.BOY, hood=False, shades=False, shirt=hx('1f8bff'), pants=hx('ff8a1f'), shoes=hx('ffffff'))
GRAN = dict(doodle.AUNTY, robe=None, dupatta=None, bangles=False, hair=hx('dcdce8'), shirt=hx('ff5fa8'), pants=hx('8a3cff'),
            shoes=hx('ffc93c'), sleeve=1.0)
MOM = dict(doodle.MOM_G, shirt=hx('2ec4b6'), pants=hx('3d5a9e'))
N = 660
FLOOR, GND = 1560, 1595
KK, KG, KM = 0.86, 0.98, 1.0
SEAT = 1452
TX0, TX1, TY = 1160, 1640, 1385       # kitchen table
KIDX, GRANX = 1290, 1610
DX0, DX1, DY0 = 330, 590, 1010       # front door
CX0, CX1, CTOP = 640, 1000, 1290     # counter
FX0, FX1, FY0 = 1010, 1150, 1000     # fridge
CLX, CLY, CLR = 1560, 960, 66        # wall clock
WALL = hx('bfe8d6')

CAPS = {'p1': [[("AT ", OUT), ("GRANDMA'S", PINK)], [("HOUSE:", OUT)]],
        'p2': [[("PLOT TWIST:", RED)], [("SHE GETS TO ", OUT), ("GIVE HIM", PURPLE)], [("BACK.", PURPLE)]]}
scenes13.CAPS = CAPS
card = _card13


# ------------------------------------------------------------------ props
def scoop(ctx, x, y, r, col, a=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a)
    ctx.new_path(); ctx.move_to(-r, 0)
    ctx.curve_to(-r, -r * 1.25, r, -r * 1.25, r, 0)
    for k in range(5):   # drippy bottom edge
        x0 = r - k * 2 * r / 5
        ctx.curve_to(x0 - r * 0.1, r * 0.35, x0 - r * 0.3, r * 0.35, x0 - 2 * r / 5, 0)
    ctx.close_path(); fl(ctx, col, max(3, r * 0.07))
    ellipse(ctx, -r * 0.35, -r * 0.5, r * 0.18, r * 0.1, -0.5); setc(ctx, (1, 1, 1, 0.7)); ctx.fill()
    ctx.restore()


SCOOPS = (hx('ffb3cf'), hx('a8f0d6'), hx('9a5a3a'), hx('fff27a'), hx('ffb3cf'), hx('c9b3ff'), hx('a8f0d6'))


def sundae(ctx, x, yb, n=6, s=1.0, lf=0, wob=1.0, drop=None):
    """glass cup with a wobbly tower of n scoops; drop = (progress 0..1) of one extra scoop falling on top"""
    ctx.save(); ctx.translate(x, yb); ctx.scale(s, s)
    # tower
    y = -120; tops = []
    for k in range(n):
        a = wob * 0.05 * math.sin(lf * 0.25 + k * 0.7) * (k / max(1, n))
        dx = wob * 14 * math.sin(lf * 0.2 + k * 0.5) * (k / max(1, n)) ** 1.5
        tops.append((dx, y))
        y -= 52
    for k, (dx, yy) in enumerate(tops):
        scoop(ctx, dx, yy, 50, SCOOPS[k % len(SCOOPS)], 0.05 * math.sin(k * 2.1))
        for j in range(3):   # sprinkles
            ctx.save(); ctx.translate(dx - 22 + j * 20, yy - 30 - 6 * (j % 2)); ctx.rotate(j * 1.2 + k)
            ctx.rectangle(-6, -2, 12, 4); setc(ctx, (RED, BLUE, GOLD)[(j + k) % 3]); ctx.fill(); ctx.restore()
    tx, ty = tops[-1] if tops else (0, -120)
    if drop is not None and 0 < drop < 1:
        yy = lerp(ty - 400, ty - 52, eio(drop) ** 2)
        scoop(ctx, tx, yy, 50, SCOOPS[n % len(SCOOPS)])
        ty2 = ty - 52 if drop >= 1 else ty
    else:
        ty2 = ty
    # cream + cherry on the very top
    ctop = ty2 - 46
    for dx in (-26, 0, 26):
        ellipse(ctx, tx + dx, ctop + (0 if dx == 0 else 10), 26, 20); fl(ctx, WHITE, 3)
    ellipse(ctx, tx + 2, ctop - 26, 18, 18); fl(ctx, RED, 3)
    ctx.move_to(tx + 2, ctop - 42); ctx.curve_to(tx + 8, ctop - 60, tx + 18, ctop - 66, tx + 26, ctop - 70); ink(ctx, 4); ctx.stroke()
    # glass cup
    ctx.new_path(); ctx.move_to(-80, -120); ctx.curve_to(-70, -40, -30, -30, -14, -26); ctx.line_to(-14, -10); ctx.line_to(-50, 0)
    ctx.line_to(50, 0); ctx.line_to(14, -10); ctx.line_to(14, -26); ctx.curve_to(30, -30, 70, -40, 80, -120); ctx.close_path()
    setc(ctx, (0.8, 0.94, 1, 0.75)); ctx.fill_preserve(); ink(ctx, 5); ctx.stroke()
    ctx.rectangle(-56, -110, 10, 60); setc(ctx, (1, 1, 1, 0.8)); ctx.fill()
    ctx.restore()


def ice_scoop(ctx, x, y, a=0.0, s=1.0, full=True):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    rect_r(ctx, -12, -6, 120, 16, 8); fl(ctx, hx('d8dcf0'), 4)
    ellipse(ctx, -34, 2, 30, 26); fl(ctx, hx('d8dcf0'), 4)
    if full:
        scoop(ctx, -34, -6, 34, SCOOPS[6])
    ctx.restore()


def cupcake(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    poly(ctx, [(-60, -70), (60, -70), (44, 0), (-44, 0)]); fl(ctx, hx('ffc93c'), 5)
    for k in range(5):
        ctx.move_to(-48 + k * 24, -68); ctx.line_to(-36 + k * 18, -2)
    ink(ctx, 3); ctx.stroke()
    for dx, dy, r in ((-40, -84, 34), (40, -84, 34), (0, -96, 40), (0, -130, 30)):
        ellipse(ctx, dx, dy, r, r * 0.8); fl(ctx, hx('ffb3cf'), 4)
    ellipse(ctx, 0, -166, 15, 15); fl(ctx, RED, 3)
    for j in range(6):
        ctx.save(); ctx.translate(-40 + j * 16, -100 - 14 * (j % 2)); ctx.rotate(j)
        ctx.rectangle(-6, -2, 12, 4); setc(ctx, (BLUE, GOLD, MINT)[j % 3]); ctx.fill(); ctx.restore()
    ctx.restore()


def plate(ctx, x, y, s=1.0):
    ellipse(ctx, x, y, 110 * s, 26 * s); fl(ctx, WHITE, 4)
    ellipse(ctx, x, y - 3 * s, 76 * s, 15 * s); ink(ctx, 2.5); ctx.stroke()


def mix_bowl(ctx, x, y, s=1.0, flour=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    if flour > 0:
        ellipse(ctx, 0, -60, 84, 26); setc(ctx, CREAM); ctx.fill()
    ctx.new_path(); ctx.move_to(-100, -60); ctx.curve_to(-96, 10, 96, 10, 100, -60); ctx.close_path(); fl(ctx, hx('ff8a5c'), 5)
    for k in range(3):
        ellipse(ctx, -50 + k * 50, -30, 9, 9); setc(ctx, WHITE); ctx.fill()
    rect_r(ctx, 30, -190, 16, 140, 8); fl(ctx, hx('dca066'), 4)   # wooden spoon in it
    ctx.restore()


def flour_bag(ctx, x, y, s=1.0, a=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    poly(ctx, [(-50, 0), (50, 0), (56, -130), (40, -150), (-40, -150), (-56, -130)]); fl(ctx, CREAM, 5)
    ellipse(ctx, 0, -70, 28, 28); fl(ctx, hx('ffc93c'), 3)
    ctx.restore()


def flour_cloud(ctx, x, y, t, s=1.0, seed=2):
    """big soft white explosion: t 0..1"""
    if t <= 0:
        return
    rnd = random.Random(seed)
    a = 1 - clamp((t - 0.55) / 0.45)
    for k in range(22):
        ang = rnd.uniform(0, 2 * math.pi); d = rnd.uniform(0.2, 1) * 330 * s * eout(clamp(t * 1.6))
        r = rnd.uniform(50, 110) * s * (0.4 + 0.6 * eout(clamp(t * 2)))
        ellipse(ctx, x + math.cos(ang) * d, y + math.sin(ang) * d * 0.7, r, r * 0.85)
        setc(ctx, (1, 0.99, 0.96, 0.88 * a)); ctx.fill()


def flour_face(ctx, d, a=1.0):
    R = d['R']
    ellipse(ctx, d['head'][0], d['head'][1] + R * 0.1, R * 0.95, R * 0.8); setc(ctx, (1, 1, 1, 0.55 * a)); ctx.fill()
    for k in range(5):
        ellipse(ctx, d['head'][0] - R * 0.8 + k * R * 0.4, d['head'][1] - R * 0.85 - 6 * (k % 2), R * 0.22, R * 0.14)
        setc(ctx, (1, 1, 1, 0.85 * a)); ctx.fill()


def smudge(ctx, hd, R, f=1):
    for dx, dy, rx, ry in ((-0.5, 0.42, 0.12, 0.08), (0.62, 0.3, 0.1, 0.07), (0.25, -0.5, 0.09, 0.06), (0.42, 0.62, 0.08, 0.06)):
        ellipse(ctx, hd[0] + f * R * dx, hd[1] + R * dy, R * rx, R * ry); setc(ctx, CHOCO + (0.85,)); ctx.fill()


def halo(ctx, d, lf, a=1.0):
    hx_, hy_ = d['head']; R = d['R']
    y = hy_ - R * 1.45 + 6 * math.sin(lf * 0.2)
    ellipse(ctx, hx_, y, R * 0.62, R * 0.16); setc(ctx, INK + (a,)); ctx.set_line_width(20); ctx.stroke()
    ellipse(ctx, hx_, y, R * 0.62, R * 0.16); setc(ctx, hx('ffe14d') + (a,)); ctx.set_line_width(12); ctx.stroke()
    sparkle(ctx, hx_ + R * 0.75, y - 10, 14 + 4 * math.sin(lf * 0.5), YEL)


def checklist(ctx, x, y, s=1.0, a=0.0, ticks=3):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    rect_r(ctx, -60, -90, 120, 170, 8); fl(ctx, WHITE, 4)
    rect_r(ctx, -24, -100, 48, 20, 5); fl(ctx, RED, 3)
    for k in range(ticks):
        yy = -50 + k * 42
        ctx.move_to(-40, yy); ctx.line_to(-30, yy + 10); ctx.line_to(-14, yy - 12); setc(ctx, RED); ctx.set_line_width(5); ctx.stroke()
        ctx.move_to(0, yy); ctx.line_to(40, yy); ink(ctx, 4); ctx.stroke()
    ctx.restore()


def spoon_line(ctx, x0, y0, x1, y1):
    ctx.move_to(x0, y0); ctx.line_to(x1, y1); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ink(ctx, 26); ctx.stroke()
    ctx.move_to(x0, y0); ctx.line_to(x1, y1); setc(ctx, hx('dca066')); ctx.set_line_width(16); ctx.stroke()
    a = math.atan2(y1 - y0, x1 - x0)
    ellipse(ctx, x1 + math.cos(a) * 20, y1 + math.sin(a) * 20, 30, 20, a); fl(ctx, hx('dca066'), 4)


def speed_lines(ctx, x, y, dirx, n=6, L=220, seed=1):
    rnd = random.Random(seed)
    for k in range(n):
        yy = y + rnd.uniform(-130, 130); x0 = x - dirx * rnd.uniform(150, 210)
        ctx.move_to(x0, yy); ctx.line_to(x0 - dirx * L * rnd.uniform(0.6, 1.2), yy)
    setc(ctx, (1, 1, 1, 0.9)); ctx.set_line_width(9); ctx.stroke()


# ------------------------------------------------------------------ set: Grandma's kitchen
def outside(ctx):
    ctx.save(); ctx.rectangle(DX0, DY0, DX1 - DX0, FLOOR - DY0); ctx.clip()
    ctx.set_source(vgrad(ctx, 0, DY0, 0, FLOOR, [(0, hx('8fd8ff')), (1, hx('d8f4ff'))])); ctx.paint()
    ellipse(ctx, DX0 + 60, DY0 + 120, 80, 40); setc(ctx, WHITE); ctx.fill()
    ctx.rectangle(DX0, 1380, DX1 - DX0, 400); setc(ctx, hx('7fd36a')); ctx.fill()
    poly(ctx, [(DX0 + 90, FLOOR), (DX1 - 90, FLOOR), (DX0 + 150, 1380), (DX0 + 110, 1380)]); setc(ctx, hx('e8d6b0')); ctx.fill()
    for k in range(4):
        ellipse(ctx, DX0 + 30 + k * 70, 1400, 12, 12); setc(ctx, (PINK, GOLD, WHITE, PINK)[k]); ctx.fill()
    ctx.restore()


def door_front(ctx, door):
    """door frame + panel. door: 0 closed, 1 wide open (panel swung to the left)"""
    w = (DX1 - DX0) * (1 - 0.82 * door)
    rect_r(ctx, DX0, DY0, w, FLOOR - DY0, 6); fl(ctx, hx('e0525e'), 5)
    if door < 0.5:
        for yy in (DY0 + 40, DY0 + 300):
            rect_r(ctx, DX0 + 30 * (w / (DX1 - DX0)), yy, w - 60 * (w / (DX1 - DX0)), 200, 10); fl(ctx, hx('ea7a82'), 3)
        ellipse(ctx, DX0 + w - 30, 1300, 12, 12); fl(ctx, GOLD, 3)
        # little wreath of flowers
        ellipse(ctx, DX0 + w / 2, DY0 + 140, 58, 58); setc(ctx, INK); ctx.set_line_width(26); ctx.stroke()
        ellipse(ctx, DX0 + w / 2, DY0 + 140, 58, 58); setc(ctx, GREEN); ctx.set_line_width(18); ctx.stroke()
        for k in range(6):
            a = k * math.pi / 3
            ellipse(ctx, DX0 + w / 2 + 58 * math.cos(a), DY0 + 140 + 58 * math.sin(a), 11, 11); fl(ctx, (PINK, GOLD)[k % 2], 2.5)
    for xx in (DX0 - 26, DX1):
        rect_r(ctx, xx, DY0 - 24, 26, FLOOR - DY0 + 24, 4); fl(ctx, WHITE, 4)
    rect_r(ctx, DX0 - 26, DY0 - 30, DX1 - DX0 + 52, 30, 4); fl(ctx, WHITE, 4)


def room(ctx, lf, door=0.0, table=True, clock_t=(3, 0), cat_on=True, behind_door=None):
    ctx.rectangle(-3000, -3000, 9000, 9000); setc(ctx, WALL); ctx.fill()
    rnd = random.Random(120)
    for k in range(110):   # little flower wallpaper
        x, y = rnd.uniform(-300, 2400), rnd.uniform(300, 1520)
        c = (hx('ff9fc4'), hx('ffffff'), hx('ffd96a'))[k % 3]
        for j in range(5):
            a = j * 2 * math.pi / 5 + k
            ellipse(ctx, x + 9 * math.cos(a), y + 9 * math.sin(a), 6, 6); setc(ctx, c + (0.7,)); ctx.fill()
        ellipse(ctx, x, y, 4, 4); setc(ctx, hx('ffb03a')); ctx.fill()
    # floor: checker tiles
    ctx.rectangle(-3000, FLOOR, 9000, 3000); setc(ctx, hx('fff0d6')); ctx.fill()
    for j in range(6):
        for i in range(-30, 40):
            if (i + j) % 2 == 0:
                y0 = FLOOR + j * 60; x0 = i * 80 - j * 30
                poly(ctx, [(x0, y0), (x0 + 80, y0), (x0 + 50, y0 + 60), (x0 - 30, y0 + 60)]); setc(ctx, hx('ffb3a0')); ctx.fill()
    rect_r(ctx, -3000, FLOOR - 22, 9000, 24, 4); fl(ctx, WHITE, 4)
    # front door (left)
    if door > 0:
        outside(ctx)
    if behind_door:
        behind_door(ctx)
    door_front(ctx, door)
    # window above the counter, flowery curtains
    wx0, wx1, wy0, wy1 = 690, 950, 870, 1130
    rect_r(ctx, wx0 - 16, wy0 - 16, wx1 - wx0 + 32, wy1 - wy0 + 32, 10); fl(ctx, WHITE, 5)
    ctx.save(); ctx.rectangle(wx0, wy0, wx1 - wx0, wy1 - wy0); ctx.clip()
    ctx.set_source(vgrad(ctx, 0, wy0, 0, wy1, [(0, hx('8fd8ff')), (1, hx('e0f6ff'))])); ctx.paint()
    ellipse(ctx, wx0 + 190, wy0 + 60, 36, 36); setc(ctx, hx('fff27a')); ctx.fill()
    ellipse(ctx, wx0 + 80, wy1 - 10, 120, 60); setc(ctx, hx('7fd36a')); ctx.fill()
    ctx.restore()
    ctx.move_to((wx0 + wx1) / 2, wy0); ctx.line_to((wx0 + wx1) / 2, wy1); ink(ctx, 5); ctx.stroke()
    for side in (0, 1):
        x = wx0 - 30 if side == 0 else wx1 - 60
        ctx.new_path(); ctx.move_to(x, wy0 - 30); ctx.line_to(x + 90, wy0 - 30)
        ctx.curve_to(x + 70 - side * 40, wy0 + 120, x + 100 - side * 60, wy1 - 60, x + 80 - side * 20 + (side * 10), wy1 + 20)
        ctx.line_to(x + (10 if side == 0 else 10), wy1 + 20); ctx.close_path(); fl(ctx, hx('ffd0e0'), 4)
        for k in range(4):
            ellipse(ctx, x + 30 + 10 * (k % 2), wy0 + 10 + k * 70, 9, 9); setc(ctx, PINK); ctx.fill()
    rect_r(ctx, wx0 - 50, wy0 - 44, wx1 - wx0 + 100, 20, 8); fl(ctx, hx('dca066'), 4)
    # counter + cookie jar + plant
    rect_r(ctx, CX0, CTOP, CX1 - CX0, FLOOR - CTOP, 10); fl(ctx, hx('ffb36b'), 5)
    for xx in (CX0 + 20, (CX0 + CX1) / 2 + 10):
        rect_r(ctx, xx, CTOP + 50, (CX1 - CX0) / 2 - 30, FLOOR - CTOP - 80, 10); fl(ctx, hx('ffc98f'), 3)
        ellipse(ctx, xx + (CX1 - CX0) / 4 - 15, CTOP + 90, 8, 8); fl(ctx, GOLD, 2)
    rect_r(ctx, CX0 - 16, CTOP - 22, CX1 - CX0 + 32, 30, 8); fl(ctx, WHITE, 4)
    rect_r(ctx, 680, CTOP - 92, 70, 70, 14); fl(ctx, hx('7fe3ff'), 4)    # flower pot
    for a in (-0.7, 0, 0.7):
        ellipse(ctx, 715 + 40 * math.sin(a), CTOP - 120 - 20 * math.cos(a), 14, 30, a); fl(ctx, GREEN, 3)
    ellipse(ctx, 715, CTOP - 150, 16, 16); fl(ctx, PINK, 3)
    # fridge with the kid's drawings
    rect_r(ctx, FX0, FY0, FX1 - FX0, FLOOR - FY0, 22); fl(ctx, hx('f4fbff'), 5)
    ctx.move_to(FX0 + 6, FY0 + 200); ctx.line_to(FX1 - 6, FY0 + 200); ink(ctx, 4); ctx.stroke()
    for yy in (FY0 + 140, FY0 + 260):
        rect_r(ctx, FX0 + 18, yy, 12, 60, 6); fl(ctx, hx('d8dcf0'), 3)
    for k, (x, y, c, a) in enumerate(((FX0 + 50, FY0 + 50, hx('fff27a'), -0.1), (FX0 + 60, FY0 + 300, hx('ffd0e0'), 0.08))):
        ctx.save(); ctx.translate(x, y); ctx.rotate(a)
        ctx.rectangle(0, 0, 70, 80); fl(ctx, c, 3)
        if k == 0:   # stick-figure sun drawing
            ellipse(ctx, 35, 36, 16, 16); setc(ctx, ORANGE); ctx.fill()
        else:        # heart drawing
            heart(ctx, 35, 40, 16, RED)
        ellipse(ctx, 35, 2, 8, 8); setc(ctx, (RED, BLUE)[k]); ctx.fill()
        ctx.restore()
    # family photo frame + wall clock
    ctx.save(); ctx.translate(1290, 930); ctx.rotate(-0.04)
    rect_r(ctx, -90, -70, 180, 140, 12); fl(ctx, GOLD, 5)
    rect_r(ctx, -70, -50, 140, 100, 6); fl(ctx, hx('fff6e0'), 3)
    for k, (x, c) in enumerate(((-36, hx('dcdce8')), (0, hx('3a2420')), (34, hx('1c1a2e')))):
        ellipse(ctx, x, 6 - (8 if k == 1 else 0), 15, 15); fl(ctx, hx('f0c09c'), 2.5)
        ellipse(ctx, x, -8 - (8 if k == 1 else 0), 15, 8); setc(ctx, c); ctx.fill()
        ellipse(ctx, x, 40, 16, 18); setc(ctx, (PINK, MINT, BLUE)[k]); ctx.fill()
    heart(ctx, 60, -40, 14, RED)
    ctx.restore()
    ellipse(ctx, CLX, CLY, CLR + 12, CLR + 12); fl(ctx, hx('ff8a5c'), 5)
    clock(ctx, CLX, CLY, CLR, clock_t[0], clock_t[1])
    # cat bed + sleeping cat (right)
    ellipse(ctx, 1790, FLOOR + 40, 110, 30); fl(ctx, hx('c9b3ff'), 5)
    ellipse(ctx, 1790, FLOOR + 30, 80, 16); setc(ctx, hx('e6dcff')); ctx.fill()
    if cat_on:
        scenes111.cat(ctx, 1790, FLOOR + 40, 0.42, 1, lf, mode='sleep')
    rect_r(ctx, 1880, 1450, 100, 110, 16); fl(ctx, hx('ffd96a'), 5)
    for a in (-0.8, -0.3, 0.2, 0.7):
        ellipse(ctx, 1930 + 70 * math.sin(a), 1400 - 50 * math.cos(a), 20, 48, a); fl(ctx, GREEN, 3)


def chair(ctx, x, f_=1):
    bx = x - f_ * 110
    rect_r(ctx, bx - 18, 1180, 36, FLOOR + 10 - 1180, 10); fl(ctx, hx('c98a52'), 4)
    rect_r(ctx, bx - 40, 1170, 80, 110, 22); fl(ctx, hx('dca066'), 4)
    heart(ctx, bx, 1222, 18, PINK)


def table_front(ctx):
    rect_r(ctx, TX0, TY, TX1 - TX0, 40, 10); fl(ctx, WHITE, 5)
    # gingham drape
    ctx.save(); ctx.new_path(); ctx.move_to(TX0, TY + 20); ctx.line_to(TX1, TY + 20)
    for k in range(8, -1, -1):
        x = TX0 + k * (TX1 - TX0) / 8
        ctx.line_to(x + (TX1 - TX0) / 16, TY + 140); ctx.line_to(x, TY + 120)
    ctx.close_path(); ctx.clip_preserve(); setc(ctx, WHITE); ctx.fill()
    for k in range(-2, 20):
        ctx.rectangle(TX0 + k * 40, TY, 20, 200); setc(ctx, (1, 0.35, 0.45, 0.45)); ctx.fill()
    for j in range(5):
        ctx.rectangle(TX0 - 40, TY + 20 + j * 40, TX1 - TX0 + 80, 20); setc(ctx, (1, 0.35, 0.45, 0.45)); ctx.fill()
    ctx.restore()
    for xx in (TX0 + 40, TX1 - 70):
        rect_r(ctx, xx, TY + 130, 30, FLOOR + 20 - TY - 130, 8); fl(ctx, hx('c98a52'), 4)


# ------------------------------------------------------------------ people
SIT = dict(lhip=85, lkn=-88, rhip=80, rkn=-84)


def sit(ctx, ch, x, k, f_=1, sink=0.0, **kw):
    p = P(**dict(SIT, **kw))
    b = math.sin(_F[0] * 0.16 + x * 0.01)
    p['torso'] += 1.6 * b; p['head'] = p.get('head', 0) + 1.8 * math.sin(_F[0] * 0.12 + x * 0.02)
    d = draw_hip(ctx, x, SEAT + 6 + sink + 2.5 * b, k, f_, ch, p)
    return d, p


def stand(ctx, ch, x, k, p, f_=1, g=GND):
    p = dict(p); p['head'] = p.get('head', 0) + 1.5 * math.sin(_F[0] * 0.11 + x * 0.013)
    return draw(ctx, x, g - 186 * k, k, f_, ch, p)


def kid_table(ctx, lf, eye='happy', mouth='scream', hop=0.0, **kw):
    chair(ctx, KIDX, 1)
    a = dict(lsh=40, lel=-70, rsh=50, rel=-80, torso=2, head=0)
    a.update(kw)
    return sit(ctx, KID, KIDX, KK, 1, sink=-hop, eye=eye, mouth=mouth, **a)


def gran_at(ctx, lf, x=GRANX, f_=-1, **kw):
    a = dict(eye='happy', mouth='grin', lsh=30, lel=-40, rsh=70, rel=-60, head=-4)
    a.update(kw)
    return stand(ctx, GRAN, x, KG, P(**a), f_)


# ------------------------------------------------------------------ shot 1: hook
def hook_scene(ctx, lf):
    room(ctx, lf, clock_t=(3, 0))
    hop = 22 * abs(math.sin(lf * 0.35))
    d, p = kid_table(ctx, lf, 'happy', 'scream', hop, lsh=150 + 10 * math.sin(lf * 0.5), lel=20, rsh=150 - 10 * math.sin(lf * 0.5), rel=-20)
    g = gran_at(ctx, lf, rsh=118, rel=-20, lsh=20)
    dp = pop(lf, 4, 22)
    table_front(ctx)
    sundae(ctx, 1440, TY + 10, 6, 0.9, lf, 1.0, dp if dp < 1 else None)
    n_extra = 7 if dp >= 1 else 6
    if dp >= 1:
        pass
    ice_scoop(ctx, g['front'][0], g['front'][1] - 6, -0.5 + 0.4 * eio(dp), 0.9, full=dp <= 0)
    for k in range(3):
        sparkle(ctx, d['head'][0] - 150 + k * 40, d['head'][1] - 120 - 40 * (k % 2), 14 + 6 * math.sin(lf * 0.4 + k), YEL)
    return n_extra


def s1(ctx, f, lf=None):
    lf = f if lf is None else lf
    z = 1.5 + 0.04 * eio(pop(lf, 0, 54))
    ctx.save(); cam(ctx, 1450, 1215, z, 0, shake_at(lf, [20], 6, 8), f)
    hook_scene(ctx, lf)
    ctx.restore()
    card(ctx, 'p1', f, -6 if lf == f else f - lf - 6)
    t = 1 if lf == f else pop(lf, 0, 3)
    if lf < 20 or lf != f:
        label2(ctx, "\"NO RULES?!\"", "YESSS!!", WHITE, t, 124, col2=GOLD, y=1440)
    else:
        label(ctx, "*PLOP!*", 540, 1440, 140, PINK, 0.04, pop(lf, 20, 23))


# ------------------------------------------------------------------ shot 2: drop-off at the door
def mom_door(ctx, lf, eye='normal', mouth='open', list_up=True, x=470):
    d = stand(ctx, MOM, x, KM, P(eye=eye, mouth=mouth, lsh=20, lel=-30, rsh=80 + 10 * math.sin(lf * 0.4), rel=-90), 1)
    if list_up:
        checklist(ctx, d['front'][0] + 20, d['front'][1] - 60, 0.85, 0.1)
    return d


def s2(ctx, f):
    il = f - 60   # 0..100
    door = 1 - eio(pop(il, 62, 70))
    z = 1.42 + 0.06 * eio(pop(il, 72, 100))
    ctx.save(); cam(ctx, 760 if il < 70 else lerp(760, 860, eio(pop(il, 70, 80))), 1225, z, 0, shake_at(il, [70], 6, 12), f)
    beh = (lambda c: mom_door(c, il, 'normal', 'open' if (il // 5) % 2 else 'smile')) if il < 66 else None
    room(ctx, il + 60, door, behind_door=beh)
    # kid + Grandma inside
    if il < 72:
        g = gran_at(ctx, il, 780, -1, eye='happy', mouth='smile', lsh=20, lel=-30, rsh=40, rel=-110, head=-6)
        if 40 <= il < 72:
            halo(ctx, g, il)
        k = stand(ctx, KID, 1030, KK, P(eye='normal', mouth='flat', lsh=10, lel=-10, rsh=-10, rel=-10, head=4), -1)
    else:
        c = il - 72
        g = gran_at(ctx, il, 780, 1, eye='smug', mouth='grin', lsh=-30, lel=-40, rsh=90, rel=-60, head=6)
        lid = eio(pop(c, 4, 12))
        gasp = c >= 12
        k = stand(ctx, KID, 1090, KK, P(eye='shock' if gasp else 'normal', mouth='scream' if gasp else 'flat',
                                         lsh=150 if gasp else 10, lel=20, rsh=150 if gasp else -10, rel=-20, head=-4), -1,
                  GND - (30 * abs(math.sin(c * 0.5)) if gasp else 0))
        if gasp:
            rays(ctx, k['head'][0], k['head'][1], 120, 220, 0.1, YEL, 0.6, 10)
        jar(ctx, g['front'][0] + 40, g['front'][1] + 70, 0.72, 1, lid, 0.6 * lid)
    ctx.restore()
    if il < 30:
        label(ctx, "\"NO sugar!\"", 540, 1440, 124, WHITE, -0.03, pop(il, 2, 6))
    elif il < 46:
        label(ctx, "\"BED by 8!\"", 540, 1440, 124, MINT, 0.03, pop(il, 30, 34))
    elif il < 66:
        label2(ctx, "\"Of COURSE,", "dear!\"", WHITE, pop(il, 46, 50), 116, col2=PINK, y=1440)
    elif il < 80:
        label(ctx, "*CLICK.*", 540, 1440, 130, GOLD, -0.03, pop(il, 66, 69))
    elif il < 86:
        label(ctx, "\"...COOKIE?\"", 540, 1440, 130, GOLD, 0.03, pop(il, 76, 80))
    else:
        label(ctx, "*GASP!*", 540, 1440, 140, YEL, -0.04, pop(il, 86, 89))


# ------------------------------------------------------------------ shot 3: rule montage (Dutch tilt)
RULES = [("RULE #1:", "VEGGIES."), ("RULE #2:", "NO MESS."), ("RULE #3:", "BED BY 8.")]


def s3(ctx, f):
    il = f - 160   # 0..150
    i = int(min(2, il // 50)); c = il - 50 * i
    rot = (7, -7, 7)[i]
    hits = ([22], [20], [])[i]
    ccx, ccy, z = ((1440, 1250, 1.62), (1440, 1215, 1.45), (1500, 1110, 1.42))[i]
    ctx.save(); cam(ctx, ccx, ccy, z, rot, shake_at(c, hits, 8, 16), f)
    if i == 2:
        back = eio(pop(c, 14, 36))
        hh, mm = (8, 0) if back <= 0 else ((8 * 60 - 120 * back) // 60, (8 * 60 - 120 * back) % 60)
        tm = (int(hh), mm)
    else:
        tm = ((4, 30), (6, 0))[i]
    room(ctx, il + 160, clock_t=tm)
    if i == 0:
        swap = c >= 22
        d, p = kid_table(ctx, c, 'happy' if swap else 'glare', 'scream' if swap else 'frown',
                         18 * abs(math.sin(c * 0.4)) if swap else 0)
        g = gran_at(ctx, c, eye='smug' if swap else 'happy', mouth='grin', rsh=100 if 18 <= c < 30 else 60, rel=-30)
        table_front(ctx)
        plate(ctx, 1450, TY + 16, 1.0)
        if not swap:
            broccoli(ctx, 1450, TY - 120, 0.75)
        else:
            cupcake(ctx, 1450, TY + 8, 0.95)
            for k in range(4):
                sparkle(ctx, 1380 + k * 40, TY - 220 - 30 * (k % 2), 14 + 5 * math.sin(c * 0.5 + k), YEL)
        puff(ctx, 1450, TY - 80, pop(c, 22, 34), 1.6)
    elif i == 1:
        boom = pop(c, 20, 46)
        white = c >= 24
        d, p = kid_table(ctx, c, 'happy' if not white else 'closed', 'grin' if not white else 'scream',
                         lsh=40, lel=-80, rsh=80, rel=-120)
        g = gran_at(ctx, c, eye='happy' if not white else 'closed', mouth='grin' if not white else 'scream',
                    rsh=160 if white else 90, rel=-10 if white else -50, lsh=150 if white else 20, lel=10)
        if white:
            flour_face(ctx, d); flour_face(ctx, g)
        table_front(ctx)
        mix_bowl(ctx, 1420, TY + 10, 0.9)
        if c < 20:
            flour_bag(ctx, g['front'][0] - 20, g['front'][1] + 40, 0.8, -0.3 - 0.8 * eio(pop(c, 10, 20)))
        flour_cloud(ctx, 1420, TY - 160, boom, 1.1)
    else:
        play = 6 * math.sin(c * 0.6)
        d, p = kid_table(ctx, c, 'happy', 'grin', 0, lsh=60 + play, lel=-60, rsh=70 - play, rel=-80)
        g = gran_at(ctx, c, x=1700, eye='smug', mouth='grin', rsh=120, rel=-30, lsh=20, head=-8)
        hx0, hy0 = g['head'][0] - 1.3 * g['R'], g['head'][1] + 0.25 * g['R']
        back = eio(pop(c, 14, 36))
        hh, mm = 8 - 2 * back, 0
        a_m = math.radians(((8 * 60 - 120 * back) % 60) * 6 - 90)
        tipx, tipy = CLX + math.cos(a_m) * CLR * 0.7, CLY + math.sin(a_m) * CLR * 0.7
        tx = lerp(hx0, tipx, 0.86); ty = lerp(hy0, tipy, 0.86)
        spoon_line(ctx, hx0, hy0, tx, ty)
        ellipse(ctx, hx0, hy0, 30, 26); fl(ctx, GRAN['skin'], 4)
        table_front(ctx)
        sundae(ctx, 1440, TY + 10, 3, 0.8, c, 0.4)
        if 14 <= c < 36:
            for k in range(3):
                ctx.new_path(); ctx.arc(CLX, CLY, CLR + 30 + k * 18, -2.4 + k * 0.1, -1.0); setc(ctx, (1, 1, 1, 0.8)); ctx.set_line_width(7); ctx.stroke()
    ctx.restore()
    label2(ctx, RULES[i][0], RULES[i][1], GOLD, pop(c, 0, 4), 92, col2=WHITE, y=560)
    if i == 0:
        if c < 22:
            label(ctx, "\"...broccoli?\"", 540, 1440, 120, MINT, -0.03, pop(c, 4, 8))
        elif c < 32:
            label(ctx, "*POOF!*", 540, 1440, 140, PINK, 0.04, pop(c, 22, 25))
        else:
            label(ctx, "\"What broccoli?\"", 540, 1440, 116, WHITE, -0.03, pop(c, 32, 36))
    elif i == 1:
        if c < 20:
            label(ctx, "*stir stir...*", 540, 1440, 110, CYAN, -0.03, pop(c, 2, 6))
        elif c < 32:
            label(ctx, "*POOF!!*", 540, 1440, 150, ORANGE, 0.04, pop(c, 20, 23))
        else:
            label(ctx, "\"MORE flour!\"", 540, 1440, 124, WHITE, -0.03, pop(c, 32, 36))
    else:
        if c < 14:
            label(ctx, "\"8 o'clock...\"", 540, 1440, 116, WHITE, -0.03, pop(c, 2, 6))
        elif c < 34:
            label(ctx, "*tick tick tick*", 540, 1440, 110, CYAN, 0.03, pop(c, 14, 18))
        else:
            label2(ctx, "\"Look! It's", "only SIX!\"", WHITE, pop(c, 34, 38), 112, col2=GOLD, y=1440)


# ------------------------------------------------------------------ shot 4: the one close-up
def s4(ctx, f):
    il = f - 310   # 0..70
    z = 1.0 + 0.07 * eio(il / 70)
    ctx.set_source(vgrad(ctx, 0, 0, 0, H, [(0, hx('ff9fc4')), (1, hx('ff5fa8'))])); ctx.paint()
    ctx.save(); cam(ctx, 540, 960, z, 0, shake_at(il, [30], 6, 10), f)
    rays(ctx, 540, 1000, 200, 1100, il * 0.015, (1, 0.97, 0.75), 0.25, 16)
    rnd = random.Random(4)
    for k in range(16):
        x, y = rnd.uniform(60, 1020), rnd.uniform(520, 1550)
        if k % 3 == 0:
            heart(ctx, x, y, 16 + 4 * math.sin(il * 0.3 + k), WHITE)
        else:
            sparkle(ctx, x, y, 12 + 6 * math.sin(il * 0.2 + k), (GOLD, WHITE)[k % 2])
    # floating treats
    for k, (x, y) in enumerate(((200, 700), (880, 760), (190, 1300), (900, 1260))):
        yy = y + 20 * math.sin(il * 0.12 + k)
        if k % 2 == 0:
            cookie(ctx, x, yy, 56, 0.6 if k == 2 else 0, 0.3 * k)
        else:
            cupcake(ctx, x, yy + 70, 0.7)
    Rt = 200
    jig = 4 * math.sin(il * 0.6)
    p = P(eye='happy', mouth='scream', head=0)
    face(ctx, KID, p, 540, 1000, Rt, math.radians(jig), 1)
    smudge(ctx, (540, 1000), Rt, 1)
    ctx.restore()
    label(ctx, "\"I LOVE...", 540, 1440, 120, WHITE, -0.03, pop(il, 3, 7))
    if il >= 30:
        label(ctx, "GRANDMA'S HOUSE!!\"", 540, 1550, 104, GOLD, 0.03, pop(il, 30, 34))


# ------------------------------------------------------------------ shot 5: pick-up -> twist
def rocker(ctx, x, lf, ang):
    """rocking chair with Grandma, cat on her lap, tea"""
    ctx.save(); ctx.translate(x, FLOOR + 30); ctx.rotate(ang); ctx.translate(-x, -(FLOOR + 30))
    ctx.new_path(); ctx.arc(x, FLOOR - 560, 590, math.pi * 0.36, math.pi * 0.64); ink(ctx, 26); ctx.stroke()
    ctx.new_path(); ctx.arc(x, FLOOR - 560, 590, math.pi * 0.36, math.pi * 0.64); setc(ctx, hx('c98a52')); ctx.set_line_width(16); ctx.stroke()
    for xx in (x - 120, x + 90):
        rect_r(ctx, xx, SEAT, 26, FLOOR + 30 - SEAT, 8); fl(ctx, hx('c98a52'), 4)
    bx = x + 110
    rect_r(ctx, bx - 20, 1100, 40, SEAT + 30 - 1100, 10); fl(ctx, hx('c98a52'), 4)
    rect_r(ctx, bx - 60, 1090, 120, 330, 40); fl(ctx, hx('dca066'), 4)
    rect_r(ctx, bx - 44, 1150, 88, 230, 30); fl(ctx, hx('ffb3cf'), 3)
    heart(ctx, bx, 1240, 22, WHITE)
    d, p = sit(ctx, GRAN, x, KG, -1, eye='closed', mouth='smile', lsh=40, lel=-90, rsh=60, rel=-110, torso=-8, head=-6)
    scenes111.cat(ctx, x - 30, SEAT - 10, 0.5, -1, lf, mode='sleep')
    ctx.restore()
    return d


def s5(ctx, f):
    lf = f - 380
    if lf >= 250:
        return s1(ctx, f, f - 630)
    if lf < 120:   # at the door
        door = eio(pop(lf, 6, 14))
        z = 1.42
        ctx.save(); cam(ctx, 745, 1225, z, 0, shake_at(lf, [0, 62], 8, 14), f)
        mom_hold = lf >= 62
        beh = None
        if door > 0:
            if not mom_hold:
                beh = lambda c: mom_door(c, lf, 'normal', 'smile', False, x=430)
            else:
                def beh(c):
                    jx = 9 * math.sin(lf * 2.7); jy = 7 * math.cos(lf * 3.3)
                    d = stand(c, MOM, 430, KM, P(eye='shock', mouth='wavy', lsh=80, lel=-60, rsh=90, rel=-70, torso=-4), 1)
                    if lf >= 84:
                        twitch(c, d['head'][0] + d['R'] * 0.6, d['head'][1] - d['R'] * 0.9, lf, 0.9)
                        sweat(c, d['head'][0] - d['R'] * 1.0, d['head'][1] - d['R'] * 0.4, lf, 0.8)
        dclose = eio(pop(lf, 108, 114))
        room(ctx, lf + 380, door * (1 - dclose), behind_door=beh if dclose < 1 else None)
        wave = lf >= 96
        g = gran_at(ctx, lf, 720 if not mom_hold else 840, -1, eye='happy', mouth='smile' if not wave else 'grin', lsh=20, lel=-30,
                    rsh=130 + (25 * math.sin(lf * 0.6) if wave else 0), rel=-30 if wave else -110, head=-6)
        if lf >= 20:
            halo(ctx, g, lf)
        if not mom_hold:   # kid zooming around the kitchen like a rocket
            u = math.sin(lf * 0.55)
            kx = lerp(960, 1070, 0.5 + 0.5 * u)
            hop = 100 * abs(math.sin(lf * 0.4))
            dirx = 1 if math.cos(lf * 0.55) > 0 else -1
            k = stand(ctx, KID, kx, KK, P(eye='happy', mouth='scream', lsh=160, lel=20, rsh=150, rel=-20, lhip=-20, rhip=20,
                                          torso=10 * dirx, head=-4), dirx, GND - hop)
            smudge(ctx, k['head'], k['R'], dirx)
            speed_lines(ctx, kx, k['head'][1] + 120, dirx, 6, 200, lf // 3)
        elif lf < 70:
            speed_lines(ctx, 700, 1240, -1, 8, 300, 3)
        if mom_hold and dclose < 1:
            jx = 9 * math.sin(lf * 2.7); jy = 7 * math.cos(lf * 3.3)
            k = stand(ctx, KID, 610 + jx, KK, P(eye='shock', mouth='scream', lsh=160 + 20 * math.sin(lf * 2), lel=20,
                                     rsh=150 - 20 * math.sin(lf * 2.2), rel=-20, lhip=-20, rhip=20, head=4 * math.sin(lf * 3)),
                      -1, GND - 110 + jy)
            smudge(ctx, k['head'], k['R'], -1)
            for hy in (k['head'][1] + k['R'] * 2.0, k['head'][1] + k['R'] * 2.4):
                ellipse(ctx, k['head'][0] + 70, hy, 26, 20); fl(ctx, MOM['skin'], 4)
            for q in range(4):
                a = -0.5 + q * 0.33 + 3.14 * (q % 2)
                ctx.move_to(k['head'][0] + math.cos(a) * k['R'] * 1.3, k['head'][1] + math.sin(a) * k['R'] * 1.3)
                ctx.line_to(k['head'][0] + math.cos(a) * k['R'] * 1.7, k['head'][1] + math.sin(a) * k['R'] * 1.7)
            ink(ctx, 6); ctx.stroke()
        ctx.restore()
        if lf < 22:
            label(ctx, "*DING-DONG!*", 540, 1440, 130, GOLD, -0.03, pop(lf, 0, 3))
        elif lf < 62:
            label2(ctx, "\"He was an", "ANGEL!\"", WHITE, pop(lf, 22, 26), 120, col2=GOLD, y=1440)
        elif lf < 84:
            label(ctx, "\"MOM! MOM! MOM!\"", 540, 1440, 116, CYAN, 0.03, pop(lf, 62, 65))
        elif lf < 98:
            label(ctx, "\"...NO sugar?!\"", 540, 1440, 124, WHITE, -0.03, pop(lf, 84, 88))
        elif lf < 108:
            label(ctx, "\"BYE-BYE!\"", 540, 1440, 130, PINK, 0.03, pop(lf, 98, 101))
        else:
            label(ctx, "*SLAM!*", 540, 1440, 150, ORANGE, -0.04, pop(lf, 108, 111))
        return
    # 120..250: Grandma in her rocking chair -> phone
    il = lf - 120
    z = 1.55 - 0.06 * eio(il / 130)
    ctx.save(); cam(ctx, 1440, 1235, z, 0, 0, f)
    room(ctx, lf + 380, 0, table=False, clock_t=(8, 5), cat_on=False)
    ang = 0.06 * math.sin(il * 0.13)
    d = rocker(ctx, 1460, il, ang)
    if il < 70:
        mug(ctx, d['front'][0] + 10, d['front'][1] - 10, 1.1, il, 1.0, MINT)
        zz = 0
    else:
        ph = eio(pop(il, 70, 78))
        phone(ctx, d['back'][0] - 10, d['back'][1] - 40, 0.3, 1.0, 0.0, il)
        mug(ctx, d['front'][0] + 10, d['front'][1] - 10, 1.1, il, 1.0, MINT)
        if il >= 80:
            heart(ctx, d['head'][0] - 170, d['head'][1] - 120 - (il - 80) * 2, 22, PINK)
            heart(ctx, d['head'][0] + 140, d['head'][1] - 160 - (il - 80) * 2.5, 18, RED)
    for k in range(3):
        sparkle(ctx, 1300 + k * 160, 1000 + 40 * (k % 2), 14 + 5 * math.sin(il * 0.3 + k), YEL)
    ctx.restore()
    card(ctx, 'p2', il, 4)
    if il < 30:
        label(ctx, "*creak... creak...*", 540, 1460, 104, CYAN, -0.03, pop(il, 2, 6))
    elif il < 70:
        label(ctx, "\"...ahhh. PEACE.\"", 540, 1460, 120, WHITE, 0.03, pop(il, 30, 34))
    else:
        label2(ctx, "\"Same time", "NEXT week?\"", WHITE, pop(il, 76, 80), 116, col2=PINK, y=1440)


SHOTS = [(0, s1), (60, s2), (160, s3), (310, s4), (380, s5)]
CUTS = (60, 160, 210, 260, 310, 380, 500, 630)


def render1(f):
    import sketch
    _F[0] = f
    sketch.BOIL[0] = int(f) // 4
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    ctx = cairo.Context(s)
    fn = [fn for st, fn in SHOTS if st <= f][-1]
    fn(ctx, f)
    g = cairo.RadialGradient(W / 2, H / 2, 600, W / 2, H / 2, 1250)
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0.1, 0.05, 0.15, 0.14)
    ctx.set_source(g); ctx.paint()
    for c in CUTS:
        if c <= f < c + 3:
            ctx.rectangle(0, 0, W, H); setc(ctx, (1, 1, 1, 0.22 * (1 - (f - c) / 3))); ctx.fill()
    sketch.paper(s)
    return s


CUTSET = set(CUTS) | {s_ for s_, _ in SHOTS}


def render(f):
    """2-sub-frame temporal blend (soft motion blur) except on hard cuts"""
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
                              "-i", "out/grandmas_house_audio.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-profile:v", "high", "-level", "4.2",
                              "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-g", "30", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                              "-shortest", "-movflags", "+faststart", sys.argv[2]], stdin=subprocess.PIPE)
        for f in range(N):
            p.stdin.write(bytes(render(f).get_data()))
        p.stdin.close(); p.wait()
