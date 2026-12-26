import cairo, cv2, math, random, json, subprocess, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
W, H = 1080, 1920; FPS = 30; SR = 48000; pi = math.pi
def hx(h): h = h.lstrip('#'); return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
def mix(a, b, k): return tuple(x + (y - x) * k for x, y in zip(a, b))
def lerp(a, b, u): return a + (b - a) * u
def cl(x, a=0., b=1.): return max(a, min(b, x))
def ease(u): u = cl(u); return u * u * (3 - 2 * u)
def seg(t, a, b): return ease((t - a) / (b - a))
def spr(t, t0, f=2.6, z=.38):
    s = t - t0
    if s <= 0: return 0.
    w = 2 * pi * f; wd = w * math.sqrt(1 - z * z); return 1 - math.exp(-z * w * s) * (math.cos(wd * s) + z * w / wd * math.sin(wd * s))
def bump(t, t0, d=.3): u = (t - t0) / d; return math.sin(pi * u) if 0 < u < 1 else 0.
# ---------------------------------------------------------------- shapes (N x 2 arrays)
def E(x, y, rx, ry, n=2., rot=0., N=44):
    a = np.linspace(0, 2 * pi, N, endpoint=False); c, s = np.cos(a), np.sin(a); P = np.stack([rx * np.sign(c) * abs(c) ** (2 / n), ry * np.sign(s) * abs(s) ** (2 / n)], 1)
    if rot: P = P @ np.array([[math.cos(rot), math.sin(rot)], [-math.sin(rot), math.cos(rot)]])
    return P + (x, y)
def R(x, y, w, h, r=0.):
    if r <= 0: return np.array([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], float)
    P = []
    for cx, cy, a0 in ((x + w - r, y + r, -pi / 2), (x + w - r, y + h - r, 0), (x + r, y + h - r, pi / 2), (x + r, y + r, pi)): P += [(cx + r * math.cos(a), cy + r * math.sin(a)) for a in np.linspace(a0, a0 + pi / 2, 7)]
    return np.array(P)
def B(pts, k=8, closed=True):
    P = np.array(pts, float); n = len(P); out = []; I = (lambda i: P[i % n]) if closed else (lambda i: P[max(0, min(n - 1, i))]); u = np.linspace(0, 1, k, endpoint=False)[:, None]
    for i in range(n if closed else n - 1): a, b, c, d = I(i - 1), I(i), I(i + 1), I(i + 2); out.append(.5 * (2 * b + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u ** 2 + (3 * b - a - 3 * c + d) * u ** 3))
    if not closed: out.append(P[-1:])
    return np.concatenate(out)
def limb(a, b, c, w0, w1):
    """bezier hose from a to c through the control point b, round ends"""
    a, b, c = map(lambda q: np.array(q, float), (a, b, c)); u = np.linspace(0, 1, 16)[:, None]; Q = (1 - u) ** 2 * a + 2 * u * (1 - u) * b + u * u * c; d = np.gradient(Q, axis=0); d /= np.linalg.norm(d, axis=1)[:, None] + 1e-6; n = np.stack([-d[:, 1], d[:, 0]], 1); w = lerp(w0, w1, u) / 2
    e = [Q[-1] + (n[-1] * math.cos(t) + d[-1] * math.sin(t)) * w1 / 2 for t in np.linspace(0, pi, 6)[1:-1]]; f = [Q[0] + (-n[0] * math.cos(t) - d[0] * math.sin(t)) * w0 / 2 for t in np.linspace(0, pi, 6)[1:-1]]
    return np.concatenate([Q + n * w, np.array(e), (Q - n * w)[::-1], np.array(f)])
def xf(P, x=0, y=0, rot=0, s=1, about=(0, 0)): P = (P - about) * s; c, q = math.cos(rot), math.sin(rot); return P @ np.array([[c, q], [-q, c]]) + about + (x, y)
class O(list):
    """display list. T = running transform (function on points)"""
    T = None
    def f(self, P, col, **k): self.append(('f', self.T(P) if self.T else P, col, k))
    def l(self, P, w, col, **k): P = np.array(P, float); self.append(('l', self.T(P) if self.T else P, col, dict(k, w=w)))
