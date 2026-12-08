"""'DON'T EAT THE COOKIE DOUGH'. Original, general-audience comedy short, 22s (cosy winter-evening kitchen, December baking).
Shape ('parent secretly does the same thing' - winners in the good slots: Santa is WATCHING/works on Dad 1169,
Mom on phone/Mom does it too 1119, Mom tree 1217, kid wrapped gift 1101): kid sneaks dough 3x, escalating ->
only ONE cookie comes out of the oven -> twist: DAD ate the rest -> loop.
Hook:   kitchen medium: Mom holding the baking tray out with ONE tiny cookie (11 empty grease spots), shouting; the kid
        behind the table with dough all over his face + an empty bowl. "ONE... COOKIE?!" + 'BAKING CHRISTMAS COOKIES:'
Beat 0: wide '1 HOUR EARLIER:' *THUNK* huge bowl of dough "48 COOKIES!" -> finger wag "Do NOT eat the DOUGH." -> she leaves
Beat 1: low-angle Dutch #1 ONE FINGER *swipe* -> *lick* "...mmm." -> Mom bubble "Are you eating the dough?!" -> "NO!!"
Insert: macro #2 THE SPOON giant spoon *SCOOOOP!* -> half the mound gone
Close-up (the one face shot): #3 BOTH CHEEKS kid stuffed *NOM NOM NOM!* -> Mom bubble -> "*gulp* ...what dough?"
Wide:   Mom peers into the bowl: a marble-sized ball "...a MARBLE?" -> *DING!* -> tray: ONE tiny cookie "ONE. COOKIE?!" (shout)
        -> kid: "I only had THREE bites!"
Twist:  medium: Dad strolls in licking a wooden spoon, a SECOND empty bowl under his arm, dough mustache "Honey... the dough
        is AMAZING." PLOT TWIST: DAD ATE THE REST. -> Mom twitch "...unbelievable." -> hook loop."""
from eng3 import *
import doodle, sys, subprocess, random
import numpy as np, cv2
from doodle import INK, fl, ink, draw
from scenes6 import pop, sparkle, shake_at
from scenes32 import label, rect_r, face, rays
from scenes48 import label2
from scenes58 import sweat, twitch
import scenes144 as S
import scenes147 as WC
import scenes84
from scenes84 import FLOOR, GND, TX0, TX1, TY
import scenes13
from scenes13 import card as _card13
import life
from life import blink, spring, breathe

_F = S._F
cam = S.cam
eio = S.eio

RED = hx('ff3b5c'); PINK = hx('ff5fa8'); ORANGE = hx('ff8a1f'); PURPLE = hx('8a3cff'); GREEN = hx('22b45a')
BLUE = hx('1f8bff'); YEL = hx('fff27a'); GOLD = hx('ffc93c'); WHITE = (1, 1, 1); CYAN = hx('7fe3ff'); MINT = hx('3fd6a0')
DOUGH = hx('f3d49a'); DOUGH_D = hx('d9b070'); CHIP = hx('5a3220'); BAKE = hx('e0a04a'); TRAY = hx('c9ced8')
WOOD = hx('c47a3e')
KID = S.KID
MOM = S.MOM
DAD = dict(doodle.DAD, shirt=hx('22b45a'))
N = 660
MOMX = S.MOMX
KIDX = 990
BOWLX = 1185

CAPS = {'p1': [[("BAKING CHRISTMAS", OUT)], [("COOKIES:", ORANGE)]],
        'p2': [[("PLOT TWIST:", RED)], [("DAD ATE ", OUT), ("THE REST.", GREEN)]]}
scenes13.CAPS = CAPS
card = _card13

world = S.world
fg_props = S.fg_props
kid = S.kid
mom = S.mom
stand = S.stand
dad = None


def dadp(ctx, lf, eye='happy', mouth='smile', p=None, x=1700, f_=-1, g=GND):
    br = breathe(lf, 1)
    q = dict(eye=blink(eye, lf, 1), mouth=mouth, torso=br['torso'], head=br['head'], lsh=14, lel=-10, rsh=14, rel=-10)
    q.update(p or {})
    return stand(ctx, DAD, x, 1.1, P(**q), f_, g)


