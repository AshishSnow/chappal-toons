"""'COME INSIDE!!' (come_inside). Original, general-audience comedy short, 24 s, HYBRID look
(sketch characters with MOM / SON / DAD on their shirts) in the NEW vibrant 3D front yard (set3d.yard:
winter sky, far hills + pines, neighbor's house, picket fence, snowman, mailbox, yellow house front with the
teal front door opening onto the warm hallway, string lights + icicles, falling snow), original score (music.py).
Shape (06:00 UTC slot winners, 14 days: Brussels sprouts / 'they're DAD'S' 2715, haircut / Dad's ONE photo 1581,
boots / kid's ONE zipper 1207 -> 'kid refuses 3x, escalating -> the other parent flips it with ONE sentence ->
twist: that parent is in the same boat'): Mom can't get the kid in from the snow -> Dad: "I'll eat your
COOKIES." -> the kid zooms in -> twist: now DAD is lying in the snow and won't come in -> loop.
Hook:   medium: Mom in the open front door pointing + shouting, the kid in the snow with a snowball, snow on
        his beanie '"COME INSIDE!!"' + caption 'GETTING HIM TO COME INSIDE:'
Beat 1: wide: #1 DINNER'S READY '"Dinner's READY!"' -> '"FIVE MORE MINUTES!"' -> *FWUMP!* flops back into the
        snow -> snow angel *swish... swish...* (Dad bubble laughs)
Beat 2: low-angle Dutch: #2 THE COUNT '"ONE..."' '"TWO..."' -> *SPLAT!* snowball in Mom's face -> '"...THREE."'
Insert: macro: #3 HOT COCOA giant mug held out '"Hot... COCOA?"' -> a snowball *SPLOOSH!* -> '"...NOPE."' (kid bubble)
Close-up: Mom, snow + cocoa on her face '"IT'S FREEZING... OUT THERE!!"' (Dad bubble smug)
Twist:  medium: Dad in the door with a cookie plate '"Fine. Stay out there..."' '"...I'll eat your COOKIES."'
        -> *ZOOOOM!* the kid shoots inside *YOINK!* -> Mom '"FINALLY!"' -> she turns: DAD is in the snow doing a
        snow angel '"FIVE MORE MINUTES!"' PLOT TWIST: NOW DAD WON'T COME IN. -> '"COME... INSIDE!!"' -> hook loop."""
from eng3 import *
import sys, subprocess, random
import numpy as np, cv2
import doodle
from doodle import INK, fl, ink
from scenes6 import pop, sparkle, shake_at
from scenes32 import label, rect_r, face
from scenes48 import label2
from scenes58 import sweat, twitch
import scenes167 as DB
import scenes168 as WH
import scenes169 as DO
import scenes173 as TC
import scenes13
from scenes13 import card as _card13
import life, soft3d, sketch, set3d
import hybrid3d as HY
HY.SAT = 1.0
from life import blink, spring, breathe
from set3d import mix

_F = DB._F
cam = DB.cam
eio = DB.eio

RED = hx('ff3b5c'); PINK = hx('ff5fa8'); ORANGE = hx('ff8a1f'); PURPLE = hx('8a3cff'); GREEN = hx('22b45a')
GOLD = hx('ffc93c'); WHITE = (1, 1, 1); CYAN = hx('7fe3ff'); SNOW = hx('fbfdff'); COCOA = hx('8a4a24')
KIDC = DB.KIDC
MOM = DB.MOM
DADC = DB.DADC
N = 720
GND = DB.GND
KIDX, MOMX, DOORX = 1050, 1630, 1710

CAPS = {'p1': [[("GETTING HIM", OUT)], [("TO COME INSIDE:", GOLD)]],
        'p2': [[("PLOT TWIST:", RED)], [("NOW DAD WON'T", OUT)], [("COME IN.", ORANGE)]]}
scenes13.CAPS = CAPS
card = _card13


# ------------------------------------------------------------------ people
def figure(ctx, ch, k, lf, seed, eye, mouth, p=None, x=0, ang=0.0, lift=0.0, f_=1, hat=False, snow=0.0):
    """a character standing at x (feet on GND), optionally rotated about the feet (ang<0 = falls back, head left)"""
    br = breathe(lf, seed)
    q = dict(eye=blink(eye, lf, seed), mouth=mouth, torso=br['torso'], head=br['head'], lsh=14, lel=-15, rsh=14, rel=-15)
    q.update(p or {})
    ctx.save(); ctx.translate(x, GND - lift); ctx.rotate(ang)
    b = DB.stand(ctx, ch, 0, k, P(**q), f_, g=0)
    if hat:
        WH.hat_on(ctx, b)
    if snow > 0:
        DO.snowcap(ctx, b, snow, seed)
    ctx.restore()
    out = dict(b)
    ca, sa = math.cos(ang), math.sin(ang)
    for key in ('head', 'front', 'back'):
        if key in b:
            px, py = b[key]
            out[key] = (x + px * ca - py * sa, GND - lift + px * sa + py * ca)
    return out


