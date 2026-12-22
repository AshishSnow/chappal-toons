"""Chappal Toons channel profile picture (1080x1080, circle-safe): the INK 3 family heads on a sunburst + comic wordmark."""
import sys; sys.path.insert(0, '.')
from ink3 import *
S = 1080
def make(words, path):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, S, S); c = cairo.Context(s); cx = cy = S / 2
    g = cairo.RadialGradient(cx, cy - 60, 40, cx, cy, 760); g.add_color_stop_rgb(0, *mix('yellow', 'paper', .35)); g.add_color_stop_rgb(1, *mix('orange', 'yellow', .25)); c.rectangle(0, 0, S, S); c.set_source(g); c.fill()
    for k in range(24):                                                       # sunburst
        a = k * 2 * math.pi / 24; c.new_path(); c.move_to(cx, cy - 40); c.line_to(cx + 900 * math.cos(a), cy - 40 + 900 * math.sin(a)); c.line_to(cx + 900 * math.cos(a + .13), cy - 40 + 900 * math.sin(a + .13)); c.close_path(); fill(c, 'orange' if k % 2 else 'yellow', .35)
    for i in range(70): r = random.Random(i); ell(c, r.uniform(0, S), r.uniform(0, S), 5, 5); fill(c, 'paper', .5)
    def H(ch, x, y, sc, **kw):
        p = dict(BASE); p.update(kw); c.save(); c.translate(x, y); c.scale(sc, sc)
        ell(c, 8, 18, ch['R'] * 1.25, ch['R'] * 1.25); fill(c, 'ink', .25)       # soft drop shadow
        head(c, ch, p); c.restore()
    oy = -40 if words else 30
    H(MOM, cx - 285, cy - 20 + oy, 1.75, yaw=.35, px=.6, py=.2, open=1.05, ms=.85, mw=.34, brow=.2, blush=.5, tilt=-.12)
    H(DAD, cx + 285, cy - 30 + oy, 1.75, yaw=-.35, px=-.6, py=.2, open=1.0, ms=.8, mw=.36, mo=.25, brow=.3, blush=.4, tilt=.1)
    H(KID, cx, cy + 50 + oy, 2.2, yaw=0, px=.05, py=-.1, open=1.25, ms=.95, mw=.44, mo=.55, brow=-.2, bh=.5, blush=.6)
    if words:
        c.save(); c.translate(cx, cy + 300); c.rotate(-.04); c.select_font_face('Anton'); c.set_font_size(104); e = c.text_extents('CHAPPAL TOONS'); w, h = e.width + 60, 132
        c.new_path(); c.rectangle(-w / 2 + 12, -h / 2 + 16, w, h); c.set_source_rgba(*C['ink'], .45); c.fill()
        c.new_path(); c.rectangle(-w / 2, -h / 2, w, h); c.set_source_rgb(*C['ink']); c.set_line_width(14); c.stroke_preserve(); c.set_source_rgb(*C['navy']); c.fill()
        c.move_to(-e.width / 2 - e.x_bearing, -e.height / 2 - e.y_bearing); c.text_path('CHAPPAL TOONS'); gr = cairo.LinearGradient(0, -60, 0, 60); gr.add_color_stop_rgb(0, *C['yellow']); gr.add_color_stop_rgb(1, *C['orange']); c.set_source(gr); c.fill()
        # little orange flip-flop sticker on the banner corner
        c.translate(w / 2 - 40, -h / 2 - 20); c.rotate(.5); c.scale(.8, .8); inked(c, [(-34, -66), (6, -72), (30, -40), (28, 30), (8, 72), (-26, 70), (-40, 30), (-44, -24)], 'orange', 8, k=.6)
        c.new_path(); c.move_to(-28, 6); c.curve_to(-20, -30, -6, -46, -6, -46); c.curve_to(-6, -46, 6, -30, 20, 4); stroke(c, 11, 'ink'); c.new_path(); c.move_to(-28, 6); c.curve_to(-20, -30, -6, -46, -6, -46); c.curve_to(-6, -46, 6, -30, 20, 4); stroke(c, 6, 'teal'); c.restore()
    s.flush(); a = np.ndarray((S, s.get_stride() // 4, 4), np.uint8, s.get_data())[:, :S, :3].copy()
    a = np.clip(a.astype(np.float32) + np.random.default_rng(2).normal(0, 2.2, (S, S, 1)), 0, 255).astype(np.uint8)   # paper grain
    cv2.imwrite(path, a)
make(True, '../branding/chappal_toons_profile.png'); make(False, '../branding/chappal_toons_profile_faces.png')
