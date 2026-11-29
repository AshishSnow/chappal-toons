"""Clean, smooth soundtrack for "At Grandma's house" (22 s).
Everything is synthesised from sines and filtered noise (no square waves, no hard clipping):
  - a soft music-box + warm-pad bed (C - Am - F - G), sidechain-ducked under the effects
  - gentle, rounded sound effects, low-passed to remove hiss
  - a light stereo room reverb, soft-knee limiting and peak normalising to -1 dBFS"""
import numpy as np, wave
from scipy.signal import butter, sosfilt, fftconvolve

SR = 44100
DUR = 22.0
n = int(SR * DUR)
rng = np.random.default_rng(120)
F = lambda fr: fr / 30.0
MUS = np.zeros((n, 2)); SFX = np.zeros((n, 2))


def t_(d):
    return np.arange(int(SR * d)) / SR


def lp(x, fc, order=2):
    return sosfilt(butter(order, fc, 'low', fs=SR, output='sos'), x)


def bp(x, f0, f1, order=2):
    return sosfilt(butter(order, [f0, f1], 'band', fs=SR, output='sos'), x)


def adsr(d, a=0.01, r=0.1):
    t = t_(d)
    return np.minimum(1, t / max(a, 1e-4)) * np.minimum(1, np.maximum(0, (d - t) / max(r, 1e-4)))


def put(bus, sig, at, g=1.0, pan=0.0):
    i = int(at * SR)
    if i >= n or i < 0:
        return
    s = sig[:n - i] * g
    bus[i:i + len(s), 0] += s * np.sqrt(0.5 * (1 - pan)) * 1.414
    bus[i:i + len(s), 1] += s * np.sqrt(0.5 * (1 + pan)) * 1.414


def sfx(sig, at, g=1.0, pan=0.0):
    put(SFX, sig, at, g, pan)


def tone(fq, d, a=0.005, r=None, harm=(1.0,), vib=0.0, vr=5.5):
    t = t_(d)
    ph = 2 * np.pi * fq * t + (vib / vr) * np.sin(2 * np.pi * vr * t) * fq / fq
    w = sum(h * np.sin((k + 1) * (2 * np.pi * fq * t + vib * np.sin(2 * np.pi * vr * t))) for k, h in enumerate(harm))
    return w * adsr(d, a, r if r else d * 0.5)


def glide(f0, f1, d, curve=1.0):
    t = t_(d); fr = f0 + (f1 - f0) * (t / d) ** curve
    return np.sin(2 * np.pi * np.cumsum(fr) / SR)


def noise(d):
    return rng.normal(0, 1, int(SR * d))


# ------------------------------------------------------------------ music bed
NOTE = lambda m: 440.0 * 2 ** ((m - 69) / 12)
CHORDS = [(60, 64, 67), (57, 60, 64), (53, 57, 60), (55, 59, 62)]   # C Am F G
BAR = 2.5   # seconds per chord (96 bpm, 4 beats)


def pad(ch, t0, d, g):
    for m in ch:
        for det in (-0.12, 0.12):
            f = NOTE(m - 12) * 2 ** (det / 12)
            t = t_(d)
            w = (np.sin(2 * np.pi * f * t) + 0.25 * np.sin(4 * np.pi * f * t)) * adsr(d, 0.6, 0.9)
            put(MUS, lp(w, 1800), t0, g, -0.4 if det < 0 else 0.4)


def mbox(m, at, g, d=1.2, pan=0.0):
    f = NOTE(m)
    t = t_(d)
    w = (np.sin(2 * np.pi * f * t) + 0.22 * np.sin(2 * np.pi * f * 3.98 * t) * np.exp(-t * 9)) * np.exp(-t * 3.2) * adsr(d, 0.003, 0.2)
    put(MUS, w, at, g, pan)


def bass(m, at, d, g):
    w = tone(NOTE(m - 24), d, 0.02, 0.25, (1.0, 0.3))
    put(MUS, lp(w, 500), at, g)


ARP = [0, 1, 2, 1, 2, 1, 0, 1]   # chord-tone pattern (8ths)


