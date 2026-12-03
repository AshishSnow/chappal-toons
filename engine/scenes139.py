"""'TOO TIRED FOR SCHOOL... SNOW DAY!'. Original, general-audience comedy short, 22s (front hallway, winter morning).
Shape (winner in the good slots: Can't wake up for school / SATURDAY 1942, We ONLY need milk 1790): the kid has NO
energy for the boring thing -> 3 escalating beats -> one magic word and he's at 100% -> twist: the parent is the same.
Hook:   cosy front-hallway medium shot: the kid MELTED flat on the floor in his school clothes, backpack on top of him,
        Mom holding up one boot, glaring; zombie Dad slumped by the coat hooks with coffee "I'm too... TIRED..."
        + caption 'SCHOOL MORNING:'.
Beat 1: low-angle Dutch montage: #1 THE BOOTS (leg flops *flop.* boot flies) / #2 THE COAT (noodle arms slide out)
        / #3 THE BACKPACK (stood up -> *THUD!* flattened "...too HEAVY.", Dad bubble yawns)
Insert: macro: Dad's phone *BZZT!* "SCHOOL CLOSED - SNOW DAY!"
Wide:   "...snow day?" -> kid's eyes snap open *ZING!* -> *ZOOOM!* he's at the door in a full snowsuit with a sled
        "LET'S GO!!"
Close-up (the one face shot): Mom "TOO... WEAK?!"
Twist:  *ding!* Dad's phone "OFFICE CLOSED TOO!" -> *ZOOOM!* Dad in a snowsuit + goggles next to the kid "WHEEE!!"
        both out the door *SLAM!* PLOT TWIST: DAD GOT A SNOW DAY TOO. Mom alone with the boot "...unbelievable."
End:    'THE NEXT MORNING:' *BZZT* "SCHOOL IS OPEN." -> *FLOMP! FLOMP!* kid AND Dad melted on the floor
        "too... TIRED..." -> hook loop."""
from eng3 import *
import doodle, sys, subprocess, random
import numpy as np, cv2
from doodle import INK, fl, ink, draw
from scenes6 import pop, sparkle, shake_at
from scenes32 import label, rect_r, face, rays
from scenes48 import label2
from scenes58 import sweat, twitch
from scenes85 import hat, snow_fall
import scenes130 as PD
import scenes13
from scenes13 import card as _card13
import life
from life import blink, spring, breathe

_F = [0.0]
PD._F = _F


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
KID = dict(doodle.BOY, hood=False, shades=False, shirt=hx('ffc93c'), pants=hx('3d7bff'), shoes=hx('ffffff'), sleeve=1.0)
KID_S = dict(KID, shirt=hx('ff3b5c'), pants=hx('1f8bff'), shoes=hx('2b2b3a'))
DAD = dict(doodle.DAD, shirt=hx('9fb3c8'), pants=hx('5a5f7a'), shoes=hx('7a4a2c'), sleeve=1.0)
DAD_S = dict(DAD, shirt=hx('ff8a1f'), pants=hx('2f9e6a'), shoes=hx('2b2b3a'))
MOM = dict(doodle.MOM_G, shirt=hx('ff5fa8'), pants=hx('2f4a8a'), shoes=hx('ffc93c'), sleeve=1.0)
N = 660
FLOOR, GND = PD.FLOOR, PD.GND
KM, KK, KD = 1.08, 0.94, 1.1
MOMX, KIDX, DADX, DOORX = 700, 1010, 1330, 1630
BOOT = hx('8a4a2c')

CAPS = {'p1': [[("SCHOOL ", OUT), ("MORNING:", BLUE)]],
        'p2': [[("PLOT TWIST:", RED)], [("DAD GOT A ", OUT), ("SNOW DAY TOO.", BLUE)]]}
scenes13.CAPS = CAPS
card = _card13


