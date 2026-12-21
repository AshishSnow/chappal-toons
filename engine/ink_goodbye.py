"""INK one-shot: "OK, BYE!!" (ink_goodbye). ONE continuous take, side view of Grandma's street on a December afternoon:
the road with the big brick family wagon | snowy front yard (mailbox, pines, a frozen pond with a flock of geese) | the
porch under a steep snowy roof | Grandma's cutaway parlour (flower wallpaper, grandfather clock whose hands show the hours, armchair
with the cat, pie). Mom says BYE. Dad + kid sprint to the car. Mom does not come. The kid is sent back (buried in snow
while the sun sets), Dad leans on the horn: HOOONK (the geese panic and stampede over the porch - they keep talking), Dad carries Mom
out like a plank, still talking. Then Grandma asks Dad ONE question: "how's the CAR?" ...and the sun comes up again.
Carriers: the sprint, the kid's trudge back, the horn wave, the geese, Mom carried like a plank. Car / home = left, Grandma = right."""
import sys, subprocess
from ink import *
import ink
from ink_whisper import key, pick, spline
from ink_cocoa import put, blob
from ink_airport import lin, flipx
from ink_rink import speak, blink
import ink_motion as M
from ink_tree import star, puff, rings
NAME = 'ink_goodbye'; FPS = 30; T = 25.6; N = int(T * FPS)
GY = 1275; BK = GY - 100; WX = 1700; CEIL = GY - 700; EAVE = (1440, GY - 640); PEAK = (2320, GY - 1230)
KS, MS, DS, GS = .64, .66, .68, .68
RUN0, IN1 = 1.35, 3.3; OUT_K, AT_K = 5.0, 7.2; HONK = 11.6; WV = 640; GO = 12.95; LAND = 13.75; LIFT = 16.0; CAR2 = 18.1; ASK = 19.75; HOOD = 21.9; DAWN = 24.0
def hours(t): return lin(t, [(0, 0), (5.6, .15), (9.3, .5), (10.7, 3.2), (T, 3.6)])
def dark(t): return lin(t, [(0, 0), (9.3, .06), (10.7, 1), (23.1, 1), (24.1, 0)])
def drift(t): return lin(t, [(0, 0), (9.3, .05), (10.7, .3), (22.2, .34), (24.2, 1)])        # snow lying on the car
def fallphase(t): return lin(t, [(0, 0), (9.3, 9.3), (10.7, 21), (22.2, 32.5), (24.2, 50), (T, 51.4)])
def horn_e(t, x): return t - HONK - max(0, x - 400) / WV

# ------------------------------------------------------------ set: outside
def sky(c, t):
    d = dark(t); flat(c, [(-1400, -900), (WX, -900), (WX, BK), (-1400, BK)], 'teal')
    flat(c, [(-1400, GY - 520), (WX, GY - 560), (WX, BK), (-1400, BK)], 'yellow', .96 * (1 - d)); flat(c, [(-1400, GY - 330), (WX, GY - 350), (WX, BK), (-1400, BK)], 'orange', .7 * (1 - d))
    if t < 11: sx, sy = 1130, lin(t, [(0, GY - 560), (9.3, GY - 480), (10.5, GY - 60)])
    else: sx, sy = 70, lin(t, [(23.0, GY + 40), (24.4, GY - 700)])
    c.arc(sx, sy, 84, 0, 7); c.set_source_rgb(*C['orange' if t < 11 else 'yellow']); c.fill(); c.arc(sx, sy, 104, 0, 7); c.set_source_rgba(*C['yellow'], .25); c.fill()
    if d > 0:
        flat(c, [(-1400, -900), (WX, -900), (WX, BK), (-1400, BK)], 'navy', .93 * d)
        for k in range(40):
            r = random.Random(k + 70); c.arc(-1300 + r.random() * 3000, -600 + r.random() * 1200, r.uniform(2, 5), 0, 7); c.set_source_rgba(*C['paper'], d); c.fill()
        u = lin(t, [(10.4, 0), (11.6, .3), (22.2, .34), (23.6, 1)]); mx, my = 900 - 900 * u, GY - 560 - 460 * math.sin(math.pi * clamp(u * .9 + .08)) + 500 * max(0, u - .8) * 5 * .2
        c.arc(mx, my, 62, 0, 7); c.set_source_rgba(*C['paper'], d); c.fill(); c.arc(mx + 26, my - 14, 54, 0, 7); c.set_source_rgba(*C['navy'], d); c.fill()
    # hills + houses across the road
    shape(c, [(-1400, BK), (-1400, GY - 250), (-900, GY - 330), (-300, GY - 230), (250, GY - 340), (800, GY - 240), (1300, GY - 300), (WX, GY - 230), (WX, BK)], 'paper', 7, 30)
    flat(c, [(-1400, BK), (-1400, GY - 250), (-900, GY - 330), (-300, GY - 230), (250, GY - 340), (800, GY - 240), (1300, GY - 300), (WX, GY - 230), (WX, BK)], 'navy', .16 + .3 * d)
    for x, w_, h_, col, sd in ((-980, 300, 400, 'brick', 1), (-520, 260, 340, 'teal', 2), (-190, 300, 420, 'orange', 3)):
        shape(c, [(x, BK), (x, BK - h_ * .62), (x + w_ / 2, BK - h_), (x + w_, BK - h_ * .62), (x + w_, BK)], col, 8, 40 + sd)
        flat(c, [(x, BK), (x, BK - h_ * .62), (x + w_ / 2, BK - h_), (x + w_, BK - h_ * .62), (x + w_, BK)], 'navy', .35 * d)
        line(c, [(x - 24, BK - h_ * .58), (x + w_ / 2, BK - h_ - 6), (x + w_ + 24, BK - h_ * .58)], 30, 46 + sd, 'paper', .6)
        for i in range(2): box(c, x + w_ * (.2 + .38 * i), BK - h_ * .46, w_ * .2, 70, 'yellow' if d > .3 or i else 'navy', 6, 60 + sd * 4 + i)
def pine(c, t, x, h, sd):
    e = horn_e(t, x); sw = .05 * math.exp(-e * 2) * math.sin(e * 16) if e > 0 else 0
    c.save(); c.translate(x, BK + 10); c.rotate(sw); shape(c, [(-14, 0), (14, 0), (12, -60), (-12, -60)], 'brick', 6, sd)
    for k in range(4):
        y0 = -40 - h * .2 * k; hw = h * (.27 - .05 * k); shape(c, [(-hw, y0), (0, y0 - h * .34), (hw, y0)], 'teal', 8, sd + 1 + k, [(0, y0 - h * .4), (hw + 40, y0 - h * .4), (hw + 40, y0 + 20), (8, y0 + 20)])
        if e < .1: shape(c, [(-hw * .62, y0 - h * .13), (0, y0 - h * .34), (hw * .62, y0 - h * .13), (hw * .2, y0 - h * .17), (-hw * .2, y0 - h * .12)], 'paper', 5, sd + 6 + k)
    c.restore()
    if 0 < e - .1 < .7: u = (e - .1) / .7; [shape(c, blob(x + (k - 2) * h * .1, BK - h * .5 + h * .5 * u * u + 20 * k % 50, 34 * (1 - .3 * u), sd + k, 7), 'paper', 5, sd + 20 + k) for k in range(5)]
    if e > .7: shape(c, blob(x, BK + 14, h * .26, sd + 30, 9, 1.2, .25), 'paper', 6, sd + 31)
