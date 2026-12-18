"""INK one-shot: "SANTA WON'T NOTICE" (ink_cookies). ONE continuous take through a dark house on Christmas Eve:
staircase (left) -> hallway -> living room with the cookies for Santa, the tree and the fireplace (right).
The camera follows the kid's flashlight beam, Dad's beam, the shout, the cat, the falling tree and one rolling ornament. What falls stays fallen."""
import sys, subprocess
from ink import *
import ink
from ink_whisper import key, pick, spline, words
from ink_cocoa import put, blob
from ink_airport import lin, flipx, cat_head
NAME = 'ink_cookies'; FPS = 24; T = 24.6; N = int(T * FPS)
WALL = 1180; GY = 1275; KS, MS, DS = .64, .66, .70
SB = 150; SW, SH, NS = 70, 58, 8                    # staircase: bottom at x = SB, steps go up to the left
PIL = 880; SWX, SWY = 815, 990                      # doorway pillar + light switch
TB = 1550; TBY = 1100                               # side table with Santa's plate
TX = 1760                                           # tree base
MX0, MX1, MTOP = 1940, 2140, 905                    # fireplace mantel
CLK = 20.0                                          # Mom switches the light on
def lit(t): return key(t, [(CLK, 0), (CLK + .15, 1)])
def speak(t, mt, spans, r=7):
    for a, b in spans:
        if a < t < b and int(t * r) % 2: return 'o'
    return mt
def blink(t, ey, o=0): return 'closed' if ey == 'open' and int(t * 24 + o) % 78 < 3 else ey

def stair_y(x):
    u = (SB - x) / SW
    if u <= 0: return GY
    n = math.floor(u); return GY - SH * min(NS, n + ease(clamp((u - n) / .3)))

def hand_w(ch, x, y, s, hands, side=False, e=1, lean=0, cr=0, step=0, stride=0):
    """world position of a hand (e = -1 left, 1 right)"""
    k = .55 if side else 1; lg = ch['leg'] * (1 - cr) - abs(math.sin(step)) * stride * .12; tor = ch['tor']; ty = -lg - tor; h = hands[0 if e < 0 else 1]
    hx = e * (ch['sh'] * k - 12) + h[0] * tor; hy = ty + 26 + h[1] * tor; px, py = hx, hy + lg; ca, sa = math.cos(lean), math.sin(lean)
    return x + s * (px * ca - py * sa), y + s * (px * sa + py * ca - lg)

# ------------------------------------------------------------ set
def walls(c, t, vis):
    flat(c, [(-1400, -800), (PIL, -800), (PIL, WALL), (-1400, WALL)], 'skin'); flat(c, [(-1400, 1010), (PIL, 1010), (PIL, WALL), (-1400, WALL)], 'brick')
    brush(c, (-1400, 1010), (PIL, 1010), 10, 601, 0, 'ink', .8)
    flat(c, [(PIL, -800), (2700, -800), (2700, WALL), (PIL, WALL)], 'teal')
    for k in range(14): x = PIL + 40 + 130 * k; flat(c, [(x, -800), (x + 34, -800), (x + 34, WALL), (x, WALL)], 'paper', .07)
    # upstairs: the landing and the kid's open door
    if vis(-1400, -200):
        top = GY - SH * NS; flat(c, [(-1400, top), (SB - SW * NS, top), (SB - SW * NS, top + 40), (-1400, top + 40)], 'brick')
        box(c, -900, top - 400, 230, 400, 'navy', 11, 602); flat(c, [(-880, top - 380), (-690, top - 380), (-690, top), (-880, top)], 'yellow', .25); box(c, -1000, top - 130, 70, 130, 'paper', 7, 603)
        for k, (x, y) in enumerate(((-560, 560), (-330, 690), (-100, 820))): box(c, x, y, 120, 150, ('orange', 'yellow', 'teal')[k], 9, 604 + k); flat(c, [(x + 22, y + 120), (x + 60, y + 50), (x + 98, y + 120)], 'navy')
    if vis(200, PIL):
        window(c, 380, 560, 220, 330, t * 2.4, 'navy'); c.arc(540, 640, 36, 0, 7); c.set_source_rgb(*C['paper']); c.fill()
        c.arc(745, 690, 62, 0, 7); c.set_source_rgb(*C['ink']); c.fill(); c.arc(745, 690, 50, 0, 7); c.set_source_rgb(*C['paper']); c.fill()
        brush(c, (745, 690), (745, 652), 7, 610); brush(c, (745, 690), (772, 700), 7, 611)        # two o'clock
        for x in (250, 310): brush(c, (x, 880), (x, 915), 8, int(x)); shape(c, [(x - 30, 915), (x + 30, 915), (x + 36, 1040), (x - 36, 1040)], 'orange' if x == 250 else 'navy', 8, int(x) + 1)
    shape(c, [(PIL - 22, -800), (PIL + 26, -800), (PIL + 26, WALL), (PIL - 22, WALL)], 'paper', 10, 612)
    box(c, SWX - 22, SWY - 34, 44, 68, 'paper', 7, 613); on = lit(t) > .5; brush(c, (SWX, SWY + (8 if on else -8)), (SWX, SWY + (-10 if on else 10)), 9, 614)
    if vis(900, 2700):
        window(c, 1050, 470, 210, 540, t * 2.4, 'navy'); c.arc(1200, 560, 40, 0, 7); c.set_source_rgb(*C['paper']); c.fill()
        box(c, 1370, 640, 130, 170, 'yellow', 10, 615); flat(c, [(1392, 786), (1436, 690), (1480, 786)], 'teal')
        for k in range(18):                                                         # garland
            x = PIL + 60 + 95 * k; brush(c, (x, 430 + 22 * math.sin(k * 1.3)), (x + 95, 430 + 22 * math.sin(k * 1.3 + 1.3)), 15, 620 + k, 0, 'navy', .8)
    if vis(MX0 - 60, MX1 + 60): fireplace(c, t)

