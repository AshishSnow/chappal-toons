"""INK one-shot: "THE FULLEST CUP OF COCOA" (ink_cocoa). ONE continuous take through a winter house: kitchen -> hall -> living room.
The camera follows the mug, the rolling ornament, Mom in the laundry basket, the flying cocoa and the tree star.
Everything is a function of time, so what falls stays fallen. Kitchen = left, Dad's armchair = right."""
import sys, subprocess
from ink import *
import ink
from ink_whisper import key, pick, spline, words
NAME = 'ink_cocoa'; FPS = 24; T = 25.4; N = int(T * FPS)
WALL = 1180; GY = 1275
KS, MS, DS = .66, .66, .70                                 # body scales
DX, TX, BX = 2085, 2345, 1560                              # Dad's chair, tree, where the basket stops
LAUNCH, SPLAT = 17.5, 19.0

# ------------------------------------------------------------ little helpers
def cocoa(c, pts, w=0, sd=1):
    flat(c, pts, 'skin'); flat(c, pts, 'ink', .62)
    if w: [brush(c, pts[i], pts[(i + 1) % len(pts)], w, sd * 40 + i) for i in range(len(pts))]
def blob(x, y, r, sd, n=9, sx=1, sy=1): q = random.Random(sd); return [(x + r * sx * q.uniform(.85, 1.15) * math.cos(a), y + r * sy * q.uniform(.85, 1.15) * math.sin(a)) for a in [k * 2 * math.pi / n for k in range(n)]]
def mallow(c, x, y, s=1, a=0, sd=0): c.save(); c.translate(x, y); c.rotate(a); shape(c, [(-15 * s, -11 * s), (13 * s, -13 * s), (16 * s, 10 * s), (-13 * s, 13 * s)], 'paper', 5, 60 + sd); c.restore()
def slosh(t):
    """(sideways lean, amount) of the cocoa dome"""
    a = key(t, [(0, .55), (2.2, .7), (3.0, 1.5), (3.35, 1.7), (4.4, .6), (5.8, .7), (6.2, 1.5), (7.2, .8), (9.5, .6), (10.5, 1.3), (11.4, .5), (12.5, .35), (15.5, .5)])
    return a * math.sin(t * 8.5), a
def hop(t): return 62 * max(0, math.sin(clamp((t - 5.78) / .5) * math.pi))
def mug(c, t, full=1, lift=0):
    """big mug, bottom centre at (0, 48), cocoa piled up above the rim"""
    if full:
        s, a = slosh(t); L = 30 * s; h = 30 + 10 * a; y = -46 - lift
        if lift > 4: cocoa(c, [(-44, y), (44, y), (40, -40), (-40, -40)], 5, 3)
        P = [(-50, y + 6), (-46 + L * .25, y - h * .45 - 12 * s), (-22 + L * .8, y - h * .95 - 6 * s), (6 + L, y - h * 1.1), (28 + L * .8, y - h * .9 + 8 * s), (47 + L * .25, y - h * .4 + 12 * s), (50, y + 6)]
        cocoa(c, P, 6, 4); mallow(c, -16 + L * .7, y - h * .95 - 8, .9, .3 * s, 1); mallow(c, 18 + L * .8, y - h * .9 - 5 + 5 * s, .85, .5 - .3 * s, 2)
    line(c, [(44, -26), (78, -22), (76, 20), (40, 26)], 17, 5, 'ink', .9); line(c, [(46, -25), (74, -20), (72, 17), (42, 25)], 7, 6, 'yellow', .9)
    shape(c, [(-52, -48), (52, -48), (44, 48), (-44, 48)], 'yellow', 8, 7, [(16, -60), (70, -60), (70, 60), (10, 60)])
    for a in (0, math.pi / 3, 2 * math.pi / 3): brush(c, (-8 - 20 * math.cos(a), 2 - 20 * math.sin(a)), (-8 + 20 * math.cos(a), 2 + 20 * math.sin(a)), 7, 8, 0, 'orange', .9)
def star(c, x, y, r, a): shape(c, [(x + (r if k % 2 == 0 else r * .45) * math.sin(a + k * math.pi / 5), y - (r if k % 2 == 0 else r * .45) * math.cos(a + k * math.pi / 5)) for k in range(10)], 'yellow', 7, 70)
def bow(c, x, y, s=1):
    for e in (-1, 1): shape(c, [(x, y), (x + e * 34 * s, y - 30 * s), (x + e * 46 * s, y + 4 * s), (x + e * 30 * s, y + 24 * s)], 'yellow', 7, 72 + e)
    shape(c, [(x - 11 * s, y - 12 * s), (x + 11 * s, y - 12 * s), (x + 12 * s, y + 11 * s), (x - 12 * s, y + 11 * s)], 'orange', 6, 75)

# ------------------------------------------------------------ set
def win(c, x, t, y0=430, w_=250, h_=440, curtain='brick'):
    box(c, x - 24, y0 - 24, w_ + 48, h_ + 48, 'paper', 11, int(x)); box(c, x, y0, w_, h_, 'navy', 8, int(x) + 1); c.save(); c.rectangle(x, y0, w_, h_); c.clip()
    c.arc(x + w_ * .7, y0 + 90, 38, 0, 7); c.set_source_rgb(*C['paper']); c.fill(); flat(c, [(x, y0 + h_), (x, y0 + h_ * .7), (x + w_ * .4, y0 + h_ * .78), (x + w_, y0 + h_ * .62), (x + w_, y0 + h_)], 'paper')
    for k in range(16): r = random.Random(k + int(x)); c.arc(x + (r.random() * w_ + 14 * math.sin(t * 1.1 + k)) % w_, y0 + (r.random() * h_ + t * 60 * r.uniform(.6, 1.2)) % h_, r.uniform(4, 8), 0, 7); c.set_source_rgb(*C['paper']); c.fill()
    c.restore(); brush(c, (x + w_ / 2, y0), (x + w_ / 2, y0 + h_), 11, 3, 0, 'ink', .8); brush(c, (x, y0 + h_ * .45), (x + w_, y0 + h_ * .45), 11, 4, 0, 'ink', .8)
    if curtain:
        for e, a in ((1, x - 34), (-1, x + w_ + 34)): shape(c, [(a, y0 - 50), (a + e * 80, y0 - 50), (a + e * 34, y0 + h_ * .55), (a + e * 50, y0 + h_ + 40), (a - e * 14, y0 + h_ + 40)], curtain, 9, int(a), [(a + e * 40, y0 - 60), (a + e * 90, y0 - 60), (a + e * 60, y0 + h_ + 60), (a + e * 20, y0 + h_ + 60)])
        brush(c, (x - 70, y0 - 52), (x + w_ + 70, y0 - 52), 18, 9, 0, 'ink', .9)
