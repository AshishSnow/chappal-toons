"""'SHAKING THE PRESENTS'. Original, general-audience comedy short, 22s (Christmas season, early December).
Hook:   cosy daytime living room (tree, fireplace + stockings, sofa, rug, plant): the kid by the tree, a red present
        held up at his ear, mid-shake, eyes huge "*shake shake*" + caption 'SHAKING THE PRESENTS:'.
Beat 1: 'BOX #1:' small blue box *rattle rattle* -> ecstatic "LEGO!!"
Beat 2: 'BOX #2:' a squishy soft one *flop flop* -> deadpan "...SOCKS."
Beat 3: 'BOX #3:' the BIG box with little air holes + tag 'DO NOT SHAKE' -> "...challenge accepted."
        Dutch-tilt hug-shake *SHAKE SHAKE* -> he puts it down -> the box hops on its own *THUMP!* "...it MOVED."
Close-up (the one face shot): sweaty kid "...did it just..." -> *woof?*
Twist:  *POP!* the lid flies, a puppy pops out -> PLOT TWIST: IT SHAKES PRESENTS TOO. the puppy grabs the
        blue box in its mouth and shakes it *rattle rattle* -> Mom in the doorway, deadpan:
        "Great. Now there are TWO of them." -> hook loop."""
from eng3 import *
import doodle, sys, subprocess, random, os
from doodle import INK, fl, ink, draw
from scenes6 import pop, sparkle, shake_at
from scenes32 import label, rect_r, face, rays
from scenes48 import label2
from scenes58 import sweat, twitch
from scenes65 import dog
import scenes86 as R86
from scenes86 import xtree, star, FLOOR, GND
from scenes109 import stocking
from scenes122 import fireplace, glow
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
KID = dict(doodle.BOY, hood=False, shades=False, shirt=hx('ff3b5c'), pants=hx('3d7bff'))
MOM = dict(doodle.MOM_G, shirt=hx('22b45a'), pants=hx('34477e'))
N = 660
KK = 1.0                  # kid scale
KIDX = 1150
TREEX = 1640
BIGX = 1470               # the big box (centre x, sits on the floor)
BW, BH = 300, 250
MOMX = 760

CAPS = {'p1': [[("SHAKING THE ", OUT), ("PRESENTS:", RED)]],
        'p2': [[("PLOT TWIST:", RED)], [("IT SHAKES ", OUT), ("PRESENTS TOO.", PURPLE)]]}
scenes13.CAPS = CAPS
card = _card13


