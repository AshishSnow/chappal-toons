"""'GRANDMA'S COOKIE TIN'. Original, general-audience comedy short, 22s (cosy Grandma's living room, December).
Shape (winners in the good slots: sled 'AGAIN!!' 1002, frozen car 1621, neighbour's lights 2291): a confident mission
-> 3 escalating tries -> the prize is NOT what he thought -> twist: the grown-up had the real thing all along.
Hook:   Grandma's living-room medium shot: the kid on tiptoe on a wobbly chair + book tower, fingertips just under the
        cookie tin on top of the hutch "ALMOST... GOT IT...!" + caption 'GRANDMA'S COOKIE TIN:'; Grandma snoozing in her
        armchair, cat asleep, snow outside.
Beat 1: wide: #1 THE CHAIR - drags a chair *scrrrape*, climbs, stretches -> way too short "...NOPE."
Beat 2: low-angle Dutch: #2 THE BOOKS - *thunk thunk thunk*, wobble, fingertip touches the tin -> it scoots AWAY "NOOO!"
Beat 3: medium: #3 THE BROOM - *poke poke* -> the tin drops into his arms *CLANG!!* -> Grandma bubble *SNORT!* -> freeze
        -> she snores on -> "...phew."
Insert: macro: the tin lid *POP!* -> thread spools, buttons, pincushion, measuring tape "...BUTTONS?!"
Close-up (the one face shot): the kid "WHERE ARE THE COOKIES?!" (shout)
Twist:  wide: Grandma, wide awake and smug, lifts the lid of her SEWING BASKET -> it's full of glowing cookies *TA-DA!*
        PLOT TWIST: THE COOKIES ARE IN THE SEWING BASKET. kid "...WHAT?!" -> *crunch* -> she tosses him one
        "Nice try, sweetie." -> hook loop."""
from eng3 import *
import doodle, sys, subprocess, random
import numpy as np, cv2
from doodle import INK, fl, ink, draw
from scenes6 import pop, sparkle, shake_at
from scenes32 import label, rect_r, face, rays
from scenes48 import label2
from scenes58 import sweat, twitch
import scenes112 as LR
import scenes135 as BD
import scenes13
from scenes13 import card as _card13
import life
from life import blink, spring, breathe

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
TINB = hx('2f6fd6'); TIND = hx('2453a8'); WOOD = hx('b8794a'); WOODD = hx('8e5a34'); WICK = hx('e2b26e')
KID = dict(doodle.BOY, hood=False, shades=False, shirt=hx('ff3b5c'), pants=hx('3d7bff'), shoes=hx('ffffff'))
GRAN = dict(doodle.NMOM, hair=hx('dcdce6'), shirt=hx('b98cff'), pants=hx('5a4a8a'), shoes=hx('ff6b8a'), glasses=hx('8a3cff'))
N = 660
FLOOR, GND, SEAT = LR.FLOOR, LR.GND, LR.SEAT
KK = 0.95
ARMX = 760                 # Grandma's armchair
BASX, BASY = 470, 1330     # sewing basket on the side table
HX0, HX1, HTOP = 1400, 1780, 824   # hutch
TINX0, TINX1 = 1490, 1640  # tin on top of the hutch (before / after it scoots)
CHX, CHS = 1290, 1180      # chair x, seat top
BOOK = 34

CAPS = {'p1': [[("GRANDMA'S ", OUT), ("COOKIE TIN:", BLUE)]],
        'p2': [[("PLOT TWIST:", RED)], [("THE COOKIES ARE IN THE ", OUT)], [("SEWING BASKET.", PURPLE)]]}
scenes13.CAPS = CAPS
card = _card13


