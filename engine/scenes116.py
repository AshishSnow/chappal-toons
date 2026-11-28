"""'DAD vs THE HAMMOCK'. Original, general-audience comedy short, 22s.
Hook:   sunny back-yard medium shot (two trees, bunting, fence, flowers, bird house, dog bed): Dad hanging UPSIDE-DOWN,
        tangled in the striped hammock, arms dangling, sweat -> "JUST... RELAX!!" + caption 'DAD vs THE HAMMOCK:'
        (kid giggling with a lemonade, the dog asleep in its bed).
Beat 1: "Relaxing? EASY." -> Dad sits on the hammock *creak* -> *FWIP!* it flips him round -> *THUD!* face-down
        on the grass with stars -> "...ow."
Beat 2: Dutch-tilt try montage: TRY #1: THE RUN-UP. (runs, leaps, *BOING!* straight over it into the bush, legs
        sticking out) NOPE! / TRY #2: SLOWLY... (lies down... *SPIN SPIN!* rolled into a hammock burrito "...burrito.")
        NOPE! / TRY #3: THE STEP STOOL. (*CLATTER!* stool tips, flipped upside-down again "...AGAIN?!") NOPE!
Close-up (the one face shot): upside-down sweaty Dad in the netting "I'm SMARTER..." "...than a HAMMOCK!!"
Twist:  he finally lies in it *ahhh~* "FINALLY... RELAXING." -> the dog hops on *plop* -> the kid *plop!* -> Mom with
        her book "Ooh! Room for ME?" *PLOP!* -> sag, *creak... creak...* -> PLOT TWIST: EVERYONE WANTED IN. -> *SNAP!*
        -> *THUD!!* family pile on the grass, the dog curls up alone in the fallen hammock *snore~* -> Dad
        "...of COURSE." -> hook loop."""
from eng3 import *
import doodle, sys, subprocess, random
from doodle import INK, fl, ink, draw
from scenes6 import pop, sparkle, shake_at
from scenes32 import label, cam, rect_r, face, rays
from scenes48 import label2
from scenes58 import sweat, twitch
from scenes65 import dog
from scenes112 import book
import scenes13
from scenes13 import card as _card13


def eio(t):
    return 0.5 - 0.5 * math.cos(math.pi * clamp(t))


RED = hx('ff3b5c'); PINK = hx('ff5fa8'); ORANGE = hx('ff8a1f'); PURPLE = hx('8a3cff'); GREEN = hx('22b45a')
BLUE = hx('1f8bff'); YEL = hx('fff27a'); GOLD = hx('ffc93c'); WHITE = (1, 1, 1); CYAN = hx('7fe3ff'); MINT = hx('3fd6a0')
DAD = dict(doodle.DAD, shirt=hx('ffd23f'), pants=hx('3d7bff'), shoes=hx('ff5fa8'), sleeve=0.45)
KID = dict(doodle.BOY, hood=False, shades=False, shirt=hx('3fd6a0'), pants=hx('ff8a1f'), shoes=hx('ffd23f'))
MOM = dict(doodle.MOM_G, shirt=hx('ff7eb6'), pants=hx('8a3cff'))
N = 660
GND = 1600
KD, KK, KM = 1.08, 0.82, 0.98
TX1, TX2, TY = 520, 1300, 1130      # tree trunks + rope ties
BX1, BX2, BY = 660, 1160, 1190      # hammock bed ends
DOGX = 640
KIDX = 1200
STRIPES = [RED, GOLD, MINT, BLUE, PINK, WHITE]

CAPS = {'p1': [[("DAD vs ", OUT), ("THE HAMMOCK:", GREEN)]],
        'p2': [[("PLOT TWIST:", RED)], [("EVERYONE ", OUT), ("WANTED IN.", BLUE)]]}
scenes13.CAPS = CAPS
card = _card13


# ------------------------------------------------------------------ set
def tree(ctx, x, lf):
    ctx.save()
    poly(ctx, [(x - 56, GND + 30), (x - 44, 560), (x + 44, 560), (x + 56, GND + 30)]); fl(ctx, hx('a8693a'), 5)
    for k in range(5):
        yy = 720 + k * 170
        ctx.move_to(x - 22, yy); ctx.curve_to(x - 8, yy + 20, x + 8, yy + 20, x + 20, yy + 50)
    ink(ctx, 3); ctx.stroke()
    sw = 6 * math.sin(lf * 0.05 + x)
    for cx_, cy_, r_, c in ((-150, 560, 170, hx('2fbf62')), (150, 560, 170, hx('2fbf62')), (0, 460, 200, hx('3fd673')),
                            (-60, 640, 130, hx('22b45a')), (90, 650, 130, hx('22b45a'))):
        ellipse(ctx, x + cx_ + sw, cy_, r_, r_ * 0.9); fl(ctx, c, 5)
    for k in range(6):   # little apples / blossoms
        ax = x - 170 + k * 66 + sw; ay = 560 + 50 * math.sin(k * 2.1) + 70
        ellipse(ctx, ax, ay, 15, 15); fl(ctx, hx('ff5a6e'), 3)
    ctx.restore()


def birdhouse(ctx, x, y):
    rect_r(ctx, x - 50, y - 60, 100, 110, 8); fl(ctx, hx('7fe3ff'), 4)
    poly(ctx, [(x - 66, y - 56), (x, y - 120), (x + 66, y - 56)]); fl(ctx, RED, 4)
    ellipse(ctx, x, y - 10, 20, 20); setc(ctx, INK); ctx.fill()
    ctx.move_to(x, y + 30); ctx.line_to(x, y + 48); ink(ctx, 5); ctx.stroke()