# ------------------------------------------------------------------ props
def gift(ctx, x, y, w, h, col, rib, rot=0.0, holes=False, tag=None, lid=0.0, lid_rot=0.0, no_lid=False):
    """wrapped box centred at (x, y); lid can lift off (lid = px up) and spin"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    rect_r(ctx, -w / 2, -h / 2, w, h, 8); fl(ctx, col, max(4, w * 0.02))
    # wrapping-paper dots
    rnd = random.Random(int(w + h))
    for k in range(int(w * h / 4000)):
        ellipse(ctx, rnd.uniform(-w / 2 + 14, w / 2 - 14), rnd.uniform(-h / 2 + 14, h / 2 - 14), w * 0.022, w * 0.022)
        setc(ctx, light(col, 0.35)); ctx.fill()
    ctx.rectangle(-w * 0.07, -h / 2, w * 0.14, h); setc(ctx, rib); ctx.fill()
    ctx.rectangle(-w * 0.07, -h / 2, w * 0.14, h); ink(ctx, 3); ctx.stroke()
    if holes:
        for hx_ in (-0.32, -0.2, 0.2, 0.32):
            for hy in (-0.18, 0.0):
                ellipse(ctx, hx_ * w, hy * h, w * 0.022, w * 0.022); setc(ctx, hx('3a2430')); ctx.fill()
    if tag:
        ctx.save(); ctx.translate(-w * 0.3, h * 0.28); ctx.rotate(-0.12)
        rect_r(ctx, -w * 0.21, -h * 0.1, w * 0.42, h * 0.2, 6); fl(ctx, hx('fff6c8'), 3)
        text(ctx, tag, 0, h * 0.04, w * 0.042, RED, ow=0, shadow=False)
        ctx.restore()
    if not no_lid:
        ctx.save(); ctx.translate(0, -h / 2 - lid); ctx.rotate(lid_rot)
        rect_r(ctx, -w * 0.55, -h * 0.16, w * 1.1, h * 0.18, 8); fl(ctx, col, max(4, w * 0.02))
        ctx.rectangle(-w * 0.07, -h * 0.16, w * 0.14, h * 0.18); setc(ctx, rib); ctx.fill()
        for sg in (-1, 1):   # bow
            ellipse(ctx, sg * w * 0.15, -h * 0.24, w * 0.15, h * 0.1, sg * 0.3); fl(ctx, rib, 4)
        ellipse(ctx, 0, -h * 0.2, w * 0.06, w * 0.06); fl(ctx, rib, 4)
        ctx.restore()
    ctx.restore()


def squishy(ctx, x, y, s=1.0, flop=0.0):
    """soft wrapped present (socks...) - flop bends it like a pillow"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    b = 60 * flop
    ctx.new_path(); ctx.move_to(-110, -50 + b)
    ctx.curve_to(-60, -80, 60, -80, 110, -50 - b)
    ctx.curve_to(130, 0, 120, 30, 110, 55 - b)
    ctx.curve_to(60, 80, -60, 80, -110, 55 + b)
    ctx.curve_to(-125, 20, -125, -20, -110, -50 + b); ctx.close_path(); fl(ctx, GREEN, 5)
    for k in range(6):
        ellipse(ctx, -80 + k * 32, -10 + 22 * math.sin(k * 1.7), 7, 7); setc(ctx, light(GREEN, 0.4)); ctx.fill()
    ctx.new_path(); ctx.move_to(-110, 2 + b * 0.0); ctx.curve_to(-40, 8, 40, -4, 110, 2); setc(ctx, GOLD); ctx.set_line_width(14); ctx.stroke()
    for sg in (-1, 1):
        ellipse(ctx, sg * 26, -6, 26, 16, sg * 0.4); fl(ctx, GOLD, 3)
    ctx.restore()


def motion(ctx, x, y, r, lf, col=WHITE, sides=(-1, 1)):
    """little shake lines either side of a shaken box"""
    for sg in sides:
        for k in range(3):
            o = 6 * math.sin(lf * 1.3 + k)
            ctx.move_to(x + sg * (r + 20 + o), y - 40 + k * 40); ctx.line_to(x + sg * (r + 60 + o), y - 50 + k * 40)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    setc(ctx, INK); ctx.set_line_width(12); ctx.stroke_preserve(); setc(ctx, col); ctx.set_line_width(6); ctx.stroke()


def pile(ctx, n_gone=()):
    """the presents under the tree"""
    items = [('a', TREEX - 60, FLOOR - 40, 150, 110, PURPLE, GOLD), ('b', TREEX + 110, FLOOR - 30, 130, 90, GOLD, RED),
             ('c', TREEX + 30, FLOOR - 140, 100, 80, PINK, WHITE)]
    for key, x, y, w, h, c, rc in items:
        if key not in n_gone:
            gift(ctx, x, y, w, h, c, rc)


def room(ctx, lf, gone=()):
    R86.room(ctx, lf)
    fireplace(ctx, lf)
    xtree(ctx, TREEX, FLOOR + 10, 760, 0.62, lf=lf, deco=1.0)
    star(ctx, TREEX, FLOOR - 760, 44, 0.1 * math.sin(lf * 0.1))
    pile(ctx, gone)
    glow(ctx, TREEX, FLOOR - 400, 420, (1, 0.9, 0.6), 0.12)


