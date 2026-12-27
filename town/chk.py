"""fast check without pictures: signs off the screen, signs on top of each other or of the captions, and the event list. python chk.py ev.json step"""
import os, sys, json, time, collections, bisect
import glob
PLJ = os.environ.get('PL', '/tmp/plj')
import numpy as np, eng, play
from eng import W, H, LY, clamp, lerp, Frame
import math
SZ_ = {'bk': (150., 0., 1.4215712078841813, 2670, 1935), 'gr': (170., 0., 1.158, 2006, 1563), 'hr': (160., 0., 1.3577, 2016, 1600), 'kl': (130., 0., 1.3177, 1872, 1456), 'la': (150., 0., 1.2778, 2385, 1695), 'nr': (190., 0., 1.158, 1824, 1596), 'tw': (170., 0., 1.2778, 1802, 1632)}
PJ = {os.path.basename(p)[:-5]: json.load(open(p)) for p in glob.glob(PLJ+'/*.json')}
class P_:
    def __init__(s, n):
        q = PJ.get(n) or PJ.get({'bak': 'bak_ad', 'tow': 'town_ad'}.get(n[:3], ''));
        if q is None: raise KeyError('no plate '+n)
        s.ppu, s.sx, s.sy, s.PW, s.PH = q['ppu'], q['sx'], q['sy'], q['W'], q['H']; s.al = [np.zeros((s.PH, s.PW), np.uint8)] if q.get('alpha') else None; s.name = n; s.lo = np.full((s.PH//24+1, s.PW//24+1, 3), 100, np.float32)
    mat = eng.Plate.mat
_p = {}
def plate(n):
    if n not in _p: _p[n] = P_(n)
    return _p[n]
Z = np.zeros((H, W, 3), np.uint8); OUT = collections.OrderedDict(); T = []; NAME = {}
lab0 = eng.label
def label(s, *a, **k):
    r = lab0(s, *a, **k); NAME[id(r)] = s; KEEP.append(r) if id(r) not in SEEN else None; SEEN.add(id(r)); return r
KEEP = []; SEEN = set()
def bg(s, n, c0, w0, c1=None, w1=None, e=eng.ease, u=None, auto=None, sun=None, tint=None, keep=False):
    p = plate(n); u = e(s.u if u is None else u); a = LY.scr(*(tuple(c0)+(0.,))[:3]); b = LY.scr(*(tuple(c1 or c0)+(0.,))[:3]); wd = math.exp(lerp(math.log(w0), math.log(w1 or w0), u)); s.cx, s.cy = lerp(a, b, u); s.s = W/wd
    if p.al is None: s.s = max(s.s, W*p.ppu/(p.PW-2), H*p.ppu/(p.PH-2)); wd = W/s.s; qx, qy = (p.PW-2)/2/p.ppu-W/2/s.s, (p.PH-2)/2/p.ppu-H/2/s.s; s.cx = clamp(s.cx, p.sx-qx, p.sx+qx); s.cy = clamp(s.cy, p.sy-qy, p.sy+qy)
    s.wd = wd; s.pl = p; ax, bx, ay, by = p.mat(s.cx, s.cy, s.s); s.m = np.array([ax, bx, ay, by]); s.F = Z
    # is the picture big enough for this view?
    if p.al is None and (ax < -3 or ay < -3 or ax+bx*W > p.PW+3 or ay+by*H > p.PH+3): OUT.setdefault(('EDGE', n), []).append((round(s.g, 1), int(min(ax, ay, p.PW-ax-bx*W, p.PH-ay-by*H))))
    if p.al is None and bx < .52: OUT.setdefault(('BLURRY', n, round(1/bx, 1)), []).append(round(s.g, 1))
    s.night = False; s.sun = True; s.room = False; s.tint_ = (1, 1, 1); return s
def img(s, im, x, y, op=1., cx=.5, cy=.5, k=1., tint=None):
    if op <= .5: return
    w, h = im.shape[1]*k, im.shape[0]*k; r = (x-w*cx, y-h*cy, x+w*(1-cx), y+h*(1-cy)); n = NAME.get(id(im))
    if n: T.append((n, r, k))
Frame.bg = bg; Frame.img = img; Frame.flush = lambda s: s.q.clear() or s.shq.clear(); Frame.put = lambda s, *a, **k: None; Frame.tint = lambda s, *a, **k: None; Frame.fade = lambda s, *a, **k: None; Frame.blur = lambda s, *a: None; Frame.zoom = lambda s, *a: None
eng.label = label; play.label = label; play.snow = lambda *a, **k: None; play.plate = eng.plate = plate
import film
film.label = label; film.snow = lambda *a, **k: None
for m in (play, film):
    for q in ('bust', 'window', 'soft'):
        if hasattr(m, q): setattr(m, q, lambda f, *a, **k: (setattr(f, 'F', Z), setattr(f, 's', 1.), setattr(f, 'cx', 0), setattr(f, 'cy', 0)) and None)
import art
if hasattr(art, 'label'): art.label = label
CAP = play.Caps(os.environ['CUE']); film.CAPS = CAP; t = 0.; st = float(sys.argv[2]) if len(sys.argv) > 2 else .33; ST, SH, END = film.ST, film.SH, film.END; bad = collections.Counter(); OV = collections.OrderedDict(); t0 = time.time(); a_, b_ = (float(sys.argv[3]), float(sys.argv[4])) if len(sys.argv) > 4 else (0, END); t = a_
while t < b_:
    T.clear(); film.frame
    i = max(0, bisect.bisect_right(ST, t+1e-6)-1); a, fn = SH[i]; b = ST[i+1] if i+1 < len(ST) else END; f = Frame(t, t-a, b-a, CAP.words); f.F = Z
    try:
        fn(f); [l() for l in f.late]
        if not f.nocap: n0 = len(T); CAP.draw(f); caps = T[n0:]; del T[n0:]
        else: caps = []
        big = [q for q in T if q[2] > .97 and (q[1][3]-q[1][1]) > 30]
        for n, r, k in big+caps:
            if r[0] < 2 or r[1] < 2 or r[2] > W-2 or r[3] > H-2:
                if r[2] > 5 and r[3] > 5 and r[0] < W-5 and r[1] < H-5: OUT.setdefault(('OFF', fn.__name__, n), []).append((round(t, 1), [int(v) for v in r]))
        for i1, (n, r, k) in enumerate(big):
            for (n2, r2, k2), cp in [(q, 0) for q in big[i1+1:]]+[(q, 1) for q in caps]:
                p = 14; w = min(r[2]-p, r2[2]-p)-max(r[0]+p, r2[0]+p); h = min(r[3]-p, r2[3]-p)-max(r[1]+p, r2[1]+p)
                if w > 12 and h > 10: OV.setdefault((fn.__name__, n, 'CAPTION' if cp else n2), []).append((round(t, 1), int(w), int(h)))
    except Exception as x: bad[(fn.__name__, str(x)[:110])] += 1
    t += st
for k, v in OUT.items(): print(*k, '|', v[0], '..', v[-1], len(v))
print('--- on top of each other')
for k, v in OV.items(): print(*[str(x).replace('\n', '/') for x in k], '|', v[0], '..', v[-1], len(v))
print('--- errors'); [print(k, n) for k, n in bad.items()]
json.dump(sorted(play.LOG), open(sys.argv[1], 'w')); print(len(play.LOG), 'events', round(time.time()-t0, 1), 's')
