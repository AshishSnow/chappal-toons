"""INK one-shot: "ONE MORE TRY" (ink_claw). ONE continuous take through a winter-break arcade:
snowy entrance + coin changer (left) -> row of arcade cabinets with a sleeping cat -> the big claw machine + prize counter with the CLERK (right).
Carriers: the claw + the big yellow bear, Dad running for change with a cup of coins (coins he drops STAY on the floor),
the bear flung onto the chute wall, the plush avalanche, one last rolling coin."""
import sys, subprocess
from ink import *
import ink
from ink_whisper import key, pick, spline, words
from ink_cocoa import put, blob
from ink_airport import lin, flipx, cat_head
NAME = 'ink_claw'; FPS = 24; T = 24.6; N = int(T * FPS)
WALL = 1180; GY = 1275; KS, MS, DS, CS = .64, .66, .70, .66
MX0, MX1 = 1530, 1950; GTOP, GBOT = 565, 1010             # claw machine outer x, glass top/bottom
DOOR = (1556, 1118, 84, 96)                                # prize door on the base
LIP = (1606, 878)                                          # top of the inner chute wall
PED = (1440, 1046, 90)                                     # control pedestal x, top, width
CHG = 300                                                  # coin changer x
CLX = 2150                                                 # clerk
AV = 17.85                                                 # avalanche starts
def speak(t, mt, spans, r=7):
    for a, b in spans:
        if a < t < b and int(t * r) % 2: return 'o'
    return mt
def blink(t, ey, o=0): return 'closed' if ey == 'open' and int(t * 24 + o) % 78 < 3 else ey
def hand_w(ch, x, y, s, hands, side=False, e=1, lean=0, cr=0, step=0, stride=0):
    k = .55 if side else 1; lg = ch['leg'] * (1 - cr) - abs(math.sin(step)) * stride * .12; tor = ch['tor']; ty = -lg - tor; h = hands[0 if e < 0 else 1]
    hx = e * (ch['sh'] * k - 12) + h[0] * tor; hy = ty + 26 + h[1] * tor; px, py = hx, hy + lg; ca, sa = math.cos(lean), math.sin(lean)
    return x + s * (px * ca - py * sa), y + s * (px * sa + py * ca - lg)

# ------------------------------------------------------------ the plush heap
def g_av(t): return ease((t - AV - .05) / 1.4)
def mound(x, t, full=False):
    g = 1 if full else g_av(t)
    if x > 1640: return 0
    return g * 290 * math.exp(-((x - 1300) / 235) ** 2)
KINDS = ('cat', 'bear', 'duck', 'bunny')
PIN, PFIN = [], []
_r = random.Random(5)
for i in range(34):
    row = i // 9; xi = 1630 + (i % 9) * 34 + (17 if row % 2 else 0) + _r.uniform(-6, 6); PIN.append((min(1915, xi), 990 - row * 28 - 18 * math.sin((xi - 1620) / 300 * math.pi) * (row > 0), KINDS[i % 4], 27 + _r.uniform(-3, 4), _r.uniform(-.5, .5)))
order = sorted(range(34), key=lambda i: PIN[i][0])
TE = {i: AV + .04 + .036 * n for n, i in enumerate(order)}
AVL = [(TE[i], 'm', i, PIN[i][2], PIN[i][3], PIN[i][4]) for i in range(34)] + [(AV + .06 + .0135 * m, 'x', 100 + m, KINDS[(m * 3) % 4], 30 + _r.uniform(-4, 5), _r.uniform(-.6, .6)) for m in range(76)]
AVL.sort()
SLOTS = []
while len(SLOTS) < len(AVL):
    fx = _r.uniform(1000, 1630); fy = _r.uniform(GY - mound(fx, 0, True) + 22, GY + 12)
    if abs(fx - 1235) < 80 and fy < 1060: continue
    if abs(fx - 1430) < 40 and fy < GY - mound(fx, 0, True) + 60: continue
    SLOTS.append((fx, fy))
SLOTS.sort(key=lambda p: -p[1])
FIN = {a[2]: SLOTS[n] for n, a in enumerate(AVL)}
MOMP = 105; FIN[MOMP] = (1080, 828)                          # this one lands on Mom's head
def plush(c, x, y, r, kind, a=0, sd=0):
    col = {'cat': 'orange', 'bear': 'teal', 'duck': 'yellow', 'bunny': 'paper', 'big': 'yellow'}[kind]
    c.save(); c.translate(x, y); c.rotate(a)
    if kind == 'cat':
        for e in (-1, 1): shape(c, [(e * r * .3, -r * .6), (e * r * .75, -r * 1.25), (e * r * .85, -r * .45)], col, 4, 800 + sd + e)
    elif kind in ('bear', 'big'):
        for e in (-1, 1): shape(c, blob(e * r * .62, -r * .72, r * .32, sd + e, 7), col, 4, 803 + sd + e)
    elif kind == 'bunny':
        for e in (-1, 1): shape(c, [(e * r * .15, -r * .7), (e * r * .2, -r * 1.7), (e * r * .5, -r * 1.65), (e * r * .5, -r * .65)], col, 4, 806 + sd + e)
    shape(c, blob(0, 0, r, sd, 9, 1, .9), col, 5 if r < 40 else 7, 810 + sd)
    if kind == 'big': shape(c, blob(0, r * .35, r * .5, sd + 3, 8, 1, .8), 'orange', 5, 812 + sd)
    if kind == 'duck': shape(c, [(r * .5, -r * .05), (r * 1.05, r * .1), (r * .5, r * .3)], 'orange', 4, 813 + sd)
    for e in (-1, 1): c.arc(e * r * .3, -r * .12, max(3, r * .1), 0, 7); c.set_source_rgb(*C['ink']); c.fill()
    if kind == 'big': line(c, [(-r * .16, r * .12), (0, r * .2), (r * .16, r * .12)], 5, 814)
    c.restore()