def stand(ctx, ch, x, k, p, f_=1, g=GND):
    p = dict(p); p['head'] = p.get('head', 0) + 1.5 * math.sin(_F[0] * 0.11 + x * 0.013)
    return draw(ctx, x, g - 186 * k, k, f_, ch, p)


def kid_shake(ctx, lf, x=KIDX, eye='shock', mouth='open', what='red', amp=1.0, f_=1):
    """kid holding a present up by his ear, shaking it"""
    j = math.sin(lf * 1.9) * amp
    p = P(eye=eye, mouth=mouth, rsh=118 + 10 * j, rel=-10, lsh=125 + 10 * j, lel=-15, head=6 * f_ - 4 * j, torso=-2)
    k = stand(ctx, KID, x, KK, p, f_)
    hd, R = k['head'], k['R']
    fx_, fy_ = k['front']
    bx = hd[0] + f_ * max(R * 1.3, abs(fx_ - hd[0]) + 40) + 12 * j
    by = fy_ - 30 + 6 * math.sin(lf * 2.6) * amp
    if what == 'red':
        gift(ctx, bx, by, 150, 120, RED, GOLD, 0.15 * j)
    elif what == 'blue':
        gift(ctx, bx, by, 130, 100, BLUE, WHITE, 0.15 * j)
    elif what == 'soft':
        squishy(ctx, bx, by, 0.85, j)
    if amp > 0.3:
        motion(ctx, bx, by, 95, lf, sides=(f_,))
        for sg in (-1, 1):
            sparkle(ctx, bx + sg * 30, by - 110 - 10 * abs(math.sin(lf)), 12, YEL)
    return k


def big_box(ctx, lf, hop=0.0, wob=0.0, lid=0.0, lid_rot=0.0, no_lid=False, x=BIGX):
    y = FLOOR + 10 - BH / 2 - hop
    gift(ctx, x, y, BW, BH, BLUE, GOLD, wob, True, "DO NOT SHAKE", lid, lid_rot, no_lid)


def puppy(ctx, x, feet, s, lf, f_=-1, sleep=False):
    dog(ctx, x, feet, s, f_, lf, sleep=sleep)
    return (x + f_ * 215 * s, feet - 185 * s)     # mouth position


# ------------------------------------------------------------------ shot 1: hook
def hook_scene(ctx, lf):
    room(ctx, lf)
    big_box(ctx, lf)
    k = kid_shake(ctx, lf)
    sweat(ctx, k['head'][0] - k['R'] * 1.0, k['head'][1] - k['R'] * 0.5, lf, 0.8)
    return k


def s1(ctx, f, lf=None):
    lf = f if lf is None else lf
    z = 1.38 + 0.05 * eio(pop(lf, 0, 54))
    ty = 220 if os.environ.get('THUMB') else 0
    ctx.save(); cam(ctx, 1290, 1290 - ty, z, 0, shake_at(lf, [0], 6, 8), f)
    hook_scene(ctx, lf)
    ctx.restore()
    card(ctx, 'p1', f, -6 if lf == f else f - lf - 6)
    t = 1 if lf == f else pop(lf, 0, 3)
    label(ctx, "*shake shake*", 540, 1460, 130, GOLD, -0.03, t)


