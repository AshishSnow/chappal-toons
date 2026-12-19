"""INK one-shot: "JUST A FEW THINGS" (ink_list). ONE continuous take, left to right, through a cutaway house on a snowy
December morning: the teal kitchen (table + hanging lamp + advent calendar, the kid writing his letter to Santa) -> the
brick hallway (stairs, photos, coats, Mom with the laundry basket) -> the open side door -> the snowy front yard with the
red mailbox (TO SANTA) on the right.
Carriers: the kid's yellow list rolling out of the house with the cat riding it, the kid chasing it, Dad's giant white
roll flying round and round him until he is wrapped like a present, Mom's tiny sticky note.
What falls stays (the yellow list across the whole floor and yard, the basket + socks, wrapped Dad in the snow)."""
import sys, subprocess
from ink import *
import ink
from ink_whisper import key, pick, spline, words
from ink_cocoa import put, blob
from ink_airport import lin, flipx, cat_head
from ink_rink import speak, blink, hand_w, mug
NAME = 'ink_list'; FPS = 24; T = 24.6; N = int(T * FPS)
GY = 1275; BK = 1150; LANE = GY + 52                       # feet line / back wall / the list lies here (in front)
KS, MS, DS = .64, .66, .68
TAB0, TAB1, TTOP = 110, 520, GY - 122                      # kitchen table
KX0 = 320; DX0 = 730; MOMX = 1250; WALL = 1540; DOORX = 1480
WX = 1760                                                  # where Dad gets wrapped
MB = 2350; KEND = 2215; MOMEND = 2485                      # mailbox, kid at the mailbox, Mom posts from the right
TRIP = 13.7; FALL = 15.6; LAND = 16.0; POST = 21.05

# ------------------------------------------------------------ the kid's list
RX = [(0, 575), (4.5, 575), (5.0, 650), (7.4, 1450), (8.2, 1720), (9.6, 2285), (9.9, 2296)]
def rx(t): return key(t, RX[4:]) if t > 8.2 else lin(t, RX)
def rr(t): return max(28, 44 - (rx(t) - 575) / 125)
ITEMS = ['BIKE', 'ROBOT', 'DRUM', 'PUPPY', 'GAMES', 'ROCKET', 'SKATES', 'DINO', 'LASER', 'TRAIN', 'DRONE', 'KITTEN', 'SLIME', 'TENT', 'MAGIC',
         'GUITAR', 'CANDY', 'BOAT', 'ROBOT 2', 'JETPACK', 'PONY']
def strip(c, a, b, y=LANE, col='yellow', sd=0, txt=ITEMS, th=30):
    if b <= a + 2: return
    flat(c, [(a, y - th / 2), (b, y - th / 2), (b, y + th / 2), (a, y + th / 2)], col)
    brush(c, (a, y - th / 2), (b, y - th / 2), 5, 1500 + sd, 0, 'ink', .8); brush(c, (a, y + th / 2), (b, y + th / 2), 5, 1501 + sd, 0, 'ink', .8)
    c.select_font_face('Lilita One'); c.set_font_size(20)
    for k, x in enumerate(range(int(a) + 30, int(b) - 60, 120)):
        c.move_to(x, y + 8); c.set_source_rgb(*C['navy']); c.show_text(txt[(k + sd) % len(txt)])
        brush(c, (x + 80, y - 2), (x + 104, y + 3), 3, 1502 + k, .1, 'navy', .5)
def roll(c, x, y, r, ang, col='yellow', sd=0):
    shape(c, blob(x, y, r, 1510 + sd, 10, 1, 1), col, 7, 1511 + sd)
    for f in (.62, .3): c.arc(x, y, r * f, ang, ang + 4.4); c.set_source_rgb(*C['ink']); c.set_line_width(3.5); c.stroke()
    brush(c, (x, y), (x + r * .9 * math.cos(ang), y + r * .9 * math.sin(ang)), 4, 1512 + sd, 0, 'navy', .6)
def kid_list(c, t):
    # sheet on the table, over the edge, down to the floor, along the floor
    flat(c, [(KX0 - 40, TTOP - 10), (TAB1 + 5, TTOP - 10), (TAB1 + 10, TTOP + 8), (KX0 - 50, TTOP + 8)], 'yellow'); brush(c, (KX0 - 50, TTOP + 8), (TAB1 + 10, TTOP + 8), 4, 1520, 0, 'ink', .8)
    shape(c, [(TAB1 - 6, TTOP - 4), (TAB1 + 28, TTOP + 10), (TAB1 + 42, LANE - 14), (TAB1 + 8, LANE - 14)], 'yellow', 6, 1521)
    for k in range(5): brush(c, (TAB1 + 8, TTOP + 30 + 36 * k), (TAB1 + 26, TTOP + 36 + 36 * k), 3, 1522 + k, 0, 'navy', .5)
    x = rx(t)
    if t < 10.2: strip(c, TAB1 + 20, x); roll(c, x, LANE - rr(t), rr(t), (x - 575) / 34)
    else: strip(c, TAB1 + 20, 2296)
    if t < 4.6:                                                                   # the curly pile at the foot of the table grows
        for k in range(3): c.arc(560 + 18 * k, LANE - 22 - 8 * k, 20 + 4 * k, 3.6, 7.6); c.set_source_rgb(*C['ink']); c.set_line_width(5); c.stroke()

