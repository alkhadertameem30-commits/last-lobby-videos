"""All the pictures of the zombie town film, timed to the narration (seconds)."""
from play import *
from play import _blur
import art
SH = []
def at(t):
    def d(fn): SH.append((t, fn)); return fn
    return d
A, CR = (.5, .5), None
BK = (0, 0, 1.2); BKC = (-.4, -.7, .9)
def room(f, n, c=BK, w=17., c1=None, w1=None, **k): return f.bg(n, c, w, c1, w1, **k)
def day(f): return f.g
def jit(f, a=.02, w=30): return a*math.sin(f.g*w)
SAFE = [(-6.2, 3.2), (-3.0, 3.0), (1.2, 2.6), (2.6, 2.2), (3.9, 2.6), (5.2, 2.4), (.9, .9), (2.2, .6), (3.5, .9), (4.7, .7), (5.6, -.6), (1.4, -1.0), (2.8, -1.2), (4.2, -1.5), (.8, -2.6), (2.2, -2.8), (3.6, -3.0), (5.0, -2.9), (-3.2, -2.6), (-4.6, -2.9), (-2.6, -3.7), (.2, -3.9), (1.8, -4.0), (5.9, -4.0), (-6.0, -2.4)]
def folk(f, n, seed=0, clip='st', yaws=('S', 'C', "S'", 'W'), skip=(), **k):
    """people living in the bakery"""
    for i in range(n):
        if i in skip: continue
        x, y = SAFE[i % len(SAFE)]; w = f'c{(i*5+seed) % NC}'; cl = clip if isinstance(clip, str) else clip[i % len(clip)]; who(f, w, cl, yaws[(i*3+seed) % len(yaws)], x, y, **k)
def milo_bench(f, talk=False, clip='knead'): who(f, 'milo', clip, 'S', -4.9, .95, talk=talk, fps=7)
def queue(f, L, x0=.35, y0=-.9, dx=1.15, dy=-.13, yaw='W', **k):
    for i, w in enumerate(L): who(f, w, 'st', yaw, x0+i*dx, y0+i*dy, **k)
# ================================================================ opening
@at(0)
def o1(f): f.bg('town_ad', (4, 6), 128, (-6, 6), 92); street(f, 'c', 170, 3, 1.5); hud(f, 1, None, 1000, 0, eout(f.t/.5)); f.vig()
@at(2.9)
def o2(f):
    f.bg('bak_ad', (-19, 3), 40, (-24, 3.4), 27); P0 = [(-9, 5.2), (-15.5, -5.4), (-29, 5.5), (-12, 5.6), (-34, -5.3), (-26, 5.3)]; ps = [('c1', 'W', 1.3), ('c4', 'E', 1.2), ('c6', 'E', 1.1), ('c9', 'W', 1.25), ('c0', 'E', 1.3), ('gary', 'W', 1.0)]; q = []
    for (x, y), (w, yw, v) in zip(P0, ps): s = -1 if yw == 'W' else 1; X = x+s*v*f.t; walk(f, w, [(x, y), (x+s*40, y)], 0, v); q.append((X, y))
    k = min(5, int(f.t/.55)); X, Y = f.pt(q[k][0], q[k][1], .9); r = 78+10*math.sin(f.t*9); f.late.append(lambda: [cv2.ellipse(f.F, (int(X), int(Y)), (int(r), int(r)), f.t*140, a, a+58, (94, 212, 255), 9, cv2.LINE_AA) for a in (0, 90, 180, 270)]); hud(f, 1, None, 1000, 0); f.vig()
@at(7.0)
def o3(f): f.bg('nin_ad', (-39.6, 5.0, .6), 11, (-41.2, 5.0, .6), 9.6); walk(f, 'gary', [(-37.5, 5.3), (-60, 5.3)], 0, 1.5); X = -37.5-1.5*f.t; tag(f, X, 5.3, 2.2, 'GARY', 'mailman', .15, 0, -70); walk(f, 'c4', [(-47, -5), (-30, -5)], 0, 1.3); f.vig()
@at(9.0)
def o3b(f): soft(f, 'nin_ad', (-41, 5), 18, 14, .92); bust(f, 'gary_wave', .5, 1.02, fps=11); f.vig()
_ed = {}
@at(10.9)
def o4(f):
    f.bg('town_ad', (2, 6), 120, (0, 6), 104); u = seg(f.t, .9, 2.1); g = cv2.cvtColor(f.F, cv2.COLOR_BGR2GRAY); e = cv2.convertScaleAbs(cv2.Laplacian(cv2.GaussianBlur(g, (0, 0), 1.1), cv2.CV_16S, ksize=3), alpha=5.); b = cv2.merge([cv2.add(e, 92), cv2.add(cv2.convertScaleAbs(e, alpha=.9), 44), cv2.add(cv2.convertScaleAbs(e, alpha=.72), 22)]); x = int(W*1.15*u); m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.array([[0, 0], [x, 0], [x-160, H], [0, H]])], 255); f.F = np.where(m[..., None] > 0, f.F, b).astype(np.uint8); 0 < u < 1 and cv2.line(f.F, (x, 0), (x-160, H), (255, 230, 150), 8, cv2.LINE_AA)
@at(13.2)
def o5(f):
    f.bg('bak_ad', (-19.8, 5.6, .8), 17, (-19.8, 5.6, .8), 15.5); L = [('olsen', -25.5, 5.4, 'S', 'MRS. OLSEN', 'rye bread, sliced', .9), ('teacher', -19.6, 5.0, 'C', 'THE TEACHER', 'croissant', 1.8), ('pete', -14.2, 5.2, "S'", 'OFFICER PETE', 'bagel, extra butter', 2.7)]
    for w, x, y, yw, a, b, t0 in L: who(f, w, 'st', yw, x, y); tag(f, x, y, 2.0, a, b, t0, 0, -60)
    f.vig()
@at(17.5)
def o6(f):
    d = 1+99*ease(f.t/2.4); c = (d*1.0) % 6/6; f.bg('town_ad' if d < 34 else 'town_wd' if d < 86 else 'town_sd', (4, 6), 112, (4, 6), 106); street(f, 'c' if d < 4 else .97 if d < 80 else .2, 120, 5, 7.); k = .55+.45*(.5+.5*math.cos(d*.9)); f.tint(min(1.1, k+.2), k+.05, k); hud(f, int(d)); f.vig()
@at(20.0)
def o7(f):
    f.F = room_bg().copy(); f.pl = None; n = 1 if f.g < 21.9 else 2 if f.g < 22.3 else int(2+198*ease((f.g-22.3)/1.5)); im = art.towns(n)
    if n <= 2: V = json.load(open(HERE+'/runs200.json')); [f.img(art.tile(V[i] >= 990), W/2+(i-(n-1)/2)*72*4.6, H*.45, k=62*4.6/560*(back(seg(f.t, 0, .25, lin)) if n == 1 else back(seg(f.g, 21.9, 22.05, lin)) if i else 1)) for i in range(n)]
    else: f.img(im, W/2, H*.47, k=1.12)
    note(f, W/2, 935, '200 towns' if f.g < 24.2 else 'zombies won: 165 of 200', 74, '#ffffff' if f.g < 24.2 else '#b8f07a', 22.4-20 if f.g < 24.2 else 24.3-20); f.nocap = f.g > 22.3
@at(26.6)
def o8(f): f.F = room_bg().copy(); f.pl = None; im = art.towns(200); V = json.load(open(HERE+'/runs200.json')); i = 44; x, y = 10+(i % 20)*72+31, 10+(i//20)*72+31; z = lerp(1.12, 9, ein(f.u)); m = min(1, f.u*1.6); X, Y = W/2+(im.shape[1]/2-x)*z*m, H*.47+(im.shape[0]/2-y)*z*m; f.img(im, X, Y, k=z); z > 1.5 and f.img(art.tile(V[i] >= 990), X+(x-im.shape[1]/2)*z, Y+(y-im.shape[0]/2)*z, k=62*z/560)
@at(27.7)
def o9(f): room(f, 'bkn', (-3.4, .2, 1.1), 11, (-4.2, .4, 1.1), 8.6); milo_bench(f); tag(f, -4.9, .95, 2.35, 'MILO', 'never late. ever.', .9, 60, -40); f.vig()
@at(33.3)
def o10(f): soft(f, 'nrd', (0, 1.5, 1.5), 6.5, 12, .95); bust(f, 'ninap', .5, .98); note(f, 1460, 330, 'NINA', 130, '#ff9dbb', 1.0); f.vig()
@at(37.5)
def o11(f): f.F = room_bg().copy(); f.pl = None; f.img(art.code(False, True), W/2, H*.47, k=lerp(1.12, 1.24, ease(f.u))); f.g > 41.6 and f.tint(1.0, .92, .92)
@at(43.7)
def o12(f): f.bg('town_as', (4, 8), 118, (0, 8), 96); street(f, 'c', 90, 4, 1.1); f.tint(.86, .86, .9); k = 1+.02*f.t; note(f, W/2, 420, '100 DAYS', 260, '#ffffff', .5, st=16); note(f, W/2, 610, 'IN MAPLEWICK', 120, '#ffd45e', 1.1, st=12); f.vig(.5)
# ================================================================ rules
@at(49.3)
def r0(f): f.F = room_bg().copy(); f.pl = None; note(f, W/2, H*.46, '3 RULES', 250, '#ffd45e', .15, st=15); f.vig()
def rule(f, n, s, t0=0): f.late.append(lambda: (f.img(panel(330, 96, 26, '#ffcf3d', 255), 60, 48, 1, 0, 0), f.txt(225, 98, f'RULE {n}', 64, 'lucky', '#1b1f3a')))
@at(51.1)
def r1(f):
    f.bg('nin_ad', (-40.2, 4.6, .8), 11, (-40.2, 4.7, .8), 8.6); T0 = 54.5-51.1; z = f.t > T0+.35; walk(f, 'z1', [(-45.6, 4.6), (-40.9, 4.6)], .2, 1.35, rest=('st', "W'"))
    who(f, 'z5' if z else 'c5', 'st', 'W' if f.t < 3.0 or z else "S'", -39.4, 4.7); X, Y = f.pt(-39.4, 4.7, 1.0); note(f, X-20, Y-60, 'CHOMP!', 96, '#ff5a4a', T0, .5); puff(f, X, Y, T0+.25, 120); rule(f, 1, ''); f.g > 55.9 and tag(f, -39.4, 4.7, 2.0, 'BAD NEIGHBOR', None, 55.95-51.1, 60, -60); f.vig()
@at(57.7)
def r2(f):
    f.bg('bak_ad', (-19.5, 5.0, .6), 15, (-21, 5.0, .6), 14); r = f.t < 1.6; (walk(f, 'c0', [(-13, 5.3), (-25.0, 5.3)], 0, 7.5, 'run') if r else who(f, 'c0', 'st', 'C', -25.0, 5.3, i=2 if int(f.t*4) % 2 else 4, bob=abs(.09*math.sin(f.t*13)))); walk(f, 'z2', [(-12.2, 5.0), (-40, 5.0)], .5, 3.1); r or note(f, *f.pt(-25, 5.3, 2.7), 'puff... puff...', 50, '#ffffff', 1.7, f_='fred', st=6); rule(f, 2, ''); f.vig()
@at(61.6)
def r3(f):
    room(f, 'lab', (-2.6, 0, 1.0), 10.5, (-2.8, 0, 1.0), 9.4); f.g < 67.0 and who(f, 'june', 'flask', 'S', -3.3, -1.7); rule(f, 3, ''); f.g > 64.2 and tag(f, -3.3, -1.7, 2.1, 'DOC JUNE', 'the only one', 64.3-61.6, 120, -40)
    if f.g > 67.0: f.late.insert(0, lambda: f.tint(.42, .42, .42)); q = f.g-67.0; art.dots(f, q, int(h01(int(q*9), 3)*199) if q < 2.4 else 88, 1.15, .5, .45); note(f, W/2, 820, '1 in 200', 120, '#ff9dd0', 69.0-61.6)
    f.vig()
# ================================================================ day 1
@at(70.9)
def d1(f): f.bg('town_ak', (-6, 8), 120, (-10, 8), 104); daycard(f, 'DAY 1', None, .1); hud(f, 1, '4:00', 1000, 0); f.vig()
@at(72.0)
def d1a(f): f.bg('town_ak', (-10, 8), 104, (-20, 9), 44); f.spot(-20, 5, 2, lerp(16, 9.5, eout(min(1, f.u*1.5))), lerp(.75, .34, eout(min(1, f.u*2)))); hud(f, 1, '4:00', 1000, 0); f.vig(.5)
@at(75.6)
def d1b(f): room(f, 'bkn', (-2.5, .2, 1.2), 14, (-3.6, .3, 1.1), 10); milo_bench(f, clip='knead'); hud(f, 1, '4:05'); f.vig()
@at(80.4)
def d1c(f): room(f, 'bkn', (-2.6, 1.0, 1.3), 10.5, (-1.8, .6, 1.2), 11); walk(f, 'milo', [(-4.4, 1.0), (-2.5, 2.9)], .2, 1.5, rest=('loaf', 'S')); [note(f, *f.pt(-3.2+i*.95, 4.2, 3.5), s, 46, '#ffd45e', 1.1+i*.35, f_='fred', st=6) for i, s in enumerate(('5:46', '6:05', '6:32', '7:40'))]; hud(f, 1, '5:30'); f.vig()
@at(83.8)
def d1d(f):
    room(f, 'bkn', (.6, -.8, 1.0), 10.5, (.0, -.8, 1.0), 9.2); who(f, 'milo', 'loaf' if f.g > 86.2 else 'st', "W'", -2.45, -.7, talk=(86.0, 87.6)); walk(f, 'olsen', [(5.2, -2.2), (.35, -.9)], 0, 2.6, rest=('loaf' if f.g > 87.0 else 'st', 'W')); bigclock(f, 260, 260, '5:46', .5); f.vig()
@at(87.8)
def d1e(f):
    room(f, 'bkn', (1.6, -.8, 1.0), 11, (1.0, -.8, 1.0), 9.8); who(f, 'milo', 'st', "W'", -2.45, -.7); [walk(f, w, [(5.9+i*1.2, -2.3), (.45+i*1.25, -.9-i*.12)], .0, 2.9, rest=('st', 'W')) for i, w in enumerate(('mill1', 'mill2', 'mill3'))]; f.t > 2.6 and note(f, *f.pt(1.7, -1, 2.9), 'hungry!', 58, '#ffffff', 2.6, f_='fred', st=7); bigclock(f, 260, 260, '6:05', .3); f.vig()
@at(92.2)
def d1f(f):
    room(f, 'bkd', (1.4, -.9, 1.0), 11.5, (.8, -.8, 1.0), 9.6); who(f, 'milo', 'point' if f.g > 95.7 else 'st', "W'" if f.g < 95.7 else 'S', -2.45, -.7); queue(f, ['c1', 'c4', 'c8', 'c3'], 1.7); walk(f, 'mayor', [(6.1, -2.9), (3.2, -2.5), (.55, -1.7)], .6, 2.6, rest=('st' if f.g < 95.8 else 'sad', 'W')); bigclock(f, 260, 260, '7:40', .4); f.g > 94.6 and note(f, *f.pt(2.9, -1, 3.0), 'HEY!', 64, '#ff7a6a', 2.4, 1.4); f.vig()
@at(97.9)
def d1g(f): room(f, 'bkd', (1.55, 4.4, 2.2), 7.6, (1.55, 4.4, 2.75), 5.2); f.vig()
@at(101.0)
def d1h(f):
    room(f, 'bkd', (.2, -.6, .9), 9.2, (-.3, -.7, .9), 7.2); g = f.g > 105.4; who(f, 'milo', 'give' if g else 'st', "W'", -2.35, -.7); walk(f, 'nina', [(5.4, -2.2), (.25, -.85)], 0, 4.2, rest=('st', 'W')); bigclock(f, 260, 260, '6:32', 1.0, col='#ff9dd0', flash='#ff9dd0'); f.g > 103 and tag(f, .25, -.85, 1.5, 'NINA', 'age 6', 103.2-101, 110, -90, '#ff9dd0'); f.vig()
@at(106.7)
def d1i(f): room(f, 'bkd', (-.5, -.7, .9), 7.2, (-.6, -.7, .9), 6.6); who(f, 'milo', 'give', "W'", -2.35, -.7); who(f, 'nina', 'tell', "S'", .25, -.85); [note(f, 1420+dx, 330+i*105, s, 64, c, .3+i*.5, f_='fred', st=8) for i, (s, dx, c) in enumerate((('a crayon', 0, '#ffb0c8'), ('a shell', 60, '#bfe3ff'), ('half a cookie', 20, '#ffd45e')))]; f.vig()
@at(109.1)
def d1j(f): thing(f, 'btnm', ('bkd', (-2, 2, 1.4), 8, 14, .9)); f.vig()
@at(111.5)
def d1k(f): soft(f, 'bkd', (-2, 2, 1.4), 8, 14, .95); bust(f, 'milo_btn', .5, 1., talk=True); f.vig()
@at(114.4)
def d1l(f): f.bg('gar_an', (50, -55), 31, (49, -55.5), 22); tag(f, 48.4, -60.8, 5.4, "GARY'S HOUSE", None, 1.2, 60, -90); hud(f, 1, '1:00'); f.vig(.5)
@at(119.4)
def d1m(f):
    f.bg('dock_an', (84.5, -21.5), 19, (85.5, -21.8), 15); who(f, 'gary', 'st', 'S', 86.6, -21.7, i=1 if f.t < .4 else 4 if f.t > 1.2 else 0, bob=.35*max(0, math.sin((f.t-1.2)*9)) if 1.2 < f.t < 1.55 else 0); X, Y = f.pt(88.9, -23.6, -.8); u = seg(f.t, .3, .8)
    f.late.append(lambda: [cv2.circle(f.F, (int(X+q*26), int(Y-u*14)), int(k*u)+1, c, -1, cv2.LINE_AA) for q in (-1, 1) for k, c in ((13, (120, 255, 190)), (5, (20, 40, 20)))] if .3 < f.t else None); x, y = f.pt(86.6, -21.7, .5); note(f, x, y-30, 'CHOMP!', 100, '#ff5a4a', 1.2, 1.2); f.tint(1.05, 1, .95); f.vig(.5)
@at(122.1)
def d1n(f):
    room(f, 'grn', (-.3, .3, 1.0), 10.5, (-.4, .4, 1.0), 7.6); t0 = 124.7-122.1; z = f.t > t0+.2; f.put('garyz' if z else 'gary', 'st', 'S', -.1, .1, 0, face(f, 'garyz'), bob=0, tint=(1, 1, 1)); x, y = f.pt(-.1, .1, 1.0); puff(f, x, y, t0, 150); bigclock(f, 1640, 250, '4:51', .4, col='#ff6a5a', flash='#ff6a5a'); f.vig(.5)
@at(125.9)
def d1o(f): soft(f, 'grn', (.8, 1.5, 1.3), 7, 14, .9); bust(f, 'garyz', .5, 1., i=1 if f.t > 1.9 and f.t < 2.05 else 0); f.vig(.5)
@at(128.5)
def d1p(f):
    f.bg('nin_ad', (-35.5, 4.8, .5), 14, (-43.0, 4.8, .5), 12.5, e=lin); walk(f, 'garyz', [(-32.5, 5.3), (-60, 5.3)], 0, 1.35); walk(f, 'c1', [(-50, 2.6), (-28, 2.6)], 0, 1.9); walk(f, 'c8', [(-28, 1.4), (-60, 1.4)], .8, 2.1); f.t > 5.4 and note(f, *f.pt(-32.5-1.35*f.t, 5.3, 2.7), 'a little slower...', 46, '#ffffff', 5.5, 1.5, f_='fred', st=6); f.t > 7.0 and note(f, *f.pt(-32.5-1.35*f.t, 5.3, 2.7), 'a little greener...', 46, '#b8f07a', 7.05, f_='fred', st=6); hud(f, 1, '8:10', 999, 1); f.vig()
@at(136.9)
def d1q(f): f.bg('bak_ad', (-26.5, 5.2, .5), 14, (-27.5, 5.2, .5), 13); walk(f, 'garyz', [(-22.5, 5.2), (-60, 5.2)], 0, 1.35); walk(f, 'c6', [(-33, 5.9), (-10, 5.9)], 0, 1.7); walk(f, 'c9', [(-36, 4.7), (-10, 4.7)], 0, 1.7); note(f, *f.pt(-33+1.7*f.t, 5.9, 2.7), 'Morning, Gary!', 46, '#ffffff', .3, f_='fred', st=6); hud(f, 1, '8:15', 999, 1); f.vig()
def inwin(f, w, clip, yaw, x, y, z, q, **k):
    """somebody in a window: only drawn inside the four corners q"""
    f.flush(); o = f.F.copy(); pl, f.pl = f.pl, None; ni, f.night = f.night, False; f.put(w, clip, yaw, x, y, z, k.pop('i', 0), sh=0, **k); f.flush(); f.pl = pl; f.night = ni; p = np.array([f.pt(*a) for a in q], np.float32); m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [p.astype(np.int32)], 255, cv2.LINE_AA); m3 = cv2.merge([m]*3); f.F = cv2.add(cv2.multiply(f.F, m3, scale=1/255.), cv2.multiply(o, 255-m3, scale=1/255.))
