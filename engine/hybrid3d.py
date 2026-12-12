"""HYBRID look (Dec 2026 test): characters stay in the v2 cute SKETCH style, while the set and props get
the soft-3D treatment (volume shading, contact shadows, ambient occlusion, depth blur, bloom) in boosted colours.

usage from a scenes file:
    import hybrid3d as HY
    s = HY.frame(bg_fn, fg_fn)   # bg_fn(ctx) draws the set (camera already applied by you), fg_fn(ctx) the characters
    with HY.prop3d(): draw_a_prop(...)   # inside fg_fn: a prop drawn in 3D while characters stay sketched
"""
import cairo, math, contextlib
import numpy as np, cv2
import sketch, soft3d
from eng3 import W, H

SAT = 1.10        # colour boost for the set
_TEX = []
REAL = [True]     # photographic texture + grade on the set
DOF = 3.4         # background depth-of-field blur (px sigma)


@contextlib.contextmanager
def prop3d():
    old = (soft3d.ON[0], sketch.ON[0])
    soft3d.ON[0], sketch.ON[0] = True, False
    try:
        yield
    finally:
        soft3d.ON[0], sketch.ON[0] = old


def _arr(s):
    s.flush()
    return np.ndarray((H, s.get_stride() // 4, 4), np.uint8, s.get_data())[:, :W]


def grade_bg(s, floor_y=None):
    """3D-ish finish for the set layer only: saturation boost, floor/wall ambient occlusion, depth blur, bloom."""
    a = _arr(s)
    img = a[..., :3]
    hsv = cv2.cvtColor(np.ascontiguousarray(img), cv2.COLOR_BGR2HSV).astype(np.float32)
    hsv[..., 1] = np.clip(hsv[..., 1] * SAT + 8, 0, 255)
    hsv[..., 2] = np.clip(hsv[..., 2] * 1.03, 0, 255)
    img = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2BGR).astype(np.float32) / 255.0
    yy = np.arange(H, dtype=np.float32)[:, None, None]
    if floor_y is not None:
        # contact AO where the wall meets the floor + the floor falls off into shadow toward the camera
        ao = np.exp(-((yy - floor_y) / 38.0) ** 2) * 0.26
        fall = np.clip((yy - floor_y) / (H - floor_y + 1), 0, 1) ** 1.4 * 0.22
        img *= (1 - ao - fall)
        # ceiling corner falls off too (room depth)
        img *= 1 - 0.18 * np.clip((420 - yy) / 420, 0, 1) ** 1.5
    if REAL[0]:   # photographic realism: plaster/wood micro-texture, soft mottling, filmic grade
        if not _TEX:
            rng = np.random.default_rng(1)
            fine = rng.normal(0, 1, (H // 2, W // 2)).astype(np.float32)
            _TEX.append(cv2.resize(cv2.GaussianBlur(fine, (0, 0), 0.8), (W, H)))
            _TEX.append(cv2.resize(cv2.GaussianBlur(rng.normal(0, 1, (H // 16, W // 16)).astype(np.float32), (0, 0), 2), (W, H)))
        fine, mott = _TEX
        img *= (1 + 0.035 * fine + 0.05 * mott)[..., None]
        lum = img.mean(2, keepdims=True)
        img = lum + (img - lum) * 0.92                         # a touch less cartoon-saturated
        img[..., 0] += 0.025 * (1 - lum[..., 0])                # cool (blue) shadows
        img[..., 2] += 0.03 * lum[..., 0]                       # warm highlights
        img = np.clip(img, 0, 1)
        img = img * img * (3 - 2 * img) * 0.35 + img * 0.65     # filmic S-curve
    img = cv2.GaussianBlur(img, (0, 0), DOF)
    a[..., :3] = np.clip(img * 255, 0, 255).astype(np.uint8)
    s.mark_dirty()
    soft3d.finish(s, bloom=0.26)


def frame(bg_fn, fg_fn, floor_y=None):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    ctx = cairo.Context(s)
    with prop3d():
        bg_fn(ctx)
    grade_bg(s, floor_y)
    ctx = cairo.Context(s)
    old = (soft3d.ON[0], sketch.ON[0])
    soft3d.ON[0], sketch.ON[0] = False, True
    fg_fn(ctx)
    soft3d.ON[0], sketch.ON[0] = old
    return s


def char_light(s, strength=0.10):
    """gentle shared light on the whole frame so the sketched characters sit in the 3D set: warm top-left key,
    soft vignette. No paper grain (it would flatten the 3D set)."""
    a = _arr(s)
    img = a[..., :3].astype(np.float32) / 255.0
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    key = 1 + strength * np.clip(1 - np.hypot(xx / W, yy / H) * 1.1, 0, 1)
    img *= key[..., None]
    img[..., 2] *= 1.02
    a[..., :3] = np.clip(img * 255, 0, 255).astype(np.uint8)
    s.mark_dirty()
