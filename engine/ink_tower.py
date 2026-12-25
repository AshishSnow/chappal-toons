"""INK 3: "Steady. Hands." (tower). Christmas night, 8 PM: the family plays the wooden block-tower game on the coffee table.
The kid flicks out a BOTTOM block with one finger - TOK - "Easy." Dad, kneeling: "Watch the MASTER." He cracks his knuckles and touches
a middle block: the tower wobbles right... left ("Careful...") ... a huge lean - he blows on it - FFFF - it straightens. The block comes
out. "STEADY. HANDS." He puts it on top. "YESSS!!" - his victory dance backs his butt into the Christmas tree - BONK - the star flies
off and lands on the sleeping cat - YOWL! - the cat leaps over Dad, lands on the table, skids right past the tower and jumps into Mom's
lap. The tower rocks... and stays. "...STILL. STANDING." Mom picks the star off the cat and tosses it to Dad. He places it on top of
the tower, so carefully. Then: "Phew." - his sigh blows the whole tower over - KER-CLACK!! - the blocks pour over the kid's side and the
star bonks onto Dad's head. Kid: "You lose." Mom: "Steady. Hands."
One take. Fireplace + sleeping cat (-1350..-900) | tree (-800) | coffee table + tower (-170..170) | kid | Mom's armchair (640) | window.
Floor y = 0, wall seam y = -80. Rig + light: ink3.py. Comic words: ink_stayup.py."""
import sys, subprocess, os
from ink3 import *
from ink_stayup import bubble, sfx_word, tag
from ink_forgot import box, rect, ln, vgrad, star5_
FPS = 30; T = 26.4; SLOWF = 1.3; N = int(T * SLOWF * FPS); SEAM = -80; TOP = -1700; X0, X1 = -1850, 1300; SC = 1.25
TT = -170; TW = 170; BH = 28; BW = 160; NL = 14; TREE = -800; CATX = -1180; CHAIR = 640; WIN = (880, -1250, 300, 560)
FLICK, AMA, CRACK, REACH, W1, W2, W3, BLOW, PULL0, PULL1, STEADY, PLACE, YES, BUMP, STAR0, CATHIT, LEAP0, LAND, SKID1, LAP, STILL, PLUCK, TOSS, CATCH, PUT, PHEW, COL, HEADB, LOSE, MSAY = \
    .8, 1.9, 2.6, 3.7, 4.4, 5.7, 7.4, 7.95, 9.2, 10.0, 10.2, 12.2, 12.7, 13.45, 13.6, 14.4, 14.6, 15.4, 15.95, 16.55, 17.9, 19.45, 19.65, 20.25, 21.1, 21.7, 22.05, 22.75, 23.5, 24.9
BUBBLES = [('KID', -.3, 1.6, 'Easy.', 0), ('DAD', AMA, AMA + 1.6, 'Watch the MASTER.', 0), ('MOM', W2 + .15, W2 + 1.7, 'Careful...', 0), ('DAD', STEADY, STEADY + 1.6, 'STEADY. HANDS.', 1),
           ('DAD', YES - .05, YES + 1.5, 'YESSS!!', 1), ('DAD', STILL, STILL + 1.6, '...STILL. STANDING.', 0), ('DAD', PHEW - .1, PHEW + 1.5, 'Phew.', 0),
           ('KID', LOSE, LOSE + 1.6, 'You lose.', 0), ('MOM', MSAY, T + 2, 'Steady. Hands.', 0)]
SFXW = [(FLICK - .1, FLICK + .6, 'TOK!', 'flick', -.1, 84), (BLOW - .05, BLOW + .7, 'FFFFF...', 'blow', .08, 80), (BUMP, BUMP + .6, 'BONK!', 'bump', -.12, 92),
        (CATHIT + .05, CATHIT + .75, 'YOWL!', 'cat', .1, 100), (COL + .05, COL + 1.0, 'KER-CLACK!!', 'col', -.08, 108)]
TAGS = [(-.3, 2.6, 'DEC 25, 8 PM')]
SLOW = .5
SFXW = [(a, b + .5, s_, w, r, z) for a, b, s_, w, r, z in SFXW]
def _syl(s): return max(1, sum(1 for w in s.replace('.', ' ').replace('?', ' ').replace('!', ' ').replace('-', ' ').split() for _ in range(1 + (len(w) > 5))))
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
def win(t, a, b, d=.22): return seg(t, a - d, a) * (1 - seg(t, b, b + d))
def kf(t, ks):
    if t <= ks[0][0]: return ks[0][1]
    for (a, u), (b, v) in zip(ks, ks[1:]):
        if t < b: return lerp(u, v, ease((t - a) / (b - a)))
    return ks[-1][1]
WOOD = mix(mix('yellow', 'orange', .25), 'paper', .35); WOOD2 = mix(mix('yellow', 'orange', .45), 'paper', .2); WHITE = mix('paper', (1, 1, 1), .55)
CATC = mix('orange', 'yellow', .3)

# ============================================================ props
def block(c, x, y, a, kind, cl=None, hole=False):
    """one piece of the tower, centre (x, y). kind 'bar' = long side (BW x BH), 'end' = square end of a block"""
    w = BW if kind == 'bar' else BW / 3 - 2; c.save(); c.translate(x, y); c.rotate(a)
    if hole: rect(c, -w / 2 + 4, -BH / 2 + 3, w - 8, BH - 6, mix(WOOD2, 'ink', .55)); c.restore(); return
    inked(c, [(-w / 2, -BH / 2), (w / 2, -BH / 2), (w / 2, BH / 2), (-w / 2, BH / 2)], cl or WOOD, 4.5, hard=True)
    if kind == 'bar': ln(c, [(-w / 2 + 14, -3), (-10, -5), (w / 2 - 20, -2)], 2.5, mix(WOOD2, 'ink', .3), .6)
    else: ell(c, 0, 0, w * .26, BH * .28); stroke(c, 2.5, mix(WOOD2, 'ink', .3), .6)
    c.restore()
def star(c, x, y, a=0., s=1.):
    c.save(); c.translate(x, y); c.rotate(a); c.scale(s, s); star5_(c, 0, 0, 58, 'ink'); star5_(c, 0, 0, 46, 'yellow'); star5_(c, -6, -6, 18, (1, 1, .9), .7); c.restore()
def star_hat(c, R):
    c.save(); c.translate(-.1 * R, -1.25 * R); c.rotate(-.25 + .05 * math.sin(STARW[0])); star(c, 0, 0, 0, .9); c.restore()