# ------------------------------------------------------------ claw + bear
CXK = [(0, 1780), (2.4, 1780), (2.95, 1660), (10.7, 1660), (11.0, 1700), (11.75, 1700), (12.05, 1585), (24.6, 1585)]
CYK = [(0, 690), (1.3, 902), (1.6, 902), (2.5, 640), (10.85, 640), (11.22, 900), (11.48, 900), (11.85, 690), (16.95, 690), (17.32, 772), (17.6, 772), (18.4, 640)]
GK = [(0, 0), (1.3, 0), (1.52, 1), (2.98, 1), (3.12, 0), (11.22, 0), (11.42, 1), (12.02, 1), (12.1, 0)]
def claw_x(t): return key(t, CXK)
def claw_y(t): return key(t, CYK)
def shake(t): return 8 * math.sin(t * 47) * (12.9 < t < 13.85)
def bear_pos(t):
    """(x, y, angle, where) where = 'in' (inside the glass), 'out' (in the room), None (inside the base)"""
    if t < 1.52: return 1780, 935, -.15, 'in'
    if t < 2.98: return claw_x(t), claw_y(t) + 78, .05 * math.sin(t * 9), 'in'
    if t < 3.45:
        u = (t - 2.98) / .47; return lerp(1660, 1700, u), lerp(claw_y(2.98) + 78, 940, u * u) - 30 * abs(math.sin(u * 7)) * (1 - u) * (u > .6), u * 4, 'in'
    if t < 11.42: return 1700, 940, 4.0 - 4 * math.pi / 2 * 0 + .1, 'in'
    if t < 12.05: return claw_x(t) + 8, claw_y(t) + 92, .5 * math.sin((t - 11.42) * 11), 'in'
    if t < 12.38:
        u = (t - 12.05) / .33; return lerp(1593, LIP[0], u), lerp(claw_y(12.05) + 92, LIP[1] - 42, u) - 70 * math.sin(math.pi * u), -2.5 * u, 'in'
    if t < 17.32:
        w = .12 * math.sin((t - 12.38) * 13) * math.exp(-(t - 12.38) * 3) + (.22 * math.sin(t * 21) if 12.9 < t < 13.85 else 0)
        return LIP[0] + shake(t), LIP[1] - 42, -.35 + w, 'in'
    if t < 17.62:
        u = (t - 17.32) / .3; return lerp(LIP[0], 1572, u), lerp(LIP[1] - 42, 1000, u * u), -.35 - 3 * u, 'in'
    if t < AV + .02: return 0, 0, 0, None
    if t < 18.9:
        u = clamp((t - AV - .02) / .45); x = lerp(1590, 1445, u); y = lerp(1165, GY - mound(1445, t) - 44, u) - 150 * math.sin(math.pi * u); return x, y, 5 * (1 - u), 'out'
    return None
def claw(c, t):
    x, y, g = claw_x(t) + shake(t), claw_y(t), key(t, GK)
    box(c, x - 34, GTOP + 22, 68, 26, 'brick', 7, 820)
    brush(c, (x, GTOP + 46), (x, y - 30), 6, 821, 0, 'ink', .9)
    shape(c, [(x - 24, y - 36), (x + 24, y - 36), (x + 18, y + 4), (x - 18, y + 4)], 'yellow', 7, 822)
    for e in (-1, 0, 1):
        o = 1 - g; p = [(x + e * 12, y), (x + e * (16 + 26 * o), y + 36), (x + e * (8 + 22 * o) - (0 if e else 0), y + 62)]
        if e == 0: p = [(x, y), (x + 4, y + 40 - 6 * g), (x - 2, y + 58 - 8 * g)]
        line(c, p, 15, 823 + e, 'ink', .7); line(c, p, 6, 826 + e, 'paper', .7)

