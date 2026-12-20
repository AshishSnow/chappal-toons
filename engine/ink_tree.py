"""INK one-shot: "IT'LL FIT." (ink_tree). ONE continuous take through a cutaway house on a snowy December evening:
the warm brick living room (tree stand in the corner, hanging lamp, armchair + cat, fireplace with stockings and the STAR
on the mantel) | the front-door wall slab | the snowy front yard (porch, wreath, street lamp, fence, neighbour house,
the kid's snowman, the yellow station wagon). Dad pushes the BIGGEST tree on the lot tip-first into the door three times
(PUSH, PULL, RUN-UP), the kid flips it trunk-first with one move, it slides across the whole living room, flips up into
the stand and folds against the ceiling. Carriers: the giant tree (pushed, sprung back, rammed, flipped, sliding),
Dad's sprint, the rolling wreath, the kid's walk, the falling star. Home = left, the car / the lot = right."""
import sys, subprocess
from ink import *
import ink
from ink_whisper import key, pick, spline
from ink_cocoa import put, blob
from ink_airport import lin, flipx
from ink_rink import speak, blink
from ink_list import cat_body
NAME = 'ink_tree'; FPS = 24; T = 24.6; N = int(T * FPS)
GY = 1275; BK = GY - 110; CEIL = GY - 760; W0, W1 = 1330, 1400; XM = (W0 + W1) / 2; DT = GY - 480
TS = 200; L = 950; TW = 330; AY = GY - 220                     # tree stand, tree length, half-width at the trunk, axis height
KS, MS, DS = .64, .66, .68; LANE = GY + 30
SNAP = 6.75; THUNK = 11.1; YANK = 14.4; FLIP = 14.9; BOOP = 15.8; SLID = 17.4; WHOMP = 17.8; SLAP = 21.9; DROP = 22.85
ARM = 820; SMX = 3040; CARX = 3380; STAR0 = (1185, GY - 372)

# ------------------------------------------------------------ the tree
DK = [(0, -240), (2.6, -10), (2.75, 0), (3.4, 260), (4.0, 280), (4.25, -80), (5.3, -80), (5.9, 300), (6.0, 300), (6.7, 520), (SNAP, 520), (6.95, -130),
      (8.4, -130), (9.6, -250), (10.3, -250), (THUNK, 640), (YANK, 640), (14.8, -20)]
def Dd(t):
    if THUNK - .8 < t < THUNK: u = (t - (THUNK - .8)) / .8; return lerp(-250, 640, u * u)            # sprint: speeds up
    if SNAP < t < 6.95 or 4.0 < t < 4.25 or YANK < t < 14.8: return lin(t, DK)                     # snaps are fast + linear
    return key(t, DK)
def tree_state(t):
    """base (trunk end) x, y, angle (0 = tip to the right), outside + inside branch spread, bend point, bend angle, snow"""
    snow = 1.0 if t < 6.95 else 0.0
    if t < 14.8:
        D = Dd(t); bx = W1 - D + L; wob = .02 * math.sin(t * 40) * (3.4 < t < 4.0 or 6.0 < t < SNAP or THUNK < t < THUNK + .4)
        return bx, AY, math.pi + wob, 1.12 if D > 0 else 1.0, .72, None, 0, snow
    if t < FLIP: return W1 + 20 + L, AY, math.pi, 1.0, 1.0, None, 0, 0
    if t < 15.6:                                                                                  # flipped end over end
        u = ease((t - FLIP) / .7); a = math.pi + math.pi * u; cx_, cy_ = W1 + 20 + L / 2, AY - 380 * math.sin(math.pi * u)
        return cx_ - L / 2 * math.cos(a), cy_ - L / 2 * math.sin(a), a, 1.0, 1.0, None, 0, 0
    if t < BOOP: return W1 + 20, AY, 0.0, 1.0, .5, None, 0, 0
    if t < SLID:
        u = (t - BOOP) / (SLID - BOOP); bx = lerp(W1 + 20, TS, 1 - (1 - u) ** 2)
        return bx, AY, 0.0, .5, .5, None, 0, 0
    u = ease((t - SLID) / (WHOMP - SLID)); th = math.pi / 2 * u; by = lerp(AY, GY - 70, u); hgt = by - CEIL - 105
    Lb, beta = (hgt / math.sin(th), th) if th > 0 and L * math.sin(th) > hgt else (None, 0)
    wf = .5 if t < WHOMP else lerp(.5, 1.06, back(clamp((t - WHOMP) / .35)))
    return TS, by, -th, wf, wf, Lb, beta, 0
def tree(c, t):
    bx, by, a, wo, wi, Lb, beta, snow = tree_state(t)
    d = (math.cos(a), math.sin(a)); nrm = (-math.sin(a), math.cos(a))
    def P(u, v):
        if Lb is not None and u > Lb: u, v = Lb + (u - Lb) * math.cos(beta) - v * math.sin(beta), (u - Lb) * math.sin(beta) + v * math.cos(beta)
        return (bx + u * d[0] + v * nrm[0], by + u * d[1] + v * nrm[1])
    tipx = P(L, 0)[0]; lo, hi = min(bx, tipx), max(bx, tipx)
    parts = [(wo, None)] if (t >= 14.8 and t < BOOP) or lo > XM else [(wi, None)] if hi < XM else [(wo, (XM, -900, 4000, 4000)), (wi, (-900, -900, XM + 900, 4000))]
    if t >= BOOP: parts = [(wo, None)] if lo > XM else [(wi, None)] if hi < XM else [(wo, (XM, -900, 4000, 4000)), (wi, (-900, -900, XM + 900, 4000))]
    for wf, clip in parts:
        c.save()
        if clip: c.rectangle(clip[0], clip[1], clip[2] - clip[0], clip[3] - clip[1]); c.clip()
        shape(c, [P(-40, -26), P(100, -26), P(100, 26), P(-40, 26)], 'brick', 7, 300)                        # trunk
        q = [P(-40, 26 * math.sin(k * math.pi / 4)) if False else P(-40 + 6 * math.cos(k * math.pi / 4), 26 * math.sin(k * math.pi / 4)) for k in range(8)]
        flat(c, q, 'skin'); line(c, q + [q[0]], 4, 301)
        NT = 7
        for k in range(NT):
            u0 = 60 + k * (L - 60) / NT * .93; sp = (L - 60) / NT * 2.0 if k < NT - 1 else L - u0
            hw = (TW * (1 - u0 / L) + 34) * wf
            pts = [P(u0, -hw), P(u0 + .5 * sp, -hw * .64), P(u0 + .44 * sp, -hw * .42), P(u0 + sp, 0), P(u0 + .44 * sp, hw * .42), P(u0 + .5 * sp, hw * .64), P(u0, hw)]
            sd = [P(u0, 0), P(u0 + sp, 0), P(u0, hw * 1.2)]
            shape(c, pts, 'teal', 7, 310 + k, sd, .28)
            if snow:
                up = -1 if P(u0, -hw)[1] < P(u0, hw)[1] else 1
                for j in range(3):
                    f = .2 + .25 * j; x_, y_ = P(u0 + f * sp, up * hw * (1 - f * .75) * .92)
                    shape(c, blob(x_, y_ - 6, 16 - 3 * j, 330 + k * 5 + j, 7, 1.4, .7), 'paper', 4, 331 + k * 5 + j)
        c.restore()
