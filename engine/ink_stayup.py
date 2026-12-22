"""INK 3: "I'm NOT tired." (stay_up). Christmas Eve: the kid stays up to catch Santa, the parents wait for him to fall asleep...
and they fall asleep first. One take, one house at night. Rig + light: ink3.py.
bedroom (x -760..520, door to the dark upstairs hall in the back wall) | arch | living room (520..2320). Floor y = 0, wall seam y = -80."""
import sys, subprocess, os
from ink3 import *
from ink_hide3 import present, tree_sprite, garland, curtain, frame_
FPS = 30; T = 25.2; N = int(T * FPS); SEAM = -80; TOP = -1420; X0, X1 = -780, 2340; SC = 1.25
DOOR, DW, DH = 230, 190, 590                     # doorway in the bedroom's back wall
BEDX = -430; BEDY = -190; TBL = 1250; TBY = -170; MX, DX = 1385, 1635; TRX = 1960
SNORE, LAUNCH, PHAT, CHOMP, FALL, CATCH = 15.2, 15.34, 15.95, 16.15, 16.08, 16.4
DAWN0, DAWN1, WAKE = 21.2, 22.7, 23.0
SUBS = [(0, 1.2, "I'm NOT tired.", 100), (3.5, 4.6, 'Still NOT tired.', 100), (7.1, 8.2, '...NOT. TIRED.', 110), (11.6, 12.4, 'just ONE second...', 70), (SNORE, 15.9, 'SNNNRRK!', 130), (17.5, 18.1, 'phew.', 70), (23.0, 24.0, "IT'S CHRISTMAS!!", 140)]
LINES = [('KID', .25, [.16, .14, .3], [.6, .5, .8]), ('KID', 3.55, [.2, .14, .3], [.6, .5, .9]), ('KID', 7.15, [.22, .22], [.8, 1]), ('MOM', 11.65, [.14, .14, .3], [.3, .3, .35]), ('KID', 17.55, [.3], [.3]),
         ('KID', 23.05, [.16, .14, .42], [1, 1, 1.2]), ('DAD', 24.05, [.5], [.5]), ('MOM', 24.15, [.45], [.45])]
WORDS = False                                    # Ashish, 22 Dec: no English words on screen (silent-comedy style)
def talk(who, t):
    m = 0
    for w, t0, d, o in LINES:
        if w == who:
            q = t0
            for a, b in zip(d, o):
                if q - .03 < t < q + a + .03: m = max(m, b * math.sin(math.pi * clamp((t - q + .03) / (a + .06))) ** .7)
                q += a + .03
    return m
def box(c, x, y, w, h, cl, ink=7): inked(c, [(x, y), (x + w, y), (x + w, y + h), (x, y + h)], cl, ink, hard=True)
def rect(c, x, y, w, h, cl, a=1): c.new_path(); c.rectangle(x, y, w, h); fill(c, cl, a)
def ln(c, pts, w, cl='ink', a=1): c.new_path(); [c.line_to(*p) for p in pts]; stroke(c, w, cl, a)
def vgrad(c, x, y, w, h, a, b): g = cairo.LinearGradient(0, y, 0, y + h); g.add_color_stop_rgb(0, *col(a)); g.add_color_stop_rgb(1, *col(b)); c.new_path(); c.rectangle(x, y, w, h); c.set_source(g); c.fill()
def shade_r(c, x, y, w, h, a=.25): g = cairo.LinearGradient(x, 0, x + w, 0); g.add_color_stop_rgba(0, *C['ink'], 0); g.add_color_stop_rgba(1, *C['ink'], a); c.new_path(); c.rectangle(x, y, w, h); c.set_source(g); c.fill()
def star5(c, x, y, r, cl, a=1, rot=0): P = [(x + (r if k % 2 == 0 else r * .45) * math.cos(-math.pi / 2 + rot + k * math.pi / 5), y + (r if k % 2 == 0 else r * .45) * math.sin(-math.pi / 2 + rot + k * math.pi / 5)) for k in range(10)]; poly(c, P); fill(c, cl, a)
WIN_B = (-620, -1130, 330, 400); WIN_L = (1330, -1180, 360, 470)          # bedroom window, living-room window
CLK_B = (40, -880, 66); CLK_L = (1060, -900, 60)

