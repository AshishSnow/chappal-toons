"""Sound for ink_roadtrip: CC0 foley (Kenney) + mumble voices + an original swung country road-trip tune (G major, 116 BPM,
walking bass, brushed snare, plucked banjo rolls, reedy harmonica lead) that never stops, thinning out in the quiet 'uh-oh' moment."""
import re, numpy as np
src = open('ink_whisper_audio.py').read().replace('import ink_whisper as V', 'import ink_roadtrip as V').split('# ---- room:')[0]
exec(src)                                                  # same tools: put, at, ken, voice, whoom, bell, flt, tt
from ink_roadtrip import carX, SX, TS, TB, BUMPS, DOOR, PRES, dad_feet, kid_x, CS
at = lambda x, t: (x - V.spline(min(t, T), V.CAMX)) / 620
def swish(t0, d, g, lo=500, hi=3000, pan=0): q = tt(d); y = flt(rng.normal(0, 1, len(q)), (lo, hi), 'band') * np.sin(np.pi * q / d) ** 2; put(fx, y / np.abs(y).max(), t0, g, pan)
def thud(t0, g, pan=0, f=70): q = tt(.35); y = np.sin(2 * np.pi * (f * q + 20 * (1 - np.exp(-12 * q)))) * np.exp(-q * 11); put(fx, y, t0, g, pan)
def meow(t0, g, pan, d=.5): q = tt(d); f = 560 + 360 * np.sin(np.pi * np.minimum(1, q / d * 1.15)) ** 1.4; ph = 2 * np.pi * np.cumsum(f) / SR; y = flt(np.sin(ph) + .6 * np.sin(2 * ph) + .4 * np.sin(3 * ph), (500, 3000), 'band') * np.sin(np.pi * q / d) ** .6; put(fx, y / np.abs(y).max(), t0, g, pan)
kx = lambda s: carX(s) - 105 * CS; dxi = lambda s: carX(s) + 215 * CS; mxi = lambda s: carX(s) + 95 * CS
# ---- the car: engine + tyres on the road, idling after the stop
q = tt(T); run = np.interp(q, [0, TB, TS, TS + .05, T], [1, 1, .55, .12, .12]); f0 = np.interp(q, [0, TB, TS, TS + .3, T], [48, 48, 34, 26, 26])
ph = np.cumsum(f0) / SR; eng = flt((2 * (ph % 1) - 1) + .5 * np.sin(2 * np.pi * ph * 2), 260, 'low') * (1 + .15 * np.sin(2 * np.pi * 3 * q))
rd = flt(rng.normal(0, 1, len(q)), (120, 900), 'band'); rd /= np.abs(rd).max(); eng /= np.abs(eng).max()
put(fx, eng * (.10 + .06 * run), 0, 1, 0); put(fx, rd * .07 * np.interp(q, [0, TB, TS, TS + .02], [1, 1, .7, 0]), 0, 1, 0)
w = flt(rng.normal(0, 1, len(q)), (300, 1400), 'band'); put(fx, w / np.abs(w).max() * (.02 + .02 * run), 0, 1, 0)
for k in range(1, 12):                                     # telephone poles + signs whooshing past
    s = (k * 1100 - 30) / 800
    if s < TB: swish(s - .12, .3, .05, 700, 3500, 0)
