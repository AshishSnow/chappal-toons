"""Original comedy score generator for Chappal Toons Shorts (Dec 2026, replaces the old music-box bed()).
Everything is synthesised here (no samples from other creators), so there is no copyright claim risk.

Sound: bouncy 'sneaky family comedy' - plucked pizzicato/ukulele (Karplus-Strong), oom-pah tuba bass, glockenspiel
melody, finger snaps + shaker + soft kick. Arranged to the edit:
  stops   = [(t0, t1)]  music drops out (classic comedy 'stop' on a big gag), comes back on the beat after t1
  minor   = [(t0, t1)]  switch to the 'uh-oh' minor variant (for the twist)
  hits    = [t]         orchestral stab on a beat (impacts)
  sting   = t           a CC0 Kenney jingle (engine/sfx_lib) layered as the payoff
usage:
  import music
  mus = music.score(22.0, bpm=124, stops=[...], minor=[...], hits=[...], sting=15.0)   # (n, 2) float array, SR 44100
  mix = sfx + music.duck(mus, sfx, depth_db=6) * music.level_db(-15)
"""
import numpy as np, wave, os
from scipy.signal import butter, sosfilt

SR = 44100
HERE = os.path.dirname(os.path.abspath(__file__))
rng = np.random.default_rng(7)


def m2f(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def lp(x, fc, order=2):
    return sosfilt(butter(order, min(fc, SR / 2 - 100), 'low', fs=SR, output='sos'), x)


def hp(x, fc, order=2):
    return sosfilt(butter(order, fc, 'high', fs=SR, output='sos'), x)


def env(n, a, r):
    t = np.arange(n) / SR
    return np.minimum(1, t / max(a, 1e-4)) * np.exp(-t / max(r, 1e-4))


# ------------------------------------------------------------------ instruments
def pluck(m, d=0.35, bright=0.5, seed=0):
    """Karplus-Strong plucked string (pizzicato / ukulele)"""
    f = m2f(m); n = int(SR * d); p = max(2, int(SR / f))
    r = np.random.default_rng(seed)
    buf = r.uniform(-1, 1, p)
    buf = lp(buf, 1500 + 5000 * bright)
    out = np.zeros(n)
    dec = 0.996 - 0.002 * (1 - bright)
    for i in range(n):
        out[i] = buf[i % p]
        buf[i % p] = dec * 0.5 * (buf[i % p] + buf[(i + 1) % p])
    return out * env(n, 0.002, d * 0.5)


def tuba(m, d=0.22):
    """round brassy bass note: filtered saw with a little 'blat' at the start"""
    f = m2f(m); n = int(SR * d); t = np.arange(n) / SR
    ph = (f * t) % 1.0
    saw = 2 * ph - 1
    x = lp(saw, 500 + 900 * np.exp(-t[0]), 2) + 0.6 * np.sin(2 * np.pi * f * t)
    e = np.minimum(1, t / 0.012) * np.minimum(1, (d - t) / 0.05)
    blat = 1 + 0.6 * np.exp(-t / 0.03)
    return lp(x * e * blat, 900)


def glock(m, d=0.6):
    f = m2f(m); n = int(SR * d); t = np.arange(n) / SR
    x = sum(a * np.sin(2 * np.pi * f * r * t) * np.exp(-t * k) for a, r, k in ((1, 1, 4.5), (0.35, 2.76, 9), (0.12, 5.4, 16)))
    return x * np.minimum(1, t / 0.002)


def snap(d=0.08):
    n = int(SR * d); t = np.arange(n) / SR
    return hp(lp(rng.normal(0, 1, n), 5000), 1200) * np.exp(-t / 0.012)


def shaker(d=0.07):
    n = int(SR * d); t = np.arange(n) / SR
    return hp(rng.normal(0, 1, n), 5000) * np.minimum(1, t / 0.01) * np.exp(-t / 0.025)


def kick(d=0.22):
    n = int(SR * d); t = np.arange(n) / SR
    f = 50 + 90 * np.exp(-t / 0.03)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.08)


def load_wav(path):
    with wave.open(path) as w:
        a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
        ch = w.getnchannels(); sr = w.getframerate()
    a = a.reshape(-1, ch).mean(1)
    if sr != SR:
        a = np.interp(np.arange(0, len(a), sr / SR), np.arange(len(a)), a)
    return a


