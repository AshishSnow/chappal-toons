"""Sound for ink_cocoa: CC0 foley + mumble voices + one tiptoe tune (pizzicato bass, clarinet, celesta, 6/8)."""
import numpy as np, glob, subprocess, wave, sys
from scipy.signal import butter, sosfilt, fftconvolve, resample_poly
import ink_cocoa as V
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
# ---- room: wind outside, fire crackle on the right
t = tt(T); w = flt(rng.normal(0, 1, len(t)), (180, 700), 'band'); put(fx, w / np.abs(w).max() * (.6 + .4 * np.sin(t * .7)), 0, .03)
for q in np.arange(8, T - .3, .17): q += rng.uniform(0, .12); near = max(0, 1 - abs(V.spline(q, V.CAMX) - 1560) / 700); d = tt(.02); put(fx, flt(rng.normal(0, 1, len(d)), (1500, 6000), 'band') * np.exp(-d * 300), q, .05 * near * rng.uniform(.3, 1), at(1560, q))
def steps(t0, t1, gap, xf, g, rate):
    k = 0; s = t0
    while s < t1: put(fx, ken(f'footstep0{k * 3 % 10}', rate * rng.uniform(.94, 1.06)), s, g * rng.uniform(.75, 1), at(xf(s), s)); s += gap; k += 1
steps(.1, 2.9, .33, V.kid_x, .11, 1.55); steps(.25, 3.0, .52, lambda q: V.kid_x(q) - 220, .12, 1.1); steps(4.6, 5.7, .33, V.kid_x, .11, 1.55); steps(6.35, 10.1, .33, V.kid_x, .09, 1.55); steps(11.8, 14.9, .33, V.kid_x, .13, 1.6); steps(24.05, 25.3, .24, V.kid_x, .13, 1.5)
def gloop(t0, g, x, f=420, d=.16):
    t = tt(d); p = 2 * np.pi * np.cumsum(f * (1 + 1.1 * (t / d) ** 2)) / SR; put(fx, np.sin(p) * np.sin(np.pi * t / d) ** 1.2, t0, g, at(x, t0))
def air(t0, d, f0, f1, g, x0, x1):
    """whoosh that travels with the thing"""
    for i in range(6):
        e = tt(d / 3); f = f0 * (f1 / f0) ** (i / 5); y = flt(rng.normal(0, 1, len(e)), (f * .7, f * 1.5), 'band') * np.sin(np.pi * e / (d / 3)) ** 2; q = t0 + i * d / 7.5; put(fx, y / np.abs(y).max(), q, g, at(x0 + (x1 - x0) * i / 5, q))
def thud(t0, g, x, f=52):
    t = tt(.7); y = np.sin(2 * np.pi * (f * t + 5 * (1 - np.exp(-14 * t)))) * np.exp(-t * 8) + .4 * flt(rng.normal(0, 1, len(t)), (120, 900), 'band') * np.exp(-t * 18); put(fx, y / np.abs(y).max(), t0, g, at(x, t0))
