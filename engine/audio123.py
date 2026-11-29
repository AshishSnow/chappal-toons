"""SFX-only soundtrack for "Filming the School Concert" (22 s) - no music bed.
Everything is synthesised from sines and filtered noise (no square waves, no hard clipping):
  - gentle, rounded sound effects, low-passed to remove hiss
  - a light stereo room reverb, soft-knee limiting and peak normalising to -1 dBFS"""
import numpy as np, wave
from scipy.signal import butter, sosfilt, fftconvolve

SR = 44100
DUR = 22.0
n = int(SR * DUR)
rng = np.random.default_rng(123)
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


# ------------------------------------------------------------------ timeline (frames @30fps)
def hook_snd(t0):
    click(t0, 0.12); thump(t0, 0.16)
    sting(t0 + 0.05, 0.09, (60, 64, 67))
    sob(t0 + F(4), 3, 0.09, 680, 0.3)                 # "MY BABY!!"
    murmur(t0, 1.6, 0.035)
    sing(t0 + F(2), t0 + F(58), 0.03, 7)


hook_snd(0)
# SONG 1: everyone sings, ours waves
whoosh(F(60), 0.25, 0.14, True, -0.3)
blip(F(60), 600, 900, 0.08, 0.1, 0.0)               # SONG 1: pop
sing(F(62), F(122), 0.05, 2)
chatter(F(92), 4, 0.08, 860, -0.2)                  # "HI MOM!! HI!!"
for j in range(4):
    blip(F(96 + 7 * j), 1000 + 80 * (j % 2), 1200, 0.05, 0.04, -0.4)   # waving swishes
whoosh(F(122), 0.25, 0.12, True, 0.3)
sob(F(124), 4, 0.09, 640, 0.3)                      # "SO... TALENTED."
cheer(F(140), 1.0, 0.06)
# SONG 2: hat over the eyes -> BONK -> CRASH
whoosh(F(170), 0.25, 0.14, True, -0.3)
blip(F(170), 600, 900, 0.08, 0.1, 0.0)
sad_slide(F(172), 0.06)                              # hat slides down
sing(F(176), F(206), 0.035, 3)
chatter(F(182), 3, 0.07, 780, -0.3)                 # "WHO turned off the LIGHTS?"
tiptoe(F(186), 4, 0.05)
boing(F(210), 0.22, 300); thump(F(210), 0.25)       # BONK
thump(F(218), 0.4); crunch(F(218), 0.25); crunch(F(222), 0.2); cymbal(F(219), 0.07)  # CRASH
gasp(F(222), 0.08)
# the tall dad
whoosh(F(236), 0.25, 0.12, True, 0.3)
scrape(F(238), 0.1); rise(F(238), 0.4, 0.06)
chatter(F(244), 3, 0.07, 560, 0.3)                  # "...EXCUSE me?!"
scrape(F(260), 0.09); boing(F(262), 0.12, 380)      # onto the chair
chatter(F(264), 3, 0.08, 820, 0.3); sparkle_up(F(268), 0.04)   # "I GOT IT!!"
# close-up
whoosh(F(300), 0.25, 0.12, True, 0.0)
sob(F(303), 5, 0.08, 600, 0.0)
sparkle_up(F(336), 0.05); sting(F(337), 0.1, (64, 67, 71, 76))   # PURE GOLD
# at home
whoosh(F(370), 0.25, 0.14, True, -0.3)
chatter(F(372), 4, 0.07, 700, 0.0)                  # "Let's WATCH it!"
click(F(404), 0.16)                                  # *tap*
whoosh(F(430), 0.3, 0.14, True, 0.3)
sob(F(432), 4, 0.1, 680, 0.0)                        # her own "MY BABY!!" from the phone
jolt(F(444), 0.2); sad_slide(F(446), 0.1)            # PLOT TWIST
whoosh(F(520), 0.25, 0.12, True, -0.3)
chatter(F(522), 3, 0.07, 820, -0.3)                  # "...where am I?"
snort(F(552), 0.2); giggle(F(556), 0.05)
whoosh(F(580), 0.25, 0.12, True, 0.3)
thump(F(604), 0.18); chatter(F(604), 3, 0.08, 480, 0.0)   # "...NEXT YEAR."
hook_snd(F(630))
# ------------------------------------------------------------------ mix: clean-up, duck, reverb, master
SFX[:] = np.stack([lp(SFX[:, c], 9000, 4) for c in range(2)], 1)
dry = SFX.copy()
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
with wave.open('out/school_concert_audio.wav', 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((mix * 32767).astype(np.int16).tobytes())
print('ok')
