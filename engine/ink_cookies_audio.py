"""Sound for ink_cookies: CC0 foley (Kenney) + mumble voices + an original tiptoe tune (pizzicato bass + celesta, 96 BPM, D minor)
that sneaks through the dark house, freezes on every noise, and opens into D major with sleigh bells when the light comes on."""
import numpy as np
src = open('ink_whisper_audio.py').read().replace('import ink_whisper as V', 'import ink_cookies as V').split('# ---- room:')[0]
exec(src)                                                  # same tools: put, at, ken, voice, whoom, bell
at = lambda x, t: max(-.9, min(.9, (x - V.spline(min(t, T), V.CAMX)) / 620))
def env(q, ks): return np.interp(q, [a for a, _ in ks], [b for _, b in ks])
t = tt(T); w = flt(rng.normal(0, 1, len(t)), (180, 650), 'band') * (1 + .4 * np.sin(t * .8)) * env(t, [(0, 1), (19.9, 1), (20.1, .4), (T, .4)]); put(fx, w / np.abs(w).max(), 0, .04)      # winter wind
q = tt(T); cr = flt(rng.normal(0, 1, len(q)), (300, 1400), 'band') * (1 + np.sin(q * 6.3) * np.sin(q * 2.2)); put(fx, cr / np.abs(cr).max(), 0, .02, .6)                                     # fire crackle bed
for k in range(int(T * 1.0)):                                                                                                                                                  # the hallway clock
    put(fx, ken('click1' if k % 2 else 'click2', 1.6), k + .02, .05 * env(np.array([k]), [(0, 1), (8, 1), (10, .4), (T, .4)])[0], at(745, k))
def thud(t0, f, g, pan=0, d=.6): y = tt(d); put(fx, np.sin(2 * np.pi * (f * y + 4 * (1 - np.exp(-14 * y)))) * np.exp(-y * 8), t0, g, pan)
def slide(t0, d, f0, f1, g, pan=0): q = tt(d); f = np.linspace(f0, f1, len(q)); put(fx, np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * q / d) ** .7, t0, g, pan)
def swish(t0, d, g, lo=500, hi=3000, pan=0): q = tt(d); y = flt(rng.normal(0, 1, len(q)), (lo, hi), 'band') * np.sin(np.pi * q / d) ** 2; put(fx, y / np.abs(y).max(), t0, g, pan)
def steps(t0, t1, gap, x, g, rate):
    k = 0; s = t0
    while s < t1: put(fx, ken(f'footstep0{k * 3 % 10}', rate * rng.uniform(.94, 1.06)), s, g * rng.uniform(.8, 1), at(x(s), s)); s += gap; k += 1
def crunch(t0, g, pan, d=.32):
    q = tt(d); y = flt(rng.normal(0, 1, len(q)), (900, 7000), 'band') * (.4 + .6 * (rng.random(len(q)) > .82)) * np.exp(-q * 9); put(fx, y / np.abs(y).max(), t0, g, pan)
