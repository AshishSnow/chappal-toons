"""Better mumble voices for the INK audio scripts (Dec 2026). exec() it right after the shared tools from
ink_whisper_audio.py: it replaces voice() with a version that sounds like talking, not a buzzer:
  - a consonant onset on most syllables (k/t/p bursts, s hiss, m/b hum) so the mumble has rhythm like words
  - the vowel glides in from a neutral mouth over ~50 ms instead of starting on a fixed filter
  - speech-like pitch: small rise into each syllable, falling phrase ends, slow drift, natural jitter
  - per-voice texture: low voices (Dad) get a subharmonic growl + rasp, high voices (kid) are bright and airy, Mom in between
  - legato: syllables overlap a little instead of stopping dead
Every syllable is also logged in LIPS (start, end, f0); dump it with dump_lips() so the picture can lip-sync."""
LIPS = []
_NEU = (500, 1500, 2500)
def _formant(src, F, size):
    return sum(a * flt(src, (f * size * .86, f * size * 1.16), 'band', 1) for a, f in zip((1, .7, .28), F))
def voice(t0, syl, f0, g, x, whisper=False, size=1.0):
    r = np.random.default_rng(int(t0 * 1000 + f0) % 99991)
    rough = .3 if f0 < 170 else .08 if f0 < 290 else .03; air = .05 if f0 < 170 else .09 if f0 < 290 else .12
    n_ = len(syl)
    for j, (v, st, d, p) in enumerate(syl):
        LIPS.append((t0 + st, t0 + st + d, f0))
        dd = d + .05; q = tt(dd); last = j == n_ - 1
        cont = 1 + .07 * np.sin(np.pi * np.minimum(q / d, 1)) - (.14 if last else .03) * np.minimum(q / d, 1) + .012 * np.sin(2 * np.pi * 5.3 * q + j)
        jit = 1 + .012 * (1 + 3 * rough) * flt(r.normal(0, 1, len(q)), 40, 'low') * 6
        f = f0 * p * cont * jit; ph = np.cumsum(f) / SR
        if whisper: src = r.normal(0, .5, len(q))
        else:
            src = .55 * (2 * (ph % 1) - 1) + .45 * np.tanh(2.5 * np.sin(2 * np.pi * ph)) + air * r.normal(0, 1, len(q))
            if rough > .2: src = src * (1 + .45 * np.sin(np.pi * ph)) + rough * .3 * flt(r.normal(0, 1, len(q)), (80, 600), 'band')
        glide = np.minimum(1, q / .05)
        y = (1 - glide) * _formant(src, _NEU, size) + glide * _formant(src, VOW[v], size)
        y = flt(y, 4500, 'low') * np.minimum(1, q / .018) * np.minimum(1, (dd - q) / .07)
        y = np.tanh(y * 1.5 / (np.abs(y).max() + 1e-9))
        cons = r.choice(['k', 't', 'p', 's', 'm', 'b', '', '']) if (j == 0 or r.random() < .7) else ''
        pre = .0
        if cons in ('k', 't', 'p'):
            c_ = tt(.025); b = flt(r.normal(0, 1, len(c_)), {'k': (1500, 3500), 't': (3500, 7000), 'p': (400, 1500)}[cons], 'band') * np.exp(-c_ * 140); pre = .03
            put(vo, b / (np.abs(b).max() + 1e-9) * .5, t0 + st - pre, g, at(x, t0 + st))
        elif cons == 's':
            c_ = tt(.06); b = flt(r.normal(0, 1, len(c_)), (4200, 9000), 'band') * np.sin(np.pi * c_ / .06); pre = .055
            put(vo, b / (np.abs(b).max() + 1e-9) * .35, t0 + st - pre, g, at(x, t0 + st))
        elif cons in ('m', 'b'):
            c_ = tt(.05); b = flt(np.sin(2 * np.pi * np.cumsum(np.full(len(c_), f0 * p)) / SR), 600, 'low') * np.sin(np.pi * c_ / .05); pre = .04
            put(vo, b * .4, t0 + st - pre, g, at(x, t0 + st))
        put(vo, y, t0 + st, g, at(x, t0 + st))
def dump_lips(name):
    import json; json.dump(sorted(LIPS), open(f'out/{name}_lips.json', 'w'))
