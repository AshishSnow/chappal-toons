"""'MEETING SANTA'. Original, general-audience comedy short, 22s (Christmas season, early December).
Hook:   mall Santa's-workshop set (big red throne, tree, presents, candy-cane rope line, WORKSHOP sign):
        the kid FROZEN on Santa's lap, giant list dangling to the floor, sweat drops -> "...uh..."
        + caption 'MEETING SANTA:'.
Beat 1: 'IN LINE:' the kid at the rope, smug "I practiced for WEEKS." -> unrolls the list *FWOOOP* it rolls
        across the floor "237 THINGS."
Beat 2: 'YOUR TURN!' low angle: Santa *HO HO HO!* -> kid on the lap, Santa: "And what would YOU like?"
        -> photo *FLASH!* the kid freezes solid.
Close-up (the one face shot): sweaty kid "I... want..." -> "...a SPOON."
Twist:  Dad leans in "Move over, buddy." -> plops onto Santa's lap *CREAK!* -> PLOT TWIST: DAD BROUGHT HIS
        OWN LIST. -> "#1: a NEW GRILL." / "#2: a NAP." Santa sweating -> wide: kid with a spoon, deadpan
        "He does this EVERY year." -> hook loop."""
from eng3 import *
import doodle, sys, subprocess, random, os
from doodle import INK, fl, ink, draw, draw_hip
from scenes6 import pop, sparkle, shake_at
from scenes32 import label, rect_r, face, rays
from scenes48 import label2
from scenes58 import sweat, twitch
from scenes86 import xtree, star
from scenes124 import gift
import scenes13
from scenes13 import card as _card13

_F = [0.0]


def cam(ctx, cx, cy, z, rot=0, shake=0, f=0, sx=W / 2, sy=H / 2):
    t = _F[0]
    if cy > 1000:
        cy += 120     # keep the floor + unrolled lists above the bottom labels
    dx = 5 * math.sin(t * 0.045) + shake * 0.55 * (math.sin(t * 2.3) + math.sin(t * 3.9 + 1.3))
    dy = 4 * math.sin(t * 0.06 + 2) + shake * 0.55 * (math.sin(t * 2.9 + 0.7) + math.sin(t * 4.3))
    rr = rot + 0.25 * math.sin(t * 0.035)
    ctx.translate(sx + dx, sy + dy); ctx.rotate(math.radians(rr)); ctx.scale(z, z); ctx.translate(-cx, -cy)


def eio(t):
    return 0.5 - 0.5 * math.cos(math.pi * clamp(t))


RED = hx('ff3b5c'); PINK = hx('ff5fa8'); ORANGE = hx('ff8a1f'); PURPLE = hx('8a3cff'); GREEN = hx('22b45a')
BLUE = hx('1f8bff'); YEL = hx('fff27a'); GOLD = hx('ffc93c'); WHITE = (1, 1, 1); CYAN = hx('7fe3ff'); MINT = hx('3fd6a0')
SRED = hx('e8323f')
KID = dict(doodle.BOY, hood=False, shades=False, shirt=hx('22b45a'), pants=hx('3d7bff'))
DAD = dict(doodle.DAD, shirt=hx('ff8a1f'), pants=hx('34477e'), sleeve=1.0)
SANTA = dict(skin=hx('f6c9a8'), hair=hx('f4f4f4'), hairstyle='uncle', shirt=SRED, pants=SRED, shoes=hx('2a2026'),
             moustache=hx('fbfbfb'), sleeve=1.0)
N = 660
FLOOR = 1560
GND = 1590
THX = 1320                # throne centre x
SEAT = 1395               # Santa's hip height
KS, KK, KD = 1.12, 0.78, 0.98
SIT = dict(lhip=85, lkn=-88, rhip=80, rkn=-84)

CAPS = {'p1': [[("MEETING ", OUT), ("SANTA:", RED)]],
        'p2': [[("PLOT TWIST:", RED)], [("DAD BROUGHT ", OUT), ("HIS OWN LIST.", ORANGE)]]}
scenes13.CAPS = CAPS
card = _card13


# ------------------------------------------------------------------ set
def snowflake(ctx, x, y, r, a=0.0, col=(1, 1, 1, 0.55)):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a)
    for k in range(3):
        ctx.rotate(math.pi / 3)
        ctx.move_to(-r, 0); ctx.line_to(r, 0)
        for s_ in (-1, 1):
            ctx.move_to(s_ * r * 0.55, 0); ctx.line_to(s_ * r * 0.8, r * 0.22)
            ctx.move_to(s_ * r * 0.55, 0); ctx.line_to(s_ * r * 0.8, -r * 0.22)
    setc(ctx, col); ctx.set_line_width(max(3, r * 0.14)); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    ctx.restore()


