"""Sound for ink_batt (batteries). Score: sampled orchestra (FluidR3 GM soundfont, MIT licence). A NEW original tune runs under
everything: a bouncy toy-soldier MARCH in F (2/4, marimba lead low-passed, tuba oom-pah, pizzicato off-beats, soft string pads) that
freezes when Mom clicks the dead remote, droops with the clock hands, doubles its speed (clarinet lead) for the sprints across the
house, swells with horns when the robot comes alive, marches on with the robot and tumbles down with the battery avalanche.
Lines are 'spoken' by instruments (Dad bassoon, kid clarinet, Mom english horn). Foley: Kenney CC0 + soft designed sounds; no beds."""
import numpy as np, subprocess, wave, glob, math, random
import mido
from scipy.signal import butter, sosfilt, fftconvolve
import ink_batt as V
SR = 48000; F = V.SLOWF; T = V.T; n = int(T * F * SR); rng = np.random.default_rng(31); SF = '/usr/share/sounds/sf2/FluidR3_GM.sf2'
flt = lambda x, f, k='low', o=2: sosfilt(butter(o, f, k, fs=SR, output='sos'), x, axis=0)
lerp = V.lerp
INS = {}; PRG = dict(pizz=45, vib=11, str=48, harp=46, bsn=70, cl=71, eh=69, timp=47, ab=32, hn=60, mrm=12, tba=58)
PAN = dict(pizz=50, vib=70, str=58, harp=40, bsn=74, cl=56, eh=48, timp=64, ab=66, hn=52, mrm=44, tba=80)
def N(i, t, m, d=.2, v=80, bend=None): INS.setdefault(i, []).append((max(0, t * F), m, d * F, int(min(118, v * .85)), bend))
def chord(i, t, ms, d=.3, v=80, roll=0): [N(i, t + roll * k, m, d, v) for k, m in enumerate(ms)]
B = .3                                                                          # one march beat (story time): bouncy 2/4 toy march in F
# ---- the original tune: a toy-soldier march (marimba + clarinet colour), tuba oom-pah, soft string pads
MEL = [(0, 65, 1), (1, 69, 1), (2, 72, 2), (4, 70, 1), (5, 69, 1), (6, 67, 2), (8, 65, 1), (9, 67, 1), (10, 69, 1), (11, 70, 1), (12, 72, 3), (15, 69, 1),
       (16, 70, 1), (17, 72, 1), (18, 74, 2), (20, 72, 1), (21, 70, 1), (22, 69, 2), (24, 67, 1), (25, 65, 1), (26, 64, 1), (27, 67, 1), (28, 65, 4)]
