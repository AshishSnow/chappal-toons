"""'TAKING OFF WINTER BOOTS'. Original, general-audience comedy short, 22s (cosy winter front hallway).
Shape (14-day winners: star on top / Mom ONE move 2493, Batteries / Mom's drawer 2085, sprouts 2709): grown-up's
confident 'EASY.' -> 3 escalating fails -> the kid does it in ONE move -> twist -> loop.
Hook:   hallway medium shot: Mom leaning WAY back, both hands on the kid's red snow boot, kid hopping on one foot,
        grabbing the coat hook, Dad's scarf flying "COME... OFF...!!" + caption 'TAKING OFF WINTER BOOTS:'
Beat 1: low-angle Dutch: #1 THE PULL "Boots off? EASY." -> *HNNNGH!* -> the whole kid slides across the floor with
        the boot *SKRRRT!* -> "...still ON." (Dad bubble laughs)
Beat 2: wide: #2 TUG OF WAR Dad holds the kid, Mom pulls -> *POP!* Mom flies back onto the bench holding... a SOCK.
Insert: macro: #3 THE SOAP giant boot, Mom's hand squeezes soap in *SQUIRT!* -> *squish... squish...* "...STILL STUCK."
Close-up (the one face shot): Mom "WHY WON'T... IT COME OFF?!" (shout)
Wide:   kid *sigh.* -> bends down -> *ZIIIIP!* side zipper -> *plop.* boot drops off -> "It has a ZIPPER, Mom." *ding!*
Twist:  medium: Mom "...and the OTHER one?" -> kid lifts the other foot: NO zipper. PLOT TWIST: THE OTHER ONE HAS
        NO ZIPPER. -> Mom grabs it, leans back -> hook loop."""
from eng3 import *
import doodle, sys, subprocess, random
import numpy as np, cv2
from doodle import INK, fl, ink, draw
from scenes6 import pop, sparkle, shake_at
from scenes32 import label, rect_r, face, rays
from scenes48 import label2
from scenes58 import sweat, twitch
import scenes139 as SD
import scenes143 as SG
import scenes13
from scenes13 import card as _card13
import life
from life import blink, spring, breathe

_F = SD._F
cam = SD.cam
eio = SD.eio

RED = hx('ff3b5c'); PINK = hx('ff5fa8'); ORANGE = hx('ff8a1f'); PURPLE = hx('8a3cff'); GREEN = hx('22b45a')
BLUE = hx('1f8bff'); YEL = hx('fff27a'); GOLD = hx('ffc93c'); WHITE = (1, 1, 1); CYAN = hx('7fe3ff'); MINT = hx('3fd6a0')
KIDC = dict(doodle.BOY, hood=False, shades=False, shirt=hx('2fae5f'), pants=hx('3d7bff'), shoes=hx('f4f4ff'), sleeve=1.0, tag='SON')
DADC = dict(doodle.DAD, shirt=hx('ff8a1f'), pants=hx('3a4258'), sleeve=1.0, tag='DAD')
MOM = dict(doodle.MOM_G, shirt=hx('8a3cff'), pants=hx('2f4a8a'), shoes=hx('ffc93c'), sleeve=1.0, tag='MOM')
BOOTC = hx('ff3b5c'); CUFF = hx('fffaf0'); SOLE = hx('4a3a5a')
N = 660
FLOOR, GND = SD.FLOOR, SD.GND
KM, KK, KD = 1.08, 0.94, 1.1
KIDX, MOMX, DADX = 1180, 760, 1420

CAPS = {'p1': [[("TAKING OFF ", OUT)], [("WINTER BOOTS:", BLUE)]],
        'p2': [[("PLOT TWIST:", RED)], [("THE OTHER ONE", OUT)], [("HAS NO ZIPPER.", GOLD)]]}
scenes13.CAPS = CAPS
card = _card13


