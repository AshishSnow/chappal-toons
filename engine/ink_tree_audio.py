"""Sound for ink_tree: CC0 foley (Kenney) + mumble voices + an original 'lumberjack shuffle' (F major, 126 BPM, swung:
plucked Karplus-Strong bass, kalimba lead, felt-piano off-beat chords, shaker + sleigh-bell ticks). It trudges with Dad's
pushing, tightens on each strain, drops out on every BOING/THUNK, tiptoes while the kid walks over, swells through the flip
and the long slide, stops dead on the WHOMP and comes back as a small deadpan waltz-ish tag for '...PERFECT.'"""
import numpy as np
src = open('ink_whisper_audio.py').read().replace('import ink_whisper as V', 'import ink_tree as V').split('# ---- room:')[0]
exec(src)                                                  # same tools: put, at, ken, voice, whoom, bell
at = lambda x, t: max(-.9, min(.9, (x - V.spline(min(t, T), V.CAMX)) / 620))
def thud(t0, f, g, pan=0, d=.6): y = tt(d); put(fx, np.sin(2 * np.pi * (f * y + 4 * (1 - np.exp(-14 * y)))) * np.exp(-y * 8), t0, g, pan)
def swish(t0, d, g, lo=500, hi=3000, pan=0): q = tt(d); y = flt(rng.normal(0, 1, len(q)), (lo, hi), 'band') * np.sin(np.pi * q / d) ** 2; put(fx, y / np.abs(y).max(), t0, g, pan)
def boing(t0, g, pan=0, d=.7): q = tt(d); f = 180 + 60 * np.sin(2 * np.pi * 9 * q) * np.exp(-q * 4); put(fx, np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-q * 4) * np.minimum(1, q / .005), t0, g, pan)
def rustle(t0, d, g, x):
    s = t0
    while s < t0 + d: put(fx, ken(('cloth1', 'cloth2', 'cloth3', 'cloth4')[int(s * 13) % 4], 1.2 + .3 * rng.random()), s, g, at(x, s)); s += .09
def crunch(t0, t1, gap, x0, x1, g):
    s = t0; k = 0
    while s < t1: x = x0 + (x1 - x0) * (s - t0) / max(.01, t1 - t0); put(fx, ken(f'footstep0{k % 10}', .78), s, g, at(x, s)); put(fx, ken('cloth' + str(1 + k % 4), 1.6), s, g * .4, at(x, s)); s += gap; k += 1
def steps(t0, t1, gap, x0, x1, g):
    s = t0; k = 0
    while s < t1: x = x0 + (x1 - x0) * (s - t0) / max(.01, t1 - t0); put(fx, ken(f'footstep0{k % 10}', 1.1), s, g, at(x, s)); s += gap; k += 1
def creaks(t0, n, gap, g, x, r=.8):
    for k in range(n): put(fx, ken('creak' + str(1 + k % 3), r + .07 * k), t0 + gap * k, g, at(x, t0 + gap * k))