BARS = [(41, [57, 60]), (41, [57, 60]), (46, [58, 62]), (41, [57, 60]), (36, [58, 60]), (41, [57, 60]), (36, [55, 58]), (41, [57, 60])]   # F F Bb F C F C7 F (bars of 4 beats)
def march(t0, t1, v=58, tune=True, pad=True, lead='mrm'):
    k = 0
    while t0 + k * B < t1 - .05:
        t = t0 + k * B; bar = (k // 4) % 8; r, up = BARS[bar]
        if k % 2 == 0: N('tba', t, r - 12 * (r > 40), .2, v + 2)
        else: chord('pizz', t, up, .14, v - 12)
        if pad and k % 8 == 0: chord('str', t, [r + 12, up[0], up[1]], 8 * B * .95, v - 28)
        k += 1
    if tune:
        L = 32 * B; q = 0
        while t0 + q * L < t1 - .2:
            for b, m, d in MEL:
                t = t0 + q * L + b * B
                if t < t1 - .1: N(lead, t, m, min(d * B, t1 - t) * .9, v - 4)
            q += 1
def freeze(t, m=60, d=.9): N('str', t, m, d, 40); N('str', t, m + 6, d, 32); N('pizz', t, 41, .15, 50)
def beepboop(t, v=44): N('vib', t, 69, .12, v); N('vib', t + .16, 64, .16, v - 4)
# dead robot: two sad clicks, a droopy horn; the march starts with Dad's "I GOT THIS!"
chord('str', 0, [53, 57, 60], 1.6, 30); N('hn', .9, 57, .5, 46, (0, -1.5))
march(V.GOT, V.GRAB, 58)
# the grab + POP: harp blip up, two little marimba pops; Mom clicks the dead remote -> freeze
N('harp', V.GRAB, 72, .2, 48); N('mrm', V.POP, 74, .12, 58); N('mrm', V.POP + .12, 79 - 12, .12, 54); freeze(V.CLICK + .05, 62, 1.2)
march(V.BACK1 + .5, V.LOAD1, 48, False, False)
# load 1: robot twitch = a tiny harp up-and-down; 'Needs 2 MORE.' over a soft pad
for j, m in enumerate((65, 69, 72, 69)): N('harp', V.TWITCH + .07 * j, m, .12, 46)
chord('str', 7.9, [53, 58, 62], 1.0, 34)
march(V.CLK0, V.CLKG, 46, True, False)
# the clock: tick-tick, then the hands droop (marimba slides down)
N('pizz', V.CLKG, 72 - 12, .08, 40); N('pizz', V.CLKG + .25, 72 - 12, .08, 40)
for j, m in enumerate((72, 69, 65, 60)): N('mrm', V.CLUNK + .1 * j, m, .14, 52 - 3 * j)
march(V.BACK2, V.LOAD2, 46, False, True)
for j, m in enumerate((67, 72, 76, 72, 67)): N('harp', V.LOAD2 + .3 + .07 * j, m - 3, .12, 44)
chord('str', 11.5, [55, 58, 62], 1.3, 34)
# the idea + the big sprint across the house: march at double speed, pizz climbing
N('hn', 12.45, 60, .3, 52); N('hn', 12.62, 65, .4, 54)
def sprint(t0, t1, up=True):
    k = 0
    while t0 + k * .15 < t1:
        t = t0 + k * .15; N('pizz', t, (53, 57, 60, 65)[k % 4] - (0 if up else 0), .1, 52); N('tba', t, 29 if k % 2 == 0 else 36, .1, 52) if k % 2 == 0 else None; k += 1
    march(t0, t1, 50, True, False, 'cl')
sprint(V.RUN0, V.ALRM - .2)
freeze(V.ALRM, 60, .5); N('cl', V.CHIRP + .4, 72, .15, 40); N('cl', V.CHIRP + .55, 77 - 12, .2, 40)
sprint(V.RUN1, V.LOAD3 - .2)
# ALIVE: harp gliss up, a warm chord, the robot beep-boops; TA-DA!! with horns
for j in range(8): N('harp', V.LOAD3 + .2 + j * .05, 53 + [0, 4, 7, 12, 16, 19, 24, 28][j] - 12 * (j > 5), .2, 44)
chord('str', V.ALIVE, [53, 57, 60, 65], 1.4, 56); chord('hn', V.ALIVE + .1, [53, 57, 60], 1.0, 52); N('timp', V.ALIVE, 41, .3, 56); beepboop(V.ALIVE + .15, 46)
# the reveal: the box -> the march comes back, carried by the robot's little steps
freeze(19.65, 58, .6)
march(V.WALK0 + .9, V.BUMP - .05, 50, True, True)
# BUMP: timp + the battery avalanche (marimba tumbling down), then a dry pause for Mom's line
N('timp', V.BUMP, 36, .5, 70); N('ab', V.BUMP, 29, .7, 64)
for k, m in enumerate((79 - 5, 72, 70, 69, 65, 64, 60, 57, 53)): N('mrm', V.BUMP + .08 + .08 * k, m, .12, 56 - 2 * k)
chord('str', 22.8, [53, 58, 62], 1.4, 30)
for k, (m, d) in enumerate(((53, .3), (52, .3), (50, .3), (48, .9))): N('bsn', 24.55 + .36 * k, m, d, 46) if False else None
march(24.4, T + .1, 52, True, True); chord('pizz', T - .25, [41, 53, 57], .2, 54)
VO = dict(MOM=('eh', 64), KID=('cl', 70), DAD=('bsn', 50)); r = random.Random(4)
for who, t0, d, o in V.LINES:
    q = t0; i, m = VO[who]; wh = (who == 'MOM' and t0 > 22)
    for j, (a, b) in enumerate(zip(d, o)): last = j == len(d) - 1; N(i, q, m + round(5 * b) + r.choice((-2, 0, 2)) - 3 * wh, a * .92, (40 if wh else 48) + 18 * min(1, b), (-1.2, 1.5 if (b > 1 or (last and '?' in '')) else -2.5 if last else .4)); q += a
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
# the dead robot: two clicks of its switch
K('switch2', .35, .35, V.ROBX, 1.0, 3000); K('switch2', .95, .3, V.ROBX, 1.0, 3000)
steps(V.WD, V.dad_x, V.W1, V.GRAB, .18)
# the grab, the POP (two batteries out), Mom clicks the dead remote twice
K('cloth2', V.GRAB, .3, 760); K('metalClick', V.POP, .4, 790, 1.0, 3000); thump(V.POP, 260, .2, 790, .12); K('chipLay1', V.POP + .3, .25, 800, 1.1, 3000)
K('click3', V.CLICK, .35, 560, 1.0, 3000); K('click3', V.CLICK + .3, .3, 560, 1.05, 3000)
steps(V.WD, V.dad_x, V.BACK1, V.LOAD1, .18)
# load 1: battery door clicks, robot twitch (a short soft whirr)
def whirr(t, d, g, x, lo=300, hi=1000): q = tt(d); y = noise(d, lo, hi) * np.sin(math.pi * q / d) ** 1.2 * (1 + .4 * np.sin(2 * math.pi * 18 * q)); put(y / np.abs(y).max(), t, g, x)
for j in range(2): K('click1', V.LOAD1 + .1 + .15 * j, .3, V.ROBX, 1.1, 3000)
whirr(V.TWITCH, .3, .12, V.ROBX)
steps(V.WD, V.dad_x, V.CLK0, V.CLKG, .18)
# the clock: the battery comes out, the hands drop
K('metalLatch', V.CLKG + .15, .3, V.CLOCK[0], 1.0, 3000); K('chipLay2', V.CLUNK, .25, V.CLOCK[0], 1.0, 3000)
steps(V.WD, V.dad_x, V.BACK2, V.LOAD2, .18)
K('click1', V.LOAD2 + .1, .3, V.ROBX, 1.1, 3000); whirr(V.LOAD2 + .3, .45, .14, V.ROBX)
# the sprint there and back (steps every other one, soft), the kid puts the robot down and climbs into the box
steps(V.WD, V.dad_x, V.RUN0, V.ALRM, .2, 1.25, 2); whoosh(V.RUN0 + .1, .6, .12, 900)
K('bookPlace2', 13.35, .25, V.ROBX, 1.0, 2500); steps(V.WK, V.kid_x, 13.4, 14.3, .14, 1.2); K('cardShove2', V.KIN + .35, .3, V.BOXX, 1.0, 2200); K('cardShove3', V.KIN + .5, .2, V.BOXX, 1.0, 2200)
# the smoke alarm: the cover flips, ONE chirp (a soft 1.1 kHz tone)
K('metalLatch', V.ALRM + .1, .3, V.ALARM[0], 1.0, 3000)
bell(V.CHIRP, 1100, .35, V.ALARM[0], .35); bell(V.CHIRP + .14, 1100, .2, V.ALARM[0], .3)
steps(V.WD, V.dad_x, V.RUN1, V.LOAD3, .2, 1.25, 2); whoosh(V.RUN1 + .1, .6, .12, 400)
# load 3: clicks, the robot powers up (rising whirr), beep-boop; robot steps on the way (2 per second, soft)
for j in range(2): K('click1', V.LOAD3 + .05 + .15 * j, .3, V.ROBX, 1.1, 3000)
q = tt(.6); y = np.sin(2 * math.pi * (180 * q + 260 * q * q)) * np.sin(math.pi * q / .6) * .8; put(y, V.ALIVE - .1, .14, V.ROBX)
tone(V.ALIVE + .15, 523, .22, V.ROBX, .25, 8); tone(V.ALIVE + .33, 392, .22, V.ROBX, .3, 8)
for j in range(int((V.BUMP - V.WALK0) / .5)): tt_ = V.WALK0 + .5 * j; K('click5', tt_, .12, V.robot_state(tt_)[0], .7, 1500)
# the kid's VROOM VROOM in the box (a soft low brrr under his line)
q = tt(1.1); y = noise(1.1, 120, 600) * (1 + .6 * np.sin(2 * math.pi * 22 * q)) * np.sin(math.pi * q / 1.1); put(y / np.abs(y).max(), 19.7, .1, V.BOXX)
steps(V.WD, V.dad_x, 21.2, 22.7, .16)
# BUMP: the robot hits the stand, the drawer shoots open, the batteries pour out (clattering, spread over ~1.2 s)
thump(V.BUMP, 110, .5, V.STAND[1], .3); K('cardSlide2', V.BUMP + .02, .35, 165, .8, 2500); K('bookPlace1', V.BUMP + .3, .3, V.STAND[1] + 60, .9, 2500)
for k in range(V.NSP):
    ex, ey, d, hgt, rot, t0 = V.SPILL[k]
    if k % 2 == 0: K(('chipLay1', 'chipLay2', 'chipLay3', 'chipsCollide1', 'chipsCollide2', 'chipsCollide3', 'chipsCollide4')[k % 7], t0 + d, .2, ex, .9 + .05 * (k % 3), 3200)
K('chipsHandle3', V.BUMP + .3, .25, 400, 1.0, 3200)
# ============================================================ room + mix
def verb(x, dur, decay, lp, pre):
    q = tt(dur); ir = np.stack([flt(rng.normal(0, 1, len(q)), lp) * np.exp(-q * decay) * np.minimum(1, q / pre) for _ in (0, 1)], 1); r_ = np.random.default_rng(3)
    for c in (0, 1):
        for _ in range(9): ir[int(r_.uniform(.006, .05) * SR), c] += r_.uniform(-1, 1) * 12 * np.abs(ir).mean()
    ir /= np.sqrt((ir ** 2).sum(0)); return np.stack([fftconvolve(x[:, c], ir[:, c])[:len(x)] for c in (0, 1)], 1)
f = fx[:n] + .16 * verb(fx, .5, 10, 3600, .004)[:n]; m = mu[:n] + .3 * verb(mu, 1.5, 3.2, 4200, .012)[:n]; m = flt(m, 45, 'high')
f /= np.percentile(np.abs(f), 99.9); m /= np.percentile(np.abs(m), 99.9); env = flt(np.abs(f).max(1), 9); duck = 1 - .35 * np.clip(env / .22, 0, 1)
x = .5 * f + .42 * m * duck[:, None]; x = flt(x, 7000, 'low', 1); x = x - .55 * flt(x, (2000, 5200), 'band', 1); x = np.tanh(x * 1.1); x /= np.abs(x).max() / .9; k = int(.05 * SR); x[-k:] *= np.linspace(1, 0, k)[:, None]
with wave.open('out/batt_raw.wav', 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype(np.int16).tobytes())
P = np.abs(np.fft.rfft(x[:, 0])) ** 2; fr = np.fft.rfftfreq(n, 1 / SR); sh = lambda a, b: round(100 * P[(fr > a) & (fr < b)].sum() / P.sum(), 2); print('share % <200', sh(0, 200), '200-2k', sh(200, 2000), '2-5k', sh(2000, 5000), '5k+', sh(5000, 24000))
rm = lambda y: [round(20 * math.log10(np.sqrt((y[int(a * SR):int((a + 1.24) * SR)] ** 2).mean()) + 1e-9)) for a in np.arange(0, T * F - 1, 1.24)]; print('mix ', rm(x))
