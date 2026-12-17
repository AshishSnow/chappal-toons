"""INK one-shot: "SHE ONLY WENT IN FOR MILK" (ink_milk). ONE continuous take: snowy parking lot (left) -> grocery store -> the milk fridge (right) and back.
The camera follows the shopping cart and its growing tower, the honk, the paper rolls, the receipt, the snow. What falls stays fallen."""
import sys, subprocess
from ink import *
import ink
from ink_whisper import key, pick, spline, words
from ink_cocoa import put, blob
from ink_airport import lin, flipx, cat_head
NAME = 'ink_milk'; FPS = 24; T = 26.0; N = int(T * FPS)
WALL = 1180; GY = 1275; KS, MS, DS = .62, .66, .70
DOOR = -60; CRASH = 15.0; CAR = -900; TURN = 11.5
HOUR = lambda t: key(t, [(20.4, 0), (22.3, 1)])                      # the fast-forward hour in the snow
FALL = lambda t: t * 80 + 2600 * HOUR(t)
def speak(t, mt, spans, r=7):
    for a, b in spans:
        if a < t < b and int(t * r) % 2: return 'o'
    return mt
def blink(t, ey, o=0): return 'closed' if ey == 'open' and int(t * 24 + o) % 78 < 3 else ey

# ------------------------------------------------------------ movement of the cart
def cart_x(t):
    if t < TURN + .2: return key(t, [(-.8, -420), (1.1, -250), (2.9, 620), (4.1, 620), (4.95, 900), (5.45, 900), (7.5, 1330), (8.3, 1400), (9.3, 1890)])
    e = t - TURN - .2; v = 770; return max(-330, 1890 - (v * e * e / 1.6 if e < .8 else v * (e - .4)))
def cart_dir(t): return key(t, [(TURN - .05, 1), (TURN + .25, -1)])
def speed(t): return (cart_x(t + .04) - cart_x(t - .04)) / .08
def sway(t):
    h = key(t, [(4.5, .2), (8, 1)]); run = clamp((t - 11.8) * 2) * (t < CRASH); return h * (.016 * math.sin(t * 5) + speed(t) / 770 * -.035 * 1) + run * .04 * math.sin(t * 13)

# ------------------------------------------------------------ set
def outside(c, t):
    P = [(-2200, -700), (DOOR, -700), (DOOR, WALL), (-2200, WALL)]; c.save(); path(c, P); c.clip(); flat(c, P, 'navy')
    h = HOUR(t); mx = lerp(-330, -1010, h) if t > 13 else -700; my = 560 - 130 * math.sin(math.pi * h); c.arc(mx, my, 62, 0, 7); c.set_source_rgb(*C['paper']); c.fill(); c.arc(mx + 24, my - 12, 54, 0, 7); c.set_source_rgb(*C['navy']); c.fill()
    for i in range(30): r = random.Random(i); c.arc(r.uniform(-1500, -80), r.uniform(150, 720), r.uniform(2, 4), 0, 7); c.set_source_rgba(*C['paper'], .8); c.fill()
    for x, w_, q in ((-1500, 420, 250), (-1180, 460, 330), (-800, 520, 240), (-420, 480, 300)): flat(c, [(x, WALL), (x + w_ * .5, WALL - q), (x + w_, WALL)], 'teal', .55); flat(c, [(x + w_ * .36, WALL - q * .72), (x + w_ * .5, WALL - q), (x + w_ * .64, WALL - q * .72), (x + w_ * .5, WALL - q * .64)], 'paper', .9)
    c.restore()
    for x, s in ((-1290, 1.1), (-1120, .8), (-600, .9), (-470, .65)):
        brush(c, (x, WALL + 4), (x, WALL - 70 * s), 20, int(x), 0, 'ink', .9)
        for j in range(3): y = WALL - 50 * s - 85 * j * s; w_ = (100 - 24 * j) * s; shape(c, [(x - w_, y), (x, y - 140 * s), (x + w_, y)], 'teal', 8, int(x) + j); flat(c, [(x - w_ * .42, y - 80 * s), (x, y - 140 * s), (x + w_ * .42, y - 80 * s), (x + w_ * .1, y - 92 * s)], 'paper')
def street_lamp(c, x):
    flat(c, [(x - 30, 560), (x + 30, 560), (x + 260, 1290), (x - 260, 1290)], 'yellow', .13); brush(c, (x, WALL + 30), (x, 540), 15, 5, 0, 'ink', .9); shape(c, [(x - 34, 560), (x - 26, 500), (x + 26, 500), (x + 34, 560)], 'yellow', 9, 6); shape(c, [(x - 44, 502), (x, 462), (x + 44, 502)], 'orange', 9, 7)
def open_(t): return max(key(t, [(1.25, 0), (1.55, 1), (2.7, 1), (3.1, 0)]), key(t, [(13.9, 0), (14.2, 1), (15.4, 1), (15.8, 0)]), key(t, [(19.95, 0), (20.2, 1), (21.0, 1), (21.3, 0)]), key(t, [(22.3, 0), (22.55, 1), (24.2, 1), (24.6, 0)]))
def doorway(c, t):
    o = open_(t); x = DOOR; flat(c, [(x - 300 * o - 60, 1500), (x - 8, 1200), (x - 8, 700), (x - 40, 700)], 'yellow', .30 * o)
    shape(c, [(x - 34, -400), (x + 30, -400), (x + 30, 660), (x - 34, 660)], 'brick', 11, 11); b = lerp(WALL + 30, 690, o)
    flat(c, [(x - 20, 660), (x + 16, 660), (x + 16, b), (x - 20, b + 24)], 'teal', .55); line(c, [(x - 20, 660), (x - 20, b + 24), (x + 16, b), (x + 16, 660)], 8, 12, 'ink', .9)
    shape(c, [(x - 44, 640), (x + 40, 640), (x + 40, 690), (x - 44, 690)], 'orange', 9, 13)
    for k in range(5): shape(c, [(x - 40 - 46 * k, 560 + 15 * k), (x - 86 - 46 * k, 575 + 15 * k), (x - 90 - 46 * k, 640 + 15 * k), (x - 62 - 46 * k, 656 + 15 * k), (x - 40 - 46 * k, 632 + 15 * k)], ('paper', 'orange')[k % 2], 7, 14 + k)
    box(c, x - 350, 400, 320, 92, 'yellow', 11, 20); words(c, 'GROCERIES', x - 190, 466, 60, 'ink'); flat(c, [(x - 356, 402), (x - 340, 384), (x - 200, 378), (x - 40, 384), (x - 26, 402)], 'paper')
