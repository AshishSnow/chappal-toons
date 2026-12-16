"""Sound for loud_whisper (scenes179): synth SFX, one per on-screen moment, with
light stereo room reverb, soft-knee limiting + the original score from music.py, ducked under the SFX."""
import numpy as np, wave
from scipy.signal import butter, sosfilt, fftconvolve

SR = 44100
DUR = 24.0
n = int(SR * DUR)
rng = np.random.default_rng(179)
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


# ------------------------------------------------------------------ new cues for this short
def ring(at, d=0.9, g=0.08, pan=-0.2):
    """phone ring: soft two-tone trill (sines, warbled)"""
    t = t_(d)
    w = 0.6 * np.sin(2 * np.pi * 1180 * t) + 0.4 * np.sin(2 * np.pi * 1480 * t)
    w *= 0.55 + 0.45 * np.sign(np.sin(2 * np.pi * 18 * t)) * 0.0 + 0.45 * np.sin(2 * np.pi * 18 * t)
    sfx(lp(w * adsr(d, 0.01, 0.08), 5000), at, g, pan)


def clang(at, g=0.12, f0=520, pan=0.2):
    """pot hit with a spoon: inharmonic metal partials + short noise tick"""
    d = 0.6; t = t_(d)
    w = sum(a * np.sin(2 * np.pi * f0 * r * t) * np.exp(-t * dk) for a, r, dk in ((1, 1, 7), (0.6, 2.76, 9), (0.4, 5.4, 12), (0.25, 8.9, 16)))
    w += lp(noise(d), 4000) * np.exp(-t * 60) * 0.5
    sfx(lp(w, 7000), at, g, pan)


def cricket(t0, k=3, g=0.03, pan=0.4):
    for j in range(k):
        d = 0.16; t = t_(d)
        w = np.sin(2 * np.pi * 4300 * t) * (0.5 + 0.5 * np.sin(2 * np.pi * 45 * t)) * adsr(d, 0.01, 0.05)
        sfx(lp(w, 6000), t0 + j * 0.42, g, pan)


def boop(at, g=0.12):
    sfx(tone(660, 0.16, 0.004, 0.1, (1.0, 0.2)), at, g)
    sfx(tone(440, 0.22, 0.004, 0.15, (1.0, 0.2)), at + 0.1, g * 0.9)


def mom_mom(t0, k=6, g=0.07, f0=420, pan=0.25):
    """kid's insistent 'MOM. MOM.' - short bright vocal-ish blips"""
    for j in range(k):
        f = f0 * (1 + 0.06 * (j % 3))
        blip(t0 + j * 0.27, f * 1.4, f, 0.12, g, pan)



def fwoomp(at, d=0.7, g=0.16, pan=0.0):
    """inflating whoosh: rising filtered noise + low swell"""
    t = t_(d)
    s = bp(noise(d), 200, 1600) * (t / d) ** 0.6 * np.exp(-np.maximum(t - d * 0.8, 0) * 20)
    sfx(s, at, g, pan)
    sfx(np.sin(2 * np.pi * np.cumsum(70 + 90 * t / d) / SR) * adsr(d, 0.05, 0.15), at, g * 0.8, pan)


def deflate(at, d=1.0, g=0.08, pan=0.0):
    """pffff: falling hiss"""
    t = t_(d)
    s = bp(noise(d), 600, 3000) * np.exp(-t * 1.5) * adsr(d, 0.03, 0.2)
    sfx(s, at, g, pan)
    sfx(np.sin(2 * np.pi * np.cumsum(260 - 160 * t / d) / SR) * adsr(d, 0.02, 0.2) * 0.4, at, g * 0.6, pan)


def fan_hum(t0, d, g=0.035):
    t = t_(d)
    w = sum(np.sin(2 * np.pi * 120 * k * t) / k for k in (1, 2, 3)) + 0.4 * lp(noise(d), 900)
    sfx(lp(w, 1500) * adsr(d, 0.1, 0.2), t0, g, 0.25)


# ------------------------------------------------------------------ new cues for this video
def hiss(at, d=0.35, g=0.12, pan=0.0, lo=2000, hi=7000):
    t = t_(d)
    sfx(bp(noise(d), lo, hi) * np.exp(-t * 4) * adsr(d, 0.005, 0.1), at, g, pan)


