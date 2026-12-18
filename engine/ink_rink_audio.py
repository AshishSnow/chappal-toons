"""Sound for ink_rink: CC0 foley (Kenney) + mumble voices + an original skating waltz (3/4, 156 BPM, F major:
celesta lead + plucked bass 'oom-pah-pah' + soft string pad + sleigh shaker). It glides with Dad, wobbles with him,
drops to a single bass note on the ice, holds its breath before the avalanche, chases the rolling snowball,
and opens up into a full, high waltz when the kid finally skates."""
import numpy as np
src = open('ink_whisper_audio.py').read().replace('import ink_whisper as V', 'import ink_rink as V').split('# ---- room:')[0]
exec(src)                                                  # same tools: put, at, ken, voice, whoom, bell
at = lambda x, t: max(-.9, min(.9, (x - V.spline(min(t, T), V.CAMX)) / 620))
def thud(t0, f, g, pan=0, d=.6): y = tt(d); put(fx, np.sin(2 * np.pi * (f * y + 4 * (1 - np.exp(-14 * y)))) * np.exp(-y * 8), t0, g, pan)
def swish(t0, d, g, lo=500, hi=3000, pan=0): q = tt(d); y = flt(rng.normal(0, 1, len(q)), (lo, hi), 'band') * np.sin(np.pi * q / d) ** 2; put(fx, y / np.abs(y).max(), t0, g, pan)
def scrape(t0, d, g, x, hi=True):
    """skate blade on ice: bright band noise with a little grain"""
    q = tt(d); y = flt(rng.normal(0, 1, len(q)), (2500, 9000) if hi else (1200, 5000), 'band') * (1 - .4 * (rng.random(len(q)) > .97)) * np.sin(np.pi * q / d) ** .6; put(fx, y / np.abs(y).max(), t0, g, at(x, t0))
def snowfall(t0, d, g, x, lo=80, hi=900):
    q = tt(d); y = flt(rng.normal(0, 1, len(q)), (lo, hi), 'band') * np.minimum(1, q / .03) * np.exp(-q * 3.5 / d); put(fx, y / np.abs(y).max(), t0, g, at(x, t0))
