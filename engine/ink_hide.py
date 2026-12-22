"""INK one-shot: "Don't PEEK!!" (ink_hide). ONE continuous take through a cosy house 3 days before Christmas:
the teal HALL (front door + wreath, coat rack, staircase, the hall closet) | cream arch | the brick-red LIVING ROOM
(fireplace + stockings, big snowy window, the Christmas tree with blinking lights, armchair with the sleeping cat) |
cream arch | the cream KITCHEN (fridge with a drawing, tall navy cabinet + yellow step stool, stove + pot rack, snowy window).
Mom hides his present 3 times - closet, tree, on top of the tall cabinet - and every time he is already there (he tiptoes
right past her while the box blocks her view). The tug-of-war sends the stool flying, the cabinet bursts, the present
bonks Mom and drops into the open fridge... the broccoli drawer. The one place no kid will ever look. Then Dad wants a snack.
Carriers: Mom carrying the box, the tiptoeing kid, the flying stool, the falling present, Dad carrying it out. Home = left."""
import sys, subprocess
from ink import *
import ink
from ink_whisper import key, pick, spline
from ink_cocoa import put, blob
from ink_airport import lin, flipx
from ink_rink import speak, blink
from ink_tree import reach, head_at, hand_at, puff, rings
import ink_motion as M
NAME = 'ink_hide'; FPS = 30; T = 26.4; N = int(T * FPS)
GY = 1275; BK = GY - 100; CEIL = GY - 1180
KS, MS, DS = .64, .66, .68
A1, A2 = 760, 1560                                   # arches
CLX = 410; TRX = 1190; FRX = 1885; CBX = 2150; OVX = 2420   # closet, tree, fridge, tall cabinet, oven
FTOP = GY - 470; CTOP = GY - 520; STH = 160           # fridge top, cabinet top, stool height
# beats
SNATCH1 = 5.45; PUSH = 7.5; POP = 8.4; SNATCH2 = 9.9; UP = 11.7; ONTOP = 12.1; HI = 12.95; TUG = 13.6; SLIP = 14.1; DROP = 14.9; BONK = 15.45; PLOP = 15.8; SLAM = 15.88
JUMP = 15.7; BROC = 19.15; SHUT = 20.25; SMIRK = 20.5; DADIN = 21.0; DOPEN = 22.9; LIFT = 23.3; DADS = 24.4; LEAVE = 25.05

# ------------------------------------------------------------ small drawing helpers
def snow(c, x0, y0, w_, h_, t, n, sd):
    for k in range(n): r = random.Random(k + sd); c.arc(x0 + (r.random() * w_ + 14 * math.sin(t * .9 + k)) % w_, y0 + (r.random() * h_ + t * 60 * r.uniform(.7, 1.2)) % h_, r.uniform(4, 8), 0, 7); c.set_source_rgb(*C['paper']); c.fill()
def words(c, s, x, y, z, col): c.select_font_face('Lilita One'); c.set_font_size(z); e = c.text_extents(s); c.move_to(x - e.x_advance / 2, y); c.set_source_rgb(*C[col]); c.show_text(s); c.new_path()
def win(c, x, y, w_, h_, t, sd, frame='paper'):
    box(c, x - 18, y - 18, w_ + 36, h_ + 36, frame, 10, sd); box(c, x, y, w_, h_, 'navy', 7, sd + 1); c.save(); c.rectangle(x, y, w_, h_); c.clip()
    flat(c, [(x, y + h_), (x, y + h_ * .72), (x + w_ * .35, y + h_ * .6), (x + w_ * .7, y + h_ * .78), (x + w_, y + h_ * .66), (x + w_, y + h_)], 'paper')
    for k in range(3): u = x + w_ * (.18 + .3 * k); shape(c, [(u - 22, y + h_ * .76), (u, y + h_ * .46), (u + 22, y + h_ * .76)], 'teal', 5, sd + 3 + k)
    c.arc(x + w_ * .78, y + h_ * .2, 26, 0, 7); c.set_source_rgb(*C['yellow']); c.fill()
    snow(c, x, y, w_, h_, t, 14, sd); c.restore()
    brush(c, (x + w_ / 2, y), (x + w_ / 2, y + h_), 10, sd + 7, 0, 'ink', .8); brush(c, (x, y + h_ * .5), (x + w_, y + h_ * .5), 9, sd + 8, 0, 'ink', .8)
def present(c, x, y, a=0.0, s=1.0, sq=0.0):
    """the present: yellow box, orange ribbon, big bow"""
    c.save(); c.translate(x, y); c.rotate(a); c.scale(s * (1 + sq), s * (1 - sq))
    shape(c, [(-74, -56), (74, -56), (74, 58), (-74, 58)], 'yellow', 9, 900, [(20, -70), (90, -70), (90, 70), (34, 70)], .22)
    flat(c, [(-14, -56), (14, -56), (14, 58), (-14, 58)], 'orange'); flat(c, [(-74, -10), (74, -10), (74, 14), (-74, 14)], 'orange')
    for d in (-1, 1): shape(c, [(0, -58), (d * 52, -96), (d * 60, -64), (d * 8, -54)], 'orange', 7, 901 + d)
    shape(c, blob(0, -60, 14, 903, 7), 'orange', 6, 904); c.restore()

# ------------------------------------------------------------ set
def hall(c, t):
    flat(c, [(-600, CEIL), (A1, CEIL), (A1, BK), (-600, BK)], 'teal')
    for x in range(-560, A1, 70): flat(c, [(x, CEIL + 60), (x + 22, CEIL + 60), (x + 22, BK - 150), (x, BK - 150)], 'navy', .22)
    flat(c, [(-600, BK - 150), (A1, BK - 150), (A1, BK), (-600, BK)], 'navy'); brush(c, (-600, BK - 150), (A1, BK - 150), 12, 301, 0, 'yellow', .8)
    # staircase going up on the far left
    for k in range(9): x = -560 + 60 * k; y = BK - 70 * k; shape(c, [(x, y), (x + 60, y), (x + 60, BK), (x, BK)], 'brick', 7, 310 + k)
    line(c, [(-560, BK - 260), (0, BK - 820)], 16, 320, 'ink', .8)
    for k in range(8): x = -540 + 64 * k; brush(c, (x, BK - 24 - 70 * k + 10), (x, BK - 250 - 68 * k), 8, 321 + k, 0, 'ink', .6)
    # front door + wreath
    box(c, 40, BK - 560, 230, 560, 'orange', 11, 330); box(c, 72, BK - 520, 166, 200, 'brick', 7, 331); box(c, 72, BK - 290, 166, 250, 'brick', 7, 332); c.arc(220, BK - 280, 12, 0, 7); c.set_source_rgb(*C['yellow']); c.fill()
    for k in range(12): a = k * math.pi / 6; shape(c, blob(155 + 58 * math.cos(a), BK - 420 + 58 * math.sin(a), 22, 333 + k, 6), 'teal', 5, 340 + k)
    for k in range(3): a = .8 + k * 2.1; c.arc(155 + 58 * math.cos(a), BK - 420 + 58 * math.sin(a), 9, 0, 7); c.set_source_rgb(*C['orange']); c.fill()
    shape(c, [(135, BK - 360), (175, BK - 360), (185, BK - 320), (155, BK - 340), (125, BK - 320)], 'orange', 5, 360)
    # framed family drawing + lamp
    c.save(); c.translate(650, BK - 640); c.rotate(-.03); box(c, -70, -80, 140, 160, 'yellow', 9, 361); box(c, -50, -60, 100, 120, 'paper', 5, 362)
    for i, (dx, h_) in enumerate(((-26, 60), (2, 74), (26, 40))): brush(c, (dx, 40), (dx, 40 - h_), 6, 363 + i, 0, 'ink', .6); c.arc(dx, 40 - h_ - 9, 10, 0, 7); c.set_source_rgb(*C['brick']); c.fill()
    c.restore()
    # the closet: dark inside, coats, a shelf; the door swings open towards us
    x0, x1, y0 = CLX - 120, CLX + 120, BK - 440
    box(c, x0 - 22, y0 - 22, x1 - x0 + 44, BK - y0 + 22, 'paper', 10, 370); flat(c, [(x0, y0), (x1, y0), (x1, BK), (x0, BK)], 'ink')
    brush(c, (x0, y0 + 60), (x1, y0 + 60), 8, 371, 0, 'skin', .8)
    for k, col in enumerate(('brick', 'navy', 'yellow')):
        u = x0 + 40 + 75 * k; sw = 3 * math.sin(t * 1.2 + k) + (10 * math.exp(-(t - 3.05) * 5) * math.sin(t * 20) if t > 3.05 else 0)
        shape(c, [(u - 10, y0 + 60), (u + 10, y0 + 60), (u + 38 + sw, y0 + 280), (u - 38 + sw, y0 + 280)], col, 6, 372 + k)
