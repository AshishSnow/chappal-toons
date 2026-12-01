"""'WHEN YOUR KID WRAPS YOUR GIFT'. Original, general-audience comedy short, 22s (cosy fireplace living room, December).
Hook:   living-room medium shot (fireplace with stockings + garland, snowy window, little tree, armchair, rug, sleeping
        dog): Mom straining to pull ONE strip off a giant lumpy present that is nothing but TAPE, sweat + twitch; the kid
        beside her bouncing with sparkle eyes. "IT'S... ALL... TAPE!!" + caption 'WHEN YOUR KID WRAPS YOUR GIFT:'.
Beat 1: wide: kid proud "I wrapped it MYSELF!" -> push-in: Mom pulls a strip, it stretches *RIIIIP...* -> *THWAP!*
        it snaps back across her face. Kid holds up six empty tape rolls on his arm "I used ALL the tape!"
Beat 2: "WHERE are my SCISSORS?!" -> Dutch-tilt tool montage: #1 TEETH *nom nom* NOPE! / #2 CAR KEYS *scritch* key
        bends *boing* NOPE! / #3 DAD: tug-of-war on one strip, it snaps, Dad flies into the armchair *BOING!* NOPE!
Close-up (the one face shot): Mom glaring "I... WILL... OPEN... IT!!" -> mega *RIIIIIP!!* tape strips explode,
        the little box pops open, rays: ...the SCISSORS (with a bow).
Twist:  kid: "SURPRISE! I found your SCISSORS!" PLOT TWIST: THE SCISSORS WERE INSIDE. -> kid hands Dad an even BIGGER
        tape ball "YOUR TURN, DAD!" "...uh-oh." -> Mom, smug, hides the scissors behind her back "Good luck, honey."
        -> hook loop."""
from eng3 import *
import doodle, sys, subprocess, random, os
from doodle import INK, fl, ink, draw
from scenes6 import pop, sparkle, shake_at
from scenes32 import label, rect_r, face, rays
from scenes48 import label2
from scenes58 import sweat, twitch
from scenes65 import dog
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
TAPE = hx('dfeefc'); TAPE_D = hx('b4cde6'); WRAP = hx('ff4f6e')
KID = dict(doodle.BOY, hood=False, shades=False, shirt=hx('3fd6a0'), pants=hx('3d7bff'), shoes=hx('ff4d5e'), sleeve=1.0)
MOM = dict(doodle.MOM_G, shirt=hx('ff5fa8'), pants=hx('3d5a9e'), sleeve=1.0)
MOM_R = dict(MOM, skin=hx('eb9a80'))
DAD = dict(doodle.DAD, shirt=hx('1f8bff'), pants=hx('34477e'), sleeve=1.0)
N = 660
KK, KM, KD = 0.92, 1.1, 1.12
GND = 1600          # where feet stand
FLOORY = 1470       # wall/floor line
MOMX, KIDX = 900, 1250

CAPS = {'p1': [[("WHEN YOUR KID", OUT)], [("WRAPS ", OUT), ("YOUR GIFT:", RED)]],
        'p2': [[("PLOT TWIST:", RED)], [("THE SCISSORS ", OUT), ("WERE INSIDE.", PURPLE)]]}
scenes13.CAPS = CAPS
card = _card13


# ------------------------------------------------------------------ set: cosy fireplace living room
def window(ctx, x, y, lf):
    w, h = 340, 400
    ctx.save()
    rect_r(ctx, x - w / 2, y - h / 2, w, h, 10); ctx.clip()
    ctx.set_source(vgrad(ctx, 0, y - h / 2, 0, y + h / 2, [(0, hx('7fb2ff')), (1, hx('d8e8ff'))])); ctx.paint()
    ctx.new_path(); ctx.move_to(x - w, y + 120); ctx.curve_to(x - 60, y + 60, x + 60, y + 140, x + w, y + 90)
    ctx.line_to(x + w, y + h); ctx.line_to(x - w, y + h); ctx.close_path(); setc(ctx, hx('f6fbff')); ctx.fill()
    for px in (x - 110, x + 90):
        poly(ctx, [(px - 40, y + 120), (px, y + 10), (px + 40, y + 120)]); setc(ctx, hx('5aa880')); ctx.fill()
        poly(ctx, [(px - 18, y + 52), (px, y + 10), (px + 18, y + 52)]); setc(ctx, WHITE); ctx.fill()
    rnd = random.Random(7)
    for k in range(18):
        sx = x - w / 2 + rnd.uniform(0, w) + 14 * math.sin(lf * 0.05 + k)
        sy = y - h / 2 + (rnd.uniform(0, h) + lf * rnd.uniform(1.5, 3)) % h
        ellipse(ctx, sx, sy, 5, 5); setc(ctx, (1, 1, 1, 0.9)); ctx.fill()
    ctx.restore()
    # frame + cross bars
    for (rx, ry, rw, rh) in ((x - w / 2 - 18, y - h / 2 - 18, w + 36, 26), (x - w / 2 - 18, y + h / 2 - 8, w + 36, 26),
                             (x - w / 2 - 18, y - h / 2 - 18, 26, h + 36), (x + w / 2 - 8, y - h / 2 - 18, 26, h + 36),
                             (x - 9, y - h / 2, 18, h), (x - w / 2, y - 9, w, 18)):
        rect_r(ctx, rx, ry, rw, rh, 4); fl(ctx, hx('fffaf0'), 4)
    rect_r(ctx, x - w / 2 - 40, y + h / 2 + 10, w + 80, 30, 8); fl(ctx, hx('fffaf0'), 5)
    # curtains
    for s_ in (-1, 1):
        cx = x + s_ * (w / 2 + 40)
        ctx.new_path(); ctx.move_to(cx - 50, y - h / 2 - 60); ctx.line_to(cx + 50, y - h / 2 - 60)
        ctx.curve_to(cx + 30, y, cx + 70, y + 150, cx + 40, y + h / 2 + 80); ctx.line_to(cx - 40, y + h / 2 + 80)
        ctx.curve_to(cx - 70, y + 150, cx - 30, y, cx - 50, y - h / 2 - 60); ctx.close_path(); fl(ctx, hx('ff9e6b'), 5)
        ctx.move_to(cx, y - h / 2 - 40); ctx.curve_to(cx - 10, y, cx + 20, y + 150, cx, y + h / 2 + 70)
        setc(ctx, hx('e07a4a')); ctx.set_line_width(4); ctx.stroke()
    rect_r(ctx, x - w / 2 - 110, y - h / 2 - 80, w + 220, 22, 10); fl(ctx, hx('b8743e'), 4)
    # a tiny wreath on the window cross
    ctx.new_path(); ctx.arc(x, y, 44, 0, 7); setc(ctx, INK); ctx.set_line_width(26); ctx.stroke()
    ctx.new_path(); ctx.arc(x, y, 44, 0, 7); setc(ctx, hx('2fae5f')); ctx.set_line_width(18); ctx.stroke()
    for a in range(6):
        ellipse(ctx, x + 44 * math.cos(a + 0.3), y + 44 * math.sin(a + 0.3), 7, 7); setc(ctx, RED); ctx.fill()
    poly(ctx, [(x - 6, y + 40), (x - 30, y + 70), (x - 2, y + 62)]); fl(ctx, RED, 3)
    poly(ctx, [(x + 6, y + 40), (x + 30, y + 70), (x + 2, y + 62)]); fl(ctx, RED, 3)


