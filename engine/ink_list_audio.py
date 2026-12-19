"""Sound for ink_list: CC0 foley (Kenney) + mumble voices + an original 'wish-list waltz' (3/4, 156 BPM, F major:
music-box celesta lead + plucked pizzicato bass + soft accordion-ish reed chords on 2 and 3 + sleigh-shaker ticks).
It scribbles along while the kid writes, runs after the rolling list, holds its breath when it won't fit, turns
smug and sly for Dad's "Mine's SHORT", spins up into a whirl while he is wrapped, lands one big chord on FWUMP,
goes tender for Mom's NAP and tiptoes out on Dad's little 'help?'."""
import numpy as np
src = open('ink_whisper_audio.py').read().replace('import ink_whisper as V', 'import ink_list as V').split('# ---- room:')[0]
exec(src)                                                  # same tools: put, at, ken, voice, whoom, bell
at = lambda x, t: max(-.9, min(.9, (x - V.spline(min(t, T), V.CAMX)) / 620))
def thud(t0, f, g, pan=0, d=.6): y = tt(d); put(fx, np.sin(2 * np.pi * (f * y + 4 * (1 - np.exp(-14 * y)))) * np.exp(-y * 8), t0, g, pan)
def swish(t0, d, g, lo=500, hi=3000, pan=0): q = tt(d); y = flt(rng.normal(0, 1, len(q)), (lo, hi), 'band') * np.sin(np.pi * q / d) ** 2; put(fx, y / np.abs(y).max(), t0, g, pan)
def scribble(t0, d, g, x, fast=1.0):
    """pencil on paper: scratchy bursts"""
    q = tt(d); env = (np.sin(2 * np.pi * 7 * fast * q) > -.2) * np.minimum(1, q / .02); y = flt(rng.normal(0, 1, len(q)), (2500, 7500), 'band') * env; put(fx, y / (np.abs(y).max() + 1e-9), t0, g, at(x, t0))
def rolling(t0, t1, g):
    """paper roll rumbling along: low rumble panned with the roll"""
    s = t0
    while s < t1: q = tt(.12); y = flt(rng.normal(0, 1, len(q)), (120, 700), 'band') * np.sin(np.pi * q / .12); put(fx, y / np.abs(y).max(), s, g, at(V.rx(s), s)); s += .1
def crunch(t0, g, x, d=.16):
    q = tt(d); y = flt(rng.normal(0, 1, len(q)), (250, 2600), 'band') * (rng.random(len(q)) > .45) * np.exp(-q * 22) * np.minimum(1, q / .01); put(fx, y / (np.abs(y).max() + 1e-9), t0, g, at(x, t0))
def steps(t0, t1, gap, x0, x1, g, snow=False):
    s = t0; k = 0
    while s < t1:
        x = x0 + (x1 - x0) * (s - t0) / (t1 - t0)
        if snow or x > V.WALL: crunch(s, g, x)
        else: put(fx, ken(f'footstep0{k % 10}', 1.1), s, g * .7, at(x, s))
        s += gap; k += 1
