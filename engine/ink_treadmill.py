"""INK 4: "New year. New me!" (treadmill) - DAD SAID EASY #1. Jan 1, 7 AM: Dad is already jogging on his brand-new New Year's treadmill.
The kid, on a pouf by the console, presses + : the belt jerks, Dad is dragged back and fights his way up again. "Faster?" "...EASY!"
+ + : full sprint, the sweatband flies off. Re-hook: Mom walks in with a plate of Christmas cookies - "Cookies are READY!" - Dad's head
snaps round, he STOPS running... the belt carries him off the back and he flies into the laundry basket (the sleeping cat shoots out,
the laundry explodes, a pair of undies lands on his head, the water bottle BONKs him). Quiet: the belt is still running - the cat hops
on and trots perfectly. "The CAT can do it." Dad, undies on head: "...Show-off." Mom presses STOP, the cat goes to sleep on the belt.
Payoff: Dad climbs out, carries the basket over and tips the whole laundry over the treadmill - a clothes rack. "See you next year."
Loop: the last frame repeats frame 1's camera on the treadmill.
One take. Armchair + laundry basket (-1300..-780) | window with a snowy sunrise + balloons (-1100..-560) | treadmill (-500..170) | pouf
(250) | Christmas tree (430..730) | kitchen doorway (850..1080). Floor y = 0, wall seam y = -80. Rig + light: ink3.py. Toolkit: ink4.py."""
import sys, subprocess, os
from ink3 import *
import ink4 as K
from ink_stayup import bubble, sfx_word, tag
from ink_forgot import box, rect, ln, vgrad, star5_
FPS = 30; T = 24.4; SLOWF = 1.12; N = int(T * SLOWF * FPS); SEAM = -80; TOP = -2000; X0, X1 = -1450, 1250; SC = 1.25
WIN = (-1080, -1180, 500, 640); DOORK = (860, -820, 220, 740); BASK = -900; TM0, TM1 = -500, 110; DECK = -70; POUF = 250
B1, FASTER, EASY, B2, BAND, MOMIN, MOMAT, COOK, LOOKC, STOPRUN, LAUNCH, CRASH, UNDIE, HOPOFF, CATON, CATSAY, SHOW, MOMGO, STOPB, CLIMB, CARRY, LIFTB, TIP, NEXT = \
    1.15, 2.5, 3.9, 5.4, 6.2, 8.9, 10.1, 10.2, 11.3, 11.75, 12.25, 12.8, 13.25, 13.7, 14.9, 15.5, 17.4, 18.2, 19.2, 19.7, 20.3, 21.2, 21.6, 22.6
BUBBLES = [('DAD', -.3, 1.5, 'New year. New ME!', 1), ('KID', FASTER, FASTER + 1.5, 'Faster?', 0), ('DAD', EASY, EASY + 1.5, '...EASY!', 0),
           ('MOM', COOK, COOK + 1.6, 'Cookies are READY!', 0), ('KID', CATSAY, CATSAY + 1.6, 'The CAT can do it.', 0), ('DAD', SHOW, SHOW + 1.5, '...Show-off.', 0),
           ('DAD', NEXT, NEXT + 1.75, 'See you next year.', 0)]
SFXW = [(B1, B1 + .6, 'BEEP!', 'b1', .08, 74), (B2, B2 + .7, 'BEEP BEEP!', 'b2', -.06, 74), (CRASH, CRASH + .4, 'FWUMP!!', 'cr', -.08, 104), (UNDIE + .5, UNDIE + 1.0, 'BONK!', 'bk', .1, 84),
        (TIP + .35, TIP + .95, 'FLUMP!', 'fl', -.06, 84)]
TAGS = [(-.3, 2.6, 'JAN 1, 7 AM'), (TIP + .4, T + .2, 'DAD SAID EASY #1')]
SLOW = .5
SFXW = [(a, b + .5, s_, w, r, z) for a, b, s_, w, r, z in SFXW]
def _syl(s): return max(1, sum(1 for w in s.replace('.', ' ').replace('?', ' ').replace('!', ' ').replace("'", '').split() for _ in range(1 + (len(w) > 5))))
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
WHITE = mix('paper', (1, 1, 1), .55); WOOD = mix('orange', 'brick', .45); STEEL = mix('navy', 'paper', .55); DARK = mix('navy', 'ink', .45)
WALL = mix(mix(mix('navy', 'brick', .38), 'paper', .7), (1, 1, 1), .16); WALL2 = mix(mix(mix('navy', 'brick', .38), 'paper', .62), (1, 1, 1), .06); WICK = mix('yellow', 'orange', .35)
CL = ['teal', 'yellow', 'brick', 'orange', 'navy', 'paper']

# ============================================================ belt speed + the distance it ran
def belt_v(t):
    return lin(t, [(0, 320), (B1, 320), (B1 + .12, 700), (B2, 700), (B2 + .15, 1050), (STOPB, 1050), (STOPB + .45, 0), (T + 1, 0)])
_BT = np.arange(-1, T + 1, 1 / 240); _BD = np.cumsum([belt_v(x) / 240 for x in _BT])
def belt_d(t): return float(_BD[int(clamp((t + 1) * 240, 0, len(_BD) - 1))])

# ============================================================ props
def basket(c, x, y, part, fill_=1.0):
    """wicker laundry basket; part 'back' (inside), 'heap' (clothes), 'front' (front wall)"""
    if part == 'back': inked(c, [(x - 130, y - 190), (x + 130, y - 190), (x + 118, y - 150), (x - 118, y - 150)], mix(WICK, 'ink', .45), 6, hard=True)
    elif part == 'heap' and fill_ > 0:
        h = 70 * fill_
        for k, (dx, cl) in enumerate(((-70, 'teal'), (-10, 'paper'), (50, 'brick'), (-40, 'yellow'), (30, 'navy'))):
            ell(c, x + dx, y - 180 - h * (.6 + .3 * (k % 2)), 62, 40 * fill_ + 8); fill(c, mix(cl, 'paper', .25), keep=True); stroke(c, 6)
    else:
        inked(c, [(x - 130, y - 190), (x + 130, y - 190), (x + 110, y), (x - 110, y)], WICK, 8, hard=True)
        for j in range(6): ln(c, [(x - 126 + 3 * j, y - 160 + 30 * j), (x + 126 - 3 * j, y - 160 + 30 * j)], 4, mix(WICK, 'brick', .45), .8)
        for i in range(9): ln(c, [(x - 112 + 28 * i, y - 186), (x - 100 + 25 * i, y - 4)], 3, mix(WICK, 'brick', .3), .6)
        box(c, x - 140, y - 204, 280, 24, mix(WICK, 'orange', .2), 6); box(c, x - 40, y - 150, 80, 26, mix(WICK, 'ink', .5), 5)
def pouf(c, x):
    inked(c, [(x - 90, 0), (x - 96, -60), (x - 84, -108), (x + 84, -108), (x + 96, -60), (x + 90, 0)], 'yellow', 7, k=.4)
    for k in range(5): ln(c, [(x - 70 + 35 * k, -100), (x - 74 + 37 * k, -8)], 4, mix('yellow', 'orange', .45), .7)
def towel(c, x, y, cl='teal', w=90, h=130, rot=0, sway=0.):
    """a towel hanging over a rail at (x, y)"""
    c.save(); c.translate(x, y); c.rotate(rot); s = sway * 18
    inked(c, [(-w / 2, 0), (w / 2, 0), (w / 2 + 6 + s, h), (-w / 2 + 6 + s, h * .92)], mix(cl, 'paper', .2), 6, k=.3)
    for e in (.75, .85): ln(c, [(-w / 2 + 4 + s * e, h * e), (w / 2 + 4 + s * e, h * e)], 5, 'paper', .8)
    c.restore()
def undies(c, x, y, rot=0., s=1.):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    inked(c, [(-62, -20), (62, -20), (58, 10), (30, 38), (12, 20), (-12, 20), (-30, 38), (-58, 10)], mix('brick', 'paper', .45), 6, hard=True)
    ln(c, [(-60, -10), (60, -10)], 5, 'paper'); [ell(c, -30 + 30 * k, 8, 6, 6) or fill(c, 'yellow') for k in range(3)]; c.restore()
