"""Sound for ink_shovel: CC0 foley (Kenney) + mumble voices + an original 'chore march' (2/4, 118 BPM, G major:
marimba lead + round tuba-ish bass + glockenspiel sparkle + brushed snare-noise ticks). It slumps with the kid's refusals,
tiptoes slyly while Mom plots, doubles its speed for the SCOOP SCOOP SCOOP run, holds its breath while the roof slab slides,
lands a big chord on WHUMP, goes soft for "Good job", and bounces out on Dad's whine."""
import numpy as np
src = open('ink_whisper_audio.py').read().replace('import ink_whisper as V', 'import ink_shovel as V').split('# ---- room:')[0]
exec(src)                                                  # same tools: put, at, ken, voice, whoom, bell
at = lambda x, t: max(-.9, min(.9, (x - V.spline(min(t, T), V.CAMX)) / 620))
def thud(t0, f, g, pan=0, d=.6): y = tt(d); put(fx, np.sin(2 * np.pi * (f * y + 4 * (1 - np.exp(-14 * y)))) * np.exp(-y * 8), t0, g, pan)
def swish(t0, d, g, lo=500, hi=3000, pan=0): q = tt(d); y = flt(rng.normal(0, 1, len(q)), (lo, hi), 'band') * np.sin(np.pi * q / d) ** 2; put(fx, y / np.abs(y).max(), t0, g, pan)
def crunch(t0, g, x, d=.16):
    """boot in fresh snow: a short crackly low-mid noise burst"""
    q = tt(d); y = flt(rng.normal(0, 1, len(q)), (250, 2600), 'band') * (rng.random(len(q)) > .45) * np.exp(-q * 22) * np.minimum(1, q / .01); put(fx, y / (np.abs(y).max() + 1e-9), t0, g, at(x, t0))
def scrape(t0, d, g, x):
    """shovel blade scraping the driveway"""
    q = tt(d); y = flt(rng.normal(0, 1, len(q)), (900, 4200), 'band') * (1 + .5 * np.sin(2 * np.pi * 31 * q)) * np.sin(np.pi * q / d) ** .5; put(fx, y / np.abs(y).max(), t0, g, at(x, t0))
def plop(t0, g, x, d=.35):
    q = tt(d); y = flt(rng.normal(0, 1, len(q)), (90, 900), 'band') * np.minimum(1, q / .005) * np.exp(-q * 12); put(fx, y / np.abs(y).max(), t0, g, at(x, t0)); thud(t0, 95, g * .4, at(x, t0), .25)
def walk_snow(t0, t1, gap, x0, x1, g):
    s = t0
    while s < t1: crunch(s, g * rng.uniform(.8, 1), x0 + (x1 - x0) * (s - t0) / (t1 - t0)); s += gap
# ---- yard ambience: still winter morning, far wind, a bird
q = tt(T); h = flt(rng.normal(0, 1, len(q)), (180, 650), 'band') * (1 + .3 * np.sin(2 * np.pi * .15 * q)); put(fx, h / np.abs(h).max(), 0, .03)
for t0 in (.9, 6.3, 12.7):
    for k in range(3): bell(t0 + .11 * k, 3500 + 300 * (k % 2), .012, .4, .25)