def tree_tip(t): bx, by, a, *_ = tree_state(t); return bx + L * math.cos(a), by + L * math.sin(a)

# ------------------------------------------------------------ set
def stars_sky(c):
    for k in range(40):
        r = random.Random(k + 500); x = W1 + 60 + r.random() * 2700; y = -300 + r.random() * 900
        if y < BK - 500: c.arc(x, y, r.uniform(2, 4.5), 0, 7); c.set_source_rgb(*C['paper']); c.fill()
def house_bg(c, x, w_, h_, col, sd):
    shape(c, [(x, BK), (x, BK - h_), (x + w_ / 2, BK - h_ - 170), (x + w_, BK - h_), (x + w_, BK)], col, 9, 400 + sd)
    line(c, [(x - 20, BK - h_ + 10), (x + w_ / 2, BK - h_ - 166), (x + w_ + 20, BK - h_ + 10)], 34, 401 + sd, 'paper', .5)
    for k in range(2): box(c, x + w_ * (.16 + .46 * k), BK - h_ + 70, w_ * .24, 90, 'yellow', 6, 402 + sd + k)
def pine(c, x, h_, sd):
    for k in range(3):
        w_ = h_ * (.32 - .08 * k); y = BK - 10 - h_ * .3 * k
        shape(c, [(x - w_, y), (x, y - h_ * .45), (x + w_, y)], 'ink', 6, 410 + sd + k)
        line(c, [(x - w_ * .6, y - h_ * .14), (x, y - h_ * .42), (x + w_ * .5, y - h_ * .16)], 12, 415 + sd + k, 'paper', .5)
def outside(c, t):
    flat(c, [(XM, -900), (4200, -900), (4200, BK), (XM, BK)], 'navy'); stars_sky(c)
    c.arc(2500, 80, 70, 0, 7); c.set_source_rgb(*C['paper']); c.fill(); c.arc(2528, 66, 62, 0, 7); c.set_source_rgb(*C['navy']); c.fill()
    for x, h_, sd in ((1700, 520, 1), (2250, 430, 2), (2960, 560, 3), (3650, 480, 4)): flat(c, [(x - 300, BK), (x, BK - h_ * .4), (x + 320, BK)], 'teal', .35)
    house_bg(c, 2060, 330, 330, 'brick', 10); house_bg(c, 3560, 380, 360, 'teal', 20)
    for x, h_, sd in ((1620, 420, 0), (2480, 380, 3), (2700, 470, 6), (3900, 430, 9)): pine(c, x, h_, sd)
    for x in range(1560, 4100, 120):                                                  # picket fence
        shape(c, [(x, BK - 10), (x, BK - 120), (x + 20, BK - 142), (x + 40, BK - 120), (x + 40, BK - 10)], 'paper', 5, 420 + x)
    brush(c, (1540, BK - 90), (4100, BK - 90), 12, 421, 0, 'paper', .7)
    lx = 2380; brush(c, (lx, GY - 10), (lx, BK - 560), 16, 430, 0, 'ink', .9); shape(c, [(lx - 40, BK - 620), (lx + 40, BK - 620), (lx + 30, BK - 560), (lx - 30, BK - 560)], 'yellow', 7, 431)
    flat(c, [(lx - 30, BK - 560), (lx + 30, BK - 560), (lx + 240, GY + 120), (lx - 240, GY + 120)], 'yellow', .12)
    # porch: lamp + steps, eave with icicles + snow
    flat(c, [(W1, CEIL - 60), (W1 + 160, CEIL - 60), (W1 + 160, CEIL - 30), (W1, CEIL - 30)], 'brick')
    for k in range(5): flat(c, [(W1 + 10 + 30 * k, CEIL - 30), (W1 + 30 + 30 * k, CEIL - 30), (W1 + 20 + 30 * k, CEIL + 10 + 14 * (k % 2))], 'paper')
    if t < THUNK + .05: shape(c, blob(W1 + 80, CEIL - 72, 70, 440, 9, 1.2, .4), 'paper', 6, 441)
    shape(c, [(W1, GY - 40), (W1 + 150, GY - 40), (W1 + 150, GY + 6), (W1, GY + 6)], 'brick', 7, 442)
    shape(c, [(W1, GY - 6), (W1 + 220, GY - 6), (W1 + 220, GY + 40), (W1, GY + 40)], 'brick', 7, 443)
    shape(c, [(W1 + 8, DT - 150), (W1 + 50, DT - 150), (W1 + 46, DT - 96), (W1 + 12, DT - 96)], 'yellow', 6, 444)
    flat(c, [(W1 + 12, DT - 96), (W1 + 46, DT - 96), (W1 + 300, GY), (W1 + 40, GY)], 'yellow', .08)