# ------------------------------------------------------------ set
def walls(c, t, vis):
    flat(c, [(-700, -800), (2700, -800), (2700, WALL), (-700, WALL)], 'navy')
    for k in range(18):
        x = -650 + 190 * k; flat(c, [(x, 330), (x + 95, 380), (x + 190, 330), (x + 190, 352), (x + 95, 402), (x, 352)], 'teal', .55)
    for k in range(26):
        r = random.Random(k + 40); x, y = r.uniform(-650, 2650), r.uniform(-300, 300); s = r.uniform(8, 16) * (1 + .3 * math.sin(t * 3 + k)); P = [(x + s * (1 if j % 2 == 0 else .4) * math.sin(j * math.pi / 4), y - s * (1 if j % 2 == 0 else .4) * math.cos(j * math.pi / 4)) for j in range(8)]; flat(c, P, 'yellow', .5)
    flat(c, [(-700, 1000), (2700, 1000), (2700, WALL), (-700, WALL)], 'teal', .35); brush(c, (-700, 1000), (2700, 1000), 9, 830, 0, 'ink', .7)
    if vis(-600, 200):                                                  # entrance: glass doors onto the snowy night
        window(c, -380, 560, 210, 560, t * 2.2, 'teal'); window(c, -110, 560, 210, 560, t * 2.2 + 3, 'teal')
        box(c, -420, 440, 560, 80, 'brick', 10, 831); words(c, 'ARCADE', -140, 500, 58, 'yellow')
        flat(c, [(-420, 1120), (140, 1120), (300, 1500), (-560, 1500)], 'paper', .08)
    if vis(CHG - 120, CHG + 140): changer(c, t)
    for k, (x, col) in enumerate(((560, 'brick'), (745, 'teal'), (930, 'orange'))):
        if vis(x - 20, x + 180): cabinet(c, x, col, t, k)
    if vis(MX0 - 120, MX1 + 60):
        g = cairo.RadialGradient(1740, 800, 30, 1740, 800, 640); g.add_color_stop_rgba(0, *C['yellow'], .2 + .14 * (t > AV) * (int(t * 10) % 2)); g.add_color_stop_rgba(1, *C['yellow'], 0); c.set_source(g); c.rectangle(1000, 150, 1500, 1300); c.fill()
    if vis(2000, 2400):                                                 # prize wall behind the counter
        box(c, 2010, 560, 330, 80, 'orange', 9, 832); words(c, 'PRIZES', 2175, 620, 56, 'paper')
        for j in range(3):
            y = 760 + 120 * j; flat(c, [(2020, y), (2330, y), (2330, y + 14), (2020, y + 14)], 'brick')
            for q in range(5): plush(c, 2050 + 62 * q, y - 24, 20, KINDS[(q + j) % 4], 0, 30 + q + 5 * j)
def changer(c, t):
    x = CHG; box(c, x - 75, 800, 150, GY - 800, 'teal', 11, 840, ); box(c, x - 85, 740, 170, 70, 'yellow', 10, 841); words(c, 'CHANGE', x, 790, 36, 'ink')
    box(c, x - 40, 900, 80, 22, 'ink', 6, 842); words(c, '$', x, 980, 40, 'paper')
    shape(c, [(x - 52, 1108), (x + 52, 1108), (x + 44, 1160), (x - 44, 1160)], 'ink', 8, 843)
    for k in range(3): shape(c, [(x - 60 + 10 * k, 740 - 34 - 18 * k), (x - 6 + 10 * k, 740 - 34 - 18 * k), (x - 12 + 10 * k, 740 - 4 - 18 * k), (x - 54 + 10 * k, 740 - 4 - 18 * k)], 'paper', 5, 844 + k) if t < 7.45 or k < 2 else None
def cabinet(c, x, col, t, k):
    shape(c, [(x, 780), (x + 150, 780), (x + 150, GY), (x, GY)], col, 11, 850 + k)
    box(c, x - 6, 740, 162, 56, 'ink', 8, 853 + k); words(c, ('ZAP!', 'GO!', 'WOW!')[k], x + 75, 783, 34, 'yellow')
    box(c, x + 18, 830, 114, 110, 'ink', 8, 856 + k)
    r = random.Random(k * 7 + int(t * 3)); [flat(c, [(px, py), (px + 14, py), (px + 14, py + 14), (px, py + 14)], r.choice(('yellow', 'orange', 'teal', 'paper'))) for px, py in ((x + 30 + r.randrange(80), 845 + r.randrange(80)) for _ in range(6))]
    shape(c, [(x - 10, 980), (x + 160, 980), (x + 150, 1030), (x, 1030)], 'navy', 8, 859 + k); brush(c, (x + 45, 1000), (x + 50, 965), 8, 862 + k); c.arc(x + 50, 962, 9, 0, 7); c.set_source_rgb(*C['orange']); c.fill()
    for e in range(2): c.arc(x + 95 + 26 * e, 1004, 10, 0, 7); c.set_source_rgb(*C[('yellow', 'brick')[e]]); c.fill()
def cat(c, t):
    x, y = 1010, 742; c.save(); c.translate(x, y); shape(c, blob(0, -24, 46, 5, 9, 1.15, .55), 'orange', 7, 870); brush(c, (44, -8), (70, 22), 9, 871, .2, 'orange')
    ey = 'open' if 7.55 < t < 10.6 else 'shock' if AV < t < 19.0 else 'closed'
    lk = (-.8, .2) if t < 9.0 else (.3, .2) if t < 10.6 else (.6, .3)
    c.translate(-44, -34 - (14 if ey == 'shock' else 0)); cat_head(c, t, .9, ey, lk); c.restore()
