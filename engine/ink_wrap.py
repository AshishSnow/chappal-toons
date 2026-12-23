"""INK 3: "Wrapping is EASY." (wrap_dad). Dec 23: Dad kneels on the rug to wrap ONE box. The paper is too short... then the roll
unrolls across the whole room (too long)... the tape ends up on his mustache... he spins to do it 'his way' and wraps HIMSELF, topples.
The kid drops the box into a gift bag in one move. Mom walks in, sees a Dad-shaped present, sticks a bow on it: "Ooh... for ME?"
"Can we RETURN him?" - "No receipt."
One take. Hall door (x -620..-320) | Christmas tree (150) | rug + Dad + box (850..990) | window + kid (1250..1650) | armchair, fireplace (1700..2250).
Floor y = 0, wall seam y = -80. Rig + light: ink3.py. Comic words: bubble / sfx_word / tag from ink_stayup."""
import sys, subprocess, os
from ink3 import *
from ink_hide3 import present, frame_
from ink_stayup import bubble, sfx_word, tag
from ink_forgot import box, rect, ln, vgrad, word, bow, star5_
FPS = 30; T = 25.4; SLOWF = 1.3; N = int(T * SLOWF * FPS); SEAM = -80; TOP = -1820; X0, X1 = -820, 2440; SC = 1.25
DOOR = -470; TREE = 150; DX = 850; BOX = 990; ROLL0 = 740; TUBE = -300; WIN = (1230, -1130, 430, 640); CHAIR = 1760; FIRE = 2110
KX0, KX1, BAG0, BAG1 = 1400, 1140, 1290, 1062
FLICK, ROLLEND, TAPE0, TAPEFLY, RIP, SPIN0, SPIN1, FALL, LIE = 4.0, 5.3, 6.7, 8.0, 10.0, 11.0, 12.8, 13.0, 13.38
TOSS, MOMIN, SEE, BOWT = 15.55, 17.7, 19.75, 21.55
BUBBLES = [('DAD', -.3, 1.7, 'Wrapping is EASY.', 0), ('KID', 2.3, 3.6, 'Too short.', 0), ('DAD', 3.6, 4.6, 'Then MORE!', 1), ('KID', 5.85, 7.1, 'Too LONG.', 0),
           ('DAD', 8.3, 9.85, 'MMPH!!', 1), ('DAD', RIP, 11.0, 'OW!!', 1), ('DAD', 11.05, 12.5, 'MY way!', 1), ('DAD', 14.0, 15.45, '...help?', 0),
           ('KID', 16.15, 17.65, 'Done.', 0), ('DAD', 17.7, 19.2, '...HOW?!', 0), ('MOM', 19.9, 21.45, 'Ooh... for ME?', 0),
           ('KID', 22.15, 23.65, 'Can we RETURN him?', 0), ('MOM', 23.8, T, 'No receipt.', 0)]
SFXW = [(FLICK + .1, FLICK + 1.3, 'ZZZIP!', 'roll', -.1, 96), (TAPE0 + .25, TAPE0 + 1.3, 'SKRRRTCH!', 'DAD', .1, 84), (FALL + .35, FALL + 1.4, 'FWUMP!', 'fall', -.12, 110)]
TAGS = [(-.3, 2.3, 'DEC 23')]
SLOW = .5                                        # words pop in/out at half speed (Ashish 22 Dec)
BUBBLES2 = BUBBLES
def _syl(s): return max(1, sum(1 for w in s.replace('.', ' ').replace('?', ' ').replace('!', ' ').split() for _ in range(1 + (len(w) > 5))))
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

# ============================================================ props
def stars_on(c, x0, y0, w, h, k=46, s=1.0):
    """wrapping paper print: yellow stars + cream dots, clipped by the caller"""
    for j in range(int(h / k) + 2):
        for i in range(int(w / k) + 2):
            x = x0 + i * k + (j % 2) * k / 2; y = y0 + j * k
            if (i + j) % 2: star5_(c, x, y, 11 * s, 'yellow')
            else: ell(c, x, y, 4 * s, 4 * s); fill(c, 'paper', .9)
def cbox(c, x, y, a=0, s=1):
    """plain cardboard box, centre-bottom at x, y"""
    c.save(); c.translate(x, y); c.rotate(a); c.scale(s, s); cb = mix('orange', 'skin', .55)
    inked(c, [(-60, 0), (48, 0), (48, -96), (-60, -96)], cb, 7, hard=True); inked(c, [(48, 0), (66, -14), (66, -108), (48, -96)], mix(cb, 'brick', .35), 6, hard=True)
    inked(c, [(-60, -96), (-42, -110), (66, -110), (48, -96)], mix(cb, 'paper', .35), 6, hard=True); rect(c, -12, -110, 16, 110, mix(cb, 'brick', .2), .5); ln(c, [(-40, -40), (-20, -40)], 3, 'ink', .4); c.restore()
def sheet(c, x, y, k=1.0):
    """the too-short sheet draped on the box (k = how far it is on)"""
    c.save(); c.translate(x, y); P = [(-66, -92), (-44, -114), (70, -114), (54, -92), (54, -58 * k - 34), (-66, -50 * k - 40)]; inked(c, P, 'teal', 6, k=.25); c.save(); poly(c, P); c.clip(); stars_on(c, -80, -130, 160, 120, 34, .8); c.restore(); c.restore()
def crumple(c, x, y):
    c.save(); c.translate(x, y); P = [(-50, 0), (-58, -20), (-30, -34), (-8, -26), (18, -40), (44, -24), (52, 0)]; inked(c, P, 'teal', 5, k=.2); c.save(); smooth(c, P, k=.2); c.clip(); stars_on(c, -60, -44, 120, 50, 28, .7); c.restore(); ln(c, [(-30, -10), (-10, -24), (14, -12)], 3, 'ink', .4); c.restore()
def roll_end(c, x, y, r, ang, empty=False):
    """the roll seen from its end, turning"""
    ell(c, x, y, r + 4, r + 4); fill(c, 'ink'); ell(c, x, y, r, r); fill(c, mix('teal', 'ink', .15) if not empty else mix('orange', 'skin', .5))
    for k in range(3): a = ang + k * 2.1; ln(c, [(x + r * .3 * math.cos(a), y + r * .3 * math.sin(a)), (x + r * .85 * math.cos(a + .5), y + r * .85 * math.sin(a + .5))], 3, 'yellow', .8)
    ell(c, x, y, 10, 10); fill(c, 'ink'); ell(c, x, y, 7, 7); fill(c, mix('orange', 'skin', .5))
def tube_side(c, x, y, L, r, empty):
    """the roll lying on the floor, seen from the side (x = left end)"""
    inked(c, [(x, y - r), (x + L, y - r), (x + L, y + r), (x, y + r)], mix('orange', 'skin', .5) if empty else 'teal', 6, hard=True)
    if not empty: c.save(); c.rectangle(x, y - r, L, 2 * r); c.clip(); stars_on(c, x - 20, y - r - 20, L + 40, 2 * r + 40, 30, .7); c.restore()
def dispenser(c, x, y, a=0):
    c.save(); c.translate(x, y); c.rotate(a); inked(c, [(-34, 0), (34, 0), (30, -22), (-26, -30)], 'navy', 5, k=.3); ell(c, -2, -28, 18, 18); fill(c, 'ink'); ell(c, -2, -28, 14, 14); fill(c, (.95, .93, .82)); ell(c, -2, -28, 6, 6); fill(c, 'navy')
    poly(c, [(26, -24), (40, -26), (38, -18)]); fill(c, 'ink'); c.restore()
def tape_strip(c, a, b, w=16):
    c.new_path(); c.move_to(*a); c.line_to(*b); stroke(c, w + 5, 'ink', .55); c.new_path(); c.move_to(*a); c.line_to(*b); stroke(c, w, (.97, .95, .85), .9)