def beep(at, fq=2600, g=0.06, d=0.12, pan=-0.3):
    sfx(lp(np.sign(np.sin(2 * np.pi * fq * t_(d))) * 0.5 + np.sin(2 * np.pi * fq * t_(d)), 6000) * adsr(d, 0.004, 0.02), at, g, pan)


def cough(at, g=0.1, f0=300, pan=0.1):
    for j in range(2):
        d = 0.14; t = t_(d)
        s = bp(noise(d), f0, f0 * 5) * np.exp(-t * 18) + 0.3 * np.sin(2 * np.pi * f0 * 0.6 * t) * np.exp(-t * 20)
        sfx(s, at + 0.17 * j, g * (1 - 0.3 * j), pan)


def crackle(t0, t1, g=0.03, pan=0.15):
    k = int((t1 - t0) * 9)
    for j in range(k):
        at = t0 + rng.uniform(0, t1 - t0)
        d = 0.02; sfx(bp(noise(d), 1500, 6000) * np.exp(-t_(d) * 200), at, g * rng.uniform(0.4, 1), pan + rng.uniform(-0.2, 0.2))
    t = t_(t1 - t0)
    sfx(lp(noise(t1 - t0), 400) * adsr(t1 - t0, 0.3, 0.3), t0, g * 0.6, pan)


def blow(at, d=0.4, g=0.07, pan=0.1):
    t = t_(d)
    sfx(bp(noise(d), 300, 1500) * np.sin(np.pi * t / d) ** 1.5, at, g, pan)


def squeak(at, g=0.07, f0=1300, pan=-0.1):
    d = 0.14
    sfx(lp(tone(1, d) * 0, 9000) + np.sin(2 * np.pi * np.cumsum(np.linspace(f0, f0 * 1.35, int(SR * d))) / SR) * adsr(d, 0.01, 0.06), at, g, pan)


def zipper(at, d=0.45, g=0.1, pan=0.0):
    k = int(d * 34)
    for j in range(k):
        sfx(bp(noise(0.012), 2500 + 60 * j, 6000 + 60 * j) * adsr(0.012, 0.001, 0.008), at + j * d / k, g, pan)


def grunt(at, g=0.08, f0=210, pan=-0.2):
    d = 0.3
    sig = bp(noise(d), f0, f0 * 4) * adsr(d, 0.02, 0.15) + 0.3 * tone(f0, d, 0.02, 0.15)
    sfx(sig, at, g, pan)


def airplane(at, d=1.0, g=0.06, pan=0.0):
    t = t_(d); fr = 620 + 140 * np.sin(2 * np.pi * 1.2 * t)
    sfx(lp(np.sin(2 * np.pi * np.cumsum(fr) / SR) + 0.3 * np.sin(4 * np.pi * np.cumsum(fr) / SR), 2500) * adsr(d, 0.08, 0.2), at, g, pan)


def mm_mm(at, g=0.07):
    for j, f0 in enumerate((260, 200)):
        sfx(lp(tone(f0, 0.2, 0.02, 0.08, harm=(1, 0.5, 0.25)), 1500), at + 0.24 * j, g, -0.1 + 0.2 * j)


def sniff(at, g=0.07, pan=0.2):
    for j in range(2):
        hiss(at + 0.16 * j, g, pan, 0.1)


def hook_snd(t0):
    click(t0, 0.12)
    creak(t0 + 0.05, 0.6, 0.07); creak(t0 + 1.0, 0.5, 0.06)
    grunt(t0 + 0.2, 0.06, 240, -0.1); grunt(t0 + 1.1, 0.06, 220, 0.1)
    breaths(t0 + 0.5, t0 + 1.9, 0.42, 0.04, 680, -0.1)




def bounce(at, g=0.1, pan=-0.3, f0=230):
    boing(at, g, f0)


def hook_snd3(t0):
    """the kid bouncing on the bed: a springy boing on every landing, pitch varied"""
    for i in range(6):
        lf = i * math.pi / 0.32
        if lf > 58:
            break
        bounce(t0 + lf / 30.0, 0.09 + 0.01 * (i % 2), -0.3, 200 + 25 * ((i * 3) % 4))
    click(t0, 0.12)