def machine(c, t):
    sx = shake(t); c.save(); c.translate(sx, 0)
    box(c, MX0, GBOT, MX1 - MX0, GY - GBOT, 'teal', 12, 880)
    box(c, MX0 + 10, 1030, MX1 - MX0 - 20, 46, 'navy', 7, 881)
    dx, dy, dw, dh = DOOR; box(c, dx, dy, dw, dh, 'ink', 8, 882)
    fo = key(t, [(AV - .02, 0), (AV + .05, 1), (21.9, 1), (22.2, .4)])          # flap open while things pour out
    shape(c, [(dx + 6, dy + 6), (dx + dw - 6, dy + 6), (dx + dw - 6 - 30 * fo, dy + dh - 30 - 40 * fo), (dx + 6 - 30 * fo, dy + dh - 30 - 40 * fo)], 'navy', 6, 883)
    flat(c, [(MX0 + 14, GTOP), (MX1 - 14, GTOP), (MX1 - 14, GBOT), (MX0 + 14, GBOT)], 'paper', .55)
    flat(c, [(MX0 + 14, GTOP), (MX1 - 14, GTOP), (MX1 - 14, GTOP + 40), (MX0 + 14, GTOP + 40)], 'ink', .25)
    brush(c, (MX0 + 20, GTOP + 36), (MX1 - 20, GTOP + 36), 10, 884, 0, 'ink', .9)
    for i, (x, y, kd, r, a) in enumerate(PIN):                          # the pile
        if t >= TE[i]: continue
        if t > AV - .3:
            u = clamp((t - (TE[i] - .22)) / .22); x = lerp(x - 40 * ease((t - AV + .3) / .4), 1575, u); y = lerp(y, 1000, u * u)
        plush(c, x, y, r, kd, a, i)
    if t > AV: c.save(); c.translate(0, 0); flat(c, [(1612, 1000), (MX1 - 16, 1000), (MX1 - 16, 1008), (1612, 1008)], 'ink', .4); c.restore()
    b = bear_pos(t)
    if b and b[3] == 'in': plush(c, b[0], b[1], 48, 'big', b[2], 77)
    claw(c, t)
    brush(c, (1548, LIP[1]), (1548, GBOT), 9, 886, 0, 'paper', .8); brush(c, (LIP[0], LIP[1]), (LIP[0], GBOT), 9, 887, 0, 'paper', .8); brush(c, (1548, LIP[1]), (LIP[0], LIP[1]), 9, 888, 0, 'paper', .8)
    for e in (0, 1): flat(c, [(MX0 + 60 + 170 * e, GTOP + 60), (MX0 + 90 + 170 * e, GTOP + 60), (MX0 + 10 + 170 * e, GTOP + 260), (MX0 - 20 + 170 * e, GTOP + 260)], 'paper', .28)
    for xx in (MX0, MX1 - 16): box(c, xx, GTOP - 10, 16, GBOT - GTOP + 10, 'teal', 8, 889 + int(xx))
    box(c, MX0 - 14, 420, MX1 - MX0 + 28, 150, 'yellow', 12, 891); words(c, 'GRAB IT!', (MX0 + MX1) / 2, 520, 70, 'brick')
    jp = t > AV
    for k in range(11):
        for yy in (440, 552):
            x = MX0 + 10 + 40 * k; on = (int(t * 10) + (k % 2)) % 2 == 0 if jp else (k + int(t * 5)) % 3 == 0; c.arc(x, yy, 9, 0, 7); c.set_source_rgb(*C['ink']); c.fill(); c.arc(x, yy, 6, 0, 7); c.set_source_rgb(*C[('orange' if k % 2 else 'paper') if on else 'navy']); c.fill()
    if jp and t < 21.0:
        for k in range(10): q = k * .628 + t * .8; L = 140 + 40 * math.sin(t * 9 + k); brush(c, (1740 + 260 * math.cos(q), 495 + 120 * math.sin(q)), (1740 + (260 + L) * math.cos(q), 495 + (120 + L * .5) * math.sin(q)), 8, 893 + k, 0, 'yellow')
    c.restore()
def pedestal(c, t, op):
    x, top, w_ = PED; box(c, x, top, w_, GY - top, 'orange', 10, 900); box(c, x + 30, 1120, 30, 46, 'ink', 6, 901)
    jx = 16 * math.sin(t * 8) * op; brush(c, (x + 28, top), (x + 28 + jx, top - 44), 9, 902); c.arc(x + 28 + jx, top - 48, 13, 0, 7); c.set_source_rgb(*C['brick']); c.fill()
    press = 4 * (16.9 < t < 17.05); shape(c, [(x + 56, top), (x + 58, top - 14 + press), (x + 78, top - 14 + press), (x + 80, top)], 'yellow', 6, 903)
def counter(c, t):
    box(c, 2035, 1060, 290, GY - 1060, 'yellow', 11, 905); flat(c, [(2035, 1060), (2325, 1060), (2325, 1080), (2035, 1080)], 'brick'); words(c, 'PRIZES', 2180, 1180, 44, 'brick')
def floor_(c, cx, hw):
    flat(c, [(-700, WALL), (2700, WALL), (2700, 2700), (-700, 2700)], 'brick')
    for k in range(70):
        r = random.Random(k * 3 + 1); x = r.uniform(-650, 2650); y = r.uniform(WALL + 30, 1900)
        if abs(x - cx) > hw + 300: continue
        col = r.choice(('yellow', 'teal', 'paper', 'orange')); s = 10 + (y - WALL) * .03
        if k % 3 == 0: c.arc(x, y, s, 0, 7); c.set_source_rgba(*C[col], .45); c.fill()
        elif k % 3 == 1: flat(c, [(x, y - s), (x + s, y + s), (x - s, y + s)], col, .45)
        else: brush(c, (x - s, y), (x + s, y - s * .6), s * .5, 910 + k, 0, col, .6)
    brush(c, (cx - hw, WALL), (cx + hw, WALL), 13, 909, 0, 'ink', .9)

# ------------------------------------------------------------ coins
def coin(c, x, y, s=1, a=0):
    c.save(); c.translate(x, y); c.rotate(a); c.scale(s, s * .55); c.arc(0, 0, 13, 0, 7); c.set_source_rgb(*C['ink']); c.fill(); c.arc(0, 0, 9, 0, 7); c.set_source_rgb(*C['yellow']); c.fill(); c.restore()