# ------------------------------------------------------------------ the tune
# key of F major; 2-bar phrases. chords as midi roots + triad
MAJ = [(53, (65, 69, 72)), (50, (62, 65, 69)), (46, (58, 62, 65)), (48, (60, 64, 67))]      # F  Dm  Bb  C
MIN = [(50, (62, 65, 69)), (46, (58, 62, 65)), (45, (57, 61, 64)), (50, (62, 65, 69))]      # Dm Bb  A   Dm  ('uh-oh')
# glock melody per bar (beat offsets in eighths, midi) - bouncy, question/answer
MEL_MAJ = [[(0, 77), (3, 76), (4, 74), (6, 72)], [(0, 74), (2, 77), (4, 81), (7, 79)],
           [(0, 77), (3, 74), (4, 70), (6, 72)], [(0, 76), (2, 79), (4, 72), (6, 79)]]
MEL_MIN = [[(0, 74), (4, 73), (6, 74)], [(0, 70), (4, 69)], [(0, 69), (2, 73), (4, 76)], [(0, 74), (6, 62)]]


def _in(t, spans):
    return any(a <= t < b for a, b in spans)


def score(dur, bpm=124, stops=(), minor=(), hits=(), sting=None, sting_file='jingles_PIZZA00.wav', seed=1):
    n = int(SR * dur)
    L = np.zeros(n); R = np.zeros(n)
    beat = 60.0 / bpm; e8 = beat / 2

    def put(x, at, g, pan=0.0):
        i = int(at * SR)
        if i < 0 or i >= n:
            return
        x = x[:n - i] * g
        L[i:i + len(x)] += x * np.sqrt(0.5 * (1 - pan)) * 1.414
        R[i:i + len(x)] += x * np.sqrt(0.5 * (1 + pan)) * 1.414

    bar = 4 * beat
    k = 0; t = 0.0
    while t < dur:
        mn = _in(t + 0.01, minor)
        root, tri = (MIN if mn else MAJ)[k % 4]
        mel = (MEL_MIN if mn else MEL_MAJ)[k % 4]
        for j in range(8):                       # eighth-note grid
            at = t + j * e8
            if at >= dur or _in(at, stops):
                continue
            sw = 0.035 if j % 2 else 0.0         # a little swing
            at += sw
            if j in (0, 4):                      # oom
                put(tuba(root - 12 + (7 if j == 4 and not mn else 0), 0.2), at, 0.55)
                put(kick(), at, 0.35)
            if j in (2, 6):                      # pah: plucked chord on the off-beat
                for q, m in enumerate(tri):
                    put(pluck(m, 0.25, 0.6, seed=seed + k * 8 + j + q), at + 0.006 * q, 0.22, -0.35 + 0.35 * q)
                put(snap(), at, 0.16, 0.3)
            put(shaker(), at, 0.025 + 0.01 * (j % 2 == 0), -0.4)
        for off, m in mel:                       # glock melody
            at = t + off * e8 + (0.035 if off % 2 else 0)
            if at < dur and not _in(at, stops):
                put(glock(m, 0.5), at, 0.16, 0.25)
                put(pluck(m - 12, 0.3, 0.8, seed=m), at, 0.08, 0.1)    # ukulele doubling an octave down
        t += bar; k += 1
    for h in hits:                               # stabs on impacts
        root, tri = MAJ[0]
        put(sum(pluck(m, 0.6, 1.0, seed=i) for i, m in enumerate(tri + (tri[0] + 12,))), h, 0.35)
        put(tuba(root - 12, 0.35), h, 0.7)
    if sting is not None:
        p = os.path.join(HERE, 'sfx_lib', sting_file)
        if os.path.exists(p):
            put(load_wav(p), sting, 0.6)
    out = np.stack([L, R], 1)
    out = np.stack([lp(out[:, c], 9000) for c in range(2)], 1)
    # short fades around each stop so it 'cuts' musically, not clicks
    for a, b in stops:
        for edge, up in ((a, False), (b, True)):
            i = int(edge * SR); w = int(0.03 * SR)
            if 0 < i < n - w:
                ramp = np.linspace(0, 1, w) if up else np.linspace(1, 0, w)
                out[i:i + w] *= ramp[:, None] if not up else 1
    return out / (np.abs(out).max() + 1e-9)


def level_db(db):
    return 10 ** (db / 20)


def duck(mus, sfx, depth_db=6.0, att=0.03, rel=0.25):
    """sidechain: pull the music down under the sound effects (from the SFX envelope)"""
    e = np.abs(sfx).max(1)
    a_c, r_c = np.exp(-1 / (att * SR)), np.exp(-1 / (rel * SR))
    env_ = np.zeros_like(e); v = 0.0
    # fast envelope follower (vectorised in blocks for speed)
    blk = 64
    for i in range(0, len(e), blk):
        x = e[i:i + blk].max()
        v = x + (v - x) * (a_c ** blk if x > v else r_c ** blk)
        env_[i:i + blk] = v
    env_ = env_ / (env_.max() + 1e-9)
    g = 1 - (1 - level_db(-depth_db)) * np.clip(env_ * 2.5, 0, 1)
    return mus * g[:, None]
