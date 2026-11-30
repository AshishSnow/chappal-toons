"""'PICTURE DAY'. Original, general-audience comedy short, 22s.
Hook:   cosy front-hallway medium shot (family photo frames, console table + plant, front door with wreath, cat bed):
        Mom combing the kid's hair into a PERFECT shiny side part, bow tie, kid frozen stiff, Mom's laser glare
        "DON'T. MOVE." + caption 'PICTURE DAY:'.
Beat 0: Mom steps back, hands clasped "PERFECT." *ding* sparkles.
Beat 1: RECESS: windy school yard *FWOOOSH!* leaves + hair blasts into spikes.
Beat 2: LUNCH: ketchup bottle *SPLURT!* right on the shirt.
Beat 3: ...an apple *CRUNCH* -> *PING!* the wobbly tooth flies out. "...oops."
Studio: photographer "SAY CHEESE!!" -> huge gap-tooth spiky ketchup grin -> *FLASH!*
Close-up (the one face shot): Mom opens the photo "WHAT HAPPENED?!"
Twist:  Grandma walks in with the old album "Oh honey... THAT'S nothing." -> split screen: MOM, AGE 8 | HIM, AGE 8 -
        identical spiky gap-tooth grins. PLOT TWIST: IT RUNS IN THE FAMILY. -> hook loop."""
from eng3 import *
import doodle, sys, subprocess, random
from doodle import INK, fl, ink, draw
from scenes6 import pop, sparkle, shake_at
from scenes32 import label, rect_r, face
from scenes48 import label2
from scenes58 import sweat
import scenes13
from scenes13 import card as _card13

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
KETCH = hx('e8202f')
MOM = dict(doodle.MOM_G, shirt=hx('ff5fa8'), pants=hx('2f4a8a'), shoes=hx('ffc93c'))
KID = dict(doodle.BOY, hood=False, shades=False, shirt=hx('8fd3ff'), pants=hx('2f4a8a'), shoes=hx('ff8a1f'))
LITTLE_MOM = dict(doodle.MOM_G, shirt=hx('ffc93c'), sindoor=False)
GRAN = dict(doodle.NMOM, hair=hx('dcdce6'), shirt=hx('b98cff'), pants=hx('5a4a8a'), shoes=hx('ff6b8a'), glasses=hx('8a3cff'))
PHOTOG = dict(doodle.NEIGHBOR, shirt=hx('22b45a'), pants=hx('34477e'))
N = 660
FLOOR, GND = 1560, 1595
KM, KK = 1.08, 0.94
MOMX, KIDX = 640, 930

CAPS = {'p1': [[("PICTURE ", OUT), ("DAY:", BLUE)]],
        'p2': [[("PLOT TWIST:", RED)], [("IT RUNS IN THE ", OUT), ("FAMILY.", PURPLE)]]}
scenes13.CAPS = CAPS
card = _card13


# ------------------------------------------------------------------ kid overlays (picture-day state)
def hd(d, f_=1):
    return d['head'][0], d['head'][1], d['R'], f_


def spikes(ctx, d, amt, col, f_=1, lf=0):
    """hair blasted into wild spikes; amt 0..1"""
    if amt <= 0:
        return
    x, y, R, _ = hd(d, f_)
    n = 9
    for i in range(n):
        a = math.pi * (1.08 + 0.84 * i / (n - 1))
        L = R * (0.35 + 0.35 * amt + 0.08 * math.sin(i * 2.7 + lf * 0.3))
        bx, by = x + math.cos(a) * R * 0.92, y - R * 0.08 + math.sin(a) * R * 0.92
        tx, ty = x + math.cos(a + 0.12) * (R * 0.92 + L), y - R * 0.08 + math.sin(a + 0.12) * (R * 0.92 + L)
        w = 0.2
        poly(ctx, [(x + math.cos(a - w) * R * 0.85, y - R * 0.08 + math.sin(a - w) * R * 0.85), (tx, ty),
                   (x + math.cos(a + w) * R * 0.85, y - R * 0.08 + math.sin(a + w) * R * 0.85)])
        fl(ctx, col, max(2.5, R * 0.03))


def shine(ctx, d, lf=0):
    """freshly combed: shiny comb lines + sparkles"""
    x, y, R, _ = hd(d)
    for k in range(3):
        ctx.new_path(); ctx.arc(x, y - R * 0.1, R * (0.62 + 0.13 * k), math.pi * 1.2, math.pi * 1.62)
    setc(ctx, (1, 1, 1, 0.55)); ctx.set_line_width(R * 0.04); ctx.stroke()
    for k in range(2):
        s = 0.6 + 0.4 * abs(math.sin(lf * 0.2 + k * 1.7))
        sparkle(ctx, x - R * 0.7 + k * R * 1.5, y - R * 1.05 + k * R * 0.2, R * 0.2 * s, WHITE)


def bowtie(ctx, d, col=RED):
    x, y, R, _ = hd(d)
    cy = y + R * 0.98
    poly(ctx, [(x, cy), (x - R * 0.3, cy - R * 0.16), (x - R * 0.3, cy + R * 0.16)]); fl(ctx, col, max(2.5, R * 0.03))
    poly(ctx, [(x, cy), (x + R * 0.3, cy - R * 0.16), (x + R * 0.3, cy + R * 0.16)]); fl(ctx, col, max(2.5, R * 0.03))
    ellipse(ctx, x, cy, R * 0.09, R * 0.09); fl(ctx, dark(col, 0.85), max(2.5, R * 0.03))