def fireplace(c, t):
    box(c, MX0 + 10, MTOP + 30, MX1 - MX0 - 20, WALL - MTOP - 30, 'brick', 12, 630)
    for j in range(5): brush(c, (MX0 + 14, MTOP + 80 + 55 * j), (MX1 - 14, MTOP + 80 + 55 * j), 4, 631 + j, 0, 'ink', .6)
    box(c, MX0 + 50, 1040, MX1 - MX0 - 100, WALL - 1040, 'ink', 10, 636)
    f = .5 + .5 * math.sin(t * 7) * math.sin(t * 3.1)                       # embers
    for k in range(5): shape(c, blob(MX0 + 75 + 25 * k, WALL - 22, 20 + 4 * f, k, 7), 'orange' if k % 2 else 'brick', 5, 637 + k)
    shape(c, [(MX0 - 20, MTOP), (MX1 + 20, MTOP), (MX1 + 20, MTOP + 32), (MX0 - 20, MTOP + 32)], 'paper', 10, 642)
    for k, (x, col) in enumerate(((MX0 + 30, 'brick'), (MX0 + 100, 'paper'), (MX1 - 40, 'yellow'))):
        shape(c, [(x - 20, MTOP + 32), (x + 20, MTOP + 32), (x + 20, MTOP + 120), (x + 40, MTOP + 140), (x + 34, MTOP + 168), (x - 20, MTOP + 160)], col, 7, 643 + k); flat(c, [(x - 22, MTOP + 32), (x + 22, MTOP + 32), (x + 22, MTOP + 52), (x - 22, MTOP + 52)], 'paper')

def floor_(c, cx, hw):
    fl = lambda x: cx + (x - cx) * 2.4
    flat(c, [(-1400, WALL), (2700, WALL), (2700, 2700), (-1400, 2700)], 'brick')
    for k in range(-14, 30):
        x = -1400 + 140 * k
        if cx - hw - 900 < x < cx + hw + 900: brush(c, (x, WALL), (fl(x), 2180), 5, 650 + k, 0, 'ink', .35)
    shape(c, blob(1650, 1385, 330, 7, 12, 1, .16), 'orange', 8, 660); shape(c, blob(1650, 1385, 250, 8, 12, 1, .12), 'yellow', 6, 661)
    brush(c, (cx - hw, WALL), (cx + hw, WALL), 13, 662, 0, 'ink', .9)

def staircase(c, t):
    P = [(SB + 30, GY)]
    for i in range(NS): P += [(SB - SW * i, GY - SH * (i + 1)), (SB - SW * (i + 1), GY - SH * (i + 1))]
    P += [(SB - SW * NS - 600, GY - SH * NS), (SB - SW * NS - 600, GY + 40), (SB + 30, GY + 40)]
    shape(c, P, 'navy', 11, 670)
    for i in range(NS):
        x0, x1, y = SB - SW * (i + 1), SB - SW * i, GY - SH * (i + 1); flat(c, [(x0, y), (x1 + 4, y), (x1 + 4, y + 14), (x0, y + 14)], 'orange')
        brush(c, (x0 + 35, y), (x0 + 35, y - 150), 8, 675 + i, 0, 'paper', .8)
    brush(c, (SB + 10, GY - 160), (SB - SW * NS + 10, GY - SH * NS - 150), 16, 690, 0, 'ink', .9); brush(c, (SB + 10, GY + 4), (SB + 10, GY - 190), 22, 691, 0, 'ink', .9)
    if 2.45 < t < 3.4:                                                      # creak
        for k in range(3): a = (t * 9 + k) % 1; brush(c, (SB - 30 + 40 * k - 20, GY - SH - 30 - 50 * a), (SB - 30 + 40 * k + 10, GY - SH - 50 - 50 * a), 5, 692 + k, .1, 'paper')

