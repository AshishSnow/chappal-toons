"""INK one-shot: "DAD GOT US TO THE AIRPORT 6 HOURS EARLY" (ink_airport). ONE continuous take through an airport before dawn.
The camera follows the suitcase train, the cases on the X-ray belt, Dad in the empty rope maze, the sun, and the plane.
Entrance = left, gate 7 = right. Everything is a function of time, so what falls stays fallen."""
import sys, subprocess
from ink import *
import ink
from ink_whisper import key, pick, spline, words
from ink_cocoa import put, blob
NAME = 'ink_airport'; FPS = 24; T = 26.0; N = int(T * FPS)
WALL = 1180; GY = 1275; KS, MS, DS = .66, .66, .70
GATE = 2705; SNACK = 2205; PORTAL = 2870; KSEAT, MSEAT = 2470, 2362

def lin(t, ks):
    if t <= ks[0][0]: return ks[0][1]
    for (a, u), (b, v) in zip(ks, ks[1:]):
        if t < b: return lerp(u, v, (t - a) / (b - a))
    return ks[-1][1]

# ------------------------------------------------------------ set
def sky(t): return key(t, [(13.6, 0), (15.5, 1)])
def outside(c, t):
    """everything behind the glass: sky, sun, snow, runway, plane"""
    k = sky(t); P = [(1480, 340), (3300, 340), (3300, 1110), (1480, 1110)]; c.save(); path(c, P); c.clip(); flat(c, P, 'navy'); flat(c, P, 'teal', ease(k * 1.3 - .3))
    for j in range(4): flat(c, [(1480, 980 - 150 * j), (3300, 980 - 150 * j), (3300, 1110), (1480, 1110)], 'orange', .34 * math.sin(math.pi * k) * (1 - .12 * j))
    for i in range(34): r = random.Random(i); x, y = r.uniform(1500, 3250), r.uniform(350, 760); k < .5 and (c.arc(x, y, r.uniform(2, 4.5), 0, 7), c.set_source_rgba(*C['paper'], 1 - 2 * k), c.fill())
    if k < .6: c.arc(2110, 640 - 300 * k, 46, 0, 7); c.set_source_rgba(*C['paper'], 1 - k * 1.6); c.fill()
    if k > .05:                                             # the sun races across the glass
        a = key(t, [(13.75, 0), (15.6, 1)]); x = lerp(2960, 2120, a); y = 900 - 330 * math.sin(a * 2.2); c.arc(x, y, 64, 0, 7); c.set_source_rgb(*C['yellow']); c.fill(); [brush(c, (x + 84 * math.cos(q), y + 84 * math.sin(q)), (x + 120 * math.cos(q), y + 120 * math.sin(q)), 10, 5 + int(q * 9), 0, 'yellow') for q in [j * math.pi / 4 + t for j in range(8)]]
    for x, h in ((1500, 70), (1700, 130), (1960, 80), (2200, 110), (2560, 90), (2900, 130)): flat(c, [(x, 965), (x + 130, 965 - h), (x + 300, 965)], 'ink', .45)
    flat(c, [(1480, 965), (3300, 965), (3300, 1110), (1480, 1110)], 'paper'); flat(c, [(1480, 965), (3300, 965), (3300, 1110), (1480, 1110)], 'navy', .45 * (1 - k))
    for x in range(1520, 3300, 130): flat(c, [(x, 1040), (x + 60, 1040), (x + 50, 1052), (x - 10, 1052)], 'ink', .5)
    plane(c, t)
    for i in range(46): r = random.Random(i + 70); c.arc(1480 + (r.random() * 1820 + 14 * math.sin(t + i)) % 1820, 340 + (r.random() * 770 + t * 60 * r.uniform(.6, 1.2)) % 770, r.uniform(3, 7), 0, 7); c.set_source_rgb(*C['paper']); c.fill()
    c.restore()
def plane_x(t): return 2385 + lin(t, [(21.5, 0), (21.9, -40), (22.3, -170), (23.1, -440), (23.5, -760), (24.5, -2100)])
def plane(c, t):
    x = plane_x(t); y = 705 + 2 * math.sin(t * 9) * (t > 21.5); up = key(t, [(23.3, 0), (24.5, 1)]); c.save(); c.translate(x + 700, y); c.rotate(.14 * up); c.translate(-700, -120 * up); p = lambda q: [(a, b) for a, b in q]
    if x < 900: c.restore(); return
    for a in (190, 640): brush(c, (a, 90), (a, 225), 16, 300 + a, 0, 'ink', .9); c.arc(a, 235, 26, 0, 7); c.set_source_rgb(*C['ink']); c.fill()
    shape(c, p([(760, -80), (850, -290), (960, -300), (965, -40)]), 'orange', 11, 301, p([(880, -320), (1000, -320), (1000, 0), (860, 0)]))
    shape(c, p([(0, 22), (46, -46), (150, -108), (800, -108), (990, -46), (960, -6), (760, 92), (700, 108), (130, 108), (26, 70)]), 'paper', 12, 302, p([(-20, 60), (1000, 40), (1000, 140), (-20, 140)]))
    flat(c, p([(16, 42), (900, 42), (850, 62), (22, 62)]), 'orange'); shape(c, p([(52, -38), (118, -80), (150, -78), (150, -30)]), 'teal', 8, 303)
    for k, a in enumerate((250, 375, 500)):                 # three big windows: Mom, kid, cat
        lit = t > 21.6; q = [(a + 59 * math.cos(j * math.pi / 6), -22 + 63 * math.sin(j * math.pi / 6)) for j in range(12)]; shape(c, q, 'yellow' if lit else 'navy', 9, 304 + k)
        if lit:
            c.save(); path(c, q); c.clip(); c.translate(a, 0)
            if k == 0: head(c, MOM, 35, eyes='happy', mth='smirk', w=5)
            elif k == 1: c.translate(0, -10); head(c, SON, 35, eyes='happy', mth='shout' if int(t * 6) % 3 else 'smirk', w=5); h = 8 * math.sin(t * 18); shape(c, [(28 + h, -56), (46 + h, -60), (50, -30), (34, -28)], 'skin', 5, 309)
            else: c.translate(0, -8); cat_head(c, t, 1.05, 'open', (-.1, .3))
            c.restore()
    for a in range(610, 780, 56): c.arc(a, -24, 15, 0, 7); c.set_source_rgb(*C['ink']); c.fill(); c.arc(a, -24, 9, 0, 7); c.set_source_rgb(*C['yellow' if t > 21.6 else 'navy']); c.fill()
    shape(c, p([(420, 74), (590, 74), (800, 176), (700, 186)]), 'brick', 11, 310); shape(c, blob(560, 150, 42, 4, 9, 1.5, .8), 'orange', 9, 311); c.restore()
