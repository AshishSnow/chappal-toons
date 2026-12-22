"""INK 3 (Dec 2026): the upgraded rig for the INK one-shots. Same cast, same 8 colours, new way of moving and lighting.
  Track       pose keys that are blended by springs (nothing ever snaps: every pose has ease-in, overshoot, settle)
  Walker      feet planted on the floor from the distance walked (no sliding), hip bob, arm swing
  draw_char   jointed body: IK arms + legs, bending spine, hands with fingers, heads that TURN (yaw), eyelids, soft mouths,
              hair that follows late
  Layer       every character is drawn on its own layer, then lit: form shadow away from the lamp, warm rim towards it
  Set         the room is painted once as a big picture (rich detail costs nothing per frame), the camera slides over it"""
import cairo, math, random
import numpy as np, cv2
W, H = 1080, 1920
def hx(h): return tuple(int(h[i:i+2], 16) / 255 for i in (0, 2, 4))
C = {k: hx(v) for k, v in dict(ink='15121A', paper='F3E6CC', navy='24365A', teal='2E8A8C', brick='A63D35', skin='E8AE7E', yellow='F4C543', orange='FF5A36').items()}
def mix(a, b, k): a = C[a] if isinstance(a, str) else a; b = C[b] if isinstance(b, str) else b; return tuple(x + (y - x) * k for x, y in zip(a, b))
def col(c): return C[c] if isinstance(c, str) else c
def lerp(a, b, t): return a + (b - a) * t
def clamp(t, a=0.0, b=1.0): return max(a, min(b, t))
def ease(t): t = clamp(t); return t * t * (3 - 2 * t)
def seg(t, a, b): return ease((t - a) / (b - a))
def lin(t, ks):
    if t <= ks[0][0]: return ks[0][1]
    for (a, u), (b, v) in zip(ks, ks[1:]):
        if t < b: return lerp(u, v, (t - a) / (b - a))
    return ks[-1][1]
def glide(t, ks):
    """like lin but every leg eases in and out"""
    if t <= ks[0][0]: return ks[0][1]
    for (a, u), (b, v) in zip(ks, ks[1:]):
        if t < b: k = (t - a) / (b - a); k = lerp(k, ease(k), .55); return lerp(u, v, k)
    return ks[-1][1]
def spline(t, ks):
    xs = [k[0] for k in ks]; ys = [k[1] for k in ks]; d = [(ys[i + 1] - ys[i]) / (xs[i + 1] - xs[i]) for i in range(len(xs) - 1)]
    m = [0] + [0 if d[i - 1] * d[i] <= 0 else 2 * d[i - 1] * d[i] / (d[i - 1] + d[i]) for i in range(1, len(d))] + [0]; i = max(0, min(len(d) - 1, sum(x <= t for x in xs) - 1)); h = xs[i + 1] - xs[i]; u = clamp((t - xs[i]) / h)
    return (2 * u ** 3 - 3 * u * u + 1) * ys[i] + (u ** 3 - 2 * u * u + u) * h * m[i] + (-2 * u ** 3 + 3 * u * u) * ys[i + 1] + (u ** 3 - u * u) * h * m[i + 1]
def spring(s, dur=.3, z=.62):
    """0 -> 1 after s seconds: leaves softly, overshoots a little, settles"""
    if s <= 0: return 0.0
    w = 5.2 / dur; wd = w * math.sqrt(1 - z * z); return 1 - math.exp(-z * w * s) * (math.cos(wd * s) + z * w / wd * math.sin(wd * s))

class Track:
    def __init__(self, base, keys):
        self.base = dict(base); self.ch = {}; cur = dict(base)
        for k in sorted(keys, key=lambda k: k[0]):
            t, d = k[0], k[1]; dur = k[2] if len(k) > 2 else .28; z = k[3] if len(k) > 3 else .62
            for p, v in d.items():
                if v != cur[p]: self.ch.setdefault(p, []).append((t, v - cur[p], dur, z)); cur[p] = v
    def __call__(self, t):
        o = dict(self.base)
        for p, L in self.ch.items(): o[p] += sum(dv * spring(t - t0, d, z) for t0, dv, d, z in L if t > t0)
        return o

