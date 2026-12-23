"""INK 3: "NOBODY opens presents till 7!!" (till_seven). Christmas morning, 6:00 AM. Dad sits in the armchair by the tree on guard.
The kid tiptoes in -> CREAK -> "NOPE." The kid hooks a present with a toy fishing rod and reels it across the floor -> Dad's foot
-> "NOPE." The kid comes in as a walking present box (Santa hat): "...ho ho ho?" -> "NICE. TRY." The kid gives up at the stairs.
6:58: Dad, alone, looks at HIS present (the hooked one, at his feet)... "Just ONE peek..." RRRIP. He leans back happily -> the chair
tips into the gift tower -> it wobbles away, then comes back down on him (the smallest box lands on his head) -> the tree star spins,
an ornament rolls off. FLASH! The kid was watching: "CAUGHT YOU!!" Mom on the stairs: "It's 6:59." DONG - 7:00. The kid dives
for the presents. Dad, under the pile: "...Merry Christmas?"
One take. Stairs (x -900..-200) | hall arch + wall clock (150) | fireplace (420) | armchair (680..930) | gift tower (1060) |
tree (1380) | dawn window (1760..2080). Floor y = 0, wall seam y = -80. Rig + light: ink3.py. Comic words: bubble / sfx_word / tag."""
import sys, subprocess, os
from ink3 import *
from ink_hide3 import frame_
from ink_stayup import bubble, sfx_word, tag
from ink_forgot import box, rect, ln, vgrad, star5_
FPS = 30; T = 26.0; SLOWF = 1.3; N = int(T * SLOWF * FPS); SEAM = -80; TOP = -1820; X0, X1 = -900, 2200; SC = 1.25
STAIR0 = -200; CLOCK = (150, -1080); FIRE = 420; CHAIR = 790; PIV = (935, 0); TOWER = 1075; TREE = 1400; WIN = (1760, -1260, 330, 720)
GIFTX = 615; BOXX = 330; DSTAND = 548; KHOME = -110
CREAK, CAST, HOOK, REEL0, STOMP, BOX0, BOX1, POP, PUT, PICK, SHAKE, RIP, LEAN, TIP, FALL, FLASH, MOM0, DONG, RUN = 2.9, 6.0, 6.8, 7.0, 8.4, 10.1, 12.2, 12.7, 15.9, 17.4, 17.9, 18.8, 19.3, 19.55, 20.05, 21.15, 21.6, 24.35, 24.5
BUBBLES = [('DAD', -.3, 1.9, 'NOT till 7!!', 1), ('DAD', 3.05, 4.55, 'NOPE.', 0), ('KID', 4.75, 6.25, 'Plan B.', 0), ('DAD', 8.5, 10.0, 'NOPE.', 0),
           ('KID', 10.35, 11.85, 'Plan C.', 0), ('KID', 12.9, 14.4, '...ho ho ho?', 0), ('DAD', 14.55, 16.05, 'NICE. TRY.', 0), ('DAD', 17.25, 18.75, 'Just ONE peek...', 0),
           ('KID', FLASH + .1, FLASH + 1.6, 'CAUGHT YOU!!', 1), ('MOM', 22.85, 24.35, "It's 6:59.", 0), ('DAD', 24.5, T + 2, '...Merry Christmas?', 0)]
SFXW = [(CREAK, CREAK + 1.0, 'CREAK!', 'floor', -.1, 84), (RIP, RIP + 1.0, 'RRRIP!', 'gift', .1, 92), (FLASH, FLASH + .9, 'FLASH!', 'kid', -.08, 96), (DONG, DONG + 1.0, 'DONG!', 'clock', .08, 100)]
TAGS = [(-.3, 2.4, '6:00 AM'), (16.6, 18.6, '6:58 AM')]
SLOW = .5
BUBBLES2 = BUBBLES
SFXW = [(a, b + .5, s_, w, r, z) for a, b, s_, w, r, z in SFXW]
def _syl(s): return max(1, sum(1 for w in s.replace('.', ' ').replace('?', ' ').replace('!', ' ').replace('-', ' ').split() for _ in range(1 + (len(w) > 5))))
LINES = []
for w_, a, b, s_, sh in BUBBLES:
    k = _syl(s_); d = min(.26, (b - a - .4) / k); LINES.append((w_, a + .08, [d] * (k - 1) + [d * 1.6], [1.15 if sh else .85] * k))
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
def stair_y(x): return 0 if x > STAIR0 else max(-840, (x - STAIR0) * 105 / 95 - 52)