# ---- act 1: the mug
for q in np.arange(.2, 3.2, .37): gloop(q, .07 + .03 * (q > 2), V.kid_x(q), rng.uniform(300, 420), .13)
voice(.06, [('a', 0, .14, 1.1), ('a', .2, .16, 1.2), ('a', .42, .24, 1.3), ('i', .7, .12, 1.1), ('i', .86, .3, 1.0)], 340, .22, 380, size=1.15); voice(1.65, [('o', 0, .55, 1.1), ('i', .6, .5, .9)], 255, .16, 230, True)
gloop(3.34, .3, 560, 350, .22); air(3.4, .5, 500, 1400, .05, 560, 560); voice(3.45, [('a', 0, .5, 1.25)], 255, .10, 330); gloop(4.33, .34, 560, 640, .14); bell(4.35, 1568, .06, 0, .6); voice(4.5, [('u', 0, .5, 1.0)], 250, .16, 330, True)
# ---- act 2: ornament, flight, laundry express
put(fx, ken('cloth1', 1.3), 4.72, .2, at(1230, 4.7)); bell(4.78, 2100, .04, .5, .3)
d = tt(1.75); y = flt(rng.normal(0, 1, len(d)), (300, 1100), 'band') * (1 + .8 * np.sin(2 * np.pi * 9 * d)) * np.minimum(1, d / .4); put(fx, y / np.abs(y).max(), 4.8, .09, .1)
put(fx, ken('cloth2', 1.4), 5.8, .16, 0); gloop(5.98, .16, 740, 480); gloop(6.22, .2, 750, 360)
for i in range(9): put(fx, ken(f'footstep0{i}', 1.5), 6.5 + i * .045, .2, at(545, 6.6))
put(fx, ken('diceThrow1', 1.4), 6.62, .18, -.3); voice(6.85, [('o', 0, .5, 1.15), ('a', .5, .62, 1.6)], 255, .40, 780, size=1.02); air(6.9, 1.1, 500, 1500, .16, 545, 1010)
put(fx, ken('dropLeather', .8), 7.95, .5, at(1010, 7.95)); put(fx, ken('creak2', 1.2), 7.97, .3, 0); thud(7.95, .3, 1010, 70)
d = tt(1.5); y = flt(rng.normal(0, 1, len(d)), (250, 1500), 'band') * np.minimum(1, d / .08) * (1 - d / 1.5) ** .8; y /= np.abs(y).max(); pan = np.interp(d, d[::2400], [at(V.basket_x(7.97 + q), 7.97 + q) for q in d[::2400]]); a = (np.clip(pan, -.5, .5) + 1) * np.pi / 4; i0 = int(7.97 * SR); fx[i0:i0 + len(d), 0] += y * .2 * np.cos(a); fx[i0:i0 + len(d), 1] += y * .2 * np.sin(a)
d = tt(.3); f = 560 + 420 * np.sin(np.pi * d / .3); ph = 2 * np.pi * np.cumsum(f) / SR; y = flt(np.sin(ph) + .6 * np.sin(2 * ph) + .4 * np.sin(3 * ph), (500, 3200), 'band') * np.sin(np.pi * d / .3) ** .6; meow = y / np.abs(y).max(); put(fx, meow, 8.38, .13, at(1300, 8.4))
thud(9.45, .45, 1680, 60); put(fx, ken('bookPlace2', .6), 9.46, .4, at(1700, 9.5)); put(fx, ken('creak1', 1.1), 9.6, .25, at(1765, 9.7))
voice(10.0, [('o', 0, .34, 1.15), ('u', .42, .5, 1.45)], 265, .40, 1560, size=1.02); air(9.95, .6, 400, 900, .12, 1700, 1200)
for k, (w_, h_, col, lx, ly, lt) in enumerate(V.GIFTS[1:]): thud(lt, .34 - .03 * k, lx, 58 + 9 * k); put(fx, ken(('bookPlace1', 'bookPlace3', 'cardPlace2', 'bookPlace2', 'chipLay1')[k], .7 + .08 * k), lt, .36, at(lx, lt)); put(fx, ken(f'cardSlide{k + 1}', 1.2), lt + .03, .10, at(lx, lt))
put(fx, ken('cloth3', 1.5), 11.3, .12, 0); bell(11.31, 1318, .07, 0, .7); voice(11.48, [('o', 0, .16, 1.1), ('e', .22, .36, 1.2)], 340, .09, 1145, size=1.15)
# ---- quiet walk over the white rug
for q in np.arange(11.95, 14.9, .44): gloop(q, .05, V.kid_x(q), rng.uniform(330, 420), .12)
voice(12.9, [('o', 0, .2, 1.1), ('o', .26, .34, .95), ('o', .78, .2, 1.15), ('o', 1.04, .38, 1.0)], 255, .10, 1560, True)
for q in (12.2, 13.55): d = tt(.9); put(fx, flt(rng.normal(0, 1, len(d)), (200, 900), 'band') * np.sin(np.pi * d / .9) ** 2 * (1 + .6 * np.sin(2 * np.pi * 26 * d)) * .4, q, .12, .35)
voice(15.06, [('i', 0, .2, 1.1), ('a', .3, .42, 1.2)], 340, .22, 1850, size=1.15); put(fx, ken('cloth4', 1.1), 15.65, .12, .1); voice(16.02, [('a', 0, .16, 1), ('a', .22, .18, 1.15), ('o', .48, .42, 1.5)], 118, .46, 2085, size=.88)
put(fx, ken('creak3', 1.0), 17.0, .3, at(2085, 17))
# ---- the twist: the hug that never was
voice(17.32, [('a', 0, .22, 1.1), ('a', .28, .24, 1.25), ('o', .6, .62, 1.6)], 122, .62, 2085, size=.88); whoom(17.4, 1.5, 2000, 500, .40); gloop(17.5, .34, 1900, 240, .3); air(17.55, 1.4, 900, 380, .13, 1900, 1560); thud(17.94, .5, 2070, 48)
for q in (18.1, 18.35): put(fx, ken('metalPot2', 1.8), q, .04, .4)
voice(18.15, [('o', 0, .75, 1.35)], 255, .16, 1560)
d = tt(.9); y = flt(rng.normal(0, 1, len(d)), (250, 2600), 'band') * np.exp(-d * 6) + .8 * np.sin(2 * np.pi * (90 * d + 8 * (1 - np.exp(-20 * d)))) * np.exp(-d * 9); put(fx, y / np.abs(y).max(), 19.0, .62, at(1560, 19))
for i in range(12): gloop(19.08 + i * .055 + rng.uniform(0, .03), .10, 1500 + 40 * i, rng.uniform(400, 1000), .09)
for q, g in ((19.75, .12), (20.15, .10), (20.65, .07), (22.6, .05), (23.2, .05)): gloop(q, g, 1560, 900, .08)
voice(20.32, [('u', 0, .18, 1.1), ('u', .2, .34, .85)], 116, .22, 2085, size=.88)
# ---- the tree, the star
put(fx, ken('creak1', .6), 20.6, .5, at(2345, 20.6)); put(fx, ken('creak3', .7), 20.95, .5, at(2400, 21)); air(21.0, .6, 600, 300, .2, 2300, 2700); thud(21.6, .7, 2650, 42); put(fx, ken('doorClose_4', .6), 21.6, .4, .5)
for i in range(16): bell(21.6 + i * .045 + rng.uniform(0, .03), rng.uniform(1800, 4200), .05, .5 - .02 * i, .35)
for i, q in enumerate((21.68, 21.82, 21.96, 22.06)): put(fx, ken(f'switch{i * 4 + 2}', .7), q, .28, -.4 + .3 * i)
for i in range(8): bell(21.0 + i * .13, 1318 * 2 ** ([0, 2, 4, 7, 9, 7, 4, 2][i] / 12), .05, at(2360 - 100 * i, 21 + i * .13), .4)
bell(22.1, 1976, .2, at(1560, 22.1), 1.8); bell(22.1, 2637, .1, at(1560, 22.1), 1.4)
voice(22.3, [('u', 0, .3, 1.2), ('i', .42, .12, 1.25), ('i', .56, .18, 1.05)], 340, .20, 1850, size=1.15); voice(23.2, [('a', 0, .1, 1), ('e', .14, .12, 1.1), ('a', .32, .14, 1.15), ('a', .5, .18, 1.35), ('a', .7, .12, 1.1)], 345, .22, 1850, size=1.15)
voice(24.1, [('o', 0, 1.0, 1.45)], 250, .46, 1560, size=1.02); voice(24.12, [('o', 0, 1.0, 1.35)], 122, .5, 2085, size=.88); whoom(24.1, 1.1, 1800, 100, .25)
# ---- music: a tiptoe waltz-jig in G minor (6/8): pizzicato bass, clarinet tune, celesta answers; never stops, thins and swells
Q = .205; hz = lambda m: 440 * 2 ** ((m - 69) / 12)                 # one eighth note
def pizz(m):
    t = tt(.5); f = hz(m); y = sum(np.sin(2 * np.pi * f * k * t) * np.exp(-t * (5 + 4 * k)) / k for k in range(1, 6)); return y * np.minimum(1, t / .003)