# ------------------------------------------------------------------ props
def boot(ctx, x, y, a=0.0, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    poly(ctx, [(-26, -70), (22, -70), (24, 10), (66, 18), (70, 44), (-30, 44)]); fl(ctx, BOOT, 4)
    rect_r(ctx, -34, -82, 64, 22, 10); fl(ctx, hx('f7fbff'), 4)
    ctx.move_to(-30, 34); ctx.line_to(70, 34); ink(ctx, 3); ctx.stroke()
    ctx.restore()


def backpack(ctx, x, y, a=0.0, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    rect_r(ctx, -70, -90, 140, 180, 34); fl(ctx, PURPLE, 5)
    rect_r(ctx, -50, 10, 100, 64, 16); fl(ctx, hx('b98cff'), 4)
    rect_r(ctx, -40, -76, 80, 14, 7); fl(ctx, GOLD, 3)
    ctx.restore()


def sled(ctx, x, y, s=1.0, a=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    rect_r(ctx, -110, -26, 220, 30, 12); fl(ctx, RED, 5)
    ctx.move_to(-120, 18); ctx.line_to(100, 18); ctx.curve_to(150, 18, 150, -30, 120, -40)
    ink(ctx, 14); ctx.stroke()
    ctx.move_to(-120, 18); ctx.line_to(100, 18); ctx.curve_to(150, 18, 150, -30, 120, -40)
    setc(ctx, GOLD); ctx.set_line_width(7); ctx.stroke()
    ctx.restore()


def phone(ctx, x, y, s=1.0, a=0.0, l1="SNOW DAY!", l2="SCHOOL CLOSED", lit=1.0, col=BLUE):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    rect_r(ctx, -60, -110, 120, 220, 22); fl(ctx, hx('2b2b3a'), 4)
    rect_r(ctx, -50, -96, 100, 192, 12); setc(ctx, hx('1d2a4a')); ctx.fill()
    if lit > 0:
        rect_r(ctx, -46, -70, 92, 70, 10); setc(ctx, (1, 1, 1, lit)); ctx.fill()
        ellipse(ctx, -32, -56, 8, 8); setc(ctx, col); ctx.fill()
        text(ctx, l1, 2, -38, 15, col, ow=0, shadow=False)
        text(ctx, l2, 0, -16, 10, OUT, ow=0, shadow=False)
    ctx.restore()


def snow_window(ctx, lf, x0=110, y0=560, w=290, h=330):
    rect_r(ctx, x0 - 18, y0 - 18, w + 36, h + 36, 10); fl(ctx, WHITE, 5)
    ctx.save(); ctx.rectangle(x0, y0, w, h); ctx.clip()
    ctx.set_source(vgrad(ctx, 0, y0, 0, y0 + h, [(0, hx('9cc8ff')), (1, hx('e6f3ff'))])); ctx.paint()
    for k in range(3):
        poly(ctx, [(x0 - 20 + 110 * k, y0 + h), (x0 + 40 + 110 * k, y0 + h - 160), (x0 + 100 + 110 * k, y0 + h)]); fl(ctx, hx('2f9e6a'), 3)
        poly(ctx, [(x0 + 18 + 110 * k, y0 + h - 100), (x0 + 40 + 110 * k, y0 + h - 160), (x0 + 62 + 110 * k, y0 + h - 100)]); setc(ctx, WHITE); ctx.fill()
    ellipse(ctx, x0 + w / 2, y0 + h + 20, w, 60); setc(ctx, WHITE); ctx.fill()
    rnd = random.Random(9)
    for k in range(22):
        sx = x0 + (rnd.uniform(0, w) + 12 * math.sin(lf * 0.06 + k)) % w
        sy = y0 + (rnd.uniform(0, h) + lf * rnd.uniform(2, 4)) % h
        ellipse(ctx, sx, sy, 5, 5); setc(ctx, WHITE); ctx.fill()
    ctx.restore()
    ctx.move_to(x0 + w / 2, y0); ctx.line_to(x0 + w / 2, y0 + h); ctx.move_to(x0, y0 + h / 2); ctx.line_to(x0 + w, y0 + h / 2)
    ink(ctx, 10); ctx.stroke()
    ctx.move_to(x0 + w / 2, y0); ctx.line_to(x0 + w / 2, y0 + h); ctx.move_to(x0, y0 + h / 2); ctx.line_to(x0 + w, y0 + h / 2)
    setc(ctx, WHITE); ctx.set_line_width(6); ctx.stroke()
    # curtains, gently swaying
    for sd in (-1, 1):
        sw = 8 * math.sin(lf * 0.07 + sd)
        bx = x0 - 30 if sd < 0 else x0 + w + 30
        poly(ctx, [(bx - 36, y0 - 40), (bx + 36, y0 - 40), (bx + 30 + sw - 50 * sd, y0 + h + 40), (bx - 30 + sw, y0 + h + 40)])
        fl(ctx, hx('ffb35c'), 4)
    rect_r(ctx, x0 - 90, y0 - 52, w + 180, 20, 10); fl(ctx, hx('a8683e'), 4)


def hooks(ctx, lf, coats=True):
    rect_r(ctx, 1110, 1000, 330, 30, 10); fl(ctx, hx('c98a52'), 4)
    for k in range(4):
        ellipse(ctx, 1150 + k * 85, 1040, 10, 14); fl(ctx, GOLD, 3)
    if coats:
        sw = 4 * math.sin(lf * 0.08)
        poly(ctx, [(1150, 1036), (1100 + sw, 1240), (1205 + sw, 1240)]); fl(ctx, RED, 4)        # kid's puffy coat
        for j in range(3):
            ctx.move_to(1120 + sw, 1100 + 45 * j); ctx.line_to(1190 + sw, 1100 + 45 * j)
        setc(ctx, dark(RED, 0.8)); ctx.set_line_width(4); ctx.stroke()
        poly(ctx, [(1405, 1036), (1360 - sw, 1200), (1450 - sw, 1200)]); fl(ctx, hx('2f9e6a'), 4)  # scarf
        ellipse(ctx, 1320, 1060, 38, 26); fl(ctx, BLUE, 4)                                      # beanie


def boot_tray(ctx):
    rect_r(ctx, 1370, FLOOR - 10, 190, 26, 8); fl(ctx, hx('6f8fc0'), 4)
    boot(ctx, 1410, FLOOR - 50, 0, 0.7)
    boot(ctx, 1500, FLOOR - 50, 0, 0.7)


def open_door(ctx, u, lf):
    """u 0..1 swing open: shows the snowy morning outside"""
    if u <= 0:
        return
    x0, x1, top = 1500, 1760, 940
    ctx.save(); ctx.rectangle(x0, top, x1 - x0, FLOOR - top); ctx.clip()
    ctx.set_source(vgrad(ctx, 0, top, 0, FLOOR, [(0, hx('bfe0ff')), (1, hx('ffffff'))])); ctx.paint()
    poly(ctx, [(x0 + 20, FLOOR - 120), (x0 + 90, FLOOR - 330), (x0 + 160, FLOOR - 120)]); fl(ctx, hx('2f9e6a'), 4)
    ellipse(ctx, (x0 + x1) / 2, FLOOR, 220, 110); setc(ctx, WHITE); ctx.fill()
    rnd = random.Random(3)
    for k in range(14):
        ellipse(ctx, x0 + rnd.uniform(0, 260), top + (rnd.uniform(0, 600) + lf * 4) % 620, 5, 5); setc(ctx, WHITE); ctx.fill()
    ctx.restore()
    ctx.rectangle(x0, top, x1 - x0, FLOOR - top); ink(ctx, 5); ctx.stroke()
    w = (x1 - x0) * (1 - 0.82 * u)
    poly(ctx, [(x1 - w, top - 10 * u), (x1, top), (x1, FLOOR), (x1 - w, FLOOR + 10 * u)]); fl(ctx, hx('3fb8a0'), 5)


def hall(ctx, lf, door=0.0, coats=True):
    PD.home(ctx, lf)
    snow_window(ctx, lf)
    hooks(ctx, lf, coats)
    life.light_shaft(ctx, [(160, FLOOR + 10), (520, FLOOR + 10), (900, FLOOR + 260), (420, FLOOR + 260)], 0.2)
    boot_tray(ctx)
    open_door(ctx, door, lf)
    # the cat's swishing tail
    t = math.sin(lf * 0.12)
    ctx.move_to(1265, FLOOR + 50); ctx.curve_to(1220, FLOOR + 30 + 20 * t, 1200, FLOOR + 10 - 30 * t, 1215 + 20 * t, FLOOR - 20)
    ink(ctx, 16); ctx.stroke()
    ctx.move_to(1265, FLOOR + 50); ctx.curve_to(1220, FLOOR + 30 + 20 * t, 1200, FLOOR + 10 - 30 * t, 1215 + 20 * t, FLOOR - 20)
    setc(ctx, hx('ffb35c')); ctx.set_line_width(9); ctx.stroke()


def fg_props(c):
    # out-of-focus plant + umbrella stand at the bottom corners
    rect_r(c, 300, 1720, 220, 300, 30); c.set_source_rgba(0.95, 0.5, 0.35, 1); c.fill()
    for a in (-0.9, -0.4, 0.1, 0.6):
        c.save(); c.translate(410 + 140 * math.sin(a), 1650 - 90 * math.cos(a)); c.rotate(a)
        c.scale(1, 2.6); c.arc(0, 0, 50, 0, 2 * math.pi); c.restore()
        c.set_source_rgba(0.2, 0.65, 0.35, 1); c.fill()
    rect_r(c, 1780, 1640, 170, 420, 20); c.set_source_rgba(0.25, 0.4, 0.7, 1); c.fill()


def blurred_hall(ctx, cx, cy, z, lf, door=0.0):
    tmp = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    t = cairo.Context(tmp); cam(t, cx, cy, z, 0, 0, lf); hall(t, lf, door)
    tmp.flush()
    a = np.ndarray((H, tmp.get_stride() // 4, 4), np.uint8, tmp.get_data())
    a[...] = cv2.GaussianBlur(a, (0, 0), 14); tmp.mark_dirty()
    ctx.set_source_surface(tmp, 0, 0); ctx.paint()


# ------------------------------------------------------------------ people
def stand(ctx, ch, x, k, p, f_=1, g=GND):
    p = dict(p); p['head'] = p.get('head', 0) + 1.5 * math.sin(_F[0] * 0.11 + x * 0.013)
    return draw(ctx, x, g - 186 * k, k, f_, ch, p)


def mom(ctx, lf, eye='glare', mouth='flat', p=None, x=MOMX, f_=1, hold=True):
    br = breathe(lf, 4)
    q = dict(eye=blink(eye, lf, 4), mouth=mouth, torso=br['torso'], head=br['head'], lsh=14, lel=-20, rsh=120, rel=-40)
    q.update(p or {})
    d = stand(ctx, MOM, x, KM, P(**q), f_)
    if hold:
        hx_, hy_ = d['front']
        boot(ctx, hx_ + 10 * f_, hy_ - 30, 0.2 * f_, 0.85)
    return d


def limp(ctx, ch, x, lf, k=KK, eye='closed', mouth='wavy', f_=-1, g=GND, flop=1.0, seed=2):
    """melted flat on the floor, head toward f_ side; flop 0 = standing, 1 = flat"""
    br = breathe(lf, seed)
    rot = -84 * flop
    S = k * 1.35
    lift = 52 * S * flop
    q = dict(eye=blink(eye, lf, seed), mouth=mouth, torso=br['torso'] * 0.5, head=10 * flop + br['head'],
             rot=rot, lsh=lerp(14, 150, flop), lel=-10, rsh=lerp(14, 170, flop), rel=-6, lhip=6, rhip=-10, lkn=-4, rkn=0)
    return draw(ctx, x, g - 186 * k + lift, k, f_, ch, P(**q))


def kid_up(ctx, lf, eye='normal', mouth='smile', p=None, x=KIDX, f_=-1, snow=False, k=KK):
    br = breathe(lf, 2)
    q = dict(eye=blink(eye, lf, 2), mouth=mouth, torso=br['torso'], head=br['head'], lsh=14, lel=-15, rsh=14, rel=-15)
    q.update(p or {})
    d = stand(ctx, KID_S if snow else KID, x, k, P(**q), f_)
    if snow:
        hat(ctx, d, BLUE)
        scarf(ctx, d, GREEN)
    return d


def dad(ctx, lf, eye='closed', mouth='wavy', p=None, x=DADX, f_=-1, snow=False, mug=True, g=GND):
    br = breathe(lf, 1)
    q = dict(eye=blink(eye, lf, 1), mouth=mouth, torso=br['torso'] + (0 if snow else 10), head=br['head'] + (0 if snow else 14),
             lsh=14, lel=-20, rsh=60, rel=-90)
    q.update(p or {})
    d = stand(ctx, DAD_S if snow else DAD, x, KD, P(**q), f_, g)
    if snow:
        hat(ctx, d, RED)
        scarf(ctx, d, GOLD)
        goggles(ctx, d)
    elif mug:
        PD_mug(ctx, d['front'][0] - 6 * f_, d['front'][1] - 14, 0.9, lf)
    return d


def PD_mug(ctx, x, y, s, lf):
    rect_r(ctx, x - 24 * s, y - 30 * s, 48 * s, 56 * s, 10 * s); fl(ctx, hx('ffffff'), 4)
    rect_r(ctx, x - 24 * s, y - 6 * s, 48 * s, 14 * s, 4); setc(ctx, BLUE); ctx.fill()
    for j in range(2):
        ph = (lf * 0.04 + j * 0.5) % 1
        ctx.move_to(x - 8 + 16 * j, y - 40 * s - 60 * ph); ctx.curve_to(x - 20 + 16 * j, y - 60 * s - 60 * ph, x + 4 + 16 * j, y - 70 * s - 60 * ph, x - 8 + 16 * j, y - 90 * s - 60 * ph)
        setc(ctx, (1, 1, 1, 0.7 * (1 - ph))); ctx.set_line_width(5); ctx.stroke()


def scarf(ctx, d, col):
    x, y, R = d['head'][0], d['head'][1], d['R']
    rect_r(ctx, x - R * 0.75, y + R * 0.82, R * 1.5, R * 0.3, R * 0.14); fl(ctx, col, 4)
    rect_r(ctx, x + R * 0.25, y + R * 0.95, R * 0.28, R * 0.75, R * 0.1); fl(ctx, col, 4)


def goggles(ctx, d):
    x, y, R = d['head'][0], d['head'][1], d['R']
    ctx.move_to(x - R * 0.95, y - R * 0.62); ctx.line_to(x + R * 0.95, y - R * 0.62); ink(ctx, R * 0.16); ctx.stroke()
    ctx.move_to(x - R * 0.95, y - R * 0.62); ctx.line_to(x + R * 0.95, y - R * 0.62); setc(ctx, PURPLE); ctx.set_line_width(R * 0.09); ctx.stroke()
    for sd in (-1, 1):
        ellipse(ctx, x + sd * R * 0.36, y - R * 0.64, R * 0.3, R * 0.2); fl(ctx, CYAN, 4)
        ellipse(ctx, x + sd * R * 0.36 - R * 0.1, y - R * 0.7, R * 0.07, R * 0.05); setc(ctx, WHITE); ctx.fill()


def melted_kid(ctx, lf, x=KIDX, pack=True, eye='closed'):
    d = limp(ctx, KID, x, lf, eye=eye)
    if pack:
        backpack(ctx, x + 40, GND - 70, -1.45, 0.9)
    return d


def zoom_lines(ctx, x0, x1, y, lf, a=1.0, col=WHITE):
    rnd = random.Random(int(x0))
    for k in range(7):
        yy = y + rnd.uniform(-170, 170)
        ctx.move_to(x0, yy); ctx.line_to(x1, yy)
        setc(ctx, col + (0.85 * a,)); ctx.set_line_width(rnd.uniform(6, 14)); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()


def dust(ctx, x, y, u, s=1.0):
    if u <= 0 or u >= 1:
        return
    for k in range(6):
        a = k * 1.05
        r = 60 * s + 90 * s * u
        ellipse(ctx, x + r * math.cos(a), y + r * 0.5 * math.sin(a), 50 * s * (1 - u * 0.6), 40 * s * (1 - u * 0.6))
        setc(ctx, (1, 1, 1, 0.9 * (1 - u))); ctx.fill()


# ------------------------------------------------------------------ shot 1: hook
HOOKCAM = (1110, 1420, 0.93)


def hook_scene(ctx, lf):
    hall(ctx, lf)
    dad(ctx, lf, x=DADX + 60)
    d = melted_kid(ctx, lf, x=KIDX - 70)
    m = mom(ctx, lf, 'glare', 'flat', p=dict(rsh=150, rel=-30, torso=6))
    twitch(ctx, m['head'][0] + m['R'] * 0.9, m['head'][1] - m['R'] * 0.8, lf, 0.7)
    return d


def s1(ctx, f, lf=None):
    lf = f if lf is None else lf
    z = HOOKCAM[2] + 0.05 * eio(pop(lf, 0, 70))
    cam_ = (HOOKCAM[0], HOOKCAM[1], z)
    ctx.save(); cam(ctx, *cam_, 0, shake_at(lf, [0], 6, 8), f)
    hook_scene(ctx, lf)
    ctx.restore()
    card(ctx, 'p1', f, -6 if lf == f else f - lf - 6)
    t = 1 if lf == f else pop(lf, 0, 3)
    label2(ctx, "\"I'm too...", "...TIRED...\"", WHITE, t, 120, col2=CYAN, y=1400)
    return cam_


# ------------------------------------------------------------------ shot 2: montage (low angle, Dutch)
def s2(ctx, f):
    c = f - 70   # 0..134
    sub = 0 if c < 45 else (1 if c < 90 else 2)
    lc = c - (0, 45, 90)[sub]
    rot = (5, -6, 5)[sub]
    cams = ((900, 1430, 1.12), (920, 1420, 1.1), (1000, 1430, 1.08))
    cx, cy, z = cams[sub]
    cam_ = (cx, cy, z + 0.05 * lc / 45)
    hit = (20, 22, 22)[sub]
    ctx.save(); cam(ctx, *cam_, rot, shake_at(lc, [hit], 7, 10), f, sy=H / 2 + 100)
    hall(ctx, c)
    if sub == 0:
        # THE BOOTS: Mom pushes a boot on the dangling leg... it flops -> the boot flies
        d = limp(ctx, KID, KIDX - 60, c)
        if lc < hit:
            m = mom(ctx, lc, 'glare', 'shout' if lc > 8 else 'flat', x=MOMX + 30 + 60 * eio(lc / hit), hold=False,
                    p=dict(rsh=70, rel=-10, lsh=60, lel=-10, torso=20, head=8))
            boot(ctx, m['front'][0] + 40, m['front'][1] + 10, -1.3, 0.85)
        else:
            u = clamp((lc - hit) / 14)
            m = mom(ctx, lc, 'shock', 'open', x=MOMX + 90, hold=False, p=dict(rsh=120, rel=-20, lsh=110, lel=-20))
            boot(ctx, lerp(MOMX + 200, 360, u), 1500 - 420 * math.sin(math.pi * u), 6 * u, 0.85)
    elif sub == 1:
        # THE COAT: Mom stuffs his arm in the sleeve... noodle arm slides out *flop flop*
        d = limp(ctx, KID, KIDX - 60, c, flop=0.55 if lc < hit else 0.55 + 0.45 * spring(lc, hit, 5))
        m = mom(ctx, lc, 'glare', 'flat' if lc < hit else 'wavy', x=MOMX + 60, hold=False,
                p=dict(rsh=90, rel=-30, lsh=80, lel=-30, torso=16))
        cx_ = m['front'][0] + 150
        if lc < hit:
            poly(ctx, [(cx_, 1330), (cx_ + 120, 1350), (cx_ + 110, 1530), (cx_ - 20, 1520)]); fl(ctx, RED, 5)
        else:
            sl = spring(lc, hit, 5)
            ctx.save(); ctx.translate(cx_ + 40, 1350 + 140 * sl); ctx.rotate(1.2 * sl)
            poly(ctx, [(-60, -110), (60, -90), (50, 90), (-80, 80)]); fl(ctx, RED, 5)
            ctx.restore()
    else:
        # THE BACKPACK: stood up, backpack on -> THUD, flattened
        m = mom(ctx, lc, 'happy' if lc < hit else 'shock', 'smile' if lc < hit else 'open', x=MOMX + 20, hold=False,
                p=dict(rsh=60, rel=-20, lsh=40, lel=-20))
        if lc < hit:
            wob = 6 * math.sin(lc * 0.9)
            d = kid_up(ctx, lc, 'closed', 'wavy', x=KIDX - 40, p=dict(torso=wob, head=12, lsh=4, lel=0, rsh=4, rel=0, lkn=-14, rkn=-14))
            backpack(ctx, d['head'][0] + 70, d['head'][1] + d['R'] * 1.9, 0.1, 0.9)
        else:
            u = spring(lc, hit, 4)
            d = limp(ctx, KID, KIDX - 40, lc, flop=u)
            backpack(ctx, KIDX - 10, lerp(GND - 300, GND - 70, u), lerp(0.1, -1.45, u), 0.9)
    ctx.restore()
    if sub == 2:
        life.react_bubble(ctx, DAD, P(eye='closed', mouth='o' if (lc // 6) % 2 else 'wavy', head=8), lc, 6, x=850, y=640, r=105, ring=BLUE)
    titles = ("#1: THE BOOTS", "#2: THE COAT", "#3: THE BACKPACK")
    label(ctx, titles[sub], 540, 380, 96, WHITE, (0.03, -0.03, 0.03)[sub], pop(lc, 0, 4))
    if sub == 0:
        if lc < hit:
            label(ctx, "\"BOOTS. ON.\"", 540, 1440, 130, WHITE, 0.03, pop(lc, 3, 6))
        else:
            label(ctx, "*flop.*", 540, 1440, 150, CYAN, -0.03, pop(lc, hit, hit + 3))
    elif sub == 1:
        if lc < hit:
            label(ctx, "*stuff stuff*", 540, 1440, 120, WHITE, 0.03, pop(lc, 3, 6))
        else:
            label(ctx, "\"...too WEAK.\"", 540, 1440, 130, CYAN, -0.03, pop(lc, hit, hit + 3))
    else:
        if lc < hit:
            label(ctx, "\"There!\"", 540, 1440, 140, PINK, 0.03, pop(lc, 3, 6))
        else:
            label(ctx, "*THUD!*", 540, 1440, 160, RED, -0.03, pop(lc, hit, hit + 3))
            label(ctx, "\"...too HEAVY.\"", 540, 1600, 90, WHITE, 0.02, pop(lc, hit + 8, hit + 11))
    return cam_


# ------------------------------------------------------------------ shot 3: macro insert - the phone
def s3(ctx, f):
    c = f - 205   # 0..49
    blurred_hall(ctx, DADX, 1150, 1.8, c)
    ctx.save(); cam(ctx, 540, 1000, 1.0 + 0.06 * c / 50, -4, shake_at(c, [6], 5, 8), f)
    buzz = 10 * math.sin(c * 2.2) * (1 - clamp((c - 6) / 18)) if c >= 6 else 0
    # Dad's hand + giant phone
    ellipse(ctx, 560 + buzz, 1360, 210, 150); fl(ctx, DAD['skin'], 6)
    phone(ctx, 540 + buzz, 980, 4.3, -0.05, lit=clamp((c - 6) / 4))
    if c >= 6:
        for j in range(3):
            ctx.new_path(); ctx.arc(540, 980, 560 + 40 * j + 6 * (c % 6), -0.6, -0.2); setc(ctx, (1, 1, 1, 0.7)); ctx.set_line_width(8); ctx.stroke()
            ctx.new_path(); ctx.arc(540, 980, 560 + 40 * j + 6 * (c % 6), math.pi + 0.2, math.pi + 0.6); ctx.stroke()
    ctx.restore()
    label(ctx, "*BZZT!*", 540, 400, 120, GOLD, 0.03, pop(c, 6, 9))
    return (540, 1000, 1.0)


# ------------------------------------------------------------------ shot 4: wide - SNOW DAY -> ZOOM
ZING, ZOOM = 22, 34


def s4(ctx, f):
    c = f - 255   # 0..79
    cam_ = (1190, 1380, 0.8 + 0.04 * eio(c / 80))
    ctx.save(); cam(ctx, *cam_, 0, shake_at(c, [ZOOM], 8, 10), f)
    hall(ctx, c, door=spring(c, ZOOM - 2, 6) if c >= ZOOM - 2 else 0)
    dd = dad(ctx, c, 'closed' if c < 14 else 'normal', 'wavy' if c < 14 else 'o', p=dict(rsh=110, rel=-110))
    phone(ctx, dd['front'][0] - 20, dd['front'][1] - 50, 0.6, 0.1)
    m = mom(ctx, c, 'glare' if c < ZOOM else 'shock', 'flat' if c < ZOOM else 'open',
            p=dict(rsh=150, rel=-30) if c < ZOOM else dict(rsh=150, rel=-30, lsh=100, lel=-60))
    if c < ZOOM:
        melted_kid(ctx, c, eye='closed' if c < ZING else 'shock')
        if c >= ZING:
            sparkle(ctx, KIDX - 130, GND - 120, 30 + 10 * math.sin(c), YEL)
            sparkle(ctx, KIDX - 70, GND - 160, 22, YEL)
    else:
        u = spring(c, ZOOM, 6)
        backpack(ctx, KIDX + 40, GND - 70, -1.45, 0.9)
        dust(ctx, KIDX - 40, GND - 60, clamp((c - ZOOM) / 14), 1.2)
        if c < ZOOM + 10:
            zoom_lines(ctx, KIDX - 80, DOORX - 40, GND - 160, c, 1 - (c - ZOOM) / 10)
        bounce = abs(math.sin(c * 0.5)) * 24 if c > ZOOM + 8 else 0
        k = kid_up(ctx, c, 'happy', 'grin', x=DOORX - 20, f_=-1, snow=True, p=dict(rsh=160, rel=-10, lsh=150, lel=-10, head=-4),
                   k=KK * (0.9 + 0.1 * u))
        sled(ctx, DOORX + 40, GND - 20 - bounce * 0.3, 0.85, -0.05)
    ctx.restore()
    if c < ZING:
        label(ctx, "\"...snow day?\"", 540, 1440, 130, WHITE, -0.02, pop(c, 4, 7))
    elif c < ZOOM:
        label(ctx, "*ZING!*", 540, 1440, 160, GOLD, 0.03, pop(c, ZING, ZING + 3))
    elif c < ZOOM + 14:
        label(ctx, "*ZOOOM!*", 540, 1440, 160, CYAN, -0.03, pop(c, ZOOM, ZOOM + 3))
    else:
        label(ctx, "\"LET'S GO!!\"", 540, 1440, 160, RED, 0.03, pop(c, ZOOM + 14, ZOOM + 17))
    return cam_


# ------------------------------------------------------------------ shot 5: close-up Mom
YELL = 22


def s5(ctx, f):
    c = f - 335   # 0..54
    blurred_hall(ctx, MOMX + 100, 1150, 1.7, c, 1.0)
    sh = spring(c, YELL, 6)
    ctx.save(); cam(ctx, 540, 900, 1.06 + 0.06 * c / 55, 0, shake_at(c, [YELL], 7, 10), f)
    p = P(eye=blink('shock', c, 5) if c < YELL else 'glare', mouth='flat' if c < YELL else 'shout', head=-5 * sh)
    face(ctx, MOM, p, 540, 900 - 20 * sh, 200 + 10 * sh, 0, 1)
    boot(ctx, 830, 1230 - 30 * sh, 0.3, 2.0)
    if c >= YELL:
        twitch(ctx, 770, 720, c, 1.2)
    ctx.restore()
    if c < YELL:
        label(ctx, "\"...too...\"", 540, 1440, 130, WHITE, -0.03, pop(c, 3, 6))
    else:
        label(ctx, "\"...WEAK?!\"", 540, 1440, 160, PINK, 0.03, pop(c, YELL, YELL + 3))
    return (540, 900, 1.0)


# ------------------------------------------------------------------ shot 6: twist - Dad's snow day too
DING, DZOOM, OUT_, SLAM = 6, 30, 58, 70


def s6(ctx, f):
    c = f - 390   # 0..109
    cam_ = (1200, 1380, 0.82 + 0.05 * eio(c / 110))
    ctx.save(); cam(ctx, *cam_, 0, shake_at(c, [DZOOM, SLAM], 8, 10), f)
    door = 1.0 if c < SLAM else 1 - spring(c, SLAM, 3)
    hall(ctx, c, door=max(door, 0), coats=c < DZOOM)
    backpack(ctx, KIDX + 40, GND - 70, -1.45, 0.9)
    m = mom(ctx, c, 'shock' if c < SLAM + 6 else 'glare', 'open' if c < SLAM + 6 else 'flat', p=dict(rsh=150, rel=-30))
    if c < DZOOM:
        dd = dad(ctx, c, 'closed' if c < DING + 8 else 'shock', 'wavy' if c < DING + 8 else 'open', p=dict(rsh=110, rel=-110))
        phone(ctx, dd['front'][0] - 20, dd['front'][1] - 50, 0.6, 0.1, "OFFICE", "CLOSED TOO!", col=GREEN)
        if c >= DING:
            # notification bubble above Dad's head
            t = pop(c, DING, DING + 4)
            ctx.save(); ctx.translate(DADX, 820); ctx.scale(0.5 + 0.5 * t, 0.5 + 0.5 * t)
            rect_r(ctx, -190, -60, 380, 120, 30); fl(ctx, WHITE, 5)
            text(ctx, "OFFICE CLOSED!", 0, 14, 40, GREEN, ow=0, shadow=False)
            ctx.restore()
    elif c < OUT_:
        u = spring(c, DZOOM, 6)
        dust(ctx, DADX, GND - 120, clamp((c - DZOOM) / 14), 1.3)
        if c < DZOOM + 10:
            zoom_lines(ctx, DADX - 50, DOORX - 40, GND - 260, c, 1 - (c - DZOOM) / 10, GOLD)
    if c < OUT_:
        bounce = abs(math.sin(c * 0.5)) * 24
        kid_up(ctx, c, 'happy', 'grin', x=DOORX + 70, f_=-1, snow=True, p=dict(rsh=160 - 20 * math.sin(c * 0.5), rel=-10, lsh=150, lel=-10))
        if c >= DZOOM:
            dad(ctx, c, 'happy', 'grin', x=DOORX - 170, f_=-1, snow=True, p=dict(rsh=160, rel=-10, lsh=160, lel=-10, torso=0, head=-4))
        sled(ctx, DOORX + 60, GND - 20 - bounce * 0.2, 0.85, -0.05)
    else:
        # both zoom out the door
        if c < OUT_ + 10:
            zoom_lines(ctx, DOORX - 200, DOORX + 140, GND - 200, c, 1 - (c - OUT_) / 10, CYAN)
        if c >= SLAM:
            for j in range(10):
                ph = clamp((c - SLAM) / 24)
                ellipse(ctx, DOORX - 120 - 260 * ph * (0.5 + 0.08 * j), 1040 + 52 * j, 8, 8); setc(ctx, (1, 1, 1, 1 - ph)); ctx.fill()
    ctx.restore()
    if c < DZOOM:
        label(ctx, "*ding!*", 540, 1440, 140, GREEN, 0.03, pop(c, DING, DING + 3))
    elif c < OUT_:
        label(ctx, "\"WHEEE!!\"", 540, 1440, 160, GOLD, -0.03, pop(c, DZOOM, DZOOM + 3))
    elif c < SLAM + 10:
        label(ctx, "*SLAM!*", 540, 1440, 170, RED, 0.03, pop(c, SLAM, SLAM + 3))
    else:
        label(ctx, "\"...unbelievable.\"", 540, 1440, 120, WHITE, -0.02, pop(c, SLAM + 10, SLAM + 13))
    if c >= DZOOM + 4:
        card(ctx, 'p2', c, DZOOM + 4)
    return cam_


# ------------------------------------------------------------------ shot 7: the next morning
BZ, K1, K2 = 18, 40, 56


def s7(ctx, f):
    c = f - 500   # 0..109
    cam_ = (1110, 1400, 0.86 + 0.08 * eio(c / 110))
    ctx.save(); cam(ctx, *cam_, -2, shake_at(c, [K1, K2], 6, 8), f)
    hall(ctx, c)
    m = mom(ctx, c, 'smug' if c < K1 else 'glare', 'smile' if c < K1 else 'flat', hold=False,
            p=dict(rsh=120, rel=-110, lsh=14, lel=-20))
    phone(ctx, m['front'][0] + 16, m['front'][1] - 50, 0.6, -0.1, "SCHOOL", "IS OPEN.", col=RED)
    if c >= K2 + 10:
        twitch(ctx, m['head'][0] + m['R'] * 0.9, m['head'][1] - m['R'] * 0.8, c, 0.7)
    # kid + Dad in snowsuits walk in... and melt
    if c < K1:
        kid_up(ctx, c, 'happy', 'smile', x=KIDX - 70, f_=-1, snow=True, p=dict(rsh=150, rel=-10, lsh=40, lel=-10))
    else:
        limp(ctx, KID_S, KIDX - 150, c, flop=spring(c, K1, 4))
    if c < K2:
        dad(ctx, c, 'happy', 'smile', x=DADX - 120, f_=-1, snow=True, p=dict(rsh=150, rel=-10, lsh=40, lel=-10))
    else:
        limp(ctx, DAD_S, DADX - 130, c, k=KD, flop=spring(c, K2, 4), seed=1)
    ctx.restore()
    label(ctx, "THE NEXT MORNING:", 540, 380, 84, GOLD, -0.02, pop(c, 0, 5))
    if c < BZ:
        label(ctx, "*BZZT*", 540, 1440, 130, WHITE, 0.02, pop(c, 3, 6))
    elif c < K1:
        label2(ctx, "\"SCHOOL'S OPEN!", "WORK TOO!\"", PINK, pop(c, BZ, BZ + 3), 110, col2=GOLD, y=1400)
    elif c < K2 + 10:
        label(ctx, "*FLOMP! FLOMP!*", 540, 1440, 130, CYAN, -0.03, pop(c, K1, K1 + 3))
    else:
        label2(ctx, "\"We're too...", "...TIRED...\"", WHITE, pop(c, K2 + 10, K2 + 13), 120, col2=CYAN, y=1400)
    return cam_


def s_loop(ctx, f):
    return s1(ctx, f, f - 610 + 2)


SHOTS = [(0, s1), (70, s2), (205, s3), (255, s4), (335, s5), (390, s6), (500, s7), (610, s_loop)]
CUTS = [70, 115, 160, 205, 255, 335, 390, 500, 610]
FG = (s1, s4, s6, s7, s_loop)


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
                              "-i", "out/snow_day_audio.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-profile:v", "high", "-level", "4.2",
                              "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-g", "30", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                              "-shortest", "-movflags", "+faststart", sys.argv[2]], stdin=subprocess.PIPE)
        for f in range(N):
            p.stdin.write(bytes(render1(f).get_data()))
        p.stdin.close(); p.wait()