# ------------------------------------------------------------------ props
def tin(ctx, x, y, s=1.0, a=0.0, lid=True):
    """round cookie tin, side view; (x, y) = bottom centre"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    rect_r(ctx, -92, -86, 184, 86, 14); fl(ctx, TINB, 5)
    ellipse(ctx, 0, -2, 92, 14); setc(ctx, TIND); ctx.fill()
    for j in range(4):
        sparkle(ctx, -60 + 40 * j, -44 + 10 * (j % 2), 9, WHITE)
    rect_r(ctx, -92, -24, 184, 10, 4); setc(ctx, GOLD); ctx.fill()
    if lid:
        rect_r(ctx, -98, -102, 196, 26, 10); fl(ctx, TINB, 5)
        rect_r(ctx, -98, -82, 196, 7, 3); setc(ctx, GOLD); ctx.fill()
        ellipse(ctx, 0, -102, 96, 14); fl(ctx, hx('4f8ff0'), 4)
    ctx.restore()


def book(ctx, x, y, col, a=0.0, w=150):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a)
    rect_r(ctx, -w / 2, -BOOK, w, BOOK, 6); fl(ctx, col, 4)
    rect_r(ctx, -w / 2 + 10, -BOOK + 9, w - 20, 10, 3); setc(ctx, (1, 1, 1, 0.85)); ctx.fill()
    ctx.restore()


BOOKS = (PURPLE, GOLD, MINT)


def chair(ctx, x, books=0, bf=None):
    """kitchen chair, side view, backrest on the left; books stacked on the seat"""
    for lx in (x - 85, x + 70):
        rect_r(ctx, lx, CHS, 16, GND - CHS, 5); fl(ctx, WOODD, 3)
    rect_r(ctx, x - 112, CHS - 330, 24, 350, 8); fl(ctx, WOOD, 4)
    for j in range(3):
        rect_r(ctx, x - 112, CHS - 300 + 90 * j, 60, 18, 6); fl(ctx, WOOD, 3)
    rect_r(ctx, x - 110, CHS - 6, 220, 30, 10); fl(ctx, WOOD, 4)
    ellipse(ctx, x + 4, CHS - 12, 86, 14); fl(ctx, hx('ff8fb8'), 3)
    top = CHS - 8
    for j in range(books):
        yy = top - BOOK * j
        if bf is not None and bf[j] < 1:
            yy = lerp(top - BOOK * j - 520, yy, bf[j] ** 2)
        book(ctx, x + (6, -8, 4)[j], yy, BOOKS[j], (0.03, -0.04, 0.02)[j])
    return top - BOOK * books


def broom(ctx, x0, y0, x1, y1):
    ctx.move_to(x0, y0); ctx.line_to(x1, y1); ink(ctx, 20); ctx.stroke()
    ctx.move_to(x0, y0); ctx.line_to(x1, y1); setc(ctx, hx('c08850')); ctx.set_line_width(11); ctx.stroke()
    a = math.atan2(y1 - y0, x1 - x0)
    ctx.save(); ctx.translate(x1, y1); ctx.rotate(a)
    poly(ctx, [(0, -16), (60, -40), (60, 40), (0, 16)]); fl(ctx, GOLD, 4)
    ctx.restore()


def cookie(ctx, x, y, r, a=0.0, star=False):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a)
    if star:
        pts = []
        for j in range(10):
            rr = r if j % 2 == 0 else r * 0.5
            pts.append((rr * math.cos(j * math.pi / 5 - math.pi / 2), rr * math.sin(j * math.pi / 5 - math.pi / 2)))
        poly(ctx, pts); fl(ctx, hx('f2c27a'), 3)
        ellipse(ctx, 0, 0, r * 0.25, r * 0.25); setc(ctx, RED); ctx.fill()
    else:
        ellipse(ctx, 0, 0, r, r); fl(ctx, hx('e0a868'), 3)
        for j in range(4):
            ellipse(ctx, r * 0.45 * math.cos(j * 1.7 + 0.4), r * 0.45 * math.sin(j * 1.7 + 0.4), r * 0.14, r * 0.12)
            setc(ctx, hx('5a3420')); ctx.fill()
    ctx.restore()


def basket(ctx, x, y, s=1.0, lid=0.0, glow=0.0, lf=0, n_c=7):
    """wicker sewing basket on the side table; lid 0..1 opens (hinged at the back/left)"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    if glow > 0:
        g = cairo.RadialGradient(0, -110, 10, 0, -110, 260)
        g.add_color_stop_rgba(0, 1, 0.95, 0.6, 0.85 * glow); g.add_color_stop_rgba(1, 1, 0.9, 0.5, 0)
        ctx.set_source(g); ctx.arc(0, -110, 260, 0, 2 * math.pi); ctx.fill()
    if lid > 0.3:   # cookies piled up inside
        for j in range(n_c):
            cookie(ctx, -70 + 24 * j, -96 - 22 * math.sin(math.pi * j / max(1, n_c - 1)) - 8 * (j % 2), 30, j * 0.7, j % 3 == 1)
    poly(ctx, [(-100, -100), (100, -100), (84, 0), (-84, 0)]); fl(ctx, WICK, 5)
    for j in range(5):
        ctx.move_to(-96 + 4 * j, -80 + 18 * j); ctx.line_to(96 - 4 * j, -80 + 18 * j)
    setc(ctx, dark(WICK, 0.82)); ctx.set_line_width(4); ctx.stroke()
    for j in range(8):
        ctx.move_to(-80 + 23 * j, -100); ctx.line_to(-70 + 20 * j, 0)
    setc(ctx, dark(WICK, 0.86)); ctx.set_line_width(3); ctx.stroke()
    # lid (hinged at x=-100)
    ctx.save(); ctx.translate(-104, -100); ctx.rotate(-1.9 * lid)
    rect_r(ctx, 0, -16, 208, 22, 10); fl(ctx, hx('f0c282'), 5)
    ellipse(ctx, 104, -20, 18, 10); fl(ctx, PINK, 3)
    ctx.restore()
    ctx.restore()
    if glow > 0.2:
        for j in range(4):
            sparkle(ctx, x - 110 + 70 * j, y - 200 - 30 * (j % 2) - 10 * math.sin(lf * 0.4 + j), 16 + 6 * math.sin(lf * 0.5 + j), GOLD)


def side_table(ctx):
    rect_r(ctx, BASX - 120, BASY, 240, 24, 10); fl(ctx, WOOD, 4)
    rect_r(ctx, BASX - 14, BASY + 20, 28, GND - BASY - 30, 6); fl(ctx, WOODD, 3)
    ellipse(ctx, BASX, GND - 8, 70, 12); fl(ctx, WOODD, 3)


def hutch(ctx, lf, tin_x=None, tin_on=True):
    # upper glass cabinet
    rect_r(ctx, HX0, HTOP, HX1 - HX0, 520, 10); fl(ctx, WOOD, 6)
    rect_r(ctx, HX0 + 26, HTOP + 30, HX1 - HX0 - 52, 460, 6); fl(ctx, hx('fff4e2'), 4)
    for j, y in enumerate((HTOP + 180, HTOP + 340)):
        ctx.rectangle(HX0 + 26, y, HX1 - HX0 - 52, 14); fl(ctx, WOODD, 3)
        for k in range(4):   # plates and cups on the shelves
            px = HX0 + 80 + k * 76
            if (k + j) % 2 == 0:
                ellipse(ctx, px, y - 60, 40, 56); fl(ctx, WHITE, 4)
                ellipse(ctx, px, y - 60, 22, 32); setc(ctx, (PINK, BLUE)[j] + (0.6,)); ctx.fill()
            else:
                rect_r(ctx, px - 24, y - 50, 48, 50, 10); fl(ctx, (MINT, GOLD)[j], 4)
    ctx.move_to(HX0 + 26, HTOP + 490); ctx.line_to(HX1 - 26, HTOP + 490); ink(ctx, 4); ctx.stroke()
    rect_r(ctx, HX0 - 20, HTOP - 24, HX1 - HX0 + 40, 30, 8); fl(ctx, WOODD, 5)   # crown
    # counter + lower cabinet
    rect_r(ctx, HX0 - 30, HTOP + 510, HX1 - HX0 + 60, 34, 8); fl(ctx, WOODD, 5)
    rect_r(ctx, HX0, HTOP + 540, HX1 - HX0, GND - HTOP - 560, 8); fl(ctx, WOOD, 6)
    for k in range(2):
        x0 = HX0 + 24 + k * (HX1 - HX0 - 48) / 2
        rect_r(ctx, x0 + 6, HTOP + 570, (HX1 - HX0 - 48) / 2 - 12, GND - HTOP - 620, 8); fl(ctx, hx('c98a52'), 4)
        ellipse(ctx, x0 + (HX1 - HX0 - 48) / 2 * (0.82 if k == 0 else 0.18), HTOP + 700, 10, 10); fl(ctx, GOLD, 3)
    # garland on the counter edge + little candle
    for k in range(9):
        ellipse(ctx, HX0 - 10 + k * 48, HTOP + 552 + 10 * math.sin(k * 1.3), 24, 14); fl(ctx, GREEN, 3)
        on = 0.5 + 0.5 * math.sin(lf * 0.25 + k * 1.9)
        ellipse(ctx, HX0 - 4 + k * 48, HTOP + 560, 7, 7); setc(ctx, (RED, GOLD, BLUE)[k % 3] + (0.5 + 0.5 * on,)); ctx.fill()
    if tin_on:
        tin(ctx, TINX0 if tin_x is None else tin_x, HTOP - 24)


