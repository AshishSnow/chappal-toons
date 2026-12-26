"""INK 3: "Folds in 2 seconds." (popup_tent). Dec 27, 2 PM: Mom kneels at the kid's new pop-up play tent: "Folds in 2 seconds."
She twists it flat - BOING! - it springs open and knocks her on her bottom. "Again." She sits on it, squashes it flat... BOOOING!! - it
launches her across the rug. She pounces: a fight cloud rolls over the rug - "STAY. DOWN!!" - and she stands up with a flat disc over her
head: "TWO. Seconds." It twitches... BOING!! - it flies out of her hands, CLONKs the floor lamp (the shade lands on sleeping Dad's head)
and lands over Dad on the sofa. Dad, from inside: "...Cozy." The kid runs over, lifts it, ONE twist - FWIP! - a perfect disc. "Like THIS."
Mom: "...I loosened it." He hands it to her - BOING! - it pops open over HER.
One take. Staircase + banister (-1500..-1000) | snowy garden window (-900..-340) | rose rug with the tent, Mom, the kid (-760..260)
| floor lamp (200) | Dad asleep on the teal sofa (300..820) | plant + toy chest + kitchen arch (900..1500). Floor y = 0, wall seam y = -80.
Rig + light: ink3.py. Comic words: ink_stayup.py."""
import sys, subprocess, os
from ink3 import *
from ink_stayup import bubble, sfx_word, tag
from ink_forgot import box, rect, ln, vgrad, star5_
FPS = 30; T = 24.1; SLOWF = 1.12; N = int(T * SLOWF * FPS); SEAM = -80; TOP = -1700; X0, X1 = -1500, 1500; SC = 1.25
WIN = (-880, -1180, 540, 600); LAMPX = 205; SOFA = 560; DADX = 575; DADY = -80; TENT0 = -120
F1, B1, UP1, SIT, B2, LAND2, W3, DONE, SLIP, B3, LAMP, COVER, COZY, RUN, GRAB, FLICK, LIKE, LOOS, HAND, B4 = \
    .7, 1.9, 3.1, 4.1, 5.6, 6.4, 7.7, 10.2, 12.4, 12.9, 13.45, 14.2, 15.1, 16.5, 17.9, 18.4, 18.9, 20.7, 22.3, 23.0
SHADE = COVER - .3                                                                    # the lamp shade lands on Dad's head
BUBBLES = [('MOM', -.3, 1.5, 'Folds in 2 seconds.', 0), ('MOM', UP1 + .3, UP1 + 1.85, 'Again.', 0), ('MOM', W3 + .45, W3 + 2.0, 'STAY. DOWN!!', 1),
           ('MOM', DONE + .3, DONE + 1.9, 'TWO. Seconds.', 0), ('DAD', COZY, COZY + 1.6, '...Cozy.', 0), ('KID', LIKE, LIKE + 1.6, 'Like THIS.', 0),
           ('MOM', LOOS, LOOS + 1.6, '...I loosened it.', 0)]
SFXW = [(B1, B1 + .6, 'BOING!', 'b1', .1, 84), (B2, B2 + .7, 'BOOOING!!', 'b2', -.08, 100), (FLICK, FLICK + .6, 'FWIP!', 'fwip', .1, 80), (B4, B4 + .7, 'BOING!', 'b4', -.1, 96)]
TAGS = [(-.3, 2.6, 'DEC 27, 2 PM')]
SLOW = .5
SFXW = [(a, b + .5, s_, w, r, z) for a, b, s_, w, r, z in SFXW]
def _syl(s): return max(1, sum(1 for w in s.replace('.', ' ').replace('?', ' ').replace('!', ' ').replace('—', ' ').replace("'", '').split() for _ in range(1 + (len(w) > 5))))
LINES = []
for w_, a, b, s_, sh in BUBBLES:
    k = _syl(s_); d = min(.26, (b - a - .4) / k); LINES.append((w_, max(0, a) + .08, [d] * (k - 1) + [d * 1.6], [1.15 if sh else .85] * k))
def talk(who, t):
    m = 0
    for w, t0, d, o in LINES:
        if w == who:
            q = t0
            for a, b in zip(d, o):
                if q - .03 < t < q + a + .03: m = max(m, b * math.sin(math.pi * clamp((t - q + .03) / (a + .06))) ** .7)
                q += a + .03
    return m
def arc(t, t0, t1, a, b, hgt):
    u = clamp((t - t0) / (t1 - t0)); return lerp(a[0], b[0], u), lerp(a[1], b[1], u) - hgt * math.sin(math.pi * u), u
def blend(a, b, w): return (lerp(a[0], b[0], w), lerp(a[1], b[1], w))
def kf(t, ks):
    if t <= ks[0][0]: return ks[0][1]
    for (a, u), (b, v) in zip(ks, ks[1:]):
        if t < b: return lerp(u, v, ease((t - a) / (b - a)))
    return ks[-1][1]
WHITE = mix('paper', (1, 1, 1), .55); SOFAC = mix('teal', 'paper', .3); RUG = mix('brick', 'paper', .62)

# ============================================================ the tent
def tent_dims(u): return lerp(95, 220, u), lerp(95, 380, u), max(0, lerp(95, 8, clamp(u)))
def tent(c, x, y, u, rot=0., s=1.):
    """the kid's orange pop-up play tent. (x, y) = middle of its bottom edge. u: 0 = folded flat disc, 1 = open dome"""
    a, bt, bb = tent_dims(u); c.save(); c.translate(x, y - bb * s); c.rotate(rot); c.scale(s, s)
    P = []
    for th in np.linspace(0, 2 * math.pi, 40)[:-1]:
        cs, sn = math.cos(th), math.sin(th); P.append((a * math.copysign(abs(cs) ** .85, cs), -(bt if sn > 0 else bb) * sn * (1 + .06 * (sn > 0) * (1 - abs(cs)))))
    inked(c, P, 'orange', 8, k=.35)
    c.save(); smooth(c, P, k=.35); c.clip()
    op = clamp((u - .3) / .3)
    if op > 0:
        for m in (-.55, 0, .55):                                                          # the yellow seams (the hoops inside)
            Q = [(m * a * (1 - v * v) ** .9, -bt * math.sin(v * math.pi / 2)) for v in np.linspace(0, 1, 9)]; c.new_path(); [c.line_to(*q) for q in Q]; stroke(c, 14, 'ink', op); c.new_path(); [c.line_to(*q) for q in Q]; stroke(c, 7, 'yellow', op)
        ell(c, -a * .3, -bt * .62, a * .16, bt * .1, -.5); fill(c, mix('orange', 'paper', .45), .7 * op)     # a soft highlight
    rg = clamp(1 - u * 2.2)
    if rg > 0:                                                                            # folded: the rings of the hoops
        for k in (.78, .55, .32): ell(c, 0, 0, a * k, bt * k); stroke(c, 6, 'ink', .7 * rg); ell(c, 0, 0, a * k - 7, bt * k - 7); stroke(c, 4, 'yellow', .8 * rg)
    c.restore()
    dr = clamp((u - .55) / .3)
    if dr > 0:                                                                            # the door + its rolled flap, a flag on top
        D = [(-a * .3, bb * .2), (-a * .3, -bt * .32), (-a * .16, -bt * .52), (0, -bt * .56), (a * .16, -bt * .52), (a * .3, -bt * .32), (a * .3, bb * .2)]
        smooth(c, D, k=.3); fill(c, mix('navy', 'ink', .35), dr); smooth(c, D, k=.3); stroke(c, 7, 'ink', dr)
        ell(c, 0, -bt * .58, a * .34, 16); fill(c, 'yellow', dr); ell(c, 0, -bt * .58, a * .34, 16); stroke(c, 6, 'ink', dr)
        ln(c, [(0, -bt * 1.02), (0, -bt * 1.02 - 62)], 6, 'ink', dr); poly(c, [(0, -bt * 1.02 - 62), (44, -bt * 1.02 - 48), (0, -bt * 1.02 - 34)]); fill(c, 'yellow', dr); poly(c, [(0, -bt * 1.02 - 62), (44, -bt * 1.02 - 48), (0, -bt * 1.02 - 34)]); stroke(c, 4, 'ink', dr)
    c.restore()