def garment(c, kind, x, y, rot, cl, s=1.):
    """loose laundry: 0 sock, 1 shirt, 2 pants, 3 towel"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); q = mix(cl, 'paper', .2)
    if kind == 0: inked(c, [(-14, -40), (12, -40), (12, 8), (34, 14), (34, 34), (-12, 34), (-14, 10)], q, 5, k=.3); ln(c, [(-14, -28), (12, -28)], 4, 'paper')
    elif kind == 1: inked(c, [(-60, -40), (-20, -50), (20, -50), (60, -40), (70, -10), (44, -4), (40, 46), (-40, 46), (-44, -4), (-70, -10)], q, 6, hard=True); ln(c, [(-16, -50), (0, -36), (16, -50)], 4)
    elif kind == 2: inked(c, [(-40, -50), (40, -50), (46, 50), (12, 50), (0, -6), (-12, 50), (-46, 50)], q, 6, hard=True)
    else: inked(c, [(-60, -30), (60, -30), (60, 30), (-60, 30)], q, 6, hard=True); [ln(c, [(-60, e), (60, e)], 5, 'paper', .8) for e in (12, 20)]
    c.restore()
def bottle(c, x, y, a):
    c.save(); c.translate(x, y); c.rotate(a); inked(c, [(-15, -40), (15, -40), (15, 40), (-15, 40)], mix('teal', 'paper', .35), 5, hard=True); rect(c, -15, -6, 30, 20, 'orange'); box(c, -9, -54, 18, 14, 'navy', 4); c.restore()
def sweatband(c, x, y, a):
    c.save(); c.translate(x, y); c.rotate(a); ell(c, 0, 0, 30, 13); stroke(c, 14); ell(c, 0, 0, 30, 13); stroke(c, 8, 'yellow'); c.restore()
def plate(c, x, y):
    ell(c, x, y, 70, 16); fill(c, WHITE, keep=True); stroke(c, 6)
    for k in range(5): ell(c, x - 40 + 20 * k, y - 12 - 8 * (k % 2), 18, 12); fill(c, mix('orange', 'yellow', .5), keep=True); stroke(c, 4); ell(c, x - 44 + 20 * k, y - 15 - 8 * (k % 2), 3, 3); fill(c, 'ink')

def cat(c, x, y, mode, t, d=1, ph=0.):
    """orange cat. mode: curl | stand | trot | fly | lie. (x, y) = middle under the feet; d = facing (1 right)"""
    c.save(); c.translate(x, y); c.scale(d, 1); O = 'orange'
    if mode in ('curl', 'lie'):
        br = 1 + .03 * math.sin(t * 2.4)
        smooth(c, [(-80, 0), (-74, -48 * br), (-20, -70 * br), (50, -60 * br), (84, -24), (80, 0)], k=.6); fill(c, O, keep=True); stroke(c, 7)
        ell(c, 70, -50, 36, 30); fill(c, O, keep=True); stroke(c, 7)
        for e in (-1, 1): poly(c, [(70 + e * 30, -62), (70 + e * 20, -96), (70 + e * 6, -74)]); fill(c, O, keep=True); stroke(c, 5)
        for e in (-1, 1): c.new_path(); c.arc(70 + e * 13, -48, 7, 0, math.pi); stroke(c, 4)
        c.new_path(); c.move_to(-78, -8); c.curve_to(-120, 10, -60, 30, 10, 14); stroke(c, 18); c.new_path(); c.move_to(-78, -8); c.curve_to(-120, 10, -60, 30, 10, 14); stroke(c, 10, O)
        for k in range(3): ln(c, [(-36 + 26 * k, -58), (-30 + 26 * k, -30)], 4, mix(O, 'brick', .5))
        if mode == 'lie':
            for k in range(3): z_ = (t * .5 + k / 3) % 1; c.select_font_face('Anton'); c.set_font_size(26 + 16 * z_); c.move_to(90 + 30 * z_, -110 - 90 * z_); c.set_source_rgba(*C['navy'], 1 - z_); c.show_text('z')
        c.restore(); return
    st = mode == 'fly'; legs = []
    for k, bx in enumerate((-50, -34, 40, 56)):
        a = (math.sin(ph * 2 * math.pi + (k % 2) * math.pi + (k > 1) * .5) * (.5 if mode == 'trot' else 0)) if not st else (-.9 if k < 2 else .9)
        legs.append(((bx, -42), (bx + 44 * math.sin(a), -42 + 44 * math.cos(a))))
    for (a, b) in legs[::2]: ln(c, [a, b], 16); ln(c, [a, b], 9, mix(O, 'brick', .25))
    bob = 4 * math.sin(ph * 4 * math.pi) if mode == 'trot' else 0; c.translate(0, bob)
    tl = [(-66, -56), (-110, -80 - 20 * math.sin(t * 4)), (-120, -140)] if not st else [(-66, -56), (-120, -70), (-150, -100)]
    smooth(c, tl, closed=False); stroke(c, 18); smooth(c, tl, closed=False); stroke(c, 10, O)
    smooth(c, [(-72, -40), (-70, -76), (0, -84), (64, -76), (70, -42), (0, -34)], k=.6); fill(c, O, keep=True); stroke(c, 7)
    for k in range(3): ln(c, [(-30 + 24 * k, -82), (-26 + 24 * k, -60)], 4, mix(O, 'brick', .5))
    hx_, hy_ = 82, -100; ell(c, hx_, hy_, 36, 30); fill(c, O, keep=True); stroke(c, 7)
    for e in (-1, 1): poly(c, [(hx_ + e * 28, hy_ - 12), (hx_ + e * 18, hy_ - 48), (hx_ + e * 4, hy_ - 24)]); fill(c, O, keep=True); stroke(c, 5)
    if st:
        for e in (-1, 1): ell(c, hx_ + 14 + e * 12, hy_ - 2, 9, 11); fill(c, (1, 1, 1), keep=True); stroke(c, 3); ell(c, hx_ + 14 + e * 12, hy_ - 2, 4, 4); fill(c, 'ink')
    else:
        for e in (-1, 1): ell(c, hx_ + 14 + e * 12, hy_ - 2, 5, 7 if mode == 'trot' else 2); fill(c, 'ink')
    ell(c, hx_ + 30, hy_ + 8, 5, 4); fill(c, 'brick')
    for (a, b) in legs[1::2]: ln(c, [(a[0], a[1] - bob), (b[0], b[1] - bob)], 16); ln(c, [(a[0], a[1] - bob), (b[0], b[1] - bob)], 9, O)
    c.restore()

# ============================================================ the treadmill
def tread_back(c, t):
    """deck, belt with moving stripes, motor hood, the console post + panel, the far rail"""
    ln(c, [(TM1 + 20, DECK - 20), (TM1 + 80, -560)], 22); ln(c, [(TM1 + 20, DECK - 20), (TM1 + 80, -560)], 12, STEEL)                       # far post
    ln(c, [(TM1 + 70, -330), (-330, -340)], 16); ln(c, [(TM1 + 70, -330), (-330, -340)], 8, STEEL)                                          # far rail
    inked(c, [(TM0, DECK), (TM1 + 60, DECK), (TM1 + 90, DECK + 40), (TM0 - 10, DECK + 40)], DARK, 8, hard=True)
    d = belt_d(t)
    c.save(); c.rectangle(TM0 + 4, DECK - 4, TM1 - TM0 + 50, 34); c.clip(); rect(c, TM0, DECK - 4, TM1 - TM0 + 60, 34, mix('ink', 'navy', .3))
    for k in range(-1, 12): x_ = TM1 + 40 - ((d * .55 + k * 70) % 840); ln(c, [(x_, DECK), (x_ - 24, DECK + 26)], 6, mix('navy', 'paper', .35))
    c.restore()
    for e in (TM0 + 10, TM1 + 50): ell(c, e, DECK + 16, 22, 22); fill(c, STEEL, keep=True); stroke(c, 6); a = -d / 22 * .55; ln(c, [(e, DECK + 16), (e + 16 * math.cos(a), DECK + 16 + 16 * math.sin(a))], 4)
    inked(c, [(TM1 - 20, DECK - 30), (TM1 + 120, DECK - 30), (TM1 + 130, DECK + 40), (TM1 - 20, DECK + 40)], mix('teal', 'navy', .35), 7, hard=True)
    for x_ in (TM0 + 20, TM1 + 90): box(c, x_ - 22, DECK + 40, 44, 20, 'ink', 4)
def tread_front(c, t, cover=0):
    """near post, panel (speed display), near rail - drawn in front of Dad"""
    ln(c, [(TM1 + 40, DECK - 10), (TM1 + 100, -560)], 26); ln(c, [(TM1 + 40, DECK - 10), (TM1 + 100, -560)], 14, mix('paper', 'navy', .3))
    ln(c, [(TM1 + 80, -322), (-300, -326)], 20); ln(c, [(TM1 + 80, -322), (-300, -326)], 10, mix('paper', 'navy', .3)); ell(c, -300, -326, 14, 14); fill(c, 'ink')
    inked(c, [(TM1 - 60, -600), (TM1 + 190, -620), (TM1 + 200, -500), (TM1 - 50, -480)], mix('navy', 'teal', .3), 8, hard=True)
    v = belt_v(t); sp = round(v / 105); rect(c, TM1 - 30, -588, 120, 60, mix('ink', 'navy', .2))
    c.select_font_face('Anton'); c.set_font_size(48); s = 'MAX' if v > 1000 else f'{sp:d}'; e = c.text_extents(s); c.move_to(TM1 + 30 - e.width / 2 - e.x_bearing, -538); c.set_source_rgb(*(C['orange'] if v > 1000 else mix('yellow', 'paper', .3))); c.show_text(s)
    for k, (cl, lab) in enumerate((('orange', '+'), ('teal', '-'), ('brick', ''))):
        bx, by = TM1 + 120, -590 + 32 * k; ell(c, bx + 22 * (k == 2), by + 14 * (k == 2), 15 + 6 * (k == 2), 13 + 6 * (k == 2)); fill(c, cl, keep=True); stroke(c, 4)
    # cup holder with the bottle drawn by the physics
    box(c, TM1 - 60, -520, 46, 30, mix('navy', 'paper', .4), 4)

# ============================================================ the painted world (static)
def window(c):
    x, y, ww, wh = WIN; box(c, x - 30, y - 30, ww + 60, wh + 60, WHITE, 8)
    vgrad(c, x, y, ww, wh, mix(mix('yellow', 'paper', .5), (1, 1, 1), .25), mix(mix('orange', 'paper', .55), 'yellow', .3))
    c.save(); c.rectangle(x, y, ww, wh); c.clip()
    ell(c, x + 330, y + wh - 190, 70, 70); fill(c, mix('yellow', (1, 1, 1), .35)); ell(c, x + 330, y + wh - 190, 130, 130); fill(c, 'yellow', .18)
    smooth(c, [(x - 60, y + wh + 30), (x + 90, y + wh - 170), (x + 300, y + wh - 120), (x + ww + 80, y + wh - 200), (x + ww + 80, y + wh + 30)], k=.6); fill(c, mix(mix('navy', 'paper', .7), 'brick', .1))
    for px_, q in ((x + 70, 110), (x + 190, 140), (x + 430, 120)): [(poly(c, [(px_ - q * (.42 - .1 * m), y + wh - 120 - q * .55 * m), (px_, y + wh - 120 - q * (.55 * m + .85)), (px_ + q * (.42 - .1 * m), y + wh - 120 - q * .55 * m)]), fill(c, mix('teal', 'ink', .35))) for m in range(3)]
    smooth(c, [(x - 60, y + wh + 30), (x + 140, y + wh - 80), (x + 380, y + wh - 50), (x + ww + 80, y + wh - 100), (x + ww + 80, y + wh + 30)], k=.6); fill(c, (.98, .98, 1))
    c.restore()
    for k in (1, 2): ln(c, [(x + ww * k / 3, y), (x + ww * k / 3, y + wh)], 12); ln(c, [(x + ww * k / 3, y), (x + ww * k / 3, y + wh)], 6, WHITE)
    ln(c, [(x, y + wh / 2), (x + ww, y + wh / 2)], 12); ln(c, [(x, y + wh / 2), (x + ww, y + wh / 2)], 6, WHITE)
    box(c, x - 50, y + wh + 30, ww + 100, 26, WHITE, 7)
def bunting(c):
    """HAPPY NEW YEAR flags on a string across the wall"""
    letters = 'HAPPY NEW YEAR'; x0, x1 = -1040, 380
    pts = [(lerp(x0, x1, u), -1330 + 90 * math.sin(math.pi * ((u * 2) % 1))) for u in np.linspace(0, 1, 40)]; smooth(c, pts, closed=False); stroke(c, 5)
    for i, ch in enumerate(letters):
        u = (i + .5) / len(letters); x_ = lerp(x0, x1, u); y_ = -1330 + 90 * math.sin(math.pi * ((u * 2) % 1))
        if ch == ' ': continue
        cl = ('orange', 'teal', 'yellow', 'brick')[i % 4]; poly(c, [(x_ - 40, y_), (x_ + 40, y_), (x_, y_ + 90)]); fill(c, cl, keep=True); stroke(c, 5)
        c.select_font_face('Anton'); c.set_font_size(36); e = c.text_extents(ch); c.move_to(x_ - e.width / 2 - e.x_bearing, y_ + 44); c.set_source_rgb(*(C['ink'] if cl == 'yellow' else C['paper'])); c.show_text(ch)
def balloons(c):
    for k, (x_, y_, cl) in enumerate(((-500, -1110, 'yellow'), (-430, -1040, 'orange'), (-560, -1010, 'teal'))):
        ln(c, [(x_, y_ + 70), (x_ + 10 * math.sin(k), y_ + 300), (-480, -620)], 3)
        ell(c, x_, y_, 56, 68); fill(c, cl, keep=True); stroke(c, 6); ell(c, x_ - 18, y_ - 24, 12, 18); fill(c, (1, 1, 1), .5)
def tree(c):
    x, y = 580, SEAM + 10; box(c, x - 40, y - 60, 80, 70, 'brick', 6)
    for m, (w, h) in enumerate(((300, 300), (240, 270), (170, 240))):
        yy = y - 60 - 170 * m; inked(c, [(x - w / 2, yy), (x, yy - h), (x + w / 2, yy)], mix('teal', 'ink', .25 + .05 * m), 7, k=.3)
    for k in range(14): r = random.Random(k + 5); a = r.uniform(-.35, .35); h = r.uniform(.1, .9); yy = y - 60 - 560 * h; xx = x + a * (1 - h) * 300; ell(c, xx, yy, 12, 12); fill(c, ('orange', 'yellow', 'brick', 'paper')[k % 4], keep=True); stroke(c, 4)
    star5_(c, x, y - 690, 46, 'ink'); star5_(c, x, y - 690, 36, 'yellow')
    for k, cl in enumerate(('orange', 'teal')): box(c, x + 80 + 70 * k - 200 * k, y - 70 + 20 * k, 90, 70 - 20 * k, cl, 6)
def paint_world():
    w, h = int((X1 - X0) * SC), int((620 - TOP + 60) * SC); s = cairo.ImageSurface(cairo.FORMAT_RGB24, w, h); c = cairo.Context(s); c.scale(SC, SC); c.translate(-X0, -(TOP - 60))
    # ---- wall: pale periwinkle with soft gold confetti, white wainscot
    vgrad(c, X0, TOP - 60, X1 - X0, SEAM - TOP + 60, WALL, WALL2)
    for j in range(int((SEAM - TOP) / 120) + 1):
        for i in range(int((X1 - X0) / 120) + 1):
            r = random.Random(i * 31 + j); x_ = X0 + 120 * i + 60 * (j % 2) + r.uniform(-20, 20); y_ = TOP + 120 * j + r.uniform(-20, 20)
            if y_ < -520: c.save(); c.translate(x_, y_); c.rotate(r.uniform(0, 3)); rect(c, -9, -4, 18, 8, ('yellow', 'orange', 'teal')[(i + j) % 3], .35); c.restore()
    rect(c, X0, -500, X1 - X0, 420, mix(WALL, (1, 1, 1), .45))
    for i in range(int((X1 - X0) / 90) + 1): ln(c, [(X0 + 90 * i, -480), (X0 + 90 * i, SEAM)], 3, mix(WALL, 'ink', .25), .5)
    ln(c, [(X0, -506), (X1, -506)], 9); ln(c, [(X0, -508), (X1, -508)], 4, 'yellow')
    window(c); bunting(c); balloons(c)
    # ---- left: armchair, floor lamp
    inked(c, [(-1440, SEAM + 40), (-1440, -420), (-1380, -480), (-1180, -480), (-1130, -420), (-1130, SEAM + 40)], mix('teal', 'paper', .25), 8, k=.3)
    box(c, -1450, -260, 340, 120, mix('teal', 'paper', .35), 7); box(c, -1460, -300, 60, 220, mix('teal', 'ink', .1), 7)
    ln(c, [(-1260, SEAM + 40), (-1260, -880)], 10); inked(c, [(-1330, -880), (-1190, -880), (-1220, -980), (-1300, -980)], 'yellow', 7, hard=True)
    # ---- picture frames, the clock (7 o'clock)
    box(c, -260, -1060, 220, 160, WHITE, 7); rect(c, -244, -1044, 188, 128, mix('teal', 'paper', .5)); smooth(c, [(-244, -916), (-190, -1000), (-130, -950), (-56, -1010), (-56, -916)], k=.5); fill(c, mix('teal', 'ink', .2))
    ell(c, 160, -1000, 66, 66); fill(c, 'ink'); ell(c, 160, -1000, 56, 56); fill(c, WHITE); ln(c, [(160, -1000), (160, -952)], 6); ln(c, [(160, -1000), (140, -1030)], 7)
    for k in range(12): a = k * math.pi / 6; ell(c, 160 + 44 * math.cos(a), -1000 + 44 * math.sin(a), 3, 3); fill(c, 'ink')
    # ---- right: the tree, the kitchen doorway with warm light
    tree(c)
    x, y, ww, hh = DOORK; box(c, x - 26, y - 26, ww + 52, hh + 26, WHITE, 8); vgrad(c, x, y, ww, hh, mix('yellow', 'paper', .45), mix('orange', 'paper', .55))
    rect(c, x + 20, y + 300, ww - 40, 18, mix('brick', 'paper', .4)); [box(c, x + 40 + 50 * k, y + 250 - 20 * (k % 2), 36, 50 + 20 * (k % 2), ('teal', 'yellow', 'brick')[k], 5) for k in range(3)]
    box(c, 1110, -900, 120, 150, WHITE, 6); rect(c, 1110, -900, 120, 40, 'orange'); c.select_font_face('Anton'); c.set_font_size(54); c.move_to(1140, -790); c.set_source_rgb(*C['ink']); c.show_text('1')   # calendar: Jan 1
    # ---- floor: warm wood planks + a round rug under the treadmill
    vgrad(c, X0, SEAM, X1 - X0, 700, mix(mix('orange', 'paper', .78), 'yellow', .1), mix(mix('orange', 'paper', .68), 'brick', .06)); ys = [SEAM + 700 * (k / 9) ** 1.45 for k in range(10)]
    for j in range(10): ln(c, [(X0, ys[j]), (X1, ys[j])], 3, mix('brick', 'ink', .3), .3)
    for j in range(9):
        for i in range(12): r = random.Random(i * 7 + j); x_ = X0 + 260 * i + 130 * (j % 2) + r.uniform(-40, 40); ln(c, [(x_, ys[j]), (x_, ys[j + 1])], 3, mix('brick', 'ink', .3), .3)
    ln(c, [(X0, SEAM), (X1, SEAM)], 8)
    ell(c, -150, 40, 640, 70); fill(c, mix('teal', 'paper', .45), keep=True); stroke(c, 7); ell(c, -150, 40, 560, 54); stroke(c, 5, mix('yellow', 'paper', .2))
    s.flush(); A = np.ndarray((h, s.get_stride() // 4, 4), np.uint8, s.get_data())[:, :w, :3].astype(np.float32)
    # ---- light: low sunrise through the window, warm kitchen glow
    k = 8; gx, gy = np.meshgrid(np.arange(0, w, k) / SC + X0, np.arange(0, h, k) / SC + TOP - 60); L = np.zeros(gx.shape + (3,), np.float32); L[:] = (1.03, 1.02, 1.0)
    def pool(x, y, rx, ry, a, cl): d = np.hypot((gx - x) / rx, (gy - y) / ry); L[:] = L + (np.exp(-d * d * 1.6) * a)[..., None] * np.array(cl[::-1], np.float32)
    pool(-830, -800, 600, 560, .12, (1, .9, .75)); pool(-500, 100, 900, 300, .08, (1, .92, .8)); pool(970, -400, 300, 450, .08, (1, .9, .7))
    L *= (1 - .07 * np.clip((-1250 - gy) / 450, 0, 1))[..., None]; L *= (1 - .13 * np.exp(-((gy - SEAM) / 30) ** 2))[..., None]
    n = np.random.default_rng(3).normal(0, 1, (h // 3 + 2, w // 3 + 2)).astype(np.float32); n = cv2.resize(cv2.GaussianBlur(n, (0, 0), 1.2), (w, h)) * 6
    A = A * cv2.resize(cv2.GaussianBlur(L, (0, 0), 3), (w, h), interpolation=cv2.INTER_CUBIC) + n[..., None]
    A = np.clip(A, 0, 255)
    # v4: a slightly deeper cool band behind the cast, on the pale wall only (props keep their colour)
    yy = np.arange(A.shape[0]) / SC + TOP - 60; b = np.clip((yy + 1100) / 420, 0, 1) * (yy < SEAM); hi, lo = A.max(2), A.min(2)
    pale = np.clip(1 - ((hi - lo) / (hi + 1) - .16) / .16, 0, 1) * np.clip((lo - 120) / 50, 0, 1); kk = (pale * b[:, None])[..., None]
    return np.clip(A * (1 - kk * np.array([.04, .10, .20], np.float32)), 0, 255).astype(np.uint8)
def world():
    f = 'out/world_treadmill.npy'
    if not os.path.exists(f) or os.path.getmtime(f) < os.path.getmtime(__file__) and not os.environ.get('CHUNK'): np.save(f, paint_world())
    return np.load(f, mmap_mode='r')

# ============================================================ where everybody is
DADRUN = -170
def dad_pos(t):
    """(x, y, mode)  mode: run | slide | fly | sit | walk | stand"""
    if t < B1: return DADRUN, DECK, 'run'
    if t < B1 + 1.0: u = (t - B1); x = DADRUN - 170 * math.sin(math.pi * clamp(u / 1.0)) ** .7 * (1 if u < .5 else 1); return x, DECK, 'run'
    if t < STOPRUN: return DADRUN + 10 * math.sin(t * 3), DECK, 'run'
    if t < LAUNCH: u = (t - STOPRUN) / (LAUNCH - STOPRUN); return lerp(DADRUN, TM0 + 20, u ** 1.6), DECK, 'slide'
    if t < CRASH: x, y, u = arc(t, LAUNCH, CRASH, (TM0 + 20, DECK), (BASK, -40), 320); return x, y, 'fly'
    if t < CLIMB: return BASK, -40, 'sit'
    if t < CLIMB + .5: x, y, u = arc(t, CLIMB, CLIMB + .5, (BASK, -40), (BASK + 150, 0), 120); return x, y, 'fly2'
    if t < CARRY: return BASK + 150, 0, 'stand'
    return glide(t, [(CARRY, BASK + 150), (LIFTB - .1, -570), (T, -570)]), 0, 'walk' if t < LIFTB - .1 else 'stand'
def dad_x(t): return dad_pos(t)[0]
def dad_y(t): return dad_pos(t)[1]
def dad_vx(t): return belt_d(min(t, STOPRUN)) if t < LAUNCH else 0
WDR = Walker(dad_vx, T, DAD['cyc'])                                                    # feet on the belt: the belt's distance, not Dad's
WDW = Walker(lambda t: dad_x(t) if t > CLIMB + .5 else BASK + 150, T, DAD['cyc'])
def kid_pos(t):
    if t < HOPOFF: return POUF, -108, 'stand'
    if t < HOPOFF + .35: x, y, u = arc(t, HOPOFF, HOPOFF + .35, (POUF, -108), (170, 0), 90); return x, y, 'air'
    return glide(t, [(HOPOFF + .35, 170), (HOPOFF + .5, 170), (T, 170)]), 0, 'stand'
def kid_x(t): return kid_pos(t)[0]
def kid_y(t): return kid_pos(t)[1]
def mom_x(t): return glide(t, [(0, 1180), (MOMIN, 1180), (MOMAT, 560), (MOMGO, 560), (STOPB - .1, 310), (T, 310)])
def mom_walking(t): return MOMIN - .1 < t < MOMAT + .1 or MOMGO - .1 < t < STOPB
WM = Walker(mom_x, T, MOM['cyc'])
L_, R_, F_ = dict(yaw=-.75, px=-1), dict(yaw=.75, px=1), dict(yaw=0, px=0)

DK = Track({**BASE, **R_, 'open': 1.25, 'ms': .9, 'mw': .46, 'brow': .6, 'bh': .5, 'lean': .14, 'lx': -40, 'ly': 30, 'rx': 70, 'ry': -10, 'lg': .8, 'rg': .8}, [
    (B1, dict(open=1.5, brow=1, bh=1, ms=-.3, mo=.3, lean=.32), .1), (B1 + .9, dict(open=1.15, brow=.3, bh=.3, ms=.4, mo=0, lean=.2), .25),
    (FASTER + .3, dict(px=1, py=0), .2), (EASY - .1, dict(ms=1, mw=.5, open=.8, brow=.4, rx=110, ry=-150, rg=1), .18), (EASY + 1.2, dict(rx=70, ry=-10, rg=.8, open=1.1), .2),
    (B2, dict(open=1.55, brow=1, bh=1, ms=-.4, mo=.45, lean=.3, py=-.2), .1), (B2 + .8, dict(mo=.6, ms=-.1, open=1.3, brow=.7), .2),
    (LOOKC, dict(**L_, open=1.6, brow=1, bh=1, ms=1, mw=.5, mo=.4, py=-.2), .15), (LOOKC + .3, dict(rx=-40, ry=-60, rg=.2), .2),
    (STOPRUN, dict(lean=-.05, lx=-80, ly=-60, rx=-130, ry=-90, rg=.1, mo=.2), .15), (STOPRUN + .3, dict(**R_, open=1.6, ms=-.5, mo=.5, lean=-.3, lx=-170, ly=-160, rx=-120, ry=-200), .12),
    (CRASH, dict(crouch=.86, lean=-.15, lx=-170, ly=-200, rx=150, ry=-210, open=1.6, mo=.5), .1),
    (CRASH + .6, dict(lx=-120, ly=60, rx=120, ry=60, lg=.55, rg=.55, mo=0, open=.6, ms=-.4, brow=-.5, bh=0, py=.3, yaw=.3, px=.5), .3),
    (UNDIE + .45, dict(open=.3, ms=-.6, py=.6), .1), (UNDIE + 1.0, dict(open=.55, ms=-.4, py=.2), .3),
    (CATON - .2, dict(yaw=.75, px=1, open=.7, brow=-.2), .3), (SHOW - .1, dict(open=.4, brow=-.8, ms=-.5, mw=.3, py=.1), .3),
    (CLIMB, dict(crouch=0, lean=0, lx=-80, ly=60, rx=80, ry=60, open=.7), .2), (CARRY - .1, dict(lx=-60, ly=-20, rx=90, ry=-30, lg=.3, rg=.3), .2),
    (LIFTB, dict(lean=-.1, lx=-30, ly=-260, rx=110, ry=-270, open=.8, brow=-.3), .2), (TIP, dict(lean=.12, lx=90, ly=-200, rx=200, ry=-180), .15),
    (TIP + .5, dict(lean=0, lx=-80, ly=80, rx=110, ry=-40, rg=.2, open=.55, ms=.35, mw=.36, brow=-.3, bh=.1, py=.2), .3),
    (NEXT, dict(yaw=.3, px=.3, py=0, open=.6, ms=.55, brow=.1), .3)])
KK = Track({**BASE, **L_, 'open': 1.1, 'ms': .8, 'mw': .44, 'brow': .4, 'bh': .4, 'lx': -60, 'ly': 70, 'rx': 60, 'ry': 70}, [
    (B1 - .3, dict(lx=-110, ly=-90, lg=.15), .15), (B1 + .3, dict(lx=-60, ly=70, lg=.55, ms=1, mw=.5), .25),
    (FASTER, dict(py=-.2, brow=.8, bh=.9, ms=.6), .25), (B2 - .3, dict(lx=-110, ly=-90, lg=.15, ms=1, mw=.5, open=1.2), .12), (B2 - .05, dict(lx=-100, ly=-75), .06), (B2 + .1, dict(lx=-110, ly=-90), .06),
    (B2 + .5, dict(lx=-60, ly=70, lg=.55, open=1.3, ms=.9), .25), (MOMAT - .4, dict(**R_, open=1.1, py=0), .3),
    (STOPRUN + .2, dict(**L_, open=1.5, brow=1, bh=1, ms=-.4, mo=.4, lx=-60, ly=-150, rx=60, ry=-150, lg=.1, rg=.1), .12),
    (CRASH + .4, dict(mo=0, ms=.2, open=1.2, lx=-60, ly=70, rx=60, ry=70, lg=.55, rg=.55), .3), (HOPOFF - .1, dict(crouch=.2), .1), (HOPOFF + .35, dict(crouch=0), .2),
    (CATSAY - .2, dict(lx=-170, ly=-40, lg=.1, open=1, ms=.6, mw=.4, brow=.5, py=.2), .25), (CATSAY + 1.6, dict(lx=-60, ly=70, lg=.55), .3),
    (SHOW, dict(open=.7, ms=.9, py=0), .3), (TIP + .3, dict(open=1.4, brow=.9, bh=1, ms=-.1, mo=.3), .15), (TIP + 1.0, dict(mo=0, open=.65, ms=.5, mw=.36, brow=.2, py=.3), .3)])
MK = Track({**BASE, **L_, 'open': 1, 'ms': .85, 'mw': .44, 'brow': .5, 'bh': .5, 'rx': 120, 'ry': -40, 'rg': .5}, [
    (COOK - .1, dict(rx=-120, ry=-60, brow=.8, bh=.8, ms=1, mw=.5, open=1.15), .2),
    (STOPRUN + .3, dict(open=1.5, brow=1, bh=1, ms=-.3, mo=.4, rx=-60, ry=-20, lean=.05), .12), (CRASH + .5, dict(mo=0, open=.6, ms=-.2, brow=-.3, bh=.1), .3),
    (CATON + .5, dict(open=.75, ms=.2, py=.3), .3), (MOMGO - .2, dict(rx=40, ry=-20), .3), (STOPB - .2, dict(lx=-150, ly=-90, lg=.15), .12), (STOPB + .4, dict(lx=-60, ly=80, lg=.55), .3),
    (TIP + .3, dict(open=1.25, brow=.6, ms=.6), .2), (TIP + 1.1, dict(open=.6, ms=.5, mw=.38, brow=-.1, py=.3), .3)])
def fin(P, who, t, W_, sw=1.0):
    ft, w, bob, sg, v = W_(t) if W_ else ([(0, 0), (0, 0)], 0, 0, 0, 0); p = dict(P); p['mo'] = max(p['mo'], talk(who, t) * .62); p['dy'] += (6 * bob - 3 * w) * (1 if who != 'KID' else .8); p['sq'] += .007 * math.sin(t * 2.3 + ord(who[0])) * (1 - w)
    if sw and p['ly'] > 45: p['lx'] += 46 * sg * sw; p['ly'] -= 10 * abs(sg) * sw
    if sw and p['ry'] > 45: p['rx'] -= 46 * sg * sw; p['ry'] -= 10 * abs(sg) * sw
    o = {'MOM': 0, 'KID': 1.3, 'DAD': 2.2}[who]; b = (t + o) % 2.9
    if b < .13 and .5 < p['open'] < 1.3: p['open'] *= abs(b / .065 - 1)
    return p, ft, sg
def land(t, ts, a=.15):
    return sum(-a * math.exp(-(t - t0) * 9) * math.cos((t - t0) * 26) for t0 in ts if t0 < t < t0 + .6)
def dad_p(t):
    x, y, m = dad_pos(t)
    if m == 'run': p, ft, sg = fin(DK(t), 'DAD', t, WDR, 0)
    elif m == 'walk': p, ft, sg = fin(DK(t), 'DAD', t, WDW, 1)
    else: p, ft, sg = fin(DK(t), 'DAD', t, None, 0)
    if m == 'run' and t < LOOKC + .3:                                                    # pumping arms
        p['lx'] += 60 * sg; p['ly'] -= 30 * abs(sg); p['rx'] -= 60 * sg if t < EASY - .1 or t > EASY + 1.2 else 0; p['lean'] += .04 * abs(sg)
        if B2 < t: p['mo'] = max(p['mo'], .35 + .1 * math.sin(t * 20)); p['dy'] += 5 * math.sin(t * 17)
    if m == 'slide': p['lean'] += .06 * math.sin(t * 30); ft = [(-40, 0), (30, 0)]
    if m == 'fly': p['crouch'] = .45; p['lean'] = -.6
    p['sq'] += land(t, (CRASH,), .17) + land(t, (UNDIE + .45,), .1)
    return p, ft
def kid_p(t):
    p, ft, sg = fin(KK(t), 'KID', t, None, 0)
    if 13.0 < t < HOPOFF: p['dy'] += -18 * abs(math.sin((t - 13) * 9))                     # bouncing on the pouf
    p['sq'] += land(t, (HOPOFF + .35,), .15); return p, ft
def mom_p(t):
    p, ft, sg = fin(MK(t), 'MOM', t, WM if mom_walking(t) else None, .6)
    if 15.6 < t < 17.3: p['mo'] = max(p['mo'], .1 + .1 * math.sin(t * 14))                # chewing a cookie
    return p, ft
def lag(ch, pf, xf, t, yf=lambda t: 0):
    a = geom(ch, pf(t)[0], xf(t), yf(t))['head']; b = geom(ch, pf(t - .07)[0], xf(t - .07), yf(t - .07))['head']; return (b[0] - a[0]) / 110, (b[1] - a[1]) / 110
def mhead(t): return geom(MOM, mom_p(t)[0], mom_x(t), 0)['head']
def khead(t): return geom(KID, kid_p(t)[0], kid_x(t), kid_y(t))['head']
def dhead(t): return geom(DAD, dad_p(t)[0], dad_x(t), dad_y(t))['head']
def dhands(t): return hands_world(DAD, dad_p(t)[0], dad_x(t), dad_y(t))
def mhands(t): return hands_world(MOM, mom_p(t)[0], mom_x(t), 0)
def dad_rot(t):
    if LAUNCH < t < CRASH: return -2 * math.pi * ease((t - LAUNCH) / (CRASH - LAUNCH)) * .85 - .3 * math.sin(math.pi * (t - LAUNCH) / (CRASH - LAUNCH))
    return 0

# ============================================================ the cat
def cat_at(t):
    """(x, y, mode, facing, phase)"""
    if t < CRASH: return BASK - 10, -250, 'curl', 1, 0
    if t < CRASH + .55: x, y, u = arc(t, CRASH, CRASH + .55, (BASK - 10, -250), (-640, 10), 380); return x, y, 'fly', 1, 0
    if t < 14.2: return -640, 10, 'stand', 1, 0
    if t < CATON - .35: x = lerp(-640, TM0 - 40, ease((t - 14.2) / (CATON - .35 - 14.2))); return x, 10, 'trot', 1, (t - 14.2) * 2.2
    if t < CATON: x, y, u = arc(t, CATON - .35, CATON, (TM0 - 40, 10), (-210, DECK), 120); return x, y, 'stand', 1, 0
    if t < STOPB + .5: return -210 + 6 * math.sin(t * 5), DECK, 'trot', 1, belt_d(t) / 250
    return -210, DECK, 'lie', 1, 0

# ============================================================ physics props (live from frame 1)
SHIRT_K = [(1, 'teal'), (0, 'yellow'), (2, 'navy'), (3, 'orange'), (0, 'brick')]
w = K.World(T, floor=24)
BOT0 = (TM1 - 37, -540)
w.body('bottle', [(-15, -40), (15, -40), (15, 40), (-15, 40)], *BOT0, .4, .35, hold=True)
w.body('band', [(-30, -10), (30, -10), (30, 10), (-30, 10)], -1000, 400, .2, .4, hold=True)
for k, (kind, cl) in enumerate(SHIRT_K): w.body(f'g{k}', [(-30, -16), (30, -16), (30, 16), (-30, 16)], BASK - 60 + 30 * k, -250, .3, .2, rough=.95, hold=True)
def _place(name, xy, v, wv=0):
    def go(): b = w.b[name]; b.hold = False; b.position = xy; b.velocity = v; b.angular_velocity = wv
    w.ev.append((BAND if name == 'band' else 0, go))
_place('band', (DADRUN - 30, -560), (-650, -900), -14)
BK = UNDIE + .45; _hd = (BASK - 33, -341); _ft = BK - STOPRUN - .15; w.kick(STOPRUN + .15, 'bottle', (_hd[0] - BOT0[0]) / _ft, (_hd[1] - 135 - BOT0[1] - 1600 * _ft * _ft) / _ft, 6); w.ball(_hd[0], _hd[1], 95, CRASH + .3, BK + .5)
for k in range(len(SHIRT_K)): w.kick(CRASH + .02 * k, f'g{k}', (-520, -260, 120, 380, 620)[k], -1150 - 160 * (k % 3), (-8, 6, -5, 9, -7)[k])
import pymunk
_wl = pymunk.Segment(w.s.static_body, (-1330, -2000), (-1330, 100), 20); _wl.elasticity = .3; w.s.add(_wl)
w.bake()
def _hitcheck():
    """where does the bottle come down? (printed, not trusted to one frame)"""
    L = w.tr['bottle']; i = next((k for k in range(int(CRASH / w.dt), len(L) - 1) if L[k + 1][1] < L[k][1] - .5 and L[k][1] > -400), None); return i
def bottle_at(t): return w.at('bottle', t)
UND0 = BASK + 40
def undies_at(t):
    if t < CRASH: return BASK + 30, -275, 0, 'heap'
    if t < CRASH + .5: x, y, u = arc(t, CRASH, CRASH + .5, (BASK + 30, -275), (dhead(CRASH + .6)[0], dhead(CRASH + .6)[1] - DAD['R'] * .95), 300); return x, y, 9 * u, 'fly'
    if t < TIP - .6: return None
    hl = dhands(t)
    if t < TIP + .2: return hl[1][0], hl[1][1] - 30, 0, 'hand'
    return None

# ============================================================ draped laundry at the end
DRAPE = [((-260, -330), 0, 'teal', 1), ((-150, -330), .1, 'yellow', 0), ((-40, -328), -.05, 'brick', 2), ((40, -326), .05, 'orange', 3), ((TM1 + 60, -560), .3, 'navy', 1),
         ((-120, DECK - 30), .0, 'paper', 3), ((TM1 + 100, -610), -.2, 'brick', 4)]
def drape(c, t):
    if t < TIP: return
    for i, ((x, y), r, cl, kind) in enumerate(DRAPE):
        t0 = TIP + .04 * i; u = clamp((t - t0) / .45); sx, sy = -560 + 60 * (i % 3), -820
        px, py = lerp(sx, x, ease(u)), lerp(sy, y, u * u) - 120 * math.sin(math.pi * u); s = 1 + .14 * math.exp(-(t - t0 - .45) * 9) * math.cos((t - t0 - .45) * 26) * (t > t0 + .45)
        if kind == 4: undies(c, px, py + 20, r * u, 1.0); continue
        if y < -300: towel(c, px, py, cl, 96 + 12 * (i % 2), 140 * min(1, .3 + u) * s, r * u, math.sin(t * 2 + i) * .1)
        else: garment(c, kind, px, py, r + 6 * (1 - u), cl, 1.1)

# ============================================================ camera
CAMX = [(0, -150), (B1, -160), (EASY + 1, -150), (B2, -130), (8.6, -130), (MOMIN + .5, 160), (COOK + .8, 240), (STOPRUN, 0), (LAUNCH, -380), (CRASH, -580), (13.7, -560),
        (14.6, -380), (17.0, -380), (SHOW + .6, -480), (MOMGO + .6, -320), (STOPB + .3, -260), (CLIMB + .3, -420), (CARRY + .5, -380), (TIP, -260), (TIP + 1.0, -130), (T, -120)]
CAMZ = [(0, 1.02), (B1, 1.05), (EASY + 1, 1.0), (B2, 1.0), (8.6, .98), (MOMIN + .5, .96), (COOK + .8, .97), (STOPRUN, .96), (LAUNCH, .94), (CRASH, .94), (13.7, .97),
        (14.6, .87), (17.0, .87), (SHOW + .6, .94), (MOMGO + .6, .92), (STOPB + .3, .92), (CLIMB + .3, .92), (CARRY + .5, .94), (TIP, .94), (TIP + 1.0, 1.0), (T, 1.02)]
HITS = ((B1, .04), (CRASH, .12), (UNDIE + .45, .06), (TIP + .45, .05))
PUNCH = ((B1, .05), (B2, .04), (CRASH, .11), (UNDIE + .45, .06), (TIP + .45, .05))
STOPS = [(CRASH, .20), (UNDIE + .45, .10)]
ZOOM = .96
def camera(t):
    z = spline(t, CAMZ) * ZOOM; q = sum(a * math.exp(-(t - t0) * 7) for t0, a in HITS if t >= t0); z *= 1 + .014 * q + sum(a * spring(t - t0, .08, .5) * math.exp(-(t - t0) * 3.2) for t0, a in PUNCH if t >= t0); y = -640 / z
    cx = clamp(spline(t, CAMX) + 5 * math.sin(t * .7), X0 + 545 / z, X1 - 545 / z); sx, sy = K.shake(t, ((CRASH, .9), (UNDIE + .45, .45), (TIP + .45, .35)))
    return Cam(cx, y, z, sx, sy)

# ============================================================ fx
def fx(c, t):
    def rays(t0, x, y, r0, r1, n=9, cl='yellow', d=.32, a0=-2.9, a1=-.24):
        u = (t - t0) / d
        if 0 < u < 1:
            for k in range(n): a = lerp(a0, a1, k / (n - 1)); p0 = lerp(r0, r1, ease(u)); p1 = lerp(r0, r1, ease(min(1, u * 1.7))) + 10; [ln(c, [(x + p0 * math.cos(a), y + p0 * math.sin(a)), (x + p1 * math.cos(a), y + p1 * math.sin(a))], w_ * (1 - u * .6), q) for w_, q in ((15, 'ink'), (8, cl))]
    def dust(t0, x, y, n=8, s=1, d=.55, cl='paper'):
        u = (t - t0) / d
        if 0 < u < 1:
            for k in range(n): r = random.Random(k + int(t0 * 10)); a = -math.pi * r.random(); q = 110 * s * (1 - (1 - u) ** 2) * r.uniform(.5, 1.2); R = 26 * s * r.uniform(.5, 1) * (1 - u); ell(c, x + q * 1.6 * math.cos(a), y + q * .5 * math.sin(a), R + 3, R + 3); fill(c, 'ink', .6 * (1 - u)); ell(c, x + q * 1.6 * math.cos(a), y + q * .5 * math.sin(a), R, R); fill(c, cl, .9)
    rays(CRASH, BASK, -260, 130, 250, 11, 'yellow', .4, -3.1, -.05); rays(B1, TM1 + 130, -580, 40, 90, 6, 'paper', .3, -2.6, -.5); rays(B2, TM1 + 130, -560, 40, 90, 6, 'paper', .3, -2.6, -.5)
    hd = dhead(UNDIE + .45); rays(UNDIE + .45, hd[0], hd[1] - 60, 70, 130, 7, 'paper', .3); rays(STOPB, TM1 + 150, -540, 40, 80, 5, 'paper', .3, -2.6, -.5)
    dust(CRASH, BASK, 0, 10, 1.1); dust(TIP + .45, -100, -60, 8, .8)
    if B2 < t < STOPRUN:                                                                    # sweat drops
        h = dhead(t)
        for k in range(3): v = ((t - B2) * 1.6 + k / 3) % 1; ell(c, h[0] - 70 - 90 * v, h[1] - 50 + 120 * v * v, 8, 11); fill(c, mix('teal', 'paper', .5), 1 - v)
    if B2 + .2 < t < STOPRUN or CATON < t < STOPB:                                           # speed lines off the belt
        for k in range(3): ln(c, [(TM0 - 30 - 40 * k, DECK - 10 - 30 * k), (TM0 - 140 - 60 * k, DECK - 10 - 30 * k)], 6, 'ink', .45)

# ============================================================ frame
BG = None
def render_t(t, tc=None):
    global BG
    if BG is None: BG = world()
    cam = camera(t); t = t if tc is None else tc; z = cam.z; x0, y0 = cam.cx - (W / 2 + cam.sx) / z, cam.cy - (H / 2 + cam.sy) / z; k = SC / z; M_ = np.float32([[k, 0, (x0 - X0) * SC], [0, k, (y0 - TOP + 60) * SC]]); out = cv2.warpAffine(BG, M_, (W, H), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE).astype(np.float32); vis = lambda a, b: b > cam.cx - 620 / z and a < cam.cx + 620 / z
    def lay(fn, a, b, c_, d, **kw):
        if vis(a, c_): L = Layer(cam, a, b, c_, d); fn(L.c); L.paint(out, **kw)
    prop = dict(rim=.24, shade=.2, lit=1.0)
    glow(out, cam, WIN[0] + 330, WIN[1] + WIN[3] - 190, 200, 'yellow', .16); glow(out, cam, DOORK[0] + 110, -450, 320, 'yellow', .10)
    # ---- the basket (back + heap), the treadmill back, the cat on the belt
    dp_, df_ = dad_p(t); dx_, dy_, dm = dad_pos(t)
    bx = BASK if t < CARRY else None
    if bx is not None:
        heap = 1.0 if t < CRASH else .45
        lay(lambda c: (basket(c, bx, 0, 'back'), basket(c, bx, 0, 'heap', heap)), bx - 160, -420, bx + 160, 20, **prop)
    lay(lambda c: tread_back(c, t), TM0 - 60, -620, TM1 + 160, DECK + 70, **prop)
    ca = cat_at(t)
    if ca[2] in ('curl',) or (ca[2] in ('trot', 'lie', 'stand') and ca[1] < -20): lay(lambda c: cat(c, ca[0], ca[1], ca[2], t, ca[3], ca[4]), ca[0] - 200, ca[1] - 220, ca[0] + 200, ca[1] + 40, **prop)
    # ---- Mom (back, right)
    if t > MOMIN - .1:
        mp, mf, mx = *mom_p(t), mom_x(t); soft_shadow(out, cam, mx, 6, 110, 18, .3)
        def mom_draw(c):
            draw_char(c, MOM, mp, mx, 0, mf, lag(MOM, mom_p, mom_x, t))
            hr = hands_world(MOM, mp, mx, 0)[1]
            if t < MOMGO + .3: plate(c, hr[0] - 10, hr[1] - 20)
        lay(mom_draw, mx - 520, -1150, mx + 560, 140, **prop)
    elif t < MOMIN: pass
    # ---- Dad
    def dad_draw(c):
        r = dad_rot(t)
        if r: g = geom(DAD, dp_, dx_, dy_); cx_, cy_ = g['sp'][3]; c.save(); c.translate(cx_, cy_); c.rotate(r); c.translate(-cx_, -cy_)
        hold = None
        if CARRY <= t < TIP + .3:
            hp = basket_held(t); hold = {'l': (hp[0] - 120, hp[1] - 150), 'r': (hp[0] + 120, hp[1] - 150)}
        draw_char(c, DAD, dp_, dx_, dy_, df_, lag(DAD, dad_p, dad_x, t, dad_y), hold=hold, hat=dad_hat(t), back=LIFTB - .2 < t < TIP + .4)
        if BAND > t: g = geom(DAD, dp_, dx_, dy_); h = g['head']; c.save(); c.translate(*h); c.rotate(g['ha']); ell(c, 0, -DAD['R'] * .62, DAD['R'] * .98, DAD['R'] * .22); stroke(c, 16); ell(c, 0, -DAD['R'] * .62, DAD['R'] * .98, DAD['R'] * .22); stroke(c, 9, 'yellow'); c.restore()
        if r: c.restore()
    if dm != 'sit': soft_shadow(out, cam, dx_, (DECK if dm in ('run', 'slide') else 0) + 6, 120, 18, .3)
    lay(dad_draw, dx_ - 600, dy_ - 1100, dx_ + 600, dy_ + 600, **prop)
    # ---- basket front (Dad sits in it), carried basket
    if bx is not None: lay(lambda c: basket(c, bx, 0, 'front'), bx - 160, -230, bx + 160, 20, **prop)
    if CARRY <= t < T:
        hp = basket_held(t); rr = hp[2]
        def cb(c): c.save(); c.translate(hp[0], hp[1]); c.rotate(rr); basket(c, 0, 0, 'back'); basket(c, 0, 0, 'heap', 1.0 if t < TIP else 0); basket(c, 0, 0, 'front'); c.restore()
        lay(cb, hp[0] - 300, hp[1] - 300, hp[0] + 300, hp[1] + 300, **prop)
    # ---- the near side of the treadmill, the cat on the floor, physics props, laundry
    lay(lambda c: tread_front(c, t), TM0 - 60, -640, TM1 + 220, DECK + 40, **prop)
    if not (ca[2] == 'curl' or (ca[2] in ('trot', 'lie', 'stand') and ca[1] < -20)): lay(lambda c: cat(c, ca[0], ca[1], ca[2], t, ca[3], ca[4]), ca[0] - 220, ca[1] - 260, ca[0] + 220, ca[1] + 60, **prop)
    def phys(c):
        x, y, a = bottle_at(t); bottle(c, x, y, a)
        if t > BAND: x, y, a = w.at('band', t); sweatband(c, x, y, a)
        for k, (kind, cl) in enumerate(SHIRT_K):
            if t > CRASH: x, y, a = w.at(f'g{k}', t); garment(c, kind, x, y, a, cl)
        u = undies_at(t)
        if u: undies(c, u[0], u[1], u[2])
        drape(c, t)
    lay(phys, cam.cx - 700, -1600, cam.cx + 700, 200, **prop)
    # ---- the kid on the pouf (front)
    lay(lambda c: pouf(c, POUF), POUF - 120, -140, POUF + 120, 20, **prop)
    kp, kf_ = kid_p(t); kx, ky = kid_x(t), kid_y(t); soft_shadow(out, cam, kx + 10, (ky if ky < -60 else 0) + 6, 80, 18, .35)
    lay(lambda c: draw_char(c, KID, kp, kx, ky, kf_, lag(KID, kid_p, kid_x, t, kid_y)), kx - 420, ky - 800, kx + 440, ky + 140, **prop)
    L = Layer(cam, cam.cx - 700, cam.cy - 1100, cam.cx + 700, cam.cy + 1100); fx(L.c, t); L.paint(out, rim=0, shade=0)
    return np.clip(out, 0, 255)
def basket_held(t):
    """(x, y, rot) of the carried basket's bottom-middle"""
    h0 = (BASK, 0)
    if t < CARRY + .3: u = ease((t - CARRY) / .3); p = blend(h0, (dad_x(t) + 150, -140), u); return p[0], p[1], 0
    if t < LIFTB: return dad_x(t) + 150, -140, 0
    if t < TIP: u = ease((t - LIFTB) / (TIP - LIFTB)); return dad_x(t) + 150 + 40 * u, lerp(-140, -500, u), 0
    if t < TIP + .4: u = ease((t - TIP) / .4); return dad_x(t) + 190 + 60 * u, -500, 2.3 * u
    if t < TIP + 1.0: u = ease((t - TIP - .4) / .6); return lerp(dad_x(t) + 250, -760, u), lerp(-500, 0, u), lerp(2.3, 0, u)
    return -760, 0, 0
