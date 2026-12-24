"""Sound for ink_momcar (mom_car). Score: sampled orchestra (FluidR3 GM soundfont, MIT licence). A NEW original tune runs under
everything: a bouncy kitchen JIG in G (6/8, soft flute lead, acoustic-bass on 1 and 4, nylon-guitar off-beats, string pads) that
zooms with the car, stops dead for Mom's "NOT in my kitchen!!", tiptoes on pizzicato while the car sneaks back, thins to a pad for
the quiet button press, then runs at double speed with horns while Mom drives round the house, glides up a harp for the jump and
tumbles down a marimba into the CRUNCH; a held pad through the silence, then the jig comes back gently for the ride out.
Lines are 'spoken' by instruments (Mom english horn, kid clarinet, Dad bassoon). Foley: Kenney CC0 + soft designed sounds; no beds."""
import numpy as np, subprocess, wave, glob, math, random
import mido
from scipy.signal import butter, sosfilt, fftconvolve
import ink_momcar as V
SR = 48000; F = V.SLOWF; T = V.T; n = int(T * F * SR); rng = np.random.default_rng(41); SF = '/usr/share/sounds/sf2/FluidR3_GM.sf2'
flt = lambda x, f, k='low', o=2: sosfilt(butter(o, f, k, fs=SR, output='sos'), x, axis=0)
lerp = V.lerp
INS = {}; PRG = dict(fl=73, ab=32, gtr=24, str=48, pizz=45, harp=46, mrm=12, timp=47, hn=60, bsn=70, cl=71, eh=69, tba=58)
PAN = dict(fl=56, ab=66, gtr=44, str=60, pizz=50, harp=40, mrm=70, timp=64, hn=52, bsn=74, cl=56, eh=48, tba=80)
def N(i, t, m, d=.2, v=80, bend=None): INS.setdefault(i, []).append((max(0, t * F), m, d * F, int(min(118, v * .85)), bend))
def chord(i, t, ms, d=.3, v=80, roll=0): [N(i, t + roll * k, m, d, v) for k, m in enumerate(ms)]
# ---- the original tune: a kitchen jig in G (6/8). positions in eighths, 4 bars
MEL = [(0, 67, 2), (2, 71, 1), (3, 74, 2), (5, 71, 1), (6, 72, 2), (8, 76, 1), (9, 74, 2), (11, 71, 1),
       (12, 69, 2), (14, 72, 1), (15, 71, 2), (17, 69, 1), (18, 67, 3), (21, 62, 1), (22, 66, 1), (23, 69, 1)]
