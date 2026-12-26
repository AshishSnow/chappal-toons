"""INK 4 toolkit (26 Dec 2026): physics + timing + colour on top of the ink3 rig. Demo: ink_v4_demo.py
  warp / step     hit-stop (the cast freezes on contact, then catches up, so the sound stays in sync) and adaptive ones / twos
  World           pymunk rigid bodies, simulated once, looked up by time; every contact is logged so the foley can follow it
  chains          verlet strings that trail behind a moving anchor
  shake           smooth noise, trauma squared
  grade           saturation only where there already is colour, true blacks, slow low grain"""
import math, bisect
import numpy as np, cv2, pymunk
from ink3 import W, H, ease, clamp, lerp

def warp(t, stops, catch=.35):
    """stops = [(t0, seconds)]: time stands still at t0, then runs faster until it is back in step"""
    for t0, d in stops:
        if t0 <= t < t0 + d: return t0
        if t0 + d <= t < t0 + d + catch: u = (t - t0 - d) / catch; return t0 + (d + catch) * (u + .35 * u * (1 - u))
    return t
def frozen(t, stops):
    """1 -> 0 while a stop lasts (drives the victim's vibration)"""
    return max([1 - (t - t0) / d for t0, d in stops if t0 <= t < t0 + d] or [0])
def shake(t, hits, amp=16, decay=2.2):
    tr = min(1, sum(a * max(0, 1 - (t - t0) * decay) for t0, a in hits if t >= t0)); n = lambda s: math.sin(t * 61 + s) * .5 + math.sin(t * 97 + 2.3 * s) * .3 + math.sin(t * 37 + 4.1 * s) * .2
    return amp * tr * tr * n(1), amp * tr * tr * n(5)

class World:
    """y points down. add bodies, schedule kicks / releases, bake(), then at(name, t) -> (x, y, angle)"""
    def __init__(self, T, g=3200, floor=None, dt=1 / 240):
        self.T, self.dt = T, dt; self.s = pymunk.Space(); self.s.gravity = (0, g); self.s.iterations = 20; self.b = {}; self.ev = []; self.hits = []; self.tr = {}; self.now = 0
        if floor is not None: q = pymunk.Segment(self.s.static_body, (-4000, floor + 40), (4000, floor + 40), 40); q.elasticity = .55; q.friction = .8; self.s.add(q)
        self.s.on_collision(None, None, post_solve=self._hit)
    def _hit(self, arb, space, data):
        if arb.is_first_contact and arb.total_impulse.length > 60: self.hits.append((self.now, arb.total_impulse.length / max(.1, min(b.mass for b in arb.shapes[0].body and [q.body for q in arb.shapes] if b.body_type == pymunk.Body.DYNAMIC)), arb.contact_point_set.points[0].point_a.x))
    def body(self, name, pts, x, y, mass=1, bounce=.45, rough=.6, hold=False):
        b = pymunk.Body(mass, pymunk.moment_for_poly(mass, pts)); b.position = x, y; q = pymunk.Poly(b, pts, radius=2); q.elasticity = bounce; q.friction = rough; self.s.add(b, q); self.b[name] = b; b.hold = hold; b.home = (x, y); return b
    def pin(self, name, px, py, damp=.6):
        b = self.b[name]; j = pymunk.PivotJoint(self.s.static_body, b, (px, py)); j.collide_bodies = False; self.s.add(j); b.pinj = j; b.damp = damp
    def ball(self, x, y, r, t0, t1):
        """something in the way (a head) between t0 and t1"""
        q = pymunk.Circle(self.s.static_body, r, (x, y)); q.elasticity = .75; self.ev += [(t0, lambda: self.s.add(q)), (t1, lambda: self.s.remove(q))]
    def kick(self, t, name, vx, vy, w=0):
        def go(): b = self.b[name]; b.hold = False; b.velocity = vx, vy; b.angular_velocity = w
        self.ev.append((t, go))
    def release(self, t, name): self.ev.append((t, lambda: self.s.remove(self.b[name].pinj)))
    def bake(self):
        ev = sorted(self.ev, key=lambda e: e[0]); i = 0; self.tr = {k: [] for k in self.b}
        for k in range(int(self.T / self.dt) + 2):
            self.now = k * self.dt
            while i < len(ev) and ev[i][0] <= self.now: ev[i][1](); i += 1
            for n, b in self.b.items():
                if b.hold: b.position = b.home; b.velocity = 0, 0; b.angle = 0; b.angular_velocity = 0
                elif hasattr(b, 'damp'): b.angular_velocity *= 1 - b.damp * self.dt
                self.tr[n].append((b.position.x, b.position.y, b.angle))
            self.s.step(self.dt)
        return self
    def at(self, name, t): L = self.tr[name]; return L[int(clamp(t / self.dt, 0, len(L) - 1))]

def chains(anchor, T, n=5, seg=16, strands=9, spread=8, floor=None, keep=.94, g=2600, stiff=.10, dt=1 / 120):
    """anchor(t) -> (x, y, angle of the strands' rest direction). Returns at(t) -> array (strands, n, 2)"""
    out = []; P = Q = None
    for k in range(int(T / dt) + 2):
        x, y, a = anchor(k * dt); d = np.array([math.cos(a), math.sin(a)]); nrm = np.array([-d[1], d[0]]); off = np.linspace(-1, 1, strands)
        root = np.array([x, y]) + nrm * (off * spread * 4)[:, None]; fan = np.stack([d + nrm * o * .55 for o in off]); fan /= np.linalg.norm(fan, axis=1)[:, None]
        rest = root[:, None] + fan[:, None] * (np.arange(n) * seg)[None, :, None]
        if P is None: P = rest.copy(); Q = P.copy()
        v = np.clip((P - Q) * keep, -26, 26); Q = P.copy(); P = P + v + np.array([0, g * dt * dt]); P += (rest - P) * stiff
        for _ in range(4):
            P[:, 0] = root
            for j in range(1, n): e = P[:, j] - P[:, j - 1]; l = np.linalg.norm(e, axis=1)[:, None] + 1e-6; P[:, j] = P[:, j - 1] + e / l * seg
            if floor is not None: P[..., 1] = np.minimum(P[..., 1], floor)
        out.append(P.copy())
    return lambda t: out[int(clamp(t / dt, 0, len(out) - 1))]

def grade(A, f, vig, warm=0.0, sat=1.0):
    """A: BGR float 0-255. Colour is pushed only where there is colour, walls stay calm, ink stays ink."""
    x = np.clip(A / 255, 0, 1) ** .84; hi = x.max(2, keepdims=True); lo = x.min(2, keepdims=True); s = (hi - lo) / (hi + 1e-3)
    k = (1.12 + .30 * np.clip((s - .22) / .33, 0, 1)) * sat; m = x.mean(2, keepdims=True); x = m + (x - m) * k; x -= .045 * np.clip(1 - m * 3.2, 0, 1)
    x[..., 2] *= 1 + .05 * warm; x[..., 0] *= 1 - .07 * warm; g = np.random.default_rng(f // 4).normal(0, 1.5, (H // 2, W // 2)).astype(np.float32)
    return np.clip(x * 255 * vig + cv2.resize(g, (W, H))[..., None], 0, 255).astype(np.uint8)