# ------------------------------------------------------------------ props
def bowl(ctx, x, y, amt=1.0, s=1.0, lf=0, col=MINT, smear=False):
    """mixing bowl; (x,y) bottom centre; amt = how much dough is left (0..1)"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ellipse(ctx, 0, -130, 175, 34); fl(ctx, hx('2a9a78'), 5)               # inner rim (back)
    if amt > 0.02:
        h = 40 + 150 * amt; w = 40 + 120 * amt ** 0.6
        ctx.new_path(); ctx.move_to(-w, -126); ctx.curve_to(-w * 0.9, -126 - h, w * 0.9, -126 - h, w, -126); ctx.close_path()
        fl(ctx, DOUGH, 5)
        rnd = random.Random(4)
        for j in range(int(4 + 8 * amt)):
            u = rnd.uniform(-0.75, 0.75)
            yy = -126 - rnd.uniform(0.1, 0.85) * h * 0.75 * (1 - u * u)
            ellipse(ctx, u * w, yy, 9, 7, rnd.uniform(0, 3)); setc(ctx, CHIP); ctx.fill()
        ctx.new_path(); ctx.arc(-w * 0.25, -126 - h * 0.55, w * 0.3, 3.6, 4.6); setc(ctx, (1, 1, 1, 0.6)); ctx.set_line_width(6); ctx.stroke()
    ctx.new_path(); ctx.move_to(-175, -130); ctx.curve_to(-170, -20, -110, 0, 0, 0); ctx.curve_to(110, 0, 170, -20, 175, -130)
    ctx.curve_to(120, -110, -120, -110, -175, -130); ctx.close_path(); fl(ctx, col, 6)
    for j in range(5):   # polka dots
        ellipse(ctx, -110 + 55 * j, -62 + 8 * (j % 2), 10, 10); setc(ctx, WHITE); ctx.fill()
    if smear:
        for (px, py) in ((-120, -118), (60, -108), (140, -96)):
            ellipse(ctx, px, py, 22, 12); setc(ctx, DOUGH); ctx.fill()
    ctx.restore()


def cookie(ctx, x, y, r, a=0.0, glow=0.0):
    if glow > 0:
        rays(ctx, x, y, r * 1.6, r * 3.2, glow, GOLD, 0.25)
    ctx.save(); ctx.translate(x, y); ctx.rotate(a)
    ellipse(ctx, 0, 0, r, r * 0.9); fl(ctx, BAKE, max(3, r * 0.12))
    for (px, py) in ((-0.4, -0.3), (0.3, -0.2), (0.0, 0.35), (0.45, 0.3), (-0.35, 0.3)):
        ellipse(ctx, px * r, py * r, r * 0.13, r * 0.11); setc(ctx, CHIP); ctx.fill()
    ctx.restore()


def tray(ctx, x, y, s=1.0, a=0.0, n=1, lf=0, mitt=True):
    """baking tray; (x,y) centre. n = 1: ONE tiny cookie + empty grease spots; n = 12: full tray"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    rect_r(ctx, -190, -70, 380, 140, 14); fl(ctx, TRAY, 6)
    rect_r(ctx, -172, -54, 344, 108, 10); setc(ctx, hx('aeb4c0')); ctx.fill()
    for i in range(4):
        for j in range(3):
            px, py = -126 + 84 * i, -30 + 30 * j
            if n >= 12:
                cookie(ctx, px, py, 24, i + j)
            elif not (i == 1 and j == 1):
                ellipse(ctx, px, py, 22, 14); setc(ctx, (0.55, 0.45, 0.3, 0.12)); ctx.fill()     # faint grease spot: a cookie that isn't there
    if n < 12:
        cookie(ctx, -42, 0, 20 + 1.5 * math.sin(lf * 0.3), 0.3, glow=0.6)
        sparkle(ctx, -10, -26, 9 + 3 * math.sin(lf * 0.5), GOLD)
    if mitt:
        for sd in (-1, 1):
            ellipse(ctx, sd * 196, 4, 42, 54); fl(ctx, RED, 5)
            ctx.rectangle(sd * 196 - 40, 30, 80, 18); setc(ctx, WHITE); ctx.fill()
    ctx.restore()