GEESE = [(1085, -46), (1190, -52), (1300, -48), (1395, -40), (1130, 4), (1250, 14), (1365, 20)]   # start x, depth
def goose(c, x, y, s=1.0, ph=0.0, run=0.0, up=1.0, beak=0.0, flap=0.0, flip=False, sd=0):
    """round navy goose, black neck, paper cheek; ph = leg phase, up = neck (0 pecking .. 1 tall), feet at (x, y)"""
    c.save(); flipx(c, x, flip); c.translate(x, y); c.scale(s, s); b = -7 * abs(math.sin(ph)) * run; c.translate(0, b)
    for k in (0, math.pi):
        fx = 24 * math.sin(ph + k) * run + (8 if k else -8); fy = -b - 14 * max(0, math.cos(ph + k)) * run; brush(c, (-4 if k else 4, -30), (fx, fy), 9, 700, 0, 'orange', .8); brush(c, (fx - 4, fy), (fx + 20, fy), 9, 701, 0, 'orange', .7)
    shape(c, [(-84, -86), (-52, -70), (-20, -92), (30, -88), (56, -62), (40, -30), (-6, -18), (-46, -34)], 'paper', 8, 702 + sd, [(-90, -46), (60, -40), (60, 0), (-90, 0)]); shape(c, [(16, -34), (46, -34), (56, -60), (34, -52)], 'paper', 4, 703)
    hx, hy = lerp(92, 66, up), lerp(-14, -156, up); line(c, [(40, -66), (lerp(74, 58, up), lerp(-66, -108, up)), (hx, hy)], 25, 704, 'ink', .95); shape(c, blob(hx, hy, 19, 705, 8, 1.2, 1), 'ink', 4, 706)
    flat(c, [(hx - 9, hy - 3), (hx + 7, hy - 3), (hx + 3, hy + 13), (hx - 8, hy + 11)], 'paper'); c.arc(hx + 6, hy - 7, 4, 0, 7); c.set_source_rgb(*C['paper']); c.fill()
    dn = .5 * (1 - up); o = 12 * beak
    for q in (-1, 1): shape(c, [(hx + 18, hy - 4 + 3 * q), (hx + 46, hy + 2 + o * q + 16 * dn), (hx + 18, hy + 5 + 3 * q)], 'orange', 4, 707 + q)
    if flap: a = -.5 + .9 * math.sin(flap); c.translate(-8, -74); c.rotate(a); shape(c, [(18, 6), (-16, -84), (-54, -104), (-60, -60), (-46, 0)], 'navy', 8, 709); c.rotate(-a)
    else: shape(c, [(14, -72), (-58, -76), (-74, -62), (-30, -44), (10, -50)], 'navy', 7, 710)
    c.restore()
def geese(c, t, front):
    for k, (x0, dy) in enumerate(GEESE):
        if (dy > 0) != front: continue
        e = horn_e(t, x0); t0 = GO + .02 * k; y = GY + dy + 14; s = .8 + .001 * dy
        if t < t0:
            q = math.sin(t * (1.1 + .13 * k) + k * 2.4); up = clamp(.5 + 1.6 * q) if e < 0 else 1; bk = 1 if (e > .1 and k in (3, 5)) else 0
            goose(c, x0 + 14 * math.sin(t * .4 + k), y - (16 * abs(math.sin(e * 14)) if 0 < e < .25 else 0), s, 0, 0, up, bk, 0, k % 3 == 0 and e < .15, k); continue
        u = t - t0; x = x0 + 260 * u + 620 * u * u * .8; stop = {2: 2010, 5: 2130}.get(k, 9999); 
        if x > 2900 and stop == 9999: continue
        if x >= stop: goose(c, stop, y, s, 0, 0, clamp(.5 + 1.4 * math.sin(t * 1.4 + k)), 0, 0, k == 5, k); continue
        goose(c, x, y - 26 * abs(math.sin(u * 11 + k)), s, u * 26 + k, 1.2, .8, int(t * 7 + k) % 2, t * 30 + k, False, k)
def pond(c):
    shape(c, blob(1245, GY - 14, 190, 712, 12, 1.15, .26), 'teal', 7, 713); 
    for x, y in ((1150, -30), (1280, 4), (1330, -34)): brush(c, (x, GY + y), (x + 70, GY + y - 8), 5, 714, 0, 'paper', .4)
def rider(c, x, y, t, s=.62, flip=False):
    """a goose that sat down on somebody"""
    goose(c, x, y + 26 * s, s, 0, 0, 1, 1 if int(t * 1.7) % 4 == 0 else 0, 0, flip, 30)
def feathers(c, t):
    for k in range(26):
        r = random.Random(k + 720); t0 = 13.4 + .03 * k; u = t - t0
        if 0 < u < 2.6: x = 1420 + r.random() * 420 + 60 * math.sin(u * 3 + k); y = GY - 200 - 200 * r.random() * ease(u * 3) + 150 * u; y < GY + 60 and shape(c, [(x - 16, y + 6 * math.sin(u * 5 + k)), (x, y - 8), (x + 18, y - 4 * math.sin(u * 5 + k)), (x, y + 6)], ('paper', 'navy', 'paper')[k % 3], 5, 730 + k)
def mailbox(c):
    x = 985; brush(c, (x, GY + 6), (x, GY - 150), 14, 150, 0, 'ink', .9); shape(c, [(x - 60, GY - 150), (x - 60, GY - 205), (x - 40, GY - 226), (x + 60, GY - 226), (x + 60, GY - 150)], 'orange', 8, 151); shape(c, blob(x, GY - 232, 58, 152, 8, 1.1, .3), 'paper', 6, 153)
    c.save(); c.select_font_face('Lilita One'); c.set_font_size(30); c.move_to(x - 48, GY - 176); c.show_text('GRAN'); c.restore()
def ground_out(c, t):
    flat(c, [(-1400, BK), (WX, BK), (WX, 2900), (-1400, 2900)], 'paper'); flat(c, [(-1400, BK), (WX, BK), (WX, BK + 36), (-1400, BK + 36)], 'navy', .18)
    flat(c, [(-1400, GY + 24), (960, GY + 24), (900, GY + 210), (-1400, GY + 210)], 'navy', .55)                        # the road
    for k in range(10): x = -1300 + 230 * k; flat(c, [(x, GY + 128), (x + 110, GY + 128), (x + 96, GY + 144), (x - 14, GY + 144)], 'paper', .8)
    flat(c, [(960, GY + 6), (WX, GY - 10), (WX, GY + 66), (930, GY + 110)], 'navy', .13)                               # shovelled path
    for k in range(9): r = random.Random(k + 160); x = -1300 + 330 * k; flat(c, [(x, GY + 260 + r.uniform(0, 80)), (x + 220, GY + 270), (x + 120, GY + 330 + r.uniform(0, 40))], 'navy', .1)
    d = dark(t); flat(c, [(-1400, BK), (WX, BK), (WX, 2900), (-1400, 2900)], 'navy', .26 * d); brush(c, (-1400, BK), (WX, BK), 8, 161, 0, 'ink', .6)
    if d > .2: flat(c, [(WX, GY - 60), (WX, GY + 90), (1180, GY + 190), (1330, GY + 40)], 'yellow', .3 * d)              # warm door light on the snow

