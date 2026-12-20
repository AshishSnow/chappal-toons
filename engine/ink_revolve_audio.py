"""Sound for ink_revolve: CC0 foley (Kenney) + mumble voices + an original 'revolving-door waltz' (D major, 3/4, 168 BPM:
plucked pizzicato bass on 1, squeezy reed (accordion-ish) chords on 2 + 3, music-box lead, glockenspiel ticks). It turns
round and round with the door, whirls up an octave when the door spins fast, drops out on FWUMP / WHAM / CRASH, tiptoes
while everyone is buried in presents, and comes back as a small, slightly wonky tag for Dad's '...wheee.'"""
import numpy as np
src = open('ink_whisper_audio.py').read().replace('import ink_whisper as V', 'import ink_revolve as V').split('# ---- room:')[0]
exec(src)                                                  # same tools: put, at, ken, voice, whoom, bell
exec(open('ink_voice.py').read())                          # better mumble voice() + LIPS log for the lip-sync
at = lambda x, t: max(-.9, min(.9, (x - V.spline(min(t, T), V.CAMX)) / 620))
def thud(t0, f, g, pan=0, d=.6): y = tt(d); put(fx, np.sin(2 * np.pi * (f * y + 4 * (1 - np.exp(-14 * y)))) * np.exp(-y * 8), t0, g, pan)
def swish(t0, d, g, lo=500, hi=3000, pan=0): q = tt(d); y = flt(rng.normal(0, 1, len(q)), (lo, hi), 'band') * np.sin(np.pi * q / d) ** 2; put(fx, y / np.abs(y).max(), t0, g, pan)
def steps(t0, t1, gap, x0, x1, g, r=1.1, snow=False):
    s = t0; k = 0
    while s < t1:
        x = x0 + (x1 - x0) * (s - t0) / max(.01, t1 - t0); put(fx, ken(f'footstep0{k % 10}', r * (.78 if snow else 1)), s, g, at(x, s))
        if snow: put(fx, ken('cloth' + str(1 + k % 4), 1.6), s, g * .4, at(x, s))
        s += gap; k += 1
def squeak(t0, g, x, f=2400): q = tt(.12); put(fx, np.sin(2 * np.pi * np.cumsum(f * (1 + .3 * np.sin(np.pi * q / .12))) / SR) * np.sin(np.pi * q / .12), t0, g, at(x, t0))
MOM, DAD, KID, CLK = 255, 118, 340, 150
# ---- ambience: winter wind outside (fades inside), store hum inside
q = tt(T); h = flt(rng.normal(0, 1, len(q)), (200, 900), 'band') * (1 + .5 * np.sin(2 * np.pi * .09 * q)); put(fx, h / np.abs(h).max(), 0, .028)
hum = flt(rng.normal(0, 1, len(q)), (90, 160), 'band'); put(fx, hum / np.abs(hum).max(), 0, .012)
# ---- the door: wings whoosh past on every quarter turn (rate follows the spin)
r = 0.0; s = 0.0
while s < T:
    sp = abs(V.spin(s))
    if sp > .05:
        r += sp * .01 * 4
        if r >= 2: r -= 2                                       # every half turn, slow spins only: one soft low air push
        if r >= 1.99 and sp < .9: swish(s, .35, .05, 200, 1200, at(V.DX, s))
    s += .01
for a, b_ in ((7.0, 8.4), (V.WHAM, V.THUD)):                    # fast spins: one smooth airy whirl, no rapid clicks
    qq = tt(b_ - a); y = flt(rng.normal(0, 1, len(qq)), (250, 1500), 'band') * np.sin(np.pi * qq / (b_ - a)) ** 1.5 * (1 + .3 * np.sin(2 * np.pi * 3 * qq)); put(fx, y / np.abs(y).max(), a, .09, at(V.DX, a))
