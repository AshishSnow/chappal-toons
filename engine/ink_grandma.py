"""INK one-shot: "GRANDMA'S COMING!" (ink_grandma). ONE continuous take, left to right, through one house on a snowy
December evening: the navy living room (armchair, window, sofa with a laundry mountain, Christmas tree, orange rug with
toys) -> the teal entry hall with the white CLOSET door (cat asleep on top) -> the orange front door with a wreath.
Carriers: Dad's laundry mountain sprinting to the closet, the kid's toys flying in arcs into the closet, Mom's vacuum
sprint, Grandma's slow walk + her coat on the knob, the closet avalanche + the rolling ball, Grandma's upside-down bag.
What falls stays (the heap with the family in it, the ball, the coat, Grandma's junk pile)."""
import sys, subprocess
from ink import *
import ink
from ink_whisper import key, pick, spline, words
from ink_cocoa import put, blob
from ink_airport import lin, flipx
from ink_rink import speak, blink, hand_w
from ink_list import cat_body
NAME = 'ink_grandma'; FPS = 24; T = 24.6; N = int(T * FPS)
GY = 1275; BK = 1150; LANE = GY + 40
KS, MS, DS, GS = .64, .66, .68, .64
ENT = 1480                                                 # living room | entry hall
CL0, CL1 = 1620, 1820; CLX = (CL0 + CL1) / 2; DT = BK - 450; KNY = BK - 175      # closet door, knob height
FD0, FD1 = 2020, 2200; FDX = (FD0 + FD1) / 2              # front door
BURST = 18.3; JUNK = 21.65; DING = 13.1
R_ = [6.1, 6.9, 7.7, 8.5]; ARR = [r + .45 for r in R_]    # kid's throws: release, arrival in the closet
LCOL = ('teal', 'brick', 'yellow', 'paper', 'orange', 'navy', 'paper', 'teal', 'orange', 'yellow')

# ------------------------------------------------------------ props
def laundry(c, x, y, s=1.0, sd=0):
    c.save(); c.translate(x, y); c.scale(s, s)
    for k, (dx, dy, r) in enumerate(((-70, 0, 46), (60, 6, 44), (0, -10, 52), (-40, -60, 40), (40, -58, 42), (0, -100, 36), (-90, -30, 30), (92, -34, 30))):
        shape(c, blob(dx, dy, r, 700 + k + sd, 9, 1.25, .8), LCOL[(k + sd) % len(LCOL)], 6, 701 + k + sd)
    line(c, [(-96, 10), (-128, 50), (-118, 84)], 20, 720 + sd, 'brick', .8); line(c, [(90, 14), (110, 60)], 16, 721 + sd, 'yellow', .8)   # a sleeve + a sock dangle
    c.restore()
def toy(c, kind, x, y, a=0.0, s=1.0):
    c.save(); c.translate(x, y); c.rotate(a); c.scale(s, s)
    if kind == 'robot':
        box(c, -22, -44, 44, 40, 'yellow', 6, 730); box(c, -16, -72, 32, 28, 'yellow', 6, 731); brush(c, (0, -72), (0, -88), 5, 732); c.arc(0, -90, 6, 0, 7); c.set_source_rgb(*C['orange']); c.fill()
        for e in (-1, 1): c.arc(8 * e, -59, 4, 0, 7); c.set_source_rgb(*C['ink']); c.fill()
        for e in (-1, 1): box(c, 6 * e - 6, -6, 12, 8, 'ink', 3, 733 + e)
    elif kind == 'teddy':
        for e in (-1, 1): c.arc(20 * e, -70, 12, 0, 7); c.set_source_rgb(*C['brick']); c.fill()
        shape(c, blob(0, -24, 28, 740, 9, 1, 1.05), 'brick', 6, 741); shape(c, blob(0, -64, 24, 742, 9), 'brick', 6, 743)
        for e in (-1, 1): c.arc(9 * e, -68, 3.5, 0, 7); c.set_source_rgb(*C['ink']); c.fill()
        shape(c, blob(0, -56, 9, 744, 6), 'skin', 3, 745)
    elif kind == 'train':
        box(c, -40, -36, 66, 30, 'teal', 6, 750); box(c, 6, -62, 26, 28, 'teal', 6, 751); box(c, -36, -50, 14, 16, 'ink', 4, 752)
        for dx in (-26, 0, 22): c.arc(dx, -4, 10, 0, 7); c.set_source_rgb(*C['ink']); c.fill(); c.arc(dx, -4, 4, 0, 7); c.set_source_rgb(*C['orange']); c.fill()
    elif kind == 'ball':
        shape(c, blob(0, -36, 36, 760, 12), 'orange', 7, 761); c.arc(0, -36, 36, a * 0, 0); line(c, [(-34, -40), (0, -30), (34, -42)], 7, 762, 'paper', .7); line(c, [(-6, -72), (4, -36), (-4, 0)], 7, 763, 'paper', .7)
    elif kind == 'vacuum':
        box(c, -34, -150, 68, 120, 'brick', 7, 770); box(c, -26, -140, 52, 60, 'yellow', 5, 771); brush(c, (0, -150), (14, -250), 12, 772, 0, 'ink', .9)
        shape(c, [(0, -262), (40, -270), (44, -250), (6, -244)], 'ink', 5, 773); shape(c, [(-56, -30), (56, -30), (60, 0), (-60, 0)], 'navy', 7, 774)
        for dx in (-40, 40): c.arc(dx, 2, 9, 0, 7); c.set_source_rgb(*C['ink']); c.fill()
    elif kind == 'coat':
        shape(c, [(-10, 0), (10, 0), (46, 26), (52, 150), (-52, 150), (-46, 26)], 'brick', 7, 780); brush(c, (0, 10), (0, 146), 4, 781, 0, 'ink', .6)
        for k in range(3): c.arc(10, 50 + 30 * k, 5, 0, 7); c.set_source_rgb(*C['yellow']); c.fill()
    elif kind == 'shirt':
        shape(c, [(-30, -44), (-10, -50), (10, -50), (30, -44), (52, -22), (36, -6), (26, -18), (26, 20), (-26, 20), (-26, -18), (-36, -6), (-52, -22)], LCOL[int(s * 7) % 9], 6, 790)
    c.restore()