def goods(c, x, w_, top, seed, kind):
    """a full shelf, pushed back with a wash of the wall colour"""
    box(c, x, top, w_, WALL - top, 'ink', 11, seed); r = random.Random(seed); n = 4; rh = (WALL - top) / n
    for j in range(n):
        y1 = top + (j + 1) * rh - 15; bx = x + 18
        while bx < x + w_ - 50:
            col = r.choice(('teal', 'brick', 'paper', 'orange', 'yellow', 'teal')); k = r.choice(kind); bw = {'box': r.uniform(44, 70), 'can': 40, 'bot': 34, 'ball': 48}[k]; bh = rh * r.uniform(.5, .74)
            if bx + bw > x + w_ - 12: break
            if k == 'box': shape(c, [(bx, y1 - bh), (bx + bw, y1 - bh), (bx + bw, y1), (bx, y1)], col, 5, int(bx) + j * 911); flat(c, [(bx + 7, y1 - bh * .7), (bx + bw - 7, y1 - bh * .7), (bx + bw - 7, y1 - bh * .42), (bx + 7, y1 - bh * .42)], 'paper' if col != 'paper' else 'orange')
            elif k == 'can': shape(c, [(bx, y1 - 56), (bx + bw, y1 - 56), (bx + bw, y1), (bx, y1)], col, 5, int(bx) + j * 911); flat(c, [(bx + 3, y1 - 40), (bx + bw - 3, y1 - 40), (bx + bw - 3, y1 - 18), (bx + 3, y1 - 18)], 'paper')
            elif k == 'bot': shape(c, [(bx, y1), (bx, y1 - 56), (bx + 11, y1 - 74), (bx + 11, y1 - 92), (bx + 23, y1 - 92), (bx + 23, y1 - 74), (bx + bw, y1 - 56), (bx + bw, y1)], col, 5, int(bx) + j * 911)
            else: shape(c, blob(bx + 24, y1 - 24, 24, int(bx), 8), r.choice(('orange', 'yellow', 'brick')), 5, int(bx) + j * 911)
            bx += bw + 6
        flat(c, [(x + 5, y1), (x + w_ - 5, y1), (x + w_ - 5, y1 + 13), (x + 5, y1 + 13)], 'teal')
    flat(c, [(x, top), (x + w_, top), (x + w_, WALL), (x, WALL)], 'paper', .30)
def inside(c, t, vis):
    P = [(DOOR, -700), (3400, -700), (3400, WALL), (DOOR, WALL)]; flat(c, P, 'paper'); flat(c, P, 'yellow', .30); flat(c, [(DOOR, 470), (3400, 470), (3400, 520), (DOOR, 520)], 'teal'); flat(c, [(DOOR, 520), (3400, 520), (3400, 530), (DOOR, 530)], 'ink')
    for x, w_, top, sd, k in ((560, 300, 640, 31, ('box', 'bot')), (1010, 310, 640, 32, ('can', 'box')), (1500, 300, 640, 34, ('box', 'can', 'bot')), (2560, 300, 640, 35, ('box', 'can'))):
        if vis(x, x + w_): goods(c, x, w_, top, sd, k)
def sign(c, x, y, s, t, col='orange', arrow=True, w_=250):
    c.save(); c.translate(x, 0); c.rotate(.012 * math.sin(t * 1.4 + x)); [brush(c, (e * w_ * .36, -100), (e * w_ * .36, y), 7, int(x) + e, 0, 'ink', .9) for e in (-1, 1)]; box(c, -w_ / 2, y, w_, 96, col, 11, int(x)); words(c, s, -26 if arrow else 0, y + 70, 66, 'paper' if col != 'yellow' else 'ink')
    if arrow: shape(c, [(w_ * .25, y + 36), (w_ * .32, y + 36), (w_ * .32, y + 20), (w_ * .44, y + 48), (w_ * .32, y + 76), (w_ * .32, y + 60), (w_ * .25, y + 60)], 'yellow', 6, int(x) + 9)
    c.restore()
def burst(c, x, y, r, t, s1, s2):
    k = 1 + .05 * math.sin(t * 6); P = [(x + r * k * (1.0 if j % 2 else .76) * math.cos(j * math.pi / 11 + .1 * math.sin(t)), y + r * k * (1.0 if j % 2 else .76) * math.sin(j * math.pi / 11 + .1 * math.sin(t))) for j in range(22)]; shape(c, P, 'orange', 10, int(x) + 1); words(c, s1, x, y + 8, r * .62, 'yellow'); words(c, s2, x, y + r * .42, r * .42, 'paper')
def lamp(c, x, t):
    flat(c, [(x - 90, 372), (x + 90, 372), (x + 300, 1300), (x - 300, 1300)], 'yellow', .10); brush(c, (x, -100), (x, 320), 7, int(x), 0, 'ink', .9); shape(c, [(x - 100, 350), (x - 60, 316), (x + 60, 316), (x + 100, 350), (x + 92, 372), (x - 92, 372)], 'teal', 9, int(x) + 4)
def carton(c, x, y, s=1, a=0, sd=0):
    c.save(); c.translate(x, y); c.rotate(a); c.scale(s, s); shape(c, [(-24, 0), (-24, -60), (24, -60), (24, 0)], 'paper', 6, 300 + sd); shape(c, [(-24, -60), (-13, -86), (13, -86), (24, -60)], 'teal', 6, 301 + sd); flat(c, [(-22, -24), (22, -34), (22, -3), (-22, -3)], 'teal'); words(c, 'MILK', 0, -38, 19, 'ink'); c.restore()
FR = 2090
def fridge(c, t):
    x = FR; w_ = 330; gl = key(t, [(8.2, .25), (9.4, 1), (11.0, 1), (12, .6)]); c.save(); c.rectangle(0, -700, 3600, 700 + WALL); c.clip(); flat(c, [(x - 60, 560), (x + w_ + 60, 560), (x + w_ + 190, 1500), (x - 330, 1500)], 'paper', .34 * gl)
    for k in range(12): a = k * math.pi / 6 + t * .25; flat(c, [(x + 165, 800), (x + 165 + 1000 * math.cos(a), 800 + 1000 * math.sin(a)), (x + 165 + 1000 * math.cos(a + .2), 800 + 1000 * math.sin(a + .2))], 'yellow', .28 * gl)
    c.restore()
    box(c, x - 20, 520, w_ + 40, WALL - 514, 'teal', 13, 320); box(c, x, 640, w_, 500, 'paper', 9, 321); words(c, 'MILK', x + w_ / 2, 618, 84, 'paper')
    for j in range(4):
        y = 750 + 122 * j; flat(c, [(x + 4, y), (x + w_ - 4, y), (x + w_ - 4, y + 10), (x + 4, y + 10)], 'ink')
        for k in range(5):
            if not (j == 2 and k == 0 and 10.05 < t < 11.75): carton(c, x + 37 + 64 * k, y - 2, .98, 0, j * 5 + k)
    o = key(t, [(9.65, 0), (9.95, 1), (11.9, 1), (12.4, 0)]); dx = lerp(x, x - 130, o)       # glass door swings open
    if o < .97: flat(c, [(dx + 4, 644), (x + w_ * (1 - .98 * o), 644), (x + w_ * (1 - .98 * o), 1136), (dx + 4, 1136)], 'teal', .16)
    if o > .03: shape(c, [(x, 640), (dx, 640 - 30 * o), (dx, 1140 + 60 * o), (x, 1140)], 'paper', 9, 322); flat(c, [(x - 8, 655), (dx + 12, 645 - 20 * o), (dx + 12, 1120 + 50 * o), (x - 8, 1126)], 'teal', .5)
