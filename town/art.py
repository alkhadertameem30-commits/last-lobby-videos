"""Flat pictures: code, letters, bills, charts, the 200 towns."""
from eng import *
S2 = 2
def cv(w, h, bg=(0, 0, 0, 0)): im = Image.new('RGBA', (int(w*S2), int(h*S2)), bg); return im, ImageDraw.Draw(im)
def fin(im, down=S2): return np4(im.resize((im.width//down, im.height//down), Image.LANCZOS)) if down > 1 else np4(im)
def T(d, x, y, s, f='fred', z=40, c='#222222', a='la', st=0, sc='#ffffff'): d.text((x*S2, y*S2), s, font=font(f, z*S2), fill=hexb(c)+(255,), anchor=a, stroke_width=st*S2, stroke_fill=hexb(sc)+(255,))
def R_(d, x0, y0, x1, y1, r, c, o=None, w=3): d.rounded_rectangle((x0*S2, y0*S2, x1*S2, y1*S2), r*S2, fill=hexb(c)+(255,) if isinstance(c, str) else c, outline=hexb(o)+(255,) if o else None, width=w*S2)
@functools.lru_cache(None)
def code(hl=False, blurline=False):
    w, h = 1240, 760; im, d = cv(w, h); R_(d, 0, 0, w, h, 22, '#1b2036', '#3b4470', 3); R_(d, 0, 0, w, 58, 22, '#2a3154'); d.rectangle((0, 34*S2, w*S2, 58*S2), fill=hexb('#2a3154')+(255,)); [d.ellipse(((24+i*34)*S2, 20*S2, (42+i*34)*S2, 38*S2), fill=hexb(c)+(255,)) for i, c in enumerate(('#ff6b60', '#ffc046', '#4cd07a'))]; T(d, w/2, 29, 'zombie.c', 'mono', 24, '#aab4e0', 'mm')
    L = [('void zombie(person *z) {', 0, '#7fd0ff'), ('person *p = nearest_human(z);', 1, '#e8ecff'), ('if (p) {', 1, '#ffb0d0'), ('chase(z, p);', 2, '#e8ecff'), ('bite(z, p);', 2, '#e8ecff'), ('return;', 2, '#ffb0d0'), ('}', 1, '#e8ecff'), ('', 0, '#ffffff'), ("// if there's nobody to chase...", 1, '#7f8ab8'), ('do_what_you_always_did(z);', 1, '#fff2a8'), ('}', 0, '#7fd0ff')]
    if hl: R_(d, 74, 96+8*56-6, w-40, 96+10*56+2, 12, (255, 220, 90, 60), '#ffd45e', 4)
    for i, (s, t, c) in enumerate(L): T(d, 46, 96+i*56, f'{i+41}', 'mono', 28, '#4c567f'); T(d, 116+t*46, 96+i*56, s, 'mono', 36, c)
    if blurline: from PIL import ImageFilter; b = (74*S2, (96+8*56-10)*S2, (w-40)*S2, (96+10*56+4)*S2); im.paste(im.crop(b).filter(ImageFilter.GaussianBlur(17)), b[:2])
    return fin(im)
@functools.lru_cache(None)
def towns(n=200, only=False):
    """200 small towns: green = zombies won, yellow = everybody came back"""
    V = json.load(open(HERE+'/runs200.json')); c = 20; a = 62; g = 10; w, h = c*(a+g)+g, 10*(a+g)+g; im, d = cv(w, h)
    for i, p in enumerate(V):
        x, y = g+(i % c)*(a+g), g+(i//c)*(a+g); ok = p >= 990
        if i < n: R_(d, x, y, x+a, y+a, 11, '#ffc93d' if ok else ('#2c3a2a' if only else '#6fae3f')); ic = icon('man' if ok else 'zom', 44, '#ffffff' if ok else ('#4b5f46' if only else '#c9f08a')); ic = ic.resize((44*S2, 44*S2)); im.alpha_composite(ic, (int((x+9)*S2), int((y+9)*S2)))
        else: R_(d, x, y, x+a, y+a, 11, '#242b4a')
    return fin(im)
@functools.lru_cache(None)
def tile(ok, a=560):
    """one town, sharp when it is big"""
    im, d = cv(a, a); q = a/62; R_(d, 0, 0, a, a, int(11*q), '#ffc93d' if ok else '#6fae3f'); s = int(44*q)*S2; im.alpha_composite(icon('man' if ok else 'zom', int(44*q), '#ffffff' if ok else '#c9f08a').resize((s, s)), (int(9*q)*S2, int(9*q)*S2)); return fin(im)
@functools.lru_cache(None)
def letter(op=False):
    if not op:
        w, h = 900, 580; im, d = cv(w, h); R_(d, 0, 0, w, h, 16, '#fff6dc', '#e2cfa2', 4); d.line([v*S2 for v in (10, 14, w/2, 250, w-10, 14)], fill=hexb('#e2cfa2')+(255,), width=5*S2); R_(d, w-190, 40, w-50, 200, 6, '#ffffff', '#d8433a', 5); T(d, w-120, 120, '♥', 'pop', 84, '#e8455a', 'mm') if 0 else None; hrt(d, w-120, 120, 44, '#e8455a')
        T(d, 120, 270, "Milo's Bakery", 'kid', 92, '#3a4a8a'); T(d, 120, 372, 'Main Street', 'kid', 78, '#3a4a8a'); T(d, 120, 462, 'Maplewick', 'kid', 78, '#3a4a8a'); return fin(im)
    w, h = 820, 1000; im, d = cv(w, h); R_(d, 0, 0, w, h, 10, '#fffdf2', '#e8dfc4', 3); [d.line((60*S2, (190+i*92)*S2, (w-60)*S2, (190+i*92)*S2), fill=(170, 200, 235, 255), width=2*S2) for i in range(8)]
    for i, s in enumerate(('Dear Gary.', 'You look tired.', 'Please have a', 'cinnamon roll.', '', 'Love, Nina')): T(d, 76, 180+i*92, s, 'kid', 84, ('#d8433a', '#3f7fc4', '#3f9a5a', '#e08a2a', '#000000', '#8a4fb0')[i], 'ls')
    mx, my = 600, 760; R_(d, mx-46, my-40, mx+46, my+40, 14, '#8fcb56'); R_(d, mx-54, my-66, mx+54, my-34, 8, '#4f86d0'); R_(d, mx-40, my+44, mx+40, my+130, 10, '#4f86d0'); [d.ellipse(((mx+q*20-9)*S2, (my-14)*S2, (mx+q*20+9)*S2, (my+6)*S2), fill=(40, 40, 40, 255)) for q in (-1, 1)]; d.arc(((mx-22)*S2, (my-4)*S2, (mx+22)*S2, (my+28)*S2), 10, 170, fill=(40, 40, 40, 255), width=5*S2); hrt(d, mx+110, my-40, 30, '#ff6f91'); hrt(d, mx-120, my+20, 22, '#ff9db5'); return fin(im)
def hrt(d, x, y, r, c): f = hexb(c)+(255,); [d.ellipse(((x+q*r*.5-r*.55)*S2, (y-r*.7)*S2, (x+q*r*.5+r*.55)*S2, (y+r*.4)*S2), fill=f) for q in (-1, 1)]; d.polygon([v*S2 for v in (x-r*1.0, y, x+r*1.0, y, x, y+r*1.15)], fill=f)
@functools.lru_cache(None)
def bill():
    w, h = 760, 940; im, d = cv(w, h); R_(d, 0, 0, w, h, 10, '#fffbe8', '#e0d6b0', 3); R_(d, 0, 0, w, 150, 10, '#ffcf3d'); d.polygon([v*S2 for v in (92, 30, 58, 84, 84, 84, 70, 126, 118, 66, 90, 66, 106, 30)], fill=hexb('#3a2f10')+(255,)); T(d, 150, 75, 'ELECTRIC BILL', 'pop', 62, '#3a2f10', 'lm')
    for i, (a, b) in enumerate((('Customer', "Milo's Bakery"), ('Lights on', '1'), ('Everybody else', '0'), ('Days', '78'))): T(d, 60, 225+i*92, a, 'fred', 46, '#8a7f5a', 'lm'); T(d, w-60, 225+i*92, b, 'fred', 46, '#2a2a2a', 'rm'); d.line((60*S2, (270+i*92)*S2, (w-60)*S2, (270+i*92)*S2), fill=(225, 215, 180, 255), width=2*S2)
    T(d, 60, 660, 'TOTAL', 'pop', 60, '#2a2a2a', 'lm'); T(d, w-60, 660, '$312.40', 'pop', 72, '#d8433a', 'rm'); im2, d2 = cv(460, 110); d2.rounded_rectangle((4*S2, 4*S2, 456*S2, 106*S2), 14*S2, outline=hexb('#d8433a')+(230,), width=7*S2); d2.text((230*S2, 55*S2), 'PAY ON TIME', font=font('pop', 52*S2), fill=hexb('#d8433a')+(230,), anchor='mm'); im.alpha_composite(im2.rotate(9, expand=True, resample=Image.BICUBIC), (int(150*S2), int(745*S2))); return fin(im)
@functools.lru_cache(None)
def loaves(n, tot=None):
    w, h = 90, 60; im, d = cv(w, h); R_(d, 4, 14, 86, 54, 18, '#c9853e'); [d.line([v*S2 for v in (x, 22, x+10, 44)], fill=hexb('#f0c988')+(255,), width=5*S2) for x in (22, 40, 58)]; return fin(im)
def dots(f, t, picked=None, k=1., x=.5, y=.52):
    """200 small dots, one is pink"""
    def g():
        a = 34*k; w = 20*a
        for i in range(200):
            X, Y = int(W*x-w/2+(i % 20+.5)*a), int(H*y-5*a+(i//20+.5)*a); on = i == picked; cv2.circle(f.F, (X, Y), int(a*(.42 if on else .30)), (190, 110, 255) if i == 137 else (150, 110, 80), -1, cv2.LINE_AA)
            if on: cv2.circle(f.F, (X, Y), int(a*.62), (255, 255, 255), 4, cv2.LINE_AA)
    f.late.append(g)
def curve(f, x, y, w, h, vals, u, col=(90, 217, 147), mx=1000, th=7, fill=True):
    n = len(vals); m = max(2, int(1+(n-1)*u)); p = np.array([[x+w*i/(n-1), y+h-h*v/mx] for i, v in enumerate(vals[:m])], np.float32)
    if fill: o = f.F.copy(); cv2.fillPoly(o, [np.vstack([p, [[p[-1][0], y+h], [x, y+h]]]).astype(np.int32)], col); f.F = cv2.addWeighted(o, .28, f.F, .72, 0)
    cv2.polylines(f.F, [p.astype(np.int32)], False, col, th, cv2.LINE_AA); cv2.circle(f.F, tuple(int(v) for v in p[-1]), th+5, (255, 255, 255), -1, cv2.LINE_AA)
def breadline(f, rows, t0s, op=1.):
    """when the bread was gone on every day, against 6:32"""
    def g():
        x0, x1 = 430, 1640; X = lambda m: x0+(x1-x0)*(m-345)/(395-345); y0 = 250; f.img(panel(1560, 640, 34, '#12172e', 225), W/2, 235, op, .5, 0); xn = int(X(392)); cv2.line(f.F, (xn, 300), (xn, 820), (190, 130, 255), 6, cv2.LINE_AA); f.txt(xn, 275, '6:32 Nina', 38, 'fred', '#ff9dd0', op=op)
        for i, ((d, m, s), t) in enumerate(zip(rows, t0s)):
            u = seg(f.g, t, t+.5)
            if u <= 0: continue
            y = 335+i*(480/len(rows)); hh = int(480/len(rows)*.62); f.img(panel(max(20, int((X(m)-x0)*u)), hh, 12, '#e9a94a', 255), x0, y, 1, 0, 0); f.txt(x0-24, y+hh/2, f'Day {d}', 38, 'fred', '#ffffff', cx=1); u > .9 and f.txt(X(m)+16, y+hh/2, s, 40, 'fred', '#ffd45e', cx=0)
    f.late.append(g)
