"""Sound for ink_hide3. Score: sampled orchestra (FluidR3 GM soundfont, MIT licence) written to the picture in seconds, every cue lands on a move.
Foley: Kenney CC0 samples; every footstep is taken from the walk cycle itself, every lid from the frame it lands. No synth voices: the lines are
"spoken" quietly by instruments (Mom clarinet, kid ocarina, Dad bassoon)."""
import numpy as np, subprocess, wave, glob, math, random
import mido
from scipy.signal import butter, sosfilt, fftconvolve
import ink_hide3 as V
SR = 48000; T = V.T; n = int(T * SR); rng = np.random.default_rng(4); SF = '/usr/share/sounds/sf2/FluidR3_GM.sf2'
flt = lambda x, f, k='low', o=2: sosfilt(butter(o, f, k, fs=SR, output='sos'), x, axis=0)
# ============================================================ score
INS = {}; PRG = dict(pizz=45, cb=43, mar=12, xyl=13, cel=8, harp=46, str=48, trem=44, vc=42, cl=71, bsn=70, fl=73, oc=79, hn=60, mtp=59, tba=58, timp=47, whis=78, tbn=57, ob=68, drum=-1)
PAN = dict(pizz=50, cb=74, mar=80, xyl=86, cel=44, harp=38, str=58, trem=52, vc=80, cl=58, bsn=74, fl=54, oc=64, hn=46, mtp=82, tba=82, timp=64, whis=50, tbn=84, ob=60, drum=64)
def N(i, t, m, d=.2, v=80, bend=None): INS.setdefault(i, []).append((max(0, t), m, d, int(min(118, v)), bend))
def chord(i, t, ms, d=.3, v=80, roll=0): [N(i, t + roll * k, m, d, v) for k, m in enumerate(ms)]
B = .238                                                                      # one eighth
def vamp(t0, t1, key=0, v=70, full=True, major=False):
    """the sneaking tune: plucked bass, off-beat chords, a marimba line that keeps looking over its shoulder"""
    bass = [38, None, 45, None, 38, None, 44, 45, 43, None, 38, None, 45, None, 49, None] if not major else [41, None, 48, None, 45, None, 48, None, 46, None, 41, None, 48, None, 43, 45]
    ch = [(62, 65, 69), (62, 65, 69), (62, 67, 70), (61, 64, 69)] if not major else [(60, 65, 69), (60, 64, 69), (62, 65, 70), (60, 64, 70)]
    mel = [74, None, None, 73, 74, None, 77, None, 76, None, None, 74, 73, None, 69, None] if not major else [72, None, 69, 72, None, 74, 72, None, 70, None, 74, 72, None, 69, 67, None]
    k = 0
    while t0 + k * B < t1 - .05:
        t = t0 + k * B + (.035 if k % 2 else 0); b = bass[k % 16]
        if b: N('cb', t, b + key, .3, v + 12); N('pizz', t, b + 12 + key, .2, v - 6)
        if k % 2 and full: chord('pizz', t, [m + key for m in ch[(k // 4) % 4]], .14, v - 22)
        m = mel[k % 16]
        if m and full: N('mar', t, m + key - 12, .2, v + 4); N('pizz', t, m + key, .15, v - 10)
        if k % 4 == 2 and full: N('drum', t, 81 if major else 75, .1, 26)
        k += 1
def steps_tune(t0, t1, m0, k, v=64, i='xyl'):
    """tiptoe: one plucked note per toe, creeping up by half steps"""
    for j in range(k): t = lerp(t0, t1, j / k); N('pizz', t, m0 + j + (12 if j % 2 else 0), .1, v + 10); N(i, t, m0 + j, .1, v - 12)
lerp = V.lerp
def tada(t, r=65, v=92): chord('hn', t, [r - 12, r - 5, r], .12, v - 16); chord('str', t, [r, r + 4, r + 7], .12, v - 16); chord('hn', t + .17, [r - 12, r - 5, r, r + 4], .62, v - 6); chord('str', t + .17, [r, r + 4, r + 7, r + 12], .62, v - 8); N('fl', t + .17, r + 12, .6, v - 14); [N('harp', t + .02 + .028 * j, r - 12 + (0, 4, 7, 12, 16, 19, 24)[j], .7, v - 24) for j in range(7)]; N('timp', t + .17, r - 24, .5, v - 22); N('cel', t + .3, r + 12, .5, 46)
def shock(t, v=100, r=50): chord('mtp', t, [r + 12, r + 15, r + 18], .3, v - 26); chord('hn', t, [r, r + 6, r + 9], .34, v - 14); chord('trem', t, [r + 12, r + 15, r + 18, r + 21], .62, v - 18); N('timp', t, 38, .6, v - 6); N('tba', t, 38, .28, v - 12)
# 0 s  "Don't PEEK!!"
shock(.03, 98, 50); chord('pizz', .92, [74, 70, 65], .1, 70, .05); N('bsn', 1.0, 46, .16, 58)
[N('cl', 1.2 + .09 * j, 62 + (0, 2, 3, 5, 7)[j], .09, 58) for j in range(5)]; N('pizz', 1.62, 50, .2, 84); N('cb', 1.86, 38, .3, 104); N('timp', 1.86, 38, .3, 62); chord('cel', 2.02, [69, 74], .4, 48, .1)
vamp(2.38, 3.2, 0, 62, False); steps_tune(2.42, 2.92, 62, 4); N('bsn', 3.12, 44, .14, 66)
chord('trem', 3.2, [57, 60, 63], .2, 50); tada(3.32, 65, 92); shock(4.26, 104, 51); N('pizz', 4.9, 57, .1, 60)
N('tba', 4.95, 45, .12, 66); N('tba', 5.12, 44, .12, 66); N('tba', 5.29, 43, .12, 70); [N('harp', 5.36 + .025 * j, 55 + 3 * j, .3, 58) for j in range(7)]
# the tree
vamp(5.6, 7.25, 0, 72); steps_tune(6.0, 6.86, 62, 7, 66); [N('fl', 6.86 + .03 * j, 74 + 2 * j, .06, 58) for j in range(5)]; [N('harp', 7.0 + .03 * j, 74 - 3 * j, .3, 52) for j in range(6)]
[N('cl', 7.28 + .08 * j, 65 + (0, 2, 4, 5, 7)[j], .08, 58) for j in range(5)]; chord('cel', 7.92, [71, 76], .4, 48, .1); N('pizz', 7.72, 52, .2, 78); N('cb', 8.1, 40, .3, 70)
chord('trem', 8.2, [59, 62, 65], .18, 52); tada(8.38, 67, 96); shock(9.35, 108, 53); [N('harp', 9.9 + .02 * j, 57 + 3 * j, .3, 58) for j in range(7)]
# the kitchen, one tone higher and busier
vamp(10.05, 11.5, 2, 80); steps_tune(10.2, 10.85, 64, 6, 70); [N('xyl', 10.96 + .07 * j, 64 + 2 * j, .08, 66) for j in range(7)]; [N('pizz', 10.96 + .07 * j, 52 + 2 * j, .08, 70) for j in range(7)]
N('pizz', 11.62, 57, .1, 80); N('pizz', 11.76, 64, .12, 84); chord('str', 11.8, [57, 61, 64], .5, 54); [N('cl', 11.82 + .1 * j, 64 + (0, 2, 4, 7, 9)[j], .1, 60) for j in range(5)]; chord('hn', 12.24, [57, 61, 64, 69], .55, 78); chord('str', 12.24, [69, 73, 76], .55, 72); N('timp', 12.24, 45, .4, 70)
N('cel', 12.98, 76, .3, 62); N('cel', 13.16, 81, .6, 58); N('pizz', 13.1, 45, .3, 80)
[(N('trem', 13.56 + .07 * j, 58 + j, .09, 72 + 3 * j), N('trem', 13.56 + .07 * j, 61 + j, .09, 72 + 3 * j), N('timp', 13.56 + .07 * j, 38, .08, 46 + 5 * j)) for j in range(8)]
# the chain reaction
shock(V.SLIP, 112, 52); N('tbn', V.SLIP + .02, 64, .62, 84, (0, -9)); r = random.Random(2); [(N('xyl', 14.4 + .055 * j, 86 - 2 * j - (j % 2) * 3 - 6, .06, 74), N('pizz', 14.4 + .055 * j, 74 - 2 * j, .06, 78)) for j in range(9)]; [N('ob', 14.2 + .11 * j, 74 + (j % 2) * 3, .1, 60) for j in range(6)]
[(N('timp', 15.08, m, .8, 116), N('tba', 15.08, m, .3, 104)) for m in (38, 45)]; chord('hn', 15.08, [50, 53, 57], .2, 92); N('fl', 15.18, 86, .26, 62, (0, -10)); N('timp', V.BONK, 45, .5, 108); chord('mtp', V.BONK, [62, 63, 69], .14, 80); N('drum', V.BONK, 76, .1, 96); N('xyl', V.BONK, 74, .1, 96)
N('fl', 15.48, 70, .3, 62, (0, 7)); N('pizz', V.PLOP, 43, .3, 100); N('bsn', V.PLOP, 43, .12, 76); chord('pizz', V.SLAM + .01, [38, 50, 57], .2, 104); N('timp', V.SLAM + .01, 38, .4, 92); [N('cel', 15.95 + .13 * j, 81 - (j % 3) * 2, .2, 40) for j in range(6)]
# where did it go?
[N('bsn', 16.42 + dt, m, d, 72) for dt, m, d in ((0, 50, .16), (.2, 53, .16), (.42, 56, .5))]; [N('pizz', q, m, .15, 62) for q, m in ((17.05, 50), (17.28, 56))]; [N('cl', 17.44 + .07 * j, 62 + 2 * j, .08, 56) for j in range(5)]; N('trem', 17.6, 69, .45, 44); N('pizz', 18.08, 50, .2, 74); N('bsn', 18.08, 38, .22, 74); steps_tune(18.38, 18.72, 57, 3, 58)
chord('str', 18.92, [62, 65, 69, 74], .5, 62); [N('harp', 18.92 + .03 * j, 62 + 3 * j, .5, 56) for j in range(7)]
[(N('tbn', 19.36 + dt, m, d, 72, (0, -1.5)), N('bsn', 19.36 + dt, m - 12, d, 76)) for dt, m, d in ((0, 57, .24), (.27, 56, .24), (.54, 55, .52))]; chord('pizz', 20.24, [38, 50, 53], .2, 104); N('timp', 20.24, 38, .4, 94)
# ...perfect. warm, sly, then tender
vamp(20.52, 21.5, 0, 66, True, True); chord('str', 20.55, [53, 60, 65, 69], .95, 52); chord('cel', 20.86, [77, 81, 84], .5, 46, .07)
chord('str', 21.55, [50, 57, 62, 65], .62, 58); chord('str', 22.17, [46, 53, 58, 62], .5, 56); chord('str', 22.67, [48, 55, 60, 64], .5, 48); [N('vc', q, m, d, 74) for q, m, d in ((21.6, 65, .3), (21.9, 64, .26), (22.17, 62, .44))]; [N('harp', 21.55 + .16 * j, (50, 57, 62, 65, 69, 65, 62)[j], .5, 48) for j in range(7)]; N('cel', 22.44, 84, .5, 50); N('cel', 22.52, 81, .5, 44)
[N('whis', q, m, d, 58) for q, m, d in ((21.36, 72, .13), (21.52, 77, .2), (21.76, 76, .1), (21.88, 77, .1), (22.0, 81, .26), (22.3, 79, .12), (22.44, 77, .24))]
N('pizz', 22.86, 57, .15, 76); [N('cl', 23.02 + .055 * j, 60 + 2 * j, .06, 58) for j in range(5)]; tada(23.28, 65, 98); [N('bsn', 23.72 + .12 * j, (53, 57, 60, 65)[j], .1, 64) for j in range(4)]; shock(24.41, 112, 50); N('bsn', 24.92, 46, .14, 70)
vamp(25.06, T - .1, 0, 74); steps_tune(25.5, T - .12, 62, 6, 66)
# lines, "spoken" by instruments
VO = dict(MOM=('cl', 65), KID=('oc', 74), DAD=('bsn', 52)); r = random.Random(8)
for who, t0, d, o in V.LINES:
    q = t0; i, m = VO[who]
    for j, (a, b) in enumerate(zip(d, o)): last = j == len(d) - 1; N(i, q, m + round(5 * b) + r.choice((-2, 0, 2)), a * .92, 54 + 28 * min(1, b), (-1.2, 1.5 if b > .8 else -2.5 if last else .4)); q += a + .03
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
        mid.save(f'out/s_{name}.mid'); subprocess.run(['fluidsynth', '-ni', '-q', '-g', '.7', '-r', str(SR), '-R', '0', '-C', '0', '-F', f'out/s_{name}.wav', SF, f'out/s_{name}.mid'], check=True, capture_output=True)
        w = wave.open(f'out/s_{name}.wav'); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32).reshape(-1, 2) / 32768; y = np.zeros((n + SR, 2), np.float32); y[:min(len(x), len(y))] = x[:len(y)]; out[name] = y
    return out
S = render_score()
GAIN = dict(pizz=.85, cb=2.3, mar=1.7, xyl=.8, cel=1.7, harp=.95, str=.85, trem=.6, vc=2.6, cl=1.6, bsn=2.0, fl=.95, oc=1.0, hn=.72, mtp=.6, tba=1.1, timp=.95, whis=1.5, tbn=1.1, ob=1.0, drum=1.1)
mu = sum(flt(S[k], 5200 if k in ('xyl', 'oc', 'mtp', 'whis', 'ob', 'fl') else 9000) * g for k, g in GAIN.items() if k in S)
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
def whoosh(t, d, g, x, lo=250, hi=1600):
    q = tt(d); y = noise(d, lo, hi) * np.sin(math.pi * q / d) ** 2; put(y / np.abs(y).max(), t, g, x)
def thump(t, f, g, x, d=.4): q = tt(d); put(np.sin(2 * math.pi * (f * q + f * .035 * (1 - np.exp(-30 * q)))) * np.exp(-q * 11) * np.minimum(1, q / .003), t, g, x)
def rustle(t, d, g, x):
    q = tt(d); e = np.interp(q, np.linspace(0, d, 26), rng.uniform(.15, 1, 26)) * np.sin(math.pi * np.minimum(1, q / d)) ** .7; y = noise(d, 900, 5200) * e; put(y / np.abs(y).max(), t, g, x)
def K(name, t, g, x, rate=1.0, lp=5000): put(ken(name, rate, lp), t, g, x)
def box(t, g, x, r=1.0): K('bookPlace1', t, g, x, .7 * r, 2600); thump(t, 130, g * .7, x, .2); K('cardPlace2', t + .01, g * .5, x, .8)
# footsteps straight from the walk cycle
W_KID = lambda t: t < 7.05 or 9.95 < t < 10.95 or t > 16
for w, xf, ch, g, rate, lp, ok in ((V.WM, V.mom_x, 'MOM', .34, 1.05, 3800, lambda t: t < 11.5), (V.WK, V.kid_x, 'KID', .2, 1.5, 3000, W_KID), (V.WD, V.dad_x, 'DAD', .5, .74, 2600, lambda t: True)):
    ph = w.d / w.cyc; k = np.floor(ph * 2); idx = np.where(np.diff(k) > 0)[0]
    for j, i in enumerate(idx):
        t = i * w.dt - .5
        if 0 < t < T - .05 and ok(t) and w.w[i] > .3: x = xf(t); tile = x > 1480; K(f'footstep0{(j * 3) % 10}', t, g * rng.uniform(.8, 1.05) * w.w[i], x, rate * rng.uniform(.94, 1.06) * (1.12 if tile else 1), lp * (1.35 if tile else 1)); (thump(t, 82, .2, x, .14) if ch == 'DAD' else None)
# room: night outside, clock, fire
q = tt(T + 1); y = noise(T + 1, 90, 380) * (.7 + .3 * np.sin(q * .5)); put(y / np.abs(y).max(), 0, .035)
near = np.interp(q, *zip(*[(a, max(.12, 1 - abs(V.camera(min(a, T)).cx - 690) / 900)) for a in np.arange(0, T + 1, .25)])); y = noise(T + 1, 120, 700) * near * (.6 + .4 * np.abs(np.sin(q * 5.1) * np.sin(q * 2.3))); put(y / np.abs(y).max(), 0, .1)
for k in range(110): t = rng.uniform(0, T); g = np.interp(t, q, near); d = rng.uniform(.004, .02); y = noise(.05, 700, 4200) * np.exp(-tt(.05) / d); put(y / np.abs(y).max(), t, .13 * g * rng.uniform(.2, 1), 690)
for k in range(11): t = 16.05 + .5 * k; K('switch4' if k % 2 else 'switch7', t, .07 * (1 if t < 20.3 else .5), 1585, .8, 2600)
# hall
whoosh(0, .3, .3, 250); K('clothBelt', .02, .3, 330, 1); whoosh(.86, .25, .22, -120); rustle(.9, .35, .16, -170); K('cloth2', .95, .4, -170, .9); K('handleSmallLeather', 1.18, .3, 330); box(1.6, .5, 130); K('creak1', 1.62, .14, 130, 1.3, 2600); K('doorClose_2', 1.84, .85, 130, .9, 3600); thump(1.86, 78, .6, 130)
[K('cloth1', a, .3, 335, 1.3) for a in (2.02, 2.14, 2.26)]; K('doorOpen_1', 2.62, .26, 130, 1.25, 3000); K('doorClose_3', 3.08, .3, 130, 1.2, 2600); K('creak2', 3.26, .6, 130, .95, 2800); K('doorOpen_2', 3.3, .5, 130, 1); whoosh(3.3, .3, .35, 130); [K('cardShove2', a, .22, 130, .9) for a in (3.5, 3.7, 3.92)]
whoosh(3.44, .26, .26, 565, 300, 1300); whoosh(4.22, .3, .26, 565); whoosh(5.24, .22, .4, 220); K('cardSlide2', 5.36, .5, 200, .8); K('handleSmallLeather2', 5.45, .35, 250)
# tree
whoosh(6.84, .28, .42, 1000); rustle(6.96, .55, .5, 1060); [K('chipLay1', 7.05 + .09 * k, .1, 1000 + 50 * k, 1.5, 4200) for k in range(3)]; rustle(7.42, .45, .42, 1010); K('cardShove3', 7.5, .35, 1000, .8); [K('cloth1', a, .3, 805, 1.3) for a in (7.92, 8.04, 8.16)]
rustle(8.32, .55, .62, 1090); whoosh(8.34, .26, .42, 1090); [K('chipLay2', 8.42 + .08 * k, .13, 1000 + 60 * k, 1.5, 4200) for k in range(4)]; [K('cardShove2', a, .2, 1090, .9) for a in (8.7, 8.95)]; whoosh(8.48, .26, .26, 805, 300, 1300); whoosh(9.32, .3, .3, 805); whoosh(9.84, .22, .42, 980); rustle(9.95, .4, .35, 1100); K('cardSlide4', 9.92, .5, 980, .8)
# kitchen
K('doorOpen_1', 10.8, .5, 1755, .85, 3000); [K('chipsCollide1', 10.9, .16, 1755, 1.3, 4500)]; K('cardSlide6', 11.0, .36, 1755, .6, 2800); [(K('dropLeather', a, .4, 1755, 1.2, 2600), K('chipLay3', a + .02, .1, 1755, 1.5)) for a in (11.08, 11.24, 11.4)]; q = tt(4.9); y = np.sin(2 * math.pi * 100 * q) * .6 + np.sin(2 * math.pi * 200 * q) * .25; put(y * np.minimum(1, q / .2) * np.minimum(1, (4.9 - q) / .05), 10.95, .016, 1755)
K('footstep04', 11.56, .5, 2050, .9, 3000); K('footstep07', 11.72, .55, 2050, .9, 3000); K('creak3', 11.66, .3, 2050, 1.2, 2600); K('cardSlide3', 12.05, .4, 2050, .75); box(12.2, .62, 2050); [K('cloth1', a, .2, 2050, 1.3) for a in (12.4,)]; K('cloth4', 12.94, .3, 1755, 1.3)
[K(f'cardShove{k % 4 + 1}', 13.6 + .1 * k, .42, 2000, .85) for k in range(5)]; K('creak1', 13.7, .36, 2050, 1.1, 2600); [K('footstep02', 13.62 + .12 * k, .24, 2050, 1.2, 2600) for k in range(4)]
whoosh(14.08, .35, .55, 1950); q = tt(.85); y = noise(.85, 180, 1100) * (1 - q / .85) ** .6 * np.minimum(1, q / .02) * (.65 + .35 * np.sin(2 * math.pi * 13 * q)); put(y / np.abs(y).max(), 14.12, .34, 1800); K('dropLeather', 14.96, .7, 1560, .8, 3000); thump(14.96, 105, .5, 1560); K('chop', 15.24, .7, 1520, .8, 3000); K('bookPlace3', 15.42, .3, 1520, .9)
[K(a, b, .42, 2050, c, 2600) for a, b, c in (('creak2', 14.14, .8), ('creak3', 14.36, .7), ('creak1', 14.62, .85))]; K('doorOpen_2', 14.4, .6, 2000, .9); K('doorOpen_1', 14.44, .5, 2110, 1)
for x1, k in V.LID:
    t = V.lid_pos(k, x1, 14.42 + .055 * k + .01)[4]; nm = ('cardPlace1', 'chipsCollide2', 'bookPlace2', 'chipsStack2', 'cardPlace3', 'chipLay1')[k % 6]; K(nm, t, .5 * rng.uniform(.7, 1), x1, rng.uniform(.7, .95), 4200); thump(t, 190 + 25 * (k % 4), .16, x1, .1); K(nm, t + .16, .2, x1, rng.uniform(.9, 1.1), 3600); K(nm, t + .3, .1, x1, 1.1, 3200)
thump(15.08, 58, 1.2, 2130, .5); K('dropLeather', 15.08, .9, 2130, .7, 2600); K('metalPot2', 15.12, .5, 2130, .85, 3400); whoosh(15.16, .28, .34, 2130)
K('metalPot1', V.BONK, .95, 2130, .7, 3800); K('metalPot3', V.BONK + .01, .5, 2130, .55, 3000); K('bookPlace1', V.BONK, .8, 2130, .8, 3000); thump(V.BONK, 120, .8, 2130, .3); whoosh(15.48, .32, .4, 1950); rustle(V.PLOP, .22, .4, 1755); thump(V.PLOP, 170, .6, 1755, .2); K('dropLeather', V.PLOP, .5, 1755, 1.1, 2000)
K('doorClose_4', V.SLAM - .02, 1, 1755, .75, 3200); thump(V.SLAM, 70, .9, 1755, .4); [K('chipsCollide3', V.SLAM + .03, .22, 1755, 1.2, 4500)]; whoosh(15.7, .3, .3, 1830); thump(16.09, 105, .6, 1895, .25); K('footstep05', 16.09, .7, 1895, .85, 3000)
[whoosh(a, .16, .16, 1895, 300, 1200) for a in (16.24, 16.62, 16.98)]; K('metalPot3', 17.52, .24, 2130, 1.2, 3000); K('metalPot2', 18.22, .42, 2130, 1.05, 3000)
K('doorOpen_1', 18.86, .55, 1755, .85, 3000); K('chipsCollide1', 18.96, .15, 1755, 1.3); K('cardSlide5', 19.1, .45, 1755, .6, 2800); rustle(19.22, .2, .2, 1755); whoosh(19.3, .24, .26, 1880); K('cardSlide7', 20.02, .5, 1755, .7, 2800); K('doorClose_4', 20.22, 1, 1755, .8, 3200); thump(20.24, 74, .8, 1755, .35); K('chipsCollide3', 20.27, .2, 1755, 1.2); [K('cloth1', a, .28, 1905, 1.4) for a in (20.42, 20.54, 20.66)]
thump(21.42, 110, .5, 1985, .22); K('cloth3', 21.4, .5, 1985, .9); K('metalPot2', 22.14, .22, 2130, 1.3, 2800); K('metalPot1', 22.44, .4, 1985, 1.15, 2800)
K('doorOpen_1', 22.84, .55, 1755, .85, 3000); K('chipsCollide1', 22.92, .15, 1755, 1.3); K('cardSlide5', 23.02, .45, 1755, .6, 2800); rustle(23.18, .3, .4, 1755); whoosh(23.2, .26, .44, 1650); [K('cardShove2', a, .22, 1585, .8) for a in (23.6, 23.9)]
whoosh(24.36, .3, .3, 2050); K('cloth2', 24.4, .3, 2050); whoosh(24.96, .24, .26, 1585); K('handleSmallLeather', 25.05, .3, 1550)
# ============================================================ rooms + mix
def verb(x, dur, decay, lp, pre):
    q = tt(dur); ir = np.stack([flt(rng.normal(0, 1, len(q)), lp) * np.exp(-q * decay) * np.minimum(1, q / pre) for _ in (0, 1)], 1); r_ = np.random.default_rng(3)
    for c in (0, 1):
        for _ in range(9): ir[int(r_.uniform(.006, .05) * SR), c] += r_.uniform(-1, 1) * 12 * np.abs(ir).mean()
    ir /= np.sqrt((ir ** 2).sum(0)); return np.stack([fftconvolve(x[:, c], ir[:, c])[:len(x)] for c in (0, 1)], 1)
f = fx[:n] + .2 * verb(fx, .7, 8, 3600, .004)[:n]; m = mu[:n] + .3 * verb(mu, 1.7, 3.2, 4200, .012)[:n]; m = flt(m, 45, 'high')
f /= np.percentile(np.abs(f), 99.9); m /= np.percentile(np.abs(m), 99.9); env = flt(np.abs(f).max(1), 9); duck = 1 - .38 * np.clip(env / .22, 0, 1)
x = .74 * f + .62 * m * duck[:, None]; x = flt(x, 10500, 'low', 1); x = x - .42 * flt(x, (2100, 5200), 'band', 1); x = np.tanh(x * 1.05); x /= np.abs(x).max() / .9; k = int(.05 * SR); x[-k:] *= np.linspace(1, 0, k)[:, None]
with wave.open('out/hide3_raw.wav', 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype(np.int16).tobytes())
P = np.abs(np.fft.rfft(x[:, 0])) ** 2; fr = np.fft.rfftfreq(n, 1 / SR); sh = lambda a, b: round(100 * P[(fr > a) & (fr < b)].sum() / P.sum(), 2); print('share % <200', sh(0, 200), '200-2k', sh(200, 2000), '2-5k', sh(2000, 5000), '5k+', sh(5000, 24000))
rm = lambda y: [round(20 * math.log10(np.sqrt((y[int(a * SR):int((a + 1.32) * SR)] ** 2).mean()) + 1e-9)) for a in np.arange(0, 26.4, 1.32)]; print('mix ', rm(x)); print('music', rm(.62 * m * duck[:, None])); print('foley', rm(.74 * f))

print('stems', {k: (round(20 * math.log10(np.abs(S[k] * GAIN[k]).max() + 1e-9)), len(INS[k])) for k in S})