import math
import math
fr = F


def pinch_snd(at, g=1.0, pan=0.2, f0=1300):
    """rubbery cheek pull: short stretch + squeak + soft thump"""
    stretch(at, 0.45, 0.09 * g, pan); squeak(at + 0.05, 0.07 * g, f0, pan); thump(at, 0.22 * g)


def shh(at, d=0.7, g=0.07, pan=0.3):
    t = t_(d)
    sfx(bp(noise(d), 2500, 6000) * np.minimum(1, t / 0.08) * np.minimum(1, (d - t) / 0.2), at, g, pan)

def alarm(f0, f1, step=12, g=0.045, fq=3000, pan=0.25):
    i = 0
    for at in range(f0, f1, step):
        beep(fr(at), fq + 60 * (i % 3), g * (1 + 0.1 * (i % 2)), 0.1, pan + 0.05 * ((i % 3) - 1))
        i += 1


def flaps(f0, f1, step, g=0.08, pan=0.2):
    for i, at in enumerate(range(f0, f1, step)):
        whoosh(fr(at), 0.18, g + 0.01 * (i % 3), i % 2 == 0, pan - 0.3 * (i % 2))


def drums(f0, f1, rate, lf0=0.0, g=0.11, f_base=150, muffled=False, pan=-0.15):
    """a tom on every stick hit: hits where |sin(lf*rate)| peaks, lf = (frame - f0) + lf0; alternating sticks"""
    k = 0
    while True:
        lf = (math.pi / 2 + k * math.pi) / rate
        fr_ = f0 + lf - lf0
        if fr_ >= f1:
            break
        if fr_ >= f0:
            fq = f_base * (1.0 + 0.08 * ((k * 3) % 4) - 0.1 * (k % 2))
            if muffled:
                d = 0.16; t = t_(d)
                sfx(lp(np.sin(2 * np.pi * 90 * t) * np.exp(-t * 25) + 0.4 * lp(noise(d), 500) * np.exp(-t * 40), 600), fr(fr_), g * 0.7, pan)
            else:
                tom(fr(fr_), fq, g * (0.85 + 0.15 * (k % 2)), pan + 0.15 * (k % 2))
        k += 1


def clangs(f0, f1, rate=0.9, g=0.1, pan=0.0):
    """two spoons on the pot: a clang each time a spoon swing peaks"""
    i = 0
    for ph, sd in ((0.0, 1), (math.pi, -1)):
        k = 0
        while True:
            c = (math.pi / 2 - ph + 2 * math.pi * k) / rate
            if f0 + c >= f1:
                break
            if c >= 0:
                clang(fr(f0 + c), g * (0.9 + 0.1 * (k % 2)), 520 + 40 * ((k + i) % 3) - 30 * (sd < 0), 0.3 * sd)
            k += 1
        i += 1


def toot(at, d=0.5, g=0.1, f0=466):
    """little brass toot"""
    t = t_(d)
    f = f0 * (1 + 0.02 * np.sin(2 * np.pi * 6 * t))
    ph = 2 * np.pi * np.cumsum(f) / SR
    w = sum(a * np.sin(ph * h) for a, h in ((1, 1), (0.6, 2), (0.45, 3), (0.3, 4), (0.15, 5)))
    sfx(lp(w * adsr(d, 0.03, 0.12), 3000), at, g, 0.2)




# ------------------------------------------------------------------ new cues for this short
def meow(at, g=0.1, f0=520, pan=0.3, d=0.55):
    tt = t_(d)
    f = f0 + 0.8 * f0 * np.sin(np.pi * np.minimum(1, tt / d)) ** 1.5 + 12 * np.sin(2 * np.pi * 7 * tt)
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = (np.sin(ph) + 0.5 * np.sin(2 * ph) + 0.25 * np.sin(3 * ph)) * np.minimum(1, tt / 0.04) * np.exp(-np.maximum(0, tt - 0.35) * 12)
    sfx(lp(x, 4000), at, g, pan)