def kid(ctx, lf, eye='normal', mouth='smile', p=None, x=KIDX, ang=0.0, lift=0.0, f_=1, snow=0.55, ks=1.0):
    return figure(ctx, KIDC, DB.KK * ks, lf, 2, eye, mouth, p, x, ang, lift, f_, True, snow)


def mom(ctx, lf, eye='glare', mouth='shout', p=None, x=MOMX, f_=-1):
    return figure(ctx, MOM, DB.KM, lf, 4, eye, mouth, p, x, 0, 0, f_)


def dad(ctx, lf, eye='happy', mouth='grin', p=None, x=DOORX, ang=0.0, lift=0.0, f_=-1, hat=False, snow=0.0, ks=1.0):
    return figure(ctx, DADC, DB.KD * ks, lf, 7, eye, mouth, p, x, ang, lift, f_, hat, snow)


POINT = dict(lsh=100, lel=-4, rsh=20, rel=-30, torso=6, head=-4)      # Mom faces left (f_=-1): lsh is her front arm
COUNT = dict(lsh=125, lel=30, rsh=14, rel=-20, head=-6)
CALL = dict(rsh=120, rel=-120, lsh=120, lel=-120, torso=-4, head=-8)          # hands cupped round the mouth
ANGEL = lambda lf: dict(lsh=60 + 60 * math.sin(lf * 0.35), rsh=60 + 60 * math.sin(lf * 0.35), lel=0, rel=0,
                         lhip=10 + 14 * math.sin(lf * 0.35), rhip=-10 - 14 * math.sin(lf * 0.35))


# ------------------------------------------------------------------ props + fx
def mound(ctx, x, w=120, h=34):
    """snow piled round the feet"""
    with HY.prop3d():
        ctx.new_path(); ctx.move_to(x - w, GND + 12)
        ctx.curve_to(x - w * 0.7, GND - h, x - w * 0.2, GND - h * 1.2, x, GND - h * 0.8)
        ctx.curve_to(x + w * 0.3, GND - h * 1.3, x + w * 0.75, GND - h, x + w, GND + 12); ctx.close_path()
        g = cairo.LinearGradient(0, GND - h, 0, GND + 12)
        g.add_color_stop_rgb(0, 1, 1, 1); g.add_color_stop_rgb(1, 0.8, 0.9, 1.0)
        ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgba(0.45, 0.6, 0.85, 0.55); ctx.set_line_width(3.5); ctx.stroke()


def snowball(ctx, x, y, r=26):
    with HY.prop3d():
        ellipse(ctx, x, y, r, r * 0.95); fl(ctx, SNOW, 3)
        ellipse(ctx, x - r * 0.3, y - r * 0.3, r * 0.3, r * 0.22); setc(ctx, (1, 1, 1, 0.9)); ctx.fill()
        ctx.arc(x, y, r * 0.85, 0.2, 1.6); setc(ctx, (0.55, 0.7, 0.95, 0.5)); ctx.set_line_width(4); ctx.stroke()


def puff(ctx, x, y, u, n=12, spread=160, seed=1):
    """snow burst, u 0..1"""
    if u <= 0 or u >= 1:
        return
    rnd = random.Random(seed)
    for k in range(n):
        a = rnd.uniform(-math.pi, 0); d = spread * rnd.uniform(0.4, 1.0) * eout(u)
        r = rnd.uniform(10, 24) * (1 - u * 0.6)
        ellipse(ctx, x + d * math.cos(a), y + d * math.sin(a) + 60 * u * u, r, r); setc(ctx, (1, 1, 1, 0.95 * (1 - u))); ctx.fill()