def pendant(c, x, t, sz=1):
    a = .015 * math.sin(t * 1.3 + x) + .10 * math.exp(-max(0, t - 18.0) * 1.5) * math.sin((t - 18) * 9) * (t > 18 and x > 1500); c.save(); c.translate(x, -200); c.rotate(a); brush(c, (0, 0), (0, 470), 7, int(x), 0, 'ink', .9)
    flat(c, [(-70, 550), (70, 550), (320, 1480), (-320, 1480)], 'yellow', .10); shape(c, [(-26, 466), (26, 466), (86, 550), (-86, 550)], 'orange', 9, int(x) + 5, [(10, 400), (120, 400), (120, 600), (10, 600)]); flat(c, [(-30, 554), (30, 554), (18, 578), (-18, 578)], 'yellow'); c.restore()
def kitchen(c, t):
    flat(c, [(-900, 214), (720, 214), (720, WALL), (-900, WALL)], 'skin'); flat(c, [(-900, 214), (720, 214), (720, WALL), (-900, WALL)], 'paper', .55)
    for j in range(4):
        for k in range(-5, 14): (j + k) % 2 or flat(c, [(k * 60 - 60, 800 + j * 60), (k * 60, 800 + j * 60), (k * 60, 860 + j * 60), (k * 60 - 60, 860 + j * 60)], 'teal', .55)
    win(c, 40, t, 400, 230, 340, 'orange')
    box(c, 350, 420, 250, 22, 'brick', 8, 11)                # shelf with jars, hanging pans
    for k, col in enumerate(('teal', 'orange', 'yellow', 'brick')): shape(c, [(364 + 60 * k, 420), (364 + 60 * k, 356 - 8 * (k % 2)), (404 + 60 * k, 356 - 8 * (k % 2)), (404 + 60 * k, 420)], col, 7, 12 + k); box(c, 360 + 60 * k, 340 - 8 * (k % 2), 48, 18, 'paper', 6, 16 + k)
    for k in range(3): a = .04 * math.sin(t * 1.6 + k); x = 390 + 78 * k; brush(c, (x, 442), (x + 60 * a, 500), 9, 20 + k, 0, 'ink', .9); shape(c, blob(x + 80 * a, 540, 36 - 4 * k, 5, 8), ('ink', 'brick', 'teal')[k], 8, 23 + k)
    shape(c, [(-400, 960), (330, 960), (330, WALL + 20), (-400, WALL + 20)], 'teal', 11, 26, [(250, 900), (400, 900), (400, 1300), (250, 1300)]); box(c, -420, 934, 764, 30, 'brick', 10, 27)
    for x in (-60, 80, 210): box(c, x - 40, 990, 110, 170, 'teal', 7, 28 + x); brush(c, (x + 48, 1050), (x + 48, 1090), 10, 29, 0, 'yellow', .9)
    shape(c, [(30, 934), (22, 850), (170, 850), (162, 934)], 'ink', 9, 33); brush(c, (14, 856), (178, 856), 16, 34, 0, 'brick', .9); cocoa(c, [(40, 852), (60, 838), (130, 838), (152, 852)], 5, 35)      # pot
    for k in range(3):
        u = (t * .5 + k / 3) % 1; line(c, [(80 + 18 * k + 14 * math.sin(u * 9 + k + j), 830 - 170 * u - 24 * j) for j in range(4)], 11 * (1 - u) + 2, 36 + k, 'paper', .5)
    for k in range(5): mallow(c, 220 + 24 * (k % 3) + 6 * k, 920 - 18 * (k // 3), .9, k, k)
    shape(c, [(470, WALL + 24), (470, 640), (660, 640), (660, WALL + 24)], 'paper', 12, 40, [(600, 600), (700, 600), (700, 1300), (600, 1300)]); brush(c, (472, 800), (658, 800), 9, 41); brush(c, (494, 720), (494, 775), 13, 42, 0, 'ink', .9); brush(c, (494, 830), (494, 930), 13, 43, 0, 'ink', .9)
    box(c, 545, 845, 80, 96, 'yellow', 6, 44); line(c, [(560, 915), (585, 870), (610, 915)], 7, 45, 'brick'); c.arc(585, 835, 9, 0, 7); c.set_source_rgb(*C['orange']); c.fill()
def hall(c, t):
    flat(c, [(720, 214), (1370, 214), (1370, WALL), (720, WALL)], 'teal'); flat(c, [(720, 214), (1370, 214), (1370, WALL), (720, WALL)], 'ink', .38)
    for k in range(12): brush(c, (760 + 52 * k, 214), (760 + 52 * k, WALL), 5, 50 + k, 0, 'ink', .4)
    for x, y, w_, h_, col in ((800, 420, 120, 150, 'yellow'), (950, 380, 150, 110, 'paper'), (955, 520, 110, 120, 'orange')): box(c, x, y, w_, h_, col, 10, int(x + y)); box(c, x + 20, y + 20, w_ - 40, h_ - 40, 'navy', 5, int(x)); flat(c, [(x + 24, y + h_ - 22), (x + w_ * .45, y + h_ * .42), (x + w_ - 24, y + h_ - 22)], 'teal')
    box(c, 800, 720, 300, 24, 'brick', 8, 51)                # coat rail
    for k, (x, col) in enumerate(((835, 'orange'), (925, 'navy'), (1015, 'yellow'))): shape(c, [(x, 744), (x + 46, 744), (x + 70, 830), (x + 62, 960), (x - 18, 960), (x - 24, 830)], col, 9, 52 + k, [(x + 30, 730), (x + 90, 730), (x + 90, 980), (x + 24, 980)])
    for x in (830, 900): shape(c, [(x, 1085), (x + 34, 1085), (x + 36, 1140), (x + 62, 1150), (x + 62, WALL + 6), (x, WALL + 6)], 'brick', 8, 56 + x)
    x, w_, h_ = 1150, 170, 520; box(c, x - 22, WALL - h_ - 22, w_ + 44, h_ + 22, 'paper', 10, 57); box(c, x, WALL - h_, w_, h_, 'orange', 9, 58); c.set_line_width(26); c.arc(x + w_ / 2, 800, 46, 0, 7); c.set_source_rgb(*C['ink']); c.set_line_width(36); c.stroke_preserve(); c.set_source_rgb(*C['teal']); c.set_line_width(24); c.stroke(); bow(c, x + w_ / 2, 846, .7); c.arc(x + 24, 950, 10, 0, 7); c.set_source_rgb(*C['yellow']); c.fill()
def living(c, t):
    flat(c, [(1370, 214), (3500, 214), (3500, WALL), (1370, WALL)], 'brick'); flat(c, [(1370, 214), (3500, 214), (3500, WALL), (1370, WALL)], 'ink', .30)
    for k in range(24): flat(c, [(1400 + 88 * k, 214), (1440 + 88 * k, 214), (1440 + 88 * k, WALL), (1400 + 88 * k, WALL)], 'ink', .13)
    x = 1420; shape(c, [(x + 20, 214), (x + 260, 214), (x + 260, 800), (x + 20, 800)], 'skin', 11, 80, [(x + 190, 200), (x + 300, 200), (x + 300, 820), (x + 190, 820)])   # chimney + fireplace
    for j in range(8):
        for k in range(3): r = random.Random(j * 5 + k); brush(c, (x + 30 + 78 * k + 34 * (j % 2), 270 + 68 * j), (x + 80 + 78 * k + 20 * (j % 2), 270 + 68 * j), 5, j * 7 + k, 0, 'ink', .5)
    shape(c, blob(x + 140, 500, 78, 3, 12), 'paper', 11, 81); brush(c, (x + 140, 500), (x + 140 + 44 * math.sin(.3), 500 - 44 * math.cos(.3)), 9, 82); brush(c, (x + 140, 500), (x + 140 + 60 * math.sin(t * .1), 500 - 60 * math.cos(t * .1)), 6, 83)
    shape(c, [(x, 830), (x + 280, 830), (x + 280, WALL + 22), (x, WALL + 22)], 'skin', 11, 84); box(c, x + 48, 920, 184, WALL - 898, 'brick', 9, 85)
    for k in range(5):
        q = x + 72 + 34 * k; h = 90 + 34 * math.sin(t * 9 + k * 2.1) + 40 * (2 - abs(k - 2)); flat(c, [(q - 22, WALL + 10), (q - 12, WALL - h * .5), (q + 6 * math.sin(t * 7 + k), WALL - h), (q + 16, WALL - h * .45), (q + 24, WALL + 10)], 'orange' if k % 2 else 'yellow')
    box(c, x - 26, 800, 332, 34, 'paper', 10, 86)
    for k, col in enumerate(('teal', 'orange', 'yellow')): q = x + 20 + 100 * k; a = 6 * math.sin(t * 1.7 + k); shape(c, [(q, 834), (q + 36, 834), (q + 38 + a, 900), (q + 60 + a, 916), (q + 52 + a, 936), (q + 4 + a, 930)], col, 7, 87 + k); box(c, q - 5, 830, 46, 18, 'paper', 5, 90 + k)
    win(c, 1860, t, 400, 270, 450, 'teal')
    for x0, x1 in ((1370, 1860), (1860, 2500), (2500, 3100)):   # garland with lights, they go out one by one after the tree falls
        P = [(lerp(x0, x1, i / 8), 270 + 80 * math.sin(i / 8 * math.pi)) for i in range(9)]; line(c, P, 15, 92, 'ink', .9); line(c, P, 7, 92, 'teal', .9)
        for i, (a, b) in enumerate(P[1:-1]): on = t < 21.7 or (t < 22.1 and int(t * 20 + i) % 2); c.arc(a, b + 16, 12, 0, 7); c.set_source_rgb(*C['ink']); c.fill(); c.arc(a, b + 16, 8, 0, 7); c.set_source_rgb(*C[('yellow', 'orange', 'paper')[i % 3] if on else 'navy']); c.fill()
    box(c, 2560, 520, 300, 24, 'ink', 8, 95); [shape(c, [(2580 + 44 * k, 520), (2580 + 44 * k, 420 + 12 * (k % 3)), (2616 + 44 * k, 420 + 12 * (k % 3)), (2616 + 44 * k, 520)], ('teal', 'orange', 'paper', 'yellow')[k % 4], 6, 96 + k) for k in range(6)]
def post(c, x):
    shape(c, [(x - 22, 214), (x + 22, 214), (x + 22, WALL + 8), (x - 22, WALL + 8)], 'paper', 11, int(x), [(x + 4, 200), (x + 40, 200), (x + 40, 1300), (x + 4, 1300)]); shape(c, [(x - 22, 214), (x - 150, 214), (x - 22, 340)], 'paper', 10, int(x) + 1); shape(c, [(x + 22, 214), (x + 150, 214), (x + 22, 340)], 'paper', 10, int(x) + 2)
RUG = [(1680, 1222), (2330, 1222), (2450, 1392), (1600, 1392)]
def rug(c, t):
    shape(c, RUG, 'paper', 10, 100); line(c, [(1700, 1242), (2318, 1242), (2410, 1372), (1642, 1372), (1700, 1242)], 6, 101, 'teal', .9)
    for k in range(20):                                     # cocoa that lands stays
        r = random.Random(400 + k); x = r.uniform(1480, 2010); y = r.uniform(1235, 1390); u = clamp((t - SPLAT - .05 - .03 * k) / .25)
        if u > 0: cocoa(c, blob(x, y, r.uniform(14, 44) * back(u), k, 9, 1.5, .5))
def chair(c):
    shape(c, [(DX - 120, GY - 6), (DX - 134, 930), (DX - 80, 850), (DX + 80, 850), (DX + 134, 930), (DX + 120, GY - 6)], 'teal', 12, 102, [(DX + 50, 800), (DX + 200, 800), (DX + 200, 1300), (DX + 50, 1300)]); box(c, DX - 92, GY - 88, 184, 62, 'teal', 9, 103)
    for e in (-1, 1): shape(c, [(DX + e * 92, GY - 2), (DX + e * 92, GY - 150), (DX + e * 152, GY - 156), (DX + e * 148, GY - 2)], 'teal', 10, 104 + e)
def tree_angle(t):
    wob = .035 * math.exp(-max(0, t - 17.95) * .5) * math.sin((t - 17.95) * 7) if t > 17.95 else 0; u = clamp((t - 20.75) / .85); a = math.radians(60) * u ** 2.4
    if t > 21.6: a *= 1 - .07 * math.exp(-(t - 21.6) * 6) * abs(math.sin((t - 21.6) * 15))
    return a + wob * (1 - u)
def tree(c, t):
    c.save(); c.translate(TX, WALL + 40); c.rotate(tree_angle(t)); shape(c, [(-26, 0), (-22, -90), (22, -90), (26, 0)], 'ink', 8, 110); on = t < 21.65
    for j, (y, w_, h_) in enumerate(((-70, 190, 230), (-230, 155, 210), (-380, 115, 200))): shape(c, [(-w_, y), (-w_ * .5, y - h_ * .42), (-w_ * .62, y - h_ * .45), (0, y - h_), (w_ * .62, y - h_ * .45), (w_ * .5, y - h_ * .42), (w_, y), (w_ * .5, y + 16), (0, y - 4), (-w_ * .5, y + 16)], 'teal', 11, 111 + j, [(20, y - h_), (w_ * 1.2, y - h_), (w_ * 1.2, y + 30), (50, y + 30)])
    for k in range(13): r = random.Random(k); y = -90 - 36 * k; w_ = (1 - k / 15) * 130; x = r.uniform(-w_, w_); c.arc(x, y, 15, 0, 7); c.set_source_rgb(*C['ink']); c.fill(); c.arc(x, y, 10, 0, 7); c.set_source_rgb(*C[('orange', 'yellow', 'paper')[k % 3] if on and int(t * 2 + k) % 4 else 'brick']); c.fill()
    if t < 20.95: star(c, 0, -596, 44, 0)
    c.restore(); shape(c, [(TX - 60, WALL + 78), (TX - 72, WALL + 10), (TX + 72, WALL + 10), (TX + 60, WALL + 78)], 'orange', 9, 118) if t < 20.8 else None

# ------------------------------------------------------------ moving things
def ball(c, t):
    """the cat bats it, the boy hops over it, Mom does not"""
    if t < 6.62: x = key(t, [(4.75, 1200), (6.5, 560)]) if t > 4.75 else 1200; x = 1200 - 640 * clamp((t - 4.75) / 1.8); y = GY + 4
    else: u = clamp((t - 6.62) / 1.0); x = 548 - 330 * u; y = GY + 4 + 60 * u - 220 * math.sin(u * math.pi) * (1 - u * .3)
    c.save(); c.translate(x, y); c.rotate((x - 1200) / 26); shape(c, blob(0, 0, 27, 4, 10), 'orange', 7, 120); brush(c, (-24, 0), (24, 0), 9, 121, 0, 'yellow', .9); box(c, -8, -36, 16, 12, 'yellow', 4, 122); c.restore()
def basket_x(t): return 1010 + 550 * (1 - (1 - clamp((t - 7.95) / 1.5)) ** 1.7)
def basket(c, t, front):
    x = basket_x(t); y = GY + 14
    if not front:
        shape(c, [(x - 108, y - 118), (x + 108, y - 118), (x + 96, y - 96), (x - 96, y - 96)], 'ink', 9, 125)
        if t < 7.9: [shape(c, blob(x - 60 + 40 * k, y - 124 - 10 * (k % 2), 36, 9 + k, 7), ('paper', 'orange', 'teal', 'yellow')[k], 7, 126 + k) for k in range(4)]
        return
    shape(c, [(x - 108, y - 112), (x + 108, y - 112), (x + 84, y), (x - 84, y)], 'yellow', 11, 130, [(x + 30, y - 130), (x + 130, y - 130), (x + 130, y + 10), (x + 24, y + 10)])
    for k in range(5): brush(c, (x - 82 + 40 * k, y - 100), (x - 66 + 33 * k, y - 10), 8, 131 + k, 0, 'ink', .6)
    brush(c, (x - 96, y - 60), (x + 96, y - 60), 7, 137, 0, 'ink', .6)
    if t > 7.95: shape(c, [(x + 40, y - 122), (x + 78, y - 124), (x + 84, y - 60), (x + 60, y - 70), (x + 46, y - 52)], 'orange', 7, 138)        # a sock hanging out
    if 8.0 < t < 9.5: [brush(c, (x - 140 - 20 * k, y - 20 - 34 * k), (x - 270 - 30 * k, y - 20 - 34 * k), 9, 139 + k, 0, 'paper', .2) for k in range(3)]
# gift tower: (w, h, colour, landing x, landing y, landing time)
GIFTS = [(190, 120, 'orange', None, 0, 0), (170, 110, 'teal', 1345, GY - 52, 10.55), (150, 100, 'yellow', 985, GY - 55, 10.75), (130, 96, 'navy', 1325, GY + 88, 10.95), (110, 84, 'paper', 955, GY + 84, 11.12), (90, 70, 'orange', 1362, GY - 162, 11.3)]
def gift(c, x, y, w_, h_, col, a, sd):
    rb = 'paper' if col in ('orange', 'teal', 'navy') else 'brick'; c.save(); c.translate(x, y - h_ / 2); c.rotate(a); box(c, -w_ / 2, -h_ / 2, w_, h_, col, 9, 150 + sd); flat(c, [(-11, -h_ / 2 + 5), (11, -h_ / 2 + 5), (11, h_ / 2 - 5), (-11, h_ / 2 - 5)], rb); flat(c, [(-w_ / 2 + 5, -9), (w_ / 2 - 5, -9), (w_ / 2 - 5, 9), (-w_ / 2 + 5, 9)], rb)
    for e in (-1, 1): shape(c, [(0, -h_ / 2), (e * 30, -h_ / 2 - 26), (e * 36, -h_ / 2 - 4)], rb, 5, 160 + sd)
    c.restore()
def gifts(c, t, front):
    x0, y = 1765, GY - 30; lean = .05 * math.sin(max(0, t - 9.45) * 11) * (t > 9.45) * (t < 10.2) - .22 * clamp((t - 9.75) / .4) ** 2
    for k, (w_, h_, col, lx, ly, lt) in enumerate(GIFTS):
        yy = y; y -= h_
        if lx is None: front or gift(c, x0, yy, w_, h_, col, 0, k); continue
        t0 = 9.95; sx = x0 + lean * (GY - yy); cx0 = 1765 - .22 * (GY - yy)
        if t < t0: front or gift(c, sx, yy, w_, h_, col, lean, k); continue
        u = clamp((t - t0) / (lt - t0)); x = lerp(cx0, lx, u); py = lerp(yy, ly, u * u) - 130 * math.sin(u * math.pi) * (1 - u); bn = -22 * math.exp(-(t - lt) * 9) * abs(math.sin((t - lt) * 16)) if t > lt else 0; a = lerp(-.22, -2 * math.pi + (.05 * (k % 3 - 1)), u)
        if front == (ly > GY or u < 1): gift(c, x, py + bn, w_, h_, col, a, k)
def cat(c, t):
    u = clamp((t - 8.35) / .75); x, y = lerp(1245, 1640, u), lerp(GY - 34, 802, u) - 190 * math.sin(u * math.pi) * (u < 1); up = 1 if 8.2 < t < 9.8 else 0; bat = math.sin(clamp((t - 4.5) / .45) * math.pi) * 30; sh = t > SPLAT and t < 20.6
    c.save(); c.translate(x, y); c.scale(-.9, .9); tl = math.sin(t * 2.4) * 10; line(c, [(-40, -14), (-76, -24 - 50 * up + tl), (-70, -56 - 50 * up)], 17, 51, 'ink', .7)
    shape(c, [(-46, 0), (-50, -30), (-16, -74), (22, -70), (38, 0)], 'orange', 7, 52)
    for e in (-1, 1): line(c, [(-20 + 14 * e, -62), (-24 + 14 * e, -38)], 6, 55 + e)
    brush(c, (26, -20), (40 + bat, -4 - bat * .5), 18, 56, 0, 'ink', .9); brush(c, (26, -20), (40 + bat, -4 - bat * .5), 9, 57, 0, 'orange', .9); c.translate(18, -88)
    shape(c, [(-34, -10), (-32, -46), (-12, -30), (12, -30), (32, -46), (34, -10), (17, 18), (-17, 18)], 'orange', 7, 53); lk = pick(t, [(0, .3), (9.2, -.4), (17.6, -.2)])
    for e in (-1, 1): eye(c, 14 * e, -7, 10, 'shock' if up or sh else ('closed' if int(t * 24) % 70 < 3 else 'open'), e, 4, (lk, .25), 54 + e)
    brush(c, (-4, 6), (5, 6), 5, 58); c.restore()

# ------------------------------------------------------------ cast
def put(c, ch, x, y, s, shadow=True, **kw):
    f = lambda q: body(q, ch, x, y, s, w=9.5, **kw)
    if shadow: cast(c, f, x, y, .8, .3, .34)
    f(c)
def kid_x(t): return key(t, [(-1, 330), (3.0, 560)]) if t < 4.4 else key(t, [(4.5, 560), (5.8, 720), (7.2, 800), (10.15, 1145)]) if t < 11.7 else (key(t, [(11.75, 1145), (15.0, 1850)]) if t < 24.0 else 1850 - 190 * clamp((t - 24.0) / 1.4))
def son(c, t):
    x = kid_x(t); mv = clamp(abs(kid_x(t + .04) - kid_x(t - .04)) / 4); side = t < 3.15 or 4.5 < t < 10.2 or 11.75 < t < 15.0; fl = t >= 24.0; hold = t < 15.75
    reach = key(t, [(15.0, 0), (15.35, 1), (15.8, 1), (16.2, 0)]); s, a = slosh(t); h = hop(t)
    ey = pick(t, [(0, 'open'), (3.15, 'shock'), (4.4, 'closed'), (4.6, 'open'), (9.95, 'open'), (10.2, 'shock'), (10.45, 'closed'), (11.35, 'open'), (14.9, 'happy'), (16.0, 'open'), (16.9, 'happy'), (17.6, 'shock'), (19.3, 'open'), (22.3, 'happy'), (22.9, 'open'), (24.0, 'open')])
    mt = pick(t, [(0, 'smirk'), (3.15, 'o'), (4.4, 'smirk'), (4.5, 'flat'), (10.2, 'o'), (10.6, 'flat'), (15.0, 'smirk'), (17.6, 'o'), (19.4, 'flat'), (22.3, 'smirk')])
    for p, q in ((.05, 1.4), (11.5, 12.1), (15.05, 15.8), (22.3, 23.0), (23.2, 24.2)):
        if p < t < q and int(t * 8) % 2: mt = 'o'
    if ey == 'open' and int(t * 24 + 30) % 80 < 3: ey = 'closed'
    if 3.3 < t < 4.4: ex = 34 * math.sin((t - 3.3) * 5.5)
    else: ex = 0
    def pr(q, tt):
        if hold:
            q.save()
            if side: q.translate(130, tt * .24)
            else: q.translate(ex * .5 - 4 - 34 * -reach, lerp(tt * .46, tt * .02, reach))
            q.rotate(.05 * s); q.scale(1.22, 1.22); mug(q, t, 1, 1.3 * hop(t - .12)); q.restore()
        if t >= 11.3: bow(q, 8, -272, 1.15)
    hh = ((-.1, .8), (.62, .42)) if side and hold else (((-.12, lerp(.46, .02, reach)), (.02 + .2 * reach, lerp(.46, .02, reach))) if hold else ((-.1, .8), (.1, .8)))
    if 17.6 < t < 19.6: hh = ((-.2, -.15), (.2, -.15))
    if 23.2 < t < 24.0: hh = ((-.5, -.1), (.12, .8))
    lx = pick(t, [(0, 0), (10.2, .45), (10.5, 0), (15, .5), (17.6, -.1), (18.6, -.5), (20.2, .5), (21.2, -.1), (21.9, -.5), (23.1, .4)])
    kw = dict(side=side or fl, lean=(.03 if side else 0) + .012 * math.sin(t * 2.2), tilt=(.05 * math.sin(t * 8.5 + 1) * (a if side else .2)), step=t * 9.5, stride=22 * mv, hands=hh, prop=pr, hd=dict(eyes=ey, mth=mt, look=(lx, pick(t, [(0, 0), (3.2, -.6), (4.2, .2), (10.2, -.4), (17.6, -.7), (19, .1), (21.2, -.5), (22.1, -.1)])), brow=-.4))
    if fl: c.save(); c.translate(2 * x, 0); c.scale(-1, 1)
    put(c, SON, x, GY + 14 - h, KS, **kw)
    if fl: c.restore()
    if 3.35 < t < 4.35:                                      # the one drop that gets away... and is caught
        u = (t - 3.35) / 1.0; cocoa(c, blob(x + ex * .6, GY - 225 - 620 * 1.1 * u * (1 - u) * 1.35, 24, 2, 8, 1, 1.25), 6, 8)

MOUT = (0, -121)
def mom(c, t):
    ey = pick(t, [(0, 'shock'), (3.3, 'shock'), (4.4, 'closed'), (5.1, 'open'), (6.5, 'shock'), (9.5, 'closed'), (9.8, 'shock'), (11.6, 'closed'), (12.2, 'open'), (13.0, 'shock'), (16.0, 'happy'), (17.6, 'shock'), (19.0, 'closed'), (20.3, 'squint'), (21.2, 'shock'), (22.1, 'squint'), (24.1, 'shock')])
    mt = pick(t, [(0, 'teeth'), (1.6, 'o'), (3.0, 'teeth'), (4.4, 'o'), (5.1, 'teeth'), (6.5, 'shout'), (9.5, 'teeth'), (10.0, 'shout'), (11.1, 'teeth'), (11.6, 'o'), (12.3, 'teeth'), (12.9, 'o'), (14.6, 'teeth'), (16.0, 'smirk'), (17.6, 'teeth'), (18.2, 'shout'), (19.0, 'flat'), (24.1, 'shout')])
    if 1.6 < t < 3.0 and int(t * 7) % 2: mt = 'flat'
    if 12.9 < t < 14.4 and int(t * 6) % 2: mt = 'flat'
    if t < 6.9:                                              # tiptoe behind him, arms out, then the ball
        x = key(t, [(-1, 110), (3.0, 330), (4.5, 330), (6.4, 545)]); mv = clamp((x - key(t - .08, [(-1, 110), (3.0, 330), (4.5, 330), (6.4, 545)])) / 4); sk = t > 6.55
        put(c, MOM, x, GY - (10 * abs(math.sin(t * 40)) if sk else 0), MS, side=True, lean=.16 if not sk else -.2, cr=.12, step=t * (6 if not sk else 45), stride=(30 * mv if not sk else 75), hands=((0, .5), (.80 + .06 * math.sin(t * 9), .26) if not sk else (.5, -.5 + .3 * math.sin(t * 40))), hd=dict(eyes=ey, mth=mt)); return
    if t < 7.95:                                             # airborne, right over his head
        u = (t - 6.9) / 1.05; x = lerp(545, 1010, u); y = GY - 560 * 4 * u * (1 - u) * .92; c.save(); c.translate(x, y - 190); c.rotate(u * 2 * math.pi); f = math.sin(t * 30) * .2
        body(c, MOM, 0, 190, MS, w=9.5, hands=((-.7, -.3 + f), (.7, -.3 - f)), legs=26 + 10 * math.sin(t * 25), hd=dict(eyes=ey, mth=mt)); c.restore(); return
    x = basket_x(t); g = t < 9.45; up = key(t, [(10.0, 0), (10.15, 1), (11.1, 1), (11.5, 0)]); yes = key(t, [(15.9, 0), (16.1, 1), (17.4, 1), (17.6, .6), (18.95, .9), (19.05, 0)]); last = key(t, [(24.1, 0), (24.25, 1)])
    hands = ((-.12, .42), (.12, .42)); z = max(up, yes, 1 if g else 0, last); hands = ((lerp(-.12, -.42, z), lerp(.42, -.42, z)), (lerp(.12, .42, z), lerp(.42, -.42, z)))
    if 11.9 < t < 15.9: hands = ((-.1, .02), (-.28, .02))           # biting her nails
    wet = t >= SPLAT
    def pr(q, tt):
        if wet:
            e = clamp((t - SPLAT) / .12); dr = key(t, [(SPLAT, 0), (21, 1)]); q.save(); q.translate(0, MOUT[1]); R = 104
            cocoa(q, [(-.98 * R, .1 * R + 40 * dr), (-1.0 * R, -.6 * R), (-.6 * R, -1.15 * R), (-.45 * R, -1.8 * R), (.05 * R, -1.98 * R), (.45 * R, -1.6 * R), (.5 * R, -1.15 * R), (1.0 * R, -.6 * R), (.98 * R, .0 + 70 * dr), (.8 * R, -.3 * R), (.62 * R, -.52 * R), (.5 * R, -.36 * R + 26 * dr), (.34 * R, -.56 * R), (.02 * R, -.5 * R), (-.1 * R, -.4 * R + 12 * dr), (-.24 * R, -.56 * R), (-.6 * R, -.5 * R), (-.8 * R, -.2 * R)], 7, 9)
            cocoa(q, blob(-40, 150, 46 * e, 5, 9, 1, .7)); cocoa(q, blob(38, 190, 34 * e, 6, 9, 1, .8)); mallow(q, -52, -126, 1.7, .4, 4); mallow(q, 66, -88, 1.5, -.5, 5)
            if t >= 22.1: star(q, 4, -2.28 * R + 10 * math.exp(-(t - 22.1) * 8) * math.sin((t - 22.1) * 40), 58, .14)
            q.restore()
    lk = (pick(t, [(0, .3), (9.8, -.5), (12.0, clamp((kid_x(t) - 1380) / 360) * .95 - .5), (15.5, .5), (17.6, .3), (18.4, .1), (20.3, .5), (21.2, .3), (22.1, 0), (23.2, .45)]), pick(t, [(0, 0), (17.6, -.6), (19.0, 0), (21.2, -.7), (22.1, 0)]))
    basket(c, t, False); dy = 128 * clamp((t - 7.88) / .16) - 16 * yes * abs(math.sin(t * 9)) * (t < 17.5) + 14 * math.exp(-max(0, t - SPLAT) * 8) * (t > SPLAT) - 12 * last
    c.save(); c.rectangle(-2000, -900, 7000, 900 + GY - 20); c.clip(); body(c, MOM, x, GY + dy, MS, w=9.5, hands=hands, lean=(-.12 if g else 0) + .012 * math.sin(t * 2), tilt=(.14 * math.sin(t * 12) if g else .02 * math.sin(t * 2.3)), prop=pr, hd=dict(eyes=ey, mth=mt, look=lk, brow=-.7 if not wet else .5)); c.restore()

def dad(c, t):
    cr = key(t, [(16.9, .5), (17.25, .68), (17.45, 0)]); j = 130 * max(0, math.sin(clamp((t - 17.42) / .52) * math.pi)); up = key(t, [(17.32, 0), (17.5, 1), (19.2, 1), (20.4, 0)]); has = t >= 15.75; hold = key(t, [(15.2, 0), (15.6, 1)]); last = key(t, [(24.1, 0), (24.25, 1)])
    ey = pick(t, [(0, 'closed'), (14.9, 'open'), (16.0, 'shock'), (17.0, 'happy'), (18.55, 'open'), (19.0, 'shock'), (21.7, 'closed'), (22.0, 'shock'), (23.0, 'open'), (24.1, 'shock')]); mt = pick(t, [(0, 'flat'), (14.9, 'flat'), (16.0, 'shout'), (16.95, 'smirk'), (17.35, 'shout'), (18.6, 'smirk'), (19.0, 'teeth'), (20.3, 'o'), (20.9, 'teeth'), (24.1, 'shout')])
    if 17.35 < t < 18.6 and int(t * 7) % 4 == 3: mt = 'o'
    if 16.0 < t < 16.95 and int(t * 7) % 3 == 2: mt = 'o'
    L = (lerp(lerp(-.1, .12, hold), -.34, up), lerp(lerp(.55, .30, hold), -.66, up)); R_ = (lerp(.1, .42, max(up, last)), lerp(.55, -.62, max(up, last)))
    if 20.3 < t < 24.1: L = (lerp(L[0], .10, key(t, [(20.3, 0), (20.7, 1)])), lerp(L[1], .36, key(t, [(20.3, 0), (20.7, 1)]))); R_ = (.02, -.5)
    def pr(q, tt):
        if has: sh, k = DAD['sh'], 1; q.save(); q.translate(-(sh - 12) + L[0] * tt, 26 + L[1] * tt - 10); q.rotate(-.9 * up * (t > 17.45) - 1.9 * key(t, [(20.3, 0), (20.8, 1)])); q.scale(1.15, 1.15); mug(q, t, t < LAUNCH); q.restore()
    lk = (pick(t, [(0, 0), (14.9, -.5), (18.6, -.4), (20.9, .5), (21.7, .2), (22.1, -.5)]), pick(t, [(0, 0), (14.9, .4), (17, .2), (18.6, 0), (23.1, .25)]))
    put(c, DAD, DX - 20 * key(t, [(17.3, 0), (17.6, 1)]), GY + 8 - j, DS, shadow=t > 17.4, cr=cr, hands=(L, R_), prop=pr, lean=.01 * math.sin(t * 1.9), tilt=(.12 + .03 * math.sin(t * 1.9)) * (t < 14.9), hd=dict(eyes=ey, mth=mt, look=lk, brow=-.6 if t > 14.9 else 0))
    if t < 14.7:
        for k in range(2): u = (t * .45 + k / 2) % 1; words(c, 'z', DX + 90 + 60 * u, 900 - 170 * u, 40 + 50 * u, 'paper')

def flying_cocoa(c, t):
    """the whole mug of it, in the air, and then not"""
    P = lambda u: (lerp(1890, BX, u), lerp(800, 880, u) - 470 * 4 * u * (1 - u))
    u = (t - LAUNCH) / (SPLAT - LAUNCH)
    if 0 < u < 1:
        for k in range(7, 0, -1):
            v = u - .045 * k
            if v > 0: x, y = P(v); cocoa(c, blob(x + 12 * math.sin(k * 3 + t * 5), y + 10 * math.cos(k * 2), 46 - 4.6 * k, k, 8), 6, 10 + k)
        x, y = P(u); w = t * 9; cocoa(c, [(x + (74 + 13 * math.sin(a * 3 + w)) * math.cos(a), y + (58 + 11 * math.cos(a * 2 - w)) * math.sin(a)) for a in [k * 2 * math.pi / 14 for k in range(14)]], 8, 20)
        mallow(c, x - 40, y - 72, 1.5, t * 5, 6); mallow(c, x + 56, y - 60, 1.4, -t * 6, 7)
    e = t - SPLAT
    if 0 <= e < .9:
        for k in range(22): r = random.Random(60 + k); a = r.uniform(-math.pi, 0); v = r.uniform(250, 680); x = BX + v * math.cos(a) * e * 1.1; y = 930 + v * math.sin(a) * e + 1250 * e * e; y < GY + 90 and cocoa(c, blob(x, y, r.uniform(8, 24) * (1 - e * .6), k, 7))
def flying_star(c, t):
    if not 20.95 <= t < 22.1: return
    u = (t - 20.95) / 1.15; x = lerp(TX + 20, BX + 3, u); y = lerp(630, 826, u) - 330 * 4 * u * (1 - u) * .8
    for k in range(1, 6): v = max(0, u - .03 * k); a, b = lerp(TX + 20, BX + 3, v), lerp(630, 826, v) - 264 * 4 * v * (1 - v); c.arc(a, b, 13 - 2 * k, 0, 7); c.set_source_rgb(*C['yellow']); c.fill()
    star(c, x, y, 46, -u * 4 * math.pi + .14)

# ------------------------------------------------------------ camera + frame
CAMX = [(0, 440), (3.0, 560), (4.5, 570), (6.3, 660), (7.9, 960), (9.5, 1470), (10.6, 1190), (11.8, 1190), (15.0, 1830), (17.3, 1860), (18.9, 1690), (20.1, 1690), (21.0, 2090), (21.45, 2090), (22.4, 1740), (25.4, 1770)]
CAMZ = [(0, 1.16), (3.3, 1.26), (4.6, 1.22), (6.4, 1.08), (7.9, 1.03), (9.5, 1.06), (10.6, 1.06), (12.2, 1.24), (15.2, 1.2), (17.2, 1.16), (18.2, 1.02), (19.2, 1.18), (20.2, 1.2), (21.2, 1.0), (22.4, 1.12), (25.4, 1.16)]
SUBS = [(0, 1.45, '"I CAN CARRY IT."', 100), (1.6, 3.0, '"...SLOWLY..."', 84), (4.45, 5.3, '"Phew."', 80), (6.85, 8.3, '"WHOOOAAAA!!"', 140), (10.0, 11.1, '"DON\'T MOVE!!"', 140), (11.45, 12.2, '"...okay."', 66), (12.9, 14.4, '"Almost... almost..."', 68), (15.05, 15.9, '"Here, Dad."', 84), (16.0, 16.95, '"NOT ONE DROP?!"', 108), (17.3, 18.7, '"THAT\'S MY BOY!!!"', 156),
        (20.3, 21.1, '"...oops."', 72), (22.3, 23.05, '"Ooh. Pretty."', 84), (23.2, 24.05, '"I\'ll get ANOTHER one."', 92), (24.1, 25.4, '"NOOO!!!"', 160)]
HITS = [(7.95, .8), (9.45, 1.0), (10.55, .9), (10.75, .7), (10.95, .7), (11.12, .6), (17.94, 1.0), (19.0, 1.2), (21.6, 1.6), (24.1, .7)]
def render(f):
    t = f / FPS; ink.BOIL[0] = f // 12; s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
    cx, z = spline(t, CAMX), spline(t, CAMZ); cy = 1010 - 40 * (z - 1.1); hw = 540 / z + 60; q = sum(a * math.exp(-(t - h) * 6) for h, a in HITS if t >= h); sx, sy = 9 * q * math.sin(t * 47), 9 * q * math.sin(t * 39 + 1); vis = lambda a, b: b > cx - hw and a < cx + hw
    c.save(); c.translate(540 + sx, 960 + sy); c.scale(z, z); c.translate(-cx, -cy)
    flat(c, [(-900, -900), (3600, -900), (3600, 214), (-900, 214)], 'ink'); flat(c, [(-900, WALL), (3600, WALL), (3600, 2700), (-900, 2700)], 'brick')
    if vis(-900, 720): kitchen(c, t)
    if vis(720, 1370): hall(c, t)
    if vis(1370, 3500): living(c, t)
    brush(c, (cx - hw, 214), (cx + hw, 214), 16, 22, 0, 'ink', .9)
    flat(c, [(-900, WALL), (720, WALL), (cx + (720 - cx) * 2.4, 2180), (-3000, 2180)], 'skin', .75)                 # kitchen tiles / wooden floor
    for k in range(-8, 36):
        x = -260 + 110 * k; b = cx + (x - cx) * 2.4
        if vis(min(x, b), max(x, b)): brush(c, (x, WALL), (b, 2180), 5, 20 + k, 0, 'ink', .4)
    for yy in (1240, 1330, 1460, 1660): c.save(); path(c, [(-900, WALL), (720, WALL), (cx + (720 - cx) * 2.4, 2180), (-3000, 2180)]); c.clip(); brush(c, (-900, yy), (2000, yy), 5, 23, 0, 'ink', .9); c.restore()
    brush(c, (cx - hw, WALL), (cx + hw, WALL), 13, 21, 0, 'ink', .9)
    for x in (80, 1890): vis(x - 560, x + 300) and flat(c, [(x, WALL + 12), (x + 220, WALL + 12), (x - 60, 1700), (x - 420, 1700)], 'yellow', .26)
    if vis(1400, 1760): flat(c, [(1460, WALL + 24), (1670, WALL + 24), (1860, 1560), (1270, 1560)], 'orange', .22 + .05 * math.sin(t * 11))
    for x in (720, 1370): vis(x - 160, x + 160) and post(c, x)
    for x in (312, 1060, 2180): vis(x - 400, x + 400) and pendant(c, x, t)
    if vis(1500, 2500): rug(c, t)
    if vis(TX - 260, TX + 800): tree(c, t)
    if vis(DX - 170, DX + 170): chair(c)
    if vis(1600, 1900) or t > 9.4: gifts(c, t, False)
    if t < 8.35 or t > 9.1: cat(c, t)
    if t < 7.95 and vis(880, 1130): basket(c, t, False); basket(c, t, True)
    if vis(DX - 300, DX + 300): dad(c, t)
    if t >= 7.95: mom(c, t); basket(c, t, True)
    ball(c, t) if t > 6.5 else None
    if t < 6.9: mom(c, t)
    son(c, t); t <= 6.5 and ball(c, t)
    if 6.9 <= t < 7.95: mom(c, t)
    if 8.35 <= t <= 9.1: cat(c, t)
    gifts(c, t, True); flying_cocoa(c, t); flying_star(c, t); c.restore()
    for x, k in ((-40, 1), (980, 0), (1900, 2), (2700, 1)):      # foreground silhouettes slide faster than the room
        px = 540 + (x - cx * 1.45) * z + 300
        if -420 < px < 1500:
            if k == 0: [flat(c, [(px - 14 + 70 * j, 1920), (px - 14 + 70 * j, 1700), (px + 14 + 70 * j, 1700), (px + 14 + 70 * j, 1920)], 'ink') for j in range(-2, 3)]; flat(c, [(px - 190, 1712), (px + 190, 1712), (px + 190, 1676), (px - 190, 1676)], 'ink')
            if k == 1: flat(c, [(px - 120, 1920), (px - 96, 1600), (px + 96, 1600), (px + 120, 1920), (px + 92, 1920), (px + 74, 1760), (px - 74, 1760), (px - 92, 1920)], 'ink')
            if k == 2: [flat(c, [(px, 1920), (px + 120 * math.sin(a) - 30, 1820 - 40 * math.cos(a)), (px + 230 * math.sin(a) + 10 * math.sin(t * 1.4), 1760 - 100 * math.cos(a)), (px + 120 * math.sin(a) + 30, 1830 - 30 * math.cos(a))], 'ink') for a in (-1.1, -.55, 0, .55, 1.1)]
    dk = key(t, [(21.65, 0), (21.8, .22)]); dk and (c.set_source_rgba(*C['ink'], dk), c.paint())
    for a, b, st, sz in SUBS:
        if a <= t < b: sub(c, st, 1450, sz, clamp((t - a) / .16) * .6 + .4)
    grain(s, 0); return s
if __name__ == '__main__':
    if sys.argv[1] == 'test':
        for f in sys.argv[2:]: render(int(float(f) * FPS)).write_to_png(f'out/f{float(f):05.2f}.png')
    elif sys.argv[1] == 'chunk':
        p = subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgra -s 1080x1920 -r {FPS} -i - -c:v libx264 -crf 17 -pix_fmt yuv420p {sys.argv[2]}'.split(), stdin=subprocess.PIPE)
        for f in range(int(sys.argv[3]), int(sys.argv[4])): p.stdin.write(bytes(render(f).get_data()))
        p.stdin.close(); p.wait()
    else:
        n = 4; st = -(-N // n); ps = [subprocess.Popen([sys.executable, __file__, 'chunk', f'out/_i{i}.mp4', str(i * st), str(min(N, (i + 1) * st))]) for i in range(n)]
        [p.wait() for p in ps]; open('out/_i.txt', 'w').writelines(f"file '_i{i}.mp4'\n" for i in range(n))
        subprocess.run('ffmpeg -v error -y -f concat -safe 0 -i out/_i.txt -c copy out/_silent.mp4'.split(), check=True)
        subprocess.run(f'ffmpeg -v error -y -i out/_silent.mp4 -i out/{NAME}_audio.wav -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart {sys.argv[2]}'.split(), check=True)
