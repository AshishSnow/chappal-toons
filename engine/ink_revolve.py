"""INK one-shot: "OUT. NOW." (ink_revolve). ONE continuous take, cutaway side view of a department store on a snowy
December night: the snowy sidewalk (parked teal car, street lamp, snowbank, GIFTS blade sign) | a glass REVOLVING DOOR
standing in the store wall (seen edge-on: the drum, four glass wings turning around the axis) | the warm store (shelf of
folded sweaters, hanging paper stars, HOLIDAY SALE banner, a tall pyramid of wrapped presents, a store Christmas tree,
the gift-wrap counter with the sleepy CLERK). The kid will not get out of the revolving door. Dad tries three times:
walks in (one lap, back outside), shoves it (spun out into the snowbank), runs at it (flung INTO the store, belly-slides
into the present pyramid). Presents bury him, the tree falls on the counter, an ornament rolls back and boops his head.
Mom marches everyone out. Dad, alone in the door, goes round again: "...wheee."
Carriers: the spinning kid + wings, Dad's sprint and belly slide, the flying gift box, the falling tree, the rolling
ornament, Mom + kid walking out. Home / street = left, store / counter (authority) = right."""
import sys, subprocess
from ink import *
import ink
from ink_whisper import key, pick, spline
from ink_cocoa import put, blob
from ink_airport import lin, flipx
from ink_rink import speak, blink
import ink_motion as M
from ink_tree import reach, head_at, hand_at, star, dizzy, snowcap, puff, rings
NAME = 'ink_revolve'; FPS = 30; T = 24.6; N = int(T * FPS)
GY = 1275; BK = GY - 100; CEIL = GY - 1000; DX, R = 1500, 280; DTOP = GY - 580; RR = .55
KS, MS, DS, CS = .64, .66, .68, .66
SB = 1030; BAGX = (1185, 1250); MOMX = 2250; PYR = 2950; TRX = 3290; TRL = 520; CTR0, CTR1 = 3480, 3830; CLX = 3760
WHAM = 11.6; OUT3 = 11.93; CRASH = 13.3; TIP = 14.0; THUD = 14.5; BOOP = 16.2; UP = 19.2; LEAVE = 20.2
REV = [(0, 0), (3.3, 1.25), (5.5, 2.25), (6.9, 3.25), (7.0, 3.3), (8.4, 5.25), (10.0, 5.75), (WHAM, 6.25), (12.6, 7.75), (THUD, 8.6), (16.8, 9.25),
       (LEAVE, 9.25), (21.4, 9.75), (21.5, 9.75), (T, 11.05)]
def rev(t): return lin(t, REV)
def spin(t): return (rev(t + .02) - rev(t - .02)) / .04
def thk(t): return math.pi / 2 - 2 * math.pi * rev(t)                      # the kid's compartment angle (0 = store side, pi = street side)
def dpos(th, rr=RR): return DX + rr * R * math.cos(th), GY + 34 * math.sin(th), 1 + .07 * math.sin(th)
ENTRY_L, ENTRY_R = DX - RR * R, DX + RR * R

# ------------------------------------------------------------ set: outside
def sky(c, t):
    flat(c, [(-1200, -900), (DX, -900), (DX, BK), (-1200, BK)], 'navy')
    for k in range(34):
        r = random.Random(k + 70); x = -1100 + r.random() * 2500; y = -600 + r.random() * 1100
        c.arc(x, y, r.uniform(2, 4.5), 0, 7); c.set_source_rgb(*C['paper']); c.fill()
    c.arc(160, -380, 70, 0, 7); c.set_source_rgb(*C['paper']); c.fill(); c.arc(186, -394, 62, 0, 7); c.set_source_rgb(*C['navy']); c.fill()
    for x, w_, h_, col, sd in ((-1100, 420, 820, 'teal', 1), (-640, 360, 1060, 'brick', 2), (-240, 380, 700, 'ink', 3), (180, 330, 900, 'teal', 4), (560, 300, 640, 'brick', 5)):
        shape(c, [(x, BK), (x, BK - h_), (x + w_, BK - h_), (x + w_, BK)], col, 9, 40 + sd)
        flat(c, [(x - 10, BK - h_ - 16), (x + w_ + 10, BK - h_ - 16), (x + w_ + 10, BK - h_ + 8), (x - 10, BK - h_ + 8)], 'paper')
        for j in range(int(h_ / 150)):
            for i in range(2):
                on = (random.Random(sd * 50 + j * 3 + i).random() > .35)
                box(c, x + w_ * (.18 + .42 * i), BK - h_ + 60 + 150 * j, w_ * .22, 80, 'yellow' if on else 'navy', 5, 60 + sd * 40 + j * 3 + i)
def lamp(c, t):
    lx = 640; brush(c, (lx, GY), (lx, GY - 760), 16, 80, 0, 'ink', .9); brush(c, (lx, GY - 760), (lx + 90, GY - 790), 10, 81, 0, 'ink', .9)
    shape(c, [(lx + 60, GY - 800), (lx + 130, GY - 800), (lx + 120, GY - 760), (lx + 70, GY - 760)], 'yellow', 7, 82)
    flat(c, [(lx + 70, GY - 760), (lx + 120, GY - 760), (lx + 330, GY + 140), (lx - 140, GY + 140)], 'yellow', .1)
    for k in range(3): shape(c, blob(lx + 95, GY - 806 - 6 * k, 30 - 7 * k, 83 + k, 7, 1.4, .5), 'paper', 4, 84 + k)
def car(c):
    x = 120; y = GY + 6
    shape(c, [(x - 300, y - 40), (x - 290, y - 160), (x - 180, y - 180), (x - 110, y - 290), (x + 200, y - 290), (x + 280, y - 170), (x + 300, y - 40)], 'teal', 10, 90,
          [(x + 60, y - 310), (x + 340, y - 310), (x + 340, y), (x + 80, y)])
    for x0, x1 in ((-95, 40), (60, 190)): shape(c, [(x + x0, y - 270), (x + x1, y - 270), (x + x1 + (40 if x1 > 150 else 0), y - 180), (x + x0 - (55 if x0 < -90 else 0), y - 180)], 'navy', 7, 91 + x0)
    for dx in (-170, 170): c.arc(x + dx, y - 30, 54, 0, 7); c.set_source_rgb(*C['ink']); c.fill(); c.arc(x + dx, y - 30, 20, 0, 7); c.set_source_rgb(*C['paper']); c.fill()
    shape(c, blob(x + 40, y - 300, 120, 95, 9, 1.6, .3), 'paper', 6, 96)                                      # snow on the roof
    flat(c, [(x - 320, y + 20), (x + 320, y + 20), (x + 220, y + 70), (x - 400, y + 70)], 'ink', .18)
