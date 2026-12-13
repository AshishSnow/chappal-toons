"""'CLOSE THE DOOR!' (door_open). Original, general-audience comedy short, 24 s, HYBRID look
(sketch characters with DAD / SON / MOM on their shirts in the vibrant 3D hallway from set3d + hybrid3d),
slower pacing, original background score (music.py).
Shape (10:00 UTC slot winners, 14 days: Christmas 5 AM / Dad was up first 1237, snow day / Dad too 1230,
tree at 2 AM / same plan 1220 -> 'kid does X 3x, escalating -> twist: the parent does the exact same thing'):
the kid keeps leaving the front door open, Dad the heat-cop gets snowier every time -> twist: the doorbell
rings, Dad chats with the neighbor in the wide-open door for TEN MINUTES -> loop.
Hook:   medium: Dad with snow on his head pointing at the wide-open door, shouting, kid in the doorway
        '"CLOSE THE DOOR!!"' + caption 'DAD vs THE OPEN DOOR:'
Beat 1: wide: #1 THE DRAFT: kid opens the door and runs out, leaves it open -> *WHOOOSH!* snow blows in on Dad
        -> '"CLOSE... THE DOOR!!"' -> kid pops back *SLAM!* '"Sorry!"'
Beat 2: low-angle Dutch: #2 THE DRIFT: open again, a snow drift piles up to Dad's knees *FWUMP!*
        -> '"WE'RE NOT HEATING THE WHOLE STREET!"' -> kid peeks in '"...oops."'
Insert: macro: #3 THE THERMOSTAT: needle 72 -> 45, frost creeps over it, icicles grow *crrrk...* (Dad bubble)
Close-up: frozen Dad, icicles on his nose: '*chatter chatter*' -> '"CLOSE. THE. DOOR!!"' (kid bubble sheepish)
Twist:  medium: *DING-DONG!* Dad opens the door wide '"Oh HEY, neighbor!!"' -> 'TEN MINUTES LATER...' both snowmen,
        drift in the hall, Mom + kid wrapped in blankets -> kid '"DAD!! THE DOOR!!"'
        PLOT TWIST: DAD LEFT IT OPEN. -> hook loop."""
from eng3 import *
import sys, subprocess, random
import numpy as np, cv2
import doodle
from doodle import INK, fl
from scenes6 import pop, sparkle, shake_at
from scenes32 import label, rect_r, face
from scenes48 import label2
from scenes58 import sweat, twitch
import scenes167 as DB
import scenes168 as WH
import scenes164 as TA
import scenes13
from scenes13 import card as _card13
import life, soft3d, sketch, set3d
import hybrid3d as HY
HY.SAT = 1.0
from life import blink, spring
from set3d import mix

_F = DB._F
eio = DB.eio
hybrid = DB.hybrid
shadows = DB.shadows

RED = hx('ff3b5c'); PINK = hx('ff5fa8'); ORANGE = hx('ff8a1f'); PURPLE = hx('8a3cff'); GREEN = hx('22b45a')
GOLD = hx('ffc93c'); WHITE = (1, 1, 1); CYAN = hx('7fe3ff'); ICE = hx('bfeaff'); SNOW = hx('fbfdff')
KIDC = DB.KIDC
MOM = DB.MOM
DADC = DB.DADC
NEIGH = dict(doodle.NEIGHBOR, shirt=hx('2f8bff'), pants=hx('4a3a2a'), sleeve=1.0, tag='NEIGHBOR')
N = 720
GND = DB.GND
FLOOR = set3d.FLOOR
DADX, KIDDOOR = 1230, 1680
DOOR_X0, DOOR_X1 = 1560, 1812       # the open doorway
BELL = DB.BELL

CAPS = {'p1': [[("DAD vs THE", OUT)], [("OPEN DOOR:", GOLD)]],
        'p2': [[("PLOT TWIST:", RED)], [("DAD LEFT", OUT)], [("IT OPEN.", ORANGE)]]}
scenes13.CAPS = CAPS
card = _card13


