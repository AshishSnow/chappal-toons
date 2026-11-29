"""'COOKIES FOR SANTA'. Original, general-audience comedy short, 22s (Christmas season).
Hook:   cosy night living room (fireplace + stockings, tree, sleeping dog): Dad frozen MID-BITE in a flashlight beam,
        cheeks stuffed, milk mustache, cookie at his mouth -> "...HO HO HO?" + caption 'COOKIES FOR SANTA:'.
Beat 1: '8:00 PM' lights on: the kid sets the plate (3 cookies, milk, a carrot) on the little table "For SANTA!"
        -> Dad leans in, huge eyes + drool "...for Santa." -> kid glares + points "DON'T. TOUCH." -> Dad halo "Who, ME?"
Beat 2: '11:58 PM' Dutch-tilt sneak montage in the dark: BITE #1 "JUST ONE." *nom* -> cookies gone "...okay, THREE." /
        SIP #1 *GLUG GLUG GLUG* milk mustache "Santa won't MIND." / ...THE CARROT?! *CRUNCH!* dog wakes and stares.
Close-up (the one face shot): stuffed cheeks, crumbs, blissful "Perfect... CRIME." -> *CLICK!* flashlight in his face.
Twist:  wide: the kid on the left with a flashlight "DAD?!" -> "...HO HO HO?" -> kid lifts an instant camera *FLASH!*
        *bzzzt* photo -> PLOT TWIST: HE GOT A PHOTO. kid waves the photo "Dear Santa..." "I want a DRUM SET."
        -> Dad sweating, cheeks full "...DEAL." -> hook loop."""
from eng3 import *
import doodle, sys, subprocess, random
from doodle import INK, fl, ink, draw
from scenes6 import pop, sparkle, shake_at
from scenes32 import label, rect_r, face, rays
from scenes48 import label2
from scenes58 import sweat, twitch
from scenes65 import dog
from scenes13 import cookie
from scenes106 import carrot
import scenes86 as R86
from scenes86 import xtree, star, FLOOR, GND
from scenes109 import stocking, presents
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
MILK = hx('fbfbff'); CRUMB = hx('c98a4a')
DAD = dict(doodle.DAD, shirt=hx('e8344e'), pants=hx('34477e'))
KID = dict(doodle.BOY, hood=False, shades=False, shirt=hx('22b45a'), pants=hx('3d7bff'))
N = 660
KD, KK = 1.05, 0.85
FPX = 900                 # fireplace centre
TBX, TBY = 1180, 1400     # little cookie table (top)
DADX, KIDX = 1370, 700
TREEX = 1640

CAPS = {'p1': [[("COOKIES ", OUT), ("FOR SANTA:", RED)]],
        'p2': [[("PLOT TWIST:", RED)], [("HE GOT ", OUT), ("A PHOTO.", PURPLE)]]}
scenes13.CAPS = CAPS
card = _card13


# ------------------------------------------------------------------ props
def fireplace(ctx, lf, lit=True):
    x0, x1, top = FPX - 220, FPX + 220, 1190
    rect_r(ctx, x0, top, x1 - x0, FLOOR - top + 10, 8); fl(ctx, hx('e0735a'), 5)
    for j in range(7):                       # bricks
        y = top + 30 + j * 52
        for i in range(5):
            xx = x0 + 12 + i * 90 + (45 if j % 2 else 0)
            if xx + 70 < x1:
                rect_r(ctx, xx, y, 72, 38, 6); setc(ctx, hx('f08a6e')); ctx.fill()
    # opening
    ox0, ox1, oy = FPX - 130, FPX + 130, 1330
    ctx.new_path(); ctx.move_to(ox0, FLOOR + 10); ctx.line_to(ox0, oy + 60); ctx.curve_to(ox0, oy - 10, ox1, oy - 10, ox1, oy + 60)
    ctx.line_to(ox1, FLOOR + 10); ctx.close_path(); fl(ctx, hx('3a2430'), 5)
    if lit:
        for k, (dx, h, c) in enumerate(((-50, 120, ORANGE), (40, 150, ORANGE), (-5, 190, GOLD), (10, 110, YEL))):
            w8 = 10 * math.sin(lf * 0.5 + k * 1.7); hh = h * (0.85 + 0.15 * math.sin(lf * 0.7 + k))
            ctx.new_path(); ctx.move_to(FPX + dx - 45, FLOOR - 10)
            ctx.curve_to(FPX + dx - 50, FLOOR - hh * 0.6, FPX + dx + w8 - 10, FLOOR - hh * 0.8, FPX + dx + w8, FLOOR - hh)
            ctx.curve_to(FPX + dx + w8 + 10, FLOOR - hh * 0.8, FPX + dx + 50, FLOOR - hh * 0.6, FPX + dx + 45, FLOOR - 10)
            ctx.close_path(); fl(ctx, c, 3)
        for dx in (-60, 50):
            rect_r(ctx, FPX + dx - 50, FLOOR - 26, 100, 30, 14); fl(ctx, hx('8a5a3a'), 4)
    # mantel
    rect_r(ctx, x0 - 40, top - 30, x1 - x0 + 80, 38, 8); fl(ctx, hx('a8683e'), 5)
    for k, c in enumerate((RED, GREEN, BLUE)):
        stocking(ctx, FPX - 150 + k * 125, top + 12, c)
    # little garland + candles on the mantel
    for k in range(9):
        ellipse(ctx, x0 - 20 + k * 60, top - 36, 22, 14); fl(ctx, GREEN, 3)
        if k % 2:
            ellipse(ctx, x0 - 20 + k * 60, top - 40, 7, 7); setc(ctx, RED); ctx.fill()