def candles(c, t):
    box(c, 690, 1080, 150, WALL - 1066, 'brick', 10, 330); box(c, 676, 1058, 178, 28, 'paper', 8, 331)
    for k, x in enumerate((704, 748, 792, 830)):
        if k == 0 and t > 3.2: continue
        candle(c, x, 1058, t + k)
def candle(c, x, y, t, s=1): c.save(); c.translate(x, y); c.scale(s, s); shape(c, [(-15, 0), (-15, -44), (15, -44), (15, 0)], 'teal', 6, 332); brush(c, (0, -44), (0, -58), 5, 333); f = 3 * math.sin(t * 11); flat(c, [(-8, -58), (f, -84), (8, -58), (0, -50)], 'orange'); c.restore()

# ---- paper roll pyramid (new chain reaction)
PX = 1270; HIT = 12.72
ROLLS = [(PX + (k - (5 - j - 1) / 2) * 58, GY - 72 - 29 - 50 * j, j) for j in range(5) for k in range(5 - j)]
def roll_at(i, t):
    x, y, j = ROLLS[i]; r = random.Random(i + 3); th = HIT + .03 * (4 - j) + r.uniform(0, .1); e = t - th
    if e <= 0: return x, y, 0, False
    D = r.uniform(1.0, 2.1); X1 = x - r.uniform(140, 1050); u = clamp(e / D); g = r.choice((GY - 48, GY - 34, GY + 64, GY + 84)); fl = .5 + .1 * j; v = clamp(e / fl); yy = lerp(y, g - 24, v * v) - (90 + 34 * j) * 4 * v * (1 - v) * .6
    if e > fl: yy = g - 24 - 60 * abs(math.sin((e - fl) * 8)) * math.exp(-(e - fl) * 3.5)
    xx = x + (X1 - x) * (1 - (1 - u) ** 2); return xx, yy, (xx - x) / 29, True
def roll(c, x, y, a, sd): c.new_path(); c.arc(x, y, 31, 0, 7); c.set_source_rgb(*C['ink']); c.fill(); c.arc(x, y, 25, 0, 7); c.set_source_rgb(*C['paper']); c.fill(); c.arc(x, y, 15, a, a + 4.2); c.set_source_rgb(*C['ink']); c.set_line_width(3); c.stroke(); c.arc(x, y, 8, 0, 7); c.set_source_rgb(*C['orange']); c.fill()
def rolls(c, t, front):
    for i in range(len(ROLLS)):
        x, y, a, fl = roll_at(i, t); r = random.Random(i + 3)
        _, y1, _, _ = roll_at(i, 30)
        if (fl and y1 > GY + 20) != front: continue
        if fl and i % 3 == 0 and t - HIT > .75 + .1 * ROLLS[i][2]:                                  # it unrolls behind itself
            x0 = ROLLS[i][0] - 60; n = 10; q = [(lerp(x, x0, k / n), y1 + 24 + 5 * math.sin(k * 2.1 + i)) for k in range(n + 1)]; w_ = 15; flat(c, [(a_, b - w_ / 2) for a_, b in q] + [(a_, b + w_ / 2) for a_, b in q[::-1]], 'paper'); line(c, [(a_, b + w_ / 2) for a_, b in q], 4, 340 + i, 'ink', .9); line(c, [(a_, b - w_ / 2) for a_, b in q], 3, 360 + i, 'ink', .9)
        roll(c, x, y, a, i)

# ---- checkout: clerk, register, the receipt
KX = 300
def total(t): return min(1, max(0, (t - 13.75) / .6))
def checkout(c, t):
    ey = pick(t, [(0, 'closed'), (13.55, 'shock'), (14.3, 'squint'), (15.2, 'closed')]); mt = speak(t, pick(t, [(0, 'flat'), (13.55, 'o'), (14.25, 'flat')]), [(14.4, 15.0)])
    if t < 13.4 and ey == 'closed' and math.sin(t * 3) > 0: mt = 'o'
    body(c, CLERK, KX + 60, GY - 70, .66, w=9.5, tilt=.10 + .03 * math.sin(t * 2) if t < 13.5 or t > 15.2 else 0, hands=((-.2, .5), (.2, .5)), hd=dict(eyes=ey, mth=mt, look=(pick(t, [(0, 0), (13.5, .5), (14.05, -.5)]), 0), brow=-.4))
    if t > 13.66:                                             # one paper roll lands on his head and stays
        u = clamp((t - 13.66) / .34); roll(c, lerp(KX + 420, KX + 62, u), lerp(900, GY - 70 - 482, u) - 260 * u * (1 - u) * 2, t * 9 if u < 1 else 0, 3)
    box(c, KX - 130, 1080, 320, WALL - 1050, 'brick', 11, 380); box(c, KX - 150, 1054, 360, 32, 'ink', 9, 381); words(c, 'CHECKOUT', KX + 30, 1162, 60, 'paper')
    box(c, KX - 120, 960, 104, 92, 'teal', 9, 382); box(c, KX - 136, 896, 136, 60, 'ink', 8, 383); words(c, f'{3.99 + 1296 * total(t):.2f}' if t > 13.75 else '0.00', KX - 68, 940, 40, 'yellow')
    if 13.6 < t < 14.4 and int(t * 14) % 2: flat(c, [(KX + 40, 1054), (KX + 110, 1054), (KX + 240, 760), (KX - 60, 760)], 'orange', .45)
def receipt(c, t):
    if t < 13.95: return
    x0, y0 = KX - 66, 975; x1 = min(x0 - 30, cart_x(t) + 70); n = 22; s = clamp((t - CRASH) / .6); q = []
    for k in range(n + 1):
        u = k / n; air = 1040 + 46 * math.sin(u * 9 - t * 14) * u; gy = GY + 26 + 12 * math.sin(u * 23); q.append((lerp(x0, x1, u) + 0, lerp(y0, lerp(air, gy, s), min(1, u * 6)) if u < .9 or s > 0 else lerp(air, 1110, (u - .9) * 10)))
    w_ = 30; top = [(a, b - w_ / 2) for a, b in q]; bot = [(a, b + w_ / 2) for a, b in q]; flat(c, top + bot[::-1], 'paper'); line(c, top, 4, 390, 'ink', .9); line(c, bot, 5, 420, 'ink', .9)
    for k in range(1, n): (a, b) = q[k]; brush(c, (a - 8, b - 5), (a + 8, b - 5), 3.5, k); brush(c, (a - 5, b + 4), (a + 5, b + 4), 3.5, k + 40)

