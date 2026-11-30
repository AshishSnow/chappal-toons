"""'I'M NOT COLD!'. Original, general-audience comedy short, 22s (first snowy school morning, early December).
Hook:   snowy front yard at the school-bus stop (house with wreath, pine, mailbox, BUS STOP sign, little snowman):
        the kid in a T-shirt + shorts, blue and shivering, arms crossed, snow falling; Mom in a puffer + beanie
        holding out his coat, glaring: "I'M NOT COLD!" + caption 'KIDS WHO "AREN'T COLD":'.
Beat 1: Mom "Put your COAT on." -> kid "I'M. NOT. COLD." *chatter chatter*.
Beat 2: push-in: snow piles on his head *FLUMP!*, an icicle grows on his nose *tink!* -> "...it's like SUMMER."
Beat 3: low angle: a gust *WHOOSH* -> the kid freezes solid in an ice block *CRACK!* -> muffled "...toasty."
        wide: Mom facepalm, coat drooping "...UNBELIEVABLE."
Twist:  the front door *CREAK*: Dad strolls out in a T-shirt, shorts + sandals with his coffee "Morning!" ->
        Mom "...NOT YOU TOO." -> the one face close-up: frosty Dad "Real men don't GET cold."
        PLOT TWIST: HE GETS IT FROM DAD. -> *CRACK!* Dad freezes too, two ice blocks "...toasty." x2
Payoff: Mom thaws both with a hair dryer *WHIRRR* -> soaked, chattering duo "...OK. A LITTLE cold." -> Mom holds
        out the coat -> DAD snatches it "Thanks, honey!" -> kid "HEY!!" -> hook loop."""
from eng3 import *
import doodle, sys, subprocess, random, os
from doodle import INK, fl, ink, draw
from scenes6 import pop, sparkle, shake_at
from scenes32 import label, rect_r, face, rays
from scenes48 import label2
from scenes58 import sweat, twitch
import scenes85
from scenes85 import blob, hat, snow_fall
from scenes108 import hair_dryer, plug, icicle_face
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
SNOW = hx('f7fbff'); SNOW_S = hx('cfe3f7'); ICE = hx('a8d8ff'); ICEBLUE = hx('8fc3ff')
KSKIN = hx('f3c29a'); DSKIN = hx('d9a079')
MOM = dict(doodle.MOM_G, shirt=hx('ff5fa8'), pants=hx('3d5a9e'), shoes=hx('7a4a2c'), sleeve=1.0)
N = 660
GND = 1560
HZ = 1190
KK, KM, KD = 0.98, 1.12, 1.14
MOMX, KIDX, DADX = 470, 770, 1080
DOORX = 995           # door centre (house cx 760 -> door 910..1080)

CAPS = {'p1': [[("KIDS WHO ", OUT), ("\"AREN'T COLD\":", BLUE)]],
        'p2': [[("PLOT TWIST:", RED)], [("HE GETS IT ", OUT), ("FROM DAD.", ORANGE)]]}
scenes13.CAPS = CAPS
card = _card13


def kid_ch(cold):
    sk = mix(KSKIN, ICEBLUE, clamp(cold))
    return dict(doodle.BOY, hood=False, shades=False, shirt=hx('ffc93c'), sleeve=0.42, skin=sk, pants=sk, shoes=hx('ff4d5e'))


def dad_ch(cold):
    sk = mix(DSKIN, ICEBLUE, clamp(cold))
    return dict(doodle.DAD, shirt=hx('2fc4b2'), sleeve=0.42, skin=sk, pants=sk, shoes=hx('8a5a3a'))


def mix(a, b, t):
    return tuple(lerp(a[i], b[i], t) for i in range(3))


