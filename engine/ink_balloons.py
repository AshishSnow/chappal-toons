"""INK 4/5: "Pfft. EASY." (BALLOONS) - DAD SAID EASY #2. New Year's Eve party prep: Dad is red-faced, cheeks puffed, blowing up an
orange balloon; the kid on the sofa holds out a little hand pump: "Dad. Use the PUMP." - "Pfft. EASY." - thumbs up... he lets go:
FFFRRRT! the balloon zigzags round the room and lands limp on the kid's head. Dad starts a new one: puff... puff... while the kid
pumps out balloon after balloon (pff pff pff, tied to the sofa arm). "Want the pump?" - "NEVER!" Dad goes red, purple, dizzy. RE-HOOK:
one last giant breath, his heels leave the floor, the balloon is bigger than he is. "EASY!!" He backs away proudly, eyes shut, the
balloon held high... straight into the tall cactus: BANG!! (impact frame + hit-stop), hair blown up, rubber shreds rain, the HAPPY
NEW YEAR garland drops on his head, the party cups fly. "...pump?" - "Bad balloon." Mom walks in from the kitchen, takes ONE breath:
FWOOMP - a perfect yellow balloon, tied, BOINK on Dad's head. "Here." Held beat. Dad: "I loosened it for you." Mom walks out; Dad
puffs his cheeks on a new orange balloon -> frame-1 pose -> loop. One take. Hall lamp (-1250) | sofa (-820..-180) | window (-150..270)
| garland + tall cactus (900) | snack table (1080..1380) | kitchen arch (1480..1640). Floor y = 0. Rig + light: ink3.py. Toolkit: ink4.py."""
import sys, subprocess, os
from ink3 import *
import ink4 as K
from ink_stayup import bubble, sfx_word, tag
from ink_forgot import box, rect, ln, vgrad, star5_
from ink_midnight import party_hat
FPS = 30; T = 24.6; SLOWF = 1.12; N = int(T * SLOWF * FPS); SEAM = -80; TOP = -2000; X0, X1 = -1450, 1750; SC = 1.25
WIN = (-150, -1380, 420, 760); KX = -420; KY = -150; DX0 = 60; CACX = 900; CTOP = -690; TB0, TB1, TTOP = 1080, 1380, -300; MX1 = 770; ARM = (-180, -360)
PINCH, REL, LANDK = 1.1, 1.95, 4.4
GRAB2, BLOW2, RED0, NEVER, DIZ0, BIG0, BIG1, TIE, LIFT, WB0, BANG = 4.75, 5.3, 6.6, 9.3, 9.95, 10.6, 11.8, 11.85, 12.05, 12.55, 14.0
PUMPQ, BADB, MW0, MW1, MPULL, MB0, MB1, MTIE, MLIFT, BOP, LOOSE, MOUT0, MOUT1, NEW0, NEW1 = 15.3, 16.6, 17.0, 18.35, 18.45, 18.7, 19.15, 19.3, 19.65, 20.25, 21.6, 22.9, 24.3, 23.0, 23.55
KP = [(4.9, 6.1), (6.6, 7.8), (9.3, 10.5)]                                                   # the kid's three pump balloons
BUBBLES = [('KID', -.3, 1.15, 'Dad. Use the PUMP.', 0, 0), ('DAD', 1.25, 2.6, 'Pfft. EASY.', 0, 0), ('KID', 7.85, 9.15, 'Want the pump?', 0, 0), ('DAD', NEVER, NEVER + 1.05, 'NEVER!', 1, 0),
           ('DAD', LIFT + .05, LIFT + 1.3, 'EASY!!', 1, -330), ('KID', PUMPQ, PUMPQ + 1.2, '...pump?', 0, 60), ('DAD', BADB, BADB + 1.25, 'Bad balloon.', 0, -60), ('MOM', BOP + .1, BOP + 1.05, 'Here.', 0, 40),
           ('DAD', LOOSE, LOOSE + 1.6, 'I loosened it for you.', 0, -150)]
SFXW = [(REL + .05, REL + .65, 'FFFRRRT!', 'fr', -.08, 92), (BANG, BANG + .6, 'BANG!!', 'bg', .07, 128), (MB0, MB0 + .5, 'FWOOMP!', 'fw', -.06, 88), (BOP, BOP + .45, 'BOINK!', 'bk', .08, 80)]
TAGS = [(-.3, 2.6, "NEW YEAR'S EVE"), (MOUT0 - .2, T + .2, 'DAD SAID EASY #2')]
SLOW = .5
SFXW = [(a, b + .5, s_, w, r, z) for a, b, s_, w, r, z in SFXW]
def _syl(s): return max(1, sum(1 for w in s.replace('.', ' ').replace('?', ' ').replace('!', ' ').replace("'", '').split() for _ in range(1 + (len(w) > 5))))
LINES = []
for w_, a, b, s_, sh, _ in BUBBLES:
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
WHITE = mix('paper', (1, 1, 1), .55); WOOD = mix('orange', 'brick', .5)
LIL = mix(mix('navy', 'brick', .45), (1, 1, 1), .78); LIL2 = mix(mix('navy', 'brick', .45), (1, 1, 1), .7)                 # a NEW wall family: pale lilac
BAND = mix(mix('teal', 'navy', .35), (1, 1, 1), .66); FLOORC = mix(mix('paper', 'brick', .12), (1, 1, 1), .22); SOFA = mix('teal', 'navy', .35); CACT = mix('teal', 'yellow', .3)
TEAL2 = mix('teal', (1, 1, 1), .12)

# ============================================================ props
def balloon(c, x, y, r, cl, a=0., squash=0.):
    """centre (x, y), radius r; a = direction from the centre to the neck/knot"""
    if r < 3: return
    c.save(); c.translate(x, y); c.rotate(a - math.pi / 2)                                    # local +y = towards the neck
    c.scale(1 + squash * .5, 1 - squash); P = [(r * .92 * math.cos(u), r * math.sin(u) * (1 + .12 * (math.sin(u) > 0))) for u in np.linspace(0, 2 * math.pi, 24, endpoint=False)]
    inked(c, P, cl, max(4, min(7, r * .08)), k=.5); ell(c, -r * .35, -r * .38, r * .16, r * .28, .5); fill(c, (1, 1, 1), .55)
    poly(c, [(0, r * 1.08), (-r * .12 - 3, r * 1.2 + 4), (r * .12 + 3, r * 1.2 + 4)]); fill(c, cl, keep=True); stroke(c, 4); c.restore()
def knot(x, y, r, a): return x + r * 1.2 * math.cos(a), y + r * 1.2 * math.sin(a)
def limp(c, R, cl):
    """a flat rubber balloon draped over a head (head coords)"""
    P = [(-R * .95, -R * .55), (-R * .6, -R * 1.12), (0, -R * 1.25), (R * .6, -R * 1.1), (R * .9, -R * .6), (R * .82, -R * .2), (R * .55, -R * .55), (0, -R * .7), (-R * .5, -R * .5), (-R * .8, -R * .2)]
    inked(c, P, cl, 6, k=.5); ln(c, [(R * .82, -R * .25), (R * 1.0, R * .1)], 10); ln(c, [(R * .82, -R * .25), (R * 1.0, R * .1)], 5, cl)
def pump(c, x, y, plunge):
    """a little balloon pump held sideways; (x, y) = the tip on the right"""
    box(c, x - 150, y - 20, 120, 40, 'yellow', 6); box(c, x - 34, y - 9, 34, 18, 'orange', 5)
    hx = x - 150 - 20 - 50 * plunge; ln(c, [(hx, y), (x - 150, y)], 10); ln(c, [(hx, y), (x - 150, y)], 4, WHITE); box(c, hx - 14, y - 34, 20, 68, 'orange', 6)