def glasswall(c, t):
    for x in range(1480, 3301, 260): flat(c, [(x - 11, 340), (x + 11, 340), (x + 11, 1120), (x - 11, 1120)], 'ink')
    for y in (340, 1110): flat(c, [(1470, y - 13), (3300, y - 13), (3300, y + 13), (1470, y + 13)], 'ink')
    flat(c, [(1470, 1122), (3300, 1122), (3300, WALL), (1470, WALL)], 'brick')
def lobby(c, t):
    flat(c, [(-1500, 200), (1480, 200), (1480, WALL), (-1500, WALL)], 'paper'); flat(c, [(-1500, 940), (1480, 940), (1480, WALL), (-1500, WALL)], 'skin')
    for x in range(-1400, 1480, 170): brush(c, (x, 330), (x, WALL), 5, x, 0, 'ink', .4)
    brush(c, (-1500, 940), (1480, 940), 8, 3, 0, 'ink', .8)
    x, w_, h_ = -690, 250, 560; box(c, x - 26, WALL - h_ - 26, w_ + 52, h_ + 26, 'ink', 10, 11); flat(c, [(x, WALL - h_), (x + w_, WALL - h_), (x + w_, WALL), (x, WALL)], 'navy'); c.save(); c.rectangle(x, WALL - h_, w_, h_); c.clip(); flat(c, [(x, WALL), (x, WALL - 90), (x + w_, WALL - 130), (x + w_, WALL)], 'paper')
    for k in range(14): r = random.Random(k); c.arc(x + r.random() * w_, WALL - h_ + (r.random() * h_ + t * 70) % h_, r.uniform(4, 8), 0, 7); c.set_source_rgb(*C['paper']); c.fill()
    c.restore(); brush(c, (x + w_ / 2, WALL - h_), (x + w_ / 2, WALL), 14, 12, 0, 'ink', .9); box(c, x + 10, 520, 230, 66, 'yellow', 9, 13); words(c, 'AIRPORT', x + 125, 571, 48, 'ink')
    for k, (q, col) in enumerate(((-330, 'teal'), (-40, 'orange'), (470, 'teal'))):                     # travel posters
        box(c, q, 500, 190, 260, 'ink', 10, 14 + k); box(c, q + 16, 516, 158, 228, col, 6, 17 + k); c.arc(q + 120, 580, 28, 0, 7); c.set_source_rgb(*C['yellow']); c.fill(); flat(c, [(q + 18, 742), (q + 18, 690), (q + 95, 640 if k != 1 else 600), (q + 172, 700), (q + 172, 742)], 'navy' if k != 1 else 'brick')
    cx, cy = 250, 560; c.arc(cx, cy, 98, 0, 7); c.set_source_rgb(*C['ink']); c.fill(); c.arc(cx, cy, 82, 0, 7); c.set_source_rgb(*C['yellow']); c.fill()     # the big clock: 6 o'clock
    for k in range(12): a = k * math.pi / 6; brush(c, (cx + 64 * math.cos(a), cy + 64 * math.sin(a)), (cx + 76 * math.cos(a), cy + 76 * math.sin(a)), 8, 20 + k)
    brush(c, (cx, cy), (cx, cy + 44), 14, 33, 0, 'ink', .8); brush(c, (cx, cy), (cx, cy - 62), 10, 34, 0, 'brick', .8)
    box(c, -60, 1010, 500, WALL - 990, 'teal', 11, 35); box(c, -80, 984, 540, 30, 'brick', 9, 36); words(c, 'CHECK-IN', 190, 1120, 70, 'paper'); box(c, 70, 925, 90, 60, 'ink', 7, 37); shape(c, [(330, 984), (336, 950), (364, 950), (370, 984)], 'yellow', 6, 38)
    # security machine's wall sign
    box(c, 930, 420, 360, 88, 'yellow', 10, 39); words(c, 'SECURITY', 1110, 486, 70, 'ink')
def lamp(c, x, t):
    c.save(); c.translate(x, 200); brush(c, (0, 0), (0, 70), 7, int(x), 0, 'ink', .9); flat(c, [(-110, 100), (110, 100), (300, 1250), (-300, 1250)], 'yellow', .10); shape(c, [(-120, 70), (120, 70), (104, 100), (-104, 100)], 'orange', 8, int(x) + 5); flat(c, [(-96, 102), (96, 102), (88, 112), (-88, 112)], 'yellow'); c.restore()
BOARD = [(0, 'FLIGHT 7', 'NOON'), (12.3, 'FLIGHT 7', 'IN 6 HOURS'), (13.8, 'FLIGHT 7', 'IN 5 HOURS'), (14.15, 'FLIGHT 7', 'IN 4 HOURS'), (14.5, 'FLIGHT 7', 'IN 3 HOURS'), (14.85, 'FLIGHT 7', 'IN 2 HOURS'), (15.2, 'FLIGHT 7', 'IN 1 HOUR'), (17.2, 'FLIGHT 7', 'IN 5 MIN'), (19.1, 'FLIGHT 7', 'BOARDING!'), (21.5, 'FLIGHT 7', 'CLOSED'), (23.35, 'NEXT FLIGHT', 'TOMORROW')]
def board(c, t):
    for e in (-1, 1): brush(c, (2330 + 130 * e, 190), (2330 + 130 * e, 365), 9, 41 + e, 0, 'ink', .9)
    box(c, 2140, 362, 380, 178, 'ink', 12, 43); b0, l1, l2 = [b for b in BOARD if b[0] <= t][-1]; e = t - b0
    if e < .28 and t > 1: r = random.Random(int(t * 12)); l2 = ''.join(r.choice('AEHKNORTX38') if q != ' ' else q for q in l2); l1 = l1 if b0 < 23 else ''.join(r.choice('AEHKNORTX38') for q in l1)
    al = 'paper' if l2 != 'BOARDING!' or int(t * 4) % 2 else 'orange'; words(c, l1, 2330, 432, 56, 'yellow'); words(c, l2, 2330, 512, 66, al); brush(c, (2160, 450), (2500, 450), 5, 44, 0, 'navy', .8)

# ---- security: arch, belt, X-ray box + screen
def arch(c, t):
    on = 2.95 < t < 3.75 and int(t * 10) % 2 == 0
    for x in (722, 866): box(c, x, 830, 26, WALL + 40 - 830, 'teal', 9, int(x))
    box(c, 708, 786, 198, 56, 'orange' if on else 'navy', 10, 51); words(c, 'BEEP!' if on else 'OK', 807, 829, 42, 'paper')
