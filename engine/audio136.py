"""SFX-only soundtrack for "Putting a sweater on the dog" (22 s) - no music bed.
Everything is synthesised from sines and filtered noise (no square waves, no hard clipping):
  - gentle, rounded sound effects, low-passed to remove hiss
  - a light stereo room reverb, soft-knee limiting and peak normalising to -1 dBFS"""
import numpy as np, wave
from scipy.signal import butter, sosfilt, fftconvolve

SR = 44100
DUR = 22.0
n = int(SR * DUR)
rng = np.random.default_rng(136)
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



NOTE = lambda m: 440.0 * 2 ** ((m - 69) / 12)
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


# ------------------------------------------------------------------ extra effects
def chatter(t0, k=3, g=0.06, f0=520, pan=-0.2):
    for j in range(k):
        blip(t0 + j * 0.13, f0 + 60 * (j % 2), f0 - 80, 0.1, g, pan)


def click(at, g=0.14):
    tick(at, g, True); tick(at + 0.03, g * 0.7, False)


def clink(at, g=0.1, m=93):
    bell(at, m, g, 0.2)


def tiptoe(t0, k=4, g=0.05):
    for j in range(k):
        blip(t0 + j * 0.22, 380 + 30 * (j % 2), 300, 0.06, g, 0.3 * (-1) ** j)


def glug(t0, k=6, g=0.12):
    for j in range(k):
        boing(t0 + j * 0.16, g * (0.8 + 0.2 * (j % 2)), 150 + 25 * (j % 3))


def nom(t0, k=3, g=0.12):
    for j in range(k):
        crunch(t0 + j * 0.2, g * (0.9 + 0.1 * (j % 2)))


def flash_snd(at, g=0.3):
    d = 0.35; t = t_(d)
    sfx(bp(noise(d), 1500, 6000) * np.exp(-t * 14), at, g)
    sfx(glide(2400, 900, 0.25) * adsr(0.25, 0.003, 0.15), at, g * 0.3)
    bell(at + 0.02, 96, 0.08)


def bzzt(at, d=0.9, g=0.08):
    t = t_(d)
    w = sum(np.sin(2 * np.pi * 120 * k * t) / k for k in range(1, 6)) * (0.7 + 0.3 * np.sin(2 * np.pi * 9 * t))
    sfx(lp(w, 1500) * adsr(d, 0.04, 0.1), at, g, 0.2)


def tom(at, f0=140, g=0.3, pan=0.0):
    d = 0.3; t = t_(d)
    w = np.sin(2 * np.pi * np.cumsum(f0 * (1 + 0.6 * np.exp(-t * 30))) / SR) * np.exp(-t * 10)
    sfx(w, at, g, pan)


def cymbal(at, g=0.1):
    d = 0.9; t = t_(d)
    sfx(bp(noise(d), 4000, 9000) * np.exp(-t * 5), at, g, 0.3)


def gulp(at, g=0.16):
    sfx(glide(500, 160, 0.22, 0.8) * adsr(0.22, 0.01, 0.08), at, g)
    boing(at + 0.18, g * 0.4, 120)


def drool(at, g=0.08):
    sfx(glide(900, 300, 0.4, 1.5) * adsr(0.4, 0.02, 0.15), at, g, 0.3)


def hohoho(t0, g=0.1):
    for j in range(3):
        blip(t0 + j * 0.2, 260 - 10 * j, 200, 0.13, g, 0.25)

def sob(t0, k=3, g=0.08, f0=620, pan=0.2):
    """happy-cry warble: wobbly falling blips"""
    for j in range(k):
        d = 0.16; t = t_(d)
        fr = (f0 - 40 * j) * (1 + 0.06 * np.sin(2 * np.pi * 14 * t)) * (1 - 0.25 * t / d)
        sfx(np.sin(2 * np.pi * np.cumsum(fr) / SR) * adsr(d, 0.01, 0.08), t0 + j * 0.17, g, pan)