def window(ctx, lf):
    x0, y0, w, h = 250, 790, 300, 380
    rect_r(ctx, x0 - 18, y0 - 18, w + 36, h + 36, 12); fl(ctx, WHITE, 6)
    ctx.set_source(vgrad(ctx, 0, y0, 0, y0 + h, [(0, hx('9fc4ef')), (1, hx('dcecff'))])); ctx.rectangle(x0, y0, w, h); ctx.fill()
    blob_ = [(x0, y0 + h), (x0, y0 + h - 60), (x0 + 90, y0 + h - 90), (x0 + 200, y0 + h - 70), (x0 + w, y0 + h - 100), (x0 + w, y0 + h)]
    poly(ctx, blob_); setc(ctx, WHITE); ctx.fill()
    ctx.save(); ctx.rectangle(x0, y0, w, h); ctx.clip()
    rnd = random.Random(7)
    for k in range(22):   # falling snow outside
        sx = x0 + rnd.uniform(0, w) + 14 * math.sin(lf * 0.06 + k)
        sy = y0 + (rnd.uniform(0, h) + lf * rnd.uniform(1.5, 3)) % h
        ellipse(ctx, sx, sy, 5, 5); setc(ctx, WHITE); ctx.fill()
    ctx.restore()
    ctx.move_to(x0 + w / 2, y0); ctx.line_to(x0 + w / 2, y0 + h); ctx.move_to(x0, y0 + h / 2); ctx.line_to(x0 + w, y0 + h / 2); ink(ctx, 6); ctx.stroke()
    rect_r(ctx, x0 - 30, y0 + h + 8, w + 60, 24, 8); fl(ctx, WHITE, 5)
    # lace curtains, swaying
    sw = 10 * math.sin(lf * 0.07)
    for side in (-1, 1):
        cx_ = x0 - 10 if side < 0 else x0 + w + 10
        poly(ctx, [(cx_ - 50, y0 - 30), (cx_ + 50, y0 - 30), (cx_ + 50 + sw * side, y0 + h + 20), (cx_ - 50 + sw * side, y0 + h + 20)])
        fl(ctx, hx('ffd6e6'), 5)
        for k in range(6):
            ellipse(ctx, cx_ - 50 + 20 * k + sw * side, y0 + h + 24, 10, 8); fl(ctx, WHITE, 2)
    rect_r(ctx, x0 - 80, y0 - 44, w + 160, 18, 8); fl(ctx, WOODD, 4)


def mini_tree(ctx, lf, x=150, y=GND - 20):
    rect_r(ctx, x - 50, y - 80, 100, 80, 10); fl(ctx, RED, 4)
    for j, (w, h) in enumerate(((130, 160), (104, 140), (74, 110))):
        yy = y - 80 - 100 * j
        poly(ctx, [(x - w, yy), (x, yy - h), (x + w, yy)]); fl(ctx, hx('2f9e6a'), 5)
    for j in range(7):
        on = 0.5 + 0.5 * math.sin(lf * 0.25 + j * 1.7)
        ellipse(ctx, x - 70 + 24 * j, y - 120 - 70 * (j % 3), 10, 10); setc(ctx, (RED, GOLD, BLUE, PINK, MINT, GOLD, RED)[j] + (0.5 + 0.5 * on,)); ctx.fill()
    sparkle(ctx, x, y - 400, 30 + 5 * math.sin(lf * 0.3), GOLD)


def cuckoo(ctx, lf, x=1130, y=820):
    poly(ctx, [(x - 90, y + 20), (x, y - 50), (x + 90, y + 20)]); fl(ctx, WOODD, 5)
    rect_r(ctx, x - 75, y + 20, 150, 160, 8); fl(ctx, WOOD, 5)
    ellipse(ctx, x, y + 90, 44, 44); fl(ctx, WHITE, 4)
    a = lf * 0.08
    ctx.move_to(x, y + 90); ctx.line_to(x + 30 * math.sin(a), y + 90 - 30 * math.cos(a))
    ctx.move_to(x, y + 90); ctx.line_to(x + 18 * math.sin(a / 12), y + 90 - 18 * math.cos(a / 12)); ink(ctx, 5); ctx.stroke()
    sw = 0.35 * math.sin(lf * 0.2)
    px, py = x + 160 * math.sin(sw), y + 180 + 160 * math.cos(sw)
    ctx.move_to(x, y + 180); ctx.line_to(px, py); ink(ctx, 4); ctx.stroke()
    ellipse(ctx, px, py, 18, 18); fl(ctx, GOLD, 4)