def closet_door(c, t):
    o = dooropen(t); x0, x1, y0 = CLX - 120, CLX + 120, BK - 440; w_ = (x1 - x0) * (1 - .82 * o); dx = 40 * o
    P = [(x1 - w_, y0 - 6 * o), (x1, y0), (x1, BK), (x1 - w_, BK + 20 * o)] if o < .5 else [(x1, y0), (x1 + w_ * .55, y0 - 30 * o), (x1 + w_ * .55, BK + 40 * o), (x1, BK)]
    shape(c, P, 'navy', 10, 380, None)
    if o < .3:
        for k in (.12, .56): q = [(lerp(P[0][0], P[1][0], .15), y0 + 40 + 400 * k), (lerp(P[0][0], P[1][0], .85), y0 + 40 + 400 * k), (lerp(P[0][0], P[1][0], .85), y0 + 170 + 400 * k), (lerp(P[0][0], P[1][0], .15), y0 + 170 + 400 * k)]; line(c, q + [q[0]], 5, 381, 'ink', .6)
        c.arc(P[0][0] + 26, BK - 230, 11, 0, 7); c.set_source_rgb(*C['yellow']); c.fill()
def dooropen(t):
    return max(key(t, [(1.25, 1), (1.95, 0)]) if t < 2.2 else 0, key(t, [(2.8, 0), (2.92, 1), (3.05, 1), (3.15, 0)]) if 2.7 < t < 3.3 else 0, key(t, [(3.33, 0), (3.5, 1)]) if t > 3.3 else 0, 1 if t < 1.25 else 0)
def coatrack(c, t):
    x = 150; brush(c, (x, GY + 30), (x, GY - 470), 16, 390, 0, 'ink', .9); shape(c, [(x - 70, GY + 36), (x + 70, GY + 36), (x + 40, GY + 14), (x - 40, GY + 14)], 'ink', 0, 391)
    for d in (-1, 1): brush(c, (x, GY - 440), (x + 50 * d, GY - 480), 8, 392, 0, 'ink', .8)
    wob = (5 * math.exp(-(t - 1.0) * 4) * math.sin(t * 16) if t > 1.0 else 0) + (7 * math.exp(-(t - 2.4) * 5) * math.sin(t * 18) if t > 2.4 else 0)
    shape(c, [(x - 40, GY - 450), (x + 40, GY - 450), (x + 80 + wob, GY - 80), (x + 10 + wob, GY - 60), (x - 70 + wob, GY - 90)], 'brick', 9, 393)
    shape(c, [(x - 20, GY - 450), (x + 20, GY - 450), (x - 10 + wob, GY - 150), (x - 90 + wob, GY - 170)], 'yellow', 8, 394)
    shape(c, blob(x - 30, GY - 470, 38, 395, 8, 1.3, .6), 'teal', 7, 396)
