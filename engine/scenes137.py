"""'WHEN MOM GETS ON THE PHONE'. Original, general-audience comedy short, ~21.7s (cosy winter-evening kitchen).
Shape (winners in the good slots: 'Can't wake up for school... but SATURDAY' 1942, 'Mom sits down for ONE minute... calls
HER mom' 1004): kid behaviour escalates in 3 beats -> twist: the PARENT secretly does the exact same thing.
Hook:   kitchen medium shot: Mom on the phone, 'one sec' finger up, strained smile; the kid tugging her sleeve, shouting
        "MOM. MOM. MOM." + caption 'WHEN MOM GETS ON THE PHONE:'.
Beat 0: 'ALL EVENING:' wide: kid quietly drawing. Mom "Need ANYTHING, sweetie?" kid "Nope! I'm good." -> *RING RING*
        -> "Hi, Mom!" -> the kid's head SNAPS round *ZING!*
Beat 1: low-angle Dutch montage: #1 THE TUG "MOM. MOM. MOM." / #2 THE SHOW hopping with his drawing "LOOK! LOOK!" /
        #3 THE DRUM pot on his head, spoon on a pot *BANG! BANG! CRASH!* (Grandma bubble keeps talking)
Insert: macro: the phone - GRANDMA 47:12 - thumb on the red button *boop.* CALL ENDED
Close-up (the one face shot): Mom "Okay, sweetie..." -> "WHAT. IS. IT?"
Beat 3: kid blank, finger on chin "..." -> "...I forgot." *cricket cricket*, Mom twitch.
Twist:  wide: Dad strolls in on HIS phone "Yes, boss..." -> Mom's eyes light up -> she tugs Dad's sleeve
        "HONEY. HONEY. HONEY." PLOT TWIST: MOM DOES IT TOO. kid deadpan "...it's GENETIC."
Payoff: Dad hangs up "WHAT?!" -> Mom "...I forgot." -> Mom's phone rings again -> hook loop."""
from eng3 import *
import doodle, sys, subprocess, random, os
import numpy as np, cv2
from doodle import INK, fl, ink, draw
from scenes6 import pop, sparkle, shake_at
from scenes32 import label, rect_r, face, rays
from scenes48 import label2
from scenes58 import sweat, twitch
import scenes129 as S129
from scenes84 import FLOOR, GND
import scenes13
from scenes13 import card as _card13
import life
from life import blink, spring, breathe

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
KID = dict(doodle.BOY, hood=False, shades=False, shirt=hx('22b45a'), pants=hx('3d7bff'), shoes=hx('ff4d5e'))
MOM = dict(doodle.MOM_G, shirt=hx('ff5fa8'), pants=hx('3d5a9e'), shoes=hx('ffc93c'))
DAD = dict(doodle.DAD, shirt=hx('7fb2ff'), pants=hx('34477e'), shoes=hx('7a4a2c'))
GRAN = dict(doodle.AUNTY, hair=hx('c9c9d6'), shirt=hx('b48cff'))
N = 650
KM, KK, KD = 1.08, 0.94, 1.12
MOMX, KIDX, DADX = 760, 1130, 1500

CAPS = {'p1': [[("WHEN MOM GETS", OUT)], [("ON THE ", OUT), ("PHONE:", PINK)]],
        'p2': [[("PLOT TWIST:", RED)], [("MOM DOES IT ", OUT), ("TOO.", RED)]]}
scenes13.CAPS = CAPS
card = _card13


# ------------------------------------------------------------------ props
def phone(ctx, x, y, s=1.0, a=0.0, ring=0.0, col=hx('3a3a4e')):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a + (0.12 * math.sin(_F[0] * 3.1) if ring > 0 else 0)); ctx.scale(s, s)
    rect_r(ctx, -22, -40, 44, 80, 10); fl(ctx, col, 4)
    rect_r(ctx, -16, -32, 32, 60, 5); setc(ctx, hx('9fd8ff')); ctx.fill()
    ctx.restore()
    if ring > 0:
        for j in range(3):
            ctx.new_path(); ctx.arc(x, y, (60 + 26 * j) * s, -0.9, -0.2)
            ctx.new_sub_path(); ctx.arc(x, y, (60 + 26 * j) * s, math.pi + 0.2, math.pi + 0.9)
            setc(ctx, (1, 1, 1, 0.9 * ring)); ctx.set_line_width(7); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()