def living(ctx, lf, tin_x=None, tin_on=True):
    wall = hx('ffe3ea')
    ctx.rectangle(-3000, -3000, 9000, 9000); setc(ctx, wall); ctx.fill()
    rnd = random.Random(141)
    for k in range(90):   # hearts + stars wallpaper
        x, y = rnd.uniform(-300, 2400), rnd.uniform(200, 1520)
        if k % 2:
            sparkle(ctx, x, y, 10, dark(wall, 0.9))
        else:
            LR.heart(ctx, x, y, 8, dark(wall, 0.9))
    ctx.rectangle(-3000, FLOOR, 9000, 3000); setc(ctx, hx('dca878')); ctx.fill()
    for k in range(-30, 60):
        ctx.move_to(k * 110, FLOOR); ctx.line_to(k * 110 - 300, FLOOR + 900)
    setc(ctx, hx('c99464')); ctx.set_line_width(4); ctx.stroke()
    rect_r(ctx, -3000, FLOOR - 22, 9000, 24, 4); fl(ctx, WHITE, 4)
    window(ctx, lf)
    life.light_shaft(ctx, [(250, FLOOR + 10), (560, FLOOR + 10), (820, FLOOR + 330), (380, FLOOR + 330)], 0.2)
    cuckoo(ctx, lf)
    # framed photo of the grandkid
    rect_r(ctx, 880, 860, 140, 160, 8); fl(ctx, GOLD, 5)
    rect_r(ctx, 894, 874, 112, 132, 5); fl(ctx, hx('dff4ff'), 3)
    ctx.save(); ctx.translate(950, 950); ctx.scale(0.28, 0.28)
    face(ctx, KID, P(eye='happy', mouth='grin'), 0, 0, 160)
    ctx.restore()
    # rug
    ellipse(ctx, 1050, FLOOR + 120, 520, 70); fl(ctx, hx('c7a2ff'), 5)
    ellipse(ctx, 1050, FLOOR + 120, 410, 46); setc(ctx, hx('e2d0ff')); ctx.fill()
    mini_tree(ctx, lf)
    hutch(ctx, lf, tin_x, tin_on)
    LR.armchair(ctx, ARMX)
    side_table(ctx)


def cat_(ctx, lf):
    BD.cat(ctx, 1000, FLOOR + 110, lf)


def fg_props(c):
    # out-of-focus foreground: lamp shade bottom-left + footstool bottom-right
    poly(c, [(80, 1800), (420, 1800), (360, 1600), (140, 1600)]); c.set_source_rgba(1.0, 0.82, 0.4, 1); c.fill()
    rect_r(c, 236, 1800, 28, 500, 8); c.set_source_rgba(0.55, 0.36, 0.22, 1); c.fill()
    rect_r(c, 1540, 2000, 420, 260, 50); c.set_source_rgba(0.62, 0.45, 0.95, 1); c.fill()