def living(c, t):
    flat(c, [(A1, CEIL), (A2, CEIL), (A2, BK), (A1, BK)], 'brick')
    for x in range(A1 + 30, A2, 90):
        for y in range(int(CEIL) + 120, int(BK) - 180, 110): q = 45 * ((y // 110) % 2); flat(c, [(x + q, y - 14), (x + q + 9, y), (x + q, y + 14), (x + q - 9, y)], 'orange', .35)
    flat(c, [(A1, BK - 130), (A2, BK - 130), (A2, BK), (A1, BK)], 'navy'); brush(c, (A1, BK - 130), (A2, BK - 130), 12, 401, 0, 'yellow', .8)
    win(c, 1190 - 170, BK - 760, 340, 470, t, 402)
    # garland of lights along the ceiling
    for k in range(14):
        x = A1 + 30 + 56 * k; y = CEIL + 120 + 34 * math.sin(math.pi * (k % 7) / 6.5); c.arc(x, y, 9, 0, 7); c.set_source_rgb(*C[('yellow', 'orange', 'paper')[(k + int(t * 2)) % 3]]); c.fill()
    line(c, [(A1 + 30 + 8 * k, CEIL + 120 + 34 * math.sin(math.pi * ((k / 7) % 7) / 6.5)) for k in range(0, 100, 6)], 5, 403, 'ink', .6)
    # fireplace + stockings + fire
    x = 930; shape(c, [(x - 150, BK - 380), (x + 150, BK - 380), (x + 150, BK), (x - 150, BK)], 'paper', 10, 410); flat(c, [(x - 90, BK - 250), (x + 90, BK - 250), (x + 90, BK), (x - 90, BK)], 'ink')
    box(c, x - 175, BK - 410, 350, 40, 'navy', 9, 411)
    for k in range(5):
        f = 1 + .25 * math.sin(t * 9 + k * 2); shape(c, [(x - 60 + 30 * k, BK - 10), (x - 74 + 30 * k, BK - 60 * f), (x - 50 + 30 * k, BK - 120 * f), (x - 36 + 30 * k, BK - 50 * f), (x - 30 + 30 * k, BK - 10)], 'orange' if k % 2 else 'yellow', 0, 412 + k)
    for k, col in enumerate(('teal', 'orange', 'yellow')):
        u = x - 110 + 110 * k; sw = 4 * math.sin(t * 1.4 + k); shape(c, [(u - 22, BK - 372), (u + 22, BK - 372), (u + 22 + sw, BK - 290), (u + 46 + sw, BK - 262), (u + 30 + sw, BK - 236), (u - 22 + sw, BK - 260)], col, 7, 420 + k); box(c, u - 26, BK - 380, 52, 26, 'paper', 6, 425 + k)
    # armchair + the sleeping cat
    x = 1450; shape(c, [(x - 110, BK + 40), (x - 120, BK - 300), (x + 110, BK - 300), (x + 120, BK + 40)], 'teal', 10, 430, [(x + 20, BK - 320), (x + 140, BK - 320), (x + 140, BK + 50), (x + 30, BK + 50)])
    shape(c, [(x - 150, BK + 40), (x - 150, BK - 150), (x + 150, BK - 150), (x + 150, BK + 40)], 'teal', 10, 431); box(c, x - 110, BK - 130, 220, 60, 'paper', 8, 432)
    br = 4 * math.sin(t * 2.2); shape(c, blob(x - 20, BK - 160 - br * .5, 58, 433, 9, 1.3, .55 + .02 * math.sin(t * 2.2)), 'ink', 6, 434)
    shape(c, blob(x + 42, BK - 176, 30, 435, 8), 'ink', 6, 436)
    for d in (-1, 1): shape(c, [(x + 42 + 16 * d, BK - 196), (x + 42 + 24 * d, BK - 222), (x + 42 + 4 * d, BK - 200)], 'ink', 0, 437)
    line(c, [(x + 32, BK - 176), (x + 40, BK - 172), (x + 48, BK - 176)], 4, 438, 'paper', .8)
    if 14.5 < t < 15.4: words(c, '?', x + 70, BK - 230, 54, 'yellow')
def tree(c, t):
    x, b = TRX, BK + 40; box(c, x - 60, b - 70, 120, 80, 'brick', 9, 450)
    sh = (9 * math.exp(-(t - 6.95) * 5) * math.sin(t * 22) if t > 6.95 else 0) + (7 * math.exp(-(t - PUSH) * 5) * math.sin(t * 20) if t > PUSH else 0) + (10 * math.exp(-(t - POP) * 5) * math.sin(t * 24) if t > POP else 0) + (8 * math.exp(-(t - 10.0) * 5) * math.sin(t * 20) if t > 10.0 else 0) + (6 * math.exp(-(t - 14.75) * 5) * math.sin(t * 20) if t > 14.75 else 0)
    for k, (w_, y0, h_) in enumerate(((330, b - 70, 230), (270, b - 230, 220), (200, b - 390, 200), (130, b - 540, 170))):
        o = sh * (1 + k * .5); shape(c, [(x - w_ + o, y0), (x + w_ + o, y0), (x + 30 + o * 1.3, y0 - h_), (x - 30 + o * 1.3, y0 - h_)], 'teal', 10, 451 + k, [(x + 20, y0 - h_), (x + w_ + 60, y0 - h_), (x + w_ + 60, y0 + 20), (x + 40, y0 + 20)])
    r = random.Random(5)
    for k in range(18):
        lv = k % 4; y0 = (b - 100, b - 260, b - 420, b - 560)[lv]; wd = (280, 220, 150, 90)[lv]; px = x + r.uniform(-wd, wd) * .8 + sh * (1 + lv * .5); py = y0 + r.uniform(-30, 30)
        c.arc(px, py, 15 if k % 3 else 19, 0, 7); c.set_source_rgb(*C[('orange', 'yellow', 'paper', 'brick')[k % 4]]); c.fill_preserve(); c.set_source_rgb(*C['ink']); c.set_line_width(5); c.stroke()
    for k in range(10):
        a = r.uniform(-1, 1); lv = k % 4; px = x + a * (300, 240, 170, 110)[lv] * .9 + sh; py = (b - 150, b - 310, b - 470, b - 600)[lv] + r.uniform(-20, 20); on = (k + int(t * 3)) % 3
        c.arc(px, py, 8, 0, 7); c.set_source_rgba(*C['yellow'], .95 if on else .35); c.fill()
    star_ = [(46 * (1 if k % 2 == 0 else .45) * math.cos(-math.pi / 2 + k * math.pi / 5) + x + sh * 2.5, 46 * (1 if k % 2 == 0 else .45) * math.sin(-math.pi / 2 + k * math.pi / 5) + b - 735) for k in range(10)]; shape(c, star_, 'yellow', 7, 470)
def ornament(c, t):
    """the one ornament the stool knocks off: it stays on the rug"""
    if t < 14.75: return
    u = clamp((t - 14.75) / .35); x = lerp(TRX + 120, TRX + 200, u); y = lerp(BK - 260, GY + 10, u * u) - (30 * math.sin(math.pi * clamp((t - 15.1) / .25)) if t > 15.1 else 0)
    c.arc(x, y, 17, 0, 7); c.set_source_rgb(*C['orange']); c.fill_preserve(); c.set_source_rgb(*C['ink']); c.set_line_width(5); c.stroke()
def kitchen(c, t):
    flat(c, [(A2, CEIL), (3300, CEIL), (3300, BK), (A2, BK)], 'paper')
    for x in range(A2 + 20, 3300, 46): flat(c, [(x, CEIL + 60), (x + 4, CEIL + 60), (x + 4, BK - 200), (x, BK - 200)], 'skin', .45)
    flat(c, [(2280, BK - 520), (3300, BK - 520), (3300, BK - 150), (2280, BK - 150)], 'orange', .9)
    for x in range(2280, 3300, 60):
        for y in range(int(BK) - 520, int(BK) - 150, 60): line(c, [(x, y), (x + 60, y), (x + 60, y + 60)], 4, 501, 'ink', .4)
    win(c, 2460, BK - 860, 260, 270, t, 502)
    # wall clock
    c.arc(1700, BK - 840, 62, 0, 7); c.set_source_rgb(*C['yellow']); c.fill_preserve(); c.set_source_rgb(*C['ink']); c.set_line_width(10); c.stroke()
    a1 = t * .3; brush(c, (1700, BK - 840), (1700 + 40 * math.sin(a1), BK - 840 - 40 * math.cos(a1)), 7, 503); brush(c, (1700, BK - 840), (1700 + 26 * math.sin(a1 / 12 + 2), BK - 840 - 26 * math.cos(a1 / 12 + 2)), 9, 504)
    # pot rack over the stove: pots swing when hit
    brush(c, (2330, CEIL + 300), (2780, CEIL + 300), 12, 505, 0, 'ink', .9)
    for k, (dx, r_, col) in enumerate(((2380, 46, 'brick'), (2490, 58, 'navy'), (2610, 40, 'teal'), (2720, 52, 'brick'))):
        a = .05 * math.sin(t * 1.3 + k); c.save(); c.translate(dx, CEIL + 300); c.rotate(a); brush(c, (0, 0), (0, 60), 6, 506 + k, 0, 'ink', .9); shape(c, [(-r_, 60), (r_, 60), (r_ * .8, 60 + r_ * 1.2), (-r_ * .8, 60 + r_ * 1.2)], col, 8, 510 + k); c.restore()
    # counter + stove + oven
    shape(c, [(2280, BK - 140), (3300, BK - 140), (3300, GY + 20), (2280, GY + 20)], 'navy', 10, 520); box(c, 2260, BK - 170, 1040, 40, 'paper', 9, 521)
    ox = OVX; peek = key(t, [(17.95, 0), (18.15, 1), (18.5, 1), (18.65, 0)])
    box(c, ox - 120, BK - 110, 240, 230, 'ink', 9, 522); box(c, ox - 90, BK - 70, 180, 140, 'orange' if peek > .5 else 'brick', 7, 523); brush(c, (ox - 80, BK - 90), (ox + 80, BK - 90), 9, 524, 0, 'paper', .8)
    for k in range(3): c.arc(ox - 60 + 60 * k, BK - 135, 9, 0, 7); c.set_source_rgb(*C['yellow']); c.fill()
    shape(c, [(2560, BK - 230), (2680, BK - 230), (2670, BK - 168), (2570, BK - 168)], 'teal', 8, 525); puff(c, (t % 1.6), 0, 2620, BK - 240, 4, 1.5, 'paper', 526, 60)
    for k in range(3): brush(c, (2860 + 70 * k, BK - 20), (2900 + 70 * k, BK - 20), 7, 527 + k, 0, 'paper', .8)
    flat(c, [(2280, BK - 150), (3300, BK - 150), (3300, BK - 130), (2280, BK - 130)], 'ink', .3)
def fridge(c, t):
    x0, x1 = FRX - 95, FRX + 95; y0, y1 = FTOP, GY + 20; o = fridgeopen(t)
    shape(c, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], 'teal', 11, 540, [(x0 + 120, y0 - 20), (x1 + 30, y0 - 20), (x1 + 30, y1 + 20), (x0 + 130, y1 + 20)])
    if o > .02:
        flat(c, [(x0 + 12, y0 + 14), (x1 - 12, y0 + 14), (x1 - 12, y1 - 14), (x0 + 12, y1 - 14)], 'paper'); flat(c, [(x0 + 12, y0 + 14), (x1 - 12, y0 + 14), (x1 - 12, y0 + 60), (x0 + 12, y0 + 60)], 'yellow', .6)
        for k in range(3): brush(c, (x0 + 14, y0 + 150 + 120 * k), (x1 - 14, y0 + 150 + 120 * k), 7, 541 + k, 0, 'ink', .6)
        shape(c, [(x0 + 40, y0 + 100), (x0 + 75, y0 + 100), (x0 + 75, y0 + 145), (x0 + 40, y0 + 145)], 'paper', 5, 545); shape(c, blob(x1 - 50, y0 + 255, 30, 546, 7, 1.1, .6), 'orange', 5, 547); box(c, x0 + 30, y0 + 360, 60, 30, 'yellow', 5, 548)
        drawer(c, t)
    else: brush(c, (x0 + 14, y0 + 170), (x1 - 14, y0 + 170), 7, 549, 0, 'ink', .7)
    if o > .02:
        P = [(x0 - 150 * o, y0 - 26 * o), (x0, y0), (x0, y1), (x0 - 150 * o, y1 + 30 * o)]
        shape(c, P, 'teal', 10, 550)
        for k in range(3): yy = lerp(y0, y1, .3 + .22 * k); brush(c, (x0 - 140 * o, yy - 26 * o * (1 - .3 * k)), (x0 - 10, yy), 9, 551 + k, 0, 'yellow', .6)
    else:
        c.save(); c.translate(x0 + 105, y0 + 110); c.rotate(.04); box(c, -48, -58, 96, 116, 'paper', 6, 555); shape(c, blob(-6, -14, 22, 556, 7), 'yellow', 5, 557); brush(c, (-30, 36), (30, 36), 6, 558, 0, 'teal', .6); c.restore()
        brush(c, (x1 - 22, y0 + 200), (x1 - 22, y0 + 300), 12, 559, 0, 'ink', .9)
def drawer(c, t):
    """the broccoli drawer: bottom of the fridge, pulls out towards us"""
    x0, x1 = FRX - 82, FRX + 82; y1 = GY + 6; d = drawerout(t); h_ = 110; y0 = y1 - h_ + 30 * d
    flat(c, [(x0, y1 - h_), (x1, y1 - h_), (x1, y1), (x0, y1)], 'ink', .5)
    by = y0 + 10 - 12 * d
    if PLOP <= t < LIFT: present(c, FRX + 10, by + 20, -.08, .62)
    for k in range(6): shape(c, blob(x0 + 22 + 25 * k, by, 24, 560 + k, 7, 1, .8), 'teal', 5, 570 + k)
    shape(c, [(x0 - 8 * d, y0 + 4), (x1 + 8 * d, y0 + 4), (x1 + 12 * d, y1 + 20 * d), (x0 - 12 * d, y1 + 20 * d)], 'paper', 8, 580, None); flat(c, [(x0, y0 + 4), (x1, y0 + 4), (x1, y1), (x0, y1)], 'paper', .55)
    shape(c, blob(FRX - 30, (y0 + y1) / 2 + 12 * d, 18, 581, 7), 'teal', 4, 582); brush(c, (FRX - 30, (y0 + y1) / 2 + 12 * d + 10), (FRX - 30, (y0 + y1) / 2 + 12 * d + 34), 7, 583, 0, 'teal', .6)
    words(c, 'VEGGIES', FRX + 28, (y0 + y1) / 2 + 20 + 12 * d, 24, 'ink')
def fridgeopen(t):
    o = 0
    if 11.0 < t < SLAM + .1: o = max(o, key(t, [(11.0, 0), (11.15, 1), (SLAM - .1, 1), (SLAM, 0)]))
    if BROC - .3 < t < SHUT + .1: o = max(o, key(t, [(BROC - .25, 0), (BROC - .1, 1), (SHUT - .1, 1), (SHUT, 0)]))
    if t > DOPEN - .15: o = max(o, key(t, [(DOPEN - .15, 0), (DOPEN, 1)]))
    return o
def drawerout(t):
    d = 0
    if 11.1 < t < SLAM + .1: d = key(t, [(11.1, 0), (11.2, .6), (SLAM - .08, .6), (SLAM, 0)])
    if BROC - .1 < t < SHUT: d = key(t, [(BROC - .1, 0), (BROC + .1, 1), (SHUT - .15, 1), (SHUT - .05, 0)])
    if t > DOPEN + .1: d = key(t, [(DOPEN + .1, 0), (DOPEN + .3, 1)])
    return d
def cabinet(c, t):
    x0, x1 = CBX - 100, CBX + 100; y0, y1 = CTOP, GY + 20
    shape(c, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], 'navy', 11, 600, [(x0 + 120, y0 - 20), (x1 + 30, y0 - 20), (x1 + 30, y1 + 20), (x0 + 130, y1 + 20)])
    o = key(t, [(14.4, 0), (14.55, 1)])
    flat(c, [(x0 + 10, y0 + 14), (x1 - 10, y0 + 14), (x1 - 10, y0 + 300), (x0 + 10, y0 + 300)], 'ink' if o > .05 else 'navy')
    if o > .05:
        for k in range(2): brush(c, (x0 + 14, y0 + 110 + 100 * k), (x1 - 14, y0 + 110 + 100 * k), 7, 601 + k, 0, 'skin', .7)
        for d in (-1, 1):
            xe = CBX + d * 90; P = [(xe, y0 + 14), (xe + d * 120 * o, y0 - 10 * o), (xe + d * 120 * o, y0 + 320 * (1 + .06 * o)), (xe, y0 + 300)]; shape(c, P, 'navy', 9, 603 + d)
    else:
        for d in (-1, 1): line(c, [(CBX + d * 10, y0 + 20), (CBX + d * 88, y0 + 20), (CBX + d * 88, y0 + 296), (CBX + d * 10, y0 + 296), (CBX + d * 10, y0 + 20)], 6, 606 + d, 'ink', .6); c.arc(CBX + d * 26, y0 + 160, 8, 0, 7); c.set_source_rgb(*C['yellow']); c.fill()
    for d in (-1, 1): line(c, [(CBX + d * 10, y0 + 330), (CBX + d * 88, y0 + 330), (CBX + d * 88, y1 - 20), (CBX + d * 10, y1 - 20), (CBX + d * 10, y0 + 330)], 6, 608 + d, 'ink', .6)
