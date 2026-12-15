"""'DON'T TELL MOM!!' (gift_secret). Original, general-audience comedy short, 24 s, HYBRID look, NEW 3D SET: bright
winter kitchen (set3d.kitchen: sky-blue walls, snowy window, sunny yellow cabinets, jar shelf, fairy lights, cherry-red
fridge with Mom's gift hidden on top).
Shape (10:00 UTC slot winners, 14 days: star tower 2494, Christmas 5 AM 1255, snow day 1230 (parent does it too)):
kid nearly spills it 3x, escalating -> the PARENT is the one who blurts it out -> second twist: Mom had already found it
(she is wearing the gift, a yellow + pink striped scarf, in EVERY shot from 3 s on: a rewatch clue).
Hook:   medium: red-faced kid, cheeks about to burst, both hands on his mouth; Dad with the gift '"DON'T TELL / MOM!!"'
        + caption 'THE KID KNOWS / MOM'S GIFT:'
Beat 1: wide: #1 ONE QUESTION Mom '"What did you / do today?"' -> kid trembles -> '"NOT BUYING / YOU A GIFT!!"' -> Dad facepalms
Beat 2: low-angle Dutch: #2 THE COOKIES Dad *STUFF!*s cookies in -> '"What was that?"' -> '"MMFF... THE / FRIDGE!!"' ->
        Dad slides in front of the fridge '"NOTHING HERE!!"'
Insert: macro: #3 THE DRAWING crayon map: fridge, gift, arrow '"I didn't SAY / anything!"' -> Dad's hand *SNATCH!*
Close-up: kid '"CAN'T... / HOLD... IT!!"' steam (Dad bubble)
Twist:  medium: Mom, calm: '"Honey? / You OK?"' -> Dad sweats (silence) -> '"IT'S A SCARF!! / ON THE FRIDGE!!"' -> the box
        falls, *BONK!* -> '"...EMPTY?!"' -> Mom holds up her scarf '"You mean / THIS one?"' PLOT TWIST: SHE'S BEEN WEARING IT.
        -> hook loop."""
from eng3 import *
import sys, subprocess
import numpy as np, cv2
import doodle
from doodle import INK, fl, ink
from scenes6 import pop, sparkle, shake_at
from scenes32 import label, rect_r, face
from scenes48 import label2
from scenes58 import sweat, twitch
import scenes167 as DB
import scenes172 as DS
import scenes173 as GC
import scenes13
from scenes13 import card as _card13, cookie
import life, soft3d, sketch, set3d
import hybrid3d as HY
HY.SAT = 1.0
from life import blink, spring, breathe
from set3d import mix, poly, lin, rrect, soft_shadow

eio = DB.eio
shadows = DB.shadows
RED = hx('ff3b5c'); PINK = hx('ff5fa8'); ORANGE = hx('ff8a1f'); PURPLE = hx('8a3cff'); GREEN = hx('22b45a')
GOLD = hx('ffc93c'); WHITE = (1, 1, 1); CYAN = hx('7fe3ff'); BLUE = hx('2f6bff')
SCARF = hx('ffd21f')
KIDC, MOM, DADC = DB.KIDC, DB.MOM, DB.DADC
N = 720
GND = DB.GND
FX, FW, FTOP = set3d.FRIDGE
GIFTX = FX + 34              # gift on top of the fridge (left edge)

CAPS = {'p1': [[("THE KID KNOWS", OUT)], [("MOM'S GIFT:", PINK)]],
        'p2': [[("PLOT TWIST:", RED)], [("SHE'S BEEN", OUT)], [("WEARING IT.", ORANGE)]]}
scenes13.CAPS = CAPS
card = _card13


def flushed(u):
    """the kid with a redder and redder face"""
    return dict(KIDC, skin=mix(KIDC['skin'], hx('ff5a4a'), 0.62 * clamp(u)))


# ------------------------------------------------------------------ people
def kid(ctx, lf, eye='normal', mouth='smile', p=None, x=1130, f_=-1, red=0.0):
    return DB.person(ctx, flushed(red), DB.KK, x, lf, 2, eye, mouth, p, f_)


def dad(ctx, lf, eye='happy', mouth='grin', p=None, x=1370, f_=-1):
    return DB.person(ctx, DADC, DB.KD, x, lf, 7, eye, mouth, p, f_)


def stripes(ctx, x0, y0, x1, y1, n, w):
    """pink stripes across a band running (x0,y0)->(x1,y1) with width w"""
    L = math.hypot(x1 - x0, y1 - y0); a = math.atan2(y1 - y0, x1 - x0)
    ctx.save(); ctx.translate(x0, y0); ctx.rotate(a)
    for j in range(n):
        ctx.rectangle(L * (j + 0.3) / n, -w / 2, L * 0.4 / n, w)
    setc(ctx, PINK); ctx.fill(); ctx.restore()