# ------------------------------------------------------------ set: Grandma's house
def slope(u): return lerp(EAVE[0], PEAK[0], u), lerp(EAVE[1], PEAK[1], u)
def parlour(c, t):
    flat(c, [(WX, CEIL), (3300, CEIL), (3300, BK), (WX, BK)], 'navy')
    for j in range(7):
        for i in range(22):
            x = WX + 50 + 76 * i + 38 * (j % 2); y = CEIL + 46 + 74 * j; r = 7
            for k in range(4): c.arc(x + r * math.cos(k * 1.57), y + r * math.sin(k * 1.57), 5.5, 0, 7); c.set_source_rgba(*C['orange' if (i + j) % 3 else 'yellow'], .55); c.fill()
    flat(c, [(WX, BK - 100), (3300, BK - 100), (3300, BK), (WX, BK)], 'teal'); brush(c, (WX, BK - 100), (3300, BK - 100), 10, 200, 0, 'paper', .8)
    for x in range(WX + 70, 3300, 90): brush(c, (x, BK - 92), (x, BK - 6), 5, 200 + x, 0, 'ink', .4)
    for x, y, w_, h_, col, k in ((1890, CEIL + 120, 96, 120, 'orange', 0), (2010, CEIL + 90, 90, 86, 'yellow', 1), (2370, CEIL + 110, 150, 110, 'brick', 2)):
        box(c, x, y, w_, h_, col, 8, 210 + k); box(c, x + 14, y + 14, w_ - 28, h_ - 28, 'paper', 5, 214 + k); c.arc(x + w_ / 2, y + h_ * .46, 15, 0, 7); c.set_source_rgb(*C['ink']); c.fill(); flat(c, [(x + w_ / 2 - 26, y + h_ - 16), (x + w_ / 2, y + h_ * .55), (x + w_ / 2 + 26, y + h_ - 16)], 'ink')
    # grandfather clock
    x = 2215; shape(c, [(x - 66, BK), (x - 66, BK - 60), (x - 46, BK - 80), (x - 46, BK - 350), (x - 68, BK - 370), (x - 68, BK - 500), (x, BK - 556), (x + 68, BK - 500), (x + 68, BK - 370), (x + 46, BK - 350), (x + 46, BK - 80), (x + 66, BK - 60), (x + 66, BK)], 'brick', 10, 220, [(x + 14, BK - 580), (x + 120, BK - 580), (x + 120, BK + 20), (x + 14, BK + 20)])
    box(c, x - 28, BK - 330, 56, 230, 'ink', 6, 221); a = .28 * math.sin(t * 5); px, py = x + 190 * math.sin(a), BK - 320 + 190 * math.cos(a); px = max(x - 20, min(x + 20, px)); brush(c, (x, BK - 326), (px, py), 6, 222, 0, 'yellow', .8); c.arc(px, py, 17, 0, 7); c.set_source_rgb(*C['yellow']); c.fill()
    c.arc(x, BK - 436, 56, 0, 7); c.set_source_rgb(*C['paper']); c.fill_preserve(); c.set_source_rgb(*C['ink']); c.set_line_width(9); c.stroke()
    for k in range(12): b = k * math.pi / 6; brush(c, (x + 44 * math.cos(b), BK - 436 + 44 * math.sin(b)), (x + 50 * math.cos(b), BK - 436 + 50 * math.sin(b)), 5, 223, 0, 'ink', .9)
    h = 4 + hours(t)
    for L_, b, w_ in ((25, h * math.pi / 6, 9), (40, h * 2 * math.pi, 6)): brush(c, (x, BK - 436), (x + L_ * math.sin(b), BK - 436 - L_ * math.cos(b)), w_, 236, 0, 'ink', .8)
    # armchair + cat + lamp
    x = 2560; shape(c, [(x - 120, BK + 20), (x - 130, BK - 170), (x - 80, BK - 290), (x + 80, BK - 290), (x + 130, BK - 170), (x + 120, BK + 20)], 'orange', 10, 240, [(x + 20, BK - 300), (x + 160, BK - 300), (x + 160, BK + 40), (x + 30, BK + 40)]); shape(c, [(x - 100, BK - 60), (x + 100, BK - 60), (x + 110, BK - 110), (x - 110, BK - 110)], 'yellow', 8, 241)
    b = 3 * math.sin(t * 1.6); shape(c, [(x - 70, BK - 112), (x - 60, BK - 150 - b), (x, BK - 172 - b), (x + 56, BK - 150 - b), (x + 74, BK - 112)], 'ink', 6, 242); shape(c, [(x - 84, BK - 116), (x - 92, BK - 158), (x - 74, BK - 146), (x - 54, BK - 146), (x - 38, BK - 158), (x - 38, BK - 116)], 'ink', 6, 243)
    brush(c, (2740, BK), (2740, BK - 330), 12, 244, 0, 'ink', .9); shape(c, [(2690, BK - 330), (2790, BK - 330), (2830, BK - 230), (2650, BK - 230)], 'yellow', 9, 245); flat(c, [(2660, BK - 230), (2820, BK - 230), (2990, GY + 100), (2490, GY + 100)], 'yellow', .16)
    # ceiling garland
    pts = [(x, CEIL + 22 + 22 * abs(math.sin((x - WX) / 90))) for x in range(WX + 20, 3300, 30)]; line(c, pts, 12, 246, 'teal', .9)
    for k, p in enumerate(pts[::3]): c.arc(p[0], p[1] + 10, 9, 0, 7); c.set_source_rgb(*C[('yellow', 'orange', 'paper')[(k + int(t * 2)) % 3]]); c.fill()
def floor_in(c):
    flat(c, [(WX, BK), (3300, BK), (3300, 2900), (WX, 2900)], 'skin')
    for k in range(-2, 16): x = WX + 130 * k; brush(c, (max(WX, x), BK), (max(WX, x - 300), 2100), 5, 300 + k, 0, 'ink', .2)
    shape(c, [(1900, GY - 40), (2440, GY - 40), (2380, GY + 90), (1820, GY + 90)], 'brick', 8, 320); line(c, [(1920, GY - 22), (2404, GY - 22), (2360, GY + 72), (1856, GY + 72), (1920, GY - 22)], 6, 321, 'yellow', .7); brush(c, (WX, BK), (3300, BK), 8, 322, 0, 'ink', .6)
