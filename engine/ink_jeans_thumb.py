"""Cover for jeans: Dad with puffed cheeks holding the cookie, one second before PING."""
import ink_jeans as V
from ink3 import *
V.blur_amt = lambda t: 1; V.camera = lambda t: Cam(-15, -560, 1.5)
a = V.render(int(18.2 * V.FPS), subs=False)[..., :3]
o = np.dstack([a, np.full((H, W, 1), 255, np.uint8)]).copy(); s = cairo.ImageSurface.create_for_data(o, cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
def banner(txt, cx, cy, size, rot, bg, fg):
    c.save(); c.translate(cx, cy); c.rotate(rot); c.select_font_face('Anton'); c.set_font_size(size); e = c.text_extents(txt); w, h = e.width + 70, size * 1.18
    c.new_path(); c.rectangle(-w / 2 + 10, -h / 2 + 14, w, h); c.set_source_rgba(*C['ink'], .45); c.fill(); c.new_path(); c.rectangle(-w / 2, -h / 2, w, h); c.set_source_rgb(*C['ink']); c.set_line_width(12); c.stroke_preserve(); c.set_source_rgb(*col(bg)); c.fill()
    c.move_to(-e.width / 2 - e.x_bearing, -e.height / 2 - e.y_bearing); c.set_source_rgb(*col(fg)); c.show_text(txt); c.restore()
banner('"THEY SHRUNK."', 540, 300, 130, -.05, 'paper', 'ink'); banner('ONE COOKIE LATER...', 545, 485, 104, .035, 'orange', 'paper'); V.bubble(c, 610, 850, 'Perfect. Fit.', 5, 99, 0)
s.flush(); cv2.imwrite('../thumbnails/jeans.jpg', o[..., :3], [cv2.IMWRITE_JPEG_QUALITY, 92])