def wreath(c, t):
    if t < THUNK: x, y, a, sq = W1 + 70, DT - 230, 0, 1
    else:
        u = t - THUNK
        if u < .35: x, y, a, sq = W1 + 70 + 60 * u, lerp(DT - 230, GY - 52, (u / .35) ** 2), u * 3, 1
        else:
            v = clamp((u - .35) / 1.0); x = W1 + 91 + 200 * (1 - (1 - v) ** 2); y = GY - 52; a = 1.05 + 3.4 * (1 - (1 - v) ** 2); sq = 1
            if u > 1.35: k = clamp((u - 1.35) / .25); sq = 1 - .78 * ease(k); y = GY - 52 + 40 * ease(k)
    c.save(); c.translate(x, y); c.scale(1, sq); c.rotate(a)
    c.arc(0, 0, 42, 0, 7); c.set_source_rgb(*C['ink']); c.set_line_width(30); c.stroke(); c.arc(0, 0, 42, 0, 7); c.set_source_rgb(*C['teal']); c.set_line_width(20); c.stroke()
    for q in range(8): c.arc(42 * math.cos(q * .8), 42 * math.sin(q * .8), 6, 0, 7); c.set_source_rgb(*C[('yellow', 'orange')[q % 2]]); c.fill()
    shape(c, [(-6, -50), (-34, -74), (-30, -40), (30, -40), (34, -74), (6, -50)], 'brick', 5, 450); c.restore()
def car(c):
    x = CARX; y = GY - 10
    shape(c, [(x - 300, y - 40), (x - 290, y - 170), (x - 160, y - 190), (x - 90, y - 310), (x + 230, y - 310), (x + 290, y - 180), (x + 300, y - 40)], 'yellow', 10, 460,
          [(x + 60, y - 330), (x + 340, y - 330), (x + 340, y), (x + 80, y)])
    for x0, x1 in ((-80, 60), (80, 220)): shape(c, [(x + x0, y - 290), (x + x1, y - 290), (x + x1 + (40 if x1 > 200 else 0), y - 190), (x + x0 - (60 if x0 < -70 else 0), y - 190)], 'navy', 7, 461 + x0)
    for dx in (-170, 180): c.arc(x + dx, y - 30, 56, 0, 7); c.set_source_rgb(*C['ink']); c.fill(); c.arc(x + dx, y - 30, 22, 0, 7); c.set_source_rgb(*C['paper']); c.fill()
    brush(c, (x - 70, y - 322), (x + 210, y - 322), 12, 465, 0, 'ink', .8)
    line(c, [(x - 60, y - 322), (x - 76, y - 260), (x - 64, y - 210)], 6, 466, 'paper', .7); line(c, [(x + 190, y - 322), (x + 214, y - 250), (x + 200, y - 200)], 6, 467, 'paper', .7)   # loose ropes
    for k in range(9): r = random.Random(k + 470); brush(c, (x - 60 + 30 * k, y - 330), (x - 48 + 30 * k + r.uniform(-8, 8), y - 342), 4, 471 + k, 0, 'teal', .6)    # needles left on the roof
    flat(c, [(x - 320, y + 20), (x + 320, y + 20), (x + 220, y + 70), (x - 400, y + 70)], 'ink', .18)
def snowman(c, t):
    x = SMX; y = GY + 10
    for r_, dy, sd in ((80, -70, 0), (60, -200, 1), (46, -300, 2)): shape(c, blob(x, y + dy, r_, 480 + sd, 10, 1.05, .95), 'paper', 8, 483 + sd, [(x + 10, y + dy - 100), (x + 120, y + dy - 100), (x + 120, y + dy + 100), (x + 20, y + dy + 100)], .12)
    for e in (-1, 1): c.arc(x - 12 + 22 * e, y - 310, 6, 0, 7); c.set_source_rgb(*C['ink']); c.fill()
    shape(c, [(x - 6, y - 296), (x - 6, y - 284), (x - 64, y - 292)], 'orange', 4, 486)
    line(c, [(x - 50, y - 210), (x - 120, y - 250), (x - 140, y - 236)], 8, 487); line(c, [(x + 50, y - 210), (x + 110, y - 260)], 8, 488)
    shape(c, [(x - 52, y - 250), (x + 52, y - 250), (x + 46, y - 226), (x - 46, y - 226)], 'brick', 5, 489)
