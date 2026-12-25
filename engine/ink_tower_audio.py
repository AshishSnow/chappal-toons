"""Sound for ink_tower (tower). Score: "Hall of the Mountain King" by Kevin MacLeod
(CC BY 4.0 - credit REQUIRED in every description, see music/CREDITS.md), cut to the picture in CUTS.
Ashish (25 Dec): ONLY the track + soft object sounds - no voices, no extra instruments, no beds, soft start."""
import numpy as np, subprocess, wave, glob, math
from scipy.signal import butter, sosfilt, fftconvolve
import ink_tower as V
SR = 48000; F = V.SLOWF; T = V.T; n = int(T * F * SR); rng = np.random.default_rng(47)
flt = lambda x, f, k='low', o=2: sosfilt(butter(o, f, k, fs=SR, output='sos'), x, axis=0)
# ---- the score, cut to the picture: (source start, video start, video end, gain, fade in, fade out), real seconds
BU, LP, CL, END = V.BUMP * F, V.LAP * F, (V.COL + .3) * F, T * F
CUTS = [(2.60, 0, 13.3, 1.9, 1.6, .8),                                 # tiptoe theme under the flick, the wobbles, the blow, the pull
        (86.84 - (BU - 13.2), 13.2, BU + .02, .95, .9, .05),           # build-up: STEADY HANDS, the block on top, the victory dance
        (130.17 - (LP - BU), BU, LP + .62, .62, .01, .25),             # the fast part: tree BONK, star, cat; its stop chord lands in Mom's lap
        (2.60, LP + .5, CL - .05, 2.1, .3, .1),                         # tiptoe again: STILL STANDING, the star toss, the careful star
        (140.84, CL - .05, CL + 1.25, .55, .005, .2),                   # last hits = KER-CLACK
        (2.60 + 8, CL + 1.3, END - 1.3, 2.1, .4, .1),                   # tiptoe under the deadpan
        (140.84, END - 1.3, END, .5, .005, .2)]                        # last hits = the button
def track():
    r_ = subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-i', 'music/hall_of_the_mountain_king.mp3', '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'], capture_output=True, check=True).stdout
    src = np.frombuffer(r_, np.float32).reshape(-1, 2); y = np.zeros((n + SR, 2))
    for s0, a, b, g, fi, fo in CUTS:
        q = src[int(s0 * SR):int(s0 * SR) + int((b - a) * SR)] * g; u = np.arange(len(q)) / SR; e = np.minimum(1, u / fi) * np.minimum(1, (u[-1] - u) / fo); i = int(a * SR); y[i:i + len(q)] += q * e[:, None]
    k = int(13 * SR); w = np.clip((13 - np.arange(k) / SR) / 2, 0, 1)[:, None]; y[:k] -= .6 * w * flt(y[:k], 130)      # no deep booms in the quiet opening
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
# the kid's flick: a soft wooden tok, the block slides out and drops on the table (nothing clicky in the first 5 s)
tok(V.FLICK, .2, 0); q = tt(.45); y = noise(.45, 200, 700) * np.sin(math.pi * q / .45); put(y / np.abs(y).max(), V.FLICK + .05, .07, -60); thump(V.FLICK + .3, 260, .14, -100, .2)
K('cloth2', V.CRACK, .1, -250); K('cloth3', V.REACH, .08, -230)
# three wobbles: a soft creak of the stack each time, bigger and bigger
creak(V.W1, .08, 0, .45); creak(V.W2, .12, 0, .6); creak(V.W3, .16, 0, .8)
whoosh(V.BLOW, .7, .12, 60, 300, 1200)                                  # the breath that saves it (air, no voice)
q = tt(.8); y = noise(.8, 180, 800) * np.sin(math.pi * q / .8) ** 2; put(y / np.abs(y).max(), V.PULL0, .1, -80)   # the slow pull
wood(V.PLACE + .3, .12, 0, 'chipsStack2', .75, 2400)
# the victory dance backwards, BONK into the tree
steps(V.WD, V.dad_x, V.YES, V.BUMP + .1, .13)
thump(V.BUMP, 110, .32, -520, .35); K('cloth4', V.BUMP, .16, -620); q = tt(1.2); y = noise(1.2, 300, 1400) * np.exp(-q * 3) * np.minimum(1, q / .02); put(y / np.abs(y).max(), V.BUMP + .05, .08, -800)   # branches swish
whoosh(V.STAR0, V.CATHIT - V.STAR0, .1, -1000, 400, 1500)
thump(V.CATHIT, 190, .22, V.CATX, .25); whoosh(V.LEAP0, V.LAND - V.LEAP0, .2, -600, 250, 1200)
thump(V.LAND, 140, .3, -120, .3); wood(V.LAND, .1, -120, 'bookPlace1', .9, 2500)
q = tt((V.SKID1 - V.LAND) * F); y = noise(len(q) / SR, 200, 900) * np.minimum(1, q / .03) * np.minimum(1, (q[-1] - q) / .1 + .05); put(y / np.abs(y).max(), V.LAND + .02, .12, 0)   # skid
whoosh(V.SKID1, V.LAP - V.SKID1, .12, 400, 300, 1300); thump(V.LAP, 110, .2, V.CHAIR - 70, .3); K('cloth1', V.LAP, .14, V.CHAIR)
for k, d in enumerate((.4, .75, 1.1, 1.45)): creak(V.LAND + d, .1 * (1 - .2 * k), 0, .3)              # the tower rocking... and staying
# the star: pluck, toss, catch, placed on top
K('cloth3', V.PLUCK, .08, V.CHAIR); whoosh(V.TOSS, V.CATCH - V.TOSS, .08, 200, 400, 1400); K('handleSmallLeather', V.CATCH, .12, -185, 1.0, 3500); tok(V.PUT, .1, 0, 600)
steps(V.WD, V.dad_x, V.STILL - 1, V.CATCH, .11)
# KER-CLACK: the whole tower pours over the kid's side
whoosh(V.PHEW + .1, .6, .08, -100, 300, 1000); thump(V.COL + .4, 90, .35, 150, .5)
names = ['chipsStack%d' % i for i in range(1, 7)] + ['chipsCollide%d' % i for i in range(1, 5)] + ['bookPlace1', 'bookPlace2', 'bookPlace3']
for n_, (key, (t0, s0, s1, a0, a1, k, d)) in enumerate(sorted(V.collapse_plan().items(), key=lambda q: q[1][0])):
    if n_ % 2 == 0: wood(t0 + d, .09 + .05 * (s1[1] == 0), s1[0], names[n_ % len(names)], .7 + .1 * (n_ % 3), 2600)
thump(V.HEADB, 210, .18, -215, .25); steps(V.WK, V.kid_x, V.COL, V.COL + .6, .1, 1.3)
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
with wave.open('out/tower_raw.wav', 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype(np.int16).tobytes())
P = np.abs(np.fft.rfft(x[:, 0])) ** 2; fr = np.fft.rfftfreq(n, 1 / SR); sh = lambda a, b: round(100 * P[(fr > a) & (fr < b)].sum() / P.sum(), 2); print('share % <200', sh(0, 200), '200-2k', sh(200, 2000), '2-5k', sh(2000, 5000), '5k+', sh(5000, 24000))
rm = lambda y: [round(20 * math.log10(np.sqrt((y[int(a * SR):int((a + 1.24) * SR)] ** 2).mean()) + 1e-9)) for a in np.arange(0, T * F - 1, 1.24)]; print('mix ', rm(x))
