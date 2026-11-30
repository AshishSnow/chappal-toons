"""'JUST ONE MARSHMALLOW'. Original, general-audience comedy short, 22s (winter / hot-cocoa season).
Hook:   cosy winter kitchen medium shot (snowy window, fridge with magnets, jars, clock, gingham table): the kid behind
        a cocoa mug with a WOBBLING marshmallow tower taller than him, guilty grin, Mom holding the EMPTY bag upside down
        "JUST ONE!" + caption 'JUST ONE MARSHMALLOW:'.
Beat 1: Mom drops ONE marshmallow in *plop* "Hot cocoa! With ONE marshmallow." -> kid "OKAY! ONE!"
Beat 2: Mom turns to the fridge -> kid grabs the bag *plop plop plop* -> Mom turns back -> kid hides the bag, angel face
        "...one."
Beat 3: low angle push-in: kid upends the WHOLE bag *FWUMP!* -> the tower shoots up "Perfect."
        wide: Mom turns "THE WHOLE BAG?!" *wobble wobble*
Close-up (the one face shot): smug kid "Technically..." "...it's ONE TOWER."
Topple: *creak...* the tower leans -> *TIMBERRR!* -> crashes onto Mom *BOING! BOING!* marshmallows everywhere,
        one lands on her head -> Mom "...that's IT." -> she scoops them all up "CONFISCATED."
Twist:  PLOT TWIST: MOM'S MUG. pan: Mom's own mug with a HUGE marshmallow dome *slurp* blissful -> kid "...MOM?!" ->
        Mom with a marshmallow mustache "Grown-up RULES." -> she drops ONE marshmallow in the kid's mug *plop*
        "There. ONE." -> kid "...ONE?!" -> hook loop."""
from eng3 import *
import doodle, sys, subprocess, random, os
from doodle import INK, fl, ink, draw
from scenes6 import pop, sparkle, shake_at
from scenes32 import label, rect_r, face, rays
from scenes48 import label2
from scenes58 import sweat, twitch
import scenes84
from scenes84 import kitchen, FLOOR, GND, TX0, TX1, TY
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
COCOA = hx('8a4a2a'); COCOA_L = hx('b06a3e')
MALLOW = [hx('fffdf6'), hx('ffe1ec'), hx('fffdf6'), hx('e3f7ff'), hx('fffdf6'), hx('fff3c4')]
MOM = dict(doodle.MOM_G, shirt=hx('8a3cff'), pants=hx('2f4a8a'), shoes=hx('ff8a1f'))
KID = dict(doodle.BOY, hood=False, shades=False, shirt=hx('ff3b5c'), pants=hx('3d7bff'), shoes=hx('ffc93c'))
N = 660
KM, KK = 1.08, 0.94
MOMX, KIDX = 640, 1210
MUGX = 985
MUGTOP = TY - 150           # rim of the kid's mug
PH = 36                     # marshmallow stack pitch

CAPS = {'p1': [[("JUST ONE ", OUT), ("MARSHMALLOW:", PINK)]],
        'p2': [[("PLOT TWIST:", RED)], [("MOM'S ", OUT), ("MUG.", PURPLE)]]}
scenes13.CAPS = CAPS
card = _card13


