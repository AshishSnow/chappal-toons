"""'JUST A LITTLE WHIPPED CREAM'. Original, general-audience comedy short, 22s (cosy winter-evening kitchen).
Shape (winners in the 06:00 UTC / 11:30 IST slot: 'We ONLY need milk' 1790, ice skating 1242, kid wrapped gift 1078):
a tiny allowed amount escalates 3x -> twist: the parent secretly does the same (and worse).
Hook:   kitchen medium: the kid at the table spraying a whipped-cream TOWER out of his cocoa mug, way above his head,
        wobbling; Mom frozen with her mouth open. "JUST A LITTLE!" + caption '"JUST A LITTLE" WHIPPED CREAM:'
Beat 0: wide '5 MINUTES EARLIER:' Mom sets the cocoa down *clink* -> kid "Whipped cream?" -> Mom hands the can
        "Just a LITTLE."
Beat 1: low-angle Dutch #1: *pssh.* a tiny dollop "A LITTLE." -> "...a little MORE." *PSSSH!* up to his nose
Insert: macro #2: nozzle + swirl climbing out of the mug *PSSSSSHHHH!!* (Mom bubble gasps)
Beat 3: wide tilt-up #3: kid standing ON his chair, tower to the top of the window *wobble wobble* "...PERFECT."
Close-up (the one face shot): Mom "THAT'S... ENOUGH!!" (shout)
Medium: Mom *SNATCH!* takes the can "NO. MORE." -> Dad strolls in, pulls his OWN can, head back *PSSSHHH* straight into
        his mouth, cheeks puffed. PLOT TWIST: DAD HAS HIS OWN CAN. kid *gasp!*
End:    Dad (cream mustache) hands the kid his can, wink: "Just a LITTLE." -> Mom "...unbelievable." -> hook loop."""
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
COCOA = hx('7a4426'); CREAM = hx('fffaf0')
DAD = dict(doodle.DAD, shirt=hx('8a3cff'))
N = 660
KD = 1.1
MUGX = 1100
MUGTOP = TY - 6 - 118
MOMX, KIDX = S.MOMX, S.KIDX

CAPS = {'p1': [[("\"JUST A LITTLE\"", OUT)], [("WHIPPED CREAM:", PINK)]],
        'p2': [[("PLOT TWIST:", RED)], [("DAD HAS HIS ", OUT), ("OWN CAN.", BLUE)]]}
scenes13.CAPS = CAPS
card = _card13

world = S.world
fg_props = S.fg_props
kid = S.kid
mom = S.mom
stand = S.stand


# ------------------------------------------------------------------ props
def mug(ctx, x, y, s=1.0):
    """cocoa mug; (x,y) bottom centre"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.new_path(); ctx.arc(62, -62, 34, -math.pi / 2, math.pi / 2); ink(ctx, 22); ctx.stroke()
    ctx.new_path(); ctx.arc(62, -62, 34, -math.pi / 2, math.pi / 2); setc(ctx, RED); ctx.set_line_width(13); ctx.stroke()
    rect_r(ctx, -66, -118, 132, 118, 18); fl(ctx, RED, 6)
    for j in range(3):
        ellipse(ctx, -34 + 34 * j, -60 + 10 * (j % 2), 9, 9); setc(ctx, WHITE); ctx.fill()
    ellipse(ctx, 0, -116, 62, 12); setc(ctx, COCOA); ctx.fill()
    ctx.restore()


def can(ctx, x, y, a=0.0, s=1.0, col=BLUE):
    """whipped cream can; (x,y) = nozzle tip; a = angle (0 = nozzle up)"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    poly(ctx, [(-8, 0), (8, 0), (14, 34), (-14, 34)]); fl(ctx, WHITE, 4)
    rect_r(ctx, -26, 34, 52, 24, 8); fl(ctx, hx('d8dde6'), 4)
    rect_r(ctx, -40, 56, 80, 170, 14); fl(ctx, col, 5)
    rect_r(ctx, -40, 104, 80, 60, 4); fl(ctx, WHITE, 3)
    ellipse(ctx, 0, 134, 20, 16); setc(ctx, PINK); ctx.fill()
    ellipse(ctx, -22, 90, 8, 22); setc(ctx, (1, 1, 1, 0.5)); ctx.fill()
    ctx.restore()


