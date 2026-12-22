"""Sound for ink_hide: object sounds only (no voices, no music - like the final revolving_door / museum mixes).
CC0 foley (Kenney) for steps, doors, cardboard, plastic lids, the colander, the fridge + soft synths for rustles, whooshes and the whistle.
voice() is still called: it is muted in the mix and only writes the syllable times for the lip-sync."""
import numpy as np, math
src = open('ink_whisper_audio.py').read().replace('import ink_whisper as V', 'import ink_hide as V').split('# ---- room:')[0]
exec(src); exec(open('ink_voice.py').read())
at = lambda x, t: max(-.9, min(.9, (x - V.spline(min(t, T), V.CAMX)) / 620))
def K_(name, rate=1.0, lp=2500): return flt(ken(name, rate), lp, 'low')
def thud(t0, f, g, pan=0, d=.6): y = tt(d); put(fx, np.sin(2 * np.pi * (f * y + 4 * (1 - np.exp(-14 * y)))) * np.exp(-y * 8), t0, g, pan)
def swish(t0, d, g, lo=300, hi=1500, pan=0): q = tt(d); y = flt(rng.normal(0, 1, len(q)), (lo, hi), 'band') * np.sin(np.pi * q / d) ** 2; put(fx, y / np.abs(y).max(), t0, g, pan)
def rustle(t0, d, g, x):
    """pine branches: soft crackly noise, 300-1400 Hz"""
    q = tt(d); y = flt(rng.normal(0, 1, len(q)), (300, 1400), 'band') * (np.sin(np.pi * q / d) ** 1.5) * (.6 + .4 * np.abs(np.sin(q * 37))); put(fx, y / np.abs(y).max(), t0, g, at(x, t0))
def steps(t0, t1, gap, x0, x1, g, r=1.0):
    s = t0; k = 0
    while s < t1: x = x0 + (x1 - x0) * (s - t0) / max(.01, t1 - t0); put(fx, K_(f'footstep0{k % 10}', r), s, g, at(x, s)); s += gap; k += 1
