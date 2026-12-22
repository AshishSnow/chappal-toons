"""Sound for ink_stayup. Score: sampled orchestra (FluidR3 GM soundfont, MIT licence), a NEW tune: a slow 3/4 lullaby in F
(celesta + harp + muted pizz bass) that keeps being interrupted by a wide-awake kid; time-lapse harp runs, a zombie march for the
parents, the lullaby again for the sleepers, a sunrise swell. Foley: Kenney CC0 samples + soft designed snores/whooshes.
No synth voices: lines are "spoken" by instruments (Mom clarinet, kid ocarina, Dad bassoon)."""
import numpy as np, subprocess, wave, glob, math, random
import mido
from scipy.signal import butter, sosfilt, fftconvolve
import ink_stayup as V
SR = 48000; T = V.T; n = int(T * SR); rng = np.random.default_rng(7); SF = '/usr/share/sounds/sf2/FluidR3_GM.sf2'
flt = lambda x, f, k='low', o=2: sosfilt(butter(o, f, k, fs=SR, output='sos'), x, axis=0)
lerp = V.lerp
INS = {}; PRG = dict(pizz=45, cb=43, cel=8, harp=46, str=48, trem=44, vc=42, cl=71, bsn=70, fl=73, oc=79, hn=60, tba=58, timp=47, xyl=13, mar=12, mbox=10, ob=68, drum=-1)
PAN = dict(pizz=50, cb=74, cel=44, harp=38, str=58, trem=52, vc=80, cl=58, bsn=74, fl=54, oc=64, hn=46, tba=82, timp=64, xyl=86, mar=80, mbox=40, ob=60, drum=64)
def N(i, t, m, d=.2, v=80, bend=None): INS.setdefault(i, []).append((max(0, t), m, d, int(min(118, v)), bend))
def chord(i, t, ms, d=.3, v=80, roll=0): [N(i, t + roll * k, m, d, v) for k, m in enumerate(ms)]
BT = .52                                                                       # one beat of the lullaby (3/4, ~115 bpm)
def lullaby(t0, t1, v=64, key=0, mel=True):
    """F major waltz: bass on 1, harp on 2+3, celesta tune"""
    prog = [(41, (60, 65, 69)), (46, (62, 65, 70)), (48, (60, 64, 70)), (41, (60, 65, 69)), (38, (62, 65, 69)), (46, (62, 65, 70)), (48, (60, 64, 67)), (41, (60, 65, 69))]
    tune = [(0, 72, 1), (1, 74, 1), (2, 72, 1), (3, 70, 2), (5, 69, 1), (6, 67, 1), (7, 69, 1), (8, 70, 1), (9, 72, 3), (12, 69, 1), (13, 70, 1), (14, 69, 1), (15, 67, 2), (17, 65, 1), (18, 64, 1), (19, 65, 1), (20, 67, 1), (21, 65, 3)]
    k = 0
    while t0 + k * BT < t1 - .05:
        t = t0 + k * BT; bar = (k // 3) % 8; b, ch = prog[bar]
        if k % 3 == 0: N('cb', t, b + key, BT * 2.6, v + 10); N('pizz', t, b + 12 + key, .3, v - 8)
        else: [N('harp', t + .02 * j, m + key, BT * 1.2, v - 18) for j, m in enumerate(ch)]
        k += 1
    if mel:
        for b, m, d in tune:
            t = t0 + b * BT
            if t < t1 - .1: N('cel', t, m + key, d * BT * .9, v - 4); N('fl', t, m + key, d * BT * .9, v - 30)
def tick(t0, t1, i='mar', m=84, step=.5, v=38):
    k = 0
    while t0 + k * step < t1: N(i, t0 + k * step, m - 5 * (k % 2), .06, v); k += 1
def timelapse(t0, t1, v=70):
    d = t1 - t0
    for j in range(14): N('harp', t0 + d * j / 14, 53 + (0, 4, 7, 9, 12, 16, 19, 21, 24, 28, 31, 33, 36, 40)[j], .4, v - 10)
    for j in range(10): N('mar', t0 + d * j / 10, 84 - (j % 2) * 5, .05, 50)
    chord('str', t0, [53, 60, 65], d, v - 20); N('cel', t1, 77, .5, 56)
def tada(t, r=65, v=92): chord('hn', t, [r - 12, r - 5, r], .12, v - 16); chord('str', t, [r, r + 4, r + 7], .12, v - 16); chord('hn', t + .17, [r - 12, r - 5, r, r + 4], .7, v - 6); chord('str', t + .17, [r, r + 4, r + 7, r + 12], .7, v - 8); [N('harp', t + .02 + .028 * j, r - 12 + (0, 4, 7, 12, 16, 19, 24)[j], .7, v - 24) for j in range(7)]; N('timp', t + .17, r - 24, .5, v - 22)
def shock(t, v=100, r=50): chord('hn', t, [r, r + 6, r + 9], .34, v - 14); chord('trem', t, [r + 12, r + 15, r + 18, r + 21], .62, v - 18); N('timp', t, 38, .6, v - 6); N('tba', t, 38, .28, v - 12)
# ---- bedroom: lullaby keeps trying, the kid keeps NOT sleeping
chord('trem', .02, [60, 65, 69], .5, 60); N('oc', .05, 81, .25, 60); lullaby(.3, 2.6, 60); tick(.3, 2.6)
timelapse(2.6, 3.4); N('xyl', 3.1, 77, .1, 70); N('xyl', 3.2, 81, .1, 74); chord('pizz', 3.22, [53, 60, 65], .12, 84); N('bsn', 3.5, 41, .5, 70)
lullaby(3.95, 5.6, 58, 0, True); [N('bsn', 4.25 + .2 * j, 53 - 2 * j, .3, 70, (0, -1)) for j in range(4)]                       # Dad's yawn
timelapse(5.6, 6.4); [N('pizz', 6.4 + .17 * j, 65 + (0, 4, 7, 12, 7, 4)[j % 6], .1, 70) for j in range(9)]; [N('xyl', 6.4 + .34 * j, 77 + (0, 4, 7)[j % 3], .08, 58) for j in range(5)]   # bouncy, wide awake
lullaby(7.2, 8.3, 52, 0, False); chord('trem', 7.62, [59, 62, 65], .4, 70)
# ---- the zombie march to the sofa (slow tuba + bassoon, dragging)
for j in range(8): t = 8.5 + .34 * j; N('tba', t, (41, 36, 41, 36, 40, 36, 38, 36)[j], .3, 76); N('bsn', t + .17, (53, 52, 53, 52, 50, 48, 50, 48)[j], .16, 62); N('pizz', t, 41, .12, 50)
chord('str', 11.2, [53, 57, 60], .6, 56); N('harp', 11.55, 65, .4, 50)
# ---- the sleepers: lullaby, celesta, and a kid tiptoeing in on pizzicato
lullaby(11.7, V.SNORE - .3, 54, 0, True); [N('pizz', 12.8 + .23 * j, 72 + (0, 2, 4, 5, 7, 9, 7, 5)[j % 8], .08, 56) for j in range(5)]
chord('trem', 14.0, [65, 69, 72], 1.1, 40)
# ---- chain reaction
N("bsn", V.SNORE, 34, .6, 104, (0, 2)); N("tba", V.SNORE, 29, .5, 96); N("timp", V.SNORE, 41, .4, 80); [(N('xyl', V.LAUNCH + .06 * j, 72 + 2 * j, .05, 80), N('pizz', V.LAUNCH + .06 * j, 60 + 2 * j, .05, 74)) for j in range(9)]
N('fl', 15.4, 79, .55, 60, (0, 7)); N('fl', 15.95, 86, .1, 50); chord('mbox', V.PHAT, [77, 81], .4, 70); N('timp', V.PHAT, 45, .4, 90)
N('cl', V.CHOMP, 65, .12, 70); N('cl', V.CHOMP + .15, 69, .12, 70); N('cel', V.CHOMP + .3, 77, .4, 50); [N('xyl', V.FALL + .05 * j, 84 - 3 * j, .05, 74) for j in range(6)]; shock(V.CATCH, 96, 50)
N('trem', 16.5, 62, 1.0, 46); N('bsn', 17.55, 53, .2, 66); N('bsn', 17.75, 48, .5, 66); chord('str', 17.6, [53, 60, 65, 69], .8, 52)
# ---- tidying up: the presents to the tree, the blanket
[(N('pizz', 18.1 + .19 * j, (65, 69, 72, 77, 72, 69, 65, 69, 72, 77)[j], .1, 70), N('mar', 18.1 + .19 * j, (65, 69, 72, 77, 72, 69, 65, 69, 72, 77)[j] + 12, .08, 48)) for j in range(10)]; N('cel', 18.85, 81, .3, 54); N('cel', 19.8, 84, .3, 54)
[N('harp', 20.15 + .03 * j, 53 + 3 * j, .5, 60) for j in range(10)]; chord('str', 20.75, [53, 60, 65, 69], 1.2, 56)
lullaby(20.9, V.WAKE - .1, 50, 0, True); N('bsn', 21.5, 53, .6, 60, (0, -3))                                                     # the kid's yawn
chord('str', V.DAWN0 + .3, [41, 53, 60, 65], V.DAWN1 - V.DAWN0, 46); chord('hn', V.DAWN0 + .8, [53, 60, 65], 1.2, 44)
# ---- sunrise: he's awake. They are... not.
tada(V.WAKE, 65, 98); [N('xyl', V.WAKE + .3 + .27 * j, 77 + (0, 4, 7, 12)[j % 4], .08, 70) for j in range(7)]; [N('pizz', V.WAKE + .3 + .27 * j, 53 + (0, 7, 12, 7)[j % 4], .1, 76) for j in range(7)]
N('tba', V.WAKE + .9, 36, .8, 84, (0, -2)); N('bsn', V.WAKE + 1.0, 41, .8, 80, (0, -2)); chord('str', V.WAKE + 1.6, [53, 60, 65, 72], 1.1, 60); N('cel', V.WAKE + 1.8, 77, .5, 54)
VO = dict(MOM=('cl', 65), KID=('oc', 76), DAD=('bsn', 50)); r = random.Random(8)
for who, t0, d, o in V.LINES:
    q = t0; i, m = VO[who]
    for j, (a, b) in enumerate(zip(d, o)): last = j == len(d) - 1; N(i, q, m + round(5 * b) + r.choice((-2, 0, 2)), a * .92, 54 + 26 * min(1, b), (-1.2, 1.5 if b > .8 else -2.5 if last else .4)); q += a + .03
def render_score():
    out = {}
    for name, ns in INS.items():
        mid = mido.MidiFile(ticks_per_beat=960); tr = mido.MidiTrack(); mid.tracks.append(tr); tr.append(mido.MetaMessage('set_tempo', tempo=500000)); ch = 9 if name == 'drum' else 0; ev = [(0, mido.Message('control_change', channel=ch, control=c, value=v)) for c, v in ((101, 0), (100, 0), (6, 12), (7, 110), (10, PAN[name]), (91, 0), (93, 0))]
        if name != 'drum': ev.append((0, mido.Message('program_change', channel=0, program=PRG[name])))
        for t, m, d, v, b in ns:
            t += r.uniform(0, .006); ev += [(t, mido.Message('note_on', channel=ch, note=int(m), velocity=max(1, int(v + r.uniform(-4, 4))))), (t + d, mido.Message('note_off', channel=ch, note=int(m)))]
            if b: ev += [(t + d * k / 10, mido.Message('pitchwheel', channel=ch, pitch=int(max(-8192, min(8191, lerp(b[0], b[1], (k / 10) ** 1.3) / 12 * 8191))))) for k in range(11)] + [(t + d + .06, mido.Message('pitchwheel', channel=ch, pitch=0))]
        last = 0
        for t, m in sorted(ev, key=lambda e: e[0]): k = int(t * 1920); tr.append(m.copy(time=k - last)); last = k
        mid.save(f'out/su_{name}.mid'); subprocess.run(['fluidsynth', '-ni', '-q', '-g', '.7', '-r', str(SR), '-R', '0', '-C', '0', '-F', f'out/su_{name}.wav', SF, f'out/su_{name}.mid'], check=True, capture_output=True)
        w = wave.open(f'out/su_{name}.wav'); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32).reshape(-1, 2) / 32768; y = np.zeros((n + SR, 2), np.float32); y[:min(len(x), len(y))] = x[:len(y)]; out[name] = y
    return out