def stain(ctx, d, amt=1.0, f_=1):
    if amt <= 0:
        return
    x, y, R, _ = hd(d)
    cx, cy = x + f_ * R * 0.05, y + R * 1.45
    ctx.save(); ctx.translate(cx, cy); ctx.scale(amt, amt)
    rnd = random.Random(4)
    ctx.new_path()
    for i in range(13):
        a = i / 13 * 2 * math.pi
        r = R * (0.26 if i % 2 else 0.4) * rnd.uniform(0.8, 1.15)
        (ctx.move_to if i == 0 else ctx.line_to)(math.cos(a) * r, math.sin(a) * r)
    ctx.close_path(); fl(ctx, KETCH, max(2.5, R * 0.025))
    for dx, dy, r in ((R * 0.5, -R * 0.2, 0.06), (-R * 0.45, R * 0.3, 0.05), (R * 0.2, R * 0.48, 0.045)):
        ellipse(ctx, dx, dy, R * r, R * r); setc(ctx, KETCH); ctx.fill()
    ctx.restore()


def gap(ctx, d, f_=1):
    """missing front tooth in a 'grin' mouth"""
    x, y, R, _ = hd(d)
    mx = x + f_ * R * 0.15
    rect_r(ctx, mx - R * 0.045, y + R * 0.43, R * 0.09, R * 0.085, R * 0.02); setc(ctx, hx('5a1020')); ctx.fill()


def comb(ctx, x, y, a=0.0, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    rect_r(ctx, -10, -60, 34, 120, 10); fl(ctx, hx('ff8ac8'), 4)
    for k in range(9):
        ctx.move_to(24, -52 + k * 13); ctx.line_to(44, -52 + k * 13)
    ink(ctx, 5); ctx.stroke()
    ctx.restore()


# ------------------------------------------------------------------ people
def stand(ctx, ch, x, k, p, f_=1, g=GND):
    p = dict(p); p['head'] = p.get('head', 0) + 1.5 * math.sin(_F[0] * 0.11 + x * 0.013)
    return draw(ctx, x, g - 186 * k, k, f_, ch, p)


def kid(ctx, lf, eye='normal', mouth='smile', p=None, x=KIDX, f_=-1, neat=0, spk=0.0, ketch=0.0, gp=False, bow=True, k=KK):
    q = dict(eye=eye, mouth=mouth, lsh=14, lel=-10, rsh=14, rel=-10, head=0)
    q.update(p or {})
    ch = dict(KID)
    if spk > 0.6:
        ch['hair'] = KID['hair']
    d = stand(ctx, ch, x, k, P(**q), f_)
    spikes(ctx, d, spk, KID['hair'], f_, lf)
    if bow:
        bowtie(ctx, d)
    stain(ctx, d, ketch, f_)
    if gp:
        gap(ctx, d, f_)
    if neat:
        shine(ctx, d, lf)
    return d


def mom(ctx, lf, eye='glare', mouth='flat', p=None, f_=1, x=MOMX, k=KM):
    q = dict(eye=eye, mouth=mouth, lsh=14, lel=-20, rsh=40, rel=-30, head=-3)
    q.update(p or {})
    return stand(ctx, MOM, x, k, P(**q), f_)


# ------------------------------------------------------------------ photo prop
def photo(ctx, cx, cy, w, h, who='kid', lf=0, rot=0.0, cap=None):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot)
    rect_r(ctx, -w / 2, -h / 2, w, h, 8); fl(ctx, hx('fffdf6'), 5)
    iw, ih = w - 36, h - 90
    ctx.save(); ctx.rectangle(-iw / 2, -h / 2 + 18, iw, ih); ctx.clip()
    ctx.set_source(vgrad(ctx, 0, -h / 2, 0, h / 2, [(0, hx('7fb2ff')), (1, hx('3d6fd6'))])); ctx.paint()
    rnd = random.Random(7)
    for _ in range(18):
        ellipse(ctx, rnd.uniform(-iw / 2, iw / 2), rnd.uniform(-h / 2, h / 2), rnd.uniform(20, 50), rnd.uniform(14, 30))
        setc(ctx, (1, 1, 1, 0.12)); ctx.fill()
    Rt = iw * 0.27
    fy = -h / 2 + 18 + ih * 0.42
    ch = KID if who == 'kid' else LITTLE_MOM
    face(ctx, ch, P(eye='happy', mouth='grin', head=0), 0, fy, Rt, 0, 1)
    d = {'head': (0, fy), 'R': Rt}
    spikes(ctx, d, 1.0, ch['hair'], 1, 0)
    if who == 'kid':
        bowtie(ctx, d)
    else:
        hb = {'head': (-Rt * 0.55, fy - Rt * 1.05), 'R': Rt * 0.9}
        bowtie(ctx, {'head': (hb['head'][0], hb['head'][1] - Rt * 0.9), 'R': Rt * 1.1}, PINK)
    stain(ctx, d, 0.9)
    gap(ctx, d, 1)
    ctx.restore()
    ctx.rectangle(-iw / 2, -h / 2 + 18, iw, ih); ink(ctx, 3); ctx.stroke()
    if cap:
        text(ctx, cap, 0, h / 2 - 38, 40, OUT, outline=WHITE, ow=0, shadow=False)
    ctx.restore()


# ------------------------------------------------------------------ sets
def cat_bed(ctx, x, y, eye_open=False):
    ellipse(ctx, x, y + 40, 120, 42); fl(ctx, hx('8fd3ff'), 5)
    ellipse(ctx, x, y + 26, 86, 26); setc(ctx, hx('d6f0ff')); ctx.fill()
    ellipse(ctx, x, y + 6, 62, 32); fl(ctx, hx('ffb35c'), 4)
    ellipse(ctx, x + 50, y - 8, 28, 24); fl(ctx, hx('ffb35c'), 4)
    for sx_ in (x + 38, x + 62):
        poly(ctx, [(sx_ - 9, y - 26), (sx_, y - 46), (sx_ + 9, y - 26)]); fl(ctx, hx('ffb35c'), 3)
    for ex in (x + 42, x + 60):
        ctx.move_to(ex - 5, y - 8); ctx.line_to(ex + 5, y - 8)
    ink(ctx, 3); ctx.stroke()