def facade(c, t):
    """store front wall (cut), canopy over the drum, the GIFTS blade sign, string lights"""
    shape(c, [(DX - 26, CEIL - 120), (DX + 26, CEIL - 120), (DX + 26, DTOP - 40), (DX - 26, DTOP - 40)], 'brick', 9, 100)
    shape(c, [(DX - 380, DTOP - 60), (DX + 40, DTOP - 60), (DX + 40, DTOP - 20), (DX - 380, DTOP - 20)], 'brick', 8, 101)       # canopy (street side)
    for k in range(6): flat(c, [(DX - 370 + 60 * k, DTOP - 20), (DX - 330 + 60 * k, DTOP - 20), (DX - 350 + 60 * k, DTOP + 8 + 10 * (k % 2))], 'paper')
    shape(c, blob(DX - 170, DTOP - 74, 200, 102, 11, 1.0, .12), 'paper', 6, 103)
    bx, by = DX - 300, CEIL + 60                                                                              # blade sign
    brush(c, (DX - 26, by + 20), (bx + 30, by + 20), 10, 104, 0, 'ink', .9)
    shape(c, [(bx - 30, by + 30), (bx + 230, by + 30), (bx + 230, by + 170), (bx - 30, by + 170)], 'yellow', 9, 105)
    c.save(); c.select_font_face('Lilita One'); c.set_font_size(86); e = c.text_extents('GIFTS'); c.move_to(bx + 100 - e.x_advance / 2, by + 135); c.text_path('GIFTS')
    c.set_source_rgb(*C['brick']); c.fill(); c.restore()
    pts = [(x, CEIL - 100 + 26 * math.sin((x - DX) / 70)) for x in range(-1000, int(DX) - 30, 34)]; line(c, pts, 8, 106, 'ink', .8)
    for k, (x, y) in enumerate(pts[::2]): c.arc(x, y + 12, 9, 0, 7); c.set_source_rgb(*C[('yellow', 'orange', 'teal', 'paper')[(k + int(t * 2)) % 4]]); c.fill()
def snowbank(c, t):
    shape(c, blob(SB, GY + 10, 150, 120, 11, 1.25, .55), 'paper', 8, 121, [(SB + 30, GY - 120), (SB + 260, GY - 120), (SB + 260, GY + 120), (SB + 50, GY + 120)], .14)
    shape(c, blob(SB - 170, GY + 24, 90, 122, 9, 1.3, .45), 'paper', 7, 123)
    if t > 8.65: shape(c, blob(SB + 6, GY - 40, 62, 124, 9, 1.3, .5), 'navy', 0, 125)                             # Dad's crater
def bag(c, x, y, col, s=1.0, a=0.0):
    c.save(); c.translate(x, y); c.rotate(a); c.scale(s, s)
    line(c, [(-26, -96), (-24, -132), (24, -132), (26, -96)], 7, 130, 'ink', .7)
    shape(c, [(-46, -100), (46, -100), (52, 0), (-52, 0)], col, 8, 131, [(10, -110), (70, -110), (70, 10), (16, 10)], .2)
    star(c, 0, -52, .38); c.restore()
def bags_ground(c, t):
    if t >= 2.85:
        for k, (x, col) in enumerate(zip(BAGX, ('orange', 'teal'))): bag(c, x, GY + 4 + 8 * k, col, .9, .06 * (k * 2 - 1))
def ground_out(c, t):
    flat(c, [(-1200, BK), (DX, BK), (DX, 2900), (-1200, 2900)], 'paper')
    flat(c, [(-1200, BK), (DX, BK), (DX, BK + 40), (-1200, BK + 40)], 'navy', .2)
    for k in range(12): r = random.Random(k + 140); x = -1100 + 220 * k; flat(c, [(x, GY + 60 + r.uniform(0, 80)), (x + 200, GY + 70), (x + 130, GY + 140 + r.uniform(0, 40))], 'navy', .1)
    brush(c, (-1200, BK), (DX, BK), 8, 141, 0, 'ink', .6)
    flat(c, [(-1200, GY + 230), (DX - 300, GY + 230), (DX - 300, 2900), (-1200, 2900)], 'navy', .14)                # curb
    brush(c, (-1200, GY + 230), (DX - 300, GY + 230), 8, 142, 0, 'ink', .5)

# ------------------------------------------------------------ set: inside the store
def store(c, t):
    flat(c, [(DX, CEIL), (4300, CEIL), (4300, BK), (DX, BK)], 'teal')
    for x in range(int(DX) + 40, 4300, 90): brush(c, (x, CEIL + 10), (x, BK), 5, 200 + x, 0, 'ink', .12)
    flat(c, [(DX, BK - 110), (4300, BK - 110), (4300, BK), (DX, BK)], 'navy'); brush(c, (DX, BK - 110), (4300, BK - 110), 7, 201, 0, 'ink', .8)
    for k, x in enumerate((1900, 2700, 3500)):                                                               # warm ceiling lamps + light cones
        flat(c, [(x - 50, CEIL + 120), (x + 50, CEIL + 120), (x + 300, GY + 120), (x - 300, GY + 120)], 'yellow', .08)
        brush(c, (x, CEIL), (x, CEIL + 80), 5, 202 + k, 0, 'ink', .9); shape(c, [(x - 30, CEIL + 80), (x + 30, CEIL + 80), (x + 60, CEIL + 124), (x - 60, CEIL + 124)], 'yellow', 7, 205 + k)
    # HOLIDAY SALE banner
    sw = 6 * math.sin(t * 1.3); bx0, bx1, by = 2050, 2950, CEIL + 190
    shape(c, [(bx0, by + sw * .3), (bx1, by - sw * .3), (bx1 - 20, by + 130 - sw * .3), (bx0 + 20, by + 130 + sw * .3)], 'brick', 9, 210)
    for e in (bx0, bx1): brush(c, (e, CEIL), (e + (20 if e == bx0 else -20), by), 4, 211 + (e > 2500), 0, 'ink', .8)
    c.save(); c.select_font_face('Lilita One'); c.set_font_size(96); s_ = 'HOLIDAY SALE'; e = c.text_extents(s_); c.move_to((bx0 + bx1) / 2 - e.x_advance / 2, by + 100); c.text_path(s_)
    c.set_source_rgb(*C['ink']); c.set_line_width(10); c.stroke_preserve(); c.set_source_rgb(*C['yellow']); c.fill(); c.restore()
    for k in range(7):                                                                                     # hanging paper stars
        x = 1800 + 330 * k; L_ = 120 + 70 * (k % 3); a = .12 * math.sin(t * 1.6 + k)
        brush(c, (x, CEIL), (x + L_ * math.sin(a), CEIL + L_), 3, 220 + k, 0, 'ink', .8)
        star(c, x + L_ * math.sin(a), CEIL + L_ + 30, .7 + .15 * (k % 2), a * 2)
    # sweater shelf behind Mom
    shape(c, [(1880, GY - 560), (2620, GY - 560), (2620, BK - 110), (1880, BK - 110)], 'brick', 10, 230)
    for j in range(3):
        y1 = GY - 560 + 150 * (j + 1) - 10; flat(c, [(1890, y1), (2610, y1), (2610, y1 + 16), (1890, y1 + 16)], 'ink')
        x = 1910
        for i in range(6):
            col = ('yellow', 'orange', 'paper', 'teal', 'paper', 'orange')[(i + j * 2) % 6]
            for q in range(3): shape(c, [(x, y1 - 30 * q - 28), (x + 92, y1 - 30 * q - 30), (x + 96, y1 - 30 * q), (x - 2, y1 - 30 * q)], col, 5, 240 + i * 10 + j * 100 + q)
            x += 116
    # gift-wrap wall behind the counter: paper rolls
    for k in range(6):
        x = 3540 + 46 * k; shape(c, [(x, GY - 720), (x + 34, GY - 720), (x + 34, GY - 380), (x, GY - 380)], ('orange', 'yellow', 'brick', 'paper', 'teal', 'yellow')[k], 6, 260 + k)
        for j in range(4): brush(c, (x + 4, GY - 690 + 80 * j), (x + 30, GY - 660 + 80 * j), 4, 270 + k * 4 + j, 0, 'paper' if k != 3 else 'brick', .5)
    shape(c, [(3500, GY - 740), (3840, GY - 740), (3840, GY - 720), (3500, GY - 720)], 'ink', 5, 280)
    flat(c, [(4100, CEIL), (4300, CEIL), (4300, 2900), (4100, 2900)], 'ink')
