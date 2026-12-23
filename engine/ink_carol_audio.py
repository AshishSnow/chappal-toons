"""Sound for ink_carol. Score: sampled orchestra (FluidR3 GM soundfont, MIT licence). A NEW original tune runs under everything:
a tiptoe 'hide-and-hush' theme in F (pizzicato walking bass + staccato clarinet, soft celesta answers) that thins to a pizz pulse
whenever the carolers sing and swells back between verses. The carolers are a soft choir-aah trio singing two public-domain
carols (Deck the Halls - Welsh trad.; the 'Gloria' climb from Angels We Have Heard on High - French trad.): fa-la-la on the porch,
the full verse at the window, the climb that CRACKS (pitch bend), one bar of near-silence, then Dad's held high F (solo voice-oohs,
doubled by horn + rising strings) and the cascade down. Applause = a soft filtered swell, BANG = low thump + door, 'ENCORE' in the
choir, Dad's timid '...fa la la?' on bassoon answered by the choir's last chord. Lines are 'spoken' by instruments
(Dad bassoon, kid flute, Mom english horn), whispers soft. Foley: Kenney CC0 + soft designed sounds; no noise beds."""
import numpy as np, subprocess, wave, glob, math, random
import mido
from scipy.signal import butter, sosfilt, fftconvolve
import ink_carol as V
SR = 48000; F = V.SLOWF; T = V.T; n = int(T * F * SR); rng = np.random.default_rng(29); SF = '/usr/share/sounds/sf2/FluidR3_GM.sf2'
flt = lambda x, f, k='low', o=2: sosfilt(butter(o, f, k, fs=SR, output='sos'), x, axis=0)
lerp = V.lerp
INS = {}; PRG = dict(pizz=45, cl=71, cel=8, str=48, trem=44, harp=46, bsn=70, fl=73, eh=69, choir=52, voo=53, hn=60, timp=47, ab=32, tba=58)
PAN = dict(pizz=50, cl=72, cel=40, str=58, trem=52, harp=38, bsn=74, fl=60, eh=56, choir=34, voo=64, hn=50, timp=64, ab=66, tba=80)
def N(i, t, m, d=.2, v=80, bend=None): INS.setdefault(i, []).append((max(0, t * F), m, d * F, int(min(118, v * .85)), bend))
def chord(i, t, ms, d=.3, v=80, roll=0): [N(i, t + roll * k, m, d, v) for k, m in enumerate(ms)]
B = .4                                                                          # one beat (150 bpm story time, ~115 on screen)
# ---- the original tiptoe theme (clarinet) + its walking pizz bass
TIP = [(0, 65, .45), (1, 69, .45), (2, 72, .45), (3, 69, .22), (3.5, 70, .22), (4, 69, .45), (5, 65, .45), (6, 64, .45), (7, 60, .45),
       (8, 62, .45), (9, 65, .45), (10, 69, .45), (11, 67, .22), (11.5, 65, .22), (12, 64, .45), (13, 60, .45), (14, 65, 1.2)]