def table(c, t):
    brush(c, (TB, TBY + 10), (TB, GY), 18, 700, 0, 'ink', .9); shape(c, [(TB - 60, GY), (TB + 60, GY), (TB + 40, GY - 16), (TB - 40, GY - 16)], 'ink', 6, 701)
    shape(c, [(TB - 80, TBY - 6), (TB + 80, TBY - 6), (TB + 72, TBY + 16), (TB - 72, TBY + 16)], 'brick', 9, 702)
def cookie(c, x, y, r=17, bite=0, sd=0):
    P = blob(x, y, r, sd, 9, 1, .62)
    if bite: P = [(a, b) for a, b in P if not (a > x + r * .25 and b < y)] + [(x + r * .3, y - r * .1)]
    shape(c, P, 'skin', 5, 710 + sd)
    for k in range(3): r_ = random.Random(sd * 9 + k); c.arc(x + r_.uniform(-.5, .5) * r, y + r_.uniform(-.25, .25) * r, 3, 0, 7); c.set_source_rgb(*C['ink']); c.fill()
def plate(c, x, y, n, t, bite=0, s=1):
    c.save(); c.translate(x, y); c.scale(s, s); shape(c, blob(0, 0, 62, 3, 12, 1, .22), 'paper', 7, 715); shape(c, blob(0, -2, 42, 4, 12, 1, .16), 'paper', 4, 716)
    for k in range(n): cookie(c, -26 + 26 * k, -10 - 4 * (k % 2), 17, bite if k == n - 1 else 0, k)
    c.restore()
def cookies_left(t): return 3 - (t > 11.0) - (t > 11.4) - (t > 11.85)
def santa_plate(c, t):
    plate(c, TB - 10, TBY - 10, cookies_left(t), t, 10.1 < t < 11.0)
    if t > 11.0: [(c.arc(TB - 70 + 13 * k, TBY - 12 + 4 * (k % 3), 3, 0, 7), c.set_source_rgb(*C['skin']), c.fill()) for k in range(9)]
    gx = TB + 55; full = 1 - key(t, [(11.85, 0), (12.05, 1)]) * .8
    shape(c, [(gx - 16, TBY - 8), (gx - 20, TBY - 70), (gx + 20, TBY - 70), (gx + 16, TBY - 8)], 'paper', 6, 720); flat(c, [(gx - 15, TBY - 10), (gx - 18, TBY - 10 - 54 * full), (gx + 18, TBY - 10 - 54 * full), (gx + 15, TBY - 10)], 'paper'); brush(c, (gx + 6, TBY - 60), (gx + 6, TBY - 20), 4, 721, 0, 'teal')
    if t < 16.0: note(c, TB - 60, TBY - 12, t, -.12)
def note(c, x, y, t, a=0, s=1):
    c.save(); c.translate(x, y); c.rotate(a); c.scale(s, s); shape(c, [(-46, 0), (-40, -56), (46, -60), (44, -2)], 'yellow', 6, 725)
    if t < 12.5: words(c, 'FOR', 0, -34, 20, 'ink'); words(c, 'SANTA', 0, -10, 20, 'brick')
    else:
        u = clamp((t - 12.1) / .4); words(c, 'THANKS!', 0, -34, 18, 'ink'); words(c, '-SANTA', 0, -10, 18, 'brick')
    c.restore()
def duck_toy(c, t):
    x, y = 830, GY + 30; sq = .45 * math.exp(-max(0, t - 5.0) * 7) * (t > 5.0); c.save(); c.translate(x, y); c.scale(1 + sq * .6, 1 - sq)
    shape(c, [(-34, 0), (-38, -26), (-14, -30), (22, -30), (34, -14), (26, 0)], 'yellow', 7, 730); shape(c, blob(16, -44, 17, 2, 8), 'yellow', 7, 731); shape(c, [(30, -48), (46, -44), (30, -38)], 'orange', 5, 732)
    c.arc(20, -48, 4, 0, 7); c.set_source_rgb(*C['ink']); c.fill(); c.restore()

# ---- the tree (falls to the right at 18.05 and leans on the mantel)
def tree_a(t):
    if t < 17.8: return 0
    if t < 18.05: return .07 * math.sin((t - 17.8) * 30) * (1 - (t - 17.8) * 2) - .03
    u = clamp((t - 18.05) / .42); a = 1.04 * u * u
    if u >= 1: e = t - 18.47; a = 1.04 - .06 * abs(math.sin(e * 14)) * math.exp(-e * 6)
    return a
