"""INK one-shot: "WE'RE NOT STOPPING" (ink_roadtrip). ONE continuous take along a snowy highway on the way to Grandma's.
The camera rides along with the family car (signs, poles, pines and bumps rush past), then the car brakes into a gas station,
the presents fly off the roof, Dad belly-slides across the ice to the RESTROOM door... and the kid walks over him and gets in first.
Home = left, Grandma's / the restroom = right. Everything is a function of time, so what falls stays fallen."""
import sys, subprocess
from ink import *
import ink
from ink_whisper import key, pick, spline, words
from ink_cocoa import put, blob
from ink_airport import cat_head, lin
NAME = 'ink_roadtrip'; FPS = 24; T = 25.0; N = int(T * FPS)
GY = 1275; CS = .85; PS = .55; KS, MS, DS = .64, .64, .68; WI = 13          # car scale, people-in-car scale, outside scales, in-car line width
V0, V1, TB, TS = 800., 300., 13.15, 14.35                                   # cruise speed, speed at the jolt, brake start, stop
def carX(t):
    if t < TB: return V0 * t
    u = min(t, TS) - TB; a = (V0 - V1) / (TS - TB); return V0 * TB + V0 * u - .5 * a * u * u
SX = carX(TS)                                                               # where the car stops
DOOR = SX + 1340; FEET1 = SX + 860                                          # restroom door centre, where Dad's slide ends (feet)
BUMPS = [6.4, 7.0, 7.6]

# ------------------------------------------------------------ car motion
def hop(t):
    h = 0
    for k, b in enumerate(BUMPS):
        u = (t - b) / .26
        if 0 < u < 1: h += (18 + 8 * k) * math.sin(math.pi * u)
    return h
def pitch(t):
    if t < TB: return .01 * math.sin(t * 3.1) + sum(.03 * math.sin(math.pi * clamp((t - b) / .3)) * (1 if (t - b) < .15 else -1) for b in BUMPS if 0 < t - b < .3)
    if t < TS: return .035 * ease((t - TB) / .3)
    e = t - TS; return .085 * math.exp(-e * 4.5) * math.cos(e * 15) * (e > 0)
def kid_pop(t):
    """how far the kid flies up off his seat (bumps: the third one bonks the roof)"""
    p = 0
    for k, b in enumerate(BUMPS):
        u = (t - b - .04) / (.42 + .06 * k)
        if 0 < u < 1: p += (40 + 34 * k) * math.sin(math.pi * u)
    if t < 1.3: p += 16 * abs(math.sin(t * 9))
    return p

# ------------------------------------------------------------ the world: sky, hills, pines, poles, road
def par(cx, p, P, hw, m=400):
    a = math.floor((cx * p - hw - m) / P); b = math.ceil((cx * p + hw + m) / P)
    return [(k, k * P + cx * (1 - p)) for k in range(a, b + 1)]
def scenery(c, t, cx, hw):
    L, R = cx - hw - 60, cx + hw + 60
    flat(c, [(L, -900), (R, -900), (R, GY), (L, GY)], 'teal'); flat(c, [(L, 700), (R, 700), (R, GY), (L, GY)], 'paper', .14); flat(c, [(L, 880), (R, 880), (R, GY), (L, GY)], 'paper', .14)
    sx = cx + 250; c.arc(sx, 520, 78, 0, 7); c.set_source_rgb(*C['yellow']); c.fill()
    for j in range(8): a = j * math.pi / 4 + t * .4; brush(c, (sx + 100 * math.cos(a), 520 + 100 * math.sin(a)), (sx + 136 * math.cos(a), 520 + 136 * math.sin(a)), 11, 500 + j, 0, 'yellow')
    for k, x in par(cx, .06, 760, hw):                                     # clouds
        r = random.Random(k); y = r.uniform(330, 560); shape(c, blob(x, y, r.uniform(60, 90), k, 9, 2.2, .7), 'paper', 9, 510 + k % 9)
    for k, x in par(cx, .16, 520, hw):                                     # far snowy hills
        r = random.Random(k + 40); h = r.uniform(170, 300); shape(c, [(x - 340, GY - 40), (x - 60, GY - 40 - h), (x + 40, GY - 40 - h * .86), (x + 340, GY - 40)], 'paper', 9, 520 + k % 9, [(x + 20, GY - 60 - h), (x + 500, GY - 60 - h), (x + 500, GY), (x + 60, GY)])
    for k, x in par(cx, .5, 140, hw):                                      # pines
        r = random.Random(k + 90)
        if r.random() < .3: continue
        h = r.uniform(170, 330); b = GY - 46; x += r.uniform(-40, 40)
        brush(c, (x, b), (x, b - 40), 14, 530 + k % 7, 0, 'ink', .9)
        for j in range(3):
            y0 = b - 30 - j * h * .3; wd = h * (.34 - .08 * j); shape(c, [(x - wd, y0), (x, y0 - h * .42), (x + wd, y0)], 'navy', 7, 540 + (k + j) % 11)
            flat(c, [(x - wd * .5, y0 - h * .2), (x, y0 - h * .42), (x + wd * .5, y0 - h * .2), (x, y0 - h * .27)], 'paper')
    for k, x in par(cx, 1, 1100, hw):                                      # telephone poles + sagging wires
        brush(c, (x, GY - 36), (x, 600), 16, 560 + k % 5, 0, 'ink', .9); brush(c, (x - 50, 630), (x + 50, 630), 11, 565 + k % 5, 0, 'ink', .9)
        for e in (-38, 38): line(c, [(x + e, 636), (x + e + 275, 700), (x + e + 550, 722), (x + e + 825, 700), (x + e + 1100, 636)], 4, 570, 'ink', .9)
    for k, x in par(cx, 1, 170, hw):                                       # fence + snow caps
        if 10400 < x < SX + 1900: continue
        box(c, x - 9, GY - 108, 18, 76, 'brick', 6, 580 + k % 4); flat(c, [(x - 13, GY - 110), (x + 13, GY - 110), (x, GY - 124)], 'paper')
    if not (10400 < cx - hw and cx + hw < SX + 1900): brush(c, (L, GY - 86), (R, GY - 86), 8, 590, 0, 'brick', .8); brush(c, (L, GY - 58), (R, GY - 58), 8, 591, 0, 'brick', .8)
