import sys, cv2, capt, numpy as np
L=[]
for a in sys.argv[2:]:
    f,i=a.split(':'); im=cv2.cvtColor(cv2.imread(f'fr/film{f}/{int(i):05d}.jpg'),cv2.COLOR_BGR2RGB); im=capt.Cap(f).draw(im,int(i)/30); L.append(cv2.resize(im,(405,720),interpolation=cv2.INTER_AREA))
n=6; rows=[np.hstack((L[r:r+n]+[np.zeros_like(L[0])]*n)[:n]) for r in range(0,len(L),n)]; cv2.imwrite(sys.argv[1],cv2.cvtColor(np.vstack(rows),cv2.COLOR_RGB2BGR),[cv2.IMWRITE_JPEG_QUALITY,84])
