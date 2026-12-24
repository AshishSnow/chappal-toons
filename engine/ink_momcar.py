"""INK 3: "NOT in my kitchen!!" (mom_car). Christmas morning, 10 AM. The kid's new remote-control car zooms out of the living room
and zig-zags round Mom's feet at the stove: "NOT in my kitchen!!" It sneaks back in - zig-zag - POOF! the flour bowl flies (it lands
upside down on the floor) and Mom is white with flour: "THAT'S IT." She marches over and takes the remote: "MINE."
Quiet beat: on the way back she presses ONE button... a tiny smile. "Just... parking it." Then she drives it round the WHOLE house
(Dad lifts his feet, the kid: "That's MY car!"), "WHEEEE!!" - back into the kitchen, up the upside-down bowl like a ramp, airborne,
CRUNCH into her own gingerbread house on the table. Silence. The kid, deadpan: "Not in YOUR kitchen." Mom hands the remote back.
The car drives out with the gingerbread man riding on the roof. Dad, from his armchair: "My turn next!"
One take. Living room: tree (-650) | snowy window (-470..-170) | Dad's armchair (170) | kid (470) | arch (850) |
kitchen: Mom at the stove (1330 / stove 1400..1620) | table + gingerbread house (1660..1990 / 1840) | fridge (2130).
Floor y = 0, wall seam y = -80. Rig + light: ink3.py. Comic words: ink_stayup.py."""
import sys, subprocess, os
from ink3 import *
from ink_stayup import bubble, sfx_word, tag
from ink_forgot import box, rect, ln, vgrad, star5_
FPS = 30; T = 25.8; SLOWF = 1.3; N = int(T * SLOWF * FPS); SEAM = -80; TOP = -1700; X0, X1 = -950, 2350; SC = 1.25
ARCH = 850; STOVE = (1400, 1620); TABLE = (1660, 1990); TABY = -310; HX = 1840; BOWLX = 1460; CHAIR = 170; TREE = -650; WIN = (-470, -1260, 300, 760); KWIN = (1700, -1180, 280, 330); FRIDGE = (2120, 2340)
ZIG1, NOT, CREEP, ZIG2, POOF, THAT, MW0, GRAB, MINE, MW1, PRESS, PARK, LOOP0, MYCAR, WHEE, JUMP, CRUNCH, KW0, YOUR, GIVE, DRIVE2, MYTURN = \
    1.3, 2.05, 4.0, 5.0, 6.0, 6.75, 8.2, 9.7, 9.8, 11.0, 12.5, 13.2, 14.85, 15.4, 17.0, 17.95, 18.2, 19.0, 20.4, 22.0, 22.7, 24.0
BUBBLES = [('KID', -.3, 1.7, 'VROOOM!!', 1), ('MOM', NOT, NOT + 1.5, 'NOT in my kitchen!!', 1), ('MOM', THAT, THAT + 1.5, "THAT'S IT.", 0), ('MOM', MINE, MINE + 1.5, 'MINE.', 0),
           ('MOM', PARK, PARK + 1.5, 'Just... parking it.', 0), ('KID', MYCAR, MYCAR + 1.5, "That's MY car!", 1), ('MOM', WHEE, WHEE + 1.5, 'WHEEEE!!', 1),
           ('KID', YOUR, YOUR + 1.5, 'Not in YOUR kitchen.', 0), ('DAD', MYTURN, T + 2, 'My turn next!', 0)]
SFXW = [(POOF, POOF + .9, 'POOF!', 'mom', -.1, 100), (PRESS, PRESS + .8, 'zip!', 'car', .1, 70), (LOOP0 + .1, LOOP0 + .9, 'ZOOOM!', 'car', -.08, 90), (CRUNCH, CRUNCH + 1.1, 'CRUNCH!!', 'house', .08, 104)]
TAGS = [(-.3, 2.6, 'DEC 25, 10 AM')]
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
GB = mix(mix('orange', 'brick', .4), 'paper', .12)

# ============================================================ props
def rc_car(c, x, y, a=0., face=1, roll=0., man=False, t=0.):
    """the red remote-control car, wheels on (x, y)"""
    c.save(); c.translate(x, y); c.rotate(a); c.scale(face, 1)
    ln(c, [(-46, -96), (-70, -178)], 6); ell(c, -71, -182, 9, 9); fill(c, 'ink'); ell(c, -71, -182, 5, 5); fill(c, 'yellow')
    inked(c, [(-86, -24), (86, -24), (90, -58), (46, -68), (24, -104), (-42, -104), (-62, -68), (-90, -58)], 'orange', 7, hard=True)
    poly(c, [(-18, -66), (18, -66), (14, -96), (-30, -96)]); fill(c, mix('teal', 'paper', .45)); poly(c, [(24, -66), (40, -66), (22, -96), (18, -96)]); fill(c, mix('teal', 'paper', .45))
    ln(c, [(-84, -44), (86, -44)], 9, 'yellow'); star5_(c, -50, -44, 16, 'paper')
    ell(c, 82, -50, 9, 7); fill(c, 'ink'); ell(c, 82, -50, 6, 4.5); fill(c, 'yellow')
    for e in (-1, 1):
        ell(c, e * 52, -22, 27, 27); fill(c, 'ink'); ell(c, e * 52, -22, 12, 12); fill(c, 'yellow')
        for k in range(3): q = roll + k * 2.09; ln(c, [(e * 52, -22), (e * 52 + 18 * math.cos(q), -22 + 18 * math.sin(q))], 4, 'ink')
    if man: gman(c, -10, -104, .08 * math.sin(t * 6), .85, 1 if t > 24.6 else 0, t)
    c.restore()
def gman(c, x, y, a=0., s=1.0, wave=0, t=0.):
    """the gingerbread man, feet at (x, y)"""
    c.save(); c.translate(x, y); c.rotate(a); c.scale(s, s); aw = -1.0 - .5 * math.sin(t * 9) if wave else -.35
    P = [(-8, 0), (-30, 0), (-22, -38), (-30, -62), (-44, -50), (-50, -64), (-30, -80), (-16, -84), (-22, -98), (-14, -118), (0, -124), (14, -118), (22, -98), (16, -84),
         (30, -80), (30 + 22 * math.cos(aw), -80 + 22 * math.sin(aw)), (34 + 30 * math.cos(aw), -78 + 30 * math.sin(aw)), (34, -62), (22, -38), (30, 0), (8, 0), (0, -26)]
    inked(c, P, GB, 5, k=.4)
    c.new_path(); c.move_to(-9, -104); c.curve_to(-4, -98, 4, -98, 9, -104); stroke(c, 3.5, 'paper')
    for e in (-1, 1): ell(c, e * 6, -112, 2.8, 3.2); fill(c, 'ink')
    for k in range(3): ell(c, 0, -74 + 14 * k, 3.4, 3.4); fill(c, ('orange', 'yellow', 'teal')[k])
    c.restore()
def bowl(c, x, y, a=0., flour=True):
    """the teal mixing bowl, (x, y) = middle of the rim"""
    c.save(); c.translate(x, y); c.rotate(a)
    if flour: smooth(c, [(-58, 0), (-30, -26), (0, -34), (28, -24), (58, 0)], k=.5); fill(c, (1, .99, .96))
    inked(c, [(-66, -4), (66, -4), (52, 40), (24, 58), (-24, 58), (-52, 40)], 'teal', 6, k=.45); ln(c, [(-62, 8), (62, 8)], 5, 'paper', .7)
    c.restore()
def remote(c, x, y, a=0.):
    c.save(); c.translate(x, y); c.rotate(a); ln(c, [(14, -16), (26, -58)], 4); ell(c, 27, -61, 5, 5); fill(c, 'orange')
    inked(c, [(-28, -16), (28, -16), (30, 18), (-30, 18)], 'navy', 5, hard=True); ell(c, -12, 0, 8, 8); fill(c, 'yellow'); ell(c, 12, 0, 6, 6); fill(c, 'orange'); c.restore()