def sing(t0, t1, g=0.05, seed=1):
    """kids' choir hint: soft vowel-ish tones (no real melody), one per note pop"""
    r = np.random.default_rng(seed); t = t0
    scale = (72, 74, 76, 79, 81)
    while t < t1:
        m = scale[r.integers(0, 5)]; d = 0.22
        w = tone(NOTE(m), d, 0.03, 0.1, (1.0, 0.5, 0.3, 0.15), vib=0.004)
        sfx(bp(w, 300, 3000), t, g, r.uniform(-0.5, 0.0))
        t += 0.24


def snort(at, g=0.18):
    d = 0.22; t = t_(d)
    sfx(lp(noise(d), 600) * np.sin(np.pi * t / d) + 0.4 * np.sin(2 * np.pi * 90 * t) * np.sin(np.pi * t / d), at, g, 0.4)


def murmur(t0, d=1.6, g=0.04):
    t = t_(d)
    sfx(bp(noise(d), 300, 1200) * np.sin(np.pi * t / d) * (0.7 + 0.3 * np.sin(2 * np.pi * 3 * t)), t0, g, 0.3)


def scrape(at, g=0.1):
    d = 0.3; t = t_(d)
    sfx(bp(noise(d), 600, 2200) * (0.6 + 0.4 * np.sin(2 * np.pi * 30 * t)) * np.sin(np.pi * t / d), at, g, 0.3)



def rattle(t0, d=0.8, g=0.09, pan=0.0, seed=0):
    """small plastic bricks rattling in a box: bursts of tiny clicks at the shake rate"""
    r = np.random.default_rng(seed)
    k = int(d * 9)
    for i in range(k):
        for _ in range(4):
            at = t0 + i / 9 + r.uniform(0, 0.05)
            dd = 0.025; t = t_(dd)
            sfx(bp(noise(dd), 1800, 5200) * np.exp(-t * 160), at, g * r.uniform(0.5, 1.0), pan + r.uniform(-0.2, 0.2))


def flop(t0, k=3, g=0.12):
    """soft fabric thuds"""
    for i in range(k):
        d = 0.14; t = t_(d)
        sfx(lp(noise(d), 700) * np.exp(-t * 30), t0 + i * 0.28, g, (-0.2, 0.2)[i % 2])


def box_shake(t0, d=1.3, g=0.12, seed=3):
    """cardboard rub + knocks"""
    r = np.random.default_rng(seed)
    for i in range(int(d * 6)):
        at = t0 + i / 6
        dd = 0.12; t = t_(dd)
        sfx(bp(noise(dd), 300, 1500) * np.sin(np.pi * t / dd), at, g * 0.6, r.uniform(-0.3, 0.3))
        thump(at + 0.05, g * 0.5)


def bark(at, g=0.18, f0=520, pan=0.3, small=False):
    d = 0.16 if not small else 0.12; t = t_(d)
    fr = f0 * (1 + 0.35 * np.sin(np.pi * t / d))
    v = np.sin(2 * np.pi * np.cumsum(fr) / SR) + 0.4 * np.sin(4 * np.pi * np.cumsum(fr) / SR)
    v = lp(v + 0.3 * bp(noise(d), 800, 3000), 3500)
    sfx(v * np.sin(np.pi * t / d) ** 0.6, at, g, pan)


def pop_snd(at, g=0.3):
    d = 0.18; t = t_(d)
    sfx(glide(300, 900, d) * np.exp(-t * 20), at, g * 0.8)
    sfx(lp(noise(0.05), 3000) * np.exp(-t_(0.05) * 60), at, g)


def creak(at, d=0.5, g=0.14):
    """old chair creak: low band noise pulsed at a slowing rate"""
    t = t_(d)
    pulse = 0.5 + 0.5 * np.sin(2 * np.pi * np.cumsum(40 - 25 * t / d) / SR)
    sfx(bp(noise(d), 250, 900) * pulse ** 3 * np.sin(np.pi * t / d), at, g, -0.1)