def cup(c, x, y, fill, inv=False):
    c.save(); c.translate(x, y); c.rotate(math.pi if inv else 0)
    shape(c, [(-26, -10), (26, -10), (20, 52), (-20, 52)], 'paper', 6, 920); flat(c, [(-23, 10), (23, 10), (22, 22), (-22, 22)], 'brick')
    if fill > .05 and not inv:
        h = 26 * fill; shape(c, [(-28, -8), (-18, -8 - h * .8), (0, -10 - h), (18, -8 - h * .8), (28, -8)], 'yellow', 5, 921)
        for k in range(4): c.arc(-14 + 9 * k, -12 - h * .5 + 5 * (k % 2), 4, 0, 7); c.set_source_rgb(*C['orange']); c.fill()
    c.restore()
DROPS = [(8.6 + .14 * k + .05 * (k % 3)) for k in range(12)]
def cup_fill(t): return key(t, [(7.6, 0), (8.4, 1), (10.3, .8), (11.0, .65), (12.0, .45), (12.8, .3), (14.0, .15), (14.8, 0)])
def floor_coins(c, t):
    for k in range(9):                                                  # spilled at the changer
        if t > 7.9 + .05 * k: r = random.Random(k); coin(c, CHG - 40 + r.uniform(0, 220), GY + 8 + r.uniform(0, 40), 1, 0)
    for k, td in enumerate(DROPS):                                      # dropped on the run back
        if t > td:
            x = dad_x(td) + 60; u = clamp((t - td) / .25); r = random.Random(k + 20); coin(c, x + 30 * u, lerp(GY - 300, GY + 12 + r.uniform(0, 30), u * u), 1, 0)
    if 7.6 < t < 8.45:                                                  # stream from the tray into the cup
        hx, hy = dad_hand(t)
        for k in range(8):
            u = (t * 3 + k / 8) % 1; coin(c, lerp(CHG, hx, u), lerp(1135, hy - 20, u) - 70 * math.sin(math.pi * u), 1, u * 5)
    if t > 21.7:                                                        # the last coin rolls out of the prize door
        u = clamp((t - 21.7) / .7); x = lerp(1590, 1372, 1 - (1 - u) ** 2); y = GY - mound(x, t) - 10 if x < 1560 else 1170
        if t < 22.45: coin(c, x, y, 1.1, -x / 10)
    if t > 15.9:                                                        # the empty cup Dad dropped
        u = clamp((t - 15.9) / .3); cup(c, lerp(1300, 1320, u), lerp(1080, GY - 20, u * u), 0, False) if u < 1 else (c.save(), c.translate(1320, GY - 18), c.rotate(1.57), cup(c, 0, 0, 0), c.restore())

# ------------------------------------------------------------ cast
DXK = [(0, 1340), (6.0, 1340), (7.3, 470), (8.5, 470), (10.3, 1340), (12.85, 1340), (12.95, 1400), (13.85, 1400), (14.0, 1340), (15.2, 1340), (15.8, 1235)]
def dad_x(t):
    if 6.0 < t < 7.3 or 8.5 < t < 10.3: return lin(t, DXK)
    return key(t, DXK)