# ---- room tone: warm house, a far wind outside, clock tick in the kitchen
q = tt(T); h = flt(rng.normal(0, 1, len(q)), (150, 600), 'band') * (1 + .3 * np.sin(2 * np.pi * .13 * q)); put(fx, h / np.abs(h).max(), 0, .025)
for k in range(10): put(fx, ken('click1', 1.6), .3 + k * .5, .03, at(250, .3 + k * .5))
# ---- writing the list
scribble(0, 2.3, .14, V.KX0); scribble(3.9, .6, .2, V.KX0, 2.2)
voice(.05, [('a', 0, .14, 1.2), ('u', .18, .14, 1.15), ('a', .38, .16, 1.2), ('e', .6, .16, 1.25), ('i', .84, .2, 1.3), ('i', 1.1, .3, 1.2)], 340, .4, V.KX0, size=1.18)
voice(2.45, [('a', 0, .14, 1.0), ('a', .18, .14, 1.05), ('a', .4, .14, 1.0), ('u', .6, .16, .95), ('e', .86, .3, .9)], 118, .45, V.DX0, size=.88)
put(fx, ken('cloth3', 1.2), 3.6, .06, at(V.DX0, 3.6))                                               # sip
voice(3.92, [('o', 0, .16, 1.5), ('o', .22, .3, 1.7)], 340, .55, V.KX0, size=1.18)
# ---- the list drops and rolls away, the cat jumps on
put(fx, ken('bookPlace2', .8), 4.55, .3, at(575, 4.55)); bell(4.6, 1900, .03, at(600, 4.6), .5)
rolling(4.6, 9.7, .13); put(fx, ken('cloth2', 1.3), 5.0, .12, at(640, 5.0)); put(fx, ken('cloth1', 1.0), 5.4, .1, at(V.rx(5.4), 5.4))
for k in range(8): put(fx, ken('cardSlide' + str(k % 8 + 1)), 4.7 + .6 * k, .05, at(V.rx(4.7 + .6 * k), 4.7 + .6 * k))   # paper unfurling
steps(5.0, 6.2, .32, V.MOMX + 120, 1150, .3)
voice(6.3, [('o', 0, .14, 1.6), ('a', .16, .3, 1.8)], 255, .55, 1150); whoom(6.3, .5, 1150, 0, .1); swish(6.35, .4, .1, 500, 2500, at(1150, 6.4))
for k in range(3): put(fx, ken('cloth4', 1.3 + .1 * k), 6.9 + .07 * k, .12, at(1100, 6.9))           # socks land
thud(6.8, 90, .3, at(1150, 6.8), .3)
voice(6.92, [('a', 0, .14, 1.3), ('a', .18, .14, 1.35), ('u', .4, .2, 1.45), ('o', .66, .3, 1.6)], 255, .55, 1150)
steps(6.05, 10.1, .17, V.KX0, V.KEND, .3)
voice(8.32, [('a', 0, .14, 1.4), ('a', .18, .14, 1.45), ('a', .38, .14, 1.5), ('o', .58, .2, 1.6), ('i', .82, .3, 1.85)], 340, .6, 1900, size=1.18)
put(fx, ken('dropLeather', 1.1), 8.15, .2, at(1180, 8.15))                                         # Mom drops the basket
bell(9.65, 1600, .05, at(V.MB, 9.65), .4); put(fx, ken('metalClick', 1.0), 9.9, .2, at(2296, 9.9))   # roll stops at the post
put(fx, ken('cloth2', 1.5), 9.7, .1, at(V.MB, 9.8)); put(fx, ken('metalPot1', 1.4), 10.05, .12, at(V.MB, 10.05))   # cat lands on the mailbox
# ---- it doesn't fit
for k in range(4): put(fx, ken('metalLatch', 1.2 + .1 * k), 10.55 + .35 * k, .16, at(V.MB, 10.6))
voice(10.48, [('i', 0, .12, 1.0), ('o', .2, .14, .95), ('e', .4, .14, .95), ('i', .6, .3, .85)], 340, .3, V.KEND, size=1.18)
# ---- Dad: "Mine's SHORT."
steps(11.4, 11.8, .2, 1500, 1580, .3, True)
voice(11.98, [('a', 0, .2, .95), ('o', .3, .2, 1.0), ('o', .6, .4, .9)], 118, .5, 1580, size=.88)
steps(13.25, V.TRIP, .2, 1580, 1690, .3, True)
# ---- trip, WHIRRR, FWUMP
put(fx, ken('cloth1', .8), V.TRIP, .3, at(1690, V.TRIP)); voice(V.TRIP + .02, [('o', 0, .14, 1.4), ('a', .16, .3, 1.7)], 118, .6, 1690, size=.88); swish(V.TRIP + .05, .4, .2, 400, 2400, at(1720, V.TRIP))
for k in range(16):                                                                                  # each loop of paper round him
    tk = 14.1 + k * 1.4 / 16; ph = V.spin_phi(tk); swish(tk, .14, .1 + .05 * (k % 2), 1500, 6000, .6 * np.cos(ph)); put(fx, ken('cardSlide' + str(k % 8 + 1), 1.2), tk, .07, .5 * np.cos(ph))
