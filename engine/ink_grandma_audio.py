"""Sound for ink_grandma: CC0 foley (Kenney) + mumble voices + an original 'panic polka' (2/4, 172 BPM, D minor:
tuba-ish oom-pah bass + off-beat reed chords + a reedy clarinet lead + woodblock). It sprints while the family
hides everything, tiptoes after the CLICK, turns into a sweet D-major music box when Grandma comes in, freezes on
the creak, bursts with the closet, and plods out deadpan on '...runs in the family.'"""
import numpy as np
src = open('ink_whisper_audio.py').read().replace('import ink_whisper as V', 'import ink_grandma as V').split('# ---- room:')[0]
exec(src)                                                  # same tools: put, at, ken, voice, whoom, bell
at = lambda x, t: max(-.9, min(.9, (x - V.spline(min(t, T), V.CAMX)) / 620))
def thud(t0, f, g, pan=0, d=.6): y = tt(d); put(fx, np.sin(2 * np.pi * (f * y + 4 * (1 - np.exp(-14 * y)))) * np.exp(-y * 8), t0, g, pan)
def swish(t0, d, g, lo=500, hi=3000, pan=0): q = tt(d); y = flt(rng.normal(0, 1, len(q)), (lo, hi), 'band') * np.sin(np.pi * q / d) ** 2; put(fx, y / np.abs(y).max(), t0, g, pan)
def steps(t0, t1, gap, x0, x1, g):
    s = t0; k = 0
    while s < t1: x = x0 + (x1 - x0) * (s - t0) / (t1 - t0); put(fx, ken(f'footstep0{k % 10}', 1.1), s, g, at(x, s)); s += gap; k += 1
def rumble(t0, t1, g, xf):
    s = t0
    while s < t1: q = tt(.12); y = flt(rng.normal(0, 1, len(q)), (90, 500), 'band') * np.sin(np.pi * q / .12); put(fx, y / np.abs(y).max(), s, g, at(xf(s), s)); s += .1
GRAN = 205
# ---- room tone + clock
q = tt(T); h = flt(rng.normal(0, 1, len(q)), (150, 600), 'band') * (1 + .3 * np.sin(2 * np.pi * .13 * q)); put(fx, h / np.abs(h).max(), 0, .025)
for k in range(8): put(fx, ken('click1', 1.6), .2 + k * .5, .03, at(1040, .2 + k * .5))
# ---- Mom: GRANDMA'S COMING!!
voice(.05, [('a', 0, .14, 1.4), ('a', .17, .14, 1.45), ('a', .36, .18, 1.5), ('o', .6, .16, 1.6), ('i', .8, .16, 1.65), ('i', 1.0, .4, 1.8)], 255, .62, 900); whoom(.1, .9, 900, 300, .12)
thud(.05, 80, .15, at(560, .1), .3)                                                        # Dad jumps
voice(1.88, [('a', 0, .14, 1.0), ('o', .2, .14, 1.0), ('i', .4, .3, .9)], 118, .5, 560, size=.88)
put(fx, ken('cloth1', 1.0), 2.35, .25, at(450, 2.4)); put(fx, ken('cloth3', .9), 2.5, .2, at(500, 2.5))
steps(1.75, 3.0, .2, 900, 300, .22)
# ---- Dad runs, stuffs, SLAM
steps(2.9, 4.25, .17, 560, 1640, .32)
put(fx, ken('doorOpen_1', 1.1), 4.2, .4, at(1720, 4.2)); for_ = [put(fx, ken('cloth' + str(1 + k % 4), 1.0 + .1 * k), 4.38 + .07 * k, .22, at(1720, 4.4)) for k in range(5)]
put(fx, ken('doorClose_2', .95), 4.85, .7, at(1720, 4.9)); thud(4.88, 70, .45, at(1720, 4.9), .5)
voice(5.02, [('a', 0, .16, 1.2), ('o', .2, .35, 1.3)], 118, .5, 1640, size=.88)
steps(5.7, 6.1, .2, 1640, 1890, .25)
# ---- the kid's throws
for i, (r, a) in enumerate(zip(V.R_, V.ARR)):
    put(fx, ken('cloth2', 1.4), r - .4, .1, at(1150, r)); swish(r, .4, .2, 800, 4000, at(1400, r + .2))
    put(fx, ken('doorOpen_2', 1.4), a - .2, .2, at(1720, a)); put(fx, ken(('bookPlace1', 'cloth4', 'metalPot2', 'bookPlace3')[i], 1.0), a, .3, at(1720, a)); put(fx, ken('doorClose_1', 1.3), a + .2, .3, at(1720, a))
