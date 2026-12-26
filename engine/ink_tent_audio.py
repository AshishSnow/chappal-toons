"""Sound for ink_tent (popup_tent). Score: "Hall of the Mountain King" by Kevin MacLeod
(CC BY 4.0 - credit REQUIRED in every description, see music/CREDITS.md), cut to the picture in CUTS.
Ashish (25 Dec): ONLY the track + soft object sounds - no voices, no extra instruments, no beds, soft start."""
import numpy as np, subprocess, wave, glob, math
from scipy.signal import butter, sosfilt, fftconvolve
import ink_tent as V
SR = 48000; F = V.SLOWF; T = V.T; n = int(T * F * SR); rng = np.random.default_rng(61)
flt = lambda x, f, k='low', o=2: sosfilt(butter(o, f, k, fs=SR, output='sos'), x, axis=0)
# ---- the score, cut to the picture: (source start, video start, video end, gain, fade in, fade out), real seconds
PU = V.B2 * F; W3_, DN, B3_, CV, FL, B4_, END = V.W3 * F, V.DONE * F, (V.B3 - .5) * F, V.COVER * F, V.FLICK * F, V.B4 * F, T * F
CUTS = [(2.60, 0, W3_ + .1, 1.9, 1.6, .8),                              # tiptoe theme: "Folds in 2 seconds.", BOING, "Again.", the squash, BOOOING
        (86.84 - (DN - W3_), W3_, DN + .02, .95, .9, .3),               # build-up: the fight cloud, "STAY. DOWN!!" -> the flat disc
        (2.60 + 4, DN, B3_, 1.9, .3, .05),                              # tiptoe again under "TWO. Seconds."
        (130.17 - (CV - B3_), B3_, CV + .62, .62, .01, .25),            # the fast part: BOING, the lamp, the shade; stop chord = the tent lands on Dad
        (2.60, CV + .5, FL - .05, 2.1, .3, .1),                         # tiptoe: "...Cozy.", the kid runs over
        (140.84, FL - .05, FL + 1.25, .55, .005, .2),                   # last hits = FWIP!
        (2.60 + 8, FL + 1.3, B4_ - .05, 2.1, .4, .1),                   # tiptoe under "Like THIS." / "...I loosened it."
        (140.84, B4_ - .05, END, .5, .005, .2)]                         # last hits = it pops open over Mom
