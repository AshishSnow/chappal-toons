"""Sound for ink_charger ("1%.", MOM'S RULES #2). Score: "Hall of the Mountain King" by Kevin MacLeod
(CC BY 4.0 - credit REQUIRED in every description, see music/CREDITS.md), cut to the picture in CUTS.
Track + soft object sounds only (no beds); the English cast voices are mixed in by `python3 ink_charger.py mix`."""
import numpy as np, subprocess, wave, glob, math
from scipy.signal import butter, sosfilt, fftconvolve
import ink_charger as V
SR = 48000; F = V.SLOWF; T = V.T; n = int(T * F * SR); rng = np.random.default_rng(91)
flt = lambda x, f, k='low', o=2: sosfilt(butter(o, f, k, fs=SR, output='sos'), x, axis=0)
# ---- the score, cut to the picture: (source start, video start, video end, gain, fade in, fade out), real seconds
E = lambda x: x * F; END = T * F; B0 = E(V.HIDE); SP = E(V.SPL); TR = E(V.TRIP); ON = E(V.ONE)
CUTS = [(2.60, 0, B0 + .1, 1.9, 1.6, .8),                                           # tiptoe theme: the outlet, YOINK, the reel, "Charging!", Mom's rule
        (86.84 - (TR - B0), B0, TR + .02, .95, .9, .3),                          # build-up: he hides it, Dad walks in staring at his phone
        (130.17 - (SP - TR), TR, SP + .62, .62, .01, .25),                        # fast part: FWUMP, the phone flies; stop chord = SPLOOSH
        (2.60 + 8, SP + .5, ON - .05, 2.1, .3, .1),                              # tiptoe: CLONK, "Saved it!", the ladle, "...my LEVEL."
        (140.84, ON - .05, ON + 1.25, .5, .005, .2),                             # last hits = Dad sees 1%
        (2.60 + 16, ON + 1.3, END, 1.7, .5, .4)]                                 # tiptoe, soft: Dad scuttles to the outlet
def track():
    r_ = subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-i', 'music/hall_of_the_mountain_king.mp3', '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'], capture_output=True, check=True).stdout
    src = np.frombuffer(r_, np.float32).reshape(-1, 2); y = np.zeros((n + SR, 2))
    for s0, a, b, g, fi, fo in CUTS:
        q = src[int(s0 * SR):int(s0 * SR) + int((b - a) * SR)] * g; u = np.arange(len(q)) / SR; e = np.minimum(1, u / fi) * np.minimum(1, (u[-1] - u) / fo); i = int(a * SR); y[i:i + len(q)] += q * e[:, None]
    PU = 2.0 * F; k = int(PU * SR); w = np.clip((PU - np.arange(k) / SR) / 2, 0, 1)[:, None]; y[:k] -= .6 * w * flt(y[:k], 130)      # no deep booms in the quiet opening
    return y
mu = track()
# ============================================================ foley (no beds)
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
def K(name, t, g, x, rate=1.0, lp=5000): put(ken(name, rate, lp), t, g, x)
def steps(W_, xf, t0, t1, g, rate=1.15, every=1):
    ph = W_.d / W_.cyc; k = np.floor(ph * 2); idx = np.where(np.diff(k) > 0)[0]
    for j, i in enumerate(idx):
        t = i * W_.dt - .5
        if t0 < t < t1 and W_.w[i] > .3 and j % every == 0: K(f'footstep0{(j * 3) % 10}', t, g * W_.w[i], xf(t), rate, 2400)
tok = lambda t, g, x, f=420: thump(t, f, g, x, .18)
def _unused_horn(t, g, x, d=.55, f0=330):
    """a party blower: a soft reedy toot (sine + few harmonics, low-passed), not a buzz"""
    q = tt(d); f = f0 * (1 + .04 * np.sin(2 * math.pi * 6 * q)) * (1 + .06 * np.minimum(1, q / .08)); ph = 2 * math.pi * np.cumsum(f) / SR
    y = (np.sin(ph) + .35 * np.sin(2 * ph) + .15 * np.sin(3 * ph)) * np.minimum(1, q / .015) * np.minimum(1, (d - q) / .08); put(flt(y, 1100), t, g, x)
def snore(t, g, x, d=1.1):
    q = tt(d); y = noise(d, 90, 500) * np.sin(math.pi * q / d) ** 1.5 * (.6 + .4 * np.sin(2 * math.pi * 28 * q)); put(y / np.abs(y).max(), t, g, x)
def clang(t, g, x):
    q = tt(.9); y = sum(a * np.sin(2 * math.pi * f * q) * np.exp(-q * dk) for f, a, dk in ((410, 1, 5), (987, .5, 7), (1530, .25, 9), (2210, .12, 12))) * np.minimum(1, q / .002); put(flt(y, 3000), t, g, x); K('metalPot1', t, g * .4, x, .9, 3500)
