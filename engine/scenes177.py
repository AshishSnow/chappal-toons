"""'ONE SPOON OF MEDICINE' (one_spoon). Original, general-audience comedy short, 24 s, HYBRID look.
NEW 3D SET: raspberry-pink kid's bedroom on a sick day (set3d.bedroom + bed_front). NEW props: giant spoon of green cough
syrup (with paper airplane wings), star blanket with a lump, ice bag, red runny noses, tissue blast, Dad in a blanket cape.
Shape (06:00 UTC slot winners, 14 days: sprouts / 'they're DAD'S' 2715, haircut / ONE photo 1599, boots / ONE zipper 1256):
Mom tries 3x, escalating -> ONE calm sentence works instantly -> twist: the other parent is exactly as bad -> callback -> loop.
Hook:   medium: sick kid in bed, both hands over his mouth; Mom with the spoon '"OPEN... / WIDE!!"' -> '"Mm-MMM!!"'
        + caption 'ONE SPOON / OF MEDICINE:'
Beat 1: wide: #1 THE AIRPLANE '"Here comes / the AIRPLANE!"' -> *CLAMP!* -> '"Flight... / CANCELLED."'
Beat 2: low-angle Dutch: #2 THE DECOY '"I SEE you..."' -> *FWIP!* the CAT '"...MEOW?!"' -> kid behind the bed '"...nope."'
Insert: macro: #3 ONE LITTLE LICK -> *lick.* -> '"BLEEEEH!!"'
Close-up: '"I'M NOT / EVEN SICK!!"' -> *AAAH-CHOO!!*
Twist:  medium: Mom '"OK. Then no / SNOW today."' -> *GULP!* '"I'm CURED!!"' -> *ACHOO!* Dad in a blanket '"Mm-MMM!!"'
        PLOT TWIST: DAD IS WORSE. -> kid '"Here comes / the AIRPLANE!"' -> hook loop."""
from eng3 import *
import sys, subprocess
import doodle
from doodle import INK, fl, ink
from scenes6 import pop, sparkle, shake_at
from scenes32 import label, rect_r, face
from scenes48 import label2
from scenes58 import sweat, twitch
import scenes167 as DB
import scenes172 as DS
import scenes175 as GS
import scenes13
from scenes13 import card as _card13
import life, soft3d, sketch, set3d
import hybrid3d as HY
HY.SAT = 1.0
from life import blink, spring, breathe
from set3d import mix, lin, soft_shadow

eio = DB.eio
shadows = DB.shadows
RED = hx('ff3b5c'); PINK = hx('ff5fa8'); ORANGE = hx('ff8a1f'); PURPLE = hx('8a3cff'); GREEN = hx('22b45a')
GOLD = hx('ffc93c'); WHITE = (1, 1, 1); CYAN = hx('7fe3ff'); BLUE = hx('2f6bff'); LIME = hx('b4f03c')
KIDC, MOM, DADC = DB.KIDC, DB.MOM, DB.DADC
N = 720
GND = DB.GND
KX, KG = 1330, 1458            # kid sitting in the bed (legs hidden under the blanket)
BEDT = set3d.BED[2]
MX = 985

CAPS = {'p1': [[("ONE SPOON", OUT)], [("OF MEDICINE:", PURPLE)]],
        'p2': [[("PLOT TWIST:", RED)], [("DAD IS WORSE.", ORANGE)]]}
scenes13.CAPS = CAPS
card = _card13


# ------------------------------------------------------------------ props
def spoon(ctx, x, y, a, s=1.0, full=1.0, lf=0, plane=False, L=150):
    """big silver spoon: (x, y) = the hand, bowl at the far end along angle a (0 = right). The goo stays level."""
    with HY.prop3d():
        ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
        if plane:                                       # taped-on paper wings + tail
            poly(ctx, [(50, 0), (20, -84), (58, -84), (100, 0)]); fl(ctx, hx('ffffff'), 3)
            poly(ctx, [(50, 4), (14, 78), (52, 78), (100, 4)]); fl(ctx, hx('cfe6ff'), 3)
            poly(ctx, [(-34, 0), (-56, -44), (-30, -44), (-6, 0)]); fl(ctx, RED, 3)
        rect_r(ctx, -40, -8, L, 16, 8); fl(ctx, hx('dfe4f2'), 3)
        ctx.restore()
        bx, by = x + s * L * math.cos(a), y + s * L * math.sin(a)
        ctx.save(); ctx.translate(bx, by); ctx.rotate(a); ctx.scale(s, s)
        ellipse(ctx, 0, 0, 54, 34); fl(ctx, hx('eef1fa'), 4)
        ellipse(ctx, 0, -5, 44, 23); setc(ctx, hx('9aa4c0')); ctx.fill()
        ctx.restore()
        if full > 0:
            ctx.save(); ctx.translate(bx, by - 6 * s); ctx.scale(s * full, s * full)
            j = 3 * math.sin(lf * 0.5)
            ctx.new_path(); ctx.move_to(-44, 0); ctx.curve_to(-44, -26 + j, -18, -34 - j, 2, -30); ctx.curve_to(24, -36 + j, 46, -24 - j, 44, 0)
            ctx.curve_to(36, 20, -36, 20, -44, 0); ctx.close_path(); fl(ctx, hx('8fe022'), 4)
            ellipse(ctx, -14, -16, 11, 6, -0.3); setc(ctx, (1, 1, 1, 0.75)); ctx.fill()
            d = (lf * 0.03) % 1                          # a slow drip
            ctx.new_path(); ctx.move_to(14, 14); ctx.curve_to(14, 30 + 14 * d, 18, 40 + 22 * d, 24, 40 + 22 * d); ctx.curve_to(31, 38 + 18 * d, 30, 24, 30, 12); ctx.close_path(); fl(ctx, hx('8fe022'), 3)
            ctx.restore()
    return bx, by


