"""Sound for ink_airport: CC0 foley (Kenney) + mumble voices + an original surf/twang chase tune (148 BPM) that thins out while everyone waits."""
import re, inspect, numpy as np
src = open('ink_whisper_audio.py').read().replace('import ink_whisper as V', 'import ink_airport as V').split('# ---- room:')[0]
exec(src)                                                  # same tools: put, at, ken, voice, whoom, bell
from ink_airport import P, dad_s, case_at
at = lambda x, t: (x - V.spline(min(t, T), V.CAMX)) / 620
# ---- room: big hall air
t = tt(T); w = flt(rng.normal(0, 1, len(t)), (90, 480), 'band'); put(fx, w / np.abs(w).max(), 0, .03)
def steps(t0, t1, gap, x, g, rate):
    k = 0; s = t0
    while s < t1: put(fx, ken(f'footstep0{k * 3 % 10}', rate * rng.uniform(.94, 1.06)), s, g * rng.uniform(.8, 1), at(x(s), s)); s += gap; k += 1
dx = lambda s: P(dad_s(s))[0]
steps(0.02, 4.4, .205, dx, .34, .85); steps(4.6, 7.6, .39, dx, .14, .85); steps(7.75, 11.3, .19, dx, .36, .88); steps(16.35, 17.4, .30, lambda s: 2500, .24, .8)
steps(3.7, 5.4, .33, lambda s: 800, .10, 1.2); steps(3.6, 4.5, .22, lambda s: 900, .09, 1.5); steps(7.85, 11.9, .25, lambda s: dx(s), .10, 1.25); steps(7.9, 11.9, .22, lambda s: dx(s), .08, 1.5); steps(20.6, 21.4, .2, lambda s: 2750, .13, 1.3)
def wheels(t0, t1, x, g):
    d = t1 - t0; q = tt(d); y = flt(rng.normal(0, 1, len(q)), (300, 1500), 'band') * (.55 + .45 * np.sign(np.sin(2 * np.pi * 15 * q))); y = flt(y, 2400, 'low') * np.minimum(1, q / .08) * np.minimum(1, (d - q) / .12); y /= np.abs(y).max(); put(fx, y, t0, g, at(x, t0 + d / 2))