S = render_score()
GAIN = dict(pizz=.85, cb=2.2, cel=1.6, harp=1.0, str=.85, trem=.6, vc=2.4, cl=1.5, bsn=1.9, fl=.8, oc=.95, hn=.7, tba=1.1, timp=.9, xyl=.75, mar=1.3, mbox=1.0, ob=1.0, drum=1.0)
mu = sum(flt(S[k], 4800 if k in ('xyl', 'oc', 'fl', 'mbox', 'cel') else 8000) * g for k, g in GAIN.items() if k in S)
# ============================================================ foley
fx = np.zeros((n + 2 * SR, 2)); _c = {}
def ken(name, rate=1.0, lp=6000):
    if name not in _c: p = glob.glob(f'sfx_lib/kenney/**/{name}.ogg', recursive=True)[0]; _c[name] = np.frombuffer(subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-i', p, '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True).stdout, np.float32)
    x = _c[name]; x = np.interp(np.arange(0, len(x), rate), np.arange(len(x)), x); x = flt(x, lp); return x / (np.abs(x).max() + 1e-9)
def put(x, t, g, wx=None, pan=0):
    if wx is not None: cam = V.camera(min(max(t, 0), T)); pan = max(-.8, min(.8, (wx - cam.cx) * cam.z / 640))
    i = int(max(0, t) * SR); x = x[:len(fx) - i]; a = (pan * .85 + 1) * math.pi / 4; fx[i:i + len(x), 0] += x * g * math.cos(a) * 1.3; fx[i:i + len(x), 1] += x * g * math.sin(a) * 1.3
