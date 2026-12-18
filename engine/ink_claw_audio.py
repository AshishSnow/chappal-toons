"""Sound for ink_claw: CC0 foley (Kenney) + mumble voices + an original arcade tune (marimba lead + plucky square bass + shaker,
120 BPM, G major) that bounces through the arcade, holds its breath while Dad shakes the machine, nearly stops at "I'm out",
and bursts into a jackpot glissando when the plushies pour out."""
import numpy as np
src = open('ink_whisper_audio.py').read().replace('import ink_whisper as V', 'import ink_claw as V').split('# ---- room:')[0]
exec(src)                                                  # same tools: put, at, ken, voice, whoom, bell
at = lambda x, t: max(-.9, min(.9, (x - V.spline(min(t, T), V.CAMX)) / 620))
def env(q, ks): return np.interp(q, [a for a, _ in ks], [b for _, b in ks])
def thud(t0, f, g, pan=0, d=.6): y = tt(d); put(fx, np.sin(2 * np.pi * (f * y + 4 * (1 - np.exp(-14 * y)))) * np.exp(-y * 8), t0, g, pan)
def swish(t0, d, g, lo=500, hi=3000, pan=0): q = tt(d); y = flt(rng.normal(0, 1, len(q)), (lo, hi), 'band') * np.sin(np.pi * q / d) ** 2; put(fx, y / np.abs(y).max(), t0, g, pan)
def steps(t0, t1, gap, x, g, rate):
    k = 0; s = t0
    while s < t1: put(fx, ken(f'footstep0{k * 3 % 10}', rate * rng.uniform(.94, 1.06)), s, g * rng.uniform(.8, 1), at(x(s), s)); s += gap; k += 1
def clink(t0, g, pan, k=0): put(fx, ken(('chipLay1', 'chipLay2', 'chipLay3', 'chipsCollide1', 'chipsCollide2')[k % 5], rng.uniform(1.2, 1.6)), t0, g, pan); bell(t0, rng.uniform(2800, 4200), g * .12, pan, .25)
def motor(t0, t1, g=.09):
    q = tt(t1 - t0); f = 95 + 8 * np.sin(2 * np.pi * 3 * q); ph = np.cumsum(f) / SR; y = flt((2 * (ph % 1) - 1) + .5 * (2 * ((2 * ph) % 1) - 1), (120, 1400), 'band') * np.minimum(1, q / .05) * np.minimum(1, (t1 - t0 - q) / .05)
    put(fx, y / np.abs(y).max(), t0, g, at(V.claw_x((t0 + t1) / 2), t0))
# ---- arcade room: hum + far-away game bleeps
q = tt(T); h = flt(rng.normal(0, 1, len(q)), (70, 260), 'band'); put(fx, h / np.abs(h).max(), 0, .03)
for k in range(30):
    t0 = rng.uniform(0, T - .5); f0 = rng.choice([523, 659, 784, 988, 1175]); d = .07; y = np.sign(np.sin(2 * np.pi * f0 * tt(d))) * np.exp(-tt(d) * 20); put(fx, y, t0, .012, rng.uniform(-.8, .8))