# ============================================================ the painted world (static)
def stairs(c):
    """a staircase climbing out of the picture on the left, white banister with spindles, a garland on the newel post"""
    x0 = -1010; st = 12; rise, run = 66, 50
    P = [(x0, 0)]
    for k in range(st): P += [(x0 - run * k, -rise * (k + 1)), (x0 - run * (k + 1), -rise * (k + 1))]
    P += [(X0 - 40, -rise * (st + 1)), (X0 - 40, 0)]; inked(c, P, mix('brick', 'paper', .5), 7, hard=True)
    for k in range(st): x_ = x0 - run * k; rect(c, x_ - run, -rise * (k + 1), run, 14, mix('brick', 'ink', .15)); ln(c, [(x_, -rise * k), (x_, -rise * (k + 1)), (x_ - run, -rise * (k + 1))], 5)
    inked(c, [(x0 + 30, 40), (x0 + 30 - run * st * 1.05, -rise * st * 1.05 + 40), (x0 + 30 - run * st * 1.05, -rise * st * 1.05 + 160), (x0 + 30, 160)], mix('paper', 'brick', .12), 6, hard=True)
    for k in range(st):
        x_ = x0 - 10 - run * k; y_ = -rise * (k + 1); ln(c, [(x_, y_), (x_, y_ - 300)], 12); ln(c, [(x_, y_), (x_, y_ - 300)], 6, WHITE)
    ln(c, [(x0 + 30, -380), (x0 - run * st, -380 - rise * st)], 26); ln(c, [(x0 + 30, -380), (x0 - run * st, -380 - rise * st)], 16, mix('brick', 'ink', .25))
    box(c, x0 + 6, -420, 52, 430, WHITE, 7); ell(c, x0 + 32, -440, 36, 24); fill(c, mix('brick', 'ink', .25), keep=True); stroke(c, 7)
    for k in range(7): a = -2.4 + .8 * k; ell(c, x0 + 32 + 60 * math.cos(a) * .7, -330 + 40 * math.sin(a), 30, 22); fill(c, mix('teal', 'ink', .25), keep=True); stroke(c, 5)
    for k in range(4): ell(c, x0 + 6 + 18 * k, -320 + 22 * (k % 2), 10, 10); fill(c, ('brick', 'yellow')[k % 2], keep=True); stroke(c, 4)
def window(c):
    x, y, ww, wh = WIN; box(c, x - 30, y - 30, ww + 60, wh + 60, WHITE, 8)
    vgrad(c, x, y, ww, wh, mix(mix('teal', 'paper', .45), (1, 1, 1), .3), mix(mix('yellow', 'paper', .5), (1, 1, 1), .35))
    c.save(); c.rectangle(x, y, ww, wh); c.clip()
    ell(c, x + ww - 110, y + 120, 56, 56); fill(c, mix('yellow', (1, 1, 1), .45)); ell(c, x + ww - 110, y + 120, 92, 92); fill(c, 'yellow', .16)
    smooth(c, [(x - 60, y + wh + 30), (x + 90, y + wh - 230), (x + 330, y + wh - 170), (x + ww + 80, y + wh - 260), (x + ww + 80, y + wh + 30)], k=.6); fill(c, mix('teal', 'paper', .72))
    for px_, q in ((x + 90, 130), (x + 230, 100), (x + 450, 140)): [(poly(c, [(px_ - q * (.42 - .1 * m), y + wh - 170 - q * .55 * m), (px_, y + wh - 170 - q * (.55 * m + .85)), (px_ + q * (.42 - .1 * m), y + wh - 170 - q * .55 * m)]), fill(c, mix('teal', 'ink', .3))) for m in range(3)]
    smooth(c, [(x - 60, y + wh + 30), (x + 160, y + wh - 110), (x + 400, y + wh - 80), (x + ww + 80, y + wh - 120), (x + ww + 80, y + wh + 30)], k=.6); fill(c, (.97, .98, 1))
    fx_ = x + 140; ln(c, [(fx_, y + wh - 70), (fx_, y + wh - 300)], 9)                    # a bird feeder with a red bird
    poly(c, [(fx_ - 50, y + wh - 300), (fx_, y + wh - 340), (fx_ + 50, y + wh - 300)]); fill(c, 'brick', keep=True); stroke(c, 5); box(c, fx_ - 36, y + wh - 300, 72, 50, mix('yellow', 'paper', .3), 5)
    ell(c, fx_ + 58, y + wh - 262, 22, 16); fill(c, 'brick', keep=True); stroke(c, 4); ell(c, fx_ + 72, y + wh - 276, 12, 12); fill(c, 'brick', keep=True); stroke(c, 4); poly(c, [(fx_ + 82, y + wh - 278), (fx_ + 96, y + wh - 274), (fx_ + 82, y + wh - 270)]); fill(c, 'yellow')
    c.restore()
    ln(c, [(x + ww / 2, y), (x + ww / 2, y + wh)], 12); ln(c, [(x + ww / 2, y), (x + ww / 2, y + wh)], 6, WHITE)
    ln(c, [(x, y + wh * .45), (x + ww, y + wh * .45)], 12); ln(c, [(x, y + wh * .45), (x + ww, y + wh * .45)], 6, WHITE); box(c, x - 50, y + wh + 16, ww + 100, 28, WHITE, 7)
    for e in (-1, 1): cx_ = x + ww / 2 + e * (ww / 2 + 60); inked(c, [(cx_ - 55, y - 70), (cx_ + 55, y - 70), (cx_ + 42 + 20 * e, y + wh + 90), (cx_ - 42 + 20 * e, y + wh + 90)], mix('teal', 'paper', .45), 6, k=.3)
    ln(c, [(x - 150, y - 70), (x + ww + 150, y - 70)], 12)
def sofa_back(c):
    x = SOFA; inked(c, [(x - 270, -170), (x - 285, -520), (x - 240, -560), (x + 240, -560), (x + 285, -520), (x + 270, -170)], SOFAC, 8, k=.3)
    for e in (-1, 1): inked(c, [(x + e * 125 - 110, -520), (x + e * 125 + 110, -520), (x + e * 125 + 105, -250), (x + e * 125 - 105, -250)], mix(SOFAC, 'paper', .1), 6, k=.4)
    inked(c, [(x + 40, -430), (x + 170, -450), (x + 185, -330), (x + 55, -320)], 'yellow', 6, k=.4); [ell(c, x + 75 + 32 * i, -390 + 6 * i, 6, 6) or fill(c, 'orange') for i in range(3)]   # a cushion
def sofa_front(c):
    x = SOFA; cl = mix(SOFAC, 'paper', .08)
    inked(c, [(x - 260, -240), (x + 260, -240), (x + 260, -40), (x - 260, -40)], cl, 8, hard=True); ln(c, [(x, -236), (x, -60)], 5, 'ink', .4)
    for e in (-1, 1): inked(c, [(x + e * 290 - 50, -360), (x + e * 290 + 50, -360), (x + e * 290 + 52, -40), (x + e * 290 - 52, -40)], mix(cl, 'ink', .1), 8, k=.25); ell(c, x + e * 290, -360, 52, 22); fill(c, mix(cl, 'paper', .12)); stroke(c, 6)
    for e in (-1, 1): ln(c, [(x + e * 280, -40), (x + e * 280, -10)], 14)
    inked(c, [(x - 220, -120), (x - 120, -132), (x - 80, -70), (x - 200, -60)], mix('yellow', 'paper', .2), 5, k=.4)          # Dad's newspaper, dropped
    for k in range(3): ln(c, [(x - 196 + 6 * k, -110 + 14 * k), (x - 120 + 6 * k, -118 + 14 * k)], 3, 'ink', .5)