# ------------------------------------------------------------------ props
def kboot(ctx, x, y, a=0.0, s=1.0, f_=1, zipper=False, zopen=0.0, col=BOOTC):
    """kid's red snow boot. (x, y) = the ankle/foot point, shaft points 'up' (rotated by a), toe toward f_."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s * f_, s)
    lw = 4.0 / max(s, 0.3)
    # shaft + foot
    ctx.new_path(); ctx.move_to(-30, -78); ctx.line_to(26, -78); ctx.line_to(28, -6)
    ctx.curve_to(52, -4, 70, 4, 72, 26); ctx.line_to(-34, 26); ctx.line_to(-34, -20); ctx.close_path()
    fl(ctx, col, lw)
    rect_r(ctx, -40, 18, 116, 20, 9); fl(ctx, SOLE, lw)                     # sole
    for k in range(4):
        ctx.move_to(-30 + 26 * k, 38); ctx.line_to(-24 + 26 * k, 30); ink(ctx, lw * 0.6); ctx.stroke()
    ellipse(ctx, 40, 6, 18, 7); setc(ctx, (1, 1, 1, 0.45)); ctx.fill()     # toe shine
    # fluffy cuff
    for k in range(5):
        ellipse(ctx, -30 + 14 * k, -84, 14, 13); fl(ctx, CUFF, lw * 0.8)
    if zipper:
        zx = -6
        ctx.move_to(zx, -72); ctx.line_to(zx, 10)
        setc(ctx, hx('c9d0dc')); ctx.set_line_width(6); ctx.stroke()
        for k in range(10):
            yy = -70 + 8 * k
            ctx.move_to(zx - 4, yy); ctx.line_to(zx + 4, yy); ink(ctx, 1.6); ctx.stroke()
        if zopen > 0:   # opened slit
            yy = lerp(-72, 10, zopen)
            ctx.new_path(); ctx.move_to(zx, -76); ctx.line_to(zx - 10 * zopen, (yy - 76) / 2); ctx.line_to(zx, yy)
            ctx.line_to(zx + 10 * zopen, (yy - 76) / 2); ctx.close_path(); setc(ctx, hx('3d7bff')); ctx.fill()
        zy = lerp(-74, 8, zopen)
        rect_r(ctx, zx - 6, zy - 2, 12, 20, 4); fl(ctx, GOLD, lw * 0.7)    # zipper pull
    ctx.restore()


def boot_on(ctx, b, side='r', s=1.0, f_=1, **kw):
    ft, kn = b[side + 'foot'], b[side + 'knee']
    a = math.atan2(kn[0] - ft[0], -(kn[1] - ft[1]))
    kboot(ctx, ft[0], ft[1] + 6 * s, a, s, f_, **kw)


def sock(ctx, x, y, a=0.0, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    ctx.new_path(); ctx.move_to(-20, -60); ctx.line_to(20, -60); ctx.line_to(20, 10); ctx.curve_to(20, 40, 70, 30, 70, 50)
    ctx.curve_to(70, 70, 0, 72, -20, 40); ctx.close_path(); fl(ctx, WHITE, 4)
    for k in range(3):
        ctx.move_to(-20, -50 + 14 * k); ctx.line_to(20, -50 + 14 * k); setc(ctx, RED); ctx.set_line_width(6); ctx.stroke()
    ctx.restore()


def soap(ctx, x, y, a=0.0, s=1.0, squeeze=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s * (1 + 0.08 * squeeze), s * (1 - 0.05 * squeeze))
    rect_r(ctx, -50, -120, 100, 200, 30); fl(ctx, PINK, 5)
    rect_r(ctx, -18, -160, 36, 44, 8); fl(ctx, WHITE, 4)
    rect_r(ctx, -32, -40, 64, 70, 14); fl(ctx, WHITE, 3)
    for k in range(3):
        ellipse(ctx, -12 + 12 * k, -8 + 6 * (k % 2), 8, 8); fl(ctx, hx('bfe9ff'), 2)
    ctx.restore()


def bubbles(ctx, x, y, lf, n=7, r=80, seed=2):
    rnd = random.Random(seed)
    for k in range(n):
        ph = (lf * 0.03 + rnd.random()) % 1
        bx = x + rnd.uniform(-r, r) + 10 * math.sin(lf * 0.2 + k)
        by = y - 160 * ph
        rr = rnd.uniform(10, 24) * (1 - 0.4 * ph)
        ellipse(ctx, bx, by, rr, rr); setc(ctx, (0.85, 0.95, 1, 0.75 * (1 - ph))); ctx.fill()
        ellipse(ctx, bx, by, rr, rr); setc(ctx, (0.4, 0.5, 0.7, 0.5 * (1 - ph))); ctx.set_line_width(2); ctx.stroke()


# ------------------------------------------------------------------ people
def stand(ctx, ch, x, k, p, f_=1, g=GND):
    p = dict(p); p['head'] = p.get('head', 0) + 1.5 * math.sin(_F[0] * 0.11 + x * 0.013)
    return draw(ctx, x, g - 186 * k, k, f_, ch, p)


def person(ctx, ch, k, x, lf, seed, eye, mouth, p=None, f_=1, g=GND):
    br = breathe(lf, seed)
    q = dict(eye=blink(eye, lf, seed), mouth=mouth, torso=br['torso'], head=br['head'], lsh=14, lel=-15, rsh=14, rel=-15)
    q.update(p or {})
    return stand(ctx, ch, x, k, P(**q), f_, g)


def kid(ctx, lf, eye='normal', mouth='smile', p=None, x=KIDX, f_=-1, g=GND, boots=('z', 'n'), zopen=0.0):
    """boots: (front-leg boot, back-leg boot) - 'z' zipper boot, 'n' no-zipper boot, None = just a sock."""
    b = person(ctx, KIDC, KK, x, lf, 2, eye, mouth, p, f_, g)
    s = KK * 1.35 * 0.95
    for side, kind in (('l', boots[1]), ('r', boots[0])):
        if kind:
            boot_on(ctx, b, side, s, f_, zipper=(kind == 'z'), zopen=zopen if side == 'r' else 0.0)
    return b


def mom(ctx, lf, eye='glare', mouth='flat', p=None, x=MOMX, f_=1, g=GND):
    return person(ctx, MOM, KM, x, lf, 4, eye, mouth, p, f_, g)


def dad(ctx, lf, eye='happy', mouth='grin', p=None, x=DADX, f_=-1, g=GND):
    return person(ctx, DADC, KD, x, lf, 1, eye, mouth, p, f_, g)


PULL = dict(torso=-22, head=10, rsh=62, rel=-4, lsh=70, lel=-4, lhip=-14, lkn=10, rhip=24, rkn=-20)
LEG_UP = dict(rhip=96, rkn=0)
_SCR = cairo.Context(cairo.ImageSurface(cairo.FORMAT_RGB24, 4, 4))


def reach_x(pose, target_x):
    """x to stand Mom at so her front hand lands on target_x"""
    b = draw(_SCR, 0, GND - 186 * KM, KM, 1, MOM, P(**pose))
    return target_x - b['front'][0] + 10


# ------------------------------------------------------------------ set
def hall(ctx, lf, door=0.0):
    SG.hall(ctx, lf, door, extra=True)
    SD.hooks(ctx, lf, coats=True)


def blurred_hall(ctx, cx, cy, z, lf):
    tmp = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    t = cairo.Context(tmp); cam(t, cx, cy, z, 0, 0, lf); hall(t, lf)
    tmp.flush()
    a = np.ndarray((H, tmp.get_stride() // 4, 4), np.uint8, tmp.get_data())
    a[...] = cv2.GaussianBlur(a, (0, 0), 14); tmp.mark_dirty()
    ctx.set_source_surface(tmp, 0, 0); ctx.paint()


fg_props = SD.fg_props


def stretch_leg(ctx, kn, ft, w=44):
    """the kid's leg stretched like taffy from the knee to the boot"""
    ctx.new_path(); ctx.move_to(*kn); ctx.line_to(*ft)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    setc(ctx, INK); ctx.set_line_width(w + 9); ctx.stroke()
    ctx.move_to(*kn); ctx.line_to(*ft); setc(ctx, KIDC['pants']); ctx.set_line_width(w); ctx.stroke()
    # little stretch lines
    dx, dy = ft[0] - kn[0], ft[1] - kn[1]; L = math.hypot(dx, dy) + 1e-6
    for t in (0.35, 0.55, 0.75):
        cx_, cy_ = kn[0] + dx * t, kn[1] + dy * t
        nx, ny = -dy / L, dx / L
        ctx.move_to(cx_ + nx * w * 0.3, cy_ + ny * w * 0.3); ctx.line_to(cx_ - nx * w * 0.3, cy_ - ny * w * 0.3)
        setc(ctx, (0.15, 0.3, 0.7, 0.6)); ctx.set_line_width(4); ctx.stroke()
    ctx.set_line_cap(cairo.LINE_CAP_BUTT)