def door_leaf(c):
    shape(c, [(WX + 24, GY - 440), (WX + 150, GY - 412), (WX + 150, GY - 80), (WX + 24, GY - 20)], 'orange', 10, 330, [(WX + 90, GY - 460), (WX + 170, GY - 460), (WX + 170, GY), (WX + 90, GY)]); c.arc(WX + 128, GY - 236, 10, 0, 7); c.set_source_rgb(*C['yellow']); c.fill()
    for k in range(8): b = k * math.pi / 4; c.arc(WX + 84 + 32 * math.cos(b), GY - 330 + 38 * math.sin(b), 14, 0, 7); c.set_source_rgb(*C['teal']); c.fill_preserve(); c.set_source_rgb(*C['ink']); c.set_line_width(3); c.stroke()
def roof(c, t):
    """thick walls, deck, the steep roof"""
    shape(c, [(WX - 24, CEIL - 20), (WX + 24, CEIL - 20), (WX + 24, GY - 450), (WX - 24, GY - 450)], 'paper', 9, 340)
    flat(c, [(EAVE[0], EAVE[1]), (PEAK[0], PEAK[1]), (3300, PEAK[1] + 660), (3300, CEIL), (WX, CEIL), (EAVE[0], CEIL)][0:3] + [(3300, CEIL), (WX - 24, CEIL), (WX - 24, EAVE[1] - 90)], 'ink')
    shape(c, [(WX - 24, CEIL - 16), (3300, CEIL - 16), (3300, CEIL + 14), (WX - 24, CEIL + 14)], 'paper', 8, 341)
    x, y = 2120, GY - 860; box(c, x - 60, y - 60, 120, 110, 'yellow', 9, 342); brush(c, (x, y - 60), (x, y + 50), 8, 343, 0, 'ink', .9)       # attic window
    d_ = (PEAK[0] - EAVE[0], PEAK[1] - EAVE[1]); L = math.hypot(*d_); nx, ny = d_[1] / L, -d_[0] / L
    shape(c, [EAVE, PEAK, (PEAK[0] + nx * 34, PEAK[1] + ny * 34), (EAVE[0] + nx * 34, EAVE[1] + ny * 34)], 'brick', 9, 344); line(c, [PEAK, (3300, PEAK[1] + 660)], 40, 345, 'brick', .9)
    shape(c, blob(2850, GY - 860, 40, 346, 6), 'paper', 5, 347)
    box(c, 2420, PEAK[1] - 40, 90, 170, 'brick', 9, 348)
    brush(c, (EAVE[0] + 30, EAVE[1] + 14), (EAVE[0] + 30, GY - 6), 18, 349, 0, 'paper', .95); brush(c, (EAVE[0] + 22, EAVE[1] + 14), (EAVE[0] + 22, GY - 6), 5, 350, 0, 'ink', .8); brush(c, (EAVE[0] + 40, EAVE[1] + 14), (EAVE[0] + 40, GY - 6), 5, 351, 0, 'ink', .8)
    shape(c, [(WX - 190, GY - 610), (WX - 150, GY - 610), (WX - 136, GY - 556), (WX - 204, GY - 556)], 'yellow', 7, 352)                             # porch lamp
    brush(c, (WX - 170, GY - 700), (WX - 170, GY - 610), 6, 338, 0, 'ink', .9)
    grow = .7 + .3 * clamp(hours(t) / 3); n = 9; P = []; Q = []
    for k in range(n + 1):
        px, py = slope(k / n); th = (92 + 26 * math.sin(k * 2.1)) * grow * (1 if k < n else .3); P.append((px + nx * 30, py + ny * 30)); Q.append((px + nx * (30 + th), py + ny * (30 + th)))
    shape(c, P + Q[::-1], 'paper', 9, 353)
    for k in range(6): x = EAVE[0] - 10 + 26 * k; shape(c, [(x, EAVE[1] + 8 - 17 * k), (x + 18, EAVE[1] - 4 - 17 * k), (x + 8, EAVE[1] + 60 + 26 * (k % 2) - 17 * k)], 'paper', 5, 356 + k)
def deck(c):
    shape(c, [(1420, GY + 2), (WX, GY - 8), (WX, GY + 70), (1390, GY + 82)], 'brick', 9, 362); brush(c, (1420, GY + 38), (WX, GY + 28), 5, 363, 0, 'ink', .5)
# ------------------------------------------------------------ the car
CX0 = 0
WIN = dict(DAD=[(182, -410), (386, -410), (386, -218), (112, -218)], MOM=[(414, -410), (606, -410), (606, -218), (414, -218)], SON=[(634, -410), (806, -410), (856, -218), (634, -218)])
def bounce(t):
    o = 0
    for t0, a in ((IN1, 16), (IN1 + .15, 14), (OUT_K, 8), (HONK, 9), (14.2, 10), (CAR2 + .25, 20), (CAR2 + .6, 10), (HOOD, 9)):
        e = t - t0
        if e > 0: o += a * math.exp(-e * 5) * math.sin(e * 18)
    return o
def car(c, t):
    c.save(); c.translate(CX0, GY + 40 + bounce(t)); d = drift(t)
    flat(c, [(-60, 0), (930, 0), (800, 60), (-190, 60)], 'ink', .22)
    hood = ease((t - HOOD) / .25)
    shape(c, [(-46, -40), (-52, -170), (-30, -196), (108, -222), (176, -436), (820, -436), (890, -220), (904, -40)], 'brick', 12, 420, [(500, -460), (950, -460), (950, 10), (430, 10), (470, -200)])
    for who, P in WIN.items():
        c.save(); path(c, P); c.set_source_rgb(*C['navy']); c.fill(); path(c, P); c.clip(); inside(c, t, who); c.restore()
        for i in range(4): brush(c, P[i], P[(i + 1) % 4], 11, 430 + i, 0, 'ink', .8)
    for x in (400, 620): brush(c, (x, -214), (x, -60), 6, 436 + x, 0, 'ink', .8)
    for x in (340, 560, 780): brush(c, (x, -180), (x + 46, -180), 10, 440, 0, 'yellow', .9)
    flat(c, [(-46, -112), (900, -112), (900, -92), (-46, -92)], 'yellow')
    c.arc(-30, -140, 20, 0, 7); c.set_source_rgb(*C['yellow']); c.fill_preserve(); c.set_source_rgb(*C['ink']); c.set_line_width(7); c.stroke()
    shape(c, [(-70, -62), (60, -62), (60, -34), (-70, -34)], 'paper', 7, 441); shape(c, [(800, -62), (926, -62), (926, -34), (800, -34)], 'paper', 7, 442)
    for x in (110, 740):
        c.arc(x, -28, 72, 0, 7); c.set_source_rgb(*C['ink']); c.fill(); c.arc(x, -28, 32, 0, 7); c.set_source_rgb(*C['paper']); c.fill(); c.arc(x, -28, 10, 0, 7); c.set_source_rgb(*C['ink']); c.fill()
    # roof rack with presents
    for x, w_, h_, col, rb in ((330, 120, 74, 'teal', 'yellow'), (468, 90, 96, 'yellow', 'orange'), (574, 130, 62, 'orange', 'paper')): box(c, x, -446 - h_, w_, h_, col, 8, 450 + x); flat(c, [(x + w_ / 2 - 8, -446 - h_), (x + w_ / 2 + 8, -446 - h_), (x + w_ / 2 + 8, -446), (x + w_ / 2 - 8, -446)], rb)
    if hood > 0:
        c.save(); c.translate(100, -224); c.rotate(1.12 * hood + .02 * math.sin(t * 9)); shape(c, [(0, 0), (-180, 20), (-194, 2), (-180, -14), (0, -20)], 'brick', 10, 460); c.restore(); shape(c, [(-30, -196), (100, -222), (96, -190), (-24, -172)], 'ink', 6, 461)
    if t > CAR2 + .4:
        for gx, gy, fl in ((520, -552, True), (780, -440, False)): rider(c, gx, min(gy, (-470 if gx < 600 else -436) - (24 + 300 * max(0, d - .34)) * (1 if gx < 600 else .86)), t + gx, .66, fl)
    if d > .04:                                                                          # lying snow
        h = 24 + 300 * max(0, d - .34)
        if d > .36: shape(c, [(176, -430), (180, -440 - h * .8), (300, -450 - h), (460, -462 - h * 1.05), (640, -455 - h * 1.02), (780, -440 - h * .85), (824, -430)], 'paper', 10, 462, [(560, -800), (900, -800), (900, -400), (520, -400)], .13)
        else: shape(c, [(172, -430), (190, -446 - 46 * d * 3), (320, -446 - 40 * d * 3), (330, -436)], 'paper', 7, 463); shape(c, [(706, -436), (712, -446 - 40 * d * 3), (800, -448 - 40 * d * 3), (826, -430)], 'paper', 7, 464)
        if d > .4:
            k = (d - .4) / .6; shape(c, [(230, 34), (300, -110 * k), (440, -150 * k), (620, -130 * k), (800, -170 * k), (930, -90 * k), (1010, 34)], 'paper', 10, 465, [(640, -300), (1100, -300), (1100, 60), (600, 60)], .13)
    c.restore()
