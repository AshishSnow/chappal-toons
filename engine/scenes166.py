"""'LEAVING FOR SCHOOL: "I forgot my..."'. Original, general-audience comedy short, 24 s - FIRST video in the
HYBRID look (Ashish 12 Dec 2026): sketch characters with names on their shirts (MOM / SON) in a vibrant,
realistic 3D hallway (set3d + hybrid3d), smaller text, slower calmer pacing, original background music (music.py).
Shape (winners: 'parent secretly does the same thing' - Santa WATCHING/works on Dad 1223, Mom on phone 1185;
'kid fails 3x escalating' - snow gear/I need to PEE 1076): kid runs out 3x, back each time for something he
forgot -> twist: Mom forgot too (she has been in her bunny slippers all along) -> loop.
Hook:   medium: kid in the open doorway in just his SOCKS on the snowy step, shivering; Mom pointing at his feet
        "YOUR... SHOES?!" + caption 'LEAVING FOR SCHOOL:'
Beat 1: wide: "Got EVERYTHING?" "YES!" -> *ZOOM!* out -> *SLAM!* -> Mom "Finally." sip -> *creeeak...* he peeks
        back in: "...my BACKPACK."
Beat 2: low-angle Dutch: *ZOOM!* -> *SLAM!* -> "Okay. NOW we're..." -> *creeeak...* "...my LUNCH." -> Mom tosses it
Insert: macro: the doorstep - a white sock steps into the snow *squish...* "...my SHOES."
Close-up: Mom "EVERY. SINGLE. DAY!!" (shout)
Twist:  medium: kid in sneakers, ready. Mom grabs the keys "FINALLY. Let's GO!" -> kid looks down "Mom... your
        SLIPPERS." -> pink bunny slippers wiggle. PLOT TWIST: MOM FORGOT HER SHOES. "...oops." -> hook loop."""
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
KID_SHOES = dict(KIDC, shoes=hx('ff3b5c'))
MOM = dict(doodle.MOM_G, shirt=hx('8a3cff'), pants=hx('2f4a8a'), shoes=hx('ffb3d1'), sleeve=1.0, tag='MOM')
DADC = dict(doodle.DAD, shirt=hx('ff8a1f'), pants=hx('3a4258'), sleeve=1.0, tag='DAD')
N = 720
FLOOR, GND = set3d.FLOOR, SD.GND
KM, KK = 1.08, 0.94
MOMX, KIDX, DOORX = 1130, 1440, 1710

CAPS = {'p1': [[("LEAVING", OUT)], [("FOR SCHOOL:", BLUE)]],
        'p2': [[("PLOT TWIST:", RED)], [("MOM FORGOT", OUT)], [("HER SHOES.", PINK)]]}
scenes13.CAPS = CAPS
card = _card13
_SCR = cairo.Context(cairo.ImageSurface(cairo.FORMAT_RGB24, 4, 4))


# ------------------------------------------------------------------ people
def stand(ctx, ch, x, k, p, f_=1, g=GND):
    p = dict(p); p['head'] = p.get('head', 0) + 1.5 * math.sin(_F[0] * 0.09 + x * 0.013)
    return draw(ctx, x, g - 186 * k, k, f_, ch, p)


def person(ctx, ch, k, x, lf, seed, eye, mouth, p=None, f_=1, g=GND):
    br = breathe(lf, seed)
    q = dict(eye=blink(eye, lf, seed), mouth=mouth, torso=br['torso'], head=br['head'], lsh=14, lel=-15, rsh=14, rel=-15)
    q.update(p or {})
    return stand(ctx, ch, x, k, P(**q), f_, g)


def bunny(ctx, x, y, s, f_, lf, wig=0.0):
    """pink fuzzy bunny slipper over a foot point"""
    ctx.save(); ctx.translate(x + f_ * 10 * s, y + 4 * s); ctx.scale(s, s)
    ellipse(ctx, 0, 0, 40, 20); fl(ctx, hx('ffb3d1'), 3)
    for e in (-1, 1):
        ctx.save(); ctx.translate(f_ * 18 + e * 8, -12); ctx.rotate(e * 0.25 + wig * math.sin(lf * 0.9 + e))
        ellipse(ctx, 0, -22, 8, 22); fl(ctx, hx('ffb3d1'), 3)
        ellipse(ctx, 0, -22, 4, 14); setc(ctx, hx('ff6fa8')); ctx.fill()
        ctx.restore()
    ellipse(ctx, f_ * 30, -4, 3.5, 3.5); setc(ctx, INK); ctx.fill()
    ellipse(ctx, f_ * 40, 2, 5, 4); setc(ctx, hx('ff6fa8')); ctx.fill()
    ctx.restore()