def paint_world():
    w, h = int((X1 - X0) * SC), int((620 - TOP + 60) * SC); s = cairo.ImageSurface(cairo.FORMAT_RGB24, w, h); c = cairo.Context(s); c.scale(SC, SC); c.translate(-X0, -(TOP - 60))
    # ---- wall: pale butter with thin teal stripes, white wainscot with a teal rail, paper snowflakes on a string
    vgrad(c, X0, TOP - 60, X1 - X0, SEAM - TOP + 60, mix(mix('yellow', 'paper', .75), (1, 1, 1), .35), mix(mix('yellow', 'paper', .68), 'orange', .05))
    for i in range(int((X1 - X0) / 90) + 1): ln(c, [(X0 + 90 * i, TOP - 60), (X0 + 90 * i, -400)], 6, mix('teal', 'paper', .55), .45)
    rect(c, X0, -400, X1 - X0, 320, mix('paper', (1, 1, 1), .25)); ln(c, [(X0, -400), (X1, -400)], 12); ln(c, [(X0, -404), (X1, -404)], 6, 'teal')
    for x in range(X0 + 30, X1 - 60, 170): box(c, x, -370, 140, 250, mix('paper', 'teal', .06), 4)
    c.new_path(); [c.line_to(X0 + 20 * i, -1500 + 50 * math.sin((i % 30) * math.pi / 30) ** 1.4) for i in range(int((X1 - X0) / 20) + 1)]; stroke(c, 4, 'ink', .7)
    for i in range(int((X1 - X0) / 150)):
        x_ = X0 + 150 * i + 75; yy = -1500 + 50 * math.sin(((x_ - X0) / 20 % 30) * math.pi / 30) ** 1.4 + 40
        for k in range(6): a = k * math.pi / 3; ln(c, [(x_, yy), (x_ + 30 * math.cos(a), yy + 30 * math.sin(a))], 9, 'ink'); ln(c, [(x_, yy), (x_ + 30 * math.cos(a), yy + 30 * math.sin(a))], 4, WHITE)
    stairs(c); window(c)
    for k, (px, py, pw, ph, cl) in enumerate(((420, -1020, 170, 130, 'teal'), (640, -1060, 130, 180, 'orange'), (820, -1000, 120, 100, 'brick'))):   # family pictures over the sofa
        box(c, px - pw / 2 - 14, py - ph / 2 - 14, pw + 28, ph + 28, WHITE, 6); rect(c, px - pw / 2, py - ph / 2, pw, ph, mix(cl, 'paper', .3))
        smooth(c, [(px - pw * .35, py + ph / 2), (px - pw * .1, py - ph * .1), (px + pw * .15, py + ph * .15), (px + pw * .4, py + ph / 2)], k=.5); fill(c, mix(cl, 'ink', .2), .6)
        ell(c, px - pw * .12, py - ph * .1, 13, 13); fill(c, 'skin'); ell(c, px + pw * .15, py - ph * .02, 11, 11); fill(c, 'skin')
    ell(c, -140, -1150, 66, 66); fill(c, 'ink'); ell(c, -140, -1150, 56, 56); fill(c, WHITE); ln(c, [(-140, -1150), (-140, -1196)], 6); ln(c, [(-140, -1150), (-108, -1150)], 6)   # 2 o'clock... ish
    for k in range(12): a = k * math.pi / 6; ell(c, -140 + 46 * math.cos(a), -1150 + 46 * math.sin(a), 3.5, 3.5); fill(c, 'ink')
    sofa_back(c)
    # ---- right: a big plant, a yellow toy chest with the tent's empty round bag, the arch to the kitchen
    box(c, 930, -200, 130, 180, 'brick', 7); [inked(c, [(995, -200), (995 + 160 * math.cos(a), -200 - 330 * math.sin(a) * .9), (995 + 90 * math.cos(a + .25), -200 - 200 * math.sin(a + .25))], mix('teal', 'ink', .2 + .1 * (k % 2)), 6, k=.5) for k, a in enumerate(np.linspace(.5, 2.6, 6))]
    box(c, 1120, -230, 230, 210, mix('yellow', 'paper', .15), 8); rect(c, 1120, -230, 230, 46, 'orange'); box(c, 1120, -230, 230, 46, 'orange', 7); ell(c, 1235, -140, 22, 16); fill(c, 'ink')
    ell(c, 1200, -250, 80, 22, -.15); fill(c, 'orange', keep=True); stroke(c, 6); ln(c, [(1140, -262), (1260, -240)], 4, 'yellow')                 # the empty tent bag
    inked(c, [(1380, -80), (1380, -1000), (1500 + 60, -1000), (1500 + 60, -80)], mix('teal', 'paper', .55), 8, hard=True)
    c.new_path(); c.arc(1470, -1000, 90, math.pi, 1.5 * math.pi); stroke(c, 14); box(c, 1400, -760, 120, 160, mix('yellow', 'paper', .2), 5)
    # ---- floor: pale honey boards, the rose rug with a teal border
    vgrad(c, X0, SEAM, X1 - X0, 700, mix('orange', 'paper', .62), mix('orange', 'paper', .5)); ys = [SEAM + 700 * (k / 10) ** 1.5 for k in range(11)]
    for j in range(10):
        ln(c, [(X0, ys[j]), (X1, ys[j])], 3, 'ink', .24)
        for i in range(-1, 15): x_ = X0 + 230 * i + (j % 3) * 70 - 22 * j; ln(c, [(x_, ys[j]), (x_ - 8, ys[j + 1])], 3, 'ink', .18)
    ln(c, [(X0, SEAM), (X1, SEAM)], 8)
    smooth(c, [(-760, -40), (-250, -62), (260, -40), (330, 60), (-250, 150), (-830, 60)], k=.55); fill(c, 'ink'); smooth(c, [(-750, -32), (-250, -52), (250, -32), (316, 58), (-250, 138), (-816, 58)], k=.55); fill(c, mix('teal', 'paper', .3))
    smooth(c, [(-700, -22), (-250, -40), (200, -22), (262, 52), (-250, 122), (-762, 52)], k=.55); fill(c, RUG)
    for k in range(14): a = k / 14 * 2 * math.pi; ell(c, -250 + 380 * math.cos(a), 45 + 55 * math.sin(a), 12, 7); fill(c, WHITE, .7)
    ell(c, SOFA, -26, 300, 16); fill(c, 'ink', .14)
    for (bx, by, cl) in ((-560, 70, 'yellow'), (120, 100, 'teal')):                                            # a toy block + a ball
        box(c, bx, by - 50, 50, 50, cl, 5) if cl == 'yellow' else (ell(c, bx, by - 26, 26, 26), fill(c, cl, keep=True), stroke(c, 5))
    s.flush(); A = np.ndarray((h, s.get_stride() // 4, 4), np.uint8, s.get_data())[:, :w, :3].astype(np.float32)
    # ---- light: soft winter afternoon through the window, the lamp
    k = 8; gx, gy = np.meshgrid(np.arange(0, w, k) / SC + X0, np.arange(0, h, k) / SC + TOP - 60); L = np.zeros(gx.shape + (3,), np.float32); L[:] = (1.02, 1.01, 1.0)
    def pool(x, y, rx, ry, a, cl): d = np.hypot((gx - x) / rx, (gy - y) / ry); L[:] = L + (np.exp(-d * d * 1.6) * a)[..., None] * np.array(cl[::-1], np.float32)
    pool(-610, -880, 520, 600, .12, (1, .97, .85)); pool(-250, 20, 800, 300, .07, (1, .95, .8)); pool(LAMPX, -740, 360, 480, .06, (1, .88, .6))
    L *= (1 - .07 * np.clip((-1250 - gy) / 450, 0, 1))[..., None]; L *= (1 - .13 * np.exp(-((gy - SEAM) / 30) ** 2))[..., None]
    n = np.random.default_rng(3).normal(0, 1, (h // 3 + 2, w // 3 + 2)).astype(np.float32); n = cv2.resize(cv2.GaussianBlur(n, (0, 0), 1.2), (w, h)) * 6
    A = A * cv2.resize(cv2.GaussianBlur(L, (0, 0), 3), (w, h), interpolation=cv2.INTER_CUBIC) + n[..., None]
    return np.clip(A, 0, 255).astype(np.uint8)
def world():
    f = 'out/world_tent.npy'
    if not os.path.exists(f) or os.path.getmtime(f) < os.path.getmtime(__file__) and not os.environ.get('CHUNK'): np.save(f, paint_world())
    return np.load(f, mmap_mode='r')

# ============================================================ where everybody is
def kid_x(t): return glide(t, [(0, -700), (W3 + .4, -700), (W3 + .65, -830), (W3 + 2.3, -830), (W3 + 2.8, -700), (RUN, -700), (RUN + 1.3, 335), (HAND - .45, 335), (HAND - .05, 270), (T, 270)])
def mom_walk(t): return glide(t, [(0, 0), (SLIP, 0), (B3, 120), (RUN + .5, 120), (RUN + 2.1, 300), (HAND - .6, 300), (HAND - .2, 330), (T, 330)])
WK, WM = Walker(kid_x, T, 118), Walker(mom_walk, T, MOM['cyc'])
def cloud_x(t): return glide(t, [(W3 + .1, -260), (W3 + .9, -450), (W3 + 1.6, -300), (W3 + 2.2, -90), (DONE, -200)])
def mom_hidden(t): return W3 + .15 < t < DONE - .02
def mom_xy(t):
    """feet position"""
    if t < SIT: return glide(t, [(0, -360), (B1, -360), (B1 + .3, -440), (T, -440)]), 0
    if t < SIT + .4: x, y, u = arc(t, SIT, SIT + .4, (-440, 0), (-110, sit_y(SIT + .4)), 260); return x, y
    if t < B2: return -110, sit_y(t)
    if t < LAND2: x, y, u = arc(t, B2, LAND2, (-110, sit_y(B2)), (-400, 0), 520); return x, y
    if t < W3 + .15: return glide(t, [(LAND2, -400), (W3, -400), (W3 + .15, -330)]), 0
    if t < DONE: return cloud_x(t), 0
    if t < B3 + .05: return -200 + mom_walk(t), 0
    if t < B3 + .4: return lerp(-80, -125, ease((t - B3 - .05) / .35)), 0
    return -125 + mom_walk(t) - 120, 0
def mom_x(t): return mom_xy(t)[0]
def sit_y(t):
    """Mom's feet while she sits on the squashed tent"""
    return -tent_dims(tent_u_floor(t))[1] + MOM['leg'] * .55 - 6
def tent_u_floor(t):
    if t < SIT + .3: return 1.0
    if t < B2: return lerp(1.0, .22, ease((t - SIT - .3) / .45)) + .03 * math.sin(t * 23) * (t > SIT + .8)
    return .22
L_, R_, F_ = dict(yaw=-.75, px=-1), dict(yaw=.75, px=1), dict(yaw=0, px=0)
HIPS = dict(lx=-95, ly=50, rx=95, ry=50, lg=1, rg=1)
MK = Track({**BASE, **R_, 'crouch': .3, 'lean': .3, 'open': .9, 'ms': .7, 'mw': .38, 'brow': .3, 'bh': .4, 'py': .3, 'lx': 40, 'ly': 110, 'rx': 110, 'ry': 120, 'lg': .4, 'rg': .4}, [
    (F1, dict(lean=.38, crouch=.36, lx=50, ly=150, rx=80, ry=70, brow=-.6, ms=-.2, open=.7, py=.5), .25), (F1 + .55, dict(lx=95, ly=70, rx=45, ry=150), .25),
    (B1, dict(lean=-.5, crouch=.62, open=1.5, mo=.3, ms=-.5, brow=.9, bh=1, lx=-100, ly=-150, rx=60, ry=-180, lg=.2, rg=.2, py=-.5), .12),
    (B1 + .8, dict(lean=-.1, open=1.2, mo=0, lx=-60, ly=100, rx=60, ry=100, lg=.55, rg=.55, brow=.4, py=0), .3),
    (UP1, dict(crouch=0, lean=0, open=.85, brow=-.7, bh=0, ms=-.3, mw=.3, lx=-70, ly=80, rx=70, ry=80, py=0), .3),
    (SIT, dict(crouch=.2, lean=.1, lx=-80, ly=-120, rx=80, ry=-120, open=1.1, brow=-.3), .15),
    (SIT + .4, dict(crouch=.45, lean=.05, lx=-150, ly=10, rx=150, ry=0, lg=.6, rg=.6, open=.6, ms=1, mw=.45, brow=.4, bh=.5, py=.1), .2),
    (B2, dict(lean=-.3, crouch=.1, open=1.5, mo=.35, ms=-.5, brow=1, bh=1, lx=-120, ly=-210, rx=120, ry=-200, lg=.2, rg=.2, py=-.6), .1),
    (LAND2, dict(crouch=.65, lean=-.15, open=1.3, mo=.1, lx=-90, ly=60, rx=90, ry=60, py=.3), .12),
    (LAND2 + .6, dict(crouch=0, lean=0, open=.75, mo=0, brow=-.9, bh=0, ms=-.4, mw=.3, lx=-70, ly=80, rx=70, ry=80, py=.2), .3),
    (W3, dict(crouch=.3, lean=.35, lx=-150, ly=40, rx=-60, ry=40, open=1.1, brow=-1), .12),
    (DONE, dict(**F_, crouch=0, lean=0, lx=-60, ly=-330, rx=60, ry=-330, lg=.3, rg=.3, open=.5, ms=1, mw=.45, brow=.5, bh=.5, py=-.3), .2),
    (SLIP, dict(**R_, lx=55, ly=-20, rx=120, ry=-25, open=.9, ms=.7, py=0), .3),
    (B3, dict(lean=-.25, open=1.5, mo=.3, ms=-.5, brow=1, bh=1, lx=-40, ly=-190, rx=100, ry=-200, lg=.2, rg=.2, py=-.4), .12),
    (B3 + .9, dict(mo=.1, py=.2, open=1.3), .3),
    (RUN, dict(lean=0, lx=-70, ly=80, rx=70, ry=80, lg=.55, rg=.55, open=.95, mo=0, ms=-.2, brow=.2, bh=.2, py=0), .35),
    (FLICK, dict(open=1.3, brow=.9, bh=.9, py=-.1, ms=-.3), .2), (FLICK + .9, dict(open=.5, brow=-.6, bh=0, ms=-.3, py=0), .35),
    (LOOS, dict(**HIPS, open=.45, brow=-.4, ms=.1, mw=.3), .3),
    (HAND - .2, dict(rx=150, ry=-50, rg=.5, lx=-60, ly=80, lg=.55, open=.8, ms=.5), .25), (HAND + .3, dict(lx=40, ly=-35, rx=110, ry=-35, lg=.4, rg=.4, ms=.9, mw=.42, open=.6, brow=.4), .25),
    (B4, dict(lean=-.22, open=1.5, mo=.3, ms=-.5, brow=1, bh=1, lx=-90, ly=-170, rx=90, ry=-190, lg=.2, rg=.2, py=-.4), .1)])
KK = Track({**BASE, **R_, 'py': .2, 'open': 1, 'ms': .8, 'mw': .4, 'brow': .2, 'bh': .3, 'lx': -60, 'ly': 70, 'rx': 70, 'ry': 60, 'lg': .55, 'rg': .7}, [
    (B1 + .15, dict(open=.6, ms=1, mw=.45, mo=.35, lean=.08, lx=-40, ly=20, rx=40, ry=20), .25), (B1 + 1.3, dict(mo=0, open=1, ms=.7, lean=0, lx=-60, ly=70, rx=70, ry=60), .3),
    (B2 + .1, dict(open=1.35, brow=.9, bh=1, py=-.6, ms=-.2), .15), (LAND2 + .2, dict(open=.6, ms=1, mw=.45, mo=.35, lean=.08, lx=-40, ly=20, rx=40, ry=20, py=.1), .25),
    (W3 + .4, dict(mo=.2, open=1.35, brow=.9, bh=1, lx=-60, ly=-110, rx=60, ry=-110, lean=-.06), .15), (W3 + 2.3, dict(mo=0, open=1.1, lx=-60, ly=70, rx=70, ry=60, lean=0, ms=.4), .3),
    (DONE + .2, dict(lx=20, ly=-20, rx=50, ry=-20, ms=1, open=.75, brow=.4), .2), (DONE + 1.6, dict(lx=-60, ly=70, rx=70, ry=60, ms=.6), .3),
    (B3 + .05, dict(open=1.4, brow=1, bh=1, py=-.4, ms=-.4, mo=.2), .15), (B3 + 1.4, dict(mo=0, open=1.1, py=0, brow=.6), .3),
    (RUN - .3, dict(open=.8, brow=-.5, bh=0, ms=.5, mw=.38), .2), (RUN, dict(lean=.12), .2), (RUN + 1.3, dict(lean=0), .25),
    (GRAB - .1, dict(lx=40, ly=-175, rx=90, ry=-185, lg=.5, rg=.5, open=1, ms=.5, py=-.3), .2),
    (FLICK, dict(lx=80, ly=-160, rx=30, ry=-190), .12), (FLICK + .4, dict(**L_, lx=-120, ly=-150, rx=-80, ry=-160, ms=1, mw=.45, open=.55, brow=.4, bh=.5, py=0), .25),
    (HAND - .3, dict(lx=-160, ly=-70, rx=-120, ry=-75, open=.8, ms=.8), .25), (HAND + .3, dict(lx=-60, ly=70, rx=70, ry=60, lg=.55, rg=.7), .3),
    (B4 + .05, dict(open=1.35, brow=.9, bh=1, py=-.3, ms=-.2), .15), (B4 + .6, dict(open=.6, ms=1, mw=.45, mo=.35, lx=-40, ly=20, rx=40, ry=20, brow=.3), .25)])
DK = Track({**BASE, 'yaw': -.25, 'px': -.3, 'crouch': .4, 'lean': -.1, 'open': .08, 'ms': .2, 'mw': .3, 'mo': .12, 'brow': .2, 'bh': .1, 'py': .3, 'tilt': .22, 'lx': -60, 'ly': 95, 'rx': 70, 'ry': 95, 'lg': .6, 'rg': .6}, [
    (GRAB + .15, dict(open=.35, mo=0, tilt=0, ms=.3, brow=-.2), .3), (FLICK + .1, dict(open=1.05, yaw=-.6, px=-1, brow=.5, bh=.5, ms=-.1), .3),
    (LOOS, dict(open=.7, ms=.5, brow=.2, py=.1), .3), (B4 + .05, dict(open=1.3, brow=.9, bh=1, mo=.3, ms=-.3, py=0), .15), (B4 + .7, dict(open=.5, mo=0, ms=1, mw=.45, brow=.4, bh=.4, py=.2), .3)])
def fin(P, who, t, W_, sw=1.0):
    ft, w, bob, sg, v = W_(t) if W_ else ([(0, 0), (0, 0)], 0, 0, 0, 0); p = dict(P); p['mo'] = max(p['mo'], talk(who, t) * .62); p['dy'] += (6 * bob - 3 * w) * (1 if who != 'KID' else .8); p['lean'] += .00012 * v * (1 - .3 * w); p['sq'] += .007 * math.sin(t * 2.3 + ord(who[0])) * (1 - w)
    if sw and p['ly'] > 45: p['lx'] += 46 * sg * sw; p['ly'] -= 10 * abs(sg) * sw
    if sw and p['ry'] > 45: p['rx'] -= 46 * sg * sw; p['ry'] -= 10 * abs(sg) * sw
    o = {'MOM': 0, 'KID': 1.3, 'DAD': 2.2}[who]; b = (t + o) % 2.9
    if b < .13 and .5 < p['open'] < 1.3: p['open'] *= abs(b / .065 - 1)
    return p, ft
def kid_p(t):
    p, ft = fin(KK(t), 'KID', t, WK, 1.0)
    for a in (B1 + .2, LAND2 + .3, B4 + .6):
        if a < t < a + 1.1: p['dy'] -= 6 * abs(math.sin((t - a) * 9)); p['lean'] += .03 * math.sin((t - a) * 9)      # giggling
    if DONE + .3 < t < DONE + 1.5: q = abs(math.sin((t - DONE) * 11)); p['lx'] -= 30 * q; p['rx'] += 20 * q                # clap clap
    return p, ft
def mom_p(t):
    p, ft = fin(MK(t), 'MOM', t, WM if t > SLIP - .2 else None, 1.0 if t > SLIP - .2 else 0)
    if SIT + .7 < t < B2: p['dy'] += 5 * math.sin(t * 23); p['lean'] += .03 * math.sin(t * 5)                                 # bouncing on the squashed tent
    if F1 < t < B1: p['sq'] -= .03 * abs(math.sin((t - F1) * 8)); p['dy'] += 5 * abs(math.sin((t - F1) * 8))                  # straining
    if SLIP < t < B3: p['open'] = min(p['open'], .95)
    return p, ft
def dad_p(t):
    p, ft = fin(DK(t), 'DAD', t, None, 0)
    if t < GRAB: s_ = math.sin(t * 2.1); p['sq'] += .02 * s_; p['dy'] -= 3 * s_; p['mo'] = .1 + .08 * max(0, s_)              # snoring
    return p, ft
def lag(ch, pf, xf, t, yf=lambda t: 0):
    a = geom(ch, pf(t)[0], xf(t), yf(t))['head']; b = geom(ch, pf(t - .07)[0], xf(t - .07), yf(t - .07))['head']; return (b[0] - a[0]) / 110, (b[1] - a[1]) / 110
def mom_y(t): return mom_xy(t)[1]
def dhead(t): return geom(DAD, dad_p(t)[0], DADX, DADY)['head']
def mhead(t):
    if mom_hidden(t): return cloud_x(t), -430
    return geom(MOM, mom_p(t)[0], *mom_xy(t))['head']
def khead(t): return geom(KID, kid_p(t)[0], kid_x(t), 0)['head']
def mhands(t): return hands_world(MOM, mom_p(t)[0], *mom_xy(t))
def khands(t): return hands_world(KID, kid_p(t)[0], kid_x(t), 0)

# ============================================================ the tent's path, the lamp, the shade
def held(hh, u, up=0):
    """bottom-middle of the tent when its middle is held between two hands (up: held by its lower edge)"""
    m = ((hh[0][0] + hh[1][0]) / 2, (hh[0][1] + hh[1][1]) / 2); a, bt, bb = tent_dims(u); return m[0], m[1] + (bb if u < .5 else bt * .35) - up
LAMPTOP = (LAMPX, -790)
def cover_pt(): return DADX, -140
def tent_at(t):
    """dict(x, y, u, rot, s, layer) or None (inside the fight cloud). layer: pre (behind Mom + kid) | mid (in front of Mom) | top"""
    if t < F1: return dict(x=TENT0, y=0, u=.8 + .03 * math.sin(t * 6), rot=0, s=1, layer='pre')
    if t < B1: return dict(x=TENT0, y=0, u=lerp(.8, .2, ease((t - F1) / (B1 - F1 - .1))), rot=.12 * math.sin((t - F1) * 9) * (t - F1), s=1, layer='pre')
    if t < SIT + .3:
        s_ = t - B1; u = .2 + .8 * spring(s_, .35, .45); hop = 90 * math.sin(math.pi * clamp(s_ / .4)); x = lerp(TENT0, -110, clamp(s_ / .4))
        return dict(x=x, y=-hop, u=u, rot=.25 * math.sin(s_ * 14) * math.exp(-s_ * 4), s=1, layer='pre')
    if t < B2: return dict(x=-110, y=0, u=tent_u_floor(t), rot=0, s=1, layer='pre')
    if t < W3 + .15:
        s_ = t - B2; u = .22 + .78 * spring(s_, .3, .4); hop = 70 * math.sin(math.pi * clamp(s_ / .35)); return dict(x=-110, y=-hop, u=u, rot=.2 * math.sin(s_ * 12) * math.exp(-s_ * 4), s=1, layer='pre')
    if t < DONE: return None
    if t < B3:
        hh = mhands(t); jit = .1 * math.sin(t * 40) * clamp((t - SLIP) / .5) if t > SLIP else 0; x, y = held(hh, 0); return dict(x=x, y=y, u=.02 * clamp((t - SLIP) / .5) * (1 + math.sin(t * 30)), rot=jit, s=1, layer='mid' if t < SLIP + .2 else 'top')
    if t < LAMP:
        s0 = held(mhands(B3), 0); s0 = (s0[0] + 60, s0[1] - 40); x, y, u = arc(t, B3, LAMP, s0, (LAMPTOP[0] - 40, LAMPTOP[1] + 60), 220); uu = spring(t - B3, .25, .45)
        return dict(x=x, y=y, u=uu, rot=-.9 * u, s=1, layer='top')
    if t < COVER:
        x, y, u = arc(t, LAMP, COVER, (LAMPTOP[0] - 40, LAMPTOP[1] + 60), cover_pt(), 230); return dict(x=x, y=y, u=1, rot=-.9 + (2 * math.pi + .9) * ease(u), s=1.12, layer='top')
    if t < GRAB:
        s_ = t - COVER; sq = 1 - .12 * math.exp(-s_ * 6) * math.cos(s_ * 20); wig = .04 * math.sin(t * 9) * (COZY < t < COZY + 1.6)
        return dict(x=DADX, y=-140, u=1, rot=wig, s=1.12 * sq, layer='pre')
    kh = khands(t)
    if t < FLICK:
        w = ease((t - GRAB) / .3); hx = ((kh[0][0] + kh[1][0]) / 2 + 70, (kh[0][1] + kh[1][1]) / 2 + 120); p = blend(cover_pt(), hx, w); return dict(x=p[0], y=p[1], u=1, rot=-.1 * w, s=lerp(1.12, 1, w), layer='pre')
    if t < HAND:
        w = clamp((t - FLICK) / .32); u = 1 - ease(w); hx = ((kh[0][0] + kh[1][0]) / 2 + 70 * (1 - w), (kh[0][1] + kh[1][1]) / 2 + 120 * (1 - w)); x, y = hx[0], hx[1] + (tent_dims(u)[2] if w >= 1 else 0)
        if w >= 1: x, y = held(kh, 0, 75 * ease(clamp((t - FLICK - .3) / .25)))
        return dict(x=x, y=y, u=u, rot=-.1 + 2 * math.pi * ease(w), s=1, layer='mid')
    mh = mhands(t)
    if t < B4:
        w = clamp((t - HAND) / .3); a_ = held(kh, 0, 75) if w < 1 else held(mh, 0); b_ = held(mh, 0); p = blend(a_, b_, ease(w)); return dict(x=p[0], y=p[1], u=0, rot=0, s=1, layer='mid')
    s_ = t - B4; u = spring(s_, .25, .45); hd = mhead(t); x = hd[0] + 10; y = lerp(held(mh, 0)[1], hd[1] + 260, ease(clamp(s_ / .2)))
    return dict(x=x, y=y, u=u, rot=.15 * math.sin(s_ * 12) * math.exp(-s_ * 3), s=1.05, layer='mid')
def lamp_tilt(t): return .2 * math.exp(-(t - LAMP) * 2.4) * math.sin((t - LAMP) * 11) if t > LAMP else 0
def draw_lamp(c, t):
    a = lamp_tilt(t); c.save(); c.translate(LAMPX, -16); c.rotate(a)
    box(c, -55, -14, 110, 28, 'ink', 4); ln(c, [(0, -10), (0, -700)], 12); ln(c, [(0, -10), (0, -700)], 5, mix('teal', 'ink', .3))
    if t < LAMP: inked(c, [(-90, -680), (90, -680), (60, -820), (-60, -820)], 'yellow', 7, hard=True); ln(c, [(-86, -700), (86, -700)], 5, 'orange')
    else: ell(c, 0, -722, 26, 30); fill(c, mix('yellow', (1, 1, 1), .5), keep=True); stroke(c, 6); c.new_path(); c.arc(0, -722, 46, math.pi, 2 * math.pi); stroke(c, 5)
    c.restore()
def shade_shape(c, R=None):
    inked(c, [(-90, 0), (90, 0), (60, -140), (-60, -140)], 'yellow', 7, hard=True); ln(c, [(-86, -20), (86, -20)], 5, 'orange')
def shade_at(t):
    """the flying shade: (x, y, rot) of its bottom middle, or None"""
    if not LAMP <= t < SHADE: return None
    hd = dhead(SHADE); x, y, u = arc(t, LAMP, SHADE, (LAMPTOP[0], LAMPTOP[1] + 110), (hd[0], hd[1] - DAD['R'] * .55), 260); return x, y, -2.5 * u + (2.5 + .25) * u * u
def dad_hat(t):
    if t < SHADE: return None
    def h(c, R): c.save(); c.translate(0, -R * .55); c.rotate(.25); c.scale(.82, .82); shade_shape(c); c.restore()
    return h

# ============================================================ the fight cloud
def draw_cloud(c, t):
    x = cloud_x(t); y = -230; g = min(1, (t - W3 - .1) / .15, (DONE - t) / .18); g = max(0, g)
    if g <= 0: return
    for k in range(11):
        r = random.Random(k); a = k / 11 * 2 * math.pi + t * 2.2 * (1 if k % 2 else -1) * .3; R_ = (95 + 40 * r.random()) * g; d = 140 * g * (1 + .12 * math.sin(t * 9 + k))
        ell(c, x + d * 1.25 * math.cos(a), y + d * .85 * math.sin(a), R_ + 8, R_ + 8); fill(c, 'ink')
    for k in range(11):
        r = random.Random(k); a = k / 11 * 2 * math.pi + t * 2.2 * (1 if k % 2 else -1) * .3; R_ = (95 + 40 * r.random()) * g; d = 140 * g * (1 + .12 * math.sin(t * 9 + k))
        ell(c, x + d * 1.25 * math.cos(a), y + d * .85 * math.sin(a), R_, R_); fill(c, WHITE if k % 3 else mix('paper', 'yellow', .25))
    ell(c, x, y, 150 * g, 120 * g); fill(c, WHITE)
    ph = int(t * 7)                                                                         # bits sticking out of the cloud
    for j in range(3):
        r = random.Random(ph * 3 + j); a = r.uniform(0, 2 * math.pi); px, py = x + 230 * g * math.cos(a), y + 170 * g * math.sin(a); kind = (ph + j) % 4
        c.save(); c.translate(px, py); c.rotate(a + math.pi / 2)
        if kind == 0: inked(c, [(-60, 0), (60, 0), (40, -70), (-40, -70)], 'orange', 6, k=.4); ln(c, [(-30, -5), (0, -65)], 5, 'yellow')          # a piece of tent
        elif kind == 1: tube(c, [(0, 40), (0, -30)], 30, 'brick', 6); ell(c, 0, -52, 22, 20); fill(c, 'skin', keep=True); stroke(c, 5)              # Mom's arm
        elif kind == 2: inked(c, [(-26, 0), (30, 0), (36, -16), (10, -26), (-24, -24)], 'yellow', 6)                                                # Mom's shoe
        else: star5_(c, 0, 0, 34, 'ink'); star5_(c, 0, 0, 24, 'yellow')
        c.restore()

# ============================================================ camera
CAMX = [(0, -390), (B1, -380), (SIT, -300), (B2, -300), (LAND2, -330), (W3, -330), (W3 + .9, -400), (W3 + 1.8, -300), (DONE, -260), (SLIP, -230), (B3, -170), (LAMP, 70), (COVER, 200), (COVER + 1.0, 225),
        (COZY + 1.1, 240), (RUN, 60), (RUN + 1.3, 330), (FLICK, 360), (LIKE + 1.6, 330), (LOOS, 260), (HAND, 230), (B4 + .3, 200), (T, 200)]
CAMZ = [(0, 1.12), (B1, 1.12), (SIT, 1.08), (B2, .98), (LAND2, 1.0), (W3, 1.06), (DONE, 1.12), (SLIP, 1.1), (B3, 1.02), (LAMP, .93), (COVER, .92), (COVER + 1.0, .96), (COZY + 1.1, .98),
        (RUN, .92), (RUN + 1.3, 1.0), (FLICK, 1.08), (LIKE + 1.6, 1.06), (LOOS, 1.02), (HAND, 1.02), (B4 + .3, .98), (T, 1.02)]
HITS = ((B1, .06), (B2, .12), (LAMP, .1), (COVER, .12), (B4, .1))
ZOOM = .96
def camera(t):
    z = spline(t, CAMZ) * ZOOM; q = sum(a * math.exp(-(t - t0) * 7) for t0, a in HITS if t >= t0); z *= 1 + .014 * q; y = -540 / z
    cx = clamp(spline(t, CAMX) + 5 * math.sin(t * .7), X0 + 545 / z, X1 - 545 / z)
    return Cam(cx, y, z, 3 * q * math.sin(t * 53), 3 * q * math.sin(t * 44 + 1))

# ============================================================ live parts of the set
def window_snow(c, t):
    x, y, ww, wh = WIN; c.save(); c.rectangle(x, y, ww, wh); c.clip()
    for k in range(14): r = random.Random(k + 3); px = x + (r.uniform(0, ww) + 25 * math.sin(t * .8 + k)) % ww; py = y + (r.uniform(0, wh) + t * (30 + 25 * r.random())) % wh; ell(c, px, py, 5, 5); fill(c, (1, 1, 1), .95)
    c.restore()
def fx(c, t):
    def rays(t0, x, y, r0, r1, n=9, cl='yellow', d=.32, a0=-2.9, a1=-.24):
        u = (t - t0) / d
        if 0 < u < 1:
            for k in range(n): a = lerp(a0, a1, k / (n - 1)); p0 = lerp(r0, r1, ease(u)); p1 = lerp(r0, r1, ease(min(1, u * 1.7))) + 10; [ln(c, [(x + p0 * math.cos(a), y + p0 * math.sin(a)), (x + p1 * math.cos(a), y + p1 * math.sin(a))], w * (1 - u * .6), q) for w, q in ((15, 'ink'), (8, cl))]
    def dust(t0, x, y, n=8, s=1, d=.55, cl='paper'):
        u = (t - t0) / d
        if 0 < u < 1:
            for k in range(n): r = random.Random(k + int(t0 * 10)); a = -math.pi * r.random(); q = 110 * s * (1 - (1 - u) ** 2) * r.uniform(.5, 1.2); R = 26 * s * r.uniform(.5, 1) * (1 - u); ell(c, x + q * 1.6 * math.cos(a), y + q * .5 * math.sin(a), R + 3, R + 3); fill(c, 'ink', .6 * (1 - u)); ell(c, x + q * 1.6 * math.cos(a), y + q * .5 * math.sin(a), R, R); fill(c, cl, .9)
    rays(B1, TENT0, -330, 120, 210, 11, 'yellow', .4, -3.1, -.05); rays(B2, -110, -300, 130, 230, 11, 'yellow', .4, -3.1, -.05); rays(LAMP, *LAMPTOP, 50, 120, 9, 'paper', .35)
    rays(FLICK + .25, *held(khands(FLICK + .4), 0), 60, 130, 9, 'yellow', .35, -3.1, 3.1); rays(B4, mhead(B4)[0], mhead(B4)[1] - 120, 110, 200, 11, 'yellow', .4, -3.1, -.05)
    k = khead(t); rays(B3 + .05, k[0], k[1] - 40, 80, 130, 7, 'paper', .35)
    dust(B1 + .12, -440, 10, 8, .8); dust(LAND2, -400, 10, 10, .9); dust(W3 + .15, -280, 10, 9, 1); dust(DONE - .05, -200, 10, 10, 1); dust(COVER, DADX, -130, 8, .8)
    if t < COVER:                                                                          # Dad snoring
        d = dhead(t)
        for j in range(3):
            u = ((t * .5 + j / 3) % 1); a_ = math.sin(math.pi * u); x, y = d[0] + 70 + 90 * u, d[1] - 110 - 170 * u; s = 22 + 18 * u
            c.save(); c.translate(x, y); c.rotate(-.2); c.select_font_face('Anton'); c.set_font_size(s * 2); c.move_to(-s * .5, s * .7); c.text_path('z'); c.set_source_rgba(*C['ink'], a_); c.set_line_width(8); c.stroke_preserve(); c.set_source_rgba(*C['paper'], a_); c.fill(); c.restore()
    if SLIP < t < B3:                                                                      # the disc twitches
        x, y = held(mhands(t), 0); u = (t - SLIP) / (B3 - SLIP)
        for e in (-1, 1): ln(c, [(x + e * 115, y - 130), (x + e * 150, y - 150)], 6, 'ink', u); ln(c, [(x + e * 120, y - 90), (x + e * 160, y - 90)], 6, 'ink', u)

# ============================================================ frame
BG = None
def render_t(t):
    global BG
    if BG is None: BG = world()
    cam = camera(t); z = cam.z; x0, y0 = cam.cx - (W / 2 + cam.sx) / z, cam.cy - (H / 2 + cam.sy) / z; k = SC / z; M_ = np.float32([[k, 0, (x0 - X0) * SC], [0, k, (y0 - TOP + 60) * SC]]); out = cv2.warpAffine(BG, M_, (W, H), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE).astype(np.float32); vis = lambda a, b: b > cam.cx - 620 / z and a < cam.cx + 620 / z
    def lay(fn, a, b, c_, d, **kw):
        if vis(a, c_): L = Layer(cam, a, b, c_, d); fn(L.c); L.paint(out, **kw)
    prop = dict(rim=.24, shade=.2, lit=1.0)
    lay(lambda c: window_snow(c, t), WIN[0], WIN[1], WIN[0] + WIN[2], WIN[1] + WIN[3], rim=0, shade=0, lit=1)
    glow(out, cam, WIN[0] + WIN[2] - 110, WIN[1] + 120, 160, 'yellow', .18)
    lt = LAMPTOP if t < LAMP else (LAMPX, -738); glow(out, cam, lt[0], lt[1], 230 if t < LAMP else 170, 'yellow', .16 if t < LAMP else .2)
    tn = tent_at(t)
    def draw_tent(layer):
        if tn and tn['layer'] == layer:
            if tn['y'] > -40 and layer == 'pre': soft_shadow(out, cam, tn['x'], 8, 230 * tn['s'] * (.6 + .4 * tn['u']), 18, .25)
            lay(lambda c: tent(c, tn['x'], tn['y'], tn['u'], tn['rot'], tn['s']), tn['x'] - 340, tn['y'] - 620, tn['x'] + 340, tn['y'] + 260, **prop)
    # ---- Dad on the sofa, the lamp
    dp_, _ = dad_p(t)
    lay(lambda c: draw_char(c, DAD, dp_, DADX, DADY, None, lag(DAD, dad_p, lambda t_: DADX, t, lambda t_: DADY), hat=dad_hat(t)), DADX - 460, -1000, DADX + 460, 60, **prop)
    lay(sofa_front, SOFA - 380, -420, SOFA + 380, 0, **prop)
    soft_shadow(out, cam, LAMPX, -6, 70, 10, .3); lay(lambda c: draw_lamp(c, t), LAMPX - 260, -900, LAMPX + 260, 20, **prop)
    sh_ = shade_at(t)
    if sh_: lay(lambda c: (c.save(), c.translate(sh_[0], sh_[1]), c.rotate(sh_[2]), c.scale(.82, .82), shade_shape(c), c.restore()), sh_[0] - 160, sh_[1] - 160, sh_[0] + 160, sh_[1] + 160, **prop)
    draw_tent('pre')
    # ---- Mom
    if not mom_hidden(t):
        mp, mf = mom_p(t); mx, my = mom_xy(t)
        if my > -20: soft_shadow(out, cam, mx, 6, 100, 18, .3)
        lay(lambda c: draw_char(c, MOM, mp, mx, my, mf, lag(MOM, mom_p, mom_x, t, mom_y), back=DONE <= t < SLIP), mx - 480, my - 1100, mx + 480, my + 140, **prop)
    draw_tent('mid')
    # ---- the kid
    kp, kf_ = kid_p(t); kx = kid_x(t); soft_shadow(out, cam, kx + 10, 6, 80, 18, .35)
    lay(lambda c: draw_char(c, KID, kp, kx, 0, kf_, lag(KID, kid_p, kid_x, t)), kx - 400, -800, kx + 420, 140, **prop)
    if mom_hidden(t) or W3 + .1 < t < DONE: cx_ = cloud_x(t); lay(lambda c: draw_cloud(c, t), cx_ - 480, -620, cx_ + 480, 200, **prop)
    draw_tent('top')
    L = Layer(cam, cam.cx - 700, cam.cy - 1100, cam.cx + 700, cam.cy + 1100); fx(L.c, t); L.paint(out, rim=0, shade=0)
    return np.clip(out, 0, 255)

# ============================================================ comic words
def comic_words(c, t):
    cam = camera(t); hf = dict(KID=(khead, KID), MOM=(mhead, MOM), DAD=(dhead, DAD))
    for a, b, s in TAGS:
        if a <= t < b: tag(c, s, (t - a) * SLOW, (b - a) * SLOW)
    for a, b, s, who, rot, size in SFXW:
        if a <= t < b:
            if who == 'b1': x, y = cam.px(TENT0 + 120, -560)
            elif who == 'b2': x, y = cam.px(-60, -620)
            elif who == 'fwip': p = held(khands(FLICK + .4), 0); x, y = cam.px(p[0] - 180, p[1] - 330)
            else: h = mhead(B4); x, y = cam.px(h[0] + 120, h[1] - 440)
            sfx_word(c, x, y, s, (t - a) * SLOW, (b - a) * SLOW, rot, size)
    for who, a, b, s, shout in BUBBLES:
        if a <= t < b:
            f, ch = hf[who]; h = f(t); up = ch['R'] * 1.25 + (140 if who == 'DAD' and COVER < t < GRAB else 0); x, y = cam.px(h[0], h[1] - up)
            bubble(c, x, y, s, (t - a) * SLOW, (b - a) * SLOW, shout)
VIG = None; GR = None
def blur_amt(t):
    if B1 - .05 < t < B1 + .4 or B2 - .05 < t < LAND2 + .1 or B3 - .05 < t < COVER + .1 or B4 - .05 < t < B4 + .4 or SIT < t < SIT + .4: return 5
    if W3 + .1 < t < DONE or RUN < t < RUN + 1.3 or FLICK - .05 < t < FLICK + .4: return 3
    return 1
def render(f, subs=True):
    global VIG, GR
    t = f / FPS / SLOWF; n = blur_amt(t); A = render_t(t) if n == 1 else sum(render_t(max(0, t + (i / (n - 1) - .5) * .5 / FPS / SLOWF)) for i in range(n)) / n
    if VIG is None: X, Y = np.meshgrid(np.linspace(-1, 1, W), np.linspace(-1, 1, H)); VIG = (1 - .15 * np.clip(np.hypot(X * .85, Y * .95) - .5, 0, 1) ** 1.3)[..., None].astype(np.float32); GR = np.random.default_rng(5).normal(0, 2.4, (H + 60, W + 60, 1)).astype(np.float32)
    b = cv2.resize(A, (W // 4, H // 4), interpolation=cv2.INTER_AREA); b = cv2.GaussianBlur(np.clip(b - 170, 0, 85).astype(np.float32), (0, 0), 9); A = A + cv2.resize(b, (W, H)) * .35
    x = A / 255; x = np.clip(x, 0, 1) ** .86; x = x * .95 + .035; mu_ = x.mean(2, keepdims=True); x = mu_ + (x - mu_) * 1.3; x = x * (1 + .06 * (x - .4))
    x[..., 0] *= .98; x[..., 2] = x[..., 2] * 1.02 + .004; r = random.Random(f // 2); q, p = r.randrange(60), r.randrange(60); A = np.clip(x * 255 * VIG + GR[q:q + H, p:p + W], 0, 255).astype(np.uint8)
    out = np.dstack([A, np.full((H, W, 1), 255, np.uint8)]).copy(); s = cairo.ImageSurface.create_for_data(out, cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
    if subs: comic_words(c, t)
    s.flush(); return out
if __name__ == '__main__':
    m = sys.argv[1]
    if m == 'test': [cv2.imwrite(f'out/t{float(f):05.2f}.png', render(int(round(float(f) * FPS * SLOWF)))[..., :3]) for f in sys.argv[2:]]
    elif m == 'chunk':
        p = subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgra -s 1080x1920 -r {FPS} -i - -c:v libx264 -preset veryfast -crf 17 -pix_fmt yuv420p {sys.argv[2]}'.split(), stdin=subprocess.PIPE); [p.stdin.write(render(f).tobytes()) for f in range(int(sys.argv[3]), int(sys.argv[4]))]; p.stdin.close(); p.wait()
    else:
        world(); n = 8; st = -(-N // n); jobs = [(i, i * st, min(N, (i + 1) * st)) for i in range(n)]; run = []; env = dict(os.environ, CHUNK='1', OMP_NUM_THREADS='1')
        for i, a, b in jobs:
            while sum(q.poll() is None for q in run) >= (os.cpu_count() or 2): __import__('time').sleep(.5)
            run.append(subprocess.Popen([sys.executable, __file__, 'chunk', f'out/_c{i}.mp4', str(a), str(b)], env=env))
        assert all(q.wait() == 0 for q in run); open('out/_c.txt', 'w').writelines(f"file '_c{i}.mp4'\n" for i in range(n)); subprocess.run('ffmpeg -v error -y -f concat -safe 0 -i out/_c.txt -c copy out/_silent_tent.mp4'.split(), check=True)
