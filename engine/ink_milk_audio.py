"""Sound for ink_milk: CC0 foley (Kenney) + mumble voices + an original supermarket bossa (organ + vibraphone, 138 BPM) that turns into a gallop on the way out."""
import re, inspect, numpy as np
src = open('ink_whisper_audio.py').read().replace('import ink_whisper as V', 'import ink_milk as V').split('# ---- room:')[0]
exec(src)                                                  # same tools: put, at, ken, voice, whoom, bell
X = V.cart_x; at = lambda x, t: max(-.9, min(.9, (x - V.spline(min(t, T), V.CAMX)) / 620))
def env(q, ks): return np.interp(q, [a for a, _ in ks], [b for _, b in ks])
t = tt(T); out = env(t, [(0, 1), (1.6, 1), (2.3, 0), (14.3, 0), (14.9, 1), (26, 1)])
w = flt(rng.normal(0, 1, len(t)), (200, 900), 'band') * (1 + .4 * np.sin(t * 1.7)) * out * env(t, [(0, 1), (17.6, 1), (18, 1.9), (18.7, 1), (20.4, 1), (21, 3), (22.3, 1), (26, 1)]); put(fx, w / np.abs(w).max(), 0, .085)          # wind outside
h = (np.sin(2 * np.pi * 60 * t) + .5 * np.sin(2 * np.pi * 120 * t)) * (1 - out) * env(t, [(0, 1), (8.4, 1), (9.6, 2.2), (12, 1), (26, 1)]); put(fx, h / np.abs(h).max(), 0, .03)     # fridges hum inside
def steps(t0, t1, gap, x, g, rate):
    k = 0; s = t0
    while s < t1: put(fx, ken(f'footstep0{k * 3 % 10}', rate * rng.uniform(.94, 1.06)), s, g * rng.uniform(.8, 1), at(x(s), s)); s += gap; k += 1
mx = lambda s: X(s) - 168
steps(.05, 1.3, .27, mx, .16, 1.0); steps(1.35, 2.8, .2, mx, .22, 1.2); steps(4.15, 4.6, .24, mx, .18, 1.2); steps(5.5, 7.5, .26, mx, .17, 1.2); steps(8.35, 9.7, .22, mx, .2, 1.2); steps(11.4, 12.7, .14, lambda s: X(s) + 168, .28, 1.2); steps(19.65, 20.7, .24, lambda s: V.key(s, [(19.6, -775), (20.75, 10)]), .3, .8)
def wheels(t0, t1, g, lo=300, hi=1700, r=15, x=X):
    d = t1 - t0; q = tt(d); y = flt(rng.normal(0, 1, len(q)), (lo, hi), 'band') * (.55 + .45 * np.sign(np.sin(2 * np.pi * r * q))) * np.minimum(1, q / .1) * np.minimum(1, (d - q) / .12); y /= np.abs(y).max(); put(fx, y, t0, g, at(x(t0 + d / 2), t0 + d / 2))