def spoon(ctx, x0, y0, x1, y1, load=0.0, s=1.0):
    """wooden spoon from handle end (x0,y0) to bowl (x1,y1); load = dough on it"""
    ctx.new_path(); ctx.move_to(x0, y0); ctx.line_to(x1, y1); ink(ctx, 22 * s); ctx.stroke()
    ctx.new_path(); ctx.move_to(x0, y0); ctx.line_to(x1, y1); setc(ctx, WOOD); ctx.set_line_width(13 * s); ctx.stroke()
    a = math.atan2(y1 - y0, x1 - x0)
    ellipse(ctx, x1 + math.cos(a) * 26 * s, y1 + math.sin(a) * 26 * s, 40 * s, 28 * s, a); fl(ctx, WOOD, 5)
    if load > 0:
        ellipse(ctx, x1 + math.cos(a) * 26 * s, y1 + math.sin(a) * 26 * s - 18 * s * load, 46 * s * load, 34 * s * load, a); fl(ctx, DOUGH, 4)
        ellipse(ctx, x1 + math.cos(a) * 30 * s, y1 + math.sin(a) * 30 * s - 30 * s * load, 7 * s, 6 * s); setc(ctx, CHIP); ctx.fill()


def smear(ctx, d, a=1.0):
    """cookie dough all over the face"""
    hx_, hy = d['head']; R = d['R']
    for (u, v, r) in ((-0.42, 0.5, 0.14), (0.38, 0.52, 0.12), (0.05, 0.62, 0.1), (-0.62, 0.2, 0.1), (0.6, 0.08, 0.08), (-0.1, -0.55, 0.09)):
        ellipse(ctx, hx_ + u * R, hy + v * R, r * R * a, r * R * 0.8 * a); fl(ctx, DOUGH, 3)


def stuffed(ctx, d, a=1.0):
    hx_, hy = d['head']; R = d['R']
    for sd in (-1, 1):
        ellipse(ctx, hx_ + sd * R * 0.62, hy + R * 0.38, R * 0.36 * a, R * 0.3 * a); fl(ctx, d.get('skin', KID['skin']), 4)
        ellipse(ctx, hx_ + sd * R * 0.66, hy + R * 0.36, R * 0.16 * a, R * 0.1 * a); setc(ctx, (1, 0.55, 0.6, 0.7)); ctx.fill()


