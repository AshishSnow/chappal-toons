"""Sound for ink_balloons ("Pfft. EASY.", DAD SAID EASY #2). Score: "Hall of the Mountain King" by Kevin MacLeod
(CC BY 4.0 - credit REQUIRED in every description, see music/CREDITS.md), cut to the picture in CUTS.
Track + soft object sounds only (no beds); the English cast voices are mixed in by `python3 ink_balloons.py mix`."""
import numpy as np, subprocess, wave, glob, math
from scipy.signal import butter, sosfilt, fftconvolve
import ink_balloons as V
SR = 48000; F = V.SLOWF; T = V.T; n = int(T * F * SR); rng = np.random.default_rng(57)
flt = lambda x, f, k='low', o=2: sosfilt(butter(o, f, k, fs=SR, output='sos'), x, axis=0)
# ---- the score, cut to the picture: (source start, video start, video end, gain, fade in, fade out), real seconds
E = lambda x: x * F; END = T * F; B0 = E(V.BIG0 - .6); BG = E(V.BANG); FW = E(V.LIFT); LO = E(V.LOOSE)
CUTS = [(2.60, 0, B0 + .1, 1.9, 1.6, .8),                                           # tiptoe theme: the escaped balloon, puff puff, pump pump, NEVER
        (86.84 - (FW - B0), B0, FW + .02, .95, .9, .3),                          # build-up: the giant breath, heels off the floor
        (130.17 - (BG - FW), FW, BG + .62, .62, .01, .25),                        # fast part: EASY!!, backing up to the cactus; stop chord = BANG
        (2.60 + 8, BG + .5, LO - .05, 2.1, .3, .1),                              # tiptoe: garland, "...pump?", Mom, FWOOMP, BOINK
        (140.84, LO - .05, LO + 1.25, .5, .005, .2),                             # last hits = "I loosened it for you."
        (2.60 + 16, LO + 1.3, END, 1.7, .5, .4)]                                 # tiptoe, soft: Dad starts a new balloon -> loop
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
def breath(t, d, g, x, lo=300, hi=1200):
    """a soft blow into the balloon: breathy noise that swells and fades"""
    q = tt(d); y = noise(d, lo, hi) * np.sin(math.pi * q / d) ** 1.3; put(y / np.abs(y).max(), t, g, x)
def fart(t, d, g, x):
    """the escaping balloon: a soft rubbery flutter (low-passed, no buzz)"""
    q = tt(d); f = 150 + 70 * np.sin(2 * math.pi * 3.3 * q) - 50 * q / d; ph = 2 * math.pi * np.cumsum(f) / SR
    y = (np.sin(ph) + .4 * np.sin(2 * ph)) * (.6 + .4 * np.sin(2 * math.pi * 23 * q)) * np.minimum(1, q / .02) * np.minimum(1, (d - q) / .25); y = flt(y, 900) + .25 * noise(d, 300, 1000) * np.minimum(1, (d - q) / .25)
    put(y / np.abs(y).max(), t, g, x)
def boink(t, g, x):
    q = tt(.45); f = 260 + 140 * np.exp(-q * 9); ph = 2 * math.pi * np.cumsum(f) / SR; put(flt(np.sin(ph) * np.exp(-q * 7) * np.minimum(1, q / .01), 1000), t, g, x)
# ---- footsteps (soft)
steps(V.WM, V.mom_x, 0, T, .06, 1.15); steps(V.WD, V.dad_x, 0, T, .06, 1.0)
# ---- Dad's first balloon: puffs, PFFT, it escapes FFFRRRT round the room and plops on the kid
breath(0, .9, .025, V.DX0); fart(V.REL, V.LANDK - V.REL, .07, V.DX0); thump(V.LANDK, 220, .04, V.KX, .2); K('cloth2', V.LANDK, .03, V.KX)
# ---- the kid's pump: soft pff strokes, max 2 per second; Dad's long breaths
for a, b in V.KP:
    for s in np.arange(a + .1, b - .2, .5): breath(s, .22, .012, V.KX + 150, 500, 1400)
    tok(b, .02, V.KX + 150, 620)
for k in range(int((V.NEVER - V.BLOW2) / 1.1) + 1): breath(V.BLOW2 + 1.1 * k, .8, .02 + .004 * k, V.DX0)
breath(V.BIG0 + .1, V.BIG1 - V.BIG0 - .1, .04, V.DX0, 250, 1000); thump(V.TIE + .05, 120, .05, V.DX0, .25)
# ---- Dad backs up, BANG, the garland, the cups, the shreds
q = tt(1.4); y = noise(1.4, 60, 2200) * np.exp(-q * 5) * np.minimum(1, q / .002); put(y / np.abs(y).max(), V.BANG, .2, V.bang_pt()[0]); thump(V.BANG, 70, .2, V.bang_pt()[0], .5)
K('cloth3', V.GLAND, .05, V.DEND); thump(V.GLAND, 160, .05, V.DEND, .2)
for t_, g_, x_ in sorted(V.w.hits):
    if V.BANG < t_ < T and abs(t_ - V.GLAND) > .1: thump(t_, 300, min(.03, .008 + g_ / 60000), x_, .14)
for k in range(5): tok(V.BANG + .5 + .17 * k, .006, V.bang_pt()[0] + 120 * (k - 2), 560)          # shreds landing
# ---- Mom: FWOOMP in one breath, tie, BOINK
whoosh(V.MB0 - .05, .5, .06, V.MX1, 250, 1100); tok(V.MTIE + .1, .02, V.MX1, 600); boink(V.BOP, .07, V.DEND); thump(V.BOP, 140, .04, V.DEND, .2)
breath(V.NEW1, 1.0, .02, V.DEND)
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
with wave.open('out/bl_raw.wav', 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype(np.int16).tobytes())
P = np.abs(np.fft.rfft(x[:, 0])) ** 2; fr = np.fft.rfftfreq(n, 1 / SR); sh = lambda a, b: round(100 * P[(fr > a) & (fr < b)].sum() / P.sum(), 2); print('share % <200', sh(0, 200), '200-2k', sh(200, 2000), '2-5k', sh(2000, 5000), '5k+', sh(5000, 24000))
rm = lambda y: [round(20 * math.log10(np.sqrt((y[int(a * SR):int((a + 1.24) * SR)] ** 2).mean()) + 1e-9)) for a in np.arange(0, T * F - 1, 1.24)]; print('mix ', rm(x))