# ------------------------------------------------------------------ people
def dad(ctx, lf, eye='normal', mouth='flat', p=None, x=DADX, f_=1):
    return DB.person(ctx, DADC, DB.KD, x, lf, 7, eye, mouth, p, f_)


def kid(ctx, lf, eye='normal', mouth='smile', p=None, x=KIDDOOR, f_=1, hat=True):
    b = DB.person(ctx, KIDC, DB.KK, x, lf, 2, eye, mouth, p, f_)
    if hat:
        WH.hat_on(ctx, b)
    return b


def mom(ctx, lf, eye='normal', mouth='flat', p=None, x=1000, f_=1):
    return DB.person(ctx, MOM, DB.KM, x, lf, 4, eye, mouth, p, f_)


def neighbor(ctx, lf, eye='happy', mouth='grin', p=None, x=1700):
    return DB.person(ctx, NEIGH, 0.98, x, lf, 9, eye, mouth, p, 1, g=FLOOR + 22)


POINT = dict(rsh=100, rel=-4, lsh=20, lel=-30, torso=6, head=-4)
SHIVER = dict(lsh=40, lel=-130, rsh=40, rel=-130, head=8)          # arms hugging himself


# ------------------------------------------------------------------ snow + cold
def snowcap(ctx, b, amt, seed=0):
    """snow piled on a character's head + shoulders, amt 0..1"""
    if amt <= 0:
        return
    hx_, hy = b['head']; R = b['R']
    with HY.prop3d():
        rnd = random.Random(seed)
        # a cluster of snow lumps sitting on the hair, biggest in the middle
        for j in range(9):
            u = (j / 8) * 2 - 1
            r = R * (0.2 + 0.2 * (1 - abs(u))) * (0.45 + 0.55 * amt) * rnd.uniform(0.85, 1.15)
            x = hx_ + u * R * 0.78
            y = hy - R * (0.78 + 0.22 * (1 - u * u)) - r * 0.35 * amt
            ellipse(ctx, x, y, r * 1.15, r * 0.85); fl(ctx, SNOW, 2.5)
        if amt > 0.5:
            for j in range(3):
                ellipse(ctx, hx_ + (j - 1) * R * 0.38, hy - R * (1.05 + 0.25 * amt), R * 0.2 * amt, R * 0.16 * amt); fl(ctx, SNOW, 2.5)
        for j in range(7):   # loose flakes stuck in the hair
            a = rnd.uniform(-2.6, -0.5)
            ellipse(ctx, hx_ + R * 0.92 * math.cos(a), hy + R * 0.92 * math.sin(a) + R * 0.12, 6, 6); setc(ctx, SNOW); ctx.fill()


def nose_icicles(ctx, x, y, s, amt):
    if amt <= 0:
        return
    with HY.prop3d():
        for dx, ln in ((-0.5, 1.0), (0.1, 1.4), (0.6, 0.8)):
            ctx.new_path(); ctx.move_to(x + dx * 18 * s - 8 * s, y); ctx.line_to(x + dx * 18 * s + 8 * s, y)
            ctx.line_to(x + dx * 18 * s, y + 46 * s * ln * amt); ctx.close_path(); fl(ctx, ICE, 2.5)


def gust(ctx, lf, amt, seed=3, x0=DOOR_X1, reach=1250, y0=880, y1=1600):
    """snow blowing in through the doorway toward the left"""
    if amt <= 0:
        return
    rnd = random.Random(seed)
    for k in range(80):
        sp = rnd.uniform(18, 34); off = rnd.uniform(0, reach)
        d = (lf * sp + off) % reach
        x = x0 - d
        y = rnd.uniform(y0, y1) + 50 * math.sin(lf * 0.18 + k) + d * rnd.uniform(-0.12, 0.12)
        r = rnd.uniform(4, 9)
        a = amt * min(1, d / 80) * (1 - d / reach) ** 0.4
        ctx.new_path(); ctx.move_to(x, y); ctx.line_to(x + sp * 1.6, y - 2)
        ctx.set_source_rgba(1, 1, 1, 0.45 * a); ctx.set_line_width(r * 0.9); ctx.stroke()
        ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.95 * a); ctx.fill()


