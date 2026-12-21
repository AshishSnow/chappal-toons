"""Sound for ink_kidstable: object sounds only (Ashish, 21 Dec 2026: no voices, no music - like the final revolving_door mix).
CC0 foley (Kenney) for steps, chairs, plates, cloth + soft synths for the spoon twang, splats, chandelier and the clock.
voice() is still called: it is muted in the mix and only writes the syllable times for the lip-sync."""
import numpy as np
src = open('ink_whisper_audio.py').read().replace('import ink_whisper as V', 'import ink_kidstable as V').split('# ---- room:')[0]
exec(src); exec(open('ink_voice.py').read())
at = lambda x, t: max(-.9, min(.9, (x - V.spline(min(t, T), V.CAMX)) / 620))
def K_(name, rate=1.0, lp=2500): return flt(ken(name, rate), lp, 'low')
def thud(t0, f, g, pan=0, d=.6): y = tt(d); put(fx, np.sin(2 * np.pi * (f * y + 4 * (1 - np.exp(-14 * y)))) * np.exp(-y * 8), t0, g, pan)
def swish(t0, d, g, lo=300, hi=1500, pan=0): q = tt(d); y = flt(rng.normal(0, 1, len(q)), (lo, hi), 'band') * np.sin(np.pi * q / d) ** 2; put(fx, y / np.abs(y).max(), t0, g, pan)
def fly(t0, d, g, x0, x1):
    """a soft whoosh that travels with the thing in the air"""
    q = tt(d); y = flt(rng.normal(0, 1, len(q)), (300, 1300), 'band') * np.sin(np.pi * q / d) ** 1.3; y /= np.abs(y).max(); p = np.clip([at(x0 + (x1 - x0) * u, t0 + u * d) for u in np.linspace(0, 1, 20)], -.5, .5); a = (np.interp(q, np.linspace(0, d, 20), p) + 1) * np.pi / 4; i = int(t0 * SR); fx[i:i + len(q), 0] += y * g * np.cos(a); fx[i:i + len(q), 1] += y * g * np.sin(a)
def twang(t0, g, x, f=170, d=.55): q = tt(d); y = (np.sin(2 * np.pi * np.cumsum(f * (1 + .5 * np.exp(-q * 16) + .05 * np.sin(2 * np.pi * 17 * q))) / SR) + .35 * np.sin(4 * np.pi * f * q)) * np.exp(-q * 6) * np.minimum(1, q / .006); put(fx, y, t0, g, at(x, t0))
def splat(t0, g, x, f=700): q = tt(.4); y = flt(rng.normal(0, 1, len(q)), (180, f * 2), 'band') * np.minimum(1, q / .006) * np.exp(-q * 13) * (1 + .5 * np.sin(2 * np.pi * 23 * q)); put(fx, y / np.abs(y).max(), t0, g, at(x, t0)); thud(t0, 95, g * .7, at(x, t0), .3)
def boing(t0, g, x): q = tt(.3); put(fx, np.sin(2 * np.pi * np.cumsum(230 + 260 * q / .3) / SR) * np.sin(np.pi * q / .3) ** .7 * np.minimum(1, q / .01), t0, g, at(x, t0))
def clink(t0, g, x, f=900, d=.6): bell(t0, f, g, at(x, t0), d)
def steps(t0, t1, gap, x0, x1, g, r=1.0):
    s = t0; k = 0
    while s < t1: x = x0 + (x1 - x0) * (s - t0) / max(.01, t1 - t0); put(fx, K_(f'footstep0{k % 10}', r), s, g, at(x, s)); s += gap; k += 1
