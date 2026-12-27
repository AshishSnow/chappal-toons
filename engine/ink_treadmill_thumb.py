"""Cover for treadmill: Dad flying off the MAX-speed treadmill; banners at the BOTTOM this time (layout rotates), his "...EASY!" bubble."""
import ink_treadmill as V
from ink3 import *
V.FASTS = (); t = V.STOPRUN + .3; a = V.render(int(t * V.FPS * V.SLOWF), subs=False)[..., :3]; cam = V.camera(t); dx, dy = cam.px(*V.dhead(t)); z = 1.3; x, y = clamp(dx + 160, 540 / z + 2, W - 540 / z - 2), clamp(dy + 330, 960 / z + 2, H - 960 / z - 2)
M = np.float32([[z, 0, 540 - x * z], [0, z, 960 - y * z]]); a = cv2.warpAffine(a, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT).astype(np.float32); g = np.linspace(0, 1, 700) ** 1.2 * .45; a[-700:] *= (1 - g)[:, None, None]
o = np.dstack([a.astype(np.uint8), np.full((H, W, 1), 255, np.uint8)]).copy(); s = cairo.ImageSurface.create_for_data(o, cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
def banner(txt, cx, cy, size, rot, bg, fg):
    c.save(); c.translate(cx, cy); c.rotate(rot); c.select_font_face('Anton'); c.set_font_size(size); e = c.text_extents(txt); w, h = e.width + 70, size * 1.18
    c.new_path(); c.rectangle(-w / 2 + 10, -h / 2 + 14, w, h); c.set_source_rgba(*C['ink'], .45); c.fill()
    c.new_path(); c.rectangle(-w / 2, -h / 2, w, h); c.set_source_rgb(*C['ink']); c.set_line_width(12); c.stroke_preserve(); c.set_source_rgb(*col(bg)); c.fill()
    c.move_to(-e.width / 2 - e.x_bearing, -e.height / 2 - e.y_bearing); c.set_source_rgb(*col(fg)); c.show_text(txt); c.restore()
banner('NEW YEAR. NEW ME!', 540, 1330, 96, .04, 'paper', 'ink'); banner('WAIT FOR THE CAT', 520, 1490, 92, -.05, 'orange', 'paper')
nx, ny = 540 + (dx - x) * z, 960 + (dy - y) * z; V.bubble(c, clamp(nx + 140, 380, 760), ny - 110, 'COOKIES?!', 5, 99, 1)
s.flush(); cv2.imwrite('../thumbnails/treadmill.jpg', o[..., :3], [cv2.IMWRITE_JPEG_QUALITY, 92])
