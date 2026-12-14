"""'FAKE SLEEPING TO GET CARRIED' (fake_sleep). Original, general-audience comedy short, 24 s, HYBRID look
(sketch characters with SON / DAD / MOM on their shirts) in the 3D living room (set3d.living, evening dim)
with the NEW 3D couch (set3d.couch: blue sofa, back cushions, armrests, pink pillow, yellow knitted blanket).
Shape (14-day winners: parent-does-it-too / 'Santa WATCHING -> works on Dad too' 1223, 'Mom said NO -> ask Dad' 1336;
06:00 UTC slot top: Brussels sprouts 2709): kid fakes sleep 3x against escalating tests -> parent gives in ->
twist: the other parent does the exact same thing.
Hook:   medium: the kid sprawled on the couch, one eye PEEKING, fake 'Zzz', Dad glaring over him, arms folded
        + caption 'FAKE SLEEPING TO GET CARRIED:' + '*SNOOORE...*' '(TOTALLY ASLEEP)'
Beat 1: wide: #1 MOVIE'S OVER Dad '"Movie's over. BED."' -> *THUNK!* the kid flops -> '*SNORE...*' (Mom laughs)
Beat 2: low-angle Dutch: #2 THE NOODLE TEST Dad lifts his arm -> *FLOP.* -> '"...TOTALLY asleep."' (Mom bubble)
Insert: macro: #3 THE ICE CREAM TEST giant sleeping face on the pillow, a cone waved in '"psst... ICE CREAM?"'
        -> *PING!* one eye pops open -> snaps shut '"...*snore.*"' (Dad bubble)
Close-up: Dad '"I KNOW... YOU'RE AWAKE!!"' (shout) (kid bubble peeking)
Twist:  medium: Dad *sigh.* scoops him up, carries him off, kid peeks '"WORKS EVERY TIME."' -> Mom *yawn* flops
        onto the couch *THUNK!* one eye peeking '*SNOOORE...*' -> Dad '"...SERIOUSLY?!"'
        PLOT TWIST: MOM DOES IT TOO. -> hook loop."""
from eng3 import *
import sys, subprocess
import numpy as np, cv2
import doodle
from doodle import INK, fl, ink
from scenes6 import pop, sparkle, shake_at
from scenes32 import label, rect_r, face, eye_pos
from scenes48 import label2
from scenes58 import sweat, twitch
import scenes167 as DB
import scenes170 as TL
import scenes13
from scenes13 import card as _card13
import life, soft3d, sketch, set3d
import hybrid3d as HY
HY.SAT = 1.0
from life import blink, spring
from set3d import mix

_F = DB._F
eio = DB.eio
shadows = DB.shadows

RED = hx('ff3b5c'); PINK = hx('ff5fa8'); ORANGE = hx('ff8a1f'); PURPLE = hx('8a3cff'); GREEN = hx('22b45a')
GOLD = hx('ffc93c'); WHITE = (1, 1, 1); CYAN = hx('7fe3ff'); BLUE = hx('6fa8ff')
KIDC = DB.KIDC
MOM = DB.MOM
DADC = DB.DADC
N = 720
GND = DB.GND
SEAT = 1445                  # couch seat top (world y)
CX0, CW = 640, 720           # couch x, width
LIEX, LIEY = 1010, SEAT - 52  # hip of the kid lying on the couch
DADX = 1320

CAPS = {'p1': [[("FAKE SLEEPING", OUT)], [("TO GET CARRIED:", GOLD)]],
        'p2': [[("PLOT TWIST:", RED)], [("MOM DOES", OUT)], [("IT TOO.", PINK)]]}
scenes13.CAPS = CAPS
card = _card13