def spray(ctx, x, y, a, lf, n=6, s=1.0):
    """little cream puffs shooting out of a nozzle at angle a (0 = up)"""
    for j in range(n):
        ph = ((lf * 0.35 + j / n) % 1)
        d = 20 + 90 * ph * s
        px = x + math.sin(a) * d + 8 * math.sin(j * 2.1 + lf)
        py = y - math.cos(a) * d
        ellipse(ctx, px, py, (14 + 10 * ph) * s, (12 + 8 * ph) * s); fl(ctx, CREAM, 3)


def tower(ctx, x, y, h, lf, wob=0.0, topx=None, w0=64):
    """whipped cream tower from (x,y) up h px; sways; top drifts to topx"""
    if h <= 4:
        return (x, y)
    step = 30
    n = max(1, int(h / step))
    tx = x if topx is None else topx
    for i in range(n + 1):
        t = i / max(n, 1)
        sway = wob * 60 * math.sin(lf * 0.35) * t * t
        cx = lerp(x, tx, t * t) + sway + 6 * math.sin(i * 1.7)
        cy = y - i * step
        w = w0 * (1 - 0.45 * t) * (1 + 0.08 * math.sin(i * 2.3))
        ellipse(ctx, cx, cy, w, 26); fl(ctx, CREAM, 4)
        ctx.new_path(); ctx.arc(cx, cy - 4, w * 0.75, 0.3, 1.2); setc(ctx, (0.85, 0.8, 0.75, 0.7)); ctx.set_line_width(3); ctx.stroke()
    t = 1
    cx = tx + wob * 60 * math.sin(lf * 0.35); cy = y - n * step
    ctx.new_path(); ctx.move_to(cx - w0 * 0.5, cy - 4); ctx.curve_to(cx - 10, cy - 40, cx + 4, cy - 60, cx + 18, cy - 70)
    ctx.curve_to(cx + 8, cy - 40, cx + w0 * 0.5, cy - 20, cx + w0 * 0.5, cy - 4); ctx.close_path(); fl(ctx, CREAM, 4)
    return (cx, cy - 60)


def chair(ctx, x, y=GND, lf=0):
    rect_r(ctx, x + 66, y - 480, 22, 260, 8); fl(ctx, hx('a0603a'), 4)
    rect_r(ctx, x - 90, y - 230, 180, 26, 8); fl(ctx, hx('c47a3e'), 5)
    for lx in (x - 80, x + 64):
        rect_r(ctx, lx, y - 206, 16, 206, 6); fl(ctx, hx('a0603a'), 4)
    yy = y - 230
    for j, (col, hh, w) in enumerate(((RED, 90, 170), (GREEN, 80, 150), (BLUE, 100, 160), (GOLD, 100, 140))):
        dx = 8 * math.sin(lf * 0.4 + j) * (j / 3)
        rect_r(ctx, x - w / 2 + dx + (j % 2) * 10 - 5, yy - hh, w, hh, 8); fl(ctx, col, 5)
        ctx.rectangle(x - w / 2 + dx + (j % 2) * 10 + 5, yy - hh + 16, w - 20, 8); setc(ctx, (1, 1, 1, 0.7)); ctx.fill()
        yy -= hh


def wobble_marks(ctx, x, y, r, lf):
    for sd in (-1, 1):
        for j in range(2):
            ctx.new_path(); ctx.arc(x, y, r + 24 * j, math.pi + sd * 0.0 - 0.3 if sd < 0 else -0.3, math.pi + 0.3 if sd < 0 else 0.3)
            setc(ctx, (1, 1, 1, 0.85)); ctx.set_line_width(7); ctx.stroke()


def dad(ctx, lf, eye='happy', mouth='smile', p=None, x=1700, f_=-1, g=GND):
    br = breathe(lf, 1)
    q = dict(eye=blink(eye, lf, 1), mouth=mouth, torso=br['torso'], head=br['head'], lsh=14, lel=-10, rsh=14, rel=-10)
    q.update(p or {})
    return stand(ctx, DAD, x, KD, P(**q), f_, g)


def cheeks(ctx, d, a=1.0):
    for sd in (-1, 1):
        ellipse(ctx, d['head'][0] + sd * d['R'] * 0.66, d['head'][1] + d['R'] * 0.32, d['R'] * 0.3, d['R'] * 0.24)
        setc(ctx, (1, 0.62, 0.66, 0.6 * a)); ctx.fill()