def paper_roll(at, d=0.7, g=0.12, pan=0.0):
    """paper unrolling: soft noise sweep + little flaps"""
    t = t_(d)
    sfx(bp(noise(d), 700, 3200) * np.sin(np.pi * t / d) * (0.7 + 0.3 * np.sin(2 * np.pi * 18 * t)), at, g, pan)
    for k in range(5):
        tick(at + k * d / 5, g * 0.25, k % 2 == 0)


def freeze(at, g=0.1):
    """icy shimmer sliding down"""
    for k, m in enumerate((100, 96, 93, 89)):
        bell(at + k * 0.05, m, g * 0.6, (-0.3, 0.3)[k % 2])
    sfx(glide(3000, 1200, 0.5, 0.7) * adsr(0.5, 0.01, 0.3) * 0.3, at, g)


def ho(t0, g=0.16, f0=150):
    """big jolly HO HO HO: three deep vowel-ish bumps"""
    for j in range(3):
        d = 0.22; t = t_(d)
        fr = (f0 - 6 * j) * (1 + 0.15 * np.sin(np.pi * t / d))
        ph = 2 * np.pi * np.cumsum(fr) / SR
        v = np.sin(ph) + 0.6 * np.sin(2 * ph) + 0.3 * np.sin(3 * ph)
        sfx(lp(v, 1400) * np.sin(np.pi * t / d) ** 0.7, t0 + j * 0.28, g, 0.15)


# ------------------------------------------------------------------ new effects
def shloop(at, g=0.2, pan=0.0):
    """wet jelly slide-down: falling glide + squelchy low noise"""
    d = 0.55; t = t_(d)
    w = glide(700, 140, d, 0.7) * adsr(d, 0.01, 0.2)
    sq = lp(noise(d), 900) * (0.5 + 0.5 * np.sin(2 * np.pi * 16 * t)) * np.exp(-t * 4)
    sfx(lp(w + 0.6 * sq, 3000), at, g, pan)


def stretch(at, d=1.0, g=0.12, pan=0.0):
    """rubbery stretch: slow rising creaky glide"""
    t = t_(d)
    fr = 160 + 260 * (t / d) ** 1.5
    fr = fr * (1 + 0.04 * np.sin(2 * np.pi * 23 * t))
    ph = 2 * np.pi * np.cumsum(fr) / SR
    v = np.sin(ph) + 0.4 * np.sin(2 * ph)
    sfx(lp(v, 2000) * adsr(d, 0.05, 0.05) * (0.4 + 0.6 * t / d), at, g, pan)


def whump(at, g=0.4):
    thump(at, g)
    d = 0.4; t = t_(d)
    sfx(lp(noise(d), 1800) * np.exp(-t * 9), at, g * 0.5, -0.3)


def shing(at, g=0.18):
    sfx(glide(1500, 3200, 0.3, 0.6) * adsr(0.3, 0.003, 0.2), at, g * 0.4, 0.2)
    bell(at + 0.03, 93, g * 0.6, 0.2); bell(at + 0.09, 98, g * 0.4, -0.2)


def slurp(at, g=0.12):
    d = 0.45; t = t_(d)
    fr = 500 + 500 * (t / d)
    sfx(bp(noise(d), 600, 2500) * (0.5 + 0.5 * np.sin(2 * np.pi * np.cumsum(fr * 0.02) / SR * 50)) * np.sin(np.pi * t / d), at, g, 0.2)


def wail(at, d=1.0, g=0.08, f0=780, pan=0.3):
    """kid's 'NOOOO' as a wobbly falling tone (no voice)"""
    t = t_(d)
    fr = f0 * (1 - 0.3 * t / d) * (1 + 0.05 * np.sin(2 * np.pi * 7 * t))
    ph = 2 * np.pi * np.cumsum(fr) / SR
    sfx(lp(np.sin(ph) + 0.3 * np.sin(2 * ph), 2500) * adsr(d, 0.04, 0.25), at, g, pan)


def plink(at, m=88, g=0.09, pan=0.2):
    """ornament hooked on a branch: tiny glassy bell + needle rustle"""
    bell(at, m, g, pan)
    d = 0.08; sfx(bp(noise(d), 2500, 7000) * np.exp(-t_(d) * 50), at, g * 0.25, -pan)


