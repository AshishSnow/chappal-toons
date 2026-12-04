"""'SANTA IS WATCHING...' Original, general-audience comedy short, 22s (cosy winter kid's bedroom, evening).
Shape (winner in the good slots: Can't wake up for school / SATURDAY 1942, We ONLY need milk 1790, Snow day): the kid
has ZERO effort for the boring thing -> one magic sentence and he's at 100% (3 escalating beats) -> twist: it works on
the parent too.
Hook:   messy kid's bedroom medium shot: the kid is a CLEANING TORNADO (toys flying into the toy box, swirl lines,
        sweat), Mom by the door, smug, finger up: "Santa is WATCHING..." + caption 'MOM'S SECRET WEAPON:'.
Beat 1: low-angle Dutch montage: #1 CLEAN YOUR ROOM (kid melted in the toys "...later." -> whisper -> *ZOOOM!* spotless)
        / #2 EAT YOUR BROCCOLI (arms crossed "EW." -> whisper -> *GULP!* empty plate) / #3 BEDTIME (jumping on the bed
        -> whisper -> *FWUMP!* under the covers, asleep "zzz", Dad bubble munching).
Insert: macro: MEANWHILE... Dad's dirty socks *plop* onto the spotless floor, cookie crumbs raining.
Wide:   Dad munching cookies by the bed, socks everywhere; the kid strolls up: "Dad... Santa's WATCHING." -> Dad freezes
        *gulp* -> *ZOOOM!* Dad tornado -> standing at attention, room sparkling "ALL CLEAN!!"
Close-up (the one face shot): Mom in the doorway "...wait." -> sparkle eyes "It works on DAD?!"
Twist:  Mom whips out a giant HONEY-DO LIST *FWOOOP!* rolls across the floor to Dad's feet. PLOT TWIST: IT WORKS ON DAD
        TOO. "Honey... SANTA'S watching." Dad sweating "...ALL of it?!" (shout)
End:    'ONE HOUR LATER:' two tornadoes (Dad + kid) cleaning, Mom sipping cocoa "Best. Christmas. EVER." -> hook loop."""
from eng3 import *
import doodle, sys, subprocess, random
import numpy as np, cv2
from doodle import INK, fl, ink, draw
from scenes6 import pop, sparkle, shake_at
from scenes32 import label, rect_r, face, rays
from scenes48 import label2
from scenes58 import sweat, twitch
import scenes134 as BR
import scenes13
from scenes13 import card as _card13
import life
from life import blink, spring, breathe

_F = [0.0]
BR._F = _F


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
KID = dict(doodle.BOY, hood=False, shades=False, shirt=hx('ff3b5c'), pants=hx('3d7bff'), shoes=hx('ffffff'))
DAD = dict(doodle.DAD, shirt=hx('ffc93c'), pants=hx('5a5f7a'), shoes=hx('7a4a2c'))
MOM = dict(doodle.MOM_G, shirt=hx('8a3cff'), pants=hx('2f4a8a'), shoes=hx('ff5fa8'))
N = 660
FLOOR, GND = BR.FLOOR, BR.GND
KK, KM, KD = 0.95, 1.08, 1.12
BOXX, BOXY = 1700, FLOOR - 190

CAPS = {'p1': [[("MOM'S SECRET ", OUT), ("WEAPON:", RED)]],
        'p2': [[("PLOT TWIST:", RED)], [("IT WORKS ON ", OUT), ("DAD TOO.", GOLD)]]}
scenes13.CAPS = CAPS
card = _card13


