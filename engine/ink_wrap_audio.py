"""Sound for ink_wrap. Score: sampled orchestra + small band (FluidR3 GM soundfont, MIT licence), a NEW tune: a cosy swing in B-flat
(walking upright bass, nylon-guitar comping on 2 and 4, soft vibraphone tune) for Dad's confident wrapping; a descending harp
gliss chases the roll across the room; a sneaky bassoon for the tape; one rising string whirl for the spin; a muffled tuba
'fwump'; near-silence for the quiet beat; the swing comes back softer for Mom (english horn), button chord on "No receipt."
Foley: Kenney CC0 samples + soft designed sounds (paper, tape, whirl); no noise beds. Lines are "spoken" by instruments
(Dad bassoon, kid flute, Mom english horn)."""
import numpy as np, subprocess, wave, glob, math, random
import mido
from scipy.signal import butter, sosfilt, fftconvolve
import ink_wrap as V
SR = 48000; F = V.SLOWF; T = V.T; n = int(T * F * SR); rng = np.random.default_rng(23); SF = '/usr/share/sounds/sf2/FluidR3_GM.sf2'
flt = lambda x, f, k='low', o=2: sosfilt(butter(o, f, k, fs=SR, output='sos'), x, axis=0)
lerp = V.lerp
INS = {}; PRG = dict(ab=32, gtr=24, vib=11, str=48, trem=44, pizz=45, harp=46, cel=8, bsn=70, fl=73, eh=69, tba=58, timp=47, cl=71, hn=60)
PAN = dict(ab=70, gtr=44, vib=60, str=58, trem=52, pizz=48, harp=38, cel=44, bsn=74, fl=60, eh=56, tba=82, timp=64, cl=54, hn=46)
def N(i, t, m, d=.2, v=80, bend=None): INS.setdefault(i, []).append((max(0, t * F), m, d * F, int(min(118, v * .85)), bend))
def chord(i, t, ms, d=.3, v=80, roll=0): [N(i, t + roll * k, m, d, v) for k, m in enumerate(ms)]
B = .44                                                                         # one beat (~136 bpm story time)
PROG = [(46, (62, 65, 69)), (43, (62, 65, 70)), (51, (63, 67, 70)), (41, (63, 65, 69))]                 # Bb  Gm7  Eb  F7
WALK = [[46, 50, 53, 55], [43, 46, 50, 48], [39, 43, 46, 47], [41, 45, 48, 45]]
TUNE = [(0, 65, .66), (.66, 67, .34), (1, 70, 1), (2, 69, .66), (2.66, 67, .34), (3, 65, 1.5), (4.5, 62, .5), (5, 63, .66), (5.66, 65, .34), (6, 67, 1), (7, 70, .5), (7.5, 69, .5),
        (8, 67, 2), (10, 65, .5), (10.5, 62, .5), (11, 60, 1), (12, 62, .66), (12.66, 63, .34), (13, 65, 2.5)]
