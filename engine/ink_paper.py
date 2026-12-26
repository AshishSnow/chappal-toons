"""INK 3: "SPOTLESS." (wrapping_paper). Dec 26, 9 AM: Dad stands knee-deep in a mountain of torn wrapping paper, hands on hips:
"5 MINUTES. Tops." Three armfuls fly into a big trash bag, he pushes it down - SCRUNCH! - it springs back - BOING! - he bear-hugs it,
ties the knot: "SPOTLESS." Mom, from her armchair, with her cocoa: "Where's the gift card?" He rips the bag open - FWOOMP!! - the
paper explodes over the WHOLE room, one ball lands in Mom's cocoa - PLOP! He digs, throwing paper over his shoulder... the kid holds up
the card he had all along: "This one?" He hands it over, it slips out of Dad's fingers into the paper sea. Mom: "5 minutes. Tops."
Dad dives in head first.
One take. Front door + coat hooks (-1400..-950) | snowy window (-860..-340) | the rug + the paper mountain, the kid, Dad, the bag (-700..300)
| tree (470) | Mom in a teal armchair (880) | floor lamp + side table + clock (1100..1400). Floor y = 0, wall seam y = -80.
Rig + light: ink3.py. Comic words: ink_stayup.py."""
import sys, subprocess, os
from ink3 import *
from ink_stayup import bubble, sfx_word, tag
from ink_forgot import box, rect, ln, vgrad, star5_
FPS = 30; T = 25.0; SLOWF = 1.3; N = int(T * SLOWF * FPS); SEAM = -80; TOP = -1700; X0, X1 = -1500, 1500; SC = 1.25
DOOR = -1250; WIN = (-860, -1250, 520, 640); TREE = 470; CHAIRX = 880; LAMPX = 1160; BAG = 150; MOMY = -70
SC1, SC2, SC3, PUSH, REL, HUG, TIE, SPOT, ASK, RIP, PLOP, KIDC, GIVE, SLIP, MOML, DIVE = \
    1.8, 3.0, 4.2, 5.6, 6.7, 7.7, 8.7, 9.6, 11.3, 13.6, 15.1, 17.7, 19.6, 20.4, 21.7, 24.0
BUBBLES = [('DAD', -.3, 1.6, '5 MINUTES. Tops.', 0), ('DAD', SPOT + .1, SPOT + 1.7, 'SPOTLESS.', 1), ('MOM', ASK, ASK + 2.0, "Where's the gift card?", 0),
           ('KID', KIDC, KIDC + 1.7, 'This one?', 0), ('DAD', GIVE + .1, GIVE + 1.65, 'Oh, THANK you!', 0), ('MOM', MOML, MOML + 1.9, '5 minutes. Tops.', 0)]
SFXW = [(PUSH + .1, PUSH + .7, 'SCRUNCH!', 'push', -.1, 84), (REL, REL + .5, 'BOING!', 'rel', .1, 80), (RIP, RIP + .8, 'FWOOMP!!', 'rip', -.08, 112), (PLOP, PLOP + .6, 'PLOP!', 'plop', .1, 84)]
TAGS = [(-.3, 2.6, 'DEC 26, 9 AM')]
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
WHITE = mix('paper', (1, 1, 1), .55); BAGC = mix('navy', 'ink', .25); CARD = 'yellow'

# ============================================================ props
PCOL = ['orange', 'teal', 'yellow', 'brick', 'paper', mix('teal', 'paper', .4), mix('orange', 'paper', .35), mix('brick', 'paper', .3)]
def paper(c, x, y, r, cl, a=0., seed=0):
    """a crumpled ball of wrapping paper"""
    rr = random.Random(seed); c.save(); c.translate(x, y); c.rotate(a)
    P = [(r * rr.uniform(.78, 1.12) * math.cos(k * 2 * math.pi / 9), r * rr.uniform(.72, 1.05) * math.sin(k * 2 * math.pi / 9)) for k in range(9)]
    inked(c, P, cl, max(4, r * .16), k=.25)
    for j in range(2 + seed % 2): a0 = rr.uniform(0, 6.3); ln(c, [(r * .15 * math.cos(a0), r * .15 * math.sin(a0)), (r * .7 * math.cos(a0 + .5), r * .7 * math.sin(a0 + .5))], 3, 'ink', .45)
    if seed % 3 == 0: ln(c, [(-r * .6, -r * .2), (r * .6, r * .1)], r * .14, 'yellow' if cl != 'yellow' else 'brick', .8)       # a stripe
    if seed % 4 == 1: star5_(c, r * .2, -r * .2, r * .26, WHITE, .9)
    c.restore()
def card(c, x, y, a=0., s=1.):
    c.save(); c.translate(x, y); c.rotate(a); c.scale(s, s); box(c, -34, -22, 68, 44, CARD, 5); rect(c, -34, -10, 68, 9, 'orange'); star5_(c, 14, 8, 9, 'brick'); c.restore()
def mug(c, x, y, ball=False):
    box(c, x - 24, y - 30, 48, 52, 'brick', 5); c.new_path(); c.arc(x - 28, y - 4, 13, 1.6, 4.7); stroke(c, 7); ell(c, x, y - 30, 20, 6); fill(c, mix('brick', 'ink', .4))
    if ball: paper(c, x + 2, y - 44, 22, 'teal', .3, 5)

# ============================================================ the painted world (static)
def door(c):
    x0, x1 = DOOR - 150, DOOR + 150; box(c, x0 - 40, -1060, x1 - x0 + 80, 980, WHITE, 8)
    inked(c, [(x0, -1020), (x1, -1020), (x1, -80), (x0, -80)], mix('teal', 'paper', .18), 8, hard=True)
    for j in range(2):
        for i in range(2): box(c, x0 + 36 + 128 * i, -700 + 300 * j, 100, 230, mix('teal', 'paper', .3), 5)
    c.save(); c.rectangle(x0 + 30, -990, x1 - x0 - 60, 220); c.clip(); vgrad(c, x0, -990, 300, 220, mix('teal', (1, 1, 1), .6), (.97, .98, 1)); c.restore(); box(c, x0 + 30, -990, x1 - x0 - 60, 220, mix('teal', (1, 1, 1), .6), 6)
    for xx in (x0 + 110, x0 + 190): ln(c, [(xx, -990), (xx, -770)], 7)
    ell(c, x1 - 40, -470, 16, 16); fill(c, 'ink'); ell(c, x1 - 40, -470, 11, 11); fill(c, 'yellow')
    c.new_path(); c.arc(DOOR, -620, 80, 0, 7); stroke(c, 30, mix('teal', 'ink', .3)); [ell(c, DOOR + 80 * math.cos(a), -620 + 80 * math.sin(a), 11, 11) or fill(c, 'brick') for a in np.linspace(0, 6, 7)]
    inked(c, [(DOOR - 20, -700), (DOOR + 20, -700), (DOOR + 40, -660), (DOOR - 40, -660)], 'brick', 5, hard=True)
    for k, (hx, cl) in enumerate(((-1040, 'yellow'), (-980, 'brick'))):                                  # coat hooks + scarves
        ell(c, hx, -900, 10, 10); fill(c, 'ink'); inked(c, [(hx - 30, -890), (hx + 30, -890), (hx + 24 + 6 * k, -560), (hx - 6, -520), (hx - 26, -560)], mix(cl, 'paper', .15), 6, k=.4)
        for j in range(4): ln(c, [(hx - 22 + 14 * j, -560 + 6 * j * (j % 2)), (hx - 22 + 14 * j, -520)], 4, 'ink', .6)
    box(c, -1060, -910, 140, 16, mix('brick', 'paper', .3), 5)
