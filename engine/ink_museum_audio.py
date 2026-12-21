"""Sound for ink_museum: object sounds only (no voices, no music - like the final revolving_door mix).
CC0 foley (Kenney) for steps, vase, bones (chips / wooden pieces), sign + soft synths for whooshes, tinks and the skull.
voice() is still called: it is muted in the mix and only writes the syllable times for the lip-sync."""
import numpy as np
src = open('ink_whisper_audio.py').read().replace('import ink_whisper as V', 'import ink_museum as V').split('# ---- room:')[0]
exec(src); exec(open('ink_voice.py').read())
at = lambda x, t: max(-.9, min(.9, (x - V.spline(min(t, T), V.CAMX)) / 620))
def K_(name, rate=1.0, lp=2500): return flt(ken(name, rate), lp, 'low')
def thud(t0, f, g, pan=0, d=.6): y = tt(d); put(fx, np.sin(2 * np.pi * (f * y + 4 * (1 - np.exp(-14 * y)))) * np.exp(-y * 8), t0, g, pan)
def swish(t0, d, g, lo=300, hi=1500, pan=0): q = tt(d); y = flt(rng.normal(0, 1, len(q)), (lo, hi), 'band') * np.sin(np.pi * q / d) ** 2; put(fx, y / np.abs(y).max(), t0, g, pan)
def clink(t0, g, x, f=900, d=.6): bell(t0, f, g, at(x, t0), d)
def bone(t0, f, g, x, d=.22): q = tt(d); put(fx, (np.sin(2 * np.pi * f * q) + .5 * np.sin(2 * np.pi * 2.7 * f * q) * np.exp(-q * 40)) * np.exp(-q * 26) * np.minimum(1, q / .002), t0, g, at(x, t0))    # hollow wooden knock
def steps(t0, t1, gap, x0, x1, g, r=1.0):
    s = t0; k = 0
    while s < t1: x = x0 + (x1 - x0) * (s - t0) / max(.01, t1 - t0); put(fx, K_(f'footstep0{k % 10}', r), s, g, at(x, s)); s += gap; k += 1