def cat_yawn(at, g=0.08, pan=0.3):
    d = 1.0; tt = t_(d)
    f = 700 - 380 * (tt / d) + 40 * np.sin(2 * np.pi * 4 * tt)
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = (np.sin(ph) + 0.4 * np.sin(2 * ph)) * np.minimum(1, tt / 0.1) * np.minimum(1, (d - tt) / 0.3)
    sfx(lp(x, 3000), at, g, pan)


def crinkle(t0, d=1.0, g=0.07, pan=0.3, seed=5):
    r = np.random.default_rng(seed)
    for k in range(int(d * 22)):
        at = t0 + r.uniform(0, d)
        dd = 0.02 + r.uniform(0, 0.03)
        sfx(bp(noise(dd), 2500, 8000) * adsr(dd, 0.002, dd * 0.7), at, g * r.uniform(0.5, 1.0), pan + r.uniform(-0.1, 0.1))


def bag_shake(t0, d=1.0, g=0.08, pan=-0.2):
    for i, k in enumerate(np.arange(0, d, 0.13)):
        rattle(t0 + k, 0.1, g * (1 + 0.15 * (i % 2)), pan, seed=i)


def psst(at, g=0.06, pan=-0.1):
    for k in range(2):
        d = 0.16; tt = t_(d)
        sfx(bp(noise(d), 3000, 7000) * np.minimum(1, tt / 0.01) * np.exp(-tt * 14), at + 0.24 * k, g, pan)


def scramble(t0, d=0.5, g=0.06, pan=0.3):
    for i, k in enumerate(np.arange(0, d, 0.05)):
        rustle(t0 + k, 0.04, g * (0.7 + 0.3 * (i % 2)), pan + 0.1 * ((i % 3) - 1))


fr = F


# ------------------------------------------------------------------ cues (dad_spot)
def purr(t0, d=1.0, g=0.06, pan=0.2):
    tt = t_(d)
    am = 0.55 + 0.45 * np.sin(2 * np.pi * 24 * tt)
    x = lp(noise(d), 260) * am * np.minimum(1, tt / 0.1) * np.minimum(1, (d - tt) / 0.2)
    sfx(x / (np.abs(x).max() + 1e-9), t0, g, pan)


def hiss(at, g=0.14, pan=0.0, d=0.6):
    tt = t_(d)
    x = bp(noise(d), 2500, 9000) * np.minimum(1, tt / 0.02) * np.exp(-tt * 3)
    sfx(x / (np.abs(x).max() + 1e-9), at, g, pan)


def ding_dong(at, g=0.14):
    bell(at, 79, g, 0.2); bell(at + 0.35, 75, g, 0.2)


def shout_cue(at, g=0.07):
    click(at, 0.12); horn(at, 0.5, g)

# ------------------------------------------------------------------ new cues + timeline (one_spoon)
def gong_snd(at, g=0.4):
    """big brass gong: inharmonic partials that bloom + shimmer, long decay"""
    d = 2.6; t = t_(d)
    w = np.zeros(len(t))
    for a, f, dk, bl in ((1.0, 98, 1.1, 0.005), (0.8, 147, 1.3, 0.02), (0.6, 211, 1.6, 0.05), (0.5, 287, 1.9, 0.09), (0.35, 391, 2.2, 0.13), (0.25, 523, 2.6, 0.17), (0.15, 742, 3.2, 0.2)):
        w += a * np.sin(2 * np.pi * f * t * (1 + 0.004 * np.exp(-t * 3))) * np.exp(-t * dk) * np.minimum(1, t / bl) * (1 + 0.15 * np.sin(2 * np.pi * (2.5 + f / 300) * t))
    w += 0.5 * bp(noise(d), 500, 3000) * np.exp(-t * 7)
    sfx(lp(w, 4500) * adsr(d, 0.002, 0.5), at, g / 2, -0.25)
    thump(at, g * 0.7)


def mega(t0, k=4, g=0.09, pan=-0.2):
    """megaphone honk: boxy band-limited buzz syllables (no voice)"""
    for j in range(k):
        d = 0.19; t = t_(d)
        f = (330, 390, 350, 300)[j % 4] * (1 + 0.03 * np.sin(2 * np.pi * 11 * t))
        ph = 2 * np.pi * np.cumsum(f) / SR
        w = sum(np.sin(h * ph) / h ** 0.7 for h in range(1, 8))
        sfx(bp(np.tanh(w), 500, 2600) * adsr(d, 0.012, 0.06), t0 + 0.23 * j, g, pan)


