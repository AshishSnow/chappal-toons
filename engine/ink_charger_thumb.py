"""Cover for charger: the moment the phone flies toward the spaghetti pot (Dad faceplanted on the cord, the kid's arms up); banners
TOP-LEFT this time, tilted the other way (layout rotates), and the kid's "ONE more level!" bubble - the line the whole Short pays off."""
import ink_charger as V, ink_charger5 as X5
from ink3 import *
V.FASTS = (); t = 14.62; a = X5.render5(int(t * V.FPS * V.SLOWF), subs=False, mb=False)[..., :3]; cam = V.camera(t); px, py = cam.px(300, -330); z = 1.32
x, y = clamp(px, 540 / z + 2, W - 540 / z - 2), clamp(py - 200, 960 / z + 2, H - 960 / z - 2)
M = np.float32([[z, 0, 540 - x * z], [0, z, 960 - y * z]]); a = cv2.warpAffine(a, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT).astype(np.float32); g = np.linspace(1, 0, 620) ** 1.2 * .35; a[:620] *= (1 - g)[:, None, None]
o = np.dstack([a.astype(np.uint8), np.full((H, W, 1), 255, np.uint8)]).copy(); s = cairo.ImageSurface.create_for_data(o, cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
def banner(txt, cx, cy, size, rot, bg, fg):
    c.save(); c.translate(cx, cy); c.rotate(rot); c.select_font_face('Anton'); c.set_font_size(size); e = c.text_extents(txt); w, h = e.width + 70, size * 1.18
    c.new_path(); c.rectangle(-w / 2 + 10, -h / 2 + 14, w, h); c.set_source_rgba(*C['ink'], .45); c.fill()
    c.new_path(); c.rectangle(-w / 2, -h / 2, w, h); c.set_source_rgb(*C['ink']); c.set_line_width(12); c.stroke_preserve(); c.set_source_rgb(*col(bg)); c.fill()
    c.move_to(-e.width / 2 - e.x_bearing, -e.height / 2 - e.y_bearing); c.set_source_rgb(*col(fg)); c.show_text(txt); c.restore()
banner('HIS PHONE WAS AT 1%', 500, 280, 92, .05, 'paper', 'ink'); banner('THEN DAD WALKED IN...', 470, 425, 100, -.04, 'orange', 'paper')
V.badge(c, 860, 620, 1, 0, 'low', 1.3)
V.bubble(c, 520, 1040, 'ONE more level!', 5, 99, 0)
s.flush(); cv2.imwrite('../thumbnails/charger.jpg', o[..., :3], [cv2.IMWRITE_JPEG_QUALITY, 92])