# ---- rink ambience: open air, faraway skaters, crowd murmur
q = tt(T); h = flt(rng.normal(0, 1, len(q)), (150, 700), 'band') * (1 + .3 * np.sin(2 * np.pi * .2 * q)); put(fx, h / np.abs(h).max(), 0, .025)
for k in range(14): t0 = rng.uniform(0, T - 1); scrape(t0, rng.uniform(.4, .9), .018, rng.uniform(-600, 2800), False)
# ---- opening: kid at the boards, Dad brags
voice(.05, [('a', 0, .22, 1.4), ('a', .3, .25, 1.5), ('i', .6, .6, 1.6)], 340, .5, 520, size=1.18)
for k in range(5): put(fx, ken(f'cloth{k % 4 + 1}', 1.6), .1 + .26 * k, .06, at(520, .2))      # knees knocking
voice(1.55, [('o', 0, .14, 1.0), ('a', .18, .16, 1.05), ('i', .38, .14, 1.0), ('a', .58, .14, 1.0), ('a', .76, .16, 1.1), ('o', .96, .3, .95)], 118, .38, 720, size=.88)
voice(2.95, [('i', 0, .14, 1.0), ('a', .2, .16, .95), ('e', .42, .26, .85)], 255, .26, 300)
put(fx, ken('cloth3', .9), 2.9, .12, at(300, 2.9))
# ---- beat 1: the glide + windmill + BONK
scrape(2.9, .9, .2, 860); scrape(3.85, .85, .22, 1100)
voice(3.82, [('o', 0, .25, 1.4), ('a', .28, .25, 1.5), ('o', .56, .3, 1.6)], 118, .5, 1100, size=.88)
for k in range(5): swish(3.85 + .17 * k, .15, .08, 900, 3500, at(1100, 4))                    # arms windmilling
put(fx, ken('dropLeather', .8), 4.7, .5, at(1210, 4.7)); thud(4.7, 110, .45, at(1210, 4.7), .5); bell(4.75, 2200, .03, 0, .4)
voice(5.32, [('a', 0, .14, .9), ('i', .18, .14, .95), ('e', .36, .16, .9), ('a', .56, .26, .8)], 118, .3, 1210, size=.88)
# ---- beat 2: the slow splits + RRRIP
put(fx, ken('creak2', .8), 6.3, .14, at(1210, 6.3)); scrape(7.0, 1.4, .12, 1210, False)
voice(7.05, [('i', 0, .3, .95), ('i', .45, .3, .9)], 118, .2, 1210, True, .88)
q = tt(.45); y = flt(rng.normal(0, 1, len(q)), (1800, 6500), 'band') * (rng.random(len(q)) > .55) * np.exp(-q * 4); put(fx, y / np.abs(y).max(), 8.4, .4, at(1210, 8.4))   # rip
put(fx, ken('cloth4', 1.4), 8.42, .3, at(1210, 8.4)); voice(8.5, [('o', 0, .35, 1.5)], 118, .3, 1210, size=.88)
put(fx, ken('creak1', 1.4), 9.05, .15, at(1210, 9.1)); swish(9.05, .25, .1)
# ---- beat 3: ONE BIG PUSH -> the slide -> THUD
voice(9.36, [('a', 0, .16, 1.3), ('a', .2, .16, 1.35), ('i', .4, .18, 1.4)], 118, .52, 1210, size=.88)
scrape(9.95, .2, .3, 1220); swish(10.0, .2, .15, 600, 2500, at(1230, 10))
voice(10.2, [('o', 0, .2, 1.5), ('a', .26, .2, 1.55), ('i', .52, .2, 1.6), ('i', .78, .4, 1.7)], 118, .45, 1500, size=.88)
q = tt(1.4); y = flt(rng.normal(0, 1, len(q)), (600, 3000), 'band') * np.minimum(1, q / .1) * np.minimum(1, (1.4 - q) / .05); put(fx, y / np.abs(y).max(), 10.15, .2, 0)   # sliding on his back
thud(11.55, 70, .7, at(V.XP, 11.55), .9); put(fx, ken('doorClose_2', .7), 11.55, .4, at(V.XP, 11.55)); put(fx, ken('creak3', .8), 11.62, .2, at(V.TREE, 11.6))
snowfall(11.6, .5, .05, V.TREE)
voice(12.17, [('a', 0, .18, .85), ('o', .24, .14, .9), ('a', .42, .3, .8)], 118, .22, V.XP - 340, size=.88)
# ---- the star wobbles... and the tree lets go
for k in range(4): bell(12.95 + k * .13, 3136 + 180 * (k % 2), .05, at(V.TREE, 13), .5)
put(fx, ken('creak2', .6), 13.2, .3, at(V.TREE, 13.2))
snowfall(13.4, 1.4, .6, V.TREE, 50, 700); thud(13.75, 55, .5, at(V.XP, 13.8), 1.0); whoom(13.45, 1.2, V.TREE, -300, .25)
for k in range(12): snowfall(13.45 + .07 * k, .3, .12, V.TREE - 100, 200, 1500)
voice(13.9, [('o', 0, .2, 1.3)], 118, .2, V.XP - 340, size=.88)
# ---- the snowman's head: wobble, fall, BUMP BUMP BUMP, rolls away
put(fx, ken('creak1', 1.6), 14.4, .14, at(V.SNX, 14.4)); swish(14.75, .4, .1, 500, 2000, at(V.SNX - 200, 14.9))
for k, t0 in enumerate((15.2, 15.5, 15.75)): thud(t0, 130 - 20 * k, .4, at(V.XP - 100 - 150 * k, t0), .35); voice(t0 + .02, [('u', 0, .12, 1.2 + .1 * k)], 118, .3, V.XP - 340, size=.88)
q = tt(1.75); y = flt(rng.normal(0, 1, len(q)), (90, 500), 'band') * (1 + .5 * np.sin(2 * np.pi * 5 * q)); y = y / np.abs(y).max()
pan = np.interp(q, q[::4800], [np.clip(at(V.lin(16.05 + a, V.BALL), 16.05 + a), -.6, .6) for a in q[::4800]]); i = int(16.05 * SR); a_ = (pan + 1) * np.pi / 4
fx[i:i + len(q), 0] += y * .22 * np.cos(a_); fx[i:i + len(q), 1] += y * .22 * np.sin(a_)          # the snowball rolling across the rink
# ---- the kid lets go
voice(16.55, [('a', 0, .7, 1.6)], 340, .5, 520, size=1.18)
scrape(17.0, .5, .25, 600); scrape(17.45, .9, .12, 720)
put(fx, ken('dropLeather', .6), V.POOF, .45, at(V.MOMX, V.POOF)); snowfall(V.POOF, .7, .7, V.MOMX, 100, 2500); thud(V.POOF, 90, .3, at(V.MOMX, V.POOF), .4)
voice(17.92, [('o', 0, .12, 1.5)], 255, .2, V.MOMX)
q = tt(.5); y = flt(rng.normal(0, 1, len(q)), (500, 1500), 'band') * np.sin(np.pi * q / .5); put(fx, y / np.abs(y).max(), 18.65, .05, at(V.MOMX, 18.7))   # the deadpan sip
voice(18.37, [('a', 0, .16, 1.4), ('i', .2, .16, 1.5), ('a', .42, .16, 1.5), ('i', .62, .3, 1.6)], 340, .5, 900, size=1.18)
for k in range(5): scrape(18.3 + k * .4, .38, .14, V.kid_x(18.5 + k * .4))
scrape(20.0, .4, .35, 1820); snowfall(20.0, .4, .12, 1840, 2000, 7000)                        # hockey stop + spray
# ---- tender + the loop
voice(20.47, [('a', 0, .14, 1.0), ('i', .18, .14, 1.05), ('i', .38, .14, 1.0), ('a', .58, .3, 1.2)], 340, .3, 1800, size=1.18)
voice(21.47, [('a', 0, .14, .9), ('a', .18, .14, .95), ('o', .36, .14, 1.0), ('o', .54, .14, .95), ('a', .72, .2, .9)], 118, .3, V.XP, size=.88)
for k in range(4): snowfall(21.4 + .12 * k, .25, .06, V.XP, 600, 3000)
swish(21.4, .4, .1, 400, 1800, at(V.XP, 21.5)); put(fx, ken('creak3', 1.1), 21.9, .15, at(V.XP, 21.9))
for k in range(6): put(fx, ken(f'cloth{k % 4 + 1}', 1.3), 22.3 + .2 * k, .06, at(V.XP, 22.5))
voice(22.97, [('a', 0, .25, 1.4), ('a', .32, .3, 1.5), ('i', .7, .55, 1.65)], 118, .55, V.XP, size=.88); whoom(23.0, .9, V.XP, -300, .2)
for k in range(5): scrape(22.1 + k * .5, .45, .1, V.kid_x(22.3 + k * .5))
# ---- music: skating waltz in F major, 3/4, never stops
BPM = 156; B = 60 / BPM; hz = lambda m: 440 * 2 ** ((m - 69) / 12)
def celesta(m, d=.6): q = tt(d); p = 2 * np.pi * hz(m) * q; return (np.sin(p) + .3 * np.sin(2 * p) * np.exp(-q * 8) + .15 * np.sin(3.01 * p) * np.exp(-q * 18)) * np.minimum(1, q / .003) * np.exp(-q * 4.5)
def pluck(m, d=.5):
    n_ = len(tt(d)); L = int(SR / hz(m)); buf = rng.uniform(-1, 1, L); out = np.zeros(n_)
    for i in range(n_): out[i] = buf[i % L]; buf[i % L] = .5 * (buf[i % L] + buf[(i + 1) % L]) * .996
    return flt(out, 1800, 'low') * np.exp(-tt(d) * 3)