wheels(0, 3.1, 250, .17); wheels(3.05, 4.9, 820, .08); wheels(8.1, 11.3, 1850, .16)
def swish(t0, d, g, lo=500, hi=3000, pan=0): q = tt(d); y = flt(rng.normal(0, 1, len(q)), (lo, hi), 'band') * np.sin(np.pi * q / d) ** 2; put(fx, y / np.abs(y).max(), t0, g, pan)
def beep(t0, f, d, g, pan=0): q = tt(d); put(fx, flt(np.sign(np.sin(2 * np.pi * f * q)), 2600, 'low') * np.minimum(1, q / .004) * np.minimum(1, (d - q) / .01), t0, g, pan)
# ---- act 1: the chase
voice(.04, [('i', 0, .2, 1.1), ('e', .24, .7, 1.45)], 118, .60, 100, size=.88)
voice(1.27, [('i', 0, .1, 1), ('i', .14, .2, 1.15), ('a', .4, .14, 1.05), ('u', .58, .46, 1.35)], 255, .36, -200); voice(2.52, [('e', 0, .14, 1.1), ('a', .18, .2, 1.4), ('i', .42, .24, 1.2)], 118, .58, 700, size=.88)
for q in (2.98, 3.2, 3.42): beep(q, 988, .13, .12, at(800, q))
put(fx, ken('cloth3', .8), 3.25, .3, -.3)
for k, q in enumerate(V.CASES): swish(q['land'] - .34, .34, .12); put(fx, ken('dropLeather', (.7, .85, .95)[k]), q['land'], .5, at(950, q['land'])); put(fx, ken('metalClick', .8), q['land'] + .03, .16, at(950, q['land']))
q_ = tt(2.2); y = flt(np.sin(2 * np.pi * 55 * q_) + .6 * np.sin(2 * np.pi * 110 * q_) + .3 * rng.normal(0, 1, len(q_)), 500, 'low') * np.minimum(1, q_ / .2) * np.minimum(1, (2.2 - q_) / .05); put(fx, y / np.abs(y).max(), 3.3, .07, .1)
put(fx, ken('switch7', .6), 5.3, .35, .2)
voice(4.47, [('o', 0, .18, 1.15), ('o', .27, .18, 1.25), ('o', .54, .26, 1.4)], 118, .46, 1560, size=.88)
voice(5.47, [('i', 0, .12, 1), ('a', .15, .16, 1.05), ('a', .34, .10, 1), ('e', .48, .34, 1.35)], 96, .42, 1385, size=.84); voice(6.45, [('o', 0, .36, 1.2)], 340, .16, 1000, size=1.18)
for q in (5.5, 5.9, 6.3, 6.7, 7.1): beep(q, 620, .07, .05, at(1270, q))
def meow(t0, g, pan, d=.5): q = tt(d); f = 560 + 360 * np.sin(np.pi * np.minimum(1, q / d * 1.15)) ** 1.4; ph = 2 * np.pi * np.cumsum(f) / SR; y = flt(np.sin(ph) + .6 * np.sin(2 * ph) + .4 * np.sin(3 * ph), (500, 3000), 'band') * np.sin(np.pi * q / d) ** .6; put(fx, y / np.abs(y).max(), t0, g, pan)
meow(7.07, .22, 0)
# ---- act 2: the empty maze
voice(7.72, [('a', 0, .62, 1.5)], 118, .62, 1560, size=.88); whoom(7.72, 1.1, 1560, 600, .28)
for k in range(3): swish(7.4 + .12 * k, .3, .12); put(fx, ken('dropLeather', .9), 8.05 + .12 * k, .34, .1)
for q in (8.75, 9.55, 10.45): swish(q - .1, .3, .16, 400, 2200); put(fx, ken(f'creak{1 + int(q) % 3}', 1.7), q, .13, at(dx(q), q))
for i, q in enumerate(np.arange(8.1, 10.6, .17)): put(fx, ken(f'chipsCollide{i % 4 + 1}', rng.uniform(.9, 1.3)), q, .07, at(dx(q), q))
voice(8.82, [('a', 0, .22, 1.1), ('i', .34, .1, 1), ('e', .46, .16, 1.2), ('i', .64, .18, .95)], 340, .32, 1650, size=1.18); voice(9.8, [('u', 0, .24, 1.2), ('a', .28, .14, 1), ('u', .46, .4, 1.4)], 118, .52, 1800, size=.88)
# ---- the gate + the crash
voice(11.36, [('i', 0, .16, 1.1), ('e', .2, .22, 1.25), ('i', .46, .4, 1.5)], 118, .64, 2700, size=.88)
for k, q in enumerate((11.2, 11.27, 11.34)): swish(q, .5, .13)
for k, q in enumerate((11.82, 11.99, 12.16)):
    y = tt(.8); y = np.sin(2 * np.pi * (60 * y + 4 * (1 - np.exp(-14 * y)))) * np.exp(-y * 7); put(fx, y, q, .30, at(2450, q)); put(fx, ken('dropLeather', (.6, .75, .68)[k]), q, .6, at(2590 - 130 * k, q))
put(fx, ken('metalLatch', .8), 11.75, .45, 0); put(fx, ken('cloth2', .8), 11.78, .45, 0)
for k in range(8): put(fx, ken(f'cloth{k % 4 + 1}', rng.uniform(.9, 1.3)), 12.5 + .1 * k, .13, rng.uniform(-.4, .4))
put(fx, ken('clothBelt', 1.1), 12.35, .25, .3)
def flap(t0, g=.16):
    for j in range(7): put(fx, ken(f'cardPlace{j % 4 + 1}', rng.uniform(1.2, 1.7)), t0 + j * .038, g * rng.uniform(.6, 1), at(2330, t0))
