"""'KID vs BRUSSELS SPROUTS'. Original, general-audience comedy short, 22s (cosy winter-evening kitchen).
Shape (winners in the good slots: 'Can't wake up for school... but SATURDAY' 1942, 'We ONLY need milk' 1790,
'Mom hid the presents' 1000): parent's confident plan -> 3 escalating fails -> twist reversal (reverse psychology).
Hook:   kitchen medium shot: Mom flying a fork with ONE sprout like an airplane, kid at the table, lips clamped, head
        shaking. "JUST ONE BITE!!" + caption 'KID vs BRUSSELS SPROUTS:'
Beat 1: low-angle Dutch: #1 THE SMOOTHIE *BZZZZ!* "It's STRAWBERRY!" -> *sniff sniff* -> "...SPROUT."
Beat 2: wider medium: #2 THE MAC & CHEESE -> *pik! pik! pik!* every sprout picked out -> "FOUND THEM." (Dad bubble laughs)
Insert: macro: #3 THE CHOCOLATE - a chocolate-dipped sprout "It's CANDY!" -> *CHOMP!* green inside -> "...GREEN."
Wide:   *PTOOO!* the sprout flies across the kitchen into the cat bed *boing!* (cat '!')
Close-up (the one face shot): Mom "FINE." -> sly grin "...unless."
Medium: Mom plonks the bowl at the other end of the table + sticky note *slap!* "These are DAD'S." "Do NOT touch."
        -> walks out -> kid squints -> *scoot scoot*
Twist:  wide: kid stuffing his face *CRUNCH CRUNCH* "MMM!!" empty bowl; Mom peeking from the doorway.
        PLOT TWIST: THEY WERE NEVER DAD'S. Mom: "Works EVERY time." -> hook loop."""
from eng3 import *
import doodle, sys, subprocess, random
import numpy as np, cv2
from doodle import INK, fl, ink, draw
from scenes6 import pop, sparkle, shake_at
from scenes32 import label, rect_r, face, rays
from scenes48 import label2
from scenes58 import sweat, twitch
import scenes129 as S129
import scenes137 as S137
import scenes84
from scenes84 import FLOOR, GND, TX0, TX1, TY
import scenes13
from scenes13 import card as _card13
import life
from life import blink, spring, breathe

_F = S137._F
cam = S137.cam
eio = S137.eio

RED = hx('ff3b5c'); PINK = hx('ff5fa8'); ORANGE = hx('ff8a1f'); PURPLE = hx('8a3cff'); GREEN = hx('22b45a')
BLUE = hx('1f8bff'); YEL = hx('fff27a'); GOLD = hx('ffc93c'); WHITE = (1, 1, 1); CYAN = hx('7fe3ff'); MINT = hx('3fd6a0')
SPR = hx('8fd14f'); SPR_D = hx('4f9a2a'); CHOC = hx('6b3a1f')
KID = dict(doodle.BOY, hood=False, shades=False, shirt=hx('ff8a1f'), pants=hx('3d7bff'), shoes=hx('ffc93c'))
MOM = dict(doodle.MOM_G, shirt=hx('1f8bff'), pants=hx('2f4a8a'), shoes=hx('ff5fa8'))
DAD = dict(doodle.DAD)
N = 660
KM, KK = 1.08, 0.94
MOMX, KIDX = 640, 1210
PLATEX = 1090

CAPS = {'p1': [[("KID vs", OUT)], [("BRUSSELS SPROUTS:", GREEN)]],
        'p2': [[("PLOT TWIST:", RED)], [("THEY WERE NEVER ", OUT), ("DAD'S.", BLUE)]]}
scenes13.CAPS = CAPS
card = _card13


# ------------------------------------------------------------------ props
def sprout(ctx, x, y, r=26, a=0.0, choc=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a)
    ellipse(ctx, 0, 0, r, r * 0.94); fl(ctx, SPR if not choc else CHOC, max(2.5, r * 0.12))
    if not choc:
        for sd in (-1, 1):
            ctx.new_path(); ctx.move_to(sd * r * 0.15, -r * 0.9); ctx.curve_to(sd * r * 0.9, -r * 0.5, sd * r * 0.8, r * 0.4, sd * r * 0.2, r * 0.9)
            setc(ctx, SPR_D); ctx.set_line_width(max(2, r * 0.1)); ctx.stroke()
        ctx.new_path(); ctx.move_to(0, -r * 0.9); ctx.line_to(0, r * 0.5); setc(ctx, SPR_D); ctx.set_line_width(max(2, r * 0.08)); ctx.stroke()
    ellipse(ctx, -r * 0.35, -r * 0.4, r * 0.22, r * 0.14, -0.6); setc(ctx, (1, 1, 1, 0.6)); ctx.fill()
    ctx.restore()


