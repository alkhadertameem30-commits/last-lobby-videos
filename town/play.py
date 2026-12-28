"""Helpers for the shots: acting, crowds, signs on the screen, weather, close-ups, the window."""
from eng import *
from eng import _strip, _sc
import re
SZ = dict(milo=.70, nina=.47, ninap=.47, ninaz=.47, oscar=.53, gary=.68, garyz=.68, june=.65, kevin=.76, kevinh=.76, walter=.62, mayor=.72, mayorz=.72, pete=.68, petez=.68, olsen=.60, olsenz=.60, bellz=.62, teacher=.65, teacherz=.65, farmer=.70, farmerz=.70, mom=.65, mill1=.74, mill2=.72, mill3=.70, dog=.40, kid1=.50, kid2=.51, kid3=.49, kid4=.48, fam1=.62, fam2=.62, fam3=.55, fam4=.48, fam5=.68)
CSZ = (.66, .62, .68, .63, .52, .61, .70, .50, .64, .64, .67, .60)
for i in range(12): SZ[f'c{i}'] = SZ[f'z{i}'] = SZ[f'k{i}'] = CSZ[i]
SZ.update(ninad=.47, ninaf=.47, ninaw=.47, ninas=.47, milow=.70, oscarw=.53, garyw=.68, garyi=.68, garyh=.68, mayor2=.72, mayors=.72, petew=.68, teacherw=.65, teacher2=.65, momw=.65, walterw=.62, wchair=.62, farmerh=.70, pen=.5, hen=.3)
NC = int(os.environ.get('NC', 12)); LOG = set()
def log(f, kind, t0, s=''): LOG.add((round(f.g-f.t+t0, 2), kind, str(s)[:40]))
DAYS = {int(k): v for k, v in json.load(open(HERE+'/days.json')).items()}
CYC = dict(walk=1.55, run=2.1, zwalk=1.02)
def isz(w): return w.endswith('z') or w == 'kevin' or (w[0] == 'z' and w[1:].isdigit())
def nfr(w, clip, yaw): c = meta(w)['clips']; y = MIR.get(yaw, yaw); return c[f'{clip}.{y}'][0] if f'{clip}.{y}' in c else 0
def face(f, w, talk=False, z=False):
    if talk is True and f.spk() or (isinstance(talk, tuple) and f.spk(*talk)): return (2, 3, 0, 4, 2, 3, 2, 0)[int(f.g*9.5) % 8]
    return 1 if ((f.g+h01(w, 5)*3.1) % 3.1) < .13 else 0
def who(f, w, clip, yaw, x, y, z=0., talk=False, i=None, fps=10., t=None, **k):
    """somebody stands / acts. talk: True, or (a, b) in film seconds"""
    n = nfr(w, clip, yaw) or 5
    if i is None: i = face(f, w, talk) if n == 5 else 0 if n == 1 else int((f.t if t is None else t)*fps+h01(w)*n) % n
    b = .010*math.sin(f.g*2.3+h01(w, 2)*6)*SZ.get(w, .65)/.65; k.setdefault('bob', abs(b)); f.put(w, clip, yaw, x, y, z, i, **k)
def walk(f, w, pts, t0=0., v=1.6, clip='walk', rest=('st', 'S'), only=None, talk=False, z=0., t=None, cyc=None, **k):
    """along a path from time t0; stands (rest) before and after. gives back x, y, arrived"""
    d = max(0., ((f.t if t is None else t)-t0)*v); L = 0.; q = d; r = pts[-1]; yw = None
    for a, b in zip(pts, pts[1:]):
        l = math.hypot(b[0]-a[0], b[1]-a[1])
        if q <= l and l > 0: u = q/l; r = (a[0]+(b[0]-a[0])*u, a[1]+(b[1]-a[1])*u); yw = yaw_of(b[0]-a[0], b[1]-a[1], only); break
        q -= l; L += l
    if d == 0: r = pts[0]; yw = None
    if yw is None:
        if rest: who(f, w, rest[0], rest[1], r[0], r[1], z, talk=talk, **k)
        return r[0], r[1], d > 0
    c = (cyc or CYC['zwalk' if isz(w) else 'run' if clip == 'run' or w == 'nina' else 'walk'])*SZ.get(w, .66)/.66; f.put(w, clip, yw, r[0], r[1], z, int(d/c*8) % 8, **k); return r[0], r[1], False