def road(c, t, cx, hw):
    L, R = cx - hw - 60, cx + hw + 60
    flat(c, [(L, GY - 34), (R, GY - 34), (R, GY + 64), (L, GY + 64)], 'navy'); flat(c, [(L, GY + 64), (R, GY + 64), (R, 2900), (L, 2900)], 'paper')
    brush(c, (L, GY - 34), (R, GY - 34), 12, 600, 0, 'ink', .9); brush(c, (L, GY + 64), (R, GY + 64), 12, 601, 0, 'ink', .9)
    for k, x in par(cx, 1, 240, hw): flat(c, [(x, GY + 12), (x + 120, GY + 12), (x + 114, GY + 24), (x - 6, GY + 24)], 'yellow')
    for k, x in par(cx, 1, 330, hw): r = random.Random(k); flat(c, blob(x + r.uniform(0, 200), GY + r.uniform(120, 420), r.uniform(10, 26), k, 7, 2.4, .5), 'teal', .35)
    for k, x in par(cx, 1.12, 300, hw, 700):                                # near guardrail (slides a bit faster)
        brush(c, (x, GY + 260), (x, GY + 150), 16, 606 + k % 3, 0, 'ink', .9); flat(c, [(x - 12, GY + 140), (x + 12, GY + 140), (x, GY + 126)], 'paper')
    brush(c, (L - 400, GY + 168), (R + 400, GY + 168), 22, 609, 0, 'ink', .9); flat(c, [(L - 400, GY + 160), (R + 400, GY + 160), (R + 400, GY + 168), (L - 400, GY + 168)], 'paper')
    for b in BUMPS:                                                         # the three bumps (they stay on the road)
        x = carX(b) + 205 * CS
        if L < x < R: shape(c, [(x - 52, GY + 2), (x - 20, GY - 14), (x + 20, GY - 14), (x + 52, GY + 2)], 'ink', 7, 605)
def hsign(c, x, l1, l2, w_, col='teal', top=640, tc='paper', diamond=False):
    for e in (-1, 1): brush(c, (x + e * w_ * .32, GY - 40), (x + e * w_ * .32, top + 60), 14, 610 + e, 0, 'ink', .9)
    if diamond:
        shape(c, [(x, top - 30), (x + 150, top + 120), (x, top + 270), (x - 150, top + 120)], col, 11, 612); words(c, l1, x, top + 112, 54, 'ink'); words(c, l2, x, top + 166, 54, 'ink'); return
    box(c, x - w_ / 2, top, w_, 220, col, 12, 613); line(c, [(x - w_ / 2 + 16, top + 16), (x + w_ / 2 - 16, top + 16), (x + w_ / 2 - 16, top + 204), (x - w_ / 2 + 16, top + 204), (x - w_ / 2 + 16, top + 16)], 5, 614, 'paper', .9)
    words(c, l1, x, top + 96, 70, tc); words(c, l2, x, top + 176, 70, 'yellow' if col == 'teal' else 'ink')
SIGNS = [(1950, 'REST STOP', '1 MILE', 560, 'teal'), (4380, 'REST STOP', 'EXIT  >>', 560, 'teal'), (5000, 'BUMPY', 'ROAD', 0, 'yellow'), (8100, 'NEXT REST STOP', '80 MILES', 760, 'teal')]

# ------------------------------------------------------------ gas station
def gas_sign(c, t):
    x = SX - 720; brush(c, (x, GY - 40), (x, 520), 22, 620, 0, 'ink', .9); box(c, x - 150, 300, 300, 200, 'yellow', 13, 621); words(c, 'GAS', x, 445, 120, 'ink')
    box(c, x - 130, 500, 260, 96, 'orange', 11, 622); words(c, 'RESTROOMS', x, 566, 44, 'paper')
def canopy(c, t):
    for x in (SX - 560, SX + 120): box(c, x - 22, 730, 44, GY - 760, 'ink', 9, int(x))
    shape(c, [(SX - 700, 650), (SX + 260, 650), (SX + 260, 740), (SX - 700, 740)], 'paper', 12, 630, [(SX - 200, 700), (SX + 300, 700), (SX + 300, 760), (SX - 200, 760)]); flat(c, [(SX - 700, 700), (SX + 260, 700), (SX + 260, 740), (SX - 700, 740)], 'orange')
    flat(c, [(SX - 700, 640), (SX + 260, 640), (SX + 240, 612), (SX - 680, 612)], 'paper'); brush(c, (SX - 700, 640), (SX + 260, 640), 8, 631, 0, 'ink', .8)
    for x in (SX - 440, SX - 120): flat(c, [(x - 40, 742), (x + 40, 742), (x + 150, GY - 34), (x - 150, GY - 34)], 'yellow', .16)
    for x in (SX - 430, SX - 70):
        box(c, x - 46, GY - 260, 92, 226, 'teal', 10, int(x) + 1); box(c, x - 30, GY - 236, 60, 46, 'yellow', 6, int(x) + 2); line(c, [(x + 46, GY - 170), (x + 80, GY - 120), (x + 66, GY - 60)], 9, int(x) + 3, 'ink', .9)