def scarf(ctx, b, lf, f_=1, hold=None):
    """Mom's gift, worn: chunky yellow scarf with pink stripes. hold = (x, y): tail end lifted to that point"""
    hx_, hy = b['head']; R = b['R']; y = hy + R * 0.95
    sw = 5 * math.sin(lf * 0.12)
    tx0, ty0 = hx_ + f_ * R * 0.42, y + R * 0.05
    tx1, ty1 = hold if hold else (tx0 + f_ * R * 0.1 + sw, y + R * 0.98)
    w = R * 0.3
    a = math.atan2(ty1 - ty0, tx1 - tx0); L = math.hypot(tx1 - tx0, ty1 - ty0)
    ctx.save(); ctx.translate(tx0, ty0); ctx.rotate(a)
    for j in range(4):      # fringe
        ctx.move_to(L, -w * 0.38 + j * w * 0.25); ctx.line_to(L + R * 0.12, -w * 0.4 + j * w * 0.27)
    setc(ctx, INK); ctx.set_line_width(5); ctx.stroke()
    rect_r(ctx, 0, -w / 2, L, w, 6); fl(ctx, SCARF, 4)
    ctx.save(); rect_r(ctx, 2, -w / 2 + 3, L - 4, w - 6, 5); ctx.clip()
    stripes(ctx, 0, 0, L, 0, 4, w); ctx.restore()
    ctx.restore()
    ctx.save(); ctx.translate(hx_, y)
    rect_r(ctx, -R * 0.66, -R * 0.16, R * 1.32, R * 0.34, R * 0.16); fl(ctx, SCARF, 4)
    ctx.save(); rect_r(ctx, -R * 0.64, -R * 0.14, R * 1.28, R * 0.3, R * 0.14); ctx.clip()
    stripes(ctx, -R * 0.66, 0, R * 0.66, 0, 6, R * 0.34); ctx.restore()
    ctx.restore()


def mom(ctx, lf, eye='normal', mouth='smile', p=None, x=880, f_=1, hold=False):
    b = DB.person(ctx, MOM, DB.KM, x, lf, 4, eye, mouth, p, f_)
    scarf(ctx, b, lf, -f_ if hold else f_, (b['back'][0], b['back'][1] - 4) if hold else None)
    if hold:
        ellipse(ctx, b['back'][0], b['back'][1], 26, 26); fl(ctx, MOM['skin'], 4)
    return b


def puffed(ctx, b, f_, lf, red=1.0, mouth_=True, crumbs=False):
    """cheeks puffed out, lips squeezed shut"""
    hx_, hy = b['head']; R = b['R']
    skin = flushed(red)['skin']; j = 2.5 * math.sin(lf * 1.9)
    for e, rx in ((-1, 0.3), (1, 0.36)):
        x = hx_ + f_ * R * 0.1 + e * R * 0.5; y = hy + R * 0.46
        ellipse(ctx, x + e * j, y, R * rx, R * 0.29); fl(ctx, mix(skin, hx('ff8a7a'), 0.35), 4)
        ellipse(ctx, x + e * j - R * 0.08, y - R * 0.12, R * 0.09, R * 0.05); setc(ctx, (1, 1, 1, 0.65)); ctx.fill()
    if mouth_:
        mx, my = hx_ + f_ * R * 0.12, hy + R * 0.5
        ctx.new_path(); ctx.move_to(mx - R * 0.1, my)
        for i in range(4):
            ctx.rel_line_to(R * 0.05, R * 0.05 * (-1) ** i)
        ink(ctx, 6); ctx.stroke()
    if crumbs:
        for i in range(5):
            ellipse(ctx, hx_ + f_ * R * 0.12 + R * 0.12 * (i - 2), hy + R * (0.6 + 0.07 * (i % 2)), 5, 5); setc(ctx, hx('c9803a')); ctx.fill()


def facepalm(ctx, b, u):
    """Dad's hand slapped over his eyes (sleeve + palm drawn over the face)"""
    hx_, hy = b['head']; R = b['R']
    sx, sy = hx_ + R * 0.62, hy + R * 1.25
    ex, ey = lerp(sx, hx_ - R * 0.05, u), lerp(sy, hy + R * 0.12, u)
    mx, my = hx_ + R * 0.95, hy + R * 0.75
    for w, col in ((R * 0.36, INK), (R * 0.29, DADC['shirt'])):
        ctx.new_path(); ctx.move_to(sx, sy); ctx.line_to(mx, my); ctx.line_to(lerp(mx, ex, 0.7), lerp(my, ey, 0.7))
        ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND); setc(ctx, col); ctx.set_line_width(w); ctx.stroke()
    ellipse(ctx, ex + R * 0.1, ey, R * 0.24, R * 0.22); fl(ctx, DADC['skin'], 5)
    for j in range(4):
        ctx.save(); ctx.translate(ex - R * 0.02, ey - R * 0.15 + j * R * 0.1); ctx.rotate(-0.1 + 0.07 * j)
        rect_r(ctx, -R * 0.36, -R * 0.055, R * 0.4, R * 0.11, R * 0.05); fl(ctx, DADC['skin'], 4); ctx.restore()


def steam(ctx, x, y, lf, s=1.0):
    for e in (-1, 1):
        for k in range(3):
            u = (lf * 0.05 + k / 3) % 1
            ellipse(ctx, x + e * (135 + 90 * u) * s, y - 60 * u * s, (14 + 24 * u) * s, (12 + 20 * u) * s); setc(ctx, (1, 1, 1, 0.8 * (1 - u))); ctx.fill()