class Walker:
    """x(t) -> feet that stay where they are put down"""
    def __init__(self, xf, T, cyc):
        self.xf = xf; self.dt = 1 / 240; ts = np.arange(-.5, T + .5, self.dt); xs = np.array([xf(t) for t in ts]); v = np.gradient(xs, self.dt)
        self.d = np.concatenate([[0], np.cumsum(np.abs(np.diff(xs)))]); self.v = v; k = np.hanning(49); k /= k.sum(); self.w = np.convolve(np.clip(np.abs(v) / 150, 0, 1), k, 'same'); self.cyc = cyc; self.vs = np.convolve(v, k, 'same')
    def __call__(self, t, lift=1.0):
        i = int(clamp((t + .5) / self.dt, 0, len(self.d) - 1)); w = float(self.w[i]); v = float(self.vs[i]); cyc = self.cyc * clamp(.55 + abs(v) / 700, .55, 1.5); ph = self.d[i] / self.cyc; dirn = 1 if v >= 0 else -1; S = self.cyc * .5; out = []
        for off in (0, .5):
            p = (ph + off) % 1
            if p < .5: fx, fy = S * (.5 - p / .5), 0
            else: u = (p - .5) / .5; fx, fy = S * (-.5 + ease(u)), -math.sin(math.pi * u) ** .8 * self.cyc * .17 * lift
            out.append((fx * dirn * w, fy * w))
        return out, w, math.cos(4 * math.pi * ph) * w, math.sin(2 * math.pi * ph) * w * dirn, v       # feet, weight, bob, swing, speed

# ------------------------------------------------------------ smooth ink drawing
def smooth(c, pts, closed=True, k=.5):
    """Catmull-Rom curve through the points"""
    n = len(pts); P = lambda i: pts[i % n] if closed else pts[max(0, min(n - 1, i))]; c.new_path(); c.move_to(*pts[0])
    for i in range(n if closed else n - 1):
        a, b, d, e = P(i - 1), P(i), P(i + 1), P(i + 2); f = k / 3 * 1.0
        c.curve_to(b[0] + (d[0] - a[0]) * f, b[1] + (d[1] - a[1]) * f, d[0] - (e[0] - b[0]) * f, d[1] - (e[1] - b[1]) * f, d[0], d[1])
    if closed: c.close_path()
def poly(c, pts): c.new_path(); c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.close_path()
def fill(c, cl, a=1, keep=False): c.set_source_rgba(*col(cl), a); (c.fill_preserve if keep else c.fill)()
def stroke(c, w, cl='ink', a=1, keep=False): c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(w); c.set_source_rgba(*col(cl), a); (c.stroke_preserve if keep else c.stroke)()
def inked(c, pts, cl, w=6, closed=True, k=.5, hard=False):
    """flat fill + ink line that is heavier underneath (like a brush pen)"""
    for dx, dy in ((0, 0), (w * .16, w * .34)):
        c.save(); c.translate(dx, dy); (poly(c, pts) if hard else smooth(c, pts, closed, k)); stroke(c, w); c.restore()
    poly(c, pts) if hard else smooth(c, pts, closed, k); fill(c, cl)
    (poly(c, pts) if hard else smooth(c, pts, closed, k)); stroke(c, w * .42)
def tube(c, pts, w0, cl, ink=6, w1=None, k=.55):
    """a limb: one soft tapering sleeve through the joints"""
    w1 = w1 or w0; n = 14; Q = []; m = len(pts)
    for i in range(n + 1):                                                    # rounded joints: quadratic through the elbow
        u = i / n
        if m == 3: a, b, d = pts; q = [(2 * b[j] - .5 * a[j] - .5 * d[j]) for j in (0, 1)]; q = [lerp(b[j], q[j], k) for j in (0, 1)]; Q.append(tuple((1 - u) ** 2 * a[j] + 2 * u * (1 - u) * q[j] + u * u * d[j] for j in (0, 1)))
        else: Q.append((lerp(pts[0][0], pts[1][0], u), lerp(pts[0][1], pts[1][1], u)))
    L, R = [], []
    for i, p in enumerate(Q):
        a, b = Q[max(0, i - 1)], Q[min(n, i + 1)]; dx, dy = b[0] - a[0], b[1] - a[1]; l = math.hypot(dx, dy) or 1; hw = lerp(w0, w1, i / n) / 2; L.append((p[0] - dy / l * hw, p[1] + dx / l * hw)); R.append((p[0] + dy / l * hw, p[1] - dx / l * hw))
    a0 = math.atan2(L[0][1] - Q[0][1], L[0][0] - Q[0][0]); s0 = 1 if math.cos(a0) * (Q[1][1] - Q[0][1]) - math.sin(a0) * (Q[1][0] - Q[0][0]) > 0 else -1
    P = L + R[::-1] + [(Q[0][0] + w0 / 2 * math.cos(a0 + math.pi + s0 * k_ * math.pi / 6), Q[0][1] + w0 / 2 * math.sin(a0 + math.pi + s0 * k_ * math.pi / 6)) for k_ in range(1, 6)]   # round shoulder
    for dx, dy in ((0, 0), (ink * .16, ink * .34)): c.save(); c.translate(dx, dy); poly(c, P); stroke(c, ink); c.restore()
    poly(c, P); fill(c, cl); return Q