def store(c, t):
    x0, x1 = SX + 600, SX + 1900
    box(c, x0, 800, x1 - x0, GY - 34 - 800, 'brick', 12, 640); flat(c, [(x0, 1120), (x1, 1120), (x1, GY - 34), (x0, GY - 34)], 'ink', .2)
    shape(c, [(x0 - 60, 770), (x1 + 60, 770), (x1 + 60, 812), (x0 - 60, 812)], 'ink', 10, 641); shape(c, [(x0 - 70, 772), (x0 - 20, 728), (x1 + 10, 722), (x1 + 70, 772)], 'paper', 9, 642)
    for k in range(int((x1 - x0) / 46)):
        r = random.Random(k); x = x0 - 40 + 46 * k; l = r.uniform(26, 70); flat(c, [(x, 812), (x + 16, 812), (x + 8, 812 + l)], 'paper')
    for wx, ww in ((x0 + 90, 430), (SX + 1490, 300)):                     # lit shop windows: shelves of colourful stuff
        box(c, wx, 880, ww, 270, 'yellow', 11, 643 + int(wx) % 7)
        for j in range(3):
            y = 960 + 70 * j; brush(c, (wx + 10, y), (wx + ww - 10, y), 7, 650 + j, 0, 'ink', .7)
            for i in range(int(ww / 34)): r = random.Random(i * 7 + j + int(wx)); col = r.choice(('teal', 'orange', 'brick', 'navy', 'paper')); flat(c, [(wx + 14 + 34 * i, y - 4), (wx + 40 + 34 * i, y - 4), (wx + 40 + 34 * i, y - r.uniform(30, 52)), (wx + 14 + 34 * i, y - r.uniform(30, 52))], col)
        brush(c, (wx + ww / 2, 880), (wx + ww / 2, 1150), 10, 660, 0, 'ink', .8)
    box(c, SX + 1150, 860, 70, 70, 'teal', 8, 661); c.arc(SX + 1185, 895, 22, 0, 7); c.set_source_rgb(*C['ink']); c.set_line_width(7); c.stroke()    # wreath
    box(c, DOOR - 140, GY - 500, 280, 80, 'yellow', 11, 662); words(c, 'RESTROOM', DOOR, GY - 440, 58, 'ink')
    box(c, DOOR - 90, GY - 410, 180, 380, 'ink', 10, 663)
    flat(c, [(DOOR - 76, GY - 398), (DOOR + 76, GY - 398), (DOOR + 76, GY - 36), (DOOR - 76, GY - 36)], 'navy'); flat(c, [(DOOR - 60, GY - 398), (DOOR + 40, GY - 398), (DOOR + 76, GY - 36), (DOOR - 20, GY - 36)], 'yellow', .25)
def door_open(t): return key(t, [(17.95, 0), (18.15, 1), (18.42, 1), (18.58, 0)])
def door_panel(c, t):
    o = door_open(t); jit = 4 * math.sin(t * 60) * (23.2 < t < 24.6) + 3 * math.sin(t * 50) * (20.5 < t < 21.1); w_ = 152 * (1 - .82 * o); x = DOOR - 76 + jit
    shape(c, [(x, GY - 398), (x + w_, GY - 398 + 26 * o), (x + w_, GY - 36 - 26 * o), (x, GY - 36)], 'teal', 9, 670, [(x + w_ * .55, GY - 420), (x + w_ + 40, GY - 420), (x + w_ + 40, GY), (x + w_ * .6, GY)])
    if o < .3:
        c.save(); c.translate(x + w_ / 2, GY - 300); c.arc(0, -30, 15, 0, 7); c.set_source_rgb(*C['paper']); c.fill(); flat(c, [(-18, -10), (18, -10), (14, 40), (-14, 40)], 'paper'); c.restore()
        occ = t > 18.6; a = .12 * math.sin((t - 18.6) * 22) * math.exp(-(t - 18.6) * 4) if occ else 0; a += .08 * math.sin(t * 40) * (23.2 < t < 24.6)
        c.save(); c.translate(x + w_ / 2, GY - 196); c.rotate(a); box(c, -58, -26, 116, 44, 'orange' if occ else 'paper', 7, 671); words(c, 'OCCUPIED' if occ else 'VACANT', 0, 8, 24, 'paper' if occ else 'teal'); c.restore()
        c.arc(x + w_ - 20, GY - 200, 8, 0, 7); c.set_source_rgb(*C['yellow']); c.fill()
def ice(c, t):
    flat(c, [(SX + 470, GY - 22), (SX + 1260, GY - 22), (SX + 1300, GY + 40), (SX + 430, GY + 40)], 'paper', .78)
    for k in range(9): brush(c, (SX + 520 + 85 * k, GY + 20), (SX + 580 + 85 * k, GY - 8), 6, 680 + k, 0, 'teal', .5)
    if t > 15.55:                                                             # Dad's slide track
        e = min(dad_feet(t), FEET1); brush(c, (SX + 540, GY + 4), (e + 30, GY + 4), 10, 689, 0, 'teal', .7)
def snowbank(c, t):
    d = 18 * clamp((t - TS) * 8); shape(c, [(SX + 360, GY - 30), (SX + 380 + d, GY - 80 + d), (SX + 440, GY - 104), (SX + 520, GY - 76), (SX + 560, GY - 30)], 'paper', 9, 690, [(SX + 480, GY - 120), (SX + 600, GY - 120), (SX + 600, GY), (SX + 470, GY)])
def poof(c, t):
    e = t - TS
    if not 0 < e < 1.4: return
    for k in range(16):
        r = random.Random(k + 300); a = r.uniform(-2.6, -.2); v = r.uniform(160, 420); x = SX + 380 + math.cos(a) * v * e; y = GY - 70 + math.sin(a) * v * e + 500 * e * e
        if y > GY: continue
        c.arc(x, y, r.uniform(10, 22) * (1 - e / 1.4), 0, 7); c.set_source_rgb(*C['paper']); c.fill()

