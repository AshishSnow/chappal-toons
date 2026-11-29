"""'DAD'S FIRST TIME BOWLING'. Original, general-audience comedy short, 22s.
Hook:   bowling-alley side-view medium shot (neon wall, scoreboard monitor, bench, ball return, starry carpet):
        Dad SLIDING down the lane on one foot, the ball stuck on his fingers dragging him -> "IT WON'T... LET GO!!"
        + caption 'DAD'S FIRST TIME BOWLING:', the kid cheering on the bench with popcorn.
Beat 1: "Bowling? EASY." -> backswing -> the ball flies BACKWARDS -> *CRASH!* into the bench, popcorn explosion,
        kid with the popcorn bucket on his head -> "...wrong WAY."
Beat 2: Dutch-tilt try montage: TRY #1: THE POWER THROW *THUD!* crack *BOING!* -> "...GUTTER." NOPE! /
        TRY #2: THE GRANNY ROLL. slooow... stops -> "...too SLOW." -> *plop.* gutter NOPE! /
        TRY #3: THE SPIN. it curves out... and boomerangs back *BONK!* onto his toe "OW! OW!" NOPE!
Close-up (the one face shot): "This one's..." "...a STRIKE!!"
Twist:  mighty throw *ZOOOM!* -> pin-cam perspective shot: the ball veers across into the NEXT lane -> *CRASH!!*
        STRIKE! -> PLOT TWIST: WRONG LANE. -> scoreboard: GRANDMA X, DAD 0 0 0 0 -> Grandma "STRIKE!! Thank you, DEAR!"
        -> Dad twitch "...that was MINE." -> grabs another ball "ONE. MORE." -> hook loop."""
from eng3 import *
import doodle, sys, subprocess, random
from doodle import INK, fl, ink, draw, draw_hip
from scenes6 import pop, sparkle, shake_at
from scenes32 import label, cam, rect_r, face, rays
from scenes48 import label2
from scenes58 import sweat, twitch
from scenes117 import nope, stars, swoosh
import scenes13
from scenes13 import card as _card13


def eio(t):
    return 0.5 - 0.5 * math.cos(math.pi * clamp(t))


RED = hx('ff3b5c'); PINK = hx('ff5fa8'); ORANGE = hx('ff8a1f'); PURPLE = hx('8a3cff'); GREEN = hx('22b45a')
BLUE = hx('1f8bff'); YEL = hx('fff27a'); GOLD = hx('ffc93c'); WHITE = (1, 1, 1); CYAN = hx('7fe3ff'); MINT = hx('3fd6a0')
DAD = dict(doodle.DAD, shirt=hx('2ec4b6'), pants=hx('3d5a9e'), shoes=hx('ff5fa8'), sleeve=0.45)
KID = dict(doodle.BOY, hood=False, shades=False, shirt=hx('ff8a1f'), pants=hx('3d7bff'), shoes=hx('ffffff'))
GRAN = dict(doodle.AUNTY, robe=None, dupatta=None, bangles=False, hair=hx('d8d8e4'), shirt=hx('ff5fa8'), pants=hx('8a3cff'),
            shoes=hx('ffc93c'), sleeve=1.0)
N = 660
GND = 1595
FOUL = 1000
DADX = 820
KIDX = 450
KD, KK, KG = 1.08, 0.82, 0.95
BR = 46                     # ball radius (side view)
BY = 1516                   # ball centre rolling on the lane
GY = 1606                   # ball centre in the gutter
BALLC = hx('5b3fd8')

CAPS = {'p1': [[("DAD'S FIRST TIME", OUT)], [("BOWLING:", PURPLE)]],
        'p2': [[("PLOT TWIST:", RED)], [("WRONG ", OUT), ("LANE.", BLUE)]]}
scenes13.CAPS = CAPS
card = _card13


# ------------------------------------------------------------------ props
def ball(ctx, x, y, r, a=0.0, col=BALLC, spin=False):
    ellipse(ctx, x, y, r, r); fl(ctx, col, max(3, r * 0.09))
    ctx.save(); ellipse(ctx, x, y, r, r); ctx.clip()
    for k in range(3):   # marbled swirls
        ctx.new_path(); ctx.arc(x + r * 0.3 * math.cos(a + k * 2.1), y + r * 0.3 * math.sin(a + k * 2.1), r * 0.55, a + k, a + k + 1.6)
        setc(ctx, light(col, 0.35) + (0.6,)); ctx.set_line_width(r * 0.12); ctx.stroke()
    ctx.restore()
    for k in range(3):   # finger holes
        ang = a + (-0.35, 0.0, 0.35)[k]
        d_ = r * (0.42 if k != 1 else 0.48)
        hx_, hy_ = x + d_ * math.cos(ang - 1.2), y + d_ * math.sin(ang - 1.2)
        if k == 1:
            hx_, hy_ = x + r * 0.15 * math.cos(ang + 1.9), y + r * 0.15 * math.sin(ang + 1.9)
        ellipse(ctx, hx_, hy_, r * 0.11, r * 0.11); setc(ctx, dark(col, 0.45)); ctx.fill()
    ellipse(ctx, x - r * 0.38, y - r * 0.4, r * 0.2, r * 0.13, -0.6); setc(ctx, (1, 1, 1, 0.7)); ctx.fill()
    if spin:
        for k in range(3):
            ctx.new_path(); ctx.arc(x, y, r * (1.25 + k * 0.18), a * 2 + k, a * 2 + k + 1.8)
            setc(ctx, (1, 1, 1, 0.8 - k * 0.2)); ctx.set_line_width(5); ctx.stroke()