# ------------------------------------------------------------ the loot
def pillow(c, t): shape(c, [(-104, -4), (-96, -34), (-108, -62), (-40, -54), (40, -54), (108, -62), (96, -34), (104, -4), (40, -10), (-40, -10)], 'brick', 9, 401); [c.arc(x, -32, 6, 0, 7) or c.set_source_rgb(*C['yellow']) or c.fill() for x in (-50, 0, 50)]
def gift(c, t): shape(c, [(-78, 0), (-78, -84), (78, -84), (78, 0)], 'teal', 9, 402, [(20, -100), (100, -100), (100, 10), (10, 10)]); flat(c, [(-12, -80), (12, -80), (12, -4), (-12, -4)], 'yellow'); words(c, 'SOUP', -46, -30, 24, 'paper') if False else None
def ball(c, t): c.new_path(); c.arc(0, -30, 35, 0, 7); c.set_source_rgb(*C['ink']); c.fill(); c.arc(0, -30, 28, 0, 7); c.set_source_rgb(*C['paper']); c.fill(); [(c.move_to(0, -30), c.arc(0, -30, 28, a, a + 1.05), c.close_path(), c.set_source_rgb(*C['orange']), c.fill()) for a in (.3, 2.4, 4.5)]
def rug(c, t): shape(c, [(-135, -2), (-135, -50), (135, -50), (135, -2)], 'orange', 9, 405); [flat(c, [(x, -46), (x + 16, -46), (x + 16, -6), (x, -6)], 'paper') for x in (-86, -8, 66)]; c.arc(135, -26, 24, 0, 7); c.set_source_rgb(*C['ink']); c.fill(); c.arc(135, -26, 17, 0, 7); c.set_source_rgb(*C['paper']); c.fill(); c.arc(135, -26, 8, 0, 5); c.set_source_rgb(*C['ink']); c.set_line_width(4); c.stroke()
def duck(c, t):
    shape(c, [(-120, -40), (-138, -104), (-84, -88), (-20, -96), (66, -96), (104, -60), (88, -14), (40, 0), (-70, 0)], 'yellow', 10, 406, [(-140, -30), (120, -30), (120, 20), (-140, 20)]); shape(c, blob(86, -138, 54, 4, 10), 'yellow', 10, 407); shape(c, [(130, -150), (178, -136), (176, -120), (130, -112)], 'orange', 8, 408)
    c.arc(98, -152, 11, 0, 7); c.set_source_rgb(*C['ink']); c.fill(); c.arc(101, -156, 4, 0, 7); c.set_source_rgb(*C['paper']); c.fill(); line(c, [(-70, -56), (-20, -34), (30, -60)], 8, 409)
def cand(c, t): candle(c, 0, 0, t, 1)
#      draw  start  slot in the cart      source (world)  spot on the car roof    kid stands at
LOOT = [(cand, 3.2, (80, -206), (704, 1058), (118, 0), 0), (pillow, 4.6, (0, -196), (960, 900), (0, 0), -240), (ball, 5.5, (116, -252), (1100, 1000), (116, -54), 0), (gift, 5.75, (4, -250), (1160, 860), (0, -54), -325), (rug, 6.7, (0, -332), (1420, 900), (0, -136), -375), (duck, 7.75, (0, -380), (1620, 1120), (0, -184), -470)]
ROOF = (CAR + 10, 968)
def loot_at(i, t):
    """(x, y, angle, in_cart)"""
    fn, t0, (sx, sy), (wx, wy), (rx, ry), _ = LOOT[i]; e = t - t0
    if e < 0: return (wx, wy, 0, False) if i in (5,) else None
    if t < CRASH:
        a = sway(t); bx, by = sx * math.cos(a) - (sy + 120) * math.sin(a), -120 + sx * math.sin(a) + (sy + 120) * math.cos(a); X, Y = cart_x(t) + bx, GY + 10 + by; D = .5 if i != 5 else .6; u = clamp(e / D)
        if u >= 1: j = 12 * math.exp(-(e - D) * 7) * abs(math.sin((e - D) * 18)); sp = clamp(abs(speed(t)) / 700) * 7 * abs(math.sin(t * 17 + i)); return X, Y - j - sp, a, True
        return lerp(wx, X, u), lerp(wy, Y, u) - 210 * 4 * u * (1 - u), (1 - u) * -.8 * math.sin(u * 3.1), False
    x0, y0, a0, _ = loot_at(i, CRASH - .01); u = clamp((t - CRASH - .03 * i) / (.75 + .05 * i)); b = t - CRASH - .75 - .08 * i; j = 16 * math.exp(-b * 8) * abs(math.sin(b * 18)) if u >= 1 else 0
    return lerp(x0, ROOF[0] + rx, u), lerp(y0, ROOF[1] + ry, u) - 190 * 4 * u * (1 - u) - j, a0 + (6.283 - a0 if i != 5 else -a0) * u, False
def loot(c, t, which):
    for i in which:
        q = loot_at(i, t)
        if q: c.save(); c.translate(q[0], q[1]); c.rotate(q[2]); LOOT[i][0](c, t); c.restore()
def cart(c, t, back, x=None, y=GY + 10, f=None, tip=0):
    x = cart_x(t) if x is None else x; f = cart_dir(t) if f is None else f; f = f if abs(f) > .12 else .12; c.save(); c.translate(x, y); c.rotate(tip); c.scale(f, 1)
    if back: flat(c, [(-95, -210), (112, -200), (84, -92), (-70, -92)], 'ink', .45)
    else:
        for k in range(6): u = k / 5; brush(c, (lerp(-95, 112, u), -209 + 8 * u), (lerp(-70, 84, u), -92), 6, 430 + k, 0, 'paper', .9)
        for k in range(4): u = k / 3; brush(c, (lerp(-97, -70, u), lerp(-210, -92, u)), (lerp(112, 84, u), lerp(-200, -92, u)), 11 if k in (0, 3) else 6, 440 + k, 0, 'teal' if k in (0, 3) else 'paper', .9)
        line(c, [(-70, -92), (-84, -34), (84, -34)], 12, 446, 'teal', .9); line(c, [(-96, -210), (-146, -236)], 15, 448, 'orange', .9)
        for q in (-66, 72): c.arc(q, -13, 16, 0, 7); c.set_source_rgb(*C['ink']); c.fill(); c.arc(q, -13, 6, 0, 7); c.set_source_rgb(*C['paper']); c.fill()
    c.restore()

# ------------------------------------------------------------ car, snow
def snowcap(c, ch, a, t):
    if a <= .02 or SIL[0]: return
    R = ch['R']; y = -ch['neck'] - R * .78 - R * .98; h = R * (.25 + .75 * a); shape(c, [(-R * .95, y + 12), (-R * .8, y - h * .4), (-R * .25, y - h), (R * .35, y - h * .92), (R * .85, y - h * .35), (R * .98, y + 14), (R * .4, y + 2), (0, y + 16), (-R * .45, y + 2)], 'paper', 8, 500)
    for e in (-1, 1): s = ch['sh']; shape(c, [(e * s * 1.06, 16), (e * s * .95, -8 - 22 * a), (e * s * .5, -16 - 18 * a), (e * s * .36, 6)], 'paper', 7, 502 + e)
def mound(c, x, y, a, sd, w_=120):
    if a <= .02: return
    h = 85 * a; shape(c, [(x - w_, y + 12), (x - w_ * .7, y - h * .55), (x - w_ * .2, y - h), (x + w_ * .3, y - h * .82), (x + w_ * .75, y - h * .5), (x + w_, y + 12)], 'paper', 8, sd)