# ------------------------------------------------------------ set
def interior(c, t, cx, hw):
    flat(c, [(-900, -900), (780, -900), (780, BK), (-900, BK)], 'teal'); flat(c, [(780, -900), (WALL, -900), (WALL, BK), (780, BK)], 'brick')
    for x in range(800, WALL, 46): brush(c, (x, -600), (x, BK), 4, 1600 + x, 0, 'ink', .14)
    flat(c, [(-900, BK - 150), (780, BK - 150), (780, BK), (-900, BK)], 'paper'); brush(c, (-900, BK - 150), (780, BK - 150), 7, 1601, 0, 'ink', .7)      # wainscot
    for x in range(-880, 780, 70): brush(c, (x, BK - 140), (x, BK - 6), 3, 1602 + x, 0, 'ink', .3)
    for xa, xb in ((-900, 780), (790, WALL)):                                    # garland + lights along the top
        pts = [(x, 330 + 30 * math.sin((x - xa) / 90)) for x in range(xa, xb, 30)]; line(c, pts, 16, 1603 + xa, 'ink', .8)
        for k, (x, y) in enumerate(pts[::3]): c.arc(x, y + 14, 9, 0, 7); c.set_source_rgb(*C[('yellow', 'orange', 'paper')[(k + int(t * 2)) % 3]]); c.fill()
    # kitchen
    window(c, -380, 470, 300, 460, t * 2)
    for x in (-430, -50): flat(c, [(x, 470), (x + 40, 470), (x - 360, BK), (x - 420, BK)], 'yellow', .0)
    box(c, -500, 520, 60, 600, 'paper', 9, 1610)                                 # fridge edge
    box(c, 60, 700, 260, 26, 'brick', 8, 1611)                                   # jar shelf
    for k, col in enumerate(('yellow', 'orange', 'paper', 'teal')): shape(c, [(80 + 62 * k, 700), (120 + 62 * k, 700), (124 + 62 * k, 640), (76 + 62 * k, 640)], col, 6, 1612 + k); box(c, 78 + 62 * k, 622, 46, 18, 'ink', 4, 1616 + k)
    c.arc(250, 470, 62, 0, 7); c.set_source_rgb(*C['paper']); c.fill(); c.arc(250, 470, 62, 0, 7); c.set_source_rgb(*C['ink']); c.set_line_width(9); c.stroke()      # clock
    brush(c, (250, 470), (250, 430), 6, 1620); brush(c, (250, 470), (280, 482), 6, 1621)
    box(c, 430, 520, 290, 290, 'paper', 9, 1622); words(c, 'DECEMBER', 575, 560, 28, 'brick')        # advent calendar
    for j in range(4):
        for i in range(6):
            d = j * 6 + i + 1; bx, by = 450 + 44 * i, 580 + 54 * j; box(c, bx, by, 38, 46, 'brick' if d <= 19 else 'yellow', 3, 1630 + d)
            if d <= 19: brush(c, (bx + 8, by + 23), (bx + 30, by + 23), 3, 1680 + d, 0, 'paper', .6)
    brush(c, (320, -900), (320, 600), 5, 1700, 0, 'ink', .8); shape(c, [(250, 600), (390, 600), (430, 680), (210, 680)], 'yellow', 9, 1701)     # hanging lamp
    flat(c, [(225, 690), (415, 690), (600, TTOP), (60, TTOP)], 'yellow', .14)
    # doorway between kitchen and hall
    box(c, 760, 560, 40, BK - 560, 'paper', 9, 1702)
    # hall: stairs, photos, coats
    P = [(820, BK)]
    for k in range(8): P += [(820 + 52 * k, BK - 60 * k), (820 + 52 * k, BK - 60 * (k + 1))]
    P += [(1236, BK - 480), (1236, BK)]; shape(c, P, 'navy', 8, 1710)
    line(c, [(830, BK - 160), (1250, BK - 640)], 14, 1711, 'paper', .7)
    for k in range(8): brush(c, (850 + 52 * k, BK - 60 * k - 70), (850 + 52 * k, BK - 60 * k - 165), 6, 1712 + k, 0, 'paper', .8)
    for k, (x, y, w_, h_) in enumerate(((1280, 600, 90, 110), (1390, 640, 70, 80), (1300, 760, 70, 70))):
        box(c, x, y, w_, h_, 'yellow', 8, 1720 + k); box(c, x + 12, y + 12, w_ - 24, h_ - 24, 'teal' if k % 2 else 'paper', 5, 1724 + k)
    brush(c, (1260, 880), (1460, 880), 10, 1728, 0, 'ink', .9)
    for k, col in enumerate(('teal', 'orange', 'navy')): shape(c, [(1285 + 62 * k, 885), (1320 + 62 * k, 885), (1340 + 62 * k, 1060), (1265 + 62 * k, 1060)], col, 8, 1730 + k)
    # side wall with the open door
    flat(c, [(WALL - 20, -900), (WALL + 30, -900), (WALL + 30, GY - 330), (WALL - 20, GY - 330)], 'ink')
    box(c, DOORX - 70, GY - 340, 150, 24, 'paper', 8, 1740)
    flat(c, [(DOORX - 60, GY - 316), (WALL + 30, GY - 316), (WALL + 30, GY + 10), (DOORX - 60, GY + 10)], 'paper', .55)
    shape(c, [(DOORX - 70, GY - 320), (DOORX - 10, GY - 336), (DOORX - 10, GY + 20), (DOORX - 70, GY)], 'teal', 8, 1741)                 # the door, swung in
    c.arc(DOORX - 22, GY - 160, 7, 0, 7); c.set_source_rgb(*C['yellow']); c.fill()