voice(6.57, [('o', 0, .18, 1.5), ('o', .22, .4, 1.75)], 340, .55, 1150, size=1.18)
voice(8.97, [('i', 0, .12, 1.5), ('i', .15, .14, 1.55), ('o', .32, .14, 1.6), ('i', .5, .14, 1.7), ('a', .68, .35, 1.9)], 340, .6, 1150, size=1.18)
for k in range(3): thud(8.95 + .5 * k, 120, .12, at(1150, 9), .25)
# ---- Mom + vacuum, PUUUSH, CLICK
rumble(8.8, 10.5, .14, lambda s: V.vac_x(s)); steps(8.8, 10.5, .14, 180, 1690, .3); steps(9.9, 10.5, .15, 1150, 1580, .25)
voice(10.02, [('e', 0, .14, 1.5), ('a', .18, .18, 1.6), ('u', .42, .35, 1.75)], 255, .6, V.lin(10.2, V.MXK))
put(fx, ken('doorOpen_1', 1.2), 10.25, .4, at(1720, 10.3)); put(fx, ken('metalPot1', .8), 10.7, .5, at(1720, 10.7)); thud(10.72, 90, .3, at(1720, 10.7), .4)
for k in range(5): put(fx, ken('creak' + str(1 + k % 3), .8 + .1 * k), 10.95 + .18 * k, .3, at(1720, 11.2))
voice(10.92, [('u', 0, .9, 1.4)], 118, .45, 1800, size=.88); voice(10.95, [('u', 0, .85, 1.5)], 255, .4, 1690); voice(11.0, [('u', 0, .8, 1.6)], 340, .38, 1580, size=1.18)
put(fx, ken('metalLatch', 1.0), 11.88, .5, at(1720, 11.9)); put(fx, ken('metalClick', 1.0), 11.95, .3, at(1720, 11.95))
steps(12.0, 12.9, .22, 1700, 1450, .2)
voice(12.47, [('e', 0, .14, 1.0), ('e', .2, .14, 1.05), ('e', .4, .2, .95)], 255, .5, 1420, whisper=True)
for k in range(4): put(fx, ken('creak1', .7 + .08 * k), 13.9 + 1.1 * k, .1 + .03 * k, at(1720, 14 + k))   # the door strains
# ---- DING DONG, Grandma
bell(V.DING, 784, .35, at(2200, V.DING), 1.4); bell(V.DING + .38, 622, .35, at(2200, V.DING), 1.8)
put(fx, ken('doorOpen_2', .9), 13.3, .45, at(2110, 13.4)); swish(13.35, 1.0, .12, 300, 2000, at(2110, 13.5))
steps(13.5, 14.0, .25, 2110, 2100, .18); put(fx, ken('doorClose_3', 1.0), 14.6, .4, at(2110, 14.6))
voice(13.97, [('e', 0, .14, 1.3), ('o', .16, .2, 1.5), ('a', .44, .14, 1.4), ('i', .62, .3, 1.6)], GRAN, .5, 2100, size=1.02)
steps(14.95, 15.85, .3, 2100, 1900, .18)
voice(15.02, [('a', 0, .14, 1.2), ('a', .2, .14, 1.2), ('i', .38, .14, 1.25), ('o', .58, .3, 1.4)], GRAN, .45, 1950, size=1.02)
voice(16.12, [('o', 0, .7, 1.9)], 118, .5, 1550, size=.88); voice(16.12, [('o', 0, .7, 1.9)], 255, .45, 1420); voice(16.14, [('o', 0, .68, 1.9)], 340, .45, 1300, size=1.18); whoom(16.1, .8, 1450, 300, .14)
put(fx, ken('cloth3', 1.0), 16.95, .3, at(1800, 17.0)); put(fx, ken('metalClick', 1.2), 17.05, .15, at(1800, 17.05))
for k, (x, f0) in enumerate(((1300, 340), (1420, 255), (1550, 118))): voice(17.32 + .05 * k, [('e', 0, .45, 1.0)], f0, .3, x, whisper=True)
put(fx, ken('creak3', .55), 18.0, .55, at(1720, 18.0))
# ---- BURST
put(fx, ken('doorOpen_1', .8), V.BURST, .7, at(1720, V.BURST)); thud(V.BURST, 50, .9, at(1650, V.BURST), 1.0); whoom(V.BURST, 1.3, 1720, -400, .3)
for k in range(18): put(fx, ken(('cloth1', 'cloth2', 'cloth3', 'cloth4', 'bookPlace2', 'dropLeather')[k % 6], .8 + .05 * (k % 5)), V.BURST + .04 + .05 * k, .25, at(1720 - 25 * k, V.BURST + .05 * k))
put(fx, ken('metalPot3', .8), V.BURST + .8, .45, at(1660, 19.1)); thud(V.BURST + .8, 100, .3, at(1660, 19.1), .4)
for k, tb in enumerate((18.8, 19.2, 19.55, 19.8, 20.0)): thud(tb, 160, .25 * (.8 ** k), at(1150, tb), .25)                  # the ball
voice(V.BURST + .5, [('e', 0, .5, 1.0)], 700, .18, 1720)                                                                    # the cat
voice(19.62, [('o', 0, .2, 1.1), ('a', .3, .4, 1.3)], GRAN, .42, 1900, size=1.02)
voice(20.62, [('a', 0, .14, 1.3), ('i', .2, .14, 1.4), ('e', .44, .14, 1.35), ('o', .6, .14, 1.4), ('e', .76, .3, 1.6)], GRAN, .45, 1900, size=1.02)
put(fx, ken('handleSmallLeather', 1.0), 21.4, .3, at(1880, 21.4)); put(fx, ken('beltHandle1', 1.0), V.JUNK - .05, .3, at(1850, V.JUNK))
for k in range(14): put(fx, ken(('cloth2', 'metalPot2', 'cloth4', 'dropLeather', 'chipsCollide1', 'cloth1', 'metalClick')[k % 7], .9 + .06 * (k % 4)), V.JUNK + .2 + .045 * k, .2, at(1830 + 10 * k, 21.9))
thud(V.JUNK + .15, 70, .4, at(1850, 21.9), .5)
put(fx, ken('cardShuffle', 1.3), 22.4, .18, at(1880, 22.4)); put(fx, ken('cardOpenPackage2', 1.2), 22.9, .15, at(1880, 22.9))      # candy wrapper
voice(22.85, [('a', 0, .14, .95), ('a', .2, .14, .92), ('i', .45, .14, .9), ('e', .65, .14, .92), ('a', .9, .14, .88), ('i', 1.1, .4, .8)], 340, .38, 1300, size=1.18)
# ---- music: 'panic polka', D minor -> D major for Grandma, 2/4 at 172 BPM, never stops
BPM = 172; B = 60 / BPM; hz = lambda m: 440 * 2 ** ((m - 69) / 12)
def tuba(m, d=.25): q = tt(d); ph = hz(m) * q; y = flt(2 * (ph % 1) - 1, 700, 'low') + .6 * np.sin(2 * np.pi * ph); return y * np.minimum(1, q / .01) * np.exp(-q * 7)
def reed(ms, d=.12): q = tt(d); y = sum(flt(np.sign(np.sin(2 * np.pi * hz(m) * q)), 2200, 'low') for m in ms); return y * np.minimum(1, q / .008) * np.minimum(1, (d - q) / .03)
def clar(m, d=.2): q = tt(d); p = 2 * np.pi * hz(m) * q * (1 + .004 * np.sin(2 * np.pi * 5.5 * q)); y = np.sin(p) + .45 * np.sin(3 * p) + .2 * np.sin(5 * p); return flt(y, 3000, 'low') * np.minimum(1, q / .02) * np.minimum(1, (d - q) / .04)
def box_(m, d=.7): q = tt(d); p = 2 * np.pi * hz(m) * q; return (np.sin(p) + .3 * np.sin(4.1 * p) * np.exp(-q * 25)) * np.minimum(1, q / .002) * np.exp(-q * 5)
def block(d=.05): q = tt(d); return np.sin(2 * np.pi * 1300 * q) * np.exp(-q * 90)
BAS_MIN = [38, 45, 38, 45, 43, 38, 45, 38]; CH_MIN = [(62, 65, 69), (61, 64, 67), (62, 65, 69), (61, 64, 69), (62, 67, 70), (62, 65, 69), (61, 64, 67), (62, 65, 69)]
MEL_MIN = [[74, 76, 77, 76], [73, 0, 76, 73], [74, 77, 81, 77], [76, 0, 73, 0], [79, 77, 76, 74], [77, 76, 74, 0], [76, 73, 69, 73], [74, 0, 0, 0]]
BAS_MAJ = [38, 45, 43, 45]; CH_MAJ = [(62, 66, 69), (61, 64, 69), (62, 67, 71), (61, 64, 69)]; MEL_MAJ = [[78, 0, 81, 0], [76, 0, 73, 0], [74, 0, 79, 78], [76, 0, 0, 0]]
LEV = [(0, .9), (1.7, .8), (2.9, 1.0), (4.85, 1.05), (4.95, .5), (5.7, .7), (8.9, .9), (9.8, 1.05), (11.9, 1.0), (11.95, .22), (13.05, .22), (13.1, .5), (16.05, .5), (16.1, .9), (16.9, .4),
       (17.9, .3), (18.0, .0), (V.BURST - .02, .0), (V.BURST, 1.2), (19.5, .9), (19.55, .3), (21.6, .35), (21.7, 1.0), (22.6, .6), (22.75, .3), (T, .3)]