# ------------------------------------------------------------ presents on the roof (they fly when the car stops)
PRES = [dict(lx=-250, ly=-442, w=150, h=110, col='orange', rb='yellow', to=(SX + 455, GY - 104, .35), d=.62, hh=260),
        dict(lx=-80, ly=-442, w=170, h=92, col='yellow', rb='brick', to=(SX + 560, GY - 40, -.18), d=.7, hh=300),
        dict(lx=100, ly=-442, w=124, h=124, col='brick', rb='paper', to=(SX + 1560, GY - 22, .12), d=.95, hh=360),
        dict(lx=-60, ly=-534, w=112, h=84, col='paper', rb='orange', to=(SX + 1080, 722, -.2), d=.85, hh=430)]
def present(c, q, x, y, a, s=1):
    c.save(); c.translate(x, y); c.rotate(a); c.scale(s, s); w_, h_ = q['w'], q['h']
    shape(c, [(-w_ / 2, 0), (w_ / 2, 0), (w_ / 2, -h_), (-w_ / 2, -h_)], q['col'], 9, 700 + int(w_), [(w_ * .15, -h_ - 20), (w_, -h_ - 20), (w_, 20), (w_ * .2, 20)])
    flat(c, [(-9, 0), (9, 0), (9, -h_), (-9, -h_)], q['rb']); line(c, [(0, -h_), (-30, -h_ - 26), (-8, -h_ - 10)], 8, 704, q['rb'], .8); line(c, [(0, -h_), (30, -h_ - 28), (8, -h_ - 8)], 8, 705, q['rb'], .8); c.restore()
def present_world(k, t):
    q = PRES[k]; x0, y0 = SX + q['lx'] * CS, GY + (q['ly'] + 2) * CS; u = clamp((t - TS) / q['d']); x1, y1, a1 = q['to']
    if u >= 1: return x1, y1, a1, False
    return lerp(x0, x1, u), lerp(y0, y1, u) - q['hh'] * 4 * u * (1 - u), (a1 + (6.28 if k % 2 else -6.28)) * u, True

# ------------------------------------------------------------ the car (and everyone inside it)
BODY = [(-430, -60), (-438, -200), (-390, -222), (-336, -436), (254, -436), (370, -222), (446, -234), (458, -74), (436, -60)]
WIN = [[(-380, -218), (-332, -410), (-248, -410), (-248, -218)], [(-222, -218), (-222, -410), (14, -410), (14, -218)], [(40, -218), (40, -410), (244, -410), (344, -218)]]
def car(c, t):
    x = carX(t); y = GY - hop(t) + (1.6 * math.sin(t * 37) if t < TS else 0); c.save(); c.translate(x, y); c.rotate(pitch(t)); c.scale(CS, CS)
    for w in WIN: flat(c, w, 'navy')
    for hx, hy in ((-105, -280), (95, -290), (215, -290)): shape(c, [(hx - 62, hy + 40), (hx - 54, hy - 60), (hx + 54, hy - 60), (hx + 62, hy + 40)], 'brick', 7, 720 + hx)
    c.save(); path(c, WIN[0]); c.clip(); c.translate(-298, -290); cat_head(c, t, 1.6, pick(t, [(0, 'closed'), (6.4, 'shock'), (7.9, 'open'), (10.8, 'closed'), (13.1, 'shock'), (14.9, 'open')]), (key(t, [(14.5, 0), (15, .5)]), .2)); c.restore()
    c.save(); path(c, WIN[2]); c.clip(); mom_in(c, t); dad_in(c, t); c.restore()
    c.save(); path(c, WIN[1]); c.clip(); kid_in(c, t); c.restore()
    c.new_path()
    for p in [BODY] + WIN:
        c.move_to(*p[0]); [c.line_to(*q) for q in p[1:]]; c.close_path()
    c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.set_source_rgb(*C['teal']); c.fill_preserve(); c.save(); c.clip(); flat(c, [(-500, -150), (500, -150), (500, 0), (-500, 0)], 'ink', .25); flat(c, [(-500, -184), (500, -184), (500, -162), (-500, -162)], 'orange'); flat(c, [(150, -460), (500, -460), (500, 0), (230, 0)], 'ink', .12); c.restore(); c.set_fill_rule(cairo.FILL_RULE_WINDING)
    for p in [BODY] + WIN:
        for i in range(len(p)): brush(c, p[i], p[(i + 1) % len(p)], 11, 730 + i, .01)
    for bx in (-236, 26): brush(c, (bx, -212), (bx, -84), 7, 740 + bx, 0, 'ink', .7)
    for bx in (-180, 80): brush(c, (bx, -226), (bx + 34, -226), 9, 745 + bx, 0, 'ink', .9)
    shape(c, [(424, -214), (456, -212), (458, -168), (426, -170)], 'yellow', 7, 750); shape(c, [(-440, -206), (-414, -206), (-414, -160), (-440, -160)], 'orange', 7, 751)
    if 12.95 < t < TS + .3 and int(t * 4) % 2: c.arc(444, -150, 15, 0, 7); c.set_source_rgb(*C['orange']); c.fill()           # turn signal
    if 13.2 < t < TS: flat(c, [(-414, -200), (-380, -200), (-380, -166), (-414, -166)], 'yellow')                            # brake light
    shape(c, [(-450, -86), (-380, -86), (-380, -54), (-450, -54)], 'ink', 6, 752); shape(c, [(400, -86), (470, -86), (470, -54), (400, -54)], 'ink', 6, 753)
    brush(c, (318, -300), (306, -226), 13, 754, 0, 'ink', .8)                                                                # steering wheel
    for i, p in enumerate([(-290, -436), (190, -436)]): brush(c, p, (p[0], p[1] - 22), 10, 755 + i, 0, 'ink', .9)
    brush(c, (-320, -458), (230, -458), 12, 757, 0, 'ink', .9)
    wa = x / (60 * CS)
    for wx in (-252, 252):
        c.arc(wx, -62, 82, math.pi, 0); c.set_source_rgb(*C['ink']); c.fill(); c.arc(wx, -62, 62, 0, 7); c.fill(); c.arc(wx, -62, 26, 0, 7); c.set_source_rgb(*C['yellow']); c.fill()
        for j in range(3): a = wa + j * 2.094; brush(c, (wx + 8 * math.cos(a), -62 + 8 * math.sin(a)), (wx + 40 * math.cos(a), -62 + 40 * math.sin(a)), 7, 758 + j, 0, 'ink', .8)
    if t < TS:
        for k, q in enumerate(PRES):
            wob = .03 * math.sin(t * 5 + k) + (.25 * math.sin(math.pi * clamp((t - BUMPS[0]) / 1.6)) * math.sin(t * 20) if BUMPS[0] < t < BUMPS[0] + 1.6 else 0)
            present(c, q, q['lx'], q['ly'] - (hop(t) * .6 if k == 3 else 0), wob)
        line(c, [(-320, -452), (-250, -552), (-60, -618), (100, -566), (200, -452)], 6, 760, 'ink', .8)
    c.restore()
