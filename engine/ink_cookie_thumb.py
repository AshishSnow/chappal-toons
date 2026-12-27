"""Cover for cookie: the kid flying off Dad's shoulders as Dad slips; banners at the TOP this time (layout rotates), the kid's "MINE!!" bubble."""
import ink_cookie as V
from ink3 import *
V.FASTS = (); t = V.SLIP + .2; a = V.render(int(t * V.FPS * V.SLOWF), subs=False)[..., :3]; cam = V.camera(t); dx, dy = cam.px(*V.dhead(t)); z = 1.25; x, y = clamp(dx - 60, 540 / z + 2, W - 540 / z - 2), clamp(dy - 120, 960 / z + 2, H - 960 / z - 2)
M = np.float32([[z, 0, 540 - x * z], [0, z, 960 - y * z]]); a = cv2.warpAffine(a, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT).astype(np.float32); g = np.linspace(1, 0, 650) ** 1.2 * .4; a[:650] *= (1 - g)[:, None, None]
o = np.dstack([a.astype(np.uint8), np.full((H, W, 1), 255, np.uint8)]).copy(); s = cairo.ImageSurface.create_for_data(o, cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
def banner(txt, cx, cy, size, rot, bg, fg):
    c.save(); c.translate(cx, cy); c.rotate(rot); c.select_font_face('Anton'); c.set_font_size(size); e = c.text_extents(txt); w, h = e.width + 70, size * 1.18
    c.new_path(); c.rectangle(-w / 2 + 10, -h / 2 + 14, w, h); c.set_source_rgba(*C['ink'], .45); c.fill()
    c.new_path(); c.rectangle(-w / 2, -h / 2, w, h); c.set_source_rgb(*C['ink']); c.set_line_width(12); c.stroke_preserve(); c.set_source_rgb(*col(bg)); c.fill()
    c.move_to(-e.width / 2 - e.x_bearing, -e.height / 2 - e.y_bearing); c.set_source_rgb(*col(fg)); c.show_text(txt); c.restore()
banner('THE LAST COOKIE', 540, 250, 104, -.04, 'paper', 'ink'); banner('WAIT FOR MOM', 520, 410, 96, .05, 'orange', 'paper')
kx, ky = cam.px(*V.khead(t)); nx, ny = 540 + (kx - x) * z, 960 + (ky - y) * z; V.bubble(c, 820, 760, 'MINE!!', 5, 99, 1)
s.flush(); cv2.imwrite('../thumbnails/cookie.jpg', o[..., :3], [cv2.IMWRITE_JPEG_QUALITY, 92])