def floor_in(c, t):
    flat(c, [(DX, BK), (4300, BK), (4300, 2900), (DX, 2900)], 'skin')
    for k in range(-8, 30): x = DX + 140 * k; brush(c, (x, BK), (x - 420, 2300), 4, 300 + k, 0, 'ink', .14)
    for y in range(int(BK) + 70, 2300, 90): brush(c, (DX, y), (4300, y), 4, 340 + y, 0, 'ink', .14)
    for x in (1900, 2700, 3500): flat(c, [(x - 140, GY - 30), (x + 140, GY - 30), (x + 90, GY + 40), (x - 90, GY + 40)], 'paper', .25)   # shine
    brush(c, (DX, BK), (4300, BK), 8, 360, 0, 'ink', .6)
def ceiling(c):
    flat(c, [(DX - 30, -1500), (4300, -1500), (4300, CEIL), (DX - 30, CEIL)], 'ink')
    shape(c, [(DX - 30, CEIL - 40), (4300, CEIL - 40), (4300, CEIL), (DX - 30, CEIL)], 'paper', 9, 370)
    shape(c, [(DX - 60, CEIL - 140), (4300, CEIL - 140), (4300, CEIL - 100), (DX - 60, CEIL - 100)], 'brick', 9, 371)
    shape(c, blob(2900, CEIL - 160, 1500, 372, 13, 1.0, .03), 'paper', 7, 373)
def counter(c, t):
    shape(c, [(CTR0, GY - 270), (CTR1, GY - 270), (CTR1 - 10, GY + 10), (CTR0 + 10, GY + 10)], 'brick', 10, 380, [(CTR0 + 150, GY - 290), (CTR1 + 60, GY - 290), (CTR1 + 60, GY + 20), (CTR0 + 170, GY + 20)])
    shape(c, [(CTR0 - 20, GY - 300), (CTR1 + 20, GY - 300), (CTR1 + 20, GY - 266), (CTR0 - 20, GY - 266)], 'paper', 8, 381)
    shape(c, [(CTR0 + 30, GY - 330), (CTR0 + 120, GY - 330), (CTR0 + 120, GY - 300), (CTR0 + 30, GY - 300)], 'teal', 6, 382)              # tape + bell
    c.arc(CTR1 - 70, GY - 318, 18, 3.14, 6.28); c.set_source_rgb(*C['yellow']); c.fill_preserve(); c.set_source_rgb(*C['ink']); c.set_line_width(5); c.stroke()
    c.save(); c.select_font_face('Lilita One'); c.set_font_size(48); s_ = 'GIFT WRAP'; e = c.text_extents(s_); c.move_to((CTR0 + CTR1) / 2 - e.x_advance / 2, GY - 150); c.text_path(s_)
    c.set_source_rgb(*C['paper']); c.fill(); c.restore()

# ------------------------------------------------------------ the revolving door
def drum_back(c, t):
    flat(c, [(DX - R, DTOP), (DX + R, DTOP), (DX + R, GY + 30), (DX - R, GY + 30)], 'navy', .22)
    shape(c, [(DX - R - 10, GY + 20), (DX + R + 10, GY + 20), (DX + R + 10, GY + 44), (DX - R - 10, GY + 44)], 'ink', 6, 400)
def wings(c, t, front):
    a0 = thk(t) + math.pi / 4; sp = abs(spin(t))
    for k in range(4):
        a = a0 + k * math.pi / 2; sn = math.sin(a)
        if (sn >= 0) != front: continue
        xe = DX + R * math.cos(a); x0 = DX
        flat(c, [(x0, DTOP + 10), (xe, DTOP + 10), (xe, GY + 20), (x0, GY + 20)], 'teal', .16 + .08 * sn)
        brush(c, (xe, DTOP + 10), (xe, GY + 20), 12, 410 + k, 0, 'ink', .9)
        brush(c, (x0, GY - 320), (xe, GY - 320), 9, 414 + k, 0, 'yellow', .8)                            # push bar
        if sp > .9:                                                                                    # whirl streaks
            for j in range(3): brush(c, (xe, DTOP + 80 + 140 * j), (xe + (90 + 30 * sp) * (1 if math.sin(a) > 0 else -1) * .6, DTOP + 80 + 140 * j), 4, 420 + k * 3 + j, 0, 'paper', .3)
    if front: brush(c, (DX, DTOP + 10), (DX, GY + 20), 16, 430, 0, 'ink', .9)