def bag(c, x, y, s=1, tissue=0):
    """gift bag, centre-bottom at x, y; tissue 0..1 pops the paper puff"""
    c.save(); c.translate(x, y); c.scale(s, s)
    for d in (-1, 1): c.new_path(); c.move_to(d * 34, -128); c.curve_to(d * 34, -178, d * 6, -178, d * 6, -128); stroke(c, 9); c.new_path(); c.move_to(d * 34, -128); c.curve_to(d * 34, -172, d * 8, -172, d * 8, -128); stroke(c, 4, 'yellow')
    if tissue > .02:
        k = tissue
        for j, (u, v, r_) in enumerate(((-30, -150, 26), (0, -170, 30), (28, -150, 24), (-12, -136, 22), (16, -138, 22))): ell(c, u * k, -128 + (v + 128) * k, r_ * k + 4, r_ * k + 4); fill(c, 'ink'); ell(c, u * k, -128 + (v + 128) * k, r_ * k, r_ * k); fill(c, ('paper', mix('paper', 'yellow', .3))[j % 2])
    inked(c, [(-58, 0), (58, 0), (52, -128), (-52, -128)], 'orange', 7, hard=True); c.save(); poly(c, [(-58, 0), (58, 0), (52, -128), (-52, -128)]); c.clip()
    for k in range(-4, 6): ln(c, [(-70 + 30 * k, 0), (-30 + 30 * k, -140)], 9, 'paper', .5)
    c.restore(); box(c, -30, -80, 60, 36, 'paper', 4); star5_(c, 0, -62, 12, 'brick'); c.restore()
def big_bow(c, x, y, a=0, s=1): c.save(); c.translate(x, y); c.rotate(a); bow(c, 0, 0, 2.1 * s, 'orange'); ln(c, [(-6, 10), (-26, 60)], 10); ln(c, [(-6, 10), (-26, 60)], 5, 'orange'); ln(c, [(6, 10), (28, 58)], 10); ln(c, [(6, 10), (28, 58)], 5, 'orange'); c.restore()

# ============================================================ the painted world (static)
def tree(c, x):
    for m in range(5):
        b = -40 - 190 * m; q = 360 - 62 * m; P = [(x - q, b), (x - q * .5, b - 70), (x, b - 330), (x + q * .5, b - 70), (x + q, b)]; inked(c, P, mix('teal', 'ink', .35 + .05 * m), 8, k=.3)
        for k in range(-3, 4): ln(c, [(x + k * q * .22, b - 8), (x + k * q * .16, b - 60)], 4, mix('teal', 'paper', .2), .5)
    for m in range(4):                                                         # garland swoops
        y0 = -150 - 190 * m; q = 300 - 62 * m; c.new_path(); c.move_to(x - q, y0); c.curve_to(x - q * .3, y0 + 70, x + q * .3, y0 - 10, x + q * .85, y0 - 90); stroke(c, 11); c.new_path(); c.move_to(x - q, y0); c.curve_to(x - q * .3, y0 + 70, x + q * .3, y0 - 10, x + q * .85, y0 - 90); stroke(c, 6, 'yellow')
    r = random.Random(5)
    for k in range(22):
        m = r.randrange(5); q = (360 - 62 * m) * r.uniform(-.75, .75); y = -60 - 190 * m - r.uniform(20, 150); ell(c, x + q * (1 - (abs(y) % 190) / 330), y, 15, 15); fill(c, 'ink'); ell(c, x + q * (1 - (abs(y) % 190) / 330), y, 11, 11); fill(c, ('orange', 'brick', 'paper', 'yellow')[k % 4])
    star5_(c, x, -1010, 66, 'ink'); star5_(c, x, -1010, 52, 'yellow')
    box(c, x - 26, -60, 52, 60, mix('brick', 'ink', .3), 6)