sweet = lambda q: 13.1 <= q < 18.0
b = 0
while b * B < T - .05:
    q = b * B; g = V.key(q, LEV); bar = (b // 4) % 8; bt = b % 4; half = b % 2
    if g < .02: b += 1; continue
    if sweet(q):
        br = (b // 4) % 4
        if half == 0: put(mu, tuba(BAS_MAJ[br] + (7 if bt == 2 else 0), .3), q, .5 * g, -.1)
        m_ = MEL_MAJ[br][bt]
        if m_: put(mu, box_(m_ + 12, .8), q, .25 * g, .25)
        if half: put(mu, reed(CH_MAJ[br], .1), q, .03 * g, .15)
    else:
        if half == 0: put(mu, tuba(BAS_MIN[bar] + (7 if bt == 2 else 0)), q, .6 * g, -.1)
        if half and g > .25: put(mu, reed(CH_MIN[bar]), q, .05 * g, .15)
        m_ = MEL_MIN[bar][bt]
        if m_ and g > .45: put(mu, clar(m_, B * .9), q, .2 * g, .25)
        if g > .7: put(mu, block(), q + B / 2, .12 * g, .35)
        if 11.95 < q < 13.1 and half == 0: put(mu, box_(74 + (b // 2) % 3 * 3, .3), q + B / 2, .08, .3)     # tiptoe
    b += 1
for k in range(6): put(mu, clar(62 + (0, 3, 7, 10, 12, 15)[k], .15), V.BURST + k * .06, .18, (k / 6 - .5) * .8)
put(mu, box_(81, 1.2), V.DING + .1, .15, .2); put(mu, box_(74, 1.6), T - 1.6, .1, 0); put(mu, tuba(38, 1.0), T - 1.0, .4, 0)
# ---- mix
ir = np.stack([flt(rng.normal(0, 1, int(1.0 * SR)), 3500, 'low') * np.exp(-tt(1.0) * 5) for _ in range(2)], 1); ir /= np.sqrt((ir ** 2).sum(0)); dry = fx + vo; wet = np.stack([fftconvolve(dry[:, c], ir[:, c])[:len(dry)] for c in range(2)], 1)
e = np.abs(dry).max(1); e = sosfilt(butter(1, 4, 'low', fs=SR, output='sos'), e); mu *= (1 / (1 + 5 * np.clip(e, 0, None)))[:, None]
m = (dry + .12 * wet + .9 * mu)[:n]; m = np.stack([flt(m[:, c], 35, 'high') for c in range(2)], 1); m = np.tanh(m / np.abs(m).max() * 1.6); m /= np.abs(m).max() / .89; m[-int(.12 * SR):] *= np.linspace(1, 0, int(.12 * SR))[:, None]
with wave.open('out/ink_grandma_raw.wav', 'wb') as f: f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes((m * 32767).astype(np.int16).tobytes())
for nm, bus in (('fx', fx), ('voice', vo), ('music', mu * .5)): print(nm, 'rms dB', round(20 * np.log10(np.sqrt((bus ** 2).mean())), 1), 'peak', round(np.abs(bus).max(), 2))
