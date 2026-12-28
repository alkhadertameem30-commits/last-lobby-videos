"""The film engine: background pictures with depth, people, close-ups, signs, captions. numpy + OpenCV + a little C."""
import os, json, math, ctypes, subprocess, sys, random, functools
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
import layout as LY
HERE = os.path.dirname(os.path.abspath(__file__)); PL = os.environ.get('PL', HERE+'/pl'); SP = os.environ.get('SP', HERE+'/sp'); W, H, FPS = 1920, 1080, 30
so = os.environ.get('COMP', '/tmp/comp_%d.so' % os.getuid())
import shutil
if not shutil.which('gcc'): so = HERE+'/comp.so'
elif not os.path.exists(so) or os.path.getmtime(so) < os.path.getmtime(HERE+'/comp.c'): subprocess.run(['gcc', '-O3', '-march=native', '-ffast-math', '-shared', '-fPIC', HERE+'/comp.c', '-o', so+f'.{os.getpid()}'], check=True); os.replace(so+f'.{os.getpid()}', so)
C = ctypes.CDLL(so); P = lambda a: a.ctypes.data_as(ctypes.c_void_p); D_ = ctypes.c_double
TE, CT, CE = math.tan(LY.EL), 1/math.tan(LY.EL), math.cos(LY.EL)
def clamp(x, a=0., b=1.): return max(a, min(b, x))
def ease(x): x = clamp(x); return x*x*(3-2*x)
def eout(x): x = clamp(x); return 1-(1-x)**3
def ein(x): x = clamp(x); return x**2.2
def back(x, k=1.7): x = clamp(x)-1; return 1+x*x*((k+1)*x+k)
def lin(x): return clamp(x)
def lerp(a, b, u): return tuple(lerp(p, q, u) for p, q in zip(a, b)) if isinstance(a, (tuple, list)) else a+(b-a)*u
def seg(t, a, b, e=ease): return e((t-a)/(b-a)) if b > a else float(t >= a)
def pulse(t, a, d=.35): return max(0., 1-abs(t-a)/d) if d else 0.
def h01(*k): return (hash(tuple(k))*2654435761 % 4294967296)/4294967296
# ------------------------------------------------ pictures
class Plate:
    def __init__(s, n):
        m = json.load(open(f'{PL}/{n}.json')); s.ppu, s.sx, s.sy = m['ppu'], m['sx'], m['sy']; s.im = [cv2.imread(f'{PL}/{n}.jpg')]; s.z = np.ascontiguousarray(np.load(f'{PL}/{n}.npz')['z']); s.PH, s.PW = s.z.shape; s.al = None
        if m.get('alpha'): a = cv2.imread(f'{PL}/{n}.a.png', 0); s.al = [a]
        while s.im[-1].shape[1] > 1700: s.im.append(cv2.resize(s.im[-1], None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA)); s.al and s.al.append(cv2.resize(s.al[-1], None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA))
        g = cv2.resize(s.im[0], (max(1, s.PW//24), max(1, s.PH//24)), interpolation=cv2.INTER_AREA); s.lo = cv2.GaussianBlur(g, (0, 0), 1.6).astype(np.float32); s.name = n
    def mat(s, cx, cy, sc):          # output pixel -> picture pixel
        k = s.ppu/sc; return (cx-s.sx)*s.ppu+s.PW/2-W/2*k, k, s.PH/2-(cy-s.sy)*s.ppu-H/2*k, k
    def view(s, cx, cy, sc, bgc=(38, 26, 20)):
        ax, k, ay, _ = s.mat(cx, cy, sc); l = 0
        while l+1 < len(s.im) and k/(2**l) > 1.45: l += 1
        q = 1/2**l; M = np.array([[k*q, 0, (ax+.5)*q-.5], [0, k*q, (ay+.5)*q-.5]]); im = s.im[l]; fl = cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP
        if s.al is None: return cv2.warpAffine(im, M, (W, H), flags=fl, borderMode=cv2.BORDER_REPLICATE)
        f = cv2.warpAffine(im, M, (W, H), flags=fl); a = cv2.warpAffine(s.al[l], M, (W, H), flags=fl)
        b = room_bg(); a3 = cv2.merge((a, a, a)); return cv2.add(cv2.multiply(f, a3, scale=1/255.), cv2.multiply(b, 255-a3, scale=1/255.))
@functools.lru_cache(None)
def room_bg():
    y, x = np.mgrid[0:H, 0:W].astype(np.float32); r = np.sqrt(((x-W/2)/W)**2+((y-H*.45)/H)**2); k = np.clip(1.25-r*1.25, .3, 1.2)[..., None]; return np.clip(k*np.array([74, 50, 36], np.float32)+np.random.RandomState(3).normal(0, 1.5, (H, W, 1)).astype(np.float32)+.5, 0, 255).astype(np.uint8)
class LRU(dict):
    def __init__(s, n): s.n = n; super().__init__()
    def get_(s, k, f):
        if k in s: v = s.pop(k); s[k] = v; return v
        v = f(); s[k] = v
        while len(s) > s.n: s.pop(next(iter(s)))
        return v
_pl = LRU(int(os.environ.get('NPL', 4))); plate = lambda n: _pl.get_(n, lambda: Plate(n))
# ------------------------------------------------ people
_meta = {}; _alias = {}; _strip = LRU(500); _sc = LRU(6000)
def meta(w):
    if w not in _meta:
        q = w
        if os.environ.get('FALL') and not os.path.exists(f'{SP}/{w}.json'): q = {'c': 'gary', 'z': 'z0', 'p': 'gary', 'b': 'ninaz', 't': 'garyz', 'f': 'garyz', 'm': 'gary', 'k': 'nina'}.get(w[0], 'gary')
        _meta[w] = json.load(open(f'{SP}/{q}.json')); _alias[w] = q
    return _meta[w]
def premul(im): a = im[..., 3].astype(np.uint16); [im.__setitem__((..., c), ((im[..., c]*a+127)//255).astype(np.uint8)) for c in range(3)]; return im
def strip(w, key):
    def f():
        n, fw, fh, ax, ay = meta(w)['clips'][key]; im = premul(cv2.imread(f'{SP}/{_alias[w]}.{key}.webp', -1)); return [np.ascontiguousarray(im[:, i*fw:(i+1)*fw]) for i in range(n)], ax, ay
    return _strip.get_((w, key), f)
MIR = {"S'": 'S', "W'": 'W', "E'": 'E', "N'": 'N'}
def has(w, clip, yaw): return f'{clip}.{MIR.get(yaw, yaw)}' in meta(w)['clips']
def spr(w, clip, yaw, i, sc):
    """scaled frame -> image, foot x, foot y"""
    fl = yaw in MIR; y = MIR.get(yaw, yaw); q = round(math.log(max(sc, 1e-3))/math.log(1.015)); k = 1.015**q; m = meta(w); key = f'{clip}.{y}'
    if key not in m['clips']: key = next((f'{clip}.{o}' for o in 'SCWEN' if f'{clip}.{o}' in m['clips']), next(iter(m['clips'])))
    def f():
        fr, ax, ay = strip(w, key); im = fr[i % len(fr)]; ax_ = ax
        if fl: im = im[:, ::-1]; ax_ = im.shape[1]-ax
        nw, nh = max(1, round(im.shape[1]*k)), max(1, round(im.shape[0]*k)); im = cv2.resize(im, (nw, nh), interpolation=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC if k > 1.15 else cv2.INTER_LINEAR); return np.ascontiguousarray(im), ax_*nw/fr[0].shape[1], ay*nh/fr[0].shape[0]
    return _sc.get_((w, key, fl, i, q), f)
_sh = LRU(3000)
def sun_shadow(w, clip, yaw, i, sc):
    """the outline of the person laid on the ground, away from the sun"""
    im, ax, ay = spr(w, clip, yaw, i, sc); q = round(math.log(max(sc, 1e-3))/math.log(1.015))
    def f():
        a = im[..., 3]; h, wd = a.shape; ex = int(.74*ay)+6; hh = int(.76*ay)+8; M = np.array([[1, -.736, ax-ax+.736*ay+2], [0, .756, hh-3-.756*ay]]); s = cv2.warpAffine(a, M, (wd+ex+4, hh)); return np.ascontiguousarray(cv2.GaussianBlur(s, (0, 0), max(.6, 1.6*sc))), ax+2-.0, hh-3
    return _sh.get_((w, clip, yaw, i, q), f)
@functools.lru_cache(400)
def blob(rx, ry):
    w, h = int(rx*2.6)+3, int(ry*2.6)+3; y, x = np.mgrid[0:h, 0:w].astype(np.float32); d = ((x-w/2+.5)/rx)**2+((y-h/2+.5)/ry)**2; return np.ascontiguousarray((np.clip(1.25-d, 0, 1)**1.2*255).astype(np.uint8))
YA = {'S': 0, 'E': 90, 'N': 180, 'W': -90, "S'": -56, "W'": 34, "E'": -146, "N'": 124}
def yaw_of(dx, dy, only=None):
    a = math.degrees(math.atan2(dx, -dy)); return min(only or ('S', 'E', 'N', 'W'), key=lambda k: abs((YA[k]-a+180) % 360-180))
# ------------------------------------------------ writing
FT = {'pop': ('/fonts/Poppins-Bold.ttf', None), 'fred': ('/fonts/Fredoka.ttf', (100, 650)), 'lucky': ('/fonts/LuckiestGuy-Regular.ttf', None), 'hand': ('/fonts/PatrickHand-Regular.ttf', None), 'kid': ('/fonts/Schoolbell-Regular.ttf', None), 'mono': ('/fonts/JetBrainsMono.ttf', (500,)), 'gaegu': ('/fonts/Gaegu-Bold.ttf', None)}
@functools.lru_cache(None)
def font(k, s):
    p, ax = FT[k]; f = ImageFont.truetype(HERE+p, int(s))
    if ax:
        try: a = f.get_variation_axes(); f.set_variation_by_axes([ax[0] if 'eight' not in str(x['name']) and len(ax) > 1 else ax[-1] for x in a])
        except Exception: pass
    return f
def hexb(h): h = h.lstrip('#'); return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))
def np4(im): return premul(cv2.cvtColor(np.array(im), cv2.COLOR_RGBA2BGRA))
@functools.lru_cache(3000)
def label(s, f='fred', size=60, col='#ffffff', st=0, stc='#1b1f3a', shadow=0, pad=8, align='center', sp=.22):
    """text -> premultiplied BGRA picture"""
    F = font(f, size); L = s.split('\n'); bb = [F.getbbox(x or ' ', stroke_width=st) for x in L]; lh = int(size*(1+sp)); w = max(b[2]-b[0] for b in bb)+2*pad+2*st; h = lh*len(L)+2*pad+st*2+shadow; im = Image.new('RGBA', (int(w), int(h)), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for q in ((1,) if shadow else ())+(0,):
        for i, x in enumerate(L):
            tw = bb[i][2]-bb[i][0]; X = pad+st+((w-2*pad-2*st-tw)/2 if align == 'center' else 0 if align == 'left' else w-2*pad-2*st-tw)-bb[i][0]; Y = pad+i*lh
            if q: d.text((X, Y+shadow), x, font=F, fill=hexb(stc)+(150,), stroke_width=st, stroke_fill=hexb(stc)+(150,))
            else: d.text((X, Y), x, font=F, fill=hexb(col)+(255,), stroke_width=st, stroke_fill=hexb(stc)+(255,))
    return np4(im)
@functools.lru_cache(600)
def panel(w, h, r=22, col='#141a33', a=215, bd=None, bw=4, top=None):
    S = 2; im = Image.new('RGBA', (int(w)*S, int(h)*S), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rounded_rectangle((0, 0, w*S-1, h*S-1), r*S, fill=hexb(col)+(a,), outline=hexb(bd)+(255,) if bd else None, width=bw*S if bd else 0); return np4(im.resize((int(w), int(h)), Image.LANCZOS))
def icon(kind, s, c='#ffffff'):
    S = 4; im = Image.new('RGBA', (s*S, s*S), (0, 0, 0, 0)); d = ImageDraw.Draw(im); u = s*S/100; F = hexb(c)+(255,); K = (30, 40, 24, 255)
    if kind == 'man': d.rounded_rectangle([v*u for v in (31, 4, 69, 40)], 10*u, fill=F); d.rounded_rectangle([v*u for v in (22, 45, 78, 98)], 12*u, fill=F)
    if kind == 'zom':
        d.rounded_rectangle([v*u for v in (12, 8, 88, 92)], 20*u, fill=F); [d.ellipse([v*u for v in b], fill=(255, 253, 235, 255), outline=K, width=int(3*u)) for b in ((22, 30, 50, 58), (54, 33, 78, 57))]; [d.ellipse([v*u for v in b], fill=K) for b in ((33, 41, 43, 51), (62, 42, 71, 51))]; d.rounded_rectangle([v*u for v in (33, 66, 68, 79)], 5*u, fill=(92, 40, 44, 255)); d.rectangle([v*u for v in (41, 66, 48, 73)], fill=(255, 252, 230, 255))
    if kind == 'bite': d.ellipse([v*u for v in (8, 8, 92, 92)], fill=(214, 60, 58, 255)); [d.polygon([v*u for v in (x, 34, x+12, 34, x+6, 52)], fill=(255, 255, 255, 255)) or d.polygon([v*u for v in (x, 68, x+12, 68, x+6, 50)], fill=(255, 255, 255, 255)) for x in (24, 38, 52, 66)]
    return im.resize((s, s), Image.LANCZOS)
_ic = {}
def icn(kind, s, c='#ffffff'):
    if (kind, s, c) not in _ic: _ic[kind, s, c] = np4(icon(kind, s, c))
    return _ic[kind, s, c]
def big(a, h): k = h/a.shape[0]; return cv2.resize(a, (max(1, int(a.shape[1]*k)), max(1, int(h))), interpolation=cv2.INTER_AREA if k < 1 else cv2.INTER_LINEAR)
# ------------------------------------------------ one frame
IDT = np.array([256, 256, 256, 0, 0, 0], np.int32)
class Frame:
    def __init__(s, g, t, d, words=()): s.g, s.t, s.d = g, t, d; s.u = clamp(t/d) if d else 0; s.F = None; s.pl = None; s.q = []; s.shq = []; s.words = words; s.night = None; s.sun = True; s.tint_ = (1., 1., 1.); s.late = []; s.nocap = False
    # speaking now?
    def spk(s, a=None, b=None):
        g = s.g
        if a is not None and not a <= g <= b: return False
        return any(p-.02 <= g <= q+.04 for p, q in s.words)
    def bg(s, n, c0, w0, c1=None, w1=None, e=ease, u=None, auto=None, sun=None, tint=None, keep=False):
        """background picture; c = world point in the middle, w = units across"""
        if s.q: s.flush()
        p = plate(n); u = e(s.u if u is None else u); a = LY.scr(*(tuple(c0)+(0.,))[:3]); b = LY.scr(*(tuple(c1 or c0)+(0.,))[:3]); wd = math.exp(lerp(math.log(w0), math.log(w1 or w0), u)); s.cx, s.cy = lerp(a, b, u); s.s = W/wd
        if p.al is None:          # stay inside the picture
            s.s = max(s.s, W*p.ppu/(p.PW-2), H*p.ppu/(p.PH-2)); wd = W/s.s; qx, qy = (p.PW-2)/2/p.ppu-W/2/s.s, (p.PH-2)/2/p.ppu-H/2/s.s; s.cx = clamp(s.cx, p.sx-qx, p.sx+qx); s.cy = clamp(s.cy, p.sy-qy, p.sy+qy)
        s.wd = wd; s.pl = p; ax, bx, ay, by = p.mat(s.cx, s.cy, s.s); s.m = np.array([ax+.5*bx, bx, ay+.5*by, by], np.float64)
        if not keep: s.F = np.ascontiguousarray(p.view(s.cx, s.cy, s.s))
        dark = n.split('_')[-1] in ('ak', 'an', 'bk', 'wk', 'xk', 'so', 'won', 'ss', 'as', 'fs', 'ax', 'cn', 'cw', 'cs', 'sn'); room = p.al is not None; s.night = dark if auto is None else auto; s.sun = (not dark and not room) if sun is None else sun; s.room = room
        s.tint_ = tint or ((1., 1., 1.) if not room else (.86, .95, 1.06)); return s
    def pt(s, x, y, z=0.): u, v = LY.scr(x, y, z); return W/2+(u-s.cx)*s.s, H/2-(v-s.cy)*s.s
    def lightat(s, x, y):
        p = s.pl; u, v = LY.scr(x, y, 0); i = int(clamp(((u-p.sx)*p.ppu+p.PW/2)/24, 0, p.lo.shape[1]-1)); j = int(clamp((p.PH/2-(v-p.sy)*p.ppu)/24, 0, p.lo.shape[0]-1)); return p.lo[j, i]
    def put(s, w, clip, yaw, x, y, z=0., i=0, sc=1., tint=None, add=None, op=1., sh=1., bob=0., dz=0., ref=(118., 112., 108.)):
        """a person at a world place"""
        if op <= 0: return
        k = s.s/meta(w)['ppu']*sc; im, ax, ay = spr(w, clip, yaw, i, k); X, Y = s.pt(x, y, z); Y -= bob*s.s
        if X < -im.shape[1]-250 or X > W+im.shape[1]+250 or Y < -80 or Y-im.shape[0] > H+80: return
        t = s.tint_
        if s.night: l = s.lightat(x, y); t = tuple(clamp(.10+l[c]/ref[c]*1.0, .16, 1.25)*t[c] for c in range(3)); m = max(t); t = tuple(.75*v+.25*m*(1.08, .98, .92)[c] for c, v in enumerate(t))
        if tint: t = tuple(a*b for a, b in zip(t, tint))
        d0 = LY.dep(x, y, z)-(.22 if s.pl is None or s.pl.al is not None else .31)+dz; s.q.append((d0, im, int(round(X-ax)), int(round(Y-ay)), Y, t, add, op))
        if sh > 0:
            if s.sun: m, mx, my = sun_shadow(w, clip, yaw, i, k); s.shq.append((m, int(round(X-mx)), int(round(Y+bob*s.s-my)), z, sh*.42))
            r = .36*sc*s.s*(meta(w).get('sz', 1)); b = blob(max(2, int(r*1.05)), max(1, int(r*.66))); s.shq.append((b, int(X-b.shape[1]/2), int(Y+bob*s.s-b.shape[0]/2), z, sh*(.40 if not s.sun else .22)))
    def flush(s):
        if not s.q and not s.shq: return
        p = s.pl; Z = P(p.z) if p is not None else None; PW, PH = (p.PW, p.PH) if p is not None else (0, 0)
        if s.shq:
            n = len(s.shq); S = np.array([a[0].ctypes.data for a in s.shq], np.int64); sw = np.array([a[0].shape[1] for a in s.shq], np.int32); sh = np.array([a[0].shape[0] for a in s.shq], np.int32); x = np.array([a[1] for a in s.shq], np.int32); y = np.array([a[2] for a in s.shq], np.int32)
            # flat ground at height z: depth grows with the height on the screen
            g0 = np.array([(((s.cy+H/2/s.s)-a[3]*LY.UP[2])*CT+a[3]*LY.FZ*1.0+200)*100 for a in s.shq]); k = np.array([int(a[4]*256) for a in s.shq], np.int32); C.shades(P(s.F), W, H, Z, PW, PH, P(s.m), n, P(S), P(sw), P(sh), P(x), P(y), P(g0), D_(-CT/s.s*100), D_(60.), P(k)); s.shq = []
        if s.q:
            L = sorted(s.q, key=lambda a: -a[0]); n = len(L); S = np.array([a[1].ctypes.data for a in L], np.int64); sw = np.array([a[1].shape[1] for a in L], np.int32); sh = np.array([a[1].shape[0] for a in L], np.int32); x = np.array([a[2] for a in L], np.int32); y = np.array([a[3] for a in L], np.int32); zf = np.array([(a[0]+200)*100 for a in L]); yf = np.array([a[4] for a in L], np.float64)
            ti = np.array([[int(256*v) for v in a[5]]+([int(256*v) for v in a[6]] if a[6] else [0, 0, 0]) for a in L], np.int32); op = np.array([int(clamp(a[7])*256) for a in L], np.int32); C.blits(P(s.F), W, H, Z, PW, PH, P(s.m), n, P(S), P(sw), P(sh), P(x), P(y), P(zf), P(yf), D_(TE/s.s*100), D_(CT/s.s*100), P(ti), P(op)); s.q = []
    def img(s, im, x, y, op=1., cx=.5, cy=.5, k=1., tint=None):
        """premultiplied picture at a screen place"""
        s.flush()
        if op <= 0 or k <= 0: return
        if abs(k-1) > 1e-3: im = cv2.resize(im, (max(1, int(round(im.shape[1]*k))), max(1, int(round(im.shape[0]*k)))), interpolation=cv2.INTER_AREA if k < 1 else cv2.INTER_LINEAR)
        im = np.ascontiguousarray(im); t = np.array([int(256*v) for v in (tint or (1, 1, 1))]+[0, 0, 0], np.int32); S = np.array([im.ctypes.data], np.int64); i32 = lambda v: np.array([int(v)], np.int32); z = np.zeros(1); C.blits(P(s.F), W, H, None, 0, 0, P(z), 1, P(S), P(i32(im.shape[1])), P(i32(im.shape[0])), P(i32(round(x-im.shape[1]*cx))), P(i32(round(y-im.shape[0]*cy))), P(z), P(z), D_(0), D_(0), P(t), P(i32(clamp(op)*256)))
    def txt(s, x, y, tx, size=60, f='fred', col='#ffffff', st=0, stc='#1b1f3a', op=1., cx=.5, cy=.5, k=1., shadow=0, align='center'): s.img(label(tx, f, size, col, st, stc, shadow, 8, align), x, y, op, cx, cy, k)
    def tint(s, b, g, r, vig=None): s.flush(); C.mulmap(P(s.F), W*H, P(vig) if vig is not None else None, P(np.array([int(256*v) for v in (b, g, r)], np.int32)))
    def spot(s, x, y, z, r, lo=.4):
        """dark everywhere but around one place"""
        s.flush(); X, Y = s.pt(x, y, z); yy, xx = np.mgrid[0:H//4, 0:W//4].astype(np.float32); d = ((xx*4-X)/(r*s.s))**2+((yy*4-Y)/(r*s.s*.8))**2; m = np.ascontiguousarray(cv2.resize((255*(lo+(1-lo)*np.exp(-d*d*.7))).astype(np.float32), (W, H), interpolation=cv2.INTER_LINEAR).clip(0, 255).astype(np.uint8)); C.mulmap(P(s.F), W*H, P(m), P(np.array([256, 256, 256], np.int32)))
    def vig(s, k=.35): s.tint(1, 1, 1, vigmap(round(k, 2)))
    def fade(s, a, col=(0, 0, 0)):
        s.flush()
        if a > 0: s.F = cv2.addWeighted(s.F, 1-clamp(a), np.full_like(s.F, col), clamp(a), 0)
    def blur(s, k): s.flush(); q = cv2.resize(s.F, (W//4, H//4), interpolation=cv2.INTER_AREA); s.F = cv2.resize(cv2.GaussianBlur(q, (0, 0), k/4), (W, H), interpolation=cv2.INTER_LINEAR)
    def zoom(s, k, x=.5, y=.5): s.flush(); M = np.array([[1/k, 0, W*x*(1-1/k)], [0, 1/k, H*y*(1-1/k)]]); s.F = cv2.warpAffine(s.F, M, (W, H), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
@functools.lru_cache(40)
def vigmap(k):
    y, x = np.mgrid[0:H, 0:W].astype(np.float32); r = ((x-W/2)/(W/2))**2*.55+((y-H/2)/(H/2))**2*.55; return np.ascontiguousarray((255*(1-k*np.clip(r-.18, 0, 1))).clip(0, 255).astype(np.uint8))