def mom(ctx, lf, eye='glare', mouth='flat', p=None, x=MOMX, f_=1, g=GND, wig=0.0):
    b = person(ctx, MOM, KM, x, lf, 4, eye, mouth, p, f_, g)
    s = KM * 1.35 * 0.8
    for side in ('l', 'r'):
        bunny(ctx, *b[side + 'foot'], s, f_, lf, wig)
    return b


def backpack_on(ctx, b, f_, s=0.62):
    """backpack worn on the kid's back (drawn after him, peeking out behind the shoulder)"""
    hx_, hy = b['head']
    SD.backpack(ctx, hx_ - f_ * b['R'] * 0.95, hy + b['R'] * 1.55, -0.15 * f_, s)


def kid(ctx, lf, eye='normal', mouth='smile', p=None, x=KIDX, f_=-1, g=GND, pack=False, shoes=False):
    if pack:   # behind him
        bb = draw(_SCR, x, g - 186 * KK, KK, f_, KIDC, P(**dict(dict(eye='normal', mouth='smile'), **(p or {}))))
        backpack_on(ctx, bb, f_)
    return person(ctx, KID_SHOES if shoes else KIDC, KK, x, lf, 2, eye, mouth, p, f_, g)


def lunchbox(ctx, x, y, a=0.0, s=1.0):
    with HY.prop3d():
        ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
        rect_r(ctx, -60, -40, 120, 80, 14); fl(ctx, hx('ffc93c'), 4)
        rect_r(ctx, -60, -40, 120, 26, 12); fl(ctx, hx('ff8a1f'), 4)
        ctx.new_path(); ctx.arc(0, -44, 26, math.pi, 2 * math.pi); setc(ctx, hx('ff3b5c')); ctx.set_line_width(9); ctx.stroke()
        ellipse(ctx, 0, 14, 16, 12); fl(ctx, hx('ff5fa8'), 3)
        ctx.restore()


def keys(ctx, x, y, lf):
    ctx.save(); ctx.translate(x, y); ctx.rotate(0.3 * math.sin(lf * 0.5))
    ctx.arc(0, 0, 14, 0, 2 * math.pi); setc(ctx, hx('c9d0dc')); ctx.set_line_width(5); ctx.stroke()
    for k, c in enumerate((GOLD, hx('c9d0dc'))):
        ctx.save(); ctx.rotate(0.4 - 0.8 * k)
        rect_r(ctx, -6, 10, 12, 44, 3); fl(ctx, c, 3)
        ctx.restore()
    ctx.restore()


def shiver(ctx, b, lf, a=1.0):
    for e in (-1, 1):
        x = b['head'][0] + e * b['R'] * 1.25
        y = b['head'][1] + b['R'] * 0.3
        for j in range(2):
            ctx.move_to(x + e * 10 * j, y - 30 + 8 * math.sin(lf * 2 + j)); ctx.line_to(x + e * 10 * j, y + 30)
        setc(ctx, (0.4, 0.75, 1, 0.8 * a)); ctx.set_line_width(5); ctx.stroke()


def zoom_lines(ctx, x, y, u, dirn=1):
    for j in range(4):
        yy = y - 160 + 90 * j
        ctx.move_to(x - dirn * (60 + 40 * j), yy); ctx.line_to(x - dirn * (260 + 60 * j), yy)
        setc(ctx, (1, 1, 1, 0.85 * (1 - u))); ctx.set_line_width(9); ctx.stroke()


