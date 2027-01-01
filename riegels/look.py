import cv2,numpy as np,sys
I=[cv2.imread(f) for f in sys.argv[2:]]; b=np.hstack([cv2.resize(i,(540,960),interpolation=3) for i in I]); p=np.full((200,b.shape[1],3),255,np.uint8)
for n,i in enumerate(I): p[:,n*160:n*160+150]=cv2.resize(i[240:1680],(150,200),interpolation=3)
cv2.imwrite(sys.argv[1],np.vstack([b,p]))