def stool_state(t):
    if t < SLIP: return CBX, 0, 0
    u = clamp((t - SLIP) / .95); x = lerp(CBX, A2 + 60, 1 - (1 - u) ** 2); a = 0 if u < 1 else -ease((t - SLIP - .95) / .25) * 1.5
    return x, 0, a + 6 * (1 - (1 - u) ** 2) * (u < 1) * 0
def stool(c, t):
    x, _, a = stool_state(t); spin = (t - SLIP) * 9 if SLIP < t < SLIP + .95 else 0; c.save(); c.translate(x, GY + 26); c.rotate(a)
    shape(c, [(-70, -STH), (70, -STH), (64, -STH + 24), (-64, -STH + 24)], 'yellow', 9, 620)
    for d in (-1, 1): shape(c, [(d * 50 - 9, -STH + 20), (d * 50 + 9, -STH + 20), (d * 62 + 9, 0), (d * 62 - 9, 0)], 'yellow', 7, 621 + d)
    brush(c, (-55, -STH * .45), (55, -STH * .45), 8, 624, 0, 'ink', .7)
    if SLIP < t < SLIP + .95:
        for d in (-1, 1): c.arc(d * 62, -4, 10, spin, spin + 4); c.set_source_rgb(*C['ink']); c.set_line_width(4); c.stroke()
    c.restore()
LIDS = [(random.Random(k).uniform(1880, 2420), random.Random(k + 50).uniform(-.8, .8), k) for k in range(9)]
def lids(c, t):
    """plastic lids + boxes avalanche out of the cabinet and stay on the floor"""
    if t < 14.45: return
    for x1, a1, k in LIDS:
        t0 = 14.45 + .07 * k; e = t - t0
        if e < 0: continue
        x0 = CBX + random.Random(k + 9).uniform(-60, 60); y0 = CTOP + 80 + 40 * (k % 3); y1 = GY + 30 - 6 * (k % 3); d = .45
        if e < d: u = e / d; x = lerp(x0, x1, u); y = lerp(y0, y1, u * u) - 120 * math.sin(math.pi * u) * .5; a = a1 * 5 * u
        else: v = e - d; x = x1; y = y1 - (18 * math.sin(math.pi * v / .2) if v < .2 else 0); a = a1 * 5
        c.save(); c.translate(x, y); c.rotate(a); col = ('orange', 'yellow', 'teal', 'brick', 'paper')[k % 5]
        if k % 3 == 0: box(c, -38, -26, 76, 52, col, 6, 630 + k)
        else: c.save(); c.scale(1, .4); c.arc(0, 0, 44, 0, 7); c.restore(); c.set_source_rgb(*C[col]); c.fill_preserve(); c.set_source_rgb(*C['ink']); c.set_line_width(6); c.stroke()
        c.restore()
def colander(c, x, y, a=0.0):
    c.save(); c.translate(x, y); c.rotate(a); shape(c, [(-62, 0), (62, 0), (48, -50), (0, -64), (-48, -50)], 'orange', 8, 650)
    for k in range(4): c.arc(-30 + 20 * k, -26, 5, 0, 7); c.set_source_rgb(*C['ink']); c.fill()
    for d in (-1, 1): shape(c, [(d * 62, -6), (d * 84, -12), (d * 84, 0), (d * 62, 4)], 'orange', 6, 651 + d)
    c.restore()
