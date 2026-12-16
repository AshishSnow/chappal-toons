"""Sound for the one-take test. New palette: real CC0 foley (Kenney) + mumble 'voices' + upright-bass trio. No cut drums."""
import numpy as np, glob, subprocess, wave, sys
from scipy.signal import butter, sosfilt, fftconvolve, resample_poly
import ink_whisper as V
SR = 48000; T = V.T; n = int(T * SR); fx = np.zeros((n + 3 * SR, 2)); vo = np.zeros_like(fx); mu = np.zeros_like(fx); rng = np.random.default_rng(9)
K = 'sfx_lib/kenney'
def flt(x, f, kind, o=2): return sosfilt(butter(o, f, kind, fs=SR, output='sos'), x)
def put(bus, x, t, g=1, pan=0.0):
    i = int(t * SR); x = x[:max(0, len(bus) - i)]; a = (np.clip(pan, -.5, .5) + 1) * np.pi / 4
    if i >= 0: bus[i:i + len(x), 0] += x * g * np.cos(a) * 1.2; bus[i:i + len(x), 1] += x * g * np.sin(a) * 1.2
def at(x, t): return (x - V.spline(t, V.CAMX)) / 620       # pan from where the thing is in the picture
_c = {}
def ken(name, rate=1.0):
    if name not in _c:
        p = [q for q in glob.glob(K + '/**/*.ogg', recursive=True) if q.endswith('/' + name + '.ogg')][0]
        _c[name] = np.frombuffer(subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-i', p, '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True).stdout, np.float32)
    x = _c[name]; x = np.interp(np.arange(0, len(x), rate), np.arange(len(x)), x); return x / (np.abs(x).max() + 1e-9)
def tt(d): return np.arange(int(d * SR)) / SR
VOW = dict(a=(800, 1200, 2600), o=(480, 850, 2500), e=(520, 1850, 2600), i=(300, 2250, 3000), u=(330, 800, 2300), m=(260, 900, 2200))
def voice(t0, syl, f0, g, x, whisper=False, size=1.0):
    """mumble talk: syl = [(vowel, start, dur, pitch)], formant-filtered, no real words"""
    for v, st, d, p in syl:
        t = tt(d); f = f0 * p * (1 + .07 * np.sin(np.pi * t / d) - .08 * t / d + .012 * np.sin(2 * np.pi * 5.5 * t)); ph = np.cumsum(f) / SR
        src = rng.normal(0, .5, len(t)) if whisper else (2 * (ph % 1) - 1) + .25 * np.sin(2 * np.pi * ph) + rng.normal(0, .03, len(t))
        y = sum(a * flt(src, (F * size * .86, F * size * 1.16), 'band', 1) for a, F in zip((1, .7, .28), VOW[v])); y = flt(y, 4200, 'low') * np.minimum(1, t / .022) * np.minimum(1, (d - t) / .06)
        put(vo, np.tanh(y * 1.6 / (np.abs(y).max() + 1e-9)), t0 + st, g, at(x, t0 + st))
def whoom(t0, d, x0, v, g):
    """the shout rolling through the room: swept rumble that travels across the speakers with the rings"""
    t = tt(d); y = flt(rng.normal(0, 1, len(t)), (60, 420), 'band') + .5 * flt(rng.normal(0, 1, len(t)), (500, 1600), 'band'); y *= np.minimum(1, t / .08) * np.exp(-t * 1.5); y += 1.3 * np.sin(2 * np.pi * (46 * t + 34 / 9 * (1 - np.exp(-9 * t)))) * np.exp(-t * 4); y /= np.abs(y).max(); pan = np.clip([at(x0 + v * q, t0 + q) for q in t[::2400]], -.6, .6); pan = np.interp(t, t[::2400], pan); i = int(t0 * SR); a = (pan + 1) * np.pi / 4
    fx[i:i + len(t), 0] += y * g * np.cos(a); fx[i:i + len(t), 1] += y * g * np.sin(a)