# ---------------------------------------------------------------- people
BASE = dict(hw=.15, hh=.15, hn=2.3, bt=.09, bb=.12, bh=.30, ll=.24, al=.26, aw=.05, lw=.055, hand=.034, foot=.075, eye='oval', er=.036, egap=.066, ey=.0, skin='skin', shirt='a', pants='b', shoe='ink', hair='flat', hairc='hair', nose='dot', stache=0, glasses=0, apron=None, trim=None)
POSE = dict(lean=0, sq=0, turn=0, look=(0, 0), lid=1, brow=0, bh=0, mo=0, ms=.4, mw=1, L=(-.13, .20), Rr=(.13, .20), step=None, sit=0, tilt=0, hat=None, beard=0, blush=0, hop=0)
def person(o, d, x, y, h, **p):
    """feet at (x, y), total height h"""
    d = {**BASE, **d}; p = {**POSE, **p}; s = h; leg = d['ll'] * s * (1 - .8 * p['sit']); y = y - p['hop'] * s; hip = np.array([x, y - leg]); a = p['lean']; bh = d['bh'] * s * (1 + p['sq']); up = np.array([math.sin(a), -math.cos(a)]); rt = np.array([math.cos(a), math.sin(a)]); top = hip + up * bh; q = 1 - p['sq'] * .5
    g = lambda u, v: hip + rt * u * s * q + up * v * bh                               # body coordinates
    # legs
    for e in (-1, 1):
        ph = 0 if p['step'] is None else math.sin(p['step'] + (0 if e < 0 else pi)); li = 0 if p['step'] is None else max(0, math.cos(p['step'] + (0 if e < 0 else pi)))
        hx_ = g(e * d['bb'] * .5, .04); ft = np.array([x + e * d['bb'] * s * (.55 + .9 * p['sit']) + ph * .10 * s, y - li * .05 * s]); kn = (hx_ + ft) / 2 + (e * .02 * s + ph * .02 * s, -.05 * s * p['sit'])
        o.f(limb(hx_, kn, ft - (0, .02 * s), d['lw'] * s, d['lw'] * s * .85), d['pants']); fd = p['turn'] if abs(p['turn']) > .25 else e * .6
        o.f(B([ft + (-.03 * s, 0), ft + (-.03 * s, -.03 * s), ft + (.0, -.042 * s), ft + (np.sign(fd) * d['foot'] * s, -.022 * s), ft + (np.sign(fd) * d['foot'] * s, 0)], 5), d['shoe'])
    far = -1 if p['turn'] > .2 else 1
    def arm(e):
        sh = g(e * d['bt'] * .85, .88); k = p['L'] if e < 0 else p['Rr']; hd = sh + np.array(k) * s; v = hd - sh; D = np.linalg.norm(v) + 1e-6; sag = max(0, d['al'] * s - D) * .75; n = np.array([-v[1], v[0]]) / D * (1 if (v[0] * e < 0) else -1) * e * -1; c = (sh + hd) / 2 + n * sag * .6 + (0, sag * .4)
        o.f(limb(sh, c, hd, d['aw'] * s * 1.1, d['aw'] * s * .85), d['shirt']); r = d['hand'] * s; o.f(E(hd[0], hd[1], r, r * .95), d['skin'])
    hw, hh = d['hw'] * s, d['hh'] * s; hc = top + up * hh * .82; ha = a * .5 + p['tilt']; cs, sn = math.cos(ha), math.sin(ha); t = p['turn']
    G = lambda P: np.asarray(P, float) @ np.array([[cs, sn], [-sn, cs]]) + hc; fx = t * hw * .34
    hk = d['hair']; hcb = d['hairc']
    if hk in ('bun', 'bob', 'long'): o.f(G(E(-t * hw * .1, hh * (.05 if hk != 'long' else .35), hw * 1.13, hh * (1.1 if hk != 'long' else 1.45), 2.4)), hcb)
    if hk in ('bun', 'gran'): o.f(G(E(-t * hw * .3, -hh * 1.32, hw * .42, hh * .4)), hcb)
    if hk == 'gran': o.f(G(E(0, -hh * .15, hw * 1.16, hh * 1.0)), hcb)
    if abs(p['turn']) > .2: arm(far)
    o.f(B([g(-d['bb'], 0), g(-(d['bb'] + d['bt']) * .52, .5), g(-d['bt'], .9), g(-d['bt'] * .5, 1.02), g(d['bt'] * .5, 1.02), g(d['bt'], .9), g((d['bb'] + d['bt']) * .52, .5), g(d['bb'], 0), g(0, -.05)], 6), d['shirt'])
    if d['trim']: o.f(np.array([g(-d['bb'] * .97, .10), g(d['bb'] * .97, .10), g(d['bb'] * .93, .22), g(-d['bb'] * .93, .22)]), d['trim'], sm=1)
    if d['apron']: o.f(B([g(-d['bb'] * .6, .0), g(-d['bt'] * .55, .7), g(d['bt'] * .55, .7), g(d['bb'] * .6, .0)], 5), d['apron'])
    # head
    for e in (-1, 1): o.f(G(E(e * hw * .98 - fx * .5, hh * .1, hw * .17, hh * .2)), d['skin'])
    F = E(0, 0, hw, hh, d['hn']); F[:, 0] *= 1 + d.get('jaw', 0) * F[:, 1] / hh; o.f(G(F), d['skin'])
    if p['beard']: b = p['beard']; o.f(G(B([(-hw * .95, hh * .15), (-hw * .8, hh * (.9 + b * .5)), (-hw * .3, hh * (1 + b * 1.5)), (0, hh * (1 + b * 1.8)), (hw * .3, hh * (1 + b * 1.5)), (hw * .8, hh * (.9 + b * .5)), (hw * .95, hh * .15), (hw * .4, hh * .42), (-hw * .4, hh * .42)], 5)), 'white')
    er = d['er'] * s; eg = d['egap'] * s; ey = d['ey'] * hh; lk = p['look']; op = p['lid']
    if d['eye'] == 'goggle': o.f(G(E(fx, ey, eg + er * 1.05, er * 1.25, 2.6)), 'white')
    for e in (-1, 1):
        ex = fx + e * eg * (1 - .18 * abs(t)); w = 1 - .22 * max(0, t * e)
        if op < .15 and d['eye'] != 'dot': o.l(G(B([(ex - er, ey), (ex, ey + er * .35), (ex + er, ey)], 5, False)), er * .3, 'ink')
        elif d['eye'] in ('oval', 'goggle', 'pie'):
            if d['eye'] != 'goggle': o.f(G(E(ex, ey, er * w, er * 1.2 * cl(op, .2, 1.35))), 'white')
            pr = er * (.5 if op < 1.2 else .3); px, py = ex + lk[0] * er * .42, ey + lk[1] * er * .5; pr_ = min(pr, er * op * .95); o.f(G(E(px, py, pr, pr_ * 1.1)), 'ink', sm=1)
            if d['eye'] == 'pie': o.f(G(np.array([(px, py), (px + pr * 1.2, py - pr * 1.1), (px + pr * 1.4, py - pr * .1)])), 'white', sm=1)
            if op < .85: o.f(G(R(ex - er * 1.15, ey - er * 1.4, er * 2.3, er * 1.4 + er * 1.1 * (1 - 2 * op), 0)), d['skin'], sm=1, ow=0); yy = ey + er * 1.1 * (1 - 2 * op); o.l(G([(ex - er * 1.05, yy), (ex + er * 1.05, yy)]), er * .28, 'ink')
        else: r = er * .55; o.f(G(E(ex + lk[0] * er * .3, ey + lk[1] * er * .3, r, max(r * .18, r * 1.25 * min(1.2, op)))), 'ink', sm=1)
        by = ey - er * (1.75 + p['bh'] * .7); k = -p['brow'] * .55 * e; o.l(G([(ex - er * 1.05, by + er * k), (ex + er * 1.05, by - er * k)]), er * .42, hcb if hcb != 'white' else 'ink')
    if p['blush']: [o.f(G(E(fx + e * hw * .55, hh * .38, hw * .16, hh * .1)), 'blush', sm=1) for e in (-1, 1)]
    nx = fx * 1.5
    if d['nose'] == 'big': o.f(G(E(nx, hh * .28, hw * .2, hh * .2)), 'nose')
    elif d['nose'] == 'tri': o.f(G(np.array([(nx - hw * .06, hh * .05), (nx + hw * .2 * (1 if t >= 0 else -1), hh * .36), (nx - hw * .08, hh * .36)])), 'nose')
    else: o.l(G(B([(nx, hh * .14), (nx + hw * .12 * (1 if t >= 0 else -1), hh * .28), (nx - hw * .02, hh * .32)], 5, False)), er * .22, 'ink')
    my = hh * (.62 if not d['stache'] else .72); mw = hw * .30 * p['mw']; mo = p['mo']; m = fx * 1.2; sm = p['ms']
    if mo > .08: o.f(G(B([(m - mw, my - sm * hh * .08), (m, my - hh * .02), (m + mw, my - sm * hh * .08), (m + mw * .75, my + hh * .30 * mo), (m, my + hh * .42 * mo), (m - mw * .75, my + hh * .30 * mo)], 6)), 'mouth'); (mo > .45) and o.f(G(E(m, my + hh * .31 * mo, mw * .5, hh * .09 * mo)), 'tongue', sm=1)
    else: o.l(G(B([(m - mw, my - sm * hh * .1), (m, my + sm * hh * .08), (m + mw, my - sm * hh * .1)], 6, False)), er * .26, 'ink')
    if d['stache']: o.f(G(B([(m, hh * .42), (m + hw * .42, hh * .50), (m + hw * .56, hh * .66), (m + hw * .2, hh * .64), (m, hh * .56), (m - hw * .2, hh * .64), (m - hw * .56, hh * .66), (m - hw * .42, hh * .50)], 5)), hcb)
    if d['glasses']:
        for e in (-1, 1): o.l(G(E(fx + e * eg, ey, er * 1.55, er * 1.55, 2.8, N=26)[list(range(26)) + [0]]), er * .26, 'ink')
        o.l(G([(fx - eg + er * 1.5, ey), (fx + eg - er * 1.5, ey)]), er * .26, 'ink')
    T = lambda L: G(np.array([(x_ * hw - fx * .25, y_ * hh) for x_, y_ in L]))
    if hk == 'flat': o.f(T([(-1.05, -.1), (-1.04, -.95), (-.3, -1.35), (.6, -1.5), (1.15, -1.05), (1.04, -.1), (.86, -.55), (-.7, -.62)]), hcb)
    if hk == 'curl': o.f(G(B([(-hw * 1.05, -hh * .1), (-hw * 1.2, -hh * .7), (-hw * .75, -hh * 1.2), (-hw * .1, -hh * 1.38), (hw * .6, -hh * 1.3), (hw * 1.15, -hh * .85), (hw * 1.06, -hh * .1), (hw * .6, -hh * .55), (0, -hh * .72), (-hw * .6, -hh * .5)], 5)), hcb)
    if hk == 'spiky': o.f(T([(-1.06, 0), (-1.3, -.55), (-1.0, -.62), (-1.1, -1.2), (-.6, -1.02), (-.35, -1.6), (0, -1.12), (.42, -1.62), (.6, -1.04), (1.12, -1.2), (1.0, -.62), (1.3, -.52), (1.06, 0), (.78, -.5), (.4, -.38), (.1, -.62), (-.3, -.36), (-.7, -.56)]), hcb)
    if hk == 'tuft': o.f(G(B([(-hw * .2, -hh * .92), (-hw * .5, -hh * 1.5), (hw * .05, -hh * 1.25), (hw * .3, -hh * 1.65), (hw * .3, -hh * .92)], 5)), hcb)
    if hk == 'bald': [o.f(G(E(e * hw * 1.0, -hh * .12, hw * .2, hh * .34)), hcb) for e in (-1, 1)]
    if hk in ('bun', 'bob', 'long'): o.f(G(B([(-hw * 1.08, hh * .25), (-hw * 1.1, -hh * .6), (-hw * .4, -hh * 1.16), (hw * .4, -hh * 1.16), (hw * 1.1, -hh * .6), (hw * 1.08, hh * .25), (hw * .84, -hh * .3), (hw * .1 - fx * .5, -hh * .72), (-hw * .84, -hh * .3)], 6)), hcb)
    if hk == 'gran': o.f(G(B([(-hw * 1.1, hh * .1), (-hw * 1.0, -hh * .8), (0, -hh * 1.18), (hw * 1.0, -hh * .8), (hw * 1.1, hh * .1), (hw * .75, -hh * .5), (0, -hh * .72), (-hw * .75, -hh * .5)], 6)), hcb)
    if p['hat']: p['hat'](o, G, hw, hh)
    if abs(p['turn']) > .2: arm(-far)
    else: arm(-1); arm(1)
    return dict(head=hc, top=top, hw=hw, hh=hh, hands=[g(-d['bt'] * .85, .88) + np.array(p['L']) * s, g(d['bt'] * .85, .88) + np.array(p['Rr']) * s])
