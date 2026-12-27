"""python sheet.py out.jpg cols time time ... : small pictures of the film side by side"""
import sys, traceback
from film import *
out, cols, T = sys.argv[1], int(sys.argv[2]), [float(x) for x in sys.argv[3:]]; w = int(os.environ.get('TW', 480)); h = w*9//16; L = []
for t in T:
    try: f = cv2.resize(frame(t), (w, h), interpolation=cv2.INTER_AREA)
    except Exception:
        e = traceback.format_exc().strip().split('\n'); print('FAIL', t, e[-1][:200], [l.strip()[:80] for l in e if 'film.py' in l or 'play.py' in l][-2:]); f = np.zeros((h, w, 3), np.uint8); f[..., 2] = 90
    cv2.putText(f, f'{t:.1f}', (6, 18), 0, .5, (0, 0, 0), 3, cv2.LINE_AA); cv2.putText(f, f'{t:.1f}', (6, 18), 0, .5, (255, 255, 255), 1, cv2.LINE_AA); L.append(f)
while len(L) % cols: L.append(np.zeros((h, w, 3), np.uint8))
I = np.concatenate([np.concatenate(L[i:i+cols], 1) for i in range(0, len(L), cols)], 0); q = 88
while True:
    ok, b = cv2.imencode('.jpg', I, [1, q])
    if len(b) < 500000 or q < 40: break
    q -= 6
open(out, 'wb').write(b); print('sheet', I.shape, len(b), q)
