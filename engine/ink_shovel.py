"""INK one-shot: "GROWN-UPS ONLY" (ink_shovel). ONE continuous take across a snowy front yard on a bright winter morning:
the house with a snow-loaded roof + front door (left) -> a long buried driveway with a snowed-in car at the back -> a big snowbank
-> the open garage with the BIG orange shovel on the wall (right).
Carriers: Mom walking to the garage, the kid bursting out of the snowbank, the kid shovelling the whole driveway with
snow flying over his shoulder, the giant last scoop flying onto the roof and the roof slab sliding off onto Dad.
What falls stays (snow-angel print, ridge of thrown snow, Mom's shovel stuck in the snow, the hole in the bank, Dad's mound)."""
import sys, subprocess
from ink import *
import ink
from ink_whisper import key, pick, spline, words
from ink_cocoa import put, blob
from ink_airport import lin, flipx, cat_head
from ink_rink import speak, blink, hand_w, mug
NAME = 'ink_shovel'; FPS = 24; T = 24.6; N = int(T * FPS)
GY = 1275; BK = 1150                                    # feet line / back edge of the yard
KS, MS, DS = .64, .66, .68
DOOR = 235; MOMX0 = 800; BANK = 1560; GAR = 1960; HOOK = 2150; MOMG = 2060; MOMEND = 590; KEND = 745
LANE = GY + 60                                          # the kid's shovelling lane (closer to camera)
HIT = 18.25; DROP = 18.95                               # big scoop hits the roof / slab lands on Dad
POP = 21.4                                              # Dad's head pops out

# ------------------------------------------------------------ props
def shovel(c, a, b, big=False, load=0, sd=0):
    """handle from grip a to blade root b, blade continues along a->b"""
    dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy) or 1; ux, uy = dx / L, dy / L; nx, ny = -uy, ux
    bw, bl = (44, 82) if big else (30, 56)
    brush(c, a, b, 17 if big else 14, 1200 + sd, 0, 'ink', .9); brush(c, a, b, 8 if big else 6, 1201 + sd, 0, 'yellow' if big else 'paper', .9)
    shape(c, [(a[0] + nx * 20, a[1] + ny * 20), (a[0] - nx * 20, a[1] - ny * 20), (a[0] - nx * 16 - ux * 16, a[1] - ny * 16 - uy * 16), (a[0] + nx * 16 - ux * 16, a[1] + ny * 16 - uy * 16)], 'ink', 6, 1202 + sd)
    P = [(b[0] + nx * bw * .6, b[1] + ny * bw * .6), (b[0] - nx * bw * .6, b[1] - ny * bw * .6), (b[0] - nx * bw + ux * bl, b[1] - ny * bw + uy * bl), (b[0] + nx * bw + ux * bl, b[1] + ny * bw + uy * bl)]
    shape(c, P, 'orange' if big else 'teal', 8, 1203 + sd)
    if load: shape(c, blob(b[0] + ux * bl * .6, b[1] + uy * bl * .6, 30 * load, 1204 + sd, 8, 1.3, .8), 'paper', 6, 1205 + sd)

# ------------------------------------------------------------ set
def sky(c, t, cx):
    flat(c, [(-1500, -900), (3600, -900), (3600, BK), (-1500, BK)], 'teal')
    c.save(); c.translate((cx - 1100) * .5, 0)                        # far layer slides slower
    c.arc(1500, 330, 90, 0, 7); c.set_source_rgba(*C['yellow'], .35); c.fill(); c.arc(1500, 330, 62, 0, 7); c.set_source_rgb(*C['yellow']); c.fill()
    for k in range(9):
        r = random.Random(k + 40); x = -1200 + k * 520 + r.uniform(-60, 60); y = r.uniform(180, 520); s = r.uniform(.8, 1.3)
        flat(c, [(x + 120 * s * math.cos(a), y + 34 * s * math.sin(a)) for a in [q * math.pi / 6 for q in range(12)]], 'paper', .55)
    for k in range(16):
        r = random.Random(k * 7 + 1); x = -1300 + k * 300 + r.uniform(-40, 40); w_ = r.uniform(170, 240); h = r.uniform(140, 230); top = BK - 60 - h
        flat(c, [(x, BK), (x, top + 60), (x + w_ / 2, top), (x + w_, top + 60), (x + w_, BK)], 'navy', .55)
        flat(c, [(x - 10, top + 66), (x + w_ / 2, top - 6), (x + w_ + 10, top + 66), (x + w_ / 2, top + 30)], 'paper', .8)
        if r.random() < .7: flat(c, [(x + w_ * .3, top + 110), (x + w_ * .5, top + 110), (x + w_ * .5, top + 150), (x + w_ * .3, top + 150)], 'yellow', .6)
    c.restore()
    for k in range(30):                                                 # near pines behind the fence
        r = random.Random(k * 13 + 5); x = -900 + k * 140 + r.uniform(-40, 40); h = r.uniform(220, 360)
        flat(c, [(x - 70, BK), (x - 30, BK - h * .55), (x - 48, BK - h * .55), (x, BK - h), (x + 48, BK - h * .55), (x + 30, BK - h * .55), (x + 70, BK)], 'ink', .55)
        flat(c, [(x, BK - h), (x + 30, BK - h * .72), (x, BK - h * .78), (x - 30, BK - h * .72)], 'paper', .7)
