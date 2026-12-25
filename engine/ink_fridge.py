"""INK 3: "It ALL fits." (leftovers). Christmas night, 9 PM, the kitchen. Mom is cramming the leftovers into the fridge.
Dad, holding the pie: "It won't fit." Mom: "It ALL fits." - SQUISH, the turkey goes in. The pie goes in sideways. She slams the door,
it bounces back open - THUD, a hip bump shuts it. "See?" Dad fetches a big wobbly dessert from the counter: "...one more?" She opens
it, crams it in, the door won't close - she pushes the door, Dad pushes HER, CLICK: shut, the door bulging, a drumstick poking out.
"NOBODY. Opens. It." They flop on the couch. Quiet. The kid wanders in: "Can I get milk?" Dad: "NOOO!!" - the kid pulls the door:
CRAAASH - the turkey slides all the way across the kitchen to Dad's feet, the pie rolls away like a wheel, oranges roll everywhere,
the boxes tumble, and the wobbly dessert flies up and lands on the kid's head - SPLOOT. Deadpan, the kid takes the milk out of the
door and closes it with one finger: it shuts easily. Mom: "See? It ALL fits." Dad, looking at the turkey at his feet: "Midnight snack?"
One take. Living room: tree (-1250) | window | couch (-820..-200) | arch (-180) | kitchen: counter + window + stove (-130..560) | fridge (620..920) | pantry wall.
Floor y = 0, wall seam y = -80. Rig + light: ink3.py. Comic words: ink_stayup.py."""
import sys, subprocess, os
from ink3 import *
from ink_stayup import bubble, sfx_word, tag
from ink_forgot import box, rect, ln, vgrad, star5_
from ink_cloth import turkey, pie
FPS = 30; T = 26.4; SLOWF = 1.3; N = int(T * SLOWF * FPS); SEAM = -80; TOP = -1700; X0, X1 = -1400, 1350; SC = 1.25
ARCH = -180; COUCH = (-830, -200); HL = 620; FR = (620, 920); FTOP = -735; CTOP = -400; DESS0 = 160; LWIN = (-1060, -1250, 320, 560); KWIN = (40, -1180, 300, 420); TREE = -1280
SHOVE0, SHOVE1, PIEH, PIEIN, CLOSE1, HIP, SEE, DW0, DPICK, ONE, OPEN2, JIN, PUSH, DPUSH, SHUT, NOBODY, WALK0, KID0, SIT, MILKQ, NOOO, UP, KIDF, OPENK, CRASH, ARRIVE, JELLO, KSTEP, MILK, KCLOSE, SEE2, SIP, SNACK = \
    1.0, 2.15, 3.3, 3.75, 4.9, 5.9, 6.15, 6.7, 7.9, 9.4, 10.2, 10.95, 11.7, 12.2, 12.85, 13.3, 15.0, 15.9, 17.4, 18.2, 19.8, 20.0, 20.1, 20.35, 20.45, 21.5, 21.6, 22.0, 22.7, 23.0, 23.4, 24.0, 25.0
BUBBLES = [('DAD', -.3, 1.45, "It won't fit.", 0), ('MOM', 1.6, 3.2, 'It ALL fits.', 1), ('MOM', SEE, SEE + 1.5, 'See?', 0), ('DAD', ONE, ONE + 1.5, '...one more?', 0),
           ('MOM', NOBODY, NOBODY + 1.6, 'NOBODY. Opens. It.', 1), ('KID', MILKQ, MILKQ + 1.5, 'Can I get milk?', 0), ('DAD', NOOO, NOOO + 1.5, 'NOOO!!', 1),
           ('MOM', SEE2, SEE2 + 1.6, 'See? It ALL fits.', 0), ('DAD', SNACK, T + 2, 'Midnight snack?', 0)]
SFXW = [(SHOVE1 - .2, SHOVE1 + .6, 'SQUISH!', 'fridge', -.1, 92), (HIP, HIP + .7, 'THUD!', 'hip', .1, 90), (CRASH, CRASH + 1.0, 'CRAAASH!!', 'crash', -.08, 110), (JELLO, JELLO + .8, 'SPLOOT!', 'kidtop', .1, 96)]
TAGS = [(-.3, 2.6, 'DEC 25, 9 PM')]
SLOW = .5
BUBBLES2 = BUBBLES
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
    """keyframes with a full ease on every leg"""
    if t <= ks[0][0]: return ks[0][1]
    for (a, u), (b, v) in zip(ks, ks[1:]):
        if t < b: return lerp(u, v, ease((t - a) / (b - a)))
    return ks[-1][1]
CREAM = (1, .99, .94); WHITE = mix('paper', (1, 1, 1), .55); WOOD = mix(mix('brick', 'orange', .35), 'ink', .18)

# ============================================================ props
def jello(c, x, y, s=1., wob=0., plate=True):
    """the big wobbly dessert: three tiers on a plate, (x, y) = bottom middle"""
    c.save(); c.translate(x, y); c.scale(s * (1 + .1 * wob), s * (1 - .08 * wob))
    if plate: ell(c, 0, -6, 112, 18); fill(c, 'ink'); ell(c, 0, -9, 104, 12); fill(c, WHITE)
    sk = lambda k: .14 * wob * k
    for k, (w0, w1, h0, h1, cl) in enumerate(((92, 80, -10, -62, mix('orange', 'brick', .25)), (74, 60, -60, -108, mix('yellow', 'orange', .45)), (56, 30, -106, -150, mix('orange', 'brick', .1)))):
        P = [(-w0, h0), (-w1 + sk(k) * 60, h1), (w1 + sk(k) * 60, h1), (w0, h0)]; inked(c, P, cl, 6, k=.45)
        ln(c, [(-w0 * .7 + sk(k) * 30, (h0 + h1) / 2 - 4), (-w0 * .5 + sk(k) * 30, h1 + 10)], 6, (1, 1, 1), .5)
    ell(c, sk(2) * 60, -158, 16, 13); fill(c, 'ink'); ell(c, sk(2) * 60, -160, 12, 10); fill(c, 'brick'); ell(c, sk(2) * 60 - 4, -164, 4, 3); fill(c, (1, 1, 1), .7)
    c.restore()
def jello_hat(c, R):
    """the dessert sitting on the kid's head (head space)"""
    w = HATW[0]; c.save(); c.translate(0, -.72 * R); c.rotate(.12 * w); jello(c, 0, 18, .82, w, plate=False)
    for k in range(3): ell(c, -.7 * R + .7 * R * k, 26 + 10 * (k % 2), 12, 18 + 6 * k); fill(c, mix('orange', 'brick', .25), .85)    # drips
    c.restore()
HATW = [0.]
def orange_(c, x, y, a=0.):
    ell(c, x, y - 30, 33, 33); fill(c, 'ink'); ell(c, x, y - 30, 28, 28); fill(c, 'orange'); ln(c, [(x + 16 * math.cos(a), y - 30 + 16 * math.sin(a)), (x + 20 * math.cos(a + .5), y - 30 + 20 * math.sin(a + .5))], 5, 'brick', .7)
    ell(c, x - 9, y - 40, 9, 6); fill(c, (1, 1, 1), .45); c.save(); c.translate(x + 22 * math.cos(a - 1.57), y - 30 + 22 * math.sin(a - 1.57)); c.rotate(a); ell(c, 6, 0, 10, 5); fill(c, 'teal'); c.restore()
def tub(c, x, y, a=0., cl='teal', w=110, h=70):
    """leftover box with a coloured lid, (x, y) = bottom middle"""
    c.save(); c.translate(x, y - h / 2); c.rotate(a); inked(c, [(-w / 2, -h / 2 + 10), (w / 2, -h / 2 + 10), (w / 2 - 8, h / 2), (-w / 2 + 8, h / 2)], mix(WHITE, 'yellow', .15), 5, hard=True)
    rect(c, -w / 2 + 10, -h / 2 + 22, w - 20, h - 30, mix('orange', 'paper', .35), .7); box(c, -w / 2 - 6, -h / 2 - 4, w + 12, 18, cl, 5); c.restore()
def cbox(c, x, y, a=0.):
    """casserole dish"""
    c.save(); c.translate(x, y - 40); c.rotate(a); inked(c, [(-80, -30), (80, -30), (70, 40), (-70, 40)], 'brick', 6, hard=True); rect(c, -70, -24, 140, 16, mix('yellow', 'orange', .4)); ln(c, [(-92, -20), (-80, -20)], 9); ln(c, [(92, -20), (80, -20)], 9); c.restore()