def hand(ctx, ch, x, y, r=24):
    ellipse(ctx, x, y, r, r); fl(ctx, ch['skin'], 4)


def fpoint(b, f_, fx, fy):
    """point on the face: fx, fy in head radii (unrotated face space, x already includes the turn)"""
    ex = ((b['eyeL'][0] + b['eyeR'][0]) / 2, (b['eyeL'][1] + b['eyeR'][1]) / 2)
    R = b['R']; v = ((ex[0] - b['head'][0]), (ex[1] - b['head'][1]))
    # eye midpoint sits at (f*0.11R, 0.12R) in face space -> recover the rotation
    a = math.atan2(v[1], v[0]) - math.atan2(0.12, f_ * 0.11)
    x, y = f_ * fx * R, fy * R
    return b['head'][0] + x * math.cos(a) - y * math.sin(a), b['head'][1] + x * math.sin(a) + y * math.cos(a)


def red_nose(ctx, b, f_, lf, drip=True):
    x, y = fpoint(b, f_, 0.15, 0.31); R = b['R']
    ellipse(ctx, x, y, R * 0.13, R * 0.11); fl(ctx, hx('ff4a4a'), 3.5)
    ellipse(ctx, x - R * 0.04, y - R * 0.04, R * 0.035, R * 0.025); setc(ctx, (1, 1, 1, 0.85)); ctx.fill()
    if drip:
        d = 0.5 + 0.5 * math.sin(lf * 0.12)
        ellipse(ctx, x + f_ * R * 0.03, y + R * (0.13 + 0.03 * d), R * 0.035, R * (0.05 + 0.03 * d)); fl(ctx, hx('a8e8ff'), 2)


def ice_bag(ctx, x, y, s=1.0, a=0.0):
    """blue checked ice bag, bottom-centre at (x, y)"""
    with HY.prop3d():
        ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
        ctx.new_path(); ctx.move_to(-70, -4); ctx.curve_to(-92, -50, -46, -78, 0, -78); ctx.curve_to(46, -78, 92, -50, 70, -4); ctx.curve_to(36, 14, -36, 14, -70, -4); ctx.close_path()
        fl(ctx, hx('5ab4ff'), 4)
        for dx, dy in ((-44, -34), (-10, -50), (28, -36), (-18, -16), (50, -20)):
            ellipse(ctx, dx, dy, 10, 8); setc(ctx, (1, 1, 1, 0.75)); ctx.fill()
        rect_r(ctx, -24, -100, 48, 28, 10); fl(ctx, hx('ffffff'), 4)
        ctx.restore()


def on_head(b, f_, d=0.93):
    return fpoint(b, f_, 0.0, -d)


def mitts(ctx, b, f_, ch, lf, u=1.0):
    """both hands clamped over the mouth (sleeves come up from the shoulders)"""
    R = b['R']; mx, my = fpoint(b, f_, 0.14, 0.52)
    for e in (-1, 1):
        sx, sy = b['head'][0] + e * R * 0.62, b['head'][1] + R * 1.22
        hx_, hy_ = lerp(sx, mx + e * R * 0.17, u), lerp(sy, my + 0.02 * R * e, u)
        ex, ey = sx + e * R * 0.3, (sy + hy_) / 2 + R * 0.12
        ctx.new_path(); ctx.move_to(sx, sy); ctx.curve_to(ex, ey, ex, ey, hx_ + e * R * 0.16, hy_ + R * 0.08)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND); setc(ctx, INK); ctx.set_line_width(R * 0.34); ctx.stroke_preserve(); setc(ctx, ch['shirt']); ctx.set_line_width(R * 0.27); ctx.stroke()
        ellipse(ctx, hx_, hy_, R * 0.23, R * 0.19, e * 0.25); fl(ctx, ch['skin'], 4)
        for q in (-1, 0, 1):
            ctx.move_to(hx_ - e * R * 0.02, hy_ + q * R * 0.075); ctx.line_to(hx_ - e * R * 0.15, hy_ + q * R * 0.07)
        ink(ctx, 2.5); ctx.stroke()


def vlines(ctx, x, y, r0, r1, a0, a1, n=4, w=8, col=WHITE):
    for k in range(n):
        a = lerp(a0, a1, k / max(1, n - 1))
        ctx.move_to(x + r0 * math.cos(a), y + r0 * math.sin(a)); ctx.line_to(x + r1 * math.cos(a), y + r1 * math.sin(a))
    setc(ctx, col); ctx.set_line_width(w); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()


def tissues_fly(ctx, x, y, u, n=12, spread=420, seed=3):
    r = random.Random(seed)
    for k in range(n):
        a = r.uniform(-math.pi, 0.3); d = spread * r.uniform(0.4, 1) * (1 - (1 - u) ** 2)
        px, py = x + d * math.cos(a), y + d * math.sin(a) + 420 * u * u
        ctx.save(); ctx.translate(px, py); ctx.rotate(u * r.uniform(-6, 6)); q = r.uniform(16, 28)
        poly(ctx, [(-q, -q * 0.7), (q * 0.2, -q), (q, -q * 0.2), (q * 0.6, q * 0.8), (-q * 0.5, q)]); fl(ctx, hx('ffffff'), 3); ctx.restore()