for x in (1950, 4380, 5000, 8100): s = (x - 30) / 800; swish(s - .2, .45, .1, 400, 2500, 0)
# ---- act 1: "I NEED TO PEE!!" / "We're NOT stopping."
voice(.03, [('i', 0, .14, 1.1), ('i', .18, .16, 1.15), ('u', .38, .14, 1.2), ('i', .58, .6, 1.5)], 340, .62, kx(.3), size=1.18)
for j in range(6): put(fx, ken(f'cloth{j % 4 + 1}', 1.4), .1 + .2 * j, .1, at(kx(.5), .5))
voice(1.42, [('i', 0, .16, 1.0), ('a', .2, .18, .95), ('o', .45, .26, 1.1), ('a', .78, .14, 1.0), ('i', 1.0, .36, .85)], 118, .5, dxi(2), size=.88)
def slurp(t0, d, g, pan): q = tt(d); y = flt(rng.normal(0, 1, len(q)), (900, 4200), 'band') * (.6 + .4 * np.sin(2 * np.pi * 23 * q)) * np.sin(np.pi * q / d) ** .5; put(fx, y / np.abs(y).max(), t0, g, pan)
def gulp(t0, g, pan): q = tt(.16); y = np.sin(2 * np.pi * (260 * q - 500 * q * q)) * np.sin(np.pi * q / .16); put(fx, y, t0, g, pan)
slurp(3.05, .4, .13, at(dxi(3), 3)); gulp(3.5, .25, at(dxi(3), 3))
voice(3.32, [('i', 0, .12, 1.1), ('a', .14, .12, 1.0), ('e', .3, .16, 1.15), ('e', .5, .14, 1.25), ('e', .68, .34, 1.5)], 340, .58, kx(3.5), size=1.18)
voice(4.52, [('a', 0, .2, 1.0), ('a', .26, .14, 1.05), ('i', .45, .16, .95), ('e', .7, .14, 1.0), ('a', 1.0, .3, .9)], 118, .46, dxi(5), size=.88)
slurp(6.0, .5, .16, at(dxi(6), 6))
for k in range(3): gulp(6.48 + .16 * k, .3, at(dxi(6), 6))
# ---- bumps: thump, rattle, the kid flies up (and bonks the roof on the third one)
for k, b in enumerate(BUMPS):
    thud(b, .45 + .1 * k, at(carX(b), b)); put(fx, ken('dropLeather', .55), b + .02, .35, at(carX(b), b)); put(fx, ken('metalPot2', 1.6), b + .05, .06 + .03 * k, at(carX(b), b))
    for j in range(4): put(fx, ken(f'chipsCollide{j + 1}', 1.3), b + .04 + .05 * j, .06, 0)
    voice(b + .06, [('u', 0, .34 + .1 * k, 1.3 + .1 * k)], 340, .42 + .08 * k, kx(b), size=1.18)
put(fx, ken('metalPot1', .9), 7.86, .32, at(kx(7.8), 7.8)); meow(6.45, .12, at(carX(6.4) - 300, 6.4))
voice(8.32, [('o', 0, .26, 1.1), ('i', .52, .3, .95)], 118, .6, dxi(8.4), size=.88); whoom(8.32, .8, dxi(8.4), 0, .12)
voice(9.72, [('e', 0, .12, 1.0), ('i', .14, .44, 1.45)], 340, .45, kx(10), size=1.18)
slurp(9.62, .95, .15, at(dxi(9.8), 9.8))
for k in range(4): gulp(9.7 + .22 * k, .2, at(dxi(9.8), 9.8))
for j in range(5): put(fx, ken(f'chipsHandle{j % 6 + 1}', 1.5), 11.0 + .1 * j, .06, at(dxi(11), 11))          # shaking the empty cup
# ---- the quiet: "...uh-oh." "...honey?" "Hmm?"
voice(10.98, [('u', 0, .14, 1.0), ('o', .26, .3, .85)], 118, .24, dxi(11), size=.88)
voice(11.92, [('a', 0, .2, 1.0), ('i', .28, .3, 1.2)], 118, .26, dxi(12), size=.88); voice(12.57, [('m', 0, .34, 1.15)], 255, .26, mxi(12.6))
def tick(t0): put(fx, ken('click3', 1.2), t0, .14, at(carX(t0) + 380, t0))
for k in range(int((TS + .3 - 12.95) / .25)): tick(12.95 + .25 * k)
# ---- "WE'RE STOPPING!!": brakes, skid, the jolt, the snowbank, the presents
voice(13.06, [('i', 0, .2, 1.2), ('a', .26, .2, 1.35), ('o', .5, .2, 1.45), ('i', .74, .4, 1.6)], 118, .7, dxi(13.4), size=.88); whoom(13.06, 1.2, dxi(13.4), 400, .25)
q = tt(TS - TB); f = 1900 + 500 * np.sin(2 * np.pi * 4.5 * q) * np.exp(-q); y = .5 * np.sin(2 * np.pi * np.cumsum(f) / SR) + flt(rng.normal(0, 1, len(q)), (1500, 5000), 'band'); y *= np.minimum(1, q / .05) * np.minimum(1, (TS - TB - q) / .05)
put(fx, y / np.abs(y).max(), TB, .16, 0)
thud(TS, .9, at(SX + 380, TS), 55); put(fx, ken('dropLeather', .45), TS, .7, at(SX + 380, TS)); put(fx, ken('metalPot3', .7), TS + .02, .15, 0)
q = tt(.9); y = flt(rng.normal(0, 1, len(q)), 1800, 'low') * np.exp(-q * 5); put(fx, y / np.abs(y).max(), TS + .01, .35, at(SX + 380, TS))
for k, p in enumerate(PRES):
    swish(TS + .05, p['d'] * .8, .09, 400, 2200, at(p['to'][0], TS + .4)); put(fx, ken(f'cardPlace{k + 1}', .6), TS + p['d'], .4, at(p['to'][0], TS + p['d'])); thud(TS + p['d'], .25, at(p['to'][0], TS + p['d']), 110)
