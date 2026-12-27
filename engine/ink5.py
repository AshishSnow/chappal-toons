"""INK 5 toolkit (27 Dec 2026, Ashish: "HDRI sky, procedural noise, shader, normal map, subsurface scattering, particles, volumetric light,
motion blur, colour grade"). Everything here keeps the flat 2D ink look and adds light and depth on top. Demo: ink5_demo.py (snowsuit scene).

  noise / fbm        procedural value noise (numpy, seeded, tileable enough) for clouds, plaster, fabric grain
  Sky                procedural HDRI panorama (sun disc + glow, sky gradient, fbm clouds) in linear light; gives the window/door view AND
                     image-based light: sun colour + direction, sky fill (from above) and ground bounce (from below)
  shade_layer        the per-layer SHADER: alpha + ink lines -> pillow height per colour region -> NORMAL MAP (+ fbm bump) ->
                     wrap-diffuse key from the sun, HDRI fill/bounce, soft Blinn spec, Fresnel rim; SUBSURFACE SCATTERING on skin
                     (blurred light, red-orange terminator, glowing thin edges); ink lines stay pure ink
  Particles          world-space particle systems with depth (dust motes, snow, sparkle); near ones are big + soft (bokeh)
  god_rays           screen-space VOLUMETRIC LIGHT: bright openings -> radial blur toward the light source, minus what blocks them
  motion_blur        shutter-weighted sub-frame accumulation (180 deg shutter) for fast moves
  grade5             filmic tone curve, split toning (cool shadows / warm highlights), bloom on highlights, vignette, grain"""
import math, numpy as np, cv2
from ink3 import W, H, C, clamp, ease

# ============================================================ procedural noise
def noise(w, h, cell, seed=0):
    """smooth value noise 0..1 on a w x h grid, feature size `cell` px"""
    r = np.random.default_rng(seed); g = r.random((int(h / cell) + 3, int(w / cell) + 3)).astype(np.float32)
    return cv2.resize(g, (int(g.shape[1] * cell), int(g.shape[0] * cell)), interpolation=cv2.INTER_CUBIC)[:h, :w]
def fbm(w, h, cell=64, oct=5, seed=0, gain=.5):
    out = np.zeros((h, w), np.float32); a = 1; s = 0
    for o in range(oct): out += a * noise(w, h, max(1.5, cell / 2 ** o), seed + 17 * o); s += a; a *= gain
    return out / s

# ============================================================ HDRI sky
class Sky:
    """equirectangular panorama, linear RGB (BGR order for cv2). sun_az / sun_el in radians"""
    def __init__(self, w=1024, h=512, sun_az=-.9, sun_el=.42, turbid=.35, cloud=.55, seed=4, snowy=True):
        self.w, self.h = w, h; u = (np.arange(w) + .5) / w * 2 * math.pi - math.pi; v = math.pi / 2 - (np.arange(h) + .5) / h * math.pi; az, el = np.meshgrid(u, v)
        d = np.stack([np.cos(el) * np.sin(az), np.sin(el), np.cos(el) * np.cos(az)], -1); s = np.array([math.cos(sun_el) * math.sin(sun_az), math.sin(sun_el), math.cos(sun_el) * math.cos(sun_az)])
        mu = np.clip((d * s).sum(-1), -1, 1); up = np.clip(d[..., 1], 0, 1)
        zen = np.array([.92, .52, .22]); hor = np.array([.98, .93, .86]) if snowy else np.array([.95, .85, .70])            # BGR
        sky = hor + (zen - hor) * (up ** .45)[..., None]
        sky += (np.exp((mu - 1) * 6) * .55 * (1 + turbid))[..., None] * np.array([.75, .9, 1.0])                         # sun glow
        sky += (np.exp((mu - 1) * 900) * 18)[..., None] * np.array([.9, 1.0, 1.0])                                        # sun disc (HDR)
        cl = fbm(w, h, 96, 5, seed); cl = np.clip((cl - (.52 + (.5 - cloud) * .4)) / .16, 0, 1) ** .8 * np.clip(up * 6, 0, 1)
        lit = .85 + .35 * np.exp((mu - 1) * 3)
        sky = sky * (1 - cl[..., None] * .8) + cl[..., None] * lit[..., None] * np.array([.97, .97, 1.0]) * 1.05
        gnd = np.array([.92, .93, .95]) if snowy else np.array([.45, .55, .6]); dn = np.clip(-d[..., 1], 0, 1)
        sky = np.where((d[..., 1] < 0)[..., None], gnd * (.75 + .25 * (1 - dn))[..., None] * (.9 + .1 * fbm(w, h, 24, 3, seed + 5))[..., None], sky)
        self.img = sky.astype(np.float32); self.sun = s
        wgt = np.cos(el)                                                                                            # solid angle
        top = (d[..., 1] > .2) & (np.exp((mu - 1) * 900) < .01); bot = d[..., 1] < -.1
        self.fill = (self.img[top] * wgt[top][:, None]).sum(0) / wgt[top].sum(); self.bounce = (self.img[bot] * wgt[bot][:, None]).sum(0) / wgt[bot].sum()
        self.sun_col = np.array([.86, .96, 1.0]); self.exp = .72                                                                    # warm-white key (BGR)
    def view(self, w, h, yaw=0., pitch=.08, fov=1.0):
        """a pinhole look into the panorama (for a window or a door), tone-mapped to 0..255 BGR"""
        x = (np.arange(w) - w / 2) / (w / 2) * math.tan(fov / 2); y = -(np.arange(h) - h / 2) / (w / 2) * math.tan(fov / 2); X, Y = np.meshgrid(x, y)
        d = np.stack([X, Y, np.ones_like(X)], -1); d /= np.linalg.norm(d, axis=-1, keepdims=True)
        cp, sp = math.cos(pitch), math.sin(pitch); d = np.stack([d[..., 0], d[..., 1] * cp + d[..., 2] * sp, -d[..., 1] * sp + d[..., 2] * cp], -1)
        az = np.arctan2(d[..., 0], d[..., 2]) + yaw; el = np.arcsin(np.clip(d[..., 1], -1, 1))
        mx = ((az + math.pi) % (2 * math.pi) / (2 * math.pi) * self.w).astype(np.float32); my = ((math.pi / 2 - el) / math.pi * self.h).astype(np.float32)
        return tone(cv2.remap(self.img, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP), self.exp)