# ------------------------------------------------------------------ props
def block(ctx, x, y, s, col, a=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    rect_r(ctx, -34, -34, 68, 68, 8); fl(ctx, col, 4)
    rect_r(ctx, -20, -20, 40, 40, 6); setc(ctx, (1, 1, 1, 0.45)); ctx.fill()
    ctx.restore()


def sock(ctx, x, y, s, col, a=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    poly(ctx, [(-22, -60), (20, -60), (22, 10), (60, 18), (62, 46), (-24, 46)]); fl(ctx, col, 4)
    rect_r(ctx, -26, -66, 50, 18, 6); fl(ctx, WHITE, 3)
    for j in range(2):
        ctx.move_to(-20, -30 + 22 * j); ctx.line_to(20, -30 + 22 * j)
    setc(ctx, (1, 1, 1, 0.7)); ctx.set_line_width(5); ctx.stroke()
    ctx.restore()


def ball(ctx, x, y, s, a=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    ellipse(ctx, 0, 0, 40, 40); fl(ctx, GOLD, 4)
    ctx.move_to(-40, 0); ctx.curve_to(-10, -20, 10, 20, 40, 0); setc(ctx, RED); ctx.set_line_width(8); ctx.stroke()
    ctx.restore()


def book(ctx, x, y, s, col, a=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    rect_r(ctx, -50, -16, 100, 32, 6); fl(ctx, col, 4)
    rect_r(ctx, -42, -8, 84, 10, 3); setc(ctx, WHITE); ctx.fill()
    ctx.restore()


MESS = [('block', 870, FLOOR + 60, RED, 0.3), ('sock', 1010, FLOOR + 110, MINT, -0.5), ('ball', 1160, FLOOR + 50, None, 0),
        ('book', 760, FLOOR + 140, BLUE, 0.2), ('block', 1330, FLOOR + 130, BLUE, -0.2), ('car', 1480, FLOOR + 70, None, 0),
        ('sock', 640, FLOOR + 80, ORANGE, 0.8), ('block', 1230, FLOOR + 170, GOLD, 0.5), ('book', 960, FLOOR + 30, PINK, -0.3)]


def toy(ctx, kind, x, y, col, a, s=1.0, lf=0):
    if kind == 'block':
        block(ctx, x, y, s, col, a)
    elif kind == 'sock':
        sock(ctx, x, y, 0.8 * s, col, a)
    elif kind == 'ball':
        ball(ctx, x, y, s, a)
    elif kind == 'book':
        book(ctx, x, y, s, col, a)
    else:
        BR.car(ctx, x, y, 0.55 * s, 1, lf)


def mess(ctx, lf, t0=None, gap=5, fly=12, box=(BOXX, BOXY)):
    """toys on the floor; with t0 they launch one by one in an arc into the toy box"""
    for i, (kind, x, y, col, a) in enumerate(MESS):
        if t0 is None:
            toy(ctx, kind, x, y, col, a, 1.0, lf); continue
        u = (lf - t0 - gap * i) / fly
        if u <= 0:
            toy(ctx, kind, x, y, col, a, 1.0, lf)
        elif u < 1:
            xx = lerp(x, box[0], u); yy = lerp(y, box[1], u) - 420 * math.sin(math.pi * u)
            toy(ctx, kind, xx, yy, col, a + 9 * u, 1.0 - 0.25 * u, lf)


def messy_bed(ctx):
    # rumpled blanket sliding off the bed + pillow on the floor
    poly(ctx, [(290, FLOOR - 300), (520, FLOOR - 320), (720, FLOOR - 250), (760, FLOOR - 40), (640, FLOOR + 10), (560, FLOOR - 120), (300, FLOOR - 100)])
    fl(ctx, hx('8a7cff'), 5)
    for j in range(3):
        sparkle(ctx, 400 + j * 110, FLOOR - 200 + 30 * (j % 2), 14, YEL)
    ellipse(ctx, 760, FLOOR + 70, 80, 36, 0.2); fl(ctx, hx('fff1c4'), 4)


def xmas(ctx, lf):
    # stocking on the headboard + mini tree on the window sill side
    sw = 3 * math.sin(lf * 0.08)
    ctx.save(); ctx.translate(160, FLOOR - 400); ctx.rotate(math.radians(sw))
    poly(ctx, [(-24, 0), (24, 0), (26, 110), (70, 126), (66, 160), (-26, 160)]); fl(ctx, RED, 4)
    rect_r(ctx, -32, -12, 64, 30, 10); fl(ctx, WHITE, 4)
    ctx.restore()
    x, y = 1180, FLOOR - 26
    rect_r(ctx, x - 30, y - 60, 60, 60, 8); fl(ctx, ORANGE, 4)
    for j, (w, h) in enumerate(((90, 110), (70, 90), (48, 70))):
        yy = y - 60 - 70 * j
        poly(ctx, [(x - w, yy), (x, yy - h), (x + w, yy)]); fl(ctx, hx('2f9e6a'), 4)
    for j in range(5):
        on = 0.5 + 0.5 * math.sin(lf * 0.25 + j * 1.7)
        ellipse(ctx, x - 50 + 25 * j, y - 90 - 40 * (j % 3), 8, 8); setc(ctx, (RED, GOLD, BLUE, PINK, MINT)[j] + (0.5 + 0.5 * on,)); ctx.fill()
    sparkle(ctx, x, y - 280, 26 + 4 * math.sin(lf * 0.3), GOLD)


def room(ctx, lf, messy=True, t0=None, door_ang=0.85, bed_mess=True):
    BR.room(ctx, lf, door_ang, True, True)
    xmas(ctx, lf)
    if bed_mess:
        messy_bed(ctx)
    if messy:
        mess(ctx, lf, t0)


def blurred_room(ctx, cx, cy, z, lf, messy=False):
    tmp = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    t = cairo.Context(tmp); cam(t, cx, cy, z, 0, 0, lf); room(t, lf, messy, bed_mess=False)
    tmp.flush()
    a = np.ndarray((H, tmp.get_stride() // 4, 4), np.uint8, tmp.get_data())
    a[...] = cv2.GaussianBlur(a, (0, 0), 14); tmp.mark_dirty()
    ctx.set_source_surface(tmp, 0, 0); ctx.paint()


def broccoli_plate(ctx, x, y, s=1.0, n=3):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ellipse(ctx, 0, 0, 110, 34); fl(ctx, WHITE, 4)
    ellipse(ctx, 0, -4, 80, 22); setc(ctx, hx('e8eef5')); ctx.fill()
    for j in range(n):
        bx = -50 + 50 * j
        rect_r(ctx, bx - 8, -40, 16, 36, 6); fl(ctx, hx('9ad66a'), 3)
        for (ox, oy) in ((-16, -46), (0, -60), (16, -46)):
            ellipse(ctx, bx + ox, -6 + oy, 20, 20); fl(ctx, GREEN, 3)
    ctx.restore()


def mug(ctx, x, y, s, lf):
    rect_r(ctx, x - 26 * s, y - 32 * s, 52 * s, 60 * s, 10 * s); fl(ctx, RED, 4)
    rect_r(ctx, x - 20 * s, y - 28 * s, 40 * s, 10 * s, 4); setc(ctx, WHITE); ctx.fill()
    for j in range(2):
        ph = (lf * 0.04 + j * 0.5) % 1
        ctx.move_to(x - 8 + 16 * j, y - 40 * s - 60 * ph); ctx.curve_to(x - 20 + 16 * j, y - 60 * s - 60 * ph, x + 4 + 16 * j, y - 70 * s - 60 * ph, x - 8 + 16 * j, y - 90 * s - 60 * ph)
        setc(ctx, (1, 1, 1, 0.7 * (1 - ph))); ctx.set_line_width(5); ctx.stroke()


def crumbs(ctx, x, y, lf, n=8, spread=60):
    for j in range(n):
        rr = random.Random(j)
        ph = (lf * 0.06 + rr.uniform(0, 1)) % 1
        ellipse(ctx, x + rr.uniform(-spread, spread), y + 320 * ph, 6, 5); setc(ctx, hx('c98a52')); ctx.fill()


def honey_list(ctx, x0, y0, u, lf):
    """giant to-do list hanging from Mom's hand (x0, y0) and rolling out along the floor to the left"""
    if u <= 0:
        return
    fy = FLOOR + 150
    xe = lerp(x0, x0 - 1100, u)
    hw = 110
    if xe < x0 - hw:
        rect_r(ctx, xe, fy - 50, x0 - hw - xe + 10, 150, 8); fl(ctx, hx('fffaf0'), 5)
        ellipse(ctx, xe, fy + 25, 46, 78); fl(ctx, hx('f3e3c4'), 5)
    rect_r(ctx, x0 - hw, y0 - 30, 2 * hw, fy - y0 + 60, 8); fl(ctx, hx('fffaf0'), 5)
    text(ctx, "HONEY-DO", x0, y0 + 40, 40, RED, ow=0, shadow=False)
    text(ctx, "LIST", x0, y0 + 86, 40, RED, ow=0, shadow=False)
    items = ["1. GARAGE", "2. GUTTERS", "3. ATTIC", "4. LIGHTS", "5. CAR", "6. ROOF"]
    for j, s in enumerate(items[:3]):
        text(ctx, s, x0, y0 + 150 + 56 * j, 32, OUT, ow=0, shadow=False)
    for j, s in enumerate(items[3:]):
        xx = x0 - hw - 140 - 250 * j
        if xx > xe + 90:
            text(ctx, s, xx, fy + 40, 44, OUT, ow=0, shadow=False)


# ------------------------------------------------------------------ people
def stand(ctx, ch, x, k, p, f_=1, g=GND):
    p = dict(p); p['head'] = p.get('head', 0) + 1.5 * math.sin(_F[0] * 0.11 + x * 0.013)
    return draw(ctx, x, g - 186 * k, k, f_, ch, p)


def kid(ctx, lf, eye='normal', mouth='smile', p=None, x=1100, f_=-1, g=GND):
    br = breathe(lf, 3)
    q = dict(eye=blink(eye, lf, 2), mouth=mouth, torso=br['torso'], head=br['head'], lsh=14, lel=-10, rsh=14, rel=-10)
    q.update(p or {})
    return stand(ctx, KID, x, KK, P(**q), f_, g)


def dad(ctx, lf, eye='happy', mouth='smile', p=None, x=820, f_=1):
    br = breathe(lf, 1)
    q = dict(eye=blink(eye, lf, 1), mouth=mouth, torso=br['torso'], head=br['head'], lsh=14, lel=-10, rsh=14, rel=-10)
    q.update(p or {})
    return stand(ctx, DAD, x, KD, P(**q), f_)


def mom(ctx, lf, eye='smug', mouth='smile', p=None, x=820, f_=1):
    br = breathe(lf, 4)
    q = dict(eye=blink(eye, lf, 4), mouth=mouth, torso=br['torso'], head=br['head'] - 2, lsh=14, lel=-10, rsh=14, rel=-10)
    q.update(p or {})
    return stand(ctx, MOM, x, KM, P(**q), f_)


def finger_up(ctx, d, skin):
    x, y = d['front']
    rect_r(ctx, x - 7, y - 54, 14, 50, 7); fl(ctx, skin, 3)


def limp(ctx, ch, x, lf, k=KK, eye='closed', mouth='wavy', f_=-1, g=GND, flop=1.0, seed=2):
    br = breathe(lf, seed)
    S = k * 1.35
    q = dict(eye=blink(eye, lf, seed), mouth=mouth, torso=br['torso'] * 0.5, head=10 * flop + br['head'],
             rot=-84 * flop, lsh=lerp(14, 150, flop), lel=-10, rsh=lerp(14, 170, flop), rel=-6, lhip=6, rhip=-10, lkn=-4, rkn=0)
    return draw(ctx, x, g - 186 * k + 52 * S * flop, k, f_, ch, P(**q))


def tornado(ctx, ch, x, lf, k, eye='shock', mouth='grin', g=GND, f_=-1, sw=True):
    """the character spinning in a cleaning frenzy: jitter, flipping arms, swirl lines, dust puffs"""
    cy = g - 190 * k
    jx = 22 * math.sin(lf * 2.1)
    flip = -1 if (int(lf) // 3) % 2 else 1
    if sw:
        for j in range(3):
            a0 = lf * 0.55 + j * 2.1
            ctx.save(); ctx.translate(x, cy + 30 * j - 40); ctx.scale(1, 0.32)
            ctx.new_path(); ctx.arc(0, 0, 230 * k + 30 * j, a0, a0 + 2.2)
            ctx.restore()
            setc(ctx, (1, 1, 1, 0.85)); ctx.set_line_width(12); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    a = 40 * math.sin(lf * 1.7)
    q = dict(eye=eye, mouth=mouth, lsh=120 + a, lel=-40, rsh=150 - a, rel=-60, torso=8 * math.sin(lf * 1.3),
             head=6 * math.sin(lf * 1.9), lhip=20 * math.sin(lf * 2.4), rhip=-20 * math.sin(lf * 2.4), lkn=-20, rkn=-20)
    d = stand(ctx, ch, x + jx, k, P(**q), f_ * flip, g - 20 * abs(math.sin(lf * 1.2)))
    for j in range(5):
        aa = j * 1.26 + lf * 0.3
        r = 70 + 40 * ((lf * 0.07 + j * 0.2) % 1)
        ellipse(ctx, x + r * 1.6 * math.cos(aa), g - 10 + 16 * math.sin(aa), 40, 26); setc(ctx, (1, 1, 1, 0.75)); ctx.fill()
    if sw:
        ctx.save(); ctx.translate(x, cy + 120); ctx.scale(1, 0.32)
        ctx.new_path(); ctx.arc(0, 0, 260 * k, lf * 0.55 + 3.5, lf * 0.55 + 5.2); ctx.restore()
        setc(ctx, (1, 1, 1, 0.85)); ctx.set_line_width(12); ctx.stroke()
    return d


def whisper_marks(ctx, d, f_, lf):
    x, y = d['head'][0] + f_ * d['R'] * 1.2, d['head'][1] + d['R'] * 0.2
    for j in range(3):
        ph = (lf * 0.08 + j / 3) % 1
        ctx.new_path(); ctx.arc(x, y, 20 + 50 * ph, -0.5 if f_ > 0 else math.pi - 0.5, 0.5 if f_ > 0 else math.pi + 0.5)
        setc(ctx, (1, 1, 1, 1 - ph)); ctx.set_line_width(6); ctx.stroke()


# ------------------------------------------------------------------ shot 1: hook
HOOKCAM = (1180, 1330, 0.98)


def hook_scene(ctx, lf):
    room(ctx, lf, True, t0=-4)
    m = mom(ctx, lf, 'smug', 'smile', x=840, f_=1, p=dict(rsh=168, rel=-12, lsh=40, lel=-60, head=-4))
    finger_up(ctx, m, MOM['skin'])
    whisper_marks(ctx, m, 1, lf)
    k = tornado(ctx, KID, 1300, lf, KK, 'shock', 'grin')
    sweat(ctx, k['head'][0] - k['R'] * 1.1, k['head'][1] - k['R'] * 0.4, lf, 0.6)
    sweat(ctx, k['head'][0] + k['R'] * 1.0, k['head'][1] - k['R'] * 0.6, lf + 40, 0.5)


def s1(ctx, f, lf=None):
    lf = f if lf is None else lf
    z = HOOKCAM[2] + 0.05 * eio(pop(lf, 0, 70))
    cam_ = (HOOKCAM[0], HOOKCAM[1], z)
    ctx.save(); cam(ctx, *cam_, 0, shake_at(lf, [0], 6, 8), f)
    hook_scene(ctx, lf)
    ctx.restore()
    card(ctx, 'p1', f, -6 if lf == f else f - lf - 6)
    t = 1 if lf == f else pop(lf, 0, 3)
    label2(ctx, "\"Santa is", "WATCHING...\"", WHITE, t, 120, col2=GOLD, y=1400)
    return cam_


# ------------------------------------------------------------------ shot 2: montage (low angle, Dutch)
HIT = 22


def s2(ctx, f):
    c = f - 70   # 0..134
    sub = 0 if c < 45 else (1 if c < 90 else 2)
    lc = c - (0, 45, 90)[sub]
    rot = (5, -6, 5)[sub]
    cams = ((1040, 1420, 1.12), (1020, 1400, 1.12), (560, 1380, 1.1))
    cx, cy, z = cams[sub]
    cam_ = (cx, cy, z + 0.05 * lc / 45)
    ctx.save(); cam(ctx, *cam_, rot, shake_at(lc, [HIT], 7, 10), f, sy=H / 2 + 100)
    if sub == 0:
        # CLEAN YOUR ROOM: melted in the toys -> whisper -> tornado -> spotless
        room(ctx, c, True, t0=HIT if lc >= HIT else None, bed_mess=lc < HIT)
        m = mom(ctx, lc, 'smug' if lc >= 8 else 'glare', 'smile' if lc >= 8 else 'flat', x=760, f_=1,
                p=dict(torso=14 if lc >= 8 else 0, head=10 if lc >= 8 else 0, rsh=60, rel=-80))
        if 8 <= lc < HIT:
            whisper_marks(ctx, m, 1, lc)
        if lc < HIT:
            limp(ctx, KID, 1120, lc, eye='closed', mouth='flat')
        elif lc < HIT + 14:
            tornado(ctx, KID, 1150, lc, KK)
        else:
            k = kid(ctx, lc, 'happy', 'grin', x=1150, p=dict(rsh=150, rel=-100, head=-4))
            for j in range(3):
                sparkle(ctx, 1000 + 160 * j, 1180 + 60 * (j % 2), 22 + 6 * math.sin(lc + j), YEL)
    elif sub == 1:
        room(ctx, c, False, bed_mess=False)
        m = mom(ctx, lc, 'smug' if lc >= 8 else 'glare', 'smile' if lc >= 8 else 'flat', x=820, f_=1,
                p=dict(rsh=90, rel=-30, torso=14 if lc >= 8 else 0, head=10 if lc >= 8 else 0))
        if 8 <= lc < HIT:
            whisper_marks(ctx, m, 1, lc)
        px, py = m['front'][0] + 70, m['front'][1] - 10
        if lc < HIT:
            k = kid(ctx, lc, 'glare', 'frown', x=1180, f_=1, p=dict(lsh=40, lel=-140, rsh=40, rel=-140, head=6))   # arms crossed, turned away
            broccoli_plate(ctx, px, py, 0.9, 3)
        else:
            u = spring(lc, HIT, 5)
            k = kid(ctx, lc, 'happy', 'grin', x=lerp(1180, 1080, u), f_=-1, p=dict(rsh=120, rel=-60, lsh=60, lel=-40))
            broccoli_plate(ctx, px, py, 0.9, 0 if lc > HIT + 3 else 3)
            if lc < HIT + 10:
                for j in range(4):
                    sparkle(ctx, px + 40 * j - 60, py - 80 - 6 * (lc - HIT) * j, 14, GREEN)
            # puffed cheeks
            ellipse(ctx, k['head'][0] - k['R'] * 0.55, k['head'][1] + k['R'] * 0.35, k['R'] * 0.32, k['R'] * 0.26); fl(ctx, KID['skin'], 3)
    else:
        room(ctx, c, False, bed_mess=False)
        m = mom(ctx, lc, 'smug' if lc >= 8 else 'glare', 'smile' if lc >= 8 else 'flat', x=900, f_=-1,
                p=dict(torso=14 if lc >= 8 else 0, head=10 if lc >= 8 else 0, rsh=60, rel=-80))
        if 8 <= lc < HIT:
            whisper_marks(ctx, m, -1, lc)
        if lc < HIT:
            jump = abs(math.sin(lc * 0.35)) * 150
            kid(ctx, lc, 'happy', 'scream', x=470, f_=1, g=FLOOR - 250 - jump, p=dict(rsh=160, rel=-10, lsh=160, lel=-10, lkn=-30, rkn=-30))
        else:
            u = spring(lc, HIT, 4)
            # under the covers, already asleep
            face(ctx, KID, P(eye='closed', mouth='smile'), 360, FLOOR - 330, 62, 0, 1)
            rect_r(ctx, 300, FLOOR - 300 - 40 * (1 - u), 420, 200, 34); fl(ctx, hx('8a7cff'), 5)
            for j in range(3):
                sparkle(ctx, 380 + j * 110, FLOOR - 210, 14, YEL)
            for j in range(3):
                ph = ((lc - HIT) * 0.05 + j / 3) % 1
                text(ctx, "z", 430 + 60 * ph + 20 * j, FLOOR - 420 - 160 * ph, 40 + 20 * j, BLUE, ow=6, shadow=False)
    ctx.restore()
    if sub == 2:
        life.react_bubble(ctx, DAD, P(eye='happy', mouth='o' if (lc // 5) % 2 else 'grin', head=4), lc, 4, x=860, y=660, r=105, ring=GOLD)
        if lc >= 4:
            BR.cookie(ctx, 900, 720, 0.8, True)
    titles = ("#1: CLEAN YOUR ROOM", "#2: BROCCOLI", "#3: BEDTIME")
    label(ctx, titles[sub], 540, 380, (84, 72, 84)[sub], WHITE, (0.03, -0.03, 0.03)[sub], pop(lc, 0, 4))
    if lc < 8:
        label(ctx, ("\"...later.\"", "\"EW. NO.\"", "\"NOT TIRED!!\"")[sub], 540, 1440, 130, WHITE, 0.03, pop(lc, 1, 4))
    elif lc < HIT:
        label2(ctx, "*whisper*", "\"Santa's watching...\"", GOLD, pop(lc, 8, 11), 92, col2=WHITE, y=1400)
    else:
        label(ctx, ("*ZOOOM!*", "*GULP!*", "*FWUMP!*")[sub], 540, 1440, 160, (CYAN, GREEN, PINK)[sub], -0.03, pop(lc, HIT, HIT + 3))
    return cam_


# ------------------------------------------------------------------ shot 3: macro insert - Dad's socks + crumbs
def s3(ctx, f):
    c = f - 205   # 0..44
    blurred_room(ctx, 900, 1500, 1.9, c)
    ctx.save(); cam(ctx, 540, 1100, 1.0 + 0.05 * c / 45, -3, shake_at(c, [10, 22], 5, 6), f)
    # spotless floor plank close-up
    ctx.rectangle(-200, 1250, 1500, 900); setc(ctx, hx('d9a46a')); ctx.fill()
    for k in range(-4, 12):
        ctx.move_to(k * 220, 1250); ctx.line_to(k * 220 - 300, 2150)
    setc(ctx, hx('c78f58')); ctx.set_line_width(8); ctx.stroke()
    ctx.move_to(-200, 1250); ctx.line_to(1500, 1250); ink(ctx, 6); ctx.stroke()
    sparkle(ctx, 300, 1400, 30, WHITE); sparkle(ctx, 800, 1600, 24, WHITE)
    # sock 1, sock 2 drop in
    for (t0, x, a, col) in ((4, 380, -0.4, hx('9fb3c8')), (16, 720, 0.5, hx('b7c49a'))):
        if c >= t0:
            u = clamp((c - t0) / 6)
            sock(ctx, x, lerp(400, 1400, u), 3.4, col, a * u)
            if c >= t0 + 6:
                for j in range(3):   # stink lines
                    ph = ((c - t0) * 0.05 + j / 3) % 1
                    ctx.move_to(x - 60 + 60 * j, 1180 - 200 * ph); ctx.curve_to(x - 90 + 60 * j, 1120 - 200 * ph, x - 30 + 60 * j, 1080 - 200 * ph, x - 60 + 60 * j, 1020 - 200 * ph)
                    setc(ctx, hx('9ad66a') + (0.8 * (1 - ph),)); ctx.set_line_width(8); ctx.stroke()
    # crumbs raining
    if c >= 24:
        for j in range(16):
            rr = random.Random(j)
            ph = clamp((c - 24 - rr.uniform(0, 10)) / 8)
            ellipse(ctx, 300 + rr.uniform(0, 500), lerp(500, 1300 + rr.uniform(0, 300), ph), 12, 10); fl(ctx, hx('c98a52'), 2)
    ctx.restore()
    label(ctx, "MEANWHILE, DAD:", 540, 380, 90, GOLD, -0.02, pop(c, 0, 4))
    if c < 24:
        label(ctx, "*plop.* *plop.*", 540, 1440, 130, WHITE, 0.03, pop(c, 4, 7))
    else:
        label(ctx, "*crunch crunch*", 540, 1440, 120, ORANGE, -0.03, pop(c, 24, 27))
    return (540, 1100, 1.0)


# ------------------------------------------------------------------ shot 4: wide - the kid tries it on Dad
WH4, FRZ, ZM4, DONE4 = 26, 50, 60, 76


def dad_mess(ctx, lf, gone=False):
    if gone:
        return
    sock(ctx, 640, FLOOR + 110, 0.9, hx('9fb3c8'), -0.4)
    sock(ctx, 980, FLOOR + 150, 0.9, hx('b7c49a'), 0.5)
    for j in range(10):
        rr = random.Random(40 + j)
        ellipse(ctx, 700 + rr.uniform(0, 300), FLOOR + 60 + rr.uniform(0, 100), 7, 6); setc(ctx, hx('c98a52')); ctx.fill()


def s4(ctx, f):
    c = f - 250   # 0..89
    cam_ = (1020, 1340, 0.9 + 0.04 * eio(c / 90))
    ctx.save(); cam(ctx, *cam_, 0, shake_at(c, [FRZ, ZM4], 8, 10), f)
    room(ctx, c, False, bed_mess=c < ZM4)
    dad_mess(ctx, c, c >= ZM4 + 6)
    walk = eio(c / WH4)
    if c < FRZ:
        d = dad(ctx, c, 'happy', 'o' if (c // 6) % 2 else 'grin', x=820, f_=1, p=dict(rsh=110, rel=-120, lsh=14, lel=-10, head=-4))
        BR.cookie(ctx, d['front'][0], d['front'][1] - 30, 0.9, True)
        crumbs(ctx, d['front'][0], d['front'][1], c, 6, 30)
    elif c < ZM4:
        d = dad(ctx, c, 'shock', 'flat', x=820, f_=1, p=dict(rsh=110, rel=-120, lsh=60, lel=-40, head=-8 * spring(c, FRZ, 5)))
        BR.cookie(ctx, d['front'][0], d['front'][1] - 30, 0.9, True)
        sweat(ctx, d['head'][0] - d['R'] * 1.1, d['head'][1] - d['R'] * 0.3, c, 0.7)
        sweat(ctx, d['head'][0] + d['R'] * 1.0, d['head'][1] - d['R'] * 0.6, c + 30, 0.6)
    elif c < DONE4:
        tornado(ctx, DAD, 850, c, KD, 'shock', 'grin', f_=1)
    else:
        sa = spring(c, DONE4, 6)
        d = dad(ctx, c, 'happy', 'grin', x=850, f_=1, p=dict(rsh=lerp(14, 165, sa), rel=-120, lsh=14, lel=-10, head=-4))
        for j in range(4):
            sparkle(ctx, 640 + 220 * j, 1250 + 80 * (j % 2), 22 + 8 * math.sin(c * 0.4 + j), YEL)
    kx = lerp(1450, 1120, walk)
    k = kid(ctx, c, 'smug' if c >= WH4 else 'normal', 'smile' if c < ZM4 else 'flat', x=kx, f_=-1,
            p=dict(torso=10 if WH4 <= c < FRZ else 0, head=8 if WH4 <= c < FRZ else 0, rsh=50, rel=-90))
    if WH4 <= c < FRZ:
        whisper_marks(ctx, k, -1, c)
    ctx.restore()
    if c < WH4:
        label(ctx, "*munch munch*", 540, 1440, 130, ORANGE, 0.03, pop(c, 3, 6))
    elif c < FRZ:
        label2(ctx, "\"Dad...", "Santa's WATCHING.\"", WHITE, pop(c, WH4, WH4 + 3), 104, col2=GOLD, y=1400)
    elif c < ZM4:
        label(ctx, "*gulp.*", 540, 1440, 150, CYAN, -0.03, pop(c, FRZ, FRZ + 3))
    elif c < DONE4:
        label(ctx, "*ZOOOM!*", 540, 1440, 160, CYAN, 0.03, pop(c, ZM4, ZM4 + 3))
    else:
        label(ctx, "\"ALL CLEAN!!\"", 540, 1440, 150, GOLD, -0.03, pop(c, DONE4, DONE4 + 3))
    return cam_


# ------------------------------------------------------------------ shot 5: close-up Mom
TURN5 = 22


def s5(ctx, f):
    c = f - 340   # 0..54
    blurred_room(ctx, 1400, 1150, 1.7, c)
    sh = spring(c, TURN5, 6)
    ctx.save(); cam(ctx, 540, 900, 1.06 + 0.06 * c / 55, 0, shake_at(c, [TURN5], 6, 8), f)
    p = P(eye=blink('shock', c, 5) if c < TURN5 else 'happy', mouth='flat' if c < TURN5 else 'grin', head=-5 * sh)
    face(ctx, MOM, p, 540, 900 - 20 * sh, 200 + 8 * sh, 0, -1)
    if c >= TURN5:
        for j, (x, y) in enumerate(((330, 700), (760, 690), (300, 1050), (790, 1040))):
            sparkle(ctx, x, y, 34 + 10 * math.sin(c * 0.5 + j), GOLD)
    ctx.restore()
    if c < TURN5:
        label(ctx, "\"...wait.\"", 540, 1440, 140, WHITE, -0.03, pop(c, 3, 6))
    else:
        label2(ctx, "\"It works", "on DAD?!\"", WHITE, pop(c, TURN5, TURN5 + 3), 130, col2=GOLD, y=1400)
    return (540, 900, 1.0)


# ------------------------------------------------------------------ shot 6: twist - the honey-do list
UNR, SAY6, ALL6 = 10, 40, 74


def s6(ctx, f):
    c = f - 395   # 0..109
    cam_ = (1060, 1330, 0.86 + 0.05 * eio(c / 110))
    ctx.save(); cam(ctx, *cam_, 0, shake_at(c, [UNR, ALL6], 8, 10), f)
    room(ctx, c, False, bed_mess=False)
    k = kid(ctx, c, 'normal', 'flat', x=1040, f_=-1, p=dict(rsh=14, rel=-10))
    d = dad(ctx, c, 'happy' if c < UNR + 6 else 'shock', 'grin' if c < UNR + 6 else ('shout' if c >= ALL6 else 'flat'), x=700, f_=1,
            p=dict(rsh=165, rel=-120) if c < UNR + 6 else (dict(rsh=150, rel=-30, lsh=150, lel=-30) if c >= ALL6 else dict(rsh=60, rel=-40)))
    if c >= UNR + 6:
        sweat(ctx, d['head'][0] - d['R'] * 1.1, d['head'][1] - d['R'] * 0.3, c, 0.8)
        sweat(ctx, d['head'][0] + d['R'] * 1.0, d['head'][1] - d['R'] * 0.6, c + 30, 0.7)
    m = mom(ctx, c, 'smug', 'grin', x=1330, f_=-1, p=dict(rsh=120, rel=-40, lsh=40, lel=-40))
    u = clamp((c - UNR) / 12) if c >= UNR else 0
    honey_list(ctx, m['front'][0] - 10, m['front'][1] - 10, eio(u), c)
    if SAY6 <= c < ALL6:
        whisper_marks(ctx, m, -1, c)
    ctx.restore()
    if c >= UNR + 4:
        card(ctx, 'p2', c, UNR + 4)
    if c < UNR:
        label(ctx, "\"Oh, HONEY...\"", 540, 1440, 130, PINK, 0.03, pop(c, 2, 5))
    elif c < SAY6:
        label(ctx, "*FWOOOP!*", 540, 1440, 160, GOLD, -0.03, pop(c, UNR, UNR + 3))
    elif c < ALL6:
        label2(ctx, "\"Santa's", "WATCHING...\"", WHITE, pop(c, SAY6, SAY6 + 3), 120, col2=GOLD, y=1400)
    else:
        label(ctx, "\"...ALL of it?!\"", 540, 1440, 140, RED, 0.03, pop(c, ALL6, ALL6 + 3))
    return cam_


# ------------------------------------------------------------------ shot 7: one hour later
SIP = 46


def s7(ctx, f):
    c = f - 505   # 0..104
    cam_ = (1000, 1350, 0.9 + 0.06 * eio(c / 105))
    ctx.save(); cam(ctx, *cam_, -2, 0, f)
    room(ctx, c, False, bed_mess=False)
    tornado(ctx, DAD, 700, c, KD, 'shock', 'grin', f_=1)
    tornado(ctx, KID, 1030, c + 7, KK, 'shock', 'grin')
    m = mom(ctx, c, 'happy', 'o' if SIP <= c < SIP + 14 else 'smile', x=1320, f_=-1,
            p=dict(rsh=lerp(60, 120, spring(c, SIP, 5)) if c < SIP + 14 else 60, rel=-140, head=-4))
    mug(ctx, m['front'][0] - 10, m['front'][1] - 20, 1.0, c)
    ctx.restore()
    label(ctx, "ONE HOUR LATER:", 540, 380, 90, GOLD, -0.02, pop(c, 0, 5))
    if c < SIP:
        label(ctx, "*swish swish swish*", 540, 1440, 110, CYAN, 0.03, pop(c, 4, 7))
    elif c < SIP + 14:
        label(ctx, "*sluuurp*", 540, 1440, 130, PINK, -0.02, pop(c, SIP, SIP + 3))
    else:
        label2(ctx, "\"Best. Christmas.", "EVER.\"", WHITE, pop(c, SIP + 14, SIP + 17), 112, col2=GOLD, y=1400)
    return cam_


def s_loop(ctx, f):
    return s1(ctx, f, f - 610 + 2)


SHOTS = [(0, s1), (70, s2), (205, s3), (250, s4), (340, s5), (395, s6), (505, s7), (610, s_loop)]
CUTS = [70, 115, 160, 205, 250, 340, 395, 505, 610]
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
        life.fg_layer(s, BR.fg_props, cam_[0], cam_[1], cam_[2], par=1.25, blur=26, oy=0)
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
                              "-i", "out/santa_watching_audio.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-profile:v", "high", "-level", "4.2",
                              "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-g", "30", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                              "-shortest", "-movflags", "+faststart", sys.argv[2]], stdin=subprocess.PIPE)
        for f in range(N):
            p.stdin.write(bytes(render1(f).get_data()))
        p.stdin.close(); p.wait()