for k in range(5): put(fx, ken('cardShuffle', 1.0 + .1 * k), 14.15 + .28 * k, .06, 0)
put(fx, ken('cardOpenPackage1', 1.0), 15.4, .2, at(V.WX, 15.4))                                     # the bow
put(fx, ken('creak1', 1.2), 15.55, .2, at(V.WX, 15.6))
thud(V.LAND, 55, .85, at(V.WX + 200, V.LAND), 1.0); put(fx, ken('dropLeather', .6), V.LAND, .5, at(V.WX + 200, V.LAND)); whoom(V.LAND, 1.0, V.WX + 200, 300, .25)
for k in range(8): crunch(V.LAND + .05 * k, .12, V.WX + 50 * k)
voice(16.92, [('a', 0, .14, 1.0), ('a', .18, .14, .98), ('a', .4, .14, .95), ('u', .6, .16, .92), ('e', .86, .26, .85)], 340, .32, V.KEND, size=1.18)
# ---- Mom's note
steps(17.4, 19.9, .3, 1460, V.MOMEND, .25, True)
voice(19.98, [('i', 0, .16, 1.0), ('a', .26, .14, 1.05), ('a', .5, .36, 1.15)], 255, .42, V.MOMEND)
put(fx, ken('metalLatch', 1.0), V.POST - .05, .25, at(V.MB, V.POST)); put(fx, ken('metalClick', .9), V.POST + .15, .25, at(V.MB, V.POST)); bell(V.POST + .15, 2400, .05, at(V.MB, 21.2), .8)
scribble(21.8, .9, .12, V.KEND, 1.5); voice(21.85, [('a', 0, .14, 1.2), ('a', .2, .14, 1.25), ('o', .44, .14, 1.2), ('o', .66, .3, 1.35)], 340, .38, V.KEND, size=1.18)
put(fx, ken('cloth3', 1.4), 23.6, .1, at(V.WX + 230, 23.6)); crunch(23.62, .08, V.WX + 230)            # cat lands on Dad
voice(23.05, [('a', 0, .16, 1.1), ('i', .3, .14, 1.15), ('e', .6, .16, 1.2), ('e', .9, .4, 1.4)], 118, .32, V.WX + 300, size=.88)
# ---- music: 'wish-list waltz' in F major, 3/4, never stops
BPM = 156; B = 60 / BPM; hz = lambda m: 440 * 2 ** ((m - 69) / 12)                    # B = one beat (quarter)
def celesta(m, d=.6): q = tt(d); p = 2 * np.pi * hz(m) * q; return (np.sin(p) + .3 * np.sin(2 * p) * np.exp(-q * 12) + .15 * np.sin(4.2 * p) * np.exp(-q * 30)) * np.minimum(1, q / .002) * np.exp(-q * 4.5)
def pizz(m, d=.35): q = tt(d); p = 2 * np.pi * hz(m) * q; return (np.sin(p) + .5 * np.sin(2 * p) * np.exp(-q * 20)) * np.minimum(1, q / .004) * np.exp(-q * 11)
def reed(ms, d=.3): q = tt(d); y = sum(flt(2 * ((hz(m) * q) % 1) - 1, 1800, 'low') for m in ms); return y * np.minimum(1, q / .02) * np.minimum(1, (d - q) / .06) * (1 + .1 * np.sin(2 * np.pi * 6 * q))
def shaker(d=.06): q = tt(d); return flt(rng.normal(0, 1, len(q)), (5000, 11000), 'band') * np.sin(np.pi * q / d)
def pad(ms, d): q = tt(d); y = sum(np.sin(2 * np.pi * hz(m) * q + .2 * np.sin(2 * np.pi * 4.6 * q)) for m in ms); return y * np.minimum(1, q / .2) * np.minimum(1, (d - q) / .3)
BAS = [41, 45, 46, 48, 41, 38, 43, 48]                                    # F  A  Bb  C  F  D  G  C (one per bar)
CHD = [(57, 60, 65), (57, 60, 64), (58, 62, 65), (58, 60, 64), (57, 60, 65), (57, 62, 66), (58, 62, 67), (58, 60, 64)]
MEL = [[72, 0, 69], [76, 74, 72], [74, 0, 70], [72, 0, 0], [77, 76, 74], [72, 0, 74], [74, 71, 67], [72, 70, 67]]
LEV = [(0, .6), (2.35, .6), (2.4, .35), (3.85, .35), (3.9, .8), (4.55, .8), (4.6, 1.0), (9.6, 1.05), (9.7, .2), (11.5, .2), (11.9, .5), (13.6, .5), (V.TRIP, .9), (14.1, 1.15), (15.5, 1.2),
       (15.6, .05), (V.LAND - .02, .05), (V.LAND, 1.0), (16.8, .35), (19.9, .35), (20.0, .5), (21.7, .55), (21.8, .6), (22.9, .6), (23.0, .3), (T, .3)]