def drift(ctx, h, x0=1880, x1=820, lf=0):
    """snow drift on the floor spreading in from the door, h = height in px"""
    if h <= 1:
        return
    yb = GND + 40
    with HY.prop3d():
        ctx.new_path(); ctx.move_to(x0, yb)
        ctx.line_to(x0, yb - h * 1.05)
        n_ = 7
        for j in range(n_):
            u = (j + 1) / n_
            x = x0 + (x1 - x0) * u
            hh = h * (1 - u ** 1.6) + 6
            ctx.curve_to(x + (x0 - x1) / n_ * 0.6, yb - hh - h * 0.18, x + (x0 - x1) / n_ * 0.3, yb - hh - h * 0.12, x, yb - hh)
        ctx.line_to(x1 - 40, yb); ctx.close_path()
        g = cairo.LinearGradient(0, yb - h, 0, yb)
        g.add_color_stop_rgb(0, 1, 1, 1); g.add_color_stop_rgb(1, 0.78, 0.88, 1.0)
        ctx.set_source(g); ctx.fill_preserve()
        ctx.set_source_rgba(0.45, 0.6, 0.85, 0.6); ctx.set_line_width(4); ctx.stroke()


def cold_tint(s, a):
    if a <= 0:
        return
    ctx = cairo.Context(s); ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0.55, 0.8, 1.0, a); ctx.fill()


def chatter_lines(ctx, x, y, lf, s=1.0):
    for e in (-1, 1):
        for j in range(2):
            xx = x + e * (60 + 26 * j) * s + 4 * math.sin(lf * 2.3 + j)
            ctx.move_to(xx, y - 18 * s); ctx.line_to(xx + e * 14 * s, y); ctx.line_to(xx, y + 18 * s)
    setc(ctx, INK); ctx.set_line_width(4 * s); ctx.stroke()


def hall_(lf, door, snow=0.0):
    def fn(ctx):
        set3d.hall(ctx, lf, door)
    return fn


def blanket(ctx, b, col=hx('ff5fa8'), col2=hx('ffd0e6')):
    """wrapped in a striped blanket: from the shoulders to the shins, head pokes out"""
    hx_, hy = b['head']; R = b['R']
    top = hy + R * 0.75; bot = GND - 30
    w = R * 1.35
    with HY.prop3d():
        ctx.new_path(); ctx.move_to(hx_ - w * 0.7, top)
        ctx.curve_to(hx_ - w * 1.15, top + (bot - top) * 0.3, hx_ - w * 1.1, bot - 30, hx_ - w * 0.95, bot)
        ctx.line_to(hx_ + w * 0.95, bot)
        ctx.curve_to(hx_ + w * 1.1, bot - 30, hx_ + w * 1.15, top + (bot - top) * 0.3, hx_ + w * 0.7, top)
        ctx.curve_to(hx_ + w * 0.3, top - R * 0.25, hx_ - w * 0.3, top - R * 0.25, hx_ - w * 0.7, top)
        ctx.close_path()
        ctx.save(); ctx.clip_preserve(); fl(ctx, col, 4)
        for j in range(5):
            yy = top + (bot - top) * (0.18 + 0.18 * j)
            ctx.rectangle(hx_ - w * 1.3, yy, w * 2.6, R * 0.14); ctx.set_source_rgba(*col2, 0.9); ctx.fill()
        ctx.restore()
        ctx.move_to(hx_ + w * 0.1, top + 10); ctx.curve_to(hx_ + w * 0.05, top + (bot - top) * 0.4, hx_ + w * 0.2, bot - 60, hx_ + w * 0.15, bot)
        ctx.set_source_rgba(0.4, 0.05, 0.2, 0.4); ctx.set_line_width(4); ctx.stroke()


# ------------------------------------------------------------------ shot 1: hook (also the loop)
HOOKCAM = (1430, 1330, 1.15)