def pad(ms, d): q = tt(d); y = sum(np.sin(2 * np.pi * hz(m) * q + .25 * np.sin(2 * np.pi * 4.6 * q)) for m in ms); return y * np.minimum(1, q / .25) * np.minimum(1, (d - q) / .3)
def sleigh(d=.09): q = tt(d); return flt(rng.normal(0, 1, len(q)), (5500, 11000), 'band') * np.exp(-q * 40)
CH = [(41, (57, 60, 65)), (41, (57, 60, 65)), (46, (58, 62, 65)), (46, (58, 62, 65)), (48, (58, 60, 64)), (48, (58, 60, 64)), (41, (57, 60, 65)), (36, (55, 60, 64))]
MEL = [[72, 0, 69], [72, 0, 77], [74, 0, 70], [74, 72, 70], [70, 0, 67], [76, 74, 72], [69, 0, 72], [67, 0, 0]]
LEV = [(0, .55), (1.45, .55), (1.5, .8), (2.85, .8), (2.9, 1.0), (3.8, 1.0), (4.65, .9), (4.7, .15), (6.2, .15), (6.3, .5), (8.35, .5), (8.4, .1), (9.25, .1), (9.3, .7), (10.1, .7), (10.15, 1.05),
       (11.5, 1.05), (11.55, .05), (13.35, .05), (13.45, .9), (14.4, .9), (14.7, .4), (16.0, .9), (17.75, .9), (17.8, .3), (18.3, .4), (18.35, 1.3), (20.2, 1.3), (20.4, .45), (22.8, .45), (22.9, .9), (T, .9)]
