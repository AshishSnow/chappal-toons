"""INK PLUS: the upgraded animation layer. Import it AFTER the other ink modules in a new ink_<slug>.py:

    import ink_plus as P
    P.act(mod, fn, c, t)      draw one character function with real follow-through: arms, head, brows and gaze run through a
                              damped spring (they overshoot and settle), the body squashes on landings and stretches in falls,
                              it drags behind on starts and swings forward on stops, hair trails, and front <-> side changes
                              are quick paper turns instead of jumps. Replaces M.smooth.
    P.put(c, ch, x, y, s, ..) character with window light, floor bounce and a contact shadow. Assign it as the module's put.
    P.spot / shafts / motes / vignette / lens     light and depth
    P.cloud / burst / speed                       inked dust, impact lines, speed lines
    P.subs(c, t, SUBS, y)     word-by-word subtitles with a springy pop
    P.camera(t, hits)         -> (dx, dy, zoom factor, roll): hand-held drift + punch on impacts
Importing it switches ink.SOFT on (one-piece bending sleeves, fists with a thumb, trailing hair); older videos are untouched."""
import math, random
import cairo, cv2, numpy as np
import ink
from ink import C, S, W, H, body, cast, shape, brush, flat, path, lerp, clamp, ease
from ink_cocoa import blob
ink.SOFT[0] = True
F = 1 / 30
_dummy = cairo.Context(cairo.ImageSurface(cairo.FORMAT_RGB24, 4, 4))

# ------------------------------------------------------------ springs
Z, OM = .48, 2 * math.pi * 3.3
def _kernel(z, om, n=16):
    od = om * math.sqrt(1 - z * z); h = [math.exp(-z * om * (k + .5) * F) * math.sin(od * (k + .5) * F) for k in range(n)]; q = sum(h); return [v / q for v in h]
KN = _kernel(Z, OM); LAG = sum(w * (k + .5) for k, w in enumerate(KN)) * F
G7 = [math.exp(-2.5 * k * k) for k in [-1 + i / 3 for i in range(7)]]
def _avg(vals, ws):
    v0 = vals[0]
    if isinstance(v0, bool) or v0 is None: return v0
    if isinstance(v0, (int, float)): return sum(v * w for v, w in zip(vals, ws)) / sum(ws)
    if isinstance(v0, (tuple, list)) and all(isinstance(v, (tuple, list)) and len(v) == len(v0) for v in vals): return type(v0)(_avg([v[i] for v in vals], ws) for i in range(len(v0)))
    return v0

def _record(mod, fn, t, real):
    rec = []; mod.put = lambda c_, ch, x, y, s, shadow=True, **kw: rec.append((ch['n'], x, y, s, kw, c_.get_matrix().xx > 0))
    _dummy.identity_matrix(); _dummy.save()
    try: fn(_dummy, t)
    except Exception: rec.clear()
    finally: _dummy.restore(); mod.put = real
    return rec
_cache = {}
def _rec(mod, fn, t, real):
    k = (fn.__name__, round(t, 4))
    if k not in _cache:
        if len(_cache) > 6000: _cache.clear()
        _cache[k] = _record(mod, fn, t, real)
    return _cache[k]