BSTOP, BGO, BEX = 5.3, 7.15, 1440
def belt(t): return 230 * min(t, BSTOP) + 900 * max(0, t - BGO)
CASES = [dict(c='orange', off=150, land=3.6, st='yellow'), dict(c='teal', off=255, land=4.43, st='paper'), dict(c='yellow', off=355, land=5.05, st='brick')]
PTS = [(-900, GY), (1560, GY), (1640, 1196), (2085, 1196), (2085, 1246), (1612, 1246), (1612, 1298), (2100, 1298), (2300, 1275), (GATE, GY)]
CUM = [0]
for (a, b), (p, q) in zip(PTS, PTS[1:]): CUM.append(CUM[-1] + math.hypot(p - a, q - b))
def P(s):
    """point on Dad's route (through every lane of the empty rope maze) + facing direction"""
    s = max(0, min(CUM[-1] - .01, s)); i = [k for k in range(len(CUM) - 1) if CUM[k] <= s][-1]; u = (s - CUM[i]) / (CUM[i + 1] - CUM[i]); a, b = PTS[i], PTS[i + 1]; d = -1 if b[0] < a[0] - 1 else 1
    return lerp(a[0], b[0], u), lerp(a[1], b[1], u), d
def dad_s(t):
    if t < 7.7: return 900 + lin(t, [(0, 100), (2.9, 780), (4.4, 1560)])
    return lin(t, [(7.7, 2460), (8.0, 2560), (10.9, 4330), (11.35, CUM[-1])])
REST = [(2590, 1318, 1.57), (2300, 1306, 0), (2455, 1326, 1.57)]
def case_at(k, t):
    """(x, y bottom, angle) of suitcase k"""
    q = CASES[k]; g = t - .004
    if t < 3.05: x, y, _ = P(dad_s(t) - q['off']); return x, y + 8, .05 * math.sin(t * 22 + k)
    if t < q['land']:
        x0 = P(dad_s(3.05) - q['off'])[0]; h = q['land'] - .34
        if t < h: return lerp(x0, 850, (t - 3.05) / (h - 3.05)), GY + 8, .05 * math.sin(t * 22 + k)
        u = (t - h) / .34; return lerp(850, 950, u), lerp(GY + 8, 1112, u) - 190 * u * (1 - u) * 1.6, .5 * math.sin(u * math.pi)
    bx = lambda s: 950 + belt(s) - belt(q['land'])
    slot = P(dad_s(7.7) - q['off'])[0]; tx = BGO + (BEX - bx(BGO)) / 900                           # time it shoots off the end
    if t < tx: return bx(t), 1112, 0
    if t < 8.05 + .12 * k:
        u = clamp((t - tx) / (8.05 + .12 * k - tx)); x1, y1, _ = P(dad_s(8.05 + .12 * k) - q['off']); return lerp(BEX, x1, u), lerp(1112, y1 + 8, u * u) - 160 * u * (1 - u), .6 * math.sin(u * math.pi)
    cr = 11.2 + .07 * k
    if t < cr: x, y, _ = P(dad_s(t) - q['off']); return x, y + 8, .06 * math.sin(t * 24 + k)
    x0, y0, _ = P(dad_s(cr) - q['off']); u = clamp((t - cr) / (.62 + .1 * k)); rx, ry, ra = REST[k]; b = 18 * math.exp(-(t - cr - .7) * 8) * abs(math.sin((t - cr) * 17)) if u >= 1 else 0
    return lerp(x0, rx, u), lerp(y0 + 8, ry, u) - (300 + 60 * k) * 4 * u * (1 - u) * .7 - b, (ra - 2 * math.pi * (1 if k != 1 else 1)) * u if u < 1 else ra
def suitcase(c, k, t, x, y, a):
    q = CASES[k]; c.save(); c.translate(x, y - 8); lay = abs(a - 1.57) < .01; c.translate(0, -38 if lay else -62); c.rotate(a)
    for e in (-1, 1): c.arc(30 * e, 56, 10, 0, 7); c.set_source_rgb(*C['ink']); c.fill()
    line(c, [(-20, -52), (-20, -92), (20, -92), (20, -52)], 9, 60 + k, 'ink', .9)
    shape(c, [(-46, -48), (-38, -56), (38, -56), (46, -48), (46, 46), (38, 52), (-38, 52), (-46, 46)], q['c'], 9, 63 + k, [(10, -70), (70, -70), (70, 70), (6, 70)]); brush(c, (-18, -46), (-18, 42), 6, 66 + k, 0, 'ink', .6); brush(c, (18, -46), (18, 42), 6, 69 + k, 0, 'ink', .6); box(c, -14, -20, 28, 24, q['st'], 5, 72 + k); c.restore()
def xcat(c, t):
    """the cat inside, seen by the X-ray"""
    m = 7.05 < t < 7.6; tl = 14 * math.sin(t * 5); l = lambda p, w, s: line(c, p, w, s, 'paper', .8)
    l([(-52, 26), (-40, 2), (-10, -8), (22, -2)], 8, 80); l([(-52, 26), (-74, 10 + tl), (-68, -22 + tl)], 6, 84)
    for j in range(5): l([(-32 + 12 * j, -2), (-36 + 12 * j, 26)], 5, 90 + j)
    for j in (-40, -22, 16, 30): l([(j, 22), (j + 5, 50)], 6, 96 + j)
    c.translate(38, -24); shape(c, [(-24, -6), (-24, -34), (-8, -20), (10, -20), (26, -34), (26, -6), (14, 16), (-12, 16)], 'paper', 5, 99)
    for e in (-1, 1): c.arc(1 + 11 * e, -6, 6.5, 0, 7); c.set_source_rgb(*C['ink']); c.fill()
    flat(c, [(-9, 8), (11, 8), (8, 28 if m else 12), (-6, 28 if m else 12)], 'ink')
def security(c, t):
    for x in (960, 1190, 1400): box(c, x, 1140, 22, GY - 1150, 'ink', 7, x)
    shape(c, [(905, 1112), (1445, 1112), (1445, 1150), (905, 1150)], 'ink', 10, 101); off = belt(t) % 45; [brush(c, (915 + (45 * j + off) % 525, 1122), (905 + (45 * j + off) % 525, 1142), 6, 102, 0, 'paper', .8) for j in range(12)]