def shadows(ctx, xs):
    for x, r in xs:
        soft3d.contact_shadow(ctx, x, GND - 4, r, a=0.5)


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
    # out-of-focus potted plant bottom-left (sketch-free, it is blurred anyway)
    rect_r(c, 260, 1700, 230, 320, 34); c.set_source_rgba(1.0, 0.45, 0.3, 1); c.fill()
    for a in (-0.9, -0.4, 0.1, 0.6):
        c.save(); c.translate(375 + 150 * math.sin(a), 1630 - 90 * math.cos(a)); c.rotate(a)
        c.scale(1, 2.6); c.arc(0, 0, 52, 0, 2 * math.pi); c.restore()
        c.set_source_rgba(0.15, 0.7, 0.35, 1); c.fill()


# ------------------------------------------------------------------ shot 1: hook (also the loop)
HOOKCAM = (1450, 1340, 1.2)


def s1(f, lf=None):
    lf = f if lf is None else lf

    def chars(ctx):
        shadows(ctx, [(DOORX - 40, 90), (MOMX + 60, 140)])
        jit = 3 * math.sin(lf * 2.1)
        k = kid(ctx, lf, 'shock', 'wavy', dict(lsh=-30, lel=-120, rsh=-30, rel=-120, head=-4), x=DOORX - 40 + jit, f_=-1, pack=True)
        lunchbox(ctx, k['back'][0] - 10, k['back'][1] + 20, 0.2, 0.7)
        shiver(ctx, k, lf)
        for e, ft in enumerate((k['lfoot'], k['rfoot'])):   # snow on his socks
            for j in range(3):
                ellipse(ctx, ft[0] - 14 + 14 * j, ft[1] - 6 - 4 * (j % 2), 7, 6); setc(ctx, WHITE); ctx.fill()
        u = spring(lf, 2, 10)
        m = mom(ctx, lf, 'glare', 'shout', dict(rsh=lerp(30, 150, u), rel=lerp(-20, 40, u), lsh=20, lel=-30, torso=6, head=6))
        sweat(ctx, m['head'][0] - m['R'] * 1.0, m['head'][1] - m['R'] * 0.3, lf, 0.8)

    def txt(ctx):
        card(ctx, 'p1', f, -6 if lf == f else f - lf - 6)
        t = 1 if lf == f else pop(lf, 0, 5)
        label2(ctx, "\"YOUR...", "...SHOES?!\"", WHITE, t, 130, col2=RED, y=1420)
    z = HOOKCAM[2] + 0.03 * eio(lf / 90)
    return hybrid(f, (HOOKCAM[0], HOOKCAM[1], z), lambda c: set3d.hall(c, lf, 1.0), chars, txt,
                  shake=shake_at(lf, [0], 6, 6))


# ------------------------------------------------------------------ shot 2: wide - #1 the backpack
ASK2, YES2, ZOOM2, SLAM2, FIN2, CREAK2, PEEK2, LINE2 = 6, 34, 60, 76, 92, 112, 120, 128


def door_u(c, zoom, slam, creak):
    if c < zoom:
        return 0.0
    if c < slam - 6:
        return spring(c, zoom - 2, 6)
    if c < slam:
        return 1 - clamp((c - (slam - 6)) / 6)
    if c < creak:
        return 0.0
    return 0.55 * eio(clamp((c - creak) / 14))