def floors(c, t):
    flat(c, [(-600, BK), (3300, BK), (3300, 2600), (-600, 2600)], 'skin')
    for i in range(-30, 60):
        x = -600 + i * 90; brush(c, (x, BK), (x + (x - 1100) * .8, 2600), 5, 700 + i % 7, 0, 'ink', .25)
    brush(c, (-600, BK), (3300, BK), 14, 710, 0, 'ink', .8)
    flat(c, [(A2, BK + 4), (3300, BK + 4), (3300, 2600), (A2, 2600)], 'paper', .55)                  # kitchen tiles
    for i in range(int(A2), 3300, 110): brush(c, (i, BK), (i + (i - 2100) * .8, 2600), 5, 711, 0, 'ink', .3)
    for y in (BK + 60, BK + 150, BK + 280, BK + 470): brush(c, (A2, y), (3300, y), 5, 712, 0, 'ink', .3)
    shape(c, [(900, BK + 70), (1500, BK + 70), (1580, GY + 120), (820, GY + 120)], 'navy', 8, 713); line(c, [(900, BK + 100), (1500, BK + 100)], 5, 714, 'yellow', .6)   # living-room rug
    shape(c, [(-200, BK + 60), (700, BK + 60), (740, GY + 110), (-240, GY + 110)], 'brick', 8, 715)            # hall runner
    for x in (300, 1050): flat(c, [(x, BK + 4), (x + 200, BK + 4), (x - 80, 1800), (x - 360, 1800)], 'yellow', .18)
def arch(c, x, sd):
    shape(c, [(x - 44, CEIL + 40), (x + 44, CEIL + 40), (x + 44, BK + 10), (x - 44, BK + 10)], 'paper', 10, sd, [(x + 6, CEIL), (x + 60, CEIL), (x + 60, BK + 20), (x + 6, BK + 20)])
    box(c, x - 60, CEIL + 10, 120, 44, 'paper', 9, sd + 1); box(c, x - 58, BK - 30, 116, 40, 'paper', 8, sd + 2)
def ceiling(c):
    flat(c, [(-600, -600), (3300, -600), (3300, CEIL + 20), (-600, CEIL + 20)], 'ink'); brush(c, (-600, CEIL + 22), (3300, CEIL + 22), 12, 720, 0, 'yellow', .8)
    for x in (300, 1150, 2000, 2700):
        a = .03 * math.sin(time_[0] * 1.1 + x); c.save(); c.translate(x, CEIL + 20); c.rotate(a); brush(c, (0, 0), (0, 110), 7, 721, 0, 'ink', .9); shape(c, [(-24, 106), (24, 106), (66, 166), (-66, 166)], 'yellow', 9, 722); c.restore()
time_ = [0]

# ------------------------------------------------------------ the present: where it is at every moment
def pres(t):
    """returns (x, y, angle, scale, layer) or None if someone's hands draw it; layer: back / front / fridge"""
    if t < 1.25: return MOMX0 - 20, GY - 175 + 4 * math.sin(t * 20), 0, .8, 'front'
    if t < 1.8: u = ease((t - 1.25) / .55); return lerp(MOMX0 - 20, CLX + 20, u), lerp(GY - 175, BK - 52, u) - 60 * math.sin(math.pi * u), 0, .8, 'front'
    if t < 3.25: return CLX + 20, BK - 52, 0, .8, 'back'
    if t < SNATCH1: return None                                # the kid holds it up
    if t < 5.65: u = ease((t - SNATCH1) / .2); return lerp(CLX + 60, 700, u), lerp(BK - 230, GY - 330, u), 0, lerp(.66, .8, u), 'front'
    if t < PUSH - .1: return None                              # Mom carries it
    if t < PUSH + .45: u = ease((t - PUSH + .1) / .55); return lerp(TRX - 120, TRX - 30, u), lerp(GY - 300, BK - 300, u), .1 * u, lerp(.9, .8, u), 'tree'
    if t < POP: return TRX - 30, BK - 300, .1, .8, 'tree'
    if t < SNATCH2: return None                                # kid in the tree holds it
    if t < SNATCH2 + .15: u = ease((t - SNATCH2) / .15); return lerp(TRX - 40, 1160, u), lerp(BK - 290, GY - 330, u), 0, .8, 'front'
    if t < UP: return None                                     # Mom carries it
    if t < ONTOP: u = ease((t - UP) / (ONTOP - UP)); return lerp(2290, CBX - 30, u), lerp(GY - STH - 330, CTOP - 44, u) - 40 * math.sin(math.pi * u), 0, .8, 'front'
    if t < 15.2: x, y = CBX - 30, CTOP - 44; a = 0
    else: x, y = CBX - 30, CTOP - 44; a = 0
    if t < TUG: return x, y, a, .8, 'top'
    if t < SLIP: j = 8 * math.sin(t * 30); return x + j, y, .05 * math.sin(t * 26), .8, 'top'
    if t < 15.2: e = t - SLIP; j = 4 * math.exp(-e * 3) * math.sin(t * 30) + 70 * ease((t - 14.5) / .7); return x + j, y, .3 * ease((t - 14.6) / .6), .8, 'top'
    if t < BONK:                                               # slides off the top and drops on Mom's colander
        u = (t - 15.2) / (BONK - 15.2); return lerp(x + 70, MOMSIT + 10, u), lerp(y, GY - 440, u * u), lerp(.3, 1.6, u), .8, 'front'
    if t < PLOP:                                               # bounces off, arcs left into the open fridge drawer
        u = (t - BONK) / (PLOP - BONK); return lerp(MOMSIT + 10, FRX + 10, u), lerp(GY - 440, GY - 70, u) - 200 * math.sin(math.pi * u), lerp(1.6, 6.28, u), lerp(.8, .62, u), 'front'
    return None                                                # in the drawer (drawn by drawer())
def pres_in(t): return PLOP <= t < LIFT
MOMX0 = 600; MOMSIT = 2190

