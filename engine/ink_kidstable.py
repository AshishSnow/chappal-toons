"""INK one-shot: "I'm NOT a KID!!" (ink_kidstable). ONE continuous take through a big old house on a snowy holiday night:
the lean-to KIDS TABLE corner (snowy slanted roof, moon, crayon drawings, paper chain, tiny checked table) | an archway wall |
the tall teal dining hall (chandelier, tall windows, stern ancestor portrait, sideboard with the ham + the cat, long white table).
The kid is TOO BIG for the kids' table and gets a grown-up chair. Grown-ups talk about knees, mortgages and napkins.
A bread roll from the kids' table hits Dad. Dad marches over to stop it... "it's all in the WRIST." Grandma throws the pie.
All the grown-ups end up at the kids' table, the kid sits alone at the big one - and the grown-up at the big table does the DISHES.
Carriers: roll 1 (off his head into Dad's gravy), Dad's march, roll 3 (chandelier -> Grandma's bun), the charge, roll 4, the plates.
Kids' table = left, grown-up table = right."""
import sys, subprocess
from ink import *
import ink
from ink_whisper import key, pick, spline
from ink_cocoa import put, blob
from ink_airport import lin, flipx
from ink_rink import speak, blink
from ink_tree import reach, head_at, puff, rings
import ink_motion as M
NAME = 'ink_kidstable'; FPS = 30; T = 26.4; N = int(T * FPS)
GY = 1275; BK = GY - 100; WX = 1130; CEIL = GY - 1190; KT = GY - 92; TT = GY - 140; TL, TR = 1470, 2300
KS, TS, MS, DS, GS = .64, .62, .66, .68, .68
W1 = 1.0; GRAVY = 2.45; JMP = 4.75; BOP = 11.7; UP = 12.0; ARR = 14.0; W2 = 16.05; CHN = 16.95; BUN = 17.68; PIE = 18.75; SPL = 19.0; WAR = 19.85; ALONE = 22.2; DISH = 24.05; POT = 25.3
SEAT = dict(SON=1580, DAD=1775, MOM=1965, GRAN=2155)

# ------------------------------------------------------------ set: outside + kids' corner
def roof_y(x): return GY - 640 - (x + 200) * .16
def outside(c, t):
    flat(c, [(-500, -900), (WX, -900), (WX, BK), (-500, BK)], 'navy')
    for k in range(34): r = random.Random(k + 5); c.arc(-450 + r.random() * 1560, -300 + r.random() * 800, r.uniform(2, 5), 0, 7); c.set_source_rgb(*C['paper']); c.fill()
    c.arc(300, 235, 84, 0, 7); c.set_source_rgb(*C['yellow']); c.fill(); c.arc(300, 235, 112, 0, 7); c.set_source_rgba(*C['yellow'], .2); c.fill()
    for x, h, sd in ((-120, 330, 10), (640, 380, 20), (930, 300, 30)):
        b = roof_y(x) + 30
        for k in range(3): hw = h * (.3 - .07 * k); y0 = b - h * .27 * k; shape(c, [(-hw + x, y0), (x, y0 - h * .42), (x + hw, y0)], 'teal', 8, sd + k); shape(c, [(x - hw * .5, y0 - h * .2), (x, y0 - h * .42), (x + hw * .5, y0 - h * .2), (x, y0 - h * .15)], 'paper', 5, sd + 5 + k)
    for k in range(46):
        r = random.Random(k + 90); x = -450 + (r.random() * 1560 + 26 * math.sin(t * .8 + k)) % 1560; y = -300 + (r.random() * 1000 + t * 80 * r.uniform(.7, 1.2)) % 1000
        if y < roof_y(x) - 40: c.arc(x, y, r.uniform(4, 8), 0, 7); c.set_source_rgb(*C['paper']); c.fill()
def words(c, s, x, y, z, col, a=0): c.save(); c.translate(x, y); c.rotate(a); c.select_font_face('Lilita One'); c.set_font_size(z); e = c.text_extents(s); c.move_to(-e.x_advance / 2, 0); c.set_source_rgb(*C[col]); c.show_text(s); c.new_path(); c.restore()
def kidroom(c, t):
    flat(c, [(-500, roof_y(-500)), (WX, roof_y(WX)), (WX, BK), (-500, BK)], 'paper')
    for j in range(9):
        for i in range(17):
            x = -440 + 96 * i + 48 * (j % 2); y = GY - 790 + 78 * j
            if y > roof_y(x) + 36 and y < BK - 150: flat(c, [(x, y - 11), (x + 8, y), (x, y + 11), (x - 8, y)], 'orange', .55)
    flat(c, [(-500, BK - 130), (WX, BK - 130), (WX, BK), (-500, BK)], 'orange'); brush(c, (-500, BK - 130), (WX, BK - 130), 12, 200, 0, 'ink', .8)
    for x in range(-440, WX, 84): brush(c, (x, BK - 122), (x, BK - 6), 5, 200 + x, 0, 'ink', .4)
    # snowy window, crayon drawings, hand-made sign
    window(c, 60, GY - 560, 190, 250, t * 6, 'navy'); shape(c, blob(155, GY - 306, 110, 230, 9, 1.0, .2), 'paper', 6, 231)
    for x, y, a, k in ((420, GY - 470, -.07, 0), (890, GY - 500, .06, 1), (1010, GY - 420, -.05, 2)):
        c.save(); c.translate(x, y); c.rotate(a); box(c, -52, -64, 104, 128, 'yellow' if k == 1 else 'paper', 7, 240 + k); flat(c, [(-16, -76), (16, -76), (16, -54), (-16, -54)], 'teal')
        if k == 0: line(c, [(-30, 40), (-30, 0), (0, -26), (30, 0), (30, 40), (-30, 40)], 6, 244, 'brick', .7)
        elif k == 1:
            c.arc(0, -18, 17, 0, 7); c.set_source_rgb(*C['ink']); c.set_line_width(6); c.stroke(); line(c, [(0, 0), (0, 28), (-16, 48)], 6, 247, 'ink', .7); line(c, [(0, 28), (16, 48)], 6, 248, 'ink', .7); brush(c, (-26, 10), (26, 10), 6, 249, 0, 'ink', .7)
        else: shape(c, [(-26, 36), (0, -40), (26, 36)], 'teal', 5, 251); c.arc(0, -42, 8, 0, 7); c.set_source_rgb(*C['orange']); c.fill()
        c.restore()
    c.save(); c.translate(655, GY - 545); c.rotate(-.035 + .02 * math.sin(t * 1.3)); brush(c, (-110, -40), (0, -112), 5, 252, 0, 'ink', .8); brush(c, (110, -40), (0, -112), 5, 253, 0, 'ink', .8)
    shape(c, [(-150, -50), (150, -44), (144, 54), (-146, 50)], 'teal', 9, 254); words(c, 'KIDS TABLE', 0, 20, 56, 'paper'); c.restore()
    # paper chain under the roof
    cols = ('brick', 'yellow', 'teal', 'orange')
    for k in range(38):
        x = -420 + 41 * k; y = roof_y(x) + 46 + 26 * abs(math.sin(k * .42)); c.save(); c.translate(x, y); c.scale(1, .72); c.new_path(); c.arc(0, 0, 21, 0, 7); c.restore(); c.set_source_rgb(*C['ink']); c.set_line_width(15); c.stroke_preserve(); c.set_source_rgb(*C[cols[k % 4]]); c.set_line_width(8); c.stroke()