def snow_face(ctx, b, amt=1.0, f_=-1, drips=0.0):
    """snowball splat on a face"""
    if amt <= 0:
        return
    hx_, hy = b['head']; R = b['R']
    cx, cy = hx_ + f_ * R * 0.25, hy + R * 0.05
    with HY.prop3d():
        for j, (dx, dy, r) in enumerate(((0, 0, 0.55), (-0.38, -0.2, 0.3), (0.35, -0.3, 0.28), (0.3, 0.32, 0.3), (-0.3, 0.35, 0.26))):
            ellipse(ctx, cx + dx * R, cy + dy * R, r * R * amt, r * R * 0.9 * amt); fl(ctx, SNOW, 2.5)
        for j in range(4):
            dx = (-0.35 + 0.23 * j) * R; ln = R * (0.25 + 0.2 * (j % 2)) * drips
            if ln > 2:
                rect_r(ctx, cx + dx - 7, cy + R * 0.3, 14, ln, 7); setc(ctx, SNOW); ctx.fill()


def cocoa_mug(ctx, cx, cy, s, lf, level=1.0, ball=None, slosh=0.0):
    """giant red mug of cocoa with marshmallows + steam, (cx, cy) = mug centre"""
    w, h = 300 * s, 330 * s
    with HY.prop3d():
        ctx.new_path(); ctx.arc(cx + w * 0.5, cy - h * 0.02, h * 0.26, -1.3, 1.3); ink(ctx, 34 * s); ctx.stroke()
        ctx.new_path(); ctx.arc(cx + w * 0.5, cy - h * 0.02, h * 0.26, -1.3, 1.3); setc(ctx, hx('e8324a')); ctx.set_line_width(24 * s); ctx.stroke()
        rect_r(ctx, cx - w / 2, cy - h / 2, w, h, 40 * s); fl(ctx, hx('ff3b5c'), 5)
        ctx.rectangle(cx - w / 2 + 30 * s, cy - h * 0.4, 26 * s, h * 0.75); setc(ctx, (1, 1, 1, 0.28)); ctx.fill()
        for j in range(5):   # little white snowflake dots on the mug
            ellipse(ctx, cx - w * 0.2 + w * 0.12 * j, cy + h * (0.1 if j % 2 else 0.22), 9 * s, 9 * s); setc(ctx, (1, 1, 1, 0.9)); ctx.fill()
        ellipse(ctx, cx, cy - h / 2, w / 2, w * 0.13); fl(ctx, hx('ff6a80'), 5)
        ellipse(ctx, cx, cy - h / 2 + 6 * s, w * 0.44, w * 0.1 * level); setc(ctx, COCOA); ctx.fill()
        rnd = random.Random(3)
        for j in range(6):
            mx = cx + (j - 2.5) * w * 0.12 + rnd.uniform(-6, 6) * s; my = cy - h / 2 + 4 * s + rnd.uniform(-8, 6) * s
            my -= slosh * (60 + 40 * j % 3) * s
            rect_r(ctx, mx - 22 * s, my - 18 * s, 44 * s, 32 * s, 9 * s); fl(ctx, hx('fff6fb') if j % 2 else hx('ffd6e8'), 3)
        if ball is not None:
            snowball(ctx, cx + ball[0] * s, cy - h / 2 + ball[1] * s, 60 * s)
    for j in range(3):   # steam
        ph = lf * 0.12 + j * 2
        x0 = cx - w * 0.25 + w * 0.25 * j
        ctx.move_to(x0, cy - h / 2 - 40 * s)
        ctx.curve_to(x0 - 30 * s + 14 * s * math.sin(ph), cy - h / 2 - 120 * s, x0 + 30 * s, cy - h / 2 - 170 * s, x0 + 12 * s * math.sin(ph + 1), cy - h / 2 - 250 * s)
        setc(ctx, (1, 1, 1, 0.55)); ctx.set_line_width(12 * s); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    ctx.set_line_cap(cairo.LINE_CAP_BUTT)


def splash(ctx, x, y, u, s=1.0, seed=4):
    """cocoa splash drops flying up, u 0..1"""
    if u <= 0 or u >= 1:
        return
    rnd = random.Random(seed)
    for k in range(16):
        a = rnd.uniform(-math.pi * 0.95, -math.pi * 0.05); v = rnd.uniform(300, 620) * s
        px = x + v * math.cos(a) * u; py = y + v * math.sin(a) * u + 900 * s * u * u
        r = rnd.uniform(10, 22) * s * (1 - 0.4 * u)
        ellipse(ctx, px, py, r, r * 1.2); fl(ctx, COCOA, 2.5)


def fgsnow(ctx, lf, a=1.0, seed=17):
    """big near flakes in screen space"""
    rnd = random.Random(seed)
    for k in range(26):
        r = rnd.uniform(5, 11)
        x = (rnd.uniform(0, W) + 40 * math.sin(lf * 0.04 + k)) % W
        y = (rnd.uniform(0, H) + lf * rnd.uniform(4, 7)) % H
        ellipse(ctx, x, y, r, r); setc(ctx, (1, 1, 1, 0.85 * a)); ctx.fill()