def plate(ctx, x, y, n=6, lf=0, steam=True, s=1.0):
    ellipse(ctx, x, y, 120 * s, 30 * s); fl(ctx, WHITE, 5)
    ellipse(ctx, x, y - 2, 86 * s, 18 * s); setc(ctx, hx('e8f4ff')); ctx.fill()
    pos = [(-50, -14), (-10, -18), (30, -14), (-30, -38), (10, -40), (-8, -62)]
    for j in range(min(n, 6)):
        sprout(ctx, x + pos[j][0] * s, y + pos[j][1] * s, 24 * s, 0.3 * j)
    if steam:
        for j in range(3):
            ph = (lf * 0.035 + j / 3) % 1
            ellipse(ctx, x - 40 * s + 40 * j * s + 14 * math.sin(ph * 6 + j), y - 90 * s - 160 * ph * s, (14 + 20 * ph) * s, (10 + 14 * ph) * s)
            setc(ctx, (1, 1, 1, 0.5 * (1 - ph))); ctx.fill()


def fork(ctx, x0, y0, x1, y1, load=True, choc=False, r=22):
    ctx.new_path(); ctx.move_to(x0, y0); ctx.line_to(x1, y1); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    setc(ctx, INK); ctx.set_line_width(16); ctx.stroke_preserve(); setc(ctx, hx('c9d2e0')); ctx.set_line_width(9); ctx.stroke()
    a = math.atan2(y1 - y0, x1 - x0)
    ctx.save(); ctx.translate(x1, y1); ctx.rotate(a)
    for t in (-10, 0, 10):
        ctx.move_to(0, t * 0.6); ctx.line_to(30, t)
    setc(ctx, INK); ctx.set_line_width(7); ctx.stroke_preserve(); setc(ctx, hx('c9d2e0')); ctx.set_line_width(3.5); ctx.stroke()
    ctx.restore()
    if load:
        sprout(ctx, x1 + math.cos(a) * 40, y1 + math.sin(a) * 40, r, 0.4, choc)


def blender(ctx, x, y, lf, on=0.0, fill=0.8):
    jig = 4 * on * math.sin(lf * 2.7)
    ctx.save(); ctx.translate(x + jig, y)
    rect_r(ctx, -70, -80, 140, 80, 18); fl(ctx, RED, 5)
    ellipse(ctx, 0, -40, 16, 16); fl(ctx, WHITE, 3)
    poly(ctx, [(-58, -80), (58, -80), (74, -330), (-74, -330)]); fl(ctx, (0.85, 0.95, 1.0), 5)
    ctx.save(); poly(ctx, [(-56, -82), (56, -82), (72, -328), (-72, -328)]); ctx.clip()
    lvl = -82 - 230 * fill
    ctx.rectangle(-80, lvl, 160, 400); setc(ctx, hx('7fcf52')); ctx.fill()
    if on:
        for j in range(4):
            ctx.new_path(); ctx.arc(0, lvl + 60 + 40 * j, 50 - 8 * j, lf * 0.9 + j, lf * 0.9 + j + 3.5)
            setc(ctx, (1, 1, 1, 0.6)); ctx.set_line_width(6); ctx.stroke()
    ctx.restore()
    rect_r(ctx, -80, -352, 160, 28, 10); fl(ctx, hx('3a3a4e'), 4)
    ctx.restore()


