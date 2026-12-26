"""V4 test clip on the wet_floor scene: physics pans + cups, hit-stop, trailing mop strings, new colour. python3 ink_v4_demo.py test|chunk"""
import sys, subprocess, math, numpy as np, cv2, os
import ink_mop as V, ink4 as K
from ink3 import *
V.LIVE = True; FPS, F = V.FPS, V.SLOWF; CR = V.CRASH; REL = CR + .42
STOPS = [(CR, .20), (V.HAT, .10)]
# ---- physics
w = K.World(V.T, floor=-22); CUP = [(-12, 42), (12, 42), (15, -42), (-15, -42)]; CUPC = ('yellow', 'teal', 'brick', 'orange')
for k in range(4): w.body(f'cup{k}', CUP, 50 + 40 * k, -468, .5, .5, hold=True); w.kick(CR + .03 * k, f'cup{k}', (-420, -230, 210, 380)[k], -760 - 90 * (k % 2), (-9, 7, -6, 10)[k])
PAN = [(-30, 0), (-21, -21), (0, -30), (21, -21), (30, 0), (21, 21), (0, 30), (-21, 21)]; PY = [-1180 + 20 * (k % 2) for k in range(4)]
for k in range(4): w.body(f'pan{k}', PAN, 100 + 70 * k, PY[k], 1, .5); w.pin(f'pan{k}', 100 + 70 * k, -1300); w.kick(CR, f'pan{k}', 260 + 60 * k, 0, 0)
w.release(REL, 'pan3'); w.kick(REL + .005, 'pan3', -165, 0, 3); hd = V.mhead(V.HAT + .5); w.ball(hd[0] - 12, hd[1] - 60, 58, V.HAT, V.LIFT - .2); w.bake()
def props(c, t):
    for k in range(4):
        x, y, a = w.at(f'pan{k}', t); c.save(); c.translate(x, y); c.rotate(a)
        if k < 3 or t < REL: ln_ = -(y - y) ; V.ln(c, [(0, 0), (0, -(PY[k] + 1300))], 5)
        else: V.ln(c, [(0, 0), (0, -84)], 12)
        ell(c, 0, 0, 31, 34); fill(c, ('orange', 'teal', 'yellow', 'brick')[k], keep=True); stroke(c, 7); ell(c, -9, -10, 8, 9); fill(c, 'paper', .55); c.restore()
        x, y, a = w.at(f'cup{k}', t); c.save(); c.translate(x, y); c.rotate(a); inked(c, CUP, mix(CUPC[k], 'paper', .15), 6, hard=True); c.restore()
