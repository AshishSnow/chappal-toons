"""Motion polish for every INK one-shot (Dec 2026). Use from the new ink_<slug>.py:

    import ink_motion as M
    M.smooth(mod, fn, c, t)      draw one character function with its pose eased: the function is sampled at 7 times
                                 around t (+-70 ms) and every number given to put() (x, y, scale, hands, lean, crouch,
                                 legs, tilt, step, look, brow) is averaged with a Gaussian. Poses that were written as
                                 hard switches now blend over ~4 frames; steady motion is unchanged (centred window).
                                 Eyes / mouth / side / flip always come from t itself.
    M.lipsync(mod)               after the audio script wrote out/<NAME>_lips.json, replace mod.speak so mouths open
                                 exactly on the voice syllables (falls back to the old flapping when there is no file).
    M.frame(render_t, t, FPS, fast)   render one frame; where fast(t) > 0 it is rendered 5x inside a short shutter
                                 and averaged (motion blur for whirls, slides, sprints). grain is applied once after.

In the scene file: write render_t(t, grain=True) and let render(f) call M.frame. Characters are drawn with
M.smooth(mod, fn, c, t) instead of fn(c, t); fn must draw its body with the module-level put()."""
import math, json, os
import cairo, numpy as np
import ink

_dummy = cairo.Context(cairo.ImageSurface(cairo.FORMAT_RGB24, 4, 4))
_KS = [-1 + 2 * i / 6 for i in range(7)]; _WS = [math.exp(-2.5 * k * k) for k in _KS]

def _avg(vals, ws):
    v0 = vals[0]
    if isinstance(v0, bool) or v0 is None: return v0
    if isinstance(v0, (int, float)): return sum(v * w for v, w in zip(vals, ws)) / sum(ws)
    if isinstance(v0, (tuple, list)) and all(isinstance(v, (tuple, list)) and len(v) == len(v0) for v in vals):
        return type(v0)(_avg([v[i] for v in vals], ws) for i in range(len(v0)))
    return v0

def smooth(mod, fn, c, t, half=.07):
    real = mod.put; recs = []
    for k in _KS:
        rec = []
        mod.put = lambda c_, ch, x, y, s, shadow=True, _r=rec, **kw: _r.append((ch['n'], x, y, s, kw, c_.get_matrix().xx > 0))
        _dummy.identity_matrix(); _dummy.save()
        try: fn(_dummy, t + k * half)
        except Exception: rec.clear()
        _dummy.restore(); recs.append(rec)
    idx = [0]
    def put2(c_, ch, x, y, s, shadow=True, **kw):
        i = idx[0]; idx[0] += 1; fl = c_.get_matrix().xx > 0; samp = []
        for r, w in zip(recs, _WS):
            if len(r) > i and r[i][0] == ch['n'] and r[i][5] == fl and r[i][4].get('side') == kw.get('side') and abs(r[i][1] - x) < 260 and abs(r[i][2] - y) < 260: samp.append((r[i], w))
        if len(samp) >= 3:
            W = [w for _, w in samp]; x = _avg([q[1] for q, _ in samp], W); y = _avg([q[2] for q, _ in samp], W); s = _avg([q[3] for q, _ in samp], W)
            for key in list(kw):
                if key == 'hd':
                    hd = dict(kw['hd'] or {})
                    for hk in ('look', 'brow'):
                        vs = [(q[4].get('hd') or {}).get(hk) for q, _ in samp]
                        if hk in hd and all(v is not None for v in vs): hd[hk] = _avg(vs, W)
                    kw['hd'] = hd
                elif key not in ('side', 'prop'):
                    vs = [q[4].get(key) for q, _ in samp]
                    if all(v is not None for v in vs): kw[key] = _avg(vs, W)
        real(c_, ch, x, y, s, shadow=shadow, **kw)
    mod.put = put2
    try: fn(c, t)
    finally: mod.put = real

def lipsync(mod):
    p = f'out/{mod.NAME}_lips.json'
    if not os.path.exists(p): return
    L = json.load(open(p))
    def speak(t, mt, spans, r=7):
        if not any(a < t < b for a, b in spans): return mt
        on = any(a <= t < b - .03 for a, b, _ in L)
        if mt == 'shout': return 'shout' if on else 'o'
        return 'o' if on else ('flat' if mt in ('o',) else mt)
    mod.speak = speak

def frame(render_t, t, FPS, fast=None, overlay=None):
    k = fast(t) if fast else 0
    if k <= 0.01:
        s = render_t(t, grain=False)
        if overlay: overlay(cairo.Context(s), t)
        ink.grain(s, 0); return s
    d = .4 / FPS * min(1, k); os_ = [-d, -d / 2, 0, d / 2, d]; ss = [render_t(t + o, grain=False) for o in os_]
    h, w = ss[0].get_height(), ss[0].get_width(); A = [np.ndarray((h, q.get_stride() // 4, 4), np.uint8, q.get_data()).astype(np.float32) for q in ss]
    for q in ss: q.flush()
    wt = [.14, .22, .28, .22, .14]; m = sum(a * w for a, w in zip(A, wt)); out = ss[2]; B = np.ndarray((h, out.get_stride() // 4, 4), np.uint8, out.get_data()); B[:] = np.clip(m, 0, 255).astype(np.uint8); out.mark_dirty()
    if overlay: overlay(cairo.Context(out), t)
    ink.grain(out, 0); return out
