"""'DAD vs THE ICY DRIVEWAY'. Original, general-audience comedy short, 22s (snowy front yard, December).
Shape (winners in the good slots: neighbor's lights 2289, frozen turkey 1726, frozen car 1622, ice skating 1242):
Dad's confident 'EASY.' -> 3 escalating fails -> someone else does it in ONE move -> twist.
Hook:   front-yard medium: Dad mid-slip on a glassy sheet of ice, legs kicking, arms windmilling, the mailbox far away;
        the kid on the lawn with cocoa, deadpan. "WHOA WHOA WHOA!!" + caption 'DAD vs THE ICY DRIVEWAY:'
Beat 1: medium #1 THE WALK: "Get the mail? EASY." -> one step *sliiide...* -> *WHUMP!* flat on his back
Beat 2: low-angle Dutch #2 PENGUIN STEPS *tip tip tip* -> legs splay into the splits -> *RRRIP!* (Mom bubble laughs)
Insert: macro #3 THE SALT: the bag pours -> *FWOOSH!* the wind blows it all back up
Close-up (the one face shot): salty Dad "THIS ICE... HATES ME!!" (shout)
Wide:   the kid puts the cocoa down, grabs his red sled, sits, *push* -> *WHEEEE!* glides past Dad straight to the
        mailbox *clunk.* "One move."
Twist:  he opens the mailbox: EMPTY (cobweb, tiny spider waves) "Dad... it's SUNDAY." PLOT TWIST: NO MAIL ON SUNDAY.
        Dad "...SUNDAY?!" -> slips again *WHUMP!* -> hook loop."""
from eng3 import *
import doodle, sys, subprocess, random, os
import numpy as np, cv2
from doodle import INK, fl, ink, draw
from scenes6 import pop, sparkle, shake_at
from scenes32 import label, rect_r, face, rays
from scenes48 import label2
from scenes58 import sweat, twitch
from scenes85 import blob, hat, snow_fall
import scenes128 as Y
import scenes138 as B
import scenes13
from scenes13 import card as _card13
import life
from life import blink, spring, breathe

_F = B._F
Y._F = _F
cam = B.cam
eio = B.eio

RED = hx('ff3b5c'); PINK = hx('ff5fa8'); ORANGE = hx('ff8a1f'); PURPLE = hx('8a3cff'); GREEN = hx('22b45a')
BLUE = hx('1f8bff'); YEL = hx('fff27a'); GOLD = hx('ffc93c'); WHITE = (1, 1, 1); CYAN = hx('7fe3ff'); MINT = hx('3fd6a0')
ICE = hx('bfeaff'); ICE_D = hx('8fd3f5')
KID, DAD, DAD_R, MOM = B.KID, B.DAD, B.DAD_R, B.MOM
HATD, HATK = B.HATD, B.HATK
N = 660
GND = 1560
KK, KD = 0.95, 1.12
MAILX = 240
DADX, KIDX = 760, 1240

CAPS = {'p1': [[("DAD vs THE", OUT)], [("ICY ", CYAN), ("DRIVEWAY:", OUT)]],
        'p2': [[("PLOT TWIST:", RED)], [("NO MAIL ON ", OUT), ("SUNDAY.", CYAN)]]}
scenes13.CAPS = CAPS
card = _card13

Y.bus_stop = lambda *a, **k: None
Y.mini_snowman = lambda *a, **k: None


# ------------------------------------------------------------------ props
def ice(ctx, lf):
    pts = [(110, 1470), (1330, 1462), (1400, 1650), (60, 1660)]
    poly(ctx, pts); fl(ctx, ICE, 5)
    poly(ctx, [(160, 1500), (1300, 1494), (1340, 1620), (120, 1628)]); setc(ctx, ICE_D + (0.35,)); ctx.fill()
    for j in range(9):   # gloss streaks
        x = 180 + j * 135
        ctx.move_to(x, 1600); ctx.line_to(x + 70, 1500)
        ctx.move_to(x + 26, 1600); ctx.line_to(x + 60, 1548)
    setc(ctx, (1, 1, 1, 0.75)); ctx.set_line_width(7); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    for j in range(5):   # twinkling glints
        ph = (lf * 0.05 + j * 0.37) % 1
        if ph < 0.35:
            sparkle(ctx, 230 + j * 240, 1520 + 40 * (j % 2), 18 * math.sin(ph / 0.35 * math.pi) + 1, WHITE)