def tone(x, exp=1.0):
    """ACES-ish filmic curve, linear -> 0..255"""
    x = x * exp; y = (x * (2.51 * x + .03)) / (x * (2.43 * x + .59) + .14); return np.clip(y ** (1 / 2.2) * 255, 0, 255)

# ============================================================ the layer shader: normal map + light + SSS
SKIN = np.array(C['skin'][::-1], np.float32) * 255
_BUMP = {}
def _bump(w, h):
    k = (w // 64 + 1, h // 64 + 1)
    if k not in _BUMP: _BUMP[k] = fbm(k[0] * 64, k[1] * 64, 6, 3, 11) - .5
    return _BUMP[k][:h, :w]
def normal_map(A, rgb, z=1.0, pillow=22., bump=.6):
    """A: alpha 0..1, rgb: BGR 0..255. Ink lines split the silhouette into regions; every region gets its own soft pillow."""
    lum = rgb.mean(2); fillm = ((A > .5) & (lum > 70 * np.maximum(A, .01))).astype(np.uint8)
    dt = cv2.distanceTransform(fillm, cv2.DIST_L2, 5); R = pillow * z; hgt = 1 - (1 - np.clip(dt / R, 0, 1)) ** 2
    hgt = cv2.GaussianBlur(hgt, (0, 0), max(.8, 1.2 * z)) + bump * _bump(*A.shape[::-1]) * fillm * .06
    gy, gx = np.gradient(hgt * R * .9); n = np.dstack([-gx, -gy, np.ones_like(gx)]); n /= np.linalg.norm(n, axis=2, keepdims=True)
    return n, fillm.astype(np.float32), hgt
def shade_layer(rgb, A, z, sky, light=(-.55, -.62, .56), amount=.55, spec=.18, sss=1.0):
    """returns the lit rgb (BGR float). amount: how far from the flat ink fills (0 = untouched)"""
    n, fm, hgt = normal_map(A, rgb, z); L = np.array(light, np.float32); L /= np.linalg.norm(L)
    nl = (n * L).sum(2); wrap = np.clip((nl + .35) / 1.35, 0, 1)                                       # wrap diffuse = soft terminator
    up = np.clip(-n[..., 1], 0, 1); dn = np.clip(n[..., 1], 0, 1)
    env = sky.fill[None, None] * (.42 + .25 * up)[..., None] + sky.bounce[None, None] * (.16 * dn)[..., None]
    key = sky.sun_col[None, None] * wrap[..., None] * .78
    Hh = L + np.array([0, 0, 1], np.float32); Hh /= np.linalg.norm(Hh); sp = np.clip((n * Hh).sum(2), 0, 1) ** 28 * spec
    fres = (1 - np.clip(n[..., 2], 0, 1)) ** 3 * .35
    # ---- subsurface scattering on skin: light bleeds through, shadows go warm red instead of grey
    d = np.linalg.norm(rgb - SKIN[None, None], axis=2); skin = np.clip(1 - (d - 25) / 40, 0, 1) * fm
    if sss and skin.max() > 0:
        wb = cv2.GaussianBlur(wrap, (0, 0), 6 * z); term = np.clip(wb - wrap, 0, 1) + np.clip(.5 - np.abs(wrap - .45), 0, .5) * .5
        thin = np.clip(1 - cv2.distanceTransform((skin > .3).astype(np.uint8), cv2.DIST_L2, 3) / (9 * z), 0, 1) * skin      # ears / edges glow
        key = key * (1 - skin[..., None] * sss * .5) + (sky.sun_col * wb[..., None] * .78) * (skin[..., None] * sss * .5)
        scatter = (term * .55 + thin * .35)[..., None] * np.array([.18, .32, .95], np.float32) * skin[..., None] * sss
    else: scatter = 0
    light_ = env + key + scatter
    lit = rgb * light_ * 1.08 + (sp + fres * up)[..., None] * 255 * np.array([1, 1, 1], np.float32) * .9
    k = (amount * fm)[..., None]; return rgb * (1 - k) + np.minimum(lit, 255) * k, hgt

ACTIVE = [True]
def install(sky, amount=.55):
    """swap ink3.Layer.paint for the INK 5 shader (keeps its contact shadow + rim)"""
    import ink3
    old = ink3.Layer.paint
    def paint(self, out, ldir=(-1, -.8), warm=(1, .78, .45), rim=.5, shade=.42, tint=None, lit=1.0):
        if not self.ok: return
        if not ACTIVE[0]: return old(self, out, ldir, warm, rim, shade, tint, lit)
        self.s.flush(); a = np.ndarray((self.h, self.s.get_stride() // 4, 4), np.uint8, self.s.get_data())[:, :self.w].astype(np.float32); A = a[..., 3] / 255
        rgb = a[..., :3] / np.maximum(A[..., None], 1e-3); rgb, hgt = shade_layer(rgb, A, self.cam.z, sky, amount=amount)
        q = np.clip(rgb * A[..., None], 0, 255); a[..., :3] = q
        # write back premultiplied so the old routine still does the ambient occlusion + rim pass on top
        buf = np.ndarray((self.h, self.s.get_stride() // 4, 4), np.uint8, self.s.get_data()); buf[:, :self.w] = np.clip(a, 0, 255).astype(np.uint8); self.s.mark_dirty()
        old(self, out, ldir, warm, rim * .6, shade * .6, tint, lit)
    ink3.Layer.paint = paint

# ============================================================ particles
class Particles:
    """world-space particles, depth d in 0.6 (far) .. 1.6 (near, big, soft, faster parallax)"""
    def __init__(self, n, box, seed=0, kind='dust'):
        r = np.random.default_rng(seed); self.p = np.c_[r.uniform(box[0], box[2], n), r.uniform(box[1], box[3], n)]; self.d = r.uniform(.6, 1.6, n); self.ph = r.uniform(0, 6.3, n); self.kind = kind; self.box = box; self.sz = r.uniform(.6, 1.4, n)
    def pos(self, t):
        x0, y0, x1, y1 = self.box; p = self.p.copy()
        if self.kind == 'snow': p[:, 1] = y0 + (p[:, 1] - y0 + t * 90 * self.d) % (y1 - y0); p[:, 0] += 40 * np.sin(t * .9 + self.ph) - t * 70 * self.d
        else: p[:, 0] += 30 * np.sin(t * .35 + self.ph); p[:, 1] += 22 * np.sin(t * .27 + 1.7 * self.ph) - 6 * t
        p[:, 0] = x0 + (p[:, 0] - x0) % (x1 - x0); return p
    def draw(self, out, cam, t, beam=None, near=False):
        """adds particles; beam(x, y screen) -> 0..1 brightness (dust only shows inside light shafts)"""
        P = self.pos(t); sel = self.d > 1.15 if near else self.d <= 1.15; L = np.zeros((H // 2, W // 2), np.float32)
        for (x, y), d, s in zip(P[sel], self.d[sel], self.sz[sel]):
            px = (x - cam.cx) * cam.z * d + W / 2 + cam.sx; py = (y - cam.cy) * cam.z * d + H / 2 + cam.sy
            if not (-40 < px < W + 40 and -40 < py < H + 40): continue
            b = 1.0 if beam is None else float(beam[int(clamp(py / 2, 0, H / 2 - 1)), int(clamp(px / 2, 0, W / 2 - 1))])
            if b < .03: continue
            r = (2.2 if self.kind == 'dust' else 3.6) * s * d ** 2 * cam.z; cv2.circle(L, (int(px / 2), int(py / 2)), max(1, int(r)), float(b * (1.0 if not near else .7)), -1, cv2.LINE_AA)
        if near: L = cv2.GaussianBlur(L, (0, 0), 3)                                                       # bokeh
        else: L = cv2.GaussianBlur(L, (0, 0), .7)
        L = cv2.resize(L, (W, H))[..., None]; col = np.array([235, 245, 255], np.float32) if self.kind == 'snow' else np.array([200, 235, 255], np.float32)
        out[:] = out * (1 - L * .85) + col * L * .85 if self.kind == 'snow' else out + col * L * .55

# ============================================================ volumetric light
def god_rays(out, src, tint=(.85, .95, 1.0), strength=.55, decay=.93, n=26, thr=225):
    """screen-space light shafts: the brightest openings (door, windows) smeared toward the light source.
    Characters in front of the opening are dark in `out`, so they cut real shadows into the beams. Returns the beam mask (half res)"""
    s = cv2.resize(out, (W // 2, H // 2)).astype(np.float32); lum = s.mean(2); m = np.clip((lum - thr) / 25, 0, 1); cx, cy = src[0] / 2, src[1] / 2
    acc = np.zeros_like(m); cur = m.copy(); w = 1.0
    for i in range(n):
        k = 1 - .035 * (i + 1); M = np.float32([[k, 0, cx * (1 - k)], [0, k, cy * (1 - k)]]); acc += cv2.warpAffine(m, M, (W // 2, H // 2)) * w; w *= decay
    acc = cv2.GaussianBlur(acc / n, (0, 0), 2) * strength; full = cv2.resize(acc, (W, H))[..., None]
    out[:] = out + full * 255 * np.array(tint[::-1], np.float32) * (1 - out / 300)
    return acc

# ============================================================ motion blur
def motion_blur(render_t, t, dt, samples=5, shutter=.5):
    """box-filtered shutter: `samples` renders spread over shutter * dt around t (180 deg shutter = .5)"""
    if samples <= 1: return render_t(t)
    acc = None
    for i in range(samples):
        o = (i / (samples - 1) - .5) * shutter * dt; w = 1 - .5 * abs(i / (samples - 1) - .5); f = render_t(t + o).astype(np.float32) * w
        acc = f if acc is None else acc + f
    return acc / sum(1 - .5 * abs(i / (samples - 1) - .5) for i in range(samples))

# ============================================================ colour grade
_V = {}
def grade5(A, f, warm=0., sat=1.12, bloom=.22, split=.5, vig=.14):
    """A: BGR float 0..255 -> uint8. Light + vivid (Ashish), true blacks, filmic highlights, cool shadows / warm highlights"""
    x = np.clip(A / 255, 0, 1); lum = x.mean(2, keepdims=True)
    b = cv2.GaussianBlur(np.clip(x - .78, 0, 1), (0, 0), 18) + cv2.GaussianBlur(np.clip(x - .85, 0, 1), (0, 0), 6); x = x + b * bloom * 2.2
    x = np.clip(x, 0, 1) ** .9; x = 1 - (1 - x) ** 1.08                                                         # gentle lift of the mids, soft highlight shoulder
    hi = x.max(2, keepdims=True); lo = x.min(2, keepdims=True); s = (hi - lo) / (hi + 1e-3); k = (1.08 + .28 * np.clip((s - .2) / .35, 0, 1)) * sat; m = x.mean(2, keepdims=True); x = m + (x - m) * k
    sh = np.clip(1 - lum * 2.2, 0, 1); hl = np.clip((lum - .55) * 2.2, 0, 1)
    x += split * (sh * np.array([.035, .012, -.02]) + hl * np.array([-.025, .0, .03]))            # BGR: teal shadows, warm highlights
    x[..., 2] *= 1 + .05 * warm; x[..., 0] *= 1 - .07 * warm; x -= .04 * np.clip(1 - m * 3.2, 0, 1)
    if vig not in _V: X, Y = np.meshgrid(np.linspace(-1, 1, W), np.linspace(-1, 1, H)); _V[vig] = (1 - vig * np.clip(np.hypot(X * .85, Y * .95) - .45, 0, 1) ** 1.4)[..., None].astype(np.float32)
    g = np.random.default_rng(f // 4).normal(0, 1.4, (H // 2, W // 2)).astype(np.float32)
    return np.clip(x * 255 * _V[vig] + cv2.resize(g, (W, H))[..., None], 0, 255).astype(np.uint8)