# ------------------------------------------------------------------ shot 2: box #1 lego, box #2 socks
def s2(ctx, f):
    il = f - 60   # 0..110
    if il < 55:
        z = 1.5 + 0.12 * eio(il / 55)
        ctx.save(); cam(ctx, 1240, 1220, z, -2, shake_at(il, [26], 5, 8), f)
        room(ctx, il + 60)
        big_box(ctx, il)
        happy = il >= 26
        kid_shake(ctx, il, eye='happy' if happy else 'normal', mouth='grin' if happy else 'flat', what='blue', amp=1.0 if il < 40 else 0.4)
        ctx.restore()
        label(ctx, "BOX #1:", 540, 560, 100, GOLD, -0.03, pop(il, 0, 4))
        if il < 26:
            label(ctx, "*rattle rattle*", 540, 1460, 120, WHITE, -0.03, pop(il, 2, 6))
        else:
            label(ctx, "\"LEGO!!\"", 540, 1460, 170, BLUE, 0.04, pop(il, 26, 30))
        return
    c = il - 55   # 0..55
    z = 1.5 + 0.12 * eio(c / 55)
    ctx.save(); cam(ctx, 1240, 1220, z, 2, 0, f)
    room(ctx, il + 60)
    big_box(ctx, il)
    flat = c >= 26
    kid_shake(ctx, c, eye='glare' if flat else 'normal', mouth='flat' if flat else 'smile', what='soft', amp=1.0 if c < 26 else 0.15)
    ctx.restore()
    label(ctx, "BOX #2:", 540, 560, 100, GOLD, -0.03, pop(c, 0, 4))
    if c < 26:
        label(ctx, "*flop flop*", 540, 1460, 120, WHITE, -0.03, pop(c, 2, 6))
    else:
        label(ctx, "\"...SOCKS.\"", 540, 1460, 160, GREEN, -0.03, pop(c, 26, 30))


# ------------------------------------------------------------------ shot 3: the big box
def s3(ctx, f):
    il = f - 170   # 0..130
    if il < 40:    # wide: kid eyes the big box + the tag
        z = 1.25 + 0.15 * eio(il / 40)
        ctx.save(); cam(ctx, 1380, 1300, z, 0, 0, f)
        room(ctx, il + 170)
        big_box(ctx, il)
        stand(ctx, KID, KIDX - 60, KK, P(eye='smug', mouth='grin', rsh=40, rel=-90, lsh=20, lel=-40, head=4, torso=4), 1)
        ctx.restore()
        label(ctx, "BOX #3:", 540, 560, 100, GOLD, -0.03, pop(il, 0, 4))
        label2(ctx, "\"DO NOT SHAKE?\"", "...challenge accepted.", WHITE, pop(il, 4, 8), 96, col2=ORANGE, y=1440)
        return
    if il < 80:    # Dutch tilt: hug-shake the big box
        c = il - 40
        z = 1.45
        j = math.sin(c * 1.7)
        ctx.save(); cam(ctx, 1380, 1240, z, -9, shake_at(c, [0, 14, 28], 6, 10), f)
        room(ctx, il + 170)
        k = stand(ctx, KID, BIGX - 215, KK, P(eye='closed', mouth='grin', rsh=95, rel=-20, lsh=100, lel=-15, head=4 * j, torso=6 + 3 * j, rot=2 * j), 1,
                  GND - 30)
        big_box(ctx, c, 40 + 16 * abs(j), 0.08 * j, 6 * abs(j))
        motion(ctx, BIGX, FLOOR - 200, 180, c)
        ctx.restore()
        label(ctx, "BOX #3:", 540, 560, 100, GOLD, -0.03, 1)
        label(ctx, "*SHAKE SHAKE SHAKE*", 540, 1460, 104, ORANGE, -0.04, pop(c, 2, 5))
        return
    c = il - 80    # 0..50 low angle: box on the floor hops ON ITS OWN
    hops = [8, 26]
    hop = sum(70 * math.sin(math.pi * pop(c, h, h + 8)) for h in hops)
    wob = sum(0.12 * math.sin(math.pi * pop(c, h, h + 8)) * (1 if i else -1) for i, h in enumerate(hops))
    z = 1.3
    ctx.save(); cam(ctx, 1330, 1350, z, 4, shake_at(c, [h + 8 for h in hops], 8, 16), f)
    room(ctx, il + 170)
    k = stand(ctx, KID, KIDX - 30, KK, P(eye='shock', mouth='scream' if c >= 16 else 'flat', rsh=60, rel=-40, lsh=70, lel=-30, torso=-8, head=-6), 1)
    if c >= 16:
        sweat(ctx, k['head'][0] - k['R'] * 1.0, k['head'][1] - k['R'] * 0.5, c, 0.8)
    big_box(ctx, c, hop, wob)
    ctx.restore()
    label(ctx, "BOX #3:", 540, 560, 100, GOLD, -0.03, 1)
    if c < 34:
        label(ctx, "*THUMP!*", 540, 1460, 150, RED, 0.04 * (1 if c < 26 else -1), max(pop(c, 16, 19), 1 if c >= 26 else 0) if c >= 16 else 0)
    else:
        label(ctx, "\"...it MOVED.\"", 540, 1460, 140, WHITE, -0.03, pop(c, 34, 38))