NW = lambda x: [(x-.45, 7.5, 3.70), (x+.45, 7.5, 3.70), (x+.45, 7.5, 4.80), (x-.45, 7.5, 4.80)]
@at(138.9)
def d1r(f): f.bg('nin_ad', (-40.4, 6.0, 2), 11, (-39.0, 7.4, 3.9), 5.6, e=lambda x: ease(x*1.6)); walk(f, 'garyz', [(-37.5, 5.3), (-60, 5.3)], 0, 1.2); inwin(f, 'ninap', 'scare', 'C', -38.84, 7.6, 3.35, NW(-38.84), i=face(f, 'ninap')); f.vig()
@at(143.5)
def d1s(f): room(f, 'nrd', (0, .8, 1.1), 8.6, (.1, 1.0, 1.1), 7.2); who(f, 'ninap', 'scare', 'S', -.5, 1.7, talk=(143.4, 146.0)); who(f, 'mom', 'st', 'W', 1.15, .7, talk=(146.0, 148.0)); f.vig()
@at(148.0)
def d1t(f): soft(f, 'nrd', (0, 1.5, 1.5), 6.5, 12, .95); bust(f, 'ninap_wave', .5, .98, fps=11); f.vig()
@at(149.7)
def d1u(f): f.bg('nin_ad', (-43.2, 5.2, .7), 9, (-46.4, 5.2, .7), 8.4, e=lin); walk(f, 'garyz', [(-42.0, 5.3), (-60, 5.3)], 0, 1.25); f.t > 2.0 and note(f, *f.pt(-42-1.25*f.t, 5.3, 2.8), '...', 90, '#ffffff', 2.0, f_='fred', st=8); f.vig()
@at(153.8)
def d1v(f): soft(f, 'sch_ad', (-31, 44), 26, 14, .95); bust(f, 'teacher', .66, .98); bust(f, 'nina_tell', .27, .80, talk=False); f.vig()
@at(155.1)
def d1w(f): soft(f, 'bak_ad', (-12, 3), 22, 14, .95); bust(f, 'pete', .66, .98, i=3 if int(f.t*6) % 2 else 0); bust(f, 'nina_tell', .27, .80); f.vig()
def klass(f, laugh=True, oscar=True):
    K = ['kid1', 'kid2', 'kid3', 'kid4']; i = 0
    for r, y in enumerate((.72, -.70, -2.12)):
        for c in range(5):
            x = -4.2+c*1.75; w = 'oscar' if (r, c) == (1, 2) and oscar else K[(r*2+c) % 4]; who(f, w, 'laugh' if laugh else 'st', ('S', "S'", 'C')[(r+c) % 3], x, y-.05, bob=.10*abs(math.sin(f.g*9+i)) if laugh else 0); i += 1
@at(156.3)
def d1x(f): room(f, 'klas', (-.6, .8, 1.2), 11.5, (-1.0, 1.2, 1.3), 9.6); who(f, 'nina', 'tell', 'S', -2.2, 2.75, talk=(158.0, 160.2)); who(f, 'teacher', 'st', "S'", .9, 2.9); klass(f, f.g > 160.0); f.g > 158.1 and f.late.append(lambda: None) or (f.g > 158.1 and bubble(f, *f.pt(-2.2, 2.75, 1.75), 'The mailman is a ZOMBIE!', 158.1-156.3, side=1)); f.vig()
@at(160.1)
def d1y(f): soft(f, 'klas', (1, 0, 1), 9, 14, .95); bust(f, 'kid1', .24, .92, fps=12); bust(f, 'teacher', .5, .92, i=3 if int(f.t*8) % 2 else 0); bust(f, 'kid3', .77, .92, fps=11); [note(f, x, y, 'HA!', 90, '#ffd45e', t) for x, y, t in ((330, 220, .1), (980, 160, .4), (1560, 230, .7))]; f.vig()
@at(161.8)
def d1z(f): soft(f, 'klas', (1, 0, 1), 9, 14, .95); bust(f, 'oscar_laugh', .5, 1.02, fps=13); [note(f, x, y, 'HA HA!', 110, '#ffd45e', t) for x, y, t in ((420, 300, .1), (1500, 260, .5), (430, 700, .9))]; tag(f, 0, 0, 0, '', None, 99); note(f, 1500, 900, 'OSCAR', 100, '#ffffff', .8); f.vig()
@at(164.4)
def d1A(f): f.bg('town_an', (4, 4), 118, (30, -22), 78); hud(f, 1, '23:59', 999, 1); f.vig(.5)
FAM = [('fam1', -.9), ('fam5', .25), ('fam2', 1.35), ('fam3', 2.35), ('fam4', 3.25)]
def family(f, clip, icons=None, talk=False):
    for i, (w, x) in enumerate(FAM): who(f, w, clip, 'S' if i < 3 else 'C', x, -.9-.12*i, talk=talk)
    if icons is not None:
        for i, (w, x) in enumerate(FAM):
            t = f.t-icons-i*.16; t > 0 and f.late.append(lambda x=x, i=i, t=t, w=w: f.img(icn('bite', 74), *f.pt(x, -.9-.12*i, 3.1*SZ[w]+.45), k=back(min(1, t/.25))))
@at(169.1)
def d1B(f): room(f, 'grn', (.6, -.3, .9), 10.4, (.9, -.5, .9), 8.0); family(f, 'st', 174.9-169.1); tag(f, 1.3, 2.6, 3.0, "GARY'S HOUSE", None, 173.7-169.1, 0, -20); hud(f, 1, '23:59', 999, 1); f.vig(.5)
@at(179.6)
def d1C(f): room(f, 'grn', (1.1, -.6, .9), 7.8, (1.1, -.6, .9), 7.2); s = f.g > 182.0; family(f, 'smile2' if f.g > 183.6 else 'scare' if s else 'st'); [note(f, *f.pt(x, -.9, 2.75), "I'm fine.", 46, '#ffffff', 183.5-179.6+i*.18, f_='fred', st=6) for i, (w, x) in enumerate(FAM) if i % 2 == 0]; f.vig(.5)
@at(185.0)
def d1D(f): f.bg('gar_an', (48.6, -56), 24, (48.4, -57), 15); u = f.t/f.d; [note(f, *f.pt(47+i*1.2, -61, 5+(f.t*.5+i*.4) % 1.6), 'z', 60+i*14, '#bfd4ff', .3+i*.3, f_='fred', st=5) for i in range(4)]; f.tint(1, .95, .9); hud(f, 1, '23:59', 999, 1); f.vig(.6)
# ================================================================ days 2 and 3
@at(189.0)
def e2(f): f.bg('town_ad', (0, 4), 96, (-4, 4), 84); street(f, 'c', 130, 11, 1.2); street(f, 'z', 20, 12, .8, sc=1.25); daycard(f, 'DAY 2', '20 zombies', .05); hud(f, 2, None, 980, 20); f.vig()
SQ = (14, 17.5)
def fest(f, z=0., n=250, seed=4, **k):
    sk = [(13.5, 15.5, 4.4), (24.6, 25, 3.2)]; mob(f, z if z else 'c', n, (.6, 7.4, 28.2, 25.6), seed, 'st', ('S', 'C', "S'", 'W', 'N'), skip=sk, **k)
