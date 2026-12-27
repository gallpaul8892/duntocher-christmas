import cv2,numpy as np,sys
o=sys.argv[1]; c=int(sys.argv[2]); w=int(sys.argv[3]); L=[cv2.imread(f) for f in sys.argv[4:]]; L=[cv2.resize(i,(w,int(i.shape[0]*w/i.shape[1])),interpolation=cv2.INTER_AREA) for i in L]
while len(L)%c: L.append(np.zeros_like(L[0]))
cv2.imwrite(o,np.vstack([np.hstack(L[k:k+c]) for k in range(0,len(L),c)]),[cv2.IMWRITE_JPEG_QUALITY,88])