def tick(t0, g, hi): put(fx, K_('switch7' if hi else 'switch9', .7, 1800), t0, g, .2)
MOM, DAD, KID, GRN = 255, 118, 340, 220
# ---- room: wind outside, fire-warm hush inside
q = tt(T); h = flt(rng.normal(0, 1, len(q)), (180, 700), 'band'); put(fx, h / np.abs(h).max() * (.7 + .3 * np.sin(q * .8)), 0, .028)
# ---- lips (muted)
voice(.05, [('a', 0, .2, 1.1), ('o', .26, .3, 1.35), ('i', .62, .32, 1.4)], KID, .4, 550); voice(2.97, [('i', 0, .85, 1.3)], KID, .4, 1392); voice(3.95, [('a', 0, .5, .9)], DAD, .4, 1775); voice(4.76, [('e', 0, .7, 1.5)], KID, .4, 1500)
voice(6.32, [('o', 0, .25, 1), ('a', .4, .16, 1), ('i', .62, .3, .9)], GRN, .3, 2155); voice(7.47, [('o', 0, .18, 1), ('e', .24, .2, 1), ('e', .56, .4, .85)], DAD, .3, 1775); voice(8.72, [('a', 0, .16, 1), ('a', .3, .2, 1.1), ('i', .56, .3, .95)], MOM, .3, 1965); voice(9.82, [('i', 0, .16, .9), ('i', .24, .24, 1), ('i', .56, .28, .85)], KID, .3, 1580)
voice(12.02, [('e', 0, .5, 1.5)], DAD, .4, 1775); voice(14.97, [('i', 0, .13, 1), ('a', .18, .14, 1), ('i', .4, .12, 1), ('a', .55, .12, 1), ('i', .7, .3, .9)], DAD, .3, 870)
voice(17.9, [('o', 0, .2, 1), ('i', .34, .12, 1), ('a', .5, .24, .9)], GRN, .3, 2155); voice(19.76, [('u', 0, .4, 1.3), ('a', .5, .7, 1.4)], MOM, .4, 1900)
voice(23.47, [('e', 0, .16, .9), ('o', .2, .3, 1.1)], KID, .2, 1580); voice(V.POT + .12, [('a', 0, .14, 1.1), ('a', .18, .14, 1.2), ('a', .36, .1, 1.1), ('i', .5, .42, 1.4)], KID, .4, 1580)
# ---- opening: fists on the table, spoon, boink, sploosh
for k in range(3): thud(.06 + .28 * k, 105, .4, at(550, .1), .25); put(fx, K_('chipsCollide1', .7, 2000), .07 + .28 * k, .16, at(450, .1))
thud(V.W1, 120, .45, at(740, V.W1), .25); twang(V.W1 + .01, .42, 650); boing(V.W1 + .22, .34, 555); fly(V.W1 + .25, 1.0, .2, 555, 1737)
steps(1.95, 3.0, .24, 900, 1392, .28, 1.35); splat(V.GRAVY, .55, 1740, 500); clink(V.GRAVY + .02, .05, 1740, 820)
for k in range(3): put(fx, K_('cloth' + str(1 + k), 1.2), 3.0 + .28 * k, .16, at(1392, 3.1))
for k in range(2): thud(4.2 + .34 * k, 130, .16, at(1392, 4.2), .2)
fly(V.JMP, .5, .16, 1392, 1580); thud(V.JMP + .5, 85, .45, at(1580, 5.3), .4); put(fx, K_('creak1', .9, 1800), V.JMP + .52, .22, at(1580, 5.3))
for k in range(3): put(fx, K_(f'bookPlace{k + 1}', .85 + .08 * k), 5.66 + .3 * k, .42, at(1580, 5.8)); thud(5.66 + .3 * k, 110 + 18 * k, .2, at(1580, 5.8), .2)
# ---- the grown-up table: a very slow clock, one fork
for k in range(8): tick(6.6 + .55 * k, .12 + .018 * k, k % 2)
for s_, x in ((6.95, 2155), (8.15, 1775), (9.35, 1965)): clink(s_, .035, x, 980, .5); put(fx, K_('chipLay1', .8, 1800), s_, .08, at(x, s_))
thud(9.85, 90, .14, at(1580, 9.9), .25)
# ---- laughing next door = drumming spoons; BONK
for k in range(5): thud(10.75 + .15 * k, 150 + 25 * (k % 2), .15, -.8, .18); put(fx, K_('chipsCollide2', .8, 1500), 10.76 + .15 * k, .08, -.8)
twang(V.BOP - .8, .14, 1150); fly(V.BOP - .7, .7, .2, 900, 1762); boing(V.BOP, .38, 1775); thud(V.BOP, 140, .4, at(1775, V.BOP), .25); put(fx, K_('cardPlace1', .7, 1800), V.BOP + .55, .25, at(1900, 12.2))
put(fx, K_('creak2', .8, 1500), V.UP - .02, .35, at(1775, V.UP)); thud(V.UP + .03, 70, .6, at(1775, V.UP), .5); clink(V.UP + .05, .04, 1700, 760)
steps(12.6, V.ARR, .22, 1740, 880, .42, .72); thud(V.ARR + .03, 75, .3, at(872, V.ARR), .3)
put(fx, K_('cloth2', .8, 1500), 14.92, .16, at(870, 14.9)); put(fx, K_('cardPlace2', .7, 1500), 15.55, .12, at(620, 15.5))
# ---- FWOOOSH, chandelier, plop
thud(V.W2 - .01, 80, .75, at(756, V.W2), .4); twang(V.W2, .6, 650, 140, .7); fly(V.W2 + .05, 1.3, .32, 600, 2155); boing(V.CHN, .16, 1700)
for k, f in enumerate((880, 1040, 1175)): clink(V.CHN + .07 * k, .06, 1870, f, 1.0)
for k in range(3): put(fx, K_('creak3', .7, 1200), V.CHN + .35 + .62 * k, .16 - .04 * k, at(1870, V.CHN + .4))
splat(V.BUN, .22, 2155, 450); boing(V.BUN + .02, .1, 2155)
put(fx, K_('drawKnife1', .5, 1500), 18.42, .12, at(2100, 18.4)); fly(18.62, .4, .25, 2155, 1965); splat(V.SPL, .95, 1965, 650); swish(V.SPL, .5, .16, 200, 1000); put(fx, K_('dropLeather', .7, 1800), V.SPL, .4, at(1965, V.SPL))
splat(V.SPL + .62, .2, 1965, 350)
# ---- FOOD FIGHT
thud(V.WAR, 60, .8, at(1965, V.WAR), .6); put(fx, K_('chipsCollide3', .7, 2000), V.WAR, .3, at(1900, V.WAR)); swish(V.WAR, 1.5, .2, 220, 1100)
steps(V.WAR + .15, 21.15, .25, 1965, 1035, .32, .95); steps(V.WAR + .25, 21.75, .23, 2155, 150, .22, 1.15)
r = np.random.default_rng(6)
for k in range(11):
    s = 20.95 + .43 * k; far = 1 if s < 22.5 else .42
    (splat if k % 3 else twang)(s, (.36 if k % 3 else .26) * far, 150 + 850 * r.random(), *((420 + 60 * (k % 4),) if k % 3 else (150 + 12 * k,)))
    if k % 2: thud(s + .2, 100 + 12 * (k % 4), .2 * far, at(600, s), .22)