# ------------------------------------------------------------------ props
def coat(ctx, x, y, s=1.0, a=0.0, col=hx('1f8bff')):
    """kid's puffy coat hanging from its collar at (x, y)"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    for sd in (-1, 1):   # sleeves
        rect_r(ctx, sd * 70 - 22, 10, 44, 150, 20); fl(ctx, dark(col, 0.9), 5)
    rect_r(ctx, -66, 0, 132, 180, 26); fl(ctx, col, 5)
    for k in range(3):
        ctx.move_to(-62, 50 + k * 45); ctx.line_to(62, 50 + k * 45)
    setc(ctx, dark(col, 0.82)); ctx.set_line_width(4); ctx.stroke()
    ctx.move_to(0, 12); ctx.line_to(0, 176); ink(ctx, 4); ctx.stroke()
    ellipse(ctx, 0, 4, 46, 16); fl(ctx, hx('ffffff'), 4)          # fluffy collar
    ctx.restore()


def mug(ctx, x, y, s=1.0, lf=0, steam=True, frozen=False):
    rect_r(ctx, x - 24 * s, y - 30 * s, 48 * s, 56 * s, 10 * s); fl(ctx, hx('ff8a1f'), 4)
    ctx.new_path(); ctx.arc(x + 26 * s, y - 2 * s, 14 * s, -1.4, 1.4); ink(ctx, 6); ctx.stroke()
    if steam:
        for k in range(2):
            ox = x - 8 * s + 16 * k * s
            w = 0 if frozen else 6 * math.sin(lf * 0.2 + k)
            ctx.move_to(ox, y - 36 * s); ctx.curve_to(ox - 12 * s, y - 56 * s - w, ox + 12 * s, y - 70 * s, ox, y - 90 * s)
        setc(ctx, (0.85, 0.95, 1, 1) if frozen else (1, 1, 1, 0.85)); ctx.set_line_width(8 if frozen else 5); ctx.stroke()


def bus_stop(ctx, x, gy):
    ctx.rectangle(x - 9, gy - 520, 18, 520); fl(ctx, hx('9aa3b8'), 5)
    rect_r(ctx, x - 110, gy - 640, 220, 150, 16); fl(ctx, hx('ffd23f'), 6)
    text(ctx, "BUS", x, gy - 590, 52, OUT, ow=0, shadow=False)
    text(ctx, "STOP", x, gy - 535, 52, OUT, ow=0, shadow=False)
    ellipse(ctx, x, gy - 646, 100, 18); fl(ctx, SNOW, 4)


def mini_snowman(ctx, sx, sy, lf):
    for r, cy in ((80, -80), (58, -205), (44, -296)):
        ellipse(ctx, sx, sy + cy, r, r * 0.95); fl(ctx, WHITE, 5)
    for ex in (-15, 15):
        ellipse(ctx, sx + ex, sy - 306, 6, 7); setc(ctx, INK); ctx.fill()
    poly(ctx, [(sx, sy - 294), (sx, sy - 282), (sx + 44, sy - 290)]); fl(ctx, ORANGE, 3)
    ctx.move_to(sx - 40, sy - 255); ctx.curve_to(sx - 12, sy - 240, sx + 12, sy - 240, sx + 40, sy - 255)
    setc(ctx, INK); ctx.set_line_width(20); ctx.stroke_preserve(); setc(ctx, RED); ctx.set_line_width(13); ctx.stroke()
    # tiny beanie
    ctx.new_path(); ctx.arc(sx, sy - 322, 40, math.pi * 1.05, math.pi * 1.95); ctx.close_path(); fl(ctx, PURPLE, 4)
    ellipse(ctx, sx, sy - 366, 12, 11); fl(ctx, WHITE, 3)
    # stick arms, one waving
    ctx.move_to(sx - 55, sy - 210); ctx.line_to(sx - 130, sy - 250 + 12 * math.sin(lf * 0.15))
    ctx.move_to(sx + 55, sy - 210); ctx.line_to(sx + 125, sy - 175); ink(ctx, 7); ctx.stroke()


def open_door(ctx, u):
    """darken the door opening, door leaf swings in (u 0 closed .. 1 open)"""
    if u <= 0:
        return
    x0, x1, y0, y1 = 910, 1080, 880, HZ
    ctx.rectangle(x0, y0, x1 - x0, y1 - y0); fl(ctx, hx('ffe3a0'), 6)          # warm hallway light
    ctx.rectangle(x0 + 10, y0 + 10, x1 - x0 - 20, 60); setc(ctx, hx('ffd070')); ctx.fill()
    w = (x1 - x0) * (1 - 0.8 * u)
    rect_r(ctx, x0, y0, w, y1 - y0, 8); fl(ctx, hx('ff6b5a'), 6)


def world(ctx, lf, door=0.0):
    scenes85.sky(ctx, lf)
    # neighbour house far right + my house
    scenes85.house(ctx, 2000, hx('c8b8ff'), hx('3d8bff'), False, lf, False)
    scenes85.house(ctx, 760, hx('ffe08a'), hx('ff6b5a'), True, lf, False)
    open_door(ctx, door)
    # lawn
    ctx.rectangle(-3000, HZ, 9000, 4000); setc(ctx, SNOW); ctx.fill()
    ctx.move_to(-3000, HZ); ctx.line_to(6000, HZ); ink(ctx, 6); ctx.stroke()
    for k in range(-10, 40):
        x = k * 137 % 3600 - 800; y = HZ + 40 + (k * 61) % 520
        ellipse(ctx, x, y, 60, 10); setc(ctx, SNOW_S); ctx.fill()
    # front path from the door to the sidewalk + porch step
    poly(ctx, [(930, HZ), (1060, HZ), (1180, 1700), (850, 1700)]); fl(ctx, hx('c3cad8'), 5)
    rect_r(ctx, 890, HZ - 6, 210, 40, 6); fl(ctx, hx('aab3c4'), 5)
    # sidewalk
    ctx.rectangle(-3000, 1640, 9000, 160); setc(ctx, hx('c3cad8')); ctx.fill()
    ctx.move_to(-3000, 1640); ctx.line_to(6000, 1640); ctx.move_to(-3000, 1800); ctx.line_to(6000, 1800); ink(ctx, 5); ctx.stroke()
    for k in range(-10, 30):
        ctx.move_to(k * 220, 1640); ctx.line_to(k * 220 - 30, 1800)
    setc(ctx, hx('aab3c4')); ctx.set_line_width(4); ctx.stroke()
    ctx.rectangle(-3000, 1800, 9000, 2000); setc(ctx, SNOW); ctx.fill()
    # snow banks + bushes with snow caps
    blob(ctx, -200, 320, HZ + 80, 120, 41, lw=5)
    blob(ctx, 1250, 1650, HZ + 60, 110, 42, lw=5)
    # pine left, mailbox, bus stop, snowman
    scenes85.pine(ctx, 40, HZ + 160, 1.0)
    ctx.rectangle(232, 1340, 16, 230); fl(ctx, hx('8a5a3a'), 4)
    rect_r(ctx, 180, 1280, 120, 70, 30); fl(ctx, hx('3d8bff'), 5)
    ellipse(ctx, 240, 1276, 66, 18); fl(ctx, SNOW, 4)
    bus_stop(ctx, 1420, 1720)
    mini_snowman(ctx, 1720, 1600, lf)
    # a little bird on the mailbox
    bx = 280
    ellipse(ctx, bx, 1255, 26, 21); fl(ctx, RED, 4)
    ellipse(ctx, bx + 18, 1236, 15, 15); fl(ctx, RED, 3)
    poly(ctx, [(bx + 31, 1238), (bx + 45, 1242), (bx + 31, 1246)]); fl(ctx, ORANGE, 2)
    ellipse(ctx, bx + 22, 1232, 3, 4); setc(ctx, INK); ctx.fill()


# ------------------------------------------------------------------ people
def stand(ctx, ch, x, k, p, f_=1, g=GND):
    p = dict(p); p['head'] = p.get('head', 0) + 1.5 * math.sin(_F[0] * 0.11 + x * 0.013)
    return draw(ctx, x, g - 186 * k, k, f_, ch, p)


def shorts(ctx, x, k, col, g=GND, jx=0.0):
    S = k * 1.35
    hy = g - 68 * S
    rect_r(ctx, x + jx - 50 * S, hy - 14 * S, 100 * S, 34 * S, 10 * S); fl(ctx, col, max(2.6, 3 * S))
    ctx.move_to(x + jx, hy - 6 * S); ctx.line_to(x + jx, hy + 18 * S); ink(ctx, 3 * S); ctx.stroke()


CROSS = dict(rsh=-60, rel=-120, lsh=60, lel=110)


def kid(ctx, x, lf, cold=0.5, eye='glare', mouth='flat', shiver=1.0, p=None, f_=1, k=KK):
    j = shiver * 4 * math.sin(lf * 2.7)
    q = dict(CROSS, eye=eye, mouth=mouth, head=-2 + shiver * 2 * math.sin(lf * 3.1))
    q.update(p or {})
    ch = kid_ch(cold)
    d = stand(ctx, ch, x + j, k, P(**q), f_)
    shorts(ctx, x, k, hx('3d7bff'), jx=j)
    # redraw the crossed arms over the shorts? (arms sit at chest level, shorts at the hips - no overlap)
    return d


def dad(ctx, x, lf, cold=0.0, eye='happy', mouth='grin', shiver=0.0, p=None, f_=1, g=GND, k=KD, mug_on=True, lf_mug=0):
    j = shiver * 4 * math.sin(lf * 2.5 + 1)
    q = dict(eye=eye, mouth=mouth, rsh=100, rel=-110, lsh=14, lel=-20, head=-2)
    q.update(p or {})
    d = stand(ctx, dad_ch(cold), x + j, k, P(**q), f_, g)
    shorts(ctx, x, k, hx('ff8a1f'), g, j)
    if mug_on:
        mug(ctx, d['front'][0] + 6 * f_, d['front'][1] - 16, 0.95 * k / KD, lf_mug or lf, True, cold > 0.9)
    return d


def mom(ctx, x, lf, eye='glare', mouth='flat', p=None, coat_on=True, f_=1):
    q = dict(eye=eye, mouth=mouth, rsh=78, rel=-10, lsh=14, lel=-20, head=-3)
    q.update(p or {})
    d = stand(ctx, MOM, x, KM, P(**q), f_)
    hat(ctx, d, hx('8a3cff'))
    if coat_on:
        coat(ctx, d['front'][0] + 8 * f_, d['front'][1] - 10, 0.85, 0.08 * math.sin(lf * 0.2))
    return d


def snow_cap(ctx, d, amt, seed=5):
    if amt <= 0:
        return
    hx_, hy_ = d['head']; R = d['R']
    blob(ctx, hx_ - R * 0.95, hx_ + R * 0.95, hy_ - R * 0.78, R * 0.9 * amt, seed, lw=4)


def nose_icicle(ctx, d, amt, f_=1):
    if amt <= 0:
        return
    hx_, hy_ = d['head']; R = d['R']
    x = hx_ + f_ * R * 0.12; y = hy_ + R * 0.34
    poly(ctx, [(x - R * 0.07, y), (x + R * 0.07, y), (x, y + R * 0.55 * amt)]); fl(ctx, ICE, 3)


def ice_block(ctx, d, x, u, k, g=GND, w=None, seed=1):
    """translucent ice block growing from the feet up (u 0..1) around a character"""
    if u <= 0:
        return
    hx_, hy_ = d['head']; R = d['R']
    top = hy_ - R * 1.35
    w = w or 170 * k
    hgt = (g + 24 - top) * clamp(u)
    y0 = g + 24 - hgt
    rect_r(ctx, x - w, y0, 2 * w, hgt, 26); setc(ctx, (0.66, 0.86, 1.0, 0.55)); ctx.fill_preserve()
    setc(ctx, (0.3, 0.55, 0.85, 0.9)); ctx.set_line_width(7); ctx.stroke()
    # shine streaks + frost
    ctx.save(); rect_r(ctx, x - w, y0, 2 * w, hgt, 26); ctx.clip()
    for i, (dx, L) in enumerate(((-0.7, 0.5), (-0.5, 0.3), (0.55, 0.35))):
        ctx.move_to(x + dx * w, y0 + 40 + i * 30); ctx.line_to(x + dx * w + 60, y0 + 40 + i * 30 + 60)
        ctx.move_to(x + dx * w, y0 + 40 + i * 30); ctx.line_to(x + dx * w, y0 + 40 + i * 30 + hgt * L)
    setc(ctx, (1, 1, 1, 0.75)); ctx.set_line_width(9); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    ctx.restore()
    if u >= 1:
        rnd = random.Random(seed)
        for kk in range(3):
            sparkle(ctx, x + rnd.uniform(-w, w), top + rnd.uniform(0, 200), 18 + 6 * math.sin(_F[0] * 0.3 + kk), WHITE)
        blob(ctx, x - w * 0.9, x + w * 0.9, top + 6, 40, seed + 3, lw=4)


def drips(ctx, x, y0, lf, n=6, w=150):
    for k in range(n):
        u = (lf * 0.05 + k / n) % 1
        dx = x - w + 2 * w * ((k * 0.37) % 1)
        ellipse(ctx, dx, y0 + 300 * u, 9, 13); setc(ctx, (0.45, 0.7, 1, 0.9 * (1 - u))); ctx.fill()


def puddle(ctx, x, w, a=1.0):
    ellipse(ctx, x, GND + 20, w, 30); setc(ctx, (0.55, 0.78, 1, 0.7 * a)); ctx.fill()


def chatter_marks(ctx, d, lf, f_=1):
    hx_, hy_ = d['head']; R = d['R']
    for s_ in (-1, 1):
        x = hx_ + s_ * R * 1.15
        for i in range(2):
            ctx.move_to(x + s_ * i * 16, hy_ + R * 0.2 - 18 + 4 * math.sin(lf * 3 + i)); ctx.line_to(x + s_ * i * 16, hy_ + R * 0.2 + 18)
    ink(ctx, 5); ctx.stroke()


# ------------------------------------------------------------------ shot 1: hook
def hook_scene(ctx, lf):
    world(ctx, lf)
    m = mom(ctx, MOMX, lf, 'glare', 'flat', p=dict(rsh=70 + 4 * math.sin(lf * 0.4)))
    d = kid(ctx, KIDX, lf, 0.55, 'glare', 'wavy', 1.0)
    chatter_marks(ctx, d, lf)
    snow_cap(ctx, d, 0.25)
    snow_fall(ctx, lf, 26, 0.85)


def s1(ctx, f, lf=None):
    lf = f if lf is None else lf
    z = 1.12 + 0.04 * eio(pop(lf, 0, 54))
    ctx.save(); cam(ctx, 640, 1300, z, 0, shake_at(lf, [0], 5, 8), f)
    hook_scene(ctx, lf)
    ctx.restore()
    card(ctx, 'p1', f, -6 if lf == f else f - lf - 6)
    t = 1 if lf == f else pop(lf, 0, 3)
    label(ctx, "\"I'M NOT COLD!\"", 540, 1470, 124, WHITE, -0.03, t)


# ------------------------------------------------------------------ shot 2: put your coat on -> NOT COLD -> snow + icicle
def s2(ctx, f):
    il = f - 60   # 0..140
    if il < 68:
        c = il
        z = 1.2
        ctx.save(); cam(ctx, 620, 1290, z, -1.2, 0, f)
        world(ctx, f)
        if c < 32:
            mom(ctx, MOMX, c, 'glare', 'open' if (c // 5) % 2 else 'flat', p=dict(rsh=60 + 22 * eio(c / 10)))
            d = kid(ctx, KIDX, c, 0.6, 'normal', 'flat', 1.0, p=dict(head=8))
        else:
            mom(ctx, MOMX, c, 'shock', 'flat', p=dict(rsh=80))
            d = kid(ctx, KIDX, c, 0.62, 'glare', 'scream' if (c // 4) % 2 else 'wavy', 1.4, p=dict(head=-6))
            chatter_marks(ctx, d, c)
        snow_cap(ctx, d, 0.3)
        snow_fall(ctx, f, 26, 0.85)
        ctx.restore()
        if c < 32:
            label2(ctx, "\"Put your", "COAT on.\"", WHITE, pop(c, 2, 6), 116, col2=PINK, y=1440)
        else:
            label2(ctx, "\"I'M. NOT.", "COLD.\"", WHITE, pop(c, 32, 36), 132, col2=CYAN, y=1440)
            label(ctx, "*chatter chatter*", 540, 450, 84, CYAN, 0.03, pop(c, 40, 43))
        return
    c = il - 68   # 0..72 push-in on the kid
    z = 1.5 + 0.1 * eio(c / 72)
    ctx.save(); cam(ctx, KIDX, 1250, z, 1.5, shake_at(c, [6], 4, 6), f)
    world(ctx, f)
    cold = 0.65 + 0.3 * eio(c / 60)
    d = kid(ctx, KIDX, c, cold, 'glare' if c < 46 else 'happy', 'wavy' if c < 46 else 'grin', 1.3)
    chatter_marks(ctx, d, c)
    snow_cap(ctx, d, 0.3 + 1.0 * eio(pop(c, 4, 10)), 7)
    nose_icicle(ctx, d, eio(pop(c, 24, 34)))
    snow_fall(ctx, f, 40, 0.9, 9)
    ctx.restore()
    if c < 24:
        label(ctx, "*FLUMP!*", 540, 450, 120, WHITE, -0.04, pop(c, 5, 8))
    elif c < 46:
        label(ctx, "*tink!*", 540, 450, 116, CYAN, 0.04, pop(c, 26, 29))
    if c >= 46:
        label2(ctx, "\"...it's like", "SUMMER.\"", WHITE, pop(c, 46, 50), 120, col2=GOLD, y=1440)


# ------------------------------------------------------------------ shot 3: freeze -> UNBELIEVABLE
def s3(ctx, f):
    il = f - 200   # 0..100
    if il < 52:   # low angle: gust -> ice block
        c = il
        z = 1.45
        ctx.save(); cam(ctx, KIDX + 40, 1260, z, 4.5, shake_at(c, [22], 9, 12), f)
        world(ctx, f)
        frozen = c >= 22
        d = kid(ctx, KIDX, c if not frozen else 22, 0.95 if not frozen else 1.0, 'shock' if c >= 10 else 'glare',
                'scream' if 10 <= c < 22 else 'wavy' if not frozen else 'flat', 0.0 if frozen else 1.6)
        snow_cap(ctx, d, 1.3, 7)
        nose_icicle(ctx, d, 1.0)
        ice_block(ctx, d, KIDX, eio(pop(c, 14, 22)), KK, seed=3)
        if 6 <= c < 26:
            speed_lines(ctx, KIDX, 1200, 5, 0.0, 40, 700, (1, 1, 1))
        snow_fall(ctx, f * 2.5 if c < 26 else f, 60 if c < 26 else 30, 0.95, 11)
        ctx.restore()
        if c < 22:
            label(ctx, "*WHOOSH!*", 540, 450, 116, WHITE, 0.04, pop(c, 6, 9))
        else:
            label(ctx, "*CRACK!*", 540, 450, 140, CYAN, -0.04, pop(c, 22, 25))
            label(ctx, "(muffled) \"...toasty.\"", 540, 1460, 92, WHITE, 0.02, pop(c, 34, 38))
        return
    c = il - 52   # 0..48 wide: Mom facepalm
    z = 1.02
    ctx.save(); cam(ctx, 760, 1240, z, 0, 0, f)
    world(ctx, f)
    m = mom(ctx, MOMX, c, 'closed', 'frown', p=dict(lsh=150, lel=70, rsh=40, rel=0))
    d = kid(ctx, KIDX, 22, 1.0, 'shock', 'flat', 0.0)
    snow_cap(ctx, d, 1.3, 7); nose_icicle(ctx, d, 1.0)
    ice_block(ctx, d, KIDX, 1.0, KK, seed=3)
    snow_fall(ctx, f, 26, 0.85)
    ctx.restore()
    label(ctx, "\"...UNBELIEVABLE.\"", 540, 1470, 112, PINK, -0.03, pop(c, 6, 10))


# ------------------------------------------------------------------ shot 4: Dad strolls out -> close-up
def frozen_kid(ctx, c=0):
    d = kid(ctx, KIDX, 22, 1.0, 'shock', 'flat', 0.0)
    snow_cap(ctx, d, 1.3, 7); nose_icicle(ctx, d, 1.0)
    ice_block(ctx, d, KIDX, 1.0, KK, seed=3)
    return d


def dad_walk_x(c):
    return lerp(DOORX, DADX, eio((c - 8) / 22))


def s4(ctx, f):
    il = f - 300   # 0..130
    if il < 72:
        c = il
        z = 1.08
        ctx.save(); cam(ctx, 800, 1260, z, -1.0, 0, f)
        world(ctx, f, door=eio(pop(c, 0, 8)))
        # Dad: from the doorway (smaller, up on the porch) down the path
        w = eio((c - 8) / 22)
        g = lerp(HZ + 30, GND, w)
        kd = lerp(KD * 0.82, KD, w)
        step = math.sin(c * 0.7) * 18 * (1 if 8 < c < 30 else 0)
        mom(ctx, MOMX, c, 'shock' if c >= 30 else 'glare', 'scream' if c >= 36 else 'flat',
            p=dict(rsh=70, head=6 if c >= 30 else -3), f_=1)
        frozen_kid(ctx, c)
        dad(ctx, dad_walk_x(c), c, 0.0, 'happy', 'grin', 0.0, p=dict(lhip=step, rhip=-step, lsh=-60 if c < 30 else 14, lel=-40),
            f_=-1, g=g, k=kd)
        snow_fall(ctx, f, 26, 0.85)
        ctx.restore()
        if c < 8:
            label(ctx, "*CREAK...*", 540, 450, 104, WHITE, 0.03, pop(c, 1, 4))
        if 6 <= c < 36:
            label(ctx, "\"Morning!\"", 540, 1470, 124, GOLD, -0.03, pop(c, 10, 14))
        if c >= 36:
            label2(ctx, "\"...NOT", "YOU TOO.\"", WHITE, pop(c, 36, 40), 128, col2=PINK, y=1440)
        return
    c = il - 72   # 0..58 the one face close-up: frosty Dad, smug
    ctx.set_source(vgrad(ctx, 0, 0, 0, H, [(0, hx('bcdcff')), (1, hx('eef6ff'))])); ctx.paint()
    z = 1.0 + 0.06 * eio(c / 58)
    ctx.save(); cam(ctx, 540, 960, z, 0, 0, f)
    Rt = 200
    cold = 0.3 + 0.6 * eio(c / 50)
    j = 3 * math.sin(c * 2.6) * cold
    face(ctx, dad_ch(cold), P(eye='smug', mouth='grin', head=0), 540 + j, 1000, Rt, 0, 1)
    ctx.save(); ctx.translate(540 + j, 1000)
    ctx.restore()
    if c > 10:
        ctx.save(); ctx.translate(540 + j, 1000); ctx.scale(eio(pop(c, 10, 30)), eio(pop(c, 10, 30))); ctx.translate(-540 - j, -1000)
        icicle_face(ctx, 540 + j, 1000, Rt * 1.25)
        ctx.restore()
    ctx.restore()
    snow_fall(ctx, f, 40, 0.9, 13)
    card(ctx, 'p2', c, 26)
    label2(ctx, "\"Real men don't", "GET cold.\"", WHITE, pop(c, 4, 8), 112, col2=CYAN, y=1440)


# ------------------------------------------------------------------ shot 5: Dad freezes -> hair dryer -> the coat
def two_frozen(ctx, c, u_dad=1.0, melt=0.0, f=0):
    dk = kid(ctx, KIDX, 22, 1.0, 'shock', 'flat', 0.0)
    dd = dad(ctx, DADX, 40, 1.0, 'smug', 'grin', 0.0, f_=-1, lf_mug=40)
    snow_cap(ctx, dk, 1.3 * (1 - melt), 7); nose_icicle(ctx, dk, 1.0 - melt)
    snow_cap(ctx, dd, 0.8 * u_dad * (1 - melt), 8)
    ice_block(ctx, dk, KIDX, 1.0 - melt, KK, seed=3)
    ice_block(ctx, dd, DADX, u_dad * (1 - melt), KD, seed=6)
    return dk, dd


def s5(ctx, f):
    lf = f - 430
    if lf >= 200:
        return s1(ctx, f, f - 630)
    if lf < 58:   # *CRACK!* Dad freezes too
        c = lf
        z = 1.02
        ctx.save(); cam(ctx, 800, 1250, z, 0, shake_at(c, [14], 9, 12), f)
        world(ctx, f, door=1.0)
        mom(ctx, MOMX, c, 'glare', 'flat', p=dict(rsh=70))
        if c < 14:
            frozen_kid(ctx)
            dd = dad(ctx, DADX, c, 0.9, 'shock', 'wavy', 1.5, f_=-1)
            chatter_marks(ctx, dd, c)
            speed_lines(ctx, DADX, 1200, 5, 0.0, 40, 600, (1, 1, 1))
        else:
            two_frozen(ctx, c, eio(pop(c, 8, 16)))
        snow_fall(ctx, f, 30, 0.85)
        ctx.restore()
        card(ctx, 'p2', c, -10, 10)
        if c >= 14:
            label(ctx, "*CRACK!*", 540, 450, 140, CYAN, 0.04, pop(c, 14, 17))
            label2(ctx, "\"...toasty.\"", "\"...toasty.\"", WHITE, pop(c, 28, 32), 100, col2=GOLD, y=1440)
        return
    if lf < 128:  # hair dryer thaw
        c = lf - 58   # 0..70
        melt = eio(pop(c, 8, 56))
        z = 1.04
        ctx.save(); cam(ctx, 800, 1260, z, -2.0, 0, f)
        world(ctx, f, door=1.0)
        puddle(ctx, KIDX, 150 * melt + 10, melt); puddle(ctx, DADX, 170 * melt + 10, melt)
        aim = KIDX + 40 + 280 * (0.5 + 0.5 * math.sin(c * 0.25))
        m = mom(ctx, MOMX + 40, c, 'glare', 'grin', p=dict(rsh=80, rel=-30), coat_on=False)
        if melt < 1:
            dk, dd = two_frozen(ctx, c, 1.0, melt)
        else:
            dk = kid(ctx, KIDX, c, 0.8, 'shock', 'wavy', 1.4)
            dd = dad(ctx, DADX, c, 0.8, 'shock', 'wavy', 1.4, f_=-1)
        if melt > 0:
            drips(ctx, KIDX, 1300, c, 6, 120); drips(ctx, DADX, 1250, c + 7, 6, 140)
        hair_dryer(ctx, m['front'], (aim, 1100), 650, 1100, 0.3, c, True)
        snow_fall(ctx, f, 20, 0.8)
        ctx.restore()
        label(ctx, "*WHIRRRRR*", 540, 450, 116, ORANGE, -0.03, pop(c, 4, 7))
        if c >= 56:
            label(ctx, "*drip... drip...*", 540, 1470, 96, CYAN, 0.03, pop(c, 56, 59))
        return
    c = lf - 128   # 0..72 soaked duo -> coat -> Dad snatches it
    z = 1.06
    ctx.save(); cam(ctx, 800, 1270, z, 1.0, 0, f)
    world(ctx, f, door=1.0)
    puddle(ctx, KIDX, 150); puddle(ctx, DADX, 170)
    grab = c >= 34
    m = mom(ctx, MOMX, c, 'smug' if c < 34 else 'shock', 'grin' if c < 34 else 'open',
            p=dict(rsh=78 if c < 26 else 92), coat_on=not grab)
    dk = kid(ctx, KIDX, c, 0.7, 'shock' if c < 50 else 'glare', 'wavy' if c < 50 else 'scream', 1.2 if c < 50 else 0.5,
             p=dict(rsh=95, rel=-10) if 24 <= c < 50 else (dict(rsh=150, rel=-30, lsh=-150, lel=30) if c >= 50 else None))
    chatter_marks(ctx, dk, c)
    if not grab:
        dd = dad(ctx, DADX, c, 0.7, 'shock', 'wavy', 1.2, f_=-1, mug_on=False)
        chatter_marks(ctx, dd, c + 3)
    else:
        dd = dad(ctx, DADX, c, 0.3, 'happy', 'grin', 0.0, f_=-1, mug_on=False, p=dict(rsh=-50, rel=-120, lsh=50, lel=110))
        coat(ctx, dd['head'][0], dd['head'][1] + dd['R'] * 0.75, 1.15, 0.0)
        sparkle(ctx, dd['head'][0] - dd['R'] * 1.2, dd['head'][1] - dd['R'] * 0.6, 26, GOLD)
    ctx.restore()
    if c < 24:
        label2(ctx, "\"...OK. A LITTLE", "cold.\"", WHITE, pop(c, 2, 6), 110, col2=CYAN, y=1440)
    elif c < 34:
        label(ctx, "*reaches...*", 540, 450, 96, WHITE, 0.03, pop(c, 24, 27))
    elif c < 50:
        label(ctx, "*SNATCH!*", 540, 450, 124, ORANGE, -0.04, pop(c, 34, 37))
        label(ctx, "\"Thanks, honey!\"", 540, 1470, 116, GOLD, -0.03, pop(c, 36, 40))
    else:
        label(ctx, "\"HEY!!\"", 540, 1470, 160, RED, 0.04, pop(c, 50, 53))


SHOTS = [(0, s1), (60, s2), (200, s3), (300, s4), (430, s5)]
CUTS = (60, 128, 200, 252, 300, 372, 430, 488, 558, 630)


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
                              "-i", "out/not_cold_audio.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-profile:v", "high", "-level", "4.2",
                              "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-g", "30", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                              "-shortest", "-movflags", "+faststart", sys.argv[2]], stdin=subprocess.PIPE)
        for f in range(N):
            p.stdin.write(bytes(render(f).get_data()))
        p.stdin.close(); p.wait()