BARS = [(43, [59, 62]), (48, [60, 64]), (50, [62, 66]), (43, [59, 62])]
def jig(t0, t1, v=56, B=.22, tune=True, pad=True, lead='fl', gtr=True):
    k = 0
    while t0 + k * B < t1 - .05:
        t = t0 + k * B; r, up = BARS[(k // 6) % 4]
        if k % 3 == 0: N('ab', t, r - 12 * (r > 45) + 12 * (k % 6 == 3) * 0 + (7 if k % 6 == 3 else 0), B * 1.8, v + 4)
        elif gtr: chord('gtr', t, up, B * .9, v - 16)
        if pad and k % 12 == 0: chord('str', t, [r + 12, up[0], up[1]], 12 * B * .95, v - 28)
        k += 1
    if tune:
        L = 24 * B; q = 0
        while t0 + q * L < t1 - .2:
            for b, m, d in MEL:
                t = t0 + q * L + b * B
                if t < t1 - .1: N(lead, t, m, min(d * B, t1 - t) * .9, v - 2)
            q += 1
def freeze(t, m=62, d=1.0): N('str', t, m, d, 40); N('str', t, m + 5, d, 32); N('pizz', t, 43, .15, 50)
# 0: the car zooms out - the jig is already running
jig(0, V.NOT - .05, 58)
for j, m in enumerate((67, 71, 74)): N('harp', V.ZIG1 + .05 + .06 * j, m, .12, 44)
# NOT in my kitchen!! -> dead stop on a held chord, then a sheepish little guitar while the car backs off
freeze(V.NOT, 62, 1.4); jig(V.NOT + 1.5, V.CREEP, 44, .22, False, False)
# the creep: tiptoe pizzicato
for k in range(8): N('pizz', V.CREEP + .125 * k, (55, 59, 62, 59, 57, 60, 64, 60)[k], .08, 46)
jig(V.ZIG2, V.POOF - .05, 54, .2)
# POOF: timp + the harp falls; THAT'S IT: low ominous strings; Mom's march: tuba steps going down
N('timp', V.POOF, 43, .4, 62); [N('harp', V.POOF + .05 + .05 * j, m, .14, 46) for j, m in enumerate((79 - 5, 71, 67, 62, 59, 55))]
chord('str', V.THAT - .05, [43, 50, 55], 1.4, 42)
for k in range(6): N('tba', V.MW0 + .23 * k, (43, 42, 41, 40, 39, 38)[k], .18, 56)
# MINE: a pizz plink + a minor pad; the walk back: thin guitar only
N('pizz', V.GRAB + .02, 74 - 12, .12, 54); chord('str', V.MINE, [43, 50, 58], 1.3, 34)
jig(V.MW1 + .2, V.PRESS, 40, .26, False, True)
# the ONE press: harp blip; the tiny smile: soft flute curl; 'Just... parking it.' over a quiet jig
N('harp', V.PRESS, 74, .15, 46); N('harp', V.PRESS + .1, 79 - 12, .15, 40)
for j, m in enumerate((71, 72, 74, 76)): N('fl', 12.95 + .1 * j, m, .12, 40)
jig(V.PARK, V.LOOP0 - .05, 46, .24, True, False)
# the joyride: double-time jig with horns doubling the tune
jig(V.LOOP0, V.JUMP, 58, .15, True, True); jig(V.LOOP0, V.JUMP, 44, .15, True, False, 'hn', False)
# the jump: harp gliss up; CRUNCH: timp + low pizz cluster + marimba tumbling down
for j in range(8): N('harp', V.JUMP - .05 + j * .03, 55 + [0, 4, 7, 12, 16, 19, 24, 21][j], .2, 44)
N('timp', V.CRUNCH, 38, .6, 70); chord('pizz', V.CRUNCH, [31, 38, 43], .3, 64)
for k, m in enumerate((79 - 5, 71, 69, 67, 64, 62, 59, 55)): N('mrm', V.CRUNCH + .1 + .08 * k, m, .12, 54 - 2 * k)
# the silence: one long soft pad (the tune never stops, it only thins)
chord('str', V.CRUNCH + .9, [43, 50, 55, 59], 3.0, 28); chord('str', V.YOUR - .1, [48, 55, 59], 1.6, 26)
N('harp', V.GIVE + .1, 67, .3, 40); N('harp', V.GIVE + .25, 71, .3, 40)
jig(V.DRIVE2, T + .1, 50, .22, True, True); chord('gtr', T - .25, [43, 55, 59, 62], .3, 54)
VO = dict(MOM=('eh', 64), KID=('cl', 70), DAD=('bsn', 50)); r = random.Random(4)
for who, t0, d, o in V.LINES:
    q = t0; i, m = VO[who]; dead = (who == 'MOM' and V.THAT - .1 < t0 < V.MINE + .5) or (who == 'KID' and t0 > V.YOUR - .1 and t0 < V.YOUR + .5)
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
        mid.save(f'out/cm_{name}.mid'); subprocess.run(['fluidsynth', '-ni', '-q', '-g', '.7', '-r', str(SR), '-R', '0', '-C', '0', '-F', f'out/cm_{name}.wav', SF, f'out/cm_{name}.mid'], check=True, capture_output=True)
        w = wave.open(f'out/cm_{name}.wav'); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32).reshape(-1, 2) / 32768; y = np.zeros((n + SR, 2), np.float32); y[:min(len(x), len(y))] = x[:len(y)]; out[name] = y
    return out
S = render_score()
GAIN = dict(fl=1.0, ab=1.6, gtr=1.0, str=.8, pizz=1.3, harp=1.0, mrm=1.0, timp=.9, hn=.6, bsn=1.8, cl=.9, eh=1.3, tba=1.0)
mu = sum(flt(S[k], 4200 if k in ('fl', 'cl', 'eh', 'mrm', 'harp', 'gtr') else 7000) * g for k, g in GAIN.items() if k in S)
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
# ---- the car's little electric motor: ONE smooth soft hum whose pitch + level follow the car's speed (sine + 2 soft partials, < 1 kHz)
ts = np.arange(0, T * F, 1 / 200); sp = np.array([V.car_speed(min(T, q / F)) if not (V.CRUNCH < q / F < V.DRIVE2) else 0 for q in ts]); air = np.array([V.JUMP < q / F < V.CRUNCH for q in ts])
sp = np.convolve(sp, np.hanning(15) / np.hanning(15).sum(), 'same'); cx = np.array([V.car_x(min(T, q / F)) for q in ts])
q = np.arange(n) / SR; s_ = np.interp(q, ts, sp); fr = 170 + .16 * s_; ph = 2 * math.pi * np.cumsum(fr) / SR; amp = np.clip(s_ / 1000, 0, 1) ** .8 * (1 - .5 * np.interp(q, ts, air.astype(float)))
mot = (np.sin(ph) + .3 * np.sin(2 * ph) + .08 * np.sin(3 * ph)) * amp * np.minimum(1, q / .02); mot = flt(mot, 1000)
pan = np.clip(np.array([(np.interp(t_, ts, cx) - V.camera(min(T, t_ / F)).cx) * V.camera(min(T, t_ / F)).z / 640 for t_ in np.arange(0, T * F, .05)]), -.8, .8); pan = np.interp(q, np.arange(0, T * F, .05), pan)
a = (pan * .85 + 1) * math.pi / 4; fx[:n, 0] += mot * .2 * np.cos(a); fx[:n, 1] += mot * .2 * np.sin(a)
# remote clicks
for t_ in (.05, .3, V.CREEP + .05, V.ZIG2, V.PRESS, V.PRESS + .25, V.LOOP0 - .1, V.DRIVE2 - .05): K('click1', t_, .22, V.kid_x(t_) if (t_ < V.GRAB or t_ > V.GIVE) else V.mom_x(t_), 1.1, 3000)
# Mom's hops at the zig-zags
for t_ in (1.45, 5.35, 5.7): K('cloth2', t_, .25, V.mom_x(t_)); K(f'footstep0{int(t_ * 10) % 10}', t_ + .3, .2, V.mom_x(t_), 1.1, 2400)
# POOF: a soft low whump of flour + cloth, the bowl lands upside down with a clang
q2 = tt(.8); y = noise(.8, 80, 900) * np.exp(-q2 * 5) * np.minimum(1, q2 / .01); put(y / np.abs(y).max(), V.POOF, .35, 1360); K('cloth3', V.POOF + .05, .25, 1360)
K('metalPot1', V.POOF + .5, .35, V.BOWLX, 1.0, 3500); thump(V.POOF + .5, 180, .15, V.BOWLX, .2)
steps(V.WM, V.mom_x, V.MW0, 9.6, .2); steps(V.WM, V.mom_x, V.MW1, 12.2, .18)
K('handleSmallLeather', V.GRAB, .3, 560, 1.0, 3500); K('cloth1', V.GRAB + .1, .2, 560)
# Dad's feet up, the kid's hop
K('cloth4', V.FEET - .55, .25, V.CHAIR); K('creak1', V.FEET - .5, .15, V.CHAIR, 1.2, 2500); K('cloth2', V.FEET + .5, .2, V.CHAIR); K('footstep05', V.KJUMP + .3, .2, 470, 1.2, 2400)
# the ramp + the jump + CRUNCH (the gingerbread house) + the pieces landing
K('metalPot2', V.JUMP - .03, .25, V.BOWLX, 1.1, 3500); whoosh(V.JUMP, .3, .12, 1600)
thump(V.CRUNCH, 120, .4, 1800, .3); K('chop', V.CRUNCH, .35, 1800, .9, 3000); K('cardSlide2', V.CRUNCH + .02, .3, 1820, .85, 2600); K('chipsCollide2', V.CRUNCH + .05, .25, 1840, .9, 3000)
for kind, P, s0, a0, (ex, ey), a1, qq, dt, d, hgt in V.HOUSE[1:]: K('cardPlace2', V.CRUNCH + dt + d, .22, ex, .9, 2800)
for k, (dx, dy, cl, ex, ey) in enumerate(V.DROPS): K(('chipLay1', 'chipLay2', 'chipLay3')[k % 3], V.CRUNCH + .03 * k + .55 + .06 * k, .16, ex, 1.0, 3000)
K('click4', V.CRUNCH + .8, .2, 1735, 1.0, 3000)
steps(V.WK, V.kid_x, V.KW0, 20.3, .14, 1.2)
K('handleSmallLeather', V.GIVE + .2, .22, 900, 1.1, 3500)
# the car backs off the table edge and drops to the floor
thump(23.25, 150, .25, 1590, .25); K('chipLay2', 23.27, .2, 1590, .9, 3000)
# ============================================================ room + mix
def verb(x, dur, decay, lp, pre):
    q = tt(dur); ir = np.stack([flt(rng.normal(0, 1, len(q)), lp) * np.exp(-q * decay) * np.minimum(1, q / pre) for _ in (0, 1)], 1); r_ = np.random.default_rng(3)
    for c in (0, 1):
        for _ in range(9): ir[int(r_.uniform(.006, .05) * SR), c] += r_.uniform(-1, 1) * 12 * np.abs(ir).mean()
    ir /= np.sqrt((ir ** 2).sum(0)); return np.stack([fftconvolve(x[:, c], ir[:, c])[:len(x)] for c in (0, 1)], 1)
f = fx[:n] + .16 * verb(fx, .5, 10, 3600, .004)[:n]; m = mu[:n] + .3 * verb(mu, 1.5, 3.2, 4200, .012)[:n]; m = flt(m, 45, 'high')
f /= np.percentile(np.abs(f), 99.9); m /= np.percentile(np.abs(m), 99.9); env = flt(np.abs(f).max(1), 9); duck = 1 - .35 * np.clip(env / .22, 0, 1)
x = .5 * f + .42 * m * duck[:, None]; x = flt(x, 7000, 'low', 1); x = x - .55 * flt(x, (2000, 5200), 'band', 1); x = np.tanh(x * 1.1); x /= np.abs(x).max() / .9; k = int(.05 * SR); x[-k:] *= np.linspace(1, 0, k)[:, None]
with wave.open('out/momcar_raw.wav', 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype(np.int16).tobytes())
P = np.abs(np.fft.rfft(x[:, 0])) ** 2; fr = np.fft.rfftfreq(n, 1 / SR); sh = lambda a, b: round(100 * P[(fr > a) & (fr < b)].sum() / P.sum(), 2); print('share % <200', sh(0, 200), '200-2k', sh(200, 2000), '2-5k', sh(2000, 5000), '5k+', sh(5000, 24000))
rm = lambda y: [round(20 * math.log10(np.sqrt((y[int(a * SR):int((a + 1.24) * SR)] ** 2).mean()) + 1e-9)) for a in np.arange(0, T * F - 1, 1.24)]; print('mix ', rm(x))
