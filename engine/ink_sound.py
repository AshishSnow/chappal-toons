"""INK SOUND: better object sounds for the INK Shorts. exec() it after the shared tools of ink_whisper_audio.py + ink_voice.py.
  modal()   struck objects as a bank of inharmonic resonances + a contact click (bone, ceramic, wood, metal) - no sine beeps
  hit()     body impacts with harmonics at 120-500 Hz, so they are still heard on a phone speaker (which plays nothing under ~150 Hz)
  feet()    footsteps placed exactly where ink.body() plants the feet, from the same step phase as the drawing
  air()     whooshes that travel across the picture with their object
  flap() / breath() / creak()
  master()  two rooms (small / hall) with early reflections, glue compression so quiet details survive on a phone, soft limiter
Everything is placed by its x in the picture: level + tiny time difference between the ears; off-screen things get darker and quieter."""
import math
from scipy.ndimage import maximum_filter1d
N_ = n + 4 * SR; dryb = np.zeros((N_, 2)); room = np.zeros((N_, 2)); hall = np.zeros((N_, 2)); HALLX = 1e9
def place(y, t0, g, x, wet=.35, big=None):
    p = (x - V.spline(min(t0, T), V.CAMX)) / 560; off = max(0, abs(p) - 1.05)
    if off: g *= 1 / (1 + 1.3 * off); y = flt(y, max(700, 5000 / (1 + 2 * off)), 'low')
    p = max(-.75, min(.75, p)); a = (p + 1) * math.pi / 4; d = int(abs(p) * .0004 * SR); i = max(0, int(t0 * SR)); y = y[:N_ - i - 40]; k = len(y)
    L = y * g * math.cos(a) * 1.3; Rr = y * g * math.sin(a) * 1.3; il, ir_ = (i + d, i) if p > 0 else (i, i + d)
    dryb[il:il + k, 0] += L; dryb[ir_:ir_ + k, 1] += Rr; bus = hall if (x > HALLX if big is None else big) else room; w = wet * (1 + off); bus[il:il + k, 0] += w * L; bus[ir_:ir_ + k, 1] += w * Rr
def nz(d, lo, hi, sd=None): y = flt((rng if sd is None else np.random.default_rng(sd)).normal(0, 1, int(d * SR)), (lo, hi), 'band'); return y / (np.abs(y).max() + 1e-9)
MAT = dict(bone=((1, 2.42, 4.1, 6.3), (1, .55, .28, .1), 34), wood=((1, 1.9, 3.2, 4.7), (1, .6, .3, .12), 42), ceramic=((1, 1.62, 2.5, 3.4, 4.3), (1, .5, .42, .2, .1), 9), metal=((1, 2.76, 5.4), (1, .35, .12), 6), stone=((1, 1.5, 2.3, 3.9), (.8, 1, .5, .3), 60), skull=((1, 1.48, 2.2, 3.1, 4.6), (1, .8, .6, .3, .15), 13))
def modal(t0, mat, f, g, x, damp=1.0, click=.35, sd=0, wet=.35):
    R, A, k = MAT[mat]; r = np.random.default_rng(int(t0 * 997) + sd); q = tt(min(1.6, 7 / (k * damp))); y = np.zeros(len(q))
    for i, (a, b) in enumerate(zip(R, A)):
        fr = f * a * r.uniform(.97, 1.03)
        if fr < 7000: y += b * r.uniform(.7, 1.15) * np.sin(2 * np.pi * fr * q + r.uniform(0, 1)) * np.exp(-q * k * damp * (1 + .55 * i) * r.uniform(.85, 1.2))
    y *= np.minimum(1, q / .0012); m = int(.012 * SR); c_ = flt(r.normal(0, 1, m * 3), (500, 4200), 'band')[:len(q)] * np.exp(-np.arange(min(m * 3, len(q))) / SR * 260); y[:len(c_)] += click * c_ / (np.abs(c_).max() + 1e-9); place(y / (np.abs(y).max() + 1e-9), t0, g, x, wet)
def hit(t0, g, x, f=95, soft=.5, wet=.35, d=.4):
    """a body / heavy object landing: falling low tone, audible knock at 2-4x, a short thump of air"""
    q = tt(d); ph = 2 * np.pi * (f * q + f * .05 * (1 - np.exp(-q * 30))); y = np.sin(ph) * np.exp(-q * 11) + .7 * np.sin(2.1 * ph) * np.exp(-q * 19) + .45 * np.sin(3.3 * ph) * np.exp(-q * 30); m = nz(d, 140, 300 + 1100 * (1 - soft)) * np.exp(-q * 26); y = (y / 1.6 + .75 * m) * np.minimum(1, q / .003); place(np.tanh(1.5 * y) / 1.2, t0, g, x, wet)
def smp(name, t0, g, x, rate=1.0, lp=4500, wet=.3): place(flt(ken(name, rate), lp, 'low'), t0, g, x, wet)
def air(t0, d, g, x0, x1, lo=250, hi=1300, peak=.5, wet=.25):
    q = tt(d); u = q / d; env = np.where(u < peak, np.sin(np.pi / 2 * u / peak), np.cos(np.pi / 2 * (u - peak) / (1 - peak))) ** 2; a = nz(d, lo, hi * .6); b = nz(d, lo * 1.6, hi * 1.5); y = (a * (1 - env) + b * env) * env; k = 12; s = len(y) // k; w = np.bartlett(2 * s + 1)
    for j in range(k + 1): i0 = max(0, (j - 1) * s); i1 = min(len(y), (j + 1) * s); seg = y[i0:i1] * w[i0 - (j - 1) * s: i1 - (j - 1) * s]; place(seg, t0 + i0 / SR, g, x0 + (x1 - x0) * j / k, wet)