def blurred_living(ctx, cx, cy, z, lf, tin_on=False):
    tmp = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    t = cairo.Context(tmp); cam(t, cx, cy, z, 0, 0, lf); living(t, lf, tin_on=tin_on)
    tmp.flush()
    a = np.ndarray((H, tmp.get_stride() // 4, 4), np.uint8, tmp.get_data())
    a[...] = cv2.GaussianBlur(a, (0, 0), 14); tmp.mark_dirty()
    ctx.set_source_surface(tmp, 0, 0); ctx.paint()


# ------------------------------------------------------------------ people
def stand(ctx, ch, x, k, p, f_=1, g=GND):
    p = dict(p); p['head'] = p.get('head', 0) + 1.5 * math.sin(_F[0] * 0.11 + x * 0.013)
    return draw(ctx, x, g - 186 * k, k, f_, ch, p)


def kid(ctx, lf, eye='normal', mouth='smile', p=None, x=CHX, f_=1, g=GND):
    br = breathe(lf, 3)
    q = dict(eye=blink(eye, lf, 2), mouth=mouth, torso=br['torso'], head=br['head'], lsh=14, lel=-10, rsh=14, rel=-10)
    q.update(p or {})
    return stand(ctx, KID, x, KK, P(**q), f_, g)


def reach(ctx, lf, g, eye='glare', mouth='shout', x=CHX + 20, wob=1.0, up=1.0):
    """kid on tiptoe, both arms up toward the hutch, wobbling"""
    w = wob * 4 * math.sin(lf * 0.7)
    return kid(ctx, lf, eye, mouth, x=x, g=g, f_=1,
               p=dict(rsh=lerp(14, 158, up) + w, rel=-8, lsh=lerp(14, 146, up) - w, lel=-14, torso=-6 * up + w, head=-14 * up,
                      lhip=4, rhip=-4, lkn=6, rkn=6))


def gran(ctx, lf, eye='closed', mouth='smile', p=None, snore=True, f_=1):
    br = breathe(lf, 5)
    q = dict(lsh=-40, lel=-30, rsh=60, rel=-100, torso=br['torso'], head=(8 if snore else 0) + br['head'])
    q.update(p or {})
    d = LR.mom_sit(ctx, ARMX, eye if eye == 'closed' else blink(eye, lf, 5), mouth, ch=GRAN, f_=f_, **q)
    if snore:
        for j in range(3):
            ph = (lf * 0.03 + j / 3) % 1
            text(ctx, "z", d['head'][0] + 70 + 50 * ph + 16 * j, d['head'][1] - 110 - 150 * ph, 34 + 14 * j, PURPLE[:3] + (1 - ph,), ow=0, shadow=False)
    return d


def knitting(ctx, d, lf):
    x, y = d['front']
    ctx.move_to(x - 40, y - 50); ctx.line_to(x + 40, y + 10); ctx.move_to(x + 30, y - 55); ctx.line_to(x - 30, y + 15)
    setc(ctx, hx('9aa0b0')); ctx.set_line_width(6); ctx.stroke()
    rect_r(ctx, x - 40, y - 10, 80, 50, 12); fl(ctx, MINT, 3)
    ellipse(ctx, x + 30, GND - 30, 34, 34); fl(ctx, RED, 4)


# ------------------------------------------------------------------ shot 1: hook
HOOKCAM = (1210, 1130, 0.9)


def hook_scene(ctx, lf):
    living(ctx, lf)
    cat_(ctx, lf)
    g = gran(ctx, lf)
    knitting(ctx, g, lf)
    top = chair(ctx, CHX, 3)
    wob = 6 * math.sin(lf * 0.5)
    ctx.save(); ctx.translate(CHX, top); ctx.rotate(math.radians(0.8 * math.sin(lf * 0.5))); ctx.translate(-CHX, -top)
    k = reach(ctx, lf, top + 10, 'glare', 'shout' if (lf // 14) % 2 == 0 else 'grin', x=CHX + 30 + wob)
    ctx.restore()
    sweat(ctx, k['head'][0] - k['R'] * 1.1, k['head'][1] - k['R'] * 0.3, lf, 0.6)
    for j in range(2):   # wobble marks
        ctx.new_path(); ctx.arc(CHX - 150 - 20 * j, top - 40, 30 + 20 * j, 2.3, 3.9)
        setc(ctx, (1, 1, 1, 0.9)); ctx.set_line_width(7); ctx.stroke()
    return k


def s1(ctx, f, lf=None):
    lf = f if lf is None else lf
    z = HOOKCAM[2] + 0.05 * eio(pop(lf, 0, 70))
    cam_ = (HOOKCAM[0], HOOKCAM[1], z)
    ctx.save(); cam(ctx, *cam_, 0, shake_at(lf, [0], 6, 8), f)
    hook_scene(ctx, lf)
    ctx.restore()
    card(ctx, 'p1', f, -6 if lf == f else f - lf - 6)
    t = 1 if lf == f else pop(lf, 0, 3)
    label2(ctx, "\"ALMOST...", "GOT IT...!\"", WHITE, t, 120, col2=GOLD, y=1400)
    return cam_


# ------------------------------------------------------------------ shot 2: wide - #1 THE CHAIR
CLIMB2, NOPE2 = 26, 58


def s2(ctx, f):
    c = f - 70   # 0..89
    cam_ = (1120, 1200, 0.8 + 0.04 * eio(c / 90))
    ctx.save(); cam(ctx, *cam_, 0, shake_at(c, [CLIMB2], 5, 6), f)
    living(ctx, c)
    cat_(ctx, c)
    g = gran(ctx, c)
    knitting(ctx, g, c)
    if c < CLIMB2:
        u = eio(c / 22)
        cx_ = lerp(980, CHX, u)
        chair(ctx, cx_)
        stp = math.sin(c * 0.7)
        kid(ctx, c, 'smug', 'grin', x=cx_ + 140, f_=-1, p=dict(torso=14, rsh=70, rel=-20, lsh=60, lel=-20, lhip=16 * stp, rhip=-16 * stp))
        for j in range(3):   # scrape lines
            ctx.move_to(cx_ - 120 - 40 * j, GND - 10 + 8 * j); ctx.line_to(cx_ - 200 - 50 * j, GND - 10 + 8 * j)
        setc(ctx, (1, 1, 1, 0.9)); ctx.set_line_width(7); ctx.stroke()
    else:
        top = chair(ctx, CHX)
        up = spring(c, CLIMB2 + 4, 6)
        jump = 60 * math.sin(math.pi * clamp((c - CLIMB2) / 6)) if c < CLIMB2 + 6 else 0
        k = reach(ctx, c, top + 10 - jump, 'glare' if c < NOPE2 else 'flat', 'shout' if c < NOPE2 else 'flat', up=up)
        if c >= NOPE2:
            sweat(ctx, k['head'][0] - k['R'] * 1.1, k['head'][1] - k['R'] * 0.3, c, 0.6)
        if c >= CLIMB2 + 10:   # the gap
            gx = TINX0 - 40
            ctx.move_to(gx, HTOP - 30); ctx.line_to(gx, k['front'][1] - 20)
            ctx.set_dash([18, 14]); setc(ctx, RED); ctx.set_line_width(7); ctx.stroke(); ctx.set_dash([])
    ctx.restore()
    label(ctx, "#1: THE CHAIR", 540, 340, 100, WHITE, 0.03, pop(c, 0, 4))
    if c < CLIMB2:
        label(ctx, "*scrrrape...*", 540, 1440, 124, CYAN, -0.03, pop(c, 2, 5))
    elif c < NOPE2:
        label(ctx, "\"HNNNNG!!\"", 540, 1440, 140, WHITE, 0.03, pop(c, CLIMB2 + 4, CLIMB2 + 7))
    else:
        label(ctx, "\"...NOPE.\"", 540, 1440, 150, RED, -0.03, pop(c, NOPE2, NOPE2 + 3))
    return cam_


# ------------------------------------------------------------------ shot 3: low-angle Dutch - #2 THE BOOKS
BK3, CLIMB3, TOUCH3 = (4, 10, 16), 28, 56


def s3(ctx, f):
    c = f - 160   # 0..89
    cam_ = (1400, 1160, 1.05 + 0.05 * c / 90)
    ctx.save(); cam(ctx, *cam_, -5, shake_at(c, [BK3[0] + 5, BK3[1] + 5, BK3[2] + 5, TOUCH3], 5, 6), f, sy=H / 2 + 100)
    sc = clamp((c - TOUCH3) / 8)
    tx = lerp(TINX0, TINX1, eio(sc))
    living(ctx, c, tin_x=tx)
    bf = [clamp((c - t0) / 5) for t0 in BK3]
    nb = sum(1 for t0 in BK3 if c >= t0)
    top = chair(ctx, CHX, max(nb, 0), bf)
    if c < CLIMB3:
        kid(ctx, c, 'smug', 'grin', x=CHX + 230, f_=-1, p=dict(rsh=120, rel=-60, lsh=60, lel=-30))
    else:
        top = CHS - 8 - 3 * BOOK
        up = spring(c, CLIMB3 + 2, 6)
        wob = 2.5 if c < TOUCH3 else 1.0
        ctx.save(); ctx.translate(CHX, top); ctx.rotate(math.radians(1.5 * math.sin(c * 0.6))); ctx.translate(-CHX, -top)
        k = reach(ctx, c, top + 10, 'glare' if c < TOUCH3 else 'shock', 'shout', wob=wob, up=up)
        ctx.restore()
        sweat(ctx, k['head'][0] - k['R'] * 1.1, k['head'][1] - k['R'] * 0.3, c, 0.7)
        if c >= TOUCH3 and c < TOUCH3 + 12:
            for j in range(3):
                ctx.move_to(tx - 110 - 40 * j, HTOP - 70 + 20 * j); ctx.line_to(tx - 200 - 50 * j, HTOP - 70 + 20 * j)
            setc(ctx, (1, 1, 1, 0.9)); ctx.set_line_width(7); ctx.stroke()
    ctx.restore()
    label(ctx, "#2: THE BOOKS", 540, 340, 100, WHITE, -0.03, pop(c, 0, 4))
    if c < CLIMB3:
        label(ctx, "*thunk thunk thunk*", 540, 1440, 112, GOLD, 0.03, pop(c, 4, 7))
    elif c < TOUCH3:
        label(ctx, "*creak... creak...*", 540, 1440, 112, WHITE, -0.03, pop(c, CLIMB3, CLIMB3 + 3))
    elif c < TOUCH3 + 10:
        label(ctx, "*scoot.*", 540, 1440, 150, CYAN, 0.03, pop(c, TOUCH3, TOUCH3 + 3))
    else:
        label(ctx, "\"NOOOO!!\"", 540, 1440, 160, RED, -0.03, pop(c, TOUCH3 + 10, TOUCH3 + 13))
    return cam_


# ------------------------------------------------------------------ shot 4: medium - #3 THE BROOM -> CLANG -> SNORT
POKES, FALL4, LAND4, SNORT4, PHEW4 = (6, 14, 22), 26, 36, 44, 68


def s4(ctx, f):
    c = f - 250   # 0..89
    cam_ = (1300, 1080, 0.95 + 0.04 * eio(c / 90))
    ctx.save(); cam(ctx, *cam_, 0, shake_at(c, [LAND4, SNORT4], 8, 9), f)
    living(ctx, c, tin_on=False)
    cat_(ctx, c)
    top = chair(ctx, CHX, 3)
    frozen = SNORT4 <= c < PHEW4
    if c < LAND4:
        k = reach(ctx, c, top + 10, 'glare', 'flat', wob=1.5, up=0.7)
        poke = sum(math.sin(math.pi * clamp((c - p0) / 6)) for p0 in POKES)
        bx, by = k['front']
        tipx, tipy = lerp(TINX1 + 60, TINX1 + 10, poke), HTOP - 60
        broom(ctx, bx - 40, by + 160, tipx - 40, tipy + 30)
        if c < FALL4:
            tin(ctx, TINX1 - 25 * poke, HTOP - 24, 1.0, -0.15 * poke)
        else:
            u = clamp((c - FALL4) / (LAND4 - FALL4))
            tin(ctx, lerp(TINX1 - 40, CHX + 40, u), lerp(HTOP - 24, top - 120, u) - 120 * math.sin(math.pi * u), 1.0, -2.5 * u)
    else:
        k = kid(ctx, c, 'shock' if c < PHEW4 else 'happy', 'flat' if frozen else ('o' if c < SNORT4 else 'grin'), x=CHX + 20, g=top + 10,
                p=dict(rsh=60, rel=-110, lsh=50, lel=-110, torso=4 * spring(c, LAND4, 5), head=-4))
        tin(ctx, k['front'][0] + 10, k['front'][1] + 50, 0.9, 0.05)
        if c < LAND4 + 8:
            for j in range(6):
                aa = j * 1.05
                ctx.move_to(k['front'][0] + 140 * math.cos(aa), k['front'][1] + 140 * math.sin(aa))
                ctx.line_to(k['front'][0] + 200 * math.cos(aa), k['front'][1] + 200 * math.sin(aa))
            setc(ctx, YEL); ctx.set_line_width(9); ctx.stroke()
        if frozen:
            sweat(ctx, k['head'][0] - k['R'] * 1.1, k['head'][1] - k['R'] * 0.3, c, 0.8)
            sweat(ctx, k['head'][0] + k['R'] * 1.0, k['head'][1] - k['R'] * 0.6, c + 30, 0.7)
    ctx.restore()
    if c >= SNORT4:
        life.react_bubble(ctx, GRAN, P(eye='closed', mouth='open' if c < SNORT4 + 14 else 'smile', head=6), c, SNORT4, x=250, y=700, r=120, ring=PURPLE)
    label(ctx, "#3: THE BROOM", 540, 340 if c < SNORT4 else 1640, 100, WHITE, 0.03, pop(c, 0, 4) if c < SNORT4 else 0)
    if c < FALL4:
        label(ctx, "*poke... poke...*", 540, 1440, 124, WHITE, -0.03, pop(c, POKES[0], POKES[0] + 3))
    elif c < SNORT4:
        label(ctx, "*CLANG!!*", 540, 1440, 170, GOLD, 0.03, pop(c, LAND4, LAND4 + 3))
    elif c < PHEW4:
        label(ctx, "*SNORT!*", 540, 1440, 160, PURPLE, -0.03, pop(c, SNORT4, SNORT4 + 3))
    else:
        label(ctx, "\"...phew.\"", 540, 1440, 140, WHITE, 0.03, pop(c, PHEW4, PHEW4 + 3))
    return cam_


# ------------------------------------------------------------------ shot 5: macro insert - the tin opens
POP5 = 18


def sewing_inside(ctx, lf):
    """top-down view into the open tin"""
    ellipse(ctx, 0, 0, 400, 400); fl(ctx, TINB, 8)
    ellipse(ctx, 0, 0, 370, 370); fl(ctx, GOLD, 5)
    ellipse(ctx, 0, 0, 340, 340); setc(ctx, hx('dbe8ff')); ctx.fill()
    # thread spools
    for j, (x, y, col) in enumerate(((-170, -150, RED), (-40, -210, MINT), (100, -180, BLUE), (200, -60, PINK), (-230, 20, GOLD))):
        rect_r(ctx, x - 48, y - 30, 96, 60, 10); fl(ctx, hx('f0d2a0'), 4)
        rect_r(ctx, x - 36, y - 30, 72, 60, 6); fl(ctx, col, 3)
        for k in range(4):
            ctx.move_to(x - 30 + 20 * k, y - 26); ctx.line_to(x - 30 + 20 * k, y + 26)
        setc(ctx, dark(col, 0.8)); ctx.set_line_width(3); ctx.stroke()
    # buttons
    for j, (x, y, col, r) in enumerate(((-90, 60, ORANGE, 44), (30, 10, PURPLE, 36), (-10, 140, GREEN, 40), (120, 110, RED, 32), (-160, 170, BLUE, 30), (60, 220, GOLD, 34))):
        ellipse(ctx, x, y, r, r); fl(ctx, col, 4)
        for k in range(4):
            ellipse(ctx, x + r * 0.3 * (1 if k % 2 else -1), y + r * 0.3 * (1 if k > 1 else -1), r * 0.12, r * 0.12); setc(ctx, dark(col, 0.6)); ctx.fill()
    # pincushion
    ellipse(ctx, 210, 150, 80, 70); fl(ctx, RED, 5)
    for k in range(5):
        aa = -2.6 + 0.5 * k
        ctx.move_to(210 + 40 * math.cos(aa), 150 + 40 * math.sin(aa)); ctx.line_to(210 + 100 * math.cos(aa), 150 + 100 * math.sin(aa))
        setc(ctx, hx('9aa0b0')); ctx.set_line_width(5); ctx.stroke()
        ellipse(ctx, 210 + 100 * math.cos(aa), 150 + 100 * math.sin(aa), 12, 12); fl(ctx, (GOLD, BLUE, MINT, PINK, WHITE)[k], 3)
    # measuring tape coil
    ctx.new_path()
    for r in (70, 52, 34):
        ctx.new_sub_path(); ctx.arc(-60, 260 - 60, r, 0, 2 * math.pi)
    setc(ctx, INK); ctx.set_line_width(26); ctx.stroke_preserve(); setc(ctx, YEL); ctx.set_line_width(16); ctx.stroke()


def s5(ctx, f):
    c = f - 340   # 0..59
    blurred_living(ctx, 1150, 1500, 1.9, c)
    ctx.save(); cam(ctx, 540, 1000, 1.0 + 0.06 * c / 60, 3, shake_at(c, [POP5], 7, 8), f)
    ctx.save(); ctx.translate(540, 900); ctx.scale(0.82, 0.82)
    if c < POP5:
        # closed lid seen from above, the kid's fingers prying it
        ellipse(ctx, 0, 0, 400, 400); fl(ctx, TINB, 8)
        ellipse(ctx, 0, 0, 340, 340); fl(ctx, hx('4f8ff0'), 5)
        for j in range(8):
            sparkle(ctx, 220 * math.cos(j * 0.8), 220 * math.sin(j * 0.8), 22, WHITE)
        text(ctx, "COOKIES", 0, 20, 96, WHITE, ow=8, shadow=False)
        wig = 6 * math.sin(c * 1.8)
        for sd in (-1, 1):
            ellipse(ctx, sd * (420 + wig), -40, 70, 56); fl(ctx, KID['skin'], 5)
            for k in range(3):
                ellipse(ctx, sd * (370 + wig), -90 + 40 * k, 34, 20); fl(ctx, KID['skin'], 4)
    else:
        sewing_inside(ctx, c)
        u = clamp((c - POP5) / 8)
        ctx.save(); ctx.translate(lerp(0, 520, u), lerp(0, -900, u)); ctx.rotate(2.5 * u)
        ellipse(ctx, 0, 0, 400, 400); fl(ctx, TINB, 8)
        ellipse(ctx, 0, 0, 340, 340); fl(ctx, hx('4f8ff0'), 5)
        ctx.restore()
    ctx.restore()
    ctx.restore()
    if c < POP5:
        label(ctx, "*creeeak...*", 540, 1440, 120, WHITE, 0.03, pop(c, 2, 5))
    elif c < POP5 + 12:
        label(ctx, "*POP!*", 540, 1440, 170, GOLD, -0.03, pop(c, POP5, POP5 + 3))
    else:
        label(ctx, "\"...BUTTONS?!\"", 540, 1440, 150, RED, 0.03, pop(c, POP5 + 12, POP5 + 15))
    return (540, 1000, 1.0)


# ------------------------------------------------------------------ shot 6: close-up - WHERE ARE THE COOKIES?!
YELL6 = 14


def s6(ctx, f):
    c = f - 400   # 0..54
    blurred_living(ctx, 1250, 1150, 1.7, c)
    sh = spring(c, YELL6, 6)
    ctx.save(); cam(ctx, 540, 900, 1.06 + 0.06 * c / 55, 0, shake_at(c, [YELL6], 8, 10), f)
    p = P(eye=blink('shock', c, 5) if c < YELL6 else 'glare', mouth='flat' if c < YELL6 else 'shout', head=-6 * sh)
    face(ctx, KID, p, 540, 900 - 20 * sh, 200 + 10 * sh, 0, 1)
    if c >= YELL6:
        twitch(ctx, 780, 700, c, 1.2)
    else:
        sweat(ctx, 770, 760, c, 1.0)
    ctx.restore()
    if c < YELL6:
        label(ctx, "*blink. blink.*", 540, 1440, 120, WHITE, -0.03, pop(c, 2, 5))
    else:
        label2(ctx, "\"WHERE ARE", "THE COOKIES?!\"", WHITE, pop(c, YELL6, YELL6 + 3), 124, col2=RED, y=1400)
    return (540, 900, 1.0)


# ------------------------------------------------------------------ shot 7: twist - the sewing basket
OPEN7, WHAT7, CRUNCH7, TOSS7, CATCH7 = 16, 44, 70, 96, 108


def s7(ctx, f):
    c = f - 455   # 0..154
    cam_ = (880, 1230, 0.86 + 0.05 * eio(c / 150))
    ctx.save(); cam(ctx, *cam_, 0, shake_at(c, [OPEN7, WHAT7], 7, 9), f)
    living(ctx, c, tin_on=False)
    cat_(ctx, c)
    lid = spring(c, OPEN7, 6) if c >= OPEN7 else 0
    glow = clamp((c - OPEN7) / 6) * (0.8 + 0.2 * math.sin(c * 0.4))
    if c < OPEN7:
        g = gran(ctx, c, 'smug', 'smile', snore=False, p=dict(rsh=60, rel=-100, lsh=-40, lel=-30))
    elif c < CRUNCH7:
        g = gran(ctx, c, 'smug', 'grin', snore=False, f_=1, p=dict(lsh=lerp(-40, 120, spring(c, OPEN7 - 2, 5)), lel=-10, rsh=60, rel=-100))
    elif c < TOSS7:
        g = gran(ctx, c, 'happy', 'o' if (c // 5) % 2 else 'grin', snore=False, p=dict(rsh=120, rel=-140, lsh=40, lel=-30))
        cookie(ctx, g['front'][0], g['front'][1] - 10, 26)
    else:
        th = spring(c, TOSS7, 4)
        g = gran(ctx, c, 'smug', 'smile', snore=False, p=dict(rsh=lerp(60, 150, th), rel=-20, lsh=40, lel=-30))
    basket(ctx, BASX, BASY, 1.0, lid, glow, c)
    if OPEN7 <= c < OPEN7 + 18:
        rays(ctx, BASX, BASY - 120, 70, 360, 1 - (c - OPEN7) / 18, (1, 0.95, 0.6), 0.6)
    # the kid with the open tin of buttons
    if c < WHAT7:
        k = kid(ctx, c, 'glare', 'frown', x=1250, f_=-1, p=dict(rsh=60, rel=-110, lsh=50, lel=-110))
        tin(ctx, k['front'][0] - 10, k['front'][1] + 50, 0.85, 0, lid=False)
    elif c < CATCH7:
        jp = spring(c, WHAT7, 5)
        k = kid(ctx, c, 'shock', 'open', x=1250, f_=-1, g=GND - 40 * math.sin(math.pi * clamp((c - WHAT7) / 8)),
                p=dict(rsh=lerp(60, 150, jp), rel=-20, lsh=lerp(50, 140, jp), lel=-20, head=-8))
        tin(ctx, 1290, GND - 20, 0.85, 0.2, lid=False)
        sweat(ctx, k['head'][0] + k['R'] * 1.0, k['head'][1] - k['R'] * 0.5, c, 0.7)
    else:
        k = kid(ctx, c, 'happy', 'o' if (c // 5) % 2 else 'grin', x=1250, f_=-1, p=dict(rsh=120, rel=-140, lsh=30, lel=-20))
        tin(ctx, 1290, GND - 20, 0.85, 0.2, lid=False)
        cookie(ctx, k['front'][0], k['front'][1] - 10, 26)
        for j in range(3):
            sparkle(ctx, k['head'][0] - 120 + 120 * j, k['head'][1] - k['R'] * 1.5 - 20 * (j % 2), 18, GOLD)
    if TOSS7 <= c < CATCH7:
        u = (c - TOSS7) / (CATCH7 - TOSS7)
        cookie(ctx, lerp(g['front'][0], k['front'][0], u), lerp(g['front'][1], k['front'][1], u) - 260 * math.sin(math.pi * u), 26, c * 0.6)
    ctx.restore()
    if c >= OPEN7 + 6 and c < TOSS7:
        card(ctx, 'p2', c, OPEN7 + 6, TOSS7)
    if c < OPEN7:
        label(ctx, "\"Oh, sweetie...\"", 540, 1440, 130, PINK, 0.03, pop(c, 2, 5))
    elif c < WHAT7:
        label(ctx, "*TA-DA!*", 540, 1440, 170, GOLD, -0.03, pop(c, OPEN7, OPEN7 + 3))
    elif c < CRUNCH7:
        label(ctx, "\"...WHAT?!\"", 540, 1440, 160, RED, 0.03, pop(c, WHAT7, WHAT7 + 3))
    elif c < TOSS7:
        label(ctx, "*crunch crunch*", 540, 1440, 124, ORANGE, -0.03, pop(c, CRUNCH7, CRUNCH7 + 3))
    else:
        label2(ctx, "\"Nice try,", "sweetie.\"", WHITE, pop(c, TOSS7, TOSS7 + 3), 120, col2=PINK, y=1400)
    return cam_


def s_loop(ctx, f):
    return s1(ctx, f, f - 610 + 2)


SHOTS = [(0, s1), (70, s2), (160, s3), (250, s4), (340, s5), (400, s6), (455, s7), (610, s_loop)]
CUTS = [70, 160, 250, 340, 400, 455, 610]
FG = (s1, s2, s4, s7, s_loop)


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
                              "-i", "out/grandma_cookie_tin_audio.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-profile:v", "high", "-level", "4.2",
                              "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-g", "30", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                              "-shortest", "-movflags", "+faststart", sys.argv[2]], stdin=subprocess.PIPE)
        for f in range(N):
            p.stdin.write(bytes(render1(f).get_data()))
        p.stdin.close(); p.wait()