def kidroof(c, t):
    P = [(x, roof_y(x)) for x in (-500, WX - 20)]; shape(c, [P[0], P[1], (P[1][0], P[1][1] - 34), (P[0][0], P[0][1] - 34)], 'brick', 9, 260)
    top = [(x, roof_y(x) - 34 - 66 - 20 * math.sin(x * .011)) for x in range(-500, WX, 90)]; shape(c, [(-500, roof_y(-500) - 30)] + top + [(WX - 22, roof_y(WX) - 30)], 'paper', 9, 261)
def table_kid(c, t):
    q = .5 * (W1 < t < W1 + .15) + .5 * (W2 < t < W2 + .2)
    c.save(); c.translate(0, 8 * q * math.sin(t * 60))
    for x in (262, 820): shape(c, [(x - 13, KT + 20), (x + 13, KT + 20), (x + 9, GY + 22), (x - 9, GY + 22)], 'brick', 8, 270 + x)
    shape(c, [(222, KT), (862, KT), (850, KT + 52), (820, KT + 30), (778, KT + 54), (736, KT + 30), (694, KT + 54), (652, KT + 30), (610, KT + 54), (568, KT + 30), (526, KT + 54), (484, KT + 30), (442, KT + 54), (400, KT + 30), (358, KT + 54), (316, KT + 30), (274, KT + 54), (236, KT + 48)], 'yellow', 9, 272)
    for k in range(15): x = 246 + 42 * k; flat(c, [(x, KT + 6), (x + 20, KT + 6), (x + 20, KT + 22), (x, KT + 22)], 'orange', .9)
    # peas bowl, juice cup, roll basket
    shape(c, [(400, KT - 40), (490, KT - 40), (470, KT), (420, KT)], 'brick', 7, 274)
    for k in range(7): c.arc(410 + 12 * k, KT - 44 - 7 * math.sin(k * 1.4), 9, 0, 7); c.set_source_rgb(*C['teal']); c.fill_preserve(); c.set_source_rgb(*C['ink']); c.set_line_width(3); c.stroke()
    shape(c, [(232, KT - 46), (268, KT - 46), (263, KT), (237, KT)], 'orange', 6, 275); brush(c, (248, KT - 44), (234, KT - 76), 7, 276, 0, 'paper', .9)
    # the catapult: a wooden spoon over an upside-down cup
    shape(c, [(632, KT - 34), (672, KT - 34), (682, KT), (622, KT)], 'teal', 7, 277)
    a = lin(t, [(0, .26), (W1 - .06, .26), (W1, -.3), (6, -.3), (6.2, .26), (W2 - .04, .26), (W2 + .03, -.34), (18.6, -.34), (18.8, .26)])
    if t > WAR + 1.2: a = .3 * math.sin(t * 13)
    c.translate(652, KT - 40); c.rotate(-a); brush(c, (-70, 0), (100, 0), 17, 278, 0, 'ink', .9); brush(c, (-66, 0), (96, 0), 9, 279, 0, 'skin', .9); shape(c, blob(-88, 0, 29, 280, 9, 1.25, .5), 'skin', 7, 281)
    if t < W1 - .02 or 6.1 < t < W2: roll(c, -88, -20, .9, 0)
    c.restore()

# ------------------------------------------------------------ set: dining hall
def ch_angle(t): e = t - CHN; return .34 * math.exp(-e * .75) * math.sin(e * 5.2) if e > 0 else .012 * math.sin(t)
def dining(c, t):
    flat(c, [(WX, CEIL), (3300, CEIL), (3300, BK), (WX, BK)], 'teal'); flat(c, [(WX, CEIL), (3300, CEIL), (3300, GY - 860), (WX, GY - 860)], 'ink', .2)
    for x in range(WX + 60, 3300, 120): flat(c, [(x, CEIL), (x + 46, CEIL), (x + 46, BK), (x, BK)], 'navy', .16)
    for x in (1300, 2060):
        X, Y, w_, h_ = x, GY - 900, 190, 470
        box(c, X - 22, Y - 22, w_ + 44, h_ + 44, 'paper', 10, 300 + x); box(c, X, Y, w_, h_, 'navy', 8, 301 + x)
        c.save(); c.rectangle(X, Y, w_, h_); c.clip(); flat(c, [(X, Y + h_), (X, Y + h_ * .8), (X + w_ * .5, Y + h_ * .7), (X + w_, Y + h_ * .84), (X + w_, Y + h_)], 'paper')
        for k in range(16): r = random.Random(k + x); c.arc(X + (r.random() * w_ + 9 * math.sin(t + k)) % w_, Y + (r.random() * h_ + t * 70 * r.uniform(.7, 1.2)) % h_, r.uniform(4, 8), 0, 7); c.set_source_rgb(*C['paper']); c.fill()
        c.restore(); brush(c, (X + w_ / 2, Y), (X + w_ / 2, Y + h_), 11, 302, 0, 'ink', .8)
        for q in (.33, .66): brush(c, (X, Y + h_ * q), (X + w_, Y + h_ * q), 10, 303, 0, 'ink', .8)
        for e in (0, 1):                                                       # curtains
            u = X - 40 if e == 0 else X + w_ + 40; d = 1 if e == 0 else -1; shape(c, [(u - 26 * d, Y - 46), (u + 56 * d, Y - 46), (u + 30 * d, Y + 230), (u + 14 * d, Y + h_ + 40), (u - 34 * d, Y + h_ + 40)], 'brick', 9, 304 + e)
        brush(c, (X - 84, Y - 48), (X + w_ + 84, Y - 48), 15, 306, 0, 'yellow', .9)
    # stern ancestor portrait (gets knocked crooked by the pie wind)
    c.save(); c.translate(1770, GY - 640); c.rotate(.16 * ease((t - SPL) / .25) * (1 + .4 * math.exp(-max(0, t - SPL) * 3) * math.sin(t * 12))); box(c, -92, -124, 184, 248, 'yellow', 11, 310); box(c, -66, -98, 132, 196, 'navy', 7, 311)
    shape(c, [(-58, 96), (-44, 34), (0, 18), (44, 34), (58, 96)], 'ink', 6, 312); shape(c, [(-30, -44), (30, -44), (34, 12), (0, 36), (-34, 12)], 'skin', 6, 313); shape(c, [(-36, -34), (-30, -70), (30, -70), (36, -34), (0, -50)], 'paper', 6, 314)
    ey = -8; sh = t > SPL
    for q in (-13, 13): c.arc(q, ey, 7 if sh else 4, 0, 7); c.set_source_rgb(*C['paper' if sh else 'ink']); c.fill(); c.arc(q, ey, 3, 0, 7); c.set_source_rgb(*C['ink']); c.fill(); sh or brush(c, (q - 12, ey - 12 + (4 if q < 0 else 10)), (q + 12, ey - 12 + (10 if q < 0 else 4)), 6, 315, 0, 'ink', .7)
    shape(c, [(-22, 10), (0, 4), (22, 10), (0, 18)], 'paper', 4, 316); c.restore()
    flat(c, [(WX, BK - 150), (3300, BK - 150), (3300, BK), (WX, BK)], 'navy'); brush(c, (WX, BK - 150), (3300, BK - 150), 12, 317, 0, 'yellow', .8)
    for x in range(WX + 40, 3300, 150): line(c, [(x, BK - 126), (x + 112, BK - 126), (x + 112, BK - 18), (x, BK - 18), (x, BK - 126)], 5, 318, 'ink', .6)
    # sideboard with the ham and the cat
    shape(c, [(2350, BK + 26), (2350, BK - 190), (2800, BK - 190), (2800, BK + 26)], 'brick', 10, 320, [(2560, BK - 200), (2820, BK - 200), (2820, BK + 40), (2620, BK + 40)]); shape(c, [(2330, BK - 214), (2820, BK - 214), (2820, BK - 184), (2330, BK - 184)], 'brick', 8, 321)
    for x in (2380, 2520): box(c, x, BK - 160, 120, 74, 'orange', 6, 322); c.arc(x + 60, BK - 122, 8, 0, 7); c.set_source_rgb(*C['yellow']); c.fill()
    # ceiling garland
    pts = [(x, CEIL + 34 + 30 * abs(math.sin((x - WX) / 120))) for x in range(WX + 10, 3300, 30)]; line(c, pts, 20, 323, 'ink', .9)
    for k, p in enumerate(pts[::2]): c.arc(p[0], p[1] + 12, 11, 0, 7); c.set_source_rgb(*C[('yellow', 'orange', 'paper')[(k + int(t * 2)) % 3]]); c.fill()
