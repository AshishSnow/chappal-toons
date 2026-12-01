"""'Alive' toolkit (Dec 2026): makes every Short feel more animated without changing the v2 sketch style.
Use in every new scenes file:
  blink(eye, lf, seed)          -> swaps an open eye for 'closed' ~every 2.5-4 s for 3 frames (calm/idle characters)
  spring(lf, t0, dur=8)         -> 0..1 with a small overshoot: snap pose changes, lerp(a, b, spring(...))
  breathe(lf, seed)             -> small torso/head offsets for idle breathing
  light_shaft(ctx, pts, a)      -> warm diagonal window-light patch (two-tone light) in world coords
  fg_layer(surface, items, camx, camy, z) -> blurred out-of-focus foreground props that slide faster than the set (parallax)
  react_bubble(ctx, ch, pose, lf, t0, side) -> round picture-in-picture reaction of a 2nd character (upper third, safe zone)
  whip(surface, k, dirn)        -> blur-whip transition: call on the 3 frames before and after each cut (k = 1..0)
  WHIP_FRAMES = 3
The new doodle mouth kind 'shout' (teeth rows + tongue + dropped jaw) is in doodle.mouth()."""
import math, random
import cairo
import numpy as np
from eng import hx, lerp, clamp, ellipse, setc, poly
from doodle import INK, fl, ink

WHIP_FRAMES = 3


def blink(eye, lf, seed=0):
    if eye not in ('normal', 'shock', 'glare', 'smug', 'happy'):
        return eye
    period = 78 + (seed * 37) % 40          # 2.6..3.9 s
    ph = (int(lf) + seed * 23) % period
    if ph < 3 and eye != 'happy':
        return 'closed'
    return eye


def spring(lf, t0, dur=8.0):
    """eased 0..1 snap with one overshoot bounce (pose snaps in ~dur frames)"""
    t = (lf - t0) / dur
    if t <= 0:
        return 0.0
    if t >= 2.2:
        return 1.0
    return 1 - math.exp(-4.0 * t) * math.cos(2 * math.pi * 0.9 * t)


def breathe(lf, seed=0):
    s = math.sin(lf * 0.09 + seed * 1.7)
    return dict(torso=1.5 * s, head=2.0 * math.sin(lf * 0.09 + seed * 1.7 + 0.8))


def light_shaft(ctx, pts, a=0.22, col=(1.0, 0.93, 0.62)):
    """flat warm light patch with hard edges (polygon in world coords)"""
    poly(ctx, pts); setc(ctx, col + (a,)); ctx.fill()
    # faint dust motes inside the beam
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    rnd = random.Random(11)
    ctx.save(); poly(ctx, pts); ctx.clip()
    for k in range(14):
        x = rnd.uniform(min(xs), max(xs)); y = rnd.uniform(min(ys), max(ys))
        ellipse(ctx, x, y, 3, 3); setc(ctx, (1, 1, 1, 0.55)); ctx.fill()
    ctx.restore()


def fg_layer(surface, draw_fn, camx, camy, z, par=1.5, blur=21, ox=0, oy=0):
    """draw_fn(ctx) draws foreground props in a 1080x1920 screen frame (centred at camera (1080, 1200), z=1).
    They are shifted by the camera with a stronger factor (parallax), blurred (out of focus) and laid on top."""
    W, H = surface.get_width(), surface.get_height()
    fg = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(fg)
    c.translate(W / 2 + ox, H / 2 + oy); c.scale(z * par, z * par); c.translate(-camx, -camy)
    draw_fn(c)
    fg.flush()
    import cv2
    a = np.ndarray((H, fg.get_stride() // 4, 4), np.uint8, fg.get_data())[:, :W].astype(np.float32)
    a = cv2.GaussianBlur(a, (0, 0), blur / 2.5)
    surface.flush()
    b = np.ndarray((H, surface.get_stride() // 4, 4), np.uint8, surface.get_data())[:, :W]
    al = a[..., 3:4] / 255.0
    # cairo stores premultiplied colour
    b[..., :3] = np.clip(b[..., :3] * (1 - al) + a[..., :3], 0, 255).astype(np.uint8)
    surface.mark_dirty()


def react_bubble(ctx, ch, pose, lf, t0, x=210, y=760, r=150, ring=hx('ffc93c')):
    """round reaction cut-in of a second character (keep it out of faces/labels)"""
    from scenes32 import face
    from scenes6 import pop
    from eng import eout
    t = pop(lf, t0, t0 + 5)
    if t <= 0:
        return
    s = 0.6 + 0.4 * eout(t) + 0.06 * math.sin(lf * 0.5) * (1 - min(1, (lf - t0) / 12))
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(-0.05)
    ellipse(ctx, 6, 10, r + 14, r + 14); setc(ctx, (0, 0, 0, 0.3)); ctx.fill()
    ellipse(ctx, 0, 0, r + 14, r + 14); fl(ctx, ring, 6)
    ctx.save(); ellipse(ctx, 0, 0, r, r); ctx.clip()
    ctx.set_source_rgb(*hx('fff1dc')); ctx.paint()
    face(ctx, ch, pose, 0, r * 0.35, r * 0.95, 0, -1 if x > 540 else 1)
    ctx.restore()
    ellipse(ctx, 0, 0, r, r); ink(ctx, 6); ctx.stroke()
    ctx.restore()


def whip(surface, k, dirn=1):
    """blur-whip: k in 0..1 (1 = strongest, at the cut). Horizontal motion blur + slide."""
    if k <= 0:
        return
    import cv2
    W, H = surface.get_width(), surface.get_height()
    surface.flush()
    b = np.ndarray((H, surface.get_stride() // 4, 4), np.uint8, surface.get_data())[:, :W]
    L = int(6 + 90 * k)
    ker = np.zeros((1, L), np.float32); ker[0, :] = 1.0 / L
    img = cv2.filter2D(b[..., :3].copy(), -1, ker, borderType=cv2.BORDER_REPLICATE)
    sh = int(dirn * 160 * k * k)
    img = np.roll(img, sh, axis=1)
    if sh > 0:
        img[:, :sh] = img[:, sh:sh + 1]
    elif sh < 0:
        img[:, sh:] = img[:, sh - 1:sh]
    b[..., :3] = img
    surface.mark_dirty()


def whip_k(f, cuts, n=WHIP_FRAMES):
    """strength of the whip for frame f given cut frames; returns (k, dirn)"""
    for i, c in enumerate(cuts):
        d = f - c
        if -n <= d < n:
            k = 1 - (abs(d + 0.5) - 0.5) / n
            return clamp(k), (1 if i % 2 == 0 else -1)
    return 0.0, 1