def frame_pic(ctx, x, y, w, h, col, kind):
    rect_r(ctx, x - w / 2, y - h / 2, w, h, 8); fl(ctx, col, 5)
    rect_r(ctx, x - w / 2 + 16, y - h / 2 + 16, w - 32, h - 32, 5); fl(ctx, hx('dff3ff') if kind != 'sun' else hx('fff1c4'), 3)
    if kind == 'sun':
        ellipse(ctx, x, y, w * 0.18, w * 0.18); fl(ctx, GOLD, 3)
    elif kind == 'heart':
        ctx.save(); ctx.translate(x, y + 6)
        ctx.move_to(0, 22); ctx.curve_to(-40, -6, -22, -36, 0, -16); ctx.curve_to(22, -36, 40, -6, 0, 22); ctx.close_path()
        fl(ctx, PINK, 3); ctx.restore()
    else:   # tiny smiley family
        for k in range(3):
            ellipse(ctx, x - w * 0.22 + k * w * 0.22, y + 4, w * 0.09, w * 0.09); fl(ctx, hx('f3c29a'), 2.5)


def home(ctx, lf):
    ctx.rectangle(-3000, -3000, 9000, 9000); setc(ctx, hx('ffe6d6')); ctx.fill()
    rnd = random.Random(130)
    for k in range(80):
        x, y = rnd.uniform(-300, 2300), rnd.uniform(200, 1240)
        sparkle(ctx, x, y, 9, hx('ffc2a8')) if k % 2 else (ellipse(ctx, x, y, 6, 6), setc(ctx, hx('ffc2a8')), ctx.fill())
    ctx.rectangle(-3000, FLOOR - 300, 9000, 300); setc(ctx, hx('fff6df')); ctx.fill()
    ctx.move_to(-3000, FLOOR - 300); ctx.line_to(6000, FLOOR - 300); ink(ctx, 5); ctx.stroke()
    for k in range(-10, 40):
        ctx.move_to(k * 120, FLOOR - 280); ctx.line_to(k * 120, FLOOR - 20)
    setc(ctx, hx('efe0bf')); ctx.set_line_width(4); ctx.stroke()
    ctx.rectangle(-3000, FLOOR, 9000, 3000); setc(ctx, hx('d9a46a')); ctx.fill()
    ctx.move_to(-3000, FLOOR); ctx.line_to(6000, FLOOR); ink(ctx, 6); ctx.stroke()
    for k in range(-30, 60):
        ctx.move_to(k * 110, FLOOR); ctx.line_to(k * 110 - 300, FLOOR + 900)
    setc(ctx, hx('c78f58')); ctx.set_line_width(4); ctx.stroke()
    # front door (right) with wreath
    x0, x1, top = 1500, 1760, 940
    rect_r(ctx, x0 - 24, top - 24, x1 - x0 + 48, FLOOR - top + 24, 10); fl(ctx, WHITE, 5)
    ctx.rectangle(x0, top, x1 - x0, FLOOR - top); fl(ctx, hx('3fb8a0'), 5)
    rect_r(ctx, x0 + 60, top + 60, 140, 140, 60); fl(ctx, hx('bfeaff'), 4)
    ellipse(ctx, x0 + 40, top + 360, 12, 12); fl(ctx, GOLD, 3)
    ctx.new_path(); ctx.arc((x0 + x1) / 2, top + 300, 48, 0, 2 * math.pi); setc(ctx, INK); ctx.set_line_width(30); ctx.stroke()
    ctx.new_path(); ctx.arc((x0 + x1) / 2, top + 300, 48, 0, 2 * math.pi); setc(ctx, GREEN); ctx.set_line_width(20); ctx.stroke()
    ellipse(ctx, (x0 + x1) / 2, top + 346, 16, 12); fl(ctx, RED, 3)
    rect_r(ctx, x0 - 10, FLOOR + 10, x1 - x0 + 20, 40, 10); fl(ctx, hx('ffb347'), 4)
    # gallery wall of family photos
    frame_pic(ctx, 560, 820, 170, 200, GOLD, 'fam')
    frame_pic(ctx, 800, 760, 130, 130, PURPLE, 'heart')
    frame_pic(ctx, 1010, 840, 150, 180, BLUE, 'sun')
    frame_pic(ctx, 1240, 760, 120, 150, PINK, 'fam')
    # console table + lamp + plant
    tx0, tx1, ty = 40, 420, FLOOR - 250
    for lx in (tx0 + 30, tx1 - 30):
        rect_r(ctx, lx - 12, ty, 24, 250, 8); fl(ctx, hx('a8683e'), 4)
    rect_r(ctx, tx0, ty - 26, tx1 - tx0, 34, 10); fl(ctx, hx('c98a52'), 5)
    poly(ctx, [(tx0 + 80, ty - 26), (tx0 + 120, ty - 26), (tx0 + 110, ty - 120), (tx0 + 90, ty - 120)]); fl(ctx, hx('8fd3ff'), 4)
    poly(ctx, [(tx0 + 40, ty - 120), (tx0 + 160, ty - 120), (tx0 + 130, ty - 210), (tx0 + 70, ty - 210)]); fl(ctx, YEL, 4)
    rect_r(ctx, tx1 - 130, ty - 90, 70, 66, 14); fl(ctx, hx('ff8a5c'), 4)
    for a in (-0.7, -0.25, 0.2, 0.6):
        ellipse(ctx, tx1 - 95 + 50 * math.sin(a), ty - 120 - 20 * math.cos(a), 18, 40, a); fl(ctx, GREEN, 4)
    # rug + cat bed
    ellipse(ctx, 840, FLOOR + 110, 420, 70); fl(ctx, hx('b98cff'), 5)
    ellipse(ctx, 840, FLOOR + 110, 330, 46); setc(ctx, hx('d7c0ff')); ctx.fill()
    cat_bed(ctx, 1330, FLOOR + 40)