def couch_shadow(c, x0, x1, y): ell(c, (x0 + x1) / 2, y, (x1 - x0) / 2, 16); fill(c, 'ink', .14)
def paint_world():
    w, h = int((X1 - X0) * SC), int((620 - TOP + 60) * SC); s = cairo.ImageSurface(cairo.FORMAT_RGB24, w, h); c = cairo.Context(s); c.scale(SC, SC); c.translate(-X0, -(TOP - 60)); r = random.Random(7)
    # ---- warm cream wall with faint stripes, crown moulding, teal wainscot
    vgrad(c, X0, TOP - 60, X1 - X0, SEAM - TOP + 60, mix(mix('paper', 'yellow', .18), (1, 1, 1), .25), mix('paper', 'orange', .08))
    for x in range(X0, X1, 64): rect(c, x, TOP - 60, 22, SEAM - TOP + 60, mix('paper', 'orange', .3), .16)
    box(c, X0, -1520, X1 - X0, 34, 'paper', 6); ln(c, [(X0, -1480), (X1, -1480)], 5, 'ink', .5)
    rect(c, X0, -470, X1 - X0, 390, mix('teal', 'paper', .55)); [box(c, x, -430, 230, 300, mix('teal', 'paper', .62), 4) for x in range(X0 + 30, X1, 270)]
    ln(c, [(X0, -470), (X1, -470)], 12); ln(c, [(X0, -474), (X1, -474)], 6, 'paper')
    # ---- the hall door (left): arch, dim teal hall, coat hook with a scarf
    a0, a1 = DOOR - 150, DOOR + 150; c.new_path(); c.move_to(a0, SEAM); c.line_to(a0, -820); c.arc(DOOR, -820, 150, math.pi, 2 * math.pi); c.line_to(a1, SEAM); c.close_path(); fill(c, mix('teal', 'paper', .35))
    rect(c, a0, -470, 300, 390, mix('teal', 'paper', .2)); ln(c, [(DOOR + 70, -700), (DOOR + 70, -680)], 6); inked(c, [(DOOR + 60, -690), (DOOR + 86, -690), (DOOR + 96, -520), (DOOR + 70, -500), (DOOR + 52, -520)], 'brick', 5, k=.3)
    c.new_path(); c.move_to(a0, SEAM); c.line_to(a0, -820); c.arc(DOOR, -820, 150, math.pi, 2 * math.pi); c.line_to(a1, SEAM); stroke(c, 30); c.new_path(); c.move_to(a0, SEAM); c.line_to(a0, -820); c.arc(DOOR, -820, 150, math.pi, 2 * math.pi); c.line_to(a1, SEAM); stroke(c, 18, 'paper')
    # ---- framed pictures + a wreath between the door and the tree, more pictures right of the tree
    c.save(); c.translate(-140, -1020); ell(c, 0, 0, 86, 86); stroke(c, 34, 'ink'); ell(c, 0, 0, 86, 86); stroke(c, 24, mix('teal', 'ink', .2)); [(ell(c, 86 * math.cos(q), 86 * math.sin(q), 9, 9), fill(c, 'brick')) for q in np.linspace(0, 6.28, 11)[:-1]]; bow(c, 0, 82, 1.2, 'brick'); c.restore()
    frame_(c, 560, -1000, 170, 210, 0); frame_(c, 790, -930, 140, 140, 2); frame_(c, 1010, -1040, 120, 160, 1)
    # ---- shelf with candles above the kid's spot
    # ---- the window: snowy daytime outside
    x, y, ww, wh = WIN; box(c, x - 34, y - 34, ww + 68, wh + 68, 'paper', 8)
    vgrad(c, x, y, ww, wh, mix(mix('teal', 'paper', .45), (1, 1, 1), .2), mix('paper', (1, 1, 1), .35))
    c.save(); c.rectangle(x, y, ww, wh); c.clip()
    for k, hx_ in enumerate(range(x - 40, x + ww + 60, 150)): hh = 160 + 50 * (k % 3); box(c, hx_, y + wh - hh - 80, 120, hh + 100, mix(('brick', 'teal', 'navy')[k % 3], 'paper', .35), 5); poly(c, [(hx_ - 14, y + wh - hh - 80), (hx_ + 60, y + wh - hh - 150), (hx_ + 134, y + wh - hh - 80)]); fill(c, (.97, .98, 1)); rect(c, hx_ + 40, y + wh - hh - 20, 34, 40, 'yellow', .7)
    for k, px in enumerate((x + 60, x + 330)): q = 130 + 30 * k; [(poly(c, [(px - q * (.4 - .1 * m), y + wh - 40 - q * .5 * m), (px, y + wh - 40 - q * (.5 * m + .8)), (px + q * (.4 - .1 * m), y + wh - 40 - q * .5 * m)]), fill(c, mix('teal', 'ink', .3))) for m in range(3)]
    smooth(c, [(x - 20, y + wh + 10), (x - 20, y + wh - 60), (x + ww * .4, y + wh - 90), (x + ww + 20, y + wh - 50), (x + ww + 20, y + wh + 10)], k=.5); fill(c, (.97, .98, 1))
    c.restore(); ln(c, [(x + ww / 2, y), (x + ww / 2, y + wh)], 14); ln(c, [(x + ww / 2, y), (x + ww / 2, y + wh)], 8, 'paper'); ln(c, [(x, y + wh * .45), (x + ww, y + wh * .45)], 14); ln(c, [(x, y + wh * .45), (x + ww, y + wh * .45)], 8, 'paper')
    box(c, x - 50, y + wh + 30, ww + 100, 30, 'paper', 7); box(c, x + 40, y + wh - 30, 36, 60, 'brick', 5); ell(c, x + 58, y + wh - 46, 8, 14); fill(c, 'yellow'); box(c, x + ww - 90, y + wh - 10, 70, 40, 'teal', 5)
    # ---- armchair (cat sleeps on it, live) + side table + floor lamp
    a = CHAIR; inked(c, [(a - 170, 0), (a - 180, -300), (a - 150, -520), (a + 150, -520), (a + 180, -300), (a + 170, 0)], mix('brick', 'orange', .15), 8, k=.3)
    inked(c, [(a - 230, -10), (a - 240, -330), (a - 160, -350), (a - 150, -10)], mix('brick', 'ink', .15), 7, k=.3); inked(c, [(a + 230, -10), (a + 240, -330), (a + 160, -350), (a + 150, -10)], mix('brick', 'ink', .15), 7, k=.3)
    inked(c, [(a - 160, -250), (a + 160, -250), (a + 160, -190), (a - 160, -190)], mix('brick', 'orange', .3), 6, k=.2); [ln(c, [(a + d, 0), (a + d, 18)], 10) for d in (-200, 200)]
    c.save(); c.translate(a + 40, -420); c.rotate(.1); box(c, -70, -50, 140, 100, 'yellow', 6); [(ell(c, -40 + 40 * k, 0, 9, 9), fill(c, 'orange')) for k in range(3)]; c.restore()
    # ---- fireplace with stockings (fire is live)
    f = FIRE; box(c, f - 220, -700, 440, 620, mix('brick', 'orange', .1), 8)
    for j, y_ in enumerate(range(-660, -100, 50)): [ln(c, [(x_ + 40 * (j % 2), y_), (x_ + 40 * (j % 2), y_ + 50)], 3, 'ink', .35) for x_ in range(f - 220, f + 220, 80)]; ln(c, [(f - 220, y_), (f + 220, y_)], 3, 'ink', .35)
    c.new_path(); c.move_to(f - 120, SEAM); c.line_to(f - 120, -340); c.curve_to(f - 120, -430, f + 120, -430, f + 120, -340); c.line_to(f + 120, SEAM); c.close_path(); fill(c, mix('ink', 'brick', .3), keep=True); stroke(c, 9)
    box(c, f - 270, -740, 540, 46, 'paper', 8); box(c, f - 150, -110, 300, 30, mix('ink', 'navy', .3), 5)
    for k, (sx, cl) in enumerate(((f - 160, 'orange'), (f, 'teal'), (f + 160, 'yellow'))): inked(c, [(sx - 30, -700), (sx + 30, -700), (sx + 30, -600), (sx + 56, -570), (sx + 46, -536), (sx - 10, -550), (sx - 30, -590)], cl, 6, k=.3); box(c, sx - 36, -712, 72, 30, 'paper', 5)
    for k, x_ in enumerate((f - 190, f + 190)): box(c, x_ - 22, -830, 44, 90, ('yellow', 'paper')[k], 5); ell(c, x_, -846, 8, 14); fill(c, 'orange')
    frame_(c, f, -1020, 200, 160, 2)
    x_ = 2370; ln(c, [(x_, 0), (x_, -900)], 16); ln(c, [(x_, 0), (x_, -900)], 7, 'navy'); inked(c, [(x_ - 90, -880), (x_ + 90, -880), (x_ + 60, -1010), (x_ - 60, -1010)], mix('yellow', 'paper', .4), 7, hard=True); box(c, x_ - 60, -14, 120, 20, 'navy', 5)
    # ---- the tree and the neat presents Mom already wrapped
    tree(c, TREE)
    for k, (u, s_) in enumerate(((-210, .62), (-90, .8), (210, .7), (120, .5))): present(c, TREE + u, -60 + 52 * s_ - 6, 0, s_)
    # ---- floor: light wooden planks + the round rug
    vgrad(c, X0, SEAM, X1 - X0, 700, mix('orange', 'paper', .55), mix('orange', 'paper', .42)); ys = [SEAM + 700 * (k / 10) ** 1.5 for k in range(11)]
    for j in range(10):
        ln(c, [(X0, ys[j]), (X1, ys[j])], 3, 'ink', .3)
        for i in range(-2, 20): x_ = X0 + 260 * i + (j % 3) * 90 - 30 * j; ln(c, [(x_, ys[j]), (x_ - 8, ys[j + 1])], 3, 'ink', .25)
    ln(c, [(X0, SEAM), (X1, SEAM)], 8)
    ell(c, 900, 40, 620, 78); fill(c, 'ink'); ell(c, 900, 40, 610, 70); fill(c, mix('teal', 'paper', .3)); ell(c, 900, 40, 560, 58); stroke(c, 8, 'yellow'); ell(c, 900, 40, 500, 48); stroke(c, 4, 'paper', .7)
    couch_shadow(c, CHAIR - 240, CHAIR + 240, 6); couch_shadow(c, TREE - 280, TREE + 280, 4)
    s.flush(); A = np.ndarray((h, s.get_stride() // 4, 4), np.uint8, s.get_data())[:, :w, :3].astype(np.float32)
    # ---- light: bright daylight room, cool window, warm tree + fire
    k = 8; gx, gy = np.meshgrid(np.arange(0, w, k) / SC + X0, np.arange(0, h, k) / SC + TOP - 60); L = np.zeros(gx.shape + (3,), np.float32); L[:] = (1.0, .98, .96)
    def pool(x, y, rx, ry, a, cl): d = np.hypot((gx - x) / rx, (gy - y) / ry); L[:] = L + (np.exp(-d * d * 1.6) * a)[..., None] * np.array(cl[::-1], np.float32)
    pool(WIN[0] + WIN[2] / 2, -800, 520, 700, .22, (.8, .95, 1)); pool(WIN[0] + 200, 60, 520, 160, .18, (.85, .95, 1)); pool(TREE, -500, 380, 520, .18, (1, .85, .5)); pool(FIRE, -250, 360, 300, .25, (1, .7, .4)); pool(2370, -900, 260, 260, .2, (1, .9, .6))
    L *= (1 - .12 * np.clip((-1300 - gy) / 500, 0, 1))[..., None]; L *= (1 - .18 * np.exp(-((gy - SEAM) / 30) ** 2))[..., None]
    n = np.random.default_rng(3).normal(0, 1, (h // 3 + 2, w // 3 + 2)).astype(np.float32); n = cv2.resize(cv2.GaussianBlur(n, (0, 0), 1.2), (w, h)) * 6
    A = A * cv2.resize(cv2.GaussianBlur(L, (0, 0), 3), (w, h), interpolation=cv2.INTER_CUBIC) + n[..., None]
    return np.clip(A, 0, 255).astype(np.uint8)
def world():
    f = 'out/world_wrap.npy'
    if not os.path.exists(f) or os.path.getmtime(f) < os.path.getmtime(__file__) and not os.environ.get('CHUNK'): np.save(f, paint_world())
    return np.load(f, mmap_mode='r')

# ============================================================ where everybody is
dad_x = lambda t: DX
mom_x = lambda t: glide(t, [(0, -760), (MOMIN, -760), (19.6, 120), (20.55, 120), (21.2, 440), (T, 440)])
kid_x = lambda t: glide(t, [(0, KX0), (14.15, KX0), (15.1, KX1), (21.7, KX1), (22.3, 960), (T, 960)])
def dad_y(t): return 0
def mom_y(t): return 0
def kid_y(t): return -26 * math.sin(math.pi * seg(t, 17.65, 17.95)) if 17.65 < t < 17.95 else 0
WD, WM, WK = Walker(lambda t: DX + (14 * math.sin(t * 3) if 10.6 < t < SPIN0 else 0), T, DAD['cyc']), Walker(mom_x, T, MOM['cyc']), Walker(kid_x, T, 118)
KNEEL = dict(crouch=.46, fw=56)
DK = Track({**BASE, **KNEEL, 'yaw': .85, 'lean': .32, 'open': 1.05, 'px': .8, 'py': .3, 'brow': .45, 'bh': .4, 'ms': .7, 'mw': .34, 'lx': 60, 'ly': 70, 'rx': 150, 'ry': 70, 'lg': .8, 'rg': .8}, [
    (1.4, dict(yaw=.55, px=1, py=-.2, ms=.8, brow=.6), .3), (2.35, dict(yaw=.75, px=1, py=-.1, ms=.1, brow=-.2, bh=.1, open=.95), .3), (3.1, dict(ms=-.25, brow=-.5), .25),
    (3.3, dict(rx=-40, ry=-160, rg=.2), .2), (3.55, dict(yaw=-.5, px=-.9, py=.3, lean=.18, ms=.6, brow=.5, bh=.5, open=1.15, lx=-110, ly=90, rx=-30, ry=40, lg=.9, rg=.5), .25),
    (FLICK - .2, dict(lx=-40, ly=-20, lean=.05), .15), (FLICK, dict(lx=-190, ly=100, lean=.3, lg=.3), .12, .5), (FLICK + .3, dict(px=-1, py=0, yaw=-.7, open=1.2), .3),
    (5.3, dict(open=1.35, brow=-.5, bh=1, ms=-.2, mo=.25), .2), (5.9, dict(yaw=.6, px=1, py=0, mo=0, ms=-.4, brow=-.6, bh=.2, open=.9, lx=60, ly=70, lean=.32), .35),
    (6.5, dict(yaw=.85, px=.6, py=.6, ms=.4, brow=.2, open=1, rx=120, ry=60, rg=.9), .3), (TAPE0 + .3, dict(rx=90, ry=-170, rg=.95, py=-.4, ms=.6), .25),
    (7.05, dict(open=1.25, ms=-.3, brow=-.5, bh=.6), .2), (TAPEFLY + .1, dict(open=1.5, brow=-.7, bh=1, ms=-.5, px=-.2, py=-.6, rx=60, ry=40, rg=.6), .15, .45),
    (8.6, dict(open=.9, brow=-.85, bh=0, py=.4, px=.5), .3), (9.4, dict(yaw=.55, px=1, py=0, brow=-.6), .3),
    (RIP - .25, dict(rx=40, ry=-210, rg=.95), .18), (RIP, dict(rx=190, ry=-120, rg=.3, open=.2, ms=-.6, brow=-.9, sq=.05), .1, .45), (RIP + .45, dict(open=1.1, sq=0, brow=-.95, ms=-.5, rx=150, ry=60), .3),
    (10.55, dict(crouch=0, fw=0, lean=-.05, yaw=.3), .35), (10.85, dict(lean=.35, crouch=.15, lx=-120, ly=120, lg=.9, yaw=-.6, px=-1, py=.6), .2), (SPIN0, dict(lean=0, crouch=0, ms=.5, brow=-.8, bh=.2, open=1.2, lx=-30, ly=110, rx=30, ry=110, lg=.7, rg=.7), .2),
    (SPIN1, dict(open=.5, ms=-.1, brow=.3, bh=.6, tilt=.18), .3)])
MK = Track({**BASE, 'yaw': .85, 'px': .9, 'py': 0, 'open': 1, 'ms': .5, 'brow': .1, 'lx': 40, 'ly': 70, 'rx': 120, 'ry': -40, 'rg': .9}, [
    (19.5, dict(yaw=.75, px=1, py=.5, open=1.3, brow=.6, bh=.8, ms=.2, mo=.2), .25), (19.95, dict(mo=0, ms=.95, mw=.38, blush=.7, open=1.05, tilt=.1), .3),
    (20.9, dict(tilt=0, rx=150, ry=-20), .3), (21.2, dict(yaw=.5, px=.2, py=1, lean=.42, crouch=.12, rx=60, ry=130, rg=.9), .35), (BOWT + .05, dict(rx=40, ry=120, rg=.3), .2),
    (22.0, dict(lean=.05, crouch=0, yaw=.3, px=1, py=.3, rx=70, ry=80, rg=.55, lx=-40, ly=-60), .35), (22.4, dict(lx=-50, ly=40, ms=.6), .3),
    (23.7, dict(yaw=.5, px=1, py=0, ms=.1, mw=.26, open=.7, brow=-.2, bh=-.1, blush=.2, tilt=0), .3)])
KK = Track({**BASE, 'crouch': .82, 'fw': 34, 'yaw': -.8, 'px': -.9, 'py': .3, 'open': 1, 'ms': .4, 'lx': -40, 'ly': 70, 'rx': 50, 'ry': 70, 'lg': .6, 'rg': .6}, [
    (2.2, dict(ms=-.2, brow=-.3, open=.85, px=-1, py=.2), .3), (3.7, dict(ms=.3, brow=0, open=1), .3), (FLICK + .2, dict(yaw=-.9, px=-1, py=0, open=1.3, brow=.4, bh=.6), .3),
    (5.8, dict(ms=-.35, brow=-.4, bh=0, open=.75, tilt=-.1), .3), (7.3, dict(tilt=0, ms=.4, open=1), .3), (8.3, dict(ms=.95, mw=.38, open=.25, tilt=-.15, lx=-10, ly=-30, lg=.9), .25),
    (9.9, dict(ms=.4, open=1, tilt=0, lx=-40, ly=70), .3), (RIP, dict(open=1.3, brow=.6, bh=.6, mo=.2), .2), (SPIN0 + .3, dict(mo=0, py=-.3, open=1.25), .3), (FALL + .3, dict(open=1.4, mo=.3, py=.4), .2),
    (14.0, dict(crouch=0, fw=0, mo=0, ms=.5, open=1, brow=.2, bh=.2, py=.2, yaw=-.85), .35), (14.5, dict(rx=40, ry=50, rg=.9), .25),
    (15.05, dict(rx=-60, ry=60, rg=.9, lean=-.1), .25), (15.25, dict(rx=-90, ry=110, lean=-.3, crouch=.15, rg=.3), .2), (TOSS - .15, dict(lx=-130, ly=110, rx=-110, ry=110, lg=.9, rg=.9, lean=-.38), .15),
    (TOSS, dict(lx=-40, ly=-140, rx=-20, ry=-140, lean=.05, crouch=0, lg=.2, rg=.2), .14, .5), (16.0, dict(lx=-40, ly=70, rx=50, ry=70, lg=.6, rg=.6, ms=.85, mw=.36, open=.55, brow=.3, bh=.3), .3),
    (16.6, dict(lx=-20, ly=40, rx=30, ry=40), .2), (16.8, dict(lx=-40, ly=70, rx=50, ry=70), .2), (17.75, dict(open=1, ms=.5, py=.4), .3),
    (19.8, dict(yaw=-.7, px=-1, py=0, open=1.2, brow=.4, bh=.5), .3), (21.6, dict(ms=.2), .3), (22.35, dict(yaw=-.4, px=-1, py=.2, ms=.6, mw=.34, brow=.5, bh=.5, open=1.05, rx=60, ry=-20, rg=.2), .3),
    (23.7, dict(yaw=-.6, px=-1, py=-.2, ms=.3, rx=50, ry=70, rg=.6), .3)])
def fin(P, who, t, W_, sw=1.0):
    ft, w, bob, sg, v = W_(t); p = dict(P); p['mo'] = max(p['mo'], talk(who, t) * .62); p['dy'] += (6 * bob - 3 * w) * (1 if who != 'KID' else .8); p['lean'] += .00012 * v * (1 - .3 * w); p['crouch'] += .035 * w; p['sq'] += .007 * math.sin(t * 2.3 + ord(who[0])) * (1 - w)
    if sw and p['ly'] > 45: p['lx'] += 46 * sg * sw; p['ly'] -= 10 * abs(sg) * sw
    if sw and p['ry'] > 45: p['rx'] -= 46 * sg * sw; p['ry'] -= 10 * abs(sg) * sw
    o = {'MOM': 0, 'KID': 1.3, 'DAD': 2.2}[who]; b = (t + o) % 2.9
    if b < .13 and .5 < p['open'] < 1.3: p['open'] *= abs(b / .065 - 1)
    return p, ft
TAPED = lambda t: TAPEFLY + .18 < t < RIP
def spin_th(t): return 6 * math.pi * ease(clamp((t - SPIN0) / (SPIN1 - SPIN0))) ** 1.1
def dad_p(t):
    p, ft = fin(DK(t), 'DAD', t, WD)
    if t < 10.5: ft = [(0, 0), (0, 0)]
    if TAPED(t): p['mo'] = 0; p['ms'] = -.3; p['sq'] += .02 * math.sin(t * 13) * (8.3 < t < 9.8)
    if 7.2 < t < TAPEFLY: k = math.sin((t - 7.2) * 22); p['rx'] += 60 * k; p['ry'] += 40 * math.cos((t - 7.2) * 22); p['lean'] += .03 * k
    if SPIN0 < t < SPIN1 + .2:
        th = spin_th(t); p['yaw'] = .95 * math.cos(th); p['px'] = clamp(math.cos(th) * 2, -1, 1); p['lean'] += .04 * math.sin(th * 2)
    return p, ft
def mom_p(t): return fin(MK(t), 'MOM', t, WM)
def kid_p(t):
    p, ft = fin(KK(t), 'KID', t, WK, .7)
    if t < 14.0: ft = [(0, 0), (0, 0)]
    if 8.3 < t < 9.9: p['dy'] -= 3 * abs(math.sin((t - 8.3) * 14)); p['tilt'] += .04 * math.sin((t - 8.3) * 14)     # giggles
    return p, ft
def lag(ch, pf, xf, yf, t):
    a = geom(ch, pf(t)[0], xf(t), yf(t))['head']; b = geom(ch, pf(t - .07)[0], xf(t - .07), yf(t - .07))['head']; return (b[0] - a[0]) / 110, (b[1] - a[1]) / 110
def head_of(ch, pf, xf, yf, t): return geom(ch, pf(t)[0], xf(t), yf(t))['head']
# ---- the wrapped Dad: a paper cylinder with his head on top, shoes below; it wobbles, then topples to the left
CYW, CYT = 118, -400
def rot_of(t):
    if t < SPIN1: return 0
    if t < FALL: return .1 * math.sin((t - SPIN1) * 30) * (t - SPIN1) / .2
    if t < LIE: u = (t - FALL) / (LIE - FALL); return -math.pi / 2 * u ** 2
    return -math.pi / 2 + .06 * math.exp(-(t - LIE) * 7) * math.sin((t - LIE) * 30)
def cyl_xy(t, lx, ly):
    """local point of the wrapped Dad (feet centre = 0,0) -> world"""
    a = rot_of(t); px = DX - CYW if a < 0 else DX + CYW; u, v = lx - (px - DX), ly; return px + u * math.cos(a) - v * math.sin(a), u * math.sin(a) + v * math.cos(a)
def dhead(t):
    if t < SPIN1: return head_of(DAD, dad_p, dad_x, dad_y, t)
    return cyl_xy(t, 0, -470)
def mhead(t): return head_of(MOM, mom_p, mom_x, mom_y, t)
def khead(t): return head_of(KID, kid_p, kid_x, kid_y, t)
def dhands(t): return hands_world(DAD, dad_p(t)[0], dad_x(t), dad_y(t))
def mhands(t): return hands_world(MOM, mom_p(t)[0], mom_x(t), mom_y(t))
def khands(t): return hands_world(KID, kid_p(t)[0], kid_x(t), kid_y(t))
def wrap_amt(t): return seg(t, SPIN0 + .1, SPIN1)
def wrapped(c, t, p):
    """the finished Dad-present (drawn from SPIN1 on)"""
    a = rot_of(t); px = DX - CYW if a < 0 else DX + CYW; c.save(); c.translate(px, 0); c.rotate(a); c.translate(DX - px, 0)
    for e in (-1, 1): c.save(); c.translate(e * 40, 0); inked(c, [(-28, 0), (-30, -24), (30, -26), (44, -8), (40, 0)], DAD['shoe'], 5, k=.3); c.restore()
    P = [(-CYW, -28), (CYW, -28), (CYW + 6, CYT), (-CYW - 6, CYT)]; inked(c, P, 'teal', 8, k=.15)
    c.save(); poly(c, P); c.clip(); stars_on(c, -CYW - 40, CYT - 40, 2 * CYW + 80, 460, 40)
    for k in range(7): ln(c, [(-CYW - 10, -40 - 60 * k), (CYW + 10, -70 - 60 * k)], 4, 'ink', .35)
    rect(c, -CYW - 10, -40, 2 * CYW + 20, 12, 'ink', .2); c.restore()
    ln(c, [(-CYW - 4, CYT + 6), (-CYW + 30, CYT - 30), (-CYW + 60, CYT + 4)], 6); ln(c, [(CYW + 4, CYT + 6), (CYW - 26, CYT - 26), (CYW - 50, CYT + 2)], 6)
    c.save(); c.translate(0, -470); c.rotate(-a * .55 + p['tilt']); head(c, DAD, p, (0, 0)); c.restore()
    if t > BOWT: c.save(); c.translate(-10, -200); c.rotate(-a); big_bow(c, 0, -112 - 40 * (1 - spring(t - BOWT, .22, .45)), .1, .9 + .1 * spring(t - BOWT, .2, .4)); c.restore()
    c.restore()
def wrap_over(c, t, p):
    """while he spins: the band of paper climbs up his body"""
    k = wrap_amt(t)
    if k <= 0: return
    top = lerp(-30, CYT, k); th = spin_th(t); P = [(DX - CYW, -28), (DX + CYW, -28), (DX + CYW + 6, top), (DX - CYW - 6, top)]; inked(c, P, 'teal', 8, k=.15)
    c.save(); poly(c, P); c.clip(); off = (th * 40) % 80; stars_on(c, DX - CYW - 80 + off, top - 40, 2 * CYW + 160, -top + 40, 40)
    for j in range(8): y = -40 - 60 * j
    for j in range(8):
        y = -40 - 60 * j
        if y > top: ln(c, [(DX - CYW - 10, y), (DX + CYW + 10, y - 30)], 4, 'ink', .35)
    c.restore()

# ------------------------------------------------------------ props in motion
def arc(t, t0, t1, a, b, hgt):
    u = clamp((t - t0) / (t1 - t0)); return lerp(a[0], b[0], u), lerp(a[1], b[1], u) - hgt * math.sin(math.pi * u), u
def roll_x(t):
    """the roll: lies by Dad's knee, flicked at FLICK, rolls left (slowing) to the door frame, bumps, stops"""
    if t < FLICK: return ROLL0
    u = clamp((t - FLICK) / (ROLLEND - FLICK)); x = lerp(ROLL0, TUBE, 1 - (1 - u) ** 2)
    return x + (18 * math.sin((t - ROLLEND) * 16) * math.exp(-(t - ROLLEND) * 6) if t > ROLLEND else 0)
def roll_r(t): return lerp(36, 15, clamp((ROLL0 - roll_x(t)) / (ROLL0 - TUBE)))
def strip_left(t):
    if t < FLICK: return None
    if t < SPIN0 + .1: return roll_x(t) + 10
    return lerp(TUBE + 10, DX - 40, wrap_amt(t)) if t < SPIN1 else None
def sheet_state(t):
    """(x, y, angle, mode) of the too-short sheet: on the box, then tossed to the floor"""
    if t < 1.3: h = dhands(t); return (h[0][0] + h[1][0]) / 2 + 20, h[0][1] + 30, 0, 'hand'
    if t < 3.3: return BOX, 0, 0, 'box'
    x, y, u = arc(t, 3.3, 3.75, (BOX - 20, -110), (640, 10), 180); return x, y, -2 * u, ('air' if u < 1 else 'floor')
def tape_state(t):
    """the strip of tape"""
    if t < TAPE0: return None
    h = dhands(t)[1]; d = (BOX - 20, -122)
    if t < 7.05: return 'pull', d, (h[0], h[1] - 10)
    if t < TAPEFLY: return 'hand', (h[0] - 10, h[1] - 18), (h[0] + 40 + 20 * math.sin(t * 20), h[1] - 60)
    hd = dhead(t)
    if t < TAPEFLY + .18: u = seg(t, TAPEFLY, TAPEFLY + .18); a = (lerp(h[0], hd[0] - 34, u), lerp(h[1] - 18, hd[1] + 48, u)); return 'fly', a, (a[0] + 80, a[1] - 14)
    if t < RIP: return 'face', (hd[0] - 30, hd[1] + 52), (hd[0] + 92, hd[1] + 40)
    if t < RIP + .5: return 'hand', (h[0] - 30, h[1] - 10), (h[0] + 40, h[1] - 30)
    x, y, u = arc(t, RIP + .5, RIP + 1.0, (h[0], h[1]), (1110, 14), 140); return 'floor', (x - 40, y), (x + 40, y - 6 + 6 * u)
def box_state(t):
    if t < TOSS - .2: return BOX, 0, 0, True
    h = khands(TOSS - .2); g = ((h[0][0] + h[1][0]) / 2, (h[0][1] + h[1][1]) / 2 + 50)
    if t < TOSS: u = seg(t, TOSS - .2, TOSS); return lerp(BOX, g[0], u), lerp(0, g[1], u), .1 * u, True
    x, y, u = arc(t, TOSS, TOSS + .4, g, (BAG1, -36), 200); return x, y, .1 + 6.28 * u, u < .98
def bag_state(t):
    if t < 14.5: return BAG0, 0, 'floor'
    if t < 15.25: h = khands(t)[1]; return h[0] + 4, h[1] + 150, 'hand'
    if t < 15.4: h = khands(15.25)[1]; u = seg(t, 15.25, 15.4); return lerp(h[0] + 4, BAG1, u), lerp(h[1] + 150, 0, u), 'hand'
    return BAG1, 0, 'floor'
def bow_state(t):
    if t < BOWT: h = mhands(t)[1]; return h[0], h[1] - 30
    return None

# ============================================================ camera
CAMX = [(0, 1060), (2.6, 1050), (3.6, 900), (FLICK + .2, 700), (4.8, 300), (ROLLEND, 60), (5.85, 70), (6.55, 930), (8.0, 950), (10.2, 950), (11.0, 880), (12.9, 840), (13.45, 720), (14.2, 720), (17.6, 720), (18.6, 520), (19.7, 380), (20.6, 420), (21.6, 600), (T, 640)]
CAMZ = [(0, 1.18), (2.6, 1.2), (3.6, 1.12), (ROLLEND, 1.06), (5.85, 1.08), (6.55, 1.22), (8.0, 1.3), (10.2, 1.3), (11.0, 1.16), (13.0, 1.1), (14.2, 1.06), (17.6, 1.08), (19.7, 1.1), (21.6, 1.12), (T, 1.18)]
HITS = ((LIE, .55), (ROLLEND, .15), (RIP, .18), (TOSS + .4, .08))
ZOOM = .84
def camera(t):
    z = spline(t, CAMZ) * ZOOM; q = sum(a * math.exp(-(t - t0) * 7) for t0, a in HITS if t >= t0); z *= 1 + .014 * q; y = -560 / z
    cx = clamp(spline(t, CAMX) + 5 * math.sin(t * .7), X0 + 545 / z, X1 - 545 / z)
    return Cam(cx, y, z, 3 * q * math.sin(t * 53), 3 * q * math.sin(t * 44 + 1))
FLAKES = [(random.Random(k).uniform(0, 1), random.Random(k + 99).uniform(0, 1), random.Random(k + 7).uniform(.5, 1.2)) for k in range(46)]
def snow(c, t):
    x, y, ww, wh = WIN; c.save(); c.rectangle(x, y, ww, wh); c.clip()
    for u, v, z in FLAKES: yy = y + ((v * wh + t * 60 * z) % wh); xx = x + u * ww + 16 * math.sin(t * .8 + v * 20); ell(c, xx, yy, 4 * z, 4 * z); fill(c, (1, 1, 1), .85)
    c.restore(); ln(c, [(x + ww / 2, y), (x + ww / 2, y + wh)], 8, 'paper'); ln(c, [(x, y + wh * .45), (x + ww, y + wh * .45)], 8, 'paper')
def fire(c, t):
    f = FIRE
    for k in range(5):
        x = f - 80 + 40 * k; hgt = 90 + 40 * math.sin(t * 7 + k * 1.7) + 20 * math.sin(t * 13 + k); w = 34
        inked(c, [(x - w, -110), (x - w * .6, -110 - hgt * .5), (x + 4 * math.sin(t * 9 + k), -110 - hgt), (x + w * .6, -110 - hgt * .5), (x + w, -110)], ('orange', 'yellow')[k % 2], 5, k=.5)
    box(c, f - 110, -126, 220, 26, mix('brick', 'ink', .4), 5)
def cat(c, t):
    x, y = CHAIR + 10, -262; b = .5 + .5 * math.sin(t * 2.1); wake = FALL + .3 < t < FALL + 1.8 or SEE - .1 < t < SEE + 1.2
    inked(c, [(x - 70, y + 4), (x - 66, y - 34 - 3 * b), (x - 20, y - 50 - 3 * b), (x + 40, y - 44 - 2 * b), (x + 66, y - 20), (x + 66, y + 4)], mix('orange', 'brick', .2), 6, k=.5)
    ell(c, x + 50, y - 40, 34, 28); fill(c, 'ink'); ell(c, x + 50, y - 40, 29, 23); fill(c, mix('orange', 'brick', .2)); [inked(c, [(x + 50 + e * 26, y - 54), (x + 50 + e * 22, y - 82), (x + 50 + e * 6, y - 62)], mix('orange', 'brick', .2), 4, hard=True) for e in (-1, 1)]
    if wake: [(ell(c, x + 50 + e, y - 42, 6, 7), fill(c, (1, 1, .9)), ell(c, x + 50 + e - 2, y - 42, 3, 5), fill(c, 'ink')) for e in (-12, 12)]
    else: [ln(c, [(x + 50 + e - 7, y - 42), (x + 50 + e + 7, y - 40)], 3) for e in (-12, 12)]
    sw = .3 * math.sin(t * 1.3); ln(c, [(x - 66, y - 4), (x - 100, y + 10), (x - 110 - 20 * sw, y + 50), (x - 96 - 30 * sw, y + 80)], 12); ln(c, [(x - 66, y - 4), (x - 100, y + 10), (x - 110 - 20 * sw, y + 50), (x - 96 - 30 * sw, y + 80)], 6, mix('orange', 'brick', .2))
def fx(c, t):
    def rays(t0, x, y, r0, r1, n=9, cl='yellow', d=.32, a0=-2.9, a1=-.24):
        u = (t - t0) / d
        if 0 < u < 1:
            for k in range(n): a = lerp(a0, a1, k / (n - 1)); p0 = lerp(r0, r1, ease(u)); p1 = lerp(r0, r1, ease(min(1, u * 1.7))) + 10; [ln(c, [(x + p0 * math.cos(a), y + p0 * math.sin(a)), (x + p1 * math.cos(a), y + p1 * math.sin(a))], w * (1 - u * .6), q) for w, q in ((15, 'ink'), (8, cl))]
    def dust(t0, x, y, n=8, s=1, d=.55):
        u = (t - t0) / d
        if 0 < u < 1:
            for k in range(n): r = random.Random(k + int(t0 * 10)); a = -math.pi * r.random(); q = 110 * s * (1 - (1 - u) ** 2) * r.uniform(.5, 1.2); R = 26 * s * r.uniform(.5, 1) * (1 - u); ell(c, x + q * 1.6 * math.cos(a), y + q * .5 * math.sin(a), R + 3, R + 3); fill(c, 'ink', .6 * (1 - u)); ell(c, x + q * 1.6 * math.cos(a), y + q * .5 * math.sin(a), R, R); fill(c, 'paper', .9)
    d = dhead(t); k = khead(t); m = mhead(t)
    rays(RIP, d[0], d[1] - 30, 110, 180, 9); rays(SEE, m[0], m[1] - 30, 100, 170, 9, 'paper'); rays(16.1, k[0], k[1] - 20, 90, 150, 7)
    dust(LIE, 520, 10, 10, 1.1); dust(ROLLEND, TUBE, 14, 4, .4); dust(TOSS + .4, BAG1, 0, 4, .35)
    if SPIN0 + .2 < t < SPIN1:                                                 # whirl lines
        for j in range(3): a = t * 14 + j * 2.1; ln(c, [(DX + 170 * math.cos(a), -250 + 40 * math.sin(a)), (DX + 170 * math.cos(a + .7), -250 + 40 * math.sin(a + .7))], 7, 'ink', .5)
    if LIE + .3 < t < 15.6:                                                    # dizzy stars over the wrapped head
        for j in range(3): a = t * 4 + j * 2.1; star5_(c, d[0] + 70 * math.cos(a), d[1] - 110 + 18 * math.sin(a), 14, 'ink'); star5_(c, d[0] + 70 * math.cos(a), d[1] - 110 + 18 * math.sin(a), 10, 'yellow')
    if SEE + .4 < t < 22.5:                                                    # Mom's little hearts
        for j in range(2):
            u = ((t - SEE - .4) / 1.4 + j * .5) % 1; x = m[0] + 40 * math.sin(u * 6 + j) + 60; y = m[1] - 120 - 150 * u; c.save(); c.translate(x, y); c.scale(.8 + .4 * u, .8 + .4 * u)
            for w_, cl in ((1.0, 'ink'), (.72, 'orange')): ell(c, -9 * w_, -4, 11 * w_, 11 * w_); fill(c, cl, 1 - u); ell(c, 9 * w_, -4, 11 * w_, 11 * w_); fill(c, cl, 1 - u); poly(c, [(-19 * w_, 0), (19 * w_, 0), (0, 22 * w_)]); fill(c, cl, 1 - u)
            c.restore()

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
    # live lights: tree bulbs, fire, lamp, window
    for u, k_ in BULBS:
        v = (k_ * .618) % 1; m = int(v * 4.99); y = -60 - 190 * m - 40 - 90 * ((k_ * .37) % 1); X = TREE + u * (300 - 62 * m) * .7; on = .5 + .5 * math.sin(t * 2.6 + k_ * 2.1); glow(out, cam, X, y, 40, ('yellow', 'orange', 'paper')[k_ % 3], .15 + .35 * on)
    glow(out, cam, TREE, -1010, 180, 'yellow', .3 + .05 * math.sin(t * 4)); glow(out, cam, FIRE, -200, 300, (1, .6, .3), .22 + .05 * math.sin(t * 9)); glow(out, cam, 2370, -930, 200, (1, .9, .6), .2)
    lay(lambda c: snow(c, t), WIN[0] - 20, WIN[1] - 20, WIN[0] + WIN[2] + 20, WIN[1] + WIN[3] + 20, rim=0, shade=0, lit=1)
    lay(lambda c: fire(c, t), FIRE - 150, -280, FIRE + 150, -90, rim=0, shade=0, lit=1.05)
    lay(lambda c: cat(c, t), CHAIR - 140, -360, CHAIR + 120, -170, **prop)
    # floor stuff behind the cast: the long strip, the tube, the tossed sheet, the tape
    sl = strip_left(t)
    if sl is not None:
        def strip(c):
            r = sl; P = [(r, -4), (ROLL0 + 30 if t < SPIN0 else DX - 40, -4), (ROLL0 + 30 if t < SPIN0 else DX - 40, 22), (r, 22)]; poly(c, P); fill(c, 'teal'); c.save(); poly(c, P); c.clip(); stars_on(c, r - 20, -30, 1400, 60, 34, .6); c.restore(); poly(c, P); stroke(c, 5)
        lay(strip, min(sl, DX) - 40, -60, max(ROLL0, DX) + 60, 60, rim=0, shade=0, lit=1)
    rx_ = roll_x(t)
    if t >= FLICK: lay(lambda c: roll_end(c, rx_, -roll_r(t), roll_r(t), (ROLL0 - rx_) / max(10, roll_r(t)), t > ROLLEND), rx_ - 60, -100, rx_ + 60, 30, **prop)
    else: lay(lambda c: tube_side(c, ROLL0 - 130, -34, 160, 34, False), ROLL0 - 160, -90, ROLL0 + 60, 20, **prop)
    ss = sheet_state(t)
    if ss[3] in ('air', 'floor'): lay(lambda c: (c.save(), c.translate(ss[0], ss[1]), c.rotate(ss[2] * (ss[3] == 'air')), crumple(c, 0, 0) if ss[3] == 'floor' else sheet(c, 0, 100, .6), c.restore()), ss[0] - 160, ss[1] - 200, ss[0] + 160, ss[1] + 80, **prop)
    ts = tape_state(t)
    if ts and ts[0] == 'floor': lay(lambda c: tape_strip(c, ts[1], ts[2], 12), ts[1][0] - 30, ts[1][1] - 30, ts[2][0] + 30, ts[2][1] + 30, rim=0, shade=0, lit=1)
    # the box (+ its sheet, + the dispenser on top), the bag
    bx = box_state(t); bs = bag_state(t)
    def boxes(c):
        if bx[3]: cbox(c, bx[0], bx[1], bx[2], .9 if t > TOSS else 1)
        if bx[3] and ss[3] == 'box': sheet(c, BOX, 0, 1)
        if t < TOSS - .25: dispenser(c, BOX - 10, -112)
        if ts and ts[0] == 'pull': tape_strip(c, ts[1], ts[2])
    lay(boxes, min(bx[0], BOX) - 140, min(bx[1], 0) - 260, max(bx[0], BOX) + 140, 40, **prop)
    tissue = spring(t - TOSS - .42, .25, .45) if t > TOSS + .42 else 0
    if bs[2] == 'floor': lay(lambda c: bag(c, bs[0], bs[1], 1, tissue), bs[0] - 90, -260, bs[0] + 90, 20, **prop)
    mp, mf = mom_p(t); dp_, df = dad_p(t); kp, kf = kid_p(t); mx, my, kx, ky = mom_x(t), mom_y(t), kid_x(t), kid_y(t)
    # ---- Mom (behind the wrapped Dad)
    def d_mom():
        bw = bow_state(t)
        def mid(c):
            if bw: big_bow(c, bw[0], bw[1], .2, .8)
        soft_shadow(out, cam, mx + 14, 6, 110, 24, .4)
        lay(lambda c: draw_char(c, MOM, mp, mx, my, mf, lag(MOM, mom_p, mom_x, mom_y, t), mid=mid), mx - 360, my - 820, mx + 360, my + 140)
    if vis(mx - 300, mx + 300): d_mom()
    # ---- Dad
    if t < SPIN1:
        hd = {}
        if 1.3 <= t < 3.3 or t < 1.3: hd = {'l': (BOX - 70, -112 + 6 * math.sin(t * 3)), 'r': (BOX + 40, -116 + 6 * math.sin(t * 3 + 1))} if t < 3.25 else {}
        if FLICK - .45 < t < FLICK: hd['l'] = (ROLL0 - 20, -50)
        if 6.45 < t < TAPE0 + .05: hd['r'] = (BOX - 14, -124)
        if 10.85 < t < SPIN0 + .05: hd['l'] = (ROLL0 + 30, -6)
        def mid(c):
            if ss[3] == 'hand': sheet(c, ss[0], ss[1] + 100, .4)
            if ts and ts[0] in ('hand', 'fly'): tape_strip(c, ts[1], ts[2])
        soft_shadow(out, cam, DX + 14, 6, 140, 26, .45)
        def d_dad(c):
            draw_char(c, DAD, dp_, DX, 0, df, lag(DAD, dad_p, dad_x, dad_y, t), hold=hd, mid=mid)
            if ts and ts[0] == 'face': tape_strip(c, ts[1], ts[2], 26)
            if SPIN0 < t: wrap_over(c, t, dp_)
            if SPIN0 < t < SPIN1 and sl is not None: c.new_path(); c.move_to(sl + 200, 10); c.curve_to(DX - 200, 10, DX - 160, -120, DX - CYW, lerp(-30, CYT, wrap_amt(t)) * .6); stroke(c, 30); c.new_path(); c.move_to(sl + 200, 10); c.curve_to(DX - 200, 10, DX - 160, -120, DX - CYW, lerp(-30, CYT, wrap_amt(t)) * .6); stroke(c, 22, 'teal')
        lay(d_dad, DX - 420, -900, DX + 420, 140)
    else:
        soft_shadow(out, cam, 520 if t > LIE else DX, 8, 240 if t > LIE else 140, 28, .45)
        p = dict(dp_); p.update(dict(yaw=.25 if t < SEE else .55, px=-.3 if t < 17.6 else (.9 if t < 19.6 else .8), py=-.5 if t < SEE else -.9, mo=talk('DAD', t) * .6, crouch=0, tilt=0))
        if LIE < t < 15.6: p.update(open=.6 + .1 * math.sin(t * 3), ms=-.2, brow=.4, bh=.5)
        elif t >= 15.6: p.update(open=1.15 if t < 19.5 else 1.0, ms=-.35 if t < 21 else .05, brow=-.4 if t < 19.5 else .5, bh=.3 if t < 19.5 else .8, blush=.6 if t > BOWT else 0)
        lay(lambda c: wrapped(c, t, p), 100, -900, DX + 300, 140)
    # ---- the kid
    def d_kid():
        def mid(c):
            if bs[2] == 'hand': bag(c, bs[0], bs[1], 1, 0)
            if not bx[3] or t > TOSS - .2:
                if bx[3]: cbox(c, bx[0], bx[1], bx[2], .9)
        soft_shadow(out, cam, kx + 10, 6, 70, 18, .45)
        lay(lambda c: draw_char(c, KID, kp, kx, ky, kf, lag(KID, kid_p, kid_x, kid_y, t), mid=mid), kx - 320, ky - 640, kx + 320, ky + 140)
    d_kid()
    # the box falls into the bag: bag front drawn again over it
    if TOSS < t < TOSS + .45: lay(lambda c: bag(c, BAG1, 0, 1, 0), BAG1 - 90, -260, BAG1 + 90, 20, **prop)
    L = Layer(cam, cam.cx - 700, cam.cy - 1100, cam.cx + 700, cam.cy + 1100); fx(L.c, t); L.paint(out, rim=0, shade=0)
    return np.clip(out, 0, 255)

# ============================================================ comic words
def comic_words(c, t):
    cam = camera(t); hf = dict(KID=(khead, KID), MOM=(mhead, MOM), DAD=(dhead, DAD))
    for a, b, s in TAGS:
        if a <= t < b: tag(c, s, (t - a) * SLOW, (b - a) * SLOW)
    for a, b, s, who, rot, size in SFXW:
        if a <= t < b:
            if who == 'roll': x, y = cam.px(roll_x(min(t, ROLLEND)) + 160, -330)
            elif who == 'fall': x, y = cam.px(600, -440)
            else: h = hf[who][0](t); x, y = cam.px(h[0] + 260, h[1] - 60)
            sfx_word(c, x, y, s, (t - a) * SLOW, (b - a) * SLOW, rot, size)
    for who, a, b, s, shout in BUBBLES2:
        if a <= t < b: f, ch = hf[who]; h = f(t); x, y = cam.px(h[0], h[1] - ch['R'] * 1.25); bubble(c, x, y, s, (t - a) * SLOW, (b - a) * SLOW, shout)
VIG = None; GR = None
def blur_amt(t): return 5 if FLICK < t < ROLLEND + .1 or 5.95 < t < 6.5 or 7.2 < t < TAPEFLY + .2 or SPIN0 + .2 < t < LIE + .05 or TOSS < t < TOSS + .4 else 1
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
    if m == 'test': [cv2.imwrite(f'out/w{float(f):05.2f}.png', render(int(round(float(f) * FPS * SLOWF)))[..., :3]) for f in sys.argv[2:]]
    elif m == 'chunk':
        p = subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgra -s 1080x1920 -r {FPS} -i - -c:v libx264 -preset veryfast -crf 17 -pix_fmt yuv420p {sys.argv[2]}'.split(), stdin=subprocess.PIPE); [p.stdin.write(render(f).tobytes()) for f in range(int(sys.argv[3]), int(sys.argv[4]))]; p.stdin.close(); p.wait()
    else:
        world(); n = 8; st = -(-N // n); jobs = [(i, i * st, min(N, (i + 1) * st)) for i in range(n)]; run = []; env = dict(os.environ, CHUNK='1', OMP_NUM_THREADS='1')
        for i, a, b in jobs:
            while sum(q.poll() is None for q in run) >= (os.cpu_count() or 2): __import__('time').sleep(.5)
            run.append(subprocess.Popen([sys.executable, __file__, 'chunk', f'out/_w{i}.mp4', str(a), str(b)], env=env))
        assert all(q.wait() == 0 for q in run); open('out/_w.txt', 'w').writelines(f"file '_w{i}.mp4'\n" for i in range(n)); subprocess.run('ffmpeg -v error -y -f concat -safe 0 -i out/_w.txt -c copy out/_silent_wrap.mp4'.split(), check=True)