def seat(ch, x, s, hy=-306): return x, hy + s * (ch['leg'] + ch['tor'] + ch['neck'] + .78 * ch['R'])
def inside(c, t, who):
    k = {'DAD': .56, 'MOM': .58, 'SON': .58}[who]
    if who == 'DAD':
        if not (IN1 <= t < 14.2): return
        x, y = seat(DAD, 280, k, -300); lk, ey, mt, br, tl = (.0, 0), 'happy', 'teeth', 0, .03 * math.sin(t * 9)
        if t > 3.75: lk, ey, mt = (.9, 0), 'open', speak(t, 'flat', [(3.8, 4.55)])
        if t > 4.65: ey, mt, br = 'squint', speak(t, 'frown', [(4.7, 5.35)]), -.3
        if t > 9: ey, mt, br = 'angry', 'frown', -.4
        if t > HONK - .25: ey, mt, lk, tl = 'angry', 'shout', (.7, 0), .06 * math.sin(t * 40)
        if t > 13.2: mt = 'teeth'
        put(c, DAD, x, y, k, shadow=False, tilt=tl, hands=((-.5, .1), (-.3, .1)), hd=dict(eyes=blink(t, ey, 3), mth=mt, look=lk, brow=br))
    if who == 'SON':
        if IN1 + .15 <= t < OUT_K: put(c, SON, *seat(SON, 726, k, -290), k, shadow=False, tilt=.08 * math.sin(t * 8) * (t < 3.9), prop=gear(SON, t), hd=dict(eyes=blink(t, 'happy' if t < 3.8 else 'open', 44), mth='teeth' if t < 3.8 else 'flat', look=(.8, 0)))
        if t >= CAR2 + .5:
            ey, mt, lk = 'open', 'flat', (-.6, 0)
            if t > ASK + 1.4: ey, mt, lk = 'shock', 'o', (-.7, .1)
            if t > 22.4: ey, mt, lk = 'squint', 'flat', (-.3, .1)
            if t > 24.2: mt = speak(t, 'flat', [(24.35, 25.5)])
            put(c, SON, *seat(SON, 726, k, -290), k, shadow=False, prop=gear(SON, t), hd=dict(eyes=blink(t, ey, 44), mth=mt, look=lk, brow=.3))
    if who == 'MOM' and t >= CAR2 + .3:
        ey, mt, lk = 'open', speak(t, 'flat', [(CAR2 + .3, CAR2 + 1.0)]), (.4, 0)
        if t > 19.1: lk = (-.8, 0); mt = 'flat'
        if t > ASK + 1.4: ey, mt = 'shock', 'o'
        if t > 22.4: ey, mt, lk = 'squint', 'frown', (-.8, 0)
        if t > 24.0: lk = (.1, .1)
        if t > 25.0: ey = 'closed'
        put(c, MOM, *seat(MOM, 510, k, -296), k, shadow=False, prop=gear(MOM, t), hd=dict(eyes=blink(t, ey, 7), mth=mt, look=lk, brow=-.1))

# ------------------------------------------------------------ winter clothes (drawn inside the body, so they follow the pose)
def hat(c, R, y):
    shape(c, [(-1.08 * R, y - .28 * R), (-1.0 * R, y - .95 * R), (-.5 * R, y - 1.42 * R), (.5 * R, y - 1.42 * R), (1.0 * R, y - .95 * R), (1.08 * R, y - .28 * R)], 'orange', 10, 500, [(.2 * R, y - 1.6 * R), (1.3 * R, y - 1.6 * R), (1.3 * R, y), (.3 * R, y)], .2)
    shape(c, [(-1.16 * R, y - .56 * R), (1.16 * R, y - .56 * R), (1.14 * R, y - .24 * R), (-1.14 * R, y - .24 * R)], 'yellow', 9, 501); shape(c, blob(0, y - 1.6 * R, .32 * R, 502, 8), 'paper', 8, 503)
def snow_on(t, who):
    if who == 'SON': return lin(t, [(7.2, 0), (9.3, .25), (10.7, 1.7), (LAND, 1.7)]) if t < LAND else 0
    if who in ('MOM', 'GRAN'):
        if who == 'MOM': return lin(t, [(7.5, 0), (10.7, .7)]) if t < LAND else 0
        return lin(t, [(22.2, 0), (24.2, 1.9)])
    return lin(t, [(22.2, 0), (24.2, 2.0)])