def bell(t0, f, g, pan=0, d=1.6):
    t = tt(d); put(fx, sum(a * np.sin(2 * np.pi * f * r * t) * np.exp(-t * k) for a, r, k in ((1, 1, 3), (.5, 2.4, 6), (.25, 4.1, 11))) * np.minimum(1, t / .002), t0, g, pan)
# ---- room: soft winter wind outside + wall clock
t = tt(T); w = flt(rng.normal(0, 1, len(t)), (180, 700), 'band'); put(fx, w / np.abs(w).max() * (.6 + .4 * np.sin(t * .7)), 0, .035)
# ---- footsteps (real, on the wooden floor)
def walk(t0, t1, gap, x0, x1, g, rate):
    k = 0; s = t0
    while s < t1: put(fx, ken(f'footstep0{k * 3 % 10}', rate * rng.uniform(.94, 1.06)), s, g * rng.uniform(.8, 1), at(x0 + (x1 - x0) * (s - t0) / (t1 - t0), s)); s += gap; k += 1
walk(.15, 2.8, .48, 300, 735, .14, 1.15); walk(.35, 2.8, .39, 470, 925, .10, 1.5); walk(14.0, 15.0, .37, 200, 440, .34, .78); walk(18.95, 20.4, .24, 1560, 2035, .10, 1.55)
# ---- act 1
voice(.12, [('i', 0, .12, 1), ('e', .15, .2, 1.12), ('e', .38, .3, .92)], 250, .13, 600); voice(1.4, [('a', 0, .2, 1.1), ('i', .24, .18, 1.2), ('e', .45, .4, .9)], 250, .12, 650, True)
put(fx, ken('bookOpen'), 3.42, .4, at(960, 3.4)); voice(3.15, [('m', 0, .1, 1), ('a', .1, .45, 1.15)], 330, .16, 925, size=1.15)
t = tt(.95); y = flt(rng.normal(0, 1, len(t)), (700, 3000), 'band') * (t / .95) ** 1.6 * np.minimum(1, (.95 - t) / .04); put(fx, y / np.abs(y).max(), 4.05, .2, 0)
voice(5.06, [('i', 0, .16, 1), ('a', .2, .18, 1.15), ('o', .4, .2, 1.22), ('a', .64, .3, 1.05), ('a', 1.04, .2, 1.3), ('i', 1.27, .2, 1.35), ('a', 1.5, .62, 1.5)], 350, .42, 925, size=1.18); whoom(5.05, 2.3, 950, 820, .5)
for i in range(9): q = 5.2 + i * .17 + rng.uniform(0, .06); put(fx, ken(f'cardSlide{i % 8 + 1}', rng.uniform(.8, 1.2)), q, .2, at(1050 + i * 130, q))
def books(t0, t1, k, x0, x1, g):
    for i in range(k): q = t0 + (t1 - t0) * (i / k) ** .8 + rng.uniform(0, .05); put(fx, ken(('bookPlace1', 'bookPlace2', 'bookPlace3', 'bookClose')[i % 4], rng.uniform(.72, 1.1)), q, g * rng.uniform(.6, 1), at(x0 + (x1 - x0) * i / k, q))
books(6.0, 7.5, 7, 1200, 2300, .38)
t = tt(.35); f = 520 + 380 * np.sin(np.pi * t / .35); ph = 2 * np.pi * np.cumsum(f) / SR; y = flt(np.sin(ph) + .6 * np.sin(2 * ph) + .4 * np.sin(3 * ph), (500, 3200), 'band') * np.sin(np.pi * t / .35) ** .6; put(fx, y / np.abs(y).max(), 5.36, .13, .4); put(fx, y / np.abs(y).max(), 16.3, .12, 0)
bell(6.95, 1250, .07, .1); put(fx, ken('metalPot1', 1.6), 6.9, .06, .1)
voice(8.15, [('i', 0, 1.15, 1)], 300, .15, 2310, True, 1.5)
for q in (9.3, 9.9, 10.5): put(fx, ken('cardSlide3', .6), q, .10, at(V.lerp(2240, 1000, (q - 8.9) / 2.2), q))
put(fx, ken('cardPlace1', .8), 11.08, .14, .1)
voice(10.85, [('i', 0, .2, 1.1), ('e', .24, .3, .95)], 260, .10, 735, True); voice(11.75, [('e', 0, .14, 1), ('o', .2, .2, 1.1), ('o', .42, .4, 1.2)], 250, .11, 735); voice(12.87, [('o', 0, .12, 1.2), ('e', .16, .22, 1.35)], 380, .05, 925, True, 1.2)
put(fx, ken('clothBelt'), 10.95, .08, -.2)
# ---- act 2: phone, door, Dad
for q in (13.72, 14.32):     # old-phone warble on two wooden-ish bars
    for j in range(9): bell(q + j * .048, (1046, 1318)[j % 2], .06, at(200, q), .22)
