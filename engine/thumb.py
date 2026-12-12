"""Custom thumbnail / cover for a Chappal Toons Short (bold cartoon style Ashish likes:
big two-line title on top, the character + key prop from the hook frame below).
usage: python3 thumb.py scenesNN FRAME "LINE ONE" "LINE TWO" out/<slug>_thumb.jpg [accent_hex]
The hook frame is rendered WITHOUT its caption card, zoomed so the character fills the lower 2/3."""
import sys, importlib
import cairo, numpy as np, cv2
from eng3 import W, H, hx, text, setc, OUT, TITLE_FONT

mod, fr, l1, l2, out = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4], sys.argv[5]
acc = hx(sys.argv[6]) if len(sys.argv) > 6 else hx('ffc93c')
S = importlib.import_module(mod)
# hide the caption card + labels while rendering the background frame
import scenes13, scenes32, scenes48
noop = lambda *a, **k: None
S.card = noop; scenes13.card = noop
for name in ('label', 'label2', 'lab'):
    if hasattr(S, name):
        setattr(S, name, noop)
surf = S.render1(fr) if hasattr(S, 'render1') else S.render(fr)
img = np.ndarray((H, surf.get_stride() // 4, 4), np.uint8, surf.get_data())[:, :W, :3].copy()
# zoom 1.25 on the action (centre-ish, slightly low) so characters read at thumbnail size
z = 1.25
M = cv2.getRotationMatrix2D((W / 2, H * 0.62), 0, z)
img = cv2.warpAffine(img, M, (W, H), borderMode=cv2.BORDER_REPLICATE)
s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
a = np.ndarray((H, s.get_stride() // 4, 4), np.uint8, s.get_data()); a[:, :W, :3] = img; s.mark_dirty()
ctx = cairo.Context(s)
# soft top band so the title pops
g = cairo.LinearGradient(0, 0, 0, 900)
g.add_color_stop_rgba(0, 0.05, 0.03, 0.1, 0.55); g.add_color_stop_rgba(1, 0.05, 0.03, 0.1, 0)
ctx.set_source(g); ctx.rectangle(0, 0, W, 900); ctx.fill()
text(ctx, l1, W / 2, 420, 160, (1, 1, 1), ow=22, maxw=900, font=TITLE_FONT)
text(ctx, l2, W / 2, 590, 180, acc, ow=24, maxw=900, ang=-0.03, font=TITLE_FONT)
s.write_to_png(out + '.png')
cv2.imwrite(out, cv2.imread(out + '.png'), [cv2.IMWRITE_JPEG_QUALITY, 92])
import os; os.remove(out + '.png')
print(out)