def dad_hat(t):
    if not CRASH + .5 <= t < TIP - .6: return None
    def h(c, R): undies(c, 0, -R * .95, 0, 1.15)
    return h

# ============================================================ comic words
def comic_words(c, t):
    cam = camera(t); hf = dict(KID=(khead, KID), MOM=(mhead, MOM), DAD=(dhead, DAD))
    for a, b, s in TAGS:
        if a <= t < b: tag(c, s, (t - a) * SLOW, (b - a) * SLOW)
    for a, b, s, who, rot, size in SFXW:
        if a <= t < b:
            if who in ('b1', 'b2'): x, y = cam.px(TM1 + 160, -740)
            elif who == 'cr': x, y = cam.px(BASK + 80, -560)
            elif who == 'bk': h = dhead(a); x, y = cam.px(h[0] + 140, h[1] - 220)
            else: x, y = cam.px(-60, -700)
            sfx_word(c, x, y, s, (t - a) * SLOW, (b - a) * SLOW, rot, size)
    for who, a, b, s, shout in BUBBLES:
        if a <= t < b:
            f, ch = hf[who]; h = f(t); up = ch['R'] * 1.25 + (70 if who == 'DAD' and UNDIE < t < TIP else 0); x, y = cam.px(h[0], h[1] - up)
            bubble(c, x, y, s, (t - a) * SLOW, (b - a) * SLOW, shout)