def glow(ctx, x, y, r, col, a):
    g = cairo.RadialGradient(x, y, 10, x, y, r)
    g.add_color_stop_rgba(0, col[0], col[1], col[2], a); g.add_color_stop_rgba(1, col[0], col[1], col[2], 0)
    ctx.set_source(g); ctx.arc(x, y, r, 0, 7); ctx.fill()


def milk_glass(ctx, x, y, full=1.0, a=0.0, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    poly(ctx, [(-30, -100), (30, -100), (24, 0), (-24, 0)]); setc(ctx, (0.85, 0.95, 1.0, 0.8)); ctx.fill()
    if full > 0:
        top = -94 * full
        poly(ctx, [(-24 - 6 * (-top / 100), top), (24 + 6 * (-top / 100), top), (24, 0), (-24, 0)]); setc(ctx, MILK); ctx.fill()
    poly(ctx, [(-30, -100), (30, -100), (24, 0), (-24, 0)]); ink(ctx, 4); ctx.stroke()
    ctx.rectangle(-20, -88, 8, 70); setc(ctx, (1, 1, 1, 0.8)); ctx.fill()
    ctx.restore()


def side_table(ctx):
    for xx in (TBX - 90, TBX + 70):
        rect_r(ctx, xx, TBY + 10, 22, FLOOR + 30 - TBY - 10, 8); fl(ctx, hx('c98a52'), 4)
    rect_r(ctx, TBX - 130, TBY - 10, 260, 30, 10); fl(ctx, hx('dca066'), 5)
    ctx.save(); ctx.new_path(); ctx.move_to(TBX - 130, TBY + 10)      # little red cloth
    for k in range(7):
        ctx.line_to(TBX - 130 + k * 260 / 6, TBY + (50 if k % 2 else 30))
    ctx.line_to(TBX + 130, TBY + 10); ctx.close_path(); fl(ctx, RED, 3); ctx.restore()


def treats(ctx, n_cookies=3, bite=0.0, milk=1.0, carrot_on=True, s=1.0):
    """plate + cookies + milk + carrot on the side table; n_cookies may be fractional (last one bitten)"""
    ellipse(ctx, TBX - 20, TBY - 14, 100, 20); fl(ctx, WHITE, 4)
    ellipse(ctx, TBX - 20, TBY - 17, 70, 12); ink(ctx, 2.5); ctx.stroke()
    for k in range(3):
        if k < n_cookies:
            cookie(ctx, TBX - 60 + k * 38, TBY - 40 - 10 * (k % 2), 30, bite if k == int(n_cookies) - 1 else 0, 0.4 * k)
    if carrot_on:
        carrot(ctx, TBX - 80, TBY - 22, 0.9, 0.1)
    milk_glass(ctx, TBX + 80, TBY - 8, milk)
    # tiny note "for SANTA"
    ctx.save(); ctx.translate(TBX - 100, TBY - 50); ctx.rotate(-0.25)
    rect_r(ctx, -26, -18, 52, 36, 4); fl(ctx, hx('fff6c8'), 3)
    heart(ctx, 0, 2, 9, RED)
    ctx.restore()


def heart(ctx, x, y, r, col=PINK):
    ctx.new_path(); ctx.move_to(x, y + r * 0.7); ctx.curve_to(x - r * 1.4, y - r * 0.3, x - r * 0.5, y - r * 1.3, x, y - r * 0.4)
    ctx.curve_to(x + r * 0.5, y - r * 1.3, x + r * 1.4, y - r * 0.3, x, y + r * 0.7); fl(ctx, col, 3)


def flashlight(ctx, x, y, ang, beam=1.0, length=1100, spread=0.2):
    if beam > 0:
        ctx.new_path(); ctx.move_to(x, y)
        ctx.line_to(x + math.cos(ang - spread) * length, y + math.sin(ang - spread) * length)
        ctx.line_to(x + math.cos(ang + spread) * length, y + math.sin(ang + spread) * length); ctx.close_path()
        g = cairo.LinearGradient(x, y, x + math.cos(ang) * length, y + math.sin(ang) * length)
        g.add_color_stop_rgba(0, 1, 0.97, 0.7, 0.45 * beam); g.add_color_stop_rgba(1, 1, 0.97, 0.7, 0.12 * beam)
        ctx.set_source(g); ctx.fill()
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang)
    rect_r(ctx, -80, -14, 74, 28, 8); fl(ctx, hx('3a5ad8'), 4)
    rect_r(ctx, -10, -22, 22, 44, 6); fl(ctx, YEL if beam > 0 else hx('8a8a96'), 4)
    ctx.restore()