def set_fg(c):
    # out-of-focus snowy pine branch bottom-right + snow bank bottom-left
    for j in range(5):
        c.save(); c.translate(1900 - 60 * j, 1850 - 40 * j); c.rotate(-0.5); c.scale(2.6, 1)
        c.arc(0, 0, 70, 0, 2 * math.pi); c.restore(); c.set_source_rgba(0.1, 0.5, 0.3, 1); c.fill()
        c.save(); c.translate(1890 - 60 * j, 1815 - 40 * j); c.rotate(-0.5); c.scale(2.2, 0.6)
        c.arc(0, 0, 60, 0, 2 * math.pi); c.restore(); c.set_source_rgba(1, 1, 1, 1); c.fill()
    c.save(); c.translate(380, 2010); c.scale(1, 0.35); c.arc(0, 0, 330, 0, 2 * math.pi); c.restore()
    c.set_source_rgba(0.95, 0.98, 1, 1); c.fill()


def yard(lf, door=1.0, glow=1.0):
    return lambda c: set3d.yard(c, lf, door, glow)


def hybrid(f, cam_, set_fn, chars_fn, rot=0.0, shake=0.0, sy=H / 2, fg=True, blur_bg=0):
    _F[0] = f

    def bg(ctx):
        ctx.save(); cam(ctx, *cam_, rot, shake, f, sy=sy); set_fn(ctx); ctx.restore()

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
    ctx.save(); cam(ctx, *cam_, rot, shake, f, sy=sy); chars_fn(ctx); ctx.restore()
    soft3d.ON[0], sketch.ON[0] = old
    if fg:
        life.fg_layer(s, set_fg, cam_[0], cam_[1], cam_[2], par=1.25, blur=26, oy=0)
    HY.char_light(s)
    return s


def shadows(ctx, xs):
    for x, r in xs:
        soft3d.contact_shadow(ctx, x, GND - 4, r, a=0.35)


# ------------------------------------------------------------------ shot 1: hook (also the loop)
HOOKCAM = (1340, 1300, 1.12)


def s1(f, lf=None):
    lf = f if lf is None else lf

    def chars(ctx):
        shadows(ctx, [(KIDX, 90), (MOMX, 120)])
        k = kid(ctx, lf, 'smug', 'grin', dict(rsh=lerp(70, 100, spring(lf, 0, 10)), rel=-60, lsh=-10, lel=-40, head=6 + 3 * math.sin(lf * 0.3)))
        snowball(ctx, k['front'][0] + 14, k['front'][1] - 22 + 3 * math.sin(lf * 0.4), 30)
        mound(ctx, KIDX)
        m = mom(ctx, lf, 'glare', 'shout', dict(POINT, rsh=lerp(70, 100, spring(lf, 0, 10)), head=-4 + 3 * math.sin(lf * 0.6)),
                x=MOMX + 3 * math.sin(lf * 1.9))
        twitch(ctx, m['head'][0] + m['R'] * 1.1, m['head'][1] - m['R'] * 1.1, lf, 1.0)

    s = hybrid(f, (HOOKCAM[0], HOOKCAM[1], HOOKCAM[2] + 0.03 * eio(lf / 90)), yard(lf), chars, shake=shake_at(lf, [0], 6, 6))
    ctx = cairo.Context(s)
    fgsnow(ctx, lf)
    card(ctx, 'p1', f, -6 if lf == f else f - lf - 6)
    t = 1 if lf == f else pop(lf, 0, 5)
    label2(ctx, "\"COME", "INSIDE!!\"", WHITE, t, 130, col2=GOLD, y=1440)
    return s


# ------------------------------------------------------------------ shot 2: wide - #1 dinner's ready
CALL2, FIVE2, FLOP2, ANG2 = 8, 46, 80, 98
KX2, MX2 = 860, 1640