def fireplace(ctx, x, lf):
    y = FLOORY
    # chimney breast
    rect_r(ctx, x - 300, y - 560, 600, 560, 6); fl(ctx, hx('f2c9a8'), 6)
    # brick surround
    rect_r(ctx, x - 230, y - 330, 460, 330, 10); fl(ctx, hx('d0644a'), 6)
    for r_ in range(6):
        for c_ in range(5):
            bx = x - 220 + c_ * 92 + (46 if r_ % 2 else 0)
            if bx > x + 180:
                continue
            ctx.rectangle(bx, y - 320 + r_ * 54, 84, 46)
    setc(ctx, hx('e07a5c')); ctx.fill()
    # fire hole
    ctx.new_path(); ctx.move_to(x - 140, y); ctx.line_to(x - 140, y - 160); ctx.curve_to(x - 140, y - 250, x + 140, y - 250, x + 140, y - 160)
    ctx.line_to(x + 140, y); ctx.close_path(); fl(ctx, hx('3a2430'), 6)
    g = cairo.RadialGradient(x, y - 40, 10, x, y - 40, 240)
    g.add_color_stop_rgba(0, 1, 0.8, 0.3, 0.55); g.add_color_stop_rgba(1, 1, 0.5, 0.2, 0)
    ctx.set_source(g); ctx.arc(x, y - 40, 240, 0, 7); ctx.fill()
    # logs + flames
    for dx, a in ((-50, 0.15), (40, -0.15)):
        ctx.save(); ctx.translate(x + dx, y - 26); ctx.rotate(a); rect_r(ctx, -70, -18, 140, 36, 16); fl(ctx, hx('8a5a3a'), 4); ctx.restore()
    for k, (dx, h_, c) in enumerate(((-50, 110, ORANGE), (10, 150, ORANGE), (60, 100, ORANGE), (0, 90, GOLD), (-30, 60, YEL), (40, 55, YEL))):
        fl_h = h_ * (0.85 + 0.15 * math.sin(lf * 0.4 + k * 1.7))
        sw = 12 * math.sin(lf * 0.3 + k)
        ctx.new_path(); ctx.move_to(x + dx - h_ * 0.32, y - 40)
        ctx.curve_to(x + dx - h_ * 0.35, y - 40 - fl_h * 0.5, x + dx + sw, y - 40 - fl_h * 0.7, x + dx + sw, y - 40 - fl_h)
        ctx.curve_to(x + dx + sw + 10, y - 40 - fl_h * 0.6, x + dx + h_ * 0.35, y - 40 - fl_h * 0.4, x + dx + h_ * 0.32, y - 40)
        ctx.close_path(); fl(ctx, c, 3 if k < 3 else 0.1)
    # mantel
    rect_r(ctx, x - 290, y - 360, 580, 44, 8); fl(ctx, hx('a8642e'), 6)
    # garland with twinkle lights
    ctx.new_path(); ctx.move_to(x - 280, y - 330)
    for j in range(4):
        ctx.curve_to(x - 280 + j * 140 + 40, y - 270, x - 280 + j * 140 + 100, y - 270, x - 280 + (j + 1) * 140, y - 330)
    setc(ctx, INK); ctx.set_line_width(30); ctx.stroke_preserve(); setc(ctx, hx('2fae5f')); ctx.set_line_width(22); ctx.stroke()
    for j in range(8):
        u = (j + 0.5) / 8
        lx = x - 280 + 560 * u
        ly = y - 330 + 44 * math.sin(math.pi * ((560 * u) % 140) / 140)
        on = (int(lf) // 7 + j) % 3 != 0
        cc = (YEL, PINK, CYAN)[j % 3]
        ellipse(ctx, lx, ly, 9, 9); setc(ctx, cc if on else dark(cc, 0.6)); ctx.fill()
    # stockings
    for j, (c, cuff) in enumerate(((RED, WHITE), (BLUE, WHITE), (GREEN, WHITE))):
        sx = x - 170 + j * 170
        sw_ = 0.04 * math.sin(lf * 0.08 + j)
        ctx.save(); ctx.translate(sx, y - 300); ctx.rotate(sw_)
        ctx.new_path(); ctx.move_to(-30, 0); ctx.line_to(30, 0); ctx.line_to(30, 110); ctx.curve_to(30, 150, 10, 160, -20, 160)
        ctx.curve_to(-60, 160, -80, 140, -60, 120); ctx.line_to(-30, 100); ctx.close_path(); fl(ctx, c, 5)
        rect_r(ctx, -38, -16, 76, 36, 12); fl(ctx, cuff, 4)
        ctx.restore()
    # on the mantel: clock, candles, a little snow globe
    ellipse(ctx, x - 190, y - 420, 52, 52); fl(ctx, hx('fffaf0'), 5)
    ctx.move_to(x - 190, y - 420); ctx.line_to(x - 190, y - 452); ctx.move_to(x - 190, y - 420); ctx.line_to(x - 168, y - 412); ink(ctx, 5); ctx.stroke()
    rect_r(ctx, x - 240, y - 380, 100, 20, 6); fl(ctx, hx('a8642e'), 3)
    for j, h_ in enumerate((90, 120)):
        rect_r(ctx, x + 120 + j * 50, y - 360 - h_, 30, h_, 6); fl(ctx, WHITE, 4)
        ellipse(ctx, x + 135 + j * 50, y - 375 - h_ - 3 * math.sin(lf * 0.5 + j), 9, 16); fl(ctx, GOLD, 2)
    ellipse(ctx, x, y - 410, 48, 48); fl(ctx, hx('cfe9ff'), 5)
    ellipse(ctx, x, y - 400, 20, 20); fl(ctx, WHITE, 3)
    rect_r(ctx, x - 44, y - 372, 88, 18, 5); fl(ctx, hx('8a5a3a'), 4)
    # framed family picture above
    rect_r(ctx, x - 110, y - 560 + 30, 220, 140, 8); fl(ctx, GOLD, 6)
    rect_r(ctx, x - 90, y - 560 + 48, 180, 104, 4); fl(ctx, hx('bfe0ff'), 4)
    for j, (c, hh) in enumerate(((BLUE, 60), (PINK, 54), (GREEN, 40))):
        ellipse(ctx, x - 50 + j * 50, y - 560 + 148 - hh, 16, 16); fl(ctx, hx('f3c29a'), 3)
        rect_r(ctx, x - 64 + j * 50, y - 560 + 148 - hh + 14, 28, hh - 14, 6); fl(ctx, c, 3)


def armchair(ctx, x):
    y = GND - 40
    rect_r(ctx, x - 170, y - 360, 340, 260, 60); fl(ctx, hx('7c6cff'), 6)
    rect_r(ctx, x - 200, y - 190, 400, 150, 40); fl(ctx, hx('6a5af0'), 6)
    for s_ in (-1, 1):
        rect_r(ctx, x + s_ * 200 - 50, y - 240, 100, 210, 46); fl(ctx, hx('8a7cff'), 6)
    rect_r(ctx, x - 130, y - 210, 260, 60, 26); fl(ctx, hx('9b8fff'), 5)
    for s_ in (-1, 1):
        rect_r(ctx, x + s_ * 150 - 14, y - 34, 28, 50, 8); fl(ctx, hx('8a5a3a'), 4)
    # a little knitted blanket draped over the arm
    poly(ctx, [(x + 150, y - 260), (x + 240, y - 250), (x + 250, y - 110), (x + 170, y - 120)]); fl(ctx, GOLD, 5)
    for j in range(3):
        ctx.move_to(x + 160 + j * 25, y - 250); ctx.line_to(x + 175 + j * 25, y - 120)
    setc(ctx, hx('e0a020')); ctx.set_line_width(4); ctx.stroke()


def little_tree(ctx, x, lf):
    y = GND - 30
    poly(ctx, [(x - 70, y - 60), (x + 70, y - 60), (x + 55, y + 10), (x - 55, y + 10)]); fl(ctx, RED, 5)
    ctx.rectangle(x - 18, y - 110, 36, 50); fl(ctx, hx('8a5a3a'), 4)
    for i in range(3):
        y0 = y - 100 - i * 120; w = 200 - i * 50
        poly(ctx, [(x - w, y0), (x, y0 - 230), (x + w, y0)]); fl(ctx, hx('2fae5f') if i % 2 == 0 else hx('35b866'), 6)
    for k in range(12):
        v = (k + 0.5) / 12
        yy = y - 130 - 380 * v; hw = 170 * (1 - v)
        on = (int(lf) // 6 + k) % 3 != 0
        cc = (YEL, PINK, CYAN, ORANGE)[k % 4]
        ellipse(ctx, x + hw * math.sin(k * 2.1), yy, 12, 12); setc(ctx, cc if on else dark(cc, 0.6)); ctx.fill()
    # star
    pts = []
    for j in range(10):
        r = 46 if j % 2 == 0 else 20
        a = -math.pi / 2 + j * math.pi / 5
        pts.append((x + r * math.cos(a), y - 540 + r * math.sin(a)))
    poly(ctx, pts); fl(ctx, GOLD, 4)


def room(ctx, lf):
    # wallpaper
    ctx.set_source(vgrad(ctx, 0, 300, 0, FLOORY, [(0, hx('ffe3c8')), (1, hx('ffd2b0'))]))
    ctx.rectangle(-2000, -2000, 6000, FLOORY + 2000); ctx.fill()
    for r_ in range(16):
        for c_ in range(26):
            sx = -600 + c_ * 140 + (70 if r_ % 2 else 0); sy = -200 + r_ * 110
            ctx.move_to(sx, sy - 10); ctx.line_to(sx + 4, sy - 2); ctx.line_to(sx + 12, sy); ctx.line_to(sx + 4, sy + 3)
            ctx.line_to(sx, sy + 11); ctx.line_to(sx - 4, sy + 3); ctx.line_to(sx - 12, sy); ctx.line_to(sx - 4, sy - 2); ctx.close_path()
    setc(ctx, hx('ffbf94')); ctx.fill()
    # floor
    ctx.set_source(vgrad(ctx, 0, FLOORY, 0, FLOORY + 900, [(0, hx('c98450')), (1, hx('b0703e'))]))
    ctx.rectangle(-2000, FLOORY, 6000, 2000); ctx.fill()
    for j in range(40):
        ctx.move_to(-1500 + j * 130, FLOORY); ctx.line_to(-1900 + j * 150, FLOORY + 1000)
    setc(ctx, hx('a8642e')); ctx.set_line_width(4); ctx.stroke()
    ctx.rectangle(-2000, FLOORY - 30, 6000, 36); fl(ctx, hx('fffaf0'), 5)
    window(ctx, 620, 900, lf)
    fireplace(ctx, 1480, lf)
    little_tree(ctx, 280, lf)
    armchair(ctx, 2080)
    # rug
    ellipse(ctx, 1080, GND + 30, 640, 90); fl(ctx, hx('3fd6a0'), 6)
    ellipse(ctx, 1080, GND + 30, 520, 64); setc(ctx, hx('7fe8c0')); ctx.fill()
    ellipse(ctx, 1080, GND + 30, 380, 42); setc(ctx, hx('3fd6a0')); ctx.fill()
    # dog asleep in its bed by the fire
    x = 1860
    ellipse(ctx, x, GND + 60, 130, 34); fl(ctx, hx('ff9ec8'), 5)
    ellipse(ctx, x, GND + 48, 96, 18); setc(ctx, hx('ffd0e4')); ctx.fill()
    dog(ctx, x, GND + 56, 0.42, -1, lf, sleep=True)
    # tape scraps + empty tape rolls on the floor
    for (tx, ty, a) in ((560, GND + 70, 0.4), (640, GND + 40, -0.8), (1500, GND + 90, 0.2)):
        ctx.save(); ctx.translate(tx, ty); ctx.rotate(a); rect_r(ctx, -40, -9, 80, 18, 4); fl(ctx, TAPE, 3); ctx.restore()
    for tx in (700, 1420):
        tape_roll(ctx, tx, GND + 80, 0.8)


def tape_roll(ctx, x, y, s=1.0, empty=True):
    ellipse(ctx, x, y, 34 * s, 22 * s); fl(ctx, hx('e8d2b0') if empty else TAPE, 4)
    ellipse(ctx, x, y, 22 * s, 13 * s); setc(ctx, hx('fff6e6')); ctx.fill()
    ellipse(ctx, x, y, 22 * s, 13 * s); ink(ctx, 3); ctx.stroke()


# ------------------------------------------------------------------ props
def blob_pts(x, y, r, seed=3, n=14, wob=0.12):
    rnd = random.Random(seed)
    pts = []
    for i in range(n):
        a = i * 2 * math.pi / n
        rr = r * (1 + rnd.uniform(-wob, wob))
        pts.append((x + rr * math.cos(a), y + rr * 0.86 * math.sin(a)))
    return pts


def smooth(ctx, pts):
    n = len(pts)
    ctx.new_path()
    mx = [((pts[i][0] + pts[(i + 1) % n][0]) / 2, (pts[i][1] + pts[(i + 1) % n][1]) / 2) for i in range(n)]
    ctx.move_to(*mx[-1])
    for i in range(n):
        ctx.curve_to(pts[i][0], pts[i][1], pts[i][0], pts[i][1], mx[i][0], mx[i][1])
    ctx.close_path()


def tapeball(ctx, x, y, r=150, lf=0, seed=3, rot=0.0, squash=0.0):
    """giant lumpy present made of nothing but tape (a bit of red paper + a crooked bow peeking through)"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(1 + squash, 1 - squash)
    pts = blob_pts(0, 0, r, seed)
    smooth(ctx, pts); fl(ctx, TAPE, 6)
    ctx.save(); smooth(ctx, pts); ctx.clip()
    # red paper patches underneath
    rnd = random.Random(seed + 10)
    for k in range(4):
        ellipse(ctx, rnd.uniform(-r * 0.6, r * 0.6), rnd.uniform(-r * 0.5, r * 0.5), r * 0.22, r * 0.14, rnd.uniform(0, 3)); setc(ctx, (*WRAP, 0.55)); ctx.fill()
    # criss-cross tape strips
    for k in range(16):
        a = rnd.uniform(0, math.pi); off = rnd.uniform(-r * 0.8, r * 0.8)
        ctx.save(); ctx.rotate(a); ctx.rectangle(-r * 1.3, off - 16, r * 2.6, 32)
        setc(ctx, (*TAPE_D, 0.55)); ctx.fill_preserve(); setc(ctx, (0.55, 0.65, 0.8, 0.8)); ctx.set_line_width(2.5); ctx.stroke()
        ctx.restore()
    # shine
    ellipse(ctx, -r * 0.35, -r * 0.42, r * 0.3, r * 0.12, -0.5); setc(ctx, (1, 1, 1, 0.85)); ctx.fill()
    ellipse(ctx, r * 0.4, r * 0.3, r * 0.12, r * 0.06, -0.5); setc(ctx, (1, 1, 1, 0.7)); ctx.fill()
    ctx.restore()
    smooth(ctx, pts); ink(ctx, 6); ctx.stroke()
    for (a0, L, bend) in ((2.3, 0.45, 0.4), (0.6, 0.35, -0.5), (3.9, 0.4, 0.3)):
        ex, ey = r * 0.95 * math.cos(a0), r * 0.82 * math.sin(a0)
        ex2 = ex + r * L * math.cos(a0 + bend) ; ey2 = ey + r * L * math.sin(a0 + bend) + 6 * math.sin(lf * 0.2 + a0)
        strip(ctx, (ex - 10 * math.cos(a0), ey - 10 * math.sin(a0)), (ex2, ey2), 26)
    # crooked squashed bow on top
    ctx.save(); ctx.translate(r * 0.15, -r * 0.82); ctx.rotate(0.35)
    for s_ in (-1, 1):
        ellipse(ctx, s_ * 34, 0, 34, 20, s_ * 0.3); fl(ctx, GOLD, 4)
    ellipse(ctx, 0, 0, 14, 14); fl(ctx, ORANGE, 4)
    ctx.restore()
    ctx.restore()


def strip(ctx, a, b, w=30, alpha=0.9):
    """a tape strip from point a to point b"""
    (x0, y0), (x1, y1) = a, b
    L = math.hypot(x1 - x0, y1 - y0) + 1e-6
    nx, ny = -(y1 - y0) / L * w / 2, (x1 - x0) / L * w / 2
    poly(ctx, [(x0 + nx, y0 + ny), (x1 + nx, y1 + ny), (x1 - nx, y1 - ny), (x0 - nx, y0 - ny)])
    setc(ctx, (*TAPE, alpha)); ctx.fill_preserve(); setc(ctx, INK); ctx.set_line_width(3.5); ctx.stroke()
    ctx.move_to(x0 + nx * 0.4, y0 + ny * 0.4); ctx.line_to(x1 + nx * 0.4, y1 + ny * 0.4); setc(ctx, (1, 1, 1, 0.8)); ctx.set_line_width(4); ctx.stroke()


def scissors(ctx, x, y, s=1.0, a=0.0, bow=True):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    for sg in (-1, 1):
        ctx.save(); ctx.rotate(sg * 0.18)
        poly(ctx, [(-6, -10), (150, -4), (150, 4), (-6, 10)]); fl(ctx, hx('dfe6f0'), 4)
        ctx.restore()
    for sg in (-1, 1):
        ctx.new_path(); ctx.arc(-48, sg * 26, 26, 0, 7); setc(ctx, INK); ctx.set_line_width(22); ctx.stroke()
        ctx.new_path(); ctx.arc(-48, sg * 26, 26, 0, 7); setc(ctx, RED); ctx.set_line_width(14); ctx.stroke()
    ellipse(ctx, 0, 0, 8, 8); fl(ctx, GOLD, 3)
    ctx.move_to(40, -10); ctx.line_to(120, -8); setc(ctx, (1, 1, 1, 0.9)); ctx.set_line_width(4); ctx.stroke()
    if bow:
        for sg in (-1, 1):
            ellipse(ctx, -10 + sg * 26, -26, 26, 15, sg * 0.4); fl(ctx, PINK, 3)
        ellipse(ctx, -10, -26, 10, 10); fl(ctx, PURPLE, 3)
    ctx.restore()


def key(ctx, x, y, a=0.0, bend=0.0, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    ellipse(ctx, -30, 0, 26, 26); fl(ctx, GOLD, 4)
    ellipse(ctx, -36, 0, 8, 8); setc(ctx, hx('fff6e6')); ctx.fill()
    ctx.new_path(); ctx.move_to(-6, 0); ctx.line_to(40, 0)
    ctx.curve_to(60, 0, 70, -40 * bend, 80, -70 * bend)
    setc(ctx, INK); ctx.set_line_width(20); ctx.stroke_preserve(); setc(ctx, GOLD); ctx.set_line_width(12); ctx.stroke()
    ctx.restore()


def present_box(ctx, x, y, s=1.0, lid=0.0):
    """the small red box inside; lid 0..1 flies up"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rect_r(ctx, -90, -70, 180, 120, 8); fl(ctx, RED, 5)
    ctx.rectangle(-12, -70, 24, 120); setc(ctx, GOLD); ctx.fill()
    ctx.save(); ctx.translate(0, -80 - 220 * lid); ctx.rotate(-0.8 * lid)
    rect_r(ctx, -100, -26, 200, 34, 8); fl(ctx, RED, 5)
    ctx.rectangle(-12, -26, 24, 34); setc(ctx, GOLD); ctx.fill()
    ctx.restore()
    ctx.restore()


def flying_strips(ctx, x, y, t, n=14, seed=5):
    rnd = random.Random(seed)
    for k in range(n):
        a = k * 2 * math.pi / n + rnd.uniform(-0.2, 0.2)
        d = 60 + 900 * t * rnd.uniform(0.6, 1.0)
        cx, cy = x + d * math.cos(a), y + d * math.sin(a) + 300 * t * t
        sp = rnd.uniform(4, 9) * t
        ca, sa = math.cos(a + sp), math.sin(a + sp)
        L = rnd.uniform(70, 130)
        strip(ctx, (cx - ca * L, cy - sa * L), (cx + ca * L, cy + sa * L), 30)


def stand(ctx, ch, x, k, p, f_=1, g=GND, lift=0.0):
    p = dict(p); p['head'] = p.get('head', 0) + 1.5 * math.sin(_F[0] * 0.11 + x * 0.013)
    return draw(ctx, x, g - 186 * k - lift, k, f_, ch, p)


def mid(a, b):
    return ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)


# ------------------------------------------------------------------ shot 1: hook
def mom_pull(ctx, lf, x=MOMX, pull=1.0, ch=MOM_R, eye='closed', mouth='open'):
    """Mom holding the tape ball with her back hand, front hand pulling a strip off to the right"""
    wob = math.sin(lf * 0.9)
    m = stand(ctx, ch, x, KM, P(eye=eye, mouth=mouth, torso=-8 - 3 * wob, head=-6, lsh=55, lel=-50, rsh=75 + 8 * pull + 3 * wob, rel=-5,
                                lhip=-8, rhip=10))
    bx, by = m['back'][0] - 70, m['back'][1] + 10
    tapeball(ctx, bx, by, 150, lf, 3, 0.05 * wob)
    hand = m['front']
    strip(ctx, (bx + 90, by - 30), (hand[0] + 6, hand[1]), 34)
    ellipse(ctx, hand[0], hand[1], 26, 24); fl(ctx, ch['skin'], 4)
    twitch(ctx, m['head'][0] + m['R'] * 0.8, m['head'][1] - m['R'] * 1.0, lf, 0.9)
    sweat(ctx, m['head'][0] - m['R'] * 1.05, m['head'][1] - m['R'] * 0.4, lf, 0.8)
    return m


def kid_bounce(ctx, lf, x=KIDX, f_=-1, eye='happy', mouth='grin', p=None, sparkles=True):
    jump = abs(math.sin(lf * 0.3)) * 26
    q = dict(eye=eye, mouth=mouth, lsh=150 + 10 * math.sin(lf * 0.3), lel=-20, rsh=160 - 10 * math.sin(lf * 0.3), rel=-20, head=4)
    q.update(p or {})
    k = stand(ctx, KID, x, KK, P(**q), f_, lift=jump)
    if sparkles:
        for j in range(3):
            a = lf * 0.1 + j * 2.1
            sparkle(ctx, k['head'][0] + math.cos(a) * k['R'] * 1.5, k['head'][1] - k['R'] * 0.3 + math.sin(a) * k['R'] * 1.1, 18,
                    (GOLD, PINK, CYAN)[j])
    return k


def hook_scene(ctx, lf):
    room(ctx, lf)
    mom_pull(ctx, lf)
    kid_bounce(ctx, lf)


def s1(ctx, f, lf=None):
    lf = f if lf is None else lf
    z = 1.08 + 0.04 * eio(pop(lf, 0, 54))
    ty = 120 if os.environ.get('THUMB') else 0
    ctx.save(); cam(ctx, 1060, 1270 - ty, z, 0, shake_at(lf, [0], 6, 8), f)
    hook_scene(ctx, lf)
    ctx.restore()
    card(ctx, 'p1', f, -6 if lf == f else f - lf - 6)
    t = 1 if lf == f else pop(lf, 0, 3)
    label2(ctx, "\"IT'S... ALL...", "TAPE!!\"", WHITE, t, 128, col2=GOLD, y=1480)


# ------------------------------------------------------------------ shot 2: I wrapped it MYSELF -> RIIIP -> THWAP -> ALL the tape
def s2(ctx, f):
    il = f - 66   # 0..134
    if il < 42:
        c = il
        ctx.save(); cam(ctx, 1080, 1180, 0.86, 0, 0, f)
        room(ctx, c)
        m = stand(ctx, MOM, MOMX, KM, P(eye='happy', mouth='grin', lsh=60, lel=-40, rsh=60, rel=-40, head=-4))
        tapeball(ctx, m['front'][0] - 20, m['front'][1] - 10, 150, c, 3)
        twitch(ctx, m['head'][0] + m['R'] * 0.8, m['head'][1] - m['R'] * 1.0, c, 0.9)
        k = stand(ctx, KID, KIDX, KK, P(eye='happy', mouth='grin', lsh=30, lel=-110, rsh=40, rel=-120, head=6, torso=-6), -1)
        for j in range(4):
            a = c * 0.12 + j * 1.57
            sparkle(ctx, k['head'][0] + math.cos(a) * 150, k['head'][1] - 40 + math.sin(a) * 120, 22, (GOLD, PINK, CYAN, MINT)[j])
        ctx.restore()
        label2(ctx, "\"I wrapped it", "MYSELF!\"", WHITE, pop(c, 2, 6), 120, col2=GOLD, y=1470)
        return
    c = il - 42   # 0..92
    snap = 40
    z = 1.35 + 0.08 * eio(c / snap) if c < snap else 1.45
    ctx.save(); cam(ctx, 860, 1250, z, -2, shake_at(c, [snap], 10, 16), f)
    room(ctx, c)
    if c < snap:
        pull = eio(c / snap)
        m = stand(ctx, MOM_R, MOMX - 60, KM, P(eye='closed', mouth='open', torso=-14 * pull, head=-8, lsh=55, lel=-50,
                                                rsh=80, rel=-5, lhip=-10, rhip=14))
        bx, by = m['back'][0] - 70, m['back'][1] + 10
        tapeball(ctx, bx, by, 150, c, 3, 0.0, 0.04 * math.sin(c * 0.8))
        hand = (m['front'][0] + 230 * pull, m['front'][1] - 20 * pull)
        # arm extension: a stretched arm would look odd, so the hand pulls the strip, the arm follows by leaning
        strip(ctx, (bx + 90, by - 30), hand, 34 - 10 * pull)
        ellipse(ctx, hand[0], hand[1], 26, 24); fl(ctx, MOM_R['skin'], 4)
        ctx.move_to(m['front'][0], m['front'][1]); ctx.line_to(hand[0] - 20, hand[1]); setc(ctx, INK); ctx.set_line_width(36); ctx.stroke()
        ctx.move_to(m['front'][0], m['front'][1]); ctx.line_to(hand[0] - 20, hand[1]); setc(ctx, MOM['shirt']); ctx.set_line_width(28); ctx.stroke()
        sweat(ctx, m['head'][0] - m['R'] * 1.05, m['head'][1] - m['R'] * 0.4, c, 0.9)
        kid_bounce(ctx, c, MOMX - 320, 1, sparkles=False)
        ctx.restore()
        label(ctx, "*RIIIIIP...*", 540, 1470, 130, CYAN, 0.03, pop(c, 4, 8))
        return
    u = c - snap
    m = stand(ctx, MOM_R, MOMX - 60, KM, P(eye='shock', mouth='flat', torso=6, head=4, lsh=55, lel=-50, rsh=20, rel=-20))
    bx, by = m['back'][0] - 70, m['back'][1] + 10
    tapeball(ctx, bx, by, 150, c, 3)
    hx_, hy_, R = m['head'][0], m['head'][1], m['R']
    strip(ctx, (bx + 90, by - 30), (hx_ - R * 0.9, hy_ + R * 0.25), 34)
    strip(ctx, (hx_ - R * 1.05, hy_ + R * 0.3), (hx_ + R * 1.05, hy_ - R * 0.05), 56, 0.75)
    if u < 6:
        for k in range(8):
            a = k * math.pi / 4
            ctx.move_to(hx_ + math.cos(a) * R * 1.3, hy_ + math.sin(a) * R * 1.3)
            ctx.line_to(hx_ + math.cos(a) * R * 1.7, hy_ + math.sin(a) * R * 1.7)
        ink(ctx, 8); ctx.stroke()
    k_ = stand(ctx, KID, MOMX - 320, KK, P(eye='happy', mouth='grin', lsh=20, lel=-20, rsh=150, rel=-10, head=4), 1)
    hd = k_['front']
    for j in range(6):
        ellipse(ctx, hd[0] + 6, hd[1] + 30 + j * 26, 34, 20); fl(ctx, hx('e8d2b0'), 4)
        ellipse(ctx, hd[0] + 6, hd[1] + 30 + j * 26, 22, 12); setc(ctx, hx('fff6e6')); ctx.fill()
    ctx.restore()
    if u < 20:
        label(ctx, "*THWAP!*", 540, 1470, 160, ORANGE, -0.04, pop(u, 0, 3))
    else:
        label2(ctx, "\"I used ALL", "the tape!\"", WHITE, pop(u, 20, 24), 120, col2=GOLD, y=1470)


# ------------------------------------------------------------------ shot 3: WHERE are my SCISSORS -> tool montage
def nope(ctx, t, y=1290):
    if t <= 0:
        return
    ctx.save(); ctx.translate(540, y); ctx.rotate(-0.18); s = 1.5 - 0.5 * eout(t); ctx.scale(s, s)
    rect_r(ctx, -230, -80, 460, 160, 20); setc(ctx, (1, 1, 1, 0.85 * t)); ctx.fill_preserve()
    setc(ctx, RED + (t,)); ctx.set_line_width(14); ctx.stroke()
    ctx.restore()
    text(ctx, "NOPE!", 540, y + 4, 120, RED, ow=10, ang=-0.18, shadow=False)


def s3(ctx, f):
    il = f - 200   # 0..170
    if il < 40:
        c = il
        ctx.save(); cam(ctx, 1000, 1240, 1.15, 2, 0, f)
        room(ctx, c)
        look = math.sin(c * 0.25)
        m = stand(ctx, MOM_R, MOMX, KM, P(eye='glare', mouth='open', lsh=55, lel=-50, rsh=130, rel=40, head=10 * look, torso=4 * look), 1 if look > 0 else -1)
        tapeball(ctx, m['back'][0] + (-70 if look > 0 else 70), m['back'][1] + 10, 150, c, 3)
        ctx.restore()
        label2(ctx, "\"WHERE are my", "SCISSORS?!\"", WHITE, pop(c, 2, 6), 120, col2=RED, y=1470)
        return
    if il < 86:   # #1 TEETH
        c = il - 40
        ctx.save(); cam(ctx, 960, 1180, 1.4, -6, 3 if c < 30 else 0, f)
        room(ctx, c)
        bite = abs(math.sin(c * 0.7))
        m = stand(ctx, MOM_R, MOMX, KM, P(eye='closed', mouth='grin', lsh=100, lel=-60, rsh=100, rel=-60, head=6 * bite - 4, torso=4))
        hx_, hy_, R = m['head'][0], m['head'][1], m['R']
        tapeball(ctx, hx_ + R * 1.05 + 10 * bite, hy_ + R * 0.55, 120, c, 4, 0.1 * bite)
        ctx.restore()
        label(ctx, "#1: TEETH", 540, 560, 110, WHITE, -0.03, pop(c, 0, 4))
        if c < 30:
            label(ctx, "*nom nom nom*", 540, 1470, 110, CYAN, 0.03, pop(c, 4, 8))
        nope(ctx, pop(c, 30, 34))
        return
    if il < 128:  # #2 CAR KEYS
        c = il - 86
        ctx.save(); cam(ctx, 1000, 1200, 1.35, 6, shake_at(c, [26], 8, 10), f)
        room(ctx, c)
        stab = abs(math.sin(c * 0.9)) if c < 26 else 0
        m = stand(ctx, MOM_R, MOMX, KM, P(eye='glare', mouth='grin', lsh=50, lel=-50, rsh=80 + 20 * stab, rel=-30 + 10 * stab, head=-4))
        bx, by = m['back'][0] + 160, m['back'][1] + 20
        tapeball(ctx, bx, by, 140, c, 5)
        hd = m['front']
        key(ctx, hd[0] + 10, hd[1], 0.2, eout(pop(c, 26, 30)), 1.2)
        ellipse(ctx, hd[0], hd[1], 24, 22); fl(ctx, MOM_R['skin'], 4)
        ctx.restore()
        label(ctx, "#2: CAR KEYS", 540, 560, 110, WHITE, 0.03, pop(c, 0, 4))
        if c < 26:
            label(ctx, "*scritch scritch*", 540, 1470, 104, CYAN, -0.03, pop(c, 4, 8))
        else:
            label(ctx, "*boing*", 540, 1470, 120, GOLD, -0.03, pop(c, 26, 29))
            nope(ctx, pop(c, 30, 34))
        return
    c = il - 128  # 0..42 #3 DAD tug-of-war
    snap = 20
    ctx.save(); cam(ctx, 1600, 1220, 0.75, -5, shake_at(c, [snap, snap + 12], 10, 14), f)
    room(ctx, c)
    m = stand(ctx, MOM_R, MOMX + 120, KM, P(eye='closed', mouth='open', lsh=60, lel=-40, rsh=60, rel=-40, torso=-14, head=-8, lhip=-14, rhip=16))
    bx, by = m['front'][0], m['front'][1] - 10
    tapeball(ctx, bx, by, 140, c, 3)
    if c < snap:
        pull = eio(c / snap)
        dx = MOMX + 640 + 120 * pull
        d = stand(ctx, DAD, dx, KD, P(eye='closed', mouth='open', torso=-18, head=-10, lsh=70, lel=-10, rsh=80, rel=-10, lhip=16, rhip=-14), -1)
        strip(ctx, (bx + 100, by - 10), d['front'], 34 - 12 * pull)
        sweat(ctx, d['head'][0] + d['R'] * 1.0, d['head'][1] - d['R'] * 0.4, c, 0.9)
    else:
        u = c - snap
        t = eout(clamp(u / 12))
        dx = lerp(MOMX + 760, 2010, t); dy = -260 * math.sin(math.pi * clamp(u / 12)) + (-150 * t)
        rot = -200 * t if u < 12 else -20
        d = draw(ctx, dx, GND - 186 * KD + dy, KD, -1, DAD,
                 P(eye='shock' if u < 12 else 'closed', mouth='scream' if u < 12 else 'wavy', rot=rot if u < 12 else 0, lsh=160, lel=-10, rsh=170, rel=-10,
                   lhip=60 if u >= 12 else 20, rhip=70 if u >= 12 else -20, lkn=-40, rkn=-40))
        if u >= 12:
            for j in range(3):
                a = u * 0.3 + j * 2.1
                sparkle(ctx, d['head'][0] + math.cos(a) * 120, d['head'][1] - 120 + math.sin(a) * 30, 22, GOLD)
    ctx.restore()
    label(ctx, "#3: DAD", 540, 560, 110, WHITE, -0.03, pop(c, 0, 4))
    if c < snap:
        label(ctx, "\"HNNNNGH!!\"", 540, 1470, 120, WHITE, 0.03, pop(c, 4, 8))
    else:
        label(ctx, "*BOING!*", 540, 1470, 140, ORANGE, 0.03, pop(c, snap, snap + 3))
        nope(ctx, pop(c, snap + 14, snap + 18))


# ------------------------------------------------------------------ shot 4: close-up -> mega RIIIP -> scissors
def s4(ctx, f):
    il = f - 370   # 0..100
    if il < 48:
        c = il
        ctx.set_source(vgrad(ctx, 0, 0, 0, H, [(0, hx('ff7a59')), (1, hx('ffcf6a'))])); ctx.paint()
        rays(ctx, 540, 900, 100, 1700, c * 0.02, (1, 0.95, 0.7), 0.35, 14)
        ctx.save(); cam(ctx, 540, 900, 1.0 + 0.08 * eio(c / 48), 0, 4 + shake_at(c, [24], 8, 10), f)
        face(ctx, MOM_R, P(eye='glare', mouth='grin', head=0), 540, 860, 200, 0, 1)
        strip(ctx, (360, 930), (520, 960), 40, 0.8)    # leftover tape on her cheek
        tapeball(ctx, 540, 1330, 230, c, 3, 0.04 * math.sin(c * 0.9))
        for j in range(2):
            ellipse(ctx, 330 + j * 420, 1250, 50, 46); fl(ctx, MOM_R['skin'], 5)
        ctx.restore()
        if c < 24:
            label(ctx, "\"I... WILL...", 540, 560, 120, WHITE, -0.03, pop(c, 2, 6))
        else:
            label(ctx, "\"...OPEN... IT!!\"", 540, 560, 120, GOLD, 0.03, pop(c, 24, 28))
        return
    c = il - 48   # 0..52 the reveal
    burst_t = clamp(c / 16)
    ctx.set_source(vgrad(ctx, 0, 0, 0, H, [(0, hx('8a3cff')), (1, hx('ff5fa8'))])); ctx.paint()
    rays(ctx, 540, 1020, 120, 1700, c * 0.03, (1, 0.95, 0.6), 0.5 * clamp(c / 6), 16)
    ctx.save(); cam(ctx, 540, 1020, 1.0, 0, shake_at(c, [0, 14], 12, 18), f)
    if c < 3:
        tapeball(ctx, 540, 1020, 260, c, 3, 0, 0.1 * c)
    else:
        present_box(ctx, 540, 1150, 1.6, eout(pop(c, 12, 20)))
        if c >= 14:
            rise = max(0.02, eout(pop(c, 14, 26)))
            ellipse(ctx, 540, 1000 - 200 * rise, 260 * rise, 260 * rise); setc(ctx, (1, 0.97, 0.7, 0.5)); ctx.fill()
            scissors(ctx, 540 - 60, 1000 - 200 * rise, 1.7 * rise + 0.01, -0.5 + 0.1 * math.sin(c * 0.2))
            for j in range(5):
                a = c * 0.1 + j * 1.256
                sparkle(ctx, 540 + math.cos(a) * 300, 800 + math.sin(a) * 220, 26 * rise, (GOLD, WHITE, CYAN, PINK, YEL)[j])
        flying_strips(ctx, 540, 1020, burst_t, 16)
    ctx.restore()
    if c < 14:
        label(ctx, "*RIIIIIIP!!*", 540, 560, 140, WHITE, -0.04, pop(c, 0, 3))
    else:
        label2(ctx, "\"...my", "SCISSORS?!\"", WHITE, pop(c, 22, 26), 130, col2=GOLD, y=1470)


# ------------------------------------------------------------------ shot 5: twist -> Dad's turn -> good luck honey -> loop
def s5(ctx, f):
    lf = f - 470
    if lf >= 160:
        return s1(ctx, f, f - 630)
    if lf < 66:   # Mom holding the scissors, kid proud
        c = lf
        ctx.save(); cam(ctx, 1060, 1240, 1.12, 0, 0, f)
        room(ctx, c)
        m = stand(ctx, MOM, MOMX, KM, P(eye='shock', mouth='open', lsh=20, lel=-20, rsh=150, rel=-10, head=-4))
        scissors(ctx, m['front'][0] + 10, m['front'][1] - 40, 1.0, -1.2)
        ellipse(ctx, m['front'][0], m['front'][1], 26, 24); fl(ctx, MOM['skin'], 4)
        present_box(ctx, MOMX - 120, GND - 40, 0.7, 0.0)
        kid_bounce(ctx, c, KIDX, -1, p=dict(lsh=150, rsh=165))
        ctx.restore()
        card(ctx, 'p2', c, 22)
        label2(ctx, "\"SURPRISE! I found", "your SCISSORS!\"", WHITE, pop(c, 2, 6), 104, col2=GOLD, y=1480)
        return
    c = lf - 66   # 0..94 Dad's turn
    ctx.save(); cam(ctx, 1330, 1240, 0.92, 0, shake_at(c, [10], 6, 8), f)
    room(ctx, c)
    smug = c >= 48
    m = stand(ctx, MOM, MOMX - 40, KM, P(eye='smug' if smug else 'shock', mouth='grin' if smug else 'flat',
                                          lsh=-30 if smug else 20, lel=-60 if smug else -20, rsh=20, rel=-30, head=4))
    if smug:
        scissors(ctx, m['back'][0] - 30, m['back'][1] + 10, 0.8, 2.0, False)
    walk = eout(clamp(c / 14))
    dx = lerp(2200, 1640, walk)
    d = stand(ctx, DAD, dx, KD, P(eye='shock' if c >= 18 else 'happy', mouth='flat' if c >= 18 else 'smile', lsh=60, lel=-40, rsh=60, rel=-40, head=-4), -1)
    tapeball(ctx, d['front'][0] - 110, d['front'][1] + 70, 185, c, 9)
    sweat(ctx, d['head'][0] + d['R'] * 1.0, d['head'][1] - d['R'] * 0.5, c, 0.9)
    stand(ctx, KID, 1260, KK, P(eye='happy', mouth='grin', lsh=150, lel=-10, rsh=120, rel=-10, head=4), 1, lift=abs(math.sin(c * 0.3)) * 18)
    ctx.restore()
    card(ctx, 'p2', c + 66, 22)
    if c < 30:
        label(ctx, "\"YOUR TURN, DAD!\"", 540, 1470, 120, GOLD, -0.03, pop(c, 4, 8))
    elif c < 48:
        label(ctx, "\"...uh-oh.\"", 540, 1470, 140, WHITE, 0.03, pop(c, 30, 34))
    else:
        label(ctx, "\"Good luck, honey.\"", 540, 1470, 116, PINK, -0.03, pop(c, 48, 52))


SHOTS = [(0, s1), (66, s2), (200, s3), (370, s4), (470, s5)]
CUTS = (66, 108, 200, 240, 286, 328, 370, 418, 470, 536, 630)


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
                              "-i", "out/kid_wrapped_gift_audio.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-profile:v", "high", "-level", "4.2",
                              "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-g", "30", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                              "-shortest", "-movflags", "+faststart", sys.argv[2]], stdin=subprocess.PIPE)
        for f in range(N):
            p.stdin.write(bytes(render(f).get_data()))
        p.stdin.close(); p.wait()