WALK = [[41, 48, 45, 48], [38, 45, 41, 45], [34, 41, 38, 41], [36, 43, 40, 43]]          # F  Dm  Bb  C
def tiptoe(t0, t1, v=60, tune=True, cel=True):
    k = 0
    while t0 + k * B < t1 - .05:
        t = t0 + k * B; bar = (k // 4) % 4
        if k % 2 == 0 or not tune: N('pizz', t, WALK[bar][k % 4], .25, v + 4)
        if cel and k % 8 == 6: N('cel', t + .1, (72, 69, 70, 67)[(k // 8) % 4], .3, v - 22)
        k += 1
    if tune:
        L = 16 * B; r = 0
        while t0 + r * L < t1 - .2:
            for b, m, d in TIP:
                t = t0 + r * L + b * B
                if t < t1 - .1: N('cl', t, m, d * B * 1.4, v - 6)
            r += 1
def pulse(t0, t1, roots, v=52):
    """the theme thinned to a soft pizz pulse under the singing (roots follow the carol)"""
    k = 0
    while t0 + k * 2 * B < t1 - .05: N('pizz', t0 + k * 2 * B, roots[k % len(roots)], .22, v); k += 1
# ---- the carols (public domain): Deck the Halls in F, three voices (choir aahs) in thirds
DECK_A = [(0, 72, 1.5), (1.5, 70, .5), (2, 69, 1), (3, 67, 1), (4, 65, 1), (5, 67, 1), (6, 69, 1), (7, 65, 1)]
DECK_B = [(0, 67, .5), (.5, 69, .5), (1, 70, .5), (1.5, 67, .5), (2, 69, 1.5), (3.5, 67, .5), (4, 65, 1), (5, 64, 1), (6, 65, 2)]
def sing(t0, mel, v=58, harm=True):
    for b, m, d in mel:
        t = t0 + b * B; N('choir', t, m, d * B * .95, v)
        if harm: N('choir', t, m - (4 if m in (69, 72, 64) else 3), d * B * .95, v - 8)
sing(.4, DECK_B, 56); pulse(.4, 3.6, [36, 41, 36, 41], 50)                                  # porch: fa la la...
N('choir', 3.6, 65, .3, 40, (0, -1)); tiptoe(3.6, 6.6, 58)                                     # KNOCK KNOCK, they shuffle off; the theme comes back
for i in range(3): N('pizz', V.FACES + .22 * i + .05, (60, 64, 67)[i], .15, 66); N('harp', V.FACES + .22 * i + .05, (72, 76, 79)[i], .2, 40)   # boing boing boing (faces)
sing(6.6, DECK_A, 58); sing(6.6 + 8 * B, DECK_B, 60); pulse(6.6, 13.0, [41, 41, 41, 36, 36, 41, 36, 41], 50)
N('bsn', 8.0, 53, .3, 44); N('cl', 10.3, 77 - 12, .2, 46); N('cl', 10.55, 76 - 12, .2, 46)         # small hush figures under the verse
# the climb: Glo-o-o-o... -> CRACK
for k, m in enumerate((72, 74, 76)): N('choir', V.GLO + .45 * k, m, .45, 60 + 4 * k); N('choir', V.GLO + .45 * k, m - 4, .45, 52 + 4 * k)
N('choir', V.GLO + 1.35, 77, V.CRACK - V.GLO - 1.35 + .1, 70); N('choir', V.GLO + 1.35, 73, V.CRACK - V.GLO - 1.35 + .1, 60)
N('choir', V.CRACK, 77, .7, 62, (0, -2.5)); N('choir', V.CRACK + .05, 72, .5, 50, (0, -3)); N('bsn', V.CRACK + .2, 53, .5, 46, (0, -1.5))
chord('trem', V.GLO, [53, 57, 60], V.CRACK - V.GLO, 40); pulse(V.GLO, V.CRACK, [41, 43, 45, 46], 48)
# the quiet beat: one held low F, a clock-like pizz (2 per second), Dad's twitch on the celesta
N('ab', V.CRACK + .9, 41, 1.6, 50); [N('pizz', V.CRACK + .9 + .5 * j, 60, .1, 34) for j in range(3)]; N('cel', 15.9, 77 - 12, .15, 34); N('cel', 16.1, 77 - 12, .15, 30)
# DAD'S HIGH NOTE: held F5 (voice oohs + horn), strings rise under it, then the cascade down
J = V.JUMP + .05
N('voo', J, 77, 1.25, 74, (0, 0)); N('hn', J, 65, 1.25, 54); chord('str', J, [53, 60, 65, 69], 1.25, 58); N('timp', J, 41, .4, 70); N('ab', J, 29, 1.2, 64)
for j in range(10): N('trem', J + .12 * j, 60 + j, .2, 44 + 2 * j)
for k, m in enumerate((76, 74, 72, 70, 69, 67)): N('voo', J + 1.3 + .16 * k, m, .16, 66); N('harp', J + 1.3 + .16 * k, m - 12, .2, 46)
N('voo', J + 2.3, 67, .3, 60); N('voo', J + 2.6, 65, .7, 62); chord('str', J + 2.3, [53, 57, 60, 65], 1.0, 54); chord('hn', J + 2.6, [53, 57, 60], .6, 50)
# the star spins, the ornament falls (pizz 'tink' + bounces), the cat
N('harp', 17.0, 79, .3, 40); N('pizz', 17.6, 72, .1, 56); N('pizz', 17.78, 72, .1, 46); N('pizz', 17.92, 72, .1, 38)
# applause swell + the choir's happy chord; the theme comes back
chord('choir', V.CHEER, [65, 69, 72], .7, 56); tiptoe(19.0, 20.0, 50, False, False)
# BANG -> ENCORE!! (choir) -> Mom's whisper -> '...fa la la?'
N('tba', V.BANG, 29, .3, 76); N('timp', V.BANG, 36, .4, 74); chord('str', V.BANG + .02, [48, 55, 60, 64], .35, 64)
tiptoe(20.2, 22.8, 54, True, True)
N('choir', V.ENC + .1, 67, .25, 66); N('choir', V.ENC + .4, 72, .6, 70); N('choir', V.ENC + .1, 64, .25, 58); N('choir', V.ENC + .4, 69, .6, 62)
pulse(22.8, 24.0, [41, 36, 41], 46); chord('str', 22.3, [53, 57, 60], 1.6, 36)
for k, (m, d) in enumerate(((55, .25), (57, .25), (58, .6))): N('bsn', 24.05 + .32 * k, m, d, 48)              # ...fa la la?
chord('choir', 25.0, [60, 65, 69, 72], .7, 54); chord('pizz', T - .25, [41, 48, 53], .2, 56); N('cel', T - .2, 77 - 12, .3, 34)
VO = dict(MOM=('eh', 64), KID=('fl', 72), DAD=('bsn', 50)); r = random.Random(4)
WHISPER = {'KID': (6.9, 8.4), 'DAD': (8.6, 10.1), 'MOM': (10.55, 12.05)}
for who, t0, d, o in V.LINES:
    if who == 'DAD' and t0 > 23.9: continue                                                  # '...fa la la?' is sung on the bassoon above
    q = t0; i, m = VO[who]; wh = (who == 'MOM' and t0 > 22) or any(w == who and a <= t0 <= b for w, (a, b) in WHISPER.items())
    for j, (a, b) in enumerate(zip(d, o)): last = j == len(d) - 1; N(i, q, m + round(5 * b) + r.choice((-2, 0, 2)) - 3 * wh, a * .92, (36 if wh else 46) + 18 * min(1, b), (-1.2, 1.5 if b > 1 else -2.5 if last else .4)); q += a + .03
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
GAIN = dict(pizz=1.3, cl=1.0, cel=1.2, str=.8, trem=.6, harp=1.0, bsn=1.8, fl=.8, eh=1.3, choir=1.25, voo=1.5, hn=.7, timp=.9, ab=2.0, tba=1.1)
mu = sum(flt(S[k], 4200 if k in ('cl', 'fl', 'cel', 'eh', 'choir', 'voo') else 7000) * g for k, g in GAIN.items() if k in S)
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
# DING-DONG (two soft bells, 1 kHz and below), lamp click, Dad's sneaky run
bell(0.0, 659, .4, V.WALL0); bell(.42, 523, .38, V.WALL0, 1.6)
K('switch3', V.CLICK, .4, V.LAMP, 1.0, 3000)
w, xf = V.WD, V.dad_x; ph = w.d / w.cyc; k = np.floor(ph * 2); idx = np.where(np.diff(k) > 0)[0]
for j, i in enumerate(idx):
    t = i * w.dt - .5
    if 0 < t < T - .05 and w.w[i] > .3: K(f'footstep0{(j * 3) % 10}', t, .22 * w.w[i], xf(t), 1.15, 2400)
K('cloth2', V.RUN1, .3, V.DX1); K('cloth4', V.RUN1 + .25, .2, V.DX1)
# KNOCK KNOCK, the carolers shuffle off in the snow
knock(V.KNOCK, .55, V.WALL0); knock(V.KNOCK + .45, .55, V.WALL0)
for j in range(3): K('cloth' + str(1 + j), 4.7 + .45 * j, .18, -320 - 80 * j)
# faces on the glass (soft squeaks = slides), Dad yanks the kid down, the pillow
K('cardSlide2', 7.0, .25, 860); K('cardSlide6', 7.4, .22, 700); K('cloth1', 8.55, .3, V.KX)
for j in range(4): K('cloth' + str(1 + j % 4), V.SHOES0 + .5 * j, .16, V.KX)
K('cloth3', V.PILLOW, .3, 560); whoosh(V.PDROP, .3, .2, 750, 300, 1200); thump(V.PDROP + .3, 90, .35, V.KX, .25); K('cloth2', V.PDROP + .3, .35, V.KX)
# the jump, the star whirl, the ornament, the cat
whoosh(V.JUMP - .05, .3, .3, V.DX1, 250, 1300); K('cloth4', V.JUMP, .3, V.DX1)
q = tt(1.1); y = noise(1.1, 250, 1100) * np.sin(math.pi * q / 1.1) ** 1.5; put(y / np.abs(y).max(), 17.0, .22, V.TREE)
K('chipLay1', 17.6, .3, V.TREE + 230, .9, 3000); K('chipLay2', 17.78, .18, V.TREE + 200, .9, 3000)
q = tt(.8); y = noise(.8, 120, 600) * np.exp(-q * 3); put(y / np.abs(y).max(), 17.7, .15, 1380)
K('cloth1', 16.95, .3, V.SOFA[1]); whoosh(16.98, .45, .25, 1300, 300, 1400); thump(17.45, 120, .25, 1500, .2); K('footstep04', 17.6, .15, 1700, 1.6, 2400); K('footstep07', 18.05, .12, 2000, 1.6, 2400)
swell(V.CHEER, 1.0, .35, 860)
# BANG, the carolers march in, the hat-less end
thump(V.BANG, 80, .8, V.WALL1, .5); K('doorOpen_1', V.BANG - .05, .5, V.WALL1, 1.0, 3500); K('doorClose_2', V.BANG + .05, .35, V.WALL1, .8, 3000)
for j in range(4): K(f'footstep0{(j * 3) % 10}', V.BANG + .25 + .45 * j, .22, lerp(-200, 250, j / 3), 1.1, 2600)
swell(V.ENC, .7, .2, 215); K('cloth3', 22.2, .2, V.MX); K('cloth1', 23.65, .3, V.MX); K('cloth2', 23.7, .3, V.KX)
# ============================================================ room + mix
def verb(x, dur, decay, lp, pre):
    q = tt(dur); ir = np.stack([flt(rng.normal(0, 1, len(q)), lp) * np.exp(-q * decay) * np.minimum(1, q / pre) for _ in (0, 1)], 1); r_ = np.random.default_rng(3)
    for c in (0, 1):
        for _ in range(9): ir[int(r_.uniform(.006, .05) * SR), c] += r_.uniform(-1, 1) * 12 * np.abs(ir).mean()
    ir /= np.sqrt((ir ** 2).sum(0)); return np.stack([fftconvolve(x[:, c], ir[:, c])[:len(x)] for c in (0, 1)], 1)
f = fx[:n] + .16 * verb(fx, .5, 10, 3600, .004)[:n]; m = mu[:n] + .3 * verb(mu, 1.5, 3.2, 4200, .012)[:n]; m = flt(m, 45, 'high')
f /= np.percentile(np.abs(f), 99.9); m /= np.percentile(np.abs(m), 99.9); env = flt(np.abs(f).max(1), 9); duck = 1 - .35 * np.clip(env / .22, 0, 1)
x = .5 * f + .42 * m * duck[:, None]; x = flt(x, 7000, 'low', 1); x = x - .55 * flt(x, (2000, 5200), 'band', 1); x = np.tanh(x * 1.1); x /= np.abs(x).max() / .9; k = int(.05 * SR); x[-k:] *= np.linspace(1, 0, k)[:, None]
with wave.open('out/carol_raw.wav', 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype(np.int16).tobytes())
P = np.abs(np.fft.rfft(x[:, 0])) ** 2; fr = np.fft.rfftfreq(n, 1 / SR); sh = lambda a, b: round(100 * P[(fr > a) & (fr < b)].sum() / P.sum(), 2); print('share % <200', sh(0, 200), '200-2k', sh(200, 2000), '2-5k', sh(2000, 5000), '5k+', sh(5000, 24000))
rm = lambda y: [round(20 * math.log10(np.sqrt((y[int(a * SR):int((a + 1.24) * SR)] ** 2).mean()) + 1e-9)) for a in np.arange(0, T * F - 1, 1.24)]; print('mix ', rm(x))