def rustle(at, d=0.3, g=0.06, pan=0.0):
    t = t_(d)
    sfx(bp(noise(d), 1800, 6000) * np.sin(np.pi * t / d) * (0.6 + 0.4 * np.sin(2 * np.pi * 25 * t)), at, g, pan)


def fl_click(at, g=0.2):
    """flashlight switch: hard plastic click-clack"""
    d = 0.03; t = t_(d)
    sfx(bp(noise(d), 1500, 6000) * np.exp(-t * 200), at, g, 0.1)
    sfx(bp(noise(d), 1200, 5000) * np.exp(-t * 200), at + 0.05, g * 0.7, 0.1)
    tick(at, g * 0.5, True)


def wind(at, d=1.0, g=0.12, pan=0.0):
    t = t_(d)
    fr = 500 + 400 * np.sin(np.pi * t / d)
    sfx(bp(noise(d), 300, 1400) * np.sin(np.pi * t / d) ** 1.5 * (0.7 + 0.3 * np.sin(2 * np.pi * 3 * t)), at, g, pan)


def crack(at, g=0.3, pan=0.0):
    thump(at, g * 0.7)
    for k in range(4):
        d = 0.04; sfx(bp(noise(d), 2000, 7000) * np.exp(-t_(d) * 80), at + k * 0.03, g * (1 - 0.2 * k), pan)
    freeze(at + 0.03, g * 0.4)


def teeth(t0, d=0.8, g=0.06, pan=0.0):
    k = int(d / 0.07)
    for i in range(k):
        dd = 0.02; sfx(bp(noise(dd), 2500, 6000) * np.exp(-t_(dd) * 200), t0 + i * 0.07, g * (0.7 + 0.3 * (i % 2)), pan)


def dryer(at, d=2.3, g=0.08):
    t = t_(d)
    w = bp(noise(d), 500, 3000) * 0.6 + 0.3 * np.sin(2 * np.pi * 180 * t) + 0.15 * np.sin(2 * np.pi * 360 * t)
    sfx(lp(w, 4000) * adsr(d, 0.15, 0.2), at, g, -0.2)


def drip(at, g=0.07, pan=0.0, m=88):
    sfx(glide(900 + 60 * (m - 88), 1500, 0.06) * adsr(0.06, 0.002, 0.04), at, g, pan)



def plop(at, g=0.12, f0=520, pan=0.0):
    """soft marshmallow plop into cocoa: short falling bubble + tiny thud"""
    d = 0.14; t = t_(d)
    sfx(glide(f0, f0 * 0.45, d, 0.6) * np.exp(-t * 22), at, g, pan)
    sfx(lp(noise(0.05), 900) * np.exp(-t_(0.05) * 60), at, g * 0.4, pan)


def hum(t0, k=4, g=0.04):
    for j, m in enumerate((72, 74, 76, 74, 72, 69)[:k]):
        sfx(lp(tone(NOTE(m), 0.28, 0.03, 0.1, (1.0, 0.3)), 2500), t0 + j * 0.3, g, -0.4)




def splurt(at, g=0.2, pan=0.0):
    d = 0.35; t = t_(d)
    sq = lp(noise(d), 1200) * (0.5 + 0.5 * np.sin(2 * np.pi * 22 * t)) * np.exp(-t * 7)
    sfx(lp(glide(420, 160, d, 0.6) * adsr(d, 0.005, 0.15) + 0.7 * sq, 3000), at, g, pan)


def ping(at, g=0.14, pan=0.2):
    sfx(glide(1200, 2400, 0.08) * adsr(0.08, 0.002, 0.05), at, g * 0.5, pan)
    bell(at + 0.02, 98, g, pan)


def comb_snd(t0, k=6, g=0.05):
    for j in range(k):
        d = 0.12; t = t_(d)
        sfx(bp(noise(d), 2500, 7000) * (0.5 + 0.5 * np.sin(2 * np.pi * 120 * t)) * np.sin(np.pi * t / d), t0 + j * 0.19, g, (-0.2, 0.2)[j % 2])


