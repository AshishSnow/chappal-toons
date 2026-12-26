"""INK 4 test: "They SHRUNK." (jeans). Dad's jeans will not close after Christmas. He blames the closet, holds his breath (BLOOP!), the kid
head-butts the belly (CLICK!), "Perfect. Fit." ... one crumb of cookie ... silence ... PING!! The button ricochets round the room into Mom's hand:
"Those are MINE." "So mine FIT!" "Try YOURS." - his own jeans fly into the lens = the hidden cut back to frame 1: "They SHRUNK."
What is new against ink_vr / ink_paper: characters ~40% of the frame, real-time playing (no 1.3x slow-down: fewer beats instead), the belly is a
simulated spring, every action has anticipation -> action -> settle, long holds before each punchline, a loop."""
import sys, subprocess, os
from ink3 import *
from ink_stayup import sfx_word
from ink_forgot import box, rect, ln, vgrad, star5_
FPS = 30; T = 25.6; N = int(T * FPS); X0, X1, TOP, SC = -900, 800, -1500, 1.5; SEAM = -70
INH, BLOOP, GOT, RUN, HIT, CLICK, PERF, SHUF, COOK, TAKE, BITE, PING, R1, R2, R3, CATCH, MINE, REAL, TRY, THROW = \
    4.4, 6.4, 7.2, 8.95, 9.4, 9.6, 10.5, 12.7, 14.6, 16.5, 17.5, 18.6, 18.8, 19.1, 19.4, 19.8, 20.4, 22.2, 23.7, 24.95
BUBBLES = [('DAD', -.4, 2.0, 'They SHRUNK.', 0), ('KID', 2.25, 4.1, 'In the closet?', 0), ('KID', GOT, GOT + 1.6, 'I got this.', 0), ('DAD', PERF, PERF + 1.9, 'Perfect. Fit.', 0),
           ('KID', COOK, COOK + 1.7, 'Cookie?', 0), ('MOM', MINE, MINE + 1.7, 'Those are MINE.', 0), ('DAD', REAL, REAL + 1.5, 'So mine FIT!', 1), ('MOM', TRY, T, 'Try YOURS.', 0)]
SFXW = [(BLOOP, BLOOP + .8, 'BLOOP!', 'belly', -.1, 120), (CLICK, CLICK + .8, 'CLICK!', 'belly', .08, 104), (PING, PING + 1.0, 'PING!!', 'ping', -.1, 150)]
def _syl(s): return max(1, sum(1 for w in s.replace('.', ' ').replace('?', ' ').replace('!', ' ').split() for _ in range(1 + (len(w) > 5))))
LINES = []
for w_, a, b, s_, sh in BUBBLES: k = _syl(s_); d = min(.24, (b - a - .5) / k); LINES.append((w_, max(0, a) + .06, [d] * (k - 1) + [d * 1.6], [1.2 if sh else .9] * k))
def talk(who, t):
    m = 0
    for w, t0, d, o in LINES:
        if w == who:
            q = t0
            for a, b in zip(d, o):
                if q - .03 < t < q + a + .03: m = max(m, b * math.sin(math.pi * clamp((t - q + .03) / (a + .06))) ** .7)
                q += a + .03
    return m
def kf(t, ks):
    if t <= ks[0][0]: return ks[0][1]
    for (a, u), (b, v) in zip(ks, ks[1:]):
        if t < b: return lerp(u, v, ease((t - a) / (b - a)))
    return ks[-1][1]
def blend(a, b, w): return lerp(a[0], b[0], w), lerp(a[1], b[1], w)
WHITE = mix('paper', (1, 1, 1), .6); DENIM = mix(mix('navy', 'teal', .45), 'paper', .12); DENIM2 = mix('navy', 'paper', .12)
DADJ = dict(DAD, pants=DENIM, lw=60, hip=70)