def pin(ctx, x, yb, s=1.0, a=0.0, mood=None):
    ctx.save(); ctx.translate(x, yb); ctx.rotate(a); ctx.scale(s, s)
    ctx.new_path(); ctx.move_to(-16, 0)
    ctx.curve_to(-34, -34, -32, -66, -16, -96); ctx.curve_to(-10, -108, -20, -124, -16, -138)
    ctx.curve_to(-12, -156, 12, -156, 16, -138); ctx.curve_to(20, -124, 10, -108, 16, -96)
    ctx.curve_to(32, -66, 34, -34, 16, 0); ctx.close_path()
    path = ctx.copy_path(); fl(ctx, WHITE, 4)
    ctx.save(); ctx.new_path(); ctx.append_path(path); ctx.clip()
    for yy in (-112, -102):
        ctx.rectangle(-40, yy, 80, 5); setc(ctx, RED); ctx.fill()
    ctx.restore()
    ellipse(ctx, -9, -60, 5, 18, 0.1); setc(ctx, (1, 1, 1, 0.9)); ctx.fill()
    if mood:
        for sx in (-1, 1):
            if mood == 'smug':
                ctx.new_path(); ctx.arc(sx * 6, -130, 3.5, math.pi * 1.1, math.pi * 1.9); ink(ctx, 2.5); ctx.stroke()
            else:
                ellipse(ctx, sx * 6, -130, 3, 3.5); setc(ctx, INK); ctx.fill()
        ctx.new_path(); ctx.arc(0, -124, 4, 0.3, math.pi - 0.3); ink(ctx, 2.2); ctx.stroke()
    ctx.restore()


def popcorn(ctx, x, y, s=1.0, seed=0):
    rnd = random.Random(seed)
    for k in range(3):
        ellipse(ctx, x + rnd.uniform(-6, 6) * s, y + rnd.uniform(-6, 6) * s, 9 * s, 8 * s); setc(ctx, hx('fff6d8')); ctx.fill()
    ellipse(ctx, x, y, 11 * s, 10 * s); ink(ctx, 2); ctx.stroke()
    ellipse(ctx, x + 2 * s, y + 3 * s, 4 * s, 3 * s); setc(ctx, GOLD); ctx.fill()


def bucket(ctx, x, y, s=1.0, flip=False, full=True):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, -s if flip else s)
    poly(ctx, [(-40, -60), (40, -60), (30, 30), (-30, 30)]); path = ctx.copy_path()
    fl(ctx, WHITE, 4)
    ctx.save(); ctx.new_path(); ctx.append_path(path); ctx.clip()
    for k in range(-3, 4):
        poly(ctx, [(k * 22 - 6, -70), (k * 22 + 6, -70), (k * 18 + 5, 40), (k * 18 - 5, 40)]); setc(ctx, RED); ctx.fill()
    ctx.restore()
    ctx.new_path(); ctx.append_path(path); ink(ctx, 4); ctx.stroke()
    ctx.restore()
    if full and not flip:
        for k in range(7):
            popcorn(ctx, x - 30 * s + k * 10 * s, y - 64 * s - 8 * s * math.sin(k * 1.7), s * 1.1, k)


def monitor(ctx, lf, board=0):
    for rx in (600, 880):
        ctx.move_to(rx, 600); ctx.line_to(rx, 880); ink(ctx, 6); ctx.stroke()
    rect_r(ctx, 520, 870, 440, 200, 20); fl(ctx, hx('2a2350'), 6)
    rect_r(ctx, 540, 890, 400, 160, 12); setc(ctx, hx('15123a')); ctx.fill()
    rows = (("DAD", ("0", "0", "0", "0"), CYAN), ("GRANDMA", ("X" if board else "-", "", "", ""), PINK))
    for r_, (nm, sc, col) in enumerate(rows):
        y = 935 + r_ * 70
        text(ctx, nm, 560, y, 30, col, ow=0, shadow=False, anchor='l')
        for k, v in enumerate(sc):
            bx = 745 + k * 48
            rect_r(ctx, bx, y - 24, 42, 48, 6); setc(ctx, hx('3a3270')); ctx.fill()
            if v:
                big = (v == "X")
                text(ctx, v, bx + 21, y, 40 if big else 32, GOLD if big else WHITE, ow=0, shadow=False)
        if board and r_ == 1:
            sparkle(ctx, 745 + 21 + 30, y - 30, 12 + 4 * math.sin(lf * 0.5), YEL)