def milk(c, x, y, a=0., s=1.):
    """gable-top milk carton, (x, y) = bottom middle"""
    c.save(); c.translate(x, y); c.rotate(a); c.scale(s, s); inked(c, [(-28, 0), (28, 0), (28, -92), (0, -116), (-28, -92)], WHITE, 5, hard=True); rect(c, -24, -70, 48, 38, 'teal')
    smooth(c, [(0, -64), (-10, -46), (0, -38), (10, -46)], k=.6); fill(c, WHITE); ln(c, [(-28, -92), (28, -92)], 4); ln(c, [(-8, -118), (8, -118)], 6); c.restore()
def drumstick(c, x, y, a):
    c.save(); c.translate(x, y); c.rotate(a); inked(c, [(0, -14), (60, -26), (84, -10), (60, 14), (0, 10)], mix(mix('orange', 'brick', .45), 'yellow', .18), 6, k=.5)
    box(c, -26, -8, 28, 14, 'paper', 4); ell(c, -30, -8, 8, 8); fill(c, 'paper'); stroke(c, 4); ell(c, -30, 6, 8, 8); fill(c, 'paper'); stroke(c, 4); c.restore()

# ============================================================ the painted world (static)
def tree_body(c, x):
    for m in range(4):
        b = -40 - 165 * m; q = 250 - 52 * m; P = [(x - q, b), (x - q * .6, b - 80), (x - q * .22, b - 240), (x, b - 290), (x + q * .22, b - 240), (x + q * .6, b - 80), (x + q, b)]; inked(c, P, mix('teal', 'ink', .22 + .07 * m), 8, k=.5)
    for k, (u, y) in enumerate(((-150, -120), (120, -170), (-60, -330), (110, -400), (-100, -540), (50, -580), (-20, -740), (80, -300), (-160, -260))):
        ell(c, x + u, y, 20, 20); fill(c, 'ink'); ell(c, x + u, y, 15, 15); fill(c, ('orange', 'yellow', 'brick')[k % 3])
    star5_(c, x, -790, 60, 'ink'); star5_(c, x, -790, 48, 'yellow'); box(c, x - 46, -50, 92, 50, 'brick', 6)
def couch_back(c):
    a, b = COUCH; cl = mix('orange', 'brick', .3)
    inked(c, [(a + 30, -170), (a + 40, -470), (a + 80, -500), (b - 80, -500), (b - 40, -470), (b - 30, -170)], cl, 8, k=.3)
    for k in range(3): x_ = a + 70 + (b - a - 140) * k / 3; inked(c, [(x_ + 6, -200), (x_ + 10, -440), (x_ + (b - a - 140) / 3 - 10, -440), (x_ + (b - a - 140) / 3 - 6, -200)], mix(cl, 'paper', .12), 5, k=.35)
    box(c, a + 150, -400, 110, 90, 'teal', 5); [star5_(c, a + 205, -355, 20, 'yellow')]; box(c, b - 260, -410, 100, 100, 'yellow', 5)
def couch_front(c):
    a, b = COUCH; cl = mix('orange', 'brick', .3)
    inked(c, [(a + 20, -230), (b - 20, -230), (b - 20, -60), (a + 20, -60)], mix(cl, 'paper', .08), 8, hard=True)
    ln(c, [(a + 60, -200), (b - 60, -200)], 5, 'paper', .5)
    for e, x_ in ((-1, a), (1, b)): inked(c, [(x_ - 50, -330), (x_ + 50, -330), (x_ + 54, -50), (x_ - 54, -50)], mix(cl, 'ink', .1), 8, k=.25); ell(c, x_, -330, 54, 22); fill(c, mix(cl, 'paper', .1)); stroke(c, 6)
    for x_ in (a + 10, b - 10): ln(c, [(x_, -50), (x_, -14)], 14)
def fridge_body(c):
    a, b = FR
    inked(c, [(a - 18, FTOP - 20), (b + 18, FTOP - 20), (b + 18, -40), (a - 18, -40)], mix(WHITE, 'teal', .1), 8, hard=True)
    vgrad(c, a + 10, FTOP + 10, b - a - 20, -FTOP - 60, mix(mix('teal', 'paper', .75), (1, 1, 1), .5), mix(mix('teal', 'paper', .6), (1, 1, 1), .3))
    for y in (-200, -385, -560): ln(c, [(a + 10, y), (b - 10, y)], 9); ln(c, [(a + 12, y - 3), (b - 12, y - 3)], 4, (1, 1, 1), .8)
    ln(c, [(a + 10, -60), (b - 10, -60)], 7); box(c, a + 10, -60, b - a - 20, 20, mix('teal', 'paper', .5), 4)
    ell(c, b - 60, FTOP + 50, 10, 10); fill(c, 'yellow', .9)                                     # the little light
    box(c, b - 70, -578, 46, 18, 'yellow', 4)                                                   # one lonely jar lid on the top shelf
    inked(c, [(b - 66, -560), (b - 28, -560), (b - 30, -510), (b - 64, -510)], 'brick', 5, hard=True)