def s2(f):
    c = f - 90   # 0..149

    def chars(ctx):
        shadows(ctx, [(MOMX, 140)])
        SD.backpack(ctx, 1260, 1170, 0.1, 0.75)      # hanging on the coat hooks, forgotten
        sip = FIN2 <= c < FIN2 + 16
        m = mom(ctx, c, 'smug' if c < ZOOM2 else ('happy' if c < PEEK2 else 'flat'),
                'smile' if c < ZOOM2 else ('grin' if c < PEEK2 else 'flat'),
                dict(rsh=60 if not sip else 140, rel=-120 if not sip else -150, lsh=20, lel=-20), x=MOMX - 60)
        TA.mug(ctx, m['front'][0] + 12, m['front'][1] - 10, 0.9, c)
        if c < ZOOM2:
            u = spring(c, YES2, 10)
            k = kid(ctx, c, 'happy' if c >= YES2 else 'normal', 'grin' if c >= YES2 else 'smile',
                    dict(rsh=lerp(14, 160, u), rel=-20), x=KIDX, f_=-1)
            if c >= YES2:
                sparkle(ctx, k['head'][0] + k['R'] * 1.1, k['head'][1] - k['R'] * 0.9, 18, GOLD)
        elif c < ZOOM2 + 10:
            u = eio((c - ZOOM2) / 10)
            k = kid(ctx, c, 'happy', 'grin', dict(torso=20, lsh=-60, rsh=60, lhip=30, rhip=-30), x=lerp(KIDX, DOORX + 60, u), f_=1)
            zoom_lines(ctx, k['head'][0], k['head'][1] + 160, u, 1)
        elif c >= PEEK2:
            u = spring(c, PEEK2, 10)
            kid(ctx, c, 'flat', 'wavy', dict(head=-10, rsh=20), x=DOORX - 60 - 50 * u, f_=-1)
        if c >= SLAM2 and c < SLAM2 + 10:
            SD.dust(ctx, DOORX, GND - 300, (c - SLAM2) / 10, 1.2)

    def txt(ctx):
        label(ctx, "#1: THE BACKPACK", 540, 330, 96, WHITE, 0.02, pop(c, 0, 6))
        if c < YES2:
            label2(ctx, "\"Got", "EVERYTHING?\"", WHITE, pop(c, ASK2, ASK2 + 5), 120, col2=GOLD, y=1420)
        elif c < ZOOM2:
            label(ctx, "\"YES!\"", 540, 1430, 150, GREEN, -0.03, pop(c, YES2, YES2 + 5))
        elif c < SLAM2:
            label(ctx, "*ZOOM!*", 540, 1430, 150, CYAN, 0.03, pop(c, ZOOM2, ZOOM2 + 4))
        elif c < FIN2:
            label(ctx, "*SLAM!*", 540, 1430, 160, ORANGE, -0.03, pop(c, SLAM2, SLAM2 + 4))
        elif c < CREAK2:
            label(ctx, "\"Finally.\"", 540, 1430, 140, WHITE, 0.02, pop(c, FIN2, FIN2 + 5))
        elif c < LINE2:
            label(ctx, "*creeeak...*", 540, 1430, 120, WHITE, -0.02, pop(c, CREAK2, CREAK2 + 5))
        else:
            label(ctx, "\"...my BACKPACK.\"", 540, 1430, 130, PINK, 0.02, pop(c, LINE2, LINE2 + 5))
    du = door_u(c, ZOOM2, SLAM2, CREAK2)
    return hybrid(f, (1400, 1340, 1.12 + 0.04 * eio(c / 150)), lambda cc: set3d.hall(cc, c, du), chars, txt,
                  shake=shake_at(c, [SLAM2], 8, 9))


# ------------------------------------------------------------------ shot 3: low-angle Dutch - #2 the lunch
ZOOM3, SLAM3, NOW3, CREAK3, PEEK3, LINE3, TOSS3, CATCH3 = 14, 28, 40, 66, 74, 80, 104, 120


