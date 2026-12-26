"""Sound for ink_mop (wet_floor). Score: "Hall of the Mountain King" by Kevin MacLeod
(CC BY 4.0 - credit REQUIRED in every description, see music/CREDITS.md), cut to the picture in CUTS.
Ashish (25 Dec): ONLY the track + soft object sounds - no voices, no extra instruments, no beds, soft start."""
import numpy as np, subprocess, wave, glob, math
from scipy.signal import butter, sosfilt, fftconvolve
import ink_mop as V
SR = 48000; F = V.SLOWF; T = V.T; n = int(T * F * SR); rng = np.random.default_rng(62)
flt = lambda x, f, k='low', o=2: sosfilt(butter(o, f, k, fs=SR, output='sos'), x, axis=0)
# ---- the score, cut to the picture: (source start, video start, video end, gain, fade in, fade out), real seconds
RN, SP, CR, DN, PT, END = V.RUN * F, V.SPIN * F, V.CRASH * F, V.DIN * F, V.POINT * F, T * F
CUTS = [(2.60, 0, RN + .1, 1.9, 1.6, .8),                               # tiptoe theme: "Just MOPPED.", the sock, the cushions, "Nice TRY."
        (86.84 - (SP - RN), RN, SP + .02, .95, .9, .3),                 # build-up: the run-up, the cushion surf, "DON'T!!"
        (130.17 - (CR - SP), SP, CR + .62, .62, .01, .25),              # the fast part: the spin; stop chord = SPLOOSH
        (2.60, CR + .5, DN - .05, 2.1, .3, .1),                         # tiptoe: "No footprints.", "Just... MOPPED."
        (140.84, DN - .05, DN + 1.25, .55, .005, .2),                   # last hits = Dad's first STOMPs
        (2.60 + 8, DN + 1.3, PT - .05, 2.1, .4, .1),                    # tiptoe: lunch, the juice, the mop, "Who made this MESS?"
        (140.84, PT - .05, END, .5, .005, .2)]                          # last hits = they point at his boots
def track():
    r_ = subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-i', 'music/hall_of_the_mountain_king.mp3', '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'], capture_output=True, check=True).stdout
    src = np.frombuffer(r_, np.float32).reshape(-1, 2); y = np.zeros((n + SR, 2))
    for s0, a, b, g, fi, fo in CUTS:
        q = src[int(s0 * SR):int(s0 * SR) + int((b - a) * SR)] * g; u = np.arange(len(q)) / SR; e = np.minimum(1, u / fi) * np.minimum(1, (u[-1] - u) / fo); i = int(a * SR); y[i:i + len(q)] += q * e[:, None]
    PU = V.HOP1 * F; k = int(PU * SR); w = np.clip((PU - np.arange(k) / SR) / 2, 0, 1)[:, None]; y[:k] -= .6 * w * flt(y[:k], 130)      # no deep booms in the quiet opening
    return y
mu = track()
# ============================================================ foley (no beds, no voices)
fx = np.zeros((n + 2 * SR, 2)); _c = {}
def ken(name, rate=1.0, lp=6000):
    if name not in _c: p = glob.glob(f'sfx_lib/kenney/**/{name}.ogg', recursive=True)[0]; _c[name] = np.frombuffer(subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-i', p, '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True).stdout, np.float32)
    x = _c[name]; x = np.interp(np.arange(0, len(x), rate), np.arange(len(x)), x); x = flt(x, lp); return x / (np.abs(x).max() + 1e-9)
def put(x, t, g, wx=None, pan=0):
    if wx is not None: cam = V.camera(min(max(t, 0), T)); pan = max(-.8, min(.8, (wx - cam.cx) * cam.z / 640))
    i = int(max(0, t) * F * SR); x = x[:len(fx) - i]; a = (pan * .85 + 1) * math.pi / 4; fx[i:i + len(x), 0] += x * g * math.cos(a) * 1.3; fx[i:i + len(x), 1] += x * g * math.sin(a) * 1.3
