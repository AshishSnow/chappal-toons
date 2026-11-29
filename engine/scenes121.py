"""'WATCHING MY LITTLE BROTHER FOR 5 MINUTES'. Original, general-audience comedy short, 22s.
STYLE TEST (one-off, Nov 2026): minimal flat 'cute blob' look instead of the sketch family style - an ORIGINAL chubby
hamster mascot with thick clean black outlines, flat colours, solid ground shadows and an almost empty cream set.
Joke shape: deadpan calm while everything around him is chaos ("...it's fine." *sip*).
Hook:   big hamster sitting on the floor sipping tea, deadpan, while the toaster next to him is ON FIRE and his little
        brother scribbles on the wall -> "...it's fine." + caption 'WATCHING MY LITTLE BROTHER FOR 5 MINUTES:'
Beat 1: MINUTE 1: crayon scribbles all over the wall *scribble scribble* -> *sip*
Beat 2: MINUTE 3: a whole cereal box poured on his head, buried to the neck -> "...fine." *sip*
Beat 3: MINUTE 5: the toaster bursts into flames, brother bouncing on the couch with a pot on his head -> *sip*
Close-up: the one face shot, eye twitching, tea shaking, flames reflected "IT'S... FINE."
Twist:  *click* Mom: "I'm HOME! ...WHAT HAPPENED?!" -> he points at the brother -> PLOT TWIST: HE LEARNED FROM THE BEST.
        brother sitting in the identical pose with a tiny cup "...it's fine." *sip* -> Mom twitches, grabs a mug and sits
        between them: three deadpan blobs sipping in front of the fire "...it's fine." -> hook loop."""
from eng3 import *
import sys, subprocess, random
from scenes6 import pop, shake_at
import scenes13
from scenes13 import card as _card13

_F = [0.0]
INKC = hx('1b1a1f')
BG = hx('fbf5ea'); FLOORC = hx('f1e6d2')
HAM = hx('f3a64a'); HAMD = hx('d9862c'); BELLY = hx('fff6e6')
BRO = hx('9fb4d8'); BROD = hx('7d93bb')
MOMC = hx('f6b3b8'); MOMD = hx('dd8d95')
RED = hx('e8432e'); ORANGE = hx('f5a23a'); YEL = hx('ffd84a'); PINK = hx('ff8fb1'); MINT = hx('6fd6b0'); BLUE = hx('4a8cff')
WHITE = (1, 1, 1); PURPLE = hx('8a5cff')
N = 660
GY = 1300            # floor line (ground for everyone)
LW = 9               # thick clean outline

CAPS = {'p1': [[("WATCHING MY LITTLE", OUT)], [("BROTHER FOR ", OUT), ("5 MINUTES:", RED)]],
        'p2': [[("PLOT TWIST:", RED)], [("HE LEARNED FROM", OUT)], [("THE BEST.", PURPLE)]]}
scenes13.CAPS = CAPS
card = _card13


def eio(t):
    return 0.5 - 0.5 * math.cos(math.pi * clamp(t))


def cam(ctx, cx, cy, z, shake=0):
    t = _F[0]
    dx = 3 * math.sin(t * 0.05) + shake * 0.55 * (math.sin(t * 2.3) + math.sin(t * 3.9 + 1.3))
    dy = 3 * math.sin(t * 0.07 + 2) + shake * 0.55 * (math.sin(t * 2.9 + 0.7) + math.sin(t * 4.3))
    ctx.translate(W / 2 + dx, H / 2 + dy); ctx.scale(z, z); ctx.translate(-cx, -cy)


def ol(ctx, col, w=LW):
    """flat fill + thick clean outline"""
    setc(ctx, col); ctx.fill_preserve()
    ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    setc(ctx, INKC); ctx.set_line_width(w); ctx.stroke()


def line(ctx, w=LW, col=INKC):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    setc(ctx, col); ctx.set_line_width(w); ctx.stroke()


def rrect(ctx, x, y, w, h, r):
    ctx.new_path(); ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0); ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi); ctx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); ctx.close_path()