# ------------------------------------------------------------------ helpers
def one_lid(ctx, ch, hx_, hy, R, f_=1, idx=1, droop=1.0):
    """close ONE eye (idx 0/1) of a head drawn with 'normal'/'shock' eyes -> a sneaky peek"""
    if droop <= 0:
        return
    ex, ey, rx = eye_pos(hx_, hy, R, f_)[idx]
    ry = 0.19 * R
    ctx.save(); ellipse(ctx, ex, ey, rx * 1.25, ry * 1.25); ctx.clip()
    yl = ey - ry * 1.3 + 2.6 * ry * min(1, droop)
    ctx.rectangle(ex - rx * 1.5, ey - ry * 1.6, rx * 3, yl - (ey - ry * 1.6)); setc(ctx, ch['skin']); ctx.fill()
    ctx.restore()
    ctx.new_path(); ctx.move_to(ex - rx * 0.9, yl - 2); ctx.curve_to(ex - rx * 0.3, yl + ry * 0.4, ex + rx * 0.3, yl + ry * 0.4, ex + rx * 0.9, yl - 2)
    ink(ctx, R * 0.05); ctx.stroke()


def to_world(x, y, ang, lx, ly):
    ca, sa = math.cos(ang), math.sin(ang)
    return x + lx * ca - ly * sa, y + lx * sa + ly * ca


def lying(ctx, ch, k, seed, lf, eye, mouth, p=None, x=LIEX, y=LIEY, tilt=-0.1, peek=0.0, f_=1):
    """a character lying on its back, head to the LEFT (rotated standing figure, hip at x, y)"""
    ang = -math.pi / 2 + tilt
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang)
    br = life.breathe(lf, seed)
    q = dict(eye=eye, mouth=mouth, torso=br['torso'] * 0.5, head=br['head'] * 0.5, lsh=10, lel=-10, rsh=10, rel=-10, lhip=4, rhip=-4)
    q.update(p or {})
    b = DB.stand(ctx, ch, 0, k, P(**q), f_, g=186 * k)
    if peek > 0:
        one_lid(ctx, ch, b['head'][0], b['head'][1], b['R'], f_, 0, peek)
    ctx.restore()
    out = dict(b)
    out['head'] = to_world(x, y, ang, *b['head'])
    out['front'] = to_world(x, y, ang, *b['front'])
    out['back'] = to_world(x, y, ang, *b['back'])
    return out


def kid_lie(ctx, lf, eye='closed', mouth='flat', p=None, peek=0.0, **kw):
    return lying(ctx, KIDC, DB.KK, 2, lf, eye, mouth, p, peek=peek, **kw)