ORN = [(-120, -110, 'orange'), (90, -130, 'yellow'), (-40, -180, 'brick'), (60, -250, 'orange'), (-80, -265, 'yellow'), (20, -340, 'brick'), (-50, -390, 'orange'), (40, -440, 'yellow')]
BULB = [(-150 + 300 * u + 0, -95 - 30 * u) for u in (0, .2, .4, .6, .8, 1)] + [(-110 + 220 * u, -215 - 30 * u) for u in (0, .25, .5, .75, 1)] + [(-75 + 150 * u, -320 - 20 * u) for u in (0, .33, .66, 1)]
def tree(c, t):
    a = tree_a(t); on = t > 18.45; c.save(); c.translate(TX, GY + 4); c.rotate(a)
    shape(c, [(-55, 0), (55, 0), (45, -70), (-45, -70)], 'brick', 10, 740); brush(c, (0, -66), (0, -110), 24, 741, 0, 'ink', .9)
    for k, (w_, y0, y1) in enumerate(((195, -80, -260), (160, -190, -360), (125, -300, -450), (85, -400, -530))):
        shape(c, [(-w_, y0), (-w_ * .55, y0 - 22), (0, y1), (w_ * .55, y0 - 22), (w_, y0), (0, y0 + 14)], 'teal', 10, 742 + k, [(10, y1 - 30), (w_ + 40, y1 - 30), (w_ + 40, y0 + 20), (10, y0 + 20)])
    for i, (x, y, col) in enumerate(ORN):
        if i == 0 and t > 18.5: continue                                   # that one rolls away
        c.arc(x, y, 15, 0, 7); c.set_source_rgb(*C['ink']); c.fill(); c.arc(x, y, 10, 0, 7); c.set_source_rgb(*C[col]); c.fill()
    for i, (x, y) in enumerate(BULB):
        col = ('yellow', 'orange', 'paper', 'brick')[(i + int(t * 4)) % 4] if on else 'navy'
        if on: c.arc(x, y, 20, 0, 7); c.set_source_rgba(*C['yellow'], .25); c.fill()
        c.arc(x, y, 7, 0, 7); c.set_source_rgb(*C[col]); c.fill()
    s = 1 + .08 * math.sin(t * 5) * on; P = [(0 + s * 44 * (1 if k % 2 == 0 else .45) * math.sin(k * math.pi / 5), -560 - s * 44 * (1 if k % 2 == 0 else .45) * math.cos(k * math.pi / 5)) for k in range(10)]; shape(c, P, 'yellow', 8, 750)
    c.restore()
def tree_pt(t, x, y): a = tree_a(t); return TX + x * math.cos(a) - y * math.sin(a), GY + 4 + x * math.sin(a) + y * math.cos(a)
def ornament(c, t):
    if t < 18.5: return
    u = clamp((t - 18.5) / 1.5); x0, y0 = tree_pt(18.5, *ORN[0][:2]); x = lerp(x0, 975, 1 - (1 - u) ** 2); g = GY - 22 + 10; y = lerp(y0, g, clamp((t - 18.5) / .25) ** 2) - (30 * abs(math.sin((t - 18.75) * 9)) * math.exp(-(t - 18.75) * 5) if t > 18.75 else 0)
    if t > 20.0: y -= 6 * abs(math.sin((t - 20) * 12)) * math.exp(-(t - 20) * 6)
    c.save(); c.translate(x, y); c.rotate(-x / 15); c.arc(0, 0, 17, 0, 7); c.set_source_rgb(*C['ink']); c.fill(); c.arc(0, 0, 12, 0, 7); c.set_source_rgb(*C['orange']); c.fill(); flat(c, [(-5, -14), (5, -14), (5, -21), (-5, -21)], 'yellow'); brush(c, (-6, -4), (-1, -8), 4, 755, 0, 'paper'); c.restore()
def dropped(c, t):
    """things that fell stay fallen: the note Dad dropped, ornaments shaken off the tree"""
    if t > 17.0:
        u = clamp((t - 17.0) / .8); x = lerp(1470, 1395, u) + 30 * math.sin(u * 9); y = lerp(GY - 210, GY + 20, u); note(c, x, y, 20, .5 * math.sin(u * 7) * (1 - u) + .2 * u, .9)
    for k, (dx, col) in enumerate(((150, 'yellow'), (330, 'brick'), (60, 'paper'))):
        if t > 18.5 + .1 * k: u = clamp((t - 18.5 - .1 * k) / .35); x = TX + dx; y = lerp(GY - 260, GY + 14 + 6 * k, u * u); c.arc(x, y, 14, 0, 7); c.set_source_rgb(*C['ink']); c.fill(); c.arc(x, y, 9, 0, 7); c.set_source_rgb(*C[col]); c.fill()