def bunting(ctx, lf):
    ctx.move_to(TX1, 860); ctx.curve_to(TX1 + 260, 960, TX2 - 260, 960, TX2, 860); ink(ctx, 3); ctx.stroke()
    for k in range(11):
        u = (k + 0.5) / 11
        x = lerp(TX1, TX2, u); y = 860 + 300 * u * (1 - u) * 1.0 * 0.95
        a = 0.08 * math.sin(lf * 0.12 + k)
        ctx.save(); ctx.translate(x, y); ctx.rotate(a)
        poly(ctx, [(-28, 0), (28, 0), (0, 52)]); fl(ctx, STRIPES[k % 5], 3)
        ctx.restore()


def flower(ctx, x, y, c, s=1.0):
    ctx.move_to(x, y); ctx.line_to(x, y - 70 * s); setc(ctx, hx('1f9a4a')); ctx.set_line_width(6); ctx.stroke()
    for k in range(5):
        a = k * 2 * math.pi / 5
        ellipse(ctx, x + 18 * s * math.cos(a), y - 70 * s + 18 * s * math.sin(a), 13 * s, 13 * s); fl(ctx, c, 2.5)
    ellipse(ctx, x, y - 70 * s, 10 * s, 10 * s); fl(ctx, GOLD, 2.5)


def butterfly(ctx, x, y, lf):
    fw = abs(math.sin(lf * 0.5))
    for sd in (-1, 1):
        ellipse(ctx, x + sd * 16 * fw, y - 6, 16 * fw + 3, 14); fl(ctx, PINK, 2.5)
        ellipse(ctx, x + sd * 12 * fw, y + 12, 10 * fw + 2, 9); fl(ctx, hx('ffb3d9'), 2)
    ellipse(ctx, x, y + 2, 4, 14); setc(ctx, INK); ctx.fill()


def yard(ctx, lf, shake_t=0.0):
    ctx.rectangle(-3000, -3000, 9000, 9000)
    ctx.set_source(vgrad(ctx, 0, 300, 0, GND, [(0, hx('5fc4ff')), (1, hx('d6f4ff'))])); ctx.fill()
    rays(ctx, 1180, 700, 90, 230, lf * 0.01, hx('fff3a0'), 0.5, 14)
    ellipse(ctx, 1180, 700, 80, 80); fl(ctx, hx('ffe14d'), 5)
    for cx_, cy_, s_ in ((560 + (lf * 0.4) % 200, 820, 0.8), (1040, 920, 0.6)):
        ellipse(ctx, cx_, cy_, 90 * s_, 34 * s_); fl(ctx, WHITE, 3)
        ellipse(ctx, cx_ + 40 * s_, cy_ - 26 * s_, 56 * s_, 34 * s_); fl(ctx, WHITE, 3)
        ellipse(ctx, cx_ + 4, cy_ + 6, 84 * s_, 26 * s_); setc(ctx, WHITE); ctx.fill()
    # back fence
    ctx.rectangle(-600, 1300, 3000, 300); setc(ctx, hx('ffe2b8')); ctx.fill()
    for x in range(-600, 2400, 70):
        poly(ctx, [(x, GND), (x, 1310), (x + 30, 1280), (x + 60, 1310), (x + 60, GND)]); fl(ctx, hx('fff1dc'), 3)
    ctx.rectangle(-600, 1360, 3000, 16); setc(ctx, hx('e8c9a0')); ctx.fill()
    ctx.rectangle(-600, 1520, 3000, 16); setc(ctx, hx('e8c9a0')); ctx.fill()
    # grass
    ctx.rectangle(-3000, GND, 9000, 3000)
    ctx.set_source(vgrad(ctx, 0, GND, 0, 2300, [(0, hx('7ee06a')), (1, hx('4cc35a'))])); ctx.fill()
    ctx.move_to(-3000, GND); ctx.line_to(6000, GND); ink(ctx, 4); ctx.stroke()
    rnd = random.Random(116)
    for k in range(90):
        gx, gy = rnd.uniform(-400, 2200), rnd.uniform(GND + 20, 2300)
        ctx.move_to(gx - 8, gy); ctx.line_to(gx - 4, gy - 16); ctx.move_to(gx, gy); ctx.line_to(gx + 2, gy - 20)
        ctx.move_to(gx + 8, gy); ctx.line_to(gx + 10, gy - 14)
    setc(ctx, hx('2f9a44')); ctx.set_line_width(3); ctx.stroke()
    for k, x in enumerate(range(380, 1500, 95)):
        flower(ctx, x + 20 * math.sin(k), GND + 6, STRIPES[k % 5], 0.8 + 0.2 * (k % 2))
    tree(ctx, TX1, lf); tree(ctx, TX2, lf)
    birdhouse(ctx, TX2, 1000)
    bunting(ctx, lf)
    butterfly(ctx, 900 + 160 * math.sin(lf * 0.03), 1000 + 50 * math.sin(lf * 0.07), lf)


def dogbed(ctx, x=DOGX, dogon=True, lf=0, g=GND + 90):
    ellipse(ctx, x, g - 10, 130, 36); fl(ctx, hx('b98cff'), 5)
    ellipse(ctx, x, g - 18, 100, 20); setc(ctx, hx('e2d0ff')); ctx.fill()
    if dogon:
        dog(ctx, x - 16, g - 6, 0.4, -1, lf, sleep=True)