MOM, DAD, KID = 255, 118, 340; SNAP = V.SNAP
# ---- winter wind outside + fire crackle inside
q = tt(T); h = flt(rng.normal(0, 1, len(q)), (200, 900), 'band') * (1 + .5 * np.sin(2 * np.pi * .09 * q)); put(fx, h / np.abs(h).max(), 0, .03)
for k in range(40): s = 17 + k * .18 + .1 * rng.random(); put(fx, ken('click' + str(1 + k % 5), 2.2), s, .02, at(1180, s))
# ---- opening: Mom + Dad
voice(.05, [('a', 0, .14, 1.0), ('i', .18, .14, 1.1), ('o', .38, .16, 1.15), ('a', .6, .18, 1.0), ('i', .84, .3, .9)], MOM, .5, 1520)
crunch(0, 2.6, .34, 2630, 2420, .22); rustle(0, 2.6, .05, 2100)
voice(1.33, [('i', 0, .14, 1.05), ('i', .2, .16, 1.0), ('i', .42, .36, .95)], DAD, .5, 2600, size=.88)
steps(1.4, 2.4, .2, 1520, 1040, .2)
# ---- beat 1: PUSH, SCRUNCH, BOING
voice(2.82, [('u', 0, .2, 1.4), ('u', .24, .4, 1.6)], DAD, .55, 2350, size=.88); whoom(2.85, .7, 1900, -300, .1)
rustle(2.75, .7, .16, 1400); creaks(3.4, 4, .15, .35, 1400, .7)
boing(4.0, .35, at(1500, 4.0)); swish(4.0, .3, .2, 400, 2500, at(1800, 4.1)); thud(4.25, 70, .45, at(2520, 4.25), .45)
voice(4.3, [('o', 0, .25, 1.3)], DAD, .35, 2520, size=.88)
# ---- beat 2: PULL, BOING, snow
crunch(5.3, 5.9, .2, 2520, 2120, .22); rustle(5.3, .6, .1, 1500)
voice(6.02, [('u', 0, .2, 1.5), ('u', .26, .4, 1.7)], MOM, .55, 1000); creaks(6.1, 4, .14, .3, 1400, .75); rustle(6.0, .7, .14, 1100)
boing(SNAP, .45, at(1600, SNAP)); swish(SNAP, .25, .22, 400, 2500, at(1900, 6.85)); thud(6.95, 60, .4, at(2560, 6.95), .5)
put(fx, ken('dropLeather', .7), 6.95, .4, at(2560, 6.95)); swish(6.95, .5, .2, 1500, 6000, at(2560, 7.0))       # snow dumps on Dad
thud(6.95, 90, .25, at(740, 6.95), .3); voice(7.05, [('o', 0, .2, 1.2)], MOM, .3, 740)
voice(7.72, [('a', 0, .14, .95), ('e', .18, .3, .9)], DAD, .42, 2560, size=.88)
# ---- beat 3: back up, RUN-UP, sprint, THUNK
crunch(8.4, 9.6, .3, 2550, 2670, .2); rustle(8.4, 1.2, .07, 2000)
voice(9.72, [('a', 0, .16, 1.4), ('a', .22, .14, 1.5), ('u', .4, .2, 1.7)], DAD, .6, 2670, size=.88); whoom(9.75, .8, 2670, -500, .12)
crunch(10.3, V.THUNK, .11, 2670, 1740, .32); rustle(10.3, .8, .12, 2000)
thud(V.THUNK, 45, 1.0, at(1400, V.THUNK), 1.1); put(fx, ken('doorClose_4', .7), V.THUNK, .7, at(1400, V.THUNK)); creaks(V.THUNK + .05, 3, .12, .45, 1400, .6)
whoom(V.THUNK, 1.2, 1400, 300, .25); swish(V.THUNK + .05, .6, .2, 2000, 7000, at(1450, 11.2))                    # needles
put(fx, ken('dropLeather', .8), V.THUNK + .4, .3, at(1480, 11.5))                                                 # roof snow on the porch
for k, tb in enumerate((11.45, 11.75, 12.0)): thud(tb, 220, .15 * .7 ** k, at(1550 + 60 * k, tb), .2)            # the wreath rolls
voice(V.THUNK + .4, [('o', 0, .4, 1.0)], DAD, .3, 2560, size=.88)
for k in range(5): bell(11.4 + .45 * k, 1568 + 200 * (k % 2), .05, at(2560, 11.5))                              # dizzy stars
voice(11.52, [('a', 0, .2, .9), ('a', .3, .4, .82)], MOM, .42, 680)
# ---- the kid: walks over, Trunk FIRST, POP, flip, boop
crunch(12.3, 13.8, .22, 2930, 1770, .16)
voice(13.86, [('a', 0, .14, 1.1), ('i', .18, .14, 1.15), ('a', .36, .14, 1.05)], KID, .48, 1770, size=1.18)
put(fx, ken('cardTakeOutPackage1', .8), V.YANK, .5, at(1700, V.YANK)); thud(V.YANK + .05, 160, .2, at(1700, 14.5), .2); rustle(V.YANK, .4, .14, 1900)
swish(V.FLIP, .7, .3, 200, 1500, at(1895, 15.2)); rustle(V.FLIP, .7, .08, 1895)
thud(15.6, 80, .35, at(1895, 15.6), .4); put(fx, ken('dropLeather', 1.0), 15.6, .25, at(1895, 15.6))
put(fx, ken('click3', 1.6), V.BOOP, .35, at(2380, V.BOOP))
voice(V.BOOP + .02, [('u', 0, .2, 1.3)], KID, .3, 2440, size=1.18)
# ---- the slide, Mom on the armchair, WHOMP
q = tt(1.6); y = flt(rng.normal(0, 1, len(q)), (300, 2500), 'band') * np.minimum(1, q / .1) * np.exp(-q * 1.3); put(fx, y / np.abs(y).max(), V.BOOP + .05, .3, 0)
whoom(V.BOOP + .1, 1.5, 1400, -800, .14)
voice(16.0, [('i', 0, .4, 1.9)], MOM, .5, 760); thud(16.3, 120, .2, at(820, 16.3), .3)
thud(V.SLID, 70, .35, at(200, V.SLID), .4); swish(V.SLID, .4, .25, 300, 2000, at(300, 17.6))
thud(V.WHOMP, 40, .9, at(250, V.WHOMP), 1.0); put(fx, ken('dropLeather', .6), V.WHOMP, .6, at(250, V.WHOMP)); rustle(V.WHOMP, .5, .2, 250)
creaks(V.WHOMP + .1, 4, .3, .15, 600, 1.1)                                                                       # the lamp swings
voice(V.WHOMP + .3, [('e', 0, .4, 1.6)], 700, .15, 960)                                                           # the cat
steps(16.4, 18.6, .2, 2560, 950, .2); steps(16.6, 18.6, .17, 2440, 1130, .16)
# ---- ending
voice(18.82, [('e', 0, .14, .9), ('e', .2, .14, .95), ('i', .45, .14, 1.0), ('i', .65, .35, .92)], DAD, .45, 950, size=.88)
put(fx, ken('cardPlace2', 1.2), 19.15, .15, at(1180, 19.2))
voice(20.02, [('a', 0, .14, 1.1), ('e', .18, .14, 1.15), ('a', .4, .14, 1.2), ('a', .6, .35, 1.4)], KID, .48, 1130, size=1.18)
put(fx, ken('cardSlide3', 1.0), 20.95, .2, at(1050, 21.0)); voice(21.02, [('i', 0, .14, 1.1), ('i', .2, .3, 1.0)], DAD, .45, 950, size=.88)
steps(20.95, 21.55, .15, 950, 640, .2); thud(21.65, 90, .2, at(640, 21.65), .3)
put(fx, ken('cardShove2', .9), V.SLAP, .6, at(640, V.SLAP)); put(fx, ken('cardSlide6', .7), V.SLAP + .05, .3, at(640, 22.0)); thud(22.1, 70, .4, at(640, 22.1), .4)
voice(22.17, [('o', 0, .45, 1.2)], DAD, .5, 640, size=.88)
put(fx, ken('cardSlide1', .6), 22.7, .25, at(640, 22.7)); swish(V.DROP, .3, .12, 1500, 5000, at(640, V.DROP)); put(fx, ken('cardPlace4', .9), V.DROP + .3, .4, at(640, 23.15))
bell(V.DROP + .32, 2093, .08, at(640, 23.2)); bell(V.DROP + .4, 2637, .06, at(640, 23.2))
voice(23.37, [('e', 0, .14, 1.05), ('e', .2, .14, 1.0), ('e', .44, .45, .9)], MOM, .42, 820)
for k in range(4): voice(23.4 + .2 * k, [('i', 0, .1, 1.6)], KID, .14, 1130, size=1.18)
# ---- music: 'lumberjack shuffle', F major, 126 BPM swung 8ths, never stops
BPM = 126; B = 60 / BPM; hz = lambda m: 440 * 2 ** ((m - 69) / 12)
def pluck(m, d=.5):
    f = hz(m); p = int(SR / f); buf = rng.uniform(-1, 1, p); out = np.zeros(int(d * SR))
    for i in range(len(out)): out[i] = buf[i % p]; buf[i % p] = .5 * (buf[i % p] + buf[(i + 1) % p]) * .996
    return flt(out, 1800, 'low') * np.minimum(1, (d - tt(d)) / .05)