def tiptoe(t0, t1, x0, x1, g=.12): steps(t0, t1, .16, x0, x1, g, 1.7)
def clink(t0, g, x, f=1000, d=.5): bell(t0, f, g, at(x, t0), d)
def box_(t0, g, x, r=.8): put(fx, K_('bookPlace1', r, 1800), t0, g, at(x, t0)); thud(t0, 150, g * .5, at(x, t0), .2)
MOM, KID, DAD = 255, 340, 118
# ---- room: warm house hum + the fireplace
q = tt(T); h = flt(rng.normal(0, 1, len(q)), (120, 450), 'band'); put(fx, h / np.abs(h).max() * (.7 + .3 * np.sin(q * .6)), 0, .025)
for k in range(30): s = rng.uniform(4, 11); put(fx, flt(rng.normal(0, 1, 600), (400, 1400), 'band') * np.exp(-np.arange(600) / 120), s, .03, at(930, s))
# ---- lips (muted)
voice(.05, [('o', 0, .2, 1.2), ('i', .26, .2, 1.3), ('i', .52, .5, 1.5)], MOM, .4, 600); voice(1.78, [('e', 0, .2, 1), ('e', .26, .26, .9)], MOM, .3, 600)
voice(3.42, [('a', 0, .2, 1.1), ('i', .26, .2, 1.2), ('i', .5, .25, 1)], KID, .3, 410); voice(4.27, [('a', 0, .55, 1.4)], MOM, .4, 700)
voice(7.62, [('e', 0, .5, 1)], MOM, .3, 1020); voice(8.52, [('a', 0, .16, 1.1), ('i', .22, .16, 1.2), ('a', .42, .16, 1.1), ('e', .62, .16, 1.2)], KID, .3, 1230); voice(9.37, [('a', 0, .45, 1.5)], MOM, .4, 1020)
voice(12.22, [('u', 0, .2, 1), ('a', .3, .3, 1.1)], MOM, .3, 2140); voice(13.02, [('i', 0, .4, 1)], KID, .3, 1885); voice(13.64, [('a', 0, .38, 1.4)], KID, .4, 1885); voice(13.66, [('i', 0, .36, 1.4)], MOM, .4, 2140)
voice(V.SLIP + .1, [('o', 0, .3, 1.4), ('a', .38, .35, 1.5)], MOM, .4, 2140); voice(16.42, [('e', 0, .16, 1), ('i', .22, .16, 1.1), ('o', .5, .4, 1.3)], KID, .3, 1995)
voice(19.37, [('u', 0, .2, 1), ('o', .32, .16, 1.1), ('o', .5, .16, 1), ('i', .68, .14, .9)], KID, .3, 2055); voice(20.57, [('e', 0, .25, 1), ('e', .32, .45, .9)], MOM, .3, 2190)
voice(21.62, [('u', 0, .3, 1), ('i', .4, .36, .9)], KID, .3, 2095); voice(23.42, [('o', 0, .24, 1.1), ('o', .32, .16, 1.2), ('i', .52, .3, 1.35)], DAD, .3, 1700)
voice(V.DADS, [('a', 0, .55, 1.5)], KID, .4, 2095); voice(V.DADS + .02, [('a', 0, .55, 1.4)], MOM, .4, 2190)
# ---- act 1: the hall closet
thud(.04, 90, .5, at(600, 0), .4); swish(.0, .35, .1, 250, 900, -.2); put(fx, K_('cloth2', .9), 1.0, .28, at(150, 1.0)); swish(1.0, .25, .08, 300, 1000, -.4)
put(fx, K_('cloth1', .8), 1.3, .2, at(500, 1.3)); box_(1.8, .4, 450); put(fx, K_('doorClose_1', .9, 2200), 1.93, .5, at(410, 1.95))
steps(2.3, 3.15, .38, 600, 700, .26, .8); tiptoe(2.45, 2.9, 150, 410)
put(fx, K_('doorOpen_2', 1.2, 2000), 2.8, .14, at(410, 2.8)); put(fx, K_('doorClose_3', 1.1, 2000), 3.08, .16, at(410, 3.1))
put(fx, K_('creak1', .85, 1600), 3.3, .4, at(410, 3.33)); put(fx, K_('cardShove1', .8, 2000), 3.5, .2, at(410, 3.5)); put(fx, K_('cardShove2', .8, 2000), 3.8, .15, at(410, 3.8))
thud(4.27, 110, .3, at(700, 4.3), .25); swish(4.25, .4, .08, 300, 900)
steps(4.95, 5.3, .3, 700, 560, .24, .8); swish(SN := V.SNATCH1, .25, .2, 400, 1400, at(450, SN)); put(fx, K_('cardSlide2', .8, 2000), SN + .05, .3, at(450, SN))
# ---- act 2: the tree
steps(5.75, 7.4, .4, 560, 1020, .28, .8); tiptoe(6.0, 6.9, 470, 1110)
rustle(6.92, .45, .28, 1190); clink(7.0, .06, 1190, 990); clink(7.12, .05, 1220, 1120)
rustle(V.PUSH, .5, .26, 1150); put(fx, K_('cardShove3', .8, 2000), V.PUSH + .2, .18, at(1150, 7.7))
rustle(V.POP, .4, .32, 1230); clink(V.POP + .05, .07, 1230, 1050); swish(V.POP, .3, .1, 400, 1400, at(1230, V.POP))
thud(9.37, 110, .3, at(1020, 9.4), .25); swish(9.35, .4, .08, 300, 900)
swish(V.SNATCH2, .25, .2, 400, 1400, at(1150, 9.9)); rustle(9.95, .4, .2, 1190); put(fx, K_('cardSlide4', .8, 2000), 9.95, .28, at(1150, 9.95))
# ---- act 3: the kitchen
steps(10.15, 11.55, .36, 1020, 2075, .3, .82); tiptoe(10.35, 11.0, 1560, 1745)
put(fx, K_('doorOpen_1', .9, 2000), 11.0, .4, at(1885, 11.0)); put(fx, K_('cardSlide6', .7, 1800), 11.12, .26, at(1885, 11.1))
for k, s in enumerate((11.25, 11.45, 11.65)): put(fx, K_('cloth3', 1.1), s, .16, at(1885, s)); clink(s + .03, .04 - .01 * k, 1885, 950 + 60 * k, .3)
put(fx, K_('creak2', .9, 1500), V.UP - .12, .3, at(2140, V.UP)); thud(V.UP - .05, 140, .2, at(2140, V.UP), .2)
box_(V.ONTOP + .05, .35, 2120, .85)
put(fx, K_('cloth4', 1.0), 13.0, .14, at(1885, 13.0))
for k in range(4): s = V.TUG + .1 * k; put(fx, K_(f'cardShove{k + 1}', .75, 2000), s, .22, at(2050, s))
put(fx, K_('creak3', .9, 1500), 13.7, .22, at(2140, 13.7)); thud(13.64, 110, .25, at(2000, 13.7), .25)
# the stool shoots out and rolls into the arch
swish(V.SLIP, .3, .3, 300, 1300, at(2140, V.SLIP)); q0 = .95; q = tt(q0); y = flt(rng.normal(0, 1, len(q)), (200, 700), 'band') * (1 - q / q0) ** .5 * np.minimum(1, q / .03)
y *= .7 + .3 * np.sin(2 * np.pi * 7 * q); put(fx, y / np.abs(y).max(), V.SLIP + .05, .16, at(1900, V.SLIP + .4))
thud(V.SLIP + .95, 120, .45, at(1620, 15.05), .3); put(fx, K_('dropLeather', .9, 2000), V.SLIP + .95, .35, at(1620, 15.05)); put(fx, K_('chipsCollide2', .6, 1600), V.SLIP + 1.2, .3, at(1620, 15.3))
put(fx, K_('creak1', .7, 1400), V.SLIP + .1, .3, at(2150, 14.2)); put(fx, K_('creak3', .65, 1300), V.SLIP + .45, .25, at(2150, 14.6))
for k in range(5): s = V.SLIP + .1 + .15 * k; put(fx, K_('cloth1' if k % 2 else 'cloth2', 1.2), s, .1, at(2140, s))
# cabinet doors burst, lids rain down and stay
put(fx, K_('doorOpen_2', .8, 2000), 14.4, .4, at(2050, 14.4)); put(fx, K_('doorOpen_1', .85, 2000), 14.43, .35, at(2250, 14.43))
for x1, a1, k in V.LIDS:
    s = 14.45 + .07 * k + .45; put(fx, K_(('chipsCollide1', 'cardPlace2', 'chipsStack3', 'cardPlace4', 'chipsCollide3', 'chipLay2')[k % 6], rng.uniform(.6, .8), 1800), s, .26, at(x1, s)); thud(s, 170 + 20 * (k % 3), .1, at(x1, s), .12)