def cape(ctx, x, lf, hd=None, R=150):
    """Dad's yellow knitted blanket worn like a hood (drawn behind him): up over the head, down to the floor"""
    w = 5 * math.sin(lf * 0.14); hx_, hy = hd or (x, 1240)
    def path():
        ctx.new_path(); ctx.move_to(x - 178 + w, 1592); ctx.curve_to(x - 190, 1480, x - 150, 1400, hx_ - R * 1.2, hy + R * 0.5)
        ctx.curve_to(hx_ - R * 1.42, hy - R * 0.9, hx_ - R * 0.6, hy - R * 1.34, hx_, hy - R * 1.32); ctx.curve_to(hx_ + R * 0.6, hy - R * 1.34, hx_ + R * 1.42, hy - R * 0.9, hx_ + R * 1.2, hy + R * 0.5)
        ctx.curve_to(x + 150, 1400, x + 190, 1480, x + 178 + w, 1592); ctx.close_path()
    with HY.prop3d():
        path(); fl(ctx, GOLD, 5)
        ctx.save(); path(); ctx.clip()
        for k in range(12):
            yy = hy - R * 1.2 + 48 * k
            ctx.move_to(x - 260, yy); ctx.line_to(x + 260, yy)
        setc(ctx, (1, 1, 1, 0.55)); ctx.set_line_width(10); ctx.stroke(); ctx.restore()


def close_body(ctx, cx, lf, tag=True):
    """lower part of a close-up: SON on the chest, sleeve creases, the star blanket pulled up over the bottom"""
    for e in (-1, 1):
        ctx.move_to(cx + e * 190, 1270); ctx.curve_to(cx + e * 175, 1360, cx + e * 180, 1450, cx + e * 170, 1560)
    ink(ctx, 6); ctx.stroke()
    if tag:
        ctx.select_font_face("Lilita One"); ctx.set_font_size(72); e_ = ctx.text_extents("SON")
        ctx.new_path(); ctx.move_to(cx - e_.x_advance / 2, 1262); ctx.text_path("SON"); setc(ctx, INK); ctx.set_line_width(14); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke_preserve(); setc(ctx, WHITE); ctx.fill()
    with HY.prop3d():
        ctx.new_path(); ctx.move_to(-20, 1590)
        for k in range(6):
            ctx.curve_to(k * 190 + 40, 1550 + 5 * math.sin(lf * 0.1 + k), k * 190 + 120, 1550, (k + 1) * 190, 1590)
        ctx.line_to(1200, H + 30); ctx.line_to(-20, H + 30); ctx.close_path(); fl(ctx, hx('2f7bff'), 6)
        for j in range(2):
            for k in range(6):
                set3d.star(ctx, 90 + 190 * k + 95 * j, 1690 + 130 * j, 40, GOLD if (j + k) % 3 else hx('ffffff'))


def neck_scarf(ctx, b, lf):
    R = b['R']; x, y = b['head'][0], b['head'][1] + R * 0.95
    rect_r(ctx, x - R * 0.62, y - R * 0.14, R * 1.24, R * 0.32, R * 0.15); fl(ctx, hx('19a5d5'), 5)
    for k in range(-3, 4):
        ctx.move_to(x + k * R * 0.16, y - R * 0.12); ctx.line_to(x + k * R * 0.16 + 6, y + R * 0.16)
    setc(ctx, (1, 1, 1, 0.65)); ctx.set_line_width(6); ctx.stroke()


# ------------------------------------------------------------------ people
def bed_kid(ctx, lf, eye='normal', mouth='flat', p=None, x=KX, g=KG, ice=True, f_=-1, nose=True):
    q = dict(torso=5, lsh=24, lel=40, rsh=24, rel=40); q.update(p or {})
    b = DB.person(ctx, KIDC, DB.KK, x, lf, 2, eye, mouth, q, f_, g)
    if nose:
        red_nose(ctx, b, f_, lf)
    if ice:
        ix, iy = on_head(b, f_)
        ice_bag(ctx, ix, iy + 2 * math.sin(lf * 0.2), 0.95, 0.05 * math.sin(lf * 0.2))
    return b


def blanket(ctx, lf, **kw):
    with HY.prop3d():
        set3d.bed_front(ctx, lf, **kw)


def mom(ctx, lf, eye='normal', mouth='smile', p=None, x=MX, f_=1):
    return DB.person(ctx, MOM, DB.KM, x, lf, 4, eye, mouth, p, f_)


def mom_spoon(ctx, lf, eye, mouth, rsh=96, rel=8, a=-0.5, x=MX, f_=1, full=1.0, plane=False, p=None, s=1.0):
    b = mom(ctx, lf, eye, mouth, dict(dict(rsh=rsh, rel=rel) if f_ > 0 else dict(lsh=rsh, lel=rel), **(p or {})), x, f_)
    h = b['front' if f_ > 0 else 'back']          # facing left, the near-side arm is the 'back' one
    tip = spoon(ctx, h[0], h[1], a if f_ > 0 else math.pi - a, s, full, lf, plane)
    hand(ctx, MOM, *h)
    return b, tip


def room(lf, cat=True):
    return lambda c: set3d.bedroom(c, lf, cat)


def set_fg(c):     # out-of-focus toy blocks bottom-left + a lamp edge on the right
    for x, y, q, col in ((270, 1800, 190, (1, 0.45, 0.3)), (400, 1860, 170, (0.25, 0.6, 1)), (310, 1650, 150, (1, 0.8, 0.25))):
        rect_r(c, x, y, q, q, 26); c.set_source_rgba(*col, 1); c.fill()


def hyb(f, cam_, set_fn, chars, txt, **kw):
    old = DB.set_fg; DB.set_fg = set_fg
    try:
        return DB.hybrid(f, cam_, set_fn, chars, txt, **kw)
    finally:
        DB.set_fg = old