def yard(ctx, lf, wind=0.0):
    ctx.set_source(vgrad(ctx, 0, 0, 0, FLOOR, [(0, hx('7fd0ff')), (1, hx('d6f2ff'))])); ctx.rectangle(-3000, -3000, 9000, 9000); ctx.fill()
    for k, (x, y) in enumerate(((100, 700), (900, 560), (1500, 760))):
        cloud(ctx, x + (lf * 6 * wind) % 400 - 200 * wind, y, 1.1)
    # school building
    rect_r(ctx, 1150, 700, 900, 700, 10); fl(ctx, hx('ff9f7a'), 6)
    poly(ctx, [(1120, 710), (1600, 480), (2080, 710)]); fl(ctx, hx('c0504a'), 6)
    for c in range(3):
        for r in range(2):
            rect_r(ctx, 1220 + c * 160, 800 + r * 220, 110, 130, 8); fl(ctx, hx('bfeaff'), 4)
    ellipse(ctx, 1600, 590, 60, 60); fl(ctx, WHITE, 4)
    ctx.move_to(1600, 590); ctx.line_to(1600, 555); ctx.move_to(1600, 590); ctx.line_to(1625, 600); ink(ctx, 5); ctx.stroke()
    # fence
    for k in range(-12, 30):
        rect_r(ctx, k * 70, FLOOR - 220, 44, 220, 18); fl(ctx, WHITE, 4)
    ctx.rectangle(-1000, FLOOR - 170, 4000, 26); fl(ctx, WHITE, 4)
    ctx.rectangle(-3000, FLOOR, 9000, 3000); setc(ctx, hx('7fd06a')); ctx.fill()
    ctx.move_to(-3000, FLOOR); ctx.line_to(6000, FLOOR); ink(ctx, 6); ctx.stroke()
    rnd = random.Random(2)
    for _ in range(60):
        x, y = rnd.uniform(-300, 2200), rnd.uniform(FLOOR + 20, FLOOR + 600)
        ctx.move_to(x, y); ctx.line_to(x + 6 + 20 * wind, y - 22)
    setc(ctx, hx('4fae48')); ctx.set_line_width(4); ctx.stroke()
    # tree bending in the wind (left)
    bend = 40 * wind * (0.8 + 0.2 * math.sin(lf * 0.5))
    ctx.move_to(150, FLOOR); ctx.curve_to(150, FLOOR - 200, 170 + bend * 0.4, FLOOR - 380, 160 + bend, FLOOR - 520)
    setc(ctx, INK); ctx.set_line_width(64); ctx.stroke()
    ctx.move_to(150, FLOOR); ctx.curve_to(150, FLOOR - 200, 170 + bend * 0.4, FLOOR - 380, 160 + bend, FLOOR - 520)
    setc(ctx, hx('a8683e')); ctx.set_line_width(50); ctx.stroke()
    for dx, dy, r in ((-90, -560, 120), (90, -580, 130), (0, -700, 140)):
        ellipse(ctx, 160 + bend * 1.3 + dx, FLOOR + dy, r, r * 0.85); fl(ctx, hx('4fbf5a'), 5)
    # swing
    ctx.move_to(560, FLOOR); ctx.line_to(640, FLOOR - 520); ctx.line_to(720, FLOOR)
    ctx.move_to(940, FLOOR); ctx.line_to(860, FLOOR - 520); ctx.line_to(780, FLOOR)
    ctx.move_to(620, FLOOR - 520); ctx.line_to(880, FLOOR - 520)
    setc(ctx, INK); ctx.set_line_width(22); ctx.stroke_preserve(); setc(ctx, RED); ctx.set_line_width(12); ctx.stroke()
    sw = 0.25 * wind * math.sin(lf * 0.4)
    for sx in (720, 800):
        ctx.move_to(sx, FLOOR - 520); ctx.line_to(sx + 300 * math.sin(sw), FLOOR - 520 + 300 * math.cos(sw))
    ink(ctx, 5); ctx.stroke()
    rect_r(ctx, 700 + 300 * math.sin(sw), FLOOR - 230 + 300 * (math.cos(sw) - 1), 120, 22, 8); fl(ctx, GOLD, 4)


def cafeteria(ctx, lf):
    ctx.rectangle(-3000, -3000, 9000, 9000); setc(ctx, hx('c9f2e4')); ctx.fill()
    for i in range(-10, 30):
        for j in range(0, 14):
            ctx.rectangle(i * 90, 500 + j * 90, 90, 90)
    setc(ctx, hx('b2e6d4')); ctx.set_line_width(3); ctx.stroke()
    # menu board
    rect_r(ctx, 350, 620, 520, 300, 12); fl(ctx, hx('3a5a4a'), 6)
    text(ctx, "TODAY:", 610, 690, 50, WHITE, outline=WHITE, ow=0, shadow=False)
    text(ctx, "PIZZA", 610, 770, 56, GOLD, outline=WHITE, ow=0, shadow=False)
    for k, c in enumerate((RED, GOLD, BLUE, PINK, GREEN)):          # bunting
        poly(ctx, [(1000 + k * 120, 560), (1110 + k * 120, 560), (1055 + k * 120, 640)]); fl(ctx, c, 4)
    ctx.move_to(980, 560); ctx.line_to(1620, 560); ink(ctx, 4); ctx.stroke()
    rect_r(ctx, 1100, 760, 240, 300, 10); fl(ctx, hx('bfeaff'), 5)     # window
    ctx.move_to(1220, 760); ctx.line_to(1220, 1060); ctx.move_to(1100, 910); ctx.line_to(1340, 910); ink(ctx, 5); ctx.stroke()
    ctx.rectangle(-3000, FLOOR, 9000, 3000); setc(ctx, hx('f2e6c8')); ctx.fill()
    for i in range(-10, 30):
        ctx.move_to(i * 140, FLOOR); ctx.line_to(i * 140 - 200, FLOOR + 900)
    setc(ctx, hx('dfcfa8')); ctx.set_line_width(4); ctx.stroke()
    ctx.move_to(-3000, FLOOR); ctx.line_to(6000, FLOOR); ink(ctx, 6); ctx.stroke()