def puffs(c, t):
    for k in range(int(t / .22) - 7, int(t / .22) + 1):
        if k < 0: continue
        te = k * .22; e = t - te; x = carX(te) - 440 * CS - 30 * e; y = GY - 52 - 50 * e; r = 12 + 34 * e
        if e < 1.5: shape(c, blob(x, y, r, k, 7), 'paper', 5 * (1 - e / 1.5), 770 + k % 5) if e < 1.2 else flat(c, blob(x, y, r, k, 7), 'paper', 1 - (e - 1.2) / .3)

def cup(c, x, y, a, full=True, t=0):
    c.save(); c.translate(x, y); c.rotate(a); shape(c, [(-24, 10), (24, 10), (30, -78), (-30, -78)], 'orange', 8, 780); shape(c, [(-34, -78), (34, -78), (30, -98), (-30, -98)], 'yellow', 7, 781); flat(c, [(-26, -40), (26, -40), (27, -54), (-27, -54)], 'paper')
    if full and abs(a) < .3:
        for j in (-1, 1): line(c, [(j * 10, -108), (j * 10 + 10 * math.sin(t * 6 + j), -132), (j * 10, -156)], 5, 782 + j, 'paper', .5)
    c.restore()
def sips(t): return key(t, [(2.95, 0), (3.12, 1), (3.4, 1), (3.55, 0), (5.92, 0), (6.08, 1), (6.42, 1), (6.55, 0), (9.45, 0), (9.65, 1), (10.55, 1), (10.75, 0)])
def dad_in(c, t):
    if t > 14.72: return
    sp = sips(t); drain = key(t, [(9.6, 0), (10.0, 1), (10.5, 1), (10.7, 0)]); emp = key(t, [(10.75, 0), (10.95, 1), (12.6, 1), (12.9, 0)])
    brk = key(t, [(12.95, 0), (13.15, 1)])
    hands = ((lerp(.6, .55, brk), lerp(.5, .1, brk)), (lerp(lerp(.1, -.42, sp), .2, max(emp * .6, brk)), lerp(lerp(-.08, -.16, sp), -.3, emp) if brk < .5 else .2))
    ey = pick(t, [(0, 'open'), (3.3, 'squint'), (4.5, 'open'), (6.3, 'happy'), (8.25, 'angry'), (9.45, 'closed'), (10.85, 'shock'), (12.55, 'shock'), (14.35, 'shock')])
    mt = pick(t, [(0, 'flat'), (1.4, 'smirk'), (3.0, 'flat'), (4.5, 'smirk'), (6.3, 'teeth'), (8.25, 'shout'), (9.4, 'flat'), (10.85, 'o'), (11.7, 'flat'), (11.9, 'o'), (12.5, 'flat'), (13.05, 'shout')])
    for a, b in ((1.45, 2.85), (4.55, 5.85), (8.3, 9.25), (11.95, 12.45), (13.1, 14.2)):
        if a < t < b and int(t * 8) % 2: mt = 'o' if mt != 'shout' else 'teeth'
    if ey == 'open' and int(t * 24 + 5) % 70 < 3: ey = 'closed'
    lk = (key(t, [(0, .6), (1.35, .6), (1.5, -.7), (2.9, -.7), (3.1, .5), (4.4, .6), (4.55, -.7), (5.9, -.7), (6.1, .5), (8.2, .5), (8.3, -.7), (9.3, -.7), (9.5, .5), (11.85, .5), (12.0, -.7), (12.55, -.7), (12.7, .8), (14.3, .8)]), key(t, [(0, 0), (9.6, 0), (9.8, -.4), (10.6, -.4), (10.8, .3), (12.0, 0)]))
    jolt = .25 * math.exp(-(t - TS) * 5) * (t > TS)
    def pr(q, tt):
        h = hands[1]; hx, hy = (158 - 12) + h[0] * tt, 26 + h[1] * tt
        if brk < .5: cup(q, hx + 6, hy + 30, lerp(lerp(0, -1.0, sp), -.9 - 1.1 * drain, sp * drain) + math.pi * emp + .4 * emp * math.sin(t * 30), t < 10.4, t)
        if 11.6 < t < 13.6:
            for j in range(2): u = ((t * 1.4 + j * .5) % 1); flat(q, blob(130 + 20 * j, -260 + 160 * u, 12, 9 + j, 7, .7, 1.1), 'paper', 1 - u)
    body(c, DAD, 215, -112, PS, w=WI, cr=.5, lean=-.02 - jolt * .6 + .06 * brk * math.sin(t * 9) * (t < TS), tilt=-.12 * drain + .06 * math.sin(t * 2) * (t < 9) - jolt, hands=hands, prop=pr, hd=dict(eyes=ey, mth=mt, look=lk, brow=.5 if t < 8.2 else -.3))
