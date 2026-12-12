"""'EVERY DOORBELL IN DECEMBER' (doorbell_dash). Original, general-audience comedy short, 24 s, HYBRID look
(sketch characters with MOM / SON / DAD on their shirts in the vibrant 3D hallway from set3d + hybrid3d),
slower pacing, original background score (music.py).
Shape (02:00 UTC slot winners, 14 days: Batteries NOT included / Mom's drawer 2085, ask Dad 1336,
Santa WATCHING / works on Dad 1223 -> 'kid fails 3x escalating -> twist: the parent does the exact same thing'):
the kid sprints to the front door at every doorbell, hoping it's HIS package - it's always someone else's ->
twist: Dad sprints past him even faster, the box is Dad's -> loop.
Hook:   medium: kid mid-sock-slide toward the front door, sparkly eyes, Mom deadpan with her mug
        "*DING-DONG!*" + caption 'EVERY DOORBELL IN DECEMBER:'
Beat 1: wide: *DING-DONG!* -> *ZOOM!* -> door opens, a box -> "Is it... MINE?!" -> label: MOM -> "...for MOM." (Mom happy)
Beat 2: low-angle Dutch: *DING-DONG!* -> *SKRRRT!* sock slide -> *BONK!* into the door -> box: NEXT DOOR -> "...for NEXT DOOR."
Insert: macro: the big box, kid's hands *RRRIP!* -> the cat pops out -> "...for the CAT." (kid bubble deadpan)
Close-up: kid "WHERE... IS... MINE?!" (shout)
Twist:  medium: *DING-DONG!* -> DAD *ZOOOOM!*s past the kid -> hugs the box: "IT'S HERE!! IT'S HERE!!"
        PLOT TWIST: DAD WAS WAITING TOO. -> *DING-DONG!* both heads snap -> hook loop."""
from eng3 import *
import doodle, sys, subprocess, random
import numpy as np, cv2
from doodle import INK, fl, ink, draw
from scenes6 import pop, sparkle, shake_at
from scenes32 import label, rect_r, face
from scenes48 import label2
from scenes58 import sweat, twitch
import scenes139 as SD
import scenes164 as TA
import scenes13
from scenes13 import card as _card13
import life, soft3d, sketch, set3d
import hybrid3d as HY
HY.SAT = 1.0
from life import blink, spring, breathe

_F = SD._F
cam = SD.cam
eio = SD.eio

RED = hx('ff3b5c'); PINK = hx('ff5fa8'); ORANGE = hx('ff8a1f'); PURPLE = hx('8a3cff'); GREEN = hx('22b45a')
BLUE = hx('1f8bff'); GOLD = hx('ffc93c'); WHITE = (1, 1, 1); CYAN = hx('7fe3ff'); MINT = hx('3fd6a0')
KIDC = dict(doodle.BOY, hood=False, shades=False, shirt=hx('2fae5f'), pants=hx('3d7bff'), shoes=hx('f4f4ff'), sleeve=1.0, tag='SON')
MOM = dict(doodle.MOM_G, shirt=hx('8a3cff'), pants=hx('2f4a8a'), sleeve=1.0, tag='MOM')
DADC = dict(doodle.DAD, shirt=hx('ff8a1f'), pants=hx('3a4258'), sleeve=1.0, tag='DAD')
N = 720
FLOOR, GND = set3d.FLOOR, SD.GND
KM, KK, KD = 1.08, 0.94, 1.12
MOMX, KIDX, DOORX = 1130, 1320, 1710
BELL = (1490, 1160)          # doorbell button on the wall left of the door
STOPX = 1590                 # where the kid stops in front of the door

CAPS = {'p1': [[("EVERY DOORBELL", OUT)], [("IN DECEMBER:", GOLD)]],
        'p2': [[("PLOT TWIST:", RED)], [("DAD WAS", OUT)], [("WAITING TOO.", ORANGE)]]}
scenes13.CAPS = CAPS
card = _card13


# ------------------------------------------------------------------ people
def stand(ctx, ch, x, k, p, f_=1, g=GND):
    p = dict(p); p['head'] = p.get('head', 0) + 1.5 * math.sin(_F[0] * 0.09 + x * 0.013)
    return draw(ctx, x, g - 186 * k, k, f_, ch, p)