for b in V.BOARD[1:]: flap(b[0])
voice(12.47, [('i', 0, .32, 1), ('a', .52, .42, .86)], 255, .36, 2385); meow(12.75, .05, -.2, .25)
def snore(t0, f, g, pan): q = tt(.75); y = flt(2 * ((f * q) % 1) - 1, (150, 900), 'band') * np.sin(np.pi * q / .75) ** 1.5; put(fx, y / np.abs(y).max(), t0, g, pan)
for q in (14.4, 16.2, 17.6, 18.5): snore(q, 62, .05, .0)
voice(13.97, [('e', 0, .22, 1.1), ('i', .28, .1, 1), ('a', .42, .42, .95)], 118, .26, 2700, size=.88)
# ---- the snack
q = tt(.75); ph = 2 * np.pi * np.cumsum(62 + 26 * np.sin(2 * np.pi * 3.2 * q)) / SR; y = flt(np.sin(ph) * (1 + .8 * np.sin(2 * np.pi * 17 * q)) + .3 * rng.normal(0, 1, len(q)), 420, 'low') * np.sin(np.pi * q / .75); put(fx, y / np.abs(y).max(), 15.35, .34, .2)
voice(15.8, [('a', 0, .16, 1.05), ('a', .22, .24, 1.3), ('a', .52, .38, 1.0)], 118, .30, 2650, size=.88); voice(17.78, [('o', 0, .34, 1), ('o', .5, .14, 1.1), ('i', .7, .36, 1.3)], 118, .26, 2235, size=.88)
for i, f in enumerate((784, 587)): bell(19.1 + i * .30, f, .30, at(2840, 19.2), 1.7)
voice(19.84, [('a', 0, .2, 1.15), ('i', .22, .32, 1.5)], 255, .42, 2385); voice(20.52, [('a', 0, .24, 1.1), ('i', .3, .14, 1.15), ('i', .46, .24, 1)], 118, .30, 2235, size=.88)
put(fx, ken('clothBelt2'), 19.6, .18, -.2); meow(20.35, .10, .1, .3); put(fx, ken('doorOpen_2', .8), 19.05, .25, .5); put(fx, ken('doorClose_4', .7), 21.35, .6, .5)
# ---- the plane
q = tt(4.4); e = np.interp(q, [0, .5, 1.8, 2.7, 4.4], [0, .25, .5, 1, 0]); y = flt(rng.normal(0, 1, len(q)), (70, 900), 'band') + .5 * flt(rng.normal(0, 1, len(q)), (900, 3500), 'band') * e; y = y / np.abs(y).max() * e
pn = np.interp(q, [0, 1.8, 3], [.45, .1, -.5]); a = (pn + 1) * np.pi / 4; i = int(21.5 * SR); fx[i:i + len(q), 0] += y * .5 * np.cos(a); fx[i:i + len(q), 1] += y * .5 * np.sin(a)
w_ = tt(3); put(fx, np.sin(2 * np.pi * np.cumsum(np.interp(w_, [0, 2, 3], [500, 1250, 900])) / SR) * np.sin(np.pi * w_ / 3) ** 2, 21.6, .035)
voice(22.32, [('a', 0, .34, 1.3), ('a', .42, .42, 1.15)], 340, .34, 2600, size=1.18); voice(23.77, [('u', 0, .12, 1), ('a', .16, .2, 1.05), ('o', .42, .32, 1.35)], 118, .20, 2235, size=.88)
voice(24.77, [('a', 0, .22, 1.15), ('e', .28, .26, 1.4), ('i', .58, .56, 1.6)], 118, .64, 2235, size=.88)
for q in (25.2, 25.68): put(fx, ken('footstep04', .8), q, .35, 0)
# ---- music: twangy surf chase in A minor, never stops; only a ticking bass is left while they wait
BPM = 148; B = 60 / BPM; hz = lambda m: 440 * 2 ** ((m - 69) / 12)
def bass(m): q = tt(.36); p = 2 * np.pi * hz(m) * q; return np.tanh(1.5 * (np.sin(p) + .45 * np.sin(2 * p) + .2 * np.sin(3 * p))) * np.minimum(1, q / .005) * np.exp(-q * 6)
def twang(m, d=.5):
    f = hz(m); L = max(2, int(SR / f)); b_ = flt(rng.uniform(-1, 1, L), 5200, 'low'); k = int(d * SR); o = np.zeros(k); o[:L] = b_[:k]        # plucked string
    for i in range(L, k, L): s = o[i - L:i]; s = .497 * (s + np.roll(s, 1)); o[i:i + L] = s[:len(o[i:i + L])]
    q = np.arange(k) / SR; return o / (np.abs(o).max() + 1e-9) * (1 + .3 * np.sin(2 * np.pi * 7 * q)) * np.minimum(1, (d - q) / .03)