def bag(c, x, y, a=0.0):
    """Grandma's huge handbag, handle at (x, y)"""
    c.save(); c.translate(x, y); c.rotate(a)
    c.arc(0, 30, 34, math.pi, 2 * math.pi); c.set_source_rgb(*C['ink']); c.set_line_width(8); c.stroke()
    shape(c, [(-58, 26), (58, 26), (70, 122), (-70, 122)], 'teal', 8, 800); shape(c, [(-58, 26), (58, 26), (40, 58), (-40, 58)], 'navy', 6, 801)
    c.arc(0, 56, 7, 0, 7); c.set_source_rgb(*C['yellow']); c.fill(); c.restore()

# ------------------------------------------------------------ the closet
def door_op(t):
    ks = [(0, 0), (4.22, 0), (4.38, 1), (4.75, 1), (4.92, 0)]
    for a in ARR: ks += [(a - .2, 0), (a - .07, .45), (a + .1, .45), (a + .24, 0)]
    ks += [(10.25, 0), (10.45, 1), (10.7, 1), (10.95, .22), (11.85, .22), (11.92, 0), (BURST, 0), (BURST + .1, 1.3), (BURST + .4, 1.05)]
    return key(t, ks)
def fill(t):
    return pick(t, [(0, 0), (4.6, .45), (ARR[0], .55), (ARR[1], .62), (ARR[2], .7), (ARR[3], .8), (10.8, 1.0), (BURST, .12)])