def person(ctx, ch, k, x, lf, seed, eye, mouth, p=None, f_=1, g=GND):
    br = breathe(lf, seed)
    q = dict(eye=blink(eye, lf, seed), mouth=mouth, torso=br['torso'], head=br['head'], lsh=14, lel=-15, rsh=14, rel=-15)
    q.update(p or {})
    return stand(ctx, ch, x, k, P(**q), f_, g)


def mom(ctx, lf, eye='smug', mouth='flat', p=None, x=MOMX, f_=1, mugs=True):
    b = person(ctx, MOM, KM, x, lf, 4, eye, mouth, dict(dict(rsh=60, rel=-120), **(p or {})), f_)
    if mugs:
        TA.mug(ctx, b['front'][0] + 12 * f_, b['front'][1] - 10, 0.9, lf)
    return b


def kid(ctx, lf, eye='normal', mouth='smile', p=None, x=KIDX, f_=1):
    return person(ctx, KIDC, KK, x, lf, 2, eye, mouth, p, f_)


def dad(ctx, lf, eye='happy', mouth='grin', p=None, x=1000, f_=1):
    return person(ctx, DADC, KD, x, lf, 7, eye, mouth, p, f_)


def run_pose(lf, sp=0.9, lean=18):
    s = math.sin(lf * sp)
    return dict(torso=lean, lhip=34 * s, rhip=-34 * s, lsh=-50 * s, rsh=50 * s, lel=-60, rel=-60)


SLIDE_POSE = dict(torso=-12, lhip=42, rhip=-24, lsh=-140, lel=-20, rsh=150, rel=20, head=-6)


def sparkle_eyes(ctx, b, lf, n=2):
    hx_, hy = b['head']; R = b['R']
    for j in range(n):
        ph = lf * 0.25 + j * 2.1
        sparkle(ctx, hx_ + (-1) ** j * R * (1.15 + 0.1 * math.sin(ph)), hy - R * (0.9 + 0.15 * j), 14 + 4 * math.sin(ph), GOLD)


def zoom_lines(ctx, x, y, u, dirn=1, a=0.85, ln=1.0):
    for j in range(4):
        yy = y - 160 + 90 * j
        ctx.move_to(x - dirn * (60 + 40 * j) * ln, yy); ctx.line_to(x - dirn * (260 + 60 * j) * ln, yy)
        setc(ctx, (1, 1, 1, a * (1 - u))); ctx.set_line_width(9); ctx.stroke()


def dizzy(ctx, x, y, lf):
    for j in range(3):
        a = lf * 0.25 + j * 2.09
        sparkle(ctx, x + 70 * math.cos(a), y + 22 * math.sin(a), 14, GOLD)


def shadows(ctx, xs):
    for x, r in xs:
        soft3d.contact_shadow(ctx, x, GND - 4, r, a=0.5)


def doorbell(ctx, lf, ring_t=None):
    """little brass button on the wall; ringing = glow + sound arcs"""
    x, y = BELL
    with HY.prop3d():
        rect_r(ctx, x - 22, y - 32, 44, 64, 10); fl(ctx, hx('fff4e0'), 3)
        ellipse(ctx, x, y, 13, 13); fl(ctx, GOLD, 3)
    if ring_t is not None and 0 <= ring_t < 30:
        u = ring_t / 30
        ellipse(ctx, x, y, 20 + 10 * u, 20 + 10 * u); setc(ctx, (1, 0.9, 0.4, 0.6 * (1 - u))); ctx.fill()
        for j in range(3):
            r = 40 + 34 * j + 30 * ((ring_t * 0.06) % 1)
            for e in (-1, 1):
                ctx.new_path(); ctx.arc(x, y, r, (-0.45 if e > 0 else math.pi - 0.45), (0.45 if e > 0 else math.pi + 0.45))
                setc(ctx, (1, 0.85, 0.3, 0.9 * (1 - u))); ctx.set_line_width(7); ctx.stroke()