def lemonade(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    poly(ctx, [(-26, -60), (26, -60), (20, 20), (-20, 20)]); fl(ctx, hx('fff27a'), 4)
    ctx.move_to(10, -60); ctx.line_to(26, -100); setc(ctx, PINK); ctx.set_line_width(7); ctx.stroke()
    ellipse(ctx, -22, -60, 16, 16); fl(ctx, hx('ffe14d'), 3)
    ctx.restore()


def kid(ctx, lf, eye='happy', mouth='grin', laugh=True):
    j = 8 * abs(math.sin(lf * 0.4)) if laugh else 0
    d = draw(ctx, KIDX, GND + 120 - 186 * KK, KK, -1, KID,
             P(eye=eye, mouth=mouth, lsh=40, lel=110 - j, rsh=-30, rel=-60, head=-6 + j * 0.3))
    lemonade(ctx, d['front'][0] - 10, d['front'][1] + 10, 0.8)
    return d


def set_bg(ctx, lf, kid_on=True, kid_eye='happy', kid_mouth='grin', dogon=True):
    yard(ctx, lf)
    dogbed(ctx, dogon=dogon, lf=lf)
    if kid_on:
        kid(ctx, lf, kid_eye, kid_mouth)


# ------------------------------------------------------------------ hammock
def y_at(x, sag, drop=0):
    u = clamp((x - BX1) / (BX2 - BX1))
    return BY + drop + sag * 4 * u * (1 - u)


def ropes(ctx, drop=0, snapped=False, sw=0.0):
    for tx, bx, sd in ((TX1 + 36, BX1, -1), (TX2 - 36, BX2, 1)):
        if snapped and sd == 1:
            ctx.move_to(tx, TY); ctx.line_to(tx + 10, TY + 110); ink(ctx, 5); ctx.stroke()
            for j in (-1, 0, 1):
                ctx.move_to(tx + 10, TY + 110); ctx.line_to(tx + 10 + j * 12, TY + 136)
            ink(ctx, 3); ctx.stroke()
            continue
        ex = bx + sw
        for j in (-24, 0, 24):
            ctx.move_to(tx, TY); ctx.line_to(ex, BY + drop + j)
        ctx.new_path()
        for j in (-24, 0, 24):
            ctx.move_to(tx, TY); ctx.line_to(ex, BY + drop + j)
        ink(ctx, 3.5); ctx.stroke()
        ellipse(ctx, tx, TY, 16, 22); fl(ctx, hx('e8c9a0'), 3)
    ellipse(ctx, BX1 + sw, BY + drop, 10, 30); fl(ctx, hx('a8693a'), 3)
    if not snapped:
        ellipse(ctx, BX2 + sw, BY + drop, 10, 30); fl(ctx, hx('a8693a'), 3)


def band(ctx, sag, drop, top, bot, sw=0.0, phase=0.0, n=40):
    """fabric band between offsets top..bot from the bed line"""
    xs = [lerp(BX1, BX2, i / n) for i in range(n + 1)]
    ctx.new_path()
    ctx.move_to(xs[0] + sw, y_at(xs[0], sag, drop) + top)
    for x in xs[1:]:
        ctx.line_to(x + sw, y_at(x, sag, drop) + top * (1 - 0.3 * math.sin(math.pi * (x - BX1) / (BX2 - BX1))))
    for x in reversed(xs):
        ctx.line_to(x + sw, y_at(x, sag, drop) + bot * (0.4 + 0.6 * math.sin(math.pi * (x - BX1) / (BX2 - BX1))))
    ctx.close_path()
    path = ctx.copy_path()
    ctx.save(); ctx.clip()
    k = 0
    x = BX1 - 60 + (phase % 60)
    while x < BX2 + 60:
        ctx.rectangle(x + sw, 0, 30, 4000); setc(ctx, STRIPES[k % 6]); ctx.fill()
        x += 30; k += 1
    ctx.restore()
    ctx.new_path(); ctx.append_path(path); ink(ctx, 4.5); ctx.stroke()


def hammock_back(ctx, sag=120, drop=0, snapped=False, sw=0.0, th=1.0):
    ropes(ctx, drop, snapped, sw)
    band(ctx, sag, drop, -40 * th, 10 * th, sw)


def hammock_front(ctx, sag=120, drop=0, sw=0.0, th=1.0):
    band(ctx, sag, drop, -6 * th, 46 * th, sw)


def net(ctx, x, y, rx, ry, a=0.0, phase=0.0):
    """twisted hammock wrap (cocoon) around something"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(a)
    ellipse(ctx, 0, 0, rx, ry); path = ctx.copy_path()
    ctx.save(); ctx.clip()
    k = 0
    for i in range(-14, 14):
        xx = i * 34 + (phase % 34)
        poly(ctx, [(xx, -ry - 20), (xx + 34, -ry - 20), (xx + 34 - ry * 0.8, ry + 20), (xx - ry * 0.8, ry + 20)])
        setc(ctx, STRIPES[(i + 40) % 6]); ctx.fill()
    ctx.restore()
    ctx.new_path(); ctx.append_path(path); ink(ctx, 5); ctx.stroke()
    ctx.restore()


# ------------------------------------------------------------------ people
def at_pivot(ctx, ch, px, py, k, p, f_=1):
    """draw a character so that its hip pivot (rotation centre) sits at (px, py)."""
    S = k * 1.35
    return draw(ctx, px, py + 68 * S - 186 * k, k, f_, ch, p)


def stand(ctx, ch, x, k, p, f_=1, g=GND):
    return draw(ctx, x, g - 186 * k, k, f_, ch, p)


def upside_down(ctx, x, y, lf, eye='shock', mouth='scream', sway=0.0):
    """Dad tangled upside-down; (x, y) = his hips inside the twisted hammock."""
    j = 14 * math.sin(lf * 0.7)
    d = at_pivot(ctx, DAD, x, y, KD, P(eye=eye, mouth=mouth, rot=180 + sway, lsh=165 + j, lel=10, rsh=-165 - j, rel=-10,
                                         lhip=-18, lkn=30, rhip=22, rkn=-30, head=0), 1)
    return d


def tangled(ctx, lf, x=910, y=1215, eye='shock', mouth='scream'):
    sway = 6 * math.sin(lf * 0.12)
    ropes_tw(ctx, x + sway * 4, y - 40)
    d = upside_down(ctx, x + sway * 4, y, lf, eye, mouth, sway)
    net(ctx, x + sway * 4, y - 40, 110, 70, 0.15 + sway * 0.01, lf * 2)
    return d


def ropes_tw(ctx, x, y):
    for tx in (TX1 + 36, TX2 - 36):
        for j in (-16, 0, 16):
            ctx.move_to(tx, TY); ctx.curve_to(lerp(tx, x, 0.5), TY + 30 + j, x - (40 if tx < x else -40), y - 20, x, y + j)
        ink(ctx, 3.5); ctx.stroke()
        ellipse(ctx, tx, TY, 16, 22); fl(ctx, hx('e8c9a0'), 3)


def lying(ctx, ch, px, py, k, eye='closed', mouth='smile', f_=1, arms='behind', rot=78):
    if arms == 'behind':
        a = dict(lsh=-160, lel=-40, rsh=-150, rel=-50)
    elif arms == 'up':
        a = dict(lsh=-150, lel=10, rsh=-140, rel=-10)
    else:
        a = dict(lsh=20, lel=-10, rsh=-10, rel=-10)
    return at_pivot(ctx, ch, px, py, k, P(eye=eye, mouth=mouth, rot=rot, lhip=10, lkn=-10, rhip=-20, rkn=-20, head=-12, **a), f_)


def sitting(ctx, ch, px, py, k, eye='happy', mouth='grin', f_=1, jig=0.0, **kw):
    q = dict(lsh=-30, lel=-80, rsh=40, rel=90)
    q.update(kw)
    return at_pivot(ctx, ch, px, py, k, P(eye=eye, mouth=mouth, lhip=-80, lkn=80, rhip=-70, rkn=70, torso=jig, **q), f_)


def stool(ctx, x, y, a=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a)
    for lx in (-50, 50):
        poly(ctx, [(lx - 8, 0), (lx + 8, 0), (lx * 0.7 + 8, -150), (lx * 0.7 - 8, -150)]); fl(ctx, hx('ff8a1f'), 3)
    ctx.rectangle(-44, -80, 88, 12); fl(ctx, hx('ff8a1f'), 3)
    rect_r(ctx, -70, -175, 140, 30, 10); fl(ctx, hx('ff5fa8'), 4)
    ctx.restore()


def bush(ctx, x, gy, s=1.0, wob=0.0):
    ctx.save(); ctx.translate(x, gy); ctx.scale(s * (1 + 0.06 * wob), s * (1 - 0.05 * wob))
    for bx, by, r in ((-170, -90, 120), (170, -90, 120), (-90, -200, 140), (90, -200, 140), (0, -100, 170)):
        ellipse(ctx, bx + 10 * wob * math.sin(bx), by, r, r); fl(ctx, hx('2fbf62'), 6)
    for bx, by in ((-120, -150), (60, -230), (140, -110), (-30, -60)):
        ellipse(ctx, bx, by, 18, 18); fl(ctx, hx('ff7eb6'), 3)
    ctx.restore()


def stars(ctx, x, y, lf, n=4, r=90):
    for k in range(n):
        a = lf * 0.15 + k * 2 * math.pi / n
        sparkle(ctx, x + r * math.cos(a), y + r * 0.35 * math.sin(a), 22, YEL)


def nope(ctx, t):
    if t <= 0:
        return
    s = 1.6 - 0.6 * eout(min(1, t * 1.5))
    ctx.save(); ctx.translate(540, 1100); ctx.rotate(-0.18); ctx.scale(s, s)
    rect_r(ctx, -230, -70, 460, 140, 20); setc(ctx, (1, 1, 1, 0.92)); ctx.fill_preserve(); setc(ctx, RED); ctx.set_line_width(12); ctx.stroke()
    text(ctx, "NOPE!", 0, 40, 120, RED, ow=0)
    ctx.restore()


# ------------------------------------------------------------------ shot 1: hook
def hook_scene(ctx, lf):
    set_bg(ctx, lf)
    d = tangled(ctx, lf)
    sweat(ctx, d['head'][0] + d['R'] * 0.9, d['head'][1] - d['R'] * 0.2, lf, 0.9)
    return d


def s1(ctx, f, lf=None):
    lf = f if lf is None else lf
    z = 1.28 + 0.03 * eio(pop(lf, 0, 54))
    ctx.save(); cam(ctx, 910, 1350, z, 0, 3 + shake_at(lf, [0], 6, 8), f)
    hook_scene(ctx, lf)
    ctx.restore()
    card(ctx, 'p1', f, -6 if lf == f else f - lf - 6)
    t = 1 if lf == f else pop(lf, 0, 3)
    label2(ctx, "\"JUST...", "RELAX!!\"", WHITE, t, 124, col2=GOLD, y=1440)


# ------------------------------------------------------------------ shot 2: sit -> flip -> thud
def s2(ctx, f):
    il = f - 60   # 0..100
    z = 1.25 + 0.1 * eio(pop(il, 40, 70))
    ctx.save(); cam(ctx, 910, 1320, z, 0, shake_at(il, [58], 10, 18), f)
    set_bg(ctx, il + 60, kid_eye='shock' if 46 <= il < 70 else 'happy', kid_mouth='open' if 46 <= il < 70 else 'grin')
    if il < 28:
        hammock_back(ctx); hammock_front(ctx)
        stand(ctx, DAD, 860, KD, P(eye='smug', mouth='grin', lsh=-30, lel=-110, rsh=130, rel=40, head=-6, torso=-4), 1)
    elif il < 46:
        u = eio(pop(il, 28, 36))
        sag = 120 + 50 * u
        hammock_back(ctx, sag)
        px, py = 910, y_at(910, sag) - 30
        if u < 1:
            stand(ctx, DAD, lerp(860, 910, u), KD, P(eye='smug', mouth='grin', lhip=-60 * u, lkn=60 * u, rhip=-50 * u, rkn=50 * u,
                                                     lsh=-30, lel=-80, rsh=40, rel=90), 1, g=lerp(GND, py + 68 * KD * 1.35 + 20, u))
        else:
            wob = 10 * math.sin(il * 0.9)
            sitting(ctx, DAD, px, py, KD, 'smug', 'grin', jig=wob * 0.5, lsh=-60 + wob, rsh=60 - wob)
        hammock_front(ctx, sag)
    elif il < 58:
        u = eio(pop(il, 46, 58))
        a = -360 * u
        hammock_back(ctx, 170 - 60 * u, th=math.cos(math.radians(a)))
        r_ = 120
        px = 910 + r_ * math.sin(math.radians(a)) * 0.6; py = y_at(910, 150) - r_ * math.cos(math.radians(a)) + r_ * 0.0 + 200 * u * u
        at_pivot(ctx, DAD, px, py - 20, KD, P(eye='shock', mouth='scream', rot=a, lhip=-80, lkn=80, rhip=-70, rkn=70,
                                               lsh=-150, lel=-20, rsh=150, rel=20), 1)
        hammock_front(ctx, 170 - 60 * u, th=math.cos(math.radians(a)))
        for k in range(6):
            ctx.move_to(800 + k * 40, 1050 + k * 30); ctx.line_to(760 + k * 40, 1250 + k * 30)
        setc(ctx, (1, 1, 1, 0.8)); ctx.set_line_width(7); ctx.stroke()
    else:
        sw = 40 * math.sin((il - 58) * 0.45) * math.exp(-(il - 58) * 0.05)
        hammock_back(ctx, 120, sw=sw); hammock_front(ctx, 120, sw=sw)
        d = at_pivot(ctx, DAD, 960, GND + 40, KD, P(eye='closed', mouth='wavy', rot=-88, lhip=10, lkn=0, rhip=-10, rkn=0,
                                                     lsh=-170, lel=0, rsh=-175, rel=0, head=8), 1)
        stars(ctx, d['head'][0], d['head'][1] - d['R'] * 1.1, il)
        if il < 72:
            rnd = random.Random(5)
            for k in range(8):
                ph = clamp((il - 58) / 14)
                ellipse(ctx, 960 + rnd.uniform(-300, 300) * (0.4 + ph), GND + 60 - 60 * ph, 30 * (1 - ph) + 4, 18 * (1 - ph) + 3)
                setc(ctx, (0.95, 0.9, 0.8, 0.8 * (1 - ph))); ctx.fill()
    ctx.restore()
    if il < 28:
        label2(ctx, "\"Relaxing?", "EASY.\"", WHITE, pop(il, 2, 6), 124, col2=MINT, y=1440)
    elif il < 46:
        label(ctx, "*creak...*", 540, 1440, 96, GOLD, 0.03, pop(il, 30, 34))
    elif il < 58:
        label(ctx, "*FWIP!*", 540, 640, 140, CYAN, -0.05, pop(il, 46, 49))
    else:
        label(ctx, "*THUD!*", 540, 640, 140, ORANGE, 0.05, pop(il, 58, 61))
        if il >= 70:
            label(ctx, "\"...ow.\"", 540, 1440, 130, WHITE, 0.03, pop(il, 70, 74))


# ------------------------------------------------------------------ shot 3: try montage (Dutch tilt)
TRIES = [("TRY #1:", "THE RUN-UP."), ("TRY #2:", "SLOWLY..."), ("TRY #3:", "THE STEP STOOL.")]


def burrito(ctx, cx, cy, lf, spin):
    """Dad rolled up in the hammock; head pokes out on the right, shoes on the left."""
    rnd_a = 0.04 * math.sin(spin * 0.8)
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rnd_a)
    for sd in (-1, 1):
        ellipse(ctx, 250, sd * 20 + 6, 36, 18); fl(ctx, DAD['shoes'], 4)
    face(ctx, DAD, P(eye='shock', mouth='open'), -250, -10, 80, -0.2 * math.sin(spin * 0.5))
    net(ctx, 0, 0, 240, 72, 0.0, spin * 18)
    ctx.restore()


def s3(ctx, f):
    il = f - 160   # 0..150
    i, c = min(2, il // 50), il - 50 * min(2, il // 50)
    rot = (7, -7, 7)[i]
    hits = ([34], [22], [20])[i]
    ctx.save(); cam(ctx, (980, 910, 900)[i], 1320, 1.22, rot, shake_at(c, hits, 8, 16), f)
    set_bg(ctx, il + 160, kid_on=(i != 0), kid_eye='happy', kid_mouth='grin')
    if i == 0:   # run-up and leap clean over it into the bush
        bw = 0.0
        if c >= 34:
            bw = math.sin((c - 34) * 0.9) * math.exp(-(c - 34) * 0.08) * 3
        bounce = 50 * math.sin(max(0, c - 26) * 0.6) * math.exp(-max(0, c - 26) * 0.08) if c >= 26 else 0
        hammock_back(ctx, 120 + bounce); hammock_front(ctx, 120 + bounce)
        if c < 20:
            run = math.sin(c * 1.2) * 45
            stand(ctx, DAD, lerp(500, 760, c / 20), KD, P(eye='glare', mouth='grin', torso=12, lsh=60 + run, lel=-60, rsh=-60 - run, rel=-60,
                                                            lhip=-run, lkn=30, rhip=run, rkn=30), 1)
        elif c < 34:
            u = (c - 20) / 14
            x = lerp(760, 1240, u); g = GND - 520 * math.sin(math.pi * u) + 120 * u
            stand(ctx, DAD, x, KD, P(eye='shock' if u > 0.5 else 'happy', mouth='scream' if u > 0.5 else 'grin', torso=30 + 60 * u,
                                     lsh=-150, lel=-10, rsh=-150, rel=10, lhip=-50, lkn=60, rhip=30, rkn=20), 1, g=g)
        else:
            at_pivot(ctx, DAD, 1240, 1300, KD, P(eye='closed', mouth='wavy', rot=168, lhip=-25, lkn=20, rhip=25, rkn=-20,
                                                  lsh=150, lel=0, rsh=-150, rel=0), 1)
        bush(ctx, 1240, GND + 60, 1.0, bw)
    elif i == 1:  # lies down slowly... then the hammock rolls him into a burrito
        if c < 22:
            u = eio(pop(c, 0, 16))
            sag = 120 + 50 * u
            hammock_back(ctx, sag)
            if c < 8:
                stand(ctx, DAD, 880, KD, P(eye='smug', mouth='flat', lsh=-20, lel=-40, rsh=20, rel=40, lhip=-20, lkn=40, rhip=-10, rkn=30), 1)
            else:
                lying(ctx, DAD, 770, y_at(770, sag) - 50 - 40 * (1 - u), KD, 'closed' if c > 14 else 'smug', 'smile', rot=78 * u)
            hammock_front(ctx, sag)
        else:
            ropes(ctx, 50)
            spin = (c - 22) * (1.0 if c < 40 else 0.3)
            burrito(ctx, 910, BY + 80, c, spin)
            if c < 40:
                for k in range(3):
                    a0 = spin * 0.6 + k * 2.1
                    ctx.new_path(); ctx.arc(910, BY + 80, 300 + k * 18, a0, a0 + 0.8); setc(ctx, (1, 1, 1, 0.8)); ctx.set_line_width(7); ctx.stroke()
    else:         # step stool -> tips -> flipped upside-down again
        if c < 20:
            hammock_back(ctx, 120)
            stool(ctx, 820, GND + 20)
            lift = eio(pop(c, 6, 18))
            stand(ctx, DAD, 820, KD, P(eye='smug', mouth='grin', lsh=-50, lel=-60, rsh=50, rel=60,
                                       lhip=-70 * lift, lkn=70 * lift, rhip=0, rkn=0, torso=8 * lift), 1, g=GND - 155)
            hammock_front(ctx, 120)
        else:
            u = eio(pop(c, 20, 28))
            stool(ctx, 820 - 140 * u, GND + 20 + 0 * u, -1.5 * u)
            if c < 28:
                hammock_back(ctx, 120, th=math.cos(math.pi * u))
                at_pivot(ctx, DAD, 910, lerp(1260, 1250, u), KD, P(eye='shock', mouth='scream', rot=180 * u, lsh=-150, lel=-20, rsh=150, rel=20,
                                                                    lhip=-40, lkn=40, rhip=30, rkn=-30), 1)
                hammock_front(ctx, 120, th=math.cos(math.pi * u))
            else:
                d = tangled(ctx, c * 3)
                sweat(ctx, d['head'][0] + d['R'] * 0.9, d['head'][1] - d['R'] * 0.2, c, 0.9)
    ctx.restore()
    label2(ctx, TRIES[i][0], TRIES[i][1], GOLD, pop(c, 0, 4), 88, col2=WHITE, y=470)
    if i == 0:
        if 26 <= c < 34:
            label(ctx, "*BOING!*", 540, 1440, 120, PINK, -0.03, pop(c, 26, 29))
        if c >= 34:
            label(ctx, "*CRASH!*", 540, 1440, 130, ORANGE, 0.04, pop(c, 34, 37))
        nope(ctx, pop(c, 40, 46))
    if i == 1:
        if 22 <= c < 34:
            label(ctx, "*SPIN SPIN!*", 540, 1440, 120, CYAN, -0.03, pop(c, 22, 25))
        elif c >= 34:
            label(ctx, "\"...burrito.\"", 540, 1440, 120, WHITE, 0.03, pop(c, 34, 38))
        nope(ctx, pop(c, 42, 48))
    if i == 2:
        if 20 <= c < 30:
            label(ctx, "*CLATTER!*", 540, 1440, 120, ORANGE, 0.04, pop(c, 20, 23))
        elif c >= 30:
            label(ctx, "\"...AGAIN?!\"", 540, 1440, 120, WHITE, -0.03, pop(c, 30, 34))
        nope(ctx, pop(c, 42, 48))


# ------------------------------------------------------------------ shot 4: the one close-up (upside-down)
def s4(ctx, f):
    il = f - 310   # 0..70
    z = 1.0 + 0.07 * eio(il / 70)
    ctx.set_source(vgrad(ctx, 0, 0, 0, H, [(0, hx('7ee06a')), (0.22, hx('7ee06a')), (0.22, hx('ffe2b8')), (0.4, hx('ffe2b8')),
                                           (0.4, hx('9fdcff')), (1, hx('d6f4ff'))])); ctx.paint()
    ctx.save(); cam(ctx, 540, 960, z, 0, shake_at(il, [36], 8, 14), f)
    rays(ctx, 540, 1060, 200, 900, il * 0.02, (1, 1, 1), 0.3, 16)
    sw = 0.08 * math.sin(il * 0.15)
    face(ctx, DAD, P(eye='glare', mouth='grin' if il < 36 else 'scream'), 540, 1060, 200, math.pi + sw)
    net(ctx, 540 + 300 * math.sin(sw), 620, 300, 110, 0.05 + sw, il * 1.5)
    for tx in (60, 1020):
        ctx.move_to(tx, 300); ctx.line_to(540, 560); ink(ctx, 5); ctx.stroke()
    sweat(ctx, 780, 1150, il, 1.2)
    twitch(ctx, 300, 1300, il, 1.4)
    ctx.restore()
    label(ctx, "\"I'm SMARTER...", 540, 1370, 104, WHITE, -0.03, pop(il, 3, 7))
    if il >= 36:
        label(ctx, "...than a HAMMOCK!!\"", 540, 1480, 96, GOLD, 0.03, pop(il, 36, 40))


# ------------------------------------------------------------------ shot 5: finally relaxing -> everyone piles in -> SNAP
def s5(ctx, f):
    lf = f - 380
    if lf >= 250:
        return s1(ctx, f, f - 630)
    if lf < 96:
        zoom, cy = 1.25 + 0.05 * eio(lf / 96), 1300
    elif lf < 168:
        u = eio(pop(lf, 96, 110))
        zoom, cy = lerp(1.3, 1.2, u) + 0.06 * eio(pop(lf, 130, 168)), lerp(1300, 1250, u)
    elif lf < 175:
        zoom, cy = 1.2, 1300
    else:
        zoom, cy = 1.25, 1420
    ctx.save(); cam(ctx, 910, cy, zoom, 0, shake_at(lf, [122, 168, 174], 10, 18), f)
    dog_in = lf >= 62; kid_in = lf >= 88; mom_in = lf >= 122
    snapped = lf >= 168
    fall = ein(pop(lf, 168, 175))
    set_bg(ctx, lf + 380, kid_on=lf < 74, kid_eye='happy', dogon=lf < 50)
    sag = 120 + (40 if lf >= 20 else 0) + (25 if dog_in else 0) + (45 if kid_in else 0) + (60 if mom_in else 0)
    creak = 3 * math.sin(lf * 0.7) if 122 <= lf < 168 else 0
    drop = fall * (GND - 40 - BY - sag * 0.6)
    sag_eff = sag * (1 - 0.6 * fall)
    if lf < 175:
        hammock_back(ctx, sag_eff, drop, snapped=snapped, sw=creak)
    else:
        ropes(ctx, 0, True)
        ctx.move_to(TX1 + 36, TY); ctx.line_to(BX1 - 40, GND - 30); ink(ctx, 4); ctx.stroke()
    base = lambda x: y_at(x, sag_eff, drop) + creak
    if lf < 175:
        # Dad lying
        de = 'closed' if lf < 62 else ('normal' if lf < 88 else 'shock')
        dm = 'smile' if lf < 62 else ('flat' if lf < 88 else 'open')
        if lf < 20:
            u = eio(pop(lf, 0, 10))
        d = lying(ctx, DAD, 760, base(760) - 50, KD, de, dm, arms='behind' if lf < 88 else 'up')
        if dog_in:
            u = eio(pop(lf, 50, 62))
            dx, dy = (lerp(DOGX, 960, u), lerp(GND + 80, base(960) - 50, u) - 260 * math.sin(math.pi * u)) if lf < 62 else (960, base(960) - 52)
            dog(ctx, dx, dy, 0.4, -1, lf, sleep=lf >= 66)
        if kid_in:
            u = eio(pop(lf, 74, 88))
            kx = lerp(KIDX, 860, u); ky = lerp(GND + 40, base(860) - 40, u) - 280 * math.sin(math.pi * u)
            if lf < 88:
                at_pivot(ctx, KID, kx, ky, KK, P(eye='happy', mouth='grin', lsh=-150, lel=-20, rsh=150, rel=20, lhip=-40, lkn=60, rhip=-30, rkn=50), -1)
            else:
                sitting(ctx, KID, 860, base(860) - 40, KK, 'happy', 'grin', -1, lsh=-150, lel=-20, rsh=150, rel=20)
        if lf >= 96:
            u = eio(pop(lf, 96, 116))
            if lf < 116:
                stand(ctx, MOM, lerp(300, 660, u), KM, P(eye='happy', mouth='grin', lsh=-30, lel=-100, rsh=30, rel=40,
                                                        lhip=12 * math.sin(lf * 0.8), rhip=-12 * math.sin(lf * 0.8)), 1)
            elif lf < 122:
                u2 = eio(pop(lf, 116, 122))
                at_pivot(ctx, MOM, lerp(660, 720, u2), lerp(GND - 96 * KM * 1.35 * 0.7, base(720) - 40, u2) - 120 * math.sin(math.pi * u2), KM,
                         P(eye='happy', mouth='grin', lsh=-150, lel=-20, rsh=150, rel=20, lhip=-50, lkn=60, rhip=-40, rkn=50), 1)
            else:
                dm2 = sitting(ctx, MOM, 720, base(720) - 40, KM, 'happy' if lf < 150 else 'shock', 'grin' if lf < 150 else 'open', 1,
                              lsh=30, lel=-110, rsh=40, rel=-120)
                book(ctx, dm2['front'][0] + 20, dm2['front'][1] - 30, 0.7, 0.1)
        hammock_front(ctx, sag_eff, drop, sw=creak)
        if lf < 50:
            for j in range(3):
                sparkle(ctx, d['head'][0] - 80 + j * 90, d['head'][1] - 220 - 12 * math.sin(lf * 0.3 + j), 18, YEL)
        if 130 <= lf < 168:   # fraying right rope
            fx, fy = lerp(TX2 - 36, BX2, 0.25), lerp(TY, BY, 0.25)
            for j in range(5):
                a = j * 1.2 + lf * 0.5
                ctx.move_to(fx, fy); ctx.line_to(fx + 30 * math.cos(a), fy + 30 * math.sin(a))
            ink(ctx, 3); ctx.stroke()
    else:
        # the pile on the grass; the dog curls up alone in the fallen hammock
        rest = 0
        ctx.save(); ctx.translate(1230, GND + 70)
        net(ctx, 0, 0, 200, 46, -0.05, 0)
        ctx.restore()
        dog(ctx, 1230, GND + 50, 0.42, -1, lf, sleep=True)
        dd = at_pivot(ctx, DAD, 720, GND - 10, KD, P(eye='closed' if lf < 215 else 'glare', mouth='wavy' if lf < 215 else 'flat', rot=88,
                                                    lhip=10, lkn=-10, rhip=-10, rkn=-10, lsh=-150, lel=0, rsh=40, rel=0, head=-8), 1)
        stand(ctx, MOM, 470, KM, P(eye='closed', mouth='wavy', rot=10, lsh=-120, lel=-20, rsh=60, rel=-30, lhip=-80, lkn=80, rhip=-70, rkn=70), 1, g=GND + 60)
        book(ctx, 560, GND + 80, 0.7, 0.6)
        sitting(ctx, KID, 800, GND - 90, KK, 'closed', 'wavy', -1, lsh=-140, lel=-20, rsh=140, rel=20)
        for x_, y_ in ((dd['head'][0], dd['head'][1] - 170), (800, GND - 420), (470, GND - 430)):
            stars(ctx, x_, y_, lf, 3, 60)
        if lf < 188:
            rnd = random.Random(9)
            for k in range(12):
                ph = clamp((lf - 174) / 14)
                ellipse(ctx, 900 + rnd.uniform(-450, 450) * (0.4 + ph), GND + 60 - 80 * ph, 34 * (1 - ph) + 4, 20 * (1 - ph) + 3)
                setc(ctx, (0.95, 0.9, 0.8, 0.8 * (1 - ph))); ctx.fill()
        if lf >= 215:
            twitch(ctx, dd['head'][0] + 90, dd['head'][1] - 120, lf, 0.8)
    ctx.restore()
    # labels
    if lf < 50:
        label(ctx, "*ahhh~*", 540, 470, 110, MINT, 0.03, pop(lf, 2, 6))
        label2(ctx, "\"FINALLY...", "RELAXING.\"", WHITE, pop(lf, 10, 14), 116, col2=MINT, y=1440)
    elif lf < 96:
        if lf >= 60:
            if lf < 86: label(ctx, "*plop*", 540, 470, 110, PINK, 0.04, pop(lf, 60, 63))
        if lf >= 86:
            label(ctx, "*plop!*", 540, 470, 120, GOLD, -0.04, pop(lf, 86, 89))
        if lf >= 66:
            label(ctx, "\"...hey.\"", 540, 1440, 120, WHITE, -0.03, pop(lf, 66, 70))
    elif lf < 130:
        if lf < 120:
            label2(ctx, "\"Ooh! Room", "for ME?\"", WHITE, pop(lf, 98, 102), 110, col2=PINK, y=1440)
        else:
            label(ctx, "*PLOP!!*", 540, 470, 140, PINK, 0.04, pop(lf, 120, 123))
    elif lf < 168:
        card(ctx, 'p2', lf, 130)
        label(ctx, "*creak... creak...*", 540, 1460, 92, GOLD, -0.03, pop(lf, 134, 138))
    elif lf < 200:
        if lf < 175: label(ctx, "*SNAP!*", 540, 470, 140, RED, -0.05, pop(lf, 168, 171))
        if lf >= 175:
            label(ctx, "*THUD!!*", 540, 470, 140, ORANGE, 0.04, pop(lf, 175, 178))
    elif lf < 215:
        label(ctx, "*snore~*", 540, 470, 110, CYAN, 0.03, pop(lf, 200, 204))
    else:
        label2(ctx, "\"...of", "COURSE.\"", WHITE, pop(lf, 217, 221), 124, col2=GOLD, y=1440)


SHOTS = [(0, s1), (60, s2), (160, s3), (310, s4), (380, s5)]
CUTS = (60, 160, 210, 260, 310, 380, 630)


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
                              "-i", "out/dad_vs_hammock_audio.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-profile:v", "high", "-level", "4.2",
                              "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-g", "30", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                              "-shortest", "-movflags", "+faststart", sys.argv[2]], stdin=subprocess.PIPE)
        for f in range(N):
            p.stdin.write(bytes(render(f).get_data()))
        p.stdin.close(); p.wait()
