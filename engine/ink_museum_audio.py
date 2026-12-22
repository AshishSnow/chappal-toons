"""Sound for ink_museum (INK SOUND edition): object sounds only, no voices, no music. Tools: ink_sound.py.
voice() is still called: it is never mixed and only writes the syllable times for the lip-sync."""
import numpy as np
src = open('ink_whisper_audio.py').read().replace('import ink_whisper as V', 'import ink_museum as V').split('# ---- room:')[0]
exec(src); exec(open('ink_voice.py').read()); exec(open('ink_sound.py').read()); HALLX = V.WX + 40
DAD, KID, GRD = 118, 340, 140; sx = lambda t: V.son_x(t); dx = lambda t: V.dad_x(t)
# ---- lips (muted)
voice(.02, [('o', 0, .25, 1.3), ('a', .34, .6, 1.4)], DAD, .4, 900); voice(1.45, [('e', 0, .2, 1), ('i', .26, .2, 1), ('i', .52, .3, .9)], DAD, .3, 900); voice(4.05, [('a', 0, .28, 1)], KID, .3, 905); voice(4.48, [('a', 0, .42, 1.3)], KID, .3, 905)
voice(6.92, [('o', 0, .25, 1.2), ('i', .32, .4, 1.3)], DAD, .4, 1322); voice(8.02, [('u', 0, .16, 1), ('a', .24, .24, 1.1), ('i', .56, .3, .9)], KID, .3, 905); voice(9.8, [('a', 0, .2, 1), ('a', .3, .3, .9)], DAD, .3, 1312)
voice(11.77, [('o', 0, .75, 1.2)], KID, .3, 1235); voice(12.78, [('i', 0, .22, 1.1), ('i', .36, .36, 1)], DAD, .3, 1392); voice(20.52, [('a', 0, .14, 1), ('i', .2, .16, 1), ('a', .44, .24, 1), ('e', .78, .14, 1), ('i', .98, .14, 1), ('i', 1.18, .22, .9)], KID, .3, 2060)
voice(23.0, [('o', 0, .16, 1), ('a', .24, .26, .9)], GRD, .3, V.GX); voice(23.67, [('o', 0, .28, 1.1)], KID, .3, 2060); voice(24.18, [('a', 0, .3, 1.1)], KID, .3, 2000); voice(24.68, [('e', 0, .1, 1), ('i', .14, .1, 1), ('i', .28, .22, .9)], KID, .3, 1905); voice(V.LAST + .2, [('a', 0, .7, 1.5)], KID, .4, 1905)
sx, dx = V.son_x, V.dad_x
# ---- rooms: two different airs, far-away visitors
q = tt(N_ / SR); L_ = lambda lo, hi, sd: np.stack([flt(np.random.default_rng(sd + c).normal(0, 1, N_), (lo, hi), 'band') for c in range(2)], 1); hallness = np.clip((np.array([V.spline(min(a, T), V.CAMX) for a in q[::4800]]) - 1100) / 500, 0, 1); hallness = np.interp(q, q[::4800], hallness)[:, None]
amb = L_(140, 420, 30); amb = .012 * amb / np.abs(amb).max() * (1.4 - .6 * hallness); w_ = L_(200, 900, 40); amb += .016 * w_ / np.abs(w_).max() * hallness * (.7 + .3 * np.sin(q * .8))[:, None]
for k in range(9): s = 2.2 + .62 * k; hall[int(s * SR):int(s * SR) + 9000, k % 2] += .035 * flt(ken(f'footstep0{k % 10}', .8), 1200, 'low')[:9000]
# ---- the big vase
hit(.03, .8, 900, 92, .4); smp('dropLeather', .03, .3, 900, .8); air(.0, .3, .16, 940, 760); air(.28, .3, .2, 560, 480, 300, 1500); hit(.65, .32, 470, 130, .6); smp('footstep02', .65, .3, 470, 1.3); modal(1.0, 'ceramic', 236, .2, V.V1, .5, .05); smp('cloth1', 1.68, .4, 470, 1.05); smp('cloth2', 1.3, .2, 900, .8)
feet(14, 2.6, 3.3, dx, .42, .8); feet(15, 2.7, 3.9, sx, .32)
# ---- the sneeze that never happened: two breaths, a hand, a tiny pressure pop, relief
breath(4.03, .34, .22, 858); breath(4.45, .48, .46, 858, True, 2400); smp('cloth3', 4.84, .3, 930, .9); hit(4.95, .5, 880, 190, .7, d=.22); air(4.96, .16, .3, 860, 850, 250, 700, .2); smp('cloth4', 5.02, .2, 860, 1.2); breath(5.36, .42, .2, 1040, False, 1300)
# ---- bonk, wobble (each knock on the turn of the wobble), catch, put back upside down
hit(V.BUMP, .6, 1130, 140, .5); modal(V.BUMP, 'ceramic', 392, .42, V.V2, .8, .3)
for k in range(1, 4): s = V.BUMP + k * math.pi / 15; modal(s, 'ceramic', 370 + 26 * k, .2 + .07 * k, V.V2, 1.6, .3); smp('chipLay1', s, .1 + .04 * k, V.V2, .6)
air(V.TIP - .05, .45, .5, 1120, 1330, 260, 1700, .7); smp('cloth1', V.TIP, .3, 1150, .8); hit(V.GOT, .85, 1322, 98, .45); smp('dropLeather', V.GOT, .45, 1322, .9); modal(V.GOT + .01, 'ceramic', 330, .22, 1322, 1.6, .1); smp('cloth2', V.GOT + .05, .3, 1322, .75); breath(7.3, .4, .13, 1322, False, 1300)
smp('cloth3', 9.25, .25, 1310, .8); air(9.3, .42, .16, 1322, 1190); modal(V.BACK, 'ceramic', 440, .42, V.V2, .9, .45); modal(V.BACK + .005, 'stone', 300, .3, V.V2)
for k in range(1, 5): modal(V.BACK + k * math.pi / 16, 'ceramic', 440, .16 * .62 ** k, V.V2, 2, .3)
feet(13, 10.5, 11.2, dx, .42, .8); feet(15, 10.55, 11.6, sx, .32)
# ---- WOAH: the room gets big (one step echoes), the pigeon shuffles, Dad leans, wood complains
modal(11.62, 'stone', 330, .3, 1500, .8, .6, wet=1.4); air(11.2, 1.3, .12, 1500, 2200, 150, 700, .6, 1.2); flap(12.2, 2, .11, .13, 2250, 2250); smp('cloth2', V.LEAN - .32, .3, 1420, .85); creak(V.LEAN - .12, .5, .3, 1480); creak(V.LEAN + .3, .34, .16, 1600, 120, 190)
# ---- one little bone: tink, bounces exactly where it bounces, then rolls to the shoe
modal(V.TINK, "bone", 1080, .3, 1480, .35, .3, wet=.9); g0 = V.TINK + .42; q0 = V.TOK - g0; bx = lambda s: 1530 + (V.GX - 1592) * (1 - (1 - min(1, (s - g0) / q0)) ** 1.35)
for k in range(5): s = g0 + k * math.pi / 11; s < V.TOK - .05 and modal(s, 'bone', 760 + 45 * (k % 2), .55 * .68 ** k, bx(s), 1, .45, wet=.7)
a0 = 0; s = g0
while s < V.TOK - .03:
    s += .005; a = (bx(s) - 1530) / 21
    if a - a0 > 5.2: a0 = a; modal(s, 'bone', 540 + 60 * rng.random(), .1, bx(s), 1.4, .5, wet=.6)