CTY = 1330   # cafeteria table top


def caf_table(ctx, tray=True, apple=None, ketch=None):
    rect_r(ctx, 200, CTY, 1500, 46, 14); fl(ctx, hx('ffb35c'), 6)
    for lx in (320, 1580):
        rect_r(ctx, lx - 14, CTY + 40, 28, FLOOR + 60 - CTY - 40, 8); fl(ctx, hx('8a8a96'), 4)
    if tray:
        rect_r(ctx, 640, CTY - 30, 330, 36, 10); fl(ctx, hx('ff7aa8'), 5)
        poly(ctx, [(680, CTY - 30), (830, CTY - 30), (760, CTY - 110)]); fl(ctx, GOLD, 4)          # pizza slice
        for px, py in ((740, CTY - 60), (770, CTY - 80)):
            ellipse(ctx, px, py, 10, 10); setc(ctx, RED); ctx.fill()
        rect_r(ctx, 880, CTY - 110, 56, 84, 8); fl(ctx, WHITE, 4)                                 # milk carton
        poly(ctx, [(880, CTY - 110), (908, CTY - 140), (936, CTY - 110)]); fl(ctx, BLUE, 4)


def ketchup_bottle(ctx, x, y, a=0.0, squeeze=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a)
    sq = 1 - 0.25 * squeeze
    rect_r(ctx, -36 * sq, -80, 72 * sq, 150, 26); fl(ctx, KETCH, 5)
    rect_r(ctx, -22, -110, 44, 34, 8); fl(ctx, WHITE, 4)
    poly(ctx, [(-10, -110), (10, -110), (4, -138), (-4, -138)]); fl(ctx, WHITE, 3)
    ellipse(ctx, -12 * sq, -20, 8, 30); setc(ctx, (1, 1, 1, 0.5)); ctx.fill()
    ctx.restore()


def apple(ctx, x, y, s=1.0, bite=False):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ellipse(ctx, 0, 0, 44, 40); fl(ctx, RED, 4)
    if bite:
        ellipse(ctx, 40, -6, 18, 16); setc(ctx, hx('fff6df')); ctx.fill()
    ctx.move_to(0, -38); ctx.line_to(4, -58); ink(ctx, 5); ctx.stroke()
    ellipse(ctx, 18, -52, 16, 8, -0.4); fl(ctx, GREEN, 3)
    ctx.restore()


def studio(ctx, lf):
    ctx.rectangle(-3000, -3000, 9000, 9000); setc(ctx, hx('ffd9a0')); ctx.fill()     # gym wall
    for j in range(16):
        ctx.move_to(-3000, 200 + j * 90); ctx.line_to(6000, 200 + j * 90)
    setc(ctx, hx('f2c785')); ctx.set_line_width(4); ctx.stroke()
    # PICTURE DAY banner
    rect_r(ctx, 420, 520, 900, 130, 16); fl(ctx, WHITE, 6)
    text(ctx, "PICTURE DAY", 870, 588, 84, BLUE, outline=WHITE, ow=0, shadow=False)
    for k, c in enumerate((RED, GOLD, GREEN, PINK)):
        sparkle(ctx, 450 + k * 280, 500 + 20 * (k % 2), 22, c)
    # mottled blue backdrop on a stand
    ctx.move_to(380, 690); ctx.line_to(380, FLOOR); ctx.move_to(1360, 690); ctx.line_to(1360, FLOOR); ink(ctx, 14); ctx.stroke()
    ctx.rectangle(400, 700, 940, FLOOR + 40 - 700)
    ctx.save(); ctx.clip_preserve()
    setc(ctx, hx('5a8de6')); ctx.fill()
    rnd = random.Random(11)
    for _ in range(40):
        ellipse(ctx, rnd.uniform(400, 1340), rnd.uniform(700, FLOOR), rnd.uniform(40, 110), rnd.uniform(30, 70))
        setc(ctx, (1, 1, 1, 0.1)); ctx.fill()
    ctx.restore()
    ctx.rectangle(400, 700, 940, FLOOR + 40 - 700); ink(ctx, 5); ctx.stroke()
    ctx.rectangle(-3000, FLOOR, 9000, 3000); setc(ctx, hx('e8b46a')); ctx.fill()
    for i in range(-10, 30):
        ctx.move_to(i * 120, FLOOR); ctx.line_to(i * 120, FLOOR + 900)
    setc(ctx, hx('d39d55')); ctx.set_line_width(3); ctx.stroke()
    ctx.move_to(-3000, FLOOR); ctx.line_to(6000, FLOOR); ink(ctx, 6); ctx.stroke()
    # stool
    rect_r(ctx, 740, FLOOR - 180, 260, 34, 12); fl(ctx, RED, 5)
    for lx in (770, 970):
        ctx.move_to(lx, FLOOR - 150); ctx.line_to(lx + (lx - 870) * 0.1, FLOOR + 30)
    ink(ctx, 12); ctx.stroke()
    # softbox umbrella (left)
    ctx.move_to(200, FLOOR + 20); ctx.line_to(200, 900); ink(ctx, 10); ctx.stroke()
    ctx.new_path(); ctx.arc(200, 900, 150, math.pi * 1.1, math.pi * 1.9); ctx.close_path(); fl(ctx, WHITE, 5)