# Mom lands, the colander lands, the present bonks, plop, the fridge slams
thud(V.DROP + .2, 80, .8, at(2190, 15.1), .5); put(fx, K_('dropLeather', .8, 2000), V.DROP + .2, .5, at(2190, 15.1))
put(fx, K_('metalPot2', .8, 1800), V.DROP + .2, .4, at(2190, 15.1)); clink(V.DROP + .21, .06, 2190, 880, .7)
put(fx, K_('metalPot1', .75, 1800), V.BONK, .55, at(2190, V.BONK)); thud(V.BONK, 150, .45, at(2190, V.BONK), .25); clink(V.BONK + .01, .07, 2190, 1040, .8)
swish(V.BONK + .02, .35, .16, 300, 1200, at(2000, 15.6))
put(fx, K_('cloth3', .7, 1500), V.PLOP, .45, at(1885, V.PLOP)); thud(V.PLOP, 200, .2, at(1885, V.PLOP), .15)
put(fx, K_('doorClose_4', .85, 2000), V.SLAM - .03, .6, at(1885, V.SLAM)); thud(V.SLAM, 95, .4, at(1885, V.SLAM), .3)
for k in range(3): clink(V.SLAM + .05 + .07 * k, .04, 1885, 920 + 70 * k, .25)
swish(V.JUMP, .4, .12, 300, 1100, at(1940, 15.8)); thud(16.1, 120, .35, at(1995, 16.1), .25); put(fx, K_('footstep03', .8), 16.1, .3, at(1995, 16.1))
# ---- the search
for s in (16.5, 16.85, 17.15): put(fx, K_('cloth4', 1.15), s, .1, at(1995, s))
steps(17.45, 17.95, .26, 1995, 2380, .2, 1.3); put(fx, K_('creak2', 1.0, 1500), 17.98, .25, at(2420, 18.0)); put(fx, K_('metalLatch', .8, 2000), 18.6, .25, at(2420, 18.6))
steps(18.5, 19.0, .26, 2380, 2055, .2, 1.3)
put(fx, K_('doorOpen_1', .95, 2000), V.BROC - .27, .35, at(1885, 19.0)); put(fx, K_('cardSlide5', .8, 1800), V.BROC - .08, .3, at(1885, 19.1)); rustle(V.BROC + .05, .3, .1, 1885)
put(fx, K_('cardSlide7', .9, 1800), V.SHUT - .17, .28, at(1885, 20.1)); put(fx, K_('doorClose_2', .9, 2000), V.SHUT - .05, .5, at(1885, V.SHUT)); thud(V.SHUT, 100, .25, at(1885, V.SHUT), .25)
clink(V.SMIRK + .1, .05, 2190, 1180, 1.2)                                              # Mom's idea
put(fx, K_('cloth2', .8), 21.35, .2, at(2095, 21.4)); thud(21.55, 130, .2, at(2095, 21.55), .2)
put(fx, K_('metalPot3', .9, 1800), 22.45, .22, at(2095, 22.45))
# ---- Dad wants a snack: steps + a soft whistle (sine, 650-1000 Hz)
steps(21.05, 22.75, .42, 1250, 1700, .3, .78)
for k, (m, d) in enumerate(((0, .22), (4, .22), (7, .3), (5, .18), (4, .18), (2, .4), (4, .25), (0, .5))):
    st = 21.3 + sum(x[1] for x in ((0, .22), (4, .22), (7, .3), (5, .18), (4, .18), (2, .4), (4, .25), (0, .5))[:k]); q = tt(d); f = 660 * 2 ** (m / 12) * (1 + .012 * np.sin(2 * np.pi * 5.5 * q))
    y = (np.sin(2 * np.pi * np.cumsum(f) / SR) + .03 * rng.normal(0, 1, len(q))) * np.minimum(1, q / .02) * np.minimum(1, (d - q) / .04); put(fx, flt(y, 1300, 'low'), st, .07, at(V.dad_x(st), st))
