"""INK 3: "The tablecloth trick" (tablecloth). Christmas Day, 6 PM, the dining room. The kid in his new magician's top hat does his
first trick: "TA-DA!!" - the coin falls out of his sleeve and rolls all the way across the floor to Dad's shoe. Dad: "Amateur."
"Watch THIS." - he whips the napkin from under a glass: the glass stays (WHOA!). Then he grips the corner of the BIG tablecloth
under the whole Christmas dinner. Mom, from the far end: "DON'T. YOU. DARE." Dad: "Real magic." Drumroll... YANK! FWOOSH - the
cloth flies off, and EVERYTHING stays. Silence. "WHOAAA!!" Dad: "TA-DAAA!" - he takes a deep bow... BONK, forehead on the table.
The roast turkey slides the whole length of the bare table like a curling stone, Mom catches it at the end - but it hits the
pumpkin pie, the pie flips into the air, flies all the way back down the table... SPLAT on Dad's face. The kid, deadpan: "...ta-da."
Mom walks over with the turkey: "Now make it DISAPPEAR." Dad licks the cream off: "Working on it."
One take. Living room: tree (-860) | magic-kit side table (-560) | kid (-430 -> -130) | arch (60) | dining room: Dad (210) |
table (300..1500) under the chandelier (900), window behind | Mom (1650) | sideboard (1800..2080).
Floor y = 0, wall seam y = -80. Rig + light: ink3.py. Comic words: ink_stayup.py."""
import sys, subprocess, os
from ink3 import *
from ink_stayup import bubble, sfx_word, tag
from ink_forgot import box, rect, ln, vgrad, star5_
FPS = 30; T = 26.0; SLOWF = 1.3; N = int(T * SLOWF * FPS); SEAM = -80; TOP = -1700; X0, X1 = -1150, 2250; SC = 1.25
ARCH = 60; TABLE = (300, 1500); TABY = -300; TREE = -860; SIDE = -600; DADX = 210; MOMX = 1650; LAMP = 900; WIN = (640, -1300, 520, 620); LWIN = (-420, -1230, 300, 640)
GLASS = 365; TURK0 = 640; PIEX = 1400
COIN0, COINR, COINS, AMAT, KW0, WATCH, NAP, WHIP, WHOA1, GRIP, DARE, CAMB, REAL, ROLL, BREATH, YANK, LETGO, WHOA2, TADA, BOW, BONK, SLIDE, HIT, CATCH, SPLAT, TINF, KTADA, MW0, MOMD, WORK = \
    .8, 1.15, 3.0, 3.3, 4.2, 5.0, 5.7, 6.2, 6.8, 8.0, 9.1, 10.6, 11.6, 11.7, 12.6, 13.5, 14.3, 14.4, 15.9, 16.6, 16.95, 17.0, 17.9, 18.3, 19.4, 20.4, 20.9, 20.4, 22.3, 24.1
BUBBLES = [('KID', -.3, 1.7, 'TA-DA!!', 1), ('DAD', AMAT, AMAT + 1.5, 'Amateur.', 0), ('DAD', WATCH, WATCH + 1.5, 'Watch THIS.', 0), ('KID', WHOA1, WHOA1 + 1.5, 'WHOA!', 1),
           ('MOM', DARE, DARE + 1.5, "DON'T. YOU. DARE.", 1), ('DAD', REAL, REAL + 1.5, 'Real magic.', 0), ('KID', WHOA2, WHOA2 + 1.5, 'WHOAAA!!', 1), ('DAD', TADA, TADA + 1.5, 'TA-DAAA!', 1),
           ('KID', KTADA, KTADA + 1.5, '...ta-da.', 0), ('MOM', MOMD, MOMD + 1.6, 'Make it DISAPPEAR.', 0), ('DAD', WORK, T + 2, 'Working on it.', 0)]
SFXW = [(WHIP, WHIP + .8, 'WHIP!', 'nap', -.1, 84), (ROLL + .1, YANK - .65, 'DRRRRRR...', 'kid', .06, 70), (YANK, YANK + .9, 'FWOOSH!', 'yank', -.08, 104),
        (BONK, BONK + .8, 'BONK!', 'bonk', .1, 88), (SPLAT, SPLAT + 1.1, 'SPLAT!!', 'splat', -.08, 108)]
TAGS = [(-.3, 2.6, 'DEC 25, 6 PM')]
SLOW = .5
BUBBLES2 = BUBBLES
SFXW = [(a, b + .5, s_, w, r, z) for a, b, s_, w, r, z in SFXW]
def _syl(s): return max(1, sum(1 for w in s.replace('.', ' ').replace('?', ' ').replace('!', ' ').replace('-', ' ').split() for _ in range(1 + (len(w) > 5))))
LINES = []
for w_, a, b, s_, sh in BUBBLES:
    k = _syl(s_); d = min(.26, (b - a - .4) / k); LINES.append((w_, max(0, a) + .08, [d] * (k - 1) + [d * 1.6], [1.15 if sh else .85] * k))
def talk(who, t):
    m = 0
    for w, t0, d, o in LINES:
        if w == who:
            q = t0
            for a, b in zip(d, o):
                if q - .03 < t < q + a + .03: m = max(m, b * math.sin(math.pi * clamp((t - q + .03) / (a + .06))) ** .7)
                q += a + .03
    return m
def arc(t, t0, t1, a, b, hgt):
    u = clamp((t - t0) / (t1 - t0)); return lerp(a[0], b[0], u), lerp(a[1], b[1], u) - hgt * math.sin(math.pi * u), u
def blend(a, b, w): return (lerp(a[0], b[0], w), lerp(a[1], b[1], w))
def win(t, a, b, d=.22): return seg(t, a - d, a) * (1 - seg(t, b, b + d))
CREAM = (1, .99, .94); WOOD = mix(mix('brick', 'orange', .35), 'ink', .18); CLOTH = mix('brick', 'orange', .12)

# ============================================================ props
def top_hat(c, R):
    """the kid's new magician hat (drawn in head space)"""
    inked(c, [(-.5 * R, -1.02 * R), (.52 * R, -1.02 * R), (.46 * R, -2.05 * R), (-.44 * R, -2.05 * R)], mix('ink', 'navy', .3), 6, hard=True)
    rect(c, -.5 * R, -1.22 * R, 1.0 * R, .18 * R, 'brick'); ln(c, [(-.5 * R, -1.13 * R), (.5 * R, -1.13 * R)], 3, 'yellow', .8)
    ell(c, 0, -1.0 * R, .92 * R, .17 * R); fill(c, 'ink'); ell(c, 0, -1.02 * R, .86 * R, .11 * R); fill(c, mix('ink', 'navy', .35))
    star5_(c, .26 * R, -1.62 * R, .16 * R, 'yellow')
def wand(c, x, y, a):
    c.save(); c.translate(x, y); c.rotate(a); ln(c, [(0, 0), (0, -120)], 13); ln(c, [(0, -2), (0, -92)], 7, mix('ink', 'navy', .4)); ln(c, [(0, -96), (0, -118)], 7, 'paper'); c.restore()
def coin(c, x, y, flat=0.):
    rx, ry = lerp(9, 17, flat), lerp(16, 5, flat); ell(c, x, y - ry, rx + 4, ry + 4); fill(c, 'ink'); ell(c, x, y - ry, rx, ry); fill(c, 'yellow'); ell(c, x - rx * .2, y - ry * 1.2, rx * .4, ry * .35); fill(c, (1, 1, .9), .8)
def glass(c, x, y, a=0.):
    c.save(); c.translate(x, y); c.rotate(a)
    ln(c, [(-18, 0), (18, 0)], 9); ln(c, [(0, 0), (0, -30)], 8); inked(c, [(-24, -30), (24, -30), (30, -86), (-30, -86)], mix(mix('teal', 'paper', .7), (1, 1, 1), .4), 5, hard=True)
    rect(c, -22, -62, 44, 26, mix('brick', 'orange', .2), .9); ln(c, [(-14, -80), (-18, -40)], 4, (1, 1, 1), .8); c.restore()
def napkin(c, x, y, a=0., fold=0.):
    c.save(); c.translate(x, y); c.rotate(a); w_ = lerp(110, 70, fold); inked(c, [(-w_ / 2, -8), (w_ / 2, -8), (w_ / 2 + 6, 4), (-w_ / 2 - 6, 4)], 'yellow', 5, hard=True); c.restore()
def candle(c, x, y, t, s=1.):
    c.save(); c.translate(x, y); c.scale(s, s); box(c, -26, -26, 52, 26, mix('paper', 'yellow', .4), 5); box(c, -11, -170, 22, 146, mix('paper', (1, 1, 1), .3), 5)
    f = 1 + .12 * math.sin(t * 13 + x); smooth(c, [(-10, -176), (0, -176 - 34 * f), (10, -176)], k=.6); fill(c, 'orange'); smooth(c, [(-5, -178), (0, -178 - 18 * f), (5, -178)], k=.6); fill(c, 'yellow'); c.restore()
