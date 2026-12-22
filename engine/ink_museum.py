"""INK one-shot: "DON'T TOUCH ANYTHING." (ink_museum). ONE continuous take through a natural history museum on a snowy day:
the brick-red VASE GALLERY (marble bust with moving eyes, giant zigzag vase, thin vase on a pedestal, arched snowy windows) |
a cream column | the tall teal DINO HALL (glass roof with snow, painted volcano mural, a huge skeleton on a plinth, a pigeon on its skull) |
the GUARD with his flip sign. Dad's rule: DON'T TOUCH ANYTHING. The kid walks through the whole museum with his hands UP.
Dad knocks over the vase (and puts it back upside down), then leans on the tail... one tiny bone rolls to the guard... and the whole dinosaur goes.
Carriers: the walk, the falling vase, the rolling tail bone, the collapse wave + Dad's sprint, the walk out. Home = left, guard = right."""
import sys, subprocess
from ink import *
import ink
from ink_whisper import key, pick, spline
from ink_cocoa import put, blob
from ink_airport import lin, flipx
from ink_rink import speak, blink
from ink_tree import reach, head_at, puff, rings
import ink_motion as M
import ink_plus as P_
from ink_plus import put
NAME = 'ink_museum'; FPS = 30; T = 26.4; N = int(T * FPS)
GY = 1275; BK = GY - 100; WX = 1335; CEIL = GY - 1180; PL = GY - 78          # PL = top of the dino plinth
KS, DS, US = .64, .68, .66
V1, V2 = 660, 1180; PT = GY - 215; VH = 104                                  # vases; pedestal top; half height of the thin vase
BUMP = 5.8; TIP = 6.5; GOT = 6.88; BACK = 9.75; LEAN = 13.5; TINK = 14.15; TOK = 15.7; WAVE = 17.3; WD = 1.85; CLONK = 19.72; FLIP = 22.45; LAST = 25.45
DX = 2285; GX = 2600; SX = 2785

# ------------------------------------------------------------ set
def snow(c, x0, y0, w_, h_, t, n, sd):
    for k in range(n): r = random.Random(k + sd); c.arc(x0 + (r.random() * w_ + 14 * math.sin(t * .9 + k)) % w_, y0 + (r.random() * h_ + t * 70 * r.uniform(.7, 1.2)) % h_, r.uniform(4, 8), 0, 7); c.set_source_rgb(*C['paper']); c.fill()
def words(c, s, x, y, z, col): c.select_font_face('Lilita One'); c.set_font_size(z); e = c.text_extents(s); c.move_to(x - e.x_advance / 2, y); c.set_source_rgb(*C[col]); c.show_text(s); c.new_path()
def archwin(c, x, y, w_, h_, t, sd):
    def A(g): return [(x - g, y + h_ + g), (x - g, y)] + [(x + w_ / 2 - (w_ / 2 + g) * math.cos(a), y - (w_ / 2 + g) * math.sin(a)) for a in [k * math.pi / 8 for k in range(1, 8)]] + [(x + w_ + g, y), (x + w_ + g, y + h_ + g)]
    shape(c, A(20), 'paper', 10, sd); shape(c, A(0), 'navy', 7, sd + 1); c.save(); path(c, A(0)); c.clip()
    flat(c, [(x, y + h_), (x, y + h_ * .7), (x + w_ * .3, y + h_ * .58), (x + w_ * .7, y + h_ * .76), (x + w_, y + h_ * .62), (x + w_, y + h_)], 'paper')
    for k in range(3): u = x + w_ * (.2 + .32 * k); shape(c, [(u - 24, y + h_ * .74), (u, y + h_ * .42), (u + 24, y + h_ * .74)], 'teal', 5, sd + 3 + k)
    snow(c, x, y - w_ / 2, w_, h_ + w_ / 2, t, 16, sd); c.restore()
    brush(c, (x + w_ / 2, y - w_ / 2), (x + w_ / 2, y + h_), 10, sd + 7, 0, 'ink', .8); brush(c, (x, y), (x + w_, y), 10, sd + 8, 0, 'ink', .8); brush(c, (x, y + h_ * .5), (x + w_, y + h_ * .5), 9, sd + 9, 0, 'ink', .8)
def column(c, x, w_, sd):
    shape(c, [(x - w_ / 2, CEIL + 60), (x + w_ / 2, CEIL + 60), (x + w_ / 2, BK + 20), (x - w_ / 2, BK + 20)], 'paper', 10, sd, [(x + w_ * .14, 0), (x + w_, 0), (x + w_, GY), (x + w_ * .14, GY)])
    for k in (-.24, 0, .24): brush(c, (x + k * w_, CEIL + 110), (x + k * w_, BK - 30), 6, sd + 1, 0, 'ink', .4)
    for y, h_ in ((CEIL + 36, 50), (BK - 10, 48)): box(c, x - w_ * .68, y, w_ * 1.36, h_, 'paper', 9, sd + 3)