tt = lambda d: np.arange(int(d * SR)) / SR
def noise(d, lo, hi): return flt(rng.normal(0, 1, int(d * SR)), (lo, hi), 'band')
def whoosh(t, d, g, x, lo=250, hi=1500): q = tt(d); y = noise(d, lo, hi) * np.sin(math.pi * q / d) ** 2; put(y / np.abs(y).max(), t, g, x)
def thump(t, f, g, x, d=.4): q = tt(d); put(np.sin(2 * math.pi * (f * q + f * .035 * (1 - np.exp(-30 * q)))) * np.exp(-q * 11) * np.minimum(1, q / .003), t, g, x)
def squish(t, g, x, d=.35): q = tt(d); y = noise(d, 120, 900) * np.exp(-q * 7) * np.minimum(1, q / .02); put(y / np.abs(y).max(), t, g, x)
def K(name, t, g, x, rate=1.0, lp=5000): put(ken(name, rate, lp), t, g, x)
def steps(W_, xf, t0, t1, g, rate=1.15, every=1):
    ph = W_.d / W_.cyc; k = np.floor(ph * 2); idx = np.where(np.diff(k) > 0)[0]
    for j, i in enumerate(idx):
        t = i * W_.dt - .5
        if t0 < t < t1 and W_.w[i] > .3 and j % every == 0: K(f'footstep0{(j * 3) % 10}', t, g * W_.w[i], xf(t), rate, 2400)
tok = lambda t, g, x, f=420: thump(t, f, g, x, .18)
def wood(t, g, x, name='chipsStack1', rate=.8, lp=2600): K(name, t, g, x, rate, lp)
def creak(t, g, x, d=.5): q = tt(d); y = noise(d, 180, 900) * (.4 + .6 * np.sin(q * 70) ** 2) * np.sin(math.pi * q / d); put(y / np.abs(y).max(), t, g, x)
def rustle(t, g, x, k=1): K(('bookFlip1', 'bookFlip2', 'bookFlip3')[k % 3], t, g, x, .9, 2000)
def boing(t, g, x, f0=150, d=.55):
    q = tt(d); y = np.sin(2 * math.pi * (f0 * q - 40 * q * q) + 1.2 * np.sin(2 * math.pi * 7 * q)) * np.exp(-q * 6) * np.minimum(1, q / .012); put(y, t, g, x); whoosh(t, .3, g * .35, x, 250, 1000)
def splash(t, g, x, d=1.0):
    q = tt(d); y = noise(d, 150, 1800) * np.exp(-q * 4.5) * np.minimum(1, q / .01) + .5 * noise(d, 80, 400) * np.exp(-q * 7); put(y / np.abs(y).max(), t, g, x)
    for k in range(6): squish(t + .12 + .1 * k, g * .25, x + 60 * (k - 3), .2)
# the sock + the mop wipe (soft: nothing clicky in the first 5 s)
K('cloth1', .3, .04, -880); squish(V.STEP, .07, -770, .3); whoosh(V.WIPE, .35, .07, -800, 250, 900); K('cloth2', V.WIPE + .05, .05, -800); thump(V.WIPE + .4, 90, .08, -960, .3)
[whoosh(2.4 + .5 * i, .4, .025, V.mom_x(2.4 + .5 * i) - 200, 250, 800) for i in range(6)]                     # mopping
steps(V.WK, V.kid_x, 0, 8.6, .06, 1.3)
# three cushions, two hops, the yank, the windmill, two hops back
for tt_, x_ in zip(V.TOSS, V.CUSHX): K('cloth3', tt_ - .05, .06, -1060); whoosh(tt_, .4, .05, (x_ - 1060) / 2, 250, 900); thump(tt_ + .42, 85, .1, x_, .3)
for a, x_ in ((V.HOP1, -600), (V.HOP2, -350), (V.BACK1, -600), (V.BACK2, -880)): whoosh(a, .3, .04, x_, 250, 800); thump(a + .3, 95, .1, x_, .25); squish(a + .3, .04, x_, .25)
whoosh(V.YANK, .45, .1, -60, 250, 1100); thump(V.YANK + .5, 80, .1, 290, .3); [whoosh(V.YANK + .3 + .48 * i, .4, .035, -350, 200, 700) for i in range(5)]
# the run, the surf, the lunge, the spin, SPLOOSH, the bucket hat
steps(V.WK, V.kid_x, 8.6, V.SURF, .09, 1.4); thump(V.SURF, 90, .12, -600, .3); q = tt(1.8); y = noise(1.8, 150, 600) * np.sin(math.pi * q / 1.8) ** 1.5; put(y / np.abs(y).max(), V.SURF, .07, 200)
thump(9.32, 90, .08, V.surf_x(9.32), .25); whoosh(V.LUNGE, .3, .1, 40, 250, 1000); [whoosh(V.SPIN + .18 * i, .25, .06, V.mom_x(V.SPIN + .18 * i), 300, 1100) for i in range(4)]
thump(V.CRASH, 120, .2, V.BUCK, .35); splash(V.CRASH + .02, .34, V.BUCK); thump(V.SIT, 70, .26, 320, .45); thump(V.HAT, 240, .16, 320, .3); squish(V.HAT, .1, 320, .3)
thump(V.STOP, 85, .07, 960, .25)
# the fridge, the juice, the bucket off
K('doorOpen_1', V.OPEN - .05, .08, 1000, .9, 3000); K('cloth4', V.JUICE, .05, 1000); K('doorClose_2', V.SHUT + .1, .07, 1000, .9, 2500)
whoosh(V.LIFT, .35, .05, 400, 250, 900); thump(V.LIFT + .45, 160, .1, 480, .25); squish(V.LIFT + .1, .06, 330, .3)
# Dad: the back door, STOMP STOMP, the juice, the mop
K('doorOpen_2', V.DOORO, .09, -1060, .9, 3000); K('doorClose_1', 17.45, .06, -1060, .9, 2500)
ph = V.WD.d / V.WD.cyc; kk = np.floor(ph * 2); idx = np.where(np.diff(kk) > 0)[0]
for j, i in enumerate(idx):
    t_ = i * V.WD.dt - .5
    if V.DIN < t_ < V.ARR + .1 and V.WD.w[i] > .3: K(f'footstep0{(j * 3) % 10}', t_, .22, V.dad_x(t_), .8, 1800); thump(t_, 70, .12, V.dad_x(t_), .25); squish(t_ + .02, .05, V.dad_x(t_), .2)