def pew(t0, k=3, g=0.05, pan=0.25):
    for j in range(k):
        sfx(lp(glide(1500 + 150 * (j % 3), 420, 0.13, 0.6) * adsr(0.13, 0.003, 0.06), 5000), t0 + 0.2 * j, g, pan + 0.1 * (j % 2))


def reply(at, g=0.07, up=True):
    """tiny deadpan two-note reply"""
    blip(at, 430, 400, 0.13, g, 0.2); blip(at + 0.17, 470, 620 if up else 380, 0.16, g, 0.2)


def knock(at, g=0.2):
    d = 0.1; t = t_(d)
    sfx(np.sin(2 * np.pi * 420 * t) * np.exp(-t * 60) + 0.5 * np.sin(2 * np.pi * 760 * t) * np.exp(-t * 80), at, g, 0.15)


def mmm(at, g=0.09, pan=0.25):
    """closed-mouth refusal: two nasal low-passed hums"""
    for j, (f0, d) in enumerate(((250, 0.16), (330, 0.42))):
        t = t_(d); ph = 2 * np.pi * np.cumsum(f0 * (1 + 0.05 * np.sin(2 * np.pi * 9 * t))) / SR
        sfx(lp(np.sin(ph) + 0.5 * np.sin(2 * ph) + 0.3 * np.sin(3 * ph), 900) * adsr(d, 0.02, 0.08), at + 0.21 * j, g, pan)


def achoo(at, g=0.4, pan=0.1):
    """sneeze: noisy blast with a falling formant + thump"""
    d = 0.55; t = t_(d)
    sfx((bp(noise(d), 700, 5000) * np.exp(-t * 7) + 0.6 * glide(620, 240, d, 0.6) * np.exp(-t * 9)) * np.minimum(1, t / 0.008), at, g * 0.6, pan)
    thump(at, g * 0.6); wind(at + 0.05, 0.6, g * 0.25, -pan)


def inhale(at, d=0.35, g=0.1, pan=0.1):
    t = t_(d); sfx(bp(noise(d), 500, 2400) * (t / d) ** 1.5 * adsr(d, 0.02, 0.03), at, g, pan)


def pound(f0, k=6, step=5, g=0.28, pan=0.3):
    """fists on a wooden door: low thud + woody knock, pitch varied per hit"""
    for q in range(k):
        at = fr(f0 + q * step)
        thump(at, g * (1.0 if q % 2 == 0 else 0.75)); knock(at, g * (0.9 + 0.1 * (q % 3)))
        d = 0.12; t = t_(d); sfx(np.sin(2 * np.pi * (170 + 14 * (q % 3)) * t) * np.exp(-t * 35), at, g * 0.7, pan)


def fizz(at, d=1.2, g=0.03, pan=-0.3, seed=1):
    """soap foam: many tiny bubble pops"""
    r = np.random.default_rng(seed)
    for q in range(int(d * 16)):
        drip(at + r.uniform(0, d), g * r.uniform(0.4, 1), pan + r.uniform(-0.3, 0.3), 88 + int(r.integers(0, 6)))


def duck_sq(at, g=0.1, pan=-0.1):
    squeak(at, g, 900, pan); squeak(at + 0.15, g * 0.8, 1150, pan)


def blub(at, g=0.2, pan=-0.3):
    for q, f in enumerate((330, 260, 390)):
        plop(at + 0.16 * q, g * (1 - 0.15 * q), f, pan)


def holler(at, d=0.9, f0=520, g=0.16, pan=0.1, k=4):
    """huge 'outdoor voice' (no words): buzzy vowel syllables with a moving formant + a room-shaking low boom"""
    dd = d / k
    for q in range(k):
        t = t_(dd * 1.05); f = f0 * (1, 1.12, 0.94, 1.2, 1.05, 0.9)[q % 6] * (1 + 0.05 * np.sin(2 * np.pi * 8 * t) - 0.12 * (t / dd) ** 2)
        ph = 2 * np.pi * np.cumsum(f) / SR
        w = sum(np.sin(h * ph) / h ** 0.8 for h in range(1, 9))
        sfx(bp(np.tanh(1.2 * w), 420, 2900) * adsr(dd * 1.05, 0.015, 0.06), at + q * dd, g, pan)
    thump(at, g * 1.8); wind(at + 0.02, d * 0.9, g * 0.5, -pan)