def xray(c, t):
    box(c, 1040, 925, 225, 190, 'teal', 12, 103); [flat(c, [(x, 985), (x + 14, 985), (x + 14, 1110), (x, 1110)], 'ink') for x in (1050, 1070, 1222, 1242)]; words(c, 'X-RAY', 1152, 1062, 46, 'paper')
    brush(c, (1152, 925), (1152, 890), 26, 104, 0, 'ink', .9); box(c, 1012, 640, 280, 254, 'ink', 13, 105); c.save(); c.rectangle(1030, 658, 244, 218); c.clip(); flat(c, [(1030, 658), (1274, 658), (1274, 876), (1030, 876)], 'navy')
    for j in range(6): brush(c, (1030, 670 + 40 * j), (1274, 670 + 40 * j), 3, 106, 0, 'teal', .8)
    for k, q in enumerate(CASES):
        x, y, a = case_at(k, t)
        if q['land'] < t < 7.6 and 900 < x < 1440:
            c.save(); c.translate(1152 + (x - 1150) * 1.7, 775); shape(c, [(-100, -84), (100, -84), (100, 84), (-100, 84)], 'teal', 8, 107)
            if k == 1: c.save(); c.scale(1.12, 1.12); c.translate(4, 6); xcat(c, t); c.restore()
            else:
                for (u, v, r) in ((-46, -22, 34), (40, 24, 40), (-34, 48, 22), (52, -48, 20)): c.arc(u, v, r, 0, 7); c.set_source_rgb(*C['paper']); c.set_line_width(6); c.stroke(); line(c, [(u, v - r * .6), (u, v), (u + r * .5, v)], 5, 108 + k, 'paper')
            c.restore()
    sy = 658 + (t * 160) % 218; flat(c, [(1030, sy), (1274, sy), (1274, sy + 8), (1030, sy + 8)], 'yellow', .6); c.restore()
    if 5.5 < t < 7.6 and int(t * 5) % 2: c.arc(1272, 626, 18, 0, 7); c.set_source_rgb(*C['ink']); c.fill(); c.arc(1272, 626, 13, 0, 7); c.set_source_rgb(*C['orange']); c.fill()

# ---- rope maze, seats, cart, gate
def ropes(c, row):
    y = (1172, 1222, 1272, 1322)[row]; xs = list(range(1640, 2081, 88))
    for a, b in zip(xs, xs[1:]): line(c, [(a, y - 92), ((a + b) / 2, y - 66), (b, y - 92)], 11, 200 + row * 9, 'brick', .9)
    for x in xs: brush(c, (x, y), (x, y - 100), 10, x + row, 0, 'ink', .9); c.arc(x, y - 104, 9, 0, 7); c.set_source_rgb(*C['yellow']); c.fill(); flat(c, [(x - 20, y + 4), (x + 20, y + 4), (x + 12, y - 8), (x - 12, y - 8)], 'ink')
def seats(c):
    for x in (MSEAT, KSEAT): 
        for q in (x - 46, x + 40): box(c, q, 1180, 10, 84, 'ink', 5, q)
        shape(c, [(x - 56, 1040), (x + 56, 1040), (x + 50, 1170), (x - 50, 1170)], 'navy', 10, x); shape(c, [(x - 58, 1166), (x + 58, 1166), (x + 62, 1194), (x - 62, 1194)], 'teal', 9, x + 1)
def pretzel(c, x, y, s, a=0, sd=0):
    c.save(); c.translate(x, y); c.rotate(a); c.scale(s, s); R = [(0, 26), (-30, 8), (-38, -20), (-18, -36), (0, -14), (18, -36), (38, -20), (30, 8), (0, 26)]; X = [(-20, 22), (0, -14), (20, 22)]
    for col, w in (('ink', 24), ('brick', 14)): 
        for q in (R, X): line(c, q, w, 210 + sd, col, .95)
    for (u, v) in ((-30, -12), (30, -12), (-16, 16), (16, 16), (-14, -30)): c.arc(u, v, 3.2, 0, 7); c.set_source_rgb(*C['paper']); c.fill()
    c.restore()