def mug(c, x, y):
    box(c, x - 18, y - 22, 36, 44, 'paper', 5); ln(c, [(x + 18, y - 10), (x + 30, y - 6), (x + 30, y + 8), (x + 18, y + 10)], 5); rect(c, x - 13, y - 17, 26, 6, mix('brick', 'ink', .4))
HOUSE = [  # kind, local polygon, start centre (rel. HX, TABY), start rot, end centre (world), end rot, end y-squash, t0 offset, flight, height
    ('wall', [(-92, -72), (92, -72), (92, 72), (-92, 72)], (0, -72), 0, (HX + 28, TABY - 14), .06, .2, 0, .3, 30),
    ('roofL', [(-80, -16), (80, -16), (80, 16), (-80, 16)], (-48, -190), -.68, (2090, -14), 3.3, 1, .02, .75, 260),
    ('roofR', [(-80, -16), (80, -16), (80, 16), (-80, 16)], (48, -190), .68, (HX + 80, TABY - 18), -.12, 1, .04, .55, 200),
    ('chim', [(-14, -24), (14, -24), (14, 24), (-14, 24)], (46, -236), 0, (1290, -24), 2.0, 1, .03, .9, 330)]
DROPS = [(-70, -150, 'orange', 1600, -10), (-30, -150, 'yellow', HX - 60, TABY - 10), (10, -150, 'teal', 2150, -10), (50, -150, 'orange', HX + 140, TABY - 10), (80, -150, 'yellow', 1980, -10), (-90, -40, 'teal', 1720, -10)]
def house_piece(c, kind, P, x, y, a, sy):
    c.save(); c.translate(x, y); c.rotate(a); c.scale(1, sy); inked(c, P, GB, 6, hard=True)
    if kind == 'wall':
        box(c, -24, 12, 48, 60, mix('brick', 'ink', .3), 4); ell(c, 14, 44, 4, 4); fill(c, 'yellow')
        for e in (-1, 1): box(c, e * 56 - 18, -40, 36, 36, 'yellow', 4); ln(c, [(e * 56, -40), (e * 56, -4)], 3); ln(c, [(e * 56 - 18, -22), (e * 56 + 18, -22)], 3)
        c.new_path(); [c.line_to(-92 + 184 * i / 12, -72 + 10 * (i % 2)) for i in range(13)]; stroke(c, 7, 'paper')
    elif kind in ('roofL', 'roofR'):
        c.new_path(); [c.line_to(-80 + 160 * i / 10, -16 + 12 * (i % 2)) for i in range(11)]; stroke(c, 7, 'paper')
        for k in range(3): ell(c, -50 + 50 * k, 4, 5, 5); fill(c, ('yellow', 'orange', 'teal')[k])
    else: c.new_path(); c.move_to(-14, -24); c.line_to(14, -24); stroke(c, 8, 'paper')
    c.restore()
def gumdrop(c, x, y, cl): c.new_path(); c.move_to(x - 14, y); c.curve_to(x - 14, y - 26, x + 14, y - 26, x + 14, y); c.close_path(); fill(c, 'ink'); c.new_path(); c.move_to(x - 10, y - 3); c.curve_to(x - 10, y - 21, x + 10, y - 21, x + 10, y - 3); c.close_path(); fill(c, cl)
def house_live(c, t):
    for kind, P, (sx, sy0), a0, (ex, ey), a1, q, dt, d, hgt in HOUSE:
        if t < CRUNCH + dt: house_piece(c, kind, P, HX + sx, TABY + sy0, a0, 1)
        else:
            x, y, u = arc(t, CRUNCH + dt, CRUNCH + dt + d, (HX + sx, TABY + sy0), (ex, ey), hgt); house_piece(c, kind, P, x, y, lerp(a0, a1, ease(u)), lerp(1, q, ease(u)))
    for k, (dx, dy, cl, ex, ey) in enumerate(DROPS):
        x, y, u = arc(t, CRUNCH + .03 * k, CRUNCH + .03 * k + .55 + .06 * k, (HX + dx, TABY + dy), (ex, ey), 160 + 30 * k) if t > CRUNCH else (HX + dx, TABY + dy, 0); gumdrop(c, x, y, cl)

# ============================================================ the painted world (static)
def tree_body(c, x):
    for m in range(4):
        b = -40 - 165 * m; q = 250 - 52 * m; P = [(x - q, b), (x - q * .6, b - 80), (x - q * .22, b - 240), (x, b - 290), (x + q * .22, b - 240), (x + q * .6, b - 80), (x + q, b)]; inked(c, P, mix('teal', 'ink', .22 + .07 * m), 8, k=.5)
        c.new_path(); c.move_to(x - q * .85, b - 30); c.curve_to(x - q * .3, b - 90, x + q * .3, b - 20, x + q * .85, b - 100); stroke(c, 9); c.new_path(); c.move_to(x - q * .85, b - 30); c.curve_to(x - q * .3, b - 90, x + q * .3, b - 20, x + q * .85, b - 100); stroke(c, 4, 'yellow')
    for k, (u, y) in enumerate(((-150, -120), (120, -170), (-60, -330), (110, -400), (-100, -540), (50, -580), (-20, -740), (80, -300), (-160, -260))):
        ell(c, x + u, y, 20, 20); fill(c, 'ink'); ell(c, x + u, y, 15, 15); fill(c, ('brick', 'paper', 'orange')[k % 3])
    c.save(); c.translate(x, -790); star5_(c, 0, 0, 60, 'ink'); star5_(c, 0, 0, 48, 'yellow'); c.restore()
    box(c, x - 46, -50, 92, 50, 'brick', 6)
    for gx, w_, h_, cl in ((-190, 120, 90, 'orange'), (-60, 90, 120, 'teal'), (90, 140, 80, 'yellow'), (200, 80, 70, 'brick')):
        box(c, x + gx - w_ / 2, -h_, w_, h_, cl, 6); ln(c, [(x + gx, -h_), (x + gx, 0)], 10, 'paper'); ln(c, [(x + gx - 14, -h_ - 14), (x + gx, -h_), (x + gx + 14, -h_ - 14)], 6, 'paper')