# ------------------------------------------------------------------ the gift
def gift(ctx, x, yb, s=1.0, rot=0.0, lid=0.0):
    """pink box + gold ribbon, (x, yb) bottom-centre. lid 1 = lid off, empty inside"""
    with HY.prop3d():
        ctx.save(); ctx.translate(x, yb); ctx.rotate(rot); ctx.scale(s, s)
        if lid <= 0:
            set3d.box3(ctx, -70, -96, 140, 96, 44, PINK, GOLD, shadow=False)
        else:
            poly(ctx, [(-70, -90), (70, -90), (92, -126), (-48, -126)]); fl(ctx, hx('6a1a44'), 3)
            ctx.rectangle(-70, -90, 140, 90); fl(ctx, PINK, 3)
            ctx.rectangle(-12, -90, 24, 90); setc(ctx, GOLD); ctx.fill()
            ctx.save(); ctx.translate(150, -14); ctx.rotate(0.25)
            rect_r(ctx, -80, -24, 160, 30, 5); fl(ctx, mix(PINK, WHITE, 0.25), 3)
            ctx.rectangle(-12, -24, 24, 30); setc(ctx, GOLD); ctx.fill()
            for e in (-1, 1):
                ellipse(ctx, e * 18, -34, 20, 13); fl(ctx, GOLD, 3)
            ctx.restore()
        ctx.restore()


def room(lf, box=True):
    def fn(c):
        set3d.kitchen(c, lf)
        if box:
            set3d.box3(c, GIFTX, FTOP - 22 - 92, 134, 92, 42, PINK, GOLD)
    return fn


def set_fg(c):
    # out-of-focus kitchen chair back (left) + a bowl of clementines (right)
    rect_r(c, 250, 1560, 46, 520, 20); c.set_source_rgba(0.2, 0.65, 0.6, 1); c.fill()
    rect_r(c, 440, 1560, 46, 520, 20); c.fill()
    rect_r(c, 250, 1600, 236, 60, 20); c.set_source_rgba(0.3, 0.78, 0.7, 1); c.fill()
    for dx, dy in ((1620, 1760), (1710, 1740), (1800, 1770)):
        c.arc(dx, dy, 62, 0, 2 * math.pi); c.set_source_rgba(1, 0.58, 0.12, 1); c.fill()
    c.new_path(); c.arc(1710, 1780, 190, 0, math.pi); c.close_path(); c.set_source_rgba(0.95, 0.95, 1, 1); c.fill()


def hyb(f, cam_, set_fn, chars, txt, **kw):
    old = DB.set_fg; DB.set_fg = set_fg
    try:
        return DB.hybrid(f, cam_, set_fn, chars, txt, **kw)
    finally:
        DB.set_fg = old


HANDS_ON_MOUTH = dict(rsh=78, rel=70, lsh=70, lel=78)


# ------------------------------------------------------------------ shot 1: hook (also the loop)
HOOKCAM = (1070, 1330, 1.2)


def s1(f, lf=None):
    lf = f if lf is None else lf

    def chars(ctx):
        shadows(ctx, [(900, 110), (1240, 140)])
        tr = 3 * math.sin(lf * 2.3)
        k = kid(ctx, lf, 'shock', 'flat', dict(rsh=95, rel=62, lsh=-95, lel=-62, torso=2 * math.sin(lf * 1.7), head=3 * math.sin(lf * 1.1)), x=900 + tr, f_=1, red=0.75 + 0.2 * math.sin(lf * 0.3))
        puffed(ctx, k, 1, lf, 0.9)
        steam(ctx, k['head'][0], k['head'][1] - k['R'] * 0.2, lf, 1.0)
        d = dad(ctx, lf, 'glare', 'shout', dict(lsh=lerp(30, 84, spring(lf, 0, 8)) + 4 * math.sin(lf * 0.7), lel=6, rsh=10, rel=70, torso=6 + 2 * math.sin(lf * 0.6),
                                                head=4 + 3 * math.sin(lf * 0.5)), x=1270 + 2 * math.sin(lf * 1.5), f_=-1)
        gift(ctx, d['front'][0] + 4, d['front'][1] + 26, 0.8, 0.08 * math.sin(lf * 0.5))

    def txt(ctx):
        card(ctx, 'p1', f, -6 if lf == f else f - lf - 6)
        label2(ctx, "\"DON'T TELL", "MOM!!\"", WHITE, 1 if lf == f else pop(lf, 0, 5), 136, col2=GOLD, y=1440)
    return hyb(f, (HOOKCAM[0], HOOKCAM[1], HOOKCAM[2] + 0.03 * eio(lf / 90)), room(lf, False), chars, txt, shake=shake_at(lf, [0], 5, 6))


# ------------------------------------------------------------------ shot 2: wide - #1 one question
ASK2, TREM2, BLURT2, PALM2 = 10, 56, 78, 112


