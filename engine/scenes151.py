"""'CHRISTMAS MORNING, 5 AM'. Original, general-audience comedy short, 22s (parents' bedroom, dark winter dawn).
Shape (winners this fortnight: Santa is WATCHING/works on Dad 1169, Mom on phone/Mom does it too 1119, Grandma's
cookie tin 989; 'kid escalates 3x -> twist: the parent secretly does the same thing'):
Hook:   dark bedroom medium: Mom asleep in the big bed next to a Dad-shaped lump (pillow over his head), the alarm
        clock says 5:00, the cat asleep on the rug; the kid in pyjamas next to the bed, arms up, shouting
        "IT'S CHRISTMAS!!" + caption 'CHRISTMAS MORNING, 5 AM:'
Beat 1: medium #1 THE WHISPER "...psst. Mom." -> *SNOOORE!*
Beat 2: low-angle Dutch #2 THE BOUNCE: the kid bounces on the bed *BOING! BOING!* the cat flees (!), Mom still snores
Insert: macro #3 THE CLOCK: the kid's finger spins the hands 5:00 -> 7:00 -> *BRRRRING!!*
Close-up (the one face shot): Mom opens ONE eye "It's FIVE." -> "GO BACK TO BED!!" (shout)
Wide:   *sigh.* the kid yanks Dad's side of the duvet *FWIP!* -> pillows + a teddy "...PILLOWS?!" -> *CHOO CHOO!* his
        new toy train rolls in, Dad behind it in a conductor hat with the remote. PLOT TWIST: DAD WAS UP AT 4.
End:    Dad "Santa said I could TEST it." -> kid "...DAD!!" -> both at the bed "IT'S CHRISTMAS!!" (Mom bubble
        pillow-face) -> hook loop."""
from eng3 import *
import doodle, sys, subprocess, random, os
import numpy as np, cv2
from doodle import INK, fl, ink, draw
from scenes6 import pop, sparkle, shake_at
from scenes32 import label, rect_r, face, rays
from scenes48 import label2
from scenes58 import sweat, twitch
import scenes135 as BD
import scenes13
from scenes13 import card as _card13
import life
from life import blink, spring, breathe

_F = BD._F
cam = BD.cam
eio = BD.eio

RED = hx('ff3b5c'); PINK = hx('ff5fa8'); ORANGE = hx('ff8a1f'); PURPLE = hx('8a3cff'); GREEN = hx('22b45a')
BLUE = hx('1f8bff'); YEL = hx('fff27a'); GOLD = hx('ffc93c'); WHITE = (1, 1, 1); CYAN = hx('7fe3ff'); MINT = hx('3fd6a0')
KID = dict(doodle.BOY, hood=False, shades=False, shirt=hx('7fb2ff'), pants=hx('7fb2ff'), shoes=hx('ff8ab0'))
DAD = dict(doodle.DAD, shirt=hx('3fd6a0'), pants=hx('2f8a6a'), shoes=hx('7a4a2c'))
MOM = dict(doodle.MOM_G, shirt=hx('ff5fa8'), pants=hx('3d5a9e'), shoes=hx('ffc93c'))
N = 660
FLOOR, GND = BD.FLOOR, BD.GND
KK, KD = 0.95, 1.1
BEDG = FLOOR - 250
DUV = hx('ff8a5c')

CAPS = {'p1': [[("CHRISTMAS ", RED), ("MORNING,", OUT)], [("5 AM:", GOLD)]],
        'p2': [[("PLOT TWIST:", RED)], [("DAD WAS UP ", OUT), ("AT 4.", GOLD)]]}
scenes13.CAPS = CAPS
card = _card13


# ------------------------------------------------------------------ props
def zzz(ctx, x, y, lf, col=hx('8a7cff'), s=1.0):
    for j in range(3):
        ph = (lf * 0.04 + j / 3) % 1
        text(ctx, "z", x + 70 * ph * s + 20 * j, y - 180 * ph * s, (34 + 16 * j) * s, col, ow=6, shadow=False)


