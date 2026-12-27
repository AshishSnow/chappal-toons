"""Sound for ink_snowsuit (the SNOWSUIT, KID LOGIC #1). Score: "Hall of the Mountain King" by Kevin MacLeod
(CC BY 4.0 - credit REQUIRED in every description, see music/CREDITS.md), cut to the picture in CUTS.
Ashish (25 Dec): ONLY the track + soft object sounds - no voices, no extra instruments, no beds, soft start."""
import numpy as np, subprocess, wave, glob, math
from scipy.signal import butter, sosfilt, fftconvolve
import ink_snowsuit as V
SR = 48000; F = V.SLOWF; T = V.T; n = int(T * F * SR); rng = np.random.default_rng(62)
flt = lambda x, f, k='low', o=2: sosfilt(butter(o, f, k, fs=SR, output='sos'), x, axis=0)
# ---- the score, cut to the picture: (source start, video start, video end, gain, fade in, fade out), real seconds
E = lambda x: x * F; END = T * F; SL = E(V.SLAM); FW = E(V.FWUMP)
CUTS = [(2.60, 0, E(V.STOP) + .1, 1.9, 1.6, .8),                                 # tiptoe theme: zip, hat, mittens, the spin, the tip-over, "Have FUN!"
        (86.84 - (E(V.POP) - E(V.STOP)), E(V.STOP), E(V.POP) + .02, .95, .9, .3),     # build-up: "...Mom?", "I need to PEE.", the twitch, the lunge
        (130.17 - (SL - E(V.POP)), E(V.POP), SL + .62, .62, .01, .25),          # fast part: POP, the boot, the sprint; stop chord = SLAM
        (2.60 + 8, SL + .5, FW - .05, 2.1, .3, .1),                           # tiptoe: Mom with the boot on her head, FLUSH, "Ready!", the whirl
        (140.84, FW - .05, FW + 1.25, .5, .005, .2),                           # last hits = FWUMP
        (2.60 + 16, FW + 1.3, END, 2.1, .3, .3)]                               # tiptoe under "GO." and "...Mom?"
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
# ---- footsteps (soft)
steps(V.WK, V.kid_x, 0, T, .05, 1.3); steps(V.WM, V.mom_x, 0, T, .06, 1.15)
def zipper(t, g, x, d=.35, up=1):
    q = tt(d); y = noise(d, 500, 1500) * (.5 + .5 * np.sin(2 * math.pi * (60 + 50 * up * q / d) * q) ** 2) * np.sin(math.pi * q / d) ** .5; put(y / np.abs(y).max(), t, g, x)
# ---- the dressing: ZZZIP + he inflates, PLOP the hat, mittens, the scarf spin
zipper(V.ZIP - .1, .05, V.KD0); boing(V.ZIP + .02, .07, V.KD0, 110, .5); K('cloth2', V.ZIP, .05, V.KD0)
thump(V.HAT, 230, .06, V.KD0, .2); K('cloth1', V.HAT, .04, V.KD0); squish(V.MITT, .04, V.KD0 - 60, .25); squish(V.MITT + .12, .04, V.KD0 + 60, .25)
whoosh(V.SCARF0, V.SCARF1 - V.SCARF0, .06, V.KD0, 250, 900); K('cloth3', V.SCARF1 - .1, .04, V.KD0)
# ---- the tip-over, BOOF, rocking, Mom lifts him
whoosh(V.TIP, .4, .04, V.KD0, 250, 900); thump(V.TIPL, 80, .16, V.KD0 + 100, .4); K('cloth4', V.TIPL, .08, V.KD0 + 100)
for k in range(3): K('cloth1', V.TIPL + .3 + .3 * k, .025, V.KD0 + 100)
K('cloth2', V.LIFT, .05, V.KD0)
# ---- the front door opens: one soft gust
K('doorOpen_1', V.OPEN - .05, .06, 1100, .9, 3000); whoosh(V.OPEN + .1, 1.2, .05, 1100, 200, 800)
# ---- the pee dance, Mom's lunge, UNZIP, POP, the boot: CLONK
for k in range(5): K('cloth1', 12.1 + .35 * k, .02, V.THR)
whoosh(V.LUNGE, .35, .05, 800, 250, 1000); zipper(V.UNZIP - .05, .06, 950, .22, -1)
boing(V.POP, .1, V.THR, 210, .4); thump(V.POP, 140, .12, V.THR, .3); whoosh(V.POP + .02, .6, .07, 800, 300, 1300)
for t_, g_, x_ in sorted(V.w.hits):
    if V.POP + .1 < t_ < T and abs(t_ - V.BONK) > .1: thump(t_, 200, min(.05, .01 + g_ / 60000), x_, .16)
thump(V.BONK, 320, .18, V.MBONK, .22); thump(V.BONK, 160, .1, V.MBONK, .3); tok(V.BONK + .01, .06, V.MBONK, 520)
thump(V.LANDK, 100, .08, V.KLAND, .25)
# ---- the sprint, SLAM, the deadpan, FLUSH (behind the door, soft and far)
K('doorOpen_2', V.RUNE - .35, .05, V.BX, .9, 3000); K('doorClose_3', V.SLAM, .14, V.BX, .9, 3500); thump(V.SLAM, 90, .12, V.BX, .3)
K('cloth2', V.BOOTOFF, .05, V.MBONK); thump(V.BOOTOFF + .75, 120, .06, V.MBONK + 130, .2)
q = tt(1.6); y = flt(rng.normal(0, 1, len(q)), (150, 700), 'band') * np.sin(math.pi * q / 1.6) ** 1.5 * (.7 + .3 * np.sin(q * 23)); put(y / np.abs(y).max(), V.FLUSH, .045, None, -.7)
K('doorOpen_1', V.BACK - .25, .05, V.BX, .95, 3000)
# ---- ONE whirl of speed-dressing, FWUMP
whoosh(V.WHIRL, V.FWUMP - V.WHIRL, .08, 690, 200, 900); thump(V.FWUMP, 110, .12, 700, .3); boing(V.FWUMP + .02, .06, 760, 120, .45); zipper(V.FWUMP - .25, .04, 700, .2)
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
with wave.open('out/ss_raw.wav', 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype(np.int16).tobytes())
P = np.abs(np.fft.rfft(x[:, 0])) ** 2; fr = np.fft.rfftfreq(n, 1 / SR); sh = lambda a, b: round(100 * P[(fr > a) & (fr < b)].sum() / P.sum(), 2); print('share % <200', sh(0, 200), '200-2k', sh(200, 2000), '2-5k', sh(2000, 5000), '5k+', sh(5000, 24000))
rm = lambda y: [round(20 * math.log10(np.sqrt((y[int(a * SR):int((a + 1.24) * SR)] ** 2).mean()) + 1e-9)) for a in np.arange(0, T * F - 1, 1.24)]; print('mix ', rm(x))
