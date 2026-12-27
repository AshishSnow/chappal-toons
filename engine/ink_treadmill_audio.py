"""Sound for ink_treadmill (treadmill, DAD SAID EASY #1). Score: "Hall of the Mountain King" by Kevin MacLeod
(CC BY 4.0 - credit REQUIRED in every description, see music/CREDITS.md), cut to the picture in CUTS.
Ashish (25 Dec): ONLY the track + soft object sounds - no voices, no extra instruments, no beds, soft start."""
import numpy as np, subprocess, wave, glob, math
from scipy.signal import butter, sosfilt, fftconvolve
import ink_treadmill as V
SR = 48000; F = V.SLOWF; T = V.T; n = int(T * F * SR); rng = np.random.default_rng(62)
flt = lambda x, f, k='low', o=2: sosfilt(butter(o, f, k, fs=SR, output='sos'), x, axis=0)
# ---- the score, cut to the picture: (source start, video start, video end, gain, fade in, fade out), real seconds
B2, LA, CR, TP, END = V.B2 * F, V.LAUNCH * F, V.CRASH * F, V.TIP * F, T * F
CUTS = [(2.60, 0, B2 + .1, 1.9, 1.6, .8),                                # tiptoe theme: the jog, BEEP, "Faster?", "...EASY!"
        (86.84 - (V.MOMIN * F - B2), B2, V.MOMIN * F + .02, .95, .9, .3),  # build-up: the sprint, the sweatband
        (130.17 - (CR - V.MOMIN * F), V.MOMIN * F, CR + .62, .62, .01, .25),   # the fast part: Mom, cookies, the slide, the flight; stop chord = FWUMP
        (2.60, CR + .5, TP - .05, 2.1, .3, .1),                         # tiptoe: the cat runs, "The CAT can do it.", "...Show-off.", STOP, the climb
        (140.84, TP - .05, TP + 1.25, .55, .005, .2),                   # last hits = FLUMP (the laundry)
        (2.60 + 8, TP + 1.3, END, 2.1, .4, .3)]                         # tiptoe under "See you next year."
def track():
    r_ = subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-i', 'music/hall_of_the_mountain_king.mp3', '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'], capture_output=True, check=True).stdout
    src = np.frombuffer(r_, np.float32).reshape(-1, 2); y = np.zeros((n + SR, 2))
    for s0, a, b, g, fi, fo in CUTS:
        q = src[int(s0 * SR):int(s0 * SR) + int((b - a) * SR)] * g; u = np.arange(len(q)) / SR; e = np.minimum(1, u / fi) * np.minimum(1, (u[-1] - u) / fo); i = int(a * SR); y[i:i + len(q)] += q * e[:, None]
    PU = 2.0 * F; k = int(PU * SR); w = np.clip((PU - np.arange(k) / SR) / 2, 0, 1)[:, None]; y[:k] -= .6 * w * flt(y[:k], 130)      # no deep booms in the quiet opening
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
# ---- Dad on the belt (soft, every other step), the beeps
def beep(t, g, x, f=880, d=.12): q = tt(d); put(np.sin(2 * math.pi * f * q) * np.minimum(1, q / .012) * np.minimum(1, (d - q) / .03), t, g, x)
ph = V.WDR.d / V.WDR.cyc; kk = np.floor(ph * 2); idx = np.where(np.diff(kk) > 0)[0]
for j, i in enumerate(idx):
    t_ = i * V.WDR.dt - .5
    if 0 < t_ < V.STOPRUN and V.WDR.w[i] > .3 and (j % 2 == 0 or t_ < V.B2): thump(t_, 85, .05 if t_ < V.B2 else .07, V.DADRUN, .2)