@at(191.4)
def e3(f): f.bg('sq_fe', (14, 19), 46, (14, 18.5), 34); fest(f, clip_=None) if 0 else fest(f); daycard(f, 'DAY 3', 'the Pie Festival', .05, 2.2, '#ffcf3d'); hud(f, 3, '11:30', 713, 287, 0); f.vig()
def split(f, a, b, ta, tb, ba=('lab', (-2.6, 1, 1.2), 9), bb=('hal_sd', (13, 45), 22)):
    soft(f, *bb, 14, .95); R = f.F.copy(); bust(f, b, .75, .92, talk=tb); f.flush(); R = f.F; soft(f, *ba, 14, .95); bust(f, a, .25, .92, talk=ta); f.flush(); f.F = np.ascontiguousarray(f.F); f.F[:, W//2:] = R[:, W//2:]; cv2.line(f.F, (W//2, 0), (W//2, H), (255, 255, 255), 12)
@at(194.0)
def e4(f): split(f, 'june_phone', 'mayor_phone', (198.8, 202.3), (203.2, 206.8)); note(f, W/2, 110, '6:00 AM', 84, '#ffd45e', 1.6); f.vig()
@at(206.7)
def e5(f): f.bg('sq_fe', (13, 17), 30, (12, 18), 25); fest(f); f.g > 210.7 and [note(f, W*.5+(i-5)*140, 860, ('apple', 'plum', 'pear', 'nut', 'fig', 'lemon', 'peach', 'cherry', 'berry', 'honey', 'mystery')[i], 40, '#ffd45e', 210.9-206.7+i*.13, f_='fred', st=6) for i in range(11)]; hud(f, 3, '11:30'); f.vig()
@at(212.6)
def e6(f):
    f.bg('sq_fe', (14, 13), 25, (14, 13), 19.5); x = f.g > 216.5; sk = [(13.5, 15.5, 4.4), (24.6, 25, 3.2)]; mob(f, 'c', 270, (.6, 6.6, 28.2, 25.6), 4, 'st', ('S', 'C', "S'", 'W'), skip=sk)
    if x:
        f.tint(.62, .50, .50); R = random.Random(4); m = int(math.sqrt(270*27.6/19)); r = math.ceil(270/m); j = 0
        for a in range(r):
            for b in range(m):
                if j >= 270: break
                X = .6+27.6*(b+.5+R.uniform(-.36, .36))/m; Y = 6.6+19*(a+.5+R.uniform(-.36, .36))/r; R.randrange(NC); R.choice((1, 2, 3, 4)); q = R.random(); j += 1
                if any((X-p)**2+(Y-s)**2 < d*d for p, s, d in sk): continue
                if q < .58: t = f.g-216.5-q*1.1; t > 0 and f.late.append(lambda X=X, Y=Y, t=t: f.img(icn('bite', 40), *f.pt(X, Y, 2.35), k=back(min(1, t/.2))))
        note(f, W/2, 200, '290 bites', 130, '#ff7a6a', 216.8-212.6)
    hud(f, 3, '11:30'); f.vig()
@at(219.7)
def e7(f):
    f.bg('sq_fe', (14, 17), 30, (14, 17), 34); fest(f); R = np.random.RandomState(int(f.g*30)); f.flush()
    for _ in range(7): y = R.randint(0, H-60); h = R.randint(8, 50); f.F[y:y+h] = np.roll(f.F[y:y+h], R.randint(-90, 90), 1)
    f.tint(1.05, .85, .85); note(f, W/2, 470, '◀◀', 200, '#ffffff', .1, f_='pop', st=10) if 0 else None; rew(f); m = 690-int(93*ease(f.t/4.6)); bigclock(f, W/2, 720, f'{m//60}:{m%60:02d}', .2, 150); f.vig(.5)
def rew(f):
    def g():
        for k in (0, 1): X = W/2-10+k*110-55; cv2.fillPoly(f.F, [np.array([[X+50, 380], [X+50, 560], [X-60, 470]], np.int32)], (255, 255, 255), cv2.LINE_AA)
    f.late.append(g)
SHOP = [('c0', .5, -.7), ('c3', 1.6, -.4), ('c7', 2.7, -.9), ('c5', 3.9, -.5), ('c9', 1.0, -1.9), ('c2', 2.3, -2.1), ('c10', 3.4, -2.3), ('c6', 4.8, -1.5), ('c1', 1.7, .8), ('c8', 3.0, .9), ('c4', .9, 1.9), ('c11', 4.4, .8), ('mill2', 2.2, 2.2), ('c0', 3.7, 2.3), ('c5', .4, -3.0), ('c3', 5.6, .2)]
@at(225.2)
def e8(f): room(f, 'bkd', (1.4, -.6, 1.0), 13, (1.8, -.9, .9), 10); who(f, 'milo', 'st', "W'", -2.45, -.7); [who(f, w, 'st', ('W', "S'", 'S')[i % 3], x+.05*math.sin(f.g*3+i), y) for i, (w, x, y) in enumerate(SHOP)]; walk(f, 'nina', [(6.2, -2.4), (4.6, -3.1), (2.9, -3.3)], .2, 3.0, rest=('tell', "S'")); bigclock(f, 260, 260, '9:57', .3); hud(f, 3, None, op=0); f.vig()
@at(232.9)
def e9(f): room(f, 'bkd', (2.3, -2.3, .8), 7.6, (2.3, -2.6, .7), 5.8); j = .10*math.sin(f.g*7); [who(f, w, 'st', ('W', "S'", 'S')[i % 3], x+.07*math.sin(f.g*5+i), y) for i, (w, x, y) in enumerate(SHOP)]; who(f, 'nina', 'sad' if f.t > 1 else 'st', 'C', 2.45+j, -3.05); f.vig(.5)
@at(237.5)
def e10(f): room(f, 'bkd', (2.4, -2.7, .7), 5.4, (2.4, -2.8, .6), 4.8); [who(f, w, 'st', ('W', "S'", 'S')[i % 3], x, y) for i, (w, x, y) in enumerate(SHOP)]; who(f, 'nina', 'arm', 'C', 2.45, -3.05); f.tint(.72, .66, .80); x, y = f.pt(2.45, -3.05, .9); note(f, x+60, y-90, 'CHOMP', 150, '#ff5a4a', .35); f.vig(.7)
@at(239.4)
def e11(f): soft(f, 'bkd', (3, 0, 1), 8, 16, .75); bust(f, 'nina_arm', .5, 1.); f.vig(.5)
@at(242.9)
def e12(f): soft(f, 'bkd', (3, 0, 1), 8, 16, .70); bust(f, 'nina_sleeve', .5, 1.); f.vig(.5)
@at(245.6)
def e13(f): f.bg('nin_ad', (-37, 5.2, .5), 11, (-40.5, 5.6, .5), 9); walk(f, 'nina', [(-33.5, 5.4), (-41.9, 5.4), (-41.9, 6.9)], 0, 1.5, clip='sad' if 0 else 'walk', rest=None, cyc=1.0); f.tint(1.0, .92, .88); f.vig(.55)
@at(250.7)
def e14(f):
    f.bg('sq_fs', (14, 18), 40, (14, 17), 30); mob(f, .20, 230, (.6, 7.4, 28.2, 25.6), 9, 'run', ('S', 'N', 'E', 'W'), skip=[(13.5, 15.5, 4.4), (24.6, 25, 3.2)]) if f.t > 1.2 else fest(f, .12); a = .5+.5*math.sin(f.t*9); f.tint(.72, .72, 1.0+.45*a); bigclock(f, W/2, 190, '15:20', .1, 130, '#ffffff', flash='#ff4a3a'); hud(f, 3, None, 939, 61); f.vig(.5)
@at(255.5)
def e15(f):
    f.bg('sq_fs', (13, 11), 17, (13, 11), 15); L = [('c1', 6, 8.6), ('c4', 8.4, 9.6), ('c7', 10.7, 8.4), ('c9', 13, 9.4), ('c2', 15.4, 8.5), ('c6', 17.8, 9.4), ('c0', 20, 8.6)]
    for i, (w, x, y) in enumerate(L): t0 = .15+i*.14; z = f.t > t0+.12; who(f, ('z' if z else 'c')+w[1:], 'st', 'S', x, y); puff(f, *f.pt(x, y, 1), t0, 70)
    f.tint(.8, .8, 1.2); f.vig(.5)
@at(256.8)
def e16(f): room(f, 'grn', (1.1, -.6, .9), 8, (1.1, -.6, .9), 7.4); [(who(f, w if f.t < .35+i*.1 else f'z{(i*3+1) % 12}', 'st', 'S', x, -.9-.12*i), puff(f, *f.pt(x, -.9, 1), .3+i*.1, 90)) for i, (w, x) in enumerate(FAM)]; f.vig(.5)
@at(257.8)
def e17(f): room(f, 'klas', (-.2, 2.4, 1.3), 7.2, (-.2, 2.4, 1.3), 6.4); z = f.t > 1.35; who(f, 'teacherz' if z else 'teacher', 'st', 'S', -.2, 2.7, talk=not z); bubble(f, *f.pt(-.2, 2.7, 2.35), 'And two plus two is...' if f.t < 1.3 else 'braaains', .1, side=1); puff(f, *f.pt(-.2, 2.7, 1), 1.25, 120); f.vig()
@at(260.2)
def e18(f):
    f.bg('bak_ad', (-12, 3.6, .5), 19, (-13.5, 3.6, .5), 17); X = 1.5-8.6*min(f.t, 1.6); mob(f, 'z', 17, (-22, .8, -14.6, 6.0), 6, 'walk', ('E', 'E', 'S')); f.t < 1.6 and f.put('pete', 'ride', 'W', X, 3.4, 0, int(f.t*14) % 6); f.tint(.85, .85, 1.12)
    if f.t >= 1.5: x, y = f.pt(-13.2, 3.4, 1); [puff(f, x+60*math.sin(i*2.4+f.t*3), y+30*math.cos(i*1.9), 1.5+i*.22, 150, (190, 205, 215), 1.0) for i in range(8)]; f.t < 3.1 and note(f, x, y-60, ('BONK!', 'OW!', 'POW!')[int(f.t*2.5) % 3], 100, '#ffd45e', 1.6)
    if f.t > 3.0: f.put('petez', 'ride', 'E', -13.2+4.4*(f.t-3.0), 3.4, 0, int(f.t*7) % 6)
    f.vig(.5)
@at(264.6)
def e19(f): a = f.g < 267.8; f.bg('town_an' if a else 'town_bk', (6, 4), 124, (6, 4), 112); street(f, 'z', 170 if a else 460, 21, .9, sc=1.35); hud(f, 3 if a else 4, '23:59', lerp(900, 713, ease(f.t/1.6)) if a else lerp(713, 186, ease((f.g-268)/1.6)), lerp(100, 287, ease(f.t/1.6)) if a else lerp(287, 814, ease((f.g-268)/1.6))); f.vig(.5)
@at(270.5)
def e20(f):
    room(f, 'hrn', (0, .2, 1.2), 11.5, (0, .1, 1.2), 9.4); z = f.g > 275.1; eat = f.g > 272.8; who(f, 'mayorz' if z else 'mayor', 'pie' if z else 'eat' if eat else 'pie', 'S', .2, -.6, talk=False if z else eat and (272, 275)); z and puff(f, *f.pt(.2, -.6, 1), 275.05-270.5, 140); bigclock(f, 1660, 250, '19:00' if z else '12:00', .3); f.vig()
@at(276.6)
def e21(f): f.bg('bri_as', (90, 0), 30, (94, .4), 20); mob(f, 'z', 9, (82, -3, 90, 3), 3, 'walk', ('E', 'W', 'S')); f.g > 279.7 and note(f, *f.pt(97.5, .6, 4.6), 'NO WAY OUT', 90, '#ff7a6a', 280-276.6); f.vig(.5)
@at(286.6)
def e22(f):
    d = 4 if f.g < 289.7 else 7 if f.g < 291.9 else 10; f.bg('town_bd' if d < 10 else 'town_bk', (6, 4), 122, (6, 4), 106); (sim(f, 3, 662, 2.4, sc=1.35) if d == 4 else street(f, 'z', 420, 22, .9, sc=1.35)); k = {4: 1., 7: .8, 10: 1.}[d]; f.tint(k, k*.97, k*.95); p = DAYS[d][0]; daycard(f, f'DAY {d}', None, {4: 0, 7: 3.1, 10: 5.3}[d], 1.0) if 0 else None; bigclock(f, W/2, 200, f'DAY {d}', {4: .05, 7: 3.12, 10: 5.32}[d], 110, '#ffffff'); hud(f, d, None, p, 1000-p); f.vig(.5)
# ================================================================ day 10
@at(293.6)
def g1(f): f.bg('town_bk', (6, 4), 112, (4, 5), 96); street(f, 'z', 430, 22, .7, sc=1.35); note(f, W/2, 420, '27', 320, '#7fd0ff', .1, 2.4, st=16); note(f, W/2, 420, '973', 320, '#b8f07a', 2.7, st=16); hud(f, 10, None, 27, 973); f.vig(.55)
@at(298.8)
def g2(f):
    f.bg('town_bd', (4, 5), 92, (4, 5), 86); street(f, 'z', 430, 22, .7, sc=1.35); f.flush(); a = f.t*1.25; X, Y = W*(.5+.33*math.sin(a*1.3)), H*(.5+.27*math.sin(a*2.1+.6)); m = np.zeros((H//4, W//4), np.float32); cv2.circle(m, (int(X/4), int(Y/4)), 58, 1, -1, cv2.LINE_AA); m = cv2.resize(cv2.GaussianBlur(m, (0, 0), 3), (W, H))[..., None]; f.F = (f.F*(.16+.94*m)).clip(0, 255).astype(np.uint8); f.late.append(lambda: (cv2.circle(f.F, (int(X), int(Y)), 236, (230, 240, 255), 14, cv2.LINE_AA), cv2.line(f.F, (int(X+170), int(Y+170)), (int(X+290), int(Y+290)), (90, 120, 170), 34, cv2.LINE_AA))); hud(f, 10, None, 27, 973)
@at(303.8)
def g3(f): room(f, 'lab', (-1.8, 0, 1.0), 12, (-2.6, .2, 1.0), 9.4); walk(f, 'june', [(-5.2, -1.9), (-3.3, -1.7)], .4, 1.1, rest=('st', 'S')); who(f, 'kevin', 'st', 'W', 1.35, 1.35); tag(f, -3.3, -1.7, 2.1, 'DOC JUNE', 'the night doctor', 1.6, 60, -60); hud(f, 10); f.vig()
@at(311.6)
def g4(f): room(f, 'lab', (.6, .6, 1.3), 9, (1.0, .8, 1.5), 7.2); who(f, 'june', 'think', "W'", -2.0, -.6); who(f, 'kevin', 'st', 'W' if f.g < 315 else 'S', 1.35, 1.35); tag(f, 1.35, 1.35, 2.5, 'KEVIN', 'night guard (still)', 314-311.6, 60, -40); f.vig()
@at(318.6)
def g5(f): soft(f, 'lab', (3, 1, 1.2), 8, 14, .85); bust(f, 'kevin', .5, 1.); note(f, 1500, 260, 'REMEMBER\nKEVIN', 88, '#ffd45e', .15); f.vig(.5)
BELL = (0, 1.0, 4.25)
def bell(f, a=0.): f.put('bell', 'swing', 'C', *BELL, i=int(round(4+4*a)), sh=0, tint=(1.05, 1.05, 1.05) if f.pl.name in ('twd', 'tww', 'twwx') else (.62, .52, .5), dz=0)
def tower(f, n, c=(0, .4, 1.6), w=9.5, c1=None, w1=None, a=0., bgn='town_bk'):
    room(f, n, c, w, c1, w1)
    q = Frame(f.g, f.t, f.d); p = f.pl; ax, k, ay, _ = p.mat(f.cx, f.cy, f.s); l = 0; al = cv2.warpAffine(p.al[0], np.array([[k, 0, ax], [0, k, ay]]), (W, H), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP); b = _blur.get_(('tw', bgn), lambda: _twbg(bgn)); m = cv2.merge([al]*3); f.F = np.ascontiguousarray(cv2.add(cv2.multiply(f.F, m, scale=1/255.), cv2.multiply(b, 255-m, scale=1/255.))); bell(f, a)
def _twbg(n): q = Frame(0, 0, 1); q.bg(n, (2, 0), 105); a = cv2.GaussianBlur(cv2.resize(q.F, (W//4, H//4), interpolation=cv2.INTER_AREA), (0, 0), 2.2); return cv2.resize(cv2.convertScaleAbs(a, alpha=.8), (W, H), interpolation=cv2.INTER_LINEAR)
@at(319.7)
def g6(f): tower(f, 'twn', w=11, c1=(0, .6, 1.4), w1=8.4); who(f, 'walter', 'st', 'S', -.5, .2); tag(f, -.5, .2, 1.95, 'WALTER', '81 years old', 1.9, -70, -50); f.g > 327.6 and tag(f, 1.6, 2.4, 2.7, '34 CANS OF BEANS', None, 327.7-319.7, 60, -30); hud(f, 10); f.vig(.45)
@at(329.5)
def g7(f): f.bg('bak_bk', (-18, 5), 40, (-20, 6.5), 24); mob(f, 'z', 34, (-36, -5.5, -4, 4.0), 5, 'walk', ('E', 'W', 'S', 'N')); hud(f, 10, None, 27, 973); f.vig(.5)
@at(336.3)
def g8(f): room(f, 'bka', (.6, -.2, 1.1), 16.5, (.9, -.1, 1.1), 14); folk(f, 23); milo_bench(f, clip='st'); who(f, 'oscar', 'sad', 'S', -.1, .6); hud(f, 10); f.vig()
@at(340.2)
def g9(f): room(f, 'bka', (-3.4, .2, 1.1), 10.5, (-4.0, .4, 1.1), 8.4); milo_bench(f); [who(f, w, 'st', y, x, z, i=1) for w, y, x, z in (('c3', "S'", .6, -2.4), ('c8', 'S', .8, .9))]; bigclock(f, 1640, 250, '4:00', .5); hud(f, 11); f.vig(.45)
@at(346.7)
def g10(f):
    k = f.g-349.9; w = 5*math.exp(-k*7)*math.sin(k*60) if k > 0 else 0; window(f, [('wall_b', 0), ('cur_l', 0, w*.6, 0), ('cur_r', 0, w*.6, 0)], 1.0, 1.10, cur=0); f.tint(.80, .82, .88)
    if k > 0: X, Y = 880, 660; note(f, X, Y, 'knock.', 80, '#ffffff', 349.95-346.7, 1.3, f_='fred', st=8, rise=True)
    f.vig(.6)
@at(352.2)
def g11(f): soft(f, 'bka', (-3, 1, 1.2), 9, 14, .72); bust(f, 'milo_stern', .5, 1., talk=(356.6, 357.9)); f.vig(.55)
@at(357.8)
def g12(f): room(f, 'bka', (1.4, 0, 1.1), 14.5, (2.0, .2, 1.1), 12); folk(f, 23, yaws=('S', "S'", 'C'), clip='st'); milo_bench(f, clip='sad'); f.tint(.86, .86, .92); f.vig(.6)
@at(359.0)
def g13(f): soft(f, 'bka', (-3, 1, 1.2), 9, 14, .66); bust(f, 'milo_sad', .5, 1.); f.vig(.6)
@at(361.3)
def g14(f): room(f, 'bka', (.8, -.4, 1.0), 13.5, (.8, -.5, 1.0), 12); folk(f, 23); milo_bench(f, clip='loaf'); f.g > 361.6 and note(f, *f.pt(-4.9, .95, 2.9), 'bread!', 54, '#ffd45e', .4, 1.5, f_='fred', st=7); f.g > 363.6 and [note(f, *f.pt(SAFE[i][0], SAFE[i][1], 2.6), 'bread again?', 40, '#ffffff', 2.5+j*.35, f_='fred', st=6) for j, i in enumerate((11, 3, 15))]; hud(f, 11); f.vig()
@at(365.8)
def g15(f):
    f.bg('town_bd', (-3, -8), 82, (-3, -9), 70); street(f, 'z', 430, 23, .7, sc=1.3); PT = [(-23, 5.5), (-23, 1.5), (-8, 1.5), (-8, -33), (12, -33)]; u = seg(f.t, 1.2, 4.4); n = int(200*u); L = [math.dist(a, b) for a, b in zip(PT, PT[1:])]; tot = sum(L); f.flush()
    for i in range(0, max(1, int(80*u))):
        d = tot*i/80
        for (a, b), l in zip(zip(PT, PT[1:]), L):
            if d <= l: q = d/l; X, Y = f.pt(a[0]+(b[0]-a[0])*q, a[1]+(b[1]-a[1])*q, .2); cv2.circle(f.F, (int(X), int(Y)), 7, (94, 212, 255), -1, cv2.LINE_AA); break
            d -= l
    tag(f, -21, 8, 8, 'BAKERY', None, .3, -60, -40); tag(f, 13, -28, 5, 'MARKET', None, .8, 60, -50); f.t > 1.2 and note(f, W/2, 880, f'{n} steps', 80, '#ffd45e', 1.2); f.nocap = False; hud(f, 12, None, 27, 973); f.vig()
@at(373.3)
def g16(f): f.bg('mar_bd', (12, -33), 22, (12, -33.5), 17); mob(f, 'z', 10, (3, -37, 25, -32), 8, 'walk', ('E', 'W', 'S')); f.tint(.92, .88, .86); daycard(f, 'DAY 12', None, .1, 2.6); hud(f, 12, None, lerp(27, 26, float(f.g > 375.4)), 973+(f.g > 375.4)); f.vig(.55)
@at(376.5)
def g17(f): tower(f, 'twd', w=9, c1=(-.2, .4, 1.4), w1=7.6, bgn='town_bd'); who(f, 'walter', 'think', 'S', -.5, .1); f.g > 381 and note(f, *f.pt(-.4, .1, 3.0), 'They LOVE noise!', 64, '#ffd45e', 381.1-376.5, f_='fred', st=8); f.vig()
def ring(f, t0): t = f.t-t0; return math.sin(t*4.2)*min(1, t*1.5) if t > 0 else 0.
def rope_(f, x, y, k=0.):
    def g(): a = f.pt(BELL[0]-.15, BELL[1], BELL[2]-.05); b = f.pt(x, y, 1.75-.45*k); cv2.line(f.F, (int(a[0]), int(a[1])), (int(b[0]), int(b[1])), (120, 170, 205), max(3, int(.045*f.s)), cv2.LINE_AA)
    f.late.append(g)
@at(382.6)
def g18(f): a = ring(f, 1.0); tower(f, 'twd', (0, .6, 2.35), 9.8, (0, .6, 2.35), 9.2, a=a, bgn='town_bd'); who(f, 'walter', 'rope', 'S', -.55, .25, i=int((f.t*4.2/(2*math.pi))*8) % 8 if f.t > 1.0 else 0); rope_(f, -.62, .1, abs(a)); f.t > 1.3 and [note(f, 960+q*420, 300+60*math.sin(f.t*5+q), 'DONG!', 110, '#ffd45e', 1.3+i*.7, .8) for i, q in enumerate((1, -1, 1))]; f.vig()
@at(386.1)
def g19(f): f.bg('town_bd', (8, 6), 84, (12, 14), 58); street(f, 'z', 200, 24, .15 if f.g < 389.2 else .9, sc=1.25) if f.g < 389.2 else sim(f, 6, 541, .9, sc=1.25); f.g < 389.1 and [note(f, W*(.2+.2*i), 260+70*(i % 2), '!', 130, '#ff7a6a', .5+i*.1) for i in range(4)]; hud(f, 13, '9:00', 26, 974); f.vig()
@at(391.9)
def g20(f): f.bg('mar_bd', (13, -35), 38, (13, -35), 32); bigclock(f, W/2, 210, f'9:0{min(8, int(f.t*2.4))}', .1, 120); f.vig()
@at(395.7)
def g21(f): f.bg('bak_bd' if 0 else 'mar_bd', (16, -34.5), 26, (6, -34.5), 25); u = f.t; walk(f, 'c0', [(28, -34), (13.5, -34), (13.5, -30)], 0, 9.5, 'run', rest=None) if f.g < 398.9 else walk(f, 'c0', [(13.5, -30), (13.5, -34), (-9, -34)], 398.9-395.7, 9.5, 'run', rest=None); note(f, W/2, 190, 'DONG!' if f.g < 398.9 else 'RUN HOME!', 110, '#ffd45e' if f.g < 398.9 else '#ff7a6a', .2 if f.g < 398.9 else 3.25); f.vig()
@at(401.1)
def g22(f): f.bg('bak_bk', (-21, 5.5), 20, (-21.5, 6), 17, tint=(1.5, 1.5, 1.5)); walk(f, 'c0', [(-9, 5.2), (-23.3, 5.2), (-23.3, 7.6)], 0, 10., 'run', rest=None); f.tint(1.35, 1.3, 1.25); f.g > 402.3 and [who(f, f'z{i}', 'st', 'C', -26+i*1.9, 3.4+.5*(i % 2)) for i in range(6)]; f.vig(.5)
@at(403.5)
def g23(f):
    room(f, 'bka', (2.2, -.8, 1.0), 11, (2.2, -.8, 1.0), 9.6); L = [('c4', .3), ('c1', 1.3), ('c9', 2.3), ('c6', 3.3), ('c11', 4.3)]; T0 = (406.6, 409.8, 410.8, 412.0, 413.2)
    for i, ((w, x), t) in enumerate(zip(L, T0)): o = 1-seg(f.g, t+.5, t+1.1); who(f, w, 'st', 'S', x, -1.2, op=max(.0, o), sh=o); o < .6 and f.late.append(lambda x=x: f.txt(*f.pt(x, -1.2, .8), '?', 90, 'lucky', '#7f8cc4', 6, op=.8))
    folk(f, 25, skip=tuple(range(0, 5))+tuple(range(10, 18))+(20, 21, 22), clip='st'); who(f, 'milo', 'sad', 'S', -2.7, -.6); d = 26+sum(f.g > t-1.2 for t in (406.6, 409.8+1.0-.8, 411.8, 413.1, 414.3)); d = 27 if f.g < 409.8 else 28 if f.g < 410.8 else 29 if f.g < 412 else 30 if f.g < 413.2 else 31; hud(f, d, None, {27: 19, 28: 18, 29: 17, 30: 16, 31: 15}[d], {27: 981, 28: 982, 29: 983, 30: 984, 31: 985}[d]); f.tint(.90, .86, .84); f.vig(.6)
@at(417.5)
def g24(f): f.bg('town_bd', (4, 4), 100, (4, 4), 92); a = f.F; b = Frame(f.g, f.t, f.d); b.bg('town_wd', (4, 4), 100, (4, 4), 92); u = seg(f.t, .3, 2.0); f.F = np.ascontiguousarray(cv2.addWeighted(a, 1-u, b.F, u, 0)); f.pl = b.pl; street(f, 'z', 300, 22, .6, sc=1.3); snow(f, int(60+260*u)); hud(f, 32, None, 15, 985); f.vig()
@at(419.5)
def g25(f): tower(f, 'twnx', w=9, c1=(-.2, .4, 1.4), w1=7.6, bgn='town_wk'); who(f, 'walter', 'can', 'S', -.5, .1); snow(f, 90, 24, .7, .8); hud(f, 35); f.vig(.5)
@at(423.1)
def g26(f): thing(f, 'can', ('twnx', (1, 1, 1), 6, 14, .7)); note(f, 1430, 260, '34 of 34', 90, '#ffd45e', .4); f.vig(.5)
@at(426.8)
def g27(f): soft(f, 'twnx', (0, 1.5, 1.5), 7, 14, .7); bust(f, 'walter_sad', .5, 1.); f.vig(.55)
@at(428.6)
def g28(f): f.bg('mid_wk', (33, 1.5), 27, (38, 2), 23); walk(f, 'walter', [(26, .8), (60, 2.6)], 0, 1.35, clip='shiver', only=('E',)); mob(f, 'z', 7, (24, -5.6, 54, -3.6), 4, 'st', ('N', 'E', 'W')); snow(f, 260, 60, 1.1); hud(f, 35, '0:00'); f.vig(.55)
@at(436.5)
def g29(f): room(f, 'bka', (1.6, 0, 1.2), 13, (2.6, .2, 1.3), 10.5); folk(f, 11, yaws=('W',), clip='st') if 0 else [who(f, w, 'sad' if w in ('milo', 'oscar') else 'st', y, x, z) for w, y, x, z in (('milo', "W'", 2.2, -.9), ('oscar', "W'", 3.4, -1.4), ('c3', "W'", 1.0, -.2), ('c8', "W'", 3.0, .5), ('c5', "W'", 1.8, .9), ('c2', "W'", 4.1, .6), ('c7', "W'", .6, 1.6), ('c10', "W'", 4.6, -.6), ('c0', "W'", .2, -1.9))]; hud(f, 36, '8:55'); f.vig(.5)
@at(440.8)
def g30(f):
    tower(f, 'twwx', (0, .6, 2.4), 10.4, (0, .8, 2.9), 7.8, bgn='town_wd'); snow(f, 160, 40, .9, .9); s = '9:00' if f.g < 447.0 else '9:01' if f.g < 449.9 else '9:02'; t0 = 443.0 if s == '9:00' else 447.0 if s == '9:01' else 449.9; f.g > 443.0 and bigclock(f, W/2, 830, s, t0-440.8, 150, '#ffffff' if s != '9:02' else '#ffd45e'); hud(f, 36); f.vig(.5)
@at(452.8)
def g31(f): a = ring(f, 0); tower(f, 'twwx', (0, .6, 2.3), 9.8, (0, .6, 2.2), 9.2, a=math.sin(f.t*4.2+1.2), bgn='town_wd'); who(f, 'walter', 'rope', 'S', -.55, .25, i=int((f.t*4.2/(2*math.pi))*8) % 8); rope_(f, -.62, .1, .5); who(f, 'dog', 'sit', 'S', 1.1, -.6, fps=9); [note(f, 960+q*440, 290, 'DONG!', 120, '#ffd45e', .05+i*.6, .7) for i, q in enumerate((1, -1, 1, -1))]; snow(f, 120, 40, .9, .9); f.vig()
@at(455.1)
def g32(f): soft(f, 'twwx', (0, 1, 1.5), 7, 14, .95); bust(f, 'walter_can', .42, 1.); note(f, 1430, 300, 'PEACHES!', 110, '#ffb53a', .7); note(f, 1430, 460, '(and a dog)', 70, '#ffffff', 1.9, f_='fred'); snow(f, 60, 30, .8, 1.2); f.vig()
@at(458.3)
def g33(f): tower(f, 'twwx', (0, .3, 1.4), 7.4, (0, .2, 1.3), 6.6, bgn='town_wd'); who(f, 'walter', 'st', 'S', -.5, .1, talk=True); who(f, 'dog', 'st', "S'", .9, -.5, fps=9); bubble(f, *f.pt(-.4, .1, 2.15), 'Sorry. There was ice.', .8, side=1); snow(f, 100, 30, .8, .9); f.vig()
# ================================================================ day 43
E8 = [('milo', 'sad', 'S', -2.6, -.6), ('oscar', 'sad', 'C', .4, -1.6), ('c3', 'st', 'S', 1.6, -.6), ('c8', 'st', "S'", 3.2, -.9), ('c5', 'st', 'S', 2.5, 1.0), ('c1', 'st', 'C', 4.2, .5), ('c10', 'st', "S'", 1.0, 1.4), ('c7', 'st', 'S', 3.7, -2.4)]
def eight(f, skip=()): [who(f, w, c, y, x, z) for w, c, y, x, z in E8 if w not in skip]
@at(462.7)
def h1(f): room(f, 'bka', (.8, -.3, 1.1), 14.5, (.9, -.4, 1.0), 11.5); eight(f); hud(f, 43, None, 10, 990); f.tint(.92, .88, .86); f.vig(.55)
@at(468.8)
def h2(f):
    room(f, 'bka', (.9, -.4, 1.0), 11.5, (.9, -.4, 1.0), 11.3); eight(f); f.tint(.6, .56, .56); u = ease(f.t/1.6); X, Y = lerp((1500, 900), (W/2+90, 560), u)
    def g(): k = 1-.06*pulse(f.t, 2.4, .3); f.img(panel(520, 190, 40, '#d8433a', 255, '#ffffff', 8), W/2, 520, k=k); f.txt(W/2, 545, 'STOP', 120, 'lucky', k=k); cv2.fillPoly(f.F, [np.array([[X, Y], [X, Y+74], [X+19, Y+58], [X+33, Y+88], [X+48, Y+81], [X+34, Y+52], [X+58, Y+50]], np.int32)], (255, 255, 255), cv2.LINE_AA); cv2.polylines(f.F, [np.array([[X, Y], [X, Y+74], [X+19, Y+58], [X+33, Y+88], [X+48, Y+81], [X+34, Y+52], [X+58, Y+50]], np.int32)], True, (30, 30, 30), 5, cv2.LINE_AA)
    f.late.append(g)
_run = []
def runs():
    if not _run:
        D = (0, 1, 2, 3, 4, 7, 14, 21, 30, 45, 60, 75, 90)
        for x in open(HERE+'/runs.dat'): v = [int(q) for q in x.split()]; _run.append(np.interp(np.arange(0, 91, 1), D, [1000]+v[1:13]))
    return _run
@at(472.1)
def h3(f):
    f.F = room_bg().copy(); f.pl = None; x, y, w, h = 230, 170, 1460, 640; f.img(panel(w+140, h+130, 34, '#12172e', 225), x-70, y-60, 1, 0, 0); cv2.line(f.F, (x, y+h), (x+w, y+h), (160, 150, 140), 4); L = [r for r in runs() if r[-1] < 60][:14]
    for i, r in enumerate(L): u = seg(f.t, .2+i*.28, 1.9+i*.28); u > 0 and art.curve(f, x, y, w, h, np.maximum(r, 0), u, (90+8*i, 200-6*i, 120+5*i), th=5, fill=False)
    f.txt(x+w, y+h+38, 'day 90', 36, 'fred', '#9fb0e6', cx=1); f.txt(x, y+h+38, 'day 1', 36, 'fred', '#9fb0e6', cx=0); f.g > 478.2 and note(f, x+w-330, y+h-110, 'almost nobody', 90, '#ff7a6a', 478.4-472.1); f.txt(x, y-30, 'people left in the other towns', 38, 'fred', '#ffffff', cx=0)
@at(480.3)
def h4(f): soft(f, 'bka', (2, 0, 1.2), 8, 14, .7); bust(f, 'oscar_think', .5, 1., i=0 if f.t < 1.6 else 4); f.vig(.55)
@at(483.3)
def h5(f): soft(f, 'bka', (2, 0, 1.2), 8, 14, .7); bust(f, 'oscar_think', .5, 1.); note(f, 1480, 330, 'OSCAR, 10', 90, '#ffffff', .1); f.vig(.55)
@at(484.9)
def h6(f): soft(f, 'klas', (1, 0, 1), 9, 14, .95); bust(f, 'oscar_laugh', .5, 1.02, fps=12); f.flush(); g = cv2.cvtColor(f.F, cv2.COLOR_BGR2GRAY); f.F = np.ascontiguousarray(cv2.merge([cv2.convertScaleAbs(g, alpha=.80), cv2.convertScaleAbs(g, alpha=.92), g])); note(f, 1500, 250, 'DAY 1', 90, '#ffffff', .1); f.vig(.7)
@at(489.6)
def h7(f): soft(f, 'bka', (2, 0, 1.2), 8, 14, .66); bust(f, 'oscar_think', .5, 1.04); bigclock(f, 1560, 240, f'DAY {int(lerp(1, 43, ease(f.t/3.6)))}', .1, 90, '#ffffff'); f.vig(.6)
@at(494.0)
def h8(f):
    x = lerp(620, 0, ease((f.t-1.7)/1.4)); c = seg(f.g, 497.9, 499.1); w = 4*math.exp(-f.t*6)*math.sin(f.t*60); window(f, [('nz', 0), ('wall_b', 0), ('cur_l', 0, w, 0), ('cur_r', 0, w, 0), ('osl', 0 if f.t < 5 else 2, x, abs(8*math.sin(f.t*9)) if x > 5 else 0)], 1.0, 1.06, cur=c); f.t < 1.2 and note(f, 900, 640, 'knock.', 80, '#ffffff', .05, 1., f_='fred', st=8, rise=True); f.tint(.92, .92, .96); f.vig(.55)
@at(499.2)
def h9(f): window(f, [('nz', 0), ('wall_b', 0), ('cur_l', 0), ('cur_r', 0), ('osl', 2 if f.t < 1.4 else 0)], 1.06, 1.30, (.5, .5), (.44, .56), cur=1); f.vig(.55)
@at(503.6)
def h10(f): i = 1 if 1.1 < f.t < 1.22 else 0 if f.t < 3.9 else 2; window(f, [('nz', i), ('wall_b', 0), ('cur_l', 0), ('cur_r', 0)], 1.75, 1.95, (.43, .60), (.43, .60), cur=1); f.vig(.6)
@at(509.6)
def h11(f): thing(f, 'btnz', ('bkc_wk', (-20, 5), 14, 14, .9), 1.02, 1.12); snow(f, 90, 24, .7, 1.7); f.vig(.55)
@at(512.3)
def h12(f): soft(f, 'bka', (2, 0, 1.2), 8, 14, .7); bust(f, 'oscar_ask', .5, 1., talk=(513.2, 515.2)); f.vig(.55)
@at(515.1)
def h13(f): soft(f, 'bka', (-3, 1, 1.2), 9, 14, .62); bust(f, 'milo_sad', .5, 1., talk=(516.8, 520.9)); f.g > 519.0 and bigclock(f, 1530, 300, '6:32', 519.1-515.1, 170, '#ff9dd0', flash='#ff9dd0'); f.vig(.6)
@at(520.9)
def h14(f):
    window(f, [('nz', 0), ('wall_b', 0), ('cur_l', 0), ('cur_r', 0), ('osl', 0)], 1.10, 1.10, (.5, .5), cur=1); f.flush(); g = cv2.cvtColor(f.F, cv2.COLOR_BGR2GRAY); u = seg(f.t, .1, .4); f.F = np.ascontiguousarray(cv2.addWeighted(f.F, 1-u*.85, cv2.merge([g]*3), u*.85, 0)); f.late.append(lambda: [f.img(panel(56, 190, 14, '#ffffff', 235), W/2+q*48, H*.42, k=back(seg(f.t, .1, .35, lin))) for q in (-1, 1)]); f.vig(.6)
@at(524.3)
def h15(f): f.bg('bak_ad' if 0 else 'mar_bd', (20, -35), 24, (8, -35), 24); [walk(f, w, [(30+i*1.7, -35+.5*(i % 2)), (-20, -35+.5*(i % 2))], 0, 5.4) for i, w in enumerate(('z1', 'z4', 'z7', 'z2'))]; walk(f, 'c0', [(26, -34.8), (-20, -34.8)], 0, 5.6, 'run'); f.vig()
@at(529.5)
def h16(f): f.F = room_bg().copy(); f.pl = None; f.img(art.code(f.g > 532.4), W/2, H*.46, k=lerp(1.12, 1.30, ease(f.u))); f.nocap = False
@at(539.9)
def h17(f): f.bg('town_wd', (0, 6), 92, (-4, 8), 72); street(f, 'z', 300, 26, .7, sc=1.25); snow(f, 160); hud(f, 43, None, 10, 990); f.vig()
@at(545.0)
def h18(f): room(f, 'klas', (-.2, .4, 1.1), 13.5, (-.2, .6, 1.1), 11.5); who(f, 'teacherz', 'book', 'S', .2, 2.85); f.tint(1.0, .84, .74); f.vig(.55)
@at(548.6)
def h19(f): f.bg('far_wd', (-76, -66), 20, (-76, -66), 17); who(f, 'farmerz', 'pour', 'S', -75.5, -66.5, fps=6); X, Y = f.pt(-75.5+.5, -67.5, .6); f.late.append(lambda: [cv2.circle(f.F, (int(X+12*math.sin(i*3+f.t*9)), int(Y+((f.t*160+i*17) % 90))), 5, (235, 190, 120), -1, cv2.LINE_AA) for i in range(9)]); snow(f, 160); f.vig()
@at(550.1)
def h20(f): f.bg('hal_wd', (13, 43), 21, (13.5, 44), 15); who(f, 'mayorz', 'wave', 'S', 14, 44.6, .5, fps=6); snow(f, 170); f.vig()
@at(554.7)
def h21(f): f.bg('nin_wd', (-41, 4), 15, (-42, 4), 14); walk(f, 'garyz', [(-39.5, 5.3), (-60, 5.3)], 0, 1.35); snow(f, 170); f.vig()
@at(555.8)
def h22(f): f.bg('bkc_wk', (-18.6, 5), 14, (-20.0, 5.6), 9.6); walk(f, 'ninaz', [(-14.2, 3.4), (-20.6, 3.4)], 0, 2.5, rest=('st', 'N')); snow(f, 200); hud(f, 43, '6:32'); f.vig(.55)
@at(559.0)
def h23(f): room(f, 'bka', (-2.6, -.8, 1.0), 9.5, (-2.7, -.9, 1.0), 7.6); who(f, 'milo', 'sit', 'S', -3.0, -1.7, .28, talk=False); who(f, 'oscar', 'st', 'S', -4.6, -2.6); f.vig(.5)
@at(563.2)
def h24(f): soft(f, 'bka', (-3, 1, 1.2), 9, 14, .7); a = f.g < 564.5; bust(f, 'milo_sad', .5, 1.); note(f, 1480, 380, "can't fight" if a else "can't run", 90, '#ff9a8a', .15 if a else 1.35); f.vig(.55)
PLC = [((-31, 46, 7), '8:00 school'), ((-21, 8, 8), '6:32 Nina'), ((60, 10, 9), '7:00 nurses'), ((14, 47, 8), '7:40 mayor'), ((13, -28, 6), '9:00 market'), ((-74, -51, 8), '5:30 farmer'), ((68, -51, 6), '6:05 sawmill'), ((48, -25, 6), '8:30 Pete')]
@at(565.8)
def h25(f):
    f.bg('town_wd', (-4, 4), 128, (-4, 2), 118); street(f, 'z', 260, 27, .8, sc=1.3)
    for i, (p, s) in enumerate(PLC): tag(f, *p, s, None, .4+i*.42, 0, -46)
    f.vig(.45)
@at(571.5)
def h26(f):
    f.F = room_bg().copy(); f.pl = None; f.s = 1; R = random.Random(9); T_ = [f'{R.randint(5, 9)}:{R.randint(0, 59):02d}' for _ in range(40)]; f.late.append(lambda: None); n = int(5+35*seg(f.t, .1, 4.5, lin)); q = Frame(f.g, f.t, f.d); q.F = f.F; q.pl = None; q.s = 88.; q.cx = q.cy = 0.; q.m = np.zeros(4); q.night = False; q.sun = False; q.tint_ = (1, 1, 1)
    for i in range(n): c, r = i % 10, i//10; w = ('c', 'z')[(i*7) % 3 == 0]+str((i*5) % NC); im, ax, ay = spr(w, 'st', 'S', 0, 88/meta(w)['ppu']); X, Y = 190+c*172, 262+r*190; u = back(seg(f.t, i*.11, i*.11+.25, lin)); u > 0 and (f.img(im, X, Y, 1, ax/im.shape[1], ay/im.shape[0], k=1), f.txt(X, Y+24, T_[i], 34, 'fred', '#ffd45e'))
@at(579.1)
def h27(f):
    n = seg(f.t, .3, 7.5, lin); room(f, 'bka', (2.4, .4, 1.4), 12, (3.0, 1.2, 1.7), 9.4); a = f.F; q = Frame(f.g, f.t, f.d); q.bg('bkt', (2.4, .4, 1.4), 12, (3.0, 1.2, 1.7), 9.4); x0 = f.pt(3.0, 4.4, 2)[0]; x1 = f.pt(6.9, 4.4, 2)[0]; m = np.clip((x0+(x1-x0)*n*1.05-np.arange(W))/14, 0, 1).astype(np.float32); m = np.repeat((m*255).astype(np.uint8)[None], H, 0); m3 = cv2.merge([m]*3); f.F = np.ascontiguousarray(cv2.add(cv2.multiply(q.F, m3, scale=1/255.), cv2.multiply(a, 255-m3, scale=1/255.)))
    who(f, 'oscar', 'write', 'N', 3.3+3.0*n, 3.7); who(f, 'milo', 'point', 'S', 1.7, 1.6, talk=True); [note(f, *f.pt(1.9+.2*i, 1.6, 3.0+.25*(i % 2)), s, 44, '#ffffff', .5+i*1.5, 1.2, f_='fred', st=6) for i, s in enumerate(('5:46, rye...', '6:05, three rolls...', '7:40, the mayor...', '8:12, two bagels...'))]; hud(f, 44+int(3*f.u)); f.vig()
@at(587.4)
def h28(f): room(f, 'bkt', (4.4, 4.3, 2.4), 7, (4.8, 4.4, 2.9), 5.0); f.vig()
@at(590.9)
def h29(f): f.bg('bak_wd', (-18, 4), 40, (-19, 5), 30); snow(f, 90, 20, .7); daycard(f, 'DAY 47', None, .05, 1.4); f.g > 592.3 and bigclock(f, W/2, 220, '10:20', 592.4-590.9, 120); hud(f, 47, None, 10, 990); f.vig()
@at(594.1)
def h30(f): soft(f, 'bkt', (3, 2, 1.6), 9, 14, .75); bust(f, 'milo_stern', .5, 1., talk=(594.0, 594.8)); f.vig(.55)
@at(596.0)
def h31(f): f.bg('bak_wd', (-22, 3), 25, (-15, 2.5), 25); [walk(f, w, [(-23.3, 7.6), (-23.3, 3+i*.9), (20, 3+i*.9)], .1+i*.6, 2.6, rest=None) for i, w in enumerate(('c0', 'c9'))]; f.g > 599.5 and note(f, W/2, 200, 'WALKING.', 110, '#ffffff', 599.6-596); snow(f, 90, 20, .7); hud(f, 47, '10:20'); f.vig()
def cart(f, x, y, cheese=False):
    def g():
        X, Y = f.pt(x, y, 0); s = f.s; p = lambda a, b: (int(X+a*s), int(Y-b*s)); cv2.rectangle(f.F, p(-.55, .95), p(.55, .32), (150, 160, 172), -1); [cv2.line(f.F, p(-.55+.18*i, .95), p(-.55+.18*i, .32), (205, 212, 220), 2, cv2.LINE_AA) for i in range(7)]; [cv2.circle(f.F, p(q, .14), int(.13*s), (40, 40, 44), -1, cv2.LINE_AA) for q in (-.4, .4)]; cv2.line(f.F, p(.55, .95), p(.85, 1.15), (70, 80, 200), max(3, int(.07*s)), cv2.LINE_AA)
        for i, (c, a, b, r) in enumerate((((80, 90, 230), -.3, 1.02, .16), ((90, 190, 90), .0, 1.05, .18), ((70, 170, 240), .28, 1.0, .15))): cv2.circle(f.F, p(a, b), int(r*s), c, -1, cv2.LINE_AA)
        cheese and cv2.fillPoly(f.F, [np.array([p(-.35, 1.2), p(.35, 1.2), p(.35, 1.62)], np.int32)], (80, 205, 255), cv2.LINE_AA)
    f.flush(); g()
@at(600.7)
def h32(f): f.bg('mar_wd', (13, -32.5), 17, (13, -32.5), 14.5); who(f, 'c0', 'st', 'S', 12.0, -31.5); who(f, 'c9', 'happy' if f.g > 603 else 'st', "S'" if 0 else 'S', 15.4, -31.6); cart(f, 13.7, -32.2, f.g > 603.3); f.g > 603.1 and note(f, *f.pt(15.4, -31.6, 2.7), 'the GOOD cheese!', 56, '#ffd45e', 603.2-600.7, f_='fred', st=7); snow(f, 90, 20, .7); f.vig()
@at(605.1)
def h33(f): f.bg('bak_wd', (-8, 1.5), 28, (-14, 2), 26); x = 6-2.9*f.t; [walk(f, w, [(6+i*1.9, 2.6), (-40, 2.6)], 0, 2.9) for i, w in enumerate(('c0', 'c9'))]; cart(f, x-1.4, 2.5, True); f.g > 607 and note(f, W/2, 200, 'zombies seen: 0', 96, '#b8f07a', 607.4-605.1); snow(f, 90, 20, .7); hud(f, 47, '10:27'); f.vig()
@at(609.7)
def h34(f):
    f.bg('town_wd', (-4, 2), 128, (-4, 2), 122); f.tint(.82, .78, .76)
    for i, (p, s, n) in enumerate((((-31, 46, 6), 'school', 64), ((60, 10, 8), 'hospital', 71), ((14, 47, 7), 'town hall', 18), ((13, -28, 5), 'market', 93), ((-74, -51, 6), 'farm', 22), ((68, -51, 5), 'sawmill', 58), ((48, -25, 5), 'police', 9))): t = f.t-.3-i*.22; t > 0 and f.late.append(lambda p=p, t=t, s=s, x=min(max(f.pt(*p)[0], 90), W-90), y=min(max(f.pt(*p)[1], 60), H-230): (f.img(icn('zom', 92, '#93d95a'), x, y, k=back(min(1, t/.25))), f.txt(x, y+66, s, 34, 'fred', st=5)))
    f.g > 612.4 and note(f, W/2, 330, 'EVERYBODY IS AT WORK!', 110, '#ffd45e', 612.5-609.7); f.vig()
@at(613.9)
def h35(f):
    f.F = room_bg().copy(); f.pl = None; f.img(panel(1180, 660, 34, '#12172e', 225), W/2, 470)
    for x, n, t0, c, s in ((700, 17, .6, '#e8604f', 'before the timetable'), (1220, 2, 3.9, '#59b36a', 'after the timetable')):
        u = eout(seg(f.t, t0, t0+1.2, lin)); h = int(24*n*u)+1; u > 0 and (f.img(panel(230, max(12, h), 16, c, 255), x, 690, 1, .5, 1), f.txt(x, 690-h-54, str(round(n*u)), 100, 'fred')); f.txt(x, 735, s, 38, 'fred', '#c9d3f5')
    f.g > 620.2 and note(f, 1220, 420, 'snow', 60, '#bfe3ff', 620.4-613.9, f_='fred', st=6); f.nocap = False
@at(623.3)
def h36(f): f.bg('nin_wd', (-40, 3.6), 18, (-41, 3.6), 16); walk(f, 'garyz', [(-34, 5.3), (-60, 5.3)], 0, 1.35) if f.g < 625.1 else None; f.g > 625.1 and who(f, 'c6', 'st', 'S', -41, 2.0, i=4); snow(f, 520, 190, 1.5, 1.3); f.g < 625.1 and bigclock(f, W/2, 210, '10:20', .1, 110); hud(f, 58); f.vig(.5)
@at(626.5)
def h37(f): f.bg('town_wk', (12, 6), 108, (14, 7), 98); street(f, 'z', 200, 29, .5, sc=1.25); snow(f, 200, 24, .8, .8); [tag(f, *p, s, n, t-626.5, dx, dy) for p, s, n, t, dx, dy in (((-21, 8, 6), 'BAKERY', '6 people', 628.9, -80, -90), ((24.6, 25, 8), 'TOWER', '1 person', 630.4, -230, 10), ((60, 10, 4), 'HOSPITAL', '1 person', 631.6, -70, 210))]; hud(f, 63, None, 8, 992); f.vig(.55)
@at(636.8)
def h38(f):
    f.F = room_bg().copy(); f.pl = None; x, y, w, h = 230, 190, 1460, 600; f.img(panel(w+140, h+130, 34, '#12172e', 225), x-70, y-60, 1, 0, 0); V = [1000]+[DAYS.get(d, DAYS[max(k for k in DAYS if k <= d)])[0] for d in range(1, 64)]; art.curve(f, x, y, w*.63, h, V, 1., (255, 208, 127)); X = x+w*.63; note(f, X+40, y+h-150, '8', 200, '#ff7a6a', .3); f.txt(x, y-26, 'people in Maplewick', 38, 'fred', '#ffffff', cx=0); f.txt(X, y+h+36, 'day 63', 36, 'fred', '#9fb0e6')
# ================================================================ the cure
def heart(f, x, y, r, col, t0=0.):
    if f.t < t0: return
    a = np.linspace(0, 2*np.pi, 40); p = np.stack([x+r*np.sin(a)**3, y-r/16*(13*np.cos(a)-5*np.cos(2*a)-2*np.cos(3*a)-np.cos(4*a))], -1).astype(np.int32); f.late.append(lambda: (cv2.fillPoly(f.F, [p], col, cv2.LINE_AA), cv2.polylines(f.F, [p], True, (255, 255, 255), 3, cv2.LINE_AA)))
@at(640.0)
def i1(f): room(f, 'lab', (-1.5, 0, 1.1), 13, (-1.8, 0, 1.1), 11.5); who(f, 'june', 'st', 'S', -3.3, -1.7); who(f, 'kevin', 'st', 'W', 1.35, 1.35); f.tint(.6, .55, .55); bubble(f, W*.40, H*.62, 'What about the cure?', .9, side=1, size=70); f.vig(.5)
@at(642.9)
def i2(f): room(f, 'lab', (-1.6, .1, 1.1), 11.5, (-1.8, .1, 1.1), 9.6); walk(f, 'june', [(-5.4, -1.9), (-3.3, -1.7)], .3, 1.3, rest=('flask', 'S')); who(f, 'kevin', 'st', 'W', 1.35, 1.35); hud(f, 63); f.vig()
@at(648.1)
def i3(f): room(f, 'lab', (-.3, .5, 1.1), 8.8, (-.2, .6, 1.1), 7.6); who(f, 'june', 'st', "W'", -1.7, 1.7, talk=True); who(f, 'kevin', 'st', 'W', 1.35, 1.35); bubble(f, *f.pt(-1.6, 1.7, 2.2), 'So, how was your night?' if f.t < 1.8 else 'Mine was great.', .3 if f.t < 1.8 else 1.9, side=-1); f.vig()
@at(651.4)
def i4(f): thing(f, 'chess', ('lab', (-1, 1, 1), 7, 14, .9), 1.02, 1.14); f.vig()
@at(655.4)
def i5(f): soft(f, 'lab', (3, 1, 1.2), 8, 14, .9); bust(f, 'kevin', .5, 1., i=4 if f.t > .6 else 0); note(f, 1500, 270, 'KEVIN: 9\nJUNE: 1', 84, '#ffd45e', .4); f.vig(.5)
@at(657.1)
def i6(f):
    room(f, 'lab', (-2.4, 0, 1.0), 9.6, (-2.6, 0, 1.0), 8.6); who(f, 'june', 'flask' if f.g < 659.9 else 'scare', 'S', -3.3, -1.6); x, y = f.pt(-3.6, -.2, 1.5); t = 659.95-657.1; [puff(f, x+dx, y+dy, t+.05*i, 210, (120, 190, 235), .9) for i, (dx, dy) in enumerate(((0, 0), (-90, -60), (90, -80), (0, -150)))]; note(f, x+20, y-90, 'BOOM!', 150, '#ff7a3a', t, .8); tag(f, -3.3, -1.6, 2.2, 'ATTEMPT 9', None, 659.4-657.1, 230, 0); k = pulse(f.g, 660.0, .15); f.vig(); f.fade(k*.7, (255, 255, 255))
@at(660.9)
def i7(f): room(f, 'lab', (-5.2, 1.4, .8), 5.6, (-5.4, 1.4, .8), 4.2); x, y = f.pt(-5.55, 1.35, .95); f.g > 663.7 and [heart(f, x+dx, y-150-60*((f.t*.9+i*.3) % 1), 26, (255, 139, 197), 663.8-660.9+i*.15) for i, dx in enumerate((-70, 10, 80))]; note(f, 480, 210, 'ATTEMPT 20', 84, '#ffd45e', .1); f.vig()
@at(665.7)
def i8(f):
    room(f, 'lab', (.0, .5, 1.1), 9.6, (.2, .6, 1.1), 8.6); who(f, 'june', 'scare', 'S', -1.9, -.9); b = f.g > 668.0; q = seg(f.g, 668.0, 668.5); who(f, 'kevin', 'back' if b else 'st', 'S' if b else 'W', 1.35+1.0*q, 1.35-.2*q)
    def g():
        o = f.F.copy()
        for i in range(16): u = (f.t*.35+i*.0625) % 1; X, Y = f.pt(-3.4+u*5.0, -.2+1.2*u, 1.3+.5*math.sin(i*1.7+f.t*2)); cv2.circle(o, (int(X), int(Y)), int((.25+.35*u)*f.s), (110, 215, 150), -1, cv2.LINE_AA)
        f.F = cv2.addWeighted(o, .34*min(1, f.t*2), f.F, 1-.34*min(1, f.t*2), 0)
    f.late.append(g); note(f, 480, 210, 'ATTEMPT 31', 84, '#ffd45e', .1); f.vig()
@at(669.6)
def i9(f): room(f, 'lab', (-2.6, 0, 1.0), 9.4); f.late.insert(0, lambda: f.tint(.36, .34, .34)); q = f.g-672.0; art.dots(f, q, int(h01(int(f.g*8), 5)*136) if q > -.9 else None, 1.2, .5, .43); [note(f, W/2+(i-1)*330, 850, 'NO', 130, '#ff7a6a', t-669.6) for i, t in enumerate((674.7, 675.8, 676.8))]; f.vig(.4)
@at(677.8)
def i10(f):
    d = 70 if f.g < 679.7 else 75 if f.g < 682.0 else 77; t0 = {70: 677.8, 75: 679.7, 77: 682.0}[d]; room(f, 'lab', (-2.6, 0, 1.0), 9.4, (-2.6, 0, 1.0), 8.6); who(f, 'june', 'st' if d == 70 else 'think', 'S', -3.3, -1.7); f.tint(.75, .72, .72); note(f, W/2, 330, f'DAY {d}', 170, '#ffffff', t0-677.8+.02); f.g > t0+1.0 and note(f, W/2, 540, 'NO', 190, '#ff7a6a', t0+1.02-677.8); f.vig(.5)
@at(684.5)
def i11(f): room(f, 'lab', (-2.8, -.2, 1.0), 9, (-3.0, -.2, 1.1), 7.4); who(f, 'june', 'flask', 'S', -3.3, -1.7); f.tint(.62, .56, .54); note(f, W/2, 340, 'DAY 78', 190, '#ffffff', .05); f.vig(.65)
@at(686.3)
def i12(f):
    p = seg(f.g, 689.3, 690.0); thing(f, 'fgreen', ('lab', (-2, 2, 1.2), 8, 14, .7), 1.02, 1.12)
    if p > 0: f.flush(); a = f.F.copy(); thing(f, 'fpink', ('lab', (-2, 2, 1.2), 8, 14, .7), 1.02, 1.12); f.flush(); f.F = np.ascontiguousarray(cv2.addWeighted(a, 1-p, f.F, p, 0)); burst(f, W/2, H*.52, 689.5-686.3, 22, 420, ((200, 150, 255), (255, 255, 255), (180, 110, 255)), .9, 12)
    f.vig(.6)
@at(690.9)
def i13(f): soft(f, 'lab', (-2, 2, 1.2), 8, 14, .95); bust(f, 'june_pink', .5, .98, talk=False, i=(0, 3)[int(f.t*5) % 2]); confetti(f, 0, 120); note(f, 1500, 260, 'THE CURE!', 110, '#ff9dd0', .2); f.vig()
@at(693.4)
def i14(f): f.bg('town_wk', (20, 6), 104, (20, 6), 98); street(f, 'z', 200, 29, .5, sc=1.25); snow(f, 160, 24, .8, .8); tag(f, 60, 10, 4, 'JUNE + CURE', None, .2, -80, 190, '#ff9dd0'); tag(f, -21, 8, 6, 'EVERYBODY ELSE', None, .9, 30, -90); hud(f, 78, None, 8, 992); f.vig(.55)
SGX = {}
def sign_(f, on):
    """the hospital sign with some letters lit; on = brightness 0..1 of the eight letters"""
    a = f.F.copy(); q = Frame(f.g, f.t, f.d); q.bg('sgn_won', *f._v); b = q.F; m = np.zeros(W, np.float32); X = [f.pt(60+x, 10.1, 7.35)[0] for x in [-1.4, -0.952, -0.534, -0.207, 0.124, 0.281, 0.595, 0.987, 1.3]]
    for i, k in enumerate(on):
        if k > 0: l, r = X[i], X[i+1]; s = 3.; m = np.maximum(m, k*np.clip(np.minimum((np.arange(W)-l)/s+.5, (r-np.arange(W))/s+.5), 0, 1))
    g = float(np.mean(on)); m8 = np.repeat((np.maximum(m, 0)*255).astype(np.uint8)[None], H, 0); y0, y1 = f.pt(60, 10.1, 8.1)[1], f.pt(60, 10.1, 6.6)[1]; yy = np.arange(H); band = ((yy > y0-30) & (yy < y1+30)).astype(np.float32); M = m8.astype(np.float32)/255*band[:, None]+(1-band[:, None])*g; M = cv2.merge([np.ascontiguousarray(M.astype(np.float32))]*3); f.F = np.ascontiguousarray((a*(1-M)+b*M).clip(0, 255).astype(np.uint8))
def sgn(f, on, c=(60, 10.2, 6.2), w=15., c1=None, w1=None): f._v = (c, w, c1, w1); f.bg('sgn_wk', *f._v); sign_(f, on)
@at(699.1)
def i15(f): room(f, 'lab', (-3.4, 1.0, 1.2), 8, (-3.8, 1.4, 1.3), 6.6); walk(f, 'june', [(-2.4, -.9), (-3.9, 1.9)], .1, 1.6, rest=('up', 'N')); bigclock(f, 1640, 250, '4:00', .3); hud(f, 78); f.vig(.5)
@at(703.0)
def i16(f): on = [1.*(f.g > 705.4)*(.4+.6*(math.sin(f.t*50) > -.4) if f.g < 706.2 else 1)]*8; sgn(f, on, w=20, w1=14.5); snow(f, 150, 24, .8); f.vig(.6)
@at(707.2)
def i17(f):
    T0 = (707.2, 707.9, 708.5, 709.1, 709.7, 710.3, 710.9, 711.4); OFF = {7: 713.0, 6: 713.5, 5: 714.0, 3: 714.5, 2: 715.0, 1: 715.5}; b = [1. if f.g < 712.0 else (1. if i not in OFF else 1-seg(f.g, OFF[i], OFF[i]+.12, lin)) for i in range(8)]; b = [k*(1.0 if f.g > T0[i]+.05 else .55) for i, k in enumerate(b)]; sgn(f, b, w=14.5, w1=13.0); snow(f, 150, 24, .8); f.vig(.6)
@at(716.6)
def i18(f): sgn(f, [1, 0, 0, 0, 1, 0, 0, 0], w=13.0, w1=9.2); snow(f, 150, 24, .8); f.g > 716.8 and note(f, W/2, 860, 'HI', 150, '#ffffff', .25); f.vig(.6)
@at(718.4)
def i19(f):
    f.bg('town_wk', (18, 7), 104, (12, 7), 86); street(f, 'z', 150, 29, .4, sc=1.2); X, Y = f.pt(60, 10.2, 7.35); f.late.append(lambda: (f.img(glowdot(90), X, Y, .8), f.txt(X, Y, 'HI', 44, 'pop', '#eafaff', 0))); snow(f, 160, 24, .8, .8); hud(f, 78, '4:00'); f.vig(.55)
@functools.lru_cache(None)
def glowdot(r): y, x = np.mgrid[0:2*r, 0:2*r].astype(np.float32); a = np.clip(1-np.hypot(x-r, y-r)/r, 0, 1)**2*200; return np.ascontiguousarray(np.stack([a, a*.95, a*.8, a*.6], -1).astype(np.uint8))
@at(724.4)
def i20(f): room(f, 'bkt', (-3.6, .3, 1.1), 9, (-3.8, .4, 1.1), 7.8); milo_bench(f, clip='knead' if f.g < 725.5 else 'scare'); f.g > 725.5 and note(f, *f.pt(-4.9, .95, 3.0), '!', 130, '#ffd45e', 725.55-724.4); bigclock(f, 1640, 250, '4:00', .1); f.vig(.45)
@at(726.2)
def i21(f): u = f.g > 727.4; room(f, 'bka' if u else 'bkt', (3.4, .6, 1.4), 10.5, (4.6, -.6, 1.1), 9); walk(f, 'milo', [(4.6, 3.2), (4.8, -1.6), (6.2, -2.4)], 727.6-726.2, 2.6, rest=('read' if u else 'st', 'S')) if f.g > 727.6 else who(f, 'milo', 'read' if u else 'st', 'S' if u else 'N', 4.6, 3.2); who(f, 'oscar', 'scare', 'S', 2.4, .2); f.vig(.45)
@at(729.6)
def i22(f): f.bg('bkc_wk', (-22, 5.4), 15, (-22.6, 5.4), 12); walk(f, 'milo', [(-23.3, 7.7), (-23.3, 5.2)], .5, 1.0, rest=('scare', 'S')); snow(f, 170); hud(f, 78, None, 8, 992); f.vig(.6)
@at(735.1)
def i23(f): f.bg('bak_wk', (-22, 1), 34, (-23.5, 1.2), 28); walk(f, 'milo', [(-23.3, 4.8), (-23.3, 3.2), (-27.0, 2.9)], .4, 1.3, rest=('crouch', "W'")); snow(f, 150); bigclock(f, W/2, 190, '4:56', .1, 110); f.vig(.65)
@at(738.6)
def i24(f): f.bg('bak_wk', (-27.8, 3.0, .4), 14, (-28.4, 3.2, .4), 12.5); who(f, 'milo', 'crouch', 'S', -29.6, 3.1); snow(f, 130); bigclock(f, W/2, 190, '4:57', .1, 110); f.g > 741.4 and note(f, *f.pt(-29.6, 3.1, 2.2), f'{min(20, int((f.g-741.2)*9)+1)}', 70, '#ffffff', 741.45-738.6, f_='fred', st=7); f.vig(.65)
@at(743.2)
def i25(f): f.bg('bkc_wk', (-28.2, 3.8, .4), 13, (-28.6, 3.8, .4), 12); who(f, 'milo', 'crouch', 'S', -29.6, 3.0); walk(f, 'bellz', [(-22.6, 5.3), (-60, 5.3)], 0, 2.0); snow(f, 130); f.g > 745.4 and tag(f, -22.6-2*f.t-.8, 5.3, .35, 'no dog', None, 745.5-743.2, -90, 90); f.vig(.65)
@at(747.8)
def i26(f): tower(f, 'twnx', (.2, .2, 1.2), 7.4, (.2, .2, 1.1), 6.8, bgn='town_wk'); who(f, 'walter', 'st', 'S', -.5, .1); who(f, 'dog', 'sit', "S'", .8, -.4, fps=9); f.vig(.5)
@at(750.0)
def i27(f): f.bg('mid_wk', (38, 0), 27, (41, 1), 24); walk(f, 'milo', [(34, -4.6), (44, 4.8)], 0, 5.6, only=('E', 'N')); mob(f, 'z', 5, (24, -5.8, 34, 4), 14, 'st', ('W', 'S')); snow(f, 150); bigclock(f, W/2, 190, '4:58', .05, 110); f.vig(.65)
@at(751.9)
def i28(f): f.bg('gry_wk', (55, 5.4), 21, (57, 6), 17); walk(f, 'milo', [(46, 5.2), (54.2, 5.2)], 0, 2.0, rest=('scare', "W'")); f.g > 754.7 and tag(f, 60, 10, 2.4, 'THE DOOR', None, 754.8-751.9, 60, -90); snow(f, 150); bigclock(f, W/2, 190, '4:59', .05, 110); f.vig(.65)
@at(756.2)
def i29(f): f.bg('gry_wk', (56.4, 5.4), 15, (56.6, 5.4), 11); who(f, 'milo', 'scare', "W'", 54.2, 5.2); walk(f, 'garyz', [(63.5, 5.0), (57.4, 5.0)], .9, 2.2, rest=('st', 'W')); snow(f, 130); f.vig(.65)
@at(760.7)
def i30(f): soft(f, 'gry_wk', (60, 9), 16, 14, 1.0); bust(f, 'garyz_n', .5, 1.04, grow=.10); snow(f, 60, 20, .6, 1.8); f.vig(.65)
@at(762.4)
def i31(f): soft(f, 'gry_wk', (52, 6), 16, 14, 1.0); bust(f, 'milo_scare', .5+.002*math.sin(f.g*50), 1.); snow(f, 60, 20, .6, 1.8); f.vig(.65)
@at(764.4)
def i32(f): soft(f, 'gry_wk', (60, 9), 16, 14, 1.0); bust(f, 'garyz_n', .5, 1.04, i=1 if 1.0 < f.t < 1.2 else 0); snow(f, 60, 20, .6, 1.8); f.vig(.65)
@at(766.4)
def i33(f): f.bg('gry_wk', (55.8, 5.2, .8), 8.6, (55.9, 5.2, .8), 6.8); who(f, 'milo', 'scare', "W'", 54.2, 5.2); who(f, 'garyz', 'bag', 'W', 57.2, 5.0, i=0); snow(f, 100, 20, .6, 1.4); f.vig(.65)
@at(770.6)
def i34(f): paper(f, art.bill(), .5, .50, -5, .98, 1.04, 0, ('gry_wk', (56, 6), 14, 14, .9)); snow(f, 40, 20, .6, 1.6); f.vig(.45)
@at(773.0)
def i35(f): f.bg('gry_wk', (55.6, 5.2), 12, (55.0, 5.2), 12.5); who(f, 'milo', 'read', 'S', 54.2, 5.2, i=0); (who(f, 'garyz', 'bill', 'W', 57.2, 5.0, i=0) if f.t < .9 else walk(f, 'garyz', [(57.2, 5.0), (57.2, 2.6), (30, 2.6)], .9, 1.7)); snow(f, 120); f.g > 775 and note(f, *f.pt(54.2, 5.2, 2.9), '...thank you?', 56, '#ffffff', 775.2-773, f_='fred', st=7); f.vig(.55)
@at(777.8)
def i36(f):
    f.bg('hos_wk', (57, 7), 24, (53.6, 8, .6), 13); walk(f, 'milo', [(52.8, 4.6), (50.4, 6.8)], 0, 1.6, rest=('st', "W'")); t = f.g-780.4
    if t > 0: u = clamp(t/1.6); z = lerp(1.7, 0, ein(u)); y = lerp(9.7, 7.2, u); f.put('june', 'lunch', 'S', lerp(53.6, 52.3, u), y, z, face(f, 'june'), bob=.5*math.sin(u*math.pi)); tag(f, 52.3, 7.2, 2.2, 'THE CURE', '(in a lunchbox)', 782.1-777.8, 120, -50, '#ff9dd0')
    snow(f, 140); hud(f, 78, '5:02'); f.vig(.55)
@at(783.4)
def i37(f): room(f, 'lab', (.8, .6, 1.1), 9.6, (1.0, .8, 1.1), 7.6); who(f, 'kevin', 'st', 'W', 1.35, 1.35); f.g > 785.9 and note(f, *f.pt(1.35, 1.35, 2.85), '(still guarding)', 56, '#ffffff', 786-783.4, f_='fred', st=7); f.vig(.5)
# ================================================================ day 79
@at(787.4)
def j0(f): f.bg('town_wk', (-10, 7), 80, (-14, 8), 66); snow(f, 160, 24, .8, .8); daycard(f, 'DAY 79', None, .05); f.vig(.5)
@at(789.3)
def j1(f): room(f, 'bkt', (-3.4, 0, 1.1), 10, (-3.6, .1, 1.1), 8.2); milo_bench(f); who(f, 'june', 'flaskp', 'S', -2.9, .4); f.t > 1.0 and burst(f, *f.pt(-4.4, -.2, 1.2), 1.0, 12, 90, ((200, 150, 255), (255, 255, 255))); f.vig()
@at(793.3)
def j2(f):
    if f.g < 795.5: thing(f, 'fpink', ('bkn', (-3, 1, 1.2), 8, 14, .8), 1.03, 1.22); note(f, 1480, 330, 'really hard\nto make', 84, '#ff9dd0', .9, f_='fred', st=9); return f.vig(.4)
    f.F = room_bg().copy(); f.pl = None; n = int(clamp((f.g-795.8)/.32, 0, 5)); f.img(panel(1300, 700, 34, '#12172e', 210), W/2, 480); [f.img(art.loaves(1), 560+i*200, 300, k=2.0*back(clamp((f.g-795.8-i*.32)/.25))) for i in range(5) if f.g > 795.8+i*.32]; f.g > 798.5 and f.txt(W/2, 420, '5 loaves', 70, 'fred', '#ffd45e')
    if f.g > 799.4: m = int(130*eout((f.g-799.4)/1.4)); [f.img(icn('zom', 38, '#93d95a'), 400+(i % 26)*44.5, 520+(i//26)*46) for i in range(m)]; f.txt(W/2, 780, '992 zombies', 70, 'fred', '#b8f07a')
@at(801.8)
def j3(f): u = seg(f.g, 803.6, 804.6); room(f, 'bkt', (4.2, -.8, 1.1), 11, (4.4, -1.0, 1.1), 9.6); a = f.F; q = Frame(f.g, f.t, f.d); q.bg('bkn', (4.2, -.8, 1.1), 11, (4.4, -1.0, 1.1), 9.6); f.F = np.ascontiguousarray(cv2.addWeighted(a, 1-u, q.F, u, 0)); f.pl = q.pl if u > .5 else f.pl; who(f, 'milo', 'st', 'S', 5.2, -1.7, bob=.08*abs(math.sin(f.t*8)) if f.g < 804.5 else 0); who(f, 'oscar', 'st', 'S', 2.6, -1.4); u > 0 and puff(f, *f.pt(6.6, -2.2, 1.2), 803.6-801.8, 170, (170, 200, 220)); bigclock(f, 260, 260, '5:45', .3); f.vig(.45)
@at(806.0)
def j4(f):
    soft(f, 'bkn', (5, -1.5, 1.4), 8, 12, .8); u = seg(f.g, 806.6, 807.4); k = abs(math.cos(u*math.pi)); op_ = u > .5
    def g(): im = panel(760, 380, 40, '#59b36a' if op_ else '#d8433a', 255, '#fff6e0', 14).copy(); w = max(4, int(760*k)); f.img(cv2.resize(im, (w, 380)), W/2, 500); cv2.line(f.F, (W//2, 150), (int(W/2-300*k), 315), (90, 130, 170), 8, cv2.LINE_AA); cv2.line(f.F, (W//2, 150), (int(W/2+300*k), 315), (90, 130, 170), 8, cv2.LINE_AA); l = label('OPEN' if op_ else 'CLOSED', 'lucky', 190 if op_ else 150, '#ffffff'); k > .15 and f.img(cv2.resize(l, (max(2, int(l.shape[1]*k)), l.shape[0])), W/2, 536 if op_ else 530)
    f.late.append(g); f.vig()
@at(808.4)
def j5(f): room(f, 'bke', (-.6, -.7, 1.0), 9.6, (-1.4, -.7, 1.0), 7.4); s = f.g > 812.4; f.put('milo', 'scare' if s else 'st', "W'", -2.45+(.02*math.sin(f.g*46) if s else 0), -.7, 0, face(f, 'milo')); five(f, 5); hud(f, 79, '5:45', 8, 992); f.vig(.45)
def five(f, n): [f.late.append(lambda i=i: f.img(art.loaves(1), *f.pt(-1.2, -2.6+i*.55, 1.75), k=f.s/190)) for i in range(n)]
@at(814.3)
def j6(f): room(f, 'bke', (4.4, -1.6, 1.0), 8.6, (4.8, -1.8, 1.0), 7.4); s = '5:46' if f.g < 816.7 else '5:47'; bigclock(f, W/2, 220, s, .05 if s == '5:46' else 2.45, 130); f.vig(.55)
@at(818.2)
def j7(f): room(f, 'bke', (3.0, -1.4, 1.0), 10, (.6, -.9, 1.0), 9); who(f, 'milo', 'scare', "W'", -2.45, -.7); walk(f, 'olsenz', [(6.3, -2.4), (.4, -.9)], .7, 1.25, rest=('st', 'W')); five(f, 5); note(f, *f.pt(6.8, -2.45, 2.9), 'ding!', 60, '#ffd45e', .05, 1., f_='fred', st=7); f.g > 821.3 and tag(f, 6.3-1.25*(f.t-.7), -2.1, 1.8, 'MRS. OLSEN', None, 821.3-818.2, 0, -60); f.vig(.45)
@at(823.8)
def j8(f): soft(f, 'bke', (-3, 1, 1.2), 9, 14, .85); bust(f, 'milo_scare' if f.g < 825.7 else 'milo', .5, 1., talk=(825.8, 828.8), tint=(.9, 1.0, 1.06) if f.g < 825.7 else None); bigclock(f, 1590, 240, '5:47', .1, 100); f.vig(.45)
@at(828.9)
def j9(f): soft(f, 'bke', (3, 0, 1.2), 9, 14, .8); bust(f, 'olsenz', .5, 1., i=(0, 4, 0, 4, 1, 0)[min(5, int(f.t*3))] if f.t < 2 else 1 if f.t > 3.2 else 0); f.vig(.55)
@at(832.9)
def j10(f): soft(f, 'bke', (3, 0, 1.2), 9, 14, .92); z = f.t < .55; bust(f, 'olsenz' if z else 'olsen', .5, 1., talk=(833.9, 835.8)); puff(f, W/2, 480, .3, 330, (190, 160, 255), 1.); burst(f, W/2, 480, .4, 24, 520, ((200, 150, 255), (255, 255, 255), (120, 220, 255)), 1., 13); f.vig(.4)
@at(835.8)
def j11(f): room(f, 'bke', (-.8, -.6, 1.0), 10.5, (-.8, -.6, 1.0), 9.4); who(f, 'milo', 'happy', 'S', -2.45, -.7, bob=.16*abs(math.sin(f.g*8))); who(f, 'june', 'happy', 'S', -3.8, -1.4, bob=.2*abs(math.sin(f.g*8+1))); who(f, 'oscar', 'happy', 'S', -2.6, -2.5, bob=.2*abs(math.sin(f.g*8+2))); who(f, 'olsen', 'stern', 'W', .4, -.9); confetti(f, 0, 150); f.vig()
@at(838.2)
def j12(f):
    room(f, 'bke', (2.0, -1.0, 1.0), 10, (1.8, -1.0, 1.0), 9.4); who(f, 'olsen', 'st', 'S', .4, -.9)
    for i, (w, x) in enumerate((('4', 1.7), ('7', 2.9), ('1', 4.1), ('9', 5.3))): t = .25+i*.34; z = f.t < t; who(f, ('z' if z else 'c')+w, 'st', 'S', x, -1.3-.1*i); puff(f, *f.pt(x, -1.3, 1), t-.15, 100, (190, 160, 255)); burst(f, *f.pt(x, -1.3, 1.4), t, 12, 120)
    hud(f, 79, '5:49', 8+min(5, 1+int(clamp((f.t-.25)/.34, 0, 4))), 992-min(5, 1+int(clamp((f.t-.25)/.34, 0, 4)))); f.vig()
@at(840.6)
def j13(f): room(f, 'bke', (-1.4, 1.8, 1.4), 9, (2.5, -.8, 1.2), 10); walk(f, 'milo', [(-1.9, 2.6), (.2, 2.4), (5.6, -1.8)], .8, 2.6, rest=('sad', 'S')); f.t < 1.6 and note(f, *f.pt(-1.95, 4.2, 3.6), 'empty', 70, '#ff9a8a', .2, f_='fred', st=8); bigclock(f, 260, 260, '5:49', .1); f.vig(.5)
@at(845.5)
def j14(f): k = f.g-847.0; w = 6*math.exp(-k*7)*math.sin(k*60) if k > 0 else 0; window(f, [('nz', 0, 0, w), ('wall_c', 0)], 1.0, 1.16, (.5, .5), (.45, .55), dawn=.18); bigclock(f, 1560, 240, '6:32', .2, 130, '#ff9dd0', flash='#ff9dd0'); k > 0 and note(f, 1190, 600, 'knock.', 80, '#ffffff', 847.05-845.5, 1.3, f_='fred', st=8, rise=True); f.vig(.55)
@at(848.8)
def j15(f): window(f, [('nzh', 0 if f.t < 1 else 1 if f.t < 1.15 else 2), ('wall_c', 0)], 1.7, 1.85, (.43, .60), dawn=.18); f.vig(.6)
@at(850.7)
def j16(f): soft(f, 'bke', (-2, 3, 1.8), 8, 14, .75); bust(f, 'oscar_mad', .5, 1., talk=(853.4, 856.9)); f.vig(.5)
@at(856.7)
def j17(f): room(f, 'bke', (.2, 1.8, 1.8), 10, (1.2, 3.6, 2.4), 6.6); who(f, 'milo', 'sad' if f.t < 1 else 'st', 'N' if f.t > 1 else 'S', 1.3, 1.2); who(f, 'oscar', 'stern', "S'", 3.0, .6); f.vig(.5)
@at(861.2)
def j18(f): room(f, 'bkn', (-2.8, -.2, 1.0), 11.5, (-2.4, -.4, 1.0), 10); who(f, 'olsen', 'knead', 'S', -5.6, .95, fps=7); f.g > 866.6 and walk(f, 'farmer', [(5, -2.8), (-2.6, -2.4)], 866.7-861.2, 3.2, clip='sack', rest=('st', 'S')); who(f, 'milo', 'st', 'S', -3.8, .95, talk=False); f.g > 864.9 and tag(f, -5.6, .95, 1.95, 'helping', None, 865-861.2, -40, -50, '#b8f07a'); f.vig()
@at(868.6)
def j19(f):
    f.F = room_bg().copy(); f.pl = None; V = [5, 6, 7, 9, 12, 15, 19, 24, 31, 39, 50, 63]; x, y = 300, 780; f.img(panel(1500, 730, 34, '#12172e', 225), W/2, 470)
    for i, v in enumerate(V): u = eout(seg(f.t, .3+i*.26, .8+i*.26, lin)); h = int(8.2*v*u); h > 4 and f.img(panel(86, h, 12, '#e9a94a', 255), x+i*118, y-40, 1, .5, 1); u > .8 and f.txt(x+i*118, y-40-h-28, str(v), 40, 'fred', '#ffffff'); f.txt(x+i*118, y-8, f'{79+i}', 30, 'fred', '#9fb0e6')
    f.txt(W/2, 150, 'loaves of cure bread every day', 46, 'fred', '#ffd45e')
@at(875.6)
def j20(f): soft(f, 'bkn', (4, 2, 1.2), 7, 14, .85); n = f.t; bust(f, 'nina', .36, .62, i=0, tint=(.75, 1.0, .72) if 0 else None); f.late.append(lambda: sackpic(f, 1290, 960)); f.vig(.45)
def sackpic(f, x, y): f.img(panel(560, 640, 90, '#eadfc6', 255), x, y, 1, .5, 1); f.img(panel(400, 200, 18, '#c9473e', 255), x, y-250, 1); f.txt(x, y-248, 'FLOUR', 110, 'lucky', '#fff6e0'); f.txt(x, y-105, '25 kg', 64, 'fred', '#8a7a5a')
ROWS = [(79, 349, '5:49'), (80, 350, '5:50'), (81, 351, '5:51'), (82, 353, '5:53'), (84, 358, '5:58'), (86, 365, '6:05'), (87, 370, '6:10'), (88, 376, '6:16'), (89, 385, '6:25')]; RT = (878.4, 880.6, 884.2, 887.0, 902.0, 904.9, 907.2, 909.4, 911.4)
@at(877.9)
def j21(f): room(f, 'bkn', (-1, 0, 1), 13); f.tint(.45, .42, .42); art.breadline(f, ROWS, RT); f.nocap = False
@at(888.6)
def j22(f):
    a = f.g < 892.6; window(f, [('nz', 0 if f.t % 3 > .12 else 1), ('wall_c', 0)]+([('osl', 0, lerp(620, 0, ease(f.t/1.3)), 0)] if a else [('osh', 0)]), 1.0 if a else 1.16, 1.10 if a else 1.42, (.5, .5), (.5, .5) if a else (.5, .55), dawn=.22); d = 83+int(clamp((f.g-888.6)/2.0, 0, 0)); f.g > 897.3 and note(f, 1390, 250, 'Not yet.', 96, '#ffffff', 897.4-888.6, f_='fred', st=9); bigclock(f, 250, 200, '6:32', .1, 90, '#ff9dd0'); f.vig(.55)
@at(899.0)
def j23(f): room(f, 'bkn', (-1, 0, 1), 13); f.tint(.45, .42, .42); art.breadline(f, ROWS, RT)
@at(912.0)
def j24(f): window(f, [('nzh', 0 if f.t < 2.6 else 2), ('wall_c', 0), ('osl', 4)], 1.12, 1.30, (.5, .52), (.46, .56), dawn=.25); note(f, 1370, 240, '7 minutes', 110, '#ff9dd0', .1); f.vig(.6)
@at(917.0)
def j25(f):
    room(f, 'bkn', (-.4, -.2, 1.1), 16, (-.6, -.3, 1.1), 13.5); folk(f, 25, 3, skip=(0, 18, 19, 20, 24), clip='st'); who(f, 'olsen', 'knead', 'S', -5.6, .95, fps=8); who(f, 'milo', 'knead', 'S', -4.3, .95, fps=8); who(f, 'june', 'flaskp', 'S', -3.0, -1.7); hud(f, 89, '23:30', 225, 775); f.vig()
@at(925.1)
def j26(f): room(f, 'bkn', (-4.2, -.2, 1.0), 9, (-4.2, -.2, 1.0), 8); who(f, 'teacher', 'knead', 'S', -5.7, .95, fps=8); walk(f, 'farmer', [(2.5, -2.6), (-4.0, -2.2)], 926.5-925.1, 3.2, clip='sack', rest=('st', 'S')) if f.g > 926.5 else None; who(f, 'olsen', 'knead', 'S', -4.3, .95, fps=7); note(f, *f.pt(-5.7, .95, 2.6), 'crack!', 50, '#ffffff', .3, .9, f_='fred', st=6); f.vig()
@at(928.7)
def j27(f): room(f, 'bkn', (2.6, -.8, 1.0), 8.6, (2.6, -.9, .9), 7.4); who(f, 'walter', 'st', 'S', 2.2, -1.2); who(f, 'dog', 'st', "S'", 3.6, -1.7, fps=12); [who(f, f'c{i}', 'st', 'S', .4+i*1.4, .9) for i in range(4)]; f.vig()
@at(930.3)
def j28(f): room(f, 'bkn', (-4.6, 1.4, 1.2), 8.4, (-4.8, 1.6, 1.2), 7.4); who(f, 'mill1', 'st', 'N', -5.4, 1.6); who(f, 'milo', 'scare' if f.g < 933.5 else 'st', "S'", -3.2, 1.0); f.g > 932.3 and bubble(f, *f.pt(-3.2, 1.0, 2.4), 'Careful!', 932.4-930.3, side=1); f.vig()
def dawn(f, c, w, c1=None, w1=None, k=0., e=ease):
    """winter morning: dark picture and day picture mixed"""
    f.bg('bak_xk', c, w, c1, w1, e=e)
    if k > 0: q = Frame(f.g, f.t, f.d); q.bg('bak_xd', c, w, c1, w1, e=e); f.F = np.ascontiguousarray(cv2.addWeighted(f.F, 1-k, q.F, k, 0)); f._k = k
def line_(f, n=62, v=0., k=0., seed=7):
    """the queue: from the door along the street to the square"""
    PT = [(-23.3, 6.3), (-14, 5.6), (-10.5, 5.2), (-4.0, 3.6), (-1, 5.0), (3, 6.6), (22, 7.0), (24, 12)]; L = [math.dist(a, b) for a, b in zip(PT, PT[1:])]; tot = sum(L)
    for i in range(n):
        d = i*1.18-(v*f.t) % 1.18
        if d < 0 or d > tot: continue
        for (a, b), l in zip(zip(PT, PT[1:]), L):
            if d <= l: q = d/l; x, y = a[0]+(b[0]-a[0])*q, a[1]+(b[1]-a[1])*q; break
            d -= l
        c = (i*5+int(v*f.t/1.18)*0+seed) % NC; t = (1+.0*k, 1, 1); f.put(f'z{c}', 'walk' if v else 'st', 'W', x, y+.18*math.sin(i*2.3), 0, int(f.g*7+i) % 8 if v else (1 if ((f.g+i*.7) % 3) < .13 else 0), tint=tuple(lerp(1, 1.7, k) for _ in range(3)))
@at(934.9)
def k1(f): dawn(f, (-17, 6), 44, (-17, 6), 40, .12); line_(f, 62); snow(f, 90, 20, .7); daycard(f, 'DAY 90', None, .05); f.vig(.45)
@at(936.6)
def k2(f): dawn(f, (-22, 6), 24, (-8, 8), 44, .15); line_(f, 62, .9, .15); snow(f, 90, 20, .7); hud(f, 90, '5:45', 225, 775); f.vig(.45)
CT = [(940.9, '6:00'), (943.5, '6:10'), (945.7, '6:20'), (947.9, '6:25'), (949.1, '6:28'), (950.2, '6:30'), (951.5, '6:31')]
@at(940.9)
def k3(f):
    i = max(j for j, (t, s) in enumerate(CT) if f.g >= t-.01); t0, s = CT[i]; lt = f.g-t0; mn = int(s[2:]); left = {0: 45, 10: 34, 20: 22, 25: 14, 28: 7, 30: 3, 31: 1}[mn]
    if i in (0, 2, 4): room(f, 'bkn' if left > 20 else 'bke', (-.2, -.8, 1.0), 9.2, (-.4, -.8, 1.0), 8.6); who(f, 'milo', 'loaf', "W'", -2.45, -.7); w = ('1', '5', '8')[i//2]; z = lt < .55; [who(f, f'z{(j*5+i) % NC}', 'st', 'W', 1.7+j*1.15, -1.0-j*.13) for j in range(4)]; who(f, ('z' if z else 'c')+w, 'st', 'W' if z else 'S', .45, -.9); puff(f, *f.pt(.45, -.9, 1), t0-940.9+.4, 110, (190, 160, 255)); burst(f, *f.pt(.45, -.9, 1.3), t0-940.9+.5, 12, 130)
    elif i in (1, 3): dawn(f, (-20, 5.6), 22, (-19, 5.6), 20, .12+.05*i); line_(f, 40, .9, .2); snow(f, 60, 20, .7)
    else: soft(f, 'bke', (-3, 1, 1.2), 9, 14, .8); bust(f, 'milo_look' if i == 5 else 'milo_scare', .5, 1.+.05*(i-5), tint=(.92, 1, 1.05))
    bigclock(f, 280, 220, s, t0-940.9, 130, '#ffffff' if i < 6 else '#ff9dd0'); f.late.append(lambda: (f.img(panel(420, 118, 26, '#12172e', 225), W-60, 60, 1, 1, 0), f.img(art.loaves(1), W-400, 120, k=1.1), f.txt(W-90, 120, f'{left} left', 62, 'fred', '#ffd45e' if left > 5 else '#ff7a6a', cx=1))); f.vig(.45)
@at(953.4)
def k4(f): room(f, 'bke', (5.0, -1.8, 1.0), 7.6, (5.2, -1.9, 1.0), 6.8); bigclock(f, W/2, 230, '6:32', .1, 170, '#ff9dd0', flash='#ff9dd0'); f.vig(.55)
def crowdin(f, y='W', n=9): [who(f, w, 'st', yw, x, z) for w, yw, x, z in (('c1', 'S', 2.4, .9), ('c5', "S'", 3.7, 1.0), ('c8', 'S', 4.9, .8), ('olsen', "S'", 1.4, 1.7), ('teacher', 'S', 2.9, 2.0), ('farmer', "S'", 4.3, 2.1), ('mill1', 'S', 5.6, 1.9), ('june', 'S', -3.6, 1.9), ('walter', 'S', .7, 2.4))[:n]]
@at(955.2)
def k5(f): room(f, 'bke', (3.0, -1.6, .9), 8.6, (1.2, -1.6, .8), 7.4); crowdin(f); g = f.g > 957.2; walk(f, 'ninaz', [(6.4, -2.4), (1.6, -2.0)], .3, 1.35, rest=('hold', 'W')); walk(f, 'milo', [(-2.4, -.8), (-2.4, 2.3), (-.2, 2.3), (-.2, -1.9)], .5, 2.7, rest=('kneel', "W'")); f.vig(.45)
@at(961.3)
def k6(f): room(f, 'bke', (.7, -2.0, .75), 5.8, (.7, -2.0, .7), 4.9); crowdin(f); who(f, 'milo', 'kneel', "W'", -.15, -1.9); who(f, 'ninaz', 'st' if f.g < 965.6 else 'hold', 'W', 1.55, -2.0); f.vig(.5)
@at(966.9)
def k7(f): thing(f, 'btnz', ('bke', (1, -1.8, 1), 6, 14, .95), 1.04, 1.12); f.vig(.45)
@at(969.1)
def k8(f): soft(f, 'bke', (-3, 1, 1.2), 9, 14, .9); bust(f, 'milo_btn', .5, 1., talk=(969.9, 972.4)); f.vig(.45)
@at(973.0)
def k9(f): soft(f, 'bke', (3, 0, 1.2), 9, 14, .92); t0 = 975.0-973; z = f.t < t0+.15; bust(f, 'ninaz_eat' if z else 'ninap_eat' if f.t < 3.6 else 'ninap_happy', .5, 1., i=(4 if int(f.t*5) % 2 else 0) if f.t < 1.4 else 1 if f.t < 1.7 or 2.6 < f.t < 2.75 else 0); puff(f, W/2, 480, t0, 330, (190, 160, 255), 1.); burst(f, W/2, 480, t0+.1, 26, 560, ((200, 150, 255), (255, 255, 255), (120, 220, 255)), 1., 14); f.vig(.4)
@at(978.1)
def k10(f): room(f, 'bke', (1.6, -.6, 1.0), 8.8, (1.4, -1.4, .9), 6.8); crowdin(f); who(f, 'milo', 'kneel0', "W'", -.15, -1.9); who(f, 'oscar', 'st', "S'", 3.0, -1.1); who(f, 'ninap', 'hips' if f.g > 982.4 else 'st', 'W' if f.g < 980 else 'C', 1.55, -2.0); f.vig(.4)
@at(984.4)
def k11(f): soft(f, 'bke', (3, 0, 1.2), 9, 14, .95); bust(f, 'ninap_hips', .5, 1., talk=(984.4, 987.0)); f.g > 985.2 and note(f, 1530, 260, 'I TOLD YOU!', 110, '#ff9dd0', .8); f.vig(.4)
def back_(f, d, n, z, c=(-14, 5), w=40, c1=None, w1=None): dawn(f, c, w, c1, w1, 1.); mob(f, 'c', n, (-36, -5.6, 5, 6.0), 31, 'happy', ('S', 'C', "S'"), jump=True); snow(f, 60, 20, .7); hud(f, d, None, z, 1000-z); f.vig()
@at(987.9)
def k12(f): back_(f, 91, 60, 368 if f.g > 991 else lerp(288, 368, ease((f.g-990)/1)), w=36, w1=32); f.g > 990.5 and daycard(f, 'DAY 91', None, 990.55-987.9, 1.6)
@at(993.2)
def k13(f): soft(f, 'bak_xd', (-10, 3), 20, 14, .95); bust(f, 'pete', .5, 1., talk=(994.8, 997.4)); f.g > 995.6 and note(f, 1500, 270, "WHERE'S MY\nBICYCLE?", 84, '#ffd45e', 995.7-993.2); f.vig()
@at(997.5)
def k14(f): a = f.g < 1000.3; back_(f, 92 if a else 93, 90 if a else 120, 464 if a else 560, w=38, w1=34); daycard(f, 'DAY 92' if a else 'DAY 93', None, .05 if a else 2.85, 1.6)
@at(1002.8)
def k15(f):
    room(f, 'bkd', (1.8, -1.0, 1.0), 11, (1.2, -1.0, 1.0), 9.4); cut = f.g > 1008.4; z = 'mayorz'; who(f, 'milo', 'point' if f.g > 1007.6 else 'st', 'S' if f.g > 1007.6 else "W'", -2.45, -.7); who(f, 'ninap', 'hips', "S", -2.3, -2.2, talk=(1008.3, 1009.3)); queue(f, ['z4', 'z8', 'z1', 'z6'], 1.75)
    walk(f, z, [(6.2, -2.9), (3.4, -2.6), (.6, -1.8)], 1.9, 1.9, rest=('st', 'W')) if not cut or f.g < 1009.6 else walk(f, z, [(.6, -1.8), (3.4, -2.7), (6.3, -1.6)], 1009.6-1002.8, 2.8, rest=('st', 'W')); bigclock(f, 260, 260, '7:40', .3); f.g > 1008.4 and note(f, W/2, 850, 'NO CUTTING.', 110, '#ff7a6a', 1008.45-1002.8, 1.4); hud(f, 94, None, op=0); f.vig()
@at(1011.0)
def k16(f):
    d = 95 if f.g < 1013.9 else 96 if f.g < 1016.4 else 97 if f.g < 1019.2 else 98; t0 = {95: 1011, 96: 1013.9, 97: 1016.4, 98: 1019.2}[d]; p0, p1 = DAYS[d-1][0], DAYS[d][0]; k = seg(f.t, 0, 9.5, lin); f.bg('town_wd', (0, 5), 104, (0, 6), 84); q = Frame(f.g, f.t, f.d); q.bg('town_sd', (0, 5), 104, (0, 6), 84); f.F = np.ascontiguousarray(cv2.addWeighted(f.F, 1-k, q.F, k, 0)); street(f, max(.002, 1-p1/1000), 330, 41, 1.6, sc=1.25); daycard(f, str(lerp(p0, p1, ease((f.g-t0-.72)/.42)).__round__()) if f.g > t0+.72 else f'DAY {d}', None, t0-1011+(.75 if f.g > t0+.72 else 0), 3.); hud(f, d, None, lerp(p0, p1, ease((f.g-t0-.72)/.42)), 1000-lerp(p0, p1, ease((f.g-t0-.72)/.42))); f.vig()
@at(1021.6)
def k17(f): f.bg('town_sd', (0, 6), 84, (0, 6), 82); street(f, 'c', 200, 41, 1.4, sc=1.25); f.flush(); f.blur(14); f.tint(.7, .7, .7); note(f, W/2, 430, '998?', 330, '#7fd0ff', .05, st=16); f.g > 1024.1 and [f.late.append(lambda i=i: f.img(icn('zom', 150, '#93d95a'), W/2+(i-.5)*220, 740, k=back(clamp((f.g-1024.4-i*.25)/.25)))) for i in range(2) if f.g > 1024.4+i*.25]
@at(1025.8)
def k18(f): room(f, 'lab', (.8, .5, 1.1), 11, (1.2, .8, 1.1), 7.6); who(f, 'kevin', 'st', 'W', 1.35, 1.35); f.g > 1026.6 and tag(f, 1.35, 1.35, 2.6, 'KEVIN', 'day 99. still here.', 1026.7-1025.8, 70, -30); hud(f, 99); f.vig(.4)
@at(1033.7)
def k19(f): room(f, 'lab', (-1.6, .2, 1.0), 12.5, (-1.6, .2, 1.0), 11); who(f, 'kevin', 'st', 'W', 1.35, 1.35); tag(f, -3.0, .6, .2, 'nobody', 'for 3 weeks', .5, 0, -120); f.vig(.45)
@at(1036.9)
def k20(f):
    t0 = 1.35; soft(f, 'lab', (3, 1, 1.2), 8, 14, .95); z = f.t < t0; bust(f, 'kevin' if z else 'kevinh', .5, 1., i=(2 if f.t > .7 else 0) if z else (0, 1, 0, 3)[int(f.t*3) % 4]); puff(f, W/2, 480, t0-.15, 330, (190, 160, 255), 1.); burst(f, W/2, 480, t0, 24, 520, d=1., size=13); f.g > 1039.5 and note(f, 1500, 280, 'YOU WON!', 110, '#ffd45e', 1039.6-1036.9); f.vig()
@at(1041.4)
def k21(f): f.bg('town_sd', (0, 5), 110, (0, 5), 96); street(f, 'c', 260, 43, 1.3, sc=1.2); hud(f, 99, None, 999, 1); f.g > 1045.9 and note(f, W/2, 440, '1 zombie', 200, '#b8f07a', 1045.95-1041.4, 1.5, st=14); f.vig()
@at(1049.4)
def k22(f): soft(f, 'nin_sd', (-41, 5), 16, 14, .95); bust(f, 'garyz', .5, 1.); f.vig()
@at(1051.8)
def k23(f):
    f.bg('nin_sd', (-39, 4.4), 15, (-42, 4.4), 14); x = -33.5-1.35*f.t; walk(f, 'garyz', [(-33.5, 5.0), (-70, 5.0)], 0, 1.35); f.g < 1055.2 and [f.late.append(lambda i=i: f.img(art.loaves(1), *f.pt(-35.5-i*1.9, 5.0, .15), k=f.s/170)) for i in range(5) if -35.5-i*1.9 < x-.3]
    if f.g > 1055.2: who(f, 'c1', 'happy' if 0 else 'st', 'W', x+1.5, 5.6); f.late.append(lambda: f.img(art.loaves(1), *f.pt(x+.45, 5.0, 1.15), k=f.s/190))
    if f.g > 1056.4: who(f, 'ninap', 'eat', "W'", x-1.7, 5.2)
    f.vig()
@at(1058.6)
def k24(f): f.bg('nin_sd', (-42.5, 4.4), 15, (-46, 4.4), 14); walk(f, 'garyz', [(-41.5, 5.0), (-70, 5.0)], 0, 1.3); bigclock(f, W/2, 200, f'DAY {int(lerp(1, 99, ease((f.g-1062.2)/2.2)))} AT WORK', 1062.2-1058.6, 80, '#ffffff'); f.vig()
@at(1065.0)
def k25(f): f.bg('nin_wd', (-39, 4.4), 17, (-41.5, 4.4), 15); walk(f, 'garyz', [(-35.5, 5.2), (-70, 5.2)], 0, 1.2); snow(f, 420, 130, 1.3, 1.2); f.tint(1.0, .95, .92); f.vig(.55)
@at(1068.2)
def k26(f): f.bg('town_wk', (-14, 4), 70, (-18, 4), 56); walk(f, 'garyz', [(-10, 5.2), (-90, 5.2)], 0, 1.4, sc=1.4); snow(f, 260, 60, 1., .9); f.vig(.6)
@at(1071.5)
def k27(f): a = f.g < 1073.1; (f.bg('bkc_sd', (-20.5, 4.6), 15, (-20.5, 4.6), 14), [who(f, w, 'st' if w[0] == 'c' else c, y, x, z) for w, c, y, x, z in (('milo', 'sad', 'S', -22.6, 5.6), ('june', 'think', 'S', -20.8, 5.2), ('mayor', 'sad', "S'", -18.9, 5.5), ('c3', 'st', 'S', -24.4, 5.0), ('c8', 'st', "S'", -17.0, 5.1))]) if a else (soft(f, 'bkc_sd', (-20, 6), 12, 14, .95), bust(f, 'ninap_happy' if f.g > 1074.9 else 'ninap', .5, 1., i=0 if f.g < 1074.9 else 1)); f.vig()
@at(1076.8)
def k28(f):
    if f.g < 1078.9: room(f, 'nrn', (-1.9, 1.6, 1.0), 6.6, (-2.1, 1.7, 1.0), 5.4); who(f, 'ninap', 'happy' if f.g > 1078.2 else 'st', 'W', -1.45, 1.75, i=None); X, Y = f.pt(-2.55, 2.15, .72); f.late.append(lambda: f.img(art.letter(False), X, Y, k=f.s/2300*(1 if f.g > 1078.0 else 0)))
    else: paper(f, art.letter(False), .5, .46, 3, 1.0, 1.06, 2.1, ('nrn', (-2, 2, 1.2), 5, 14, .8))
    f.vig(.4)
@at(1079.7)
def k29(f): f.bg('mbx_ss', (-13.3, 5.0, .8), 9.4, (-12.9, 5.0, .8), 7.4); walk(f, 'ninap', [(-16.4, 5.2), (-13.6, 4.9)], 0, 2.6, rest=('mail' if f.t < 2.0 else 'happy', 'E' if f.t < 2.0 else 'S')); f.vig(.45)
# ================================================================ day 100
TOWN100 = dict(area=(-37, -5.8, 2, 3.0))
def all_(f, clip='st', jump=False, n=190, yaws=("S'", 'W', 'C', 'S'), seed=51, **k):
    mob(f, 'c', n, (-38, -6.0, 3, 2.6), seed, clip, yaws, jump=jump, **k); [who(f, w, c if not jump else ('happy' if w not in ('olsen', 'teacher', 'farmer') else 'st'), y, x, z, bob=.18*abs(math.sin(f.g*8+x)) if jump else 0) for w, c, y, x, z in (('milo', 'st', 'S', -22.6, 6.1), ('oscar', 'st', 'S', -20.9, 5.6), ('june', 'st', "S'", -24.6, 5.7), ('walter', 'st', 'S', -18.9, 6.0), ('mayor', 'st', "S'", -16.9, 5.6), ('olsen', 'st', 'S', -26.4, 5.4), ('kevinh', 'st', "S'", -14.9, 6.0))]
@at(1082.3)
def l0(f): f.bg('bak_sd', (-18, 4), 44, (-18, 3.6), 40); all_(f); who(f, 'ninap', 'st', 'C', -21.8, 4.6); daycard(f, 'DAY 100', None, .05); f.vig()
@at(1084.0)
def l1(f):
    f.bg('bak_sd', (-18, 3), 40, (-19, 3), 30); all_(f); who(f, 'ninap', 'st', 'C', -21.8, 4.6); L = [(1090.3, '9:30'), (1092.4, '9:35'), (1094.6, '9:40')]; q = [x for x in L if f.g >= x[0]]
    if q: bigclock(f, W/2, 200, q[-1][1], q[-1][0]-1084, 130)
    hud(f, 100, None, 999, 1); f.vig()
@at(1098.4)
def l2(f): f.bg('bkc_sd', (-22, 3), 19, (-23, 3), 17); all_(f, seed=52); who(f, 'ninap', 'happy' if f.t > .6 else 'st', 'W', -21.8, 4.6); bigclock(f, W/2, 200, '9:42', .1, 150, '#b8f07a', flash='#b8f07a'); f.vig()
@at(1099.9)
def l3(f): f.bg('nin_sd', (-38, 4.2), 19, (-40, 4.6), 15); walk(f, 'garyz', [(-48.5, 5.0), (-10, 5.0)], .1, 1.5); f.vig()
@at(1103.2)
def l3b(f): soft(f, 'nin_sd', (-41, 5), 16, 14, .95); bust(f, 'garyz', .5, 1.); f.vig()
@at(1105.6)
def l4(f): f.bg('sch_sd', (-31, 42), 27, (-29, 42), 25); walk(f, 'garyz', [(-37, 41.4), (-10, 41.4)], 0, 2.6); tag(f, -31, 46, 5, 'SCHOOL', None, .05, 0, -70) if 0 else None; f.vig()
@at(1106.8)
def l5(f): f.bg('hal_sd', (13, 43), 26, (15, 43), 24); walk(f, 'garyz', [(6, 41.6), (30, 41.6)], 0, 2.6); f.vig()
@at(1108.8)
def l6(f): f.bg('bak_sd', (-23, 3.6), 24, (-19, 3.8), 20); mob(f, 'c', 130, (-40, -6.2, 0, 2.0), 51, 'st', ('N', "S'", 'W')); [who(f, w, 'st', y, x, z) for w, y, x, z in (('milo', 'W', -15.0, 5.6), ('oscar', 'W', -13.3, 5.4), ('june', "S'", -11.8, 5.6), ('ninap', 'W', -15.3, 4.2))]; walk(f, 'garyz', [(-28.5, 5.0), (-18.2, 5.0)], 0, 2.9, rest=('st', 'E')); f.vig()
GX, MX = -17.9, -15.0
def meet(f, g, gy, i=None, milo=('st', 'W'), nina=('st', 'W')): mob(f, 'c', 100, (-38, -6.4, 0, 1.6), 53, 'st', ('N', "S'", 'W')); who(f, 'milo', *milo, MX, 5.5); who(f, 'ninap', *nina, MX-.2, 4.2); who(f, 'oscar', 'st', 'W', MX+1.7, 5.3); who(f, 'garyz', g, gy, GX, 5.0, i=i)
@at(1111.7)
def l7(f): f.bg('bkc_sd', (-16.6, 4.6, .4), 12, (-16.5, 4.8, .5), 9.4); meet(f, 'st' if f.g < 1114.6 else 'bag' if f.g < 1116.4 else 'letter', "W'" if f.g < 1112.6 else 'S', 0); f.vig()
@at(1118.0)
def l8(f): paper(f, art.letter(False), .5, .47, 3, 1.0, 1.1, 0, ('bkc_sd', (-22, 5), 12, 14, .9)); f.vig(.4)
@at(1121.7)
def l9(f): soft(f, 'bkc_sd', (-19, 7), 12, 14, .95); bust(f, 'milo_read', .5, 1.); f.vig(.4)
@at(1124.3)
def l10(f): paper(f, art.letter(True), .5, .47, -2, .92, 1.0, 0, ('bkc_sd', (-22, 5), 12, 14, .85)); f.nocap = True; f.vig(.4)
@at(1129.4)
def l11(f): a = f.g < 1131.1; (f.bg('bkc_sd', (-16.5, 4.8, .5), 9.2, (-16.5, 4.8, .5), 8.4), meet(f, 'st', 'S', None, ('give', 'W'), ('st', 'W'))) if a else (soft(f, 'bkc_sd', (-25, 6), 12, 14, .95), bust(f, 'garyz_eat', .5, 1., i=(0, 4, 0, 1)[min(3, int((f.g-1131.1)*3))])); f.vig(.4)
@at(1132.6)
def l12(f): f.bg('bak_sd', (-17, 3.4), 24, (-17, 3.4), 21); meet(f, 'eat', 'S', 1); f.vig(.45)
@at(1133.9)
def l13(f): soft(f, 'bkc_sd', (-19, 6), 12, 14, .95); bust(f, 'ninap_wave', .5, 1., fps=10); f.vig(.4)
@at(1137.4)
def l14(f): soft(f, 'bkc_sd', (-25, 6), 12, 14, .98); t0 = 1138.75-1137.4; z = f.t < t0; (bust(f, 'garyz_wave', .5, 1., fps=7) if f.t > .75 and z else bust(f, 'garyz', .5, 1.) if z else bust(f, 'gary_wave', .5, 1., fps=11)); puff(f, W/2, 480, t0-.15, 330, (190, 160, 255), 1.); burst(f, W/2, 480, t0, 28, 600, d=1., size=14); f.vig(.35)
@at(1139.8)
def l15(f): f.bg('bak_sd', (-19, 3.4), 30, (-17, 4), 42); all_(f, 'happy', True, yaws=('S', 'C', "S'")); who(f, 'ninap', 'happy', 'C', -16.0, 4.3, bob=.2*abs(math.sin(f.g*9))); who(f, 'gary', 'wave', 'C', -17.9, 4.5); confetti(f, .1, 260); hud(f, 100, None, 1000, 0); note(f, W/2, 300, '1,000 people. 0 zombies.', 110, '#ffd45e', .3) if f.g > 1140 else None; f.nocap = f.g > 1140; f.vig()
@at(1143.1)
def m1(f): f.F = room_bg().copy(); f.pl = None; f.img(art.towns(200, f.g > 1146.2), W/2, H*.45, k=lerp(1.08, 1.14, f.u)); f.g > 1146.2 and note(f, W/2, 910, '35 towns made it', 80, '#ffd45e', 1146.4-1143.1) if 0 else None
@at(1151.6)
def m2(f): room(f, 'lab', (-2.6, 0, 1.0), 9.4, (-2.6, 0, 1.0), 8.8); who(f, 'june', 'flask', 'S', -3.3, -1.7); f.vig(.45)
@at(1153.6)
def m3(f): f.bg('bak_wk', (-20, 6), 30, (-20.4, 7.5), 18); snow(f, 160); f.vig(.55)
@at(1156.0)
def m4(f): f.bg('bak_so', (-20, 6), 34, (-20.4, 7.5), 22); hud(f, 101, '4:00', 1000, 0); f.vig(.6)
@at(1162.0)
def m5(f): f.bg('bak_so', (-20.4, 7.5, 2), 22, (-20.4, 8.5, 3.4), 14); [note(f, *f.pt(-18.7+i*.7, 8, 5.2+(f.t*.55+i*.45) % 1.8), 'Z', 70+i*16, '#bfd4ff', .2+i*.3, f_='fred', st=6) for i in range(4)]; f.vig(.6)
@at(1166.6)
def m6(f): f.bg('bak_sd', (-20.4, 6), 26, (-17, 4), 42); long_(f); bigclock(f, W/2, 200, '10:00', .1, 130); f.vig()
def long_(f, t=0.):
    mob(f, 'c', 60, (-37, -6, 3, -3.4), 61, 'st', ('N', "S'", 'W')); PT = [(-23.3, 6.2), (-14, 5.6), (-10.5, 5.2), (-4.0, 3.6), (-1, 5.0), (3, 6.6)]; L = [math.dist(a, b) for a, b in zip(PT, PT[1:])]
    N_ = ['olsen', 'c2', 'mill1', 'mill2', 'mill3', 'ninap', 'oscar', 'c5', 'pete', 'c8', 'farmer', 'teacher', 'c1', 'kevinh', 'c10', 'gary', 'c4', 'c7', 'june', 'c0', 'mayor']
    for i, w in enumerate(N_):
        d = i*1.28
        for (a, b), l in zip(zip(PT, PT[1:]), L):
            if d <= l: q = d/l; x, y = a[0]+(b[0]-a[0])*q, a[1]+(b[1]-a[1])*q; break
            d -= l
        who(f, w, 'st', 'W', x, y); f._m = (x, y)
@at(1172.6)
def m7(f): f.bg('bak_sd', (-19, 4.6), 26, (-6, 4.4), 22); long_(f); f.vig()
@at(1177.2)
def m8(f): f.bg('bak_sd', (-3.0, 4.6, .5), 15, (1.2, 7.7, 0), 9.8); long_(f); tag(f, *f._m, 2.4, 'THE MAYOR', '(at the very back)', .5, 0, -34); f.vig()
@at(1180.0)
def m9(f): f.bg('town_sd', (0, 5), 84, (0, 5), 112); street(f, 'c', 220, 71, 1.4, sc=1.2); note(f, W/2, 330, 'WHAT HAPPENS NEXT?', 130, '#ffffff', .4, st=13); note(f, W/2, 490, 'tell me in the comments', 70, '#ffd45e', 2.6, f_='fred', st=9); f.vig()
@at(1184.2)
def m10(f): soft(f, 'nin_sd', (-41, 5), 16, 14, .95); bust(f, 'gary_wave', .5, 1.02, fps=11); f.fade(seg(f.t, 4.0, 5.0)); f.vig()
END = 1189.4
SH.sort(key=lambda a: a[0]); ST = [a for a, _ in SH]
CAPS = None
def frame(g):
    """the picture at film time g"""
    global CAPS
    import bisect
    if CAPS is None: CAPS = Caps(os.environ.get('CUE', HERE+'/cue.json'))
    i = max(0, bisect.bisect_right(ST, g+1e-6)-1); a, fn = SH[i]; b = ST[i+1] if i+1 < len(ST) else END; f = Frame(g, g-a, b-a, CAPS.words[max(0, 0):]); f.fnn = fn.__name__; fn(f); f.flush()
    for l in f.late: l()
    f.flush()
    if not f.nocap: CAPS.draw(f)
    f.flush(); return f.F
if __name__ == '__main__':
    if sys.argv[1] == 'still':
        for t in sys.argv[3:]:
            try: cv2.imwrite(f'{sys.argv[2]}/s{float(t):07.1f}.jpg', frame(float(t)), [1, 90])
            except Exception as e: import traceback; print('FAIL', t, traceback.format_exc().strip().split('\n')[-1], [l.strip() for l in traceback.format_exc().split('\n') if 'film.py' in l][-1:])
    else:
        a, b, out = float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]; n0, n1 = round(a*FPS), round(b*FPS); crf = os.environ.get('CRF', '20')
        p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-preset', os.environ.get('PRE', 'veryfast'), '-crf', crf, '-threads', os.environ.get('XT', '1'), '-g', '60', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', out+'.part.mp4'], stdin=subprocess.PIPE)
        for n in range(n0, n1): p.stdin.write(cv2.cvtColor(frame(n/FPS), cv2.COLOR_BGR2RGB).tobytes())
        p.stdin.close(); p.wait(); p.returncode == 0 and os.replace(out+'.part.mp4', out); print('ok', out)