def cactus(c):
    x = CACX; inked(c, [(x - 95, -150), (x + 95, -150), (x + 72, 0), (x - 72, 0)], WOOD, 7, hard=True); box(c, x - 105, -172, 210, 34, mix(WOOD, 'paper', .2), 6)
    inked(c, [(x - 44, -170), (x - 48, CTOP + 70), (x - 30, CTOP + 10), (x, CTOP), (x + 30, CTOP + 10), (x + 48, CTOP + 70), (x + 44, -170)], CACT, 7, k=.4)
    inked(c, [(x - 44, -380), (x - 110, -390), (x - 130, -470), (x - 108, -540), (x - 84, -470), (x - 44, -450)], CACT, 6, k=.45)
    inked(c, [(x + 44, -300), (x + 106, -310), (x + 124, -400), (x + 102, -450), (x + 80, -380), (x + 44, -370)], CACT, 6, k=.45)
    for k in range(3): ln(c, [(x - 20 + 20 * k, CTOP + 40), (x - 20 + 20 * k, -190)], 3, mix(CACT, 'ink', .35), .7)
    for k in range(26):
        r_ = random.Random(k); yy = r_.uniform(CTOP + 20, -200); s = -1 if k % 2 else 1; xx = x + s * (44 + 6 * math.sin(yy)); ln(c, [(xx, yy), (xx + s * 16, yy - 8)], 3)
    for a in (-2.2, -1.57, -.9): ln(c, [(x + 12 * math.cos(a), CTOP + 14 + 12 * math.sin(a)), (x + 30 * math.cos(a), CTOP + 14 + 30 * math.sin(a))], 3)
    ell(c, x + 6, CTOP + 4, 14, 10); fill(c, 'orange', keep=True); stroke(c, 4)                       # a little flower on top
def cup(c, x, y, a):
    c.save(); c.translate(x, y); c.rotate(a); inked(c, [(-24, -36), (24, -36), (17, 36), (-17, 36)], 'orange', 5, hard=True); ln(c, [(-22, -20), (22, -20)], 5, 'yellow'); c.restore()
def garland(c, x, y, a, hang=True):
    """HAPPY NEW YEAR pennants on a string; the flags always hang down"""
    c.save(); c.translate(x, y); c.rotate(a); ln(c, [(-230, 0), (230, 0)], 6); c.restore()
    for k in range(7):
        u = -205 + 68 * k; px, py = x + u * math.cos(a), y + u * math.sin(a); cl = ('orange', 'yellow', 'teal', 'brick')[k % 4]
        poly(c, [(px - 28, py), (px + 28, py), (px, py + 66)]); fill(c, cl, keep=True); stroke(c, 5)
        c.select_font_face('Anton'); c.set_font_size(30); s = 'HAPPYNY'[k] if False else '2027!!!'[k] if k < 4 else ''; s = ['H', 'A', 'P', 'P', 'Y', '!', '!'][k]
        e = c.text_extents(s); c.move_to(px - e.width / 2 - e.x_bearing, py + 30); c.set_source_rgb(*col('ink')); c.show_text(s)

# ============================================================ the painted world (static)
def window_sky(c, x, y, w, h):
    vgrad(c, x, y, w, h, mix('teal', 'paper', .45), mix('yellow', 'paper', .55))
def window(c):
    x, y, w, h = WIN; box(c, x - 40, y - 40, w + 80, h + 80, WHITE, 8); window_sky(c, x, y, w, h)
    c.save(); c.rectangle(x, y, w, h); c.clip()
    for k in range(6):
        r = random.Random(k + 30); bx = x - 40 + k * 90; bh = r.uniform(120, 260); box(c, bx, y + h - bh, 80, bh + 10, mix(('brick', 'navy', 'teal')[k % 3], 'paper', .45), 5)
        rect(c, bx + 24, y + h - bh + 30, 30, 34, mix('yellow', 'paper', .4))
    c.restore()
    ln(c, [(x + w / 2, y), (x + w / 2, y + h)], 14); ln(c, [(x + w / 2, y), (x + w / 2, y + h)], 7, WHITE); ln(c, [(x, y + h * .45), (x + w, y + h * .45)], 14); ln(c, [(x, y + h * .45), (x + w, y + h * .45)], 7, WHITE)
    box(c, x - 70, y + h + 20, w + 140, 30, WHITE, 7)
    for e in (-1, 1):                                                                       # teal curtains
        cx = x - 60 if e < 0 else x + w + 60; inked(c, [(cx - 70, y - 70), (cx + 70, y - 70), (cx + 40 + 30 * e, y + h + 110), (cx - 40 + 30 * e, y + h + 110)], mix('teal', 'paper', .35), 7, k=.3)
        for i in range(3): ln(c, [(cx - 40 + 40 * i, y - 60), (cx - 30 + 40 * i + 20 * e, y + h + 100)], 4, mix('teal', 'navy', .4), .5)
    ln(c, [(x - 160, y - 80), (x + w + 160, y - 80)], 12)
def sofa(c):
    x0, x1 = -820, -180; inked(c, [(x0 + 40, -560), (x1 - 40, -560), (x1 - 30, -170), (x0 + 30, -170)], SOFA, 8, k=.25)
    for i in range(2): box(c, x0 + 70 + 270 * i, -520, 240, 330, mix(SOFA, (1, 1, 1), .12), 5)
    box(c, x0 + 20, -190, x1 - x0 - 40, 120, mix(SOFA, (1, 1, 1), .08), 7)
    for e in (x0, x1): inked(c, [(e - 50, -360), (e + 50, -360), (e + 50, -70), (e - 50, -70)], SOFA, 8, k=.3); ell(c, e, -360, 54, 28); fill(c, mix(SOFA, (1, 1, 1), .15), keep=True); stroke(c, 7)
    for e in (x0 + 60, x1 - 60): box(c, e - 12, -70, 24, 70, WOOD, 5)
    inked(c, [(x1 - 150, -420), (x1 - 60, -440), (x1 - 70, -300), (x1 - 160, -290)], 'orange', 6, k=.3)        # a cushion
    inked(c, [(x0 + 90, -250), (x0 + 190, -265), (x0 + 200, -190), (x0 + 95, -185)], mix('yellow', 'paper', .2), 5, k=.3)    # the open pack of balloons
def lamp(c):
    x = -1180; ln(c, [(x, -40), (x, -900)], 14); ln(c, [(x, -40), (x, -900)], 6, mix('yellow', 'paper', .3)); box(c, x - 70, -40, 140, 40, WOOD, 6)
    inked(c, [(x - 110, -880), (x + 110, -880), (x + 70, -1060), (x - 70, -1060)], mix('yellow', 'paper', .35), 7, hard=True)
def table(c):
    for e in (TB0 + 30, TB1 - 30): box(c, e - 14, TTOP, 28, -TTOP, WOOD, 6)
    inked(c, [(TB0 - 20, TTOP - 12), (TB1 + 20, TTOP - 12), (TB1 + 26, TTOP + 70), (TB0 - 26, TTOP + 70)], 'yellow', 7, hard=True)
    for i in range(9): x = lerp(TB0, TB1, i / 8); ell(c, x, TTOP + 70, 16, 12); fill(c, 'orange', keep=True); stroke(c, 4)
    x = 1300; inked(c, [(x - 70, TTOP - 12), (x + 70, TTOP - 12), (x + 50, TTOP - 60), (x - 50, TTOP - 60)], 'teal', 6, hard=True)        # chips bowl
    for k in range(7): ell(c, x - 45 + 15 * k, TTOP - 66 - 8 * (k % 2), 13, 9); fill(c, 'yellow', keep=True); stroke(c, 3)
