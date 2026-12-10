"""'DAD vs THE PICKLE JAR'. Original, general-audience comedy short, 22s (cosy winter-evening kitchen).
Shape (14-day winners: neighbor's lights 2289, star on top 'Mom needed ONE move' 2261, frozen car 1622):
Dad's confident 'EASY.' -> 3 escalating fails -> someone else does it in ONE move + twist -> loop.
Hook:   medium: Dad straining with a giant pickle jar, red face, shaking, sweat; the kid at the table with an empty
        fork, deadpan. "HNNNNNGH!!" + 'DAD vs THE PICKLE JAR:'
Beat 1: low-angle Dutch: #1 BARE HANDS  "Pickles? EASY." -> *HNNNGH...* (red arrows) -> "...NOPE." (kid bubble)
Beat 2: wide: #2 THE TOWEL  twist -> Dad spins round 2x *WHIRRR* -> dizzy stars "...DIZZY." (Mom bubble laughs)
Insert: macro: #3 THE SPOON  *TONK! TONK!* on the lid -> *BOING* the spoon bends "...the SPOON lost." (kid bubble)
Close-up (the one face shot): Dad "THIS JAR... IS GLUED!!" (shout)
Wide:   kid *sigh.* -> takes the jar -> one twist the OTHER way (green arrow) -> *POP!* -> "Lefty-loosey, Dad."
        PLOT TWIST: WRONG WAY, DAD.
Medium: Dad crunching a pickle "...I LOOSENED it for you." -> Mom walks in with a jam jar "Honey... can you open THIS?"
        -> Dad "EASY." -> hook loop."""
from eng3 import *
import doodle, sys, subprocess, random
import numpy as np, cv2
from doodle import INK, fl, ink, draw
from scenes6 import pop, sparkle, shake_at
from scenes32 import label, rect_r, face, rays
from scenes48 import label2
from scenes58 import sweat, twitch
import scenes144 as S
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
PICK = hx('5fa83a'); PICK_D = hx('3f7f24'); LIDC = hx('2fa05a'); JAM = hx('c8204a')
KID = S.KID
MOM = S.MOM
DAD = dict(doodle.DAD, shirt=hx('1f8bff'))
N = 660
KIDX = 1000
DADX = 1450
MOMX = 560

CAPS = {'p1': [[("DAD vs THE", OUT)], [("PICKLE JAR:", GREEN)]],
        'p2': [[("PLOT TWIST:", RED)], [("WRONG WAY, ", OUT), ("DAD.", GREEN)]]}
scenes13.CAPS = CAPS
card = _card13

world = S.world
fg_props = S.fg_props
kid = S.kid
mom = S.mom
stand = S.stand


def dadp(ctx, lf, eye='happy', mouth='smile', p=None, x=DADX, f_=-1, g=GND):
    br = breathe(lf, 1)
    q = dict(eye=blink(eye, lf, 1), mouth=mouth, torso=br['torso'], head=br['head'], lsh=14, lel=-10, rsh=14, rel=-10)
    q.update(p or {})
    return stand(ctx, DAD, x, 1.1, P(**q), f_, g)


HOLD = dict(rsh=75, rel=-55, lsh=75, lel=-55)