# ------------------------------------------------------------ cast
CARRY = ((.42, -.62), (.56, -.56))                         # side view, box held high in front of the face
SNEAK = ((.32, -.18), (.5, -.3))
def mom_x(t): return lin(t, [(0, 600), (2.25, 600), (3.15, 700), (4.9, 700), (5.3, 560), (5.65, 560), (PUSH - .1, 1020), (SNATCH2 + .15, 1020), (11.55, 2075), (UP, 2140), (SLIP, 2140), (DROP, 2140), (DROP + .2, MOMSIT)])
def mom(c, t):
    s = MS; x = mom_x(t); y = GY + 26; side = flip = False; st = step = lean = cr = br = 0; tilt = .02 * math.sin(t * 2.1); hands = ((-.12, .82), (.12, .82)); ey, mt, lk = 'open', 'flat', (0, .1); prop = None; legs = 0
    if t < 1.25: ey, mt, lk, br = 'angry', speak(t, 'shout', [(0, 1.15)]), (-.95, .1), -.5; hands = ((-.3, .1 + .03 * math.sin(t * 20)), (.22, .1 + .03 * math.sin(t * 20))); lean = -.08
    elif t < 1.95: ey, mt, lk = 'squint', 'flat', (-.95, .4); u = math.sin(math.pi * clamp((t - 1.25) / .7)); lean = -.22 * u; cr = .12 * u; hands = ((-.7 - .2 * u, .1 + .3 * u), (-.4 - .2 * u, .1 + .3 * u))
    elif t < 2.25: ey, mt, lk = 'happy', speak(t, 'smirk', [(1.75, 2.3)]), (0, 0); hands = ((-.3, .3), (.3, .3))
    elif t < 3.15: side = True; st = 24; step = t * 12; ey, mt = 'open', 'smirk'
    elif t < 3.4: ey, mt, lk = 'open', 'smirk', (.6, 0)
    elif t < 4.2: ey, mt, lk, br = 'shock', 'o', (-.95, .1), .6; hands = ((-.4, -.05), (.4, -.05)); y -= 30 * math.sin(math.pi * clamp((t - 3.4) / .3))
    elif t < 4.9: ey, mt, lk, br = 'angry', speak(t, 'shout', [(4.25, 4.85)]), (-.95, .1), -.4; hands = ((-.6, -.5), (.6, -.5))
    elif t < 5.3: side = flip = True; st = 24; step = t * 13; ey, mt = 'angry', 'flat'
    elif t < 5.65: ey, mt, lk, br = 'angry', 'frown', (-.95, .2), -.4; u = math.sin(math.pi * clamp((t - 5.3) / .35)); hands = (tuple(lerp(a, b, u) for a, b in zip((-.12, .8), (-.9, .2))), (.12, .8))
    elif t < PUSH - .1: side = True; st = 26; step = t * 13; ey, mt = 'angry', 'flat'; hands = CARRY; prop = 'carry'
    elif t < PUSH + .45: ey, mt, lk, br = 'squint', 'flat', (.95, 0), -.2; u = clamp((t - PUSH + .1) / .5); hands = ((.55 + .3 * u, -.4 + .1 * u), (.7 + .3 * u, -.36 + .1 * u)); lean = .1 * u
    elif t < POP: ey, mt, lk = 'happy', speak(t, 'smirk', [(7.6, 8.2)]), (0, 0); hands = ((-.3, .3), (.3, .3))
    elif t < SNATCH2 - .5: ey, mt, lk, br = 'shock', 'o', (.95, -.3), .6; hands = ((-.4, .0), (.4, .0))
    elif t < SNATCH2 - .05: ey, mt, lk, br = 'angry', speak(t, 'shout', [(9.35, 9.85)]), (.95, -.3), -.4; hands = ((-.6, -.5), (.6, -.5))
    elif t < SNATCH2 + .15: ey, mt, lk, br = 'angry', 'frown', (.95, -.2), -.4; hands = ((-.12, .8), reach(MOM, x, y, s, TRX - 60, BK - 300, False, False))
    elif t < 11.55: side = True; st = 28; step = t * 14; ey, mt = 'angry', 'flat'; hands = CARRY; prop = 'carry'
    elif t < UP: u = clamp((t - 11.55) / .15); side = True; st = 18; step = t * 10; y -= STH * u; hands = CARRY; prop = 'carry'
    elif t < ONTOP + .35: y -= STH; u = clamp((t - UP) / .35); hands = (reach(MOM, x, y, s, CBX - 90, CTOP - 30 - 20 * (1 - u), False, False, -1), reach(MOM, x, y, s, CBX + 30, CTOP - 30 - 20 * (1 - u), False, False)); ey, mt, lk = 'squint', 'flat', (0, -.9)
    elif t < HI - .1: y -= STH; ey, mt, lk = 'happy', speak(t, 'smirk', [(12.2, 12.85)]), (0, 0); hands = ((-.3, .3), (.3, .3))
    elif t < TUG: y -= STH; ey, mt, lk, br = 'shock', 'flat', (-.95, -.2), .6; hands = ((-.4, -.05), (.4, -.05)); tilt = -.05
    elif t < SLIP: y -= STH; ey, mt, lk, br = 'angry', speak(t, 'shout', [(13.65, 14.05)]), (-.6, -.6), -.4; hands = (reach(MOM, x, y, s, CBX - 80 + 8 * math.sin(t * 30), CTOP - 40, False, False, -1), reach(MOM, x, y, s, CBX + 10 + 8 * math.sin(t * 30), CTOP - 40, False, False)); lean = .05 * math.sin(t * 15)
    elif t < DROP:                                               # hangs from the top of the cabinet, legs kicking
        y -= STH - 10; ey, mt, lk, br = 'shock', speak(t, 'shout', [(SLIP + .1, DROP - .05)]), (0, .6), .6; hands = (reach(MOM, x, y, s, CBX - 70, CTOP + 4, False, False, -1), reach(MOM, x, y, s, CBX + 50, CTOP + 4, False, False)); step = t * 18; st = 22; legs = 6 * math.sin(t * 14)
    else:
        e = t - DROP; y += -(STH - 10) * (1 - ease(e / .2)) + 12 * math.exp(-e * 8) * (e > .2); cr = .62 * ease(e / .2); legs = 44 * ease(e / .2)
        hands = ((-.55, .45), (.55, .45))
        if t < BONK + .5: ey, mt, lk = ('closed' if t < 15.2 else 'shock'), 'o', (0, -.6); tilt = .12 * math.exp(-(t - BONK) * 5) * math.sin(t * 30) if t > BONK else 0
        elif t < BROC: ey, mt, lk = 'squint', 'frown', (-.95, -.1)
        elif t < SMIRK: ey, mt, lk = 'open', 'flat', (-.9, .3)
        elif t < 21.5: ey, mt, lk, br = 'squint', speak(t, 'smirk', [(20.55, 21.4)]), (-.9, .3), -.3
        elif t < 22.6: ey, mt, lk = 'happy', 'smirk', (-.8, .1); u = math.sin(math.pi * clamp((t - 22.15) / .45)); hands = ((-.55 - .5 * u, .45 - 1.0 * u), (.55, .45))
        elif t < DADS: ey, mt, lk, br = ('open' if t < LIFT else 'shock'), ('flat' if t < LIFT else 'o'), (-.95, .1), .5 * (t > LIFT)
        elif t < LEAVE: ey, mt, lk, br = 'angry', speak(t, 'shout', [(DADS, LEAVE)]), (-.95, -.1), -.4; hands = ((-.6, -.5), (.6, -.5))
        else: ey, mt, lk, br = 'squint', 'frown', (-.95, .2), -.2; hands = ((-.6, .1), (.6, .1))
    if prop == 'carry': prop = lambda q, tor: present_rel(q, tor, MOM)
    else: prop = None
    c.save(); flipx(c, x, flip); put(c, MOM, x, y, s, side=side, step=step, stride=st, lean=lean, tilt=tilt, hands=hands, cr=cr, legs=legs, prop=prop, hd=dict(eyes=ey, mth=mt) if side else dict(eyes=blink(t, ey, 7), mth=mt, look=lk, brow=br)); c.restore()
    if DROP - .1 <= t < DROP + .2: u = (t - DROP + .1) / .3; hx, hy = mom_head(t); colander(c, lerp(CBX + 20, hx, u), lerp(CTOP + 200, hy, u * u), 2.5 * (1 - u))
    if DROP + .2 <= t < 22.35: colander(c, *mom_head(t), 0)
def present_rel(q, tor, ch):
    """drawn in the carrier's body space (origin = torso top, side view): high in front of the face, between the hands"""
    q.save(); q.translate(ch['sh'] * .55 - 12 + .12 * tor, 26 - .66 * tor); q.scale(1.15, 1.15); present(q, 0, 0); q.restore()
def mom_head(t):
    hx, hy = head_at(MOM, MOMSIT, GY + 26, MS, .62); return hx, hy - 58
def son_x(t): return lin(t, [(0, 172), (1.0, 150), (2.4, 150), (2.92, CLX), (5.6, CLX), (6.0, 470), (6.9, 1110), (7.15, TRX + 10), (9.95, TRX + 10), (10.35, 1560), (10.95, 1745), (11.1, 1760), (11.8, FRX), (JUMP, FRX), (16.1, 1995), (17.4, 1995), (17.95, OVX - 40), (18.45, OVX - 40), (19.0, 2055), (20.9, 2055), (21.4, 2095)] + [(25.2, 2095), (26.4, 1800)])
def son_y(t):
    if t < 2.92: return GY + 30
    if t < 5.6: return BK + 6
    if t < 6.0: return lerp(BK + 6, GY + 30, ease((t - 5.6) / .4))
    if t < 6.9: return GY + 30
    if t < 7.15: return lerp(GY + 30, BK + 10, ease((t - 6.9) / .25))
    if t < 10.35: return BK + 10
    if t < 10.95: return lerp(BK + 10, GY + 30, ease((t - 10.35) / .6))
    if t < 11.1: return GY + 30
    if t < 11.8: u = (t - 11.1) / .7; return lerp(GY + 30, FTOP + 4, ease(u)) - 20 * abs(math.sin(u * 9))
    if t < JUMP: return FTOP + 4
    if t < 16.1: u = (t - JUMP) / .4; return lerp(FTOP + 4, GY + 30, u * u) - 120 * math.sin(math.pi * u) * (1 - u)
    return GY + 30