def wait(t): return key(t, [(2.0, 0), (13.5, 1)])                     # snow that fell while they "just got milk"
def car(c, t):
    x = CAR; y = WALL + 44; a = wait(t) + .6 * HOUR(t); c.save(); c.translate(x, y); c.translate(0, 4 * math.sin(t * 40) * (10.5 < t < 11.4) + 9 * math.exp(-max(0, t - 15.8) * 5) * math.sin(t * 30) * (t > 15.8))
    shape(c, [(-250, -24), (-256, -120), (-190, -150), (-150, -250), (120, -250), (176, -150), (262, -124), (266, -24)], 'teal', 13, 510, [(60, -300), (300, -300), (300, 10), (40, 10)])
    for q in ([(-164, -152), (-132, -230), (-18, -230), (-18, -152)], [(4, -152), (4, -230), (108, -230), (150, -152)]): shape(c, q, 'yellow', 9, int(q[0][0]) + 515)
    c.save(); path(c, [(-164, -152), (-132, -230), (-18, -230), (-18, -152)]); c.clip(); c.translate(-92, -168); cat_head(c, t, .82, 'happy' if t > 24.4 or t < 1 else 'open', (.3, 0)); flat(c, [(-15, 6), (15, 6), (8, 15), (-8, 15)], 'paper'); c.restore(); carton(c, -44, -152, .72, .12, 60)       # who finished the milk?
    for q in (-150, 160): c.arc(q, -20, 46, 0, 7); c.set_source_rgb(*C['ink']); c.fill(); c.arc(q, -20, 20, 0, 7); c.set_source_rgb(*C['paper']); c.fill()
    c.arc(250, -92, 17, 0, 7); c.set_source_rgb(*C['yellow']); c.fill(); brush(c, (-240, -62), (256, -62), 8, 517, 0, 'ink', .9)
    if a > .02: h = 16 + 34 * min(1, a); shape(c, [(-160, -244), (-140, -250 - h * .7), (-40, -250 - h), (60, -250 - h * .9), (124, -250 - h * .5), (130, -244)], 'paper', 8, 518); shape(c, [(170, -146), (190, -152 - h * .5), (250, -130 - h * .4), (268, -120)], 'paper', 7, 519)
    c.restore()
def bank(c, t):
    s = clamp((t - CRASH + .05) / .15); shape(c, [(-560, GY + 8), (-520, GY - 50 + 14 * s), (-450, GY - 92 + 40 * s), (-390, GY - 70 + 34 * s), (-345, GY + 10)], 'paper', 9, 520)
    if t > CRASH - .05:
        for k in range(16):
            r = random.Random(k); e = t - CRASH + .05; D = r.uniform(.6, 1.0); u = e / D
            if u < 1: c.arc(-420 + r.uniform(-330, 200) * u, GY - 40 - r.uniform(200, 460) * 4 * u * (1 - u) * .8, r.uniform(8, 20), 0, 7); c.set_source_rgb(*C['ink']); c.fill_preserve(); c.set_source_rgb(*C['paper']); c.set_line_width(0); c.fill()
def flakes(c, t, cx, hw):
    for i in range(110):
        r = random.Random(i); x = -1500 + r.random() * 1430; y = (r.random() * 1700 + FALL(t) * r.uniform(.7, 1.3)) % 1700 + 100; x += 16 * math.sin(t * 1.2 + i)
        if x < DOOR - 20 - max(0, y - 1200) * .5 and abs(x - cx) < hw: c.arc(x, y, r.uniform(4, 9), 0, 7); c.set_source_rgb(*C['paper']); c.fill()
def honk(c, t):
    for k in range(6):
        e = t - 10.45 - k * .1; x = 1400 + e * 1000
        if 0 < e < .75:
            al = math.sin(math.pi * e / .75); h = 210; n = 12; o = [(x + 60 * math.cos((i / n - .5) * 2.4), 1010 + h * math.sin((i / n - .5) * 2.4)) for i in range(n + 1)]; q = [(a - 44 * math.sin(math.pi * i / n), b) for i, (a, b) in enumerate(o)]; flat(c, o + q[::-1], 'orange', .9 * al)

# ------------------------------------------------------------ cast
def mom(c, t):
    ey = pick(t, [(0, 'open'), (2.95, 'shock'), (3.3, 'happy'), (4.15, 'open'), (4.35, 'shock'), (5.2, 'happy'), (6.75, 'happy'), (7.45, 'shock'), (8.4, 'happy'), (9.2, 'shock'), (10.05, 'happy'), (10.5, 'shock'), (12.3, 'shock'), (15.0, 'shock'), (15.6, 'happy'), (16.9, 'open'), (17.9, 'shock'), (18.9, 'open'), (20.0, 'happy'), (21.0, 'open'), (21.9, 'squint'), (22.7, 'shock'), (24.2, 'squint')])
    mt = pick(t, [(0, 'shout'), (1.4, 'smirk'), (2.95, 'o'), (4.2, 'shout'), (5.4, 'smirk'), (6.75, 'shout'), (7.45, 'o'), (8.6, 'smirk'), (9.3, 'shout'), (10.5, 'teeth'), (11.1, 'shout'), (12.1, 'teeth'), (15.0, 'shout'), (15.55, 'shout'), (16.6, 'smirk'), (17.0, 'smirk'), (17.9, 'teeth'), (19.0, 'flat'), (20.0, 'smirk'), (21.4, 'flat'), (22.7, 'o'), (24.2, 'flat')])
    mt = speak(t, mt, [(.05, 1.4), (3.05, 4.1), (4.35, 5.4), (6.75, 7.4), (7.6, 8.6), (9.3, 10.3), (11.1, 12.0), (15.6, 16.5)])
    X = cart_x(t); f = 1; y = GY; side = True; st = 0; step = X * .028; hands = ((.5, .28), (.5, .28)); lean = .05; tilt = 0; pr = None
    if t < 9.2:
        x = X - 168; v = abs(speed(t)); st = 46 * clamp(v / 160)
        if 2.95 < t < 4.1 or 4.5 < t < 5.4 or 7.5 < t < 8.35: side = False; st = 0; g = math.sin(clamp((t - (3.0 if t < 4.2 else 4.5 if t < 6 else 7.6)) / .7) * math.pi); hands = ((-.2, .6), (lerp(.5, .55, g), lerp(.3, -.35, g))); lean = .05
    elif t < TURN + .2:
        x = key(t, [(9.2, cart_x(9.2) - 168), (9.75, 2035)]); y = GY + 34 * math.sin(clamp((t - 9.2) / .55) * math.pi); side = t < 9.72; st = 46 * side; step = x * .03; hands = ((.3, .5), (.4, .4)) if side else ((-.2, .6), (.5, lerp(.5, -.05, clamp((t - 9.75) / .3))))
        if 10.05 < t < 10.9: hands = ((-.2, .55), (.36, .02))
        if 10.9 <= t < 11.35: hands = ((-.35, -.4), (.5, -.1))
        if t >= 11.35: side = True; f = -1; x = key(t, [(11.35, 2035), (11.65, X + 168)])
        def pr(q, tt):
            if 10.05 < t < 11.2 and not SIL[0]: carton(q, 80 - 12 + hands[1][0] * tt, 26 + hands[1][1] * tt + 22, 1.15)
    elif t < CRASH:
        f = -1; x = X + 168; ride = key(t, [(12.5, 0), (12.75, 1)]); y = GY - 24 * ride + 4 * math.sin(t * 30) * ride; st = 78 * (1 - ride) + 14 * ride; step = t * 15; lean = .14 + .16 * ride
    else:
        u = clamp((t - CRASH) / .62); x = lerp(cart_x(CRASH) + 168, -520, u); y = GY - 260 * 4 * u * (1 - u); side = False; hands = ((-.5, -.5), (.5, -.5)); tilt = 0; lean = 0
        if u < 1:
            c.save(); c.translate(x, y - 220); c.rotate(-6.283 * u); body(c, MOM, 0, 220, MS, w=9.5, hands=hands, legs=10, hd=dict(eyes='shock', mth='shout')); c.restore(); return
        hands = ((-.5, -.5), (.5, -.5)) if t < 16.7 else ((-.16, .82), (.16, .82)) if t < 17.9 else ((-.14, .1), (.14, .1)) if t < 19 else ((-.16, .82), (.16, .82)) if t < 21 else ((-.26, .3), (.26, .3)); hop_ = 20 * abs(math.sin((t - 15.62) * 9)) * (15.62 < t < 16.4); y -= hop_
        if t > 20.6: lean = .012 * math.sin(t * 30)
        pr = lambda q, tt: snowcap(q, MOM, HOUR(t), t)
    lk = (key(t, [(2.9, .3), (3.0, .6), (4.1, .3), (4.5, .6), (9.7, .5), (10.45, .4), (10.6, -.8), (15.6, -.1), (16.7, -.1), (16.95, -.7), (17.8, -.7), (18.2, -.3), (18.5, -.6), (19.4, -.6), (20.2, .7), (21.2, .7), (21.7, -.5), (22.3, -.5), (22.6, .7), (24.2, .6)]), key(t, [(2.9, 0), (3.0, .2), (10.1, .3), (10.5, 0), (18.0, 0), (18.3, .6), (18.6, 0)]))
    c.save(); flipx(c, x, f < 0); put(c, MOM, x, y, MS, side=side, lean=lean + .01 * math.sin(t * 2.3), tilt=tilt, step=step, stride=st, hands=hands, prop=pr, hd=dict(eyes=blink(t, ey, 10), mth=mt, look=lk, brow=-.3)); c.restore()
    if t > CRASH: mound(c, x, GY + 8, HOUR(t), 530, 110)