def dad_state(t):
    x = dad_x(t); y = GY; side = False; flip = False; st = 0; step = 0; lean = 0; cr = 0; tilt = 0; hands = ((-.15, .72), (.15, .72)); lk = (.6, -.2); ey = 'open'; mt = 'flat'; br = 0
    if t < 1.52: side = True; hands = ((.45, .15), (.55, .12)); lean = .14; ey = 'squint'; mt = speak(t, 'teeth', [(.05, 1.25)]); br = .4
    elif t < 2.98: hands = ((-.5, -.62), (.5, -.62)); ey = 'happy'; mt = speak(t, 'shout', [(1.6, 2.5)], 9); lk = (.6, -.6)
    elif t < 3.9: hands = ((-.32, -.78), (.32, -.78)); ey = 'shock'; mt = 'shout'; lk = (.6, -.2); br = -.8; tilt = .05 * math.sin(t * 20)
    elif t < 5.2: ey = 'squint'; lk = (-.85, 0); hands = ((-.15, .72), (.45, .05)); br = .5
    elif t < 6.0: ey = 'angry'; mt = speak(t, 'teeth', [(5.25, 6.0)]); lk = (-.85, 0); hands = ((-.15, .72), (.38, -.3)); br = -1; tilt = -.04
    elif t < 7.3: side = True; flip = True; st = 75; step = t * 15; y -= 14 * abs(math.sin(step)); lean = .2; ey = 'angry'; mt = 'teeth'; hands = ((.4, .35), (.5, .1))
    elif t < 8.5: side = True; flip = True; ey = 'happy' if t > 7.6 else 'squint'; mt = 'smirk'; hands = ((.42, .2), (.58, .05)) if t > 7.55 else ((.4, .3), (.65, -.15))
    elif t < 10.3: side = True; st = 75; step = t * 15; y -= 14 * abs(math.sin(step)); lean = .18; ey = 'happy'; mt = speak(t, 'shout', [(9.9, 10.3)], 9); hands = ((.4, .35), (.55, .02))
    elif t < 12.1: side = True; hands = ((.45, .15), (.55, .12)); lean = .14; ey = 'squint'; mt = 'teeth'; br = .4
    elif t < 12.9: ey = 'shock'; mt = speak(t, 'shout', [(12.15, 12.8)], 9); hands = ((-.45, -.5), (.45, -.5)); lk = (.7, -.4); br = -.6
    elif t < 13.85: side = True; hands = ((.75, -.25), (.8, -.35)); lean = .1 + .12 * math.sin(t * 47); ey = 'angry'; mt = 'teeth'; y -= 6 * abs(math.sin(t * 23))
    elif t < 14.8: ey = 'shock'; mt = 'o'; lk = (.95, -.1); hands = ((-.3, .3), (.3, .3)); br = -.4
    elif t < 15.9: ey = 'squint'; mt = speak(t, 'frown', [(14.9, 15.7)]); lk = (.2, .7); hands = ((-.15, .72), (.5, -.35)); tilt = .14; cr = .06; br = .9
    elif t < AV: ey = 'open' if t < 16.95 else 'shock'; lk = (.85, -.2) if t < 16.95 else (.85, -.6); mt = 'flat' if t < 16.95 else 'o'; br = .3
    elif t < 19.9: ey = 'shock'; mt = 'o'; lk = (.6, -.2); tilt = .08 * math.sin(t * 5); br = -.7
    elif t < 20.7: ey = 'open'; mt = 'o'; lk = (.7, -.3); br = .4
    elif t < 22.2: hands = ((.4, .22), (-.4, .22)); ey = 'happy'; mt = speak(t, 'smirk', [(21.1, 21.9)]); tilt = -.06; lk = (0, 0)
    elif t < 22.5: hands = ((.4, .22), (.45, .2)); ey = 'open'; lk = (.4, .8); mt = 'o'
    elif t < 23.75: hands = ((.4, .22), (-.1, -.42)); ey = 'squint'; mt = speak(t, 'smirk', [(22.55, 23.6)]); lk = (.6, .2); br = -.6; tilt = .05
    else: hands = ((.4, .22), (-.1, -.42)); ey = 'shock'; mt = 'o'; lk = (-.6, 0); br = .5
    return dict(x=x, y=y, side=side, flip=flip, st=st, step=step, lean=lean, cr=cr, tilt=tilt, hands=hands, ey=ey, mt=mt, lk=lk, br=br)
def dad_hand(t, e=1):
    d = dad_state(t); hx, hy = hand_w(DAD, d['x'], d['y'], DS, d['hands'], d['side'], e, d['lean'], d['cr'], d['step'], d['st'])
    if d['flip']: hx = 2 * d['x'] - hx
    return hx, hy
def dad(c, t):
    d = dad_state(t); c.save(); flipx(c, d['x'], d['flip'])
    put(c, DAD, d['x'], d['y'], DS, side=d['side'], lean=d['lean'], cr=d['cr'], tilt=d['tilt'] + .015 * math.sin(t * 2), step=d['step'], stride=d['st'], hands=d['hands'], hd=dict(eyes=blink(t, d['ey']), mth=d['mt'], look=d['lk'], brow=d['br']))
    c.restore()
    hx, hy = dad_hand(t)
    if 7.3 < t < 7.55: shape(c, [(hx - 30, hy - 14), (hx + 20, hy - 14), (hx + 20, hy + 10), (hx - 30, hy + 10)], 'teal', 5, 930)          # the bill
    if 7.55 < t < 14.8: cup(c, hx, hy - 14, cup_fill(t))
    elif 14.8 < t < 15.9: cup(c, hx, hy + 10, 0, True); [coin(c, hx, hy + 60 + 30 * ((t * 2) % 1), 1) for _ in range(1) if 15.0 < t < 15.5]
    if 22.45 < t: coin(c, hx, hy - 18, 1.7, .3)