def son(c, t):
    s = KS; x = son_x(t); y = son_y(t); v = (son_x(t + .04) - son_x(t - .04)) / .08; side = abs(v) > 60; flip = v < -60; st = 24 if side else 0; step = t * 15; lean = cr = br = 0; tilt = .025 * math.sin(t * 2.2)
    hands = ((-.12, .8), (.12, .8)); ey, mt, lk = 'open', 'flat', (.7, -.1); prop = None; legs = 0
    if t < 1.0: x += 18; lean = .18; ey, mt, lk, br = 'open', 'smirk', (.95, -.1), .3; hands = ((-.12, .8), (.3, .3))
    elif t < 2.4: cr = .55 * ease((t - 1.0) / .2); ey, mt, lk = 'squint', 'smirk', (.95, 0)
    elif t < 2.95: side = True; st = 34; step = t * 18; lean = .2; hands = SNEAK; ey, mt = 'open', 'smirk'
    elif t < 3.3: ey, mt, lk = 'happy', 'smirk', (0, 0)
    elif t < SNATCH1: ey, mt, lk, br = ('happy', speak(t, 'smirk', [(3.4, 4.15)]), (.6, -.2), .3) if t < 4.3 else ('open', 'smirk', (.8, -.1), .3); hands = ((-.12, .8), (.5, -.65 + .1 * math.sin(t * 14))) if t < 4.3 else ((-.12, .8), (.12, .8)); prop = 'hold'
    elif t < 6.0: ey, mt, lk = 'squint', 'smirk', (.9, .1)
    elif t < 6.9: side = True; st = 20; step = t * 20; lean = .22; hands = SNEAK; ey, mt = 'squint', 'smirk'
    elif t < 9.95: ey, mt, lk = 'open', 'smirk', (-.6, 0)
    elif t < 11.1: side = True; st = 20; step = t * 20; lean = .22; hands = SNEAK; ey, mt = 'squint', 'smirk'
    elif t < 11.8: side = True; st = 26; step = t * 16; hands = ((.3, -.6 + .2 * math.sin(t * 16)), (.4, -.5 - .2 * math.sin(t * 16))); lean = .1; ey, mt = 'squint', 'teeth'
    elif t < JUMP:
        cr = .38; legs = 10
        if t < HI - .1: ey, mt, lk = 'open', 'smirk', (.9, .2)
        elif t < TUG: ey, mt, lk = 'happy', speak(t, 'smirk', [(13.0, 13.45)]), (.6, 0); hands = ((-.12, .8), (.5, -.65 + .1 * math.sin(t * 14)))
        elif t < SLIP: ey, mt, lk, br = 'angry', speak(t, 'shout', [(13.65, 14.05)]), (.9, -.4), -.4; hands = ((-.12, .8), reach(SON, x, y, s, CBX - 120 + 8 * math.sin(t * 30), CTOP - 40, False, False, 1, cr))
        else: ey, mt, lk, br = 'shock', 'o', (.9, .4), .6; hands = ((-.4, -.1), (.4, -.1))
    elif t < 16.1: side = True; st = 30; step = 2; ey, mt = 'shock', 'shout'; hands = ((.3, -.7), (.5, -.6))
    elif t < 17.4:
        e = t - 16.1; cr = .2 * math.exp(-e * 7); ey, mt, br = 'shock', speak(t, 'o', [(16.4, 17.35)]), .5; lk = (-.9, .1) if t < 16.6 else (.9, .1) if t < 16.95 else (-.9, -.4); hands = ((-.5, .0), (.5, .0))
    elif t < 17.95: pass
    elif t < 18.45: cr = .3 * math.sin(math.pi * clamp((t - 17.95) / .5)); lean = .15 * math.sin(math.pi * clamp((t - 17.95) / .5)); ey, mt, lk = 'squint', 'flat', (.9, .5)
    elif t < 19.0: pass
    elif t < BROC: ey, mt, lk = 'open', 'flat', (-.9, .5); hands = ((-.12, .8), reach(SON, x, y, s, FRX + 80, GY - 260, False, False))
    elif t < SHUT: ey, mt, lk, br = 'squint', speak(t, 'frown', [(19.35, 20.2)]), (-.8, .9), .3; cr = .2; lean = -.22; hands = (reach(SON, x, y, s, FRX + 20, GY - 30, False, False, -1, .2), (.3, .1))
    elif t < 20.9: ey, mt, lk = 'open', 'flat', (.9, .3); hands = ((-.12, .8), (.2, .5))
    elif t < 21.4: pass
    else:
        cr = .45 * ease((t - 21.4) / .2) if t < 25.2 else .45 * (1 - ease((t - 25.2) / .2)); legs = 26 if t < 25.2 else 0; tilt = .12 * ease((t - 21.5) / .3) if t < 22.6 else .04
        if t < 22.6: ey, mt, lk = 'closed' if t > 21.55 else 'open', speak(t, 'frown', [(21.6, 22.4)]), (.9, .2)
        elif t < LIFT: ey, mt, lk = 'open', 'flat', (-.9, -.1)
        elif t < DADS: ey, mt, lk, br = 'shock', 'o', (-.95, -.3), .6
        elif t < LEAVE: ey, mt, lk, br = 'angry', speak(t, 'shout', [(DADS, LEAVE)]), (-.95, -.2), -.4; hands = ((-.6, -.5), (.6, -.5))
        elif t < 25.2: ey, mt, lk = 'squint', 'smirk', (-.95, 0)
    if t > 25.4: side = flip = True; st = 20; step = t * 20; lean = .22; hands = SNEAK; ey, mt = 'squint', 'smirk'
    hold = prop == 'hold'
    c.save(); flipx(c, x, flip); put(c, SON, x, y, s, shadow=y > GY, side=side, step=step, stride=st, lean=lean, tilt=tilt, hands=hands, cr=cr, legs=legs, hd=dict(eyes=ey, mth=mt) if side else dict(eyes=blink(t, ey, 44), mth=mt, look=lk, brow=br)); c.restore()
    if hold: hx, hy = hand_at(SON, x, y, s, hands, False, False, 1); present(c, hx + 10, hy - 50, .1 * math.sin(t * 14) if t < 4.3 else 0, .66)
    if t > 22.4 and t < 25.2: hx, hy = head_at(SON, x, y, s, cr); colander(c, hx - 10 * tilt, hy - 50, tilt)
def tree_head(c, t):
    """the kid's head + the present poking out of the tree"""
    if not POP <= t < SNATCH2 + .2: return
    u = back(clamp((t - POP) / .3)); x, y = TRX + 40, BK - 330 + 60 * (1 - u); R = SON['R'] * KS
    if t > SNATCH2: present_y = None
    c.save(); c.translate(x, y); c.rotate(.12); head(c, SON, R, eyes=blink(t, 'happy' if t < 9.3 else 'open', 3), mth=speak(t, 'smirk', [(8.5, 9.25)]), look=(-.8, 0), brow=.3, w=R * .085); c.restore()
    line(c, [(x - 70, y - 60), (x - 20, y - 90), (x + 30, y - 70), (x + 70, y - 96)], 9, 480, 'yellow', .6)          # tinsel in his hair
    if t < SNATCH2: present(c, x - 90, y + 40, -.15 + .08 * math.sin(t * 12), .66)
    for k in range(4): a = k * 1.6; shape(c, [(x - 90 + 60 * k, y + 70), (x - 60 + 60 * k, y + 40), (x - 30 + 60 * k, y + 76)], 'teal', 6, 481 + k)