def mom_in(c, t):
    if t > 18.95: return
    ey = pick(t, [(0, 'squint'), (8.25, 'open'), (9.6, 'squint'), (11.95, 'open'), (13.05, 'shock'), (14.9, 'open')]); mt = pick(t, [(0, 'flat'), (8.3, 'smirk'), (9.6, 'flat'), (12.55, 'o'), (13.0, 'flat'), (13.05, 'o'), (14.9, 'smirk')])
    if ey in ('open', 'squint') and int(t * 24 + 31) % 66 < 3: ey = 'closed'
    lk = (key(t, [(0, -.3), (8.2, -.3), (8.35, .6), (9.4, .6), (9.6, -.3), (11.9, -.3), (12.0, .6), (13.0, .6), (14.9, .8)]), key(t, [(0, .55), (8.2, .55), (8.35, 0), (9.4, 0), (9.6, .55), (11.9, .55), (12.0, 0)]))
    jolt = .3 * math.exp(-(t - TS) * 5) * (t > TS)
    def mp(q, tt):
        y = 26 - .2 * tt - 30; shape(q, [(-120, y), (120, y - 8), (126, y + 80), (-114, y + 86)], 'yellow', 7, 790); [brush(q, (-120 + 60 * j, y - 2 * j), (-116 + 60 * j, y + 84 - 2 * j), 4, 791 + j, 0, 'ink', .5) for j in range(1, 4)]; line(q, [(-80, y + 30), (-20, y + 50), (30, y + 24), (90, y + 56)], 6, 795, 'brick', .8)
    body(c, MOM, 95, -106, PS, w=WI, cr=.5, lean=-jolt * .6, tilt=-.05 + .03 * math.sin(t * 1.7) - jolt, hands=((-.22, -.2), (.22, -.2)), prop=mp, hd=dict(eyes=ey, mth=mt, look=lk, brow=.6 if 8.25 < t < 9.5 else -.2))
def kid_in(c, t):
    if t > 15.48: return
    sq = 3.2 < t < 4.5 or 8.3 < t < 9.4 or 10.8 < t < 13; p = kid_pop(t)
    ey = pick(t, [(0, 'squint'), (1.35, 'open'), (3.3, 'squint'), (4.5, 'shock'), (6.3, 'shock'), (8.25, 'squint'), (9.6, 'shock'), (10.8, 'closed'), (11.95, 'open'), (13.05, 'shock'), (14.4, 'happy')])
    mt = pick(t, [(0, 'shout'), (1.35, 'frown'), (3.3, 'shout'), (4.45, 'o'), (6.0, 'frown'), (6.4, 'o'), (8.25, 'teeth'), (9.65, 'o'), (10.8, 'frown'), (12.0, 'flat'), (13.05, 'o'), (14.4, 'teeth')])
    for a, b in ((.05, 1.25), (3.35, 4.35), (9.7, 10.65)):
        if a < t < b and int(t * 8) % 2: mt = 'o'
    lk = (key(t, [(0, 0), (1.35, .6), (3.2, .6), (3.3, 0), (4.5, .6), (9.55, .7), (10.0, -.5), (10.7, -.6), (10.8, 0), (11.95, .6), (14.4, .6)]), key(t, [(0, -.2), (1.35, 0), (9.6, -.1)]))
    up = t < 1.3 or 3.3 < t < 4.4 or 6.3 < t < 8.1 or 13.05 < t < 14.4
    hands = ((-.45, -.55 + .1 * math.sin(t * 14)), (.45, -.55 - .1 * math.sin(t * 14))) if up else ((-.1, .6), (.1, .6))
    jolt = .4 * math.exp(-(t - TS) * 5) * (t > TS)
    body(c, SON, -105, -182 - p, PS, w=WI, cr=.5, tilt=(.14 * math.sin(t * 9) if sq else .03 * math.sin(t * 3)) - jolt + .08 * (p > 70), lean=-jolt * .6, hands=hands, hd=dict(eyes=ey, mth=mt, look=lk, brow=-.5 if sq else .2))

# ------------------------------------------------------------ outside: Dad, kid, Mom
def dad_feet(t):
    if t < 15.0: return lerp(SX + 183, SX + 430, clamp((t - 14.72) / .28))
    if t < 15.3: return lerp(SX + 430, SX + 520, (t - 15.0) / .3)
    if t < 15.5: return lerp(SX + 520, SX + 540, (t - 15.3) / .2)
    if t < 19.0: return lerp(SX + 540, FEET1, 1 - (1 - clamp((t - 15.5) / 1.2)) ** 2.2)
    return lerp(FEET1, DOOR - 170, ease((t - 19.0) / .45))