def tripod_cam(ctx, x, y, flash=0.0):
    for dx in (-90, 0, 90):
        ctx.move_to(x, y + 60); ctx.line_to(x + dx, FLOOR + 40)
    ink(ctx, 10); ctx.stroke()
    rect_r(ctx, x - 90, y - 50, 180, 110, 18); fl(ctx, hx('3a3a4a'), 5)
    rect_r(ctx, x - 40, y - 82, 80, 36, 8); fl(ctx, hx('5a5a6a'), 4)
    ellipse(ctx, x - 100, y + 5, 46, 46); fl(ctx, hx('2a2a3a'), 5)
    ellipse(ctx, x - 100, y + 5, 26, 26); fl(ctx, hx('7fb2ff'), 3)
    if flash > 0:
        rays_c = (1, 1, 0.8, flash)
        for k in range(12):
            a = k * math.pi / 6
            ctx.move_to(x - 20 + math.cos(a) * 50, y - 64 + math.sin(a) * 50); ctx.line_to(x - 20 + math.cos(a) * 170, y - 64 + math.sin(a) * 170)
        setc(ctx, rays_c); ctx.set_line_width(12); ctx.stroke()


# ------------------------------------------------------------------ shot 1: hook (DON'T. MOVE.)
def comb_scene(ctx, lf, happy=False):
    home(ctx, lf)
    if not happy:
        m = mom(ctx, lf, 'glare', 'flat', p=dict(rsh=150, rel=-20, lsh=40, lel=-60, head=6, torso=8))
    else:
        m = mom(ctx, lf, 'happy', 'grin', p=dict(rsh=120, rel=-120, lsh=120, lel=-120, head=-4))
    d = kid(ctx, lf, 'shock' if not happy else 'happy', 'flat' if not happy else 'smile',
            p=dict(lsh=4, lel=0, rsh=4, rel=0, head=0), neat=1)
    if not happy:
        hxx, hyy = m['front']
        cx = hxx + 40 + 30 * math.sin(lf * 0.55)
        comb(ctx, cx, min(hyy, d['head'][1] - d['R'] * 1.05) - 10, 1.57 + 0.15, 0.9)
        sweat(ctx, d['head'][0] - d['R'] * 1.05, d['head'][1] - d['R'] * 0.3, lf, 0.8)
    return m, d


def s1(ctx, f, lf=None):
    lf = f if lf is None else lf
    z = 1.13 + 0.04 * eio(pop(lf, 0, 54))
    ctx.save(); cam(ctx, 800, 1260, z, 0, shake_at(lf, [0], 5, 8), f)
    comb_scene(ctx, lf)
    ctx.restore()
    card(ctx, 'p1', f, -6 if lf == f else f - lf - 6)
    t = 1 if lf == f else pop(lf, 0, 3)
    label(ctx, "\"DON'T. MOVE.\"", 540, 1470, 140, WHITE, -0.03, t)


# ------------------------------------------------------------------ shot 2: PERFECT -> recess wind
def s2(ctx, f):
    il = f - 60
    if il < 45:
        c = il
        ctx.save(); cam(ctx, 800, 1240, 1.08 + 0.03 * eio(c / 45), 1.0, 0, f)
        comb_scene(ctx, c, happy=True)
        for k in range(4):
            a = c * 0.08 + k * 1.57
            sparkle(ctx, KIDX + math.cos(a) * 230, 1080 + math.sin(a) * 120, 26, GOLD)
        ctx.restore()
        label(ctx, "*ding!*", 540, 560, 96, GOLD, 0.03, pop(c, 2, 5))
        label(ctx, "\"PERFECT.\"", 540, 1470, 150, PINK, -0.03, pop(c, 4, 8))
        return
    c = il - 45   # 0..80 recess: wind blast
    blow = pop(c, 22, 40)
    ctx.save(); cam(ctx, 900, 1250, 1.1, -1.5 if c > 22 else 0, shake_at(c, [22], 10, 10) + 3 * blow, f)
    yard(ctx, c, 0.2 + blow)
    if c >= 20:
        rnd = random.Random(int(c))
        for k in range(10):   # leaves + wind streaks
            x = (rnd.uniform(-200, 1800) + c * 40) % 2000 - 100
            y = rnd.uniform(900, 1500)
            ctx.new_path(); ctx.move_to(x - 260, y + 20); ctx.line_to(x - 60, y + 20)
            setc(ctx, (1, 1, 1, 0.8)); ctx.set_line_width(6); ctx.stroke()
            ctx.new_path(); ellipse(ctx, x, y, 18, 9, rnd.uniform(0, 3)); fl(ctx, (ORANGE, GOLD, GREEN)[k % 3], 3); ctx.new_path()
    lean = 8 * blow
    d = kid(ctx, c, 'happy' if c < 22 else 'shock', 'smile' if c < 22 else 'scream',
            p=dict(torso=-lean, lsh=30 + 120 * blow, lel=-20, rsh=30 + 100 * blow, rel=-30, head=-4), x=900, f_=1,
            neat=1 if c < 22 else 0, spk=blow)
    ctx.restore()
    label(ctx, "RECESS:", 540, 560, 104, WHITE, -0.03, pop(c, 0, 4))
    if c >= 22:
        label(ctx, "*FWOOOSH!*", 540, 1470, 140, CYAN, 0.03, pop(c, 22, 26))