def gravy(c, x, y, s=1.):
    c.save(); c.translate(x, y); c.scale(s, s); inked(c, [(-50, -8), (50, -8), (70, -56), (40, -48), (-44, -52), (-60, -44)], mix('paper', (1, 1, 1), .3), 6, k=.4)
    ln(c, [(-56, -38), (-80, -54), (-58, -20)], 6); rect(c, -36, -48, 72, 10, mix('brick', 'ink', .4)); ell(c, 0, -4, 60, 10); fill(c, 'ink', .2); c.restore()
def peas(c, x, y, s=1.):
    c.save(); c.translate(x, y); c.scale(s, s); smooth(c, [(-56, -40), (-30, -66), (0, -72), (30, -66), (56, -40)], k=.5); fill(c, mix('teal', 'yellow', .45))
    for k in range(9): ell(c, -44 + 11 * k, -48 - 10 * math.sin(k * 1.7) ** 2, 8, 8); fill(c, 'ink', .7); ell(c, -44 + 11 * k, -50 - 10 * math.sin(k * 1.7) ** 2, 6, 6); fill(c, mix('teal', 'yellow', .55))
    inked(c, [(-64, -40), (64, -40), (48, 0), (-48, 0)], 'teal', 6, hard=True); ln(c, [(-56, -26), (56, -26)], 5, 'paper', .7); c.restore()
def turkey(c, x, y, a=0.):
    """platter + roast turkey, (x, y) = middle of the platter's bottom"""
    c.save(); c.translate(x, y); c.rotate(a)
    ell(c, 0, -10, 128, 22); fill(c, 'ink'); ell(c, 0, -13, 120, 16); fill(c, mix('paper', (1, 1, 1), .45)); ell(c, 0, -13, 96, 10); stroke(c, 4, 'teal', .5)
    for e in (-1, 1): ell(c, e * 84, -22, 16, 10); fill(c, mix('teal', 'yellow', .5))
    body = mix(mix('orange', 'brick', .45), 'yellow', .18)
    inked(c, [(-82, -18), (-92, -60), (-60, -104), (0, -118), (58, -104), (90, -64), (82, -18)], body, 7, k=.55)
    smooth(c, [(-50, -92), (-10, -108), (40, -98), (10, -84)], k=.5); fill(c, mix(body, (1, 1, 1), .3), .8)
    for e in (-1, 1):
        inked(c, [(e * 62, -40), (e * 106, -70), (e * 120, -66), (e * 112, -46), (e * 70, -24)], mix(body, 'brick', .2), 6, k=.5)
        c.save(); c.translate(e * 122, -72); c.rotate(-e * .5); box(c, -9, -14, 18, 22, 'paper', 4); [ln(c, [(-9 + 6 * i, -14), (-6 + 6 * i, -24)], 3, 'paper') for i in range(4)]; c.restore()
    c.restore()
def pie(c, x, y, a=0., flip=0.):
    """pumpkin pie in a tin, (x, y) = bottom middle; flip 1 = upside down"""
    c.save(); c.translate(x, y - 30); c.rotate(a); c.translate(0, 30)
    inked(c, [(-86, -40), (86, -40), (68, 0), (-68, 0)], mix(mix('paper', 'navy', .25), (1, 1, 1), .2), 6, hard=True)
    for i in range(9): ln(c, [(-68 + 17 * i, -4), (-82 + 20.5 * i, -38)], 3, 'ink', .35)
    smooth(c, [(-90, -40), (-60, -54), (0, -58), (60, -54), (90, -40), (60, -34), (-60, -34)], k=.5); fill(c, mix('yellow', 'orange', .2)); stroke(c, 5)
    smooth(c, [(-72, -50), (0, -56), (72, -50), (0, -44)], k=.5); fill(c, mix('orange', 'brick', .15))
    for k in range(4): smooth(c, [(-54 + 36 * k - 14, -50), (-54 + 36 * k, -76), (-54 + 36 * k + 14, -50)], k=.7); fill(c, CREAM); stroke(c, 3.5)
    c.restore()
def tin_face(c, x, y, a, R):
    """the empty pie tin stuck on Dad's face (bottom towards us)"""
    c.save(); c.translate(x, y); c.rotate(a); ell(c, 0, 0, R * 1.12, R * 1.12); fill(c, 'ink'); ell(c, 0, 0, R * 1.04, R * 1.04); fill(c, mix(mix('paper', 'navy', .25), (1, 1, 1), .2))
    ell(c, 0, 0, R * .8, R * .8); stroke(c, 5, 'ink', .45); [ln(c, [(R * .8 * math.cos(k * .52), R * .8 * math.sin(k * .52)), (R * 1.02 * math.cos(k * .52), R * 1.02 * math.sin(k * .52))], 3, 'ink', .35) for k in range(12)]
    for k in range(6): q = k * 1.05 + .4; ell(c, R * 1.0 * math.cos(q), R * 1.0 * math.sin(q), 16, 12); fill(c, CREAM)
    ell(c, -R * .3, -R * .35, R * .25, R * .12, -.6); fill(c, (1, 1, 1), .5); c.restore()
def tin_floor(c, x, y): c.save(); c.translate(x, y); inked(c, [(-68, -40), (68, -40), (86, 0), (-86, 0)], mix(mix('paper', 'navy', .25), (1, 1, 1), .2), 6, hard=True); ell(c, -30, 4, 26, 8); fill(c, mix('orange', 'yellow', .3)); ell(c, 40, 4, 20, 7); fill(c, CREAM); c.restore()

# ============================================================ the painted world (static)
def tree_body(c, x):
    for m in range(4):
        b = -40 - 165 * m; q = 250 - 52 * m; P = [(x - q, b), (x - q * .6, b - 80), (x - q * .22, b - 240), (x, b - 290), (x + q * .22, b - 240), (x + q * .6, b - 80), (x + q, b)]; inked(c, P, mix('teal', 'ink', .22 + .07 * m), 8, k=.5)
        c.new_path(); c.move_to(x - q * .85, b - 30); c.curve_to(x - q * .3, b - 90, x + q * .3, b - 20, x + q * .85, b - 100); stroke(c, 9); c.new_path(); c.move_to(x - q * .85, b - 30); c.curve_to(x - q * .3, b - 90, x + q * .3, b - 20, x + q * .85, b - 100); stroke(c, 4, 'paper')
    for k, (u, y) in enumerate(((-150, -120), (120, -170), (-60, -330), (110, -400), (-100, -540), (50, -580), (-20, -740), (80, -300), (-160, -260))):
        ell(c, x + u, y, 20, 20); fill(c, 'ink'); ell(c, x + u, y, 15, 15); fill(c, ('orange', 'yellow', 'brick')[k % 3])
    c.save(); c.translate(x, -790); star5_(c, 0, 0, 60, 'ink'); star5_(c, 0, 0, 48, 'yellow'); c.restore()
    box(c, x - 46, -50, 92, 50, 'brick', 6)
    for gx, w_, h_, cl in ((-180, 90, 60, 'teal'), (170, 70, 50, 'yellow')):    # the presents left after the morning: just two
        box(c, x + gx - w_ / 2, -h_, w_, h_, cl, 6); ln(c, [(x + gx, -h_), (x + gx, 0)], 9, 'paper')
    for k in range(6): r = random.Random(k); px_ = x - 300 + r.uniform(0, 640); smooth(c, [(px_ - 40, 0), (px_ - 10, -24 - 10 * r.random()), (px_ + 30, -18), (px_ + 44, 0)], k=.6); fill(c, ('orange', 'teal', 'yellow')[k % 3], .9); stroke(c, 4)   # crumpled gift wrap
def chair_back(c, x):
    cl = mix(WOOD, 'ink', .1); ln(c, [(x - 70, TABY + 40), (x - 76, TABY - 270)], 16); ln(c, [(x + 70, TABY + 40), (x + 76, TABY - 270)], 16); ln(c, [(x - 70, TABY + 40), (x - 76, TABY - 270)], 9, cl); ln(c, [(x + 70, TABY + 40), (x + 76, TABY - 270)], 9, cl)
    inked(c, [(x - 90, TABY - 300), (x + 90, TABY - 300), (x + 84, TABY - 240), (x - 84, TABY - 240)], cl, 7, hard=True); box(c, x - 60, TABY - 190, 120, 22, cl, 5)
    ell(c, x, TABY - 270, 14, 14); fill(c, 'yellow')