def swing(t0, t1, v=66, tune=True, ins='vib', thin=False):
    k = 0
    while t0 + k * B < t1 - .05:
        t = t0 + k * B; bar = (k // 4) % 4; N('ab', t, WALK[bar][k % 4], B * .9, v + 8)
        if k % 2 == 1 and not thin: chord('gtr', t + .02, PROG[bar][1], B * .5, v - 14, .012)
        k += 1
    if tune:
        L = 16 * B; r = 0
        while t0 + r * L < t1 - .2:
            for b, m, d in TUNE:
                t = t0 + r * L + b * B
                if t < t1 - .1: N(ins, t, m, d * B * .9, v - 2)
            r += 1
# ---- confident wrapping (0 - 3.6)
swing(.0, 2.2, 66); N('bsn', 2.3, 58, .2, 60, (0, -1)); N('bsn', 2.55, 53, .5, 58, (0, -2)); N('pizz', 2.6, 46, .2, 60)     # "too short": the wah-wah
swing(2.9, 3.9, 56, False, thin=True); chord('str', 3.65, [58, 62, 65, 70], .45, 66)
# ---- ZZZIP: the roll runs across the room, a falling harp gliss chases it
[N('harp', V.FLICK + .045 * j, 82 - j, .25, 60 - j) for j in range(26)]; [N('pizz', V.FLICK + .2 * j, (58, 55, 53, 50, 46, 43, 41)[j], .1, 60) for j in range(7)]
N('timp', V.ROLLEND, 41, .3, 60); N('pizz', V.ROLLEND + .12, 41, .2, 54)
N('bsn', 5.55, 50, .3, 56); N('fl', 5.9, 70, .3, 50, (0, -1)); N('fl', 6.2, 65, .5, 48, (0, -2))                                    # "too long"
# ---- the tape: sneaky bassoon + pizz, the struggle, MMPH
swing(6.45, 8.0, 52, False, thin=True)
for j in range(6): N('pizz', 6.5 + .3 * j, (46, 49, 53, 49, 46, 45)[j], .12, 56); N('bsn', 6.5 + .3 * j, (58, 61, 65, 61, 58, 57)[j] - 12, .14, 50)
chord('trem', V.TAPEFLY + .1, [58, 61, 64, 67], .7, 62); N('tba', V.TAPEFLY + .18, 34, .25, 70)
for j in range(4): N('bsn', 8.9 + .55 * j, (50, 49, 48, 47)[j], .4, 52, (0, -.5))                                                    # he hums through the tape
chord('str', 9.6, [57, 60, 63], .4, 48)
# ---- OW + the spin (ONE rising string whirl)
chord('str', V.RIP, [58, 62, 65, 70], .2, 86); N('timp', V.RIP, 46, .25, 70); N('hn', 10.6, 58, .3, 58); N('hn', 10.85, 62, .4, 60)
for j in range(12): t = V.SPIN0 + .15 * j; N('trem', t, 58 + j, .2, 52 + 2 * j); N('ab', t, 34 + (j % 4) * 2, .14, 60)
chord('trem', V.SPIN1, [62, 65, 70, 74], .35, 68)
for j in range(3): N('pizz', V.SPIN1 + .05 + .07 * j, 70 - 4 * j, .08, 50)                                                           # the wobble
# ---- FWUMP + the quiet beat
N('tba', V.LIE, 29, .5, 92); N('timp', V.LIE, 34, .6, 90); chord('hn', V.LIE + .02, [34, 41, 46], .5, 60)
N('cel', V.LIE + .7, 74, .3, 40); N('cel', V.LIE + 1.1, 77, .3, 36); N('ab', 13.9, 46, 1.6, 50); N('ab', 15.0, 41, .5, 50)
# ---- the kid: one move
[N('harp', V.TOSS - .05 + .04 * j, 58 + (0, 4, 7, 12, 16, 19)[j % 6] + 12 * (j // 6), .3, 52) for j in range(9)]; N('pizz', V.TOSS + .42, 58, .15, 70); chord('pizz', V.TOSS + .62, [46, 53, 58], .2, 64)
chord('str', 16.2, [58, 62, 65, 70], .9, 54); N('vib', 16.3, 70, .4, 54)
N('bsn', 17.75, 50, .25, 54, (0, 2)); N('bsn', 18.05, 53, .5, 52, (0, 3))                                                            # ...HOW?!
# ---- Mom comes in: the swing again, softer, english horn
swing(17.8, 19.6, 56, False)
chord('harp', V.SEE, [58, 62, 65, 70, 74], .6, 52, .05); N('cel', V.SEE + .3, 77, .4, 44)
swing(20.2, 23.7, 54, True, 'vib')
N('pizz', V.BOWT, 65, .12, 64); N('pizz', V.BOWT + .14, 70, .12, 64); N('cel', V.BOWT + .1, 74, .4, 40)
chord('str', 23.75, [57, 60, 63, 69], .6, 50); N('bsn', 24.4, 46, .2, 56); N('bsn', 24.65, 41, .5, 54); chord('pizz', T - .35, [34, 46, 53], .2, 60)
VO = dict(MOM=('eh', 64), KID=('fl', 72), DAD=('bsn', 50)); r = random.Random(4)
for who, t0, d, o in V.LINES:
    q = t0; i, m = VO[who]; muff = who == 'DAD' and V.TAPED(t0 + .1)
    for j, (a, b) in enumerate(zip(d, o)): last = j == len(d) - 1; N(i, q, m + round(5 * b) + r.choice((-2, 0, 2)) - 5 * muff, a * .92, (40 if muff else 44) + 20 * min(1, b), (-1.2, 1.5 if b > 1 else -2.5 if last else .4)); q += a + .03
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
        mid.save(f'out/wm_{name}.mid'); subprocess.run(['fluidsynth', '-ni', '-q', '-g', '.7', '-r', str(SR), '-R', '0', '-C', '0', '-F', f'out/wm_{name}.wav', SF, f'out/wm_{name}.mid'], check=True, capture_output=True)
        w = wave.open(f'out/wm_{name}.wav'); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32).reshape(-1, 2) / 32768; y = np.zeros((n + SR, 2), np.float32); y[:min(len(x), len(y))] = x[:len(y)]; out[name] = y
    return out
S = render_score()
GAIN = dict(ab=2.2, gtr=1.1, vib=1.0, str=.8, trem=.6, pizz=.9, harp=1.0, cel=1.4, bsn=1.8, fl=.8, eh=1.3, tba=1.1, timp=.9, cl=1.2, hn=.7)
mu = sum(flt(S[k], 4800 if k in ('vib', 'fl', 'cel', 'eh') else 8000) * g for k, g in GAIN.items() if k in S)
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
def rustle(t, d, g, x):
    """paper: soft crinkly band noise in little bursts"""
    q = tt(d); env = np.clip(flt(rng.random(len(q)) ** 6, 30), 0, None); y = noise(d, 500, 2200) * env * np.sin(math.pi * q / d); put(y / (np.abs(y).max() + 1e-9), t, g, x)
def tape_pull(t, d, g, x):
    """tape off the roll: a rising band of fine crackle, kept under 2.5 kHz"""
    q = tt(d); cr = (rng.random(len(q)) < lerp(.002, .02, q / d)).astype(float); cr = flt(cr, (500, 2400), 'band'); y = cr + .3 * noise(d, 300, 1400) * q / d; y *= np.minimum(1, q / .02) * np.minimum(1, (d - q) / .03); put(y / np.abs(y).max(), t, g, x)
def roll_rumble(t0, t1, g):
    """the roll on the wooden floor: one soft low rumble that moves with it"""
    d = t1 - t0; q = tt(d); y = noise(d, 90, 500) * (.5 + .5 * np.sin(2 * math.pi * 5 * q) ** 2) * np.sin(math.pi * np.minimum(1, q / d)) ** .5 * np.exp(-q * .6)
    for j in range(8): seg_ = slice(int(j * len(q) / 8), int((j + 1) * len(q) / 8)); put(y[seg_] / np.abs(y).max(), t0 + j * d / 8, g, V.roll_x(t0 + (j + .5) * d / 8))
# footsteps (kid + Mom on the wooden floor)
for w, xf, who, g, rate, lp in ((V.WK, V.kid_x, 'KID', .22, 1.5, 2800), (V.WM, V.mom_x, 'MOM', .3, 1.05, 3200)):
    ph = w.d / w.cyc; k = np.floor(ph * 2); idx = np.where(np.diff(k) > 0)[0]
    for j, i in enumerate(idx):
        t = i * w.dt - .5
        if 0 < t < T - .05 and w.w[i] > .3: K(f'footstep0{(j * 3) % 10}', t, g * rng.uniform(.8, 1.05) * w.w[i], xf(t), rate * rng.uniform(.94, 1.06), lp)
# the too-short sheet
rustle(.05, 1.2, .3, V.BOX); rustle(1.3, .4, .25, V.BOX); rustle(3.3, .45, .3, 800); K('cardPlace1', 3.75, .25, 640)
# ZZZIP
K('cardSlide3', V.FLICK - .1, .3, V.ROLL0); whoosh(V.FLICK, .5, .3, V.ROLL0, 300, 1500); roll_rumble(V.FLICK + .05, V.ROLLEND, .55); rustle(V.FLICK + .05, 1.2, .2, 300)
thump(V.ROLLEND, 120, .35, V.TUBE, .25); K('dropLeather', V.ROLLEND, .3, V.TUBE, 1.3, 2600)
# tape
K('click2', V.TAPE0 - .05, .25, V.BOX); tape_pull(V.TAPE0 + .2, .7, .45, V.BOX); K('cardShove2', 7.05, .3, V.BOX, 1.2)
for j in range(3): K('cloth' + str(1 + j % 4), 7.25 + .25 * j, .22, V.DX + 60)
whoosh(V.TAPEFLY, .25, .25, V.DX, 400, 1500); K('cardPlace3', V.TAPEFLY + .18, .4, V.DX)
tape_pull(V.RIP - .02, .16, .6, V.DX); K('cardShove4', V.RIP + .55, .2, 1000)
# the spin: ONE smooth whirl + the paper reeling in
q = tt(1.9); y = noise(1.9, 200, 1200) * np.sin(math.pi * q / 1.9) ** 1.5 * (1 + .35 * np.sin(2 * math.pi * np.cumsum(lerp(1.5, 4.0, q / 1.9)) / SR)); put(y / np.abs(y).max(), V.SPIN0, .45, V.DX)
rustle(V.SPIN0, 1.8, .35, V.DX - 120); K('cloth4', V.SPIN1, .3, V.DX)
# FWUMP
thump(V.LIE, 62, .75, 520, .5); K('dropLeather', V.LIE, .55, 520, .75, 2400); K('cloth2', V.LIE + .05, .35, 520)
# the kid: bag, box, tissue
K('cardTakeOutPackage1', 14.5, .3, V.BAG0); rustle(15.3, .3, .25, V.BAG1); K('cardPlace2', 15.38, .3, V.BAG1)
K('cardSlide5', V.TOSS - .2, .25, V.BOX); whoosh(V.TOSS, .4, .2, V.BAG1, 400, 1400); K('cardOpenPackage2', V.TOSS + .4, .45, V.BAG1); rustle(V.TOSS + .45, .4, .3, V.BAG1)
K('cloth1', 16.6, .2, V.KX1); K('cloth3', 16.8, .2, V.KX1)
# Mom + the bow
K('cloth3', 20.9, .25, 300); rustle(V.BOWT - .05, .35, .3, 500); K('cardPlace4', V.BOWT + .05, .35, 500); K('cloth2', 22.0, .2, 440); K('cloth1', 22.0, .2, 1050)
# ============================================================ room + mix
def verb(x, dur, decay, lp, pre):
    q = tt(dur); ir = np.stack([flt(rng.normal(0, 1, len(q)), lp) * np.exp(-q * decay) * np.minimum(1, q / pre) for _ in (0, 1)], 1); r_ = np.random.default_rng(3)
    for c in (0, 1):
        for _ in range(9): ir[int(r_.uniform(.006, .05) * SR), c] += r_.uniform(-1, 1) * 12 * np.abs(ir).mean()
    ir /= np.sqrt((ir ** 2).sum(0)); return np.stack([fftconvolve(x[:, c], ir[:, c])[:len(x)] for c in (0, 1)], 1)
f = fx[:n] + .16 * verb(fx, .5, 10, 3600, .004)[:n]; m = mu[:n] + .28 * verb(mu, 1.4, 3.4, 4200, .012)[:n]; m = flt(m, 45, 'high')
f /= np.percentile(np.abs(f), 99.9); m /= np.percentile(np.abs(m), 99.9); env = flt(np.abs(f).max(1), 9); duck = 1 - .35 * np.clip(env / .22, 0, 1)
x = .5 * f + .42 * m * duck[:, None]; x = flt(x, 7000, 'low', 1); x = x - .55 * flt(x, (2000, 5200), 'band', 1); x = np.tanh(x * 1.1); x /= np.abs(x).max() / .9; k = int(.05 * SR); x[-k:] *= np.linspace(1, 0, k)[:, None]
with wave.open('out/wrap_raw.wav', 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype(np.int16).tobytes())
P = np.abs(np.fft.rfft(x[:, 0])) ** 2; fr = np.fft.rfftfreq(n, 1 / SR); sh = lambda a, b: round(100 * P[(fr > a) & (fr < b)].sum() / P.sum(), 2); print('share % <200', sh(0, 200), '200-2k', sh(200, 2000), '2-5k', sh(2000, 5000), '5k+', sh(5000, 24000))
rm = lambda y: [round(20 * math.log10(np.sqrt((y[int(a * SR):int((a + 1.24) * SR)] ** 2).mean()) + 1e-9)) for a in np.arange(0, T * F - 1, 1.24)]; print('mix ', rm(x))
