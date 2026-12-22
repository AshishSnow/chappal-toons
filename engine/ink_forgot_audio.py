"""Sound for ink_forgot. Score: sampled orchestra (FluidR3 GM soundfont, MIT licence), a NEW tune: a breathless 2/4 galop in
D minor (pizz bass, clarinet + bassoon tune, string off-beats) for the midnight sprint, a cheeky oboe "nope" after every bad gift,
sneaky pizzicato for the tiptoe, a tango stomp for the tug of war, then the same galop tune slowed into a warm F-major waltz
(celesta, harp, strings) for "I forgot you too". Foley: Kenney CC0 samples + soft designed sounds (snow crunch, door, roller sizzle).
Lines are "spoken" by instruments (Mom clarinet, kid ocarina, Dad bassoon)."""
import numpy as np, subprocess, wave, glob, math, random
import mido
from scipy.signal import butter, sosfilt, fftconvolve
import ink_forgot as V
SR = 48000; T = V.T; n = int(T * SR); rng = np.random.default_rng(11); SF = '/usr/share/sounds/sf2/FluidR3_GM.sf2'
flt = lambda x, f, k='low', o=2: sosfilt(butter(o, f, k, fs=SR, output='sos'), x, axis=0)
lerp = V.lerp
INS = {}; PRG = dict(pizz=45, cb=43, cel=8, harp=46, str=48, trem=44, vc=42, cl=71, bsn=70, fl=73, oc=79, hn=60, tba=58, timp=47, xyl=13, mar=12, ob=68, tango=21)
PAN = dict(pizz=48, cb=72, cel=44, harp=38, str=58, trem=52, vc=80, cl=56, bsn=74, fl=54, oc=64, hn=46, tba=82, timp=64, xyl=86, mar=80, ob=60, tango=40)
def N(i, t, m, d=.2, v=80, bend=None): INS.setdefault(i, []).append((max(0, t), m, d, int(min(118, v)), bend))
def chord(i, t, ms, d=.3, v=80, roll=0): [N(i, t + roll * k, m, d, v) for k, m in enumerate(ms)]
B = .39                                                                         # one beat of the galop (~154 bpm, 2/4)
TUNE = [(0, 62, .5), (.5, 65, .5), (1, 69, 1), (2, 67, .5), (2.5, 65, .5), (3, 64, 1), (4, 62, .5), (4.5, 64, .5), (5, 65, .5), (5.5, 67, .5), (6, 69, 1.5), (7.5, 61, .5)]
PROG = [(38, (62, 65, 69)), (38, (62, 65, 69)), (45, (61, 64, 67)), (38, (62, 65, 69))]
def galop(t0, t1, v=70, tune=True, key=0):
    k = 0
    while t0 + k * B / 2 < t1 - .05:
        t = t0 + k * B / 2; bar = int(k // 4) % 4; b, ch = PROG[bar]
        if k % 2 == 0: N('pizz', t, b + key + (7 if k % 4 == 2 else 0), .14, v); N('cb', t, b - 12 + key + (7 if k % 4 == 2 else 0), .2, v - 10)
        else: chord('str', t, [m + key for m in ch], .12, v - 22)
        k += 1
    if tune:
        L = 8 * B; r = 0
        while t0 + r * L < t1 - .2:
            for b, m, d in TUNE:
                t = t0 + r * L + b * B
                if t < t1 - .1: N('cl', t, m + key, d * B * .85, v - 4); N('bsn', t, m - 12 + key, d * B * .85, v - 22)
            r += 1
def nope(t, v=74): N('ob', t, 69, .16, v, (0, -1)); N('ob', t + .2, 64, .36, v, (0, -2)); N('pizz', t + .2, 40, .2, v)       # wah-wah, the kid says no
def tiptoe(t0, t1, v=58):
    k = 0
    while t0 + k * .3 < t1: N('pizz', t0 + k * .3, (62, 65, 69, 72, 69, 65)[k % 6] + 12 * (k % 2 == 0) * 0, .08, v); k += 1
def waltz(t0, t1, v=58, mel=True):
    BT = .5; prog = [(41, (60, 65, 69)), (41, (60, 65, 69)), (46, (62, 65, 70)), (48, (60, 64, 67))]
    tune = [(0, 69, 1), (1, 72, 1), (2, 77, 1), (3, 76, 2), (5, 74, 1), (6, 72, 1), (7, 74, 1), (8, 76, 1), (9, 77, 3)]
    k = 0
    while t0 + k * BT < t1 - .05:
        t = t0 + k * BT; b, ch = prog[(k // 3) % 4]
        if k % 3 == 0: N('cb', t, b, BT * 2.6, v + 8); N('pizz', t, b + 12, .3, v - 10)
        else: [N('harp', t + .02 * j, m, BT * 1.2, v - 16) for j, m in enumerate(ch)]
        k += 1
    if mel:
        for b, m, d in tune:
            t = t0 + b * BT
            if t < t1 - .1: N('cel', t, m - 12, d * BT * .9, v); N('str', t, m - 12, d * BT, v - 22)
# ---- the sprint (galop, D minor)
chord('trem', .0, [62, 65, 69], .4, 70); galop(.0, 2.25, 74)
N('harp', 2.2, 77, .5, 60); N('harp', 2.42, 72, .6, 56)                                                                              # door
# ---- shopping: three bad ideas, each answered by the oboe
galop(2.6, 3.5, 56, False); chord('str', 3.7, [62, 66, 69], .3, 66); N('xyl', 3.7, 74, .1, 64); N('xyl', 3.85, 78, .1, 64); nope(4.55)
galop(5.5, 6.05, 56, False); chord('str', 6.2, [62, 66, 69, 74], .4, 64); N('cl', 6.25, 74, .2, 64, (0, 1)); N('cl', 6.5, 78, .3, 60); nope(7.05, 84)
galop(7.8, 8.45, 56, False); [N('pizz', 8.5 + .2 * j, 57 + 2 * j, .1, 60) for j in range(5)]; N('xyl', 9.3, 81, .1, 60); chord('str', 9.45, [62, 66, 69], .5, 60); N('bsn', 9.6, 50, .5, 60, (0, -2))
N('fl', 10.05, 74, .3, 54); chord('trem', 10.55, [62, 65, 68, 71], .6, 82); N('timp', 10.55, 45, .4, 76)                              # he SEES it
tiptoe(10.85, 11.45, 60); N('cel', 11.45, 81, .2, 50)
# ---- tug of war: tango stomps
for j in range(4): t = 11.5 + .34 * j; N('tango', t, 50, .18, 80); chord('str', t, [62, 65, 69], .14, 76); N('timp', t, 38, .15, 64)
chord('tango', 12.2, [62, 65, 69], .3, 84); N('tango', 12.55, 50, .1, 80); N('tango', 12.7, 52, .1, 82)
# ---- the crash
chord('hn', V.REL, [50, 56, 59], .4, 92); chord('trem', V.REL, [62, 65, 68, 71], .9, 80); N('timp', V.REL + .12, 38, .5, 98); N('tba', V.REL + .12, 34, .4, 90)
[N('xyl', V.REL + .2 + .07 * j, 84 - 2 * j, .05, 70) for j in range(10)]; [N('harp', V.REL + .1 + .04 * j, 53 + 2 * j, .3, 56) for j in range(12)]
chord('str', V.CATCH, [65, 69, 72], .5, 70); N('cel', V.CATCH, 77, .4, 58)
# ---- recognition + the waltz
N('bsn', 15.05, 53, .3, 60); chord('trem', 15.0, [65, 68, 71], .8, 50)
waltz(15.9, 19.4, 52); N('cel', 18.75, 81, .3, 50)
waltz(19.4, V.CHOMP - .2, 58); chord('str', V.GIVE, [53, 60, 65, 69], 1.6, 60); [N('harp', V.GIVE + .04 * j, 60 + (0, 5, 9, 12, 17)[j % 5], .6, 54) for j in range(8)]
chord('hn', 22.3, [53, 57, 60], 1.0, 46)
# ---- chomp + midnight
N('tba', V.CHOMP, 34, .3, 86); N('bsn', V.CHOMP + .02, 46, .2, 70); [N('pizz', V.CHOMP + .35 + .2 * j, 53 + (0, 4, 7)[j % 3], .1, 64) for j in range(4)]
chord('str', V.CHOMP + .9, [53, 60, 65, 69], .5, 48); N('cel', T - .7, 77, .5, 42)
VO = dict(MOM=('cl', 65), KID=('oc', 76), DAD=('bsn', 50)); r = random.Random(8)
for who, t0, d, o in V.LINES:
    q = t0; i, m = VO[who]
    for j, (a, b) in enumerate(zip(d, o)): last = j == len(d) - 1; N(i, q, m + round(5 * b) + r.choice((-2, 0, 2)), a * .92, 56 + 26 * min(1, b), (-1.2, 1.5 if b > .8 else -2.5 if last else .4)); q += a + .03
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
        mid.save(f'out/fm_{name}.mid'); subprocess.run(['fluidsynth', '-ni', '-q', '-g', '.7', '-r', str(SR), '-R', '0', '-C', '0', '-F', f'out/fm_{name}.wav', SF, f'out/fm_{name}.mid'], check=True, capture_output=True)
        w = wave.open(f'out/fm_{name}.wav'); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32).reshape(-1, 2) / 32768; y = np.zeros((n + SR, 2), np.float32); y[:min(len(x), len(y))] = x[:len(y)]; out[name] = y
    return out
S = render_score()
GAIN = dict(pizz=.9, cb=2.0, cel=1.6, harp=1.0, str=.8, trem=.6, vc=2.4, cl=1.4, bsn=1.8, fl=.8, oc=.95, hn=.7, tba=1.1, timp=.9, xyl=.7, mar=1.3, ob=1.1, tango=.8)
mu = sum(flt(S[k], 4800 if k in ('xyl', 'oc', 'fl', 'cel', 'ob') else 8000) * g for k, g in GAIN.items() if k in S)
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
def bell(t, f, g, x, d=1.2): q = tt(d); y = sum(a * np.sin(2 * math.pi * f * h * q) * np.exp(-q * (3 + 2 * h)) for h, a in ((1, 1), (2.01, .25), (3.0, .08))) * np.minimum(1, q / .012); put(y / np.abs(y).max(), t, g, x)
def crunch(t, g, x): q = tt(.16); y = noise(.16, 300, 1400) * np.exp(-q * 22) * (1 + .6 * np.sign(np.sin(2 * math.pi * 37 * q))); put(y / np.abs(y).max(), t, g, x)
# footsteps from the walk cycles (snow crunch outside, tiles inside)
for w, xf, who, g, rate, lp in ((V.WD, V.dad_x, 'DAD', .4, .78, 2600), (V.WK, V.kid_x, 'KID', .2, 1.5, 2800), (V.WM, V.mom_x, 'MOM', .3, 1.05, 3200)):
    ph = w.d / w.cyc; k = np.floor(ph * 2); idx = np.where(np.diff(k) > 0)[0]
    for j, i in enumerate(idx):
        t = i * w.dt - .5
        if 0 < t < T - .05 and w.w[i] > .3:
            x = xf(t)
            if x < V.IN0 - 40: crunch(t, g * 1.1, x); K(f'footstep0{(j * 3) % 10}', t, g * .5, x, rate * .8, 1600)
            else: K(f'footstep0{(j * 3) % 10}', t, g * rng.uniform(.8, 1.05) * w.w[i] * (.45 if 10.8 < t < 11.45 else 1), x, rate * rng.uniform(.94, 1.06), lp)
# room tone: winter wind outside, then the store's soft fluorescent hum + fridge
q = tt(T + 1); wind = noise(T + 1, 90, 500) * (.7 + .3 * np.sin(q * .6)); env = np.clip(1 - (q - 2.2) / .6, .12, 1); put(wind / np.abs(wind).max() * env, 0, .06)
hum = (np.sin(2 * math.pi * 120 * q) * .5 + np.sin(2 * math.pi * 240 * q) * .2 + flt(rng.normal(0, 1, len(q)), (100, 400), 'band') * .3) * np.clip((q - 2.3) / .5, 0, 1); put(hum / np.abs(hum).max(), 0, .025)
# door
whoosh(2.15, .4, .25, V.DOORX, 300, 1200); bell(2.2, 932, .16, V.DOORX); bell(2.48, 740, .16, V.DOORX); whoosh(3.45, .4, .15, V.DOORX, 300, 1000); K('doorClose_2', 3.75, .12, V.DOORX, 1.2, 2400)
# three bad gifts
K('click3', 3.45, .3, 790, 1.1, 3000); K('beltHandle1', 3.55, .25, 790); whoosh(5.25, .45, .3, 700); K('chipsCollide3', 5.72, .45, 560, .8, 3500); K('chipsHandle2', 5.8, .25, 560, .9)
K('dieGrab1', 6.22, .45, 1040); K('dieShuffle1', 6.5, .25, 930); whoosh(7.5, .45, .3, 900); K('diceThrow2', 7.95, .45, 780)
s = noise(2.6, 1200, 4000) * .3 + noise(2.6, 300, 900); put(flt(s, 2400) / np.abs(s).max() * np.sin(np.pi * tt(2.6) / 2.6) ** .5, 8.0, .07, V.ROLL)                  # roller sizzle
K('metalLatch', 8.5, .3, V.ROLL, 1.1, 3000); K('cardOpenPackage1', 9.28, .35, V.ROLL, 1.2); K('click5', 9.32, .25, V.ROLL)
# the tug of war
for j in range(4): t = 11.5 + .34 * j; K('handleSmallLeather' if j % 2 else 'handleSmallLeather2', t, .35, V.BUCK); K('cardShove' + str(1 + j % 4), t + .05, .3, V.BUCK, .9)
K('cardFan1', V.REL - .02, .4, V.BUCK); whoosh(V.REL, .7, .45, V.BUCK, 300, 1600)
# the crash: Dad into the cans, Mom into the card rack
thump(V.REL + .14, 80, .7, V.PYR, .4); K('metalPot1', V.REL + .13, .7, V.PYR, .9, 3500); K('metalPot2', V.REL + .2, .5, V.PYR - 80, .8, 3200)
for i in range(len(V.PYRC)):
    x0, y0, vx, vy, fl, dl = V.CANP[i]; t0 = V.REL + .12 + dl * (1 + (V.PYRC[i][1] < -250)); g = 2600; th = (-vy + math.sqrt(vy * vy + 2 * g * (fl - y0))) / g; xl = x0 + vx * th
    K(('metalPot1', 'metalPot2', 'metalPot3')[i % 3], t0 + th, .16 + .05 * (i % 3), xl, 1.25 + .1 * (i % 4), 3000); K('rollover' + str(1 + i % 6), t0 + th + .08, .12, xl, .9, 2600)
thump(V.LAND, 70, .55, 1735, .35); K('dropLeather', V.LAND, .4, 1735, .8, 2400)
K('metalClick', V.REL + .1, .4, V.RACK, .8, 3000); thump(V.LAND, 90, .45, 2205, .3); K('cardShuffle', V.REL + .1, .4, V.RACK, 1.0)
for i in range(6): K('cardSlide' + str(1 + i % 8), V.REL + .5 + .22 * i, .14, V.RACK + 60 * (i % 3))
K('cloth3', V.CATCH, .4, 1570); K('cloth1', 13.7, .25, 1500)
# getting up, the swap, the gift
K('cloth2', 17.35, .35, 1735); K('cloth4', 17.4, .3, 2205); K('cloth1', 18.45, .3, 1980); K('handleSmallLeather', 18.7, .3, 1980)
K('cardTakeOutPackage1', 20.4, .35, 1980); K('cloth3', V.GIVE, .35, 2050); K('cardPlace2', V.GIVE + .3, .35, 1900)
# chomp + midnight
K('chop', V.CHOMP, .5, 1830, 1.0, 2600); [K('chipLay' + str(1 + j % 3), V.CHOMP + .12 + .18 * j, .2, 1830, 1.4, 2800) for j in range(5)]; bell(V.CHOMP - .05, 1046, .13, V.CLK[0], 2.0)
# ============================================================ rooms + mix
def verb(x, dur, decay, lp, pre):
    q = tt(dur); ir = np.stack([flt(rng.normal(0, 1, len(q)), lp) * np.exp(-q * decay) * np.minimum(1, q / pre) for _ in (0, 1)], 1); r_ = np.random.default_rng(3)
    for c in (0, 1):
        for _ in range(9): ir[int(r_.uniform(.006, .05) * SR), c] += r_.uniform(-1, 1) * 12 * np.abs(ir).mean()
    ir /= np.sqrt((ir ** 2).sum(0)); return np.stack([fftconvolve(x[:, c], ir[:, c])[:len(x)] for c in (0, 1)], 1)
f = fx[:n] + .18 * verb(fx, .6, 9, 3600, .004)[:n]; m = mu[:n] + .3 * verb(mu, 1.6, 3.2, 4200, .012)[:n]; m = flt(m, 45, 'high')
f /= np.percentile(np.abs(f), 99.9); m /= np.percentile(np.abs(m), 99.9); env = flt(np.abs(f).max(1), 9); duck = 1 - .35 * np.clip(env / .22, 0, 1)
x = .72 * f + .52 * m * duck[:, None]; x = flt(x, 7000, 'low', 1); x = x - .55 * flt(x, (2000, 5200), 'band', 1); x = np.tanh(x * 1.1); x /= np.abs(x).max() / .9; k = int(.05 * SR); x[-k:] *= np.linspace(1, 0, k)[:, None]
# music level .52 (was .64) and loudness -17 LUFS: Ashish 22 Dec 'decrease the sound'
with wave.open('out/forgot_raw.wav', 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype(np.int16).tobytes())
P = np.abs(np.fft.rfft(x[:, 0])) ** 2; fr = np.fft.rfftfreq(n, 1 / SR); sh = lambda a, b: round(100 * P[(fr > a) & (fr < b)].sum() / P.sum(), 2); print('share % <200', sh(0, 200), '200-2k', sh(200, 2000), '2-5k', sh(2000, 5000), '5k+', sh(5000, 24000))
rm = lambda y: [round(20 * math.log10(np.sqrt((y[int(a * SR):int((a + 1.24) * SR)] ** 2).mean()) + 1e-9)) for a in np.arange(0, T - 1, 1.24)]; print('mix ', rm(x)); print('music', rm(.64 * m * duck[:, None])); print('foley', rm(.72 * f))