# ---- the cat on the mantel
def cat(c, t):
    if t < 17.3:
        x, y = 2060, MTOP; c.save(); c.translate(x, y); shape(c, blob(-6, -26, 44, 5, 9, 1.1, .62), 'orange', 7, 760); brush(c, (-50, -10), (-70, 20), 9, 761, .2, 'orange'); brush(c, (-50, -10), (-70, 20), 3, 762, .2)
        c.translate(-46, -36); ey = 'open' if 8.95 < t < 10.0 else 'shock' if 10.1 < t < 10.6 or t > 16.9 else 'closed'
        cat_head(c, t, .9, ey, (.5 if t < 9.9 else .2, .3) if ey == 'open' else (0, 0)); c.restore()
        if ey == 'open' or ey == 'shock':                                    # eyes glow in the dark
            c.arc(x - 46, y - 42, 26, 0, 7); c.set_source_rgba(*C['yellow'], .14 * (1 - lit(t))); c.fill()
        return
    if t < 17.8: u = (t - 17.3) / .5; tx, ty = tree_pt(17.8, 0, -520); x = lerp(2030, tx, u); y = lerp(MTOP - 30, ty - 30, u) - 160 * 4 * u * (1 - u); a = -1.0 + 1.2 * u
    else: x, y = tree_pt(t, 0, -470); a = tree_a(t) * .8; y -= 30
    c.save(); c.translate(x, y); c.rotate(a); shape(c, blob(0, 0, 46, 6, 9, 1.2, .5), 'orange', 7, 763)
    for e in (-1, 1): brush(c, (e * 30, 10), (e * 50, 40 if t < 17.8 else 26), 9, 764 + e, 0, 'orange')
    brush(c, (40, -4), (78, -40 - 10 * math.sin(t * 12)), 9, 766, .2, 'orange'); c.translate(-44, -16); cat_head(c, t, .9, 'shock', (0, 0)); c.restore()
    if t < 18.0:
        for k in range(5): q = k / 5 * 6.28; brush(c, (x + 70 * math.cos(q), y - 10 + 60 * math.sin(q)), (x + 100 * math.cos(q), y - 10 + 90 * math.sin(q)), 6, 767 + k)

# ---- light: flashlights + the shout
def torch(c, x, y, a):
    c.save(); c.translate(x, y); c.rotate(a); shape(c, [(-30, -8), (8, -8), (8, 8), (-30, 8)], 'navy', 5, 780); shape(c, [(6, -10), (24, -15), (24, 15), (6, 10)], 'yellow', 5, 781); c.restore()
def beam(c, x, y, a, al=.32, L=780):
    g = cairo.RadialGradient(x, y, 10, x, y, L); g.add_color_stop_rgba(0, *C['yellow'], al); g.add_color_stop_rgba(.7, *C['yellow'], al * .45); g.add_color_stop_rgba(1, *C['yellow'], 0)
    c.new_path(); c.move_to(x + 20 * math.cos(a), y + 20 * math.sin(a))
    for k in range(13): q = a - .2 + .4 * k / 12; c.line_to(x + L * math.cos(q), y + L * math.sin(q))
    c.close_path(); c.set_source(g); c.fill()
def rings(c, t, x0, y0):
    for k in range(6):
        e = t - 17.05 - k * .14; x = x0 + 60 + e * 1100
        if 0 < e < .8:
            al = math.sin(math.pi * e / .8); h = 70 + 90 * e; n = 12; o = [(x + 50 * math.cos((i / n - .5) * 2.4), y0 + h * math.sin((i / n - .5) * 2.4)) for i in range(n + 1)]; q = [(a - 40 * math.sin(math.pi * i / n), b) for i, (a, b) in enumerate(o)]; flat(c, o + q[::-1], 'orange', .85 * al)

# ------------------------------------------------------------ cast
def crumbs(q, ch, side):
    if SIL[0]: return
    R = ch['R']; y = -ch['neck'] - R * .78
    for k, (a, b) in enumerate(((.25, .5), (.4, .62), (-.3, .52), (.18, .75), (-.12, .7)) if not side else ((.7, .6), (.85, .7), (.6, .8))):
        q.arc(a * R, y + b * R, 5, 0, 7); q.set_source_rgb(*C['brick']); q.fill()