def kal(m, d=.5): q = tt(d); p = 2 * np.pi * hz(m) * q; return (np.sin(p) + .35 * np.sin(2.76 * p) * np.exp(-q * 18) + .15 * np.sin(5.4 * p) * np.exp(-q * 40)) * np.minimum(1, q / .002) * np.exp(-q * 4.5)
def felt(ms, d=.25): q = tt(d); return sum(np.sin(2 * np.pi * hz(m) * q) + .3 * np.sin(4 * np.pi * hz(m) * q) for m in ms) * np.minimum(1, q / .004) * np.exp(-q * 9)
def shaker(d=.06): q = tt(d); return flt(rng.normal(0, 1, len(q)), (4000, 9000), 'band') * np.sin(np.pi * q / d)
def jingle(d=.12): q = tt(d); return sum(np.sin(2 * np.pi * f * q) for f in (5200, 6400, 7900)) * np.exp(-q * 35) * flt(rng.normal(0, 1, len(q)), 3000, 'high')
_pl = {}
def PL(m, d):
    if (m, d) not in _pl: _pl[(m, d)] = pluck(m, d)
    return _pl[(m, d)]
BAS = [41, 48, 46, 41, 43, 48, 41, 36]; CH = [(65, 69, 72), (64, 67, 72), (65, 70, 74), (65, 69, 72), (67, 70, 74), (64, 67, 70), (65, 69, 72), (64, 67, 72)]
MEL = [[72, 0, 69, 72, 74, 0, 72, 0], [70, 0, 67, 0, 64, 67, 72, 0], [74, 0, 72, 74, 77, 0, 74, 0], [72, 69, 0, 65, 69, 0, 0, 0],
       [70, 0, 74, 0, 72, 70, 69, 0], [67, 0, 70, 0, 72, 0, 70, 67], [69, 0, 72, 77, 76, 0, 72, 0], [74, 0, 72, 0, 70, 0, 72, 0]]