def s3(f):
    c = f - 240   # 0..134

    def chars(ctx):
        shadows(ctx, [(MOMX, 140)])
        lunch_on_bench = c < TOSS3
        if lunch_on_bench:
            lunchbox(ctx, 1290, GND - 22, 0.0, 0.8)        # forgotten on the floor
        face_palm = PEEK3 + 4 <= c < TOSS3
        m = mom(ctx, c, 'happy' if c < PEEK3 else ('closed' if face_palm else 'glare'), 'grin' if c < PEEK3 else 'flat',
                dict(rsh=150 if face_palm else (110 if TOSS3 <= c < TOSS3 + 10 else 40), rel=-150 if face_palm else -30,
                     lsh=20, lel=-20, head=8 if face_palm else 0), x=MOMX)
        if c < ZOOM3:
            k = kid(ctx, c, 'happy', 'grin', dict(rsh=120, rel=-30), x=KIDX, f_=1, pack=True)
        elif c < ZOOM3 + 10:
            u = eio((c - ZOOM3) / 10)
            k = kid(ctx, c, 'happy', 'grin', dict(torso=20, lsh=-60, rsh=60, lhip=30, rhip=-30), x=lerp(KIDX, DOORX + 60, u), f_=1, pack=True)
            zoom_lines(ctx, k['head'][0], k['head'][1] + 160, u, 1)
        elif c >= PEEK3:
            u = spring(c, PEEK3, 10)
            catch = c >= CATCH3
            k = kid(ctx, c, 'happy' if catch else 'flat', 'smile' if catch else 'wavy',
                    dict(head=-8, rsh=100 if c >= TOSS3 else 20, rel=-40), x=DOORX - 70 - 50 * u, f_=-1, pack=True)
            if TOSS3 <= c < CATCH3:   # lunchbox arcs from Mom to the kid
                t = (c - TOSS3) / (CATCH3 - TOSS3)
                lunchbox(ctx, lerp(m['front'][0], k['front'][0], t), lerp(m['front'][1], k['front'][1], t) - 260 * math.sin(math.pi * t), t * 6, 0.8)
            elif catch:
                lunchbox(ctx, k['front'][0], k['front'][1] + 20, 0.2, 0.8)
        if SLAM3 <= c < SLAM3 + 10:
            SD.dust(ctx, DOORX, GND - 300, (c - SLAM3) / 10, 1.2)

    def txt(ctx):
        label(ctx, "#2: THE LUNCH", 540, 330, 96, WHITE, -0.02, pop(c, 0, 6))
        if c < SLAM3:
            if c >= ZOOM3:
                label(ctx, "*ZOOM!*", 540, 1430, 150, CYAN, 0.03, pop(c, ZOOM3, ZOOM3 + 4))
        elif c < NOW3:
            label(ctx, "*SLAM!*", 540, 1430, 160, ORANGE, -0.03, pop(c, SLAM3, SLAM3 + 4))
        elif c < CREAK3:
            label2(ctx, "\"Okay. NOW", "we're...\"", WHITE, pop(c, NOW3, NOW3 + 5), 120, col2=GOLD, y=1420)
        elif c < LINE3:
            label(ctx, "*creeeak...*", 540, 1430, 120, WHITE, -0.02, pop(c, CREAK3, CREAK3 + 5))
        elif c < TOSS3:
            label(ctx, "\"...my LUNCH.\"", 540, 1430, 140, PINK, 0.02, pop(c, LINE3, LINE3 + 5))
        else:
            label(ctx, "*toss!*", 540, 1430, 130, WHITE, -0.02, pop(c, TOSS3, TOSS3 + 5))
    du = door_u(c, ZOOM3, SLAM3, CREAK3)
    return hybrid(f, (1400, 1320, 1.22 + 0.04 * c / 135), lambda cc: set3d.hall(cc, c, du), chars, txt,
                  rot=-4, sy=H / 2 + 60, shake=shake_at(c, [SLAM3], 8, 9))


# ------------------------------------------------------------------ shot 4: macro insert - the sock in the snow
STEP4, SQ4, LINE4 = 10, 34, 50


