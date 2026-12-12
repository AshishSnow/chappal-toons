"""Contact sheet of test frames WITH Reels/Shorts safe-zone guides drawn on top.
usage: python3 safesheet.py out/sheet.png out/v0000.png out/v0100.png ...
Red = UI zones (top 250, bottom 420, right 120, left 60). Anything important inside red = fix it.
Orange line = Shorts ad-safe bottom (672 px): with a long Shorts title, key text below it can be covered - prefer above."""
import sys, cv2, numpy as np
out, files = sys.argv[1], sys.argv[2:]
ims = []
for f in files:
    im = cv2.imread(f)
    ov = im.copy()
    h, w = im.shape[:2]
    for x0, y0, x1, y1 in ((0, 0, w, 250), (0, h - 420, w, h), (w - 120, 0, w, h), (0, 0, 60, h)):
        cv2.rectangle(ov, (x0, y0), (x1, y1), (40, 40, 255), -1)
    im = cv2.addWeighted(ov, 0.28, im, 0.72, 0)
    cv2.line(im, (0, h - 672), (w, h - 672), (0, 140, 255), 5)
    im = cv2.resize(im, (270, 480))
    cv2.putText(im, f.split('/')[-1][1:5], (66, 20), 0, 0.6, (0, 0, 255), 2)
    ims.append(im)
while len(ims) % 6:
    ims.append(np.zeros_like(ims[0]))
cv2.imwrite(out, np.vstack([np.hstack(ims[i:i + 6]) for i in range(0, len(ims), 6)]))
print(out)