def cat(c, t):
    """black cat on the sideboard: asleep until the food fight, then it takes the ham"""
    x, y = 2430, BK - 214; aw = t > SPL; u = 0
    shape(c, blob(2540, y - 34, 56, 330, 10, 1.1, .62), 'skin' if t < 22 else 'paper', 7, 331) if t < 22 else shape(c, [(2510, y - 12), (2600, y - 26), (2606, y - 14), (2516, y)], 'paper', 6, 331); brush(c, (2470, y - 4), (2620, y - 4), 12, 332, 0, 'paper', .8)
    b = 3 * math.sin(t * 1.7); shape(c, [(x - 74, y), (x - 66, y - 44 - b), (x - 10, y - 66 - b), (x + 44, y - 48 - b), (x + 60, y)], 'ink', 6, 333); hx = x - 48 + (6 * math.sin(t * 7) if t > 22 else 0); hy = y - (62 if aw else 26)
    shape(c, [(hx - 32, hy + 22), (hx - 38, hy - 34), (hx - 18, hy - 20), (hx + 12, hy - 20), (hx + 30, hy - 36), (hx + 30, hy + 22)], 'ink', 5, 334)
    for q in (-14, 12):
        if aw: c.arc(hx + q, hy - 2, 7, 0, 7); c.set_source_rgb(*C['yellow']); c.fill(); c.arc(hx + q - 1, hy - 2, 3, 0, 7); c.set_source_rgb(*C['ink']); c.fill()
        else: brush(c, (hx + q - 7, hy), (hx + q + 7, hy), 4, 335, 0, 'yellow', .8)
def flame(c, x, y, t, k, s=1): u = 1 + .18 * math.sin(t * 11 + k * 2); shape(c, [(x - 9 * s, y), (x - 2 * s + 3 * math.sin(t * 7 + k), y - 32 * s * u), (x + 9 * s, y)], 'yellow', 4, 340 + k)
def chandelier(c, t):
    X, Y0 = 1870, CEIL + 10; c.save(); c.translate(X, Y0); c.rotate(ch_angle(t)); L = 385
    brush(c, (0, 0), (0, L - 60), 8, 350, 0, 'ink', .9); shape(c, [(-26, L - 70), (26, L - 70), (16, L + 40), (0, L + 66), (-16, L + 40)], 'yellow', 8, 351)
    for d in (-1, 1): line(c, [(0, L + 30), (d * 90, L + 44), (d * 190, L + 10), (d * 190, L - 18)], 15, 352 + d, 'yellow', .9); line(c, [(0, L + 26), (d * 60, L + 20), (d * 100, L - 18)], 13, 355 + d, 'yellow', .9)
    for k, x in enumerate((-190, -100, 100, 190)): shape(c, [(x - 11, L - 66), (x + 11, L - 66), (x + 11, L - 18), (x - 11, L - 18)], 'paper', 6, 358 + k); flame(c, x, L - 68, t, k)
    c.restore(); g = cairo.RadialGradient(X, Y0 + L, 30, X, Y0 + L, 460); g.add_color_stop_rgba(0, *C['yellow'], .3); g.add_color_stop_rgba(1, *C['yellow'], 0); c.set_source(g); c.arc(X, Y0 + L, 460, 0, 7); c.fill()
def chairs(c, t):
    for x in SEAT.values():
        shape(c, [(x - 82, BK + 40), (x - 92, GY - 400), (x - 50, GY - 440), (x, GY - 424), (x + 50, GY - 440), (x + 92, GY - 400), (x + 82, BK + 40)], 'navy', 10, 360 + x)
        shape(c, [(x - 58, GY - 210), (x - 62, GY - 380), (x, GY - 392), (x + 62, GY - 380), (x + 58, GY - 210)], 'brick', 7, 361 + x)
def candle_h(t): return lin(t, [(0, 92), (6.2, 88), (9.9, 34), (T, 30)])
def table_big(c, t):
    q = 7 * math.exp(-max(0, t - WAR) * 7) * math.sin(t * 50) if t > WAR else 0; c.save(); c.translate(0, q)
    flat(c, [(TL - 60, GY + 44), (TR + 10, GY + 44), (TR - 60, GY + 84), (TL - 150, GY + 84)], 'ink', .22)
    shape(c, [(TL, TT), (TR, TT), (TR + 14, GY + 30), (TR - 100, GY + 46), (TR - 230, GY + 30), (TR - 370, GY + 48), (TL + 330, GY + 32), (TL + 200, GY + 48), (TL + 90, GY + 30), (TL - 14, GY + 44)], 'paper', 11, 370)
    for x in (TL + 90, TL + 230, TL + 400, TL + 560, TL + 720): brush(c, (x, TT + 30), (x - 6, GY + 26), 6, 371 + x, 0, 'navy', .3)
    flat(c, [(TL + 4, TT + 4), (TR - 4, TT + 4), (TR - 2, TT + 24), (TL + 2, TT + 24)], 'brick'); line(c, [(TL + 10 + 40 * k, TT + (24 if k % 2 else 44)) for k in range(21)], 7, 373, 'brick', .8)
    # places, roast, candles, gravy
    for x in SEAT.values(): shape(c, blob(x, TT - 4, 52, 380, 10, 1.1, .16), 'yellow', 6, 381)
    if t < WAR + 5: shape(c, blob(1870, TT - 42, 66, 382, 11, 1.2, .6), 'skin', 9, 383, [(1880, TT - 140), (2000, TT - 140), (2000, TT), (1860, TT)]); [shape(c, [(1870 + d * 60, TT - 52), (1870 + d * 104, TT - 78), (1870 + d * 100, TT - 48), (1870 + d * 64, TT - 28)], 'skin', 7, 384 + d) for d in (-1, 1)]; brush(c, (1772, TT - 5), (1968, TT - 5), 15, 386, 0, 'teal', .8)
    for k, x in enumerate((1680, 2058)):
        h = candle_h(t); shape(c, [(x - 12, TT - 20 - h), (x + 12, TT - 20 - h), (x + 13, TT - 14), (x - 13, TT - 14)], 'brick', 6, 388 + k); shape(c, [(x - 30, TT), (x - 20, TT - 18), (x + 20, TT - 18), (x + 30, TT)], 'yellow', 6, 390 + k); flame(c, x, TT - 22 - h, t, 7 + k, 1.1)
        if h < 60: shape(c, blob(x + 16, TT - 16, 20, 392 + k, 7, 1, .7), 'brick', 5, 394 + k)
    shape(c, [(1706, TT - 40), (1700, TT - 54), (1772, TT - 46), (1764, TT - 8), (1716, TT - 8)], 'paper', 7, 396); line(c, [(1764, TT - 40), (1784, TT - 36), (1766, TT - 16)], 7, 397)
    if t > GRAVY: shape(c, blob(1740, TT + 2, 46, 398, 9, 1.5, .22), 'brick', 5, 399); roll(c, 1737, TT - 52, .8, .3) if t < BOP + 10 else None
    if t < 18.7: shape(c, [(2090, TT - 26), (2180, TT - 26), (2166, TT), (2104, TT)], 'teal', 6, 400); shape(c, blob(2135, TT - 30, 46, 401, 9, 1.05, .34), 'yellow', 6, 402)
    if t < WAR: mash(c, 1985, TT)
    c.restore()