def parcel(ctx, x, yb, w, h, tag, a=0.0, flap=0.0, sub="TO:"):
    """cardboard box, bottom-centre at (x, yb); white shipping label with the name"""
    d = w * 0.26
    with HY.prop3d():
        ctx.save(); ctx.translate(x, yb); ctx.rotate(a)
        # right side face + top face (3/4 view)
        ctx.new_path(); ctx.move_to(w / 2, 0); ctx.line_to(w / 2, -h); ctx.line_to(w / 2 + d * 0.5, -h - d * 0.45); ctx.line_to(w / 2 + d * 0.5, -d * 0.45); ctx.close_path()
        fl(ctx, hx('b97a3e'), 3)
        if flap <= 0:
            ctx.new_path(); ctx.move_to(-w / 2, -h); ctx.line_to(w / 2, -h); ctx.line_to(w / 2 + d * 0.5, -h - d * 0.45); ctx.line_to(-w / 2 + d * 0.5, -h - d * 0.45); ctx.close_path()
            fl(ctx, hx('e7b47a'), 3)
            ctx.new_path(); ctx.move_to(-w * 0.07 + d * 0.25, -h - d * 0.22); ctx.line_to(w * 0.07 + d * 0.25, -h - d * 0.22)
            ctx.set_source_rgba(0.85, 0.65, 0.4, 0.9); ctx.set_line_width(d * 0.42); ctx.stroke()
        else:   # open flaps folding out
            for e in (-1, 1):
                ctx.save(); ctx.translate(e * w / 2 + d * 0.25, -h - d * 0.22); ctx.rotate(-e * (0.2 + 1.1 * flap))
                ctx.new_path(); ctx.rectangle(-w * 0.5 if e > 0 else 0, -h * 0.32, w * 0.5, h * 0.32)
                fl(ctx, hx('dca064'), 3); ctx.restore()
            ctx.new_path(); ctx.move_to(-w / 2, -h); ctx.line_to(w / 2, -h); ctx.line_to(w / 2 + d * 0.5, -h - d * 0.45); ctx.line_to(-w / 2 + d * 0.5, -h - d * 0.45); ctx.close_path()
            setc(ctx, hx('5a3214')); ctx.fill()
        # front face
        ctx.new_path(); ctx.rectangle(-w / 2, -h, w, h)
        fl(ctx, hx('d99a55'), 3)
        ctx.rectangle(-w * 0.07, -h, w * 0.14, h * 0.35); ctx.set_source_rgba(0.85, 0.65, 0.4, 0.9); ctx.fill()
        # shipping label
        lw_, lh_ = w * 0.62, h * 0.42
        rect_r(ctx, -lw_ / 2, -h * 0.58, lw_, lh_, 8); fl(ctx, hx('ffffff'), 2.5)
        ctx.select_font_face("Lilita One"); setc(ctx, hx('8a8fa3')); ctx.set_font_size(lh_ * 0.24)
        e = ctx.text_extents(sub); ctx.move_to(-lw_ / 2 + 10, -h * 0.58 + lh_ * 0.3); ctx.show_text(sub)
        fs = lh_ * 0.56
        ctx.set_font_size(fs); e = ctx.text_extents(tag)
        if e.x_advance > lw_ * 0.9:
            fs *= lw_ * 0.9 / e.x_advance; ctx.set_font_size(fs); e = ctx.text_extents(tag)
        ctx.move_to(-e.x_advance / 2, -h * 0.58 + lh_ * 0.88); setc(ctx, hx('2a1a3a')); ctx.show_text(tag)
        ctx.restore()


def door_open(c, t0):
    return 0.0 if c < t0 else spring(c, t0, 10)