# ---- opening: Mom shovels, kid makes a snow angel
for k in range(6): scrape(.1 + .7 * k, .3, .12, 900)
voice(.05, [('e', 0, .16, 1.3), ('a', .2, .16, 1.35), ('i', .42, .18, 1.3), ('o', .66, .45, 1.45)], 255, .5, V.MOMX0)
for k in range(5): swish(.2 + .52 * k, .4, .05, 300, 1500, at(V.ANGEL + 150, .5))                       # arms + legs sweeping the snow
voice(1.55, [('a', 0, .14, 1.0), ('i', .18, .14, 1.05), ('a', .38, .14, 1.0), ('o', .56, .18, 1.1), ('a', .8, .3, 1.2)], 340, .3, V.ANGEL + 150, size=1.18)
voice(2.82, [('a', 0, .5, 1.6)], 255, .6, V.MOMX0); whoom(2.82, .8, V.MOMX0, 300, .18)
put(fx, ken('cloth2', .9), 3.6, .15, at(1110, 3.6)); crunch(3.75, .2, 1110)
# ---- beat 1: noodle arms
voice(3.75, [('a', 0, .2, .85), ('a', .3, .2, .8), ('o', .62, .2, .78), ('a', .9, .3, .7)], 340, .25, 1110, size=1.18)
for k in range(4): put(fx, ken(f'cloth{k % 4 + 1}', 1.5), 3.9 + .26 * k, .05, at(1110, 4))
voice(5.08, [('u', 0, .14, 1.3), ('a', .18, .14, 1.35), ('e', .38, .14, 1.4), ('u', .56, .24, 1.5)], 255, .5, V.MOMX0)
# ---- beat 2: the dive into the bank
walk_snow(6.0, 6.55, .11, 1110, 1350, .25); swish(6.45, .3, .15, 400, 2500, at(1350, 6.5))
plop(6.6, .6, 1400, .5); put(fx, ken('dropLeather', .7), 6.62, .3, at(1400, 6.6))
for k in range(10): crunch(6.9 + .14 * k, .07, 1370)                                                     # legs kicking
voice(7.15, [('a', 0, .14, 1.0), ('o', .18, .14, .95), ('a', .38, .3, .9)], 340, .16, 1420, size=1.0)
q = tt(.9); y = flt(rng.normal(0, 1, len(q)), (200, 900), 'band') * np.sin(np.pi * q / .9) ** 2; put(fx, y / np.abs(y).max(), 8.45, .12, at(V.MOMX0, 8.5))   # the sigh
# ---- Mom's plan: stab the shovel, walk to the garage, take the BIG shovel down
put(fx, ken('metalPot2', 1.4), 9.15, .1, at(930, 9.15)); crunch(9.15, .2, 930)
walk_snow(9.25, 11.0, .3, V.MOMX0, V.MOMG, .2)
put(fx, ken('metalLatch', .9), 11.05, .25, at(V.HOOK, 11.05)); put(fx, ken('metalClick'), 11.35, .2, at(V.MOMG, 11.35))
voice(11.32, [('u', 0, .14, 1.0), ('a', .18, .14, 1.05), ('a', .38, .14, 1.1), ('i', .58, .22, 1.2)], 255, .38, V.MOMG)
voice(12.27, [('i', 0, .14, 1.0), ('o', .2, .2, 1.2), ('u', .44, .14, 1.0), ('a', .62, .26, .95)], 255, .42, V.MOMG)
# ---- the head pops out, the kid bursts out
plop(13.15, .25, V.BANK); bell(13.2, 2600, .03, at(V.BANK, 13.2), .5)
voice(13.32, [('o', 0, .14, 1.4), ('u', .18, .14, 1.45), ('a', .38, .3, 1.6)], 340, .35, V.BANK, size=1.18)
plop(14.2, .7, V.BANK, .6); whoom(14.2, .9, V.BANK, 400, .22); walk_snow(14.25, 14.9, .1, V.BANK, 1975, .25)
voice(14.25, [('a', 0, .16, 1.4), ('a', .2, .16, 1.5), ('o', .42, .2, 1.55), ('o', .68, .35, 1.7)], 340, .55, 1800, size=1.18)
put(fx, ken('metalClick', .8), 14.92, .25, at(1975, 14.9))
# ---- SCOOP SCOOP SCOOP: scrape + fling + plop for every load
for k, te in enumerate(V.FLINGS):
    x = V.kx(te); scrape(te - .2, .18, .2, x); swish(te, .18, .12, 600, 3500, at(x, te)); x1, _ = V.land_at(te); plop(te + .45, .3, x1)
    voice(te - .12, [('u', 0, .08, 1.5 + .05 * (k % 3))], 340, .16, x, size=1.18)
