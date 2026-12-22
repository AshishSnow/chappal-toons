"""INK 3 remake of "Don't PEEK!!" (hide_present). One take, one house, 3 days before Christmas. Rig + light: ink3.py
hall (x -700..480) | living room (480..1480) | kitchen (1480..2750). Floor line y = 0 (characters), wall seam y = -80."""
import sys, subprocess, json, os
from ink3 import *
FPS = 30; T = 26.4; N = int(T * FPS); SEAM = -80; TOP = -1420; X0, X1 = -720, 2760; SC = 1.25
CL = 130; TR = 1060; FR = 1755; CB = 2050; FT = -520; CT = -640; ST = 170; SIT = 2130; RACK = -170
SLIP, DROP, BONK, PLOP, SLAM, JUMP = 14.1, 14.9, 15.45, 15.8, 15.9, 15.72
SUBS = [(0, 1.15, "Don't PEEK!!", 140), (1.75, 2.35, '...perfect.', 84), (2.4, 3.05, 'tiptoe tiptoe...', 64), (3.42, 4.2, 'Found it!', 112), (4.25, 4.9, 'HOW?!', 140), (6.0, 6.95, 'tiptoe tiptoe...', 64), (7.65, 8.3, 'There.', 90), (8.5, 9.3, 'Found it AGAIN!', 108), (9.35, 9.95, 'HOW?!?', 150),
        (12.2, 12.85, 'TOO HIGH.', 104), (12.98, 13.55, 'Hi.', 92), (13.62, 14.08, 'MINE!!', 146), (14.15, 14.85, 'WHOA WHOA!!', 136), (BONK, 15.78, 'BONK!', 150), (PLOP + .02, 16.15, 'plop.', 70), (16.4, 17.35, "...where'd it GO?", 92), (18.05, 18.5, 'nope.', 74), (19.35, 20.2, 'Ew. BROCCOLI.', 104), (20.6, 21.45, '...PERFECT.', 104), (21.65, 22.3, '...you win.', 76), (23.45, 24.3, 'Ooh! For ME?', 108), (24.4, 25.02, 'DAD!!', 156), (25.55, T, 'tiptoe tiptoe...', 64)]
LINES = [('MOM', .04, [.16, .34, .62], [.7, .6, 1]), ('MOM', 1.8, [.14, .3], [.3, .35]), ('KID', 3.44, [.18, .42], [.8, .9]), ('MOM', 4.27, [.5], [1.1]), ('MOM', 7.68, [.35], [.35]), ('KID', 8.52, [.14, .16, .16, .3], [.6, .6, .8, .9]), ('MOM', 9.37, [.5], [1.2]), ('MOM', 12.25, [.2, .34], [.5, .6]), ('KID', 13.0, [.38], [.6]), ('KID', 13.64, [.42], [1]), ('MOM', 13.66, [.4], [1]), ('MOM', 14.17, [.3, .36], [1.1, 1.2]),
         ('KID', 16.45, [.16, .14, .4], [.4, .35, .7]), ('KID', 18.07, [.3], [.35]), ('KID', 19.38, [.2, .16, .16, .2], [.5, .5, .5, .5]), ('MOM', 20.66, [.24, .44], [.25, .35]), ('KID', 21.68, [.2, .3], [.3, .35]), ('DAD', 23.48, [.26, .16, .34], [.7, .4, .8]), ('KID', 24.42, [.5], [1.2]), ('MOM', 24.44, [.5], [1.1])]
def talk(who, t):
    m = 0
    for w, t0, d, o in LINES:
        if w == who:
            q = t0
            for a, b in zip(d, o):
                if q - .03 < t < q + a + .03: m = max(m, b * math.sin(math.pi * clamp((t - q + .03) / (a + .06))) ** .7)
                q += a + .03
    return m

# ============================================================ the painted house
def box(c, x, y, w, h, cl, ink=7): inked(c, [(x, y), (x + w, y), (x + w, y + h), (x, y + h)], cl, ink, hard=True)
def rect(c, x, y, w, h, cl, a=1): c.new_path(); c.rectangle(x, y, w, h); fill(c, cl, a)
def ln(c, pts, w, cl='ink', a=1): c.new_path(); [c.line_to(*p) for p in pts]; stroke(c, w, cl, a)
def vgrad(c, x, y, w, h, a, b): g = cairo.LinearGradient(0, y, 0, y + h); g.add_color_stop_rgb(0, *col(a)); g.add_color_stop_rgb(1, *col(b)); c.new_path(); c.rectangle(x, y, w, h); c.set_source(g); c.fill()
def shade_r(c, x, y, w, h, a=.25): g = cairo.LinearGradient(x, 0, x + w, 0); g.add_color_stop_rgba(0, *C['ink'], 0); g.add_color_stop_rgba(1, *C['ink'], a); c.new_path(); c.rectangle(x, y, w, h); c.set_source(g); c.fill()
WINS = [(870, -1010, 380, 560), (2290, -1010, 300, 360)]
def window_(c, x, y, w, h):
    box(c, x - 26, y - 26, w + 52, h + 52, 'paper', 8); vgrad(c, x, y, w, h, mix('navy', 'ink', .5), mix('navy', 'teal', .35)); c.save(); c.rectangle(x, y, w, h); c.clip()
    ell(c, x + w * .76, y + h * .2, 46, 46); fill(c, mix('yellow', 'paper', .5)); r = random.Random(int(x))
    for k in range(26): ell(c, x + r.random() * w, y + r.random() * h * .5, 1.8, 1.8); fill(c, 'paper', .8)
    for j, (yy, cl) in enumerate(((.62, mix('navy', 'teal', .5)), (.76, mix('paper', 'navy', .35)))):
        c.new_path(); c.move_to(x, y + h); [c.line_to(x + w * k / 12, y + h * (yy + .04 * math.sin(k * 1.3 + j * 2 + x))) for k in range(13)]; c.line_to(x + w, y + h); fill(c, cl)
        for k in range(5):
            u = x + w * (.08 + .21 * k) + 12 * j; b = y + h * (yy + .05); q = (.5 + .5 * j) * h * .26
            for m in range(3): poly(c, [(u - q * (.2 + .1 * m), b - q * (.62 - .3 * m)), (u, b - q * (1.05 - .3 * m)), (u + q * (.2 + .1 * m), b - q * (.62 - .3 * m))]); fill(c, mix('teal', 'ink', .55 - .2 * j))
    hx_ = x + w * .3; hy_ = y + h * .74; rect(c, hx_, hy_, 54, 40, mix('brick', 'ink', .4)); poly(c, [(hx_ - 10, hy_), (hx_ + 27, hy_ - 32), (hx_ + 64, hy_)]); fill(c, 'paper'); rect(c, hx_ + 10, hy_ + 10, 12, 14, 'yellow'); rect(c, hx_ + 32, hy_ + 10, 12, 14, 'yellow'); c.restore()
    for dx in (0, 1): ln(c, [(x + w * (.5 if not dx else 0), y + (0 if not dx else h * .45)), (x + w * (.5 if not dx else 1), y + (h if not dx else h * .45))], 15); ln(c, [(x + w * (.5 if not dx else 0), y + (0 if not dx else h * .45)), (x + w * (.5 if not dx else 1), y + (h if not dx else h * .45))], 8, 'paper')
    box(c, x - 44, y + h + 18, w + 88, 26, 'paper', 7); c.new_path(); smooth(c, [(x - 30, y + h + 20), (x + w * .2, y + h + 4), (x + w * .5, y + h + 10), (x + w * .8, y + h + 2), (x + w + 30, y + h + 20)]); fill(c, (1, 1, 1))
def curtain(c, x, y, w, h, s, cl):
    P = [(x, y), (x + s * w, y), (x + s * w * .8, y + h * .45), (x + s * w * .25, y + h * .62), (x + s * w * .45, y + h), (x - s * 14, y + h)]; inked(c, P, cl, 7, k=.25)
    for k in range(1, 4): c.new_path(); c.move_to(x + s * w * k * .22, y + 8); c.curve_to(x + s * w * k * .2, y + h * .3, x + s * w * k * .1, y + h * .5, x + s * w * .12 * k, y + h * .6); stroke(c, 4, 'ink', .45)
def garland(c, x0, x1, y, sag, n):
    r = random.Random(int(x0)); P = []
    for i in range(n): x_ = [lerp(x0, x1, (i + k / 14) / n) for k in range(15)]; P += [(q, y + sag * math.sin(math.pi * k / 14)) for k, q in enumerate(x_)]
    for pas, w, cl in ((0, 9, 'ink'), (1, 5, 'teal')):
        r = random.Random(int(x0))
        for i in range(len(P) * 3):
            q = P[i % len(P)]; a = r.uniform(0, 6.28); L = r.uniform(13, 24); jx, jy = r.uniform(-6, 6), r.uniform(-5, 5); ln(c, [(q[0] + jx, q[1] + jy), (q[0] + jx + L * math.cos(a), q[1] + jy + L * math.sin(a) * .8)], w, cl if cl == 'ink' else mix('teal', ('ink', 'yellow')[i % 2], .2 * (i % 3)))
    return P
def frame_(c, x, y, w, h, k):
    box(c, x - w / 2 - 14, y - h / 2 - 14, w + 28, h + 28, ('yellow', 'brick', 'paper')[k % 3], 7); rect(c, x - w / 2, y - h / 2, w, h, ('paper', 'teal', 'navy')[k % 3]); ln(c, [(x - w / 2, y + h / 2), (x - w / 2, y - h / 2), (x + w / 2, y - h / 2)], 4)
    c.save(); c.rectangle(x - w / 2, y - h / 2, w, h); c.clip()
    if k == 0:
        for i, (d, q, cl) in enumerate(((-.28, .5, 'orange'), (0, .62, 'brick'), (.27, .36, 'teal'))): X = x + d * w; b = y + h * .44; ln(c, [(X, b), (X, b - q * h * .6)], 7, cl); ell(c, X, b - q * h * .6 - 10, 12, 12); fill(c, 'skin'); stroke(c, 0.1); poly(c, [(X, b - q * h * .6), (X + 15, b - q * h * .12), (X - 15, b - q * h * .12)]); fill(c, cl)
        ell(c, x + w * .32, y - h * .32, 13, 13); fill(c, 'yellow')
    elif k == 1: ell(c, x, y + h * .2, w * .34, h * .34); fill(c, 'ink'); ell(c, x, y - h * .08, w * .23, w * .23); fill(c, 'ink'); [(poly(c, [(x + e * w * .2, y - h * .08), (x + e * w * .18, y - h * .3), (x + e * w * .04, y - h * .18)]), fill(c, 'ink'), ell(c, x + e * w * .09, y - h * .1, 5, 6), fill(c, 'yellow')) for e in (-1, 1)]
    else: ell(c, x, y + h * .5, w * .7, h * .35); fill(c, 'paper'); ell(c, x + w * .2, y - h * .2, 14, 14); fill(c, 'yellow'); poly(c, [(x - w * .3, y + h * .3), (x - w * .12, y - h * .2), (x + w * .06, y + h * .3)]); fill(c, 'teal')
    c.restore()
def lamp(c, x, L=190):
    ln(c, [(x, TOP), (x, TOP + L)], 6); inked(c, [(x - 20, TOP + L), (x + 20, TOP + L), (x + 72, TOP + L + 74), (x - 72, TOP + L + 74)], 'yellow', 7, hard=True); poly(c, [(x + 6, TOP + L + 3), (x + 18, TOP + L + 3), (x + 66, TOP + L + 70), (x + 30, TOP + L + 70)]); fill(c, 'orange', .45); ell(c, x, TOP + L + 78, 26, 15); fill(c, (1, .97, .85))
LAMPS = [130, 720, 1590, 2180]
def wood(c, x, y, w, h, cl, n=5, sd=1):
    box(c, x, y, w, h, cl); c.save(); c.rectangle(x + 3, y + 3, w - 6, h - 6); c.clip(); r = random.Random(sd)
    for k in range(n): q = x + w * (k + r.random()) / n; c.new_path(); c.move_to(q, y); c.curve_to(q + r.uniform(-10, 10), y + h * .3, q + r.uniform(-10, 10), y + h * .7, q + r.uniform(-6, 6), y + h); stroke(c, 2.5, 'ink', .22)
    c.restore()