def sled(ctx, x, y, s=1.0, a=0.0):
    """red sled, (x,y) runner-bottom centre"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    ctx.new_path(); ctx.move_to(-130, -6); ctx.line_to(110, -6); ctx.curve_to(150, -6, 160, -40, 130, -50)
    ink(ctx, 16); ctx.stroke_preserve(); setc(ctx, hx('c9ced8')); ctx.set_line_width(8); ctx.stroke()
    for sx in (-90, 60):
        ctx.move_to(sx, -6); ctx.line_to(sx, -30); ink(ctx, 12); ctx.stroke()
    rect_r(ctx, -150, -60, 290, 34, 14); fl(ctx, RED, 5)
    for sx in (-110, -40, 30, 100):
        ctx.move_to(sx, -56); ctx.line_to(sx, -30)
    setc(ctx, hx('c0203c')); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()


def salt_bag(ctx, x, y, s, a):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    poly(ctx, [(-120, -170), (120, -170), (140, 170), (-140, 170)]); fl(ctx, hx('eef4ff'), 6)
    rect_r(ctx, -100, -60, 200, 110, 14); fl(ctx, BLUE, 5)
    text(ctx, "SALT", 0, 18, 64, WHITE, ow=0)
    for sx in (-60, 0, 60):
        ellipse(ctx, sx, 110, 12, 12); fl(ctx, hx('cfe6ff'), 3)
    ellipse(ctx, 0, -170, 120, 22); fl(ctx, hx('d6e2f2'), 5)
    ctx.restore()


def mailbox_big(ctx, x, y, s, lid, lf):
    """close-up mailbox: (x,y) box bottom centre; lid 0..1 opens the front flap"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rect_r(ctx, -26, 0, 52, 400, 8); fl(ctx, hx('8a5a3a'), 5)
    ctx.new_path(); ctx.move_to(-260, 0); ctx.line_to(-260, -170); ctx.curve_to(-260, -290, 260, -290, 260, -170)
    ctx.line_to(260, 0); ctx.close_path(); fl(ctx, BLUE, 6)
    ellipse(ctx, 0, -262, 230, 40); fl(ctx, hx('f7fbff'), 5)   # snow cap
    # flag
    rect_r(ctx, 250, -230, 18, 150, 5); fl(ctx, RED, 4)
    rect_r(ctx, 250, -230, 70, 44, 5); fl(ctx, RED, 4)
    # front opening (we look at the right end)
    if lid > 0:
        ctx.new_path(); ctx.move_to(-200, -20); ctx.line_to(-200, -160); ctx.curve_to(-200, -240, 200, -240, 200, -160)
        ctx.line_to(200, -20); ctx.close_path(); fl(ctx, hx('34406a'), 5)
        if lid > 0.6:   # cobweb + tiny spider waving
            for k in range(5):
                a = -math.pi * (0.1 + 0.2 * k)
                ctx.move_to(-190, -170); ctx.line_to(-190 + 150 * math.cos(a + math.pi / 2 + 0.3), -170 - 150 * math.sin(a + math.pi / 2 + 0.3))
            for r in (50, 95, 140):
                ctx.new_path(); ctx.arc(-190, -170, r, -0.15, 1.6)
            setc(ctx, (1, 1, 1, 0.7)); ctx.set_line_width(3); ctx.stroke()
            sy = -120 + 20 * math.sin(lf * 0.2)
            ctx.move_to(60, -215); ctx.line_to(60, sy); setc(ctx, (1, 1, 1, 0.8)); ctx.set_line_width(2); ctx.stroke()
            ellipse(ctx, 60, sy + 12, 26, 22); setc(ctx, hx('3a3346')); ctx.fill()
            for sd in (-1, 1):
                ellipse(ctx, 60 + sd * 10, sy + 6, 8, 8); setc(ctx, WHITE); ctx.fill()
                ellipse(ctx, 60 + sd * 10, sy + 7, 4, 4); setc(ctx, INK); ctx.fill()
            wv = 0.6 * math.sin(lf * 0.6)
            ctx.move_to(84, sy + 14); ctx.line_to(84 + 40 * math.cos(-0.8 + wv), sy + 14 + 40 * math.sin(-0.8 + wv))
            setc(ctx, hx('3a3346')); ctx.set_line_width(4); ctx.stroke()
        # door flap swung down
        ctx.save(); ctx.translate(0, -10)
        ctx.scale(1, -0.25 + 0.0 * lid)
        ctx.new_path(); ctx.move_to(-210, 0); ctx.line_to(-210, -160); ctx.curve_to(-210, -250, 210, -250, 210, -160)
        ctx.line_to(210, 0); ctx.close_path(); fl(ctx, hx('5aa8ff'), 5)
        ctx.restore()
    else:
        ctx.new_path(); ctx.move_to(-210, -20); ctx.line_to(-210, -160); ctx.curve_to(-210, -250, 210, -250, 210, -160)
        ctx.line_to(210, -20); ctx.close_path(); fl(ctx, hx('5aa8ff'), 5)
        rect_r(ctx, -30, -140, 60, 24, 10); fl(ctx, GOLD, 4)
    ctx.restore()