# ------------------------------------------------------------------ shot 1: hook (also the loop)
HOOKCAM = (1150, 1345, 1.13)
if 'thumb.py' in sys.argv[0]:      # characters lower + smaller so the thumbnail title stays off the faces
    HOOKCAM = (1150, 1170, 1.0)
NO1 = 50


def s1(f, lf=None):
    lf = f if lf is None else lf

    def chars(ctx):
        no = lf >= NO1
        sh = (9 * math.sin(lf * 0.95) if no else 3 * math.sin(lf * 1.7))
        k = bed_kid(ctx, lf, 'shock' if not no or lf % 24 < 18 else 'closed', 'flat', dict(head=sh, torso=-7, noarms=1), x=KX + 8)
        mitts(ctx, k, -1, KIDC, lf)
        if no:
            vlines(ctx, k['head'][0], k['head'][1], k['R'] * 1.25, k['R'] * 1.5, -0.35, 0.35, 3)
            vlines(ctx, k['head'][0], k['head'][1], k['R'] * 1.25, k['R'] * 1.5, math.pi - 0.1, math.pi + 0.5, 3)
        blanket(ctx, lf)
        shadows(ctx, [(MX, 140)])
        push = 8 * math.sin(lf * 0.5)
        mom_spoon(ctx, lf, 'glare', 'shout' if not no else 'forced', rsh=104 + 3 * math.sin(lf * 0.6), rel=10, a=-0.42, x=MX - 22 + push, p=dict(torso=9, head=3 * math.sin(lf * 0.7), lsh=-40, lel=-70))

    def txt(ctx):
        card(ctx, 'p1', f, -6 if lf == f else f - lf - 6)
        if lf < NO1:
            label2(ctx, "\"OPEN...", "WIDE!!\"", WHITE, 1 if lf == f else pop(lf, 0, 5), 140, col2=GOLD, y=1398)
        else:
            label(ctx, "\"Mm-MMM!!\"", 540, 1415, 150, PINK, -0.02, pop(lf, NO1, NO1 + 5))
    return hyb(f, (HOOKCAM[0], HOOKCAM[1], HOOKCAM[2] + 0.03 * eio(lf / 90)), room(lf), chars, txt, shake=shake_at(lf, [0], 5, 6), fg=False)


# ------------------------------------------------------------------ shot 2: wide - #1 the airplane
FLY2, OPEN2, CLAMP2, CANC2 = 8, 42, 66, 90