def kid_h(t):
    h = -112
    for fn, t0, *_, k in LOOT:
        if k: u = clamp((t - t0 - .28) / .3); h = lerp(h, k, u) - (46 * math.sin(math.pi * u) if u < 1 else 0)
    return h
def son(c, t, part=0):
    ey = pick(t, [(0, 'happy'), (3.0, 'open'), (4.85, 'shock'), (5.6, 'open'), (6.75, 'squint'), (7.5, 'open'), (8.0, 'shock'), (8.7, 'happy'), (10.5, 'shock'), (11.9, 'shock'), (15.7, 'happy'), (17.0, 'open'), (17.9, 'squint'), (19.2, 'open'), (21.0, 'open'), (21.35, 'squint'), (22.7, 'shock'), (24.15, 'squint'), (25.2, 'closed'), (25.5, 'squint')])
    mt = pick(t, [(0, 'smirk'), (3.4, 'flat'), (4.85, 'o'), (5.6, 'frown'), (6.75, 'flat'), (8.0, 'o'), (8.7, 'shout'), (10.5, 'o'), (11.7, 'shout'), (13.5, 'teeth'), (15.0, 'shout'), (16.5, 'smirk'), (17.9, 'flat'), (21.35, 'flat'), (22.7, 'o'), (24.15, 'flat')]); mt = speak(t, mt, [(5.65, 6.6), (12.1, 13.3), (21.4, 22.3), (24.35, 24.8)], 7)
    hands = ((-.3, .45), (.3, .45)); cr = .5; a = 0; pr = None; y = GY
    if t < CRASH:
        a = sway(t); h = kid_h(t); x = cart_x(t) - (h + 120) * math.sin(a) + 8; y = GY + 10 - 120 + (h + 120) * math.cos(a) - clamp(abs(speed(t)) / 700) * 8 * abs(math.sin(t * 17 + 7))
        if t > 4.8 and t < 5.4: hands = ((-.5, 0), (.5, 0))
        if 8.6 < t < 10.4: hands = ((-.45, -.5), (.45, -.5))
        if 5.6 < t < 6.7 or 9.3 < t < 10.4: hands = ((-.3, .4), (.6, -.1))
        if 11.7 < t < 13.4: hands = ((.35, -.1 + .08 * math.sin(t * 20)), (.72, -.12 + .08 * math.sin(t * 22))); a = -.12
        elif t >= 13.4: hands = ((-.6, -.4 + .1 * math.sin(t * 20)), (.6, -.4 - .1 * math.sin(t * 20)))
    else:
        X, Y, _ = cart_x(CRASH), 0, 0; h = kid_h(14.99); u = clamp((t - CRASH) / .72); x = lerp(X + 8, -655, u); y = lerp(GY + 10 + h, GY, u) - 120 * 4 * u * (1 - u); cr = .5 * (1 - u); hands = ((-.5, -.5), (.5, -.5)) if t < 16.6 else ((-.12, .85), (.12, .85)); pr = lambda q, tt: snowcap(q, SON, HOUR(t), t)
        if 24.3 < t: hands = ((-.12, .85), (.6, .0))
        if t > 20.6: a = .015 * math.sin(t * 34)
    lk = (key(t, [(2.9, .3), (5.5, .3), (5.7, -.6), (6.7, -.6), (7.5, .5), (10.45, .5), (10.6, -.7), (11.6, .5), (12, .8), (13.4, .8), (13.6, -.6), (16, 0), (16.9, -.6), (17.8, -.6), (18.1, .6), (19.2, .5), (19.4, -.5), (20.2, .7), (21.3, .7), (21.6, .1), (22.4, .1), (22.6, .7)]), key(t, [(5.5, 0), (5.7, .5), (6.7, .5), (7, 0), (18.1, -.4), (19.2, 0), (24.2, -.3)]))
    put(c, SON, x, y, KS, shadow=t > 15.7, cr=cr, lean=a, tilt=.02 * math.sin(t * 2.6) + .4 * a, hands=hands, prop=pr, hd=dict(eyes=blink(t, ey, 44), mth=mt, look=lk, brow=-.2 if t < 17.9 else .2))
    if t > CRASH + .7: mound(c, x, GY + 8, HOUR(t) * .95, 531, 100)
KXX = lambda t: key(t, [(22.35, 520), (23.75, -180)])
def shades(q, ch):
    if SIL[0]: return
    R = ch['R']; y = -ch['neck'] - R * .8
    for e in (-1, 1): shape(q, [((.04 + .36 * e) * R + a * R, y + b * R) for a, b in ((-.3, -.2), (.3, -.2), (.22, .2), (-.22, .2))], 'ink', 8, 540 + e); brush(q, ((.36 * e - .1) * R, y - .1 * R), ((.36 * e + .06) * R, y + .04 * R), 5, 542 + e, 0, 'paper')
    brush(q, (-.1 * R, y - .1 * R), (.16 * R, y - .1 * R), 9, 544)