def tug_pair(ctx, lf, eye_m='glare', mouth_m='shout', eye_k='shock', mouth_k='o', boots=('n', 'z'), strain=1.0, kx=KIDX,
             gap=420, hop_on=True):
    """Mom leaning back, both hands on the kid's boot; the kid's leg stretches like taffy, kid hopping, arms flailing."""
    hop = abs(math.sin(lf * 0.45)) * 26 * hop_on
    jit = 4 * math.sin(lf * 1.7) * strain
    pose = dict(PULL, torso=-22 - 6 * strain + 3 * math.sin(lf * 1.3))
    mx = kx - gap - jit
    hand = draw(_SCR, mx, GND - 186 * KM, KM, 1, MOM, P(**pose))['front']
    k = kid(ctx, lf, eye_k, mouth_k, dict(LEG_UP, torso=-14 - 4 * strain, head=-8, lsh=150 + 20 * math.sin(lf * 0.5),
                                          lel=-30, rsh=120 + 25 * math.sin(lf * 0.6 + 1), rel=-40, lhip=-4, lkn=6),
            x=kx + jit, g=GND - hop, boots=(None, boots[1]))
    kn = k['rknee']; bt = (hand[0] + 18, hand[1] + 10)
    stretch_leg(ctx, kn, bt)
    a = math.atan2(kn[0] - bt[0], -(kn[1] - bt[1]))
    if boots[0]:
        kboot(ctx, bt[0], bt[1], a, KK * 1.35 * 0.95, -1, zipper=(boots[0] == 'z'))
    m = mom(ctx, lf, eye_m, mouth_m, pose, x=mx)
    return k, m