def papers_snd(at, d=0.9, g=0.09):
    rustle(at, d * 0.5, g, -0.3); rustle(at + d * 0.3, d * 0.6, g * 0.8, 0.3); crinkle(at + 0.1, d, g * 0.7, 0.0, 11)


def books_fall(f0, n=5, step=4, g=0.22, pan=0.0, seed=1):
    r = np.random.default_rng(seed)
    for q in range(n):
        at = fr(f0 + q * step + int(r.integers(0, 2))); thump(at, g * r.uniform(0.6, 1)); knock(at, g * r.uniform(0.4, 0.7)); flop(at + 0.02, 1, g * 0.35)


def shush(at, g=0.14, pan=0.35, d=0.75):
    shh(at, d, g, pan); shh(at + 0.05, d * 0.8, g * 0.5, -pan)


def hook_cues(t0):
    click(t0, 0.12); holler(t0 + 0.01, 1.35, 560, 0.17, 0.05, 6); papers_snd(t0 + 0.03, 1.1, 0.08); rattle(t0 + 0.1, 1.0, 0.07, 0.2, 2)


hook_cues(0.0)
click(fr(52), 0.1); shush(fr(52), 0.17, 0.35, 0.95)
# shot 2: #1 the whisper voice (SAY 98, INH 136, LIKE 152, SHH 192)
whoosh(fr(90), 0.3, 0.1, True, -0.2); click(fr(90), 0.1)
click(fr(98), 0.08); blip(fr(99), 430, 410, 0.14, 0.07, -0.3); blip(fr(106), 460, 400, 0.14, 0.06, -0.3); blip(fr(113), 400, 350, 0.2, 0.06, -0.3); reply(fr(124), 0.06, True)
inhale(fr(136), 0.5, 0.18, 0.1)
click(fr(152), 0.1); jolt(fr(152), 0.35); holler(fr(152), 1.05, 620, 0.24, 0.05, 3); papers_snd(fr(154), 1.0, 0.1); wheee(fr(153), 0.8, 0.07, 700, 0.3); rattle(fr(156), 0.9, 0.09, -0.2, 3)
clink(fr(178), 0.13, 92); books_fall(174, 4, 4, 0.22, 0.0, 4)
click(fr(192), 0.1); shush(fr(192), 0.17, 0.35, 0.85)
# shot 3: #2 a good book (SAY 228, DOM 260, THUNK 286, MEOW 296)
whoosh(fr(220), 0.3, 0.1, False, 0.2); click(fr(220), 0.1); purr(fr(220), 0.35, 0.08, -0.4)
click(fr(228), 0.1); holler(fr(228), 1.05, 540, 0.17, 0.4, 5); rattle(fr(229), 1.0, 0.11, 0.1, 5); pop_snd(fr(242), 0.08)
for q in range(7):
    at = fr(260 + int(q * 3.6) + 5); knock(at, 0.16 + 0.025 * q); thump(at, 0.12 + 0.03 * q); plop(at, 0.05, 330 + 30 * q, 0.5 - 0.14 * q)
