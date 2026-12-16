"""Thumbnail in the INK style: python3 ink_thumb.py <module> <seconds> "LINE 1" "LINE 2" ../thumbnails/<slug>.jpg [zoom] [cx] [cy]
Renders the moment without subtitles, zooms on the action (cx, cy = screen point to centre), adds the 2-line title."""
import sys, importlib, cairo, cv2, numpy as np
from ink import *
m = importlib.import_module(sys.argv[1]); m.SUBS = []; s = m.render(int(float(sys.argv[2]) * m.FPS)); s.flush()
a = np.ndarray((H, s.get_stride() // 4, 4), np.uint8, s.get_data())[:, :W, :3].copy(); z, x, y = (list(map(float, sys.argv[6:9])) + [1.5, 540, 1130][len(sys.argv[6:9]):])
hw = W / 2 / z; x = min(max(x, hw), W - hw); M = np.float32([[z, 0, 540 - x * z], [0, z, 1180 - y * z]]); a = cv2.warpAffine(a, M, (W, H), borderMode=cv2.BORDER_REPLICATE)
o = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); b = np.ndarray((H, o.get_stride() // 4, 4), np.uint8, o.get_data()); b[:, :W, :3] = a; o.mark_dirty(); c = cairo.Context(o)
g = cairo.LinearGradient(0, 0, 0, 820); g.add_color_stop_rgba(0, *C['ink'], .75); g.add_color_stop_rgba(1, *C['ink'], 0); c.set_source(g); c.rectangle(0, 0, W, 820); c.fill()
c.translate(20, 0); sub(c, sys.argv[3], 440, 170, 1, 'paper'); sub(c, sys.argv[4], 630, 200, 1); o.write_to_png('out/_t.png'); cv2.imwrite(sys.argv[5], cv2.imread('out/_t.png'), [cv2.IMWRITE_JPEG_QUALITY, 92])
