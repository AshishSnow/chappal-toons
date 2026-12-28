"""Sound for ink_midnight ("Resting my EYES.", HOLIDAY CHAOS #2). Score: "Hall of the Mountain King" by Kevin MacLeod
(CC BY 4.0 - credit REQUIRED in every description, see music/CREDITS.md), cut to the picture in CUTS.
Track + soft object sounds only (no beds); the English cast voices are mixed in by `python3 ink_midnight.py mix`."""
import numpy as np, subprocess, wave, glob, math
from scipy.signal import butter, sosfilt, fftconvolve
import ink_midnight as V
SR = 48000; F = V.SLOWF; T = V.T; n = int(T * F * SR); rng = np.random.default_rng(91)
flt = lambda x, f, k='low', o=2: sosfilt(butter(o, f, k, fs=SR, output='sos'), x, axis=0)
# ---- the score, cut to the picture: (source start, video start, video end, gain, fade in, fade out), real seconds
E = lambda x: x * F; END = T * F; BL = E(V.BLAST); BK = E(V.BONK); NY = E(V.NY)
CUTS = [(2.60, 0, E(V.COUNT) + .1, 1.9, 1.6, .8),                                   # tiptoe theme: the horn, "I'm UP!", the lids, "resting my EYES"
        (86.84 - (BL - E(V.COUNT)), E(V.COUNT), BL + .02, .95, .9, .3),          # build-up: the countdown, the run, the cannon, "Do it."
        (130.17 - (BK - BL), BL, BK + .62, .62, .01, .25),                        # fast part: FWOOOMP, Dad launched; stop chord = BONK
        (2.60 + 8, BK + .5, NY - .05, 2.1, .3, .1),                              # tiptoe: the bowl on his head, fireworks
        (140.84, NY - .05, NY + 1.25, .5, .005, .2),                             # last hits = HAPPY NEW YEAR
        (2.60 + 16, NY + 1.3, END, 1.7, .5, .4)]                                 # tiptoe, soft, under the yawn, "Guys?", "resting my eyes"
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
def horn(t, g, x, d=.55, f0=330):
    """a party blower: a soft reedy toot (sine + few harmonics, low-passed), not a buzz"""
    q = tt(d); f = f0 * (1 + .04 * np.sin(2 * math.pi * 6 * q)) * (1 + .06 * np.minimum(1, q / .08)); ph = 2 * math.pi * np.cumsum(f) / SR
    y = (np.sin(ph) + .35 * np.sin(2 * ph) + .15 * np.sin(3 * ph)) * np.minimum(1, q / .015) * np.minimum(1, (d - q) / .08); put(flt(y, 1100), t, g, x)
def snore(t, g, x, d=1.1):
    q = tt(d); y = noise(d, 90, 500) * np.sin(math.pi * q / d) ** 1.5 * (.6 + .4 * np.sin(2 * math.pi * 28 * q)); put(y / np.abs(y).max(), t, g, x)
def clang(t, g, x):
    q = tt(.9); y = sum(a * np.sin(2 * math.pi * f * q) * np.exp(-q * dk) for f, a, dk in ((410, 1, 5), (987, .5, 7), (1530, .25, 9), (2210, .12, 12))) * np.minimum(1, q / .002); put(flt(y, 3000), t, g, x); K('metalPot1', t, g * .4, x, .9, 3500)
def pop_far(t, g, x): q = tt(.6); y = noise(.6, 60, 300) * np.exp(-q * 9) * np.minimum(1, q / .004); put(y / np.abs(y).max(), t, g, x)
# ---- footsteps (soft)
steps(V.WK, V.kid_x, 0, T, .05, 1.3); steps(V.WM, V.mom_x, 0, T, .06, 1.15)
# ---- Dad snoring (soft, every breath while asleep), the kid's horn, "I'm UP!"
for t0 in np.arange(0, T, 2 * math.pi / 2.1):
    tb = t0 + (math.pi / 2 - .9) / 2.1
    if V.dad_asleep(tb + .3) and tb > -.2: snore(max(0, tb), .035, V.DADX)
    if V.kid_asleep(tb + .3) and tb > V.FLOP: snore(tb, .02, V.DADX, .8)