# ------------------------------------------------------------------ shot 1: hook
HOOKCAM = (900, 1320, 0.94)


def hook_scene(ctx, lf):
    hall(ctx, lf)
    kboot(ctx, KIDX + 260, GND - 8, 1.4, KK * 1.35 * 0.95, -1, zipper=True, zopen=1.0)
    k, m = tug_pair(ctx, lf, boots=('n', None))
    sweat(ctx, m['head'][0] - m['R'] * 1.0, m['head'][1] - m['R'] * 0.3, lf, 0.9)
    twitch(ctx, m['head'][0] + m['R'] * 0.7, m['head'][1] - m['R'] * 0.9, lf, 0.7)
    sweat(ctx, k['head'][0] + k['R'] * 1.0, k['head'][1] - k['R'] * 0.4, lf, 0.7)


def s1(ctx, f, lf=None):
    lf = f if lf is None else lf
    z = HOOKCAM[2] + 0.05 * eio(pop(lf, 0, 60))
    cam_ = (HOOKCAM[0], HOOKCAM[1], z)
    ctx.save(); cam(ctx, *cam_, 0, shake_at(lf, [0], 6, 8), f)
    hook_scene(ctx, lf)
    ctx.restore()
    card(ctx, 'p1', f, -6 if lf == f else f - lf - 6)
    t = 1 if lf == f else pop(lf, 0, 3)
    label2(ctx, "\"COME...", "...OFF...!!\"", WHITE, t, 130, col2=RED, y=1430)
    return cam_


# ------------------------------------------------------------------ shot 2: low-angle Dutch - #1 THE PULL
HN2, SK2, ON2 = 26, 44, 66


