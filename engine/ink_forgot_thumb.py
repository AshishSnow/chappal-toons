"""Cover for forgot_mom in the comic style: two tilted Anton banners + the tug-of-war bubble."""
import ink_forgot as V
from ink3 import *
t = 12.3; a = V.render(int(t * V.FPS * V.SLOWF), subs=False)[..., :3]; z, x, y = 1.12, 540, 1060
M = np.float32([[z, 0, 540 - x * z], [0, z, 1180 - y * z]]); a = cv2.warpAffine(a, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT).astype(np.float32); g = np.linspace(1, 0, 760) ** 1.2 * .6; a[:760] *= (1 - g)[:, None, None]
o = np.dstack([a.astype(np.uint8), np.full((H, W, 1), 255, np.uint8)]).copy(); s = cairo.ImageSurface.create_for_data(o, cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
def banner(txt, cx, cy, size, rot, bg, fg):
    c.save(); c.translate(cx, cy); c.rotate(rot); c.select_font_face('Anton'); c.set_font_size(size); e = c.text_extents(txt); w, h = e.width + 70, size * 1.18
    c.new_path(); c.rectangle(-w / 2 + 10, -h / 2 + 14, w, h); c.set_source_rgba(*C['ink'], .45); c.fill()
    c.new_path(); c.rectangle(-w / 2, -h / 2, w, h); c.set_source_rgb(*C['ink']); c.set_line_width(12); c.stroke_preserve(); c.set_source_rgb(*col(bg)); c.fill()
    c.move_to(-e.width / 2 - e.x_bearing, -e.height / 2 - e.y_bearing); c.set_source_rgb(*col(fg)); c.show_text(txt); c.restore()
banner('DAD FORGOT MOM...', 540, 330, 112, -.05, 'paper', 'ink'); banner('SO DID MOM.', 560, 520, 150, .04, 'orange', 'paper')
V.bubble(c, 300, 860, 'MINE!!', 5, 99, 1)
s.flush(); cv2.imwrite('../thumbnails/forgot_mom.jpg', o[..., :3], [cv2.IMWRITE_JPEG_QUALITY, 92])