# ------------------------------------------------------------------ sledding effects
def huff(at, g=0.07, f0=700, pan=-0.2):
    """one tired breath: short breathy noise burst"""
    d = 0.22; t = t_(d)
    sfx(bp(noise(d), f0, f0 * 3.5) * np.sin(np.pi * t / d) ** 1.5, at, g, pan)


def breaths(t0, t1, gap=0.42, g=0.07, f0=700, pan=-0.2):
    t = t0; j = 0
    while t < t1:
        huff(t, g * (1.0 if j % 2 == 0 else 0.7), f0 * (1.0 if j % 2 == 0 else 1.15), pan); t += gap; j += 1


def steps(t0, t1, gap=0.5, g=0.07, pan=-0.2):
    t = t0; j = 0
    while t < t1:
        d = 0.09; tt = t_(d)
        sfx(lp(bp(noise(d), 600, 3000), 3500) * np.exp(-tt * 30), t, g * (0.8 + 0.2 * (j % 2)), pan + 0.1 * (j % 2)); t += gap; j += 1


def scrape_long(at, d=1.4, g=0.1, pan=0.0):
    """sled runners hissing over snow"""
    t = t_(d)
    w = bp(noise(d), 400, 2500) * (0.75 + 0.25 * np.sin(2 * np.pi * 11 * t)) * adsr(d, 0.08, 0.3)
    sfx(lp(w, 3000), at, g, pan)


def wheee(at, d=0.8, g=0.08, f0=560, pan=0.0):
    t = t_(d)
    fr = f0 * (1 + 0.9 * (t / d) ** 0.6) * (1 + 0.04 * np.sin(2 * np.pi * 7 * t))
    ph = 2 * np.pi * np.cumsum(fr) / SR
    sfx(lp(np.sin(ph) + 0.3 * np.sin(2 * ph), 3000) * adsr(d, 0.03, 0.25), at, g, pan)


def skid(at, g=0.12, pan=0.2):
    d = 0.4; t = t_(d)
    sfx(lp(bp(noise(d), 500, 2500), 3000) * np.exp(-t * 6), at, g, pan)
    crunch(at + 0.05, g * 0.5)


# ------------------------------------------------------------------ tape effects
def rip(at, d=0.6, g=0.14, pan=0.0, seed=1):
    """sticky tape peeling: crackly band noise with fast random amplitude flutter"""
    r = np.random.default_rng(seed); t = t_(d)
    flut = np.repeat(r.uniform(0.2, 1.0, int(d * 120) + 2), int(SR / 120) + 1)[:len(t)]
    w = bp(noise(d), 1200, 5500) * flut * np.minimum(1, t / 0.02) * np.minimum(1, (d - t) / 0.06)
    sfx(lp(w, 7000), at, g, pan)


def thwap(at, g=0.3, pan=0.0):
    d = 0.18; t = t_(d)
    sfx(lp(noise(d), 2500) * np.exp(-t * 30), at, g, pan)
    sfx(glide(500, 180, 0.12) * np.exp(-t_(0.12) * 25), at, g * 0.5, pan)
    thump(at, g * 0.5)


def buzz(at, g=0.08):
    d = 0.32; t = t_(d)
    w = sum(np.sin(2 * np.pi * 150 * k * t) / k for k in range(1, 7))
    sfx(lp(w, 1800) * adsr(d, 0.01, 0.06), at, g, 0.1)


def splat(at, g=0.4, pan=0.0):
    whump(at, g)
    d = 0.35; s = lp(noise(d), 2500) * np.exp(-t_(d) * 11)
    sfx(s, at + 0.01, g * 0.5, pan)
    crunch(at + 0.03, g * 0.4)


def twang(at, g=0.2):
    boing(at, g, 150)
    d = 0.5; t = t_(d)
    sfx(np.sin(2 * np.pi * (180 + 40 * np.sin(2 * np.pi * 9 * t)) * t) * np.exp(-t * 6), at, g * 0.5, 0.2)