def drum_front(c, t):
    flat(c, [(DX - R, DTOP), (DX + R, DTOP), (DX + R, GY + 30), (DX - R, GY + 30)], 'paper', .07)
    for k, x in enumerate((DX - 170, DX - 100, DX + 120)): flat(c, [(x, DTOP + 30), (x + 34 - 14 * (k == 1), DTOP + 30), (x - 110, GY - 20), (x - 144 + 14 * (k == 1), GY - 20)], 'paper', .14)
    shape(c, [(DX - R - 20, DTOP - 30), (DX + R + 20, DTOP - 30), (DX + R + 20, DTOP + 10), (DX - R - 20, DTOP + 10)], 'ink', 8, 440)
    shape(c, [(DX - R - 30, DTOP - 64), (DX + R + 30, DTOP - 64), (DX + R + 30, DTOP - 30), (DX - R - 30, DTOP - 30)], 'brick', 8, 441)
    for e in (-1, 1): brush(c, (DX + e * R, DTOP), (DX + e * R, GY + 30), 8, 442 + e, 0, 'ink', .8)

# ------------------------------------------------------------ props: present pyramid, tree, ornament, bow
BOXES = []
_r = random.Random(7); _cols = ('orange', 'yellow', 'brick', 'teal', 'paper', 'orange', 'teal', 'brick', 'yellow')
for row, n in enumerate((4, 3, 2)):
    for i in range(n):
        w_ = 90; x = PYR + (i - (n - 1) / 2) * 92; y = GY - 92 * row
        BOXES.append(dict(x0=x, y0=y, w=w_, h=90, col=_cols[(row * 4 + i) % 9], rib=_cols[(row * 4 + i + 3) % 9], d=.15 + .1 * row + _r.uniform(0, .12)))
PILE = [(2420, GY - 200, .1), (2520, GY - 205, -.15), (2620, GY - 198, .2), (2470, GY - 290, -.25), (2580, GY - 296, .3), (2700, GY - 205, -.1),
        (2850, GY + 60, .5), (3060, GY + 40, -.4), (2530, GY - 380, .15)]
FLOOR = [(2280, GY + 60, .3), (2440, GY + 90, -.2), (2600, GY + 70, 1.3), (2380, GY + 120, .6), (2720, GY + 100, -.5), (2830, GY + 70, .1),
         (2850, GY + 60, .5), (3060, GY + 40, -.4), (2500, GY + 130, .9)]
def gift(c, x, y, w_, h_, col, rib, a=0.0, bow=True):
    """bottom-centre at x, y"""
    c.save(); c.translate(x, y); c.rotate(a)
    shape(c, [(-w_ / 2, -h_), (w_ / 2, -h_), (w_ / 2, 0), (-w_ / 2, 0)], col, 7, 500 + int(w_), [(w_ * .15, -h_ - 10), (w_, -h_ - 10), (w_, 10), (w_ * .25, 10)], .18)
    flat(c, [(-9, -h_), (9, -h_), (9, 0), (-9, 0)], rib); flat(c, [(-w_ / 2, -h_ / 2 - 8), (w_ / 2, -h_ / 2 - 8), (w_ / 2, -h_ / 2 + 8), (-w_ / 2, -h_ / 2 + 8)], rib)
    if bow:
        for e in (-1, 1): shape(c, [(0, -h_), (e * 26, -h_ - 22), (e * 30, -h_ - 4)], rib, 5, 510 + e)
    c.restore()
def box_state(t, i):
    b = BOXES[i]
    if t < CRASH + b['d'] * .2: return b['x0'], b['y0'], 0.0
    u = clamp((t - CRASH - b['d'] * .2) / (.45 + b['d']))
    px, py, pa = PILE[i]
    if t < UP:
        x = lerp(b['x0'], px, ease(u)); y = lerp(b['y0'], py, u) - (160 + 260 * b['d']) * math.sin(math.pi * u); a = pa * ease(u) + (1 - u) * u * 6 * (1 if i % 2 else -1)
        return x, y, a
    fx_, fy_, fa = FLOOR[i]; v = clamp((t - UP - .04 * i) / .35)
    return lerp(px, fx_, ease(v)), lerp(py, fy_, v * v) - 60 * math.sin(math.pi * v), lerp(pa, fa, ease(v))
def presents(c, t):
    for i in range(len(BOXES)): x, y, a = box_state(t, i); b = BOXES[i]; gift(c, x, y, b['w'], b['h'], b['col'], b['rib'], a)
BIG0 = (PYR, GY - 276)
def big_box(t):
    """the big top present: knocked off, flies right, hits the tree, drops by its trunk"""
    if t < CRASH + .05: return BIG0[0], BIG0[1], 0.0
    if t < TIP: u = (t - CRASH - .05) / (TIP - CRASH - .05); return lerp(BIG0[0], TRX - 80, u), lerp(BIG0[1], GY - 330, u) - 240 * math.sin(math.pi * u), u * 4
    u = clamp((t - TIP) / .4); return lerp(TRX - 80, TRX - 190, u), lerp(GY - 330, GY + 40, u * u), 4 + 1.6 * u
def tree_angle(t):
    if t < TIP: return 0.0
    u = clamp((t - TIP) / (THUD - TIP)); a = .56 * u * u
    if t > THUD: a = .56 - .05 * math.exp(-(t - THUD) * 6) * abs(math.sin((t - THUD) * 18))
    return a
def tree(c, t):
    a = tree_angle(t); c.save(); c.translate(TRX, GY); c.rotate(a)
    shape(c, [(-70, -70), (70, -70), (56, 0), (-56, 0)], 'brick', 7, 600)
    shape(c, [(-16, -110), (16, -110), (16, -60), (-16, -60)], 'brick', 5, 601)
    for k in range(3):
        y0 = -100 - 120 * k; hw = 180 - 45 * k
        shape(c, [(-hw, y0), (0, y0 - 200), (hw, y0)], 'teal', 8, 602 + k, [(0, y0 - 220), (hw + 40, y0 - 220), (hw + 40, y0 + 20), (10, y0 + 20)], .22)
        for j in range(3):
            ox = (j - 1) * hw * .55; oy = y0 - 30 - 20 * (j % 2)
            if not (k == 1 and j == 2 and t > THUD): c.arc(ox, oy, 15, 0, 7); c.set_source_rgb(*C[('orange', 'yellow', 'brick')[(j + k) % 3]]); c.fill_preserve(); c.set_source_rgb(*C['ink']); c.set_line_width(4); c.stroke()
    line(c, [(-120, -150), (0, -200), (105, -250), (-75, -300), (55, -360)], 6, 610, 'yellow', .6)
    star(c, 0, -TRL + 6, .95, -a * .5); c.restore()