def s2(f):
    c = f - 90   # 0..149

    def chars(ctx):
        u = eio(clamp(c / 16)); mx = lerp(600, 845, u)
        shadows(ctx, [(mx, 130), (1125, 110), (1412, 140)])
        bl = c >= BLURT2
        ph = c >= PALM2
        d = dad(ctx, c, 'happy' if c < TREM2 else ('shock' if not ph else 'closed'), 'forced' if c < BLURT2 else ('open' if not ph else 'frown'),
                dict(rsh=14, rel=-15, head=lerp(0, 12, spring(c, PALM2, 9)),
                     torso=lerp(0, 8, spring(c, PALM2, 9))), x=1412, f_=-1)
        if ph:
            facepalm(ctx, d, spring(c, PALM2, 9))
        if c >= TREM2 and not ph:
            sweat(ctx, d['head'][0] + d['R'] * 1.08, d['head'][1] - d['R'] * 0.3, c, 1.0)
        m = mom(ctx, c, blink('normal', c, 4) if not bl else 'smug', 'smile' if not (ASK2 <= c < 46 and (c // 5) % 2) else 'open',
                dict(rsh=52, rel=-110, head=4 + 2 * math.sin(c * 0.15)), x=mx, f_=1)
        with HY.prop3d():
            DS.mug(ctx, m, 1, c)
        red = clamp((c - 24) / 50) if not bl else 0.5
        tr = 5 * math.sin(c * 2.4) * clamp((c - TREM2 + 14) / 14) if not bl else 0
        if not bl:
            k = kid(ctx, c, 'normal' if c < 30 else 'shock', 'flat', dict(lsh=-20, rsh=20, head=2 * math.sin(c * 0.9)), x=1125 + tr, f_=-1, red=red)
            if c >= 30:
                puffed(ctx, k, -1, c, red)
            if c >= TREM2:
                steam(ctx, k['head'][0], k['head'][1] - k['R'] * 0.2, c, 0.9)
        else:
            s = spring(c, BLURT2, 8)
            k = kid(ctx, c, 'glare' if c < BLURT2 + 24 else 'shock', 'shout' if c < BLURT2 + 24 else 'wavy', dict(rsh=lerp(14, -125, s) if c < BLURT2 + 24 else 20, rel=-10 if c < BLURT2 + 24 else -60, lsh=lerp(14, 125, s) if c < BLURT2 + 24 else 14,
                                                        lel=10, torso=lerp(0, 8, s), head=-6), x=1125, f_=-1, red=red)

    def txt(ctx):
        label(ctx, "#1: ONE QUESTION", 540, 330, 96, WHITE, 0.02, pop(c, 0, 6))
        if ASK2 <= c < TREM2:
            label2(ctx, "\"What did you", "do today?\"", WHITE, pop(c, ASK2, ASK2 + 5), 118, col2=CYAN, y=1440)
        elif BLURT2 <= c < PALM2 + 4:
            label2(ctx, "\"NOT BUYING", "YOU A GIFT!!\"", WHITE, pop(c, BLURT2, BLURT2 + 5), 132, col2=GREEN, y=1440)
        elif c >= PALM2 + 4:
            label(ctx, "*FACEPALM*", 540, 1450, 140, ORANGE, -0.02, pop(c, PALM2 + 4, PALM2 + 8))
    return hyb(f, (1165, 1300, 1.0 + 0.03 * eio(c / 150)), room(c), chars, txt, shake=shake_at(c, [BLURT2, PALM2 + 4], 5, 6))


# ------------------------------------------------------------------ shot 3: low-angle Dutch - #2 the cookies
STUFF3, ASK3, MMF3, DIVE3 = 8, 34, 58, 86


def s3(f):
    c = f - 240   # 0..119

    def chars(ctx):
        mx, kx = 880, 1155
        dv = c >= DIVE3
        u = spring(c, DIVE3, 8) if dv else 0
        dx = lerp(1440, 1580, min(1.04, u))
        shadows(ctx, [(mx, 130), (kx, 110), (dx, 150)])
        full = c >= STUFF3 + 4
        sh = math.sin(clamp((c - STUFF3) / 14) * math.pi) if c >= STUFF3 else 0
        arm = spring(c, 0, 8) * (1 - spring(c, ASK3 - 6, 8))
        if dv:
            d = dad(ctx, c, 'shock', 'forced', dict(rsh=-100 + 4 * math.sin(c * 1.4), rel=-8, lsh=100, lel=8, head=3 * math.sin(c * 0.9)), x=dx, f_=-1)
            for e in (-1, 1):
                sweat(ctx, d['head'][0] + e * d['R'] * 1.1, d['head'][1] - d['R'] * (0.5 + 0.2 * e), c + 20 * e, 1.0)
            if c < DIVE3 + 10:
                DB.zoom_lines(ctx, dx - 40, GND - 220, (c - DIVE3) / 10, 1)
        else:
            d = dad(ctx, c, 'glare' if c < ASK3 - 6 else 'happy', 'flat' if c < ASK3 - 6 else 'forced',
                    dict(rsh=lerp(14, 84, arm) + 10 * sh, rel=lerp(-15, -6, arm), torso=lerp(0, 10, arm)), x=1425, f_=-1)
        m = mom(ctx, c, 'normal' if c < MMF3 else 'smug', 'flat' if not (ASK3 <= c < MMF3 and (c // 5) % 2) else 'open', dict(rsh=52, rel=-110, head=6 if c >= ASK3 else 0, torso=6 if c >= ASK3 else 0), x=mx, f_=1)
        with HY.prop3d():
            DS.mug(ctx, m, 1, c)
        mm = c >= MMF3
        k = kid(ctx, c, 'shock' if c < ASK3 else ('happy' if not mm else 'glare'), 'flat',
                dict(head=-4 + (5 * math.sin(c * 1.3) if mm else 0), rsh=lerp(14, -130, spring(c, MMF3 + 8, 8)) if mm else 14, rel=-6, lsh=14), x=kx + (3 * math.sin(c * 2.2) if mm else 0), f_=-1, red=0.35)
        if full:
            puffed(ctx, k, -1, c, 0.35, mouth_=not mm, crumbs=True)
            hx_, hy = k['head']; R = k['R']
            with HY.prop3d():     # a cookie half sticking out of the mouth
                cookie(ctx, hx_ - R * 0.12, hy + R * 0.5 + (4 * math.sin(c * 1.6) if mm else 0), R * 0.24)
            if mm:                # crumb spray
                for i in range(9):
                    v = ((c - MMF3) * 0.06 + i * 0.137) % 1
                    a = math.pi + (i - 4) * 0.16
                    ellipse(ctx, hx_ - R * 0.2 + 230 * v * math.cos(a), hy + R * 0.5 + 180 * v * math.sin(a) + 90 * v * v, 7, 6); setc(ctx, hx('c9803a')); ctx.fill()
        else:
            puffed(ctx, k, -1, c, 0.6)
        if c < ASK3 - 4:
            with HY.prop3d():
                for i in range(2):
                    cookie(ctx, d['front'][0] - 18, d['front'][1] - 20 + 26 * i, 24)

    def txt(ctx):
        label(ctx, "#2: THE COOKIES", 540, 330, 96, WHITE, -0.02, pop(c, 0, 6))
        if STUFF3 <= c < ASK3:
            label(ctx, "*STUFF!*", 540, 1460, 150, ORANGE, 0.03, pop(c, STUFF3, STUFF3 + 4))
        elif ASK3 <= c < MMF3:
            label(ctx, "\"What was that?\"", 540, 1460, 124, WHITE, -0.02, pop(c, ASK3, ASK3 + 5))
        elif MMF3 <= c < DIVE3:
            label2(ctx, "\"MMFF... THE", "FRIDGE!!\"", WHITE, pop(c, MMF3, MMF3 + 5), 124, col2=GREEN, y=1450)
        elif c >= DIVE3:
            label2(ctx, "\"NOTHING", "HERE!!\"", WHITE, pop(c, DIVE3 + 3, DIVE3 + 8), 136, col2=ORANGE, y=1450)
    cx = lerp(1180, 1270, eio(clamp((c - DIVE3) / 14)))
    return hyb(f, (cx, 1320, 1.02 + 0.04 * c / 120), room(c), chars, txt, rot=-4, sy=H / 2 + 50, shake=shake_at(c, [STUFF3, DIVE3 + 4], 5, 6))


# ------------------------------------------------------------------ shot 4: macro insert - #3 the drawing
DRAW4, SAY4, SNATCH4 = 4, 30, 58


def wob(ctx, pts, u, col, w=15):
    """crayon polyline revealed 0..1"""
    if u <= 0:
        return
    seg = [math.hypot(pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1]) for i in range(len(pts) - 1)]
    left = sum(seg) * clamp(u)
    ctx.new_path(); ctx.move_to(*pts[0])
    for i, s in enumerate(seg):
        if left <= 0:
            break
        t = min(1, left / s); left -= s
        ctx.line_to(pts[i][0] + (pts[i + 1][0] - pts[i][0]) * t, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * t)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND); setc(ctx, col); ctx.set_line_width(w); ctx.stroke()


def drawing(ctx, c):
    """crayon treasure map on paper, centred at 0,0 (760 x 620)"""
    poly(ctx, [(-380, -305), (376, -312), (384, 306), (-374, 312)]); fl(ctx, hx('fffdf2'), 5)
    wob(ctx, [(60, 250), (60, -90), (250, -90), (250, 250), (60, 250)], 1, RED, 16)             # fridge
    wob(ctx, [(60, 20), (250, 20)], 1, RED, 13); wob(ctx, [(88, -50), (88, -8)], 1, RED, 13)
    u = clamp((c - DRAW4) / 8); wob(ctx, [(100, -98), (100, -190), (212, -190), (212, -98), (100, -98)], u, PINK, 16)  # gift
    u = clamp((c - DRAW4 - 8) / 5); wob(ctx, [(156, -190), (156, -98)], u, hx('f0a800'), 14)
    u2 = clamp((c - DRAW4 - 10) / 5); wob(ctx, [(156, -194), (122, -228), (156, -196), (192, -228), (156, -194)], u2, hx('f0a800'), 13)
    u = clamp((c - DRAW4 - 14) / 9); wob(ctx, [(-250, 60), (-190, -60), (-90, -135), (60, -145)], u, BLUE, 20)          # arrow
    u = clamp((c - DRAW4 - 22) / 4); wob(ctx, [(14, -190), (66, -145), (12, -100)], u, BLUE, 20)
    ctx.select_font_face(TITLE_FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    ctx.save(); ctx.translate(-160, 150); ctx.rotate(-0.06); ctx.set_font_size(88)
    for t, yy in (("MOM'S", 0), ("GIFT!", 84)):
        e = ctx.text_extents(t); ctx.move_to(-e.x_advance / 2, yy); ctx.text_path(t); setc(ctx, PURPLE); ctx.fill()
    ctx.restore()


def s4(f):
    c = f - 360   # 0..84

    def txt(ctx):
        old = (soft3d.ON[0], sketch.ON[0]); soft3d.ON[0], sketch.ON[0] = False, True
        with HY.prop3d():
            poly(ctx, [(-60, 560), (1140, 560), (1140, 1980), (-60, 1980)]); lin(ctx, 0, 560, 0, 1920, [(0, hx('c98a52')), (1, hx('e8b27a'))]); ctx.fill()
            for k in range(6):
                ctx.move_to(-60, 700 + 210 * k); ctx.curve_to(300, 680 + 210 * k, 800, 725 + 210 * k, 1140, 700 + 210 * k)
            ctx.set_source_rgba(0.45, 0.2, 0.05, 0.25); ctx.set_line_width(4); ctx.stroke()
            for k, cc in enumerate((GREEN, GOLD, RED)):     # loose crayons
                ctx.save(); ctx.translate(250 + 190 * k, 1290 + 24 * (k % 2)); ctx.rotate(0.5 - 0.45 * k)
                rect_r(ctx, -66, -15, 120, 30, 6); fl(ctx, cc, 3); poly(ctx, [(54, -15), (54, 15), (84, 0)]); fl(ctx, cc, 3); ctx.restore()
        g = c - SNATCH4
        off = 1300 * eio(clamp((g - 5) / 9)) if g >= 5 else 0
        sq = 1 - 0.22 * eio(clamp(g / 6)) if g >= 0 else 1
        ctx.save(); ctx.translate(530 + off, 880 - off * 0.2); ctx.rotate(-0.04 + off * 0.0005); ctx.scale(sq * 1.08, 1.08)
        with HY.prop3d():
            soft_shadow(ctx, lambda cc, s: cc.rectangle(-380 - s / 2, -306 - s / 2, 760 + s, 614 + s), 14, 18, 0.35)
            drawing(ctx, c)
        if g >= 0:       # crumple creases
            for i in range(6):
                ctx.move_to(370, -60 + 30 * i); ctx.line_to(230 - 60 * (i % 3), -200 + 90 * i)
            setc(ctx, (0.4, 0.35, 0.4, 0.5)); ctx.set_line_width(5); ctx.stroke()
        ctx.restore()
        # kid's hand + blue crayon
        tip = [(0, (640, 780)), (DRAW4 + 8, (760, 690)), (DRAW4 + 14, (270, 950)), (DRAW4 + 22, (590, 725)), (SAY4 + 2, (600, 770)), (SAY4 + 10, (330, 1180))]
        for (t0, a), (t1, b) in zip(tip, tip[1:]):
            if t0 <= c <= t1:
                q = eio((c - t0) / (t1 - t0)); tx, ty = lerp(a[0], b[0], q), lerp(a[1], b[1], q); break
        else:
            tx, ty = tip[-1][1]
        if c < SAY4:
            tx += 8 * math.sin(c * 2.1); ty += 8 * math.cos(c * 2.6)
        if g >= 2:
            ty += 900 * eio(clamp((g - 2) / 8))
        hx_, hy_ = tx - 70, ty + 120
        with HY.prop3d():
            ctx.save(); ctx.translate(hx_, hy_); ctx.rotate(math.atan2(ty - hy_, tx - hx_)); L = math.hypot(tx - hx_, ty - hy_)
            rect_r(ctx, 0, -15, L - 34, 30, 6); fl(ctx, BLUE, 3); poly(ctx, [(L - 36, -15), (L - 36, 15), (L, 0)]); fl(ctx, BLUE, 3); ctx.restore()
            ctx.new_path(); ctx.move_to(hx_ - 40, hy_ - 40); ctx.line_to(hx_ - 380, hy_ + 760); ctx.line_to(hx_ - 130, hy_ + 820); ctx.line_to(hx_ + 50, hy_ + 30); ctx.close_path()
            fl(ctx, KIDC['shirt'], 5); ellipse(ctx, hx_, hy_, 60, 52); fl(ctx, KIDC['skin'], 5)
        # Dad's hand
        if g >= -4:
            u = spring(c, SNATCH4 - 4, 7)
            mx, my = lerp(1350, 850, min(1.05, u)) + off, 850 - off * 0.2
            with HY.prop3d():
                ctx.new_path(); ctx.move_to(mx + 50, my - 60); ctx.line_to(mx + 800, my - 190); ctx.line_to(mx + 800, my + 140); ctx.line_to(mx + 50, my + 70); ctx.close_path(); fl(ctx, DADC['shirt'], 5)
                ellipse(ctx, mx + 10, my, 92, 78); fl(ctx, DADC['skin'], 5)
                for j in range(4):
                    rect_r(ctx, mx - 100, my - 62 + 31 * j, 106, 29, 14); fl(ctx, DADC['skin'], 4)
        soft3d.ON[0], sketch.ON[0] = old
        if c >= SNATCH4 + 10:
            life.react_bubble(ctx, KIDC, P(eye='shock', mouth='wavy', head=6), c, SNATCH4 + 10, x=540, y=880, r=170, ring=GREEN)
        label(ctx, "#3: THE DRAWING", 540, 330, 96, WHITE, 0.02, pop(c, 0, 6))
        if DRAW4 <= c < SAY4:
            label(ctx, "*scribble scribble*", 540, 1440, 115, WHITE, -0.02, pop(c, DRAW4, DRAW4 + 5))
        elif SAY4 <= c < SNATCH4:
            label2(ctx, "\"I didn't SAY", "anything!\"", WHITE, pop(c, SAY4, SAY4 + 5), 120, col2=GREEN, y=1440)
        elif c >= SNATCH4:
            label(ctx, "*SNATCH!*", 540, 1440, 150, ORANGE, 0.03, pop(c, SNATCH4, SNATCH4 + 4))
    return hyb(f, (900, 1150, 2.0), room(c), lambda ctx: None, txt, fg=False, blur_bg=13, shake=shake_at(c, [SNATCH4], 5, 5))


# ------------------------------------------------------------------ shot 5: close-up - about to burst
SHOUT5, DADB5 = 14, 30


def s5(f):
    c = f - 445   # 0..64

    def txt(ctx):
        old = (soft3d.ON[0], sketch.ON[0]); soft3d.ON[0], sketch.ON[0] = False, True
        amp = 2 + 5 * clamp(c / 50)
        cx, cy, Rt = 540 + amp * math.sin(c * 2.3), 1000 + amp * 0.5 * math.cos(c * 2.9), 195 * (1 + 0.05 * clamp(c / 60))
        red = 0.5 + 0.6 * clamp(c / 40)
        ctx.new_path(); ctx.move_to(cx - 300, H + 20); ctx.curve_to(cx - 310, 1420, cx - 260, 1200, cx - 60, 1150); ctx.line_to(cx + 60, 1150)
        ctx.curve_to(cx + 260, 1200, cx + 310, 1420, cx + 300, H + 20); ctx.close_path(); fl(ctx, KIDC['shirt'], 8)
        steam(ctx, cx, cy - 60, c, 2.0)
        ctx.save(); ctx.rectangle(0, 0, W, cy + Rt * 0.9); ctx.clip()
        face(ctx, flushed(red), P(eye='shock' if c < SHOUT5 else 'glare', mouth='flat' if c < SHOUT5 else 'forced', head=3 * math.sin(c * 1.2)), cx, cy, Rt)
        ctx.restore()
        if c < SHOUT5:
            puffed(ctx, dict(head=(cx, cy), R=Rt), 1, c, red)
        sweat(ctx, cx - Rt * 1.12, cy - Rt * 0.5, c, 1.3)
        twitch(ctx, cx + Rt * 1.15, cy - Rt * 1.0, c, 1.4)
        soft3d.ON[0], sketch.ON[0] = old
        if c >= DADB5:
            life.react_bubble(ctx, DADC, P(eye='shock', mouth='forced', head=5 * math.sin(c * 0.6)), c, DADB5, x=825, y=600, r=105, ring=ORANGE)
        if c >= SHOUT5:
            label2(ctx, "\"CAN'T...", "HOLD... IT!!\"", WHITE, pop(c, SHOUT5, SHOUT5 + 5), 130, col2=RED, y=1440)
    return hyb(f, (1050, 1200, 1.9), room(c), lambda ctx: None, txt, fg=False, blur_bg=14)


# ------------------------------------------------------------------ shot 6: medium - twist
ASK6, HUSH6, BLURT6, FALL6, BONK6, EMPTY6, THIS6, TW6 = 4, 36, 56, 84, 92, 103, 122, 128


def s6(f):
    c = f - 510   # 0..167
    MX, KX, DX = 850, 1130, 1415

    def chars(ctx):
        shadows(ctx, [(MX, 130), (KX, 110), (DX, 140)])
        bl = BLURT6 <= c < FALL6
        s = spring(c, BLURT6, 8)
        if c < BLURT6:
            q = clamp((c - 10) / 40)
            d = dad(ctx, c, 'happy' if c < 14 else 'shock', 'forced', dict(rsh=14 + 4 * math.sin(c * 2), lsh=14, head=4 * math.sin(c * (0.4 + q))), x=DX + 4 * q * math.sin(c * 2.2))
            for j in range(1 + int(2 * q)):
                sweat(ctx, d['head'][0] + (-1) ** j * d['R'] * 1.1, d['head'][1] - d['R'] * (0.5 - 0.1 * j), c + 37 * j, 1.0)
        elif bl:
            d = dad(ctx, c, 'glare', 'shout', dict(rsh=lerp(14, -140, s), rel=-6, lsh=lerp(14, 100, s), lel=6, head=-8 + 4 * math.sin(c * 0.9), torso=-4), x=DX + 3 * math.sin(c * 2.1))
        else:
            hit = math.exp(-max(0, c - BONK6) * 0.2) * 14 if c >= BONK6 else 0
            d = dad(ctx, c, 'shock', 'open', dict(rsh=20, rel=-30, torso=8 if c >= EMPTY6 else 0, head=hit + (10 if EMPTY6 <= c < THIS6 else 0)), x=DX)
        # kid
        if c < BLURT6:
            k = kid(ctx, c, 'shock', 'flat', dict(lsh=-95, lel=-62, rsh=95, rel=62), x=KX, f_=1, red=0.5)
            puffed(ctx, k, 1, c, 0.5)
        else:
            k = kid(ctx, c, 'shock' if c >= FALL6 or c < BLURT6 + 8 else 'glare', 'open' if c >= FALL6 else 'shout',
                    dict(rsh=lerp(20, 100, s) if bl else 30, rel=-8, lsh=14, head=8 if EMPTY6 <= c < THIS6 else -2), x=KX, f_=1 if c < THIS6 else -1, red=0.2)
        # Mom
        th = c >= THIS6
        u = spring(c, THIS6, 9) if th else 0
        talk = (ASK6 <= c < 28 and (c // 5) % 2) or (THIS6 <= c < THIS6 + 24 and (c // 5) % 2)
        m = mom(ctx, c, ('normal' if c < BLURT6 else 'smug'), 'open' if talk else ('smile' if not th else 'grin'),
                dict(rsh=30, rel=-70, lsh=lerp(30, -118, u) if th else 30, lel=lerp(-110, -8, u) if th else -110, head=6 if c < HUSH6 else 2 + 3 * math.sin(c * 0.15)), x=MX, hold=th)
        if th:
            DB.sparkle_eyes(ctx, m, c)
        # the box tumbles off the fridge, bonks Dad, lands open + EMPTY
        if c >= FALL6:
            x0, y0 = GIFTX + 67, FTOP - 22
            hx_, hy_ = DX + 20, d['head'][1] - d['R'] * 0.9
            if c < BONK6:
                q = (c - FALL6) / (BONK6 - FALL6); gift(ctx, lerp(x0, hx_, q), lerp(y0, hy_, q) - 70 * math.sin(q * math.pi), 1.0, -0.8 * q)
            elif c < EMPTY6 - 2:
                q = (c - BONK6) / (EMPTY6 - 2 - BONK6); gift(ctx, lerp(hx_, 1290, q), lerp(hy_, GND + 24, q * q) - 60 * math.sin(q * math.pi), 1.0, lerp(-0.8, -6.28, q))
            else:
                gift(ctx, 1290, GND + 24, 0.95, 0, 1)
            if BONK6 <= c < BONK6 + 16:
                DB.dizzy(ctx, d['head'][0], d['head'][1] - d['R'] * 1.15, c)

    def txt(ctx):
        if ASK6 <= c < HUSH6 + 4:
            label2(ctx, "\"Honey?", "You OK?\"", WHITE, pop(c, ASK6, ASK6 + 5), 126, col2=PURPLE, y=1440)
        elif BLURT6 <= c < BONK6:
            label2(ctx, "\"IT'S A SCARF!!", "ON THE FRIDGE!!\"", WHITE, pop(c, BLURT6, BLURT6 + 5), 124, col2=RED, y=1440)
        elif BONK6 <= c < EMPTY6:
            label(ctx, "*BONK!*", 540, 1450, 150, ORANGE, 0.03, pop(c, BONK6, BONK6 + 4))
        elif EMPTY6 <= c < THIS6:
            label(ctx, "\"...EMPTY?!\"", 540, 1450, 144, GOLD, -0.02, pop(c, EMPTY6, EMPTY6 + 5))
        elif c >= THIS6:
            label2(ctx, "\"You mean", "THIS one?\"", WHITE, pop(c, THIS6, THIS6 + 5), 128, col2=GOLD, y=1440)
        if c >= TW6:
            card(ctx, 'p2', f, 510 + TW6)
    zt = eio(clamp((c - THIS6) / 18)); cx = lerp(1175, 985, zt)
    return hyb(f, (cx, 1310, 1.0 + 0.03 * eio(c / 168) + 0.12 * zt), room(c, c < FALL6), chars, txt, shake=shake_at(c, [BLURT6, BONK6], 6, 6))


def s_loop(f):
    return s1(f, f - 678 + 2)


SHOTS = [(0, s1), (90, s2), (240, s3), (360, s4), (445, s5), (510, s6), (678, s_loop)]
CUTS = [90, 240, 360, 445, 510, 678]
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
                        "-i", "out/gift_secret_audio.wav", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest",
                        "-movflags", "+faststart", out], check=True)