tt = lambda d: np.arange(int(d * SR)) / SR
def noise(d, lo, hi): return flt(rng.normal(0, 1, int(d * SR)), (lo, hi), 'band')
def whoosh(t, d, g, x, lo=250, hi=1500): q = tt(d); y = noise(d, lo, hi) * np.sin(math.pi * q / d) ** 2; put(y / np.abs(y).max(), t, g, x)
def thump(t, f, g, x, d=.4): q = tt(d); put(np.sin(2 * math.pi * (f * q + f * .035 * (1 - np.exp(-30 * q)))) * np.exp(-q * 11) * np.minimum(1, q / .003), t, g, x)
def K(name, t, g, x, rate=1.0, lp=5000): put(ken(name, rate, lp), t, g, x)
def snore_s(t, d, g, x, f0=70, big=1.0):
    """soft breathy snore: low noise through a throat-ish band with a slow flutter"""
    q = tt(d); env = np.sin(math.pi * q / d) ** 1.5; y = noise(d, 90, 700 + 300 * big) * (.6 + .4 * np.sin(2 * math.pi * f0 * .35 * q)) + .5 * np.sin(2 * math.pi * f0 * q) * (.6 + .4 * np.sin(2 * math.pi * 9 * q)); put(flt(y * env, 900) / (np.abs(y).max() + 1e-9), t, g, x)