def lab(ctx, s, y, size, t=1.0, col=INKC, ang=0.0, x=540):
    """clean dark text with a white outline (fits the flat look)"""
    if t <= 0:
        return
    sc = 0.5 + 0.5 * eout(min(1, t * 2)) + 0.08 * math.sin(min(1, t) * math.pi)
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    text(ctx, s, 0, 0, size, col, outline=WHITE, ow=16, ang=ang, shadow=False, maxw=880)
    ctx.restore()


# ------------------------------------------------------------------ the blob hamsters (original mascot)
def mug(ctx, x, y, s=1.0, a=0.0, col=PINK, steam=True, lf=0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    ctx.new_path(); ctx.arc(34, 0, 16, -1.4, 1.4); line(ctx, 22); ctx.new_path(); ctx.arc(34, 0, 16, -1.4, 1.4); line(ctx, 9, col)
    rrect(ctx, -32, -36, 64, 72, 12); ol(ctx, col, 7)
    ctx.new_path(); ctx.move_to(-14, -10); ctx.line_to(-14, 14); line(ctx, 6, WHITE)
    ctx.restore()
    if steam:
        for k in range(2):
            ox = x - 10 * s + 22 * k * s
            ctx.new_path(); ctx.move_to(ox, y - 48 * s)
            ctx.curve_to(ox - 14 * s, y - 70 * s - 5 * math.sin(lf * 0.2 + k), ox + 14 * s, y - 84 * s, ox, y - 108 * s)
            line(ctx, 5 * s, (0.6, 0.6, 0.6))


def blob(ctx, x, s, col, dcol, eye='flat', mouth='flat', mug_at=None, sip=0.0, lf=0, bow=False, look=0.0,
         arms='mug', squash=0.0, cup_col=PINK, hat=False, crayon=None, twitch=False, shake=0.0, shadow=True):
    """chubby hamster sitting on the floor. (x, GY) = ground centre. sip 0..1 lifts the mug to the mouth.
    arms: 'mug' | 'up' | 'point' | 'none'"""
    ctx.save(); ctx.translate(x, GY)
    if shadow:
        ellipse(ctx, 0, 0, 150 * s, 20 * s); setc(ctx, INKC); ctx.fill()
    ctx.scale(s, s * (1 - squash)); ctx.translate(0, 0)
    br = 1 + 0.012 * math.sin(lf * 0.12 + x)
    # ears
    for sx in (-1, 1):
        ellipse(ctx, sx * 82, -218 * br, 30, 28); ol(ctx, col)
        ellipse(ctx, sx * 82, -216 * br, 15, 13); setc(ctx, PINK); ctx.fill()
    # feet
    for sx in (-1, 1):
        ellipse(ctx, sx * 62, -14, 40, 22); ol(ctx, dcol)
    # body
    ellipse(ctx, 0, -122 * br, 132, 120 * br); ol(ctx, col)
    ellipse(ctx, 0, -78, 84, 60); setc(ctx, BELLY); ctx.fill()
    if bow:
        for sx in (-1, 1):
            ctx.new_path(); ctx.move_to(40, -236); ctx.line_to(40 + sx * 44, -262); ctx.line_to(40 + sx * 44, -212); ctx.close_path(); ol(ctx, RED, 7)
        ellipse(ctx, 40, -237, 12, 12); ol(ctx, RED, 6)
    if hat:   # a cooking pot on his head
        rrect(ctx, -92, -300, 184, 86, 18); ol(ctx, hx('b8c0cc'))
        rrect(ctx, -110, -228, 220, 22, 10); ol(ctx, hx('9aa4b2'), 7)
        ctx.new_path(); ctx.move_to(-110, -270); ctx.line_to(-140, -270); line(ctx, 12)
        ctx.new_path(); ctx.move_to(110, -270); ctx.line_to(140, -270); line(ctx, 12)
    # face
    fx = look * 30
    ey = -158
    for k, sx in enumerate((-1, 1)):
        ex = fx + sx * 44
        if eye == 'wide':
            ellipse(ctx, ex, ey, 24, 26); ol(ctx, WHITE, 6)
            ellipse(ctx, ex + look * 6, ey + 2, 10, 11); setc(ctx, INKC); ctx.fill()
        elif eye == 'closed':
            ctx.new_path(); ctx.arc(ex, ey - 4, 13, 0.2, math.pi - 0.2); line(ctx, 7)
        elif eye == 'happy':
            ctx.new_path(); ctx.arc(ex, ey + 6, 13, math.pi + 0.2, -0.2); line(ctx, 7)
        else:   # 'dot' / 'flat' (deadpan half-lid)
            ellipse(ctx, ex, ey, 9, 10); setc(ctx, INKC); ctx.fill()
            if eye == 'flat':
                ctx.new_path(); ctx.move_to(ex - 17, ey - 6); ctx.line_to(ex + 17, ey - 6); line(ctx, 7)
        if twitch and k == 1 and (lf // 2) % 2 == 0:
            for a in (-0.5, 0, 0.5):
                ctx.new_path(); ctx.move_to(ex + math.sin(a) * 30, ey - math.cos(a) * 30); ctx.line_to(ex + math.sin(a) * 50, ey - math.cos(a) * 50); line(ctx, 6)
    for sx in (-1, 1):   # blush
        ellipse(ctx, fx + sx * 82, -128, 18, 10); setc(ctx, (1, 0.5, 0.55, 0.55)); ctx.fill()
    ellipse(ctx, fx, -134, 9, 6); setc(ctx, hx('ff6f8f')); ctx.fill()
    if mouth == 'open':
        ellipse(ctx, fx, -112, 14, 16); ol(ctx, hx('8a2a3a'), 6)
    elif mouth == 'w':
        ctx.new_path(); ctx.arc(fx - 9, -124, 9, 0.2, math.pi - 0.2); ctx.arc(fx + 9, -124, 9, 0.2, math.pi - 0.2); line(ctx, 5)
    elif mouth == 'wavy':
        ctx.new_path(); ctx.move_to(fx - 18, -118)
        for j in range(4):
            ctx.line_to(fx - 18 + (j + 1) * 9, -118 + (5 if j % 2 == 0 else -5))
        line(ctx, 5)
    else:
        ctx.new_path(); ctx.move_to(fx - 10, -120); ctx.line_to(fx + 10, -120); line(ctx, 5)
    # arms / props
    if arms == 'mug':
        mx, my = lerp(40, 10, sip), lerp(-80, -112, sip)
        jx = shake * 5 * math.sin(lf * 2.9)
        mug(ctx, mx + jx, my, 0.9, -0.5 * sip, cup_col, steam=sip < 0.3, lf=lf)
        for sx, dy in ((-1, 0), (1, 6)):
            ellipse(ctx, mx + jx + sx * 34, my + 10 + dy, 18, 15); ol(ctx, col, 7)
    elif arms == 'up':
        for sx in (-1, 1):
            ellipse(ctx, sx * 140, -230 + 10 * math.sin(lf * 0.7 + sx), 20, 30, sx * 0.4); ol(ctx, col, 7)
    elif arms == 'point':
        ctx.new_path(); ctx.move_to(110, -110); ctx.line_to(190, -140); line(ctx, 36); ctx.new_path(); ctx.move_to(110, -110); ctx.line_to(190, -140); line(ctx, 22, col)
        ellipse(ctx, -110, -96, 18, 15); ol(ctx, col, 7)
    if crayon is not None:
        ctx.save(); ctx.translate(-118, -150); ctx.rotate(-0.6)
        rrect(ctx, -10, -50, 20, 80, 6); ol(ctx, crayon, 6)
        ctx.restore()
        ellipse(ctx, -118, -150, 18, 15); ol(ctx, col, 7)
    ctx.restore()


# ------------------------------------------------------------------ set + props
def flame(ctx, x, yb, h, lf, seed=0):
    if h <= 0:
        return
    rnd = random.Random(seed)
    w = h * 0.42
    for layer, (col, sc) in enumerate(((RED, 1.0), (ORANGE, 0.66), (YEL, 0.36))):
        ctx.new_path(); ctx.move_to(x - w * sc, yb)
        n = 5
        for k in range(n + 1):
            u = k / n
            px = x - w * sc + 2 * w * sc * u
            tip = (0.55 + 0.45 * math.sin(u * math.pi)) * h * sc
            tip *= 1 + 0.18 * math.sin(lf * 0.9 + k * 2.1 + seed + rnd.random())
            if k % 2 == 1:
                ctx.line_to(px + 6 * math.sin(lf * 0.7 + k), yb - tip)
            else:
                ctx.line_to(px, yb - tip * 0.6)
        ctx.line_to(x + w * sc, yb); ctx.close_path()
        if layer == 0:
            ol(ctx, col, 8)
        else:
            setc(ctx, col); ctx.fill()
    for k in range(3):   # little embers
        yy = yb - h * 1.1 - ((lf * 6 + k * 40) % 120)
        ellipse(ctx, x + (k - 1) * w * 0.6 + 8 * math.sin(lf * 0.3 + k), yy, 8, 12); ol(ctx, RED, 5)


def scribbles(ctx, amt, seed=5):
    rnd = random.Random(seed)
    n = int(9 * amt)
    for k in range(n):
        x0, y0 = rnd.uniform(130, 560), rnd.uniform(700, 930)
        ctx.new_path(); ctx.move_to(x0, y0)
        for j in range(7):
            ctx.line_to(x0 + j * 22 + rnd.uniform(-6, 6), y0 + (32 if j % 2 else -32) * rnd.uniform(0.5, 1.2))
        line(ctx, 9, (RED, BLUE, MINT, PURPLE, ORANGE)[k % 5])
    if amt > 0.5:   # a little sun drawing
        ellipse(ctx, 560, 700, 40, 40); line(ctx, 10, ORANGE)


def couch(ctx, x0=120, x1=640, top=980):
    rrect(ctx, x0, top, x1 - x0, 230, 50); ol(ctx, MINT)
    rrect(ctx, x0 - 30, top + 120, 90, 190, 36); ol(ctx, hx('52c39d'))
    rrect(ctx, x1 - 60, top + 120, 90, 190, 36); ol(ctx, hx('52c39d'))
    rrect(ctx, x0 + 40, top + 180, x1 - x0 - 80, 110, 30); ol(ctx, hx('8fe3c5'))


def toaster(ctx, x, lf, fire=0.0):
    rrect(ctx, x - 120, 1060, 240, 26, 10); ol(ctx, hx('c98f5e'))   # little side table
    for sx in (-1, 1):
        ctx.new_path(); ctx.move_to(x + sx * 90, 1086); ctx.line_to(x + sx * 90, GY); line(ctx, 14)
    rrect(ctx, x - 80, 940, 160, 120, 34); ol(ctx, hx('dfe4ec'))
    for sx in (-1, 1):
        ctx.new_path(); ctx.move_to(x + sx * 30 - 20, 948); ctx.line_to(x + sx * 30 + 20, 948); line(ctx, 10)
    rrect(ctx, x + 70, 990, 24, 14, 6); ol(ctx, hx('9aa4b2'), 6)
    flame(ctx, x, 945, 230 * fire, lf, 1)


def frame_pic(ctx, x, y):
    rrect(ctx, x - 60, y - 48, 120, 96, 12); ol(ctx, YEL, 8)
    rrect(ctx, x - 40, y - 28, 80, 56, 6); ol(ctx, hx('bfe6ff'), 5)
    ctx.new_path(); ctx.move_to(x - 40, y + 20); ctx.line_to(x - 10, y - 6); ctx.line_to(x + 10, y + 12); ctx.line_to(x + 40, y - 14); line(ctx, 5, hx('52c39d'))


def door(ctx, x0, open_):
    rrect(ctx, x0, 760, 230, GY - 760 + 10, 10); ol(ctx, hx('f4d2a8'))   # opening
    w = 230 * (1 - 0.8 * open_)
    rrect(ctx, x0, 760, w, GY - 760 + 10, 10); ol(ctx, hx('ffb36b'))
    ellipse(ctx, x0 + w - 30, 1060, 11, 11); ol(ctx, YEL, 5)


def set_(ctx, lf, scrib=0.0, fire=0.0, door_open=None, cereal_box=False):
    ctx.rectangle(-2000, -2000, 6000, 6000); setc(ctx, BG); ctx.fill()
    ctx.rectangle(-2000, GY, 6000, 3000); setc(ctx, FLOORC); ctx.fill()
    ctx.new_path(); ctx.move_to(-2000, GY); ctx.line_to(4000, GY); line(ctx, 7)
    frame_pic(ctx, 380, 820)
    scribbles(ctx, scrib)
    couch(ctx)
    if door_open is not None:
        door(ctx, 820, door_open)
    toaster(ctx, 780 if door_open is None else 660, lf, fire)


def cereal_ring(ctx, x, y, a, col):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a)
    ellipse(ctx, 0, 0, 18, 14); ol(ctx, col, 5)
    ellipse(ctx, 0, 0, 6, 5); setc(ctx, BG); ctx.fill()
    ctx.restore()


def cereal_pile(ctx, cx, h, seed=4):
    rnd = random.Random(seed)
    n = int(140 * h)
    for k in range(n):
        u = rnd.uniform(-1, 1)
        x = cx + u * 260
        top = GY - h * 300 * (1 - u * u)
        y = rnd.uniform(top, GY - 8)
        cereal_ring(ctx, x, y, rnd.uniform(0, 3), (ORANGE, YEL, PINK, MINT)[k % 4])


def cereal_rain(ctx, cx, top, lf, t, seed=9):
    rnd = random.Random(seed)
    for k in range(int(30 * t)):
        x = cx + rnd.uniform(-90, 90); y = top + ((rnd.uniform(0, 300) + lf * 22) % 300)
        cereal_ring(ctx, x, y, rnd.uniform(0, 3) + lf * 0.2, (ORANGE, YEL, PINK, MINT)[k % 4])


def box(ctx, x, y, a):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a)
    rrect(ctx, -70, -110, 140, 200, 10); ol(ctx, BLUE)
    ellipse(ctx, 0, -10, 40, 40); ol(ctx, YEL, 6)
    cereal_ring(ctx, 0, -10, 0.3, ORANGE)
    ctx.restore()


