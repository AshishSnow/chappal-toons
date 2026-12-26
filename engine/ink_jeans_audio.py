"""Sound for ink_jeans. Score: our own small-orchestra arrangement on Bizet's Habanera (Carmen, 1875, public domain), written to the gags and played
by the FluidR3 sound font (MIT). The tune stops one note early on the bite, one second of silence, PING!!; the last bar leads back into bar 1 (loop).
Object sounds only, no voices."""
import numpy as np, subprocess, wave, glob, math, mido
from scipy.signal import butter, sosfilt, fftconvolve
import ink_jeans as V
SR = 48000; T = V.T; n = int(T * SR); rng = np.random.default_rng(8)
flt = lambda x, f, k='low', o=2: sosfilt(butter(o, f, k, fs=SR, output='sos'), x, axis=0)
# ============================================================ score
EV = []; PIZZ, BASS, BSN, CLA, MAR, TRE, TIM, HRN = range(8); PROG = [45, 32, 70, 71, 12, 44, 47, 60]
def nt(ch, t, d, p, v): EV.append((t, mido.Message('note_on', channel=ch, note=p, velocity=int(v)))); EV.append((t + d, mido.Message('note_off', channel=ch, note=p)))
def ost(t, root=38, v=62, major=False, beats=4):
    th = 66 if major else 65
    for i, (o, p) in enumerate(((0, root), (.6, 57), (.8, th), (1.2, 57))[:beats]):
        nt(PIZZ, t + o, .25, p, v - 6 * (i > 0)); 
        if i == 0: nt(BASS, t, .5, root, v)
        if i == 2: nt(PIZZ, t + o, .25, 62, v - 14)
def mel(ch, t, seq, v, tr=0):
    for d, p in seq:
        if p: nt(ch, t, d * .86, p + tr, v)
        t += d
A = [(.4, 74), (.4, 73), (.267, 72), (.133, 72), (.4, 71)]; B = [(.4, 70), (.8, 69), (.4, 0)]; A2 = [(.4, 69), (.4, 68), (.267, 67), (.133, 67), (.4, 66)]
for k in range(3): ost(1.6 * k, v=58)
mel(CLA, 0, A + B, 62, -12); mel(BSN, 0, A + B, 58, -24); mel(CLA, 3.2, A2[:3], 60, -12); mel(BSN, 3.2, A2[:3], 56, -12)
for i in range(11): nt(TRE, 4.4 + i * .18, .19, 57 + i, 40 + 4 * i); nt(PIZZ, 4.4 + i * .18, .1, 45 + i, 40 + 3 * i)                               # the breath: a chromatic climb
nt(BSN, V.BLOOP + .02, .30, 45, 78); nt(BSN, V.BLOOP + .30, .28, 41, 70); nt(BSN, V.BLOOP + .56, .5, 38, 64)                                            # ...and down it falls
for i, t in enumerate(np.concatenate([np.arange(7.3, 8.3, .2), np.arange(8.3, 8.9, .1)])): nt(BASS, t, .1, 38 if i % 2 == 0 else 45, 50 + 2.4 * i); nt(PIZZ, t, .1, 50 if i % 2 == 0 else 57, 44 + 2.4 * i)
for i, p in enumerate((62, 64, 65, 67, 69, 71, 73)): nt(PIZZ, 8.95 + i * .062, .08, p, 70)
nt(TIM, V.HIT, .5, 38, 88); nt(PIZZ, V.CLICK, .3, 74, 84); nt(PIZZ, V.CLICK, .3, 66, 74)
for k in range(2): ost(10.4 + 1.6 * k, major=True, v=54, beats=4 if k == 0 else 2)                                                                     # "Perfect. Fit." in proud D major
mel(CLA, 10.4, [(.4, 69), (.4, 74), (.6, 78), (.2, 76)], 62, -12); mel(HRN, 12.0, [(.5, 74)], 48, -12)
for i, s in enumerate(V.STEPS): nt(PIZZ, s + .14, .14, 57 + i, 66); nt(BSN, s + .14, .12, 45 + i, 56)                                                   # penguin steps
for k, t in enumerate((14.4, 16.0)): ost(t, v=48, beats=4 if k == 0 else 3)
mel(CLA, 14.4, A, 50, -12); mel(CLA, 16.0, [(.4, 70), (.4, 69), (.35, 69), (.3, 73)], 46, -12)                                                         # stops on the leading note: unfinished
for t, p in ((V.PING, 74), (V.R1, 77), (V.R2, 81), (V.R3, 73), (V.CATCH, 74)): nt(MAR, t, .3, p, 84); nt(PIZZ, t, .2, p - 12, 84)
q = np.arange(V.PING + .1, V.CATCH - .05, .07); [nt(PIZZ, t, .06, 62 + int(7 * abs(math.sin(i * .8))), 60) for i, t in enumerate(q)]; nt(TIM, V.CATCH, .4, 38, 80); nt(BASS, V.CATCH, .4, 38, 84)
ost(20.4, v=58); mel(BSN, 20.4, A, 66, -12); ost(22.0, major=True, v=66); mel(CLA, 22.1, [(.3, 69), (.3, 74), (.45, 78), (.45, 81)], 74, -12); mel(HRN, 22.1, [(.6, 66), (.9, 69)], 56)
ost(23.6, v=56); mel(BSN, 23.6, A, 62, -12); [nt(TRE, 24.95 + i * .1, .11, 62 + i * 2, 52 + 5 * i) for i in range(6)]; nt(PIZZ, 25.2, .2, 45, 66); nt(PIZZ, 25.4, .15, 49, 70); nt(CLA, 25.2, .36, 61, 60)
mid = mido.MidiFile(ticks_per_beat=480); tr = mido.MidiTrack(); mid.tracks.append(tr); tr.append(mido.MetaMessage('set_tempo', tempo=500000))
PAN = [44, 64, 78, 52, 60, 40, 72, 84]
for ch, p in enumerate(PROG): tr.append(mido.Message('program_change', channel=ch, program=p)); tr.append(mido.Message('control_change', channel=ch, control=10, value=PAN[ch])); tr.append(mido.Message('control_change', channel=ch, control=91, value=46))
last = 0
for t, m in sorted(EV, key=lambda e: (e[0], e[1].type == 'note_on')): k = int(round((t + .05) * 960)); tr.append(m.copy(time=k - last)); last = k
mid.save('out/jeans.mid'); subprocess.run('fluidsynth -ni -g 0.6 -r 48000 -F out/jeans_mus.wav /usr/share/sounds/sf2/FluidR3_GM.sf2 out/jeans.mid'.split(), check=True, capture_output=True)
raw = subprocess.run('ffmpeg -nostdin -v error -i out/jeans_mus.wav -f f32le -ac 2 -ar 48000 -'.split(), capture_output=True, check=True).stdout
mu = np.frombuffer(raw, np.float32).reshape(-1, 2)[int(.05 * SR):]; mu = np.vstack([mu, np.zeros((n, 2))])[:n].copy(); mu = flt(mu, 4200)
i0, i1 = int((V.BITE + .02) * SR), int((V.PING - .01) * SR); mu[i0:i1] *= np.exp(-np.arange(i1 - i0) / SR * 16)[:, None]                                  # real silence before the PING
# ============================================================ object sounds
fx = np.zeros((n + 2 * SR, 2)); _c = {}
def ken(name, rate=1.0, lp=5000):
    if name not in _c: _c[name] = np.frombuffer(subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-i', f'sfx_lib/kenney/{name}.ogg', '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True).stdout, np.float32)
    x = _c[name]; x = flt(np.interp(np.arange(0, len(x), rate), np.arange(len(x)), x), lp); return x / (np.abs(x).max() + 1e-9)
