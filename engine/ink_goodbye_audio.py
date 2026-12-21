"""Sound for ink_goodbye: object sounds only (Ashish, 21 Dec 2026: no voices, no music - same as the final revolving_door mix).
CC0 foley (Kenney) for steps, keys, doors, cloth + soft synths for the car horn, the geese, the clock and the wind.
voice() is still called: it is muted in the mix and only writes the syllable times for the lip-sync."""
import numpy as np
src = open('ink_whisper_audio.py').read().replace('import ink_whisper as V', 'import ink_goodbye as V').split('# ---- room:')[0]
exec(src); exec(open('ink_voice.py').read())
at = lambda x, t: max(-.9, min(.9, (x - V.spline(min(t, T), V.CAMX)) / 620))
def thud(t0, f, g, pan=0, d=.6): y = tt(d); put(fx, np.sin(2 * np.pi * (f * y + 4 * (1 - np.exp(-14 * y)))) * np.exp(-y * 8), t0, g, pan)
def swish(t0, d, g, lo=300, hi=1500, pan=0): q = tt(d); y = flt(rng.normal(0, 1, len(q)), (lo, hi), 'band') * np.sin(np.pi * q / d) ** 2; put(fx, y / np.abs(y).max(), t0, g, pan)
def steps(t0, t1, gap, x0, x1, g, r=1.1, snow=True):
    s = t0; k = 0
    while s < t1:
        x = x0 + (x1 - x0) * (s - t0) / max(.01, t1 - t0); put(fx, flt(ken(f'footstep0{k % 10}', r * (.78 if snow else 1)), 2200, 'low'), s, g, at(x, s))
        if snow: put(fx, flt(ken('cloth' + str(1 + k % 4), 1.3), 2500, 'low'), s, g * .5, at(x, s))
        s += gap; k += 1
def horn(t0, d, g, x):
    q = tt(d); y = sum(a * np.sin(2 * np.pi * f * h * q) for f in (311, 392) for h, a in ((1, 1), (2, .45), (3, .25))); put(fx, flt(y, 1500, 'low') / 2.5 * np.minimum(1, q / .03) * np.minimum(1, (d - q) / .12), t0, g, at(x, t0))
def goose(t0, g, x, f=300, d=.2):
    """one soft goose honk: voice-crack jump up, then sag"""
    q = tt(d); p = 2 * np.pi * np.cumsum(f * (np.where(q < .045, .72, 1.0) - .12 * q / d)) / SR; y = np.sin(p) + .7 * np.sin(2 * p) + .45 * np.sin(3 * p) + .2 * np.sin(4 * p)
    y = flt(flt(y, (380, 1300), 'band', 1), 1800, 'low'); put(fx, y / np.abs(y).max() * np.minimum(1, q / .015) * np.minimum(1, (d - q) / .06), t0, g, at(x, t0))