def dad_out(c, t):
    if t < 14.72: return
    x = dad_feet(t); ey, mt = 'shock', 'shout'
    if t < 15.3:                                                             # jump out + run
        u = clamp((t - 14.72) / .28); y = lerp(GY - 68, GY, u) - 210 * 4 * u * (1 - u) if t < 15.0 else GY; s = lerp(PS * CS, DS, ease(u))
        mt = 'shout' if int(t * 8) % 2 else 'teeth'
        put(c, DAD, x, y, s, side=True, lean=.25, tilt=-.05, step=t * 18, stride=80, hands=((.6, .2), (-.5, .4)), hd=dict(eyes='shock', mth=mt)); return
    if t < 19.45:
        th = math.pi / 2 * ease((t - 15.3) / .2) if t < 19.0 else math.pi / 2 * (1 - ease((t - 19.0) / .45)); ly = GY - 46 * math.sin(th) - (40 * math.sin(math.pi * clamp((t - 15.3) / .25)) if t < 15.6 else 0)
        bonk = 16.7 < t < 19.0; step_on = [s for s in (17.35, 17.6, 17.85) if 0 < t - s < .2]
        ey = 'closed' if 16.75 < t < 17.3 else 'shock' if step_on or t < 16.75 else 'squint'
        mt = 'o' if step_on else 'shout' if t < 16.6 else 'frown'
        sqz = .12 if step_on else 0
        flat(c, blob(x + 200 * math.sin(th), GY + 8, 230 * math.sin(th) + 40, 7, 9, 1, .12), 'ink', .3)
        c.save(); c.translate(x, ly); c.rotate(th); body(c, DAD, 0, 0, DS * (1 - sqz * .3), w=9.5, side=True, legs=0, step=0, stride=0, sq=sqz, hands=((.2, -.95), (.32, -1.0)) if t < 19 else ((.4, .3), (.5, .4)), hd=dict(eyes=ey, mth=mt)); c.restore()
        if 16.7 < t < 17.4:                                                   # stars after the BONK
            for j in range(3): a = t * 6 + j * 2.1; sx_, sy_ = x + 410 + 70 * math.cos(a), GY - 120 + 24 * math.sin(a); shape(c, [(sx_ + 16 * math.cos(q * math.pi / 5 - math.pi / 2) * (1 if q % 2 == 0 else .45), sy_ + 16 * math.sin(q * math.pi / 5 - math.pi / 2) * (1 if q % 2 == 0 else .45)) for q in range(10)], 'yellow', 4, 800 + j)
        return
    knock = 20.45 < t < 21.15; side = knock; dance = t > 19.45
    ey = pick(t, [(19.45, 'squint'), (20.4, 'angry'), (21.3, 'open'), (21.6, 'squint'), (23.15, 'shock'), (24.1, 'closed')]); mt = pick(t, [(19.45, 'shout'), (20.4, 'teeth'), (21.3, 'flat'), (23.15, 'o'), (24.1, 'teeth')])
    if 19.45 < t < 20.35 and int(t * 7) % 2: mt = 'o'
    if knock: hands = ((.1, .55), (.75, -.1 + .15 * abs(math.sin(t * 22))))
    elif t < 20.4: hands = ((-.35, -.62), (.35, -.62))
    else: hands = ((.22, .78), (-.22, .78))
    hop_ = (14 * abs(math.sin(t * 9)) if dance and not knock else 0) + (8 * abs(math.sin(t * 14)) if t > 24.1 else 0)
    lk = (key(t, [(19.5, -.3), (20.4, .6), (21.2, .6), (21.4, -.7), (23.0, -.7), (23.2, .7), (24.0, .7), (24.2, 0)]), key(t, [(19.5, -.4), (20.4, 0)]))
    put(c, DAD, x, GY - hop_, DS, side=side, legs=-6 if dance else 0, step=t * 18 if dance and not knock else 0, stride=10 if dance and not knock else 0, lean=.05 * math.sin(t * 9) if dance else .1, tilt=.04 * math.sin(t * 9), hands=hands, hd=dict(eyes=ey, mth=mt, look=lk, brow=-.5))
def kid_x(t):
    if t < 15.75: return lerp(SX - 105 * CS, SX + 400, clamp((t - 15.48) / .27))
    if t < 17.2: return lerp(SX + 400, FEET1 - 10, (t - 15.75) / 1.45)
    if t < 17.95: return lerp(FEET1 - 10, DOOR - 40, (t - 17.2) / .75)
    return key(t, [(17.95, DOOR - 40), (18.2, DOOR - 20), (18.4, DOOR)])
def kid_out(c, t):
    if t < 15.48 or t > 18.6: return
    x = kid_x(t)
    if t < 15.75: u = (t - 15.48) / .27; y = lerp(GY - 150 * CS, GY, u) - 160 * 4 * u * (1 - u); s = lerp(PS * CS, KS, u)
    elif t < 17.2: y = GY; s = KS
    elif t < 17.95: y = GY - 74 - 20 * abs(math.sin((t - 17.2) * 12.5)) - (60 * math.sin(math.pi * clamp((t - 17.75) / .2)) if t > 17.75 else 0); s = KS
    else: y = GY - 74 * (1 - clamp((t - 17.95) / .15)); s = KS
    if t < 17.98:
        put(c, SON, x, y, s, side=True, lean=.18, step=t * 17, stride=46, legs=-8, hands=((.5, .3), (-.4, .4)), hd=dict(eyes='happy', mth='teeth'))
    else:
        put(c, SON, x, y, s, side=False, hands=((-.1, .7), (.5, -.55 + .1 * math.sin(t * 20))), tilt=.08, hd=dict(eyes='happy', mth='smirk' if int(t * 8) % 2 else 'o', look=(-.6, .4), brow=.3))
def mom_out(c, t):
    if t < 18.95: return
    x = key(t, [(18.95, SX + 120), (19.25, SX + 420)]) if t < 19.25 else lerp(SX + 420, SX + 935, clamp((t - 19.25) / 2.05))
    if t < 19.25: u = (t - 18.95) / .3; y = lerp(GY - 80 * CS, GY, u) - 90 * 4 * u * (1 - u); s = lerp(PS * CS, MS, u)
    else: y = GY; s = MS
    walk = 19.25 < t < 21.3
    def mp(q, tt): shape(q, [(-160 if not walk else 20, 60), (-90 if not walk else 90, 56), (-88 if not walk else 92, 130), (-158 if not walk else 22, 134)], 'yellow', 6, 796)
    if walk or t < 19.25:
        put(c, MOM, x, y, s, side=True, step=t * 10, stride=30, lean=.02, hands=((.1, .55), (.1, .55)), prop=mp, hd=dict(eyes='open', mth='flat'))
    else:
        ey = pick(t, [(21.3, 'open'), (21.45, 'closed'), (22.95, 'open'), (23.4, 'squint')]); mt = pick(t, [(21.3, 'flat'), (21.45, 'smirk'), (22.95, 'flat')])
        if 21.5 < t < 22.85 and int(t * 7) % 2: mt = 'o'
        put(c, MOM, x, y, s, hands=((-.3, .32), (.3, .32)), tilt=.04 * math.sin(t * 2), prop=mp, hd=dict(eyes=ey, mth=mt, look=(key(t, [(21.4, .6), (23.1, .6), (23.3, .7)]), 0), brow=.4))