# footsteps from the walk cycles (the kid tiptoes softly)
for w, xf, ch, g, rate, lp, ok in ((V.WM, V.mom_x, 'MOM', .3, 1.05, 3400, lambda t: t > 8.3), (V.WK, V.kid_x, 'KID', .16, 1.55, 2800, lambda t: t > 11.5), (V.WD, V.dad_x, 'DAD', .42, .74, 2400, lambda t: t > 8.3)):
    ph = w.d / w.cyc; k = np.floor(ph * 2); idx = np.where(np.diff(k) > 0)[0]
    for j, i in enumerate(idx):
        t = i * w.dt - .5
        if 0 < t < T - .05 and ok(t) and w.w[i] > .3: x = xf(t); K(f'footstep0{(j * 3) % 10}', t, g * rng.uniform(.8, 1.05) * w.w[i], x, rate * rng.uniform(.94, 1.06), lp); (thump(t, 80, .15, x, .14) if ch == 'DAD' else None)
# room tone: night wind outside, the bedroom clock
q = tt(T + 1); y = noise(T + 1, 90, 400) * (.7 + .3 * np.sin(q * .45)); put(y / np.abs(y).max(), 0, .035)
for k in range(int(8.4 / .5)): t = .1 + .5 * k; K('switch4' if k % 2 else 'switch7', t, .06, V.CLK_B[0], .85, 2400)
# bedroom
K('cloth2', .1, .3, V.BEDX, 1); K('click3', .3, .2, V.BEDX + 40, 1.2, 3000); [K('cloth1', .55 + .16 * j, .16, V.BEDX, 1.4) for j in range(4)]; K('creak1', 1.3, .25, V.DOOR, 1.2, 2600)
whoosh(2.6, .8, .2, -200, 400, 1400); K('creak2', 3.05, .4, V.BEDX, 1.0, 2600); K('cloth3', 3.08, .35, V.BEDX); K('click2', 3.2, .3, V.BEDX, 1.1, 3000); K('creak3', 3.95, .2, V.DOOR, 1.3, 2600)
whoosh(5.6, .8, .2, -200, 400, 1400); [K('creak1' if j % 2 else 'creak3', 5.8 + .29 * j, .14, V.BEDX, 1.5, 2400) for j in range(8)]; K('creak2', 7.25, .25, V.DOOR, 1.1, 2600); K('cloth4', 7.62, .3, V.DOOR, 1); K('creak1', 8.25, .3, V.DOOR, .9, 2600)
for k in range(10): t = 8.6 + .26 * k; K('cardSlide' + str(1 + k % 8), t, .18, V.dad_x(t) - 100, .7, 2400); K('cardSlide' + str(1 + (k + 3) % 8), t + .1, .14, V.mom_x(t) - 100, .7, 2400)   # presents dragged on the floor
# the sofa
K('dropLeather', 11.45, .45, V.MX, .8, 2400); thump(11.45, 90, .4, V.MX, .25); K('dropLeather', 11.7, .55, V.DX, .7, 2200); thump(11.7, 70, .5, V.DX, .3); K('cloth3', 11.9, .25, 1510)
for k in range(5): t = 12.15 + 2.1 * k
for k in range(2): snore_s(12.2 + 2.1 * k, 1.3, .22, V.DX, 62)
K('click4', 11.25, .25, V.BEDX + 100, 1.2, 3000); K('cloth1', 11.0, .3, V.BEDX); thump(11.53, 120, .3, V.BEDX + 200, .2)
# chain reaction
snore_s(V.SNORE - .35, .3, .2, V.DX, 60); snore_s(V.SNORE, 1.0, .9, V.DX, 52, 2)
K('chipsCollide1', V.LAUNCH, .5, V.TBL + 40, .9, 4000); K('cardPlace1', V.LAUNCH, .4, V.TBL + 40, .8); whoosh(V.LAUNCH + .05, .55, .3, V.TBL + 200)
K('metalPot1', V.PHAT, .8, V.MX, .9, 4000); K('metalPot3', V.PHAT + .02, .4, V.MX, .7, 3000); thump(V.PHAT, 140, .4, V.MX, .2)
K('chop', V.CHOMP, .45, V.DX, 1.1, 2400); [K('chipLay' + str(1 + j % 3), V.CHOMP + .08 + .14 * j, .18, V.DX, 1.5, 3000) for j in range(7)]
K('chipsCollide2', 15.45, .3, V.TBL - 40, 1.2, 4000); [K('rollover' + str(1 + j % 6), 15.6 + .1 * j, .12, V.TBL - 60, .8, 3000) for j in range(5)]; whoosh(V.FALL, .3, .25, V.TBL - 100)
K('handleSmallLeather', V.CATCH, .5, V.TBL - 100); K('cloth3', V.CATCH, .4, V.TBL - 100); thump(V.CATCH, 110, .4, V.TBL - 100, .2)
K('click1', 16.25, .5, V.TBL - 250, .8, 3000); [K('rollover' + str(1 + j % 6), 16.3 + .12 * j, .1, V.TBL - 260, .7, 2600) for j in range(3)]
whoosh(17.55, .7, .1, V.TBL - 100, 200, 900); K('chipsStack1', 17.95, .3, V.TBL - 46, 1, 4000)
for k in range(4): snore_s(17.7 + 2.1 * k, 1.3, .18, V.DX, 62)
# presents to the tree, blanket
K('cardTakeOutPackage1', 18.2, .4, V.MX); K('cardPlace2', 18.85, .4, V.TRX - 100, .8); K('cardTakeOutPackage2', 19.4, .4, V.DX); K('cardPlace3', 19.8, .4, V.TRX + 80, .8)
K('cloth2', 20.12, .45, V.DX + 120); whoosh(20.2, .55, .45, 1510, 200, 1200); K('cloth4', 20.7, .4, 1510); K('cloth1', 21.1, .3, 1510)
# morning
K('cloth3', V.WAKE + .3, .45, 1510); [(K('creak' + str(1 + j % 3), V.WAKE + .35 + .58 * j, .2, 1510, 1.2, 2400), K('cloth1', V.WAKE + .35 + .58 * j, .2, 1510, 1.3)) for j in range(3)]
# ============================================================ rooms + mix
def verb(x, dur, decay, lp, pre):
    q = tt(dur); ir = np.stack([flt(rng.normal(0, 1, len(q)), lp) * np.exp(-q * decay) * np.minimum(1, q / pre) for _ in (0, 1)], 1); r_ = np.random.default_rng(3)
    for c in (0, 1):
        for _ in range(9): ir[int(r_.uniform(.006, .05) * SR), c] += r_.uniform(-1, 1) * 12 * np.abs(ir).mean()
    ir /= np.sqrt((ir ** 2).sum(0)); return np.stack([fftconvolve(x[:, c], ir[:, c])[:len(x)] for c in (0, 1)], 1)