def put(x, t, g, wx=40):
    cam = V.camera(min(max(t, 0), T)); pan = max(-.7, min(.7, (wx - cam.cx) * cam.z / 640)); i = int(max(0, t) * SR); x = x[:len(fx) - i]; a = (pan * .85 + 1) * math.pi / 4; fx[i:i + len(x), 0] += x * g * math.cos(a) * 1.3; fx[i:i + len(x), 1] += x * g * math.sin(a) * 1.3
tt = lambda d: np.arange(int(d * SR)) / SR; nz = lambda d, lo, hi: flt(rng.normal(0, 1, int(d * SR)), (lo, hi), 'band'); nrm = lambda y: y / np.abs(y).max()
def thump(t, f, g, x=40, d=.4): q = tt(d); put(np.sin(2 * math.pi * (f * q + f * .035 * (1 - np.exp(-30 * q)))) * np.exp(-q * 11) * np.minimum(1, q / .003), t, g, x)
def whoosh(t, d, g, x=40, lo=250, hi=1300): q = tt(d); put(nrm(nz(d, lo, hi) * np.sin(math.pi * q / d) ** 2), t, g, x)
def glide(t, d, f0, f1, g, x=40, wob=0, wf=11, dec=5):
    q = tt(d); f = f0 * (f1 / f0) ** (q / d) * (1 + wob * np.sin(2 * math.pi * wf * q) * np.exp(-q * 3)); ph = 2 * math.pi * np.cumsum(f) / SR; put((np.sin(ph) + .25 * np.sin(2 * ph)) * np.exp(-q * dec) * np.minimum(1, q / .006), t, g, x)