# ------------------------------------------------------------ camera + frame
DRV = [-1.0] + [k * 1.0 for k in range(14)] + [13.15, 13.55, 13.95, TS]
CAMX = [(k, carX(max(0, k)) + 30 + (V0 * k if k < 0 else 0)) for k in DRV if k <= TS] + [(15.0, SX + 430), (16.0, SX + 830), (17.0, SX + 1040), (18.5, SX + 1130), (20.5, SX + 1140), (22.5, SX + 1100), (25.0, SX + 1120)]
CAMZ = [(0, 1.0), (5.5, 1.0), (8.2, 1.04), (10.8, 1.06), (12.4, 1.14), (13.1, 1.1), (14.4, .98), (15.6, 1.03), (17.5, 1.1), (20.0, 1.15), (25.0, 1.22)]
SUBS = [(0, 1.3, '"I NEED TO PEE!!"', 150), (1.4, 2.9, '"We\'re NOT stopping."', 98), (3.3, 4.4, '"It\'s an EMERGENCY!"', 120), (4.5, 5.9, '"Grandma\'s in 3 HOURS."', 96), (6.35, 6.9, '"OOH!"', 100), (6.95, 7.5, '"OOH!!"', 122), (7.55, 8.15, '"OOOOH!!!"', 146),
        (8.3, 9.3, '"HOLD. IT."', 132), (9.7, 10.7, '"...EIGHTY?!"', 116), (10.95, 11.7, '"...uh-oh."', 70), (11.9, 12.5, '"...honey?"', 72), (12.55, 13.0, '"Hmm?"', 68), (13.05, 14.4, '"WE\'RE STOPPING!!"', 158),
        (14.75, 15.3, '"MOVE!!"', 140), (15.35, 16.6, '"WHOAAAA!!"', 140), (18.0, 18.95, '"Thanks, Dad!"', 98), (19.45, 20.35, '"NOOOO!!"', 152), (21.45, 22.95, '"I went at the LAST stop."', 86), (23.2, 24.9, '"I\'ll be a WHILE!"', 108)]
def render(f):
    t = f / FPS; ink.BOIL[0] = f // 12; s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
    cx, z = spline(t, CAMX), spline(t, CAMZ); cy = 940; hw = 540 / z + 60; vis = lambda a, b: b > cx - hw and a < cx + hw
    q = .55 * math.exp(-(t - TS) * 5) * (t > TS) + .45 * math.exp(-(t - 16.7) * 6) * (t > 16.7) + .3 * math.exp(-(t - 18.55) * 7) * (t > 18.55) + .06 * (t < TS) + .5 * sum(math.exp(-(t - b) * 9) * (t > b) for b in BUMPS)
    sx, sy = 9 * q * math.sin(t * 47), 8 * q * math.sin(t * 39 + 1)
    c.save(); c.translate(540 + sx, 960 + sy); c.scale(z, z); c.translate(-cx, -cy)
    scenery(c, t, cx, hw)
    for x, l1, l2, w_, col in SIGNS:
        if vis(x - 400, x + 400): hsign(c, x, l1, l2, w_, col, 380 if w_ > 600 else 420, diamond=w_ == 0)
    if vis(SX - 900, SX - 500): gas_sign(c, t)
    road(c, t, cx, hw)
    if vis(SX - 760, SX + 300): canopy(c, t)
    if vis(SX + 500, SX + 2000): store(c, t)
    ice(c, t); snowbank(c, t)
    for k in range(4):
        x, y, a, air = present_world(k, t)
        if t >= TS and not air: present(c, PRES[k], x, y, a, 1 if k != 0 else .92)
    flat(c, blob(carX(t), GY + 6, 470 * CS, 3, 9, 1, .07), 'ink', .35); puffs(c, t)
    L = [(1250, lambda: kid_out(c, t) if t > 17.98 else None), (1262, lambda: door_panel(c, t)), (1268, lambda: car(c, t)), (1276, lambda: mom_out(c, t)), (1280, lambda: dad_out(c, t)), (1282, lambda: kid_out(c, t) if t <= 17.98 else None)]
    for _, fn in sorted(L, key=lambda r: r[0]): fn()
    for k in range(4):
        x, y, a, air = present_world(k, t)
        if t >= TS and air: present(c, PRES[k], x, y, a, 1 if k != 0 else .92)
    poof(c, t)
    c.restore()
    D = cx                                                                   # snow + foreground reflector posts slide faster than the road
    for k in range(46):
        r = random.Random(k); fx_ = (r.random() * 1300 - D * .45 * z * r.uniform(.6, 1.1) + 30 * math.sin(t + k)) % 1300 - 110; fy = (r.random() * 1920 + t * 130 * r.uniform(.7, 1.3)) % 1920
        c.arc(fx_, fy, r.uniform(4, 9), 0, 7); c.set_source_rgb(*C['paper']); c.fill()
    for k in range(-2, 4):
        px = (k * 700 - cx * 1.5 * z) % 2100 - 500
        brush(c, (px, 1920), (px + 8, 1640), 30, 900 + k, 0, 'ink', .95); flat(c, [(px - 12, 1670), (px + 26, 1670), (px + 26, 1712), (px - 12, 1712)], 'orange')
        flat(c, blob(px + 260, 1960, 300, k + 20, 9, 1.4, .5), 'ink')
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