def slam(at, g=0.4, pan=0.2):
    thump(at, g); crack(at, g * 0.5, pan)


def vroom(at, d=1.1, g=0.08, pan=0.0):
    t = t_(d); fr = 90 + 50 * np.sin(2 * np.pi * 1.4 * t) + 40 * t
    w = np.sin(2 * np.pi * np.cumsum(fr) / SR) + 0.4 * np.sin(2 * np.pi * np.cumsum(fr * 2) / SR)
    sfx(lp(w, 1800) * adsr(d, 0.05, 0.2), at, g, pan)


def wriggle(t0, t1, g=0.06):
    t = t0; j = 0
    while t < t1:
        rustle(t, 0.16, g * (0.8 + 0.2 * (j % 2)), (-0.3, 0.3)[j % 2]); t += 0.13; j += 1


def hook_snd(t0):
    click(t0, 0.12); whoosh(t0, 0.2, 0.08, True, 0.2)
    chatter(t0 + 0.05, 3, 0.09, 330, 0.3); tom(t0 + 0.1, 120, 0.2)
    for j in range(4):
        boing(t0 + 0.15 + j * 0.66, 0.05, 380 + 30 * (j % 2))
    bark(t0 + 0.8, 0.07, 640, -0.4, True)
    chatter(t0 + 1.2, 3, 0.08, 300, 0.3)


fr = F
hook_snd(0)
# 5 MINUTES EARLIER: Christmas card photo -> EASY
whoosh(fr(66), 0.25, 0.12, True, -0.2); click(fr(66), 0.1)
click(fr(70), 0.1); chatter(fr(71), 4, 0.07, 860, -0.4); fl_click(fr(80), 0.08)
shing(fr(110), 0.14); click(fr(112), 0.1); chatter(fr(113), 3, 0.07, 320, 0.25); sparkle_up(fr(114), 0.05)
blip(fr(132), 500, 800, 0.12, 0.06, -0.2)
# montage #1 THE TREAT
whoosh(fr(160), 0.25, 0.12, True, 0.2); click(fr(160), 0.1)
chatter(fr(162), 3, 0.06, 360, 0.2); tiptoe(fr(162), 3, 0.04)
crunch(fr(172), 0.28); click(fr(172), 0.1); crunch(fr(176), 0.15); crunch(fr(180), 0.12)
whoosh(fr(182), 0.4, 0.16, True, -0.5); click(fr(183), 0.06)
click(fr(192), 0.12); bzzt(fr(192), 0.35, 0.06)
# #2 THE DIVE
whoosh(fr(206), 0.25, 0.12, True, -0.2); click(fr(206), 0.1)
chatter(fr(208), 3, 0.08, 300, -0.3)
whoosh(fr(210), 0.5, 0.15, True, 0.3); boing(fr(214), 0.1, 420)
slam(fr(228), 0.4, 0.4); click(fr(228), 0.1)
thump(fr(232), 0.14); thump(fr(236), 0.1); plink(fr(234), 86, 0.06, 0.4); plink(fr(238), 91, 0.05, -0.2)
click(fr(240), 0.12); bzzt(fr(240), 0.35, 0.06)
# #3 GOT HIM -> shake shake -> on Dad's head
whoosh(fr(252), 0.25, 0.12, True, 0.2); click(fr(252), 0.1)
chatter(fr(254), 4, 0.08, 340, 0.3); sparkle_up(fr(256), 0.04)
click(fr(266), 0.1)
for j in range(5):
    whoosh(fr(266) + j * 0.1, 0.1, 0.07, j % 2 == 0, (-0.5, 0.5)[j % 2]); rattle(fr(266) + j * 0.1, 0.1, 0.03, 0.0, j)