def bulbs(ctx, x0, x1, y, sag, lf, n=14):
    ctx.new_path(); ctx.move_to(x0, y)
    ctx.curve_to(x0 + (x1 - x0) * 0.3, y + sag, x0 + (x1 - x0) * 0.7, y + sag, x1, y); ink(ctx, 4); ctx.stroke()
    cols = (RED, GOLD, BLUE, GREEN, PINK)
    for i in range(n):
        t = (i + 0.5) / n
        bx = (1 - t) ** 3 * x0 + 3 * (1 - t) ** 2 * t * (x0 + (x1 - x0) * 0.3) + 3 * (1 - t) * t * t * (x0 + (x1 - x0) * 0.7) + t ** 3 * x1
        by = y + 3 * (1 - t) * t * sag + 14
        on = (int(lf // 8) + i) % 3 != 0
        c = cols[i % 5]
        if on:
            ellipse(ctx, bx, by, 26, 26); setc(ctx, c + (0.25,)); ctx.fill()
        ellipse(ctx, bx, by, 11, 15); fl(ctx, c if on else dark(c, 0.7), 3)


def candy_post(ctx, x, h=230):
    rect_r(ctx, x - 16, FLOOR - h, 32, h, 10); fl(ctx, WHITE, 4)
    ctx.save(); rect_r(ctx, x - 16, FLOOR - h, 32, h, 10); ctx.clip()
    for k in range(-2, int(h / 40) + 2):
        yy = FLOOR - h + k * 40
        poly(ctx, [(x - 20, yy), (x + 20, yy - 24), (x + 20, yy - 8), (x - 20, yy + 16)]); setc(ctx, RED); ctx.fill()
    ctx.restore()
    rect_r(ctx, x - 16, FLOOR - h, 32, h, 10); ink(ctx, 4); ctx.stroke()
    ellipse(ctx, x, FLOOR - h - 8, 22, 22); fl(ctx, GOLD, 4)
    ellipse(ctx, x, FLOOR + 4, 44, 12); fl(ctx, hx('caa04a'), 4)


def rope(ctx, x0, x1, y):
    ctx.new_path(); ctx.move_to(x0, y); ctx.curve_to(x0 + 60, y + 70, x1 - 60, y + 70, x1, y)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    setc(ctx, INK); ctx.set_line_width(22); ctx.stroke_preserve(); setc(ctx, hx('c8203a')); ctx.set_line_width(14); ctx.stroke()


def throne(ctx, x=THX):
    """big red velvet chair: back + seat (drawn behind Santa)"""
    ctx.new_path(); ctx.move_to(x - 230, SEAT + 40); ctx.line_to(x - 230, 1020)
    ctx.curve_to(x - 230, 860, x - 120, 820, x, 860); ctx.curve_to(x + 120, 820, x + 230, 860, x + 230, 1020)
    ctx.line_to(x + 230, SEAT + 40); ctx.close_path(); fl(ctx, GOLD, 6)
    ctx.new_path(); ctx.move_to(x - 195, SEAT + 20); ctx.line_to(x - 195, 1030)
    ctx.curve_to(x - 195, 900, x - 110, 870, x, 905); ctx.curve_to(x + 110, 870, x + 195, 900, x + 195, 1030)
    ctx.line_to(x + 195, SEAT + 20); ctx.close_path(); fl(ctx, hx('c41e3a'), 4)
    for bx, by in ((x - 100, 1010), (x + 100, 1010), (x, 960), (x - 100, 1150), (x + 100, 1150), (x, 1100), (x, 1240)):
        ellipse(ctx, bx, by, 9, 9); fl(ctx, GOLD, 2)
    star(ctx, x, 835, 34, 0.0, glow=False)
    # legs + seat base
    for lx in (x - 210, x + 190):
        rect_r(ctx, lx, SEAT + 60, 22, FLOOR - SEAT - 50, 6); fl(ctx, GOLD, 4)
    rect_r(ctx, x - 250, SEAT + 20, 500, 70, 22); fl(ctx, hx('c41e3a'), 5)
    ctx.new_path(); ctx.move_to(x - 240, SEAT + 30); ctx.line_to(x + 240, SEAT + 30); setc(ctx, GOLD); ctx.set_line_width(6); ctx.stroke()


def throne_arm(ctx, x=THX):
    rect_r(ctx, x + 160, SEAT - 90, 110, 120, 30); fl(ctx, hx('c41e3a'), 5)
    ellipse(ctx, x + 215, SEAT - 90, 62, 26); fl(ctx, GOLD, 4)


def snowman(ctx, x, lf):
    for (dy, r) in ((-80, 95), (-235, 72), (-355, 52)):
        ellipse(ctx, x, FLOOR + dy, r, r * 0.95); fl(ctx, WHITE, 5)
    ellipse(ctx, x - 18, FLOOR - 365, 7, 9); setc(ctx, INK); ctx.fill()
    ellipse(ctx, x + 18, FLOOR - 365, 7, 9); setc(ctx, INK); ctx.fill()
    poly(ctx, [(x, FLOOR - 350), (x + 50, FLOOR - 342), (x, FLOOR - 336)]); fl(ctx, ORANGE, 3)
    for k in range(3):
        ellipse(ctx, x, FLOOR - 270 + k * 34, 7, 7); setc(ctx, INK); ctx.fill()
    rect_r(ctx, x - 70, FLOOR - 300, 140, 26, 12); fl(ctx, RED, 4)
    rect_r(ctx, x - 44, FLOOR - 470, 88, 70, 6); fl(ctx, hx('2a2a3a'), 4)
    rect_r(ctx, x - 64, FLOOR - 410, 128, 16, 6); fl(ctx, hx('2a2a3a'), 4)


def sign(ctx, lf):
    x, y = 1180, 640
    ctx.save(); ctx.translate(x, y); ctx.rotate(-0.02 + 0.01 * math.sin(lf * 0.05))
    for sx_ in (-300, 300):
        ctx.move_to(sx_, -170); ctx.line_to(sx_ * 0.9, -60)
    ink(ctx, 4); ctx.stroke()
    rect_r(ctx, -420, -70, 840, 150, 26); fl(ctx, hx('a8642e'), 6)
    rect_r(ctx, -395, -48, 790, 106, 18); fl(ctx, hx('c98450'), 3)
    text(ctx, "SANTA'S WORKSHOP", 0, 30, 76, WHITE, ow=8, shadow=False)
    for sx_ in (-430, 430):        # snow caps
        pass
    ctx.new_path(); ctx.move_to(-420, -60)
    for i in range(9):
        ctx.curve_to(-420 + i * 93 + 20, -100, -420 + i * 93 + 70, -100, -420 + (i + 1) * 93, -62)
    ctx.line_to(420, -40); ctx.line_to(-420, -40); ctx.close_path(); fl(ctx, WHITE, 4)
    ctx.restore()


def scroll(ctx, hx_, hy, length, col=hx('fff6d6'), roll_x=None, unrolled=0.0, seed=1, w=110, ang=0.0):
    """long wish list hanging from a hand: strip down to the floor, then (optionally) rolled out along it"""
    ctx.save(); ctx.translate(hx_, hy); ctx.rotate(ang)
    drop = min(length, FLOOR - hy + 10)
    rect_r(ctx, -w / 2, 0, w, drop, 6); fl(ctx, col, 4)
    rnd = random.Random(seed)
    for k in range(int(drop / 26)):
        yy = 30 + k * 26
        if yy > drop - 10:
            break
        ctx.move_to(-w / 2 + 14, yy); ctx.line_to(-w / 2 + 14 + rnd.uniform(0.4, 0.85) * (w - 28), yy)
    setc(ctx, hx('6a7bd0')); ctx.set_line_width(4); ctx.stroke()
    ellipse(ctx, 0, 0, w / 2 + 10, 16); fl(ctx, dark(col, 0.9), 4)        # top roll in the hand
    ctx.restore()
    if abs(unrolled) > 1:
        ex = hx_ + unrolled
        ctx.rectangle(min(hx_, ex), FLOOR - 4, abs(ex - hx_), 52); fl(ctx, col, 4)
        for k in range(int(abs(ex - hx_) / 30)):
            xx = hx_ + (1 if ex > hx_ else -1) * (20 + k * 30)
            ctx.move_to(xx, FLOOR + 8); ctx.line_to(xx, FLOOR + 36)
        setc(ctx, hx('6a7bd0')); ctx.set_line_width(3); ctx.stroke()
        ellipse(ctx, ex, FLOOR + 14, 40, 40); fl(ctx, dark(col, 0.92), 4)
        ellipse(ctx, ex, FLOOR + 14, 15, 15); ink(ctx, 3); ctx.stroke()


def spoon(ctx, x, y, a=-0.4, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    rect_r(ctx, -7, -10, 14, 120, 7); fl(ctx, hx('d8dde8'), 4)
    ellipse(ctx, 0, -40, 30, 42); fl(ctx, hx('e8ecf4'), 4)
    ellipse(ctx, -8, -50, 8, 14); setc(ctx, (1, 1, 1, 0.8)); ctx.fill()
    ctx.restore()


def candy_cane(ctx, x, y, a=0.0, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    ctx.new_path(); ctx.move_to(0, 110); ctx.line_to(0, 0); ctx.arc(-30, 0, 30, 0, math.pi)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    setc(ctx, INK); ctx.set_line_width(28); ctx.stroke_preserve(); setc(ctx, WHITE); ctx.set_line_width(20); ctx.stroke_preserve()
    ctx.set_dash([12, 12]); setc(ctx, RED); ctx.stroke(); ctx.set_dash([])
    ctx.restore()


def room(ctx, lf):
    ctx.set_source(vgrad(ctx, 0, 300, 0, FLOOR, [(0, hx('2f4fc8')), (1, hx('6e86ff'))]))
    ctx.rectangle(-3000, -2000, 9000, 6000); ctx.fill()
    rnd = random.Random(125)
    for k in range(70):
        snowflake(ctx, rnd.uniform(-300, 2600), rnd.uniform(250, FLOOR - 200), rnd.uniform(14, 30), rnd.uniform(0, 1) + lf * 0.004)
    # window to the mall with falling 'snow' dots
    bulbs(ctx, 160, 2200, 330, 140, lf, 22)
    sign(ctx, lf)
    # framed 'NICE LIST' poster
    ctx.save(); ctx.translate(1960, 900); ctx.rotate(0.04)
    rect_r(ctx, -120, -150, 240, 300, 10); fl(ctx, GOLD, 6)
    rect_r(ctx, -98, -128, 196, 256, 6); fl(ctx, hx('fff6d6'), 3)
    text(ctx, "NICE", 0, -70, 50, GREEN, ow=0, shadow=False)
    text(ctx, "LIST", 0, -20, 50, RED, ow=0, shadow=False)
    for k in range(4):
        ctx.move_to(-70, 20 + k * 26); ctx.line_to(60 - 20 * (k % 2), 20 + k * 26)
    setc(ctx, hx('6a7bd0')); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()
    # floor: mall tiles + red carpet + snow drifts
    ctx.rectangle(-3000, FLOOR, 9000, 3000); setc(ctx, hx('e8d8c8')); ctx.fill()
    for k in range(-10, 40):
        ctx.move_to(k * 170, FLOOR); ctx.line_to(k * 170 - 160, FLOOR + 600)
    setc(ctx, hx('d4c0ac')); ctx.set_line_width(4); ctx.stroke()
    poly(ctx, [(THX - 520, FLOOR), (THX + 420, FLOOR), (THX + 600, FLOOR + 500), (THX - 760, FLOOR + 500)]); fl(ctx, hx('d9283f'), 5)
    ctx.move_to(-3000, FLOOR); ctx.line_to(6000, FLOOR); ink(ctx, 6); ctx.stroke()
    for sx_, sw in ((-200, 380), (700, 260), (1820, 420), (2350, 300)):
        ctx.new_path(); ctx.move_to(sx_ - sw, FLOOR + 6); ctx.curve_to(sx_ - sw * 0.5, FLOOR - 90, sx_ + sw * 0.5, FLOOR - 90, sx_ + sw, FLOOR + 6)
        ctx.close_path(); fl(ctx, WHITE, 5)
    xtree(ctx, 470, FLOOR + 10, 820, 0.66, lf=lf, deco=1.0)
    star(ctx, 470, FLOOR - 820, 46, 0.1 * math.sin(lf * 0.1))
    snowman(ctx, 2020, lf)
    throne(ctx)
    gift(ctx, THX + 360, FLOOR - 60, 170, 120, PURPLE, GOLD)
    gift(ctx, THX + 520, FLOOR - 50, 130, 100, GREEN, RED)
    gift(ctx, THX + 430, FLOOR - 190, 110, 90, BLUE, WHITE)
    gift(ctx, 700, FLOOR - 50, 130, 100, PINK, WHITE)


def queue_rope(ctx):
    candy_post(ctx, 300); candy_post(ctx, 760)
    rope(ctx, 300, 760, FLOOR - 225)


# ------------------------------------------------------------------ characters
def santa_bits(ctx, d, f_, lf, hat_wob=0.0):
    """beard + hat drawn on top of the head returned by draw()"""
    (hxp, hyp), R = d['head'], d['R']
    ctx.save(); ctx.translate(hxp, hyp); ctx.scale(f_, 1)
    lw = max(3, R * 0.04)
    tx = R * 0.12
    # beard: fluffy cloud under the mouth
    ctx.new_path(); ctx.move_to(-R * 0.98, -R * 0.05)
    ctx.curve_to(-R * 0.9, R * 0.5, -R * 0.4, R * 0.7, tx, R * 0.66)
    ctx.curve_to(R * 0.6, R * 0.7, R * 0.95, R * 0.5, R * 1.0, -R * 0.05)
    ctx.curve_to(R * 1.15, R * 0.6, R * 0.9, R * 1.2, R * 0.5, R * 1.35)
    ctx.curve_to(R * 0.3, R * 1.65, -R * 0.2, R * 1.7, -R * 0.45, R * 1.4)
    ctx.curve_to(-R * 0.95, R * 1.25, -R * 1.15, R * 0.6, -R * 0.98, -R * 0.05)
    ctx.close_path(); fl(ctx, hx('fbfbfb'), lw)
    for k in range(5):
        ctx.new_path(); ctx.arc(-R * 0.6 + k * R * 0.3, R * 1.0 + 0.12 * R * (k % 2), R * 0.14, 0.3, 2.6); ink(ctx, lw * 0.5); ctx.stroke()
    # hat: red cone flopping to the back, white trim + pompom
    w = math.sin(lf * 0.12) * 0.08 + hat_wob
    ctx.new_path(); ctx.move_to(-R * 1.02, -R * 0.62)
    ctx.curve_to(-R * 0.9, -R * 1.5, -R * 0.4, -R * 1.85, -R * (0.9 + w), -R * 1.55)
    ctx.curve_to(-R * (1.2 + w), -R * 1.4, -R * (1.35 + w), -R * 1.05, -R * (1.4 + w), -R * 0.95)
    ctx.curve_to(-R * 1.0, -R * 1.3, -R * 0.3, -R * 1.9, R * 0.3, -R * 1.5)
    ctx.curve_to(R * 0.75, -R * 1.25, R * 0.98, -R * 0.95, R * 1.02, -R * 0.62)
    ctx.close_path(); fl(ctx, SRED, lw)
    rect_r(ctx, -R * 1.12, -R * 0.82, R * 2.24, R * 0.32, R * 0.16); fl(ctx, hx('fbfbfb'), lw)
    ellipse(ctx, -R * (1.42 + w), -R * 0.9, R * 0.2, R * 0.2); fl(ctx, hx('fbfbfb'), lw)
    ctx.restore()


def santa(ctx, lf, eye='happy', mouth='grin', squash=0.0, **kw):
    q = dict(SIT, lsh=40, lel=-60, rsh=-20, rel=-30, eye=eye, mouth=mouth, torso=-4, head=-4)
    q.update(kw)
    p = P(**q)
    b = math.sin(lf * 0.14)
    p['torso'] += 1.5 * b - 10 * squash
    d = draw_hip(ctx, THX + 30, SEAT + 2 * b + 20 * squash, KS, -1, SANTA, p)
    santa_bits(ctx, d, -1, lf)
    # black belt + gold buckle on the tummy
    hx_, hy_ = d['head']; R = d['R']
    by = SEAT - 70 + 20 * squash
    rect_r(ctx, THX + 30 - 110, by - 16, 200, 32, 8); fl(ctx, hx('2a2026'), 4)
    rect_r(ctx, THX + 30 - 36, by - 22, 50, 44, 6); fl(ctx, GOLD, 4)
    return d


def stand(ctx, ch, x, k, p, f_=1, g=GND):
    p = dict(p); p['head'] = p.get('head', 0) + 1.5 * math.sin(_F[0] * 0.11 + x * 0.013)
    return draw(ctx, x, g - 186 * k, k, f_, ch, p)


LAPX, LAPY = THX - 115, SEAT - 22


def kid_lap(ctx, lf, eye='shock', mouth='flat', list_on=True, x=LAPX, **kw):
    q = dict(SIT, lsh=20, lel=-30, rsh=35, rel=-60, eye=eye, mouth=mouth, torso=-2)
    q.update(kw)
    d = draw_hip(ctx, x, LAPY, KK, -1, KID, P(**q))
    if list_on:
        fx, fy = d['front']
        scroll(ctx, fx - 10, fy - 6, 900, seed=3, unrolled=-330)
    return d


def dad_lap(ctx, lf, eye='happy', mouth='grin', read=True, roll=0.0):
    j = math.sin(lf * 0.2)
    q = dict(SIT, lsh=110, lel=-40, rsh=118, rel=-50, eye=eye, mouth=mouth, torso=2 + 2 * j, head=-4)
    d = draw_hip(ctx, THX - 175, SEAT - 30, KD, -1, DAD, P(**q))
    if read:
        fx, fy = d['front']
        scroll(ctx, fx - 40, fy - 40, 2000, col=hx('dff3ff'), seed=9, w=150, ang=0.0, unrolled=-roll)
    return d


# ------------------------------------------------------------------ shot 1: hook
def hook_scene(ctx, lf):
    room(ctx, lf)
    santa(ctx, lf, 'happy', 'grin', rsh=-40, rel=-80, lsh=60, lel=-80, head=-10)
    k = kid_lap(ctx, lf)
    throne_arm(ctx)
    sweat(ctx, k['head'][0] + k['R'] * 1.0, k['head'][1] - k['R'] * 0.5, lf, 0.8)
    sweat(ctx, k['head'][0] - k['R'] * 1.05, k['head'][1] - k['R'] * 0.2, lf + 20, 0.6)
    return k


def s1(ctx, f, lf=None):
    lf = f if lf is None else lf
    z = 1.14 + 0.05 * eio(pop(lf, 0, 54))
    ty = 190 if os.environ.get('THUMB') else 0
    ctx.save(); cam(ctx, THX - 70, 1190 - ty, z, 0, shake_at(lf, [0], 6, 8), f)
    hook_scene(ctx, lf)
    ctx.restore()
    card(ctx, 'p1', f, -6 if lf == f else f - lf - 6)
    t = 1 if lf == f else pop(lf, 0, 3)
    label(ctx, "\"...uh...\"", 540, 1460, 140, WHITE, -0.03, t)


# ------------------------------------------------------------------ shot 2: in line, the list
def s2(ctx, f):
    il = f - 60   # 0..110
    z = 1.05 + 0.08 * eio(il / 110)
    ctx.save(); cam(ctx, 900, 1180, z, -1.5, shake_at(il, [56], 5, 8), f)
    room(ctx, f)
    santa(ctx, f, 'happy', 'grin', rsh=150, rel=-30)      # waving in the background
    throne_arm(ctx)
    queue_rope(ctx)
    unroll = 0 if il < 55 else 900 * eio(pop(il, 55, 75))
    p = P(eye='smug' if il < 55 else 'happy', mouth='grin', rsh=100 if il >= 55 else 60, rel=-30, lsh=20, lel=-40, head=6, torso=4)
    k = stand(ctx, KID, 600, 1.0, p, 1)
    fx, fy = k['front']
    if il < 55:
        ctx.save(); ctx.translate(fx + 10, fy - 30); ctx.rotate(0.3)
        rect_r(ctx, -24, -70, 48, 140, 16); fl(ctx, hx('fff6d6'), 4)      # rolled-up list
        ctx.rectangle(-26, -10, 52, 16); fl(ctx, RED, 3)
        ctx.restore()
    else:
        scroll(ctx, fx + 10, fy - 10, 900, seed=3, unrolled=unroll)
    ctx.restore()
    label(ctx, "IN LINE:", 540, 560, 100, GOLD, -0.03, pop(il, 0, 4))
    if il < 55:
        label2(ctx, "\"I practiced", "for WEEKS.\"", WHITE, pop(il, 4, 8), 112, col2=GOLD, y=1440)
    elif il < 78:
        label(ctx, "*FWOOOOP!*", 540, 1460, 140, ORANGE, 0.04, pop(il, 56, 59))
    else:
        label(ctx, "\"237 THINGS.\"", 540, 1460, 150, GOLD, -0.03, pop(il, 78, 82))


# ------------------------------------------------------------------ shot 3: your turn -> lap -> flash
def s3(ctx, f):
    il = f - 170   # 0..130
    if il < 45:    # low angle: Santa looms, HO HO HO
        z = 1.2 + 0.1 * eio(il / 45)
        j = math.sin(il * 0.6)
        ctx.save(); cam(ctx, THX - 140, 1150, z, 3, shake_at(il, [6, 16, 26], 5, 8), f)
        room(ctx, f)
        santa(ctx, il, 'closed', 'open' if j > 0 else 'grin', rsh=160, rel=-20, lsh=150, lel=-20, head=-12)
        throne_arm(ctx)
        k = stand(ctx, KID, THX - 330, 0.9, P(eye='shock', mouth='scream' if il > 14 else 'flat', rsh=40, rel=-60, lsh=50, lel=-40, torso=-6,
                                                  head=-8), 1)
        fx, fy = k['front']
        scroll(ctx, fx + 6, fy - 8, 900, seed=3)
        ctx.restore()
        label(ctx, "YOUR TURN!", 540, 560, 100, GOLD, -0.03, pop(il, 0, 4))
        label(ctx, "*HO HO HO!*", 540, 1460, 150, RED, 0.04 * j, pop(il, 4, 7))
        return
    if il < 85:    # on the lap: the question
        c = il - 45
        z = 1.2 + 0.1 * eio(c / 40)
        ctx.save(); cam(ctx, THX - 60, 1180, z, -1, 0, f)
        room(ctx, f)
        santa(ctx, c, 'normal', 'smile', rsh=-40, rel=-80, lsh=60, lel=-80, head=-10)
        kid_lap(ctx, c, 'happy', 'grin')
        throne_arm(ctx)
        ctx.restore()
        label2(ctx, "\"And what would", "YOU like?\"", WHITE, pop(c, 3, 7), 108, col2=RED, y=1440)
        return
    c = il - 85    # 0..45 FLASH -> frozen
    z = 1.35 + 0.2 * eio(c / 45)
    ctx.save(); cam(ctx, LAPX + 10, 1150, z, 0, shake_at(c, [2], 6, 10), f)
    room(ctx, f)
    santa(ctx, c, 'happy', 'grin', rsh=-40, rel=-80, lsh=60, lel=-80, head=-10)
    k = kid_lap(ctx, c, 'shock', 'flat')
    throne_arm(ctx)
    if c > 8:
        sweat(ctx, k['head'][0] + k['R'] * 1.0, k['head'][1] - k['R'] * 0.5, c, 0.8)
    ctx.restore()
    if c < 8:
        ctx.rectangle(0, 0, W, H); setc(ctx, (1, 1, 1, 0.9 * (1 - c / 8))); ctx.fill()
    label(ctx, "*FLASH!*", 540, 560, 110, GOLD, -0.03, pop(c, 0, 3))
    if c >= 14:
        label(ctx, "*FROZEN*", 540, 1460, 140, CYAN, 0.03, pop(c, 14, 18))


# ------------------------------------------------------------------ shot 4: the one close-up
def s4(ctx, f):
    il = f - 300   # 0..70
    z = 1.0 + 0.07 * eio(il / 70)
    ctx.set_source(vgrad(ctx, 0, 0, 0, H, [(0, hx('9fd8ff')), (1, hx('ffb3d1'))])); ctx.paint()
    ctx.save(); cam(ctx, 540, 960, z, 0, shake_at(il, [36], 5, 8), f)
    rays(ctx, 540, 1000, 200, 1100, il * 0.015, (1, 1, 1), 0.25, 16)
    Rt = 200
    p = P(eye='shock', mouth='flat' if il < 36 else 'wavy', head=0)
    face(ctx, KID, p, 540, 1000, Rt, 0, 1)
    sweat(ctx, 540 - Rt * 1.05, 1000 - Rt * 0.6, il, 2.0)
    sweat(ctx, 540 + Rt * 1.1, 1000 - Rt * 0.3, il + 7, 1.6)
    ctx.restore()
    if il < 36:
        label(ctx, "\"I... want...\"", 540, 1460, 130, WHITE, -0.03, pop(il, 3, 7))
    else:
        label(ctx, "\"...a SPOON.\"", 540, 1460, 160, CYAN, 0.04, pop(il, 36, 40))


# ------------------------------------------------------------------ shot 5: Dad's turn
def s5(ctx, f):
    lf = f - 370
    if lf >= 260:
        return s1(ctx, f, f - 630)
    if lf < 40:   # Dad leans in from the left, kid hops off
        il = lf
        z = 1.1
        ctx.save(); cam(ctx, THX - 200, 1180, z, 1.5, 0, f)
        room(ctx, f)
        santa(ctx, il, 'happy', 'smile', rsh=-40, rel=-80, lsh=60, lel=-80, head=-10)
        kid_lap(ctx, il, 'shock', 'flat', True, LAPX - 40 * eio(il / 30))
        throne_arm(ctx)
        stand(ctx, DAD, THX - 520 + 80 * eio(il / 20), KD, P(eye='smug', mouth='grin', rsh=80, rel=-60, lsh=40, lel=-90, torso=8, head=6), 1)
        ctx.restore()
        label(ctx, "\"Move over, buddy.\"", 540, 1460, 112, WHITE, -0.03, pop(il, 4, 8))
        return
    if lf < 160:  # Dad on Santa's lap reading HIS list
        il = lf - 40
        plop = pop(il, 0, 6)
        sq = 1.0 if il >= 6 else plop
        z = 1.18 + 0.08 * eio(il / 120)
        ctx.save(); cam(ctx, THX - 90, 1170, z, -1.5 if il < 40 else 1.5, shake_at(il, [6], 8, 16), f)
        room(ctx, f)
        s = santa(ctx, il, 'shock', 'flat' if il < 60 else 'wavy', squash=sq, rsh=-60, rel=-70, lsh=80, lel=-60, head=-14)
        dad_lap(ctx, il, 'happy', 'grin', read=il >= 18, roll=500 * eio(pop(il, 18, 40)))
        throne_arm(ctx)
        hx_, hy_ = s['head']
        if il >= 50:
            sweat(ctx, hx_ + s['R'] * 1.1, hy_ - s['R'] * 0.6, il, 1.0)
            sweat(ctx, hx_ - s['R'] * 1.2, hy_ - s['R'] * 0.3, il + 9, 0.8)
        ctx.restore()
        if il < 18:
            label(ctx, "*CREAK!*", 540, 1460, 150, ORANGE, 0.04, pop(il, 5, 8))
        if il >= 14:
            card(ctx, 'p2', il, 14)
        if 30 <= il < 75:
            label(ctx, "\"#1: a NEW GRILL.\"", 540, 1460, 118, WHITE, -0.03, pop(il, 30, 34))
        elif il >= 75:
            label(ctx, "\"#2: a NAP.\"", 540, 1460, 140, GOLD, 0.03, pop(il, 75, 79))
        return
    il = lf - 160   # 0..100 wide: kid with a spoon, deadpan; Dad still going
    z = 0.98
    ctx.save(); cam(ctx, THX - 260, 1170, z, 0, 0, f)
    room(ctx, f)
    s = santa(ctx, il, 'shock', 'wavy', squash=1.0, rsh=-60, rel=-70, lsh=80, lel=-60, head=-14)
    dad_lap(ctx, il + 120, 'happy', 'open' if (il // 6) % 2 else 'grin', roll=500 + 300 * eio(il / 60))
    throne_arm(ctx)
    hx_, hy_ = s['head']
    sweat(ctx, hx_ + s['R'] * 1.1, hy_ - s['R'] * 0.6, il, 1.0)
    k = stand(ctx, KID, THX - 560, 0.95, P(eye='glare' if il >= 30 else 'normal', mouth='flat', rsh=60, rel=-80, lsh=10, lel=-20, head=4), 1)
    fx, fy = k['front']
    spoon(ctx, fx + 6, fy - 10, -0.35)
    ctx.restore()
    card(ctx, 'p2', 100, 0)
    if il < 30:
        label(ctx, "\"#47: a hot tub...\"", 540, 1460, 110, WHITE, -0.03, pop(il, 3, 7))
    else:
        label2(ctx, "\"He does this", "EVERY year.\"", WHITE, pop(il, 30, 34), 108, col2=GREEN, y=1440)


SHOTS = [(0, s1), (60, s2), (170, s3), (300, s4), (370, s5)]
CUTS = (60, 170, 215, 255, 300, 370, 410, 530, 630)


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
                              "-i", "out/meeting_santa_audio.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-profile:v", "high", "-level", "4.2",
                              "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-g", "30", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                              "-shortest", "-movflags", "+faststart", sys.argv[2]], stdin=subprocess.PIPE)
        for f in range(N):
            p.stdin.write(bytes(render(f).get_data()))
        p.stdin.close(); p.wait()