def paint_world():
    w, h = int((X1 - X0) * SC), int((620 - TOP + 60) * SC); s = cairo.ImageSurface(cairo.FORMAT_RGB24, w, h); c = cairo.Context(s); c.scale(SC, SC); c.translate(-X0, -(TOP - 60))
    vgrad(c, X0, TOP - 60, X1 - X0, SEAM - TOP + 60, LIL, LIL2)
    for i in range(int((X1 - X0) / 70) + 1):                                                 # small diamond wallpaper
        for j in range(18): xx, yy = X0 + 70 * i + 35 * (j % 2), TOP + 80 * j; poly(c, [(xx, yy - 9), (xx + 7, yy), (xx, yy + 9), (xx - 7, yy)]); fill(c, (1, 1, 1), .35)
    rect(c, X0, -600, X1 - X0, 520, BAND); ln(c, [(X0, -606), (X1, -606)], 12); ln(c, [(X0, -608), (X1, -608)], 5, WHITE)
    for i in range(int((X1 - X0) / 160) + 1): box(c, X0 + 160 * i + 20, -560, 120, 440, mix(BAND, (1, 1, 1), .2), 3)
    window(c); lamp(c)
    for k, (px, py, pw, ph, cl) in enumerate(((-560, -1050, 170, 130, 'teal'), (-860, -1180, 120, 150, 'orange'), (520, -880, 120, 100, 'yellow'), (1250, -1000, 160, 130, 'brick'))):
        box(c, px - pw / 2 - 14, py - ph / 2 - 14, pw + 28, ph + 28, WHITE, 6); rect(c, px - pw / 2, py - ph / 2, pw, ph, mix(cl, 'paper', .35)); ell(c, px, py + 6, pw * .22, ph * .22); fill(c, mix(cl, 'paper', .1))
    for nx in (GX - 260, GX + 260): ell(c, nx, GY - 70, 7, 7); fill(c, 'ink')                 # the nails the garland hangs on
    ax = 1480; box(c, ax - 20, -1120, 300, 1060, WHITE, 8); vgrad(c, ax, -1100, 260, 1040, mix('yellow', 'paper', .45), mix('orange', 'paper', .6))   # kitchen arch
    box(c, ax + 30, -660, 200, 24, WOOD, 6); [box(c, ax + 50 + 54 * i, -740, 36, 80, ('teal', 'brick', 'yellow')[i], 5) for i in range(3)]
    vgrad(c, X0, SEAM, X1 - X0, 700, mix(FLOORC, (1, 1, 1), .15), FLOORC)
    for j in range(9): yy = SEAM + 700 * (j / 9) ** 1.45; ln(c, [(X0, yy), (X1, yy)], 3, mix(FLOORC, 'brick', .3), .6)
    ln(c, [(X0, SEAM), (X1, SEAM)], 8)
    ell(c, -200, 30, 620, 62); fill(c, mix('teal', 'paper', .5), keep=True); stroke(c, 7); ell(c, -200, 30, 540, 48); stroke(c, 5, 'yellow')
    sofa(c); table(c)
    s.flush(); A = np.ndarray((h, s.get_stride() // 4, 4), np.uint8, s.get_data())[:, :w, :3].astype(np.float32)
    k = 8; gx, gy = np.meshgrid(np.arange(0, w, k) / SC + X0, np.arange(0, h, k) / SC + TOP - 60); L = np.zeros(gx.shape + (3,), np.float32); L[:] = (1.04, 1.03, 1.02)
    def pool(x, y, rx, ry, a, cl): d = np.hypot((gx - x) / rx, (gy - y) / ry); L[:] = L + (np.exp(-d * d * 1.6) * a)[..., None] * np.array(cl[::-1], np.float32)
    pool(60, -700, 700, 900, .1, (1, .95, .8)); pool(1560, -500, 450, 600, .07, (1, .9, .7)); pool(-1180, -900, 300, 400, .07, (1, .9, .65))
    L *= (1 - .07 * np.clip((-1300 - gy) / 450, 0, 1))[..., None]; L *= (1 - .13 * np.exp(-((gy - SEAM) / 30) ** 2))[..., None]
    n = np.random.default_rng(5).normal(0, 1, (h // 3 + 2, w // 3 + 2)).astype(np.float32); n = cv2.resize(cv2.GaussianBlur(n, (0, 0), 1.2), (w, h)) * 6
    A = A * cv2.resize(cv2.GaussianBlur(L, (0, 0), 3), (w, h), interpolation=cv2.INTER_CUBIC) + n[..., None]
    return np.clip(A, 0, 255).astype(np.uint8)
def world():
    f = 'out/world_balloons.npy'
    if not os.path.exists(f) or os.path.getmtime(f) < os.path.getmtime(__file__) and not os.environ.get('CHUNK'): np.save(f, paint_world())
    return np.load(f, mmap_mode='r')

# ============================================================ where everybody is
L_, R_, F_ = dict(yaw=-.75, px=-1), dict(yaw=.75, px=1), dict(yaw=0, px=0)
BOFF = (120, -840); RB = 235                                                                 # the giant balloon held overhead (offset from Dad's x), its radius
_dd = math.sqrt(RB ** 2 - (BOFF[1] - CTOP) ** 2); DEND = CACX - _dd - BOFF[0]                # Dad stops where the balloon meets the cactus tip
def dad_x(t): return glide(t, [(0, DX0), (WB0, DX0), (BANG, DEND), (T, DEND)])
def dad_y(t): return 0
def dad_walking(t): return WB0 - .05 < t < BANG + .02
def mom_x(t): return glide(t, [(0, X1 + 100), (MW0, X1 + 100), (MW1, MX1), (MOUT0, MX1), (MOUT1, X1 + 120), (T, X1 + 120)])
def mom_walking(t): return MW0 - .05 < t < MW1 + .1 or MOUT0 - .05 < t < MOUT1
WM = Walker(mom_x, T, MOM['cyc']); WD = Walker(dad_x, T, DAD['cyc'])
def puff(t):
    """Dad's cheeks: 0..1"""
    on = (t < PINCH - .05) or (BLOW2 < t < NEVER - .05) or (BIG0 + .1 < t < BIG1) or t > NEW1
    if not on: return 0
    if BLOW2 < t < NEVER: ph = ((t - BLOW2) / 1.1) % 1; return .55 + .45 * (ph < .75) * math.sin(math.pi * min(1, ph / .75)) ** .5
    return .9 + .1 * math.sin(t * 9)
def red(t):
    """0 normal, 1 red, 2 purple"""
    r = clamp((t - RED0) / 2.4) + clamp((t - 8.4) / 1) * .6 - clamp((t - NEVER) / .4) * .5 + clamp((t - BIG0) / .8) * 1.0 - clamp((t - TIE) / .6) * 2.1
    return clamp(r, 0, 2) * (t < BANG) + .35 * (t < PINCH)
DK = Track({**BASE, **L_, 'open': .55, 'ms': .2, 'mw': .3, 'brow': .7, 'bh': .2, 'py': .2, 'lean': -.04}, [
    (PINCH, dict(open=1.0, brow=.2, bh=.5, ms=.6, mw=.45, py=0), .2), (1.8, dict(open=.5, ms=1, mw=.55, brow=-.3, bh=.8, lean=.04), .2),
    (REL + .05, dict(open=1.75, brow=1, bh=1, mo=.35, py=-.6, lean=-.06), .1), (2.6, dict(yaw=-.4, px=1, py=-.9), .25), (3.2, dict(yaw=-.5, px=-1, py=-.5), .3), (3.8, dict(yaw=-.75, px=-1, py=-.2), .3),
    (LANDK + .1, dict(open=.6, brow=-.4, bh=.2, mo=0, ms=-.3, mw=.32, py=.3), .35), (GRAB2, dict(open=.9, ms=.3, py=0, lean=-.1), .2), (BLOW2 - .2, dict(lean=.06, sq=.04), .25),
    (BLOW2, dict(open=.55, brow=.7, bh=.2, ms=.2, mw=.3, py=.2, lean=-.04, sq=0), .2), (8.3, dict(open=.4, brow=.95), .4),
    (NEVER, dict(open=1.5, brow=1, bh=.1, ms=-.3, mw=.4, py=0), .1), (DIZ0, dict(open=.9, bh=.8, brow=.3, ms=-.2), .2),
    (BIG0 - .1, dict(lean=.12, sq=.05, open=1.2), .15), (BIG0 + .1, dict(lean=-.1, sq=-.02, open=1.85, brow=1, bh=1), .2), (BIG1 - .2, dict(dy=-34), .4),
    (TIE, dict(dy=0, open=1.0, brow=.2, bh=.5, lean=0, ms=.6, mw=.45), .12), (LIFT, dict(open=.25, ms=1, mw=.6, brow=-.2, bh=.9, py=-.4, lean=.05), .2),
    (BANG, dict(open=1.85, brow=1, bh=1, mo=.25, ms=-.1, py=0, lean=-.08), .06), (BANG + .9, dict(open=1.3, mo=0, ms=-.3, mw=.35, brow=.6, bh=.6), .4),
    (BADB - .3, dict(open=.6, brow=-.5, bh=.1, ms=-.2, py=.3), .4), (MW1 - .4, dict(yaw=.5, px=1, py=0, open=.9), .35), (MB0, dict(open=1.7, brow=1, bh=1, mo=.4), .12),
    (MB1 + .3, dict(open=1.1, mo=0, ms=-.3), .3), (BOP, dict(open=.2, brow=.6, bh=0, ms=-.5, mw=.3), .06), (BOP + .4, dict(open=.55, brow=-.4, bh=.1, ms=-.3, py=.2), .3),
    (LOOSE - .1, dict(yaw=.2, px=.6, py=-.2, open=.7, ms=1, mw=.6, brow=-.3, bh=1), .25), (NEW0, dict(**L_, open=.9, ms=.3, py=.1, lean=-.06), .3), (NEW1, dict(open=.55, ms=.2, mw=.3, brow=.7, bh=.2, py=.2, lean=-.04), .2)])
KK = Track({**BASE, 'yaw': .3, 'px': .6, 'crouch': .45, 'open': 1.2, 'ms': .4, 'mw': .45, 'brow': .4, 'bh': .5, 'py': -.1}, [
    (1.2, dict(open=1.0, ms=.2, brow=-.2, bh=.3), .3), (REL + .08, dict(open=1.6, brow=1, bh=1, mo=.3, py=-.9, px=.9), .12), (2.6, dict(yaw=.5, px=1, py=-1), .3), (3.3, dict(yaw=.4, px=.6, py=-1), .3), (3.9, dict(yaw=.1, px=-.3, py=-1), .3),
    (LANDK, dict(open=.2, mo=0, sq=0), .06), (LANDK + .3, dict(yaw=.3, px=.6, py=.2, open=.55, brow=-.6, bh=.1, ms=-.2, mw=.3), .35), (KP[0][0], dict(open=.8, ms=.5, brow=0, bh=.4, py=.3, px=.9), .3),
    (7.8, dict(px=.8, py=-.2, open=1.0, ms=.7, brow=-.2, bh=.6), .3), (NEVER + .1, dict(open=.6, brow=-.6, bh=.1, ms=-.2), .3), (BIG0 + .5, dict(open=1.7, brow=1, bh=1, mo=.45, py=-.8, ms=0), .15),
    (LIFT, dict(open=1.2, mo=.1, py=-.4, ms=.2), .3), (13.0, dict(px=1, yaw=.6, open=1.6, brow=1, bh=1, mo=.3, py=-.3), .25),
    (BANG, dict(open=.15, lean=-.2, mo=.2, brow=1, bh=0), .06), (BANG + .7, dict(open=1.4, lean=0, mo=0, ms=-.2), .3), (PUMPQ - .2, dict(open=.9, brow=.3, bh=.7, ms=.1, py=-.2), .3)])
MK = Track({**BASE, **L_, 'open': .8, 'ms': .4, 'mw': .45, 'brow': -.2, 'bh': .3}, [
    (MW1, dict(open=.6, brow=-.6, bh=.1, ms=-.1, py=.2), .3), (MPULL, dict(px=-1, py=.3), .2), (MB0 - .05, dict(open=.6, sq=.03), .1), (MB0 + .05, dict(open=.75, sq=0), .2),
    (MTIE, dict(py=.5, open=.6), .2), (MLIFT, dict(lean=-.18, py=.1), .3), (BOP, dict(lean=-.22, open=.5, brow=-.7, ms=-.1), .08), (BOP + .5, dict(lean=-.05, open=.6, ms=.3), .35),
    (22.3, dict(py=-1, px=.2, open=.75, brow=-.9, bh=.1), .3), (MOUT0, dict(**R_, py=0, lean=.05), .25)])
def fin(P, who, t, W_, sw=1.0):
    ft, w_, bob, sg, v = W_(t) if W_ else ([(0, 0), (0, 0)], 0, 0, 0, 0); p = dict(P); p['mo'] = max(p['mo'], talk(who, t) * .62); p['dy'] += (6 * bob - 3 * w_); p['sq'] += .007 * math.sin(t * 2.3 + ord(who[0])) * (1 - w_)
    if sw and p['ly'] > 45: p['lx'] += 46 * sg * sw; p['ly'] -= 10 * abs(sg) * sw
    if sw and p['ry'] > 45: p['rx'] -= 46 * sg * sw; p['ry'] -= 10 * abs(sg) * sw
    o = {'MOM': 0, 'KID': 1.3, 'DAD': 2.2}[who]; b = (t + o) % 2.9
    if b < .13 and .5 < p['open'] < 1.3: p['open'] *= abs(b / .065 - 1)
    return p, ft, sg
def land(t, ts, a=.15):
    return sum(-a * math.exp(-(t - t0) * 9) * math.cos((t - t0) * 26) for t0, *_ in ts if t0 < t < t0 + .6)
def dad_p(t):
    p, ft, sg = fin(DK(t), 'DAD', t, WD if dad_walking(t) else None, .3)
    if DIZ0 < t < BIG0: u = (t - DIZ0) / (BIG0 - DIZ0); p['tilt'] += .14 * math.sin(t * 11) * math.sin(math.pi * u); p['lean'] += .06 * math.sin(t * 7) * math.sin(math.pi * u)
    if puff(t) > 0: p['mo'] = 0
    p['sq'] += land(t, ((TIE + .05,), (BANG,), (BOP,)), .15) + land(t, ((BANG + .75,),), .08); return p, ft
def kid_p(t):
    p, ft, sg = fin(KK(t), 'KID', t, None, 0); p['sq'] += land(t, ((LANDK,), (BANG,)), .15)
    for a, b in KP:
        if a < t < b: p['dy'] += 4 * math.sin((t - a) * 2 * math.pi * 2)
    return p, ft
def mom_p(t):
    p, ft, sg = fin(MK(t), 'MOM', t, WM if mom_walking(t) else None, .3); p['sq'] += land(t, ((MW1 + .05,),), .08); return p, ft
def lag(ch, pf, xf, t, yf=lambda t: 0):
    a = geom(ch, pf(t)[0], xf(t), yf(t))['head']; b = geom(ch, pf(t - .07)[0], xf(t - .07), yf(t - .07))['head']; return (b[0] - a[0]) / 110, (b[1] - a[1]) / 110
def dhead(t): return geom(DAD, dad_p(t)[0], dad_x(t), 0)['head']
def mhead(t): return geom(MOM, mom_p(t)[0], mom_x(t), 0)['head']
def khead(t): return geom(KID, kid_p(t)[0], KX, KY)['head']
def dmouth(t):
    h = dhead(t); y = DK(t)['yaw']; return h[0] + y * 70, h[1] + 60
def mmouth(t):
    h = mhead(t); y = MK(t)['yaw']; return h[0] + y * 64, h[1] + 52

# ============================================================ balloons
def dad_balloon(t):
    """(x, y, r, angle to knot, colour) of the balloon in Dad's hands, or None"""
    if t < REL: r = 88 + 28 * clamp(t / PINCH) ** .8; m = dmouth(t); return m[0] - r * 1.15 - 8, m[1] - r * .08, r, -.07, 'orange'
    if t < GRAB2 + .2: return None
    if t < BLOW2: m = dmouth(t); return m[0] - 30, m[1] + 30, 14, 0., 'teal'
    if t < LIFT:
        if t < NEVER: k = (t - BLOW2) / 1.1; r = 20 + 22 * (math.floor(k) + min(1, (k % 1) / .75)) ** .92
        elif t < BIG0 + .1: r = 20 + 22 * ((NEVER - BLOW2) / 1.1) ** .92
        else: r0 = 20 + 22 * ((NEVER - BLOW2) / 1.1) ** .92; r = lerp(r0, RB, ease((t - BIG0 - .1) / (BIG1 - BIG0 - .1)) ** .8)
        m = dmouth(t); return m[0] - r * 1.15 - 6, m[1] - r * .1, r, -.08, 'teal'
    if t < BANG:
        m = dmouth(LIFT); a = (m[0] - RB * 1.15 - 6, m[1] - RB * .1); b = (dad_x(t) + BOFF[0], BOFF[1]); u = ease((t - LIFT) / .45); return lerp(a[0], b[0], u), lerp(a[1], b[1], u) - 60 * math.sin(math.pi * u), RB, lerp(-.08, 1.57, u), 'teal'
    if t < NEW0 + .3: return None
    r = 14 if t < NEW1 else 14 + 70 * clamp((t - NEW1) / 1.0) ** .8; m = dmouth(t); return m[0] - r * 1.15 - 8, m[1] - r * .08, r, -.07, 'orange'
FLY = [(REL, None), (2.3, (-250, -900)), (2.7, (180, -1220)), (3.1, (430, -820)), (3.5, (150, -1080)), (3.95, (-260, -1180)), (LANDK, None)]
def fly_pos(t):
    """the escaped balloon: (x, y, r, angle)"""
    m = dmouth(REL); p0 = (m[0] - 116 * 1.15 - 8, m[1] - 9); kh = khead(LANDK); p1 = (kh[0], kh[1] - KID['R'] * .9)
    P = [(a, p0 if q is None and a == REL else p1 if q is None else q) for a, q in FLY]
    x = spline(t, [(a, q[0]) for a, q in P]); y = spline(t, [(a, q[1]) for a, q in P]); u = clamp((t - REL) / (LANDK - REL))
    x += 14 * math.sin(t * 37) * (1 - u); y += 10 * math.cos(t * 29) * (1 - u); x2 = spline(t - .03, [(a, q[0]) for a, q in P]); y2 = spline(t - .03, [(a, q[1]) for a, q in P])
    return x, y, lerp(116, 34, u ** .7), math.atan2(y2 - y, x2 - x)
KCOL = ('yellow', 'brick', TEAL2); KSPOT = [(-300, -1010), (-150, -1090), (-260, -1180)]
def kid_pump_state(t):
    """pump tip (x, y), plunge 0..1"""
    h = khead(t); x, y = KX + 175, h[1] + 160
    if PUMPQ - .2 < t < PUMPQ + 1.6: u = ease((t - PUMPQ + .2) / .3) * (1 - ease((t - PUMPQ - 1.2) / .4)); x += 40 * u; y -= 90 * u
    pl = 0
    for a, b in KP:
        if a < t < b - .15: pl = .5 + .5 * math.sin((t - a) * 2 * math.pi * 2)
    return (x, y), pl
def kid_balloons(t):
    """list of (x, y, r, angle, colour, on_string)"""
    L = []; (tx, ty), pl = kid_pump_state(t); bx = BANG
    for i, (a, b) in enumerate(KP):
        if t < a: continue
        R0 = 68
        if t < b: r = 10 + (R0 - 10) * clamp((t - a) / (b - a - .15)) ** .9; L.append((tx + r * 1.15 + 4, ty - r * .1, r, math.pi, KCOL[i], False)); continue
        u = ease((t - b) / .6); sx, sy = KSPOT[i]; bl = 50 * math.exp(-max(0, t - bx) * 2) * math.sin(max(0, t - bx) * 9) * (t > bx)
        x = lerp(tx + R0 * 1.15, sx, u) + 8 * math.sin(t * 1.3 + i * 2) - bl * (1.5 + i * .3); y = lerp(ty - 6, sy, u) - 50 * math.sin(math.pi * u) + 6 * math.cos(t * 1.1 + i)
        L.append((x, y, R0, math.atan2(ARM[1] - y, ARM[0] - x), KCOL[i], u > .98))
    return L
def mom_balloon(t):
    if t < MPULL or t > BOP + .05 and False: return None
    if t < MB0: h = mmouth(t); return h[0] - 30, h[1] + 20, 14, 0., 'yellow'
    if t < MLIFT: r = 14 + (150 - 14) * spring(t - MB0, .35, .55); m = mmouth(min(t, MTIE)); return m[0] - r * .35, m[1] - r * 1.15, r, 1.275, 'yellow'
    top = dad_top(t); b = (top[0] + 10, top[1] - 150 * 1.02); m = mmouth(MLIFT); a = (m[0] - 150 * .35, m[1] - 150 * 1.15)
    if t < BOP: u = ease((t - MLIFT) / (BOP - MLIFT)); return lerp(a[0], b[0], u), lerp(a[1], b[1], u) - 80 * math.sin(math.pi * u), 150, lerp(1.275, 1.57, u), 'yellow'
    sq = .1 * math.exp(-(t - BOP) * 8) * math.cos((t - BOP) * 30); return b[0], b[1] + 150 * sq * .8, 150, 1.57, 'yellow'
def dad_top(t):
    h = dhead(t); return h[0], h[1] - DAD['R'] * 1.25 - 26 * (t > GLAND)

# ============================================================ physics: the garland, the party cups
import pymunk
w = K.World(T, floor=8)
for xw in (X0 + 30, X1 - 30): _wl = pymunk.Segment(w.s.static_body, (xw, -2400), (xw, 100), 20); _wl.elasticity = .3; w.s.add(_wl)
_tb = pymunk.Segment(w.s.static_body, (TB0 - 20, TTOP - 12), (TB1 + 20, TTOP - 12), 4); _tb.friction = .9; _tb.elasticity = .2; w.s.add(_tb)
_hb = dhead(BANG + .7); GX, GY = _hb[0] + 4, -1240
w.body('garland', [(-230, -6), (230, -6), (230, 6), (-230, 6)], GX, GY, .8, .12, rough=.95, hold=True)
for i, cx in enumerate((1120, 1200)): w.body(f'cup{i}', [(-24, -36), (24, -36), (17, 36), (-17, 36)], cx, TTOP - 12 - 38, .2, .4, rough=.6, hold=True)
w.kick(BANG + .03, 'garland', -20, 60, .05)
w.kick(BANG + .05, 'cup0', 900, -1100, 8); w.kick(BANG + .07, 'cup1', 1150, -900, -10)
_htop = _hb[1] - DAD['R'] * 1.15
w.ball(_hb[0], _hb[1] - DAD['R'] * .2, DAD['R'] * .98, BANG, T)
GLAND = BANG + .03 + math.sqrt(2 * max(1, (_htop - 6) - GY) / 3200)
def _rest():
    b = w.b['garland']; b.home = (b.position.x, b.position.y); b.hold = True
w.ev.append((GLAND + .02, _rest))
w.bake()
def garland_at(t): x, y, a = w.at('garland', t); return x, y, a

# ============================================================ BANG: rubber shreds (analytic, they stay where they land)
def _mk_sh():
    r = np.random.default_rng(11); n = 24; return dict(vx=r.uniform(-900, 900, n), vy=r.uniform(-1300, -200, n), fy=r.uniform(-4, 40, n), ph=r.uniform(0, 6, n), sz=r.uniform(.6, 1.3, n))
SH = _mk_sh(); BP = None
def bang_pt():
    global BP
    if BP is None: BP = (DEND + BOFF[0], BOFF[1])
    return BP
def draw_shreds(c, t):
    if t < BANG: return
    x0, y0 = bang_pt(); tau = t - BANG; x = x0 + SH['vx'] * tau * np.exp(-tau * .8); y = y0 + SH['vy'] * tau + 1400 * tau * tau; y = np.minimum(y, SH['fy'])
    for i in range(len(x)):
        ld = y[i] >= SH['fy'][i]; a = SH['ph'][i] + (0 if ld else tau * 8); s = SH['sz'][i] * 22
        c.save(); c.translate(x[i], y[i]); c.rotate(a); c.scale(1, .45 if ld else 1); poly(c, [(-s, -s * .4), (s * .3, -s * .7), (s, s * .2), (-s * .2, s * .6)]); fill(c, 'teal', keep=True); stroke(c, 4); c.restore()

# ============================================================ camera
CAMX = [(0, -190), (1.7, -170), (2.4, -90), (2.9, 140), (3.3, 180), (3.85, -80), (LANDK + .2, -210), (7.0, -180), (BIG0, -170), (BIG1, -150), (LIFT + .3, -40), (13.4, 380), (BANG, 520), (BANG + .5, 470),
        (PUMPQ - .3, 100), (BADB + .7, 130), (MW0 + .6, 560), (MW1, 700), (BOP, 700), (LOOSE, 660), (LOOSE + 1.5, 640), (MOUT0 + .5, 520), (T - .5, DEND - 250), (T, DEND - 250)]
CAMZ = [(0, 1.0), (1.7, 1.02), (2.4, .92), (3.3, .9), (LANDK + .2, 1.0), (7.0, 1.02), (BIG0, 1.0), (BIG1, .94), (LIFT + .3, .93), (13.4, .9), (BANG, .88), (BANG + .5, .86),
        (PUMPQ - .3, .79), (BADB + .7, .8), (MW0 + .6, .95), (MW1, .99), (BOP, 1.0), (LOOSE, 1.06), (LOOSE + 1.5, 1.07), (MOUT0 + .5, 1.02), (T - .5, 1.0), (T, 1.0)]
HITS = ((REL, .04), (LANDK, .04), (BIG1 - .1, .03), (BANG, .14), (GLAND, .05), (BOP, .05))
PUNCH = ((LANDK, .05), (NEVER, .04), (BIG0 + .1, .05), (LIFT, .04), (BANG, .11), (GLAND, .05), (BOP, .06), (LOOSE, .04))
STOPS = [(BANG, .20), (BOP, .10)]
IMPACT = (BANG,)
ZOOM = .96 * 1.12
def camera(t):
    z = spline(t, CAMZ) * ZOOM; q = sum(a * math.exp(-(t - t0) * 7) for t0, a in HITS if t >= t0); z *= 1 + .014 * q + sum(a * spring(t - t0, .08, .5) * math.exp(-(t - t0) * 3.2) for t0, a in PUNCH if t >= t0)
    cy = -500 / z
    cx = clamp(spline(t, CAMX) + 5 * math.sin(t * .7), X0 + 545 / z, X1 - 545 / z); sx, sy = K.shake(t, ((REL, .25), (LANDK, .25), (BANG, .95), (GLAND, .35), (BOP, .3)))
    return Cam(cx, cy, z, sx, sy)

# ============================================================ fx
def fx(c, t):
    def rays(t0, x, y, r0, r1, n=9, cl='yellow', d=.32, a0=-2.9, a1=-.24):
        u = (t - t0) / d
        if 0 < u < 1:
            for k in range(n): a = lerp(a0, a1, k / (n - 1)); p0 = lerp(r0, r1, ease(u)); p1 = lerp(r0, r1, ease(min(1, u * 1.7))) + 10; [ln(c, [(x + p0 * math.cos(a), y + p0 * math.sin(a)), (x + p1 * math.cos(a), y + p1 * math.sin(a))], w_ * (1 - u * .6), q) for w_, q in ((15, 'ink'), (8, cl))]
    kh = khead(LANDK); rays(LANDK, kh[0], kh[1] - 100, 40, 110, 7, 'paper', .28, -2.8, -.3)
    bx, by = bang_pt(); rays(BANG, bx, by, 160, 420, 14, 'yellow', .45, -math.pi, math.pi)
    tp = dad_top(BOP); rays(BOP, tp[0], tp[1] - 300, 30, 100, 7, 'paper', .28, -2.8, -.3)
    gx, gy, ga = w.at('garland', GLAND); rays(GLAND, gx, gy - 40, 40, 110, 7, 'paper', .25, -2.8, -.3)
    if REL < t < LANDK - .2:                                                                   # air puffs behind the escaping balloon
        for k in range(4):
            tt = t - .05 * (k + 1); x, y, r, a = fly_pos(max(REL, tt)); kx, ky = x + r * 1.3 * math.cos(a), y + r * 1.3 * math.sin(a); ell(c, kx + 18 * k * math.cos(a), ky + 18 * k * math.sin(a), 12 - 2 * k, 12 - 2 * k); stroke(c, 4, 'ink', .5)
    if DIZ0 < t < BIG0 + .2:                                                                   # dizzy stars
        h = dhead(t)
        for k in range(3): a = t * 5 + k * 2.1; star5_(c, h[0] + 100 * math.cos(a), h[1] - 120 + 24 * math.sin(a), 20, 'ink'); star5_(c, h[0] + 100 * math.cos(a), h[1] - 120 + 24 * math.sin(a), 14, 'yellow')
    for a, b in KP:                                                                            # little air lines at the pump
        if a < t < b - .2: (tx, ty), pl = kid_pump_state(t); [ln(c, [(tx - 160 - 50 * pl - 40, ty - 30 + 30 * k), (tx - 160 - 50 * pl - 70, ty - 36 + 30 * k)], 4, 'ink', .5) for k in range(3)]
    if BLOW2 < t < NEVER or BIG0 < t < BIG1:                                                   # sweat drops when it gets hard
        h = dhead(t); s = clamp((t - 7.5) / 1.5) if t < NEVER else 1
        for k in range(2): u = ((t * 1.4 + k * .5) % 1); ell(c, h[0] + 70 + 20 * k, h[1] - 40 + 90 * u * u, 8 * s, 12 * s); fill(c, mix('teal', (1, 1, 1), .5), keep=True); stroke(c, 3 * s)

# ============================================================ frame
BG = None
def dad_face(t):
    pf = puff(t); rd = red(t); yw = DK(t)['yaw']; hair = t > BANG
    def hat(c, R):
        fx_ = yw * .4 * R
        if rd > .02: cl = mix('brick', mix('navy', 'brick', .6), clamp(rd - 1)); ell(c, fx_ * 1.1, .42 * R, .78 * R, .6 * R); fill(c, cl, .42 * min(1, rd))
        if pf > .02:
            mx = fx_ * 1.12; my = .74 * R
            for e in (-1, 1): ex = mx + e * .32 * R * (1 - .5 * abs(yw)) - .08 * R; ell(c, ex, .5 * R, .3 * R * pf + 4, .27 * R * pf + 4); fill(c, 'ink'); ell(c, ex, .5 * R, .3 * R * pf, .27 * R * pf); fill(c, mix('skin', 'brick', .15 + .3 * min(1, rd)))
            ell(c, mx + yw * .25 * R, my, .14 * R, .12 * R); fill(c, 'ink')
        if hair:                                                                               # the blast blew his hair straight up
            for k in range(7): a = -2.5 + k * .3; ln(c, [(.8 * R * math.cos(a), -.25 * R + .9 * R * math.sin(a)), (1.25 * R * math.cos(a), -.3 * R + 1.45 * R * math.sin(a))], 11, mix('ink', 'navy', .28))
    return hat
def render_t(t, tc=None):
    global BG
    if BG is None: BG = world()
    cam = camera(t); t = t if tc is None else tc; z = cam.z; x0, y0 = cam.cx - (W / 2 + cam.sx) / z, cam.cy - (H / 2 + cam.sy) / z; k = SC / z; M_ = np.float32([[k, 0, (x0 - X0) * SC], [0, k, (y0 - TOP + 60) * SC]]); out = cv2.warpAffine(BG, M_, (W, H), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE).astype(np.float32); vis = lambda a, b: b > cam.cx - 620 / z and a < cam.cx + 620 / z
    def lay(fn, a, b, c_, d, **kw):
        if vis(a, c_): L = Layer(cam, a, b, c_, d); fn(L.c); L.paint(out, **kw)
    prop = dict(rim=.24, shade=.2, lit=1.0)
    glow(out, cam, 60, -1000, 420, 'yellow', .08); glow(out, cam, -1180, -970, 200, 'yellow', .12); glow(out, cam, 1560, -560, 260, 'yellow', .08)
    dx = dad_x(t); dp, df = dad_p(t); mx = mom_x(t); mp, mf = mom_p(t); kp, kf = kid_p(t); db = dad_balloon(t); mb = mom_balloon(t)
    # ---- back: cactus, the garland on its nails, the kid's balloons on strings, the cups
    def back(c):
        cactus(c); gx, gy, ga = garland_at(t)
        if t < BANG + .03:
            for e in (-1, 1): ln(c, [(GX + e * 260, GY - 70), (gx + e * 225, gy)], 4)
        if t < GLAND: garland(c, gx, gy, ga)
        for i in range(2): cup(c, *w.at(f'cup{i}', t))
        for x, y, r, a, cl, s in kid_balloons(t):
            if s: kx_, ky_ = knot(x, y, r, a); c.new_path(); c.move_to(kx_, ky_); c.curve_to(kx_ + 20 * math.sin(t * 2), lerp(ky_, ARM[1], .5), ARM[0] + 30, ARM[1] - 80, *ARM); stroke(c, 3)
            if s: balloon(c, x, y, r, cl, a)
    lay(back, cam.cx - 700, -1500, cam.cx + 700, 60, **prop)
    # ---- the kid on the sofa with his pump
    def kid_all(c):
        (tx, ty), pl = kid_pump_state(t); hold = {'l': (tx - 150 - 20 - 50 * pl - 4, ty + 4), 'r': (tx - 90, ty + 10)}
        hat = (lambda c_, R: limp(c_, R, 'orange')) if t >= LANDK else None
        if 13.0 < t < BANG: hold = {'l': hold['l'], 'r': (khead(t)[0] + 150, khead(t)[1] - 60)}
        if BANG < t < BANG + .8: hold = {'l': (khead(t)[0] - 70, khead(t)[1] + 10), 'r': (khead(t)[0] + 70, khead(t)[1] + 10)}
        draw_char(c, KID, kp, KX, KY, None, lag(KID, kid_p, lambda t: KX, t, lambda t: KY), hat=hat, hold=hold)
        if not (BANG < t < BANG + .8): pump(c, tx, ty, pl)
        else: pump(c, tx - 60, ty + 40, 0)
        for x, y, r, a, cl, s in kid_balloons(t):
            if not s: balloon(c, x, y, r, cl, a)
    lay(kid_all, KX - 450, -1300, KX + 520, 60, **prop)
    # ---- Dad
    def dad_all(c):
        hold = None
        if db and t < LIFT: kx_, ky_ = knot(*db[:4]); hold = {'r': (kx_ + 4, ky_ + 6), 'l': (db[0] + db[2] * .2, db[1] + db[2] * .85)}
        if PINCH < t < REL: hold = {'r': (kx_ + 4, ky_ + 6), 'l': (db[0] + 10, db[1] + db[2] * .9)} if t < 1.8 else {'r': (dhead(t)[0] + 40, dhead(t)[1] + 40), 'l': (dhead(t)[0] - 150, dhead(t)[1] - 20)}
        if REL <= t < GRAB2: h = dhead(t); hold = {'l': (h[0] - 120, h[1] + 200), 'r': (h[0] + 60, h[1] + 210)} if t > LANDK else {'l': (h[0] - 150, h[1] - 10), 'r': (h[0] + 50, h[1] + 120)}
        if LIFT <= t < BANG + .04 and db: hold = {'l': (db[0] - 70, db[1] + RB * .9), 'r': (db[0] + 60, db[1] + RB * .92)}
        if BANG + .04 <= t < BANG + .8: hold = {'l': (dad_x(t) + BOFF[0] - 90, BOFF[1] + 230), 'r': (dad_x(t) + BOFF[0] + 40, BOFF[1] + 240)}
        if NEW0 + .3 < t and db: kx_, ky_ = knot(*db[:4]); hold = {'r': (kx_ + 4, ky_ + 6), 'l': (db[0] + db[2] * .2, db[1] + db[2] * .85)}
        draw_char(c, DAD, dp, dx, 0, df if dad_walking(t) else None, lag(DAD, dad_p, dad_x, t), hat=dad_face(t), hold=hold, back=LIFT < t < BANG + .8)
        if db: balloon(c, db[0], db[1], db[2], db[4], db[3], squash=-.04 * math.sin(t * 9) * (puff(t) > 0))
    soft_shadow(out, cam, dx, 6, 150, 20, .3); lay(dad_all, dx - 600, -1300, dx + 620, 140, **prop)
    # ---- Mom (from the kitchen, right)
    if mx < X1 + 60:
        def mom_all(c):
            hold = None
            if mb and t < BOP + .12: kx_, ky_ = knot(*mb[:4]); hold = {'r': (kx_ + 4, ky_ + 6)}
            if mb and MB0 - .1 < t < MLIFT: hold['l'] = (mb[0] + mb[2] * .3, mb[1] + mb[2] * .85)
            draw_char(c, MOM, mp, mx, 0, mf if mom_walking(t) else None, lag(MOM, mom_p, mom_x, t), hold=hold)
            if mb and t < BOP + .05: balloon(c, mb[0], mb[1], mb[2], mb[4], mb[3])
        soft_shadow(out, cam, mx, 6, 110, 18, .3); lay(mom_all, mx - 560, -1300, mx + 520, 140, **prop)
    # ---- front: the escaped balloon, the garland once it's on Dad, Mom's balloon on Dad's head, table + shreds
    def front(c):
        if REL <= t < LANDK: x, y, r, a = fly_pos(t); balloon(c, x, y, r, 'orange', a, squash=.08 * math.sin(t * 30))
        if t >= GLAND: gx, gy, ga = garland_at(t); garland(c, gx, gy, ga)
        if mb and t >= BOP + .05: balloon(c, mb[0], mb[1], mb[2], mb[4], mb[3], squash=.1 * math.exp(-(t - BOP) * 8) * math.cos((t - BOP) * 30))
        if BANG <= t < BANG + .06: bx, by = bang_pt(); ell(c, bx, by, RB * 1.05, RB * 1.05); fill(c, 'yellow', .8)
        draw_shreds(c, t)
    lay(front, cam.cx - 700, -1600, cam.cx + 700, 100, **prop)
    L = Layer(cam, cam.cx - 700, cam.cy - 1100, cam.cx + 700, cam.cy + 1100); fx(L.c, t); L.paint(out, rim=0, shade=0)
    return np.clip(out, 0, 255)

# ============================================================ comic words
def comic_words(c, t):
    cam = camera(t); hf = dict(KID=(khead, KID), MOM=(mhead, MOM), DAD=(dhead, DAD))
    for a, b, s in TAGS:
        if a <= t < b:
            c.select_font_face('Anton'); c.set_font_size(66); dx = max(0, (c.text_extents(s).width + 60) / 2 + 90 - 220); c.save(); c.translate(dx, 0); tag(c, s, (t - a) * SLOW, (b - a) * SLOW); c.restore()
    for a, b, s, who, rot, size in SFXW:
        if a <= t < b:
            if who == 'fr': x, y = cam.px(-60, -1000)
            elif who == 'bg': bx, by = bang_pt(); x, y = cam.px(bx + 40, by - 330)
            elif who == 'fw': x, y = cam.px(MX1 + 120, -1150)
            else: tp = dad_top(BOP); x, y = cam.px(tp[0] - 260, tp[1] - 380)
            sfx_word(c, clamp(x, 240, 840), clamp(y, 420, 1400), s, (t - a) * SLOW, (b - a) * SLOW, rot, size)
    for who, a, b, s, shout, ox in BUBBLES:
        if a <= t < b:
            f, ch = hf[who]; h = f(t); up = ch['R'] * 1.25 + (70 if who == 'KID' else 0) + (80 if who == 'KID' and t > LANDK else 0); x, y = cam.px(h[0] + ox, h[1] - up)
            bubble(c, x, y, s, (t - a) * SLOW, (b - a) * SLOW, shout)
FASTS = ((REL - .05, LANDK + .1), (BIG0 + .1, BIG1), (LIFT, LIFT + .45), (BANG - .1, BANG + .9), (MB0 - .05, MB0 + .4), (MLIFT, BOP + .1))
VIG = None
def render(f, subs=True):
    global VIG
    t = f / FPS / SLOWF; fast = any(a <= t < b for a, b in FASTS); st = 1 if fast else 2; q = (f // st) * st / FPS / SLOWF; tc = K.warp(q, STOPS); fz = K.frozen(t, STOPS)
    A = render_t(t, tc)
    if fast and not fz: A = .8 * A + .2 * render_t(t, max(0, tc - .8 / FPS / SLOWF))
    if fz: A = cv2.warpAffine(A.astype(np.float32), np.float32([[1, 0, 7 * fz * (1 if f % 2 else -1)], [0, 1, 0]]), (W, H), borderMode=cv2.BORDER_REPLICATE)
    if VIG is None: X, Y = np.meshgrid(np.linspace(-1, 1, W), np.linspace(-1, 1, H)); VIG = (1 - .16 * np.clip(np.hypot(X * .85, Y * .95) - .5, 0, 1) ** 1.3)[..., None].astype(np.float32)
    build = clamp((t - BIG0) / 1.5) * (t < BANG + .3); dead = clamp((t - BANG - .5) / .8) * (t < MB0); G = K.grade(A, f, VIG, warm=build - .5 * dead, sat=1 + .08 * build - .06 * dead)
    k0 = int(math.ceil(BANG * FPS * SLOWF)); hit = 0 <= f - k0 < 2
    if hit: g = cv2.GaussianBlur(G.mean(2), (0, 0), 1.5); G = np.where((g < np.percentile(g, 13))[..., None], np.array(C['ink'][::-1]) * 255, np.array(mix('yellow', 'paper', .35)[::-1]) * 255).astype(np.uint8)
    out = np.dstack([G, np.full((H, W, 1), 255, np.uint8)]).copy(); s = cairo.ImageSurface.create_for_data(out, cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
    if hit: impact(c, t)
    if subs: comic_words(c, t)
    s.flush(); return out
def impact(c, t):
    px, py = camera(t).px(*bang_pt()); c.set_source_rgb(*C['ink'])
    for k in range(28): a = k / 28 * 2 * math.pi + .1 * (k % 3); poly(c, [(px + 430 * math.cos(a), py + 430 * math.sin(a)), (px + 1400 * math.cos(a + .018), py + 1400 * math.sin(a + .018)), (px + 1400 * math.cos(a - .018), py + 1400 * math.sin(a - .018))]); c.fill()

# ============================================================ voices (English cast, Kokoro; see vo/make_vo.py)
VO = []
def load_vo():
    import soundfile as sf
    global VO
    if os.path.exists('vo/balloons/0.wav'):
        VO = [(w_, max(.06, a * SLOWF + .10), sf.read(f'vo/balloons/{i}.wav')[0]) for i, (w_, a, *_) in enumerate(BUBBLES)]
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
        a = sf.read('out/bl_raw.wav')[0]; SR = 48000; y = np.zeros(len(a)); d = np.zeros(len(a))
        from scipy.signal import butter, sosfilt
        for w_, t0, q in VO: i = int(t0 * SR); q = q[:len(y) - i]; y[i:i + len(q)] += q; d[i:i + len(q)] = 1
        d = np.clip(sosfilt(butter(1, 5, 'low', fs=SR, output='sos'), d), 0, 1); x = np.tanh(y[:, None] * 1.25 + a * .6 * (1 - .5 * d)[:, None]); sf.write('out/blv_raw.wav', x, SR)
        for i_, (w_, t0, q) in enumerate(VO):
            i, j = int(t0 * SR), int(t0 * SR) + len(q); v = 20 * np.log10(np.sqrt((y[i:j] ** 2).mean()) * 1.25); b = 20 * np.log10(np.sqrt(((a[i:j] * .6 * .5) ** 2).mean()) + 1e-9)
            nx = VO[i_ + 1][1] if i_ + 1 < len(VO) else 99; print(w_, round(t0, 2), round(t0 + len(q) / SR, 2), 'next', round(nx, 2), 'voice over bed dB', round(v - b, 1))
        I = float(subprocess.run('ffmpeg -nostdin -i out/blv_raw.wav -af loudnorm=print_format=json -f null -'.split(), capture_output=True, text=True).stderr.split('"input_i" : "')[1].split('"')[0])
        subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', 'out/blv_raw.wav', '-af', f'volume={-18 - I}dB,alimiter=limit=0.89:level=false', 'out/BALLOONS_audio.wav'], check=True); print('gain', -18 - I)
    elif m == 'check':
        print('DEND', round(DEND), 'bang point', [round(v) for v in bang_pt()], 'dist to cactus tip', round(math.hypot(bang_pt()[0] - CACX, bang_pt()[1] - CTOP)), 'r', RB)
        print('garland home', round(GX), GY, 'head top', round(_htop), 'GLAND', round(GLAND, 2))
        for tt in np.arange(BANG, GLAND + .8, .1): print(round(tt, 2), 'garland', [round(v, 2) for v in w.at('garland', tt)])
        print('garland end', [round(v, 2) for v in w.at('garland', T - .1)], 'cups', [[round(v) for v in w.at(f'cup{i}', T - .1)] for i in range(2)], 'hits', len(w.hits))
        print('fly lands', [round(v) for v in fly_pos(LANDK)[:2]], 'kid head', [round(v) for v in khead(LANDK)])
    elif m == 'test':
        L = [cv2.resize(render(int(round(float(x) * FPS * SLOWF)))[..., :3], (360, 640), interpolation=cv2.INTER_AREA) for x in sys.argv[2:]]; n = 6; L += [L[0] * 0] * (-len(L) % n)
        cv2.imwrite('out/bl_sheet.jpg', np.vstack([np.hstack(L[i:i + n]) for i in range(0, len(L), n)]))
    elif m == 'big':
        cv2.imwrite('out/bl_big.jpg', render(int(round(float(sys.argv[2]) * FPS * SLOWF)))[..., :3])