def gear(ch, t):
    def f(c, tor):
        R = ch['R']; hy = -(ch['neck'] + .78 * R); n = ch['n']; v = snow_on(t, n)
        if n == 'SON':
            hat(c, R, hy); shape(c, [(-78, -8), (78, -8), (84, 34), (-84, 34)], 'paper', 9, 510); shape(c, [(30, 26), (70, 26), (76, 100), (36, 104)], 'paper', 8, 511)
        if n == 'MOM': shape(c, [(-62, 0), (62, 0), (68, 34), (-68, 34)], 'yellow', 9, 512); shape(c, [(-60, 26), (-24, 26), (-28, 110), (-66, 106)], 'yellow', 8, 513)
        if v > .05:
            top = hy - R * {'SON': 1.45, 'MOM': 1.15, 'DAD': 1.2, 'GRAN': 1.55}[n]; w_ = R * .55 * min(1.25, .5 + v * .5)
            shape(c, blob(0, top - 10 * v, w_, 520, 9, 1.35, .4 + .22 * v), 'paper', 8, 521)
            if v > .8:
                for q in (-1, 1): shape(c, blob(q * ch['sh'] * .72, 6, 40, 522 + q, 8, 1, .5 * v), 'paper', 7, 524 + q)
    return f

# ------------------------------------------------------------ cast
def hop(t, t0, d=.26): return clamp((t - t0) / d)
def son(c, t):
    s = KS; y = GY + 36; side = flip = False; st = step = 0; tilt = .02 * math.sin(t * 2); dy = 0; cr = 0; lean = 0; spin = 0; hands = ((-.15, .8), (.15, .8)); ey, mt, lk = 'happy', 'teeth', (.6, 0)
    if IN1 + .15 <= t < OUT_K or t >= CAR2 + .5: return
    if t < RUN0: x = 1900; y = GY + 50; dy = -26 * abs(math.sin(t * 9)); hands = ((-.45, -.5), (.45, -.5)); lk = (.7, -.2)
    elif t < IN1 + .15:
        x = lin(t, [(RUN0 + .08, 1900), (IN1 - .1, 850), (IN1 + .15, 740)]); side = flip = True; st = 34; step = t * 23; lean = .2; hands = ((-.4, .2), (.5, -.2)); u = hop(t, IN1 - .1, .25); dy = -170 * u * (2 - u) if u > 0 else 0
        if u > 0: st = 0
    elif t < AT_K: x = lin(t, [(OUT_K, 880), (AT_K, 1515)]); side = True; st = 24; step = t * 13; lean = .1; ey, mt = 'squint', 'flat'; u = hop(t, OUT_K, .25); dy = -150 * (1 - u) ** 2
    elif t < 9.3:
        x = 1515; lk = (.9, -.4); ey, mt = 'open', 'flat'
        if t < 8.35: mt = speak(t, 'shout', [(7.3, 8.3)]); ey = 'angry'; hands = ((-.15, .8), (.55, -.25 + .12 * math.sin(t * 22))); lean = -.05
        elif t > 8.8: ey = 'squint'; mt = 'frown'
    elif t < 13.5:
        x = 1515; lk = (.5, 0); ey, mt = 'squint', 'frown'; tilt = .02 * math.sin(t * 30); hands = ((-.08, .7), (.08, .7)); 
        if t > GO: ey, mt, lk = 'shock', 'o', (-.9, 0)
    elif t < 14.05: x = 1515; u = (t - 13.5) / .55; dy = -190 * math.sin(math.pi * u); spin = 2 * math.pi * u; ey, mt, lk = 'shock', 'shout', (0, 0); hands = ((-.6, -.4), (.6, -.4))
    elif t < 16.6: x = 1515; ey, mt, lk = 'shock' if t < 14.7 else 'squint', 'flat', (0, -.6) if t < 15.3 else (-.7, 0); tilt = .1 * math.sin(t * 9) * math.exp(-(t - 14) * 1.2)
    else:
        x = lin(t, [(16.6, 1515), (16.75, 1490), (CAR2 + .25, 850), (CAR2 + .5, 740)]); side = flip = True; st = 28; step = t * 19; ey, mt = 'squint', 'flat'; v = hop(t, CAR2 + .25, .25); dy = -170 * v * (2 - v)
    if side: hd = dict(eyes=ey, mth=mt)
    else: hd = dict(eyes=blink(t, ey, 44), mth=mt, look=lk)
    c.save(); flipx(c, x, flip)
    if spin: c.translate(x, y + dy - 150); c.rotate(spin); c.translate(-x, -(y + dy - 150))
    put(c, SON, x, y + dy, s, shadow=dy > -40, side=side, step=step, stride=st, lean=lean, tilt=tilt, hands=hands, prop=gear(SON, t), hd=hd); c.restore()
    if 14.05 <= t < CAR2 + .4: rider(c, x + (lean and -20), y + dy - KS * (92 + 150 + 4 + .78 * 122 + 1.7 * 122), t, .6, flip or t < 15)
def mom(c, t):
    s = MS; y = GY; side = flip = False; st = step = 0; tilt = .03 * math.sin(t * 5); lk, ey, br = (.9, 0), 'open', 0; mt = 'smirk'
    if t >= CAR2 + .3: return
    g = lambda k: .35 * math.sin(t * k)
    hands = ((-.3, .1 + g(5)), (.45, -.05 + g(6.3)))
    if t < 1.4: x = 2050; mt = speak(t, 'teeth', [(.1, 1.0)]); hands = ((-.2, .7), (.5, -.75 + .15 * math.sin(t * 16))); ey = 'happy'
    elif t < 5.5: x = lin(t, [(1.4, 2050), (3.4, 1635)]); side = flip = t < 3.4; st = 22 if side else 0; step = t * 13
    elif t < LIFT:
        x = 1635; mt = speak(t, 'teeth', [(6.0, 7.2), (8.4, 9.2), (9.4, 13.4), (14.4, 15.9)]); ey = pick(t, [(5.5, 'happy'), (6.6, 'open'), (7.6, 'happy'), (8.4, 'open'), (9.9, 'happy'), (12.6, 'open'), (14.3, 'open')])
        if 8.3 < t < 9.2: hands = ((-.52, .42 + .05 * math.sin(t * 14)), (.45, -.05)); lk = (.9, 0)                          # pats his head without looking
        if 13.6 < t < 14.35: ey, mt = 'happy', 'teeth'
        if t >= 14.3: hands = ((-.4, -.05 + g(5)), (.45, -.25 + g(6)))
    if t < LIFT:
        c.save(); flipx(c, x, flip); put(c, MOM, x, y, s, shadow=True, side=side, step=step, stride=st, tilt=tilt, hands=hands, prop=gear(MOM, t), hd=dict(eyes=blink(t, ey, 7), mth=mt, look=lk, brow=.2)); c.restore()
        if t > 14.0: rider(c, x, y - MS * (215 + 215 + 40 + .78 * 104 + 1.72 * 104) - 120 * (1 - ease((t - 14.0) / .15)), t + .4, .66)
        return
    u = ease((t - LIFT) / .35); dx = dad_x(t); v = clamp((t - CAR2) / .3)                                                    # carried like a plank, head first
    px = lerp(1635, dx + 190, u); py = lerp(GY, GY - 470, u) + 8 * abs(math.sin(t * 13)); px, py = lerp(px, 560, v), lerp(py, GY - 250, v)
    k = s * (1 - .15 * v); c.save(); c.translate(px, py); c.rotate(-math.pi / 2 * u); c.translate(-px, -py)
    put(c, MOM, px, py, k, shadow=False, hands=((-.4, .2 + g(9)), (.5, -.1 + g(8))), prop=gear(MOM, t), hd=dict(eyes='open', mth=speak(t, 'teeth', [(16.4, 18.0)]), look=(.6, -.2), brow=.3)); c.restore()
    if t < CAR2 + .1: rider(c, px - 170 * u, lerp(py - 390, py - 52, u), t, .66, u > .5)