def mob(f, kind, n, area, seed=1, clip='st', yaws=('S', 'C', "S'", 'W'), jump=False, sc=1., skip=(), **k):
    """n people standing in a rectangle (x0, y0, x1, y1). kind c, z or a number 0..1 = part that is zombies"""
    R = random.Random(seed); x0, y0, x1, y1 = area; P_ = []
    m = max(1, int(math.sqrt(n*(x1-x0)/max(.1, y1-y0)))); r = max(1, math.ceil(n/m)); j = 0
    for a in range(r):
        for b in range(m):
            if j >= n: break
            x = x0+(x1-x0)*(b+.5+R.uniform(-.36, .36))/m; y = y0+(y1-y0)*(a+.5+R.uniform(-.36, .36))/r; c = R.randrange(NC); yw = R.choice(yaws); zz = R.random(); j += 1
            if any((x-p)**2+(y-q)**2 < d*d for p, q, d in skip): continue
            g = kind if kind in ('c', 'z', 'k') else 'z' if zz < kind else 'c'; cl = clip if clip in ('st', 'walk') or g in 'ck' else 'st'; w = f'{g}{c}'; nn = nfr(w, cl, yw) or 1
            ph = R.random()*9; i = 0 if nn == 1 else (1 if ((f.g+ph) % 3.3) < .13 else 0) if nn == 5 else int(f.g*(9 if cl != 'walk' else 7)+ph) % nn
            f.put(w, cl, yw, x, y, 0, i, sc=sc, bob=(abs(math.sin(f.g*8+ph))*.16 if jump else abs(.012*math.sin(f.g*2.1+ph))), **k)
def street(f, kind, n, seed=3, v=.75, lanes=None, t=None, **k):
    """people walking up and down the streets"""
    R = random.Random(seed); T = f.g if t is None else t
    for j in range(n):
        ax = R.random() < .6; ln = R.choice(lanes) if lanes else None; q = R.choice((-1, 1)); sp = v*R.uniform(.7, 1.25)*q; ph = R.random(); c = R.randrange(NC); off = R.uniform(-5.4, 5.4); zz = R.random(); g = kind if kind in ('c', 'z', 'k') else 'z' if zz < kind else 'c'; w = f'{g}{c}'
        if lanes: ax, line, lo, hi = ln
        else: line = R.choice(LY.H_ if ax else LY.V_); lo, hi = (-88, 78) if ax else (-62, 68)
        p = lo+((ph*(hi-lo)+sp*T) % (hi-lo)); x, y = (p, line+off) if ax else (line+off*.7, p); d = abs(sp*T)+ph*50; cy = CYC['zwalk' if g == 'z' else 'walk']*SZ[w]/.66; yw = ('E' if q > 0 else 'W') if ax else ('N' if q > 0 else 'S'); f.put(w, 'walk', yw, x, y, 0, int(d/cy*8) % 8, **k)
# ------------------------------------------------ the real positions from the simulation
_dmp = {}
def simwin(k):
    if not _dmp:
        d = np.load(HERE+'/sim45.npz'); [_dmp.__setitem__(int(n[1:]), d[n]) for n in d.files if n[0] == 'p'] ; [_dmp.__setitem__(('t', int(n[1:])), d[n]) for n in d.files if n[0] == 't']
    return _dmp[('t', k)], _dmp[k]
def sim(f, k, m0, speed, tint=None, sc=1., every=1, glow=False):
    """window k; m0 = minute of the day at the start of the shot, speed = game minutes per second"""
    T, A = simwin(k); m = m0+f.t*speed; tk = m*12; i = int(np.clip(np.searchsorted(T, tk)-1, 0, len(T)-2)); u = float(np.clip((tk-T[i])/max(1, T[i+1]-T[i]), 0, 1)); a, b = A[i], A[i+1]; ok = (a[:, 0] >= 0) & (b[:, 0] >= 0); dx, dy = (b[:, 0]-a[:, 0])/100.*2, (b[:, 1]-a[:, 1])/100.*2; ok &= np.hypot(dx, dy) < 30; x = (a[:, 0]+(b[:, 0]-a[:, 0])*u)/100.*2-92; y = (a[:, 1]+(b[:, 1]-a[:, 1])*u)/100.*2-66
    v = np.hypot(dx, dy)/max(1, T[i+1]-T[i])*12*speed; nz = 0; wl = np.nonzero(ok)[0]
    for j in wl[::every]:
        z = (a[j, 2] & 3) == 2; w = f"{'z' if z else 'c'}{j % NC}"; mv = v[j] > .25; c = CYC['zwalk' if z else 'walk']*SZ[w]/.66; yw = yaw_of(dx[j], dy[j]) if mv else 'SWEN'[j % 4]
        f.put(w, 'walk' if mv else 'st', yw, x[j]+.9*(h01(j, 1)-.5), y[j]+.9*(h01(j, 2)-.5), 0, int(min(v[j], 5.)*f.t/c*8+j) % 8 if mv else 0, sc=sc, tint=tint, sh=.8)
    return m