def cart(c, t):
    for x in (2010, 2140): c.arc(x, GY - 14, 30, 0, 7); c.set_source_rgb(*C['ink']); c.fill(); c.arc(x, GY - 14, 14, 0, 7); c.set_source_rgb(*C['yellow']); c.fill()
    for x in (1982, 2160): brush(c, (x, 1080), (x, 860), 13, x, 0, 'ink', .9)
    box(c, 1968, 1070, 208, 170, 'orange', 11, 221); words(c, 'PRETZELS', 2072, 1172, 46, 'paper'); flat(c, [(1986, 910), (2156, 910), (2156, 1068), (1986, 1068)], 'yellow', .35)
    for k in range(4):
        if k == 3 and t > 19.5: continue
        pretzel(c, 2030 + 84 * (k % 2), 962 + 70 * (k // 2), .78, .04 * math.sin(t * 2 + k), k)
    for k in range(6): shape(c, [(1950 + 41 * k, 800), (1991 + 41 * k, 800), (1993 + 41 * k, 876), (1972 + 41 * k, 892), (1950 + 41 * k, 876)], ('brick', 'paper')[k % 2], 7, 222 + k)
def portal(c, t):
    x = PORTAL; o = key(t, [(0, 0), (19.0, 0), (19.4, 1), (21.3, 1), (21.6, 0)])
    flat(c, [(x - 44, 830), (x, 800), (x, 1296), (x - 44, 1226)], 'ink'); o > 0 and flat(c, [(x - 38, 846), (x, 822), (x, 1290), (x - 38, 1226)], 'yellow', .75 * o)
def portal_front(c, t):
    x = PORTAL; shape(c, [(x, 780), (x + 420, 780), (x + 420, 1300), (x, 1300)], 'teal', 13, 231, [(x + 150, 700), (x + 500, 700), (x + 500, 1320), (x + 110, 1320)]); box(c, x - 60, 690, 320, 96, 'yellow', 11, 232); words(c, 'GATE 7', x + 70, 764, 76, 'ink')
    c.arc(x - 26, 660, 24, 0, 7); c.set_source_rgb(*C['ink']); c.fill(); c.arc(x - 26, 660, 12, 0, 7); c.set_source_rgb(*C['orange' if 19.1 < t < 20.4 else 'navy']); c.fill()     # loudspeaker
def plant(c, x, t):
    for a in (-1.0, -.5, 0, .5, 1.0): q = a + .03 * math.sin(t * 1.5 + a * 3); shape(c, [(x, 1130), (x + 60 * math.sin(q) - 18, 1060 - 40 * math.cos(q)), (x + 120 * math.sin(q), 1130 - 150 * math.cos(q)), (x + 60 * math.sin(q) + 18, 1070 - 30 * math.cos(q))], 'teal', 7, int(a * 10) + 240)
    shape(c, [(x - 44, 1124), (x + 44, 1124), (x + 32, 1212), (x - 32, 1212)], 'brick', 9, 246)
def rings(c, t):
    for k in range(5):                                      # the boarding chime travels left... straight past Dad
        r = (t - 19.1 - k * .13) * 620
        if not 90 < r < 1000: continue
        al = (1 - r / 1000) ** .6 * (1 - .15 * k); o, q = [], []
        for i in range(15): a = math.pi - .5 + i / 14; h = 10 * math.sin(i / 14 * math.pi) * al; px, py = PORTAL - 30 + r * math.cos(a), 665 + r * .7 * math.sin(a) + r * .16; o.append((px + h * math.cos(a), py + h * math.sin(a))); q.append((px - h * math.cos(a), py - h * math.sin(a)))
        flat(c, o + q[::-1], 'yellow', .9 * al)

# ------------------------------------------------------------ flying holiday clothes + hat
def bits(c, t, air):
    e = t - 11.75
    if e < 0: return
    for k in range(15):
        r = random.Random(40 + k); D = r.uniform(.8, 1.5); u = clamp(e / D); x = 2440 + r.uniform(-330, 330) * (1 - (1 - u) ** 1.6); y = lerp(1250, r.choice((r.uniform(1225, 1250), r.uniform(1310, 1350))), u) - r.uniform(320, 620) * 4 * u * (1 - u) * .8
        if (u < 1) != air: continue
        col = ('paper', 'orange', 'teal', 'yellow', 'brick')[k % 5]; c.save(); c.translate(x, y); c.rotate((1 - u) * r.uniform(-9, 9) + .2 * (k % 3 - 1)); u >= 1 and c.scale(1.15, .55)
        if k % 3 == 0: shape(c, [(-30, -22), (30, -22), (34, 24), (8, 24), (0, 4), (-8, 24), (-34, 24)], col, 6, 250 + k)          # shorts
        elif k % 3 == 1: shape(c, [(-10, -30), (12, -30), (12, 6), (34, 14), (30, 28), (-10, 26)], col, 6, 250 + k)               # sock
        else: shape(c, [(-18, -26), (18, -26), (40, -8), (28, 6), (20, 0), (20, 30), (-20, 30), (-20, 0), (-28, 6), (-40, -8)], col, 6, 250 + k)
        c.restore()
def sunhat(c, x, y, a=0, s=1):
    c.save(); c.translate(x, y); c.rotate(a); c.scale(s, s); shape(c, [(-120, 4), (-60, -14), (60, -14), (120, 4), (60, 20), (-60, 20)], 'yellow', 9, 270); shape(c, [(-58, -8), (-46, -66), (46, -66), (58, -8)], 'yellow', 9, 271, [(10, -80), (80, -80), (80, 0), (10, 0)]); flat(c, [(-57, -26), (57, -26), (58, -8), (-58, -8)], 'orange'); c.restore()
def open_case(c):
    x, y, _ = REST[2]; shape(c, [(x - 70, y - 92), (x + 74, y - 92), (x + 66, y - 42), (x - 62, y - 42)], 'ink', 9, 272); shape(c, [(x - 62, y - 46), (x + 66, y - 46), (x + 58, y), (x - 54, y)], 'yellow', 9, 273); brush(c, (x - 40, y - 24), (x + 44, y - 24), 6, 274, 0, 'ink', .6)

# ------------------------------------------------------------ cast
def cat_head(c, t, s, ey, lk):
    c.save(); c.scale(s, s); shape(c, [(-34, -10), (-32, -46), (-12, -30), (12, -30), (32, -46), (34, -10), (17, 18), (-17, 18)], 'orange', 6, 53)
    for e in (-1, 1): eye(c, 14 * e, -7, 10, 'closed' if int(t * 24) % 70 < 3 else ey, e, 4, lk, 54 + e)
    brush(c, (-4, 7), (5, 7), 5, 58); c.restore()
def cat(c, t):
    if 12.4 < t < 20.3:                                     # head pops out of the teal case
        x, y, _ = REST[1]; u = back((t - 12.4) / .3); c.save(); c.rectangle(x - 80, y - 300, 160, 178); c.clip(); cat_head(c.translate(x, y - 138 + 60 * (1 - u)) or c, t, 1, pick(t, [(0, 'shock'), (13.2, 'open'), (14.2, 'closed'), (19.2, 'shock')]), (.3, .1)); c.restore()
    if 20.3 <= t < 21.6:
        u = (t - 20.3) / 1.1; x = lerp(2300, PORTAL + 90, u); y = lerp(1306, 1262, clamp(u * 2)) - 130 * max(0, math.sin(clamp(u / .3) * math.pi)); c.save(); c.translate(x, y); s = math.sin(t * 20) * 12
        line(c, [(-44, -44), (-80, -66), (-74, -104)], 16, 59, 'ink', .7)
        for j, a in enumerate((-34, -20, 22, 36)): brush(c, (a, -24), (a + s * (1 if j % 2 else -1), 0), 13, 60 + j, 0, 'ink', .8)
        shape(c, [(-50, -20), (-48, -54), (36, -56), (44, -22)], 'orange', 7, 64); c.translate(50, -66); cat_head(c, t, .95, 'happy', (.4, 0)); c.restore()

def flipx(c, x, on):
    if on: c.translate(2 * x, 0); c.scale(-1, 1)
def dad(c, t):
    x, y, d = P(dad_s(t)); side = t < 4.5 or 7.6 < t < 11.3; mv = 1 if side else 0; bob = 0
    if t > 15.7: x = key(t, [(16.2, GATE), (17.5, SNACK)]); y = GY; side = 16.25 < t < 22.5; mv = clamp((17.45 - t) * 5) if t > 16.2 else 0; d = -1 if side else 1
    run = t < 11.4; jog = 4.5 <= t < 7.6
    ey = pick(t, [(0, 'shock'), (4.5, 'shock'), (11.3, 'happy'), (12.5, 'open'), (13.6, 'closed'), (15.6, 'shock'), (16.2, 'happy'), (17.5, 'open'), (20.5, 'happy'), (21.3, 'open'), (22.5, 'shock'), (23.6, 'open'), (24.75, 'happy')])
    mt = pick(t, [(0, 'shout'), (1.2, 'flat'), (2.5, 'shout'), (3.3, 'o'), (4.5, 'shout'), (5.5, 'teeth'), (7.6, 'shout'), (8.5, 'flat'), (9.75, 'shout'), (10.7, 'flat'), (11.3, 'shout'), (12.4, 'smirk'), (15.6, 'o'), (15.9, 'smirk'), (17.7, 'smirk'), (20.5, 'smirk'), (22.5, 'o'), (23.2, 'shout'), (23.75, 'flat'), (24.75, 'shout')])
    for a, b in ((.05, 1.15), (2.5, 3.1), (4.5, 5.3), (7.7, 8.4), (9.8, 10.6), (11.4, 12.2), (14.0, 14.9), (15.8, 16.8), (17.8, 18.8), (20.5, 21.2), (23.75, 24.5), (24.8, 25.8)):
        if a < t < b and int(t * 8) % 2: mt = 'o'
    rb = math.sin(t * 60) * .02 * (15.45 < t < 15.9); sf = .02 * math.sin(t * 2.2)
    if side and run: hands = ((.45 * math.sin(t * 15), .5), (-.55 if t < 3.05 or t > 7.9 else -.45 * math.sin(t * 15), .35))
    elif jog: hands = ((-.35, -.25 + .2 * math.sin(t * 16)), (.1, -.35 + .25 * math.sin(t * 16 + 1)))
    elif 11.3 <= t < 12.4: hands = ((-.35, -.62), (.35, -.62))
    elif 15.45 < t < 16.25: hands = ((.1, .6), (-.1, .6))
    elif side: hands = ((.2, .6), (.5 if 17.7 < t else .25, (.1 + .1 * math.sin(t * 3)) if 17.7 < t < 19.5 else .3 if t > 17.7 else .6))
    elif t >= 24.75: hands = ((-.4, -.6), (.4, -.6))
    elif t >= 22.5: hands = ((-.15, .75), (.22, .2))
    else: hands = ((-.28, .38), (.28, .38))                 # proud, hands on hips
    if jog: bob = 14 * abs(math.sin(t * 8))
    if t >= 24.75: bob = 46 * abs(math.sin((t - 24.75) * 6.5))
    f = -1 if d < 0 and side else 1; tr = [0]
    def pr(q, tt):
        if t > 12.35: q.save(); sunhat(q, 8 if side else 3, -190 - 0, (.06 * math.sin(t * 3)) + (.05 if side else -.08), 1.28 if not side else 1.1); q.restore()
        if t > 19.6 and (side or t > 22.5): h = hands[1]; pretzel(q, (34 if side else 146) + h[0] * tt, 18 + h[1] * tt - 34, 1.25, .1, 9)
    lk = (key(t, [(12, .3), (15.5, .2), (22.5, .5), (22.9, .2), (23.5, -.7), (23.8, .1), (24.4, .25)]), key(t, [(12.2, 0), (15.5, 0), (15.6, .5), (16.2, 0), (22.5, -.6), (23.6, -.6), (24.5, -.7), (24.8, 0)])); c.save(); flipx(c, x, f < 0)
    put(c, DAD, x, y - bob, DS, side=side, lean=(.20 if run and side else .02 * mv) + rb + sf * .5, tilt=(-.06 if run else 0) + sf + (-.12 * key(t, [(22.5, 0), (22.8, 1), (24.6, 1), (24.8, 0)])), step=t * (15 if run else 10), stride=(78 if run else 34) * mv if not jog else 22, hands=hands, prop=pr, hd=dict(eyes=ey, mth=mt, look=lk, brow=-.4 if t > 11 else .5)); c.restore()
def rope(c, t):
    """tow line: Dad's hand -> the suitcases"""
    if not (t < 3.05 or 8.35 < t < 11.2): return
    x, y, d = P(dad_s(t)); p = [(x - d * 70, y - 190)]
    for k in range(3): a, b, r = case_at(k, t); p.append((a, b - 100))
    line(c, p, 7, 280, 'ink', .9)

def kid(c, t):
    f = 1; st = 0; y = GY; side = False; s = KS; cr = 0; kw = {}
    if t < 3.05: x, y, a = case_at(0, t); y -= 112; x -= 4; cr = .55; side = False; hands = ((-.4, -.3 + .1 * math.sin(t * 9)), (.4, -.3 - .1 * math.sin(t * 9)))
    elif t < 3.5: u = (t - 3.05) / .45; x0, y0, _ = case_at(0, 3.049); x = lerp(x0, 790, u); y = lerp(y0 - 112, GY + 10, u) - 240 * u * (1 - u); hands = ((-.5, -.5), (.5, -.5))
    elif t < 7.75: x = key(t, [(3.5, 790), (4.6, 1000)]); side = t < 4.55; st = 30 * side; y = GY + 10; hands = ((-.1, .8), (.1, .8))
    elif t < 20.4: x = lin(t, [(7.75, 1000), (8.8, 1560), (9.75, 2110), (10.2, 2250), (10.9, 2310), (11.35, 2440)]) if t < 11.35 else key(t, [(11.35, 2440), (12.0, KSEAT)]); side = t < 12.0; st = 40 * side; y = key(t, [(7.75, GY + 10), (8.8, 1368), (10.5, 1368), (11.4, GY)]); hands = ((-.1, .8), (.1, .8))
    else: x = lin(t, [(20.4, KSEAT), (20.55, KSEAT), (21.4, PORTAL + 120)]); side = t > 20.5; st = 34 * side; y = key(t, [(20.4, GY), (21.2, 1262)]); hands = ((.2, .6), (-.2, .6))
    if 12.0 <= t < 20.4: cr = .5; y = 1262; hands = ((-.12, .62), (.12, .62))
    if 8.8 < t < 9.8: hands = ((-.1, .8), (-.5, .05))
    slp = 14.0 < t < 19.15
    ey = pick(t, [(0, 'happy'), (3.05, 'shock'), (3.6, 'open'), (6.4, 'open'), (7.05, 'shock'), (7.7, 'open'), (11.9, 'shock'), (13, 'squint'), (14.0, 'closed'), (19.15, 'shock'), (20, 'happy')]); mt = pick(t, [(0, 'shout'), (3.05, 'o'), (3.6, 'smirk'), (5.5, 'flat'), (6.4, 'o'), (6.9, 'teeth'), (7.7, 'flat'), (11.9, 'o'), (12.8, 'flat'), (19.15, 'o'), (19.9, 'smirk')])
    if slp: mt = 'o' if math.sin(t * 3) > 0 else 'flat'
    if 8.8 < t < 9.7 and int(t * 8) % 2: mt = 'o'
    if ey == 'open' and int(t * 24 + 30) % 80 < 3: ey = 'closed'
    if x > PORTAL + 110: return
    put(c, SON, x, y, s, side=side, cr=cr, lean=.05 * side + .02 * math.sin(t * 2), tilt=(-.22 + .03 * math.sin(t * 3) if slp else 0) + .02 * math.sin(t * 2.6), step=t * 13, stride=st, hands=hands, hd=dict(eyes=ey, mth=mt, look=(key(t, [(0, .2), (4.6, .5), (6.3, .5), (6.6, -.5), (7.0, .2), (12.1, .4), (19.2, .5), (19.9, -.4)]), key(t, [(4.6, -.4), (7, -.1), (19.2, -.5)])), brow=-.4))

def mom(c, t):
    ey = pick(t, [(0, 'shock'), (3.5, 'squint'), (5.6, 'open'), (5.9, 'shock'), (7.75, 'open'), (11.9, 'shock'), (12.4, 'squint'), (14.1, 'closed'), (19.2, 'shock'), (20, 'open')]); mt = pick(t, [(0, 'teeth'), (1.25, 'shout'), (2.45, 'teeth'), (3.5, 'flat'), (5.9, 'o'), (7.75, 'flat'), (11.9, 'o'), (12.4, 'flat'), (19.2, 'o'), (19.85, 'shout'), (20.6, 'flat')])
    for a, b in ((1.25, 2.4), (12.5, 13.5), (19.85, 20.45)):
        if a < t < b and int(t * 7) % 2: mt = 'o'
    fly = key(t, [(0, 1), (3.0, 1), (3.5, 0)])
    if t < 3.5:                                             # towed like a flag behind the last suitcase
        hx0, hy, _ = case_at(2, min(t, 3.05)); hx0 -= 44; hy = hy - 108 + 10 * math.sin(t * 11); a = math.radians(116) * fly + .10 * math.sin(t * 12) * fly; L = 405
        c.save(); c.translate(hx0, hy + (GY - hy - 0) * 0); fx = -L * math.sin(a); fy = L * math.cos(a)
        fx, fy = lerp(60, fx, fly), lerp(GY - hy, fy, fly); c.translate(fx, fy); c.rotate(a)
        body(c, MOM, 0, 0, MS, w=9.5, hands=((.16, -.8), (-.16, -.8)) if fly > .3 else ((-.2, .6), (.2, .6)), legs=8 + 16 * math.sin(t * 17) * fly, stride=22 * fly, step=t * 20, hd=dict(eyes=ey, mth=mt, look=(0, -.5))); c.restore(); return
    side = False; st = 0; y = GY; cr = 0; hands = ((-.16, .82), (.16, .82)); x0 = P(dad_s(3.05) - 355)[0] + 16
    if t < 7.75: x = key(t, [(3.7, x0), (5.6, 868)]); side = 3.75 < t < 5.5; st = 30 * side; hands = hands if t < 5.9 else ((-.14, .02), (.14, .02))
    elif t < 20.45: x = lin(t, [(7.75, 868), (8.8, 1420), (9.75, 1960), (10.2, 2130), (10.9, 2200), (11.35, 2320)]) if t < 11.35 else key(t, [(11.35, 2320), (12.0, MSEAT)]); side = t < 11.95; st = 44 * side; y = key(t, [(7.75, GY), (8.8, 1350), (10.5, 1350), (11.4, GY)])
    else: x = lin(t, [(20.5, MSEAT), (21.45, PORTAL + 120)]); side = True; st = 42; y = key(t, [(20.5, GY), (21.2, 1256)])
    if 11.95 <= t < 20.45: cr = .5; y = 1258; hands = ((-.1, .6), (.1, .6))
    if 19.8 < t < 20.45: hands = ((-.28, -.28), (.12, .6))
    slp = 14.1 < t < 19.2
    if x > PORTAL + 110: return
    if ey == 'open' and int(t * 24 + 10) % 76 < 3: ey = 'closed'
    put(c, MOM, x, y, MS, side=side, cr=cr, lean=.04 * side + .015 * math.sin(t * 2), tilt=(.2 + .03 * math.sin(t * 2.6) if slp else 0), step=t * 11.5, stride=st, hands=hands, hd=dict(eyes=ey, mth=mt, look=(key(t, [(5.6, .5), (12.2, .5), (19.2, .5), (19.7, -.5)]), key(t, [(5.6, -.5), (12.2, -.1), (12.5, -.7), (13.0, -.1), (19.2, -.5), (19.7, 0)])), brow=.6 if 12.3 < t < 14 else -.2))
    if 12.1 < t < 20.4:                                     # somebody's sock ended up on her head
        sw = .04 * math.sin(t * 2.6) + (.2 if slp else 0); c.save(); c.translate(x + (70 if slp else 0), y - 398 + (14 if slp else 0)); c.rotate(sw); shape(c, [(-30, -22), (22, -30), (30, 0), (56, 26), (36, 42), (4, 14), (-26, 12)], 'orange', 7, 281); c.restore()

def guard(c, t):
    ey = pick(t, [(0, 'closed'), (3.0, 'shock'), (3.7, 'squint'), (5.4, 'shock'), (6.45, 'squint'), (7.05, 'shock'), (9, 'shock')]); mt = pick(t, [(0, 'flat'), (3.0, 'o'), (3.7, 'flat'), (5.4, 'o'), (6.45, 'flat'), (7.05, 'teeth')])
    if 5.45 < t < 6.3 and int(t * 7) % 2: mt = 'flat'
    pt = key(t, [(5.35, 0), (5.6, 1), (7.4, 1), (7.8, 0)]); body(c, GUARD, 1385, GY - 84, .68, w=9.5, lean=.01 * math.sin(t * 2), tilt=-.06 * pt, hands=((lerp(-.1, -.55, pt), lerp(.7, -.05, pt)), (.14, .7)), hd=dict(eyes=ey, mth=mt, look=(pick(t, [(0, 0), (4.4, -.5), (6.3, -.6)]), pick(t, [(0, 0), (4.4, -.3), (6.3, .35), (7.05, -.3)])), brow=.4))

# ------------------------------------------------------------ camera + frame
CAMX = [(0, -130), (2.7, 480), (4.8, 1160), (7.3, 1180), (8.9, 1850), (10.2, 1890), (11.7, 2490), (16.0, 2505), (17.7, 2345), (19.0, 2370), (20.6, 2400), (22.4, 2310), (26.0, 2290)]
CAMZ = [(0, 1.04), (3.0, 1.06), (5.2, 1.08), (7.2, 1.11), (8.8, 1.06), (10.2, 1.08), (11.6, 1.14), (13.2, 1.2), (15.6, 1.16), (18, 1.12), (20.6, 1.06), (23.2, 1.1), (26.0, 1.2)]
SUBS = [(0, 1.15, '"WE\'RE LATE!!!"', 150), (1.25, 2.4, '"It leaves at NOON!"', 98), (2.5, 3.2, '"EXACTLY!!"', 130), (4.45, 5.3, '"GO! GO! GO!"', 118), (5.45, 6.3, '"Is that a CAT?"', 96), (6.4, 6.95, '"...no."', 66), (7.05, 7.6, '"Meow."', 72), (7.7, 8.5, '"RUN!!!"', 150), (8.8, 9.7, '"Dad. It\'s EMPTY."', 94), (9.78, 10.75, '"RULES ARE RULES!"', 122),
        (11.35, 12.25, '"WE MADE IT!!!"', 144), (12.45, 13.5, '"SIX. HOURS."', 100), (13.95, 15.0, '"First in line."', 84), (15.75, 16.8, '"Just ONE snack."', 86), (17.75, 18.9, '"Salt... or CHEESE?"', 84), (19.1, 19.75, 'DING DONG!', 104), (19.82, 20.45, '"HONEY?!"', 112), (20.5, 21.3, '"ONE minute!"', 92), (22.3, 23.3, '"BYE, DAD!!"', 104), (23.75, 24.55, '"Tomorrow?"', 74), (24.75, 26.0, '"I\'M EARLY!!!"', 146)]
def render(f):
    t = f / FPS; ink.BOIL[0] = f // 12; s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
    cx, z = spline(t, CAMX), spline(t, CAMZ); cy = 1010 - 40 * (z - 1.1); hw = 540 / z + 60; vis = lambda a, b: b > cx - hw and a < cx + hw
    q = .5 * math.exp(-max(0, t - 11.3) * 4) * (t >= 11.3) + .12 * (t < 3) + .35 * clamp((t - 22.6) * 2) * clamp((24.2 - t) * 2); sx, sy = 9 * q * math.sin(t * 47), 8 * q * math.sin(t * 39 + 1)
    c.save(); c.translate(540 + sx, 960 + sy); c.scale(z, z); c.translate(-cx, -cy)
    flat(c, [(-1500, -900), (3600, -900), (3600, 1200), (-1500, 1200)], 'ink')
    if vis(-1500, 1480): lobby(c, t)
    if vis(1480, 3300): outside(c, t); glasswall(c, t)
    flat(c, [(-1500, 200), (3500, 200), (3500, 330), (-1500, 330)], 'navy'); flat(c, [(-1500, 322), (3500, 322), (3500, 336), (-1500, 336)], 'ink')
    flat(c, [(-1500, WALL), (3600, WALL), (3600, 2700), (-1500, 2700)], 'teal'); flat(c, [(-1500, WALL), (3600, WALL), (3600, 2700), (-1500, 2700)], 'ink', .22)
    for k in range(-12, 42):
        x = -300 + 110 * k; b = cx + (x - cx) * 2.4
        if vis(min(x, b), max(x, b)): brush(c, (x, WALL), (b, 2180), 5, 20 + k, 0, 'ink', .4)
    for y in (1235, 1330, 1480, 1700): brush(c, (cx - hw, y), (cx + hw, y), 4, 19, 0, 'ink', .9)
    for x in range(1500, 3200, 260): flat(c, [(x, WALL + 8), (x + 230, WALL + 8), (x - 353, 2300), (x - 864, 2300)], 'yellow' if t > 14.4 else 'paper', .12 + .16 * sky(t))
    brush(c, (cx - hw, WALL), (cx + hw, WALL), 13, 21, 0, 'ink', .9)
    for x in (-420, 60, 620, 1330, 1750, 2650, 3050):
        if vis(x - 320, x + 320): lamp(c, x, t)
    L = [(1100, lambda: board(c, t)), (1150, lambda: vis(1480, 1600) and plant(c, 1520, t)), (1151, lambda: arch(c, t)), (1152, lambda: guard(c, t) if vis(1200, 1520) else None), (1153, lambda: security(c, t)), (1156, lambda: xray(c, t)), (1190, lambda: vis(1900, 2200) and cart(c, t)), (1191, lambda: seats(c)), (1192, lambda: portal(c, t)), (1210, lambda: rings(c, t)), (1400, lambda: portal_front(c, t)), (1229, lambda: bits(c, t, False)), (1500, lambda: bits(c, t, True))]
    for r in range(4): L.append(((1172, 1222, 1272, 1322)[r], lambda r=r: vis(1600, 2120) and ropes(c, r)))
    dy = P(dad_s(t))[1] + 2 if t < 15.7 else 1276.5
    L += [(dy, lambda: (rope(c, t), dad(c, t))), (1380 if t < 3.5 else (1369 if 8 < t < 11 else 1263), lambda: kid(c, t)), (1378 if t < 3.5 else (1351 if 8 < t < 11 else 1259), lambda: mom(c, t)), (1340, lambda: cat(c, t) if t < 20.3 else None), (1264, lambda: cat(c, t) if t >= 20.3 else None)]
    for k in range(3):
        x, y, a = case_at(k, t); g = CASES[k]; on = g['land'] - .34 < t < 7.9
        def dr(k=k, x=x, y=y, a=a):
            if k == 2 and t > 11.8 + .1: open_case(c); return
            suitcase(c, k, t, x, y, a)
        L.append((1154 + .1 * k if on else (y - 2 if t > 11.2 else y - 6), dr))
    for _, fn in sorted(L, key=lambda q: q[0]): fn()
    if 11.75 < t < 12.35:                                   # the sun hat sails onto Dad's head
        u = (t - 11.75) / .6; sunhat(c, lerp(2440, GATE + 2, u), lerp(1250, GY - 470 + 24, u) - 250 * 4 * u * (1 - u) * .8, u * 12.56, .9)
    c.restore()
    for x, k in ((-330, 0), (760, 2), (1750, 2), (2850, 0), (3650, 2)):     # foreground silhouettes slide faster than the room
        px = 540 + (x - cx * 1.45) * z + 300
        if -420 < px < 1500:
            if k == 0: [flat(c, [(px - 150 + 20 * j, 1920 - 90 * j), (px + 170 - 26 * j, 1920 - 90 * j), (px + 166 - 26 * j, 1836 - 90 * j), (px - 146 + 20 * j, 1836 - 90 * j)], 'ink') for j in range(3)]; line(c, [(px - 80, 1660), (px - 80, 1590), (px + 70, 1590), (px + 70, 1660)], 16, 5, 'ink', .9)
            else: [flat(c, [(px, 1930), (px + 120 * math.sin(a) - 30, 1820 - 40 * math.cos(a)), (px + 230 * math.sin(a) + 10 * math.sin(t * 1.4), 1770 - 110 * math.cos(a)), (px + 120 * math.sin(a) + 30, 1830 - 30 * math.cos(a))], 'ink') for a in (-1.1, -.55, 0, .55, 1.1)]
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
