"""Sound for ink_seven (till_seven). Score: sampled orchestra (FluidR3 GM soundfont, MIT licence). A NEW original tune runs under
everything: a sleepy Christmas-morning WALTZ in G (3/4, vibraphone melody low-passed, pizzicato oom-pah bass, soft string pads) that
freezes on every 'NOPE', turns into a reeling pizz run for the fishing hook, a waddle oom-pah for the walking box, thins to a clock
tick for 6:58, swells as Dad leans back in bliss, tumbles down with the gift tower, stings on the FLASH and comes back full after
the 7 o'clock DONG. Lines are 'spoken' by instruments (Dad bassoon, kid clarinet, Mom english horn). Foley: Kenney CC0 + soft
designed sounds; no noise beds."""
import numpy as np, subprocess, wave, glob, math, random
import mido
from scipy.signal import butter, sosfilt, fftconvolve
import ink_seven as V
SR = 48000; F = V.SLOWF; T = V.T; n = int(T * F * SR); rng = np.random.default_rng(31); SF = '/usr/share/sounds/sf2/FluidR3_GM.sf2'
flt = lambda x, f, k='low', o=2: sosfilt(butter(o, f, k, fs=SR, output='sos'), x, axis=0)
lerp = V.lerp
INS = {}; PRG = dict(pizz=45, vib=11, str=48, harp=46, bsn=70, cl=71, eh=69, timp=47, ab=32, hn=60, mrm=12, tba=58)
PAN = dict(pizz=50, vib=70, str=58, harp=40, bsn=74, cl=56, eh=48, timp=64, ab=66, hn=52, mrm=44, tba=80)
def N(i, t, m, d=.2, v=80, bend=None): INS.setdefault(i, []).append((max(0, t * F), m, d * F, int(min(118, v * .85)), bend))
def chord(i, t, ms, d=.3, v=80, roll=0): [N(i, t + roll * k, m, d, v) for k, m in enumerate(ms)]
B = .36                                                                         # one waltz beat (story time)
# ---- the original waltz: 8 bars of melody (beat, note, beats) + oom-pah-pah bass per bar
MEL = [(0, 71, 2), (2, 74, 1), (3, 72, 1), (4, 71, 1), (5, 69, 1), (6, 67, 2), (8, 69, 1), (9, 71, 3), (12, 72, 2), (14, 76, 1), (15, 74, 1), (16, 72, 1), (17, 71, 1), (18, 69, 3), (21, 67, 3)]
BARS = [(43, [59, 62]), (43, [59, 62]), (48, [60, 64]), (50, [57, 62]), (45, [60, 64]), (45, [60, 64]), (50, [57, 60]), (43, [59, 62])]   # G G C D Am Am D G
def waltz(t0, t1, v=58, tune=True, pad=True):
    k = 0
    while t0 + k * B < t1 - .05:
        t = t0 + k * B; bar = (k // 3) % 8; r, up = BARS[bar]
        if k % 3 == 0: N('pizz', t, r, .3, v + 4)
        else: chord('pizz', t, up, .2, v - 10)
        if pad and k % 6 == 0: chord('str', t, [r + 12, up[0], up[1]], 6 * B * .95, v - 26)
        k += 1
    if tune:
        L = 24 * B; q = 0
        while t0 + q * L < t1 - .2:
            for b, m, d in MEL:
                t = t0 + q * L + b * B
                if t < t1 - .1: N('vib', t, m, min(d * B, t1 - t) * .95, v - 4)
            q += 1
def freeze(t, m=62, d=.9): N('str', t, m, d, 40); N('str', t, m + 7, d, 34); N('pizz', t, 43, .15, 50)
waltz(0.0, V.CREAK, 58); freeze(V.CREAK); N('vib', V.CREAK, 74, .5, 52, (0, -1))
waltz(3.9, V.CAST - .2, 50, True, False)
# the cast + the reel: harp up, then a pizz run that climbs while the present slides; the stomp
for j in range(8): N('harp', V.CAST + .1 + j * .09, 62 + [0, 2, 4, 7, 9, 12, 14, 16][j], .2, 44)
N('harp', V.HOOK, 67, .3, 50)
for j in range(10): N('pizz', V.REEL0 + j * .13, 55 + j, .12, 48 + j)
N('timp', V.STOMP, 43, .4, 72); N('ab', V.STOMP, 31, .6, 66); chord('str', V.STOMP + .02, [43, 50, 55], .35, 58); freeze(V.STOMP + .5, 64, 1.0)
waltz(9.3, V.BOX0, 46, False, True)
# the walking box: waddle oom-pah (bassoon + pizz, 2 per second)
for j in range(int((V.BOX1 - V.BOX0) / .5)): t = V.BOX0 + .5 * j; N('tba', t, (43, 50)[j % 2], .22, 50); N('mrm', t + .25, (67, 71, 69, 74)[j % 4], .15, 40)
# the pop: harp boing + vib; 'ho ho ho' / 'NICE. TRY.'
N('harp', V.POP, 55, .2, 56); N('harp', V.POP + .1, 67, .3, 50); waltz(V.POP + .3, 14.5, 46, True, True); freeze(14.55, 59, 1.4); waltz(16.0, 16.6, 42, False, False)
# 6:58: the quiet - a clock tick (pizz, 2 per second) + one long held chord
for j in range(4): N('pizz', 16.7 + .5 * j, 72 - 12, .08, 36)
chord('str', 16.7, [55, 62, 67], 2.0, 34)
N('cl', V.SHAKE, 67, .12, 30); N('cl', V.SHAKE + .3, 69, .12, 30)
# Dad leans back in bliss: a warm swell; the tip -> the tower wobble -> the tumble down
chord('str', V.RIP + .25, [55, 59, 62, 67], 1.1, 48); N('vib', V.RIP + .25, 79, .5, 46); N('vib', V.RIP + .75, 78, .5, 44)
N('hn', V.TIP, 50, .5, 54, (0, 2)); N('timp', V.TIP + .1, 38, .3, 60)
for k, m in enumerate((74, 71, 67, 62, 59, 55, 50)): N('mrm', V.FALL + .1 + .09 * k, m, .15, 56); N('pizz', V.FALL + .1 + .09 * k, m - 12, .12, 50)
N('ab', V.FALL + .5, 31, .8, 62); chord('str', 20.7, [50, 57, 60], .5, 36)
# FLASH sting, Mom's line over a soft pad, the DONG, the waltz back full to the end
chord('str', V.FLASH, [55, 62, 67, 71], .5, 60); N('harp', V.FLASH, 79, .3, 44); N('timp', V.FLASH, 43, .25, 50)
waltz(21.9, V.DONG - .1, 42, False, True)
waltz(V.DONG + .05, T + .1, 60, True, True); chord('hn', V.DONG + .05, [55, 59, 62], .8, 46)
for k, (m, d) in enumerate(((50, .3), (52, .3), (55, .3), (54, .7))): N('bsn', 24.6 + .34 * k, m, d, 50)        # ...Merry Christmas?
chord('pizz', T - .25, [43, 55, 59], .2, 56)
VO = dict(MOM=('eh', 64), KID=('cl', 70), DAD=('bsn', 50)); r = random.Random(4)
for who, t0, d, o in V.LINES:
    if who == 'DAD' and t0 > 24.4: continue                                                  # '...Merry Christmas?' is played above
    q = t0; i, m = VO[who]; wh = (who == 'DAD' and 17 < t0 < 19) or (who == 'MOM')
    for j, (a, b) in enumerate(zip(d, o)): last = j == len(d) - 1; N(i, q, m + round(5 * b) + r.choice((-2, 0, 2)) - 3 * wh, a * .92, (38 if wh else 46) + 18 * min(1, b), (-1.2, 1.5 if b > 1 or (last and t0 > 12 and t0 < 14) else -2.5 if last else .4)); q += a + .03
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
GAIN = dict(pizz=1.3, vib=1.0, str=.8, harp=1.0, bsn=1.8, cl=.9, eh=1.3, timp=.9, ab=2.0, hn=.7, mrm=1.0, tba=1.0)
mu = sum(flt(S[k], 4200 if k in ('vib', 'cl', 'eh', 'mrm', 'harp') else 7000) * g for k, g in GAIN.items() if k in S)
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
def bell(t, f, g, x, d=1.2):
    """one soft doorbell tone (sine + a few soft partials, 15 ms attack)"""
    q = tt(d); y = (np.sin(2 * math.pi * f * q) + .3 * np.sin(2 * math.pi * 2 * f * q) * np.exp(-q * 6) + .12 * np.sin(2 * math.pi * 3.01 * f * q) * np.exp(-q * 9)) * np.exp(-q * 2.6) * np.minimum(1, q / .015); put(y / np.abs(y).max(), t, g, x)
def knock(t, g, x): thump(t, 140, g, x, .18); K('dropLeather', t, g * .6, x, 1.4, 1800)
def swell(t, d, g, x, lo=300, hi=1500):
    """the carolers' happy 'yaaay': a soft filtered swell, no clicks"""
    q = tt(d); y = noise(d, lo, hi) * (np.sin(math.pi * q / d) ** 1.5) * (1 + .3 * np.sin(2 * math.pi * 3 * q)); put(y / np.abs(y).max(), t, g, x)
def tone(t, f, g, x, d=1.6, dec=1.8):
    q = tt(d); y = (np.sin(2 * math.pi * f * q) + .35 * np.sin(2 * math.pi * 2.01 * f * q) * np.exp(-q * 4) + .15 * np.sin(2 * math.pi * 2.76 * f * q) * np.exp(-q * 7)) * np.exp(-q * dec) * np.minimum(1, q / .015); put(y / np.abs(y).max(), t, g, x)
def steps(W_, xf, t0, t1, g, rate=1.15, every=1):
    ph = W_.d / W_.cyc; k = np.floor(ph * 2); idx = np.where(np.diff(k) > 0)[0]
    for j, i in enumerate(idx):
        t = i * W_.dt - .5
        if t0 < t < t1 and W_.w[i] > .3 and j % every == 0: K(f'footstep0{(j * 3) % 10}', t, g * W_.w[i], xf(t), rate, 2400)
# tiptoes (very soft), the CREAK, the walk back
steps(V.WK, V.kid_x, 0, 2.8, .1, 1.35); K('creak2', V.CREAK, .5, 330, .8, 2500); K('creak1', V.CREAK + .25, .25, 330, .7, 2200)
steps(V.WK, V.kid_x, 4.6, 5.8, .16, 1.2)
# cast (whoosh), the hook lands, the reel (one smooth whirr), the present slides, the STOMP, the line snaps
whoosh(V.CAST, .7, .25, 600, 300, 1400); K('click2', V.HOOK, .25, V.TREE - 175, 1.0, 3000)
q = tt(V.STOMP - V.REEL0); y = noise(V.STOMP - V.REEL0, 300, 1100) * (.6 + .4 * np.sin(2 * math.pi * 1.8 * q)) * np.sin(math.pi * q / (V.STOMP - V.REEL0)) ** .6; put(y / np.abs(y).max(), V.REEL0, .14, -110)
K('cardSlide3', V.REEL0 + .1, .3, 1000, .8, 2500); K('cardSlide5', V.REEL0 + .7, .25, 800, .8, 2500)
thump(V.STOMP, 75, .7, V.GIFTX, .45); K('bookPlace1', V.STOMP, .5, V.GIFTX, .8, 2500); K('click4', V.STOMP + .25, .2, -60, 1.3, 2500)
K('bookPlace3', 10.0, .3, -60, 1.1, 2500)
# the walking box: cardboard shuffles, the POP, Dad stands, the box tips over, the kid stomps back
for j in range(int((V.BOX1 - V.BOX0) / .5)): K(('cardShove1', 'cardShove2', 'cardShove3')[j % 3], V.BOX0 + .5 * j, .22, V.kid_x(V.BOX0 + .5 * j), 1.0, 2200)
K('cloth2', 11.9, .3, V.CHAIR); steps(V.WD, V.dad_x, 11.9, 12.8, .18)
K('cardOpenPackage2', V.POP, .3, V.BOXX, 1.0, 2500); K('cloth3', V.POP, .25, V.BOXX)
whoosh(V.PUT, .35, .18, V.BOXX, 300, 1200); thump(V.PUT + .4, 110, .3, 200, .2); thump(V.PUT + .45, 70, .4, V.BOXX - 100, .35); K('cardShove4', V.PUT + .45, .3, V.BOXX - 100, .8, 2200)
steps(V.WK, V.kid_x, 16.2, 17.2, .2, 1.05); steps(V.WD, V.dad_x, 15.9, 16.7, .18); K('cloth4', 16.6, .3, V.CHAIR)
# the present: pick up, SHAKE (a soft rattle), RRRIP, the lean back, the tip
K('cloth1', V.PICK, .25, V.CHAIR - 80); K('diceThrow2', V.SHAKE, .3, V.CHAIR - 70, .9, 2500); K('dieShuffle2', V.SHAKE + .25, .25, V.CHAIR - 70, .9, 2500)
K('cardOpenPackage1', V.RIP, .55, V.CHAIR - 70, .9, 3000)
K('creak3', V.LEAN + .1, .35, V.CHAIR, .75, 2200); K('creak1', V.TIP, .4, V.CHAIR, .6, 2000); thump(V.TIP + .3, 70, .5, V.CHAIR + 120, .4)
# the tower wobbles, comes down box by box, the ornament, the star whirl
K('creak2', V.TIP + .1, .2, V.TOWER, 1.2, 2200)
for i in range(5): t0 = V.FALL + .04 * (4 - i) + .35 + .06 * (4 - i); thump(t0, 95 + 15 * i, .35 - .03 * i, V.CHAIR - 100 + 60 * i, .25); K(('bookPlace1', 'bookPlace2', 'bookPlace3', 'cardShove2', 'cardPlace1')[i], t0, .3, V.CHAIR - 100 + 60 * i, 1.0, 2500)
K('chipLay1', V.TIP + .75, .25, V.TREE + 200, .9, 3000); K('chipLay2', V.TIP + .95, .15, V.TREE + 260, .9, 3000)
q = tt(1.0); y = noise(1.0, 250, 1100) * np.sin(math.pi * q / 1.0) ** 1.5; put(y / np.abs(y).max(), V.TIP + .2, .15, V.TREE)
# FLASH: shutter click + a soft rising whine; Mom on the stairs; DONG; the kid runs into the pile
K('switch2', V.FLASH - .05, .45, -110, 1.0, 3500); q = tt(.5); y = np.sin(2 * math.pi * (700 * q + 500 * q * q)) * np.exp(-q * 6) * np.minimum(1, q / .02); put(y * .5, V.FLASH, .12, -110)
steps(V.WM, V.mom_x, V.MOM0, V.MOM0 + 1.2, .16, 1.0)
tone(V.DONG, 392, .5, V.CLOCK[0], 2.4, 1.2); tone(V.DONG, 196, .3, V.CLOCK[0], 2.4, 1.0)
steps(V.WK, V.kid_x, V.RUN, V.RUN + 1.1, .2, 1.2); thump(V.RUN + 1.25, 100, .3, 470, .25); K('cardShove3', V.RUN + 1.25, .3, 470, .9, 2200); K('cardPlace2', V.RUN + 1.35, .2, 500, 1.0, 2500)
# ============================================================ room + mix
def verb(x, dur, decay, lp, pre):
    q = tt(dur); ir = np.stack([flt(rng.normal(0, 1, len(q)), lp) * np.exp(-q * decay) * np.minimum(1, q / pre) for _ in (0, 1)], 1); r_ = np.random.default_rng(3)
    for c in (0, 1):
        for _ in range(9): ir[int(r_.uniform(.006, .05) * SR), c] += r_.uniform(-1, 1) * 12 * np.abs(ir).mean()
    ir /= np.sqrt((ir ** 2).sum(0)); return np.stack([fftconvolve(x[:, c], ir[:, c])[:len(x)] for c in (0, 1)], 1)
f = fx[:n] + .16 * verb(fx, .5, 10, 3600, .004)[:n]; m = mu[:n] + .3 * verb(mu, 1.5, 3.2, 4200, .012)[:n]; m = flt(m, 45, 'high')
f /= np.percentile(np.abs(f), 99.9); m /= np.percentile(np.abs(m), 99.9); env = flt(np.abs(f).max(1), 9); duck = 1 - .35 * np.clip(env / .22, 0, 1)
x = .5 * f + .42 * m * duck[:, None]; x = flt(x, 7000, 'low', 1); x = x - .55 * flt(x, (2000, 5200), 'band', 1); x = np.tanh(x * 1.1); x /= np.abs(x).max() / .9; k = int(.05 * SR); x[-k:] *= np.linspace(1, 0, k)[:, None]
with wave.open('out/seven_raw.wav', 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype(np.int16).tobytes())
P = np.abs(np.fft.rfft(x[:, 0])) ** 2; fr = np.fft.rfftfreq(n, 1 / SR); sh = lambda a, b: round(100 * P[(fr > a) & (fr < b)].sum() / P.sum(), 2); print('share % <200', sh(0, 200), '200-2k', sh(200, 2000), '2-5k', sh(2000, 5000), '5k+', sh(5000, 24000))
rm = lambda y: [round(20 * math.log10(np.sqrt((y[int(a * SR):int((a + 1.24) * SR)] ** 2).mean()) + 1e-9)) for a in np.arange(0, T * F - 1, 1.24)]; print('mix ', rm(x))