# ------------------------------------------------------------------ shot 3: lunch ketchup -> apple tooth
def s3(ctx, f):
    il = f - 185
    if il < 70:
        c = il
        hit = 26
        ctx.save(); cam(ctx, 1020, 1240, 1.12, 1.0, shake_at(c, [hit], 10, 14), f)
        cafeteria(ctx, c)
        caf_table(ctx)
        d = kid(ctx, c, 'normal' if c < hit else 'shock', 'smile' if c < hit else 'open',
                p=dict(rsh=130 if c < hit else 150, rel=-60 if c < hit else -20, lsh=60, lel=-60, head=-6), x=1150, f_=-1,
                spk=1.0, ketch=pop(c, hit, hit + 4) if c >= hit else 0)
        if c < hit + 10:
            fx, fy = d['front']
            sq = pop(c, hit - 4, hit)
            ketchup_bottle(ctx, fx - 40, fy + 30, 1.75 + 0.2 * sq, sq)
        if hit <= c < hit + 8:
            x, y = d['head'][0], d['head'][1] + d['R'] * 1.45
            for k in range(6):
                a = k * 1.05
                ellipse(ctx, x + math.cos(a) * (60 + 12 * (c - hit)), y + math.sin(a) * (40 + 8 * (c - hit)), 12, 12); setc(ctx, KETCH); ctx.fill()
        ctx.restore()
        label(ctx, "LUNCH:", 540, 560, 104, WHITE, -0.03, pop(c, 0, 4))
        if c >= hit:
            label(ctx, "*SPLURT!*", 540, 1470, 150, RED, 0.03, pop(c, hit, hit + 3))
        return
    c = il - 70   # 0..75 apple bite -> PING tooth
    bite, ping = 14, 30
    z = 1.2 + 0.08 * eio(pop(c, ping, ping + 30))
    ctx.save(); cam(ctx, 1080, 1200, z, -1.0, shake_at(c, [bite, ping], 8, 10), f)
    cafeteria(ctx, c)
    caf_table(ctx)
    done = c >= ping
    d = kid(ctx, c, 'happy' if c < bite else ('closed' if c < ping else 'shock'),
            'open' if c < bite else ('flat' if c < ping else 'grin'),
            p=dict(rsh=150 if c < ping + 6 else 60, rel=-110 if c < ping + 6 else -40, lsh=30, lel=-40, head=-4), x=1150, f_=-1,
            spk=1.0, ketch=1.0, gp=done)
    if c < ping + 6:
        fx, fy = d['front']
        apple(ctx, fx - 20, fy - 30, 1.0, c >= bite)
    if done:
        u = c - ping
        tx, ty = d['head'][0] - 40 - u * 18, d['head'][1] + d['R'] * 0.5 - 30 * u + 1.6 * u * u
        rect_r(ctx, tx - 12, ty - 14, 24, 30, 8); fl(ctx, WHITE, 3)
        if u < 10:
            sparkle(ctx, tx + 30, ty - 30, 22, GOLD)
    ctx.restore()
    if c < ping:
        label(ctx, "*CRUNCH*", 540, 560, 104, WHITE, 0.03, pop(c, bite, bite + 3))
    else:
        label(ctx, "*PING!*", 540, 560, 130, GOLD, -0.03, pop(c, ping, ping + 3))
        if c >= ping + 14:
            label(ctx, "\"...oops.\"", 540, 1470, 140, WHITE, -0.03, pop(c, ping + 14, ping + 18))


# ------------------------------------------------------------------ shot 4: studio SAY CHEESE -> FLASH
def s4(ctx, f):
    c = f - 330   # 0..100
    fl_at = 52
    if c < fl_at:   # wide: photographer + kid on stool
        ctx.save(); cam(ctx, 940, 1250, 1.0 + 0.08 * eio(c / fl_at), 0, 0, f)
        studio(ctx, c)
        d = kid(ctx, c, 'happy' if c >= 26 else 'normal', 'grin' if c >= 26 else 'smile',
                p=dict(rsh=40, rel=-30, lsh=40, lel=-30, head=0), x=760, f_=1, spk=1.0, ketch=1.0, gp=c >= 26, k=KK)
        stand(ctx, PHOTOG, 1330, 1.02, P(eye='happy', mouth='open' if c < 26 else 'grin', rsh=100, rel=-40, lsh=80, lel=-40, head=4), -1)
        tripod_cam(ctx, 1170, 1180)
        ctx.restore()
        if c < 26:
            label(ctx, "\"SAY CHEESE!!\"", 540, 1470, 140, GOLD, -0.03, pop(c, 2, 6))
        else:
            label(ctx, "*CHEEEESE*", 540, 1470, 140, WHITE, 0.03, pop(c, 26, 30))
        return
    u = c - fl_at   # FLASH + the printed photo frozen
    ctx.rectangle(0, 0, W, H); setc(ctx, hx('ffe9a8')); ctx.fill()
    rnd = random.Random(5)
    for k in range(14):
        sparkle(ctx, rnd.uniform(80, 1000), rnd.uniform(300, 1700), rnd.uniform(18, 36), (GOLD, PINK, CYAN)[k % 3])
    ctx.save(); cam(ctx, 540, 960, 1.0 + 0.03 * eio(u / 48), 2.0, shake_at(u, [0], 8, 12), f)
    photo(ctx, 540, 980, 640, 820, 'kid', u, -0.04)
    ctx.restore()
    if u < 6:
        ctx.rectangle(0, 0, W, H); setc(ctx, (1, 1, 1, 1 - u / 6)); ctx.fill()
    label(ctx, "*FLASH!*", 540, 470, 130, ORANGE, -0.04, pop(u, 0, 3))