def s1(f, lf=None):
    lf = f if lf is None else lf

    def chars(ctx):
        drift(ctx, 40)
        shadows(ctx, [(DADX, 150), (KIDDOOR, 90)])
        d = dad(ctx, lf, 'glare', 'shout', dict(POINT, rsh=lerp(70, 100, spring(lf, 0, 10)), head=-4 + 3 * math.sin(lf * 0.6)),
                x=DADX + 3 * math.sin(lf * 1.9))
        snowcap(ctx, d, 0.6)
        twitch(ctx, d['head'][0] - d['R'] * 1.2, d['head'][1] - d['R'] * 1.1, lf, 1.0)
        k = kid(ctx, lf, blink('shock', lf, 2), 'open', dict(rsh=80, rel=-30, lsh=10, head=6))
        gust(ctx, lf, 1.0)

    def txt(ctx):
        card(ctx, 'p1', f, -6 if lf == f else f - lf - 6)
        t = 1 if lf == f else pop(lf, 0, 5)
        label2(ctx, "\"CLOSE", "THE DOOR!!\"", WHITE, t, 130, col2=GOLD, y=1420)
    z = HOOKCAM[2] + 0.03 * eio(lf / 90)
    s = hybrid(f, (HOOKCAM[0], HOOKCAM[1], z), hall_(lf, 1.0), chars, lambda c: None, shake=shake_at(lf, [0], 6, 6))
    cold_tint(s, 0.10)
    txt(cairo.Context(s))
    return s


# ------------------------------------------------------------------ shot 2: wide - #1 the draft
OPEN2, OUT2, GUST2, YELL2, BACK2, SLAM2, SORRY2 = 10, 22, 40, 76, 106, 114, 118


def s2(f):
    c = f - 90   # 0..149
    door = DB.door_open(c, OPEN2) * (1 - (spring(c, SLAM2, 6) if c >= SLAM2 else 0))
    g_amt = clamp((c - GUST2) / 8) * (1 - clamp((c - SLAM2) / 6))

    def chars(ctx):
        dx = DADX - 120
        shadows(ctx, [(dx, 150)])
        cold = c >= GUST2
        if c < GUST2:
            d = dad(ctx, c, 'happy', 'smile', dict(rsh=60, rel=-120), x=dx)
            TA.mug(ctx, d['front'][0] + 12, d['front'][1] - 10, 0.9, c)
        elif c < YELL2:
            d = dad(ctx, c, 'shock', 'wavy', dict(SHIVER, head=8 + 3 * math.sin(c * 2.2)), x=dx + 3 * math.sin(c * 2.5))
        else:
            d = dad(ctx, c, 'glare', 'shout', dict(POINT, head=-4 + 3 * math.sin(c * 0.7)), x=dx + 3 * math.sin(c * 1.9))
        snowcap(ctx, d, 0.0 if c < GUST2 else 0.45 * clamp((c - GUST2) / 30))
        if cold and c < YELL2:
            chatter_lines(ctx, d['head'][0], d['head'][1] + d['R'] * 0.3, c, 1.2)
        # kid: walks to the door, out, then pops back
        if c < OUT2 + 14:
            run = clamp((c - OUT2) / 14) if c >= OUT2 else 0
            kx = lerp(1450, 1650, clamp(c / OUT2)) + 220 * run
            if run < 1:
                kid(ctx, c, 'happy', 'grin', DB.run_pose(c) if c < OUT2 or run > 0 else dict(rsh=95, rel=-10), x=kx)
        elif c >= BACK2:
            kid(ctx, c, 'shock' if c < SORRY2 else 'closed', 'open' if c < SORRY2 else 'grin',
                dict(rsh=90, rel=-20, lsh=-30, lel=-40, head=8), x=lerp(1780, 1640, spring(c, BACK2, 9)))
        gust(ctx, c, g_amt)

    def txt(ctx):
        label(ctx, "#1: THE DRAFT", 540, 330, 96, WHITE, 0.02, pop(c, 0, 6))
        if GUST2 <= c < YELL2:
            label(ctx, "*WHOOOSH!*", 540, 1430, 140, CYAN, -0.03, pop(c, GUST2, GUST2 + 5))
        elif YELL2 <= c < SLAM2:
            label2(ctx, "\"CLOSE...", "THE DOOR!!\"", WHITE, pop(c, YELL2, YELL2 + 5), 120, col2=GOLD, y=1420)
        elif SLAM2 <= c < SORRY2 + 4:
            label(ctx, "*SLAM!*", 540, 1430, 150, ORANGE, 0.03, pop(c, SLAM2, SLAM2 + 4))
        elif c >= SORRY2 + 4:
            label(ctx, "\"Sorry!\"", 540, 1430, 130, PINK, -0.02, pop(c, SORRY2 + 4, SORRY2 + 9))
    s = hybrid(f, (1380, 1340, 1.06 + 0.04 * eio(c / 150)), hall_(c, door), chars, lambda c_: None,
               shake=shake_at(c, [GUST2, SLAM2], 5, 7))
    cold_tint(s, 0.12 * g_amt)
    txt(cairo.Context(s))
    return s