horn(V.HORN - .02, .05, V.KD0 + 120, .62); thump(V.JOLT, 120, .08, V.DADX, .3); K('cloth2', V.JOLT, .05, V.DADX)
K('cloth1', V.SAG0 + .2, .04, V.DADX); K('cloth3', V.SAG1, .03, V.DADX)
# ---- Mom's lids: CLANG! CLANG!
clang(V.CL1, .06, V.MD0 - 80); clang(V.CL2, .075, V.MD0 - 80)
# ---- the countdown: the run, the toy box, the heavy cannon
whoosh(V.KRUN0, .5, .03, -100, 250, 900); K('dropLeather', V.GRAB, .06, V.BOXX, .9, 3000); K('cloth4', V.GRAB + .2, .04, V.BOXX)
for k in range(4): K('cardShove1', V.DRAG0 + .25 * k, .02, V.kid_x(V.DRAG0 + .25 * k), .8, 2400)
K('cloth2', V.MUFF, .03, V.MD0); K('creak1', V.AIM + .2, .03, V.AIMX, 1.2, 2500)
for k, tn in enumerate((V.BLAST - 1.5, V.BLAST - 1.0, V.BLAST - .5)): tok(tn, .03, V.TVX, 380 + 40 * k)
# ---- FWOOOMP!! confetti, Dad launched, the hat, the lids, the bowl: BONK
thump(V.BLAST, 70, .2, V.AIMX + 150, .5); thump(V.BLAST, 150, .1, V.AIMX + 150, .3); whoosh(V.BLAST + .01, .9, .1, 300, 300, 1400)
K('cardShuffle', V.BLAST + .1, .07, 400, .9, 3500); K('cardFan1', V.BLAST + .5, .05, 500, .9, 3000); K('cardFan2', V.BLAST + 1.2, .03, 600, .9, 3000)
thump(V.KREC, 90, .1, V.KREX, .3); K('cloth4', V.KREC, .05, V.KREX); whoosh(V.LAUNCH, .5, .05, V.DADX, 250, 1000); thump(V.LANDD, 75, .14, V.DADX, .4); K('cloth1', V.LANDD, .06, V.DADX)
for t_, g_, x_ in sorted(V.w.hits):
    if V.BLAST < t_ < T and abs(t_ - V.BONK) > .1: thump(t_, 260, min(.05, .012 + g_ / 60000), x_, .16)
thump(V.BONK, 320, .18, V.DADX, .22); thump(V.BONK, 160, .1, V.DADX, .3); tok(V.BONK + .01, .06, V.DADX, 520)
for k in range(5): tok(V.BONK + .25 + .11 * k, .012, V.DADX + 60 * (k - 2), 700)                      # popcorn pitter-patter
# ---- fireworks outside: soft far pops
for k in range(9): t0 = V.BLAST + .15 + .75 * k + .2 * (k % 2); pop_far(t0, .05, 560)
# ---- Dad hops down, the yawn, the sleepy walk, the flop, Mom sits
thump(V.STAND1, 110, .08, V.DST, .25); K('cloth3', V.MSIT0 + .2, .04, V.MD0); thump(V.MSIT1 - .2, 80, .06, 720, .3)
q = tt(1.0); y = noise(1.0, 200, 900) * np.sin(math.pi * q) ** 2; put(y / np.abs(y).max(), V.YAWN, .02, V.KREX)
thump(V.FLOP, 80, .1, V.DADX, .35); K('cloth2', V.FLOP, .05, V.DADX)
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
with wave.open('out/mn_raw.wav', 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype(np.int16).tobytes())
P = np.abs(np.fft.rfft(x[:, 0])) ** 2; fr = np.fft.rfftfreq(n, 1 / SR); sh = lambda a, b: round(100 * P[(fr > a) & (fr < b)].sum() / P.sum(), 2); print('share % <200', sh(0, 200), '200-2k', sh(200, 2000), '2-5k', sh(2000, 5000), '5k+', sh(5000, 24000))
rm = lambda y: [round(20 * math.log10(np.sqrt((y[int(a * SR):int((a + 1.24) * SR)] ** 2).mean()) + 1e-9)) for a in np.arange(0, T * F - 1, 1.24)]; print('mix ', rm(x))