def act(mod, fn, c, t):
    real = mod.put; R = lambda q: _rec(mod, fn, q, real); idx = [0]
    def put2(c_, ch, x, y, s, shadow=True, **kw):
        i = idx[0]; idx[0] += 1; fl = c_.get_matrix().xx > 0; me = (kw.get('side', False), fl)
        def get(q):
            r = R(q); r = r[i] if len(r) > i and r[i][0] == ch['n'] else None
            return r if r and abs(r[1] - x) < 420 and abs(r[2] - y) < 420 else None
        same = lambda r: r and (r[4].get('side', False), r[5]) == me
        # position, feet, scale: centred smoothing, contacts stay exact
        sm = [(get(t + (-1 + k / 3) * .07), w) for k, w in enumerate(G7)]; sm = [(r, w) for r, w in sm if same(r)]
        if len(sm) >= 3:
            ws = [w for _, w in sm]; x, y, s = (_avg([r[j] for r, _ in sm], ws) for j in (1, 2, 3))
            for key in ('step', 'stride', 'cr', 'legs'):
                if key in kw: kw[key] = _avg([r[4].get(key, 0) for r, _ in sm], ws)
        # pose: spring response over the last half second (advanced by its own lag, so hits stay on time)
        hist = []; last = None
        for k in range(16):
            r = get(t + LAG - (k + .5) * F)
            if same(r): last = r
            elif last is None: continue
            hist.append((last, KN[k]))
        if len(hist) >= 8:
            ws = [w for _, w in hist]
            for key in ('hands', 'tilt', 'lean'):
                vs = [r[4].get(key) for r, _ in hist]
                if kw.get(key) is not None and all(v is not None for v in vs): kw[key] = _avg(vs, ws)
            hd = dict(kw.get('hd') or {})
            for key in ('look', 'brow'):
                vs = [(r[4].get('hd') or {}).get(key) for r, _ in hist]
                if key in hd and all(v is not None for v in vs): hd[key] = _avg(vs, ws)
            kw['hd'] = hd
        # inertia: where a soft follower of the feet would be now
        xs = []; ys = []; lx, ly = x, y
        for k in range(16):
            r = get(t - (k + .5) * F)
            if r: lx, ly = r[1], r[2]
            xs.append(lx); ys.append(ly)
        dx = x - sum(a * w for a, w in zip(xs, KN)); dy = y - sum(a * w for a, w in zip(ys, KN)); vx = (xs[0] - xs[2]) / 2 * (LAG / F)
        d = 1 if fl else -1; Hh = s * (ch['leg'] + ch['tor'] + ch['R'])
        kw['lean'] = kw.get('lean', 0) - d * max(-.13, min(.13, (dx - vx) / Hh * .9))
        kw['sq'] = kw.get('sq', 0) + max(-.10, min(.13, -dy / Hh * .85)) + .007 * math.sin(t * 2.3 + len(ch['n']) + ch['R'])
        ink.SWAY[0] = max(-.42, min(.42, -d * dx / (s * ch['R']) * .55)) + .018 * math.sin(t * 1.9 + ch['R']); ink.SWAY[1] = max(-.16, min(.16, -dy / (s * ch['R']) * .3))
        # paper turn
        k_ = 1.0
        for j in range(1, 8):
            if any(r and not same(r) for r in (get(t + j * .0125), get(t - j * .0125))): k_ = .42 + .58 * ease((j - 1) / 7); break
        c_.save(); c_.translate(x, 0); c_.scale(k_, 1); c_.translate(-x, 0)
        real(c_, ch, x, y, s, shadow=shadow, **kw); c_.restore(); ink.SWAY[:] = [0, 0]
    mod.put = put2
    try: fn(c, t)
    finally: mod.put = real

# ------------------------------------------------------------ lit characters
WARM = [.17, .26]      # window light from the left, shade on the right
def put(c, ch, x, y, s, shadow=True, **kw):
    f = lambda q: body(q, ch, x, y, s, w=9.5, **kw); hw = s * (ch['sh'] + 150)
    top = y - s * (ch['leg'] + ch['tor'] + 2.6 * ch['R']); c.save()
    if shadow:
        c.save(); c.rectangle(x - 2.2 * hw - 60, y - 190, 4.4 * hw + 700, 560); c.clip(); cast(c, f, x, y, .8, .3, .30); c.restore()
        c.save(); c.translate(x, y + 2); c.scale(1, .2); g = cairo.RadialGradient(0, 0, 8, 0, 0, s * ch['wa'] * 2.1); g.add_color_stop_rgba(0, *C['ink'], .55); g.add_color_stop_rgba(1, *C['ink'], 0); c.set_source(g); c.arc(0, 0, s * ch['wa'] * 2.1, 0, 7); c.fill(); c.restore()
    fl = c.get_matrix().xx > 0
    c.rectangle(x - 1.9 * hw - 60, top - 170, 3.8 * hw + 120, y - top + 260); c.clip(); c.push_group(); f(c); c.set_operator(cairo.OPERATOR_ATOP)
    a, b = (x - hw, x + hw) if fl else (x + hw, x - hw); g = cairo.LinearGradient(a, top, b, y - s * 60)
    g.add_color_stop_rgba(.15, *C['yellow'], WARM[0]); g.add_color_stop_rgba(.46, *C['yellow'], 0); g.add_color_stop_rgba(.54, *C['navy'], 0); g.add_color_stop_rgba(.95, *C['navy'], WARM[1]); c.set_source(g); c.paint()
    g = cairo.LinearGradient(0, y, 0, y - s * 170); g.add_color_stop_rgba(0, *C['skin'], .22); g.add_color_stop_rgba(1, *C['skin'], 0); c.set_source(g); c.paint()
    c.set_operator(cairo.OPERATOR_OVER); c.pop_group_to_source(); c.paint(); c.restore()