def pop_far(t, g, x): q = tt(.6); y = noise(.6, 60, 300) * np.exp(-q * 9) * np.minimum(1, q / .004); put(y / np.abs(y).max(), t, g, x)
# ---- footsteps (soft)
steps(V.WK, V.kid_x, 0, T, .05, 1.3); steps(V.WM, V.mom_x, 0, T, .06, 1.15); steps(V.WD, V.dad_x, 0, T, .06, 1.0)
# ---- the short cable: YOINK, the dangling phone, the kid sits down hard
whoosh(V.YANK - .05, .35, .05, V.PIV[0] + 80, 400, 1400); thump(V.YANK, 380, .06, V.PIV[0], .15); K('cloth2', V.YANK, .04, -530)
for k in range(3): tok(V.YANK + .25 + .5 * k, .012 * (1 - .3 * k), V.PIV[0], 600)
thump(V.SITF, 90, .1, -505, .3); K('cloth4', V.SITF, .05, -505)
# ---- the reel: grab, plug, plug, the cord unrolls (one smooth whirl, not clicks)
K('dropLeather', V.GRABR, .05, V.SBX, .9, 3000); tok(V.PLUG1, .04, V.OUTX, 700); tok(V.PLUG2, .04, V.REELX, 650)
q = tt(1.6); y = noise(1.6, 200, 900) * np.sin(math.pi * q / 1.6) ** 2 * (.7 + .3 * np.sin(2 * math.pi * 1.8 * q)); put(y / np.abs(y).max(), V.WALK0, .025, V.REELX)
thump(V.SIT, 110, .07, V.CHX, .25); K('cloth3', V.SIT, .04, V.CHX); tok(V.RULE + .05, .03, V.MD0 - 100, 520)
K('cloth1', V.HIDE, .03, V.CHX)
# ---- Dad trips: FWUMP, the phone flies, SPLOOSH, rolls, CLONK
whoosh(V.TRIP, .45, .06, V.TRIPX, 250, 1000); thump(V.FWUMP, 75, .16, V.DADF, .4); K('cloth1', V.FWUMP, .06, V.DADF)
whoosh(V.TRIP + .1, .7, .04, 500, 500, 1500)
q = tt(.9); y = noise(.9, 150, 1400) * np.exp(-q * 5) * np.minimum(1, q / .005); put(y / np.abs(y).max(), V.SPL, .16, V.POTX); thump(V.SPL, 140, .12, V.POTX, .3)
for t_, g_, x_ in sorted(V.w.hits):
    if V.FWUMP < t_ < T and abs(t_ - 15.1) > .08: thump(t_, 260, min(.04, .01 + g_ / 60000), x_, .16)
thump(15.1, 300, .12, -110, .2); tok(15.11, .05, -110, 480)
for k in range(4): tok(V.SPL + .5 + .13 * k, .01, V.POTX + 80 * (k - 1), 520)                    # sauce drops landing
# ---- "Saved it!", the ladle, drips, Dad's scuttle + plug
thump(V.KNEEL, 100, .06, V.DADF, .25); K('metalPot1', V.FISH0 + .35, .03, V.POTX, 1.1, 3000)
for k in range(5): tok(V.FISH0 + .9 + .3 * k, .008, V.POTX, 560)
tok(V.ONE, .03, V.DADF, 640); tok(V.SCUT1, .04, V.REELX, 650)
# ============================================================ room + mix
def verb(x, dur, decay, lp, pre):
    q = tt(dur); ir = np.stack([flt(rng.normal(0, 1, len(q)), lp) * np.exp(-q * decay) * np.minimum(1, q / pre) for _ in (0, 1)], 1); r_ = np.random.default_rng(3)
    for c in (0, 1):
        for _ in range(9): ir[int(r_.uniform(.006, .05) * SR), c] += r_.uniform(-1, 1) * 12 * np.abs(ir).mean()
    ir /= np.sqrt((ir ** 2).sum(0)); return np.stack([fftconvolve(x[:, c], ir[:, c])[:len(x)] for c in (0, 1)], 1)
f = fx[:n] + .16 * verb(fx, .5, 10, 3600, .004)[:n]; m = mu[:n] + .3 * verb(mu, 1.5, 3.2, 4200, .012)[:n]; m = flt(m, 45, 'high')
f /= np.percentile(np.abs(f), 99.9); m /= np.percentile(np.abs(m), 99.9); env = flt(np.abs(f).max(1), 9); duck = 1 - .35 * np.clip(env / .22, 0, 1)
x = .6 * f + .38 * m * duck[:, None]; x *= np.clip(.55 + .45 * np.arange(len(x)) / (2.6 * SR), 0, 1)[:, None]      # soft start
x = flt(x, 7000, 'low', 1); x = x - .55 * flt(x, (2000, 5200), 'band', 1); x = np.tanh(x * 1.1); x /= np.abs(x).max() / .9; k = int(.05 * SR); x[-k:] *= np.linspace(1, 0, k)[:, None]
with wave.open('out/ch_raw.wav', 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype(np.int16).tobytes())
P = np.abs(np.fft.rfft(x[:, 0])) ** 2; fr = np.fft.rfftfreq(n, 1 / SR); sh = lambda a, b: round(100 * P[(fr > a) & (fr < b)].sum() / P.sum(), 2); print('share % <200', sh(0, 200), '200-2k', sh(200, 2000), '2-5k', sh(2000, 5000), '5k+', sh(5000, 24000))
rm = lambda y: [round(20 * math.log10(np.sqrt((y[int(a * SR):int((a + 1.24) * SR)] ** 2).mean()) + 1e-9)) for a in np.arange(0, T * F - 1, 1.24)]; print('mix ', rm(x))