put(fx, ken('doorOpen_1', .9), 13.72, .4, at(150, 13.8)); put(fx, ken('doorClose_2', .85), 15.35, .4, at(150, 15.4))
voice(15.35, [('e', 0, .26, 1), ('o', .3, .58, 1.28)], 118, .6, 440, size=.88); voice(16.35, [('a', 0, .2, 1.1), ('i', .24, .15, 1.15), ('e', .42, .24, 1.05), ('a', .8, .28, 1.35), ('a', 1.1, .2, 1.3), ('i', 1.33, .62, 1.5)], 118, .6, 440, size=.88); whoom(15.35, 3.0, 470, 700, .62); whoom(16.4, 2.2, 1100, 700, .4)
for i, (x, q, _) in enumerate(V.CASES):
    put(fx, ken(f'creak{i + 1}', (.75, .85, .68)[i]), q - .12, .5, at(x, q)); t = tt(1.1); y = np.sin(2 * np.pi * (44 * t + 5 * (1 - np.exp(-12 * t)))) * np.exp(-t * 5) + .5 * flt(rng.normal(0, 1, len(t)), (120, 900), 'band') * np.exp(-t * 12); put(fx, y / np.abs(y).max(), q + .6, (.42, .48, .62)[i], at(x + 200, q + .6)); put(fx, ken('doorClose_4', .55), q + .6, .4, at(x + 200, q + .6))
books(16.4, 18.5, 26, 900, 2150, .42); books(18.5, 18.75, 1, 2100, 2100, .25); bell(18.8, 1760, .16, at(2180, 18.8), 2.0)
# ---- act 3: the perfect whisper, then Dad
voice(20.68, [('o', 0, .25, 1.1), ('i', .3, .32, 1)], 350, .075, 2035, True, 1.2); voice(21.72, [('a', 0, .2, 1.1), ('u', .25, .42, 1)], 290, .09, 2310, size=1.05)
voice(22.65, [('i', 0, .14, 1), ('e', .18, .2, 1.12), ('a', .42, .25, 1.3), ('i', .7, .42, 1.45)], 118, .42, 900, size=.88); whoom(22.65, 1.3, 1000, 1000, .35)
for i, q in enumerate((23.02, 23.22, 23.42, 23.6)): put(fx, ken(f'switch{i * 4 + 2}', .6), q, .5, -.6 + .4 * i)
t = tt(.7); put(fx, np.sin(2 * np.pi * (200 * t - 90 * t * t)) * np.exp(-t * 5), 23.6, .08)
voice(24.22, [('a', 0, .42, .95)], 330, .12, 2035, size=1.15)
for q in (23.95, 24.75, 25.05): put(fx, ken('bookPlace2', .8), q, (.2, .1, .06)[int((q > 24) + (q > 25))], .4)
# ---- music: one tune all the way through (walking bass, brushes, vibraphone); it thins out and swells, never cuts
BPM = 112; B = 60 / BPM; hz = lambda m: 440 * 2 ** ((m - 69) / 12)
def bass(m):
    t = tt(.62); f = hz(m); p = 2 * np.pi * f * t; return (np.sin(p) + .5 * np.sin(2 * p) * np.exp(-t * 6) + .22 * np.sin(3 * p) * np.exp(-t * 9) + .25 * flt(rng.normal(0, 1, len(t)), 1400, 'low') * np.exp(-t * 90)) * np.minimum(1, t / .006) * np.exp(-t * 4.2)