def s2(f):
    c = f - 90   # 0..134
    fall = spring(c, FLOP2, 7) if c >= FLOP2 else 0

    def chars(ctx):
        shadows(ctx, [(MX2, 120)] + ([(KX2, 90)] if fall < 0.5 else []))
        # kid: talks back, then flops back into the snow and makes a snow angel
        if c < FLOP2:
            kid(ctx, c, 'happy' if c >= FIVE2 else 'normal', 'shout' if c >= FIVE2 else 'smile',
                dict(rsh=150 if c >= FIVE2 else 40, rel=10, lsh=150 if c >= FIVE2 else 30, lel=10, head=6 * math.sin(c * 0.3)) if c >= FIVE2 else None)
            mound(ctx, KX2)
        else:
            kid(ctx, c, 'closed' if c < ANG2 else 'happy', 'grin', ANGEL(c - ANG2) if c >= ANG2 else dict(lsh=150, rsh=150),
                x=KX2, ang=math.pi / 2 * fall, lift=80 * fall)
            puff(ctx, KX2 + 300, GND - 20, (c - FLOP2) / 18, 16, 260)
            if c >= ANG2:
                puff(ctx, KX2 + 300, GND - 30, ((c - ANG2) % 18) / 18, 6, 120, seed=int((c - ANG2) // 18))
            mound(ctx, KX2 + 300, 330, 18)
        mm = c < FIVE2 + 4
        if c < FLOP2:
            mom(ctx, c, 'normal' if mm else 'shock', 'open' if mm else 'wavy', CALL if (CALL2 <= c < FIVE2) else dict(head=4), x=MX2)
        else:
            mom(ctx, c, 'closed', 'flat', dict(CALL, head=14, torso=8), x=MX2)   # hands over her face

    s = hybrid(f, (1250, 1290, 0.95 + 0.04 * eio(c / 135)), yard(c), chars, shake=shake_at(c, [FLOP2], 6, 7))
    ctx = cairo.Context(s)
    fgsnow(ctx, c, 0.9, 19)
    if c >= ANG2 + 6:
        life.react_bubble(ctx, DADC, P(eye='closed', mouth='grin', head=6 * math.sin(c * 0.9)), c, ANG2 + 6, x=820, y=600, r=100, ring=ORANGE)
    label(ctx, "#1: DINNER'S READY", 540, 330, 92, WHITE, 0.02, pop(c, 0, 6))
    if CALL2 <= c < FIVE2:
        label2(ctx, "\"Dinner's", "READY!\"", WHITE, pop(c, CALL2, CALL2 + 5), 120, col2=GOLD, y=1440)
    elif FIVE2 <= c < FLOP2:
        label2(ctx, "\"FIVE MORE", "MINUTES!\"", WHITE, pop(c, FIVE2, FIVE2 + 5), 120, col2=GREEN, y=1440)
    elif FLOP2 <= c < ANG2 + 6:
        label(ctx, "*FWUMP!*", 540, 1440, 150, CYAN, 0.03, pop(c, FLOP2, FLOP2 + 4))
    else:
        label(ctx, "*swish... swish...*", 540, 1440, 110, WHITE, -0.02, pop(c, ANG2 + 6, ANG2 + 11))
    return s


# ------------------------------------------------------------------ shot 3: low-angle Dutch - #2 the count
ONE3, TWO3, THROW3, HIT3, THREE3 = 8, 34, 56, 64, 84


def s3(f):
    c = f - 225   # 0..134
    hit = c >= HIT3

    def chars(ctx):
        shadows(ctx, [(KIDX + 40, 90), (MOMX, 120)])
        m = mom(ctx, c, ('glare' if c < HIT3 else ('shock' if c < THREE3 else 'glare')), ('flat' if c < ONE3 else ('open' if c < HIT3 else ('wavy' if c < THREE3 else 'flat'))),
                COUNT if ONE3 <= c < HIT3 else dict(head=6 + 3 * math.sin(c * 2.0) if hit else 0, lsh=-20, rsh=10, lel=-20),
                x=MOMX + (5 * math.sin(c * 2.2) if c >= THREE3 else 0))
        if hit:
            snow_face(ctx, m, min(1, 0.4 + (c - HIT3) / 5), -1, clamp((c - HIT3 - 6) / 30))
            if c >= THREE3:
                twitch(ctx, m['head'][0] + m['R'] * 1.1, m['head'][1] - m['R'] * 1.1, c, 1.0)
        # kid winds up + throws
        wind = spring(c, THROW3 - 14, 8) if c >= THROW3 - 14 else 0
        thr = spring(c, THROW3, 5) if c >= THROW3 else 0
        k = kid(ctx, c, 'smug' if c < THROW3 else 'happy', 'grin' if c < THROW3 + 30 else 'open',
                dict(rsh=lerp(lerp(60, -60, wind), 110, thr), rel=-20, lsh=20, lel=-30, torso=lerp(-8 * wind, 10, thr), head=4) if c < THROW3 + 30
                else dict(rsh=40, lsh=40, lel=-100, rel=-100, head=10 * math.sin(c * 0.9)), x=KIDX + 40)
        mound(ctx, KIDX + 40)
        if c < THROW3:
            hx_, hy = k['head']
            snowball(ctx, hx_ - 70 * wind, hy + k['R'] * 1.3, 26)
        elif c < HIT3:
            u = (c - THROW3) / (HIT3 - THROW3)
            p0 = (k['head'][0] + 60, k['head'][1] - 20); p2 = m['head']
            px, py = WH.bez(p0, ((p0[0] + p2[0]) / 2, p0[1] - 260), p2, u)
            snowball(ctx, px, py, 30)
        puff(ctx, m['head'][0], m['head'][1], (c - HIT3) / 14, 12, 150, 7)

    s = hybrid(f, (1360, 1320, 1.12 + 0.04 * c / 135), yard(c), chars, rot=-4, sy=H / 2 + 60, shake=shake_at(c, [HIT3], 7, 8))
    ctx = cairo.Context(s)
    fgsnow(ctx, c, 0.9, 23)
    label(ctx, "#2: THE COUNT", 540, 330, 96, WHITE, -0.02, pop(c, 0, 6))
    if ONE3 <= c < TWO3:
        label(ctx, "\"ONE...\"", 540, 1440, 140, WHITE, 0.02, pop(c, ONE3, ONE3 + 5))
    elif TWO3 <= c < HIT3:
        label(ctx, "\"TWO...\"", 540, 1440, 140, GOLD, -0.02, pop(c, TWO3, TWO3 + 5))
    elif HIT3 <= c < THREE3:
        label(ctx, "*SPLAT!*", 540, 1440, 150, CYAN, 0.03, pop(c, HIT3, HIT3 + 4))
    elif c >= THREE3:
        label(ctx, "\"...THREE.\"", 540, 1440, 140, PINK, -0.02, pop(c, THREE3, THREE3 + 5))
    return s


# ------------------------------------------------------------------ shot 4: macro insert - hot cocoa
ASK4, FLY4, SPL4, NOPE4 = 6, 34, 44, 58


def s4(f):
    c = f - 360   # 0..89
    s = hybrid(f, (1150, 1300, 1.8), yard(c), lambda ctx: None, fg=False, blur_bg=14)
    ctx = cairo.Context(s)
    old = (soft3d.ON[0], sketch.ON[0]); soft3d.ON[0], sketch.ON[0] = False, True
    hold = 6 * math.sin(c * 0.25)
    mx, my = 500 + hold, 1100 + lerp(80, 0, spring(c, 0, 10))
    MS = 1.45
    # Mom's purple sleeve + hand from the right holding the handle
    with HY.prop3d():
        ctx.new_path(); ctx.move_to(W + 60, my - 60); ctx.line_to(mx + 330, my - 70); ctx.line_to(mx + 330, my + 90); ctx.line_to(W + 60, my + 120); ctx.close_path()
        fl(ctx, MOM['shirt'], 5)
        ellipse(ctx, mx + 300, my + 5, 80, 72); fl(ctx, MOM['skin'], 4)
    ball = None
    if c >= SPL4:
        ball = (lerp(0, 10, clamp((c - SPL4) / 10)), lerp(-60, 10, spring(c, SPL4, 8)))
    slosh = clamp(1 - (c - SPL4) / 8) if c >= SPL4 else 0
    cocoa_mug(ctx, mx, my, MS, c, 1.0, ball, slosh)
    if FLY4 <= c < SPL4:
        u = (c - FLY4) / (SPL4 - FLY4)
        px, py = WH.bez((-80, 460), (220, 330), (mx, my - 240 * MS), u)
        snowball(ctx, px, py, 70)
        for j in range(3):
            ctx.move_to(px - 90 - 40 * j, py - 30 + 30 * j); ctx.line_to(px - 190 - 40 * j, py - 50 + 30 * j)
        setc(ctx, (1, 1, 1, 0.8)); ctx.set_line_width(8); ctx.stroke()
    splash(ctx, mx, my - 165 * MS, (c - SPL4) / 22, 1.3)
    soft3d.ON[0], sketch.ON[0] = old
    fgsnow(ctx, c, 0.7, 29)
    if c >= NOPE4:
        life.react_bubble(ctx, KIDC, P(eye='smug', mouth='grin', head=-6), c, NOPE4, x=830, y=560, r=100, ring=GREEN)
    label(ctx, "#3: HOT COCOA", 540, 330, 96, WHITE, 0.02, pop(c, 0, 6))
    if ASK4 <= c < SPL4:
        label2(ctx, "\"Hot...", "COCOA?\"", WHITE, pop(c, ASK4, ASK4 + 5), 120, col2=GOLD, y=1530)
    elif SPL4 <= c < NOPE4:
        label(ctx, "*SPLOOSH!*", 540, 1530, 150, ORANGE, 0.03, pop(c, SPL4, SPL4 + 4))
    elif c >= NOPE4:
        label(ctx, "\"...NOPE.\"", 540, 1530, 140, GREEN, -0.02, pop(c, NOPE4, NOPE4 + 5))
    return s


# ------------------------------------------------------------------ shot 5: close-up - Mom
YELL5, DAD5 = 18, 40


def s5(f):
    c = f - 450   # 0..74
    s = hybrid(f, (MOMX - 40, 1130, 1.9), yard(c), lambda ctx: None, fg=False, blur_bg=14)
    ctx = cairo.Context(s)
    old = (soft3d.ON[0], sketch.ON[0]); soft3d.ON[0], sketch.ON[0] = False, True
    yell = c >= YELL5
    jit = 3 * math.sin(c * 2.7) if not yell else 6 * math.sin(c * 1.7)
    cx, cy, Rt = 540 + jit, 1010, 200
    face(ctx, MOM, P(eye=blink('glare', c, 4), mouth='shout' if yell else 'wavy', head=(-6 if yell else 4) + 2 * math.sin(c * 0.4)), cx, cy, Rt, 0, -1)
    with HY.prop3d():   # snow clumps + cocoa drips on her face
        for (dx, dy, r) in ((-0.55, -0.55, 0.22), (0.45, -0.65, 0.18), (0.62, 0.1, 0.14)):
            ellipse(ctx, cx + dx * Rt, cy + dy * Rt, r * Rt, r * Rt * 0.85); fl(ctx, SNOW, 3)
        for (dx, ln) in ((-0.35, 0.3), (0.28, 0.42)):
            rect_r(ctx, cx + dx * Rt - 10, cy + 0.05 * Rt, 20, Rt * ln * clamp(0.4 + c / 30), 10); fl(ctx, COCOA, 2.5)
        ellipse(ctx, cx + 0.42 * Rt, cy - 0.15 * Rt, 26, 20); fl(ctx, hx('ffd6e8'), 2.5)   # a marshmallow stuck on her cheek
    twitch(ctx, cx + Rt * 1.05, cy - Rt * 0.95, c, 1.6)
    soft3d.ON[0], sketch.ON[0] = old
    fgsnow(ctx, c, 0.8, 31)
    if c >= DAD5:
        life.react_bubble(ctx, DADC, P(eye='smug', mouth='smile', head=6), c, DAD5, x=250, y=560, r=100, ring=ORANGE)
    if c < YELL5:
        label(ctx, "*drip... drip...*", 540, 1470, 110, hx('ffb27a'), 0.02, pop(c, 2, 7))
    else:
        label2(ctx, "\"IT'S FREEZING...", "OUT THERE!!\"", WHITE, pop(c, YELL5, YELL5 + 4), 115, col2=GOLD, y=1470)
    return s


# ------------------------------------------------------------------ shot 6: medium - Dad's ONE sentence
FINE6, COOK6, ZOOM6, YOINK6, FIN6 = 6, 34, 58, 64, 76
KX6, MX6, DX6 = 930, 1310, 1660


def s6(f):
    c = f - 525   # 0..99
    run = clamp((c - ZOOM6) / 8) if c >= ZOOM6 else 0

    def chars(ctx):
        shadows(ctx, [(MX6, 120), (DX6, 130)] + ([(lerp(KX6, 1760, eio(run)), 90)] if run < 1 else []))
        if run < 1:   # kid in the snow: ears perk up, then shoots inside
            kx = lerp(KX6, 1760, eio(run))
            perk = c >= COOK6 + 8
            k = kid(ctx, c, 'shock' if perk else 'happy', 'open' if perk else 'grin',
                    DB.run_pose(c, 1.6, 30) if c >= ZOOM6 else (dict(lsh=150, rsh=150, head=-10) if perk else dict(lsh=40, rsh=40, head=6 * math.sin(c * 0.3))), x=kx, f_=1)
            if perk and c < ZOOM6:
                DB.sparkle_eyes(ctx, k, c)
            if c >= ZOOM6:
                DB.zoom_lines(ctx, kx - 60, GND - 220, run, 1)
                puff(ctx, kx - 80, GND - 10, run, 10, 130, 5)
            if run < 0.15:
                mound(ctx, KX6)
        mom(ctx, c, 'glare' if c < FIN6 else 'happy', 'flat' if c < FIN6 else 'grin',
            dict(lsh=-30, rsh=-30, head=4) if c < FIN6 else dict(lsh=150, rsh=150, lel=10, rel=10, head=-6), x=MX6, f_=1 if c < FIN6 else -1)
        d = dad(ctx, c, 'smug', ('smile' if (c // 8) % 2 == 0 else 'open') if c < ZOOM6 else 'shock',
                dict(lsh=90, lel=-60, head=-6 + 2 * math.sin(c * 0.4)) if c < YOINK6 else dict(lsh=90, lel=-60, head=8, torso=-6), x=DX6, f_=-1)
        TC.platter(ctx, d['front'][0] - 30, d['front'][1] - 8, 0.75, 9 if c < YOINK6 else 0)
        if c >= YOINK6:
            DB.dizzy(ctx, d['head'][0], d['head'][1] - d['R'] * 1.3, c)

    s = hybrid(f, (1280, 1300, 0.95 + 0.03 * eio(c / 100)), yard(c), chars, shake=shake_at(c, [ZOOM6], 6, 7))
    ctx = cairo.Context(s)
    fgsnow(ctx, c, 0.9, 37)
    if FINE6 <= c < COOK6:
        label2(ctx, "\"Fine. Stay", "out there...\"", WHITE, pop(c, FINE6, FINE6 + 5), 115, col2=ORANGE, y=1440)
    elif COOK6 <= c < ZOOM6:
        label2(ctx, "\"...I'll eat", "your COOKIES.\"", WHITE, pop(c, COOK6, COOK6 + 5), 115, col2=GOLD, y=1440)
    elif ZOOM6 <= c < YOINK6:
        label(ctx, "*ZOOOOM!*", 540, 1440, 150, CYAN, 0.03, pop(c, ZOOM6, ZOOM6 + 4))
    elif YOINK6 <= c < FIN6:
        label(ctx, "*YOINK!*", 540, 1440, 150, ORANGE, -0.03, pop(c, YOINK6, YOINK6 + 4))
    elif c >= FIN6:
        label(ctx, "\"FINALLY!\"", 540, 1440, 140, PINK, 0.02, pop(c, FIN6, FIN6 + 5))
    return s


# ------------------------------------------------------------------ shot 7: wide - twist
DAD7, TW7, MOM7 = 4, 14, 38
DLX, MX7 = 780, 1560


def s7(f):
    c = f - 625   # 0..64

    def chars(ctx):
        shadows(ctx, [(MX7, 120)])
        # Dad in the snow making a snow angel
        dad(ctx, c, 'happy', 'grin' if c < DAD7 else 'shout', ANGEL(c), x=DLX, ang=math.pi / 2, lift=85, hat=False, snow=0.6, ks=0.85)
        puff(ctx, DLX + 300, GND - 30, (c % 18) / 18, 6, 140, seed=int(c // 18) + 3)
        mound(ctx, DLX + 300, 340, 28)
        m = mom(ctx, c, 'shock' if c < MOM7 else 'glare', 'open' if c < MOM7 else 'shout',
                dict(head=-4, lsh=60, rsh=60) if c < MOM7 else dict(POINT, head=-4 + 3 * math.sin(c * 0.6)), x=MX7 + (3 * math.sin(c * 1.9) if c >= MOM7 else 0), f_=-1)
        if c >= MOM7:
            twitch(ctx, m['head'][0] + m['R'] * 1.1, m['head'][1] - m['R'] * 1.1, c, 1.0)

    s = hybrid(f, (1180, 1300, 0.95 + 0.03 * eio(c / 65)), yard(c), chars, shake=shake_at(c, [0, MOM7], 6, 7))
    ctx = cairo.Context(s)
    fgsnow(ctx, c, 0.9, 41)
    if DAD7 <= c < MOM7:
        label2(ctx, "\"FIVE MORE", "MINUTES!\"", WHITE, pop(c, DAD7, DAD7 + 5), 120, col2=ORANGE, y=1440)
    elif c >= MOM7:
        label2(ctx, "\"COME...", "INSIDE!!\"", WHITE, pop(c, MOM7, MOM7 + 4), 125, col2=GOLD, y=1440)
    if c >= TW7:
        card(ctx, 'p2', f, 625 + TW7)
    return s


def s_loop(f):
    return s1(f, f - 690 + 2)


SHOTS = [(0, s1), (90, s2), (225, s3), (360, s4), (450, s5), (525, s6), (625, s7), (690, s_loop)]
CUTS = [90, 225, 360, 450, 525, 625, 690]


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
                        "-i", "out/come_inside_audio.wav", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest",
                        "-movflags", "+faststart", out], check=True)