# ------------------------------------------------------------------ shot 4: the one close-up
def s4(ctx, f):
    il = f - 300   # 0..70
    z = 1.0 + 0.07 * eio(il / 70)
    ctx.set_source(vgrad(ctx, 0, 0, 0, H, [(0, hx('9fd8ff')), (1, hx('b9a3ff'))])); ctx.paint()
    ctx.save(); cam(ctx, 540, 960, z, 0, shake_at(il, [38], 6, 10), f)
    rays(ctx, 540, 1000, 200, 1100, il * 0.015, (1, 1, 1), 0.25, 16)
    Rt = 200
    p = P(eye='shock', mouth='flat' if il < 38 else 'scream', head=0)
    face(ctx, KID, p, 540, 1000, Rt, 0, 1)
    sweat(ctx, 540 - Rt * 1.05, 1000 - Rt * 0.6, il, 2.0)
    sweat(ctx, 540 + Rt * 1.1, 1000 - Rt * 0.3, il + 7, 1.6)
    ctx.restore()
    if il < 38:
        label(ctx, "\"...did it just...\"", 540, 1460, 112, WHITE, -0.03, pop(il, 3, 7))
    else:
        label(ctx, "*woof?*", 540, 1460, 160, GOLD, 0.04, pop(il, 38, 41))