ORN0 = (TRX + .55 * 190 * math.cos(.63) + 280 * math.sin(.63), GY - 330)
def ornament(c, t):
    if t < THUD: return
    if t < 14.85: u = (t - THUD) / .35; x = lerp(3480, 3420, u); y = lerp(GY - 300, GY + 40, u * u); a = 0
    elif t < BOOP: u = (t - 14.85) / (BOOP - 14.85); x = lerp(3420, 2835, 1 - (1 - u) ** 1.6); y = GY + 40 - 30 * abs(math.sin(u * 9)) * (1 - u); a = -(3420 - x) / 22
    else: v = t - BOOP; x = 2835 + 40 * (1 - math.exp(-v * 5)); y = GY + 40; a = -(3420 - 2835) / 22 - 2 * (1 - math.exp(-v * 5))
    c.save(); c.translate(x, y - 24); c.rotate(a)
    c.arc(0, 0, 24, 0, 7); c.set_source_rgb(*C['orange']); c.fill_preserve(); c.set_source_rgb(*C['ink']); c.set_line_width(6); c.stroke()
    brush(c, (-20, -4), (20, -4), 6, 620, 0, 'yellow', .6); box(c, -8, -34, 16, 10, 'yellow', 4, 621); c.restore()
def bow(c, x, y, a=0.0, s=1.0):
    c.save(); c.translate(x, y); c.rotate(a); c.scale(s, s)
    for e in (-1, 1): shape(c, [(0, 0), (e * 44, -34), (e * 50, 8)], 'orange', 6, 630 + e); line(c, [(e * 4, 4), (e * 22, 40)], 9, 632 + e, 'orange', .6)
    c.arc(0, 0, 12, 0, 7); c.set_source_rgb(*C['brick']); c.fill_preserve(); c.set_source_rgb(*C['ink']); c.set_line_width(5); c.stroke(); c.restore()

# ------------------------------------------------------------ helpers
def in_drum(c, ch, th, s0, t, rr=RR, hd=None, lean=.18, hands=None, stride=20, step_k=13, dy=0, tilt=0.0, legs=0):
    x, y, k = dpos(th, rr); sn = math.sin(th); fl = sn < 0
    c.save(); flipx(c, x, fl)
    put(c, ch, x, y + dy, s0 * k, shadow=dy > -30, side=True, step=t * step_k, stride=stride, lean=lean, tilt=tilt, legs=legs, hands=hands or ((.45, -.05), (.5, -.1)), hd=hd)
    c.restore(); return x, y + dy, s0 * k, fl
def rot_pt(px, py, a, dx, dy): return px + dx * math.cos(a) - dy * math.sin(a), py + dx * math.sin(a) + dy * math.cos(a)

# ------------------------------------------------------------ Dad
def dad_theta(t):
    if 3.3 <= t < 5.5 or 6.9 <= t < 8.4 or WHAM <= t < OUT3: return thk(t) + math.pi
    if t >= 21.5: return -2 * math.pi * (rev(t) - 9.75)
    return None
SLIDE0, SLIDE1 = 1690, 2352
def slide_x(t): u = clamp((t - OUT3) / (CRASH - OUT3)); return lerp(SLIDE0, SLIDE1, 1 - (1 - u) ** 2)
LIE = 1.47
def dad_rot(t):
    if OUT3 <= t < UP: return LIE * ease((t - OUT3) / .12)
    if UP <= t < UP + .4: return LIE * (1 - ease((t - UP) / .4))
    return 0.0
def dad_head(t):
    """head centre of Dad (for the bow / dizzy stars / snow cap) while lying"""
    H = (DAD['leg'] + DAD['tor'] + DAD['neck'] + .78 * DAD['R']) * DS; a = dad_rot(t); px, py = dad_pivot(t)
    return rot_pt(px, py, a, 0, -H)
