"""'HIS HEARING' (candy_hearing). Original, general-audience comedy short, 24 s, HYBRID look, TWO rooms in one story:
3D living room + couch (set3d.living / couch) and 3D kitchen (set3d.kitchen). NEW props: red megaphone with wind-blown
hair, big brass GONG on a wooden frame, handheld game, wrapped candy, growing super-ear, tower of dirty dishes,
Dad with a pile of snow on his head + a snow shovel.
Shape (02:00 UTC slot winners, 14 days: Batteries / Mom's drawer 2214, ask Dad 1335, Santa works on Dad 1223):
grown-up tries 3x, escalating (each time the kid has a deadpan reply) -> ONE tiny move works -> twist: Dad is the same ->
callback: both go 'deaf' again -> loop.
Hook:   medium: Mom blasts a megaphone into the kid's ear, his hair blown sideways, he keeps playing '"CAN YOU / HEAR ME?!"'
        -> '"...Is it windy?"' + caption 'HIS HEARING WHEN / MOM CALLS HIM:'
Beat 1: wide: #1 JUST ASKING '"Dinner's / READY!"' -> *pew pew* -> *KNOCK KNOCK* on his head -> '"...Come in!"'
Beat 2: low-angle Dutch: #2 THE GONG -> *BOOOONG!!* (cat launches) -> '"...Bless you."'
Insert: macro (kitchen): Mom's hands twist ONE candy '*crinkle.*' + card 'HIS HEARING WHEN / MOM OPENS CANDY:'
Close-up: the ear grows, *ZING!* '"...CANDY?!"'
Twist:  kitchen medium: *ZOOOM!* kid '"WHAT ARE / YOU EATING?!"' -> *CRASH!* Dad, snow on his head '"I HEARD / CANDY!!"'
        PLOT TWIST: DAD HEARD IT TOO. -> Mom '"Great! Who's / doing DISHES?"' -> both '"...Is it windy?"' -> hook loop."""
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
GOLD = hx('ffc93c'); WHITE = (1, 1, 1); CYAN = hx('7fe3ff'); BLUE = hx('2f6bff'); TEAL = hx('19b5a5')
KIDC, MOM, DADC = DB.KIDC, DB.MOM, DB.DADC
N = 720
GND = DB.GND
SEAT, HIPY = DS.SEAT, DS.HIPY
KX = 1110                      # where the kid sits
MX = 740                       # Mom next to the couch

CAPS = {'p1': [[("HIS HEARING WHEN", OUT)], [("MOM CALLS HIM:", PURPLE)]],
        'p2': [[("HIS HEARING WHEN", OUT)], [("MOM OPENS CANDY:", PINK)]],
        'p3': [[("PLOT TWIST:", RED)], [("DAD HEARD", OUT)], [("IT TOO.", ORANGE)]]}
scenes13.CAPS = CAPS
card = _card13


# ------------------------------------------------------------------ props
def handheld(ctx, x, y, lf, s=1.0, a=0.0):
    """little teal game console, screen flickering"""
    with HY.prop3d():
        ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
        rect_r(ctx, -70, -38, 140, 76, 26); fl(ctx, TEAL, 4)
        rect_r(ctx, -38, -28, 76, 56, 6); fl(ctx, hx('20304a'), 3)
        c = (hx('7fe3ff'), hx('ffe36a'), hx('ff8ab8'))[int(lf / 5) % 3]
        ellipse(ctx, -18 + (lf * 3) % 40, 8 * math.sin(lf * 0.5), 8, 8); setc(ctx, c); ctx.fill()
        ellipse(ctx, 22, -10, 6, 6); setc(ctx, hx('ff5a6a')); ctx.fill()
        ellipse(ctx, -54, 0, 9, 9); fl(ctx, hx('2a2a3a'), 2); ellipse(ctx, 54, -8, 7, 7); fl(ctx, RED, 2); ellipse(ctx, 54, 12, 7, 7); fl(ctx, GOLD, 2)
        ctx.restore()


def megaphone(ctx, x, y, a=0.0, s=1.0):
    """(x, y) = mouthpiece, pointing right"""
    with HY.prop3d():
        ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
        rect_r(ctx, -8, -20, 40, 40, 8); fl(ctx, hx('f4f4ff'), 4)
        rect_r(ctx, 46, 22, 22, 56, 8); fl(ctx, hx('3a3a4a'), 4)
        poly(ctx, [(28, -24), (150, -78), (150, 78), (28, 24)]); fl(ctx, RED, 4)
        poly(ctx, [(120, -65), (150, -78), (150, 78), (120, 65)]); fl(ctx, WHITE, 4)
        ellipse(ctx, 152, 0, 24, 80); fl(ctx, hx('8a1030'), 4)
        ellipse(ctx, 150, 0, 12, 34); fl(ctx, hx('ffd0da'), 3)
        ctx.restore()