# ------------------------------------------------------------------ shot 5: the puppy
def s5(ctx, f):
    lf = f - 370
    if lf >= 260:
        return s1(ctx, f, f - 630)
    if lf < 80:   # *POP!* lid flies, puppy pops up -> twist card
        il = lf
        up = eio(pop(il, 4, 12))
        lid = 600 * pop(il, 4, 30); lr = 4 * pop(il, 4, 30)
        z = 1.3
        ctx.save(); cam(ctx, 1360, 1300, z, 0, shake_at(il, [4], 8, 16), f)
        room(ctx, lf + 370)
        k = stand(ctx, KID, KIDX - 30, KK, P(eye='shock' if il < 30 else 'happy', mouth='scream' if il < 30 else 'grin',
                                              rsh=150, rel=-20, lsh=160, lel=-10, torso=-10, head=-8), 1)
        # box back (dark inside), puppy, box front
        rect_r(ctx, BIGX - BW / 2 + 10, FLOOR + 10 - BH - 10, BW - 20, 30, 6); fl(ctx, hx('243a78'), 4)
        puppy(ctx, BIGX + 30, FLOOR + 10 - BH * 0.25 - 160 * up, 0.78, il, -1)
        big_box(ctx, il, 0, 0, 0, 0, True)
        if il < 40 and lid > 0:
            ctx.save(); ctx.translate(BIGX + 260 * pop(il, 4, 30), FLOOR + 10 - BH - lid); ctx.rotate(lr)
            rect_r(ctx, -BW * 0.55, -BH * 0.1, BW * 1.1, BH * 0.18, 8); fl(ctx, BLUE, 6)
            ctx.restore()
        if il >= 4:
            for j in range(6):
                a = j * 1.05 + il * 0.05
                sparkle(ctx, BIGX + math.cos(a) * 230, FLOOR - BH - 40 + math.sin(a) * 120, 16, (GOLD, WHITE)[j % 2])
        ctx.restore()
        if il >= 34:
            card(ctx, 'p2', il, 34)
        if il < 34:
            label(ctx, "*POP!*" if il < 18 else "*WOOF!*", 540, 1460, 170, RED if il < 18 else GOLD, 0.04 * (1 if il < 18 else -1),
                  pop(il, 4, 7) if il < 18 else pop(il, 18, 21))
        return
    if lf < 160:  # the puppy shakes the blue box in its mouth; kid delighted
        il = lf - 80
        z = 1.55 + 0.08 * eio(il / 80)
        j = math.sin(il * 1.8)
        ctx.save(); cam(ctx, 1330, 1300, z, -4, 0, f)
        room(ctx, lf + 370)
        stand(ctx, KID, KIDX - 20, KK, P(eye='happy', mouth='grin', rsh=150, rel=-20, lsh=150, lel=-20, head=4 * math.sin(il * 0.3)), 1)
        big_box(ctx, il, 0, 0, 0, 0, True)
        mx, my = puppy(ctx, BIGX - 10, GND + 30, 0.78, il, -1)
        gift(ctx, mx - 55 + 16 * j, my + 20, 110, 85, BLUE, WHITE, 0.35 * j)
        motion(ctx, mx - 55, my + 20, 80, il, sides=(-1,))
        ctx.restore()
        card(ctx, 'p2', il + 40, 0)
        if il < 40:
            label(ctx, "*rattle rattle*", 540, 1460, 120, WHITE, -0.03, pop(il, 2, 6))
        else:
            label(ctx, "\"...he's a NATURAL!\"", 540, 1460, 116, GOLD, 0.03, pop(il, 40, 44))
        return
    il = lf - 160   # 0..100: Mom in the doorway, deadpan
    z = 1.08
    j = math.sin(il * 1.8)
    ctx.save(); cam(ctx, 1140, 1300, z, 0, shake_at(il, [40], 4, 6), f)
    room(ctx, lf + 370)
    m = stand(ctx, MOM, MOMX + 80, 1.12, P(eye='glare' if il >= 40 else 'normal', mouth='flat', lsh=30, lel=-120, rsh=30, rel=-120, torso=-3,
                                            head=-4), 1)
    if il >= 40:
        twitch(ctx, m['head'][0] + m['R'] * 0.8, m['head'][1] - m['R'] * 0.9, il, 1.0)
    big_box(ctx, il, 0, 0, 0, 0, True)
    kid_shake(ctx, il, KIDX - 20, 'happy', 'grin', 'red', 1.0)
    mx, my = puppy(ctx, BIGX - 30, GND + 40, 0.7, il, -1)
    gift(ctx, mx - 50 + 14 * j, my + 18, 100, 78, BLUE, WHITE, 0.35 * j)
    ctx.restore()
    if il < 40:
        label(ctx, "\"Great.\"", 540, 1460, 150, WHITE, -0.03, pop(il, 4, 8))
    else:
        label2(ctx, "\"Now there are", "TWO of them.\"", WHITE, pop(il, 40, 44), 110, col2=PURPLE, y=1440)


SHOTS = [(0, s1), (60, s2), (170, s3), (300, s4), (370, s5)]
CUTS = (60, 115, 170, 210, 250, 300, 370, 450, 530, 630)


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
                              "-i", "out/shaking_presents_audio.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-profile:v", "high", "-level", "4.2",
                              "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-g", "30", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                              "-shortest", "-movflags", "+faststart", sys.argv[2]], stdin=subprocess.PIPE)
        for f in range(N):
            p.stdin.write(bytes(render(f).get_data()))
        p.stdin.close(); p.wait()