def dad_x(t): return lin(t, [(DADIN, 1250), (22.75, 1700), (LEAVE, 1700), (26.4, 1330)])
def dad(c, t):
    if t < DADIN: return
    s = DS; x = dad_x(t); y = GY + 24; side = flip = False; st = step = lean = cr = br = 0; tilt = .02 * math.sin(t * 2); hands = ((-.12, .82), (.12, .82)); ey, mt, lk = 'open', 'smirk', (.6, .1); prop = None
    if t < 22.75: side = True; st = 26; step = t * 12; ey, mt = 'happy', 'o'; tilt = .04 * math.sin(t * 6)
    elif t < DOPEN + .1: ey, mt, lk = 'open', 'smirk', (.9, .2); u = clamp((t - 22.75) / .25); hands = ((-.12, .82), tuple(lerp(a, b, u) for a, b in zip((.12, .82), reach(DAD, x, y, s, FRX - 80, GY - 230, False, False))))
    elif t < LIFT: ey, mt, lk = 'open', 'smirk', (.9, .8); u = clamp((t - DOPEN - .1) / .3); cr = .25 * u; lean = .2 * u; hands = ((-.12, .82), reach(DAD, x, y, s, FRX - 20, GY - 70, False, False, 1, cr))
    elif t < DADS: u = ease((t - LIFT) / .3); cr = .25 * (1 - u); lean = .2 * (1 - u); ey, mt, lk, br = 'happy' if t > LIFT + .3 else 'open', speak(t, 'smirk', [(23.4, 24.3)]), (.3, -.6), .5; hands = ((-.5, -.55 * u + .3 * (1 - u)), (.5, -.55 * u + .3 * (1 - u))); prop = 'up'
    elif t < LEAVE: ey, mt, lk, br = 'open', 'flat', (.95, -.1), .2; hands = ((-.5, -.55), (.5, -.55)); prop = 'up'
    else: side = flip = True; st = 26; step = t * 12; ey, mt = 'happy', 'smirk'; hands = CARRY; prop = 'carry'
    pp = (lambda q, tor: present_rel(q, tor, DAD)) if prop == 'carry' else None
    c.save(); flipx(c, x, flip); put(c, DAD, x, y, s, side=side, step=step, stride=st, lean=lean, tilt=tilt, hands=hands, cr=cr, prop=pp, hd=dict(eyes=ey, mth=mt) if side else dict(eyes=blink(t, ey, 3), mth=mt, look=lk, brow=br)); c.restore()
    if prop == 'up': hx, hy = head_at(DAD, x, y, s, cr, lean); u = ease((t - LIFT) / .3); present(c, lerp(FRX - 10, hx, u), lerp(GY - 80, hy - 170, u), 0, lerp(.62, .82, u))

# ------------------------------------------------------------ camera + frame
def fg(c, cx, z):
    """dark silhouettes near the lens: banister post, a houseplant, a dining chair, a hanging dish towel"""
    for x, k in ((-80, 0), (640, 1), (1350, 2), (2260, 3), (2900, 1)):
        px = 540 + (x - cx) * 1.45 * z
        if -500 < px < 1600:
            if k == 0: shape(c, [(px - 22, 1930), (px - 22, 1640), (px + 22, 1640), (px + 22, 1930)], 'ink', 0, 830); c.arc(px, 1630, 36, 0, 7); c.set_source_rgb(*C['ink']); c.fill()
            elif k == 1:
                for j in range(8): a = -2.8 + j * .36; c.save(); c.translate(px, 1960); c.rotate(a); shape(c, [(20, -14), (150, -34), (270, 6), (150, 30), (20, 14)], 'ink', 0, 832 + j); c.restore()
            elif k == 2: shape(c, [(px - 90, 1930), (px - 80, 1700), (px - 50, 1700), (px - 50, 1780), (px + 80, 1780), (px + 90, 1930)], 'ink', 0, 840)
            else: shape(c, [(px - 70, 1930), (px - 60, 1740), (px + 60, 1740), (px + 70, 1930)], 'ink', 0, 841); brush(c, (px - 100, 1740), (px + 100, 1740), 20, 842, 0, 'ink', .9)
CAMX = [(0, 420), (2.2, 430), (3.3, 470), (4.9, 500), (5.6, 600), (PUSH, 1040), (SNATCH2, 1070), (11.6, 1950), (13.0, 2000), (15.0, 2030), (16.3, 2000), (18.1, 2190), (19.2, 2000), (20.6, 2010), (21.6, 1930), (23.0, 1960), (25.0, 1950), (T, 1760)]
CAMZ = [(0, 1.16), (2.2, 1.12), (3.6, 1.2), (4.9, 1.16), (5.6, 1.1), (PUSH, 1.14), (9.0, 1.2), (SNATCH2, 1.14), (11.6, 1.06), (13.0, 1.14), (14.2, 1.08), (15.8, 1.06), (17.2, 1.12), (19.2, 1.18), (20.6, 1.22), (22.0, 1.12), (24.4, 1.16), (T, 1.1)]
SUBS = [(0, 1.2, '"Don\'t PEEK!!"', 144), (1.75, 2.3, '"...perfect."', 80), (2.45, 2.95, '*tiptoe tiptoe*', 66), (3.4, 4.2, '"Found it!"', 104), (4.25, 4.9, '"HOW?!"', 130),
        (6.0, 6.9, '*tiptoe tiptoe*', 66), (7.6, 8.2, '"There."', 86), (8.5, 9.3, '"Found it AGAIN!"', 100), (9.35, 9.9, '"HOW?!?"', 136), (10.3, 11.0, '*tiptoe tiptoe*', 66),
        (12.2, 12.85, '"TOO HIGH."', 100), (13.0, 13.5, '"Hi."', 80), (13.62, 14.05, '"MINE!!"', 136), (SLIP + .05, DROP - .05, '"WHOA WHOA!!"', 136), (BONK, 15.75, '*BONK!*', 130), (PLOP - .02, 16.1, '*plop.*', 70),
        (16.4, 17.35, '"...where\'d it GO?"', 92), (19.35, 20.2, '"Ew. BROCCOLI."', 98), (20.55, 21.4, '"...PERFECT."', 96), (21.6, 22.4, '"...you win."', 72), (22.45, 22.9, '*whistle*', 62),
        (23.4, 24.3, '"Ooh! For ME?"', 104), (DADS, LEAVE, '"DAD!!"', 150), (25.5, T, '*tiptoe tiptoe*', 66)]
def fast(t):
    if 2.45 < t < 2.95 or 6.0 < t < 6.9 or 10.3 < t < 11.0 or 25.5 < t: return .6
    if SLIP < t < SLIP + .9 or 15.2 < t < 16.1: return 1.0
    return 0
def SM(fn, c, t): M.smooth(sys.modules[__name__], fn, c, t)
def draw_subs(c, t):
    for a, b, st, sz in SUBS:
        if a <= t < b: sub(c, st, 1490, sz, clamp((t - a) / .16) * .6 + .4)
def render(f): return M.frame(lambda t, grain: render_t(t, grain, False), f / FPS, FPS, fast, draw_subs)
def render_t(t, grain=True, subs=True):
    ink.BOIL[0] = int(t * 2); time_[0] = t; s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
    cx, z = spline(t, CAMX), spline(t, CAMZ); cy = 925 + 60 * (z - 1); hw = 540 / z + 80; vis = lambda a, b: b > cx - hw and a < cx + hw
    q = sum(a * math.exp(-(t - t0) * 6) for t0, a in ((0, .4), (4.25, .3), (SLIP, .5), (DROP + .2, .8), (BONK, .7), (SLAM, .6), (SHUT, .4), (DADS, .5)) if t > t0)
    c.save(); c.translate(540 + 8 * q * math.sin(t * 47), 960 + 8 * q * math.sin(t * 39 + 1)); c.scale(z, z); c.translate(-cx, -cy)
    A, B, K = vis(-600, A1), vis(A1, A2), vis(A2, 3300)
    ceiling(c)
    if A: hall(c, t)
    if B: living(c, t)
    if K: kitchen(c, t)
    floors(c, t); arch(c, A1, 730); arch(c, A2, 740)
    if A:
        p = pres(t)
        if p and p[4] == 'back': present(c, p[0], p[1], p[2], p[3])
        if (2.92 <= t < 6.0): SM(son, c, t)
        closet_door(c, t)
    if B:
        if 6.9 <= t < 10.35: SM(son, c, t)
        tree(c, t); p = pres(t)
        if p and p[4] == 'tree': present(c, p[0], p[1], p[2], p[3])
        tree_head(c, t)
    if K: fridge(c, t); cabinet(c, t)
    p = pres(t)
    if p and p[4] == 'top': present(c, p[0], p[1], p[2], p[3])
    if K: lids(c, t)
    stool(c, t)
    if A: coatrack(c, t) if t >= 2.4 else None
    if t < 2.92: SM(son, c, t)
    if A and t < 2.4: coatrack(c, t)
    SM(dad, c, t); SM(mom, c, t)
    if not (2.92 <= t < 6.0 or 6.9 <= t < 10.35) and t >= 2.92: SM(son, c, t)
    if p and p[4] == 'front': present(c, p[0], p[1], p[2], p[3])
    rings(c, t, BONK, MOMSIT, GY - 440, .4); rings(c, t, SLAM, FRX, GY - 300, .4); rings(c, t, DROP + .2, MOMSIT, GY - 100, .4)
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