def s4(f):
    c = f - 375   # 0..89

    def bgset(ctx):
        set3d.hall(ctx, c, 1.0)

    def chars(ctx):
        # giant doorstep: snow mound + a sock foot coming down into it
        ctx.save(); ctx.translate(-cam_[0] * 0, 0)
        ctx.restore()

    def txt(ctx):
        if c >= STEP4 and c < LINE4:
            label(ctx, "*squish...*", 540, 1430, 130, CYAN, 0.02, pop(c, SQ4, SQ4 + 5))
        if c >= LINE4:
            label(ctx, "\"...my SHOES.\"", 540, 1430, 140, RED, -0.02, pop(c, LINE4, LINE4 + 5))
    cam_ = (DOORX, 1500, 2.6)
    s = hybrid(f, cam_, bgset, lambda ctx: None, lambda ctx: None, fg=False, blur_bg=10)
    ctx = cairo.Context(s)
    old = (soft3d.ON[0], sketch.ON[0]); soft3d.ON[0], sketch.ON[0] = False, True
    ctx.save(); ctx.translate(0, 8 * math.sin(c * 0.1))
    # snow step (3D-ish) filling the bottom
    with HY.prop3d():
        ctx.new_path(); ctx.move_to(-100, 1250); ctx.curve_to(200, 1130, 880, 1130, 1180, 1250); ctx.line_to(1180, 2000); ctx.line_to(-100, 2000)
        ctx.close_path(); fl(ctx, hx('eef7ff'), 0)
    rnd = random.Random(4)
    for k in range(30):
        ellipse(ctx, rnd.uniform(0, 1080), rnd.uniform(1150, 1500), rnd.uniform(6, 14), rnd.uniform(3, 7))
        setc(ctx, (0.75, 0.88, 1, 0.6)); ctx.fill()
    down = eio(clamp((c - STEP4) / (SQ4 - STEP4)))
    fy = lerp(700, 1230, down)
    # leg + sock
    rect_r(ctx, 420, fy - 900, 200, 820, 70); fl(ctx, KIDC['pants'], 7)
    ctx.new_path(); ctx.move_to(420, fy - 140); ctx.line_to(620, fy - 140); ctx.line_to(620, fy - 20)
    ctx.curve_to(760, fy - 30, 820, fy + 10, 800, fy + 70); ctx.line_to(420, fy + 70); ctx.close_path(); fl(ctx, hx('f4f4ff'), 7)
    for j in range(3):
        ctx.move_to(420, fy - 120 + 22 * j); ctx.line_to(620, fy - 120 + 22 * j); setc(ctx, hx('bfc8e0')); ctx.set_line_width(5); ctx.stroke()
    if c >= SQ4:   # snow puffs + wet patch + shiver
        u = clamp((c - SQ4) / 14)
        for j in range(6):
            a = math.pi * (0.1 + 0.8 * j / 5)
            ellipse(ctx, 610 + 260 * math.cos(a) * u, fy + 60 - 120 * math.sin(a) * u, 22 * (1 - u * 0.5), 22 * (1 - u * 0.5))
            setc(ctx, (1, 1, 1, 1 - u)); ctx.fill()
        ellipse(ctx, 610, fy + 40, 150, 34); setc(ctx, (0.55, 0.7, 0.95, 0.35)); ctx.fill()
        for e in (-1, 1):
            for j in range(3):
                xx = 520 + e * (170 + 26 * j)
                ctx.move_to(xx, fy - 260 + 8 * math.sin(c * 2 + j)); ctx.line_to(xx, fy - 160)
            setc(ctx, (0.4, 0.75, 1, 0.9)); ctx.set_line_width(7); ctx.stroke()
    ctx.restore()
    soft3d.ON[0], sketch.ON[0] = old
    if c >= LINE4:
        life.react_bubble(ctx, MOM, P(eye='glare', mouth='frown', head=4 * math.sin(c * 0.5)), c, LINE4 + 2, x=860, y=640, r=105, ring=PURPLE)
    label(ctx, "#3: THE...", 540, 330, 96, WHITE, 0.02, pop(c, 0, 6))
    txt(ctx)
    return s


# ------------------------------------------------------------------ shot 5: close-up - Mom
def s5(f):
    c = f - 465   # 0..74

    def chars(ctx):
        pass

    s = hybrid(f, (MOMX, 1150, 1.9), lambda cc: set3d.hall(cc, c, 0.0), chars, lambda ctx: None, fg=False, blur_bg=14)
    ctx = cairo.Context(s)
    old = (soft3d.ON[0], sketch.ON[0]); soft3d.ON[0], sketch.ON[0] = False, True
    sh = shake_at(c, [8], 10, 10)
    ctx.save(); ctx.translate(sh * math.sin(c * 2.3), sh * math.sin(c * 3.1))
    face(ctx, MOM, P(eye=blink('glare', c, 4), mouth='shout' if c >= 8 else 'flat', head=-5 + 3 * math.sin(c * 0.6)), 540, 1040, 200)
    ctx.restore()
    if c >= 8:
        twitch(ctx, 540 + 130, 1040 - 150, c, 1.3)
    sweat(ctx, 540 - 230, 1040 - 60, c, 1.2)
    soft3d.ON[0], sketch.ON[0] = old
    label2(ctx, "\"EVERY. SINGLE.", "DAY!!\"", WHITE, pop(c, 8, 13), 120, col2=RED, y=1440)
    return s


# ------------------------------------------------------------------ shot 6: medium - twist
GO6, LOOK6, LINE6, TILT6, TW6, OOPS6 = 6, 40, 48, 64, 80, 112