def inside(c, t):
    flat(c, [(-900, CEIL), (XM, CEIL), (XM, BK), (-900, BK)], 'brick')
    for x in range(-880, int(W0), 64): brush(c, (x, CEIL + 10), (x, BK), 5, 600 + x, 0, 'ink', .14)
    flat(c, [(-900, BK - 120), (W0, BK - 120), (W0, BK), (-900, BK)], 'navy'); brush(c, (-900, BK - 120), (W0, BK - 120), 7, 601, 0, 'ink', .8)
    pts = [(x, CEIL + 34 + 22 * math.sin((x + 900) / 80)) for x in range(-880, int(W0) - 20, 30)]; line(c, pts, 14, 602, 'ink', .8)   # garland
    for k, (x, y) in enumerate(pts[::3]): c.arc(x, y + 12, 8, 0, 7); c.set_source_rgb(*C[('yellow', 'orange', 'paper')[(k + int(t * 2)) % 3]]); c.fill()
    window(c, 760, CEIL + 150, 250, 300, t * 2, 'navy')
    flat(c, [(740, CEIL + 150), (1030, CEIL + 150), (1180, GY + 200), (520, GY + 200)], 'yellow', .06)
    for k, (x, y, w_, h_) in enumerate(((-120, CEIL + 190, 140, 120), (60, CEIL + 260, 90, 110))):
        box(c, x, y, w_, h_, 'yellow', 8, 610 + k); box(c, x + 12, y + 12, w_ - 24, h_ - 24, ('teal', 'navy')[k], 5, 612 + k)
    # fireplace + mantel + stockings + the STAR
    shape(c, [(1060, GY - 340), (1310, GY - 340), (1310, BK + 40), (1060, BK + 40)], 'paper', 9, 620)
    shape(c, [(1110, GY - 260), (1260, GY - 260), (1260, BK + 40), (1110, BK + 40)], 'ink', 7, 621)
    for k in range(3): fl = .5 + .5 * math.sin(t * 9 + k * 2); flat(c, [(1135 + 40 * k, BK + 36), (1160 + 40 * k, BK - 40 - 30 * fl), (1180 + 40 * k, BK + 36)], ('orange', 'yellow')[k % 2])
    shape(c, [(1040, GY - 360), (1330, GY - 360), (1330, GY - 330), (1040, GY - 330)], 'brick', 8, 622)
    for k, col in enumerate(('orange', 'teal')):
        x = 1100 + 120 * k; sw = 4 * math.sin(t * 2 + k)
        shape(c, [(x + sw, GY - 330), (x + 44 + sw, GY - 330), (x + 44 + sw, GY - 250), (x + 70 + sw, GY - 232), (x + 60 + sw, GY - 206), (x + sw, GY - 218)], col, 6, 623 + k)
        flat(c, [(x + sw, GY - 330), (x + 44 + sw, GY - 330), (x + 44 + sw, GY - 306), (x + sw, GY - 306)], 'paper')
    # hanging lamp (swings after the WHOMP)
    sw = .35 * math.exp(-(t - WHOMP) * 1.6) * math.sin((t - WHOMP) * 7) if t > WHOMP else .02 * math.sin(t * 1.3)
    lx, ly = 600 + 170 * math.sin(sw), CEIL + 170 * math.cos(sw)
    brush(c, (600, CEIL), (lx, ly), 5, 630, 0, 'ink', .9); shape(c, [(lx - 26, ly - 6), (lx + 26, ly - 6), (lx + 60, ly + 50), (lx - 60, ly + 50)], 'yellow', 7, 631)
    flat(c, [(lx - 60, ly + 50), (lx + 60, ly + 50), (lx + 200, GY + 40), (lx - 200, GY + 40)], 'yellow', .09)
    # armchair
    shape(c, [(ARM - 120, GY - 300), (ARM + 120, GY - 300), (ARM + 130, GY - 140), (ARM - 130, GY - 140)], 'teal', 9, 640, [(ARM, GY - 320), (ARM + 160, GY - 320), (ARM + 160, GY), (ARM + 20, GY)])
    shape(c, [(ARM - 150, GY - 160), (ARM + 150, GY - 160), (ARM + 150, GY - 40), (ARM - 150, GY - 40)], 'teal', 9, 641)
    for e in (-1, 1): shape(c, [(ARM + 150 * e - 30, GY - 220), (ARM + 150 * e + 30, GY - 220), (ARM + 150 * e + 30, GY - 40), (ARM + 150 * e - 30, GY - 40)], 'teal', 8, 642 + e)
    for e in (-1, 1): box(c, ARM + 130 * e - 9, GY - 40, 18, 38, 'ink', 4, 645 + e)
    # tree stand (bucket) in the corner
    shape(c, [(TS - 80, GY - 90), (TS + 80, GY - 90), (TS + 64, GY - 6), (TS - 64, GY - 6)], 'orange', 8, 650); brush(c, (TS - 78, GY - 70), (TS + 78, GY - 70), 6, 651, 0, 'ink', .6)
def ceiling(c):
    flat(c, [(-900, -900), (XM, -900), (XM, CEIL), (-900, CEIL)], 'ink')
    shape(c, [(-900, CEIL - 40), (W1 + 160, CEIL - 40), (W1 + 160, CEIL), (-900, CEIL)], 'paper', 9, 660)
    shape(c, [(-900, -260), (W1 + 200, CEIL - 60), (W1 + 200, CEIL - 20), (-900, -200)], 'brick', 10, 661)                 # roof slope
    shape(c, [(-900, -290), (W1 + 220, CEIL - 96), (W1 + 220, CEIL - 60), (-900, -260)], 'paper', 8, 662)
    flat(c, [(200, 200), (420, 140), (440, 320), (220, 360)], 'yellow', .0)
def wall(c, t):
    q = 3 * math.sin(t * 50) * math.exp(-(t - THUNK) * 6) if t > THUNK else 0
    shape(c, [(W0 + q, CEIL), (W1 + q, CEIL), (W1 + q, DT), (W0 + q, DT)], 'paper', 9, 670)
    flat(c, [(W0, DT - 10), (W1, DT - 10), (W1, DT + 8), (W0, DT + 8)], 'ink')
    shape(c, [(W0 - 6, GY - 8), (W1 + 6, GY - 8), (W1 + 6, GY + 26), (W0 - 6, GY + 26)], 'ink', 6, 671)                   # threshold
def ground(c, t):
    flat(c, [(-900, BK), (XM, BK), (XM, 2900), (-900, 2900)], 'skin')
    for y in range(BK + 30, 2000, 56): brush(c, (-900, y), (W0, y), 4, 680 + y, 0, 'ink', .22)
    shape(c, [(260, GY - 40), (1000, GY - 40), (1060, GY + 80), (200, GY + 80)], 'navy', 7, 681)
    for k in range(3): brush(c, (280 + 20 * k, GY - 20 + 34 * k), (1000 + 14 * k, GY - 20 + 34 * k), 4, 682 + k, 0, 'yellow', .5)
    flat(c, [(XM, BK), (4200, BK), (4200, 2900), (XM, 2900)], 'paper')
    for k in range(9): r = random.Random(k + 690); x = 1500 + 300 * k; flat(c, [(x, BK + 40 + r.uniform(0, 60)), (x + 260, BK + 50), (x + 160, BK + 110 + r.uniform(0, 40))], 'navy', .12)
    brush(c, (XM, BK), (4200, BK), 8, 691, 0, 'ink', .6)
    if t > THUNK: shape(c, blob(W1 + 100, GY - 10, 70, 692, 9, 1.4, .45), 'paper', 6, 693)                                   # roof snow on the porch
def snowfall(c, t, cx, hw):
    for k in range(70):
        r = random.Random(k + 900); x = cx - hw + ((r.random() * 2 * hw + 12 * math.sin(t * .8 + k)) % (2 * hw)); y = (r.random() * 2200 + t * 60 * r.uniform(.6, 1.2)) % 2200 - 300
        if x > W1 + 10 and y < BK + 600: c.arc(x, y, r.uniform(3, 7), 0, 7); c.set_source_rgb(*C['paper']); c.fill()

# ------------------------------------------------------------ helpers
def reach(ch, x, y, s, tx, ty, side, flip, e=1, cr=0.0):
    k = .55 if side else 1; tor = ch['tor']; sx = x + e * (ch['sh'] * k - 12) * s; sy = y - s * (ch['leg'] * (1 - cr) + tor - 26)
    if flip: tx = 2 * x - tx
    return ((tx - sx) / (s * tor), (ty - sy) / (s * tor))