f = fx[:n] + .2 * verb(fx, .7, 8, 3600, .004)[:n]; m = mu[:n] + .32 * verb(mu, 1.8, 3.0, 4200, .012)[:n]; m = flt(m, 45, 'high')
f /= np.percentile(np.abs(f), 99.9); m /= np.percentile(np.abs(m), 99.9); env = flt(np.abs(f).max(1), 9); duck = 1 - .35 * np.clip(env / .22, 0, 1)
x = .72 * f + .64 * m * duck[:, None]; x = flt(x, 7000, 'low', 1); x = x - .4 * flt(x, (2100, 5200), 'band', 1); x = np.tanh(x * 1.1); x /= np.abs(x).max() / .9; k = int(.05 * SR); x[-k:] *= np.linspace(1, 0, k)[:, None]
with wave.open('out/stayup_raw.wav', 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype(np.int16).tobytes())
P = np.abs(np.fft.rfft(x[:, 0])) ** 2; fr = np.fft.rfftfreq(n, 1 / SR); sh = lambda a, b: round(100 * P[(fr > a) & (fr < b)].sum() / P.sum(), 2); print('share % <200', sh(0, 200), '200-2k', sh(200, 2000), '2-5k', sh(2000, 5000), '5k+', sh(5000, 24000))
rm = lambda y: [round(20 * math.log10(np.sqrt((y[int(a * SR):int((a + 1.26) * SR)] ** 2).mean()) + 1e-9)) for a in np.arange(0, T - 1, 1.26)]; print('mix ', rm(x)); print('music', rm(.64 * m * duck[:, None])); print('foley', rm(.72 * f))