def window(c):
    x, y, ww, wh = WIN; box(c, x - 30, y - 30, ww + 60, wh + 60, WHITE, 8)
    vgrad(c, x, y, ww, wh, mix(mix('teal', 'paper', .45), (1, 1, 1), .3), mix(mix('yellow', 'paper', .55), (1, 1, 1), .35))
    c.save(); c.rectangle(x, y, ww, wh); c.clip()
    ell(c, x + 110, y + 130, 60, 60); fill(c, mix('yellow', (1, 1, 1), .45)); ell(c, x + 110, y + 130, 95, 95); fill(c, 'yellow', .16)
    smooth(c, [(x - 60, y + wh + 30), (x + 120, y + wh - 210), (x + 360, y + wh - 150), (x + ww + 80, y + wh - 240), (x + ww + 80, y + wh + 30)], k=.6); fill(c, mix('teal', 'paper', .72))
    for px_, q in ((x + 60, 120), (x + 470, 150)): [(poly(c, [(px_ - q * (.42 - .1 * m), y + wh - 150 - q * .55 * m), (px_, y + wh - 150 - q * (.55 * m + .85)), (px_ + q * (.42 - .1 * m), y + wh - 150 - q * .55 * m)]), fill(c, mix('teal', 'ink', .3))) for m in range(3)]
    smooth(c, [(x - 60, y + wh + 30), (x + 140, y + wh - 100), (x + 420, y + wh - 70), (x + ww + 80, y + wh - 120), (x + ww + 80, y + wh + 30)], k=.6); fill(c, (.97, .98, 1))
    sx, sy = x + 300, y + wh - 85                                                               # a snowman in the yard
    for r_, dy in ((62, 0), (46, -92), (34, -165)): ell(c, sx, sy + dy, r_ + 5, r_ + 5); fill(c, 'ink'); ell(c, sx, sy + dy, r_, r_); fill(c, (.99, .99, 1))
    poly(c, [(sx + 4, -172 + sy), (sx + 46, -164 + sy), (sx + 4, -158 + sy)]); fill(c, 'orange'); [ell(c, sx - 12 + 20 * e, sy - 178, 5, 5) or fill(c, 'ink') for e in (0, 1)]
    ln(c, [(sx - 34, sy - 140), (sx + 34, sy - 140)], 14, 'brick'); ln(c, [(sx + 20, sy - 140), (sx + 36, sy - 96)], 12, 'brick')
    for e in (-1, 1): ln(c, [(sx + e * 40, sy - 92), (sx + e * 100, sy - 140)], 6)
    c.restore()
    ln(c, [(x + ww / 2, y), (x + ww / 2, y + wh)], 12); ln(c, [(x + ww / 2, y), (x + ww / 2, y + wh)], 6, WHITE)
    ln(c, [(x, y + wh * .45), (x + ww, y + wh * .45)], 12); ln(c, [(x, y + wh * .45), (x + ww, y + wh * .45)], 6, WHITE); box(c, x - 50, y + wh + 16, ww + 100, 28, WHITE, 7)
    for e in (-1, 1): cx_ = x + ww / 2 + e * (ww / 2 + 60); inked(c, [(cx_ - 55, y - 70), (cx_ + 55, y - 70), (cx_ + 42 + 20 * e, y + wh + 90), (cx_ - 42 + 20 * e, y + wh + 90)], mix('yellow', 'paper', .3), 6, k=.3)
    ln(c, [(x - 150, y - 70), (x + ww + 150, y - 70)], 12)
def tree(c):
    for m in range(4):
        b = -60 - 175 * m; q = 230 - 48 * m; P = [(TREE - q, b), (TREE - q * .6, b - 85), (TREE - q * .22, b - 250), (TREE, b - 300), (TREE + q * .22, b - 250), (TREE + q * .6, b - 85), (TREE + q, b)]; inked(c, P, mix('teal', 'ink', .22 + .07 * m), 8, k=.5)
    for m in range(4): c.new_path(); [c.line_to(TREE - 200 + 48 * m + 380 * u - 90 * m * u, -120 - 175 * m - 70 * u) for u in np.linspace(0, 1, 6)]; stroke(c, 6, 'yellow', .8)
    for k, (u, y, cl) in enumerate(((-150, -150, 'orange'), (130, -190, 'yellow'), (-60, -350, 'brick'), (110, -420, 'paper'), (-100, -560, 'orange'), (50, -610, 'yellow'), (-20, -760, 'brick'), (80, -310, 'teal'), (-160, -290, 'yellow'))):
        ell(c, TREE + u, y, 20, 20); fill(c, 'ink'); ell(c, TREE + u, y, 15, 15); fill(c, cl)
    star5_(c, TREE, -925, 54, 'ink'); star5_(c, TREE, -925, 42, 'yellow'); box(c, TREE - 42, -60, 84, 60, 'brick', 6)
    ell(c, TREE, -10, 210, 30); fill(c, 'ink'); ell(c, TREE, -14, 200, 24); fill(c, mix('brick', 'paper', .25))             # the tree skirt, the presents all opened
def armchair_back(c):
    x = CHAIRX; cl = mix('teal', 'paper', .28)
    inked(c, [(x - 180, -150), (x - 195, -570), (x - 150, -610), (x + 150, -610), (x + 195, -570), (x + 180, -150)], cl, 8, k=.3)
    for k in range(3): ln(c, [(x - 110 + 110 * k, -570), (x - 110 + 110 * k, -270)], 4, 'ink', .35)
def armchair_front(c):
    x = CHAIRX; cl = mix('teal', 'paper', .28)
    inked(c, [(x - 170, -230), (x + 170, -230), (x + 170, -50), (x - 170, -50)], mix(cl, 'paper', .08), 8, hard=True)
    for e in (-1, 1): inked(c, [(x + e * 190 - 46, -330), (x + e * 190 + 46, -330), (x + e * 190 + 48, -50), (x + e * 190 - 48, -50)], mix(cl, 'ink', .1), 8, k=.25); ell(c, x + e * 190, -330, 48, 20); fill(c, mix(cl, 'paper', .12)); stroke(c, 6)
    for e in (-1, 1): ln(c, [(x + e * 180, -50), (x + e * 180, -14)], 14)