def swish(t0, d, g, lo=500, hi=3000, pan=0): q = tt(d); y = flt(rng.normal(0, 1, len(q)), (lo, hi), 'band') * np.sin(np.pi * q / d) ** 2; put(fx, y / np.abs(y).max(), t0, g, pan)
def beep(t0, f, d, g, pan=0): q = tt(d); put(fx, flt(np.sign(np.sin(2 * np.pi * f * q)), 2600, 'low') * np.minimum(1, q / .004) * np.minimum(1, (d - q) / .01), t0, g, pan)
def thud(t0, f, g, pan=0, d=.6): y = tt(d); put(fx, np.sin(2 * np.pi * (f * y + 4 * (1 - np.exp(-14 * y)))) * np.exp(-y * 8), t0, g, pan)
def slide(t0, d, f0, f1, g, pan=0): q = tt(d); f = np.linspace(f0, f1, len(q)); put(fx, np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * q / d) ** .7, t0, g, pan)
def quack(t0, g, pan, f=300, d=.22): q = tt(d); p = 2 * np.pi * np.cumsum(f * (1 - .25 * q / d)) / SR if False else 2 * np.pi * f * (q - .5 * q * q / d * .3); y = flt(np.sign(np.sin(p)) + .5 * np.sign(np.sin(p * 1.01)), (600, 2400), 'band') * np.sin(np.pi * q / d) ** .5; put(fx, y / np.abs(y).max(), t0, g, pan)
for a, b, g in ((0, 2.9, .11), (4.1, 4.95, .08), (5.4, 9.3, .09)): wheels(a, b, g)
wheels(11.7, 13.4, .17, 300, 2200, 24); wheels(13.4, 14.8, .17, 300, 2200, 26); wheels(14.7, 15.02, .12, 200, 900, 12)
for a in np.arange(5.7, 9.1, .42): put(fx, ken('creak2', 2.2), a, .05, 0)                       # one squeaky wheel
for a in (1.3, 13.9, 19.95, 22.3): swish(a, .35, .16, 900, 4000, at(V.DOOR, a)); bell(a + .08, 1319, .10, at(V.DOOR, a), .7); bell(a + .24, 1047, .10, at(V.DOOR, a), .8)      # automatic door
# ---- inside: one candle... one more thing
voice(.03, [('a', 0, .22, 1.2), ('i', .26, .24, 1.35), ('u', .64, .18, 1.2), ('i', .86, .12, 1.1), ('i', 1.0, .22, 1.35)], 255, .42, -500)
voice(3.07, [('u', 0, .34, 1.35), ('a', .48, .16, 1.1), ('a', .68, .2, 1.2), ('o', .9, .12, 1)], 255, .30, 480)
voice(4.37, [('i', 0, .1, 1.1), ('i', .14, .16, 1.2), ('i', .32, .12, 1.2), ('e', .5, .18, 1.35), ('o', .72, .3, 1.6)], 255, .42, 760)
for (fn, t0, *_), d, r in zip(V.LOOT, (.5, .5, .5, .5, .5, .6), (1.6, .8, 1.2, .62, .7, .5)):
    swish(t0, d, .15); put(fx, ken('dropLeather', r), t0 + d, .42, at(X(t0 + d), t0 + d)); put(fx, ken('metalPot2', 1.5), t0 + d + .02, .09, at(X(t0), t0)); slide(t0 + .05, d * .8, 300, 620, .05)
put(fx, ken('cardPlace2', .8), 3.2, .2, .1)
voice(5.68, [('o', 0, .24, 1.1), ('a', .44, .12, 1), ('i', .6, .34, 1.35)], 340, .34, 960, size=1.18); voice(6.77, [('e', 0, .22, 1.35), ('i', .3, .28, 1.3)], 255, .36, 1000); voice(7.6, [('u', 0, .34, 1.3), ('a', .5, .12, 1), ('a', .66, .26, 1.45)], 255, .32, 1230)
quack(8.36, .3, .1); quack(8.6, .2, .1, 330)
# ---- the milk
for i, m in enumerate((72, 76, 79, 84, 88, 91)): bell(9.2 + .07 * i, 440 * 2 ** ((m - 69) / 12), .12, .3, 1.8)
q = tt(1.7); ch = sum(np.sin(2 * np.pi * f * q + 2 * np.sin(2 * np.pi * 5 * q)) for f in (261.6, 329.6, 392, 523.3)) * np.sin(np.pi * q / 1.7) ** 1.2; put(fx, ch / np.abs(ch).max(), 9.0, .09, .2)
voice(9.32, [('a', 0, .14, 1.1), ('i', .2, .5, 1.5)], 255, .40, 1960); put(fx, ken('doorOpen_1', 1.3), 9.65, .3, .3); put(fx, ken('cardPlace1', .8), 10.05, .25, .3)
for a, d in ((10.43, .16), (10.64, .52)):
    q = tt(d); y = flt(sum(np.sign(np.sin(2 * np.pi * f * q)) for f in (349, 440)), (200, 2200), 'band') * np.minimum(1, q / .01) * np.minimum(1, (d - q) / .03); put(fx, y / np.abs(y).max(), a, .34, -.55)