# ------------------------------------------------------------------ shot 5: Mom close-up -> Gran -> split screen
def s5(ctx, f):
    c = f - 430   # 0..70 Mom close-up
    ctx.set_source(vgrad(ctx, 0, 0, 0, H, [(0, hx('ffd6e6')), (1, hx('fff3d0'))])); ctx.paint()
    for k in range(10):
        a = k * 0.628 + c * 0.01
        ctx.move_to(540, 700); ctx.line_to(540 + math.cos(a) * 1600, 700 + math.sin(a) * 1600)
        ctx.line_to(540 + math.cos(a + 0.2) * 1600, 700 + math.sin(a + 0.2) * 1600); ctx.close_path()
    setc(ctx, (1, 1, 1, 0.4)); ctx.fill()
    z = 1.0 + 0.05 * eio(c / 70)
    ctx.save(); cam(ctx, 540, 960, z, 0, shake_at(c, [14], 8, 12), f)
    sh = c >= 14
    face(ctx, MOM, P(eye='shock' if sh else 'happy', mouth='scream' if sh else 'smile', head=0), 540, 600, 190, 0, 1)
    photo(ctx, 540, 1070, 360, 440, 'kid', c, 0.05 * math.sin(c * 0.9) if sh else 0.0)
    ctx.restore()
    if sh:
        label2(ctx, "\"WHAT", "HAPPENED?!\"", WHITE, pop(c, 14, 18), 128, col2=RED, y=1450)
    else:
        label(ctx, "*rip*", 540, 1470, 100, WHITE, 0.03, pop(c, 2, 5))


def s6(ctx, f):
    lf = f - 500
    if lf >= 110:
        return s1(ctx, f, f - 610)
    if lf < 55:   # Gran walks in with the old album
        c = lf
        ctx.save(); cam(ctx, 900, 1250, 1.1, -1.0, 0, f)
        home(ctx, c)
        gx = lerp(380, 560, eio(c / 20))
        walk = math.sin(c * 0.6) * 18 if c < 20 else 0
        g = stand(ctx, GRAN, gx, 1.0, P(eye='happy', mouth='grin', rsh=100, rel=-60, lsh=20 + walk, lel=-20, rhip=walk, lhip=-walk, head=4), 1)
        fx, fy = g['front']
        photo(ctx, fx + 70, fy - 70, 170, 210, 'mom', c, 0.1)
        m = mom(ctx, c, 'shock', 'open', p=dict(rsh=95, rel=-60, lsh=30, lel=-40, head=-4), f_=-1, x=1180)
        mf = m['front']
        photo(ctx, mf[0] - 40, mf[1] - 50, 150, 186, 'kid', c, -0.1)
        ctx.restore()
        label2(ctx, "\"Oh honey...", "THAT'S nothing.\"", WHITE, pop(c, 6, 10), 112, col2=PURPLE, y=1450)
        return
    c = lf - 55   # 0..55 split screen: MOM, AGE 8 | HIM, AGE 8
    ctx.rectangle(0, 0, W / 2, H); setc(ctx, hx('ffd1e6')); ctx.fill()
    ctx.rectangle(W / 2, 0, W / 2, H); setc(ctx, hx('cfe9ff')); ctx.fill()
    for k in range(8):
        sparkle(ctx, 80 + (k % 4) * 280, 600 + (k // 4) * 900 + 30 * math.sin(c * 0.2 + k), 22, (PINK, BLUE, GOLD, PURPLE)[k % 4])
    sl = 1 - eio(pop(c, 0, 10))
    ctx.save(); cam(ctx, 540, 1000, 1.0, 0, shake_at(c, [10], 8, 10), f)
    photo(ctx, 290 - 500 * sl, 1010, 440, 580, 'mom', c, -0.05, "MOM, AGE 8")
    photo(ctx, 800 + 500 * sl, 1010, 440, 580, 'kid', c, 0.05, "HIM, AGE 8")
    ctx.restore()
    ctx.move_to(W / 2, 640); ctx.line_to(W / 2, 1400); ink(ctx, 8); ctx.stroke()
    card(ctx, 'p2', c, 8)
    if c >= 26:
        label(ctx, "\"...MOM!!\"", 540, 1470, 140, PINK, 0.03, pop(c, 26, 30))


SHOTS = [(0, s1), (60, s2), (185, s3), (330, s4), (430, s5), (500, s6)]
CUTS = (60, 105, 185, 255, 330, 382, 430, 500, 555, 610)


def render1(f):
    import sketch
    _F[0] = f
    sketch.BOIL[0] = int(f) // 4
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    ctx = cairo.Context(s)
    fn = [fn for st, fn in SHOTS if st <= f][-1]
    fn(ctx, f)
    g = cairo.RadialGradient(W / 2, H / 2, 600, W / 2, H / 2, 1250)
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0.1, 0.05, 0.15, 0.12)
    ctx.set_source(g); ctx.paint()
    for c in CUTS:
        if c <= f < c + 3:
            ctx.rectangle(0, 0, W, H); setc(ctx, (1, 1, 1, 0.22 * (1 - (f - c) / 3))); ctx.fill()
    sketch.paper(s)
    return s


CUTSET = set(CUTS) | {s_ for s_, _ in SHOTS}


def render(f):
    a = render1(f)
    if (f + 1) in CUTSET or f == N - 1:
        return a
    b = render1(f + 0.5)
    import numpy as np
    A = np.ndarray((H, a.get_stride() // 4, 4), np.uint8, a.get_data())
    B = np.ndarray((H, b.get_stride() // 4, 4), np.uint8, b.get_data())
    A[...] = ((A.astype(np.uint16) * 3 + B.astype(np.uint16)) // 4).astype(np.uint8)
    a.mark_dirty()
    return a


if __name__ == '__main__':
    if sys.argv[1] == 'test':
        for f in map(int, sys.argv[2:]):
            render1(f).write_to_png(f'out/v{f:04d}.png')
    else:
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", "30", "-i", "-",
                              "-i", "out/picture_day_audio.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-profile:v", "high", "-level", "4.2",
                              "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-g", "30", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                              "-shortest", "-movflags", "+faststart", sys.argv[2]], stdin=subprocess.PIPE)
        for f in range(N):
            p.stdin.write(bytes(render(f).get_data()))
        p.stdin.close(); p.wait()