# ------------------------------------------------------------------ shots
HX, BX = 330, 640   # big brother / little brother x


def hook(ctx, lf):
    set_(ctx, lf, scrib=0.35, fire=0.7)
    sip = eio(pop(lf % 60, 14, 22)) * (1 - eio(pop(lf % 60, 34, 42)))
    blob(ctx, HX, 1.3, HAM, HAMD, 'flat', 'flat', sip=sip, lf=lf)
    hop = 40 * abs(math.sin(lf * 0.3))
    ctx.save(); ctx.translate(0, -hop)
    blob(ctx, BX, 0.78, BRO, BROD, 'happy', 'open', arms='none', lf=lf, crayon=RED, shadow=False)
    ctx.restore()
    ellipse(ctx, BX, GY, 110 * (1 - hop / 160), 14); setc(ctx, INKC); ctx.fill()


def s1(ctx, f, lf=None):
    lf = f if lf is None else lf
    ctx.save(); cam(ctx, 540, 1060, 1.38 + 0.04 * eio(lf / 60)); hook(ctx, lf); ctx.restore()
    card(ctx, 'p1', f, -6 if lf == f else f - lf - 6)
    lab(ctx, "\"...it's fine.\"", 1470, 130, 1 if lf == f else pop(lf, 0, 3))