# ------------------------------------------------------------------ props
def jar(ctx, x, y, s=1.0, rot=0.0, lid_off=None, red=0.0, col=PICK, label_txt="PICKLES", lidcol=LIDC, n=5):
    """glass jar centred at (x, y); rot turns the lid ridges; lid_off=(dx, dy, ang) lifts the lid away"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    w, h = 230, 280
    rect_r(ctx, -w / 2, -h / 2, w, h, 46); setc(ctx, (0.93, 0.97, 0.8, 1)); ctx.fill_preserve(); ctx.save(); ctx.clip()
    setc(ctx, (0.84, 0.92, 0.55, 0.9)); ctx.rectangle(-w, -h / 2 + 30, 2 * w, h); ctx.fill()
    if col == PICK:
        for j in range(n):   # pickles standing in the brine
            px = -w * 0.36 + j * w * 0.18; py = 20 + 22 * ((j * 7) % 3)
            ctx.save(); ctx.translate(px, py); ctx.rotate(0.12 * ((j % 3) - 1))
            rect_r(ctx, -22, -105, 44, 210, 22); fl(ctx, col, 4)
            for b in range(5):
                ellipse(ctx, -8 + 14 * (b % 2), -80 + 38 * b, 5, 5); setc(ctx, PICK_D); ctx.fill()
            ctx.restore()
    else:
        setc(ctx, col); ctx.rectangle(-w, -h / 2 + 40, 2 * w, h); ctx.fill()
    ctx.restore()
    rect_r(ctx, -w / 2, -h / 2, w, h, 46); fl(ctx, (1, 1, 1, 0.0), 6)
    rect_r(ctx, -w / 2 + 22, -h / 2 + 30, 20, h - 90, 10); setc(ctx, (1, 1, 1, 0.55)); ctx.fill()   # glass shine
    rect_r(ctx, -w * 0.42, -10, w * 0.84, 90, 12); fl(ctx, hx('fff4d6'), 4)                              # label
    ctx.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(36)
    e = ctx.text_extents(label_txt); ctx.move_to(-e.x_advance / 2, 48); ctx.text_path(label_txt); setc(ctx, PICK_D if col == PICK else JAM); ctx.fill()
    # lid
    ctx.save()
    if lid_off:
        ctx.translate(lid_off[0], lid_off[1]); ctx.rotate(lid_off[2])
    rect_r(ctx, -w / 2 - 8, -h / 2 - 56, w + 16, 66, 14); fl(ctx, lidcol, 6)
    if red > 0:
        rect_r(ctx, -w / 2 - 8, -h / 2 - 56, w + 16, 66, 14); setc(ctx, (1, 0.2, 0.2, 0.35 * red)); ctx.fill()
    ctx.save(); rect_r(ctx, -w / 2 - 8, -h / 2 - 56, w + 16, 66, 14); ctx.clip()
    ph = (rot * 60) % 30
    for k_ in range(-10, 11):
        xx = k_ * 30 + ph
        ctx.move_to(xx, -h / 2 - 52); ctx.line_to(xx, -h / 2 + 6); setc(ctx, (0, 0, 0, 0.22)); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()
    ctx.restore()
    ctx.restore()


def turn_arrow(ctx, x, y, r, cw, col, lf, t=1.0):
    """curved arrow above a lid; cw=True clockwise (righty-tighty)"""
    if t <= 0:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(1, 0.38)
    a0, a1 = (math.pi * 1.1, math.pi * 1.9) if cw else (math.pi * 1.9, math.pi * 1.1)
    sw = 0.08 * math.sin(lf * 0.6)
    a0 += sw; a1 += sw
    ctx.new_path()
    if cw:
        ctx.arc(0, 0, r, a0, a1)
    else:
        ctx.arc_negative(0, 0, r, a0, a1)
    ctx.restore()
    setc(ctx, INK); ctx.set_line_width(26 * t); ctx.stroke_preserve(); setc(ctx, col); ctx.set_line_width(16 * t); ctx.stroke()
    ex, ey = x + r * math.cos(a1), y + 0.38 * r * math.sin(a1)
    d = 1 if cw else -1
    poly(ctx, [(ex + d * 36 * t, ey + 4), (ex - d * 10, ey - 28 * t), (ex - d * 10, ey + 32 * t)]); fl(ctx, col, 4)


def red_face(ctx, d, a):
    if a <= 0:
        return
    hx_, hy = d['head']; R = d['R']
    ellipse(ctx, hx_, hy + R * 0.1, R * 0.95, R * 0.85); setc(ctx, (1.0, 0.15, 0.2, 0.28 * a)); ctx.fill()


def towel(ctx, x, y, s=1.0, a=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    ctx.new_path(); ctx.move_to(-150, -70); ctx.curve_to(-50, -100, 50, -40, 150, -70); ctx.line_to(140, 60)
    ctx.curve_to(40, 90, -60, 30, -140, 60); ctx.close_path(); fl(ctx, WHITE, 5)
    for yy in (-30, 20):
        ctx.move_to(-145, yy); ctx.curve_to(-50, yy - 30, 50, yy + 30, 145, yy); setc(ctx, RED); ctx.set_line_width(10); ctx.stroke()
    ctx.restore()


def stars(ctx, x, y, lf, n=3, r=80):
    for j in range(n):
        a = lf * 0.25 + j * 2 * math.pi / n
        sparkle(ctx, x + r * math.cos(a), y + 0.4 * r * math.sin(a), 22, GOLD)


def metal_spoon(ctx, x, y, s, a, bend=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    ctx.new_path(); ctx.move_to(0, 0)
    ctx.curve_to(0, 150, 60 * bend, 300, 260 * bend, 420 - 120 * bend)
    setc(ctx, INK); ctx.set_line_width(46); ctx.stroke_preserve(); setc(ctx, hx('c9ced8')); ctx.set_line_width(34); ctx.stroke()
    ellipse(ctx, 0, -60, 62, 90); fl(ctx, hx('dfe3ea'), 6)
    ellipse(ctx, -16, -80, 16, 40); setc(ctx, (1, 1, 1, 0.8)); ctx.fill()
    ctx.restore()


def pickle(ctx, x, y, s, a):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    rect_r(ctx, -22, -100, 44, 200, 22); fl(ctx, PICK, 4)
    for b in range(5):
        ellipse(ctx, -8 + 14 * (b % 2), -76 + 38 * b, 5, 5); setc(ctx, PICK_D); ctx.fill()
    ctx.restore()


def blurred(ctx, cx, cy, z, lf):
    tmp = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    t = cairo.Context(tmp); cam(t, cx, cy, z, 0, 0, lf); world(t, lf); scenes84.table(t, plate=False)
    tmp.flush()
    a = np.ndarray((H, tmp.get_stride() // 4, 4), np.uint8, tmp.get_data())
    a[...] = cv2.GaussianBlur(a, (0, 0), 14); tmp.mark_dirty()
    ctx.set_source_surface(tmp, 0, 0); ctx.paint()


def jar_at(d, dy=30):
    return (d['front'][0] + d['back'][0]) / 2, (d['front'][1] + d['back'][1]) / 2 + dy


def strain_dad(ctx, lf, amp=1.0, x=DADX, eye='closed', mouth='shout', rot=0.0, cw=True, red=1.0, arrow=True):
    sh = 5 * math.sin(lf * 1.9) * amp
    d = dadp(ctx, lf, eye, mouth, x=x + sh, p=dict(HOLD, head=-4 + 3 * math.sin(lf * 2.1) * amp, torso=-4 + 2 * math.sin(lf * 1.7) * amp))
    red_face(ctx, d, red)
    jx, jy = jar_at(d)
    jar(ctx, jx + sh * 0.6, jy, 0.62, rot, red=red * 0.4)
    if arrow:
        turn_arrow(ctx, jx, jy - 125, 115, cw, RED if cw else GREEN, lf)
    sweat(ctx, d['head'][0] + d['R'] * 0.95, d['head'][1] - d['R'] * 0.4, lf, 0.9)
    return d


# ------------------------------------------------------------------ shot 1: hook
HOOKCAM = (1210, 1170, 0.97)


def hook_scene(ctx, lf):
    world(ctx, lf)
    k = kid(ctx, lf, 'flat' if int(lf / 20) % 2 == 0 else 'normal', 'flat', p=dict(rsh=60, rel=-90, lsh=30, lel=-60, head=4 + 3 * math.sin(lf * 0.5)), x=KIDX)
    scenes84.table(ctx, plate=False)
    # empty plate + fork waiting
    ellipse(ctx, KIDX + 40, TY - 10, 110, 26); fl(ctx, WHITE, 4)
    strain_dad(ctx, lf, 1.0, rot=0.6 * math.sin(lf * 0.9))
    return k


def s1(ctx, f, lf=None):
    lf = f if lf is None else lf
    z = HOOKCAM[2] + 0.05 * eio(pop(lf, 0, 60))
    cam_ = (HOOKCAM[0], HOOKCAM[1], z)
    ctx.save(); cam(ctx, *cam_, 0, shake_at(lf, [0], 6, 8), f)
    hook_scene(ctx, lf)
    ctx.restore()
    card(ctx, 'p1', f, -6 if lf == f else f - lf - 6)
    t = 1 if lf == f else pop(lf, 0, 3)
    label(ctx, "\"HNNNNNGH!!\"", 540, 1440, 150, RED, -0.03, t)
    return cam_


# ------------------------------------------------------------------ shot 2: low-angle Dutch - #1 BARE HANDS
TRY2, NOPE2 = 26, 62


def s2(ctx, f):
    c = f - 60   # 0..89
    cam_ = (1360, 1170, 1.18 + 0.04 * c / 90)
    ctx.save(); cam(ctx, *cam_, -6, shake_at(c, [TRY2, NOPE2], 5, 6), f, sy=H / 2 + 80)
    world(ctx, c)
    kid(ctx, c, 'flat', 'flat', x=KIDX)
    scenes84.table(ctx, plate=False)
    if c < TRY2:   # smug, jar held up like a trophy
        u = spring(c, 2, 7)
        d = dadp(ctx, c, 'smug', 'grin', p=dict(rsh=lerp(14, 150, u), rel=lerp(-10, -60, u), lsh=30, lel=-30, head=-6))
        jar(ctx, d['front'][0], d['front'][1] - 90, 0.55, 0)
        sparkle(ctx, d['head'][0] + d['R'] * 1.2, d['head'][1] - d['R'] * 0.9, 20 + 5 * math.sin(c * 0.6), GOLD)
    elif c < NOPE2:
        strain_dad(ctx, c, 1.0 + (c - TRY2) / 30, rot=0.8 * math.sin(c * 0.9), red=clamp((c - TRY2) / 20))
    else:
        d = dadp(ctx, c, 'sad', 'wavy', p=dict(HOLD, head=8, torso=6))
        red_face(ctx, d, 0.6)
        jx, jy = jar_at(d); jar(ctx, jx, jy + 20, 0.62, 0)
    ctx.restore()
    if c >= NOPE2:
        life.react_bubble(ctx, KID, P(eye='flat', mouth='flat', head=3 * math.sin(c * 0.4)), c, NOPE2 + 2, x=860, y=620, r=105, ring=ORANGE)
    label(ctx, "#1: BARE HANDS", 540, 340, 92, WHITE, 0.03, pop(c, 0, 4))
    if c < TRY2:
        label2(ctx, "\"Pickles?", "EASY.\"", WHITE, pop(c, 3, 6), 130, col2=GOLD, y=1430)
    elif c < NOPE2:
        label(ctx, "*HNNNNGH...*", 540, 1440, 140, RED, -0.03, pop(c, TRY2, TRY2 + 3))
    else:
        label(ctx, "\"...NOPE.\"", 540, 1440, 150, WHITE, 0.03, pop(c, NOPE2, NOPE2 + 3))
    return cam_


# ------------------------------------------------------------------ shot 3: wide - #2 THE TOWEL (Dad spins)
SPIN3, DIZZY3 = 22, 58


def s3(ctx, f):
    c = f - 150   # 0..89
    cam_ = (1210, 1130, 0.86 + 0.03 * c / 90)
    ctx.save(); cam(ctx, *cam_, 2, shake_at(c, [DIZZY3], 5, 6), f)
    world(ctx, c)
    kid(ctx, c, 'happy' if c >= DIZZY3 else 'normal', 'grin' if c >= DIZZY3 else 'o', x=KIDX)
    scenes84.table(ctx, plate=False)
    if c < SPIN3:
        d = strain_dad(ctx, c, 1.0, eye='glare', mouth='shout', rot=0.5 * math.sin(c), red=0.5, arrow=False)
        jx, jy = jar_at(d); towel(ctx, jx, jy - 120, 0.7, 0.1 * math.sin(c * 1.5))
    elif c < DIZZY3:   # the jar stays put, DAD spins round instead
        u = (c - SPIN3) / (DIZZY3 - SPIN3)
        ang = u * 4 * math.pi
        sx = math.cos(ang)
        ctx.save(); ctx.translate(DADX, 0); ctx.scale(sx if abs(sx) > 0.08 else 0.08, 1); ctx.translate(-DADX, 0)
        d = dadp(ctx, c, 'shock', 'o', p=dict(HOLD, head=6 * math.sin(c)))
        jx, jy = jar_at(d); jar(ctx, jx, jy, 0.62, 0); towel(ctx, jx, jy - 120, 0.7, 0.4)
        ctx.restore()
        for j in range(3):   # spin lines
            ctx.new_path(); ctx.arc(DADX, GND - 300 - 120 * j, 220, math.pi * (0.1 + 0.3 * j + c * 0.3), math.pi * (0.7 + 0.3 * j + c * 0.3))
            setc(ctx, (1, 1, 1, 0.8)); ctx.set_line_width(10); ctx.stroke()
    else:
        wob = math.sin(c * 0.5)
        d = dadp(ctx, c, 'dizzy' if False else 'closed', 'wavy', p=dict(HOLD, head=10 * wob, torso=8 * wob), x=DADX + 20 * wob)
        jx, jy = jar_at(d); jar(ctx, jx, jy, 0.62, 0); towel(ctx, jx - 40, jy + 120, 0.6, 1.2)
        stars(ctx, d['head'][0], d['head'][1] - d['R'] * 1.15, c)
    ctx.restore()
    if c >= DIZZY3:
        life.react_bubble(ctx, MOM, P(eye='happy', mouth='grin', lsh=150, lel=-60, head=4 * math.sin(c * 0.8)), c, DIZZY3 + 2, x=850, y=620, r=105, ring=PURPLE)
    label(ctx, "#2: THE TOWEL", 540, 340, 96, WHITE, -0.03, pop(c, 0, 4))
    if c < SPIN3:
        label(ctx, "*twiiist...*", 540, 1440, 140, WHITE, 0.03, pop(c, 3, 6))
    elif c < DIZZY3:
        label(ctx, "*WHIRRRRR!*", 540, 1440, 150, CYAN, -0.03, pop(c, SPIN3, SPIN3 + 3))
    else:
        label(ctx, "\"...DIZZY.\"", 540, 1440, 150, GOLD, 0.03, pop(c, DIZZY3, DIZZY3 + 3))
    return cam_


# ------------------------------------------------------------------ shot 4: macro insert - #3 THE SPOON
HIT4A, HIT4B, BEND4 = 14, 30, 48


def s4(ctx, f):
    c = f - 240   # 0..79
    blurred(ctx, 1300, 1150, 1.9, c)
    ctx.save(); cam(ctx, 540, 960, 1.0 + 0.04 * c / 80, 3, shake_at(c, [HIT4A, HIT4B, BEND4], 7, 6), f)
    jar(ctx, 540, 1250, 2.6, 0.2 * (c >= BEND4))
    # the spoon swings down onto the lid
    def swing(t0):
        u = clamp((c - (t0 - 8)) / 8)
        return -0.9 + 0.9 * u * u
    if c < HIT4B:
        a = swing(HIT4A) if c < HIT4A + 4 else (-0.4 * clamp((c - HIT4A - 4) / 6) if c < HIT4B - 8 else swing(HIT4B))
    else:
        a = swing(BEND4) if c < BEND4 else 0.0
    bend = spring(c, BEND4, 8) if c >= BEND4 else 0.0
    metal_spoon(ctx, 760, 760, 1.0, math.pi + 0.5 + a, bend)
    for t0 in (HIT4A, HIT4B, BEND4):
        u = pop(c, t0, t0 + 4)
        if u > 0 and c < t0 + 12:
            rays(ctx, 600, 880, 60, 170, u, YEL, 0.5)
    ctx.restore()
    if c >= BEND4 + 6:
        life.react_bubble(ctx, KID, P(eye='flat', mouth='flat', head=2 * math.sin(c * 0.5)), c, BEND4 + 8, x=220, y=620, r=105, ring=ORANGE)
    label(ctx, "#3: THE SPOON", 540, 340, 96, WHITE, 0.03, pop(c, 0, 4))
    if c < HIT4B:
        label(ctx, "*TONK!*", 540, 1520, 170, GOLD, -0.03, pop(c, HIT4A, HIT4A + 3))
    elif c < BEND4:
        label(ctx, "*TONK!!*", 540, 1520, 180, ORANGE, 0.03, pop(c, HIT4B, HIT4B + 3))
    else:
        label(ctx, "*BOI-OI-OING*", 540, 1520, 130, CYAN, -0.03, pop(c, BEND4, BEND4 + 3))
    return (540, 960, 1.0)


# ------------------------------------------------------------------ shot 5: close-up - Dad loses it
SHOUT5 = 8


def s5(ctx, f):
    c = f - 320   # 0..69
    blurred(ctx, 1500, 1100, 1.8, c)
    ctx.save(); cam(ctx, 540, 960, 1.02 + 0.06 * c / 70, 0, shake_at(c, [SHOUT5], 8, 10), f)
    sh = c >= SHOUT5
    rect_r(ctx, 540 - 50, 1080, 100, 140, 20); fl(ctx, DAD['skin'], 6)
    rect_r(ctx, 540 - 320, 1180, 640, 1000, 220); fl(ctx, DAD['shirt'], 7)
    hd = 5 * math.sin(c * 1.4) if sh else 0
    face(ctx, DAD, P(eye='glare' if sh else 'sad', mouth='shout' if sh else 'wavy', head=hd), 540, 960, 205, 0, -1)
    ellipse(ctx, 540, 990, 190, 170); setc(ctx, (1.0, 0.15, 0.2, 0.22 + 0.08 * math.sin(c * 0.8) if sh else 0.12)); ctx.fill()
    jar(ctx, 820, 1190, 0.9, 0.0)
    ctx.restore()
    if sh:
        twitch(ctx, 330, 720, c, 1.3)
        sweat(ctx, 780, 760, c, 1.3)
    if c < SHOUT5:
        label(ctx, "*pant... pant...*", 540, 1460, 110, WHITE, 0.03, pop(c, 1, 4))
    else:
        label2(ctx, "\"THIS JAR...", "IS GLUED!!\"", WHITE, pop(c, SHOUT5, SHOUT5 + 3), 132, col2=RED, y=1440)
    return (540, 960, 1.0)


# ------------------------------------------------------------------ shot 6: wide - the kid, ONE twist (twist)
SIGH6, TAKE6, TWIST6, POP6, LEFT6, CARD6 = 2, 20, 36, 50, 66, 74


def s6(ctx, f):
    c = f - 390   # 0..124
    cam_ = (1220, 1160, 0.92 + 0.05 * eio(clamp((c - TWIST6) / 20)))
    ctx.save(); cam(ctx, *cam_, 0, shake_at(c, [POP6], 6, 7), f)
    world(ctx, c)
    have = c >= TAKE6
    k = kid(ctx, c, 'flat' if c < POP6 else 'smug', 'flat' if c < POP6 else 'smile',
            p=dict(rsh=100, rel=-40, lsh=100, lel=-40, head=-4) if have else dict(rsh=60, rel=-90, lsh=30, lel=-60, head=6), x=KIDX)
    scenes84.table(ctx, plate=False)
    if have:
        jx, jy = jar_at(k, -10)
        rot = -0.8 * eio(clamp((c - TWIST6) / 12))
        lid = None
        if c >= POP6:
            u = clamp((c - POP6) / 14)
            lid = (60 * u, -300 * math.sin(math.pi * u * 0.9) - 40 * u, 2.5 * u)
        jar(ctx, jx, jy, 0.5, rot, lid)
        if TWIST6 - 4 <= c < POP6 + 6:
            turn_arrow(ctx, jx, jy - 110, 110, False, GREEN, c, pop(c, TWIST6 - 4, TWIST6))
        if c >= POP6:
            rays(ctx, jx, jy - 100, 40, 160, pop(c, POP6, POP6 + 4), YEL, 0.5)
            sparkle(ctx, jx + 90, jy - 160, 18 + 5 * math.sin(c * 0.7), GREEN)
    # Dad, flopped over the end of the table, then gaping
    gape = c >= POP6 + 2
    d = dadp(ctx, c, 'shock' if gape else 'sad', 'o' if gape else 'wavy',
             p=dict(rsh=20, rel=-10, lsh=20, lel=-10, head=-8 if gape else 10, torso=-6 if gape else 10), x=DADX - 20)
    if c < TAKE6:   # Dad hands it over
        u = clamp(c / TAKE6)
        jar(ctx, lerp(DADX - 60, KIDX + 140, eio(u)), TY - 200 - 80 * math.sin(math.pi * u), 0.5, 0)
    ctx.restore()
    if c >= CARD6:
        card(ctx, 'p2', c, CARD6)
    if c < TAKE6:
        label(ctx, "*sigh.*", 540, 1440, 140, WHITE, -0.03, pop(c, SIGH6, SIGH6 + 3))
    elif c < POP6:
        label(ctx, "*twist...*", 540, 1440, 140, GREEN, 0.03, pop(c, TWIST6 - 4, TWIST6))
    elif c < LEFT6:
        label(ctx, "*POP!*", 540, 1440, 190, GOLD, -0.03, pop(c, POP6, POP6 + 3))
    else:
        label2(ctx, "\"Lefty-loosey,", "Dad.\"", WHITE, pop(c, LEFT6, LEFT6 + 3), 116, col2=GREEN, y=1430)
    return cam_


# ------------------------------------------------------------------ shot 7: medium - "I loosened it" -> Mom's jam jar
CRUNCH7, LOOSE7, MOMIN7, ASK7, EASY7 = 2, 18, 40, 50, 76


def s7(ctx, f):
    c = f - 515   # 0..99
    cam_ = (1060, 1160, 0.95 + 0.03 * c / 100)
    ctx.save(); cam(ctx, *cam_, 2, shake_at(c, [EASY7], 5, 6), f)
    world(ctx, c)
    k = kid(ctx, c, 'flat', 'flat', p=dict(rsh=40, rel=-60, lsh=40, lel=-60, head=6), x=KIDX)
    scenes84.table(ctx, plate=False)
    jar(ctx, KIDX + 150, TY - 90, 0.42, 0, n=3)
    easy = c >= EASY7
    d = dadp(ctx, c, 'smug' if c < ASK7 else ('happy' if easy else 'shock'), 'grin' if easy else ('smile' if c < ASK7 else 'o'),
             p=dict(rsh=150 if c < ASK7 else lerp(150, 100, spring(c, ASK7, 7)), rel=-150 if c < ASK7 else -40, lsh=30, lel=-30, head=-4 + 3 * math.sin(c * 0.7)), x=DADX - 40)
    if c < ASK7:   # crunching a pickle
        hx_, hy = d['head']; R = d['R']
        pickle(ctx, hx_ - R * 0.75, hy + R * 0.45, 0.55, 1.3)
    # Mom walks in from the left with a jam jar
    u = eio(clamp((c - MOMIN7) / 14))
    walk = 18 * math.sin(c * 0.6) * (1 - clamp((c - MOMIN7 - 14) / 4))
    m = mom(ctx, c, 'happy', 'smile', p=dict(rsh=110, rel=-30, lsh=20, lel=-20, lhip=walk, rhip=-walk), x=lerp(200, 640, u), f_=1)
    jar(ctx, m['front'][0] + 40, m['front'][1] - 60, 0.42, 0, col=JAM, label_txt="JAM", lidcol=hx('ff8a1f'))
    ctx.restore()
    card(ctx, 'p2', 100, 0, 30)
    if c >= LOOSE7 and c < MOMIN7:
        life.react_bubble(ctx, KID, P(eye='flat', mouth='flat', head=3 * math.sin(c * 0.5)), c, LOOSE7 + 2, x=860, y=620, r=105, ring=ORANGE)
    if c < LOOSE7:
        label(ctx, "*CRUNCH!*", 540, 1440, 170, GREEN, 0.03, pop(c, CRUNCH7, CRUNCH7 + 3))
    elif c < ASK7:
        label2(ctx, "\"I LOOSENED it", "for you.\"", WHITE, pop(c, LOOSE7, LOOSE7 + 3), 112, col2=GOLD, y=1430)
    elif c < EASY7:
        label2(ctx, "MOM: \"Honey... can", "you open THIS?\"", WHITE, pop(c, ASK7, ASK7 + 3), 100, col2=PINK, y=1430)
    else:
        label(ctx, "\"EASY.\"", 540, 1440, 170, GOLD, -0.03, pop(c, EASY7, EASY7 + 3))
    return cam_


def s_loop(ctx, f):
    return s1(ctx, f, f - 615 + 2)


SHOTS = [(0, s1), (60, s2), (150, s3), (240, s4), (320, s5), (390, s6), (515, s7), (615, s_loop)]
CUTS = [60, 150, 240, 320, 390, 515, 615]
FG = (s1, s3, s6, s7, s_loop)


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