def paint_house():
    w, h = int((X1 - X0) * SC), int((560 - TOP + 60) * SC); s = cairo.ImageSurface(cairo.FORMAT_RGB24, w, h); c = cairo.Context(s); c.scale(SC, SC); c.translate(-X0, -(TOP - 60)); r = random.Random(4)
    rect(c, X0, TOP - 60, X1 - X0, 2200, 'ink')
    # ---- hall: teal stripes, wainscot
    vgrad(c, X0, TOP, 480 - X0, SEAM - TOP, mix('teal', 'navy', .35), 'teal')
    for x in range(X0, 480, 76): rect(c, x, TOP, 34, SEAM - TOP, mix('teal', 'ink', .22), .5); [(ell(c, x + 55, y, 5, 9), fill(c, 'yellow', .32)) for y in range(TOP + 60, SEAM - 260, 96)]
    rect(c, X0, SEAM - 250, 480 - X0, 250, mix('navy', 'teal', .12)); ln(c, [(X0, SEAM - 250), (480, SEAM - 250)], 20); ln(c, [(X0, SEAM - 252), (480, SEAM - 252)], 10, 'yellow')
    for x in range(X0 + 10, 470, 124): c.new_path(); c.rectangle(x, SEAM - 214, 96, 172); stroke(c, 5, 'ink', .6); c.new_path(); c.rectangle(x + 5, SEAM - 209, 96, 172); stroke(c, 2.5, 'teal', .6)
    # stairs up to the left
    for k in range(8): x = -720 + 0 * k; q = -540 - 62 * (k - 2.2); y = SEAM - 88 * (k + 1); inked(c, [(X0 - 40, y), (q + 70, y), (q + 70, SEAM), (X0 - 40, SEAM)], mix('brick', 'ink', .1 + .06 * k), 7, hard=True); rect(c, X0, y + 2, q + 70 - X0, 13, 'paper')
    frame_(c, 330, -860, 130, 160, 0); frame_(c, 405, -640, 86, 100, 2)
    # front door with a fan window and a wreath
    dx, dw, dh = -345, 220, 640; box(c, dx - dw / 2 - 26, SEAM - dh - 26, dw + 52, dh + 26, 'paper'); wood(c, dx - dw / 2, SEAM - dh, dw, dh, 'orange', 7, 2)
    for y, hh in ((SEAM - 600, 190), (SEAM - 250, 200)): [(box(c, dx + e * 52 - 40, y, 80, hh, mix('orange', 'brick', .55), 6)) for e in (-1, 1)]
    ell(c, dx + 84, SEAM - 300, 13, 13); fill(c, 'yellow', keep=True); stroke(c, 5)
    for pas, wd in ((0, 10), (1, 5.5)):
        q = random.Random(7)
        for k in range(150): a = q.uniform(0, 6.28); R = q.uniform(56, 82); b = a + q.uniform(.6, 2.4); L = 20; ln(c, [(dx + R * math.cos(a), SEAM - 430 + R * math.sin(a)), (dx + R * math.cos(a) + L * math.cos(b), SEAM - 430 + R * math.sin(a) + L * math.sin(b))], wd, 'ink' if pas == 0 else mix('teal', 'yellow', .12 * (k % 3)))
    for k in range(7): a = k * .9; ell(c, dx + 69 * math.cos(a), SEAM - 430 + 69 * math.sin(a), 9, 9); fill(c, 'orange' if k % 2 else 'yellow', keep=True); stroke(c, 3.5)
    inked(c, [(dx, SEAM - 356), (dx - 42, SEAM - 384), (dx - 40, SEAM - 334), (dx, SEAM - 350), (dx + 40, SEAM - 334), (dx + 42, SEAM - 384)], 'brick', 6, k=.3)
    # closet: dark, coats, shelf with boxes
    x, w_, h_ = CL - 125, 250, 610; box(c, x - 26, SEAM - h_ - 26, w_ + 52, h_ + 26, 'paper'); vgrad(c, x, SEAM - h_, w_, h_, mix('ink', 'navy', .3), mix('ink', 'brick', .25)); rect(c, x, SEAM - h_ + 95, w_, 10, 'skin')
    for k, (a, b, cl) in enumerate(((14, 70, 'brick'), (92, 60, 'teal'), (160, 78, 'yellow'))): box(c, x + a, SEAM - h_ + 95 - b * .7, b, b * .7, mix(cl, 'ink', .3), 5)
    ln(c, [(x, SEAM - h_ + 130), (x + w_, SEAM - h_ + 130)], 7, 'skin')
    for k, cl in enumerate(('brick', 'orange', 'navy', 'yellow', 'teal')): u = x + 28 + 48 * k; inked(c, [(u - 10, SEAM - h_ + 134), (u + 10, SEAM - h_ + 134), (u + 26, SEAM - h_ + 180), (u + 30, SEAM - h_ + 420), (u - 30, SEAM - h_ + 420), (u - 26, SEAM - h_ + 180)], mix(cl, 'ink', .38), 6, k=.3)
    garland(c, -240, 470, -1180, 70, 2)
    # ---- living room: brick damask
    vgrad(c, 480, TOP, 1000, SEAM - TOP, mix('brick', 'ink', .35), 'brick')
    for i, x in enumerate(range(500, 1480, 78)):
        for y in range(TOP + 40 + 50 * (i % 2), SEAM - 170, 100): smooth(c, [(x, y - 24), (x + 13, y), (x, y + 24), (x - 13, y)], k=.3); fill(c, 'orange', .2); ell(c, x, y, 4, 4); fill(c, 'yellow', .35)
    rect(c, 480, SEAM - 150, 1000, 150, mix('navy', 'ink', .15)); ln(c, [(480, SEAM - 150), (1480, SEAM - 150)], 18); ln(c, [(480, SEAM - 152), (1480, SEAM - 152)], 9, 'yellow'); [(c.new_path(), c.rectangle(x, SEAM - 120, 110, 86), stroke(c, 5, 'ink', .6)) for x in range(500, 1460, 138)]
    x, y, w_, h_ = WINS[0]; window_(c, x, y, w_, h_); ln(c, [(x - 130, y - 56), (x + w_ + 130, y - 56)], 15); ln(c, [(x - 130, y - 58), (x + w_ + 130, y - 58)], 7, 'yellow'); curtain(c, x - 110, y - 50, 150, h_ + 190, 1, 'orange'); curtain(c, x + w_ + 110, y - 50, 150, h_ + 190, -1, 'orange')
    # fireplace
    x = 690; box(c, x - 118, TOP - 50, 236, 1000 + 0, mix('paper', 'skin', .35))
    for j, yy in enumerate(range(TOP, SEAM - 440, 46)): ln(c, [(x - 116, yy), (x + 116, yy)], 3, 'ink', .3); [ln(c, [(q, yy), (q, yy + 46)], 3, 'ink', .3) for q in range(x - 90 + 36 * (j % 2), x + 116, 72)]
    box(c, x - 150, SEAM - 400, 300, 400, 'paper'); [box(c, x + e * 126 - 20, SEAM - 370, 40, 370, mix('paper', 'skin', .4), 6) for e in (-1, 1)]; box(c, x - 185, SEAM - 440, 370, 42, 'navy')
    c.new_path(); c.move_to(x - 98, SEAM); c.line_to(x - 98, SEAM - 190); c.curve_to(x - 98, SEAM - 320, x + 98, SEAM - 320, x + 98, SEAM - 190); c.line_to(x + 98, SEAM); c.close_path(); fill(c, 'ink', keep=True); stroke(c, 8)
    for k, (d, cl) in enumerate(((-92, 'teal'), (0, 'orange'), (92, 'yellow'))): inked(c, [(x + d - 24, SEAM - 402), (x + d + 24, SEAM - 402), (x + d + 22, SEAM - 320), (x + d + 50, SEAM - 296), (x + d + 34, SEAM - 268), (x + d - 16, SEAM - 282), (x + d - 26, SEAM - 320)], cl, 6, k=.32); box(c, x + d - 29, SEAM - 410, 58, 26, 'paper', 5)
    for d, hh in ((-140, 60), (-108, 88), (140, 74)): box(c, x + d - 10, SEAM - 440 - hh, 20, hh, 'paper', 5); smooth(c, [(x + d, SEAM - 440 - hh - 28), (x + d + 8, SEAM - 440 - hh - 8), (x + d, SEAM - 440 - hh), (x + d - 8, SEAM - 440 - hh - 8)]); fill(c, 'yellow')
    frame_(c, x + 10, SEAM - 640, 130, 170, 1); garland(c, 500, 1470, -1210, 80, 3)
    # armchair
    x = 1375; inked(c, [(x - 92, SEAM + 30), (x - 104, SEAM - 260), (x - 60, SEAM - 350), (x + 60, SEAM - 350), (x + 100, SEAM - 260), (x + 92, SEAM + 30)], mix('teal', 'ink', .1), 8, k=.4); shade_r(c, x + 10, SEAM - 330, 75, 330, .25); inked(c, [(x - 80, SEAM - 130), (x + 80, SEAM - 130), (x + 84, SEAM - 70), (x - 84, SEAM - 70)], 'teal', 7, k=.3)
    for e in (-1, 1): inked(c, [(x + e * 74, SEAM + 34), (x + e * 70, SEAM - 170), (x + e * 96, SEAM - 196), (x + e * 124, SEAM - 170), (x + e * 120, SEAM + 34)], mix('teal', 'ink', .16 if e > 0 else 0), 8, k=.35)
    # ---- kitchen: cream with thin stripes, orange tiles
    vgrad(c, 1480, TOP, X1 - 1480, SEAM - TOP, mix('paper', 'skin', .45), 'paper')
    for x in range(1500, X1, 52): rect(c, x, TOP, 5, SEAM - TOP, 'skin', .55); [(ell(c, x + 27, y, 4.5, 4.5), fill(c, 'orange', .35)) for y in range(TOP + 40 + 40 * ((x // 52) % 2), SEAM - 300, 80)]
    for i, x in enumerate(range(1480, X1, 58)):
        for j, y in enumerate(range(SEAM - 58 * 3, SEAM, 58)): rect(c, x, y, 58, 58, mix('teal', 'paper', .15 * ((i * 7 + j * 3) % 4)))
    for j in range(4): ln(c, [(1480, SEAM - 58 * j), (X1, SEAM - 58 * j)], 5, 'ink' if j == 3 else 'ink', .9 if j == 3 else .35)
    [ln(c, [(x, SEAM - 174), (x, SEAM)], 4, 'ink', .35) for x in range(1480, X1, 58)]
    # shelf with jars above the fridge + clock
    y = -960; box(c, 1660, y, 360, 22, 'navy', 6); 
    for k, (d, w1, h1, cl) in enumerate(((22, 46, 70, 'orange'), (78, 40, 96, 'teal'), (128, 60, 56, 'paper'), (200, 40, 84, 'brick'), (252, 52, 62, 'yellow'), (314, 32, 90, 'teal'))): inked(c, [(1660 + d, y - h1), (1660 + d + w1, y - h1), (1660 + d + w1, y - 3), (1660 + d, y - 3)], cl, 6, k=.12); box(c, 1660 + d + 3, y - h1 - 14, w1 - 6, 14, 'skin', 5); rect(c, 1660 + d + 8, y - h1 * .62, w1 - 16, 18, 'paper')
    ell(c, 1585, -760, 72, 72); fill(c, 'ink'); ell(c, 1585, -760, 62, 62); fill(c, 'yellow'); ell(c, 1585, -760, 50, 50); fill(c, 'paper'); [ln(c, [(1585 + 38 * math.cos(k * math.pi / 6), -760 + 38 * math.sin(k * math.pi / 6)), (1585 + 46 * math.cos(k * math.pi / 6), -760 + 46 * math.sin(k * math.pi / 6))], 5) for k in range(12)]; ln(c, [(1585, -760), (1585, -794)], 6); ln(c, [(1585, -760), (1606, -748)], 8)
    x, y, w_, h_ = WINS[1]; window_(c, x, y, w_, h_); inked(c, [(x - 50, y - 50)] + [(x - 50 + (w_ + 100) * k / 8, y + (70 if k % 2 else 40)) for k in range(9)] + [(x + w_ + 50, y - 50)], 'brick', 7, hard=True); [ln(c, [(x - 50 + (w_ + 100) * k / 8, y - 48), (x - 50 + (w_ + 100) * k / 8, y + 40)], 4, 'ink', .4) for k in range(1, 8)]
    # counter, stove, kettle, sink
    box(c, 2225, SEAM - 250, 560, 330, 'navy'); box(c, 2205, SEAM - 282, 600, 36, 'paper'); box(c, 2250, SEAM - 215, 230, 230, mix('ink', 'navy', .25)); box(c, 2278, SEAM - 150, 174, 120, 'brick', 6); shade_r(c, 2280, SEAM - 148, 170, 116, .5); ln(c, [(2280, SEAM - 176), (2450, SEAM - 176)], 10); ln(c, [(2280, SEAM - 177), (2450, SEAM - 177)], 5, 'yellow'); [(ell(c, 2285 + 40 * k, SEAM - 232, 9, 9), fill(c, 'yellow', keep=True), stroke(c, 4)) for k in range(5)]
    for x in (2505, 2620): box(c, x, SEAM - 220, 100, 240, mix('navy', 'teal', .15), 6); ell(c, x + 84, SEAM - 110, 8, 8); fill(c, 'yellow', keep=True); stroke(c, 4)
    inked(c, [(2310, SEAM - 284), (2300, SEAM - 340), (2345, SEAM - 378), (2390, SEAM - 340), (2380, SEAM - 284)], 'orange', 7, k=.4); c.new_path(); c.arc(2345, SEAM - 372, 34, math.pi, 0); stroke(c, 10); inked(c, [(2388, SEAM - 310), (2428, SEAM - 350), (2436, SEAM - 340), (2392, SEAM - 288)], 'orange', 6, hard=True)
    for k, (x, a) in enumerate(((2190, 40), (2110, 0))): pass
    garland(c, 1500, 2740, -1210, 74, 4)
    for x in LAMPS: lamp(c, x)
    # cornice
    for a, b, cl in ((X0, 480, 'paper'), (480, 1480, 'yellow'), (1480, X1, 'teal')): box(c, a, TOP - 40, b - a, 60, cl); [rect(c, x, TOP - 14, 22, 24, 'ink', .25) for x in range(int(a), int(b), 44)]
    # skirting
    for a, b, cl in ((X0, CL - 151, 'paper'), (CL + 151, 480, 'paper'), (480, 540, 'yellow'), (840, 1480, 'yellow'), (1480, X1, 'paper')): box(c, a, SEAM - 30, b - a, 32, mix(cl, 'ink', .08), 6)
    # ---- floor: warm boards, then kitchen tiles
    vgrad(c, X0, SEAM, X1 - X0, 640, mix('skin', 'brick', .38), 'skin'); VP = 900
    ys = [SEAM + 640 * (k / 11) ** 1.7 for k in range(12)]
    for j in range(11):
        for i in range(-3, 16):
            u = lambda x, y: x + (y - SEAM) * .0; x_ = X0 - 300 + 640 * i + (j * 237) % 640; q = r.random(); c.new_path(); c.rectangle(x_, ys[j], 640, ys[j + 1] - ys[j]); fill(c, mix('skin', ('brick', 'yellow', 'paper')[int(q * 3)], .06 + .14 * r.random()), .8); ln(c, [(x_, ys[j]), (x_ - 0, ys[j + 1])], 3, 'ink', .38)
            for m in range(3): y_ = lerp(ys[j], ys[j + 1], r.random()); a = x_ + r.random() * 150; ln(c, [(a, y_), (a + 90, y_)], 2, 'ink', .13)
        ln(c, [(X0, ys[j]), (1480, ys[j])], 4, 'ink', .55)
    rect(c, 1480, SEAM, X1 - 1480, 640, 'paper')
    for j in range(11):
        for i in range(0, 14):
            if (i + j) % 2: x_ = 1480 + 118 * i; poly(c, [(x_ + 0, ys[j]), (x_ + 118, ys[j]), (x_ + 118, ys[j + 1]), (x_, ys[j + 1])]); fill(c, mix('teal', 'paper', .35))
        ln(c, [(1480, ys[j]), (X1, ys[j])], 3, 'ink', .3)
    rect(c, 1466, SEAM, 28, 640, mix('brick', 'ink', .3)); ln(c, [(1466, SEAM), (1466, 600)], 5); ln(c, [(1494, SEAM), (1494, 600)], 5); ln(c, [(X0, SEAM), (X1, SEAM)], 9)
    # rugs
    def rug(x0, x1, y0, y1, cl, tr):
        ell(c, (x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2 + 5, (y1 - y0) / 2 + 5); fill(c, 'ink'); ell(c, (x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2, (y1 - y0) / 2); fill(c, cl)
        for k, (f, w1) in enumerate(((.88, 9), (.7, 5), (.5, 9))): ell(c, (x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2 * f, (y1 - y0) / 2 * f); stroke(c, w1, tr if k != 1 else 'yellow', .9)
    rug(-330, 400, -40, 110, 'brick', 'paper'); rug(620, 1440, -45, 130, 'navy', 'orange')
    # door posts between the rooms
    for x in (480, 1480):
        box(c, x - 40, TOP, 80, SEAM - TOP + 12, 'paper', 8); shade_r(c, x - 4, TOP, 42, SEAM - TOP + 10, .32); [ln(c, [(x + d, TOP + 100), (x + d, SEAM - 90)], 4, 'ink', .4) for d in (-18, 0, 18)]; box(c, x - 54, SEAM - 56, 108, 70, 'paper'); box(c, x - 56, TOP + 20, 112, 60, 'paper')
    s.flush(); A = np.ndarray((h, s.get_stride() // 4, 4), np.uint8, s.get_data())[:, :w, :3].astype(np.float32)
    # ---- light: evening, a pool under every lamp, dark corners, contact shade under the furniture
    k = 8; gx, gy = np.meshgrid(np.arange(0, w, k) / SC + X0, np.arange(0, h, k) / SC + TOP - 60); L = np.zeros(gx.shape + (3,), np.float32); L[:] = (.62, .5, .47)      # B G R ambient (cool)
    def pool(x, y, rx, ry, a, cl): d = np.hypot((gx - x) / rx, (gy - y) / ry); L[:] = L + (np.exp(-d * d * 1.6) * a)[..., None] * np.array(cl[::-1], np.float32)
    for x in LAMPS: pool(x, TOP + 330, 520, 760, .42, (1, .84, .6)); pool(x, 60, 620, 330, .34, (1, .82, .56))
    pool(690, SEAM - 60, 420, 380, .5, (1, .55, .25)); pool(TR, -420, 420, 520, .22, (1, .8, .45)); pool(130, -300, 520, 420, .2, (1, .9, .7)); pool(2050, -300, 620, 520, .26, (1, .92, .75))
    for x, y, w_, h_ in WINS: L += (np.exp(-(((gx - x - w_ / 2) / (w_ * .7)) ** 2 + ((gy - y - h_ / 2) / (h_ * .7)) ** 2) * 1.5) * .3)[..., None] * np.array([1, .8, .55], np.float32)
    L *= (1 - .45 * np.clip((TOP + 420 - gy) / 420, 0, 1))[..., None]; L *= (1 - .32 * np.exp(-((gy - SEAM) / 34) ** 2))[..., None]
    for x in (480, 1480): L *= (1 - .3 * np.exp(-((gx - x - 95) / 60) ** 2) * (gy < SEAM))[..., None]
    n = np.random.default_rng(2).normal(0, 1, (h // 3 + 2, w // 3 + 2)).astype(np.float32); n = cv2.resize(cv2.GaussianBlur(n, (0, 0), 1.2), (w, h)) * 7
    A = A * cv2.resize(cv2.GaussianBlur(L, (0, 0), 3), (w, h), interpolation=cv2.INTER_CUBIC) + n[..., None]
    return np.clip(A, 0, 255).astype(np.uint8)
def house():
    f = 'out/house3.npy'
    if not os.path.exists(f) or os.path.getmtime(f) < os.path.getmtime(__file__) and os.environ.get('REPAINT', '1') == '1' and not os.environ.get('CHUNK'): np.save(f, paint_house())
    return np.load(f, mmap_mode='r')
_S = {}
def tree_sprite():
    """spruce made of a few thousand needle strokes, pre-painted once"""
    if 't' in _S: return _S['t']
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 900, 1300); c = cairo.Context(s); c.scale(1.25, 1.25); c.translate(360, 960); r = random.Random(3); box(c, -26, -90, 52, 90, 'brick', 7); inked(c, [(-74, -60), (74, -60), (58, 24), (-58, 24)], 'orange', 8, hard=True); rect(c, -68, -52, 136, 14, 'yellow')
    for lv in range(9):
        y = -80 - lv * 88; wd = 285 * (1 - lv / 9.6); base = mix('teal', 'ink', .32 - .03 * lv)
        P = [(-wd * .2, y - 150), (wd * .2, y - 150)] + [(wd * (1 - 2 * k / 12), y + (16 if k % 2 else -10) + 26 * (1 - abs(1 - 2 * k / 12))) for k in range(13)]; inked(c, P, base, 8, k=.2)
        for k in range(230):
            u = r.uniform(-1, 1); v = r.random(); x = u * wd * lerp(.25, .97, v); yy = y - 140 * (1 - v) + 14; a = math.pi / 2 - u * .9 + r.uniform(-.3, .3); L = r.uniform(16, 32); lt = clamp(.5 - u * .5 + r.uniform(-.2, .2)); ln(c, [(x, yy), (x + L * math.cos(a), yy + L * math.sin(a))], r.uniform(3, 5.5), mix(mix('teal', 'ink', .35), mix('teal', 'yellow', .28), lt * lerp(.5, 1, v)), .9)
    for lv in range(6):
        y = -140 - lv * 128; wd = 262 * (1 - lv / 7); c.new_path(); c.move_to(-wd, y); c.curve_to(-wd * .4, y + 74, wd * .4, y + 74, wd, y - 24); stroke(c, 11, 'ink', .8, True); stroke(c, 6, 'yellow')
        for k in range(4 if lv < 4 else 2):
            u = (k + .5) / (4 if lv < 4 else 2) * 2 - 1 + .1 * (lv % 2); x = u * wd * .82; yy = y - 34 + 60 * (1 - u * u) * .6; R = 19 - lv; cl = ('orange', 'paper', 'brick', 'yellow')[(k + lv) % 4]; ell(c, x, yy, R + 4, R + 4); fill(c, 'ink'); ell(c, x, yy, R, R); fill(c, cl); ell(c, x + R * .25, yy + R * .3, R * .7, R * .65); fill(c, 'ink', .16); ell(c, x - R * .35, yy - R * .4, R * .28, R * .22); fill(c, (1, 1, 1), .9); rect(c, x - 5, yy - R - 9, 10, 8, 'yellow')
    P = [(62 * (1 if k % 2 == 0 else .46) * math.cos(-math.pi / 2 + k * math.pi / 5), -900 + 62 * (1 if k % 2 == 0 else .46) * math.sin(-math.pi / 2 + k * math.pi / 5)) for k in range(10)]; inked(c, P, 'yellow', 8, hard=True); poly(c, [P[0], P[1], (0, -900)]); fill(c, (1, 1, 1), .5); _S['t'] = s; return s
BULBS = [(random.Random(k).uniform(-1, 1), k) for k in range(34)]
def shake(t, evs): return sum(a * math.exp(-(t - t0) * 5) * math.sin((t - t0) * 24) for t0, a in evs if t > t0)
def tree_sh(t): return shake(t, ((6.98, .05), (7.5, .035), (8.36, .07), (9.95, .05), (DROP + .2, .025)))
def tree(c, t, clip=None):
    c.save(); c.translate(TR, SEAM + 50)
    if clip: smooth(c, clip, k=.1); c.clip()
    c.transform(cairo.Matrix(1, 0, -tree_sh(t), 1, 0, 0)); c.scale(.8, .8); c.set_source_surface(tree_sprite(), -450, -1200); c.paint(); c.restore()
def tree_lights(out, cam, t):
    for u, k in BULBS:
        v = (k * .618) % 1; y = -110 - v * 720; x = u * 262 * (1 - v * .93); on = .5 + .5 * math.sin(t * 3.2 + k * 2.1); X, Y = TR + x + tree_sh(t) * -y, SEAM + 50 + y; cl = ('yellow', 'orange', 'paper')[k % 3]; glow(out, cam, X, Y, 46, cl, .2 + .55 * on); glow(out, cam, X, Y, 11, (1, .97, .85), .5 + .5 * on)
    glow(out, cam, TR, SEAM + 50 - 1125 * .8 * .8 * 1.0 - 0, 210, 'yellow', .42 + .06 * math.sin(t * 4))

# ============================================================ props that move
def present(c, x, y, a=0, s=1, sq=0):
    c.save(); c.translate(x, y); c.rotate(a); c.scale(s * (1 + sq), s * (1 - sq)); inked(c, [(-66, -46), (44, -46), (44, 52), (-66, 52)], 'yellow', 7, hard=True); inked(c, [(44, -46), (68, -62), (68, 34), (44, 52)], mix('yellow', 'brick', .42), 6, hard=True); inked(c, [(-66, -46), (-40, -62), (68, -62), (44, -46)], mix('yellow', 'paper', .5), 6, hard=True)
    for i in range(12): ell(c, -52 + 26 * (i % 4) + 8 * ((i // 4) % 2), -28 + 30 * (i // 4), 3.6, 3.6); fill(c, 'paper', .9)
    rect(c, -24, -44, 22, 94, 'orange'); rect(c, -64, -8, 106, 20, 'orange'); poly(c, [(-24, -46), (-2, -46), (24, -62), (2, -62)]); fill(c, 'orange'); poly(c, [(44, -8), (68, -24), (68, -4), (44, 12)]); fill(c, 'brick'); w = .06 * math.sin(a * 5)
    for d in (-1, 1): inked(c, [(2, -60), (2 + d * 30, -98), (2 + d * 60, -92), (2 + d * 56, -62), (2 + d * 24, -54)], 'orange', 6, k=.42); smooth(c, [(2 + d * 14, -64), (2 + d * 36, -84), (2 + d * 46, -70)], k=.4); fill(c, 'brick', .7)
    ell(c, 2, -60, 15, 13); fill(c, 'ink'); ell(c, 2, -61, 11, 9.5); fill(c, 'orange'); c.restore()
def colander(c, x, y, a=0, s=1):
    c.save(); c.translate(x, y); c.rotate(a); c.scale(s, s); [inked(c, [(e * 74, -12), (e * 104, -20), (e * 106, -2), (e * 76, 4)], 'paper', 6, k=.3) for e in (-1, 1)]; inked(c, [(-80, 0), (-70, -46), (-34, -78), (34, -78), (70, -46), (80, 0)], mix('teal', 'paper', .35), 7, k=.4); [(ell(c, -48 + 24 * k + 12 * (j % 2), -20 - 20 * j, 4.6, 4.6), fill(c, 'ink')) for j in range(3) for k in range(5 - (j == 2))]; inked(c, [(-86, -8), (86, -8), (86, 6), (-86, 6)], 'paper', 6, k=.2); c.restore()
def closet_open(t): return lin(t, [(1.62, 1)]) if t < 1.62 else 1 - seg(t, 1.62, 1.86) + (.09 * math.exp(-(t - 1.86) * 9) * abs(math.sin((t - 1.86) * 22)) if t > 1.86 else 0) if t < 2.6 else seg(t, 2.62, 2.78) * .6 * (1 - seg(t, 2.98, 3.12)) if t < 3.3 else spring(t - 3.3, .34, .45)
def closet_door(c, t):
    o = clamp(closet_open(t), 0, 1.15); x1, x0 = CL + 125, CL - 125; y0, y1 = SEAM - 610, SEAM; a = o * 1.95; X = x1 - 250 * math.cos(a); d = 250 * math.sin(a) * .3; P = [(x1, y0), (X, y0 - d * .5), (X, y1 + d), (x1, y1)]; inked(c, P, mix('navy', 'teal', .25 + .1 * o), 8, hard=True); q = lambda u, v: (lerp(x1, X, u), lerp(lerp(y0, y0 - d * .5, u), lerp(y1, y1 + d, u), v))
    for v0, v1 in ((.08, .46), (.54, .92)): poly(c, [q(.16, v0), q(.84, v0), q(.84, v1), q(.16, v1)]); stroke(c, 5, 'ink', .7); poly(c, [q(.2, v0 + .02), q(.86, v0 + .02), q(.86, v1 + .01), q(.2, v1 + .01)]); stroke(c, 2.5, 'teal', .8)
    k = q(.92, .5); ell(c, *k, 11, 12); fill(c, 'yellow', keep=True); stroke(c, 5)
def rack(c, t):
    x = RACK; w = shake(t, ((.0, 5), (.95, 10), (2.3, 12))); ln(c, [(x, 24), (x, -560)], 22); ln(c, [(x, 24), (x, -560)], 11, 'brick'); [(ln(c, [(x, 14), (x + d, 30)], 20), ln(c, [(x, 14), (x + d, 30)], 9, 'brick')) for d in (-70, 0, 70)]; [(ln(c, [(x, -520), (x + d, -565)], 15), ln(c, [(x, -520), (x + d, -565)], 7, 'brick')) for d in (-62, 62)]
    inked(c, [(x - 60, -556), (x - 16, -560), (x + 6, -430), (x + 2 + w, -150), (x - 98 + w, -140), (x - 92, -400)], 'yellow', 7, k=.3); [ln(c, [(x - 60 + 14 * k, -500), (x - 78 + 22 * k + w, -170)], 4, 'ink', .35) for k in range(1, 4)]
    inked(c, [(x + 14, -560), (x + 60, -556), (x + 88, -400), (x + 86 - w, -96), (x - 34 - w, -88), (x - 26, -420)], 'brick', 7, k=.3); [(ell(c, x + 26 - w * .5, -440 + 80 * k, 8, 8), fill(c, 'yellow', keep=True), stroke(c, 4)) for k in range(4)]; ln(c, [(x + 6, -450), (x + 4 - w, -100)], 5, 'ink', .6); box(c, x + 44 - w * .6, -270, 36, 10, mix('brick', 'ink', .3), 4)
    inked(c, [(x - 44, -574), (x - 34, -620), (x, -640), (x + 34, -620), (x + 44, -574)], 'teal', 7, k=.4); box(c, x - 50, -584, 100, 22, 'paper', 6); ell(c, x, -644, 15, 15); fill(c, 'ink'); ell(c, x, -644, 11, 11); fill(c, 'paper')
def fr_open(t): return max(seg(t, 10.8, 11.0) * (1 - seg(t, SLAM - .1, SLAM)), seg(t, 18.85, 19.1) * (1 - seg(t, 20.12, 20.25)) if t > 18 else 0, spring(t - 22.85, .3, .6) if t > 22.85 else 0)
def dr_out(t): return max(seg(t, 11.0, 11.12) * .75 * (1 - seg(t, SLAM - .12, SLAM - .02)), seg(t, 19.08, 19.28) * (1 - seg(t, 20.02, 20.14)) if t > 18 else 0, seg(t, 23.0, 23.2) if t > 22.9 else 0)
def fridge(c, t):
    x0, x1, y1 = FR - 105, FR + 105, 6; o, d = fr_open(t), dr_out(t); j = shake(t, ((SLAM, 6), (20.25, 7))); c.save(); c.translate(j, 0); inked(c, [(x0, FT), (x1, FT), (x1, y1), (x0, y1)], 'teal', 9, k=.09); shade_r(c, x0 + 90, FT + 5, 112, y1 - FT - 10, .32)
    if o > .03:
        rect(c, x0 + 14, FT + 16, 182, y1 - FT - 34, (1, .98, .88)); poly(c, [(x0 + 14, FT + 16), (x0 + 196, FT + 16), (x0 + 180, FT + 30), (x0 + 30, FT + 30)]); fill(c, 'yellow', .8)
        for k in range(3): ln(c, [(x0 + 16, FT + 128 + 108 * k), (x1 - 16, FT + 128 + 108 * k)], 7, mix('teal', 'ink', .3))
        for X, w_, h_, cl, s in ((30, 34, 70, 'paper', 0), (72, 30, 56, 'orange', 0), (112, 66, 34, 'yellow', 0), (28, 60, 40, 'brick', 1), (104, 28, 62, 'teal', 1), (142, 36, 44, 'paper', 1), (34, 84, 30, 'yellow', 2), (134, 38, 58, 'orange', 2)): inked(c, [(x0 + X, FT + 124 + 108 * s - h_), (x0 + X + w_, FT + 124 + 108 * s - h_), (x0 + X + w_, FT + 124 + 108 * s), (x0 + X, FT + 124 + 108 * s)], cl, 5, k=.15)
        # the broccoli drawer
        yb = -118 + 26 * d; q = 12 * d
        rect(c, x0 + 14, -150, 182, 140, 'ink', .4)
        if PLOP <= t < 23.2: present(c, FR + 14, yb + 12 + 10 * (1 - d) - 10 * math.exp(-max(0, t - PLOP) * 8), -.12, .82)
        for k in range(7):
            X = x0 + 24 + 27 * k; Y = yb + 4 - 7 * (k % 2) - (22 * math.sin(math.pi * clamp((t - PLOP) / .3)) if t > PLOP else 0) - (16 * math.sin(math.pi * clamp((t - 23.2) / .3)) if t > 23.2 else 0); ln(c, [(X, Y), (X, Y + 34)], 15); ln(c, [(X, Y), (X, Y + 34)], 9, mix('teal', 'yellow', .45)); [(ell(c, X + a, Y + b, 15, 14), fill(c, 'ink')) for a, b in ((-11, 0), (11, 0), (0, -11))]; [(ell(c, X + a, Y + b, 11.5, 10.5), fill(c, mix('teal', 'yellow', .16 + .1 * (a < 0)))) for a, b in ((-11, 0), (11, 0), (0, -11), (0, 2))]
        inked(c, [(x0 + 8 - q, yb + 26), (x1 - 8 + q, yb + 26), (x1 - 10 + q, -4 + 24 * d), (x0 + 10 - q, -4 + 24 * d)], 'paper', 7, hard=True); [(ln(c, [(FR + q, yb + 72 + 8 * d), (FR + q, yb + 92 + 8 * d)], 9, mix('teal', 'yellow', .4)), [(ell(c, FR + q + a, yb + 66 + b + 8 * d, 10, 9), fill(c, mix('teal', 'ink', .15))) for a, b in ((-9, 0), (9, 0), (0, -8), (0, 2))]) for q in (-48, 0, 48)]; ln(c, [(FR - 26, yb + 38), (FR + 26, yb + 38)], 8)
        a = clamp(o, 0, 1.1) * 1.9; X = x0 + 210 * math.cos(a); dd = 210 * math.sin(a) * .3; P = [(x0, FT), (X, FT - dd * .5), (X, y1 + dd), (x0, y1)]; inked(c, P, mix('teal', 'paper', .3 * (a > 1.57)), 9, hard=True)
        if a > 1.57:
            for k in range(3): v = .3 + .23 * k; A, B = (x0 - 6, lerp(FT, y1, v)), (X + 8, lerp(FT - dd * .5, y1 + dd, v)); ln(c, [A, B], 12); ln(c, [A, B], 6, 'yellow'); [(inked(c, [(lerp(A[0], B[0], u) - 7, lerp(A[1], B[1], u) - 44), (lerp(A[0], B[0], u) + 7, lerp(A[1], B[1], u) - 44), (lerp(A[0], B[0], u) + 8, lerp(A[1], B[1], u) - 5), (lerp(A[0], B[0], u) - 8, lerp(A[1], B[1], u) - 5)], ('orange', 'paper', 'brick')[(k + m) % 3], 4, k=.2)) for m, u in enumerate((.3, .7))]
    else:
        ln(c, [(x0 + 6, FT + 170), (x1 - 6, FT + 170)], 7); [(ln(c, [(x1 - 26, FT + a), (x1 - 26, FT + b)], 17), ln(c, [(x1 - 26, FT + a), (x1 - 26, FT + b)], 9, 'yellow')) for a, b in ((60, 140), (205, 310))]; c.save(); c.translate(FR - 30, FT + 275); c.rotate(-.05); box(c, -48, -58, 96, 116, 'paper', 5); [(ell(c, X, Y, 11, 11), fill(c, 'skin', keep=True), stroke(c, 3), ln(c, [(X, Y + 12), (X, Y + 42)], 6, cl)) for X, Y, cl in ((-24, -6, 'orange'), (0, -18, 'brick'), (24, 6, 'teal'))]; ell(c, 30, -40, 9, 9); fill(c, 'yellow'); ell(c, 0, -58, 8, 8); fill(c, 'orange', keep=True); stroke(c, 3); c.restore(); inked(c, [(x0 + 30, FT + 70), (x0 + 54, FT + 60), (x0 + 60, FT + 86), (x0 + 36, FT + 94)], 'orange', 4, k=.3)
    c.restore()
def cabinet(c, t):
    x0, x1 = CB - 125, CB + 125; j = shake(t, ((13.65, 4), (SLIP, 7), (SLIP + .35, 9), (DROP + .2, 6))); c.save(); c.translate(j, 0); wood(c, x0, CT, 250, 646, 'navy', 8, 5); shade_r(c, x0 + 120, CT + 4, 126, 638, .3); box(c, x0 - 14, CT - 18, 278, 26, mix('navy', 'teal', .3)); [box(c, CB + e * 60 - 50, CT + 360, 100, 250, mix('navy', 'teal', .12), 6) for e in (-1, 1)]; [(ell(c, CB + e * 18, CT + 470, 9, 9), fill(c, 'yellow', keep=True), stroke(c, 4)) for e in (-1, 1)]; o = spring(t - 14.4, .3, .4) if t > 14.4 else 0
    rect(c, x0 + 10, CT + 22, 230, 320, 'ink'); 
    for k in range(2): ln(c, [(x0 + 12, CT + 125 + 105 * k), (x1 - 12, CT + 125 + 105 * k)], 9, mix('navy', 'teal', .5))
    if o > 0: [inked(c, [(x0 + X, CT + y - h_), (x0 + X + w_, CT + y - h_), (x0 + X + w_, CT + y), (x0 + X, CT + y)], cl, 5, k=.12) for X, y, w_, h_, cl in ((24, 120, 60, 40, 'brick'), (170, 225, 50, 54, 'yellow'), (30, 338, 80, 44, 'teal'), (150, 338, 60, 30, 'orange'))]
    for e in (-1, 1):
        a = clamp(o, 0, 1.2) * 1.85; h0 = CB + e * 119; X = h0 - e * 118 * math.cos(a); dd = 118 * math.sin(a) * .28; P = [(h0, CT + 20), (X, CT + 20 - dd * .4), (X, CT + 344 + dd), (h0, CT + 344)]; inked(c, P, mix('navy', 'teal', .12 + .22 * (a > 1.5)), 7, hard=True)
        if abs(math.cos(a)) > .2: q = lambda u, v: (lerp(P[0][0], P[1][0], u), lerp(lerp(P[0][1], P[1][1], u), lerp(P[3][1], P[2][1], u), v)); poly(c, [q(.18, .1), q(.82, .1), q(.82, .9), q(.18, .9)]); stroke(c, 4.5, 'ink', .7)
        k = (lerp(h0, X, .86), CT + 200); ell(c, *k, 8, 9); fill(c, 'yellow', keep=True); stroke(c, 4)
    c.restore()
def stool(c, t):
    e = t - SLIP; x, a, y = CB, 0, 14
    if e > 0: u = clamp(e / .85); x = lerp(CB, 1560, 1 - (1 - u) ** 2); a = -.12 * math.sin(e * 30) * (1 - u); v = e - .85; a = a if v < 0 else -1.57 * min(1, (v / .3) ** 2) + (.12 * math.exp(-(v - .3) * 7) * abs(math.sin((v - .3) * 16)) if v > .3 else 0); y = 14 + 26 * clamp(v / .3)
    a += .03 * math.sin(t * 40) * (11.6 < t < 11.95) + .06 * math.sin(t * 34) * (13.62 < t < SLIP); c.save(); c.translate(x - 62 * (a < -.3), y); c.rotate(a); c.translate(62 * (a < -.3), 0)
    for d in (-1, 1): [(ln(c, [(d * q, -ST + 20), (d * b, 0)], 19), ln(c, [(d * q, -ST + 20), (d * b, 0)], 11, cl)) for q, b, cl in ((34, 40, mix('yellow', 'brick', .4)), (52, 68, 'yellow'))]
    ln(c, [(-56, -60), (56, -60)], 15); ln(c, [(-56, -60), (56, -60)], 8, 'yellow'); inked(c, [(-78, -ST), (78, -ST), (74, -ST + 26), (-74, -ST + 26)], 'yellow', 7, k=.15); ln(c, [(-66, -ST + 7), (30, -ST + 7)], 5, mix('yellow', 'paper', .7)); c.restore(); return x
LID = [(random.Random(k * 7).uniform(1880, 2380) if k not in (3, 7) else (1700, 2440)[k == 7], k) for k in range(12)]
def lid_pos(k, x1, t):
    r = random.Random(k + 40); t0 = 14.42 + .055 * k; e = t - t0; x0 = CB + r.uniform(-70, 70); y0 = CT + 110 + 100 * (k % 3); y1 = 30 + 13 * (k % 5); v0 = -r.uniform(150, 420); g = 2600; d = (-v0 + math.sqrt(v0 * v0 + 2 * g * (y1 - y0))) / g; sp = r.uniform(-9, 9)
    if e < 0: return None
    if e < d: return lerp(x0, x1 - 30 * (1 if x1 > x0 else -1), e / d), y0 + v0 * e + g * e * e / 2, sp * e, 1, d + t0
    v = e - d; f = clamp(v / .34); return lerp(x1 - 30 * (1 if x1 > x0 else -1), x1, 1 - (1 - f) ** 2), y1 - 34 * math.sin(math.pi * f) * (1 - f * .3), sp * d + 1.2 * f, lerp(1, .42, f), d + t0
def lids(c, t, front):
    for x1, k in LID:
        q = lid_pos(k, x1, t)
        if not q or (k % 5 >= 3) != front and q[3] < .9 or (front and q[3] >= .9): continue
        x, y, a, sy, _ = q; cl = ('orange', 'yellow', 'teal', 'brick', 'paper')[k % 5]; c.save(); c.translate(x, y); c.scale(1, sy); c.rotate(a)
        if k % 3 == 0: inked(c, [(-44, -30), (44, -30), (44, 30), (-44, 30)], cl, 6, k=.12); c.new_path(); c.rectangle(-30, -17, 60, 34); stroke(c, 4, 'ink', .45)
        elif k % 3 == 1: ell(c, 0, 0, 44, 44); fill(c, 'ink'); ell(c, 0, 0, 38, 38); fill(c, cl); ell(c, 0, 0, 25, 25); stroke(c, 4, 'ink', .45); ell(c, -14, -16, 8, 6); fill(c, (1, 1, 1), .7)
        else: inked(c, [(-40, -22), (40, -22), (30, 28), (-30, 28)], cl, 6, k=.15); ln(c, [(-34, -10), (34, -10)], 5, 'paper')
        c.restore()
def cat(c, t):
    x, y = 1370, SEAM - 128; b = math.sin(t * 2.1); up = seg(t, 9.4, 9.55) * (1 - seg(t, 10.9, 11.2)); inked(c, [(x - 66, y), (x - 60, y - 40 - 3 * b), (x - 10, y - 62 - 4 * b), (x + 44, y - 44), (x + 62, y)], mix('ink', 'navy', .3), 6, k=.42); c.save(); c.translate(x + 36, y - 34 - 22 * up); c.rotate(.12 * (1 - up)); inked(c, [(-34, 6), (-32, -22), (-28, -48), (-10, -32), (10, -32), (28, -48), (32, -22), (34, 6), (0, 24)], mix('ink', 'navy', .3), 6, k=.18); [(ell(c, e * 13, -8, 8, 9 * up + .1), fill(c, 'yellow'), ell(c, e * 13, -8, 3, 7 * up), fill(c, 'ink')) if up > .1 else (c.new_path(), c.arc(e * 13, -11, 7, .3, 2.8), stroke(c, 3.5, 'yellow')) for e in (-1, 1)]; poly(c, [(-4, 3), (4, 3), (0, 7)]); fill(c, 'orange'); c.restore()
    c.new_path(); c.move_to(x - 58, y - 6); c.curve_to(x - 100, y + 6, x - 92, y + 40 + 6 * b, x - 64, y + 34); stroke(c, 17); 

# ============================================================ where everybody is
mom_x = lambda t: glide(t, [(0, 335), (2.4, 335), (3.1, 565), (4.92, 565), (5.32, 300), (5.55, 300), (7.2, 805), (10.05, 805), (11.5, 1960), (11.52, 1960), (11.78, CB), (DROP, CB), (DROP + .2, SIT)])
def mom_y(t): return 8 - ST * seg(t, 11.52, 11.76) - 46 * math.sin(math.pi * clamp((t - 11.52) / .26)) if t < DROP else 8 - ST * (1 - clamp((t - DROP) / .2) ** 2)
kid_x = lambda t: glide(t, [(0, RACK + 66), (.88, RACK + 66), (1.08, RACK), (2.4, RACK), (2.95, CL), (5.5, CL), (5.85, 190), (6.85, 955), (7.08, TR), (9.95, TR + 60), (10.72, 1600), (10.95, 1600), (11.45, FR), (JUMP, FR), (16.1, 1895), (17.25, 1895), (17.5, 1950), (18.35, 1950), (18.7, 1905), (21.1, 1905), (21.35, 1956), (25.25, 1956), (25.45, 1930), (T, 1700)])
def kid_y(t):
    if t < 2.75: return 14
    if t < 5.5: return lerp(14, SEAM - 4, seg(t, 2.7, 2.95))
    if t < 6.85: return lerp(SEAM - 4, 40, seg(t, 5.5, 5.9))
    if t < 7.12: return lerp(40, SEAM + 20, seg(t, 6.85, 7.08)) - 90 * math.sin(math.pi * clamp((t - 6.85) / .27))
    if t < 10.0: return SEAM - 128 + 190 * (1 - spring(t - POPT, .3, .5)) if t > POPT else SEAM + 60
    if t < 10.95: return lerp(SEAM - 128, 30, seg(t, 10.0, 10.42)) - 70 * math.sin(math.pi * clamp((t - 10.0) / .42)) * (t < 10.42)
    if t < JUMP: u = clamp((t - 10.95) / .5); return lerp(30, -467, ease(u)) - 40 * abs(math.sin(u * 3 * math.pi)) * (u < 1)
    if t < 16.1: u = (t - JUMP) / .38; return lerp(-467, 18, u * u) - 130 * math.sin(math.pi * min(1, u)) * (1 - u * .4) if u < 1 else 18
    return 18
POPT = 8.36
dad_x = lambda t: glide(t, [(21.1, 1130), (22.7, 1585), (24.98, 1585), (T, 1170)])
WM, WK, WD = Walker(mom_x, T, MOM['cyc']), Walker(kid_x, T, 118), Walker(dad_x, T, DAD['cyc'])
R_ = dict(lx=-46, ly=96, rx=46, ry=96, lg=.55, rg=.55)                        # relaxed arms (mom)
MK = Track({**BASE, **R_, 'yaw': -.75, 'open': 1.05, 'brow': 1, 'bh': -.5, 'px': -.6, 'mw': .34, 'ms': -.5, 'lean': -.17, 'lx': -165, 'ly': -28, 'lg': .75, 'rx': 62, 'ry': 22, 'rg': .5}, [
    (.4, dict(lx=-178, ly=-52), .16), (.6, dict(lx=-160, ly=-22), .16), (.95, dict(lean=-.05, open=.5), .3),
    (1.16, dict(yaw=-.9, lean=-.42, bend=-.3, crouch=.2, lx=-150, ly=60, rx=-60, ry=70, px=-.5, py=.5, brow=0, open=.9), .24), (1.56, dict(lean=-.02, bend=0, crouch=0, lx=-175, ly=20, rx=-90, ry=20, py=0), .24), (1.86, dict(yaw=.1, lx=-34, ly=36, rx=34, ry=36, lg=.05, rg=.05, open=.08, ms=.8, mw=.36, tilt=-.1, bh=.5, lean=.04), .26), (2.02, dict(lx=-14, rx=14, ly=20, ry=48), .1), (2.14, dict(ly=48, ry=20), .1), (2.26, dict(ly=20, ry=48), .1),
    (2.38, dict(yaw=.85, tilt=0, open=.5, px=.4, lean=.06, lx=-40, ly=92, rx=50, ry=92, lg=.6, rg=.6), .22), (3.12, dict(lean=0, open=1), .3), (3.34, dict(px=-.9, yaw=.5), .2), (3.46, dict(yaw=-.7, open=1.45, brow=-.5, bh=1.1, ms=-.4, mw=.16, sq=.09, lx=-96, ly=-20, rx=96, ry=-20, lg=0, rg=0, px=-.6, lean=.14), .2, .45), (3.75, dict(sq=0), .2),
    (4.22, dict(lx=-128, ly=-104, rx=128, ry=-104, mw=.4, brow=.7, open=1.25, lean=-.1, ms=-.6), .2, .5), (4.88, dict(yaw=-.9, lean=-.16, lx=-60, ly=70, rx=30, ry=80, lg=.9, rg=.9, open=.75, brow=1, bh=-.3, mw=.24, ms=-.7), .24), (5.24, dict(lx=-150, ly=-40, rx=-110, ry=-50, lean=-.2, lg=.3, rg=.3), .18), (5.5, dict(yaw=.95, lean=.02, lx=60, ly=-90, rx=100, ry=-90, px=.3), .24),
    (7.18, dict(yaw=.8, lx=130, ly=-84, rx=160, ry=-90, lean=.24, py=-.2), .22), (7.62, dict(lx=60, ly=10, rx=90, ry=0, lean=.05), .2), (7.72, dict(yaw=.05, lx=-34, ly=36, rx=34, ry=36, lg=.05, rg=.05, open=.08, ms=.8, mw=.34, tilt=.1, bh=.5, lean=0, brow=0), .24), (7.92, dict(lx=-14, rx=14, ly=20, ry=48), .1), (8.04, dict(ly=48, ry=20), .1), (8.16, dict(ly=30, ry=30), .1),
    (8.48, dict(yaw=.75, open=1.5, tilt=0, brow=-.5, bh=1.1, ms=-.4, mw=.15, sq=.1, lx=-100, ly=-20, rx=100, ry=-20, lg=0, rg=0, px=.6, py=-.2, lean=-.16), .2, .45), (8.8, dict(sq=0), .2), (9.32, dict(lx=-128, ly=-116, rx=128, ry=-116, mw=.44, brow=.8, open=1.3, lean=.1, ms=-.6), .18, .5), (9.82, dict(lx=150, ly=-120, rx=190, ry=-150, lg=.3, rg=.3, lean=.22, open=.75, brow=1, bh=-.3, mw=.24, ms=-.7), .16), (10.02, dict(yaw=.95, lean=.08, lx=60, ly=-90, rx=100, ry=-90, px=.3, py=0), .2),
    (11.76, dict(yaw=.0, lean=0, lx=-66, ly=-205, rx=66, ry=-205, lg=.35, rg=.35, py=-.9, px=0, ms=0, brow=.5, sq=.05), .26), (12.26, dict(lx=-62, ly=40, rx=62, ry=40, lg=.4, rg=.4, yaw=-.05, py=0, open=.45, ms=.85, mw=.36, tilt=.1, brow=-.3, bh=.6, sq=0), .28), (12.92, dict(px=-.95, open=.8, tilt=0), .16), (13.1, dict(yaw=-.7, open=1.5, brow=-.6, bh=1.1, ms=-.3, mw=.13, lx=-70, ly=66, rx=70, ry=66, lg=0, rg=0, lean=.08), .34),
    (13.56, dict(yaw=-.5, lx=-70, ly=-190, rx=20, ry=-205, lg=.8, rg=.8, open=1, brow=1, bh=-.4, mw=.42, ms=-.7, lean=-.08), .14), (SLIP, dict(yaw=0, open=1.5, brow=-1, bh=1, mw=.4, lean=.0, px=0, py=.8), .14), (DROP, dict(crouch=.86, fw=62, lx=-104, ly=112, rx=104, ry=112, lg=.1, rg=.1, py=-.5, open=1.4, mw=.16, sq=-.12, px=0), .16, .4), (15.12, dict(sq=0), .16, .35), (BONK, dict(open=.05, sq=-.14, ms=-.7, mw=.3, tilt=.12, brow=-.8), .1, .4), (15.62, dict(sq=0, tilt=-.06), .22, .3), (16.0, dict(open=.45, tilt=0, ms=-.5, brow=0, bh=0, px=-.5), .3),
    (17.45, dict(py=-.9, px=-.2, open=1), .2), (18.2, dict(open=.4, py=0, px=-.6), .3), (19.15, dict(open=1.05, yaw=-.35, px=-.9, py=.2, ms=0, bh=.3), .25), (20.2, dict(bh=.8, open=1.25), .2), (20.5, dict(yaw=-.12, open=.42, ms=.95, mw=.4, brow=.55, bh=.1, px=-.7, py=0, tilt=-.09, lx=-20, ly=30, rx=20, ry=34, lg=.8, rg=.8), .5, .9), (21.45, dict(lean=.12, open=.75, brow=-.3, ms=.6, yaw=-.4, px=-.6, py=.4, lx=-96, ly=80, rx=96, ry=104), .3), (22.05, dict(lx=-60, ly=-130, lg=.7), .2), (22.32, dict(lx=-128, ly=-70), .22), (22.6, dict(lx=-112, ly=96, lg=.3, open=.9), .25),
    (23.3, dict(px=-1, py=-.6, open=1.2, bh=.8, ms=0, mw=.18), .2), (23.7, dict(open=1.45, mw=.14, ms=-.4), .2), (24.36, dict(lx=-138, ly=-84, rx=112, ry=-120, lg=.05, rg=.05, mw=.44, brow=1, open=1.2, lean=-.1, sq=.08), .16, .45), (24.6, dict(sq=0), .2), (25.0, dict(lx=-104, ly=110, rx=60, ry=-120, rg=.3, open=.3, ms=-.7, mw=.28, brow=-.2, tilt=.14, lean=0), .35)])
KR = dict(lx=-52, ly=62, rx=52, ry=62, lg=.55, rg=.55); SN = dict(yaw=.9, lean=.34, bend=.2, crouch=.2, lx=48, ly=-6, rx=84, ry=-20, lg=.75, rg=.75, open=.6, ms=.9, mw=.4, brow=.4, px=.5)
KK = Track({**BASE, **KR, 'yaw': .7, 'lean': .3, 'open': 1.1, 'px': .7, 'ms': .8, 'mw': .34, 'rx': 40, 'ry': 10, 'bh': .4}, [
    (.12, dict(open=1.4, ms=-.5, mw=.14, bh=1, lean=.18), .18), (.86, dict(lean=-.1, crouch=.35, open=.12, tilt=0), .18), (1.3, dict(open=.6, ms=.8), .3), (2.3, SN, .22), (2.95, dict(lean=0, bend=0, crouch=0, yaw=.3), .2),
    (3.28, dict(lx=-64, ly=-196, rx=64, ry=-196, lg=.3, rg=.3, open=.08, ms=1, mw=.46, yaw=.35, brow=-.3, bh=.6, sq=.08), .24, .45), (3.6, dict(sq=0), .2), (4.24, dict(lx=-54, ly=6, rx=62, ry=6, open=1.15, px=.8, ms=.6, mw=.3), .25), (5.28, dict(open=1.35, lx=20, ly=-20, rx=80, ry=-30, lg=0, rg=0), .16), (5.5, SN, .2), (6.84, dict(lx=60, ly=-60, rx=100, ry=-70, lg=0, rg=0), .15),
    (POPT - .1, dict(yaw=-.45, lean=0, bend=0, crouch=0, lx=-66, ly=-196, rx=66, ry=-196, lg=.3, rg=.3, open=.08, ms=1, mw=.46, px=-.7, brow=-.3, bh=.6, tilt=.1), .1), (8.95, dict(tilt=-.12), .3), (9.32, dict(open=1.2, ms=.5, tilt=0), .2), (9.98, SN, .18), (10.78, dict(rx=100, ry=-90, lg=.2, rg=.2, lean=.05, crouch=0), .16), (10.98, dict(lx=30, ly=-130, rx=70, ry=-60, yaw=.6), .12), (11.12, dict(ly=-60, ry=-130), .12), (11.28, dict(ly=-130, ry=-60), .12),
    (11.42, dict(yaw=.35, lean=0, bend=0, crouch=.42, fw=8, lx=-58, ly=70, rx=60, ry=70, lg=.8, rg=.8, open=1, px=.8, ms=.7, mw=.34, tilt=.12), .26), (12.4, dict(tilt=-.1), .4), (12.92, dict(rx=112, ry=-92, rg=0, open=.08, ms=1, tilt=.14, lx=-60, ly=70), .22, .5), (13.08, dict(rx=84, ry=-100), .1), (13.2, dict(rx=116, ry=-88), .1), (13.32, dict(rx=86, ry=-100), .1), (13.44, dict(rx=112, ry=-90), .1),
    (13.56, dict(lean=.26, rx=170, ry=-170, lx=120, ly=-160, lg=.3, rg=.3, open=1, brow=1, bh=-.4, ms=-.7, mw=.42, yaw=.8, tilt=0), .14), (SLIP, dict(lean=-.12, lx=-86, ly=-70, rx=86, ry=-70, lg=0, rg=0, open=1.5, brow=-.8, bh=1, mw=.15, ms=-.2, py=.3), .2, .45), (JUMP - .14, dict(lean=.3, crouch=.5, fw=0, lx=-60, ly=20, rx=60, ry=20), .14), (JUMP, dict(crouch=0, lean=.2, lx=-90, ly=-110, rx=100, ry=-110, mw=.36), .14), (16.08, dict(crouch=.5, lean=.12, sq=-.12, lx=-88, ly=30, rx=88, ry=30, py=0), .12), (16.24, dict(crouch=0, sq=0, lean=0, yaw=-.8, px=-.8, lx=-78, ly=8, rx=78, ry=8, mw=.2, ms=-.3, open=1.3), .26),
    (16.62, dict(yaw=.85, px=.8), .2), (16.98, dict(yaw=-.2, px=0, py=.9, lean=.14, tilt=.16), .22), (17.25, dict(yaw=.9, px=.5, py=-.5, lean=.1, tilt=0, open=1, bh=.2), .2), (17.45, dict(lx=100, ly=-170, rx=150, ry=-165, lg=.5, rg=.5, sq=.08), .2), (17.62, dict(ly=-205, ry=-200, py=.1, lean=.2), .2), (18.12, dict(ly=-170, ry=-165, open=.6, ms=-.5, brow=-.3), .16), (18.34, dict(yaw=-.85, lean=-.08, sq=0, lx=-52, ly=62, rx=52, ry=62, py=0, px=-.5, open=.95), .22),
    (18.72, dict(lx=-110, ly=-60, lg=.4), .2), (19.05, dict(lean=-.24, lx=-108, ly=40, py=.6, open=1.25, bh=.6), .22), (19.3, dict(open=.38, ms=-1, mw=.42, brow=-.7, lean=.16, yaw=-.55, lx=-88, ly=-46, rx=84, ry=-60, lg=0, rg=0, tilt=.12, py=.5, blush=.3), .22, .45), (19.95, dict(lean=-.1, lx=-112, ly=24, rx=-60, ry=20, lg=.2, rg=.2, tilt=0), .2), (20.12, dict(lx=-120, ly=-26, rx=-70, ry=-20), .14), (20.35, dict(yaw=-.2, lean=0, lx=-24, ly=30, rx=24, ry=52, lg=.1, rg=.1, open=.5, ms=.2, mw=.3, brow=0, blush=0, py=0), .25), (20.48, dict(ly=52, ry=30), .12), (20.62, dict(ly=30, ry=52), .12), (20.76, dict(lx=-52, ly=62, rx=52, ry=62, ms=-.8, open=.45, brow=-.6, tilt=-.08), .4),
    (21.05, dict(yaw=.5), .2), (21.24, dict(crouch=.8, fw=22, lx=-46, ly=58, rx=46, ry=60, lean=.0, sq=-.1), .22), (21.44, dict(sq=0, lean=.1, tilt=.24, open=.08, yaw=.25, ms=-.5), .34), (22.42, dict(tilt=.1, open=1, px=.4, py=-.8, ms=.35, mw=.26, brow=-.4), .25), (22.9, dict(yaw=-.7, px=-.8, py=-.2, tilt=0, lean=0), .3), (23.3, dict(open=1.4, bh=1, mw=.15, ms=-.2, py=-.7), .2), (24.36, dict(lx=-104, ly=-92, rx=74, ry=20, lg=0, rg=0, mw=.46, brow=1, open=1.2, sq=.1, ms=-.6, lean=-.12), .16, .45), (24.62, dict(sq=0), .2),
    (25.02, dict(open=.6, ms=0, mw=.3, brow=0, lx=-46, ly=58, rx=46, ry=60, lg=.6, rg=.6), .2), (25.22, {**SN, 'yaw': -.9, 'lean': -.34, 'bend': -.2, 'lx': -84, 'rx': -48, 'px': -.5, 'fw': 0, 'crouch': .2}, .24)])
DK = Track({**BASE, 'lx': -86, 'ly': 130, 'rx': 60, 'ry': 130, 'yaw': .85, 'open': .1, 'ms': .4, 'mw': .1, 'mo': .16, 'bh': .5}, [
    (22.62, dict(open=1.05, mo=0, mw=.32, ms=.7, px=.6), .2), (22.72, dict(rx=130, ry=-20, rg=.6), .22), (22.98, dict(lean=.3, crouch=.28, rx=112, ry=130, lx=40, ly=150, py=.8, rg=.2, lg=.3), .22), (23.24, dict(lean=0, crouch=0, yaw=.25, lx=-66, ly=-232, rx=66, ry=-232, lg=.3, rg=.3, open=1.25, py=-.9, px=0, bh=1, sq=.08), .24, .45), (23.5, dict(sq=0, open=.08, ms=1, mw=.4, py=0, tilt=-.08), .24), (23.9, dict(tilt=.1), .3),
    (24.44, dict(open=1.35, yaw=.75, px=.8, ms=0, mw=.16, tilt=0, lean=-.1, bh=1), .16), (24.8, dict(open=1), .2), (24.96, dict(yaw=-.95, lx=-104, ly=-120, rx=-60, ry=-118, lean=-.05, open=.4, ms=.9, mw=.34, px=-.4), .26)])
def fin(P, who, t, W_, sw=1.0):
    ft, w, bob, sg, v = W_(t); p = dict(P); p['mo'] = max(p['mo'], talk(who, t) * .62); p['ms'] = lerp(p['ms'], .1, .5 * clamp(talk(who, t))) if who != 'KID' or p['ms'] < .9 else p['ms']; p['dy'] += (6 * bob - 3 * w) * (1 if who != 'KID' else .8); p['lean'] += .00012 * v * (1 - .3 * w); p['crouch'] += .035 * w; p['sq'] += .007 * math.sin(t * 2.3 + ord(who[0])) * (1 - w)          # breathing
    if sw and p['ly'] > 45: p['lx'] += 46 * sg * sw; p['ly'] -= 10 * abs(sg) * sw
    if sw and p['ry'] > 45: p['rx'] -= 46 * sg * sw; p['ry'] -= 10 * abs(sg) * sw
    o = {'MOM': 0, 'KID': 1.3, 'DAD': 2.2}[who]; b = (t + o) % 2.9
    if b < .13 and .5 < p['open'] < 1.3: p['open'] *= abs(b / .065 - 1)                    # blink
    return p, ft
def mom_p(t):
    p, ft = fin(MK(t), 'MOM', t, WM)
    if SLIP < t < DROP: e = t - SLIP; p['flx'] += 40 * math.sin(e * 17); p['fly'] -= 26 + 22 * math.sin(e * 17); p['frx'] -= 40 * math.sin(e * 17 + .6); p['fry'] -= 26 - 22 * math.sin(e * 17); p['lean'] += .1 * math.sin(e * 9)
    return p, ft
def kid_p(t):
    p, ft = fin(KK(t), 'KID', t, WK, .8)
    if 11.45 < t < JUMP: q = clamp((t - 11.45) * 4); p['flx'] += 14 * math.sin(t * 5) * q; p['frx'] -= 14 * math.sin(t * 5 + .7) * q; p['fly'] -= 8 * q; p['fry'] -= 8 * q; ft = [(0, 0), (0, 0)]
    if JUMP < t < 16.08: p['fly'] -= 30; p['fry'] -= 46; ft = [(0, 0), (0, 0)]
    if 10.95 < t < 11.45: ft = [(0, -26 * max(0, math.sin(t * 28))), (0, -26 * max(0, -math.sin(t * 28)))]
    if t > POPT and t < 9.9: p['lean'] += .05 * math.sin(t * 9) * (t < 9.3)
    return p, ft
def dad_p(t): return fin(DK(t), 'DAD', t, WD)
def lag(ch, pf, xf, yf, t):
    a = geom(ch, pf(t)[0], xf(t), yf(t))['head']; b = geom(ch, pf(t - .07)[0], xf(t - .07), yf(t - .07))['head']; return (b[0] - a[0]) / 110, (b[1] - a[1]) / 110
def head_of(ch, pf, xf, yf, t): return geom(ch, pf(t)[0], xf(t), yf(t))['head']

def pres(t):
    """x, y, angle, scale, squash, layer"""
    A = lambda a, b, u, h=0: (lerp(a[0], b[0], ease(u)), lerp(a[1], b[1], ease(u)) - h * math.sin(math.pi * clamp(u)))
    mh = lambda: head_of(MOM, mom_p, mom_x, mom_y, t); kh = lambda: head_of(KID, kid_p, kid_x, kid_y, t); carry = lambda: (mh()[0] + 74, mh()[1] + 6 + 3 * math.sin(t * 9)); up = lambda: (kh()[0] + 2, kh()[1] - 170)
    if t < 1.2: g = hands_world(MOM, mom_p(t)[0], mom_x(t), mom_y(t))[1]; return g[0] + 26, g[1] - 26, .05 * math.sin(t * 9), 1, 0, 'hip'
    if t < 1.6: u = (t - 1.2) / .4; return *A((mom_x(t) + 88, -330), (CL + 10, SEAM - 66), u, 60), 0, 1, 0, 'mom'
    if t < 3.28: return CL + 10, SEAM - 66, 0, 1, 0, 'closet'
    if t < 5.36: a = up() if t < 4.2 else A(up(), (kh()[0] + 6, kh()[1] + 142), (t - 4.2) / .25); a = A((CL + 10, SEAM - 66), a, (t - 3.28) / .16) if t < 3.44 else a; return *a, .1 * math.sin(t * 15) * (t < 4.2), 1, 0, 'kid'
    if t < 5.62: return *A((CL + 10, -330), carry(), (t - 5.36) / .26, 40), 0, 1, 0, 'mom'
    if t < 7.24: return *carry(), .03 * math.sin(t * 9), 1, 0, 'mom'
    if t < 7.66: u = (t - 7.24) / .42; return *A(carry(), (TR - 60, -480), u), .3 * u, 1 - .25 * u, 0, 'tree'
    if t < POPT: return None
    if t < 9.92: return *up(), .12 * math.sin(t * 13) * (t < 9.3), 1, 0, 'kid'
    if t < 10.12: return *A((TR + 40, -640), carry(), (t - 9.92) / .2, 30), 0, 1, 0, 'mom'
    if t < 11.76: return *carry(), .04 * math.sin(t * 13), 1, 0, 'mom'
    top = (CB - 8, CT - 72)
    if t < 12.2: return *A(carry(), top, (t - 11.76) / .4, 40), 0, 1, 0, 'mom'
    if t < 13.6: return *top, 0, 1, -.1 * math.exp(-(t - 12.2) * 9) * math.sin((t - 12.2) * 25), 'top'
    if t < SLIP: return top[0] - 14 + 26 * math.sin(t * 31), top[1], .09 * math.sin(t * 31), 1, 0, 'top'
    if t < 15.16: u = seg(t, 14.5, 15.16); return top[0] + 40 * u + 5 * math.sin(t * 40), top[1] - 5 * abs(math.sin(t * 20)), .5 * u * u, 1, 0, 'top'
    if t < BONK: u = (t - 15.16) / (BONK - 15.16); return lerp(top[0] + 40, SIT, u), lerp(top[1], -470, u * u), lerp(.5, 1.5, u), 1, -.12 * u, 'front'
    if t < PLOP: u = (t - BONK) / (PLOP - BONK); return lerp(SIT, FR + 10, u), lerp(-470, -120, u * u) - 330 * math.sin(math.pi * u) * (1 - .25 * u), lerp(1.5, 6.2, u), lerp(1, .82, u), .25 * math.exp(-u * 9), 'front'
    if t < 23.2: return None
    dh = head_of(DAD, dad_p, dad_x, lambda q: 14, t); u_ = (dh[0] + 2, dh[1] - 196)
    if t < 23.46: return *A((FR + 14, -110), u_, (t - 23.2) / .26, 40), 0, lerp(.82, 1, (t - 23.2) / .26), 0, 'dad'
    if t < 25.0: return *u_, .07 * math.sin(t * 9) * (t < 24.4), 1, 0, 'dad'
    return *A(u_, (dh[0] - 78, dh[1] + 6), (t - 25.0) / .24), .03 * math.sin(t * 9), 1, 0, 'dad'
def grip(q, d=60, dy=6): x, y, a, s = q[:4]; return (x - d * s, y + dy), (x + (d - 2) * s, y + dy)

# ============================================================ camera, light, frame
CAMX = [(0, 88), (2.3, 110), (3.3, 330), (4.9, 330), (5.6, 330), (7.2, 900), (8.4, 955), (9.95, 965), (11.55, 1880), (13.4, 1905), (15.1, 1940), (16.2, 1920), (17.4, 1965), (18.8, 1880), (20.2, 1920), (20.9, 2010), (21.8, 1880), (22.9, 1790), (24.9, 1810), (T, 1540)]
CAMZ = [(0, 1.18), (1.1, 1.2), (2.3, 1.14), (3.35, 1.1), (4.35, 1.17), (5.6, 1.1), (7.2, 1.06), (8.5, 1.14), (9.4, 1.18), (10.1, 1.08), (11.5, .98), (13.1, 1.09), (14.2, 1.0), (15.8, 1.02), (17.4, 1.2), (18.8, 1.16), (19.6, 1.3), (20.3, 1.28), (21.0, 1.5), (21.9, 1.24), (23.0, 1.1), (24.5, 1.16), (T, 1.04)]
HITS = ((.02, .5), (4.27, .5), (9.37, .6), (13.64, .5), (SLIP, .6), (DROP + .2, 1.2), (BONK, 1), (SLAM, .7), (20.25, .7), (24.42, .8))
def camera(t):
    z = 1.08 * spline(t, CAMZ); q = sum(a * math.exp(-(t - t0) * 7) for t0, a in HITS if t >= t0); z *= 1 + .018 * q; y = -500 / z - 330 * seg(t, 11.4, 12.2) * (1 - seg(t, 14.7, 15.3)) * .25; return Cam(spline(t, CAMX) + 5 * math.sin(t * .7), y, z, 9 * q * math.sin(t * 53), 9 * q * math.sin(t * 44 + 1))
_H = {}
def fgs():
    """out-of-focus things right in front of the lens"""
    if 'fg' in _H: return _H['fg']
    L = []
    def mk(w, h, fn, b=11):
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); c = cairo.Context(s); fn(c); s.flush(); a = np.ndarray((h, s.get_stride() // 4, 4), np.uint8, s.get_data())[:, :w].astype(np.float32); return cv2.GaussianBlur(a, (0, 0), b)
    def plant(c):
        c.translate(300, 520); r = random.Random(1)
        for k in range(13): a = -2.9 + k * .22; c.save(); c.rotate(a); c.scale(1, .5); smooth(c, [(30, -20), (180, -62), (330 + 60 * r.random(), 0), (180, 62), (30, 20)]); fill(c, mix('teal', 'ink', .72 + .1 * (k % 2))); c.restore()
    def chair(c): [rect(c, x, 60, 34, 500, mix('brick', 'ink', .72)) for x in (60, 330)]; [rect(c, 60, y, 304, 34, mix('brick', 'ink', .66)) for y in (70, 160, 250)]
    def bulbs(c):
        c.new_path(); c.move_to(0, 40); c.curve_to(250, 190, 450, 190, 700, 40); stroke(c, 9, 'ink'); [(ell(c, 70 + 112 * k, 40 + 110 * math.sin(math.pi * (.1 + .16 * k)) + 26, 20, 27), fill(c, ('yellow', 'orange', 'paper')[k % 3])) for k in range(6)]
    P, Q, B = mk(620, 560, plant), mk(420, 560, chair), mk(700, 260, bulbs, 9); L = [(P, -330, 1500, 1.5), (P, 760, 1540, 1.5), (Q, 1400, 1520, 1.5), (P, 2500, 1510, 1.5), (B, 60, -40, 1.32), (B, 1010, -50, 1.32), (B, 1840, -40, 1.32)]; _H['fg'] = L; return L
def put_fg(out, cam):
    for A, x, y, k in fgs():
        h, w = A.shape[:2]; X = int(W / 2 + (x - cam.cx) * cam.z * k - w / 2); Y = int(y + cam.sy); x0, x1, y0, y1 = max(0, X), min(W, X + w), max(0, Y), min(H, Y + h)
        if x1 > x0 and y1 > y0: S = A[y0 - Y:y1 - Y, x0 - X:x1 - X]; R = out[y0:y1, x0:x1]; R[:] = R * (1 - S[..., 3:] / 255) + S[..., :3]
def fx(c, t):
    """little ink accents: surprise lines, dust, stars, sparkle"""
    def rays(t0, x, y, r0, r1, n=9, cl='yellow', d=.32, a0=-2.9, a1=-.24):
        u = (t - t0) / d
        if 0 < u < 1:
            for k in range(n): a = lerp(a0, a1, k / (n - 1)); p0 = lerp(r0, r1, ease(u)); p1 = lerp(r0, r1, ease(min(1, u * 1.7))) + 10; [ln(c, [(x + p0 * math.cos(a), y + p0 * math.sin(a)), (x + p1 * math.cos(a), y + p1 * math.sin(a))], w * (1 - u * .6), q) for w, q in ((17, 'ink'), (9, cl))]
    def dust(t0, x, y, n=9, s=1, d=.6):
        u = (t - t0) / d
        if 0 < u < 1:
            for k in range(n): r = random.Random(k + int(t0 * 10)); a = -math.pi * r.random(); q = 120 * s * (1 - (1 - u) ** 2) * r.uniform(.5, 1.2); R = 30 * s * r.uniform(.5, 1) * (1 - u); ell(c, x + q * 1.6 * math.cos(a), y + q * .5 * math.sin(a), R + 3, R + 3); fill(c, 'ink', .7 * (1 - u)); ell(c, x + q * 1.6 * math.cos(a), y + q * .5 * math.sin(a), R, R); fill(c, 'paper', .95)
    rays(3.46, 565, -470, 120, 200); rays(8.48, 805, -470, 120, 200); rays(3.32, CL, -560, 130, 210, 7); rays(POPT + .02, TR + 40, -560, 190, 270, 9); rays(13.1, CB, -650, 120, 190); rays(BONK, SIT, -420, 60, 200, 10, 'orange', .3, -3.3, .16); rays(23.5, 1585, -640, 130, 210)
    dust(6.86, 955, 40, 6, .7); dust(SLIP, CB, 14, 9, 1); dust(DROP + .18, SIT, 26, 14, 1.4); dust(16.08, 1895, 24, 8, .8); dust(14.95, 1560, 24, 8, .9); dust(21.4, 1956, 24, 6, .6); dust(PLOP, FR, -120, 5, .5, .4)
    if BONK + .1 < t < 17.2:                                                    # stars around Mom's head
        for k in range(4): a = t * 5 + k * 1.57; q = clamp((17.2 - t) * 3) * clamp((t - BONK - .1) * 6); x, y = SIT + 104 * math.cos(a), -372 + 24 * math.sin(a); c.save(); c.translate(x, y); c.scale(q, q); c.rotate(a); P = [((19 if j % 2 == 0 else 8.5) * math.cos(j * math.pi / 5), (19 if j % 2 == 0 else 8.5) * math.sin(j * math.pi / 5)) for j in range(10)]; inked(c, P, 'yellow', 6, hard=True); c.restore()
    if 20.62 < t < 21.2: u = (t - 20.62) / .58; x, y = SIT + 14, -236; [ln(c, [(x - q * math.cos(a), y - q * math.sin(a)), (x + q * math.cos(a), y + q * math.sin(a))], 7 * math.sin(math.pi * u), (1, 1, 1)) for a, q in ((0, 34 * math.sin(math.pi * u)), (1.57, 34 * math.sin(math.pi * u)))]    # tooth glint
    if 20.95 > t > 19.4 and 0: pass
    if 21.6 < t < 22.75: [(c.save(), c.translate(1180 + 0, 0), c.restore()) for _ in (0,)]
    if 21.3 < t < 22.75:                                                       # whistled notes
        for k in range(4):
            u = (t - 21.3 - .34 * k) / .9
            if 0 < u < 1: x = dad_x(21.3 + .34 * k) + 90 + 60 * u; y = -430 - 120 * u + 12 * math.sin(u * 9); a = math.sin(math.pi * u); [(ell(c, x, y, 12 + q, 9 + q, -.3), fill(c, cl, a), ln(c, [(x + 10, y - 2), (x + 10, y - 44), (x + 26, y - 34)], 5 + 2 * q, cl, a)) for q, cl in ((4, 'ink'), (0, 'yellow'))]
def snow(c, t):
    for i, (x, y, w, h) in enumerate(WINS):
        c.save(); c.rectangle(x, y, w, h); c.clip()
        for k in range(46): r = random.Random(k + 100 * i); z = r.uniform(.5, 1.3); ell(c, x + (r.random() * w + 16 * math.sin(t * .8 + k)) % w, y + (r.random() * h + t * 62 * z) % h, 4.4 * z, 4.4 * z); fill(c, 'paper', .85)
        c.restore(); [(ln(c, q, 15), ln(c, q, 8, mix('paper', 'navy', .18))) for q in ([(x + w / 2, y), (x + w / 2, y + h)], [(x, y + h * .45), (x + w, y + h * .45)])]
def fire(c, t):
    x, y = 690, SEAM - 4; [(ln(c, [(x - 62, y - 14 - 5 * d), (x + 62, y - 20 + 9 * d)], 28), ln(c, [(x - 62, y - 14 - 5 * d), (x + 62, y - 20 + 9 * d)], 18, 'brick')) for d in (0, 1)]
    for cl, s, o in (('orange', 1, 0), ('yellow', .66, 1), ('paper', .34, 2)):
        P = [(-66 * s, 0)]
        for k in range(5): u = -56 + 28 * k; hh = (150 - 1.1 * abs(u)) * s * (1 + .22 * math.sin(t * 9 + k * 2.1 + o) + .12 * math.sin(t * 17 + k)); P += [((u - 6) * s, -hh * .45), ((u + 9 * math.sin(t * 7 + k + o)) * s, -hh)]
        P += [(66 * s, 0)]; smooth(c, [(x + a, y - 16 + b) for a, b in P], k=.34); fill(c, cl, .96)
BG = None
def render_t(t):
    global BG
    if BG is None: BG = house()
    cam = camera(t); z = cam.z; x0, y0 = cam.cx - (W / 2 + cam.sx) / z, cam.cy - (H / 2 + cam.sy) / z; k = SC / z; M_ = np.float32([[k, 0, (x0 - X0) * SC], [0, k, (y0 - TOP + 60) * SC]]); out = cv2.warpAffine(BG, M_, (W, H), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE).astype(np.float32); vis = lambda a, b: b > cam.cx - 620 / z and a < cam.cx + 620 / z
    def lay(fn, a, b, c_, d, **kw):
        if vis(a, c_): L = Layer(cam, a, b, c_, d); fn(L.c); L.paint(out, **kw)
    prop = dict(rim=.28, shade=.22, lit=.97)
    lay(lambda c: snow(c, t), 860, -1020, 2600, -430, rim=0, shade=0, lit=.8)
    if vis(500, 900): lay(lambda c: fire(c, t), 590, -330, 790, -60, rim=0, shade=0, lit=1.1); f = 1 + .1 * math.sin(t * 11) + .06 * math.sin(t * 23); glow(out, cam, 690, SEAM - 80, 430 * f, 'orange', .5); glow(out, cam, 690, 10, 380 * f, 'orange', .22)
    for i, x in enumerate(LAMPS): glow(out, cam, x, TOP + 268, 420, (1, .82, .5), .5)
    for x_, y_, w_, n_ in ((-240, -1180, 710, 2), (500, -1210, 970, 3), (1500, -1210, 1240, 4)):              # fairy lights in the garlands
        for i in range(n_ * 5):
            u = (i + .5) / (n_ * 5); X = x_ + w_ * u; Y = y_ + 74 * math.sin(math.pi * ((u * n_) % 1)); on = .5 + .5 * math.sin(t * 2.6 + i * 1.9); glow(out, cam, X, Y, 50, ('yellow', 'orange', 'paper')[i % 3], .25 + .5 * on); glow(out, cam, X, Y, 10, (1, .97, .85), .6 + .4 * on)
    if vis(1240, 1500): lay(lambda c: cat(c, t), 1240, -330, 1480, -60, **prop)
    # people
    mp, mf = mom_p(t); kp, kf = kid_p(t); mx, my = mom_x(t), mom_y(t); kx, ky = kid_x(t), kid_y(t); P = pres(t); who = P[5] if P else ''; hold = lambda w: dict(zip('lr', grip(P))) if who == w else {}
    def shadow(x, y, w, a=.5):
        soft_shadow(out, cam, x + 14, y + 4, w * 1.7, w * .42, a); soft_shadow(out, cam, x + w * 1.5, y + 14, w * 3.2, w * .5, a * .42)
    lit = lambda x: dict(ldir=(-.55 if abs(x - 130) > 300 or x > 130 else -.8, -1), lit=1.03)
    def d_kid(hat=None):
        g = hold('kid'); kw = {}
        if 13.6 < t < SLIP and P: kw['r'] = grip(P)[0]
        if 17.5 < t < 18.3: q = col_pos(t); kw = dict(l=(q[0] - 84, q[1] + 4), r=(q[0] + 10, q[1] + 16)) if t > 17.56 else {}
        lay(lambda c: (draw_char(c, KID, kp, kx, ky, kf, lag(KID, kid_p, kid_x, kid_y, t), hat=hat, hold={**g, **kw}, back=who == 'kid' and (t < 4.24 or t > 7) or 17.4 < t < 18.36), present(c, *P[:5]) if who == 'kid' and t < 4.3 or who == 'kid' and t > 7 else None), kx - 300, ky - 620, kx + 300, ky + 120, **lit(kx))
        if who == 'kid' and 4.3 <= t < 7: lay(lambda c: (present(c, *P[:5]), [hand(c, q, .3 if i else 2.8, .6, .95, -1 if i else 1) for i, q in enumerate(grip(P, 64, 10))]), kx - 160, ky - 420, kx + 160, ky, **lit(kx))
    def d_mom():
        g = {}
        if who == 'mom' and t > 1.5: g = dict(zip('lr', grip(P, 58, 14)))
        if who == 'mom' and t <= 1.6: g = dict(zip('lr', grip(P, 58, 0)))
        if 13.6 < t < SLIP and P: g = dict(l=(P[0] + 6, P[1] + 46), r=(P[0] + 66, P[1] + 10))
        if SLIP <= t < DROP: g = dict(l=(CB - 86, CT - 8), r=(CB + 86, CT - 8))
        if 22.16 < t < 22.5: q = col_pos(t); g = dict(l=(q[0] + 60, q[1] - 14))
        y_ = my + (24 * clamp((t - SLIP) * 9) if SLIP < t < DROP else 0); hat = None
        def body(c):
            if who == 'hip': present(c, *P[:5])
            draw_char(c, MOM, mp, mx, y_, mf, lag(MOM, mom_p, mom_x, mom_y, t), mid=(lambda c: present(c, *P[:5])) if who == 'mom' and t > 1.2 else None, hold=g)
            if who == 'hip': h_ = hands_world(MOM, mp, mx, my)[1]; hand(c, (h_[0] + 40, h_[1] + 22), -2.6, .5, .95, -1)
        lay(body, mx - 330, my - 760, mx + 330, my + 120, **lit(mx))
    # ---- closet
    if vis(-60, 420):
        if who == 'closet': lay(lambda c: present(c, *P[:5]), 0, -330, 260, -40, lit=.62, rim=.1)
        if 2.8 <= t < 5.6: soft_shadow(out, cam, kx, ky, 90, 24, .5); d_kid()
        if closet_open(t) > .02 and t > 3: glow(out, cam, CL, -420, 260, (1, .85, .55), .12)
        lay(lambda c: closet_door(c, t), -20, SEAM - 700, 420, 70, **prop)
    # ---- tree
    if vis(720, 1420):
        if 7.02 <= t < POPT: pass
        soft_shadow(out, cam, TR + 10, SEAM + 76, 230, 40, .6); lay(lambda c: tree(c, t), 700, -960, 1420, 40, rim=.2, shade=.3)
        if who == 'tree': lay(lambda c: present(c, *P[:5]), P[0] - 160, P[1] - 170, P[0] + 160, P[1] + 170, **prop)
        if POPT <= t < 9.98:
            d_kid(); J = [(-320, 60)] + [(-300 + 50 * k, -318 - (34 if k % 2 else 0) - 60 * (1 - abs(k - 6.5) / 6.5)) for k in range(14)] + [(350, 60)]; lay(lambda c: tree(c, t, J), 700, -520, 1420, 60, rim=.12, shade=.2)
        tree_lights(out, cam, t)
    if vis(1440, 2200): lay(lambda c: fridge(c, t), 1430, FT - 60, 1900, 90, **prop); lay(lambda c: cabinet(c, t), 1790, CT - 80, 2330, 80, **prop)
    o = fr_open(t)
    if o > .05: glow(out, cam, FR, -290, 420, (1, .95, .75), .42 * o); glow(out, cam, FR - 20, 60, 380, (1, .95, .75), .3 * o)
    if who == 'top': lay(lambda c: present(c, *P[:5]), P[0] - 160, P[1] - 170, P[0] + 160, P[1] + 170, **prop)
    # ---- floor level, back to front
    if vis(1440, 2560):
        [soft_shadow(out, cam, q[0], q[1] + 10, 60, 16, .4) for x1, k_ in LID for q in [lid_pos(k_, x1, t)] if q and q[3] < .9]; lay(lambda c: lids(c, t, False), 1640, CT - 200, 2520, 130, **prop)
        sx = CB if t < SLIP else lerp(CB, 1560, 1 - (1 - clamp((t - SLIP) / .85)) ** 2); soft_shadow(out, cam, sx, 16, 120, 26, .5); lay(lambda c: stool(c, t), sx - 260, -260, sx + 260, 90, **prop)
    if t < 2.8: shadow(kx, 14, 62); d_kid()
    if t < 6.5 and vis(-330, 0): shadow(RACK, 26, 60, .4); lay(lambda c: rack(c, t), RACK - 180, -720, RACK + 180, 70, **prop)
    if t > 21: dp, df = dad_p(t); dx = dad_x(t); shadow(dx, 14, 104); lay(lambda c: draw_char(c, DAD, dp, dx, 14, df, lag(DAD, dad_p, dad_x, lambda q: 14, t), hold=hold('dad'), back=23.28 < t < 25.02, mid=(lambda c: present(c, *P[:5])) if who == 'dad' and t > 24.98 else None), dx - 380, -900, dx + 380, 120, **lit(dx)); (lay(lambda c: (present(c, *P[:5]), [hand(c, q, -1.5, .5, 1.25, -1 if i else 1) for i, q in enumerate(grip(P, 64, 22))]), P[0] - 170, P[1] - 170, P[0] + 170, P[1] + 170, **prop) if who == 'dad' and t <= 24.98 else None)
    if t < 11.5 or t > DROP: shadow(mx, 12, 80 if t < DROP else 120, .5 if t < DROP else .55 * clamp((t - DROP) * 6))
    d_mom()
    cp = col_pos(t)
    if cp and not (cp[3]): lay(lambda c: colander(c, *cp[:3], .98), cp[0] - 160, cp[1] - 170, cp[0] + 160, cp[1] + 90, **prop)
    if 5.6 <= t < 7.02 or 9.98 <= t: (shadow(kx, ky if t < 10.95 or t > 16 else 16, 62, .5) if t < 10.95 or t > 15.9 else None); d_kid()
    if cp and cp[3]: lay(lambda c: colander(c, *cp[:3], .98), cp[0] - 160, cp[1] - 170, cp[0] + 160, cp[1] + 90, **prop)
    if who == 'front': lay(lambda c: present(c, *P[:5]), P[0] - 170, P[1] - 170, P[0] + 170, P[1] + 170, **prop)
    if vis(1640, 2520) and t > 14.4: lay(lambda c: lids(c, t, True), 1640, CT - 200, 2520, 130, **prop)
    L = Layer(cam, cam.cx - 700, cam.cy - 1100, cam.cx + 700, cam.cy + 1100); fx(L.c, t); L.paint(out, rim=0, shade=0); put_fg(out, cam); return np.clip(out, 0, 255)
def col_pos(t):
    """the colander: falls on Mom, the kid looks under it, then it moves to the kid"""
    if t < 14.8: return None
    m = head_of(MOM, mom_p, mom_x, mom_y, t); top = (m[0], m[1] - 58, mp_tilt(t))
    if t < DROP + .22: u = (t - 14.8) / .32; return lerp(CB + 20, top[0], u), lerp(CT + 180, top[1], u * u), 5 * (1 - u), 0
    up = spring(t - 17.5, .24, .5) * (1 - seg(t, 18.12, 18.24)) if t > 17.5 else 0
    if t < 22.14: return top[0] - 10 * up, top[1] - 96 * up - 26 * math.exp(-(t - BONK) * 12) * (t > BONK), top[2] - .22 * up, up > .02
    k = head_of(KID, kid_p, kid_x, kid_y, t); q = (k[0], k[1] - 76, geom(KID, kid_p(t)[0], 0, 0)['ha'])
    u = ease((t - 22.14) / .3)
    return lerp(top[0], q[0], u), lerp(top[1], q[1], u) - 70 * math.sin(math.pi * u), lerp(top[2], q[2], u), 1
def mp_tilt(t): return geom(MOM, mom_p(t)[0], 0, 0)['ha']
VIG = None; GR = None
def blur_amt(t): return 7 if SLIP < t < SLIP + .4 or 15.18 < t < 16.08 or DROP < t < DROP + .2 or 5.95 < t < 7.05 or 10.1 < t < 11.4 or 23.2 < t < 23.45 or 2.45 < t < 2.9 else 1
WORDS = False                                                                 # Ashish, 22 Dec: no English words on screen, silent-comedy style
def render(f, subs=True):
    global VIG, GR
    t = f / FPS; n = blur_amt(t); A = render_t(t) if n == 1 else sum(render_t(max(0, t + (i / (n - 1) - .5) * .5 / FPS)) for i in range(n)) / n
    if VIG is None: X, Y = np.meshgrid(np.linspace(-1, 1, W), np.linspace(-1, 1, H)); VIG = (1 - .34 * np.clip(np.hypot(X * .85, Y * .95) - .55, 0, 1) ** 1.4)[..., None].astype(np.float32); GR = np.random.default_rng(5).normal(0, 2.4, (H + 60, W + 60, 1)).astype(np.float32)
    b = cv2.resize(A, (W // 4, H // 4), interpolation=cv2.INTER_AREA); b = cv2.GaussianBlur(np.clip(b - 165, 0, 90).astype(np.float32), (0, 0), 9); A = A + cv2.resize(b, (W, H)) * .5           # bloom
    x = A / 255; x = x * (1 + .13 * (x - .32)) ; x[..., 0] *= .97; x[..., 2] = x[..., 2] * 1.03 + .004; r = random.Random(f // 2); q, p = r.randrange(60), r.randrange(60); A = np.clip(x * 255 * VIG + GR[q:q + H, p:p + W], 0, 255).astype(np.uint8)
    out = np.dstack([A, np.full((H, W, 1), 255, np.uint8)]).copy(); s = cairo.ImageSurface.create_for_data(out, cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
    if subs and WORDS:
        for a, b_, st, sz in SUBS:
            if a <= t < b_: subtitle(c, st, 1492, sz, t - a, b_ - a)
    s.flush(); return out
if __name__ == '__main__':
    m = sys.argv[1]
    if m == 'test': [cv2.imwrite(f'out/k{float(f):05.2f}.png', render(int(round(float(f) * FPS)))[..., :3]) for f in sys.argv[2:]]
    elif m == 'chunk':
        p = subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgra -s 1080x1920 -r {FPS} -i - -c:v libx264 -preset veryfast -crf 17 -pix_fmt yuv420p {sys.argv[2]}'.split(), stdin=subprocess.PIPE); [p.stdin.write(render(f).tobytes()) for f in range(int(sys.argv[3]), int(sys.argv[4]))]; p.stdin.close(); p.wait()
    else:
        house(); n = 8; st = -(-N // n); jobs = [(i, i * st, min(N, (i + 1) * st)) for i in range(n)]; run = []; env = dict(os.environ, CHUNK='1', OMP_NUM_THREADS='1')
        for i, a, b in jobs:
            while sum(q.poll() is None for q in run) >= (os.cpu_count() or 2): __import__('time').sleep(.5)
            run.append(subprocess.Popen([sys.executable, __file__, 'chunk', f'out/_j{i}.mp4', str(a), str(b)], env=env))
        assert all(q.wait() == 0 for q in run); open('out/_j.txt', 'w').writelines(f"file '_j{i}.mp4'\n" for i in range(n)); subprocess.run('ffmpeg -v error -y -f concat -safe 0 -i out/_j.txt -c copy out/_silent3.mp4'.split(), check=True)