click(fr(286), 0.1); thump(fr(286), 0.5); thwap(fr(286), 0.25, -0.4); boing(fr(288), 0.1, 280)
click(fr(296), 0.1); meow(fr(296), 0.2, 620, -0.35, 0.6)
# shot 4: #3 the apology (YELL 342)
whoosh(fr(328), 0.3, 0.1, True, -0.2); click(fr(328), 0.08); inhale(fr(330), 0.38, 0.16, 0.0)
click(fr(342), 0.1); jolt(fr(342), 0.35); holler(fr(342), 1.35, 600, 0.25, 0.0, 6); papers_snd(fr(343), 1.2, 0.1); rattle(fr(346), 1.1, 0.09, 0.2, 7); pop_snd(fr(356), 0.1)
# shot 5: the cocoa deal (SAY 406, INH 452, OK 480, FINALLY 512)
whoosh(fr(396), 0.25, 0.07, False, 0.2); books_fall(398, 2, 5, 0.12, 0.3, 6)
click(fr(406), 0.08); blip(fr(407), 400, 380, 0.16, 0.07, -0.3); blip(fr(415), 440, 380, 0.16, 0.06, -0.3); blip(fr(424), 380, 440, 0.22, 0.06, -0.3); sparkle_up(fr(422), 0.07)
inhale(fr(452), 0.85, 0.2, 0.1); teeth(fr(458), 0.6, 0.06, -0.3); squeak(fr(457), 0.05, 800, 0.4)
blip(fr(481), 900, 820, 0.07, 0.035, 0.1); blip(fr(486), 820, 900, 0.09, 0.035, 0.1); cricket(fr(494), 1, 0.025, 0.4)
click(fr(512), 0.1); huff(fr(512), 0.14, 480, 0.3); ping(fr(514), 0.1, 0.3); ping(fr(520), 0.07, -0.2)
# shot 6: RING RING (RING 558, HELLO 580, LIBRARY 618, CARD 626, SHH 662)
whoosh(fr(554), 0.25, 0.09, True, 0.2)
click(fr(558), 0.1); ring(fr(558), 0.32, 0.16, 0.1); ring(fr(569), 0.3, 0.16, 0.1)
click(fr(580), 0.1); jolt(fr(580), 0.4); holler(fr(580), 1.1, 300, 0.3, 0.15, 4); papers_snd(fr(582), 1.1, 0.11); rattle(fr(582), 1.1, 0.11, 0.0, 8); books_fall(588, 6, 4, 0.2, 0.0, 8)
click(fr(618), 0.1); jolt(fr(618), 0.45); holler(fr(618), 1.3, 320, 0.34, 0.15, 5); papers_snd(fr(620), 1.2, 0.12); rattle(fr(619), 1.2, 0.13, 0.0, 9); books_fall(624, 8, 4, 0.24, 0.0, 9); pop_snd(fr(626), 0.16)
click(fr(662), 0.09); shush(fr(662), 0.15, -0.1, 0.6); thump(fr(672), 0.15)
# loop
whoosh(fr(690), 0.3, 0.1, True, 0.2)
hook_cues(fr(692))
# ------------------------------------------------------------------ mix: clean-up, reverb, master
SFX[:] = np.stack([lp(SFX[:, c], 9000, 4) for c in range(2)], 1)
dry = SFX.copy()
ir_t = t_(0.9)
ir = [lp(rng.normal(0, 1, len(ir_t)), 4000) * np.exp(-ir_t * 6) for _ in range(2)]
wet = np.stack([fftconvolve(dry[:, c], ir[c])[:n] for c in range(2)], 1)
wet *= 0.12 * np.abs(dry).max() / (np.abs(wet).max() + 1e-9)
mix = dry + wet
import music
MUS = music.score(DUR, bpm=114,
                  stops=[(1.65, 2.6), (4.45, 5.1), (6.3, 7.1), (9.45, 10.3), (10.95, 11.4), (15.0, 17.0), (18.45, 19.3), (22.0, 22.95)],
                  minor=[(19.3, 22.0)], hits=[5.07, 9.53, 11.4, 19.33, 20.6], sting=17.07, sting_file='jingles_PIZZA04.wav')
MUS = music.duck(MUS, dry, depth_db=7)
mix = mix / (np.abs(mix).max() + 1e-9) + MUS * music.level_db(-5)
mix -= mix.mean(0)
pk = np.abs(mix).max()
mix = mix / pk
mix = np.where(np.abs(mix) > 0.7, np.sign(mix) * (0.7 + 0.3 * np.tanh((np.abs(mix) - 0.7) / 0.3)), mix)
mix = mix / np.abs(mix).max() * 0.89
fade = int(0.03 * SR)
mix[:fade] *= np.linspace(0, 1, fade)[:, None]; mix[-int(0.1 * SR):] *= np.linspace(1, 0, int(0.1 * SR))[:, None]
with wave.open('out/loud_whisper_audio.wav', 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((mix * 32767).astype(np.int16).tobytes())
