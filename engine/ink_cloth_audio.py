"""Sound for ink_cloth (tablecloth). Score: sampled orchestra (FluidR3 GM soundfont, MIT licence). A NEW original tune runs under
everything: a sly little 'magic show' polka in F (2/4, soft vibraphone + oboe lead, tuba oom on the beat, pizzicato pah off the beat,
string pads). It tumbles down with the dropped coin, struts for Dad's "Amateur.", stops on a held chord for Mom's "DON'T. YOU. DARE.",
turns into a tremolo-string drumroll for the big pull, holds its breath after FWOOSH, blares a horn TA-DA, slides down a harp with the
turkey, floats up with the pie and lands in a low SPLAT chord; a thin pad through the deadpan, then the polka comes back softly.
Lines are 'spoken' by instruments (Mom english horn, kid clarinet, Dad bassoon). Foley: Kenney CC0 + soft designed sounds; no beds."""
import numpy as np, subprocess, wave, glob, math, random
import mido
from scipy.signal import butter, sosfilt, fftconvolve
import ink_cloth as V
SR = 48000; F = V.SLOWF; T = V.T; n = int(T * F * SR); rng = np.random.default_rng(43); SF = '/usr/share/sounds/sf2/FluidR3_GM.sf2'
flt = lambda x, f, k='low', o=2: sosfilt(butter(o, f, k, fs=SR, output='sos'), x, axis=0)
lerp = V.lerp
INS = {}; PRG = dict(vib=11, ob=68, tba=58, pizz=45, str=48, trem=44, harp=46, timp=47, hn=60, bsn=70, cl=71, eh=69, mrm=12)
PAN = dict(vib=54, ob=60, tba=70, pizz=46, str=62, trem=58, harp=40, timp=64, hn=52, bsn=74, cl=56, eh=48, mrm=70)
def N(i, t, m, d=.2, v=80, bend=None): INS.setdefault(i, []).append((max(0, t * F), m, d * F, int(min(118, v * .85)), bend))
def chord(i, t, ms, d=.3, v=80, roll=0): [N(i, t + roll * k, m, d, v) for k, m in enumerate(ms)]
# ---- the original tune: a magic-show polka in F (2/4). positions in eighths, 8 bars
MEL = [(0, 72, 1), (1, 69, 1), (2, 65, 1), (3, 69, 1), (4, 70, 1), (5, 72, 1), (6, 74, 2), (8, 72, 1), (9, 70, 1), (10, 69, 1), (11, 67, 1), (12, 65, 2), (14, 60, 1), (15, 64, 1),
       (16, 72, 1), (17, 69, 1), (18, 65, 1), (19, 69, 1), (20, 74, 1), (21, 72, 1), (22, 70, 1), (23, 69, 1), (24, 67, 1), (25, 69, 1), (26, 70, 1), (27, 64, 1), (28, 65, 3), (31, 60, 1)]