def s2(ctx, f):
    c = f - 60   # 0..89
    cam_ = (930, 1300, 1.05 + 0.04 * c / 90)
    ctx.save(); cam(ctx, *cam_, -5, shake_at(c, [SK2], 7, 8), f, sy=H / 2 + 70)
    hall(ctx, c)
    if c < HN2:
        u = spring(c, 2, 7)
        k = kid(ctx, c, 'normal', 'smile', dict(LEG_UP, rhip=lerp(10, 70, u)), boots=('z', 'n'))
        m = mom(ctx, c, 'smug', 'grin', dict(rsh=lerp(14, 150, u), rel=-20, lsh=40, lel=-30), x=MOMX)
        sparkle(ctx, m['head'][0] + m['R'] * 1.2, m['head'][1] - m['R'] * 0.9, 20 + 5 * math.sin(c * 0.6), GOLD)
    elif c < SK2:
        k, m = tug_pair(ctx, c, 'glare', 'teeth', 'shock', 'o', boots=('z', 'n'), strain=0.6)
        sweat(ctx, m['head'][0] - m['R'] * 1.0, m['head'][1] - m['R'] * 0.3, c, 0.8)
    else:
        sl = spring(c, SK2, 8)
        kx = lerp(KIDX, KIDX - 200, sl)
        k, m = tug_pair(ctx, c, 'shock' if c < ON2 else 'glare', 'o' if c < ON2 else 'flat',
                        'shock' if c < ON2 else 'flat', 'o' if c < ON2 else 'flat', boots=('z', 'n'), strain=0.3,
                        kx=kx, gap=kx - (KIDX - 420), hop_on=False)
        if c < SK2 + 14:   # skid lines
            for j in range(3):
                xx = kx + 60 + 50 * j
                ctx.move_to(xx, GND - 20 - 30 * j); ctx.line_to(xx + 140, GND - 20 - 30 * j)
                setc(ctx, (1, 1, 1, 0.8 * (1 - (c - SK2) / 14))); ctx.set_line_width(8); ctx.stroke()
            SD.dust(ctx, kx + 40, GND - 30, (c - SK2) / 14, 1.0)
        if c >= ON2:
            twitch(ctx, m['head'][0] + m['R'] * 0.7, m['head'][1] - m['R'] * 0.9, c, 1.0)
    ctx.restore()
    if c >= ON2 - 2:
        life.react_bubble(ctx, DADC, P(eye='happy', mouth='grin', head=6 * math.sin(c * 0.8)), c, ON2, x=860, y=660, r=110, ring=ORANGE)
    label(ctx, "#1: THE PULL", 540, 340, 100, WHITE, 0.03, pop(c, 0, 4))
    if c < HN2:
        label2(ctx, "\"Boots off?", "EASY.\"", WHITE, pop(c, 3, 6), 120, col2=GOLD, y=1430)
    elif c < SK2:
        label(ctx, "*HNNNNGH!*", 540, 1440, 150, RED, -0.03, pop(c, HN2, HN2 + 3))
    elif c < ON2:
        label(ctx, "*SKRRRRT!*", 540, 1440, 160, CYAN, 0.03, pop(c, SK2, SK2 + 3))
    else:
        label(ctx, "\"...still ON.\"", 540, 1440, 150, WHITE, -0.03, pop(c, ON2, ON2 + 3))
    return cam_


# ------------------------------------------------------------------ shot 3: wide - #2 TUG OF WAR
POP3, SOCK3 = 40, 56