def mash(c, x, y, s=1): c.save(); c.translate(x, y); c.scale(s, s); shape(c, blob(0, -46, 44, 403, 9, 1, .7), 'paper', 6, 404); shape(c, [(-54, -40), (54, -40), (34, 0), (-34, 0)], 'teal', 7, 405); c.restore()
def arch(c, t):
    top = GY - 520
    shape(c, [(WX - 34, CEIL - 60), (WX + 34, CEIL - 60), (WX + 34, top), (WX - 34, top)], 'brick', 10, 410, [(WX + 4, CEIL - 80), (WX + 60, CEIL - 80), (WX + 60, top + 10), (WX + 4, top + 10)])
    shape(c, [(WX - 56, top - 26), (WX + 56, top - 26), (WX + 46, top + 14), (WX - 46, top + 14)], 'paper', 8, 411)
    for k in range(9): a = k * 2 * math.pi / 9; shape(c, blob(WX + 52 * math.cos(a), top - 150 + 58 * math.sin(a), 22, 412 + k, 6), 'teal', 5, 420 + k)
    shape(c, [(WX, top - 90), (WX - 34, top - 112), (WX - 34, top - 68)], 'orange', 5, 430); shape(c, [(WX, top - 90), (WX + 34, top - 112), (WX + 34, top - 68)], 'orange', 5, 431)
    shape(c, [(WX, CEIL - 40), (3300, CEIL - 40), (3300, CEIL + 16), (WX, CEIL + 16)], 'paper', 9, 432); flat(c, [(WX, -900), (3300, -900), (3300, CEIL - 38), (WX, CEIL - 38)], 'ink')
def floors(c, t):
    flat(c, [(-500, BK), (WX, BK), (WX, 2900), (-500, 2900)], 'skin')                      # kids: checker lino
    for j in range(9):
        y0, y1 = BK + 14 * j * (j + 2) * .8, BK + 14 * (j + 1) * (j + 3) * .8
        for i in range(-3, 14):
            if (i + j) % 2: k0, k1 = 1 + .06 * j, 1 + .06 * (j + 1); X = lambda i_, k: 560 + (i_ * 140 - 640) * k; flat(c, [(min(WX, X(i, k0)), y0), (min(WX, X(i + 1, k0)), y0), (min(WX, X(i + 1, k1)), y1), (min(WX, X(i, k1)), y1)], 'brick', .55)
    flat(c, [(WX, BK), (3300, BK), (3300, 2900), (WX, 2900)], 'brick')
    for k in range(-2, 16): x = WX + 150 * k; brush(c, (max(WX, x), BK), (max(WX, x - 330), 2100), 6, 440 + k, 0, 'ink', .3)
    shape(c, [(1380, GY + 6), (2440, GY + 6), (2380, GY + 176), (1270, GY + 176)], 'navy', 9, 460); line(c, [(1410, GY + 24), (2404, GY + 24), (2352, GY + 156), (1318, GY + 156), (1410, GY + 24)], 7, 461, 'yellow', .7)
    brush(c, (-500, BK), (3300, BK), 9, 462, 0, 'ink', .7); flat(c, [(WX - 34, BK), (WX + 34, BK), (WX - 60, 2100), (WX - 190, 2100)], 'ink', .55)

# ------------------------------------------------------------ food in the air
def roll(c, x, y, s=1, a=0): c.save(); c.translate(x, y); c.rotate(a); c.scale(s, s); shape(c, blob(0, 0, 31, 470, 10, 1.2, .82), 'skin', 8, 471, [(4, -40), (50, -40), (50, 40), (-6, 40)]); [brush(c, (-14 + 14 * k, -16), (-4 + 14 * k, 2), 5, 472 + k, 0, 'brick', .5) for k in range(3)]; c.restore()
def arc(t, t0, p, t1, q, h): u = clamp((t - t0) / (t1 - t0)); return lerp(p[0], q[0], u), lerp(p[1], q[1], u) - 4 * h * u * (1 - u)
HIT = (555, GY - 372)
def flight(t):
    """(x, y) of the hero roll or None"""
    if W1 <= t < W1 + .22: return arc(t, W1, (568, KT - 70), W1 + .22, HIT, 60)
    if W1 + .22 <= t < GRAVY: return arc(t, W1 + .22, HIT, GRAVY, (1737, TT - 50), 330)
    if BOP - .8 <= t < BOP: return arc(t, BOP - .8, (700, GY - 420), BOP, (1762, GY - 420), 120)
    if BOP <= t < BOP + .55: return arc(t, BOP, (1762, GY - 420), BOP + .55, (1900, TT - 90), 150)
    if W2 <= t < CHN: return arc(t, W2, (568, KT - 70), CHN, (1690, GY - 800), 170)
    if CHN <= t < BUN: return arc(t, CHN, (1690, GY - 800), BUN, (2155, GY - 506), 190)
    if ALONE <= t < ALONE + 1.05: return arc(t, ALONE, (870, GY - 330), ALONE + 1.05, (1700, TT - 28), 300)
    if ALONE + 1.05 <= t < ALONE + 1.4: return arc(t, ALONE + 1.05, (1700, TT - 28), ALONE + 1.4, (1650, TT - 28), 34)
    return None
def food(c, t):
    p = flight(t)
    if p: roll(c, *p, 1.05, t * 9)
    if BOP + .55 <= t: roll(c, 1902, TT - 92, .9, .5) if t < DISH else None
    if t >= ALONE + 1.4: roll(c, 1650, TT - 28, 1.0, .4)
    if PIE <= t < SPL: x, y = arc(t, PIE, (2090, GY - 330), SPL, (1980, GY - 350), 14); pie(c, x, y, -1.2)
    for t0, x, y, n, col in ((GRAVY, 1740, TT - 50, 16, 'brick'), (SPL, 1965, GY - 350, 22, 'paper'), (BUN, 2155, GY - 500, 7, 'skin'), (W1 + .22, *HIT, 6, 'skin'), (BOP, 1775, GY - 410, 7, 'skin')):
        v = (t - t0) / .7
        if 0 < v < 1:
            for k in range(n): r = random.Random(k + int(t0 * 9)); a = r.uniform(-2.9, -.2); sp = r.uniform(120, 340); c.arc(x + sp * v * math.cos(a), y + sp * v * math.sin(a) + 420 * v * v, r.uniform(7, 16) * (1 - .6 * v), 0, 7); c.set_source_rgb(*C[col]); c.fill_preserve(); c.set_source_rgb(*C['ink']); c.set_line_width(3); c.stroke()