# ============================================================ props
def gift(c, x, yb, w, h, body, rib, a=0, flap=0, label=None):
    """a wrapped present standing on (x, yb); rotates about its centre"""
    c.save(); c.translate(x, yb - h / 2); c.rotate(a)
    inked(c, [(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)], body, 6, hard=True)
    c.save(); c.rectangle(-w / 2, -h / 2, w, h); c.clip()
    for i in range(int(w // 34) + 1):
        for j in range(int(h // 34) + 1): ell(c, -w / 2 + 17 + 34 * i + 8 * (j % 2), -h / 2 + 17 + 34 * j, 3.5, 3.5); fill(c, 'paper', .8)
    rect(c, -w * .08, -h / 2, w * .16, h, rib); rect(c, -w / 2, -h * .08, w, h * .16, rib); c.restore()
    if flap > 0:                                                                # the peeled corner: paper folds back, yellow light inside
        q = flap * min(w, h) * .55; poly(c, [(w / 2, h / 2), (w / 2 - q, h / 2), (w / 2, h / 2 - q)]); fill(c, mix('yellow', 'paper', .3)); ln(c, [(w / 2 - q, h / 2), (w / 2, h / 2 - q)], 5)
        inked(c, [(w / 2 - q, h / 2), (w / 2, h / 2 - q), (w / 2 + q * .45, h / 2 + q * .2)], mix(body, 'paper', .35), 5, hard=True)
    bw = min(w, 120) * .38
    for d in (-1, 1): inked(c, [(0, -h / 2), (d * bw * .9, -h / 2 - bw * .85), (d * bw * 1.25, -h / 2 - bw * .3)], rib, 5, k=.4)
    ell(c, 0, -h / 2 - 4, bw * .28 + 3, bw * .24 + 3); fill(c, 'ink'); ell(c, 0, -h / 2 - 4, bw * .28, bw * .24); fill(c, rib)
    if label:
        c.save(); c.translate(-w * .28, h * .12); c.rotate(-.12); box(c, -34, -20, 68, 40, 'paper', 4); c.select_font_face('Anton'); c.set_font_size(28); e = c.text_extents(label); c.move_to(-e.width / 2 - e.x_bearing, e.height / 2 - 1); c.set_source_rgb(*C['ink']); c.show_text(label); c.restore()
    c.restore()
DADGIFT = dict(w=150, h=118, body='orange', rib='teal', label='DAD')
def santa_hat(c, R):
    inked(c, [(-R * .95, -R * .78), (-R * .4, -R * 1.5), (R * .5, -R * 1.8), (R * 1.25, -R * 1.25), (R * .95, -R * .78)], 'brick', 6, k=.45)
    box(c, -R * 1.05, -R * .92, R * 2.1, R * .28, 'paper', 5); ell(c, R * 1.3, -R * 1.17, R * .24 + 4, R * .24 + 4); fill(c, 'ink'); ell(c, R * 1.3, -R * 1.17, R * .24, R * .24); fill(c, 'paper')
def rod(c, x, y, a):
    """toy fishing rod held at (x, y), pointing along angle a; returns the tip"""
    tx, ty = x + 300 * math.cos(a), y + 300 * math.sin(a); ln(c, [(x - 40 * math.cos(a), y - 40 * math.sin(a)), (tx, ty)], 13); ln(c, [(x - 40 * math.cos(a), y - 40 * math.sin(a)), (tx, ty)], 6, 'yellow')
    ell(c, x + 30 * math.cos(a), y + 30 * math.sin(a), 20, 20); fill(c, 'ink'); ell(c, x + 30 * math.cos(a), y + 30 * math.sin(a), 15, 15); fill(c, 'orange'); return tx, ty
def hook_(c, x, y):
    c.new_path(); c.arc(x, y + 14, 14, 0, math.pi); stroke(c, 7); ln(c, [(x + 14, y + 14), (x + 14, y - 14)], 7); ell(c, x + 14, y - 18, 10, 10); fill(c, 'orange')
def camera_(c, x, y):
    box(c, x - 58, y - 40, 116, 80, 'navy', 6); ell(c, x, y + 2, 26, 26); fill(c, 'ink'); ell(c, x, y + 2, 19, 19); fill(c, 'teal'); ell(c, x - 6, y - 4, 6, 6); fill(c, (1, 1, 1), .7); box(c, x + 22, y - 54, 30, 14, 'orange', 4)
def ornament(c, x, y, a=0, cl='orange'):
    ell(c, x, y, 25, 25); fill(c, 'ink'); ell(c, x, y, 20, 20); fill(c, cl); ln(c, [(x - 20 * math.cos(a), y - 20 * math.sin(a)), (x + 20 * math.cos(a), y + 20 * math.sin(a))], 5, 'yellow'); ell(c, x - 7, y - 8, 6, 5); fill(c, (1, 1, 1), .6)
def star_(c, x, y, r, a=0):
    c.save(); c.translate(x, y); c.rotate(a); star5_(c, 0, 0, r + 10, 'ink'); star5_(c, 0, 0, r, 'yellow'); c.restore()

# ============================================================ the painted world (static)
def tree_body(c, x):
    for m in range(5):
        b = -50 - 175 * m; q = 330 - 58 * m; P = [(x - q, b), (x - q * .55, b - 90), (x - q * .2, b - 250), (x, b - 300), (x + q * .2, b - 250), (x + q * .55, b - 90), (x + q, b)]; inked(c, P, mix('teal', 'ink', .28 + .06 * m), 8, k=.45)
        for k in range(-4, 5): ln(c, [(x + k * q * .2, b - 10), (x + k * q * .14, b - 70)], 4, mix('teal', 'paper', .25), .5)
        c.new_path(); c.move_to(x - q * .9, b - 40); c.curve_to(x - q * .3, b + 10, x + q * .3, b - 30, x + q * .9, b - 110); stroke(c, 10); c.new_path(); c.move_to(x - q * .9, b - 40); c.curve_to(x - q * .3, b + 10, x + q * .3, b - 30, x + q * .9, b - 110); stroke(c, 5, 'yellow')
    box(c, x - 60, -70, 120, 70, mix('brick', 'ink', .2), 6); ln(c, [(x - 60, -40), (x + 60, -40)], 5, 'paper')
PILE = [(TREE - 250, 120, 90, 'teal', 'yellow'), (TREE - 120, 100, 130, 'brick', 'paper'), (TREE + 60, 160, 80, 'yellow', 'brick'), (TREE + 210, 110, 110, 'navy', 'orange'), (TREE + 330, 90, 70, 'paper', 'teal')]
ORN = [(TREE + u, y, k) for k, (u, y) in enumerate(((-200, -120), (150, -170), (-90, -330), (110, -400), (-150, -520), (40, -560), (-60, -720), (90, -760), (-20, -900), (220, -270), (-240, -300)))]
def paint_world():
    w, h = int((X1 - X0) * SC), int((620 - TOP + 60) * SC); s = cairo.ImageSurface(cairo.FORMAT_RGB24, w, h); c = cairo.Context(s); c.scale(SC, SC); c.translate(-X0, -(TOP - 60))
    # ---- back wall: warm cream with soft teal stripes, picture rail, brick-pink wainscot
    vgrad(c, X0, TOP - 60, X1 - X0, SEAM - TOP + 60, mix(mix('paper', (1, 1, 1), .35), 'yellow', .06), mix('paper', 'orange', .08))
    for x in range(X0 + 40, X1, 150): rect(c, x, TOP - 60, 46, SEAM - TOP + 60, mix(mix('teal', 'paper', .78), (1, 1, 1), .2), .55)
    box(c, X0, -1540, X1 - X0, 30, mix('orange', 'brick', .3), 6)
    rect(c, X0, -470, X1 - X0, 390, mix('brick', 'paper', .62)); [box(c, x, -430, 200, 300, mix('brick', 'paper', .68), 4) for x in range(X0 + 30, X1, 240)]
    ln(c, [(X0, -470), (X1, -470)], 12); ln(c, [(X0, -474), (X1, -474)], 6, 'paper')
    # ---- hall arch on the left (upstairs door at the top), the staircase coming down to the left
    inked(c, [(X0, -1400), (-620, -1400), (-620, -860), (X0, -860)], mix('teal', 'paper', .55), 7, hard=True); box(c, -760, -1330, 110, 470, mix('orange', 'brick', .35), 6); ell(c, -670, -1090, 9, 9); fill(c, 'yellow')
    sx = STAIR0
    for k in range(8):
        y = -105 * (k + 1); x1 = sx - 95 * k; x0 = x1 - 95
        box(c, X0 - 20, y, x1 - X0 + 20, 105, mix('orange', 'paper', .42 - .02 * k), 5); box(c, x0 - 6, y - 14, x1 - x0 + 18, 18, mix('orange', 'brick', .35), 5)
    inked(c, [(STAIR0 + 10, 0), (STAIR0 + 10, -100), (X0 - 20, -100 - (STAIR0 + 10 - X0 + 20) * 105 / 95), (X0 - 20, 0)], mix('brick', 'paper', .45), 0, hard=True) if False else None
    for k in range(8):                                                               # balusters + rail
        x = sx - 95 * k - 47; y = -105 * (k + 1); ln(c, [(x, y), (x, y - 330)], 14); ln(c, [(x, y), (x, y - 330)], 7, 'paper')
    ln(c, [(sx + 40, -420), (sx - 95 * 8, -105 * 8 - 410)], 26); ln(c, [(sx + 40, -420), (sx - 95 * 8, -105 * 8 - 410)], 15, mix('brick', 'ink', .15))
    box(c, sx + 10, -480, 60, 480, mix('brick', 'ink', .1), 7); ell(c, sx + 40, -500, 40, 30); fill(c, 'ink'); ell(c, sx + 40, -500, 33, 23); fill(c, 'yellow')
    # garland on the banister
    for k in range(9): ell(c, sx + 20 - 85 * k, -440 - 100 * k * 85 / 95 * .9, 16, 16); fill(c, ('orange', 'yellow', 'paper')[k % 3])
    # ---- the wall clock (hands are live)
    x, y = CLOCK; ell(c, x, y, 140, 140); fill(c, 'ink'); ell(c, x, y, 128, 128); fill(c, mix('orange', 'brick', .35)); ell(c, x, y, 108, 108); fill(c, 'ink'); ell(c, x, y, 100, 100); fill(c, (1, .98, .93))
    for k in range(12): a = k * math.pi / 6; ln(c, [(x + 82 * math.sin(a), y - 82 * math.cos(a)), (x + 94 * math.sin(a), y - 94 * math.cos(a))], 8 if k % 3 == 0 else 4)
    c.select_font_face('Anton'); c.set_font_size(30); e = c.text_extents('7'); a = 7 * math.pi / 6; c.move_to(x + 62 * math.sin(a) - e.width / 2, y - 62 * math.cos(a) + e.height / 2); c.set_source_rgb(*C['brick']); c.show_text('7')
    ell(c, x + 2, y + 210, 18, 18); fill(c, 'ink') if False else None
    # ---- pictures
    frame_(c, -420, -1180, 140, 170, 0); frame_(c, 620, -1180, 160, 120, 1); frame_(c, 1050, -1120, 110, 140, 2)
    # ---- fireplace with stockings (fire is live)
    f = FIRE; box(c, f - 230, -720, 460, 640, mix('brick', 'paper', .25), 8)
    for j in range(5):
        for i in range(6): box(c, f - 230 + 77 * i - 38 * (j % 2), -720 + 128 * j, 77, 128, mix('brick', 'paper', .2 + .08 * ((i + j) % 2)), 3)
    box(c, f - 140, -430, 280, 350, mix('ink', 'navy', .3), 7); box(c, f - 270, -760, 540, 50, mix('orange', 'brick', .4), 7)
    for k, cl in enumerate(('teal', 'yellow', 'orange')):
        sx_ = f - 170 + 170 * k; inked(c, [(sx_ - 34, -712), (sx_ + 34, -712), (sx_ + 34, -580), (sx_ + 64, -550), (sx_ + 50, -515), (sx_ - 10, -530), (sx_ - 34, -570)], cl, 6, k=.35); box(c, sx_ - 40, -718, 80, 34, 'paper', 5)
    for k in range(7): ell(c, f - 250 + 83 * k, -770 + 12 * math.sin(k * 1.3), 14, 14); fill(c, ('yellow', 'orange', 'paper')[k % 3])
    # ---- the dawn window (sunrise over snowy hills)
    x, y, ww, wh = WIN; box(c, x - 34, y - 34, ww + 68, wh + 68, 'paper', 8)
    vgrad(c, x, y, ww, wh, mix(mix('teal', 'paper', .55), (1, 1, 1), .2), mix(mix('orange', 'paper', .45), 'yellow', .35)); c.save(); c.rectangle(x, y, ww, wh); c.clip()
    ell(c, x + ww * .6, y + wh - 170, 95, 95); fill(c, mix('yellow', 'paper', .35)); ell(c, x + ww * .6, y + wh - 170, 70, 70); fill(c, mix('yellow', (1, 1, 1), .3))
    for k, (hx_, hy_) in enumerate(((x - 60, y + wh - 190), (x + 180, y + wh - 150), (x + 360, y + wh - 210))): smooth(c, [(hx_ - 200, y + wh + 20), (hx_ - 60, hy_), (hx_ + 120, hy_ + 20), (hx_ + 260, y + wh + 20)], k=.6); fill(c, mix((.97, .98, 1), 'teal', .08 * k))
    px = x + 70; q = 170; [(poly(c, [(px - q * (.42 - .1 * m), y + wh - 40 - q * .55 * m), (px, y + wh - 40 - q * (.55 * m + .85)), (px + q * (.42 - .1 * m), y + wh - 40 - q * .55 * m)]), fill(c, mix('teal', 'ink', .3))) for m in range(3)]
    c.restore()
    ln(c, [(x + ww / 2, y), (x + ww / 2, y + wh)], 14); ln(c, [(x + ww / 2, y), (x + ww / 2, y + wh)], 8, 'paper'); ln(c, [(x, y + wh * .45), (x + ww, y + wh * .45)], 14); ln(c, [(x, y + wh * .45), (x + ww, y + wh * .45)], 8, 'paper')
    for k in range(2): ln(c, [(x + 30 + 170 * k, y + 70), (x + 90 + 170 * k, y + 20)], 6, (1, 1, 1), .4)
    for e, x_ in ((-1, x - 40), (1, x + ww + 40)): inked(c, [(x_ - 50 * (e < 0) - 10, y - 60), (x_ + 50 * (e > 0) + 10, y - 60), (x_ + e * 20 + 30 * (e > 0), y + wh + 40), (x_ - 70 * (e < 0) + e * 10, y + wh + 50)], 'teal', 6, k=.25)
    box(c, x - 60, y - 70, ww + 120, 26, mix('orange', 'brick', .4), 6); box(c, x - 50, y + wh + 20, ww + 100, 30, 'paper', 7)
    # ---- the tree + the presents under it
    tree_body(c, TREE)
    for gx, gw, gh, b_, r_ in PILE: gift(c, gx, 0, gw, gh, b_, r_)
    # ---- floor: warm planks + a round rug in front of the fireplace
    vgrad(c, X0, SEAM, X1 - X0, 700, mix('orange', 'paper', .5), mix('orange', 'paper', .38)); ys = [SEAM + 700 * (k / 10) ** 1.5 for k in range(11)]
    for j in range(10):
        ln(c, [(X0, ys[j]), (X1, ys[j])], 3, 'ink', .3)
        for i in range(-1, 15): x_ = X0 + 240 * i + (j % 3) * 80 - 25 * j; ln(c, [(x_, ys[j]), (x_ - 8, ys[j + 1])], 3, 'ink', .25)
    ln(c, [(X0, SEAM), (X1, SEAM)], 8)
    for k in range(8): y = -105 * (k + 1); x1 = STAIR0 - 95 * k; box(c, x1 - 95, y, 95 + 8, 105, mix('orange', 'paper', .45 - .02 * k), 5)   # stair fronts over the floor line
    ell(c, 450, 40, 560, 70); fill(c, 'ink'); ell(c, 450, 40, 550, 62); fill(c, mix('teal', 'paper', .45)); ell(c, 450, 40, 490, 50); stroke(c, 10, 'yellow'); ell(c, 450, 40, 420, 40); stroke(c, 6, 'paper', .7)
    ell(c, TREE, 4, 360, 18); fill(c, 'ink', .14)
    s.flush(); A = np.ndarray((h, s.get_stride() // 4, 4), np.uint8, s.get_data())[:, :w, :3].astype(np.float32)
    # ---- light: high soft base, warm dawn from the window, tree + fire pools
    k = 8; gx, gy = np.meshgrid(np.arange(0, w, k) / SC + X0, np.arange(0, h, k) / SC + TOP - 60); L = np.zeros(gx.shape + (3,), np.float32); L[:] = (1.0, .98, .96)
    def pool(x, y, rx, ry, a, cl): d = np.hypot((gx - x) / rx, (gy - y) / ry); L[:] = L + (np.exp(-d * d * 1.6) * a)[..., None] * np.array(cl[::-1], np.float32)
    pool(WIN[0] + WIN[2] / 2, -800, 600, 700, .2, (1, .85, .6)); pool(TREE, -500, 380, 520, .16, (1, .85, .5)); pool(FIRE, -250, 360, 300, .18, (1, .7, .4)); pool(-300, -700, 500, 500, .06, (.85, .95, 1))
    L *= (1 - .1 * np.clip((-1300 - gy) / 500, 0, 1))[..., None]; L *= (1 - .16 * np.exp(-((gy - SEAM) / 30) ** 2))[..., None]
    n = np.random.default_rng(3).normal(0, 1, (h // 3 + 2, w // 3 + 2)).astype(np.float32); n = cv2.resize(cv2.GaussianBlur(n, (0, 0), 1.2), (w, h)) * 6
    A = A * cv2.resize(cv2.GaussianBlur(L, (0, 0), 3), (w, h), interpolation=cv2.INTER_CUBIC) + n[..., None]
    return np.clip(A, 0, 255).astype(np.uint8)
def world():
    f = 'out/world_seven.npy'
    if not os.path.exists(f) or os.path.getmtime(f) < os.path.getmtime(__file__) and not os.environ.get('CHUNK'): np.save(f, paint_world())
    return np.load(f, mmap_mode='r')

# ============================================================ where everybody is
def kid_x(t): return glide(t, [(0, -20), (2.8, 330), (4.7, 330), (5.6, KHOME), (BOX0, KHOME), (BOX1, BOXX), (PUT, BOXX), (PUT + .4, 200), (17.1, KHOME), (RUN, KHOME), (RUN + 1.2, 470), (T, 470)])
def kid_y(t):
    if PUT < t < PUT + .4: return -170 * math.sin(math.pi * seg(t, PUT, PUT + .4))
    if POP < t < PUT: return -105 * spring(t - POP, .25, .45)
    if RUN + 1.0 < t < RUN + 1.3: return -60 * math.sin(math.pi * seg(t, RUN + 1.0, RUN + 1.3))
    return 0
def dad_x(t): return glide(t, [(0, CHAIR), (11.9, CHAIR), (12.6, DSTAND), (PUT, DSTAND), (16.6, CHAIR), (T, CHAIR)])
def dad_y(t): return 0
def mom_x(t): return glide(t, [(0, -880), (MOM0, -880), (MOM0 + 1.1, -352), (T, -352)])
def mom_y(t): return stair_y(mom_x(t))
def tipa(t):
    """the armchair tipping back (radians, clockwise about the back-bottom corner)"""
    return .3 * spring(t - TIP, .3, .5) if t > TIP else 0
def rot_pt(p, a):
    x, y = p[0] - PIV[0], p[1] - PIV[1]; return PIV[0] + x * math.cos(a) - y * math.sin(a), PIV[1] + x * math.sin(a) + y * math.cos(a)
WD, WM, WK = Walker(dad_x, T, DAD['cyc'] * .8), Walker(mom_x, T, MOM['cyc']), Walker(kid_x, T, 118)
SIT = dict(crouch=.34, lean=.12, fw=8, flx=-95, frx=-110, yaw=-.6, px=-1)
STAND = dict(crouch=0, lean=-.05, flx=0, frx=0, fw=10)
DK = Track({**BASE, **SIT, 'py': 0, 'open': 1.0, 'brow': -.6, 'bh': .2, 'ms': -.2, 'mw': .34, 'lx': 40, 'ly': 70, 'rx': -40, 'ry': 60, 'lg': .9, 'rg': .9}, [
    (.0, dict(brow=-.8, ms=-.35), .2), (1.9, dict(open=.55, brow=-.5, ms=-.1, py=.1), .4), (CREAK, dict(open=1.25, brow=.2, bh=.5, lean=.02, yaw=-.75, lx=-120, ly=-40, lg=.3), .15),
    (4.6, dict(open=.8, brow=-.5, bh=.1, lx=40, ly=70, lg=.9, lean=.12, yaw=-.6), .35), (CAST + .3, dict(py=-.6, open=1.1, brow=.1), .3), (HOOK, dict(yaw=.3, px=1, py=.2), .25),
    (REEL0 + .4, dict(yaw=.55, px=1, py=.6, open=1.25, brow=.3, bh=.6), .25), (STOMP - .3, dict(yaw=-.4, px=-1, py=.8, lean=-.05, flx=-170, fly=-70), .2),
    (STOMP, dict(flx=-205, fly=0, open=.8, brow=-.7, bh=0, ms=-.3, lean=.05), .1), (9.6, dict(yaw=-.6, px=-1, py=0, flx=-95, open=.7, lean=.12), .4),
    (BOX0 + .8, dict(py=-.2, open=1.05, brow=-.2, ms=.1), .3), (11.9, dict(**STAND, yaw=-.85, lx=60, ly=40, rx=-60, ry=40, lg=.5, rg=.5), .3),
    (BOX1 + .4, dict(lean=-.2, py=.6, open=.9, brow=-.4, ms=-.2, lx=-40, ly=60, rx=40, ry=60), .3), (POP + .05, dict(lean=-.04, open=1.3, brow=.3, bh=.6, py=.2, ms=-.1), .15),
    (14.5, dict(open=.75, brow=-.7, bh=0, ms=-.4, lx=-210, ly=-40, lg=.15, py=0), .25), (PUT, dict(lx=40, ly=70, lg=.6, open=.9, ms=-.2), .3),
    (PUT + .1, dict(yaw=.7, px=1), .25), (16.55, dict(**SIT, ms=.1, brow=-.3, open=.85), .3), (16.8, dict(yaw=-.6, px=-1), .3),
    (17.0, dict(py=.9, px=-.6, open=1.0, brow=.2, bh=.4, ms=.2), .3), (PICK - .2, dict(lean=-.18, crouch=.4), .3), (PICK + .3, dict(lean=.1, crouch=.34, py=.2, px=-.2, yaw=-.4, ms=.5, open=1.1, brow=.4, bh=.7), .3),
    (SHAKE + .7, dict(yaw=-.8, px=-1, py=-.2, open=1.0, ms=.4), .2), (SHAKE + 1.0, dict(yaw=-.3, px=.2, py=.4, ms=.6, blush=.4), .25),
    (RIP + .05, dict(open=1.35, brow=.6, bh=1, ms=.7, mw=.4), .15), (LEAN, dict(lean=.35, yaw=-.4, py=-.6, open=.5, ms=.9, brow=.4, bh=.3), .35),
    (FALL, dict(open=1.4, brow=.7, bh=1, ms=-.4, mo=.3, py=-1, blush=0), .12), (20.6, dict(mo=0, open=.9, ms=-.2, brow=-.2, bh=.3, py=0, yaw=-.6, px=-1), .3),
    (FLASH, dict(open=1.45, brow=.6, bh=1, ms=-.5, mo=.15), .12), (21.8, dict(mo=0, open=1.0, ms=-.3, brow=-.2), .3),
    (22.9, dict(py=-.5, open=1.1, brow=.4, bh=.6, ms=-.4), .3), (24.4, dict(open=.85, ms=.3, brow=.4, bh=.5, blush=.6, py=0), .3)])
KK = Track({**BASE, 'crouch': .14, 'lean': .1, 'fw': 14, 'yaw': .8, 'px': 1, 'py': 0, 'open': 1.3, 'ms': -.1, 'mw': .32, 'brow': .3, 'bh': .5, 'lx': -40, 'ly': -60, 'rx': 50, 'ry': -50, 'lg': .2, 'rg': .2}, [
    (CREAK, dict(open=1.5, brow=.7, bh=1, ms=-.5, mw=.36, crouch=.05, lean=0), .12), (3.4, dict(px=1, py=0, open=1.2), .3),
    (4.7, dict(yaw=-.8, px=-1, crouch=0, lean=-.04, lx=-40, ly=80, rx=40, ry=80, lg=.55, rg=.55, open=.8, brow=-.5, bh=0, ms=-.4), .3),
    (5.7, dict(yaw=.8, px=1, py=-.2, open=1.15, brow=.4, bh=.4, ms=.5), .3), (CAST - .25, dict(rx=-60, ry=-150, rg=.9, lean=-.08), .2), (CAST, dict(rx=110, ry=-90, lean=.1), .12),
    (REEL0, dict(rx=40, ry=10, lx=20, ly=-10, lg=.9, ms=.7), .25), (STOMP + .1, dict(open=1.3, brow=-.6, bh=0, ms=-.5, lean=-.02), .2), (9.9, dict(rx=60, ry=90, lx=-50, ly=90, rg=.5, lg=.5, open=.8), .3),
    (BOX0 - .1, dict(crouch=.3, lean=.05, lx=-50, ly=-40, rx=50, ry=-40, open=1.2, ms=.4, brow=.2), .25),
    (POP, dict(crouch=0, lean=0, lx=-80, ly=-110, rx=80, ry=-110, open=1.15, ms=.6, mw=.36, brow=.5, bh=.7, py=-.3), .2), (14.4, dict(open=1.0, ms=.2, py=-.6), .3),
    (14.7, dict(open=.75, ms=-.3, brow=-.6, bh=0, lx=-40, ly=80, rx=40, ry=80), .3), (PUT - .05, dict(yaw=-.8, px=-1, py=0), .2),
    (17.15, dict(yaw=-.95, px=-1, py=.8, crouch=.12, lean=-.1, lx=30, ly=40, rx=-30, ry=40, lg=.9, rg=.9, open=.7, ms=-.5, brow=-.7), .4),
    (20.55, dict(yaw=.6, px=1, py=-.1, crouch=0, lean=0, lx=50, ly=-150, rx=110, ry=-150, lg=.9, rg=.9, open=1.1, ms=.6, brow=.4, bh=.5), .25),
    (FLASH + .4, dict(lx=-20, ly=40, rx=90, ry=-40, open=1.25, ms=.8, mw=.38, brow=.6, bh=.8), .25), (22.9, dict(py=-.6, px=-.6, yaw=-.4), .3), (24.3, dict(yaw=.8, px=1, py=0, open=1.4, ms=.8, lean=.1, lx=-120, ly=-160, rx=120, ry=-160, lg=.1, rg=.1), .25)])
MK = Track({**BASE, 'yaw': .5, 'px': 1, 'py': .4, 'open': .85, 'ms': .1, 'brow': -.2, 'bh': .2, 'lx': 60, 'ly': -10, 'rx': -60, 'ry': -10, 'lg': .9, 'rg': .9}, [
    (MOM0 + 1.0, dict(yaw=.35, py=.5, open=.75, ms=.25, brow=-.1), .3), (DONG, dict(py=-.6, px=-.6, open=1.0, ms=.4), .3)])
def fin(P, who, t, W_, sw=1.0):
    ft, w, bob, sg, v = W_(t); p = dict(P); p['mo'] = max(p['mo'], talk(who, t) * .62); p['dy'] += (6 * bob - 3 * w) * (1 if who != 'KID' else .8); p['lean'] += .00012 * v * (1 - .3 * w); p['sq'] += .007 * math.sin(t * 2.3 + ord(who[0])) * (1 - w)
    if sw and p['ly'] > 45: p['lx'] += 46 * sg * sw; p['ly'] -= 10 * abs(sg) * sw
    if sw and p['ry'] > 45: p['rx'] -= 46 * sg * sw; p['ry'] -= 10 * abs(sg) * sw
    o = {'MOM': 0, 'KID': 1.3, 'DAD': 2.2}[who]; b = (t + o) % 2.9
    if b < .13 and .5 < p['open'] < 1.3: p['open'] *= abs(b / .065 - 1)
    return p, ft
def dad_p(t):
    p, ft = fin(DK(t), 'DAD', t, WD)
    if p['crouch'] > .2: p['dy'] += 2 * math.sin(t * 2.2)                       # seated breathing
    if SHAKE < t < SHAKE + .6: p['dy'] += 4 * math.sin(t * 40)
    return p, ft
def kid_p(t):
    p, ft = fin(KK(t), 'KID', t, WK, .7)
    if t < 2.8: ph = t * 2.4; p['dy'] -= 10 * abs(math.sin(ph * math.pi))                 # big careful tiptoes
    if BOX0 < t < BOX1: p['dy'] -= 6 * abs(math.sin(t * 9))
    return p, ft
def mom_p(t): return fin(MK(t), 'MOM', t, WM)
def lag(ch, pf, xf, yf, t):
    a = geom(ch, pf(t)[0], xf(t), yf(t))['head']; b = geom(ch, pf(t - .07)[0], xf(t - .07), yf(t - .07))['head']; return (b[0] - a[0]) / 110, (b[1] - a[1]) / 110
def dhead(t): return rot_pt(geom(DAD, dad_p(t)[0], dad_x(t), dad_y(t))['head'], tipa(t))
def khead(t): return geom(KID, kid_p(t)[0], kid_x(t), kid_y(t))['head']
def mhead(t): return geom(MOM, mom_p(t)[0], mom_x(t), mom_y(t))['head']
def khands(t): return hands_world(KID, kid_p(t)[0], kid_x(t), kid_y(t))

# ---- props over time
def hook_state(t):
    """(hook x, y) or None"""
    if t < CAST: return None
    g = dadgift_state(t)
    if t < HOOK:
        tip = rod_tip(CAST); x, y, u = arc(t, CAST, HOOK, tip, (TREE - 175, -150), 420); return x, y
    if t < STOMP + .25: return g[0], g[1] - DADGIFT['h'] - 14
    return None
def dadgift_state(t):
    """bottom-centre x, y, angle, flap; 'hand' when Dad holds it"""
    x0 = TREE - 175
    if t < REEL0: return x0, 0, 0, 0, False
    if t < STOMP: u = seg(t, REEL0, STOMP) ** 1.3; return lerp(x0, GIFTX, u), -6 * abs(math.sin(t * 14)) * (u < .97), -.05 * math.sin(t * 9) * (1 - u), 0, False
    if t < PICK: return GIFTX, 0, 0, 0, False
    return None, None, 0, seg(t, RIP, RIP + .25), True
def rod_tip(t):
    h = khands(t)[1]; return h[0] + 300 * math.cos(rod_ang(t)), h[1] + 300 * math.sin(rod_ang(t))
def rod_ang(t):
    if t < CAST - .25: return -1.1
    if t < CAST: return lerp(-1.1, -2.3, seg(t, CAST - .25, CAST))
    if t < REEL0: return lerp(-2.3, -.6, seg(t, CAST, CAST + .15))
    return -.6 + .12 * math.sin(t * 12) * (t < STOMP)
def box_state(t):
    """the kid's present-box: centre-bottom x, y, angle"""
    if t < BOX0 - .3: return None
    if t < BOX1: return kid_x(t), -20 + kid_p(t)[0]['dy'] * .5, .05 * math.sin(t * 9)
    if t < PUT + .1: return BOXX, -20, 0
    u = spring(t - PUT - .1, .3, .5); return BOXX, -20, -1.57 * min(1, u)
BOXW, BOXH = 230, 330
TWR = [(TOWER, 0, 170, 110, 'teal', 'yellow'), (TOWER + 6, -110, 150, 100, 'brick', 'paper'), (TOWER - 4, -210, 130, 90, 'yellow', 'brick'), (TOWER + 8, -300, 110, 80, 'navy', 'orange'), (TOWER, -380, 80, 70, 'paper', 'teal')]
def tower_state(t, i):
    """each tower box: x, bottom y, angle. Bumped at TIP: sways right, then comes down on Dad"""
    x, y, w, h, b_, r_ = TWR[i]
    if t < TIP + .05: return x, y, 0
    sway = .14 * math.sin(math.pi * seg(t, TIP + .05, FALL)) * (1 + .3 * i)
    if t < FALL: return x + sway * (-y + h / 2) * .5, y, sway
    # land spots: on/around Dad (the smallest one on his head)
    a = tipa(t); hd = dhead(t); lap = rot_pt((CHAIR - 40, -170), a)
    spots = [(CHAIR - 250, 0, -.15), (lap[0] - 50, lap[1] + 40, .25), (CHAIR - 120, 0, -.3), (CHAIR - 400, 0, .1), (hd[0] + 4, hd[1] - DAD['R'] * .78, -.2 + a)]
    d = .35 + .06 * (4 - i); t0 = FALL + .04 * (4 - i); sx, sy, ga = spots[i]
    if t < t0: return x, y, 0
    X, Y, u = arc(t, t0, t0 + d, (x, y), (sx, sy), 160 + 40 * i)
    if i == 4 and u >= 1: X, Y = hd[0] + 4, hd[1] - DAD['R'] * .78
    return X, Y, lerp(0, ga + (1.2 if i == 2 else 0), u) + (-1.2 if i == 2 and u >= 1 else 0)
def star_rot(t): return 0 if t < TIP + .2 else 9 * (1 - math.exp(-(t - TIP - .2) * 1.6))
def orn_pos(t):
    x0, y0 = TREE + 220, -270
    if t < TIP + .4: return x0, y0 + 30, 0
    if t < TIP + .75: u = seg(t, TIP + .4, TIP + .75) ** 1.6; return x0 - 10 * u, lerp(y0 + 30, -25, u), 0
    u = 1 - (1 - clamp((t - TIP - .75) / 1.2)) ** 2; x = lerp(x0 - 10, TREE + 520, u); return x, -25 - 40 * abs(math.sin(math.pi * clamp((t - TIP - .75) / .35))) * (t < TIP + 1.1), (x - x0) / 25
def clock_min(t): return glide(t, [(0, 0), (16.6, 0), (16.7, 58), (MOM0, 58), (MOM0 + .1, 59), (DONG - .05, 59), (DONG, 60), (T, 60)])

# ============================================================ camera
CAMX = [(0, 440), (2.8, 470), (4.7, 450), (5.6, 300), (6.0, 330), (6.8, 850), (7.4, 860), (8.4, 680), (9.9, 660), (10.4, 330), (12.2, 390), (15.8, 400), (16.7, 600),
        (17.4, 690), (18.8, 700), (19.6, 820), (20.4, 800), (20.95, 370), (22.4, 170), (23.6, 160), (24.4, 470), (25.1, 560), (T, 590)]
CAMZ = [(0, 1.12), (2.8, 1.14), (4.7, 1.16), (5.6, 1.1), (6.8, 1.0), (8.4, 1.08), (9.9, 1.1), (10.4, 1.08), (12.2, 1.16), (15.8, 1.16), (16.7, 1.12), (17.4, 1.28), (18.8, 1.32),
        (19.6, 1.08), (20.4, 1.04), (20.95, 1.06), (22.4, 1.0), (24.3, 1.02), (T, 1.08)]
HITS = ((STOMP, .2), (TIP + .1, .3), (FALL + .35, .35), (FLASH, .15), (DONG, .12))
ZOOM = .84
def camera(t):
    z = spline(t, CAMZ) * ZOOM; q = sum(a * math.exp(-(t - t0) * 7) for t0, a in HITS if t >= t0); z *= 1 + .014 * q; y = -560 / z
    cx = clamp(spline(t, CAMX) + 5 * math.sin(t * .7), X0 + 545 / z, X1 - 545 / z)
    return Cam(cx, y, z, 3 * q * math.sin(t * 53), 3 * q * math.sin(t * 44 + 1))

# ============================================================ live parts of the set
def clock_live(c, t):
    x, y = CLOCK; m = clock_min(t); am = m / 60 * 2 * math.pi; ah = (6 + m / 60) / 12 * 2 * math.pi; sw = .06 * math.sin((t - DONG) * 8) * math.exp(-(t - DONG) * 2) if t > DONG else 0
    ln(c, [(x, y), (x + 52 * math.sin(ah), y - 52 * math.cos(ah))], 11); ln(c, [(x, y), (x + 80 * math.sin(am + sw), y - 80 * math.cos(am + sw))], 7, 'brick'); ell(c, x, y, 10, 10); fill(c, 'ink')
    # pendulum under the clock
    a = .25 * math.sin(t * 2.4 * math.pi / 2); px, py = x + 170 * math.sin(a), y + 150 + 170 * math.cos(a); ln(c, [(x, y + 140), (px, py)], 8); ell(c, px, py, 26, 26); fill(c, 'ink'); ell(c, px, py, 20, 20); fill(c, 'yellow')
def fire_live(c, t):
    f = FIRE
    for k in range(5):
        u = f - 100 + 50 * k; hgt = 120 + 50 * math.sin(t * 5 + k * 1.7) + 30 * (k == 2); smooth(c, [(u - 34, -90), (u - 20, -90 - hgt * .5), (u + 4 * math.sin(t * 6 + k), -90 - hgt), (u + 22, -90 - hgt * .45), (u + 34, -90)], k=.5); fill(c, ('orange', 'yellow')[k % 2], .95)
    box(c, f - 120, -110, 240, 30, mix('brick', 'ink', .4), 5)
def tree_live(c, t):
    for x, y, k in ORN:
        sw = .0 if t < TIP + .2 else .35 * math.exp(-(t - TIP - .2) * 1.2) * math.sin((t - TIP - .2) * 9 + k)
        ln(c, [(x, y - 30), (x + 30 * sw, y)], 3)
        if k != 9: ornament(c, x + 30 * sw, y + 4, sw, ('orange', 'brick', 'yellow')[k % 3])
    star_(c, TREE, -1000, 56, star_rot(t))
def chair_back(c):
    inked(c, [(CHAIR + 60, -120), (CHAIR + 70, -540), (CHAIR + 105, -590), (CHAIR + 150, -560), (CHAIR + 155, -40), (CHAIR + 60, -40)], mix('teal', 'navy', .3), 8, k=.3)
    for k in range(4): ln(c, [(CHAIR + 88, -500 + 110 * k), (CHAIR + 128, -500 + 110 * k)], 5, mix('teal', 'paper', .35), .7)
    box(c, CHAIR - 150, -150, 260, 70, mix('teal', 'navy', .15), 7)                       # seat cushion
def chair_front(c):
    """the near arm + side panel of the armchair (covers Dad's thighs)"""
    col_ = mix('teal', 'navy', .22)
    inked(c, [(CHAIR - 165, -40), (CHAIR - 175, -215), (CHAIR - 140, -255), (CHAIR - 95, -235), (CHAIR - 95, -165), (CHAIR + 130, -165), (CHAIR + 150, -40)], col_, 8, k=.25)
    ell(c, CHAIR - 135, -228, 40, 30); fill(c, 'ink'); ell(c, CHAIR - 135, -228, 32, 22); fill(c, mix(col_, 'paper', .25))
    for k in range(3): ln(c, [(CHAIR - 60 + 60 * k, -150), (CHAIR - 40 + 60 * k, -60)], 4, mix(col_, 'paper', .3), .6)
    for x in (CHAIR - 150, CHAIR + 130): box(c, x - 12, -42, 24, 42, mix('orange', 'brick', .5), 5)

# ============================================================ effects
def fx(c, t):
    def rays(t0, x, y, r0, r1, n=9, cl='yellow', d=.32, a0=-2.9, a1=-.24):
        u = (t - t0) / d
        if 0 < u < 1:
            for k in range(n): a = lerp(a0, a1, k / (n - 1)); p0 = lerp(r0, r1, ease(u)); p1 = lerp(r0, r1, ease(min(1, u * 1.7))) + 10; [ln(c, [(x + p0 * math.cos(a), y + p0 * math.sin(a)), (x + p1 * math.cos(a), y + p1 * math.sin(a))], w * (1 - u * .6), q) for w, q in ((15, 'ink'), (8, cl))]
    def dust(t0, x, y, n=8, s=1, d=.55):
        u = (t - t0) / d
        if 0 < u < 1:
            for k in range(n): r = random.Random(k + int(t0 * 10)); a = -math.pi * r.random(); q = 110 * s * (1 - (1 - u) ** 2) * r.uniform(.5, 1.2); R = 26 * s * r.uniform(.5, 1) * (1 - u); ell(c, x + q * 1.6 * math.cos(a), y + q * .5 * math.sin(a), R + 3, R + 3); fill(c, 'ink', .6 * (1 - u)); ell(c, x + q * 1.6 * math.cos(a), y + q * .5 * math.sin(a), R, R); fill(c, 'paper', .9)
    d = dhead(t); k = khead(t)
    rays(CREAK + .05, k[0], k[1] - 20, 90, 150, 7); rays(CREAK + .1, d[0], d[1] - 20, 100, 160, 7, 'paper'); rays(POP + .05, k[0], k[1] - 30, 100, 170, 9)
    rays(RIP + .05, d[0], d[1] - 20, 100, 160, 7, 'paper'); rays(FLASH + .05, d[0], d[1] - 20, 110, 180, 9)
    dust(STOMP, GIFTX - 40, -10, 6, .5); dust(FALL + .4, CHAIR - 60, -40, 8, .7); dust(PUT + .4, BOXX + 120, -10, 5, .45)
    if CREAK - .05 < t < CREAK + .5:                                            # the floorboard: a little bend line under the kid
        x = kid_x(CREAK); [ln(c, [(x - 60 + 20 * j, 18), (x - 50 + 20 * j, 4)], 5, 'ink', .7) for j in range(6)]
    # the fishing line + hook
    if CAST - .25 < t < 9.9:
        tip = rod_tip(t); hs = hook_state(t)
        if hs:
            sag = 0 if t > REEL0 else 60 * seg(t, HOOK, HOOK + .2)
            c.new_path(); c.move_to(*tip); c.curve_to(tip[0] + 100, tip[1] + sag, hs[0] - 80, hs[1] - 30 + sag, hs[0] + 14, hs[1] - 18); stroke(c, 3); hook_(c, *hs)
        elif t > STOMP:                                                          # snapped: the line curls back to the rod
            u = seg(t, STOMP + .25, STOMP + .7); c.new_path(); c.move_to(*tip); c.curve_to(tip[0] + 120 * (1 - u), tip[1] + 80, tip[0] + 60, tip[1] + 200 * (1 - u) + 40, tip[0] + 20, tip[1] + 60); stroke(c, 3)
    # shaking marks around Dad's present
    if SHAKE < t < SHAKE + .7:
        g = dad_gift_world(t)
        for e in (-1, 1): [ln(c, [(g[0] + e * (110 + 20 * j), g[1] - 80 + 26 * j), (g[0] + e * (140 + 20 * j), g[1] - 90 + 26 * j)], 6, 'ink', .8) for j in range(3)]
    # the camera flash
    if FLASH - .02 < t < FLASH + .5:
        h = khands(t); cx_ = (h[0][0] + h[1][0]) / 2; u = seg(t, FLASH, FLASH + .5)
        for j in range(12): a = j * math.pi / 6; ln(c, [(cx_ + 60 * math.cos(a), h[0][1] - 20 + 60 * math.sin(a)), (cx_ + (120 + 200 * u) * math.cos(a), h[0][1] - 20 + (120 + 200 * u) * math.sin(a))], 10 * (1 - u) + 2, 'yellow')
def gift_hold(t):
    u = seg(t, PICK - .1, PICK + .35); gy = lerp(-60, -240, u); gx = lerp(GIFTX + 20, CHAIR - 70, u) + (14 * math.sin(t * 38) if SHAKE < t < SHAKE + .6 else 0)
    return {'l': (gx - 80, gy - 40), 'r': (gx + 80, gy - 50)}
def dad_gift_world(t):
    """where Dad's present is while he holds it (between his hands)"""
    h = gift_hold(t); return rot_pt(((h['l'][0] + h['r'][0]) / 2, max(h['l'][1], h['r'][1]) + 20), tipa(t))

# ============================================================ frame
BG = None
BULBS = [(random.Random(k).uniform(-1, 1), k) for k in range(18)]
def render_t(t):
    global BG
    if BG is None: BG = world()
    cam = camera(t); z = cam.z; x0, y0 = cam.cx - (W / 2 + cam.sx) / z, cam.cy - (H / 2 + cam.sy) / z; k = SC / z; M_ = np.float32([[k, 0, (x0 - X0) * SC], [0, k, (y0 - TOP + 60) * SC]]); out = cv2.warpAffine(BG, M_, (W, H), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE).astype(np.float32); vis = lambda a, b: b > cam.cx - 620 / z and a < cam.cx + 620 / z
    def lay(fn, a, b, c_, d, **kw):
        if vis(a, c_): L = Layer(cam, a, b, c_, d); fn(L.c); L.paint(out, **kw)
    prop = dict(rim=.24, shade=.2, lit=1.0)
    for u, k_ in BULBS:
        v = (k_ * .618) % 1; m = int(v * 4.99); y = -60 - 175 * m - 60 - 80 * ((k_ * .37) % 1); X = TREE + u * (300 - 58 * m) * .7; on = .5 + .5 * math.sin(t * 2.6 + k_ * 2.1); glow(out, cam, X, y, 40, ('yellow', 'orange', 'paper')[k_ % 3], .12 + .3 * on)
    glow(out, cam, TREE, -1000, 170, 'yellow', .25 + .05 * math.sin(t * 4)); glow(out, cam, FIRE, -200, 260, (1, .7, .4), .28 + .05 * math.sin(t * 7)); glow(out, cam, WIN[0] + WIN[2] * .6, WIN[1] + WIN[3] - 170, 220, (1, .9, .6), .3)
    lay(lambda c: clock_live(c, t), CLOCK[0] - 200, CLOCK[1] - 150, CLOCK[0] + 200, CLOCK[1] + 360, rim=0, shade=0, lit=1)
    lay(lambda c: fire_live(c, t), FIRE - 150, -330, FIRE + 150, -80, rim=0, shade=0, lit=1)
    lay(lambda c: tree_live(c, t), TREE - 300, -1100, TREE + 300, 0, **prop)
    # the gift tower behind the chair (until it falls)
    def tower(c):
        for i in range(5):
            x, y, a = tower_state(t, i); w, h = TWR[i][2], TWR[i][3]
            if t < FALL + .04 * (4 - i): c.save(); c.translate(TOWER, 0); c.rotate(a); c.translate(-TOWER, 0); gift(c, x, y, w, h, TWR[i][4], TWR[i][5]); c.restore()
    lay(tower, TOWER - 400, -600, TOWER + 400, 20, **prop)
    # the rod on the floor after the kid drops it
    if t > 9.9:
        def floor_rod(c):
            u = seg(t, 9.9, 10.2); x = KHOME + 70; ang = lerp(-.6, -.02, u); y = lerp(khands(9.9)[1][1], -14, u); rod(c, x, y, ang)
        lay(floor_rod, KHOME - 100, -500, KHOME + 450, 30, **prop)
    # Dad's present on the floor
    g = dadgift_state(t)
    if not g[4]: lay(lambda c: gift(c, g[0], g[1], DADGIFT['w'], DADGIFT['h'], DADGIFT['body'], DADGIFT['rib'], g[2], 0, DADGIFT['label']), g[0] - 120, g[1] - 220, g[0] + 120, 20, **prop)
    # ---- Dad + the armchair (tip together)
    dp_, df = dad_p(t); dx = dad_x(t); a = tipa(t); seated = dp_['crouch'] > .2
    hold = {}
    if g[4]:
        hold = gift_hold(t)
    def dad_layer(c):
        c.save(); c.translate(*PIV); c.rotate(a); c.translate(-PIV[0], -PIV[1])
        chair_back(c)
        def mid(c_):
            if g[4]: hx, hy = (hold['l'][0] + hold['r'][0]) / 2, max(hold['l'][1], hold['r'][1]) + 70; gift(c_, hx, hy, DADGIFT['w'], DADGIFT['h'], DADGIFT['body'], DADGIFT['rib'], -.05, g[3], DADGIFT['label'])
        draw_char(c, DAD, dp_, dx, dad_y(t), df, lag(DAD, dad_p, dad_x, dad_y, t), hold=hold or None, mid=mid)
        chair_front(c) if seated else None
        c.restore()
    if not seated: lay(lambda c: chair_front(c), CHAIR - 220, -300, CHAIR + 200, 20, **prop)
    soft_shadow(out, cam, CHAIR, 6, 240, 26, .35); lay(dad_layer, dx - 480, -1100, max(dx, CHAIR) + 520, 140, **prop)
    # ---- the kid (+ the box he walks in)
    kp, kf = kid_p(t); kx, ky = kid_x(t), kid_y(t); bs = box_state(t)
    hat = santa_hat if t > BOX0 - .3 else None
    def kid_layer(c):
        hd = {}
        if CAST - .3 < t < 9.9: hd = None
        def mid(c_):
            if CAST - .5 < t < 9.9: h = khands(t)[1]; rod(c_, h[0], h[1], rod_ang(t))
            if t > 20.4: h = khands(t); camera_(c_, (h[0][0] + h[1][0]) / 2, min(h[0][1], h[1][1]) - 10)
        draw_char(c, KID, kp, kx, ky, kf, lag(KID, kid_p, kid_x, kid_y, t), hat=hat, mid=mid)
    tipped = t > PUT + .1
    if bs and tipped:                                                            # the empty box, tipped over to the left, behind the kid
        lay(lambda c: (c.save(), c.translate(bs[0] - BOXW / 2, bs[1]), c.rotate(bs[2]), c.translate(BOXW / 2, 0), gift(c, 0, 0, BOXW, BOXH, 'yellow', 'brick'), c.restore()), bs[0] - 500, -500, bs[0] + 300, 30, **prop)
    soft_shadow(out, cam, kx + 10, 6, 80, 18, .4); lay(kid_layer, kx - 400, ky - 700, kx + 420, 140)
    if bs and not tipped: lay(lambda c: gift(c, bs[0], bs[1], BOXW, BOXH, 'yellow', 'brick', bs[2]), bs[0] - 200, bs[1] - 440, bs[0] + 200, 30, **prop)
    # ---- Mom on the stairs
    if t > MOM0:
        mp, mf = mom_p(t); mx, my = mom_x(t), mom_y(t); lay(lambda c: draw_char(c, MOM, mp, mx, my, mf, lag(MOM, mom_p, mom_x, mom_y, t)), mx - 360, my - 820, mx + 360, my + 140)
    # ---- the tower boxes that came down
    def fallen(c):
        for i in range(5):
            if t >= FALL + .04 * (4 - i): x, y, a_ = tower_state(t, i); gift(c, x, y, TWR[i][2], TWR[i][3], TWR[i][4], TWR[i][5], a_)
    if t > FALL: lay(fallen, CHAIR - 500, -1000, TOWER + 300, 30, **prop)
    ox, oy, oa = orn_pos(t)
    if t > TIP + .4: lay(lambda c: ornament(c, ox, oy, oa, 'orange'), ox - 40, oy - 40, ox + 40, oy + 40, **prop)
    L = Layer(cam, cam.cx - 700, cam.cy - 1100, cam.cx + 700, cam.cy + 1100); fx(L.c, t); L.paint(out, rim=0, shade=0)
    if FLASH < t < FLASH + .35: out[:] = out + (255 - out) * (.55 * (1 - seg(t, FLASH, FLASH + .35)))
    return np.clip(out, 0, 255)

# ============================================================ comic words
def comic_words(c, t):
    cam = camera(t); hf = dict(KID=(khead, KID), MOM=(mhead, MOM), DAD=(dhead, DAD))
    for a, b, s in TAGS:
        if a <= t < b: tag(c, s, (t - a) * SLOW, (b - a) * SLOW)
    for a, b, s, who, rot, size in SFXW:
        if a <= t < b:
            if who == 'floor': x, y = cam.px(kid_x(CREAK) + 40, -330)
            elif who == 'gift': x, y = cam.px(CHAIR - 330, -520)
            elif who == 'kid': h = khead(t); x, y = cam.px(h[0] + 300, h[1] + 120)
            else: x, y = cam.px(CLOCK[0] + 260, CLOCK[1] - 60)
            sfx_word(c, x, y, s, (t - a) * SLOW, (b - a) * SLOW, rot, size)
    for who, a, b, s, shout in BUBBLES2:
        if a <= t < b: f, ch = hf[who]; h = f(t); x, y = cam.px(h[0], h[1] - ch['R'] * (1.25 if not (who == 'KID' and t > BOX0 - .3) else 1.9)); bubble(c, x, y, s, (t - a) * SLOW, (b - a) * SLOW, shout)
VIG = None; GR = None
def blur_amt(t): return 5 if CAST - .1 < t < HOOK or STOMP - .1 < t < STOMP + .15 or PUT < t < PUT + .4 or TIP < t < TIP + .3 or FALL < t < FALL + .7 or RUN < t < RUN + 1.0 else 1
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
    if m == 'test': [cv2.imwrite(f'out/s{float(f):05.2f}.png', render(int(round(float(f) * FPS * SLOWF)))[..., :3]) for f in sys.argv[2:]]
    elif m == 'chunk':
        p = subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgra -s 1080x1920 -r {FPS} -i - -c:v libx264 -preset veryfast -crf 17 -pix_fmt yuv420p {sys.argv[2]}'.split(), stdin=subprocess.PIPE); [p.stdin.write(render(f).tobytes()) for f in range(int(sys.argv[3]), int(sys.argv[4]))]; p.stdin.close(); p.wait()
    else:
        world(); n = 8; st = -(-N // n); jobs = [(i, i * st, min(N, (i + 1) * st)) for i in range(n)]; run = []; env = dict(os.environ, CHUNK='1', OMP_NUM_THREADS='1')
        for i, a, b in jobs:
            while sum(q.poll() is None for q in run) >= (os.cpu_count() or 2): __import__('time').sleep(.5)
            run.append(subprocess.Popen([sys.executable, __file__, 'chunk', f'out/_c{i}.mp4', str(a), str(b)], env=env))
        assert all(q.wait() == 0 for q in run); open('out/_c.txt', 'w').writelines(f"file '_c{i}.mp4'\n" for i in range(n)); subprocess.run('ffmpeg -v error -y -f concat -safe 0 -i out/_c.txt -c copy out/_silent_seven.mp4'.split(), check=True)