def s3(ctx, f):
    c = f - 150   # 0..84
    cam_ = (950, 1260, 0.86 + 0.03 * c / 85)
    ctx.save(); cam(ctx, *cam_, 0, shake_at(c, [POP3], 9, 9), f)
    hall(ctx, c)
    if c < POP3:
        strain = 0.5 + 0.5 * math.sin(c * 0.9)
        d = dad(ctx, c, 'glare', 'teeth', dict(torso=-16 - 6 * strain, rsh=70, rel=-10, lsh=80, lel=-10, lhip=-12, rhip=14),
                x=KIDX + 190)
        k, m = tug_pair(ctx, c, 'glare', 'teeth', 'shock', 'wavy', boots=('z', 'n'), strain=strain, gap=560 + 60 * strain,
                        hop_on=False)
        for p_ in (m, d):
            sweat(ctx, p_['head'][0] - p_['R'] * 1.0, p_['head'][1] - p_['R'] * 0.3, c, 0.7)
    else:
        fly = spring(c, POP3, 6)
        k = kid(ctx, c, 'shock' if c < SOCK3 else 'flat', 'o' if c < SOCK3 else 'flat',
                dict(rhip=lerp(70, 10, fly), rkn=-6, lsh=-60, lel=-10, rsh=-70, rel=-10), x=KIDX, boots=('z', 'n'))
        d = dad(ctx, c, 'shock', 'o', dict(torso=8, rsh=60, rel=-10, lsh=70, lel=-10), x=KIDX + 210)
        mx = lerp(KIDX - 300, 470, fly)
        m = mom(ctx, c, 'shock' if c < SOCK3 else 'flat', 'o' if c < SOCK3 else 'flat',
                dict(rot=-lerp(0, 40, fly), torso=-20, lhip=80, lkn=-10, rhip=70, rkn=-10, rsh=120, rel=-30, lsh=110, lel=-30),
                x=mx, g=GND - 20)
        h = m['front']
        sock(ctx, h[0] + 20, h[1] - 30, -0.4 + 0.2 * math.sin(c * 0.4), 1.1)
        if c < POP3 + 10:
            SD.dust(ctx, KIDX - 120, GND - 200, (c - POP3) / 10, 1.4)
        if c >= SOCK3:
            twitch(ctx, m['head'][0] + m['R'] * 0.7, m['head'][1] - m['R'] * 0.9, c, 1.0)
    ctx.restore()
    label(ctx, "#2: TUG OF WAR", 540, 340, 96, WHITE, -0.03, pop(c, 0, 4))
    if c < POP3:
        label(ctx, "*HNNNGH!!*", 540, 1440, 150, RED, 0.03, pop(c, 3, 6))
    elif c < SOCK3:
        label(ctx, "*POP!*", 540, 1440, 180, GOLD, -0.03, pop(c, POP3, POP3 + 3))
    else:
        label(ctx, "\"...a SOCK.\"", 540, 1440, 150, WHITE, 0.03, pop(c, SOCK3, SOCK3 + 3))
    return cam_


# ------------------------------------------------------------------ shot 4: macro insert - #3 THE SOAP
SQ4, SQU4, STK4 = 10, 26, 46


def s4(ctx, f):
    c = f - 235   # 0..64
    blurred_hall(ctx, KIDX, 1300, 2.0, c)
    ctx.save(); cam(ctx, 540, 1000, 1.0 + 0.06 * c / 65, 0, shake_at(c, [SQ4, SQU4], 5, 6), f)
    wig = math.sin(c * 1.1) * (0.08 if SQU4 <= c < STK4 else 0.0)
    # the kid's leg coming down into the giant boot
    ctx.save(); ctx.translate(560, 1280); ctx.rotate(wig)
    rect_r(ctx, -95, -900, 190, 700, 60); fl(ctx, KIDC['pants'], 8)
    ctx.restore()
    kboot(ctx, 560 + 40 * wig * 10, 1300, wig, 4.4, -1, zipper=True)
    if c >= SQ4 - 6:   # Mom's hand + soap bottle from the right
        u = spring(c, SQ4 - 6, 7)
        sq = clamp((c - SQ4) / 4) * (1 - clamp((c - SQ4 - 14) / 6))
        bx, by = lerp(1300, 860, u), lerp(700, 640, u)
        ctx.new_path(); ctx.move_to(1300, by - 150); ctx.line_to(bx + 90, by - 90); ctx.line_to(bx + 90, by + 80); ctx.line_to(1300, by + 150)
        ctx.close_path(); fl(ctx, MOM['shirt'], 7)
        soap(ctx, bx, by, -2.3, 1.5, sq)
        ellipse(ctx, bx + 60, by + 10, 70, 60); fl(ctx, MOM['skin'], 6)
        if SQ4 <= c < SQ4 + 22:   # soap drips into the cuff
            for j in range(4):
                t = ((c - SQ4) * 0.09 + j * 0.25) % 1
                ellipse(ctx, lerp(bx - 150, 560, t), lerp(by + 70, 950, t), 18, 24); fl(ctx, PINK, 3)
    if c >= SQU4:
        bubbles(ctx, 560, 940, c, 9, 140)
    ctx.restore()
    label(ctx, "#3: THE SOAP", 540, 340, 100, WHITE, 0.03, pop(c, 0, 4))
    if SQ4 <= c < SQU4:
        label(ctx, "*SQUIRT!*", 540, 1440, 160, PINK, -0.03, pop(c, SQ4, SQ4 + 3))
    elif SQU4 <= c < STK4:
        label(ctx, "*squish... squish...*", 540, 1440, 104, WHITE, 0.03, pop(c, SQU4, SQU4 + 3))
    elif c >= STK4:
        label(ctx, "\"...STILL STUCK.\"", 540, 1440, 140, RED, -0.03, pop(c, STK4, STK4 + 3))
    if c >= STK4:
        life.react_bubble(ctx, KIDC, P(eye='flat', mouth='flat', head=4 * math.sin(c * 0.5)), c, STK4 + 2, x=860, y=660, r=105, ring=GREEN)
    return cam_ if False else (540, 1000, 1.0)