def head_at(ch, x, y, s, cr=0.0, lean=0.0, flip=False):
    lg = ch['leg'] * (1 - cr); h = ch['tor'] + ch['neck'] + .78 * ch['R']; f = -1 if flip else 1
    return x + f * s * h * math.sin(lean), y - s * lg - s * h * math.cos(lean)
def hand_at(ch, x, y, s, hands, side, flip, e=1, cr=0.0):
    k = .55 if side else 1; tor = ch['tor']; h = hands[0 if e < 0 else 1]
    hx = x + s * (e * (ch['sh'] * k - 12) + h[0] * tor); hy = y - s * (ch['leg'] * (1 - cr) + tor - 26) + s * h[1] * tor
    return (2 * x - hx, hy) if flip else (hx, hy)
def star(c, x, y, s=1.0, a=0.0):
    c.save(); c.translate(x, y); c.rotate(a); c.scale(s, s)
    shape(c, [(46 * (1 if k % 2 == 0 else .45) * math.cos(-math.pi / 2 + k * math.pi / 5), 46 * (1 if k % 2 == 0 else .45) * math.sin(-math.pi / 2 + k * math.pi / 5)) for k in range(10)], 'yellow', 6, 700)
    c.restore()
def dizzy(c, x, y, t):
    for k in range(3):
        a = t * 5 + k * 2.1; star(c, x + 70 * math.cos(a), y + 18 * math.sin(a), .32, a)
def snowcap(c, x, y, s=1.0): shape(c, blob(x, y, 46 * s, 710, 9, 1.25, .62), 'paper', 6, 711); shape(c, blob(x + 10 * s, y - 24 * s, 24 * s, 712, 7), 'paper', 5, 713)
def puff(c, t, t0, x, y, n=14, d=.6, col='paper', sd=0, spread=260):
    v = (t - t0) / d
    if 0 < v < 1:
        for k in range(n): r = random.Random(k + sd); a = r.uniform(-3.1, 0); dd = 30 + spread * ease(v); c.arc(x + dd * math.cos(a) * 1.3, y + dd * math.sin(a) + 160 * v * v, r.uniform(12, 30) * (1 - v), 0, 7); c.set_source_rgba(*C[col], .95 * (1 - v)); c.fill()
def needles(c, t, t0, x, y, n=26, d=.9, sd=0):
    v = (t - t0) / d
    if 0 < v < 1:
        for k in range(n):
            r = random.Random(k + sd); a = r.uniform(0, 6.28); sp = r.uniform(120, 420); px = x + sp * v * math.cos(a); py = y + sp * v * math.sin(a) + 300 * v * v; ang = a + v * 6
            brush(c, (px, py), (px + 22 * math.cos(ang), py + 22 * math.sin(ang)), 6, 720 + k, 0, 'teal', .5)
def rings(c, t, t0, x, y, d=.6):
    v = (t - t0) / d
    if 0 < v < 1:
        for k in range(3): r = 50 + 260 * clamp(v - k * .15); c.arc(x, y, r, -2.7, -.4); c.set_source_rgba(*C['yellow'], .8 * (1 - v)); c.set_line_width(10 - 2 * k); c.stroke()