def tick(t0, g, hi): put(fx, flt(ken('switch7' if hi else 'switch9', .7), 1800, 'low'), t0, g, at(2215, t0))
MOM, DAD, KID, GRN = 255, 118, 340, 220
# ---- winter wind, gusts up while the hours fly by
q = tt(T); h = flt(rng.normal(0, 1, len(q)), (180, 800), 'band'); lv = np.interp(q, [0, 9.3, 10, 10.8, 11.4, 22.2, 23.2, 24.2, T], [.03, .03, .12, .12, .035, .035, .13, .05, .03]); put(fx, h / np.abs(h).max() * lv * (1 + .3 * np.sin(2 * np.pi * .13 * q)), 0, 1)
# ---- lips (muted): who says what, when
voice(.1, [('o', 0, .25, 1.1), ('e', .28, .16, 1.1), ('a', .5, .4, 1.25)], MOM, .4, 2050)
voice(1.07, [('o', 0, .2, 1.3), ('o', .3, .2, 1.35), ('o', .6, .3, 1.45)], DAD, .5, 1700)
voice(3.82, [('e', 0, .2, 1), ('o', .3, .3, 1.15)], DAD, .4, 300); voice(4.72, [('o', 0, .16, 1), ('e', .2, .2, 1.1), ('e', .45, .2, .9)], DAD, .4, 300)
voice(6.02, [('o', 0, .22, 1.3), ('a', .3, .16, 1.1), ('o', .5, .16, 1.15), ('e', .7, .4, 1)], MOM, .4, 1635); voice(7.32, [('o', 0, .85, 1.4)], KID, .4, 1515); voice(8.45, [('a', 0, .16, 1), ('e', .2, .2, 1), ('a', .45, .24, .9)], MOM, .3, 1635)
s = 9.45
while s < 13.2: voice(s, [('a', 0, .13, 1.1), ('e', .17, .13, 1), ('o', .36, .16, 1.05)], MOM, .2, 1635); s += .66
voice(7.35, [('e', 0, .2, 1), ('a', .3, .3, 1)], GRN, .2, 1815); voice(9.35, [('a', 0, .2, 1), ('a', .4, .2, 1), ('a', .8, .3, 1)], GRN, .2, 1815)
for s in (14.45, 15.0, 15.45): voice(s, [('o', 0, .13, 1.1), ('e', .17, .13, 1), ('a', .34, .16, 1.05)], MOM, .2, 1635)
voice(15.44, [('a', 0, .22, 1.2), ('i', .3, .26, 1)], DAD, .5, 1330)
for s in (16.45, 16.95, 17.45, 18.45): voice(s, [('a', 0, .13, 1.1), ('e', .17, .13, 1), ('i', .33, .14, 1.05)], MOM, .3, 1000)
voice(18.94, [('a', 0, .16, 1), ('i', .22, .3, .9)], DAD, .4, 330); voice(V.ASK + .02, [('o', 0, .25, 1), ('a', .5, .16, 1.1), ('a', .72, .14, 1.1), ('a', .92, .3, 1.25)], GRN, .4, -70); voice(21.12, [('e', 0, .5, 1.5)], DAD, .5, 330)
s = 21.92
while s < 25.3: voice(s, [('a', 0, .12, 1.1), ('e', .15, .1, 1.2), ('o', .3, .12, 1)], DAD, .2, 330); s += .5
voice(24.37, [('i', 0, .12, 1), ('i', .18, .3, 1), ('i', .55, .16, .95), ('a', .75, .35, .85)], KID, .4, 726)
# ---- opening: keys, clock, the sprint
for k in range(3): put(fx, flt(ken('handleCoins' if k % 2 else 'handleCoins2', 1.0), 3500, 'low'), .05 + .5 * k, .22, at(1650, .1))
for k in range(4): put(fx, flt(ken(f'footstep0{k}', 1.4), 2000, 'low'), .15 + .35 * k, .16, at(1900, .2)); tick(.1 + .4 * k, .1, k % 2)
steps(1.4, 3.05, .27, 1750, 420, .3, .95); steps(1.52, 3.2, .27, 1900, 850, .2, 1.4); swish(1.4, 1.7, .1)
for t0, x in ((3.05, 420), (3.2, 800)): swish(t0, .25, .12, pan=at(x, t0))
thud(V.IN1, 85, .5, at(300, V.IN1), .35); put(fx, flt(ken('doorClose_2', .85), 2500, 'low'), V.IN1, .4, at(300, V.IN1)); put(fx, flt(ken('doorClose_3', .95), 2500, 'low'), V.IN1 + .16, .32, at(740, V.IN1 + .1))
put(fx, flt(ken('handleSmallLeather', .8), 2500, 'low'), 3.85, .16, at(300, 3.85))
# ---- the kid is sent back, the hours fly by
put(fx, flt(ken('doorOpen_1', 1.1), 2500, 'low'), V.OUT_K - .1, .3, at(740, V.OUT_K)); steps(V.OUT_K + .25, V.AT_K, .31, 900, 1515, .24, 1.25)
for k in range(5): put(fx, flt(ken('cloth' + str(1 + k % 4), 1.1), 2500, 'low'), 7.35 + .2 * k, .2, at(1560, 7.4))
for k in range(4): put(fx, flt(ken('cloth2', .8), 1800, 'low'), 8.45 + .2 * k, .16, at(1540, 8.5))
for k in range(8): tick(5.7 + .5 * k, .12 + .02 * k, k % 2)
for k in range(6): tick(9.5 + .27 * k, .26, k % 2)
swish(9.5, 1.5, .16, 250, 1200)
# ---- HOOOONK ... honk?
put(fx, flt(ken('handleSmallLeather2', .8), 2500, 'low'), 11.35, .2, 0); horn(V.HONK, 1.0, .62, 300); thud(V.HONK, 60, .4, 0, .8); swish(V.HONK + .3, 1.2, .1, 200, 1000)
for k in range(3): thud(12.55 + .13 * k, 130 - 15 * k, .12, at(1000, 12.6), .2)
goose(12.62, .3, 1300, 285, .26)
r = np.random.default_rng(4)
for k, s in enumerate((13.02, 13.2, 13.36, 13.54, 13.7, 13.88, 14.06)): goose(s, .42 - .03 * k, 1200 + 110 * k, 300 + 22 * ((k * 3) % 5), .19)
steps(12.98, 14.2, .17, 1200, 2300, .24, 1.3); swish(13.0, 1.4, .3, 250, 1400)
for k in range(5): put(fx, flt(ken('cloth' + str(1 + k % 4), .8), 2200, 'low'), 13.2 + .19 * k, .34, at(1300 + 110 * k, 13.4))
thud(13.55, 90, .5, at(1515, 13.55), .4); thud(14.05, 75, .5, at(1515, 14.05), .4); put(fx, flt(ken('dropLeather', .9), 2500, 'low'), 14.05, .3, at(1515, 14.05)); put(fx, flt(ken('cloth1', .9), 2500, 'low'), 14.15, .25, at(1635, 14.15))
goose(14.95, .16, 1515, 330, .16)
# ---- Dad has had enough
put(fx, flt(ken('doorClose_4', .8), 2500, 'low'), 14.2, .3, -.7); steps(14.35, 15.4, .2, 420, 1330, .36, .75)
put(fx, flt(ken('clothBelt', .8), 2500, 'low'), V.LIFT, .4, at(1600, V.LIFT)); swish(V.LIFT, .35, .22, pan=at(1600, V.LIFT)); goose(16.12, .22, 1500, 345, .2)
steps(16.3, V.CAR2, .25, 1330, 520, .32, .75); steps(16.65, 18.35, .3, 1490, 850, .14, 1.4); steps(16.55, 18.95, .21, 1815, -70, .14, 1.2)
thud(V.CAR2 + .27, 80, .55, at(510, 18.4), .4); put(fx, flt(ken('dropLeather', .8), 2500, 'low'), V.CAR2 + .27, .4, at(510, 18.4)); thud(V.CAR2 + .6, 70, .6, at(740, 18.7), .4); put(fx, flt(ken('doorClose_1', .8), 2500, 'low'), V.CAR2 + .6, .5, at(600, 18.7))
goose(19.65, .16, 520, 320, .16)
# ---- how's the CAR? ... and the sun comes up again
put(fx, flt(ken('creak2', .9), 1800, 'low'), 20.75, .12, at(330, 20.8))
for k in range(2): thud(21.35 + .28 * k, 85, .3, at(330, 21.3), .25)
put(fx, flt(ken('metalLatch', .8), 2500, 'low'), V.HOOD - .12, .35, at(60, V.HOOD)); put(fx, flt(ken('creak1', .9), 2000, 'low'), V.HOOD, .4, at(60, V.HOOD)); thud(V.HOOD + .25, 95, .35, at(60, V.HOOD), .3)
for k in range(5): put(fx, flt(ken(f'metalPot{1 + k % 3}', .7), 1600, 'low'), 22.35 + .38 * k, .1, at(60, 22.4))
swish(22.2, 2.0, .2, 220, 1200); thud(23.6, 65, .3, .2, .6); thud(24.15, 60, .3, .1, .6)
goose(24.2, .14, 780, 310, .16); goose(25.05, .2, 520, 285, .28)
# ---- mix
ir = np.stack([flt(rng.normal(0, 1, int(1.0 * SR)), 3000, 'low') * np.exp(-tt(1.0) * 5) for _ in range(2)], 1); ir /= np.sqrt((ir ** 2).sum(0)); vo[:] = 0; dry = fx
wet = np.stack([fftconvolve(dry[:, c], ir[:, c])[:len(dry)] for c in range(2)], 1); m = (dry + .12 * wet)[:n]; m = np.stack([flt(flt(m[:, c], 35, 'high'), 7000, 'low', 1) for c in range(2)], 1); m = np.tanh(m / np.abs(m).max() * 1.1); m /= np.abs(m).max() / .89; m[-int(.12 * SR):] *= np.linspace(1, 0, int(.12 * SR))[:, None]
with wave.open('out/ink_goodbye_raw.wav', 'wb') as f: f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes((m * 32767).astype(np.int16).tobytes())
dump_lips('ink_goodbye'); S = np.abs(np.fft.rfft(m[:, 0])) ** 2; fr = np.fft.rfftfreq(n, 1 / SR); print('2-5 kHz share', round(100 * S[(fr > 2000) & (fr < 5000)].sum() / S.sum(), 2), '%')
print('rms per 1.6 s', [round(20 * np.log10(np.sqrt((m[int(a * SR):int((a + 1.6) * SR)] ** 2).mean()) + 1e-9)) for a in np.arange(0, 24, 1.6)])