def dad_pivot(t): return (slide_x(t) if t < UP + .4 else SLIDE1), GY - 92 * min(1, dad_rot(t) / LIE)
def dad(c, t):
    s = DS; y = GY; side = flip = False; st = step = 0; lean = 0.0; tilt = .02 * math.sin(t * 2); cr = 0.0; legs = 0; dy = 0
    hands = ((-.15, .8), (.15, .8)); ey, mt, lk, br = 'open', 'flat', (0, 0), 0; held_bags = False
    th = dad_theta(t)
    if th is not None:
        sp = abs(spin(t)); x, yy, k = dpos(th)
        if t < 5.5: hd = dict(eyes=blink(t, 'squint', 3), mth='teeth' if int(t * 3) % 3 else 'flat'); r = in_drum(c, DAD, th, s, t, hd=hd, lean=.24, hands=((.5, -.05), (.55, -.12)), stride=22)
        elif t < 8.4:
            hd = dict(eyes='shock', mth=speak(t, 'shout', [(6.92, 7.4)], 9) if t < 7.4 else 'o')
            r = in_drum(c, DAD, th, s, t, hd=hd, lean=.4 if t < 7.2 else -.35, hands=((.55, -.2), (.6, -.3)) if t < 7.2 else ((-.4, -.9), (.5, -.6)), stride=10 if t < 7.2 else 0, step_k=20, dy=-30 * (t > 7.2), tilt=.15 * math.sin(t * 20) * (t > 7.2), legs=30 * (t > 7.2))
        elif t < 21.5: r = in_drum(c, DAD, th, s, t, hd=dict(eyes='shock', mth='shout'), lean=-.4, hands=((-.5, -.9), (.5, -.8)), stride=0, dy=-50, legs=40, tilt=-.3)
        else:
            hd = dict(eyes=blink(t, 'happy', 3), mth=speak(t, 'smirk', [(23.05, 24.3)], 6) if t < 24.4 else 'smirk')
            r = in_drum(c, DAD, th, s, t, hd=hd, lean=.12, hands=((-.1, -.75), (.55, -.35)), stride=18, step_k=12)
        if t > 8.4 and t < 21.5: pass
        if t >= 8.65: hx, hy = head_at(DAD, r[0], r[1], r[2], 0, 0, r[3]); snowcap(c, hx + (-6 if r[3] else 4), hy - DAD['R'] * r[2] * 1.05, .9)
        if t >= 21.5: hx, hy = head_at(DAD, r[0], r[1], r[2], 0, 0, r[3]); bow(c, hx + (14 if r[3] else -14), hy - DAD['R'] * r[2] * 1.35, .25, .9)
        return
    if t < 2.8:
        x = 1120; held_bags = True; hands = ((-.24, .78), (.24, .78)); lk = (.85, 0)
        ey, mt, br = 'angry', speak(t, 'shout', [(1.32, 2.45)], 8) if t > 1.3 else 'frown', -.4
        if t < 1.3: ey, br = 'squint', -.2
        if 2.65 < t: cr = .2 * ease((t - 2.65) / .15)
    elif t < 3.3:
        x = lin(t, [(2.8, 1120), (3.3, ENTRY_L)]); side = True; st = 22; step = t * 15; ey, mt = 'squint', speak(t, 'smirk', [(2.72, 3.2)])
        if t < 2.9: side = False; cr = .2 * (1 - ease((t - 2.8) / .1)); x = 1120
    elif t < 6.5:
        if t < 5.9: x = lin(t, [(5.5, ENTRY_L), (5.9, 1150)]); side = flip = True; st = 22; step = t * 15; ey, mt = 'open', 'flat'
        else: x = 1150; ey, mt, br = 'open', speak(t, 'flat', [(5.62, 6.35)]), .5; lk = pick(t, [(5.9, (.9, 0)), (6.15, (-.8, 0)), (6.3, (.9, .1))]); hands = ((-.4, .3), (.4, .3))
        if 5.9 <= t and t >= 6.4: x = lin(t, [(6.4, 1150), (6.9, ENTRY_L)]); side = True; st = 22; step = t * 15; ey, mt = 'angry', 'teeth'
    elif t < 6.9:
        x = lin(t, [(6.4, 1150), (6.9, ENTRY_L)]); side = True; st = 22; step = t * 15; ey, mt = 'angry', 'teeth'
    elif t < 9.8:                                                                                         # flung out, into the snowbank
        u = clamp((t - 8.4) / .28); x = lerp(ENTRY_L, SB, ease(u)); dy = -150 * math.sin(math.pi * u); tilt = -2.4 * u if u < 1 else 0
        cr = .55 * u; legs = 24 * u; hands = ((-.6, -.5), (.6, -.4)) if u < 1 else ((-.55, .5), (.55, .45)); ey, mt, lk = ('shock', 'o', (0, 0)) if t < 8.8 else ('closed', 'flat', (0, 0))
        if t > 9.2: ey, mt, lk, br = 'squint', 'frown', (.8, -.1), .5
        dy += 30 * (u >= 1)
    elif t < 10.3:
        u = ease((t - 9.8) / .25); x = lin(t, [(9.95, SB), (10.3, 800)]); cr = .55 * (1 - u); side = t > 9.95; st = 18; step = -t * 13; lk = (.8, 0); ey, mt, br = 'angry', 'frown', -.4
    elif t < 11.0:
        x = 800; side = True; cr = .18 * ease((t - 10.3) / .3); lean = .3; ey, mt = 'angry', speak(t, 'shout', [(10.32, 11.0)], 9); hands = ((-.3, .2), (.4, -.2))
    elif t < WHAM:
        u = (t - 11.0) / (WHAM - 11.0); x = lerp(800, ENTRY_L, u * u); side = True; st = 36; step = t * 24; lean = .42; ey, mt = 'angry', 'teeth'; hands = ((-.5, .1), (.6, -.3))
    elif t < UP + .4:                                                                                     # the belly slide + buried
        px, py = dad_pivot(t); a = dad_rot(t); c.save(); c.translate(px, py); c.rotate(a); c.translate(-px, -py)
        hd = dict(eyes='shock', mth='shout', look=(0, 0))
        if t > CRASH: hd = dict(eyes='closed', mth='o')
        if t > 15.6: hd = dict(eyes=blink(t, 'squint', 3), mth=speak(t, 'flat', [(17.0, 17.85)]), look=(.3, -.6))
        if t > BOOP - .05 and t < 16.6: hd = dict(eyes='shock', mth='o', look=(.6, 0))
        if t > 18.3: hd = dict(eyes='open', mth='flat', look=(-.6, -.5))
        hn = ((-.15, -1.05), (.15, -1.05)) if t < CRASH + .2 else ((-.45, .3), (.45, .3))
        put(c, DAD, px, py, s, shadow=False, hands=hn, legs=8, tilt=.05 * math.sin(t * 30) * (t < CRASH), hd=hd); c.restore()
        hx, hy = dad_head(t)
        if t >= 8.65: ax, ay = rot_pt(hx, hy, a, 0, -DAD['R'] * s * 1.05); c.save(); c.translate(ax, ay); c.rotate(a); snowcap(c, 0, 0, .9); c.restore()
        if t > 13.9:
            u = clamp((t - 13.9) / .3); bx, by = rot_pt(hx, hy, a, 0, -DAD['R'] * s * 1.38); bow(c, lerp(2900, bx, u), lerp(GY - 520, by, u * u), a * u + 3 * (1 - u), .9)
        if CRASH + .1 < t < 15.4: dizzy(c, hx + 40, hy - 120, t)
        if t < CRASH:
            for k in range(4): brush(c, (px - 60 - 60 * k, py - 120 + 60 * k), (px - 180 - 90 * k, py - 120 + 60 * k), 6, 700 + k, 0, 'ink', .4)
        return
    elif t < 21.5:
        x = lin(t, [(UP + .4, SLIDE1), (21.5, ENTRY_R)]); side = flip = True; st = 22; step = t * 14; ey, mt = 'open', 'flat'; lk = (-.8, 0)
        if t > 20.6: ey, mt = 'happy', 'smirk'
    c.save(); flipx(c, x, flip)
    put(c, DAD, x, y + dy, s, shadow=dy > -60, side=side, step=step, stride=st, lean=lean, tilt=tilt, cr=cr, legs=legs, hands=hands, hd=dict(eyes=blink(t, ey, 3), mth=mt, look=lk, brow=br))
    c.restore()
    hx, hy = head_at(DAD, x, y + dy, s, cr, lean, flip)
    if held_bags or (2.8 <= t < 2.86):
        for e, col in ((-1, 'orange'), (1, 'teal')): g = hand_at(DAD, x, y + dy, s, hands, side, flip, e, cr); bag(c, g[0], g[1] + 120, col, .9)
    if t >= 8.65: snowcap(c, hx + (-6 if flip else 4), hy - DAD['R'] * s * 1.05, .9)
    if 8.75 < t < 9.8: dizzy(c, hx, hy - DAD['R'] * s * 1.5, t)
    if t >= UP + .4: bow(c, hx + (14 if flip else -14), hy - DAD['R'] * s * 1.35, .25, .9)