MINS = ["MINUTE 1:", "MINUTE 3:", "MINUTE 5:"]


def s2(ctx, f):
    il = f - 60   # 0..150
    i = int(min(2, il // 50)); c = il - 50 * i
    sip = eio(pop(c, 30, 36)) * (1 - eio(pop(c, 44, 50)))
    if i == 0:   # scribbles
        ctx.save(); cam(ctx, 540, 1020, 1.3)
        set_(ctx, c, scrib=eio(pop(c, 0, 26)))
        blob(ctx, HX, 1.3, HAM, HAMD, 'flat', 'flat', sip=sip, lf=c)
        bx = 640 + 120 * math.sin(c * 0.25)
        ctx.save(); ctx.translate(0, -30 * abs(math.sin(c * 0.5)))
        blob(ctx, bx, 0.78, BRO, BROD, 'happy', 'open', arms='none', lf=c, crayon=BLUE, shadow=False)
        ctx.restore()
        ctx.restore()
        lab(ctx, "*scribble scribble*" if c < 30 else "*sip*", 1470, 110 if c < 30 else 140, pop(c, 2, 6) if c < 30 else pop(c, 30, 33))
    elif i == 1:  # cereal
        h = eio(pop(c, 6, 30))
        ctx.save(); cam(ctx, 480, 1100, 1.32, shake_at(c, [30], 6, 8))
        set_(ctx, c + 50, scrib=1.0)
        blob(ctx, HX, 1.3, HAM, HAMD, 'flat', 'flat' if c < 36 else 'flat', sip=sip, lf=c)
        cereal_pile(ctx, HX, h * 0.62)
        cereal_rain(ctx, HX, 930, c, 1 - pop(c, 26, 32))
        # little brother standing on the couch tipping the box
        ctx.save(); ctx.translate(0, -230)
        blob(ctx, 520, 0.7, BRO, BROD, 'happy', 'w', arms='up', lf=c, shadow=False)
        ctx.restore()
        box(ctx, HX + 60, 880, 2.3)
        ctx.restore()
        lab(ctx, "*FWOOSH!*" if c < 30 else "\"...fine.\" *sip*", 1470, 130 if c < 30 else 120, pop(c, 4, 8) if c < 30 else pop(c, 30, 33))
    else:   # fire + pot hat + couch bounce
        fire = eio(pop(c, 0, 10))
        ctx.save(); cam(ctx, 560, 1040, 1.3, shake_at(c, [0], 10, 14))
        set_(ctx, c + 100, scrib=1.0, fire=0.4 + 0.8 * fire)
        cereal_pile(ctx, HX, 0.9)
        blob(ctx, HX, 1.3, HAM, HAMD, 'flat', 'flat', sip=sip, lf=c)
        hop = 160 * abs(math.sin(c * 0.22))
        ctx.save(); ctx.translate(0, -290 - hop)
        blob(ctx, 460, 0.72, BRO, BROD, 'happy', 'open', arms='up', lf=c, hat=True, shadow=False)
        ctx.restore()
        ctx.restore()
        lab(ctx, "*WHOOMPH!*" if c < 30 else "*sip*", 1470, 130 if c < 30 else 140, pop(c, 0, 3) if c < 30 else pop(c, 30, 33))
    lab(ctx, MINS[i], 520, 110, pop(c, 0, 4), RED, -0.03)


def s3(ctx, f):
    """the one close-up: eye twitch, tea shaking, flames reflected"""
    il = f - 210   # 0..70
    ctx.set_source(vgrad(ctx, 0, 0, 0, H, [(0, hx('ffd6a0')), (1, hx('ff9a5a'))])); ctx.paint()
    for k in range(6):
        flame(ctx, 90 + k * 180, 1900, 380 + 60 * math.sin(k * 1.7), il + k * 5, k)
    ctx.save(); cam(ctx, 540, 1250, 1.6 + 0.12 * eio(il / 70), 4 if il > 30 else 0)
    ctx.translate(0, 120)
    blob(ctx, 540, 1.6, HAM, HAMD, 'flat', 'wavy', sip=0.0, lf=il, twitch=il > 20, shake=1.0 if il > 20 else 0.3, shadow=False)
    ctx.restore()
    lab(ctx, "\"IT'S...", 1380, 130, pop(il, 3, 7))
    if il >= 32:
        lab(ctx, "...FINE.\"", 1500, 150, pop(il, 32, 36), RED, 0.03)


def s4(ctx, f):
    """Mom gets home"""
    il = f - 280   # 0..100
    dop = eio(pop(il, 4, 12))
    ctx.save(); cam(ctx, 580, 1060, 1.2, shake_at(il, [40], 8, 14))
    set_(ctx, il, scrib=1.0, fire=1.1, door_open=dop)
    cereal_pile(ctx, HX - 60, 0.9)
    shock = il >= 40
    hop = 60 * abs(math.sin(il * 0.3))
    ctx.save(); ctx.translate(0, -200 - hop)
    blob(ctx, 470, 0.66, BRO, BROD, 'happy', 'open', arms='up', lf=il, hat=True, shadow=False)
    ctx.restore()
    blob(ctx, 920, 1.15, MOMC, MOMD, 'wide' if shock else 'happy', 'open', arms='up' if shock else 'none', bow=True, lf=il, look=-0.6)
    pointing = il >= 62
    blob(ctx, HX - 40, 1.15, HAM, HAMD, 'flat', 'flat', arms='point' if pointing else 'mug', lf=il, look=0.5 if pointing else 0)
    ctx.restore()
    if il < 40:
        lab(ctx, "\"I'm HOME!\"", 1470, 130, pop(il, 6, 10))
    elif il < 62:
        lab(ctx, "\"WHAT HAPPENED?!\"", 1470, 120, pop(il, 40, 43), RED)
    else:
        lab(ctx, "*points*", 1470, 130, pop(il, 62, 65))


def s5(ctx, f):
    lf = f - 380
    if lf >= 250:
        return s1(ctx, f, f - 630)
    if lf < 110:   # brother in the identical pose
        ctx.save(); cam(ctx, 560, 1100, 1.5 - 0.1 * eio(lf / 110), 0)
        set_(ctx, lf, scrib=1.0, fire=1.0)
        cereal_pile(ctx, 230, 0.6)
        sip = eio(pop(lf, 50, 58)) * (1 - eio(pop(lf, 70, 78)))
        blob(ctx, 600, 0.85, BRO, BROD, 'flat', 'flat', sip=sip, lf=lf, cup_col=MINT)
        ctx.restore()
        card(ctx, 'p2', lf, 6)
        lab(ctx, "\"...it's fine.\"" if lf < 50 else "*sip*", 1470, 130, pop(lf, 12, 16) if lf < 50 else pop(lf, 50, 53))
        return
    il = lf - 110   # 0..140: Mom twitches, grabs a mug, all three sit and sip
    ctx.save(); cam(ctx, 530, 1080, 1.16, shake_at(il, [30], 6, 10))
    set_(ctx, lf, scrib=1.0, fire=1.2)
    cereal_pile(ctx, 150, 0.5, 7)
    sit = il >= 30
    sip = eio(pop(il % 50, 30, 36)) * (1 - eio(pop(il % 50, 42, 48))) if il >= 40 else 0
    blob(ctx, 230, 0.95, HAM, HAMD, 'flat', 'flat', sip=sip, lf=il)
    if sit:
        blob(ctx, 540, 1.0, MOMC, MOMD, 'flat', 'flat', sip=sip, lf=il, bow=True, cup_col=YEL, squash=0.15 * (1 - eio(pop(il, 30, 36))))
    else:
        blob(ctx, 540, 1.0, MOMC, MOMD, 'wide', 'wavy', arms='none', lf=il, bow=True, twitch=True)
    blob(ctx, 830, 0.8, BRO, BROD, 'flat', 'flat', sip=sip, lf=il, cup_col=MINT)
    ctx.restore()
    if il < 30:
        lab(ctx, "*twitch*", 1470, 130, pop(il, 2, 5))
    elif il < 60:
        lab(ctx, "*FLOMP.*", 1470, 130, pop(il, 30, 33))
    else:
        lab(ctx, "\"...it's fine.\"", 1470, 130, pop(il, 60, 64))


SHOTS = [(0, s1), (60, s2), (210, s3), (280, s4), (380, s5)]
CUTS = (60, 110, 160, 210, 280, 380, 490, 630)


def render1(f):
    _F[0] = f
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    ctx = cairo.Context(s)
    fn = [fn for st, fn in SHOTS if st <= f][-1]
    fn(ctx, f)
    for c in CUTS:
        if c <= f < c + 3:
            ctx.rectangle(0, 0, W, H); setc(ctx, (1, 1, 1, 0.25 * (1 - (f - c) / 3))); ctx.fill()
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
                              "-i", "out/little_brother_audio.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-profile:v", "high", "-level", "4.2",
                              "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-g", "30", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                              "-shortest", "-movflags", "+faststart", sys.argv[2]], stdin=subprocess.PIPE)
        for f in range(N):
            p.stdin.write(bytes(render(f).get_data()))
        p.stdin.close(); p.wait()
