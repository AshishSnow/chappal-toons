"""Cover for stay_up in the comic style: Anton headline on a tilted ink-outlined banner + the kid's speech bubble."""
import ink_stayup as V
from ink3 import *
t = 16.9; a = V.render(int(t * V.FPS), subs=False)[..., :3]; z, x, y = 1.15, 600, 1180
M = np.float32([[z, 0, 540 - x * z], [0, z, 1180 - y * z]]); a = cv2.warpAffine(a, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT).astype(np.float32); g = np.linspace(1, 0, 800) ** 1.2 * .6; a[:800] *= (1 - g)[:, None, None]
o = np.dstack([a.astype(np.uint8), np.full((H, W, 1), 255, np.uint8)]).copy(); s = cairo.ImageSurface.create_for_data(o, cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
def banner(txt, cx, cy, size, rot, bg, fg):
    c.save(); c.translate(cx, cy); c.rotate(rot); c.select_font_face('Anton'); c.set_font_size(size); e = c.text_extents(txt); w, h = e.width + 70, size * 1.18
    c.new_path(); c.rectangle(-w / 2 + 10, -h / 2 + 14, w, h); c.set_source_rgba(*C['ink'], .45); c.fill()
    c.new_path(); c.rectangle(-w / 2, -h / 2, w, h); c.set_source_rgb(*C['ink']); c.set_line_width(12); c.stroke_preserve(); c.set_source_rgb(*col(bg)); c.fill()
    c.move_to(-e.width / 2 - e.x_bearing, -e.height / 2 - e.y_bearing); c.set_source_rgb(*col(fg)); c.show_text(txt); c.restore()
banner('HE STAYED UP...', 540, 360, 128, -.05, 'paper', 'ink'); banner("THEY DIDN'T.", 560, 560, 150, .04, 'orange', 'paper')
V.bubble(c, 230, 930, "I'm NOT tired.", 5, 99, 0)
s.flush(); cv2.imwrite('../thumbnails/stay_up.jpg', o[..., :3], [cv2.IMWRITE_JPEG_QUALITY, 92])