def ell(c, x, y, rx, ry, a=0): c.save(); c.translate(x, y); c.rotate(a); c.scale(max(.01, rx), max(.01, ry)); c.new_path(); c.arc(0, 0, 1, 0, 7); c.restore()
def ikj(a, b, l1, l2, sgn):
    dx, dy = b[0] - a[0], b[1] - a[1]; D = math.hypot(dx, dy) or 1; d = min(D, (l1 + l2) * .999); h = math.sqrt(max(0, l1 * l1 - ((l1 * l1 - l2 * l2 + d * d) / (2 * d)) ** 2)); m = (l1 * l1 - l2 * l2 + d * d) / (2 * d); ux, uy = dx / D, dy / D
    return (a[0] + ux * m - uy * h * sgn, a[1] + uy * m + ux * h * sgn), (a[0] + ux * d, a[1] + uy * d)

# ------------------------------------------------------------ the cast (same people, better built)
KID = dict(n='KID', leg=96, tor=118, sh=44, hip=36, R=88, arm=104, aw=32, lw=36, neck=2, shirt='teal', trim='yellow', pants='navy', shoe='orange', cyc=130)
MOM = dict(n='MOM', leg=222, tor=162, sh=54, hip=44, R=72, arm=168, aw=32, lw=42, neck=20, shirt='brick', trim='paper', pants='navy', shoe='yellow', cyc=270)
DAD = dict(n='DAD', leg=168, tor=212, sh=92, hip=62, R=80, arm=192, aw=44, lw=54, neck=4, shirt='orange', trim='paper', pants='navy', shoe='brick', cyc=240)
BASE = dict(crouch=0, lean=0, bend=0, yaw=0, tilt=0, hy=0, lx=-70, ly=80, rx=70, ry=80, lg=.55, rg=.55, open=1, px=0, py=0, brow=0, bh=0, mw=.3, mo=0, ms=.3, sq=0, dy=0, flx=0, fly=0, frx=0, fry=0, fw=0, blush=0, tuck=0)
FACE = dict(KID=[(-.9,-.35),(-.62,-.86),(0,-1.0),(.62,-.86),(.9,-.35),(.97,.2),(.74,.7),(.3,.95),(-.3,.95),(-.74,.7),(-.97,.2)],
            MOM=[(-.78,-.45),(-.45,-.92),(0,-1.0),(.45,-.92),(.78,-.45),(.82,.15),(.58,.72),(.2,1.1),(-.2,1.1),(-.58,.72),(-.82,.15)],
            DAD=[(-.72,-.6),(-.42,-.96),(0,-1.0),(.42,-.96),(.72,-.6),(.84,.0),(.98,.52),(.62,1.0),(-.62,1.0),(-.98,.52),(-.84,.0)])

def hand(c, p, ang, grip, s=1.0, thumb=1):
    """palm + thumb + three fingers that open (grip 0) or close (grip 1)"""
    c.save(); c.translate(*p); c.rotate(ang); c.scale(s, s * thumb); L = lerp(21, 7, clamp(grip)); F = [(-.52, .86), (0, 1.0), (.52, .86)]
    for w, cl in ((17.5, 'ink'), (10.5, 'skin')):
        for a, l in F: a *= lerp(1, .4, clamp(grip)); c.new_path(); c.move_to(6 * math.cos(a), 11 * a); c.line_to((13 + L * l) * math.cos(a), 11 * a + (8 + L * l) * math.sin(a)); stroke(c, w, cl)
        c.new_path(); c.move_to(0, -8); c.line_to(9, -19 + 4 * grip); stroke(c, w, cl)
        if cl == 'ink': ell(c, 2, 0, 18.5, 18); fill(c, 'ink')
    ell(c, 2, 0, 15, 14.5); fill(c, 'skin'); c.restore()

def eye(c, x, y, r, op, px, py, side, ms, wk):
    """white + lid + big shiny pupil; closes into a happy or a sleepy curve"""
    rx = r * wk
    if op < .16:
        c.new_path(); d = -.55 if ms > .25 else .4; c.move_to(x - rx * 1.05, y + .1 * r); c.curve_to(x - rx * .5, y + d * r * 1.3, x + rx * .5, y + d * r * 1.3, x + rx * 1.05, y + .1 * r); stroke(c, r * .27); return
    big = max(1, op); ry = r * 1.18 * (1 + .25 * (big - 1)); rx *= 1 + .18 * (big - 1)
    c.save(); ly = y - ry + (1 - op) * ry * 1.25; lo = y + ry * (.45 + .6 * op) if op < .8 else y + 3 * r
    if op < 1: c.new_path(); c.rectangle(x - 3 * r, ly, 6 * r, lo - ly); c.clip()
    ell(c, x, y, rx + r * .13, ry + r * .13); fill(c, 'ink'); ell(c, x, y, rx, ry); fill(c, (1, .985, .95)); c.save(); ell(c, x, y, rx, ry); c.clip()
    pr = r * (.56 if op < 1.15 else .56 - .55 * (op - 1.15)); pr = max(r * .3, pr); qx, qy = x + clamp(px, -1, 1) * rx * .48, y + clamp(py, -1, 1) * ry * .42
    ell(c, qx, qy, pr * min(1, wk + .12), pr * 1.12); fill(c, 'ink'); ell(c, qx - pr * .32, qy - pr * .42, pr * .34, pr * .38); fill(c, (1, 1, 1)); ell(c, qx + pr * .34, qy + pr * .42, pr * .16, pr * .16); fill(c, (1, 1, 1), .8)
    c.restore(); c.restore()
    if op < 1:                                                                # lid lines
        q = math.sqrt(max(0, 1 - ((ly - y) / ry) ** 2)) * rx * 1.12; c.new_path(); c.move_to(x - q - r * .12, ly + r * .08); c.curve_to(x - q * .4, ly - r * .06, x + q * .4, ly - r * .06, x + q + r * .12, ly + r * .08); stroke(c, r * .24)
        if op < .8: q = math.sqrt(max(0, 1 - ((lo - y) / ry) ** 2)) * rx; c.new_path(); c.move_to(x - q, lo); c.line_to(x + q, lo); stroke(c, r * .1)