KXK = [(0, -140), (2.45, 190), (3.55, 200), (5.0, 800), (5.9, 830), (8.0, 1400), (13.15, 1400), (13.6, 1725)]
def kid_x(t): return lin(t, KXK) if t < 2.45 else key(t, KXK)
def son(c, t):
    x = kid_x(t); y = stair_y(x); side = True; step = x * .045; st = 0; cr = 0; lean = .04; hands = ((.4, .3), (.45, .28)); tilt = 0; lk = (0, 0); aim = None
    ey = 'squint'; mt = 'flat'; br = .3
    v = abs(kid_x(t + .04) - kid_x(t - .04)) / .08
    if t < 2.45: st = 26; step = x * .07; mt = speak(t, 'smirk', [(.1, 1.5)]); ey = 'squint'
    elif t < 3.55:
        side = False; ey = 'shock'; mt = 'teeth'; lk = (-.6, -.6); hands = ((-.4, -.3), (.5, .35)); y -= 4 * math.sin(t * 40) * (t < 2.8); br = -.4
    elif t < 5.0: st = 32 * clamp(v / 120); step = x * .05; lean = .08
    elif t < 5.9:
        side = False; u = clamp((t - 5.0) / .5); y -= 90 * math.sin(math.pi * u); ey = 'shock'; mt = 'shout' if t < 5.5 else 'teeth'; hands = ((-.55, -.55), (.55, -.5)); lk = (.3, .7); br = -.5
    elif t < 8.0: st = 26 * clamp(v / 120); step = x * .05; cr = .35; lean = .3; hands = ((.5, .2), (.6, .1)); ey = 'squint'; mt = 'flat'
    elif t < 9.05: ey = 'happy'; mt = 'smirk'; hands = ((.4, .25), (.5, .12)); lean = .08
    elif t < 10.0:
        side = False; ey = 'open'; lk = (.7, -.4); mt = 'o'; hands = ((.39, -.35), (.5, .1)); br = .2
    elif t < 10.95:
        side = False; ey = 'shock'; lk = (-.8, -.2); mt = 'teeth'; hands = ((.3, -.3), (.5, .1)); br = -.5
    elif t < 12.05:
        side = False; ey = 'happy'; mt = 'o' if int(t * 9) % 2 else 'flat'; hands = ((.32, -.32 + .06 * math.sin(t * 18)), (.5, .1)); lk = (0, 0)
    elif t < 12.95:
        ey = 'squint'; mt = 'smirk'; hands = ((.4, .3), (.62, .42 + .04 * math.sin(t * 30))); lean = .12
    elif t < 13.15: side = False; ey = 'shock'; mt = 'o'; lk = (-.8, 0); hands = ((-.4, -.2), (.4, -.2))
    elif t < 13.6: st = 60; step = t * 30; lean = .2; ey = 'shock'; mt = 'o'; hands = ((.3, .5), (.3, .5))
    elif t < 18.45:
        side = False; cr = .3; ey = 'shock' if 17.0 < t < 18.4 else 'squint'; lk = (-.8, 0); mt = 'teeth' if t > 17.0 else 'flat'; hands = ((-.15, .3), (.15, .3)); br = -.3
    elif t < CLK:
        side = False; ey = 'squint'; mt = speak(t, 'smirk', [(18.7, 19.3)]); lk = (-.8, 0); hands = ((-.15, .7), (.55, -.6 + .12 * math.sin(t * 16))); tilt = -.06
    elif t < 20.7: side = False; ey = 'shock'; mt = 'o'; lk = (-.9, -.1); hands = ((-.15, .75), (.15, .75))
    elif t < 21.8: side = False; ey = 'angry'; mt = speak(t, 'shout', [(20.75, 21.6)]); lk = (-.9, 0); hands = ((-.95, -.05), (.15, .7)); br = -1
    elif t < 23.1: side = False; ey = 'shock' if t < 22.4 else 'happy'; mt = 'o'; lk = (-.9, .2); hands = ((-.15, .75), (.15, .75))
    else: side = False; ey = 'shock'; lk = (-.9, -.1); mt = 'o'; hands = ((-.15, .75), (.15, .75)); br = .4
    face_crumbs = t > 10.1
    def pr(q, tt):
        if face_crumbs: q.save(); q.translate(0, 0); crumbs(q, SON, side); q.restore()
        if 12.05 < t < 12.95 and not SIL[0]:                            # crayon
            hx, hy = SON['sh'] * .55 - 12 + hands[1][0] * tt, 26 + hands[1][1] * tt; line(q, [(hx, hy), (hx + 26, hy + 30)], 12, 790, 'brick', .9)
    put(c, SON, x, y, KS, cr=cr, side=side, lean=lean, tilt=tilt + .02 * math.sin(t * 2.6), step=step, stride=st, hands=hands, prop=pr, hd=dict(eyes=blink(t, ey, 44), mth=mt, look=lk, brow=br))
    if t < 13.15:                                                         # his flashlight
        hx, hy = hand_w(SON, x, y, KS, hands, side, 1, lean, cr, step, st)
        tgt = (x + 500, GY + 40) if t < 8.0 else (2040, 860) if 9.05 < t < 10.0 else (TB - 10, TBY - 20) if t < 12.95 else (x - 400, GY - 200)
        if 2.45 < t < 3.55: tgt = (x - 300, GY - 500)
        if 5.0 < t < 5.9: tgt = (x + 200 * math.sin(t * 9), GY - 900)
        a = math.atan2(tgt[1] - hy, tgt[0] - hx); BEAMS.append((hx, hy, a)); torch(c, hx, hy, a)