def alarm_clock(ctx, x, y, R, hh, mm, shake=0.0, lf=0):
    """analog twin-bell alarm clock, (x, y) = face centre"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(0.08 * shake * math.sin(lf * 2.7))
    for sd in (-1, 1):
        ctx.move_to(sd * R * 0.55, R * 0.8); ctx.line_to(sd * R * 0.8, R * 1.15); ink(ctx, R * 0.09); ctx.stroke()
        bx = sd * R * 0.7 + shake * R * 0.06 * math.sin(lf * 3.1 + sd)
        ctx.new_path(); ctx.arc(bx, -R * 0.85, R * 0.38, math.pi, 2 * math.pi); ctx.close_path(); fl(ctx, GOLD, R * 0.05)
    rect_r(ctx, -R * 0.08, -R * 1.3, R * 0.16, R * 0.3, R * 0.05); fl(ctx, GOLD, R * 0.04)
    ellipse(ctx, 0, 0, R, R); fl(ctx, RED, R * 0.06)
    ellipse(ctx, 0, 0, R * 0.8, R * 0.8); fl(ctx, hx('fffbea'), R * 0.04)
    for k in range(12):
        a = k * math.pi / 6
        r0 = R * (0.62 if k % 3 == 0 else 0.68)
        ctx.move_to(r0 * math.sin(a), -r0 * math.cos(a)); ctx.line_to(R * 0.74 * math.sin(a), -R * 0.74 * math.cos(a))
    ink(ctx, R * 0.04); ctx.stroke()
    ah = (hh % 12 + mm / 60) * math.pi / 6; am = mm * math.pi / 30
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(0, 0); ctx.line_to(R * 0.38 * math.sin(ah), -R * 0.38 * math.cos(ah)); ink(ctx, R * 0.09); ctx.stroke()
    ctx.move_to(0, 0); ctx.line_to(R * 0.6 * math.sin(am), -R * 0.6 * math.cos(am)); ink(ctx, R * 0.06); ctx.stroke()
    ellipse(ctx, 0, 0, R * 0.07, R * 0.07); fl(ctx, GOLD, R * 0.02)
    if shake > 0:
        for sd in (-1, 1):
            for j in range(3):
                a = -math.pi / 2 + sd * (0.5 + 0.3 * j)
                ctx.move_to(sd * R * 0.7 + R * 0.6 * math.cos(a), -R * 0.85 + R * 0.6 * math.sin(a))
                ctx.line_to(sd * R * 0.7 + R * 0.85 * math.cos(a), -R * 0.85 + R * 0.85 * math.sin(a))
        setc(ctx, YEL); ctx.set_line_width(R * 0.06); ctx.stroke()
    ctx.restore()


def teddy(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for sd in (-1, 1):
        ellipse(ctx, sd * 36, -40, 18, 18); fl(ctx, hx('b5774a'), 4)
    ellipse(ctx, 0, 0, 48, 44); fl(ctx, hx('c98a52'), 4)
    ellipse(ctx, 0, 14, 20, 14); fl(ctx, hx('f3d2b0'), 3)
    for sd in (-1, 1):
        ellipse(ctx, sd * 16, -6, 5, 6); setc(ctx, INK); ctx.fill()
    ellipse(ctx, 0, 9, 6, 4); setc(ctx, INK); ctx.fill()
    ctx.restore()


def train(ctx, x, y, s, lf, moving=True):
    """toy train going LEFT; (x, y) = engine front-bottom"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for k, col in ((1, BLUE), (2, GREEN)):     # cars behind
        ox = 170 + (k - 1) * 170
        ctx.move_to(ox - 20, -40); ctx.line_to(ox, -40); ink(ctx, 6); ctx.stroke()
        rect_r(ctx, ox, -100, 150, 70, 10); fl(ctx, col, 5)
        present_mini = (GOLD, PINK)[k - 1]
        rect_r(ctx, ox + 40, -150, 60, 50, 6); fl(ctx, present_mini, 4)
        for wx in (ox + 35, ox + 115):
            ellipse(ctx, wx, -22, 22, 22); fl(ctx, INK, 3)
    rect_r(ctx, 0, -110, 160, 80, 14); fl(ctx, RED, 5)              # boiler
    rect_r(ctx, 90, -180, 70, 80, 8); fl(ctx, RED, 5)               # cab
    ctx.rectangle(105, -165, 40, 30); fl(ctx, YEL, 3)
    rect_r(ctx, 22, -160, 30, 52, 6); fl(ctx, INK, 3)               # chimney
    poly(ctx, [(-28, -30), (0, -70), (0, -30)]); fl(ctx, GOLD, 4)   # cow-catcher
    ellipse(ctx, 8, -80, 12, 12); fl(ctx, YEL, 3)                   # lamp
    ellipse(ctx, 8, -80, 34, 34); setc(ctx, (1, 1, 0.6, 0.35)); ctx.fill()
    for wx, r in ((40, 26), (120, 30)):
        ellipse(ctx, wx, -26, r, r); fl(ctx, INK, 3)
        a = lf * (0.5 if moving else 0)
        ctx.move_to(wx + r * 0.7 * math.cos(a), -26 + r * 0.7 * math.sin(a)); ctx.line_to(wx - r * 0.7 * math.cos(a), -26 - r * 0.7 * math.sin(a))
        setc(ctx, GOLD); ctx.set_line_width(5); ctx.stroke()
    for j in range(3):   # smoke puffs
        ph = (lf * 0.05 + j / 3) % 1
        ellipse(ctx, 37 + 90 * ph, -180 - 120 * ph, 18 + 26 * ph, 16 + 22 * ph); setc(ctx, (1, 1, 1, 0.85 * (1 - ph))); ctx.fill()
    ctx.restore()