# ------------------------------------------------------------ Dad
def base_x(t): return tree_state(t)[0]
def dad(c, t):
    s = DS; y = GY; side = flip = False; st = step = 0; lean = 0.0; tilt = .02 * math.sin(t * 2); cr = 0.0; legs = 0; dy = 0
    hands = ((-.15, .8), (.15, .8)); ey, mt, lk, br = 'open', 'flat', (0, 0), 0; push = False; held = None
    if t < 4.0 or 5.3 <= t < SNAP or 8.4 <= t < THUNK:
        x = base_x(t) + 72; side = flip = True; push = True; lean = .2; ey, mt = 'squint', 'teeth'
        mv = abs(base_x(t + .03) - base_x(t - .03)) / .06
        if mv > 20: st = min(30, 10 + mv / 40); step = t * (8 + mv / 90) * (-1 if 8.4 <= t < 9.6 else 1)
        if t < 2.6: ey, mt = 'squint', speak(t, 'smirk', [(1.3, 2.2)])
        elif t < 4.0: lean = .32; mt = speak(t, 'shout', [(2.8, 3.5)], 9); tilt = .04 * math.sin(t * 30) if t > 3.4 else 0
        elif t < 5.9: lean = .3
        elif t < SNAP: lean = .34; tilt = .05 * math.sin(t * 28)
        elif t < 9.6: lean = -.12; ey, mt = 'open', 'flat'
        elif t < 10.3: side = flip = True; lean = .1; cr = .22 * ease((t - 9.6) / .3); ey, mt = 'angry', speak(t, 'shout', [(9.7, 10.3)], 9)
        else: lean = .4; ey, mt = 'shock', 'teeth'
    elif t < 5.3:                                                     # thrown back, sitting in the snow
        u = clamp((t - 4.0) / .25); x = lerp(base_x(4.0) + 72, 2560, ease(u)); cr = .55 * u; legs = 24 * u; ey, mt = ('shock', 'o') if t < 4.8 else ('squint', 'flat'); lk = (-.6, 0)
        hands = ((-.55, .55), (.55, .55))
        if t > 5.0: u2 = ease((t - 5.0) / .3); cr = .55 * (1 - u2); x = lerp(2560, base_x(5.3) + 72, u2)
    elif t < 8.4:                                                     # BOING: thrown back again, snow on his head
        u = clamp((t - SNAP) / .2); x = lerp(base_x(SNAP) + 72, 2560, ease(u)); cr = .55 * u; legs = 24 * u; dy = -80 * math.sin(math.pi * u)
        ey, mt, lk = ('shock', 'o', (-.6, 0)) if t < 7.6 else ('squint', speak(t, 'flat', [(7.7, 8.2)]), (-.6, .1)); hands = ((-.55, .55), (.55, .55))
        if t > 8.1: u2 = ease((t - 8.1) / .3); cr = .55 * (1 - u2); x = lerp(2560, base_x(8.4) + 72, u2)
    elif t < 16.2:                                                    # bounced off the jammed tree
        u = clamp((t - THUNK) / .4); x = lerp(base_x(THUNK) + 72, 2560, ease(u)); dy = -160 * math.sin(math.pi * u); tilt = -1.2 * math.sin(math.pi * u)
        cr = .55 * u; legs = 24 * u; hands = ((-.55, .55), (.55, .55)); ey, mt, lk = 'closed', 'o', (0, 0)
        if t > 12.0: ey, mt, lk = 'squint', 'flat', (-.7, 0)
        if t > 14.4: ey, mt, lk = 'shock', 'o', (-.7, -.3)
        if t > 15.6: ey, mt, lk = 'open', 'flat', (-.8, 0)
        if t > 16.0: u2 = ease((t - 16.0) / .2); cr = .55 * (1 - u2)
    elif t < 18.6:
        x = lin(t, [(16.2, 2560), (18.6, 950)]); side = flip = True; st = 24; step = t * 14; ey, mt = 'open', 'flat'
    elif t < 20.6:
        x = 950; ey, mt, lk = 'open', speak(t, 'smirk', [(18.8, 19.9)]), (-.8, -.2)
        if t > 19.95: lk = (.7, -.2); ey = 'open'
        if t > 20.5: hands = ((-.15, .8), reach(DAD, x, y, s, 1060, GY - 330, False, False))
    elif t < 21.6:
        x = lin(t, [(20.95, 950), (21.55, 640)]); held = 'star' if t > 20.95 else None
        if t < 20.95: hands = ((-.15, .8), reach(DAD, 950, y, s, 1060, GY - 330, False, False)); lk = (.7, -.2); ey, mt = 'happy', 'smirk'
        else: side = flip = True; st = 24; step = t * 16; hands = ((.1, .8), (.3, -.4)); ey, mt = 'open', speak(t, 'smirk', [(21.0, 21.5)])
    elif t < 22.15:
        x = 640; held = 'star' if t < SLAP else None; u = (t - 21.65) / .45
        if t < 21.65: cr = .25 * ease((t - 21.55) / .1); ey, mt, lk = 'squint', 'teeth', (0, -.8)
        else: dy = -420 * math.sin(math.pi * clamp(u)); hands = ((-.4, .2), reach(DAD, x, y + dy, s, 640, CEIL + 30, False, False)); ey, mt, lk = 'squint', 'teeth', (0, -.9)
    else:
        x = 640; ey, mt, lk = 'happy', speak(t, 'smirk', [(22.15, 22.7)]), (.5, 0); hands = ((-.32, .45), (.32, .45))
        if t > DROP + .3: ey, mt, lk, hands = 'squint', 'flat', (0, -.7), ((-.15, .8), (.15, .8))
        if t > 23.4: ey, lk = 'open', (.5, -.2)
    c.save(); flipx(c, x, flip)
    if push and side: hands = ((0, .8), reach(DAD, x, y, s, base_x(t) - 10, AY + 10, True, flip, 1, cr))
    put(c, DAD, x, y + dy, s, shadow=dy > -60, side=side, step=step, stride=st, lean=lean, tilt=tilt, cr=cr, legs=legs, hands=hands, hd=dict(eyes=blink(t, ey, 3), mth=mt, look=lk, brow=br))
    c.restore()
    hx, hy = head_at(DAD, x, y + dy, s, cr, lean, flip)
    if t > 6.95: snowcap(c, hx + (-8 if flip else 4), hy - DAD['R'] * s * 1.05, .9)
    if THUNK + .3 < t < 14.0: dizzy(c, hx, hy - DAD['R'] * s * 1.5, t)
    if held: g = hand_at(DAD, x, y + dy, s, hands, side, flip, 1, cr); star(c, g[0], g[1] - 30, .9)
    if t > DROP:
        u = clamp((t - DROP) / .3); star(c, lerp(640, hx, u), lerp(CEIL + 30, hy - DAD['R'] * s * 1.55, u ** 2), .9, (1 - u) * 5 + .15 * (u >= 1))

# ------------------------------------------------------------ Mom
def mom(c, t):
    s = MS; y = GY; side = flip = False; st = step = 0; lean = 0.0; tilt = .02 * math.sin(t * 2.2); cr = 0.0; legs = 0; dy = 0
    hands = ((-.15, .8), (.15, .8)); ey, mt, lk, br = 'open', 'flat', (.8, 0), 0; tuft = False
    if t < 1.4: x = 1520; ey, mt, br = 'angry', speak(t, 'flat', [(.05, 1.2)]), -.4; hands = ((.42, -.22), (-.42, -.18))
    elif t < 2.4: x = lin(t, [(1.4, 1520), (2.4, 1040)]); side = flip = True; st = 24; step = t * 15
    elif t < 5.6:
        x = 1040; tx, _ = tree_tip(t); near = tx - x < 160
        ey, mt, lk = ('shock', 'o', (.9, 0)) if near else ('angry', 'flat', (.9, 0)); br = -.4
    elif t < SNAP:
        tx, ty = tree_tip(t); x = min(1040, tx - 78); side = True; lean = -.22 if t > 6.0 else 0; hands = ((0, .8), reach(MOM, x, y, s, tx - 6, ty, True, False, 1))
        ey, mt = 'squint', speak(t, 'shout', [(6.0, 6.7)], 9) if t > 6.0 else 'teeth'
    elif t < 8.8:
        u = clamp((t - SNAP) / .25); x = lerp(tree_tip(SNAP)[0] - 78, 740, ease(u)); cr = .55 * u; legs = 20 * u; hands = ((-.5, .5), (.6, .1)); tuft = True
        ey, mt, lk = ('shock', 'o', (.8, 0)) if t < 7.5 else ('squint', 'frown', (.8, 0))
        if t > 8.5: u2 = ease((t - 8.5) / .3); cr = .55 * (1 - u2); x = lerp(740, 680, u2)
    elif t < 15.9:
        x = 680; ey, mt, lk, br = 'open', 'flat', (.8, 0), 0
        if 10.3 < t < THUNK: ey, mt = 'shock', 'o'
        if THUNK <= t < YANK: ey, mt, lk, br = ('shock', 'o', (.5, .35), -.6) if t < 11.5 else ('squint', speak(t, 'flat', [(11.5, 12.3)]), (.5, .3), .4)
        if t >= YANK: ey, mt, lk = 'open', 'flat', (.8, 0)
        if t > 15.6: ey, mt = 'shock', 'o'
    else:
        u = clamp((t - 15.9) / .4); x = lerp(680, ARM, ease(u)); dy = -150 * ease(u) - 120 * math.sin(math.pi * u); ey, mt, lk = 'shock', speak(t, 'o', [(16.0, 16.5)]), (-.8, 0)
        hands = ((-.55, -.5), (.55, -.5)) if t < 17.0 else ((-.15, .8), (.15, .8))
        if t > 17.0: ey, mt, lk = 'open', 'flat', (-.8, 0)
        if WHOMP < t < 18.6: ey, mt, lk, br = 'shock', 'o', (-.8, -.4), -.5
        if t > 18.6: lk = (.8, 0)
        if 19.95 < t < 21.6: lk = (.8, -.1)
        if t > SLAP: lk = (-.7, -.6)
        if t > DROP: lk = (-.8, -.2); ey = 'squint'
        if t > 23.3: ey, mt, lk = 'closed', speak(t, 'smirk', [(23.35, 24.4)]), (-.6, 0); hands = ((-.15, .8), (-.05, -.45))
    c.save(); flipx(c, x, flip)
    put(c, MOM, x, y + dy, s, shadow=t < 15.9, side=side, step=step, stride=st, lean=lean, tilt=tilt, cr=cr, legs=legs, hands=hands, hd=dict(eyes=blink(t, ey, 7), mth=mt, look=lk, brow=br))
    c.restore()
    if tuft: g = hand_at(MOM, x, y + dy, s, hands, side, flip, 1, cr); [brush(c, (g[0], g[1]), (g[0] + 30 * math.cos(a), g[1] - 30 * math.sin(a)), 6, 740 + k, 0, 'teal', .5) for k, a in enumerate((.6, 1.0, 1.4, 1.8))]