BARS = [(41, [57, 60]), (46, [58, 62]), (48, [58, 64]), (41, [57, 60]), (41, [57, 60]), (46, [58, 62]), (48, [58, 64]), (41, [57, 60])]
def polka(t0, t1, v=56, B=.17, tune=True, pad=True, lead='vib', dbl=True):
    k = 0
    while t0 + k * B < t1 - .05:
        t = t0 + k * B; r, up = BARS[(k // 4) % 8]
        if k % 2 == 0: N('tba', t, r + (7 if k % 4 == 2 else 0), B * 1.5, v + 2)
        else: chord('pizz', t, up, B * .8, v - 14)
        if pad and k % 8 == 0: chord('str', t, [r + 12, up[0], up[1]], 8 * B * .95, v - 30)
        k += 1
    if tune:
        L = 32 * B; q = 0
        while t0 + q * L < t1 - .2:
            for b, m, d in MEL:
                t = t0 + q * L + b * B
                if t < t1 - .1: N(lead, t, m, min(d * B, t1 - t) * .95, v); dbl and N('ob', t, m - 12, min(d * B, t1 - t) * .9, v - 20)
            q += 1
def freeze(t, ms=(53, 60, 65), d=1.4, v=40): chord('str', t, list(ms), d, v); N('pizz', t, 41, .15, 50)
# the coin trick: TA-DA (harp up) then the coin falls (vib tumbling down), the polka is already running
for j, m in enumerate((65, 69, 72)): N('harp', .05 + .06 * j, m, .14, 46)
for j, m in enumerate((72, 69, 65, 62, 60)): N('vib', V.COIN0 + .08 * j, m, .12, 44)
polka(V.COINR, V.GRIP + .9, 52, .17, True, True)
N('harp', V.WHIP + .02, 77 - 12, .2, 46); N('harp', V.WHIP + .1, 72, .2, 46)
# DON'T. YOU. DARE.: dead stop, low held chord
freeze(V.DARE - .05, (41, 48, 53), 1.6, 42)
polka(V.DARE + 1.6, V.ROLL, 40, .2, True, False, 'vib', False)
# the drumroll: tremolo strings + a soft timp swell
for k, m in enumerate((53, 57, 60)): N('trem', V.ROLL, m, V.YANK - V.ROLL - .05, 34 + 6 * k)
N('timp', V.ROLL + .1, 41, V.YANK - V.ROLL - .2, 40)
# FWOOSH: one bright chord, then held breath
chord('hn', V.YANK + .02, [53, 57, 60], .5, 50); chord('str', V.YANK + .3, [65, 69, 72], 1.2, 26)
# TA-DAAA!: horn fanfare
for j, (m, d) in enumerate(((60, .14), (65, .14), (69, .5))): N('hn', V.TADA + .05 + .15 * j, m, d, 56)
chord('str', V.TADA + .35, [53, 60, 65, 69], .8, 40); N('tba', V.TADA + .35, 41, .5, 58)
# BONK: timp; the turkey slides: harp glissando down the table; the pie floats up: vib rising; SPLAT: low thud chord
N('timp', V.BONK, 43, .3, 60)
for j in range(10): N('harp', V.SLIDE + .02 + j * .085, 77 - j * 2 - (j % 2), .2, 42)
for j, m in enumerate((60, 64, 67, 72, 74, 72, 69, 65)): N('vib', V.HIT + .1 + j * .17, m, .2, 42)
N('timp', V.SPLAT, 38, .6, 66); chord('pizz', V.SPLAT, [29, 36, 41], .3, 60)
# the deadpan: thin pad, a 3-note sad oboe for "...ta-da."
chord('str', V.SPLAT + .9, [41, 48, 53, 57], 3.0, 26)
for j, m in enumerate((65, 64, 60)): N('ob', V.KTADA + .1 + .3 * j, m, .28, 40)
polka(V.MOMD - .4, T + .1, 46, .19, True, True, 'vib', False); chord('pizz', T - .25, [41, 53, 57, 60], .3, 52)
VO = dict(MOM=('eh', 64), KID=('cl', 70), DAD=('bsn', 50)); r = random.Random(5)
for who, t0, d, o in V.LINES:
    q = t0; i, m = VO[who]; dead = (who == 'MOM' and abs(t0 - V.DARE) < .3) or (who == 'KID' and abs(t0 - V.KTADA) < .3)
    for j, (a, b) in enumerate(zip(d, o)): last = j == len(d) - 1; N(i, q, m + round(5 * b) + r.choice((-2, 0, 2)) - 4 * dead, a * .92, (40 if dead else 48) + 18 * min(1, b), (-1.2, 1.5 if b > 1 else -2.5 if last else .4)); q += a
def render_score():
    out = {}
    for name, ns in INS.items():
        mid = mido.MidiFile(ticks_per_beat=960); tr = mido.MidiTrack(); mid.tracks.append(tr); tr.append(mido.MetaMessage('set_tempo', tempo=500000)); ev = [(0, mido.Message('control_change', channel=0, control=c, value=v)) for c, v in ((101, 0), (100, 0), (6, 12), (7, 110), (10, PAN[name]), (91, 0), (93, 0))]
        ev.append((0, mido.Message('program_change', channel=0, program=PRG[name])))
        for t, m, d, v, b in ns:
            t += r.uniform(0, .006); ev += [(t, mido.Message('note_on', channel=0, note=int(m), velocity=max(1, int(v + r.uniform(-4, 4))))), (t + d, mido.Message('note_off', channel=0, note=int(m)))]
            if b: ev += [(t + d * k / 10, mido.Message('pitchwheel', channel=0, pitch=int(max(-8192, min(8191, lerp(b[0], b[1], (k / 10) ** 1.3) / 12 * 8191))))) for k in range(11)] + [(t + d + .06, mido.Message('pitchwheel', channel=0, pitch=0))]
        last = 0
        for t, m in sorted(ev, key=lambda e: e[0]): k = int(t * 1920); tr.append(m.copy(time=k - last)); last = k
        mid.save(f'out/cc_{name}.mid'); subprocess.run(['fluidsynth', '-ni', '-q', '-g', '.7', '-r', str(SR), '-R', '0', '-C', '0', '-F', f'out/cc_{name}.wav', SF, f'out/cc_{name}.mid'], check=True, capture_output=True)
        w = wave.open(f'out/cc_{name}.wav'); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32).reshape(-1, 2) / 32768; y = np.zeros((n + SR, 2), np.float32); y[:min(len(x), len(y))] = x[:len(y)]; out[name] = y
    return out
S = render_score()
GAIN = dict(vib=1.0, ob=.8, tba=1.4, pizz=1.2, str=.8, trem=.8, harp=1.0, timp=.9, hn=.6, bsn=1.8, cl=.9, eh=1.3, mrm=1.0)
mu = sum(flt(S[k], 4200 if k in ('vib', 'ob', 'cl', 'eh', 'harp', 'pizz') else 7000) * g for k, g in GAIN.items() if k in S)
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
# the coin: drops, bounces, one soft rolling purr, stops at Dad's shoe and tips over
c0 = V.coin_state(V.COINR)[0]
K('chipLay1', V.COINR - .1, .22, c0, 1.2, 3000); K('chipLay2', V.COINR + .02, .12, c0, 1.3, 3000)
q = tt((V.COINS - V.COINR) * F); y = noise((V.COINS - V.COINR) * F, 300, 1200) * (.5 + .5 * np.sin(2 * math.pi * 1.8 * q)) * np.exp(-q * .6); put(y / np.abs(y).max(), V.COINR, .05, (c0 + V.DADX) / 2)
K('chipsCollide1', V.COINS, .18, V.DADX - 50, 1.1, 3000); K('chipLay3', V.COINS + .3, .14, V.DADX - 50, 1.2, 3000)
steps(V.WK, V.kid_x, V.KW0, 5.5, .14, 1.2)
# the napkin whip + the glass wobbling
whoosh(V.WHIP, .25, .2, V.GLASS, 400, 1600); K('cloth1', V.WHIP, .2, V.GLASS); K('metalClick', V.WHIP + .05, .1, V.GLASS, 1.3, 3000); K('cloth2', V.WHIP + .9, .12, 110)
# grip the cloth
K('cloth4', V.GRIP, .2, V.TABLE[0]); K('clothBelt', V.GRIP + .2, .15, V.TABLE[0])
# FWOOSH: a big soft whoosh + cloth, the plates and glasses chatter once
whoosh(V.YANK - .03, .45, .45, V.TABLE[0], 200, 1400); K('cloth3', V.YANK, .35, V.TABLE[0]); K('clothBelt2', V.YANK + .08, .25, V.TABLE[0] - 100)
for j, x in enumerate((1400, 1110, 860, 640, 365)): K(('chipsCollide2', 'chipsCollide3', 'chipsCollide4', 'chipsCollide1', 'chipsCollide2')[j], V.YANK + .26 * ((V.TABLE[1] - x) / 1200) ** .8 + .02, .09, x, 1.0, 3000)
K('cloth2', V.LETGO + .55, .2, -120); K('cloth4', V.LETGO + .6, .14, -120)
# the bow: BONK
thump(V.BONK, 150, .45, 420, .3); K('bookPlace1', V.BONK, .3, 420, .85, 3000)
# the turkey slides down the bare table: one smooth friction swish, clinks into the pie, into Mom's hands
q = tt((V.HIT - V.SLIDE) * F); y = noise((V.HIT - V.SLIDE) * F, 250, 1000) * np.minimum(1, q / .05) * np.minimum(1, (q[-1] - q) / .05 + .2); put(y / np.abs(y).max(), V.SLIDE, .2, 1000)
K('metalPot1', V.HIT, .3, V.PIEX, 1.1, 3500); whoosh(V.HIT + .02, .5, .14, V.PIEX + 100); K('handleSmallLeather', V.CATCH, .3, V.MOMX, 1.0, 3500); K('cloth1', V.CATCH + .05, .2, V.MOMX)
whoosh(V.HIT + .4, 1.0, .12, 800, 300, 1200)
# SPLAT: wet low splat + thump; the tin slides off and clangs on the floor
q = tt(.5); y = noise(.5, 90, 900) * np.exp(-q * 9) * np.minimum(1, q / .004); put(y / np.abs(y).max(), V.SPLAT, .5, V.DADX); thump(V.SPLAT, 110, .3, V.DADX, .3)
K('metalPot2', V.TINF + .5, .28, 300, 1.05, 3500); K('metalLatch', V.TINF + .55, .1, 300, 1.2, 3000)
steps(V.WM, V.mom_x, V.MW0, 22.1, .18)
# Dad licks his finger
K('cloth1', V.WORK - .2, .12, V.DADX)
# ============================================================ room + mix
def verb(x, dur, decay, lp, pre):
    q = tt(dur); ir = np.stack([flt(rng.normal(0, 1, len(q)), lp) * np.exp(-q * decay) * np.minimum(1, q / pre) for _ in (0, 1)], 1); r_ = np.random.default_rng(3)
    for c in (0, 1):
        for _ in range(9): ir[int(r_.uniform(.006, .05) * SR), c] += r_.uniform(-1, 1) * 12 * np.abs(ir).mean()
    ir /= np.sqrt((ir ** 2).sum(0)); return np.stack([fftconvolve(x[:, c], ir[:, c])[:len(x)] for c in (0, 1)], 1)
f = fx[:n] + .16 * verb(fx, .5, 10, 3600, .004)[:n]; m = mu[:n] + .3 * verb(mu, 1.5, 3.2, 4200, .012)[:n]; m = flt(m, 45, 'high')
f /= np.percentile(np.abs(f), 99.9); m /= np.percentile(np.abs(m), 99.9); env = flt(np.abs(f).max(1), 9); duck = 1 - .35 * np.clip(env / .22, 0, 1)
x = .5 * f + .42 * m * duck[:, None]; x = flt(x, 7000, 'low', 1); x = x - .55 * flt(x, (2000, 5200), 'band', 1); x = np.tanh(x * 1.1); x /= np.abs(x).max() / .9; k = int(.05 * SR); x[-k:] *= np.linspace(1, 0, k)[:, None]
with wave.open('out/cloth_raw.wav', 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype(np.int16).tobytes())
P = np.abs(np.fft.rfft(x[:, 0])) ** 2; fr = np.fft.rfftfreq(n, 1 / SR); sh = lambda a, b: round(100 * P[(fr > a) & (fr < b)].sum() / P.sum(), 2); print('share % <200', sh(0, 200), '200-2k', sh(200, 2000), '2-5k', sh(2000, 5000), '5k+', sh(5000, 24000))
rm = lambda y: [round(20 * math.log10(np.sqrt((y[int(a * SR):int((a + 1.24) * SR)] ** 2).mean()) + 1e-9)) for a in np.arange(0, T * F - 1, 1.24)]; print('mix ', rm(x))
