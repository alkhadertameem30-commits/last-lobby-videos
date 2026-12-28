import cv2,glob,sys,numpy as np
fs=sorted(glob.glob(f'st/{sys.argv[1]}_*.jpg'),key=lambda f:float(f.split('_')[-1][:-4])); n=int(sys.argv[2]); c=int(sys.argv[3]); w=int(sys.argv[4])
for k in range(0,len(fs),n):
    ims=[]
    for f in fs[k:k+n]:
        a=cv2.imread(f); a=cv2.resize(a,(w,w*16//9),interpolation=cv2.INTER_AREA); cv2.putText(a,f.split('_')[-1][:-4],(4,18),0,.55,(0,0,255),2); ims.append(a)
    while len(ims)%c: ims.append(ims[0]*0)
    cv2.imwrite(f'st/sheet_{sys.argv[1]}_{k//n}.png',np.vstack([np.hstack(ims[i:i+c]) for i in range(0,len(ims),c)]))