# ---- opening
voice(.05, [('e', 0, .22, 1.15), ('e', .27, .22, 1.2), ('e', .54, .22, 1.25), ('a', .81, .3, 1.15)], KID, .34, 1500, size=1.12)
voice(1.32, [('a', 0, .2, 1.2), ('a', .45, .4, 1.1)], DAD, .55, 1120, size=.88)
put(fx, ken('handleSmallLeather', 1.0), .2, .08, at(1120, .2))
voice(2.72, [('i', 0, .14, 1.0), ('i', .2, .3, .95)], DAD, .45, 1120, size=.88)
put(fx, ken('dropLeather', 1.2), 2.84, .25, at(1185, 2.84)); put(fx, ken('dropLeather', 1.4), 2.9, .2, at(1250, 2.9))
steps(2.9, 3.3, .14, 1120, 1346, .2, snow=True)
# ---- beat 1: one lap
steps(3.3, 5.5, .3, 1346, 1346, .12)
for k in range(3): voice(3.8 + .6 * k, [('e', 0, .14, 1.15)], KID, .14, 1500, size=1.12)
steps(5.5, 5.9, .14, 1346, 1150, .2, snow=True)
voice(5.62, [('a', 0, .2, .9), ('u', .3, .4, .8)], DAD, .4, 1150, size=.88)
steps(6.4, 6.9, .13, 1150, 1346, .2, snow=True)
# ---- beat 2: HUP!! the spin, FWUMP
voice(6.92, [('u', 0, .3, 1.6)], DAD, .6, 1346, size=.88); thud(6.95, 120, .3, at(1346, 6.95), .3)
whoom(7.0, 1.4, 1500, 0, .12)
voice(7.52, [('a', 0, .14, 1.4), ('e', .2, .14, 1.5), ('a', .4, .4, 1.6)], KID, .55, 1500, size=1.18)
voice(7.3, [('a', 0, 1.0, 1.5)], DAD, .2, 1500, size=.88)
swish(8.4, .3, .25, 300, 2500, at(1200, 8.5)); thud(8.66, 55, .8, at(V.SB, 8.66), .8); put(fx, ken('dropLeather', .6), 8.66, .7, at(V.SB, 8.66)); swish(8.66, .5, .25, 1500, 6000, at(V.SB, 8.7))
for k in range(3): bell(8.9 + .6 * k, 1175 + 150 * (k % 2), .03, at(V.SB, 9.0))
voice(9.22, [('a', 0, .16, 1.4), ('e', .2, .4, 1.6)], KID, .55, 1500, size=1.18)
# ---- beat 3: THAT'S IT!! sprint, WHAM, slide, CRASH
put(fx, ken('dropLeather', 1.4), 9.85, .2, at(V.SB, 9.85)); steps(9.95, 10.3, .14, V.SB, 800, .2, snow=True)
voice(10.33, [('a', 0, .16, 1.5), ('a', .22, .14, 1.6), ('i', .42, .3, 1.8)], DAD, .65, 800, size=.88); whoom(10.35, .8, 800, 300, .12)
steps(11.0, V.WHAM, .1, 800, 1346, .32, snow=True)
thud(V.WHAM, 50, 1.0, at(1346, V.WHAM), 1.0); put(fx, ken('doorClose_4', .8), V.WHAM, .6, at(1346, V.WHAM)); whoom(V.WHAM, 1.1, 1400, 600, .22)
voice(V.OUT3, [('a', 0, 1.2, 1.45)], DAD, .25, 2000, size=.88)
qq = tt(1.4); y = flt(rng.normal(0, 1, len(qq)), (400, 3000), 'band') * np.minimum(1, qq / .05) * np.exp(-qq * 1.5); put(fx, y / np.abs(y).max(), V.OUT3, .3, 0)
for k in range(3): squeak(V.OUT3 + .15 + .4 * k, .025, 1900 + 150 * k, 1400 + 200 * k)
thud(V.CRASH, 70, .8, at(2760, V.CRASH), .7)
for k in range(10): put(fx, ken(('cardShove1', 'cardShove2', 'cardShove3', 'cardPlace1', 'cardPlace3')[k % 5], .7 + .05 * k), V.CRASH + .05 + .09 * k + .03 * rng.random(), .45 - .03 * k, at(2700 + 30 * k, V.CRASH))
for k in range(6): thud(V.CRASH + .4 + .12 * k, 160 + 30 * k, .22, at(2500 + 60 * k, V.CRASH + .5), .25)
put(fx, ken('cardSlide4', .9), V.TIP - .05, .3, at(3290, V.TIP))
swish(V.TIP, .5, .25, 800, 5000, at(3400, V.TIP)); thud(V.THUD, 60, .7, at(3500, V.THUD), .7); put(fx, ken('dropLeather', .8), V.THUD, .5, at(3500, V.THUD))
for k in range(4): bell(V.THUD + .05 * k, 1047 * (1.12 ** k), .035, at(3500, V.THUD))
for k in range(3): bell(13.5 + .6 * k, 1175 + 150 * (k % 2), .03, at(2760, 13.6))
# ---- quiet
voice(15.12, [('i', 0, .14, .9), ('a', .18, .16, .95), ('a', .42, .35, .85)], CLK, .4, 3760, size=1.0)
s = 14.85
while s < V.BOOP: put(fx, ken('rollover' + str(1 + int(s * 20) % 6), 1.0), s, .06, at(3420 - 585 * (s - 14.85) / 1.35, s)); s += .11
put(fx, ken('metalClick', 1.3), V.BOOP, .35, at(2810, V.BOOP)); bell(V.BOOP, 2637, .07, at(2810, V.BOOP))
voice(17.02, [('a', 0, .14, .8), ('o', .2, .4, .75)], DAD, .28, 2760, size=.88)
steps(16.8, 17.7, .22, 1654, 2120, .12, r=1.5)
voice(18.32, [('e', 0, .14, 1.05), ('a', .18, .16, 1.0), ('i', .4, .14, 1.0), ('i', .58, .3, .9)], MOM, .55, 2250)
# ---- leaving
for k in range(9): put(fx, ken(('cardSlide1', 'cardPlace2', 'cardShove4')[k % 3], 1.0 + .05 * k), V.UP + .04 * k, .22, at(2500 + 40 * k, V.UP))
steps(19.0, V.LEAVE, .2, 2250, 1654, .18); steps(18.8, V.LEAVE, .18, 2120, 1654, .14, r=1.5); steps(19.6, 21.5, .22, 2352, 1654, .2)
steps(21.4, 22.0, .2, 1346, 1060, .16, snow=True); steps(21.4, 22.1, .17, 1346, 900, .12, snow=True)
voice(21.6, [('e', 0, .5, 1.4)], DAD, .2, 1654, size=.88)
voice(23.07, [('i', 0, .25, .9), ('i', .35, .3, 1.1), ('i', .75, .55, 1.2)], DAD, .4, 1500, size=.88, whisper=False)
# ---- music: 'revolving-door waltz', D major, 3/4, 168 BPM, never stops
BPM = 168; B = 60 / BPM; hz = lambda m: 440 * 2 ** ((m - 69) / 12)
def pluck(m, d=.5):
    f = hz(m); p = int(SR / f); buf = rng.uniform(-1, 1, p); out = np.zeros(int(d * SR))
    for i in range(len(out)): out[i] = buf[i % p]; buf[i % p] = .5 * (buf[i % p] + buf[(i + 1) % p]) * .994
    return flt(out, 900, 'low') * np.minimum(1, tt(d) / .012) * np.minimum(1, (d - tt(d)) / .04)