walk_snow(15.3, 17.55, .14, 1960, V.KEND, .12)
# ---- HUP: the giant scoop onto the roof, the slab slides, WHUMP
scrape(17.55, .25, .3, V.KEND); voice(17.6, [('u', 0, .35, 1.7)], 340, .5, V.KEND, size=1.18); whoom(17.8, .5, V.KEND, -900, .2)
plop(V.HIT, .5, V.DOOR); put(fx, ken('creak2', .7), V.HIT + .05, .22, at(V.DOOR, V.HIT))
q = tt(.4); y = flt(rng.normal(0, 1, len(q)), (300, 1400), 'band') * np.sin(np.pi * q / .4); put(fx, y / np.abs(y).max(), V.HIT + .05, .18, at(V.DOOR, V.HIT))       # slab sliding
put(fx, ken('doorOpen_1'), 18.33, .3, at(V.DOOR, 18.35)); voice(18.6, [('m', 0, .25, 1.0)], 118, .2, V.DOOR, size=.88)
thud(V.DROP, 55, .8, at(V.DOOR, V.DROP), 1.0); plop(V.DROP, .9, V.DOOR, .8); put(fx, ken('dropLeather', .6), V.DROP, .5, at(V.DOOR, V.DROP)); whoom(V.DROP, 1.1, V.DOOR, 400, .25)
for k in range(8): crunch(V.DROP + .06 * k, .1, V.DOOR + 40 * k)
# ---- tender beat + the loop
voice(19.72, [('a', 0, .2, 1.5), ('o', .26, .36, 1.6)], 340, .55, V.KEND, size=1.18)
voice(20.52, [('u', 0, .14, 1.0), ('o', .18, .14, 1.05), ('a', .38, .14, 1.0), ('o', .56, .26, .95)], 255, .28, V.MOMEND)
for k in range(3): put(fx, ken('cloth1', 1.6), 20.6 + .18 * k, .05, at(V.KEND, 20.7))                     # pat pat pat
plop(V.POP, .35, V.DOOR); for_ = [crunch(V.POP + .05 * k, .08, V.DOOR) for k in range(6)]
voice(21.52, [('u', 0, .14, 1.3), ('a', .18, .14, 1.25), ('a', .38, .14, 1.3), ('i', .56, .26, 1.45)], 118, .35, V.DOOR, size=.88)
voice(22.42, [('o', 0, .14, 1.0), ('u', .18, .14, .95), ('o', .4, .14, .95), ('e', .58, .2, .9)], 340, .35, V.KEND, size=1.18)
voice(23.32, [('a', 0, .14, 1.3), ('a', .2, .16, 1.4), ('a', .4, .14, 1.45), ('u', .6, .16, 1.5), ('a', .82, .4, 1.7)], 118, .52, V.DOOR, size=.88); whoom(23.35, .7, V.DOOR, 200, .12)
q = tt(.5); y = flt(rng.normal(0, 1, len(q)), (500, 1500), 'band') * np.sin(np.pi * q / .5); put(fx, y / np.abs(y).max(), 23.95, .06, at(V.MOMEND, 24))   # the deadpan sip
# ---- music: 'chore march' in G major, 2/4, never stops
BPM = 118; B = 60 / BPM / 2; hz = lambda m: 440 * 2 ** ((m - 69) / 12)                 # B = one eighth note
def marimba(m, d=.35): q = tt(d); p = 2 * np.pi * hz(m) * q; return (np.sin(p) + .35 * np.sin(4 * p) * np.exp(-q * 30)) * np.minimum(1, q / .002) * np.exp(-q * 9)
def tuba(m, d=.3): q = tt(d); ph = np.cumsum(np.full(len(q), hz(m))) / SR; y = flt(2 * (ph % 1) - 1, 380, 'low'); return y * np.minimum(1, q / .03) * np.minimum(1, (d - q) / .05)
def glock(m, d=.6): q = tt(d); p = 2 * np.pi * hz(m) * q; return (np.sin(p) + .4 * np.sin(2.76 * p) * np.exp(-q * 10)) * np.exp(-q * 5)
def tick(d=.05): q = tt(d); return flt(rng.normal(0, 1, len(q)), (3000, 9000), 'band') * np.exp(-q * 70)
def pad(ms, d): q = tt(d); y = sum(np.sin(2 * np.pi * hz(m) * q + .2 * np.sin(2 * np.pi * 4.8 * q)) for m in ms); return y * np.minimum(1, q / .2) * np.minimum(1, (d - q) / .3)
BAS = [43, 50, 47, 50, 48, 52, 50, 38]                                   # one bass root per bar (oom-pah)
CHD = [(59, 62, 67), (59, 62, 67), (59, 62, 64), (59, 62, 67), (60, 64, 67), (60, 64, 69), (57, 62, 66), (57, 60, 66)]
MEL = [[67, 0, 71, 74], [72, 71, 69, 0], [67, 0, 64, 67], [71, 0, 0, 0], [72, 0, 76, 72], [69, 71, 72, 74], [74, 72, 69, 66], [67, 0, 0, 0]]
LEV = [(0, .7), (1.45, .7), (1.5, .45), (2.75, .45), (2.8, .9), (3.65, .4), (6.0, .4), (6.55, .9), (6.65, .15), (8.4, .15), (9.2, .5), (11.0, .5), (11.3, .3), (13.1, .3), (13.15, .6),
       (14.2, 1.0), (15.3, 1.1), (17.5, 1.25), (17.6, .9), (V.HIT, .9), (V.HIT + .05, .05), (V.DROP - .02, .05), (V.DROP, 1.0), (19.65, .7), (20.45, .35), (21.4, .35), (21.45, .7), (23.25, .7), (23.3, .95), (T, .95)]