# ------------------------------------------------------------------ shot 5: close-up - Mom loses it
def s5(ctx, f):
    c = f - 300   # 0..64
    blurred_hall(ctx, MOMX, 1150, 1.9, c)
    sh = shake_at(c, [6], 10, 14)
    ctx.save(); ctx.translate(sh * math.sin(c * 2.3), sh * math.sin(c * 3.1))
    p = P(eye=blink('glare', c, 4), mouth='shout', head=-6 + 4 * math.sin(c * 0.9), torso=0)
    face(ctx, MOM, p, 540, 1050, 205)
    ctx.restore()
    twitch(ctx, 540 + 130, 1050 - 150, c, 1.4)
    sweat(ctx, 540 - 230, 1050 - 60, c, 1.3)
    label2(ctx, "WHY WON'T...", "IT COME OFF?!", WHITE, pop(c, 4, 7), 118, col2=RED, y=1440)
    return (540, 1000, 1.0)


# ------------------------------------------------------------------ shot 6: wide - the kid's ONE move
SIGH6, BEND6, ZIP6, PLOP6, LINE6 = 4, 20, 34, 52, 64


def s6(ctx, f):
    c = f - 365   # 0..104
    cam_ = (1000, 1300, 0.92 + 0.04 * eio(c / 105))
    ctx.save(); cam(ctx, *cam_, 0, shake_at(c, [PLOP6], 4, 6), f)
    hall(ctx, c)
    m = SG.mom_kneel(ctx, c, 'flat' if c < PLOP6 else 'shock', 'wavy' if c < PLOP6 else 'o', x=MOMX,
                     lean=0.3, p=dict(rsh=20, rel=-30, lsh=20, lel=-30))
    sweat(ctx, m['head'][0] - m['R'] * 1.0, m['head'][1] - m['R'] * 0.3, c, 0.8)
    bend = spring(c, BEND6, 7) * (1 - spring(c, PLOP6 + 4, 7))
    zo = clamp((c - ZIP6) / 10)
    off = c >= PLOP6
    k = kid(ctx, c, 'closed' if c < BEND6 else ('normal' if c < LINE6 else 'smug'), 'wavy' if c < BEND6 else ('flat' if c < LINE6 else 'grin'),
            dict(torso=lerp(0, 38, bend), head=lerp(0, 14, bend), rsh=lerp(14, 150, bend), rel=lerp(-15, 20, bend),
                 lsh=14, lel=-15, rhip=lerp(-6, 30, bend), rkn=lerp(-4, -50, bend)),
            boots=(None if off else 'z', 'n'), zopen=zo)
    if off:   # the boot drops to the floor
        dr = spring(c, PLOP6, 6)
        kboot(ctx, KIDX - 150, lerp(GND - 120, GND - 8, dr), lerp(0.4, 1.4, dr), KK * 1.35 * 0.95, -1, zipper=True, zopen=1.0)
    if c >= LINE6:
        sparkle(ctx, k['head'][0] - k['R'] * 1.2, k['head'][1] - k['R'] * 0.9, 20 + 5 * math.sin(c * 0.6), GOLD)
    ctx.restore()
    if c < BEND6:
        label(ctx, "*sigh.*", 540, 1440, 140, WHITE, 0.03, pop(c, SIGH6, SIGH6 + 3))
    elif c < PLOP6:
        if c >= ZIP6:
            label(ctx, "*ZIIIIIP!*", 540, 1440, 160, GOLD, -0.03, pop(c, ZIP6, ZIP6 + 3))
    elif c < LINE6:
        label(ctx, "*plop.*", 540, 1440, 150, CYAN, 0.03, pop(c, PLOP6, PLOP6 + 3))
    else:
        label2(ctx, "\"It has a", "ZIPPER, Mom.\"", WHITE, pop(c, LINE6, LINE6 + 3), 120, col2=GOLD, y=1430)
    return cam_