def clar(m, d):
    t = tt(d); f = hz(m) * (1 + .004 * np.sin(2 * np.pi * 5 * t) * np.minimum(1, t / .25)); p = 2 * np.pi * np.cumsum(f) / SR; return (np.sin(p) + .32 * np.sin(3 * p) + .14 * np.sin(5 * p)) * np.minimum(1, t / .03) * np.minimum(1, (d - t) / .05) * .7
def cel(m): t = tt(.9); f = hz(m); return (np.sin(2 * np.pi * f * t) + .3 * np.sin(2 * np.pi * 3 * f * t) * np.exp(-t * 14)) * np.exp(-t * 5) * np.minimum(1, t / .002)
LEV = [(0, .9), (3.2, .9), (3.45, .25), (4.3, .25), (4.6, .9), (6.5, .9), (6.9, 1.3), (9.4, 1.3), (9.7, .5), (10.3, 1.1), (11.3, .6), (11.8, .5), (14.9, .5), (15.5, .9), (17.2, .9), (17.5, 1.4), (18.9, 1.2), (19.2, .22), (20.6, .3), (21.0, .8), (21.7, 1.0), (22.2, .6), (24.0, .7), (24.2, 1.3), (25.4, .9)]
ROOT = [43, 43, 48, 50, 43, 51, 48, 50]; FIFTH = [50, 50, 55, 57, 50, 58, 55, 54]
TUNE = {0: (67, 2), 2: (70, 1), 3: (74, 3), 6: (73, 2), 8: (74, 1), 9: (70, 3), 12: (72, 2), 14: (75, 1), 15: (79, 2), 17: (78, 1), 18: (74, 5), 24: (67, 2), 26: (70, 1), 27: (74, 3), 30: (75, 2), 32: (74, 1), 33: (70, 3), 36: (72, 1), 37: (70, 1), 38: (69, 1), 39: (67, 1), 40: (69, 1), 41: (66, 1), 42: (67, 5)}
e = 0
while e * Q < T - .4:
    q = e * Q; g = V.key(q, LEV); b = (e // 6) % 8; s = e % 6
    if s == 0: put(mu, pizz(ROOT[b]), q, .62 * g, -.1)
    if s == 3: put(mu, pizz(FIFTH[b]), q, .5 * g, -.1)
    if s in (2, 5): put(mu, pizz(ROOT[b] + 24), q, .16 * g, .2); put(mu, pizz(ROOT[b] + 27 if b not in (3, 7) else ROOT[b] + 28), q, .14 * g, .25)
    k = e % 48
    if k in TUNE and not 11.7 < q < 15.2 and not 19.1 < q < 20.9: m, l = TUNE[k]; put(mu, clar(m - 12 * (g < .8), l * Q * .9), q, .24 * g, -.25)
    if 11.7 < q < 15.2 and s in (0, 3, 4): put(mu, cel((86, 0, 0, 82, 81)[s]), q, .13, .3)
    if g > 1 and s in (1, 4): put(mu, cel(ROOT[b] + 43), q, .10 * g, .35)
    e += 1
for m in (43, 55, 62, 67, 70): put(mu, clar(m, .5), 24.95, .12, (m - 60) / 30)
# ---- mix: one room reverb for everything, music ducks under voices
ir = np.stack([flt(rng.normal(0, 1, int(1.5 * SR)), 3800, 'low') * np.exp(-tt(1.5) * 4.2) for _ in range(2)], 1); ir /= np.sqrt((ir ** 2).sum(0)); dry = fx + vo; wet = np.stack([fftconvolve(dry[:, c], ir[:, c])[:len(dry)] for c in range(2)], 1)
e = np.abs(dry).max(1); e = sosfilt(butter(1, 4, 'low', fs=SR, output='sos'), e); mu *= (1 / (1 + 5 * np.clip(e, 0, None)))[:, None]
m = (dry + .16 * wet + .30 * mu)[:n]; m = np.stack([flt(m[:, c], 35, 'high') for c in range(2)], 1); m = np.tanh(m / np.abs(m).max() * 1.6); m /= np.abs(m).max() / .89; m[-int(.25 * SR):] *= np.linspace(1, 0, int(.25 * SR))[:, None]
with wave.open('out/ink_cocoa_raw.wav', 'wb') as f: f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes((m * 32767).astype(np.int16).tobytes())
for nm, bus in (('fx', fx), ('voice', vo), ('music', mu * .3)): print(nm, 'rms dB', round(20 * np.log10(np.sqrt((bus ** 2).mean())), 1), 'peak', round(np.abs(bus).max(), 2))