sly = lambda q: 9.2 < q < 13.1                                           # Mom plots: tiptoe staccato, minor colour
b = 0
while b * B < T - .05:
    q = b * B; g = V.key(q, LEV); bar = (b // 4) % 8; e8 = b % 4; fast = 15.3 < q < 17.5
    root = BAS[bar] - (1 if sly(q) and bar % 2 else 0)
    if e8 in (0, 2): put(mu, tuba(root + (7 if e8 == 2 else 0), .22 if sly(q) else .3), q, .55 * max(g, .3), -.1)
    if e8 in (1, 3) and g > .25:
        for m in CHD[bar]: put(mu, marimba(m - (1 if sly(q) and m % 12 == 11 else 0), .2), q, .1 * g, .15)
    m_ = MEL[bar][e8]
    if m_ and g > .4 and not sly(q): put(mu, marimba(m_ + (12 if g > 1.05 else 0)), q, .32 * g, .25)
    if sly(q) and e8 in (0, 3): put(mu, marimba(m_ or 67, .12), q, .16, .3)
    if fast and g > .4: put(mu, marimba((MEL[bar][(e8 + 1) % 4] or 74) + 12, .14), q + B / 2, .18, -.25)   # double-time under SCOOP SCOOP
    if g > .55: put(mu, tick(), q, (.12 if e8 % 2 == 0 else .06) * g, .35)
    b += 1
for k in range(8): put(mu, glock(79 + (0, 2, 4, 5, 7, 9, 11, 12)[k], .4), 14.2 + k * .04, .12, (k / 8 - .5) * .8)              # "I'M A GROWN-UP!!" run up
for k in range(6): put(mu, glock(91 - (0, 3, 5, 7, 10, 12)[k], .3), V.HIT + k * .06, .06, .3)                                 # the slab teeters
put(mu, pad((55, 59, 62, 67, 71), 1.6), V.DROP, .12, 0); put(mu, pad((55, 59, 62, 66), 1.3), 20.45, .06, 0); put(mu, pad((48, 52, 55, 60), 2.0), 8.4, .04, 0)
put(mu, glock(83, .8), 21.3, .1, -.2); put(mu, pad((55, 62, 67, 71), 1.4), 23.2, .08, 0)
# ---- mix
ir = np.stack([flt(rng.normal(0, 1, int(1.3 * SR)), 3500, 'low') * np.exp(-tt(1.3) * 4.5) for _ in range(2)], 1); ir /= np.sqrt((ir ** 2).sum(0)); dry = fx + vo; wet = np.stack([fftconvolve(dry[:, c], ir[:, c])[:len(dry)] for c in range(2)], 1)
e = np.abs(dry).max(1); e = sosfilt(butter(1, 4, 'low', fs=SR, output='sos'), e); mu *= (1 / (1 + 5 * np.clip(e, 0, None)))[:, None]
m = (dry + .12 * wet + .5 * mu)[:n]; m = np.stack([flt(m[:, c], 35, 'high') for c in range(2)], 1); m = np.tanh(m / np.abs(m).max() * 1.6); m /= np.abs(m).max() / .89; m[-int(.12 * SR):] *= np.linspace(1, 0, int(.12 * SR))[:, None]
with wave.open('out/ink_shovel_raw.wav', 'wb') as f: f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes((m * 32767).astype(np.int16).tobytes())
for nm, bus in (('fx', fx), ('voice', vo), ('music', mu * .5)): print(nm, 'rms dB', round(20 * np.log10(np.sqrt((bus ** 2).mean())), 1), 'peak', round(np.abs(bus).max(), 2))
