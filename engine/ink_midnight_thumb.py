"""Cover for midnight: Dad wide awake with the popcorn bowl on his head in the confetti, the TV-time sticky tag gone; banners TOP-RIGHT
this time (layout rotates), Dad's "I'm resting my EYES." bubble from the first half (the line the whole Short pays off)."""
import ink_midnight as V, ink_midnight5 as X5
from ink3 import *
V.FASTS = (); t = 18.9; a = X5.render5(int(t * V.FPS * V.SLOWF), subs=False, mb=False)[..., :3]; cam = V.camera(t); dx, dy = cam.px(*V.dhead(t)); z = 1.3
x, y = clamp(dx + 120, 540 / z + 2, W - 540 / z - 2), clamp(dy + 330, 960 / z + 2, H - 960 / z - 2)
M = np.float32([[z, 0, 540 - x * z], [0, z, 960 - y * z]]); a = cv2.warpAffine(a, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT).astype(np.float32); g = np.linspace(1, 0, 620) ** 1.2 * .35; a[:620] *= (1 - g)[:, None, None]
o = np.dstack([a.astype(np.uint8), np.full((H, W, 1), 255, np.uint8)]).copy(); s = cairo.ImageSurface.create_for_data(o, cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
def banner(txt, cx, cy, size, rot, bg, fg):
    c.save(); c.translate(cx, cy); c.rotate(rot); c.select_font_face('Anton'); c.set_font_size(size); e = c.text_extents(txt); w, h = e.width + 70, size * 1.18
    c.new_path(); c.rectangle(-w / 2 + 10, -h / 2 + 14, w, h); c.set_source_rgba(*C['ink'], .45); c.fill()
    c.new_path(); c.rectangle(-w / 2, -h / 2, w, h); c.set_source_rgb(*C['ink']); c.set_line_width(12); c.stroke_preserve(); c.set_source_rgb(*col(bg)); c.fill()
    c.move_to(-e.width / 2 - e.x_bearing, -e.height / 2 - e.y_bearing); c.set_source_rgb(*col(fg)); c.show_text(txt); c.restore()
banner('DAD SLEPT TILL 11:59', 590, 270, 92, -.04, 'paper', 'ink'); banner('SO WE USED THIS...', 640, 415, 100, .05, 'orange', 'paper')
V.bubble(c, 330, 1560, "I'm resting my EYES.", 5, 99, 0)
s.flush(); cv2.imwrite('../thumbnails/midnight.jpg', o[..., :3], [cv2.IMWRITE_JPEG_QUALITY, 92])