meow(13.12, .1, at(carX(13) - 300, 13), .35)
# ---- Dad: out, run, slip, belly slide, BONK
put(fx, ken('doorOpen_1', 1.1), 14.7, .45, at(dxi(14.7), 14.7)); voice(14.76, [('u', 0, .16, 1.3), ('i', .2, .3, 1.5)], 118, .62, dad_feet(15), size=.88)
for s in (15.02, 15.14, 15.26): put(fx, ken('footstep06', .8), s, .4, at(dad_feet(s), s))
swish(15.28, .3, .22, 600, 4000, at(dad_feet(15.3), 15.3)); voice(15.36, [('o', 0, .3, 1.3), ('a', .32, .9, 1.55)], 118, .62, dad_feet(15.6), size=.88)
q = tt(1.25); y = flt(rng.normal(0, 1, len(q)), (1800, 7000), 'band') * np.minimum(1, q / .05) * np.exp(-q * 1.6); y /= np.abs(y).max()
pn = np.interp(q, [0, 1.25], [at(SX + 700, 15.6), at(SX + 1100, 16.6)]); a = (np.clip(pn, -.5, .5) + 1) * np.pi / 4; i = int(15.48 * SR); fx[i:i + len(q), 0] += y * .2 * np.cos(a); fx[i:i + len(q), 1] += y * .2 * np.sin(a)
thud(15.48, .5, at(SX + 600, 15.5), 60); put(fx, ken('cloth3', .7), 15.5, .3, 0)
thud(16.7, .8, at(DOOR - 80, 16.7), 80); put(fx, ken('doorClose_2', .6), 16.7, .55, at(DOOR - 80, 16.7))
for k in range(3): bell(16.85 + .14 * k, (1760, 2093, 2637)[k], .07, at(DOOR - 60, 16.9), .6)
# ---- the kid: out of the car, sprint, over Dad's back, into the restroom
put(fx, ken('doorOpen_2', 1.2), 15.46, .3, at(kx(15.5), 15.5))
s = 15.78
while s < 17.2: put(fx, ken(f'footstep0{int(s * 10) % 10}', 1.5), s, .18, at(kid_x(s), s)); s += .17
for k, s in enumerate((17.35, 17.6, 17.85)): put(fx, ken('cloth1', 1.1), s, .3, at(kid_x(s), s)); thud(s, .25, at(kid_x(s), s), 90); voice(s + .02, [('o', 0, .16, .9)], 118, .32, kid_x(s), size=.88)
put(fx, ken('doorOpen_1', 1.0), 17.96, .4, at(DOOR, 18)); voice(18.02, [('a', 0, .16, 1.1), ('a', .2, .14, 1.15), ('a', .45, .34, 1.35)], 340, .45, DOOR, size=1.18)
put(fx, ken('doorClose_4', .9), 18.5, .75, at(DOOR, 18.5)); thud(18.5, .4, at(DOOR, 18.5), 70); put(fx, ken('metalLatch', 1.0), 18.62, .4, at(DOOR, 18.6)); put(fx, ken('cardSlide2', 1.2), 18.64, .25, at(DOOR, 18.6))
# ---- Dad: "NOOOO!!", knock knock, Mom strolls over, the kid from inside
put(fx, ken('cloth4', .8), 19.0, .3, 0)
voice(19.46, [('o', 0, .85, 1.5)], 118, .7, DOOR - 170, size=.88); whoom(19.46, 1.2, DOOR - 170, -300, .24)
for k in range(4): put(fx, ken('bookPlace1', .75), 20.5 + .17 * k, .5, at(DOOR - 60, 20.6)); thud(20.5 + .17 * k, .2, at(DOOR - 60, 20.6), 120)
put(fx, ken('doorOpen_2', .9), 18.95, .22, at(SX + 120, 19)); s = 19.3
while s < 21.3: put(fx, ken(f'footstep0{int(s * 7) % 10}', 1.25), s, .12, at(SX + 420 + (s - 19.25) / 2.05 * 515, s)); s += .4
s = 21.4
while s < T - .2: put(fx, ken(f'footstep0{int(s * 9) % 10}', 1.05), s, .1, at(DOOR - 170, s)); s += .17     # Dad's pee dance
voice(21.47, [('a', 0, .1, 1.0), ('e', .14, .2, 1.05), ('a', .42, .12, .95), ('e', .58, .14, 1.0), ('a', .78, .24, 1.1), ('o', 1.1, .3, .9)], 255, .36, SX + 935)
q = tt(1.5); vbuf = np.zeros((n + 3 * SR, 2)); vo_save = vo.copy()
voice(23.22, [('a', 0, .14, 1.1), ('i', .18, .16, 1.0), ('e', .4, .12, 1.15), ('a', .58, .2, 1.2), ('i', .86, .5, 1.45)], 340, .5, DOOR, size=1.18)
d = vo - vo_save; i0 = int(23.2 * SR); i1 = int(24.8 * SR); vo[i0:i1] = vo_save[i0:i1] + np.stack([flt(d[i0:i1, c], 900, 'low') * 1.6 for c in range(2)], 1)     # muffled behind the door
for k in range(8): put(fx, ken('metalClick', 1.3), 23.2 + .17 * k, .08, at(DOOR, 23.5))
voice(24.2, [('e', 0, .5, 1.4)], 118, .3, DOOR - 170, size=.88)
# ---- music: swung country road-trip shuffle in G, never stops
BPM = 116; B = 60 / BPM; hz = lambda m: 440 * 2 ** ((m - 69) / 12); SW = .58                     # swing: the off-beat eighth comes late
def bass(m, d=.42): q = tt(d); p = 2 * np.pi * hz(m) * q; return (np.sin(p) + .35 * np.sin(2 * p) + .15 * np.sin(3 * p)) * np.minimum(1, q / .006) * np.exp(-q * 4.5)
def pluck(m, d=.4):
    f = hz(m); L = max(2, int(SR / f)); b_ = flt(rng.uniform(-1, 1, L), 7500, 'low'); k = int(d * SR); o = np.zeros(k); o[:L] = b_[:k]
    for i in range(L, k, L): s_ = o[i - L:i]; s_ = .49 * (s_ + np.roll(s_, 1)); o[i:i + L] = s_[:len(o[i:i + L])]
    q = np.arange(k) / SR; return o / (np.abs(o).max() + 1e-9) * np.exp(-q * 7) * np.minimum(1, (d - q) / .02)
