"""Sound for ink_vr (vr_menu). Score: "Hall of the Mountain King" by Kevin MacLeod
(CC BY 4.0 - credit REQUIRED in every description, see music/CREDITS.md), cut to the picture in CUTS.
Ashish (25 Dec): ONLY the track + soft object sounds - no voices, no extra instruments, no beds, soft start."""
import numpy as np, subprocess, wave, glob, math
from scipy.signal import butter, sosfilt, fftconvolve
import ink_vr as V
SR = 48000; F = V.SLOWF; T = V.T; n = int(T * F * SR); rng = np.random.default_rng(53)
flt = lambda x, f, k='low', o=2: sosfilt(butter(o, f, k, fs=SR, output='sos'), x, axis=0)
# ---- the score, cut to the picture: (source start, video start, video end, gain, fade in, fade out), real seconds
DU, RN, WH, MN, END = V.DUCK * F, V.RUN * F, V.WHUMP * F, V.MENU * F, T * F
CUTS = [(2.60, 0, DU + .1, 1.9, 1.6, .8),                              # tiptoe theme: "So SILLY.", the hand-over, "ONE minute."
        (86.84 - (RN - DU), DU, RN + .02, .95, .9, .05),               # build-up under the duck and the punches
        (130.17 - (WH - RN), RN, WH + .62, .62, .01, .25),             # the fast part: the charge, the kick, the lamp, the tree; stop chord = WHUMP
        (2.60, WH + .5, MN - .05, 2.1, .3, .1),                         # tiptoe again: "Huh?!", the rolling bauble, "I WON."
        (140.84, MN - .05, MN + 1.25, .55, .005, .2),                   # last hits = "That was the MENU."
        (2.60 + 8, MN + 1.3, END - 1.3, 2.1, .4, .1),                   # tiptoe under "Press START." and Dad
        (140.84, END - 1.3, END, .5, .005, .2)]                        # last hits = the button
def track():
    r_ = subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-i', 'music/hall_of_the_mountain_king.mp3', '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'], capture_output=True, check=True).stdout
    src = np.frombuffer(r_, np.float32).reshape(-1, 2); y = np.zeros((n + SR, 2))
    for s0, a, b, g, fi, fo in CUTS:
        q = src[int(s0 * SR):int(s0 * SR) + int((b - a) * SR)] * g; u = np.arange(len(q)) / SR; e = np.minimum(1, u / fi) * np.minimum(1, (u[-1] - u) / fo); i = int(a * SR); y[i:i + len(q)] += q * e[:, None]
    k = int(DU * SR); w = np.clip((DU - np.arange(k) / SR) / 2, 0, 1)[:, None]; y[:k] -= .6 * w * flt(y[:k], 130)      # no deep booms in the quiet opening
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
# the hand-over + the headset going on (soft cloth only, nothing clicky in the first 5 s)
steps(V.WK, V.kid_x, 0, V.GIVE + .3, .08, 1.3); K('cloth2', V.HAND, .07, -480); K('cloth3', V.GIVE, .07, -280); K('cloth1', V.ON, .08, -200)
# the duck + the punches: air only
whoosh(V.DUCK - .05, .5, .16, -200, 250, 1200); K('cloth4', V.DUCK, .1, -200)
for d in (0, .55, 1.1): whoosh(V.PUNCH + d - .05, .3, .12, -300, 300, 1400)
whoosh(V.PUNCH + .05, .35, .08, -350, 250, 1000)                          # the kid ducking under
# the charge across the room, the kick, the lamp, the tree
steps(V.WM, V.mom_x, V.RUN, V.KICK, .16, 1.1); steps(V.WK, V.kid_x, V.RUN, V.RUN + 2.3, .08, 1.3)
whoosh(V.KICK - .15, .3, .12, 300, 300, 1200); thump(V.KICK, 180, .3, V.LAMP, .3); creak(V.KICK + .1, .08, V.LAMP, .4)
whoosh(V.TREE0, V.WHUMP - V.TREE0, .14, 800, 300, 1400)
q = tt(1.3); y = noise(1.3, 300, 1400) * np.exp(-q * 3) * np.minimum(1, q / .02); put(y / np.abs(y).max(), V.TREE0 + .2, .09, 800)     # branches swish
thump(V.WHUMP, 85, .45, V.CHAIR - 100, .55); K('cloth4', V.WHUMP, .18, V.CHAIR); squish(V.WHUMP + .03, .12, V.CHAIR)
thump(V.WHUMP + .35, 150, .2, V.LAMP + 500, .3); wood(V.WHUMP + .36, .08, V.LAMP + 500, 'bookPlace2', .8, 2400)                    # the lamp lands
tok(V.WHUMP + .45, .1, V.CHAIR, 700)                                       # the bauble lands on Dad's head
# the bauble rolls back across the floor to Mom's foot (soft, low)
q = tt((V.ROLL1 - V.WHUMP - .35) * F); y = noise(len(q) / SR, 150, 600) * (.6 + .4 * np.sin(q * 11) ** 2) * np.minimum(1, q / .1) * (1 - q / q[-1]) ** .7
put(y / np.abs(y).max(), V.WHUMP + .35, .06, 500); tok(V.ROLL1, .1, V.mom_foot(V.ROLL1), 650)
# the headset changes hands twice, Mom's stomp at the end
K('cloth2', V.UP, .07, 220); K('cloth3', V.TAKE, .07, 120); steps(V.WK, V.kid_x, V.WON, V.TAKE, .07, 1.3); K('cloth1', V.GRAB, .09, 160); K('cloth2', V.ON2, .07, 220)
whoosh(V.STAY + .1, .4, .1, 220, 250, 1100); K('cloth3', V.STAY, .06, V.CHAIR)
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
with wave.open('out/vr_raw.wav', 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype(np.int16).tobytes())
P = np.abs(np.fft.rfft(x[:, 0])) ** 2; fr = np.fft.rfftfreq(n, 1 / SR); sh = lambda a, b: round(100 * P[(fr > a) & (fr < b)].sum() / P.sum(), 2); print('share % <200', sh(0, 200), '200-2k', sh(200, 2000), '2-5k', sh(2000, 5000), '5k+', sh(5000, 24000))
rm = lambda y: [round(20 * math.log10(np.sqrt((y[int(a * SR):int((a + 1.24) * SR)] ** 2).mean()) + 1e-9)) for a in np.arange(0, T * F - 1, 1.24)]; print('mix ', rm(x))