# ------------------------------------------------------------ the kid
KXK = [(0, 2930), (12.3, 2930), (13.8, 1770), (YANK, 1770), (14.8, 2460), (15.6, 2460), (15.75, 2440), (16.6, 2440), (18.6, 1130)]
def son(c, t):
    s = KS; x = lin(t, KXK); y = LANE; side = flip = False; st = step = 0; lean = 0.0; tilt = .02 * math.sin(t * 2.6); dy = 0
    hands = ((-.15, .8), (.15, .8)); ey, mt, lk, br = 'open', 'flat', (.8, 0), 0; held = None
    if t < 9.0:
        y = GY + 10; hands = ((-.15, .8), (.5, -.1 + .1 * math.sin(t * 6))); lk = (.9, 0); ey, mt = 'happy', 'smirk'
        if 3.4 < t < 4.4 or 6.8 < t < 7.6: lk, ey, mt = (-.9, 0), 'open', 'o'
    elif t < 12.3:
        y = GY + 10; lk = (-.9, 0); ey, mt = ('open', 'flat') if t < 10.3 else ('shock', 'o')
        if THUNK < t < 11.8: hands = ((-.5, -.6), (.5, -.6)); dy = -40 * math.sin(math.pi * clamp((t - THUNK) / .3))
        if t > 11.8: ey, mt, br = 'squint', 'flat', .5
    elif t < 13.8: y = lerp(GY + 10, LANE, clamp(t - 12.3)); side = flip = True; st = 22; step = t * 15; ey, mt = 'squint', 'flat'
    elif t < YANK: ey, mt, lk, br = 'squint', speak(t, 'smirk', [(13.85, 14.35)]), (.9, 0), .5
    elif t < 14.8: side = flip = True; lean = -.3; hands = ((0, .8), reach(SON, x, y, s, base_x(t) - 5, AY + 20, True, True)); ey, mt = 'squint', 'teeth'
    elif t < 15.6: u = (t - FLIP) / .7; hands = ((-.4, -.9), (.4, -.9)) if 0 < u < .6 else ((-.15, .8), (.15, .8)); ey, mt, lk = 'happy', 'smirk', (-.6, -.6 if 0 < u < .8 else 0)
    elif t < 16.3:
        side = flip = True; st = 10 if t < 15.75 else 0; step = t * 10; hands = ((0, .8), reach(SON, x, y, s, 2372, AY - 4, True, True) if t > 15.7 else (.4, .2)); ey, mt = 'squint', speak(t, 'smirk', [(15.8, 16.25)])
    elif t < 16.6: hands = ((-.4, .25), (.4, .25)); ey, mt, lk = 'happy', 'smirk', (-.8, 0)
    elif t < 18.6: side = flip = True; st = 22; step = t * 16; ey, mt = 'open', 'flat'
    else:
        lk = (-.8, -.1)
        if 18.9 < t < 20.95:
            u = ease((t - 18.9) / .25); hands = ((-.15, .8), (lerp(.5, (STAR0[0] - x) / (SON['tor'] * s) - .9, u * (1 - ease((t - 19.2) / .3))), lerp(.8, -.85, ease((t - 19.15) / .3)))); held = 'star' if t > 19.1 else None
            lk = (-.8, -.6) if t > 19.4 else (.8, -.4); ey, mt = 'open', speak(t, 'o', [(20.0, 21.0)])
        if t >= 20.95: lk = (-.8, -.3)
        if t > DROP: ey, mt, lk = 'shock', 'o', (-.8, -.4)
        if t > 23.2: ey, mt = 'happy', 'teeth'; hands = ((-.15, .8), (.2, -.5))
    c.save(); flipx(c, x, flip)
    put(c, SON, x, y + dy, s, shadow=True, side=side, step=step, stride=st, lean=lean, tilt=tilt, hands=hands, hd=dict(eyes=blink(t, ey, 44), mth=mt, look=lk, brow=br))
    c.restore()
    if held: g = hand_at(SON, x, y + dy, s, hands, side, flip, 1); star(c, g[0], g[1] - 30, .9)
    if t < 19.1: star(c, *STAR0, .9)