def shaker(d, hi): q = tt(d); return flt(rng.normal(0, 1, len(q)), (hi, 9500), 'band') * np.exp(-q * 34) * np.minimum(1, q / .004)
def clap(): q = tt(.16); return flt(rng.normal(0, 1, len(q)), (900, 3400), 'band') * np.exp(-q * 26)
LEV = [(0, 1.15), (3.0, 1.15), (4.2, .8), (5.3, .75), (5.6, .22), (7.5, .22), (7.75, 1.25), (11.2, 1.25), (11.8, .9), (12.4, .18), (13.6, .28), (14.0, .55), (15.3, .55), (15.7, .3), (17.6, .42), (19.0, .42), (19.15, .12), (19.8, .7), (21.4, .8), (22.2, 1.0), (23.3, 1.0), (23.7, .12), (24.6, .12), (24.8, 1.3), (26, 1.3)]
ROOT = [45, 45, 48, 43, 45, 45, 41, 40]; MEL = [69, 0, 72, 69, 76, 0, 75, 76, 72, 0, 69, 72, 71, 67, 69, 0, 69, 0, 72, 76, 81, 0, 79, 76, 77, 76, 72, 69, 68, 71, 76, 0]
b = 0
while b * B / 2 < T - .1:                                  # eighth notes
    q = b * B / 2; g = V.key(q, LEV); r = ROOT[(b // 8) % 8]; put(mu, bass(r + (0, 0, 7, 0, 12, 0, 7, 10)[b % 8]), q, (.62 if b % 2 == 0 else .42) * max(g, .16), -.06)
    put(mu, shaker(.09, 4500), q, (.30 if b % 2 else .16) * g, .3)
    if b % 4 == 2: put(mu, clap(), q, .42 * g, .1)
    if b % 8 in (1, 3, 6):
        for m in (0, 3 if r not in (48, 43, 41, 40) else 4, 7): put(mu, twang(r + 12 + m, .16), q, .15 * g, -.35)
    n_ = MEL[b % 32]
    if n_ and g > .35: put(mu, twang(n_, .55), q, .42 * g, .25); g > 1 and put(mu, twang(n_ - 12, .4), q, .2 * g, -.25)
    b += 1
# ---- mix
ir = np.stack([flt(rng.normal(0, 1, int(1.6 * SR)), 3600, 'low') * np.exp(-tt(1.6) * 4) for _ in range(2)], 1); ir /= np.sqrt((ir ** 2).sum(0)); dry = fx + vo; wet = np.stack([fftconvolve(dry[:, c], ir[:, c])[:len(dry)] for c in range(2)], 1)
e = np.abs(dry).max(1); e = sosfilt(butter(1, 4, 'low', fs=SR, output='sos'), e); mu *= (1 / (1 + 5 * np.clip(e, 0, None)))[:, None]
m = (dry + .16 * wet + .30 * mu)[:n]; m = np.stack([flt(m[:, c], 35, 'high') for c in range(2)], 1); m = np.tanh(m / np.abs(m).max() * 1.6); m /= np.abs(m).max() / .89; m[-int(.12 * SR):] *= np.linspace(1, 0, int(.12 * SR))[:, None]
with wave.open('out/ink_airport_raw.wav', 'wb') as f: f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes((m * 32767).astype(np.int16).tobytes())
for nm, bus in (('fx', fx), ('voice', vo), ('music', mu * .3)): print(nm, 'rms dB', round(20 * np.log10(np.sqrt((bus ** 2).mean())), 1), 'peak', round(np.abs(bus).max(), 2))