# ---- try 1
for a, b in ((0, 1.3), (1.6, 2.5), (2.4, 2.95), (10.72, 11.22), (11.48, 12.05), (16.95, 17.32), (17.6, 18.4)): motor(a, b)
voice(.05, [('a', 0, .2, 1.0), ('o', .24, .16, 1.05), ('a', .44, .16, 1.0), ('a', .66, .4, .9)], 118, .34, 1340, size=.88)
put(fx, ken('metalLatch', 1.2), 1.45, .3, at(1780, 1.4)); put(fx, ken('metalClick', 1.0), 1.55, .2, at(1780, 1.5))
voice(1.62, [('o', 0, .22, 1.3), ('i', .28, .5, 1.5)], 118, .55, 1340, size=.88)
put(fx, ken('metalClick', .8), 2.98, .25, at(1660, 3)); swish(3.0, .35, .12, 600, 2500, at(1680, 3)); put(fx, ken('dropLeather', 1.4), 3.38, .25, at(1700, 3.4)); thud(3.38, 140, .12, at(1700, 3.4), .3)
voice(3.06, [('o', 0, .8, 1.5)], 118, .55, 1340, size=.88)
voice(4.12, [('i', 0, .14, 1.0), ('a', .18, .14, 1.0), ('u', .36, .14, .95), ('a', .52, .14, 1.0), ('a', .7, .14, .95), ('e', .86, .26, .85)], 255, .3, 1080)
voice(5.27, [('a', 0, .16, 1.0), ('o', .22, .2, 1.1), ('o', .5, .26, .9)], 118, .42, 1340, size=.88)
# ---- the run for change
steps(6.0, 7.3, .2, V.dad_x, .3, .95); swish(6.0, .5, .08)
put(fx, ken('cardSlide3', 1.0), 7.32, .3, at(V.CHG, 7.3)); motor(7.38, 7.62, .06)
for k in range(16): clink(7.6 + k * .052 + rng.uniform(0, .02), .22, at(V.CHG + 80, 7.7), k)
put(fx, ken('handleCoins', 1.0), 7.65, .4, at(V.CHG + 100, 7.7)); put(fx, ken('handleCoins2', 1.0), 8.0, .35, at(V.CHG + 100, 8))
for k in range(9): clink(7.9 + .05 * k, .14, at(V.CHG + 60, 8), k + 2)
put(mu, np.zeros(1), 0)
steps(8.5, 10.3, .2, V.dad_x, .3, .95)
for k, td in enumerate(V.DROPS): clink(td + .25, .16, at(V.dad_x(td), td + .25), k)
voice(9.87, [('a', 0, .16, 1.3), ('a', .2, .4, 1.5)], 118, .5, 1340, size=.88)
put(fx, ken('metalClick', 1.4), 10.45, .2, at(1490, 10.5)); bell(10.5, 1568, .05, at(1490, 10.5), .5)
# ---- try 2 + 3
voice(11.02, [('a', 0, .2, .95), ('o', .26, .4, .9)], 118, .26, 1340, True, .88)
put(fx, ken('metalLatch', 1.3), 11.32, .3, at(1700, 11.3)); swish(12.02, .35, .2, 500, 3000, at(1600, 12.05)); put(fx, ken('dropLeather', 1.3), 12.36, .28, at(1606, 12.4))
voice(12.16, [('a', 0, .2, 1.4), ('o', .26, .36, 1.55)], 118, .55, 1340, size=.88)
for k in range(22): put(fx, ken(f'chipsCollide{k % 4 + 1}', rng.uniform(.6, .9)), 12.9 + k * .043, .16, at(1740, 13));
put(fx, ken('creak1', 1.2), 12.95, .25, at(1740, 13)); put(fx, ken('creak3', 1.3), 13.4, .22, at(1740, 13.4))
voice(12.92, [('a', 0, .32, 1.3), ('a', .4, .2, 1.4), ('a', .64, .3, 1.5)], 118, .55, 1400, size=.88)
voice(13.97, [('e', 0, .36, .85)], 175, .26, V.CLX, size=.95)
# ---- quiet: out of coins
voice(14.92, [('a', 0, .16, .9), ('a', .24, .2, .82), ('a', .5, .3, .72)], 118, .26, 1340, size=.88)
put(fx, ken('cloth2', 1.0), 15.1, .12, at(1300, 15.1)); put(fx, ken('cardPlace2', .9), 16.15, .18, at(1320, 16.2))
steps(15.95, 16.6, .17, V.kid_x, .14, 1.5)
voice(16.07, [('a', 0, .2, 1.0), ('e', .26, .3, .95)], 340, .3, 1300, size=1.18)
put(fx, ken('metalClick', 1.6), 16.78, .2, at(1490, 16.8)); bell(16.8, 1760, .06, at(1490, 16.8), .6); put(fx, ken('switch3', 1.0), 16.92, .35, at(1510, 16.9))
put(fx, ken('metalPot1', 1.1), 17.32, .45, at(1600, 17.3)); thud(17.32, 160, .3, at(1600, 17.3), .35)
swish(17.36, .28, .15, 800, 3000, at(1580, 17.4)); put(fx, ken('dropLeather', 1.0), 17.62, .3, at(1570, 17.6))
# ---- JACKPOT
for k in range(26): bell(17.85 + k * .065, (1568, 1976, 2349, 3136)[k % 4], .07, rng.uniform(-.3, .5), .7)
whoom(17.86, 1.3, 1590, -500, .35)
for k in range(44): q0 = 17.95 + k * .03 + rng.uniform(0, .02); put(fx, ken(f'cloth{k % 4 + 1}', rng.uniform(1.1, 1.6)), q0, .12, at(rng.uniform(1050, 1600), q0))
for k in range(18): q0 = 18.2 + k * .06 + rng.uniform(0, .03); thud(q0, rng.uniform(90, 140), .07, at(rng.uniform(1050, 1600), q0), .25)
voice(17.9, [('u', 0, .5, 1.7), ('u', .5, .4, 1.6)], 340, .42, 1430, size=1.18)
voice(17.95, [('a', 0, .4, 1.5)], 255, .3, 1080); voice(18.6, [('a', 0, .16, 1.6)], 255, .2, 1080)
voice(18.1, [('m', 0, .25, 1.2), ('m', .3, .25, 1.3)], 118, .3, 1235, size=.88)
# ---- tender
voice(20.02, [('o', 0, .16, 1.05), ('u', .2, .16, 1.0), ('a', .44, .34, .95)], 340, .3, 1398, size=1.18)
q = tt(.35); y = flt(rng.normal(0, 1, len(q)), (1500, 5000), 'band') * np.sin(np.pi * q / .35); put(fx, y / np.abs(y).max(), 20.9, .05, at(1235, 21))   # sniff
voice(21.12, [('a', 0, .2, .95), ('i', .3, .2, 1.05), ('o', .55, .35, .95)], 118, .3, 1235, size=.88)
q = tt(.7); y = flt(rng.normal(0, 1, len(q)), (2000, 7000), 'band') * (.5 + .5 * np.sign(np.sin(2 * np.pi * 14 * q))) * np.exp(-q * 1.5); put(fx, y / np.abs(y).max(), 21.7, .07, at(1450, 21.9))   # coin rolls
clink(22.4, .2, at(1372, 22.4)); bell(22.5, 2637, .06, 0, .8)
voice(22.57, [('a', 0, .2, 1.0), ('o', .24, .16, 1.05), ('a', .46, .16, 1.0), ('a', .7, .4, .9)], 118, .4, 1235, size=.88)
voice(23.82, [('o', 0, .6, 1.5)], 340, .5, 1398, size=1.18); voice(23.82, [('o', 0, .6, 1.4)], 255, .5, 1080); whoom(23.84, .8, 1200, 200, .2)
# ---- music: arcade marimba tune in G major; never stops
BPM = 120; B = 60 / BPM; hz = lambda m: 440 * 2 ** ((m - 69) / 12)
def marimba(m, d=.5): q = tt(d); p = 2 * np.pi * hz(m) * q; return (np.sin(p) + .4 * np.sin(4 * p) * np.exp(-q * 30) + .1 * np.sin(10 * p) * np.exp(-q * 60)) * np.minimum(1, q / .002) * np.exp(-q * 7)
def sqbass(m, d=.22): q = tt(d); ph = hz(m) * q; y = flt(np.sign(np.sin(2 * np.pi * ph)), 900, 'low'); return y * np.minimum(1, q / .004) * np.exp(-q * 9)
def shaker(d=.07): q = tt(d); return flt(rng.normal(0, 1, len(q)), (4500, 10000), 'band') * np.sin(np.pi * q / d) ** 2
def pad(ms, d): q = tt(d); y = sum(np.sin(2 * np.pi * hz(m) * q + .3 * np.sin(2 * np.pi * 5 * q)) for m in ms); return y * np.minimum(1, q / .2) * np.minimum(1, (d - q) / .3)
LEV = [(0, .8), (2.95, .8), (3.0, .2), (3.9, .2), (4.0, .7), (5.9, .7), (6.0, 1.0), (10.3, 1.0), (10.4, .8), (12.85, .8), (12.9, .5), (13.85, .5), (13.9, .05), (14.7, .05), (14.8, .15), (16.9, .15), (17.0, .35), (17.8, .35), (17.85, 1.3), (19.5, 1.2), (19.9, .5), (22.3, .5), (22.5, .8), (23.75, .8), (23.8, 1.2), (T, 1.2)]
MEL = [67, 0, 71, 74, 76, 0, 74, 71, 72, 0, 76, 0, 74, 0, 0, 0, 71, 0, 74, 79, 78, 0, 76, 74, 72, 71, 69, 0, 67, 0, 0, 0]
BASS = [43, 0, 50, 0, 43, 0, 50, 43, 48, 0, 55, 0, 48, 0, 55, 48, 45, 0, 52, 0, 45, 0, 52, 45, 50, 0, 57, 0, 50, 0, 54, 50]
b = 0
while b * B / 2 < T - .05:
    q = b * B / 2; g = V.key(q, LEV); tense = 12.9 < q < 13.85
    bm = BASS[b % 32]
    if tense: put(mu, sqbass(50 + (b % 2)), q, .5 * g, -.1)
    elif bm and g > .05: put(mu, sqbass(bm), q, .55 * g, -.1)
    m_ = MEL[b % 32]
    if m_ and g > .3 and not tense: put(mu, marimba(m_), q, .34 * g, .2); g > 1 and put(mu, marimba(m_ + 12, .3), q, .12 * g, -.2)
    if g > .3: put(mu, shaker(), q, (.12 if b % 2 else .2) * g * (1.4 if 6 < q < 10.3 else 1), .4)
    b += 1