def harp(m, d):
    q = tt(d); f = hz(m) * (1 + .006 * np.sin(2 * np.pi * 5.5 * q) * np.minimum(1, q / .2)); ph = np.cumsum(f) / SR; y = (2 * (ph % 1) - 1) * .6 + np.sign(np.sin(2 * np.pi * ph)) * .4
    y = flt(y, (700, 3200), 'band'); return y / (np.abs(y).max() + 1e-9) * np.minimum(1, q / .03) * np.minimum(1, (d - q) / .06) * (1 + .25 * np.sin(2 * np.pi * 7 * q))
def brush_(d=.14): q = tt(d); return flt(rng.normal(0, 1, len(q)), (1500, 8000), 'band') * np.exp(-q * 28)
def kick(): q = tt(.2); return np.sin(2 * np.pi * (52 * q + 30 * (1 - np.exp(-30 * q)))) * np.exp(-q * 14)
LEV = [(0, 1.0), (10.6, 1.0), (10.9, .14), (12.95, .2), (13.05, 1.25), (14.3, 1.25), (14.5, .9), (16.7, .9), (16.8, .3), (17.2, .9), (18.45, .9), (18.6, .2), (19.4, .65), (21.3, .65), (21.45, .28), (23.1, .28), (23.2, 1.1), (T, 1.15)]
CH = [55, 55, 60, 55, 62, 62, 55, 55]                       # G G C G D D G G (one chord per bar)
MEL = [74, 0, 71, 74, 76, 74, 71, 0, 72, 0, 76, 72, 71, 69, 67, 0, 74, 0, 71, 74, 79, 0, 78, 76, 74, 0, 72, 69, 71, 0, 0, 0]
b = 0
while b * B / 2 < T - .05:
    q = b * B / 2 + (B / 2 * (SW - .5) * 2 if b % 2 else 0); g = V.key(q, LEV); r = CH[(b // 8) % 8]; beat = b // 2
    if b % 2 == 0: put(mu, bass(r - 12 + (0, 7, 0, 7)[beat % 4] - (5 if beat % 4 in (1, 3) else 0)), q, .7 * max(g, .25), -.05)
    if b % 4 == 2: put(mu, brush_(.2), q, .32 * g, .15)
    if b % 8 == 0: put(mu, kick(), q, .5 * g, 0)
    put(mu, brush_(.06), q, (.10 if b % 2 else .05) * g, .25)
    third = 4 if r != 62 else 4; roll = (0, 7, 12, third + 12, 7, 12, 0, third + 12)[b % 8]
    if g > .18: put(mu, pluck(r + roll, .3), q, .2 * g, -.3)
    n_ = MEL[b % 32]
    if n_ and g > .5: L_ = B * (1.0 if MEL[(b + 1) % 32] == 0 else .5); put(mu, harp(n_, L_ * .95), q, .18 * g, .25)
    b += 1
# ---- mix
ir = np.stack([flt(rng.normal(0, 1, int(1.2 * SR)), 3600, 'low') * np.exp(-tt(1.2) * 6) for _ in range(2)], 1); ir /= np.sqrt((ir ** 2).sum(0)); dry = fx + vo; wet = np.stack([fftconvolve(dry[:, c], ir[:, c])[:len(dry)] for c in range(2)], 1)
e = np.abs(vo).max(1) + .4 * np.abs(fx).max(1); e = sosfilt(butter(1, 4, 'low', fs=SR, output='sos'), e); mu *= (1 / (1 + 5 * np.clip(e, 0, None)))[:, None]
m = (dry + .10 * wet + .30 * mu)[:n]; m = np.stack([flt(m[:, c], 35, 'high') for c in range(2)], 1); m = np.tanh(m / np.abs(m).max() * 1.6); m /= np.abs(m).max() / .89; m[-int(.12 * SR):] *= np.linspace(1, 0, int(.12 * SR))[:, None]
with wave.open('out/ink_roadtrip_raw.wav', 'wb') as f: f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes((m * 32767).astype(np.int16).tobytes())
for nm, bus in (('fx', fx), ('voice', vo), ('music', mu * .3)): print(nm, 'rms dB', round(20 * np.log10(np.sqrt((bus ** 2).mean())), 1), 'peak', round(np.abs(bus).max(), 2))