# ------------------------------------------------------------------ shot 3: low-angle Dutch - #2 the drift
PILE3, YELL3, PEEK3, OOPS3 = 10, 58, 98, 104


def s3(f):
    c = f - 240   # 0..134
    h = 40 + 170 * spring(c, PILE3, 12) if c >= PILE3 else 40

    def chars(ctx):
        shadows(ctx, [(DADX, 150)])
        if c < YELL3:
            d = dad(ctx, c, 'shock' if c < PILE3 + 14 else 'glare', 'wavy', dict(SHIVER, head=8 + 3 * math.sin(c * 2.2)), x=DADX + 3 * math.sin(c * 2.5))
            chatter_lines(ctx, d['head'][0], d['head'][1] + d['R'] * 0.3, c, 1.2)
        else:
            d = dad(ctx, c, 'glare', 'shout', dict(lsh=-150, lel=-20, rsh=160, rel=20, torso=-4, head=-6 + 3 * math.sin(c * 0.8)),
                    x=DADX + 3 * math.sin(c * 1.9))
        snowcap(ctx, d, 0.7)
        drift(ctx, h)
        if c >= PEEK3:   # kid peeks in from the doorway edge
            u = spring(c, PEEK3, 9)
            kid(ctx, c, 'normal', 'frown', dict(head=-14, torso=-10, rsh=60, rel=-40), x=lerp(1900, 1700, u))
        gust(ctx, c, 0.9, seed=5)

    def txt(ctx):
        label(ctx, "#2: THE DRIFT", 540, 330, 96, WHITE, -0.02, pop(c, 0, 6))
        if PILE3 <= c < YELL3:
            label(ctx, "*FWUMP!*", 540, 1430, 150, CYAN, 0.03, pop(c, PILE3, PILE3 + 4))
        elif YELL3 <= c < OOPS3:
            label2(ctx, "\"WE'RE NOT HEATING", "THE WHOLE STREET!\"", WHITE, pop(c, YELL3, YELL3 + 5), 105, col2=GOLD, y=1420)
        elif c >= OOPS3:
            label(ctx, "\"...oops.\"", 540, 1430, 130, PINK, -0.02, pop(c, OOPS3, OOPS3 + 5))
    s = hybrid(f, (1380, 1320, 1.1 + 0.04 * c / 135), hall_(c, 1.0), chars, lambda c_: None,
               rot=-4, sy=H / 2 + 60, shake=shake_at(c, [PILE3], 6, 8))
    cold_tint(s, 0.14)
    txt(cairo.Context(s))
    return s


# ------------------------------------------------------------------ shot 4: macro insert - the thermostat
DROP4, ICE4 = 8, 50