def cup(ctx, x, y, s=1.0, a=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    poly(ctx, [(-46, 0), (46, 0), (58, -170), (-58, -170)]); fl(ctx, (0.85, 0.95, 1.0), 5)
    ctx.save(); poly(ctx, [(-44, -2), (44, -2), (55, -150), (-55, -150)]); ctx.clip()
    ctx.rectangle(-60, -150, 120, 160); setc(ctx, hx('7fcf52')); ctx.fill()
    ctx.restore()
    ctx.move_to(20, -200); ctx.line_to(30, -120); setc(ctx, INK); ctx.set_line_width(14); ctx.stroke()
    ctx.move_to(20, -200); ctx.line_to(30, -120); setc(ctx, PINK); ctx.set_line_width(8); ctx.stroke()
    # strawberry on the rim (the lie)
    ctx.new_path(); ctx.move_to(-62, -176); ctx.curve_to(-90, -176, -84, -120, -50, -110); ctx.curve_to(-20, -120, -20, -176, -44, -176); ctx.close_path()
    fl(ctx, RED, 4)
    poly(ctx, [(-66, -184), (-54, -172), (-40, -186), (-50, -168)]); fl(ctx, GREEN, 3)
    ctx.restore()


def mac_bowl(ctx, x, y, lf, picked=0, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rnd = random.Random(7)
    ctx.new_path(); ctx.arc(0, -70, 120, 0.15, math.pi - 0.15); ctx.close_path()
    # mac pile
    ctx.save(); ellipse(ctx, 0, -70, 116, 70); ctx.clip()
    ctx.rectangle(-130, -150, 260, 140); setc(ctx, hx('ffd23f')); ctx.fill()
    for k in range(26):
        mx, my = rnd.uniform(-100, 100), rnd.uniform(-130, -60)
        ctx.new_path(); ctx.arc(mx, my, 12, 0.3, 2.6); setc(ctx, hx('f0a81c')); ctx.set_line_width(6); ctx.stroke()
    hid = [(-60, -100), (20, -118), (60, -84), (-20, -80), (-70, -70), (40, -130)]
    for j, (hx_, hy) in enumerate(hid):
        if j >= picked:
            sprout(ctx, hx_, hy + 18, 20, j)   # half-hidden green balls
    ctx.restore()
    ctx.new_path(); ctx.arc(0, -70, 128, 0.05, math.pi - 0.05); ctx.close_path(); fl(ctx, hx('5fb8ff'), 6)
    ellipse(ctx, 0, -70, 128, 22); ink(ctx, 5); ctx.stroke()
    ctx.restore()


def bowl(ctx, x, y, n=6, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    pos = [(-50, -96), (0, -104), (50, -96), (-26, -126), (26, -126), (0, -150)]
    for j in range(n):
        sprout(ctx, pos[j][0], pos[j][1], 26, j)
    ctx.new_path(); ctx.arc(0, -90, 100, 0.1, math.pi - 0.1); ctx.close_path(); fl(ctx, hx('ff9fc4'), 6)
    ellipse(ctx, 0, -86, 100, 16); ink(ctx, 4); ctx.stroke()
    ctx.restore()


def note(ctx, x, y, a=-0.08, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    ctx.rectangle(-104, -84, 216, 176); setc(ctx, (0, 0, 0, 0.25)); ctx.fill()
    ctx.rectangle(-110, -90, 216, 176); fl(ctx, YEL, 5)
    text(ctx, "DAD'S!", -2, -18, 54, RED, ow=0)
    text(ctx, "DON'T", -2, 34, 38, hx('3a2a2a'), ow=0)
    text(ctx, "TOUCH!", -2, 72, 38, hx('3a2a2a'), ow=0)
    ctx.restore()


# ------------------------------------------------------------------ set
def world(ctx, lf, cat_alarm=0.0):
    S129.world(ctx, lf)
    S137.cat_tail(ctx, lf)
    life.light_shaft(ctx, [(560, FLOOR + 10), (860, FLOOR + 10), (1080, FLOOR + 330), (660, FLOOR + 330)], 0.16)
    for j in range(11):   # fairy-light garland over the window
        t = j / 10
        bx = 40 + 560 * t; by = 520 + 60 * math.sin(math.pi * t)
        on = (int(lf / 8) + j) % 3 != 0
        ellipse(ctx, bx, by, 10, 13); fl(ctx, (RED, GOLD, CYAN, GREEN)[j % 4] if on else hx('8a8a8a'), 3)
    if cat_alarm > 0:
        text(ctx, "!", 520, FLOOR - 70 - 20 * cat_alarm, 80, RED, ow=8)


fg_props = S137.fg_props


def blurred_world(ctx, cx, cy, z, lf):
    tmp = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    t = cairo.Context(tmp); cam(t, cx, cy, z, 0, 0, lf); world(t, lf); scenes84.table(t, plate=False); plate(t, PLATEX, TY - 6, 6, lf)
    tmp.flush()
    a = np.ndarray((H, tmp.get_stride() // 4, 4), np.uint8, tmp.get_data())
    a[...] = cv2.GaussianBlur(a, (0, 0), 14); tmp.mark_dirty()
    ctx.set_source_surface(tmp, 0, 0); ctx.paint()


# ------------------------------------------------------------------ people
def stand(ctx, ch, x, k, p, f_=1, g=GND):
    p = dict(p); p['head'] = p.get('head', 0) + 1.5 * math.sin(_F[0] * 0.11 + x * 0.013)
    return draw(ctx, x, g - 186 * k, k, f_, ch, p)


def kid(ctx, lf, eye='normal', mouth='smile', p=None, x=KIDX, f_=-1):
    br = breathe(lf, 2)
    q = dict(eye=blink(eye, lf, 2), mouth=mouth, torso=br['torso'], head=br['head'] - 3, lsh=30, lel=-60, rsh=70, rel=-60)
    q.update(p or {})
    return stand(ctx, KID, x, KK, P(**q), f_, GND - 150)


def mom(ctx, lf, eye='happy', mouth='smile', p=None, x=MOMX, f_=1):
    br = breathe(lf, 4)
    q = dict(eye=blink(eye, lf, 4), mouth=mouth, torso=br['torso'], head=br['head'] - 2, lsh=14, lel=-20, rsh=40, rel=-30)
    q.update(p or {})
    return stand(ctx, MOM, x, KM, P(**q), f_)


def refuse(ctx, lf, x=KIDX, eye='glare'):
    """lips clamped, head shaking"""
    sh = 12 * math.sin(lf * 0.9)
    return kid(ctx, lf, eye, 'flat', x=x, p=dict(head=-3 + sh, lsh=60, lel=-110, rsh=60, rel=-110))


# ------------------------------------------------------------------ shot 1: hook
def hook_scene(ctx, lf):
    world(ctx, lf)
    m = mom(ctx, lf, 'happy', 'grin', p=dict(rsh=95, rel=-10, lsh=20, lel=-30, torso=6))
    d = refuse(ctx, lf)
    scenes84.table(ctx, plate=False)
    plate(ctx, PLATEX, TY - 6, 5, lf)
    # airplane fork: circling toward the clamped mouth
    a = lf * 0.32
    tx = d['head'][0] - d['R'] * 1.5 + 55 * math.cos(a); ty = d['head'][1] + d['R'] * 0.3 + 40 * math.sin(a)
    hx0, hy0 = m['front']
    fork(ctx, hx0, hy0, tx - 40, ty, True)
    for j in range(3):   # zoom swooshes behind the 'plane'
        ctx.new_path(); ctx.arc(tx - 40, ty, 70 + 18 * j, a + 2.4, a + 3.4); setc(ctx, (1, 1, 1, 0.8)); ctx.set_line_width(6); ctx.stroke()
    for sd in (-1, 1):   # head-shake marks
        ctx.new_path(); ctx.arc(d['head'][0], d['head'][1], d['R'] * 1.3, -math.pi / 2 + sd * 0.9 - 0.25, -math.pi / 2 + sd * 0.9 + 0.25)
        setc(ctx, WHITE); ctx.set_line_width(7); ctx.stroke()
    return d


HOOKCAM = (940, 1190, 1.12)


def s1(ctx, f, lf=None):
    lf = f if lf is None else lf
    z = HOOKCAM[2] + 0.04 * eio(pop(lf, 0, 60))
    cam_ = (HOOKCAM[0], HOOKCAM[1], z)
    ctx.save(); cam(ctx, *cam_, 0, shake_at(lf, [0], 5, 8), f)
    hook_scene(ctx, lf)
    ctx.restore()
    card(ctx, 'p1', f, -6 if lf == f else f - lf - 6)
    t = 1 if lf == f else pop(lf, 0, 3)
    label2(ctx, "\"JUST ONE", "BITE!!\"", WHITE, t, 130, col2=GOLD, y=1420)
    return cam_


# ------------------------------------------------------------------ shot 2: low-angle Dutch - #1 THE SMOOTHIE
BZ2, CUP2, SNIFF2, SPR2 = 4, 30, 46, 64


def s2(ctx, f):
    c = f - 60   # 0..89
    cam_ = (960, 1230, 1.22 + 0.04 * c / 90)
    ctx.save(); cam(ctx, *cam_, -5, shake_at(c, [SPR2], 7, 8), f, sy=H / 2 + 60)
    world(ctx, c)
    if c < CUP2:
        m = mom(ctx, c, 'happy', 'grin', x=MOMX + 100, p=dict(rsh=70, rel=-60, lsh=60, lel=-40))
    else:
        m = mom(ctx, c, 'happy' if c < SPR2 else 'shock', 'grin' if c < SPR2 else 'o', x=MOMX + 100, p=dict(rsh=40, rel=-20, lsh=14, lel=-20))
    if c < SNIFF2:
        d = kid(ctx, c, 'shock' if c < CUP2 else 'smug', 'o' if c < CUP2 else 'flat')
    elif c < SPR2:
        d = kid(ctx, c, 'closed', 'flat', p=dict(head=-3 + 6 * math.sin(c * 1.2), torso=-8))
    else:
        u = spring(c, SPR2, 6)
        d = kid(ctx, c, 'glare', 'frown', p=dict(rsh=lerp(70, 100, u), rel=lerp(-60, 0, u), torso=4))
    scenes84.table(ctx, plate=False)
    plate(ctx, PLATEX + 90, TY - 6, 5, c, steam=False, s=0.8)
    if c < CUP2:
        blender(ctx, 930, TY - 4, c, 1.0)
    else:
        blender(ctx, 920, TY - 4, c, 0.0, 0.35)
        slide = 120 * eio(clamp((c - SPR2) / 8)) if c >= SPR2 else 0
        cup(ctx, 1070 - slide, TY - 4, 0.9, -0.15 * clamp((c - SPR2) / 8))
    if SNIFF2 <= c < SPR2:   # sniff lines
        for j in range(3):
            ph = (c * 0.08 + j / 3) % 1
            ctx.new_path(); ctx.move_to(1070 + 40 * ph, TY - 200 - 80 * ph); ctx.line_to(d['head'][0] - d['R'] * 0.9, d['head'][1] + d['R'] * 0.2 + 10 * j)
            setc(ctx, (0.5, 0.85, 0.35, 0.8 * (1 - ph))); ctx.set_line_width(7); ctx.stroke()
    ctx.restore()
    label(ctx, "#1: THE SMOOTHIE", 540, 340, 96, WHITE, 0.03, pop(c, 0, 4))
    if c < CUP2:
        label(ctx, "*BZZZZZZ!*", 540, 1440, 150, MINT, -0.03, pop(c, BZ2, BZ2 + 3))
    elif c < SNIFF2:
        label(ctx, "\"It's STRAWBERRY!\"", 540, 1440, 120, PINK, 0.03, pop(c, CUP2, CUP2 + 3))
    elif c < SPR2:
        label(ctx, "*sniff... sniff...*", 540, 1440, 120, WHITE, -0.03, pop(c, SNIFF2, SNIFF2 + 3))
    else:
        label(ctx, "\"...SPROUT.\"", 540, 1440, 160, GREEN, 0.03, pop(c, SPR2, SPR2 + 3))
    return cam_


# ------------------------------------------------------------------ shot 3: wider medium - #2 THE MAC & CHEESE
PIK3, FOUND3 = 22, 62


def s3(ctx, f):
    c = f - 150   # 0..84
    cam_ = (1010, 1170, 0.98 + 0.05 * eio(c / 85))
    ctx.save(); cam(ctx, *cam_, 0, 0, f)
    world(ctx, c)
    m = mom(ctx, c, 'happy' if c < PIK3 else ('normal' if c < FOUND3 else 'shock'), 'grin' if c < PIK3 else ('flat' if c < FOUND3 else 'o'),
            x=MOMX + 20, p=dict(rsh=60 if c < PIK3 else 20, rel=-40, lsh=20, lel=-20))
    if c >= FOUND3:
        twitch(ctx, m['head'][0] + m['R'] * 0.7, m['head'][1] - m['R'] * 0.9, c, 1.0)
    picked = 0 if c < PIK3 else min(6, 1 + (c - PIK3) // 6)
    jab = (c - PIK3) % 6 < 3 if PIK3 <= c < PIK3 + 36 else False
    d = kid(ctx, c, 'smug' if c < FOUND3 else 'happy', 'flat' if c < FOUND3 else 'grin',
            p=dict(rsh=95 if jab else 80, rel=-30 if jab else -50))
    scenes84.table(ctx, plate=False)
    mac_bowl(ctx, 1010, TY - 4, c, picked, 0.9)
    # picked-out pile on the right
    pile = [(1220, -24), (1260, -24), (1300, -24), (1240, -60), (1280, -60), (1260, -94)]
    for j in range(picked):
        if j == picked - 1 and PIK3 <= c < PIK3 + 36:
            u = ((c - PIK3) % 6) / 6
            px = lerp(1010, pile[j][0], u); py = lerp(TY - 110, TY + pile[j][1], u) - 120 * math.sin(math.pi * u)
        else:
            px, py = pile[j][0], TY + pile[j][1]
        sprout(ctx, px, py, 22, j)
    if c >= PIK3:
        fx, fy = d['front']
        fork(ctx, fx, fy, fx - 70, fy + (20 if jab else -30), load=False)
    ctx.restore()
    if c >= FOUND3:
        life.react_bubble(ctx, DAD, P(eye='happy', mouth='grin', head=6 * math.sin(c * 0.8)), c, FOUND3 + 2, x=790, y=700, r=110, ring=ORANGE)
    label(ctx, "#2: THE MAC & CHEESE", 540, 340, 86, WHITE, -0.03, pop(c, 0, 4))
    if c < PIK3:
        label(ctx, "\"Mac & CHEESE!\"", 540, 1440, 130, GOLD, 0.03, pop(c, 3, 6))
    elif c < FOUND3:
        label(ctx, "*pik! pik! pik!*", 540, 1440, 140, WHITE, -0.03, pop(c, PIK3, PIK3 + 3))
    else:
        label(ctx, "\"FOUND THEM.\"", 540, 1440, 150, GREEN, 0.03, pop(c, FOUND3, FOUND3 + 3))
    return cam_


# ------------------------------------------------------------------ shot 4: macro insert - #3 THE CHOCOLATE
CHOMP4, GREEN4 = 28, 42


def s4(ctx, f):
    c = f - 235   # 0..64
    blurred_world(ctx, KIDX - 100, 1100, 2.0, c)
    ctx.save(); cam(ctx, 540, 1000, 1.0 + 0.06 * c / 65, 3, shake_at(c, [CHOMP4], 8, 10), f)
    bob = 10 * math.sin(c * 0.3)
    cx_, cy_ = 560, 960 + bob
    # giant fork from the lower left
    ctx.new_path(); ctx.move_to(-100, 1500); ctx.line_to(cx_ - 210, cy_ + 150); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    setc(ctx, INK); ctx.set_line_width(64); ctx.stroke_preserve(); setc(ctx, hx('c9d2e0')); ctx.set_line_width(46); ctx.stroke()
    for t in (-50, 0, 50):
        ctx.move_to(cx_ - 230, cy_ + 160 + t * 0.4); ctx.line_to(cx_ - 120 + t * 0.3, cy_ + 60 + t)
    setc(ctx, INK); ctx.set_line_width(26); ctx.stroke_preserve(); setc(ctx, hx('c9d2e0')); ctx.set_line_width(14); ctx.stroke()
    R = 270
    ellipse(ctx, cx_, cy_, R, R * 0.95); fl(ctx, CHOC, 9)
    # chocolate drips + sprinkles
    for j, dx in enumerate((-150, -40, 90, 180)):
        ctx.new_path(); ctx.move_to(cx_ + dx - 26, cy_ + R * 0.7 - 20 * (j % 2)); ctx.curve_to(cx_ + dx - 20, cy_ + R * 0.95 + 50, cx_ + dx + 20, cy_ + R * 0.95 + 50, cx_ + dx + 26, cy_ + R * 0.7)
        fl(ctx, CHOC, 6)
    rnd = random.Random(3)
    for k in range(18):
        a = rnd.uniform(0, 2 * math.pi); rr = rnd.uniform(0, R * 0.8)
        sx_, sy_ = cx_ + rr * math.cos(a), cy_ + rr * math.sin(a)
        if c >= CHOMP4 and math.hypot(sx_ - (cx_ + 150), sy_ - (cy_ - 120)) < 200:
            continue
        ctx.save(); ctx.translate(sx_, sy_); ctx.rotate(a * 3)
        rect_r(ctx, -16, -5, 32, 10, 5); setc(ctx, (PINK, YEL, CYAN, WHITE)[k % 4]); ctx.fill(); ctx.restore()
    ellipse(ctx, cx_ - 100, cy_ - 110, 60, 30, -0.6); setc(ctx, (1, 1, 1, 0.45)); ctx.fill()
    if c >= CHOMP4:
        # bite: green layered inside
        ctx.save(); ellipse(ctx, cx_, cy_, R - 4, R * 0.95 - 4); ctx.clip()
        bx, by = cx_ + 170, cy_ - 140
        ctx.new_path()
        for j, (ox, oy) in enumerate(((-120, 40), (-60, -40), (0, -110), (60, 80), (130, 0))):
            ctx.new_sub_path(); ctx.arc(bx + ox, by + oy, 110, 0, 2 * math.pi)
        setc(ctx, hx('d9f5b0')); ctx.fill_preserve(); setc(ctx, INK); ctx.set_line_width(8); ctx.stroke()
        for j in range(3):
            ctx.new_path(); ctx.arc(bx + 40, by + 40, 90 + 60 * j, math.pi * 0.9, math.pi * 1.5); setc(ctx, SPR_D); ctx.set_line_width(10); ctx.stroke()
        ctx.restore()
        if c < CHOMP4 + 10:
            for j in range(6):   # crumbs
                u = (c - CHOMP4) / 10
                ellipse(ctx, cx_ + 260 + 120 * u * math.cos(j), cy_ - 200 + 160 * u * math.sin(j) + 200 * u * u, 14, 12); fl(ctx, CHOC, 3)
    else:
        for j in range(4):
            sparkle(ctx, cx_ - 300 + 200 * j, cy_ - 330 + 60 * (j % 2), 26 + 6 * math.sin(c * 0.5 + j), WHITE)
    ctx.restore()
    label(ctx, "#3: THE CHOCOLATE", 540, 340, 96, WHITE, 0.03, pop(c, 0, 4))
    if c < CHOMP4:
        label(ctx, "\"It's CANDY!\"", 540, 1440, 140, PINK, -0.03, pop(c, 3, 6))
    elif c < GREEN4:
        label(ctx, "*CHOMP!*", 540, 1440, 170, GOLD, 0.03, pop(c, CHOMP4, CHOMP4 + 3))
    else:
        label(ctx, "\"...it's GREEN.\"", 540, 1440, 140, GREEN, -0.03, pop(c, GREEN4, GREEN4 + 3))
    return (540, 1000, 1.0)


# ------------------------------------------------------------------ shot 5: wide - PTOOO!
PTOO5, BOING5 = 10, 30


def s5(ctx, f):
    c = f - 300   # 0..59
    cam_ = (960, 1170, 0.86 + 0.04 * eio(c / 60))
    ctx.save(); cam(ctx, *cam_, 0, shake_at(c, [PTOO5], 6, 8), f)
    world(ctx, c, cat_alarm=spring(c, BOING5, 5) if c >= BOING5 else 0)
    m = mom(ctx, c, 'normal' if c < PTOO5 else 'shock', 'smile' if c < PTOO5 else 'o', x=MOMX,
            p=dict(rsh=20, rel=-20, lsh=lerp(14, 150, spring(c, PTOO5 + 2, 5)) if c >= PTOO5 else 14, lel=-40))
    if c < PTOO5:
        d = kid(ctx, c, 'shock', 'wavy', p=dict(torso=-6 - 6 * c / PTOO5, head=-8))
    else:
        u = spring(c, PTOO5, 5)
        d = kid(ctx, c, 'closed', 'open', p=dict(torso=lerp(-12, 14, u), head=-3))
    scenes84.table(ctx, plate=False)
    plate(ctx, PLATEX, TY - 6, 4, c)
    if c >= PTOO5:
        u = clamp((c - PTOO5) / 20)
        x0, y0 = d['head'][0] - d['R'] * 0.6, d['head'][1] + d['R'] * 0.3
        x1, y1 = 470, FLOOR - 10
        px = lerp(x0, x1, u); py = lerp(y0, y1, u) - 520 * math.sin(math.pi * u)
        if c >= BOING5:
            v = c - BOING5
            px = x1 + 2 * v; py = y1 - abs(math.sin(v * 0.35)) * 120 * math.exp(-v * 0.06)
        sprout(ctx, px, py, 24, c * 0.5)
        if c < BOING5:
            for j in range(3):
                uu = max(0, u - 0.06 * (j + 1))
                ellipse(ctx, lerp(x0, x1, uu), lerp(y0, y1, uu) - 520 * math.sin(math.pi * uu), 10 - 2 * j, 10 - 2 * j)
                setc(ctx, (1, 1, 1, 0.7)); ctx.fill()
    ctx.restore()
    if c < PTOO5:
        label(ctx, "*gag...*", 540, 1440, 140, WHITE, 0.03, pop(c, 1, 4))
    elif c < BOING5:
        label(ctx, "*PTOOOO!*", 540, 1440, 170, GREEN, -0.03, pop(c, PTOO5, PTOO5 + 3))
    else:
        label(ctx, "*boing! boing!*", 540, 1440, 140, CYAN, 0.03, pop(c, BOING5, BOING5 + 3))
    return cam_


# ------------------------------------------------------------------ shot 6: close-up Mom - FINE... unless.
IDEA6 = 28


def s6(ctx, f):
    c = f - 360   # 0..59
    blurred_world(ctx, MOMX, 1100, 1.8, c)
    ctx.save(); cam(ctx, 540, 960, 1.04 + 0.06 * c / 60, 0, 0, f)
    rect_r(ctx, 540 - 46, 980, 92, 140, 20); fl(ctx, MOM['skin'], 6)
    rect_r(ctx, 540 - 340, 1080, 680, 1000, 230); fl(ctx, MOM['shirt'], 7)
    R = 205
    ctx.save(); ctx.translate(540, 860); ctx.rotate(math.radians((3 if c < IDEA6 else -4) + 2 * math.sin(c * 0.15)))
    if c < IDEA6:
        doodle.head(ctx, R, MOM, P(eye='closed', mouth='flat'), 1, 6)
    else:
        doodle.head(ctx, R, MOM, P(eye='smug', mouth='grin'), 1, 6)
    ctx.restore()
    if c < IDEA6:
        sweat(ctx, 760, 720, c, 1.2)
        ctx.new_path(); ctx.move_to(300, 980); ctx.curve_to(260, 1060, 250, 1120, 270, 1200); setc(ctx, (1, 1, 1, 0.7)); ctx.set_line_width(8); ctx.stroke()
    else:
        u = spring(c, IDEA6, 5)
        sparkle(ctx, 820, 640, 40 * u, GOLD); sparkle(ctx, 880, 760, 24 * u, WHITE)
        if c < IDEA6 + 10:
            rays(ctx, 540, 860, 240, 420, 1 - (c - IDEA6) / 10, GOLD, 0.5)
    ctx.restore()
    if c < IDEA6:
        label(ctx, "\"FINE.\"", 540, 1440, 170, WHITE, -0.03, pop(c, 3, 6))
    else:
        label(ctx, "\"...unless.\"", 540, 1440, 160, GOLD, 0.03, pop(c, IDEA6, IDEA6 + 3))
    return (540, 960, 1.0)


# ------------------------------------------------------------------ shot 7: medium - DAD'S. DON'T TOUCH.
SLAP7, TOUCH7, SQUINT7, SCOOT7 = 12, 34, 58, 78
BOWLX = 900


def s7(ctx, f):
    c = f - 420   # 0..99
    cam_ = (1020, 1200, 1.04 + 0.03 * eio(c / 100))
    ctx.save(); cam(ctx, *cam_, 3, shake_at(c, [SLAP7], 6, 7), f)
    world(ctx, c)
    if c < TOUCH7:
        m = mom(ctx, c, 'smug', 'flat', x=MOMX + 40, p=dict(rsh=lerp(110, 70, spring(c, SLAP7, 5)) if c >= SLAP7 else 110, rel=-20, lsh=20, lel=-20))
    else:
        u = eio(clamp((c - TOUCH7) / 26))
        mx = lerp(MOMX + 40, 1900, u)
        walk = math.sin(c * 0.6) * 25
        mom(ctx, c, 'smug', 'grin', x=mx, f_=1, p=dict(lhip=walk, rhip=-walk, lsh=-walk, rsh=walk, rel=-10, lel=-10))
    if c < SCOOT7:
        d = kid(ctx, c, 'shock' if c < SQUINT7 else 'smug', 'o' if c < SQUINT7 else 'flat', p=dict(head=-3 if c < SQUINT7 else 6))
        kx = KIDX
    else:
        u = eio(clamp((c - SCOOT7) / 14))
        kx = lerp(KIDX, BOWLX + 170, u)
        d = kid(ctx, c, 'smug', 'grin', x=kx, p=dict(lsh=90, lel=-30, rsh=90, rel=-30, torso=-10))
        if c < SCOOT7 + 16:
            for j in range(3):
                ctx.move_to(kx + 120 + 40 * j, GND - 300 - 60 * j); ctx.line_to(kx + 260 + 40 * j, GND - 300 - 60 * j)
            setc(ctx, WHITE); ctx.set_line_width(7); ctx.stroke()
    scenes84.table(ctx, plate=False)
    plate(ctx, PLATEX + 60, TY - 6, 0, c, steam=False, s=0.8)
    drop = spring(c, 2, 6)
    bowl(ctx, BOWLX, TY - 4 - 120 * (1 - drop), 6, 0.9)
    if c >= SLAP7:
        ns = 1 + 0.25 * (1 - spring(c, SLAP7, 4))
        note(ctx, BOWLX + 10, TY - 300, -0.08, 0.95 * ns)
    ctx.restore()
    if c < TOUCH7:
        label(ctx, "\"These are DAD'S.\"", 540, 1440, 130, BLUE, 0.03, pop(c, SLAP7, SLAP7 + 3))
    elif c < SQUINT7:
        label(ctx, "\"Do NOT touch.\"", 540, 1440, 140, RED, -0.03, pop(c, TOUCH7, TOUCH7 + 3))
    elif c < SCOOT7:
        label(ctx, "*squint...*", 540, 1440, 140, WHITE, 0.03, pop(c, SQUINT7, SQUINT7 + 3))
    else:
        label(ctx, "*scoot scoot*", 540, 1440, 140, CYAN, -0.03, pop(c, SCOOT7, SCOOT7 + 3))
    return cam_


# ------------------------------------------------------------------ shot 8: twist - CRUNCH CRUNCH
MMM8, PEEK8, CARD8, WORKS8 = 22, 34, 40, 62


def s8(ctx, f):
    c = f - 520   # 0..94
    cam_ = (1260, 1170, 0.9 + 0.03 * eio(c / 95))
    ctx.save(); cam(ctx, *cam_, 0, 0, f)
    world(ctx, c)
    if c >= PEEK8:   # Mom peeking from the doorway, smug wink
        u = spring(c, PEEK8, 6)
        m = mom(ctx, c, 'smug', 'grin', x=lerp(2000, 1640, u), f_=-1, p=dict(torso=-12 * u, rsh=150 if c >= WORKS8 else 20, rel=-60))
        if c >= WORKS8:
            sparkle(ctx, m['head'][0] - m['R'] * 1.3, m['head'][1] - m['R'] * 0.6, 26, GOLD)
    n_left = max(0, 6 - c // 4)
    chew = (c // 3) % 2
    d = kid(ctx, c, 'closed' if c < MMM8 else 'happy', 'grin' if chew else 'wavy', x=BOWLX + 170,
            p=dict(lsh=100 + 20 * chew, lel=-60, rsh=90, rel=-40, torso=-8 + 3 * chew))
    # stuffed cheeks
    for sd in (-1, 1):
        ellipse(ctx, d['head'][0] + sd * d['R'] * 0.62, d['head'][1] + d['R'] * 0.32, d['R'] * 0.26, d['R'] * 0.2); setc(ctx, (1, 0.6, 0.65, 0.55)); ctx.fill()
    scenes84.table(ctx, plate=False)
    plate(ctx, PLATEX + 60, TY - 6, 0, c, steam=False, s=0.8)
    bowl(ctx, BOWLX, TY - 4, n_left, 0.9)
    note(ctx, BOWLX + 10, TY - 300, -0.08 + 0.02 * math.sin(c * 0.3), 0.95)
    if c >= MMM8:
        for j in range(4):
            sparkle(ctx, BOWLX - 100 + 150 * j, TY - 560 - 40 * (j % 2), 20 + 6 * math.sin(c * 0.4 + j), GOLD)
    ctx.restore()
    if c >= CARD8:
        card(ctx, 'p2', c, CARD8, 200)
    if c < MMM8:
        label(ctx, "*CRUNCH! CRUNCH!*", 540, 1440, 120, GREEN, 0.03, pop(c, 1, 4))
    elif c < WORKS8:
        label(ctx, "\"MMMM!!\"", 540, 1440, 170, GOLD, -0.03, pop(c, MMM8, MMM8 + 3))
    else:
        label(ctx, "\"Works EVERY time.\"", 540, 1440, 120, PINK, 0.03, pop(c, WORKS8, WORKS8 + 3))
    return cam_


def s_loop(ctx, f):
    return s1(ctx, f, f - 615 + 2)


SHOTS = [(0, s1), (60, s2), (150, s3), (235, s4), (300, s5), (360, s6), (420, s7), (520, s8), (615, s_loop)]
CUTS = [60, 150, 235, 300, 360, 420, 520, 615]
FG = (s1, s3, s5, s8, s_loop)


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
                              "-i", "out/sprouts_dads_audio.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-profile:v", "high", "-level", "4.2",
                              "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-g", "30", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                              "-shortest", "-movflags", "+faststart", sys.argv[2]], stdin=subprocess.PIPE)
        for f in range(N):
            p.stdin.write(bytes(render1(f).get_data()))
        p.stdin.close(); p.wait()