def waves(ctx, x, y, lf, a=0.9, n=4, col=WHITE, span=0.55, step=62, r0=40):
    for j in range(n):
        u = ((lf * 0.07 + j / n) % 1)
        r = r0 + step * n * u
        ctx.new_path(); ctx.arc(x, y, r, -span, span); setc(ctx, col + (a * (1 - u),)); ctx.set_line_width(12 * (1 - 0.5 * u)); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()


def candy(ctx, x, y, r, a=0.0, open_=0.0):
    """round swirl candy in a pink + gold wrapper with twisted ends; open_ untwists the right end"""
    with HY.prop3d():
        ctx.save(); ctx.translate(x, y); ctx.rotate(a)
        for e in (-1, 1):
            w = 1 + (0.5 * open_ if e > 0 else 0)
            for k in (-1, 0, 1):
                poly(ctx, [(e * r * 0.8, r * 0.1 * k), (e * r * (1.9 * w), r * (0.62 * k - 0.25)), (e * r * (2.0 * w), r * (0.62 * k + 0.25))]); fl(ctx, PINK if k else GOLD, max(2, r * 0.04))
        ellipse(ctx, 0, 0, r, r * 0.86); fl(ctx, PINK, max(2, r * 0.05))
        ctx.save(); ellipse(ctx, 0, 0, r * 0.96, r * 0.82); ctx.clip()
        for k in (-2, -1, 0, 1, 2):
            ctx.move_to(r * (0.45 * k - 0.35), -r); ctx.curve_to(r * (0.45 * k + 0.1), -r * 0.3, r * (0.45 * k - 0.1), r * 0.3, r * (0.45 * k + 0.35), r)
        setc(ctx, GOLD); ctx.set_line_width(r * 0.16); ctx.stroke()
        ctx.restore()
        ellipse(ctx, -r * 0.35, -r * 0.4, r * 0.24, r * 0.13, -0.5); setc(ctx, (1, 1, 1, 0.8)); ctx.fill()
        ctx.restore()


GX, GY = 560, 1270             # gong centre


def gong(ctx, lf, hit=0.0):
    """brass gong hanging in a red wooden frame; hit = vibration amount 0..1"""
    with HY.prop3d():
        bot = GND + 6
        for e in (-1, 1):
            rect_r(ctx, GX + e * 190 - 18, GY - 230, 36, bot - GY + 230, 10); fl(ctx, hx('c8402e'), 4)
            rect_r(ctx, GX + e * 190 - 60, bot - 26, 120, 30, 10); fl(ctx, hx('9a2c20'), 4)
        rect_r(ctx, GX - 240, GY - 262, 480, 42, 14); fl(ctx, hx('e0523a'), 4)
        j = hit * 14 * math.sin(lf * 2.6)
        for e in (-1, 1):
            ctx.move_to(GX + e * 70, GY - 222); ctx.line_to(GX + e * 70 + j, GY - 120)
        setc(ctx, hx('6a3a1c')); ctx.set_line_width(9); ctx.stroke()
        for q in (1, 0) if hit > 0.15 else (0,):
            ellipse(ctx, GX + j * (1 - 2.2 * q), GY, 160, 160)
            if q:
                setc(ctx, hx('ffd86a') + (0.45,)); ctx.fill()
            else:
                fl(ctx, hx('f0b030'), 5)
        for r, c in ((136, 'ffd466'), (64, 'd98f1c'), (46, 'ffe08a')):
            ellipse(ctx, GX + j, GY, r, r); fl(ctx, hx(c), 3)


def mallet(ctx, x, y, a):
    with HY.prop3d():
        ctx.save(); ctx.translate(x, y); ctx.rotate(a)
        rect_r(ctx, -8, -130, 16, 160, 8); fl(ctx, hx('c98a52'), 4)
        ellipse(ctx, 0, -142, 44, 38); fl(ctx, hx('fff1dc'), 4)
        ctx.restore()


def dishes(ctx, x, y, lf, n=10, cup=True):
    """wobbling tower of dirty dishes, bottom-centre at (x, y)"""
    cols = (hx('ffffff'), hx('8fd0ff'), hx('ffb3d1'), hx('ffffff'), hx('ffe38a'), hx('a8f0c8'))
    for k in range(n):
        yy = y - 10 - 19 * k; xx = x + 1.2 * k * math.sin(lf * 0.12 + k * 0.5) + (6 if k % 3 == 1 else -4)
        ellipse(ctx, xx, yy, 84 - 3 * (k % 3), 17); fl(ctx, cols[k % 6], 3)
        ellipse(ctx, xx, yy - 4, 58, 9); setc(ctx, (0.6, 0.5, 0.65, 0.28)); ctx.fill()
    if not cup:
        return
    ty = y - 10 - 19 * n
    xx = x + 12 * math.sin(lf * 0.12 + 5)
    rect_r(ctx, xx - 34, ty - 58, 60, 62, 12); fl(ctx, hx('ff8a5a'), 3)
    ctx.move_to(xx + 8, ty - 50); ctx.line_to(xx + 50, ty - 104); setc(ctx, hx('b8c0d0')); ctx.set_line_width(9); ctx.stroke()
    ellipse(ctx, xx + 54, ty - 110, 15, 20, 0.6); fl(ctx, hx('d8dcea'), 3)