def thermostat(ctx, cx, cy, R, temp, frost, ice, lf):
    with HY.prop3d():
        ellipse(ctx, cx + 14, cy + 22, R * 1.02, R * 1.02); ctx.set_source_rgba(0, 0, 0, 0.18); ctx.fill()   # wall shadow
        ellipse(ctx, cx, cy, R, R); fl(ctx, hx('f4f6ff'), 6)
        ellipse(ctx, cx, cy, R * 0.86, R * 0.86); fl(ctx, hx('ffffff'), 4)
        # coloured arc: blue (cold) -> red (warm), 40..90 over 225 degrees
        a0, a1 = math.radians(157.5), math.radians(382.5)
        for j in range(60):
            u = j / 60
            ctx.new_path(); ctx.arc(cx, cy, R * 0.74, a0 + (a1 - a0) * u, a0 + (a1 - a0) * (u + 1 / 60) + 0.01)
            col = mix(hx('3fa9ff'), hx('ff3b5c'), u); ctx.set_source_rgb(*col); ctx.set_line_width(R * 0.1); ctx.stroke()
        for t in range(40, 91, 10):
            a = a0 + (a1 - a0) * (t - 40) / 50
            ctx.move_to(cx + R * 0.62 * math.cos(a), cy + R * 0.62 * math.sin(a)); ctx.line_to(cx + R * 0.54 * math.cos(a), cy + R * 0.54 * math.sin(a))
            setc(ctx, INK); ctx.set_line_width(6); ctx.stroke()
        # big number
        ctx.select_font_face("Lilita One"); ctx.set_font_size(R * 0.46)
        s_ = f"{int(round(temp))}°"; e = ctx.text_extents(s_)
        ctx.move_to(cx - e.x_advance / 2, cy + R * 0.42); setc(ctx, mix(hx('ff3b5c'), hx('1f7bff'), clamp((72 - temp) / 25))); ctx.show_text(s_)
        # needle
        a = a0 + (a1 - a0) * (temp - 40) / 50
        ctx.new_path(); ctx.move_to(cx + R * 0.66 * math.cos(a), cy + R * 0.66 * math.sin(a))
        ctx.line_to(cx + R * 0.06 * math.cos(a + 1.57), cy + R * 0.06 * math.sin(a + 1.57))
        ctx.line_to(cx + R * 0.06 * math.cos(a - 1.57), cy + R * 0.06 * math.sin(a - 1.57)); ctx.close_path()
        fl(ctx, hx('ff2d55'), 4)
        ellipse(ctx, cx, cy, R * 0.09, R * 0.09); fl(ctx, hx('3a4258'), 4)
    # frost creeping in from the rim
    if frost > 0:
        rnd = random.Random(4)
        ctx.save(); ellipse(ctx, cx, cy, R * 1.01, R * 1.01); ctx.clip()
        for k in range(26):
            a = rnd.uniform(0, 2 * math.pi); ln = R * rnd.uniform(0.25, 0.6) * frost
            x0, y0 = cx + R * math.cos(a), cy + R * math.sin(a)
            ctx.new_path(); ctx.move_to(x0, y0); ctx.line_to(x0 - ln * math.cos(a), y0 - ln * math.sin(a))
            for s2_ in (-1, 1):
                ctx.move_to(x0 - ln * 0.5 * math.cos(a), y0 - ln * 0.5 * math.sin(a))
                ctx.rel_line_to(ln * 0.35 * math.cos(a + s2_ * 2.4), ln * 0.35 * math.sin(a + s2_ * 2.4))
            ctx.set_source_rgba(1, 1, 1, 0.9); ctx.set_line_width(5); ctx.stroke()
        g = cairo.RadialGradient(cx, cy, R * (1 - 0.6 * frost), cx, cy, R)
        g.add_color_stop_rgba(0, 0.85, 0.95, 1, 0); g.add_color_stop_rgba(1, 0.85, 0.95, 1, 0.85 * frost)
        ctx.rectangle(cx - R, cy - R, 2 * R, 2 * R); ctx.set_source(g); ctx.fill()
        ctx.restore()
    if ice > 0:
        with HY.prop3d():
            for j, (dx, ln) in enumerate(((-0.45, 0.8), (-0.18, 1.3), (0.1, 1.0), (0.36, 1.5), (0.6, 0.7))):
                x = cx + dx * R; y = cy + R * math.sqrt(max(0, 1 - dx * dx)) - 6
                ctx.new_path(); ctx.move_to(x - 22, y); ctx.line_to(x + 22, y); ctx.line_to(x, y + 190 * ln * clamp(ice * 1.3 - j * 0.08))
                ctx.close_path(); fl(ctx, ICE, 4)