def zzz(ctx, x, y, lf, a=1.0, s=1.0, n=3):
    """floating Z's drifting up-right from (x, y)"""
    if a <= 0:
        return
    ctx.select_font_face(TITLE_FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    for j in range(n):
        u = ((lf * 0.018) + j / n) % 1.0
        sz = (34 + 40 * u) * s
        px = x + (40 + 90 * u) * s + 10 * math.sin(lf * 0.2 + j)
        py = y - (30 + 200 * u) * s
        al = a * min(1, u * 5) * (1 - u) * 1.6
        ctx.save(); ctx.translate(px, py); ctx.rotate(-0.25 + 0.1 * math.sin(lf * 0.15 + j))
        ctx.set_font_size(sz); ctx.move_to(-sz * 0.3, sz * 0.35); ctx.text_path("Z")
        ctx.set_source_rgba(*INK, min(1, al)); ctx.set_line_width(7 * s); ctx.stroke_preserve()
        ctx.set_source_rgba(*BLUE, min(1, al)); ctx.fill()
        ctx.restore()


def folded(lf):
    return dict(lsh=-38, lel=-128, rsh=-38, rel=-128)


def dad(ctx, lf, eye='glare', mouth='flat', p=None, x=DADX, f_=-1):
    return DB.person(ctx, DADC, DB.KD, x, lf, 7, eye, mouth, p, f_)


def mom(ctx, lf, eye='smug', mouth='flat', p=None, x=600, f_=1, mug=True):
    return TL.mom(ctx, lf, eye, mouth, p, x=x, f_=f_, mug=mug)


def room(lf, dim=0.16):
    def fn(c):
        set3d.living(c, lf, cat=True, star=True)
        set3d.couch(c, lf, x=CX0, w=CW, seat=SEAT)
        if dim > 0:
            c.save(); c.identity_matrix(); c.rectangle(0, 0, W, H); c.set_source_rgba(0.1, 0.04, 0.24, dim); c.fill(); c.restore()
    return fn


hybrid = TL.hybrid


def popcorn(ctx, x, y, s=1.0, a=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    for k in range(7):
        sphere(ctx, -34 + 11 * k, -50 - 8 * math.sin(k * 1.7), 15, hx('fff4c8'))
    poly(ctx, [(-44, -44), (44, -44), (34, 40), (-34, 40)]); fl(ctx, WHITE, 4)
    for k in range(3):
        poly(ctx, [(-30 + 24 * k, -44), (-18 + 24 * k, -44), (-14 + 22 * k, 40), (-24 + 22 * k, 40)]); setc(ctx, RED); ctx.fill()
    ctx.restore()


def sphere(ctx, x, y, r, col):
    ellipse(ctx, x, y, r, r); fl(ctx, col, 3)


# ------------------------------------------------------------------ shot 1: hook (also the loop)
HOOKCAM = (1030, 1330, 1.08)


def s1(f, lf=None):
    lf = f if lf is None else lf

    def chars(ctx):
        shadows(ctx, [(DADX, 140)])
        k = kid_lie(ctx, lf, 'normal', 'smile' if (lf // 20) % 2 else 'flat', dict(rsh=20, rel=-30), peek=1.0)
        d = dad(ctx, lf, 'glare', 'flat', dict(folded(lf), head=8 + 3 * math.sin(lf * 0.3), torso=-6))
        twitch(ctx, d['head'][0] - d['R'] * 1.15, d['head'][1] - d['R'] * 1.1, lf, 1.0)
        zzz(ctx, k['head'][0] + 20, k['head'][1] - 90, lf + 30)

    s = hybrid(f, (HOOKCAM[0], HOOKCAM[1], HOOKCAM[2] + 0.03 * eio(lf / 90)), room(lf), chars)
    ctx = cairo.Context(s)
    card(ctx, 'p1', f, -6 if lf == f else f - lf - 6)
    t = 1 if lf == f else pop(lf, 0, 5)
    label2(ctx, "*SNOOORE...*", "(TOTALLY ASLEEP)", WHITE, t, 130, col2=GOLD, y=1440)
    return s


# ------------------------------------------------------------------ shot 2: wide - #1 movie's over
BED2, FLOP2, SNORE2, MOMLAUGH2 = 12, 46, 66, 92


def s2(f):
    c = f - 90   # 0..149
    fl_ = spring(c, FLOP2, 10) if c >= FLOP2 else 0

    def chars(ctx):
        shadows(ctx, [(DADX + 40, 140), (600, 110)])
        mom(ctx, c, 'happy' if c >= MOMLAUGH2 else blink('smug', c, 4), 'grin' if c >= MOMLAUGH2 else 'flat',
            dict(head=6 + (6 * math.sin(c * 0.9) if c >= MOMLAUGH2 else 0), rel=-120 - (25 if 20 <= c < 36 else 0)))
        if c < FLOP2:
            # sitting up, munching popcorn, wide awake
            k = lying(ctx, KIDC, DB.KK, 2, c, 'happy' if c < BED2 else 'shock', 'grin' if c < BED2 else 'open',
                      dict(rsh=70, rel=-90, lhip=80, rhip=70), x=1000, y=SEAT - 160, tilt=math.pi / 2 - 0.05)
            with HY.prop3d():
                popcorn(ctx, k['front'][0], k['front'][1] + 20, 0.9, 0.1)
        else:
            # *THUNK* flop backwards onto the couch
            tl = lerp(math.pi / 2 - 0.05, -0.1, fl_)
            k = lying(ctx, KIDC, DB.KK, 2, c, 'closed', 'flat' if c < SNORE2 else 'open', dict(rsh=10 + 60 * (1 - fl_), rel=-20),
                      x=lerp(1000, LIEX, fl_), y=lerp(SEAT - 160, LIEY, fl_), tilt=tl)
            with HY.prop3d():
                popcorn(ctx, 1250, SEAT - 30, 0.8, 1.2)
            if c >= SNORE2:
                zzz(ctx, k['head'][0] + 20, k['head'][1] - 90, c)
        u = spring(c, BED2, 10) if c >= BED2 else 0
        dad(ctx, c, 'normal' if c < BED2 else 'glare', 'smile' if c < BED2 else ('shout' if c < FLOP2 else 'flat'),
            dict(rsh=lerp(14, 120, u) if c < FLOP2 + 10 else 14, rel=-20, head=-4, lsh=14, lel=-15), x=DADX + 40)

    s = hybrid(f, (1000, 1300, 0.92 + 0.04 * eio(c / 150)), room(c), chars, shake=shake_at(c, [FLOP2], 6, 7))
    ctx = cairo.Context(s)
    if c >= MOMLAUGH2:
        life.react_bubble(ctx, MOM, P(eye='happy', mouth='grin', head=6), c, MOMLAUGH2, x=220, y=640, r=95, ring=PURPLE)
    label(ctx, "#1: MOVIE'S OVER", 540, 330, 96, WHITE, 0.02, pop(c, 0, 6))
    if BED2 <= c < FLOP2:
        label2(ctx, "\"Movie's over.", "BED.\"", WHITE, pop(c, BED2, BED2 + 5), 125, col2=GOLD, y=1440)
    elif FLOP2 <= c < SNORE2:
        label(ctx, "*THUNK!*", 540, 1450, 150, ORANGE, 0.03, pop(c, FLOP2, FLOP2 + 4))
    elif c >= SNORE2:
        label(ctx, "*SNORE...*", 540, 1450, 140, CYAN, -0.02, pop(c, SNORE2, SNORE2 + 5))
    return s


# ------------------------------------------------------------------ shot 3: low-angle Dutch - #2 the noodle test
LIFT3, DROP3, FLOP3, TOT3, MOM3 = 10, 56, 60, 86, 96


def s3(f):
    c = f - 240   # 0..134
    up = spring(c, LIFT3, 11) if c >= LIFT3 else 0
    if c >= DROP3:
        up = 1 - clamp((c - DROP3) / 5) ** 2
    bounce = (12 * math.exp(-(c - DROP3 - 5) * 0.25) * math.sin((c - DROP3 - 5) * 1.3)) if c >= DROP3 + 5 else 0

    def chars(ctx):
        shadows(ctx, [(1340, 140)])
        k = kid_lie(ctx, c, 'closed', 'wavy' if c >= FLOP3 else 'flat', dict(rsh=lerp(10, 95, up) + bounce, rel=lerp(-10, 0, up)))
        hx_, hy = k['head']
        # Dad leans in, pinching the wrist up, then lets go
        reach = up if c < DROP3 else 0
        d = dad(ctx, c, 'normal' if c < DROP3 else 'glare', 'flat', dict(rsh=lerp(20, 75, reach), rel=lerp(-20, -10, reach), torso=lerp(0, 14, reach),
                                                                          lsh=14, lel=-15, head=10), x=1340)
        if c < DROP3 and up > 0.05:
            # the kid's hand (world) - pinched by Dad's fingers
            fx, fy = k['front']
            ellipse(ctx, fx + 6, fy - 26, 22, 16); fl(ctx, DADC['skin'], 4)
            ctx.new_path(); ctx.move_to(fx + 14, fy - 24); ctx.curve_to(fx + 120, fy + 10, d['front'][0] - 40, d['front'][1] - 10, d['front'][0], d['front'][1])
            setc(ctx, DADC['shirt']); ctx.set_line_width(30); ctx.stroke()
        if c >= TOT3:
            zzz(ctx, hx_ + 20, hy - 90, c)

    s = hybrid(f, (1100, 1360, 1.1 + 0.04 * c / 135), room(c), chars, rot=-4, sy=H / 2 + 60, shake=shake_at(c, [FLOP3], 4, 5))
    ctx = cairo.Context(s)
    if c >= MOM3:
        life.react_bubble(ctx, MOM, P(eye='happy', mouth='grin', head=-6), c, MOM3, x=230, y=640, r=95, ring=PURPLE)
    label(ctx, "#2: THE NOODLE TEST", 540, 330, 90, WHITE, -0.02, pop(c, 0, 6))
    if LIFT3 <= c < FLOP3:
        label2(ctx, "\"Walk up...", "...to BED.\"", WHITE, pop(c, LIFT3 + 4, LIFT3 + 9), 120, col2=GOLD, y=1450)
    elif FLOP3 <= c < TOT3:
        label(ctx, "*FLOP.*", 540, 1460, 150, ORANGE, 0.03, pop(c, FLOP3, FLOP3 + 4))
    elif c >= TOT3:
        label(ctx, "\"...TOTALLY asleep.\"", 540, 1460, 115, PINK, -0.02, pop(c, TOT3, TOT3 + 5))
    return s


# ------------------------------------------------------------------ shot 4: macro insert - the ice cream test
CONE4, PING4, SHUT4, DADB4 = 4, 42, 62, 66


def cone(ctx, x, y, s=1.0, a=0.0, lf=0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    poly(ctx, [(-70, -10), (70, -10), (0, 230)]); fl(ctx, hx('e8a85a'), 5)
    for k in range(-3, 4):
        ctx.move_to(-70 + 20 * (k + 3), -10); ctx.line_to(k * 6, 200)
    ctx.set_source_rgba(0.6, 0.35, 0.1, 0.6); ctx.set_line_width(3); ctx.stroke()
    for (dx, dy, r, col) in ((-34, -40, 56, hx('ffb3d1')), (34, -44, 54, hx('fff1c8')), (0, -100, 60, hx('8a5a3a'))):
        ellipse(ctx, dx, dy, r, r * 0.9); fl(ctx, col, 5)
    ellipse(ctx, 6, -168, 20, 20); fl(ctx, RED, 4)
    for k in range(5):
        ctx.save(); ctx.translate(-40 + 20 * k, -110 + 12 * math.sin(k * 2)); ctx.rotate(k)
        ctx.rectangle(-8, -3, 16, 6); setc(ctx, (hx('22d36a'), GOLD, CYAN, PINK, WHITE)[k]); ctx.fill(); ctx.restore()
    ctx.restore()


def s4(f):
    c = f - 375   # 0..89
    s = hybrid(f, (900, 1360, 2.0), room(c), lambda ctx: None, fg=False, blur_bg=13)
    ctx = cairo.Context(s)
    old = (soft3d.ON[0], sketch.ON[0]); soft3d.ON[0], sketch.ON[0] = False, True
    # pillow
    with HY.prop3d():
        rect_r(ctx, 60, 1080, 760, 520, 150); fl(ctx, hx('ffe8f2'), 6)
        for k in range(4):
            ctx.move_to(120, 1180 + 100 * k); ctx.curve_to(300, 1160 + 100 * k, 560, 1210 + 100 * k, 780, 1180 + 100 * k)
        ctx.set_source_rgba(1, 0.6, 0.75, 0.5); ctx.set_line_width(4); ctx.stroke()
    open_ = 1.0 if PING4 <= c < SHUT4 else 0.0
    rot = -0.35
    cx, cy, Rt = 470, 1020, 270
    face(ctx, KIDC, P(eye='shock' if open_ else 'closed', mouth='open' if open_ else 'flat', head=0), cx, cy, Rt, rot)
    if open_:
        # only ONE eye pops open (the far one stays shut)
        ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot); ctx.translate(-cx, -cy)
        one_lid(ctx, KIDC, cx, cy, Rt, 1, 0, 1.0)
        ctx.restore()
        # drool
        ellipse(ctx, cx + 120, cy + 230 + 6 * (c - PING4) ** 0.5, 14, 22); setc(ctx, (0.75, 0.9, 1.0, 0.9)); ctx.fill()
        for j in range(3):
            sparkle(ctx, cx + 170 + 70 * math.cos(c * 0.4 + j * 2), cy - 120 + 60 * math.sin(c * 0.4 + j * 2), 16, GOLD)
    else:
        zzz(ctx, cx + 160, cy - 200, c, 1.0, 1.6)
    # tucked in: yellow knitted blanket over the body
    with HY.prop3d():
        ctx.new_path(); ctx.move_to(-40, 1290); ctx.curve_to(300, 1230, 700, 1300, 1120, 1250); ctx.line_to(1120, H); ctx.line_to(-40, H); ctx.close_path()
        fl(ctx, hx('ffc93c'), 6)
        for k in range(6):
            ctx.move_to(-40, 1340 + 90 * k); ctx.curve_to(300, 1290 + 90 * k, 700, 1360 + 90 * k, 1120, 1310 + 90 * k)
        ctx.set_source_rgba(1, 1, 1, 0.45); ctx.set_line_width(7); ctx.stroke()
    # Dad's hand waving the cone from the right
    inn = spring(c, CONE4, 10) if c >= CONE4 else 0
    wave_ = 40 * math.sin(c * 0.35)
    hx_, hy = lerp(1250, 800, inn) + wave_, 1180 + 0.3 * wave_
    with HY.prop3d():
        cone(ctx, hx_ + 10, hy - 150, 1.05, 0.15 + 0.04 * math.sin(c * 0.35), c)
    ctx.new_path(); ctx.move_to(hx_ + 40, hy + 20); ctx.line_to(hx_ + 520, hy + 420); ctx.line_to(hx_ + 700, hy + 200); ctx.line_to(hx_ + 160, hy - 70); ctx.close_path()
    fl(ctx, DADC['shirt'], 6)
    ellipse(ctx, hx_ + 20, hy, 80, 70); fl(ctx, DADC['skin'], 6)
    soft3d.ON[0], sketch.ON[0] = old
    if c >= DADB4:
        life.react_bubble(ctx, DADC, P(eye='glare', mouth='flat', head=6), c, DADB4, x=860, y=620, r=100, ring=ORANGE)
    label(ctx, "#3: THE ICE CREAM TEST", 540, 330, 86, WHITE, 0.02, pop(c, 0, 6))
    if CONE4 + 6 <= c < PING4:
        label2(ctx, "\"psst...", "ICE CREAM?\"", WHITE, pop(c, CONE4 + 6, CONE4 + 11), 120, col2=PINK, y=1470)
    elif PING4 <= c < SHUT4:
        label(ctx, "*PING!*", 540, 1480, 150, GOLD, 0.03, pop(c, PING4, PING4 + 4))
    elif c >= SHUT4:
        label(ctx, "\"...*snore.*\"", 540, 1480, 130, CYAN, -0.02, pop(c, SHUT4, SHUT4 + 5))
    return s


# ------------------------------------------------------------------ shot 5: close-up - Dad
SHOUT5, KIDB5 = 8, 34


def s5(f):
    c = f - 465   # 0..74
    s = hybrid(f, (DADX - 60, 1150, 1.9), room(c), lambda ctx: None, fg=False, blur_bg=14)
    ctx = cairo.Context(s)
    old = (soft3d.ON[0], sketch.ON[0]); soft3d.ON[0], sketch.ON[0] = False, True
    cx, cy, Rt = 540 + 3 * math.sin(c * 0.3), 1000, 200
    u = spring(c, SHOUT5, 10) if c >= SHOUT5 else 0
    with HY.prop3d():
        ctx.new_path(); ctx.move_to(cx - 230, H); ctx.curve_to(cx - 240, 1350, cx - 160, 1180, cx, 1170); ctx.curve_to(cx + 160, 1180, cx + 240, 1350, cx + 230, H)
        ctx.close_path(); setc(ctx, DADC['shirt']); ctx.fill()
    face(ctx, DADC, P(eye='glare', mouth='shout' if c >= SHOUT5 else 'flat', head=-6 * u + 3 * math.sin(c * 0.25)), cx, cy - 10 * u, Rt * (1 + 0.04 * u))
    twitch(ctx, cx + Rt * 1.1, cy - Rt * 1.05, c, 1.6)
    soft3d.ON[0], sketch.ON[0] = old
    if c >= KIDB5:
        life.react_bubble(ctx, KIDC, P(eye='closed', mouth='flat', head=8), c, KIDB5, x=860, y=620, r=100, ring=GREEN)
        zzz(ctx, 900, 560, c, 1.0, 0.8)
    if c >= SHOUT5:
        label2(ctx, "\"I KNOW...", "YOU'RE AWAKE!!\"", WHITE, pop(c, SHOUT5, SHOUT5 + 5), 125, col2=RED, y=1480)
    return s


# ------------------------------------------------------------------ shot 6: medium - twist
SIGH6, SCOOP6, WALK6, WORKS6, MOMFLOP6, MSNORE6, BACK6, SER6, TW6 = 4, 14, 34, 26, 72, 84, 84, 100, 104


def s6(f):
    c = f - 540   # 0..134
    sc = clamp((c - SCOOP6) / 12) if c >= SCOOP6 else 0
    sc = sc * sc * (3 - 2 * sc)

    def chars(ctx):
        # Mom: standing by the left armrest sipping, then yawns and flops onto the couch
        if c < MOMFLOP6 - 10 or c < 0:
            shadows(ctx, [(600, 110)])
            mom(ctx, c, 'happy' if WORKS6 <= c < MOMFLOP6 - 16 else blink('smug', c, 4), 'grin' if WORKS6 <= c < MOMFLOP6 - 16 else 'flat',
                dict(head=6, rel=-120 - (25 if 6 <= c < 20 else 0)))
        elif c < MOMFLOP6:
            shadows(ctx, [(600, 110)])
            mom(ctx, c, 'closed', 'open', dict(head=-10, rsh=150, rel=30, lsh=150, lel=30), mug=False)   # *yaaawn* stretch
        else:
            fm = spring(c, MOMFLOP6, 8)
            b = lying(ctx, MOM, DB.KM, 4, c, 'normal' if c >= MSNORE6 else 'closed', 'flat' if c < MSNORE6 else ('smile' if (c // 16) % 2 else 'flat'),
                      dict(rsh=20, rel=-30), x=lerp(660, 1030, fm), y=lerp(GND - 200, SEAT - 56, fm), tilt=lerp(math.pi / 2 - 0.2, -0.1, fm),
                      peek=1.0 if c >= MSNORE6 else 0.0)
            if c >= MSNORE6:
                zzz(ctx, b['head'][0] + 20, b['head'][1] - 100, c)
        # Dad carries the kid off to the right, then comes back
        if c < BACK6:
            dx = DADX if c < WALK6 else DADX + 11 * (c - WALK6)
            walking = c >= WALK6
            shadows(ctx, [(dx, 140)])
            pose = dict(rsh=lerp(14, 70, sc), rel=lerp(-15, -90, sc), lsh=lerp(14, 70, sc), lel=lerp(-15, -90, sc), head=-6 + 8 * sc)
            if walking:
                pose.update({kk: v for kk, v in DB.run_pose(c, 0.45, 4).items() if kk in ('lhip', 'rhip', 'lkn', 'rkn', 'torso')})
            d = dad(ctx, c, 'closed' if c < SCOOP6 else 'flat', 'wavy' if c < SCOOP6 else 'flat', pose, x=dx, f_=-1 if c < WALK6 else 1)
            # kid: on the couch -> in Dad's arms (horizontal, head toward the right)
            kx = lerp(LIEX, dx + 20, sc); ky = lerp(LIEY, d['head'][1] + d['R'] * 1.35, sc)
            peeking = c >= WORKS6
            kid_lie(ctx, c, 'normal' if peeking else 'closed', 'grin' if peeking else 'flat', dict(rsh=10, rel=-10),
                    peek=1.0 if peeking else 0.0, x=kx, y=ky, tilt=lerp(-0.1, -0.05, sc))
        if c >= BACK6:
            u = spring(c, BACK6, 10)
            dx = lerp(1800, DADX - 20, u)
            shadows(ctx, [(dx, 140)])
            d = dad(ctx, c, 'shock', 'open', dict(rsh=lerp(14, 120, spring(c, SER6, 8)) if c >= SER6 else 14, rel=-10, head=6), x=dx)
            if c >= SER6:
                twitch(ctx, d['head'][0] - d['R'] * 1.15, d['head'][1] - d['R'] * 1.1, c, 1.0)

    s = hybrid(f, (985, 1310, 0.98 + 0.04 * eio(c / 135)), room(c), chars, shake=shake_at(c, [MOMFLOP6], 5, 6))
    ctx = cairo.Context(s)
    if SIGH6 <= c < WORKS6:
        label(ctx, "*sigh...*", 540, 1450, 130, WHITE, -0.02, pop(c, SIGH6, SIGH6 + 5))
    elif WORKS6 <= c < MOMFLOP6:
        label2(ctx, "\"WORKS", "EVERY TIME.\"", WHITE, pop(c, WORKS6, WORKS6 + 5), 120, col2=GREEN, y=1440)
    elif MOMFLOP6 <= c < MSNORE6:
        label(ctx, "*THUNK!*", 540, 1450, 150, ORANGE, 0.03, pop(c, MOMFLOP6, MOMFLOP6 + 4))
    elif MSNORE6 <= c < SER6:
        label(ctx, "*SNOOORE...*", 540, 1450, 130, CYAN, -0.02, pop(c, MSNORE6, MSNORE6 + 5))
    elif c >= SER6:
        label(ctx, "\"...SERIOUSLY?!\"", 540, 1450, 125, PINK, 0.02, pop(c, SER6, SER6 + 5))
    if c >= TW6:
        card(ctx, 'p2', f, 540 + TW6)
    return s


def s_loop(f):
    return s1(f, f - 675 + 2)


SHOTS = [(0, s1), (90, s2), (240, s3), (375, s4), (465, s5), (540, s6), (675, s_loop)]
CUTS = [90, 240, 375, 465, 540, 675]


def render1(f):
    sketch.BOIL[0] = int(f) // 5
    fn = [fn for st, fn in SHOTS if st <= f][-1]
    s = fn(f)
    sketch.paper(s)
    k, d = life.whip_k(int(f), CUTS)
    life.whip(s, k, d)
    return s


def chunk(path, f0, f1):
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", "30", "-i", "-",
                          "-c:v", "libx264", "-profile:v", "high", "-level", "4.2", "-preset", "medium", "-crf", "17",
                          "-pix_fmt", "yuv420p", "-g", "30", path], stdin=subprocess.PIPE)
    for f in range(f0, f1):
        p.stdin.write(bytes(render1(f).get_data()))
    p.stdin.close(); p.wait()


if __name__ == '__main__':
    if sys.argv[1] == 'test':
        for f in map(int, sys.argv[2:]):
            render1(f).write_to_png(f'out/v{f:04d}.png')
    elif sys.argv[1] == 'chunk':
        chunk(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]))
    elif sys.argv[1] == 'render':
        import os
        out = sys.argv[2]; nj = max(1, min(8, os.cpu_count() or 2)); step = (N + nj - 1) // nj
        procs, parts = [], []
        for i in range(nj):
            a, b = i * step, min(N, (i + 1) * step)
            if a >= b:
                break
            pth = f'out/_part{i}.mp4'; parts.append(pth)
            procs.append(subprocess.Popen([sys.executable, __file__, 'chunk', pth, str(a), str(b)]))
        for p in procs:
            p.wait()
        with open('out/_parts.txt', 'w') as fh:
            fh.writelines(f"file '{os.path.basename(p)}'\n" for p in parts)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", "out/_parts.txt",
                        "-i", "out/fake_sleep_audio.wav", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest",
                        "-movflags", "+faststart", out], check=True)
