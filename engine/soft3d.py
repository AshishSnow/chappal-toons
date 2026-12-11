"""'Soft 3D' (Pixar-like imitation) look for the 2D cairo engine (Dec 2026).
Every shape filled through doodle.fl / eng.fill_out gets volume shading instead of a flat fill + pencil line:
  - radial key-light gradient (warm highlight top-left -> base colour -> cool shadow bottom-right)
  - a soft bounce/rim light on the lower edge
  - a thin, darker same-hue contour instead of the brown pencil outline
finish(surface) replaces sketch.paper(): soft bloom, warm grade, gentle vignette (no paper grain).
contact_shadow() draws a blurred oval under a character's feet.
Turn on with soft3d.ON[0] = True (it also switches sketch.ON off)."""
import cairo, math
import numpy as np

ON = [False]
KEY = (-0.38, -0.42)      # key light direction (highlight offset as fraction of the shape size)


def _mix(c, t, k):
    return tuple(c[i] + (t[i] - c[i]) * k for i in range(3))


def shade(c):
    """(highlight, base, shadow, rim, line) colours for base colour c"""
    c = tuple(c[:3])
    lum = 0.3 * c[0] + 0.59 * c[1] + 0.11 * c[2]
    hi = _mix(c, (1.0, 0.98, 0.92), 0.38 if lum < 0.85 else 0.25)
    sh = _mix(tuple(v * 0.62 for v in c), (0.22, 0.18, 0.42), 0.22)       # cool, slightly purple shadows
    rim = _mix(c, (1.0, 0.85, 0.62), 0.35)                                 # warm bounce
    line = _mix(tuple(v * 0.45 for v in c), (0.15, 0.08, 0.12), 0.35)
    return hi, c, sh, rim, line


def fill(ctx, col, w):
    """shaded fill of the current path (consumes it)"""
    a = col[3] if len(col) == 4 else 1.0
    p = ctx.copy_path()
    x0, y0, x1, y1 = ctx.fill_extents()
    bw, bh = max(1e-3, x1 - x0), max(1e-3, y1 - y0)
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    hi, base, sh, rim, line = shade(col)
    r = max(bw, bh) * 0.78
    g = cairo.RadialGradient(cx + KEY[0] * bw, cy + KEY[1] * bh, r * 0.05, cx + KEY[0] * bw * 0.4, cy + KEY[1] * bh * 0.4, r * 1.05)
    g.add_color_stop_rgba(0.0, *hi, a)
    g.add_color_stop_rgba(0.45, *base, a)
    g.add_color_stop_rgba(1.0, *sh, a)
    ctx.save(); ctx.set_source(g); ctx.fill_preserve()
    # bounce light along the bottom edge
    if bh > 6:
        lg = cairo.LinearGradient(0, y1, 0, y1 - bh * 0.35)
        lg.add_color_stop_rgba(0, *rim, 0.32 * a); lg.add_color_stop_rgba(1, *rim, 0)
        ctx.set_source(lg); ctx.fill_preserve()
    ctx.restore()
    if w > 0:
        ctx.new_path(); ctx.append_path(p)
        ctx.save()
        ctx.set_source_rgba(*line, 0.75 * a); ctx.set_line_width(max(1.2, w * 0.42))
        ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.stroke(); ctx.restore()
    ctx.new_path()


def contact_shadow(ctx, x, y, rx, ry=None, a=0.28):
    ry = ry or rx * 0.22
    ctx.save(); ctx.translate(x, y); ctx.scale(1, ry / rx)
    g = cairo.RadialGradient(0, 0, 0, 0, 0, rx)
    g.add_color_stop_rgba(0, 0.12, 0.06, 0.15, a); g.add_color_stop_rgba(0.6, 0.12, 0.06, 0.15, a * 0.5)
    g.add_color_stop_rgba(1, 0.12, 0.06, 0.15, 0)
    ctx.set_source(g); ctx.arc(0, 0, rx, 0, 2 * math.pi); ctx.fill()
    ctx.restore()


_VIG = {}


def finish(surface, bloom=0.22, warm=True):
    """in-place film finish: bloom on highlights, warm grade, soft vignette"""
    import cv2
    surface.flush()
    w, h = surface.get_width(), surface.get_height()
    buf = np.ndarray((h, surface.get_stride() // 4, 4), np.uint8, surface.get_data())[:, :w]
    img = buf[..., :3].astype(np.float32) / 255.0
    small = cv2.resize(img, (w // 4, h // 4), interpolation=cv2.INTER_AREA)
    br = np.clip(small - 0.72, 0, 1) * 3.0
    br = cv2.GaussianBlur(br, (0, 0), 9)
    img = img + bloom * cv2.resize(br, (w, h))
    if warm:   # BGR order: lift reds, ease blues; slight contrast S-curve
        img[..., 2] *= 1.03; img[..., 0] *= 0.97
        img = img + 0.06 * (img - 0.5) * (1 - np.abs(img - 0.5) * 2)
    if (h, w) not in _VIG:
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
        d = np.hypot((xx - w / 2) / (w * 0.75), (yy - h / 2) / (h * 0.7))
        _VIG[(h, w)] = (1 - 0.22 * np.clip(d - 0.35, 0, 1) ** 1.6)[..., None]
    img *= _VIG[(h, w)]
    buf[..., :3] = np.clip(img * 255, 0, 255).astype(np.uint8)
    surface.mark_dirty()


def enable():
    import sketch
    ON[0] = True
    sketch.ON[0] = False
