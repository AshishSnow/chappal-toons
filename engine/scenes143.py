"""'SNOW GEAR WITH KIDS: "I need to PEE."' Original, general-audience comedy short, 22s (cosy winter front hallway).
Shape (winners in the good slots: Can't wake up/SATURDAY 1942, We ONLY need milk 1790; 'parent does the same thing'
twists: mom on phone 1001, Santa's watching): parent's big effort escalates 3x -> the kid wrecks it with ONE line ->
twist: the other parent does the exact same thing.
Hook:   hallway medium shot: Mom on her knees, sweating, shoving the last boot onto a round PUFFBALL kid in a huge
        snowsuit (arms stuck straight out like a starfish). "ALMOST... DONE...!!" + caption 'SNOW GEAR WITH KIDS:'
Beat 1: low-angle Dutch: #1 THE SNOWSUIT - hop hop -> *FWUMP!* he's a puffball -> *ZZZIP!* -> "I'm HOT."
Beat 2: medium: #2 THE BOOTS - *squeak... squeak...* -> *SHLOOP!* Mom falls back -> "...wrong FOOT." (Dad bubble laughs)
Insert: macro: #3 THE MITTENS - empty floppy thumb, *wiggle wiggle* -> *POP!* -> "FINALLY."
Wide:   Mom stands, wipes her brow "DONE!!" *ding!* -> tiny voice "Mom...?"
Close-up (the one face shot): the kid peeking over the scarf "...I need to PEE."
Medium low angle: Mom "WHAT?!" (shout) -> *FWIP! FWIP! FWIP!* gear explodes off -> kid *ZOOOM!* to the bathroom
Twist:  wide '10 MINUTES LATER:' puffball again, Mom slumped "Done. AGAIN." -> *creak* door: Dad in HIS puffy suit +
        goggles + shovel "Honey...?" -> "...I need to PEE." PLOT TWIST: SO DOES DAD. -> Mom twitch -> hook loop."""
from eng3 import *
import doodle, sys, subprocess, random
import numpy as np, cv2
from doodle import INK, fl, ink, draw
from scenes6 import pop, sparkle, shake_at
from scenes32 import label, rect_r, face, rays
from scenes48 import label2
from scenes58 import sweat, twitch
from scenes85 import hat
import scenes139 as SD
import scenes13
from scenes13 import card as _card13
import life
from life import blink, spring, breathe

_F = SD._F
cam = SD.cam
eio = SD.eio

RED = hx('ff3b5c'); PINK = hx('ff5fa8'); ORANGE = hx('ff8a1f'); PURPLE = hx('8a3cff'); GREEN = hx('22b45a')
BLUE = hx('1f8bff'); YEL = hx('fff27a'); GOLD = hx('ffc93c'); WHITE = (1, 1, 1); CYAN = hx('7fe3ff'); MINT = hx('3fd6a0')
KIDC = dict(doodle.BOY, hood=False, shades=False, shirt=hx('ffffff'), pants=hx('3d7bff'), shoes=hx('ffffff'), sleeve=0.5)
DADC = dict(doodle.DAD)
MOM = dict(doodle.MOM_G, shirt=hx('8a3cff'), pants=hx('2f4a8a'), shoes=hx('ffc93c'), sleeve=1.0)
SUIT = hx('ff5c8a'); DSUIT = hx('ff8a1f'); MITT = hx('3fd6a0')
N = 660
FLOOR, GND = SD.FLOOR, SD.GND
KM = 1.08
KIDX, MOMX = 1150, 760

CAPS = {'p1': [[("SNOW GEAR ", OUT), ("WITH KIDS:", BLUE)]],
        'p2': [[("PLOT TWIST:", RED)], [("SO DOES ", OUT), ("DAD.", ORANGE)]],
        'p3': [[("10 MINUTES ", OUT), ("LATER:", BLUE)]]}
scenes13.CAPS = CAPS
card = _card13


def lw_(s):
    return max(3.0, 4.2 * s)