DXK = [(12.3, 330), (15.75, 1390)]
def dad(c, t):
    if t < 12.9: return
    x = key(t, DXK); y = GY; side = True; st = 0; step = 0; lean = .05; hands = ((.4, .3), (.45, .2)); tilt = 0; lk = (0, 0); ey = 'squint'; mt = 'flat'; br = .2; hold = None
    if t < 15.75:
        step = t * 6.5; st = 70; y -= 14 * abs(math.sin(step)); lean = .12 + .04 * math.sin(step * 2); mt = speak(t, 'smirk', [(14.2, 15.3)]); ey = 'squint'; hands = ((.4, .3), (.5, .05))
    elif t < 16.05: ey = 'open'; mt = 'flat'; hands = ((.4, .3), (.55, .25))
    elif t < 17.0: side = False; ey = 'shock'; mt = speak(t, 'o', [(16.1, 16.8)]); lk = (.1, .4); hands = ((-.3, .5), (.3, .02)); hold = 'note'; br = .6
    elif t < 18.3: ey = 'angry'; mt = 'shout'; hands = ((.4, .3), (.3, -.65)); lean = -.05; tilt = -.08 + .03 * math.sin(t * 30)
    elif t < CLK: side = False; ey = 'shock'; mt = 'o'; lk = (.8, -.1); hands = ((-.3, .5), (.45, .25)); br = -.6
    elif t < 20.7: side = False; ey = 'shock'; mt = 'o'; lk = (-.9, -.1); hands = ((-.2, .75), (.25, .6))
    elif t < 21.8: side = False; ey = 'angry'; mt = speak(t, 'shout', [(20.75, 21.6)]); lk = (.9, 0); hands = ((-.2, .75), (.68, -.08)); br = -1
    elif t < 23.1: side = False; ey = 'shock' if t < 22.4 else 'happy'; mt = 'o'; lk = (-.9, .2); hands = ((-.2, .75), (.25, .6))
    else: side = False; ey = 'shock'; mt = 'o'; lk = (-.9, -.1); hands = ((-.2, .75), (.25, .6)); br = .5
    put(c, DAD, x, y, DS, side=side, lean=lean, tilt=tilt + .015 * math.sin(t * 2), step=step, stride=st, hands=hands, hd=dict(eyes=blink(t, ey), mth=mt, look=lk, brow=br))
    hx, hy = hand_w(DAD, x, y, DS, hands, side, 1, lean, 0, step, st)
    if hold == 'note': note(c, hx, hy + 10, 13, -.05, 1.15)
    elif t < CLK:
        tgt = (x + 600, GY - 20) if t < 15.75 else (TB - 10, TBY - 20) if t < 17.0 else (x + 500, GY - 700 + 200 * math.sin(t * 7)) if t < 18.3 else (1730, GY - 190)
        a = math.atan2(tgt[1] - hy, tgt[0] - hx); BEAMS.append((hx, hy, a)); torch(c, hx, hy, a)
    else: torch(c, hx, hy, 1.4)
    if 17.0 < t < 18.3 and not SIL[0]: RINGS.append((x + 40, GY - 330))
def mom(c, t):
    if t < 18.9: return
    x = key(t, [(18.9, 600), (19.7, 930)]); side = t < 19.7; st = 40 * side; step = x * .03; hands = ((.3, .4), (.35, .35)); ey = 'squint'; mt = 'flat'; lk = (.8, 0); br = .5
    if 19.7 <= t < 20.3: hands = ((-.55, lerp(.4, -.15, clamp((t - 19.7) / .25))), (.2, .6)); lk = (-.4, -.2); ey = 'open'
    elif 20.3 <= t < 21.85: hands = ((.32, .42), (-.32, .44)); ey = 'squint'; br = .9
    elif t >= 21.85: hands = ((.32, .42) if t < 22.95 or t > 23.35 else (.42, -.28), (lerp(-.32, .55, clamp((t - 21.85) / .25)), lerp(.44, .12, clamp((t - 21.85) / .25)))); ey = 'happy' if t > 23.3 else 'open'; mt = speak(t, 'smirk', [(21.95, 22.85), (23.3, 24.4)]); br = 0
    if 22.95 < t < 23.3: mt = 'teeth'
    put(c, MOM, x, GY, MS, side=side, lean=.03, step=step, stride=st, hands=hands, hd=dict(eyes=blink(t, ey, 7), mth=mt, look=lk, brow=br), tilt=.02 * math.sin(t * 2))
    if t >= 21.85:
        hx, hy = hand_w(MOM, x, GY, MS, hands, False, 1); plate(c, hx + 20, hy - 6, 3 if t > 22.95 else 4, t, 0, .9) if False else None
        n = 4 - (t > 22.95); c.save(); c.translate(hx + 14, hy - 8); shape(c, blob(0, 0, 62, 3, 12, 1, .22), 'paper', 7, 795)
        for k in range(n): cookie(c, -30 + 20 * k, -10 - 5 * (k % 2), 15, 0, k + 5)
        c.restore()
        if 22.95 < t < 23.35: lx, ly = hand_w(MOM, x, GY, MS, hands, False, -1); cookie(c, lx, ly - 8, 15, t > 23.2, 9)
    if 19.85 < t < 20.15:
        for k in range(4): q = k * 1.57 + .7; brush(c, (SWX + 50 * math.cos(q), SWY + 50 * math.sin(q)), (SWX + 80 * math.cos(q), SWY + 80 * math.sin(q)), 6, 799 + k, 0, 'yellow')