for k in range(16): put(mu, marimba(67 + (0, 2, 4, 5, 7, 9, 11, 12)[k % 8] + 12 * (k // 8)), 17.85 + k * .05, .3, (k / 16 - .5) * .8)   # jackpot glissando
put(mu, pad((55, 59, 62, 67), 1.8), 17.85, .08, 0); put(mu, pad((55, 59, 62, 66), 2.4), 19.9, .05, 0)
put(mu, pad((50, 54, 57, 60), .9), 3.0, .05, 0); put(mu, pad((55, 59, 62, 67, 71), 1.2), 23.8, .1, 0)
# ---- mix
ir = np.stack([flt(rng.normal(0, 1, int(1.2 * SR)), 3800, 'low') * np.exp(-tt(1.2) * 5) for _ in range(2)], 1); ir /= np.sqrt((ir ** 2).sum(0)); dry = fx + vo; wet = np.stack([fftconvolve(dry[:, c], ir[:, c])[:len(dry)] for c in range(2)], 1)
e = np.abs(dry).max(1); e = sosfilt(butter(1, 4, 'low', fs=SR, output='sos'), e); mu *= (1 / (1 + 5 * np.clip(e, 0, None)))[:, None]
m = (dry + .14 * wet + .30 * mu)[:n]; m = np.stack([flt(m[:, c], 35, 'high') for c in range(2)], 1); m = np.tanh(m / np.abs(m).max() * 1.6); m /= np.abs(m).max() / .89; m[-int(.12 * SR):] *= np.linspace(1, 0, int(.12 * SR))[:, None]
with wave.open('out/ink_claw_raw.wav', 'wb') as f: f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes((m * 32767).astype(np.int16).tobytes())
for nm, bus in (('fx', fx), ('voice', vo), ('music', mu * .3)): print(nm, 'rms dB', round(20 * np.log10(np.sqrt((bus ** 2).mean())), 1), 'peak', round(np.abs(bus).max(), 2))