# ------------------------------------------------------------------ shot 7: medium - twist
OTHER7, LIFT7, TW7, GRAB7 = 6, 40, 62, 112


def s7(ctx, f):
    c = f - 470   # 0..144
    cam_ = (930, 1330, 1.0 + 0.05 * eio(c / 145))
    ctx.save(); cam(ctx, *cam_, 0, shake_at(c, [LIFT7, GRAB7], 5, 7), f)
    hall(ctx, c)
    kboot(ctx, KIDX - 170, GND - 8, 1.4, KK * 1.35 * 0.95, -1, zipper=True, zopen=1.0)
    if c < LIFT7:
        m = mom(ctx, c, 'happy' if c < OTHER7 + 14 else 'normal', 'grin' if c < OTHER7 + 14 else 'smile',
                dict(rsh=40, rel=-60, lsh=20, lel=-20), x=MOMX + 40)
        k = kid(ctx, c, 'normal', 'flat', boots=(None, 'n'))
    elif c < GRAB7:
        u = spring(c, LIFT7, 7)
        k = kid(ctx, c, 'flat', 'flat', dict(lhip=lerp(6, 74, u), lkn=-8, rhip=-6, lsh=lerp(14, 100, u), lel=-60,
                                             rsh=lerp(14, 110, u), rel=-60, torso=-8 * u), boots=(None, 'n'))
        m = mom(ctx, c, 'shock' if c < TW7 + 20 else 'glare', 'o' if c < TW7 + 20 else 'flat',
                dict(rsh=30, rel=-20, lsh=20, lel=-20, torso=4), x=MOMX + 40)
        if c >= LIFT7 + 6:   # 'NO ZIPPER' tag pointing at the boot
            ft = k['lfoot']
            t = pop(c, LIFT7 + 6, LIFT7 + 10)
            if t > 0:
                ctx.save(); ctx.translate(ft[0] + 10, ft[1] - 50); ctx.scale(t, t)
                ctx.move_to(-45, -45); ctx.line_to(45, 45); ctx.move_to(45, -45); ctx.line_to(-45, 45)
                setc(ctx, WHITE); ctx.set_line_width(26); ctx.stroke()
                ctx.move_to(-45, -45); ctx.line_to(45, 45); ctx.move_to(45, -45); ctx.line_to(-45, 45)
                setc(ctx, RED); ctx.set_line_width(16); ctx.stroke()
                ctx.restore()
        if c >= TW7 + 20:
            twitch(ctx, m['head'][0] + m['R'] * 0.7, m['head'][1] - m['R'] * 0.9, c, 1.0)
            sweat(ctx, m['head'][0] - m['R'] * 1.0, m['head'][1] - m['R'] * 0.3, c, 0.8)
    else:
        k, m = tug_pair(ctx, c, 'glare', 'teeth', 'shock', 'o', boots=('n', None), strain=0.8)
    ctx.restore()
    if c >= TW7:
        life.react_bubble(ctx, DADC, P(eye='happy', mouth='grin', head=6 * math.sin(c * 0.8)), c, TW7 + 4, x=180, y=650, r=100, ring=ORANGE)
    if c < LIFT7:
        label2(ctx, "\"...and the", "OTHER one?\"", WHITE, pop(c, OTHER7, OTHER7 + 3), 118, col2=PINK, y=1430)
    elif c < TW7:
        label(ctx, "\"...no zipper.\"", 540, 1440, 140, WHITE, 0.03, pop(c, LIFT7 + 4, LIFT7 + 7))
    elif c < GRAB7:
        card(ctx, 'p2', f, 470 + TW7)
    else:
        label(ctx, "*HNNNNGH!!*", 540, 1440, 150, RED, -0.03, pop(c, GRAB7, GRAB7 + 3))
    return cam_


def s_loop(ctx, f):
    return s1(ctx, f, f - 615 + 2)


SHOTS = [(0, s1), (60, s2), (150, s3), (235, s4), (300, s5), (365, s6), (470, s7), (615, s_loop)]
CUTS = [60, 150, 235, 300, 365, 470, 615]
FG = (s1, s3, s6, s_loop)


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