def creak(t, d, g, f=95): q = tt(d); ph = np.cumsum(f * (1 + .35 * np.sin(q * 5) + .2 * q)) / SR; y = flt(np.maximum(0, np.sin(2 * math.pi * ph)) ** 12 * (1 + .3 * rng.normal(0, 1, len(q))), (260, 1300), 'band'); put(nrm(y * np.sin(math.pi * q / d) ** .6), t, g)   # tight denim
K = lambda name, t, g, x=40, r=1., lp=4000: put(ken(name, r, lp), t, g, x)
for t0, d, h in V.HOPS: K('cloth%d' % (1 + int(t0 * 7) % 4), t0, .10); thump(t0 + d, 95, .2 * h / 50, 40, .25); K('footstep0%d' % (int(abs(t0) * 9) % 9), t0 + d, .12, 40, .9, 2200)
q = tt(.62); put(nrm(nz(.62, 350, 1500) * (q / .62) ** 1.6 * np.minimum(1, (.62 - q) / .05)), V.INH - .02, .20); creak(5.05, .5, .12, 80); creak(5.75, .62, .17, 100)
glide(V.BLOOP, .75, 260, 62, .55, wob=.22, wf=9, dec=4.2); thump(V.BLOOP + .02, 75, .4); K('cloth4', V.BLOOP, .2); glide(V.BLOOP + .3, .3, 120, 80, .16, wob=.2)
for t in np.arange(V.RUN, V.HIT - .04, .11): K('footstep0%d' % (int(t * 9) % 9), t, .17, V.kid_x(t), 1.35, 2600)
K('cloth2', V.GOT + .8, .07, -300); thump(V.HIT, 82, .6, -60, .5); K('cloth3', V.HIT, .25, -60); glide(V.HIT + .15, .55, 95, 330, .30, -120, .16, 12, 4); K('metalLatch', V.CLICK, .34, 40, 1.0, 3400); thump(V.HIT + .55, 110, .2, -262, .25); K('footstep04', V.HIT + .55, .16, -262)
creak(10.1, .35, .1, 110)
for i, s in enumerate(V.STEPS): K('footstep0%d' % (i + 1), s + .2, .13, 60, .95, 2200); creak(s + .02, .22, .12, 88 + 9 * i)
K('cloth1', V.TAKE, .09, -80); q = tt(.12); [put(nrm(nz(.12, 700, 2300) * np.exp(-q * 40)), V.BITE + d, g, 30) for d, g in ((0, .2), (.07, .11), (.13, .07))]                                     # crunch
creak(V.BITE + .55, .4, .10, 78); creak(V.PING - .12, .13, .16, 130)
q = tt(1.1); put((np.sin(2 * math.pi * 1174 * q) + .5 * np.sin(2 * math.pi * 1174 * 1.51 * q) * np.exp(-q * 9)) * np.exp(-q * 6) * np.minimum(1, q / .002), V.PING, .34); thump(V.PING, 110, .5); glide(V.PING + .02, .6, 230, 66, .36, wob=.2, wf=8); whoosh(V.PING, .24, .2, 200, 400, 1700)
for t, x, nm, f in ((V.R1, 350, 'chipsStack3', 430), (V.R2, -60, 'bookPlace2', 300), (V.R3, -230, 'chipsStack1', 380)): K(nm, t, .24, x, .9, 3200); thump(t, f, .18, x, .14); whoosh(t + .02, .24, .13, x, 400, 1600)
K('dropLeather', V.CATCH, .32, -380, 1.2, 3000); thump(V.CATCH, 150, .26, -380, .2); K('creak1', V.R3 + .15, .06, -230, 1., 1800); [K('footstep0%d' % i, V.PING + .45 + .3 * i, .11, -560, 1., 2200) for i in range(3)]
K('cloth4', V.TRY - .25, .2, -470); whoosh(V.THROW - .05, .72, .34, -200, 180, 900); K('clothBelt', V.THROW, .16, -400)
# ============================================================ room + mix: fixed gain, no pumping
def verb(x, dur, dec): q = tt(dur); ir = np.stack([flt(rng.normal(0, 1, len(q)), 3400) * np.exp(-q * dec) for _ in (0, 1)], 1); ir /= np.sqrt((ir ** 2).sum(0)); return np.stack([fftconvolve(x[:, c], ir[:, c])[:len(x)] for c in (0, 1)], 1)
f = fx[:n] + .12 * verb(fx, .4, 12)[:n]; m = mu / np.percentile(np.abs(mu), 99.7); env = flt(np.abs(f).max(1), 8); m *= (1 - .4 * np.clip(env / .2, 0, 1))[:, None]
x = .62 * f + .40 * m; x = flt(flt(x, 40, 'high'), 7000, 'low', 1); x *= np.clip(.5 + np.arange(n) / SR / 1.6, 0, 1)[:, None]; x = np.tanh(x * 1.05); x /= np.abs(x).max() / .9; k = int(.02 * SR); x[-k:] *= np.linspace(1, 0, k)[:, None]
with wave.open('out/jeans_raw.wav', 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype(np.int16).tobytes())
P = np.abs(np.fft.rfft(x[:, 0])) ** 2; fr = np.fft.rfftfreq(n, 1 / SR); print('2-5k share %', round(100 * P[(fr > 2000) & (fr < 5000)].sum() / P.sum(), 2))
print([round(20 * math.log10(np.sqrt((x[int(a * SR):int((a + .8) * SR)] ** 2).mean()) + 1e-6)) for a in np.arange(0, T - .8, .8)]); print('music peak s', {round(t, 1): round(float(np.abs(mu[int(t * SR):int((t + .4) * SR)]).max()), 3) for t in (0, 5, 7, 11, 14.5, 18.1, 18.7, 21, 22.3, 24)})