def pie(c, x, y, a=0): c.save(); c.translate(x, y); c.rotate(a); shape(c, blob(0, -14, 56, 480, 10, 1.05, .4), 'paper', 7, 481); shape(c, [(-62, -8), (62, -8), (44, 20), (-44, 20)], 'yellow', 8, 482); c.restore()
LOBS = [((330, GY - 250), (1010, GY - 300)), ((1010, GY - 330), (170, GY - 330)), ((560, GY - 280), (900, GY - 360)), ((160, GY - 320), (870, GY - 380)), ((880, GY - 360), (320, GY - 240)), ((1010, GY - 330), (560, GY - 290))]
def fight(c, t):
    """rolls, peas and mash crossing over the little table; every hit leaves a splat on the wall"""
    if t < 20.7: return
    for k in range(int((min(t, 25.4) - 20.7) / .16) + 1):
        t0 = 20.7 + .16 * k; u = (t - t0) / .55; a, b = LOBS[(k * 5 + k // 6) % 6]
        if 0 <= u < 1:
            x, y = arc(t, t0, a, t0 + .55, b, 170 + 40 * (k % 3))
            if k % 3 == 0: roll(c, x, y, .8, t * 12)
            elif k % 3 == 1: shape(c, blob(x, y, 26, 490 + k % 5, 8), 'paper', 6, 491)
            else: [(c.arc(x + 22 * math.cos(q * 2.1 + t * 5), y + 20 * math.sin(q * 2.1), 9, 0, 7), c.set_source_rgb(*C['teal']), c.fill_preserve(), c.set_source_rgb(*C['ink']), c.set_line_width(3), c.stroke()) for q in range(4)]
def splats(c, t):
    for k in range(13):
        t0 = 20.9 + .22 * k; u = clamp((t - t0) / .1)
        if u > 0: r = random.Random(k + 500); x = 60 + (k * 397) % 1000; y = GY - 640 + r.uniform(0, 330); y = max(y, roof_y(x) + 90); col = ('paper', 'brick', 'teal')[k % 3]; R = r.uniform(26, 46) * u; shape(c, blob(x, y, R, 510 + k, 11, 1.1, .9), col if col != 'paper' else 'skin', 6, 520 + k); brush(c, (x, y), (x + 4, y + R * 1.3 + 30 * clamp((t - t0) / 3)), 14, 530 + k, 0, col if col != 'paper' else 'skin', .8)
def plates(c, t):
    """the dishes fly in from the kids' corner and stack up in front of him"""
    X = (1745, 1880, 2010, 2130)
    for k in range(20):
        t0 = DISH + .062 * k; j = k % 4; lv = k // 4
        if t < t0 - .45: continue
        q = (X[j] + 6 * math.sin(k * 2.3), TT - 12 - 25 * lv)
        x, y = arc(t, t0 - .45, (1000, GY - 520), t0, q, 170); e = t - t0
        if e > 0: x += (3 + 1.2 * lv) * math.sin(t * 9 + j) * math.exp(-max(0, t - 25.3) * 1.5)
        c.save(); c.translate(x, y); c.rotate(0 if e > 0 else (t - t0) * 9)
        if lv == 4: shape(c, [(-44, -34), (44, -34), (30, 10), (-30, 10)], ('teal', 'brick', 'orange', 'yellow')[j], 7, 540 + k)
        else: shape(c, [(-66, -8), (66, -8), (40, 12), (-40, 12)], ('paper', 'skin')[(k + lv) % 2], 7, 540 + k); shape(c, blob(-20 + 30 * (k % 2), -10, 18, 545 + k, 7, 1.4, .5), ('brick', 'teal', 'yellow')[k % 3], 4, 546)
        c.restore()
def pot_xy(t, hy): x, y = arc(t, POT - .55, (1000, GY - 500), POT, (SEAT['SON'], hy), 260); return x, y

# ------------------------------------------------------------ cast
def hop(t, t0, d): return clamp((t - t0) / d)
def son(c, t):
    s = KS; x = 550; y = GY - 46; side = False; st = step = 0; lean = 0; tilt = .02 * math.sin(t * 2); hands = ((-.15, .8), (.15, .8)); ey, mt, lk, br = 'open', 'flat', (.6, 0), 0; dy = 0
    if t < 1.5:
        ey, mt, lk, br = 'angry', speak(t, 'shout', [(.05, .95)]), (.7, -.1), -.3; hands = ((-.6, -.55 + .14 * math.sin(t * 24)), (.6, -.55 - .14 * math.sin(t * 24))); dy = -14 * abs(math.sin(t * 12)) * (t < 1)
        e = t - W1 - .22
        if e > 0: ey, mt, lk = 'shock', 'o', (.5, -.6); hands = ((-.3, .4), (.3, .4)); dy = 20 * math.exp(-e * 9); tilt = .16 * math.exp(-e * 5)
    elif t < JMP - .7:
        x = lin(t, [(1.5, 550), (1.95, 900), (3.0, 1392)]); u = hop(t, 1.5, .45); y = lerp(GY - 46, GY + 26, u); dy = -210 * u * (1 - u) * 4 * .8
        if t < 3.0: side = True; st = 32 if u >= 1 else 8; step = t * 22; lean = .2; ey, mt = 'open', 'shout'; hands = ((-.4, .1), (.6, -.3))
        else: ey, mt, lk, br = 'open', speak(t, 'smirk', [(2.95, 3.85)]), (.9, -.45), .5; hands = ((-.08, .32), (.08, .32)) if t < 3.9 else ((-.12, .7), (.12, .7)); tilt = .08 * math.sin(t * 9)
    elif t < JMP: x = 1392; y = GY + 26; ey, mt, lk = 'happy', 'teeth', (.8, -.3); hands = ((-.5, -.5), (.5, -.5)); dy = -34 * abs(math.sin((t - 4.05) * 9))
    elif t < JMP + .5: u = hop(t, JMP, .5); x = lerp(1392, SEAT['SON'], u); y = lerp(GY + 26, GY + 70, u); dy = -250 * 4 * u * (1 - u); ey, mt = 'happy', speak(t, 'shout', [(4.75, 5.4)]); hands = ((-.55, -.6), (.55, -.6)); lk = (0, 0)
    else:
        x = SEAT['SON']; up = ease((t - 5.65) / .1) + ease((t - 5.95) / .1) + ease((t - 6.25) / .1); y = GY + 70 - 41 * up - 10 * sum(math.sin(math.pi * clamp((t - q) / .22)) for q in (5.65, 5.95, 6.25)); lk = (0, -.2)
        if t < 5.65: ey, lk = 'open', (.7 * math.sin(t * 7), -.1); mt = 'flat'
        elif t < 6.6: ey, mt = 'happy', 'teeth'
        elif t < 7.6: ey, mt, lk = 'open', 'smirk', (.9, -.1); hands = ((-.12, .42), (.12, .42))
        elif t < 8.7: ey, mt, lk = 'open', 'flat', (.9, -.1); hands = ((-.12, .42), (.12, .42)); tilt = .05
        elif t < 9.75: ey, mt, lk = 'squint', 'flat', (.6, 0); tilt = .14; hands = ((-.12, .42), (-.02, .0))
        elif t < 10.85: ey, mt, lk = 'squint', speak(t, 'frown', [(9.8, 10.7)]), (0, .1); tilt = .17; hands = ((-.12, .42), (-.02, .0)); br = .3
        elif t < BOP + .4: ey, mt, lk = 'open', 'o', (-.9, 0); y += 34 * ease((t - BOP + .16) / .1); hands = ((-.12, .42), (.12, .42))
        elif t < 14.6: ey, mt, lk, br = 'open', 'smirk', ((.8, -.2) if t < 12.7 else (-.9, 0)), .2; hands = ((-.12, .42), (.12, .42))
        elif t < W2 + .7: ey, mt, lk = 'open', 'flat', (-.9, 0)
        elif t < WAR: ey, mt, lk, br = 'shock', 'o', ((.9, -.4) if t > CHN + .1 else (-.4, -.7)), .4; hands = ((-.2, .1), (.2, .1))
        elif t < ALONE + .6: ey, mt, lk = 'shock', 'o', (-.9, 0); hands = ((-.12, .42), (.12, .42))
        elif t < DISH - .3:
            ey, lk = 'open', ((.9, 0) if t < 23.3 else (-.9, 0)); mt = speak(t, 'flat', [(23.45, 24.0)]); hands = ((-.12, .42), (.12, .42))
        elif t < POT: ey, mt, lk = 'shock', 'o', ((-.8, -.4) if t < 24.5 else (.9, -.1)); hands = ((-.35, -.1), (.35, -.1)); y -= 8 * abs(math.sin(t * 25))
        else: ey, mt, lk, br = 'open', speak(t, 'shout', [(POT + .1, 26.3)]), (0, -.3), .6; hands = ((-.5, -.25), (.5, -.25)); y += 24 * math.exp(-(t - POT) * 9); tilt = .05 * math.sin(t * 20) * math.exp(-(t - POT) * 3)
    seated = JMP + .25 <= t or t < 1.5
    put(c, SON, x, y + dy, s, shadow=not seated and dy > -30, side=side, step=step, stride=st, lean=lean, tilt=tilt, hands=hands, hd=dict(eyes=ey, mth=mt) if side else dict(eyes=blink(t, ey, 44), mth=mt, look=lk, brow=br), prop=napkin if seated and t > 5 else None)
    if t > POT - .55:
        hx, hy = head_at(SON, x, y, s); px, py = pot_xy(t, hy - 44)
        if t >= POT: px, py = hx, hy - 44
        c.save(); c.translate(px, py); c.rotate((t - POT) * 9 if t < POT else .1 + .05 * math.sin(t * 20) * math.exp(-(t - POT) * 3)); shape(c, [(-86, 6), (-78, -78), (78, -78), (86, 6)], 'navy', 10, 560, [(20, -90), (110, -90), (110, 20), (30, 20)]); brush(c, (-94, 4), (94, 4), 16, 561, 0, 'ink', .9); brush(c, (84, -44), (180, -62), 18, 562, 0, 'ink', .9); c.restore()
def napkin(c, tor): shape(c, [(-44, -4), (44, -4), (30, 40), (0, 78), (-30, 40)], 'paper', 7, 565)
def twin(c, t, k):
    s = TS; o = k * 1.7; x = 330; y = GY - 22; ey, mt, lk, br = 'happy', 'teeth', (.5, 0), 0; tilt = .07 * math.sin(t * 6 + o); hands = ((-.2, .5), (.2, .5))
    if k: x = 772 if t < 6 else 548
    if t < 1.5:
        if k: hands = ((-.4, .72 if t > W1 - .02 else -.8), (.35, -.4)); lk = (-.6, 0); ey = 'happy' if t > W1 else 'open'; mt = 'teeth'
        elif t > W1: hands = ((-.55, -.7), (.55, -.7))
    elif t < 6: hands = ((-.55, -.7 + .2 * math.sin(t * 20)), (.55, -.7 - .2 * math.sin(t * 20))); lk = (.9, 0)
    elif t < ARR - .5: hands = ((-.5, -.5 + .3 * math.sin(t * 16 + o)), (.5, -.5 - .3 * math.sin(t * 16 + o))); lk = (.3, 0)
    elif t < 15.0: ey, mt, lk, tilt = 'shock', 'flat', (.9, -.55), 0; hands = ((-.12, .55), (.12, .55))
    elif t < W2: ey, mt, lk, br = 'open', 'o' if t > 15.4 else 'flat', (.9, -.3), .4; hands = ((-.12, .55), (.12, .55))
    elif t < 19: ey, mt = 'happy', 'shout'; hands = ((-.55, -.7), (.55, -.7)); lk = (.9, -.4)
    else: hands = ((-.55, -.4 + .5 * math.sin(t * 13 + o)), (.55, -.4 + .5 * math.sin(t * 13 + o + 3))); ey, mt = 'happy', 'shout' if int(t * 4 + k) % 2 else 'teeth'
    y -= 20 * abs(math.sin(t * 7 + o)) * (t < 1.5 or 6 < t < ARR - .5 or t > W2)
    put(c, TWIN, x, y, s, shadow=False, tilt=tilt, hands=hands, hd=dict(eyes=blink(t, ey, 11 + 20 * k), mth=mt, look=lk, brow=br))
def messy(col, k0, n, R, hy, sd):
    """dried drops / cream that stay on a face for the rest of the film"""
    def f(c):
        for k in range(n): r = random.Random(k + sd); a = r.uniform(0, 6.28); shape(c, blob(R * .78 * math.cos(a), hy + R * .72 * math.sin(a), r.uniform(9, 17), sd + k, 7), col, 4, sd + 20 + k)
    return f
def dad_x(t): return lin(t, [(12.5, SEAT['DAD']), (12.7, 1740), (ARR - .1, 880), (ARR + .1, 872)])
def dad(c, t):
    s = DS; x = SEAT['DAD']; y = GY + 22; side = flip = False; st = step = lean = 0; tilt = .02 * math.sin(t * 2); hands = ((-.16, .55), (.16, .55)); ey, mt, lk, br = 'open', 'flat', (.6, 0), 0
    if t < GRAVY: ey, mt = 'happy', 'smirk'; lk = (.8, 0)
    elif t < 3.0: ey, mt, lk = 'shock', 'o', (0, .2); hands = ((-.4, -.2), (.4, -.2))
    elif t < 3.9: ey, mt, lk = 'squint', 'flat', (-.9, .2)
    elif t < 4.7: ey, mt, lk = 'squint', speak(t, 'smirk', [(3.92, 4.55)]), (-.9, .2); hands = ((-.5, .15), (.16, .55))
    elif t < 7.4: ey, mt, lk = 'open', 'smirk', (-.8, 0) if t < 6.4 else (.9, 0)
    elif t < 8.65: ey, mt, lk = 'open', speak(t, 'flat', [(7.45, 8.5)]), (.1, 0); hands = ((-.16, .55), (.3, -.1 + .05 * math.sin(t * 8)))
    elif t < BOP: ey, mt, lk = 'squint', 'flat', (.7, 0)
    elif t < UP: ey, mt, lk = 'shock', 'o', (0, -.6); e = t - BOP; tilt = .2 * math.exp(-e * 5); y += 16 * math.exp(-e * 9)
    elif t < 12.6: y = lerp(GY + 22, GY - 30, ease((t - UP) / .15)); ey, mt, lk, br = 'angry', speak(t, 'shout', [(12.0, 12.55)]), (-.9, 0), -.4; hands = ((-.6, .0), (.3, .5))
    elif t < ARR: x = dad_x(t); side = flip = True; st = 32; step = t * 18; lean = .14; ey, mt = 'angry', 'flat'; y = lin(t, [(12.6, GY - 30), (13.0, GY - 30), (13.4, GY + 24)]); hands = ((-.2, .7), (.2, .7))
    else:
        x = dad_x(t); y = GY + 24
        if t < 14.9: ey, mt, lk, br = 'angry', 'frown', (-.8, .35), -.4; hands = ((-.02, .62), (.02, .62)); lean = -.03
        elif t < W2 - .1:
            ey, mt, lk, br = 'open', speak(t, 'smirk', [(14.95, 15.95)]), (-.8, .3), .4; hands = ((-.3, -.1 + .12 * math.sin(t * 9)), (.16, .7)); lean = -.06
            if t < 15.2: lk = (.8 if t < 15.05 else -.8, 0)
            if t > 15.8: hands = ((-.35, -.85), (.2, .6)); ey = 'happy'
        elif t < W2 + .5: ey, mt, lk = 'happy', 'teeth', (.8, -.5); hands = (reach(DAD, x, y, s, 756, KT - 6, False, False, -1), (.3, .1)); lean = -.08
        elif t < WAR + .4: ey, mt, lk = 'open', 'teeth', (.9, -.3); hands = ((-.5, -.6), (.5, -.6)) if BUN < t < 18.4 else ((-.15, .6), (.2, .5)); (t > BUN + 1) and (ey := 'shock')
        else: q = t * 11; ey, mt, lk = 'happy', 'shout' if int(t * 4) % 2 else 'teeth', (-.6 if int(t * 2) % 2 else .7, 0); hands = ((-.55, -.35 + .5 * math.sin(q)), (.5, -.35 + .5 * math.sin(q + 2))); y -= 18 * abs(math.sin(t * 7)); tilt = .08 * math.sin(t * 6)
    drops = messy('brick', 0, 7, 100, -DAD['neck'] - .78 * DAD['R'], 570) if t > GRAVY + .04 and not side else None
    c.save(); flipx(c, x, flip); put(c, DAD, x, y, s, shadow=t > 13.2, side=side, step=step, stride=st, lean=lean, tilt=tilt, hands=hands, hd=dict(eyes=blink(t, ey, 3), mth=mt) if side else dict(eyes=blink(t, ey, 3), mth=mt, look=lk, brow=br), prop=(lambda q, tor: drops(q)) if drops else None); c.restore()
def mom_x(t): return lin(t, [(WAR + .15, SEAT['MOM']), (21.15, 1035)])
def gran_x(t): return lin(t, [(WAR + .1, SEAT['GRAN']), (21.75, 150)])
def cream(c, tor, t):
    R = MOM['R']; hy = -MOM['neck'] - .78 * R; e = t - SPL
    if e < .72: dy = 60 * ease((e - .45) / .27); shape(c, blob(0, hy + 6 + dy, R * .98, 580, 13, 1.0, 1.0), 'paper', 9, 581); shape(c, blob(6, hy + 8 + dy * 1.6, R * .55, 582, 9), 'yellow', 7, 583)
    messy('paper', 0, 9, R, hy, 590)(c); shape(c, blob(0, hy - R * 1.0, 46, 584, 9, 1.4, .6), 'paper', 7, 585)
def mom(c, t):
    s = MS; x = SEAT['MOM']; y = GY + 26; side = flip = False; st = step = lean = 0; tilt = .02 * math.sin(t * 2 + 2); hands = ((-.16, .55), (.16, .55)); ey, mt, lk, br = 'open', 'flat', (.8, 0), 0; bowl = False
    if GRAVY < t < 3.6: ey, mt, lk = 'shock', 'o', (-.9, .1)
    elif t < 6.4: ey, mt, lk = 'happy', 'smirk', (-.9, .1)
    elif t < 8.6: lk = (.9, 0) if t < 7.4 else (-.8, 0); ey = 'squint'; mt = 'smirk'
    elif t < 9.8: ey, mt, lk = 'happy' if t < 9 else 'open', speak(t, 'teeth', [(8.7, 9.6)]), (.1, 0); hands = ((-.35, -.05), (.35, -.05 + .06 * math.sin(t * 9)))
    elif t < BOP: ey, lk = 'closed' if 10 < t < 10.7 else 'open', (-.9, 0)
    elif t < UP + 2: ey, mt, lk = 'shock', 'o', (-.9, 0)
    elif t < BUN: ey, mt, lk, br = 'squint', 'frown', (-.9, 0), -.2
    elif t < 18.3: ey, mt, lk = 'shock', 'o', (.9, -.3)
    elif t < SPL: y = lerp(GY + 26, GY - 26, ease((t - 18.3) / .15)); ey, mt, lk, br = 'angry', 'shout', (-.8, 0), -.4; hands = ((-.55, -.5), (.55, -.5))
    elif t < WAR + .15:
        y = GY - 26; e = t - SPL; tilt = -.22 * math.exp(-e * 4); ey, mt, lk = 'shock' if e < .74 else 'angry', 'flat' if e < .72 else 'shout', (0, 0); br = -.3; hands = ((-.4, .1), (.4, .1)) if e < .7 else ((-.5, -.55), (.5, -.55))
    elif t < 21.15: x = mom_x(t); side = flip = True; st = 34; step = t * 22; lean = .16; ey, mt = 'angry', 'shout'; hands = ((.4, -.1), (.5, -.1)); y = lin(t, [(20.4, GY - 26), (20.8, GY + 20)]); bowl = True
    else: x = 1035; y = GY + 20; q = t * 10; ey, mt, lk = 'happy', 'teeth' if int(t * 3) % 2 else 'shout', (-.8, 0); hands = ((-.5, -.5 + .55 * math.sin(q)), (.35, .15)); y -= 14 * abs(math.sin(t * 6)); tilt = .07 * math.sin(t * 5); bowl = True
    c.save(); flipx(c, x, flip)
    put(c, MOM, x, y, s, shadow=t > 20.6, side=side, step=step, stride=st, lean=lean, tilt=tilt, hands=hands, hd=dict(eyes=ey, mth=mt) if side else dict(eyes=blink(t, ey, 7), mth=mt, look=lk, brow=br), prop=(lambda q, tor: cream(q, tor, t)) if t >= SPL and not side else None)
    if bowl: mash(c, x + (125 if side else 118), y - s * 345 + (26 if side else 90), .9)
    c.restore()
def gran(c, t):
    s = GS; x = SEAT['GRAN']; y = GY - 38; side = flip = False; st = step = lean = 0; tilt = .03 * math.sin(t * 1.6 + 1); hands = ((-.18, .5), (.18, .5)); ey, mt, lk, br = 'happy', 'smirk', (-.8, 0), .2
    if GRAVY < t < 3.6: ey, mt = 'open', 'o'
    elif t < 6.2: pass
    elif t < 7.4: ey, mt, lk = 'open', speak(t, 'flat', [(6.3, 7.25)]), (-.5, 0); hands = ((-.18, .5), (.35, .05 + .06 * math.sin(t * 9)))
    elif t < BOP: ey, mt = ('closed', 'flat') if t > 9 else ('open', 'flat'); tilt = .12 * clamp((t - 9) * 2)
    elif t < 16.5: ey, mt = 'open', 'flat'; lk = (-.9, 0)
    elif t < BUN: ey, mt, lk = 'shock', 'o', (-.4, -.8)
    elif t < 18.65:
        e = t - BUN; ey, mt, lk = ('shock', 'flat', (0, -.7)) if e < .3 else ('squint', speak(t, 'smirk', [(17.88, 18.55)]), (-.9, 0)); y += 16 * math.exp(-e * 9); br = 0
        if t > 18.45: hands = ((.0, -.45), (.45, -.45)); ey = 'angry'; br = -.4
    elif t < WAR + .1: y = GY - 66; ey, mt, lk = ('angry', 'teeth', (-.9, 0)) if t < SPL + .1 else ('shock', 'o', (-.9, 0)) if t < 19.5 else ('happy', 'teeth', (-.9, 0)); hands = ((-.95, -.1), (-.2, .3)) if t < 19.4 else ((-.45, -.4), (.45, -.4))
    elif t < 21.75: x = gran_x(t); side = flip = True; st = 32; step = t * 27; lean = .2; ey, mt = 'open', 'smirk'; hands = ((.3, -.4), (.5, -.5)); y = lin(t, [(20.55, GY - 66), (20.9, GY + 48)])
    else: x = 150; y = GY + 20; q = t * 12; lk = (.8, 0); mt = 'teeth' if int(t * 3) % 2 else 'smirk'; hands = ((-.45, -.35 + .5 * math.sin(q)), (.45, -.35 + .5 * math.sin(q + 2.5))); y -= 16 * abs(math.sin(t * 6.4))
    c.save(); flipx(c, x, flip); put(c, GRAN, x, y, s, shadow=t > 20.8, side=side, step=step, stride=st, lean=lean, tilt=tilt, hands=hands, hd=dict(eyes=ey, mth=mt) if side else dict(eyes=blink(t, ey, 23), mth=mt, look=lk, brow=br), prop=bunroll(t, side)); c.restore()
def bunroll(t, side):
    if t < BUN: return None
    def f(c, tor): R = GRAN['R']; roll(c, -.5 * R if side else .05 * R, -GRAN['neck'] - .78 * R - 1.78 * R, 1.5, -.15)
    return f

# ------------------------------------------------------------ camera + frame
def fg(c, cx, z):
    """dark silhouettes near the lens: a poinsettia, a chair back, a candlestick"""
    for x, k in ((-160, 0), (1000, 1), (1640, 2), (2330, 0)):
        px = 540 + (x - cx) * 1.45 * z
        if -330 < px < 1420:
            if k == 0:
                for j in range(7): a = -2.7 + j * .37; c.save(); c.translate(px, 1900); c.rotate(a); shape(c, [(20, -20), (110, -44), (190, 0), (110, 44), (20, 20)], 'ink', 0, 600 + j); c.restore()
            elif k == 1: shape(c, [(px - 120, 1930), (px - 132, 1700), (px - 90, 1670), (px + 90, 1670), (px + 132, 1700), (px + 120, 1930)], 'ink', 0, 610); flat(c, [(px - 86, 1720), (px + 86, 1720), (px + 80, 1760), (px - 80, 1760)], 'navy')
            else: shape(c, [(px - 80, 1930), (px - 60, 1890), (px - 18, 1870), (px - 16, 1780), (px + 16, 1780), (px + 18, 1870), (px + 60, 1890), (px + 80, 1930)], 'ink', 0, 611)
CAMX = [(0, 575), (1.05, 590), (2.5, 1660), (3.4, 1625), (4.7, 1640), (6.4, 1850), (10.4, 1840), (11.7, 1770), (12.5, 1745), (14.1, 640), (W2 - .1, 640), (17.75, 1945), (19.0, 1960), (19.8, 1930), (21.4, 590), (ALONE - .05, 585), (23.55, 1700), (24.4, 1745), (T, 1735)]
CAMZ = [(0, 1.16), (1.05, 1.12), (2.5, 1.0), (4.7, 1.06), (6.4, 1.14), (10.4, 1.22), (12.4, 1.08), (14.1, 1.04), (15.9, 1.16), (17.3, .96), (18.7, 1.14), (19.8, 1.06), (21.4, .95), (22.3, .96), (23.5, 1.06), (T, 1.2)]
SUBS = [(0, 1.0, '"I\'m NOT a KID!!"', 128), (1.22, 1.7, '*BOINK*', 84), (GRAVY, 2.95, '*SPLOOSH*', 104), (2.97, 3.88, '"PLEEEASE?!"', 112), (3.92, 4.65, '"...FINE."', 88), (4.75, 5.6, '"YESSS!!"', 138),
        (6.3, 7.35, '"So... my KNEE."', 88), (7.45, 8.6, '"MORTGAGE rates..."', 88), (8.7, 9.7, '"...and NAPKINS."', 88), (9.8, 10.8, '"...is THIS it?"', 78), (10.88, 11.65, 'HAHAHA!!', 104), (BOP, 11.98, '*BONK*', 96), (12.0, 12.75, '"HEY!!!"', 150),
        (14.95, 16.08, '"...it\'s all in the WRIST."', 88), (W2, 16.9, '*FWOOOSH*', 118), (BUN, 17.86, '*plop*', 72), (17.88, 18.62, '"Oh... it\'s ON."', 92), (18.64, 18.98, '"STOP TH..."', 112), (SPL, 19.6, '*SPLAT!!*', 140), (19.75, 21.1, '"FOOD FIGHT!!!"', 150),
        (23.45, 24.05, '"...hello?"', 72), (24.12, 24.68, '"GROWN-UPS...', 112), (24.7, 25.28, '...do the DISHES!!"', 124), (POT, POT + .12, '*CLANG*', 110), (POT + .12, T, '"I\'m just a KID!!"', 118)]
def fast(t):
    if W1 < t < 2.4 or W2 < t < 17.4 or PIE < t < SPL + .1 or 19.95 < t < 21.3: return 1.0
    if 12.6 < t < 14.0 or ALONE < t < 23.3 or DISH - .4 < t < POT: return .6
    return 0
def SM(fn, c, t): M.smooth(sys.modules[__name__], fn, c, t)
def tw0(c, t): twin(c, t, 0)
def tw1(c, t): twin(c, t, 1)
def draw_subs(c, t):
    for a, b, st, sz in SUBS:
        if a <= t < b: sub(c, st, 1470, sz, clamp((t - a) / .16) * .6 + .4)
def render(f): return M.frame(lambda t, grain: render_t(t, grain, False), f / FPS, FPS, fast, draw_subs)
def render_t(t, grain=True, subs=True):
    ink.BOIL[0] = int(t * 2); s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
    cx, z = spline(t, CAMX), spline(t, CAMZ); cy = 890 + 60 * (z - 1); hw = 540 / z + 60; vis = lambda a, b: b > cx - hw and a < cx + hw
    q = sum(a * math.exp(-(t - t0) * 6) for t0, a in ((GRAVY, .5), (BOP, .5), (W2, .6), (SPL, 1.1), (POT, .9)) if t > t0)
    c.save(); c.translate(540 + 9 * q * math.sin(t * 47), 960 + 9 * q * math.sin(t * 39 + 1)); c.scale(z, z); c.translate(-cx, -cy)
    K, D = vis(-500, WX), vis(WX, 3300)
    if K: outside(c, t); kidroom(c, t); kidroof(c, t); splats(c, t)
    if D: dining(c, t); cat(c, t)
    floors(c, t)
    if D:
        chairs(c, t); chandelier(c, t)
        if t < 20.72: SM(gran, c, t)
        if t < 20.6: SM(mom, c, t)
        if t < 13.25: SM(dad, c, t)
        if t >= JMP + .25: SM(son, c, t)
        table_big(c, t); plates(c, t)
    if K:
        if t < 1.5: SM(son, c, t)
        SM(tw0, c, t); SM(tw1, c, t); table_kid(c, t)
    if vis(WX - 60, WX + 60) or D: arch(c, t)
    if 1.5 <= t < JMP + .25: SM(son, c, t)
    if t >= 20.6: SM(mom, c, t)
    if t >= 13.25: SM(dad, c, t)
    if t >= 20.72: SM(gran, c, t)
    fight(c, t); food(c, t)
    puff(c, t, SPL, 1965, GY - 340, 16, .6, 'paper', 3); puff(c, t, JMP + .5, 1580, GY - 160, 8, .4, 'paper', 5, 140); rings(c, t, BUN, 2155, GY - 500, .5); rings(c, t, POT, 1580, GY - 360, .5); rings(c, t, W1 + .22, *HIT, .4)
    c.restore(); fg(c, cx, z)
    if subs: draw_subs(c, t)
    if grain: ink.grain(s, 0)
    return s
M.lipsync(sys.modules[__name__])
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