def dad(c, t):
    if 20.75 < t < 22.35: return
    ey = pick(t, [(0, 'happy'), (1.3, 'open'), (15.0, 'shock'), (15.9, 'open'), (16.9, 'open'), (17.95, 'squint'), (18.75, 'angry'), (19.5, 'open'), (22.3, 'happy'), (24.9, 'open')]); mt = pick(t, [(0, 'smirk'), (15.0, 'o'), (15.9, 'flat'), (16.9, 'shout'), (17.9, 'flat'), (18.75, 'shout'), (19.6, 'smirk'), (22.3, 'shout'), (24.1, 'smirk'), (24.5, 'flat'), (25.0, 'o'), (25.7, 'smirk')]); mt = speak(t, mt, [(16.9, 17.8), (18.75, 20.3), (22.6, 23.9)]); 
    if 25.05 < t < 25.75: mt = 'o' if int(t * 7) % 2 else 'flat'
    if t < 22:
        x = key(t, [(19.6, -775), (20.75, 10)]); side = t > 19.6; a = wait(t) * (1 - key(t, [(18.7, 0), (18.95, 1)])); sh = .05 * math.sin(t * 50) * (18.7 < t < 19.0) + .012 * math.sin(t * 36) * (14 < t < 18.7); y = GY + 34 * key(t, [(19.6, 0), (19.9, 1)])
        hands = ((-.3, .35), (.42, -.25)) if t < 1.6 else ((-.16, .7), (.16, .7)) if t < 16.8 else ((-.2, .7), (.45, .25)) if t < 18.0 else ((-.28, .38), (.28, .38)) if t < 18.75 else ((-.2, .7), (.5, -.3)) if not side else ((.45 * math.sin(t * 13), .6), (-.45 * math.sin(t * 13), .6))
        put(c, DAD, x, y, DS, side=side, lean=.10 * side + sh, tilt=.02 * math.sin(t * 2), step=t * 13, stride=66 * side, hands=hands, prop=lambda q, tt: snowcap(q, DAD, a, t), hd=dict(eyes=blink(t, ey), mth=mt, look=(key(t, [(0, .6), (16.7, .6), (17.9, .4), (18.2, .5), (18.8, .3)]), 0), brow=.5 if 17.9 < t < 19.5 else -.2))
        mound(c, -775, GY + 10, wait(t) * 1.15, 533, 120)
        if 18.7 < t < 19.5:
            for k in range(14): r = random.Random(k); e = (t - 18.7) / .8; c.arc(-775 + r.uniform(-230, 230) * e, GY - 400 + r.uniform(-60, 60) - 160 * 4 * e * (1 - e) * r.random() + 400 * e * e, r.uniform(7, 17), 0, 7); c.set_source_rgb(*C['paper']); c.fill()
        return
    # he comes back in a kayak
    x = KXX(t); y = GY + 46; v = clamp((23.7 - t) * 2); bump = 5 * abs(math.sin(t * 19)) * v; a = .07 * math.sin((t - 23.6) * 14) * math.exp(-(t - 23.6) * 4) if t > 23.6 else -.04 * v
    cart(c, t, True, x, y, -1); cart(c, t, False, x, y, -1); c.save(); c.translate(x, y - 200 - bump); c.rotate(a)
    pu = key(t, [(22.2, 1), (23.9, 1), (24.3, 0), (25.0, 0), (25.3, .35)]); w_ = .12 * math.sin(t * 9) * v; hands = ((-.34, lerp(.42, -.42, pu) + w_), (.34, lerp(.42, -.42, pu) - w_))
    def pr(q, tt):
        if SIL[0]: return
        h = [(-146 + hands[0][0] * tt, 26 + hands[0][1] * tt), (146 + hands[1][0] * tt, 26 + hands[1][1] * tt)]; (p0, q0), (p1, q1) = h; dx, dy = (p1 - p0) * .12, (q1 - q0) * .12; line(q, [(p0 - dx, q0 - dy), (p1 + dx, q1 + dy)], 15, 550, 'ink', .95)
        for (ax, ay, s) in ((p0 - dx, q0 - dy, -1), (p1 + dx, q1 + dy, 1)): shape(q, [(ax, ay - 18), (ax + 74 * s, ay - 34), (ax + 92 * s, ay), (ax + 74 * s, ay + 34), (ax, ay + 18)], 'yellow', 9, 551 + s)
        t < 24.75 and shades(q, DAD)
        if t >= 24.75: q.save(); q.translate(0, -62 * ease((t - 24.75) / .2)); shades(q, DAD); q.restore()
    c.save(); c.rectangle(-900, -1200, 1800, 1185); c.clip(); body(c, DAD, 0, 70, DS, w=9.5, cr=.6, hands=hands, prop=pr, tilt=.03 * math.sin(t * 3), hd=dict(eyes=ey, mth=mt, look=(-.6, .1), brow=-.6)); c.restore()
    shape(c, [(-285, -54), (-190, -34), (-96, -30), (96, -30), (200, -34), (300, -54), (250, 6), (150, 30), (-150, 30), (-240, 6)], 'orange', 12, 555, [(-340, 4), (340, 4), (340, 60), (-340, 60)]); flat(c, [(-258, -18), (270, -18), (252, -4), (-242, -4)], 'paper'); c.restore()
    c.save(); c.translate(x + 205, y - 250 - bump); c.rotate(a * 2 + .05 * math.sin(t * 6)); brush(c, (0, 10), (0, -50), 6, 556, 0, 'ink', .9); shape(c, [(-66, -50), (70, -56), (74, -124), (-64, -118)], 'yellow', 9, 557); words(c, '50% OFF', 3, -76, 33, 'brick'); c.restore()

# ------------------------------------------------------------ camera + frame
CAMX = [(0, -570), (1.2, -430), (2.1, 150), (3.0, 600), (4.1, 640), (5.0, 880), (5.6, 930), (7.5, 1330), (8.4, 1440), (9.6, 1960), (11.2, 1975), (12.4, 1600), (13.2, 1010), (13.9, 470), (14.6, 10), (15.45, -600), (16.6, -690), (18.6, -690), (20.0, -570), (21.4, -540), (22.6, -440), (23.9, -390), (26.0, -410)]
CAMZ = [(0, 1.08), (1.6, 1.05), (3.2, 1.16), (4.2, 1.12), (7.6, 1.07), (9.8, 1.10), (10.6, 1.14), (12.2, 1.04), (14.6, 1.04), (16, 1.06), (17.8, 1.17), (19.6, 1.08), (21.6, 1.16), (23.2, 1.06), (24.5, 1.08), (26.0, 1.15)]
SUBS = [(0, 1.45, '"JUST milk. TWO minutes!"', 98), (3.05, 4.1, '"Ooh... ONE candle."', 88), (4.35, 5.4, '"It\'s 50% OFF!!"', 120), (5.65, 6.65, '"Mom... the MILK?"', 84), (6.75, 7.4, '"YES! Milk!"', 100), (7.55, 8.6, '"...Ooh. A DUCK."', 90), (9.3, 10.3, '"The MILK!!"', 112), (10.45, 11.05, 'HOOOONK!!', 140), (11.1, 12.0, '"COMING!!!"', 144), (12.1, 13.35, '"THE MIIIILK!!!"', 130), (14.4, 15.0, '"Have a nice day."', 78),
        (15.6, 16.55, '"We\'re BACK!!"', 120), (16.9, 17.85, '"Where\'s the MILK?"', 94), (18.2, 18.7, '"..."', 80), (18.75, 19.5, '"I\'LL get it."', 104), (19.55, 20.4, '"TWO minutes!"', 100), (21.35, 22.35, '"It\'s been an HOUR."', 80), (22.6, 23.95, '"IT WAS 50% OFF!!!"', 138), (24.35, 24.85, '"...Milk?"', 76), (25.05, 26.0, '"What milk?"', 92)]
