"""Tools for the sun film: sky, light, ice, signs, the huddle."""
import re, bisect
from play import *
from play import _blur, _x
from film import tower, bell, room, SAFE
import film as Z
CUE = os.environ.get('CUE', HERE+'/suncue.json'); W_ = json.load(open(CUE)); NW_ = [re.sub(r"[^a-z0-9']", '', w[0].lower().replace('’', "'")) for w in W_]
def span(p, n=0):
    q = [x for x in (re.sub(r"[^a-z0-9']", '', w.lower()) for w in p.split()) if x]; k = [i for i in range(len(NW_)) if NW_[i:i+len(q)] == q]
    if len(k) <= n: raise KeyError(f'{p} #{n}')
    return W_[k[n]][1], W_[k[n]+len(q)-1][2]
def cue(p, n=0): return span(p, n)[0]
END = round((W_[-1][2]+4.6)*30)/30; SH = []
def at(p, n=0, off=-.12):
    t = p if isinstance(p, (int, float)) else max(0, cue(p, n)+off)
    def d(fn): SH.append((t, fn)); return fn
    return d
def S(f, p, n=0): return f.g-cue(p, n)
def T(day): return int(round(55-26.5*math.log(1+day)))
# ------------------------------------------------ light and sky
@functools.lru_cache(8)
def _glow(n=256, p=2.2): y, x = np.mgrid[0:2*n, 0:2*n].astype(np.float32); d = np.hypot(x-n+.5, y-n+.5)/n; return np.clip(1-d, 0, 1)**p
_gc = LRU(120)
def glow(f, X, Y, r, col=(255, 210, 130), k=1., p=2.2):
    """add soft light; col = r g b"""
    f.flush(); r = max(2, int(r)); q = max(1, min(4, r//90)); key = (r//4, tuple(col), round(k, 2), p)
    def g(): a = cv2.resize(_glow(256, p), (2*r//q, 2*r//q), interpolation=cv2.INTER_AREA if r//q < 256 else cv2.INTER_LINEAR); a = (a[..., None]*np.array(col[::-1], np.float32)*k).clip(0, 255).astype(np.uint8); return cv2.resize(a, (2*r, 2*r), interpolation=cv2.INTER_LINEAR) if q > 1 else a
    a = _gc.get_(key, g) if r < 700 else g(); h, w = a.shape[:2]; x0, y0 = int(X)-w//2, int(Y)-h//2; a0, b0 = max(0, -x0), max(0, -y0); x1, y1 = max(0, x0), max(0, y0); w2, h2 = min(w-a0, W-x1), min(h-b0, H-y1)
    if w2 > 0 and h2 > 0: f.F[y1:y1+h2, x1:x1+w2] = cv2.add(f.F[y1:y1+h2, x1:x1+w2], a[b0:b0+h2, a0:a0+w2])
@functools.lru_cache(2)
def _stars(kind=0):
    R = np.random.RandomState(4); w, h = 2400, 1350; y = np.linspace(0, 1, h)[:, None, None]; c0, c1 = ((26, 12, 8), (58, 30, 18)) if kind == 0 else ((34, 14, 10), (96, 54, 34)); im = np.ascontiguousarray((np.array(c0)*(1-y)+np.array(c1)*y+np.zeros((h, w, 1))).astype(np.float32))
    n = cv2.resize(R.rand(9, 16).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC); n2 = cv2.resize(R.rand(28, 50).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC); m = np.clip(n*.7+n2*.3-.48, 0, 1)[..., None]; im += m*np.array([90, 46, 50], np.float32); im = im.clip(0, 255).astype(np.uint8)
    for i in range(1500): x, yy = R.randint(0, w), R.randint(0, h); b = R.randint(90, 256); r = 1 if i > 170 else 2 if i > 25 else 3; cv2.circle(im, (x, yy), r, (b, int(b*.96), int(b*.9)), -1, cv2.LINE_AA)
    return im
def sky(f, kind=0, dx=0., dy=0., z=1.):
    f.space = True; im = _stars(kind); M = np.array([[1/z, 0, 240+dx-W/2/z+W/2], [0, 1/z, 135+dy-H/2/z+H/2]]); f.q = []; f.F = np.ascontiguousarray(cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REFLECT)); f.pl = None; f.s = 1.; f.cx = f.cy = 0; f.m = np.zeros(4)
    for i in range(14): x, y = h01(i, 41)*W, h01(i, 43)*H*.7; k = max(0, math.sin(f.g*2+i*2.1)); k > .3 and glow(f, x, y, 26, (200, 215, 255), .5*k, 3.)
@functools.lru_cache(4)
def _disc(on, n=520):
    y, x = np.mgrid[0:2*n+8, 0:2*n+8].astype(np.float32); d = np.hypot(x-n-4, y-n-4)/n; R = np.random.RandomState(8); t = cv2.resize(R.rand(22, 22).astype(np.float32), (2*n+8,)*2, interpolation=cv2.INTER_CUBIC)*.6+cv2.resize(R.rand(60, 60).astype(np.float32), (2*n+8,)*2, interpolation=cv2.INTER_CUBIC)*.4
    if on: a, b, c = np.array([170, 244, 255.]), np.array([60, 190, 255.]), np.array([30, 120, 250.]); u = np.clip(d, 0, 1)[..., None]; im = a*(1-u**2)+b*u**2; im = im*(1-np.clip(t-.52, 0, 1)[..., None]*.55)+c*np.clip(t-.52, 0, 1)[..., None]*.55; e = np.clip((d-.86)/.14, 0, 1)[..., None]; im = im*(1-e*.5)+c*e*.5
    else: im = np.array([52, 36, 40.])*(1-d[..., None]*.55)+t[..., None]*np.array([20, 14, 20.]); k = np.exp(-((t-.5)/.018)**2)[..., None]; im = im+k*np.array([18, 44, 120.])*.8; e = np.clip((d-.9)/.1, 0, 1)[..., None]; im = im+e*np.array([30, 34, 60.])
    al = np.clip((1-d)*n, 0, 1)*255; return np.ascontiguousarray(np.dstack([im.clip(0, 255)*(al[..., None]/255), al]).astype(np.uint8))
def sunp(f, X, Y, r, on=1.):
    """the sun, on = 0..1"""
    if on > 0: p = 1+.02*math.sin(f.g*3); glow(f, X, Y, r*3.1*p, (255, 170, 60), .42*on, 2.4); glow(f, X, Y, r*1.9*p, (255, 215, 130), .7*on, 1.8)
    k = r/520; f.img(_disc(False), X, Y, 1, k=k); on > 0 and f.img(_disc(True), X, Y, on, k=k)
    if on > .3 and r > 60:
        for i in range(12): a = i*math.pi/6+f.g*.22; q = r*(1.20+.05*math.sin(f.g*2.4+i*2)); L_ = r*(.17 if i % 2 else .26); w = r*.055; c, s = math.cos(a), math.sin(a); p = np.array([[X+c*q-s*w, Y+s*q+c*w], [X+c*(q+L_), Y+s*(q+L_)], [X+c*q+s*w, Y+s*q-c*w]], np.int32); cv2.fillPoly(f.F, [p], (110, 214, 255), cv2.LINE_AA)
_ball = {}
def ballp(f, n, X, Y, r, op=1., tint=None):
    if n not in _ball: im = premul(cv2.imread(f'{SP}/x.{n}.webp', -1)); a = im[..., 3] > 128; ys, xs = np.nonzero(a); c = (xs.min()+xs.max())/2, (ys.min()+ys.max())/2; R = (xs.max()-xs.min())/2; q = int(R*1.04); _ball[n] = (np.ascontiguousarray(im[int(c[1]-q):int(c[1]+q), int(c[0]-q):int(c[0]+q)]), R)
    im, R = _ball[n]; f.img(im, X, Y, op, k=r/R, tint=tint)
def earthp(f, X, Y, r, lit=1., ice=0.): ballp(f, 'earthd', X, Y, r); lit > 0 and ballp(f, 'earth', X, Y, r, lit); ice > 0 and ballp(f, 'earthd', X, Y, r, ice, (2.0, 1.7, 1.45))
def full(f, n, z0=1., z1=1.06, c=(.5, .5), dx=0, dy=0, op=None):
    if n not in _x: _x[n] = cv2.imread(f'{SP}/x.{n}.webp')[..., :3]
    z = lerp(z0, z1, ease(f.u)); M = np.array([[1/z, 0, W*c[0]*(1-1/z)-dx], [0, 1/z, H*c[1]*(1-1/z)-dy]]); f.F = np.ascontiguousarray(cv2.warpAffine(_x[n], M, (W, H), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)); f.pl = None; f.s = 1.; f.cx = f.cy = 0; f.m = np.zeros(4)
def cross(f, n0, n1, u, *a, **k):
    """the same view on two background pictures"""
    if u <= 0: return f.bg(n0, *a, **k)
    if u >= 1: return f.bg(n1, *a, **k)
    f.bg(n0, *a, **k); o = f.F; f.bg(n1, *a, **k); f.F = np.ascontiguousarray(cv2.addWeighted(o, 1-u, f.F, u, 0))
# ------------------------------------------------ ice
@functools.lru_cache(60)
def _ice(w, h):
    q = 2; m = Image.new('L', (w*q, h*q), 0); d = ImageDraw.Draw(m); r = int(w*q*.42); d.rounded_rectangle((1, 1, w*q-2, h*q-2), r, fill=255); d.rectangle((1, h*q-r-2, w*q-2, h*q-2), fill=255); b = max(2, int(w*q*.024)); m = np.array(m); k = np.ones((3, 3), np.uint8); inn = cv2.erode(m, k, iterations=b) if b < 40 else cv2.erode(m, np.ones((2*b+1,)*2, np.uint8)); y = np.linspace(0, 1, h*q)[:, None]; al = (inn/255.)*(78+34*y)+((m.astype(np.int32)-inn)/255.)*225; im = np.zeros((h*q, w*q, 4), np.float32); edge = (m.astype(np.float32)-inn)/255.; im[..., 0] = 170+58*edge; im[..., 1] = 222+24*edge; im[..., 2] = 255; im[..., 3] = al; im = Image.fromarray(im.clip(0, 255).astype(np.uint8), 'RGBA'); L_ = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(L_); lw = max(2, int(w*q*.045)); W2, H2 = w*q, h*q
    d.line((W2*.15, H2*.26, W2*.15, H2*.56), fill=(255, 255, 255, 170), width=lw); d.line((W2*.24, H2*.17, W2*.24, H2*.30), fill=(255, 255, 255, 130), width=lw); d.line((W2*.86, H2*.62, W2*.86, H2*.80), fill=(255, 255, 255, 110), width=lw); [d.ellipse((W2*x, H2*y, W2*(x+.045), H2*y+W2*.045), fill=(255, 255, 255, 150)) for x, y in ((.70, .12), (.80, .24))]
    return np4(Image.alpha_composite(im, L_).resize((w, h), Image.LANCZOS))
def popc(f, w, clip, yaw, x, y, z=0., i=0, k=1., hgt=None, **kw):
    """a person inside a block of ice. k 1 = frozen, 0 = free"""
    if k <= 0: return who(f, w, clip, yaw, x, y, z, **kw)
    t = tuple(lerp((1., 1., 1.), (1.30, 1.12, .86), k)); f.put(w, clip, yaw, x, y, z, i, tint=t, add=tuple(v*k for v in (.16, .10, .03)), **kw); hs = (hgt or 3.25*SZ.get(w, .66)*(1.27 if w[:5] == 'mayor' else 1.))*f.s*1.0*.80; ws = 1.86*SZ.get(w, .66)*f.s
    if hs < 6: return
    im = _ice(max(4, int(ws)), max(6, int(hs*1.10))); X, Y = f.pt(x, y, z); d0 = LY.dep(x, y, z)-(.22 if f.pl is None or f.pl.al is not None else .31)-.02; b = clamp(sum(f.lightat(x, y))/340., .42, 1.05) if f.night and f.pl is not None else 1.; f.q.append((d0, im, int(X-im.shape[1]/2), int(Y-im.shape[0]+.10*ws), Y, (b, b, b), None, k))
def frost(f, k=1.):
    """ice flowers around the edge of the picture"""
    a = _blur.get_(('frost',), _frost); f.img(a, 0, 0, k, 0, 0)
def _frost():
    R = np.random.RandomState(6); n = sum(cv2.resize(R.rand(int(9*q), int(16*q)).astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC)/q**.6 for q in (1, 2.5, 6, 14)); n = (n-n.min())/(n.max()-n.min()); y, x = np.mgrid[0:H, 0:W].astype(np.float32); d = np.minimum(np.minimum(x, W-x), np.minimum(y, H-y))/330.; a = np.clip((1-d)*1.15+(n-.55)*1.3, 0, 1)*215; r = np.clip(1-np.abs(n-.5)*26, 0, 1)*np.clip(1.2-d, 0, 1)*70; a = np.clip(a+r, 0, 235); return np.ascontiguousarray(np.stack([a, a*.98, a*.92, a], -1).astype(np.uint8))
def icebust(f, n, x=.5, h=1., k=1., i=0, **kw): bust(f, n, x, h, i=i, tint=tuple(lerp((1., 1., 1.), (1.30, 1.10, .82), k)), grow=.02, **kw); k > .05 and f.img(_ice(900, 1240), W*x, 40+0*H, k, .5, 0)
# ------------------------------------------------ signs
@functools.lru_cache(6)
def popi(s):
    q = 4; im = Image.new('RGBA', (s*q, s*q), (0, 0, 0, 0)); d = ImageDraw.Draw(im); u = s*q/100; d.rounded_rectangle([v*u for v in (44, 62, 56, 98)], 5*u, fill=(226, 184, 128, 255)); d.rounded_rectangle([v*u for v in (26, 4, 74, 72)], 22*u, fill=(120, 205, 255, 255)); d.rectangle([v*u for v in (26, 46, 74, 72)], fill=(120, 205, 255, 255)); d.rounded_rectangle([v*u for v in (35, 16, 42, 54)], 3*u, fill=(255, 255, 255, 215)); return np4(im.resize((s, s), Image.LANCZOS))
def hud3(f, day=None, temp=None, pops=None, clock=None, op=1.):
    x = 44
    if day is not None: s = f'{day}'; w = 150+len(s)*34; f.img(panel(w, 84, 24, '#12172e', 215), x, 40, op, 0, 0); f.txt(x+22, 82, 'DAY', 34, 'fred', '#9fb0e6', cx=0, op=op); f.txt(x+98, 82, s, 56, 'fred', '#ffffff', cx=0, op=op); x += w+16
    if clock: w = 60+len(clock)*26; f.img(panel(w, 84, 24, '#12172e', 215), x, 40, op, 0, 0); f.txt(x+w/2, 82, clock, 48, 'fred', '#ffd45e', op=op); x += w+16
    if temp is not None: s = (f'{temp}°F').replace('-', '−'); c = '#ffb35e' if temp > 40 else '#ffffff' if temp > 25 else '#8fd4ff'; w = 74+len(s)*31; f.img(panel(w, 84, 24, '#12172e', 215), W-44-w, 40, op, 0, 0); f.txt(W-44-w/2, 82, s, 56, 'fred', c, op=op)
    if pops is not None: w = 214; y = 40+(100 if temp is not None else 0); f.img(panel(w, 84, 24, '#12172e', 215), W-44-w, y, op, 0, 0); f.img(popi(62), W-44-w+48, y+42, op); f.txt(W-44-24, y+42, str(int(pops)), 56, 'fred', '#8fd4ff', cx=1, op=op)
def left(f, sec, col='#ffd45e', s='SUNLIGHT LEFT', y=40, x=None):
    x = x or (W/2 if f.pl is None and getattr(f, 'space', False) else 270)
    sec = max(0, int(sec)); f.late.append(lambda: (f.img(panel(430, 128, 26, '#12172e', 225), x, y, 1, .5, 0), f.txt(x, y+32, s, 32, 'fred', '#9fb0e6'), f.txt(x, y+84, f'{sec//60}:{sec%60:02d}', 72, 'fred', col)))
def rule(f, n): f.late.append(lambda: (f.img(panel(330, 96, 26, '#ffcf3d', 255), 60, 48, 1, 0, 0), f.txt(225, 98, f'RULE {n}', 64, 'lucky', '#1b1f3a')))
def btn(f, X, Y, kind, t, k=1.):
    """the red and the blue button; t = seconds since it came"""
    if t < 0: return
    log(f, 'btn', f.t-t, kind)
    a = max(.05, back(clamp(t/.28)))*k*(1+.035*math.sin(t*9)*(t > .4)); pr = max(0, 1-abs(t-1.0)/.16); a *= 1-.10*pr
    def d():
        if kind == 'sub': f.img(panel(760, 190, 44, '#8f0a16', 255), X, Y+12, k=a); f.img(panel(760, 190, 44, '#ff1f2d', 255), X, Y+12*pr, k=a); f.txt(X, Y+12*pr, 'SUBSCRIBE', 118, 'lucky', '#ffffff', k=a)
        else:
            f.img(panel(330, 190, 44, '#14469e', 255), X, Y+12, k=a); f.img(panel(330, 190, 44, '#2f7fff', 255), X, Y+12*pr, k=a); f.img(thumb(150), X-72*a, Y+12*pr, k=a); f.txt(X+66*a, Y+12*pr, 'LIKE', 84, 'lucky', '#ffffff', k=a)
    f.late.append(d)
@functools.lru_cache(4)
def thumb(s):
    q = 4; im = Image.new('RGBA', (s*q, s*q), (0, 0, 0, 0)); d = ImageDraw.Draw(im); u = s*q/100; F = (255, 255, 255, 255); d.rounded_rectangle([v*u for v in (12, 44, 30, 90)], 5*u, fill=F); d.rounded_rectangle([v*u for v in (35, 42, 86, 90)], 12*u, fill=F); d.polygon([v*u for v in (36, 50, 50, 10, 62, 12, 62, 46)], fill=F); d.ellipse([v*u for v in (47, 6, 64, 24)], fill=F); return np4(im.resize((s, s), Image.LANCZOS))
def bread(f, X, Y, w, h, op=1., al=255):
    q = 2; k = ('bread', int(w), int(h), al)
    def g(): im = Image.new('RGBA', (int(w)*q, int(h)*q), (0, 0, 0, 0)); d = ImageDraw.Draw(im); W2, H2 = int(w)*q-1, int(h)*q-1; r = min(W2, H2)*.24; d.rounded_rectangle((0, 0, W2, H2), r, fill=(188, 112, 52, al)); b = max(3, min(W2, H2)*.07); d.rounded_rectangle((b, b, W2-b, H2-b), r*.8, fill=(250, 222, 170, al)); return np4(im.resize((int(w), int(h)), Image.LANCZOS))
    f.img(_blur.get_(k, g), X, Y, op)
def logs(f, x, y, part, n=(17, 9)):
    """the pile of wood next to the sawmill. part 1..0"""
    f.flush(); tot = sum(n[0]-j for j in range(n[1])); m = int(round(tot*part)); k = 0; r = .36*f.s; order = [(j, i) for j in range(n[1]) for i in range(n[0]-j)]; b = clamp(sum(f.lightat(x, y))/300., .45, 1.1) if f.night else 1.12; c = lambda *v: tuple(int(q*b) for q in v)
    for j, i in order[:m]:
        X, Y = f.pt(x+(i-(n[0]-j-1)/2)*.70, y, .36+j*.62); X2, Y2 = f.pt(x+(i-(n[0]-j-1)/2)*.70, y+2.6, .36+j*.62); X, Y, X2, Y2 = map(int, (X, Y, X2, Y2)); cv2.line(f.F, (X2, Y2), (X, Y), c(38, 62, 92), max(1, int(2*r)), cv2.LINE_AA)
    for j, i in order[:m]: X, Y = map(int, f.pt(x+(i-(n[0]-j-1)/2)*.70, y, .36+j*.62)); a = (max(1, int(r)), max(1, int(r*.92))); cv2.ellipse(f.F, (X, Y), a, 0, 0, 360, c(40, 70, 108), -1, cv2.LINE_AA); cv2.ellipse(f.F, (X, Y), (max(1, int(r*.80)), max(1, int(r*.74))), 0, 0, 360, c(120, 178, 222), -1, cv2.LINE_AA); r > 8 and cv2.ellipse(f.F, (X, Y), (int(r*.42), int(r*.38)), 0, 0, 360, c(84, 136, 184), max(1, int(r*.09)), cv2.LINE_AA)
MILL = (58.5, -60.0)
def huddle(f, cx, cy, n=90, R=4.3, yaw='E', named=(), go=True, swap=16., sc=1., mid=None, seed=0, v=1.2, tint=None):
    """many people walking very close; everybody slowly moves in and out"""
    N = dict(named)
    if mid: mid()
    for i in range(n):
        u = ((i+.5)/n+f.g/swap) % 1; q = abs(2*u-1); r = R*math.sqrt(q*.97+.03) if not mid else 1.25+(R-1.25)*math.sqrt(q); a = i*2.39996+.10*math.sin(f.g*.9+i); x, y = cx+r*math.cos(a), cy+r*math.sin(a)*.92; w = N.get(i, f'k{(i*7+seed) % 12}'); y_ = yaw if go else ('S', 'C', 'W', "S'")[i % 4]; f.put(w, 'walk' if go else 'st', y_, x, y, 0, int((f.g*v+h01(i, 3))*8) % 8 if go else (1 if (f.g+h01(i, 9)*3.3) % 3.3 < .13 else 0), sc=sc, bob=abs(.03*math.sin(f.g*5+i)), tint=tint)
NM = ((3, 'milow'), (11, 'petew'), (24, 'ninaw'), (37, 'momw'), (46, 'oscarw'), (58, 'teacherw'), (71, 'garyw'))
def aura(f, x, y, r, k=1., col=(255, 150, 60)): X, Y = f.pt(x, y, .7); glow(f, X, Y, r*f.s, col, k)
def lamp_at(f, k=1., z=9.9):
    """the little light at the top of the clock tower"""
    X, Y = f.pt(24.6, 25., z); glow(f, X, Y, 7.5*f.s, (255, 170, 80), .80*k, 2.); glow(f, X, Y, 1.7*f.s, (255, 236, 190), 1.*k, 1.2)
def blinks(t, t0, d=.42):
    """two flashes from t0: 1 = on"""
    q = t-t0; return 1. if 0 <= q < d or 2*d <= q < 3*d else 0.
def zz(f, X, Y, t, s=1., n=3):
    for i in range(n):
        u = ((t+i*.7) % 2.1)/2.1; f.late.append(lambda u=u, i=i: f.txt(X+60*u*s+14*math.sin(u*6), Y-150*u*s, 'Z', int((46+34*u)*s), 'lucky', '#cfe0ff', 6, '#141a33', min(1, 4*u, 3*(1-u))))
def light_run(f, u, on, sx=250, ex=1500, X=None):
    """space: sun on the left, earth on the right, the edge of the light is at u 0..1. on: light comes (True) or ends (False)"""
    sky(f, 0, f.g*3); x0, x1 = sx+150, ex-118; x = lerp(x0, x1, u); y = 500; a, b = (x0, x) if on else (x, x1)
    if b-a > 4:
        o = f.F.copy()
        for h_, c in ((118, (40, 120, 200)), (84, (70, 170, 240)), (46, (150, 225, 255))): cv2.rectangle(o, (int(a), y-h_//2), (int(b), y+h_//2), c, -1)
        o = cv2.GaussianBlur(cv2.resize(o, (W//4, H//4), interpolation=cv2.INTER_AREA), (0, 0), 3); o = cv2.resize(o, (W, H), interpolation=cv2.INTER_LINEAR); f.F = np.ascontiguousarray(cv2.addWeighted(f.F, .35, o, .65, 0))
        for i in range(26): q = (h01(i, 5)+f.g*.16*(1+h01(i, 6))) % 1; X_ = x0+(x1-x0)*q; (a+14 < X_ < b-10) and cv2.line(f.F, (int(X_), int(y-44+88*h01(i, 8))), (int(min(b, X_+46)), int(y-44+88*h01(i, 8))), (235, 250, 255), 3, cv2.LINE_AA)
    sunp(f, sx, y, 170, 1. if on else 0.); lit = (1. if u >= 1 else 0.) if on else (0. if u >= 1 else 1.); earthp(f, ex, y, 118, lit); glow(f, x, y, 130, (255, 240, 200) if on else (120, 150, 255), .55)
def graph(f, day, k):
    """cold and fire: two lines over the days"""
    f.F = room_bg().copy(); f.pl = None; x0, y0, w, h = 330, 170, 1260, 620; f.img(panel(w+180, h+170, 34, '#12172e', 235), W/2, y0+h/2+20); X = lambda d: x0+w*d/40.; Yt = lambda t: y0+h*(1-(t+50)/110.)
    for t in (50, 25, 0, -25, -50): y = int(Yt(t)); cv2.line(f.F, (x0, y), (x0+w, y), (74, 54, 44), 2, cv2.LINE_AA); f.txt(x0-14, y, f'{t}°'.replace('-', '−'), 34, 'fred', '#9fb0e6', cx=1)
    for d in (0, 10, 20, 30, 40): f.txt(X(d), y0+h+34, f'day {d}', 32, 'fred', '#9fb0e6')
    D = np.arange(0, max(.2, day)+.01, .25); P1 = np.array([[X(d), Yt(55-26.5*math.log(1+d))] for d in D], np.int32); cv2.polylines(f.F, [P1], False, (255, 200, 120), 10, cv2.LINE_AA); fire = lambda d: Yt(-50+14+72*min(1.4, ((d+1)/34.)**.55)); P2 = np.array([[X(d), fire(d)] for d in D], np.int32); k > 0 and cv2.polylines(f.F, [P2], False, (60, 130, 255), 10, cv2.LINE_AA); a = P1[-1]; cv2.circle(f.F, tuple(int(v) for v in a), 14, (255, 235, 200), -1, cv2.LINE_AA); f.txt(X(8), Yt(18), 'COLD', 62, 'lucky', '#8fd4ff', 9, '#12172e', cx=0); k > 0 and (f.txt(X(20), fire(20)-64, 'WOOD EATEN', 62, 'lucky', '#ff9a4a', 9, '#12172e', k), glow(f, *P2[-1], 70, (255, 150, 60), .8*k))
