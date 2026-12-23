"""Cover for wrap_dad in the comic style: two tilted Anton banners + Mom's bubble over the Dad-shaped present."""
import ink_wrap as V
from ink3 import *
t = 22.0; a = V.render(int(t * V.FPS * V.SLOWF), subs=False)[..., :3]; z, x, y = 1.3, 470, 1280
M = np.float32([[z, 0, 540 - x * z], [0, z, 1250 - y * z]]); a = cv2.warpAffine(a, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT).astype(np.float32); g = np.linspace(1, 0, 760) ** 1.2 * .45; a[:760] *= (1 - g)[:, None, None]
o = np.dstack([a.astype(np.uint8), np.full((H, W, 1), 255, np.uint8)]).copy(); s = cairo.ImageSurface.create_for_data(o, cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
def banner(txt, cx, cy, size, rot, bg, fg):
    c.save(); c.translate(cx, cy); c.rotate(rot); c.select_font_face('Anton'); c.set_font_size(size); e = c.text_extents(txt); w, h = e.width + 70, size * 1.18
    c.new_path(); c.rectangle(-w / 2 + 10, -h / 2 + 14, w, h); c.set_source_rgba(*C['ink'], .45); c.fill()
    c.new_path(); c.rectangle(-w / 2, -h / 2, w, h); c.set_source_rgb(*C['ink']); c.set_line_width(12); c.stroke_preserve(); c.set_source_rgb(*col(bg)); c.fill()
    c.move_to(-e.width / 2 - e.x_bearing, -e.height / 2 - e.y_bearing); c.set_source_rgb(*col(fg)); c.show_text(txt); c.restore()
banner('DAD SAID WRAPPING IS EASY...', 540, 330, 84, -.05, 'paper', 'ink'); banner('HE WRAPPED HIMSELF.', 550, 500, 112, .04, 'orange', 'paper')
V.bubble(c, 560, 900, 'Ooh... for ME?', 5, 99, 0)
s.flush(); cv2.imwrite('../thumbnails/wrap_dad.jpg', o[..., :3], [cv2.IMWRITE_JPEG_QUALITY, 92])