voice(11.12, [('o', 0, .2, 1.3), ('i', .24, .5, 1.6)], 255, .52, 2030); swish(11.2, .55, .12); put(fx, ken('cardPlace3', .7), 11.75, .3, .4); put(fx, ken('doorClose_2', 1.1), 12.35, .4, .6); put(fx, ken('creak1', 1.5), 11.62, .25, 0)
voice(12.12, [('a', 0, .16, 1.15), ('i', .2, .92, 1.6)], 340, .50, 1550, size=1.18); whoom(12.2, 1.0, 1600, 500, .2)
# ---- paper roll avalanche + checkout
thud(12.74, 90, .4); put(fx, ken('dropLeather', .6), 12.74, .5, 0)
for k in range(22): a = 12.78 + k * .062 + rng.uniform(0, .05); put(fx, ken(f'cloth{k % 4 + 1}', rng.uniform(.9, 1.5)), a, .16 * rng.uniform(.6, 1), rng.uniform(-.6, .6)); k % 2 == 0 and thud(a, rng.uniform(150, 240), .10, rng.uniform(-.6, .6), .2)
for k, a in enumerate(np.linspace(13.72, 14.32, 9)): beep(a, 1180 + 40 * (k % 2), .045, .15, at(V.KX, a))
put(fx, ken('cloth1', .8), 14.0, .3, .2); put(fx, ken('metalLatch', 1.1), 13.95, .3, .2)
q = tt(1.1); y = flt(rng.normal(0, 1, len(q)), (1800, 6000), 'band') * (.5 + .5 * np.sign(np.sin(2 * np.pi * 34 * q))) * np.sin(np.pi * q / 1.1) ** .5; put(fx, y / np.abs(y).max(), 13.95, .10, .2)      # receipt printer
voice(14.42, [('a', 0, .1, .95), ('a', .12, .08, .95), ('a', .24, .14, .95), ('e', .4, .16, .85)], 150, .30, V.KX + 60, size=.95)
# ---- crash in the snow, everything lands on the car
put(fx, ken('metalPot1', .6), 15.0, .6, .1); thud(15.0, 60, .55); swish(14.98, .6, .4, 300, 2500)
slide(15.05, .6, 420, 900, .07); slide(15.05, .62, 950, 380, .06, .2)
for k in range(6): a = 15.75 + .08 * k; put(fx, ken('dropLeather', .62 + .07 * k), a, .42, at(V.CAR, a)); thud(a, 80 + 12 * k, .2, -.3, .3)
quack(16.22, .28, -.35)
steps(15.62, 15.8, .1, lambda s: -520, .4, .9)
voice(15.64, [('i', 0, .16, 1.2), ('a', .22, .42, 1.6)], 255, .46, -520); voice(15.72, [('i', 0, .14, 1.2), ('a', .2, .36, 1.5)], 340, .24, -655, size=1.18)
voice(16.92, [('e', 0, .2, 1.05), ('a', .24, .1, 1), ('i', .4, .34, 1.3)], 118, .44, -775, size=.88)
put(fx, ken('creak3', .9), 18.1, .12, .3)
voice(18.77, [('a', 0, .22, 1.4), ('e', .3, .12, 1.1), ('i', .46, .2, 1)], 118, .50, -775, size=.88); swish(18.7, .5, .22, 300, 2400, -.2); put(fx, ken('cloth4', .8), 18.75, .3, -.2)
voice(19.57, [('u', 0, .2, 1.3), ('i', .26, .12, 1.1), ('i', .42, .28, 1.2)], 118, .46, -700, size=.88)
for k, a in enumerate(np.arange(20.45, 22.3, .115)): put(fx, ken('switch7' if k % 2 else 'switch1', 1.8), a, .16, .1)                                                    # the hour ticks by
voice(21.38, [('i', 0, .1, 1), ('e', .14, .12, 1), ('a', .3, .1, .95), ('a', .46, .36, .85)], 340, .26, -655, size=1.18)
# ---- Dad's "two minutes"
wheels(22.4, 23.7, .16, 250, 1600, 20, V.KXX); q = tt(.45); slide(23.35, .42, 1500, 900, .05, .2)
voice(22.62, [('i', 0, .1, 1.1), ('a', .14, .14, 1.2), ('i', .32, .14, 1.3), ('i', .5, .12, 1.3), ('e', .66, .18, 1.45), ('o', .88, .46, 1.65)], 118, .62, -150, size=.88); whoom(22.7, 1.1, 100, -600, .16)
voice(24.37, [('i', 0, .3, 1.1)], 340, .24, -655, size=1.18); put(fx, ken('cardPlace2', 1.2), 24.78, .25, .3)
voice(25.07, [('a', 0, .2, 1.15), ('i', .28, .36, 1.45)], 118, .40, -180, size=.88); bell(25.72, 988, .18, 0, 1.2)
# ---- music: cheesy supermarket bossa in F; never stops
BPM = 138; B = 60 / BPM; hz = lambda m: 440 * 2 ** ((m - 69) / 12)
def bass(m, d=.42): q = tt(d); p = 2 * np.pi * hz(m) * q; return (np.sin(p) + .3 * np.sin(2 * p) + .1 * np.sin(3 * p)) * np.minimum(1, q / .008) * np.exp(-q * 4.5)
def organ(m, d): q = tt(d); p = 2 * np.pi * hz(m) * q + .25 * np.sin(2 * np.pi * 6 * q); return (np.sin(p) + .5 * np.sin(2 * p) + .25 * np.sin(4 * p)) * np.minimum(1, q / .01) * np.minimum(1, (d - q) / .03)
def vibe(m, d=.9): q = tt(d); p = 2 * np.pi * hz(m) * q; return (np.sin(p) + .22 * np.sin(4 * p) * np.exp(-q * 14)) * (1 + .25 * np.sin(2 * np.pi * 5.5 * q)) * np.minimum(1, q / .004) * np.exp(-q * 3.6)
def shaker(d, hi): q = tt(d); return flt(rng.normal(0, 1, len(q)), (hi, 9500), 'band') * np.exp(-q * 34) * np.minimum(1, q / .004)
def rim(): q = tt(.07); return (np.sin(2 * np.pi * 1700 * q) + .6 * np.sin(2 * np.pi * 820 * q)) * np.exp(-q * 70)
LEV = [(0, 1.0), (2.2, .8), (5.4, .85), (8.2, .9), (8.9, .45), (10.4, .5), (10.5, .15), (11.2, .2), (11.6, 1.3), (14.9, 1.3), (15.1, .3), (15.6, .7), (16.8, .6), (17.8, .16), (18.7, .2), (19.6, .6), (20.4, .7), (21.3, .4), (22.2, .3), (22.5, 1.25), (24.0, 1.15), (24.3, .15), (25.0, .2), (25.7, 1.1), (26, 1.1)]
CH = [(41, (57, 60, 64, 67)), (41, (57, 60, 64, 67)), (43, (58, 62, 65, 69)), (36, (58, 62, 64, 69)), (45, (55, 60, 64, 67)), (38, (54, 60, 64, 69)), (43, (58, 62, 65, 69)), (36, (58, 61, 64, 70))]
MEL = [72, 0, 0, 76, 0, 74, 72, 0, 69, 0, 72, 0, 0, 0, 67, 69, 70, 0, 0, 74, 0, 72, 70, 0, 69, 0, 67, 0, 64, 0, 0, 0, 76, 0, 79, 0, 0, 76, 74, 0, 72, 0, 0, 69, 0, 0, 72, 74, 77, 0, 76, 0, 74, 0, 70, 0, 72, 0, 73, 0, 76, 0, 0, 0]
b = 0
while b * B / 2 < T - .1:                                  # eighth notes
    q = b * B / 2; g = V.key(q, LEV); run = g > 1.05; root, ch = CH[(b // 8) % 8]
    if b % 8 in ((0, 3, 4, 7) if not run else (0, 2, 4, 6)): put(mu, bass(root + (0 if b % 8 in (0, 7, 6) else 7 if b % 8 != 2 else 12)), q, .62 * max(g, .2), -.05)
    if b % 16 in (0, 3, 6, 10, 13) and g > .18:
        for m in ch: put(mu, organ(m, .15), q, .085 * g, -.3)
    put(mu, shaker(.07, 5000), q, (.22 if b % 2 else .13) * max(g, .25), .35)
    if b % 16 in (0, 3, 6, 10, 12): put(mu, rim(), q, .22 * g, .2)
    if run: put(mu, shaker(.05, 3500), q + B / 4, .18 * g, -.3); b % 4 == 2 and put(mu, flt(rng.normal(0, 1, int(.13 * SR)), (900, 3600), 'band') * np.exp(-tt(.13)[:int(.13 * SR)] * 28), q, .4 * g, 0)
    n_ = MEL[b % 64]
    if n_ and g > .35: put(mu, vibe(n_), q, .36 * g, .25); run and put(mu, vibe(n_ + 12, .4), q, .16 * g, -.2)
    b += 1
# ---- mix
ir = np.stack([flt(rng.normal(0, 1, int(1.6 * SR)), 3600, 'low') * np.exp(-tt(1.6) * 4) for _ in range(2)], 1); ir /= np.sqrt((ir ** 2).sum(0)); dry = fx + vo; wet = np.stack([fftconvolve(dry[:, c], ir[:, c])[:len(dry)] for c in range(2)], 1)
e = np.abs(dry).max(1); e = sosfilt(butter(1, 4, 'low', fs=SR, output='sos'), e); mu *= (1 / (1 + 5 * np.clip(e, 0, None)))[:, None]
m = (dry + .16 * wet + .30 * mu)[:n]; m = np.stack([flt(m[:, c], 35, 'high') for c in range(2)], 1); m = np.tanh(m / np.abs(m).max() * 1.6); m /= np.abs(m).max() / .89; m[-int(.12 * SR):] *= np.linspace(1, 0, int(.12 * SR))[:, None]
with wave.open('out/ink_milk_raw.wav', 'wb') as f: f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes((m * 32767).astype(np.int16).tobytes())
for nm, bus in (('fx', fx), ('voice', vo), ('music', mu * .3)): print(nm, 'rms dB', round(20 * np.log10(np.sqrt((bus ** 2).mean())), 1), 'peak', round(np.abs(bus).max(), 2))