def track():
    r_ = subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-i', 'music/hall_of_the_mountain_king.mp3', '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'], capture_output=True, check=True).stdout
    src = np.frombuffer(r_, np.float32).reshape(-1, 2); y = np.zeros((n + SR, 2))
    for s0, a, b, g, fi, fo in CUTS:
        q = src[int(s0 * SR):int(s0 * SR) + int((b - a) * SR)] * g; u = np.arange(len(q)) / SR; e = np.minimum(1, u / fi) * np.minimum(1, (u[-1] - u) / fo); i = int(a * SR); y[i:i + len(q)] += q * e[:, None]
    k = int(PU * SR); w = np.clip((PU - np.arange(k) / SR) / 2, 0, 1)[:, None]; y[:k] -= .6 * w * flt(y[:k], 130)      # no deep booms in the quiet opening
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
# the fold, BOING 1 (soft: nothing clicky in the first 5 s)
K('cloth1', .2, .05, V.TENT0); K('cloth2', V.F1, .07, V.TENT0); squish(V.F1 + .3, .06, V.TENT0, .5); creak(V.F1 + .5, .04, V.TENT0, .6)
boing(V.B1, .2, V.TENT0); thump(V.B1 + .12, 80, .16, -440, .4); K('cloth3', V.B1 + .1, .06, -440)
# "Again.", the jump, sitting on it, BOOOING
steps(V.WK, V.kid_x, 0, V.T, .06, 1.3); whoosh(V.SIT, .4, .07, -300, 250, 1000); squish(V.SIT + .4, .12, -110, .6); creak(V.SIT + .7, .06, -110, .8)
boing(V.B2, .3, -110, 120, .8); whoosh(V.B2 + .05, .8, .12, -250, 250, 1200); thump(V.LAND2, 75, .26, -400, .5); K('cloth4', V.LAND2, .08, -400)
# the fight cloud
whoosh(V.W3 + .05, .4, .1, -300); [thump(V.W3 + .3 + .33 * i, 90 + 25 * (i % 3), .12, V.cloud_x(V.W3 + .3 + .33 * i), .25) for i in range(7)]
[K('cloth%d' % (i % 4 + 1), V.W3 + .45 + .4 * i, .07, V.cloud_x(V.W3 + .45 + .4 * i)) for i in range(6)]; squish(V.DONE - .1, .1, -200, .4)
# the disc twitches, BOING 3 -> CLONK -> the shade -> FLUMP on Dad
steps(V.WM, V.mom_x, V.SLIP, V.B3, .09, 1.1); creak(V.SLIP + .1, .05, -100, .4)
boing(V.B3, .26, -80, 160, .5); whoosh(V.B3 + .05, .5, .12, 50, 250, 1300); thump(V.LAMP, 380, .14, V.LAMPX, .2); wood(V.LAMP + .01, .1, V.LAMPX)
whoosh(V.LAMP + .05, .6, .08, 400, 300, 1200); thump(V.SHADE, 300, .07, V.DADX, .15); thump(V.COVER, 70, .3, V.DADX, .5); squish(V.COVER, .14, V.DADX, .5); K('cloth2', V.COVER + .05, .08, V.DADX)
# the kid runs over, lifts it, FWIP!
steps(V.WM, V.mom_x, V.RUN, V.HAND, .08, 1.1); K('cloth1', V.GRAB, .08, 380); whoosh(V.FLICK, .32, .14, 380, 300, 1300); K('cloth4', V.FLICK + .05, .09, 380); squish(V.FLICK + .3, .07, 380, .25)
# the handover, BOING over Mom
K('cloth3', V.HAND, .07, 150); boing(V.B4, .26, 60, 140, .6); K('cloth2', V.B4 + .1, .08, 60)
# ============================================================ room + mix
def verb(x, dur, decay, lp, pre):
    q = tt(dur); ir = np.stack([flt(rng.normal(0, 1, len(q)), lp) * np.exp(-q * decay) * np.minimum(1, q / pre) for _ in (0, 1)], 1); r_ = np.random.default_rng(3)
    for c in (0, 1):
        for _ in range(9): ir[int(r_.uniform(.006, .05) * SR), c] += r_.uniform(-1, 1) * 12 * np.abs(ir).mean()
    ir /= np.sqrt((ir ** 2).sum(0)); return np.stack([fftconvolve(x[:, c], ir[:, c])[:len(x)] for c in (0, 1)], 1)
f = fx[:n] + .16 * verb(fx, .5, 10, 3600, .004)[:n]; m = mu[:n] + .3 * verb(mu, 1.5, 3.2, 4200, .012)[:n]; m = flt(m, 45, 'high')
f /= np.percentile(np.abs(f), 99.9); m /= np.percentile(np.abs(m), 99.9); env = flt(np.abs(f).max(1), 9); duck = 1 - .35 * np.clip(env / .22, 0, 1)
x = .5 * f + .42 * m * duck[:, None]; x *= np.clip(.55 + .45 * np.arange(len(x)) / (2.6 * SR), 0, 1)[:, None];      # soft start: the first 2 s quieter than the rest
x = flt(x, 7000, 'low', 1); x = x - .55 * flt(x, (2000, 5200), 'band', 1); x = np.tanh(x * 1.1); x /= np.abs(x).max() / .9; k = int(.05 * SR); x[-k:] *= np.linspace(1, 0, k)[:, None]
with wave.open('out/tent_raw.wav', 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype(np.int16).tobytes())
P = np.abs(np.fft.rfft(x[:, 0])) ** 2; fr = np.fft.rfftfreq(n, 1 / SR); sh = lambda a, b: round(100 * P[(fr > a) & (fr < b)].sum() / P.sum(), 2); print('share % <200', sh(0, 200), '200-2k', sh(200, 2000), '2-5k', sh(2000, 5000), '5k+', sh(5000, 24000))
rm = lambda y: [round(20 * math.log10(np.sqrt((y[int(a * SR):int((a + 1.24) * SR)] ** 2).mean()) + 1e-9)) for a in np.arange(0, T * F - 1, 1.24)]; print('mix ', rm(x))