STARW = [0.]
def cat(c, x, y, mode, t, d=1, sq=0.):
    """the orange cat. (x, y) = bottom middle. mode: sleep / startle / leap / skid / curl"""
    c.save(); c.translate(x, y); c.scale(d, 1); cl = CATC; st = mix(cl, 'brick', .35)
    if mode in ('sleep', 'curl'):
        br = 1 + .03 * math.sin(t * 2.2)
        inked(c, [(-70, 0), (-74, -40 * br), (-40, -70 * br), (20, -72 * br), (64, -46 * br), (72, 0)], cl, 6, k=.5)
        for k in range(3): ln(c, [(-30 + 28 * k, -66 * br), (-24 + 28 * k, -40 * br)], 5, st)
        c.new_path(); c.move_to(66, -6); c.curve_to(40, 14, -60, 14, -80, -10); stroke(c, 18); c.new_path(); c.move_to(66, -6); c.curve_to(40, 14, -60, 14, -80, -10); stroke(c, 10, cl)
        hx, hy = -52, -40; inked(c, [(hx - 34, hy + 18), (hx - 40, hy - 20), (hx - 30, hy - 48), (hx - 14, hy - 30), (hx + 14, hy - 30), (hx + 28, hy - 48), (hx + 36, hy - 18), (hx + 30, hy + 18)], cl, 5, k=.35)
        for e in (-1, 1): c.new_path(); c.move_to(hx + e * 15 - 8, hy - 2); c.curve_to(hx + e * 15 - 3, hy + 3, hx + e * 15 + 3, hy + 3, hx + e * 15 + 8, hy - 2); stroke(c, 3.5)
        ell(c, hx, hy + 8, 4, 3); fill(c, 'brick')
    else:
        stretch = {'startle': 0, 'leap': 1, 'skid': .6}[mode]; L = 70 + 40 * stretch; Hh = 64 - 18 * stretch; lift = 30 * (mode == 'startle')
        c.translate(0, -lift); bb = [(-L, -14), (-L - 4, -Hh * .8), (-L * .3, -Hh - 8 * (mode == 'startle') * 2), (L * .5, -Hh), (L, -Hh * .7), (L + 2, -16)]
        # legs
        for k, (lx_, a_) in enumerate(((-L + 20, -.5 * stretch), (-L + 46, -.2 * stretch), (L - 46, .3 * stretch), (L - 20, .6 * stretch))):
            c.save(); c.translate(lx_, -20); c.rotate(a_ + (.5 if mode == 'skid' and k < 2 else 0)); inked(c, [(-9, 0), (9, 0), (8, 30 + lift * .7), (-8, 30 + lift * .7)], cl, 5, hard=True); c.restore()
        inked(c, bb, cl, 6, k=.5)
        for k in range(3): ln(c, [(-L * .4 + 26 * k, -Hh + 2), (-L * .4 + 26 * k + 4, -Hh + 22)], 5, st)
        tail = [(-L, -Hh * .6), (-L - 40, -Hh - 30 - 40 * (mode == 'startle')), (-L - 30, -Hh - 70 - 50 * (mode == 'startle'))]
        c.new_path(); c.move_to(*tail[0]); c.curve_to(*tail[1], *tail[1], *tail[2]); stroke(c, 18); c.new_path(); c.move_to(*tail[0]); c.curve_to(*tail[1], *tail[1], *tail[2]); stroke(c, 10, cl)
        if mode == 'startle':                                             # fur standing up
            for k in range(7): a = math.pi * (1.1 + .8 * k / 6); ln(c, [(L * .1 + 70 * math.cos(a), -Hh * .6 + 60 * math.sin(a)), (L * .1 + 88 * math.cos(a), -Hh * .6 + 78 * math.sin(a))], 5)
        hx, hy = L + 14, -Hh - 4; inked(c, [(hx - 34, hy + 22), (hx - 40, hy - 18), (hx - 30, hy - 50), (hx - 12, hy - 30), (hx + 14, hy - 30), (hx + 30, hy - 50), (hx + 38, hy - 16), (hx + 32, hy + 22)], cl, 5, k=.35)
        big = 1.3 if mode == 'startle' else 1
        for e in (-1, 1): ell(c, hx + e * 14, hy - 4, 10 * big, 12 * big); fill(c, 'ink'); ell(c, hx + e * 14, hy - 4, 7 * big, 9 * big); fill(c, mix('teal', 'yellow', .5)); ell(c, hx + e * 14, hy - 4, 2.5, 7 * big); fill(c, 'ink')
        ell(c, hx, hy + 9, 4, 3); fill(c, 'brick')
        if mode == 'startle': ell(c, hx, hy + 18, 7, 6); fill(c, mix('ink', 'brick', .35)); stroke(c, 3)
    c.restore()

# ============================================================ the painted world (static)
def fireplace(c):
    x0, x1 = -1720, -1300
    box(c, x0 - 40, -760, x1 - x0 + 80, 40, mix('paper', 'brick', .15), 7)                                     # mantel shelf
    box(c, x0, -720, x1 - x0, 720 - 0, mix('brick', 'paper', .35), 7)
    for j in range(12):
        for i in range(6): box(c, x0 + 10 + 70 * i + 35 * (j % 2) - 35 * (j % 2 and i == 5), -710 + 58 * j, 66 - 35 * (j % 2 and i == 5), 54, mix('brick', 'paper', .28 + .06 * ((i + j) % 3)), 2.5)
    inked(c, [(x0 + 80, -10), (x0 + 80, -380), (x0 + 120, -440), (x1 - 120, -440), (x1 - 80, -380), (x1 - 80, -10)], mix('ink', 'navy', .3), 7, k=.3)
    for k in range(3): inked(c, [(x0 + 130 + 50 * k, -40), (x0 + 150 + 50 * k, -130), (x0 + 190 + 50 * k, -40)], mix('brick', 'ink', .3), 4, hard=True)
    ln(c, [(x0 + 120, -40), (x1 - 120, -40)], 14, mix('brick', 'ink', .4))
    for k, cl in enumerate(('brick', 'teal', 'orange', 'yellow')):                                          # stockings on the mantel
        sx = x0 + 40 + 100 * k; inked(c, [(sx, -720), (sx + 46, -720), (sx + 46, -600), (sx + 70, -570), (sx + 60, -540), (sx + 10, -560), (sx, -600)], cl, 5, k=.3); box(c, sx - 4, -730, 54, 26, 'paper', 4)
    for k, cl in enumerate(('teal', 'orange')): box(c, x0 + 30 + 260 * k, -870, 70, 110, mix(cl, 'paper', .3), 5)   # little frames on the mantel
    smooth(c, [(x0 + 150, -760), (x0 + 200, -820), (x0 + 240, -770)], k=.6); fill(c, mix('teal', 'ink', .2))
def armchair_back(c):
    x = CHAIR; cl = mix('teal', 'ink', .1)
    inked(c, [(x - 180, -150), (x - 190, -520), (x - 150, -560), (x + 150, -560), (x + 190, -520), (x + 180, -150)], cl, 8, k=.3)
    ln(c, [(x - 120, -520), (x + 120, -520)], 5, 'paper', .4); box(c, x - 120, -420, 110, 100, 'yellow', 5); star5_(c, x - 65, -370, 22, 'brick')
def armchair_front(c):
    x = CHAIR; cl = mix('teal', 'ink', .1)
    inked(c, [(x - 170, -230), (x + 170, -230), (x + 170, -50), (x - 170, -50)], mix(cl, 'paper', .08), 8, hard=True)
    for e in (-1, 1): inked(c, [(x + e * 190 - 46, -330), (x + e * 190 + 46, -330), (x + e * 190 + 48, -50), (x + e * 190 - 48, -50)], mix(cl, 'ink', .1), 8, k=.25); ell(c, x + e * 190, -330, 48, 20); fill(c, mix(cl, 'paper', .12)); stroke(c, 6)
    for e in (-1, 1): ln(c, [(x + e * 180, -50), (x + e * 180, -14)], 14)
def table(c):
    box(c, -TW - 30, TT, 2 * TW + 60, 26, mix('brick', 'orange', .3), 7); box(c, -TW - 10, TT + 26, 2 * TW + 20, 30, mix('brick', 'ink', .2), 6)
    for x_ in (-TW, TW - 24): box(c, x_, TT + 56, 24, -TT - 56, mix('brick', 'ink', .25), 5)