def mustache(ctx, d):
    hx_, hy = d['head']; R = d['R']
    for j in range(5):
        ellipse(ctx, hx_ - R * 0.4 + R * 0.2 * j, hy + R * 0.42 + 4 * (j % 2), R * 0.16, R * 0.11); fl(ctx, CREAM, 3)


def blurred(ctx, cx, cy, z, lf):
    tmp = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    t = cairo.Context(tmp); cam(t, cx, cy, z, 0, 0, lf); world(t, lf); scenes84.table(t, plate=False)
    tmp.flush()
    a = np.ndarray((H, tmp.get_stride() // 4, 4), np.uint8, tmp.get_data())
    a[...] = cv2.GaussianBlur(a, (0, 0), 14); tmp.mark_dirty()
    ctx.set_source_surface(tmp, 0, 0); ctx.paint()


def kid_spraying(ctx, lf, h, eye='sparkle', mouth='grin', x=KIDX, stand_chair=False, wob=0.4, spraying=True):
    """kid holding the can above the tower; tower height h from the mug"""
    p = dict(rsh=150, rel=-20, lsh=40, lel=-60, head=-10 + 3 * math.sin(lf * 0.4))
    if stand_chair:
        p.update(rsh=120, rel=-40, lsh=60, lel=-60, head=-14, torso=-4)
        d = stand(ctx, S.KID, x, S.KK, P(eye=blink(eye, lf, 2), mouth=mouth, **p), -1, GND - 600 + 3 * math.sin(lf * 0.4))
    else:
        d = kid(ctx, lf, eye, mouth, p=p, x=x)
    return d


def scene_tower(ctx, lf, h, wob, eye='happy', mouth='grin', mom_pose='shock', on_chair=False, spraying=True, kidx=KIDX):
    world(ctx, lf)
    m = None
    if mom_pose:
        if mom_pose == 'shock':
            m = mom(ctx, lf, 'shock', 'o', p=dict(lsh=150, lel=-150, rsh=150, rel=-150, torso=-6, head=-8 + 3 * math.sin(lf * 0.7)))
        else:
            m = mom(ctx, lf, *mom_pose)
    if on_chair:
        chair(ctx, kidx + 20, GND, lf)
    d = kid_spraying(ctx, lf, h, eye, mouth, x=kidx, stand_chair=on_chair)
    scenes84.table(ctx, plate=False)
    mug(ctx, MUGX, TY - 6)
    if on_chair:
        top = held_tower(ctx, d, lf, wob, spraying)
        return d, m, top
    top = tower(ctx, MUGX, MUGTOP + 10, h, lf, wob)
    return d, m, top


CA = math.pi - 0.6


def held_tower(ctx, d, lf, wob, spraying=True, hmax=2000):
    hx_, hy = d['front']
    nx, ny = hx_ + 60, hy + 88
    tx, ty = nx + 26, ny + 36
    h = min(hmax, (MUGTOP + 10) - ty - 60)
    top = tower(ctx, MUGX, MUGTOP + 10, h, lf, wob * 0.3, topx=tx - wob * 0.3 * 60 * math.sin(lf * 0.35))
    can(ctx, nx, ny, CA, 0.85)
    if spraying:
        spray(ctx, nx, ny, CA, lf, 5, 0.5)
    return top


# ------------------------------------------------------------------ shot 1: hook
HOOKCAM = (1060, 1030, 0.92)
HOOKH = 700


def s1(ctx, f, lf=None):
    lf = f if lf is None else lf
    z = HOOKCAM[2] + 0.04 * eio(pop(lf, 0, 60))
    cam_ = (HOOKCAM[0], HOOKCAM[1], z)
    ctx.save(); cam(ctx, *cam_, 0, shake_at(lf, [0], 5, 8), f)
    d, m, top = scene_tower(ctx, lf, HOOKH + 10 * math.sin(lf * 0.2), 0.7, 'happy', 'grin', on_chair=True, kidx=MUGX)
    wobble_marks(ctx, top[0], top[1] + 200, 100, lf)
    ctx.restore()
    card(ctx, 'p1', f, -6 if lf == f else f - lf - 6)
    t = 1 if lf == f else pop(lf, 0, 3)
    label(ctx, "*PSSSSHHHH!*", 540, 1440, 140, CYAN, -0.03, t)
    return cam_


# ------------------------------------------------------------------ shot 2: wide - 5 MINUTES EARLIER
CLINK2, ASK2, HAND2 = 14, 34, 60


def s2(ctx, f):
    c = f - 60   # 0..89
    cam_ = (1040, 1180, 0.86 + 0.03 * c / 90)
    ctx.save(); cam(ctx, *cam_, 0, shake_at(c, [CLINK2], 3, 5), f)
    world(ctx, c)
    hand = c >= HAND2
    m = mom(ctx, c, 'happy', 'smile' if c < HAND2 else 'smug', x=MOMX + 200,
            p=dict(rsh=lerp(30, 95, spring(c, HAND2, 6)) if hand else (95 if c < CLINK2 + 8 else 30), rel=-10, lsh=14, lel=-20))
    d = kid(ctx, c, 'sparkle' if c >= ASK2 else 'happy', 'grin' if c >= ASK2 else 'smile',
            p=dict(rsh=95 if c >= HAND2 + 6 else 40, rel=-10 if c >= HAND2 + 6 else -60, head=-4 + (4 * math.sin(c * 0.8) if c >= ASK2 else 0)))
    scenes84.table(ctx, plate=False)
    drop = spring(c, 2, 7)
    mug(ctx, MUGX, TY - 6 - 140 * (1 - drop))
    for j in range(3):   # steam
        ph = (c * 0.035 + j / 3) % 1
        ellipse(ctx, MUGX - 30 + 30 * j + 10 * math.sin(ph * 6 + j), MUGTOP - 30 - 140 * ph, 12 + 18 * ph, 9 + 12 * ph)
        setc(ctx, (1, 1, 1, 0.5 * (1 - ph))); ctx.fill()
    if hand:
        u = spring(c, HAND2, 8)
        hx0, hy0 = m['front']; kx, ky = d['front']
        can(ctx, lerp(hx0, kx, u * 0.6) + 10, lerp(hy0, ky, u * 0.6) - 70, 0.2, 0.9)
    ctx.restore()
    label(ctx, "5 MINUTES EARLIER:", 540, 330, 86, WHITE, 0.02, pop(c, 0, 4))
    if c < ASK2:
        label(ctx, "\"Cocoa's ready!\"", 540, 1440, 120, GOLD, -0.03, pop(c, CLINK2 - 6, CLINK2 - 3))
    elif c < HAND2:
        label(ctx, "\"WHIPPED CREAM?\"", 540, 1440, 124, PINK, 0.03, pop(c, ASK2, ASK2 + 3))
    else:
        label2(ctx, "\"Okay... just", "a LITTLE.\"", WHITE, pop(c, HAND2, HAND2 + 3), 120, col2=GOLD, y=1420)
    return cam_


# ------------------------------------------------------------------ shot 3: low-angle Dutch - #1 a little / a little more
PSH3, LIT3, MORE3, BIG3 = 8, 22, 44, 54


def s3(ctx, f):
    c = f - 150   # 0..89
    cam_ = (1080, 1080, 1.18 + 0.04 * c / 90)
    if c < MORE3:
        h = 20 * spring(c, PSH3, 5)
    else:
        h = lerp(20, 250, eio(clamp((c - BIG3) / 22)))
    ctx.save(); cam(ctx, *cam_, -5, shake_at(c, [BIG3], 5, 6), f, sy=H / 2 + 60)
    world(ctx, c)
    d = kid(ctx, c, 'happy' if c < MORE3 else 'sparkle', 'smile' if c < MORE3 else 'grin',
            p=dict(rsh=lerp(110, 150, clamp((c - BIG3) / 22)) if c >= BIG3 else 110, rel=-40, lsh=40, lel=-60, head=-6))
    scenes84.table(ctx, plate=False)
    mug(ctx, MUGX, TY - 6)
    top = tower(ctx, MUGX, MUGTOP + 10, h, c, 0.15, w0=58)
    if h < 200:
        nx, ny = MUGX + 10, MUGTOP - 60 - max(0, h - 40)
        can(ctx, nx, ny, math.pi, 0.95)
        if PSH3 <= c < PSH3 + 6 or c >= BIG3:
            spray(ctx, nx, ny, math.pi, c, 4, 0.5)
    else:
        can(ctx, top[0] + 6, top[1] - 40, math.pi, 0.95)
        spray(ctx, top[0] + 6, top[1] - 40, math.pi, c, 5, 0.6)
    ctx.restore()
    label(ctx, "#1", 240, 330, 100, WHITE, 0.03, pop(c, 0, 4))
    if c < LIT3:
        label(ctx, "*pssh.*", 540, 1440, 130, CYAN, -0.03, pop(c, PSH3, PSH3 + 3))
    elif c < MORE3:
        label(ctx, "\"A LITTLE.\"", 540, 1440, 140, WHITE, 0.03, pop(c, LIT3, LIT3 + 3))
    elif c < BIG3 + 6:
        label2(ctx, "\"...a little", "MORE.\"", WHITE, pop(c, MORE3, MORE3 + 3), 120, col2=GOLD, y=1420)
    else:
        label(ctx, "*PSSSH!*", 540, 1440, 160, CYAN, -0.04, pop(c, BIG3 + 6, BIG3 + 9))
    return cam_


# ------------------------------------------------------------------ shot 4: macro insert - #2 the nozzle
GASP4 = 26


def s4(ctx, f):
    c = f - 240   # 0..64
    blurred(ctx, MUGX, 1150, 1.9, c)
    ctx.save(); cam(ctx, 540, 960, 1.0 + 0.05 * c / 65, 3, shake_at(c, [2], 6, 6), f)
    rise = 360 * c / 65
    # giant mug at the bottom, swirl climbing out of frame
    ctx.save(); ctx.translate(540, 1800); ctx.scale(3.2, 3.2)
    mug(ctx, 0, 0)
    ctx.restore()
    tower(ctx, 520, 1800 - 118 * 3.2 + 30, 360 + rise * 0.5, c, 0.25, w0=170)
    tx = 520 + 0.25 * 60 * math.sin(c * 0.35)
    can(ctx, tx + 10, 1800 - 118 * 3.2 + 30 - 360 - rise * 0.5 - 150, math.pi, 2.4)
    spray(ctx, tx + 10, 1800 - 118 * 3.2 + 30 - 360 - rise * 0.5 - 150, math.pi, c, 7, 1.6)
    ctx.restore()
    if c >= GASP4:
        life.react_bubble(ctx, S.MOM, P(eye='shock', mouth='o', head=3 * math.sin(c * 0.5)), c, GASP4, x=830, y=700, r=110, ring=PINK)
    label(ctx, "#2", 240, 340, 100, WHITE, 0.03, pop(c, 0, 4))
    label(ctx, "*PSSSSSHHHH!!*", 540, 1440, 130, CYAN, -0.03, pop(c, 3, 6))
    return (540, 960, 1.0)


# ------------------------------------------------------------------ shot 5: wide tilt-up - #3 on the chair
UP5, PERF5 = 30, 58


def s5(ctx, f):
    c = f - 305   # 0..89
    u = eio(clamp((c - 4) / 40))
    cam_ = (1060, lerp(1200, 1110, u), lerp(1.06, 0.92, u))
    h = lerp(150, 700, eio(clamp(c / 50)))
    ctx.save(); cam(ctx, *cam_, 2, 0, f)
    world(ctx, c)
    m = mom(ctx, c, 'shock', 'o', p=dict(lsh=150, lel=-150, rsh=150, rel=-150, torso=-6, head=-8 + 3 * math.sin(c * 0.7)))
    chair(ctx, MUGX + 20, GND, c)
    d = stand(ctx, S.KID, MUGX, S.KK, P(eye=blink('sparkle' if c < PERF5 else 'smug', c, 2), mouth='grin',
                                            rsh=120, rel=-40, lsh=60, lel=-60, head=-14, torso=-4), -1, GND - 600 + 3 * math.sin(c * 0.4))
    scenes84.table(ctx, plate=False)
    mug(ctx, MUGX, TY - 6)
    top = held_tower(ctx, d, c, 0.9, c < PERF5, hmax=h)
    if c >= PERF5:
        wobble_marks(ctx, top[0], top[1] + 200, 110, c)
        sparkle(ctx, top[0] + 120, top[1] - 40, 26 + 6 * math.sin(c * 0.5), GOLD)
    ctx.restore()
    label(ctx, "#3", 240, 340, 100, WHITE, 0.03, pop(c, 0, 4))
    if c < UP5:
        label(ctx, "*PSSSSSHHH!*", 540, 1440, 130, CYAN, -0.03, pop(c, 2, 5))
    elif c < PERF5:
        label(ctx, "*wobble... wobble...*", 540, 1440, 104, WHITE, 0.03, pop(c, UP5, UP5 + 3))
    else:
        label(ctx, "\"...PERFECT.\"", 540, 1440, 140, GOLD, -0.03, pop(c, PERF5, PERF5 + 3))
    return cam_


# ------------------------------------------------------------------ shot 6: close-up Mom - THAT'S ENOUGH
SHOUT6 = 12


def s6(ctx, f):
    c = f - 395   # 0..54
    blurred(ctx, MOMX, 1150, 1.8, c)
    ctx.save(); cam(ctx, 540, 960, 1.04 + 0.06 * c / 55, 0, shake_at(c, [SHOUT6], 8, 8), f)
    MOM = S.MOM
    rect_r(ctx, 540 - 46, 980, 92, 140, 20); fl(ctx, MOM['skin'], 6)
    rect_r(ctx, 540 - 330, 1080, 660, 1000, 230); fl(ctx, MOM['shirt'], 7)
    R = 205
    ctx.save(); ctx.translate(540, 860); ctx.rotate(math.radians(3 * math.sin(c * 0.6) if c >= SHOUT6 else 0))
    if c < SHOUT6:
        doodle.head(ctx, R, MOM, P(eye=blink('shock', c, 4), mouth='o'), 1, 6)
    else:
        doodle.head(ctx, R, MOM, P(eye='glare', mouth='shout'), 1, 6)
    ctx.restore()
    if c >= SHOUT6:
        twitch(ctx, 540 + R * 0.75, 860 - R * 0.95, c, 1.2)
        rays(ctx, 540, 860, 260, 460, 0.5 + 0.2 * math.sin(c), RED, 0.35)
    ctx.restore()
    if c < SHOUT6:
        label(ctx, "*gasp!*", 540, 1440, 140, WHITE, -0.03, pop(c, 1, 4))
    else:
        label2(ctx, "\"THAT'S...", "ENOUGH!!\"", WHITE, pop(c, SHOUT6, SHOUT6 + 3), 140, col2=RED, y=1420)
    return (540, 960, 1.0)


# ------------------------------------------------------------------ shot 7: medium - SNATCH / Dad's own can
SNATCH7, NOMORE7, DADIN7, PSH7, CARD7, GASP7 = 4, 16, 36, 58, 66, 72


def s7(ctx, f):
    c = f - 450   # 0..119
    pan = eio(clamp((c - DADIN7) / 18))
    cam_ = (lerp(1060, 1330, pan), 1170, 0.92 + 0.03 * eio(c / 120))
    ctx.save(); cam(ctx, *cam_, 0, shake_at(c, [SNATCH7], 6, 6), f)
    world(ctx, c)
    snatched = c >= SNATCH7
    turn = c >= DADIN7 + 10
    m = mom(ctx, c, 'glare' if not turn else 'shock', 'flat' if not turn else 'o', x=MOMX + 260, f_=1,
            p=dict(rsh=lerp(30, 150, spring(c, SNATCH7, 4)) if c < NOMORE7 + 10 else 60, rel=-20 if c < NOMORE7 + 10 else -110,
                   lsh=60, lel=-110, head=-4))
    if snatched:
        mx, my = m['front']
        can(ctx, mx + 10, my - 160, 0.1, 0.85)
    gasp = c >= GASP7
    d = kid(ctx, c, 'shock' if gasp else 'sad' if snatched else 'sparkle', 'o' if gasp else 'wavy' if snatched else 'grin',
            p=dict(lsh=40, lel=-60, rsh=70, rel=-60, head=-4), x=KIDX + 90)
    scenes84.table(ctx, plate=False)
    mug(ctx, MUGX, TY - 6)
    tower(ctx, MUGX, MUGTOP + 10, 300, c, 0.3)
    # Dad strolls in from the right
    if c >= DADIN7:
        u = eio(clamp((c - DADIN7) / 14))
        dx = lerp(2200, 1620, u)
        walk = math.sin(c * 0.6) * 20 * (1 - clamp((c - DADIN7 - 14) / 4))
        if c < PSH7:
            dd = dad(ctx, c, 'happy', 'smile', x=dx, f_=-1, p=dict(lhip=walk, rhip=-walk, rsh=14, rel=-10, lsh=60, lel=-100))
            if c >= DADIN7 + 14:
                bx, by = dd['front']
                can(ctx, bx, by - 110, -0.2, 0.85, ORANGE)
        else:
            dd = dad(ctx, c, 'closed', 'o', x=dx, f_=-1, p=dict(head=-14, torso=-6, rsh=14, lsh=120, lel=-80))
            hx_, hy = dd['head']; R = dd['R']
            mx_, my_ = hx_ - R * 0.25, hy + R * 0.4
            nx, ny = mx_ - 70, my_ - 80
            can(ctx, nx, ny, 2.45, 0.85, ORANGE)
            for j in range(4):
                ph = ((c * 0.35 + j / 4) % 1)
                ellipse(ctx, lerp(nx, mx_, ph), lerp(ny, my_, ph), 12 + 4 * ph, 10 + 3 * ph); fl(ctx, CREAM, 3)
            cheeks(ctx, dd, clamp((c - PSH7) / 8))
            dd['R'] = R
    ctx.restore()
    if c >= CARD7:
        card(ctx, 'p2', c, CARD7, 200)
    if c < NOMORE7:
        label(ctx, "*SNATCH!*", 540, 1440, 160, ORANGE, -0.03, pop(c, SNATCH7, SNATCH7 + 3))
    elif c < DADIN7:
        label(ctx, "\"NO. MORE.\"", 540, 1440, 160, RED, 0.03, pop(c, NOMORE7, NOMORE7 + 3))
    elif c < PSH7:
        label(ctx, "*whistle whistle*", 540, 1440, 110, WHITE, -0.03, pop(c, DADIN7 + 4, DADIN7 + 7))
    elif c < GASP7:
        label(ctx, "*PSSSSHHHH!*", 540, 1440, 140, CYAN, 0.03, pop(c, PSH7, PSH7 + 3))
    else:
        label(ctx, "\"DAD?!\"", 540, 1440, 170, GOLD, -0.04, pop(c, GASP7, GASP7 + 3))
    return cam_


# ------------------------------------------------------------------ shot 8: medium-close - Dad hands it over
HAND8, UNB8 = 16, 34


def s8(ctx, f):
    c = f - 570   # 0..44
    cam_ = (1420, 1120, 1.12 + 0.03 * eio(c / 45))
    ctx.save(); cam(ctx, *cam_, -3, 0, f)
    world(ctx, c)
    d = kid(ctx, c, 'sparkle' if c >= HAND8 else 'shock', 'grin' if c >= HAND8 else 'o', p=dict(rsh=95 if c >= HAND8 + 4 else 40, rel=-10, head=-4), x=KIDX + 90)
    dd = dad(ctx, c, 'smug', 'grin', x=1660, f_=-1, p=dict(lsh=lerp(30, 90, spring(c, HAND8, 6)), lel=-10, head=6))
    mustache(ctx, dd)
    scenes84.table(ctx, plate=False)
    mug(ctx, MUGX, TY - 6)
    tower(ctx, MUGX, MUGTOP + 10, 300, c, 0.3)
    bx, by = dd['front']
    can(ctx, bx - 10, by - 110, 0.15, 0.85, ORANGE)
    if c >= HAND8:
        sparkle(ctx, dd['head'][0] - dd['R'] * 1.2, dd['head'][1] - dd['R'] * 0.8, 24, GOLD)
    ctx.restore()
    if c >= UNB8:
        life.react_bubble(ctx, S.MOM, P(eye='closed', mouth='wavy', head=6), c, UNB8, x=260, y=720, r=115, ring=PINK)
    if c < UNB8:
        label2(ctx, "\"Psst... just", "a LITTLE.\"", WHITE, pop(c, HAND8 - 10, HAND8 - 7), 116, col2=GOLD, y=1420)
    else:
        label(ctx, "\"...unbelievable.\"", 540, 1440, 120, WHITE, -0.03, pop(c, UNB8, UNB8 + 3))
    return cam_


def s_loop(ctx, f):
    return s1(ctx, f, f - 615 + 2)


SHOTS = [(0, s1), (60, s2), (150, s3), (240, s4), (305, s5), (395, s6), (450, s7), (570, s8), (615, s_loop)]
CUTS = [60, 150, 240, 305, 395, 450, 570, 615]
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
                              "-i", "out/whipped_cream_audio.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-profile:v", "high", "-level", "4.2",
                              "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-g", "30", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                              "-shortest", "-movflags", "+faststart", sys.argv[2]], stdin=subprocess.PIPE)
        for f in range(N):
            p.stdin.write(bytes(render1(f).get_data()))
        p.stdin.close(); p.wait()