def vib(m, d=1.5):
    t = tt(d); f = hz(m); return (np.sin(2 * np.pi * f * t) + .22 * np.sin(2 * np.pi * 4 * f * t) * np.exp(-t * 9)) * (1 + .22 * np.sin(2 * np.pi * 5.2 * t)) * np.minimum(1, t / .004) * np.exp(-t * 2.6)
def brushd(d, hi): t = tt(d); return flt(rng.normal(0, 1, len(t)), (hi, 8500), 'band') * np.sin(np.pi * np.minimum(1, t / d)) ** 2
LEV = [(0, .8), (3.9, .8), (4.9, .12), (5.1, 1.1), (7.3, 1.0), (8.0, .3), (9.2, .7), (12.6, .7), (12.9, .25), (13.7, .7), (15.2, .5), (15.4, 1.35), (18.2, 1.25), (18.7, .10), (20.2, .28), (21.2, .6), (22.5, .6), (22.7, 1.0), (23.5, .1), (25.4, .1)]
WALK = [38, 41, 44, 45, 50, 48, 45, 44, 43, 46, 50, 49, 45, 43, 40, 37]; MEL = {0: 74, 1.5: 77, 3: 76, 4.5: 69, 7: 70, 7.5: 71, 8: 74, 9.5: 79, 11: 77, 12.5: 73, 15: 72, 15.5: 73}
b = 0
while b * B < T - .5:
    q = b * B; g = V.key(q, LEV); put(mu, bass(WALK[b % 16]), q, .5 * g, -.08)
    if b % 2: put(mu, brushd(.13, 2500), q, .5 * g, .25)
    put(mu, brushd(.07, 4500), q, .22 * g, .3); put(mu, brushd(.06, 4500), q + B * .66, .16 * g, .3); b += 1
for r in range(int(T / (16 * B)) + 1):
    for k, m in MEL.items():
        q = (r * 16 + k) * B
        if q < T - 1: g = V.key(q, LEV); put(mu, vib(m), q, .20 * g, .3); g > .9 and put(mu, vib(m - 5), q, .11 * g, -.3)
for m in (62, 65, 69, 73): put(mu, vib(m, 2.2), 18.8, .10, (m - 67) / 12)       # suspended chord over the rubble
for m in (50, 57, 65, 69): put(mu, vib(m, 1.0), 24.62, .16, (m - 60) / 16)
# ---- mix: one room reverb for everything, music ducks under voices
ir = np.stack([flt(rng.normal(0, 1, int(1.5 * SR)), 3800, 'low') * np.exp(-tt(1.5) * 4.2) for _ in range(2)], 1); ir /= np.sqrt((ir ** 2).sum(0)); dry = fx + vo; wet = np.stack([fftconvolve(dry[:, c], ir[:, c])[:len(dry)] for c in range(2)], 1)
e = np.abs(dry).max(1); e = sosfilt(butter(1, 4, 'low', fs=SR, output='sos'), e); mu *= (1 / (1 + 5 * np.clip(e, 0, None)))[:, None]
m = (dry + .16 * wet + .30 * mu)[:n]; m = np.stack([flt(m[:, c], 35, 'high') for c in range(2)], 1); m = np.tanh(m / np.abs(m).max() * 1.6); m /= np.abs(m).max() / .89; m[-int(.25 * SR):] *= np.linspace(1, 0, int(.25 * SR))[:, None]
with wave.open('out/ink_whisper_raw.wav', 'wb') as f: f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes((m * 32767).astype(np.int16).tobytes())
for nm, bus in (('fx', fx), ('voice', vo), ('music', mu * .3)): print(nm, 'rms dB', round(20 * np.log10(np.sqrt((bus ** 2).mean())), 1), 'peak', round(np.abs(bus).max(), 2))
