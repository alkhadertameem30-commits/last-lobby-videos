import cv2, numpy as np, glob, json
D = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); H, W = 360, 640; gx, gy = np.meshgrid(np.arange(W, dtype=np.float32), np.arange(H, dtype=np.float32))
def flows(A, B): a, b = cv2.cvtColor(A, cv2.COLOR_BGR2GRAY), cv2.cvtColor(B, cv2.COLOR_BGR2GRAY); return D.calc(a, b, None), D.calc(b, a, None)
def mid(A, B, F, G, u):
    """picture between A and B at 0..1, moved along the flow and mixed"""
    a = cv2.remap(A, gx-u*F[..., 0], gy-u*F[..., 1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); b = cv2.remap(B, gx-(1-u)*G[..., 0], gy-(1-u)*G[..., 1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); return cv2.addWeighted(a, 1-u, b, u, 0)
if __name__ == '__main__':
    side = np.ones(W, bool); side[224:416] = False
    for f in ('film2',):
        L = json.load(open(f'w/{f}/seg.json'))
        for k, (a, b) in enumerate(L):
            I = sorted(int(p[-9:-4]) for p in glob.glob(f'w/{f}/[0-9]*.jpg') if a <= int(p[-9:-4]) <= b)
            if len(I) < 3: continue
            n = max(1, -(-(b-a)//12)); C = [i for i in sorted({a+round((b-a)*q/n) for q in range(n+1)}) if i in I]; E = []
            for i in I:
                if i in C: continue
                p = max([c for c in C if c < i], default=None); q = min([c for c in C if c > i], default=None)
                if p is None or q is None: continue
                A, B, T = (cv2.imread(f'w/{f}/{x:05d}.jpg') for x in (p, q, i)); F, G = flows(A, B); u = (i-p)/(q-p); M = mid(A, B, F, G, u); X = cv2.addWeighted(A, 1-u, B, u, 0)
                e = lambda P: 10*np.log10(65025/((P.astype(np.float32)-T)[:, side]**2).mean()); m = np.percentile(np.hypot(F[..., 0], F[..., 1])[:, side], 97)/2; E.append((round(e(M), 1), round(e(X), 1), round(float(m), 1), i))
            print(f, k, a, b, len(I), 'pictures; psnr flow / plain mix / motion:', E[:14])