def fence(c):
    for x in range(-500, 3400, 70): shape(c, [(x, BK + 4), (x, BK - 120), (x + 22, BK - 140), (x + 44, BK - 120), (x + 44, BK + 4)], 'paper', 6, 1300 + x // 70)
    for y in (BK - 95, BK - 40): brush(c, (-500, y), (3400, y), 8, 1299 + y, 0, 'ink', .7)
ROOF = [(-480, 770), (610, 770), (510, 470), (-380, 470)]
def slab_off(t):
    """(dy, angle) of the roof slab above the door"""
    if t < HIT: return 0, 0
    if t < 18.6: u = ease((t - HIT) / .35); return 150 * u, .06 * u
    if t < DROP: u = ((t - 18.6) / (DROP - 18.6)) ** 2; return 150 + (GY - 420 - 640) * u, .06 + .1 * u
    return None
def house(c, t):
    box(c, -430, 770, 990, GY - 770, 'brick', 13, 1310)
    for y in range(820, GY, 64): brush(c, (-420, y), (550, y), 5, 1311 + y, 0, 'ink', .35)
    shape(c, ROOF, 'navy', 13, 1312, [(160, 440), (700, 440), (700, 800), (300, 800)])
    flat(c, [(-410, 480), (-375, 455), (505, 455), (540, 480), (565, 600), (470, 640), (330, 612), (130, 640), (-60, 610), (-240, 642), (-440, 600)], 'paper')     # snow cap
    s = slab_off(t)
    if s and s[0] == 0: flat(c, [(130, 520), (340, 520), (350, 640), (130, 640)], 'paper')
    if t >= HIT: flat(c, [(130, 560), (340, 560), (330, 612), (130, 640)], 'navy')                   # the bare patch where the slab was
    for x0 in (-300, 330):                                                                           # icicles
        for k in range(5): flat(c, [(x0 + 34 * k, 770), (x0 + 34 * k + 16, 770), (x0 + 34 * k + 8, 800 + 18 * (k % 3))], 'paper')
    box(c, -330, 880, 240, 230, 'paper', 11, 1315); box(c, -312, 898, 204, 194, 'yellow', 7, 1316)          # window, lit inside
    brush(c, (-210, 898), (-210, 1092), 9, 1317, 0, 'ink', .8)
    box(c, 335, 900, 170, 160, 'paper', 11, 1318); box(c, 350, 915, 140, 130, 'yellow', 7, 1319); brush(c, (420, 915), (420, 1045), 8, 1320, 0, 'ink', .8)
    op = clamp((t - 18.35) / .15)
    box(c, DOOR - 70, GY - 310, 140, 310, 'ink', 10, 1321)
    if op < 1:
        w_ = 140 * (1 - .75 * op); shape(c, [(DOOR - 70, GY - 310), (DOOR - 70 + w_, GY - 310 - 14 * op), (DOOR - 70 + w_, GY + 8 * op), (DOOR - 70, GY)], 'teal', 10, 1322)
        if op < .3:
            for k in range(10): a = k * math.pi / 5; c.arc(DOOR + 36 * math.cos(a), GY - 210 + 36 * math.sin(a), 14, 0, 7); c.set_source_rgb(*C['ink']); c.fill(); c.arc(DOOR + 36 * math.cos(a), GY - 210 + 36 * math.sin(a), 10, 0, 7); c.set_source_rgb(*C['teal' if k % 2 else 'yellow']); c.fill()
            c.arc(DOOR + 36, GY - 175, 9, 0, 7); c.set_source_rgb(*C['orange']); c.fill()
    else:
        flat(c, [(DOOR - 60, GY - 300), (DOOR + 60, GY - 300), (DOOR + 60, GY), (DOOR - 60, GY)], 'yellow', .35)
        shape(c, [(DOOR - 70, GY - 310), (DOOR - 35, GY - 324), (DOOR - 35, GY + 8), (DOOR - 70, GY)], 'teal', 9, 1322)
    shape(c, [(DOOR - 110, GY - 4), (DOOR + 110, GY - 4), (DOOR + 126, GY + 22), (DOOR - 126, GY + 22)], 'paper', 8, 1323)    # step
def cat(c, t):
    c.save(); c.translate(-205, 1088); shape(c, blob(0, -20, 52, 5, 9, 1.15, .45), 'orange', 7, 1330); brush(c, (44, -10), (70, 8), 9, 1331, .2, 'orange')
    ey = 'shock' if DROP < t < 19.9 else 'open' if t > 19.9 else 'closed'
    c.translate(-44, -30 - (14 if ey == 'shock' else 0)); cat_head(c, t, .8, ey, (.8, .2)); c.restore()
def garage(c, t):
    box(c, GAR, 760, 520, GY - 760, 'paper', 13, 1340); shape(c, [(GAR - 40, 770), (GAR + 260, 620), (GAR + 560, 770)], 'brick', 12, 1341); flat(c, [(GAR - 30, 760), (GAR + 260, 628), (GAR + 550, 760), (GAR + 260, 690)], 'paper')
    box(c, GAR + 40, 840, 440, GY - 840, 'ink', 10, 1342)
    box(c, GAR + 70, 880, 380, 260, 'brick', 7, 1343)                                        # pegboard
    for j in range(5):
        for i in range(10): c.arc(GAR + 95 + 38 * i, 905 + 52 * j, 4, 0, 7); c.set_source_rgba(*C['ink'], .6); c.fill()
    line(c, [(GAR + 330, 900), (GAR + 330, 1110)], 9, 1344, 'paper'); shape(c, [(GAR + 300, 1110), (GAR + 360, 1110), (GAR + 380, 1170), (GAR + 280, 1170)], 'teal', 6, 1345)   # rake-ish
    for x in (GAR + 400, GAR + 430): brush(c, (x, 1060), (x, 1240), 8, 1346 + x, 0, 'paper', .7)
    brush(c, (HOOK - 30, 905), (HOOK + 30, 905), 7, 1347, 0, 'paper')
    if t < 11.05: shovel(c, (HOOK, 1150), (HOOK, 970), True, 0, 9)                     # the BIG shovel hangs blade-up
    words(c, 'GARAGE', GAR + 260, 815, 50, 'brick')
def car_top(x): u = (x - 1265) / 190; return GY - 120 - (0 if abs(u) >= 1 else 200 * math.cos(u * math.pi / 2) ** .6)
def car(c):
    P = [(x, car_top(x) - 30) for x in range(1060, 1475, 15)]; shape(c, P + [(1470, GY - 100), (1060, GY - 100)], 'paper', 10, 1350, [(1270, 900), (1600, 900), (1600, 1300), (1300, 1300)], .14)
    flat(c, [(1135, GY - 230), (1250, GY - 300), (1330, GY - 296), (1290, GY - 250), (1180, GY - 222)], 'teal', .8)             # a bit of window shows
    flat(c, [(1400, GY - 160), (1440, GY - 155), (1436, GY - 130), (1398, GY - 134)], 'yellow')
    brush(c, (1100, GY - 120), (1150, GY - 110), 9, 1351, 0, 'teal')
def ground(c, cx, hw):
    flat(c, [(-900, BK), (3600, BK), (3600, 2900), (-900, 2900)], 'paper')
    brush(c, (-900, BK + 2), (3600, BK + 2), 7, 1360, 0, 'navy', .5)
    for k in range(40):
        r = random.Random(k * 3 + 1); x = r.uniform(-700, 3300); y = r.uniform(BK + 40, 1850)
        if abs(x - cx) > hw + 300: continue
        brush(c, (x, y), (x + r.uniform(60, 180), y + r.uniform(-8, 8)), r.uniform(3, 6), 1361 + k, .05, 'teal', .3)
    for x in (-200, 700, 1500, 2200): flat(c, [(x, BK + 20), (x + 140, BK + 20), (x - 220, 1900), (x - 520, 1900)], 'yellow', .12)
DW0, DW1 = 560, 1960
def clear_from(t):
    return DW1 + 1 if t < 15.3 else max(KEND - 130, kx(t) - 120)
def driveway(c, t):
    y0, y1 = GY - 95, GY + 230
    flat(c, [(DW0, y0), (DW1, y0), (DW1 + 60, y1), (DW0 - 60, y1)], 'teal', .14)
    for e in (-1, 1): brush(c, (1100 + e * 90, y0 + 10), (1060 + e * 120, y1 - 10), 10, 1370 + e, 0, 'teal', .35)      # old tyre tracks
    for a, b in ((760, 905), (clear_from(t), DW1)):
        if b <= a: continue
        P = [(a, y0 + 8), (b, y0 + 8), (b + 50, y1 - 8), (a - 50, y1 - 8)]; shape(c, P, 'navy', 7, 1372 + int(a) // 300)
        for k in range(int((b - a) // 90)): brush(c, (a + 40 + 90 * k, y0 + 60), (a + 20 + 90 * k, y1 - 40), 4, 1380 + k, 0, 'teal', .3)
    shape(c, blob(690, GY - 70, 85, 1390, 10, 1.2, .55), 'paper', 9, 1391)                   # Mom's pile so far
ANGEL = 960
def angel(c, t):
    """the snow-angel print stays after he gets up"""
    if t < .0: return
    c.save(); c.translate(ANGEL, GY - 36); c.rotate(math.pi / 2)
    for e in (-1, 1): flat(c, [(e * 20, 0), (e * 120, -260), (e * 150, -170), (e * 60, 20)], 'teal', .22); flat(c, [(e * 10, 0), (e * 70, 60), (e * 30, 70)], 'teal', .22)
    c.arc(0, -300, 70, 0, 7); c.set_source_rgba(*C['teal'], .22); c.fill(); c.restore()
def bank(c, t):
    blown = t > 14.2; P = []
    for k in range(21):
        u = k / 20; x = lerp(BANK - 160, BANK + 160, u); h = 240 * math.sin(math.pi * u) ** .7 + 14 * math.sin(k * 2.3)
        if blown: h *= 1 - .55 * math.exp(-((x - BANK - 10) / 80) ** 2)
        P.append((x, GY + 24 - h))
    shape(c, P + [(BANK + 160, GY + 30), (BANK - 160, GY + 30)], 'paper', 10, 1400, [(BANK + 20, GY - 300), (BANK + 250, GY - 300), (BANK + 250, GY + 40), (BANK + 40, GY + 40)], .12)
    if blown:
        for k in range(6): r = random.Random(k + 60); shape(c, blob(BANK + r.uniform(60, 330), GY + r.uniform(-10, 60), r.uniform(18, 32), 1401 + k, 8, 1.3, .7), 'paper', 5, 1402 + k)
def burst(c, t):
    u = (t - 14.2) / .6
    if 0 < u < 1:
        for k in range(16):
            r = random.Random(k + 70); a = r.uniform(-3.0, -.2); d = 40 + 260 * ease(u) * r.uniform(.6, 1.2)
            c.arc(BANK + d * math.cos(a), GY - 200 + d * math.sin(a) + 260 * u * u, r.uniform(14, 34) * (1 - .4 * u), 0, 7); c.set_source_rgba(*C['paper'], 1 - u); c.fill()

# ------------------------------------------------------------ the kid
KXK = [(0, 1110), (6.0, 1110), (6.55, 1350), (13.0, 1350), (13.01, BANK), (14.2, BANK), (14.9, 1975), (15.3, 1960), (17.55, KEND)]
def kx(t): return lin(t, KXK)
def scoop(t):
    """0 = blade down in front, 1 = flung over the shoulder"""
    if t < 15.35: return 0
    if t > 17.45: return 0 if t < 17.55 else None
    ph = ((t - 15.35) / .28) % 1; return ease(ph / .45) if ph < .45 else 1 if ph < .7 else 1 - ease((ph - .7) / .3)
def kid_shovel_pose(t, x, y):
    """local (facing right) hands, grip, blade root for the shovelling run"""
    s = scoop(t); th = lerp(1.05, -2.05, s); hands = ((lerp(.5, .05, s), lerp(.45, -.35, s)), (lerp(.6, .2, s), lerp(.3, -.5, s)))
    g = hand_w(SON, x, y - 8, KS, hands, True, 1, .2 - .3 * s); b = (g[0] + 190 * math.cos(th), g[1] + 190 * math.sin(th)); return hands, g, b, s
FLINGS = [15.35 + .28 * k + .28 * .45 for k in range(8)]
def fling_from(te):
    x = kx(te); _, g, b, _ = kid_shovel_pose(te, x, LANE); return 2 * x - b[0], b[1]
def land_at(te):
    x0, _ = fling_from(te); x1 = x0 + 230; y1 = car_top(x1) - 10 if 1100 < x1 < 1430 else BK + 10; return x1, y1
def chunks(c, t):
    for k, te in enumerate(FLINGS):
        if t < te: continue
        x0, y0 = fling_from(te); x1, y1 = land_at(te); u = (t - te) / .45
        if u < 1: shape(c, blob(lerp(x0, x1, u), lerp(y0, y1, u) - 220 * math.sin(math.pi * u), 40, 1410 + k, 8, 1.2, .9), 'paper', 6, 1420 + k)
        else: shape(c, blob(x1, y1 - 18, 58, 1430 + k, 9, 1.3, .6), 'paper', 7, 1440 + k)
BIG0 = 17.8
def big_chunk(c, t):
    u = (t - BIG0) / (HIT - BIG0)
    if 0 < u < 1:
        x = lerp(KEND - 40, DOOR, u); y = lerp(GY - 360, 600, u) - 300 * math.sin(math.pi * u); shape(c, blob(x, y, 70, 1450, 10, 1.2, .95), 'paper', 8, 1451)
    if HIT <= t < HIT + .5:
        v = (t - HIT) / .5
        for k in range(12): r = random.Random(k + 80); a = r.uniform(-3.1, 0); d = 30 + 190 * ease(v); c.arc(DOOR + d * math.cos(a), 600 + d * math.sin(a) + 100 * v * v, r.uniform(10, 26) * (1 - v), 0, 7); c.set_source_rgba(*C['paper'], 1 - v); c.fill()
def slab(c, t):
    s = slab_off(t)
    if not s or s[0] == 0: return
    dy, a = s; c.save(); c.translate(DOOR, 580 + dy); c.rotate(a); shape(c, [(-105, -60), (105, -60), (115, 60), (-105, 60)], 'paper', 9, 1460); c.restore()
def son(c, t):
    x = kx(t); y = GY; rot = 0; px = py = 0; side = False; flip = False; lean = 0; st = 0; step = 0; legs = 0; tilt = .02 * math.sin(t * 2.6); cr = 0
    hands = ((-.15, .8), (.15, .8)); ey, mt, lk, br = 'open', 'flat', (0, 0), 0; sh = None; clip = None
    if t < 3.6:                                                          # snow angel, lying on his back
        rot = math.pi / 2; px, py = ANGEL, GY - 36; w = math.sin(t * 5.5) * (t < 2.8)
        hands = ((-.95, lerp(.4, -.7, .5 + .5 * w)), (.95, lerp(.4, -.7, .5 + .5 * w))); legs = 18 + 22 * (.5 + .5 * w)
        ey = 'closed' if t < 1.4 else 'happy' if t < 2.8 else 'shock'; mt = speak(t, 'smirk', [(1.5, 2.6)]) if t < 2.8 else 'o'; lk = (0, -.5)
    elif t < 3.85:
        u = ease((t - 3.6) / .25); rot = math.pi / 2 * (1 - u); px, py = lerp(ANGEL, 1110, u), lerp(GY - 36, GY, u); hands = ((-.4, .6), (.4, .6)); ey, mt = 'squint', 'frown'
    elif t < 6.0:                                                        # noodle arms
        lean = .12; hands = ((-.08, 1.12 + .05 * math.sin(t * 7)), (.08, 1.12 + .05 * math.sin(t * 7 + 1))); tilt = .12 * math.sin(t * 1.5); cr = .08
        ey = 'squint' if t < 5.2 else 'open'; mt = speak(t, 'frown', [(3.75, 4.9)], 5) if t < 5.2 else 'smirk'; lk = (-.8, .2) if t < 5.2 else (.9, 0); br = .6 if t < 5.2 else -.3
    elif t < 6.55:                                                       # runs to the bank
        side = True; lean = .25; st = 26; step = t * 22; hands = ((.5, -.2), (-.3, .4)); ey, mt = 'happy', 'smirk'
    elif t < 13.0:                                                       # head first into the bank, legs kick
        u = ease((t - 6.55) / .25); rot = math.pi / 2 * u; px, py = lerp(1350, 1370, u), lerp(GY, GY - 60, u); side = True
        legs = 10 + (16 * math.sin(t * 16) if t < 8.4 else 6 * math.sin(t * 6) * (11.2 < t < 12.3)); hands = ((.6, -.6), (.6, -.6))
        if t > 12.85: px = lerp(1370, 1460, ease((t - 12.85) / .15))
    elif t < 14.2:                                                       # head pops out of the top
        u = back((t - 13.15) / .3); y = GY + 200 - 260 * u; clip = GY - 170; ey = 'open' if t < 13.3 else 'shock'; mt = speak(t, 'o', [(13.3, 14.0)]); lk = (.85, -.1); br = -.4
        hands = ((-.15, .8), (.15, .8))
    elif t < 14.9:                                                       # bursts out, runs to Mom
        u = (t - 14.2) / .7; y = GY - 60 - 180 * math.sin(math.pi * min(1, u * 1.6)) * (u < .62) + 60 * clamp(u * 3); side = True; lean = .2; st = 30; step = t * 24
        hands = ((.7, -.55), (.6, -.6)); ey, mt = 'happy', speak(t, 'shout', [(14.2, 14.9)], 9)
    elif t < 15.3:                                                       # grabs the BIG shovel
        y = lerp(GY, LANE, ease((t - 14.9) / .4)); hands = ((.35, -.15), (.5, -.55)); ey, mt, lk = 'happy', speak(t, 'shout', [(14.9, 15.25)], 9), (.8, -.3)
        g = hand_w(SON, x, y - 8, KS, hands, False, 1); sh = ((g[0] - 40, g[1] + 120), (g[0] + 30, g[1] - 100), 0)
    elif t < 17.55:                                                      # SCOOP SCOOP SCOOP
        y = LANE; side = True; flip = True; st = 16; step = t * 18; h, g, b, s = kid_shovel_pose(t, x, y); hands = h; lean = .2 - .3 * s
        ey, mt = 'happy', 'teeth' if s > .5 else 'smirk'; sh = (g, b, .9 * (1 - s) if s < .5 else 0)
    elif t < 18.3:                                                       # the giant last scoop
        y = LANE; side = True; flip = True; u = ease((t - 17.55) / .3); th = lerp(.9, -1.2, u); hands = ((lerp(.5, .35, u), lerp(.4, -.7, u)), (lerp(.6, .45, u), lerp(.3, -.8, u)))
        g = hand_w(SON, x, y - 8, KS, hands, True, 1, lean); b = (g[0] + 200 * math.cos(th), g[1] + 200 * math.sin(th)); sh = (g, b, 1.6 if t < BIG0 else 0); ey, mt = 'squint', 'teeth'; lean = -.1 * u
    else:
        y = LANE
        if t < 19.65: hands = ((-.35, .5), (.3, .4)); ey = 'shock' if t > DROP - .1 else 'open'; mt = 'o' if t > DROP else 'flat'; lk = (-.9, -.4) if t < DROP else (-.9, 0)
        elif t < 20.45: hands = ((-.55, -.45), (.25, -.55)); ey, mt, lk = 'happy', speak(t, 'shout', [(19.7, 20.35)], 9), (0, -.2); y = LANE - 40 * abs(math.sin((t - 19.65) * 6)) * (t < 20.2)
        elif t < 21.4: hands = ((-.15, .8), (.25, -.55)); ey, mt, lk = 'happy', 'smirk', (-.8, -.4)
        elif t < 22.35: hands = ((-.15, .8), (.25, -.55)); ey, mt, lk = 'open', 'flat', (-.9, 0)
        elif t < 23.25: hands = ((-.15, .8), (.45, -.3)); ey, mt, lk, br = 'squint', speak(t, 'smirk', [(22.4, 23.1)]), (-.9, .1), .7; tilt = .1
        else: hands = ((-.15, .8), (.45, -.3)); ey, mt, lk, br = 'squint', 'smirk', (-.9, .1), .5; tilt = .1
        if sh is None:
            g = hand_w(SON, x, y - 8, KS, hands, False, 1); sh = ((g[0] - 60, g[1] + 150), (g[0] + 50, g[1] - 120), 0)
    c.save()
    if clip: c.rectangle(x - 400, -2000, 800, clip + 2000); c.clip()
    if rot: c.translate(px, py); c.rotate(rot); c.translate(-x, -GY); y = GY
    flipx(c, x, flip)
    put(c, SON, x, y - 8, KS, shadow=not rot and not clip, hd=dict(eyes=blink(t, ey, 44), mth=mt, look=lk, brow=br), side=side, lean=lean, tilt=tilt, step=step, stride=st, hands=hands, legs=legs, cr=cr)
    if sh:
        a, b, ld = sh
        shovel(c, a, b, True, ld, 3)
    c.restore()
    if 15.3 <= t < 17.45 and scoop(t) > .55:                             # spray off the blade
        for k in range(6):
            r = random.Random(int(t * 7) + k); bx, by = fling_from(t); c.arc(bx + r.uniform(-40, 60), by + r.uniform(-50, 40), r.uniform(6, 12), 0, 7); c.set_source_rgba(*C['paper'], .9); c.fill()

# ------------------------------------------------------------ Mom
def mom(c, t):
    x = MOMX0; y = GY; side = False; flip = False; st = 0; step = 0; tilt = .02 * math.sin(t * 2); lean = 0; dy = 0
    hands = ((-.15, .8), (.15, .8)); ey, mt, lk, br = 'open', 'flat', (.85, 0), 0; sh = None; big = False; mg = None
    if t < 8.4:
        b_ = .08 * math.sin(t * 6); hands = ((.3, .45 + b_), (.55, .78 + b_)); lean = .05
        if t < 1.45: ey, mt, br = 'angry', speak(t, 'shout', [(.05, 1.35)], 9), -.8
        elif t < 2.75: ey, mt, br = 'squint', 'flat', .5
        elif t < 3.65: ey, mt, br = 'angry', speak(t, 'shout', [(2.8, 3.55)], 9), -1; hands = ((.3, .3), (.75, .45))
        elif t < 5.0: ey, mt, br = 'squint', 'frown', .7
        elif t < 6.0: ey, mt, br = 'shock', speak(t, 'shout', [(5.05, 5.85)], 9), -.6; hands = ((-.6, -.1), (.55, .6))
        else: ey, mt, br, lk = 'squint', 'flat', .6, (.9, -.1)
    elif t < 9.2:
        hands = ((.25, .6), (.5, .8)); dy = 10 * math.sin(clamp((t - 8.4) / .5) * math.pi); ey = 'closed' if t < 8.85 else 'squint'; mt = 'flat' if t < 8.85 else 'smirk'; lk = (.9, -.2); br = .5
    elif t < 11.0:
        x = lin(t, [(9.2, MOMX0), (11.0, MOMG)]); side = True; st = 22; step = t * 13; hands = ((.15, .55), (-.15, .6)); ey, mt = 'squint', 'smirk'
    elif t < 14.9:
        x = MOMG; u = ease((t - 11.0) / .4); hands = ((-.15, .8), (lerp(.2, .4, u), lerp(-.6, -.45, u))); big = True
        ey, mt, br = ('squint', speak(t, 'smirk', [(11.3, 13.1)]), .4) if t < 13.15 else ('squint', 'smirk', .6); lk = (-.4, -.6) if t < 11.3 else (-.85, 0)
        if 11.3 < t < 13.1: lk = (0, -.1)
    elif t < 15.5: x = MOMG; hands = ((-.4, .35), (.4, .35)); ey, mt, lk = 'squint', 'smirk', (-.85, .2)
    elif t < 19.6: x = lin(t, [(15.5, MOMG), (19.6, MOMEND)]); side = True; flip = True; st = 24; step = t * 14; hands = ((.15, .55), (-.15, .6)); ey = 'shock' if t > DROP else 'squint'; mt = 'o' if t > DROP else 'smirk'
    else:
        x = MOMEND
        if t < 20.45: ey, mt, lk = 'squint', 'flat', (.9, 0)
        elif t < 21.4: ey, mt = 'happy', speak(t, 'smirk', [(20.5, 21.25)]); lk = (.9, .2); hands = ((-.15, .8), (lerp(.15, .75, ease((t - 20.45) / .3)), lerp(.8, -.15, ease((t - 20.45) / .3)) + .05 * math.sin(t * 16)))
        elif t < 23.3: ey, mt, lk = 'squint', 'flat', (-.9, -.2)
        elif t < 23.75: u = ease((t - 23.3) / .3); hands = ((lerp(-.15, -.8, u), lerp(.8, -.3, u)), (.15, .8)); ey, mt, lk = 'squint', 'flat', (-.9, -.4)
        else: u = ease((t - 23.75) / .3); hands = ((lerp(-.8, -.05, u), lerp(-.3, -.42, u)), (.15, .8)); ey, mt, lk = 'closed' if t > 24.0 else 'squint', 'flat', (0, 0)
    c.save(); flipx(c, x, flip)
    put(c, MOM, x, y - 9 + dy, MS, side=side, step=step, stride=st, lean=lean, tilt=tilt, hands=hands, hd=dict(eyes=blink(t, ey, 7), mth=mt, look=lk, brow=br))
    if t < 9.15:
        a = hand_w(MOM, x, y - 9 + dy, MS, hands, False, -1, lean); b2 = hand_w(MOM, x, y - 9 + dy, MS, hands, False, 1, lean); d = math.hypot(b2[0] - a[0], b2[1] - a[1]) or 1
        b = (a[0] + (b2[0] - a[0]) / d * 175, a[1] + (b2[1] - a[1]) / d * 175); shovel(c, a, b, False, .5 if 1.5 < t < 2.8 else 0)
    if big:
        g = hand_w(MOM, x, y - 9, MS, hands, False, 1)
        if t < 11.4: u = ease((t - 11.05) / .35); g0 = (lerp(HOOK, g[0], u), lerp(1150, g[1] + 120, u)); shovel(c, g0, (g0[0], g0[1] - 180), True, 0, 9) if t > 11.05 else None
        else: shovel(c, (g[0], g[1] + 120), (g[0] + 10, g[1] - 70), True, 0, 9)
    if t > 23.6:
        if t < 23.75: d0 = hand_w(DAD, DOOR, GY - 9, DS, ((-.15, .8), (.38, -1.15)), False, 1); m0 = hand_w(MOM, x, y - 9, MS, hands, False, -1); v = ease((t - 23.6) / .15); g = lerp(d0[0], m0[0], v), lerp(d0[1], m0[1], v)
        else: g = hand_w(MOM, x, y - 9, MS, hands, False, -1)
        mug(c, g[0], g[1] - 16, True, t)
    c.restore()
def mom_shovel_left(c, t):
    if t >= 9.15: shovel(c, (905, GY - 215), (930, GY - 40), False, 0, 5); shape(c, blob(935, GY - 10, 50, 1470, 8, 1.4, .5), 'paper', 7, 1471)

# ------------------------------------------------------------ Dad
def mound_h(x, t):
    if t < DROP: return 0
    g = ease((t - DROP) / .08) * lerp(500, 250, ease((t - POP) / .25)); u = (x - DOOR) / 210
    return 0 if abs(u) >= 1 else g * math.cos(u * math.pi / 2) ** .55
def dad(c, t):
    if t < 18.45: return
    u = ease((t - 18.45) / .4); s = lerp(.6, DS, u); y = lerp(GY - 30, GY, u)
    if t < DROP: hands = ((-.15, .8), (.35, .2)); ey = 'happy' if t < 18.8 else 'shock'; mt = 'smirk' if t < 18.8 else 'o'; lk = (0, -.8) if t > 18.8 else (.5, 0); br = -.5 * (t > 18.8)
    else:
        hands = ((-.15, .8), (.38, -1.15 - .06 * math.sin(t * 9) * (t > 23.3))); lk = (.9, .1); br = 0
        if t < POP: ey, mt = 'closed', 'flat'
        elif t < 22.35: ey, mt, br = 'happy', speak(t, 'o', [(21.5, 22.25)]), -.3
        elif t < 23.25: ey, mt, br = 'shock', 'frown', -.6
        else: ey, mt, br = 'angry', speak(t, 'shout', [(23.3, 24.4)], 9), -.9
    put(c, DAD, DOOR, y - 9, s, shadow=t < DROP, hands=hands, tilt=.02 * math.sin(t * 2), hd=dict(eyes=blink(t, ey, 3), mth=mt, look=lk, brow=br))
    if t < 23.6:
        g = hand_w(DAD, DOOR, y - 9, s, hands, False, 1); mug(c, g[0], g[1] - 16, True, t)
def dad_mound(c, t):
    if t < DROP: return
    P = [(x, GY + 20 - mound_h(x, t)) for x in range(DOOR - 215, DOOR + 216, 12)]; shape(c, P + [(DOOR + 215, GY + 28), (DOOR - 215, GY + 28)], 'paper', 9, 1480, [(DOOR + 40, GY - 600), (DOOR + 300, GY - 600), (DOOR + 300, GY + 40), (DOOR + 60, GY + 40)], .12)
    if t > POP:
        top = GY - 9 - DS * (DAD['leg'] + DAD['tor'] + DAD['R'] * 1.75); shape(c, blob(DOOR + 4, top, 52, 1481, 9, 1.3, .5), 'paper', 6, 1482)
        v = (t - POP) / .5
        if v < 1:
            for k in range(10): r = random.Random(k + 95); a = r.uniform(-3, -.1); d = 30 + 200 * ease(v); c.arc(DOOR + d * math.cos(a), GY - 330 + d * math.sin(a) + 220 * v * v, r.uniform(10, 24) * (1 - v), 0, 7); c.set_source_rgba(*C['paper'], 1 - v); c.fill()
    if t < DROP + .45:
        v = (t - DROP) / .45
        for k in range(14): r = random.Random(k + 120); a = r.uniform(-3.1, 0); d = 60 + 280 * ease(v); c.arc(DOOR + d * math.cos(a), GY - 250 + d * math.sin(a) + 160 * v * v, r.uniform(16, 40) * (1 - v), 0, 7); c.set_source_rgba(*C['paper'], .9 * (1 - v)); c.fill()

# ------------------------------------------------------------ camera + frame
CAMX = [(0, 1030), (3.6, 1060), (6.0, 1150), (6.9, 1180), (8.4, 1200), (9.2, 1260), (11.0, 1870), (12.2, 1890), (13.1, 1850), (14.2, 1830), (15.0, 1880), (15.4, 1820), (17.6, 840),
        (18.3, 600), (19.4, 540), (21.0, 490), (24.6, 480)]
CAMZ = [(0, 1.14), (3.6, 1.12), (6.0, 1.04), (6.9, .98), (8.4, .99), (9.2, 1.02), (11.0, 1.04), (13.1, 1.0), (14.2, .98), (15.0, 1.02), (17.6, 1.0), (18.3, .92), (19.4, .96), (21.0, 1.1), (24.6, 1.14)]
SUBS = [(0, 1.4, '"HELP ME SHOVEL!"', 124), (1.5, 2.7, '"...I\'m a SNOW ANGEL."', 84), (2.8, 3.6, '"NOW!!"', 150), (3.7, 4.95, '"My arms... are TIRED."', 86), (5.05, 5.95, '"You haven\'t MOVED!"', 112),
        (6.6, 7.05, 'FWUMP!', 128), (7.15, 8.3, '"...I\'m not HERE."', 70), (8.45, 9.1, '*sigh*', 70), (11.3, 12.2, '"Too bad the BIG shovel..."', 92), (12.25, 13.15, '"...is GROWN-UPS ONLY."', 108),
        (13.3, 14.1, '"...GROWN-UPS ONLY?"', 84), (14.2, 15.25, '"I\'M A GROWN-UP!!"', 145), (15.4, 17.4, 'SCOOP! SCOOP! SCOOP!', 116), (17.6, 18.2, 'HUP!!', 132), (18.95, 19.6, 'WHUMP!!', 156),
        (19.7, 20.4, '"DONE!!"', 132), (20.5, 21.3, '"Good job, grown-up."', 86), (21.5, 22.3, '"Ooh! Can I try?"', 88), (22.4, 23.2, '"GROWN-UPS ONLY."', 112), (23.3, 24.6, '"...I AM a grown-up!!"', 118)]
def render(f):
    t = f / FPS; ink.BOIL[0] = f // 12; s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
    cx, z = spline(t, CAMX), spline(t, CAMZ); cy = 1010 - 40 * (z - 1.1); hw = 540 / z + 60; vis = lambda a, b: b > cx - hw and a < cx + hw
    q = .9 * math.exp(-max(0, t - DROP) * 3) * (t > DROP) + .5 * math.exp(-max(0, t - 6.62) * 8) * (t > 6.62) + .5 * math.exp(-max(0, t - 14.2) * 7) * (t > 14.2) + .4 * math.exp(-max(0, t - HIT) * 8) * (t > HIT)
    sx, sy = 9 * q * math.sin(t * 47), 8 * q * math.sin(t * 39 + 1)
    c.save(); c.translate(540 + sx, 960 + sy); c.scale(z, z); c.translate(-cx, -cy)
    sky(c, t, cx); fence(c)
    if vis(-480, 620): house(c, t); cat(c, t)
    if vis(GAR - 50, GAR + 560): garage(c, t)
    ground(c, cx, hw); driveway(c, t); angel(c, t)
    if vis(1050, 1480): car(c)
    chunks(c, t); mom_shovel_left(c, t)
    dad(c, t); dad_mound(c, t); slab(c, t)
    inside = 6.55 < t < 14.25
    if not inside: bank(c, t)
    mom(c, t); son(c, t)
    if inside: bank(c, t)
    burst(c, t); big_chunk(c, t)
    c.restore()
    for x, k in ((-500, 0), (300, 1), (1100, 0), (1800, 1), (2600, 0)):    # foreground silhouettes slide faster than the yard
        px = 540 + (x - cx * 1.45) * z + 300
        if -300 < px < 1400:
            if k == 0: brush(c, (px, 1930), (px, 1660), 28, 1490 + x, 0, 'ink', .9); flat(c, [(px - 60, 1665), (px + 60, 1665), (px + 40, 1640), (px - 40, 1640)], 'paper', .9)
            else:
                for dx, r in ((-120, 110), (40, 140), (170, 100)): c.arc(px + dx, 1860 - r * .4, r, 0, 7); c.set_source_rgb(*C['ink']); c.fill()
                for dx, r in ((-120, 110), (40, 140), (170, 100)): flat(c, [(px + dx - r * .8, 1860 - r * 1.1), (px + dx, 1860 - r * 1.42), (px + dx + r * .8, 1860 - r * 1.1), (px + dx + r * .4, 1860 - r * 1.2), (px + dx - r * .4, 1860 - r * 1.2)], 'paper', .8)
    for k in range(40):                                                 # light snow still falling
        r = random.Random(k + 300); x = (r.uniform(0, 1300) - cx * .35 * z * r.uniform(.6, 1.2) + 15 * math.sin(t + k)) % 1300 - 110; y = (r.uniform(0, 2000) + t * 55 * r.uniform(.6, 1.3)) % 2000 - 40
        c.arc(x, y, r.uniform(3, 7), 0, 7); c.set_source_rgba(*C['paper'], .75); c.fill()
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