def dad_x(t):
    return lin(t, [(14.2, 330), (14.3, 420), (15.4, 1330), (LIFT + .15, 1330), (CAR2, 520), (18.5, 520), (18.9, 330), (21.8, 330)]) if t > 14.1 else lin(t, [(RUN0, 1750), (IN1 - .25, 420), (IN1, 300)])
def dad(c, t):
    if IN1 <= t < 14.2: return
    s = DS; x = dad_x(t); y = GY + 62; side = flip = False; st = step = 0; lean = dy = 0; tilt = .02 * math.sin(t * 2); hands = ((-.15, .8), (.15, .8)); ey, mt, lk, br = 'open', 'flat', (.8, 0), 0
    if t < RUN0:
        y = GY + 10; hands = ((-.35, -.35 + .08 * math.sin(t * 24)), (.15, .8)); ey = 'open'
        if t > .95: ey, mt = 'happy', speak(t, 'shout', [(1.05, 2.0)]); lk = (0, 0)
    elif t < IN1:
        side = flip = True; st = 36; step = t * 22; lean = .24; ey, mt = 'open', 'shout' if t < 2.1 else 'smirk'; hands = ((-.5, .1), (.6, -.3)); u = hop(t, IN1 - .25, .25); dy = -190 * u * (2 - u); y = GY + lerp(10, 62, clamp((t - RUN0) * 2))
    elif t < 15.4: side = True; st = 32; step = t * 20; lean = .2; ey, mt = 'angry', 'teeth'; u = hop(t, 14.2, .2); dy = -120 * (1 - u) ** 2
    elif t < LIFT + .15:
        ey, mt, br = 'angry', speak(t, 'frown', [(15.42, 16.05)]), -.4; hands = ((-.3, .2), (.6, .1)) if t < 15.85 else ((-.3, -.7), (.5, -.8)); lk = (.9, 0)
    elif t < CAR2: side = flip = True; st = 24; step = t * 14; ey, mt = 'angry', 'teeth'; hands = ((-.42, -.96), (-.5, -.92))
    elif t < 18.5: hands = ((-.2, -.6), (.3, -.6)); lk = (0, -.7); ey, mt = 'angry', 'teeth'
    elif t < 18.9: side = flip = True; st = 20; step = t * 14; ey = 'happy'; mt = 'smirk'
    elif t < 19.6: ey, mt = 'happy', speak(t, 'smirk', [(18.92, 19.5)]); lk = (0, 0); hands = ((-.55, .05), (.3, .7))
    elif t < 21.05: lk = (0, 0) if t < 19.9 else (-.9, .15); ey, mt = 'open', 'flat'; ey = 'shock' if t > 20.75 else ey; hands = ((-.15, .8), (.15, .8))
    elif t < 21.8: lk = (-.8, .1); ey, mt = 'happy', speak(t, 'teeth', [(21.1, 21.75)]); hands = ((-.6, -.35), (.6, -.45)); br = .4; dy = -24 * abs(math.sin((t - 21.05) * 8)) * (t < 21.5)
    else:
        q = t * (7 if t < 24.2 else 5); lk = (-.8 if int(t * 1.7) % 2 else .5, .1); ey, mt = pick(t, [(21.8, 'open'), (22.8, 'happy'), (23.6, 'open'), (24.4, 'happy')]), speak(t, 'teeth', [(21.9, 24.2)], 9); br = .4
        hands = ((-.55, -.2 + .4 * math.sin(q)), (.5, -.1 + .4 * math.sin(q * .8 + 1)))
        if t > 24.2: mt = 'teeth' if int(t * 5) % 2 else 'o'
    c.save(); flipx(c, x, flip); put(c, DAD, x, y + dy, s, shadow=dy > -40, side=side, step=step, stride=st, lean=lean, tilt=tilt, hands=hands, prop=gear(DAD, t), hd=dict(eyes=blink(t, ey, 3), mth=mt, look=lk, brow=br)); c.restore()
    if t < IN1 and t < RUN0: kx, ky = x - 158 * DS - .35 * 265 * DS + 8, y - s * (135 + 265 - 26) + s * (-.35 + .08 * math.sin(t * 24)) * 265; keys(c, kx, ky + 14, t)
def keys(c, x, y, t):
    c.arc(x, y + 6, 15, 0, 7); c.set_source_rgb(*C['yellow']); c.set_line_width(6); c.stroke()
    for k in range(3): a = -.5 + .5 * k + .3 * math.sin(t * 24 + k); brush(c, (x, y + 18), (x + 46 * math.sin(a), y + 20 + 46 * math.cos(a)), 10, 560 + k, 0, ('yellow', 'orange', 'paper')[k], .7)
def gran(c, t):
    s = GS; y = GY; side = flip = False; st = step = 0; tilt = .03 * math.sin(t * 4 + 1); lk, ey = (-.9, 0), 'happy'; mt = 'smirk'; g = .3 * math.sin(t * 4.5); hands = ((-.4, .1 + g), (.35, .15 - g))
    if t < 2.2: x = 2300; hands = ((-.5, -.55 + .14 * math.sin(t * 15)), (.15, .8)); mt = 'teeth'
    elif t < 5: x = lin(t, [(2.2, 2300), (4.6, 1815)]); side = flip = t < 4.6; st = 18 if side else 0; step = t * 12
    elif t < LIFT + .5:
        x = 1815; ey = pick(t, [(5, 'open'), (6.8, 'happy'), (8.0, 'open'), (9.6, 'happy'), (11, 'open'), (14.3, 'happy'), (LIFT, 'open')]); mt = speak(t, 'smirk', [(7.3, 8.3), (9.3, 10.6)])
        if t > 14.3: mt = 'teeth' if int(t * 3) % 2 else 'smirk'
    else:
        x = lin(t, [(LIFT + .5, 1815), (18.95, -70)]); side = flip = t < 18.95; st = 28 if side else 0; step = t * 24; y = GY + lerp(0, 104, clamp((t - LIFT - .5) / .8)); lk = (.85, -.15); ey = 'open'
        if side: mt = 'smirk'
        elif t < ASK + 1.4: mt = speak(t, 'smirk', [(ASK, ASK + 1.25)]); hands = ((-.15, .7), (.55, -.05))
        elif t < 22.6: mt = 'smirk'; hands = ((-.1, .62), (.1, .62))
        else: ey, mt = ('closed', 'o') if t > 23.0 else ('squint', 'flat'); tilt = .16 + .03 * math.sin(t * 2); hands = ((-.1, .62), (.1, .62))
    c.save(); flipx(c, x, flip); put(c, GRAN, x, y, s, shadow=True, side=side, step=step, stride=st, tilt=tilt, hands=hands, prop=gear(GRAN, t), hd=dict(eyes=blink(t, ey, 23), mth=mt, look=lk, brow=.2)); c.restore()