# ---- the kid sneaks down
steps(.2, 2.4, .5, V.kid_x, .07, 1.5)
voice(.1, [('a', 0, .18, 1.1), ('a', .22, .14, 1.0), ('o', .4, .16, 1.15), ('o', .6, .12, 1.0), ('i', .78, .3, .95)], 340, .16, V.kid_x(.5), True, 1.18)
q = tt(.9); f = 160 + 60 * np.sin(np.pi * q / .9) + 25 * np.sin(2 * np.pi * 17 * q); y = flt(np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) + rng.normal(0, .3, len(q)), (250, 2200), 'band') * np.sin(np.pi * q / .9) ** .5; put(fx, y / np.abs(y).max(), 2.48, .34, at(150, 2.5))   # CREEEAK
put(fx, ken('creak2', .7), 2.5, .3, at(150, 2.5))
steps(3.6, 4.95, .34, V.kid_x, .07, 1.5)
slide(5.0, .22, 900, 1700, .30, at(830, 5)); slide(5.25, .18, 1400, 800, .18, at(830, 5.2))                                              # SQUEAK
voice(5.05, [('a', 0, .3, 1.6)], 340, .26, 830, size=1.18)
steps(5.95, 7.95, .3, V.kid_x, .06, 1.6); put(fx, ken('cloth2', .9), 6.2, .1, 0); put(fx, ken('cloth3', .9), 7.1, .1, 0)
# ---- the cookies
voice(8.12, [('u', 0, .2, 1.1), ('i', .25, .14, 1.0), ('i', .42, .3, .9)], 340, .15, 1400, True, 1.18)
bell(8.95, 1568, .05, .6); bell(9.05, 1976, .04, .6)                                                                                   # cat eyes open
voice(9.15, [('u', 0, .7, 1)], 330, .14, 1400, True, 1.6)
crunch(10.1, .9, at(1400, 10.1), .45); thud(10.1, 120, .2); put(fx, ken('chop', .7), 10.1, .5, 0)
for k in range(7): crunch(11.0 + .14 * k, .22, at(1400, 11), .12)
q = tt(.4); y = np.sin(2 * np.pi * (140 * q + 40 * q * q)) * (.5 + .5 * np.sign(np.sin(2 * np.pi * 9 * q))) * np.sin(np.pi * q / .4); put(fx, y, 11.85, .14, 0)   # glug
q = tt(.8); y = flt(rng.normal(0, 1, len(q)), (1500, 5000), 'band') * (.5 + .5 * np.sign(np.sin(2 * np.pi * 7 * q))); put(fx, y / np.abs(y).max(), 12.1, .08, at(1490, 12.1))   # crayon
voice(12.15, [('a', 0, .14, 1.1), ('e', .18, .14, 1.0), ('a', .44, .14, 1.0), ('a', .62, .2, .9)], 340, .16, 1400, True, 1.18)
put(fx, ken('switch3', 1.0), 12.95, .2, at(330, 13)); bell(13.0, 740, .06, -.5)                                                        # a second flashlight clicks on
steps(13.15, 13.6, .1, V.kid_x, .14, 1.7); swish(13.2, .4, .12)
# ---- Dad sneaks down too
steps(12.9, 15.7, .46, lambda s: V.key(s, V.DXK), .12, .85); put(fx, ken('creak1', .7), 13.4, .1, -.6)
voice(14.2, [('a', 0, .18, 1.1), ('a', .22, .14, 1.0), ('o', .4, .16, 1.15), ('o', .62, .12, 1.0), ('i', .8, .34, .95)], 118, .30, 1100, True, .88)
put(fx, ken('cardSlide2', .8), 16.0, .25, at(1490, 16))
voice(16.12, [('a', 0, .2, 1.1), ('a', .32, .14, 1.25), ('a', .5, .3, 1.5)], 118, .40, 1390, size=.88)
voice(17.02, [('u', 0, .16, 1.3), ('a', .2, .16, 1.4), ('e', .4, .14, 1.4), ('a', .56, .2, 1.5), ('u', .8, .2, 1.55), ('i', 1.02, .22, 1.65)], 118, .66, 1390, size=.88); whoom(17.05, 1.3, 1450, 1100, .5)
put(fx, ken('cardPlace3', .7), 17.8, .12, at(1400, 17.8))
q = tt(.55); f = 520 + 600 * np.sin(np.pi * q / .55); y = flt(np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)), (400, 3000), 'band') * np.sin(np.pi * q / .55) ** .4; put(fx, y / np.abs(y).max(), 17.3, .2, at(2040, 17.3))   # cat yowl
put(fx, ken('cloth1', 1.1), 17.8, .2, at(1760, 17.8)); put(fx, ken('creak3', 1.0), 17.85, .2, at(1760, 17.9))
swish(18.05, .45, .3, 300, 2400, at(1900, 18.2)); put(fx, ken('dropLeather', .55), 18.47, .6, at(1950, 18.5)); thud(18.47, 70, .5, .3)
for k in range(14): q0 = 18.5 + k * .045 + rng.uniform(0, .03); bell(q0, rng.uniform(1800, 3600), .07, rng.uniform(-.2, .6), .5)          # ornaments jingle
for k in range(3): put(fx, ken('bookPlace2', 1.5), 18.6 + .1 * k, .18, .3)
q = tt(1.5); y = flt(rng.normal(0, 1, len(q)), (500, 2500), 'band') * (.6 + .4 * np.sign(np.sin(2 * np.pi * 11 * q))) * np.minimum(1, q / .05) * (1 - q / 1.5); put(fx, y / np.abs(y).max(), 18.5, .1, -.2)   # ornament rolls
put(fx, ken('cardPlace1', 1.6), 20.0, .12, at(975, 20))
voice(18.72, [('a', 0, .32, 1.05)], 340, .2, 1725, size=1.18)
# ---- the light
steps(18.95, 19.7, .26, lambda s: V.key(s, [(18.9, 600), (19.7, 930)]), .1, 1.2)
CLK = V.CLK; put(fx, ken('switch12', .9), CLK, .5, at(V.SWX, CLK)); thud(CLK, 90, .12)
voice(20.75, [('i', 0, .18, 1.4), ('i', .22, .16, 1.45), ('i', .42, .4, 1.6)], 340, .42, 1725, size=1.18); voice(20.75, [('i', 0, .18, 1.4), ('i', .22, .16, 1.45), ('i', .42, .4, 1.6)], 118, .48, 1390, size=.88)
voice(21.95, [('i', 0, .26, 1.0), ('a', .34, .12, 1.05), ('e', .5, .16, 1.1), ('o', .7, .22, 1.2)], 255, .34, 930)
put(fx, ken('cardSlide4', 1.1), 21.85, .2, at(930, 21.9))
crunch(23.0, .4, at(930, 23), .3)
voice(23.32, [('a', 0, .18, 1.0), ('a', .22, .14, .95), ('o', .4, .16, 1.05), ('o', .62, .12, .95), ('i', .8, .34, .9)], 255, .3, 930)
bell(24.1, 2093, .1, 0, 1.4); bell(24.2, 2637, .08, .2, 1.4)
# ---- music: tiptoe tune in D minor; never stops
BPM = 96; B = 60 / BPM; hz = lambda m: 440 * 2 ** ((m - 69) / 12)
def pizz(m, d=.32): q = tt(d); p = 2 * np.pi * hz(m) * q; return (np.sin(p) + .35 * np.sin(2 * p) + .12 * np.sin(3 * p)) * np.minimum(1, q / .003) * np.exp(-q * 11)
def celesta(m, d=1.0): q = tt(d); p = 2 * np.pi * hz(m) * q; return (np.sin(p) + .3 * np.sin(2 * p) * np.exp(-q * 8) + .15 * np.sin(3.01 * p) * np.exp(-q * 14)) * np.minimum(1, q / .003) * np.exp(-q * 3.4)
def pad(ms, d): q = tt(d); y = sum(np.sin(2 * np.pi * hz(m) * q + .3 * np.sin(2 * np.pi * 4.8 * q)) for m in ms); return y * np.minimum(1, q / .3) * np.minimum(1, (d - q) / .3)
def sleigh(d=.12): q = tt(d); return flt(rng.normal(0, 1, len(q)), (5500, 11000), 'band') * np.exp(-q * 30)
LEV = [(0, .8), (2.4, .8), (2.5, .1), (3.5, .1), (3.6, .8), (4.95, .8), (5.0, .1), (5.9, .1), (6.0, .8), (9.9, .8), (10.05, 0), (10.95, 0), (11.0, .9), (12.9, .9), (13.0, .5), (16.0, .6), (16.9, .2), (17.0, .15), (18.4, .15), (18.6, .4), (19.9, .4), (20.0, 1.2), (20.6, 1.0), (21.8, 1.0), (21.9, .7), (23.2, .8), (24.6, 1.3)]
MAJ = lambda q: q > V.CLK
BASS_MIN = [38, 0, 45, 0, 38, 0, 45, 44, 43, 0, 50, 0, 45, 0, 37, 0]; BASS_MAJ = [38, 0, 45, 0, 43, 0, 45, 0, 38, 0, 42, 0, 45, 0, 43, 45]
MEL_MIN = [74, 0, 77, 76, 74, 0, 69, 0, 70, 0, 69, 0, 73, 0, 0, 0, 74, 0, 77, 79, 81, 0, 77, 0, 76, 0, 74, 73, 74, 0, 0, 0]
MEL_MAJ = [78, 0, 81, 0, 79, 78, 76, 0, 74, 0, 76, 78, 79, 0, 0, 0, 81, 0, 83, 81, 79, 0, 78, 76, 74, 0, 0, 0, 86, 0, 0, 0]
b = 0
while b * B / 2 < T - .05:                                  # eighth notes
    q = b * B / 2; g = V.key(q, LEV); maj = MAJ(q)
    bm = (BASS_MAJ if maj else BASS_MIN)[b % 16]
    if bm and g > .05: put(mu, pizz(bm), q, .7 * g, -.1)
    m_ = (MEL_MAJ if maj else MEL_MIN)[b % 32]
    if m_ and g > .3: put(mu, celesta(m_), q, .32 * g, .25); maj and put(mu, celesta(m_ - 12, .6), q, .12 * g, -.25)
    if maj: put(mu, sleigh(), q, (.24 if b % 2 else .14) * g, .35)
    elif b % 4 == 2 and g > .3: put(mu, sleigh(.05), q, .06 * g, .35)
    b += 1