def render(f):
    t = f / FPS; ink.BOIL[0] = f // 12; s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
    cx, z = spline(t, CAMX), spline(t, CAMZ); cy = 1010 - 40 * (z - 1.1); hw = 540 / z + 60; vis = lambda a, b: b > cx - hw and a < cx + hw
    q = .9 * math.exp(-max(0, t - CRASH) * 5) * (t >= CRASH) + .25 * (12 < t < CRASH) + .5 * math.sin(clamp((t - 10.45) / .6) * math.pi); sx, sy = 9 * q * math.sin(t * 47), 8 * q * math.sin(t * 39 + 1)
    c.save(); c.translate(540 + sx, 960 + sy); c.scale(z, z); c.translate(-cx, -cy)
    if vis(-2200, DOOR): outside(c, t)
    if vis(DOOR, 3400): inside(c, t, vis)
    fl = lambda x: cx + (x - cx) * 2.4                     # floor perspective
    flat(c, [(-3000, WALL), (3600, WALL), (3600, 2700), (-3000, 2700)], 'paper')
    if vis(DOOR - 400, 3400):
        flat(c, [(DOOR, WALL), (3600, WALL), (9000, 2180), (fl(DOOR), 2180)], 'teal'); flat(c, [(DOOR, WALL), (3600, WALL), (9000, 2180), (fl(DOOR), 2180)], 'ink', .18); Y = [WALL, 1225, 1285, 1370, 1490, 1660, 1900, 2180]
        for j in range(7):
            for k in range(0, 26):
                if (j + k) % 2: continue
                a, b = DOOR + 130 * k, DOOR + 130 * (k + 1); p = lambda x, y: lerp(x, fl(x), (y - WALL) / 1000)
                if vis(min(a, p(a, Y[j + 1])), max(b, p(b, Y[j + 1]))): flat(c, [(p(a, Y[j]), Y[j]), (p(b, Y[j]), Y[j]), (p(b, Y[j + 1]), Y[j + 1]), (p(a, Y[j + 1]), Y[j + 1])], 'paper', .30)
        brush(c, (DOOR, WALL), (fl(DOOR), 2180), 12, 21, 0, 'ink', .9)
    for k in range(7): x = -1500 + 230 * k; vis(x - 200, x + 200) and flat(c, [(x, 1330 + 60 * (k % 3)), (x + 190, 1322 + 60 * (k % 3)), (x + 150, 1340 + 60 * (k % 3)), (x - 40, 1346 + 60 * (k % 3))], 'navy', .16)
    brush(c, (cx - hw, WALL), (cx + hw, WALL), 13, 22, 0, 'ink', .9)
    if vis(-1500, DOOR): street_lamp(c, -1230); street_lamp(c, -585)
    for x in (180, 640, 1120, 1640, 2060, 2560):
        if vis(x - 320, x + 320): lamp(c, x, t)
    if vis(400, 900): sign(c, 480, 590, 'MILK', t)
    if vis(1150, 1650): sign(c, 1400, 560, 'MILK', t)
    if vis(780, 1100): burst(c, 930, 730, 112, t, '50%', 'OFF')
    if vis(1560, 1900): burst(c, 1830, 730, 100, t, 'SALE', '')
    if vis(1480, 1780): box(c, 1530, 1110, 190, 72, 'brick', 9, 600); words(c, 'WOW!', 1625, 1164, 50, 'yellow')
    L = [(1100, lambda: vis(DOOR - 420, DOOR + 80) and doorway(c, t)), (1110, lambda: vis(FR - 400, FR + 560) and fridge(c, t)), (1120, lambda: vis(660, 880) and candles(c, t)), (1150, lambda: vis(130, 560) and checkout(c, t)), (1151, lambda: vis(-1200, -600) and car(c, t)), (1205, lambda: vis(100, 1500) and rolls(c, t, False)),
         (1262, lambda: honk(c, t)), (1268, lambda: receipt(c, t)), (1270, lambda: vis(-600, -300) and bank(c, t))]
    u = (t - 11.2) / .55                                    # the carton goes BACK in the fridge
    if 0 <= u < 1: L.append((1200, lambda: carton(c, lerp(2110, FR + 37, u), lerp(1090, 992, u) - 110 * 4 * u * (1 - u), 1.05, u * 6.28)))
    if t < CRASH:
        def ride(): cart(c, t, True); son(c, t) if kid_h(t) > -200 else None; loot(c, t, [1, 2, 3, 4, 5]); son(c, t) if kid_h(t) <= -200 else None; loot(c, t, [0]); cart(c, t, False)
        L.append((1276, ride)); L.append((1277 if t > 9.2 else 1275, lambda: mom(c, t)))
    else:
        L += [(1160 if t > 15.35 else 1290, lambda: loot(c, t, range(6))), (1271, lambda: (cart(c, t, True, tip=-.2 * ease((t - CRASH) * 6)), cart(c, t, False, tip=-.2 * ease((t - CRASH) * 6)))), (1276, lambda: mom(c, t)), (1277, lambda: son(c, t))]
    L.append((1274 if t < 19.6 else 1320, lambda: dad(c, t))); L.append((1350, lambda: vis(100, 1500) and rolls(c, t, True)))
    for _, fn in sorted(L, key=lambda q: q[0]): fn()
    if vis(-2200, DOOR): flakes(c, t, cx, hw)
    c.restore()
    for x, k in ((-880, 0), (120, 1), (1050, 2), (1900, 1), (2900, 2)):      # foreground silhouettes slide faster than the room
        px = 540 + (x - cx * 1.45) * z + 300
        if -420 < px < 1500:
            if k == 0: [flat(c, [(px - 190 + 45 * j, 1930 - 60 * j), (px, 1740 - 70 * j), (px + 190 - 45 * j, 1930 - 60 * j)], 'ink') for j in range(3)]
            elif k == 1: flat(c, [(px - 190, 1930), (px - 170, 1800), (px + 170, 1800), (px + 190, 1930)], 'ink'); [(c.arc(px - 120 + 60 * j, 1790, 42, 0, 7), c.set_source_rgb(*C['ink']), c.fill()) for j in range(5)]; [(c.arc(px - 80 + 70 * j, 1735, 40, 0, 7), c.set_source_rgb(*C['ink']), c.fill()) for j in range(3)]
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