def spot(ctx, x, y, r, a=1.0):
    """warm flashlight spot on the target"""
    glow(ctx, x, y, r, (1, 0.97, 0.75), 0.25 * a)


def camera(ctx, x, y, s=1.0, a=0.0, flash=0.0, photo=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    if photo > 0:                              # photo sliding out of the bottom
        rect_r(ctx, -46, 30, 92, 20 + 90 * photo, 4); fl(ctx, WHITE, 3)
        ctx.rectangle(-36, 40, 72, 10 + 70 * photo); setc(ctx, hx('3a3550')); ctx.fill()
    rect_r(ctx, -70, -60, 140, 100, 20); fl(ctx, hx('ff8ab8'), 5)
    rect_r(ctx, -70, -60, 140, 26, 12); fl(ctx, WHITE, 4)
    ellipse(ctx, 0, -6, 34, 34); fl(ctx, hx('3a3550'), 5)
    ellipse(ctx, 0, -6, 18, 18); setc(ctx, hx('6b8cff')); ctx.fill()
    ellipse(ctx, -6, -12, 6, 6); setc(ctx, WHITE); ctx.fill()
    rect_r(ctx, 30, -54, 30, 18, 4); fl(ctx, YEL if flash > 0 else WHITE, 3)
    ctx.restore()
    if flash > 0:
        glow(ctx, x + 45 * s, y - 45 * s, 260 * flash, (1, 1, 0.9), 0.9 * flash)


def photo_card(ctx, x, y, s=1.0, a=0.0):
    """the instant photo: Dad mid-chew, flash-lit"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    rect_r(ctx, -110, -130, 220, 260, 8); fl(ctx, WHITE, 5)
    ctx.save(); ctx.rectangle(-92, -112, 184, 184); ctx.clip()
    ctx.rectangle(-92, -112, 184, 184); setc(ctx, hx('2a2c4a')); ctx.fill()
    glow(ctx, 0, -20, 140, (1, 0.97, 0.8), 0.6)
    p = P(eye='shock', mouth='open', head=0)
    face(ctx, DAD, p, 0, -10, 62, 0, -1)
    cheeks(ctx, (0, -10), 62)
    milk_tache(ctx, (0, -10), 62)
    cookie(ctx, 40, 40, 26, 0.8, 0.3)
    ctx.restore()
    ctx.rectangle(-92, -112, 184, 184); ink(ctx, 3); ctx.stroke()
    ctx.restore()


def cheeks(ctx, hd, R, puff=1.0):
    if puff <= 0:
        return
    for s_ in (-1, 1):
        ellipse(ctx, hd[0] + s_ * R * 0.78, hd[1] + R * 0.32, R * 0.3 * puff, R * 0.26 * puff); fl(ctx, DAD['skin'], max(2.5, R * 0.03))
        ellipse(ctx, hd[0] + s_ * R * 0.8, hd[1] + R * 0.3, R * 0.12 * puff, R * 0.07 * puff); setc(ctx, hx('ff9aa8') + (0.8,)); ctx.fill()


def milk_tache(ctx, hd, R, f_=-1):
    ctx.new_path()
    ctx.move_to(hd[0] - R * 0.42, hd[1] + R * 0.36)
    ctx.curve_to(hd[0] - R * 0.3, hd[1] + R * 0.18, hd[0] + R * 0.3, hd[1] + R * 0.18, hd[0] + R * 0.42, hd[1] + R * 0.36)
    ctx.curve_to(hd[0] + R * 0.2, hd[1] + R * 0.5, hd[0] - R * 0.2, hd[1] + R * 0.5, hd[0] - R * 0.42, hd[1] + R * 0.36)
    ctx.close_path(); fl(ctx, MILK, max(2.5, R * 0.03))


def crumbs(ctx, hd, R, lf, seed=5, n=9):
    rnd = random.Random(seed)
    for k in range(n):
        a = rnd.uniform(0.2, 2.9); d = rnd.uniform(0.6, 1.1) * R
        x = hd[0] + math.cos(a) * d; y = hd[1] + R * 0.4 + math.sin(a) * d * 0.6 + (lf * 2 + k * 13) % 30 * 0.6
        ellipse(ctx, x, y, R * 0.05, R * 0.04, k); setc(ctx, CRUMB); ctx.fill()


# ------------------------------------------------------------------ set
def room(ctx, lf, night=True):
    R86.room(ctx, lf)
    fireplace(ctx, lf)
    xtree(ctx, TREEX, FLOOR + 10, 760, 0.62, lf=lf, deco=1.0)
    star(ctx, TREEX, FLOOR - 760, 44, 0.1 * math.sin(lf * 0.1))
    presents(ctx, TREEX)
    side_table(ctx)
    if night:
        ctx.rectangle(-3000, -3000, 9000, 9000); setc(ctx, (0.05, 0.06, 0.22, 0.42)); ctx.fill()
        glow(ctx, FPX, FLOOR - 80, 520, (1, 0.6, 0.25), 0.38 + 0.05 * math.sin(lf * 0.6))
        glow(ctx, TREEX, FLOOR - 400, 420, (1, 0.85, 0.5), 0.18)
        star(ctx, TREEX, FLOOR - 760, 44, 0.1 * math.sin(lf * 0.1))


def night_finish(ctx, a=0.18):
    ctx.rectangle(-3000, -3000, 9000, 9000); setc(ctx, (0.05, 0.06, 0.22, a)); ctx.fill()


def stand(ctx, ch, x, k, p, f_=1, g=GND):
    p = dict(p); p['head'] = p.get('head', 0) + 1.5 * math.sin(_F[0] * 0.11 + x * 0.013)
    return draw(ctx, x, g - 186 * k, k, f_, ch, p)


def dad_bite(ctx, lf, x=DADX, eye='shock', mouth='open', puff=1.0, tache=True, cookie_b=0.6, freeze=True):
    """Dad frozen mid-bite, cookie at his mouth (faces left)"""
    jig = 0 if freeze else 2 * math.sin(lf * 0.8)
    d = stand(ctx, DAD, x, KD, P(eye=eye, mouth=mouth, rsh=160, rel=-120, lsh=40, lel=-60, head=-4 + jig, torso=-3), -1)
    hd, R = d['head'], d['R']
    cheeks(ctx, hd, R, puff)
    if tache:
        milk_tache(ctx, hd, R)
    cookie(ctx, d['front'][0] - 18, d['front'][1] - 40, 34, cookie_b, 0.5)
    crumbs(ctx, hd, R, lf)
    return d


def dog_bed(ctx, lf, awake=False):
    x = 380
    ellipse(ctx, x, GND + 50, 130, 34); fl(ctx, hx('8ad0ff'), 5)
    ellipse(ctx, x, GND + 38, 96, 18); setc(ctx, hx('c6ecff')); ctx.fill()
    dog(ctx, x, GND + 46, 0.44, 1, lf, sleep=not awake)


# ------------------------------------------------------------------ shot 1: hook
def hook_scene(ctx, lf, kid_on=False):
    room(ctx, lf)
    dog_bed(ctx, lf)
    d = dad_bite(ctx, lf)
    sweat(ctx, d['head'][0] + d['R'] * 1.05, d['head'][1] - d['R'] * 0.4, lf, 0.9)
    treats(ctx, 1.4, 0.7, 0.15, False)
    night_finish(ctx)
    spot(ctx, d['head'][0], d['head'][1] + 40, 330)
    return d


def s1(ctx, f, lf=None):
    lf = f if lf is None else lf
    z = 1.2 + 0.05 * eio(pop(lf, 0, 54))
    ctx.save(); cam(ctx, 1290, 1270, z, 0, shake_at(lf, [0], 6, 8), f)
    hook_scene(ctx, lf)
    flashlight(ctx, 760, 1180, -0.02 + 0.01 * math.sin(lf * 0.3), 1.0, 1000, 0.17)
    ctx.restore()
    card(ctx, 'p1', f, -6 if lf == f else f - lf - 6)
    t = 1 if lf == f else pop(lf, 0, 3)
    label2(ctx, "\"...HO HO", "HO?\"", WHITE, t, 124, col2=RED, y=1440)


# ------------------------------------------------------------------ shot 2: 8 PM, setting the plate
def s2(ctx, f):
    il = f - 60   # 0..100
    z = 1.12 + 0.05 * eio(il / 100)
    ctx.save(); cam(ctx, 1200, 1270, z, 0, shake_at(il, [70], 6, 10), f)
    room(ctx, il + 60, night=False)
    dog_bed(ctx, il)
    place = eio(pop(il, 2, 16))
    kx = 1000
    if il < 70:
        k = stand(ctx, KID, kx, KK, P(eye='happy', mouth='grin', lsh=20, lel=-20, rsh=90 - 40 * place, rel=-40, head=-4), 1,
                  GND - 6 * abs(math.sin(il * 0.3)))
    else:
        k = stand(ctx, KID, kx, KK, P(eye='glare', mouth='frown', lsh=20, lel=-30, rsh=95, rel=0, head=4), 1)
    lean = eio(pop(il, 28, 40))
    if il < 70:
        d = stand(ctx, DAD, lerp(1560, 1380, lean), KD, P(eye='shock' if il >= 30 else 'normal', mouth='open' if il >= 30 else 'smile',
                                                          torso=-14 * lean, head=-8 * lean, lsh=30, lel=-40, rsh=40, rel=-50), -1)
        if il >= 36:     # drool + heart eyes sparkle
            hd, R = d['head'], d['R']
            ctx.move_to(hd[0] - R * 0.1, hd[1] + R * 0.55)
            ctx.line_to(hd[0] - R * 0.1, hd[1] + R * 0.55 + 10 + 30 * pop(il, 36, 60)); setc(ctx, (0.75, 0.92, 1)); ctx.set_line_width(8); ctx.stroke()
            for s_ in (-1, 1):
                sparkle(ctx, hd[0] + s_ * R * 0.45, hd[1] - R * 0.15, 10 + 4 * math.sin(il * 0.6), YEL)
    else:
        d = stand(ctx, DAD, 1380, KD, P(eye='happy', mouth='smile', lsh=-10, lel=-10, rsh=-10, rel=-10, head=6), -1)
        hd, R = d['head'], d['R']
        y = hd[1] - R * 1.45 + 6 * math.sin(il * 0.2)
        ellipse(ctx, hd[0], y, R * 0.6, R * 0.15); setc(ctx, INK); ctx.set_line_width(18); ctx.stroke()
        ellipse(ctx, hd[0], y, R * 0.6, R * 0.15); setc(ctx, hx('ffe14d')); ctx.set_line_width(10); ctx.stroke()
    side_table(ctx)
    if place < 1:   # kid carries the plate onto the table
        ctx.save(); ctx.translate(lerp(-130, 0, place), lerp(-60, 0, place)); treats(ctx); ctx.restore()
    else:
        treats(ctx)
    for kk in range(3):
        sparkle(ctx, TBX - 80 + kk * 80, TBY - 130 - 30 * (kk % 2), 12 + 5 * math.sin(il * 0.4 + kk), YEL)
    ctx.restore()
    label(ctx, "8:00 PM", 540, 560, 96, GOLD, -0.03, pop(il, 0, 4))
    if il < 30:
        label(ctx, "\"For SANTA!\"", 540, 1440, 128, WHITE, -0.03, pop(il, 4, 8))
    elif il < 56:
        label(ctx, "\"...for Santa.\"", 540, 1440, 120, GOLD, 0.03, pop(il, 32, 36))
    elif il < 84:
        label(ctx, "\"DON'T. TOUCH.\"", 540, 1440, 128, RED, -0.03, pop(il, 58, 62))
    else:
        label(ctx, "\"Who, ME?\"", 540, 1440, 128, WHITE, 0.03, pop(il, 84, 88))


# ------------------------------------------------------------------ shot 3: 11:58 PM sneak montage (Dutch tilt)
TAGS = [("11:58 PM", "BITE #1."), ("11:59 PM", "SIP #1."), ("11:59 PM", "...THE CARROT?!")]


def s3(ctx, f):
    il = f - 160   # 0..150
    i = int(min(2, il // 50)); c = il - 50 * i
    rot = (7, -7, 6)[i]
    hits = ([28], [], [24])[i]
    ccx, ccy, z = ((1300, 1270, 1.3), (1320, 1250, 1.38), (1260, 1290, 1.2))[i]
    ctx.save(); cam(ctx, ccx, ccy, z, rot, shake_at(c, hits, 8, 16), f)
    room(ctx, il + 160)
    if i == 0:
        gone = c >= 28
        dog_bed(ctx, c)
        d = stand(ctx, DAD, DADX, KD, P(eye='closed' if c < 28 else 'happy', mouth='open' if (c // 4) % 2 else 'flat',
                                         rsh=160, rel=-120, lsh=40, lel=-60, torso=-8, head=-6), -1)
        cheeks(ctx, d['head'], d['R'], 0.5 + 0.5 * pop(c, 6, 28))
        if not gone:
            cookie(ctx, d['front'][0] - 18, d['front'][1] - 40, 34, 0.3 + 0.6 * pop(c, 6, 26), 0.5)
        crumbs(ctx, d['head'], d['R'], c, 3, 6 if not gone else 12)
        treats(ctx, 2 if c < 28 else 0, 0, 1.0, True)
    elif i == 1:
        dog_bed(ctx, c)
        tilt = eio(pop(c, 4, 14)) * (1 - eio(pop(c, 34, 40)))
        d = stand(ctx, DAD, DADX, KD, P(eye='closed', mouth='open', rsh=150, rel=-130, lsh=40, lel=-60, torso=-6, head=-14 * tilt), -1)
        cheeks(ctx, d['head'], d['R'], 0.6)
        if c >= 30:
            milk_tache(ctx, d['head'], d['R'])
        treats(ctx, 0, 0, 0, True)
        ellipse(ctx, TBX + 80, TBY - 8, 40, 10); setc(ctx, (0, 0, 0, 0.0)); ctx.fill()
        milk_glass(ctx, d['front'][0] - 30, d['front'][1] - 60, 1 - pop(c, 8, 32), -1.9 * tilt, 1.0)
        if 8 <= c < 34:
            for k in range(3):
                yy = d['head'][1] - d['R'] * 1.2 - ((c * 6 + k * 30) % 90)
                ellipse(ctx, d['head'][0] + 60 + k * 40, yy, 10, 10); setc(ctx, (1, 1, 1, 0.8)); ctx.fill()
    else:
        dog_bed(ctx, c, awake=c >= 24)
        d = stand(ctx, DAD, DADX, KD, P(eye='glare' if c < 24 else 'happy', mouth='grin' if c < 24 else 'open',
                                         rsh=160, rel=-120, lsh=40, lel=-60, torso=-6, head=-4), -1)
        cheeks(ctx, d['head'], d['R'], 1.0)
        milk_tache(ctx, d['head'], d['R'])
        eat = pop(c, 24, 30)
        if eat < 1:
            carrot(ctx, d['front'][0] - 30, d['front'][1] - 46, 1.4, math.pi + 0.2)
        else:
            carrot(ctx, d['front'][0] - 10, d['front'][1] - 46, 0.7, math.pi + 0.2)
            crumbs(ctx, d['head'], d['R'], c, 9, 12)
            for k in range(6):   # orange crunch bits
                a = k * 1.05 + c * 0.05; r = 40 + (c - 24) * 6
                ellipse(ctx, d['head'][0] - 40 + math.cos(a) * r, d['head'][1] + 50 + math.sin(a) * r * 0.6, 8, 6); setc(ctx, ORANGE); ctx.fill()
        treats(ctx, 0, 0, 0, False)
    night_finish(ctx)
    ctx.restore()
    label2(ctx, TAGS[i][0], TAGS[i][1], GOLD, pop(c, 0, 4), 92, col2=WHITE, y=560)
    if i == 0:
        if c < 28:
            label(ctx, "\"Just ONE.\"", 540, 1440, 124, WHITE, -0.03, pop(c, 4, 8))
        else:
            label(ctx, "\"...okay, ALL.\"", 540, 1440, 124, GOLD, 0.03, pop(c, 28, 32))
    elif i == 1:
        if c < 34:
            label(ctx, "*GLUG GLUG GLUG*", 540, 1440, 108, CYAN, -0.03, pop(c, 8, 12))
        else:
            label(ctx, "\"...ahhh.\"", 540, 1440, 128, WHITE, 0.03, pop(c, 34, 38))
    else:
        if c < 24:
            label(ctx, "\"For the... REINDEER.\"", 540, 1440, 100, WHITE, -0.03, pop(c, 4, 8))
        else:
            label(ctx, "*CRUNCH!*", 540, 1440, 140, ORANGE, 0.04, pop(c, 24, 27))


# ------------------------------------------------------------------ shot 4: the one close-up
def s4(ctx, f):
    il = f - 310   # 0..70
    lit = il >= 40
    z = 1.0 + 0.06 * eio(il / 70)
    ctx.set_source(vgrad(ctx, 0, 0, 0, H, [(0, hx('2a2a6a')), (1, hx('5a3a8a'))])); ctx.paint()
    ctx.save(); cam(ctx, 540, 960, z, 0, shake_at(il, [40], 10, 14), f)
    rnd = random.Random(4)
    for k in range(18):
        x, y = rnd.uniform(60, 1020), rnd.uniform(520, 1550)
        sparkle(ctx, x, y, 10 + 5 * math.sin(il * 0.2 + k), (GOLD, WHITE)[k % 2])
    if lit:
        rays(ctx, 540, 960, 200, 1100, il * 0.02, (1, 0.97, 0.75), 0.35, 16)
    Rt = 200
    chew = 6 * math.sin(il * 0.9) if not lit else 0
    p = P(eye='closed' if not lit else 'shock', mouth='grin' if not lit else 'open', head=0)
    face(ctx, DAD, p, 540, 1000 + chew * 0.5, Rt, math.radians(chew * 0.6), -1)
    hd = (540, 1000 + chew * 0.5)
    cheeks(ctx, hd, Rt, 1.0 + 0.06 * math.sin(il * 0.9))
    milk_tache(ctx, hd, Rt)
    crumbs(ctx, hd, Rt, il, 11, 14)
    if lit:
        twitch(ctx, 540 + Rt * 0.8, 1000 - Rt * 0.9, il, 1.6)
        sweat(ctx, 540 - Rt * 1.05, 1000 - Rt * 0.4, il, 1.6)
    ctx.restore()
    if lit:
        ctx.rectangle(0, 0, W, H); setc(ctx, (1, 1, 0.9, 0.5 * (1 - pop(il, 40, 48)))); ctx.fill()
    if il < 40:
        label(ctx, "\"Perfect...", 540, 1440, 120, WHITE, -0.03, pop(il, 3, 7))
        if il >= 20:
            label(ctx, "CRIME.\"", 540, 1550, 120, GOLD, 0.03, pop(il, 20, 24))
    else:
        label(ctx, "*CLICK!*", 540, 1440, 150, YEL, -0.04, pop(il, 40, 43))


# ------------------------------------------------------------------ shot 5: caught -> photo -> deal
def kid_cam(ctx, lf, eye='glare', mouth='frown', cam_up=0.0, light=True, x=KIDX):
    k = stand(ctx, KID, x, KK, P(eye=eye, mouth=mouth, lsh=80 + 30 * cam_up, lel=-30 - 60 * cam_up, rsh=90, rel=0 - 30 * cam_up, head=-2), 1)
    return k


def s5(ctx, f):
    lf = f - 380
    if lf >= 250:
        return s1(ctx, f, f - 630)
    if lf < 110:   # wide: kid with flashlight -> camera flash
        z = 1.08
        ctx.save(); cam(ctx, 1050, 1280, z, 0, shake_at(lf, [0, 66], 8, 14), f)
        room(ctx, lf + 380)
        dog_bed(ctx, lf, awake=True)
        d = dad_bite(ctx, lf)
        if lf >= 66:
            twitch(ctx, d['head'][0] + d['R'] * 0.8, d['head'][1] - d['R'] * 0.9, lf, 1.0)
        treats(ctx, 1.4, 0.7, 0.15, False)
        up = eio(pop(lf, 50, 62))
        k = stand(ctx, KID, KIDX, KK, P(eye='glare' if lf >= 20 else 'shock', mouth='frown' if lf >= 20 else 'open',
                                         lsh=60, lel=-20, rsh=80 + 70 * up, rel=-30 - 70 * up, head=-2), 1)
        night_finish(ctx)
        if lf < 60:
            flashlight(ctx, k['back'][0] + 20, k['back'][1] - 10, -0.08, 1.0, 900, 0.16)
            spot(ctx, d['head'][0], d['head'][1] + 40, 300)
        else:
            flashlight(ctx, k['back'][0] + 20, k['back'][1] - 10, 0.5, 0.4, 500, 0.16)
        fla = 1 - pop(lf, 66, 76) if lf >= 66 else 0
        camera(ctx, k['front'][0] + 20, k['front'][1] - 40 - 60 * up, 0.9, 0, fla, pop(lf, 74, 100))
        ctx.restore()
        if 66 <= lf < 74:
            ctx.rectangle(0, 0, W, H); setc(ctx, (1, 1, 1, 0.85 * (1 - pop(lf, 66, 74)))); ctx.fill()
        if lf >= 78:
            card(ctx, 'p2', lf, 78)
        if lf < 22:
            label(ctx, "\"DAD?!\"", 540, 1440, 140, WHITE, -0.03, pop(lf, 2, 5))
        elif lf < 50:
            label2(ctx, "\"...HO HO", "HO?\"", WHITE, pop(lf, 22, 26), 120, col2=RED, y=1440)
        elif lf < 78:
            label(ctx, "*FLASH!*", 540, 1440, 150, YEL, 0.04, pop(lf, 66, 69))
        else:
            label(ctx, "*bzzzzt...*", 540, 1440, 116, CYAN, -0.03, pop(lf, 78, 82))
        return
    if lf < 190:   # push-in on the kid holding the photo
        il = lf - 110
        z = 1.75 + 0.12 * eio(il / 80)
        ctx.save(); cam(ctx, 700, 1250, z, -3, 0, f)
        room(ctx, lf + 380)
        dog_bed(ctx, lf, awake=True)
        k = stand(ctx, KID, KIDX, KK, P(eye='smug', mouth='grin', lsh=30, lel=-20, rsh=150, rel=-40, head=-6), 1)
        flashlight(ctx, k['back'][0] + 10, k['back'][1] + 10, 1.3, 0.0)
        night_finish(ctx, 0.1)
        wav = 0.08 * math.sin(il * 0.4)
        photo_card(ctx, k['front'][0] + 60, k['front'][1] - 85, 0.9, 0.1 + wav)
        sparkle(ctx, k['front'][0] + 190, k['front'][1] - 170, 18 + 6 * math.sin(il * 0.5), YEL)
        ctx.restore()
        card(ctx, 'p2', il + 40, 0)
        if il < 34:
            label(ctx, "\"Dear Santa...\"", 540, 1440, 120, WHITE, -0.03, pop(il, 4, 8))
        else:
            label2(ctx, "\"I want a", "DRUM SET.\"", WHITE, pop(il, 34, 38), 120, col2=GOLD, y=1440)
        return
    il = lf - 190   # 0..60: Dad sweats + nods "...DEAL."
    z = 1.3
    ctx.save(); cam(ctx, 1250, 1280, z, 0, shake_at(il, [30], 5, 8), f)
    room(ctx, lf + 380)
    nod = 10 * math.sin(il * 0.5) if il >= 26 else 0
    d = stand(ctx, DAD, DADX, KD, P(eye='shock' if il < 26 else 'closed', mouth='wavy', rsh=160, rel=-120, lsh=40, lel=-60, head=nod, torso=-3), -1)
    cheeks(ctx, d['head'], d['R'], 1.0)
    milk_tache(ctx, d['head'], d['R'])
    cookie(ctx, d['front'][0] - 18, d['front'][1] - 40, 34, 0.7, 0.5)
    sweat(ctx, d['head'][0] + d['R'] * 1.05, d['head'][1] - d['R'] * 0.4, il, 1.0)
    sweat(ctx, d['head'][0] - d['R'] * 1.05, d['head'][1] - d['R'] * 0.3, il + 7, 0.9)
    treats(ctx, 1.4, 0.7, 0.15, False)
    # kid's hand pokes in with the photo from the left
    photo_card(ctx, 1000 + 20 * math.sin(il * 0.3), 1130, 0.8, -0.15)
    night_finish(ctx)
    spot(ctx, d['head'][0], d['head'][1] + 40, 300)
    ctx.restore()
    card(ctx, 'p2', il + 120, 0)
    if il < 26:
        label(ctx, "*gulp.*", 540, 1440, 130, CYAN, -0.03, pop(il, 4, 8))
    else:
        label(ctx, "\"...DEAL.\"", 540, 1440, 140, WHITE, 0.03, pop(il, 26, 30))


SHOTS = [(0, s1), (60, s2), (160, s3), (310, s4), (380, s5)]
CUTS = (60, 160, 210, 260, 310, 380, 490, 570, 630)


def render1(f):
    import sketch
    _F[0] = f
    sketch.BOIL[0] = int(f) // 4
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    ctx = cairo.Context(s)
    fn = [fn for st, fn in SHOTS if st <= f][-1]
    fn(ctx, f)
    g = cairo.RadialGradient(W / 2, H / 2, 600, W / 2, H / 2, 1250)
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0.1, 0.05, 0.15, 0.14)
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
                              "-i", "out/cookies_for_santa_audio.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-profile:v", "high", "-level", "4.2",
                              "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-g", "30", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                              "-shortest", "-movflags", "+faststart", sys.argv[2]], stdin=subprocess.PIPE)
        for f in range(N):
            p.stdin.write(bytes(render(f).get_data()))
        p.stdin.close(); p.wait()