# ------------------------------------------------------------ light + depth
def spot(c, x, y, r0, r1, al):
    """the set falls off into shade away from the action (draw between set and cast)"""
    g = cairo.RadialGradient(x, y, r0, x, y, r1); g.add_color_stop_rgba(0, *C['ink'], 0); g.add_color_stop_rgba(.55, *C['ink'], al * .45); g.add_color_stop_rgba(1, *C['ink'], al); c.set_source(g); c.paint()
def shaft(c, x, y, w_, x1, y1, w1, al):
    """a slanting beam of window light, soft at the far end"""
    path(c, [(x, y), (x + w_, y), (x1 + w1, y1), (x1, y1)]); g = cairo.LinearGradient(0, y, 0, y1); g.add_color_stop_rgba(0, *C['paper'], al); g.add_color_stop_rgba(.7, *C['yellow'], al * .55); g.add_color_stop_rgba(1, *C['yellow'], 0); c.set_source(g); c.fill()
def motes(c, t, x0, y0, w_, h_, n, sd):
    for k in range(n):
        r = random.Random(k + sd); x = x0 + (r.random() * w_ + 24 * math.sin(t * .5 + k) + t * 9) % w_; y = y0 + (r.random() * h_ - t * r.uniform(5, 16)) % h_
        c.arc(x, y, r.uniform(2, 4.4), 0, 7); c.set_source_rgba(*C['paper'], .5 * (.5 + .5 * math.sin(t * r.uniform(.8, 1.8) + k * 2)) + .08); c.fill()
def glow(c, x, y, r, col, al):
    g = cairo.RadialGradient(x, y, 4, x, y, r); g.add_color_stop_rgba(0, *C[col], al); g.add_color_stop_rgba(.4, *C[col], al * .4); g.add_color_stop_rgba(1, *C[col], 0); c.set_source(g); c.arc(x, y, r, 0, 7); c.fill()
def vignette(c):
    g = cairo.RadialGradient(540, 1010, 700, 540, 960, 1300); g.add_color_stop_rgba(0, *C['ink'], 0); g.add_color_stop_rgba(1, *C['ink'], .36); c.set_source(g); c.paint()