def paint_world():
    w, h = int((X1 - X0) * SC), int((620 - TOP + 60) * SC); s = cairo.ImageSurface(cairo.FORMAT_RGB24, w, h); c = cairo.Context(s); c.scale(SC, SC); c.translate(-X0, -(TOP - 60))
    # ---- wall: light teal with cream diamonds, cream wainscot, garland
    vgrad(c, X0, TOP - 60, X1 - X0, SEAM - TOP + 60, mix(mix('teal', 'paper', .72), (1, 1, 1), .28), mix(mix('teal', 'paper', .64), 'yellow', .06))
    for j in range(14):
        for i in range(int((X1 - X0) / 140) + 1): x_ = X0 + 140 * i + 70 * (j % 2); y_ = TOP + 110 * j; poly(c, [(x_, y_ - 22), (x_ + 14, y_), (x_, y_ + 22), (x_ - 14, y_)]); fill(c, 'paper', .5)
    rect(c, X0, -400, X1 - X0, 320, mix('paper', 'yellow', .12)); ln(c, [(X0, -400), (X1, -400)], 12); ln(c, [(X0, -404), (X1, -404)], 6, 'orange')
    for x in range(X0 + 30, X1 - 60, 170): box(c, x, -370, 140, 250, mix('paper', 'yellow', .2), 4)
    c.new_path(); [c.line_to(X0 + 20 * i, -1480 + 50 * math.sin(i * math.pi / 12) ** 2) for i in range(int((X1 - X0) / 20) + 1)]; stroke(c, 16, mix('teal', 'ink', .35))
    for i in range(0, int((X1 - X0) / 20) + 1, 6): x_ = X0 + 20 * i; yy = -1480 + 50 * math.sin(i * math.pi / 12) ** 2 + 16; ell(c, x_, yy, 10, 12); fill(c, 'ink'); ell(c, x_, yy, 7, 9); fill(c, ('yellow', 'orange', 'brick')[i // 6 % 3])
    # framed family pictures over the table, a clock
    for k, (px, py, pw, ph, cl) in enumerate(((-260, -1020, 150, 120, 'orange'), (-40, -1060, 120, 160, 'teal'), (170, -1000, 140, 110, 'yellow'))):
        box(c, px - pw / 2 - 14, py - ph / 2 - 14, pw + 28, ph + 28, 'paper', 6); rect(c, px - pw / 2, py - ph / 2, pw, ph, mix(cl, 'paper', .3))
        smooth(c, [(px - pw * .35, py + ph / 2), (px - pw * .1, py - ph * .1), (px + pw * .15, py + ph * .15), (px + pw * .4, py + ph / 2)], k=.5); fill(c, mix(cl, 'ink', .2), .6)
    ell(c, 420, -1180, 62, 62); fill(c, 'ink'); ell(c, 420, -1180, 52, 52); fill(c, WHITE); ln(c, [(420, -1180), (420, -1220)], 6); ln(c, [(420, -1180), (450, -1170)], 6)
    fireplace(c)
    # ---- window with snow + moon, curtains
    x, y, ww, wh = WIN; box(c, x - 26, y - 26, ww + 52, wh + 52, 'paper', 8); vgrad(c, x, y, ww, wh, mix(mix('teal', 'paper', .35), 'yellow', .12), mix(mix('teal', 'paper', .5), 'orange', .12))
    c.save(); c.rectangle(x, y, ww, wh); c.clip(); smooth(c, [(x - 60, y + wh + 20), (x + 80, y + wh - 140), (x + 240, y + wh - 100), (x + ww + 60, y + wh + 20)], k=.6); fill(c, (.97, .98, 1))
    for px_, q in ((x + 70, 120), (x + 230, 90)): [(poly(c, [(px_ - q * (.42 - .1 * m), y + wh - 90 - q * .55 * m), (px_, y + wh - 90 - q * (.55 * m + .85)), (px_ + q * (.42 - .1 * m), y + wh - 90 - q * .55 * m)]), fill(c, mix('teal', 'ink', .3))) for m in range(3)]
    ell(c, x + 210, y + 110, 34, 34); fill(c, (1, 1, .95)); c.restore()
    ln(c, [(x + ww / 2, y), (x + ww / 2, y + wh)], 12); ln(c, [(x + ww / 2, y), (x + ww / 2, y + wh)], 6, 'paper'); ln(c, [(x, y + wh * .45), (x + ww, y + wh * .45)], 12); ln(c, [(x, y + wh * .45), (x + ww, y + wh * .45)], 6, 'paper')
    box(c, x - 46, y + wh + 14, ww + 92, 26, 'paper', 7)
    for e in (-1, 1): cx_ = x + ww / 2 + e * (ww / 2 + 60); inked(c, [(cx_ - 50, y - 60), (cx_ + 50, y - 60), (cx_ + 40 + 20 * e, y + wh + 80), (cx_ - 40 + 20 * e, y + wh + 80)], mix('orange', 'paper', .2), 6, k=.3)
    ln(c, [(x - 140, y - 60), (x + ww + 140, y - 60)], 12)
    # floor lamp between the armchair and the window
    ln(c, [(900, -20), (900, -760)], 10); box(c, 850, -24, 100, 24, 'ink', 4); inked(c, [(820, -760), (980, -760), (950, -880), (850, -880)], 'yellow', 7, hard=True)
    armchair_back(c)
    # ---- floor: warm wood, big round rug under the table, small rug by the fire
    vgrad(c, X0, SEAM, X1 - X0, 700, mix('orange', 'paper', .55), mix('orange', 'paper', .42)); ys = [SEAM + 700 * (k / 10) ** 1.5 for k in range(11)]
    for j in range(10):
        ln(c, [(X0, ys[j]), (X1, ys[j])], 3, 'ink', .28)
        for i in range(-1, 14): x_ = X0 + 240 * i + (j % 3) * 80 - 25 * j; ln(c, [(x_, ys[j]), (x_ - 8, ys[j + 1])], 3, 'ink', .22)
    ln(c, [(X0, SEAM), (X1, SEAM)], 8)
    ell(c, 0, 40, 520, 54); fill(c, 'ink'); ell(c, 0, 40, 506, 46); fill(c, mix('brick', 'paper', .45)); ell(c, 0, 40, 380, 32); stroke(c, 8, 'yellow', .6); ell(c, 0, 40, 240, 20); stroke(c, 6, 'paper', .6)
    ell(c, CATX, 26, 230, 30); fill(c, 'ink'); ell(c, CATX, 26, 220, 24); fill(c, mix('teal', 'paper', .45))
    ell(c, TREE, 4, 290, 16); fill(c, 'ink', .14); ell(c, CHAIR, -36, 230, 14); fill(c, 'ink', .14)
    table(c)
    s.flush(); A = np.ndarray((h, s.get_stride() // 4, 4), np.uint8, s.get_data())[:, :w, :3].astype(np.float32)
    # ---- light: high soft base, the fire, the tree, the lamp, the window
    k = 8; gx, gy = np.meshgrid(np.arange(0, w, k) / SC + X0, np.arange(0, h, k) / SC + TOP - 60); L = np.zeros(gx.shape + (3,), np.float32); L[:] = (1.0, .99, .98)
    def pool(x, y, rx, ry, a, cl): d = np.hypot((gx - x) / rx, (gy - y) / ry); L[:] = L + (np.exp(-d * d * 1.6) * a)[..., None] * np.array(cl[::-1], np.float32)
    pool(-1510, -200, 420, 380, .16, (1, .75, .45)); pool(TREE, -420, 330, 480, .1, (1, .85, .5)); pool(900, -800, 420, 600, .12, (1, .88, .6)); pool(0, -700, 700, 700, .07, (1, .95, .8)); pool(WIN[0] + 150, -950, 330, 420, .06, (.85, .95, 1))
    L *= (1 - .08 * np.clip((-1250 - gy) / 450, 0, 1))[..., None]; L *= (1 - .14 * np.exp(-((gy - SEAM) / 30) ** 2))[..., None]
    n = np.random.default_rng(3).normal(0, 1, (h // 3 + 2, w // 3 + 2)).astype(np.float32); n = cv2.resize(cv2.GaussianBlur(n, (0, 0), 1.2), (w, h)) * 6
    A = A * cv2.resize(cv2.GaussianBlur(L, (0, 0), 3), (w, h), interpolation=cv2.INTER_CUBIC) + n[..., None]
    return np.clip(A, 0, 255).astype(np.uint8)
def world():
    f = 'out/world_tower.npy'
    if not os.path.exists(f) or os.path.getmtime(f) < os.path.getmtime(__file__) and not os.environ.get('CHUNK'): np.save(f, paint_world())
    return np.load(f, mmap_mode='r')

# ============================================================ where everybody is
def kid_x(t): return glide(t, [(0, 225), (COL + .1, 225), (COL + .5, 300), (T, 300)])
def dad_x(t): return glide(t, [(0, -250), (PULL1 + .3, -250), (11.8, -150), (PLACE + .4, -150), (BUMP, -480), (STILL - .9, -480), (STILL - .2, -440), (PLUCK - .1, -440), (CATCH - .1, -185), (PUT + .3, -185), (PHEW - .1, -215), (T, -190)])
def mom_x(t): return CHAIR
MOMY = -40
WK, WM, WD = Walker(kid_x, T, 118), Walker(mom_x, T, MOM['cyc']), Walker(dad_x, T, DAD['cyc'])
L_, R_, F_ = dict(yaw=-.75, px=-1), dict(yaw=.75, px=1), dict(yaw=0, px=0)
KNEEL = dict(crouch=.36, lean=.18)
DK = Track({**BASE, **R_, **KNEEL, 'py': .2, 'open': .9, 'ms': .5, 'mw': .38, 'brow': .2, 'bh': .3, 'lx': -40, 'ly': 90, 'rx': 60, 'ry': 90}, [
    (FLICK + .1, dict(open=1.25, ms=-.1, brow=.6, bh=.8, py=.6), .2), (FLICK + .8, dict(open=.75, ms=.3, brow=-.5, bh=0, py=.2), .3),
    (AMA, dict(ms=.85, mw=.45, brow=.5, bh=.7, open=.8, lean=.05), .3),
    (CRACK, dict(lx=40, ly=40, rx=80, ry=30, lg=1, rg=1), .2), (CRACK + .35, dict(lx=30, ly=50, rx=90, ry=40), .1), (CRACK + .6, dict(lx=40, ly=40, rx=80, ry=30), .1),
    (REACH, dict(lean=.22, ms=0, mw=.25, brow=-.6, bh=0, open=1.05, py=.1, lx=-20, ly=110, lg=.55), .35),
    (W1, dict(open=1.35, brow=.8, bh=1, ms=-.3, py=-.2), .15), (W1 + .5, dict(open=1.05, brow=-.4, bh=0, ms=-.1, py=.1), .3),
    (W2, dict(lean=.02, open=1.4, brow=.9, bh=1, ms=-.4, mo=.2), .15), (W2 + .7, dict(lean=.2, mo=0, open=1.0, brow=-.5, bh=0), .3),
    (W3, dict(open=1.45, brow=.95, bh=1, ms=-.5, mo=.25, py=-.4), .12), (BLOW - .1, dict(mo=.12, mw=.14, ms=0, open=.8, brow=-.6, bh=0, py=-.5), .15),
    (BLOW + .9, dict(mo=0, mw=.25, open=1.0, py=.1), .25), (PULL0, dict(open=.55, brow=-.9, ms=-.2, mw=.2, py=.2), .3),
    (PULL1, dict(**R_, crouch=0, lean=-.05, open=1.2, ms=.9, mw=.46, brow=.6, bh=.9, py=-.2, lx=-30, ly=-170, rx=40, ry=-180), .3),
    (11.6, dict(lean=.05, ms=.7, open=.95, py=.2), .3), (PLACE - .2, dict(lean=.2, open=.7, ms=.1, mw=.3, brow=-.6, bh=0, py=-.6), .3),
    (YES - .1, dict(lean=-.12, open=1.2, ms=1, mw=.5, mo=.3, brow=.8, bh=1, py=-.3, lx=-120, ly=-210, rx=120, ry=-220, lg=1, rg=1), .2),
    (BUMP, dict(lean=.15, open=1.45, ms=-.4, mo=.35, brow=.95, bh=1, py=-.2, lx=-60, ly=-60, rx=90, ry=-70, lg=.1, rg=.1), .12),
    (BUMP + .2, dict(**L_, py=-.6), .25), (CATHIT - .1, dict(py=.4, open=1.3), .3), (LEAP0 + .2, dict(py=-.8, lean=-.1, open=1.45, mo=.3, lx=-70, ly=-80, rx=60, ry=-90), .2),
    (LAND - .2, dict(**R_, py=.1, mo=.2), .25), (LAP, dict(py=0, open=1.3, mo=0, ms=-.3, brow=.6, bh=.8, lx=-40, ly=80, rx=60, ry=80, lg=.55, rg=.55, lean=.05), .3),
    (STILL, dict(open=1.1, ms=.65, mw=.42, brow=.4, bh=.6, py=.1), .3), (PLUCK + .1, dict(py=0, open=1.0), .3),
    (TOSS + .3, dict(rx=80, ry=-40, lx=10, ly=-30, rg=.2, lg=.2, open=1.2), .2), (CATCH + .1, dict(rg=1, lg=.8, ms=.6, open=.9), .2),
    (CATCH + .4, dict(lean=.18, open=.6, brow=-.7, bh=0, ms=0, mw=.22, py=-.6), .4), (PUT + .3, dict(lean=0, open=1.0, ms=.6, mw=.4, py=-.4, brow=.3, bh=.4), .4),
    (PHEW - .2, dict(open=.15, ms=.5, mw=.25, mo=.1, brow=.2, lx=-60, ly=80, rx=70, ry=80, lg=.55, rg=.55), .4),
    (COL + .05, dict(open=1.45, ms=-.5, mo=.4, brow=.95, bh=1, py=-.6, lean=-.08, lx=-110, ly=-60, rx=120, ry=-60, lg=.1, rg=.1), .12),
    (HEADB + .1, dict(open=.6, mo=0, ms=-.15, mw=.3, brow=-.6, bh=0, py=-.9, px=.4, lean=0, lx=-60, ly=90, rx=70, ry=90, lg=.55, rg=.55), .4),
    (LOSE + .4, dict(yaw=.55, px=1, py=.3, open=.5), .4), (MSAY + .3, dict(open=.4, brow=-.9, ms=-.3), .4)])
KK = Track({**BASE, **L_, 'py': .2, 'open': .8, 'ms': .55, 'mw': .36, 'brow': .2, 'bh': .3, 'lean': -.1, 'lx': -110, 'ly': 30, 'rx': 50, 'ry': 80, 'rg': .7}, [
    (FLICK + .3, dict(lx=-70, ly=80, open=.55, ms=.75, mw=.4, lean=-.04), .3), (AMA + .3, dict(px=-1, py=.3, open=.65, ms=.45, brow=-.3, bh=.1), .3),
    (W1, dict(lean=.1, open=1.3, ms=-.3, brow=.7, bh=.9, py=-.4), .15), (W1 + .6, dict(lean=-.05, open=.95, brow=0, ms=0), .3),
    (W3, dict(lean=.14, open=1.45, ms=-.5, mo=.3, brow=.95, bh=1, py=-.6, lx=-60, ly=-60, rx=60, ry=-70, lg=.1, rg=.1), .12),
    (BLOW + .8, dict(lean=-.08, open=1.0, mo=0, ms=.1, brow=.2, bh=.3, py=0, lx=-70, ly=80, rx=50, ry=80, lg=.55, rg=.7), .3),
    (PULL1 + .1, dict(open=1.1, ms=.4, py=-.6), .3), (YES, dict(py=-.6, open=.8, ms=.6), .3), (BUMP + .1, dict(px=-1, py=-.4, open=1.3, ms=-.3, brow=.6, bh=.8), .25),
    (CATHIT, dict(py=.3), .3), (LAND - .25, dict(lean=.15, crouch=.12, open=1.45, mo=.3, ms=-.4, brow=.9, bh=1, py=-.5, lx=-60, ly=-70, rx=50, ry=-80, lg=.1, rg=.1), .12),
    (SKID1 + .1, dict(**R_, py=-.5, lean=-.05, crouch=0), .2), (LAP, dict(py=0, mo=0, open=1.2, lx=-70, ly=80, rx=50, ry=80, lg=.55, rg=.7), .3),
    (16.9, dict(**L_, py=-.5, open=1.15, ms=-.2), .3), (STILL + .5, dict(py=.2, open=.85, ms=.4), .3), (TOSS + .1, dict(py=-.6), .3),
    (PUT, dict(open=1.25, ms=.8, mw=.42, brow=.6, bh=.8, py=-.7, lx=-60, ly=40, rx=40, ry=40, lg=1, rg=1), .3),
    (COL + .05, dict(open=1.45, ms=-.5, mo=.35, brow=.95, bh=1, lean=-.15, lx=-90, ly=-100, rx=80, ry=-110, lg=.1, rg=.1, py=-.4), .12),
    (COL + 1.0, dict(lean=-.03, open=.5, mo=0, ms=-.1, mw=.3, brow=-.5, bh=0, py=.2, lx=-70, ly=80, rx=50, ry=80, lg=.55, rg=.7), .4),
    (LOSE - .2, dict(px=-1, py=0, open=.45, ms=.1), .35), (MSAY + .2, dict(**F_, py=.2, open=.5), .4)])
MK = Track({**BASE, **L_, 'py': .3, 'open': .85, 'ms': .55, 'mw': .36, 'brow': .1, 'bh': .3, 'crouch': .2, 'lean': -.1, 'lx': -110, 'ly': 70, 'rx': 40, 'ry': 90}, [
    (FLICK + .2, dict(open=1.1, ms=.75, brow=.4, bh=.5), .3), (AMA + .4, dict(open=.6, ms=.2, brow=-.3, bh=0, py=.5), .4),
    (W1, dict(open=1.2, ms=-.2, lean=-.02), .2), (W2, dict(lean=.06, open=1.35, ms=-.35, brow=.8, bh=1, lx=-60, ly=-140, lg=.2), .15), (W2 + 1.5, dict(lean=-.08, lx=-110, ly=70, lg=.55, open=1.0, brow=.3, bh=.5), .35),
    (W3, dict(open=1.45, ms=-.5, mo=.25, brow=.95, bh=1, lx=-50, ly=-160, rx=30, ry=-160, lg=.2, rg=.2), .15), (BLOW + .9, dict(open=1.0, mo=0, ms=.2, lx=-110, ly=70, rx=40, ry=90, lg=.55, rg=.55, brow=.2, bh=.3), .35),
    (YES, dict(open=.5, ms=-.2, brow=-.6, bh=0, py=.3), .4), (BUMP + .1, dict(open=1.35, ms=-.4, brow=.8, bh=1, py=-.3), .2),
    (LAND, dict(**R_, py=.2), .25), (LAP - .15, dict(**L_, open=1.45, lean=-.2, mo=.3, py=0, lx=-60, ly=-40, rx=40, ry=-30), .15), (LAP + .35, dict(open=.9, mo=0, ms=.5, lean=-.08, lx=-130, ly=-10, rx=20, ry=0), .3),
    (PLUCK - .2, dict(lx=-110, ly=-40, py=.4), .25), (TOSS, dict(lx=-140, ly=-150, lg=.1, open=.9, ms=.6), .15), (TOSS + .6, dict(lx=-120, ly=-10, lg=.55, py=0), .3),
    (PUT, dict(open=1.2, ms=.8, mw=.42, brow=.5, bh=.7), .3), (COL + .05, dict(open=1.45, ms=-.4, mo=.3, brow=.9, bh=1), .12),
    (COL + 1.0, dict(open=.45, mo=0, ms=-.25, mw=.3, brow=-.8, bh=0, py=.3), .4)])
def fin(P, who, t, W_, sw=1.0):
    ft, w, bob, sg, v = W_(t); p = dict(P); p['mo'] = max(p['mo'], talk(who, t) * .62); p['dy'] += (6 * bob - 3 * w) * (1 if who != 'KID' else .8); p['lean'] += .00012 * v * (1 - .3 * w); p['sq'] += .007 * math.sin(t * 2.3 + ord(who[0])) * (1 - w)
    if sw and p['ly'] > 45: p['lx'] += 46 * sg * sw; p['ly'] -= 10 * abs(sg) * sw
    if sw and p['ry'] > 45: p['rx'] -= 46 * sg * sw; p['ry'] -= 10 * abs(sg) * sw
    o = {'MOM': 0, 'KID': 1.3, 'DAD': 2.2}[who]; b = (t + o) % 2.9
    if b < .13 and .5 < p['open'] < 1.3: p['open'] *= abs(b / .065 - 1)
    return p, ft
def hop(t, a, b, h): return h * math.sin(math.pi * clamp((t - a) / (b - a))) if a < t < b else 0
def kid_p(t):
    p, ft = fin(KK(t), 'KID', t, WK, 1.0); h = hop(t, COL + .05, COL + .4, 36); p['dy'] -= h; return p, ft
def dad_p(t):
    p, ft = fin(DK(t), 'DAD', t, WD, 1 if BUMP - .1 < t else 0)
    if YES - .1 < t < BUMP:                                              # victory wiggle while backing up
        u = (t - YES) * 13; p['lean'] += .1 * math.sin(u); p['dy'] -= 10 * abs(math.sin(u))
    if W1 < t < PULL0: p['dy'] += 2.5 * math.sin(t * 31) * (t > W3 - .1)      # trembling
    return p, ft
def mom_p(t):
    p, ft = fin(MK(t), 'MOM', t, WM, 0); p['dy'] += 2 * math.sin(t * 1.7); return p, ft
def lag(ch, pf, xf, t, yf=lambda x: 0):
    a = geom(ch, pf(t)[0], xf(t), yf(xf(t)))['head']; b = geom(ch, pf(t - .07)[0], xf(t - .07), yf(xf(t - .07)))['head']; return (b[0] - a[0]) / 110, (b[1] - a[1]) / 110
MY = lambda x: MOMY
def dhead(t): return geom(DAD, dad_p(t)[0], dad_x(t), 0)['head']
def mhead(t): return geom(MOM, mom_p(t)[0], CHAIR, MOMY)['head']
def khead(t): return geom(KID, kid_p(t)[0], kid_x(t), 0)['head']
def lap(t): g = geom(MOM, mom_p(t)[0], CHAIR, MOMY); return g['hip'][0] - 70, g['hip'][1] - 8
def pins(out, k, nat, tgt, w):
    if w > 0: out[k] = blend(nat, tgt, w)
def reach(ch, p, x, y, tgt, mx=1.15):
    s = geom(ch, p, x, y)['sp'][7]; d = math.hypot(tgt[0] - s[0], tgt[1] - s[1]); L = ch['arm'] * mx
    return tgt if d < L else (s[0] + (tgt[0] - s[0]) * L / d, s[1] + (tgt[1] - s[1]) * L / d)

# ============================================================ the tower
KIDL, DADL = 1, 7
def kind(i): return 'bar' if i % 2 else 'ends'
def theta(t):
    """lean of the tower (+ = towards the kid)"""
    a = kf(t, [(0, 0), (FLICK, 0), (FLICK + .08, .012), (FLICK + .2, -.008), (FLICK + .35, 0), (W1 - .1, 0), (W1 + .25, .06), (W1 + .6, -.025), (W1 + .9, 0),
               (W2 - .1, 0), (W2 + .3, -.1), (W2 + .7, -.07), (W2 + 1.2, -.04), (W3 - .2, 0), (W3 + .35, .16), (BLOW + .1, .17), (BLOW + .55, -.025), (BLOW + .8, .01), (BLOW + 1.0, 0),
               (LAND + .2, 0), (LAND + .4, .11), (LAND + .75, -.09), (LAND + 1.1, .06), (LAND + 1.45, -.035), (LAND + 1.8, .015), (LAND + 2.2, 0), (COL, 0), (COL + .35, .5)])
    if W3 + .3 < t < BLOW: a += .012 * math.sin(t * 40)
    return a
def layers(t):
    """[(i, cx, cy, a)] for every layer still standing; the added top layers included"""
    n = NL + (t >= PLACE + .35); th = theta(t); p = (0., float(TT)); out = []
    for i in range(n):
        a = th * (.55 + .9 * i / NL); dx, dy = math.sin(a), -math.cos(a); cx, cy = p[0] + dx * BH / 2, p[1] + dy * BH / 2; out.append((i, cx, cy, a)); p = (p[0] + dx * BH, p[1] + dy * BH)
    return out, p
def pieces_of(i, cx, cy, a):
    if kind(i) == 'bar': return [(cx, cy, a, 'bar')]
    return [(cx + math.cos(a) * BW / 3 * j, cy + math.sin(a) * BW / 3 * j, a, 'end') for j in (-1, 0, 1)]
def tower_top(t): return layers(t)[1]
def gone(i, t): return (i == KIDL and t > FLICK) or (i == DADL and t > PULL0)
COLL = {}
def collapse_plan():
    if COLL: return COLL
    L, _ = layers(COL + .3); r = random.Random(11)
    for i, cx, cy, a in L:
        for j, (x, y, a_, k) in enumerate(pieces_of(i, cx, cy, a)):
            if gone(i, COL): continue
            t0 = COL + .3 + .018 * (NL - i) + .02 * j; dist = 60 + 30 * i * r.uniform(.6, 1.3) + 40 * j
            lx = x + dist; ly = TT if lx < TW - 20 and i < 5 else 0
            if ly == 0 and lx < TW + 40: lx = TW + 50 + r.uniform(0, 60)
            if ly == 0 and abs(lx - 300) < 70: lx = 300 + 90 * (1 if lx > 300 else -1) + r.uniform(0, 40)     # not into the kid's feet
            spin = (r.choice((1, 2)) * math.pi / 2) * (1 if r.random() > .3 else -1); COLL[(i, j)] = (t0, (x, y), (lx, ly - BH / 2), a_, round((a_ + spin) / (math.pi / 2)) * math.pi / 2 + r.uniform(-.06, .06), k, .35 + .012 * i)
    return COLL
def draw_tower(c, t):
    if t < COL + .3:
        L, top = layers(t)
        for i, cx, cy, a in L:
            for x, y, a_, k in pieces_of(i, cx, cy, a): block(c, x, y, a_, 'bar' if k == 'bar' else 'end', WOOD if (i + int(x)) % 3 else WOOD2, hole=gone(i, t))
        if PUT <= t: sx, sy = top[0], top[1] - 40; star(c, sx, sy, theta(t) * 1.4, .85)
        return
    for key, (t0, s0, s1, a0, a1, k, d) in collapse_plan().items():
        if t < t0: x, y, a = s0[0], s0[1], a0
        else: x, y, u = arc(t, t0, t0 + d, s0, s1, 120 + 4 * key[0]); a = lerp(a0, a1, u)
        block(c, x, y, a, 'bar' if k == 'bar' else 'end', WOOD if (key[0] + key[1]) % 3 else WOOD2)
def loose_blocks(c, t):
    """the kid's block (slides out to the left), Dad's block (pulled out, then held, then on top)"""
    y1 = TT - BH * (KIDL + .5)
    if t > FLICK:
        u = seg(t, FLICK, FLICK + .55); x = lerp(0, -110, 1 - (1 - u) ** 2); y = y1 + (BH * (KIDL + .5) - BH / 2) * seg(t, FLICK + .12, FLICK + .3)
        if t < COL + .3: block(c, x, y, 0, 'bar')
        else: x2, y2, u2 = arc(t, COL + .4, COL + .8, (x, y), (-60, y), 30); block(c, x2, y2, .1 * u2, 'bar')
    it = dad_block(t)
    if it: block(c, it[0], it[1], it[2], 'bar')
def dad_block(t):
    if t < PULL0 or t >= PLACE + .35: return None
    y = TT - BH * (DADL + .5)
    if t < PULL1: return (lerp(0, -150, seg(t, PULL0, PULL1)), y, 0)
    p, _ = dad_p(t); hd = hands_world(DAD, p, dad_x(t), 0); hc = blend(hd[0], hd[1], .5)
    if t < PLACE - .1: return (hc[0], hc[1] - 18, .05 * math.sin(t * 3))
    tp = layers(PLACE)[1]; return (*blend(hc, (tp[0], tp[1] - BH / 2), seg(t, PLACE - .1, PLACE + .3)), 0)

# ============================================================ the tree, the star, the cat
def tree_rot(t): return kf(t, [(0, 0), (BUMP, 0), (BUMP + .2, -.11), (BUMP + .5, .06), (BUMP + .8, -.035), (BUMP + 1.1, .015), (BUMP + 1.4, 0)])
def tree_pt(x, y, t): a = tree_rot(t); dx, dy = x - TREE, y; return TREE + dx * math.cos(a) - dy * math.sin(a), dx * math.sin(a) + dy * math.cos(a)
def draw_tree(c, t):
    c.save(); c.translate(TREE, 0); c.rotate(tree_rot(t)); c.translate(-TREE, 0)
    for m in range(4):
        b = -60 - 175 * m; q = 260 - 54 * m; P = [(TREE - q, b), (TREE - q * .6, b - 85), (TREE - q * .22, b - 250), (TREE, b - 300), (TREE + q * .22, b - 250), (TREE + q * .6, b - 85), (TREE + q, b)]; inked(c, P, mix('teal', 'ink', .22 + .07 * m), 8, k=.5)
    for k, (u, y) in enumerate(((-160, -140), (130, -190), (-60, -350), (120, -420), (-100, -560), (50, -600), (-20, -760), (80, -320), (-170, -280), (40, -460))):
        ell(c, TREE + u, y, 20, 20); fill(c, 'ink'); ell(c, TREE + u, y, 15, 15); fill(c, ('orange', 'yellow', 'brick', 'paper')[k % 4])
    box(c, TREE - 46, -60, 92, 60, 'brick', 6); c.restore()
    for k, (u, cl) in enumerate(((-170, 'teal'), (160, 'orange'), (-40, 'yellow'))):                   # presents under it
        box(c, TREE + u - 70, -110 + 20 * (k == 2), 140, 110 - 20 * (k == 2), cl, 6); ln(c, [(TREE + u, -110 + 20 * (k == 2)), (TREE + u, 0)], 10, 'paper')
STAR_TREE = (TREE, -1010)
def star_state(t):
    """(where, x, y, a): tree / fly / cat / toss / hand / top / fly2 / head"""
    if t < STAR0: x, y = tree_pt(*STAR_TREE, t); return 'tree', x, y, tree_rot(t)
    if t < CATHIT: s0 = tree_pt(*STAR_TREE, STAR0); x, y, u = arc(t, STAR0, CATHIT, s0, (CATX - 10, -110), 140); return 'fly', x, y, -5 * u
    if t < TOSS:
        cp = cat_pos(t); return 'cat', cp[0] - 10 * cp[3], cp[1] - (95 if cp[2] in ('sleep', 'curl') else 120), -.3 * cp[3]
    if t < CATCH:
        cp = cat_pos(TOSS); s0 = (cp[0], cp[1] - 95); p, _ = dad_p(CATCH); h = hands_world(DAD, p, dad_x(CATCH), 0)[1]; x, y, u = arc(t, TOSS, CATCH, s0, (h[0] + 10, h[1] - 30), 260); return 'fly', x, y, 6.28 * u
    if t < PUT:
        p, _ = dad_p(t); h = hands_world(DAD, p, dad_x(t), 0)[1]; tp = tower_top(PUT); w = seg(t, PUT - .5, PUT); x, y = blend((h[0] + 10, h[1] - 30), (tp[0], tp[1] - 40), w); return 'hand', x, y, 0
    if t < COL + .3: tp = tower_top(t); return 'top', tp[0], tp[1] - 40, theta(t) * 1.4
    if t < HEADB: s0 = tower_top(COL + .3); d = dhead(HEADB); x, y, u = arc(t, COL + .3, HEADB, (s0[0], s0[1] - 40), (d[0] - 8, d[1] - DAD['R'] * 1.25), 220); return 'fly', x, y, -7 * u
    return 'head', 0, 0, 0
def cat_pos(t):
    """(x, y, mode, dir)"""
    if t < CATHIT: return CATX, 0, 'sleep', 1
    if t < LEAP0: return CATX, 0, 'startle', 1
    if t < LAND: x, y, u = arc(t, LEAP0, LAND, (CATX, 0), (-120, TT), 470); return x, y, 'leap', 1
    if t < SKID1: u = (t - LAND) / (SKID1 - LAND); x = lerp(-120, 150, 1 - (1 - u) ** 1.5); return x, TT, 'skid', 1
    lp = lap(t)
    if t < LAP: x, y, u = arc(t, SKID1, LAP, (150, TT), lp, 230); return x, y, 'leap', 1
    return lp[0], lp[1], 'curl', -1
# ---- hands
def kid_hold(t):
    p, _ = kid_p(t); x = kid_x(t); nl, nr = hands_world(KID, p, x, 0); out = {}
    if t < FLICK + .45: w = 1 - seg(t, FLICK + .15, FLICK + .45); pins(out, 'l', nl, reach(KID, p, x, 0, (BW / 2 + 22, TT - BH * (KIDL + .5)), 1.25), w)
    return out
def dad_hold(t):
    p, _ = dad_p(t); x = dad_x(t); nl, nr = hands_world(DAD, p, x, 0); out = {}
    if REACH - .3 < t < PULL1 + .2:
        bx = -BW / 2 - 18 if t < PULL0 else lerp(-BW / 2 - 18, -150 - BW / 2 - 10, seg(t, PULL0, PULL1)); w = win(t, REACH, PULL1, .3)
        pins(out, 'r', nr, reach(DAD, p, x, 0, (bx, TT - BH * (DADL + .5))), w)
    it = dad_block(t)
    if it and t > PULL1:
        w = 1 if t < PLACE + .2 else 1 - seg(t, PLACE + .2, PLACE + .45); pins(out, 'l', nl, reach(DAD, p, x, 0, (it[0] - 60, it[1])), w); pins(out, 'r', nr, reach(DAD, p, x, 0, (it[0] + 60, it[1])), w)
    if PUT - .7 < t < PUT + .3:
        st = star_state(t); w = win(t, PUT - .55, PUT, .2); pins(out, 'r', nr, reach(DAD, p, x, 0, (st[1] - 10, st[2] + 30), 1.2), w)
    if BLOW - .2 < t < BLOW + .9:
        w = win(t, BLOW, BLOW + .6, .2); g = geom(DAD, p, x, 0)['head']; pins(out, 'l', nl, reach(DAD, p, x, 0, (g[0] + 40, g[1] + 120)), w)
    return out
def mom_hold(t):
    p, _ = mom_p(t); nl, nr = hands_world(MOM, p, CHAIR, MOMY); out = {}
    if t > LAP + .2 and t < TOSS + .1:
        cp = cat_pos(t); w = seg(t, LAP + .2, LAP + .5) * (1 - seg(t, PLUCK - .3, PLUCK)); pins(out, 'l', nl, reach(MOM, p, CHAIR, MOMY, (cp[0] + 10, cp[1] - 70)), w)
        if t > PLUCK - .3: st = star_state(min(t, TOSS - .01)); pins(out, 'l', nl, reach(MOM, p, CHAIR, MOMY, (st[1] + 20, st[2] + 20)), win(t, PLUCK, TOSS, .2))
    return out

# ============================================================ camera
CAMX = [(0, 165), (1.6, 160), (3.6, 150), (W1, 150), (W3, 130), (PULL1, 90), (PLACE, 0), (BUMP, -330), (CATHIT, -850), (LEAP0 + .2, -820), (LAND, -150), (LAP, 260), (STILL - .4, 20),
        (STILL + .8, -10), (PLUCK, 200), (CATCH, 80), (PUT + .2, 40), (COL + .4, 90), (COL + 1.4, 110), (T, 140)]
CAMZ = [(0, 1.1), (1.6, 1.1), (3.6, 1.12), (W1, 1.12), (W3, 1.16), (PULL1, 1.14), (PLACE, 1.14), (BUMP, 1.1), (CATHIT, 1.08), (LEAP0 + .2, 1.04), (LAND, .98), (LAP, .96), (STILL - .4, 1.04),
        (STILL + .8, 1.06), (PLUCK, .98), (CATCH, 1.04), (PUT + .2, 1.1), (COL + .4, 1.04), (COL + 1.4, 1.06), (T, 1.08)]
HITS = ((BUMP, .2), (CATHIT, .15), (LAND, .15), (COL + .3, .35), (HEADB, .15))
ZOOM = .84
def camera(t):
    z = spline(t, CAMZ) * ZOOM; q = sum(a * math.exp(-(t - t0) * 7) for t0, a in HITS if t >= t0); z *= 1 + .014 * q; y = -540 / z
    cx = clamp(spline(t, CAMX) + 5 * math.sin(t * .7), X0 + 545 / z, X1 - 545 / z)
    return Cam(cx, y, z, 3 * q * math.sin(t * 53), 3 * q * math.sin(t * 44 + 1))

# ============================================================ live parts of the set
def window_snow(c, t):
    x, y, ww, wh = WIN; c.save(); c.rectangle(x, y, ww, wh); c.clip()
    for k in range(18): r = random.Random(k + 7); px = x + (r.uniform(0, ww) + 25 * math.sin(t * .8 + k)) % ww; py = y + (r.uniform(0, wh) + t * (40 + 30 * r.random())) % wh; ell(c, px, py, 5, 5); fill(c, (1, 1, 1), .95)
    c.restore()
def fire(c, t):
    for k in range(5):
        x = -1590 + 38 * k; hgt = 120 + 40 * math.sin(t * 5 + k * 1.7) + 20 * math.sin(t * 9.3 + k)
        smooth(c, [(x - 28, -48), (x - 14, -48 - hgt * .6), (x + 6 * math.sin(t * 6 + k), -48 - hgt), (x + 18, -48 - hgt * .5), (x + 28, -48)], k=.6); fill(c, ('orange', 'yellow')[k % 2], .95)
def fx(c, t):
    def rays(t0, x, y, r0, r1, n=9, cl='yellow', d=.32, a0=-2.9, a1=-.24):
        u = (t - t0) / d
        if 0 < u < 1:
            for k in range(n): a = lerp(a0, a1, k / (n - 1)); p0 = lerp(r0, r1, ease(u)); p1 = lerp(r0, r1, ease(min(1, u * 1.7))) + 10; [ln(c, [(x + p0 * math.cos(a), y + p0 * math.sin(a)), (x + p1 * math.cos(a), y + p1 * math.sin(a))], w * (1 - u * .6), q) for w, q in ((15, 'ink'), (8, cl))]
    def dust(t0, x, y, n=8, s=1, d=.55, cl='paper'):
        u = (t - t0) / d
        if 0 < u < 1:
            for k in range(n): r = random.Random(k + int(t0 * 10)); a = -math.pi * r.random(); q = 110 * s * (1 - (1 - u) ** 2) * r.uniform(.5, 1.2); R = 26 * s * r.uniform(.5, 1) * (1 - u); ell(c, x + q * 1.6 * math.cos(a), y + q * .5 * math.sin(a), R + 3, R + 3); fill(c, 'ink', .6 * (1 - u)); ell(c, x + q * 1.6 * math.cos(a), y + q * .5 * math.sin(a), R, R); fill(c, cl, .9)
    d = dhead(t); k = khead(t); tp = tower_top(t)
    rays(FLICK, -BW / 2 - 10, TT - BH * 1.5, 50, 110, 7, 'paper', .3, 2.4, 3.9); rays(PULL1, -170, TT - BH * 7.5 - 60, 60, 120, 7)
    rays(BUMP, -560, -300, 80, 150, 9, 'paper'); rays(CATHIT, CATX, -120, 80, 150, 9); rays(STILL + .1, tp[0], tp[1] - 40, 90, 150, 9, 'yellow', .45)
    rays(PUT, tp[0], tp[1] - 40, 70, 140, 11, 'yellow', .5, -3.1, 0); rays(HEADB, d[0], d[1] - 110, 60, 120, 7)
    if W3 < t < BLOW + .1:                                                 # sweat drops
        for j in range(2): u = ((t - W3) * 1.6 + j * .5) % 1; ell(c, d[0] - 70 + 150 * j, d[1] - 40 + 60 * u, 9, 13); fill(c, mix('teal', 'paper', .4), 1 - u); stroke(c, 3, 'ink', 1 - u)
    if BLOW < t < BLOW + .75:                                              # the breath that saves it
        u = (t - BLOW) / .75
        for j in range(3): x0 = d[0] + 60 + 60 * u + 20 * j; ln(c, [(x0, d[1] + 20 - 26 * j + 14), (x0 + 70, d[1] + 10 - 26 * j + 14)], 6, 'paper', .9 * (1 - u))
    if PHEW < t < COL + .4:                                                # ...and the one that doesn't
        u = (t - PHEW) / (COL + .4 - PHEW)
        for j in range(3): x0 = d[0] + 60 + 120 * u + 20 * j; ln(c, [(x0, d[1] + 10 - 26 * j + 14), (x0 + 80, d[1] - 26 * j + 14)], 6, 'paper', .9 * (1 - u))
    if LAND < t < SKID1 + .1:                                              # skid lines
        cp = cat_pos(t)
        for j in range(3): ln(c, [(cp[0] - 160 - 40 * j, cp[1] - 30 - 22 * j), (cp[0] - 90 - 20 * j, cp[1] - 30 - 22 * j)], 6, 'ink', .5)
    if LAND + .2 < t < LAND + 2.0:                                         # wobble lines on the tower
        a = theta(t)
        if abs(a) > .02:
            for e in (-1, 1): ln(c, [(tp[0] + e * 120, tp[1] + 40), (tp[0] + e * 150, tp[1] + 80)], 6, 'ink', .6)
    dust(LAND, -120, TT, 6, .5); dust(LAP, *lap(t), 6, .5); dust(COL + .7, 330, 0, 10, .8); dust(COL + .5, 100, TT, 6, .5)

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
    lay(lambda c: fire(c, t), -1660, -260, -1400, -30, rim=0, shade=0); glow(out, cam, -1510, -120, 260, 'orange', .22 + .05 * math.sin(t * 6))
    lay(lambda c: draw_tree(c, t), TREE - 300, -1100, TREE + 300, 10, **prop)
    for j in range(10):
        on = .5 + .5 * math.sin(t * 2.4 + j * 2.1); x_, y_ = tree_pt(TREE + (j % 5 - 2) * 85 * (1 - j / 14), -160 - 72 * j, t); glow(out, cam, x_, y_, 34, ('yellow', 'orange', 'paper')[j % 3], .1 + .25 * on)
    glow(out, cam, 900, -820, 220, 'yellow', .22)
    st = star_state(t)
    if st[0] == 'tree': glow(out, cam, st[1], st[2], 150, 'yellow', .22 + .05 * math.sin(t * 4)); lay(lambda c: star(c, st[1], st[2], st[3]), st[1] - 80, st[2] - 80, st[1] + 80, st[2] + 80, **prop)
    # ---- Mom in the armchair (+ the cat in her lap)
    mp, mf = mom_p(t); mh = mom_hold(t)
    lay(lambda c: draw_char(c, MOM, mp, CHAIR, MOMY, mf, lag(MOM, mom_p, mom_x, t, MY), hold=mh or None), CHAIR - 420, -950, CHAIR + 420, 140, **prop)
    lay(armchair_front, CHAIR - 260, -380, CHAIR + 260, 0, **prop)
    cp = cat_pos(t)
    # ---- the cat by the fire (and in the air, on the table, in the lap)
    def cat_layer(c):
        cat(c, cp[0], cp[1], cp[2], t, cp[3])
        if st[0] == 'cat': star(c, st[1], st[2], st[3], .8)
    if cp[2] == 'sleep': soft_shadow(out, cam, cp[0], 4, 90, 14, .3)
    # ---- the tower + the blocks (on the table)
    lay(lambda c: (draw_tower(c, t), loose_blocks(c, t)), -420, -900, 760, 40, **prop)
    if st[0] in ('top',): glow(out, cam, st[1], st[2], 120, 'yellow', .25)
    # ---- Dad
    dp_, df = dad_p(t); dh = dad_hold(t); dx = dad_x(t)
    STARW[0] = t * 6
    def dad_layer(c): draw_char(c, DAD, dp_, dx, 0, df, lag(DAD, dad_p, dad_x, t), hat=star_hat if st[0] == 'head' else None, hold=dh or None, back=YES - .1 < t < BUMP + .2)
    soft_shadow(out, cam, dx, 6, 110, 22, .3); lay(dad_layer, dx - 460, -1000, dx + 520, 140, **prop)
    # ---- the kid
    kp, kf_ = kid_p(t); kx = kid_x(t); kh = kid_hold(t)
    soft_shadow(out, cam, kx + 10, 6, 80, 18, .35); lay(lambda c: draw_char(c, KID, kp, kx, 0, kf_, lag(KID, kid_p, kid_x, t), hold=kh or None), kx - 400, -800, kx + 420, 140, **prop)
    lay(cat_layer, cp[0] - 260, cp[1] - 330, cp[0] + 260, cp[1] + 60, **prop)
    if st[0] in ('fly', 'hand'): lay(lambda c: star(c, st[1], st[2], st[3], .85), st[1] - 80, st[2] - 80, st[1] + 80, st[2] + 80, **prop)
    L = Layer(cam, cam.cx - 700, cam.cy - 1100, cam.cx + 700, cam.cy + 1100); fx(L.c, t); L.paint(out, rim=0, shade=0)
    return np.clip(out, 0, 255)

# ============================================================ comic words
def comic_words(c, t):
    cam = camera(t); hf = dict(KID=(khead, KID), MOM=(mhead, MOM), DAD=(dhead, DAD))
    for a, b, s in TAGS:
        if a <= t < b: tag(c, s, (t - a) * SLOW, (b - a) * SLOW)
    for a, b, s, who, rot, size in SFXW:
        if a <= t < b:
            if who == 'flick': x, y = cam.px(-260, -420)
            elif who == 'blow': d = dhead(t); x, y = cam.px(d[0] + 200, d[1] - 160)
            elif who == 'bump': x, y = cam.px(-860, -520)
            elif who == 'cat': x, y = cam.px(CATX + 160, -420)
            else: x, y = cam.px(420, -640)
            sfx_word(c, x, y, s, (t - a) * SLOW, (b - a) * SLOW, rot, size)
    for who, a, b, s, shout in BUBBLES:
        if a <= t < b:
            f, ch = hf[who]; h = f(t); up = ch['R'] * (1.25 if who != 'DAD' or t < HEADB else 1.9); x, y = cam.px(h[0], h[1] - up); bubble(c, x, y, s, (t - a) * SLOW, (b - a) * SLOW, shout)
VIG = None; GR = None
def blur_amt(t): return 5 if (FLICK < t < FLICK + .4 or LEAP0 < t < LAP or STAR0 < t < CATHIT or COL + .25 < t < COL + .9) else 1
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
    if m == 'test': [cv2.imwrite(f'out/f{float(f):05.2f}.png', render(int(round(float(f) * FPS * SLOWF)))[..., :3]) for f in sys.argv[2:]]
    elif m == 'chunk':
        p = subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgra -s 1080x1920 -r {FPS} -i - -c:v libx264 -preset veryfast -crf 17 -pix_fmt yuv420p {sys.argv[2]}'.split(), stdin=subprocess.PIPE); [p.stdin.write(render(f).tobytes()) for f in range(int(sys.argv[3]), int(sys.argv[4]))]; p.stdin.close(); p.wait()
    else:
        world(); n = 8; st = -(-N // n); jobs = [(i, i * st, min(N, (i + 1) * st)) for i in range(n)]; run = []; env = dict(os.environ, CHUNK='1', OMP_NUM_THREADS='1')
        for i, a, b in jobs:
            while sum(q.poll() is None for q in run) >= (os.cpu_count() or 2): __import__('time').sleep(.5)
            run.append(subprocess.Popen([sys.executable, __file__, 'chunk', f'out/_c{i}.mp4', str(a), str(b)], env=env))
        assert all(q.wait() == 0 for q in run); open('out/_c.txt', 'w').writelines(f"file '_c{i}.mp4'\n" for i in range(n)); subprocess.run('ffmpeg -v error -y -f concat -safe 0 -i out/_c.txt -c copy out/_silent_tower.mp4'.split(), check=True)