sly = lambda q: 11.9 < q < 13.6
b = 0
while b * B < T - .05:
    q = b * B; g = V.key(q, LEV); bar = (b // 3) % 8; bt = b % 3; spin = 14.1 < q < 15.5; run = 4.6 < q < 9.6
    root = BAS[bar] - (1 if sly(q) and bar % 2 else 0)
    if bt == 0: put(mu, pizz(root, .4), q, .6 * max(g, .3), -.1)
    if bt in (1, 2) and g > .15: put(mu, reed([m - (1 if sly(q) and m % 12 == 4 else 0) for m in CHD[bar]], B * .7), q, .05 * g, .15)
    m_ = MEL[bar][bt]
    if m_ and g > .3 and not sly(q): put(mu, celesta(m_ + (12 if g > 1.02 else 0)), q, .28 * g, .25)
    if sly(q) and bt == 0: put(mu, celesta(m_ or 72, .2), q, .14, .3); put(mu, celesta((m_ or 72) - 1, .2), q + B / 2, .1, .3)
    if run and g > .4: put(mu, celesta((MEL[bar][(bt + 1) % 3] or 74) + 12, .2), q + B / 2, .1, -.25)
    if spin:
        for k in range(4): put(mu, celesta(84 + (0, 4, 7, 12)[(b * 4 + k) % 4], .15), q + k * B / 4, .08, .5 * np.sin(b + k))
    if g > .45: put(mu, shaker(), q, (.1 if bt == 0 else .05) * g, .35); put(mu, shaker(), q + B / 2, .04 * g, .35)
    b += 1
for k in range(6): put(mu, celesta(65 + (0, 4, 7, 12, 16, 19)[k], .4), 4.6 + k * .05, .14, (k / 6 - .5) * .8)          # the roll drops: run up
for k in range(5): put(mu, celesta(84 - (0, 3, 5, 8, 12)[k], .4), V.FALL + k * .07, .07, .3)                              # he teeters
put(mu, pad((53, 57, 60, 65, 69), 1.6), V.LAND, .12, 0); put(mu, pad((53, 60, 64, 69), 2.0), 19.9, .07, 0); put(mu, pad((58, 62, 65, 69), 1.6), 21.8, .06, 0)
put(mu, celesta(89, .9), V.POST + .15, .12, .3); put(mu, pad((50, 57, 62, 65), 2.0), 9.7, .05, 0); put(mu, pad((53, 57, 60, 64), 1.7), T - 1.7, .06, 0)
# ---- mix
ir = np.stack([flt(rng.normal(0, 1, int(1.2 * SR)), 3500, 'low') * np.exp(-tt(1.2) * 4.5) for _ in range(2)], 1); ir /= np.sqrt((ir ** 2).sum(0)); dry = fx + vo; wet = np.stack([fftconvolve(dry[:, c], ir[:, c])[:len(dry)] for c in range(2)], 1)
e = np.abs(dry).max(1); e = sosfilt(butter(1, 4, 'low', fs=SR, output='sos'), e); mu *= (1 / (1 + 5 * np.clip(e, 0, None)))[:, None]
m = (dry + .12 * wet + .5 * mu)[:n]; m = np.stack([flt(m[:, c], 35, 'high') for c in range(2)], 1); m = np.tanh(m / np.abs(m).max() * 1.6); m /= np.abs(m).max() / .89; m[-int(.12 * SR):] *= np.linspace(1, 0, int(.12 * SR))[:, None]
with wave.open('out/ink_list_raw.wav', 'wb') as f: f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes((m * 32767).astype(np.int16).tobytes())
for nm, bus in (('fx', fx), ('voice', vo), ('music', mu * .5)): print(nm, 'rms dB', round(20 * np.log10(np.sqrt((bus ** 2).mean())), 1), 'peak', round(np.abs(bus).max(), 2))