# ---------------------------------------------------------------- noise
_rn = {}
def noise(name, w=W, h=H, sig=1.2, seed=1):
    if name not in _rn: n = np.random.default_rng(seed).normal(0, 1, (h // 2, w // 2)).astype(np.float32); n = cv2.GaussianBlur(n, (0, 0), sig / 2) if sig > .5 else n; n = cv2.resize(n, (w, h)); _rn[name] = (n - n.mean()) / n.std()
    return _rn[name]
class Ctx:
    def __init__(s, w=W, h=H, bg=None, fmt=cairo.FORMAT_ARGB32, aa=True, scale=1):
        s.w, s.h = w, h; s.s = cairo.ImageSurface(fmt, w, h); s.c = cairo.Context(s.s); s.c.set_line_join(cairo.LINE_JOIN_ROUND); s.c.set_line_cap(cairo.LINE_CAP_ROUND); s.c.scale(scale, scale)
        if not aa: s.c.set_antialias(cairo.ANTIALIAS_NONE)
        if bg: s.c.set_source_rgb(*bg); s.c.paint()
    def path(s, P, closed=True): s.c.new_path(); [s.c.line_to(*q) for q in P]; closed and s.c.close_path()
    def fill(s, P, col, a=1): s.path(P); s.c.set_source_rgba(*col, a); s.c.fill()
    def line(s, P, w, col, a=1, closed=False): s.path(P, closed); s.c.set_line_width(w); s.c.set_source_rgba(*col, a); s.c.stroke()
    def arr(s): s.s.flush(); return np.ndarray((s.h, s.s.get_stride() // 4, 4), np.uint8, s.s.get_data())[:, :s.w]
def bbox(P, m=0, w=W, h=H): x0, y0 = np.floor(P.min(0)).astype(int) - m; x1, y1 = np.ceil(P.max(0)).astype(int) + m; return max(0, x0), max(0, y0), min(w, x1), min(h, y1)
def mask(P, x0, y0, x1, y1): m = np.zeros((y1 - y0, x1 - x0), np.uint8); cv2.fillPoly(m, [np.round((P - (x0, y0)) * 16).astype(np.int32)], 255, cv2.LINE_AA, 4); return m.astype(np.float32) / 255
def boil(P, amp, seed):
    n = len(P); r = np.random.default_rng(seed); k = max(3, n // 8); q = r.normal(0, amp, (k, 2)); i = np.linspace(0, k, n, endpoint=False); a = i.astype(int); u = (i - a)[:, None]; u = u * u * (3 - 2 * u); return P + q[a % k] * (1 - u) + q[(a + 1) % k] * u
def linep(P, w):                                                                       # a stroke as a polygon
    P = np.array(P, float); d = np.gradient(P, axis=0); d /= np.linalg.norm(d, axis=1)[:, None] + 1e-6; n = np.stack([-d[:, 1], d[:, 0]], 1) * w / 2; e = d * w * .4; return np.concatenate([P[:1] - e[:1], P + n, P[-1:] + e[-1:], (P - n)[::-1]])
def area(P): x, y = P[:, 0], P[:, 1]; return abs((x * np.roll(y, -1) - y * np.roll(x, -1)).sum()) / 2
def f3(a): return a[..., None]
# ---------------------------------------------------------------- the styles: (display list, palette, image or None, pose number) -> BGR float image
def C(pal, k): return hx(pal[k]) if isinstance(k, str) and k in pal else hx(k) if isinstance(k, str) else k
def bgr(c): return np.array(c[::-1], np.float32) * 255
def blank(pal): return np.ones((H, W, 3), np.float32) * bgr(hx(pal['bg']))
def st_paper(ops, pal, im, k):
    im = blank(pal) if im is None else im.copy(); r = np.random.default_rng(k * 7 + 1)
    for kind, P, col, o in ops:
        if kind == 'l': P = linep(P, o['w'])
        big = area(P) > 2600 and not o.get('sm'); q = C(pal, col); j = r.normal(0, 1.1, 2) if o.get('mv', 1) else 0; c0 = P.mean(0); P = xf(P, 0, 0, r.normal(0, .006) if big and o.get('mv', 1) else 0, 1, c0) + j; D = o.get('d', 1.); x0, y0, x1, y1 = bbox(P, 34)
        if x1 - x0 < 2 or y1 - y0 < 2: continue
        m = mask(P, x0, y0, x1, y1); S = im[y0:y1, x0:x1]
        if big: sh = cv2.GaussianBlur(np.roll(m, (int(9 * D), int(7 * D)), (0, 1)), (0, 0), 7 * D ** .5); S *= 1 - f3(sh) * np.array([.26, .33, .36], np.float32); e = cv2.erode(m, np.ones((5, 5))); S[:] = S * (1 - f3(m)) + f3(m) * bgr(mix(q, (1, 1, 1), .55)); m = e
        S[:] = S * (1 - f3(m)) + f3(m) * (bgr(q) * (1 + .035 * f3(noise('fib', sig=1.6)[:y1 - y0, :x1 - x0])))
    return im
def st_felt(ops, pal, im, k):
    im = blank(pal) if im is None else im.copy(); nz = noise('felt', sig=2.2, seed=4); nx, ny = noise('fx', sig=5, seed=5), noise('fy', sig=5, seed=6)
    for i, (kind, P, col, o) in enumerate(ops):
        if kind == 'l': P = linep(P, o['w'])
        q = C(pal, col); x0, y0, x1, y1 = bbox(P, 26); w, h = x1 - x0, y1 - y0
        if w < 2 or h < 2: continue
        big = area(P) > 2600 and not o.get('sm'); m = mask(P, x0, y0, x1, y1); X, Y = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32)); jj = (k * 37 + i * 11) % 200; am = 2.6 if big else 1.0
        m = cv2.remap(m, X + nx[jj:jj + h, :w] * am if jj + h <= H else X, Y + ny[jj:jj + h, :w] * am if jj + h <= H else Y, cv2.INTER_LINEAR); S = im[y0:y1, x0:x1]
        if big: sh = cv2.GaussianBlur(np.roll(m, (12, 4), (0, 1)), (0, 0), 11); S *= 1 - .34 * f3(sh)
        lum = 1 + .055 * nz[:h, :w]
        if big: b = cv2.GaussianBlur(m, (0, 0), 14); lum = lum * (.74 + .34 * np.clip(b * 1.15, 0, 1)); lum = lum * (1.05 - .12 * (Y / h))
        S[:] = S * (1 - f3(m)) + f3(m) * np.clip(bgr(q) * f3(lum), 0, 255)
        if big:                                                                       # loose fibres + a running stitch
            r = np.random.default_rng(i * 13 + k); c = Ctx(w, h); n = len(P); ctr = P.mean(0)
            for a in r.integers(0, n, min(90, n * 2)): p = lerp(P[a], P[(a + 1) % n], r.random()); v = (p - ctr) / (np.linalg.norm(p - ctr) + 1); v = v + r.normal(0, .7, 2); c.line([p - (x0, y0) - v * 3, p - (x0, y0) + v * r.uniform(5, 13)], 1.5, mix(q, (1, 1, 1), .25), .55)
            if area(P) > 9000 and o.get('st', 1): c.c.set_dash([11, 8]); c.line((ctr + (P - ctr) * (1 - 15 / max(40, min(w, h) / 2 - 20))) - (x0, y0), 3.2, mix(q, (1, 1, 1), .45), .8, True)
            A = c.arr().astype(np.float32); S[:] = S * (1 - A[..., 3:] / 255) + A[..., :3]
    return im
def _vec(ops, pal, im, k, ow=0, shade=0, dots=0, offs=(0, 0), amp=0, oc='ink', aa=True, sc=1, marker=False):
    if im is None: im = blank(pal)
    w, h = int(W * sc), int(H * sc); c = Ctx(w, h, None, cairo.FORMAT_RGB24, aa, sc); a = c.arr(); a[..., :3] = np.clip(im if sc == 1 else cv2.resize(im, (w, h), interpolation=cv2.INTER_NEAREST), 0, 255); c.s.mark_dirty(); ink = C(pal, oc)
    for i, (kind, P, col, o) in enumerate(ops):
        q = C(pal, col)
        if amp: P = boil(P, amp, i * 31 + k)
        if kind == 'l': c.line(P, o['w'], q); continue
        lo = o.get('ow', ow) * (.55 if o.get('sm') or area(P) < 900 else 1)
        if marker: c.fill(P, C(pal, 'bg')); c.c.save(); c.path(P + offs); c.c.set_source_rgba(*q, .9); c.c.fill(); c.c.restore()
        else: c.fill(P, q)
        if (shade or dots) and area(P) > 3000 and not o.get('sm') and o.get('shd', 1):
            x0, y0, x1, y1 = bbox(P); s_ = min(60, .17 * min(x1 - x0, y1 - y0)); c.c.save(); c.path(P); c.c.clip()
            if dots:
                c.c.new_path()
                for yy in range(int(y0) // 14, int(y1) // 14 + 1):
                    for xx in range(int(x0) // 14, int(x1) // 14 + 1): c.c.new_sub_path(); c.c.arc(xx * 14 + 7 * (yy % 2), yy * 14, 4.4, 0, 6.3)
                c.c.set_source_rgba(*mix(q, ink, .55), 1); c.c.fill()
            else: c.c.set_source_rgba(*mix(q, ink, shade)); c.c.paint()
            c.fill(P - (s_, s_ * .8), q); c.c.restore()
        if lo: c.line(P, lo, ink, closed=True)
    return a[..., :3].astype(np.float32).copy() if sc == 1 else cv2.resize(a[..., :3].copy(), (W, H), interpolation=cv2.INTER_NEAREST).astype(np.float32)
st_geo = lambda o, p, im, k: _vec(o, p, im, k, shade=.16)
st_pop = lambda o, p, im, k: _vec(o, p, im, k, ow=9, dots=1)
st_hose = lambda o, p, im, k: _vec(o, p, im, k, ow=8)
st_note = lambda o, p, im, k: _vec(o, p, im, k % 4, ow=6, offs=(6, 5), amp=1.9, marker=True)
st_pix = lambda o, p, im, k: _vec(o, p, im, k, ow=7, aa=False, sc=1 / 6)
def st_chalk(ops, pal, im, k):
    base = blank(pal) if im is None else im; c = Ctx(); k %= 4; n = noise('chalk', sig=1.1, seed=9)
    for i, (kind, P, col, o) in enumerate(ops):
        q = C(pal, col); P = boil(P, 1.8, i * 17 + k)
        if kind == 'l': c.line(P, max(5, o['w']), q); continue
        c.c.save(); c.path(P); c.c.clip(); c.c.set_operator(cairo.OPERATOR_CLEAR); c.c.paint(); c.c.set_operator(cairo.OPERATOR_OVER)
        if area(P) > 1500 and o.get('h', 1) and col not in ('white', 'skin'):
            x0, y0, x1, y1 = bbox(P)
            for u in range(-(y1 - y0), x1 - x0, 15): c.line([(x0 + u, y1), (x0 + u + (y1 - y0), y0)], 6, q, .5)
        elif area(P) <= 1500 and col != 'white': c.fill(P, q)
        c.c.restore(); c.line(P, 6.5 if col != 'white' else 4.5, q if col not in ('ink',) else C(pal, 'white'), 1, True)
    A = c.arr().astype(np.float32); g = np.clip(.95 + .55 * n, .25, 1.12)[..., None]; al = A[..., 3:] / 255 * np.clip(g, 0, 1); return base * (1 - al) + A[..., :3] * np.clip(g, 0, 1)
def st_water(ops, pal, im, k):
    im = blank(pal) if im is None else im.copy(); pap = bgr(hx(pal['bg'])); nz = noise('wash', sig=40, seed=3); gr = noise('gran', sig=1.4, seed=8); k = k // 2 % 4
    for i, (kind, P, col, o) in enumerate(ops):
        if kind == 'l': P = linep(P, o['w'])
        P = boil(P, 1.5, i * 5 + k); q = C(pal, col); x0, y0, x1, y1 = bbox(P, 12)
        if x1 - x0 < 2 or y1 - y0 < 2: continue
        m = mask(P, x0, y0, x1, y1); big = area(P) > 2600 and not o.get('sm'); S = im[y0:y1, x0:x1]; op = o.get('op', .93); S[:] = S * (1 - f3(m) * op) + pap * f3(m) * op
        if big: e = np.clip(m - cv2.GaussianBlur(cv2.erode(m, np.ones((7, 7))), (0, 0), 3.2), 0, 1); d = m * (.70 + .13 * nz[y0:y1, x0:x1] + .06 * gr[y0:y1, x0:x1]) + .42 * e * m
        else: d = m * .97
        S *= 1 - f3(np.clip(d, 0, 1.15)) * (1 - np.array(q[::-1], np.float32))
        if big and o.get('hl', 1): c0 = P.mean(0) - (x0, y0); cv2.ellipse(S, (int(c0[0] - (x1 - x0) * .2), int(c0[1] - (y1 - y0) * .26)), (max(2, int((x1 - x0) * .05)), max(2, int((y1 - y0) * .035))), -30, 0, 360, (236, 246, 251), -1, cv2.LINE_AA)
    return np.clip(im, 0, 255)
def st_riso(ops, pal, im, k):
    """im: list of three ink plates (float) or None"""
    names = ['i1', 'i2', 'i3']; PL = [Ctx(fmt=cairo.FORMAT_RGB24) for _ in names]
    if im is not None:
        for p, a in zip(PL, im): p.arr()[..., :3] = f3(a * 255).astype(np.uint8); p.s.mark_dirty()
    for kind, P, col, o in ops:
        mixv = pal['mix'].get(col, (1, 0, 0)) if isinstance(col, str) else col
        for p, v in zip(PL, mixv): (p.fill(P, (v, v, v)) if kind == 'f' else p.line(P, o['w'], (v, v, v)))
    return [p.arr()[..., 0].astype(np.float32) / 255 for p in PL]
_scr = {}
def riso_print(pl, pal, k):
    out = np.ones((H, W, 3), np.float32) * bgr(hx(pal['bg'])) / 255; X, Y = np.meshgrid(np.arange(W), np.arange(H)); r = np.random.default_rng(k)
    for i, (a, ink, ang, off) in enumerate(zip(pl, ('i1', 'i2', 'i3'), (15, 75, 45), ((0, 0), (5, -3), (-4, 4)))):
        if i not in _scr: t = math.radians(ang); u, v = X * math.cos(t) + Y * math.sin(t), -X * math.sin(t) + Y * math.cos(t); _scr[i] = ((np.cos(u * 2 * pi / 11) + np.cos(v * 2 * pi / 11)) / 4 + .5).astype(np.float32)
        d = np.where(a > .97, 1., np.clip((a - _scr[i]) * 7 + .5, 0, 1)) * (a > .02); o = np.array(off) + r.integers(-1, 2, 2); d = np.roll(d.astype(np.float32), (int(o[1]), int(o[0])), (0, 1)); d = cv2.GaussianBlur(d, (0, 0), .7) * np.clip(.93 + .10 * noise('rg%d' % i, sig=1.3, seed=20 + i), .5, 1); out *= 1 - f3(d) * (1 - np.array(hx(pal[ink])[::-1], np.float32))
    return out * 255
def st_neon(ops, pal, im, k):
    c = Ctx()
    for kind, P, col, o in ops:
        q = C(pal, col)
        if kind == 'f':
            c.c.save(); c.path(P); c.c.set_operator(cairo.OPERATOR_CLEAR); c.c.fill(); c.c.restore()
            if o.get('sm') or area(P) < 700: c.fill(P, q)
            else: c.line(P, 8, q, 1, True)
        else: c.line(P, max(6, o['w']), q)
    A = c.arr()[..., :3].astype(np.float32); s = cv2.resize(A, (W // 4, H // 4), interpolation=cv2.INTER_AREA); g = cv2.GaussianBlur(s, (0, 0), 5) * 1.5 + cv2.GaussianBlur(s, (0, 0), 20) * 1.6; core = cv2.erode(A, np.ones((3, 3))); base = blank(pal) if im is None else im; return np.clip(base + cv2.resize(g, (W, H)) + A * .8 + core * .5 + (core.max(2, keepdims=True) > 90) * 70, 0, 255)
def st_shadow(ops, pal, im, k):
    c = Ctx(); d = hx(pal['ink'])
    for kind, P, col, o in ops:
        if col == 'cut': c.c.save(); c.path(P, kind == 'f'); c.c.set_operator(cairo.OPERATOR_CLEAR); c.c.set_line_width(o.get('w', 3)); (c.c.fill if kind == 'f' else c.c.stroke)(); c.c.restore()
        elif col in pal and col.startswith('t'): c.fill(P, C(pal, col), .75)
        else: (c.fill(P, d) if kind == 'f' else c.line(P, o['w'], d))
    A = cv2.GaussianBlur(c.arr().astype(np.float32), (0, 0), 1.6); return im * (1 - A[..., 3:] / 255) + A[..., :3]
# ---------------------------------------------------------------- text
def text(im, s, x, y, size, col, font='Anton', stroke=0, sc=(0, 0, 0), box=None, rot=0, a=1, bold=False):
    c = Ctx(fmt=cairo.FORMAT_RGB24); A = c.arr(); A[..., :3] = np.clip(im, 0, 255); c.s.mark_dirty(); q = c.c; q.select_font_face(font, 0, 1 if bold else 0); q.set_font_size(size); e = q.text_extents(s)
    if e.width > 920: size *= 920 / e.width; q.set_font_size(size); e = q.text_extents(s)
    q.translate(x, y); q.rotate(rot)
    if box: q.rectangle(-e.width / 2 - 34, -size * .78, e.width + 68, size * 1.45); q.set_source_rgba(*box, a); q.fill()
    q.move_to(-e.width / 2 - e.x_bearing, size * .36 - (0 if not box else size * .06)); q.text_path(s)
    if stroke: q.set_source_rgba(*sc, a); q.set_line_width(stroke); q.stroke_preserve()
    q.set_source_rgba(*col, a); q.fill(); c.s.flush(); return A[..., :3].astype(np.float32).copy()
# ---------------------------------------------------------------- sound
def bp(x, a, b): return sosfilt(butter(2, (a, b), 'band', fs=SR, output='sos'), x)
def lp(x, f, o=2): return sosfilt(butter(o, f, 'low', fs=SR, output='sos'), x)
tt = lambda d: np.arange(int(d * SR)) / SR; RN = np.random.default_rng(3)
def ken(n, rate=1.): x = np.frombuffer(subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-i', f'kenney/{n}.ogg', '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True).stdout, np.float32); x = np.interp(np.arange(0, len(x), rate), np.arange(len(x)), x); x = lp(x, 5500); return x / (abs(x).max() + 1e-9)
def nrm(x): return x / (abs(x).max() + 1e-9)
def sfx(k):
    q = tt(.4)
    if k == 'thud': return np.sin(2 * pi * (70 * q + 4 * (1 - np.exp(-30 * q)))) * np.exp(-q * 11) * np.minimum(1, q / .003)
    if k == 'crash': a = nrm(ken('metalPot2', .8)); b = np.concatenate([sfx('thud'), np.zeros(SR)]); b[:min(len(a), len(b))] += .55 * a[:len(b)]; return nrm(b)
    if k == 'splash': q = tt(1.); return nrm(bp(RN.normal(0, 1, len(q)), 150, 1700) * np.exp(-q * 4.5) * np.minimum(1, q / .01))
    if k == 'boing': q = tt(.6); return np.sin(2 * pi * (170 * q - 40 * q * q) + 1.3 * np.sin(2 * pi * 8 * q)) * np.exp(-q * 6) * np.minimum(1, q / .01)
    if k == 'pop': q = tt(.12); return np.sin(2 * pi * (300 * q + 1600 * q * q)) * np.exp(-q * 26) * np.minimum(1, q / .002)
    if k == 'whoosh': q = tt(.4); return nrm(bp(RN.normal(0, 1, len(q)), 250, 1500) * np.sin(pi * q / .4) ** 2)
    if k == 'click': return ken('switch3')
    if k == 'step': return ken('footstep02')
    if k == 'crumble': return ken('dieShuffle1', .7)
    if k == 'sad': q = tt(1.2); return sum(np.sin(2 * pi * f * (q - a)) * (q > a) * np.exp(-np.maximum(0, q - a) * 5) for f, a in ((330, 0), (311, .22), (294, .44), (262, .66))) * .4
    if k == 'ding': q = tt(.9); return (np.sin(2 * pi * 784 * q) + .4 * np.sin(2 * pi * 1176 * q)) * np.exp(-q * 5) * np.minimum(1, q / .003) * .6
    if k == 'blip': q = tt(.08); return lp(np.sign(np.sin(2 * pi * 440 * q)), 3000) * .5
    if k == 'hit8': q = tt(.35); return lp(np.sign(np.sin(2 * pi * (420 * q - 500 * q * q))), 2500) * np.exp(-q * 7) * .6
    if k == 'slap': return nrm(ken('cardPlace1', .7) if True else 0)
    raise KeyError(k)
def music(kind, T):
    y = np.zeros(int(T * SR) + SR)
    def n(t, f, d, g, h=(1, .35, .12), att=.006, dec=5):
        q = tt(d); x = sum(a * np.sin(2 * pi * f * (i + 1) * q) for i, a in enumerate(h)) * np.exp(-q * dec) * np.minimum(1, q / att) * np.minimum(1, (d - q) / .02); i = int(t * SR); x = x[:max(0, len(y) - i)]; y[i:i + len(x)] += x * g
    m = lambda k: 440 * 2 ** ((k - 69) / 12)
    P = dict(sneak=(.25, [45, 0, 52, 0, 48, 0, 52, 51], [0, 60, 0, 64, 0, 63, 0, 59]), folk=(.21, [38, 0, 45, 0, 38, 45, 0, 45], [62, 0, 65, 67, 0, 69, 67, 65]), swing=(.21, [36, 0, 43, 0, 40, 0, 45, 43], [0, 60, 64, 67, 0, 69, 67, 64]), lofi=(.33, [41, 0, 0, 48, 43, 0, 0, 38], [60, 64, 0, 67, 59, 0, 65, 62]), chip=(.15, [33, 45, 33, 45, 36, 48, 31, 43], [69, 0, 72, 0, 76, 74, 72, 67]), waltz=(.3, [43, 0, 0, 38, 0, 0], [0, 62, 67, 0, 66, 69]))[kind]
    st, b, a = P; i = 0
    while i * st < T - .15:
        j = i % len(b); sh = (0, 0, 5, 7)[(i // len(b)) % 4] if kind != 'folk' else 0
        if b[j]: n(i * st, m(b[j] + sh), .5, .5, dec=6)
        if a[j] and kind != 'chip': n(i * st, m(a[j] + sh), .4, .26, dec=8)
        if a[j] and kind == 'chip': q = tt(.12); x = lp(np.sign(np.sin(2 * pi * m(a[j] + sh) * q)), 2200) * np.exp(-q * 9) * .16; k = int(i * st * SR); y[k:k + len(x)] += x[:len(y) - k]
        if kind == 'folk' and j in (0, 3, 6): n(i * st, 95 if j == 0 else 150, .22, .5, (1, .2), .002, 16)
        i += 1
    if kind == 'folk': q = tt(T); d = sum(np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * 5 * q)) for f in (146.8, 220)) * .05 * np.minimum(1, q / .8); y[:len(d)] += d
    y = lp(y, 2600); return nrm(y[:int(T * SR)])
class Voice:
    """starts: list of seconds. env(n, t) = mouth 0..1 of line n"""
    def __init__(s, sid, starts): s.L = [(sf.read(f'vo/{sid}_{i}.wav')[0], t) for i, t in enumerate(starts)]
    def env(s, n, t):
        a, t0 = s.L[n]; i = int((t - t0) * SR)
        if i < 0 or i >= len(a): return 0.
        return cl(float(np.sqrt((a[max(0, i - 900):i + 900] ** 2).mean())) / .17) ** .8
    def on(s, n, t): a, t0 = s.L[n]; return t0 - .05 <= t < t0 + len(a) / SR + .3
def mixdown(path, T, voice=None, ev=(), mus=None, mg=.13):
    y = np.zeros(int(T * SR)); d = np.zeros_like(y)
    if voice:
        for a, t0 in voice.L: i = int(t0 * SR); q = a[:len(y) - i]; y[i:i + len(q)] += q; d[i:i + len(q)] = 1
    d = lp(d, 5, 1); f = np.zeros_like(y)
    for t0, k, g in ev: x = sfx(k); i = int(max(0, t0) * SR); x = x[:max(0, len(y) - i)]; f[i:i + len(x)] += x * g
    if mus: f += music(mus, T)[:len(y)] * mg * (1 - .5 * d)
    y = y * 1.25 + f * .6; y = np.tanh(y); n = int(.06 * SR); y[-n:] *= np.linspace(1, 0, n); sf.write(path, y, SR)