def blurred(ctx, cx, cy, z, lf):
    tmp = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    t = cairo.Context(tmp); cam(t, cx, cy, z, 0, 0, lf); world(t, lf); scenes84.table(t, plate=False); bowl(t, BOWLX, TY - 6, 0.6)
    tmp.flush()
    a = np.ndarray((H, tmp.get_stride() // 4, 4), np.uint8, tmp.get_data())
    a[...] = cv2.GaussianBlur(a, (0, 0), 14); tmp.mark_dirty()
    ctx.set_source_surface(tmp, 0, 0); ctx.paint()


# ------------------------------------------------------------------ shot 1: hook
HOOKCAM = (900, 1130, 0.97)
HMOMX = 610


def hook_scene(ctx, lf):
    world(ctx, lf)
    d = kid(ctx, lf, 'shock', 'wavy', p=dict(rsh=40, rel=-70, lsh=40, lel=-70, head=4 + 3 * math.sin(lf * 0.6)), x=KIDX)
    smear(ctx, d)
    sweat(ctx, d['head'][0] + d['R'] * 1.0, d['head'][1] - d['R'] * 0.3, lf, 0.8)
    scenes84.table(ctx, plate=False)
    bowl(ctx, BOWLX, TY - 6, 0.0, smear=True)
    spoon(ctx, BOWLX + 110, TY - 260, BOWLX + 40, TY - 150)
    sh = 3 * math.sin(lf * 1.3)
    m = mom(ctx, lf, 'glare', 'shout', x=HMOMX, f_=1, p=dict(rsh=112, rel=-35, lsh=112, lel=-35, head=-6 + sh, torso=-4))
    twitch(ctx, m['head'][0] - m['R'] * 0.75, m['head'][1] - m['R'] * 0.8, lf, 1.0)
    fx, fy = m['front']
    tray(ctx, fx + 100, fy - 30, 1.1, -0.1 + 0.03 * math.sin(lf * 0.9), 1, lf)
    return d, m


def s1(ctx, f, lf=None):
    lf = f if lf is None else lf
    z = HOOKCAM[2] + 0.05 * eio(pop(lf, 0, 60))
    cam_ = (HOOKCAM[0], HOOKCAM[1], z)
    ctx.save(); cam(ctx, *cam_, 0, shake_at(lf, [0], 6, 8), f)
    hook_scene(ctx, lf)
    ctx.restore()
    card(ctx, 'p1', f, -6 if lf == f else f - lf - 6)
    t = 1 if lf == f else pop(lf, 0, 3)
    label2(ctx, "\"ONE...", "COOKIE?!\"", WHITE, t, 140, col2=GOLD, y=1430)
    return cam_


# ------------------------------------------------------------------ shot 2: wide - 1 HOUR EARLIER
THUNK2, WAG2, LEAVE2 = 6, 36, 66


def s2(ctx, f):
    c = f - 60   # 0..89
    cam_ = (1000, 1180, 0.86 + 0.03 * c / 90)
    ctx.save(); cam(ctx, *cam_, 0, shake_at(c, [THUNK2 + 4], 4, 5), f)
    world(ctx, c)
    stare = c >= LEAVE2
    d = kid(ctx, c, 'sparkle' if stare else 'happy', 'grin' if not stare else 'o',
            p=dict(rsh=40, rel=-60, lsh=40, lel=-60, head=-6 + (3 * math.sin(c * 0.5) if stare else 0)), x=KIDX)
    if stare:
        ellipse(ctx, d['head'][0] - d['R'] * 0.1, d['head'][1] + d['R'] * 0.72, 7, 12 + 4 * math.sin(c * 0.4)); setc(ctx, CYAN); ctx.fill()   # drool
    scenes84.table(ctx, plate=False)
    drop = spring(c, THUNK2, 6)
    bowl(ctx, BOWLX, TY - 6 - 160 * (1 - drop), 1.0, lf=c)
    leave = eio(clamp((c - LEAVE2) / 18))
    wag = c >= WAG2
    walk = 18 * math.sin(c * 0.6) if c >= LEAVE2 else 0
    m = mom(ctx, c, 'happy' if not wag else 'glare', 'grin' if not wag else 'flat', x=lerp(MOMX - 60, -200, leave),
            f_=1 if c < LEAVE2 else -1,
            p=dict(rsh=(150 + 12 * math.sin(c * 1.4)) if wag and c < LEAVE2 else 30, rel=-160 if wag and c < LEAVE2 else -20,
                   lsh=20, lel=-20, lhip=walk, rhip=-walk))
    ctx.restore()
    label(ctx, "1 HOUR EARLIER:", 540, 330, 90, WHITE, 0.02, pop(c, 0, 4))
    if c < WAG2:
        label(ctx, "\"48 COOKIES!\"", 540, 1440, 150, GOLD, -0.03, pop(c, THUNK2 + 4, THUNK2 + 7))
    elif c < LEAVE2 + 4:
        label2(ctx, "\"Do NOT eat", "the DOUGH.\"", WHITE, pop(c, WAG2, WAG2 + 3), 124, col2=RED, y=1420)
    else:
        label(ctx, "*stare...*", 540, 1440, 140, CYAN, 0.03, pop(c, LEAVE2 + 4, LEAVE2 + 7))
    return cam_


# ------------------------------------------------------------------ shot 3: low-angle Dutch - #1 ONE FINGER
SWIPE3, LICK3, ASK3, NO3 = 10, 26, 48, 68


def s3(ctx, f):
    c = f - 150   # 0..89
    cam_ = (1060, 1130, 1.2 + 0.04 * c / 90)
    ctx.save(); cam(ctx, *cam_, -6, shake_at(c, [NO3], 6, 6), f, sy=H / 2 + 80)
    world(ctx, c)
    reach_ = spring(c, SWIPE3, 6) * (1 - spring(c, LICK3 - 4, 6))
    lick = c >= LICK3
    panic = c >= ASK3
    no = c >= NO3
    arm = dict(lsh=lerp(40, 70, reach_), lel=lerp(-60, 10, reach_)) if not lick else dict(lsh=120, lel=-150)
    if no:
        arm = dict(lsh=20, lel=-10, rsh=20, rel=-10)
    d = kid(ctx, c, ('shock' if panic else 'closed' if lick else 'sparkle'),
            ('shout' if no else 'o' if panic else 'grin' if lick else 'smile'),
            p=dict(dict(rsh=40, rel=-60, head=(-8 if not no else 0) + 2 * math.sin(c * 0.3)), **arm), x=KIDX - 150, f_=1)
    if c >= LICK3:
        smear(ctx, d, 0.6)
    if lick and not panic:
        hx_, hy = d['back'] if False else d['front']
        ellipse(ctx, d['head'][0] - d['R'] * 0.3, d['head'][1] + d['R'] * 0.5, 12, 10); fl(ctx, DOUGH, 3)
    if panic:
        sweat(ctx, d['head'][0] + d['R'] * 1.05, d['head'][1] - d['R'] * 0.3, c, 0.9)
    scenes84.table(ctx, plate=False)
    amt = 1.0 - 0.08 * clamp((c - SWIPE3) / 10)
    bowl(ctx, BOWLX, TY - 6, amt, lf=c)
    if SWIPE3 <= c < LICK3:
        ctx.new_path(); ctx.move_to(BOWLX + 30, TY - 300); ctx.curve_to(BOWLX - 20, TY - 280, BOWLX - 60, TY - 250, BOWLX - 70, TY - 230)
        setc(ctx, (1, 1, 1, 0.9)); ctx.set_line_width(8); ctx.stroke()
    ctx.restore()
    if ASK3 <= c:
        life.react_bubble(ctx, MOM, P(eye='glare', mouth='o', head=3 * math.sin(c * 0.5)), c, ASK3, x=820, y=660, r=115, ring=BLUE)
    label(ctx, "#1: ONE FINGER", 540, 340, 92, WHITE, -0.03, pop(c, 0, 4))
    if c < LICK3:
        label(ctx, "*swipe*", 540, 1440, 150, WHITE, 0.03, pop(c, SWIPE3, SWIPE3 + 3))
    elif c < ASK3:
        label(ctx, "\"...mmm.\"", 540, 1440, 150, GOLD, -0.03, pop(c, LICK3, LICK3 + 3))
    elif c < NO3:
        label2(ctx, "\"Are you eating", "the DOUGH?!\"", WHITE, pop(c, ASK3, ASK3 + 3), 108, col2=BLUE, y=1420)
    else:
        label(ctx, "\"NO!!\"", 540, 1440, 180, RED, 0.04, pop(c, NO3, NO3 + 3))
    return cam_


# ------------------------------------------------------------------ shot 4: macro insert - #2 THE SPOON
SCOOP4 = 22


def s4(ctx, f):
    c = f - 240   # 0..69
    blurred(ctx, BOWLX, 1150, 1.9, c)
    ctx.save(); cam(ctx, 540, 960, 1.0 + 0.05 * c / 70, 3, shake_at(c, [SCOOP4], 7, 7), f)
    amt = lerp(0.92, 0.45, eio(clamp((c - SCOOP4) / 6)))
    bowl(ctx, 540, 1900, amt, s=3.0, lf=c)
    dig = spring(c, 4, 8)
    up = eio(clamp((c - SCOOP4) / 14))
    x1 = lerp(980, 600, dig); y1 = lerp(700, 1080, dig) - 420 * up
    x0 = x1 + 330; y0 = y1 - 420
    spoon(ctx, x0, y0, x1, y1, 1.6 * clamp((c - SCOOP4) / 4), 2.6)
    if c >= SCOOP4:
        for j in range(6):   # crumbs
            ph = clamp((c - SCOOP4) / 16)
            ellipse(ctx, x1 + 60 * math.cos(j) * (1 + ph * 3), y1 + 40 * math.sin(j * 1.7) + 200 * ph * ph, 12, 10); fl(ctx, DOUGH, 3)
    ctx.restore()
    label(ctx, "#2: THE SPOON", 540, 340, 96, WHITE, 0.03, pop(c, 0, 4))
    if c >= SCOOP4:
        label(ctx, "*SCOOOOP!*", 540, 1440, 160, ORANGE, -0.03, pop(c, SCOOP4, SCOOP4 + 3))
    else:
        label(ctx, "*dig... dig...*", 540, 1440, 120, WHITE, -0.03, pop(c, 4, 7))
    return (540, 960, 1.0)


# ------------------------------------------------------------------ shot 5: close-up - #3 BOTH CHEEKS
SWEET5, GULP5 = 24, 42


def s5(ctx, f):
    c = f - 310   # 0..69
    blurred(ctx, KIDX, 1150, 1.8, c)
    ctx.save(); cam(ctx, 540, 960, 1.02 + 0.06 * c / 70, 0, shake_at(c, [GULP5], 7, 7), f)
    rect_r(ctx, 540 - 46, 990, 92, 140, 20); fl(ctx, KID['skin'], 6)
    rect_r(ctx, 540 - 300, 1090, 600, 1000, 220); fl(ctx, KID['shirt'], 7)
    R = 200
    gulp = c >= GULP5
    chew = 0 if gulp else math.sin(c * 1.1)
    ctx.save(); ctx.translate(540, 870); ctx.rotate(math.radians(3 * chew))
    eye = 'happy' if c < SWEET5 else ('shock' if c < GULP5 else 'smug')
    doodle.head(ctx, R, KID, P(eye=blink(eye, c, 3) if c < SWEET5 else eye, mouth='flat' if not gulp else 'smile'), 1, 6)
    d = dict(head=(0, 0), R=R, skin=KID['skin'])
    puff = 1.0 + 0.08 * chew if not gulp else max(0.0, 1 - (c - GULP5) / 5)
    if puff > 0.05:
        stuffed(ctx, d, puff)
    smear(ctx, d, 1.0)
    ctx.restore()
    if c >= SWEET5 and not gulp:
        sweat(ctx, 540 + R * 1.05, 870 - R * 0.35, c, 1.2)
    ctx.restore()
    if SWEET5 <= c:
        life.react_bubble(ctx, MOM, P(eye='glare', mouth='flat', head=3 * math.sin(c * 0.5)), c, SWEET5, x=850, y=640, r=110, ring=BLUE)
    label(ctx, "#3: BOTH CHEEKS", 540, 340, 92, WHITE, 0.03, pop(c, 0, 4))
    if c < SWEET5:
        label(ctx, "*NOM NOM NOM!*", 540, 1440, 140, ORANGE, -0.03, pop(c, 3, 6))
    elif c < GULP5:
        label(ctx, "\"...sweetie?\"", 540, 1440, 140, BLUE, 0.03, pop(c, SWEET5, SWEET5 + 3))
    else:
        label2(ctx, "*GULP.*", "\"...what dough?\"", CYAN, pop(c, GULP5, GULP5 + 3), 120, col2=WHITE, y=1420)
    return (540, 960, 1.0)


# ------------------------------------------------------------------ shot 6: wide - ONE COOKIE
DING6, ONE6, BITES6 = 34, 50, 86


def s6(ctx, f):
    c = f - 380   # 0..119
    cam_ = (930, 1150, 0.92 + 0.08 * eio(clamp((c - ONE6) / 8)))
    ctx.save(); cam(ctx, *cam_, 0, shake_at(c, [ONE6], 8, 10), f)
    world(ctx, c)
    out_ = c >= DING6
    d = kid(ctx, c, 'shock' if c < BITES6 else 'sad', 'o' if c < BITES6 else 'wavy',
            p=dict(rsh=40 if c < BITES6 else 120, rel=-60 if c < BITES6 else -150, lsh=40, lel=-60, head=4), x=KIDX)
    smear(ctx, d, 0.8)
    scenes84.table(ctx, plate=False)
    bowl(ctx, BOWLX, TY - 6, 0.0 if out_ else 0.03, smear=True)
    if not out_:
        m = mom(ctx, c, 'shock', 'o', x=MOMX + 60, f_=1, p=dict(rsh=90, rel=-60, lsh=20, lel=-20, head=10, torso=8))
        fx, fy = m['front']
        ellipse(ctx, fx + 18, fy - 22, 14, 13); fl(ctx, DOUGH, 3)          # the marble of dough between her fingers
        sparkle(ctx, fx + 40, fy - 50, 10, GOLD)
    else:
        lift = spring(c, DING6, 6)
        shout = c >= ONE6
        m = mom(ctx, c, 'glare' if shout else 'shock', 'shout' if shout else 'o', x=MOMX - 40, f_=1,
                p=dict(rsh=lerp(30, 112, lift), rel=-35, lsh=lerp(30, 112, lift), lel=-35, head=-6 + (3 * math.sin(c * 1.3) if shout else 0)))
        fx, fy = m['front']
        tray(ctx, fx + 100, fy - 30, 1.0, -0.1, 1, c)
        if shout:
            twitch(ctx, m['head'][0] - m['R'] * 0.75, m['head'][1] - m['R'] * 0.8, c, 1.0)
        if c < DING6 + 8:
            rays(ctx, fx + 90, fy - 20, 120, 300, 1 - (c - DING6) / 8, WHITE, 0.4)
    ctx.restore()
    if c < DING6:
        label(ctx, "\"...a MARBLE?\"", 540, 1440, 140, WHITE, -0.03, pop(c, 4, 7))
    elif c < ONE6:
        label(ctx, "*DING!*", 540, 1440, 170, GOLD, 0.03, pop(c, DING6, DING6 + 3))
    elif c < BITES6:
        label2(ctx, "\"ONE.", "COOKIE?!\"", WHITE, pop(c, ONE6, ONE6 + 3), 150, col2=RED, y=1430)
    else:
        label2(ctx, "\"I only had...", "THREE bites!\"", WHITE, pop(c, BITES6, BITES6 + 3), 116, col2=GOLD, y=1420)
    return cam_


# ------------------------------------------------------------------ shot 7: medium - Dad (twist)
DADIN7, AMAZ7, CARD7, UNB7 = 4, 22, 46, 84


def s7(ctx, f):
    c = f - 500   # 0..114
    cam_ = (1150, 1150, 0.88 + 0.04 * c / 115)
    ctx.save(); cam(ctx, *cam_, 2, shake_at(c, [CARD7], 5, 6), f)
    world(ctx, c)
    see = c >= AMAZ7
    d = kid(ctx, c, 'shock' if see else 'sad', 'o' if see else 'wavy', p=dict(rsh=40, rel=-60, lsh=40, lel=-60, head=4), x=KIDX)
    smear(ctx, d, 0.8)
    scenes84.table(ctx, plate=False)
    bowl(ctx, BOWLX - 20, TY - 6, 0.0, smear=True)
    tray(ctx, 840, TY - 30, 0.5, 0.0, 1, c, mitt=False)
    unb = c >= UNB7
    m = mom(ctx, c, 'closed' if unb else 'shock', 'flat' if unb else 'o', x=720, f_=1,
            p=dict(rsh=30 if not unb else 120, rel=-20 if not unb else -150, lsh=30, lel=-20, head=8 if unb else -6))
    if unb:
        twitch(ctx, m['head'][0] + m['R'] * 0.75, m['head'][1] - m['R'] * 0.8, c, 1.0)
    # Dad strolls in from the right, licking a spoon, an empty bowl under his arm
    u = eio(clamp((c - DADIN7) / 16))
    dx = lerp(2100, 1530, u)
    walk = math.sin(c * 0.6) * 20 * (1 - clamp((c - DADIN7 - 16) / 4))
    dd = dadp(ctx, c, 'happy', 'grin', x=dx, f_=-1, p=dict(lhip=walk, rhip=-walk, lsh=120, lel=-130, rsh=40, rel=-40, head=4 * math.sin(c * 0.3)))
    bx, by = dd['back']
    bowl(ctx, bx + 10, by + 70, 0.0, s=0.55, col=PINK, smear=True)
    hx_, hy = dd['head']; R = dd['R']
    lick = 6 * math.sin(c * 0.7)
    fx, fy = dd['front']
    spoon(ctx, fx, fy, hx_ - R * 0.45, hy + R * 0.42 + lick, 0.5, 0.8)
    for j in range(5):   # dough mustache
        ellipse(ctx, hx_ - R * 0.4 + R * 0.2 * j, hy + R * 0.45 + 4 * (j % 2), R * 0.14, R * 0.1); fl(ctx, DOUGH, 3)
    if c >= AMAZ7:
        sparkle(ctx, hx_ + R * 1.2, hy - R * 0.8, 22 + 5 * math.sin(c * 0.5), GOLD)
    ctx.restore()
    if c >= CARD7:
        card(ctx, 'p2', c, CARD7, 200)
    if c < AMAZ7:
        label(ctx, "*lick lick*", 540, 1440, 140, WHITE, -0.03, pop(c, DADIN7 + 4, DADIN7 + 7))
    elif c < UNB7:
        label2(ctx, "\"Honey... the dough", "is AMAZING.\"", WHITE, pop(c, AMAZ7, AMAZ7 + 3), 104, col2=GREEN, y=1420)
    else:
        label(ctx, "\"...unbelievable.\"", 540, 1440, 124, WHITE, 0.03, pop(c, UNB7, UNB7 + 3))
    return cam_


def s_loop(ctx, f):
    return s1(ctx, f, f - 615 + 2)


SHOTS = [(0, s1), (60, s2), (150, s3), (240, s4), (310, s5), (380, s6), (500, s7), (615, s_loop)]
CUTS = [60, 150, 240, 310, 380, 500, 615]
FG = (s1, s2, s6, s7, s_loop)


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
    elif sys.argv[1] == 'chunk':   # chunk <out.mp4> <f0> <f1>  (video only, for parallel rendering)
        f0, f1 = int(sys.argv[3]), int(sys.argv[4])
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", "30", "-i", "-",
                              "-c:v", "libx264", "-profile:v", "high", "-level", "4.2", "-preset", "medium", "-crf", "17",
                              "-pix_fmt", "yuv420p", "-g", "30", sys.argv[2]], stdin=subprocess.PIPE)
        for f in range(f0, f1):
            p.stdin.write(bytes(render1(f).get_data()))
        p.stdin.close(); p.wait()
    else:
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", "30", "-i", "-",
                              "-i", "out/cookie_dough_audio.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-profile:v", "high", "-level", "4.2",
                              "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-g", "30", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                              "-shortest", "-movflags", "+faststart", sys.argv[2]], stdin=subprocess.PIPE)
        for f in range(N):
            p.stdin.write(bytes(render1(f).get_data()))
        p.stdin.close(); p.wait()