fly(V.ALONE, 1.05, .28, 870, 1700); thud(V.ALONE + 1.05, 150, .28, at(1700, 23.2), .2); thud(V.ALONE + 1.4, 170, .12, at(1650, 23.6), .15)
# ---- the dishes
swish(V.DISH - .4, 1.5, .16, 250, 1200, -.2)
for k in range(20):
    s = V.DISH + .062 * k
    if k % 2 == 0: put(fx, K_(('chipsStack1', 'chipLay2', 'chipsCollide4', 'chipLay3')[(k // 2) % 4], .62 + .012 * k, 2000), s, .34, at(1745 + 130 * (k % 4), s))
    if k % 4 == 0: thud(s, 130 + 6 * k, .22, at(1880, s), .2)
clink(V.DISH + .5, .03, 1900, 940); clink(V.DISH + 1.0, .03, 2000, 1050)
thud(V.POT, 90, .7, at(1580, V.POT), .5); put(fx, K_('metalPot1', .62, 2200), V.POT, .6, at(1580, V.POT))
for f, g in ((392, .16), (587, .1), (880, .05)): bell(V.POT, f, g, 0, 1.0)
for k in range(3): put(fx, K_('chipLay1', .7, 1500), V.POT + .3 + .2 * k, .12 - .03 * k, .3)
# ---- mix
ir = np.stack([flt(rng.normal(0, 1, int(1.0 * SR)), 3000, 'low') * np.exp(-tt(1.0) * 5) for _ in range(2)], 1); ir /= np.sqrt((ir ** 2).sum(0)); vo[:] = 0; dry = fx
wet = np.stack([fftconvolve(dry[:, c], ir[:, c])[:len(dry)] for c in range(2)], 1); m = (dry + .12 * wet)[:n]; m = np.stack([flt(flt(m[:, c], 35, 'high'), 7000, 'low', 1) for c in range(2)], 1); m = np.tanh(m / np.abs(m).max() * 1.1); m /= np.abs(m).max() / .89; m[-int(.12 * SR):] *= np.linspace(1, 0, int(.12 * SR))[:, None]
with wave.open('out/ink_kidstable_raw.wav', 'wb') as f: f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes((m * 32767).astype(np.int16).tobytes())
dump_lips('ink_kidstable'); S = np.abs(np.fft.rfft(m[:, 0])) ** 2; fr = np.fft.rfftfreq(n, 1 / SR); print('2-5 kHz share', round(100 * S[(fr > 2000) & (fr < 5000)].sum() / S.sum(), 2), '%')
print('rms per 1.6 s', [round(20 * np.log10(np.sqrt((m[int(a * SR):int((a + 1.6) * SR)] ** 2).mean()) + 1e-9)) for a in np.arange(0, 25, 1.6)])