def paint_world():
    w, h = int((X1 - X0) * SC), int((620 - TOP + 60) * SC); s = cairo.ImageSurface(cairo.FORMAT_RGB24, w, h); c = cairo.Context(s); c.scale(SC, SC); c.translate(-X0, -(TOP - 60))
    # ---- living room wall: warm cream with soft peach stripes, teal picture rail, garland
    vgrad(c, X0, TOP - 60, ARCH - X0, SEAM - TOP + 60, mix(mix('paper', (1, 1, 1), .35), 'orange', .05), mix('paper', (1, 1, 1), .2))
    for i in range(int((ARCH - X0) / 90) + 1): rect(c, X0 + 90 * i, TOP - 60, 34, -400 - TOP + 60, mix('orange', 'paper', .82), .6)
    rect(c, X0, -400, ARCH - X0, 320, mix('teal', 'paper', .55)); ln(c, [(X0, -400), (ARCH, -400)], 12); ln(c, [(X0, -404), (ARCH, -404)], 6, 'yellow')
    for x in range(X0 + 30, ARCH, 160): box(c, x, -370, 130, 250, mix('teal', 'paper', .45), 4)
    box(c, X0, -1430, ARCH - X0, 24, 'teal', 6)
    c.new_path(); [c.line_to(X0 + 20 * i, -1395 + 50 * math.sin(i * math.pi / 12) ** 2) for i in range(int((ARCH - X0) / 20) + 1)]; stroke(c, 16, mix('teal', 'ink', .3))
    for i in range(0, int((ARCH - X0) / 20) + 1, 6): x = X0 + 20 * i; ell(c, x, -1395 + 50 * math.sin(i * math.pi / 12) ** 2 + 16, 10, 12); fill(c, 'ink'); ell(c, x, -1395 + 50 * math.sin(i * math.pi / 12) ** 2 + 16, 7, 9); fill(c, ('yellow', 'orange', 'paper')[i // 6 % 3])
    # big snowy window
    x, y, ww, wh = WIN; box(c, x - 30, y - 30, ww + 60, wh + 60, 'paper', 8); vgrad(c, x, y, ww, wh, mix(mix('teal', 'paper', .5), (1, 1, 1), .3), mix((1, 1, 1), 'yellow', .1))
    c.save(); c.rectangle(x, y, ww, wh); c.clip()
    for k, (hx_, hy_) in enumerate(((x - 30, y + wh - 200), (x + 210, y + wh - 150))): smooth(c, [(hx_ - 220, y + wh + 20), (hx_ - 60, hy_), (hx_ + 120, hy_ + 20), (hx_ + 280, y + wh + 20)], k=.6); fill(c, mix((.97, .98, 1), 'teal', .1 * k))
    for px_, q in ((x + 70, 140), (x + 220, 100)): [(poly(c, [(px_ - q * (.42 - .1 * m), y + wh - 110 - q * .55 * m), (px_, y + wh - 110 - q * (.55 * m + .85)), (px_ + q * (.42 - .1 * m), y + wh - 110 - q * .55 * m)]), fill(c, mix('teal', 'ink', .25))) for m in range(3)]
    c.restore(); ln(c, [(x + ww / 2, y), (x + ww / 2, y + wh)], 12); ln(c, [(x + ww / 2, y), (x + ww / 2, y + wh)], 6, 'paper'); ln(c, [(x, y + wh * .45), (x + ww, y + wh * .45)], 12); ln(c, [(x, y + wh * .45), (x + ww, y + wh * .45)], 6, 'paper')
    box(c, x - 50, y + wh + 16, ww + 100, 28, 'paper', 7)
    for e, x_ in ((-1, x - 30), (1, x + ww + 30)): inked(c, [(x_ - 45 * (e < 0) - 10, y - 50), (x_ + 45 * (e > 0) + 10, y - 50), (x_ + e * 18 + 26 * (e > 0), y + wh + 40), (x_ - 64 * (e < 0) + e * 10, y + wh + 50)], 'orange', 6, k=.25)
    box(c, x - 60, y - 60, ww + 120, 24, 'teal', 6)
    # framed pictures + a shelf with a radio + plant above the armchair / kid
    for k, (px, py, pw, ph, cl) in enumerate(((160, -1020, 160, 120, 'teal'), (420, -1080, 120, 170, 'orange'), (620, -980, 110, 110, 'yellow'))):
        box(c, px - pw / 2 - 14, py - ph / 2 - 14, pw + 28, ph + 28, 'paper', 6); rect(c, px - pw / 2, py - ph / 2, pw, ph, mix(cl, 'paper', .3))
        if k == 0: smooth(c, [(px - 70, py + 55), (px - 20, py - 30), (px + 30, py + 5), (px + 70, py + 55)], k=.5); fill(c, 'paper')
        elif k == 1: [ell(c, px - 30 + 30 * i, py + 30, 18, 18 + 10 * i) or fill(c, 'ink', .8) for i in range(3)]
        else: star5_(c, px, py, 36, 'brick')
    box(c, 300, -760, 420, 22, mix('brick', 'orange', .3), 6); box(c, 360, -850, 110, 90, 'teal', 6); ell(c, 390, -805, 22, 22); fill(c, 'ink'); ell(c, 390, -805, 15, 15); fill(c, 'yellow')
    box(c, 560, -830, 70, 70, 'brick', 6); [smooth(c, [(595, -830), (560 + 30 * k, -930), (600 + 20 * k, -900)], k=.5) or fill(c, mix('teal', 'ink', .2)) for k in range(3)]
    # side table + lamp next to the armchair
    box(c, -60, -260, 120, 20, mix('brick', 'ink', .1), 6); ln(c, [(-40, -240), (-46, 0)], 10); ln(c, [(40, -240), (46, 0)], 10)
    ln(c, [(0, -260), (0, -430)], 9); inked(c, [(-70, -430), (70, -430), (45, -540), (-45, -540)], 'yellow', 7, hard=True)
    # the tree
    tree_body(c, TREE)
    # ---- the arch
    box(c, ARCH - 30, TOP - 60, 60, SEAM - TOP + 60, mix('orange', 'paper', .45), 7)
    # ---- kitchen: soft mint wall, white tile backsplash, upper cabinets, stove + oven, window, table, fridge
    vgrad(c, ARCH + 30, TOP - 60, X1 - ARCH - 30, SEAM - TOP + 60, mix(mix('teal', 'paper', .72), (1, 1, 1), .25), mix(mix('teal', 'paper', .66), 'yellow', .05))
    for j in range(7):
        for i in range(22): box(c, ARCH + 60 + 64 * i + 32 * (j % 2), -760 + 56 * j, 64, 56, mix('paper', (1, 1, 1), .5 if (i + j) % 3 else .25), 2)
    for k, x in enumerate((ARCH + 70, 1150, 1400, 1620)):
        if x != 1150 or True: box(c, x, -1420, 200, 330, mix('yellow', 'paper', .35), 7); box(c, x + 20, -1395, 160, 280, mix('yellow', 'paper', .5), 4); ell(c, x + 100, -1130, 8, 8); fill(c, 'ink')
    x, y, ww, wh = KWIN; box(c, x - 24, y - 24, ww + 48, wh + 48, 'paper', 7); vgrad(c, x, y, ww, wh, mix(mix('teal', 'paper', .55), (1, 1, 1), .25), mix((1, 1, 1), 'teal', .08))
    c.save(); c.rectangle(x, y, ww, wh); c.clip(); smooth(c, [(x - 40, y + wh + 10), (x + 80, y + wh - 90), (x + 220, y + wh - 60), (x + ww + 60, y + wh + 10)], k=.6); fill(c, (.98, .99, 1)); c.restore()
    ln(c, [(x + ww / 2, y), (x + ww / 2, y + wh)], 12); ln(c, [(x + ww / 2, y), (x + ww / 2, y + wh)], 6, 'paper')
    for k in range(5): ell(c, x - 10 + 75 * k, y - 34, 9, 11); fill(c, 'ink'); ell(c, x - 10 + 75 * k, y - 34, 6, 8); fill(c, ('yellow', 'orange', 'paper')[k % 3])
    # hanging pans + a clock
    for k, (px, r) in enumerate(((1060, 48), (1170, 38), (1270, 56))): ln(c, [(px, -1060), (px, -1000 + 60 * (k == 1))], 5); ell(c, px, -1000 + 60 * (k == 1) + r + 20, r + 6, r + 6); fill(c, 'ink'); ell(c, px, -1000 + 60 * (k == 1) + r + 20, r, r); fill(c, ('brick', 'orange', 'teal')[k])
    # counter left of the stove
    box(c, ARCH + 60, -330, STOVE[0] - ARCH - 60, 250, mix('teal', 'navy', .25), 7); box(c, ARCH + 45, -352, STOVE[0] - ARCH - 45, 30, mix('paper', (1, 1, 1), .3), 6)
    for k in range(2): box(c, ARCH + 90 + 240 * k, -290, 200, 90, mix('teal', 'paper', .3), 5); ln(c, [(ARCH + 160 + 240 * k, -260), (ARCH + 220 + 240 * k, -260)], 7)
    box(c, 960, -430, 80, 80, 'brick', 6); box(c, 1080, -470, 60, 120, 'paper', 6); ln(c, [(1100, -470), (1100, -520)], 6)
    # stove + oven (oven window glow is live)
    a, b = STOVE; box(c, a, -350, b - a, 350, (1, .98, .94), 8); box(c, a - 10, -370, b - a + 20, 26, mix('ink', 'navy', .4), 6)
    box(c, a + 30, -300, b - a - 60, 190, mix('ink', 'navy', .45), 6); box(c, a + 30, -340, b - a - 60, 20, 'ink', 0)
    for k in range(4): ell(c, a + 45 + 45 * k, -334, 9, 9); fill(c, 'orange' if k == 1 else 'paper')
    box(c, a + 10, -82, b - a - 20, 60, mix('paper', 'ink', .1), 5)
    box(c, a + 25, -1040, b - a - 50, 120, mix('paper', 'ink', .12), 7); inked(c, [(a - 10, -920), (b + 10, -920), (b - 30, -1040), (a + 30, -1040)], mix('paper', 'ink', .2), 7, hard=True)
    box(c, a + 40, -420, 100, 50, 'brick', 6); ln(c, [(a + 30, -400), (a + 10, -405)], 8)   # pot (steam is live)
    # fridge with drawings
    a, b = FRIDGE; box(c, a, -1180, b - a, 1100, (1, .99, .96), 8); ln(c, [(a, -760), (b, -760)], 7); box(c, a + 20, -1000, 14, 150, 'ink', 0); box(c, a + 20, -700, 14, 150, 'ink', 0)
    box(c, a + 70, -1100, 90, 110, 'yellow', 4); star5_(c, a + 115, -1045, 30, 'orange'); box(c, a + 80, -620, 100, 80, mix('teal', 'paper', .4), 4); ell(c, a + 130, -580, 20, 20); fill(c, 'brick')
    # table: red-and-cream checked cloth + legs
    a, b = TABLE
    box(c, a + 40, TABY, 22, -TABY - 10, mix('brick', 'ink', .35), 5); box(c, b - 62, TABY, 22, -TABY - 10, mix('brick', 'ink', .35), 5)
    inked(c, [(a, TABY - 14), (b, TABY - 14), (b + 8, TABY + 70), (a - 8, TABY + 70)], 'paper', 7, hard=True)
    c.save(); poly(c, [(a, TABY - 14), (b, TABY - 14), (b + 8, TABY + 70), (a - 8, TABY + 70)]); c.clip()
    for i in range(14): rect(c, a - 10 + 48 * i, TABY - 14, 24, 90, 'brick', .55)
    for j in range(3): rect(c, a - 10, TABY + 6 + 28 * j, b - a + 20, 12, 'brick', .35)
    c.restore(); ln(c, [(a - 8, TABY + 70), (b + 8, TABY + 70)], 7)
    box(c, HX - 130, TABY - 18, 260, 18, (1, .99, .96), 5)                     # the cake board under the gingerbread house
    # ---- floor: warm planks in the living room (+ a round rug), cream-teal checker in the kitchen
    vgrad(c, X0, SEAM, X1 - X0, 700, mix('orange', 'paper', .55), mix('orange', 'paper', .42)); ys = [SEAM + 700 * (k / 10) ** 1.5 for k in range(11)]
    for j in range(10):
        ln(c, [(X0, ys[j]), (ARCH, ys[j])], 3, 'ink', .28)
        for i in range(-1, 10): x_ = X0 + 240 * i + (j % 3) * 80 - 25 * j; ln(c, [(x_, ys[j]), (x_ - 8, ys[j + 1])], 3, 'ink', .22)
    c.save(); c.rectangle(ARCH, SEAM, X1 - ARCH, 700); c.clip()
    for j in range(10):
        for i in range(-2, 22): x_ = ARCH + 90 * i - 30 * j; poly(c, [(x_, ys[j]), (x_ + 90, ys[j]), (x_ + 60, ys[j + 1]), (x_ - 30, ys[j + 1])]); fill(c, mix('paper', 'teal', .3) if (i + j) % 2 else mix('paper', (1, 1, 1), .4))
    c.restore()
    ln(c, [(X0, SEAM), (X1, SEAM)], 8)
    ell(c, 330, 70, 520, 62); fill(c, 'ink'); ell(c, 330, 70, 506, 52); fill(c, mix('teal', 'paper', .45)); ell(c, 330, 70, 380, 36); stroke(c, 8, 'yellow', .7); ell(c, 330, 70, 230, 22); stroke(c, 8, 'orange', .5)
    ell(c, TREE, 4, 290, 16); fill(c, 'ink', .14)
    s.flush(); A = np.ndarray((h, s.get_stride() // 4, 4), np.uint8, s.get_data())[:, :w, :3].astype(np.float32)
    # ---- light: high soft daylight base, the big window, the kitchen window, the tree, the lamp
    k = 8; gx, gy = np.meshgrid(np.arange(0, w, k) / SC + X0, np.arange(0, h, k) / SC + TOP - 60); L = np.zeros(gx.shape + (3,), np.float32); L[:] = (1.0, 1.0, .99)
    def pool(x, y, rx, ry, a, cl): d = np.hypot((gx - x) / rx, (gy - y) / ry); L[:] = L + (np.exp(-d * d * 1.6) * a)[..., None] * np.array(cl[::-1], np.float32)
    pool(WIN[0] + WIN[2] / 2, -700, 650, 800, .16, (1, .95, .8)); pool(KWIN[0] + 140, -900, 500, 600, .12, (1, .95, .85)); pool(TREE, -420, 330, 480, .12, (1, .85, .5)); pool(0, -480, 220, 220, .1, (1, .9, .6))
    L *= (1 - .08 * np.clip((-1250 - gy) / 450, 0, 1))[..., None]; L *= (1 - .14 * np.exp(-((gy - SEAM) / 30) ** 2))[..., None]
    n = np.random.default_rng(3).normal(0, 1, (h // 3 + 2, w // 3 + 2)).astype(np.float32); n = cv2.resize(cv2.GaussianBlur(n, (0, 0), 1.2), (w, h)) * 6
    A = A * cv2.resize(cv2.GaussianBlur(L, (0, 0), 3), (w, h), interpolation=cv2.INTER_CUBIC) + n[..., None]
    return np.clip(A, 0, 255).astype(np.uint8)
def world():
    f = 'out/world_momcar.npy'
    if not os.path.exists(f) or os.path.getmtime(f) < os.path.getmtime(__file__) and not os.environ.get('CHUNK'): np.save(f, paint_world())
    return np.load(f, mmap_mode='r')

# ============================================================ the car's path
CK = [(0, 640), (ZIG1, 1180), (1.6, 1440), (1.9, 1230), (2.2, 1400), (2.5, 1380), (3.5, 960), (CREEP, 960), (ZIG2, 1190), (5.35, 1450), (5.7, 1220), (POOF, 1420), (6.25, 1400), (7.1, 990),
      (PRESS, 990), (12.7, 1060), (PARK + .1, 1060), (14.6, 1260), (LOOP0, 1240), (16.05, -150), (16.35, -330), (16.5, -300)]
REV = [(2.45, 3.55), (6.2, 7.15), (DRIVE2 - .05, 23.3)]
def car_xy(t):
    """wheel centre x, floor y, tilt"""
    if t < 16.5: return glide(t, CK), 0, 0
    if t < JUMP: u = (t - 16.5) / (JUMP - 16.5); x = lerp(-300, BOWLX, u ** 1.15); y = -46 * clamp((x - BOWLX + 70) / 70); return x, y, -.4 * clamp((x - BOWLX + 70) / 70)
    if t < CRUNCH: x, y, u = arc(t, JUMP, CRUNCH, (BOWLX, -46), (1745, TABY), 90); return x, y, lerp(-.4, .25, u)
    if t < DRIVE2: u = spring(t - CRUNCH, .3, .4); return 1745 - 10 * (1 - u), TABY, .25 * (1 - min(1, u)) - .04 * math.sin(math.pi * seg(t, CRUNCH, CRUNCH + .2))
    if t < 23.0: return lerp(1745, 1650, seg(t, DRIVE2, 23.0)), TABY, 0
    if t < 23.25: u = seg(t, 23.0, 23.25); return lerp(1650, 1590, u), lerp(TABY, 0, u * u), .35 * math.sin(math.pi * u)
    b = 14 * math.sin(math.pi * clamp((t - 23.25) / .2)) if t < 23.45 else 0
    return glide(t, [(23.3, 1590), (23.4, 1590), (24.6, 560), (T, 560)]), -b, 0
def car_x(t): return car_xy(t)[0]
def car_face(t):
    v = car_x(t + .02) - car_x(t - .02); f = 1
    tt = t
    while abs(v) < 1 and tt > 0: tt -= .1; v = car_x(tt + .02) - car_x(tt - .02)
    f = 1 if v >= 0 else -1
    if any(a < t < b for a, b in REV): f = -f
    if 23.3 <= t: f = -1
    if JUMP - 1 < t < DRIVE2: f = 1
    return f
def _cross(x0, a, b):
    for i in range(400):
        t = a + (b - a) * i / 400
        if (car_x(t) - x0) * (car_x(t + (b - a) / 400) - x0) <= 0: return t
    return a
FEET = _cross(CHAIR, LOOP0, 16.1); KJUMP = _cross(470, LOOP0, 16.1); FEET2 = _cross(CHAIR, 16.4, JUMP)
def car_speed(t): return abs(car_x(t + .02) - car_x(t - .02)) / .04
def bowl_state(t):
    """after the POOF: x, y, angle of the falling bowl"""
    if t < POOF + .5: x, y, u = arc(t, POOF, POOF + .5, (1385, -300), (BOWLX, 0), 160); return x, y + 0 * u, lerp(0, math.pi, ease(u))
    b = 10 * math.sin(math.pi * clamp((t - POOF - .5) / .15)) if t < POOF + .65 else 0
    return BOWLX, -b, math.pi + .04 * math.sin(math.pi * seg(t, JUMP - .05, JUMP + .2))
def man_state(t):
    if t < CRUNCH + .05: return 1955, TABY, 0
    x, y, u = arc(t, CRUNCH + .05, CRUNCH + .8, (1955, TABY), (1735, TABY - 104), 380); return x, y, -6.28 * ease(u)

# ============================================================ where everybody is
def mom_x(t): return glide(t, [(0, 1330), (MW0, 1330), (9.5, 650), (MW1, 650), (12.1, 1000), (T, 1000)])
def kid_x(t): return glide(t, [(0, 470), (KW0, 470), (20.2, 840), (T, 840)])
def dad_x(t): return CHAIR
WK, WM, WD = Walker(kid_x, T, 118), Walker(mom_x, T, MOM['cyc']), Walker(dad_x, T, DAD['cyc'])
SIT = dict(crouch=.34, lean=.1, fw=8, flx=-95, frx=-110)
L_, R_ = dict(yaw=-.75, px=-1), dict(yaw=.75, px=1)
MK = Track({**BASE, 'yaw': .6, 'px': .4, 'py': .5, 'open': .85, 'ms': .45, 'brow': .1, 'bh': .2, 'lg': .7, 'rg': .7}, [
    (ZIG1 + .15, dict(yaw=-.2, px=-.6, py=1, open=1.4, brow=.7, bh=1, ms=-.4), .15), (1.75, dict(yaw=.5, px=.8), .15),
    (NOT - .1, dict(**L_, py=0, open=1.2, brow=-.8, bh=.1, ms=-.5, lean=-.04), .2), (3.7, dict(yaw=.6, px=.4, py=.5, open=.85, brow=.1, bh=.2, ms=.4, lean=0), .3),
    (ZIG2 + .1, dict(yaw=-.3, px=-.5, py=1, open=1.4, brow=.7, bh=1, ms=-.4), .15), (5.35, dict(yaw=.7, px=1), .12), (5.7, dict(yaw=-.6, px=-1), .12),
    (POOF, dict(yaw=.1, px=0, py=0, open=1.45, brow=.8, bh=1, ms=-.3, mo=.3, lx=-120, ly=-160, rx=120, ry=-160, lg=.1, rg=.1), .12),
    (POOF + .45, dict(open=.12, mo=0, ms=-.2), .12), (POOF + .75, dict(**L_, py=0, open=.6, brow=-.6, bh=0, ms=-.4, mw=.26, lx=-60, ly=70, rx=60, ry=70, lg=.6, rg=.6), .3),
    (THAT, dict(open=.65, brow=-.9, ms=-.5), .25), (MW0, dict(yaw=-.8, lean=-.06), .3), (9.35, dict(lean=-.25, crouch=.14, py=.7, open=.8), .25),
    (MINE, dict(lean=0, crouch=0, py=.2, open=.7, brow=-.6, ms=.2, mw=.3), .25), (MW1, dict(**R_, py=.2, lean=.04), .3),
    (12.15, dict(px=.2, py=.9, open=.9, brow=0, bh=.3, ms=-.1, lean=0), .3), (PRESS + .1, dict(px=1, py=.6, open=1.3, brow=.4, bh=.6, ms=.4), .2),
    (13.0, dict(ms=.85, mw=.4, open=1.05, brow=.5, bh=.7, blush=.6), .3), (PARK, dict(px=1, py=.4, ms=.7), .3),
    (LOOP0, dict(**L_, py=.3, open=1.35, ms=.95, mw=.42, lean=-.04, blush=.9), .2), (16.35, dict(**R_, py=.3), .25),
    (WHEE, dict(open=1.4, brow=.7, bh=1, ms=.95, lean=.04), .2),
    (CRUNCH, dict(px=1, py=0, open=1.45, brow=.9, bh=1, ms=-.6, mo=.35, mw=.3, lean=-.08, blush=0), .12), (18.8, dict(open=1.3, mo=.1, ms=-.5), .3),
    (19.6, dict(open=.55, brow=-.3, bh=.1, ms=-.25, mo=0, lean=0), .4), (YOUR + .3, dict(yaw=-.45, px=-1, py=.7, open=.5), .3),
    (GIVE, dict(lean=-.12, crouch=.08), .3), (22.6, dict(lean=0, crouch=0, py=.6), .3), (DRIVE2 + .3, dict(**L_, py=.5, open=.5), .3),
    (MYTURN + .2, dict(**L_, py=0, open=.45, brow=-.7, bh=0, ms=-.35), .3)])
KK = Track({**BASE, **R_, 'py': .3, 'open': 1.3, 'ms': .9, 'mw': .4, 'brow': .4, 'bh': .6, 'lean': .08, 'crouch': .08, 'lg': .9, 'rg': .9}, [
    (NOT, dict(open=1.4, brow=.6, bh=1, ms=-.3, py=0, lean=-.06, crouch=0), .15), (2.9, dict(open=1.0, ms=.1, brow=0, bh=.3, py=.3), .3),
    (CREEP - .2, dict(crouch=.22, lean=.16, open=.7, ms=.6, brow=-.5, bh=.1), .3), (POOF, dict(open=1.45, ms=-.4, mo=.3, brow=.7, bh=1, lean=-.08, crouch=0, py=-.2), .15),
    (POOF + .6, dict(open=1.25, mo=0, ms=-.3), .3), (MW0 + .2, dict(open=1.35, brow=.6, bh=.9, ms=-.45, py=-.3, lean=-.1), .25),
    (GRAB + .1, dict(py=-.7, open=1.0, brow=-.5, bh=.2, ms=-.6, mw=.26, lean=0, lx=-40, ly=60, rx=40, ry=60, lg=.5, rg=.5), .25),
    (MW1 + .3, dict(px=1, py=.1), .4), (PRESS + .1, dict(open=1.3, brow=.5, bh=.8, ms=-.2), .2), (PARK, dict(open=.85, brow=-.3, bh=.2, ms=-.25), .3),
    (KJUMP - .35, dict(open=1.45, brow=.8, bh=1, ms=-.4, mo=.2, lx=-100, ly=-120, rx=100, ry=-120, lg=.1, rg=.1), .15),
    (MYCAR, dict(**L_, py=.2, lean=.06, ms=-.6, mo=0, lx=-150, ly=-60, rx=-110, ry=0), .25), (16.4, dict(**R_, py=.2, lx=-40, ly=60, rx=40, ry=60, lean=0), .3),
    (CRUNCH, dict(open=1.45, brow=.9, bh=1, ms=-.5, mo=.35, lean=-.06), .12), (18.9, dict(mo=0, open=1.2), .3),
    (YOUR - .3, dict(yaw=.55, px=1, py=-.7, open=.75, brow=-.3, bh=.1, ms=-.1, mw=.28, lean=0), .35),
    (22.45, dict(open=1.25, ms=.9, mw=.4, brow=.4, bh=.6, py=-.3, lean=.06), .25), (DRIVE2 + .2, dict(**L_, py=.4), .3),
    (MYTURN + .1, dict(yaw=-.7, px=-1, py=0, open=1.1, ms=.6), .3)])
DK = Track({**BASE, **SIT, 'yaw': .6, 'px': 1, 'py': .3, 'open': .95, 'ms': .55, 'brow': .1, 'bh': .2, 'lg': .7, 'rg': .7}, [
    (1.6, dict(ms=.85, open=.7, blush=.4), .3), (NOT + .05, dict(open=1.25, brow=.3, bh=.6, ms=-.1, blush=0), .2), (3.2, dict(open=.9, ms=.5), .3),
    (POOF + .05, dict(open=1.4, brow=.6, bh=1, ms=-.3, mo=.25), .15), (POOF + .7, dict(open=.4, mo=0, ms=.85, blush=.6, brow=.2), .3),
    (MINE, dict(open=.85, ms=.4, blush=.2), .3), (PRESS, dict(px=1, py=0, open=1.1, brow=.3, ms=.2), .3),
    (FEET - .55, dict(yaw=.3, px=1, py=.6, open=1.45, brow=.8, bh=1, ms=-.4, mo=.3, lean=-.18, fly=-55, fry=-65, flx=-60, frx=-70), .15),
    (FEET + .5, dict(yaw=-.5, px=-1, py=.3, mo=.1, lean=.1, fly=0, fry=0, flx=-95, frx=-110), .3), (FEET2 - .2, dict(yaw=.6, px=1, py=.3, open=1.3, mo=.2, ms=-.2), .2),
    (CRUNCH, dict(open=1.45, mo=.4, brow=.9, bh=1, ms=-.5), .12), (19.4, dict(open=.6, mo=0, ms=.5, brow=.2, bh=.2, blush=.5), .4),
    (DRIVE2 + .4, dict(open=1.2, ms=.7, py=.4), .3),
    (MYTURN - .1, dict(yaw=.3, px=1, py=0, open=1.25, brow=.5, bh=.8, ms=.95, mw=.4, lean=.18, rx=150, ry=-40, rg=.1, blush=.5), .25)])
def fin(P, who, t, W_, sw=1.0):
    ft, w, bob, sg, v = W_(t); p = dict(P); p['mo'] = max(p['mo'], talk(who, t) * .62); p['dy'] += (6 * bob - 3 * w) * (1 if who != 'KID' else .8); p['lean'] += .00012 * v * (1 - .3 * w); p['sq'] += .007 * math.sin(t * 2.3 + ord(who[0])) * (1 - w)
    if sw and p['ly'] > 45: p['lx'] += 46 * sg * sw; p['ly'] -= 10 * abs(sg) * sw
    if sw and p['ry'] > 45: p['rx'] -= 46 * sg * sw; p['ry'] -= 10 * abs(sg) * sw
    o = {'MOM': 0, 'KID': 1.3, 'DAD': 2.2}[who]; b = (t + o) % 2.9
    if b < .13 and .5 < p['open'] < 1.3: p['open'] *= abs(b / .065 - 1)
    return p, ft
def hop(t, a, b, h): return h * math.sin(math.pi * clamp((t - a) / (b - a))) if a < t < b else 0
def mom_p(t):
    p, ft = fin(MK(t), 'MOM', t, WM); h = hop(t, 1.45, 1.8, 46) + hop(t, 5.35, 5.62, 40) + hop(t, 5.7, 5.97, 34); p['dy'] -= h
    if h > 0: p['fly'] -= h * .5; p['fry'] -= h * .7
    if t < 5.0: p['dy'] += 2 * math.sin(t * 4.2)                                # humming while she mixes
    if 13.0 < t < 19.0: p['dy'] -= 5 * abs(math.sin(t * 7)) * (t > LOOP0)      # bouncing with delight while she drives
    return p, ft
def kid_p(t):
    p, ft = fin(KK(t), 'KID', t, WK, .7)
    if t < 1.6: p['dy'] -= 5 * abs(math.sin(t * 11))                         # VROOM bounce
    h = hop(t, KJUMP - .15, KJUMP + .3, 60); p['dy'] -= h; p['fly'] -= h * .6; p['fry'] -= h * .6
    return p, ft
def dad_p(t):
    p, ft = fin(DK(t), 'DAD', t, WD, 0); p['dy'] += 2 * math.sin(t * 1.9); return p, ft
def lag(ch, pf, xf, t):
    a = geom(ch, pf(t)[0], xf(t), 0)['head']; b = geom(ch, pf(t - .07)[0], xf(t - .07), 0)['head']; return (b[0] - a[0]) / 110, (b[1] - a[1]) / 110
def dhead(t): return geom(DAD, dad_p(t)[0], dad_x(t), 0)['head']
def khead(t): return geom(KID, kid_p(t)[0], kid_x(t), 0)['head']
def mhead(t): return geom(MOM, mom_p(t)[0], mom_x(t), 0)['head']

# ---- who holds what
def chest(ch, p, x, out=50, down=60):
    g = geom(ch, p, x, 0); s = g['sp'][6]; sg = 1 if p['yaw'] >= 0 else -1; return s[0] + out * sg, s[1] + down
def kid_rem(t): return chest(KID, kid_p(t)[0], kid_x(t), 46, 58)
def mom_rem(t):
    p = mom_p(t)[0]; up = win(t, MINE, MINE + 1.1, .2); return chest(MOM, p, mom_x(t), 56 + 10 * up, 70 - 130 * up)
def remote_pos(t):
    if t < GRAB: return kid_rem(t)
    if t < GRAB + .3: return blend(kid_rem(t), mom_rem(t), seg(t, GRAB, GRAB + .3))
    if t < GIVE + .1: return mom_rem(t)
    if t < GIVE + .45: return blend(mom_rem(t), kid_rem(t), seg(t, GIVE + .1, GIVE + .45))
    return kid_rem(t)
def pins(out, k, nat, tgt, w):
    if w > 0: out[k] = blend(nat, tgt, w)
def kid_hold(t):
    p, _ = kid_p(t); nl, nr = hands_world(KID, p, kid_x(t), 0); r = remote_pos(t); out = {}
    w = (1 - seg(t, GRAB, GRAB + .2)) if t < GIVE else seg(t, GIVE + .1, GIVE + .4)
    pins(out, 'l', nl, (r[0] - 20, r[1] + 6), w); pins(out, 'r', nr, (r[0] + 20, r[1] + 6), w)
    if GIVE - .2 < t < GIVE + .4: pins(out, 'r', nr, (r[0] + 10, r[1] + 8), win(t, GIVE, GIVE + .5, .2))
    return out
def mom_hold(t):
    p, _ = mom_p(t); nl, nr = hands_world(MOM, p, mom_x(t), 0); out = {}
    if t < POOF + .05:
        b = chest(MOM, p, mom_x(t), 62, 60); pins(out, 'l', nl, (b[0] - 52, b[1] + 6), 1 - seg(t, POOF - .02, POOF + .05)); pins(out, 'r', nr, (b[0] + 52, b[1] + 6), 1 - seg(t, POOF - .02, POOF + .05))
    r = remote_pos(t)
    if GRAB - .35 < t < GRAB + .3: pins(out, 'r', nr, (r[0] + 14, r[1] - 4), seg(t, GRAB - .35, GRAB))
    w = win(t, GRAB + .15, GIVE + .25, .15)
    if w > 0: pins(out, 'l', nl, (r[0] - 22, r[1] + 6), w); pins(out, 'r', nr, (r[0] + 22, r[1] + 6), max(w, seg(t, GRAB - .35, GRAB) * (t < GRAB + .3)))
    return out
def mug_pos(t):
    p, _ = dad_p(t); s = geom(DAD, p, dad_x(t), 0)['sp'][6]; up = win(t, FEET - .55, FEET + .5, .15); return s[0] + 70 + 20 * up, s[1] + 50 - 30 * up
def dad_hold(t):
    p, _ = dad_p(t); nl, nr = hands_world(DAD, p, dad_x(t), 0); m = mug_pos(t); out = {}; pins(out, 'l', nl, (m[0] - 6, m[1] + 6), 1); return out

# ============================================================ camera
CAMX = [(0, 470), (ZIG1, 1040), (2.2, 1250), (3.5, 1150), (CREEP, 1120), (ZIG2, 1220), (6.3, 1300), (7.1, 1260), (MW0, 1230), (9.6, 660), (MW1, 680), (12.2, 960), (PARK, 1010),
        (14.7, 1100), (15.2, 820), (16.1, 40), (16.5, 40), (17.3, 880), (JUMP, 1400), (19.4, 1390), (YOUR - .2, 1250), (22.6, 1250), (23.3, 1240), (24.5, 640), (T, 620)]
CAMZ = [(0, 1.12), (ZIG1, 1.14), (2.2, 1.18), (3.5, 1.14), (CREEP, 1.16), (ZIG2, 1.2), (6.3, 1.22), (7.1, 1.2), (MW0, 1.16), (9.6, 1.18), (MW1, 1.18), (12.2, 1.22), (PARK, 1.2),
        (14.7, 1.14), (15.2, 1.06), (16.1, 1.04), (16.5, 1.04), (17.3, 1.06), (JUMP, 1.06), (19.4, 1.12), (YOUR - .2, 1.1), (22.6, 1.12), (23.3, 1.08), (24.5, 1.1), (T, 1.12)]
HITS = ((POOF, .15), (CRUNCH, .35), (CRUNCH + .3, .2), (23.25, .12))
ZOOM = .84
def camera(t):
    z = spline(t, CAMZ) * ZOOM; q = sum(a * math.exp(-(t - t0) * 7) for t0, a in HITS if t >= t0); z *= 1 + .014 * q; y = -560 / z
    cx = clamp(spline(t, CAMX) + 5 * math.sin(t * .7), X0 + 545 / z, X1 - 545 / z)
    return Cam(cx, y, z, 3 * q * math.sin(t * 53), 3 * q * math.sin(t * 44 + 1))

# ============================================================ live parts of the set
def window_snow(c, t):
    for (x, y, ww, wh), n0 in ((WIN, 26), (KWIN, 12)):
        c.save(); c.rectangle(x, y, ww, wh); c.clip()
        for k in range(n0): r = random.Random(k + n0); px = x + (r.uniform(0, ww) + 25 * math.sin(t * .8 + k)) % ww; py = y + (r.uniform(0, wh) + t * (40 + 30 * r.random())) % wh; ell(c, px, py, 5, 5); fill(c, (1, 1, 1), .95)
        c.restore()
def steam(c, t):
    for k in range(4):
        u = ((t * .35 + k / 4) % 1); x = STOVE[0] + 90 + 30 * math.sin(t * 1.3 + k * 2) * u; y = -440 - 260 * u; ell(c, x, y, 26 + 30 * u, 20 + 22 * u); fill(c, (1, 1, 1), .5 * math.sin(math.pi * u))
def armchair_back(c):
    a, b = CHAIR - 150, CHAIR + 150; inked(c, [(a + 20, -100), (a + 10, -470), (a + 60, -510), (b - 60, -510), (b - 10, -470), (b - 20, -100)], mix('teal', 'navy', .3), 8, k=.3)
    for k in range(3): ln(c, [(a + 70 + 80 * k, -470), (a + 70 + 80 * k, -150)], 4, mix('teal', 'paper', .2), .5)
    box(c, a + 25, -130, b - a - 50, 60, mix('teal', 'navy', .2), 7)
def armchair_front(c):
    a, b = CHAIR - 150, CHAIR + 150; cl = mix('teal', 'navy', .3)
    for x_ in (a, b - 70): inked(c, [(x_ - 10, -40), (x_ - 14, -250), (x_ + 35, -285), (x_ + 84, -250), (x_ + 80, -40)], cl, 8, k=.3); ln(c, [(x_ + 10, -230), (x_ + 60, -230)], 5, mix('teal', 'paper', .3), .6)
    for x_ in (a + 10, b - 30): box(c, x_, -42, 22, 42, mix('ink', 'brick', .3), 5)
    inked(c, [(a + 60, -150), (b - 60, -150), (b - 60, -60), (a + 60, -60)], cl, 7, hard=True)
def flour_on(c, t, p, x):
    """flour on Mom's hair, cheeks and nose after the POOF"""
    if t < POOF + .08: return
    g = geom(MOM, p, x, 0); hx_, hy_ = g['head']; R = MOM['R']; fx = clamp(p['yaw'], -1, 1) * .4 * R; k = seg(t, POOF + .05, POOF + .3)
    for dx, dy, rx, ry in ((0, -1.15, .75, .4), (-.15, -.55, .35, .16), (.3, -.62, .25, .13), (-.85, .05, .12, .3), (-.45, -1.55, .3, .25), (.2, -1.75, .25, .2), (-.6, -.75, .22, .3), (.62, -.7, .2, .28), (-.55, .42, .22, .16), (.55, .42, .2, .15), (.05, .3, .14, .1)):
        ell(c, hx_ + dx * R + fx * (dy > -1), hy_ + dy * R, rx * R * k, ry * R * k); fill(c, (1, .99, .96), .88)
    for k2 in range(12): r = random.Random(k2); ell(c, hx_ + r.uniform(-70, 70), hy_ + R * 1.1 + r.uniform(0, 140), r.uniform(6, 13), r.uniform(5, 10)); fill(c, (1, .99, .96), .8 * k)

# ============================================================ effects
def fx(c, t):
    def rays(t0, x, y, r0, r1, n=9, cl='yellow', d=.32, a0=-2.9, a1=-.24):
        u = (t - t0) / d
        if 0 < u < 1:
            for k in range(n): a = lerp(a0, a1, k / (n - 1)); p0 = lerp(r0, r1, ease(u)); p1 = lerp(r0, r1, ease(min(1, u * 1.7))) + 10; [ln(c, [(x + p0 * math.cos(a), y + p0 * math.sin(a)), (x + p1 * math.cos(a), y + p1 * math.sin(a))], w * (1 - u * .6), q) for w, q in ((15, 'ink'), (8, cl))]
    def dust(t0, x, y, n=8, s=1, d=.55):
        u = (t - t0) / d
        if 0 < u < 1:
            for k in range(n): r = random.Random(k + int(t0 * 10)); a = -math.pi * r.random(); q = 110 * s * (1 - (1 - u) ** 2) * r.uniform(.5, 1.2); R = 26 * s * r.uniform(.5, 1) * (1 - u); ell(c, x + q * 1.6 * math.cos(a), y + q * .5 * math.sin(a), R + 3, R + 3); fill(c, 'ink', .6 * (1 - u)); ell(c, x + q * 1.6 * math.cos(a), y + q * .5 * math.sin(a), R, R); fill(c, 'paper', .9)
    m = mhead(t); k = khead(t); d = dhead(t)
    rays(ZIG1 + .2, m[0], m[1] - 30, 90, 150, 7); rays(PRESS + .55, m[0], m[1] - 30, 90, 150, 7); rays(CRUNCH + .05, m[0], m[1] - 30, 100, 170, 9, 'paper'); rays(KJUMP - .3, k[0], k[1] - 20, 90, 150, 7)
    rays(FEET - .5, d[0], d[1] - 20, 100, 160, 7); rays(MYTURN, d[0], d[1] - 20, 100, 160, 7)
    if POOF < t < POOF + 1.6:                                                  # the flour cloud
        u = seg(t, POOF, POOF + 1.6); cx, cy = 1360, -470
        for j in range(16):
            r = random.Random(j); a = r.uniform(0, 6.28); q = r.uniform(.3, 1) * 220 * (1 - (1 - min(1, u * 2.5)) ** 2); R = r.uniform(30, 70) * (1 + u)
            ell(c, cx + q * math.cos(a) * 1.2, cy + q * math.sin(a) * .8 + 60 * u, R, R); fill(c, (1, .99, .96), .85 * (1 - u) ** 1.2)
    if t > POOF + .2:                                                          # flour dust settled on the floor round Mom's stove
        a_ = seg(t, POOF + .2, POOF + 1.2); ell(c, 1350, 10, 170 * a_, 18 * a_); fill(c, (1, .99, .96), .75)
    if JUMP < t < CRUNCH + .1:
        x, y, a = car_xy(t)
        for j in range(3): ln(c, [(x - 110 - 20 * j, y - 50 + 30 * j), (x - 200 - 30 * j, y - 30 + 30 * j)], 7, 'ink', .6)
    dust(CRUNCH, 1800, TABY - 30, 10, .8); dust(CRUNCH + .5, 2060, -10, 5, .45); dust(23.25, 1590, -10, 6, .5); dust(POOF + .55, BOWLX, -10, 5, .45)
    if car_speed(t) > 600 and t < DRIVE2 + 2:                                  # speed lines behind the car
        x, y, a = car_xy(t); dr = car_face(t) * (1 if not any(a_ < t < b_ for a_, b_ in REV) else -1)
        for j in range(3): yy = y - 30 - 28 * j; ln(c, [(x - dr * (110 + 20 * j), yy), (x - dr * (220 + 40 * j + 20 * math.sin(t * 20 + j)), yy)], 6, 'ink', .5)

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
    glow(out, cam, TREE, -790, 150, 'yellow', .22 + .05 * math.sin(t * 4)); glow(out, cam, 0, -500, 170, 'yellow', .16); glow(out, cam, STOVE[0] + 60, -334, 40, 'orange', .3 + .06 * math.sin(t * 9))
    lay(lambda c: window_snow(c, t), WIN[0], WIN[1], KWIN[0] + KWIN[2], WIN[1] + WIN[3], rim=0, shade=0, lit=1)
    lay(lambda c: steam(c, t), STOVE[0], -800, STOVE[0] + 200, -420, rim=0, shade=0, lit=1)
    lay(lambda c: house_live(c, t), 1250, -800, 2250, 40, **prop)
    # ---- Dad in his armchair
    lay(lambda c: armchair_back(c), CHAIR - 170, -540, CHAIR + 170, 10, **prop)
    dp_, df = dad_p(t); dh = dad_hold(t)
    def dad_layer(c):
        draw_char(c, DAD, dp_, dad_x(t), 0, df, lag(DAD, dad_p, dad_x, t), hold=dh, mid=lambda c_: mug(c_, *mug_pos(t))); armchair_front(c)
    lay(dad_layer, CHAIR - 420, -900, CHAIR + 460, 60, **prop)
    # ---- the bowl on the floor
    if t > POOF: bs = bowl_state(t); lay(lambda c: bowl(c, bs[0], bs[1] - (0 if bs[2] < 1.6 else 58), bs[2], bs[2] < 1.6), BOWLX - 200, -500, BOWLX + 120, 40, **prop)
    # ---- Mom
    mp, mf = mom_p(t); mh = mom_hold(t); mx = mom_x(t)
    def mom_layer(c):
        def mid(c_):
            if t < POOF: b = chest(MOM, mp, mx, 62, 60); bowl(c_, b[0], b[1] - 10, 0, True)
            flour_on(c_, t, mp, mx)
            if GRAB <= t < GIVE + .3: remote(c_, *remote_pos(t))
        draw_char(c, MOM, mp, mx, 0, mf, lag(MOM, mom_p, mom_x, t), hold=mh or None, mid=mid)
    soft_shadow(out, cam, mx, 6, 100, 20, .3); lay(mom_layer, mx - 420, -900, mx + 420, 140, **prop)
    # ---- the kid
    kp, kf = kid_p(t); kx = kid_x(t); kh = kid_hold(t)
    def kid_layer(c):
        def mid(c_):
            if t < GRAB or t >= GIVE + .3: remote(c_, *remote_pos(t))
        draw_char(c, KID, kp, kx, 0, kf, lag(KID, kid_p, kid_x, t), hold=kh or None, mid=mid)
    soft_shadow(out, cam, kx + 10, 6, 80, 18, .35); lay(kid_layer, kx - 400, -700, kx + 420, 140, **prop)
    # ---- the gingerbread man (flying) and the car
    if t < CRUNCH + .8: ms_ = man_state(t); lay(lambda c: gman(c, ms_[0], ms_[1], ms_[2], 1.0, 1 if t < CRUNCH else 0, t), ms_[0] - 160, ms_[1] - 300, ms_[0] + 160, ms_[1] + 60, **prop)
    x, y, a = car_xy(t); f = car_face(t)
    if y > -5: soft_shadow(out, cam, x, 4, 90, 14, .35)
    lay(lambda c: rc_car(c, x, y, a * f, f, x / 27, t > CRUNCH + .8, t), x - 260, y - 320, x + 260, y + 40, **prop)
    L = Layer(cam, cam.cx - 700, cam.cy - 1100, cam.cx + 700, cam.cy + 1100); fx(L.c, t); L.paint(out, rim=0, shade=0)
    return np.clip(out, 0, 255)

# ============================================================ comic words
def comic_words(c, t):
    cam = camera(t); hf = dict(KID=(khead, KID), MOM=(mhead, MOM), DAD=(dhead, DAD))
    for a, b, s in TAGS:
        if a <= t < b: tag(c, s, (t - a) * SLOW, (b - a) * SLOW)
    for a, b, s, who, rot, size in SFXW:
        if a <= t < b:
            if who == 'mom': x, y = cam.px(1360 + 240, -760)
            elif who == 'car': x_, y_, _ = car_xy(t); x, y = cam.px(x_ + (90 if s == 'zip!' else -230 * car_face(t)), y_ - (260 if s == 'zip!' else 190))
            else: x, y = cam.px(HX - 40, -760)
            sfx_word(c, x, y, s, (t - a) * SLOW, (b - a) * SLOW, rot, size)
    for who, a, b, s, shout in BUBBLES2:
        if a <= t < b: f, ch = hf[who]; h = f(t); x, y = cam.px(h[0], h[1] - ch['R'] * 1.25); bubble(c, x, y, s, (t - a) * SLOW, (b - a) * SLOW, shout)
VIG = None; GR = None
def blur_amt(t): return 5 if car_speed(t) > 750 or CRUNCH < t < CRUNCH + .6 or POOF < t < POOF + .3 else 1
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
    if m == 'test': [cv2.imwrite(f'out/m{float(f):05.2f}.png', render(int(round(float(f) * FPS * SLOWF)))[..., :3]) for f in sys.argv[2:]]
    elif m == 'chunk':
        p = subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgra -s 1080x1920 -r {FPS} -i - -c:v libx264 -preset veryfast -crf 17 -pix_fmt yuv420p {sys.argv[2]}'.split(), stdin=subprocess.PIPE); [p.stdin.write(render(f).tobytes()) for f in range(int(sys.argv[3]), int(sys.argv[4]))]; p.stdin.close(); p.wait()
    else:
        world(); n = 8; st = -(-N // n); jobs = [(i, i * st, min(N, (i + 1) * st)) for i in range(n)]; run = []; env = dict(os.environ, CHUNK='1', OMP_NUM_THREADS='1')
        for i, a, b in jobs:
            while sum(q.poll() is None for q in run) >= (os.cpu_count() or 2): __import__('time').sleep(.5)
            run.append(subprocess.Popen([sys.executable, __file__, 'chunk', f'out/_c{i}.mp4', str(a), str(b)], env=env))
        assert all(q.wait() == 0 for q in run); open('out/_c.txt', 'w').writelines(f"file '_c{i}.mp4'\n" for i in range(n)); subprocess.run('ffmpeg -v error -y -f concat -safe 0 -i out/_c.txt -c copy out/_silent_momcar.mp4'.split(), check=True)