def s4(f):
    c = f - 375   # 0..89
    s = hybrid(f, (1350, 1000, 2.0), hall_(c, 1.0), lambda ctx: None, lambda ctx: None, fg=False, blur_bg=13)
    cold_tint(s, 0.12 + 0.12 * clamp(c / 60))
    ctx = cairo.Context(s)
    old = (soft3d.ON[0], sketch.ON[0]); soft3d.ON[0], sketch.ON[0] = False, True
    u = clamp((c - DROP4) / 44) if c >= DROP4 else 0
    temp = 72 - 27 * (u ** 0.8)
    shk = 3 * math.sin(c * 2.6) * clamp(c / 20)
    thermostat(ctx, 540 + shk, 1000, 290, temp, clamp((c - DROP4) / 50), clamp((c - ICE4) / 30), c)
    gust(ctx, c, 0.8, seed=8, x0=1180, reach=1300, y0=500, y1=1500)
    soft3d.ON[0], sketch.ON[0] = old
    if c >= DROP4 + 8:
        life.react_bubble(ctx, DADC, P(eye='glare', mouth='shout', head=4 * math.sin(c * 0.8)), c, DROP4 + 8, x=860, y=560, r=100, ring=ORANGE)
    label(ctx, "#3: THE THERMOSTAT", 540, 330, 92, WHITE, 0.02, pop(c, 0, 6))
    if DROP4 <= c < ICE4:
        label(ctx, "*BRRRRR...*", 540, 1460, 140, CYAN, 0.02, pop(c, DROP4, DROP4 + 5))
    elif c >= ICE4:
        label(ctx, "*crrrk...*", 540, 1460, 140, WHITE, -0.02, pop(c, ICE4, ICE4 + 5))
    return s


# ------------------------------------------------------------------ shot 5: close-up - frozen Dad
CHAT5, YELL5, SORRY5 = 4, 30, 48


def s5(f):
    c = f - 465   # 0..74
    s = hybrid(f, (DADX, 1120, 1.9), hall_(c, 1.0), lambda ctx: None, lambda ctx: None, fg=False, blur_bg=14)
    cold_tint(s, 0.16)
    ctx = cairo.Context(s)
    old = (soft3d.ON[0], sketch.ON[0]); soft3d.ON[0], sketch.ON[0] = False, True
    yell = c >= YELL5
    jit = 4 * math.sin(c * 2.7) if not yell else 6 * math.sin(c * 1.7)
    cx, cy, Rt = 540 + jit, 1010, 200
    face(ctx, DADC, P(eye=blink('glare', c, 7) if yell else 'shock', mouth='shout' if yell else 'wavy',
                      head=(-6 if yell else 4) + 2 * math.sin(c * 0.4)), cx, cy, Rt)
    # snow pile on top of the head + frosty eyebrows + icicles under the nose
    snowcap(ctx, dict(head=(cx, cy), R=Rt), 1.0, 5)
    nose_icicles(ctx, cx + Rt * 0.08, cy + Rt * 0.17, Rt / 150, clamp(c / 12))
    if not yell:
        chatter_lines(ctx, cx, cy + Rt * 0.45, c, 2.0)
    gust(ctx, c, 0.7, seed=11, x0=1180, reach=1300, y0=500, y1=1500)
    soft3d.ON[0], sketch.ON[0] = old
    if c >= SORRY5:
        life.react_bubble(ctx, KIDC, P(eye='normal', mouth='frown', head=-8), c, SORRY5, x=860, y=600, r=100, ring=GREEN)
    if c < YELL5:
        label(ctx, "*chatter chatter*", 540, 1460, 110, CYAN, 0.02, pop(c, CHAT5, CHAT5 + 5))
    else:
        label2(ctx, "\"CLOSE. THE.", "DOOR!!\"", WHITE, pop(c, YELL5, YELL5 + 4), 125, col2=GOLD, y=1450)
    return s