whoosh(fr(276), 0.3, 0.12, True, 0.3); flop(fr(285), 1, 0.16)
giggle(fr(283), 0.05)
click(fr(288), 0.12); bzzt(fr(288), 0.35, 0.06)
# insert: streeetch -> SNAP
whoosh(fr(300), 0.25, 0.12, True, -0.2)
stretch(fr(303), 1.1, 0.1, 0.0); click(fr(304), 0.08)
thwap(fr(338), 0.22, 0.0); boing(fr(339), 0.1, 240); click(fr(339), 0.1)
# close-up: Fine... YOU WIN!!
whoosh(fr(360), 0.25, 0.14, True, 0.0); click(fr(362), 0.1); huff(fr(363), 0.06, 520, 0.0); huff(fr(372), 0.05, 560, 0.0)
rise(fr(376), 0.4, 0.05)
click(fr(388), 0.12); tom(fr(388), 95, 0.32); chatter(fr(388), 4, 0.1, 300, 0.0)
# twist: FWIP -> lands -> perk -> trot -> wriggle -> pops out -> SAY CHEESE -> FLASH
whoosh(fr(420), 0.25, 0.12, True, 0.2)
whoosh(fr(428), 0.22, 0.16, True, 0.3); click(fr(428), 0.1)
whoosh(fr(446), 0.15, 0.06, False, -0.1); flop(fr(454), 1, 0.14)
click(fr(448), 0.08); chatter(fr(449), 4, 0.06, 360, 0.3); huff(fr(452), 0.05, 520, 0.3)
blip(fr(462), 600, 1300, 0.12, 0.1, -0.3); click(fr(462), 0.08)
tiptoe(fr(462), 4, 0.05)
click(fr(478), 0.08); wriggle(fr(478), fr(500), 0.07)
pop_snd(fr(500), 0.14); shing(fr(502), 0.12); thump(fr(502), 0.2); sting(fr(502), 0.14, (60, 64, 67, 72))
click(fr(506), 0.1); chatter(fr(507), 4, 0.07, 330, 0.3)
pop_snd(fr(512), 0.06); click(fr(518), 0.1); chatter(fr(519), 3, 0.06, 880, -0.4)
flash_snd(fr(524), 0.26)
# the Christmas card
whoosh(fr(540), 0.25, 0.12, True, -0.2); click(fr(542), 0.1)
sparkle_up(fr(543), 0.06); bell(fr(546), 84, 0.06, -0.2); bell(fr(550), 88, 0.05, 0.2); bell(fr(554), 91, 0.05, 0.0)
bark(fr(560), 0.08, 620, -0.2, True)
# ...fine. MY turn. -> loop
whoosh(fr(590), 0.25, 0.12, True, 0.2); click(fr(593), 0.1); chatter(fr(594), 2, 0.06, 280, 0.3)
click(fr(612), 0.1); chatter(fr(613), 3, 0.07, 330, 0.3); stretch(fr(616), 0.5, 0.07, 0.2)
flop(fr(624), 1, 0.12); boing(fr(626), 0.06, 320)
whoosh(fr(640), 0.25, 0.12, True, 0.2)
hook_snd(fr(642))
# ------------------------------------------------------------------ mix: clean-up, reverb, master
SFX[:] = np.stack([lp(SFX[:, c], 9000, 4) for c in range(2)], 1)
dry = SFX.copy()
ir_t = t_(0.9)
ir = [lp(rng.normal(0, 1, len(ir_t)), 4000) * np.exp(-ir_t * 6) for _ in range(2)]
wet = np.stack([fftconvolve(dry[:, c], ir[c])[:n] for c in range(2)], 1)
wet *= 0.12 * np.abs(dry).max() / (np.abs(wet).max() + 1e-9)
mix = dry + wet
mix -= mix.mean(0)
pk = np.abs(mix).max()
mix = mix / pk
mix = np.where(np.abs(mix) > 0.7, np.sign(mix) * (0.7 + 0.3 * np.tanh((np.abs(mix) - 0.7) / 0.3)), mix)
mix = mix / np.abs(mix).max() * 0.89
fade = int(0.03 * SR)
mix[:fade] *= np.linspace(0, 1, fade)[:, None]; mix[-int(0.1 * SR):] *= np.linspace(1, 0, int(0.1 * SR))[:, None]
with wave.open('out/dog_sweater_audio.wav', 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((mix * 32767).astype(np.int16).tobytes())
print('ok')