# ------------------------------------------------------------ cat (asleep on the armchair arm)
def cat(c, t):
    ey = 'closed'
    if THUNK < t < 12.2 or 16.0 < t < 19.0 or DROP < t < 23.6: ey = 'shock' if 16.0 < t < 18.6 else 'open'
    cat_body(c, ARM + 140, GY - 220, .8, t, ey, (-.8, -.2) if ey != 'closed' else (.6, .3))

# ------------------------------------------------------------ camera + frame
CAMX = [(0, 2060), (1.6, 1900), (2.8, 1720), (4.2, 1830), (5.3, 1760), (6.0, 1640), (6.7, 1560), (7.2, 1900), (8.3, 1960), (9.6, 2380), (10.3, 2380),
        (11.2, 1450), (12.0, 1060), (12.4, 1100), (13.4, 1800), (13.9, 1950), (15.6, 1950), (16.0, 1760), (17.4, 640), (18.2, 600), (19.2, 680), (21.0, 700),
        (22.2, 700), (24.6, 700)]
CAMZ = [(0, .84), (1.6, .82), (2.8, .76), (4.2, .76), (5.3, .76), (6.0, .76), (6.7, .76), (7.2, .78), (8.3, .8), (9.6, .8), (10.3, .8),
        (11.2, .74), (12.0, .92), (12.4, .92), (13.4, .82), (13.9, .82), (15.6, .8), (16.0, .82), (17.4, .9), (18.2, .92), (19.2, .9), (21.0, .95),
        (22.2, .96), (24.6, 1.04)]
SUBS = [(0, 1.25, '"That will NOT fit."', 100), (1.3, 2.25, '"It\'ll FIT."', 104), (2.8, 3.5, '"PUSH!!"', 150), (3.5, 4.0, 'SCRUNCH...', 80), (6.0, 6.72, '"PULL!!"', 150),
        (6.8, 7.6, 'BOING!!', 140), (7.7, 8.25, '"...again."', 70), (9.7, 10.3, '"RUN-UP!!"', 150), (THUNK, 11.45, 'THUNK!!', 156), (11.5, 12.35, '"...STUCK."', 82),
        (13.85, 14.4, '"Trunk FIRST."', 92), (14.45, 14.85, 'POP!', 120), (15.8, 16.3, 'boop.', 64), (16.35, 17.3, 'WHOOOSH!!', 140), (WHOMP, 18.5, 'WHOMP!!', 150),
        (18.8, 19.9, '"...see? It FITS."', 90), (20.0, 21.0, '"...and the STAR?"', 96), (21.0, 21.55, '"Easy."', 92), (21.85, 22.1, 'SLAP!', 110), (22.15, 22.7, '"DONE."', 104),
        (23.35, 24.5, '"...PERFECT."', 80)]
def render(f):
    t = f / FPS; ink.BOIL[0] = f // 12; s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
    cx, z = spline(t, CAMX), spline(t, CAMZ); cy = 900 - 40 * (z - 1.1); hw = 540 / z + 60; vis = lambda a, b: b > cx - hw and a < cx + hw
    q = .9 * math.exp(-max(0, t - THUNK) * 3) * (t > THUNK) + .6 * math.exp(-max(0, t - WHOMP) * 4) * (t > WHOMP) + .3 * math.exp(-max(0, t - SNAP) * 6) * (t > SNAP)
    sx, sy = 9 * q * math.sin(t * 47), 8 * q * math.sin(t * 39 + 1)
    c.save(); c.translate(540 + sx, 960 + sy); c.scale(z, z); c.translate(-cx, -cy)
    if vis(-900, XM): inside(c, t)
    if vis(XM, 4200): outside(c, t)
    if t < SLID: ceiling(c)
    ground(c, t)
    if vis(SMX - 200, SMX + 200): snowman(c, t)
    if vis(CARX - 400, CARX + 400): car(c)
    if vis(ARM - 300, ARM + 300): cat(c, t)
    if t >= 15.9: mom(c, t)
    tree(c, t)
    if t >= SLID: ceiling(c)
    wall(c, t); wreath(c, t)
    if t < 15.9: mom(c, t)
    dad(c, t); son(c, t)
    snowfall(c, t, cx, hw)
    puff(c, t, 6.95, 2540, GY - 360, 16, .6, 'paper', 3); puff(c, t, THUNK, W1 + 30, AY, 14, .7, 'paper', 5); needles(c, t, THUNK, W1 + 10, AY - 60, 30, 1.0, 7)
    needles(c, t, 3.45, W1 + 10, AY - 40, 12, .7, 9); needles(c, t, WHOMP, TS + 80, GY - 400, 34, 1.1, 11); puff(c, t, SLID + .3, TS, GY - 60, 12, .5, 'paper', 13)
    puff(c, t, THUNK + .05, W1 + 80, CEIL - 40, 10, .6, 'paper', 15); rings(c, t, SLAP, 640, CEIL + 30, .5); needles(c, t, 14.85, W1 + 100, AY, 14, .8, 17)
    c.restore()
    for x, k in ((-600, 1), (400, 0), (1500, 1), (2300, 2), (3100, 1), (3800, 0)):        # dark foreground silhouettes slide faster
        px = 540 + (x - cx * 1.45) * z + 300
        if -300 < px < 1400:
            if k == 0:
                shape(c, [(px - 70, 1930), (px - 60, 1690), (px + 60, 1690), (px + 70, 1930)], 'ink', 0, 2100); flat(c, [(px - 110, 1700), (px + 110, 1700), (px + 90, 1650), (px - 90, 1650)], 'ink')
            elif k == 1:
                for dx, r in ((-70, 90), (40, 110), (130, 80)): c.arc(px + dx, 1810, r, 0, 7); c.set_source_rgb(*C['ink']); c.fill()
                for dx, r in ((-60, 34), (50, 40)): c.arc(px + dx, 1726, r, 3.3, 6.1); c.set_source_rgb(*C['paper']); c.fill()
            else:
                brush(c, (px, 1930), (px, 1560), 30, 2102, 0, 'ink', .9); shape(c, [(px - 50, 1560), (px + 50, 1560), (px + 30, 1520), (px - 30, 1520)], 'ink', 0, 2103)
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