K('cloth2', V.TAKE, .06, 860); K('cloth1', V.MOPOUT, .05, 450); K('cloth3', V.MOPTAKE, .06, 700); whoosh(V.MESS - .05, .3, .05, 600, 250, 900); whoosh(V.POINT, .3, .05, 500, 250, 900)
# ============================================================ room + mix
def verb(x, dur, decay, lp, pre):
    q = tt(dur); ir = np.stack([flt(rng.normal(0, 1, len(q)), lp) * np.exp(-q * decay) * np.minimum(1, q / pre) for _ in (0, 1)], 1); r_ = np.random.default_rng(3)
    for c in (0, 1):
        for _ in range(9): ir[int(r_.uniform(.006, .05) * SR), c] += r_.uniform(-1, 1) * 12 * np.abs(ir).mean()
    ir /= np.sqrt((ir ** 2).sum(0)); return np.stack([fftconvolve(x[:, c], ir[:, c])[:len(x)] for c in (0, 1)], 1)
f = fx[:n] + .16 * verb(fx, .5, 10, 3600, .004)[:n]; m = mu[:n] + .3 * verb(mu, 1.5, 3.2, 4200, .012)[:n]; m = flt(m, 45, 'high')
f /= np.percentile(np.abs(f), 99.9); m /= np.percentile(np.abs(m), 99.9); env = flt(np.abs(f).max(1), 9); duck = 1 - .35 * np.clip(env / .22, 0, 1)
x = .6 * f + .38 * m * duck[:, None]; x *= np.clip(.55 + .45 * np.arange(len(x)) / (2.6 * SR), 0, 1)[:, None];      # soft start: the first 2 s quieter than the rest
x = flt(x, 7000, 'low', 1); x = x - .55 * flt(x, (2000, 5200), 'band', 1); x = np.tanh(x * 1.1); x /= np.abs(x).max() / .9; k = int(.05 * SR); x[-k:] *= np.linspace(1, 0, k)[:, None]
with wave.open('out/mop_raw.wav', 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype(np.int16).tobytes())
P = np.abs(np.fft.rfft(x[:, 0])) ** 2; fr = np.fft.rfftfreq(n, 1 / SR); sh = lambda a, b: round(100 * P[(fr > a) & (fr < b)].sum() / P.sum(), 2); print('share % <200', sh(0, 200), '200-2k', sh(200, 2000), '2-5k', sh(2000, 5000), '5k+', sh(5000, 24000))
rm = lambda y: [round(20 * math.log10(np.sqrt((y[int(a * SR):int((a + 1.24) * SR)] ** 2).mean()) + 1e-9)) for a in np.arange(0, T * F - 1, 1.24)]; print('mix ', rm(x))