# ============================================================ the bedroom (static): mint wall, warm floor, hall door | Dad's spot | window, dresser, bed
LAMP = (375, -300); PIC = (-215, -800)
def paint_world():
    w, h = int((X1 - X0) * SC), int((760 - TOP) * SC); s = cairo.ImageSurface(cairo.FORMAT_RGB24, w, h); c = cairo.Context(s); c.scale(SC, SC); c.translate(-X0, -TOP); r = random.Random(4)
    vgrad(c, X0, TOP, X1 - X0, SEAM - TOP, mix('teal', 'paper', .52), mix('teal', 'paper', .68))
    for i in range(24): rect(c, X0 + 75 * i, TOP, 34, SEAM - TOP, WHITE, .16)
    rect(c, X0, -120, X1 - X0, 50, WHITE); ln(c, [(X0, -120), (X1, -120)], 7)                                                        # skirting
    box(c, -720, -720, 300, 650, WHITE, 8); vgrad(c, -690, -690, 240, 620, mix('yellow', 'paper', .35), mix('orange', 'paper', .6))    # the open hall door
    inked(c, [(-690, -690), (-640, -650), (-640, -62), (-690, -70)], mix('brick', 'paper', .35), 7, hard=True); ell(c, -652, -360, 9, 9); fill(c, 'yellow'); stroke(c, 4)
    # window with a snowy roof
    x, y, ww, wh = 95, -1010, 300, 390; box(c, x - 22, y - 22, ww + 44, wh + 44, WHITE, 8); vgrad(c, x, y, ww, wh, mix('teal', (1, 1, 1), .62), mix('yellow', (1, 1, 1), .6)); c.save(); c.rectangle(x, y, ww, wh); c.clip()
    ell(c, x + 220, y + 90, 44, 44); fill(c, 'yellow'); inked(c, [(x + 10, y + 420), (x + 10, y + 270), (x + 100, y + 190), (x + 190, y + 270), (x + 190, y + 420)], mix('brick', 'paper', .3), 6, hard=True); inked(c, [(x - 14, y + 280), (x + 100, y + 172), (x + 214, y + 280), (x + 180, y + 278), (x + 100, y + 212), (x + 20, y + 278)], (1, 1, 1), 5, k=.3)
    rect(c, x + 80, y + 290, 40, 46, 'yellow'); smooth(c, [(x - 30, y + 430), (x + 60, y + 350), (x + 200, y + 370), (x + 340, y + 330), (x + 340, y + 430)]); fill(c, (1, 1, 1)); c.restore()
    ln(c, [(x + ww / 2, y), (x + ww / 2, y + wh)], 9); ln(c, [(x, y + wh * .45), (x + ww, y + wh * .45)], 9); box(c, x - 36, y + wh + 14, ww + 72, 22, WHITE, 6)
    for e in (-1, 1): q = x + ww / 2 + e * (ww / 2 + 26); inked(c, [(q - 34, y - 46), (q + 34, y - 46), (q + 26 + 14 * e, y + wh + 60), (q - 26 + 14 * e, y + wh + 60)], mix('orange', 'paper', .28), 6, k=.3)
    ln(c, [(x - 70, y - 48), (x + ww + 70, y - 48)], 11)
    # shelf with a few things over the kid
    box(c, -80, -860, 130, 16, mix('brick', 'paper', .3), 5); inked(c, [(-60, -862), (-20, -862), (-24, -910), (-56, -910)], 'orange', 5, hard=True)
    for a in (-2.2, -1.6, -1.0): ln(c, [(-40, -908), (-40 + 46 * math.cos(a), -908 + 50 * math.sin(a))], 12, mix('teal', 'ink', .25))
    for j, cl in enumerate(('brick', 'yellow', 'navy')): box(c, -4 + 16 * j, -862 - 54 - 6 * j, 14, 54 + 6 * j, cl, 3)
    # dresser (with the guilty evidence: an empty cookie tin, a pie dish) and the bed
    box(c, 270, -245, 230, 185, mix('orange', 'paper', .45), 8)
    for j in range(2): box(c, 288, -228 + 78 * j, 194, 66, mix('orange', 'paper', .58), 5); ell(c, 385, -195 + 78 * j, 9, 9); fill(c, 'ink')
    box(c, 258, -262, 254, 20, mix('brick', 'paper', .3), 6)
    inked(c, [(284, -262), (338, -262), (344, -286), (278, -286)], 'brick', 5, hard=True); ell(c, 311, -286, 33, 7); fill(c, WHITE); stroke(c, 4); [ell(c, 290 + 14 * j, -266 - 3 * (j % 2), 3, 3) or fill(c, 'ink') for j in range(3)]
    inked(c, [(560, -80), (560, -470), (640, -510), (800, -510), (800, -80)], mix('brick', 'paper', .25), 9, k=.2); inked(c, [(590, -300), (700, -330), (800, -320), (800, -225), (600, -225)], WHITE, 7)
    inked(c, [(575, -240), (800, -250), (800, -60), (560, -60)], 'yellow', 8, k=.25); [ln(c, [(600 + 60 * j, -240), (592 + 60 * j, -64)], 9, 'orange', .7) for j in range(4)]
    vgrad(c, X0, SEAM, X1 - X0, 830, mix('orange', 'paper', .55), mix('orange', 'paper', .4)); ys = [SEAM + 830 * (k / 8) ** 1.45 for k in range(9)]
    for j in range(8):
        ln(c, [(X0, ys[j]), (X1, ys[j])], 3, 'ink', .28)
        for i in range(9): q = X0 + 260 * i + (j % 2) * 120; ln(c, [(q, ys[j]), (q - 6, ys[j + 1])], 3, 'ink', .2)
    ln(c, [(X0, SEAM), (X1, SEAM)], 7); ell(c, -40, 34, 430, 78); fill(c, 'ink'); ell(c, -40, 32, 422, 71); fill(c, WHITE); ell(c, -40, 32, 372, 58); stroke(c, 13, 'yellow'); ell(c, -40, 32, 300, 43); stroke(c, 9, mix('teal', 'paper', .2))
    for k, (q, z, cl) in enumerate(((-560, 60, 'orange'), (470, 90, 'yellow'), (430, 60, 'brick'))): inked(c, [(q - 40, z), (q - 20, z - 26), (q + 22, z - 20), (q + 50, z + 2), (q + 6, z + 12)], mix(cl, 'paper', .15), 5, k=.5)   # rejected clothes
    s.flush(); A = np.ndarray((h, s.get_stride() // 4, 4), np.uint8, s.get_data())[:, :w, :3].astype(np.float32)
    gx, gy = np.meshgrid(np.arange(w) / SC + X0, np.arange(h) / SC + TOP); L = 1 + .13 * np.exp(-((gx - 150) / 420) ** 2 - ((gy + 700) / 480) ** 2) - .05 * np.clip((-1100 - gy) / 400, 0, 1) + .06 * np.exp(-((gx + 40) / 420) ** 2 - ((gy - 40) / 200) ** 2)
    sun = ((gy > SEAM) & (np.abs(gx - 40 + (gy + 70) * .55) < 150)).astype(np.float32); L += .07 * cv2.GaussianBlur(sun, (0, 0), 7)
    n_ = cv2.resize(cv2.GaussianBlur(np.random.default_rng(3).normal(0, 1, (h // 3 + 2, w // 3 + 2)).astype(np.float32), (0, 0), 1.2), (w, h)) * 5; return np.clip(A * L[..., None] + n_[..., None], 0, 255).astype(np.uint8)
def world():
    f = 'out/world_jeans.npy'
    if not os.path.exists(f) or os.path.getmtime(f) < os.path.getmtime(__file__) and not os.environ.get('CHUNK'): np.save(f, paint_world())
    return np.load(f, mmap_mode='r')

# ============================================================ positions, hops
HOPS = [(-.12, .30, 46), (.32, .34, 60), (.80, .30, 40), (1.22, .24, 22), (REAL + .05, .34, 50), (REAL + .5, .34, 50), (REAL + .95, .3, 30)]
def dad_y(t): return -sum(h * 4 * u * (1 - u) for t0, d, h in HOPS for u in [(t - t0) / d] if 0 < u < 1)
def dad_sq(t): return sum(-.10 * math.exp(-((t - t0 - d) / .05) ** 2) - .06 * math.exp(-((t - t0 + .05) / .05) ** 2) + .05 * math.exp(-((t - t0 - d * .4) / .08) ** 2) for t0, d, h in HOPS)
STEPS = [SHUF + .3 * i for i in range(5)]
def dad_x(t): return 40 + sum(11 * seg(t, s, s + .2) for s in STEPS) + 7 * math.exp(-max(0, t - HIT) * 5) * (t > HIT)
def kid_x(t):
    if HIT < t < HIT + .16: return -148
    return kf(t, [(0, -215), (GOT + .6, -215), (GOT + 1.4, -318), (RUN - .02, -330)]) if t < RUN else lerp(-330, -148, clamp((t - RUN) / (HIT - RUN)) ** 1.5) if t <= HIT else kf(t, [(HIT + .16, -148), (HIT + .55, -262), (COOK - .7, -262), (COOK - .1, -190), (PING, -190), (PING + .35, -235), (T, -235)])
def kid_y(t): u = (t - HIT - .16) / .39; return -70 * 4 * u * (1 - u) if 0 < u < 1 else 0
def mom_x(t): return kf(t, [(0, -820), (PING - .3, -820), (CATCH - .15, -470), (T, -470)])
WK, WM = Walker(kid_x, T, 118), Walker(mom_x, T, MOM['cyc'])

# ============================================================ belly: size track + a damped spring for the jiggle
def size_target(t): return kf(t, [(0, 1), (INH - .25, 1.04), (INH + .5, .42), (BLOOP - .02, .42), (BLOOP + .05, 1.12), (BLOOP + .4, 1.0), (HIT - .02, 1.0), (HIT + .06, .5), (CLICK, .62), (CLICK + .2, .84), (BITE + .1, .84), (BITE + .5, .92), (PING, .92), (PING + .06, 1.18), (PING + .4, 1.04), (T, 1.04)])
_dt = 1 / 240; _ts = np.arange(-1, T + .1, _dt); _yy = np.array([dad_y(t) + 90 * dad_sq(t) for t in _ts]); _acc = np.gradient(np.gradient(_yy, _dt), _dt)
_S = [np.zeros(len(_ts)), np.zeros(len(_ts))]; _vj = _j = 0.; _s = 1.; _vs = 0.
for _i, _t in enumerate(_ts):
    kick = -5200 * (0 <= _t - BLOOP < .03) - 4200 * (0 <= _t - PING < .04); _aj = -330 * _j - 9 * _vj - .45 * clamp(_acc[_i], -4000, 4000) - kick * 4; _vj += _aj * _dt; _j += _vj * _dt; _j = clamp(_j, -34, 40)
    _as = 900 * (size_target(_t) - _s) - (20 if _t < CLICK or _t > PING else 34) * _vs; _vs += _as * _dt; _s += _vs * _dt; _S[0][_i] = _j; _S[1][_i] = _s
def belly(t): i = int(clamp((t + 1) / _dt, 0, len(_ts) - 1)); return _S[0][i], _S[1][i]
def gap(t):
    """how far the two jeans flaps are apart (1 = wide open, 0 = buttoned)"""
    g = kf(t, [(0, 1), (INH, 1), (INH + .7, .22), (BLOOP - .7, .1), (BLOOP, .16), (BLOOP + .08, 1.12), (BLOOP + .3, 1), (HIT, 1), (CLICK, 0), (PING, 0), (PING + .06, 1.25), (PING + .3, 1.05), (T, 1.05)])
    if t < 1.6: g -= .22 * abs(math.sin(t * 6.5))
    return max(0, g)
def strain(t): return kf(t, [(INH + .3, 0), (INH + .9, 1), (BLOOP, 1.6), (BLOOP + .05, 0), (CLICK, 0), (CLICK + .3, .5), (SHUF, .7), (BITE, .8), (BITE + .4, .3), (PING - .5, 1.2), (PING, 3), (PING + .03, 0)])

# ============================================================ poses
L_, R_, F_ = dict(yaw=-.75, px=-1), dict(yaw=.75, px=1), dict(yaw=0, px=0)
DK = Track({**BASE, 'yaw': -.05, 'py': .8, 'open': .75, 'ms': -.45, 'mw': .34, 'brow': -.8, 'lean': .05, 'tilt': .05, 'lg': 1, 'rg': 1}, [
    (1.1, dict(py=-.1, px=-.3, open=1.1, ms=-.1, brow=.3, bh=.4), .25), (1.6, dict(lean=0, tilt=-.04), .3),
    (2.75, dict(px=-1, yaw=-.32, py=.35, open=.42, brow=-.9, bh=0, ms=-.35, mw=.26, tilt=-.07), .2),
    (INH - .35, dict(px=0, yaw=0, py=0, tilt=0, open=.9, ms=0, brow=-.5, lean=-.03, crouch=.06, sq=-.03), .2),
    (INH, dict(open=1.35, brow=.6, bh=.9, mw=.12, ms=0, sq=.09, crouch=-.0, hy=-10), .28), (INH + 1.2, dict(px=.3, py=.75, open=1.25), .2),
    (BLOOP, dict(sq=-.06, hy=8, open=1.45, mw=.3, mo=.4, ms=-.4, crouch=.12, py=.6), .1), (BLOOP + .4, dict(open=.45, mo=0, brow=.9, bh=.1, ms=-.6, mw=.3, tilt=.1, sq=-.03, crouch=.03), .4),
    (GOT + .3, dict(px=-1, yaw=-.32, py=.4, tilt=-.04, open=.95, brow=.2, sq=0), .3), (RUN - .2, dict(open=1.45, brow=.9, bh=1, ms=-.5, mo=.25, lean=.04), .15),
    (HIT, dict(lean=-.2, tilt=-.14, crouch=.14, mo=.5, open=.1, brow=-.9, bh=0), .1), (CLICK + .05, dict(lean=0, tilt=0, crouch=0, yaw=0, mo=0, open=1.5, brow=.9, bh=1, px=0, py=0, mw=.1, ms=0, sq=.075, hy=-6), .12),
    (PERF, dict(open=1.2, px=-.6), .3), (PERF + 1.0, dict(px=.5, ms=.7, mw=.3), .3), (SHUF - .1, dict(px=.8, open=1.05, brow=.4, bh=.5, mw=.16, ms=.2), .3),
    (COOK + .25, dict(px=-1, py=.35, yaw=-.22, open=1.3, bh=.9), .13), (COOK + .85, dict(px=-.1, py=1, yaw=0, open=1.1), .12), (COOK + 1.35, dict(px=-1, py=.35, yaw=-.22, open=1.35, ms=.6), .12),
    (TAKE - .12, dict(lean=.04), .15), (TAKE + .45, dict(open=.6, ms=.9, brow=.4, px=-.4, py=.4, mw=.24), .3), (BITE - .12, dict(mo=.35), .1), (BITE + .04, dict(mo=0, open=.1, ms=1), .12),
    (BITE + .5, dict(open=1.5, ms=0, mw=.1, px=0, py=.1, yaw=0, brow=.9, bh=1), .1), (BITE + .8, dict(py=1), .14),
    (PING, dict(sq=-.08, crouch=.13, open=.08, brow=-.9, bh=0, mo=.5, mw=.34, hy=8), .08), (PING + .35, dict(open=1.45, brow=.9, bh=1, px=.8, py=-1, sq=0, crouch=.05, yaw=.15), .12), (R2, dict(px=-.5, yaw=-.1), .1), (R3, dict(px=-1, yaw=-.35, py=-.3), .12),
    (CATCH + .1, dict(mo=0, py=0, crouch=0, hy=0, ms=-.2, mw=.24, open=1.2), .25), (MINE + .75, dict(py=1, px=-.1, yaw=0, open=1.4, brow=.9), .14), (MINE + 1.25, dict(py=0, px=0, open=1.25), .15),
    (REAL - .1, dict(ms=1, mw=.46, brow=.7, bh=.8, open=.95, px=-.6, yaw=-.15), .16), (TRY + .1, dict(open=1.2, ms=.5, px=-1, py=.1, yaw=-.32), .2), (THROW - .3, dict(open=1.5, ms=-.5, brow=.9, bh=1), .15)])
KK = Track({**BASE, **R_, 'yaw': .6, 'py': -.3, 'open': .8, 'ms': .2, 'mw': .3, 'brow': 0, 'lx': -58, 'ly': 74, 'rx': 58, 'ry': -8, 'rg': .75}, [
    (2.1, dict(open=.95, brow=.45, bh=.5, tilt=.07), .2), (4.1, dict(tilt=0, brow=0, bh=.1), .3), (INH + .5, dict(open=1.3, brow=.7, bh=.8, py=-.1, lean=.07, ms=-.1), .3), (BLOOP, dict(open=.12, lean=-.16, tilt=-.08), .09),
    (BLOOP + .45, dict(open=1, lean=0, tilt=0, brow=.1, bh=.1), .3), (GOT, dict(open=.75, brow=-.8, ms=.7, mw=.36, lx=-70, ly=30, rx=75, ry=25, lg=1, rg=1), .2),
    (GOT + 1.4, dict(crouch=.26, lean=-.28, lx=-90, ly=-10, rx=20, ry=-30), .2), (RUN, dict(crouch=.05, lean=.5, tilt=.3, open=.5, lx=-110, ly=10, rx=-80, ry=40, mo=.25), .12),
    (HIT + .02, dict(lean=.62, crouch=.12, open=.08, tilt=.25), .07), (HIT + .16, dict(lean=-.32, tilt=-.1, crouch=.1, open=1.4, lx=-100, ly=-110, rx=90, ry=-120, brow=.8, bh=1, lg=.1, rg=.1), .1),
    (HIT + .62, dict(crouch=.24, lean=.05, tilt=0), .1), (HIT + .85, dict(crouch=0, lean=-.04, lx=-85, ly=-160, rx=85, ry=-160, ms=1, mw=.46, mo=.35, open=.9, lg=1, rg=1), .22),
    (PERF + .5, dict(mo=0, lean=0, lx=-58, ly=74, rx=58, ry=74, lg=.55, rg=.55, open=1.0, ms=.5, mw=.34, brow=.3, bh=.4), .35), (SHUF + .5, dict(open=.7, brow=-.1, py=.1), .3),
    (COOK - .15, dict(rx=108, ry=-42, rg=.7, open=1.0, ms=.9, brow=.4, bh=.6, py=-.3), .22), (TAKE + .2, dict(rx=62, ry=66), .3), (BITE + .55, dict(open=1.35, ms=-.1, brow=.8, bh=1, py=.1, lean=-.06), .12),
    (PING, dict(crouch=.4, lean=-.12, lx=-46, ly=-104, rx=50, ry=-108, open=.1, brow=-.8), .1), (R1 + .1, dict(open=1.4, py=-1, brow=.9, bh=1), .1), (R3, dict(**L_), .12),
    (CATCH + .15, dict(crouch=0, lean=0, lx=-58, ly=74, rx=60, ry=60, open=1.1, py=-.2, ms=.1), .25), (MINE + .9, dict(**R_, open=1.05, brow=.6), .25), (MINE + 1.3, dict(**F_, py=0, open=.45, brow=-.5, bh=0, ms=0, mw=.26), .25),
    (REAL + .4, dict(rx=20, ry=-52, rg=.8), .25), (TRY + .3, dict(open=.7, ms=.7, brow=.2), .3)])
MK = Track({**BASE, **R_, 'open': .8, 'ms': -.1, 'mw': .26, 'brow': -.3, 'lx': -85, 'ly': 50, 'rx': 60, 'ry': 70, 'lg': 1}, [
    (CATCH - .3, dict(rx=112, ry=-60, rg=.1, open=1.1, px=1, py=-.5), .14), (CATCH, dict(rg=1, rx=96, ry=-46, open=.7), .07), (CATCH + .3, dict(open=.5, brow=-.55, py=.1), .2), (MINE + .1, dict(open=.6, tilt=-.05), .2),
    (REAL + .5, dict(open=.35, py=-.6), .3), (TRY - .5, dict(open=.75, brow=.3, py=0, ms=.7, mw=.34, lx=-70, ly=20), .3), (TRY - .1, dict(yaw=.35, lx=-62, ly=-14, rx=66, ry=-14, lg=1, rg=1), .22), (THROW - .3, dict(lean=-.18, lx=-60, ly=-90, rx=10, ry=-110), .16), (THROW, dict(lean=.22, lx=130, ly=-90, rx=165, ry=-80, lg=.1, rg=.1), .09)])
def fin(P, who, t, W_):
    ft, w, bob, sg, v = W_(t) if W_ else ([(0, 0), (0, 0)], 0, 0, 0, 0); p = dict(P); p['mo'] = max(p['mo'], talk(who, t) * .6); p['brow'] *= -1; p['dy'] += 5 * bob - 3 * w; p['lean'] += .0001 * v * (1 - .3 * w); p['sq'] += .008 * math.sin(t * 2.3 + ord(who[0])) * (1 - w)
    if p['ly'] > 45: p['lx'] += 40 * sg
    if p['ry'] > 45: p['rx'] -= 40 * sg
    b = (t + {'MOM': 0, 'KID': 1.3, 'DAD': 2.2}[who]) % 3.1
    if b < .14 and .5 < p['open'] < 1.3: p['open'] *= abs(b / .07 - 1)
    return p, ft
def dad_p(t):
    p, _ = fin(DK(t), 'DAD', t, None); st = strain(t); p['sq'] += dad_sq(t); p['lean'] += .006 * st * math.sin(t * 57); p['hy'] += 1.2 * st * math.sin(t * 71)
    if t < 1.55: p['lean'] += .07 * math.sin(t * 6.6); p['tilt'] += .05 * math.sin(t * 6.6 + 1); p['fly'] = -26 * max(0, math.sin(t * 6.6)); p['fry'] = -26 * max(0, -math.sin(t * 6.6))
    for i, s in enumerate(STEPS):                                              # stiff penguin steps
        u = (t - s) / .3
        if 0 < u < 1: q = math.sin(math.pi * u); e = 1 if i % 2 else -1; p['lean'] += .17 * e * q; p['tilt'] -= .13 * e * q; p['fly' if e > 0 else 'fry'] -= 34 * q; p['dy'] -= 8 * q; p['px'] = .9 * e
    up = seg(t, CLICK, CLICK + .15) * (1 - seg(t, PING, PING + .05)); p['dy'] -= 9 * up                                                   # on tiptoe while it holds
    return p, [(0, 0), (0, 0)]
def kid_p(t):
    p, f = fin(KK(t), 'KID', t, WK)
    if t < 2 or MINE + 1.6 < t < TRY: p['mo'] = max(p['mo'], .12 * abs(math.sin(t * 9))); p['ry'] -= 6 * math.sin(t * 4)                 # munching
    return p, f
def mom_p(t): return fin(MK(t), 'MOM', t, WM)
def lag(ch, pf, xf, t): a = geom(ch, pf(t)[0], xf(t), 0)['head']; b = geom(ch, pf(t - .07)[0], xf(t - .07), 0)['head']; return (b[0] - a[0]) / 80, (b[1] - a[1]) / 80
def dgeom(t): return geom(DADJ, dad_p(t)[0], dad_x(t), dad_y(t))
def dhead(t): return dgeom(t)['head']
def khead(t): return geom(KID, kid_p(t)[0], kid_x(t), kid_y(t))['head']
def mhead(t): return geom(MOM, mom_p(t)[0], mom_x(t), 0)['head']
def waist(t):
    """left flap end, right flap end, waistband y (world)"""
    h = dgeom(t)['hip']; g = gap(t); tr = strain(t) * 1.6 * math.sin(t * 83); y = h[1] - 34 - (10 * abs(math.sin(t * 6.5)) if t < 1.6 else 0); return (h[0] - 56 * g + tr, y), (h[0] + 56 * g + tr, y)
def btn(t): a, b = waist(t); return b[0] + 4 - 4 * (gap(t) > .05), b[1] + 6
def dad_hold(t):
    (ax, ay), (bx, by) = waist(t); h = {'l': (ax - 24, ay + 2), 'r': (bx + 28, by + 2)}
    free = seg(t, CLICK, CLICK + .16) * (1 - seg(t, PING + .28, PING + .5)); g = dgeom(t)['sp'][6]; o = {'l': (g[0] - 128, g[1] + 66), 'r': (g[0] + 128, g[1] + 66)}                                     # arms stick out stiffly
    if TAKE - .15 < t < PING + .6:
        hd = dhead(t); reach = seg(t, TAKE - .15, TAKE + .05) * (1 - seg(t, PING, PING + .2)); lift = seg(t, TAKE + .2, BITE - .1) * (1 - seg(t, BITE + .15, BITE + .4)); o['l'] = blend(o['l'], blend((kid_x(t) + 100, -225), (hd[0] - 34, hd[1] + 74), lift), reach)
        if t > BITE + .15: o['l'] = blend(o['l'], (g[0] - 120, g[1] + 10), seg(t, BITE + .15, BITE + .45) * reach)
    if PING <= t < PING + .5: u = seg(t, PING, PING + .06); o = {'l': blend(o['l'], (g[0] - 130, g[1] - 90), u), 'r': blend(o['r'], (g[0] + 130, g[1] - 90), u)}
    w = {k: blend(h[k], o[k], free) for k in 'lr'}
    v = seg(t, REAL, REAL + .15) * (1 - seg(t, REAL + 1.2, REAL + 1.4)); w['l'] = blend(w['l'], (g[0] - 105, g[1] - 150), v); return w

# ============================================================ belly + jeans, drawn between Dad's body and his arms
def heart(c, x, y, s): c.new_path(); c.move_to(x, y + s); c.curve_to(x - 1.6 * s, y - .2 * s, x - .7 * s, y - 1.2 * s, x, y - .3 * s); c.curve_to(x + .7 * s, y - 1.2 * s, x + 1.6 * s, y - .2 * s, x, y + s); fill(c, 'brick')
def button(c, x, y, r=11, a=0.): c.save(); c.translate(x, y); c.rotate(a); ell(c, 0, 0, r + 4, r + 4); fill(c, 'ink'); ell(c, 0, 0, r, r); fill(c, 'yellow'); [ell(c, e * r * .35, 0, r * .16, r * .16) or fill(c, 'ink') for e in (-1, 1)]; c.restore()
def draw_belly(t):
    def f(c):
        g = dgeom(t); hx, hy = g['hip']; j, s = belly(t); (ax, wy), (bx, _) = waist(t); gp = gap(t); hw = 82; lean = dad_p(t)[0]['lean']; muf = seg(t, CLICK, CLICK + .15) * (1 - seg(t, PING, PING + .04))
        dent = math.exp(-((t - HIT - .08) / .09) ** 2)
        # boxers in the V
        inked(c, [(hx - hw, wy - 10), (hx + hw, wy - 10), (hx + 50, hy + 46), (hx, hy + 60), (hx - 50, hy + 46)], WHITE, 5, k=.2)
        if gp > .3: [heart(c, hx + u, hy + v, 7) for u, v in ((-20, -8), (16, 4), (-2, 26), (40, -16))]
        # the belly: stretched sweater above, a strip of skin below the hem
        cx = hx + lean * 60 - 16 * dent * -1; rx = hw + 34 * s + 10 * muf; ry = 40 + 42 * s; cy = wy - 8 - ry * (.62 + .22 * muf) + j * .8
        P = [(cx + rx * (1 - (.34 * dent if math.cos(a) < -.5 else 0)) * math.copysign(abs(math.cos(a)) ** .85, math.cos(a)), cy + ry * math.sin(a) * (1 + .12 * (math.sin(a) > 0))) for a in np.linspace(0, 2 * math.pi, 17)[:-1]]
        c.save(); c.rectangle(cx - 300, cy - ry * .30, 600, 500); c.clip(); smooth(c, P, k=.5); stroke(c, 13); smooth(c, P, k=.5); fill(c, 'orange'); c.restore()
        c.save(); smooth(c, P, k=.5); c.clip(); rect(c, cx - 300, cy - ry * 1.1, 600, ry * 2.6, 'orange')
        hem = cy + ry * (.30 - .12 * (s - 1)) - 6 * muf; Q = [(cx + rx * 1.1 * u, hem - 26 * u * u + 3) for u in np.linspace(-1, 1, 9)]
        c.new_path(); [c.line_to(*q) for q in Q]; c.line_to(cx + 300, cy + 300); c.line_to(cx - 300, cy + 300); c.close_path(); fill(c, 'skin')
        N_ = 13; c.new_path(); [c.line_to(cx + rx * 1.1 * u, hem - 26 * u * u - 34 - (13 if i % 2 else 0)) for i, u in enumerate(np.linspace(-1, 1, N_))]; stroke(c, 5, 'yellow')
        c.new_path(); [c.line_to(q[0], q[1] - 5) for q in Q]; stroke(c, 17); c.new_path(); [c.line_to(q[0], q[1] - 5) for q in Q]; stroke(c, 9, mix('orange', 'ink', .22))
        ell(c, cx + rx * .55, cy + ry * .5, rx * .7, ry * .9); fill(c, 'brick', .12); ell(c, cx + 2, hem + (wy - hem) * .42 + j * .15, 6, 7.5); fill(c, mix('brick', 'ink', .45)); ell(c, cx - rx * .45, cy - ry * .1, 20, 9, -.4); fill(c, (1, 1, 1), .16); c.restore()
        # jeans: two flaps + waistband
        top_l, top_r = hx - hw - 6, hx + hw + 6
        for e, xe, xs in ((-1, ax, top_l), (1, bx, top_r)):
            xs = xs + e * 5 * muf; inked(c, [(xs, wy - 2), (xe, wy + 2), (hx + e * 26 * min(1, gp) * .6, hy + 14), (hx, hy + 52), (hx + e * 62, hy + 62), (hx + e * (hw + 2), hy + 34)], DENIM, 6, k=.18)
            inked(c, [(xs - e * -2, wy - 12), (xe, wy - 8), (xe, wy + 16), (xs, wy + 14)], mix(DENIM, 'paper', .14), 6, k=.1); ln(c, [(xs - e * 8, wy + 8), (xe + e * 7, wy + 10)], 2.6, 'yellow', .9)
            ln(c, [(hx + e * (hw - 8), wy + 26), (hx + e * (hw - 34), wy + 40), (hx + e * (hw - 40), wy + 20)], 3, 'yellow', .8); ln(c, [(xe - e * 0 + e * 6, wy + 22), (hx + e * 12, hy + 26)], 2.6, 'yellow', .8)
        if gp < .06: ln(c, [(hx, wy + 18), (hx, hy + 42)], 4, 'ink', .7)
        if t < PING: q = btn(t); button(c, *q)
        if muf > .5:                                                         # pull creases round the trapped button
            for e in (-1, 1): [ln(c, [(hx + e * 18, wy + 4 + 8 * i), (hx + e * (44 + 8 * i), wy - 2 + 15 * i)], 3, 'ink', .55) for i in range(3)]
    return f
def dad_face(t):
    puff = max(seg(t, INH, INH + .3) * (1 - seg(t, BLOOP - .02, BLOOP + .04)), .85 * seg(t, CLICK, CLICK + .2) * (1 - seg(t, PING, PING + .04)) * (1 - .7 * seg(t, TAKE + .2, BITE - .2) * (1 - seg(t, BITE + .3, BITE + .5))))
    red = max(kf(t, [(INH + .4, 0), (BLOOP, 1), (BLOOP + .4, 0)]), kf(t, [(CLICK, 0), (SHUF, .55), (BITE, .6), (PING, 1), (PING + .3, 0)]))
    def f(c, R):
        fx = clamp(dad_p(t)[0]['yaw'], -1, 1) * .4 * R
        if puff > .05:
            for e in (-1, 1): q = R * (.30 + .1 * puff + .012 * math.sin(t * 40)); ell(c, fx + e * .74 * R, .56 * R, q + 4, q * .92 + 4); fill(c, 'ink', puff); ell(c, fx + e * .72 * R, .55 * R, q, q * .92); fill(c, mix('skin', 'orange', .18 + .25 * red)); ell(c, fx + e * .78 * R, .46 * R, q * .28, q * .18); fill(c, (1, 1, 1), .35)
            c.new_path(); c.move_to(fx - .09 * R, .82 * R); c.line_to(fx + .09 * R, .82 * R); stroke(c, R * .06)
        if red > .05:
            for e in (-1, 1): ell(c, fx + e * .55 * R, .34 * R, .3 * R, .2 * R); fill(c, 'orange', .42 * red)
            for i, (u, v) in enumerate(((-.98, -.5), (1.02, -.42), (-1.12, -.02))): w = (t * 1.1 + i * .37) % 1; y = (v + .5 * w) * R; c.save(); c.translate(u * R, y); poly(c, [(0, -13), (8, 4), (0, 11), (-8, 4)]); fill(c, mix('teal', 'paper', .45), red * math.sin(math.pi * w), keep=True); stroke(c, 3, 'ink', red * math.sin(math.pi * w)); c.restore()
    return f

# ============================================================ cookie, flying button, Dad's own jeans, live props
def cookie(c, x, y, r=27, bite=0, a=0.):
    c.save(); c.translate(x, y); c.rotate(a)
    if bite: c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.new_path(); c.rectangle(-60, -60, 120, 120); c.new_sub_path(); c.arc(r * .8, -r * .65, r * .52, 0, 7); c.clip(); c.set_fill_rule(cairo.FILL_RULE_WINDING)
    ell(c, 0, 0, r + 4, r + 4); fill(c, 'ink'); ell(c, 0, 0, r, r); fill(c, mix('orange', 'yellow', .45)); [ell(c, r * u, r * v, 4.5, 4.5) or fill(c, mix('brick', 'ink', .5)) for u, v in ((-.4, -.3), (.3, -.45), (.1, .25), (-.35, .45), (.55, .2))]
    c.restore()
def cookie_at(t):
    kh = lambda q: (lambda h: (h[1][0] + 14, h[1][1] - 14))(hands_world(KID, kid_p(q)[0], kid_x(q), kid_y(q)))
    if GOT <= t < COOK - .5: return None                                       # in his pocket while he works
    if t < TAKE + .05: return *kh(t), 0, 0
    d = dad_hold(min(t, PING))['l']
    if t < PING: return d[0] + 8, d[1] - 22, int(t > BITE), 0
    if t < CATCH + .25: u = (t - PING) / (CATCH + .25 - PING); e = kh(CATCH + .25); return lerp(d[0], e[0], u), lerp(d[1] - 22, e[1], u) - 420 * 4 * u * (1 - u) * .8, 1, 9 * u
    return *kh(t), 1, 9
def flying(t):
    m = hands_world(MOM, mom_p(CATCH)[0], mom_x(CATCH), 0)[1]; P = [(PING, btn(PING)), (R1, (LAMP[0] - 40, LAMP[1] - 95)), (R2, (-60, -1010)), (R3, (PIC[0] - 20, PIC[1] + 20)), (CATCH, (m[0] + 10, m[1]))]
    for (a, p), (b, q) in zip(P, P[1:]):
        if a <= t < b: u = (t - a) / (b - a); return (*blend(p, q, u), p, u)
def draw_lampp(c, t):
    x, y = LAMP; u = t - R1; rot = .5 * math.exp(-2.2 * u) * math.sin(15 * u) if u > 0 else 0
    box(c, x + 8, y - 14, 60, 50, 'teal', 6); ell(c, x + 38, y + 12, 34, 28); fill(c, 'teal'); stroke(c, 6); ln(c, [(x + 38, y - 14), (x + 38, y - 50)], 9); c.save(); c.translate(x + 38, y - 50); c.rotate(rot); inked(c, [(-62, 0), (62, 0), (38, -92), (-38, -92)], 'yellow', 7, hard=True); c.restore()
def draw_pic(c, t):
    x, y = PIC; u = t - R3; rot = .34 * (1 - math.exp(-3 * u) * math.cos(13 * u)) if u > 0 else 0
    c.save(); c.translate(x, y - 90); c.rotate(rot); ln(c, [(-40, 22), (0, 0), (40, 22)], 4); box(c, -85, 20, 170, 140, 'yellow', 7); rect(c, -68, 37, 136, 106, mix('teal', 'paper', .3))
    for q, z, cl, r_ in ((-30, 96, 'orange', 22), (28, 96, 'brick', 19), (0, 112, 'teal', 15)): ell(c, q, 143, r_ * 1.2, r_ * 1.5); fill(c, cl); ell(c, q, z, r_ * .72, r_ * .8); fill(c, 'skin'); stroke(c, 3); c.new_path(); c.arc(q, z - 2, r_ * .72, math.pi, 0); fill(c, 'ink')
    c.restore()
def big_jeans(c, x, y, s, a, cl=DENIM2):
    c.save(); c.translate(x, y); c.rotate(a); c.scale(s, s); inked(c, [(-95, -100), (95, -100), (112, 130), (24, 130), (0, -10), (-24, 130), (-112, 130)], cl, 7, hard=True); box(c, -97, -112, 194, 28, mix(cl, 'paper', .15), 6); ln(c, [(-90, -90), (90, -90)], 3, 'yellow'); ln(c, [(0, -84), (0, -20)], 4); button(c, 0, -98)
    for e in (-1, 1): ln(c, [(e * 88, -62), (e * 52, -46), (e * 46, -82)], 3, 'yellow')
    c.restore()

# ============================================================ camera: wide enough to act in, two slow pushes, one pull-back for the ricochet
CAMX = [(0, -45), (2.2, -50), (INH, -20), (BLOOP, -10), (GOT, -60), (HIT, -70), (CLICK + .5, -50), (PERF + .4, -20), (SHUF, -10), (COOK, 0), (TAKE, 10), (BITE, 30), (PING - .1, 44), (PING + .35, -70), (CATCH, -150), (MINE, -190), (REAL, -170), (T, -170)]
CAMZ = [(0, 1.32), (2.2, 1.30), (INH, 1.32), (BLOOP - .1, 1.44), (BLOOP + .4, 1.36), (GOT + .5, 1.24), (HIT, 1.26), (CLICK + .5, 1.3), (PERF + .4, 1.36), (COOK, 1.32), (BITE - .1, 1.38), (PING - .1, 1.56), (PING + .35, 1.02), (CATCH, 1.04), (MINE + .2, 1.16), (T, 1.16)]
HITS = ((BLOOP, .5), (HIT, .8), (PING, 1.0), (CATCH, .3))
def camera(t):
    z = spline(t, CAMZ); q = sum(a * math.exp(-(t - t0) * 9) for t0, a in HITS if t >= t0); cx = clamp(spline(t, CAMX), X0 + 545 / z, X1 - 545 / z); return Cam(cx, -455 / z - 20, z, 5 * q * math.sin(t * 61), 6 * q * math.sin(t * 53 + 1))
def fx(c, t):
    def rays(t0, x, y, r0, r1, n=9, cl='yellow', d=.32, a0=-2.9, a1=-.24):
        u = (t - t0) / d
        if 0 < u < 1:
            for k in range(n): a = lerp(a0, a1, k / (n - 1)); p0 = lerp(r0, r1, ease(u)); p1 = lerp(r0, r1, ease(min(1, u * 1.7))) + 10; [ln(c, [(x + p0 * math.cos(a), y + p0 * math.sin(a)), (x + p1 * math.cos(a), y + p1 * math.sin(a))], w * (1 - u * .6), q) for w, q in ((13, 'ink'), (7, cl))]
    b = btn(min(t, PING)); d = dhead(t); m = hands_world(MOM, mom_p(t)[0], mom_x(t), 0)[1]
    rays(CLICK, b[0], b[1], 34, 74, 12, a0=0, a1=5.76); rays(PING, b[0], b[1], 40, 150, 14, d=.4, a0=0, a1=5.83); rays(HIT, -40, -330, 60, 130, 7, 'paper', a0=-2.7, a1=-1.3); rays(CATCH, m[0], m[1], 34, 80, 10, a0=0, a1=5.6)
    for tr, p in ((R1, (LAMP[0] - 40, LAMP[1] - 95)), (R2, (-60, -1010)), (R3, (PIC[0] - 20, PIC[1] + 20))): rays(tr, *p, 18, 66, 9, 'paper', .28, 0, 5.6)
    if INH - .1 < t < INH + .6:                                              # air rushing in
        for i in range(5): u = ((t - INH) * 2.4 + i * .21) % 1; a = -.5 + .25 * i; q = 210 - 110 * u; ln(c, [(d[0] + q * math.cos(a), d[1] + 50 + q * math.sin(a)), (d[0] + (q + 38) * math.cos(a), d[1] + 50 + (q + 38) * math.sin(a))], 6, WHITE, math.sin(math.pi * u))
    f = flying(t)
    if f:
        x, y, p, u = f; q = max(0, u - .55); a = blend(p, (x, y), q / max(u, .01)); ln(c, [a, (x, y)], 20, 'ink', .8); ln(c, [a, (x, y)], 11, 'yellow', .9); button(c, x, y, 17, t * 30)
    if BITE < t < BITE + .5: [ell(c, d[0] - 20 + 14 * i - 6 * (t - BITE) * 10 * (i - 1), d[1] + 74 + 420 * (t - BITE) ** 2 + 20 * i, 4, 4) or fill(c, mix('orange', 'yellow', .4)) for i in range(3)]

# ============================================================ frame
BG = None
def render_t(t):
    global BG
    if BG is None: BG = world()
    cam = camera(t); z = cam.z; x0, y0 = cam.cx - (W / 2 + cam.sx) / z, cam.cy - (H / 2 + cam.sy) / z; k = SC / z
    out = cv2.warpAffine(BG, np.float32([[k, 0, (x0 - X0) * SC], [0, k, (y0 - TOP) * SC]]), (W, H), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE).astype(np.float32); prop = dict(rim=.22, shade=.2, lit=1.0)
    def lay(fn, a, b, c_, d):
        L = Layer(cam, a, b, c_, d); fn(L.c); L.paint(out, **prop)
    def snow(c):
        c.rectangle(95, -1010, 300, 390); c.clip()
        for i in range(12): r = random.Random(i); ell(c, 95 + (r.uniform(0, 300) + 14 * math.sin(t + i)) % 300, -1010 + (r.uniform(0, 390) + t * 34) % 390, 4.5, 4.5); fill(c, (1, 1, 1))
    lay(snow, 90, -1015, 400, -615); lay(lambda c: draw_pic(c, t), PIC[0] - 160, PIC[1] - 130, PIC[0] + 160, PIC[1] + 160); lay(lambda c: draw_lampp(c, t), 280, -500, 520, -230); glow(out, cam, LAMP[0] + 38, LAMP[1] - 80, 170, 'yellow', .16)
    if t > PING - .3: mp, mf = mom_p(t); mx = mom_x(t); soft_shadow(out, cam, mx, 4, 95, 18, .3); lay(lambda c: draw_char(c, MOM, mp, mx, 0, mf, lag(MOM, mom_p, mom_x, t)), mx - 330, -800, mx + 330, 60)
    dp, df = dad_p(t); dx, dy = dad_x(t), dad_y(t); soft_shadow(out, cam, dx, 6, 135 + dy * .4, 24, .4); dg = lag(DADJ, dad_p, dad_x, t)
    lay(lambda c: draw_char(c, DADJ, dp, dx, dy, df, dg, hat=dad_face(t), mid=draw_belly(t), hold=dad_hold(t)), dx - 330, -860, dx + 330, 60)
    kp, kf_ = kid_p(t); kx, ky = kid_x(t), kid_y(t); soft_shadow(out, cam, kx, 10, 82, 18, .36); lay(lambda c: draw_char(c, KID, kp, kx, ky, kf_, lag(KID, kid_p, kid_x, t)), kx - 280, -640, kx + 280, 60)
    ck = cookie_at(t)
    if ck: lay(lambda c: cookie(c, ck[0], ck[1], 27, ck[2], ck[3]), ck[0] - 50, ck[1] - 50, ck[0] + 50, ck[1] + 50)
    if TRY - .3 < t < THROW: h = hands_world(MOM, mp, mx, 0); mxy = ((h[0][0] + h[1][0]) / 2, (h[0][1] + h[1][1]) / 2 + 82); s = seg(t, TRY - .3, TRY); lay(lambda c: big_jeans(c, *mxy, .85 * s + .05, .06 * math.sin(t * 7)), mxy[0] - 180, mxy[1] - 180, mxy[0] + 180, mxy[1] + 180)
    L = Layer(cam, cam.cx - 600, cam.cy - 1000, cam.cx + 600, cam.cy + 1000); fx(L.c, t); L.paint(out, rim=0, shade=0); return np.clip(out, 0, 255)

# ============================================================ words
def bubble(c, hx, hy, s, e, life, shout):
    """clean speech bubble: body + tail filled as one shape"""
    size = 88 if not shout else 100; c.select_font_face('Comic Relief', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size); ex = c.text_extents(s); w, h = ex.width + 96, size * 1.62; k = spring(e, .2, .55) * (1 - seg(e, life - .1, life))
    if k < .02: return
    bx, by = clamp(hx, 66 + w / 2, W - 126 - w / 2), clamp(hy - 90 - h / 2, 262 + h / 2, 1400); tx = clamp(hx - bx, -w / 2 + 60, w / 2 - 60); tip = (clamp(hx - bx, -w / 2, w / 2), h / 2 + clamp(hy - by - h / 2 - 8, 40, 95) + (215 if s.startswith('In the') else 0))
    def body():
        if shout: poly(c, [((w / 2 + (62 if i % 2 == 0 else 12)) * math.cos(a), (h / 2 + (44 if i % 2 == 0 else 8)) * math.sin(a)) for i in range(24) for a in [i * math.pi / 12]])
        else:
            c.new_path(); r = h * .46
            for ax, ay, a0 in ((w / 2 - r, -h / 2 + r, -math.pi / 2), (w / 2 - r, h / 2 - r, 0), (-w / 2 + r, h / 2 - r, math.pi / 2), (-w / 2 + r, -h / 2 + r, math.pi)): c.arc(ax, ay, r, a0, a0 + math.pi / 2)
            c.close_path()
    tail = lambda: poly(c, [(tx - 26, h / 2 - 22), tip, (tx + 26, h / 2 - 22)])
    c.save(); c.translate(bx, by + 30 * (1 - k)); c.scale(k, k); c.rotate(.02 * math.sin(e * 2))
    c.save(); c.translate(7, 11); [(f(), fill(c, 'ink', .28)) for f in (body, tail)]; c.restore(); [(f(), stroke(c, 18)) for f in (body, tail)]; [(f(), fill(c, (1, .985, .94))) for f in (body, tail)]
    c.set_font_size(size); c.move_to(-ex.width / 2 - ex.x_bearing, -ex.height / 2 - ex.y_bearing); c.set_source_rgb(*C['ink']); c.show_text(s); c.restore()
def comic_words(c, t):
    cam = camera(t); hf = dict(KID=(khead, KID), MOM=(mhead, MOM), DAD=(dhead, DAD))
    for a, b, s, who, rot, size in SFXW:
        if a <= t < b: x, y = cam.px(dad_x(t) + 230, -150) if who == 'belly' else cam.px(150, -640); sfx_word(c, x, y, s, t - a, b - a, rot, size)
    for who, a, b, s, shout in BUBBLES:
        if a <= t < b: f, ch = hf[who]; h = f(t); x, y = cam.px(h[0], h[1] - ch['R'] * (1.45 if who == 'DAD' else 1.6 if who == 'KID' else 1.9)); y -= 235 if s.startswith('In the') else 0; bubble(c, x, y, s, t - a, b - a + (1 if b >= T else 0), shout)
    if t > THROW:                                                            # his own jeans fly into the lens: the hidden cut of the loop
        u = clamp((t - THROW) / (T - THROW - .05)); h = hands_world(MOM, mom_p(THROW)[0], mom_x(THROW), 0)[1]; a = cam.px(*h); x, y = blend(a, (540, 1050), ease(u) ** .8); y -= 260 * math.sin(math.pi * u); big_jeans(c, x, y, 1.0 + 22 * u ** 3.2, 1.5 * u); rect(c, 0, 0, W, H, DENIM2, seg(u, .8, .92))
VIG = None; GR = None
def blur_amt(t): return 5 if any(a < t < b for a, b in ((RUN, HIT + .5), (PING - .03, CATCH), (BLOOP - .03, BLOOP + .2), (.1, 1.5), (REAL, REAL + 1.2))) else 1
def render(f, subs=True):
    global VIG, GR
    t = f / FPS; n = blur_amt(t); A = render_t(t) if n == 1 else sum(render_t(max(0, t + (i / (n - 1) - .5) * .4 / FPS)) for i in range(n)) / n
    if VIG is None: X, Y = np.meshgrid(np.linspace(-1, 1, W), np.linspace(-1, 1, H)); VIG = (1 - .12 * np.clip(np.hypot(X * .85, Y * .95) - .5, 0, 1) ** 1.3)[..., None].astype(np.float32); GR = np.random.default_rng(5).normal(0, 1.8, (H + 60, W + 60, 1)).astype(np.float32)
    x = np.clip(A / 255, 0, 1) ** .84; x = x * .93 + .055; mu_ = x.mean(2, keepdims=True); x = mu_ + (x - mu_) * 1.16; r = random.Random(f // 2); q, p = r.randrange(60), r.randrange(60)
    out = np.dstack([np.clip(x * 255 * VIG + GR[q:q + H, p:p + W], 0, 255).astype(np.uint8), np.full((H, W, 1), 255, np.uint8)]).copy(); s = cairo.ImageSurface.create_for_data(out, cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
    if subs: comic_words(c, t)
    s.flush(); return out
if __name__ == '__main__':
    m = sys.argv[1]
    if m == 'test': [cv2.imwrite(f'out/j{float(f):05.2f}.png', render(int(round(float(f) * FPS)))[..., :3]) for f in sys.argv[2:]]
    elif m == 'chunk':
        p = subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgra -s 1080x1920 -r {FPS} -i - -c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p {sys.argv[2]}'.split(), stdin=subprocess.PIPE); [p.stdin.write(render(f).tobytes()) for f in range(int(sys.argv[3]), int(sys.argv[4]))]; p.stdin.close(); p.wait()
    else:
        world(); n = 8; st = -(-N // n); run = []; env = dict(os.environ, CHUNK='1', OMP_NUM_THREADS='1')
        for i in range(n):
            while sum(q.poll() is None for q in run) >= (os.cpu_count() or 2): __import__('time').sleep(.5)
            run.append(subprocess.Popen([sys.executable, __file__, 'chunk', f'out/_j{i}.mp4', str(i * st), str(min(N, (i + 1) * st))], env=env))
        assert all(q.wait() == 0 for q in run); open('out/_j.txt', 'w').writelines(f"file '_j{i}.mp4'\n" for i in range(n)); subprocess.run('ffmpeg -v error -y -f concat -safe 0 -i out/_j.txt -c copy out/_silent_jeans.mp4'.split(), check=True)