def bed(t0, t1, g=1.0, bright=False, sleepy=False):
    k = int(t0 // BAR)
    t = k * BAR
    while t < t1:
        ch = CHORDS[k % 4]
        if t + BAR > t0:
            s0 = max(t, t0); d = min(t + BAR, t1) - s0
            pad(ch, s0, d + 0.4, 0.05 * g * (1.3 if bright else 1.0))
            bass(ch[0], s0, min(d, BAR) + 0.2, 0.09 * g)
            step = BAR / 8
            for j, idx in enumerate(ARP):
                at = t + j * step
                if sleepy and j % 2:
                    continue
                if t0 <= at < t1:
                    m = ch[idx] + 12 + (12 if bright and j % 4 == 0 else 0)
                    mbox(m, at, 0.07 * g, pan=0.25 * np.sin(j))
        t += BAR; k += 1


# ------------------------------------------------------------------ clean sound effects
def boing(at, g=0.25, f0=260):
    t = t_(0.45); fr = f0 * (1 + 0.5 * np.sin(2 * np.pi * 10 * t) * np.exp(-t * 6)) * (1 + 0.6 * t)
    sfx(np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.exp(-t * 6) * adsr(0.45, 0.004, 0.1), at, g)


def blip(at, f0=900, f1=500, d=0.09, g=0.18, pan=0.0):
    sfx(glide(f0, f1, d) * adsr(d, 0.003, d * 0.7), at, g, pan)


def thump(at, g=0.5):
    d = 0.35; t = t_(d)
    w = np.sin(2 * np.pi * np.cumsum(110 * np.exp(-t * 9) + 45) / SR) * np.exp(-t * 9)
    w += lp(noise(d), 1200) * np.exp(-t * 40) * 0.3
    sfx(w, at, g)


def whoosh(at, d=0.35, g=0.2, up=True, pan=0.0):
    t = t_(d); x = noise(d)
    lo = bp(x, 400, 1600) if up else bp(x, 300, 1200)
    sfx(lo * np.sin(np.pi * t / d) ** 2, at, g, pan)


def yawn(at, d=1.1, g=0.2):
    t = t_(d)
    fr = 230 + 120 * np.sin(np.pi * t / d) - 60 * (t / d)
    fr = fr * (1 + 0.01 * np.sin(2 * np.pi * 5 * t))
    ph = np.cumsum(fr) / SR * 2 * np.pi
    v = np.sin(ph) + 0.5 * np.sin(2 * ph) + 0.25 * np.sin(3 * ph)
    v = bp(v, 200, 1800)
    br = lp(noise(d), 1500) * 0.25
    sfx((v + br) * np.sin(np.pi * t / d) ** 1.5, at, g)


def snore(at, g=0.2, d=1.1):
    t = t_(d)
    inh = lp(noise(d), 450) * 1.2 + np.sin(2 * np.pi * 68 * t) * 0.5 * (0.6 + 0.4 * np.sin(2 * np.pi * 22 * t))
    env = np.where(t < d * 0.55, np.sin(np.pi * t / (d * 1.1)) ** 2, 0)
    w = inh * env
    tt = t - d * 0.6
    exh = np.where(tt > 0, np.sin(2 * np.pi * (900 + 300 * np.clip(tt / 0.4, 0, 1)) * tt) * np.exp(-np.maximum(tt, 0) * 6) * 0.15, 0)
    sfx(w + exh, at, g)


def crunch(at, g=0.2):
    for k in range(3):
        d = 0.05; sfx(bp(noise(d), 1500, 5000) * np.exp(-t_(d) * 60), at + k * 0.045, g * (1 - 0.2 * k), 0.15)


def munch(t0, t1, g=0.18):
    t = t0
    while t < t1:
        crunch(t, g); t += 0.26


def bell(at, m, g=0.2, pan=0.0):
    f = NOTE(m); d = 1.4; t = t_(d)
    w = (np.sin(2 * np.pi * f * t) + 0.35 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t * 4) + 0.15 * np.sin(2 * np.pi * f * 5.4 * t) * np.exp(-t * 8))
    sfx(w * np.exp(-t * 2.5) * adsr(d, 0.002, 0.3), at, g, pan)


def tick(at, g=0.06, hi=True):
    d = 0.05; t = t_(d)
    sfx(np.sin(2 * np.pi * (1700 if hi else 1300) * t) * np.exp(-t * 90), at, g, 0.3 if hi else -0.3)


def rise(at, d=1.6, g=0.12):
    t = t_(d)
    w = sum(np.sin(2 * np.pi * np.cumsum(f0 * (1 + 1.0 * (t / d) ** 2)) / SR) for f0 in (262, 330, 392))
    sfx(w * (t / d) ** 2 * adsr(d, 0.05, 0.05), at, g)


def firework(at, g=0.35, pan=0.0):
    # whistle up -> soft boom -> crackle
    sfx(glide(900, 2200, 0.45, 0.7) * adsr(0.45, 0.05, 0.08) * 0.25, at, g, pan)
    b = at + 0.45
    d = 1.0; t = t_(d)
    boom = np.sin(2 * np.pi * np.cumsum(90 * np.exp(-t * 5) + 40) / SR) * np.exp(-t * 4) + lp(noise(d), 700) * np.exp(-t * 5) * 0.6
    sfx(boom, b, g, pan)
    cr = np.zeros(int(SR * 1.2))
    for k in range(60):
        i = int(rng.uniform(0.1, 1.1) * SR); cr[i:i + 60] += rng.normal(0, 1, 60) * np.exp(-np.arange(60) / 10)
    sfx(bp(cr, 2000, 7000) * np.linspace(1, 0.2, len(cr)), b + 0.05, g * 0.35, -pan)