FASTS = ((B1, B1 + .6), (B2, STOPRUN), (STOPRUN + .2, CRASH + .3), (HOPOFF, HOPOFF + .4), (TIP, TIP + .6), (CATON - .4, CATON))
VIG = None
def render(f, subs=True):
    global VIG
    t = f / FPS / SLOWF; fast = any(a <= t < b for a, b in FASTS); st = 1 if fast else 2; q = (f // st) * st / FPS / SLOWF; tc = K.warp(q, STOPS); fz = K.frozen(t, STOPS)
    A = render_t(t, tc)
    if fast and not fz: A = .8 * A + .2 * render_t(t, max(0, tc - .8 / FPS / SLOWF))
    if fz: A = cv2.warpAffine(A.astype(np.float32), np.float32([[1, 0, 7 * fz * (1 if f % 2 else -1)], [0, 1, 0]]), (W, H), borderMode=cv2.BORDER_REPLICATE)
    if VIG is None: X, Y = np.meshgrid(np.linspace(-1, 1, W), np.linspace(-1, 1, H)); VIG = (1 - .16 * np.clip(np.hypot(X * .85, Y * .95) - .5, 0, 1) ** 1.3)[..., None].astype(np.float32)
    build = clamp((t - B2) / 3) * (t < CRASH + .3); dead = clamp((t - CRASH - .5) / .8) * (t < CLIMB); G = K.grade(A, f, VIG, warm=build - .5 * dead, sat=1 + .08 * build - .06 * dead)
    k0 = int(math.ceil(CRASH * FPS * SLOWF)); hit = 0 <= f - k0 < 2
    if hit: g = cv2.GaussianBlur(G.mean(2), (0, 0), 1.5); G = np.where((g < np.percentile(g, 13))[..., None], np.array(C['ink'][::-1]) * 255, np.array(mix('yellow', 'paper', .35)[::-1]) * 255).astype(np.uint8)
    out = np.dstack([G, np.full((H, W, 1), 255, np.uint8)]).copy(); s = cairo.ImageSurface.create_for_data(out, cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
    if hit:
        px, py = camera(t).px(BASK, -200); c.set_source_rgb(*C['ink'])
        for k in range(28): a = k / 28 * 2 * math.pi + .1 * (k % 3); poly(c, [(px + 430 * math.cos(a), py + 430 * math.sin(a)), (px + 1400 * math.cos(a + .018), py + 1400 * math.sin(a + .018)), (px + 1400 * math.cos(a - .018), py + 1400 * math.sin(a - .018))]); c.fill()
    if subs: comic_words(c, t)
    s.flush(); return out

# ============================================================ voices (English cast, Kokoro; see vo/make_vo.py)
VO = []
def load_vo():
    import soundfile as sf
    global VO
    if os.path.exists('vo/treadmill/0.wav'):
        VO = [(w_, max(.06, a * SLOWF + .10), sf.read(f'vo/treadmill/{i}.wav')[0]) for i, (w_, a, *_) in enumerate(BUBBLES)]
        def talk2(who, t):
            m = 0
            for w_, t0, a in VO:
                i = int((t * SLOWF - t0 + .02) * 48000)
                if w_ == who and 0 <= i < len(a): m = max(m, min(1.1, (float(np.sqrt((a[max(0, i - 900):i + 900] ** 2).mean())) / .17) ** .8 * 1.1))
            return m
        globals()['talk'] = talk2
load_vo()
if __name__ == '__main__':
    m = sys.argv[1]
    if m == 'mix':
        import soundfile as sf
        from scipy.signal import butter, sosfilt
        a = sf.read('out/tm_raw.wav')[0]; SR = 48000; y = np.zeros(len(a)); d = np.zeros(len(a))
        for w_, t0, q in VO: i = int(t0 * SR); q = q[:len(y) - i]; y[i:i + len(q)] += q; d[i:i + len(q)] = 1
        d = np.clip(sosfilt(butter(1, 5, 'low', fs=SR, output='sos'), d), 0, 1); x = np.tanh(y[:, None] * 1.25 + a * .6 * (1 - .5 * d)[:, None]); sf.write('out/tmv_raw.wav', x, SR)
        for w_, t0, q in VO:
            i, j = int(t0 * SR), int(t0 * SR) + len(q); v = 20 * np.log10(np.sqrt((y[i:j] ** 2).mean()) * 1.25); b = 20 * np.log10(np.sqrt(((a[i:j] * .6 * .5) ** 2).mean()) + 1e-9); print(w_, round(t0, 2), 'voice over bed dB', round(v - b, 1))
        I = float(subprocess.run('ffmpeg -nostdin -i out/tmv_raw.wav -af loudnorm=print_format=json -f null -'.split(), capture_output=True, text=True).stderr.split('"input_i" : "')[1].split('"')[0])
        subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', 'out/tmv_raw.wav', '-af', f'volume={-18 - I}dB,alimiter=limit=0.89:level=false', 'out/TREADMILL_audio.wav'], check=True); print('gain', -18 - I)
    elif m == 'check':
        print('hits', len(w.hits)); hd = dhead(UNDIE + .6)
        for tt in np.arange(STOPRUN, UNDIE + 1.2, .1): x, y, a = bottle_at(tt); print(round(tt, 2), 'bottle', round(x), round(y), ' dad head', [round(v) for v in dhead(tt)])
    elif m == 'test':
        L = [cv2.resize(render(int(round(float(x) * FPS * SLOWF)))[..., :3], (360, 640), interpolation=cv2.INTER_AREA) for x in sys.argv[2:]]; n = 6; L += [L[0] * 0] * (-len(L) % n)
        cv2.imwrite('out/tm_sheet.jpg', np.vstack([np.hstack(L[i:i + n]) for i in range(0, len(L), n)]))
    elif m == 'chunk':
        p = subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgra -s 1080x1920 -r {FPS} -i - -c:v libx264 -preset veryfast -crf 16 -tune animation -pix_fmt yuv420p {sys.argv[2]}'.split(), stdin=subprocess.PIPE); [p.stdin.write(render(f).tobytes()) for f in range(int(sys.argv[3]), int(sys.argv[4]))]; p.stdin.close(); p.wait()
    else:
        world(); n = 8; st = -(-N // n); jobs = [(i, i * st, min(N, (i + 1) * st)) for i in range(n)]; run = []; env = dict(os.environ, CHUNK='1', OMP_NUM_THREADS='1')
        for i, a, b in jobs:
            while sum(q.poll() is None for q in run) >= (os.cpu_count() or 2): __import__('time').sleep(.5)
            run.append(subprocess.Popen([sys.executable, __file__, 'chunk', f'out/_t{i}.mp4', str(a), str(b)], env=env))
        assert all(q.wait() == 0 for q in run); open('out/_t.txt', 'w').writelines(f"file '_t{i}.mp4'\n" for i in range(n))
        subprocess.run(f'ffmpeg -nostdin -v error -y -f concat -safe 0 -i out/_t.txt -i out/TREADMILL_audio.wav -map 0:v -map 1:a -c:v libx264 -preset veryfast -crf 20 -tune animation -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart {sys.argv[2]}'.split(), check=True); print('done')