def paint_world():
    w, h = int((X1 - X0) * SC), int((620 - TOP + 60) * SC); s = cairo.ImageSurface(cairo.FORMAT_RGB24, w, h); c = cairo.Context(s); c.scale(SC, SC); c.translate(-X0, -(TOP - 60))
    # ---- living room wall: soft sage-mint with cream dots, teal wainscot, garland
    vgrad(c, X0, TOP - 60, ARCH - X0, SEAM - TOP + 60, mix(mix('teal', 'paper', .78), (1, 1, 1), .2), mix(mix('teal', 'paper', .7), 'yellow', .06))
    for j in range(16):
        for i in range(14): ell(c, X0 + 40 + 90 * i + 45 * (j % 2), TOP + 40 + 90 * j, 7, 7); fill(c, 'paper', .7)
    rect(c, X0, -420, ARCH - X0, 340, mix('teal', 'paper', .45)); ln(c, [(X0, -420), (ARCH, -420)], 12); ln(c, [(X0, -424), (ARCH, -424)], 6, 'yellow')
    for x in range(X0 + 30, ARCH - 60, 160): box(c, x, -390, 130, 270, mix('teal', 'paper', .35), 4)
    c.new_path(); [c.line_to(X0 + 20 * i, -1450 + 50 * math.sin(i * math.pi / 12) ** 2) for i in range(int((ARCH - X0) / 20) + 1)]; stroke(c, 16, mix('teal', 'ink', .3))
    for i in range(0, int((ARCH - X0) / 20) + 1, 6): x = X0 + 20 * i; ell(c, x, -1450 + 50 * math.sin(i * math.pi / 12) ** 2 + 16, 10, 12); fill(c, 'ink'); ell(c, x, -1450 + 50 * math.sin(i * math.pi / 12) ** 2 + 16, 7, 9); fill(c, ('yellow', 'orange', 'paper')[i // 6 % 3])
    # living-room window (evening, snowy)
    x, y, ww, wh = LWIN; box(c, x - 26, y - 26, ww + 52, wh + 52, 'paper', 8); vgrad(c, x, y, ww, wh, mix(mix('teal', 'paper', .35), 'yellow', .12), mix(mix('teal', 'paper', .5), 'orange', .15))
    c.save(); c.rectangle(x, y, ww, wh); c.clip(); smooth(c, [(x - 60, y + wh + 20), (x + 80, y + wh - 140), (x + 240, y + wh - 100), (x + ww + 60, y + wh + 20)], k=.6); fill(c, (.97, .98, 1))
    for px_, q in ((x + 60, 120), (x + 230, 90)): [(poly(c, [(px_ - q * (.42 - .1 * m), y + wh - 90 - q * .55 * m), (px_, y + wh - 90 - q * (.55 * m + .85)), (px_ + q * (.42 - .1 * m), y + wh - 90 - q * .55 * m)]), fill(c, mix('teal', 'ink', .3))) for m in range(3)]
    ell(c, x + 220, y + 120, 34, 34); fill(c, (1, 1, .95)); c.restore()
    ln(c, [(x + ww / 2, y), (x + ww / 2, y + wh)], 12); ln(c, [(x + ww / 2, y), (x + ww / 2, y + wh)], 6, 'paper'); ln(c, [(x, y + wh * .45), (x + ww, y + wh * .45)], 12); ln(c, [(x, y + wh * .45), (x + ww, y + wh * .45)], 6, 'paper')
    box(c, x - 46, y + wh + 14, ww + 92, 26, 'paper', 7)
    # framed pictures
    for k, (px, py, pw, ph, cl) in enumerate(((-1000, -1000, 120, 150, 'orange'), (-640, -1060, 140, 110, 'yellow'))):
        box(c, px - pw / 2 - 14, py - ph / 2 - 14, pw + 28, ph + 28, 'paper', 6); rect(c, px - pw / 2, py - ph / 2, pw, ph, mix(cl, 'paper', .3)); star5_(c, px, py, 32, 'brick') if k else smooth(c, [(px - 50, py + 60), (px, py - 30), (px + 50, py + 60)], k=.5) or fill(c, 'paper')
    # the magic-kit side table: the open MAGIC box (no word), a cup, a deck of cards, a toy rabbit
    box(c, SIDE - 120, -270, 240, 22, mix(WOOD, 'paper', .15), 6); ln(c, [(SIDE - 96, -248), (SIDE - 104, 0)], 10); ln(c, [(SIDE + 96, -248), (SIDE + 104, 0)], 10)
    box(c, SIDE - 110, -360, 130, 90, 'navy', 6); inked(c, [(SIDE - 110, -360), (SIDE + 20, -360), (SIDE + 4, -440), (SIDE - 126, -440)], mix('navy', 'teal', .4), 6, hard=True)
    for k in range(5): star5_(c, SIDE - 90 + 25 * k, -320 + 12 * (k % 2), 10, 'yellow')
    inked(c, [(SIDE + 40, -270), (SIDE + 90, -270), (SIDE + 80, -330), (SIDE + 50, -330)], 'orange', 5, hard=True)
    box(c, SIDE + 100, -292, 40, 22, 'paper', 4); rect(c, SIDE + 108, -287, 8, 12, 'brick')
    # ---- the arch
    box(c, ARCH - 30, TOP - 60, 60, SEAM - TOP + 60, mix('orange', 'paper', .45), 7)
    # ---- dining room: warm cream wallpaper with soft orange diamonds, teal wainscot, window, chandelier, pictures, sideboard
    vgrad(c, ARCH + 30, TOP - 60, X1 - ARCH - 30, SEAM - TOP + 60, mix(mix('paper', (1, 1, 1), .35), 'orange', .05), mix('paper', (1, 1, 1), .15))
    for j in range(15):
        for i in range(20): x_ = ARCH + 60 + 120 * i + 60 * (j % 2); y_ = TOP + 20 + 90 * j; poly(c, [(x_, y_ - 26), (x_ + 18, y_), (x_, y_ + 26), (x_ - 18, y_)]); fill(c, mix('orange', 'paper', .72), .8)
    rect(c, ARCH + 30, -420, X1 - ARCH - 30, 340, mix('teal', 'navy', .15)); ln(c, [(ARCH + 30, -420), (X1, -420)], 12); ln(c, [(ARCH + 30, -424), (X1, -424)], 6, 'yellow')
    for x in range(ARCH + 60, X1, 170): box(c, x, -390, 140, 270, mix('teal', 'paper', .25), 4)
    x, y, ww, wh = WIN; box(c, x - 30, y - 30, ww + 60, wh + 60, 'paper', 8); vgrad(c, x, y, ww, wh, mix(mix('teal', 'paper', .35), 'yellow', .12), mix(mix('teal', 'paper', .45), 'orange', .18))
    c.save(); c.rectangle(x, y, ww, wh); c.clip()
    for k, (hx_, hy_) in enumerate(((x - 30, y + wh - 200), (x + 300, y + wh - 160))): smooth(c, [(hx_ - 220, y + wh + 20), (hx_ - 60, hy_), (hx_ + 120, hy_ + 20), (hx_ + 280, y + wh + 20)], k=.6); fill(c, mix((.97, .98, 1), 'teal', .08 * k))
    for hxx in (x + 120, x + 360):                                             # neighbours' little houses with lit windows
        box(c, hxx - 50, y + wh - 230, 100, 80, mix('brick', 'paper', .3), 5); poly(c, [(hxx - 62, y + wh - 230), (hxx, y + wh - 290), (hxx + 62, y + wh - 230)]); fill(c, (.97, .98, 1)); stroke(c, 5); box(c, hxx - 16, y + wh - 210, 32, 28, 'yellow', 4)
    ell(c, x + 440, y + 110, 36, 36); fill(c, (1, 1, .95)); c.restore()
    ln(c, [(x + ww / 2, y), (x + ww / 2, y + wh)], 12); ln(c, [(x + ww / 2, y), (x + ww / 2, y + wh)], 6, 'paper')
    box(c, x - 60, y + wh + 16, ww + 120, 28, 'paper', 7)
    for e, x_ in ((-1, x - 30), (1, x + ww + 30)): inked(c, [(x_ - 45 * (e < 0) - 10, y - 60), (x_ + 45 * (e > 0) + 10, y - 60), (x_ + e * 18 + 26 * (e > 0), y + wh + 50), (x_ - 64 * (e < 0) + e * 10, y + wh + 60)], 'brick', 6, k=.25)
    box(c, x - 70, y - 80, ww + 140, 26, 'teal', 6); c.new_path(); [c.line_to(x - 60 + 20 * i, y - 40 + 30 * math.sin(i * math.pi / 8) ** 2) for i in range(int((ww + 120) / 20) + 1)]; stroke(c, 14, mix('teal', 'ink', .3))
    for k, (px, py, pw, ph, cl) in enumerate(((260, -1000, 130, 160, 'teal'), (1450, -1020, 170, 130, 'yellow'), (1760, -980, 110, 110, 'orange'))):
        box(c, px - pw / 2 - 14, py - ph / 2 - 14, pw + 28, ph + 28, 'paper', 6); rect(c, px - pw / 2, py - ph / 2, pw, ph, mix(cl, 'paper', .3))
        if k == 0: [ell(c, px - 30 + 30 * i, py + 40, 16, 16 + 10 * i) or fill(c, 'ink', .75) for i in range(3)]
        elif k == 1: smooth(c, [(px - 70, py + 50), (px - 20, py - 20), (px + 30, py + 10), (px + 70, py + 50)], k=.5); fill(c, 'paper')
        else: star5_(c, px, py, 34, 'brick')
    # chandelier over the table (glow is live)
    ln(c, [(LAMP, TOP - 60), (LAMP, -1180)], 8); inked(c, [(LAMP - 150, -1090), (LAMP + 150, -1090), (LAMP + 90, -1150), (LAMP - 90, -1150)], mix('yellow', 'orange', .3), 7, hard=True)
    for k in range(5): xx = LAMP - 120 + 60 * k; ln(c, [(xx, -1090), (xx, -1060)], 6); inked(c, [(xx - 22, -1060), (xx + 22, -1060), (xx + 14, -1010), (xx - 14, -1010)], 'yellow', 5, hard=True)
    # sideboard with plates + a little poinsettia
    a, b = 1800, 2100; box(c, a, -420, b - a, 340, mix(WOOD, 'paper', .2), 8); box(c, a - 14, -440, b - a + 28, 26, mix(WOOD, 'ink', .1), 6)
    for k in range(2): box(c, a + 20 + 140 * k, -390, 120, 250, mix(WOOD, 'paper', .3), 5); ell(c, a + 125 + 140 * k * 0 + (-30 if k else 0) + 40 * k, -270, 7, 7); fill(c, 'yellow')
    for k in range(3): ell(c, a + 60 + 90 * k, -500, 44, 44); fill(c, 'ink'); ell(c, a + 60 + 90 * k, -500, 38, 38); fill(c, mix('paper', (1, 1, 1), .4)); ell(c, a + 60 + 90 * k, -500, 26, 26); stroke(c, 4, 'teal', .6)
    box(c, a + 230, -500, 50, 60, 'brick', 5); [smooth(c, [(a + 255, -500), (a + 225 + 30 * k, -580), (a + 265 + 20 * k, -560)], k=.5) or fill(c, 'brick') for k in range(3)]; ell(c, a + 255, -560, 10, 10); fill(c, 'yellow')
    # chairs behind the table + the bare wooden table (the cloth + everything on it are live)
    for x in (470, 900, 1330): chair_back(c, x)
    a, b = TABLE
    for x_ in (a + 40, b - 60): box(c, x_, TABY + 40, 22, -TABY - 46, mix(WOOD, 'ink', .2), 5)
    inked(c, [(a - 10, TABY - 16), (b + 10, TABY - 16), (b + 10, TABY + 34), (a - 10, TABY + 34)], WOOD, 7, hard=True)
    rect(c, a - 4, TABY - 12, b - a + 8, 8, mix(WOOD, (1, 1, 1), .35), .8); ln(c, [(a + 60, TABY + 12), (b - 120, TABY + 12)], 3, 'ink', .25)
    box(c, a + 20, TABY + 34, b - a - 40, 40, mix(WOOD, 'ink', .1), 6)
    # ---- floor: warm planks everywhere, a long rug under the table, a round rug in the living room
    vgrad(c, X0, SEAM, X1 - X0, 700, mix('orange', 'paper', .55), mix('orange', 'paper', .42)); ys = [SEAM + 700 * (k / 10) ** 1.5 for k in range(11)]
    for j in range(10):
        ln(c, [(X0, ys[j]), (X1, ys[j])], 3, 'ink', .28)
        for i in range(-1, 16): x_ = X0 + 240 * i + (j % 3) * 80 - 25 * j; ln(c, [(x_, ys[j]), (x_ - 8, ys[j + 1])], 3, 'ink', .22)
    ln(c, [(X0, SEAM), (X1, SEAM)], 8)
    inked(c, [(TABLE[0] - 160, -40), (TABLE[1] + 160, -40), (TABLE[1] + 220, 110), (TABLE[0] - 220, 110)], mix('brick', 'paper', .35), 7, hard=True)
    for k in range(3): ln(c, [(TABLE[0] - 160 + 25 * k, -20 + 40 * k), (TABLE[1] + 160 + 25 * k, -20 + 40 * k)], 6, 'yellow' if k == 1 else 'paper', .7)
    ell(c, -480, 70, 380, 52); fill(c, 'ink'); ell(c, -480, 70, 366, 44); fill(c, mix('yellow', 'paper', .45)); ell(c, -480, 70, 260, 30); stroke(c, 8, 'orange', .6)
    ell(c, TREE, 4, 290, 16); fill(c, 'ink', .14)
    s.flush(); A = np.ndarray((h, s.get_stride() // 4, 4), np.uint8, s.get_data())[:, :w, :3].astype(np.float32)
    # ---- light: high soft early-evening base, chandelier pool over the table, the tree, the windows
    k = 8; gx, gy = np.meshgrid(np.arange(0, w, k) / SC + X0, np.arange(0, h, k) / SC + TOP - 60); L = np.zeros(gx.shape + (3,), np.float32); L[:] = (1.0, .99, .98)
    def pool(x, y, rx, ry, a, cl): d = np.hypot((gx - x) / rx, (gy - y) / ry); L[:] = L + (np.exp(-d * d * 1.6) * a)[..., None] * np.array(cl[::-1], np.float32)
    pool(LAMP, -700, 900, 700, .16, (1, .88, .6)); pool(TREE, -420, 330, 480, .12, (1, .85, .5)); pool(WIN[0] + 260, -900, 500, 500, .06, (.85, .95, 1)); pool(LWIN[0] + 150, -900, 350, 450, .06, (.85, .95, 1))
    L *= (1 - .08 * np.clip((-1250 - gy) / 450, 0, 1))[..., None]; L *= (1 - .14 * np.exp(-((gy - SEAM) / 30) ** 2))[..., None]
    n = np.random.default_rng(3).normal(0, 1, (h // 3 + 2, w // 3 + 2)).astype(np.float32); n = cv2.resize(cv2.GaussianBlur(n, (0, 0), 1.2), (w, h)) * 6
    A = A * cv2.resize(cv2.GaussianBlur(L, (0, 0), 3), (w, h), interpolation=cv2.INTER_CUBIC) + n[..., None]
    return np.clip(A, 0, 255).astype(np.uint8)
def world():
    f = 'out/world_cloth.npy'
    if not os.path.exists(f) or os.path.getmtime(f) < os.path.getmtime(__file__) and not os.environ.get('CHUNK'): np.save(f, paint_world())
    return np.load(f, mmap_mode='r')

# ============================================================ where everybody is
def kid_x(t): return glide(t, [(0, -430), (KW0, -430), (5.4, -130), (T, -130)])
def dad_x(t): return DADX
def mom_x(t): return glide(t, [(0, MOMX), (MW0, MOMX), (22.0, 640), (T, 640)])
WK, WM, WD = Walker(kid_x, T, 118), Walker(mom_x, T, MOM['cyc']), Walker(dad_x, T, DAD['cyc'])
L_, R_ = dict(yaw=-.75, px=-1), dict(yaw=.75, px=1)
KK = Track({**BASE, **R_, 'py': 0, 'open': 1.3, 'ms': .95, 'mw': .42, 'brow': .5, 'bh': .8, 'lx': -110, 'ly': -150, 'rx': 120, 'ry': -160, 'lg': .1, 'rg': .7}, [
    (COIN0 + .05, dict(open=1.4, ms=-.2, mw=.28, py=.8, px=.6, brow=.6, bh=1, lx=-60, ly=40, rx=70, ry=20), .2),
    (COINR + .3, dict(yaw=.6, px=1, py=.9, open=1.1, ms=-.35, brow=-.2, bh=.4), .3), (AMAT + .1, dict(py=.1, open=.95, ms=-.45, brow=-.5, bh=.1, lx=-70, ly=80, rx=70, ry=80), .3),
    (WHOA1 - .05, dict(open=1.45, ms=.6, mw=.4, mo=.2, brow=.8, bh=1, py=0, lx=-100, ly=-120, rx=100, ry=-120, lg=.1), .15), (WHOA1 + .9, dict(mo=0, open=1.2, lx=-60, ly=60, rx=70, ry=40), .3),
    (GRIP + .2, dict(open=1.35, brow=.7, bh=1, ms=-.3, py=.3), .25), (ROLL, dict(open=1.1, ms=.7, mw=.36, brow=.3, bh=.5, lx=-50, ly=40, rx=60, ry=30, lg=.8), .25),
    (BREATH, dict(open=1.25, ms=.3, brow=.6, bh=.9), .3), (YANK, dict(open=1.45, ms=-.4, mo=.3, brow=.9, bh=1, lean=-.08), .12),
    (WHOA2, dict(open=1.45, mo=0, ms=.95, mw=.42, lean=.04, lx=-110, ly=-150, rx=120, ry=-160, lg=.1), .2), (TADA + .3, dict(open=1.2, ms=.8, lean=0, lx=-70, ly=60, rx=70, ry=40), .3),
    (BONK, dict(open=1.4, ms=-.4, brow=.8, bh=1, py=.5, lx=-40, ly=-60, rx=40, ry=-60), .15), (SLIDE + .3, dict(py=.2, px=1), .2),
    (SPLAT, dict(open=1.45, ms=-.5, mo=.3, py=0), .12), (KTADA - .3, dict(open=.5, ms=-.05, mw=.3, mo=0, brow=-.4, bh=0, py=.1, lean=0, lx=40, ly=-20, rx=70, ry=80, lg=.9), .35),
    (MOMD + .1, dict(open=.85, ms=.4, brow=.1, bh=.3), .3), (WORK + .3, dict(open=1.2, ms=.9, mw=.42, brow=.4, bh=.6), .3)])
DK = Track({**BASE, **R_, 'py': .3, 'open': .9, 'ms': .4, 'brow': .1, 'bh': .2, 'lg': .7, 'rg': .7}, [
    (.6, dict(yaw=-.6, px=-1, py=.2, open=.95, ms=.55, brow=-.2), .4), (COINS, dict(py=1, px=-.6, open=.8, ms=.6, brow=-.4, bh=.1), .3),
    (AMAT, dict(py=.2, px=-1, open=.6, ms=.6, mw=.32, brow=-.6, lean=-.05), .3), (WATCH, dict(open=.85, ms=.8, brow=.3, bh=.5, lean=0), .3),
    (NAP - .3, dict(**R_, py=.8, open=.9, ms=.5, brow=.2), .3), (WHIP, dict(lean=-.12), .1), (WHIP + .35, dict(lean=0, open=.6, ms=.9, mw=.4, blush=.4), .3),
    (WHOA1 + .2, dict(yaw=-.5, px=-1, py=.2), .3), (GRIP - .3, dict(**R_, py=.7, lean=.18, crouch=.08, open=.85, ms=.6, blush=0), .35),
    (DARE + .1, dict(py=.1, open=.95, ms=.5, brow=.1, bh=.3), .3), (CAMB + .3, dict(yaw=-.5, px=-1, py=.2, open=.55, ms=.75, mw=.36, brow=-.5, bh=0), .3),
    (BREATH, dict(**R_, py=.4, open=.08, ms=.3, sq=.03, lean=.12), .4), (YANK - .05, dict(open=1.3, brow=.6, bh=1, ms=-.2, lean=-.28, crouch=0, sq=0), .1),
    (LETGO, dict(px=1, py=.1, open=1.2, ms=.4, brow=.6, bh=.9, lean=-.08), .3), (WHOA2 + .6, dict(open=1.0, ms=.9, mw=.42, brow=.4, bh=.6, lean=0), .3),
    (TADA, dict(yaw=-.3, px=-.6, py=0, open=1.15, ms=.95, mw=.44, lx=-150, ly=-150, rx=160, ry=-150, lg=.1, rg=.1, lean=-.05), .25),
    (BOW, dict(**R_, py=1, open=.1, ms=.6, lean=.78, crouch=.12, lx=-40, ly=-70, rx=40, ry=-80), .3, .7), (BONK + .05, dict(sq=-.06, open=1.4, ms=-.3, brow=.6, bh=1), .08),
    (BONK + .45, dict(lean=.25, crouch=.05, sq=0, py=.3, open=.6, ms=-.2, brow=-.3, bh=.2, lx=-70, ly=80, rx=70, ry=80, lg=.7, rg=.7), .35),
    (SLIDE + .35, dict(lean=0, crouch=0, px=1, py=.3, open=1.25, ms=-.35, brow=.6, bh=.9), .3), (HIT + .3, dict(py=-.4, open=1.4, ms=-.3, mo=.2, brow=.8, bh=1), .25),
    (SPLAT - .4, dict(open=1.45, mo=.3, ms=-.5), .15), (SPLAT, dict(lean=-.18, mo=0, open=.2, lx=-120, ly=-60, rx=120, ry=-60, lg=.2, rg=.2), .12),
    (TINF, dict(lean=0, open=.95, ms=-.25, brow=-.1, bh=.2, py=.2, lx=-70, ly=80, rx=70, ry=80, lg=.7, rg=.7), .3), (KTADA + .1, dict(yaw=-.5, px=-1, py=.4, open=.5, ms=-.2), .3),
    (MW0 + 1.4, dict(**R_, py=.2, open=.9, ms=-.1), .4), (WORK - .1, dict(py=-.5, px=.6, open=.75, ms=.7, mw=.38, brow=.3, bh=.5, blush=.4), .3)])
MK = Track({**BASE, **L_, 'py': .4, 'open': .9, 'ms': .5, 'brow': .1, 'bh': .2, 'lx': -60, 'ly': 110, 'rx': 60, 'ry': 110}, [
    (GRIP + .3, dict(open=1.3, ms=-.3, brow=.5, bh=.9, py=.3), .2),
    (DARE - .05, dict(open=.6, brow=-.95, bh=0, ms=-.55, mw=.26, lean=-.04, rx=-190, ry=-30, rg=.1), .2), (DARE + 1.8, dict(open=.7, brow=-.6, ms=-.4, rx=60, ry=110, lean=0, rg=.55), .4),
    (YANK, dict(open=1.45, brow=.9, bh=1, ms=-.5, mo=.35, lx=-60, ly=-90, rx=60, ry=-90, lg=.1, rg=.1), .12), (WHOA2 + .2, dict(mo=0, open=1.25, ms=.2, brow=.5, bh=.7), .4),
    (TADA + .5, dict(open=.6, ms=-.2, brow=-.3, bh=.2, lx=-60, ly=110, rx=60, ry=110, lg=.55, rg=.55), .4), (SLIDE + .4, dict(open=1.45, brow=.9, bh=1, ms=-.4, mo=.3, lean=.05), .15),
    (CATCH, dict(lean=-.1, crouch=.12, mo=0, open=1.3), .12), (CATCH + .4, dict(lean=0, crouch=0, open=1.1, ms=.3), .3), (SPLAT, dict(py=.2, open=1.4, ms=-.4, mo=.25), .2),
    (SPLAT + .9, dict(open=.6, ms=-.2, mo=0, brow=-.5, bh=0, py=.3), .4), (MOMD - .1, dict(py=.5, open=.55, ms=-.15, brow=-.7, bh=0), .3), (WORK + .4, dict(open=.4, ms=-.3, brow=-.8), .3)])
def fin(P, who, t, W_, sw=1.0):
    ft, w, bob, sg, v = W_(t); p = dict(P); p['mo'] = max(p['mo'], talk(who, t) * .62); p['dy'] += (6 * bob - 3 * w) * (1 if who != 'KID' else .8); p['lean'] += .00012 * v * (1 - .3 * w); p['sq'] += .007 * math.sin(t * 2.3 + ord(who[0])) * (1 - w)
    if sw and p['ly'] > 45: p['lx'] += 46 * sg * sw; p['ly'] -= 10 * abs(sg) * sw
    if sw and p['ry'] > 45: p['rx'] -= 46 * sg * sw; p['ry'] -= 10 * abs(sg) * sw
    o = {'MOM': 0, 'KID': 1.3, 'DAD': 2.2}[who]; b = (t + o) % 2.9
    if b < .13 and .5 < p['open'] < 1.3: p['open'] *= abs(b / .065 - 1)
    return p, ft
def hop(t, a, b, h): return h * math.sin(math.pi * clamp((t - a) / (b - a))) if a < t < b else 0
def kid_p(t):
    p, ft = fin(KK(t), 'KID', t, WK, .7)
    if t < .8: p['dy'] -= 6 * abs(math.sin(t * 9))
    h = hop(t, WHOA1 - .1, WHOA1 + .3, 50) + hop(t, WHOA2 - .1, WHOA2 + .3, 56); p['dy'] -= h; p['fly'] -= h * .6; p['fry'] -= h * .6
    if ROLL < t < YANK - .1: q = math.sin(t * 2 * math.pi * 2.2); p['ly'] += 22 * q; p['ry'] -= 22 * q       # drumroll on his tummy
    return p, ft
def dad_p(t):
    p, ft = fin(DK(t), 'DAD', t, WD, 0); p['dy'] += 2 * math.sin(t * 1.9)
    if BREATH < t < YANK: p['sq'] += .02 * math.sin(math.pi * seg(t, BREATH, YANK - .1))
    return p, ft
def mom_p(t):
    p, ft = fin(MK(t), 'MOM', t, WM, 0 if t < MW0 else 1); return p, ft
def lag(ch, pf, xf, t):
    a = geom(ch, pf(t)[0], xf(t), 0)['head']; b = geom(ch, pf(t - .07)[0], xf(t - .07), 0)['head']; return (b[0] - a[0]) / 110, (b[1] - a[1]) / 110
def dhead(t): return geom(DAD, dad_p(t)[0], dad_x(t), 0)['head']
def khead(t): return geom(KID, kid_p(t)[0], kid_x(t), 0)['head']
def mhead(t): return geom(MOM, mom_p(t)[0], mom_x(t), 0)['head']
def chest(ch, p, x, out=50, down=60):
    g = geom(ch, p, x, 0); s = g['sp'][6]; sg = 1 if p['yaw'] >= 0 else -1; return s[0] + out * sg, s[1] + down
def pins(out, k, nat, tgt, w):
    if w > 0: out[k] = blend(nat, tgt, w)

# ============================================================ the coin, the napkin, the cloth, the turkey, the pie
def coin_state(t):
    """x, y(floor), flat"""
    if t < COIN0: return None
    p, _ = kid_p(COIN0); h = hands_world(KID, p, kid_x(COIN0), 0)[1]; x0 = h[0] + 40
    if t < COINR - .1: u = seg(t, COIN0, COINR - .1); return lerp(h[0], x0, u), lerp(h[1], 0, u * u), 0
    if t < COINR: return x0, -14 * math.sin(math.pi * (t - COINR + .1) / .1), 0
    if t < COINS: u = (t - COINR) / (COINS - COINR); u = 1 - (1 - u) ** 1.4; return lerp(x0, DADX - 50, u), 0, 0
    return DADX - 50, 0, seg(t, COINS, COINS + .3)
def nap_state(t):
    if t < WHIP: return GLASS - 4, TABY - 12, 0, 0
    if t < WHIP + .2: h = blend((GLASS - 50, TABY - 14), (DADX - 100, -500), seg(t, WHIP, WHIP + .16)); return h[0] - 10, h[1] + 6, -.6 * seg(t, WHIP, WHIP + .2), .5
    x, y, u = arc(t, WHIP + .2, WHIP + .9, (DADX - 110, -494), (110, 0), -40); return x + 18 * math.sin(t * 9) * (1 - u), y, lerp(-.6, 0, u) + .3 * math.sin(t * 8) * (1 - u), lerp(.5, 0, u)
def glass_rot(t): return .14 * math.sin((t - WHIP) * 26) * math.exp(-(t - WHIP) * 5) if t > WHIP else 0
def dad_hand(t, k):
    p, _ = dad_p(t); return hands_world(DAD, p, dad_x(t), 0)[0 if k == 'l' else 1]
CLOTH_EDGE = (TABLE[0] - 14, TABY + 70)
def yank_hands(t):
    """where Dad's hands are while he holds the cloth"""
    g = (CLOTH_EDGE[0] - 6, CLOTH_EDGE[1] - 20)
    if t < YANK: return g
    u = seg(t, YANK, YANK + .22); top = (DADX - 170, -600)
    return blend(g, top, u)
def dad_hold(t):
    p, _ = dad_p(t); nl, nr = hands_world(DAD, p, dad_x(t), 0); out = {}
    if NAP - .4 < t < WHIP + .4:
        w = win(t, NAP, WHIP + .2, .3); tg = (GLASS - 50, TABY - 14) if t < WHIP else blend((GLASS - 50, TABY - 14), (DADX - 100, -500), seg(t, WHIP, WHIP + .16)); pins(out, 'r', nr, tg, w)
    w = win(t, GRIP, LETGO, .35)
    if w > 0: h = yank_hands(t); pins(out, 'l', nl, (h[0] - 8, h[1] - 18), w); pins(out, 'r', nr, (h[0] + 8, h[1] + 18), w)
    if t > WORK - .2: d = dhead(t); pins(out, 'r', nr, (d[0] + 30, d[1] + 60), seg(t, WORK - .2, WORK + .2))
    return out
def ribbon(c, P, wd, cl, stripes=True):
    """a strip of cloth along the centre line P, width wd (list or number)"""
    n = len(P); wd = wd if isinstance(wd, list) else [wd] * n; L, R = [], []
    for i in range(n):
        a, b = P[max(0, i - 1)], P[min(n - 1, i + 1)]; dx, dy = b[0] - a[0], b[1] - a[1]; l = math.hypot(dx, dy) or 1; L.append((P[i][0] - dy / l * wd[i] / 2, P[i][1] + dx / l * wd[i] / 2)); R.append((P[i][0] + dy / l * wd[i] / 2, P[i][1] - dx / l * wd[i] / 2))
    inked(c, L + R[::-1], cl, 7, k=.4)
    if stripes:
        for q, scl in ((.32, 'paper'), (.22, 'yellow')):
            c.new_path(); [c.line_to(lerp(P[i][0], L[i][0], q * 2.2), lerp(P[i][1], L[i][1], q * 2.2)) for i in range(n)]; stroke(c, 8 if scl == 'paper' else 4, scl, .85)
def cloth_on_table(c, x0, x1, off=0.):
    """the cloth still lying on the table between x0..x1, pattern scrolled by off"""
    if x1 - x0 < 4: return
    P = [(x0 - 10, TABY - 18), (x1 + 10, TABY - 18), (x1 + 14, TABY + 120)] + [(x1 + 14 - (x1 - x0 + 28) * i / 16, TABY + 120 + 8 * math.sin(i * 1.3)) for i in range(17)]
    inked(c, P, CLOTH, 7, k=.3); c.save(); smooth(c, P, k=.3); c.clip()
    for k in range(-2, 26): xx = x0 - (off % 100) + 100 * k; star5_(c, xx, TABY + 40, 12, 'yellow', .85)
    rect(c, x0 - 20, TABY + 86, x1 - x0 + 40, 12, 'paper', .9); rect(c, x0 - 20, TABY + 104, x1 - x0 + 40, 5, 'yellow', .9); c.restore()
def cloth_live(c, t):
    a, b = TABLE; LEN = b - a + 140
    if t < YANK:
        cloth_on_table(c, a, b)
        if t > GRIP:                                                           # the bunched corner in Dad's fists
            h = yank_hands(t); w = seg(t, GRIP, GRIP + .3); ribbon(c, [(a + 30, TABY + 110), blend((a - 6, TABY + 130), h, w)], 90, CLOTH, False)
        return
    s = min(LEN, LEN * ((t - YANK) / .26) ** 1.25)
    if s < b - a: cloth_on_table(c, a, b - s, s)
    h = yank_hands(t); tail = []
    if t < LETGO:
        u = seg(t, YANK + .15, YANK + .5); n = 14; ln_ = min(s, 760)
        for i in range(n):
            l = ln_ * i / (n - 1); wv = 40 * math.sin(t * 16 - i * .9) * (i / n);
            p0 = (h[0] - l * .92, h[1] + l * .25 + wv)                         # streaming out behind his fists
            if s < LEN and i < 3: p0 = blend((a, TABY + 40), h, i / 3)
            tail.append(p0)
        if t < YANK + .26: tail = [(a + (b - a - s) * 0, TABY + 30), h] + tail[1:]
        ribbon(c, tail, [lerp(120, 170, i / max(1, len(tail) - 1)) for i in range(len(tail))], CLOTH)
    elif t < LETGO + .6:
        u = ease((t - LETGO) / .6); n = 14; P = []
        for i in range(n):
            q = (h[0] - 760 * i / (n - 1) * .92, h[1] + 760 * i / (n - 1) * .25 + 40 * math.sin(t * 10 - i * .9) * (1 - u)); e_ = (-300 + 30 * i, -20 - 40 * math.sin(i * .8) ** 2); P.append(blend(q, e_, u))
        ribbon(c, P, [lerp(lerp(120, 170, i / 13), 70, u) for i in range(n)], CLOTH)
    else: heap(c)
def heap(c):
    P = [(-320, 0), (-300, -40), (-240, -70), (-160, -60), (-90, -90), (0, -70), (60, -40), (90, 0)]; inked(c, P, CLOTH, 7, k=.5)
    for k in range(3): c.new_path(); c.move_to(-280 + 40 * k, -6); c.curve_to(-200 + 40 * k, -60 + 10 * k, -60 + 30 * k, -50, 40 - 20 * k, -10); stroke(c, 6, 'paper', .85)
    for k in range(5): star5_(c, -250 + 70 * k, -30 - 10 * (k % 2), 10, 'yellow', .85)
def item_hop(t, x):
    """everything jumps a hair as the cloth whips out from under it"""
    t0 = YANK + .26 * clamp((TABLE[1] - x) / (TABLE[1] - TABLE[0])) ** .8; return -10 * math.sin(math.pi * clamp((t - t0) / .12)) if t0 < t < t0 + .12 else 0
def turkey_state(t):
    if t < SLIDE: return TURK0, TABY - 4 + item_hop(t, TURK0), 0
    if t < HIT: u = (t - SLIDE) / (HIT - SLIDE); u = u ** 1.15; return lerp(TURK0, PIEX - 150, u), TABY - 4, .03 * math.sin(t * 30)
    if t < HIT + .18: u = (t - HIT) / .18; return lerp(PIEX - 150, TABLE[1] + 40, u), TABY - 4, 0
    if t < CATCH: x, y, u = arc(t, HIT + .18, CATCH, (TABLE[1] + 40, TABY - 4), mom_carry(CATCH), 60); return x, y, lerp(0, -.25, u)
    return mom_carry(t) + (-.06 * (t < CATCH + .3),)
def mom_carry(t):
    p, _ = mom_p(t); return chest(MOM, p, mom_x(t), 70, 80)
def mom_hold(t):
    p, _ = mom_p(t); nl, nr = hands_world(MOM, p, mom_x(t), 0); out = {}
    if t > CATCH - .2:
        tx, ty, _ = turkey_state(t); w = seg(t, CATCH - .2, CATCH); pins(out, 'l', nl, (tx - 110, ty - 14), w); pins(out, 'r', nr, (tx + 110, ty - 14), w)
    return out
def pie_state(t):
    """x, y, rotation"""
    if t < HIT: return PIEX, TABY - 4 + item_hop(t, PIEX), 0
    if t < SPLAT: d = dhead(SPLAT); x, y, u = arc(t, HIT, SPLAT, (PIEX, TABY - 4), (d[0] + 20, d[1] + 40), 620); return x, y, -math.pi * ease(u) - .4 * math.sin(math.pi * u)
    return None
def splat_on(c, t, p, x):
    """pumpkin + cream on Dad's face after the pie"""
    if t < SPLAT: return
    g = geom(DAD, p, x, 0); hx_, hy_ = g['head']; R = DAD['R']; fx = clamp(p['yaw'], -1, 1) * .4 * R; k = seg(t, SPLAT, SPLAT + .1)
    P_ = mix('orange', 'yellow', .3)
    for dx, dy, rx, ry, cl in ((0, -.98, .62, .26, CREAM), (-.55, -.62, .2, .16, CREAM), (.5, -.66, .18, .14, P_), (-.58, .42, .24, .2, P_), (.56, .4, .22, .18, CREAM),
                              (.1, .3, .16, .12, CREAM), (-.2, .98, .26, .14, CREAM), (.32, .95, .18, .12, P_)):
        ell(c, hx_ + dx * R + fx, hy_ + dy * R, rx * R * k, ry * R * k); fill(c, cl, .92)
    for j in range(7): r = random.Random(j); ell(c, hx_ + r.uniform(-90, 90), hy_ + R * 1.1 + r.uniform(0, 160), r.uniform(6, 13), r.uniform(5, 10)); fill(c, CREAM if j % 2 else mix('orange', 'yellow', .3), .85 * k)
def tin_state(t):
    if t < SPLAT or t > TINF + .5: return None
    d = dhead(t); R = DAD['R']
    if t < TINF: return d[0] + 6, d[1] + 8, .05 * math.sin((t - SPLAT) * 8)
    u = (t - TINF) / .5; return lerp(d[0] + 6, 300, u), lerp(d[1] + 8, -40, u * u), 2.4 * u

# ============================================================ camera
CAMX = [(0, -330), (1.0, -320), (COINS, 110), (3.6, 170), (5.0, 140), (7.6, 180), (GRIP, 200), (9.0, 1420), (CAMB, 1420), (REAL, 220), (13.4, 200), (13.9, 150), (15.5, 190), (BONK, 280),
        (HIT, 1300), (CATCH, 1380), (SPLAT, 300), (20.5, 260), (21.4, 280), (MOMD, 330), (T, 320)]
CAMZ = [(0, 1.12), (1.0, 1.12), (COINS, 1.1), (3.6, 1.16), (5.0, 1.14), (7.6, 1.16), (GRIP, 1.14), (9.0, 1.12), (CAMB, 1.14), (REAL, 1.16), (13.4, 1.2), (13.9, 1.12), (15.5, 1.14), (BONK, 1.16),
        (HIT, 1.1), (CATCH, 1.1), (SPLAT, 1.12), (20.5, 1.18), (21.4, 1.12), (MOMD, 1.1), (T, 1.12)]
HITS = ((YANK, .25), (BONK, .3), (SPLAT, .35))
ZOOM = .84
def camera(t):
    z = spline(t, CAMZ) * ZOOM; q = sum(a * math.exp(-(t - t0) * 7) for t0, a in HITS if t >= t0); z *= 1 + .014 * q; y = -560 / z
    cx = clamp(spline(t, CAMX) + 5 * math.sin(t * .7), X0 + 545 / z, X1 - 545 / z)
    return Cam(cx, y, z, 3 * q * math.sin(t * 53), 3 * q * math.sin(t * 44 + 1))

# ============================================================ live parts of the set
def window_snow(c, t):
    for (x, y, ww, wh), n0 in ((WIN, 24), (LWIN, 14)):
        c.save(); c.rectangle(x, y, ww, wh); c.clip()
        for k in range(n0): r = random.Random(k + n0); px = x + (r.uniform(0, ww) + 25 * math.sin(t * .8 + k)) % ww; py = y + (r.uniform(0, wh) + t * (40 + 30 * r.random())) % wh; ell(c, px, py, 5, 5); fill(c, (1, 1, 1), .95)
        c.restore()
def back_row(c, t):
    for x in (520, 1200): candle(c, x, TABY - 14 + item_hop(t, x), t, .85)
    gravy(c, 860, TABY - 14 + item_hop(t, 860), .9); peas(c, 1030, TABY - 14 + item_hop(t, 1030), .9)
    glass(c, 1110, TABY - 14 + item_hop(t, 1110), 0); glass(c, 700, TABY - 14 + item_hop(t, 700), 0)

# ============================================================ effects
def fx(c, t):
    def rays(t0, x, y, r0, r1, n=9, cl='yellow', d=.32, a0=-2.9, a1=-.24):
        u = (t - t0) / d
        if 0 < u < 1:
            for k in range(n): a = lerp(a0, a1, k / (n - 1)); p0 = lerp(r0, r1, ease(u)); p1 = lerp(r0, r1, ease(min(1, u * 1.7))) + 10; [ln(c, [(x + p0 * math.cos(a), y + p0 * math.sin(a)), (x + p1 * math.cos(a), y + p1 * math.sin(a))], w * (1 - u * .6), q) for w, q in ((15, 'ink'), (8, cl))]
    def dust(t0, x, y, n=8, s=1, d=.55, cl='paper'):
        u = (t - t0) / d
        if 0 < u < 1:
            for k in range(n): r = random.Random(k + int(t0 * 10)); a = -math.pi * r.random(); q = 110 * s * (1 - (1 - u) ** 2) * r.uniform(.5, 1.2); R = 26 * s * r.uniform(.5, 1) * (1 - u); ell(c, x + q * 1.6 * math.cos(a), y + q * .5 * math.sin(a), R + 3, R + 3); fill(c, 'ink', .6 * (1 - u)); ell(c, x + q * 1.6 * math.cos(a), y + q * .5 * math.sin(a), R, R); fill(c, cl, .9)
    k = khead(t); d = dhead(t); m = mhead(t)
    rays(WHOA1 - .1, k[0], k[1] - 30, 90, 150, 7); rays(WHOA2 - .1, k[0], k[1] - 30, 100, 170, 9); rays(TADA, d[0], d[1] - 30, 110, 180, 9); rays(SLIDE + .4, m[0], m[1] - 20, 90, 150, 7)
    rays(HIT + .3, d[0], d[1] - 20, 100, 160, 7, 'paper')
    if BONK < t < BONK + .7:                                                   # stars round Dad's head
        u = (t - BONK) / .7
        for j in range(3): a = t * 7 + j * 2.1; star5_(c, d[0] + 100 * math.cos(a), d[1] - 80 + 26 * math.sin(a), 20 * (1 - u * .5), 'yellow', 1 - u)
    if YANK < t < YANK + .45:                                                  # speed lines along the table
        u = (t - YANK) / .45
        for j in range(4): y_ = TABY + 10 + 30 * j; ln(c, [(TABLE[0] + 200 + 200 * j - 600 * u, y_), (TABLE[0] + 500 + 200 * j - 600 * u, y_)], 7, 'ink', .5 * (1 - u))
    if SLIDE < t < HIT + .1:
        x, y, a = turkey_state(t)
        for j in range(3): ln(c, [(x - 150 - 20 * j, y - 30 - 26 * j), (x - 260 - 40 * j, y - 30 - 26 * j)], 6, 'ink', .5)
    if HIT < t < SPLAT:
        x, y, a = pie_state(t)
        for j in range(3): ln(c, [(x + 90 + 15 * j, y - 40 + 26 * j), (x + 180 + 30 * j, y - 40 + 26 * j)], 6, 'ink', .45)
    dust(BONK, 400, TABY - 30, 6, .5); dust(SPLAT, d[0], d[1], 10, .8, .6, CREAM); dust(TINF + .45, 300, -10, 5, .45); dust(LETGO + .55, -120, -10, 7, .6)
    dust(COINS, DADX - 50, -6, 4, .25)

# ============================================================ frame
BG = None
def render_t(t):
    global BG
    if BG is None: BG = world()
    cam = camera(t); z = cam.z; x0, y0 = cam.cx - (W / 2 + cam.sx) / z, cam.cy - (H / 2 + cam.sy) / z; k = SC / z; M_ = np.float32([[k, 0, (x0 - X0) * SC], [0, k, (y0 - TOP + 60) * SC]]); out = cv2.warpAffine(BG, M_, (W, H), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE).astype(np.float32); vis = lambda a, b: b > cam.cx - 620 / z and a < cam.cx + 620 / z
    def lay(fn, a, b, c_, d, **kw):
        if vis(a, c_): L = Layer(cam, a, b, c_, d); fn(L.c); L.paint(out, **kw)
    prop = dict(rim=.24, shade=.2, lit=1.0)
    for j in range(10): on = .5 + .5 * math.sin(t * 2.4 + j * 2.1); glow(out, cam, TREE + (j % 5 - 2) * 85 * (1 - j / 14), -140 - 68 * j, 34, ('yellow', 'orange', 'paper')[j % 3], .1 + .25 * on)
    glow(out, cam, TREE, -790, 150, 'yellow', .22 + .05 * math.sin(t * 4)); glow(out, cam, LAMP, -1040, 260, 'yellow', .2)
    for x in (520, 1200): glow(out, cam, x, TABY - 14 - 175, 60, 'orange', .22 + .05 * math.sin(t * 13 + x))
    lay(lambda c: window_snow(c, t), LWIN[0], WIN[1], WIN[0] + WIN[2], LWIN[1] + LWIN[3], rim=0, shade=0, lit=1)
    # ---- the table: back row, cloth, front row
    lay(lambda c: back_row(c, t), TABLE[0], -560, TABLE[1], TABY + 10, **prop)
    if t < LETGO + .6: lay(lambda c: cloth_live(c, t), -1000 if t > YANK else TABLE[0] - 120, -1000, TABLE[1] + 40, TABY + 200, **prop)
    def front(c):
        if t < WHIP: napkin(c, *nap_state(t))
        glass(c, GLASS, TABY - 12 + item_hop(t, GLASS) - (0 if t < YANK else 0), glass_rot(t))
        if t < SLIDE: turkey(c, *turkey_state(t))
        ps = pie_state(t)
        if ps and t < HIT: pie(c, ps[0], ps[1], ps[2])
    lay(front, TABLE[0], -560, TABLE[1] + 40, TABY + 10, **prop)
    if t > LETGO + .6: lay(lambda c: heap(c), -360, -160, 120, 20, **prop)
    # the napkin in flight / on the floor, the coin
    if t >= WHIP: ns = nap_state(t); lay(lambda c: napkin(c, *ns), ns[0] - 120, ns[1] - 120, ns[0] + 120, ns[1] + 60, **prop)
    cs = coin_state(t)
    if cs: lay(lambda c: coin(c, cs[0], cs[1], cs[2]), cs[0] - 40, cs[1] - 60, cs[0] + 40, cs[1] + 20, **prop)
    # ---- the kid
    kp, kf = kid_p(t); kx = kid_x(t)
    def kid_layer(c):
        def mid(c_):
            h = hands_world(KID, kp, kx, 0)[1]; wand(c_, h[0] + 6, h[1] + 4, .5 + .3 * math.sin(t * 2 * math.pi * 2.2) * (ROLL < t < YANK - .1))
        draw_char(c, KID, kp, kx, 0, kf, lag(KID, kid_p, kid_x, t), hat=top_hat, mid=mid)
    soft_shadow(out, cam, kx + 10, 6, 80, 18, .35); lay(kid_layer, kx - 400, -800, kx + 420, 140, **prop)
    # ---- Dad
    dp_, df = dad_p(t); dh = dad_hold(t)
    def dad_layer(c):
        def mid(c_):
            splat_on(c_, t, dp_, dad_x(t)); ts_ = tin_state(t)
            if ts_ and t < TINF: tin_face(c_, ts_[0], ts_[1], ts_[2], DAD['R'])
        draw_char(c, DAD, dp_, dad_x(t), 0, df, lag(DAD, dad_p, dad_x, t), hold=dh or None, mid=mid)
    soft_shadow(out, cam, DADX, 6, 110, 22, .3); lay(dad_layer, DADX - 460, -950, DADX + 520, 140, **prop)
    ts_ = tin_state(t)
    if ts_ and t >= TINF: lay(lambda c: tin_face(c, ts_[0], ts_[1], ts_[2], DAD['R'] * .8), ts_[0] - 150, ts_[1] - 150, ts_[0] + 150, ts_[1] + 150, **prop)
    if t > TINF + .5: lay(lambda c: tin_floor(c, 300, 0), 180, -80, 420, 20, **prop)
    # ---- Mom
    mp, mf = mom_p(t); mh = mom_hold(t); mx = mom_x(t)
    def mom_layer(c):
        def mid(c_):
            if t >= CATCH: turkey(c_, *turkey_state(t))
        draw_char(c, MOM, mp, mx, 0, mf, lag(MOM, mom_p, mom_x, t), hold=mh or None, mid=mid)
    soft_shadow(out, cam, mx, 6, 100, 20, .3); lay(mom_layer, mx - 420, -950, mx + 420, 140, **prop)
    # ---- flying: the turkey (sliding / to Mom) and the pie
    if SLIDE <= t < CATCH: ts2 = turkey_state(t); lay(lambda c: turkey(c, *ts2), ts2[0] - 180, ts2[1] - 200, ts2[0] + 180, ts2[1] + 60, **prop)
    ps = pie_state(t)
    if ps and t >= HIT: lay(lambda c: pie(c, ps[0], ps[1], ps[2]), ps[0] - 160, ps[1] - 190, ps[0] + 160, ps[1] + 130, **prop)
    L = Layer(cam, cam.cx - 700, cam.cy - 1100, cam.cx + 700, cam.cy + 1100); fx(L.c, t); L.paint(out, rim=0, shade=0)
    return np.clip(out, 0, 255)

# ============================================================ comic words
def comic_words(c, t):
    cam = camera(t); hf = dict(KID=(khead, KID), MOM=(mhead, MOM), DAD=(dhead, DAD))
    for a, b, s in TAGS:
        if a <= t < b: tag(c, s, (t - a) * SLOW, (b - a) * SLOW)
    for a, b, s, who, rot, size in SFXW:
        if a <= t < b:
            if who == 'nap': x, y = cam.px(GLASS - 60, -620)
            elif who == 'kid': x, y = cam.px(kid_x(t), 80)
            elif who == 'yank': x, y = cam.px(DADX - 80, -880)
            elif who == 'bonk': x, y = cam.px(560, -620)
            else: d = dhead(min(t, SPLAT + .2)); x, y = cam.px(d[0] + 260, d[1] - 200)
            sfx_word(c, x, y, s, (t - a) * SLOW, (b - a) * SLOW, rot, size)
    for who, a, b, s, shout in BUBBLES2:
        if a <= t < b: f, ch = hf[who]; h = f(t); x, y = cam.px(h[0], h[1] - ch['R'] * (1.25 if who != 'KID' else 1.9)); bubble(c, x, y, s, (t - a) * SLOW, (b - a) * SLOW, shout)
VIG = None; GR = None
def blur_amt(t): return 5 if (WHIP < t < WHIP + .3 or YANK < t < YANK + .45 or SLIDE < t < CATCH or HIT < t < SPLAT + .1) else 1
def render(f, subs=True):
    global VIG, GR
    t = f / FPS / SLOWF; n = blur_amt(t); A = render_t(t) if n == 1 else sum(render_t(max(0, t + (i / (n - 1) - .5) * .5 / FPS / SLOWF)) for i in range(n)) / n
    if VIG is None: X, Y = np.meshgrid(np.linspace(-1, 1, W), np.linspace(-1, 1, H)); VIG = (1 - .15 * np.clip(np.hypot(X * .85, Y * .95) - .5, 0, 1) ** 1.3)[..., None].astype(np.float32); GR = np.random.default_rng(5).normal(0, 2.4, (H + 60, W + 60, 1)).astype(np.float32)
    b = cv2.resize(A, (W // 4, H // 4), interpolation=cv2.INTER_AREA); b = cv2.GaussianBlur(np.clip(b - 170, 0, 85).astype(np.float32), (0, 0), 9); A = A + cv2.resize(b, (W, H)) * .35
    x = A / 255; x = np.clip(x, 0, 1) ** .8; x = x * .9 + .08; mu_ = x.mean(2, keepdims=True); x = mu_ + (x - mu_) * 1.18; x = x * (1 + .06 * (x - .4))
    x[..., 0] *= .98; x[..., 2] = x[..., 2] * 1.02 + .004; r = random.Random(f // 2); q, p = r.randrange(60), r.randrange(60); A = np.clip(x * 255 * VIG + GR[q:q + H, p:p + W], 0, 255).astype(np.uint8)
    out = np.dstack([A, np.full((H, W, 1), 255, np.uint8)]).copy(); s = cairo.ImageSurface.create_for_data(out, cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
    if subs: comic_words(c, t)
    s.flush(); return out
if __name__ == '__main__':
    m = sys.argv[1]
    if m == 'test': [cv2.imwrite(f'out/c{float(f):05.2f}.png', render(int(round(float(f) * FPS * SLOWF)))[..., :3]) for f in sys.argv[2:]]
    elif m == 'chunk':
        p = subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgra -s 1080x1920 -r {FPS} -i - -c:v libx264 -preset veryfast -crf 17 -pix_fmt yuv420p {sys.argv[2]}'.split(), stdin=subprocess.PIPE); [p.stdin.write(render(f).tobytes()) for f in range(int(sys.argv[3]), int(sys.argv[4]))]; p.stdin.close(); p.wait()
    else:
        world(); n = 8; st = -(-N // n); jobs = [(i, i * st, min(N, (i + 1) * st)) for i in range(n)]; run = []; env = dict(os.environ, CHUNK='1', OMP_NUM_THREADS='1')
        for i, a, b in jobs:
            while sum(q.poll() is None for q in run) >= (os.cpu_count() or 2): __import__('time').sleep(.5)
            run.append(subprocess.Popen([sys.executable, __file__, 'chunk', f'out/_c{i}.mp4', str(a), str(b)], env=env))
        assert all(q.wait() == 0 for q in run); open('out/_c.txt', 'w').writelines(f"file '_c{i}.mp4'\n" for i in range(n)); subprocess.run('ffmpeg -v error -y -f concat -safe 0 -i out/_c.txt -c copy out/_silent_cloth.mp4'.split(), check=True)