# ------------------------------------------------------------ air
def snowfall(c, t, cx, hw):
    p = fallphase(t)
    for k in range(90):
        r = random.Random(k + 900); x = cx - hw + ((r.random() * 2 * hw - cx + 14 * math.sin(t * .8 + k)) % (2 * hw)); y = (r.random() * 2600 + p * 90 * r.uniform(.7, 1.3)) % 2600 - 900
        if x < WX - 30 and not (x > EAVE[0] - 20 and y > EAVE[1] - (x - EAVE[0]) * .67 - 90) and y < GY + 330: c.arc(x, y, r.uniform(4, 9), 0, 7); c.set_source_rgb(*C['paper']); c.fill()
def waves(c, t):
    e = t - HONK
    if 0 < e < 2.1:
        for k in range(5):
            r = WV * (e - .17 * k)
            if r > 60: c.arc(400, GY - 330, r + 40, -.42, .3); c.set_source_rgba(*C['yellow'], .85 * (1 - e / 2.3)); c.set_line_width(20 - 2.4 * k); c.stroke()
def fg(c, cx, z):
    for x, k in ((-500, 0), (260, 1), (1250, 0), (1900, 1), (2700, 0)):
        px = 540 + (x - cx * 1.4) * z + 200
        if -300 < px < 1400:
            if k: shape(c, [(px - 210, 1930), (px - 150, 1780), (px - 20, 1720), (px + 120, 1770), (px + 230, 1930)], 'ink', 0, 2100); shape(c, [(px - 150, 1782), (px - 20, 1716), (px + 124, 1772), (px + 20, 1756), (px - 60, 1764)], 'paper', 4, 2101)
            else:
                for j in range(6): shape(c, [(px - 200 + 76 * j, 1930), (px - 200 + 76 * j, 1772), (px - 174 + 76 * j, 1736), (px - 148 + 76 * j, 1772), (px - 148 + 76 * j, 1930)], 'ink', 0, 2102)
                flat(c, [(px - 220, 1810), (px + 260, 1810), (px + 260, 1834), (px - 220, 1834)], 'ink')

CAMX = [(0, 1985), (1.35, 1940), (3.2, 560), (4.7, 500), (5.3, 620), (AT_K, 1520), (9.9, 1560), (11.3, 560), (11.75, 560), (12.55, 1130), (GO, 1190), (13.75, 1560), (15.9, 1560), (CAR2, 640), (19.3, 310), (HOOD, 300), (T, 360)]
CAMZ = [(0, .92), (1.35, .92), (3.2, .86), (5.3, .86), (AT_K, .9), (9.3, .98), (9.9, .96), (11.3, .9), (12.6, .9), (13.75, .88), (15.9, .9), (CAR2, .84), (19.3, .9), (HOOD, .88), (24.2, .88), (T, .98)]
SUBS = [(0, 1.0, '"OK, BYE!!"', 118), (1.05, 2.1, '"GO GO GO!!"', 132), (3.8, 4.6, '"...where\'s MOM?"', 84), (4.7, 5.5, '"Go GET her."', 92), (6.0, 7.25, '"OH! ANOTHER thing..."', 96), (7.3, 8.35, '"MOMMM!!"', 124),
        (8.42, 9.3, '"One SEC, honey."', 84), (9.45, 10.7, 'tick... tock...', 70), (HONK, 12.5, 'HOOOONK!!', 156), (12.55, 13.05, '"...honk?"', 72), (13.1, 14.3, '"HONK! HONK! HONK!"', 140), (14.42, 15.38, '"...so ANYWAY..."', 88), (15.4, 16.1, '"THAT\'S IT."', 112),
        (16.4, 18.0, '"...and THEN she said..."', 84), (18.92, 19.6, '"FINALLY."', 104), (ASK, 21.0, '"So... how\'s the CAR?"', 88), (21.1, 21.85, '"WELL!!"', 130), (24.35, 25.6, '"We LIVE here now."', 78)]
def fast(t):
    if RUN0 < t < 3.3 or GO + .3 < t < 14.1: return 1.0
    if 14.2 < t < 15.35 or 16.1 < t < 18.4 or 10.1 < t < 11.2 or HONK < t < 13.3: return .6
    return 0
def SM(fn, c, t): M.smooth(sys.modules[__name__], fn, c, t)
def draw_subs(c, t):
    for a, b, st, sz in SUBS:
        if a <= t < b: sub(c, st, 1470, sz, clamp((t - a) / .16) * .6 + .4)
def render(f): return M.frame(lambda t, grain: render_t(t, grain, False), f / FPS, FPS, fast, draw_subs)
def render_t(t, grain=True, subs=True):
    ink.BOIL[0] = int(t * 2); s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
    cx, z = spline(t, CAMX), spline(t, CAMZ); cy = 890 - 40 * (z - 1.1); hw = 540 / z + 60; vis = lambda a, b: b > cx - hw and a < cx + hw
    q = (.6 * (HONK < t < 12.7)) + .5 * (13.3 < t < 14.1)
    c.save(); c.translate(540 + 7 * q * math.sin(t * 47), 960 + 7 * q * math.sin(t * 39 + 1)); c.scale(z, z); c.translate(-cx, -cy)
    if vis(-1400, WX): sky(c, t)
    if vis(WX, 3300): parlour(c, t)
    if vis(WX, 3300): flat(c, [(WX, -900), (3400, -900), (3400, CEIL), (WX, CEIL)], 'teal'); flat(c, [(WX, -900), (3400, -900), (3400, CEIL), (WX, CEIL)], 'navy', .93 * dark(t))
    ground_out(c, t)
    if vis(WX, 3300): floor_in(c)
    for x, h, sd in ((905, 560, 100), (1330, 480, 120), (-60, 420, 110)):
        if vis(x - 200, x + 200): pine(c, t, x, h, sd)
    if vis(850, 1450): mailbox(c)
    if vis(1380, 3300): deck(c); door_leaf(c); roof(c, t)
    if vis(-250, 1100): car(c, t)
    if vis(950, 2300) and 1: pond(c); geese(c, t, False)
    if t < LIFT + .5: SM(gran, c, t)
    if t < LIFT: SM(mom, c, t)
    if t < RUN0: SM(dad, c, t)
    SM(son, c, t); geese(c, t, True); feathers(c, t)
    waves(c, t)
    if t >= RUN0: SM(dad, c, t)
    if t >= LIFT: SM(mom, c, t)
    if t >= LIFT + .5: SM(gran, c, t)
    snowfall(c, t, cx, hw)
    puff(c, t, 13.55, 1520, GY - 30, 16, .7, 'paper', 3, 320); puff(c, t, LIFT, 1610, GY - 60, 12, .5, 'paper', 5); puff(c, t, IN1, 330, GY - 20, 8, .5, 'paper', 7); puff(c, t, HOOD, 40, GY - 190, 10, .7, 'paper', 8)
    d = dark(t)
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