def phone_at_ear(ctx, d, f_, col=hx('3a3a4e')):
    hx_, hy_ = d['head']; R = d['R']
    px, py = hx_ - f_ * R * 0.92, hy_ + R * 0.15
    phone(ctx, px, py, R / 70, -f_ * 0.25, 0, col)
    ellipse(ctx, px - f_ * R * 0.12, py + R * 0.32, R * 0.2, R * 0.17); fl(ctx, d.get('skin', MOM['skin']), 3)


def finger_up(ctx, d, skin):
    x, y = d['front']
    ctx.new_path(); ctx.move_to(x, y - 6); ctx.line_to(x + 2, y - 46)
    setc(ctx, INK); ctx.set_line_width(22); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    ctx.move_to(x, y - 6); ctx.line_to(x + 2, y - 46); setc(ctx, skin); ctx.set_line_width(13); ctx.stroke()


def drawing(ctx, x, y, s=1.0, a=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    rect_r(ctx, -70, -55, 140, 110, 6); fl(ctx, hx('fffdf6'), 4)
    ellipse(ctx, -36, -24, 16, 16); setc(ctx, GOLD); ctx.fill()
    for j in range(6):
        aa = j * math.pi / 3
        ctx.move_to(-36 + 22 * math.cos(aa), -24 + 22 * math.sin(aa)); ctx.line_to(-36 + 30 * math.cos(aa), -24 + 30 * math.sin(aa))
    setc(ctx, GOLD); ctx.set_line_width(4); ctx.stroke()
    poly(ctx, [(4, 34), (56, 34), (56, 2), (30, -20), (4, 2)]); setc(ctx, RED); ctx.set_line_width(5); ctx.stroke()
    ctx.move_to(-60, 42); ctx.line_to(60, 42); setc(ctx, GREEN); ctx.set_line_width(6); ctx.stroke()
    ctx.restore()


def pot(ctx, x, y, s=1.0, a=0.0, hat=False):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    if hat:
        ctx.new_path(); ctx.arc(0, 0, 60, math.pi, 2 * math.pi); ctx.close_path(); fl(ctx, hx('b9c2d0'), 5)
        rect_r(ctx, 55, -12, 70, 14, 6); fl(ctx, hx('3a3a4e'), 4)
        ctx.move_to(-40, -30); ctx.line_to(-20, -44); setc(ctx, (1, 1, 1, 0.8)); ctx.set_line_width(6); ctx.stroke()
    else:
        rect_r(ctx, -60, -50, 120, 90, 14); fl(ctx, hx('b9c2d0'), 5)
        ellipse(ctx, 0, -50, 60, 14); fl(ctx, hx('8e99aa'), 4)
        ctx.move_to(-40, -20); ctx.line_to(-40, 20); setc(ctx, (1, 1, 1, 0.8)); ctx.set_line_width(6); ctx.stroke()
    ctx.restore()


def spoon(ctx, x, y, a=0.0, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    rect_r(ctx, -6, -80, 12, 90, 5); fl(ctx, hx('c08850'), 3)
    ellipse(ctx, 0, -92, 18, 24); fl(ctx, hx('c08850'), 3)
    ctx.restore()


def counter(ctx, lf):
    x0, x1, top = 1230, 1640, FLOOR - 330
    rect_r(ctx, x0, top, x1 - x0, 330, 8); fl(ctx, hx('7fd6c0'), 6)
    rect_r(ctx, x0 - 20, top - 26, x1 - x0 + 40, 34, 8); fl(ctx, hx('fffaf0'), 5)
    for j in range(2):
        rect_r(ctx, x0 + 24 + j * 196, top + 40, 170, 250, 10); fl(ctx, hx('9fe6d4'), 4)
        ellipse(ctx, x0 + 109 + j * 196, top + 80, 22, 8); fl(ctx, hx('fffaf0'), 3)
    # kettle with steam
    kx, ky = 1330, top - 26
    ellipse(ctx, kx, ky - 50, 62, 52); fl(ctx, RED, 5)
    rect_r(ctx, kx - 26, ky - 118, 52, 22, 8); fl(ctx, hx('3a3a4e'), 4)
    ctx.move_to(kx + 50, ky - 60); ctx.line_to(kx + 100, ky - 100); ink(ctx, 16); ctx.stroke()
    ctx.move_to(kx + 50, ky - 60); ctx.line_to(kx + 100, ky - 100); setc(ctx, RED); ctx.set_line_width(9); ctx.stroke()
    for j in range(3):
        ph = (lf * 0.03 + j / 3) % 1
        ctx.new_path(); xx = kx + 110 + 30 * math.sin(ph * 6 + j); yy = ky - 110 - 220 * ph
        ellipse(ctx, xx, yy, 22 + 30 * ph, 16 + 20 * ph); setc(ctx, (1, 1, 1, 0.55 * (1 - ph))); ctx.fill()
    # cookie jar + fruit bowl
    rect_r(ctx, 1460, top - 140, 90, 115, 22); fl(ctx, hx('ffe2a8'), 5)
    ellipse(ctx, 1505, top - 140, 44, 12); fl(ctx, PINK, 4)
    text(ctx, "COOKIES", 1505, top - 74, 18, hx('8a4a2a'), ow=0)
    ellipse(ctx, 1590, top - 40, 46, 20); fl(ctx, hx('ffd23f'), 4)


def cat_tail(ctx, lf):
    ctx.save(); ctx.translate(422, FLOOR + 8); ctx.rotate(-0.4 + 0.35 * math.sin(lf * 0.12))
    ctx.new_path(); ctx.move_to(0, 0); ctx.curve_to(-30, -20, -50, -60, -30, -90); ink(ctx, 18); ctx.stroke()
    ctx.new_path(); ctx.move_to(0, 0); ctx.curve_to(-30, -20, -50, -60, -30, -90); setc(ctx, hx('ffb35c')); ctx.set_line_width(10); ctx.stroke()
    ctx.restore()


def world(ctx, lf):
    S129.world(ctx, lf)
    cat_tail(ctx, lf)
    life.light_shaft(ctx, [(560, FLOOR + 10), (860, FLOOR + 10), (1080, FLOOR + 330), (660, FLOOR + 330)], 0.18)
    counter(ctx, lf)
    # fairy-light garland over the window
    for j in range(11):
        t = j / 10
        bx = 420 + 520 * t; by = 470 + 60 * math.sin(math.pi * t)
        on = (int(lf / 8) + j) % 3 != 0
        ellipse(ctx, bx, by, 10, 13); fl(ctx, (RED, GOLD, CYAN, GREEN)[j % 4] if on else hx('8a8a8a'), 3)


def fg_props(c):
    rect_r(c, 1560, 2000, 180, 300, 24); c.set_source_rgba(0.98, 0.55, 0.3, 1); c.fill()
    for a in (-0.9, -0.4, 0.1, 0.6, 1.0):
        ellipse(c, 1650 + 130 * math.sin(a), 1940 - 110 * math.cos(a), 46, 120, a); c.set_source_rgba(0.16, 0.65, 0.33, 1); c.fill()
    rect_r(c, 60, 1700, 60, 900, 20); c.set_source_rgba(0.75, 0.5, 0.3, 1); c.fill()
    rect_r(c, -40, 1660, 320, 60, 20); c.set_source_rgba(0.75, 0.5, 0.3, 1); c.fill()


def blurred_world(ctx, cx, cy, z, lf):
    tmp = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    t = cairo.Context(tmp); cam(t, cx, cy, z, 0, 0, lf); world(t, lf)
    tmp.flush()
    a = np.ndarray((H, tmp.get_stride() // 4, 4), np.uint8, tmp.get_data())
    a[...] = cv2.GaussianBlur(a, (0, 0), 14); tmp.mark_dirty()
    ctx.set_source_surface(tmp, 0, 0); ctx.paint()


# ------------------------------------------------------------------ people
def stand(ctx, ch, x, k, p, f_=1, g=GND):
    p = dict(p); p['head'] = p.get('head', 0) + 1.5 * math.sin(_F[0] * 0.11 + x * 0.013)
    d = draw(ctx, x, g - 186 * k, k, f_, ch, p)
    d['skin'] = ch['skin']
    return d


def mom(ctx, lf, eye='happy', mouth='smile', p=None, x=MOMX, f_=1, on_phone=True):
    br = breathe(lf, 4)
    q = dict(eye=blink(eye, lf, 4), mouth=mouth, torso=br['torso'], head=br['head'] - 2, lsh=150, lel=-150, rsh=20, rel=-20)
    if not on_phone:
        q.update(lsh=14, lel=-20)
    q.update(p or {})
    d = stand(ctx, MOM, x, KM, P(**q), f_)
    if on_phone:
        phone_at_ear(ctx, d, f_)
    return d


def kid(ctx, lf, eye='happy', mouth='grin', p=None, x=KIDX, f_=-1, g=GND):
    br = breathe(lf, 2)
    q = dict(eye=blink(eye, lf, 2), mouth=mouth, torso=br['torso'], head=br['head'] - 3, lsh=20, lel=-20, rsh=20, rel=-20)
    q.update(p or {})
    return stand(ctx, KID, x, KK, P(**q), f_, g)


def dad(ctx, lf, eye='happy', mouth='smile', p=None, x=DADX, f_=-1, on_phone=True):
    br = breathe(lf, 1)
    q = dict(eye=blink(eye, lf, 1), mouth=mouth, torso=br['torso'], head=br['head'], lsh=150, lel=-150, rsh=14, rel=-10)
    if not on_phone:
        q.update(lsh=14, lel=-10)
    q.update(p or {})
    d = stand(ctx, DAD, x, KD, P(**q), f_)
    if on_phone:
        phone_at_ear(ctx, d, f_, hx('1f2a44'))
    return d


def mom_words(ctx, x, y, lf, s=1.0):
    """little 'blah blah' squiggles coming out of the phone call"""
    for j in range(3):
        ph = (lf * 0.05 + j / 3) % 1
        ctx.save(); ctx.translate(x - 40 * ph * s, y - 60 * ph * s); ctx.scale(s, s)
        ctx.new_path(); ctx.move_to(-20, 0); ctx.curve_to(-10, -10, 0, 10, 10, 0); ctx.curve_to(16, -6, 20, 0, 24, 0)
        setc(ctx, (1, 1, 1, 0.9 * (1 - ph))); ctx.set_line_width(5); ctx.stroke()
        ctx.restore()


def tug_scene(ctx, lf, shout=True, momx=MOMX, kidx=KIDX - 90):
    """Mom on the phone, finger up; kid yanking her sleeve"""
    yank = math.sin(lf * 0.9)
    m = mom(ctx, lf, eye='happy' if (lf // 22) % 2 == 0 else 'flat', mouth='grin' if (lf // 22) % 2 == 0 else 'wavy',
            x=momx, p=dict(rsh=150 + 6 * yank, rel=-5, torso=4 * yank, head=-2 + 2 * yank))
    finger_up(ctx, m, MOM['skin'])
    d = kid(ctx, lf, eye='glare' if (lf // 16) % 2 else 'shock', mouth='shout' if (lf // 8) % 2 == 0 else 'open',
            x=kidx + 8 * yank, p=dict(rsh=85 + 10 * yank, rel=-5, lsh=40 + 20 * yank, lel=-30, torso=-10 - 6 * yank, head=-6))
    # tugged sleeve stretch lines
    sx, sy = d['front']
    for j in range(3):
        ctx.move_to(sx + 30 + 12 * j, sy - 30 + 26 * j); ctx.line_to(sx + 70 + 12 * j, sy - 30 + 26 * j)
    setc(ctx, (1, 1, 1, 0.85)); ctx.set_line_width(6); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    return m, d


# ------------------------------------------------------------------ shot 1: hook
HOOKCAM = (960, 1270, 1.18)


def s1(ctx, f, lf=None):
    lf = f if lf is None else lf
    z = HOOKCAM[2] + 0.05 * eio(pop(lf, 0, 60))
    cam_ = (HOOKCAM[0], HOOKCAM[1], z)
    ctx.save(); cam(ctx, *cam_, 0, shake_at(lf, [0], 6, 8), f)
    world(ctx, lf)
    m, d = tug_scene(ctx, lf, kidx=1000)
    mom_words(ctx, m['head'][0] - m['R'] * 1.1, m['head'][1] - m['R'] * 0.6, lf)
    sweat(ctx, m['head'][0] + m['R'] * 0.95, m['head'][1] - m['R'] * 0.4, lf, 0.6)
    ctx.restore()
    card(ctx, 'p1', f, -6 if lf == f else f - lf - 6)
    t = 1 if lf == f else pop(lf, 0, 3)
    label(ctx, "\"MOM. MOM. MOM.\"", 540, 1420, 130, WHITE, -0.03, t)
    return cam_


# ------------------------------------------------------------------ shot 2: all evening - quiet kid -> RING -> ZING
RING, ANS, ZING = 46, 60, 78


def s2(ctx, f):
    c = f - 60   # 0..99
    cam_ = (960 + 30 * c / 100, 1230, 0.86 + 0.05 * eio(c / 100))
    ctx.save(); cam(ctx, *cam_, 0, shake_at(c, [ZING], 5, 8), f)
    world(ctx, c)
    on = c >= ANS
    lift = spring(c, ANS, 6)
    m = mom(ctx, c, eye='happy', mouth='smile' if c < ANS else 'grin', x=700, on_phone=False,
            p=dict(lsh=lerp(14, 150, lift) if on else 14, lel=lerp(-20, -150, lift) if on else -20, rsh=40, rel=-60))
    if on and lift > 0.8:
        phone_at_ear(ctx, m, 1)
        mom_words(ctx, m['head'][0] - m['R'] * 1.1, m['head'][1] - m['R'] * 0.6, c)
    elif c >= RING - 10:
        phone(ctx, m['front'][0] + 10, m['front'][1] - 20, 1.0, 0.2, 1.0 if RING <= c < ANS else 0.0)
    snap = spring(c, ZING, 4)
    d = kid(ctx, c, eye='happy' if c < ZING else 'shock', mouth='smile' if c < ZING else 'open', x=1180,
            f_=1 if c < ZING else -1, p=dict(rsh=60, rel=-90, lsh=50, lel=-80, head=lerp(14, -10, snap) if c >= ZING else 14))
    if c < ZING:
        drawing(ctx, d['front'][0] + 40, d['front'][1] - 40, 0.8, 0.15)
    else:
        drawing(ctx, d['front'][0] - 40, d['front'][1] - 30, 0.8, -0.15)
        for j in range(4):
            sparkle(ctx, d['head'][0] + 160 * math.cos(j * 1.6 + c * 0.2), d['head'][1] - 40 + 100 * math.sin(j * 1.6 + c * 0.2), 14, YEL)
    ctx.restore()
    label(ctx, "ALL EVENING:", 540, 330, 92, GOLD, -0.02, pop(c, 0, 5))
    if c < 24:
        label(ctx, "\"Need ANYTHING, sweetie?\"", 540, 1420, 92, PINK, -0.02, pop(c, 2, 6))
    elif c < RING:
        label(ctx, "\"Nope! I'm good.\"", 540, 1420, 112, WHITE, 0.02, pop(c, 24, 28))
    elif c < ANS:
        label(ctx, "*RING RING*", 540, 1420, 130, CYAN, -0.03, pop(c, RING, RING + 3))
    elif c < ZING:
        label(ctx, "\"Hi, Mom!\"", 540, 1420, 130, PINK, 0.02, pop(c, ANS + 2, ANS + 5))
    else:
        label(ctx, "*ZING!*", 540, 1420, 150, GOLD, -0.03, pop(c, ZING, ZING + 3))
    return cam_


# ------------------------------------------------------------------ shot 3: montage (low angle, Dutch)
def s3(ctx, f):
    c = f - 160   # 0..139
    sub = 0 if c < 46 else (1 if c < 92 else 2)
    lc = c - (0, 46, 92)[sub]
    rot = (5, -6, 5)[sub]
    cams = ((930, 1330, 1.22), (980, 1330, 1.14), (950, 1340, 1.2))
    cx, cy, z = cams[sub]
    cam_ = (cx, cy, z + 0.05 * lc / 46)
    ctx.save(); cam(ctx, *cam_, rot, shake_at(lc, [2] if sub < 2 else [6, 14, 24], 6, 10 if sub < 2 else 14), f, sy=H / 2 + 100)
    world(ctx, c)
    if sub == 0:
        m, d = tug_scene(ctx, c, kidx=1010)
        mom_words(ctx, m['head'][0] - m['R'] * 1.1, m['head'][1] - m['R'] * 0.6, c)
    elif sub == 1:
        m = mom(ctx, c, eye='flat', mouth='wavy', x=760, f_=-1)
        mom_words(ctx, m['head'][0] + m['R'] * 1.1, m['head'][1] - m['R'] * 0.6, c)
        hop = abs(math.sin(lc * 0.42))
        d = kid(ctx, c, eye='happy', mouth='shout' if (lc // 7) % 2 == 0 else 'open', x=1060, g=GND - 120 * hop,
                p=dict(rsh=165, rel=0, lsh=165, lel=0, lhip=20 * hop, lkn=-40 * hop, rhip=-20 * hop, rkn=-40 * hop))
        drawing(ctx, (d['front'][0] + d['back'][0]) / 2, min(d['front'][1], d['back'][1]) - 50, 1.0, 0.1 * math.sin(lc * 0.6))
    else:
        m = mom(ctx, c, eye='glare' if lc >= 6 else 'flat', mouth='wavy' if lc < 24 else 'frown', x=760, f_=1)
        finger_up(ctx, m, MOM['skin'])
        if lc >= 6:
            twitch(ctx, m['head'][0] + m['R'] * 0.9, m['head'][1] - m['R'] * 0.5, lc, 1.0)
        hitk = [6, 14, 24, 34]
        sw = max([1 - clamp((lc - h) / 5) for h in hitk if lc >= h] + [0])
        d = kid(ctx, c, eye='closed' if sw > 0.4 else 'happy', mouth='shout', x=1080,
                p=dict(rsh=lerp(160, 70, 1 - sw), rel=-20, lsh=30, lel=-60, head=-6))
        pot(ctx, d['head'][0], d['head'][1] - d['R'] * 0.55, d['R'] / 60, 0.1 * math.sin(lc * 0.8), True)
        pot(ctx, d['back'][0] - 10, d['back'][1] + 30, 0.9)
        spoon(ctx, d['front'][0], d['front'][1], -0.8 + 1.4 * sw, 1.0)
        if sw > 0.3:
            rays(ctx, d['back'][0] - 10, d['back'][1] - 10, 30, 160, sw, (1, 1, 0.8), 0.7)
        life.react_bubble(ctx, GRAN, P(eye='happy', mouth='open' if (lc // 5) % 2 else 'grin', head=0), lc, 4, x=230, y=760, r=115, ring=PURPLE)
    ctx.restore()
    titles = ("#1: THE TUG", "#2: THE SHOW", "#3: THE DRUM")
    label(ctx, titles[sub], 540, 560, 104, WHITE, (0.03, -0.03, 0.03)[sub], pop(lc, 0, 4))
    if sub == 0:
        label(ctx, "\"MOM. MOM. MOM.\"", 540, 1420, 120, WHITE, 0.03, pop(lc, 2, 5))
    elif sub == 1:
        label(ctx, "\"LOOK! LOOK! LOOK!\"", 540, 1420, 116, GOLD, -0.03, pop(lc, 2, 5))
    else:
        label(ctx, "*BANG! BANG! CRASH!*", 540, 1420, 104, CYAN, 0.03, pop(lc, 6, 9))
    return cam_


# ------------------------------------------------------------------ shot 4: macro prop insert - the phone
def s4(ctx, f):
    c = f - 300   # 0..50
    blurred_world(ctx, 760, 1000, 2.0, c)
    PR = 24
    ctx.save(); cam(ctx, 540, 960, 1.0 + 0.06 * c / 50, -4, shake_at(c, [PR], 6, 8), f)
    rect_r(ctx, 270, 430, 540, 1000, 70); fl(ctx, hx('3a3a4e'), 8)
    ended = c >= PR + 4
    rect_r(ctx, 300, 500, 480, 860, 40); setc(ctx, hx('2b3b6a') if not ended else hx('5a5a6a')); ctx.fill()
    ellipse(ctx, 540, 680, 90, 90); fl(ctx, hx('fff1dc'), 5)
    ctx.save(); ellipse(ctx, 540, 680, 90, 90); ctx.clip()
    face(ctx, GRAN, P(eye='happy', mouth='grin'), 540, 712, 85, 0, 1)
    ctx.restore()
    text(ctx, "GRANDMA", 540, 840, 60, WHITE, ow=0)
    if not ended:
        mm = 47 + 0; ss = 12 + c // 30
        text(ctx, f"{mm}:{ss:02d}", 540, 920, 56, hx('9fd8ff'), ow=0)
    else:
        text(ctx, "CALL ENDED", 540, 920, 58, RED, ow=0)
    # red hang-up button
    bs = 1 - 0.15 * (spring(c, PR, 3) if c < PR + 6 else 0)
    ellipse(ctx, 540, 1200, 80 * bs, 80 * bs); fl(ctx, RED, 6)
    rect_r(ctx, 500, 1190, 80, 22, 10); setc(ctx, WHITE); ctx.fill()
    # thumb comes down
    ty = lerp(1560, 1250, spring(c, 6, 8)) if c < PR + 6 else lerp(1250, 1600, clamp((c - PR - 6) / 8))
    ctx.save(); ctx.translate(600, ty); ctx.rotate(-0.4)
    rect_r(ctx, -60, -40, 120, 300, 60); fl(ctx, MOM['skin'], 6)
    ellipse(ctx, 0, -8, 38, 28); setc(ctx, hx('ffd9d0')); ctx.fill()
    ctx.restore()
    ctx.restore()
    if c < PR:
        label(ctx, "*47 MINUTES LATER...*", 540, 330, 84, GOLD, -0.02, pop(c, 2, 6))
    else:
        label(ctx, "*boop.*", 540, 1470, 130, CYAN, 0.03, pop(c, PR, PR + 3))
    return (540, 960, 1.0)


# ------------------------------------------------------------------ shot 5: close-up - WHAT. IS. IT?
def s5(ctx, f):
    c = f - 350   # 0..60
    blurred_world(ctx, 900, 1150, 1.7, c)
    sh = spring(c, 26, 6)
    ctx.save(); cam(ctx, 540, 900, 1.1 + 0.06 * c / 60, 0, shake_at(c, [26], 6, 10), f)
    p = P(eye=blink('happy', c, 5) if c < 26 else 'glare', mouth='smile' if c < 26 else 'open', head=-5 * sh)
    face(ctx, MOM, p, 540, 900 - 20 * sh, 200 + 10 * sh, 0, 1)
    if c >= 26:
        twitch(ctx, 760, 700, c, 1.2)
    ctx.restore()
    if c < 26:
        label(ctx, "\"Okay, sweetie...\"", 540, 1420, 120, WHITE, -0.03, pop(c, 2, 6))
    else:
        label(ctx, "\"WHAT. IS. IT?\"", 540, 1420, 150, PINK, 0.03, pop(c, 26, 29))
    return (540, 900, 1.0)


# ------------------------------------------------------------------ shot 6: ...I forgot.
FORGOT = 30


def s6(ctx, f):
    c = f - 410   # 0..59
    cam_ = (1000, 1290, 1.3 + 0.08 * eio(c / 60))
    ctx.save(); cam(ctx, *cam_, -2, 0, f)
    world(ctx, c)
    m = mom(ctx, c, eye='glare' if c < FORGOT else 'shock', mouth='flat' if c < FORGOT else 'open', x=780, on_phone=False,
            p=dict(lsh=40, lel=-110, rsh=40, rel=-110))
    if c >= FORGOT + 6:
        twitch(ctx, m['head'][0] + m['R'] * 0.9, m['head'][1] - m['R'] * 0.5, c, 1.2)
    d = kid(ctx, c, eye='normal' if c < FORGOT else 'happy', mouth='flat' if c < FORGOT else 'grin', x=1120,
            p=dict(rsh=lerp(20, 150, spring(c, 4, 5)), rel=-150, head=4 + 3 * math.sin(c * 0.2)))
    if c < FORGOT:
        for j in range(3):
            ellipse(ctx, d['head'][0] + 60 + 24 * j, d['head'][1] - d['R'] * 1.2 - 30 * j, 8 + 4 * j, 8 + 4 * j); fl(ctx, WHITE, 3)
    ctx.restore()
    if c < FORGOT:
        label(ctx, "\"...\"", 540, 1420, 150, WHITE, -0.03, pop(c, 6, 9))
    elif c < FORGOT + 18:
        label(ctx, "\"...I forgot.\"", 540, 1420, 140, GOLD, 0.03, pop(c, FORGOT, FORGOT + 3))
    else:
        label(ctx, "*cricket... cricket...*", 540, 1420, 100, CYAN, -0.02, pop(c, FORGOT + 18, FORGOT + 21))
    return cam_


# ------------------------------------------------------------------ shot 7: Dad's phone -> HONEY. HONEY. -> PLOT TWIST
TURN, TUG = 30, 46


def s7(ctx, f):
    c = f - 470   # 0..109
    cam_ = (1170 + 30 * eio(c / 110), 1260, 0.9 + 0.08 * eio(pop(c, TUG, TUG + 30)))
    ctx.save(); cam(ctx, *cam_, 0, shake_at(c, [TUG], 5, 8), f)
    world(ctx, c)
    walk = clamp(c / 26)
    dx_ = lerp(1820, 1530, walk)
    dd = dad(ctx, c, eye='happy' if c < TUG else 'shock', mouth='smile' if c < TUG else 'open', x=dx_,
             p=dict(rsh=14 + 10 * math.sin(c * 0.5) * (1 - walk), lhip=14 * math.sin(c * 0.5) * (1 - walk), rhip=-14 * math.sin(c * 0.5) * (1 - walk)))
    if c >= TUG:
        sweat(ctx, dd['head'][0] - dd['R'] * 0.95, dd['head'][1] - dd['R'] * 0.4, c, 0.6)
    # kid stays left, Mom zips to Dad
    k = kid(ctx, c, eye='normal' if c < 70 else 'smug', mouth='flat', x=760, f_=1,
            p=dict(lsh=40, lel=-110, rsh=40, rel=-110))
    if c < TURN:
        m = mom(ctx, c, eye='flat', mouth='flat', x=1060, f_=1, on_phone=False, p=dict(lsh=40, lel=-110, rsh=40, rel=-110))
    elif c < TUG:
        u = clamp((c - TURN) / 14) ** 1.5
        m = mom(ctx, c, eye='shock', mouth='grin', x=lerp(1060, 1290, u), f_=1, on_phone=False,
                p=dict(rsh=lerp(20, 80, u), rel=-10, torso=14 * u, lhip=20 * math.sin(c), rhip=-20 * math.sin(c)))
        for j in range(4):
            sparkle(ctx, m['head'][0] + 120 * math.cos(j * 1.6 + c * 0.3), m['head'][1] - 30 + 90 * math.sin(j * 1.6 + c * 0.3), 14, YEL)
    else:
        yank = math.sin(c * 0.9)
        m = mom(ctx, c, eye='glare' if (c // 16) % 2 else 'shock', mouth='shout' if (c // 8) % 2 == 0 else 'open', x=1290 + 8 * yank, f_=1,
                on_phone=False, p=dict(rsh=85 + 10 * yank, rel=-5, lsh=40 + 20 * yank, lel=-30, torso=10 + 6 * yank, head=-6))
        sx, sy = m['front']
        for j in range(3):
            ctx.move_to(sx - 30 - 12 * j, sy - 30 + 26 * j); ctx.line_to(sx - 70 - 12 * j, sy - 30 + 26 * j)
        setc(ctx, (1, 1, 1, 0.85)); ctx.set_line_width(6); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    ctx.restore()
    if c < TURN:
        label(ctx, "\"Yes, boss... uh-huh...\"", 540, 1420, 100, WHITE, -0.02, pop(c, 6, 10))
    elif c < TUG:
        label(ctx, "*gasp!*", 540, 1420, 130, GOLD, 0.03, pop(c, TURN, TURN + 3))
    elif c < 70:
        label(ctx, "\"HONEY. HONEY. HONEY.\"", 540, 1420, 104, PINK, -0.03, pop(c, TUG, TUG + 3))
    else:
        label(ctx, "\"...it's GENETIC.\"", 540, 1420, 120, WHITE, 0.03, pop(c, 70, 73))
    if c >= TUG + 4:
        card(ctx, 'p2', c, TUG + 4)
    return cam_


# ------------------------------------------------------------------ shot 8: WHAT?! -> ...I forgot.
def s8(ctx, f):
    c = f - 580   # 0..39
    cam_ = (1360, 1230, 1.35 - 0.06 * eio(c / 40))
    ctx.save(); cam(ctx, *cam_, 3, shake_at(c, [2], 7, 10), f)
    world(ctx, c)
    dd = dad(ctx, c, eye='glare', mouth='shout' if c < 18 else 'open', x=1500, on_phone=False,
             p=dict(rsh=lerp(14, 110, spring(c, 0, 4)), rel=-60, lsh=lerp(14, 110, spring(c, 0, 4)), lel=-60))
    phone(ctx, dd['back'][0], dd['back'][1] - 20, 1.0, 0.3, 0, hx('1f2a44'))
    m = mom(ctx, c, eye='normal' if c < 18 else 'happy', mouth='flat' if c < 18 else 'grin', x=1200, on_phone=False,
            p=dict(rsh=lerp(14, 150, spring(c, 18, 5)), rel=-150, head=4))
    if c >= 18:
        sweat(ctx, m['head'][0] - m['R'] * 0.95, m['head'][1] - m['R'] * 0.4, c, 0.7)
    ctx.restore()
    if c < 18:
        label(ctx, "\"WHAT?!\"", 540, 1420, 170, RED, -0.03, pop(c, 0, 3))
    else:
        label(ctx, "\"...I forgot.\"", 540, 1420, 104, GOLD, 0.03, pop(c, 18, 21))
    return cam_


def s_loop(ctx, f):
    return s1(ctx, f, f - 620 + 2)


SHOTS = [(0, s1), (60, s2), (160, s3), (300, s4), (350, s5), (410, s6), (470, s7), (580, s8), (620, s_loop)]
CUTS = [60, 160, 206, 252, 300, 350, 410, 470, 580, 620]
FG = (s1, s2, s7, s_loop)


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
                              "-i", "out/mom_on_phone_audio.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-profile:v", "high", "-level", "4.2",
                              "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-g", "30", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                              "-shortest", "-movflags", "+faststart", sys.argv[2]], stdin=subprocess.PIPE)
        for f in range(N):
            p.stdin.write(bytes(render1(f).get_data()))
        p.stdin.close(); p.wait()