# ------------------------------------------------------------------ shot 6: medium - twist
DING6, OPEN6, HEY6, LATER6, MORE6, KID6, TW6 = 6, 16, 22, 52, 66, 90, 98


def s6(f):
    c = f - 540   # 0..134
    door = DB.door_open(c, OPEN6)
    later = c >= LATER6
    snow = clamp((c - LATER6) / 6) if later else 0

    def chars(ctx):
        if later:
            drift(ctx, 150 * snow)
        shadows(ctx, [(1440, 150)] + ([(1180, 90), (975, 130)] if later else []))
        if not later:
            DB.doorbell(ctx, c, c - DING6 if c >= DING6 else None)
        if c >= OPEN6 - 2:
            nb = neighbor(ctx, c, 'happy', 'grin' if (c // 9) % 2 else 'open', dict(rsh=150 if c < LATER6 else 30, rel=20, head=4 * math.sin(c * 0.3)), x=1720)
            snowcap(ctx, nb, 0.85 * snow, 2)
        dx = lerp(1390, 1440, spring(c, OPEN6 - 6, 10))
        talk = (c // 7) % 2
        d = dad(ctx, c, 'happy' if c >= HEY6 else 'normal', ('grin' if talk else 'open') if c >= HEY6 else 'smile',
                dict(rsh=lerp(30, 120, spring(c, OPEN6 - 4, 10)), rel=-60, lsh=-60 if later and talk else 14, lel=-30, head=-6 + 3 * math.sin(c * 0.35)), x=dx)
        snowcap(ctx, d, 0.9 * snow)
        if later:
            mm = mom(ctx, c, 'glare', 'flat', dict(head=4 + 2 * math.sin(c * 2.2)), x=975 + 2 * math.sin(c * 2.3))
            blanket(ctx, mm, hx('ff5fa8'), hx('ffd0e6'))
            km = kid(ctx, c, 'glare' if c < KID6 else 'glare', 'wavy' if c < KID6 else 'shout',
                     dict(head=6 + (3 * math.sin(c * 2.4) if c < KID6 else -10)), x=1180 + (3 * math.sin(c * 2.6) if c < KID6 else 0), hat=True)
            blanket(ctx, km, hx('22b45a'), hx('c8f5d8'))
            if c >= KID6:
                twitch(ctx, km['head'][0] - km['R'] * 1.2, km['head'][1] - km['R'] * 1.1, c, 1.0)
        gust(ctx, c, 0.9 * clamp((c - OPEN6) / 10), seed=7)

    def txt(ctx):
        if DING6 <= c < HEY6:
            label(ctx, "*DING-DONG!*", 540, 1430, 140, GOLD, -0.02, pop(c, DING6, DING6 + 4))
        elif HEY6 <= c < LATER6:
            label2(ctx, "\"Oh HEY,", "neighbor!!\"", WHITE, pop(c, HEY6, HEY6 + 5), 120, col2=GOLD, y=1420)
        elif LATER6 <= c < MORE6:
            label(ctx, "TEN MINUTES LATER...", 540, 1430, 100, CYAN, 0.02, pop(c, LATER6, LATER6 + 5))
        elif MORE6 <= c < KID6:
            label2(ctx, "\"...and ANOTHER", "thing...\"", WHITE, pop(c, MORE6, MORE6 + 5), 110, col2=PINK, y=1420)
        elif c >= KID6:
            label2(ctx, "\"DAD!!", "THE DOOR!!\"", WHITE, pop(c, KID6, KID6 + 4), 125, col2=GOLD, y=1420)
        if c >= TW6:
            card(ctx, 'p2', f, 540 + TW6)
    z = 0.92 + 0.04 * eio(c / 135)
    s = hybrid(f, (1365, 1330, z), hall_(c, door), chars, lambda ctx: None, shake=shake_at(c, [KID6], 6, 8))
    cold_tint(s, 0.16 * snow)
    txt(cairo.Context(s))
    return s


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
                        "-i", "out/door_open_audio.wav", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest",
                        "-movflags", "+faststart", out], check=True)