def alley_back(ctx, lf, board=0):
    wall = hx('6a4bc4')
    ctx.rectangle(-3000, -3000, 9000, 4470 + 3000); setc(ctx, wall); ctx.fill()
    rnd = random.Random(118)
    for k in range(90):
        x, y = rnd.uniform(-600, 2600), rnd.uniform(500, 1440)
        sparkle(ctx, x, y, 9 if k % 3 else 13, light(wall, 0.18))
    # neon waves
    for yy, col in ((1190, PINK), (1230, CYAN)):
        ctx.new_path()
        for k in range(0, 70):
            x = -600 + k * 50
            y = yy + 16 * math.sin(k * 0.6 + lf * 0.05)
            (ctx.move_to if k == 0 else ctx.line_to)(x, y)
        setc(ctx, col + (0.3,)); ctx.set_line_width(22); ctx.stroke_preserve()
        setc(ctx, light(col, 0.4)); ctx.set_line_width(7); ctx.stroke()
    # string lights
    ctx.new_path(); ctx.move_to(-600, 640)
    for k in range(12):
        ctx.curve_to(-600 + k * 260 + 80, 720, -600 + k * 260 + 180, 720, -600 + (k + 1) * 260, 640)
    ink(ctx, 3); ctx.stroke()
    for k in range(48):
        x = -600 + k * 65 + 32; u = ((k * 65 + 32) % 260) / 260
        y = 640 + 75 * 4 * u * (1 - u) * 0.75 + 12
        on = (k + lf // 8) % 3 != 0
        ellipse(ctx, x, y, 10, 14); fl(ctx, (GOLD, PINK, CYAN, MINT)[k % 4] if on else dark((GOLD, PINK, CYAN, MINT)[k % 4], 0.6), 2.5)
    # round wall sign: a pin + ball (left)
    ellipse(ctx, 230, 960, 120, 120); fl(ctx, GOLD, 6)
    ellipse(ctx, 230, 960, 98, 98); setc(ctx, hx('fff0c9')); ctx.fill()
    pin(ctx, 200, 1030, 0.75, -0.2); ball(ctx, 268, 1000, 34, 0.5, RED)
    if board >= 0:
        monitor(ctx, lf, board)
    # trophy shelf (right)
    rect_r(ctx, 1150, 1080, 300, 18, 6); fl(ctx, hx('c98a52'), 4)
    for k, (tx, h, c) in enumerate(((1190, 70, GOLD), (1260, 96, hx('e0e0ea')), (1330, 60, ORANGE), (1400, 80, GOLD))):
        rect_r(ctx, tx - 16, 1060, 32, 20, 4); fl(ctx, hx('8a5a3a'), 3)
        poly(ctx, [(tx - 22, 1060 - h), (tx + 22, 1060 - h), (tx + 8, 1060 - h * 0.35), (tx - 8, 1060 - h * 0.35)]); fl(ctx, c, 3)
        rect_r(ctx, tx - 5, 1060 - h * 0.36, 10, h * 0.36, 2); fl(ctx, c, 2.5)
        star = (k % 2 == 0)
        if star:
            sparkle(ctx, tx, 1060 - h * 0.75, 9, WHITE)
    # pit wall far right
    rect_r(ctx, 1700, 1100, 900, 380, 0); fl(ctx, hx('2a2350'), 6)
    # bench + ball return + plant
    rect_r(ctx, 60, 1340, 80, 140, 14); fl(ctx, hx('ff8a5c'), 5)
    for a in (-0.9, -0.4, 0.1, 0.6, 1.0):
        ellipse(ctx, 100 + 70 * math.sin(a), 1300 - 55 * math.cos(a), 20, 50, a); fl(ctx, GREEN, 3)
    # floor (approach + lane), back -> front
    ctx.rectangle(-3000, 1470, 9000, 130); setc(ctx, hx('f2cf94')); ctx.fill()
    ctx.rectangle(FOUL, 1470, 6000, 130); setc(ctx, hx('e7b874')); ctx.fill()
    for k in range(6):
        y = 1470 + k * 22
        ctx.move_to(FOUL, y); ctx.line_to(9000, y)
    setc(ctx, hx('cf9e5c')); ctx.set_line_width(2.5); ctx.stroke()
    for k in range(5):   # approach dots + lane arrows
        ellipse(ctx, 700 + k * 40, 1535 + (k % 2) * 16, 5, 3); setc(ctx, hx('b08050')); ctx.fill()
        ax = 1380 + k * 30
        poly(ctx, [(ax, 1490 + k * 20), (ax - 26, 1482 + k * 20), (ax - 26, 1498 + k * 20)]); setc(ctx, hx('9a6a3a')); ctx.fill()
    ctx.move_to(FOUL + 30, 1470); ctx.line_to(FOUL, 1600); setc(ctx, RED); ctx.set_line_width(7); ctx.stroke()
    ctx.move_to(-3000, 1470); ctx.line_to(9000, 1470); ink(ctx, 4); ctx.stroke()
    # gutter trough (in front of the lane)
    rect_r(ctx, FOUL, 1590, 6000, 52, 20); setc(ctx, hx('7d7a99')); ctx.fill()
    rect_r(ctx, FOUL, 1598, 6000, 30, 15); setc(ctx, hx('5c5878')); ctx.fill()


def bench(ctx, lf, broken=0.0):
    rect_r(ctx, 230, 1250, 360, 150, 40); fl(ctx, hx('ff5fa8'), 5)
    rect_r(ctx, 250, 1272, 320, 26, 13); setc(ctx, light(hx('ff5fa8'), 0.3)); ctx.fill()
    rect_r(ctx, 220, 1395, 380, 50, 20); fl(ctx, hx('ff8fc0'), 5)
    for lx in (260, 540):
        rect_r(ctx, lx, 1440, 24, 100, 6); fl(ctx, hx('9a98b8'), 4)
    if broken > 0:
        ink(ctx, 5); ctx.new_path(); ctx.move_to(500, 1395); ctx.line_to(470, 1420); ctx.line_to(505, 1430); ctx.line_to(480, 1445); ctx.stroke()


def ball_return(ctx, lf, n=3):
    rect_r(ctx, 610, 1400, 170, 120, 24); fl(ctx, hx('3fb8ff'), 5)
    ellipse(ctx, 695, 1400, 85, 40); fl(ctx, hx('7fd4ff'), 5)
    ellipse(ctx, 695, 1410, 52, 20); setc(ctx, hx('1d4a8a')); ctx.fill()
    cols = (RED, MINT, GOLD)
    for k in range(n):
        ball(ctx, 650 + k * 48, 1362, 26, 0.6 * k, cols[k])


def alley_front(ctx, lf):
    rect_r(ctx, FOUL - 4, 1626, 6000, 18, 8); fl(ctx, hx('a8a6c4'), 4)
    ctx.rectangle(-3000, 1640, 9000, 70); setc(ctx, hx('3a2a78')); ctx.fill()
    for k in range(-40, 120):
        ctx.rectangle(k * 60, 1662, 30, 8); setc(ctx, (PINK, CYAN, GOLD)[k % 3] + (0.85,)); ctx.fill()
    ctx.move_to(-3000, 1640); ctx.line_to(9000, 1640); ink(ctx, 4); ctx.stroke()
    ctx.rectangle(-3000, 1710, 9000, 2000); setc(ctx, hx('231a4e')); ctx.fill()
    rnd = random.Random(7)
    for k in range(160):
        x, y = rnd.uniform(-600, 2600), rnd.uniform(1730, 2300)
        c = (PINK, CYAN, GOLD, MINT, ORANGE)[k % 5]
        if k % 3 == 0:
            sparkle(ctx, x, y, 12, c)
        elif k % 3 == 1:
            ellipse(ctx, x, y, 12, 12); ctx.set_line_width(4); setc(ctx, c); ctx.stroke()
        else:
            ctx.move_to(x - 14, y); ctx.curve_to(x - 4, y - 14, x + 4, y + 14, x + 14, y); setc(ctx, c); ctx.set_line_width(4); ctx.stroke()


# ------------------------------------------------------------------ people
def stand(ctx, ch, x, k, p, f_=1, g=GND):
    return draw(ctx, x, g - 186 * k, k, f_, ch, p)


def dad(ctx, x, p, f_=1, g=GND, ball_on=True, bcol=BALLC, ba=0.0):
    d = stand(ctx, DAD, x, KD, p, f_, g)
    if ball_on:
        hx_, hy_ = d['front']
        ball(ctx, hx_ + f_ * 14, hy_ + 10, BR, ba, bcol)
    return d


def kid_sit(ctx, lf, eye='happy', mouth='grin', cheer=True, hop=0.0, bucket_on_head=False, x=KIDX):
    j = 14 * math.sin(lf * 0.6) if cheer else 0
    if cheer:
        p = P(eye=eye, mouth=mouth, lsh=160 + j, lel=10, rsh=150 - j, rel=-10, head=-4, lhip=88, lkn=-88, rhip=84, rkn=-84)
    else:
        p = P(eye=eye, mouth=mouth, lsh=40, lel=-60, rsh=50, rel=-70, lhip=88, lkn=-88, rhip=84, rkn=-84)
    d = draw_hip(ctx, x, 1402 - hop, KK, 1, KID, p)
    if bucket_on_head:
        bucket(ctx, d['head'][0], d['head'][1] - d['R'] * 0.55, 1.15, flip=True)
    elif not cheer:
        bucket(ctx, x + 70, 1395 - hop, 0.8)
    return d


def gran(ctx, x, p, f_=-1, g=GND):
    d = stand(ctx, GRAN, x, KG, p, f_, g)
    hx_, hy_ = d['head']; R = d['R']
    for sx in (-1, 1):   # round glasses
        ellipse(ctx, hx_ + f_ * (sx * 0.33 + 0.08) * R, hy_ + 0.12 * R, 0.24 * R, 0.24 * R); ink(ctx, 4); ctx.stroke()
    return d


def speed_h(ctx, x, y, n=8, L=260, a=0.8, seed=1):
    rnd = random.Random(seed)
    for k in range(n):
        yy = y + rnd.uniform(-200, 200); xx = x - rnd.uniform(0, 160)
        ctx.move_to(xx, yy); ctx.line_to(xx - L * rnd.uniform(0.6, 1.2), yy)
    setc(ctx, (1, 1, 1, a)); ctx.set_line_width(7); ctx.stroke()


# ------------------------------------------------------------------ shot 1: hook
def hook_scene(ctx, lf):
    alley_back(ctx, lf)
    bench(ctx, lf); ball_return(ctx, lf)
    alley_front(ctx, lf)
    kid_sit(ctx, lf, 'happy', 'scream')
    x = 1040 + 1.2 * lf
    jig = 5 * math.sin(lf * 1.3)
    p = P(eye='shock', mouth='scream', torso=26, head=-10, rsh=84 + jig, rel=-4, lsh=-150 - jig, lel=-20,
          rhip=34, rkn=-6, lhip=-62, lkn=40, rot=4)
    speed_h(ctx, x - 160, 1300, 9, 300, 0.75, lf // 2)
    d = dad(ctx, x, p, 1, ba=lf * 0.05)
    sweat(ctx, d['head'][0] - d['R'] * 0.95, d['head'][1] - d['R'] * 0.5, lf, 0.9)
    for k in range(3):   # friction squeaks under the sliding shoe
        sparkle(ctx, x + 50 + 24 * k, GND - 4 - 12 * ((lf + k * 3) % 6), 9, WHITE)
    return x


def s1(ctx, f, lf=None):
    lf = f if lf is None else lf
    z = 1.22 + 0.03 * eio(pop(lf, 0, 54))
    ctx.save(); cam(ctx, 850 + 1.2 * lf, 1335, z, 2, 3 + shake_at(lf, [0], 6, 8), f)
    hook_scene(ctx, lf)
    ctx.restore()
    card(ctx, 'p1', f, -6 if lf == f else f - lf - 6)
    t = 1 if lf == f else pop(lf, 0, 3)
    label2(ctx, "\"IT WON'T...", "LET GO!!\"", WHITE, t, 124, col2=GOLD, y=1440)


# ------------------------------------------------------------------ shot 2: backwards throw -> popcorn CRASH
def s2(ctx, f):
    il = f - 60   # 0..100
    z = 1.25 + 0.06 * eio(pop(il, 58, 74))
    ctx.save(); cam(ctx, 690, 1335, z, 0, shake_at(il, [58], 12, 22), f)
    alley_back(ctx, il + 60)
    bench(ctx, il, broken=1.0 if il >= 58 else 0.0); ball_return(ctx, il)
    alley_front(ctx, il)
    # kid
    if il < 58:
        kid_sit(ctx, il, 'happy', 'grin', cheer=False)
    else:
        hop = 220 * math.sin(math.pi * clamp((il - 58) / 18)) if il < 76 else 0
        kid_sit(ctx, il, 'shock', 'open', cheer=True, hop=hop, bucket_on_head=il >= 72)
    # Dad
    if il < 30:
        p = P(eye='smug', mouth='grin', rsh=58, rel=-70, lsh=40, lel=-80, head=-6)
        dad(ctx, DADX, p, 1)
    elif il < 44:
        u = eio(pop(il, 30, 44))
        p = P(eye='glare', mouth='grin', rsh=lerp(58, -80, u), rel=lerp(-70, 0, u), lsh=lerp(40, 70, u), lel=-30, torso=12 * u,
              rhip=-10, lhip=20, lkn=-20)
        dad(ctx, DADX, p, 1)
    elif il < 62:
        p = P(eye='glare' if il < 56 else 'shock', mouth='scream' if il < 56 else 'open', rsh=-120, rel=0, lsh=70, lel=-30, torso=12)
        dad(ctx, DADX, p, 1, ball_on=False)
    else:
        p = P(eye='shock', mouth='open', rsh=30, rel=-40, lsh=20, lel=-40, head=4)
        d = dad(ctx, DADX, p, -1, ball_on=False)
        sweat(ctx, d['head'][0] + d['R'] * 0.95, d['head'][1] - d['R'] * 0.4, il, 0.9)
    # the ball flies BACKWARDS
    if 44 <= il < 58:
        u = (il - 44) / 14
        bx = lerp(DADX - 130, 500, u); by = lerp(1250, 1360, u) - 260 * math.sin(math.pi * u)
        ball(ctx, bx, by, BR, -il * 0.4)
        swoosh(ctx, DADX - 40, 1300, 130, math.pi * 0.9, math.pi * 1.5, 0.7)
    elif il >= 58:
        ball(ctx, 505, 1352, BR, 0.4)
        if il < 64:
            rays(ctx, 505, 1360, 50, 60 + 50 * (il - 58), 0.2, YEL, 0.8, 14)
    # popcorn explosion + rain
    if il >= 58:
        rnd = random.Random(5)
        ph = (il - 58) / 30.0
        for k in range(40):
            ang = rnd.uniform(-math.pi * 0.95, -math.pi * 0.05); sp = rnd.uniform(300, 800)
            x = 470 + math.cos(ang) * sp * ph; y = 1360 + math.sin(ang) * sp * ph + 900 * ph * ph
            if y < 1600:
                popcorn(ctx, x, y, 1.3, k)
    ctx.restore()
    if il < 30:
        label2(ctx, "\"Bowling?", "EASY.\"", WHITE, pop(il, 2, 6), 120, col2=MINT, y=1440)
    elif il < 58:
        if il >= 44:
            label(ctx, "*WHOOSH!*", 540, 1440, 130, CYAN, -0.04, pop(il, 44, 47))
    else:
        if il < 72:
            label(ctx, "*CRASH!*", 540, 1440, 150, ORANGE, 0.04, pop(il, 58, 61))
        else:
            label2(ctx, "\"...wrong", "WAY.\"", WHITE, pop(il, 72, 76), 120, col2=GOLD, y=1440)


# ------------------------------------------------------------------ shot 3: try montage (Dutch tilt)
TRIES = [("TRY #1:", "THE POWER THROW."), ("TRY #2:", "THE GRANNY ROLL."), ("TRY #3:", "THE SPIN.")]


def crack_lines(ctx, x, y, s=1.0):
    ink(ctx, 4); ctx.new_path()
    for a in (-2.6, -1.9, -0.6, 0.2, 2.8):
        ctx.move_to(x, y); ctx.line_to(x + 40 * s * math.cos(a), y + 12 * s * math.sin(a) + 4)
        ctx.line_to(x + 75 * s * math.cos(a + 0.2), y + 20 * s * math.sin(a + 0.2) + 6)
    ctx.stroke()


def s3(ctx, f):
    il = f - 160   # 0..150
    i, c = min(2, il // 50), il - 50 * min(2, il // 50)
    rot = (7, -7, 7)[i]
    hits = ([20], [44], [36])[i]
    ctx.save(); cam(ctx, 950, 1335, 1.25, rot, shake_at(c, hits, 8, 18), f)
    alley_back(ctx, il + 160, board=-1)
    bench(ctx, il, broken=1.0); ball_return(ctx, il)
    bx = by = None; spin = False
    if i == 0:
        if c < 14:
            u = eio(pop(c, 0, 14))
            p = P(eye='glare', mouth='scream', rsh=lerp(60, 195, u), rel=lerp(-30, 0, u), lsh=lerp(30, 175, u), lel=0, torso=-12 * u,
                  lhip=-14, rhip=14)
            sw = True
        else:
            v = ein(pop(c, 14, 18))
            p = P(eye='shock' if c >= 30 else 'glare', mouth='open' if c >= 30 else 'scream', rsh=lerp(195, 92, v), rel=0, lsh=lerp(175, 60, v),
                  lel=0, torso=lerp(-12, 26, v), rhip=30, lhip=-30, lkn=20)
            sw = c < 17
        d = dad(ctx, DADX, p, 1, ball_on=sw)
        if c >= 17:
            if c < 20:
                u = (c - 17) / 3; bx, by = lerp(DADX + 140, 1090, u), lerp(1330, BY, u)
            elif c < 30:
                u = (c - 20) / 10; bx = lerp(1090, 1290, u); by = lerp(BY, GY, u) - 170 * math.sin(math.pi * u)
            else:
                bx, by = 1290 + (c - 30) * 9, GY
        if c >= 20:
            crack_lines(ctx, 1090, 1560, 1.0)
        if c < 14:
            sweat(ctx, d['head'][0] - d['R'] * 0.95, d['head'][1] - d['R'] * 0.5, c, 0.8)
    elif i == 1:
        sw = c < 12
        u = eio(pop(c, 0, 12))
        p = P(eye='closed' if c < 12 else ('shock' if c >= 38 else 'normal'), mouth='grin' if c < 12 else ('open' if c >= 38 else 'flat'),
              torso=lerp(30, 38, u), head=-14, rsh=lerp(-30, 40, u), rel=0, lsh=lerp(-20, 45, u), lel=0,
              lhip=-34, lkn=30, rhip=34, rkn=-30)
        d = dad(ctx, DADX, p, 1, ball_on=sw)
        if c >= 12:
            x = lerp(DADX + 90, 1150, eout(pop(c, 12, 34)))
            if c < 38:
                bx, by = x, BY
            else:
                bx, by = 1150 + 30 * pop(c, 38, 44), lerp(BY, GY, eio(pop(c, 38, 43)))
    else:
        if c < 12:
            u = eio(pop(c, 0, 12))
            p = P(eye='smug', mouth='grin', rsh=lerp(40, 100, u), rel=-20, lsh=30, lel=-40, torso=10 * u, rhip=24 * u, lhip=-20 * u)
            d = dad(ctx, DADX, p, 1, ba=c * 0.8)
            ball(ctx, d['front'][0] + 14, d['front'][1] + 10, BR, c * 0.8, spin=True)
        elif c < 36:
            p = P(eye='happy' if c < 26 else 'shock', mouth='grin' if c < 26 else 'open', rsh=100, rel=-10, lsh=30, lel=-40, torso=10, rhip=24, lhip=-20)
            d = dad(ctx, DADX, p, 1, ball_on=False)
            u = (c - 12) / 24
            bx = DADX + 110 + 520 * math.sin(math.pi * u); by = BY + 40 * math.sin(math.pi * u) * 0 + (GND - BR - BY) * u * u
            spin = True
        else:
            hp = 40 * abs(math.sin((c - 36) * 0.5))
            p = P(eye='shock', mouth='scream', rsh=150, rel=10, lsh=-120, lel=-20, rhip=80, rkn=-110, lhip=0, lkn=0, head=8, rot=-6)
            d = dad(ctx, DADX, p, 1, ball_on=False, g=GND - hp)
            bx, by = DADX + 90 + 20 * pop(c, 36, 40), GND - BR
            stars(ctx, d['head'][0], d['head'][1] - d['R'] * 1.2, c, 3, 80)
    if bx is not None:
        ball(ctx, bx, by, BR, bx / BR, spin=spin)
    alley_front(ctx, il)
    ctx.restore()
    label2(ctx, TRIES[i][0], TRIES[i][1], GOLD, pop(c, 0, 4), 88, col2=WHITE, y=520)
    if i == 0:
        if c < 17:
            label(ctx, "*HNNNNG...*", 540, 1440, 110, CYAN, -0.03, pop(c, 2, 6))
        elif c < 26:
            label(ctx, "*THUD!*", 540, 1440, 150, ORANGE, 0.04, pop(c, 20, 23))
        else:
            label(ctx, "\"...GUTTER.\"", 540, 1440, 124, WHITE, -0.03, pop(c, 30, 34))
    if i == 1:
        if c < 12:
            label(ctx, "*swiiing...*", 540, 1440, 110, CYAN, -0.03, pop(c, 2, 6))
        elif c < 38:
            if c >= 22:
                label2(ctx, "\"...too", "SLOW.\"", WHITE, pop(c, 22, 26), 120, col2=GOLD, y=1440)
        else:
            label(ctx, "*plop.*", 540, 1440, 130, PINK, 0.04, pop(c, 38, 41))
    if i == 2:
        if c < 26:
            label(ctx, "*SPIN SPIN!*", 540, 1440, 120, CYAN, -0.03, pop(c, 2, 6))
        elif c < 36:
            label(ctx, "\"...uh-oh.\"", 540, 1440, 124, WHITE, 0.03, pop(c, 27, 30))
        else:
            label(ctx, "*BONK!* \"OW! OW!\"", 540, 1440, 104, PINK, 0.03, pop(c, 36, 39))
    nope(ctx, pop(c, 44, 48))


# ------------------------------------------------------------------ shot 4: the one close-up
def s4(ctx, f):
    il = f - 310   # 0..70
    z = 1.0 + 0.07 * eio(il / 70)
    ctx.set_source(vgrad(ctx, 0, 0, 0, H, [(0, hx('7a5ad8')), (1, hx('3a2a78'))])); ctx.paint()
    ctx.save(); cam(ctx, 540, 960, z, 0, shake_at(il, [36], 8, 14), f)
    rays(ctx, 540, 1000, 200, 1100, il * 0.02, (1, 1, 1), 0.18, 16)
    rnd = random.Random(4)
    for k in range(10):
        x, y = rnd.uniform(80, 1000), rnd.uniform(560, 1500) + (il * 2 + k * 40) % 160 - 80
        if k % 2:
            pin(ctx, x, y, 0.7, rnd.uniform(-0.6, 0.6) + il * 0.02)
        else:
            sparkle(ctx, x, y, 18, (PINK, CYAN, GOLD)[k % 3])
    Rt = 200
    p = P(eye='glare', mouth='grin' if il < 36 else 'scream')
    face(ctx, DAD, p, 520, 980, Rt, 0.04 * math.sin(il * 0.2))
    ball(ctx, 790, 1200, 105, il * 0.03)
    sweat(ctx, 300, 860, il, 1.2)
    twitch(ctx, 760, 760, il, 1.4)
    ctx.restore()
    label(ctx, "\"This one's...", 540, 1400, 110, WHITE, -0.03, pop(il, 3, 7))
    if il >= 36:
        label(ctx, "...a STRIKE!!\"", 540, 1510, 110, GOLD, 0.03, pop(il, 36, 40))


# ------------------------------------------------------------------ shot 5: pin cam -> WRONG LANE -> Grandma
VPX, VPY = 540, 500
PINY = 935


def P3(xb, y):
    return VPX + (xb - VPX) * (y - VPY) / (1920 - VPY)


def sc3(y):
    return (y - VPY) / (1920 - VPY)


def lane3(ctx, xb0, xb1, col):
    poly(ctx, [(xb0, 1920), (xb1, 1920), (P3(xb1, 900), 900), (P3(xb0, 900), 900)]); fl(ctx, col, 4)
    for k in range(1, 8):
        xb = lerp(xb0, xb1, k / 8)
        ctx.move_to(xb, 1920); ctx.line_to(P3(xb, 900), 900)
    setc(ctx, dark(col, 0.85)); ctx.set_line_width(2); ctx.stroke()
    for xb in (xb0, xb1):   # gutters
        g0 = xb - 28 if xb == xb0 else xb - 28
        poly(ctx, [(g0, 1920), (g0 + 56, 1920), (P3(g0 + 56, 900), 900), (P3(g0, 900), 900)]); setc(ctx, hx('5c5878')); ctx.fill()
    for k in range(5):   # arrows
        xb = lerp(xb0, xb1, 0.3 + k * 0.1); y = 1240 - abs(k - 2) * 30
        x = P3(xb, y); s = sc3(y)
        poly(ctx, [(x, y - 30 * s), (x - 12 * s, y + 10 * s), (x + 12 * s, y + 10 * s)]); setc(ctx, dark(col, 0.7)); ctx.fill()


def pins3(ctx, xbc, lf, knocked=None, mood=None):
    out = []
    for row in range(3, -1, -1):
        y = PINY - row * 9
        for j in range(row + 1):
            xb = xbc + (j - row / 2) * 118
            out.append((P3(xb, y), y, sc3(y)))
    for k, (x, y, s) in enumerate(out):
        if knocked is None:
            pin(ctx, x, y, s * 3.0, 0.02 * math.sin(lf * 0.3 + k), mood)
        else:
            t = knocked
            rnd = random.Random(k * 7 + 3)
            vx = rnd.uniform(-1, 1) * 900 + (x - P3(xbc, y)) * 6; vy = -rnd.uniform(700, 1300)
            pin(ctx, x + vx * t, y + vy * t + 2200 * t * t, s * 3.0, rnd.uniform(-1, 1) * 14 * t)
    return out


def pincam(ctx, f, lf):
    ctx.set_source(vgrad(ctx, 0, 0, 0, H, [(0, hx('241a4a')), (1, hx('3a2a78'))])); ctx.paint()
    z = 1.0 + 0.06 * eio(pop(lf, 40, 80))
    ctx.save(); cam(ctx, 540, 1000, z, 0, shake_at(lf, [80], 14, 26), f)
    # masking panel with stars + neon
    rect_r(ctx, -60, 560, 1200, 300, 0); fl(ctx, hx('6a4bc4'), 6)
    rnd = random.Random(2)
    for k in range(26):
        sparkle(ctx, rnd.uniform(0, 1080), rnd.uniform(600, 820), rnd.uniform(8, 16), light(hx('6a4bc4'), 0.25))
    for yy, col in ((780, PINK), (815, CYAN)):
        ctx.move_to(-60, yy); ctx.line_to(1140, yy); setc(ctx, col + (0.35,)); ctx.set_line_width(18); ctx.stroke_preserve()
        setc(ctx, light(col, 0.4)); ctx.set_line_width(6); ctx.stroke()
    ctx.rectangle(-60, 860, 1200, 80); setc(ctx, hx('120e28')); ctx.fill()
    # lanes
    lane3(ctx, 40, 510, hx('e7b874'))
    lane3(ctx, 570, 1040, hx('e7b874'))
    poly(ctx, [(510, 1920), (570, 1920), (P3(570, 900), 900), (P3(510, 900), 900)]); fl(ctx, hx('3fb8ff'), 3)
    # pins: Dad's lane (left) never moves; Grandma's (right) gets the strike
    pins3(ctx, 275, lf, None, 'smug' if lf >= 96 else None)
    if lf < 80:
        pins3(ctx, 805, lf)
    elif lf < 110:
        pins3(ctx, 805, lf, knocked=(lf - 80) / 30)
    # ball
    if lf < 82:
        u = clamp((lf - 40) / 40)
        y = lerp(1780, PINY - 10, 1 - (1 - u) ** 1.4)
        xb = 275 + 530 * eio(pop(u, 0.35, 0.95))
        s = sc3(y); x = P3(xb, y)
        ellipse(ctx, x, y + 6 * s, 110 * s, 26 * s); setc(ctx, (0, 0, 0, 0.25)); ctx.fill()
        ball(ctx, x, y - 100 * s, 100 * s, lf * 0.5)
        if u > 0.3:
            for k in range(4):
                ctx.move_to(x - 120 * s, y - 100 * s + (k - 1.5) * 40 * s); ctx.line_to(x - 260 * s, y - 100 * s + (k - 1.5) * 50 * s + 60 * s)
            setc(ctx, (1, 1, 1, 0.6)); ctx.set_line_width(5); ctx.stroke()
    if 80 <= lf < 96:
        rays(ctx, P3(805, PINY), PINY - 60, 40, 120 + 30 * (lf - 80), 0.3, YEL, 0.85, 14)
    if lf >= 82:
        ph = clamp((lf - 82) / 30)
        rnd = random.Random(11)
        for k in range(24):
            x = P3(805, PINY) + rnd.uniform(-1, 1) * 420 * ph; y = PINY - 100 - rnd.uniform(100, 400) * ph + 700 * ph * ph
            ctx.save(); ctx.translate(x, y); ctx.rotate(rnd.uniform(0, 6) + ph * 9)
            ctx.rectangle(-9, -5, 18, 10); setc(ctx, (PINK, GOLD, MINT, CYAN, ORANGE)[k % 5]); ctx.fill(); ctx.restore()
    ctx.restore()
    if lf < 80:
        label(ctx, "*rumble rumble...*", 540, 1440, 96, CYAN, -0.03, pop(lf, 42, 46))
        if lf >= 58:
            label(ctx, "\"...wait.\"", 540, 1560, 96, WHITE, 0.03, pop(lf, 58, 62))
    elif lf < 96:
        label(ctx, "*CRASH!!*", 540, 1440, 150, ORANGE, 0.04, pop(lf, 80, 83))
    else:
        label(ctx, "STRIKE!", 540, 1200, 150, GOLD, -0.04, pop(lf, 96, 99))
        label(ctx, "DAD", 330, 1440, 72, CYAN, 0, pop(lf, 100, 104))
        label(ctx, "GRANDMA", 760, 1440, 72, PINK, 0, pop(lf, 100, 104))
    if lf >= 90:
        card(ctx, 'p2', lf, 90)


def s5(ctx, f):
    lf = f - 380
    if lf >= 250:
        return s1(ctx, f, f - 630)
    if 40 <= lf < 130:
        return pincam(ctx, f, lf)
    if lf < 40:
        ctx.save(); cam(ctx, lerp(880, 960, eio(pop(lf, 20, 40))), 1335, 1.25, 0, shake_at(lf, [26], 8, 12), f)
        alley_back(ctx, lf + 380)
        bench(ctx, lf, broken=1.0); ball_return(ctx, lf, 2)
        alley_front(ctx, lf)
        kid_sit(ctx, lf, 'happy', 'scream', bucket_on_head=True)
        if lf < 20:
            u = eio(pop(lf, 0, 20))
            p = P(eye='glare', mouth='grin', rsh=lerp(60, -100, u), rel=0, lsh=lerp(30, 80, u), lel=-30, torso=14 * u, lhip=20, lkn=-20)
            d = dad(ctx, DADX, p, 1, bcol=RED)
            sweat(ctx, d['head'][0] - d['R'] * 0.95, d['head'][1] - d['R'] * 0.5, lf, 0.9)
        else:
            v = ein(pop(lf, 20, 26))
            p = P(eye='glare', mouth='scream', rsh=lerp(-100, 100, v), rel=0, lsh=lerp(80, -60, v), lel=-30, torso=lerp(14, 30, v),
                  rhip=lerp(0, 50, v), rkn=-30 * v, lhip=-50 * v, lkn=40 * v)
            on = lf < 26
            d = dad(ctx, DADX + 60 * v, p, 1, ball_on=on, bcol=RED)
            if not on:
                bx = DADX + 240 + (lf - 26) * 70
                ball(ctx, bx, BY, BR, bx / BR, RED)
                speed_h(ctx, bx - 60, BY, 6, 220, 0.8, 3)
        ctx.restore()
        if lf < 20:
            label2(ctx, "\"STRIKE...", "TIME.\"", WHITE, pop(lf, 2, 6), 120, col2=GOLD, y=1440)
        else:
            label(ctx, "*ZOOOOM!*", 540, 1440, 140, CYAN, -0.04, pop(lf, 26, 29))
        return
    # 130..250 : Grandma's strike, Dad's zeros
    il = lf - 130
    ctx.save(); cam(ctx, 850, 1335, 1.2, 0, shake_at(il, [0], 6, 8), f)
    alley_back(ctx, lf + 380, board=1)
    bench(ctx, lf, broken=1.0); ball_return(ctx, lf, 2 if il < 92 else 1)
    alley_front(ctx, lf)
    kid_sit(ctx, lf, 'happy', 'scream', bucket_on_head=True)
    # Grandma
    gx = lerp(1400, 1200, eio(pop(il, 0, 16)))
    if il < 40:
        hop = 50 * abs(math.sin(il * 0.35))
        j = 16 * math.sin(il * 0.7)
        g = gran(ctx, gx, P(eye='happy', mouth='scream', lsh=165 + j, lel=10, rsh=160 - j, rel=-10, head=-4), -1, GND - hop)
    else:
        g = gran(ctx, gx, P(eye='happy', mouth='grin', lsh=20, lel=-20, rsh=120, rel=-40, head=6), -1)
    # Dad
    if il < 92:
        if il < 40:
            p = P(eye='shock', mouth='open', rsh=100, rel=0, lsh=-60, lel=-30, torso=10)
        else:
            p = P(eye='glare', mouth='flat', rsh=10, rel=-10, lsh=10, lel=-10, head=-6)
        d = dad(ctx, 960, p, 1, ball_on=False)
        if il >= 40:
            twitch(ctx, d['head'][0] - 110, d['head'][1] - 120, lf, 0.8)
    else:
        u = eio(pop(il, 92, 104))
        p = P(eye='glare', mouth='grin', rsh=lerp(10, 60, u), rel=-60 * u, lsh=lerp(10, 40, u), lel=-60 * u, head=-6)
        d = dad(ctx, lerp(960, 820, u), p, 1, bcol=GOLD)
        twitch(ctx, d['head'][0] - 110, d['head'][1] - 120, lf, 0.8)
    ctx.restore()
    if il < 40:
        label(ctx, "\"STRIKE!!\"", 540, 1440, 150, PINK, -0.04, pop(il, 2, 6))
    elif il < 66:
        label2(ctx, "\"Thank you,", "DEAR!\"", WHITE, pop(il, 40, 44), 120, col2=PINK, y=1440)
    elif il < 92:
        label2(ctx, "\"...that was", "MINE.\"", WHITE, pop(il, 66, 70), 120, col2=GOLD, y=1440)
    else:
        label2(ctx, "\"ONE.", "MORE.\"", WHITE, pop(il, 94, 98), 130, col2=GOLD, y=1440)


SHOTS = [(0, s1), (60, s2), (160, s3), (310, s4), (380, s5)]
CUTS = (60, 160, 210, 260, 310, 380, 420, 510, 630)


def render(f):
    import sketch
    sketch.BOIL[0] = f // 4
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    ctx = cairo.Context(s)
    fn = [fn for st, fn in SHOTS if st <= f][-1]
    fn(ctx, f)
    g = cairo.RadialGradient(W / 2, H / 2, 600, W / 2, H / 2, 1250)
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0.1, 0.05, 0.15, 0.14)
    ctx.set_source(g); ctx.paint()
    for c in CUTS:
        if c <= f < c + 3:
            ctx.rectangle(0, 0, W, H); setc(ctx, (1, 1, 1, 0.5 * (1 - (f - c) / 3))); ctx.fill()
    sketch.paper(s)
    return s


if __name__ == '__main__':
    if sys.argv[1] == 'test':
        for f in map(int, sys.argv[2:]):
            render(f).write_to_png(f'out/v{f:04d}.png')
    else:
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", "30", "-i", "-",
                              "-i", "out/dad_first_time_bowling_audio.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-profile:v", "high", "-level", "4.2",
                              "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-g", "30", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                              "-shortest", "-movflags", "+faststart", sys.argv[2]], stdin=subprocess.PIPE)
        for f in range(N):
            p.stdin.write(bytes(render(f).get_data()))
        p.stdin.close(); p.wait()