# ============================================================ the painted house (static)
def paint_house():
    w, h = int((X1 - X0) * SC), int((560 - TOP + 60) * SC); s = cairo.ImageSurface(cairo.FORMAT_RGB24, w, h); c = cairo.Context(s); c.scale(SC, SC); c.translate(-X0, -(TOP - 60)); r = random.Random(9)
    rect(c, X0, TOP - 60, X1 - X0, 2200, 'ink')
    # ---- bedroom: navy with little yellow stars and rocket stencils
    vgrad(c, X0, TOP, 520 - X0, SEAM - TOP, mix('navy', 'ink', .25), 'navy')
    for i, x in enumerate(range(X0 + 30, 520, 92)):
        for j, y in enumerate(range(TOP + 50 + 46 * (i % 2), SEAM - 200, 120)): star5(c, x, y, 11 + 4 * ((i + j) % 2), 'yellow', .28); ell(c, x + 40, y + 52, 3, 3); fill(c, 'paper', .25)
    rect(c, X0, SEAM - 200, 520 - X0, 200, mix('teal', 'navy', .55)); ln(c, [(X0, SEAM - 200), (520, SEAM - 200)], 18); ln(c, [(X0, SEAM - 202), (520, SEAM - 202)], 8, 'orange')
    for x in range(X0 + 16, 510, 110): c.new_path(); c.rectangle(x, SEAM - 170, 84, 140); stroke(c, 5, 'ink', .5)
    # window behind the bed (sky is drawn live)
    x, y, w_, h_ = WIN_B; box(c, x - 24, y - 24, w_ + 48, h_ + 48, 'paper', 8); rect(c, x, y, w_, h_, 'ink'); box(c, x - 46, y + h_ + 16, w_ + 92, 26, 'paper', 7)
    curtain(c, x - 70, y - 40, 120, h_ + 120, 1, 'teal'); curtain(c, x + w_ + 70, y - 40, 120, h_ + 120, -1, 'teal'); ln(c, [(x - 110, y - 46), (x + w_ + 110, y - 46)], 14); ln(c, [(x - 110, y - 48), (x + w_ + 110, y - 48)], 7, 'yellow')
    # doorway to the dark upstairs hall, door swung open against the wall
    dx = DOOR; box(c, dx - DW / 2 - 28, SEAM - DH - 28, DW + 56, DH + 28, 'paper'); vgrad(c, dx - DW / 2, SEAM - DH, DW, DH, mix('ink', 'navy', .45), mix('ink', 'brick', .18))
    rect(c, dx - DW / 2, SEAM - 150, DW, 150, mix('ink', 'navy', .3)); [ln(c, [(dx - DW / 2, SEAM - 150 + 50 * k), (dx + DW / 2, SEAM - 150 + 50 * k)], 3, 'navy', .6) for k in range(3)]
    inked(c, [(dx + DW / 2 + 4, SEAM - DH), (dx + DW / 2 + 92, SEAM - DH + 26), (dx + DW / 2 + 92, SEAM + 10), (dx + DW / 2 + 4, SEAM)], mix('orange', 'brick', .35), 8, hard=True); ell(c, dx + DW / 2 + 76, SEAM - 270, 9, 10); fill(c, 'yellow', keep=True); stroke(c, 4)
    # clock face (hands are live)
    x, y, R = CLK_B; ell(c, x, y, R + 12, R + 12); fill(c, 'ink'); ell(c, x, y, R + 4, R + 4); fill(c, 'orange'); ell(c, x, y, R - 6, R - 6); fill(c, 'paper')
    for k in range(12): a = k * math.pi / 6; ln(c, [(x + (R - 18) * math.cos(a), y + (R - 18) * math.sin(a)), (x + (R - 10) * math.cos(a), y + (R - 10) * math.sin(a))], 6 if k % 3 == 0 else 3.5)
    # toy shelf + poster
    y = -1000; box(c, 230, y, 250, 20, 'paper', 6)
    inked(c, [(270, y), (262, y - 70), (282, y - 128), (302, y - 70), (294, y)], 'orange', 6, k=.3); [inked(c, [(282 + e * 10, y - 20), (282 + e * 30, y), (282 + e * 12, y - 6)], 'brick', 5, hard=True) for e in (-1, 1)]; ell(c, 282, y - 76, 8, 8); fill(c, 'teal', keep=True); stroke(c, 3.5)
    box(c, 340, y - 64, 58, 64, 'teal', 6); ell(c, 356, y - 40, 7, 7); fill(c, 'yellow'); ell(c, 382, y - 40, 7, 7); fill(c, 'yellow'); rect(c, 354, y - 20, 30, 6, 'ink'); ln(c, [(369, y - 64), (369, y - 92)], 5); ell(c, 369, y - 96, 8, 8); fill(c, 'orange', keep=True); stroke(c, 3.5)
    for k, (cl, hh) in enumerate((('yellow', 44), ('brick', 56), ('teal', 36))): box(c, 418 + 18 * k, y - hh, 16, hh, cl, 4)
    frame_(c, -120, -960, 150, 190, 2); frame_(c, 420, -700, 90, 110, 0)
    # bed: headboard, footboard, mattress, pillow (the duvet is live)
    hx = BEDX - 150; inked(c, [(hx - 30, SEAM + 40), (hx - 30, -560), (hx - 4, -600), (hx + 26, -560), (hx + 26, SEAM + 40)], mix('brick', 'orange', .3), 8, k=.2)
    inked(c, [(hx + 20, -470), (hx + 60, -530), (hx + 110, -540), (hx + 110, -230), (hx + 20, -230)], mix('brick', 'orange', .45), 7, k=.25)
    for e in (0, 1): ell(c, hx - 2 + 390 * e + 5, -590 + 250 * e, 22, 22); fill(c, 'yellow', keep=True); stroke(c, 5)
    fx_ = -40; inked(c, [(fx_ - 26, SEAM + 40), (fx_ - 26, -330), (fx_, -360), (fx_ + 26, -330), (fx_ + 26, SEAM + 40)], mix('brick', 'orange', .3), 8, k=.2)
    box(c, hx + 20, -230, fx_ - hx - 40, 120, mix('brick', 'ink', .25)); box(c, hx + 16, BEDY - 46, fx_ - hx - 34, 60, 'paper', 7)
    inked(c, [(hx + 34, BEDY - 40), (hx + 40, BEDY - 120), (hx + 150, BEDY - 128), (hx + 160, BEDY - 50)], (1, .97, .9), 7, k=.45)
    # nightstand + night light
    x = X0 + 70; box(c, x - 58, SEAM - 210, 116, 230, 'teal'); box(c, x - 44, SEAM - 150, 88, 60, mix('teal', 'ink', .2), 5); ell(c, x, SEAM - 120, 8, 8); fill(c, 'yellow', keep=True); stroke(c, 4)
    inked(c, [(x - 20, SEAM - 212), (x + 20, SEAM - 212), (x + 14, SEAM - 270), (x - 14, SEAM - 270)], 'paper', 6, hard=True); smooth(c, [(x - 44, SEAM - 270), (x + 44, SEAM - 270), (x + 30, SEAM - 340), (x - 30, SEAM - 340)], k=.15); fill(c, 'yellow', keep=True); stroke(c, 7)
    # ---- living room: teal wallpaper with soft diamonds
    vgrad(c, 520, TOP, X1 - 520, SEAM - TOP, mix('teal', 'navy', .5), mix('teal', 'navy', .2))
    for i, x in enumerate(range(540, X1, 84)):
        for y in range(TOP + 40 + 56 * (i % 2), SEAM - 190, 112): smooth(c, [(x, y - 22), (x + 12, y), (x, y + 22), (x - 12, y)], k=.3); fill(c, 'yellow', .16)
    rect(c, 520, SEAM - 170, X1 - 520, 170, mix('brick', 'ink', .3)); ln(c, [(520, SEAM - 170), (X1, SEAM - 170)], 18); ln(c, [(520, SEAM - 172), (X1, SEAM - 172)], 8, 'yellow')
    for x in range(540, X1 - 20, 130): c.new_path(); c.rectangle(x, SEAM - 140, 104, 104); stroke(c, 5, 'ink', .5)
    x, y, w_, h_ = WIN_L; box(c, x - 26, y - 26, w_ + 52, h_ + 52, 'paper', 8); rect(c, x, y, w_, h_, 'ink'); box(c, x - 50, y + h_ + 18, w_ + 100, 26, 'paper', 7)
    curtain(c, x - 100, y - 50, 140, h_ + 170, 1, 'brick'); curtain(c, x + w_ + 100, y - 50, 140, h_ + 170, -1, 'brick'); ln(c, [(x - 130, y - 56), (x + w_ + 130, y - 56)], 15); ln(c, [(x - 130, y - 58), (x + w_ + 130, y - 58)], 7, 'yellow')
    garland(c, 560, 1280, -1250, 70, 2); garland(c, 1760, X1 - 20, -1250, 70, 2)
    x, y, R = CLK_L; box(c, x - 120, y + R + 26, 240, 22, 'paper', 6); ell(c, x, y, R + 12, R + 12); fill(c, 'ink'); ell(c, x, y, R + 4, R + 4); fill(c, 'yellow'); ell(c, x, y, R - 6, R - 6); fill(c, 'paper')
    for k in range(12): a = k * math.pi / 6; ln(c, [(x + (R - 17) * math.cos(a), y + (R - 17) * math.sin(a)), (x + (R - 9) * math.cos(a), y + (R - 9) * math.sin(a))], 6 if k % 3 == 0 else 3.5)
    for e in (-1, 1): inked(c, [(x + e * 92, y + R + 26), (x + e * 92 - 14, y + R - 20), (x + e * 92 + 14, y + R - 20)], 'brick', 5, hard=True)
    frame_(c, 760, -900, 170, 130, 1); frame_(c, 2200, -880, 120, 160, 0)
    # floor lamp (off) and the tree (no presents under it yet)
    x = 2250; ln(c, [(x, 10), (x, -700)], 14); ln(c, [(x, 10), (x, -700)], 6, 'yellow'); inked(c, [(x - 70, 18), (x + 70, 18), (x + 50, -4), (x - 50, -4)], 'ink', 6, hard=True); inked(c, [(x - 40, -700), (x + 40, -700), (x + 84, -820), (x - 84, -820)], mix('paper', 'skin', .4), 7, hard=True)
    c.save(); c.translate(TRX, SEAM + 50); c.scale(.82, .82); c.set_source_surface(tree_sprite(), -450, -1200); c.paint(); c.restore()
    # the sofa against the wall
    a, b = MX - 140, DX + 140; inked(c, [(a, -230), (a + 10, -500), (a + 60, -530), (b - 60, -530), (b - 10, -500), (b, -230)], mix('orange', 'brick', .55), 8, k=.25); [ln(c, [(a + (b - a) * k / 3, -510), (a + (b - a) * k / 3, -250)], 5, 'ink', .4) for k in (1, 2)]
    for k in range(3): u = a + 30 + (b - a - 60) * (k + .5) / 3; [(ell(c, u + d, -400, 6, 6), fill(c, 'ink', .45)) for d in (-40, 0, 40)]
    box(c, a - 10, -250, b - a + 20, 70, mix('orange', 'brick', .4), 8); box(c, a - 6, -184, b - a + 12, 150, mix('orange', 'brick', .62), 8); shade_r(c, a, -180, b - a, 146, .2)
    for e, q in ((-1, a), (1, b)): inked(c, [(q - 52, -14), (q - 56, -300), (q - 30, -346), (q + 30, -346), (q + 56, -300), (q + 52, -14)], mix('orange', 'brick', .5 + .1 * (e > 0)), 8, k=.3)
    inked(c, [(a + 40, -300), (a + 60, -440), (a + 170, -430), (a + 160, -290)], 'yellow', 6, k=.4); inked(c, [(b - 40, -300), (b - 60, -440), (b - 170, -430), (b - 160, -290)], 'teal', 6, k=.4)
    # side table
    x = TBL; inked(c, [(x - 16, TBY), (x + 16, TBY), (x + 20, -10), (x - 20, -10)], mix('brick', 'ink', .2), 6, hard=True); inked(c, [(x - 70, 14), (x + 70, 14), (x + 50, -12), (x - 50, -12)], mix('brick', 'ink', .2), 6, k=.3)
    ell(c, x, TBY, 98, 24); fill(c, 'ink'); ell(c, x, TBY - 5, 92, 19); fill(c, mix('brick', 'orange', .3)); rect(c, x - 94, TBY - 5, 188, 14, mix('brick', 'ink', .1)); ln(c, [(x - 96, TBY + 9), (x + 96, TBY + 9)], 6)
    # ---- arch posts, cornice, skirting
    for a_, b_, cl in ((X0, 520, 'yellow'), (520, X1, 'paper')): box(c, a_, TOP - 40, b_ - a_, 60, cl); [rect(c, x, TOP - 14, 22, 24, 'ink', .25) for x in range(int(a_), int(b_), 44)]
    for a_, b_ in ((X0, DOOR - DW / 2 - 28), (DOOR + DW / 2 + 92, 520), (520, X1)): box(c, a_, SEAM - 30, b_ - a_, 32, mix('paper', 'ink', .1), 6)
    x = 520; box(c, x - 44, TOP, 88, SEAM - TOP + 12, 'paper', 8); shade_r(c, x - 4, TOP, 46, SEAM - TOP + 10, .32); [ln(c, [(x + d, TOP + 100), (x + d, SEAM - 90)], 4, 'ink', .4) for d in (-18, 0, 18)]; box(c, x - 58, SEAM - 56, 116, 70, 'paper'); box(c, x - 60, TOP + 20, 120, 60, 'paper')
    # ---- floor: dark boards, rugs
    vgrad(c, X0, SEAM, X1 - X0, 640, mix('brick', 'ink', .35), mix('skin', 'brick', .5)); ys = [SEAM + 640 * (k / 11) ** 1.7 for k in range(12)]
    for j in range(11):
        for i in range(-3, 10):
            x_ = X0 - 300 + 560 * i + (j * 211) % 560; q = r.random(); c.new_path(); c.rectangle(x_, ys[j], 560, ys[j + 1] - ys[j]); fill(c, mix('skin', ('brick', 'yellow', 'navy')[int(q * 3)], .1 + .14 * r.random()), .55); ln(c, [(x_, ys[j]), (x_, ys[j + 1])], 3, 'ink', .38)
            for m in range(3): y_ = lerp(ys[j], ys[j + 1], r.random()); a_ = x_ + r.random() * 150; ln(c, [(a_, y_), (a_ + 90, y_)], 2, 'ink', .13)
        ln(c, [(X0, ys[j]), (X1, ys[j])], 4, 'ink', .5)
    def rug(x0, x1, y0, y1, cl, tr):
        ell(c, (x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2 + 5, (y1 - y0) / 2 + 5); fill(c, 'ink'); ell(c, (x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2, (y1 - y0) / 2); fill(c, cl)
        for k, (f, w1) in enumerate(((.88, 9), (.7, 5), (.5, 9))): ell(c, (x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2 * f, (y1 - y0) / 2 * f); stroke(c, w1, tr if k != 1 else 'yellow', .9)
    rug(-380, 420, -30, 120, 'teal', 'paper'); rug(1180, 2000, -40, 140, 'brick', 'orange')
    ln(c, [(X0, SEAM), (X1, SEAM)], 9)
    # slippers by the bed
    for k, x in enumerate((-120, -70)): inked(c, [(x - 22, 34), (x + 22, 34), (x + 30, 20), (x + 10, 6), (x - 22, 10)], 'orange', 6, k=.3)
    s.flush(); A = np.ndarray((h, s.get_stride() // 4, 4), np.uint8, s.get_data())[:, :w, :3].astype(np.float32)
    # ---- night light: cool moon ambient, warm night light, tree glow, dark doorway
    k = 8; gx, gy = np.meshgrid(np.arange(0, w, k) / SC + X0, np.arange(0, h, k) / SC + TOP - 60); L = np.zeros(gx.shape + (3,), np.float32); L[:] = (.6, .44, .4)   # B G R
    def pool(x, y, rx, ry, a, cl): d = np.hypot((gx - x) / rx, (gy - y) / ry); L[:] = L + (np.exp(-d * d * 1.6) * a)[..., None] * np.array(cl[::-1], np.float32)
    pool(X0 + 70, -310, 520, 520, .55, (1, .82, .5)); pool(X0 + 70, 40, 560, 260, .3, (1, .8, .5)); pool(TRX, -420, 560, 620, .42, (1, .78, .45)); pool(TRX, 60, 620, 260, .3, (1, .75, .45))
    for x, y, w_, h_ in (WIN_B, WIN_L): pool(x + w_ / 2, y + h_ / 2, w_ * .9, h_ * .9, .22, (.6, .75, 1)); pool(x + w_ / 2 + 120, 60, w_ * 1.1, 220, .16, (.6, .75, 1))
    pool(1500, -300, 700, 500, .12, (1, .85, .6))
    L *= (1 - .45 * np.clip((TOP + 440 - gy) / 440, 0, 1))[..., None]; L *= (1 - .3 * np.exp(-((gy - SEAM) / 34) ** 2))[..., None]
    L *= (1 - .25 * np.exp(-((gx - 610) / 70) ** 2) * (gy < SEAM))[..., None]
    n = np.random.default_rng(3).normal(0, 1, (h // 3 + 2, w // 3 + 2)).astype(np.float32); n = cv2.resize(cv2.GaussianBlur(n, (0, 0), 1.2), (w, h)) * 6
    A = A * cv2.resize(cv2.GaussianBlur(L, (0, 0), 3), (w, h), interpolation=cv2.INTER_CUBIC) + n[..., None]
    return np.clip(A, 0, 255).astype(np.uint8)
def house():
    f = 'out/house_stayup.npy'
    if not os.path.exists(f) or os.path.getmtime(f) < os.path.getmtime(__file__) and not os.environ.get('CHUNK'): np.save(f, paint_house())
    return np.load(f, mmap_mode='r')

# ============================================================ live set pieces
def dawn(t): return seg(t, DAWN0, DAWN1)
def sky(c, t, win, moon):
    x, y, w, h = win; d = dawn(t); c.save(); c.rectangle(x, y, w, h); c.clip()
    g = cairo.LinearGradient(0, y, 0, y + h); g.add_color_stop_rgb(0, *mix(mix('ink', 'navy', .6), mix('navy', 'teal', .5), d)); g.add_color_stop_rgb(1, *mix(mix('navy', 'teal', .3), mix('orange', 'yellow', .45), d)); c.new_path(); c.rectangle(x, y, w, h); c.set_source(g); c.fill()
    rs = random.Random(int(x))
    for k in range(24): ell(c, x + rs.random() * w, y + rs.random() * h * .6, 2, 2); fill(c, 'paper', .8 * (1 - d) * (.6 + .4 * math.sin(t * 3 + k)))
    mx_, my_ = moon; ell(c, mx_, my_, 40, 40); fill(c, mix('paper', 'yellow', .35), 1 - d); ell(c, mx_ + 16, my_ - 8, 34, 34); fill(c, mix(mix('ink', 'navy', .6), mix('navy', 'teal', .3), .4), 1 - d)
    if d > 0: ell(c, x + w * .5, y + h + 40 - 140 * d, 70, 70); fill(c, mix('yellow', 'paper', .3), d)
    for j, (yy, cl) in enumerate(((.7, mix('navy', 'teal', .4)), (.84, mix('paper', 'navy', .3)))):
        c.new_path(); c.move_to(x, y + h); [c.line_to(x + w * k / 10, y + h * (yy + .04 * math.sin(k * 1.3 + j * 2 + x))) for k in range(11)]; c.line_to(x + w, y + h); fill(c, mix(cl, 'paper', .35 * d))
        for k in range(4): u = x + w * (.1 + .27 * k) + 20 * j; b = y + h * (yy + .05); q = (.5 + .5 * j) * h * .25; [(poly(c, [(u - q * (.2 + .1 * m), b - q * (.62 - .3 * m)), (u, b - q * (1.05 - .3 * m)), (u + q * (.2 + .1 * m), b - q * (.62 - .3 * m))]), fill(c, mix('teal', 'ink', .6 - .2 * j))) for m in range(3)]
    for k in range(36): rr = random.Random(k + int(x)); z = rr.uniform(.5, 1.3); ell(c, x + (rr.random() * w + 14 * math.sin(t * .8 + k)) % w, y + (rr.random() * h + t * 55 * z) % h, 4 * z, 4 * z); fill(c, 'paper', .8)
    c.restore(); [(ln(c, q, 14), ln(c, q, 7, 'paper')) for q in ([(x + w / 2, y), (x + w / 2, y + h)], [(x, y + h * .45), (x + w, y + h * .45)])]
def hours_b(t): return lin(t, [(0, 10), (2.6, 10), (3.4, 12), (5.6, 12), (6.4, 15), (T, 15)])
def hours_l(t): return lin(t, [(0, 15.2), (DAWN0 - .4, 15.4), (DAWN1, 19), (T, 19.05)])
def hands(c, clk, hrs):
    x, y, R = clk; a = (hrs % 12) / 12 * 2 * math.pi - math.pi / 2; m = (hrs % 1) * 2 * math.pi - math.pi / 2
    for w_, cl in ((11, 'ink'), (5, 'brick')): ln(c, [(x, y), (x + R * .5 * math.cos(a), y + R * .5 * math.sin(a))], w_ + 2, cl)
    for w_, cl in ((8, 'ink'), (3, 'brick')): ln(c, [(x, y), (x + R * .78 * math.cos(m), y + R * .78 * math.sin(m))], w_, cl)
    ell(c, x, y, 7, 7); fill(c, 'ink')
def moon_b(t): k = (hours_b(t) - 10) / 5; return WIN_B[0] + 60 + 220 * k, WIN_B[1] + 80 + 60 * k * k
def moon_l(t): return WIN_L[0] + 300, WIN_L[1] + 120 + 200 * seg(t, 12, DAWN1)
def duvet(c, t):
    """over the kid's legs; flipped back once he jumps out"""
    u = seg(t, 11.0, 11.3); x0, x1 = BEDX - 110, -30; top = BEDY - 50
    P = [(x0, BEDY + 30), (x0 - 6, top + 10), (lerp(BEDX + 40, x0 + 60, u), top - 40 + 30 * u), (lerp(BEDX + 140, x0 + 160, u), top - 6), (x1 - 10, top + 14 + 10 * u), (x1 + 10, BEDY + 50), (x1 - 20, BEDY + 110), (x0 + 10, BEDY + 112)]
    inked(c, P, mix('orange', 'brick', .25), 8, k=.4); c.save(); smooth(c, P, k=.4); c.clip()
    for k in range(9): star5(c, x0 + 40 + 60 * k, BEDY + 40 + 24 * (k % 2), 13, 'yellow', .8, .3 * k)
    ln(c, [(x0, BEDY + 6), (x1, BEDY + 10)], 8, 'paper', .7); c.restore()
def flashlight(c, x, y, a):
    c.save(); c.translate(x, y); c.rotate(a); inked(c, [(-34, -12), (14, -12), (30, -20), (30, 20), (14, 12), (-34, 12)], 'orange', 5, hard=True); rect(c, -24, -12, 8, 24, 'yellow'); ell(c, 30, 0, 5, 18); fill(c, (1, .98, .8)); c.restore()
def cookie(c, x, y, a=0, s=1):
    c.save(); c.translate(x, y); c.rotate(a); c.scale(s, s); ell(c, 0, 0, 27, 25); fill(c, 'ink'); ell(c, 0, 0, 22, 20.5); fill(c, mix('skin', 'brick', .3)); [(ell(c, u, v, 4, 3.6), fill(c, mix('ink', 'brick', .3))) for u, v in ((-8, -6), (7, -9), (9, 6), (-5, 8), (0, -1))]; c.restore()
def plate(c, x, y, a=0, s=1):
    c.save(); c.translate(x, y); c.rotate(a); c.scale(s, s); ell(c, 0, 0, 64, 17); fill(c, 'ink'); ell(c, 0, -2, 58, 12); fill(c, 'paper'); ell(c, 0, -3, 36, 7); stroke(c, 3, 'teal'); c.restore()
def glass(c, x, y, a=0, milk=1):
    c.save(); c.translate(x, y); c.rotate(a); inked(c, [(-19, 0), (19, 0), (23, -78), (-23, -78)], (.92, .96, 1), 6, hard=True); rect(c, -18, -30 - 42 * milk, 36, 30 + 42 * milk - 3, (1, 1, .97)); ln(c, [(-9, -66), (-7, -10)], 4, (1, 1, 1), .8); c.restore()
def blanket_shape(u):
    """0 = folded on the sofa arm, 1 = over everybody"""
    a = [(DX + 100, -330), (DX + 190, -330), (DX + 196, -260), (DX + 104, -256)]
    b = [(MX - 150, -105), (DX + 160, -115), (DX + 170, 40), (MX - 160, 44)]
    P = [(lerp(p[0], q[0], u), lerp(p[1], q[1], u)) for p, q in zip(a, b)]; top = [(lerp(P[0][0], P[1][0], k / 8), lerp(P[0][1], P[1][1], k / 8) + (14 * math.sin(k * 1.7) + (-22 * math.sin(math.pi * k / 8) if u > .5 else 0)) * u) for k in range(9)]
    return top + [P[2], (lerp(P[2][0], P[3][0], .5), lerp(P[2][1], P[3][1], .5) + 12 * u), P[3]]
def blanket(c, t):
    u = seg(t, 20.15, 20.75); fly = math.sin(math.pi * u) * 120; P = [(x, y - fly * (1 - abs(x - 1510) / 500)) for x, y in blanket_shape(u)]
    if WAKE + .3 < t: P = [(x, y + (36 if abs(x - 1510) < 100 and y < -60 else 0) * seg(t, WAKE + .3, WAKE + .5)) for x, y in P]
    inked(c, P, 'teal', 8, k=.35); c.save(); smooth(c, P, k=.35); c.clip(); x0 = min(p[0] for p in P); y0 = min(p[1] for p in P)
    for k in range(-2, 12):
        for j in range(5): q = x0 + 60 * k + 30 * (j % 2); rect(c, q, y0 + 50 * j, 26, 26, 'yellow' if (k + j) % 2 else 'paper', .35)
    c.restore()
def zz(c, x, y, s, a):
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s); [ln(c, [(-12, -12), (12, -12), (-12, 12), (12, 12)], w, cl, a) for w, cl in ((12, 'ink'), (6, 'paper'))]; c.restore()

# ============================================================ where everybody is
mom_x = lambda t: glide(t, [(0, 200), (1.25, 200), (1.75, 450), (3.45, 450), (3.95, 205), (5.35, 205), (5.85, 450), (6.6, 450), (7.25, 212), (8.4, 212), (8.7, 250), (11.0, MX), (T, MX)])
dad_x = lambda t: glide(t, [(0, 268), (1.3, 268), (1.85, 520), (3.5, 520), (4.0, 268), (5.4, 268), (5.95, 520), (6.65, 520), (7.3, 270), (8.45, 270), (8.8, 330), (11.2, DX), (T, DX)])
def par_y(t): return SEAM - 4 + 88 * seg(t, 8.2, 8.55)
INSIDE = lambda t: t < 8.32
kid_x = lambda t: glide(t, [(0, BEDX), (3.1, BEDX), (3.2, BEDX + 50), (5.7, BEDX + 50), (5.8, BEDX), (11.2, BEDX), (11.55, BEDX + 200), (13.9, TBL - 110), (15.95, TBL - 110), (16.15, TBL - 100), (17.7, TBL - 100), (17.95, MX - 120), (18.2, MX - 30), (18.75, TRX - 110), (19.0, TRX - 110), (19.35, DX - 20), (19.75, TRX + 70), (19.9, TRX + 70), (20.1, DX + 120), (20.75, DX + 120), (21.1, 1510), (T, 1510)])
def kid_y(t):
    if t < 3.05: return BEDY
    if t < 5.75: return BEDY - 6
    if t < 11.2: return BEDY
    if t < 11.55: u = (t - 11.2) / .35; return lerp(BEDY, 14, u * u) - 120 * math.sin(math.pi * u)
    if WAKE + .3 < t: e = t - WAKE - .3; return 14 - 110 * abs(math.sin(e * 5.4)) * (e < 1.75)
    return 14
WM, WK, WD = Walker(mom_x, T, MOM['cyc']), Walker(kid_x, T, 118), Walker(dad_x, T, DAD['cyc'])
SIT = dict(crouch=.86, fw=60, lean=0, bend=0)
MK = Track({**BASE, 'yaw': -.62, 'lean': -.22, 'crouch': .28, 'open': .95, 'px': -.85, 'py': .35, 'brow': .2, 'ms': .4, 'mw': .3, 'lx': -40, 'ly': -84, 'lg': .2, 'rx': 70, 'ry': 40, 'rg': .6}, [
    (.5, dict(lx=-130, ly=10, lg=.1, ms=.2, brow=.5, bh=.3), .22), (.95, dict(lx=-150, ly=40), .16), (1.1, dict(lx=-128, ly=10), .16), (1.3, dict(lx=-40, ly=70, lean=-.05, crouch=.1, ms=-.2, open=.8, brow=-.2), .3),
    (3.95, dict(lean=-.24, crouch=.3, open=.62, brow=-.5, bh=.2, ms=-.3, mw=.26, px=-.9, lx=-50, ly=60), .26), (4.7, dict(open=.75, bh=.7), .25), (5.35, dict(lean=-.04, crouch=.1, open=.5), .3),
    (7.25, dict(lean=-.3, crouch=.34, open=.32, tilt=-.16, brow=-.4, bh=-.2, ms=-.4, mw=.3, mo=.1, px=-.7, py=.5), .34), (7.62, dict(open=.08, brow=-.9, ms=-.7, mw=.36, sq=-.05, lx=-60, ly=-120, lg=.1), .14), (8.05, dict(lean=0, crouch=0, tilt=0, lx=-40, ly=110, sq=0, open=.3, brow=-.3, ms=-.3, mo=.12), .3),
    (8.5, dict(yaw=.85, lean=.16, tilt=.18, px=.5, py=.4, open=.3, lx=-30, ly=130, lg=.5), .35), (11.0, dict(yaw=-.1, lean=0, tilt=0, px=0, py=.2), .3), (11.2, {**SIT, 'lx': -70, 'ly': 70, 'rx': 70, 'ry': 70, 'open': .5}, .35),
    (11.7, dict(open=.05, ms=.1, mw=.3, tilt=.2, lean=.06, mo=.05, brow=0, bh=0, py=0), .7, .9), (14.9, dict(lx=-130, ly=20, lg=.6), .3),
    (SNORE + .04, dict(sq=.06, tilt=.1, bh=.5), .12), (SNORE + .3, dict(sq=0, tilt=.2), .3), (PHAT, dict(sq=-.12, ms=-.3, tilt=.26), .1, .4), (PHAT + .2, dict(sq=0, tilt=.22), .25),
    (17.0, dict(lx=-70, ly=80), .4), (18.3, dict(lx=-80, ly=100, rx=80, ry=100), .3), (21.4, dict(tilt=.12, ms=.35), .6),
    (WAKE + .9, dict(open=1.15, ms=-.3, mw=.24, brow=-.6, bh=.5, tilt=0, sq=.05), .2, .45), (WAKE + 1.25, dict(open=.7, sq=0, mo=.4, mw=.3), .25), (WAKE + 1.7, dict(mo=0, open=.6, ms=-.1, tilt=.1), .3)])
DK = Track({**BASE, 'yaw': -.6, 'lean': -.16, 'open': .95, 'px': -.85, 'py': .45, 'brow': .3, 'ms': .45, 'mw': .3, 'lx': -60, 'ly': 90, 'rx': 80, 'ry': 40, 'rg': .6}, [
    (.55, dict(lx=-110, ly=-40, lg=.0, ms=.7, brow=.5), .22), (1.3, dict(lean=0, lx=-50, ly=110, ms=0, open=.8), .3),
    (4.0, dict(lean=-.2, open=.55, brow=-.3, ms=0), .26), (4.25, dict(open=.08, mo=.95, mw=.24, sq=.08, tilt=.1, lx=-60, ly=-80, lg=.6), .25), (4.95, dict(open=.55, mo=0, sq=0, tilt=0, lx=-60, ly=100), .3), (5.4, dict(lean=-.02, open=.45), .3),
    (7.3, dict(lean=-.34, tilt=-.3, open=.22, mo=.18, ms=-.3, py=.6, brow=-.3), .4), (7.62, dict(open=.05, brow=-.9, ms=-.7, sq=-.05), .14), (8.1, dict(lean=0, tilt=0, sq=0, open=.25, brow=-.2, ms=-.3), .3),
    (8.6, dict(yaw=.85, lean=.2, tilt=.12, px=.4, py=.5, lx=-40, ly=150, lg=.5), .35), (11.2, dict(yaw=.1, lean=0, tilt=0, px=0), .3), (11.45, {**SIT, 'lx': -80, 'ly': 70, 'rx': 80, 'ry': 70, 'open': .45}, .35),
    (11.95, dict(open=.05, ms=.1, tilt=-.18, lean=-.05, mo=.2, mw=.2, brow=.2, py=0), .6, .9),
    (SNORE - .25, dict(mo=.05, sq=.08, hy=-6), .2), (SNORE, dict(mo=1.0, mw=.3, sq=-.05, hy=4, tilt=-.32, brow=.6), .12, .5), (SNORE + .5, dict(mo=.75, sq=0, hy=0, tilt=-.26), .4),
    (CHOMP, dict(mo=0, ms=.9, mw=.34, blush=.6, tilt=-.2), .12, .5), (17.5, dict(ms=.5, blush=.2, mo=.15), .5), (18.6, dict(lx=-90, ly=100, rx=90, ry=100), .3),
    (WAKE + .9, dict(open=1.2, ms=-.4, mw=.22, mo=0, brow=-.7, bh=.6, tilt=0, sq=.06), .2, .45), (WAKE + 1.2, dict(sq=0, open=.75), .25), (WAKE + 1.6, dict(px=.6, yaw=.3), .3)])
KR = dict(lx=-50, ly=46, rx=68, ry=-24, lg=.4, rg=.95); SN = dict(yaw=.9, lean=.3, bend=.18, crouch=.22, lx=40, ly=0, rx=92, ry=-24, lg=.6, rg=.95, open=1.2, ms=.6, mw=.34, brow=-.2, px=.8)
KK = Track({**BASE, **KR, **SIT, 'fw': 10, 'yaw': .55, 'open': 1.45, 'px': .9, 'py': -.05, 'brow': -.4, 'bh': .3, 'ms': .25, 'mw': .26, 'lean': .04}, [
    (1.4, dict(px=1, py=0, ms=.6, mw=.32), .3), (2.6, dict(open=1.55, sq=.04), .3), (3.05, dict(crouch=0, fw=0, yaw=.3, lx=-60, ly=40, rx=20, ry=-30, rg=.95, ms=.95, mw=.42, brow=-.7, bh=.1, open=1.3, px=.8), .3), (3.6, dict(sq=.06), .15), (3.8, dict(sq=0), .2),
    (5.6, dict({**SIT, 'fw': 10}, yaw=.55, lx=-30, ly=-120, rx=40, ry=-190, lg=.4, rg=.95, ms=.7, mw=.36, brow=-.3, bh=.5, open=1.6), .3), (7.0, dict(open=1.7, bh=.8, ms=.95, mw=.44), .3),
    (8.3, dict(yaw=.75, rx=90, ry=-40, lx=-50, ly=46, open=1.2, mo=.25, mw=.16, ms=0, px=1, brow=.2), .3), (9.6, dict(mo=0, ms=.95, mw=.42, brow=-.6, bh=-.2, open=.9, px=.7), .3, .5), (10.3, dict(open=1.3, brow=-.3), .2),
    (11.05, dict(crouch=.3, fw=0, lean=.2, lx=-40, ly=-60, rx=100, ry=-60), .2), (11.5, {**SN}, .22),
    (13.95, dict(lean=.42, bend=.25, crouch=.25, rx=120, ry=-40, open=1.1, px=1, py=.2, ms=.3), .3), (14.7, dict(lean=.48, open=1.3, ms=.1, mw=.2), .3),
    (SNORE, dict(lean=-.12, bend=0, crouch=0, open=1.55, sq=.08, brow=-.6, bh=1, ms=-.3, mw=.16, mo=.2, lx=-80, ly=-60, rx=80, ry=-60, lg=0, rg=0, py=-.6), .14, .45),
    (15.85, dict(lean=-.3, crouch=.5, sq=0, lx=-40, ly=70, rx=40, ry=70, lg=.2, rg=.2, py=.6, px=.2), .16), (CATCH, dict(lean=-.05, crouch=.35, open=1.5, mo=0, ms=-.4, mw=.14, py=0, px=.6), .2),
    (17.5, dict(crouch=0, lean=0, open=.8, ms=.4, mw=.3, tilt=-.12, brow=.3, bh=-.2, sq=-.04), .3), (17.75, dict(sq=0), .2), (18.1, dict(lean=.1, yaw=.6, open=1.05, tilt=0, ms=.5), .25),
    (18.25, dict(lx=-66, ly=-190, rx=66, ry=-190, lg=.3, rg=.3, lean=0, yaw=.8, ms=.7), .2), (18.8, dict(crouch=.4, lean=.3, lx=-60, ly=20, rx=60, ry=20), .16), (19.0, dict(crouch=0, lean=.1, yaw=.5, lx=-50, ly=60, rx=50, ry=60), .16),
    (19.4, dict(lx=-66, ly=-190, rx=66, ry=-190, yaw=.8), .2), (19.75, dict(crouch=.4, lean=.3, lx=-60, ly=20, rx=60, ry=20), .16), (19.95, dict(crouch=0, lean=0, yaw=-.7, lx=-50, ly=60, rx=50, ry=60, px=-.8), .2),
    (20.12, dict(lx=-90, ly=-150, rx=60, ry=-190, lg=.8, rg=.8, lean=-.12, yaw=-.4), .14), (20.5, dict(lx=-140, ly=-200, rx=-40, ry=-220, lean=-.2), .14), (20.8, dict(lx=-50, ly=60, rx=50, ry=60, lean=0, lg=.5, rg=.5, ms=.6, mw=.3, open=.9), .25),
    (21.15, dict({**SIT, 'fw': 30}, yaw=0, px=0), .3), (21.5, dict(lx=-60, ly=-170, rx=60, ry=-170, open=.12, mo=.85, mw=.24, sq=.08), .3), (22.0, dict(lx=-40, ly=60, rx=40, ry=60, mo=0, sq=0, open=.05, ms=.25, tilt=.2, lean=.06), .5),
    (WAKE, dict(open=1.6, sq=.1, tilt=0, lean=0, ms=.6, mw=.3, brow=-.3, bh=1, px=0, py=-.3), .12, .4), (WAKE + .2, dict(sq=0, ms=.95, mw=.44), .2), (WAKE + .3, dict(crouch=0, fw=0, lx=-90, ly=-200, rx=90, ry=-200, lg=.1, rg=.1), .2),
    (WAKE + 1.3, dict(lx=-80, ly=40, rx=150, ry=-150, yaw=.6, px=.9, lg=.5, rg=0), .2), (WAKE + 1.8, dict(yaw=-.2, px=-.6, rx=60, ry=-40, lx=-110, ly=10, lg=.3, lean=-.1), .25)])
def fin(P, who, t, W_, sw=1.0):
    ft, w, bob, sg, v = W_(t); p = dict(P); p['mo'] = max(p['mo'], talk(who, t) * .62); p['dy'] += (6 * bob - 3 * w) * (1 if who != 'KID' else .8); p['lean'] += .00012 * v * (1 - .3 * w); p['crouch'] += .035 * w; p['sq'] += .007 * math.sin(t * 2.3 + ord(who[0])) * (1 - w)
    if sw and p['ly'] > 45: p['lx'] += 46 * sg * sw; p['ly'] -= 10 * abs(sg) * sw
    if sw and p['ry'] > 45: p['rx'] -= 46 * sg * sw; p['ry'] -= 10 * abs(sg) * sw
    o = {'MOM': 0, 'KID': 1.3, 'DAD': 2.2}[who]; b = (t + o) % 2.9
    if b < .13 and .5 < p['open'] < 1.3: p['open'] *= abs(b / .065 - 1)
    return p, ft
def snore(t):
    """slow breathing in the sleepers' chests and mouths"""
    return .5 + .5 * math.sin((t - 12) * 2 * math.pi / 2.1)
def mom_p(t):
    p, ft = fin(MK(t), 'MOM', t, WM)
    if 11.7 < t < WAKE + .9: p['sq'] += .02 * snore(t + .6); p['open'] = min(p['open'], .05)
    return p, ft
def dad_p(t):
    p, ft = fin(DK(t), 'DAD', t, WD)
    if 12.0 < t < SNORE - .3 or 17.6 < t < WAKE + .9: s = snore(t); p['mo'] = max(p['mo'], .1 + .32 * s); p['sq'] += .03 * s; p['open'] = min(p['open'], .05)
    if CHOMP < t < 17.2: p['mo'] = .14 * max(0, math.sin((t - CHOMP) * 22)); p['sq'] += .02 * math.sin((t - CHOMP) * 22)
    return p, ft
def kid_p(t):
    p, ft = fin(KK(t), 'KID', t, WK, .7)
    if .5 < t < 1.35: p['yaw'] += .28 * math.sin((t - .5) * 15) * (1 - seg(t, 1.1, 1.35))                  # no-no-no head shake
    if 5.8 < t < 8.2: p['dy'] -= 14 * abs(math.sin(t * 7)); p['sq'] += .03 * math.sin(t * 14)          # bouncing, wide awake
    if t < 11.55 or 22.0 > t > 21.1 or (WAKE + .3 > t > 21.1): ft = [(0, 0), (0, 0)]
    if t > WAKE + .3: e = t - WAKE - .3; ft = [(0, -10), (0, -10)] if e < 1.75 and abs(math.sin(e * 5.4)) > .15 else ft
    return p, ft
def lag(ch, pf, xf, yf, t):
    a = geom(ch, pf(t)[0], xf(t), yf(t))['head']; b = geom(ch, pf(t - .07)[0], xf(t - .07), yf(t - .07))['head']; return (b[0] - a[0]) / 110, (b[1] - a[1]) / 110
def head_of(ch, pf, xf, yf, t): return geom(ch, pf(t)[0], xf(t), yf(t))['head']
def mhead(t): return head_of(MOM, mom_p, mom_x, par_y, t)
def dhead(t): return head_of(DAD, dad_p, dad_x, par_y, t)
def khead(t): return head_of(KID, kid_p, kid_x, kid_y, t)

# ------------------------------------------------------------ props in motion
def gifts(t):
    """[(x, y, angle, scale, owner)] for Mom's present and Dad's present"""
    out = []
    for who, hx, xf, t_take, t_put, put_x in (('MOM', mhead, mom_x, 18.2, 18.8, TRX - 100), ('DAD', dhead, dad_x, 19.4, 19.75, TRX + 80)):
        x = xf(t); y = par_y(t)
        if t < 8.4: q = (x + 92, y - 250, .1, .8, who + 'b')
        elif t < 11.1: q = (x - 100, y - 44 - 4 * abs(math.sin(t * 6)), -.25 + .05 * math.sin(t * 6), .8, who + 'd')
        elif t < 11.6 + (who == 'DAD') * .2: u = seg(t, 11.1, 11.55 + (who == 'DAD') * .2); q = (lerp(x - 100, x, u), lerp(-44, -96, u), lerp(-.25, 0, u), .8, who + 'd')
        elif t < t_take: q = (x, -96 + 3 * snore(t), 0, .8, who + 'l')
        elif t < t_put: k = khead(t); u = seg(t, t_take, t_take + .15); q = (lerp(x, k[0], u), lerp(-96, k[1] - 170, u), .06 * math.sin(t * 14), .8, 'KID')
        else: u = seg(t, t_put, t_put + .12); q = (put_x, lerp(-96 + 0, -42, 1), 0, .8, 'tree')
        out.append(q)
    return out
def grip(q, d=58, dy=6): x, y, a, s = q[:4]; return (x - d * s, y + dy), (x + (d - 2) * s, y + dy)
def plate_pos(t):
    """x, y, angle, layer"""
    x0, y0 = TBL + 40, TBY - 10
    if t < LAUNCH: return x0, y0, 0
    h = mhead(t); top = (h[0] + 4, h[1] - MOM['R'] - 2); ha = geom(MOM, mom_p(t)[0], 0, 0)['ha']
    if t < PHAT: u = (t - LAUNCH) / (PHAT - LAUNCH); return lerp(x0, top[0], u), lerp(y0, top[1], u) - 420 * math.sin(math.pi * u) * (1 - .3 * u), 4 * math.pi * u + .3 * math.sin(u * 9)
    b = math.exp(-(t - PHAT) * 8) * math.sin((t - PHAT) * 30) * .2; return top[0], top[1] - 12 * abs(b), ha + b
def cookie_pos(t):
    x0, y0 = TBL + 34, TBY - 26
    if t < LAUNCH: return x0, y0, 0, 1
    if t < CHOMP: h = dhead(t); ha = geom(DAD, dad_p(t)[0], 0, 0)['ha']; m = (h[0] + .74 * DAD['R'] * math.sin(-ha), h[1] + .74 * DAD['R'] * math.cos(ha)); u = (t - LAUNCH) / (CHOMP - LAUNCH); return lerp(x0, m[0], u), lerp(y0, m[1], u) - 640 * math.sin(math.pi * u) * (1 - .2 * u), 9 * u, lerp(1, .8, u)
    return None
def glass_pos(t):
    """x, y (bottom centre), angle"""
    x0, y0 = TBL - 46, TBY - 6
    if t < 15.42: return x0, y0, 0
    if t < FALL: u = seg(t, 15.42, 15.6); v = (t - 15.6) / (FALL - 15.6); return lerp(x0, TBL - 82, max(0, v)) if t > 15.6 else x0, y0 - 16 * u, -1.55 * u - (3 * max(0, v) if t > 15.6 else 0)
    k = hands_world(KID, kid_p(t)[0], kid_x(t), kid_y(t)); hx = ((k[0][0] + k[1][0]) / 2, (k[0][1] + k[1][1]) / 2 + 30)
    if t < CATCH: u = (t - FALL) / (CATCH - FALL); return lerp(TBL - 82, hx[0], u), lerp(y0 - 16, hx[1], u * u), -1.55 - 3 - 2 * u
    if t < 17.75: return hx[0], hx[1], lerp(-6.55 + 2 * math.pi, 0, seg(t, CATCH, CATCH + .3))
    if t < 18.0: u = seg(t, 17.75, 18.0); return lerp(hx[0], x0, u), lerp(hx[1], y0, u), 0
    return x0, y0, 0
def torch(t):
    """flashlight: hand position or on the floor, aim angle, on?"""
    if t < 15.85:
        k = hands_world(KID, kid_p(t)[0], kid_x(t), kid_y(t))[1]
        if t < 3.05: tg = (DOOR + 10, -430)
        elif t < 5.7: tg = (k[0] + 30, k[1] - 400)
        elif t < 8.2: tg = (lerp(-500, 700, .5 + .5 * math.sin((t - 5.7) * 2.4)), -650 + 60 * math.sin((t - 5.7) * 4.8)) if t < 7.4 else (DOOR + 20, -480)
        elif t < 11.0: tg = (lerp(DOOR + 40, 900, seg(t, 8.4, 10.6)), -360)
        elif t < 13.9: tg = (k[0] + 500, -60)
        else: hd = (mhead(t)[0] + dhead(t)[0]) / 2; tg = (hd, -330)
        a = math.atan2(tg[1] - k[1], tg[0] - k[0]); return k[0] + 14 * math.cos(a), k[1] + 14 * math.sin(a), a, tg
    u = seg(t, 15.85, 16.25); x = lerp(TBL - 30, TBL - 250, u); y = lerp(-140, 20, u * u) - 50 * math.sin(math.pi * u); a = lerp(-.6, 3.14 + .05, u) if u < 1 else 3.19
    return x, y, a, (x - 700, 10)

# ============================================================ camera, frame
CAMX = [(0, -95), (2.6, -90), (3.4, -100), (5.6, -90), (6.4, -95), (8.3, -40), (10.6, 1150), (11.9, 1470), (13.2, 1420), (14.4, 1390), (15.4, 1440), (16.6, 1400), (17.6, 1440), (18.5, 1680), (19.9, 1740), (20.9, 1530), (22.4, 1515), (T, 1530)]
CAMZ = [(0, 1.22), (2.6, 1.2), (3.4, 1.26), (5.6, 1.2), (6.4, 1.26), (8.3, 1.1), (10.6, 1.05), (11.9, 1.24), (13.2, 1.18), (14.4, 1.24), (15.4, 1.1), (16.6, 1.18), (17.6, 1.3), (18.5, 1.16), (19.9, 1.16), (20.9, 1.24), (22.4, 1.36), (WAKE, 1.3), (T, 1.22)]
HITS = ((PHAT, .8), (CATCH, .5), (SNORE, .4), (WAKE, .6))
def camera(t):
    z = spline(t, CAMZ); q = sum(a * math.exp(-(t - t0) * 7) for t0, a in HITS if t >= t0); z *= 1 + .016 * q; y = -520 / z + 40 * seg(t, 11, 12)
    return Cam(spline(t, CAMX) + 5 * math.sin(t * .7), y, z, 8 * q * math.sin(t * 53), 8 * q * math.sin(t * 44 + 1))
BULBS = [(random.Random(k).uniform(-1, 1), k) for k in range(30)]
def fx(c, t):
    def rays(t0, x, y, r0, r1, n=9, cl='yellow', d=.32, a0=-2.9, a1=-.24):
        u = (t - t0) / d
        if 0 < u < 1:
            for k in range(n): a = lerp(a0, a1, k / (n - 1)); p0 = lerp(r0, r1, ease(u)); p1 = lerp(r0, r1, ease(min(1, u * 1.7))) + 10; [ln(c, [(x + p0 * math.cos(a), y + p0 * math.sin(a)), (x + p1 * math.cos(a), y + p1 * math.sin(a))], w * (1 - u * .6), q) for w, q in ((15, 'ink'), (8, cl))]
    def dust(t0, x, y, n=8, s=1, d=.55):
        u = (t - t0) / d
        if 0 < u < 1:
            for k in range(n): r = random.Random(k + int(t0 * 10)); a = -math.pi * r.random(); q = 110 * s * (1 - (1 - u) ** 2) * r.uniform(.5, 1.2); R = 26 * s * r.uniform(.5, 1) * (1 - u); ell(c, x + q * 1.6 * math.cos(a), y + q * .5 * math.sin(a), R + 3, R + 3); fill(c, 'ink', .6 * (1 - u)); ell(c, x + q * 1.6 * math.cos(a), y + q * .5 * math.sin(a), R, R); fill(c, 'paper', .9)
    k = khead(t)
    rays(.02, k[0], k[1] - 20, 110, 170, 7); rays(3.15, k[0], k[1] - 20, 110, 180, 9); rays(PHAT, mhead(t)[0], mhead(t)[1] - 80, 70, 170, 9, 'orange', .3, -3.3, .16); rays(WAKE, k[0], k[1] - 20, 110, 200, 11); rays(WAKE + .9, (MX + DX) / 2, -430, 150, 230, 9, 'paper')
    dust(11.53, BEDX + 200, 24, 6, .7); dust(CATCH - .05, TBL - 140, 20, 6, .7); dust(16.25, TBL - 250, 20, 5, .5); dust(11.6, MX, 20, 6, .8); dust(11.85, DX, 20, 6, .8)
    # snore z's: Dad (and Mom, smaller) while asleep; the kid joins at the end
    for who, x0, t0, t1, s in (('DAD', DX, 12.1, WAKE + .9, 1), ('MOM', MX, 12.6, WAKE + .9, .7), ('KID', 1510, 22.1, WAKE, .6)):
        if t0 < t < t1:
            h = {'DAD': dhead, 'MOM': mhead, 'KID': khead}[who](t)
            for j in range(3):
                u = ((t - t0) / 2.1 + j / 3) % 1; a = math.sin(math.pi * u) * clamp((t - t0) * 2) * clamp((t1 - t) * 3) * (0 if who == 'DAD' and SNORE - .3 < t < 17.6 else 1); zz(c, h[0] + 60 + 90 * u, h[1] - 90 - 200 * u + 14 * math.sin(u * 8), s * (.6 + .7 * u), a)
    if SNORE - .05 < t < SNORE + .55: u = (t - SNORE + .05) / .6; h = dhead(t); [ln(c, [(h[0] + 30 + 40 * k, h[1] - 60 - 60 * k), (h[0] + 70 + 90 * k + 80 * u, h[1] - 100 - 120 * k - 60 * u)], 12 * (1 - u), 'ink') for k in range(3)]
    if CHOMP < t < 17.0: h = dhead(t); u = (t - CHOMP) / .85; [(ell(c, h[0] + 30 + 50 * u * (k - 1), h[1] + 70 + 60 * u * u, 4, 4), fill(c, mix('skin', 'brick', .3), 1 - u)) for k in range(3)]
def beam(c, out, cam, t):
    x, y, a, tg = torch(t); L = math.hypot(tg[0] - x, tg[1] - y) + 60; L = min(L, 1400); s = .2 if t < 15.85 else .14; o = .95 if t < 15.85 else .7
    g = cairo.LinearGradient(x, y, x + L * math.cos(a), y + L * math.sin(a)); g.add_color_stop_rgba(0, 1, .95, .7, .34 * o); g.add_color_stop_rgba(1, 1, .95, .7, .0)
    c.new_path(); c.move_to(x, y); c.line_to(x + L * math.cos(a - s), y + L * math.sin(a - s)); c.line_to(x + L * math.cos(a + s), y + L * math.sin(a + s)); c.close_path(); c.set_source(g); c.fill()
    glow(out, cam, x + (L - 60) * math.cos(a), y + (L - 60) * math.sin(a), 150 + L * .08, (1, .92, .65), .3 * o); glow(out, cam, x, y, 46, (1, .95, .8), .5)
    if 3.05 < t < 5.7: k = khead(t); glow(out, cam, k[0], k[1] + 50, 120, (1, .85, .5), .3)
BG = None
def render_t(t):
    global BG
    if BG is None: BG = house()
    cam = camera(t); z = cam.z; x0, y0 = cam.cx - (W / 2 + cam.sx) / z, cam.cy - (H / 2 + cam.sy) / z; k = SC / z; M_ = np.float32([[k, 0, (x0 - X0) * SC], [0, k, (y0 - TOP + 60) * SC]]); out = cv2.warpAffine(BG, M_, (W, H), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE).astype(np.float32); vis = lambda a, b: b > cam.cx - 620 / z and a < cam.cx + 620 / z
    def lay(fn, a, b, c_, d, **kw):
        if vis(a, c_): L = Layer(cam, a, b, c_, d); fn(L.c); L.paint(out, **kw)
    prop = dict(rim=.26, shade=.22, lit=.95); d = dawn(t)
    if vis(WIN_B[0], WIN_B[0] + WIN_B[2]): lay(lambda c: (sky(c, t, WIN_B, moon_b(t)), hands(c, CLK_B, hours_b(t))), WIN_B[0] - 30, WIN_B[1] - 30, CLK_B[0] + 80, WIN_B[1] + WIN_B[3] + 30, rim=0, shade=0, lit=.9)
    elif vis(CLK_B[0] - 70, CLK_B[0] + 70): lay(lambda c: hands(c, CLK_B, hours_b(t)), CLK_B[0] - 70, CLK_B[1] - 70, CLK_B[0] + 70, CLK_B[1] + 70, rim=0, shade=0, lit=.9)
    lay(lambda c: (sky(c, t, WIN_L, moon_l(t)), hands(c, CLK_L, hours_l(t))), CLK_L[0] - 70, WIN_L[1] - 30, WIN_L[0] + WIN_L[2] + 30, WIN_L[1] + WIN_L[3] + 30, rim=0, shade=0, lit=.9)
    glow(out, cam, X0 + 70, -330, 300, (1, .8, .45), .35 + .03 * math.sin(t * 2)); glow(out, cam, X0 + 70, -330, 60, (1, .95, .8), .5)
    if vis(TRX - 400, TRX + 400):
        glow(out, cam, TRX, -500, 520, (1, .75, .4), .22)
        for u, k_ in BULBS: v = (k_ * .618) % 1; yy = -110 - v * 720; xx = u * 262 * (1 - v * .93); on = .5 + .5 * math.sin(t * 3.2 + k_ * 2.1); X, Y = TRX + xx * 1.03, SEAM + 50 + yy * 1.03; cl = ('yellow', 'orange', 'paper')[k_ % 3]; glow(out, cam, X, Y, 44, cl, .2 + .5 * on); glow(out, cam, X, Y, 10, (1, .97, .85), .5 + .5 * on)
        glow(out, cam, TRX, SEAM + 50 - 1125 * .82 * .8, 190, 'yellow', .4 + .06 * math.sin(t * 4))
    for x_, y_, w_, n_ in ((560, -1250, 720, 2), (1760, -1250, X1 - 1780, 2)):
        for i in range(n_ * 5):
            u = (i + .5) / (n_ * 5); X = x_ + w_ * u; Y = y_ + 70 * math.sin(math.pi * ((u * n_) % 1)); on = .5 + .5 * math.sin(t * 2.6 + i * 1.9); glow(out, cam, X, Y, 46, ('yellow', 'orange', 'paper')[i % 3], .22 + .45 * on); glow(out, cam, X, Y, 9, (1, .97, .85), .6)
    lit_ = lambda x: dict(ldir=(-.6 if x > X0 + 300 else .6, -1), lit=1.0 + .1 * d, warm=(1, .78, .45))
    mp, mf = mom_p(t); dp, df = dad_p(t); kp, kf = kid_p(t); mx, my, dx, dy, kx, ky = mom_x(t), par_y(t), dad_x(t), par_y(t), kid_x(t), kid_y(t); G = gifts(t)
    def hold(who):
        for q in G:
            if q[4] == who: g = grip(q); return dict(l=g[0], r=g[1])
        return {}
    # ---- parents (behind the wall in the doorway, or in the rooms)
    def parent(c, ch, p, x, y, f, who, clip):
        if clip: c.new_path(); c.rectangle(DOOR - DW / 2, SEAM - DH, DW, DH + 6); c.clip()
        gg = [q for q in G if q[4][:3] == who[:3]]; g = gg[0] if gg else None; tag = g[4] if g else ''; hd = {}
        if tag.endswith('b'): present(c, *g[:4]); hd = dict(r=(g[0] - 30, g[1] + 20))
        if tag.endswith('d'): present(c, *g[:4]); hd = dict(l=(g[0] + 6, g[1] - 50)) if who == 'MOM' else dict(l=(g[0] + 6, g[1] - 50))
        if tag.endswith('l'): hd = dict(zip('lr', grip(g, 56, 8)))
        if who == 'MOM' and 14.95 < t < LAUNCH + .1: hd = dict(hd, l=(TBL + 80 - 10 * seg(t, SNORE, LAUNCH), TBY - 18 + 8 * seg(t, SNORE, LAUNCH)))
        hat = None
        draw_char(c, ch, p, x, y, f, lag(ch, mom_p if who == 'MOM' else dad_p, mom_x if who == 'MOM' else dad_x, par_y, t), hold=hd, mid=(lambda c: present(c, *g[:4])) if tag.endswith('l') else None)
    def d_par(who):
        ch, p, x, f = (MOM, mp, mx, mf) if who == 'MOM' else (DAD, dp, dx, df); ins = INSIDE(t)
        if not ins: soft_shadow(out, cam, x + 14, my + 4, 110, 26, .5 if t < 11 else .4)
        kw = lit_(x) if not ins else dict(ldir=(-.4, -1), lit=.82, rim=.22, tint=(.85, .9, 1.05))
        lay(lambda c: parent(c, ch, p, x, my, f, who, ins), x - 340, my - 820, x + 340, my + 130, **kw)
    def d_kid():
        hd = hold('KID')
        if CATCH - .1 < t < 18.0: gp = glass_pos(t); hd = dict(l=(gp[0] - 28, gp[1] - 30), r=(gp[0] + 28, gp[1] - 30)) if t > CATCH - .02 else hd
        if 20.1 < t < 20.6: hd = dict(l=blanket_shape(seg(t, 20.15, 20.75))[2])
        def body(c):
            draw_char(c, KID, kp, kx, ky, kf, lag(KID, kid_p, kid_x, kid_y, t), hold=hd, back=hold('KID') != {}, mid=None)
            if t < 15.85: x, y, a, _ = torch(t); flashlight(c, x, y, a)
            for q in G:
                if q[4] == 'KID': present(c, *q[:4]); [hand(c, h_, .3 if i else 2.8, .6, .95, -1 if i else 1) for i, h_ in enumerate(grip(q, 62, 10))]
        lay(body, kx - 300, ky - 640, kx + 300, ky + 130, **lit_(kx))
    # ---- bedroom
    if vis(-700, 560):
        if 3.05 <= t < 5.75: lay(lambda c: duvet(c, t), BEDX - 160, BEDY - 160, 40, BEDY + 140, **prop); d_kid()
        elif t < 11.25: d_kid(); lay(lambda c: duvet(c, t), BEDX - 160, BEDY - 160, 40, BEDY + 140, **prop)
        else: lay(lambda c: duvet(c, t), BEDX - 160, BEDY - 160, 40, BEDY + 140, **prop)
        if INSIDE(t): d_par('DAD'); d_par('MOM')
    if not INSIDE(t): d_par('MOM'); d_par('DAD')
    # ---- living room props
    if vis(TBL - 200, TBL + 200):
        gp = glass_pos(t)
        if t < FALL or t > 17.95: lay(lambda c: glass(c, *gp), TBL - 200, TBY - 200, TBL + 100, TBY + 40, **prop)
        pp = plate_pos(t)
        if t < LAUNCH: lay(lambda c: (plate(c, *pp), cookie(c, *cookie_pos(t)[:3])), TBL - 60, TBY - 80, TBL + 140, TBY + 30, **prop)
    for q in G:
        if q[4] == 'tree': soft_shadow(out, cam, q[0], -4, 70, 16, .4); lay(lambda c: present(c, *q[:4]), q[0] - 130, q[1] - 130, q[0] + 130, q[1] + 120, **prop)
    if 11.2 < t: soft_shadow(out, cam, kx + 10, 18, 70, 18, .45)
    if t > 11.25: d_kid() if t < 21.0 else None
    if t >= 21.0: d_kid()
    if vis(MX - 200, DX + 240): lay(lambda c: blanket(c, t), MX - 220, -600, DX + 260, 90, **prop)
    if t >= LAUNCH and plate_pos(t): pp = plate_pos(t); lay(lambda c: plate(c, *pp), pp[0] - 120, pp[1] - 120, pp[0] + 120, pp[1] + 120, **prop)
    cp = cookie_pos(t)
    if cp and t >= LAUNCH: lay(lambda c: cookie(c, *cp[:2], cp[2], cp[3]), cp[0] - 60, cp[1] - 60, cp[0] + 60, cp[1] + 60, **prop)
    if FALL <= t <= 17.95: gp = glass_pos(t); lay(lambda c: glass(c, *gp), gp[0] - 120, gp[1] - 140, gp[0] + 120, gp[1] + 100, **prop)
    if t >= 15.85: x, y, a, _ = torch(t); lay(lambda c: flashlight(c, x, y, a), x - 80, y - 80, x + 80, y + 80, **prop)
    L = Layer(cam, cam.cx - 700, cam.cy - 1100, cam.cx + 700, cam.cy + 1100); beam(L.c, out, cam, t); fx(L.c, t); L.paint(out, rim=0, shade=0)
    if d > 0:                                                                   # sunrise through the living-room window
        out *= (1 + d * np.array([-.04, .08, .2], np.float32)); x, y, w_, h_ = WIN_L
        glow(out, cam, x + w_ / 2, y + h_ / 2, 520, (1, .8, .45), .45 * d); glow(out, cam, x + w_ / 2 + 120, 20, 600, (1, .8, .5), .28 * d)
    return np.clip(out, 0, 255)

# ============================================================ on-screen words, comic style (Ashish 22 Dec: "put some text, but in a different style")
# speech bubbles (Comic Relief Bold, ink on paper, tail to the speaker), sound words (Anton, orange, tilted), time tags (sticky note)
BUBBLES = [('KID', .2, 1.35, "I'm NOT tired.", 0), ('KID', 3.5, 4.5, 'STILL not tired!', 0), ('KID', 7.1, 8.1, 'NOT. TIRED.', 1), ('MOM', 11.6, 12.5, 'just ONE second...', 0),
           ('KID', 17.5, 18.2, 'phew.', 0), ('KID', 23.0, 24.0, "IT'S CHRISTMAS!!", 1), ('DAD', 24.05, T, 'five more minutes...', 0)]
SFXW = [(4.25, 5.0, 'YAAAWN', 'DAD', -.12, 74), (SNORE, 15.9, 'SNNNRRK!', 'DAD', .1, 104), (PHAT, PHAT + .6, 'CLANG!', 'MOM', -.14, 92), (CATCH, CATCH + .55, 'GOT IT!', 'KID', .1, 70)]
TAGS = [(2.65, 3.6, 'MIDNIGHT'), (5.65, 6.6, '3 AM'), (21.5, 22.6, '7 AM')]
def _txt_path(c, s, font, size):
    c.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size); e = c.text_extents(s); return e
def bubble(c, hx, hy, s, e, life, shout):
    size = 76 if not shout else 84; e_ = _txt_path(c, s, 'Comic Relief', size); w, h = min(e_.width + 90, 900), size * 1.7
    bx = clamp(hx, 70 + w / 2 + 40, W - 130 - w / 2 - 40); by = clamp(hy - 120 - h / 2, 270 + h / 2, 1480); k = spring(e, .22, .5) * (1 - seg(e, life - .12, life))
    if k < .02: return
    c.save(); c.translate(bx, by); c.scale(k, k); c.rotate(.02 if hx > W / 2 else -.02)
    tx, ty = clamp(hx - bx, -w / 2 + 40, w / 2 - 40), h / 2 - 4; tip = (clamp(hx - bx, -w / 2 - 30, w / 2 + 30), min(hy - by - 10, h / 2 + 90))
    def shape():
        c.new_path()
        if shout:
            n = 22
            for i in range(n):
                a = 2 * math.pi * i / n; r = 1 if i % 2 == 0 else .88; c.line_to(r * (w / 2 + 70) * math.cos(a), r * (h / 2 + 46) * math.sin(a))
            c.close_path()
        else: ell(c, 0, 0, w / 2 + 40, h / 2 + 18)
        c.move_to(tx - 26, ty - 10); c.line_to(*tip); c.line_to(tx + 18, ty - 10); c.close_path()
    c.save(); c.translate(6, 9); shape(); c.set_source_rgba(*C['ink'], .35); c.fill(); c.restore()
    shape(); c.set_line_width(9); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgb(*C['ink']); c.stroke_preserve(); c.set_source_rgb(1, .98, .93); c.fill()
    _txt_path(c, s, 'Comic Relief', size); c.move_to(-e_.width / 2 - e_.x_bearing, -e_.height / 2 - e_.y_bearing); c.set_source_rgb(*C['ink']); c.show_text(s); c.restore()
def sfx_word(c, x, y, s, e, life, rot, size):
    k = spring(e, .16, .4) * (1 - seg(e, life - .1, life))
    if k < .02: return
    c.save(); c.select_font_face('Anton'); c.set_font_size(size); ex = c.text_extents(s); c.translate(clamp(x, 80 + ex.width / 2, W - 150 - ex.width / 2), clamp(y, 300, 1450)); c.rotate(rot); c.scale(k, k); c.move_to(-ex.width / 2 - ex.x_bearing, ex.height / 2); c.text_path(s)
    c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgb(*C['ink']); c.set_line_width(size * .2); c.stroke_preserve(); g = cairo.LinearGradient(0, -ex.height / 2, 0, ex.height / 2); g.add_color_stop_rgb(0, *C['yellow']); g.add_color_stop_rgb(1, *C['orange']); c.set_source(g); c.fill(); c.restore()
def tag(c, s, e, life):
    k = spring(e, .2, .5) * (1 - seg(e, life - .12, life))
    if k < .02: return
    c.save(); c.translate(220, 330); c.rotate(-.06); c.scale(k, k); c.select_font_face('Anton'); c.set_font_size(66); ex = c.text_extents(s); w = ex.width + 60
    c.new_path(); c.rectangle(-w / 2 + 7, -52 + 9, w, 104); c.set_source_rgba(*C['ink'], .35); c.fill(); c.new_path(); c.rectangle(-w / 2, -52, w, 104); c.set_source_rgb(*C['ink']); c.set_line_width(8); c.stroke_preserve(); c.set_source_rgb(*C['yellow']); c.fill()
    c.new_path(); c.rectangle(-30, -66, 60, 26); c.set_source_rgba(1, 1, 1, .55); c.fill(); c.move_to(-ex.width / 2 - ex.x_bearing, ex.height / 2 - 2); c.set_source_rgb(*C['ink']); c.show_text(s); c.restore()
def comic_words(c, t):
    cam = camera(t); hf = dict(KID=(khead, KID), MOM=(mhead, MOM), DAD=(dhead, DAD))
    for a, b, s in TAGS:
        if a <= t < b: tag(c, s, t - a, b - a)
    for a, b, s, who, rot, size in SFXW:
        if a <= t < b: h = hf[who][0](t); x, y = cam.px(h[0], h[1]); sfx_word(c, x + 150 * cam.z, y - 230 * cam.z, s, t - a, b - a, rot, size)
    for who, a, b, s, shout in BUBBLES:
        if a <= t < b: f, ch = hf[who]; h = f(t); x, y = cam.px(h[0], h[1] - ch['R'] * 1.25); bubble(c, x, y, s, t - a, b - a, shout)
VIG = None; GR = None
def blur_amt(t): return 5 if 8.6 < t < 10.6 or 11.25 < t < 13.6 or LAUNCH < t < CATCH or 18.2 < t < 19.8 or 20.15 < t < 20.75 or 2.6 < t < 3.4 or 5.6 < t < 6.4 else 1
def render(f, subs=True):
    global VIG, GR
    t = f / FPS; n = blur_amt(t); A = render_t(t) if n == 1 else sum(render_t(max(0, t + (i / (n - 1) - .5) * .5 / FPS)) for i in range(n)) / n
    if VIG is None: X, Y = np.meshgrid(np.linspace(-1, 1, W), np.linspace(-1, 1, H)); VIG = (1 - .38 * np.clip(np.hypot(X * .85, Y * .95) - .5, 0, 1) ** 1.3)[..., None].astype(np.float32); GR = np.random.default_rng(5).normal(0, 2.4, (H + 60, W + 60, 1)).astype(np.float32)
    b = cv2.resize(A, (W // 4, H // 4), interpolation=cv2.INTER_AREA); b = cv2.GaussianBlur(np.clip(b - 160, 0, 95).astype(np.float32), (0, 0), 9); A = A + cv2.resize(b, (W, H)) * .55
    x = A / 255; x = x * (1 + .13 * (x - .32)); x[..., 0] *= .98; x[..., 2] = x[..., 2] * 1.02 + .004; r = random.Random(f // 2); q, p = r.randrange(60), r.randrange(60); A = np.clip(x * 255 * VIG + GR[q:q + H, p:p + W], 0, 255).astype(np.uint8)
    out = np.dstack([A, np.full((H, W, 1), 255, np.uint8)]).copy(); s = cairo.ImageSurface.create_for_data(out, cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
    if subs: comic_words(c, t)
    if subs and WORDS:
        for a, b_, st, sz in SUBS:
            if a <= t < b_: subtitle(c, st, 1492, sz, t - a, b_ - a)
    s.flush(); return out
if __name__ == '__main__':
    m = sys.argv[1]
    if m == 'test': [cv2.imwrite(f'out/s{float(f):05.2f}.png', render(int(round(float(f) * FPS)))[..., :3]) for f in sys.argv[2:]]
    elif m == 'chunk':
        p = subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgra -s 1080x1920 -r {FPS} -i - -c:v libx264 -preset veryfast -crf 17 -pix_fmt yuv420p {sys.argv[2]}'.split(), stdin=subprocess.PIPE); [p.stdin.write(render(f).tobytes()) for f in range(int(sys.argv[3]), int(sys.argv[4]))]; p.stdin.close(); p.wait()
    else:
        house(); n = 8; st = -(-N // n); jobs = [(i, i * st, min(N, (i + 1) * st)) for i in range(n)]; run = []; env = dict(os.environ, CHUNK='1', OMP_NUM_THREADS='1')
        for i, a, b in jobs:
            while sum(q.poll() is None for q in run) >= (os.cpu_count() or 2): __import__('time').sleep(.5)
            run.append(subprocess.Popen([sys.executable, __file__, 'chunk', f'out/_s{i}.mp4', str(a), str(b)], env=env))
        assert all(q.wait() == 0 for q in run); open('out/_s.txt', 'w').writelines(f"file '_s{i}.mp4'\n" for i in range(n)); subprocess.run('ffmpeg -v error -y -f concat -safe 0 -i out/_s.txt -c copy out/_silent_stayup.mp4'.split(), check=True)