# ------------------------------------------------------------ the kid
def son(c, t):
    s = KS
    if t < 16.8:
        th = thk(t); sp = abs(spin(t)); fast = sp > 1.0
        if fast:
            hd = dict(eyes='happy', mth=speak(t, 'teeth', [(7.5, 8.3)], 8) if t < 9 else 'teeth')
            in_drum(c, SON, th, s, t, hd=hd, lean=.55, hands=((.6, -.25), (.62, -.3)), stride=0, dy=-46, legs=34, tilt=.05 * math.sin(t * 25))
        else:
            ey, mt = 'happy', 'teeth'
            if t < 1.2: mt = speak(t, 'teeth', [(.05, 1.15)], 8)
            if 1.3 < t < 2.6: ey, mt = 'squint', 'smirk'
            if 9.2 < t < 9.9: mt = speak(t, 'teeth', [(9.2, 9.9)], 8)
            if t > 14.0: ey, mt = ('shock', 'o') if t < 15.2 else ('happy', 'smirk')
            stride = 20 if sp > .1 else 0
            in_drum(c, SON, th, s, t, hd=dict(eyes=blink(t, ey, 44), mth=mt), lean=.16, hands=((.45, -.1), (.5, -.15)), stride=stride, step_k=14 + 6 * sp)
        return
    if t < LEAVE:
        x = lin(t, [(16.8, ENTRY_R), (17.7, 2120), (18.8, 2120), (LEAVE, ENTRY_R)]); y = GY + 30; side = 16.8 <= t < 17.7 or t >= 18.8; flip = t >= 18.8
        st = 20 if side else 0; step = t * 15; tilt = .12 * math.sin(t * 7) if t < 18.0 else .02 * math.sin(t * 2); hands = ((-.15, .8), (.15, .8))
        ey, mt, lk = ('squint', 'flat', (.8, 0)) if t < 17.7 else ('open', 'flat', (.8, 0))
        if t > 18.3: lk = (-.6, -.3)
        c.save(); flipx(c, x, flip)
        put(c, SON, x, y, s, shadow=True, side=side, step=step, stride=st, tilt=tilt, hands=hands, hd=dict(eyes=blink(t, ey, 44), mth=mt, look=lk))
        c.restore()
        if t < 17.9: hx, hy = head_at(SON, x, y, s); dizzy(c, hx, hy - SON['R'] * s * 1.5, t)
        return
    if t < 21.4:
        th = -2 * math.pi * (rev(t) - 9.25) + .2; in_drum(c, SON, th, s, t, rr=.66, hd=dict(eyes=blink(t, 'open', 44), mth='flat'), lean=.05, hands=((-.15, .8), (.15, .8)), stride=18, step_k=14)
        return
    x = lin(t, [(21.4, ENTRY_L - 10), (22.1, 900)]); side = flip = t < 22.1; st = 20 if side else 0; step = t * 15
    ey, mt, lk = 'open', 'flat', (.9, 0)
    if t > 23.0: ey, mt = 'squint', 'flat'
    c.save(); flipx(c, x, flip)
    put(c, SON, x, GY + 40, s, shadow=True, side=side, step=step, stride=st, tilt=.02 * math.sin(t * 2), hd=dict(eyes=blink(t, ey, 44), mth=mt, look=lk))
    c.restore()

# ------------------------------------------------------------ Mom
def mom(c, t):
    s = MS; y = GY - 24; side = flip = False; st = step = 0; lean = 0.0; tilt = .02 * math.sin(t * 2.2); dy = 0
    hands = ((-.15, .8), (.42, .2)); ey, mt, lk, br = 'open', 'flat', (.8, -.1), 0
    if LEAVE <= t < 21.4:
        th = -2 * math.pi * (rev(t) - 9.25) - .25; in_drum(c, MOM, th, s, t, rr=.45, hd=dict(eyes=blink(t, 'open', 7), mth='flat'), lean=.08, hands=((.42, -.05), (.15, .8)), stride=20, step_k=13)
        return
    if t < 19.0:
        x = MOMX
        if 1.3 < t < 2.6 or 7.4 < t < 8.4 or 10.3 < t < 11.0: lk = (-.9, 0); ey = 'open'
        if 11.7 < t < 13.4:
            lk = (-.9, .2); ey, mt = 'shock', 'o'; lean = -.12; hands = ((-.5, -.4), (.5, -.5)); dy = -14 * math.sin(math.pi * clamp((t - 12.1) / .9))
        if 13.4 <= t < 16.0: lk = (.9, 0); ey, mt = 'squint', 'flat'
        if 16.0 <= t < 18.3: lk = (.9, .2); ey, mt, br = 'open', 'flat', .3
        if 18.3 <= t: lk = (.8, .1); ey, mt, br = 'angry', speak(t, 'flat', [(18.32, 19.15)]), -.4; hands = ((-.15, .8), (.6, -.3))
    elif t < 21.4: x = lin(t, [(19.0, MOMX), (LEAVE, ENTRY_R)]); side = flip = True; st = 22; step = t * 15
    else:
        x = lin(t, [(21.4, ENTRY_L), (22.0, 1060)]); y = GY + 10; side = flip = t < 22.0; st = 22 if side else 0; step = t * 15; lk = (.9, 0); ey, mt = 'squint', 'flat'
        if t > 22.0: hands = ((.4, .25), (-.4, .25))
        if t > 23.6: ey, mt = 'closed', 'flat'
    c.save(); flipx(c, x, flip)
    put(c, MOM, x, y + dy, s, shadow=True, side=side, step=step, stride=st, lean=lean, tilt=tilt, hands=hands, hd=dict(eyes=blink(t, ey, 7), mth=mt, look=lk, brow=br))
    c.restore()
    if t < 19.0 and not (11.7 < t < 13.4):
        g = hand_at(MOM, x, y + dy, s, hands, side, flip, 1); bag(c, g[0], g[1] + 110, 'yellow', .75)

# ------------------------------------------------------------ the CLERK (front view only, behind the counter)
def clerk(c, t):
    ey, mt, lk = 'squint', 'flat', (-.6, .1)
    if CRASH < t < 13.8: ey, lk = 'open', (-.8, 0)
    if t > 15.05: mt = speak(t, 'flat', [(15.1, 15.95)], 6); lk = (-.8, .2)
    if t > 16.0: ey = 'squint'
    put(c, CLERK, CLX, GY - 20, CS, shadow=False, hands=((-.2, .6), (.2, .6)), tilt=.02 * math.sin(t * 1.5), hd=dict(eyes=blink(t, ey, 11), mth=mt, look=lk))

def snowfall(c, t, cx, hw):
    for k in range(80):
        r = random.Random(k + 900); x = cx - hw + ((r.random() * 2 * hw + 12 * math.sin(t * .8 + k)) % (2 * hw)); y = (r.random() * 2600 + t * 60 * r.uniform(.6, 1.2)) % 2600 - 700
        if x < DX - R - 10 or (y < DTOP - 70 and x < DX - 30): c.arc(x, y, r.uniform(3, 7), 0, 7); c.set_source_rgb(*C['paper']); c.fill()

# ------------------------------------------------------------ camera + frame
CAMX = [(0, 1430), (2.6, 1410), (3.3, 1440), (5.5, 1430), (6.4, 1380), (6.9, 1420), (8.4, 1380), (8.8, 1270), (9.8, 1240), (10.4, 1130), (11.0, 1150), (WHAM, 1450),
        (12.2, 1900), (CRASH, 2600), (TIP, 3000), (14.6, 3220), (15.6, 3230), (BOOP, 2800), (17.0, 2420), (18.2, 2260), (19.0, 2150), (LEAVE, 1820), (21.4, 1500),
        (22.2, 1430), (T, 1410)]