def outside(c, t, cx):
    c.save(); c.rectangle(WALL + 30, -2000, 6000, 2000 + BK); c.clip()
    flat(c, [(0, -900), (6000, -900), (6000, BK), (0, BK)], 'teal')
    c.save(); c.translate((cx - 2000) * .5, 0)
    c.arc(2700, 300, 90, 0, 7); c.set_source_rgba(*C['yellow'], .35); c.fill(); c.arc(2700, 300, 60, 0, 7); c.set_source_rgb(*C['yellow']); c.fill()
    for k in range(8):
        r = random.Random(k + 20); x = 1200 + k * 420 + r.uniform(-50, 50); y = r.uniform(140, 480); s = r.uniform(.8, 1.3)
        flat(c, [(x + 110 * s * math.cos(a), y + 30 * s * math.sin(a)) for a in [q * math.pi / 6 for q in range(12)]], 'paper', .5)
    for k in range(12):
        r = random.Random(k * 5 + 3); x = 1300 + k * 280 + r.uniform(-30, 30); w_ = r.uniform(160, 230); h = r.uniform(130, 220); top = BK - 50 - h
        flat(c, [(x, BK), (x, top + 55), (x + w_ / 2, top), (x + w_, top + 55), (x + w_, BK)], 'navy', .5); flat(c, [(x - 10, top + 60), (x + w_ / 2, top - 6), (x + w_ + 10, top + 60), (x + w_ / 2, top + 26)], 'paper', .8)
        if r.random() < .6: flat(c, [(x + w_ * .3, top + 100), (x + w_ * .52, top + 100), (x + w_ * .52, top + 140), (x + w_ * .3, top + 140)], 'yellow', .6)
    c.restore()
    for k in range(22):
        r = random.Random(k * 11 + 2); x = 1500 + k * 150 + r.uniform(-40, 40); h = r.uniform(200, 330)
        flat(c, [(x - 66, BK), (x - 28, BK - h * .55), (x - 44, BK - h * .55), (x, BK - h), (x + 44, BK - h * .55), (x + 28, BK - h * .55), (x + 66, BK)], 'ink', .5)
        flat(c, [(x, BK - h), (x + 28, BK - h * .72), (x, BK - h * .78), (x - 28, BK - h * .72)], 'paper', .7)
    for x in range(1580, 3600, 64): shape(c, [(x, BK + 4), (x, BK - 105), (x + 20, BK - 124), (x + 40, BK - 105), (x + 40, BK + 4)], 'paper', 6, 1800 + x // 64)
    for y in (BK - 85, BK - 36): brush(c, (1560, y), (3600, y), 7, 1799 + y, 0, 'ink', .7)
    c.restore()
    # the eave of the roof over the door + icicles
    shape(c, [(WALL - 30, 520), (WALL + 300, 640), (WALL + 300, 690), (WALL - 30, 590)], 'navy', 10, 1810); flat(c, [(WALL - 30, 515), (WALL + 310, 630), (WALL + 316, 664), (WALL + 150, 600), (WALL - 30, 560)], 'paper')
    for k in range(6): x0 = WALL + 30 + 46 * k; y0 = 600 + 13 * k * 46 / 50; flat(c, [(x0, y0), (x0 + 18, y0 + 6), (x0 + 8, y0 + 40 + 16 * (k % 3))], 'paper')
    shape(c, [(WALL + 30, GY - 340), (WALL + 60, GY - 340), (WALL + 60, GY + 6), (WALL + 30, GY + 6)], 'brick', 7, 1811)
def pine(c, x, h):
    brush(c, (x, GY - 20), (x, GY - 120), 26, 1820, 0, 'brick', .9)
    for k, (w_, y) in enumerate(((190, GY - 110), (150, GY - 260), (110, GY - 400))):
        shape(c, [(x - w_, y), (x, y - 220), (x + w_, y)], 'ink', 8, 1821 + k); flat(c, [(x - w_ * .7, y - 30), (x, y - 210), (x + w_ * .75, y - 34), (x + w_ * .3, y - 60), (x - w_ * .2, y - 44)], 'paper')
def sled(c):
    c.save(); c.translate(1950, BK + 10); c.rotate(-.35); shape(c, [(0, 0), (150, 0), (165, -30), (10, -34)], 'orange', 8, 1830); brush(c, (-10, 8), (175, 8), 8, 1831, .05); c.restore()
def ground(c, cx, hw):
    flat(c, [(-900, BK), (WALL + 30, BK), (WALL + 30, 2900), (-900, 2900)], 'skin')                 # wood floor
    for y in range(BK + 40, 2000, 70): brush(c, (-900, y), (WALL + 20, y), 4, 1840 + y, 0, 'ink', .25)
    brush(c, (-900, BK + 2), (WALL + 30, BK + 2), 9, 1849, 0, 'ink', .8)
    shape(c, [(860, GY - 50), (1380, GY - 50), (1420, GY + 110), (820, GY + 110)], 'navy', 7, 1850)    # hall rug
    flat(c, [(-300, BK + 10), (-60, BK + 10), (-500, 1800), (-860, 1800)], 'yellow', .16)
    flat(c, [(WALL + 30, BK), (6000, BK), (6000, 2900), (WALL + 30, 2900)], 'paper')                 # snow
    brush(c, (WALL + 30, BK + 2), (6000, BK + 2), 7, 1851, 0, 'navy', .5); brush(c, (WALL + 30, BK), (WALL + 30, 2900), 9, 1852, 0, 'ink', .6)
    for k in range(26):
        r = random.Random(k * 3 + 7); x = r.uniform(WALL + 80, 3400); y = r.uniform(BK + 40, 1850)
        if abs(x - cx) < hw + 300: brush(c, (x, y), (x + r.uniform(60, 160), y + r.uniform(-6, 6)), r.uniform(3, 6), 1860 + k, .05, 'teal', .3)
def table(c):
    shape(c, [(TAB0 - 20, TTOP - 14), (TAB1 + 20, TTOP - 14), (TAB1 + 10, TTOP + 12), (TAB0 - 10, TTOP + 12)], 'brick', 9, 1900)
    for x in (TAB0 + 10, TAB1 - 30): box(c, x, TTOP + 12, 22, GY - TTOP - 12, 'brick', 7, 1901 + x)
def mailbox(c, t):
    box(c, MB - 12, GY - 250, 24, 250, 'ink', 6, 1910)
    shape(c, [(MB - 66, GY - 240), (MB - 66, GY - 318), (MB - 40, GY - 344), (MB + 40, GY - 344), (MB + 66, GY - 318), (MB + 66, GY - 240)], 'brick', 9, 1911, [(MB + 10, GY - 360), (MB + 90, GY - 360), (MB + 90, GY - 230), (MB + 20, GY - 230)])
    shape(c, [(MB - 40, GY - 262), (MB - 40, GY - 312), (MB + 40, GY - 312), (MB + 40, GY - 262)], 'brick', 7, 1912); brush(c, (MB - 22, GY - 300), (MB + 22, GY - 300), 6, 1913, 0, 'ink', .7)
    flat(c, [(MB - 60, GY - 344), (MB + 60, GY - 344), (MB + 50, GY - 360), (MB - 50, GY - 360)], 'paper')
    up = ease((t - POST - .1) / .25); a = lerp(0, -math.pi / 2, up); c.save(); c.translate(MB + 66, GY - 260); c.rotate(a); shape(c, [(0, -6), (70, -6), (70, -40), (48, -40), (48, -12), (0, -12)], 'orange', 6, 1914); c.restore()
    shape(c, [(MB - 70, GY - 160), (MB + 70, GY - 160), (MB + 66, GY - 108), (MB - 66, GY - 108)], 'paper', 7, 1915); words(c, 'TO SANTA', MB, GY - 122, 30, 'brick')

# ------------------------------------------------------------ the cat (rides the list)
def cat_body(c, x, y, s, t, ey, lk, sit=True):
    c.save(); c.translate(x, y); c.scale(s, s); shape(c, blob(0, -24, 46, 5, 9, 1.05, .55), 'orange', 7, 1930)
    brush(c, (-40, -18), (-74, -46 + 8 * math.sin(t * 5)), 10, 1931, .2, 'orange'); c.translate(26, -56); cat_head(c, t, .75, ey, lk); c.restore()
def cat(c, t):
    if t < 5.0:
        cat_body(c, 640, LANE + 6, 1, t, 'closed' if t < 4.55 else 'shock', (-.8, 0))
    elif t < 5.4:
        u = (t - 5.0) / .4; x0 = 640; x1 = rx(5.4); cat_body(c, lerp(x0, x1, u), lerp(LANE + 6, LANE - 2 * rr(5.4), u) - 130 * math.sin(math.pi * u), 1, t, 'shock', (.8, 0))
    elif t < 9.65:
        x = rx(t); b = 8 * math.sin(t * 13); c.save(); c.translate(x, LANE - 2 * rr(t)); c.rotate(.12 * math.sin(t * 9)); cat_body(c, 0, b * .3, 1, t, 'happy' if t > 6.8 else 'open', (.8, 0)); c.restore()
    elif t < 10.05:
        u = (t - 9.65) / .4; cat_body(c, lerp(rx(9.65), MB, u), lerp(LANE - 2 * rr(9.65), GY - 360, u) - 120 * math.sin(math.pi * u), 1, t, 'open', (.8, -.2))
    elif t < 23.2:
        ey = 'shock' if LAND < t < 17.0 else 'closed' if 17.6 < t < 21.0 else 'open'; cat_body(c, MB, GY - 358 - (16 if LAND < t < 16.4 else 0), .95, t, ey, (-.8, .2))
    else:
        u = clamp((t - 23.2) / .45); tx, ty = WX + 230, LANE - 118; cat_body(c, lerp(MB, tx, u), lerp(GY - 358, ty, u) - 140 * math.sin(math.pi * u), .95, t, 'happy' if u >= 1 else 'open', (-.8, 0))

# ------------------------------------------------------------ the kid
def kx(t):
    if t < 6.0: return KX0
    return key(t, [(6.0, KX0), (6.4, 560), (9.9, KEND - 20), (10.15, KEND)])
def pencil(c, g, a=-1.0):
    q = (g[0] + 46 * math.cos(a), g[1] + 46 * math.sin(a)); brush(c, g, q, 13, 1950, 0, 'ink', .9); brush(c, g, q, 6, 1951, 0, 'yellow', .9); brush(c, (q[0] - 4 * math.cos(a), q[1] - 4 * math.sin(a)), q, 7, 1952, 0, 'orange', .9)
def son(c, t):
    x = kx(t); y = GY - 25 if t < 6.2 else GY; side = False; flip = False; st = step = 0; lean = 0; tilt = .02 * math.sin(t * 2.6)
    hands = ((-.15, .8), (.15, .8)); ey, mt, lk, br = 'open', 'flat', (0, 0), 0; pen = None; hold = False
    if t < 6.0:
        sc = 1 if (t < 2.3 or 3.9 < t < 4.5) else 0; wob = .06 * math.sin(t * (40 if 3.9 < t < 4.5 else 22)) * sc
        hands = ((-.02, .42), (.3 + wob, .4 + .03 * math.sin(t * 31) * sc)); pen = -1.2
        if t < 2.3: ey, mt, lk = 'happy', speak(t, 'smirk', [(.05, 2.2)]), (.3, .7)
        elif t < 3.85: ey, mt, lk, br = 'open', 'flat', (.9, -.3), .4
        elif t < 4.5: ey, mt, lk, br = 'squint', speak(t, 'teeth', [(3.9, 4.45)], 9), (.3, .7), -.4
        else: ey, mt, lk, br = 'shock', 'o', (.9, .4), -.5; hands = ((-.5, .2), (.5, .1))
    elif t < 10.15:
        side = True; lean = .22; st = 28; step = t * 22; hands = ((.55, -.25), (-.3, .45)); ey, mt = 'shock', 'o'
        if 8.3 < t < 9.4: ey, mt = 'happy', speak(t, 'shout', [(8.3, 9.3)], 9); hands = ((.55, -.25), (.2, -.75)); pen = -1.6
        if t > 9.9: lean = .1; st = 10
    elif t < 11.6:                                                     # tries to stuff it in
        side = True; hold = True; u = (t - 10.15) / .3; push = .12 * max(0, math.sin((t - 10.5) * 9)) * (t > 10.5)
        hands = ((lerp(.3, .62 + push, clamp(u)), lerp(.5, -.05, clamp(u))), (lerp(.2, .6 + push, clamp(u)), lerp(.5, .1, clamp(u)))); lean = .06 + push * .6
        ey, mt = ('squint', 'teeth') if t < 10.4 or push > .02 else ('open', speak(t, 'flat', [(10.45, 11.4)])); lk = (.4, 0)
    else:
        hold = True; hands = ((-.2, .35), (.2, .35))
        if t < 13.6: ey, mt, lk = 'squint', 'flat', (-.9, 0)
        elif t < LAND: ey, mt, lk = 'shock', 'o', (-.9, .1)
        elif t < 16.8: ey, mt, lk = 'shock', 'flat', (-.6, .8)
        elif t < 18.1: ey, mt, lk, br = 'squint', speak(t, 'flat', [(16.9, 17.95)]), (-.6, .8), .7; tilt = -.08
        elif t < 20.0: ey, mt, lk = 'open', 'flat', (.9, -.2)
        elif t < 21.7: ey, mt, lk = 'open', 'o' if t > POST else 'flat', (.9, -.3)
        elif t < 22.9: ey, mt, lk = 'happy', speak(t, 'smirk', [(21.8, 22.8)]), (.2, .6); pen = -1.1; hands = ((-.2, .35), (.3 + .05 * math.sin(t * 30), .3))
        else: ey, mt, lk, br = 'squint', 'smirk', (-.6, .8), .3
    c.save(); flipx(c, x, flip)
    put(c, SON, x, y, KS, shadow=True, hd=dict(eyes=blink(t, ey, 44), mth=mt, look=lk, brow=br), side=side, lean=lean, tilt=tilt, step=step, stride=st, hands=hands)
    g = hand_w(SON, x, y, KS, hands, side, 1, lean, step=step, stride=st)
    if pen is not None and not hold: pencil(c, g, pen)
    if hold:
        g0 = hand_w(SON, x, y, KS, hands, side, -1, lean); hx_, hy_ = (g[0] + g0[0]) / 2 + (10 if side else 0), (g[1] + g0[1]) / 2
        brush(c, (2296, LANE), (hx_, hy_ + 20), 22, 1960, 0, 'yellow', .9); roll(c, hx_, hy_, 28, t * .2)
        if pen is not None: pencil(c, (hx_ + 10, hy_ - 20), pen)
    c.restore()

# ------------------------------------------------------------ Mom
def basket(c, x, y, socks=True):
    shape(c, [(x - 70, y - 60), (x + 70, y - 60), (x + 56, y + 10), (x - 56, y + 10)], 'teal', 8, 1970)
    for k in range(3): brush(c, (x - 60, y - 40 + 18 * k), (x + 60, y - 40 + 18 * k), 4, 1971 + k, 0, 'ink', .4)
    shape(c, blob(x - 20, y - 70, 38, 1975, 8, 1.3, .5), 'paper', 6, 1976); shape(c, blob(x + 30, y - 74, 30, 1977, 8, 1.2, .55), 'orange', 6, 1978)
SOCK = [(1, 1150, 6.4, 1080, LANE + 40, 'yellow'), (2, 1150, 6.45, 1230, LANE + 70, 'orange'), (3, 1150, 6.5, 990, LANE + 90, 'paper')]
def socks(c, t):
    for i, x0, t0, x1, y1, col in SOCK:
        if t < t0: continue
        u = clamp((t - t0) / .55); x = lerp(x0, x1, u); y = lerp(GY - 250, y1, u) - 260 * math.sin(math.pi * u)
        c.save(); c.translate(x, y); c.rotate(u * 7 * (1 if i % 2 else -1) if u < 1 else .3 * i); shape(c, [(-10, -24), (10, -24), (10, 6), (30, 10), (30, 22), (-10, 22)], col, 6, 1980 + i); c.restore()
MX = [(0, MOMX + 120), (5.0, MOMX + 120), (6.2, 1150), (7.95, 1150), (8.3, 1250), (12.0, 1250), (13.0, 1460), (17.4, 1460), (19.9, MOMEND)]
def mom(c, t):
    x = lin(t, MX); y = GY; side = flip = False; st = step = 0; lean = 0; tilt = .02 * math.sin(t * 2); dy = 0
    hands = ((-.15, .8), (.15, .8)); ey, mt, lk, br = 'open', 'flat', (0, 0), 0; carry = t < 8.15; note = False
    if carry: hands = ((-.35, .42), (.35, .42))
    if t < 5.0: ey, mt, lk = 'open', 'flat', (.0, .6); tilt = .06
    elif t < 6.2: side = flip = True; st = 20; step = t * 13; ey = 'open'; hands = ((.35, .45), (.45, .45))
    elif t < 6.85:
        u = (t - 6.3) / .45; dy = -150 * math.sin(math.pi * clamp(u)); ey, mt, br = 'shock', 'shout', -.7; hands = ((-.7, -.3), (.7, -.35)); lk = (0, .8)
    elif t < 7.95: ey, mt, lk, br = 'angry', speak(t, 'shout', [(6.9, 7.85)], 9), (-.9, 0), -.6; hands = ((-.6, .1), (.15, .8))
    elif t < 8.3: side = True; st = 20; step = t * 13; ey = 'squint'; hands = ((.4, .5), (.5, .6)) if t < 8.15 else ((-.15, .8), (.15, .8))
    elif t < 12.0: ey, mt, lk = 'squint', 'flat', (.8, 0); hands = ((-.3, .45), (.3, .45))
    elif t < 13.0: side = True; st = 20; step = t * 13; ey = 'open'
    elif t < 17.4:
        hands = ((-.3, .45), (.3, .45)); lk = (.9, 0)
        if t < 13.6: ey, mt, br = 'squint', 'flat', .6
        elif t < LAND + .3: ey, mt = 'shock', 'o'
        else: ey, mt, br = 'squint', 'smirk', .5; hands = ((-.15, .8), (.15, .8)) if t > 17.0 else hands
    elif t < 19.9: side = True; st = 24; step = t * 14; ey, mt = 'squint', 'smirk'; note = t > 18.6; hands = ((.15, .55), (.45, -.1)) if note else ((.15, .55), (-.15, .6))
    else:
        note = t < POST
        if t < 21.0: ey, mt, lk = 'squint', speak(t, 'smirk', [(19.95, 20.9)]), (-.7, 0); hands = ((-.15, .8), (.62, -.55))
        elif t < 21.4: u = ease((t - 21.0) / .1); ey, mt, lk = 'squint', 'smirk', (-.9, -.2); hands = ((lerp(-.15, -.8, u), lerp(.8, -.05, u)), (.15, .8)); note = t < POST + .02
        else: ey, mt, lk = ('happy', 'smirk', (-.8, .3)) if t < 23.2 else ('closed' if t > 23.6 else 'squint', 'smirk', (-.8, .6)); hands = ((-.15, .8), (.15, .8))
    c.save(); flipx(c, x, flip)
    put(c, MOM, x, y + dy, MS, shadow=dy > -40, side=side, step=step, stride=st, lean=lean, tilt=tilt, hands=hands, hd=dict(eyes=blink(t, ey, 7), mth=mt, look=lk, brow=br))
    if carry and not 6.3 < t < 6.85:
        a = hand_w(MOM, x, y + dy, MS, hands, side, -1); b = hand_w(MOM, x, y + dy, MS, hands, side, 1); basket(c, (a[0] + b[0]) / 2 + (20 if side else 0), (a[1] + b[1]) / 2 + 30)
    if note:
        e = -1 if 21.0 <= t else 1; g = hand_w(MOM, x, y, MS, hands, side, e if not side else 1)
        box(c, g[0] - 26, g[1] - 62, 56, 52, 'yellow', 5, 1990); words(c, 'NAP', g[0] + 2, g[1] - 28, 20, 'ink')
    c.restore()
    if 6.3 < t < 6.85:                                                  # the basket hangs in the air for a moment
        basket(c, x, GY - 250 - 120 * math.sin(math.pi * clamp((t - 6.3) / .45)))
    if t >= 8.15: basket(c, 1180, GY + 10)

# ------------------------------------------------------------ Dad + his roll
DXK = [(0, DX0), (8.4, DX0), (11.4, 1500), (11.8, 1580), (13.25, 1580), (TRIP, 1690), (14.1, WX)]
def dad_y(t): return GY if t < 11.4 else lerp(GY, LANE, clamp((t - 11.4) / .4))
def big_roll(c, x, y, r=74, ang=0):
    shape(c, blob(x, y, r, 2000, 12, 1, 1), 'paper', 9, 2001)
    for f in (.72, .46, .22): c.arc(x, y, r * f, ang, ang + 5); c.set_source_rgb(*C['ink']); c.set_line_width(4); c.stroke()
def spin_phi(t): u = clamp((t - 14.1) / 1.4); return u * 2 * math.pi * 3.6
def bands(c, n, bow):
    """Dad's own list wrapped round him, in his local frame (feet at 0,0, unscaled body units * DS)"""
    for k in range(n):
        y = -20 - 52 * k; flat(c, [(-128, y - 24 + 6 * (k % 2)), (128, y - 30 + 6 * (k % 2)), (128, y + 4), (-128, y + 10)], 'paper')
        brush(c, (-128, y + 10), (128, y + 4), 5, 2010 + k, 0, 'ink', .8); brush(c, (-128, y - 24 + 6 * (k % 2)), (128, y - 30 + 6 * (k % 2)), 4, 2020 + k, 0, 'ink', .7)
        for j in range(3): brush(c, (-100 + 80 * j, y - 10), (-60 + 80 * j, y - 12), 3, 2030 + k * 3 + j, 0, 'navy', .5)
    if bow:
        hy = -(DAD['leg'] + DAD['tor'] + DAD['R'] * 1.7) * DS
        for e in (-1, 1): shape(c, [(0, hy), (e * 70, hy - 50), (e * 76, hy + 20)], 'orange', 7, 2040 + e)
        shape(c, blob(0, hy - 4, 18, 2043, 7), 'orange', 6, 2044)
def dad(c, t):
    x = lin(t, DXK); y = dad_y(t); side = flip = False; st = step = 0; lean = 0; tilt = .02 * math.sin(t * 2); cr = 0
    hands = ((-.15, .8), (.35, .2)); ey, mt, lk, br = 'open', 'flat', (-.8, .3), 0; holdmug = t < 7.6; holdroll = False; nb = 0; bow = False; rot = 0
    if t < 7.6:
        if t < 2.35: ey, mt, lk, br = 'open', 'flat', (-.8, .4), .3
        elif t < 3.85: ey, mt, lk, br = 'squint', speak(t, 'smirk', [(2.45, 3.75)]), (-.8, .3), .5
        elif t < 4.6: ey, mt, lk = 'open', 'flat', (-.8, .4)
        elif t < 6.0: ey, mt, lk, br = 'shock', 'o', (.9, .3), -.5
        else: ey, mt, lk, br = 'squint', 'smirk', (.9, 0), .4
    elif t < 8.4:
        u = math.sin(math.pi * clamp((t - 7.6) / .8)); cr = .25 * u; hands = ((-.3, lerp(.8, 1.2, u)), (.3, lerp(.8, 1.2, u))); ey, mt, lk = 'squint', 'smirk', (.6, .6); holdroll = t > 8.0
    elif t < 11.8: side = True; st = 22; step = t * 13; holdroll = True; hands = ((.55, .1), (.55, .1)); ey, mt = 'squint', 'smirk'
    elif t < 13.25:
        holdroll = True; hands = ((-.4, .62), (.4, .62)); ey, mt, lk, br = 'squint', speak(t, 'smirk', [(11.95, 13.0)]), (.9, -.1), .5
    elif t < TRIP: side = True; st = 22; step = t * 13; holdroll = True; hands = ((.55, .1), (.55, .1)); ey, mt = 'squint', 'smirk'
    elif t < 14.1:
        u = (t - TRIP) / .4; side = True; lean = .55 * math.sin(math.pi * u); st = 30; step = t * 20; hands = ((.7, -.6), (.6, -.8)); ey, mt, br = 'shock', 'shout', -.7
    elif t < FALL:
        ph = spin_phi(t); v = int((ph + math.pi / 4) / (math.pi / 2)) % 4; side = v in (1, 3); flip = v == 3; hands = ((-.15, .8), (.15, .8)); ey, mt = ('shock', 'shout') if t < 14.8 else ('closed', 'o')
        nb = min(6, int(7 * clamp((t - 14.15) / 1.3))); bow = t > 15.35; tilt = .06 * math.sin(t * 9)
    else:
        nb = 6; bow = True; rot = math.pi / 2 * ease(clamp((t - FALL) / (LAND - FALL)) ** 1.6) if t < LAND else math.pi / 2 - .05 * math.exp(-(t - LAND) * 7) * abs(math.sin((t - LAND) * 20))
        if t < LAND: ey, mt = 'shock', 'o'
        elif t < 22.9: ey, mt, lk = ('shock' if t < 17 else 'squint'), 'flat', (.2, -.8) if t < 20 else (.6, -.6)
        else: ey, mt, lk = 'open', speak(t, 'o', [(23.0, 24.4)]), (.4, -.8)
    c.save()
    if rot: c.translate(x, y); c.rotate(rot); c.translate(-x, -y)
    flipx(c, x, flip)
    put(c, DAD, x, y - 6, DS, shadow=not rot and t < FALL, side=side, step=step, stride=st, lean=lean, tilt=tilt, cr=cr, hands=hands, hd=dict(eyes=blink(t, ey, 3), mth=mt, look=lk, brow=br))
    if nb or bow: c.save(); c.translate(x, y - 6); bands(c, nb, bow); c.restore()
    g = hand_w(DAD, x, y - 6, DS, hands, side, 1, lean, cr=cr, step=step, stride=st)
    if holdmug: mug(c, g[0], g[1] - 16, True, t)
    if holdroll:
        g0 = hand_w(DAD, x, y - 6, DS, hands, side, -1, lean, cr=cr); cxr = (g[0] + g0[0]) / 2 + (40 if side else 0); cyr = (g[1] + g0[1]) / 2 + (-20 if side else 30)
        if t < 8.4: cyr = lerp(GY - 40, cyr, ease((t - 8.0) / .4))
        big_roll(c, cxr, cyr, 74, -t)
    c.restore()
def flying_roll(c, t, front):
    """Dad's roll after the trip: up in an arc, then round and round him, getting thinner"""
    if t < TRIP or t > 15.5: return
    if t < 14.1:
        u = (t - TRIP) / .4; x = lerp(1720, WX + 40, u); y = lerp(LANE - 260, LANE - 640, math.sin(math.pi / 2 * u))
        if front: big_roll(c, x, y, 74, t * 9)
        return
    ph = spin_phi(t); u = clamp((t - 14.1) / 1.4); r = lerp(70, 30, u); hgt = lerp(400, 40, u); x = WX + 175 * math.cos(ph); y = LANE - hgt + 40 * math.sin(ph)
    if (math.sin(ph) > 0) == front:
        if front: brush(c, (WX + 120 * (1 if math.cos(ph) > 0 else -1), y - 10), (x, y), 20, 2050, 0, 'paper', .9)
        big_roll(c, x, y, r, t * 12)
def poof(c, t, t0, x, y, n=14, d=.5, sd=0):
    v = (t - t0) / d
    if 0 < v < 1:
        for k in range(n): r = random.Random(k + sd); a = r.uniform(-3.1, 0); dd = 40 + 260 * ease(v); c.arc(x + dd * math.cos(a) * 1.3, y + dd * math.sin(a) + 160 * v * v, r.uniform(14, 34) * (1 - v), 0, 7); c.set_source_rgba(*C['paper'], .95 * (1 - v)); c.fill()
def whirl(c, t):
    if 14.1 < t < 15.5:
        for k in range(3):
            a = spin_phi(t) - .5 - k * .35; c.arc(WX, LANE - 220, 240 - 20 * k, a - .5, a); c.set_source_rgba(*C['ink'], .5); c.set_line_width(8 - 2 * k); c.stroke()

# ------------------------------------------------------------ camera + frame
CAMX = [(0, 420), (2.4, 440), (4.5, 480), (5.0, 560), (6.5, 1090), (7.4, 1330), (8.2, 1620), (9.6, 2130), (10.6, 2200), (11.6, 2020), (13.3, 1900), (14.1, 1830),
        (15.6, 1850), (16.3, 1960), (17.8, 1980), (19.0, 2080), (20.2, 2230), (22.4, 2200), (24.6, 2120)]
CAMZ = [(0, 1.22), (2.4, 1.2), (4.5, 1.14), (5.0, 1.1), (6.5, 1.04), (8.2, 1.02), (9.6, 1.08), (10.6, 1.16), (11.6, 1.0), (13.3, .98), (14.1, 1.02), (15.6, 1.02),
        (16.3, .98), (17.8, 1.04), (19.0, 1.02), (20.2, 1.12), (22.4, 1.14), (24.6, 1.16)]
SUBS = [(0, 2.3, '"Just a FEW things..."', 92), (2.4, 3.8, '"Santa has a BUDGET."', 100), (3.9, 4.5, '"ONE more!"', 118), (6.25, 6.85, '"WHOA!"', 132),
        (6.9, 7.9, '"That\'s TOO long!"', 112), (8.3, 9.4, '"...and a PONY!!"', 132), (10.45, 11.45, '"...it doesn\'t FIT."', 80), (11.95, 13.1, '"Mine\'s SHORT."', 100),
        (TRIP, 14.25, '"WHOA!!"', 142), (14.3, 15.55, 'WHIRRRRR!', 122), (LAND - .05, 16.7, 'FWUMP!!', 156), (16.9, 18.0, '"Santa has a BUDGET."', 84),
        (19.95, 20.95, '"Mine: A NAP."', 98), (POST, 21.65, 'CLINK.', 80), (21.8, 22.8, '"+ a NAP for Mom."', 84), (23.0, 24.6, '"...a little HELP?"', 78)]
def render(f):
    t = f / FPS; ink.BOIL[0] = f // 12; s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
    cx, z = spline(t, CAMX), spline(t, CAMZ); cy = 1010 - 40 * (z - 1.1); hw = 540 / z + 60; vis = lambda a, b: b > cx - hw and a < cx + hw
    q = .9 * math.exp(-max(0, t - LAND) * 3) * (t > LAND) + .3 * math.exp(-max(0, t - TRIP) * 8) * (t > TRIP)
    sx, sy = 9 * q * math.sin(t * 47), 8 * q * math.sin(t * 39 + 1)
    c.save(); c.translate(540 + sx, 960 + sy); c.scale(z, z); c.translate(-cx, -cy)
    if vis(-900, WALL + 40): interior(c, t, cx, hw)
    if vis(WALL, 6000): outside(c, t, cx)
    ground(c, cx, hw)
    if vis(2400, 2900): pine(c, 2680, 1)
    if vis(MB - 120, MB + 120): mailbox(c, t)
    if vis(-200, 900): son(c, t) if t < 6.2 else None
    if vis(-200, 900): table(c)
    kid_list(c, t)
    mom(c, t); socks(c, t)
    flying_roll(c, t, False); dad(c, t); flying_roll(c, t, True); whirl(c, t)
    if t >= 6.2: son(c, t)
    cat(c, t)
    poof(c, t, LAND, WX + 230, LANE - 20, 16, .6, 5); poof(c, t, TRIP + .05, 1700, LANE, 8, .4, 9)
    c.restore()
    for x, k in ((-600, 0), (300, 1), (1200, 0), (2000, 2), (2800, 2)):       # foreground silhouettes slide faster
        px = 540 + (x - cx * 1.45) * z + 300
        if -300 < px < 1400:
            if k == 0:
                shape(c, [(px - 90, 1930), (px - 80, 1700), (px + 80, 1700), (px + 90, 1930)], 'ink', 0, 2100); flat(c, [(px - 110, 1700), (px + 110, 1700), (px + 100, 1660), (px - 100, 1660)], 'ink')
            elif k == 1:
                for dx, r in ((-70, 90), (40, 110), (130, 80)): c.arc(px + dx, 1800, r, 0, 7); c.set_source_rgb(*C['ink']); c.fill()
                shape(c, [(px - 60, 1930), (px - 40, 1820), (px + 80, 1820), (px + 100, 1930)], 'ink', 0, 2101)
            else:
                for dx, r in ((-120, 110), (40, 140), (170, 100)): c.arc(px + dx, 1860 - r * .4, r, 0, 7); c.set_source_rgb(*C['ink']); c.fill()
                for dx, r in ((-120, 110), (40, 140), (170, 100)): flat(c, [(px + dx - r * .8, 1860 - r * 1.1), (px + dx, 1860 - r * 1.42), (px + dx + r * .8, 1860 - r * 1.1), (px + dx + r * .4, 1860 - r * 1.2), (px + dx - r * .4, 1860 - r * 1.2)], 'paper', .8)
    if cx > 1300:
        for k in range(36):                                               # light snow outside
            r = random.Random(k + 300); x = (r.uniform(0, 1300) - cx * .35 * z * r.uniform(.6, 1.2) + 15 * math.sin(t + k)) % 1300 - 110; y = (r.uniform(0, 2000) + t * 55 * r.uniform(.6, 1.3)) % 2000 - 40
            if 540 + (WALL + 40 - cx) * z < x: c.arc(x, y, r.uniform(3, 7), 0, 7); c.set_source_rgba(*C['paper'], .75); c.fill()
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
