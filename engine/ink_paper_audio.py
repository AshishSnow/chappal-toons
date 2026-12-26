"""Sound for ink_paper (wrapping_paper). Score: "Hall of the Mountain King" by Kevin MacLeod
(CC BY 4.0 - credit REQUIRED in every description, see music/CREDITS.md), cut to the picture in CUTS.
Ashish (25 Dec): ONLY the track + soft object sounds - no voices, no extra instruments, no beds, soft start."""
import numpy as np, subprocess, wave, glob, math
from scipy.signal import butter, sosfilt, fftconvolve
import ink_paper as V
SR = 48000; F = V.SLOWF; T = V.T; n = int(T * F * SR); rng = np.random.default_rng(61)
flt = lambda x, f, k='low', o=2: sosfilt(butter(o, f, k, fs=SR, output='sos'), x, axis=0)
# ---- the score, cut to the picture: (source start, video start, video end, gain, fade in, fade out), real seconds
PU, AS, RS, PL, SL, END = V.PUSH * F, V.ASK * F, (V.RIP - .6) * F, V.PLOP * F, V.SLIP * F, T * F
CUTS = [(2.60, 0, PU + .1, 1.9, 1.6, .8),                              # tiptoe theme: "5 MINUTES. Tops.", the three armfuls
        (86.84 - (AS - PU), PU, AS + .02, .95, .9, .3),                # build-up: push, BOING, bear hug, knot, "SPOTLESS."
        (2.60 + 4, AS, RS, 1.9, .3, .05),                              # tiptoe again under "Where's the gift card?"
        (130.17 - (PL - RS), RS, PL + .62, .62, .01, .25),             # the fast part: the lunge, FWOOMP!!, the paper rain; stop chord = PLOP in the cocoa
        (2.60, PL + .5, SL - .05, 2.1, .3, .1),                         # tiptoe: digging, "This one?", "Oh, THANK you!"
        (140.84, SL - .05, SL + 1.25, .55, .005, .2),                   # last hits = the card slips
        (2.60 + 8, SL + 1.3, END - 1.3, 2.1, .4, .1),                   # tiptoe under "5 minutes. Tops."
        (140.84, END - 1.3, END, .5, .005, .2)]                        # last hits = the dive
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
# the three armfuls (paper only, soft; nothing clicky in the first 5 s)
for i, s0 in enumerate((V.SC1, V.SC2, V.SC3)):
    K('cloth%d' % (i % 4 + 1), s0, .07, -80); whoosh(s0 + .3, .45, .07, 40, 250, 1100); rustle(s0 + .8, .07, V.BAG, i); squish(s0 + .82, .05, V.BAG, .3)
# push, BOING, bear hug, knot
squish(V.PUSH + .05, .14, V.BAG, .5); K('cloth4', V.PUSH + .1, .1, V.BAG)
q = tt(.55); y = np.sin(2 * math.pi * (150 * q - 40 * q * q) + 1.2 * np.sin(2 * math.pi * 7 * q)) * np.exp(-q * 6) * np.minimum(1, q / .012); put(y, V.REL, .22, V.BAG)     # the soft BOING
whoosh(V.REL, .3, .08, V.BAG, 250, 1000); steps(V.WD, V.dad_x, V.PUSH - 1, V.SPOT + .5, .12, 1.1)
squish(V.HUG, .1, V.BAG, .6); creak(V.HUG + .2, .07, V.BAG, .7); K('cloth2', V.TIE, .08, V.BAG); K('cloth3', V.TIE + .4, .07, V.BAG)
# the lunge, FWOOMP!!, paper everywhere, PLOP
steps(V.WD, V.dad_x, V.RIP - 1, V.RIP, .14, 1.1); K('cloth1', V.RIP - .3, .1, V.BAG)
thump(V.RIP, 70, .42, V.BAG, .6); whoosh(V.RIP - .02, .7, .2, V.BAG, 200, 1300); squish(V.RIP, .16, V.BAG, .5)
for j, b in enumerate(V.BALLS[::3]):
    if j != V.COCO: rustle(b['rip'] + b['fd'], .035, b['lx'], j); squish(b['rip'] + b['fd'], .025, b['lx'], .2)
thump(V.PLOP, 320, .16, V.mug_pt(V.PLOP)[0], .2); squish(V.PLOP + .01, .12, V.mug_pt(V.PLOP)[0], .3)
# digging, the kid, the card, the dive
for j, t0 in enumerate(V.DIGT): whoosh(t0, .3, .06, -60, 300, 1200); rustle(t0 + .6, .05, -480, j)
steps(V.WK, V.kid_x, V.KIDC, V.GIVE, .07, 1.3); K('cloth2', V.GIVE, .07, -200)
q = tt(1.3); y = noise(1.3, 300, 1100) * (.5 + .5 * np.sin(q * 25) ** 2) * np.sin(math.pi * q / 1.3); put(y / np.abs(y).max(), V.SLIP, .05, -150)                 # the card flutters down
whoosh(V.DIVE - .1, .35, .12, -200, 250, 1100); thump(V.DIVE + .05, 90, .3, -220, .45); squish(V.DIVE + .05, .14, -220, .5); rustle(V.DIVE + .1, .08, -220, 1); rustle(V.DIVE + .35, .06, -260, 2)
steps(V.WK, V.kid_x, V.DIVE, T, .07, 1.3)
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
with wave.open('out/paper_raw.wav', 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype(np.int16).tobytes())
P = np.abs(np.fft.rfft(x[:, 0])) ** 2; fr = np.fft.rfftfreq(n, 1 / SR); sh = lambda a, b: round(100 * P[(fr > a) & (fr < b)].sum() / P.sum(), 2); print('share % <200', sh(0, 200), '200-2k', sh(200, 2000), '2-5k', sh(2000, 5000), '5k+', sh(5000, 24000))
rm = lambda y: [round(20 * math.log10(np.sqrt((y[int(a * SR):int((a + 1.24) * SR)] ** 2).mean()) + 1e-9)) for a in np.arange(0, T * F - 1, 1.24)]; print('mix ', rm(x))