def remote(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(20, -30); ctx.line_to(36, -100); ink(ctx, 5); ctx.stroke()
    ellipse(ctx, 36, -102, 8, 8); fl(ctx, RED, 3)
    rect_r(ctx, -40, -34, 80, 60, 12); fl(ctx, hx('ffd23f'), 4)
    ellipse(ctx, -14, -6, 12, 12); fl(ctx, RED, 3); ellipse(ctx, 16, -6, 10, 10); fl(ctx, BLUE, 3)
    ctx.restore()


def conductor_hat(ctx, d):
    hx_, hy = d['head']; R = d['R']
    ctx.save(); ctx.translate(hx_, hy - R * 0.78); ctx.rotate(-0.12)
    rect_r(ctx, -R * 0.7, -R * 0.55, R * 1.4, R * 0.6, R * 0.12); fl(ctx, hx('34477e'), 5)
    ctx.rectangle(-R * 0.7, -R * 0.12, R * 1.4, R * 0.14); fl(ctx, RED, 3)
    ellipse(ctx, -R * 0.55, R * 0.06, R * 0.55, R * 0.13); fl(ctx, hx('243058'), 4)
    ellipse(ctx, 0, -R * 0.3, R * 0.12, R * 0.12); fl(ctx, GOLD, 3)
    ctx.restore()


def night(ctx, a=0.22):
    ctx.save(); ctx.identity_matrix(); ctx.rectangle(0, 0, W, H); setc(ctx, (0.1, 0.12, 0.35, a)); ctx.fill(); ctx.restore()


def room(ctx, lf, cat_on=True):
    BD.room(ctx, lf, 0.0, basket=False, cat_on=False)
    alarm_clock(ctx, 772, FLOOR - 236, 44, 5, 0, 0, lf)
    if cat_on:
        BD.cat(ctx, 1150, FLOOR + 90, lf)


def parents(ctx, lf, mom_eye='closed', mom_mouth='o', revealed=False, b=0.0, mrot=-0.25):
    """Mom asleep in front, Dad's lump (pillow over his head) behind her; b = bed bounce"""
    if not revealed:
        BD.cat  # noqa
        ctx.new_path(); ctx.move_to(300, FLOOR - 300 - b); ctx.curve_to(330, FLOOR - 470 - b, 720, FLOOR - 470 - b, 760, FLOOR - 300 - b)
        ctx.close_path(); fl(ctx, hx('f0794a'), 5)
        ellipse(ctx, 330, FLOOR - 440 - b, 100, 44, -0.2); fl(ctx, hx('fff1c4'), 5)
        zzz(ctx, 420, FLOOR - 470 - b, lf + 13, hx('8a7cff'), 0.9)
        for j, fy in enumerate((FLOOR - 300, FLOOR - 250)):     # Dad's 'feet' poking out the end
            ellipse(ctx, 778 + 4 * math.sin(lf * 0.1 + j), fy - b, 26, 34, 0.2); fl(ctx, DAD['skin'], 4)
    else:
        for (px, py, a) in ((360, FLOOR - 400, -0.3), (480, FLOOR - 390, 0.2), (600, FLOOR - 385, -0.1)):
            ellipse(ctx, px, py, 70, 40, a); fl(ctx, (hx('fff1c4'), hx('bfe8ff'), hx('ffd0e0'))[int(px) % 3], 5)
        teddy(ctx, 700, FLOOR - 410, 0.9)
        rect_r(ctx, 690, FLOOR - 330, 120, 200, 30); fl(ctx, hx('f0794a'), 5)   # thrown-back duvet
    face(ctx, MOM, P(eye=mom_eye, mouth=mom_mouth), 262, FLOOR - 352 - b, 64, mrot, 1)
    rect_r(ctx, 300, FLOOR - 330 - b, 460, 220, 30); fl(ctx, DUV, 5)
    for j in range(5):
        for i in range(2):
            ellipse(ctx, 360 + j * 80, FLOOR - 270 + i * 70 - b, 10, 10); setc(ctx, hx('ffd0b0')); ctx.fill()


def blurred_room(ctx, cx, cy, z, lf):
    tmp = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    t = cairo.Context(tmp); cam(t, cx, cy, z, 0, 0, lf); room(t, lf); parents(t, lf)
    tmp.flush()
    a = np.ndarray((H, tmp.get_stride() // 4, 4), np.uint8, tmp.get_data())
    a[...] = cv2.GaussianBlur(a, (0, 0), 14); tmp.mark_dirty()
    ctx.set_source_surface(tmp, 0, 0); ctx.paint()
    night(ctx, 0.25)


fg_props = BD.fg_props
stand = BD.stand


def kid(ctx, lf, eye='happy', mouth='shout', p=None, x=1000, f_=-1, g=GND, k=KK):
    br = breathe(lf, 3)
    q = dict(eye=blink(eye, lf, 2), mouth=mouth, torso=br['torso'], head=br['head'], lsh=14, lel=-10, rsh=14, rel=-10)
    q.update(p or {})
    return stand(ctx, KID, x, k, P(**q), f_, g)


def dad(ctx, lf, eye='happy', mouth='grin', p=None, x=1300, f_=-1, g=GND):
    br = breathe(lf, 1)
    q = dict(eye=blink(eye, lf, 1), mouth=mouth, torso=br['torso'], head=br['head'], lsh=14, lel=-20, rsh=14, rel=-20)
    q.update(p or {})
    d = stand(ctx, DAD, x, KD, P(**q), f_, g)
    conductor_hat(ctx, d)
    return d


# ------------------------------------------------------------------ shot 1: hook
HOOKCAM = (600, 1250, 1.0)


def hook_scene(ctx, lf):
    room(ctx, lf)
    parents(ctx, lf)
    night(ctx, 0.2)
    jump = 40 * abs(math.sin(lf * 0.3))
    d = kid(ctx, lf, 'happy', 'shout', x=880, g=GND - jump,
            p=dict(rsh=160 + 14 * math.sin(lf * 0.6), rel=-10, lsh=160 + 14 * math.sin(lf * 0.6 + 1), lel=-10, head=6))
    sparkle(ctx, d['head'][0] - 110, d['head'][1] - 90, 22 + 6 * math.sin(lf * 0.4), GOLD)
    sparkle(ctx, d['head'][0] + 100, d['head'][1] - 120, 18, YEL)
    return d


def s1(ctx, f, lf=None):
    lf = f if lf is None else lf
    z = HOOKCAM[2] + 0.05 * eio(pop(lf, 0, 60))
    cam_ = (HOOKCAM[0], HOOKCAM[1], z)
    ctx.save(); cam(ctx, *cam_, 0, shake_at(lf, [0], 6, 8), f)
    hook_scene(ctx, lf)
    ctx.restore()
    card(ctx, 'p1', f, -6 if lf == f else f - lf - 6)
    t = 1 if lf == f else pop(lf, 0, 3)
    label2(ctx, "\"IT'S", "CHRISTMAS!!\"", WHITE, t, 140, col2=RED, y=1420)
    return cam_


# ------------------------------------------------------------------ shot 2: medium - #1 THE WHISPER
SN2, MOM2 = 34, 62


def s2(ctx, f):
    c = f - 60   # 0..89
    cam_ = (430, 1230, 1.42 + 0.05 * c / 90)
    ctx.save(); cam(ctx, *cam_, 0, shake_at(c, [SN2], 4, 6), f)
    room(ctx, c, cat_on=False)
    snore = SN2 <= c < SN2 + 24 or c >= MOM2 + 8
    parents(ctx, c, 'closed', 'open' if snore else 'o')
    night(ctx, 0.2)
    lean = spring(c, 2, 7)
    d = kid(ctx, c, 'normal' if c < MOM2 else 'glare', 'o' if c < MOM2 else 'shout', x=640,
            p=dict(torso=lerp(0, 22, lean), head=lerp(0, 10, lean), rsh=lerp(14, 120, lean), rel=-90, lsh=20, lel=-10))
    if snore:
        u = clamp((c - (SN2 if c < MOM2 else MOM2 + 8)) / 10)
        text(ctx, "Z", 360 + 30 * u, 1060 - 60 * u, 60 + 50 * u, hx('8a7cff'), ow=8, shadow=False)
    ctx.restore()
    label(ctx, "#1", 240, 330, 100, WHITE, 0.03, pop(c, 0, 4))
    label(ctx, "THE WHISPER", 540, 440, 80, CYAN, -0.02, pop(c, 2, 6))
    if c < SN2:
        label(ctx, "\"...psst. Mom.\"", 540, 1460, 120, WHITE, -0.02, pop(c, 6, 9))
    elif c < MOM2:
        label(ctx, "*SNOOOORE!*", 540, 1460, 150, PURPLE, 0.03, pop(c, SN2, SN2 + 3))
    elif c < MOM2 + 8:
        label(ctx, "\"MOM!!\"", 540, 1460, 160, ORANGE, -0.03, pop(c, MOM2, MOM2 + 3))
    else:
        label(ctx, "*SNOOOORE!*", 540, 1460, 160, PURPLE, 0.03, pop(c, MOM2 + 8, MOM2 + 11))
    return cam_


# ------------------------------------------------------------------ shot 3: low-angle Dutch - #2 THE BOUNCE
UP3, CAT3, STILL3 = 8, 24, 66


def s3(ctx, f):
    c = f - 150   # 0..89
    cam_ = (620, 1290, 1.1 + 0.04 * c / 90)
    ctx.save(); cam(ctx, *cam_, -6, shake_at(c, [UP3 + 10, UP3 + 20, UP3 + 30], 6, 6), f, sy=H / 2 + 80)
    room(ctx, c, cat_on=False)
    bouncing = UP3 <= c < STILL3
    ph = (c - UP3) * 0.31
    jump = 170 * abs(math.sin(ph)) if bouncing else 0.0
    b = 16 * max(0.0, math.cos(ph) ** 8) if bouncing else 0.0
    parents(ctx, c, 'closed', 'open' if (c // 10) % 2 else 'o', b=b)
    night(ctx, 0.18)
    # cat on the rug: wakes and bolts
    if c < CAT3:
        BD.cat(ctx, 1150, FLOOR + 90, c)
    else:
        u = c - CAT3
        ctx.save(); ctx.translate(1150 + 26 * u, FLOOR + 90 - 160 * math.sin(min(1.0, u / 12) * math.pi)); ctx.rotate(-0.3)
        ctx.translate(-1150, -(FLOOR + 90)); BD.cat(ctx, 1150, FLOOR + 90, c); ctx.restore()
        if u < 24:
            text(ctx, "!", 1150 + 26 * u - 40, FLOOR - 120 - 160 * math.sin(min(1.0, u / 12) * math.pi), 110, ORANGE, ow=8)
    d = kid(ctx, c, 'happy' if bouncing else 'glare', 'shout' if bouncing else 'frown', x=560, f_=1, g=BEDG - jump + b,
            p=dict(rsh=160, rel=-10, lsh=160, lel=-10, lhip=-10 * math.sin(ph), rhip=10 * math.sin(ph)) if bouncing else
            dict(rsh=20, rel=-60, lsh=20, lel=-60))
    if not bouncing and c >= STILL3:
        twitch(ctx, d['head'][0] + d['R'] * 0.7, d['head'][1] - d['R'] * 0.9, c, 0.8)
    ctx.restore()
    label(ctx, "#2", 240, 330, 100, WHITE, 0.03, pop(c, 0, 4))
    label(ctx, "THE BOUNCE", 540, 440, 80, GOLD, -0.02, pop(c, 2, 6))
    if c < CAT3:
        label(ctx, "\"WAKE UP!!\"", 540, 1460, 150, ORANGE, -0.03, pop(c, UP3, UP3 + 3))
    elif c < STILL3:
        label(ctx, "*BOING! BOING!*", 540, 1460, 130, CYAN, 0.03, pop(c, CAT3, CAT3 + 3))
    else:
        label(ctx, "*snooore...*", 540, 1460, 130, PURPLE, -0.02, pop(c, STILL3, STILL3 + 3))
    return cam_


# ------------------------------------------------------------------ shot 4: macro insert - #3 THE CLOCK
SPIN4, RING4 = 8, 40


def s4(ctx, f):
    c = f - 240   # 0..69
    blurred_room(ctx, 772, FLOOR - 236, 2.2, c)
    ctx.save(); cam(ctx, 540, 960, 1.0 + 0.05 * c / 70, 3, shake_at(c, [RING4], 9, 10), f)
    # nightstand top
    rect_r(ctx, 90, 1300, 900, 900, 30); fl(ctx, hx('8fd3ff'), 7)
    u = eio(clamp((c - SPIN4) / 26))
    mm_total = 120 * u
    hh = 5 + mm_total / 60.0
    alarm_clock(ctx, 540, 960, 300, int(hh), mm_total % 60 if u < 1 else 0, 1.0 if c >= RING4 else 0.0, c)
    # the kid's finger on the minute hand tip
    if SPIN4 - 4 <= c < RING4 - 2:
        am = (mm_total % 60) * math.pi / 30
        fx, fy = 540 + 180 * math.sin(am), 960 - 180 * math.cos(am)
        ctx.save(); ctx.translate(fx, fy); ctx.rotate(am + 0.6)
        rect_r(ctx, -26, 0, 52, 360, 26); fl(ctx, KID['skin'], 5)
        ellipse(ctx, 0, 300, 70, 70); fl(ctx, KID['skin'], 5)
        rect_r(ctx, -50, 340, 100, 300, 30); fl(ctx, KID['shirt'], 6)
        ctx.restore()
    ctx.restore()
    label(ctx, "#3", 240, 330, 100, WHITE, 0.03, pop(c, 0, 4))
    label(ctx, "THE CLOCK", 540, 440, 80, CYAN, -0.02, pop(c, 2, 6))
    if c < RING4:
        label(ctx, "*spin spin spin...*", 540, 1460, 110, WHITE, -0.03, pop(c, SPIN4 + 2, SPIN4 + 5))
    elif c < 58:
        label(ctx, "*BRRRRRING!!*", 540, 1460, 150, GOLD, 0.03, pop(c, RING4, RING4 + 3))
    else:
        label(ctx, "\"7 AM!!\"", 540, 1460, 160, ORANGE, -0.02, pop(c, 58, 61))
    return (540, 960, 1.0)


# ------------------------------------------------------------------ shot 5: close-up Mom - GO BACK TO BED
EYE5, SHOUT5 = 8, 28


def s5(ctx, f):
    c = f - 310   # 0..59
    blurred_room(ctx, 300, 1200, 1.8, c)
    ctx.save(); cam(ctx, 540, 960, 1.04 + 0.06 * c / 60, 0, shake_at(c, [SHOUT5], 8, 8), f)
    ellipse(ctx, 520, 1000, 420, 200, -0.1); fl(ctx, hx('fff1c4'), 7)        # pillow
    R = 200
    if c < EYE5:
        p = P(eye='closed', mouth='o')
    elif c < SHOUT5:
        p = P(eye=blink('glare', c, 4), mouth='flat')
    else:
        p = P(eye='glare', mouth='shout')
    rot = -0.2 + (0.04 * math.sin(c * 0.7) if c >= SHOUT5 else 0)
    face(ctx, MOM, p, 540, 880, R, rot, 1)
    rect_r(ctx, -100, 1130, 1300, 900, 120); fl(ctx, DUV, 8)                 # duvet up to her chin
    for j in range(6):
        ellipse(ctx, 80 + j * 190, 1300 + 60 * (j % 2), 16, 16); setc(ctx, hx('ffd0b0')); ctx.fill()
    if c >= SHOUT5:
        twitch(ctx, 540 + R * 0.75, 880 - R * 0.95, c, 1.2)
        rays(ctx, 540, 880, 260, 460, 0.5 + 0.2 * math.sin(c), ORANGE, 0.3)
    ctx.restore()
    night(ctx, 0.12)
    if c < SHOUT5:
        label(ctx, "\"It's FIVE.\"", 540, 1460, 150, WHITE, -0.03, pop(c, EYE5 + 2, EYE5 + 5))
    else:
        label2(ctx, "\"GO BACK", "TO BED!!\"", ORANGE, pop(c, SHOUT5, SHOUT5 + 3), 150, col2=ORANGE, y=1450)
    return (540, 960, 1.0)


# ------------------------------------------------------------------ shot 6: wide - the lump is PILLOWS, *CHOO CHOO*
YANK6, PIL6, CHOO6, CARD6 = 22, 36, 56, 76


def s6(ctx, f):
    c = f - 370   # 0..119
    cam_ = (800, 1250, 0.95 + 0.03 * eio(c / 120))
    ctx.save(); cam(ctx, *cam_, 0, shake_at(c, [YANK6], 6, 6), f)
    room(ctx, c, cat_on=False)
    rev = c >= YANK6 + 2
    parents(ctx, c, 'closed', 'o', revealed=rev)
    night(ctx, 0.2)
    # kid: trudges to Dad's side, yanks the duvet, shock
    kx = lerp(880, 860, eio(clamp(c / 20)))
    if c < YANK6:
        d = kid(ctx, c, 'closed', 'frown', x=kx, p=dict(torso=10, head=10, rsh=10, rel=-10, lsh=10, lel=-10))
    else:
        y = spring(c, YANK6, 6)
        d = kid(ctx, c, 'shock', 'scream' if c < CHOO6 else 'open', x=kx, f_=-1 if c < CHOO6 + 6 else 1,
                p=dict(torso=-8, rsh=lerp(60, 150, y), rel=-20, lsh=lerp(40, 140, y), lel=-20))
        if c >= PIL6:
            sweat(ctx, d['head'][0] - d['R'] * 0.9, d['head'][1] - d['R'] * 0.4, c, 0.6)
    # the train + Dad from the right
    if c >= CHOO6 - 6:
        u = clamp((c - CHOO6 + 6) / 40)
        tx = lerp(1500, 980, 1 - (1 - u) ** 2)
        train(ctx, tx, FLOOR + 170, 0.8, c, u < 1)
        dx = lerp(1450, 1170, 1 - (1 - clamp((c - CHOO6) / 34)) ** 2)
        dd = dad(ctx, c, 'happy', 'grin', x=dx, p=dict(rsh=70, rel=-70, lsh=14, lel=-20, head=6))
        remote(ctx, dd['front'][0], dd['front'][1], 0.9)
    ctx.restore()
    if c >= CARD6:
        card(ctx, 'p2', c, CARD6, 200)
    if c < YANK6:
        label(ctx, "*sigh.*", 540, 1460, 130, WHITE, -0.03, pop(c, 4, 7))
    elif c < PIL6:
        label(ctx, "*FWIP!*", 540, 1460, 160, ORANGE, 0.03, pop(c, YANK6, YANK6 + 3))
    elif c < CHOO6:
        label(ctx, "\"...PILLOWS?!\"", 540, 1460, 140, WHITE, -0.02, pop(c, PIL6, PIL6 + 3))
    else:
        label(ctx, "*CHOO CHOO!*", 540, 1460, 160, GOLD, 0.03, pop(c, CHOO6, CHOO6 + 3))
    return cam_


# ------------------------------------------------------------------ shot 7: medium - "Santa said I could TEST it."
DADX7, KIDX7 = 1220, 930
KID7, BOTH7 = 40, 64


def s7(ctx, f):
    c = f - 490   # 0..109
    cam_ = (1060, 1260, 1.3 + 0.04 * c / 110)
    ctx.save(); cam(ctx, *cam_, 2, shake_at(c, [BOTH7], 6, 7), f)
    room(ctx, c, cat_on=False)
    parents(ctx, c, 'closed', 'o', revealed=True)
    night(ctx, 0.18)
    train(ctx, 1500 - 6 * c, FLOOR + 170, 0.8, c)
    both = c >= BOTH7
    j = spring(c, BOTH7, 6)
    dd = dad(ctx, c, 'smug' if c < KID7 else ('shock' if not both else 'happy'), 'grin' if c < KID7 else ('o' if not both else 'shout'),
             x=DADX7, f_=-1 if (c < KID7 + 2 or both) else -1,
             p=dict(rsh=lerp(70, 160, j), rel=-70 if not both else -10, lsh=lerp(14, 160, j), lel=-20, head=6))
    if not both:
        remote(ctx, dd['front'][0], dd['front'][1], 0.9)
    if c >= KID7 and not both:
        sweat(ctx, dd['head'][0] + dd['R'] * 0.9, dd['head'][1] - dd['R'] * 0.5, c, 0.6)
    kd = kid(ctx, c, 'normal' if c < KID7 else ('glare' if not both else 'happy'), 'flat' if c < KID7 else 'shout', x=KIDX7,
             f_=1 if not both else -1, g=GND - 40 * abs(math.sin(c * 0.3)) * j,
             p=dict(rsh=lerp(14, 160, j), rel=-10, lsh=lerp(14, 160, j), lel=-10) if both else dict(lsh=10, lel=-80, rsh=10, rel=-80))
    ctx.restore()
    if both:
        life.react_bubble(ctx, MOM, P(eye='glare', mouth='wavy', head=3 * math.sin(c * 0.9)), c, BOTH7 + 10, x=200, y=560, r=110, ring=PINK)
    if c < KID7:
        label2(ctx, "\"Santa said I could", "TEST it.\"", WHITE, pop(c, 4, 7), 100, col2=GOLD, y=1450)
    elif c < BOTH7:
        label(ctx, "\"...DAD!!\"", 540, 1460, 160, ORANGE, -0.03, pop(c, KID7, KID7 + 3))
    else:
        label2(ctx, "\"IT'S", "CHRISTMAS!!\"", WHITE, pop(c, BOTH7, BOTH7 + 3), 140, col2=RED, y=1420)
    return cam_


def s_loop(ctx, f):
    return s1(ctx, f, f - 600 + 2)


SHOTS = [(0, s1), (60, s2), (150, s3), (240, s4), (310, s5), (370, s6), (490, s7), (600, s_loop)]
CUTS = [60, 150, 240, 310, 370, 490, 600]
FG = (s1, s6, s7, s_loop)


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
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0.1, 0.05, 0.15, 0.14)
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
                              "-i", "out/christmas_5am_audio.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-profile:v", "high", "-level", "4.2",
                              "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-g", "30", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                              "-shortest", "-movflags", "+faststart", sys.argv[2]], stdin=subprocess.PIPE)
        for f in range(N):
            p.stdin.write(bytes(render1(f).get_data()))
        p.stdin.close(); p.wait()