def gallery(c, t):
    flat(c, [(-500, -500), (WX, -500), (WX, BK), (-500, BK)], 'brick'); flat(c, [(-500, -500), (WX, -500), (WX, CEIL), (-500, CEIL)], 'ink')
    for x in range(-440, WX, 92):
        for y in range(int(CEIL) + 130, int(BK) - 180, 116): q = 46 * ((y // 116) % 2); flat(c, [(x + q, y - 17), (x + q + 10, y), (x + q, y + 17), (x + q - 10, y)], 'orange', .4)
    archwin(c, 330, GY - 760, 210, 400, t, 401); archwin(c, 860, GY - 760, 210, 400, t, 421); archwin(c, -210, GY - 760, 210, 400, t, 441)
    # two paintings: a very serious potato farmer... and his potato
    for x, k in ((655, 0), (1190, 1)):
        c.save(); c.translate(x, GY - 690); c.rotate(.02 * (1 - 2 * k)); box(c, -84, -102, 168, 204, 'yellow', 10, 451 + k); box(c, -60, -78, 120, 156, 'navy', 6, 453 + k)
        if k == 0: shape(c, [(-46, 76), (-34, 34), (34, 34), (46, 76)], 'teal', 5, 455); shape(c, [(-24, -34), (24, -34), (28, 20), (0, 42), (-28, 20)], 'skin', 5, 456); shape(c, [(-46, -30), (46, -30), (22, -40), (18, -64), (-18, -64), (-22, -40)], 'paper', 5, 457); [brush(c, (q - 6, -8), (q + 6, -8), 5, 458, 0, 'ink', .8) for q in (-11, 11)]; brush(c, (-10, 20), (10, 20), 5, 459, 0, 'ink', .8)
        else: shape(c, blob(0, 4, 40, 460, 9, 1.1, .85), 'skin', 6, 461); [brush(c, (a, b), (a + 7, b + 2), 5, 462, 0, 'ink', .8) for a, b in ((-20, -8), (8, -14), (14, 14), (-10, 16))]
        c.restore()
    flat(c, [(-500, BK - 130), (WX, BK - 130), (WX, BK), (-500, BK)], 'navy'); brush(c, (-500, BK - 130), (WX, BK - 130), 13, 463, 0, 'yellow', .8)
    for x in range(-440, WX, 150): line(c, [(x, BK - 108), (x + 112, BK - 108), (x + 112, BK - 18), (x, BK - 18), (x, BK - 108)], 5, 464, 'ink', .6)
    flat(c, [(-500, CEIL), (WX, CEIL), (WX, CEIL + 40), (-500, CEIL + 40)], 'yellow'); brush(c, (-500, CEIL + 42), (WX, CEIL + 42), 12, 465, 0, 'ink', .8); brush(c, (-500, CEIL), (WX, CEIL), 12, 466, 0, 'ink', .8)
    for x in range(-480, WX, 60): flat(c, [(x, CEIL + 8), (x + 30, CEIL + 8), (x + 30, CEIL + 32), (x, CEIL + 32)], 'orange')
    for x in (420, 965):                                                       # brass lamps
        a = .03 * math.sin(t * 1.1 + x); c.save(); c.translate(x, CEIL + 40); c.rotate(a); brush(c, (0, 0), (0, 120), 7, 467, 0, 'ink', .9); shape(c, [(-20, 116), (20, 116), (62, 176), (-62, 176)], 'yellow', 9, 468); shape(c, blob(0, 184, 20, 469, 8), 'paper', 5, 470); c.restore()
def bust(c, t):
    """marble bust: its eyes follow the trouble, its eyebrows judge"""
    x, y = 200, GY - 190; pedestal(c, x, 130, y, 480); m = 'paper'
    shape(c, [(x - 78, y), (x - 70, y - 60), (x - 22, y - 84), (x + 22, y - 84), (x + 70, y - 60), (x + 78, y)], m, 8, 482, [(x + 10, y - 100), (x + 100, y - 100), (x + 100, y), (x + 20, y)])
    shape(c, [(x - 46, y - 178), (x + 46, y - 178), (x + 50, y - 110), (x + 22, y - 68), (x - 22, y - 68), (x - 50, y - 110)], m, 8, 483, [(x + 14, y - 190), (x + 80, y - 190), (x + 80, y - 60), (x + 6, y - 60)])
    shape(c, blob(x, y - 182, 54, 484, 11, 1.05, .52), m, 8, 485); shape(c, blob(x, y - 74, 34, 486, 9, 1, .7), m, 7, 487)
    for q in (-20, 20): eye(c, x + q, y - 130, 12, 'open' if t > 1.3 else 'shock', 1 if q > 0 else -1, 5, (.6, .1), 488); brush(c, (x + q - 16, y - 154 + (6 if q < 0 else 0)), (x + q + 16, y - 154 + (0 if q < 0 else 6)), 8, 489, 0, 'ink', .6)
    line(c, [(x - 2, y - 126), (x + 9, y - 106), (x - 3, y - 102)], 5, 490)
def pedestal(c, x, w_, y, sd):
    shape(c, [(x - w_ * .4, y + 24), (x + w_ * .4, y + 24), (x + w_ * .4, GY - 34), (x - w_ * .4, GY - 34)], 'teal', 9, sd, [(x + w_ * .1, y), (x + w_, y), (x + w_, GY), (x + w_ * .1, GY)]); box(c, x - w_ / 2, y, w_, 28, 'paper', 8, sd + 1); box(c, x - w_ / 2, GY - 48, w_, 32, 'paper', 8, sd + 2)
def bigvase(c, t):
    x, y = V1, GY - 60; box(c, x - 105, y, 210, 46, 'paper', 9, 500)
    e = t - 1.0; a = .02 * math.exp(-e * 2) * math.sin(e * 20) if e > 0 else 0
    P = [(-46, 0), (-72, -60), (-104, -170), (-92, -262), (-42, -318), (-40, -352), (-60, -378), (60, -378), (40, -352), (42, -318), (92, -262), (104, -170), (72, -60), (46, 0)]
    c.save(); c.translate(x, y); c.rotate(a)
    for d in (-1, 1): line(c, [(d * 44, -340), (d * 108, -330), (d * 100, -250)], 24, 502 + d, 'ink', .9); line(c, [(d * 44, -340), (d * 108, -330), (d * 100, -250)], 11, 504 + d, 'yellow', .9)
    shape(c, P, 'orange', 11, 506); c.save(); path(c, P); c.clip()
    flat(c, [(-120, -290), (120, -290), (120, -262), (-120, -262)], 'navy'); flat(c, [(-120, -72), (120, -72), (120, -46), (-120, -46)], 'navy')
    line(c, [(-120 + 30 * k, -222 if k % 2 else -186) for k in range(9)], 15, 507, 'yellow', .9); line(c, [(-120 + 30 * k, -120 if k % 2 else -156) for k in range(9)], 15, 520, 'paper', .9)
    flat(c, [(30, -400), (130, -400), (130, 0), (10, 0)], 'ink', .28); c.restore(); c.restore()
def thinvase(c, x, y, a):
    c.save(); c.translate(x, y); c.rotate(a); P = [(-26, 100), (-42, 40), (-46, -14), (-20, -56), (-16, -80), (-32, -102), (32, -102), (16, -80), (20, -56), (46, -14), (42, 40), (26, 100)]
    shape(c, P, 'yellow', 9, 530); c.save(); path(c, P); c.clip(); flat(c, [(-60, -20), (60, -20), (60, 6), (-60, 6)], 'brick'); line(c, [(-60 + 20 * k, 26 if k % 2 else 48) for k in range(7)], 9, 531, 'navy', .9); flat(c, [(12, -120), (60, -120), (60, 120), (4, 120)], 'ink', .25); c.restore(); c.restore()
def vase_state(t):
    y0 = PT - 100
    if t < BUMP: return V2, y0, 0
    if t < TIP: e = t - BUMP; a = (.06 + .3 * e) * math.sin(e * 15); return V2 + abs(a) * 26, y0 - abs(a) * 10, a
    if t < GOT: u = (t - TIP) / (GOT - TIP); return lerp(V2 + 8, 1322, u), lerp(y0, GY - 146, u * u) - 40 * math.sin(math.pi * u), 1.35 * u
    if t < 9.3: return 1322 + 3 * math.sin(t * 9) * math.exp(-(t - GOT) * 2), GY - 146 + (8 * math.exp(-(t - GOT) * 7)), 1.35
    if t < BACK: u = ease((t - 9.3) / (BACK - 9.3)); return lerp(1322, V2, u), lerp(GY - 146, y0 - 4, u) - 60 * math.sin(math.pi * u), lerp(1.35, math.pi, u)
    e = t - BACK; return V2, y0 - 4, math.pi + .07 * math.exp(-e * 2.4) * math.sin(e * 16)

def dinohall(c, t):
    flat(c, [(WX, -500), (3400, -500), (3400, CEIL), (WX, CEIL)], 'navy'); snow(c, WX, -420, 2000, 500, t, 60, 600)
    flat(c, [(WX, CEIL), (3400, CEIL), (3400, BK), (WX, BK)], 'teal')
    for x in range(WX + 40, 3400, 230): brush(c, (x, CEIL), (x + 120, -420), 12, 601, 0, 'ink', .9)
    brush(c, (WX, CEIL - 170), (3400, CEIL - 170), 10, 602, 0, 'ink', .9)
    # painted mural: hills, volcano, ferns
    Y = BK - 130; flat(c, [(WX, Y - 330), (1600, Y - 420), (1900, Y - 300), (2200, Y - 390), (2700, Y - 280), (3100, Y - 380), (3400, Y - 300), (3400, Y), (WX, Y)], 'navy', .38)
    shape(c, [(2360, Y - 260), (2500, Y - 560), (2560, Y - 545), (2620, Y - 562), (2790, Y - 240)], 'navy', 0, 603); shape(c, [(2500, Y - 560), (2560, Y - 545), (2620, Y - 562), (2640, Y - 500), (2600, Y - 440), (2580, Y - 500), (2545, Y - 420), (2524, Y - 490), (2478, Y - 512)], 'orange', 0, 604)
    for k in range(6): u = (k + t * .35) % 6; c.arc(2560 + 34 * u + 12 * math.sin(u * 2 + t), Y - 590 - 48 * u, 30 + 13 * u, 0, 7); c.set_source_rgba(*C['paper'], .5 * min(1, u * 1.5) * min(1, (6 - u) / 2)); c.fill()
    for x in range(WX + 70, 3400, 210):
        for j in range(7): a = -2.8 + j * .42; q = 120 + 20 * math.sin(j * 2 + x); brush(c, (x, Y + 10), (x + q * math.cos(a), Y + 10 + q * math.sin(a)), 24, 605 + j, .12, 'navy', .3)
    c.arc(1700, CEIL + 210, 74, 0, 7); c.set_source_rgba(*C['yellow'], .85); c.fill()
    flat(c, [(WX, Y), (3400, Y), (3400, BK), (WX, BK)], 'brick'); brush(c, (WX, Y), (3400, Y), 13, 612, 0, 'yellow', .8)
    for x in range(WX + 60, 3400, 150): line(c, [(x, Y + 22), (x + 112, Y + 22), (x + 112, Y + 112), (x, Y + 112), (x, Y + 22)], 5, 613, 'ink', .6)
    flat(c, [(WX, CEIL), (3400, CEIL), (3400, CEIL + 36), (WX, CEIL + 36)], 'paper'); brush(c, (WX, CEIL + 38), (3400, CEIL + 38), 12, 614, 0, 'ink', .8); brush(c, (WX, CEIL), (3400, CEIL), 14, 615, 0, 'ink', .8)
    a = .025 * math.sin(t * 1.2); c.save(); c.translate(1960, CEIL + 36); c.rotate(a)                         # banner
    for d in (-1, 1): brush(c, (d * 150, 0), (d * 150, 46), 6, 616, 0, 'ink', .9)
    shape(c, [(-190, 42), (190, 42), (190, 142), (0, 160), (-190, 142)], 'yellow', 9, 617); words(c, 'DINO HALL', 0, 118, 66, 'ink'); c.restore()
    box(c, 2860, GY - 700, 330, 600, 'ink', 12, 618); box(c, 2900, GY - 780, 250, 66, 'orange', 8, 619); words(c, 'EXIT', 3025, GY - 730, 52, 'paper')
def floors(c, t):
    flat(c, [(-500, BK), (3400, BK), (3400, 2500), (-500, 2500)], 'skin')
    for i in range(-8, 40):
        for j, (ya, yb) in enumerate(((BK, BK + 60), (BK + 60, BK + 150), (BK + 150, BK + 290), (BK + 290, BK + 520), (BK + 520, 2500))):
            if (i + j) % 2 == 0:
                f = lambda x, y: x + (y - BK) * -.22; w_ = 130; x = -300 + i * w_; flat(c, [(f(x, ya), ya), (f(x + w_, ya), ya), (f(x + w_, yb), yb), (f(x, yb), yb)], 'paper', .85)
    brush(c, (-500, BK), (3400, BK), 14, 620, 0, 'ink', .8)
    for x in (400, 930): flat(c, [(x, BK + 4), (x + 180, BK + 4), (x - 60, 1750), (x - 300, 1750)], 'yellow', .3)
def plinth(c, t):
    shape(c, [(1500, PL - 22), (2350, PL - 22), (2400, PL + 26), (1470, PL + 26)], 'paper', 10, 630); shape(c, [(1470, PL + 26), (2400, PL + 26), (2400, PL + 66), (1470, PL + 66)], 'navy', 10, 631); box(c, 1880, PL + 32, 120, 28, 'yellow', 5, 632)
    for x, y in POLES: brush(c, (x, PL + 4), (x, y), 17, 633, 0, 'ink', .95); shape(c, [(x - 40, PL + 10), (x + 40, PL + 10), (x + 24, PL - 8), (x - 24, PL - 8)], 'ink', 0, 634)

# ------------------------------------------------------------ the dinosaur: every bone is one rigid piece with its own fall
SP = [(1480, -235), (1580, -290), (1680, -390), (1780, -510), (1880, -585), (1980, -605), (2070, -650), (2130, -740), (2165, -838)]
def spine(u):
    ts = [k / 8 for k in range(9)]; return spline(u, list(zip(ts, [p[0] for p in SP]))), GY + spline(u, list(zip(ts, [p[1] for p in SP])))
POLES = [(1800, GY - 510), (2068, GY - 625)]
SK0 = (2285, GY - 800); G = 3300
def seg(p, q): return (p[0] + q[0]) / 2, GY + (p[1] + q[1]) / 2, math.atan2(q[1] - p[1], q[0] - p[0]), math.hypot(q[0] - p[0], q[1] - p[1])
def build():
    B = []; r = random.Random(12)
    for far in (1, 0):
        d = -95 if far else 0; col = 'skin' if far else 'paper'
        for p, q, w in (((1800 + d, -505), (1900 + d, -330), 40), ((1900 + d, -330), (1810 + d, -190), 32), ((1810 + d, -190), (1850 + d, -92), 26), ((1838 + d, -84), (1940 + d, -84), 24)): x, y, a, L = seg(p, q); B.append(dict(k='bone', x=x, y=y, a=a, L=L, w=w, col=col, far=far))
    for i in range(8):
        u = .5 + .031 * i; x, y = spine(u); B.append(dict(k='rib', x=x, y=y + 12, a=0, L=[120, 170, 205, 225, 230, 215, 185, 140][i], col='paper', far=0))
    for p, q, w in (((2045, -560), (2105, -486), 22), ((2105, -486), (2160, -520), 17), ((2160, -520), (2184, -494), 12)): x, y, a, L = seg(p, q); B.append(dict(k='bone', x=x, y=y, a=a, L=L, w=w, col='paper', far=0))
    x, y, a, L = seg((1745, -470), (1850, -530)); B.append(dict(k='pelvis', x=x, y=y, a=a, L=L, w=50, col='paper', far=0))
    for i in range(27):
        u = i / 26; x, y = spine(u); X, Y = spine(min(1, u + .01)); X0, Y0 = spine(max(0, u - .01)); s = lin(u, [(0, 12), (.4, 30), (.65, 31), (1, 23)]); B.append(dict(k='vert', x=x, y=y, a=math.atan2(Y - Y0, X - X0), s=s, col='paper', far=0, i=i))
    for j, b in enumerate(B):
        b['sd'] = 640 + j * 3; b['t0'] = WAVE + WD * clamp((b['x'] - 1480) / 700) + r.uniform(-.04, .06) + (.1 if b['k'] == 'bone' else 0); b['tx'] = b['x'] + r.uniform(-90, 90); b['ty'] = PL - 12 - r.uniform(0, 75) * (1 if 1650 < b['tx'] < 2150 else .4); b['ta'] = b['a'] + r.choice((-1, 1)) * r.uniform(1.2, 4.4)
        if b['k'] in ('bone', 'pelvis'): b['ta'] = r.uniform(-.35, .35) + math.pi * r.choice((0, 1, -1))
        if b['k'] == 'rib': b['ta'] = r.uniform(1.2, 1.9) * r.choice((1, -1)); b['tx'] += b['ta'] * 45; b['ty'] -= 6
        if b['k'] == 'vert' and b['i'] == 0: b['t0'] = 99                       # the tail tip: rolls to the guard on its own
        if b['k'] == 'vert' and b['i'] == 20: b['last'] = 1; b['x'], b['y'] = POLES[1][0], POLES[1][1] - 6; b['t0'] = LAST; b['tx'] = 2030; b['ty'] = GY + 22; b['ta'] = 5
    return B
BONES = build()
def dogbone(c, L, w, col, sd):
    h = w * .32; e = L / 2; n = w * .62
    shape(c, [(-e + n, -h), (e - n, -h), (e - n * .4, -n), (e + n * .35, -n * .8), (e + n * .1, 0), (e + n * .35, n * .8), (e - n * .4, n), (e - n, h), (-e + n, h), (-e + n * .4, n), (-e - n * .35, n * .8), (-e - n * .1, 0), (-e - n * .35, -n * .8), (-e + n * .4, -n)], col, 7, sd)
def vert(c, s, col, sd): shape(c, [(-s * .62, -s * .5), (-s * .4, -s * .62), (-s * .5, -s * 1.5), (s * .05, -s * 1.7), (s * .28, -s * .62), (s * .62, -s * .5), (s * .5, s * .5), (-s * .5, s * .5)], col, max(5, s * .23), sd)
def fall(b, t):
    e = t - b['t0']
    if e <= 0:
        q = (t - WAVE) * 1.0; j = 5 * clamp(q * 2) * math.sin(t * 55 + b['x']) if q > 0 and 'last' not in b else 0; q2 = t - TINK; j += 2.2 * math.exp(-q2 * 3) * math.sin(q2 * 40) * (b['x'] < 1800) if q2 > 0 else 0
        return b['x'] + j, b['y'] + .4 * j, b['a']
    d = math.sqrt(2 * max(12, b['ty'] - b['y']) / G); u = e / d
    if u < 1: return lerp(b['x'], b['tx'], u), lerp(b['y'], b['ty'], u * u), lerp(b['a'], b['ta'], u)
    v = e - d; h = 46 * math.sin(math.pi * v / .26) if v < .26 else 14 * math.sin(math.pi * (v - .26) / .16) if v < .42 else 0
    return b['tx'], b['ty'] - h, b['ta'] + (.25 * math.sin(v * 24) * math.exp(-v * 9))
def dino(c, t):
    br = 0
    for b in BONES:
        if b['k'] == 'vert' and b['i'] == 0 or 'last' in b and t > LAST: continue
        x, y, a = fall(b, t); c.save(); c.translate(x, y); c.rotate(a); k = b['k']
        if k == 'bone': dogbone(c, b['L'] + 16, b['w'], b['col'], b['sd'])
        elif k == 'pelvis': shape(c, [(-70, -20), (-30, -46), (40, -40), (76, -8), (40, 16), (10, 44), (-20, 14), (-62, 18)], 'paper', 8, b['sd'])
        elif k == 'rib': L = b['L']; P = [(0, 0), (-30, L * .3), (-34, L * .62), (-8, L * .92), (22, L)]; line(c, P, 27, b['sd'], 'ink', .75); line(c, P, 13, b['sd'], 'paper', .8)
        else: vert(c, b['s'], b['col'], b['sd'])
        c.restore()
    if t < CLONK: skull(c, t)
    jaw(c, t)
def skull_xy(t):
    t0 = CLONK - .52; x, y = SK0; q = t - WAVE
    if t < t0: j = 5 * clamp(q * 2) * math.sin(t * 50) if q > 0 else 0; return x + j, y + 2.5 * math.sin(t * 1.3), .12 * clamp((t - 18.6) * 2)
    if t < CLONK: u = (t - t0) / .52; return x, lerp(y, HAT[1], u * u), lerp(.12, 0, u)
    return HAT[0], HAT[1], 0
def upper(c):
    tooth = []; n = 9
    for k in range(n): x = 176 - 25 * k; tooth += [(x, 0), (x - 12, 27 if k % 2 else 36)]
    shape(c, [(-128, -4), (-150, -86), (-92, -150), (-10, -160), (62, -128), (150, -114), (188, -64)] + tooth + [(-52, 0)], 'paper', 9, 760, [(-160, -40), (-60, -30), (190, -34), (190, 40), (-160, 40)])
    shape(c, blob(-46, -92, 32, 761, 9, 1, 1.1), 'ink', 4, 762); shape(c, [(20, -98), (74, -92), (58, -50), (26, -54)], 'ink', 4, 763); shape(c, blob(146, -80, 13, 764, 7), 'ink', 4, 765)
    brush(c, (-86, -132), (-12, -122), 13, 766, 0, 'ink', .5)
def skull(c, t): x, y, a = skull_xy(t); c.save(); c.translate(x, y); c.rotate(a); upper(c); c.restore()
def jaw(c, t):
    t0 = CLONK - .66; x, y = SK0; e = t - t0; a = .16 + .03 * math.sin(t * 1.3) + (.12 * clamp((t - WAVE) * 2) * abs(math.sin(t * 22)) if t > WAVE else 0); x -= 6; y += 12
    if e > 0:
        q = math.sqrt(2 * (PL - 16 - y) / G); u = min(1, e / q); x = lerp(x, 2400, u); v = e - q; y = lerp(y, PL + 40, u * u) - (40 * math.sin(math.pi * v / .25) if 0 < v < .25 else 0); a = lerp(a, -.12, u)
    c.save(); c.translate(x, y); c.rotate(a); P = [(-124, 6), (-60, 8)]
    for k in range(9): P += [(-44 + 24 * k, 12), (-32 + 24 * k, -14 if k % 2 else -20)]
    shape(c, P + [(182, 12), (178, 38), (60, 62), (-96, 56), (-134, 28)], 'paper', 9, 770); c.restore()
def small_bone(c, t):
    """the tail tip that starts it all"""
    x0, y0 = spine(0); g = GY + 58
    if t < TINK: x, y, a = x0, y0 + (6 if t > LEAN + .3 else 0), .2
    elif t < TINK + .42: u = (t - TINK) / .42; x, y, a = lerp(x0, 1530, u), lerp(y0, g, u * u), 3 * u
    else: v = clamp((t - TINK - .42) / (TOK - TINK - .42)); x = lerp(1530, GX - 62, 1 - (1 - v) ** 1.35); a = 3 + (x - 1530) / 21; y = g - (34 * abs(math.sin((t - TINK - .42) * 11)) * math.exp(-(t - TINK - .42) * 4) if v < 1 else 0)
    if t >= TINK: flat(c, blob(x + 8, g + 14, 34, 780, 8, 1.2, .3), 'ink', .35)
    c.save(); c.translate(x, y); c.rotate(a); vert(c, 27, 'paper', 781); c.restore()
def last_bone(c, t):
    if t > LAST: b = next(b for b in BONES if 'last' in b); x, y, a = fall(b, t); c.save(); c.translate(x, y); c.rotate(a); vert(c, b['s'], 'paper', b['sd']); c.restore()
def pigeon(c, t):
    """sits on the skull, flies off when it all goes, comes back to the same skull - now on Dad"""
    hx, hy, _ = skull_xy(t) if t < 24 else (dad_x(t), HAT[1], 0); f = -1 if t > 23.95 else 1; A = (SK0[0] - 40, SK0[1] - 158)
    fly = WAVE + .5 < t < 21.6
    if t <= WAVE + .5: x, y = A[0] + (hx - SK0[0]), A[1]
    elif t < 21.6: u = (t - WAVE - .5) / (21.6 - WAVE - .5); x = lerp(A[0], HAT[0] - 40, ease(u)) + 230 * math.sin(math.pi * 2 * u); y = lerp(A[1], HAT[1] - 158, ease((u - .6) / .4)) - 130 * math.sin(math.pi * min(1, u * 1.25)) + 14 * math.sin(t * 14)
    else: x, y = hx - 40 * f, hy - 158
    c.save(); c.translate(x, y); d = -1 if (fly and math.cos(math.pi * 2 * (t - WAVE - .5) / (21.6 - WAVE - .5)) < 0) else 1; c.scale(d * f * 1.05, 1.05); b = 3 * math.sin(t * 8) if not fly else 0
    shape(c, [(-58, -10), (-20, -32), (14, -34), (30, -16), (12, -2), (-20, -2)], 'navy', 6, 790); shape(c, [(10, -22), (14, -56 + b), (30, -64 + b), (44, -52 + b), (34, -16)], 'paper', 6, 791); shape(c, [(42, -56 + b), (58, -48 + b), (42, -46 + b)], 'orange', 4, 792); c.arc(33, -54 + b, 3.6, 0, 7); c.set_source_rgb(*C['ink']); c.fill()
    if fly: w = math.sin(t * 26); shape(c, [(-18, -26), (16, -28), (0, -28 - 62 * w), (-34, -24 - 50 * w)], 'navy', 6, 793)
    else: shape(c, [(-44, -14), (-8, -28), (8, -16), (-14, -6)], 'teal', 5, 794); brush(c, (0, -2), (0, 8), 5, 795, 0, 'orange', .9)
    c.restore()
def sign(c, t):
    x, y = SX, GY - 262; brush(c, (x, GY + 14), (x, y + 60), 15, 800, 0, 'ink', .95); shape(c, [(x - 46, GY + 22), (x + 46, GY + 22), (x + 20, GY + 2), (x - 20, GY + 2)], 'ink', 0, 801)
    u = ease((t - FLIP) / .45); k = math.cos(math.pi * u); c.save(); c.translate(x, y - 20); c.scale(max(.04, abs(k)) * (1 + .12 * math.sin(math.pi * clamp((t - FLIP - .45) / .25))), 1); new = u > .5
    box(c, -92, -112, 184, 196, 'yellow' if new else 'paper', 10, 802)
    if new:
        words(c, 'NO DADS', 0, 68, 44, 'ink'); c.save(); c.translate(0, -36); c.scale(.44, .44); head(c, DAD, 100, eyes='shock', mth='flat', w=9); c.restore()
        c.new_path(); c.arc(0, -36, 64, 0, 7); c.set_source_rgb(*C['orange']); c.set_line_width(11); c.stroke(); brush(c, (-45, -81), (45, 9), 12, 803, 0, 'orange', .9)
    else: words(c, 'DO NOT', 0, -48, 48, 'ink'); words(c, 'TOUCH', 0, 6, 56, 'orange'); words(c, 'ANYTHING', 0, 50, 34, 'ink')
    c.restore()

# ------------------------------------------------------------ cast
UPH = ((-.42, -.62), (.42, -.62))
def son_x(t): return lin(t, [(2.7, 470), (3.9, 858), (10.55, 858), (11.6, 1235), (18.0, 1235), (20.1, 2060), (24.0, 2060), (25.0, 1905)])
def son(c, t):
    s = KS; x = son_x(t); y = GY + 34; v = (son_x(t + .04) - son_x(t - .04)) / .08; side = abs(v) > 60; flip = v < -60; st = 30 if side else 0; step = t * (15 if abs(v) < 390 else 17); lean = tilt = br = 0; hands = UPH; ey, mt, lk = 'open', 'flat', (.7, -.1); dy = 0; tilt = .025 * math.sin(t * 2.2)
    if t < .3: hands = (( -.12, .8), reach(SON, x, y, s, V1 - 88, GY - 175, False, False)); ey, mt, lk, br = 'open', 'smirk', (.9, -.3), .4
    elif t < 1.25: e = t - .3; dy = -46 * math.sin(math.pi * clamp(e / .34)); ey, mt, lk, br = 'shock', 'teeth', (.9, -.1), .5; hands = ((-.4, -.1), (.35, .1))
    elif t < 1.75: ey, mt, lk = 'shock', 'flat', (.9, -.1); hands = ((-.4, .1), (.4, .1))
    elif t < 2.7: ey, mt, lk = 'open', 'smirk', (.9, -.2)
    elif t < 4.0: mt = 'smirk'
    elif t < 4.95: u = clamp((t - 4.0) / .9); ey, mt, lk, br = 'closed' if t > 4.45 else 'squint', speak(t, 'o', [(4.05, 4.35), (4.5, 4.9)]), (.3, -.5), .7; tilt = -.2 * u; dy = -6 * u
    elif t < 5.5: ey, mt, lk = 'shock', 'flat', (.8, 0); dy = 14 * math.exp(-(t - 4.95) * 7); tilt = .1 * math.exp(-(t - 4.95) * 5) * math.sin(t * 40)
    elif t < TIP - .3: ey, mt, lk = 'open', 'smirk', (.8, -.1)
    elif t < 7.7: ey, mt, lk, br = 'shock', 'o', (.95, 0), .5
    elif t < 9.25: ey, mt, lk, br = 'squint', speak(t, 'smirk', [(8.0, 8.95)]), (.95, -.1), .1; tilt = -.05
    elif t < 10.55: ey, mt, lk = 'open' if t > BACK + .1 else 'squint', 'flat', (.95, -.2); br = .3
    elif t < 11.6: mt = 'smirk'
    elif t < 13.0: ey, mt, lk, br = 'shock', speak(t, 'o', [(11.75, 12.6)]), (.6, -.9), .6; tilt = -.1
    elif t < TINK: ey, mt, lk = 'open', 'smirk', (.9, -.2)
    elif t < 18.0: ey, mt, lk, br = 'shock', 'o' if t > WAVE else 'flat', (.95, .1 if t < WAVE else -.4), .5
    elif t < 20.1: ey, mt = 'open', 'flat'
    elif t < 22.3: ey, mt, lk, br = 'open', speak(t, 'flat', [(20.5, 21.95)]), ((.95, -.1) if t < 21.2 else (.95, -.2)), .5; tilt = .04 * math.sin(t * 5)
    elif t < 23.6: ey, mt, lk = ('open', 'smirk', (1, -.1)) if t > FLIP + .4 else ('open', 'flat', (1, -.1))
    elif t < 24.0: ey, mt, lk, br = 'squint', speak(t, 'flat', [(23.65, 24.0)]), (.95, -.3), -.4
    elif t < 25.0: ey, mt = 'squint', speak(t, 'flat', [(24.0, 25.2)])
    elif t < LAST + .15: ey, mt, lk = 'open', 'flat', (.9, -.1)
    else: ey, mt, lk, br = 'angry', speak(t, 'shout', [(LAST + .2, T)]), (.95, -.2), -.4; dy = -18 * math.sin(math.pi * clamp((t - LAST - .15) / .2))
    if t > 23.5: hands = ((-.12, .8), (.42, -.3 + .06 * math.sin(t * 12)) if t < 24 or t > LAST + .1 else (.12, .8)); 
    if 23.5 < t < 24.0: hands = ((-.12, .8), (.5, -.25 + .1 * math.sin(t * 14)))
    if side and t < 23: hands = ((-.15, -.6), (.3, -.62))
    c.save(); flipx(c, x, flip); put(c, SON, x, y + dy, s, shadow=dy > -30, side=side, step=step, stride=st, lean=.05 if side else 0, tilt=tilt, hands=hands, hd=dict(eyes=ey, mth=mt) if side else dict(eyes=blink(t, ey, 44), mth=mt, look=lk, brow=br)); c.restore()
def dad_x(t): return lin(t, [(2.6, 900), (3.3, 1040), (5.3, 1040), (BUMP - .1, 1082), (TIP, 1082), (GOT, 1322), (9.3, 1322), (BACK, 1312), (10.5, 1312), (11.2, 1392), (WAVE + .1, 1392), (WAVE + .3, 1440), (CLONK - .35, DX), (23.9, DX), (24.9, 2200)])
HAT = (DX, GY + 24 - DS * (135 + 265 + .78 * 116) - 54)
def dad(c, t):
    s = DS; x = dad_x(t); y = GY + 24; side = flip = False; st = step = lean = cr = br = 0; tilt = .02 * math.sin(t * 2); hands = ((-.12, .82), (.12, .82)); ey, mt, lk = 'open', 'flat', (-.8, .2); e = 0
    if t < 1.2: ey, mt, lk, br = 'angry', speak(t, 'shout', [(0, 1.05)]), (-.95, .2), -.5; hands = ((-.75, .05 + .05 * math.sin(t * 22)), (.35, -.4)); lean = -.08; y -= 10 * abs(math.sin(t * 15)) * (t < .6)
    elif t < 2.6: ey, mt, lk, br = 'squint', speak(t, 'frown', [(1.45, 2.35)]), (-.95, .2), -.3; hands = ((-.12, .82), (.2 + .12 * math.sin(t * 9), -.42)) if t < 2.4 else ((-.12, .82), (.12, .82))
    elif t < 3.3: side = True; st = 30; step = t * 14; ey, mt = 'open', 'smirk'; lean = .05
    elif t < 4.4: ey, mt, lk = 'open', 'smirk', (-.9, .3)
    elif t < 4.85: ey, mt, lk, br = 'shock', 'teeth', (-.9, .3), .5; hands = ((-.4, .0), (.4, .0))
    elif t < 5.3: ey, mt, lk = 'shock', 'teeth', (-.9, .3); hx, hy = head_at(SON, 858, GY + 34, KS); hands = (reach(DAD, x, y, s, hx + 24, hy + 12, False, False, -1), (.4, .2)); lean = -.07
    elif t < BUMP: ey, mt, lk = 'closed', 'smirk', (0, 0); hands = ((-.12, .82), (.05, -.2)); tilt = -.05
    elif t < TIP: ey, mt, lk, br = 'shock', 'flat' if t < 6.1 else 'teeth', (.95, -.2), .5; hands = ((-.12, .7), (.3, .2)) if t < 6.1 else ((-.4, -.1), (.55, -.1)); lean = .04
    elif t < GOT: side = True; st = 40; step = 1.2 + 4 * (t - TIP); lean = .42; ey, mt = 'shock', 'shout'; hands = ((.5, .05), (.7, .1)); y -= 40 * math.sin(math.pi * clamp((t - TIP) / (GOT - TIP)))
    elif t < 9.3:
        cr = .42 * clamp((t - GOT) / .1) - .3 * ease((t - 8.7) / .4); vx, vy, _ = vase_state(t); ey, mt, lk, br = ('shock', speak(t, 'teeth', [(6.92, 7.7)]), (0, .3), .5) if t < 7.7 else ('open', 'smirk', (0, .4), .2) if t < 8.25 else ('shock', 'flat', (-.95, .1), .4)
        hands = (reach(DAD, x, y, s, vx - 72, vy + 26, False, False, -1, cr), reach(DAD, x, y, s, vx + 74, vy - 4, False, False, 1, cr)); y += 10 * math.exp(-(t - GOT) * 8)
    elif t < BACK: vx, vy, _ = vase_state(t); ey, mt, lk = 'open', 'teeth', (-.7, -.2); hands = (reach(DAD, x, y, s, vx + 24, vy + 50, False, False, -1), reach(DAD, x, y, s, max(vx + 50, x - 40), vy + 20, False, False)); lean = -.06
    elif t < 10.5: ey, mt, lk = 'open', speak(t, 'smirk', [(9.8, 10.45)]), (-.95, .2) if t > 9.95 else (-.7, -.2); br = .4; hands = ((-.4, .1), (.4, .1))
    elif t < 11.2: side = True; st = 26; step = t * 13; mt = 'smirk'
    elif t < 12.7: ey, mt, lk = 'open', 'smirk', (.6, -.8)
    elif t < TINK:
        u = ease((t - 13.1) / (LEAN - 13.1)); ey, mt, lk = ('open', speak(t, 'smirk', [(12.75, 13.6)]), (-.95, .2)) if t < 13.75 else ('happy', 'smirk', (0, 0)); lean = .13 * u; hands = ((-.12, .82), tuple(lerp(a, b, u) for a, b in zip((.3, -.05), reach(DAD, x - 8, y, s, 1476, GY - 262, False, False)))); br = .3
    elif t < WAVE: ey, mt, lk, br = 'shock', 'flat' if t < TOK + .4 else 'teeth', ((.9, .5) if t < TOK + .8 else (.7, -.8)), .5; lean = .13 * math.exp(-(t - TINK) * 6); hands = ((-.12, .82), (.4, .15))
    elif t < CLONK - .35: side = True; st = 40; step = (t - WAVE) * 21; lean = .16; ey, mt = 'shock', 'shout'; hands = ((.2, -.75 + .2 * math.sin(t * 17)), (.6, -.6 - .2 * math.sin(t * 17)))
    elif t < CLONK: ey, mt, lk, br = 'shock', 'o', (0, -.9), .6; hands = ((-.4, -.2), (.4, -.2))
    elif t < 23.9:
        e = t - CLONK; y += 26 * math.exp(-e * 9); cr = .14 * math.exp(-e * 6); hands = ((-.12, .82), (.12, .82))
        if e < .9: ey, mt, lk = 'closed' if e < .35 else 'shock', 'flat', (0, .0)
        elif t < 22.0: ey, mt, lk = 'open', 'flat', (-.9, .2) if t > 20.5 else (.7, 0)
        elif t < 23.55: ey, mt, lk, br = 'open', 'frown', (.95, 0), .5
        else: ey, mt, lk, br = 'open', 'flat', (-.95, .3), .5; hands = UPH if t > 23.7 else hands
    elif t < 24.9: side = flip = True; st = 26; step = t * 12; ey, mt = 'open', 'flat'; hands = ((-.5, -.5), (.6, -.38))
    else:
        ey, mt, lk = ('open', 'flat', (-.6, .1)) if t < LAST else ('shock', 'teeth', (-.95, .2)); br = .4 * (t >= LAST); hands = ((-.25, -.62), (.42, -.62))
        px = POLES[1][0]; u = math.sin(math.pi * clamp((t - 25.1) / .55)); 
        if t < 25.65: hands = (tuple(lerp(a, b, u) for a, b in zip((-.25, -.62), reach(DAD, x, y, s, px + 14, GY - 285, False, False, -1))), (.42, -.62))
    hat = (lambda q, tor: hatp(q, side)) if t >= CLONK else None
    c.save(); flipx(c, x, flip); put(c, DAD, x, y, s, side=side, step=step, stride=st, lean=lean, tilt=tilt, hands=hands, cr=cr, hd=dict(eyes=ey, mth=mt) if side else dict(eyes=blink(t, ey, 3), mth=mt, look=lk, brow=br), prop=hat); c.restore()
def hatp(c, side):
    R = DAD['R']; c.save(); c.translate(10, -.78 * R - 54 / DS); c.scale(1 / DS, 1 / DS); upper(c); c.restore()
def guard(c, t):
    s = US; x = GX; y = GY + 22; ey, mt, lk, br = 'squint', 'flat', (-.9, 0), 0; hands = ((-.1, .8), (.1, .8)); tilt = .012 * math.sin(t * 1.7); lean = 0
    if t < TOK: ey = 'closed' if 14.6 < t < 15.3 else 'squint'; lk = (-.6, .3)
    elif t < 16.35: ey, lk = 'open', (-.5, .9); tilt = -.07
    elif t < WAVE: ey, mt, lk, br = 'squint', 'flat', (-.95, -.2), .0
    elif t < CLONK + .6: ey, mt, lk = 'open', 'flat', (-.95, -.5 if t < CLONK - .4 else .1)
    elif t < FLIP - .45: ey, mt, lk = ('closed' if 20.9 < t < 21.5 else 'squint'), 'frown', (-.9, .1)
    elif t < FLIP + .75: ey, mt, lk = 'squint', 'flat', (.9, .1); u = math.sin(math.pi * clamp((t - FLIP + .45) / 1.2)); hands = ((-.1, .8), tuple(lerp(a, b, ease(u * 1.6)) for a, b in zip((.1, .8), reach(GUARD, x, y, s, SX - 80, GY - 280, False, False))))
    elif t < 24.2: ey, mt, lk = 'squint', speak(t, 'flat', [(23.0, 23.5)]), (-.9, 0); br = -.2
    put(c, GUARD, x, y, s, tilt=tilt, lean=lean, hands=hands, hd=dict(eyes=blink(t, ey, 19), mth=mt, look=lk, brow=br))

# ------------------------------------------------------------ camera + frame
def lights(c, t, cx, z, A, D):
    """shade away from the action, glow at the lamps and the volcano"""
    P_.spot(c, cx, GY - 330, 330 / z, 1250 / z, .38)
    if A:
        for x in (420, 965): P_.glow(c, x + 6 * math.sin(t * 1.1 + x), CEIL + 224, 330, 'yellow', .42)
    if D: P_.glow(c, 2565, BK - 660, 260, 'orange', .3 + .08 * math.sin(t * 3.1) + .04 * math.sin(t * 7.3))
def beams(c, t, A, D):
    """window light and dust in the air, in front of everybody"""
    if A:
        for x in (330, 860): P_.shaft(c, x, GY - 700, 210, x - 330, GY + 120, 330, .17)
        P_.motes(c, t, -100, GY - 720, WX + 60, 760, 46, 70)
    if D:
        for x, a in ((1560, .13), (2080, .15), (2560, .11)): P_.shaft(c, x, CEIL + 40, 190, x - 420, GY + 140, 400, a)
        P_.motes(c, t, WX, CEIL + 60, 1500, 1200, 60, 170)
def dust(c, t):
    for k in range(9):                                                         # Dad's heels
        t0 = WAVE + .32 + .23 * k
        if t0 < CLONK - .4: P_.cloud(c, t, t0, dad_x(t0) - 30, GY + 26, 3, .42, 17, 46, 300 + k)
    P_.cloud(c, t, GOT, 1322, GY + 24, 6, .5, 26, 130, 330); P_.cloud(c, t, CLONK, DX, GY + 26, 7, .55, 30, 170, 340); P_.cloud(c, t, .02, 900, GY + 26, 4, .4, 18, 80, 350)
    for k in range(11):
        x = 1560 + 76 * k; t0 = WAVE + WD * clamp((x - 1480) / 700) + .52; P_.cloud(c, t, t0, x, PL + 14, 5, .85, 34, 105, 40 + 9 * k)
def achoo(c, t):
    e = t - 4.95
    if 0 < e < .4:
        P_.burst(c, t, 4.95, 850, GY - 190, 105, 7, .34, 'yellow', math.pi * .72, math.pi * 1.62)
def fg(c, cx, z):
    """dark silhouettes near the lens: rope posts, a potted fern"""
    for x, k in ((-40, 0), (330, 0), (1760, 0), (2110, 0), (2700, 1)):
        px = 540 + (x - cx) * 1.45 * z
        if -700 < px < 1500:
            if k == 0:
                shape(c, [(px - 15, 1930), (px - 15, 1690), (px + 15, 1690), (px + 15, 1930)], 'ink', 0, 830); c.arc(px, 1676, 28, 0, 7); c.set_source_rgb(*C['ink']); c.fill()
                if x in (-40, 1760): q = 540 + (x + (370 if x < 0 else 350) - cx) * 1.45 * z; line(c, [(lerp(px, q, u / 8), 1716 + 90 * math.sin(math.pi * u / 8)) for u in range(9)], 26, 831, 'ink', .95)
            else:
                for j in range(8): a = -2.8 + j * .36; c.save(); c.translate(px, 1940); c.rotate(a); shape(c, [(20, -14), (150, -34), (270, 6), (150, 30), (20, 14)], 'ink', 0, 832 + j); c.restore()
CAMX = [(0, 670), (2.5, 690), (4.0, 1000), (5.9, 1030), (7.0, 1150), (10.3, 1130), (12.0, 1815), (12.7, 1800), (13.5, 1510), (14.25, 1535), (TOK, 2490), (16.4, 2505), (17.4, 1700), (CLONK - .3, 2210), (20.3, 2240), (22.1, 2425), (23.6, 2425), (25.1, 2130), (T, 2110)]
CAMZ = [(0, 1.18), (2.5, 1.12), (4.6, 1.2), (6.0, 1.14), (8.5, 1.2), (10.3, 1.12), (12.0, .8), (12.7, .81), (13.6, 1.12), (15.6, 1.14), (16.4, 1.2), (17.4, .9), (19.4, .95), (20.6, 1.08), (22.4, 1.1), (23.6, 1.12), (25.1, 1.12), (T, 1.16)]
SUBS = [(0, 1.15, '"DON\'T TOUCH!!"', 144), (1.4, 2.5, '"...ANYTHING."', 96), (4.02, 4.42, '"Ah..."', 78), (4.45, 4.93, '"AHH..."', 108), (4.95, 5.28, '*mmpf.*', 74), (5.35, BUMP, '"Phew."', 78), (BUMP, 6.45, '*bonk*', 92), (TIP + .02, GOT, '"NO NO NO!!"', 128), (GOT, 7.8, '"GOT IT!!"', 126), (8.0, 9.15, '"You TOUCHED it."', 92), (9.78, 10.6, '"...doesn\'t COUNT."', 88),
        (11.75, 12.65, '"WOAH..."', 104), (12.75, 13.75, '"See? EASY."', 98), (TINK, 14.75, '*tink.*', 64), (WAVE - .35, WAVE + .2, '*clack... clack...*', 84), (WAVE + .22, CLONK - .5, '"NO NO NO NO!!"', 138), (CLONK, 20.3, '*CLONK!*', 142), (20.5, 22.1, '"I didn\'t touch ANYTHING."', 92), (FLIP, FLIP + .5, '*flip*', 70), (22.98, 23.58, '"...NO DADS."', 88),
        (23.65, 24.15, '"DON\'T."', 96), (24.17, 24.65, '"TOUCH."', 104), (24.67, 25.35, '"ANYTHING."', 112), (LAST, LAST + .18, '*tink.*', 64), (LAST + .2, T, '"DAD!!"', 146)]
HITS = [(0, .5), (BUMP, .35), (GOT, .8), (BACK, .25), (17.9, .5), (18.45, .6), (19.0, .7), (CLONK, 1.7), (FLIP + .43, .35)]
def fast(t):
    if TIP - .1 < t < GOT + .1 or WAVE + .2 < t < CLONK: return 1.0
    if 14.3 < t < 15.6 or 11.25 < t < 11.9 or 16.5 < t < 17.4 or FLIP < t < FLIP + .5: return .6
    return 0
def SM(fn, c, t): P_.act(sys.modules[__name__], fn, c, t)
def draw_subs(c, t):
    P_.subs(c, t, SUBS, 1490)
def render(f): return M.frame(lambda t, grain: render_t(t, grain, False), f / FPS, FPS, fast, draw_subs)
def render_t(t, grain=True, subs=True):
    ink.BOIL[0] = int(t * 2); s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
    cx, z = spline(t, CAMX), spline(t, CAMZ); cy = 925 + 60 * (z - 1); hw = 540 / z + 60; vis = lambda a, b: b > cx - hw and a < cx + hw
    dx, dy, kz, ro = P_.camera(t, HITS); q = clamp((t - WAVE) / .5) * clamp((CLONK - t) / .3); dy += 5 * q * math.sin(t * 37); ro += .006 * q * math.sin(t * 9)
    c.save(); c.translate(540 + dx, 1000 + dy); c.rotate(ro); c.scale(z * kz * 1.012, z * kz * 1.012); c.translate(-cx, -cy - 40 / z)
    A, D = vis(-500, WX), vis(WX, 3400)
    if A: gallery(c, t)
    if D: dinohall(c, t)
    column(c, WX, 104, 840); floors(c, t)
    lights(c, t, cx, z, A, D)
    if A: bust(c, t); bigvase(c, t); pedestal(c, V2, 124, PT, 850)
    if D: plinth(c, t); dino(c, t)
    if D and t < CLONK: pigeon(c, t)
    held = TIP <= t < BACK
    if A and not held: thinvase(c, *vase_state(t))
    if D: SM(guard, c, t); sign(c, t)
    if t < TINK: small_bone(c, t)
    dust(c, t)
    if WAVE + .4 < t < CLONK - .4: P_.speed(c, t, dad_x(t) - 40, GY - 20, 300)
    if TIP < t < GOT: P_.speed(c, t, dad_x(t) - 40, GY - 60, 230, 1, 5, 130)
    if 4.7 < t < 5.5: SM(son, c, t)
    SM(dad, c, t)
    if D and CLONK - .52 < t < CLONK: skull(c, t)
    if held: thinvase(c, *vase_state(t)); 
    if D and t >= CLONK: pigeon(c, t)
    if not 4.7 < t < 5.5: SM(son, c, t)
    achoo(c, t)
    if t >= TINK: small_bone(c, t)
    last_bone(c, t); P_.burst(c, t, BUMP, 1140, GY - 330, 60, 6, .25); P_.burst(c, t, CLONK, DX, GY - 400, 190, 13, .34); rings(c, t, TOK, GX - 62, GY + 40, .4)
    beams(c, t, A, D); c.restore(); P_.lens(c, lambda q: fg(q, cx, z)); P_.vignette(c)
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
