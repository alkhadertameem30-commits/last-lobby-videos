"""Covers for the long video. python cover.py outdir"""
from film import *
def rim(im, w=9, col=(255, 255, 255)):
    """white line around a cut-out"""
    h, d = im.shape[:2]; q = cv2.copyMakeBorder(im, w*2, w*2, w*2, w*2, cv2.BORDER_CONSTANT, value=(0, 0, 0, 0)); a = q[..., 3]; k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2*w+1, 2*w+1)); m = cv2.GaussianBlur(cv2.dilate(a, k), (0, 0), 1.2).astype(np.float32)/255; ia = 1-a.astype(np.float32)/255; o = q.astype(np.float32)
    for c in range(3): o[..., c] = q[..., c]+col[c]*m*ia
    o[..., 3] = np.maximum(q[..., 3], m*255); return np.ascontiguousarray(o.clip(0, 255).astype(np.uint8))
def cut(n, i=0, fl=False):
    k, fw, fh, ax, HH = json.load(open(f'{SP}/b.{n}.json')); im = premul(cv2.imread(f'{SP}/b.{n}.webp', -1))[:, i*fw:(i+1)*fw]; return np.ascontiguousarray(im[:, ::-1] if fl else im)
def big_(f, im, x, h, base=H+30, rot=0, w=9): k = h/im.shape[0]; q = rim(cv2.resize(im, None, fx=k, fy=k, interpolation=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC), w); sh = np.zeros_like(q); sh[..., 3] = (cv2.GaussianBlur(q[..., 3], (0, 0), 16)*.55).astype(np.uint8); f.img(sh, x+16, base+18, 1, .5, 1); f.img(q, x, base+w*2, 1, .5, 1)
def T(f, x, y, s, z, c, st=18, stc='#10142a', rot=0, op=1.):
    a = label(s, 'lucky', z, c, st, stc, 0, 20)
    if rot: h, w = a.shape[:2]; M = cv2.getRotationMatrix2D((w/2, h/2), rot, 1); d = int(abs(math.sin(math.radians(rot)))*w); M[1, 2] += d/2; a = np.ascontiguousarray(cv2.warpAffine(a, M, (w, h+d), flags=cv2.INTER_LINEAR))
    f.img(a, x, y, op)
def c1():
    f = Frame(3., 1., 3.); f.bg('bak_bk', (-17, 5.5), 31); mob(f, 'z', 110, (-38, -5.5, 4, 5.8), 5, 'walk', ('E', 'W', 'S', 'N'), sc=1.25); f.flush(); f.F = cv2.convertScaleAbs(f.F, alpha=1.55, beta=6); f.tint(1.06, 1.0, .98); f.vig(.55); big_(f, cut('garyz', 0), 480, 1040); T(f, 1330, 235, '1 ZOMBIE', 250, '#a8f060', rot=3); T(f, 1330, 500, 'VS 1,000', 215, '#ffffff', rot=3); T(f, 1330, 720, 'PEOPLE', 215, '#ffffff', rot=3); f.img(panel(560, 150, 30, '#e8402f', 255, '#ffffff', 9), 1330, 930); T(f, 1330, 958, '100 DAYS', 118, '#ffffff', 0); return f.F
def c4():
    f = Frame(3., 1., 3.); f.bg('bak_bk', (-17, 5.5), 31); mob(f, 'z', 130, (-38, -5.5, 6, 5.8), 5, 'walk', ('E', 'W', 'S', 'N'), sc=1.3); f.flush(); f.F = cv2.convertScaleAbs(f.F, alpha=1.75, beta=8); f.tint(1.06, 1.0, .98); f.vig(.5); big_(f, cut('garyz', 0), 480, 1040); T(f, 1330, 215, '1 ZOMBIE', 262, '#a8f060', rot=3); T(f, 1330, 480, 'VS 1,000', 222, '#ffffff', rot=3); T(f, 1330, 700, 'PEOPLE', 222, '#ffffff', rot=3); big_(f, cut('milo_scare', 2), 1690, 440); f.img(panel(500, 140, 30, '#e8402f', 255, '#ffffff', 9), 1200, 945); T(f, 1200, 971, '100 DAYS', 106, '#ffffff', 0); return f.F
def c2():
    f = Frame(3., 1., 3.); f.bg('town_ad', (2, 8), 86); street(f, 'z', 700, 5, .5, sc=1.9); f.flush(); f.F = cv2.convertScaleAbs(f.F, alpha=1.08); f.vig(.6); big_(f, cut('garyz', 2), 430, 1000); big_(f, cut('ninap', 4, True), 1560, 800); T(f, 960, 215, '1 ZOMBIE', 270, '#a8f060'); T(f, 1000, 440, '1,000 PEOPLE', 170, '#ffffff'); f.img(panel(520, 146, 30, '#e8402f', 255, '#ffffff', 9), 985, 930); T(f, 985, 956, '100 DAYS', 112, '#ffffff', 0); return f.F
def c3():
    f = Frame(3., 1., 3.); f.bg('bak_ad', (-14, 4), 34); mob(f, 'z', 130, (-36, -5.8, 6, 6.2), 5, 'st', ('S', 'C', "S'"), sc=1.35); f.flush(); f.blur(3); f.tint(.86, .92, .90); f.vig(.55); big_(f, cut('garyz_wave', 1), 520, 1060); T(f, 1360, 210, 'DAY 1', 280, '#ffffff'); T(f, 1360, 500, '1 ZOMBIE', 240, '#a8f060'); T(f, 1360, 760, 'DAY 100', 230, '#ffd23c'); T(f, 1360, 960, '???', 200, '#ff6a5a'); return f.F
if __name__ == '__main__':
    for n in sys.argv[2:] or ('c1', 'c2', 'c3', 'c4'):
        try: a = cv2.resize(globals()[n](), (1280, 720), interpolation=cv2.INTER_AREA); cv2.imwrite(f'{sys.argv[1]}/{n}.jpg', a, [1, 93])
        except Exception as e: import traceback; print(n, traceback.format_exc()[-300:])