def salt_specks(ctx, cx, cy, R, seed=3):
    rnd = random.Random(seed)
    for _ in range(40):
        a = rnd.uniform(0, 2 * math.pi); r = R * math.sqrt(rnd.random()) * 0.95
        ellipse(ctx, cx + r * math.cos(a), cy + r * math.sin(a) * 0.9, 6, 5); fl(ctx, WHITE, 2)


def world(ctx, lf):
    Y.world(ctx, lf, 0.0)
    ice(ctx, lf)


def fg_props(c):
    B.fg_props(c)


def blurred_world(ctx, cx, cy, z, lf):
    tmp = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    t = cairo.Context(tmp); cam(t, cx, cy, z, 0, 0, lf); world(t, lf)
    tmp.flush()
    a = np.ndarray((H, tmp.get_stride() // 4, 4), np.uint8, tmp.get_data())
    a[...] = cv2.GaussianBlur(a, (0, 0), 14); tmp.mark_dirty()
    ctx.set_source_surface(tmp, 0, 0); ctx.paint()


# ------------------------------------------------------------------ people
stand = B.stand


def dadp(ctx, lf, eye='happy', mouth='smile', p=None, x=DADX, f_=-1, g=GND, red=False):
    br = breathe(lf, 1)
    q = dict(eye=blink(eye, lf, 1), mouth=mouth, torso=br['torso'], head=br['head'], lsh=14, lel=-20, rsh=14, rel=-20)
    q.update(p or {})
    d = stand(ctx, DAD_R if red else DAD, x, KD, P(**q), f_, g)
    hat(ctx, d, HATD)
    return d


def kidp(ctx, lf, eye='normal', mouth='flat', p=None, x=KIDX, f_=-1, g=GND, mug=True, k=KK):
    br = breathe(lf, 3)
    q = dict(eye=blink(eye, lf, 2), mouth=mouth, torso=br['torso'], head=br['head'], rsh=60, rel=-80, lsh=10, lel=-15)
    q.update(p or {})
    d = stand(ctx, KID, x, k, P(**q), f_, g)
    hat(ctx, d, HATK)
    if mug:
        Y.mug(ctx, d['front'][0] - 6, d['front'][1] - 14, 0.9, lf)
    return d


def tilted(ctx, x, g, ang, fn):
    ctx.save(); ctx.translate(x, g); ctx.rotate(ang); ctx.translate(-x, -g)
    d = fn()
    ctx.restore()
    return d


def flail(ctx, lf, x=DADX, ang=0.35, red=True, eye='shock'):
    """Dad mid-slip: leaning back, arms windmilling, one leg kicking up"""
    w = lf * 0.9
    sx = x + 18 * math.sin(lf * 0.7)
    d = tilted(ctx, sx, GND, ang + 0.06 * math.sin(lf * 0.5), lambda: dadp(
        ctx, lf, eye, 'shout', x=sx, red=red,
        p=dict(lsh=150 + 50 * math.sin(w), lel=-30, rsh=120 + 50 * math.sin(w + 2.2), rel=-30, torso=-14, head=-10,
               lhip=-40 + 25 * math.sin(lf * 0.8), lkn=10, rhip=30, rkn=0)))
    sweat(ctx, d['head'][0] + d['R'] * 0.9, d['head'][1] - d['R'] * 0.5, lf, 0.8)
    for j in range(3):   # motion arcs
        a0 = w * 0.3 + j * 2.1
        ctx.new_path(); ctx.arc(d['head'][0], d['head'][1] + d['R'] * 0.8, d['R'] * 2.2, a0, a0 + 0.7)
        setc(ctx, (1, 1, 1, 0.8)); ctx.set_line_width(7); ctx.stroke()
    return d


def flat_back(ctx, lf, x=DADX, u=1.0, eye='dizzy', mouth='o'):
    """Dad flat on his back on the ice (u: 0 standing -> 1 down)"""
    ang = lerp(0.0, -math.pi / 2 + 0.06, min(1.0, u))
    d = tilted(ctx, x, GND, ang, lambda: dadp(ctx, lf, eye, mouth, x=x, f_=-1, g=GND + 40 * u, red=True,
                                               p=dict(lsh=150, lel=0, rsh=150, rel=0, torso=0, head=0, lhip=10, rhip=-10)))
    return d


def stars(ctx, x, y, lf, n=3, r=70):
    for j in range(n):
        a = lf * 0.18 + j * 2 * math.pi / n
        sparkle(ctx, x + r * math.cos(a), y + 0.4 * r * math.sin(a), 20, GOLD)


# ------------------------------------------------------------------ shot 1: hook
HOOKCAM = (760, 1290, 0.95)


def hook_scene(ctx, lf):
    world(ctx, lf)
    k = kidp(ctx, lf, eye='normal', mouth='flat', x=KIDX - 40)
    d = flail(ctx, lf)
    snow_fall(ctx, lf, 26, 0.85)
    return d, k


def s1(ctx, f, lf=None):
    lf = f if lf is None else lf
    z = HOOKCAM[2] + 0.05 * eio(pop(lf, 0, 60))
    cam_ = (HOOKCAM[0], HOOKCAM[1], z)
    ctx.save(); cam(ctx, *cam_, 0, shake_at(lf, [0], 6, 8), f)
    hook_scene(ctx, lf)
    ctx.restore()
    card(ctx, 'p1', f, -6 if lf == f else f - lf - 6)
    t = 1 if lf == f else pop(lf, 0, 3)
    label(ctx, "\"WHOA WHOA!!\"", 540, 1450, 140, CYAN, -0.03, t)
    return cam_


# ------------------------------------------------------------------ shot 2: medium - #1 THE WALK
EASY2, STEP2, WHUMP2 = 6, 44, 66


def s2(ctx, f):
    c = f - 60   # 0..104
    cam_ = (860, 1300, 1.08 + 0.04 * c / 105)
    ctx.save(); cam(ctx, *cam_, 0, shake_at(c, [WHUMP2], 8, 9), f)
    world(ctx, c)
    k = kidp(ctx, c, 'normal' if c < WHUMP2 + 6 else 'closed', 'flat', x=KIDX + 20)
    x = 1060 - 120 * eio(clamp((c - STEP2 + 10) / 20))
    if c < STEP2:
        d = dadp(ctx, c, 'smug' if c >= EASY2 else 'happy', 'grin', x=x,
                 p=dict(rsh=lerp(14, 150, spring(c, EASY2, 7)), rel=-60, lsh=14, lel=-20, head=6))
        if c >= EASY2:
            sparkle(ctx, d['head'][0] - 90, d['head'][1] - 60, 22, GOLD)
    elif c < WHUMP2:
        d = flail(ctx, c, x=x, ang=0.2 + 0.3 * clamp((c - STEP2) / 20))
    else:
        d = flat_back(ctx, c, x=x - 20, u=spring(c, WHUMP2 - 3, 5))
        stars(ctx, d['head'][0], d['head'][1] - 40, c)
        for j in range(4):
            ph = clamp((c - WHUMP2) / 14)
            ellipse(ctx, x - 200 + 110 * j + 30 * ph * (j - 1.5), GND + 20 - 20 * ph, 30 + 30 * ph, 14 + 8 * ph)
            setc(ctx, (1, 1, 1, 0.8 * (1 - ph))); ctx.fill()
    snow_fall(ctx, c, 22, 0.8, 7)
    ctx.restore()
    label(ctx, "#1", 240, 330, 100, WHITE, 0.03, pop(c, 0, 4))
    label(ctx, "THE WALK", 540, 440, 80, GOLD, -0.02, pop(c, 2, 6))
    if c < 24:
        label2(ctx, "\"Get the mail?\"", "", WHITE, pop(c, EASY2, EASY2 + 3), 110, y=1440)
    elif c < STEP2:
        label(ctx, "\"EASY.\"", 540, 1460, 170, GOLD, 0.03, pop(c, 24, 27))
    elif c < WHUMP2:
        label(ctx, "*sliiiide...*", 540, 1460, 130, CYAN, -0.03, pop(c, STEP2, STEP2 + 3))
    else:
        label(ctx, "*WHUMP!*", 540, 1460, 170, ORANGE, 0.03, pop(c, WHUMP2, WHUMP2 + 3))
    return cam_


# ------------------------------------------------------------------ shot 3: low-angle Dutch - #2 PENGUIN STEPS
SPLIT3, RIP3 = 40, 46


def s3(ctx, f):
    c = f - 165   # 0..84
    cam_ = (720, 1330, 1.12 + 0.04 * c / 85)
    ctx.save(); cam(ctx, *cam_, -6, shake_at(c, [RIP3], 7, 7), f, sy=H / 2 + 80)
    world(ctx, c)
    x = 900 - 140 * eio(clamp(c / SPLIT3))
    if c < SPLIT3:
        st = math.sin(c * 1.3)
        d = dadp(ctx, c, 'glare', 'wavy', x=x, red=False,
                 p=dict(lsh=40, lel=-10, rsh=40, rel=-10, torso=0, head=-4, lhip=8 * st, rhip=-8 * st, lkn=4, rkn=4))
        sweat(ctx, d['head'][0] + d['R'] * 0.9, d['head'][1] - d['R'] * 0.6, c, 0.7)
    else:
        u = spring(c, SPLIT3, 6)
        sp = lerp(8, 88, min(1.1, u))
        d = dadp(ctx, c, 'shock', 'shout', x=x, g=GND + 150 * min(1.0, u), red=True,
                 p=dict(lsh=lerp(40, 100, u), lel=-10, rsh=lerp(40, 100, u), rel=-10, torso=0, head=-6, lhip=sp, rhip=-sp, lkn=0, rkn=0))
        if c >= RIP3:
            # pants rip star
            rx, ry = x, GND + 150 - 120
            for j in range(8):
                a = j * math.pi / 4 + 0.2
                ctx.move_to(rx + 20 * math.cos(a), ry + 20 * math.sin(a)); ctx.line_to(rx + 60 * math.cos(a), ry + 60 * math.sin(a))
            setc(ctx, YEL); ctx.set_line_width(8); ctx.stroke()
            twitch(ctx, d['head'][0] + d['R'] * 0.75, d['head'][1] - d['R'] * 0.95, c, 1.0)
    snow_fall(ctx, c, 22, 0.8, 9)
    ctx.restore()
    if c >= RIP3 + 6:
        life.react_bubble(ctx, MOM, P(eye='closed', mouth='grin', head=4 * math.sin(c * 0.9)), c, RIP3 + 6, x=830, y=700, r=110, ring=PINK)
    label(ctx, "#2", 240, 330, 100, WHITE, 0.03, pop(c, 0, 4))
    label(ctx, "PENGUIN STEPS", 540, 440, 80, CYAN, -0.02, pop(c, 2, 6))
    if c < SPLIT3:
        label(ctx, "*tip tip tip...*", 540, 1460, 120, WHITE, -0.03, pop(c, 6, 9))
    elif c < 64:
        label(ctx, "*RRRIP!*", 540, 1460, 170, ORANGE, 0.03, pop(c, RIP3, RIP3 + 3))
    else:
        label(ctx, "\"...my PANTS.\"", 540, 1460, 130, WHITE, -0.02, pop(c, 64, 67))
    return cam_


# ------------------------------------------------------------------ shot 4: macro insert - #3 THE SALT
POUR4, GUST4, WIND4 = 6, 30, 48


def s4(ctx, f):
    c = f - 250   # 0..69
    blurred_world(ctx, 700, 1450, 1.7, c)
    ctx.save(); cam(ctx, 540, 960, 1.0 + 0.05 * c / 70, -2, shake_at(c, [GUST4], 5, 6), f)
    # icy ground strip at the bottom
    poly(ctx, [(-200, 1330), (1300, 1310), (1300, 2200), (-200, 2200)]); fl(ctx, ICE, 6)
    for j in range(6):
        ctx.move_to(-60 + j * 230, 1500); ctx.line_to(40 + j * 230, 1370)
    setc(ctx, (1, 1, 1, 0.75)); ctx.set_line_width(10); ctx.stroke()
    tilt = lerp(0.0, 1.9, eio(clamp((c - POUR4 + 4) / 12)))
    salt_bag(ctx, 330, 820, 1.05, tilt)
    # Dad's hands on the bag
    for (hx_, hy_) in ((230, 900), (420, 700)):
        ellipse(ctx, hx_, hy_, 44, 40); fl(ctx, DAD['skin'], 5)
    rnd = random.Random(4)
    for i in range(140):
        t0 = POUR4 + 4 + i * 0.16
        age = c - t0
        if age < 0:
            continue
        sx_, sy_ = 520 + rnd.uniform(-20, 20), 880
        if c < GUST4 or t0 > GUST4:
            px, py = sx_ + rnd.uniform(-40, 40) * age / 10, sy_ + 26 * age
            if py > 1340:
                py = 1340 + rnd.uniform(-10, 10)
                if c >= GUST4:
                    continue
        else:
            g_age = c - GUST4
            base_y = min(1340, sy_ + 26 * (GUST4 - t0))
            px = sx_ + rnd.uniform(-60, 60) + 40 * g_age * (1 + rnd.random())
            py = base_y - 28 * g_age * (0.6 + rnd.random()) + 40 * math.sin(g_age * 0.4 + i)
        ellipse(ctx, px, py, 7, 6); fl(ctx, WHITE, 2)
    if c >= GUST4:   # wind swirl lines
        for j in range(4):
            ph = clamp((c - GUST4 - j * 2) / 18)
            x0 = lerp(-200, 1300, ph)
            ctx.new_path(); ctx.move_to(x0 - 300, 1100 - 140 * j); ctx.curve_to(x0 - 150, 1000 - 140 * j, x0, 1180 - 140 * j, x0 + 120, 1060 - 140 * j)
            setc(ctx, (1, 1, 1, 0.85 * (1 - ph))); ctx.set_line_width(10); ctx.stroke()
    ctx.restore()
    label(ctx, "#3", 240, 330, 100, WHITE, 0.03, pop(c, 0, 4))
    label(ctx, "THE SALT", 540, 440, 80, GOLD, -0.02, pop(c, 2, 6))
    if c < GUST4:
        label(ctx, "*shhhhhh...*", 540, 1460, 120, WHITE, -0.03, pop(c, POUR4 + 4, POUR4 + 7))
    elif c < WIND4:
        label(ctx, "*FWOOOSH!*", 540, 1460, 160, CYAN, 0.03, pop(c, GUST4, GUST4 + 3))
    else:
        label(ctx, "\"...WIND.\"", 540, 1460, 160, WHITE, -0.02, pop(c, WIND4, WIND4 + 3))
    return (540, 960, 1.0)


# ------------------------------------------------------------------ shot 5: close-up Dad - THIS ICE HATES ME
SHOUT5 = 16


def s5(ctx, f):
    c = f - 320   # 0..54
    blurred_world(ctx, 760, 1300, 1.8, c)
    ctx.save(); cam(ctx, 540, 960, 1.04 + 0.06 * c / 55, 0, shake_at(c, [SHOUT5], 8, 8), f)
    rect_r(ctx, 540 - 46, 980, 92, 140, 20); fl(ctx, DAD_R['skin'], 6)
    rect_r(ctx, 540 - 330, 1080, 660, 1000, 230); fl(ctx, DAD['shirt'], 7)
    R = 205
    ctx.save(); ctx.translate(540, 860); ctx.rotate(math.radians(3 * math.sin(c * 0.6) if c >= SHOUT5 else 0))
    if c < SHOUT5:
        doodle.head(ctx, R, DAD_R, P(eye=blink('glare', c, 4), mouth='wavy'), 1, 6)
    else:
        doodle.head(ctx, R, DAD_R, P(eye='glare', mouth='shout'), 1, 6)
    ctx.restore()
    hat(ctx, {'head': (540, 860), 'R': R}, HATD)
    salt_specks(ctx, 540, 900, R)
    if c >= SHOUT5:
        twitch(ctx, 540 + R * 0.8, 860 - R * 0.9, c, 1.2)
        rays(ctx, 540, 860, 260, 460, 0.5 + 0.2 * math.sin(c), CYAN, 0.35)
    ctx.restore()
    label(ctx, "\"THIS ICE...", 540, 1330, 130, WHITE, -0.03, pop(c, 2, 5))
    if c >= SHOUT5:
        label(ctx, "HATES ME!!\"", 540, 1460, 150, CYAN, 0.02, pop(c, SHOUT5, SHOUT5 + 3))
    return (540, 960, 1.0)


# ------------------------------------------------------------------ shot 6: wide - the kid's sled, ONE move
PUT6, GRAB6, SIT6, PUSH6, STOP6, ONE6 = 4, 16, 30, 40, 74, 82


def s6(ctx, f):
    c = f - 375   # 0..114
    cam_ = (720, 1300, 0.9 + 0.03 * eio(c / 115))
    ctx.save(); cam(ctx, *cam_, 0, shake_at(c, [STOP6], 5, 6), f)
    world(ctx, c)
    # Dad on his belly-ish (on his back), watching
    dd = flat_back(ctx, c, x=1000, u=1.0, eye='shock' if c >= PUSH6 else 'dizzy', mouth='o')
    if c < PUSH6:
        stars(ctx, dd['head'][0], dd['head'][1] - 40, c)
    if c < PUT6 + 4:
        Y.mug(ctx, 1300, GND - 10, 0.9, c)
    else:
        Y.mug(ctx, 1380, GND - 8, 0.9, c)   # put down on the snow
    if c < SIT6:
        d = kidp(ctx, c, 'normal', 'flat', x=1290, mug=c < PUT6,
                 p=dict(rsh=60 if c < PUT6 else lerp(20, 70, spring(c, GRAB6, 6)), rel=-40, lsh=10 if c < GRAB6 else 70, lel=-15))
        if c >= GRAB6:
            sled(ctx, 1290 - 40, GND - 60 + 30 * math.sin(c * 0.3) * 0, 0.8, -0.25)
    else:
        sx = 1260 if c < PUSH6 else lerp(1260, MAILX + 130, 1 - (1 - clamp((c - PUSH6) / (STOP6 - PUSH6))) ** 2)
        bump = -90 * max(0.0, math.cos((sx - 840) / 260 * math.pi / 2)) if abs(sx - 840) < 260 else 0.0
        sled(ctx, sx, GND + 30 + bump, 0.9, 0.12 * math.sin((sx - 840) / 260 * math.pi) if bump else 0.0)
        d = kidp(ctx, c, 'smug' if c >= PUSH6 else 'normal', 'grin' if c >= PUSH6 else 'flat', x=sx + 10, g=GND - 20 + bump, mug=False,
                 p=dict(lhip=-80, rhip=-80, lkn=0, rkn=0, rsh=lerp(30, -40, spring(c, PUSH6 - 4, 6)), rel=0, lsh=60, lel=-20, torso=-4))
        if PUSH6 <= c < STOP6:
            for j in range(4):
                ctx.move_to(sx + 140 + 60 * j, GND - 40 - 50 * j); ctx.line_to(sx + 330 + 60 * j, GND - 40 - 50 * j)
            setc(ctx, (1, 1, 1, 0.85)); ctx.set_line_width(8); ctx.stroke()
        if c >= STOP6:
            sparkle(ctx, MAILX + 20, 1250, 26, GOLD)
    snow_fall(ctx, c, 26, 0.85, 11)
    ctx.restore()
    if c < GRAB6:
        label(ctx, "*sigh.*", 540, 1460, 130, WHITE, -0.03, pop(c, PUT6, PUT6 + 3))
    elif c < PUSH6:
        label(ctx, "*thunk.*", 540, 1460, 130, WHITE, 0.03, pop(c, GRAB6, GRAB6 + 3))
    elif c < STOP6:
        label(ctx, "*WHEEEEE!*", 540, 1460, 160, CYAN, -0.03, pop(c, PUSH6, PUSH6 + 3))
    elif c < ONE6:
        label(ctx, "*clunk.*", 540, 1460, 140, GOLD, 0.03, pop(c, STOP6, STOP6 + 3))
    else:
        label(ctx, "\"One move.\"", 540, 1460, 150, WHITE, -0.02, pop(c, ONE6, ONE6 + 3))
    return cam_


# ------------------------------------------------------------------ shot 7: medium at the mailbox - IT'S SUNDAY
OPEN7, DAD7, SUN7, CARD7, WHAT7, FALL7 = 6, 20, 36, 46, 70, 92


def s7(ctx, f):
    c = f - 490   # 0..109
    blurred_world(ctx, 500, 1300, 1.6, c)
    ctx.save(); cam(ctx, 540, 960, 1.0 + 0.04 * c / 110, 2, shake_at(c, [FALL7], 7, 8), f)
    # ice strip
    poly(ctx, [(-200, 1560), (1300, 1540), (1300, 2200), (-200, 2200)]); fl(ctx, ICE, 6)
    mailbox_big(ctx, 330, 1060, 1.0, clamp((c - OPEN7) / 6), c)
    # the kid on his sled, looking up at the mailbox
    sled(ctx, 760, 1600, 1.3)
    look = c >= SUN7
    d = kidp(ctx, c, 'normal' if not look else 'closed', 'flat', x=780, g=1550, k=1.35, mug=False, f_=-1,
             p=dict(lhip=-80, rhip=-80, lkn=0, rkn=0, rsh=lerp(30, 120, spring(c, OPEN7 - 2, 6)) if c < SUN7 else 40,
                    rel=-20 if c < SUN7 else -60, lsh=40, lel=-60 if look else -20, torso=-4, head=4))
    ctx.restore()
    if c >= DAD7:
        hurt = c >= WHAT7
        life.react_bubble(ctx, DAD_R, P(eye='shock' if hurt else 'dizzy', mouth='shout' if hurt else 'o', head=4 * math.sin(c * 0.8)),
                          c, DAD7, x=200, y=630, r=110, ring=CYAN)
    if c >= CARD7:
        card(ctx, 'p2', c, CARD7, 200)
    if c < DAD7:
        label(ctx, "*creeeak...*", 540, 1460, 130, WHITE, -0.03, pop(c, OPEN7, OPEN7 + 3))
    elif c < SUN7:
        label(ctx, "\"...Dad.\"", 540, 1460, 150, WHITE, 0.02, pop(c, DAD7 + 2, DAD7 + 5))
    elif c < WHAT7:
        label2(ctx, "\"It's", "SUNDAY.\"", WHITE, pop(c, SUN7, SUN7 + 3), 150, col2=CYAN, y=1440)
    elif c < FALL7:
        label(ctx, "\"...SUNDAY?!\"", 540, 1460, 150, ORANGE, -0.03, pop(c, WHAT7, WHAT7 + 3))
    else:
        label(ctx, "*WHUMP!*", 540, 1460, 170, ORANGE, 0.03, pop(c, FALL7, FALL7 + 3))
    return (540, 960, 1.0)


def s_loop(ctx, f):
    return s1(ctx, f, f - 600 + 2)


SHOTS = [(0, s1), (60, s2), (165, s3), (250, s4), (320, s5), (375, s6), (490, s7), (600, s_loop)]
CUTS = [60, 165, 250, 320, 375, 490, 600]
FG = (s1, s2, s6, s_loop)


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
                              "-i", "out/icy_driveway_audio.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-profile:v", "high", "-level", "4.2",
                              "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-g", "30", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                              "-shortest", "-movflags", "+faststart", sys.argv[2]], stdin=subprocess.PIPE)
        for f in range(N):
            p.stdin.write(bytes(render1(f).get_data()))
        p.stdin.close(); p.wait()