def windhair(ctx, b, lf, u=1.0):
    """long strands of the kid's hair streaming to the right (blown by the megaphone)"""
    hx_, hy = b['head']; R = b['R']
    for k in range(8):
        a = -1.25 + 0.2 * k
        x0, y0 = hx_ + R * 0.8 * math.cos(a), hy + R * 0.98 * math.sin(a)
        L = R * (1.25 - 0.09 * abs(k - 3) + 0.12 * (k % 2)) * u; w = 10 * math.sin(lf * 1.3 + k * 1.1)
        ctx.new_path(); ctx.move_to(x0 - 24, y0 - 24); ctx.curve_to(x0 + L * 0.4, y0 - 34 + w, x0 + L * 0.8, y0 - 12 - w, x0 + L * 1.15, y0 - 18 + w * 1.6)
        ctx.curve_to(x0 + L * 0.8, y0 + 14 - w, x0 + L * 0.4, y0 + 18, x0 - 30, y0 + 34); ctx.close_path(); fl(ctx, KIDC['hair'], 5)


# ------------------------------------------------------------------ people
PLAY = dict(rsh=44, rel=52, lsh=34, lel=62)


def kid_play(ctx, lf, eye='smug', mouth='flat', p=None, x=KX, wind=0.0, f_=-1):
    q = dict(PLAY); q['rel'] = 52 + 4 * math.sin(lf * 0.9); q['head'] = 5 + 2 * math.sin(lf * 0.15); q.update(p or {})
    b = DS.kid_sit(ctx, lf, eye, mouth, q, x=x, f_=f_)
    if wind > 0:
        windhair(ctx, b, lf, wind)
        b = DS.kid_sit(ctx, lf, eye, mouth, q, x=x, f_=f_)
    mx, my = (b['front'][0] + b['back'][0]) / 2, (b['front'][1] + b['back'][1]) / 2
    handheld(ctx, mx, my - 4, lf, 0.95, -0.1 + 0.05 * math.sin(lf * 0.8))
    return b


def mom(ctx, lf, eye='normal', mouth='smile', p=None, x=MX, f_=1):
    return DB.person(ctx, MOM, DB.KM, x, lf, 4, eye, mouth, p, f_)


def room(lf, cat=True):
    return DS.room(lf, cat)


def kitchen(lf):
    def fn(c):
        set3d.kitchen(c, lf)
        dishes(c, 985, 1250, lf)
    return fn


# ------------------------------------------------------------------ shot 1: hook (also the loop)
HOOKCAM = (965, 1290, 1.04)
WINDY1 = 56