def lens(c, fn, blur=7):
    """foreground silhouettes out of focus (rendered at quarter size, so it is cheap)"""
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W // 4, H // 4); q = cairo.Context(s); q.scale(.25, .25); fn(q); s.flush()
    a = np.ndarray((H // 4, s.get_stride() // 4, 4), np.uint8, s.get_data())
    if a[..., 3].any(): a[:] = cv2.GaussianBlur(a.copy(), (0, 0), blur / 4); s.mark_dirty(); c.save(); c.scale(4, 4); c.set_source_surface(s, 0, 0); c.paint(); c.restore()

# ------------------------------------------------------------ inked effects
def cloud(c, t, t0, x, y, n=6, d=.7, r0=34, spread=120, sd=0, col='paper'):
    """outlined dust puffs: burst out fast, hang, shrink"""
    e = (t - t0) / d
    if not 0 < e < 1: return
    P_ = []
    for k in range(n):
        r = random.Random(k * 7 + sd); a = math.pi * (k + r.uniform(.2, .8)) / n; u = 1 - (1 - e) ** 3; q = r.uniform(.55, 1) * spread
        P_.append((x - math.cos(a) * q * u * 1.25, y - math.sin(a) * q * u * .55 - 26 * e, r0 * r.uniform(.65, 1.15) * min(1, e * 7) * (1 - e ** 2.2), k))
    for px, py, r, k in P_: path(c, blob(px, py, r + 5, sd + k, 11)); c.set_source_rgb(*C['ink']); c.fill()
    for px, py, r, k in P_:
        if r > 3: path(c, blob(px, py, r, sd + k, 11)); c.set_source_rgb(*C[col]); c.fill(); path(c, blob(px + r * .25, py + r * .32, r * .6, sd + k + 50, 9)); c.set_source_rgba(*C['skin'], .5); c.fill()
def burst(c, t, t0, x, y, r=120, n=11, d=.28, col='yellow', a0=-math.pi, a1=0):
    e = (t - t0) / d
    if 0 <= e < 1:
        u = 1 - (1 - e) ** 3
        for k in range(n):
            q = random.Random(k + n); a = a0 + (a1 - a0) * (k + .5) / n + q.uniform(-.06, .06); L = r * q.uniform(.55, 1.1); p0 = r * (.55 + .75 * u); p1 = p0 + L * (1 - e) * .9
            for w_, cl in ((19, 'ink'), (9, col)): brush(c, (x + p0 * math.cos(a), y + p0 * math.sin(a)), (x + p1 * math.cos(a), y + p1 * math.sin(a)), w_ * (1 - .5 * e), 900 + k, 0, cl, .25)
def speed(c, t, x, y, h_, d=1, n=6, L=190, col='paper'):
    """horizontal speed lines trailing behind something that moves in direction d"""
    for k in range(n):
        r = random.Random(int(t * 24) * 31 + k); yy = y - h_ * (k + r.random()) / n; a = r.uniform(30, 120); b = a + L * r.uniform(.4, 1); brush(c, (x - d * a, yy), (x - d * b, yy + 4), 7, 930 + k, 0, col, .15)

# ------------------------------------------------------------ camera + subtitles
def camera(t, hits):
    k = [(t - a, g) for a, g in hits if t >= a]; e = lambda q, r: math.exp(-q * r)
    z = 1 + sum(.045 * g * e(q, 5) * math.cos(q * 15) for q, g in k); dx = 3 * math.sin(t * .83) + 2 * math.sin(t * 1.7 + 1) + sum(9 * g * e(q, 7) * math.sin(q * 52) for q, g in k); dy = 3 * math.sin(t * .67 + 2) + sum(13 * g * e(q, 6.5) * math.cos(q * 44) for q, g in k)
    return dx, dy, z, .0022 * math.sin(t * .6) + sum(.007 * g * e(q, 5) * math.sin(q * 21) for q, g in k)
def subs(c, t, SUBS, y=1490):
    for a, b, st, sz in SUBS:
        if not a <= t < b: continue
        c.save(); c.select_font_face('Lilita One'); c.set_font_size(sz); ws = st.split(' '); sp = c.text_extents(' ').x_advance; wd = [c.text_extents(w).x_advance for w in ws]; tot = sum(wd) + sp * (len(ws) - 1); k0 = min(1, 830 / tot); x = -tot / 2; gap = min(.09, (b - a) * .3 / len(ws))
        c.translate(520, y); c.scale(k0, k0); loud = sz >= 125; items = []
        for i, w in enumerate(ws):
            e = t - a - i * gap + (.3 if a == 0 else 0)
            if e >= -1e-6: k = 1 + (-.55 * math.exp(-e * 15) * math.cos(e * 24)); items.append((w, x + wd[i] / 2, wd[i], k, (.05 * math.exp(-e * 6) * math.sin(e * 30 + i) if loud else 0), (3.5 * math.sin(t * 61 + i * 2) * math.exp(-e * 2.2) if loud else 0)))
            x += wd[i] + sp
        for ly in (0, 1):
            for w, cx, w_, k, ro, jy in items:
                c.save(); c.translate(cx, -sz * .33 + jy); c.scale(k, k); c.rotate(ro); c.move_to(-w_ / 2, sz * .33); c.text_path(w); c.set_line_join(cairo.LINE_JOIN_ROUND)
                if ly == 0: c.set_source_rgb(0, 0, 0); c.set_line_width(26); c.stroke_preserve(); c.translate(0, 7); c.stroke()
                else: c.set_source_rgb(*C['yellow']); c.fill()
                c.new_path(); c.restore()
        c.restore()