# ------------------------------------------------ on the screen
def comma(n): return f'{int(round(n)):,}'
def hud(f, day, clock=None, people=None, zom=None, op=1., k=1.):
    """day and clock on the left, people and zombies on the right"""
    if op <= 0: return
    w = 236+(170 if clock else 0); f.img(panel(w, 84, 24, '#12172e', 205), 44, 40, op, 0, 0); f.txt(66, 82, 'DAY', 34, 'fred', '#9fb0e6', cx=0, op=op); f.txt(136, 82, str(day), 56, 'fred', '#ffffff', cx=0, op=op)
    if clock: f.img(panel(3, 50, 1, '#ffffff', 60), 258, 57, op, 0, 0); f.txt(274, 82, clock, 46, 'fred', '#ffd45e', cx=0, op=op)
    if people is not None:
        f.img(panel(214, 84, 24, '#12172e', 205), W-44-214-16-214, 40, op, 0, 0); f.img(panel(214, 84, 24, '#12172e', 205), W-44-214, 40, op, 0, 0); f.img(icn('man', 50, '#7fd0ff'), W-44-214-16-214+42, 82, op); f.txt(W-44-214-16-22, 82, comma(people), 50, 'fred', '#ffffff', cx=1, op=op); f.img(icn('zom', 54, '#93d95a'), W-44-214+44, 82, op); f.txt(W-44-22, 82, comma(zom), 50, 'fred', '#b8f07a', cx=1, op=op)
def daycard(f, a, b=None, t0=0., hold=99., sub='#ffd45e'):
    """big DAY 2 on the picture"""
    log(f, 'day', t0, a)
    t = f.t-t0
    if t < 0 or t > hold+.35: return
    k = back(seg(t, 0, .28, lin)); o = 1-seg(t, hold, hold+.3); f.late.append(lambda: (f.txt(W/2, H*.40, a, 210, 'lucky', '#ffffff', 14, '#141a33', o, k=max(.05, k), shadow=10), b and f.txt(W/2, H*.40+150, b, 78, 'fred', sub, 9, '#141a33', o*seg(t, .22, .45), shadow=6)))
def tag(f, x, y, z, s, sub=None, t0=0., dx=0, dy=-120, col='#ffd45e', hold=99.):
    """small name sign over somebody"""
    s and log(f, 'tag', t0, s)
    t = f.t-t0
    if t < 0 or t > hold: return
    X, Y = f.pt(x, y, z); k = back(seg(t, 0, .25, lin)); X2, Y2 = X+dx, Y+dy
    def d():
        a = label(s, 'fred', 44, '#ffffff'); b = label(sub, 'fred', 30, col) if sub else None; w = max(a.shape[1], b.shape[1] if b is not None else 0)+34; h = 66+(38 if sub else 0); x2, y2 = min(max(X2, w/2+18), W-w/2-18), min(max(Y2, h+18), H-30 if f.nocap else H-132); cv2.line(f.F, (int(X), int(Y)), (int(x2), int(y2)), (255, 255, 255), 3, cv2.LINE_AA); f.img(panel(w, h, 18, '#12172e', 225, col, 3), x2, y2, k=max(.05, k), cy=1); k > .8 and (f.img(a, x2, y2-h+(32 if sub else h/2)), b is not None and f.img(b, x2, y2-26))
    f.late.append(d)