# ------------------------------------------------------------ camera + frame
CAMX = [(0, 40), (1.2, 90), (2.45, 230), (3.5, 250), (5.0, 720), (5.9, 800), (8.0, 1430), (9.0, 1600), (12.4, 1640), (13.1, 1560), (14.3, 1220), (15.8, 1400), (16.8, 1480), (17.4, 1600), (18.2, 1740), (18.8, 1720), (20.0, 1160), (20.6, 1340), (24.6, 1350)]
CAMZ = [(0, 1.14), (2.4, 1.12), (3.0, 1.2), (3.6, 1.12), (5.3, 1.18), (6.0, 1.08), (8.0, 1.12), (9.2, 1.18), (10.4, 1.24), (12.4, 1.18), (13.1, 1.12), (14.3, 1.0), (15.8, 1.08), (16.6, 1.16), (17.4, 1.02), (18.2, .98), (19.0, 1.02), (20.0, 1.0), (20.6, .88), (24.6, .94)]
SUBS = [(0, 1.6, '"Santa won\'t notice..."', 78), (2.5, 3.4, 'CREEEAK...', 100), (5.0, 5.75, 'SQUEAK!', 124), (8.1, 9.0, '"Cookies..."', 84), (9.15, 9.95, '"Shhh."', 66), (10.1, 10.85, 'CRUNCH!!', 146), (11.0, 11.95, '*munch munch*', 80), (12.1, 12.95, '"Thanks! -Santa."', 84),
        (14.2, 15.4, '"Santa won\'t notice..."', 76), (16.1, 16.95, '"...THANKS, SANTA?!"', 100), (17.0, 17.55, '"WHO ATE...', 138), (17.55, 18.3, 'MY COOKIES?!"', 150), (18.7, 19.4, '"...hi."', 66), (20.0, 20.6, 'CLICK.', 84), (20.7, 21.75, '"HE DID IT!!"', 136), (21.9, 22.9, '"Relax. I baked MORE."', 94), (23.3, 24.6, '"Santa won\'t notice."', 92)]
BEAMS, RINGS = [], []
def render(f):
    t = f / FPS; ink.BOIL[0] = f // 12; s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s); BEAMS.clear(); RINGS.clear()
    cx, z = spline(t, CAMX), spline(t, CAMZ); cy = 1010 - 40 * (z - 1.1); hw = 540 / z + 60; vis = lambda a, b: b > cx - hw and a < cx + hw
    q = .8 * math.exp(-max(0, t - 18.47) * 5) * (t > 18.47) + .3 * (17.05 < t < 18.2); sx, sy = 9 * q * math.sin(t * 47), 8 * q * math.sin(t * 39 + 1)
    c.save(); c.translate(540 + sx, 960 + sy); c.scale(z, z); c.translate(-cx, -cy)
    walls(c, t, vis); floor_(c, cx, hw)
    if vis(-1400, SB + 60): staircase(c, t)
    if vis(TB - 100, TB + 100): table(c, t)
    dk = 1 - lit(t); flat(c, [(-1400, -800), (2700, -800), (2700, 2700), (-1400, 2700)], 'navy', .62 * dk)
    for x0, x1 in ((380, 600), (1050, 1260)): flat(c, [(x0, 900 if x0 < 900 else 1010), (x1, 900 if x0 < 900 else 1010), (x1 + 350, 1700), (x0 + 120, 1700)], 'paper', .07 * dk)
    g = cairo.RadialGradient(2040, 1200, 20, 2040, 1200, 520); g.add_color_stop_rgba(0, *C['orange'], .22 * dk + .06); g.add_color_stop_rgba(1, *C['orange'], 0); c.set_source(g); c.rectangle(1500, 700, 1100, 1000); c.fill()
    if vis(TB - 100, TB + 100): santa_plate(c, t)
    if vis(700, 950): duck_toy(c, t)
    dropped(c, t)
    if t < 18.45: son(c, t); tree(c, t)
    else: tree(c, t); son(c, t)
    if vis(1900, 2400) or t > 17: cat(c, t)
    ornament(c, t); dad(c, t); mom(c, t)
    for hx, hy, a in BEAMS: beam(c, hx, hy, a, .34 * (1 - lit(t)))
    for x0, y0 in RINGS[:1]: rings(c, t, x0, y0)
    c.restore()
    for x, k in ((-700, 0), (420, 1), (1250, 2), (2250, 1)):              # foreground silhouettes slide faster than the room
        px = 540 + (x - cx * 1.45) * z + 300
        if -420 < px < 1500:
            if k == 0: flat(c, [(px - 30, 1930), (px - 24, 1600), (px + 24, 1600), (px + 30, 1930)], 'ink'); c.arc(px, 1590, 40, 0, 7); c.set_source_rgb(*C['ink']); c.fill()
            elif k == 1: [flat(c, [(px + dx_ - w_, 1930), (px + dx_ - w_, 1930 - h_), (px + dx_ + w_, 1930 - h_), (px + dx_ + w_, 1930)], 'ink') for dx_, w_, h_ in ((-110, 90, 150), (60, 120, 210), (190, 70, 110))]; brush(c, (px + 60, 1720), (px + 60, 1660), 10, 810, 0, 'ink')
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