# ------------------------------------------------------------------ hybrid frame helper
def hybrid(f, cam_, set_fn, chars_fn, text_fn, rot=0.0, shake=0.0, sy=H / 2, fg=True, blur_bg=0):
    _F[0] = f

    def bg(ctx):
        ctx.save(); cam(ctx, *cam_, rot, shake, f, sy=sy); set_fn(ctx); ctx.restore()

    def chars(ctx):
        ctx.save(); cam(ctx, *cam_, rot, shake, f, sy=sy); chars_fn(ctx); ctx.restore()

    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    ctx = cairo.Context(s)
    with HY.prop3d():
        bg(ctx)
    HY.grade_bg(s)
    if blur_bg:
        s.flush()
        a = np.ndarray((H, s.get_stride() // 4, 4), np.uint8, s.get_data())
        a[...] = cv2.GaussianBlur(a, (0, 0), blur_bg); s.mark_dirty()
    ctx = cairo.Context(s)
    old = (soft3d.ON[0], sketch.ON[0]); soft3d.ON[0], sketch.ON[0] = False, True
    chars(ctx)
    soft3d.ON[0], sketch.ON[0] = old
    if fg:
        life.fg_layer(s, set_fg, cam_[0], cam_[1], cam_[2], par=1.25, blur=26, oy=0)
    HY.char_light(s)
    text_fn(cairo.Context(s))
    return s


def set_fg(c):
    # out-of-focus potted plant bottom-left
    rect_r(c, 260, 1700, 230, 320, 34); c.set_source_rgba(1.0, 0.45, 0.3, 1); c.fill()
    for a in (-0.9, -0.4, 0.1, 0.6):
        c.save(); c.translate(375 + 150 * math.sin(a), 1630 - 90 * math.cos(a)); c.rotate(a)
        c.scale(1, 2.6); c.arc(0, 0, 52, 0, 2 * math.pi); c.restore()
        c.set_source_rgba(0.15, 0.7, 0.35, 1); c.fill()


def hall(lf, du):
    return lambda c: set3d.hall(c, lf, du)


# ------------------------------------------------------------------ shot 1: hook (also the loop)
HOOKCAM = (1370, 1340, 1.18)


def s1(f, lf=None):
    lf = f if lf is None else lf

    def chars(ctx):
        doorbell(ctx, lf, lf % 45)
        u = eio(clamp(lf / 80))
        kx = lerp(1430, 1580, u) + 3 * math.sin(lf * 2.1)
        shadows(ctx, [(kx, 90), (MOMX, 140)])
        mom(ctx, lf, 'smug' if lf % 70 < 66 else 'closed', 'flat', dict(head=4 * math.sin(lf * 0.2)))
        k = kid(ctx, lf, 'shock', 'grin', SLIDE_POSE, x=kx, f_=1)
        sparkle_eyes(ctx, k, lf)
        zoom_lines(ctx, k['head'][0] - 70, k['head'][1] + 250, 0.3, 1, 0.7, 0.45)
        for j in range(3):   # sock-skid streaks on the floor
            ctx.move_to(kx - 60 - 70 * j, GND - 6 - 6 * j); ctx.line_to(kx - 160 - 90 * j, GND - 6 - 6 * j)
        setc(ctx, (1, 1, 1, 0.7)); ctx.set_line_width(6); ctx.stroke()

    def txt(ctx):
        card(ctx, 'p1', f, -6 if lf == f else f - lf - 6)
        t = 1 if lf == f else pop(lf, 0, 5)
        label(ctx, "*DING-DONG!*", 540, 1430, 150, GOLD, -0.03, t)
    z = HOOKCAM[2] + 0.03 * eio(lf / 90)
    return hybrid(f, (HOOKCAM[0], HOOKCAM[1], z), hall(lf, 0.0), chars, txt, shake=shake_at(lf, [0], 6, 6))


# ------------------------------------------------------------------ shot 2: wide - #1 the run
DING2, ZOOM2, OPEN2, LIFT2, READ2, SAD2 = 8, 32, 48, 62, 100, 108


def s2(f):
    c = f - 90   # 0..149

    def chars(ctx):
        doorbell(ctx, c, c - DING2 if c >= DING2 else None)
        shadows(ctx, [(MOMX, 140)])
        happy = c >= SAD2
        m = mom(ctx, c, 'happy' if happy else ('normal' if c < DING2 + 4 else 'smug'), 'grin' if happy else 'flat',
                dict(rsh=60, rel=-120, lsh=lerp(14, 150, spring(c, SAD2, 10)) if happy else 14, lel=-20), x=MOMX)
        if happy:
            sparkle(ctx, m['head'][0] - m['R'] * 1.2, m['head'][1] - m['R'], 18, PINK)
        if c < ZOOM2:
            snap = c >= DING2 + 4
            k = kid(ctx, c, 'shock' if snap else 'normal', 'open' if snap else 'smile',
                    dict(head=-10 if snap else 0, lsh=lerp(14, -40, spring(c, DING2 + 4, 10)), rsh=lerp(14, 60, spring(c, DING2 + 4, 10))), x=KIDX, f_=1)
            if snap:
                sparkle_eyes(ctx, k, c)
        elif c < ZOOM2 + 12:
            u = eio((c - ZOOM2) / 12)
            k = kid(ctx, c, 'happy', 'grin', run_pose(c, 1.4), x=lerp(KIDX, STOPX, u), f_=1)
            zoom_lines(ctx, k['head'][0], k['head'][1] + 160, u, 1)
        else:
            boxd = c >= LIFT2
            sad = c >= SAD2
            k = kid(ctx, c, 'closed' if sad and c < SAD2 + 6 else ('smug' if sad else ('shock' if c < LIFT2 else 'happy')),
                    'frown' if sad else 'grin',
                    dict(lsh=60 if boxd else 14, lel=10 if boxd else -15, rsh=60 if boxd else 14, rel=10 if boxd else -15,
                         head=10 if sad else -6, torso=6 if sad else 0), x=STOPX, f_=1)
            if not boxd:
                if c >= OPEN2 + 4:
                    parcel(ctx, DOORX + 20, GND - 4, 150, 120, "MOM")
            else:
                yb = k['front'][1] + 75 + (14 if sad else 0) - 10 * spring(c, LIFT2, 10)
                parcel(ctx, k['front'][0] - 10, yb, 190, 150, "MOM", -0.05 if sad else 0.05 * math.sin(c * 0.3))
                if not sad:
                    sparkle_eyes(ctx, k, c, 3)

    def txt(ctx):
        label(ctx, "#1: THE RUN", 540, 330, 96, WHITE, 0.02, pop(c, 0, 6))
        if c < DING2:
            pass
        elif c < ZOOM2:
            label(ctx, "*DING-DONG!*", 540, 1430, 140, GOLD, -0.03, pop(c, DING2, DING2 + 5))
        elif c < LIFT2:
            label(ctx, "*ZOOM!*", 540, 1430, 150, CYAN, 0.03, pop(c, ZOOM2, ZOOM2 + 4))
        elif c < READ2:
            label2(ctx, "\"Is it...", "MINE?!\"", WHITE, pop(c, LIFT2, LIFT2 + 5), 120, col2=GOLD, y=1420)
        else:
            label(ctx, "\"...for MOM.\"", 540, 1430, 140, PINK, 0.02, pop(c, READ2, READ2 + 5))
    du = door_open(c, OPEN2)
    return hybrid(f, (1385, 1340, 1.1 + 0.04 * eio(c / 150)), hall(c, du), chars, txt,
                  shake=shake_at(c, [DING2], 5, 6))


# ------------------------------------------------------------------ shot 3: low-angle Dutch - #2 the slide
DING3, SLIDE3, BONK3, OPEN3, LIFT3, READ3 = 6, 16, 38, 58, 70, 92


def s3(f):
    c = f - 240   # 0..134

    def chars(ctx):
        doorbell(ctx, c, c - DING3 if c >= DING3 else None)
        shadows(ctx, [(MOMX, 140)])
        laugh = c >= READ3 + 4
        mom(ctx, c, 'closed' if laugh else 'smug', 'grin' if laugh else 'flat',
            dict(head=6 * math.sin(c * 0.9) if laugh else 0, torso=6 if laugh else 0), x=MOMX)
        if c < SLIDE3:
            snap = c >= DING3 + 3
            k = kid(ctx, c, 'shock' if snap else 'smug', 'open' if snap else 'flat', dict(torso=-10 if snap else 0), x=1260, f_=1)
            if snap:
                sparkle_eyes(ctx, k, c)
        elif c < BONK3:
            u = clamp((c - SLIDE3) / (BONK3 - SLIDE3)) ** 1.3
            kx = lerp(1260, STOPX + 20, u)
            k = kid(ctx, c, 'happy', 'grin', SLIDE_POSE, x=kx, f_=1)
            for j in range(3):
                ctx.move_to(kx - 60 - 70 * j, GND - 6 - 6 * j); ctx.line_to(kx - 200 - 90 * j, GND - 6 - 6 * j)
            setc(ctx, (1, 1, 1, 0.7)); ctx.set_line_width(6); ctx.stroke()
        else:
            boxd = c >= LIFT3
            sad = c >= READ3
            back = 30 * (1 - spring(c, BONK3, 8)) if c < OPEN3 else 0
            k = kid(ctx, c, 'closed' if c < OPEN3 else ('smug' if sad else 'happy'), 'wavy' if c < OPEN3 else ('frown' if sad else 'grin'),
                    dict(lsh=60 if boxd else 30, lel=10 if boxd else -30, rsh=60 if boxd else 30, rel=10 if boxd else -30,
                         head=12 if sad else (-14 if c < OPEN3 else -6), torso=-8 if c < OPEN3 else 0), x=STOPX + 20 - 60 + back - 40 * spring(c, OPEN3, 10), f_=1)
            if c < OPEN3:
                dizzy(ctx, k['head'][0], k['head'][1] - k['R'] * 1.3, c)
            if not boxd:
                if c >= OPEN3 + 4:
                    parcel(ctx, DOORX + 20, GND - 4, 150, 120, "NEXT DOOR")
            else:
                yb = k['front'][1] + 75 + (14 if sad else 0) - 10 * spring(c, LIFT3, 10)
                parcel(ctx, k['front'][0] - 10, yb, 190, 150, "NEXT DOOR", -0.06 if sad else 0.0)

    def txt(ctx):
        label(ctx, "#2: THE SLIDE", 540, 330, 96, WHITE, -0.02, pop(c, 0, 6))
        if c < DING3:
            pass
        elif c < SLIDE3:
            label(ctx, "*DING-DONG!*", 540, 1430, 140, GOLD, -0.03, pop(c, DING3, DING3 + 4))
        elif c < BONK3:
            label(ctx, "*SKRRRRT!*", 540, 1430, 140, CYAN, 0.03, pop(c, SLIDE3, SLIDE3 + 4))
        elif c < LIFT3:
            label(ctx, "*BONK!*", 540, 1430, 160, ORANGE, -0.03, pop(c, BONK3, BONK3 + 4))
        elif c < READ3:
            pass
        else:
            label2(ctx, "\"...for", "NEXT DOOR.\"", WHITE, pop(c, READ3, READ3 + 5), 120, col2=PINK, y=1420)
    du = door_open(c, OPEN3)
    return hybrid(f, (1380, 1320, 1.2 + 0.04 * c / 135), hall(c, du), chars, txt,
                  rot=-4, sy=H / 2 + 60, shake=shake_at(c, [BONK3], 10, 10))


# ------------------------------------------------------------------ shot 4: macro insert - the big box
RIP4, OPEN4, CAT4, LINE4 = 8, 30, 40, 54


def s4(f):
    c = f - 375   # 0..89
    s = hybrid(f, (DOORX - 100, 1400, 2.4), hall(c, 1.0), lambda ctx: None, lambda ctx: None, fg=False, blur_bg=12)
    ctx = cairo.Context(s)
    old = (soft3d.ON[0], sketch.ON[0]); soft3d.ON[0], sketch.ON[0] = False, True
    ctx.save(); ctx.translate(0, 6 * math.sin(c * 0.1))
    flap = clamp((c - OPEN4) / 10) if c >= OPEN4 else 0.0
    bx, by, bw, bh = 500, 1330, 600, 460
    # cat pops out (drawn before the front face so the box hides its body)
    if c >= CAT4:
        u = spring(c, CAT4, 9)
        cy = lerp(by - bh + 80, by - bh - 150, u)
        with HY.prop3d():
            set3d.sphere(ctx, bx + 60, cy, 120, hx('ffa53d'))
            for e in (-1, 1):
                ctx.new_path(); ctx.move_to(bx + 60 + e * 40, cy - 90); ctx.line_to(bx + 60 + e * 100, cy - 190); ctx.line_to(bx + 60 + e * 118, cy - 60)
                ctx.close_path(); setc(ctx, hx('f08a20')); ctx.fill()
        for e in (-1, 1):   # cat face: closed happy eyes, whiskers
            ctx.new_path(); ctx.arc(bx + 60 + e * 45, cy - 10, 18, math.pi * 1.1, math.pi * 1.9)
            setc(ctx, INK); ctx.set_line_width(7); ctx.stroke()
            for j in (-1, 0, 1):
                ctx.move_to(bx + 60 + e * 70, cy + 40 + 12 * j); ctx.line_to(bx + 60 + e * 160, cy + 30 + 26 * j)
            ctx.set_line_width(4); ctx.stroke()
        ellipse(ctx, bx + 60, cy + 30, 14, 10); setc(ctx, hx('ff7fa8')); ctx.fill()
        ctx.new_path(); ctx.arc(bx + 48, cy + 48, 12, 0, math.pi); ctx.arc(bx + 72, cy + 48, 12, 0, math.pi)
        setc(ctx, INK); ctx.set_line_width(5); ctx.stroke()
        for j in range(2):   # purr marks
            ph = (c * 0.05 + j * 0.5) % 1
            ctx.save(); ctx.translate(bx + 260 + 30 * ph, cy - 80 - 60 * ph)
            ctx.select_font_face("Lilita One"); ctx.set_font_size(54); ctx.set_source_rgba(1, 1, 1, 1 - ph); ctx.show_text("~"); ctx.restore()
    parcel(ctx, bx, by, bw, bh, "THE CAT", 0.0, flap, sub="TO:")
    # the kid's hands ripping the tape
    if c < OPEN4 + 6:
        u = clamp((c - RIP4) / (OPEN4 - RIP4)) if c >= RIP4 else 0.0
        for e in (-1, 1):
            hxp = bx + e * lerp(40, 240, u) + 40
            hyp = by - bh - 30 + 8 * math.sin(c * 0.8 + e)
            rect_r(ctx, hxp - 50, hyp - 10, 100, 260, 40); fl(ctx, KIDC['shirt'], 6)
            ellipse(ctx, hxp, hyp, 58, 50); fl(ctx, KIDC.get('skin', hx('f2b88c')), 6)
        if RIP4 <= c < OPEN4:
            ctx.new_path(); ctx.move_to(bx - 40 + 40, by - bh - 70); ctx.line_to(bx + e * 0 + 40 + lerp(0, 200, u), by - bh - 120 - 40 * u)
            setc(ctx, (0.85, 0.65, 0.4, 0.9)); ctx.set_line_width(40); ctx.stroke()
    ctx.restore()
    soft3d.ON[0], sketch.ON[0] = old
    if c >= LINE4:
        life.react_bubble(ctx, KIDC, P(eye='smug', mouth='flat', head=3 * math.sin(c * 0.4)), c, LINE4 + 2, x=860, y=620, r=105, ring=GREEN)
    label(ctx, "#3: THE BIG BOX", 540, 330, 96, WHITE, 0.02, pop(c, 0, 6))
    if RIP4 <= c < CAT4:
        label(ctx, "*RRRIP!*", 540, 1430, 140, ORANGE, 0.02, pop(c, RIP4, RIP4 + 4))
    elif CAT4 <= c < LINE4:
        label(ctx, "*mrrrp?*", 540, 1430, 130, WHITE, -0.02, pop(c, CAT4, CAT4 + 4))
    elif c >= LINE4:
        label2(ctx, "\"...for", "the CAT.\"", WHITE, pop(c, LINE4, LINE4 + 5), 120, col2=ORANGE, y=1420)
    return s


# ------------------------------------------------------------------ shot 5: close-up - the kid
def s5(f):
    c = f - 465   # 0..74
    s = hybrid(f, (STOPX, 1180, 1.9), hall(c, 0.0), lambda ctx: None, lambda ctx: None, fg=False, blur_bg=14)
    ctx = cairo.Context(s)
    old = (soft3d.ON[0], sketch.ON[0]); soft3d.ON[0], sketch.ON[0] = False, True
    sh = shake_at(c, [8], 10, 10)
    ctx.save(); ctx.translate(sh * math.sin(c * 2.3), sh * math.sin(c * 3.1))
    face(ctx, KIDC, P(eye=blink('glare', c, 2), mouth='shout' if c >= 8 else 'frown', head=-5 + 3 * math.sin(c * 0.6)), 540, 1040, 200)
    ctx.restore()
    if c >= 8:
        twitch(ctx, 540 + 130, 1040 - 150, c, 1.3)
    sweat(ctx, 540 - 230, 1040 - 60, c, 1.2)
    soft3d.ON[0], sketch.ON[0] = old
    label2(ctx, "\"WHERE... IS...", "MINE?!\"", WHITE, pop(c, 8, 13), 120, col2=RED, y=1440)
    return s


# ------------------------------------------------------------------ shot 6: medium - twist
DING6, PERK6, DASH6, OPEN6, GRAB6, TW6, DING6B = 8, 12, 22, 38, 48, 84, 112


def s6(f):
    c = f - 540   # 0..134

    def chars(ctx):
        doorbell(ctx, c, c - DING6 if DING6 <= c < DING6B else (c - DING6B if c >= DING6B else None))
        # kid (spun round, blown back as Dad passes)
        perk = c >= PERK6
        passed = c >= DASH6 + 5
        kx = 1300 - (40 * spring(c, DASH6 + 5, 8) if passed else 0)
        shadows(ctx, [(kx, 90)])
        if c >= DING6B + 3:
            k = kid(ctx, c, 'shock', 'open', dict(torso=-8, head=-10), x=kx, f_=1)
        elif passed:
            k = kid(ctx, c, 'shock', 'open', dict(torso=-14, lsh=-120, rsh=150, lel=-20, rel=20, head=-8), x=kx, f_=1)
            if c < DASH6 + 15:
                dizzy(ctx, k['head'][0], k['head'][1] - k['R'] * 1.3, c)
        else:
            k = kid(ctx, c, 'shock' if perk else 'smug', 'open' if perk else 'frown', dict(torso=12 if perk else 4, head=-8 if perk else 10), x=kx, f_=1)
        # Dad
        if c >= DASH6 - 4:
            if c < DASH6 + 12:
                u = eio(clamp((c - DASH6 + 4) / 16))
                dx = lerp(700, STOPX + 10, u)
                b = dad(ctx, c, 'happy', 'grin', run_pose(c, 1.6, 24), x=dx, f_=1)
                zoom_lines(ctx, b['head'][0], b['head'][1] + 200, u * 0.6, 1, 1.0)
            else:
                hug = c >= GRAB6
                bob = 6 * math.sin(c * 0.5) if hug else 0
                b = dad(ctx, c, 'happy', 'grin' if c < DING6B + 3 else 'open',
                        dict(lsh=60 if hug else 20, lel=10 if hug else -20, rsh=60 if hug else 20, rel=10 if hug else -20,
                             head=(-10 if c < DING6B + 3 else -14) + bob, torso=-6 if hug else 10), x=STOPX + 10, f_=-1 if hug else 1)
                shadows(ctx, [(STOPX + 10, 130)])
                if hug:
                    parcel(ctx, b['front'][0] + 10, b['front'][1] + 85, 210, 165, "DAD", 0.06 * math.sin(c * 0.5))
                    if c < DING6B:
                        sparkle_eyes(ctx, b, c, 3)
                        for j in range(3):   # little hearts
                            ph = (c * 0.03 + j / 3) % 1
                            set3d.heart(ctx, b['head'][0] + (j - 1) * 70, b['head'][1] - b['R'] * 1.6 - 120 * ph, 0.5 * (1 - ph) + 0.2, hx('ff3b7a'))
                elif c >= OPEN6 + 4:
                    parcel(ctx, DOORX + 20, GND - 4, 150, 120, "DAD")

    def txt(ctx):
        if DING6 <= c < DASH6:
            label(ctx, "*DING-DONG!*", 540, 1430, 140, GOLD, -0.03, pop(c, DING6, DING6 + 4))
        elif DASH6 <= c < GRAB6:
            label(ctx, "*ZOOOOOM!*", 540, 1430, 150, CYAN, 0.03, pop(c, DASH6, DASH6 + 4))
        elif GRAB6 <= c < TW6:
            label2(ctx, "\"IT'S HERE!!", "IT'S HERE!!\"", WHITE, pop(c, GRAB6, GRAB6 + 5), 120, col2=ORANGE, y=1420)
        elif c >= TW6:
            card(ctx, 'p2', f, 540 + TW6)
            if c >= DING6B:
                label(ctx, "*DING-DONG!*", 540, 1440, 140, GOLD, -0.03, pop(c, DING6B, DING6B + 4))
        if TW6 <= c < DING6B:
            life.react_bubble(ctx, MOM, P(eye='smug', mouth='flat', head=4 * math.sin(c * 0.4)), c, TW6 + 4, x=175, y=565, r=85, ring=PURPLE)
    du = door_open(c, OPEN6)
    z = 1.16 + 0.04 * eio(c / 135)
    return hybrid(f, (1400, 1330, z), hall(c, du), chars, txt, shake=shake_at(c, [DASH6, DING6B], 6, 8))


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
                        "-i", "out/doorbell_dash_audio.wav", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest",
                        "-movflags", "+faststart", out], check=True)