def mouth(c, x, y, R, w, o, s, wk):
    """one soft shape: w width, o opening, s smile (-1..1)"""
    w = w * R * wk; o = max(0, o) * R; L, Q = (x - w, y - s * .16 * R), (x + w, y - s * .16 * R); mid = y + s * .1 * R
    if o < .05 * R: c.new_path(); c.move_to(*L); c.curve_to(x - w * .45, mid + s * .07 * R, x + w * .45, mid + s * .07 * R, *Q); stroke(c, R * .07); return
    def P(): c.new_path(); c.move_to(*L); c.curve_to(x - w * .5, mid - .12 * o, x + w * .5, mid - .12 * o, *Q); c.curve_to(x + w * 1.05, mid + o * 1.1, x - w * 1.05, mid + o * 1.1, *L); c.close_path()
    P(); fill(c, mix('ink', 'brick', .35)); c.save(); P(); c.clip(); ell(c, x, mid + o * 1.0, w * .75, o * .5); fill(c, 'orange')
    if o > .16 * R: c.rectangle(x - w, y - .3 * R, 2 * w, .3 * R + (mid - y) + .13 * o + .02 * R); fill(c, (1, .985, .95))
    c.restore(); P(); stroke(c, R * .07)

def head(c, ch, p, lag=(0, 0), hat=None):
    """centre of the skull at 0,0. yaw turns the whole face"""
    R, n = ch['R'], ch['n']; yw = clamp(p['yaw'], -1, 1); s = 1 if yw >= 0 else -1; ay = abs(yw); S = lambda pts, k=0: [(x * R + k * yw * R, y * R) for x, y in pts]; w = max(5, R * .075); fx = yw * .4 * R
    lx, ly = clamp(lag[0], -.5, .5) * R, clamp(lag[1], -.4, .4) * R; T = lambda pts, k=0, y0=-.7: [(x * R + k * yw * R + lx * max(0, y0 - y) * .55, y * R + ly * max(0, y0 - y) * .5) for x, y in pts]
    hair = mix('ink', 'navy', .28)
    if n == 'MOM':
        inked(c, [(x - yw * .5 * R, y) for x, y in T([(-.3,-1.0),(-.5,-1.42),(-.28,-1.82),(.1,-1.9),(.42,-1.62),(.44,-1.24),(.22,-.98)], 0, -.9)], hair, w)
        inked(c, S([(-.9,-.3),(-.7,-.95),(0,-1.18),(.7,-.95),(.9,-.3),(.93,.34),(.62,.72),(-.62,.72),(-.93,.34)], -.1), hair, w)
    if n == 'KID': inked(c, T([(-.98,.1),(-1.1,-.4),(-.95,-.6),(-1.18,-1.02),(-.74,-1.05),(-.7,-1.5),(-.28,-1.28),(.06,-1.72),(.32,-1.28),(.8,-1.46),(.78,-1.02),(1.2,-.92),(.98,-.55),(1.1,-.3),(.98,.1)], -.08), hair, w, k=.16)
    if n == 'DAD': inked(c, S([(-.86,.1),(-.92,-.6),(-.6,-1.1),(.6,-1.1),(.92,-.6),(.86,.1)], -.1), hair, w)
    for e in (-1, 1):                                                         # ears: the one we turn towards hides
        vis = 1 - ay if e == s else 1
        if vis > .25: ex = (e * .93 + yw * .45 * (e != s)) * R; ell(c, ex, .1 * R, .2 * R * vis + 3, .25 * R + 3); fill(c, 'ink'); ell(c, ex, .1 * R, .2 * R * vis, .25 * R); fill(c, mix('skin', 'brick', .18))
        if n == 'MOM' and vis > .25: ex = (e * .93 + yw * .45 * (e != s)) * R; ell(c, ex - lx * .1, .47 * R, 8.5, 11); fill(c, 'ink'); ell(c, ex - lx * .1, .47 * R, 5, 7.5); fill(c, 'yellow')
    F = [(x * R + yw * .07 * R * (1 + y), y * R) for x, y in FACE[n]]; inked(c, F, 'skin', w)
    c.save(); smooth(c, F); c.clip(); ell(c, -yw * .1 * R + .55 * R, .5 * R, .8 * R, 1.3 * R);
    if n == 'DAD': c.new_path(); ell(c, fx * .8, 1.0 * R, 1.15 * R, .62 * R); fill(c, mix('skin', 'navy', .35), .55)
    else: c.new_path()
    for e in (-1, 1): ell(c, fx + e * .56 * R * (1 - .3 * ay), .4 * R, .2 * R, .13 * R); fill(c, 'orange', .22 + .4 * p['blush'])
    c.restore()
    er = R * (.225 if n != 'DAD' else .2); ey = (-.02 if n != 'KID' else .06) * R; gap = .37 * R * (1 - .22 * ay)
    for e in (-1, 1):
        wk = 1 - (.38 * ay if e == s else .06 * ay); x = fx + e * gap; eye(c, x, ey, er, p['open'], p['px'], p['py'], e, p['ms'], wk)
        bx, by = x, ey - er * (1.62 + .55 * p['bh'] + .3 * max(0, p['open'] - 1)); a = -p['brow'] * .34 * e; c.new_path(); L = er * 1.05 * wk; dx, dy = L * math.cos(a), L * math.sin(a); c.move_to(bx - dx, by - dy * 1.0); c.curve_to(bx - dx * .4, by - dy * .4 - er * .3, bx + dx * .4, by + dy * .4 - er * .3, bx + dx, by + dy); stroke(c, er * (.52 if n == 'DAD' else .42))
    nx = fx * 1.35; ny = .3 * R; c.new_path(); q = s if ay > .12 else 1; c.move_to(nx - q * .02 * R, ny - .14 * R); c.curve_to(nx + q * .24 * R, ny - .02 * R, nx + q * .2 * R, ny + .13 * R, nx - q * .02 * R, ny + .08 * R); stroke(c, w * .8)
    my = {'KID': .62, 'MOM': .68, 'DAD': .74}[n] * R; mouth(c, fx * 1.12, my, R, p['mw'], p['mo'], p['ms'], 1 - .22 * ay)
    if n == 'DAD':
        mx = fx * 1.18; m = -.1 * p['mo'] * R; k = 1 - .2 * ay
        inked(c, [(mx + a * R * k, b * R + m) for a, b in [(0,.44),(.26,.42),(.52,.6),(.66,.55),(.56,.76),(.28,.72),(0,.62),(-.28,.72),(-.56,.76),(-.66,.55),(-.52,.6),(-.26,.42)]], hair, w * .6)
    if n == 'KID':
        inked(c, T([(-1.0,-.06),(-1.04,-.56),(-.6,-1.06),(0,-1.2),(.6,-1.06),(1.04,-.56),(1.0,-.06),(.82,-.4),(.66,-.2),(.44,-.5),(.18,-.22),(-.04,-.54),(-.32,-.24),(-.52,-.52),(-.76,-.2),(-.86,-.4)], .13), hair, w, k=.18)
        c.new_path(); c.move_to(-.5 * R + fx * .3, -.84 * R); c.curve_to(-.3 * R + fx * .3, -1.0 * R, 0, -1.02 * R, .14 * R + fx * .3, -.98 * R); stroke(c, w * .8, mix('navy', 'teal', .6))
    elif n == 'MOM':
        inked(c, S([(-.86,.24),(-.92,-.4),(-.5,-1.02),(.1,-1.14),(.62,-.96),(.92,-.4),(.86,.24),(.74,-.18),(.48,-.52),(.12,-.7),(-.22,-.44),(-.62,-.3)], .1), hair, w, k=.4)
        c.new_path(); c.move_to(.2 * R + fx * .3, -.95 * R); c.curve_to(.45 * R + fx * .3, -.88 * R, .62 * R + fx * .3, -.7 * R, .7 * R + fx * .3, -.5 * R); stroke(c, w * .8, mix('navy', 'teal', .5))
    else:
        inked(c, T([(-.84,.0),(-.92,-.62),(-.72,-1.16),(-.1,-1.28),(.5,-1.56),(1.0,-1.36),(.86,-1.0),(.9,-.6),(.84,.0),(.7,-.4),(.5,-.62),(-.45,-.6),(-.7,-.36)], .1), hair, w, k=.35)
        c.new_path(); c.move_to(-.3 * R + fx * .3, -1.02 * R); c.curve_to(0, -1.1 * R, .3 * R, -1.18 * R, .55 * R + fx * .3, -1.3 * R); stroke(c, w * .8, mix('navy', 'teal', .5))
    if hat: hat(c, R)