DAD, KID, GRD = 118, 340, 140; sx = lambda t: V.son_x(t); dx = lambda t: V.dad_x(t)
# ---- room: a big quiet hall
q = tt(T); h = flt(rng.normal(0, 1, len(q)), (120, 500), 'band'); put(fx, h / np.abs(h).max() * (.7 + .3 * np.sin(q * .7)), 0, .03)
# ---- lips (muted)
voice(.02, [('o', 0, .25, 1.3), ('a', .34, .6, 1.4)], DAD, .4, 900); voice(1.45, [('e', 0, .2, 1), ('i', .26, .2, 1), ('i', .52, .3, .9)], DAD, .3, 900); voice(4.05, [('a', 0, .28, 1)], KID, .3, 905); voice(4.48, [('a', 0, .42, 1.3)], KID, .3, 905)
voice(6.92, [('o', 0, .25, 1.2), ('i', .32, .4, 1.3)], DAD, .4, 1322); voice(8.02, [('u', 0, .16, 1), ('a', .24, .24, 1.1), ('i', .56, .3, .9)], KID, .3, 905); voice(9.8, [('a', 0, .2, 1), ('a', .3, .3, .9)], DAD, .3, 1312)
voice(11.77, [('o', 0, .75, 1.2)], KID, .3, 1235); voice(12.78, [('i', 0, .22, 1.1), ('i', .36, .36, 1)], DAD, .3, 1392); voice(20.52, [('a', 0, .14, 1), ('i', .2, .16, 1), ('a', .44, .24, 1), ('e', .78, .14, 1), ('i', .98, .14, 1), ('i', 1.18, .22, .9)], KID, .3, 2060)
voice(23.0, [('o', 0, .16, 1), ('a', .24, .26, .9)], GRD, .3, V.GX); voice(23.67, [('o', 0, .28, 1.1)], KID, .3, 2060); voice(24.18, [('a', 0, .3, 1.1)], KID, .3, 2000); voice(24.68, [('e', 0, .1, 1), ('i', .14, .1, 1), ('i', .28, .22, .9)], KID, .3, 1905); voice(V.LAST + .2, [('a', 0, .7, 1.5)], KID, .4, 1905)
# ---- the big vase: Dad stamps, the vase hums
thud(.03, 80, .7, at(900, 0), .5); put(fx, K_('dropLeather', .8, 1800), .03, .35, at(900, 0)); swish(.0, .4, .16, 250, 1000)
swish(.3, .28, .2, 400, 1400, -.3); thud(.66, 120, .4, at(470, .6), .25); bell(.35, 262, .12, 0, 1.2); put(fx, K_('cloth1', 1.1), 1.72, .24, at(470, 1.7))
steps(2.65, 3.3, .3, 900, 1040, .32, .75); steps(2.72, 3.9, .26, 470, 905, .26, 1.35)
# ---- the sneeze that never happened
swish(4.05, .32, .1, 300, 1100, -.2); swish(4.45, .48, .2, 350, 1500, -.2); put(fx, K_('cloth3', .9), 4.9, .4, at(930, 4.9)); thud(4.95, 150, .4, at(930, 4.95), .2); swish(4.97, .22, .22, 200, 800, -.2); swish(5.36, .4, .1, 250, 900, .1)
# ---- bonk, wobble, catch
steps(5.3, 5.7, .3, 1040, 1080, .2, .75); thud(V.BUMP, 130, .5, at(1130, V.BUMP), .3); bell(V.BUMP, 392, .14, .2, .8)
for k, s in enumerate((5.98, 6.2, 6.41)): put(fx, K_('chipLay1', .7 + .04 * k, 1800), s, .26 + .07 * k, at(1180, s)); bone(s, 420 + 30 * k, .2, 1180)
swish(V.TIP, .45, .35, 300, 1400, at(1250, 6.7)); thud(V.GOT, 85, .6, at(1322, V.GOT), .4); put(fx, K_('dropLeather', .9, 2000), V.GOT, .5, at(1322, V.GOT)); bell(V.GOT + .02, 440, .1, .2, 1.0)
put(fx, K_('creak2', .8, 1400), 9.25, .14, at(1300, 9.3)); swish(9.3, .45, .12, 300, 1100, .1); put(fx, K_('bookPlace1', .9, 2000), V.BACK, .5, at(1180, 9.8)); bell(V.BACK, 494, .1, .1, .8)
for k in range(3): bone(V.BACK + .2 + .2 * k, 460, .14 - .04 * k, 1180)
steps(10.52, 11.2, .3, 1312, 1392, .3, .75); steps(10.6, 11.6, .26, 905, 1235, .24, 1.35)
# ---- WOAH: the hall opens up, a pigeon, Dad leans
for k, f in enumerate((147, 220, 294)): bell(11.6 + .02 * k, f, .16 - .03 * k, .1, 2.4)
swish(11.2, 1.0, .14, 150, 700)
put(fx, K_('cloth2', .8, 1600), V.LEAN - .3, .22, at(1440, 13.3)); put(fx, K_('creak1', .7, 1500), V.LEAN, .34, at(1480, V.LEAN)); put(fx, K_('creak3', .65, 1300), V.LEAN + .35, .2, at(1600, 13.9))
# ---- one little bone, all the way to the guard's shoe
clink(V.TINK, .16, 1480, 1040, .9); bone(V.TINK, 700, .3, 1480); g0 = V.TINK + .42
for k in range(9):
    s = g0 + (0, .27, .5, .68, .84, .97, 1.06, 1.12, 1.16)[k] * .92; x = 1530 + (V.GX - 1592) * (1 - (1 - min(1, (s - g0) / (V.TOK - g0))) ** 1.35); bone(s, 560 + 14 * (k % 3), .34 - .02 * k, x)