def bubble(f, X, Y, s, t0=0., hold=99., size=44, f_='fred', col='#1b1f3a', bg='#ffffff', side=-1, w=None):
    """speech bubble, tail goes down to X, Y (screen)"""
    log(f, 'bubble', t0, s)
    t = f.t-t0
    if t < 0 or t > hold: return
    k = back(seg(t, 0, .22, lin))
    def d():
        a = label(s, f_, size, col); bw, bh = a.shape[1]+44, a.shape[0]+26; x, y = min(max(X+side*bw*.28, bw/2+18), W-bw/2-18), max(Y-46-bh/2, bh/2+18); yb = int(y+bh/2-4); p = np.array([[X, max(Y, yb+14)], [X+side*10-16, yb], [X+side*10+22, yb]], np.int32); k > .7 and cv2.fillPoly(f.F, [p], tuple(int(v) for v in hexb(bg)[::-1]), cv2.LINE_AA); f.img(panel(bw, bh, 24, bg, 255), x, y, k=max(.05, k)); k > .7 and f.img(a, x, y)
    f.late.append(d)
def note(f, x, y, s, size=70, col='#ffffff', t0=0., hold=99., f_='lucky', st=9, stc='#141a33', rise=False, op=1.):
    log(f, 'note', t0, s)
    t = f.t-t0
    if t < 0 or t > hold+.2: return
    k = back(seg(t, 0, .22, lin))
    if s.strip().lower() not in ('z', 'zz', ''): a = label(s, f_, size, col, st, stc, 5, 8, 'center'); w, h = a.shape[1]/2-6, a.shape[0]/2-6; x, y = (min(max(x, w), W-w) if w*2 < W else x), min(max(y, h), H-h)
    f.late.append(lambda: f.txt(x, y-(seg(t, 0, hold)*40 if rise else 0), s, size, f_, col, st, stc, op*(1-seg(t, hold, hold+.2)), k=max(.05, k), shadow=5))
def bigclock(f, x, y, s, t0=0., size=120, col='#ffd45e', hold=99., flash=None, k0=1.):
    log(f, 'clock', t0, s)
    t = f.t-t0
    if t < 0 or t > hold: return
    k = back(seg(t, 0, .2, lin))*k0
    def d(): a = label(s, 'fred', size, col); f.img(panel(a.shape[1]+56, a.shape[0]+26, 28, '#12172e', 232, flash or '#ffffff', 5), x, y, k=max(.05, k)); k > .8 and f.img(a, x, y, k=k0)
    f.late.append(d)
def burst(f, X, Y, t0, n=16, r=170, cols=((90, 220, 255), (190, 130, 255), (255, 255, 255)), d=.7, size=9):
    log(f, 'burst', t0, n)
    t = f.t-t0
    if t < 0 or t > d: return
    u = t/d
    def g():
        for i in range(n): a = i*2*math.pi/n+h01(i, 7)*.5; q = eout(u)*r*(.6+.5*h01(i, 9)); s = max(1, int(size*(1-u)*(1+.8*h01(i, 3)))); cv2.circle(f.F, (int(X+q*math.cos(a)), int(Y+q*math.sin(a)*.9+60*u*u)), s, cols[i % len(cols)], -1, cv2.LINE_AA)
        if u < .5: cv2.circle(f.F, (int(X), int(Y)), int(eout(u*2)*r*.8), (255, 255, 255), max(1, int(10*(1-2*u))), cv2.LINE_AA)
    f.late.append(g)
def puff(f, X, Y, t0, r=90, col=(120, 214, 150), d=.8, n=11):
    """soft cloud when somebody changes"""
    log(f, 'puff', t0, int(r))
    t = f.t-t0
    if t < 0 or t > d: return
    u = t/d
    def g():
        o = f.F.copy()
        for i in range(n): a = i*2*math.pi/n; q = r*(.25+.75*eout(u)); cv2.circle(o, (int(X+q*math.cos(a)), int(Y+q*.9*math.sin(a))), int(r*(.55-.35*u)), col, -1, cv2.LINE_AA)
        f.F = cv2.addWeighted(o, .85*(1-u)**.8, f.F, 1-.85*(1-u)**.8, 0)
    f.late.append(g)