b = 0
while b * B < T - .05:
    q = b * B; g = V.key(q, LEV); bar = (b // 3) % 8; beat = b % 3; bass, chord = CH[bar]
    wob = 6.5 < q < 8.35                                                # Dad's splits: the waltz goes wobbly
    if beat == 0: put(mu, pluck(bass - (1 if wob and bar % 2 else 0)), q, .7 * max(g, .25), -.15)
    elif g > .3:
        for m in chord: put(mu, celesta(m - 12, .3) * .5, q, .16 * g, .1)
    m_ = MEL[bar][beat]
    if m_ and g > .45: put(mu, celesta(m_ + (12 if g > 1.2 else 0) - (1 if wob and beat == 1 else 0)), q, .3 * g, .25); g > 1.2 and put(mu, celesta(m_, .4), q, .12 * g, -.25)
    if g > .5: put(mu, sleigh(), q, (.16 if beat == 0 else .09) * g, .35)
    if 16.0 < q < 17.75: put(mu, pluck(bass + 12, .2), q + B / 2, .35, -.1)               # chase eighths under the rolling snowball
    b += 1
for k in range(12): put(mu, celesta(65 + (0, 2, 4, 5, 7, 9, 11, 12)[k % 8] + 12 * (k // 8), .5), 18.3 + k * .045, .22, (k / 12 - .5) * .8)   # "I'M SKATING" glissando
for k in range(8): put(mu, celesta(84 - (0, 2, 4, 5, 7, 9, 11, 12)[k], .3), 13.45 + k * .05, .12, .3)                        # avalanche run down
put(mu, pad((53, 57, 60, 65), 4.5), 18.3, .07, 0); put(mu, pad((53, 57, 60, 64), 2.6), 20.3, .06, 0); put(mu, pad((48, 55, 58, 64), 1.8), 11.6, .05, 0)
put(mu, pad((53, 57, 60, 65, 69), 1.7), 22.9, .08, 0)
# ---- mix
ir = np.stack([flt(rng.normal(0, 1, int(1.6 * SR)), 3500, 'low') * np.exp(-tt(1.6) * 3.5) for _ in range(2)], 1); ir /= np.sqrt((ir ** 2).sum(0)); dry = fx + vo; wet = np.stack([fftconvolve(dry[:, c], ir[:, c])[:len(dry)] for c in range(2)], 1)
e = np.abs(dry).max(1); e = sosfilt(butter(1, 4, 'low', fs=SR, output='sos'), e); mu *= (1 / (1 + 5 * np.clip(e, 0, None)))[:, None]
m = (dry + .16 * wet + .5 * mu)[:n]; m = np.stack([flt(m[:, c], 35, 'high') for c in range(2)], 1); m = np.tanh(m / np.abs(m).max() * 1.6); m /= np.abs(m).max() / .89; m[-int(.12 * SR):] *= np.linspace(1, 0, int(.12 * SR))[:, None]
with wave.open('out/ink_rink_raw.wav', 'wb') as f: f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes((m * 32767).astype(np.int16).tobytes())
for nm, bus in (('fx', fx), ('voice', vo), ('music', mu * .5)): print(nm, 'rms dB', round(20 * np.log10(np.sqrt((bus ** 2).mean())), 1), 'peak', round(np.abs(bus).max(), 2))
