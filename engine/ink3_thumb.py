"""python3 ink3_thumb.py <module> <seconds> "LINE 1" "LINE 2" out.jpg zoom cx cy  (cx, cy = screen point that ends up at 540, 1180)"""
import sys, importlib
from ink3 import *
m = importlib.import_module(sys.argv[1]); a = m.render(int(float(sys.argv[2]) * m.FPS), subs=False)[..., :3]; z, x, y = map(float, sys.argv[6:9])
M = np.float32([[z, 0, 540 - x * z], [0, z, 1180 - y * z]]); a = cv2.warpAffine(a, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT); g = np.linspace(1, 0, 900) ** 1.2 * .72; a = a.astype(np.float32); a[:900] *= (1 - g * bool(sys.argv[3] + sys.argv[4]))[:, None, None]
o = np.dstack([a.astype(np.uint8), np.full((H, W, 1), 255, np.uint8)]).copy(); s = cairo.ImageSurface.create_for_data(o, cairo.FORMAT_RGB24, W, H); c = cairo.Context(s); [subtitle(c, st, y_, sz, 5, 99, cl) for st, y_, sz, cl in ((sys.argv[3], 420, 150, 'paper'), (sys.argv[4], 610, 175, 'yellow')) if st]; s.flush(); cv2.imwrite(sys.argv[5], o[..., :3], [cv2.IMWRITE_JPEG_QUALITY, 92])