# ------------------------------------------------------------------ the puffball
def puffy(ctx, ch, suit, x, g, s, lf, eye='normal', mouth='smile', arm=8.0, layers=3, zip_=1.0, hatc=BLUE, scarfc=GREEN,
          gog=False, f_=1, tilt=0.0, wob=0.0, foot_boot=(True, True), hop=0.0):
    """round starfish kid/dad in a puffy snowsuit. layers: 1 suit, 2 +boots, 3 +mittens, hat, scarf."""
    g = g - hop
    lw = lw_(s)
    ctx.save(); ctx.translate(x, g); ctx.rotate(math.radians(tilt)); ctx.translate(-x, -g)
    sq = 1 + 0.03 * math.sin(lf * 0.25) + wob
    # legs
    for sd in (-1, 1):
        ellipse(ctx, x + sd * 50 * s, g - 58 * s, 46 * s, 62 * s); fl(ctx, dark(suit, 0.88), lw)
        bi = 0 if sd < 0 else 1
        if layers >= 2 and foot_boot[bi]:
            SD.boot(ctx, x + sd * 54 * s - 14 * s, g - 30 * s, 0, 0.9 * s)
        else:
            ellipse(ctx, x + sd * 54 * s, g - 12 * s, 34 * s, 18 * s); fl(ctx, WHITE, lw)
    # arms (starfish)
    by = g - 185 * s
    hands = []
    for sd in (-1, 1):
        a = math.radians(arm + (6 * math.sin(lf * 0.3 + sd) if wob else 0))
        sp = (x + sd * 88 * s, by - 40 * s)
        ep = (sp[0] + sd * math.cos(a) * 112 * s, sp[1] - math.sin(a) * 112 * s)
        ctx.new_path(); ctx.move_to(*sp); ctx.line_to(*ep); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        setc(ctx, INK); ctx.set_line_width(72 * s + 2 * lw); ctx.stroke_preserve(); setc(ctx, dark(suit, 0.94)); ctx.set_line_width(72 * s); ctx.stroke()
        if layers >= 3:
            ellipse(ctx, ep[0] + sd * 14 * s, ep[1], 40 * s, 34 * s); fl(ctx, MITT, lw)
            ellipse(ctx, ep[0] + sd * 6 * s, ep[1] - 32 * s, 14 * s, 18 * s); fl(ctx, MITT, lw)
            rect_r(ctx, ep[0] - 26 * s, ep[1] - 30 * s, 22 * s, 60 * s, 8 * s); fl(ctx, WHITE, lw * 0.7)
        else:
            ellipse(ctx, ep[0] + sd * 10 * s, ep[1], 24 * s, 24 * s); fl(ctx, ch['skin'], lw)
        hands.append(ep)
    # body
    ellipse(ctx, x, by, 122 * s * sq, 124 * s / sq); fl(ctx, suit, lw)
    ctx.save(); ellipse(ctx, x, by, 122 * s * sq, 124 * s / sq); ctx.clip()
    for yy in (-62, 0, 62):
        ctx.move_to(x - 130 * s, by + yy * s); ctx.curve_to(x - 60 * s, by + (yy + 18) * s, x + 60 * s, by + (yy + 18) * s, x + 130 * s, by + yy * s)
    setc(ctx, dark(suit, 0.8)); ctx.set_line_width(lw * 1.1); ctx.stroke()
    zt = by + 124 * s - 236 * s * zip_
    ctx.move_to(x, by + 124 * s); ctx.line_to(x, zt); setc(ctx, hx('e6e6ee')); ctx.set_line_width(9 * s); ctx.stroke()
    if zip_ < 0.98:   # open V of the white undershirt above the zipper
        poly(ctx, [(x, zt), (x - 46 * s * (1 - zip_), by - 124 * s), (x + 46 * s * (1 - zip_), by - 124 * s)]); fl(ctx, WHITE, lw * 0.6)
    ctx.restore()
    rect_r(ctx, x - 9 * s, zt - 4 * s, 18 * s, 30 * s, 6 * s); fl(ctx, GOLD, lw * 0.6)
    # head
    R = 128 * s
    hc = (x, by - 122 * s / sq - R * 0.62)
    ctx.save(); ctx.translate(*hc); ctx.rotate(math.radians(2 * math.sin(lf * 0.11)) * f_)
    doodle.head(ctx, R, ch, P(eye=eye, mouth=mouth), f_, lw)
    ctx.restore()
    d = {'head': hc, 'R': R, 'hands': hands, 'body': (x, by)}
    if layers >= 3:
        hat(ctx, d, hatc)
        SD.scarf(ctx, d, scarfc)
    if gog:
        SD.goggles(ctx, d)
    ctx.restore()
    return d


def mitten(ctx, x, y, s, a=0.0, col=MITT):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    ellipse(ctx, 0, 0, 40, 34); fl(ctx, col, 4)
    ellipse(ctx, -8, -32, 14, 18); fl(ctx, col, 4)
    ctx.restore()


def hat_fly(ctx, x, y, s, a, col=BLUE):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    ctx.new_path(); ctx.arc(0, 0, 60, math.pi, 2 * math.pi); ctx.close_path(); fl(ctx, col, 4)
    rect_r(ctx, -64, -12, 128, 22, 8); fl(ctx, WHITE, 4)
    ellipse(ctx, 0, -70, 16, 15); fl(ctx, WHITE, 4)
    ctx.restore()