KXK = [(0, 1200), (15.95, 1200), (16.6, 1430), (19.7, 1430), (20.1, 1398)]
def kid_x(t): return key(t, KXK)
def kid_y(t): return GY - mound(kid_x(t), t) * .93 if t > AV else GY
def kid_state(t):
    x = kid_x(t); y = kid_y(t); side = False; st = 0; step = 0; lean = 0; hands = ((-.15, .72), (.15, .72)); lk = (.7, -.5); ey = 'open'; mt = 'o'; br = 0; tilt = 0
    if t < 1.6: mt = 'o'; lk = (.85, -.6)
    elif t < 2.98: ey = 'happy'; mt = 'smirk'; hands = ((-.4, -.4), (.4, -.4)); lk = (.8, -.6)
    elif t < 3.9: ey = 'shock'; mt = 'o'; hands = ((-.32, -.55), (.32, -.55)); lk = (.8, -.3)
    elif t < 6.1: ey = 'squint'; mt = 'flat'; lk = (.85, 0); br = .6
    elif t < 8.5: ey = 'open'; mt = 'flat'; lk = (-.9, 0)
    elif t < 10.3: ey = 'open'; mt = 'o'; lk = (-.6 + .9 * clamp((t - 8.5) / 1.8), 0)
    elif t < 12.1: lk = (.8, -.5)
    elif t < 12.9: ey = 'happy'; mt = 'smirk'; lk = (.8, -.4); hands = ((-.3, -.3), (.3, -.3))
    elif t < 13.95: ey = 'shock'; mt = 'o'; lk = (.85, -.2); hands = ((-.32, -.55), (.32, -.55))
    elif t < 14.8: ey = 'open'; mt = 'flat'; lk = (.95, -.1)
    elif t < 15.95: ey = 'squint'; mt = 'flat'; lk = (.85, .1); br = .7
    elif t < 16.6: side = True; st = 34; step = x * .05; ey = 'squint'; mt = speak(t, 'smirk', [(16.05, 16.8)]); hands = ((.4, .3), (.25, -.85)); lean = .05
    elif t < AV: side = True; ey = 'squint'; mt = 'smirk'; hands = ((.4, .3), (.55, -.5)) if t < 16.8 else ((.4, .3), (.6, -.42)); lean = .05
    elif t < 18.9: ey = 'happy'; mt = 'shout'; hands = ((-.5, -.62), (.5, -.62)); lk = (0, -.4); tilt = .1 * math.sin(t * 7)
    elif t < 19.7: ey = 'happy'; mt = 'smirk'; hands = ((-.3, -.88), (.4, -.5)); lk = (-.3, -.7)
    elif t < 21.05: ey = 'open'; mt = speak(t, 'smirk', [(20.0, 20.9)]); hands = ((-.45, .35), (.15, .55)); lk = (-.85, .1); br = .3
    elif t < 23.75: ey = 'happy' if t < 22.5 else 'shock'; mt = 'smirk' if t < 22.5 else 'o'; lk = (-.85, .2); hands = ((-.15, .72), (.15, .72))
    else: ey = 'angry'; mt = 'shout'; lk = (-.85, 0); hands = ((-.5, -.55), (.5, -.55)); br = -1
    return dict(x=x, y=y, side=side, st=st, step=step, lean=lean, hands=hands, ey=ey, mt=mt, lk=lk, br=br, tilt=tilt)
def son(c, t):
    d = kid_state(t)
    put(c, SON, d['x'], d['y'], KS, shadow=t < AV, side=d['side'], lean=d['lean'], tilt=d['tilt'] + .02 * math.sin(t * 2.6), step=d['step'], stride=d['st'], hands=d['hands'], hd=dict(eyes=blink(t, d['ey'], 44), mth=d['mt'], look=d['lk'], brow=d['br']))
    if 15.95 < t < 16.85:
        hx, hy = hand_w(SON, d['x'], d['y'], KS, d['hands'], d['side'], 1, d['lean'], 0, d['step'], d['st']); coin(c, hx, hy - 14, 1.15, 0)
def kid_hand(t, e):
    d = kid_state(t); return hand_w(SON, d['x'], d['y'], KS, d['hands'], d['side'], e, d['lean'], 0, d['step'], d['st'])
def bear_out(c, t):
    b = bear_pos(t)
    if b and b[3] == 'out': plush(c, b[0], b[1], 48, 'big', b[2], 77); return
    if t < 18.9: return
    if t < 20.85: hx, hy = kid_hand(t, -1); plush(c, hx, hy - 30 if t < 19.7 else hy, 48, 'big', .1 * math.sin(t * 4), 77); return
    hx, hy = kid_hand(20.85, -1); d = dad_state(t); u = ease((t - 20.85) / .3)
    plush(c, lerp(hx, d['x'] + 6, u), lerp(hy, 1052, u), 48, 'big', -.15 * u, 77)
def mom(c, t):
    x = 1080; ey = 'open'; mt = 'flat'; lk = (.8, -.4); br = 0; hands = ((.32, .42), (-.32, .44))
    if 4.1 < t < 5.2: ey = 'squint'; mt = speak(t, 'flat', [(4.1, 5.1)]); lk = (.9, 0); br = .6
    elif 5.2 < t < 6.1: ey = 'squint'; lk = (.9, 0); br = .9; mt = 'frown'
    elif 6.1 < t < 10.4: lk = (-.8, 0); mt = 'flat'
    elif 12.9 < t < 14.8: ey = 'closed' if t < 13.9 else 'squint'; mt = 'flat'; br = .8
    elif AV < t < 19.6: ey = 'shock'; mt = 'o'; lk = (.6, -.4); hands = ((-.35, -.5), (.35, -.5))
    elif 19.6 < t < 23.75: ey = 'happy' if 21.0 < t < 22.4 else 'squint' if t > 22.4 else 'open'; lk = (.8, 0); mt = 'smirk' if t < 22.4 else 'flat'; br = .7 if t > 22.4 else 0
    elif t >= 23.75: ey = 'angry'; mt = 'shout'; lk = (.85, 0); br = -1; hands = ((-.15, .72), (.55, -.3))
    put(c, MOM, x, GY, MS, hands=hands, tilt=.02 * math.sin(t * 2), hd=dict(eyes=blink(t, ey, 7), mth=mt, look=lk, brow=br))
def clerk(c, t):
    ey = 'squint'; mt = 'flat'; lk = (-.4, .2); tilt = .1 + .03 * math.sin(t * 1.7)
    if 13.85 < t < 14.8: ey = 'open'; mt = speak(t, 'flat', [(13.95, 14.5)]); lk = (-.95, 0); tilt = 0
    elif AV < t < 20: ey = 'shock'; mt = 'o'; lk = (-.9, -.2); tilt = 0
    body(c, CLERK, CLX, GY - 60, CS, w=9.5, tilt=tilt, hands=((-.2, .5), (.2, .5)), hd=dict(eyes=blink(t, ey, 21), mth=mt, look=lk, brow=-.4))