V.EXTRA = [(props, -900, -1420, 1300, 80)]
# ---- mop strings
def anch(t): h, tp = V.mop_at(t); return h[0], h[1], math.atan2(h[1] - tp[1], h[0] - tp[0])
strings = K.chains(anch, V.T, floor=62); CUR = [0]
def mop_draw(c, hx_, hy, tx, ty):
    V.ln(c, [(hx_, hy), (tx, ty)], 17); V.ln(c, [(hx_, hy), (tx, ty)], 9, V.WOOD); S = strings(CUR[0])
    S = S + (np.array([hx_, hy]) - S[len(S) // 2, 0])
    for wd in (16, 9):
        for i, q in enumerate(S): smooth(c, [tuple(p) for p in q], closed=False); stroke(c, wd, 'ink' if wd == 16 else mix('paper', 'teal', .15 + .14 * (i % 2)))
    a = math.atan2(ty - hy, tx - hx_); c.save(); c.translate(hx_, hy); c.rotate(a + math.pi / 2); V.box(c, -36, -26, 72, 24, mix('navy', 'teal', .3), 5); c.restore()
V.mop_draw = mop_draw
_rt = V.render_t
def render_t(t, tc=None): CUR[0] = t if tc is None else tc; return _rt(t, tc)
# ---- colour: a calmer, cooler, mid-value band behind the action
def world():
    f = 'out/world_v4.npy'
    if not os.path.exists(f):
        A = V.paint_world().astype(np.float32); y = np.arange(A.shape[0]) / V.SC + V.TOP - 60; b = np.clip((y + 1000) / 420, 0, 1) * (y < V.SEAM); b = cv2.GaussianBlur(b.astype(np.float32).reshape(-1, 1), (1, 9), 0)[:, 0]
        hi, lo = A.max(2), A.min(2); pale = np.clip(1 - ((hi - lo) / (hi + 1) - .16) / .16, 0, 1) * np.clip((lo - 120) / 50, 0, 1)      # walls + tiles only: props keep their colour
        k = (pale * b[:, None])[..., None]; np.save(f, np.clip(A * (1 - k * np.array([.07, .11, .29], np.float32)), 0, 255).astype(np.uint8))
    return np.load(f, mmap_mode='r')
V.world = world
# ---- squash on landings
_kid, _mom = V.kid_p, V.mom_p
def land(t, ts, a=.17):
    s = 0
    for t0 in ts:
        if t0 < t < t0 + .6: s += -a * math.exp(-(t - t0) * 9) * math.cos((t - t0) * 26)
    return s
def kid_p(t): p, ft = _kid(t); p['sq'] += land(t, (V.HOP1 + .3, V.HOP2 + .3, V.BACK1 + .3, V.BACK2 + .3, V.SURF, 9.32, V.STOP)); return p, ft
def mom_p(t): p, ft = _mom(t); p['sq'] += land(t, (V.SIT, V.HAT, PANHIT), .13); return p, ft
_py = [w.at('pan3', REL + .02 + k / 240)[1] for k in range(400)]; PANHIT = REL + .02 + next(k for k in range(399) if _py[k + 1] < _py[k] - .5) / 240; V.kid_p, V.mom_p = kid_p, mom_p
_cam = V.camera
def camera(t): c = _cam(t); x, y = K.shake(t, ((CR, .95), (V.HAT, .5), (PANHIT, .45))); c.sx, c.sy = x, y; return c
V.camera = camera
FASTS = ((V.RUN, V.STOP), (V.LUNGE, V.HAT + .15), (V.YANK, V.YANK + .5), (V.LIFT, V.LIFT + .45), (V.HOP1, V.HOP1 + .3), (V.HOP2, V.HOP2 + .3))
VIG = None
def render(f, subs=True):
    global VIG
    t = f / FPS / F; fast = any(a <= t < b for a, b in FASTS); st = 1 if fast else 2; q = (f // st) * st / FPS / F; tc = K.warp(q, STOPS); fz = K.frozen(t, STOPS)
    A = render_t(t, tc)
    if fast and not fz: A = .8 * A + .2 * render_t(t, max(0, tc - .8 / FPS / F))                    # one ghost: a drawn "multiple", not a blur
    if fz: A = cv2.warpAffine(A.astype(np.float32), np.float32([[1, 0, 7 * fz * (1 if f % 2 else -1)], [0, 1, 0]]), (W, H), borderMode=cv2.BORDER_REPLICATE)
    if VIG is None: X, Y = np.meshgrid(np.linspace(-1, 1, W), np.linspace(-1, 1, H)); VIG = (1 - .16 * np.clip(np.hypot(X * .85, Y * .95) - .5, 0, 1) ** 1.3)[..., None].astype(np.float32)
    build = clamp((t - V.RUN) / 1.6) * (t < CR + .3); dead = clamp((t - V.HAT - .3) / .6) * (t < V.DIN); G = K.grade(A, f, VIG, warm=build - .5 * dead, sat=1 + .08 * build - .06 * dead)
    k0 = int(math.ceil(CR * FPS * F)); hit = 0 <= f - k0 < 2
    if hit: g = cv2.GaussianBlur(G.mean(2), (0, 0), 1.5); G = np.where((g < np.percentile(g, 13))[..., None], np.array(C['ink'][::-1]) * 255, np.array(mix('yellow', 'paper', .35)[::-1]) * 255).astype(np.uint8)
    out = np.dstack([G, np.full((H, W, 1), 255, np.uint8)]).copy(); s = cairo.ImageSurface.create_for_data(out, cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
    if hit:
        px, py = V.camera(t).px(V.BUCK, -200); c.set_source_rgb(*C['ink'])
        for k in range(28): a = k / 28 * 2 * math.pi + .1 * (k % 3); poly(c, [(px + 430 * math.cos(a), py + 430 * math.sin(a)), (px + 1400 * math.cos(a + .018), py + 1400 * math.sin(a + .018)), (px + 1400 * math.cos(a - .018), py + 1400 * math.sin(a - .018))]); c.fill()
    if subs: V.comic_words(c, t)
    s.flush(); return out
if __name__ == '__main__':
    print('pan hits head', PANHIT, 'contacts', len(w.hits))
    if sys.argv[1] == 'test':
        L = [cv2.resize(render(int(round(float(x) * FPS * F)))[..., :3], (360, 640), interpolation=cv2.INTER_AREA) for x in sys.argv[2:]]; n = 6; L += [L[0] * 0] * (-len(L) % n); cv2.imwrite('out/v4_sheet.jpg', np.vstack([np.hstack(L[i:i + n]) for i in range(0, len(L), n)]))
    else:
        a, b = int(sys.argv[3]), int(sys.argv[4]); p = subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgra -s 1080x1920 -r {FPS} -i - -c:v libx264 -preset veryfast -crf 17 -tune animation -pix_fmt yuv420p {sys.argv[2]}'.split(), stdin=subprocess.PIPE); [p.stdin.write(render(f).tobytes()) for f in range(a, b)]; p.stdin.close(); p.wait()
