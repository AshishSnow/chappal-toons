"""see covers on the real channel page: python3 grid.py out.jpg a.jpg b.jpg ..."""
import cv2,numpy as np,sys,os
S=cv2.imread(os.path.join(os.path.dirname(os.path.abspath(__file__)),'channel_page.jpg')); O=[]
for f in sys.argv[2:]:
    c=S.copy(); c[258:855,0:358]=cv2.resize(cv2.imread(f),(400,711),interpolation=3)[57:654,21:379]; O.append(cv2.resize(c,(540,782),interpolation=3))
cv2.imwrite(sys.argv[1],np.hstack(O))