def heap(c, t, front):
    """the plush heap on the floor; front=False: the mass behind the plushes"""
    if t < AV: return
    if not front:
        P = [(x, GY + 30 - mound(x, t) * .8) for x in range(960, 1660, 20)]; P = P + [(1660, GY + 20), (960, GY + 20)]; shape(c, P, 'navy', 0, 940); return
    for te, src, i, kd, r, a in AVL:
        if t < te: continue
        fx, fy = FIN[i]; u = clamp((t - te) / .45); hgt = 260 if i == MOMP else 140
        x = lerp(1590, fx, u); y = lerp(1160, fy, u) - hgt * math.sin(math.pi * u); plush(c, x, y, r, kd, a + (1 - u) * 6, i)

# ------------------------------------------------------------ camera + frame
CAMX = [(0, 1500), (1.5, 1520), (3.0, 1600), (4.1, 1470), (5.6, 1420), (7.5, 600), (8.5, 620), (10.5, 1450), (11.3, 1620), (12.6, 1640), (13.4, 1760), (14.7, 1740), (15.9, 1460), (17.0, 1500), (18.2, 1430), (19.6, 1390), (20.6, 1330), (22.4, 1320), (24.6, 1340)]
CAMZ = [(0, 1.06), (1.5, 1.12), (2.4, 1.2), (3.4, 1.2), (4.2, 1.12), (5.6, 1.1), (7.5, 1.06), (8.5, 1.1), (10.4, 1.04), (11.2, 1.18), (12.5, 1.18), (13.4, 1.0), (14.7, 1.0), (15.8, 1.14), (16.9, 1.14), (17.7, .98), (19.5, 1.0), (20.4, 1.14), (22.2, 1.16), (23.2, 1.06), (24.6, 1.04)]
SUBS = [(0, 1.3, '"ONE MORE TRY."', 100), (1.6, 2.55, '"GOT IT!!"', 136), (3.05, 3.9, '"NOOOO!!"', 150), (4.1, 5.15, '"It\'s a TWO-DOLLAR bear."', 90), (5.25, 6.05, '"I\'m SO close."', 100),
        (7.6, 8.45, 'CLINK CLINK CLINK!', 116), (9.85, 10.5, '"I\'M BACK!!"', 124), (11.0, 11.8, '"Come on..."', 90), (12.15, 12.85, '"ALMOST!!"', 136), (12.9, 13.85, '"FALL... DOWN!!"', 140),
        (13.95, 14.6, '"Sir."', 72), (14.9, 15.75, '"...I\'m out."', 70), (16.05, 16.85, '"My turn."', 86), (17.3, 17.8, 'BONK.', 100), (17.9, 19.0, 'JACKPOT!!', 156),
        (20.0, 20.9, '"For you, Dad."', 86), (21.1, 21.95, '"...my HERO."', 92), (22.55, 23.65, '"ONE MORE TRY."', 106), (23.8, 24.6, '"NO!!!"', 150)]
def render(f):
    t = f / FPS; ink.BOIL[0] = f // 12; s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
    cx, z = spline(t, CAMX), spline(t, CAMZ); cy = 1010 - 40 * (z - 1.1); hw = 540 / z + 60; vis = lambda a, b: b > cx - hw and a < cx + hw
    q = .9 * math.exp(-max(0, t - AV) * 3) * (t > AV) + .35 * (12.9 < t < 13.85) + .5 * math.exp(-max(0, t - 17.32) * 9) * (t > 17.32); sx, sy = 9 * q * math.sin(t * 47), 8 * q * math.sin(t * 39 + 1)
    c.save(); c.translate(540 + sx, 960 + sy); c.scale(z, z); c.translate(-cx, -cy)
    walls(c, t, vis); floor_(c, cx, hw)
    if vis(900, 1100): cat(c, t)
    if vis(MX0 - 40, MX1 + 40): machine(c, t)
    if vis(1980, 2400): clerk(c, t); counter(c, t)
    floor_coins(c, t)
    if vis(900, 1250): mom(c, t)
    dad(c, t)
    if vis(PED[0] - 20, PED[0] + 120): pedestal(c, t, 1 if (t < 1.52 or 10.3 < t < 12.1) else 0)
    heap(c, t, False); heap(c, t, True)
    son(c, t)
    if t <= 20.6: bear_out(c, t)
    if t > 20.6:                                                        # Dad's head + hands stay above the heap
        d = dad_state(t); c.save(); hy = GY - mound(d['x'], t) * .92 + 20; c.rectangle(d['x'] - 300, -800, 600, hy + 800); c.clip(); dad(c, t); c.restore(); bear_out(c, t)
    c.restore()
    for x, k in ((-500, 0), (500, 1), (1250, 0), (2000, 1), (2600, 0)):  # foreground silhouettes slide faster than the room
        px = 540 + (x - cx * 1.45) * z + 300
        if -300 < px < 1400:
            if k == 0: brush(c, (px, 1930), (px, 1660), 34, 950 + int(x), 0, 'ink', .9); flat(c, [(px - 90, 1640), (px + 90, 1640), (px + 70, 1690), (px - 70, 1690)], 'ink')
            else: c.arc(px, 1800, 120, 0, 7); c.set_source_rgb(*C['ink']); c.fill(); flat(c, [(px - 150, 1930), (px - 120, 1760), (px + 120, 1760), (px + 150, 1930)], 'ink')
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