# ------------------------------------------------------------------ props
def mallow(ctx, x, y, s=1.0, a=0.0, i=0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    c = MALLOW[i % len(MALLOW)]
    rect_r(ctx, -26, -19, 52, 38, 14); fl(ctx, c, 3.5)
    ellipse(ctx, 0, -12, 20, 6); setc(ctx, (1, 1, 1, 0.9)); ctx.fill()
    ctx.move_to(-18, 10); ctx.line_to(18, 10); setc(ctx, dark(c, 0.9)); ctx.set_line_width(3); ctx.stroke()
    ctx.restore()


def mug(ctx, x, top, s=1.0, lf=0, steam=True, col=hx('ff5f6d'), deco=WHITE):
    """big cocoa mug, rim centre at (x, top)"""
    w, h = 150 * s, 150 * s
    ctx.new_path(); ctx.arc(x + w * 0.52, top + h * 0.45, 42 * s, -1.5, 1.5); ink(ctx, 26 * s); ctx.stroke()
    ctx.new_path(); ctx.arc(x + w * 0.52, top + h * 0.45, 42 * s, -1.5, 1.5); setc(ctx, col); ctx.set_line_width(16 * s); ctx.stroke()
    rect_r(ctx, x - w / 2, top, w, h, 22 * s); fl(ctx, col, 5)
    ellipse(ctx, x, top + 4 * s, w / 2, 16 * s); fl(ctx, COCOA, 4)
    ellipse(ctx, x - 20 * s, top + 1 * s, 26 * s, 6 * s); setc(ctx, COCOA_L); ctx.fill()
    for k in range(3):                                          # little snowflake dots
        sx_, sy_ = x - 40 * s + 40 * s * k, top + 80 * s + (14 * s if k == 1 else 0)
        for a in range(3):
            ang = a * math.pi / 3
            ctx.move_to(sx_ - 14 * s * math.cos(ang), sy_ - 14 * s * math.sin(ang)); ctx.line_to(sx_ + 14 * s * math.cos(ang), sy_ + 14 * s * math.sin(ang))
        setc(ctx, deco); ctx.set_line_width(4 * s); ctx.stroke()
    if steam:
        for k in range(2):
            ox = x - 20 * s + 40 * s * k
            wv = 7 * math.sin(lf * 0.18 + k)
            ctx.move_to(ox, top - 14 * s); ctx.curve_to(ox - 16 * s, top - 40 * s - wv, ox + 16 * s, top - 64 * s, ox + wv, top - 96 * s)
        setc(ctx, (1, 1, 1, 0.8)); ctx.set_line_width(6 * s); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()


def tower(ctx, x, top, n, lean=0.0, lf=0, wob=0.0, grow=None):
    """stack of n marshmallows on the rim; lean in radians (neg = to the left), wob = wobble amplitude"""
    if n <= 0:
        return
    ctx.save(); ctx.translate(x, top)
    nn = int(math.ceil(n))
    for i in range(nn):
        h = i / max(1, nn)
        a = lean * h * 1.25 + wob * math.sin(lf * 0.35 + i * 0.25) * h ** 1.5 * 0.12
        ctx.save(); ctx.rotate(a)
        jx = 9 * math.sin(i * 2.3)
        sc = 1.0
        if i == nn - 1 and n < nn:
            sc = eio((n - (nn - 1)) * 1.0)
        mallow(ctx, jx, -14 - i * PH * sc ** 0.3, 1.05 * sc, 0.12 * math.sin(i * 1.7), i)
        ctx.restore()
    ctx.restore()


def tower_pt(i, lean, x=MUGX, top=MUGTOP, n=22):
    a = lean * (i / n) * 1.25
    h = 14 + i * PH
    return x + h * math.sin(a), top - h * math.cos(a)


def bag(ctx, x, y, a=0.0, s=1.0, full=1.0):
    """marshmallow bag (no text, no logo), centre (x, y)"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    w = 110 + 20 * full
    ctx.new_path()
    ctx.move_to(-w / 2, -90); ctx.curve_to(-w / 2 - 14, -20, -w / 2 - 14, 60, -w / 2 + 6, 100)
    ctx.line_to(w / 2 - 6, 100); ctx.curve_to(w / 2 + 14, 60, w / 2 + 14, -20, w / 2, -90); ctx.close_path()
    fl(ctx, hx('6fc3ff'), 5)
    rect_r(ctx, -w / 2 - 4, -110, w + 8, 26, 6); fl(ctx, hx('ffffff'), 4)       # crimped top
    for k in range(-3, 4):
        ctx.move_to(k * 16, -108); ctx.line_to(k * 16, -88)
    ink(ctx, 2); ctx.stroke()
    ellipse(ctx, 0, 10, 46, 40); fl(ctx, WHITE, 3)                          # clear window
    if full > 0.05:
        for k, (dx, dy) in enumerate(((-14, 18), (16, 22), (0, -4))):
            mallow(ctx, dx, dy, 0.5, 0.2 * k, k + 1)
    for k in range(4):
        sparkle(ctx, -w / 2 + 18 + k * (w - 36) / 3, 76, 7, WHITE)
    ctx.restore()


def mom_mug(ctx, x, top, lf=0, s=1.0, sip=0.0, n_left=1.0):
    """Mom's mug: a giant dome heap of marshmallows"""
    mug(ctx, x, top, s, lf, False, hx('8a3cff'), hx('ffd1f0'))
    rnd = random.Random(77)
    pts = []
    for row in range(8):
        cnt = 9 - row
        for j in range(cnt):
            px = (j - (cnt - 1) / 2) * 40 + rnd.uniform(-6, 6) + (8 if row % 2 else 0)
            py = -14 - row * 30 + rnd.uniform(-4, 4)
            pts.append((px, py, rnd.uniform(-0.4, 0.4), row * 7 + j))
    keep = int(len(pts) * n_left + 0.999)
    for px, py, a, i in pts[:keep]:
        mallow(ctx, x + px * s, top + py * s, 0.95 * s, a, i)


def floor_mess(ctx, t=200, seed=9):
    for (x, y, a, i) in scatter(t, seed):
        mallow(ctx, x, y, 0.95, a, i)


_SC = {}


def scatter(t, seed=9, n=22, lean=-1.35):
    """marshmallows flying from the toppled tower and bouncing on floor / table, t frames after impact"""
    key = (int(t), seed)
    if key in _SC:
        return _SC[key]
    rnd = random.Random(seed)
    out = []
    for i in range(1, n):
        x, y = tower_pt(i, lean)
        vx = rnd.uniform(-9, 7); vy = rnd.uniform(-26, -10)
        floor = FLOOR + rnd.uniform(30, 260)
        if x > TX0 - 30:
            floor = TY - 18
        a = 0; va = rnd.uniform(-0.3, 0.3)
        for _ in range(int(t)):
            vy += 2.4; x += vx; y += vy; a += va
            if x > TX0 - 30 and y > TY - 18 and floor < FLOOR:
                y = TY - 18
            if y > floor:
                y = floor; vy = -vy * 0.42; vx *= 0.7; va *= 0.6
                if abs(vy) < 3:
                    vy = 0
        out.append((x, y, a, i))
    _SC[key] = out
    return out


# ------------------------------------------------------------------ people
def stand(ctx, ch, x, k, p, f_=1, g=GND):
    p = dict(p); p['head'] = p.get('head', 0) + 1.5 * math.sin(_F[0] * 0.11 + x * 0.013)
    return draw(ctx, x, g - 186 * k, k, f_, ch, p)


def kid(ctx, lf, eye='happy', mouth='grin', p=None, x=KIDX):
    q = dict(eye=eye, mouth=mouth, lsh=30, lel=-60, rsh=70, rel=-60, head=-3)
    q.update(p or {})
    return stand(ctx, KID, x, KK, P(**q), -1, GND - 150)


def mom(ctx, lf, eye='glare', mouth='flat', p=None, f_=1, x=MOMX):
    q = dict(eye=eye, mouth=mouth, lsh=14, lel=-20, rsh=40, rel=-30, head=-3)
    q.update(p or {})
    return stand(ctx, MOM, x, KM, P(**q), f_)


def table(ctx):
    scenes84.table(ctx, plate=False)
    # little extras on the table: a spoon and a napkin
    rect_r(ctx, 1200, TY - 14, 90, 14, 6); fl(ctx, hx('9fe0d0'), 3)


def world(ctx, lf, mess=0):
    kitchen(ctx, lf)
    # pet bed with a sleepy cat by the fridge
    ellipse(ctx, 470, FLOOR + 40, 120, 42); fl(ctx, hx('ff9fc4'), 5)
    ellipse(ctx, 470, FLOOR + 26, 86, 26); setc(ctx, hx('ffd1e3')); ctx.fill()
    ellipse(ctx, 470, FLOOR + 6, 62, 32); fl(ctx, hx('ffb35c'), 4)
    ellipse(ctx, 520, FLOOR - 8, 28, 24); fl(ctx, hx('ffb35c'), 4)
    for sx_ in (508, 532):
        poly(ctx, [(sx_ - 9, FLOOR - 26), (sx_, FLOOR - 46), (sx_ + 9, FLOOR - 26)]); fl(ctx, hx('ffb35c'), 3)
    for ex in (512, 530):
        ctx.move_to(ex - 5, FLOOR - 8); ctx.line_to(ex + 5, FLOOR - 8)
    ink(ctx, 3); ctx.stroke()
    if mess:
        floor_mess(ctx)


def kid_mug(ctx, lf, n=1, lean=0.0, wob=0.0):
    mug(ctx, MUGX, MUGTOP, 1.0, lf, n <= 2)
    tower(ctx, MUGX, MUGTOP, n, lean, lf, wob)


def sweat_d(ctx, d, lf):
    sweat(ctx, d['head'][0] + d['R'] * 0.9, d['head'][1] - d['R'] * 0.6, lf, 1.0)


# ------------------------------------------------------------------ shot 1: hook
def hook_scene(ctx, lf):
    world(ctx, lf)
    m = mom(ctx, lf, 'glare', 'flat', p=dict(rsh=115, rel=10, lsh=60, lel=-100, head=4))
    bag(ctx, m['front'][0] + 50, m['front'][1] - 40, math.pi, 0.75, 0.0)       # empty, upside down
    d = kid(ctx, lf, 'happy', 'grin', p=dict(rsh=95, rel=-20, lsh=60, lel=-90, head=-6))
    table(ctx)
    kid_mug(ctx, lf, 14, 0.0, 1.0)
    sweat_d(ctx, d, lf)


def s1(ctx, f, lf=None):
    lf = f if lf is None else lf
    z = 1.12 + 0.04 * eio(pop(lf, 0, 54))
    ctx.save(); cam(ctx, 930, 1200, z, 0, shake_at(lf, [0], 5, 8), f)
    hook_scene(ctx, lf)
    ctx.restore()
    card(ctx, 'p1', f, -6 if lf == f else f - lf - 6)
    t = 1 if lf == f else pop(lf, 0, 3)
    label(ctx, "\"JUST ONE!\"", 540, 1470, 140, WHITE, -0.03, t)


# ------------------------------------------------------------------ shot 2: ONE -> plop plop plop -> FWUMP
def s2(ctx, f):
    il = f - 60   # 0..140
    if il < 44:   # Mom drops ONE in
        c = il
        ctx.save(); cam(ctx, 900, 1250, 1.2, -1.0, 0, f)
        world(ctx, f)
        m = mom(ctx, c, 'happy', 'open' if (c // 5) % 2 and c < 24 else 'smile', p=dict(rsh=100, rel=-30, head=6))
        bx, by = m['front'][0] + 30, m['front'][1] - 60
        bag(ctx, bx, by, 2.2, 0.75, 1.0)
        d = kid(ctx, c, 'happy' if c < 26 else 'normal', 'grin' if c < 26 else 'open',
                p=dict(head=-6 + (8 * math.sin(c * 0.6) if c >= 26 else 0)))
        table(ctx)
        n = 1 if c >= 16 else 0
        kid_mug(ctx, c, n)
        if 6 <= c < 16:
            u = (c - 6) / 10
            mallow(ctx, lerp(bx + 30, MUGX, u), lerp(by + 40, MUGTOP - 14, u) - 60 * math.sin(math.pi * u), 1.0, u * 3, 0)
        ctx.restore()
        if c < 26:
            label2(ctx, "\"Hot cocoa! With", "ONE marshmallow.\"", WHITE, pop(c, 2, 6), 100, col2=PINK, y=1440)
            if c >= 16:
                label(ctx, "*plop*", 540, 520, 96, WHITE, 0.03, pop(c, 16, 19))
        else:
            label(ctx, "\"OKAY! ONE!\"", 540, 1470, 132, GOLD, -0.03, pop(c, 26, 30))
        return
    if il < 92:   # Mom turns away -> plop plop plop -> turns back
        c = il - 44   # 0..48
        ctx.save(); cam(ctx, 930, 1230, 1.14, 1.0, 0, f)
        world(ctx, f)
        back = c >= 36
        if not back:
            mom(ctx, c, 'normal', 'smile', p=dict(rsh=150, rel=-40, lsh=60, lel=-60, head=-8), f_=-1, x=MOMX - 40)
            # she is busy at the fridge: humming notes
            for k in range(2):
                y = 900 - (c * 3 + k * 40) % 120
                text(ctx, "~", MOMX - 170 - 30 * k, y, 60, PURPLE, ow=0, shadow=False)
        else:
            mom(ctx, c, 'glare', 'flat', p=dict(head=10), x=MOMX - 40)
        n = 1 + min(6, max(0, (c - 6) / 4.5)) if c >= 6 else 1
        n = min(n, 7)
        if not back:
            d = kid(ctx, c, 'smug', 'grin', p=dict(rsh=125, rel=10, lsh=60, lel=-90, head=4))
            table(ctx)
            kid_mug(ctx, c, n, 0, 0.6)
            bag(ctx, d['front'][0] - 95, d['front'][1] - 40, 2.4 + 0.15 * math.sin(c * 1.2), 0.75, 0.8)
            if c >= 6:
                ph = ((c - 6) % 4.5) / 4.5
                mallow(ctx, MUGX + 10, lerp(d['front'][1] - 20, MUGTOP - 14 - n * PH, ph), 1.0, ph * 2, int(c))
        else:
            d = kid(ctx, c, 'happy', 'smile', p=dict(rsh=-30, rel=-40, lsh=-30, lel=-40, head=-10))
            table(ctx)
            kid_mug(ctx, c, 7, 0, 0.6)
            # halo
            hx_, hy_ = d['head']; R = d['R']
            ellipse(ctx, hx_, hy_ - R * 1.25, R * 0.6, R * 0.16); setc(ctx, INK); ctx.set_line_width(12); ctx.stroke_preserve()
            setc(ctx, GOLD); ctx.set_line_width(7); ctx.stroke()
            sparkle(ctx, hx_ - R * 1.1, hy_ - R * 0.9, 22, GOLD)
        ctx.restore()
        if not back:
            label(ctx, "*plop plop plop*", 540, 520, 96, WHITE, 0.03, pop(c, 8, 11))
        else:
            label(ctx, "*glance*", 540, 520, 90, CYAN, -0.03, pop(c, 36, 39))
            label(ctx, "\"...one.\"", 540, 1470, 140, WHITE, -0.03, pop(c, 38, 42))
        return
    c = il - 92   # 0..48 low angle push-in: the WHOLE bag
    z = 0.95 + 0.06 * eio(c / 48)
    ctx.save(); cam(ctx, 1050, 880, z, 3.0, shake_at(c, [10], 10, 14), f)
    world(ctx, f)
    d = kid(ctx, c, 'glare' if c < 10 else 'happy', 'grin', p=dict(rsh=170, rel=10, lsh=150, lel=10, head=6))
    table(ctx)
    n = 7 + 15 * eio(pop(c, 8, 22))
    kid_mug(ctx, c, n, 0, 1.0)
    bx, by = MUGX + 40, min(d['front'][1] - 60, MUGTOP - 14 - n * PH - 120)
    bag(ctx, bx, by, math.pi, 0.95, 1 - pop(c, 8, 22))
    if 8 <= c < 24:
        speed_lines(ctx, MUGX, by + 200, 4, math.pi / 2, 40, 500, (1, 1, 1))
        rnd = random.Random(int(c))
        for k in range(5):
            mallow(ctx, MUGX + rnd.uniform(-60, 60), by + 120 + rnd.uniform(0, 260), 0.9, rnd.uniform(-1, 1), k)
    if c >= 24:
        for k in range(3):
            sparkle(ctx, MUGX - 120 + 120 * k, MUGTOP - 14 - 22 * PH - 30 + 30 * math.sin(c * 0.3 + k), 22, GOLD)
    ctx.restore()
    if c < 24:
        label(ctx, "*FWUMP!*", 540, 520, 140, ORANGE, -0.04, pop(c, 9, 12))
    else:
        label(ctx, "\"Perfect.\"", 540, 1470, 140, GOLD, -0.03, pop(c, 24, 28))


# ------------------------------------------------------------------ shot 3: THE WHOLE BAG?! -> close-up ONE TOWER
def wide(ctx, f, c, z=0.98, cx=920, cy=1080, rot=0.0, shake=0):
    ctx.save(); cam(ctx, cx, cy, z, rot, shake, f)


def s3(ctx, f):
    il = f - 200   # 0..100
    if il < 50:
        c = il
        wide(ctx, f, c, 0.94, 920, 980, -1.0)
        world(ctx, f)
        m = mom(ctx, c, 'shock', 'scream', p=dict(rsh=150, rel=-20, lsh=150, lel=-20, head=10))
        d = kid(ctx, c, 'happy', 'grin', p=dict(rsh=95, rel=-20, lsh=60, lel=-90, head=-6))
        table(ctx)
        kid_mug(ctx, c, 22, 0, 1.6)
        sweat_d(ctx, d, c)
        bag(ctx, 850, TY - 60, 0.4, 0.7, 0.0)
        ctx.restore()
        label(ctx, "*wobble wobble*", 540, 420, 84, CYAN, 0.03, pop(c, 14, 17))
        label2(ctx, "\"THE WHOLE", "BAG?!\"", WHITE, pop(c, 2, 6), 124, col2=RED, y=1460)
        return
    c = il - 50   # 0..50 the face close-up
    ctx.set_source(vgrad(ctx, 0, 0, 0, H, [(0, hx('ffd6e6')), (1, hx('fff3d0'))])); ctx.paint()
    rnd = random.Random(3)
    for k in range(14):                                            # floating marshmallows in the background
        x = rnd.uniform(60, 1020); y = (rnd.uniform(0, H) - c * rnd.uniform(1, 3)) % H
        mallow(ctx, x, y, rnd.uniform(0.8, 1.4), rnd.uniform(-1, 1) + c * 0.02, k)
    z = 1.0 + 0.05 * eio(c / 50)
    ctx.save(); cam(ctx, 540, 980, z, 0, 0, f)
    face(ctx, KID, P(eye='smug', mouth='grin', head=0), 540, 1000, 205, 0.06, 1)
    mallow(ctx, 540 + 240, 1220, 1.6, -0.3, 1)
    ctx.restore()
    if c < 22:
        label(ctx, "\"Technically...\"", 540, 1470, 120, WHITE, -0.03, pop(c, 2, 6))
    else:
        label2(ctx, "\"...it's ONE", "TOWER.\"", WHITE, pop(c, 22, 26), 136, col2=GOLD, y=1440)


# ------------------------------------------------------------------ shot 4: TIMBER -> marshmallow rain -> CONFISCATED
def s4(ctx, f):
    il = f - 300   # 0..130
    if il < 66:
        c = il
        hit = 38
        lean = -0.10 * eio(c / 20) - (1.25 * eio(pop(c, 22, hit)) ** 1.6 if c >= 22 else 0)
        wide(ctx, f, c, 0.94, 900, 980, 0.0, shake_at(c, [hit], 12, 22))
        world(ctx, f)
        if c < hit:
            m = mom(ctx, c, 'shock', 'scream' if c >= 22 else 'open', p=dict(rsh=150, rel=-30, lsh=150, lel=-30, head=12))
        else:
            m = mom(ctx, c, 'closed', 'wavy', p=dict(rsh=120, rel=-60, lsh=120, lel=-60, head=-8, rot=-4))
        d = kid(ctx, c, 'shock', 'open', p=dict(rsh=150, rel=-20, lsh=150, lel=-20, head=4))
        table(ctx)
        if c < hit:
            kid_mug(ctx, c, 22, lean, 0.4)
        else:
            kid_mug(ctx, c, 1)
            for (x, y, a, i) in scatter(c - hit):
                mallow(ctx, x, y, 0.95, a, i)
            hx_, hy_ = m['head']; R = m['R']
            mallow(ctx, hx_ + 6, hy_ - R * 1.0, 1.3, -0.25, 1)
            for k in range(4):                                     # impact stars
                a = k * 1.6 + c * 0.2
                sparkle(ctx, hx_ + math.cos(a) * R * 1.3, hy_ - R * 0.7 + math.sin(a) * R * 0.3, 18, GOLD)
        ctx.restore()
        if c < 22:
            label(ctx, "*creak...*", 540, 560, 96, WHITE, 0.03, pop(c, 4, 7))
        elif c < hit:
            label(ctx, "*TIMBERRR!*", 540, 560, 136, ORANGE, -0.04, pop(c, 22, 25))
        else:
            label(ctx, "*BOING! BOING!*", 540, 560, 112, PINK, 0.04, pop(c, hit, hit + 3))
        return
    c = il - 66   # 0..64 aftermath: that's IT -> CONFISCATED (scoops them up)
    wide(ctx, f, c, 1.12, 860, 1250, 1.5)
    scoop = c >= 30
    world(ctx, f, mess=0)
    rest = scatter(200)
    keep = rest if not scoop else rest[:max(0, int(len(rest) * (1 - pop(c, 30, 44))))]
    for (x, y, a, i) in keep:
        mallow(ctx, x, y, 0.95, a, i)
    if not scoop:
        m = mom(ctx, c, 'closed', 'frown', p=dict(rsh=40, rel=-20, lsh=20, lel=-10, head=-6))
        hx_, hy_ = m['head']; R = m['R']
        mallow(ctx, hx_ + 6, hy_ - R * 1.0, 1.3, -0.25, 1)
    else:
        m = mom(ctx, c, 'glare', 'grin', p=dict(rsh=60, rel=-100, lsh=60, lel=-100, head=-2))
        # armful of marshmallows
        hx_, hy_ = m['front']
        rnd = random.Random(5)
        for k in range(int(4 + 12 * pop(c, 30, 44))):
            mallow(ctx, hx_ - 30 + rnd.uniform(-70, 70), hy_ + 10 - rnd.uniform(0, 60), 0.9, rnd.uniform(-0.5, 0.5), k)
    d = kid(ctx, c, 'shock', 'flat', p=dict(rsh=95, rel=-80, lsh=60, lel=-90, head=-4))
    table(ctx)
    kid_mug(ctx, c, 1)
    ctx.restore()
    if not scoop:
        label(ctx, "\"...that's IT.\"", 540, 1470, 132, WHITE, -0.03, pop(c, 4, 8))
    else:
        label(ctx, "*scoop!*", 540, 560, 96, WHITE, 0.03, pop(c, 30, 33))
        label(ctx, "\"CONFISCATED.\"", 540, 1470, 130, RED, -0.03, pop(c, 32, 36))


# ------------------------------------------------------------------ shot 5: Mom's mug -> Grown-up RULES -> ONE
def s5(ctx, f):
    lf = f - 430
    if lf >= 200:
        return s1(ctx, f, f - 630)
    if lf < 120:   # pan to Mom with her dome mug, sip, mustache, Grown-up RULES
        c = lf
        px = lerp(1080, 880, eio(c / 26))
        wide(ctx, f, c, 1.1, px, 1180, -1.0)
        world(ctx, f)
        sip = c >= 34 and c < 62
        m = mom(ctx, c, 'closed' if sip else ('smug' if c >= 62 else 'happy'), 'smile' if not sip else 'flat',
                p=dict(rsh=120 if sip else 80, rel=-110 if sip else -80, lsh=30, lel=-20, head=-8 if sip else -2))
        hx_, hy_ = m['front']
        mom_mug(ctx, hx_ + 50, hy_ - (90 if sip else 20), c, 1.1)
        if c >= 62:   # marshmallow mustache
            hhx, hhy = m['head']; R = m['R']
            ctx.save(); ctx.translate(hhx + R * 0.12, hhy + R * 0.42)
            for k in range(-2, 3):
                ellipse(ctx, k * R * 0.11, 0, R * 0.08, R * 0.06); fl(ctx, WHITE, 2.5)
            ctx.restore()
        if sip:
            for k in range(3):
                sparkle(ctx, m['head'][0] - 120 + 120 * k, m['head'][1] - 150 + 20 * math.sin(c * 0.4 + k), 20, PINK)
        d = kid(ctx, c, 'shock' if c < 62 else 'glare', 'scream' if 44 <= c < 62 else 'frown', p=dict(head=-6))
        table(ctx)
        kid_mug(ctx, c, 1)
        ctx.restore()
        card(ctx, 'p2', c, 2)
        if c < 34:
            pass
        elif c < 62:
            label(ctx, "*sluuurp*", 540, 640, 96, WHITE, 0.03, pop(c, 34, 37))
            if c >= 44:
                label(ctx, "\"...MOM?!\"", 540, 1470, 140, CYAN, -0.03, pop(c, 44, 48))
        else:
            label2(ctx, "\"Grown-up", "RULES.\"", WHITE, pop(c, 62, 66), 136, col2=PURPLE, y=1440)
        return
    c = lf - 120   # 0..80 she drops ONE into the kid's mug -> ...ONE?!
    wide(ctx, f, c, 1.18, 960, 1200, 1.0)
    world(ctx, f)
    m = mom(ctx, c, 'smug', 'grin', p=dict(rsh=110 if c < 26 else 80, rel=-40, lsh=30, lel=-20, head=4), x=MOMX + 60)
    hx_, hy_ = m['front']
    if c < 26:
        mx = hx_ + 20
        mallow(ctx, mx + (MUGX - mx) * eio(pop(c, 12, 22)), hy_ - 10 + (MUGTOP - 14 - hy_ + 10) * pop(c, 12, 22) ** 2, 1.0, 0.3, 1) if c >= 12 else mallow(ctx, mx, hy_ - 10, 1.0, 0.3, 1)
    d = kid(ctx, c, 'normal' if c < 40 else 'glare', 'flat' if c < 40 else 'scream', p=dict(head=-8 if c < 40 else 6,
            rsh=150 if c >= 40 else 70, rel=-20 if c >= 40 else -60, lsh=150 if c >= 40 else 30, lel=-20 if c >= 40 else -60))
    table(ctx)
    kid_mug(ctx, c, 1 if c < 22 else 2)
    ctx.restore()
    if c < 22:
        label(ctx, "\"There. ONE.\"", 540, 1470, 132, PURPLE, -0.03, pop(c, 2, 6))
    elif c < 40:
        label(ctx, "*plop*", 540, 560, 96, WHITE, 0.03, pop(c, 22, 25))
        label(ctx, "\"There. ONE.\"", 540, 1470, 132, PURPLE, -0.03, 1)
    else:
        label(ctx, "\"...ONE?!\"", 540, 1470, 150, RED, 0.04, pop(c, 40, 43))


SHOTS = [(0, s1), (60, s2), (200, s3), (300, s4), (430, s5)]
CUTS = (60, 104, 152, 200, 250, 300, 366, 430, 550, 630)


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
                              "-i", "out/one_marshmallow_audio.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-profile:v", "high", "-level", "4.2",
                              "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-g", "30", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                              "-shortest", "-movflags", "+faststart", sys.argv[2]], stdin=subprocess.PIPE)
        for f in range(N):
            p.stdin.write(bytes(render(f).get_data()))
        p.stdin.close(); p.wait()