LEV = [(0, .8), (2.7, .85), (3.4, .5), (3.95, .5), (4.0, 0), (4.45, 0), (4.6, .6), (5.9, .7), (6.0, .5), (6.72, .55), (SNAP, 0), (7.4, 0), (7.6, .5), (9.6, .6), (9.7, .3),
       (10.3, .4), (11.05, 1.1), (V.THUNK, 0), (12.3, 0), (12.4, .35), (13.8, .4), (V.YANK, .6), (V.FLIP, .9), (15.6, .9), (V.BOOP, .5), (16.0, 1.05), (17.3, 1.1),
       (V.WHOMP, 0), (18.7, 0), (18.8, .35), (21.5, .45), (21.85, .7), (22.6, .6), (22.8, 0), (23.3, 0), (23.35, .45), (T, .45)]
tip = lambda q: 12.3 < q < 13.9
b = 0; sw = .62
while b * B < T - .05:
    for half in (0, 1):
        q = b * B + half * B * sw; g = V.key(q, LEV); bar = (b // 4) % 8; bt = b % 4; i8 = bt * 2 + half
        if g < .02: continue
        if half == 0 and (bt in (0, 2) or g > .7): put(mu, PL(BAS[bar] + (7 if bt == 2 else 0) - 12 * (bt == 3), B * .9), q, .55 * g, -.1)
        if half == 1 and bt in (1, 3) and not tip(q): put(mu, felt(CH[bar], .3), q, .07 * g, .2)
        m_ = MEL[bar][i8]
        if m_ and (g > .4 or tip(q)): put(mu, kal(m_ + (12 if tip(q) else 0), .6), q, (.2 if not tip(q) else .1) * g, .25)
        if g > .5: put(mu, shaker(), q, .05 * g, .35)
        if half == 0 and bt == 0 and g > .8: put(mu, jingle(), q, .1 * g, -.3)
    b += 1
for k in range(6): put(mu, kal(65 + (0, 4, 7, 12, 16, 19)[k], .5), V.FLIP + k * .1, .16, (k / 6 - .5) * .8)                     # the flip
put(mu, kal(77, 1.4), V.WHOMP + .9, .12, .2); put(mu, felt((65, 69, 72, 77), 1.4), T - 1.4, .12, 0); put(mu, PL(41, 1.2), T - 1.2, .5, 0)
# ---- mix
ir = np.stack([flt(rng.normal(0, 1, int(1.0 * SR)), 3500, 'low') * np.exp(-tt(1.0) * 5) for _ in range(2)], 1); ir /= np.sqrt((ir ** 2).sum(0)); dry = fx + vo; wet = np.stack([fftconvolve(dry[:, c], ir[:, c])[:len(dry)] for c in range(2)], 1)
e = np.abs(dry).max(1); e = sosfilt(butter(1, 4, 'low', fs=SR, output='sos'), e); mu *= (1 / (1 + 5 * np.clip(e, 0, None)))[:, None]
m = (dry + .12 * wet + .9 * mu)[:n]; m = np.stack([flt(m[:, c], 35, 'high') for c in range(2)], 1); m = np.tanh(m / np.abs(m).max() * 1.6); m /= np.abs(m).max() / .89; m[-int(.12 * SR):] *= np.linspace(1, 0, int(.12 * SR))[:, None]
with wave.open('out/ink_tree_raw.wav', 'wb') as f: f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes((m * 32767).astype(np.int16).tobytes())
for nm, bus in (('fx', fx), ('voice', vo), ('music', mu * .5)): print(nm, 'rms dB', round(20 * np.log10(np.sqrt((bus ** 2).mean())), 1), 'peak', round(np.abs(bus).max(), 2))