def reed(ms, d=.3):                                        # soft felt pad (was a buzzy saw reed)
    q = tt(d); y = sum(np.sin(2 * np.pi * hz(m) * q) + .25 * np.sin(4 * np.pi * hz(m) * q) + .5 * np.sin(2 * np.pi * hz(m) * 1.003 * q) for m in ms)
    return y * np.minimum(1, q / .03) * np.minimum(1, (d - q) / .08)
def mbox(m, d=.7): q = tt(d); p = 2 * np.pi * hz(m) * q; return (np.sin(p) + .4 * np.sin(3.01 * p) * np.exp(-q * 9) + .2 * np.sin(5.3 * p) * np.exp(-q * 20)) * np.minimum(1, q / .015) * np.exp(-q * 4)
def glock(m, d=.4): q = tt(d); return np.sin(2 * np.pi * hz(m) * q) * np.exp(-q * 9) * np.minimum(1, q / .001)
_pl = {}
def PL(m, d):
    if (m, d) not in _pl: _pl[(m, d)] = pluck(m, d)
    return _pl[(m, d)]
BAS = [38, 45, 43, 38, 40, 45, 38, 33]
CH = [(62, 66, 69), (61, 64, 69), (62, 67, 71), (62, 66, 69), (64, 67, 71), (61, 64, 67), (62, 66, 69), (61, 64, 69)]
MEL = [[74, 0, 78, 76, 0, 74], [73, 0, 76, 81, 0, 0], [79, 0, 78, 76, 0, 74], [78, 0, 74, 69, 0, 0],
       [76, 0, 79, 83, 0, 79], [76, 0, 73, 69, 0, 73], [74, 76, 78, 81, 0, 78], [76, 0, 73, 74, 0, 0]]