def paint_world():
    w, h = int((X1 - X0) * SC), int((620 - TOP + 60) * SC); s = cairo.ImageSurface(cairo.FORMAT_RGB24, w, h); c = cairo.Context(s); c.scale(SC, SC); c.translate(-X0, -(TOP - 60))
    # ---- living room: soft yellow wall with cream stripes, teal wainscot, window, garland, lamp
    vgrad(c, X0, TOP - 60, ARCH - X0, SEAM - TOP + 60, mix(mix('yellow', 'paper', .72), (1, 1, 1), .25), mix(mix('yellow', 'paper', .62), 'orange', .06))
    for x in range(X0 + 40, ARCH, 110): rect(c, x, TOP - 60, 36, SEAM - TOP + 60, 'paper', .45)
    rect(c, X0, -420, ARCH - X0, 340, mix('teal', 'paper', .45)); ln(c, [(X0, -420), (ARCH, -420)], 12); ln(c, [(X0, -424), (ARCH, -424)], 6, 'yellow')
    for x in range(X0 + 30, ARCH - 60, 160): box(c, x, -390, 130, 270, mix('teal', 'paper', .35), 4)
    x, y, ww, wh = LWIN; box(c, x - 26, y - 26, ww + 52, wh + 52, 'paper', 8); vgrad(c, x, y, ww, wh, mix(mix('teal', 'paper', .35), 'yellow', .12), mix(mix('teal', 'paper', .5), 'orange', .12))
    c.save(); c.rectangle(x, y, ww, wh); c.clip(); smooth(c, [(x - 60, y + wh + 20), (x + 80, y + wh - 140), (x + 240, y + wh - 100), (x + ww + 60, y + wh + 20)], k=.6); fill(c, (.97, .98, 1))
    for px_, q in ((x + 60, 120), (x + 240, 90)): [(poly(c, [(px_ - q * (.42 - .1 * m), y + wh - 90 - q * .55 * m), (px_, y + wh - 90 - q * (.55 * m + .85)), (px_ + q * (.42 - .1 * m), y + wh - 90 - q * .55 * m)]), fill(c, mix('teal', 'ink', .3))) for m in range(3)]
    ell(c, x + 230, y + 110, 34, 34); fill(c, (1, 1, .95)); c.restore()
    ln(c, [(x + ww / 2, y), (x + ww / 2, y + wh)], 12); ln(c, [(x + ww / 2, y), (x + ww / 2, y + wh)], 6, 'paper'); ln(c, [(x, y + wh * .45), (x + ww, y + wh * .45)], 12); ln(c, [(x, y + wh * .45), (x + ww, y + wh * .45)], 6, 'paper')
    box(c, x - 46, y + wh + 14, ww + 92, 26, 'paper', 7)
    c.new_path(); [c.line_to(X0 + 20 * i, -1480 + 50 * math.sin(i * math.pi / 12) ** 2) for i in range(int((ARCH - X0) / 20) + 1)]; stroke(c, 16, mix('teal', 'ink', .3))
    for i in range(0, int((ARCH - X0) / 20) + 1, 6): x_ = X0 + 20 * i; yy = -1480 + 50 * math.sin(i * math.pi / 12) ** 2 + 16; ell(c, x_, yy, 10, 12); fill(c, 'ink'); ell(c, x_, yy, 7, 9); fill(c, ('yellow', 'orange', 'paper')[i // 6 % 3])
    for k, (px, py, pw, ph, cl) in enumerate(((-560, -980, 150, 120, 'teal'), (-360, -1040, 110, 140, 'orange'))):
        box(c, px - pw / 2 - 14, py - ph / 2 - 14, pw + 28, ph + 28, 'paper', 6); rect(c, px - pw / 2, py - ph / 2, pw, ph, mix(cl, 'paper', .3))
        if k == 0: smooth(c, [(px - 60, py + 50), (px - 10, py - 20), (px + 40, py + 10), (px + 60, py + 50)], k=.5); fill(c, 'paper')
        else: star5_(c, px, py, 30, 'brick')
    # floor lamp by the couch
    ln(c, [(-900, -20), (-900, -720)], 10); box(c, -950, -24, 100, 24, 'ink', 4); inked(c, [(-980, -720), (-820, -720), (-850, -840), (-950, -840)], 'yellow', 7, hard=True)
    tree_body(c, TREE); couch_back(c)
    # ---- the arch
    box(c, ARCH - 30, TOP - 60, 60, SEAM - TOP + 60, mix('orange', 'paper', .45), 7)
    # ---- kitchen: mint wall, cream tile splashback, counter, window over the sink, stove + hood, upper cabinets
    vgrad(c, ARCH + 30, TOP - 60, X1 - ARCH - 30, SEAM - TOP + 60, mix(mix('teal', 'paper', .74), (1, 1, 1), .25), mix(mix('teal', 'paper', .66), 'yellow', .05))
    a_, b_ = -130, 570
    for j in range(7):
        for i in range(int((b_ - a_) / 50)): box(c, a_ + 50 * i + 25 * (j % 2) * 0, CTOP - 60 - 50 * (j + 1), 50, 50, mix(WHITE, 'yellow', .12 if (i + j) % 2 else 0), 2)
    for x_ in (-130, 360): box(c, x_, -1180, 210 if x_ > 0 else 160, 300, mix('yellow', 'paper', .35), 7); box(c, x_ + 14, -1162, (210 if x_ > 0 else 160) - 28, 264, mix('yellow', 'paper', .45), 4); ell(c, x_ + (180 if x_ > 0 else 140), -900, 8, 8); fill(c, 'ink')
    x, y, ww, wh = KWIN; box(c, x - 22, y - 22, ww + 44, wh + 44, 'paper', 8); vgrad(c, x, y, ww, wh, mix(mix('teal', 'paper', .35), 'yellow', .12), mix(mix('teal', 'paper', .5), 'orange', .14))
    c.save(); c.rectangle(x, y, ww, wh); c.clip(); smooth(c, [(x - 40, y + wh + 20), (x + 100, y + wh - 120), (x + 260, y + wh - 80), (x + ww + 40, y + wh + 20)], k=.6); fill(c, (.97, .98, 1))
    box(c, x + 150, y + wh - 170, 90, 70, mix('brick', 'paper', .3), 5); poly(c, [(x + 138, y + wh - 170), (x + 195, y + wh - 225), (x + 252, y + wh - 170)]); fill(c, (.97, .98, 1)); stroke(c, 5); box(c, x + 180, y + wh - 150, 30, 26, 'yellow', 4)
    ell(c, x + 70, y + 90, 30, 30); fill(c, (1, 1, .95)); c.restore()
    ln(c, [(x + ww / 2, y), (x + ww / 2, y + wh)], 10); ln(c, [(x + ww / 2, y), (x + ww / 2, y + wh)], 5, 'paper'); box(c, x - 40, y + wh + 12, ww + 80, 24, 'paper', 6)
    for k in range(3): box(c, x + 40 + 90 * k, y + wh - 10 - 40, 40, 40, ('brick', 'teal', 'orange')[k], 4); smooth(c, [(x + 60 + 90 * k, y + wh - 50), (x + 40 + 90 * k + 10, y + wh - 110), (x + 70 + 90 * k, y + wh - 90)], k=.5); fill(c, mix('teal', 'ink', .2))
    # hood over the stove
    inked(c, [(390, -1000), (530, -1000), (580, -820), (340, -820)], mix(WHITE, 'teal', .15), 7, hard=True); rect(c, 340, -836, 240, 14, 'ink', .3)
    # counter + cabinets
    box(c, a_ - 10, CTOP, b_ - a_ + 20, 26, mix(WOOD, 'paper', .2), 7); box(c, a_, CTOP + 26, b_ - a_, SEAM - CTOP - 26, mix('teal', 'paper', .35), 7)
    for i in range(5): box(c, a_ + 14 + 138 * i, CTOP + 46, 124, SEAM - CTOP - 66, mix('teal', 'paper', .45), 4); ell(c, a_ + 120 + 138 * i, CTOP + 80, 7, 7); fill(c, 'yellow')
    box(c, 360, CTOP - 26, 200, 26, mix('ink', 'navy', .3), 5); [ell(c, 410 + 100 * k, CTOP - 30, 34, 8) or stroke(c, 5, 'paper', .5) for k in range(2)]
    box(c, 360, CTOP + 30, 200, 210, mix(WHITE, 'teal', .1), 6); box(c, 380, CTOP + 70, 160, 120, mix('ink', 'navy', .45), 5); ln(c, [(380, CTOP + 50), (540, CTOP + 50)], 8, 'ink', .7)
    smooth(c, [(400, CTOP - 26), (395, CTOP - 80), (450, CTOP - 100), (505, CTOP - 80), (500, CTOP - 26)], k=.5); fill(c, mix('teal', 'navy', .2)); stroke(c, 6)        # pot
    inked(c, [(70, CTOP), (240, CTOP), (225, CTOP - 12), (85, CTOP - 12)], mix(WHITE, 'teal', .2), 5, hard=True); ln(c, [(155, CTOP - 12), (155, CTOP - 90), (190, CTOP - 90)], 9)   # sink tap
    for k, x_ in enumerate((-60, 300)):                                                                                                                         # dirty dishes
        for j in range(3): ell(c, x_, CTOP - 10 - 14 * j, 64, 12); fill(c, 'ink'); ell(c, x_, CTOP - 12 - 14 * j, 58, 8); fill(c, WHITE)
    # fridge + magnets/drawings beside it, calendar, pantry wall
    fridge_body(c)
    box(c, 1030, -1100, 170, 210, 'paper', 6); rect(c, 1045, -1085, 140, 40, 'brick'); [box(c, 1050 + 32 * (k % 4), -1030 + 36 * (k // 4), 26, 26, 'paper', 3) for k in range(16)]; ell(c, 1050 + 32 * 3 + 13, -1030 + 36 * 3 + 13, 18, 18); stroke(c, 5, 'orange')
    ln(c, [(1260, -80), (1200, -700)], 10); ln(c, [(1260, -80), (1200, -700)], 5, mix(WOOD, 'paper', .3)); inked(c, [(1180, -700), (1222, -700), (1240, -760), (1170, -760)], 'yellow', 5, hard=True)   # broom
    # ---- floor: wood in the living room, cream + teal checker in the kitchen, round rug under the couch
    vgrad(c, X0, SEAM, ARCH - X0, 700, mix('orange', 'paper', .55), mix('orange', 'paper', .42)); ys = [SEAM + 700 * (k / 10) ** 1.5 for k in range(11)]
    for j in range(10):
        ln(c, [(X0, ys[j]), (ARCH, ys[j])], 3, 'ink', .28)
        for i in range(-1, 8): x_ = X0 + 240 * i + (j % 3) * 80 - 25 * j; ln(c, [(x_, ys[j]), (x_ - 8, ys[j + 1])], 3, 'ink', .22)
    for j in range(10):
        for i in range(-2, 22):
            xa, xb = ARCH + 80 * i + 6 * j, ARCH + 80 * (i + 1) + 6 * j; xc, xd = xa + 6, xb + 6
            if (i + j) % 2: poly(c, [(xa, ys[j]), (xb, ys[j]), (xd, ys[j + 1]), (xc, ys[j + 1])]); fill(c, mix('teal', 'paper', .55))
            else: poly(c, [(xa, ys[j]), (xb, ys[j]), (xd, ys[j + 1]), (xc, ys[j + 1])]); fill(c, mix(WHITE, 'yellow', .15))
    rect(c, ARCH - 30, SEAM, 60, 700, mix('orange', 'paper', .5)); ln(c, [(X0, SEAM), (X1, SEAM)], 8)
    ell(c, -520, 40, 420, 50); fill(c, 'ink'); ell(c, -520, 40, 406, 42); fill(c, mix('teal', 'paper', .5)); ell(c, -520, 40, 300, 28); stroke(c, 8, 'yellow', .6)
    ell(c, TREE, 4, 290, 16); fill(c, 'ink', .14); ell(c, 770, -36, 190, 12); fill(c, 'ink', .14)
    s.flush(); A = np.ndarray((h, s.get_stride() // 4, 4), np.uint8, s.get_data())[:, :w, :3].astype(np.float32)
    # ---- light: high soft base, the lamp + tree in the living room, the kitchen ceiling light, the windows
    k = 8; gx, gy = np.meshgrid(np.arange(0, w, k) / SC + X0, np.arange(0, h, k) / SC + TOP - 60); L = np.zeros(gx.shape + (3,), np.float32); L[:] = (1.0, .99, .98)
    def pool(x, y, rx, ry, a, cl): d = np.hypot((gx - x) / rx, (gy - y) / ry); L[:] = L + (np.exp(-d * d * 1.6) * a)[..., None] * np.array(cl[::-1], np.float32)
    pool(-900, -700, 450, 600, .14, (1, .85, .55)); pool(TREE, -420, 330, 480, .12, (1, .85, .5)); pool(400, -900, 800, 800, .1, (1, .95, .8)); pool(KWIN[0] + 150, -950, 300, 350, .06, (.85, .95, 1)); pool(LWIN[0] + 160, -950, 330, 420, .06, (.85, .95, 1))
    L *= (1 - .08 * np.clip((-1250 - gy) / 450, 0, 1))[..., None]; L *= (1 - .14 * np.exp(-((gy - SEAM) / 30) ** 2))[..., None]
    n = np.random.default_rng(3).normal(0, 1, (h // 3 + 2, w // 3 + 2)).astype(np.float32); n = cv2.resize(cv2.GaussianBlur(n, (0, 0), 1.2), (w, h)) * 6
    A = A * cv2.resize(cv2.GaussianBlur(L, (0, 0), 3), (w, h), interpolation=cv2.INTER_CUBIC) + n[..., None]
    return np.clip(A, 0, 255).astype(np.uint8)
def world():
    f = 'out/world_fridge.npy'
    if not os.path.exists(f) or os.path.getmtime(f) < os.path.getmtime(__file__) and not os.environ.get('CHUNK'): np.save(f, paint_world())
    return np.load(f, mmap_mode='r')

# ============================================================ where everybody is
def kid_x(t): return glide(t, [(0, -1500), (KID0, -1350), (KIDF, 770), (KSTEP, 770), (KSTEP + .55, 470), (T, 470)])
def dad_x(t): return glide(t, [(0, 330), (DW0, 330), (7.7, 175), (DPICK + .35, 175), (9.3, 380), (10.45, 380), (10.7, 430), (11.0, 380), (DPUSH, 380), (DPUSH + .25, 570), (SHUT + .3, 580), (SHUT + .6, 400), (WALK0 + .2, 400), (SIT - .1, -620), (UP, -620), (ARRIVE, 0), (T, 0)])
def mom_x(t): return glide(t, [(0, 540), (HIP - .15, 540), (HIP, 592), (HIP + .35, 540), (OPEN2 - .2, 540), (OPEN2 + .1, 700), (OPEN2 + .3, 700), (10.75, 560), (PUSH - .15, 560), (PUSH + .1, 690), (SHUT + .3, 700), (SHUT + .6, 560), (WALK0, 560), (SIT, -400), (UP, -400), (ARRIVE, 230), (T, 230)])
def seat_y(x): return -50 * clamp((-210 - x) / 90)        # behind the couch front = sitting on it
WK, WM, WD = Walker(kid_x, T, 118), Walker(mom_x, T, MOM['cyc']), Walker(dad_x, T, DAD['cyc'])
L_, R_, F_ = dict(yaw=-.75, px=-1), dict(yaw=.75, px=1), dict(yaw=0, px=0)
MK = Track({**BASE, **R_, 'py': .3, 'open': .9, 'ms': .1, 'brow': -.3, 'bh': .2, 'lean': .12, 'mw': .3}, [
    (SHOVE1, dict(lean=0, open=1.0, ms=.75, mw=.4, brow=.4, bh=.6, py=.2), .3), (PIEH - .25, dict(**L_, py=.2, open=.95, ms=.6), .3), (PIEIN, dict(**R_, py=.4, lean=.1, ms=.2, brow=-.2), .3),
    (CLOSE1 - .1, dict(lean=.16, brow=-.4, ms=-.1), .15), (CLOSE1 + .3, dict(lean=0, open=1.35, brow=.7, bh=1, ms=-.4, mo=.25), .15), (HIP - .2, dict(open=.7, brow=-.8, bh=0, ms=-.3, mo=0), .2),
    (HIP, dict(lean=-.12, crouch=.06), .1), (HIP + .25, dict(lean=0, crouch=0), .3),
    (SEE - .05, dict(yaw=-.45, px=-1, py=.2, open=.75, ms=.85, mw=.42, brow=.5, bh=.6, lx=-100, ly=130, rx=100, ry=130, lg=.3, rg=.3), .3),
    (ONE + .2, dict(open=1.25, ms=-.2, brow=.6, bh=.9, lx=-70, ly=80, rx=70, ry=80, lg=.55, rg=.55), .3), (ONE + .9, dict(open=.75, ms=-.25, brow=-.7, bh=0), .3),
    (OPEN2 - .2, dict(**R_, py=.3), .3), (PUSH, dict(lean=.3, crouch=.08, sq=-.03, brow=-.9, ms=-.55, open=.55), .2), (SHUT, dict(lean=.04, crouch=0, sq=0, open=1.05, ms=.7, brow=.4, bh=.5), .25),
    (NOBODY - .1, dict(**F_, py=.1, open=.6, brow=-.95, bh=0, ms=-.45, mw=.3, rx=70, ry=-190, rg=.15), .2), (NOBODY + 1.4, dict(rx=70, ry=80, rg=.55, ms=.3, brow=-.2, open=.85), .3),
    (WALK0, dict(**L_, py=.2, open=.85, ms=.65, brow=.2, bh=.3), .3), (SIT, dict(**F_, py=.3, crouch=.2, lean=-.12, open=.45, ms=.8, mw=.4, brow=.1, lx=-110, ly=50, rx=110, ry=50), .3),
    (MILKQ + .3, dict(yaw=.45, px=1, py=.2, open=.85, brow=.2), .35), (NOOO - .3, dict(open=1.45, brow=.95, bh=1, ms=-.55, mo=.35), .12),
    (UP, dict(**R_, crouch=0, lean=.12, lx=40, ly=-40, rx=130, ry=-60, lg=.1, rg=.1), .15), (ARRIVE, dict(lean=-.04, open=1.45, mo=.3, lx=-110, ly=-120, rx=110, ry=-130), .15),
    (JELLO + .7, dict(open=.5, ms=-.1, mw=.3, mo=0, brow=-.5, bh=0, py=.4, lean=0, lx=-60, ly=110, rx=60, ry=110, lg=.55, rg=.55), .4),
    (SEE2 - .1, dict(yaw=.4, px=1, py=.2, open=.45, ms=-.05), .35), (SNACK + .3, dict(yaw=-.5, px=-1, py=.6, open=.4, brow=-.7), .35)])
DK = Track({**BASE, **R_, 'py': .3, 'open': .85, 'ms': -.2, 'brow': -.3, 'bh': .2, 'lg': .7, 'rg': .7}, [
    (SHOVE1 + .05, dict(open=1.3, ms=-.3, mo=.2, brow=.7, bh=1), .2), (PIEH - .5, dict(open=.9, mo=0, ms=.1, brow=.1, bh=.3), .3),
    (CLOSE1 + .3, dict(open=1.25, brow=.6, bh=.9, ms=-.3), .2), (SEE, dict(yaw=.5, py=.4, open=.65, ms=.35, mw=.32, brow=-.3, bh=.1, blush=.3), .3),
    (DW0, dict(**L_, py=.3, open=.9, ms=.5, brow=.2, blush=0), .3), (DPICK - .15, dict(lean=.12, crouch=.05), .2), (DPICK + .3, dict(**R_, lean=0, crouch=0, ms=.85, mw=.42, brow=.5, bh=.7), .3),
    (ONE - .1, dict(py=-.2, open=1.0, ms=.9, mw=.44, brow=.6, bh=.9), .3), (OPEN2 + .6, dict(py=.3, open=.9, ms=.3, brow=.2), .3), (PUSH + .1, dict(open=1.2, ms=-.4, brow=.5, bh=.9), .2),
    (DPUSH, dict(lean=.34, crouch=.1, open=.55, ms=-.55, brow=-.8, bh=0, sq=-.03), .2), (SHUT, dict(lean=0, crouch=0, sq=0, open=1.05, ms=.8, mw=.42, brow=.4, bh=.6), .25),
    (NOBODY + .2, dict(yaw=.45, py=.7, open=.7, ms=.2, brow=-.1, bh=.2), .25), (NOBODY + .7, dict(py=.1), .25), (NOBODY + 1.1, dict(py=.7), .25),
    (WALK0 + .2, dict(**L_, py=.2, open=.85, ms=.6, brow=.2, bh=.3), .3), (SIT, dict(**F_, py=.2, lean=-.16, open=.3, ms=.85, mw=.44, brow=.2, lx=-70, ly=-215, rx=70, ry=-215, lg=.2, rg=.2), .3),
    (MILKQ + .5, dict(yaw=.4, px=1, open=.6, brow=-.1), .35), (NOOO - .2, dict(open=1.45, mo=.55, ms=-.4, brow=.95, bh=1, lx=-130, ly=-170, rx=130, ry=-170, lean=0), .12),
    (UP + .05, dict(**R_, lean=.15, mo=.2, lx=60, ly=-50, rx=150, ry=-70, lg=.1, rg=.1), .15), (ARRIVE, dict(lean=-.05, open=1.4, mo=.2, lx=-60, ly=40, rx=80, ry=20), .15),
    (ARRIVE + .15, dict(py=1, px=.4, open=1.2, mo=0, ms=-.3, brow=.5), .25), (JELLO + .6, dict(yaw=.6, px=1, py=.2, open=1.3, ms=-.3, brow=.8, bh=1), .25),
    (JELLO + 1.2, dict(open=.6, ms=-.15, brow=-.4, bh=.1, lx=-70, ly=80, rx=70, ry=80, lg=.7, rg=.7), .4), (SNACK - .5, dict(yaw=.3, px=.3, py=1, open=.7, ms=.1), .35),
    (SNACK, dict(yaw=.15, px=.1, py=.2, open=.8, ms=.85, mw=.4, brow=.5, bh=.6, blush=.35), .3)])
KK = Track({**BASE, **R_, 'py': .1, 'open': .65, 'ms': .3, 'brow': -.1, 'bh': .2}, [
    (MILKQ - .1, dict(yaw=.5, py=0, open=.9, ms=.55, mw=.36, brow=.2, bh=.4), .3), (KIDF - .2, dict(**R_, py=.2, open=.85), .3), (OPENK, dict(lean=-.1), .12),
    (CRASH, dict(open=1.45, brow=.95, bh=1, ms=-.4, mo=.35, lean=-.12, lx=-110, ly=-140, rx=110, ry=-150, lg=.1, rg=.1, yaw=.4, px=.5), .12),
    (JELLO, dict(sq=-.06, open=.08, mo=0, lean=0, lx=-60, ly=40, rx=70, ry=40), .1), (JELLO + .35, dict(sq=0, open=.55, ms=-.05, mw=.3, brow=-.35, bh=0, py=.1, px=0, yaw=.2), .3),
    (KSTEP, dict(**L_, py=.1), .25), (KSTEP + .5, dict(**R_, py=.1), .25), (SEE2 - .2, dict(**F_, py=.1, open=.5, ms=0, lx=-60, ly=70), .35), (SIP + 1.1, dict(ms=.45, mw=.3, open=.6), .3)])
def fin(P, who, t, W_, sw=1.0):
    ft, w, bob, sg, v = W_(t); p = dict(P); p['mo'] = max(p['mo'], talk(who, t) * .62); p['dy'] += (6 * bob - 3 * w) * (1 if who != 'KID' else .8); p['lean'] += .00012 * v * (1 - .3 * w); p['sq'] += .007 * math.sin(t * 2.3 + ord(who[0])) * (1 - w)
    if sw and p['ly'] > 45: p['lx'] += 46 * sg * sw; p['ly'] -= 10 * abs(sg) * sw
    if sw and p['ry'] > 45: p['rx'] -= 46 * sg * sw; p['ry'] -= 10 * abs(sg) * sw
    o = {'MOM': 0, 'KID': 1.3, 'DAD': 2.2}[who]; b = (t + o) % 2.9
    if b < .13 and .5 < p['open'] < 1.3: p['open'] *= abs(b / .065 - 1)
    return p, ft
def hop(t, a, b, h): return h * math.sin(math.pi * clamp((t - a) / (b - a))) if a < t < b else 0
def kid_p(t):
    p, ft = fin(KK(t), 'KID', t, WK, 1.0); h = hop(t, CRASH - .05, CRASH + .3, 40); p['dy'] -= h; p['fly'] -= h * .6; p['fry'] -= h * .6; return p, ft
def dad_p(t):
    p, ft = fin(DK(t), 'DAD', t, WD, 0 if t < WALK0 else 1); p['dy'] += 2 * math.sin(t * 1.9); h = hop(t, SIT - .2, SIT + .15, -18); p['dy'] -= h
    if NOBODY < t < NOBODY + 1.4: p['dy'] += 4 * math.sin((t - NOBODY) * 9)
    return p, ft
def mom_p(t):
    p, ft = fin(MK(t), 'MOM', t, WM, 0 if t < WALK0 else 1); h = hop(t, SIT - .2, SIT + .15, -18); p['dy'] -= h; return p, ft
def lag(ch, pf, xf, t, yf=lambda x: 0):
    a = geom(ch, pf(t)[0], xf(t), yf(xf(t)))['head']; b = geom(ch, pf(t - .07)[0], xf(t - .07), yf(xf(t - .07)))['head']; return (b[0] - a[0]) / 110, (b[1] - a[1]) / 110
def dhead(t): return geom(DAD, dad_p(t)[0], dad_x(t), seat_y(dad_x(t)))['head']
def mhead(t): return geom(MOM, mom_p(t)[0], mom_x(t), seat_y(mom_x(t)))['head']
def khead(t): return geom(KID, kid_p(t)[0], kid_x(t), 0)['head']
def chest(ch, p, x, y=0, out=50, down=60):
    g = geom(ch, p, x, y); s = g['sp'][6]; sg = 1 if p['yaw'] >= 0 else -1; return s[0] + out * sg, s[1] + down
def pins(out, k, nat, tgt, w):
    if w > 0: out[k] = blend(nat, tgt, w)
def reach(ch, p, x, y, tgt, mx=1.12):
    """clamp a hand target to what the arm can reach"""
    s = geom(ch, p, x, y)['sp'][7]; d = math.hypot(tgt[0] - s[0], tgt[1] - s[1]); L = ch['arm'] * mx
    return tgt if d < L else (s[0] + (tgt[0] - s[0]) * L / d, s[1] + (tgt[1] - s[1]) * L / d)

# ============================================================ the door and the leftovers
DOORK = [(0, 1), (CLOSE1, 1), (CLOSE1 + .2, 0), (CLOSE1 + .5, .55), (HIP, .55), (HIP + .1, 0), (OPEN2 + .15, 0), (OPEN2 + .5, 1), (PUSH, 1), (PUSH + .25, .32), (DPUSH + .25, .32), (SHUT, 0), (OPENK, 0), (OPENK + .14, 1.04), (OPENK + .35, .97), (OPENK + .5, 1), (KCLOSE, 1), (KCLOSE + .4, 0)]
def door_open(t):
    d = kf(t, DOORK)
    if DPUSH - .2 < t < SHUT: d += .02 * math.sin(t * 40) * (d > .05)                         # straining against the stuff inside
    if CLOSE1 + .2 < t < CLOSE1 + .5: d = .55 * math.sin(math.pi / 2 * (t - CLOSE1 - .2) / .3)
    return max(0, d)
def door_edge(t, y=-400):
    th = door_open(t) * 110 * math.pi / 180; return HL + 300 * math.cos(th), y
def bulge(t):
    """how fat the closed door is"""
    if t < HIP: return 0
    if t < OPEN2: return .35 + .3 * math.exp(-(t - HIP) * 4) * math.sin((t - HIP) * 20)
    if t < SHUT: return 0
    if t < OPENK: return 1 + .5 * math.exp(-(t - SHUT) * 3) * math.sin((t - SHUT) * 18) + .12 * math.sin(t * 2.5) ** 8 + (.25 * math.sin((t - 19.6) * 30) if 19.6 < t < OPENK else 0)
    return 0
def door(c, t):
    th = door_open(t) * 110 * math.pi / 180; fx_ = HL + 300 * math.cos(th); grow = math.sin(th); a = fx_; yt, yb = FTOP - 6 - 40 * grow, -44 + 26 * grow
    if th < 1e-3:
        b = bulge(t); w_ = 14 * b
        P = [(HL - 4, FTOP - 6), (FR[1] + 4, FTOP - 6), (FR[1] + 4 + w_ * .3, -400), (FR[1] + 4, -44), (HL - 4, -44), (HL - 4 - w_, -400)]
        inked(c, P, mix(WHITE, 'teal', .06), 7, k=.35 if b else 0)
        if b > .5: rect(c, FR[1] + 2, -620, 8, 330, 'orange', .9); drumstick(c, FR[1] + 4, -560, -.35 + .1 * math.sin(t * 3))             # stuff squeezing out of the seal
        x_ = FR[1] - 40; ln(c, [(x_, -520), (x_, -300)], 18); ln(c, [(x_, -520), (x_, -300)], 9, mix(WHITE, 'yellow', .3))
        # kid's drawings + magnets on the door
        box(c, HL + 50, -640, 110, 90, 'paper', 4); [ln(c, [(HL + 66 + 26 * k, -580), (HL + 76 + 26 * k, -610), (HL + 86 + 26 * k, -580)], 5, ('brick', 'teal', 'orange')[k]) for k in range(3)]; ell(c, HL + 105, -648, 12, 12); fill(c, 'brick'); stroke(c, 4)
        box(c, HL + 70, -250, 100, 110, 'paper', 4); smooth(c, [(HL + 90, -160), (HL + 120, -220), (HL + 150, -160)], k=.5); fill(c, 'yellow'); ell(c, HL + 120, -255, 10, 10); fill(c, 'teal'); stroke(c, 4)
        return
    if th < math.pi / 2:                                     # outer face, swinging towards us
        inked(c, [(HL, FTOP - 6), (a, yt), (a, yb), (HL, -44)], mix(WHITE, 'teal', .06), 7, hard=True); ln(c, [(a + 26 * (1 - grow) - 12, yt + 200), (a + 26 * (1 - grow) - 12, yt + 420)], 18 * (1 - .5 * grow))
    else:                                                    # inner face: shelves + the milk
        inked(c, [(HL, FTOP - 6), (a, yt), (a, yb), (HL, -44)], mix(WHITE, 'yellow', .08), 7, hard=True); wd = HL - a
        for y0 in (-540, -300, -120): ln(c, [(a + 6, y0 + (yt - FTOP) * .2), (HL - 6, y0)], 8); ln(c, [(a + 8, y0 - 30), (HL - 6, y0 - 26)], 4, 'teal', .6)
        if t < MILK: milk(c, a + wd * .45, -304, 0, .9 * min(1, wd / 90))
        ell(c, a + wd * .7, -560, 12 * min(1, wd / 90), 22); fill(c, 'yellow'); stroke(c, 4)
def stuffed(t):
    """what is inside right now: [(kind, x, y, angle)]"""
    S = [('orange', 650 + 30 * i, -64 - 4 * (i % 2), 0) for i in range(4)] + [('tub', 690, -200, -.05, 'teal'), ('tub', 690, -270, .06, 'yellow'), ('tub', 840, -200, .03, 'orange'), ('cbox', 820, -560, 0)]
    if t >= SHOVE1: S.append(('turkey', 775, -387, 0))
    if t >= PIEIN + .75: S.append(('pie', 862, -64, -1.57))
    if t >= JIN + .55: S.append(('jello', 690, -563, 0))
    return S
def draw_stuff(c, S, t, squash=1.):
    for it in S:
        k, x, y, a = it[:4]
        if k == 'orange': orange_(c, x, y, a)
        elif k == 'tub': tub(c, x, y, a, it[4])
        elif k == 'cbox': cbox(c, x, y, a)
        elif k == 'turkey': c.save(); c.translate(x, y); c.scale(.82 * squash, .9); turkey(c, 0, 0, a); c.restore()
        elif k == 'pie': c.save(); c.translate(x, y); c.scale(.8, .8); pie(c, 0, 0, a); c.restore()
        elif k == 'jello': jello(c, x, y, .72, .6 * math.sin(t * 9) * math.exp(-(t - JIN - .55) * 2))
def fridge_inside(c, t):
    if t >= OPENK + .04: return                             # avalanche: everything is out
    S = stuffed(t); fx_, _ = door_edge(t)
    c.save(); c.rectangle(HL - 30, FTOP - 60, FR[1] - HL + 70, -FTOP + 40); c.clip(); draw_stuff(c, S, t, 1 - .08 * (t > JIN + .5)); c.restore()
# ---- what the hands carry
def mom_item(t):
    """(kind, x, y, a) in Mom's hands, or None"""
    p, _ = mom_p(t); x = mom_x(t); hc = chest(MOM, p, x, 0, 90, 70)
    if t < SHOVE1:
        u = seg(t, SHOVE0, SHOVE1 - .05); tx_, ty_ = blend((hc[0] + 70, hc[1] - 10), (775, -387), u); return 'turkey', tx_, ty_, .08 * math.sin(t * 20) * (SHOVE0 < t < SHOVE1)
    if PIEH + .3 <= t < PIEIN + .75:
        u = seg(t, PIEIN, PIEIN + .7); tx_, ty_ = blend((hc[0] + 40, hc[1]), (862, -64), u); return 'pie', tx_, ty_, -1.57 * u
    if 10.75 <= t < JIN + .55:
        u = seg(t, JIN, JIN + .5); tx_, ty_ = blend((hc[0] + 30, hc[1] + 20), (690, -563), u); return 'jello', tx_, ty_, 0
    return None
def dad_item(t):
    p, _ = dad_p(t); x = dad_x(t); hc = chest(DAD, p, x, 0, 80, 60)
    if t < PIEH + .3:
        if t < PIEH: return 'pie', hc[0], hc[1], 0
        mp, _ = mom_p(t); mc = chest(MOM, mp, mom_x(t), 0, 90, 70); u = seg(t, PIEH, PIEH + .3); x_, y_ = blend(hc, (mc[0] + 40, mc[1]), u); return 'pie', x_, y_, 0
    if DPICK <= t < 10.75:
        if t < DPICK + .25: u = seg(t, DPICK, DPICK + .25); x_, y_ = blend((DESS0, CTOP), hc, u); return 'jello', x_, y_ - 20 * math.sin(math.pi * u), 0
        if t < 10.5: return 'jello', hc[0], hc[1] - (90 if ONE - .1 < t < ONE + 1.0 else 0) * seg(t, ONE - .1, ONE + .2), 0
        mp, _ = mom_p(t); mc = chest(MOM, mp, mom_x(t), 0, 90, 70); u = seg(t, 10.5, 10.75); x_, y_ = blend(hc, (mc[0] + 30, mc[1] + 20), u); return 'jello', x_, y_, 0
    return None
def draw_item(c, it, t):
    if not it: return
    k, x, y, a = it
    if k == 'turkey': c.save(); c.translate(x, y); c.scale(.82, .9); turkey(c, 0, 0, a); c.restore()
    elif k == 'pie': c.save(); c.translate(x, y); c.scale(.8, .8); pie(c, 0, 0, a); c.restore()
    elif k == 'jello': jello(c, x, y, .72, .35 * math.sin(t * 11))
def mom_hold(t):
    p, _ = mom_p(t); x = mom_x(t); y = seat_y(x); nl, nr = hands_world(MOM, p, x, y); out = {}; it = mom_item(t)
    if it and it[0] != 'pie' or (it and t < PIEIN + .6):
        _, ix, iy, _ = it; w = 1 if it[0] != 'pie' else 1 - seg(t, PIEIN + .45, PIEIN + .7)
        pins(out, 'l', nl, reach(MOM, p, x, y, (ix - 100, iy - 30)), w); pins(out, 'r', nr, reach(MOM, p, x, y, (ix - 60, iy - 70)), w)
    if CLOSE1 - .25 < t < CLOSE1 + .25:
        w = win(t, CLOSE1 - .05, CLOSE1 + .1, .2); e = door_edge(t, -420); pins(out, 'r', nr, reach(MOM, p, x, y, (e[0] - 10, e[1])), w)
    if OPEN2 - .1 < t < OPEN2 + .7:
        w = win(t, OPEN2 + .1, OPEN2 + .45, .2); e = door_edge(t, -420); pins(out, 'r', nr, reach(MOM, p, x, y, (e[0] - 14, e[1])), w)
    if PUSH - .2 < t < SHUT + .4:
        w = win(t, PUSH + .05, SHUT + .15, .2); e = door_edge(t, -420); pins(out, 'l', nl, reach(MOM, p, x, y, (e[0] + 90, -470)), w); pins(out, 'r', nr, reach(MOM, p, x, y, (e[0] + 100, -330)), w)
    return out
def dad_hold(t):
    p, _ = dad_p(t); x = dad_x(t); y = seat_y(x); nl, nr = hands_world(DAD, p, x, y); out = {}; it = dad_item(t)
    if it:
        _, ix, iy, _ = it; w = 1 - seg(t, PIEH + .15, PIEH + .3) if it[0] == 'pie' else (seg(t, DPICK - .2, DPICK) if t < DPICK + .3 else 1 - seg(t, 10.55, 10.75))
        pins(out, 'l', nl, reach(DAD, p, x, y, (ix - 70, iy - 20)), w); pins(out, 'r', nr, reach(DAD, p, x, y, (ix + 70, iy - 20)), w)
    if DPUSH < t < SHUT + .5:
        w = win(t, DPUSH + .2, SHUT + .2, .2); mp, _ = mom_p(t); g = geom(MOM, mp, mom_x(t), 0); s = g['sp'][5]
        pins(out, 'l', nl, reach(DAD, p, x, y, (s[0] - 40, s[1] - 30)), w); pins(out, 'r', nr, reach(DAD, p, x, y, (s[0] - 36, s[1] + 50)), w)
    return out
def kid_hold(t):
    p, _ = kid_p(t); x = kid_x(t); nl, nr = hands_world(KID, p, x, 0); out = {}
    if KIDF - .3 < t < OPENK + .25:
        w = win(t, KIDF, OPENK + .05, .25); e = door_edge(t, -380); pins(out, 'r', nr, reach(KID, p, x, 0, (e[0] - 34, e[1] + 20), 1.2), w)
    if t > MILK - .3:
        w = seg(t, MILK - .3, MILK); mp = milk_pos(t); pins(out, 'r', nr, reach(KID, p, x, 0, (mp[0], mp[1] - 50), 1.2), w)
    if KCLOSE - .3 < t < KCLOSE + .35:
        w = win(t, KCLOSE - .05, KCLOSE + .15, .2); e = door_edge(t, -330); pins(out, 'l', nl, reach(KID, p, x, 0, (e[0] + 10, e[1]), 1.2), w)
    return out
def milk_pos(t):
    """the milk carton once the kid has it"""
    p, _ = kid_p(t); x = kid_x(t); th = door_open(MILK) * 110 * math.pi / 180; a = HL + 300 * math.cos(th); src = (a + (HL - a) * .45, -304)
    hc = chest(KID, p, x, 0, 60, 40)
    if t < MILK + .25: return blend(src, hc, seg(t, MILK, MILK + .25))
    if t > SIP - .3: k = khead(t); return blend(hc, (k[0] + 30, k[1] + 70), win(t, SIP, SIP + 1.0, .3))
    return hc
# ---- the avalanche: everything that comes out, where it lands, where it stays
def turkey_av(t):
    if t < CRASH + .3: x, y, u = arc(t, CRASH, CRASH + .3, (775, -387), (720, 0), 40); return x, y, -.3 * u
    u = clamp((t - CRASH - .3) / (ARRIVE + .08 - CRASH - .3)); u = 1 - (1 - u) ** 1.6; return lerp(720, 92, u), 0, .02 * math.sin(t * 25) * (u < 1)
def pie_av(t):
    """rolls out like a wheel to the right, wobbles down flat (upside down)"""
    if t < CRASH + .25: x, y, u = arc(t, CRASH, CRASH + .25, (862, -64), (900, 0), 30); return ('wheel', x, y, -1.57)
    if t < 21.25: u = (t - CRASH - .25) / (21.25 - CRASH - .25); x = lerp(900, 1050, 1 - (1 - u) ** 1.5); return ('wheel', x, 0, -1.57 + (x - 900) / 70 * 0)
    u = seg(t, 21.25, 21.45); return ("flat", 1050, 0, u)
def orange_av(t, i):
    x0 = 650 + 30 * i; xs = (-140, 40, 330, -300)[i]; t0 = CRASH + .05 * i
    if t < t0 + .25: x, y, u = arc(t, t0, t0 + .25, (x0, -64), (x0 - 30, 0), 20); return x, y, 0
    u = clamp((t - t0 - .25) / (1.9 + .3 * i)); u = 1 - (1 - u) ** 2.2; x = lerp(x0 - 30, xs, u); return x, -8 * abs(math.sin(u * 9)) * (1 - u), -(x - x0) / 30
def tub_av(t, i):
    src = ((690, -200), (690, -270), (840, -200))[i]; dst = ((600, 0), (500, 0), (890, 0))[i]; t0 = CRASH + .04 + .08 * i
    x, y, u = arc(t, t0, t0 + .38, src, dst, 80 + 40 * i); return x, y + (0 if u < 1 else 0), lerp(0, (.4, -2.9, .25)[i], u)
def cbox_av(t):
    x, y, u = arc(t, CRASH + .1, CRASH + .45, (820, -560), (980, 0), 60); return x, y, lerp(0, .15, u)
def jello_av(t):
    """flies up out of the top shelf and lands on the kid's head"""
    if t >= JELLO: return None
    k = khead(JELLO); g = KID['R']; x, y, u = arc(t, CRASH, JELLO, (690, -563), (k[0], k[1] - .72 * g + 18), 520); return x, y, 4 * u
def floor_layer(c, t):
    if t < OPENK: return
    for i in range(4): x, y, a = orange_av(t, i); orange_(c, x, y, a)
    for i in range(3): x, y, a = tub_av(t, i); tub(c, x, y, a, ('teal', 'yellow', 'orange')[i])
    x, y, a = cbox_av(t); cbox(c, x, y, a)
    k, x, y, a = pie_av(t)
    if k == 'wheel': c.save(); c.translate(x, y - 70); c.rotate(-1.57 + (x - 900) / 70); c.scale(.8, .8); pie(c, 0, 50, 0); c.restore()
    else: c.save(); c.translate(x, y - 40 * a); c.rotate(-1.57 * (1 - a)); c.scale(.8, .8); pie(c, 0, 50 * (1 - a), math.pi * a); c.restore()
    x, y, a = turkey_av(t); c.save(); c.translate(x, y); c.scale(.82, .9); turkey(c, 0, 0, a); c.restore()

# ============================================================ camera
CAMX = [(0, 650), (1.2, 660), (4.5, 670), (6.2, 650), (7.3, 500), (8.6, 480), (9.6, 600), (11.0, 650), (12.5, 660), (NOBODY, 640), (WALK0, 600), (16.3, -80), (SIT, -470), (18.2, -260), (19.2, 260),
        (OPENK, 200), (JELLO + .2, 260), (22.4, 430), (24.0, 420), (SNACK, 320), (T, 310)]
CAMZ = [(0, 1.1), (1.2, 1.12), (4.5, 1.12), (6.2, 1.14), (7.3, 1.08), (8.6, 1.08), (9.6, 1.12), (11.0, 1.14), (12.5, 1.17), (NOBODY, 1.15), (WALK0, 1.1), (16.3, 1.02), (SIT, 1.04), (18.2, 1.02), (19.2, .9),
        (OPENK, .78), (JELLO + .2, .8), (22.4, .98), (24.0, 1.02), (SNACK, 1.06), (T, 1.06)]
HITS = ((HIP, .2), (SHUT, .15), (CRASH, .35), (JELLO, .2))
ZOOM = .84
def camera(t):
    z = spline(t, CAMZ) * ZOOM; q = sum(a * math.exp(-(t - t0) * 7) for t0, a in HITS if t >= t0); z *= 1 + .014 * q; y = -560 / z
    cx = clamp(spline(t, CAMX) + 5 * math.sin(t * .7), X0 + 545 / z, X1 - 545 / z)
    return Cam(cx, y, z, 3 * q * math.sin(t * 53), 3 * q * math.sin(t * 44 + 1))

# ============================================================ live parts of the set
def window_snow(c, t):
    for (x, y, ww, wh), n0 in ((KWIN, 16), (LWIN, 18)):
        c.save(); c.rectangle(x, y, ww, wh); c.clip()
        for k in range(n0): r = random.Random(k + n0); px = x + (r.uniform(0, ww) + 25 * math.sin(t * .8 + k)) % ww; py = y + (r.uniform(0, wh) + t * (40 + 30 * r.random())) % wh; ell(c, px, py, 5, 5); fill(c, (1, 1, 1), .95)
        c.restore()
def counter_live(c, t):
    if t < DPICK: jello(c, DESS0, CTOP, .72, .2 * math.sin(t * 3))
def fx(c, t):
    def rays(t0, x, y, r0, r1, n=9, cl='yellow', d=.32, a0=-2.9, a1=-.24):
        u = (t - t0) / d
        if 0 < u < 1:
            for k in range(n): a = lerp(a0, a1, k / (n - 1)); p0 = lerp(r0, r1, ease(u)); p1 = lerp(r0, r1, ease(min(1, u * 1.7))) + 10; [ln(c, [(x + p0 * math.cos(a), y + p0 * math.sin(a)), (x + p1 * math.cos(a), y + p1 * math.sin(a))], w * (1 - u * .6), q) for w, q in ((15, 'ink'), (8, cl))]
    def dust(t0, x, y, n=8, s=1, d=.55, cl='paper'):
        u = (t - t0) / d
        if 0 < u < 1:
            for k in range(n): r = random.Random(k + int(t0 * 10)); a = -math.pi * r.random(); q = 110 * s * (1 - (1 - u) ** 2) * r.uniform(.5, 1.2); R = 26 * s * r.uniform(.5, 1) * (1 - u); ell(c, x + q * 1.6 * math.cos(a), y + q * .5 * math.sin(a), R + 3, R + 3); fill(c, 'ink', .6 * (1 - u)); ell(c, x + q * 1.6 * math.cos(a), y + q * .5 * math.sin(a), R, R); fill(c, cl, .9)
    k = khead(t); d = dhead(t); m = mhead(t)
    rays(SHOVE1 - .05, 700, -420, 80, 140, 7, 'paper'); rays(SHUT, 620, -500, 90, 150, 7); rays(NOOO - .1, d[0], d[1] - 30, 100, 170, 9); rays(CRASH, 770, -420, 160, 280, 11, 'paper', .4)
    rays(JELLO, k[0], k[1] - 140, 70, 130, 7); rays(ARRIVE + .05, d[0], d[1] - 30, 100, 160, 7, 'paper')
    if 19.6 < t < OPENK:                                            # the door is shaking: little shake lines
        for j in range(3): ln(c, [(FR[1] + 30, -600 + 130 * j), (FR[1] + 70, -620 + 130 * j)], 6, 'ink', .6); ln(c, [(HL - 30, -560 + 130 * j), (HL - 70, -580 + 130 * j)], 6, 'ink', .6)
    if OPENK < t < ARRIVE + .1:
        x, y, a = turkey_av(t)
        if t > CRASH + .3:
            for j in range(3): ln(c, [(x + 150 + 20 * j, y - 30 - 26 * j), (x + 260 + 40 * j, y - 30 - 26 * j)], 6, 'ink', .5)
    j_ = jello_av(t)
    if j_:
        for q in range(3): ln(c, [(j_[0] - 40 + 40 * q, j_[1] + 30), (j_[0] - 40 + 40 * q, j_[1] + 90)], 6, 'ink', .4)
    dust(HIP, 610, -200, 6, .5); dust(CRASH + .3, 720, 0, 10, .8); dust(21.45, 1050, 0, 6, .5); dust(ARRIVE + .08, 120, -10, 6, .5); dust(JELLO, k[0], k[1] - 80, 8, .6, .5, mix('orange', 'yellow', .4))

# ============================================================ frame
BG = None
def render_t(t):
    global BG
    if BG is None: BG = world()
    cam = camera(t); z = cam.z; x0, y0 = cam.cx - (W / 2 + cam.sx) / z, cam.cy - (H / 2 + cam.sy) / z; k = SC / z; M_ = np.float32([[k, 0, (x0 - X0) * SC], [0, k, (y0 - TOP + 60) * SC]]); out = cv2.warpAffine(BG, M_, (W, H), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE).astype(np.float32); vis = lambda a, b: b > cam.cx - 620 / z and a < cam.cx + 620 / z
    def lay(fn, a, b, c_, d, **kw):
        if vis(a, c_): L = Layer(cam, a, b, c_, d); fn(L.c); L.paint(out, **kw)
    prop = dict(rim=.24, shade=.2, lit=1.0)
    for j in range(10): on = .5 + .5 * math.sin(t * 2.4 + j * 2.1); glow(out, cam, TREE + (j % 5 - 2) * 85 * (1 - j / 14), -140 - 68 * j, 34, ('yellow', 'orange', 'paper')[j % 3], .1 + .25 * on)
    glow(out, cam, TREE, -790, 150, 'yellow', .22 + .05 * math.sin(t * 4)); glow(out, cam, -900, -780, 220, 'yellow', .22)
    lay(lambda c: window_snow(c, t), LWIN[0], KWIN[1], KWIN[0] + KWIN[2], LWIN[1] + LWIN[3], rim=0, shade=0, lit=1)
    lay(lambda c: counter_live(c, t), DESS0 - 120, CTOP - 200, DESS0 + 120, CTOP + 10, **prop)
    # ---- the fridge: what's inside, then the door
    op = door_open(t)
    if op > .02: glow(out, cam, 770, -420, 300, 'paper', .3 * min(1, op * 2))
    lay(lambda c: (fridge_inside(c, t), door(c, t)), HL - 330, FTOP - 120, FR[1] + 160, 20, **prop)
    # ---- Dad + Mom (behind the couch front when they sit)
    dp_, df = dad_p(t); dh = dad_hold(t); dx = dad_x(t); dy_ = seat_y(dx); sitd = SIT - .3 < t < NOOO - .2
    def dad_layer(c):
        draw_char(c, DAD, dp_, dx, dy_, df, lag(DAD, dad_p, dad_x, t, seat_y), hold=dh or None, mid=lambda c_: draw_item(c_, dad_item(t), t), back=sitd)
    soft_shadow(out, cam, dx, 6 + dy_, 110, 22, .3); lay(dad_layer, dx - 460, -950, dx + 520, 140, **prop)
    mp, mf = mom_p(t); mh = mom_hold(t); mx = mom_x(t); my_ = seat_y(mx)
    def mom_layer(c):
        draw_char(c, MOM, mp, mx, my_, mf, lag(MOM, mom_p, mom_x, t, seat_y), hold=mh or None, mid=lambda c_: draw_item(c_, mom_item(t), t))
    soft_shadow(out, cam, mx, 6 + my_, 100, 20, .3); lay(mom_layer, mx - 420, -950, mx + 420, 140, **prop)
    lay(couch_front, COUCH[0] - 70, -360, COUCH[1] + 70, 0, **prop)
    lay(lambda c: floor_layer(c, t), -420, -700, 1300, 40, **prop)
    # ---- the kid
    if t > KID0 + .2:
        kp, kf_ = kid_p(t); kx = kid_x(t); kh = kid_hold(t)
        HATW[0] = .9 * math.exp(-(t - JELLO) * 2.2) * math.sin((t - JELLO) * 16) + .5 * math.exp(-max(0, t - KSTEP) * 2.5) * math.sin(t * 15) * (t > KSTEP) + .3 * math.sin(t * 13) * win(t, SIP, SIP + .8, .2)
        def kid_layer(c):
            def mid(c_):
                if t > MILK: m_ = milk_pos(t); milk(c_, m_[0], m_[1], -.9 * win(t, SIP + .1, SIP + .9, .25), .9)
            draw_char(c, KID, kp, kx, 0, kf_, lag(KID, kid_p, kid_x, t), hat=jello_hat if t >= JELLO else None, mid=mid, hold=kh or None)
        soft_shadow(out, cam, kx + 10, 6, 80, 18, .35); lay(kid_layer, kx - 400, -800, kx + 420, 140, **prop)
    j_ = jello_av(t)
    if j_ and t > OPENK: lay(lambda c: jello(c, j_[0], j_[1], .72, .5 * math.sin(t * 14)), j_[0] - 150, j_[1] - 200, j_[0] + 150, j_[1] + 40, **prop)
    L = Layer(cam, cam.cx - 700, cam.cy - 1100, cam.cx + 700, cam.cy + 1100); fx(L.c, t); L.paint(out, rim=0, shade=0)
    return np.clip(out, 0, 255)

# ============================================================ comic words
def comic_words(c, t):
    cam = camera(t); hf = dict(KID=(khead, KID), MOM=(mhead, MOM), DAD=(dhead, DAD))
    for a, b, s in TAGS:
        if a <= t < b: tag(c, s, (t - a) * SLOW, (b - a) * SLOW)
    for a, b, s, who, rot, size in SFXW:
        if a <= t < b:
            if who == 'fridge': x, y = cam.px(840, -900)
            elif who == 'hip': x, y = cam.px(560, -820)
            elif who == 'crash': x, y = cam.px(780, -1050)
            else: k = khead(t); x, y = cam.px(k[0] + 220, k[1] - 260)
            sfx_word(c, x, y, s, (t - a) * SLOW, (b - a) * SLOW, rot, size)
    for who, a, b, s, shout in BUBBLES2:
        if a <= t < b:
            f, ch = hf[who]; h = f(t); up = ch['R'] * (1.25 if who != 'KID' else (1.9 if t < JELLO else 2.6)); x, y = cam.px(h[0], h[1] - up); bubble(c, x, y, s, (t - a) * SLOW, (b - a) * SLOW, shout)
VIG = None; GR = None
def blur_amt(t): return 5 if (CLOSE1 < t < CLOSE1 + .3 or OPENK < t < 21.5 or UP < t < ARRIVE) else 1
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
        assert all(q.wait() == 0 for q in run); open('out/_c.txt', 'w').writelines(f"file '_c{i}.mp4'\n" for i in range(n)); subprocess.run('ffmpeg -v error -y -f concat -safe 0 -i out/_c.txt -c copy out/_silent_fridge.mp4'.split(), check=True)