CAMZ = [(0, .86), (2.6, .86), (5.5, .86), (6.9, .88), (8.4, .84), (9.8, .84), (10.4, .8), (11.0, .8), (WHAM, .82), (CRASH, .8), (TIP, .74), (15.4, .75), (BOOP, .84),
        (17.0, .82), (18.2, .82), (LEAVE, .84), (21.4, .86), (22.2, .88), (T, .94)]
SUBS = [(0, 1.2, '"WHEEE!!"', 124), (1.3, 2.5, '"OUT. NOW."', 106), (2.7, 3.3, '"Easy."', 92), (5.6, 6.4, '"...how?"', 76), (6.9, 7.4, '"HUP!!"', 146),
        (7.5, 8.3, '"FASTER!!"', 140), (8.55, 9.1, 'FWUMP!', 120), (9.2, 9.9, '"AGAIN!!"', 124), (10.3, 11.05, '"THAT\'S IT!!"', 150), (WHAM, 12.0, 'WHAM!!', 150),
        (12.05, 13.2, 'WHOOOSH!!', 140), (CRASH, 14.0, 'CRASH!!', 156), (THUD, 15.0, 'THUD.', 100), (15.1, 16.0, '"...gift wrap?"', 80), (BOOP, 16.7, 'boop.', 64),
        (17.0, 17.9, '"...I\'m OK."', 66), (18.3, 19.2, '"We\'re LEAVING."', 100), (23.05, 24.5, '"...wheee."', 74)]
def fast(t):
    if 8.4 < t < 8.7 or OUT3 - .05 < t < CRASH or 11.0 < t < WHAM + .1: return 1.0
    if CRASH < t < THUD: return .6
    return clamp((abs(spin(t)) - .9) / .6)
def SM(fn, c, t): M.smooth(sys.modules[__name__], fn, c, t)
def draw_subs(c, t):
    for a, b, st, sz in SUBS:
        if a <= t < b: sub(c, st, 1450, sz, clamp((t - a) / .16) * .6 + .4)
def render(f): return M.frame(lambda t, grain: render_t(t, grain, False), f / FPS, FPS, fast, draw_subs)
def render_t(t, grain=True, subs=True):
    ink.BOIL[0] = int(t * 2); s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
    cx, z = spline(t, CAMX), spline(t, CAMZ); cy = 900 - 40 * (z - 1.1); hw = 540 / z + 60; vis = lambda a, b: b > cx - hw and a < cx + hw
    q = .9 * math.exp(-max(0, t - WHAM) * 4) * (t > WHAM) + 1.0 * math.exp(-max(0, t - CRASH) * 3) * (t > CRASH) + .5 * math.exp(-max(0, t - THUD) * 5) * (t > THUD) + .4 * math.exp(-max(0, t - 8.65) * 6) * (t > 8.65)
    sx, sy = 9 * q * math.sin(t * 47), 8 * q * math.sin(t * 39 + 1)
    c.save(); c.translate(540 + sx, 960 + sy); c.scale(z, z); c.translate(-cx, -cy)
    if vis(-1200, DX): sky(c, t)
    if vis(DX, 4300): store(c, t)
    ceiling(c)
    ground_out(c, t); floor_in(c, t)
    if vis(-1200, DX): lamp(c, t); car(c)
    facade(c, t)
    if vis(CTR0 - 200, 4300): SM(clerk, c, t); counter(c, t)
    if vis(1700, 2700) and not (LEAVE <= t < 21.4) and t < 21.4: SM(mom, c, t)
    drum_back(c, t); wings(c, t, False)
    # characters in the drum: back ones first
    dl = []
    th = dad_theta(t)
    if th is not None: dl.append((math.sin(th), dad))
    if t < 16.8: dl.append((math.sin(thk(t)), son))
    if LEAVE <= t < 21.4: dl += [(math.sin(-2 * math.pi * (rev(t) - 9.25) - .25), mom), (math.sin(-2 * math.pi * (rev(t) - 9.25) + .2), son)]
    for d_, fn in sorted(dl, key=lambda q: q[0]):
        if d_ < 0: SM(fn, c, t)
    for d_, fn in sorted(dl, key=lambda q: q[0]):
        if d_ >= 0: SM(fn, c, t)
    wings(c, t, True); drum_front(c, t)
    snowbank(c, t); bags_ground(c, t)
    if th is None: SM(dad, c, t)
    if not (t < 16.8) and not (LEAVE <= t < 21.4): SM(son, c, t)
    if t >= 21.4: SM(mom, c, t)
    if vis(PYR - 800, PYR + 400): presents(c, t)
    if vis(2200, 3700): tree(c, t); gift(c, *big_box(t)[:2], 120, 120, 'yellow', 'brick', big_box(t)[2], bow=t < 13.9)
    if vis(2200, 3700): ornament(c, t)
    snowfall(c, t, cx, hw)
    puff(c, t, 8.66, SB, GY - 60, 16, .6, 'paper', 3); puff(c, t, CRASH, 2760, GY - 160, 14, .7, 'paper', 5); puff(c, t, THUD, 3560, GY - 300, 12, .6, 'paper', 7)
    rings(c, t, BOOP, 2810, GY - 120, .5); rings(c, t, WHAM, ENTRY_L, GY - 300, .45)
    c.restore()
    for x, k in ((-700, 1), (300, 0), (1300, 2), (2200, 1), (3000, 0), (3800, 2)):                         # dark foreground silhouettes slide faster
        px = 540 + (x - cx * 1.45) * z + 300
        if -300 < px < 1400:
            if k == 0:
                shape(c, [(px - 70, 1930), (px - 60, 1690), (px + 60, 1690), (px + 70, 1930)], 'ink', 0, 2100); flat(c, [(px - 110, 1700), (px + 110, 1700), (px + 90, 1650), (px - 90, 1650)], 'ink')
            elif k == 1:
                for dx, r in ((-70, 90), (40, 110), (130, 80)): c.arc(px + dx, 1810, r, 0, 7); c.set_source_rgb(*C['ink']); c.fill()
                for dx, r in ((-60, 34), (50, 40)): c.arc(px + dx, 1726, r, 3.3, 6.1); c.set_source_rgb(*C['paper']); c.fill()
            else:
                brush(c, (px, 1930), (px, 1560), 30, 2102, 0, 'ink', .9); shape(c, [(px - 50, 1560), (px + 50, 1560), (px + 30, 1520), (px - 30, 1520)], 'ink', 0, 2103)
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