def snow(f, n=150, wind=30., sp=1., big_=1., seed=5, op=.9):
    f.flush(); R = np.random.RandomState(seed); d = R.uniform(.35, 1, n); x = (R.uniform(0, W+200, n)+f.g*wind*d*2+25*np.sin(f.g*1.1+d*20)) % (W+200)-100; y = (R.uniform(0, H+80, n)+f.g*150*sp*d) % (H+80)-40; b = [flake(max(2, int(r*2)*.5)) for r in (d*4.6*big_)]; m = n; S = np.array([a.ctypes.data for a in b], np.int64); i32 = lambda v: np.asarray(v, np.int32).copy(); w = i32([a.shape[1] for a in b]); z = np.zeros(m); ti = np.tile(IDT, (m, 1)); C.blits(P(f.F), W, H, None, 0, 0, P(z), m, P(S), P(w), P(w), P(i32(x)), P(i32(y)), P(z), P(z), D_(0), D_(0), P(ti), P(i32(np.full(m, op*256)*(.5+.5*d))))
@functools.lru_cache(60)
def flake(r): n = int(r*3)+3; y, x = np.mgrid[0:n, 0:n].astype(np.float32); a = np.clip(1.35-np.hypot(x-n/2+.5, y-n/2+.5)/r, 0, 1)*255; return np.ascontiguousarray(np.stack([a, a, a*.98, a], -1).astype(np.uint8))
def confetti(f, t0=0., n=170, seed=2):
    t = f.t-t0
    if t < 0: return
    def g():
        R = random.Random(seed); cs = ((90, 90, 240), (80, 200, 255), (110, 200, 110), (240, 170, 80), (200, 120, 230), (255, 255, 255))
        for i in range(n):
            x = R.uniform(-40, W+40)+40*math.sin(t*2+i); y = -30-R.uniform(0, 500)+t*R.uniform(210, 380); a = t*R.uniform(2, 7)+i; w = R.uniform(8, 15); c = R.choice(cs)
            if -20 < y < H+20: ca, sa = math.cos(a)*w, math.sin(a)*w; q = abs(math.cos(t*4+i))*.6+.15; cv2.fillPoly(f.F, [np.array([[x-ca, y-sa], [x+sa*q, y-ca*q], [x+ca, y+sa], [x-sa*q, y+ca*q]], np.int32)], c, cv2.LINE_AA)
    f.late.append(g)
_blur = LRU(6)
def soft(f, n, c, w, k=16, dim=.78, room=None):
    """out of focus background for a close-up"""
    def g(): q = Frame(f.g, f.t, f.d); q.bg(n, c, w); q.flush(); a = cv2.resize(q.F, (W//4, H//4), interpolation=cv2.INTER_AREA); a = cv2.GaussianBlur(a, (0, 0), k/4); a = cv2.convertScaleAbs(a, alpha=dim); return cv2.resize(a, (int(W*1.12), int(H*1.12)), interpolation=cv2.INTER_LINEAR)
    im = _blur.get_((n, tuple(c), w, k, dim), g); z = 1+.05*f.u; M = np.array([[1/z, 0, im.shape[1]/2-W/2/z+12*math.sin(f.g*.5)], [0, 1/z, im.shape[0]/2-H/2/z]]); f.F = cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP); f.pl = None; f.s = 1.; f.cx = f.cy = 0; f.m = np.zeros(4)
_bm = {}
def bust(f, n, x=.5, h=1., talk=False, i=None, fps=9., slide=0, dy=0., op=1., fl=False, tint=None, grow=.04, t0=0.):
    """one person very close. x = place across the picture 0..1, h = size"""
    if os.environ.get('FALL') and not os.path.exists(f'{SP}/b.{n}.json'): return note(f, W*x, H*.5, 'BUST '+n, 80)
    if n not in _bm: _bm[n] = json.load(open(f'{SP}/b.{n}.json'))
    k, fw, fh, ax, HH = _bm[n]; st = _strip.get_(('b', n), lambda: [np.ascontiguousarray(a) for a in np.split(premul(cv2.imread(f'{SP}/b.{n}.webp', -1)), k, 1)])
    if i is None: i = face(f, n, talk) if k == 5 else int((f.t)*fps) % k
    s = H/HH*h*(1+grow*f.u); br = 1+.006*math.sin(f.g*2.2); im = st[i % k]; ax_ = ax
    if fl: im = im[:, ::-1]; ax_ = fw-ax
    X = W*x+(slide*W*.5*(1-back(seg(f.t, t0, t0+.4, lin), 1.1)) if slide else 0); M = np.array([[s, 0, X-ax_*s], [0, s*br, H+dy*H+6-fh*s*br]]); nw = W; im2 = cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_LINEAR if s > .55 else cv2.INTER_AREA); f.img(im2, 0, 0, op, 0, 0, tint=tint)