def s1(f, lf=None):
    lf = f if lf is None else lf

    def chars(ctx):
        on = lf < WINDY1
        k = kid_play(ctx, lf, 'smug' if on or (lf // 6) % 5 else 'normal', 'flat' if on or (lf // 5) % 2 else 'open',
                     dict(head=(-8 + 3 * math.sin(lf * 1.9)) if on else 4, torso=-10 if on else -4), x=KX + (3 * math.sin(lf * 2.4) if on else 0), wind=1.0 if on else max(0, 1 - spring(lf, WINDY1, 8)))
        shadows(ctx, [(MX, 140)])
        if on:
            m = mom(ctx, lf, 'glare', 'shout', dict(rsh=66, rel=62, lsh=-50 + 6 * math.sin(lf * 0.8), lel=-40, torso=9 + 2 * math.sin(lf * 0.7), head=3 * math.sin(lf * 1.2)), x=MX - 60 + 2 * math.sin(lf * 2.1))
        else:
            m = mom(ctx, lf, 'shock', 'open', dict(rsh=40, rel=40, head=-6, torso=-4), x=MX - 60)
        hx_, hy = m['head']; R = m['R']
        if on:
            mx, my = hx_ + R * 0.42, hy + R * 0.5
            megaphone(ctx, mx, my, 0.02 * math.sin(lf * 1.7), 1.0)
            ellipse(ctx, mx + 56, my + 46, 24, 24); fl(ctx, MOM['skin'], 4)
            waves(ctx, mx + 170, my, lf)
        else:
            megaphone(ctx, m['front'][0] - 30, m['front'][1] - 30, 0.75, 0.8)
            ellipse(ctx, m['front'][0], m['front'][1], 22, 22); fl(ctx, MOM['skin'], 4)

    def txt(ctx):
        card(ctx, 'p1', f, -6 if lf == f else f - lf - 6)
        if lf < WINDY1:
            label2(ctx, "\"CAN YOU", "HEAR ME?!\"", WHITE, 1 if lf == f else pop(lf, 0, 5), 136, col2=GOLD, y=1430)
        else:
            label(ctx, "\"...Is it windy?\"", 540, 1430, 128, CYAN, -0.02, pop(lf, WINDY1, WINDY1 + 5))
    return DB.hybrid(f, (HOOKCAM[0], HOOKCAM[1], HOOKCAM[2] + 0.03 * eio(lf / 90)), room(lf), chars, txt, shake=shake_at(lf, [0], 5, 6) + (2.2 if lf < WINDY1 else 0))


# ------------------------------------------------------------------ shot 2: wide - #1 just asking
CALL2, PEW2, KNOCK2, COME2 = 8, 42, 68, 96


def s2(f):
    c = f - 90   # 0..129

    def chars(ctx):
        kn = KNOCK2 <= c < COME2
        bob = 7 * abs(math.sin((c - KNOCK2) * 0.45)) if kn else 0
        k = kid_play(ctx, c, 'smug' if c < COME2 or (c // 7) % 4 else 'normal', 'flat' if c < COME2 or not (c // 5) % 2 or c > COME2 + 24 else 'grin', dict(head=5 + bob))
        if PEW2 <= c < KNOCK2:
            for j in range(3):
                u = ((c - PEW2) * 0.06 + j / 3) % 1
                sparkle(ctx, k['head'][0] - 90 - 60 * u + 40 * j, k['head'][1] + 190 - 90 * u, 14 * (1 - u) + 4, (CYAN, GOLD, PINK)[j])
        u = eio(clamp(c / 14)); mx = lerp(560, 690, u) + 90 * eio(clamp((c - KNOCK2 + 10) / 10))
        shadows(ctx, [(mx, 140)])
        if c < PEW2:
            talk = CALL2 <= c < 34 and (c // 5) % 2
            mom(ctx, c, 'happy' if c < 30 else 'normal', 'open' if talk else 'smile', dict(rsh=lerp(14, 70, spring(c, CALL2, 10)), rel=30 + 8 * math.sin(c * 0.5), head=5), x=mx)
        elif c < KNOCK2 - 8:       # waves a hand in front of his face
            mom(ctx, c, 'normal', 'flat', dict(rsh=96 + 12 * math.sin(c * 0.6), rel=10 + 25 * math.sin(c * 0.6), head=8, torso=8), x=mx)
        elif c < COME2:
            s = abs(math.sin((c - KNOCK2) * 0.45)) if kn else 1
            m = mom(ctx, c, 'glare' if kn else 'normal', 'flat', dict(rsh=116 + 16 * s, rel=14, torso=8, head=6), x=mx)
            if kn:
                for j in range(3):
                    a = -2.6 + 0.5 * j
                    x0, y0 = k['head'][0] - 60, k['head'][1] - k['R'] * 0.95
                    ctx.move_to(x0 + 40 * math.cos(a), y0 + 40 * math.sin(a)); ctx.line_to(x0 + (70 + 20 * s) * math.cos(a), y0 + (70 + 20 * s) * math.sin(a))
                setc(ctx, WHITE); ctx.set_line_width(9); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
        else:
            m = mom(ctx, c, 'shock', 'open' if c < COME2 + 14 else 'wavy', dict(rsh=lerp(116, 20, spring(c, COME2, 10)), rel=0, torso=-6, head=-4), x=mx - 40)
            twitch(ctx, m['head'][0] + m['R'] * 1.0, m['head'][1] - m['R'] * 1.15, c, 1.0)

    def txt(ctx):
        label(ctx, "#1: JUST ASKING", 540, 330, 96, WHITE, 0.02, pop(c, 0, 6))
        if CALL2 <= c < PEW2:
            label2(ctx, "\"Dinner's", "READY!\"", WHITE, pop(c, CALL2, CALL2 + 5), 126, col2=GREEN, y=1430)
        elif PEW2 <= c < KNOCK2:
            label(ctx, "*pew pew pew*", 540, 1440, 118, CYAN, -0.02, pop(c, PEW2, PEW2 + 5))
        elif KNOCK2 <= c < COME2:
            label(ctx, "*KNOCK KNOCK!*", 540, 1440, 124, ORANGE, 0.03, pop(c, KNOCK2, KNOCK2 + 4))
        elif c >= COME2:
            label(ctx, "\"...Come in!\"", 540, 1440, 140, GOLD, -0.02, pop(c, COME2, COME2 + 5))
    return DB.hybrid(f, (940, 1290, 1.04 + 0.05 * eio(c / 130)), room(c), chars, txt)


# ------------------------------------------------------------------ shot 3: low-angle Dutch - #2 the gong
SWING3, HIT3, BLESS3 = 26, 38, 92


def s3(f):
    c = f - 220   # 0..129

    def chars(ctx):
        hit = math.exp(-max(0, c - HIT3) * 0.035) if c >= HIT3 else 0
        shadows(ctx, [(GX, 230), (800, 130)])
        gong(ctx, c, hit)
        # cat asleep on the couch, then launched
        if c < HIT3:
            DS.cat(ctx, 1000, SEAT - 4, 0.85, c, 0, 0)
        tr = 9 * hit * math.sin(c * 2.9)
        k = kid_play(ctx, c, 'smug' if c < BLESS3 or (c // 7) % 4 else 'happy', 'flat' if c < BLESS3 or c > BLESS3 + 20 or (c // 5) % 2 else 'smile', dict(head=5 if c < HIT3 else 5 + 3 * math.sin(c * 2.7) * hit), x=1200 + tr)
        if c < HIT3:
            pull = spring(c, 6, 12) * (1 - clamp((c - SWING3) / 12) ** 2)
            ar = lerp(-70, -150, pull)
            m = mom(ctx, c, 'glare', 'forced' if c >= 10 else 'grin', dict(rsh=lerp(60, -118, pull), rel=lerp(10, -12, pull), lsh=40, torso=lerp(0, -8, pull), head=4), x=800, f_=-1)
            hx_, hy = m['front']; ma = lerp(-0.8, 0.3, pull)
        else:
            v = hit
            m = mom(ctx, c, 'shock', 'wavy' if c < BLESS3 else 'open', dict(rsh=70 + 8 * v * math.sin(c * 2.8), rel=8, lsh=30 * v, torso=4 * v * math.sin(c * 2.5), head=8 * v * math.sin(c * 2.3)), x=800 + 12 * v * math.sin(c * 2.7), f_=-1)
            hx_, hy = m['front']; ma = -0.75 + 0.12 * v * math.sin(c * 2.6)
        mallet(ctx, hx_, hy, ma)
        ellipse(ctx, hx_, hy, 24, 24); fl(ctx, MOM['skin'], 4)
        if HIT3 <= c < HIT3 + 26:
            u = (c - HIT3) / 26
            DS.cat_leap(ctx, 1000 + 60 * u, SEAT - 130 - 1150 * u * (0.45 + 0.55 * u), 1.0, c, 1)
        if c >= HIT3:
            for j in range(4):
                r = 180 + (c - HIT3) * 26 - 190 * j
                if 170 < r < 1200:
                    ellipse(ctx, GX, GY, r, r); setc(ctx, (1, 0.93, 0.6, 0.75 * (1 - r / 1200))); ctx.set_line_width(16); ctx.stroke()
            if c < HIT3 + 8:
                with HY.prop3d():
                    burst(ctx, GX + 60, GY, 150 * (1 - (c - HIT3) / 12), seed=3)

    def txt(ctx):
        label(ctx, "#2: THE GONG", 540, 330, 96, WHITE, -0.02, pop(c, 0, 6))
        if HIT3 <= c < BLESS3 - 12:
            label(ctx, "*BOOOONG!!*", 540, 1450, 164, ORANGE, 0.03, pop(c, HIT3, HIT3 + 4))
        elif c >= BLESS3:
            label(ctx, "\"...Bless you.\"", 540, 1450, 136, CYAN, -0.02, pop(c, BLESS3, BLESS3 + 5))
    sh = shake_at(c, [HIT3], 12, 14) + (3.5 * math.exp(-(c - HIT3) * 0.05) if c >= HIT3 else 0)
    return DB.hybrid(f, (900, 1300, 0.98 + 0.04 * c / 130), room(c, False), chars, txt, rot=-4, sy=H / 2 + 40, shake=sh, fg=False)


# ------------------------------------------------------------------ shot 4: macro insert - one candy
TW4 = 30


def s4(f):
    c = f - 350   # 0..79

    def txt(ctx):
        old = (soft3d.ON[0], sketch.ON[0]); soft3d.ON[0], sketch.ON[0] = False, True
        u = eio(clamp((c - TW4) / 26)); j = 2.5 * math.sin(c * 2.2) * (TW4 <= c < TW4 + 30)
        cx, cy = 540, 960
        g = cairo.RadialGradient(cx, cy, 30, cx, cy, 460); g.add_color_stop_rgba(0, 1, 0.95, 0.7, 0.75); g.add_color_stop_rgba(1, 1, 0.95, 0.7, 0)
        ctx.set_source(g); ctx.paint()
        if c >= TW4:        # one tiny sound ring travelling out
            for k in range(3):
                r = 130 + (c - TW4) * 13 - 110 * k
                if r > 130:
                    ellipse(ctx, cx + 170, cy, r, r); setc(ctx, (1, 1, 1, 0.75 * max(0, 1 - r / 800))); ctx.set_line_width(8); ctx.stroke()
        candy(ctx, cx + j, cy, 128, 0.08 * math.sin(c * 0.12) + j * 0.01, 0.5 * u)
        with HY.prop3d():   # Mom's two hands, purple sleeves coming from below
            for e in (-1, 1):
                hx_, hy_ = cx + e * (232 + (22 * u if e > 0 else 0)) + j, cy + 14 + (6 * math.sin(c * 1.4) if e > 0 and TW4 <= c < TW4 + 30 else 0)
                ctx.new_path(); ctx.move_to(hx_ - 62, hy_ + 50); ctx.line_to(hx_ + e * 110 - 100, hy_ + 1250); ctx.line_to(hx_ + e * 110 + 130, hy_ + 1250); ctx.line_to(hx_ + 66, hy_ + 40); ctx.close_path(); fl(ctx, MOM['shirt'], 5)
                ellipse(ctx, hx_ + e * 8, hy_ + 24, 80, 74); fl(ctx, MOM['skin'], 5)
                for q in range(3):
                    rect_r(ctx, hx_ - e * 12 - 44 - (6 if e > 0 else -6) , hy_ - 30 + 30 * q, 84, 29, 14); fl(ctx, MOM['skin'], 4)
                ctx.save(); ctx.translate(hx_ - e * 20, hy_ - 40); ctx.rotate(-e * 0.7); rect_r(ctx, -20, -46, 38, 74, 18); fl(ctx, MOM['skin'], 4); ctx.restore()
        soft3d.ON[0], sketch.ON[0] = old
        card(ctx, 'p2', f, 350)
        if c >= TW4:
            label(ctx, "*crinkle.*", 540, 1400, 92, WHITE, -0.02, pop(c, TW4, TW4 + 5))
    return GS.hyb(f, (850, 1150, 1.9), kitchen(c), lambda ctx: None, txt, fg=False, blur_bg=13)


# ------------------------------------------------------------------ shot 5: close-up - the ear
EAR5, CANDY5 = 8, 34


def s5(f):
    c = f - 430   # 0..59

    def txt(ctx):
        old = (soft3d.ON[0], sketch.ON[0]); soft3d.ON[0], sketch.ON[0] = False, True
        got = c >= CANDY5
        sh = 5 * math.sin(c * 2.4) if got else 0
        cx, cy, Rt = 570 + sh, 1010 - 14 * spring(c, CANDY5, 8), 190
        ctx.new_path(); ctx.move_to(cx - 300, H + 20); ctx.curve_to(cx - 310, 1420, cx - 260, 1200, cx - 60, 1150); ctx.line_to(cx + 60, 1150)
        ctx.curve_to(cx + 260, 1200, cx + 310, 1420, cx + 300, H + 20); ctx.close_path(); fl(ctx, KIDC['shirt'], 8)
        u = spring(c, EAR5, 9) * 0.45 + spring(c, EAR5 + 12, 9) * 0.55
        # sound arcs coming in from the left
        for j in range(4):
            v = ((c * 0.05 + j / 4) % 1)
            x = lerp(60, 250, v)
            ctx.new_path(); ctx.arc(x - 120, cy - 10, 130, -0.45, 0.45); setc(ctx, (1, 1, 1, 0.9 * math.sin(v * math.pi))); ctx.set_line_width(10); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
        tw = 0.10 * math.sin(c * 1.5) * u
        ctx.save(); ctx.translate(cx - Rt * 0.86, cy + 20); ctx.rotate(-0.25 + tw); ctx.scale(0.35 + 0.95 * u, 0.35 + 0.95 * u)
        ellipse(ctx, -78, -26, 104, 136, -0.2); fl(ctx, KIDC['skin'], 7)
        ellipse(ctx, -74, -22, 66, 94, -0.2); fl(ctx, mix(KIDC['skin'], hx('ff7a6a'), 0.45), 5)
        ctx.new_path(); ctx.arc(-64, -16, 40, 1.9, 4.9); ink(ctx, 6); ctx.stroke()
        ctx.restore()
        ctx.save(); ctx.rectangle(0, 0, W, cy + Rt * 0.9); ctx.clip()
        face(ctx, KIDC, P(eye='smug' if c < EAR5 + 10 else 'shock', mouth='flat' if not got else 'shout', head=0), cx, cy, Rt)
        ctx.restore()
        if got:
            for e, yy in ((1, 0), (1, 1)):
                sparkle(ctx, cx + Rt * (1.2 + 0.1 * yy), cy - Rt * (0.9 - 0.6 * yy), 22 + 6 * math.sin(c * 0.6 + yy), GOLD)
        soft3d.ON[0], sketch.ON[0] = old
        if EAR5 + 10 <= c < CANDY5:
            label(ctx, "*ZING!*", 540, 1430, 150, GOLD, 0.03, pop(c, EAR5 + 10, EAR5 + 14))
        elif got:
            label(ctx, "\"...CANDY?!\"", 540, 1430, 150, PINK, -0.02, pop(c, CANDY5, CANDY5 + 5))
    return DB.hybrid(f, (1050, 1200, 1.9), room(c), lambda ctx: None, txt, fg=False, blur_bg=14, shake=shake_at(c, [CANDY5], 5, 6))


# ------------------------------------------------------------------ shot 6: kitchen - twist
ZOOM6, EAT6, CRASH6, HEARD6, TW6, DISH6, WINDY6 = 6, 18, 60, 68, 74, 122, 160


def shovel(ctx, x, y, a):
    with HY.prop3d():
        ctx.save(); ctx.translate(x, y); ctx.rotate(a)
        rect_r(ctx, -8, -118, 16, 198, 8); fl(ctx, hx('c98a52'), 4)
        rect_r(ctx, -34, -132, 68, 20, 10); fl(ctx, hx('3a3a4a'), 4)
        rect_r(ctx, -66, 70, 132, 118, 18); fl(ctx, BLUE, 4)
        ctx.restore()


def snowcap(ctx, b, lf, c):
    """snow pile on Dad's head + shoulders, flakes falling off"""
    hx_, hy = b['head']; R = b['R']
    with HY.prop3d():
        for e in (-1, 1):                       # shoulders
            ellipse(ctx, hx_ + e * R * 0.56, hy + R * 0.98, R * 0.2, R * 0.09); fl(ctx, hx('eaf5ff'), 3)
        ctx.new_path(); ctx.move_to(hx_ - R * 0.98, hy - R * 0.48)      # one lumpy drift sliding over the hair
        for (a, b_, c_, d_, e_, g_) in ((-1.1, -0.85, -0.75, -1.12, -0.5, -1.1), (-0.35, -1.42, 0.12, -1.4, 0.2, -1.2), (0.42, -1.32, 0.75, -1.1, 0.78, -0.9),
                                        (1.02, -0.85, 1.08, -0.5, 0.9, -0.42), (0.8, -0.34, 0.72, -0.6, 0.55, -0.62), (0.42, -0.5, 0.3, -0.42, 0.2, -0.66),
                                        (0.0, -0.8, -0.15, -0.66, -0.28, -0.56), (-0.42, -0.46, -0.5, -0.7, -0.62, -0.62), (-0.74, -0.36, -0.9, -0.3, -0.98, -0.48)):
            ctx.curve_to(hx_ + a * R, hy + b_ * R, hx_ + c_ * R, hy + d_ * R, hx_ + e_ * R, hy + g_ * R)
        ctx.close_path(); fl(ctx, hx('eaf5ff'), 4)
    for j in range(8):
        u = (c * 0.03 + j * 0.137) % 1
        ellipse(ctx, hx_ + R * (1.3 * math.sin(j * 2.4)), hy - R * 0.8 + 420 * u, 9, 9); setc(ctx, (1, 1, 1, 1 - u)); ctx.fill()


def s6(f):
    c = f - 490   # 0..189
    MX6, KX6, DX6 = 1165, 890, 1455

    def chars(ctx):
        kx = lerp(380, KX6, eio(clamp((c - ZOOM6) / 10)))
        sh_ = [(MX6, 130)] + ([(kx, 110)] if c >= ZOOM6 else []) + ([(DX6, 140)] if c >= CRASH6 else [])
        shadows(ctx, sh_)
        wd = c >= WINDY6; di = DISH6 <= c
        # Mom, candy in the raised hand
        if c < EAT6:
            me, mm, mp = ('normal', 'smile', dict(rsh=64, rel=60, head=4)) if c < ZOOM6 + 8 else ('shock', 'open', dict(rsh=64, rel=60, torso=-4))
        elif c < CRASH6:
            me, mm, mp = 'shock', 'wavy' if c > 34 else 'open', dict(rsh=lerp(64, -82, spring(c, EAT6, 10)), rel=lerp(60, -40, spring(c, EAT6, 10)), torso=-8, head=-4)
        elif not di:
            me, mm, mp = 'shock', 'open', dict(rsh=-60, rel=-60, head=5 * math.sin(c * 0.3))
        else:
            me, mm, mp = ('smug', 'grin' if not (DISH6 + 4 <= c < WINDY6 - 6 and (c // 5) % 2) else 'open', dict(rsh=38, rel=46, lsh=-38, lel=-46, head=3 * math.sin(c * 0.2)))
        m = mom(ctx, c, me, mm, mp, x=MX6, f_=-1)
        if not di:
            candy(ctx, m['front'][0] - 4, m['front'][1] - 34, 36, 0.3)
            ellipse(ctx, m['front'][0], m['front'][1], 20, 20); fl(ctx, MOM['skin'], 4)
        else:
            with HY.prop3d():
                dishes(ctx, MX6, GND - 78 - 24 * spring(c, DISH6, 9), c, 6, False)
            for h in ('front', 'back'):
                ellipse(ctx, m[h][0], GND - 108, 24, 24); fl(ctx, MOM['skin'], 4)
        # kid
        if c >= ZOOM6:
            if c < ZOOM6 + 10:
                k = DB.kid(ctx, c, 'shock', 'grin', DB.run_pose(c, 1.4), x=kx, f_=1)
                DB.zoom_lines(ctx, kx - 40, k['head'][1] + 160, (c - ZOOM6) / 12, 1)
            elif c < CRASH6 + 4:
                s = spring(c, EAT6, 8)
                k = DB.kid(ctx, c, 'shock', 'shout' if c >= EAT6 and c < 48 else 'open', dict(rsh=lerp(14, 108, s), rel=-6, lsh=lerp(14, -40, s), torso=8, head=-8 + 3 * math.sin(c * 0.8)), x=kx, f_=1)
                DB.sparkle_eyes(ctx, k, c)
            elif not di:
                DB.kid(ctx, c, 'shock', 'open' if c < CRASH6 + 24 else 'grin', dict(head=-4), x=kx, f_=1)
            elif not wd:
                DB.kid(ctx, c, 'shock' if c < DISH6 + 22 else 'normal', 'flat', dict(head=2), x=kx, f_=1)
            else:
                DB.kid(ctx, c, 'smug', 'flat' if not (c // 5) % 2 or c > WINDY6 + 18 else 'open', dict(head=-8, rsh=30, rel=-120, lsh=30, lel=-120), x=kx, f_=-1)
        # Dad
        if c >= CRASH6:
            s = spring(c, CRASH6, 8); dx = lerp(1800, DX6, s)
            if not di:
                d = DB.dad(ctx, c, 'shock', 'shout' if HEARD6 <= c < 104 else 'grin', dict(rsh=lerp(20, 106, spring(c, HEARD6, 8)), rel=-4, lsh=-92, lel=-4, torso=6, head=3 * math.sin(c * 0.8)), x=dx, f_=-1)
            elif not wd:
                d = DB.dad(ctx, c, 'shock' if c < DISH6 + 22 else 'normal', 'flat', dict(lsh=-92, lel=-4), x=dx, f_=-1)
            else:
                d = DB.dad(ctx, c, 'smug', 'flat', dict(lsh=-50, lel=-10, head=-10, rsh=30, rel=-110), x=dx, f_=1 if c > WINDY6 + 3 else -1)
            snowcap(ctx, d, c, c - CRASH6)
            if not wd:
                shovel(ctx, d['back'][0] + 6, d['back'][1] + 60, 0.06)
                ellipse(ctx, d['back'][0], d['back'][1], 24, 24); fl(ctx, DADC['skin'], 4)
            if c < CRASH6 + 14:
                for j in range(14):
                    u = (c - CRASH6) / 14; a = j * 0.45
                    ellipse(ctx, dx + (80 + 260 * u) * math.cos(a), GND - 260 + (80 + 230 * u) * math.sin(a), 26 * (1 - u) + 4, 24 * (1 - u) + 4); setc(ctx, (1, 1, 1, 0.9 * (1 - u))); ctx.fill()

    def txt(ctx):
        if ZOOM6 <= c < EAT6:
            label(ctx, "*ZOOOM!*", 540, 1450, 160, CYAN, 0.03, pop(c, ZOOM6, ZOOM6 + 4))
        elif EAT6 <= c < CRASH6:
            label2(ctx, "\"WHAT ARE", "YOU EATING?!\"", WHITE, pop(c, EAT6, EAT6 + 5), 130, col2=PINK, y=1450)
        elif CRASH6 <= c < HEARD6:
            label(ctx, "*CRASH!*", 540, 1450, 160, ORANGE, -0.03, pop(c, CRASH6, CRASH6 + 4))
        elif HEARD6 <= c < DISH6 - 4:
            label2(ctx, "\"I HEARD", "CANDY!!\"", WHITE, pop(c, HEARD6, HEARD6 + 5), 138, col2=GOLD, y=1450)
        elif DISH6 <= c < WINDY6 - 6:
            label2(ctx, "\"Great! Who's", "doing DISHES?\"", WHITE, pop(c, DISH6, DISH6 + 5), 126, col2=GREEN, y=1450)
        elif c >= WINDY6:
            label(ctx, "\"...Is it windy?\"", 540, 1450, 128, CYAN, -0.02, pop(c, WINDY6, WINDY6 + 5))
        if TW6 <= c:
            card(ctx, 'p3', f, 490 + TW6, 490 + DISH6)
    zt = eio(clamp((c - CRASH6 + 4) / 14)); cx = lerp(1060, 1208, zt)
    return GS.hyb(f, (cx, 1310, 1.08 - 0.07 * zt + 0.03 * eio(c / 190)), kitchen(c), chars, txt, shake=shake_at(c, [ZOOM6 + 9, CRASH6], 6, 7), fg=False)


def s_loop(f):
    return s1(f, f - 680 + 2)


SHOTS = [(0, s1), (90, s2), (220, s3), (350, s4), (430, s5), (490, s6), (680, s_loop)]
CUTS = [90, 220, 350, 430, 490, 680]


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
                        "-i", "out/candy_hearing_audio.wav", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest",
                        "-movflags", "+faststart", out], check=True)