LEV = [(0, .8), (2.6, .7), (3.3, .55), (5.5, .55), (5.6, .3), (6.4, .5), (6.9, .7), (7.0, 1.1), (8.4, 1.1), (8.6, 0), (9.2, 0), (9.3, .45), (10.3, .55), (11.0, .8), (V.WHAM, 1.0),
       (V.WHAM + .02, 0), (V.OUT3, 0), (V.OUT3 + .05, 1.1), (V.CRASH, 1.1), (V.CRASH + .02, 0), (14.9, 0), (15.0, .25), (17.9, .3), (18.3, .4), (V.UP, .6), (21.4, .7), (22.6, .55), (23.0, .5), (T, .5)]
fast = lambda q: 7.0 < q < 8.4 or V.OUT3 < q < V.CRASH
b = 0
while b * B < T - .05:
    q = b * B; g = V.key(q, LEV); bar = (b // 3) % 8; bt = b % 3
    if g > .02:
        wob = 1 + (.012 * np.sin(q * 3) if q > 22.6 else 0)
        if bt == 0: put(mu, PL(BAS[bar], B * 2.6), q, .55 * g, -.1)
        elif g > .2: put(mu, reed(CH[bar], B * .8), q, .035 * g, .2)
        for h_ in (0, 1):
            m_ = MEL[bar][bt * 2 + h_]
            if m_ and g > .2: put(mu, mbox(m_ - 12, .7), q + h_ * B / 2, .2 * g * wob, .25)
    b += 1
for k in range(6): put(mu, mbox(62 + (0, 4, 7, 12, 16, 19)[k], .5), V.OUT3 + k * .1, .12, (k / 6 - .5) * .8)
put(mu, mbox(74, 1.2), V.THUD + .4, .08, .3); put(mu, reed((62, 66, 69, 74), 1.4), T - 1.4, .04, 0); put(mu, PL(38, 1.2), T - 1.2, .5, 0)
# ---- mix
ir = np.stack([flt(rng.normal(0, 1, int(1.0 * SR)), 3500, 'low') * np.exp(-tt(1.0) * 5) for _ in range(2)], 1); ir /= np.sqrt((ir ** 2).sum(0)); FXONLY = True                                              # Ashish 21 Dec: object sounds only - no voices, no music
if FXONLY: vo[:] = 0; mu[:] = 0
dry = fx + .6 * vo; wet = np.stack([fftconvolve(dry[:, c], ir[:, c])[:len(dry)] for c in range(2)], 1)
e = np.abs(dry).max(1); e = sosfilt(butter(1, 4, 'low', fs=SR, output='sos'), e); mu *= (1 / (1 + 5 * np.clip(e, 0, None)))[:, None]
m = (dry + .12 * wet + 1.4 * mu)[:n] if not FXONLY else (dry + .12 * wet)[:n]; m = np.stack([flt(flt(m[:, c], 35, 'high'), 7000, 'low', 1) for c in range(2)], 1); m = np.tanh(m / np.abs(m).max() * 1.1); m /= np.abs(m).max() / .89; m[-int(.12 * SR):] *= np.linspace(1, 0, int(.12 * SR))[:, None]
with wave.open('out/ink_revolve_raw.wav', 'wb') as f: f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes((m * 32767).astype(np.int16).tobytes())
dump_lips('ink_revolve')
for nm, bus in (('fx', fx), ('voice', vo), ('music', mu * .5)): print(nm, 'rms dB', round(20 * np.log10(np.sqrt((bus ** 2).mean()) + 1e-12), 1), 'peak', round(np.abs(bus).max(), 2))