put(fx, K_('doorOpen_1', .9, 2000), V.DOPEN - .15, .38, at(1800, 22.8)); put(fx, K_('cardSlide3', .8, 1800), V.DOPEN + .12, .3, at(1885, 23.0)); rustle(V.LIFT - .1, .35, .14, 1885); swish(V.LIFT, .35, .14, 300, 1200, at(1750, 23.4))
thud(V.DADS, 100, .25, at(2100, V.DADS), .2); swish(V.DADS, .5, .1, 200, 800)
steps(V.LEAVE + .05, 26.3, .42, 1700, 1330, .3, .78); tiptoe(25.45, 26.3, 2095, 1800, .11)
# ---- mix
ir = np.stack([flt(rng.normal(0, 1, int(1.2 * SR)), 2600, 'low') * np.exp(-tt(1.2) * 4.5) for _ in range(2)], 1); ir /= np.sqrt((ir ** 2).sum(0)); vo[:] = 0; dry = fx
wet = np.stack([fftconvolve(dry[:, c], ir[:, c])[:len(dry)] for c in range(2)], 1); m = (dry + .16 * wet)[:n]; m = np.stack([flt(flt(m[:, c], 35, 'high'), 7000, 'low', 1) for c in range(2)], 1); m = np.tanh(m / np.abs(m).max() * 1.1); m /= np.abs(m).max() / .89; m[-int(.12 * SR):] *= np.linspace(1, 0, int(.12 * SR))[:, None]
with wave.open('out/ink_hide_raw.wav', 'wb') as f: f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes((m * 32767).astype(np.int16).tobytes())
dump_lips('ink_hide'); S = np.abs(np.fft.rfft(m[:, 0])) ** 2; fr = np.fft.rfftfreq(n, 1 / SR); print('2-5 kHz share', round(100 * S[(fr > 2000) & (fr < 5000)].sum() / S.sum(), 2), '%')
print('rms per 1.6 s', [round(20 * np.log10(np.sqrt((m[int(a * SR):int((a + 1.6) * SR)] ** 2).mean()) + 1e-9)) for a in np.arange(0, 25, 1.6)])