q0 = V.TOK - g0; q = tt(q0); y = flt(rng.normal(0, 1, len(q)), (250, 900), 'band') * np.sin(np.pi * q / q0) ** .8; put(fx, y / np.abs(y).max(), g0, .1, 0); bone(V.TOK, 420, .5, V.GX - 62, .3); thud(V.TOK, 140, .25, at(V.GX - 62, V.TOK), .2)
# ---- the collapse: a rattle that grows, then every bone lands where it falls in the picture
for k in range(9): s = 16.72 + .075 * k; bone(s, 380 + 40 * (k % 3), .08 + .02 * k, 1550 + 50 * k)
put(fx, K_('creak2', .55, 1200), 16.75, .4, -.1)
import math
for b in sorted(V.BONES, key=lambda b: b['t0']):
    if b['t0'] > 25: continue
    s = b['t0'] + math.sqrt(2 * max(12, b['ty'] - b['y']) / V.G); L = b.get('L', 60); f = 620 - 1.2 * min(260, L); r = np.random.default_rng(b['sd']); bone(s, f * r.uniform(.88, 1.12), .2 + L / 900, b['tx'], .26)
    if b['k'] in ('bone', 'pelvis'): thud(s, 90 + 40 * r.random(), .24, at(b['tx'], s), .3)
    if b['sd'] % 4 == 0: put(fx, K_(('chipsCollide1', 'chipsStack2', 'dieThrow1', 'chipsCollide3')[b['sd'] // 4 % 4], .55, 1700), s, .28, at(b['tx'], s))
swish(V.WAVE + .2, 2.4, .26, 120, 600); steps(V.WAVE + .3, V.CLONK - .4, .24, 1440, 2285, .34, .72)
swish(V.WAVE + .5, .6, .14, 300, 1000, .3); swish(18.5, .6, .08, 300, 1000, .3)                        # pigeon takes off
swish(V.CLONK - .52, .5, .3, 250, 1000, .1); thud(V.CLONK, 72, .95, at(2285, V.CLONK), .6); bone(V.CLONK, 240, .8, 2285, .5); bone(V.CLONK, 361, .5, 2285, .5); bell(V.CLONK, 294, .22, 0, 1.4); bone(V.CLONK + .3, 330, .2, 2400); thud(V.CLONK - .12, 100, .35, at(2400, 19.6), .3)
for k in range(3): bone(20.02 + .19 * k, 520 - 30 * k, .13 - .035 * k, 1900)
steps(18.2, 20.1, .3, 1235, 2060, .2, 1.35); swish(21.2, .45, .1, 300, 1000, .1); bone(21.62, 620, .16, 2250, .12)
# ---- the sign
put(fx, K_('creak1', .9, 1700), V.FLIP - .12, .3, at(V.SX, V.FLIP)); swish(V.FLIP, .42, .24, 300, 1300, at(V.SX, V.FLIP)); put(fx, K_('bookClose', .8, 2000), V.FLIP + .42, .6, at(V.SX, V.FLIP)); thud(V.FLIP + .43, 120, .35, at(V.SX, V.FLIP), .25)
for s in (23.7, 24.2, 24.7): thud(s, 160, .12, at(2000, s), .15)
put(fx, K_('cloth4', .9, 1600), 23.7, .2, at(2285, 23.7)); steps(23.95, 24.95, .3, 2285, 2200, .28, .75); steps(24.02, 25.0, .26, 2060, 1905, .24, 1.35)
# ---- and one more
clink(V.LAST, .17, 2068, 1040, .9); bone(V.LAST, 700, .32, 2068); s = V.LAST + math.sqrt(2 * 650 / V.G); bone(s, 480, .5, 2030, .3); thud(s, 140, .3, at(2030, 26), .2)
# ---- mix
ir = np.stack([flt(rng.normal(0, 1, int(1.6 * SR)), 2600, 'low') * np.exp(-tt(1.6) * 3.4) for _ in range(2)], 1); ir /= np.sqrt((ir ** 2).sum(0)); vo[:] = 0; dry = fx
wet = np.stack([fftconvolve(dry[:, c], ir[:, c])[:len(dry)] for c in range(2)], 1); m = (dry + .22 * wet)[:n]; m = np.stack([flt(flt(m[:, c], 35, 'high'), 7000, 'low', 1) for c in range(2)], 1); m = np.tanh(m / np.abs(m).max() * 1.1); m /= np.abs(m).max() / .89; m[-int(.12 * SR):] *= np.linspace(1, 0, int(.12 * SR))[:, None]
with wave.open('out/ink_museum_raw.wav', 'wb') as f: f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes((m * 32767).astype(np.int16).tobytes())
dump_lips('ink_museum'); S = np.abs(np.fft.rfft(m[:, 0])) ** 2; fr = np.fft.rfftfreq(n, 1 / SR); print('2-5 kHz share', round(100 * S[(fr > 2000) & (fr < 5000)].sum() / S.sum(), 2), '%')
print('rms per 1.6 s', [round(20 * np.log10(np.sqrt((m[int(a * SR):int((a + 1.6) * SR)] ** 2).mean()) + 1e-9)) for a in np.arange(0, 25, 1.6)])