def geom(ch, p, x, y):
    """joint positions in world units"""
    leg, tor = ch['leg'], ch['tor']; hip = (x + p['hy'] * 0, y + p['dy'] - leg * (1 - p['crouch'])); pts = [hip]; a0 = p['lean']; n = 8
    for i in range(n): a = a0 + p['bend'] * (i + .5) / n; pts.append((pts[-1][0] + tor * (1 + p['sq']) / n * math.sin(a), pts[-1][1] - tor * (1 + p['sq']) / n * math.cos(a)))
    a = a0 + p['bend']; nk = ch['neck'] + ch['R'] * .82; ha = a * .55 + p['tilt']; hd = (pts[-1][0] + nk * math.sin(ha) + p['yaw'] * ch['R'] * .1, pts[-1][1] - nk * math.cos(ha) + p['hy'])
    return dict(hip=hip, sp=pts, top=pts[-1], a=a, ha=ha, head=hd)
def hands_world(ch, p, x, y): g = geom(ch, p, x, y); s = g['sp'][6]; return (s[0] + p['lx'], s[1] + p['ly']), (s[0] + p['rx'], s[1] + p['ry'])

def draw_char(c, ch, p, x, y, feet=None, lag=(0, 0), hat=None, mid=None, hold=None, back=False):
    """feet at (x, y). feet = [(dx, dy)] from the Walker, added to the pose. mid(c) draws between body and near arm. hold = {'l': (wx, wy)} pins a hand"""
    yw = clamp(p['yaw'], -1, 1); s = 1 if yw >= 0 else -1; ay = abs(yw); g = geom(ch, p, x, y); hip, top, sp = g['hip'], g['top'], g['sp']; feet = feet or [(0, 0), (0, 0)]; sh, hw = ch['sh'] * (1 - .35 * ay), ch['hip'] * (1 - .3 * ay); ca, sa = math.cos(g['a']), math.sin(g['a']); w = 6
    H_ = {}
    for e, k in ((-1, 'l'), (1, 'r')):
        q = sp[6]; H_[k] = (hold or {}).get(k) or (q[0] + p[k + 'x'], q[1] + p[k + 'y'])
    def leg(e):
        ay, yw = (0, 0) if p['crouch'] > .6 else (abs(clamp(p['yaw'], -1, 1)), clamp(p['yaw'], -1, 1)); i = 0 if e < 0 else 1; k = 'l' if e < 0 else 'r'; a = (hip[0] + e * hw * .55, hip[1] - 4); f = (x + e * (hw * .55 + p['fw']) + feet[i][0] + p['f' + k + 'x'], y + feet[i][1] + p['f' + k + 'y']); an = (f[0] - 2 * s * ay, f[1] - 16); L = (ch['leg'] - 15) / 2 * 1.005
        sg = (-s if ay > .3 else e * -1) ; j, an2 = ikj(a, an, L, L, sg); an = an2 if math.hypot(an[0] - a[0], an[1] - a[1]) > 2 * L else an; f = (an[0] + 2 * s * ay, an[1] + 16)
        tube(c, [a, j, an], ch['lw'], ch['pants'], w, ch['lw'] * .72); d = yw if ay > .15 else e * .35; tip = -math.atan2(max(0, -feet[i][1]) * .5, 30) * (1 if d > 0 else -1) * -1
        c.save(); c.translate(f[0], f[1]); c.rotate(tip * .6 * (feet[i][1] < -2)); q = 1 if d >= 0 else -1; m = .55 + .45 * min(1, abs(d) * 1.4); z = ch['lw'] / 40
        inked(c, [(-16 * z, 0), (-19 * z, -17 * z), (-8 * z, -27 * z), (10 * z, -25 * z), (q * 26 * z * m + 4 * (q < 0) * -1, -17 * z), (q * 38 * z * m, -4 * z), (q * 32 * z * m, 2)] if q > 0 else [(16 * z, 0), (19 * z, -17 * z), (8 * z, -27 * z), (-10 * z, -25 * z), (-26 * z * m, -17 * z), (-38 * z * m, -4 * z), (-32 * z * m, 2)], ch['shoe'], w * .9); c.new_path(); c.move_to(-15 * z, -3); c.line_to(q * 32 * z * m, -3); stroke(c, 4.5, 'paper'); c.restore()
    def arm(e):
        k = 'l' if e < 0 else 'r'; a = (top[0] + e * (sh - ch['aw'] * .32) * ca - 14 * -sa * 0, top[1] + e * (sh - ch['aw'] * .32) * sa + 20); hnd = H_[k]; L = ch['arm'] / 2; D = math.hypot(hnd[0] - a[0], hnd[1] - a[1])
        if D > ch['arm'] * 1.18: L = D / 2.36                                    # rubber stretch, a little
        sg = (-e if hnd[1] > a[1] - 10 else e) if ay < .35 else (s if hnd[1] > a[1] - 40 else -s); sg = sg if ay >= .35 else sg; j, hh = ikj(a, hnd, L, L, sg); Q = tube(c, [a, j, hh], ch['aw'], ch['shirt'], w, ch['aw'] * .74); an = math.atan2(Q[-1][1] - Q[-3][1], Q[-1][0] - Q[-3][0])
        c.save(); c.translate(*Q[-1]); c.rotate(an); c.rectangle(-9, -ch['aw'] * .44, 12, ch['aw'] * .88); stroke(c, 5, keep=True); fill(c, ch['trim']); c.restore()
        hand(c, (Q[-1][0] + 14 * math.cos(an), Q[-1][1] + 14 * math.sin(an)), an, p[k + 'g'], ch['aw'] / 34, 1 if e < 0 else -1)
    far = s if ay > .35 else 0
    if far: arm(far)
    for e in ((s, -s) if ay > .15 else (-1, 1)): leg(e)
    if ch['neck']: tube(c, [(top[0], top[1] + 16), (lerp(top[0], g['head'][0], .5), lerp(top[1], g['head'][1], .5))], 26, mix('skin', 'brick', .22), w)
    # torso through the bent spine
    prof = [(0, hw * 1.0), (2, hw * .98), (4, lerp(hw, sh, .5)), (6, sh * .98), (7.5, sh * .86)] if ch['n'] != 'MOM' else [(0, hw * 1.05), (2, hw * .84), (4, hw * .84), (6, sh * .98), (7.5, sh * .82)]
    def at(v, u): i = min(7, int(v)); q = (lerp(sp[i][0], sp[i + 1][0], v - i), lerp(sp[i][1], sp[i + 1][1], v - i)); a = p['lean'] + p['bend'] * v / 8; return q[0] + u * math.cos(a), q[1] + u * math.sin(a)
    P = [at(v, -u) for v, u in prof] + [at(8, -sh * .4), at(8, sh * .4)] + [at(v, u) for v, u in prof[::-1]]; inked(c, P, ch['shirt'], w, k=.42)
    c.save(); smooth(c, P, k=.42); c.clip()                                    # knitted winter sweater: zigzag, dots, hem
    for v, amp, cl in ((4.6, .55, ch['trim']), (3.3, .4, 'yellow' if ch['trim'] != 'yellow' else 'paper')):
        N = 9; c.new_path(); [c.line_to(*at(v + (amp if i % 2 else 0), (i / (N - 1) * 2 - 1 + yw * .12) * sh * 1.15)) for i in range(N)]; stroke(c, 6 if amp > .5 else 4, cl)
    for i in range(6): ell(c, *at(5.75, (i / 5 * 2 - 1 + yw * .12) * sh * .95), 3.6, 3.6); fill(c, ch['trim'])
    c.new_path(); [c.line_to(*at(.35, u * hw * 1.2)) for u in (-1, 0, 1)]; stroke(c, 15, mix(ch['shirt'], 'ink', .28))
    hd = g['head']; ell(c, hd[0] + 6, hd[1] + ch['R'] * .95, ch['R'] * .95, ch['R'] * .42); fill(c, 'ink', .28)           # the head throws a shadow on the chest
    if ch['n'] == 'MOM' or ch['n'] == 'DAD': pass
    c.restore(); c.new_path(); [c.line_to(*at(7.85, u * sh * .46)) for u in (-1, -.5, 0, .5, 1)]; stroke(c, 13); c.new_path(); [c.line_to(*at(7.85, u * sh * .46)) for u in (-1, -.5, 0, .5, 1)]; stroke(c, 8, ch['trim'])
    if back: [arm(e) for e in ((-s,) if far else (-1, 1))]                     # arms overhead go behind the head
    c.save(); c.translate(*g['head']); c.rotate(g['ha']); q = p['sq'] * .6; c.scale(1 - q * .5, 1 + q); head(c, ch, p, lag, hat); c.restore()
    if mid: mid(c)
    if not back: [arm(e) for e in ((-s,) if far else (-1, 1))]
    return g