def suit_flat(ctx, x, y, s, a=0.0, col=SUIT):
    """the empty snowsuit held open / flying"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    poly(ctx, [(-90, -120), (90, -120), (150, -40), (110, -10), (80, -60), (80, 140), (10, 140), (0, 40), (-10, 140), (-80, 140), (-80, -60),
               (-110, -10), (-150, -40)])
    fl(ctx, col, 5)
    ctx.move_to(0, -120); ctx.line_to(0, 30); setc(ctx, hx('e6e6ee')); ctx.set_line_width(7); ctx.stroke()
    ctx.restore()


def shovel(ctx, x, y, a=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a)
    ctx.move_to(0, 0); ctx.line_to(0, -300); ink(ctx, 20); ctx.stroke()
    ctx.move_to(0, 0); ctx.line_to(0, -300); setc(ctx, hx('b8794a')); ctx.set_line_width(12); ctx.stroke()
    poly(ctx, [(-60, 0), (60, 0), (70, 110), (-70, 110)]); fl(ctx, BLUE, 5)
    ellipse(ctx, 0, 100, 60, 18); setc(ctx, WHITE); ctx.fill()
    ctx.restore()


def flake_fall(ctx, lf, n=26, seed=4, x0=-200, x1=2400, y0=0, y1=2000):
    rnd = random.Random(seed)
    for k in range(n):
        x = x0 + (rnd.uniform(0, x1 - x0) + 30 * math.sin(lf * 0.05 + k)) % (x1 - x0)
        y = y0 + (rnd.uniform(0, y1 - y0) + lf * rnd.uniform(2, 5)) % (y1 - y0)
        ellipse(ctx, x, y, 7, 7); setc(ctx, (1, 1, 1, 0.9)); ctx.fill()


# ------------------------------------------------------------------ people
def stand(ctx, ch, x, k, p, f_=1, g=GND):
    p = dict(p); p['head'] = p.get('head', 0) + 1.5 * math.sin(_F[0] * 0.11 + x * 0.013)
    return draw(ctx, x, g - 186 * k, k, f_, ch, p)


def mom(ctx, lf, eye='glare', mouth='flat', p=None, x=MOMX, f_=1, g=GND):
    br = breathe(lf, 4)
    q = dict(eye=blink(eye, lf, 4), mouth=mouth, torso=br['torso'], head=br['head'], lsh=14, lel=-20, rsh=14, rel=-20)
    q.update(p or {})
    return stand(ctx, MOM, x, KM, P(**q), f_, g)


def mom_kneel(ctx, lf, eye='glare', mouth='flat', p=None, x=MOMX, lean=1.0):
    q = dict(torso=lerp(4, 30, lean), head=lerp(0, -8, lean), lhip=80, lkn=-95, rhip=70, rkn=-85, lsh=95, lel=-20, rsh=105, rel=-20)
    q.update(p or {})
    return mom(ctx, lf, eye, mouth, q, x=x, f_=1, g=GND + 76)


def kid_plain(ctx, lf, eye='normal', mouth='smile', p=None, x=KIDX, f_=-1, k=0.94, g=GND):
    br = breathe(lf, 2)
    q = dict(eye=blink(eye, lf, 2), mouth=mouth, torso=br['torso'], head=br['head'], lsh=14, lel=-15, rsh=14, rel=-15)
    q.update(p or {})
    return stand(ctx, KIDC, x, k, P(**q), f_, g)


# ------------------------------------------------------------------ set
def hall(ctx, lf, door=0.0, extra=True):
    SD.hall(ctx, lf, door, coats=False)
    SD.hooks(ctx, lf, coats=False)
    if extra:
        # bench with a pile of gear + a red mitten on the floor + snow puddle by the door
        rect_r(ctx, 300, FLOOR - 170, 300, 34, 10); fl(ctx, hx('c98a52'), 4)
        for xx in (320, 560):
            rect_r(ctx, xx, FLOOR - 140, 22, 140, 6); fl(ctx, hx('a8683e'), 4)
        ellipse(ctx, 400, FLOOR - 200, 70, 34); fl(ctx, hx('ffb35c'), 4)
        ellipse(ctx, 500, FLOOR - 196, 50, 30); fl(ctx, PURPLE, 4)
        mitten(ctx, 1460, FLOOR + 40, 0.8, 0.6, RED)
        ellipse(ctx, 1620, FLOOR + 30, 140, 22); setc(ctx, (0.75, 0.88, 1.0, 0.8)); ctx.fill()


def blurred_hall(ctx, cx, cy, z, lf, door=0.0):
    tmp = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    t = cairo.Context(tmp); cam(t, cx, cy, z, 0, 0, lf); hall(t, lf, door)
    tmp.flush()
    a = np.ndarray((H, tmp.get_stride() // 4, 4), np.uint8, tmp.get_data())
    a[...] = cv2.GaussianBlur(a, (0, 0), 14); tmp.mark_dirty()
    ctx.set_source_surface(tmp, 0, 0); ctx.paint()


fg_props = SD.fg_props


# ------------------------------------------------------------------ shot 1: hook
HOOKCAM = (1000, 1380, 0.98)


def hook_scene(ctx, lf):
    hall(ctx, lf)
    push = 0.5 + 0.5 * math.sin(lf * 0.55)
    k = puffy(ctx, KIDC, SUIT, KIDX, GND, 0.95, lf, 'flat', 'wavy', arm=6, layers=3, foot_boot=(False, True), wob=0.02 * push)
    m = mom_kneel(ctx, lf, 'glare', 'teeth' if push > 0.5 else 'flat', x=MOMX, lean=0.8 + 0.2 * push,
                  p=dict(rsh=lerp(85, 100, push), rel=-10, lsh=lerp(90, 105, push), lel=-10))
    SD.boot(ctx, KIDX - 66 - 16 * push, GND - 34 + 6 * push, -0.15, 0.85)
    sweat(ctx, m['head'][0] - m['R'] * 1.0, m['head'][1] - m['R'] * 0.3, lf, 0.9)
    twitch(ctx, m['head'][0] + m['R'] * 0.7, m['head'][1] - m['R'] * 0.9, lf, 0.7)
    return k


def s1(ctx, f, lf=None):
    lf = f if lf is None else lf
    z = HOOKCAM[2] + 0.05 * eio(pop(lf, 0, 66))
    cam_ = (HOOKCAM[0], HOOKCAM[1], z)
    ctx.save(); cam(ctx, *cam_, 0, shake_at(lf, [0], 6, 8), f)
    hook_scene(ctx, lf)
    ctx.restore()
    card(ctx, 'p1', f, -6 if lf == f else f - lf - 6)
    t = 1 if lf == f else pop(lf, 0, 3)
    label2(ctx, "\"ALMOST...", "...DONE...!!\"", WHITE, t, 125, col2=GOLD, y=1420)
    return cam_


# ------------------------------------------------------------------ shot 2: low-angle Dutch - #1 THE SNOWSUIT
FWUMP2, ZIP2, HOT2 = 26, 38, 60


def s2(ctx, f):
    c = f - 66   # 0..83
    cam_ = (1020, 1320, 1.08 + 0.05 * c / 84)
    ctx.save(); cam(ctx, *cam_, -5, shake_at(c, [FWUMP2], 7, 8), f, sy=H / 2 + 60)
    hall(ctx, c)
    if c < FWUMP2:
        hop = abs(math.sin(c * 0.4)) * 40
        m = mom(ctx, c, 'glare', 'flat', x=MOMX, p=dict(rsh=95, rel=-30, lsh=95, lel=-30))
        kid_plain(ctx, c, 'happy', 'grin', x=KIDX, g=GND - hop, p=dict(lsh=160, lel=-10, rsh=160, rel=-10, lhip=20, rhip=-20))
        suit_flat(ctx, m['front'][0] + 120, m['front'][1] + 20, 0.9, 0.1)
    else:
        u = spring(c, FWUMP2, 6)
        m = mom(ctx, c, 'smug' if c < HOT2 else 'shock', 'grin' if c < HOT2 else 'o', x=MOMX - 20,
                p=dict(rsh=lerp(95, 40, u) if c < ZIP2 else lerp(40, 150, spring(c, ZIP2, 5)), rel=-30, lsh=40, lel=-30))
        zip_ = 0.25 if c < ZIP2 else min(1, 0.25 + 0.75 * clamp((c - ZIP2) / 6))
        k = puffy(ctx, KIDC, SUIT, KIDX, GND, 0.95 * lerp(0.75, 1.0, u), c, 'shock' if c < HOT2 else 'closed',
                  'o' if c < HOT2 else 'wavy', arm=lerp(60, 6, u), layers=1, zip_=zip_)
        if FWUMP2 <= c < FWUMP2 + 8:
            SD.dust(ctx, KIDX, GND - 120, (c - FWUMP2) / 8, 1.4)
        if c >= HOT2:
            sweat(ctx, k['head'][0] + k['R'] * 1.0, k['head'][1] - k['R'] * 0.3, c, 1.0)
            for j in range(3):   # heat squiggles
                ph = (c * 0.05 + j / 3) % 1
                xx = KIDX - 100 + 100 * j
                ctx.move_to(xx, k['head'][1] - k['R'] * 1.3 - 80 * ph)
                ctx.curve_to(xx + 20, k['head'][1] - k['R'] * 1.4 - 80 * ph, xx - 20, k['head'][1] - k['R'] * 1.55 - 80 * ph, xx, k['head'][1] - k['R'] * 1.7 - 80 * ph)
                setc(ctx, ORANGE + (1 - ph,)); ctx.set_line_width(7); ctx.stroke()
    ctx.restore()
    label(ctx, "#1: THE SNOWSUIT", 540, 340, 96, WHITE, 0.03, pop(c, 0, 4))
    if c < FWUMP2:
        label(ctx, "*hop! hop!*", 540, 1440, 130, WHITE, -0.03, pop(c, 3, 6))
    elif c < ZIP2:
        label(ctx, "*FWUMP!*", 540, 1440, 160, PINK, 0.03, pop(c, FWUMP2, FWUMP2 + 3))
    elif c < HOT2:
        label(ctx, "*ZZZZIP!*", 540, 1440, 160, GOLD, -0.03, pop(c, ZIP2, ZIP2 + 3))
    else:
        label(ctx, "\"I'm HOT.\"", 540, 1440, 160, ORANGE, 0.03, pop(c, HOT2, HOT2 + 3))
    return cam_


# ------------------------------------------------------------------ shot 3: medium - #2 THE BOOTS
SHLOOP3, WRONG3 = 40, 54


def s3(ctx, f):
    c = f - 150   # 0..84
    cam_ = (1000, 1300, 0.92 + 0.04 * eio(c / 85))
    ctx.save(); cam(ctx, *cam_, 0, shake_at(c, [SHLOOP3], 7, 8), f)
    hall(ctx, c)
    if c < SHLOOP3:
        push = 0.5 + 0.5 * math.sin(c * 0.6)
        k = puffy(ctx, KIDC, SUIT, KIDX, GND, 0.95, c, 'normal', 'smile', arm=8, layers=1, foot_boot=(False, False))
        m = mom_kneel(ctx, c, 'glare', 'teeth', x=MOMX, lean=0.8 + 0.2 * push, p=dict(rsh=lerp(85, 100, push), rel=-10, lsh=95, lel=-10))
        SD.boot(ctx, KIDX - 66 - 20 * push, GND - 34 + 6 * push, -0.15, 0.85)
        sweat(ctx, m['head'][0] - m['R'] * 1.0, m['head'][1] - m['R'] * 0.3, c, 0.8)
    else:
        fall = spring(c, SHLOOP3, 6)
        k = puffy(ctx, KIDC, SUIT, KIDX, GND, 0.95, c, 'normal' if c < WRONG3 else 'flat', 'smile' if c < WRONG3 else 'flat',
                  arm=8, layers=2, foot_boot=(True, False))
        SD.boot(ctx, KIDX + 140, GND + 10, 0.4, 0.85)
        m = mom(ctx, c, 'happy' if c < WRONG3 else 'shock', 'grin' if c < WRONG3 else 'o', x=MOMX - 60 * fall, g=GND + 60,
                p=dict(rot=-lerp(0, 35, fall), lhip=80, lkn=-10, rhip=70, rkn=-10, rsh=130, rel=-30, lsh=120, lel=-30))
        if c >= WRONG3:
            twitch(ctx, m['head'][0] + m['R'] * 0.7, m['head'][1] - m['R'] * 0.9, c, 1.0)
    ctx.restore()
    if c >= WRONG3:
        life.react_bubble(ctx, DADC, P(eye='happy', mouth='grin', head=6 * math.sin(c * 0.8)), c, WRONG3 + 4, x=830, y=680, r=110, ring=ORANGE)
    label(ctx, "#2: THE BOOTS", 540, 340, 100, WHITE, -0.03, pop(c, 0, 4))
    if c < SHLOOP3:
        label(ctx, "*squeak... squeak...*", 540, 1440, 104, WHITE, 0.03, pop(c, 3, 6))
    elif c < WRONG3:
        label(ctx, "*SHLOOP!*", 540, 1440, 160, MINT, -0.03, pop(c, SHLOOP3, SHLOOP3 + 3))
    else:
        label(ctx, "\"...wrong FOOT.\"", 540, 1440, 140, RED, 0.03, pop(c, WRONG3, WRONG3 + 3))
    return cam_


# ------------------------------------------------------------------ shot 4: macro insert - #3 THE MITTENS
POP4, FIN4 = 34, 46


def s4(ctx, f):
    c = f - 235   # 0..64
    blurred_hall(ctx, KIDX, 1200, 2.0, c)
    ctx.save(); cam(ctx, 540, 1000, 1.0 + 0.06 * c / 65, 3, shake_at(c, [POP4], 8, 9), f)
    # giant mitten filling the frame + puffy sleeve coming in from the left
    ctx.new_path(); ctx.move_to(-200, 820); ctx.line_to(260, 860); ctx.line_to(260, 1240); ctx.line_to(-200, 1280); ctx.close_path(); fl(ctx, SUIT, 8)
    for xx in (0, 120):
        ctx.move_to(xx, 840); ctx.line_to(xx, 1260)
    setc(ctx, dark(SUIT, 0.8)); ctx.set_line_width(6); ctx.stroke()
    rect_r(ctx, 230, 820, 90, 460, 30); fl(ctx, WHITE, 7)
    ellipse(ctx, 600, 1050, 330, 270); fl(ctx, MITT, 8)
    for j in range(5):
        ctx.move_to(360 + 100 * j, 1260); ctx.line_to(380 + 100 * j, 1300)
    setc(ctx, dark(MITT, 0.8)); ctx.set_line_width(6); ctx.stroke()
    # the thumb pocket: floppy & empty until POP
    if c < POP4:
        sw = 0.25 * math.sin(c * 0.35)
        ctx.save(); ctx.translate(470, 800); ctx.rotate(-0.9 + sw)
        ctx.new_path(); ctx.move_to(-50, 0); ctx.curve_to(-60, -120, -20, -200, 40, -200); ctx.curve_to(80, -190, 60, -150, 30, -140)
        ctx.curve_to(20, -90, 50, -20, 50, 0); ctx.close_path(); fl(ctx, MITT, 7)
        ctx.restore()
        # wiggling bumps inside (wrong finger hole)
        for j in range(3):
            yy = 1000 + 30 * math.sin(c * 0.9 + j * 2)
            ellipse(ctx, 520 + 120 * j, yy - 60, 46, 36); setc(ctx, dark(MITT, 0.85)); ctx.fill()
    else:
        u = spring(c, POP4, 6)
        ctx.save(); ctx.translate(450, 830); ctx.rotate(-0.45 * u - 0.2)
        ctx.new_path(); ctx.move_to(-70, 0); ctx.curve_to(-90, -150, -50, -240, 10, -240); ctx.curve_to(80, -240, 90, -150, 70, 0)
        ctx.close_path(); fl(ctx, MITT, 7)
        ctx.restore()
        if c < POP4 + 10:
            rays(ctx, 420, 640, 40, 260, 1 - (c - POP4) / 10, WHITE, 0.7)
        sparkle(ctx, 700, 760, 34, WHITE); sparkle(ctx, 860, 900, 24, WHITE)
    ctx.restore()
    label(ctx, "#3: THE MITTENS", 540, 340, 100, WHITE, 0.03, pop(c, 0, 4))
    if c < POP4:
        label(ctx, "*wiggle wiggle*", 540, 1440, 130, WHITE, -0.03, pop(c, 3, 6))
    elif c < FIN4:
        label(ctx, "*POP!*", 540, 1440, 170, MINT, 0.03, pop(c, POP4, POP4 + 3))
    else:
        label(ctx, "\"FINALLY.\"", 540, 1440, 160, GOLD, -0.03, pop(c, FIN4, FIN4 + 3))
    return (540, 1000, 1.0)


# ------------------------------------------------------------------ shot 5: wide - DONE!!
DONE5, MOM5 = 6, 46


def s5(ctx, f):
    c = f - 300   # 0..79
    cam_ = (1000, 1250, 0.84 + 0.05 * eio(c / 80))
    ctx.save(); cam(ctx, *cam_, 0, 0, f)
    hall(ctx, c)
    k = puffy(ctx, KIDC, SUIT, KIDX, GND, 0.95, c, 'happy' if c < MOM5 else 'flat', 'grin' if c < MOM5 else 'wavy', arm=10, layers=3,
              wob=0.02 if c >= MOM5 else 0, tilt=3 * math.sin(c * 0.4) if c >= MOM5 else 0)
    up = spring(c, DONE5, 6)
    m = mom(ctx, c, 'happy' if c < MOM5 + 6 else 'normal', 'grin' if c < MOM5 + 6 else 'smile', x=MOMX - 60,
            p=dict(rsh=lerp(14, 160, up), rel=lerp(-10, -20, up), lsh=lerp(14, 130, up), lel=-120 if c < MOM5 else -30))
    if DONE5 <= c < MOM5:
        for j in range(4):
            sparkle(ctx, KIDX - 200 + 130 * j, GND - 560 - 30 * (j % 2), 22, GOLD)
    if c >= MOM5:   # tiny-voice wobble lines next to the kid
        for j in range(2):
            ctx.new_path(); ctx.arc(k['head'][0] + 40, k['head'][1] + 10, 170 + 26 * j, -0.5, 0.2); setc(ctx, (1, 1, 1, 0.85)); ctx.set_line_width(6); ctx.stroke()
    ctx.restore()
    if c < MOM5:
        label(ctx, "\"DONE!!\" *ding!*", 540, 1440, 140, GOLD, 0.03, pop(c, DONE5, DONE5 + 3))
    else:
        label(ctx, "\"Mom...?\"", 540, 1440, 150, WHITE, -0.03, pop(c, MOM5, MOM5 + 3))
    return cam_


# ------------------------------------------------------------------ shot 6: close-up - I need to PEE
PEE6 = 14


def s6(ctx, f):
    c = f - 380   # 0..59
    blurred_hall(ctx, KIDX, 1150, 1.7, c)
    ctx.save(); cam(ctx, 540, 960, 1.04 + 0.06 * c / 60, 0, 0, f)
    # puffy shoulders at the bottom of the frame
    ellipse(ctx, 540, 1380, 420, 320); fl(ctx, SUIT, 7)
    ctx.move_to(540, 1070); ctx.line_to(540, 1800); setc(ctx, hx('e6e6ee')); ctx.set_line_width(14); ctx.stroke()
    R = 200
    ctx.save(); ctx.translate(540, 840); ctx.rotate(math.radians(4 * math.sin(c * 0.2)))
    doodle.head(ctx, R, KIDC, P(eye=blink('normal', c, 3) if c < PEE6 else 'closed', mouth='o' if c < PEE6 else 'wavy'), 1, 6)
    ctx.restore()
    d = {'head': (540, 840), 'R': R}
    hat(ctx, d, BLUE)
    SD.scarf(ctx, d, GREEN)
    if c >= PEE6:
        sweat(ctx, 760, 720, c, 1.2)
        # knees-together jiggle marks
        for sd in (-1, 1):
            ctx.move_to(540 + sd * 330, 1200 - 20 * ((c // 3) % 2)); ctx.line_to(540 + sd * 380, 1160 - 20 * ((c // 3) % 2))
            setc(ctx, WHITE); ctx.set_line_width(9); ctx.stroke()
    ctx.restore()
    if c < PEE6:
        label(ctx, "*shuffle shuffle*", 540, 1440, 110, WHITE, -0.03, pop(c, 2, 5))
    else:
        label2(ctx, "\"...I need", "to PEE.\"", WHITE, pop(c, PEE6, PEE6 + 3), 140, col2=YEL, y=1400)
    return (540, 960, 1.0)


# ------------------------------------------------------------------ shot 7: low angle - WHAT?! -> gear explodes
WHAT7, FWIP7, ZOOM7 = 0, 26, 40


def s7(ctx, f):
    c = f - 440   # 0..79
    cam_ = (1000, 1350, 1.12)
    ctx.save(); cam(ctx, *cam_, 4, shake_at(c, [WHAT7 + 2, FWIP7], 9, 10), f, sy=H / 2 + 70)
    hall(ctx, c)
    yell = spring(c, 2, 5)
    m = mom(ctx, c, 'glare' if c < FWIP7 else 'shock', 'shout' if c < FWIP7 else 'o', x=MOMX - 30,
            p=dict(rsh=lerp(14, 150, yell), rel=-40, lsh=lerp(14, 150, yell), lel=-40, torso=-6 * yell))
    if c < FWIP7:
        k = puffy(ctx, KIDC, SUIT, KIDX, GND, 0.95, c, 'shock', 'wavy', arm=10, layers=3, wob=0.03, tilt=4 * math.sin(c * 0.7))
        twitch(ctx, m['head'][0] + m['R'] * 0.7, m['head'][1] - m['R'] * 0.9, c, 1.2)
    else:
        u = clamp((c - FWIP7) / 22)
        # flying gear
        for j, (dx, dy, kind) in enumerate(((-520, -520, 'hat'), (380, -620, 'mitt'), (-300, -760, 'mitt'), (560, -300, 'boot'),
                                             (-640, -200, 'boot'), (200, -900, 'suit'))):
            px = KIDX + dx * u; py = GND - 300 + dy * u + 900 * u * u
            a = (j + 1) * 4 * u
            if kind == 'hat':
                hat_fly(ctx, px, py, 0.9, a)
            elif kind == 'mitt':
                mitten(ctx, px, py, 1.0, a)
            elif kind == 'boot':
                SD.boot(ctx, px, py, a, 0.9)
            else:
                suit_flat(ctx, px, py, 0.8, a)
        if c < ZOOM7:
            kid_plain(ctx, c, 'shock', 'o', x=KIDX, f_=1, p=dict(lsh=150, rsh=150))
            SD.dust(ctx, KIDX, GND - 200, (c - FWIP7) / 14, 1.6)
        else:
            xk = KIDX + 900 * eio((c - ZOOM7) / 12)
            kid_plain(ctx, c, 'closed', 'wavy', x=xk, f_=1, p=dict(torso=24, lsh=-40, rsh=-60, lhip=40, rhip=-40, lkn=-40))
            SD.zoom_lines(ctx, xk - 700, xk - 120, GND - 200, c)
    ctx.restore()
    if c < FWIP7:
        label(ctx, "\"WHAT?!\"", 540, 1440, 180, RED, 0.03, pop(c, 2, 5))
    elif c < ZOOM7:
        label(ctx, "*FWIP! FWIP! FWIP!*", 540, 1440, 110, PINK, -0.03, pop(c, FWIP7, FWIP7 + 3))
    else:
        label(ctx, "*ZOOOM!*", 540, 1440, 170, CYAN, 0.03, pop(c, ZOOM7, ZOOM7 + 3))
    return cam_


# ------------------------------------------------------------------ shot 8: twist - Dad at the door
AGAIN8, DOOR8, HONEY8, PEE8, CARD8, TW8 = 8, 30, 40, 58, 64, 82


def s8(ctx, f):
    c = f - 520   # 0..94
    cam_ = (1180, 1250, 0.82 + 0.04 * eio(c / 95))
    ctx.save(); cam(ctx, *cam_, 0, shake_at(c, [PEE8], 6, 7), f)
    door = spring(c, DOOR8, 6) if c >= DOOR8 else 0
    hall(ctx, c, door=door)
    # Mom slumped against the wall on the floor, exhausted
    m = mom(ctx, c, 'closed' if c < DOOR8 else ('shock' if c < PEE8 else 'glare'), 'wavy' if c < PEE8 else 'flat', x=720, g=GND + 60,
            p=dict(rot=-8, torso=-10, lhip=80, lkn=-10, rhip=70, rkn=-10, lsh=20, lel=-10, rsh=20, rel=-10, head=12 if c < DOOR8 else 0))
    sweat(ctx, m['head'][0] - m['R'] * 1.0, m['head'][1] - m['R'] * 0.3, c, 0.9)
    if c >= PEE8:
        twitch(ctx, m['head'][0] + m['R'] * 0.7, m['head'][1] - m['R'] * 0.9, c, 1.3)
    k = puffy(ctx, KIDC, SUIT, 1060, GND, 0.9, c, 'happy' if c < DOOR8 else 'shock', 'grin' if c < DOOR8 else 'o', arm=10, layers=3)
    if c >= DOOR8:
        flake_fall(ctx, c, 18, 7, 1500, 1760, 940, FLOOR)
        u = eio((c - DOOR8) / 12)
        dd = puffy(ctx, DADC, DSUIT, lerp(1760, 1560, u), GND, 1.12, c, 'normal' if c < PEE8 else 'closed', 'smile' if c < PEE8 else 'wavy',
                   arm=12, layers=3, hatc=RED, scarfc=GOLD, gog=True, f_=-1, wob=0.03 if c >= PEE8 else 0,
                   tilt=3 * math.sin(c * 0.6) if c >= PEE8 else 0)
        shovel(ctx, dd['hands'][1][0] + 10, dd['hands'][1][1] + 40, 0.15)
        if c >= PEE8:
            sweat(ctx, dd['head'][0] - dd['R'] * 1.0, dd['head'][1] - dd['R'] * 0.2, c, 1.0)
    ctx.restore()
    if c < DOOR8:
        card(ctx, 'p3', c, 0, DOOR8)
    if CARD8 <= c:
        card(ctx, 'p2', c, CARD8, 200)
    if AGAIN8 <= c < DOOR8:
        label2(ctx, "\"Done.", "AGAIN.\"", WHITE, pop(c, AGAIN8, AGAIN8 + 3), 140, col2=GOLD, y=1400)
    elif DOOR8 <= c < HONEY8:
        label(ctx, "*creeeak...*", 540, 1440, 130, WHITE, 0.03, pop(c, DOOR8, DOOR8 + 3))
    elif HONEY8 <= c < PEE8:
        label(ctx, "\"Honey...?\"", 540, 1440, 150, ORANGE, -0.03, pop(c, HONEY8, HONEY8 + 3))
    elif PEE8 <= c < TW8:
        label2(ctx, "\"...I need", "to PEE.\"", WHITE, pop(c, PEE8, PEE8 + 3), 140, col2=YEL, y=1400)
    elif c >= TW8:
        label(ctx, "\"...NOPE.\"", 540, 1440, 170, RED, 0.03, pop(c, TW8, TW8 + 3))
    return cam_


def s_loop(ctx, f):
    return s1(ctx, f, f - 615 + 2)


SHOTS = [(0, s1), (66, s2), (150, s3), (235, s4), (300, s5), (380, s6), (440, s7), (520, s8), (615, s_loop)]
CUTS = [66, 150, 235, 300, 380, 440, 520, 615]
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
                              "-i", "out/snowsuit_pee_audio.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-profile:v", "high", "-level", "4.2",
                              "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-g", "30", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                              "-shortest", "-movflags", "+faststart", sys.argv[2]], stdin=subprocess.PIPE)
        for f in range(N):
            p.stdin.write(bytes(render1(f).get_data()))
        p.stdin.close(); p.wait()