def bulge(t): return key(t, [(0, 0), (4.92, .2), (9.0, .45), (10.95, .7), (11.9, 1.0)])
def coat_on_knob(t): return 17.0 <= t < BURST
def closet(c, t):
    box(c, CL0 - 26, DT - 26, CL1 - CL0 + 52, BK - DT + 26, 'paper', 10, 810)                       # frame
    flat(c, [(CL0 - 46, DT - 44), (CL1 + 46, DT - 44), (CL1 + 46, DT - 24), (CL0 - 46, DT - 24)], 'brick'); brush(c, (CL0 - 46, DT - 24), (CL1 + 46, DT - 24), 7, 811, 0, 'ink', .8)
    flat(c, [(CL0, DT), (CL1, DT), (CL1, BK), (CL0, BK)], 'ink')
    op = door_op(t); f = fill(t)
    if op > .01 and f > 0:                                                                        # what's inside
        c.save(); c.rectangle(CL0, DT, CL1 - CL0, BK - DT); c.clip()
        for k in range(int(26 * f)):
            r = random.Random(k + 40); x = CL0 + 14 + (k * 47) % (CL1 - CL0 - 20); y = BK - 30 - 26 * (k // 4)
            shape(c, blob(x, y, r.uniform(28, 40), 820 + k, 8, 1.2, .8), LCOL[k % len(LCOL)], 6, 821 + k)
        c.restore()
    b = bulge(t) * (t < BURST); sh = (2 + 3 * b) * math.sin(t * 43) * b * (1 if (11.95 < t < BURST and (int(t * 2.2) % 3 == 0 or 16.0 < t)) else .3)
    a = op * 1.32; xr = CL0 + (CL1 - CL0) * math.cos(a); dy = 46 * math.sin(a); bw = 16 * b
    P = [(CL0 + sh, DT), (xr + sh, DT - dy), (xr + bw * 1.4 + sh, (DT + BK) / 2), (xr + sh, BK + dy), (CL0 + sh, BK), (CL0 - bw + sh, (DT + BK) / 2)]
    if op > 1.0: P = [(CL0, DT), (xr, DT - dy), (xr, BK + dy), (CL0, BK)]
    shape(c, P, 'paper', 9, 830, [(CL0 + (xr - CL0) * .55, DT - 80), (xr + 60, DT - 80), (xr + 60, BK + 80), (CL0 + (xr - CL0) * .55, BK + 80)], al=.16)
    if op < .5:
        k = math.cos(a)
        for y0, y1 in ((DT + 40, DT + 200), (DT + 250, BK - 40)): box(c, CL0 + 28 * k + sh, y0, (CL1 - CL0 - 56) * k, y1 - y0, 'paper', 5, 831 + y0)
        kx = xr - 26 * k + sh; c.arc(kx, KNY, 11, 0, 7); c.set_source_rgb(*C['yellow']); c.fill(); c.arc(kx, KNY, 11, 0, 7); c.set_source_rgb(*C['ink']); c.set_line_width(4); c.stroke()
        if 4.92 < t < BURST and op < .05:                                                           # a sleeve stuck in the door + a sock under it
            line(c, [(CL1 + sh, DT + 220), (CL1 + 30, DT + 236 + 8 * math.sin(t * 3)), (CL1 + 44, DT + 280)], 22, 832, 'teal', .8)
            shape(c, [(CL0 + 60, BK - 4), (CL0 + 96, BK - 4), (CL0 + 110, BK + 10), (CL0 + 52, BK + 10)], 'orange', 5, 833)
        if coat_on_knob(t):
            tw = .25 * ease((t - 18.0) / .25) if t > 18.0 else .05 * math.sin(t * 3); c.save(); c.translate(kx, KNY - 6); c.rotate(tw); toy(c, 'coat', 0, 0); c.restore()
def knob(t):
    op = door_op(t); a = op * 1.32; k = math.cos(a); return CL0 + (CL1 - CL0) * k - 26 * k, KNY

def frontdoor(c, t):
    op = key(t, [(0, 0), (13.3, 0), (13.55, 1), (14.3, 1), (14.7, 0)])
    box(c, FD0 - 24, BK - 480, FD1 - FD0 + 48, 480, 'paper', 10, 850)
    if op > .01:
        c.save(); c.rectangle(FD0, BK - 456, FD1 - FD0, 456); c.clip(); flat(c, [(FD0, BK - 456), (FD1, BK - 456), (FD1, BK), (FD0, BK)], 'navy')
        flat(c, [(FD0, BK - 90), (FD1, BK - 110), (FD1, BK), (FD0, BK)], 'paper')
        for k in range(10):
            r = random.Random(k + 90); c.arc(FD0 + (r.random() * 180 + 10 * math.sin(t + k)) % 180, BK - 456 + (r.random() * 400 + t * 70) % 400, r.uniform(3, 6), 0, 7); c.set_source_rgb(*C['paper']); c.fill()
        c.restore()
    a = op * 1.3; xl = FD1 - (FD1 - FD0) * math.cos(a); dy = 40 * math.sin(a)
    shape(c, [(xl, BK - 456 - dy), (FD1, BK - 456), (FD1, BK), (xl, BK + dy)], 'orange', 9, 851)
    if op < .5:
        k = math.cos(a); box(c, FD1 - (FD1 - FD0) * k + 50 * k, BK - 400, 80 * k, 90, 'navy', 6, 852)
        wx = FD1 - (FD1 - FD0) * k / 2; c.arc(wx, BK - 250, 46 * k, 0, 7); c.set_source_rgb(*C['ink']); c.set_line_width(26 * k); c.stroke()
        for q in range(8): c.arc(wx + 46 * k * math.cos(q * .8), BK - 250 + 46 * math.sin(q * .8), 7 * k, 0, 7); c.set_source_rgb(*C[('yellow', 'brick')[q % 2]]); c.fill()
        c.arc(FD1 - (FD1 - FD0) * k + 24 * k, BK - 200, 9, 0, 7); c.set_source_rgb(*C['yellow']); c.fill()
    shape(c, [(FD0 - 10, GY - 70), (FD1 + 10, GY - 70), (FD1 + 30, GY - 30), (FD0 - 30, GY - 30)], 'brick', 6, 853)   # mat

# ------------------------------------------------------------ set
def tree(c, t, x):
    brush(c, (x, GY - 40), (x, GY - 120), 30, 860, 0, 'brick', .9); shape(c, [(x - 70, GY - 30), (x + 70, GY - 30), (x + 56, GY - 90), (x - 56, GY - 90)], 'orange', 7, 861)
    for k, (w_, y) in enumerate(((210, GY - 110), (170, GY - 260), (125, GY - 400), (80, GY - 520))):
        shape(c, [(x - w_, y), (x - w_ * .2, y - 190), (x, y - 220), (x + w_ * .2, y - 190), (x + w_, y)], 'ink', 8, 862 + k, [(x + 10, y - 240), (x + w_ + 40, y - 240), (x + w_ + 40, y + 20), (x + 10, y + 20)], .35)
        for j in range(5):
            r = random.Random(k * 9 + j); bx = x + r.uniform(-.75, .75) * w_ * .9; by = y - r.uniform(10, 120)
            on = (int(t * 3) + j + k) % 3 != 0; c.arc(bx, by, 9, 0, 7); c.set_source_rgb(*C[('yellow', 'orange', 'paper')[(j + k) % 3]] if on else C['brick']); c.fill()
    shape(c, [(x, GY - 790), (x + 22, GY - 752), (x + 64, GY - 748), (x + 30, GY - 722), (x + 42, GY - 680), (x, GY - 704), (x - 42, GY - 680), (x - 30, GY - 722), (x - 64, GY - 748), (x - 22, GY - 752)], 'yellow', 6, 870)
def sofa(c):
    shape(c, [(330, BK - 210), (730, BK - 210), (740, GY - 120), (320, GY - 120)], 'brick', 9, 880, [(560, BK - 260), (800, BK - 260), (800, GY), (590, GY)])
    shape(c, [(300, GY - 150), (760, GY - 150), (760, GY - 30), (300, GY - 30)], 'brick', 9, 881)
    for x in (300, 700): shape(c, [(x, GY - 220), (x + 60, GY - 220), (x + 60, GY - 30), (x, GY - 30)], 'brick', 8, 882 + x)
    for x in (320, 740): box(c, x - 8, GY - 30, 18, 30, 'ink', 4, 884 + x)
def interior(c, t):
    flat(c, [(-900, -900), (ENT, -900), (ENT, BK), (-900, BK)], 'navy'); flat(c, [(ENT, -900), (3200, -900), (3200, BK), (ENT, BK)], 'teal')
    for x in range(ENT + 20, 3200, 46): brush(c, (x, -600), (x, BK), 4, 900 + x, 0, 'ink', .12)
    flat(c, [(-900, BK - 140), (ENT, BK - 140), (ENT, BK), (-900, BK)], 'paper'); brush(c, (-900, BK - 140), (ENT, BK - 140), 7, 901, 0, 'ink', .7)
    for x in range(-880, ENT, 70): brush(c, (x, BK - 130), (x, BK - 6), 3, 902 + x, 0, 'ink', .3)
    flat(c, [(ENT - 14, -900), (ENT + 14, -900), (ENT + 14, BK), (ENT - 14, BK)], 'ink')
    for xa, xb in ((-900, ENT - 20), (ENT + 20, 3200)):
        pts = [(x, 330 + 30 * math.sin((x - xa) / 90)) for x in range(xa, xb, 30)]; line(c, pts, 16, 903 + xa, 'ink', .8)
        for k, (x, y) in enumerate(pts[::3]): c.arc(x, y + 14, 9, 0, 7); c.set_source_rgb(*C[('yellow', 'orange', 'paper')[(k + int(t * 2)) % 3]]); c.fill()
    # living room: armchair + lamp, window, pictures, clock
    window(c, 360, 470, 300, 400, t * 2, 'navy')
    flat(c, [(330, 470), (690, 470), (900, GY + 200), (60, GY + 200)], 'yellow', .07)
    shape(c, [(-10, BK - 160), (190, BK - 160), (200, GY - 60), (-20, GY - 60)], 'teal', 9, 910); shape(c, [(-40, GY - 130), (230, GY - 130), (230, GY - 30), (-40, GY - 30)], 'teal', 8, 911)
    brush(c, (250, GY - 20), (250, BK - 380), 10, 912, 0, 'ink', .9); shape(c, [(200, BK - 380), (300, BK - 380), (330, BK - 300), (170, BK - 300)], 'yellow', 8, 913)
    flat(c, [(180, BK - 300), (320, BK - 300), (420, GY), (80, GY)], 'yellow', .1)
    c.arc(1040, 560, 60, 0, 7); c.set_source_rgb(*C['paper']); c.fill(); c.arc(1040, 560, 60, 0, 7); c.set_source_rgb(*C['ink']); c.set_line_width(9); c.stroke()
    brush(c, (1040, 560), (1040, 520), 6, 914); brush(c, (1040, 560), (1072 + 6 * (t > DING), 580), 6, 915)
    for k, (x, y, w_, h_) in enumerate(((1150, 560, 120, 150), (1300, 600, 90, 90), (1180, 760, 80, 80))):
        box(c, x, y, w_, h_, 'yellow', 8, 916 + k); box(c, x + 12, y + 12, w_ - 24, h_ - 24, ('teal', 'brick', 'paper')[k], 5, 920 + k)
    # entry hall: hooks-free wall, mirror + little table right of the front door
    box(c, 2300, 560, 110, 170, 'yellow', 8, 930); box(c, 2314, 574, 82, 142, 'paper', 5, 931); flat(c, [(2330, 690), (2380, 590), (2390, 610), (2350, 700)], 'teal', .5)
    shape(c, [(2270, BK - 230), (2450, BK - 230), (2440, BK - 200), (2280, BK - 200)], 'brick', 7, 932)
    for x in (2290, 2420): box(c, x, BK - 200, 16, 200, 'brick', 5, 933 + x)
    shape(c, [(2330, BK - 230), (2390, BK - 230), (2376, BK - 290), (2344, BK - 290)], 'orange', 6, 935)
def ground(c, cx, hw):
    flat(c, [(-900, BK), (3200, BK), (3200, 2900), (-900, 2900)], 'skin')
    for y in range(BK + 40, 2000, 70): brush(c, (-900, y), (3200, y), 4, 940 + y, 0, 'ink', .25)
    brush(c, (-900, BK + 2), (3200, BK + 2), 9, 941, 0, 'ink', .8)
    shape(c, [(940, GY - 50), (1390, GY - 50), (1440, GY + 100), (900, GY + 100)], 'orange', 7, 942)       # rug
    for k in range(4): brush(c, (960 + 30 * k, GY - 30 + 36 * k), (1380 + 14 * k, GY - 30 + 36 * k), 4, 943 + k, 0, 'brick', .5)
    flat(c, [(380, BK + 10), (680, BK + 10), (520, 1800), (100, 1800)], 'yellow', .1)

# ------------------------------------------------------------ Dad
DXK = [(0, 560), (2.85, 560), (4.25, 1640), (5.7, 1640), (6.1, 1890), (10.6, 1890), (10.85, 1800), (12.0, 1800), (12.9, 1550)]
def lift(t): return ease((t - 2.35) / .3)
def dad(c, t):
    x = lin(t, DXK); y = GY; side = flip = False; st = step = 0; lean = 0; tilt = .02 * math.sin(t * 2); cr = 0
    hands = ((-.15, .8), (.15, .8)); ey, mt, lk, br = 'open', 'flat', (0, 0), 0; carry = 2.35 < t < 4.3
    if t < 1.75: ey, mt, lk, br = 'shock', 'o', (.9, 0), -.6; hands = ((-.55, -.15), (.55, -.2)); y = GY - 40 * max(0, math.sin(min(1, t / .45) * math.pi)) * (t < .45)
    elif t < 2.85:
        u = lift(t); d = ease((t - 2.0) / .3) * (1 - u); hands = ((lerp(-.32, -.95, d), lerp(.5, -.78, u) + .3 * d), (lerp(.32, -.2, d), lerp(.5, -.78, u) + .3 * d)); cr = .18 * d
        ey, mt, lk, br = 'squint', speak(t, 'smirk', [(1.85, 2.7)]), (.9, -.1), .5
    elif t < 4.25: side = True; st = 32; step = t * 20; lean = .12; hands = ((.2, -.82), (.3, -.82)); ey, mt = 'shock', 'teeth'
    elif t < 4.8:
        u = ease((t - 4.25) / .3); hands = ((lerp(-.32, -.1, u), lerp(-.78, -.3, u)), (lerp(.32, .8, u), lerp(-.78, -.3, u))); ey, mt, lk = 'squint', 'teeth', (.9, -.3)
    elif t < 5.0: hands = ((-.1, .6), (.8, .0)); lean = .1; ey, mt, lk = 'squint', 'teeth', (.9, 0)
    elif t < 5.7: ey, mt, lk = 'happy', speak(t, 'smirk', [(5.0, 5.6)]), (-.5, .3); j = .06 * math.sin(t * 30); hands = ((-.2 + j, .35), (.2 - j, .38))
    elif t < 6.1: side = True; st = 20; step = t * 13; ey = 'open'
    elif t < 10.6:
        kx_, ky_ = knob(t); sx = x - (DAD['sh'] - 12) * DS; sy = GY - DS * (DAD['leg'] + DAD['tor'] - 26); tor = DAD['tor'] * DS
        hands = (((kx_ - sx) / tor, (ky_ - sy) / tor), (.15, .8)); lk = (-.9, .1); ey = 'open'; mt = 'flat'
        if any(a < t < a + .7 for a in ARR): ey, mt = 'happy', 'smirk'; hands = (hands[0], (.35, -.75))
        if t > 9.6: lk = (-.9, .2); ey, mt = 'shock', 'o'
    elif t < 10.85: side = flip = True; st = 18; step = t * 14; ey, mt = 'shock', 'o'
    elif t < 11.9: cr = .1; hands = ((-.5, .45), (.5, .45)); ey, mt, br = 'squint', speak(t, 'teeth', [(10.9, 11.8)], 8), -.6; lean = -.04 * math.sin(t * 20)
    elif t < 12.0: ey, mt = 'closed', 'flat'
    elif t < 12.9: side = flip = True; st = 20; step = t * 14; ey, mt = 'open', 'smirk'
    else: y, ey, mt, lk, hands, br, tilt = line_pose(t, 'DAD', tilt)
    c.save(); flipx(c, x, flip)
    put(c, DAD, x, y, DS, shadow=t < BURST, side=side, step=step, stride=st, lean=lean, tilt=tilt, cr=cr, hands=hands, hd=dict(eyes=blink(t, ey, 3), mth=mt, look=lk, brow=br))
    if carry:
        g = hand_w(DAD, x, y, DS, hands, side, 1, lean, cr=cr, step=step, stride=st); g0 = hand_w(DAD, x, y, DS, hands, side, -1, lean, cr=cr, step=step, stride=st)
        lx_, ly_ = (g[0] + g0[0]) / 2 + (20 if side else 0), (g[1] + g0[1]) / 2 - 50
        if t < 2.7: u = lift(t); lx_, ly_ = lerp(410, lx_, u), lerp(GY - 190, ly_, u)
        laundry(c, lx_, ly_, .9)
    c.restore()
    if 4.3 <= t < 4.62:                                                         # the laundry mountain flies in
        u = (t - 4.3) / .32; laundry(c, lerp(1660, CLX, u), lerp(GY - 470, BK - 240, u) - 60 * math.sin(math.pi * u), lerp(.9, .55, u))
    if t < 2.35: laundry(c, 410, GY - 190, .9)

def line_pose(t, who, tilt):
    """the three of them in a row left of the closet (12.9 on), then buried in the heap"""
    y = GY; br = 0; hands = ((-.15, .8), (.15, .8)); lk = (.9, 0)
    if t < DING: ey, mt = 'open', 'teeth'; hands = ((-.15, .8), (.15, .8))
    elif t < 13.9: ey, mt, lk, br = 'shock', 'o', (.9, -.1), -.5
    elif t < 16.05: ey, mt = ('happy', 'teeth') if t < 15.0 else ('open', 'teeth'); hands = ((-.15, .8), (.35, -.5 + .1 * math.sin(t * 14))) if t < 15.0 else hands
    elif t < 16.95: ey, mt, br = 'shock', speak(t, 'shout', [(16.1, 16.85)], 9), -.7; hands = ((.3, -.35), (.95, -.4))
    elif t < 17.25: ey, mt, br = 'shock', 'o', -.5
    elif t < 18.0: ey, mt = 'closed', speak(t, 'smirk', [(17.3, 17.9)]); hands = ((-.15, .8), (.25, -.62))
    elif t < BURST: ey, mt, lk, br = 'shock', 'o', (.9, -.3), -.5
    else:
        u = t - BURST; ey = 'shock' if u < 1.2 else 'squint'; mt = 'o' if u < 1.2 else 'flat'; hands = ((-.55, -.95 + .15 * math.sin(t * 25)), (.55, -.95 + .15 * math.sin(t * 23))) if u < .7 else ((-.15, .5), (.15, .5))
        lk = (.9, -.2); tilt = .14 * {'DAD': -1, 'MOM': 1, 'SON': -1}[who] * clamp(u * 4)
        if JUNK < t < JUNK + .9: ey, mt, br = 'shock', 'o', -.5
        if t > 22.75 and who != 'SON': lk = (-.9, .1); ey = 'squint'; br = .5
    return y, ey, mt, lk, hands, br, tilt

# ------------------------------------------------------------ Mom + vacuum
MXK = [(0, 900), (1.75, 900), (3.0, 180), (8.8, 180), (10.5, 1690), (12.0, 1690), (12.9, 1420)]
def vac_x(t): return lin(t, MXK) + 120 if t < 10.5 else lerp(1810, CLX, ease((t - 10.5) / .3))
def mom(c, t):
    x = lin(t, MXK); y = GY; side = flip = False; st = step = 0; lean = 0; tilt = .02 * math.sin(t * 2); cr = 0
    hands = ((-.15, .8), (.15, .8)); ey, mt, lk, br = 'open', 'flat', (0, 0), 0; phone = t < 1.75
    if t < 1.75: ey, mt, lk, br = 'angry', speak(t, 'shout', [(.05, 1.6)], 9), (-.9, -.1), -.6; hands = ((-.6, -.25), (.32, -.62)); tilt = .05 * math.sin(t * 9)
    elif t < 3.0: side = flip = True; st = 28; step = t * 18; lean = .1; ey = 'open'
    elif t < 8.8: ey = 'open'
    elif t < 10.5: side = True; st = 34; step = t * 21; lean = .25; hands = ((.62, .35), (.62, .42)); ey, mt, br = 'angry', speak(t, 'shout', [(10.0, 10.8)], 9) if t > 9.95 else 'teeth', -.5
    elif t < 10.85: side = True; hands = ((.8, .2), (.8, .25)); lean = .2; ey, mt = 'squint', 'teeth'
    elif t < 11.9: cr = .1; hands = ((-.5, .45), (.5, .45)); ey, mt, br = 'squint', speak(t, 'teeth', [(10.9, 11.8)], 8), -.6; lean = .04 * math.sin(t * 19)
    elif t < 12.0: ey = 'closed'
    elif t < 12.9: side = flip = True; st = 22; step = t * 15; ey, mt = 'open', 'smirk'
    else:
        y, ey, mt, lk, hands, br, tilt = line_pose(t, 'MOM', tilt)
        if 12.4 < t < DING: mt = speak(t, 'smirk', [(12.45, 13.05)])
    c.save(); flipx(c, x, flip)
    put(c, MOM, x, y, MS, shadow=t < BURST, side=side, step=step, stride=st, lean=lean, tilt=tilt, cr=cr, hands=hands, hd=dict(eyes=blink(t, ey, 7), mth=mt, look=lk, brow=br))
    if phone:
        g = hand_w(MOM, x, y, MS, hands, side, 1); box(c, g[0] - 12, g[1] - 44, 26, 46, 'ink', 4, 990); flat(c, [(g[0] - 7, g[1] - 38), (g[0] + 9, g[1] - 38), (g[0] + 9, g[1] - 8), (g[0] - 7, g[1] - 8)], 'teal')
    c.restore()
def vacuum(c, t):
    if t < 8.8: toy(c, 'vacuum', 300, GY - 30)
    elif t < 10.8: toy(c, 'vacuum', vac_x(t), GY - 4, .1 * math.sin(t * 30) if t < 10.5 else 0)

# ------------------------------------------------------------ the kid + toys
KXK = [(0, 1150), (9.9, 1150), (10.5, 1580), (12.0, 1580), (12.9, 1300)]
TOYS = [('robot', None), ('teddy', (1225, LANE)), ('train', (1075, LANE + 12)), ('ball', (1250, LANE + 30))]
def throw_ph(t):
    for i, r in enumerate(R_):
        if r - .45 <= t < r + .35: return i, t - (r - .45)
    return None, 0
def son(c, t):
    x = lin(t, KXK); y = GY; side = flip = False; st = step = 0; lean = 0; tilt = .02 * math.sin(t * 2.6); cr = 0; dy = 0
    hands = ((-.15, .8), (.15, .8)); ey, mt, lk, br = 'open', 'flat', (0, 0), 0; held = None
    if t < 1.75: ey, mt, lk, br = 'shock', 'o', (-.9, -.3), -.5; hands = ((-.15, .8), (.42, -.55)); held = 'robot'
    elif t < 5.7: ey, mt, lk = 'open', 'o' if 2.9 < t < 4.3 else 'flat', (.9, -.2); hands = ((-.15, .8), (.42, -.4)); held = 'robot'
    elif t < 9.0:
        i, ph = throw_ph(t); ey, mt, lk = 'squint', 'smirk', (.9, -.4)
        if i is not None:
            if ph < .2: u = math.sin(math.pi * ph / .2); cr = .22 * u; hands = ((-.15, .8), (.5, lerp(.4, 1.1, u))); held = 'robot' if i == 0 else None
            elif ph < .42: hands = ((-.2, .6), (.15, -.85)); held = TOYS[i][0]; ey, mt = 'squint', 'teeth'
            elif ph < .52: hands = ((-.2, .6), (.85, -.45))
            else: hands = ((-.15, .8), (.7, .25)); ey, mt = 'happy', 'smirk'
            if i == 0 and ph < .2: hands = ((-.15, .8), (.42, -.4))
        if 6.5 < t < 7.3: ey, mt = 'happy', speak(t, 'shout', [(6.55, 7.25)], 8)
    elif t < 9.9: ey, mt = 'happy', speak(t, 'shout', [(8.95, 9.75)], 9); hands = ((-.4, -.9), (.4, -.9)); dy = -60 * abs(math.sin((t - 8.95) * 6.3)) * (t > 8.95)
    elif t < 10.5: side = True; st = 28; step = t * 22; lean = .2; ey, mt = 'shock', 'o'
    elif t < 10.85: ey, mt, lk = 'shock', 'o', (.9, 0)
    elif t < 11.9: cr = .1; hands = ((-.5, .45), (.5, .45)); ey, mt, br = 'squint', speak(t, 'teeth', [(10.9, 11.8)], 8), -.6
    elif t < 12.0: ey = 'closed'
    elif t < 12.9: side = flip = True; st = 24; step = t * 16; ey, mt = 'open', 'smirk'
    else:
        y, ey, mt, lk, hands, br, tilt = line_pose(t, 'SON', tilt)
        if t > 22.75: ey, mt, lk, br = 'squint', speak(t, 'flat', [(22.8, 24.4)]), (.4, .3), .7; tilt = -.1
    c.save(); flipx(c, x, flip)
    put(c, SON, x, y + dy, KS, shadow=t < BURST and dy > -30, side=side, step=step, stride=st, lean=lean, tilt=tilt, cr=cr, hands=hands, hd=dict(eyes=blink(t, ey, 44), mth=mt, look=lk, brow=br))
    if held: g = hand_w(SON, x, y + dy, KS, hands, side, 1, lean, cr=cr); toy(c, held, g[0], g[1] + 26, .2, .8)
    c.restore()
def toys(c, t):
    for i, (k, p) in enumerate(TOYS):
        if p and t < R_[i] - .25: toy(c, k, p[0], p[1], 0, .8)
        r = R_[i]
        if r <= t < ARR[i]:
            u = (t - r) / .45; x0, y0 = hand_w(SON, 1150, GY, KS, ((-.2, .6), (.85, -.45))); x1, y1 = CLX - 30 + 20 * i, BK - 230
            toy(c, k, lerp(x0, x1, u), lerp(y0, y1, u) - 260 * math.sin(math.pi * u), u * 7, lerp(.8, .6, u))

# ------------------------------------------------------------ Grandma
GXK = [(0, FDX), (14.95, FDX - 10), (15.85, 1900)]
def gran(c, t):
    if t < 13.45: return
    x = lin(t, GXK); y = lerp(BK + 10, GY, ease((t - 13.45) / .5)); side = flip = False; st = step = 0; tilt = .02 * math.sin(t * 2.3); dy = 0
    hands = ((-.3, .5), (.3, .45)); ey, mt, lk, br = 'open', 'smirk', (-.6, 0), .2; coat = t < 17.0; bga = 0; candy = t > 22.35
    if t < 13.95: ey, mt = 'happy', 'smirk'
    elif t < 14.95: ey, mt = 'happy', speak(t, 'smirk', [(13.95, 14.85)]); hands = ((-.6, -.3), (.6, -.3))
    elif t < 15.85: side = flip = True; st = 12; step = t * 9; ey, mt = 'open', speak(t, 'smirk', [(15.0, 15.8)])
    elif t < 16.55: ey, mt, lk = 'squint', speak(t, 'smirk', [(15.85, 16.0)]), (-.9, -.3)
    elif t < 17.2:
        kx_, ky_ = knob(t); sx = x - (GRAN['sh'] - 12) * GS; sy = y - GS * (GRAN['leg'] + GRAN['tor'] - 26); tor = GRAN['tor'] * GS
        u = ease((t - 16.55) / .35); hands = ((lerp(-.3, (kx_ - sx) / tor, u), lerp(.5, (ky_ - sy) / tor + .2, u)), (.3, .45)); ey, mt, lk = 'squint', 'smirk', (-.9, -.4)
    elif t < BURST: ey, mt, lk = 'happy', 'smirk', (-.6, 0)
    elif t < 19.5:
        u = t - BURST; ey, mt, br = 'shock', 'o', -.5; dy = -50 * max(0, math.sin(min(1, u / .4) * math.pi)) * (u < .4); hands = ((-.55, -.2), (.4, .3)); lk = (-.9, 0)
    elif t < 20.5: ey, mt, lk = 'open', speak(t, 'o', [(19.6, 20.35)]), (-.9, .2); hands = ((.05, -.42), (.3, .45))
    elif t < JUNK: ey, mt, lk = 'happy', speak(t, 'smirk', [(20.6, 21.45)]), (-.6, 0); hands = ((-.3, .2), (.3, .2))
    elif t < 22.35: u = ease((t - JUNK) / .25); ey, mt, lk = 'squint', 'smirk', (-.3, .6); hands = ((-.55, lerp(.2, .35, u)), (-.1, lerp(.2, .35, u))); bga = math.pi * u * (1 - ease((t - 22.15) / .2))
    else: ey, mt, lk = 'happy', 'smirk', (-.6, -.2); hands = ((-.4, -.55), (.3, .45))
    c.save(); flipx(c, x, flip)
    put(c, GRAN, x, y + dy, GS, shadow=True, side=side, step=step, stride=st, tilt=tilt, hands=hands, hd=dict(eyes=blink(t, ey, 21), mth=mt, look=lk, brow=br))
    g1 = hand_w(GRAN, x, y + dy, GS, hands, side, 1); g0 = hand_w(GRAN, x, y + dy, GS, hands, side, -1)
    if 20.5 < t < 22.35: bag(c, (g0[0] + g1[0]) / 2 - 70, (g0[1] + g1[1]) / 2 + 30 + (150 * math.sin(bga / 2) if bga else 0), bga)
    else: bag(c, g1[0], g1[1] - 20, .1 * math.sin(t * 2))
    if coat: toy(c, 'coat', g0[0] if not side else g1[0], g0[1] - 10 if not side else g1[1] - 10)
    if candy:
        c.save(); c.translate(g0[0], g0[1] - 14); c.rotate(.3 * math.sin(t * 6)); shape(c, blob(0, 0, 14, 991, 7, 1.3, .9), 'yellow', 5, 992)
        for e in (-1, 1): shape(c, [(e * 16, 0), (e * 32, -12), (e * 32, 12)], 'orange', 4, 993 + e)
        c.restore()
    c.restore()

# ------------------------------------------------------------ the avalanche + Grandma's junk
def hp(x): return 108 + 132 * clamp((x - 1200) / 540) ** 1.3 if x <= 1760 else 0
def heap(c, t):
    if t < BURST: return
    u = clamp((t - BURST) / .55); f = lerp(1760, 1170, ease(u))
    for row, (yo, sc) in enumerate(((0, 1.0), (34, .62))):
        for k in range(28):
            x = 1760 - k * 21 - row * 9
            if x < f: break
            h = hp(x) * sc * clamp((t - BURST) / .5 + .2); r = random.Random(k * 3 + row)
            shape(c, blob(x, GY + 30 + yo - h * .55, max(26, h * .5), 1000 + k + 40 * row, 8, 1.15, .85), LCOL[(k * 3 + row) % len(LCOL)], 7, 1001 + k + 40 * row)
FLY = [('shirt', 1250, .0, .9), ('teddy', 1470, .05, 1), ('shirt', 1380, .1, .4), ('train', 1610, .14, 1), ('robot', 1330, .2, 1), ('shirt', 1700, .22, .7),
       ('vacuum', 1660, .3, 1), ('shirt', 1530, .34, .2), ('coat', 1440, .26, 1)]
def flyers(c, t):
    if t < BURST: return
    for i, (k, lx, d, s) in enumerate(FLY):
        u = clamp((t - BURST - d) / .5)
        if t < BURST + d: continue
        x0, y0 = (CLX, BK - 220) if k != 'coat' else (CL1 - 26, KNY)
        ly = GY + 30 - hp(lx) * .95 + (0 if k in ('shirt',) else 10)
        x = lerp(x0, lx, u); y = lerp(y0, ly, u) - (240 + 40 * i % 3) * math.sin(math.pi * u); a = (1 - u) * 6 * (1 if i % 2 else -1) + (.35 if k == 'vacuum' else .15 * (i % 3 - 1))
        toy(c, k, x, y - (120 if k == 'coat' and u >= 1 else 0) * 0, a, s if k == 'shirt' else 1)
def ball(c, t):
    if t < BURST: return
    u = t - BURST
    if u < .5: x = lerp(CLX, 1250, u / .5); y = lerp(BK - 200, GY - 160, u / .5) - 300 * math.sin(math.pi * u / .5)
    else:
        v = clamp((u - .5) / 1.6); x = lerp(1250, 1080, 1 - (1 - v) ** 2); y = LANE - 10 - 90 * abs(math.sin(v * 3 * math.pi)) * (1 - v) ** 1.5 - 20 * (1 - clamp(v * 5))
    toy(c, 'ball', x, y, -x / 36)
JN = [('yarn', 'yellow'), ('tissue', 'paper'), ('yarn', 'teal'), ('slipper', 'brick'), ('tissue', 'paper'), ('pot', 'teal'), ('yarn', 'orange'), ('spoon', 'paper'),
      ('tissue', 'paper'), ('slipper', 'brick'), ('yarn', 'brick'), ('tissue', 'paper'), ('yarn', 'teal'), ('spoon', 'yellow')]
def junk(c, t):
    if t < JUNK + .05: return
    for i, (k, col) in enumerate(JN):
        t0 = JUNK + .05 + .045 * i
        if t < t0: continue
        r = random.Random(i + 300); u = clamp((t - t0) / .3); lx = 1700 + r.uniform(0, 300) + (i % 2) * 20; ly = LANE + 30 - 60 * (i // 5) - r.uniform(0, 30)
        x = lerp(1830, lx, u); y = lerp(GY - 130, ly, u ** 2); a = u * r.uniform(-4, 4)
        c.save(); c.translate(x, y); c.rotate(a)
        if k == 'yarn':
            c.arc(0, 0, 26, 0, 7); c.set_source_rgb(*C[col]); c.fill()
            for q in range(3): c.arc(0, 0, 26 - 7 * q, q, q + 3); c.set_source_rgb(*C['ink']); c.set_line_width(3.5); c.stroke()
            c.arc(0, 0, 26, 0, 7); c.set_line_width(5); c.stroke()
        elif k == 'tissue': shape(c, blob(0, 0, 24, 1100 + i, 7, 1.2, .9), col, 5, 1101 + i)
        elif k == 'slipper': shape(c, [(-40, -8), (30, -14), (44, 0), (30, 12), (-40, 12)], col, 6, 1120 + i); flat(c, [(-10, -12), (30, -16), (36, -4), (-6, -2)], 'yellow')
        elif k == 'pot': shape(c, blob(0, 0, 30, 1130, 9, 1.1, .85), col, 6, 1131); line(c, [(26, -6), (50, -24)], 10, 1132, col, .7); box(c, -8, -34, 16, 10, 'ink', 4, 1133)
        elif k == 'spoon': brush(c, (-34, 0), (20, 0), 7, 1140 + i, 0, 'ink', .8); shape(c, blob(30, 0, 12, 1141, 7, 1.3, .9), col, 4, 1142)
        c.restore()
def cat(c, t):
    ey = 'closed'
    if BURST < t < 20.2: ey = 'shock'
    elif DING < t < 13.8 or JUNK < t < 22.2: ey = 'open'
    cat_body(c, CL0 + 30, DT - 44, .9, t, ey, (.6, .3) if ey != 'shock' else (-.5, .4))
def poof(c, t, t0, x, y, n=14, d=.5, sd=0):
    v = (t - t0) / d
    if 0 < v < 1:
        for k in range(n): r = random.Random(k + sd); a = r.uniform(-3.1, 0); dd = 40 + 260 * ease(v); c.arc(x + dd * math.cos(a) * 1.3, y + dd * math.sin(a) + 160 * v * v, r.uniform(14, 34) * (1 - v), 0, 7); c.set_source_rgba(*C['paper'], .95 * (1 - v)); c.fill()
def rings(c, t, t0, x, y, d=.7):
    v = (t - t0) / d
    if 0 < v < 1:
        for k in range(3):
            r = 60 + 300 * clamp(v - k * .15); c.arc(x, y, r, -2.6, -.5); c.set_source_rgba(*C['yellow'], .8 * (1 - v)); c.set_line_width(10 - 2 * k); c.stroke()

# ------------------------------------------------------------ camera + frame
CAMX = [(0, 860), (1.8, 880), (2.9, 920), (4.6, 1500), (5.6, 1470), (6.2, 1440), (9.0, 1430), (9.6, 1390), (10.8, 1560), (12.0, 1600), (13.0, 1700),
        (13.9, 1820), (16.8, 1780), (18.2, 1720), (19.2, 1600), (20.2, 1580), (21.3, 1700), (24.6, 1720)]
CAMZ = [(0, 1.14), (1.8, 1.12), (2.9, 1.1), (4.6, 1.05), (5.6, 1.0), (6.2, .97), (9.0, .97), (9.6, .95), (10.8, 1.02), (12.0, 1.06), (13.0, 1.02),
        (13.9, 1.0), (16.8, 1.03), (18.2, 1.0), (19.2, .98), (20.2, .98), (21.3, 1.04), (24.6, 1.12)]
SUBS = [(0, 1.65, '"GRANDMA\'S COMING!!"', 140), (1.8, 2.8, '"I got this."', 96), (5.0, 5.7, '"DONE!"', 112), (6.55, 7.3, '"SCORE!"', 118), (8.95, 9.8, '"THREE-POINTER!!"', 136),
        (10.0, 10.8, '"MAKE ROOM!!"', 132), (10.9, 11.85, '"PUUUSH!!"', 150), (11.9, 12.4, 'CLICK.', 80), (12.45, 13.05, '"...perfect."', 70), (DING, 13.85, 'DING DONG!', 110),
        (13.95, 14.9, '"Hello, darlings!"', 96), (15.0, 16.0, '"I\'ll hang my COAT."', 92), (16.1, 16.9, '"NOOO!!"', 156), (17.3, 17.95, '"...phew."', 66), (18.0, 18.3, 'creak...', 70),
        (18.35, 19.4, 'WHOOOSH!!', 156), (19.6, 20.4, '"...oh my."', 76), (20.6, 21.5, '"Candy, anyone?"', 96), (21.75, 22.5, 'FLUMP!!', 150), (22.8, 24.6, '"...runs in the FAMILY."', 80)]
def render(f):
    t = f / FPS; ink.BOIL[0] = f // 12; s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
    cx, z = spline(t, CAMX), spline(t, CAMZ); cy = 1010 - 40 * (z - 1.1); hw = 540 / z + 60; vis = lambda a, b: b > cx - hw and a < cx + hw
    q = .9 * math.exp(-max(0, t - BURST) * 3) * (t > BURST) + .4 * math.exp(-max(0, t - JUNK - .1) * 5) * (t > JUNK + .1) + .25 * math.exp(-max(0, t - 4.9) * 8) * (t > 4.9)
    sx, sy = 9 * q * math.sin(t * 47), 8 * q * math.sin(t * 39 + 1)
    c.save(); c.translate(540 + sx, 960 + sy); c.scale(z, z); c.translate(-cx, -cy)
    interior(c, t); ground(c, cx, hw)
    if vis(CL0 - 100, CL1 + 100): closet(c, t); cat(c, t)
    if vis(FD0 - 60, FD1 + 60): frontdoor(c, t)
    if vis(-100, 1100): tree(c, t, 790) if vis(500, 1100) else None; sofa(c) if vis(280, 780) else None
    vacuum(c, t)
    gran(c, t) if t < 17.2 else None
    mom(c, t); dad(c, t); son(c, t); toys(c, t)
    heap(c, t); flyers(c, t); ball(c, t)
    if t >= 17.2: gran(c, t)
    junk(c, t)
    rings(c, t, DING, FD1 - 30, BK - 300); poof(c, t, BURST, 1600, GY - 60, 18, .7, 5); poof(c, t, JUNK + .2, 1860, LANE, 10, .5, 9)
    c.restore()
    for x, k in ((-500, 0), (350, 1), (1200, 0), (1900, 2), (2700, 1)):        # foreground silhouettes slide faster
        px = 540 + (x - cx * 1.45) * z + 300
        if -300 < px < 1400:
            if k == 0:
                shape(c, [(px - 90, 1930), (px - 80, 1700), (px + 80, 1700), (px + 90, 1930)], 'ink', 0, 2100); flat(c, [(px - 110, 1700), (px + 110, 1700), (px + 100, 1660), (px - 100, 1660)], 'ink')
            elif k == 1:
                for dx, r in ((-70, 90), (40, 110), (130, 80)): c.arc(px + dx, 1800, r, 0, 7); c.set_source_rgb(*C['ink']); c.fill()
                shape(c, [(px - 60, 1930), (px - 40, 1820), (px + 80, 1820), (px + 100, 1930)], 'ink', 0, 2101)
            else:
                shape(c, [(px - 160, 1930), (px - 150, 1760), (px + 150, 1740), (px + 170, 1930)], 'ink', 0, 2102); shape(c, [(px - 180, 1770), (px - 120, 1700), (px + 140, 1690), (px + 190, 1760)], 'ink', 0, 2103)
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
