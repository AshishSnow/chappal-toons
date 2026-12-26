"""Cover for popup_tent: two tilted Anton banners + Mom launched off the pop-up tent, her own "Folds in 2 seconds." bubble."""
import ink_tent as V
from ink3 import *
V.blur_amt = lambda t: 1
t = V.B2 + .28; a = V.render(int(t * V.FPS * V.SLOWF), subs=False)[..., :3]; cam = V.camera(t); mx, my = cam.px(*V.mhead(t)); dx, dy = cam.px(-110, -200); z = 1.2; x, y = clamp((mx + dx) / 2 - 20, 540 / z + 2, W - 540 / z - 2), clamp((my + dy) / 2 - 90, 1200 / z + 2, H - 720 / z - 2)
M = np.float32([[z, 0, 540 - x * z], [0, z, 1200 - y * z]]); a = cv2.warpAffine(a, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT).astype(np.float32); g = np.linspace(1, 0, 700) ** 1.2 * .45; a[:700] *= (1 - g)[:, None, None]
o = np.dstack([a.astype(np.uint8), np.full((H, W, 1), 255, np.uint8)]).copy(); s = cairo.ImageSurface.create_for_data(o, cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
def banner(txt, cx, cy, size, rot, bg, fg):
    c.save(); c.translate(cx, cy); c.rotate(rot); c.select_font_face('Anton'); c.set_font_size(size); e = c.text_extents(txt); w, h = e.width + 70, size * 1.18
    c.new_path(); c.rectangle(-w / 2 + 10, -h / 2 + 14, w, h); c.set_source_rgba(*C['ink'], .45); c.fill()
    c.new_path(); c.rectangle(-w / 2, -h / 2, w, h); c.set_source_rgb(*C['ink']); c.set_line_width(12); c.stroke_preserve(); c.set_source_rgb(*col(bg)); c.fill()
    c.move_to(-e.width / 2 - e.x_bearing, -e.height / 2 - e.y_bearing); c.set_source_rgb(*col(fg)); c.show_text(txt); c.restore()
banner('MOM: "FOLDS IN 2 SECONDS."', 540, 310, 80, -.05, 'paper', 'ink'); banner('THE KID NEEDED ONE MOVE', 560, 470, 88, .04, 'orange', 'paper')
nx, ny = 540 + (mx - x) * z, 1200 + (my - y) * z; V.bubble(c, clamp(nx + 230, 380, 760), ny - 40, 'Folds in 2 seconds.', 5, 99, 0)
s.flush(); cv2.imwrite('../thumbnails/popup_tent.jpg', o[..., :3], [cv2.IMWRITE_JPEG_QUALITY, 92])