def cheer(at, d=2.0, g=0.15):
    t = t_(d)
    crowd = bp(noise(d), 500, 3000) * (np.minimum(1, t / 0.15) * np.exp(-t * 1.0))
    sfx(crowd, at, g * 0.6)
    for k in range(14):
        cl = bp(noise(0.03), 900, 4000) * np.exp(-t_(0.03) * 120)
        sfx(cl, at + 0.06 + k * 0.11 + rng.uniform(0, 0.04), g * 0.9, rng.uniform(-0.6, 0.6))


def fanfare(at, g=0.12):
    for j, m in enumerate((72, 76, 79, 84)):
        d = 0.18 if j < 3 else 0.8
        w = tone(NOTE(m), d, 0.01, 0.12 if j < 3 else 0.5, (1.0, 0.45, 0.25, 0.12), vib=0.002 if j == 3 else 0)
        sfx(lp(w, 4000), at + j * 0.14, g, 0.2)


def horn(at, d=0.8, g=0.22):
    # party blower: buzzy but filtered, vibrato, smooth ends
    t = t_(d)
    f = 440 * (1 + 0.025 * np.sin(2 * np.pi * 7 * t)) * (0.97 + 0.03 * np.minimum(1, t / 0.08))
    ph = 2 * np.pi * np.cumsum(f) / SR
    w = sum(np.sin(k * ph) / k for k in range(1, 7))
    sfx(lp(w, 2600) * adsr(d, 0.02, 0.12), at, g)
    sfx(glide(500, 700, 0.15) * adsr(0.15, 0.005, 0.08), at + d, g * 0.25)   # paper "ffp" unroll tail


def jolt(at, g=0.3):
    sfx(glide(300, 1200, 0.18, 0.6) * adsr(0.18, 0.005, 0.06), at, g * 0.5)
    thump(at, g * 0.8)


def gasp(at, g=0.18):
    d = 0.35; t = t_(d)
    sfx(bp(noise(d), 800, 3500) * np.sin(np.pi * t / d) * (t / d), at, g)


def giggle(at, g=0.12):
    for k in range(4):
        blip(at + k * 0.12, 700 + 60 * k, 600 + 60 * k, 0.08, g, 0.2)


def sting(at, g=0.18, ch=(60, 64, 67, 72)):
    for m in ch:
        w = tone(NOTE(m), 0.9, 0.006, 0.6, (1.0, 0.35, 0.15))
        sfx(lp(w, 3500), at, g / len(ch) * 2)


def sad_slide(at, g=0.12):
    w = glide(392, 262, 0.7, 1.4) + 0.3 * glide(784, 524, 0.7, 1.4)
    sfx(lp(w * adsr(0.7, 0.02, 0.3), 2500), at, g)


def sparkle_up(at, g=0.07):
    for k, m in enumerate((84, 88, 91, 96)):
        bell(at + k * 0.06, m, g, 0.3)

# ------------------------------------------------------------------ timeline (frames @30fps)
def plop(at, g=0.25):
    boing(at, g * 0.6, 180); thump(at, g * 0.5); blip(at + 0.02, 700, 300, 0.12, g * 0.4)


def poof(at, g=0.3, big=False):
    d = 0.6 if big else 0.4; t = t_(d)
    sfx(lp(noise(d), 1800 if big else 2600) * np.exp(-t * (5 if big else 8)), at, g)
    sparkle_up(at + 0.05, 0.05)
    if big:
        thump(at, g * 0.8)


def chatter(t0, k=3, g=0.06, f0=520):
    """muffled 'blah blah' voice blips"""
    for j in range(k):
        blip(t0 + j * 0.13, f0 + 60 * (j % 2), f0 - 80, 0.1, g, -0.2)


def creak(at, g=0.07):
    d = 0.45; t = t_(d)
    w = glide(210, 150, d) * (0.6 + 0.4 * np.sin(2 * np.pi * 28 * t))
    sfx(lp(w * adsr(d, 0.05, 0.15), 1200), at, g, 0.2)


def doorbell(at, g=0.18):
    bell(at, 76, g); bell(at + 0.32, 72, g)


def hook_snd(t0):
    sting(t0, 0.13, (60, 64, 67))
    giggle(t0 + 0.15, 0.07)
    blip(t0 + 0.2, 1500, 600, 0.45, 0.05, 0.3)    # scoop falling
    plop(t0 + F(20), 0.28)
    sparkle_up(t0 + F(24), 0.05)