def paint_world():
    w, h = int((X1 - X0) * SC), int((620 - TOP + 60) * SC); s = cairo.ImageSurface(cairo.FORMAT_RGB24, w, h); c = cairo.Context(s); c.scale(SC, SC); c.translate(-X0, -(TOP - 60))
    # ---- wall: soft peach with cream dots, cream wainscot with an orange rail, a paper-chain garland
    vgrad(c, X0, TOP - 60, X1 - X0, SEAM - TOP + 60, mix(mix('orange', 'paper', .78), (1, 1, 1), .3), mix(mix('orange', 'paper', .7), 'yellow', .1))
    for j in range(int((-400 - TOP) / 110) + 1):
        for i in range(int((X1 - X0) / 110) + 1): ell(c, X0 + 110 * i + 55 * (j % 2), TOP + 110 * j, 9, 9); fill(c, WHITE, .55)
    rect(c, X0, -400, X1 - X0, 320, mix('paper', (1, 1, 1), .25)); ln(c, [(X0, -400), (X1, -400)], 12); ln(c, [(X0, -404), (X1, -404)], 6, 'orange')
    for x in range(X0 + 30, X1 - 60, 170): box(c, x, -370, 140, 250, mix('paper', 'orange', .08), 4)
    for i in range(int((X1 - X0) / 70)):                                                       # paper-chain garland
        x_ = X0 + 70 * i + 35; yy = -1520 + 60 * math.sin((i % 12) * math.pi / 12) ** 1.4; ell(c, x_, yy, 40, 22, .15 * (1 if i % 2 else -1)); stroke(c, 16, 'ink'); ell(c, x_, yy, 40, 22, .15 * (1 if i % 2 else -1)); stroke(c, 8, ('yellow', 'teal', 'orange', 'brick')[i % 4])
    door(c); window(c)
    for k, (px, py, pw, ph, cl) in enumerate(((-80, -1050, 150, 120, 'teal'), (120, -1090, 120, 170, 'orange'), (310, -1020, 120, 100, 'brick'))):   # family pictures
        box(c, px - pw / 2 - 14, py - ph / 2 - 14, pw + 28, ph + 28, WHITE, 6); rect(c, px - pw / 2, py - ph / 2, pw, ph, mix(cl, 'paper', .3))
        smooth(c, [(px - pw * .35, py + ph / 2), (px - pw * .1, py - ph * .1), (px + pw * .15, py + ph * .15), (px + pw * .4, py + ph / 2)], k=.5); fill(c, mix(cl, 'ink', .2), .6)
        ell(c, px - pw * .12, py - ph * .1, 13, 13); fill(c, 'skin'); ell(c, px + pw * .15, py - ph * .02, 11, 11); fill(c, 'skin')
    ell(c, 1290, -1150, 66, 66); fill(c, 'ink'); ell(c, 1290, -1150, 56, 56); fill(c, WHITE); ln(c, [(1290, -1150), (1290, -1194)], 6); ln(c, [(1290, -1150), (1322, -1150)], 6)   # 9 o'clock... ish
    for k in range(12): a = k * math.pi / 6; ell(c, 1290 + 46 * math.cos(a), -1150 + 46 * math.sin(a), 3.5, 3.5); fill(c, 'ink')
    box(c, 760, -1000, 240, 180, WHITE, 7); rect(c, 776, -984, 208, 148, mix('teal', 'paper', .45)); smooth(c, [(776, -836), (860, -930), (930, -880), (984, -930), (984, -836)], k=.4); fill(c, mix('teal', 'ink', .2), .7)   # a mountain picture over the chair
    tree(c); armchair_back(c)
    # floor lamp + side table with the cocoa pot
    ln(c, [(LAMPX, -30), (LAMPX, -680)], 10); box(c, LAMPX - 50, -30, 100, 26, 'ink', 4); inked(c, [(LAMPX - 85, -660), (LAMPX + 85, -660), (LAMPX + 55, -790), (LAMPX - 55, -790)], 'yellow', 7, hard=True)
    box(c, 1250, -330, 200, 22, mix('brick', 'orange', .3), 6); box(c, 1270, -308, 18, 300, mix('brick', 'ink', .2), 4); box(c, 1412, -308, 18, 300, mix('brick', 'ink', .2), 4)
    inked(c, [(1300, -330), (1380, -330), (1372, -420), (1308, -420)], WHITE, 6, hard=True); c.new_path(); c.arc(1388, -380, 22, -1.6, 1.6); stroke(c, 7); ln(c, [(1300, -400), (1272, -436)], 9)
    ell(c, 1415, -342, 26, 8); fill(c, 'ink'); [ell(c, 1405 + 14 * k, -352, 10, 6) or fill(c, mix('orange', 'brick', .4)) for k in range(2)]
    # ---- floor: pale honey boards, a big yellow rug, door mat + boots, ribbons and empty boxes (the Dec 26 mess)
    vgrad(c, X0, SEAM, X1 - X0, 700, mix('orange', 'paper', .62), mix('orange', 'paper', .5)); ys = [SEAM + 700 * (k / 10) ** 1.5 for k in range(11)]
    for j in range(10):
        ln(c, [(X0, ys[j]), (X1, ys[j])], 3, 'ink', .24)
        for i in range(-1, 15): x_ = X0 + 230 * i + (j % 3) * 70 - 22 * j; ln(c, [(x_, ys[j]), (x_ - 8, ys[j + 1])], 3, 'ink', .18)
    ln(c, [(X0, SEAM), (X1, SEAM)], 8)
    inked(c, [(-760, -50), (420, -50), (500, 130), (-840, 130)], mix('yellow', 'paper', .35), 8, hard=True); inked(c, [(-700, -30), (370, -30), (430, 108), (-770, 108)], mix('yellow', 'paper', .2), 5, hard=True)
    for i in range(30): x_ = -830 + 46 * i; ln(c, [(x_, 132), (x_ - 3, 156)], 4, 'ink', .6)
    inked(c, [(DOOR - 170, -30), (DOOR + 170, -30), (DOOR + 190, 40), (DOOR - 190, 40)], mix('brick', 'paper', .25), 6, hard=True)
    for e, cl in ((-1, 'yellow'), (1, 'brick')): bx = DOOR + 70 * e; inked(c, [(bx - 26, -120), (bx + 24, -120), (bx + 26, -40), (bx + 66, -36), (bx + 66, 0), (bx - 28, 0)], mix(cl, 'ink', .15), 6, k=.3)
    ell(c, TREE, 4, 260, 16); fill(c, 'ink', .14); ell(c, CHAIRX, -36, 230, 14); fill(c, 'ink', .14)
    for (bx, by, bw, bh, cl) in ((-1000, -110, 130, 90, 'teal'), (620, -100, 110, 80, 'orange')):      # empty gift boxes, lids off
        box(c, bx, by, bw, bh, cl, 6); inked(c, [(bx + bw + 6, by + bh), (bx + bw + 90, by + bh - 6), (bx + bw + 96, by + bh - 30), (bx + bw + 10, by + bh - 24)], mix(cl, 'paper', .3), 5, hard=True)
    for k, (rx_, ry_, cl) in enumerate(((-920, 30, 'brick'), (-560, 120, 'teal'), (300, 150, 'orange'), (700, 40, 'yellow'), (-300, 170, 'yellow'))):
        c.new_path(); [c.line_to(rx_ + 14 * i, ry_ + 10 * math.sin(i * 1.3)) for i in range(9)]; stroke(c, 8, 'ink'); c.new_path(); [c.line_to(rx_ + 14 * i, ry_ + 10 * math.sin(i * 1.3)) for i in range(9)]; stroke(c, 4, cl)
    s.flush(); A = np.ndarray((h, s.get_stride() // 4, 4), np.uint8, s.get_data())[:, :w, :3].astype(np.float32)
    # ---- light: bright morning sun through the window, the lamp, the tree
    k = 8; gx, gy = np.meshgrid(np.arange(0, w, k) / SC + X0, np.arange(0, h, k) / SC + TOP - 60); L = np.zeros(gx.shape + (3,), np.float32); L[:] = (1.02, 1.01, 1.0)
    def pool(x, y, rx, ry, a, cl): d = np.hypot((gx - x) / rx, (gy - y) / ry); L[:] = L + (np.exp(-d * d * 1.6) * a)[..., None] * np.array(cl[::-1], np.float32)
    pool(-600, -930, 520, 600, .12, (1, .97, .85)); pool(-300, 0, 800, 300, .07, (1, .95, .8)); pool(LAMPX, -720, 360, 480, .07, (1, .88, .6)); pool(TREE, -420, 330, 480, .06, (1, .85, .5)); pool(DOOR, -880, 200, 200, .05, (1, 1, .95))
    L *= (1 - .07 * np.clip((-1250 - gy) / 450, 0, 1))[..., None]; L *= (1 - .13 * np.exp(-((gy - SEAM) / 30) ** 2))[..., None]
    n = np.random.default_rng(3).normal(0, 1, (h // 3 + 2, w // 3 + 2)).astype(np.float32); n = cv2.resize(cv2.GaussianBlur(n, (0, 0), 1.2), (w, h)) * 6
    A = A * cv2.resize(cv2.GaussianBlur(L, (0, 0), 3), (w, h), interpolation=cv2.INTER_CUBIC) + n[..., None]
    return np.clip(A, 0, 255).astype(np.uint8)
def world():
    f = 'out/world_paper.npy'
    if not os.path.exists(f) or os.path.getmtime(f) < os.path.getmtime(__file__) and not os.environ.get('CHUNK'): np.save(f, paint_world())
    return np.load(f, mmap_mode='r')

# ============================================================ where everybody is
def kid_x(t): return glide(t, [(0, -440), (KIDC + .7, -440), (GIVE - .2, -340), (DIVE, -340), (DIVE + .45, -500), (T, -500)])
def dad_x(t): return glide(t, [(0, -60), (PUSH - .6, -60), (PUSH - .15, 10), (REL + .1, 10), (REL + .4, -40), (HUG - .4, -40), (HUG - .05, -20), (TIE + .5, -20), (SPOT - .3, -20), (SPOT + .1, -80),
                               (RIP - .6, -80), (RIP - .2, 0), (RIP + .1, 0), (RIP + .3, -30), (KIDC, -30), (GIVE - .3, -80), (T, -80)])
WK, WD = Walker(kid_x, T, 118), Walker(dad_x, T, DAD['cyc'])
L_, R_, F_ = dict(yaw=-.75, px=-1), dict(yaw=.75, px=1), dict(yaw=0, px=0)
HIPS = dict(lx=-95, ly=50, rx=95, ry=50, lg=1, rg=1)
def _scoop(t0): return [(t0 - .05, dict(crouch=.3, lean=.42, lx=60, ly=170, rx=110, ry=170, lg=.5, rg=.5, ms=.5, py=.6), .18),
                        (t0 + .32, dict(crouch=.02, lean=-.08, lx=140, ly=-150, rx=180, ry=-160, py=-.2, ms=.9), .14),
                        (t0 + .8, dict(lean=.04, lx=-40, ly=60, rx=50, ry=60, py=0), .22)]
DK = Track({**BASE, **R_, **HIPS, 'open': .95, 'ms': .8, 'mw': .4, 'brow': .3, 'bh': .3, 'lean': -.04, 'py': -.1}, [
    *_scoop(SC1), *_scoop(SC2), *_scoop(SC3),
    (PUSH - .15, dict(crouch=.12, lean=.22, open=1.1, ms=.2, brow=-.3, py=.3), .25), (PUSH + .3, dict(crouch=.26, lean=.3, open=.6, ms=-.2, mo=.25, brow=-.7), .3),
    (REL, dict(crouch=0, lean=-.2, open=1.45, ms=-.4, mo=.3, brow=.9, bh=1, py=-.4, lx=-90, ly=-120, rx=40, ry=-150, lg=.2, rg=.2), .12),
    (REL + .6, dict(lean=0, mo=0, open=1.0, ms=-.1, brow=-.5, bh=0, py=0), .3),
    (HUG, dict(lean=.18, crouch=.08, open=.4, ms=-.3, mw=.3, mo=.2, brow=-.8), .25), (TIE, dict(lean=.06, crouch=0, open=.9, ms=.3, mo=0, brow=0, py=-.1), .25),
    (SPOT - .35, dict(**HIPS, lean=-.08, open=.35, ms=1, mw=.45, brow=.6, bh=.6, py=-.5), .3), (SPOT + 1.2, dict(open=.9, py=-.2, brow=.4), .4),
    (ASK + .1, dict(open=1.0, py=0, ms=.6, brow=.2), .3), (ASK + .9, dict(open=1.45, ms=-.5, mw=.28, brow=.95, bh=1, lx=-70, ly=80, rx=70, ry=80, lg=.55, rg=.55, lean=-.05), .15),
    (RIP - .55, dict(lean=.2, crouch=.05, open=1.3, mo=.2), .2), (RIP - .25, dict(lean=.28, crouch=.12, ms=-.4, brow=-.8, bh=.2), .15),
    (RIP, dict(lean=-.28, crouch=0, open=1.5, mo=.35, ms=-.5, brow=.95, bh=1, py=-.5, lx=-150, ly=-140, rx=60, ry=-190, lg=.2, rg=.2), .1),
    (RIP + .8, dict(lean=.05, mo=0, py=.2, open=1.2, lx=-70, ly=60, rx=70, ry=60, lg=.55, rg=.55), .3),
    (KIDC + .2, dict(**L_, lean=0, crouch=0, open=1.3, py=.4, ms=-.3, brow=.8, bh=.8, lx=-70, ly=80, rx=70, ry=80), .3),
    (GIVE - .2, dict(lx=-150, ly=-10, lg=.5, open=1.1, ms=.4, brow=.4), .25), (GIVE + .3, dict(lx=-70, ly=-120, lg=.8, open=.6, ms=1, mw=.45, brow=.7, bh=.7, py=-.1), .25),
    (SLIP, dict(lx=-110, ly=-60, lg=.2, rx=40, ry=-40, open=1.45, ms=-.5, mo=.3, brow=.95, bh=1, py=.9, lean=-.08), .12),
    (SLIP + 1.0, dict(mo=0, open=1.2, lx=-80, ly=60, rx=70, ry=70, lg=.55), .3),
    (MOML + .4, dict(**R_, open=.55, ms=-.3, mw=.3, brow=-.7, bh=0, py=.1, lean=0), .45),
    (DIVE - .3, dict(**L_, crouch=.08, lean=.1, open=1.2, brow=-.9, ms=-.2, lx=-40, ly=-40, rx=40, ry=-40), .15),
    (DIVE, dict(crouch=.6, lean=-.8, open=1.4, mo=.3, py=.6, lx=-180, ly=60, rx=-150, ry=30, lg=.2, rg=.2), .14)])
KK = Track({**BASE, **R_, 'py': .2, 'open': 1, 'ms': .8, 'mw': .4, 'brow': .2, 'bh': .3, 'lx': -60, 'ly': 70, 'rx': 70, 'ry': 60, 'lg': .55, 'rg': .7}, [
    (SC2, dict(open=1.1, ms=.9, brow=.4, bh=.5), .3), (REL, dict(open=1.35, ms=-.3, brow=.9, bh=1, py=-.3, lean=-.06), .15), (REL + .7, dict(open=.6, ms=1, mw=.45, mo=.35, lean=.08, py=.1, lx=-40, ly=20, rx=40, ry=20), .25),
    (SPOT + .2, dict(mo=0, open=1, ms=.7, lean=0, lx=-60, ly=70, rx=70, ry=60), .3), (ASK + .3, dict(**F_, open=.6, ms=-.1, brow=-.5, bh=0, py=.1), .35),
    (RIP + .05, dict(crouch=.36, lean=-.1, open=1.4, mo=.3, ms=-.4, brow=.9, bh=1, py=-.5, lx=-30, ly=-100, rx=40, ry=-110, lg=1, rg=1), .12),
    (RIP + 1.6, dict(**R_, crouch=0, lean=0, mo=0, open=1.1, ms=.3, py=.1, lx=-60, ly=70, rx=70, ry=60, lg=.55, rg=.7), .35),
    (KIDC - .1, dict(rx=90, ry=-150, rg=.7, open=.8, ms=.6, mw=.38, brow=.4, bh=.5, py=-.1), .25),
    (GIVE - .3, dict(rx=140, ry=-50, rg=.5, open=.9, ms=.7), .25), (GIVE + .3, dict(rx=70, ry=60, rg=.7), .3),
    (SLIP + .1, dict(open=1.3, ms=-.3, brow=.8, bh=.8, py=.8), .2), (MOML + .3, dict(open=.55, brow=-.5, bh=0, ms=-.1, py=.2), .4),
    (DIVE + .05, dict(**F_, open=1.4, mo=.3, ms=-.4, brow=.9, bh=1, py=-.3, lean=-.1, lx=-80, ly=-100, rx=80, ry=-100, lg=.3, rg=.3), .14)])
MK = Track({**BASE, **L_, 'crouch': .35, 'lean': .07, 'open': .85, 'ms': .5, 'mw': .32, 'brow': .1, 'bh': .1, 'py': .3, 'lx': -70, 'ly': -20, 'rx': 50, 'ry': 70, 'lg': .6, 'rg': .55}, [
    (3.0, dict(lx=-30, ly=-105, py=-.2, open=.35), .3), (4.0, dict(lx=-70, ly=-20, py=.3, open=.85), .3), (7.0, dict(lx=-30, ly=-105, py=-.2, open=.35), .3), (8.0, dict(lx=-70, ly=-20, py=.3, open=.85), .3),
    (SPOT + .3, dict(open=.6, brow=-.3, ms=.4, py=.1), .3), (ASK - .2, dict(open=.9, brow=.5, bh=.5, ms=.2, py=0, lean=.02), .3),
    (PLOP, dict(open=1.2, py=.9, brow=.6, bh=.6, ms=-.2), .15), (PLOP + .9, dict(open=.45, brow=-.8, bh=0, ms=-.25, mw=.28, py=.8), .4), (PLOP + 1.9, dict(py=.2), .4),
    (KIDC + .3, dict(py=.3, open=.6), .4), (SLIP + .2, dict(open=.5, brow=-.6), .3), (MOML - .1, dict(open=.5, ms=.1, brow=-.5, py=.1), .3),
    (DIVE + .2, dict(lx=-30, ly=-105, py=-.2, open=.3), .35)])
def fin(P, who, t, W_, sw=1.0):
    ft, w, bob, sg, v = W_(t) if W_ else ([(0, 0), (0, 0)], 0, 0, 0, 0); p = dict(P); p['mo'] = max(p['mo'], talk(who, t) * .62); p['dy'] += (6 * bob - 3 * w) * (1 if who != 'KID' else .8); p['lean'] += .00012 * v * (1 - .3 * w); p['sq'] += .007 * math.sin(t * 2.3 + ord(who[0])) * (1 - w)
    if sw and p['ly'] > 45: p['lx'] += 46 * sg * sw; p['ly'] -= 10 * abs(sg) * sw
    if sw and p['ry'] > 45: p['rx'] -= 46 * sg * sw; p['ry'] -= 10 * abs(sg) * sw
    o = {'MOM': 0, 'KID': 1.3, 'DAD': 2.2}[who]; b = (t + o) % 2.9
    if b < .13 and .5 < p['open'] < 1.3: p['open'] *= abs(b / .065 - 1)
    return p, ft
def kid_p(t):
    p, ft = fin(KK(t), 'KID', t, WK, 1.0)
    if REL + .5 < t < SPOT: p['dy'] -= 6 * abs(math.sin((t - REL) * 9)); p['lean'] += .03 * math.sin((t - REL) * 9)      # giggling
    return p, ft
def dad_p(t):
    p, ft = fin(DK(t), 'DAD', t, WD, 1.0)
    if HUG < t < TIE: u = (t - HUG) * 7; p['sq'] -= .03 * abs(math.sin(u)); p['dy'] += 6 * abs(math.sin(u))                # squeeeeze
    if RIP + .8 < t < KIDC:                                                                                                  # digging, paper over the shoulder
        u = (t - RIP - .8) * 4.4; s_ = math.sin(u); p['crouch'] += .22; p['lean'] += .32 + .1 * s_; p['lx'] = 60 + 110 * s_; p['ly'] = 150 - 300 * max(0, -s_); p['rx'] = 60 - 110 * s_; p['ry'] = 150 - 300 * max(0, s_); p['py'] = .6; p['open'] = 1.25; p['brow'] = -.6
    return p, ft
def mom_p(t): return fin(MK(t), 'MOM', t, None, 0)
def lag(ch, pf, xf, t, yf=lambda x: 0):
    a = geom(ch, pf(t)[0], xf(t), yf(xf(t)))['head']; b = geom(ch, pf(t - .07)[0], xf(t - .07), yf(xf(t - .07)))['head']; return (b[0] - a[0]) / 110, (b[1] - a[1]) / 110
def dhead(t): return geom(DAD, dad_p(t)[0], dad_x(t), 0)['head']
def mhead(t): return geom(MOM, mom_p(t)[0], CHAIRX, MOMY)['head']
def khead(t): return geom(KID, kid_p(t)[0], kid_x(t), 0)['head']
def mug_pt(t): return hands_world(MOM, mom_p(t)[0], CHAIRX, MOMY)[0]

# ============================================================ the paper and the bag
R0 = random.Random(26); BALLS = []
for k in range(48):
    x = R0.uniform(-340, 70) if k % 4 else R0.uniform(-400, 110); y = R0.uniform(-40, 50); lift = max(0, 160 - abs(x + 130) * .55) * R0.uniform(.35, 1) if y < 24 else 0
    BALLS.append(dict(x=x, y=y, lift=lift, r=R0.uniform(30, 44), cl=PCOL[k % len(PCOL)], seed=k, a=R0.uniform(0, 6)))
BALLS.sort(key=lambda b: b['x'] - .4 * b['lift'])
for j, b in enumerate(BALLS):
    i = j // 16; b['dep'] = (SC1, SC2, SC3)[i] + .3 + .018 * (j % 16); b['arr'] = b['dep'] + .5; b['tx'] = BAG + R0.uniform(-40, 40)
    b['rip'] = RIP + .02 + .012 * j; b['fd'] = R0.uniform(.75, 1.15); b['h'] = R0.uniform(280, 650)
    if j % 4 == 0: b['lx'], b['ly'] = R0.uniform(-240, 70), R0.uniform(16, 60)                                       # knee-deep round Dad
    else: b['lx'], b['ly'] = R0.choice((R0.uniform(-760, -320), R0.uniform(200, 740))), R0.uniform(-60, 70)
COCO = 7; BALLS[COCO]['fd'] = PLOP - BALLS[COCO]['rip']; BALLS[COCO]['h'] = 520                                         # this one lands in Mom's cocoa
def n_in(t): return sum(1 for b in BALLS if b['arr'] <= t)
def bag_h(t):
    if t >= RIP: return 90
    h = 100 + 5.6 * n_in(t)
    sq = kf(t, [(0, 1), (PUSH + .05, 1), (PUSH + .5, .62), (REL - .02, .6), (REL + .12, 1.14), (REL + .3, .95), (REL + .45, 1.0), (HUG, 1.0), (HUG + .5, 1.12), (TIE, 1.1), (RIP - .25, 1.1), (RIP - .02, 1.16)])
    return h * sq
def bag_wx(t):
    """(half width at the belly, half width at the waist)"""
    if t >= RIP: return 150, 150
    sq = bag_h(t) / (100 + 5.6 * n_in(t)); wb = 115 / math.sqrt(max(.5, sq)) * (1.12 if RIP - .25 < t else 1); pinch = kf(t, [(0, 0), (HUG, 0), (HUG + .45, .4), (TIE + .2, .4), (TIE + .6, .15), (RIP - .25, .15), (RIP - .05, 0)])
    return wb, wb * (1 - pinch)
def mouth_pt(t): return BAG, -bag_h(t)
def draw_bag(c, t):
    h = bag_h(t); wb, ww = bag_wx(t); x = BAG
    if t >= RIP:                                                                                                   # the ripped, empty bag
        P = [(x - 160, 0), (x - 150, -60), (x - 110, -40), (x - 80, -90), (x - 40, -50), (x, -100), (x + 40, -55), (x + 90, -95), (x + 120, -45), (x + 160, -70), (x + 170, 0)]
        inked(c, P, BAGC, 8, k=.25); ln(c, [(x - 90, -30), (x - 40, -10)], 5, WHITE, .35); return
    tied = t > TIE + .3; top = -h
    P = [(x - wb * .9, 0), (x - wb * 1.05, -h * .3), (x - ww, -h * .55), (x - wb * .95, -h * .8), (x - wb * (.35 if tied else .75), top + 12), (x + wb * (.35 if tied else .75), top + 8), (x + wb * .95, -h * .8), (x + ww, -h * .55), (x + wb * 1.05, -h * .3), (x + wb * .9, 0)]
    inked(c, P, BAGC, 8, k=.35)
    for e in (-1, 1): ln(c, [(x + e * wb * .4, -h * .2), (x + e * wb * .55, -h * .62)], 7, WHITE, .3)
    if not tied:
        ell(c, x, top + 10, wb * .72, 20); fill(c, 'ink')
        for k in range(min(5, n_in(t) // 4)): b = BALLS[k * 5]; paper(c, x - wb * .5 + k * wb * .25, top + 2 - 6 * (k % 2), 22, b['cl'], k, k + 3)
        ell(c, x, top + 10, wb * .72, 20); stroke(c, 8)
    else:                                                                                                          # the knot + two ears
        for e in (-1, 1): inked(c, [(x, top + 4), (x + e * 70, top - 50), (x + e * 50, top - 10)], BAGC, 6, hard=True)
        ell(c, x, top + 6, 20, 16); fill(c, BAGC, keep=True); stroke(c, 6)
def ball_at(b, t):
    """(x, y, angle, layer) or None. layer: 'back' | 'front' | 'fly'"""
    if t < b['dep']: return b['x'], b['y'] - b['lift'], b['a'], ('front' if b['y'] > 14 else 'back')
    if t < b['arr']: m = mouth_pt(b['arr']); x, y, u = arc(t, b['dep'], b['arr'], (b['x'], b['y'] - b['lift']), (b['tx'], m[1] + 20), 160 + b['lift']); return x, y, b['a'] + 6 * u, 'fly'
    if t < b['rip']: return None
    src = (BAG + 30 * math.sin(b['seed']), -bag_h(RIP - .05) + 30)
    if b['seed'] == BALLS[COCO]['seed']:
        if t < PLOP: m = mug_pt(PLOP); x, y, u = arc(t, b['rip'], PLOP, src, (m[0] + 2, m[1] - 44), b['h']); return x, y, b['a'] + 9 * u, 'fly'
        return None
    if t < b['rip'] + b['fd']: x, y, u = arc(t, b['rip'], b['rip'] + b['fd'], src, (b['lx'], b['ly']), b['h']); return x, y, b['a'] + 9 * u, 'fly'
    q = clamp((t - b['rip'] - b['fd']) / .25); return b['lx'], b['ly'] - 26 * math.sin(math.pi * q) * (1 - q), b['a'] + 9, ('front' if b['ly'] > 14 else 'back')
# extra paper: thrown over Dad's shoulder while digging, and the splash when he dives
DIGT = [RIP + 1.15 + .36 * i for i in range(7)]
EXTRA = []
for i, t0 in enumerate(DIGT): r = random.Random(100 + i); EXTRA.append(dict(t0=t0, d=r.uniform(.55, .8), src=None, lx=r.uniform(-640, -360), ly=r.uniform(-40, 60), h=r.uniform(220, 380), r=r.uniform(24, 32), cl=PCOL[(i + 3) % 8], seed=50 + i, a=r.uniform(0, 6)))
for i in range(9): r = random.Random(200 + i); EXTRA.append(dict(t0=DIVE + .04 + .02 * i, d=r.uniform(.45, .7), src=(-200 + r.uniform(-70, 70), 20), lx=-200 + r.uniform(-260, 260), ly=r.uniform(-30, 70), h=r.uniform(180, 360), r=r.uniform(24, 34), cl=PCOL[i % 8], seed=70 + i, a=r.uniform(0, 6)))
def extra_at(e, t):
    if t < e['t0']: return None
    src = e['src'] or dhands(e['t0'])[e['seed'] % 2]
    if t < e['t0'] + e['d']: x, y, u = arc(t, e['t0'], e['t0'] + e['d'], src, (e['lx'], e['ly']), e['h']); return x, y, e['a'] + 8 * u, 'fly'
    return e['lx'], e['ly'], e['a'] + 8, ('front' if e['ly'] > 14 else 'back')
def dad_hold(t):
    """pinned hands on the bag"""
    h = bag_h(t); wb, ww = bag_wx(t)
    if PUSH - .1 < t < REL: return {'l': (BAG - 50, -h + 16), 'r': (BAG + 20, -h + 6)}
    if HUG < t < TIE - .05: return {'l': (BAG - ww * .6, -h * .55), 'r': (BAG + ww * .7, -h * .58)}
    if TIE - .05 < t < SPOT - .45: u = (t - TIE) * 9; return {'l': (BAG - 30 + 12 * math.sin(u), -h - 10 + 10 * math.cos(u)), 'r': (BAG + 25 - 12 * math.sin(u), -h - 20 - 10 * math.cos(u))}
    if RIP - .3 < t < RIP: u = seg(t, RIP - .3, RIP - .02); return {'l': (BAG - 40 - 60 * u, -h + 30), 'r': (BAG + 30 + 40 * u, -h + 20)}
    return None
def dhands(t):
    hd = dad_hold(t)
    if hd: return hd['l'], hd['r']
    return hands_world(DAD, dad_p(t)[0], dad_x(t), 0)
def card_at(t):
    """(x, y, angle, layer)"""
    kh = hands_world(KID, kid_p(t)[0], kid_x(t), 0)[1]
    if t < GIVE: return kh[0] + 10, kh[1] - 16, .15, 'hand'
    dh = dhands(t)[0]
    if t < GIVE + .25: p = blend((kh[0] + 10, kh[1] - 16), (dh[0] - 10, dh[1] - 16), seg(t, GIVE, GIVE + .25)); return p[0], p[1], .1, 'hand'
    if t < SLIP: return dh[0] - 10, dh[1] - 16, -.05, 'hand'
    s0 = dhands(SLIP)[0]; s0 = (s0[0] - 10, s0[1] - 16); u = clamp((t - SLIP) / 1.0)
    if u < 1: return lerp(s0[0], -170, u) + 50 * math.sin(u * 8) * (1 - u), lerp(s0[1], 28, ease(u) * .3 + u * .7), .5 * math.sin(u * 8), 'fly'
    return -170, 28, .1, 'floor'

# ============================================================ camera
CAMX = [(0, -200), (SC1, -195), (SC3, -150), (PUSH, -110), (HUG, -95), (SPOT, -120), (ASK - .4, -110), (ASK + .7, 360), (RIP - .3, 260), (RIP, 200), (PLOP, 470), (PLOP + 1.3, 470),
        (KIDC - .3, -170), (GIVE, -160), (SLIP + 1.0, -150), (MOML - .1, 280), (MOML + 1.9, 280), (DIVE + .1, -80), (T, -130)]
CAMZ = [(0, 1.12), (SC3, 1.12), (PUSH, 1.15), (SPOT, 1.15), (ASK - .4, 1.12), (ASK + .7, .94), (RIP, .92), (PLOP, .94), (PLOP + 1.3, .96), (KIDC - .3, 1.12), (SLIP + 1.0, 1.14),
        (MOML - .1, .88), (MOML + 1.9, .88), (DIVE + .1, 1.0), (T, 1.03)]
HITS = ((REL, .08), (RIP, .4), (PLOP, .08), (DIVE, .15))
ZOOM = .84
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
    d = dhead(t); m = mhead(t); k = khead(t); mp = mug_pt(t)
    rays(REL, BAG, -bag_h(REL + .12) - 20, 70, 140, 9, 'paper'); rays(RIP, BAG, -330, 120, 240, 13, 'yellow', .45, -3.1, -.05); rays(PLOP, mp[0], mp[1] - 50, 50, 110, 9, 'paper', .35)
    rays(ASK + .9, d[0], d[1] - 40, 90, 150, 9, 'yellow', .35); rays(SLIP + .05, d[0], d[1] - 40, 90, 150, 9, 'paper', .35); rays(KIDC, k[0], k[1] - 40, 80, 130, 7, 'yellow', .35)
    if SPOT - .2 < t < SPOT + 1.4: [star5_(c, d[0] + e * 140, d[1] - 110 - 20 * math.sin(t * 5 + e), 18, 'yellow', 1 - (t - SPOT + .2) / 1.6) for e in (-1, 1)]
    if PLOP < t < PLOP + .5:                                                                                       # cocoa splash
        u = (t - PLOP) / .5
        for j in range(6): a = -2.6 + .45 * j; ell(c, mp[0] + 70 * u * math.cos(a), mp[1] - 40 + 70 * u * math.sin(a) + 160 * u * u, 8 * (1 - u) + 2, 8 * (1 - u) + 2); fill(c, mix('brick', 'ink', .35))
    dust(RIP, BAG, -30, 10, .9); dust(DIVE + .05, -210, 10, 9, .8, cl=mix('yellow', 'paper', .4))
    if HUG < t < TIE:                                                                                              # strain lines
        for j in range(3): u = (t * 3 + j / 3) % 1; ln(c, [(BAG + 150 + 30 * j, -bag_h(t) * .5 - 40 + 40 * j), (BAG + 190 + 30 * j + 20 * u, -bag_h(t) * .5 - 40 + 40 * j)], 6, 'ink', .5)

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
    glow(out, cam, WIN[0] + 110, WIN[1] + 130, 160, 'yellow', .18); glow(out, cam, LAMPX, -700, 230, 'yellow', .16)
    for j in range(10): on = .5 + .5 * math.sin(t * 2.4 + j * 2.1); glow(out, cam, TREE + (j % 5 - 2) * 80 * (1 - j / 14), -160 - 72 * j, 34, ('yellow', 'orange', 'paper')[j % 3], .1 + .22 * on)
    items = [(b, ball_at(b, t)) for b in BALLS] + [(e, extra_at(e, t)) for e in EXTRA]
    def balls(layer):
        def f(c):
            for b, s in sorted(((b, s) for b, s in items if s and s[3] == layer), key=lambda q: q[1][1]): paper(c, s[0], s[1], b['r'], b['cl'], s[2], b['seed'])
        return f
    lay(balls('back'), -900, -400, 900, 120, **prop)
    lay(lambda c: draw_bag(c, t), BAG - 260, -520, BAG + 260, 20, **prop)
    cd = card_at(t)
    if cd[3] == 'floor': lay(lambda c: card(c, cd[0], cd[1], cd[2]), cd[0] - 60, cd[1] - 50, cd[0] + 60, cd[1] + 50, **prop)
    # ---- Mom in her armchair
    mp, _ = mom_p(t); soft_shadow(out, cam, CHAIRX, -30, 200, 16, .2)
    lay(lambda c: draw_char(c, MOM, mp, CHAIRX, MOMY, None, lag(MOM, mom_p, lambda t_: CHAIRX, t, lambda x: MOMY)), CHAIRX - 460, -1000, CHAIRX + 460, 60, **prop)
    lay(armchair_front, CHAIRX - 260, -380, CHAIRX + 260, 0, **prop)
    m_ = mug_pt(t); lay(lambda c: mug(c, m_[0], m_[1] + 14, t >= PLOP), m_[0] - 70, m_[1] - 90, m_[0] + 70, m_[1] + 60, **prop)
    # ---- Dad
    dp_, df = dad_p(t); dx = dad_x(t); soft_shadow(out, cam, dx, 6, 110, 20, .3)
    lay(lambda c: draw_char(c, DAD, dp_, dx, 0, df, lag(DAD, dad_p, dad_x, t), hold=dad_hold(t)), dx - 480, -1000, dx + 480, 140, **prop)
    # ---- the kid (+ the card)
    kp, kf_ = kid_p(t); kx = kid_x(t); soft_shadow(out, cam, kx + 10, 6, 80, 18, .35)
    lay(lambda c: draw_char(c, KID, kp, kx, 0, kf_, lag(KID, kid_p, kid_x, t)), kx - 400, -800, kx + 420, 140, **prop)
    if cd[3] in ('hand', 'fly'): lay(lambda c: card(c, cd[0], cd[1], cd[2]), cd[0] - 70, cd[1] - 60, cd[0] + 70, cd[1] + 60, **prop)
    lay(balls('front'), -900, -100, 900, 140, **prop)
    fl = [s for b, s in items if s and s[3] == 'fly']
    if fl: lay(balls('fly'), min(s[0] for s in fl) - 60, min(s[1] for s in fl) - 60, max(s[0] for s in fl) + 60, max(s[1] for s in fl) + 60, **prop)
    L = Layer(cam, cam.cx - 700, cam.cy - 1100, cam.cx + 700, cam.cy + 1100); fx(L.c, t); L.paint(out, rim=0, shade=0)
    return np.clip(out, 0, 255)

# ============================================================ comic words
def comic_words(c, t):
    cam = camera(t); hf = dict(KID=(khead, KID), MOM=(mhead, MOM), DAD=(dhead, DAD))
    for a, b, s in TAGS:
        if a <= t < b: tag(c, s, (t - a) * SLOW, (b - a) * SLOW)
    for a, b, s, who, rot, size in SFXW:
        if a <= t < b:
            if who in ('push', 'rel'): x, y = cam.px(BAG + 330, -bag_h(t) - 280)
            elif who == 'rip': x, y = cam.px(BAG + 40, -640)
            else: m = mug_pt(t); x, y = cam.px(m[0] - 160, m[1] - 120)
            sfx_word(c, x, y, s, (t - a) * SLOW, (b - a) * SLOW, rot, size)
    for who, a, b, s, shout in BUBBLES:
        if a <= t < b:
            f, ch = hf[who]; h = f(t); up = ch['R'] * 1.25; x, y = cam.px(h[0], h[1] - up)
            bubble(c, x, y, s, (t - a) * SLOW, (b - a) * SLOW, shout)
VIG = None; GR = None
def blur_amt(t):
    if RIP - .05 < t < PLOP + .2 or DIVE - .05 < t < DIVE + .6 or REL - .05 < t < REL + .3: return 5
    if any(s - .05 < t < s + .9 for s in (SC1, SC2, SC3)) or SLIP < t < SLIP + .5 or RIP + .9 < t < KIDC: return 3
    return 1
def render(f, subs=True):
    global VIG, GR
    t = f / FPS / SLOWF; n = blur_amt(t); A = render_t(t) if n == 1 else sum(render_t(max(0, t + (i / (n - 1) - .5) * .5 / FPS / SLOWF)) for i in range(n)) / n
    if VIG is None: X, Y = np.meshgrid(np.linspace(-1, 1, W), np.linspace(-1, 1, H)); VIG = (1 - .15 * np.clip(np.hypot(X * .85, Y * .95) - .5, 0, 1) ** 1.3)[..., None].astype(np.float32); GR = np.random.default_rng(5).normal(0, 2.4, (H + 60, W + 60, 1)).astype(np.float32)
    b = cv2.resize(A, (W // 4, H // 4), interpolation=cv2.INTER_AREA); b = cv2.GaussianBlur(np.clip(b - 170, 0, 85).astype(np.float32), (0, 0), 9); A = A + cv2.resize(b, (W, H)) * .35
    x = A / 255; x = np.clip(x, 0, 1) ** .8; x = x * .9 + .08; mu_ = x.mean(2, keepdims=True); x = mu_ + (x - mu_) * 1.18; x = x * (1 + .06 * (x - .4))
    x[..., 0] *= .98; x[..., 2] = x[..., 2] * 1.02 + .004; r = random.Random(f // 2); q, p = r.randrange(60), r.randrange(60); A = np.clip(x * 255 * VIG + GR[q:q + H, p:p + W], 0, 255).astype(np.uint8)
    out = np.dstack([A, np.full((H, W, 1), 255, np.uint8)]).copy(); s = cairo.ImageSurface.create_for_data(out, cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
    if subs: comic_words(c, t)
    s.flush(); return out
if __name__ == '__main__':
    m = sys.argv[1]
    if m == 'test': [cv2.imwrite(f'out/p{float(f):05.2f}.png', render(int(round(float(f) * FPS * SLOWF)))[..., :3]) for f in sys.argv[2:]]
    elif m == 'chunk':
        p = subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgra -s 1080x1920 -r {FPS} -i - -c:v libx264 -preset veryfast -crf 17 -pix_fmt yuv420p {sys.argv[2]}'.split(), stdin=subprocess.PIPE); [p.stdin.write(render(f).tobytes()) for f in range(int(sys.argv[3]), int(sys.argv[4]))]; p.stdin.close(); p.wait()
    else:
        world(); n = 8; st = -(-N // n); jobs = [(i, i * st, min(N, (i + 1) * st)) for i in range(n)]; run = []; env = dict(os.environ, CHUNK='1', OMP_NUM_THREADS='1')
        for i, a, b in jobs:
            while sum(q.poll() is None for q in run) >= (os.cpu_count() or 2): __import__('time').sleep(.5)
            run.append(subprocess.Popen([sys.executable, __file__, 'chunk', f'out/_c{i}.mp4', str(a), str(b)], env=env))
        assert all(q.wait() == 0 for q in run); open('out/_c.txt', 'w').writelines(f"file '_c{i}.mp4'\n" for i in range(n)); subprocess.run('ffmpeg -v error -y -f concat -safe 0 -i out/_c.txt -c copy out/_silent_paper.mp4'.split(), check=True)