def feet(rate, t0, t1, xf, g, heavy=0.0, off=0.0):
    """the drawing plants a foot whenever step = pi/2 + k pi"""
    k = math.ceil(((t0 - off) * rate - math.pi / 2) / math.pi); j = 0
    while True:
        s = off + (math.pi / 2 + k * math.pi) / rate
        if s >= t1: break
        x = xf(s); e = g * (1 if j % 2 else .84) * rng.uniform(.9, 1.08); smp(f'footstep0{(j * 3) % 10}', s, e, x, (1.0 if heavy else 1.35) * rng.uniform(.95, 1.05), 3800); modal(s, 'stone', (210 if heavy else 380) * rng.uniform(.94, 1.06), e * .3, x, 1, .5)
        if heavy: hit(s, e * .55 * heavy, x, 105, .8, d=.2)
        k += 1; j += 1
def creak(t0, d, g, x, f0=150, f1=230):
    """stick-slip: a slow train of tiny knocks through a wooden body"""
    q = tt(d); fr = np.interp(q, [0, d * .6, d], [f0 * .12, f1 * .2, f0 * .1]); ph = np.cumsum(fr) / SR; tr = np.diff(np.floor(ph), prepend=0) * rng.uniform(.6, 1, len(q)); y = sum(a * flt(tr, (f * .93, f * 1.07), 'band') for f, a in ((f0 * 2.2, 1), (f1 * 3.1, .7), (f1 * 5, .3))); y *= np.sin(np.pi * q / d) ** .5; place(y / (np.abs(y).max() + 1e-9), t0, g, x)
def flap(t0, k, gap, g, x0, x1):
    for j in range(k): y = nz(.09, 220, 1500) * np.sin(np.pi * tt(.09) / .09) ** 1.5; place(y, t0 + gap * j, g * (1 - .6 * j / k), x0 + (x1 - x0) * j / k, .4)
def breath(t0, d, g, x, up=True, hi=1900):
    q = tt(d); u = q / d; a = nz(d, 350, 900); b = nz(d, 800, hi); m = u if up else 1 - u; place((a * (1 - m) + b * m) * (u ** 1.3 if up else (1 - u) ** 1.2) * np.minimum(1, (d - q) / .02) * np.minimum(1, q / .02), t0, g, x, .2)
def _ir(d, k, early, lp, sd):
    r = np.random.default_rng(sd); q = tt(d); o = []
    for c in range(2):
        y = flt(r.normal(0, 1, len(q)), lp, 'low', 1) * np.exp(-q * k) + .7 * flt(r.normal(0, 1, len(q)), 600, 'low') * np.exp(-q * k * .7); y[:int(.02 * SR)] *= np.linspace(0, 1, int(.02 * SR)); y /= np.sqrt((y ** 2).sum())
        for ms, a in early: y[int((ms + r.uniform(-2, 2)) * SR / 1000)] += a * r.choice((-1, 1)) * .35
        o.append(y)
    return np.stack(o, 1)
def master(path_, amb):
    def conv(b, ir): return np.stack([fftconvolve(b[:, c], ir[:, c])[:N_] for c in range(2)], 1)
    m = dryb + .45 * conv(room, _ir(.9, 7.5, ((9, 1), (17, .8), (28, .6)), 3800, 1)) + .3 * conv(hall, _ir(2.0, 3.6, ((21, 1), (37, .85), (58, .7), (83, .5)), 3000, 2)) + amb; m = m[:n]
    m = np.stack([flt(flt(m[:, c], 45, 'high'), 7500, 'low', 1) for c in range(2)], 1); m /= np.percentile(np.abs(m), 99.9)
    e = np.sqrt(flt((m ** 2).mean(1), 14, 'low', 1).clip(1e-9)); db = 20 * np.log10(e); gr = -np.maximum(0, db + 18) * .35; gr = flt(gr, 9, 'low', 1); m *= 10 ** (gr / 20)[:, None]             # glue: quiet gags come up, crashes stay in the room
    m *= 10 ** (3 / 20); pk = maximum_filter1d(np.abs(m).max(1), int(.006 * SR)); gl = np.minimum(1, .84 / (pk + 1e-9)); w = np.hanning(int(.006 * SR)); gl = np.convolve(gl, w / w.sum(), 'same'); m = np.clip(m * gl[:, None], -.9, .9); f_ = int(.1 * SR); m[-f_:] *= np.linspace(1, 0, f_)[:, None]
    with wave.open(path_, 'wb') as f: f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes((m * 32767).astype(np.int16).tobytes())
    S_ = np.abs(np.fft.rfft(m.mean(1))) ** 2; fr = np.fft.rfftfreq(len(m), 1 / SR); b = lambda lo, hi: round(100 * S_[(fr > lo) & (fr < hi)].sum() / S_.sum(), 1); print('share % <150:', b(20, 150), ' 150-600:', b(150, 600), ' 600-2k:', b(600, 2000), ' 2-5k:', b(2000, 5000)); print('rms/1.6s', [round(20 * np.log10(np.sqrt((m[int(a * SR):int((a + 1.6) * SR)] ** 2).mean()) + 1e-9)) for a in np.arange(0, T - 1, 1.6)])