hook_snd(0)
bed(0.0, F(160), 1.0)
# drop-off: Mom's rules, Grandma's angel voice, door click, cookie jar
chatter(F(62), 4, 0.06, 480); chatter(F(92), 3, 0.06, 500)
bell(F(100), 88, 0.08); sparkle_up(F(106), 0.06)      # halo
tick(F(126), 0.12); thump(F(127), 0.18)               # *CLICK*
blip(F(136), 500, 1100, 0.12, 0.12)                   # lid off
bell(F(138), 84, 0.1); bell(F(140), 91, 0.08)
gasp(F(145), 0.2); rise(F(146), 0.4, 0.06)
# rule montage
for fr in (160, 210, 260):
    whoosh(F(fr), 0.25, 0.14, True, 0.3)
sad_slide(F(166), 0.08)
poof(F(182), 0.28); giggle(F(194), 0.08)
for k in range(5):                                    # stir stir
    blip(F(212 + 4 * k), 420, 380, 0.08, 0.06, 0.2 * (-1) ** k)
poof(F(230), 0.42, big=True); giggle(F(240), 0.1); giggle(F(246), 0.08)
bell(F(262), 79, 0.1)
for k in range(11):                                   # clock hands going BACK
    tick(F(274 + 2 * k), 0.09, k % 2 == 0)
sting(F(294), 0.13, (60, 64, 67, 72))
# close-up: I LOVE GRANDMA'S HOUSE
bed(F(160), F(310), 0.9)
bed(F(310), F(380), 1.1, bright=True)
sparkle_up(F(312), 0.06); fanfare(F(340), 0.12); thump(F(340), 0.15)
# pick-up: doorbell, rocket kid, into Mom's arms
doorbell(F(381), 0.2)
for k in range(5):
    whoosh(F(392 + 10 * k), 0.2, 0.1, True, 0.5 * (-1) ** k)
    boing(F(395 + 10 * k), 0.08, 320)
bell(F(402), 88, 0.07)
whoosh(F(440), 0.3, 0.22, True, -0.5); thump(F(442), 0.3)
for k in range(3):
    chatter(F(445 + 6 * k), 2, 0.09, 700 + 40 * k)
sad_slide(F(464), 0.1)
giggle(F(478), 0.08)
thump(F(488), 0.55); jolt(F(488), 0.2)                # SLAM
# twist: rocking chair peace
bed(F(380), F(500), 0.8)
sting(F(500), 0.13, (57, 60, 64, 69))
bed(F(500), F(630), 0.55, sleepy=True)
for k in range(6):
    creak(F(502 + 20 * k), 0.07)
yawn(F(512), 0.9, 0.1)                                # ahhh~
for k in range(3):
    blip(F(556 + 3 * k), 1200, 1200, 0.05, 0.05, 0.3)  # phone dial
sparkle_up(F(562), 0.05); giggle(F(600), 0.06)
# loop back to the hook
hook_snd(F(630))
bed(F(630), DUR, 1.0)
# ------------------------------------------------------------------ mix: clean-up, duck, reverb, master
SFX[:] = np.stack([lp(SFX[:, c], 9000, 4) for c in range(2)], 1)
MUS[:] = np.stack([lp(MUS[:, c], 7000, 4) for c in range(2)], 1)
# side-chain ducking: music dips (smoothly) under sound effects
lvl = np.abs(SFX).max(1)
win = int(0.08 * SR)
lvl = np.convolve(lvl, np.ones(win) / win, 'same')
lvl = lvl / (lvl.max() + 1e-9)
duck = 1 - 0.55 * np.clip(lvl * 3, 0, 1)
duck = np.convolve(duck, np.ones(int(0.12 * SR)) / int(0.12 * SR), 'same')
dry = SFX + MUS * duck[:, None]
# small warm room reverb
ir_t = t_(0.9)
ir = [lp(rng.normal(0, 1, len(ir_t)), 4000) * np.exp(-ir_t * 6) for _ in range(2)]
wet = np.stack([fftconvolve(dry[:, c], ir[c])[:n] for c in range(2)], 1)
wet *= 0.12 * np.abs(dry).max() / (np.abs(wet).max() + 1e-9)
mix = dry + wet
mix -= mix.mean(0)
# soft-knee limiter + normalise to -1 dBFS
pk = np.abs(mix).max()
mix = mix / pk
mix = np.where(np.abs(mix) > 0.7, np.sign(mix) * (0.7 + 0.3 * np.tanh((np.abs(mix) - 0.7) / 0.3)), mix)
mix = mix / np.abs(mix).max() * 0.89
fade = int(0.03 * SR)
mix[:fade] *= np.linspace(0, 1, fade)[:, None]; mix[-int(0.1 * SR):] *= np.linspace(1, 0, int(0.1 * SR))[:, None]
with wave.open('out/grandmas_house_audio.wav', 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((mix * 32767).astype(np.int16).tobytes())
print('ok')