beep(V.B1 - .02, .05, 360); whoosh(V.B1 + .05, .45, .07, -250, 250, 900); thump(V.B1 + .9, 90, .06, -170, .25)
beep(V.B2 - .02, .05, 360); beep(V.B2 + .16, .05, 360, 990); whoosh(V.B2 + .1, .4, .06, -200, 250, 900)
whoosh(V.BAND, .4, .06, -400, 300, 1100); K('cloth1', V.EASY - .05, .04, -170)
steps(V.WM, V.mom_x, V.MOMIN - .2, V.MOMAT + .2, .06, 1.15)
whoosh(V.LOOKC, .3, .06, -170, 300, 1100); whoosh(V.STOPRUN + .1, .5, .07, -300, 200, 800); whoosh(V.STOPRUN + .15, .4, .05, 80, 300, 1200)
whoosh(V.LAUNCH, .5, .1, -600, 250, 1100)
# ---- FWUMP: Dad in the laundry, the cat shoots out, the laundry flies, the undies, BONK
thump(V.CRASH, 75, .26, V.BASK, .5); K('cloth3', V.CRASH, .14, V.BASK); K('cloth4', V.CRASH + .05, .1, V.BASK); whoosh(V.CRASH + .02, .5, .08, V.BASK, 200, 900)
whoosh(V.CRASH + .05, .5, .05, -750, 300, 1100); thump(V.CRASH + .55, 110, .05, -640, .2)
K('cloth2', V.CRASH + .5, .07, V.BASK); thump(V.UNDIE + .45, 320, .16, V.BASK, .22); thump(V.UNDIE + .45, 160, .08, V.BASK, .3)
last = -1
for t_, g_, x_ in sorted(V.w.hits):
    if t_ > V.CRASH + .2 and t_ - last > .07 and abs(t_ - V.UNDIE - .45) > .1: K('cloth1', t_, min(.05, .01 + g_ / 40000), x_); thump(t_, 140, min(.05, g_ / 60000), x_, .15); last = t_
# ---- the cat: trots (soft), hop, lies down; kid hop off the pouf
for k in range(int((V.CATON - .35 - 14.2) * 2.2)): thump(14.2 + k / 2.2, 180, .02, V.cat_at(14.2 + k / 2.2)[0], .12)
thump(V.CATON, 140, .04, -210, .2); thump(V.HOPOFF + .35, 95, .08, 170, .25)
beep(V.STOPB - .02, .05, 400, 660); whoosh(V.STOPB + .05, .6, .05, -200, 200, 700); K('cloth1', V.STOPB + .5, .04, -210)
# ---- Dad climbs out, carries the basket, tips it: FLUMP
whoosh(V.CLIMB, .4, .05, -800, 250, 900); thump(V.CLIMB + .5, 90, .1, -750, .25); K('cloth2', V.CLIMB + .1, .06, -850)
steps(V.WDW, V.dad_x, V.CARRY, V.LIFTB, .09, .9); K('cloth3', V.CARRY, .05, -750); whoosh(V.LIFTB, .4, .05, -500, 250, 900)
whoosh(V.TIP, .5, .08, -300, 200, 900); [K(('cloth1', 'cloth2', 'cloth3', 'cloth4')[k % 4], V.TIP + .4 + .05 * k, .06, -260 + 60 * k) for k in range(6)]; thump(V.TIP + .45, 80, .09, -200, .3)
thump(V.TIP + 1.0, 90, .07, -760, .3); K('cloth4', V.NEXT - .2, .04, -560)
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
with wave.open('out/tm_raw.wav', 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype(np.int16).tobytes())
P = np.abs(np.fft.rfft(x[:, 0])) ** 2; fr = np.fft.rfftfreq(n, 1 / SR); sh = lambda a, b: round(100 * P[(fr > a) & (fr < b)].sum() / P.sum(), 2); print('share % <200', sh(0, 200), '200-2k', sh(200, 2000), '2-5k', sh(2000, 5000), '5k+', sh(5000, 24000))
rm = lambda y: [round(20 * math.log10(np.sqrt((y[int(a * SR):int((a + 1.24) * SR)] ** 2).mean()) + 1e-9)) for a in np.arange(0, T * F - 1, 1.24)]; print('mix ', rm(x))