# ------------------------------------------------------------ light
class Layer:
    """draw world things on their own sheet, light the silhouette, put it on the picture"""
    def __init__(self, cam, x0, y0, x1, y1):
        self.cam = cam; a, b = cam.px(x0, y0); d, e = cam.px(x1, y1); self.x, self.y = int(max(0, a)), int(max(0, b)); self.w, self.h = int(min(W, d)) - self.x, int(min(H, e)) - self.y; self.ok = self.w > 4 and self.h > 4
        if not self.ok: self.w = self.h = 4
        self.s = cairo.ImageSurface(cairo.FORMAT_ARGB32, self.w, self.h); self.c = cairo.Context(self.s); self.c.translate(-self.x, -self.y); cam.apply(self.c)
    def paint(self, out, ldir=(-1, -.8), warm=(1, .78, .45), rim=.5, shade=.42, tint=None, lit=1.0):
        if not self.ok: return
        self.s.flush(); a = np.ndarray((self.h, self.s.get_stride() // 4, 4), np.uint8, self.s.get_data())[:, :self.w].astype(np.float32); A = a[..., 3] / 255; z = self.cam.z
        n = math.hypot(*ldir); ux, uy = ldir[0] / n, ldir[1] / n; sh = lambda d: cv2.warpAffine(A, np.float32([[1, 0, ux * d], [0, 1, uy * d]]), (self.w, self.h))
        form = cv2.GaussianBlur(sh(24 * z), (0, 0), 6 * z); form = np.clip(1 - form, 0, 1) * A
        edge = np.clip(1 - cv2.GaussianBlur(sh(-7 * z), (0, 0), 1.4), 0, 1) * A
        rgb = a[..., :3]; nv = np.array([.42, .24, .17], np.float32) * 255 * .25; k = (shade * form)[..., None]; rgb = rgb * (1 - k) + nv * k * A[..., None]
        if tint is not None: rgb = rgb * np.array(tint[::-1], np.float32)
        rgb = rgb * lit + edge[..., None] * rim * 255 * np.array(warm[::-1], np.float32) * (.35 + .65 * np.clip(rgb.mean(2, keepdims=True) / 110, 0, 1))
        R = out[self.y:self.y + self.h, self.x:self.x + self.w]; R[:] = R * (1 - A[..., None]) + np.minimum(rgb, 255)

class Cam:
    def __init__(self, cx, cy, z, sx=0, sy=0): self.cx, self.cy, self.z, self.sx, self.sy = cx, cy, z, sx, sy
    def px(self, x, y): return (x - self.cx) * self.z + W / 2 + self.sx, (y - self.cy) * self.z + H / 2 + self.sy
    def apply(self, c): c.translate(W / 2 + self.sx, H / 2 + self.sy); c.scale(self.z, self.z); c.translate(-self.cx, -self.cy)

_GL = {}
def glow(out, cam, x, y, r, cl, a):
    """soft light added on top of the picture"""
    px, py = cam.px(x, y); r = r * cam.z
    if px + r < 0 or px - r > W or py + r < 0 or py - r > H or a <= .004: return
    if 'g' not in _GL: q = np.linspace(-1, 1, 256); d = np.hypot(*np.meshgrid(q, q)); _GL['g'] = (np.clip(1 - d, 0, 1) ** 2.2).astype(np.float32)
    x0, y0, x1, y1 = int(max(0, px - r)), int(max(0, py - r)), int(min(W, px + r)), int(min(H, py + r))
    if x1 - x0 < 2 or y1 - y0 < 2: return
    k = 255 / (2 * r); g = cv2.warpAffine(_GL['g'], np.float32([[k, 0, (x0 - px + r) * k], [0, k, (y0 - py + r) * k]]), (x1 - x0, y1 - y0), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP)
    R = out[y0:y1, x0:x1]; R += g[..., None] * a * np.array(col(cl)[::-1], np.float32) * (255 - R * .55)
def soft_shadow(out, cam, x, y, rx, ry, a):
    px, py = cam.px(x, y); rx *= cam.z; ry *= cam.z; x0, y0, x1, y1 = int(max(0, px - rx)), int(max(0, py - ry)), int(min(W, px + rx)), int(min(H, py + ry))
    if x1 - x0 < 2 or y1 - y0 < 2 or a <= 0: return
    X, Y = np.meshgrid((np.arange(x0, x1) - px) / rx, (np.arange(y0, y1) - py) / ry); g = np.clip(1 - np.hypot(X, Y), 0, 1).astype(np.float32); g = g * g * (3 - 2 * g); R = out[y0:y1, x0:x1]; R *= (1 - a * g)[..., None]; R += (a * g)[..., None] * np.array([30, 16, 12], np.float32) * .3
def subtitle(c, s, y, size, e, life=9, cl='yellow'):
    """words pop in one after another, tiny bounce"""
    c.select_font_face('Lilita One'); c.set_font_size(size); ws = s.split(' '); sp = size * .36; wd = [c.text_extents(q).x_advance for q in ws]; tot = sum(wd) + sp * (len(ws) - 1); k = min(1, 850 / tot); x = -tot / 2; out = 1 - seg(life - e, 0, .09) if life - e < .09 else 0
    for pas in (0, 1):
        x = -tot / 2
        for i, q in enumerate(ws):
            b = spring(e + .05 - i * .06, .2, .5);
            if b > .02:
                c.save(); c.translate(530, y); c.scale(k * (1 - .5 * out), k * (1 - .5 * out)); c.translate(x + wd[i] / 2, -size * .33 + (1 - b) * 40); c.scale(b, b); c.rotate(.02 * (1 if i % 2 else -1)); c.move_to(-wd[i] / 2, size * .33); c.text_path(q); c.set_line_join(cairo.LINE_JOIN_ROUND)
                if pas == 0: c.set_source_rgb(*C['ink']); c.set_line_width(size * .24); c.stroke_preserve(); c.translate(0, size * .05); c.stroke()
                else: g = cairo.LinearGradient(0, -size * .45, 0, size * .4); g.add_color_stop_rgb(0, *mix(cl, (1, 1, 1), .35)); g.add_color_stop_rgb(1, *mix(cl, 'orange', .3)); c.set_source(g); c.fill()
                c.restore()
            x += wd[i] + sp