def s2(f):
    c = f - 90   # 0..129

    def chars(ctx):
        cl = c >= CLAMP2
        if not cl:
            o = spring(c, OPEN2, 10)
            k = bed_kid(ctx, c, 'shock' if c < 18 else 'happy', 'flat' if c < 18 else ('smile' if c < OPEN2 else 'shout'), dict(torso=lerp(-4, 9, o), head=6 * o + 5 * math.sin(c * 0.24) * (1 - o)))
        else:
            j = spring(c, CLAMP2, 8)
            k = bed_kid(ctx, c, 'smug', 'flat', dict(torso=lerp(9, -3, j), head=2 * math.sin(c * 0.2), lsh=52, lel=78, rsh=52, rel=78))
            if c < CANC2 + 4:
                GS.puffed(ctx, k, -1, c, 0.0)
                red_nose(ctx, k, -1, c)
        blanket(ctx, c)
        u = eio(clamp((c - 48) / 16)); mx = lerp(900, MX - 5, u)
        shadows(ctx, [(mx, 140)])
        if c < CLAMP2:
            w = (1 - u)
            rs = 100 + 30 * w * math.sin(c * 0.26); a = -0.45 + 0.35 * w * math.cos(c * 0.26)
            m, tip = mom_spoon(ctx, c, 'happy', 'open' if (c // 5) % 2 and c < 44 else 'grin', rsh=rs, rel=8, a=a, x=mx, plane=True, p=dict(torso=4 + 6 * u, head=4 * math.sin(c * 0.2)))
            if c > FLY2:                                      # dashed loop trail behind the plane
                ctx.save(); ctx.set_dash([20, 18], -c * 4)
                ctx.new_path(); ctx.move_to(m['front'][0] - 20, m['front'][1] - 4); ctx.curve_to(mx + 40, 1060, mx - 180, 1000, mx - 130, 940); ctx.curve_to(mx - 80, 890, mx + 10, 950, mx - 60, 1010)
                setc(ctx, (1, 1, 1, 0.9 * (1 - u))); ctx.set_line_width(9); ctx.stroke(); ctx.restore()
        else:
            j = spring(c, CLAMP2, 7); canc = c >= CANC2
            m, tip = mom_spoon(ctx, c, 'shock' if not canc else 'normal', 'open' if not canc else 'wavy', rsh=100 - 34 * spring(c, CANC2, 12), rel=8, a=-0.45 + 0.10 * math.exp(-(c - CLAMP2) * 0.1) * math.sin(c * 1.8) + 0.5 * spring(c, CANC2, 12),
                               x=MX - 5 - 22 * j, plane=True, p=dict(torso=9 - 12 * j, head=-4))
            if c < CLAMP2 + 12:
                vlines(ctx, tip[0] + 20, tip[1] - 10, 60, 110, -2.4, -0.4, 5, 10)
            if canc:
                twitch(ctx, m['head'][0] - m['R'], m['head'][1] - m['R'] * 1.1, c, 0.9)

    def txt(ctx):
        label(ctx, "#1: THE AIRPLANE", 540, 330, 96, WHITE, 0.02, pop(c, 0, 6))
        if FLY2 <= c < CLAMP2 - 6:
            label2(ctx, "\"Here comes", "the AIRPLANE!\"", WHITE, pop(c, FLY2, FLY2 + 5), 124, col2=CYAN, y=1398)
        elif CLAMP2 <= c < CANC2:
            label(ctx, "*CLAMP!*", 540, 1415, 160, ORANGE, 0.03, pop(c, CLAMP2, CLAMP2 + 4))
        elif c >= CANC2:
            label2(ctx, "\"Flight...", "CANCELLED.\"", WHITE, pop(c, CANC2, CANC2 + 5), 132, col2=GOLD, y=1398)
    return hyb(f, (1120, 1345, 1.06 + 0.05 * eio(c / 130)), room(c), chars, txt, shake=shake_at(c, [CLAMP2], 5, 6))


# ------------------------------------------------------------------ shot 3: low-angle Dutch - #2 the decoy
SEE3, FWIP3, MEOW3, NOPE3 = 8, 44, 54, 92


def s3(f):
    c = f - 220   # 0..129

    def chars(ctx):
        pulled = spring(c, FWIP3, 8)
        if c >= NOPE3 - 4:          # the kid's head rises behind the bed
            up = spring(c, NOPE3, 10) * (1 - spring(c, 122, 10))
            ctx.save(); ctx.rectangle(-500, -500, 4000, BEDT - 6 + 500); ctx.clip()
            k = bed_kid(ctx, c, 'smug' if (c // 6) % 4 else 'normal', 'flat' if not NOPE3 <= c < NOPE3 + 14 or (c // 4) % 2 else 'open', dict(torso=0, head=-4), x=1415, g=KG + 300 - 190 * up, ice=False)
            ctx.restore()
        if c < FWIP3:
            blanket(ctx, c, lump=1 + 0.03 * math.sin(c * 0.7), lumpx=1255)
            ice_bag(ctx, 1255 + 2 * math.sin(c * 0.9), BEDT - 200, 1.0, 0.1 * math.sin(c * 0.35))
            for j in range(3):      # little breathing puffs: somebody is under there
                u = (c * 0.025 + j / 3) % 1
                ellipse(ctx, 1110 - 50 * u, BEDT - 150 - 60 * u, 8 + 10 * u, 8 + 10 * u); setc(ctx, (1, 1, 1, 0.7 * (1 - u))); ctx.fill()
        else:
            blanket(ctx, c, pulled=pulled)
            hop = 46 * math.exp(-(c - FWIP3) * 0.16) * abs(math.sin((c - FWIP3) * 0.4))
            DS.cat(ctx, 1240, BEDT + 10 - hop, 1.35, c, 1.0, 1.0 if MEOW3 <= c < MEOW3 + 26 else 0.45, -1)
            ice_bag(ctx, 1240 - 72 * 1.35, BEDT - 148 - hop * 1.4, 0.72, -0.12)
        see = c < FWIP3
        mx = lerp(850, 900, eio(clamp(c / 20)))
        shadows(ctx, [(mx, 140)])
        if see:
            m, tip = mom_spoon(ctx, c, 'smug', 'grin' if (c // 5) % 2 or c > 34 else 'open', rsh=60, rel=70, a=-1.2, x=mx, p=dict(torso=10, head=6, lsh=40, lel=50))
        else:
            m, tip = mom_spoon(ctx, c, 'shock', 'open' if c < MEOW3 + 10 else 'wavy', rsh=64, rel=70, a=-1.2, x=mx - 40 * pulled, p=dict(torso=lerp(10, -9, pulled), head=-3, lsh=70, lel=20))
            if c < FWIP3 + 12:
                vlines(ctx, 1240, BEDT - 90, 150, 240, -2.9, -0.3, 6, 10)

    def txt(ctx):
        label(ctx, "#2: THE DECOY", 540, 330, 96, WHITE, -0.02, pop(c, 0, 6))
        if SEE3 <= c < FWIP3:
            label(ctx, "\"I SEE you...\"", 540, 1415, 140, WHITE, -0.02, pop(c, SEE3, SEE3 + 5))
        elif FWIP3 <= c < MEOW3:
            label(ctx, "*FWIP!*", 540, 1415, 160, CYAN, 0.03, pop(c, FWIP3, FWIP3 + 4))
        elif MEOW3 <= c < NOPE3 - 6:
            label(ctx, "\"...MEOW?!\"", 540, 1415, 150, ORANGE, -0.02, pop(c, MEOW3, MEOW3 + 5))
        elif c >= NOPE3:
            label(ctx, "\"...nope.\"", 540, 1415, 140, PINK, 0.02, pop(c, NOPE3, NOPE3 + 5))
    return hyb(f, (1110, 1345, 1.08 + 0.04 * c / 130), room(c, False), chars, txt, rot=-4, sy=H / 2 + 40, shake=shake_at(c, [FWIP3], 7, 8), fg=False)


# ------------------------------------------------------------------ shot 4: macro insert - one little lick
TONG4, LICK4, BLEH4 = 14, 36, 48


def s4(f):
    c = f - 350   # 0..79

    def txt(ctx):
        old = (soft3d.ON[0], sketch.ON[0]); soft3d.ON[0], sketch.ON[0] = False, True
        bl = c >= BLEH4
        sx, sy = 345, 1060 + 3 * math.sin(c * 0.3)            # spoon bowl centre
        cx, cy, Rt = 800 + (70 * spring(c, BLEH4, 8)) + (6 * math.sin(c * 2.3) if bl else 0), 960, 190
        # kid's shoulder + face on the right
        ctx.new_path(); ctx.move_to(cx - 200, H + 20); ctx.curve_to(cx - 230, 1350, cx - 190, 1160, cx - 40, 1110); ctx.line_to(cx + 80, 1110)
        ctx.curve_to(cx + 260, 1160, cx + 320, 1350, cx + 330, H + 20); ctx.close_path(); fl(ctx, KIDC['shirt'], 8); close_body(ctx, cx + 30, c)
        ctx.save(); ctx.rectangle(0, 0, W, cy + Rt * 0.9); ctx.clip()
        face(ctx, KIDC, P(eye='shock' if c < TONG4 else ('normal' if not bl else 'closed'), mouth='flat' if c < TONG4 else 'open', head=0), cx, cy, Rt, 0.12 * spring(c, BLEH4, 8), -1)
        ctx.restore()
        nx, ny = cx - 0.15 * Rt, cy + 0.31 * Rt
        ellipse(ctx, nx, ny, 25, 21); fl(ctx, hx('ff4a4a'), 5); ellipse(ctx, nx - 8, ny - 8, 7, 5); setc(ctx, WHITE); ctx.fill()
        # giant spoon + Mom's hand from the lower left
        with HY.prop3d():
            ctx.save(); ctx.translate(sx, sy + 20); ctx.rotate(-0.5)
            rect_r(ctx, -640, -24, 520, 48, 24); fl(ctx, hx('dfe4f2'), 5)
            ctx.restore()
            ellipse(ctx, sx, sy + 26, 190, 104, -0.1); fl(ctx, hx('eef1fa'), 6)
            ellipse(ctx, sx, sy + 4, 168, 76, -0.1); fl(ctx, hx('a6b0ca'), 3)
            j = 6 * math.sin(c * 0.3)
            ctx.new_path(); ctx.move_to(sx - 158, sy + 8); ctx.curve_to(sx - 156, sy - 64 + j, sx - 70, sy - 84 - j, sx - 10, sy - 76); ctx.curve_to(sx + 60, sy - 96 + j, sx + 150, sy - 70 - j, sx + 158, sy - 4)
            ctx.curve_to(sx + 120, sy + 66, sx - 120, sy + 70, sx - 158, sy + 8); ctx.close_path(); fl(ctx, hx('8fe022'), 6)
            for k_ in range(5):        # slow bubbles
                u = (c * 0.022 + k_ * 0.21) % 1; bx = sx - 110 + 52 * k_
                q = 10 + 20 * u
                if u < 0.88:
                    ellipse(ctx, bx, sy - 40 - 26 * u, q, q); fl(ctx, hx('c4ff6a'), 4); ellipse(ctx, bx - q * 0.3, sy - 46 - 26 * u, q * 0.25, q * 0.2); setc(ctx, WHITE); ctx.fill()
            ctx.new_path(); ctx.move_to(-40, 1250); ctx.line_to(96, 1262); ctx.line_to(150, 1370); ctx.line_to(-40, 1520); ctx.close_path(); fl(ctx, MOM['shirt'], 5)
            ellipse(ctx, 130, 1290, 74, 68); fl(ctx, MOM['skin'], 5)
            for q_ in range(3):
                rect_r(ctx, 120 + 10 * q_, 1236 + 34 * q_, 88, 32, 15); fl(ctx, MOM['skin'], 4)
        # the tongue: creeps out, touches the goo, recoils into a curl
        mx, my = cx - 0.14 * Rt, cy + 0.52 * Rt
        r = eio(clamp((c - TONG4) / (LICK4 - TONG4)))
        tx, ty = lerp(mx - 10, sx + 92, r), lerp(my + 4, sy - 44, r)
        if bl:
            j = spring(c, BLEH4, 8); w = 12 * math.sin(c * 1.9)
            tx, ty = lerp(sx + 92, mx - 34, j) + w, lerp(sy - 44, my + 150, j)
        if c >= TONG4:
            ctx.new_path(); ctx.move_to(mx, my); ctx.curve_to(mx - 50, my + (40 if not bl else 10), (mx + tx) / 2, ty + (44 if not bl else -60), tx, ty)
            ctx.set_line_cap(cairo.LINE_CAP_ROUND); setc(ctx, INK); ctx.set_line_width(66); ctx.stroke_preserve(); setc(ctx, hx('ff7f95')); ctx.set_line_width(54); ctx.stroke_preserve()
            setc(ctx, hx('e85a78')); ctx.set_line_width(6); ctx.stroke()
            if c >= LICK4:
                ellipse(ctx, tx, ty, 24, 20); fl(ctx, hx('8fe022'), 4)
        for k_ in range(3):            # stink wiggles
            u = (c * 0.018 + k_ / 3) % 1; x0 = sx - 90 + 80 * k_; y0 = sy - 130 - 150 * u
            ctx.new_path(); ctx.move_to(x0, y0); ctx.curve_to(x0 + 34, y0 - 28, x0 - 34, y0 - 56, x0, y0 - 84)
            setc(ctx, (0.5, 0.85, 0.15, 0.85 * math.sin(math.pi * u))); ctx.set_line_width(12); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
        soft3d.ON[0], sketch.ON[0] = old
        label(ctx, "#3: ONE LITTLE LICK", 540, 330, 96, WHITE, 0.02, pop(c, 0, 6))
        if LICK4 <= c < BLEH4:
            label(ctx, "*lick.*", 540, 1415, 120, WHITE, -0.02, pop(c, LICK4, LICK4 + 4))
        elif bl:
            label(ctx, "\"BLEEEEH!!\"", 540, 1415, 160, LIME, 0.03, pop(c, BLEH4, BLEH4 + 4))
    return hyb(f, (1150, 1150, 1.8), room(c), lambda ctx: None, txt, fg=False, blur_bg=14, shake=0)


# ------------------------------------------------------------------ shot 5: close-up - "I'm not even sick" -> achoo
CHOO5 = 38


def s5(f):
    c = f - 430   # 0..67

    def txt(ctx):
        old = (soft3d.ON[0], sketch.ON[0]); soft3d.ON[0], sketch.ON[0] = False, True
        ch = c >= CHOO5; wind = clamp((c - CHOO5 + 8) / 8) if not ch else 0
        jx = 8 * math.sin(c * 2.6) * math.exp(-(c - CHOO5) * 0.08) if ch else 2 * math.sin(c * 1.3)
        cx, cy, Rt = 550 + jx, 980 - 34 * wind + (46 * math.exp(-(c - CHOO5) * 0.12) if ch else 0), 200
        ctx.new_path(); ctx.move_to(cx - 310, H + 20); ctx.curve_to(cx - 320, 1400, cx - 270, 1180, cx - 60, 1130); ctx.line_to(cx + 60, 1130)
        ctx.curve_to(cx + 270, 1180, cx + 320, 1400, cx + 310, H + 20); ctx.close_path(); fl(ctx, KIDC['shirt'], 8); close_body(ctx, cx, c)
        if ch:
            tissues_fly(ctx, cx, cy + 60, clamp((c - CHOO5) / 28), 18, 760)
        ctx.save(); ctx.rectangle(0, 0, W, cy + Rt * 0.9); ctx.clip()
        eye = 'glare' if c < CHOO5 - 8 else 'closed'
        mouth = ('shout' if (c // 5) % 3 else 'forced') if c < CHOO5 - 8 else ('open' if not ch else 'shout')
        face(ctx, KIDC, P(eye=eye, mouth=mouth, head=0), cx, cy, Rt, 0.03 * math.sin(c * 0.6), -1)
        ctx.restore()
        nx, ny = cx - 0.15 * Rt, cy + 0.31 * Rt
        q = 1 + 0.5 * wind
        ellipse(ctx, nx, ny, 27 * q, 23 * q); fl(ctx, hx('ff4a4a'), 5); ellipse(ctx, nx - 9, ny - 9, 8, 5); setc(ctx, WHITE); ctx.fill()
        fly = (c - CHOO5) / 22 if ch else 0
        ice_bag(ctx, cx + 120 * fly, cy - Rt * 0.92 - 900 * fly + 250 * fly * fly, 1.6, 0.04 * math.sin(c * 0.4) + 2.2 * fly)
        if ch:
            u = clamp((c - CHOO5) / 26)
            for k in range(7):
                a = math.pi * 0.5 + (k - 3) * 0.3; r0 = 60 + 300 * u
                ctx.move_to(nx + r0 * math.cos(a), ny + 60 + r0 * math.sin(a)); ctx.line_to(nx + (r0 + 120) * math.cos(a), ny + 60 + (r0 + 120) * math.sin(a))
            setc(ctx, (1, 1, 1, 0.9 * (1 - u))); ctx.set_line_width(14); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
        soft3d.ON[0], sketch.ON[0] = old
        if c < CHOO5 - 6:
            label2(ctx, "\"I'M NOT", "EVEN SICK!!\"", WHITE, pop(c, 2, 7), 136, col2=GOLD, y=1420)
        elif ch:
            label(ctx, "*AAAH-CHOO!!*", 540, 1415, 160, CYAN, -0.03, pop(c, CHOO5, CHOO5 + 4))
    return hyb(f, (1250, 1180, 1.8), room(c), lambda ctx: None, txt, fg=False, blur_bg=14, shake=shake_at(c, [CHOO5], 10, 12))


# ------------------------------------------------------------------ shot 6: one sentence -> twist
SAY6, SNAP6, GULP6, CURE6, CHOO6, DAD6, TW6, HOP6, PLANE6 = 4, 34, 46, 60, 90, 92, 106, 136, 144


def s6(f):
    c = f - 498   # 0..181
    DX = 700

    def chars(ctx):
        dad_on = c >= DAD6; landed = c >= HOP6 + 10
        # ---- kid
        if c < GULP6:
            sn = c >= SNAP6
            k = bed_kid(ctx, c, 'smug' if not sn else 'shock', 'flat' if not sn else 'open', dict(head=-8 if not sn else 3, torso=-5 if not sn else 6, lsh=52 if not sn else 20, lel=78 if not sn else 20, rsh=52 if not sn else 20, rel=78 if not sn else 20))
        elif c < CURE6:
            j = spring(c, GULP6, 7)
            k = bed_kid(ctx, c, 'closed', 'flat', dict(torso=lerp(6, 24, j), head=6), x=KX - 26 * j)
            GS.puffed(ctx, k, -1, c, 0.1); red_nose(ctx, k, -1, c)
        elif c < HOP6:
            b_ = abs(math.sin((c - CURE6) * 0.2)) if c < CHOO6 else 0
            look = c >= CHOO6 + 4
            k = bed_kid(ctx, c, 'happy' if not look else 'shock', 'grin' if not look else 'open', dict(torso=0, head=-4, lsh=lerp(24, 150, spring(c, CURE6, 8)) if not look else 24, rsh=lerp(24, 150, spring(c, CURE6, 8)) if not look else 24, lel=10, rel=10), g=KG - 60 - 46 * b_, ice=False)
            if not look:
                DB.sparkle_eyes(ctx, k, c, 3)
        blanket(ctx, c)
        # ---- Mom
        shadows(ctx, ([(DX, 150)] if dad_on else []) + ([(945, 110)] if landed else []))
        mx = lerp(lerp(MX - 12, 1095, eio(clamp((c - DAD6 + 4) / 12))), 1185, eio(clamp((c - HOP6 + 8) / 12)))
        shadows(ctx, [(mx, 140)])
        if c < GULP6:
            t = SAY6 <= c < 32 and (c // 5) % 2
            mom_spoon(ctx, c, 'smug', 'open' if t else 'smile', rsh=70, rel=30, a=-0.7, x=mx, p=dict(torso=-3, head=3 * math.sin(c * 0.2), lsh=30, lel=-110))
        elif c < CHOO6 + 3:
            j = spring(c, GULP6, 7)
            mom_spoon(ctx, c, 'shock', 'open' if c < CURE6 else 'smile', rsh=lerp(70, 98, j), rel=8, a=-0.42, x=mx, full=0, p=dict(torso=3))
        elif c < HOP6 - 4:
            mom_spoon(ctx, c, 'normal' if c < TW6 else 'glare', 'flat', rsh=62, rel=62, a=-1.25, x=mx, f_=-1, full=spring(c, TW6 - 4, 8) if c >= TW6 - 4 else 0, p=dict(head=4))
        else:
            mom(ctx, c, 'smug', 'grin', dict(lsh=54, lel=-118, rsh=54, rel=-118, head=3 * math.sin(c * 0.25)), x=mx, f_=-1)
        # ---- Dad in his blanket
        if dad_on:
            dx = lerp(330, DX, spring(c, DAD6, 10)); tw = c >= TW6
            hop = 0
            if c < CHOO6 + 26:
                tissues_fly(ctx, dx + 40, 1290, clamp((c - CHOO6) / 26), 12, 420, 8)
            sh_ = 9 * math.sin(c * 0.95) if tw else 6
            q = dict(torso=16 * math.exp(-(c - DAD6) * 0.15), head=6) if not tw else dict(head=sh_, torso=-7, noarms=1)
            px_ = dx - (14 * spring(c, TW6, 8) if tw else 0)
            hd = DB.dad(ctx, c, 'closed', 'flat', q, x=px_, f_=1)      # measured first, so the hood follows his head
            cape(ctx, px_, c, hd['head'], hd['R'])
            if not tw:
                d = DB.dad(ctx, c, 'closed', 'shout' if c < CHOO6 + 12 else 'wavy', dict(torso=16 * math.exp(-(c - DAD6) * 0.15), head=6), x=dx, f_=1)
                neck_scarf(ctx, d, c); red_nose(ctx, d, 1, c)
            else:
                sh = 9 * math.sin(c * 0.95)
                d = DB.dad(ctx, c, 'shock', 'flat', dict(head=sh, torso=-7, noarms=1), x=dx - 14 * spring(c, TW6, 8), f_=1)
                neck_scarf(ctx, d, c); red_nose(ctx, d, 1, c); mitts(ctx, d, 1, DADC, c)
                vlines(ctx, d['head'][0], d['head'][1], d['R'] * 1.22, d['R'] * 1.42, math.pi - 0.3, math.pi + 0.4, 3)
        # ---- kid hops down and takes over the spoon
        if c >= HOP6:
            u = clamp((c - HOP6) / 10); kx = lerp(KX, 950, eio(u)); ky = lerp(KG - 60, GND, u * u) - 190 * math.sin(math.pi * u)
            rs = 98 + 10 * math.sin(c * 0.4)
            k = DB.person(ctx, KIDC, DB.KK, kx, c, 2, 'happy', 'grin' if (c // 5) % 2 and c < 176 else 'open', dict(lsh=rs, lel=8, torso=7, head=3 * math.sin(c * 0.3)), -1, ky)
            red_nose(ctx, k, -1, c, False)
            h = k['back']
            spoon(ctx, h[0], h[1], math.pi + 0.5 - 0.12 * math.sin(c * 0.4), 0.92, 1.0, c, True, 130); hand(ctx, KIDC, h[0], h[1], 21)

    def txt(ctx):
        if SAY6 <= c < GULP6:
            label2(ctx, "\"OK. Then no", "SNOW today.\"", WHITE, pop(c, SAY6, SAY6 + 5), 130, col2=CYAN, y=1398)
        elif GULP6 <= c < CURE6:
            label(ctx, "*GULP!*", 540, 1415, 170, LIME, 0.03, pop(c, GULP6, GULP6 + 4))
        elif CURE6 <= c < CHOO6:
            label(ctx, "\"I'm CURED!!\"", 540, 1415, 150, GOLD, -0.02, pop(c, CURE6, CURE6 + 5))
        elif CHOO6 <= c < TW6:
            label(ctx, "*ACHOOO!!*", 540, 1415, 160, CYAN, 0.03, pop(c, CHOO6, CHOO6 + 4))
        elif TW6 <= c < PLANE6 - 4:
            label(ctx, "\"Mm-MMM!!\"", 540, 1415, 150, PINK, -0.02, pop(c, TW6, TW6 + 5))
        elif c >= PLANE6:
            label2(ctx, "\"Here comes", "the AIRPLANE!\"", WHITE, pop(c, PLANE6, PLANE6 + 5), 124, col2=CYAN, y=1398)
        if c >= TW6 + 4:
            card(ctx, 'p2', f, 498 + TW6 + 4)
    zt = eio(clamp((c - CHOO6 + 3) / 14))
    return hyb(f, (lerp(1160, 915, zt), 1345, 1.14 - 0.07 * zt + 0.03 * eio(c / 180)), room(c), chars, txt, shake=shake_at(c, [GULP6, CHOO6, HOP6 + 10], 6, 7), fg=False)


def s_loop(f):
    return s1(f, f - 680 + 2)


SHOTS = [(0, s1), (90, s2), (220, s3), (350, s4), (430, s5), (498, s6), (680, s_loop)]
CUTS = [90, 220, 350, 430, 498, 680]


def render1(f):
    scenes13.CAPS = CAPS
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
                        "-i", "out/one_spoon_audio.wav", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest",
                        "-movflags", "+faststart", out], check=True)