_wm = {}
def wlay(n):
    if n not in _wm: m = json.load(open(f'{SP}/w.{n}.json')); im = premul(cv2.imread(f'{SP}/w.{n}.webp', -1)); _wm[n] = (m, [np.ascontiguousarray(im[:, j*m[1]:(j+1)*m[1]]) for j in range(m[0])])
    return _wm[n]
@functools.lru_cache(4)
def wback(kind):
    """the dark street behind the window"""
    p = plate('mid_wk'); q = p.view(p.sx-3, p.sy+1.5, W/20.); q = cv2.GaussianBlur(cv2.resize(q, (W//4, H//4), interpolation=cv2.INTER_AREA), (0, 0), 5); q = cv2.convertScaleAbs(q, alpha=1.25, beta=8); return cv2.resize(q, (2112, 1188), interpolation=cv2.INTER_LINEAR)
def window(f, L, z0=1., z1=None, at=(.5, .5), at1=None, cur=0., dawn=0., sn=70, wind=14.):
    """L: layers from back to front: (name, frame, dx, dy). cur: 0 curtain closed .. 1 open"""
    z = lerp(z0, z1 or z0, ease(f.u))*W/2112; a = lerp(at, at1 or at, ease(f.u)); ox, oy = W/2-a[0]*2112*z, H/2-a[1]*1188*z; ox, oy = min(0, max(W-2112*z, ox)), min(0, max(H-1188*z, oy)); b = wback(0)
    if dawn: b = cv2.addWeighted(b, 1-dawn, np.full_like(b, (214, 190, 176)), dawn, 0)
    f.F = np.ascontiguousarray(cv2.warpAffine(b, np.array([[z, 0, ox], [0, z, oy]]), (W, H), flags=cv2.INTER_LINEAR)); f.pl = None; f.s = 1.; f.cx = f.cy = 0; f.m = np.zeros(4); done = False
    for l in L:
        n, i, dx, dy = (tuple(l)+(0, 0, 0))[:4]
        if n.startswith('wall') and not done: snow(f, sn, wind, .8, 1.5, op=.85); f.img(glass(round(z, 3), round(ox), round(oy)), 0, 0, 1, 0, 0); done = True
        m, fr = wlay(n); im = fr[i % len(fr)]; x, y = m[3]+dx, m[4]+dy; w, h = m[1], m[2]; sx = 1.
        if n.startswith('cur'):
            q = 1-.66*ease(cur); x = x if n == 'cur_l' else x+w*(1-q); sx = q
        M = np.array([[z*sx, 0, ox+x*z], [0, z, oy+y*z]]); f.img(cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_LINEAR), 0, 0, 1, 0, 0)
@functools.lru_cache(30)
def glass(z, ox, oy):
    """frost in the corners of the glass"""
    m, _ = wlay('wall_c'); im = np.zeros((1188//4, 2112//4), np.float32); R = np.random.RandomState(4); n = cv2.GaussianBlur(R.rand(1188//4, 2112//4).astype(np.float32), (0, 0), 3); n = (n-n.min())/(n.max()-n.min()); x0, x1, y0, y1 = 325, 1650, 120, 925; yy, xx = np.mgrid[0:1188//4, 0:2112//4]*4; d = np.minimum(np.minimum(xx-x0, x1-xx), np.minimum(yy-y0, y1-yy))/150.; a = np.clip((1-d)*.75+(n-.5)*.9, 0, 1)*(d > 0)*150; a = cv2.warpAffine(cv2.resize(a.astype(np.float32), (2112, 1188)), np.array([[z, 0, ox], [0, z, oy]]), (W, H)); return np.ascontiguousarray(np.stack([a*1., a*.97, a*.92, a], -1).astype(np.uint8))
_x = {}
def thing(f, n, bgp=None, z0=1.02, z1=1.1, dx=0., back_=None):
    """something very close (button, flask, can)"""
    if n not in _x: _x[n] = premul(cv2.imread(f'{SP}/x.{n}.webp', -1))
    if bgp: soft(f, *bgp)
    else: f.F = np.ascontiguousarray(back_ if back_ is not None else room_bg().copy()); f.pl = None; f.s = 1.
    z = lerp(z0, z1, ease(f.u)); im = _x[n]; k = W/im.shape[1]*z; f.img(cv2.warpAffine(im, np.array([[k, 0, W/2*(1-z)+dx], [0, k, H/2*(1-z)]]), (W, H), flags=cv2.INTER_LINEAR), 0, 0, 1, 0, 0)
def paper(f, im, x=.5, y=.5, rot=0., z0=1., z1=1.05, t0=0., bgp=None, slide=.25):
    if bgp: soft(f, *bgp)
    k = lerp(z0, z1, f.u); u = eout(seg(f.t, t0, t0+.35, lin)); a = math.radians(rot*(1+.6*(1-u))); h, w = im.shape[:2]; c, s = math.cos(a)*k, math.sin(a)*k; X, Y = W*x, H*(y+slide*(1-u)); M = np.array([[c, -s, X-c*w/2+s*h/2], [s, c, Y-s*w/2-c*h/2]]); q = cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_LINEAR); sh = cv2.GaussianBlur(cv2.resize(q[..., 3], (W//4, H//4)), (0, 0), 5); sh = cv2.warpAffine(cv2.resize(sh, (W, H)), np.float64([[1, 0, 10], [0, 1, 18]]), (W, H)); f.flush(); f.F = np.ascontiguousarray(cv2.multiply(f.F, cv2.merge([255-(sh*.45).astype(np.uint8)]*3), scale=1/255.)); f.img(q, 0, 0, u, 0, 0)
# ------------------------------------------------ captions
class Caps:
    def __init__(s, cue):
        W_ = json.load(open(cue)); s.words = [(a, b) for _, a, b, _, _ in W_]; s.L = []; cur = []; G = []
        for i, (w, a, b, sid, pid) in enumerate(W_):
            cur.append((w, a, b)); n = W_[i+1] if i+1 < len(W_) else None; tx = ' '.join(c[0] for c in cur); rest = ''
            for q in W_[i+1:i+12]:
                if q[3] != sid: break
                rest += ' '+q[0]
            if n is None or n[3] != sid or (re.search(r'[,;:]$|\.\.\.$', w) and len(tx) > 15 and len(rest) > 9) or n[1]-b > .55: G.append(cur); cur = []
        SM = {'a', 'an', 'the', 'of', 'in', 'to', 'and', 'that', 'is', 'was', 'his', 'her', 'my', 'for', 'with', 'at', 'on', 'or', 'but', 'so', 'if', 'as', 'by', 'he', 'she', 'it', 'they', 'i', 'you', 'we', 'one', 'two', 'three', 'doc', 'mrs.', 'officer', 'day', 'very', 'every', 'single', 'from', 'because', 'who', 'were', 'be', 'their', 'its', 'no', 'not', 'when', 'than', 'had', 'has', 'have', "didn't", "doesn't", "can't"}
        for g in G:
            T_ = [c[0] for c in g]; L_ = len(' '.join(T_)); k = max(1, math.ceil(L_/46)); st = 0
            for m in range(k, 1, -1):          # even lines, and no line that ends with a small word
                want = len(' '.join(T_[st:]))/m; best = None
                for e in range(st+1, len(T_)):
                    l = len(' '.join(T_[st:e])); c = abs(l-want)+(7 if T_[e-1].lower().strip('"') in SM else 0)-(6 if T_[e-1][-1] in ',;:' else 0)+(99 if l > 52 else 0)+(30 if len(' '.join(T_[e:])) < 9 else 0)
                    if best is None or c < best[0]: best = (c, e)
                e = best[1]; s.L.append((g[st][1], g[e-1][2], ' '.join(T_[st:e]))); st = e
            s.L.append((g[st][1], g[-1][2], ' '.join(T_[st:])))
        s.L = [(a, min(b+.45, s.L[i+1][0]) if i+1 < len(s.L) else b+.6, t) for i, (a, b, t) in enumerate(s.L)]; s.st = [l[0] for l in s.L]
    def draw(s, f):
        import bisect
        i = bisect.bisect_right(s.st, f.g+.04)-1
        if i < 0: return
        a, b, t = s.L[i]
        if f.g > b: return
        k = .92+.08*eout((f.g-a+.04)/.12); t = t.replace('"', '').replace('“', '').replace('”', ''); f.txt(W/2, H-74, t, 54, 'fred', '#ffffff', 7, '#0d1226', 1., k=k, shadow=4)