modal(V.TOK, 'bone', 470, .6, V.GX - 62, .8, .4, wet=.9); hit(V.TOK, .25, V.GX - 62, 170, .7, d=.2); smp('cloth4', 15.95, .12, V.GX, .8)
# ---- the collapse: joints let go, then the spine plays itself from tail to neck while every bone lands where you see it land
creak(16.35, 1.1, .45, 1750, 110, 210)
for k in range(8): modal(16.62 + .09 * k, 'bone', 420 + 40 * (k * 5 % 4), .1 + .035 * k, 1520 + 70 * k, 1.2, .4)
PENT = [146.8, 174.6, 196, 220, 261.6, 293.7, 349.2, 392, 440, 523.3, 587.3, 698.5, 784, 880]; land = lambda b: b['t0'] + math.sqrt(2 * max(12, b['ty'] - b['y']) / V.G)
for b in V.BONES:
    if b['t0'] > 25: continue
    s = land(b); big = b['k'] in ('bone', 'pelvis'); f = {'vert': 640, 'rib': 420, 'bone': 300, 'pelvis': 240}[b['k']] * np.random.default_rng(b['sd']).uniform(.85, 1.15); modal(s, 'bone', f, .34 if big else .22, b['tx'], .8, .5, b['sd'], .5); modal(s + .26, 'bone', f * 1.05, .09, b['tx'], 1.2, .4, b['sd'], .5)
    if big: hit(s, .3, b['tx'], 125, .5, d=.25); smp('chipsCollide' + str(b['sd'] % 4 + 1), s, .16, b['tx'], .6)
    if b['k'] == 'vert' and b['i'] % 2 == 1 and b['i'] < 27: modal(b['t0'] + .02, 'wood', PENT[b['i'] // 2], .36, b['x'], .3, .12, wet=.8)
air(V.WAVE + .3, 2.3, .3, 1550, 2250, 130, 650, .6, .6); feet(21, V.WAVE + .3, V.CLONK - .4, dx, .36, .8, V.WAVE); smp('cloth1', V.WAVE + .15, .3, 1420, .8); flap(V.WAVE + .5, 7, .12, .3, 2250, 2420); feet(17, 18.0, 20.1, sx, .26)
hit(V.CLONK - .08, .4, 2400, 120, .5); modal(V.CLONK - .08, 'bone', 230, .4, 2400, .6); air(V.CLONK - .5, .48, .4, 2285, 2285, 200, 1100, .9); hit(V.CLONK, 1.2, 2285, 112, .3, .6); modal(V.CLONK, 'skull', 232, 1.0, 2285, .75, .5, wet=.9); modal(V.CLONK + .19, 'skull', 262, .22, 2285, 1.6, .3); modal(V.CLONK + .33, 'skull', 262, .1, 2285, 2, .3)
for k, (s, x) in enumerate(((20.18, 1900), (20.42, 1760), (20.86, 1990))): modal(s, 'bone', 560 + 70 * k, .2 - .05 * k, x, 1, .4, wet=.9)
# ---- the pigeon comes back... coo
flap(21.0, 5, .11, .2, 2150, 2250); modal(21.6, 'bone', 620, .16, 2250, 1.5, .5)
def coo(t0, g, x):
    for d0, d, f in ((0, .13, 395), (.17, .3, 440)): q = tt(d); f_ = f * (1 + .05 * np.sin(np.pi * q / d)); y = (np.sin(2 * np.pi * np.cumsum(f_) / SR) + .22 * np.sin(4 * np.pi * np.cumsum(f_) / SR)) * np.sin(np.pi * q / d) ** .8 * (1 + .25 * np.sin(2 * np.pi * 23 * q)); place(y, t0 + d0, g, x, .6)
coo(21.98, .055, 2250)
# ---- the sign
creak(V.FLIP - .15, .3, .3, V.SX, 210, 330); air(V.FLIP, .4, .3, V.SX, V.SX, 300, 1500, .7); modal(V.FLIP + .43, 'wood', 260, .6, V.SX, .7, .6, wet=.7); smp('bookClose', V.FLIP + .43, .35, V.SX, .85); hit(V.FLIP + .43, .3, V.SX, 150, .4)
smp('cloth4', 23.66, .32, dx(23.7), .85); smp('cloth3', 23.55, .16, 2060, 1.2); feet(12, 23.9, 24.9, dx, .42, .8); feet(17, 24.0, 25.0, sx, .3); modal(24.93, 'skull', 262, .1, 2200, 2, .2)
# ---- and one more
modal(V.LAST, "bone", 1080, .34, 2068, .35, .3, wet=.9); b = next(b for b in V.BONES if 'last' in b); s = land(b); modal(s, 'bone', 520, .6, 2030, .7, .5, wet=.8); hit(s, .3, 2030, 150, .5, d=.2); modal(s + .26, 'bone', 560, .22, 2030, 1, .4, wet=.7)
dump_lips('ink_museum'); master('out/ink_museum_raw.wav', amb)