def s6(f):
    c = f - 540   # 0..134
    tilt = eio(clamp((c - TILT6) / 16))

    def chars(ctx):
        shadows(ctx, [(MOMX - 20, 140), (KIDX + 30, 90)])
        u = spring(c, GO6, 10)
        froze = c >= OOPS6
        m = mom(ctx, c, 'happy' if c < LINE6 else ('shock' if c < OOPS6 else 'flat'), 'grin' if c < LINE6 else ('o' if c < OOPS6 else 'wavy'),
                dict(rsh=lerp(30, 150, u) if c < LINE6 else lerp(150, 40, spring(c, LINE6, 10)), rel=-20, lsh=20, lel=-20, head=lerp(0, 22, tilt) if c >= TILT6 else 0,
                     torso=lerp(0, 10, tilt) if c >= TILT6 else 0), x=MOMX - 20, wig=0.35 if c >= TW6 - 10 else 0.0)
        keys(ctx, m['front'][0], m['front'][1] - 30, c)
        if froze:
            sweat(ctx, m['head'][0] - m['R'] * 1.0, m['head'][1] - m['R'] * 0.3, c, 1.0)
        k = kid(ctx, c, 'normal' if c < LOOK6 else 'flat', 'smile' if c < LOOK6 else 'flat',
                dict(head=0 if c < LOOK6 else 14, rsh=20 if c < LINE6 else 60, rel=-20 if c < LINE6 else 40), x=KIDX + 30, f_=-1, pack=True, shoes=True)
        lunchbox(ctx, k['back'][0] - 6, k['back'][1] + 20, 0.2, 0.7)
        if c >= LINE6:   # arrow at the slippers
            ft = m['rfoot']
            t = pop(c, LINE6 + 4, LINE6 + 9)
            if t > 0:
                bob = 10 * math.sin(c * 0.3)
                ctx.save(); ctx.translate(ft[0] + 20, ft[1] - 120 + bob); ctx.scale(t, t)
                ctx.move_to(0, 50); ctx.line_to(-30, 0); ctx.line_to(-12, 0); ctx.line_to(-12, -50); ctx.line_to(12, -50); ctx.line_to(12, 0); ctx.line_to(30, 0); ctx.close_path()
                fl(ctx, GOLD, 4); ctx.restore()

    def txt(ctx):
        if c < LINE6:
            label2(ctx, "\"FINALLY.", "Let's GO!\"", WHITE, pop(c, GO6, GO6 + 5), 120, col2=GREEN, y=1420)
        elif c < TW6:
            label2(ctx, "\"Mom...", "your SLIPPERS.\"", WHITE, pop(c, LINE6, LINE6 + 5), 120, col2=PINK, y=1420)
        elif c < OOPS6:
            card(ctx, 'p2', f, 540 + TW6)
        else:
            card(ctx, 'p2', f, 540 + TW6)
            label(ctx, "\"...oops.\"", 540, 1440, 140, WHITE, -0.02, pop(c, OOPS6, OOPS6 + 5))
    cy = lerp(1340, GND - 120, tilt); z = lerp(1.18, 2.0, tilt)
    return hybrid(f, (lerp(1290, MOMX + 60, tilt), cy, z), lambda cc: set3d.hall(cc, c, 0.0), chars, txt)


def s_loop(f):
    return s1(f, f - 675 + 2)


SHOTS = [(0, s1), (90, s2), (240, s3), (375, s4), (465, s5), (540, s6), (675, s_loop)]
CUTS = [90, 240, 375, 465, 540, 675]


def render1(f):
    sketch.BOIL[0] = int(f) // 5          # calmer line boil
    fn = [fn for st, fn in SHOTS if st <= f][-1]
    s = fn(f)
    k, d = life.whip_k(int(f), CUTS)
    life.whip(s, k, d)
    return s


if __name__ == '__main__':
    if sys.argv[1] == 'test':
        for f in map(int, sys.argv[2:]):
            render1(f).write_to_png(f'out/v{f:04d}.png')
    elif sys.argv[1] == 'chunk':
        f0, f1 = int(sys.argv[3]), int(sys.argv[4])
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", "30", "-i", "-",
                              "-c:v", "libx264", "-profile:v", "high", "-level", "4.2", "-preset", "medium", "-crf", "17",
                              "-pix_fmt", "yuv420p", "-g", "30", sys.argv[2]], stdin=subprocess.PIPE)
        for f in range(f0, f1):
            p.stdin.write(bytes(render1(f).get_data()))
        p.stdin.close(); p.wait()