put(mu, pad((62, 65, 69, 72), 1.4), 17.0, .05, 0); put(mu, pad((62, 66, 69, 74), 4.6), CLK, .07, 0)
# ---- mix
ir = np.stack([flt(rng.normal(0, 1, int(1.5 * SR)), 3600, 'low') * np.exp(-tt(1.5) * 4.2) for _ in range(2)], 1); ir /= np.sqrt((ir ** 2).sum(0)); dry = fx + vo; wet = np.stack([fftconvolve(dry[:, c], ir[:, c])[:len(dry)] for c in range(2)], 1)
e = np.abs(dry).max(1); e = sosfilt(butter(1, 4, 'low', fs=SR, output='sos'), e); mu *= (1 / (1 + 5 * np.clip(e, 0, None)))[:, None]
m = (dry + .16 * wet + .30 * mu)[:n]; m = np.stack([flt(m[:, c], 35, 'high') for c in range(2)], 1); m = np.tanh(m / np.abs(m).max() * 1.6); m /= np.abs(m).max() / .89; m[-int(.12 * SR):] *= np.linspace(1, 0, int(.12 * SR))[:, None]
with wave.open('out/ink_cookies_raw.wav', 'wb') as f: f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes((m * 32767).astype(np.int16).tobytes())
for nm, bus in (('fx', fx), ('voice', vo), ('music', mu * .3)): print(nm, 'rms dB', round(20 * np.log10(np.sqrt((bus ** 2).mean())), 1), 'peak', round(np.abs(bus).max(), 2))
