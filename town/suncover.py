"""Covers for the sun film. python suncover.py outdir"""
from sun import *
from cover import cut, big_, T as TX
from sunlib import _ice
def b1():
    """left half: day and sun. right half: ice"""
    f = Frame(3., 1., 3.); f.bg('sq_ad', (14, 14, 0), 34); aud(f, 'c', 40); f.flush(); A = cv2.convertScaleAbs(f.F, alpha=1.08); g = Frame(3., 1., 3.); g.bg('sq_cs', (14, 14, 0), 34); [popc(g, f'k{(i*5) % 12}', 'st', ('S', 'C', "S'")[i % 3], 4+i*2.4, 9.0+1.6*(i % 3)) for i in range(9)]; snow(g, 260, 30, .8, 1.4); g.flush(); B = cv2.convertScaleAbs(g.F, alpha=1.15); m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.array([[W//2+70, 0], [W, 0], [W, H], [W//2-70, H]], np.int32)], 255, cv2.LINE_AA); m3 = cv2.merge([m]*3); f.F = np.ascontiguousarray(np.where(m3 > 127, B, A)); f.pl = None; cv2.line(f.F, (W//2+70, 0), (W//2-70, H), (255, 255, 255), 14, cv2.LINE_AA); return f
def c1():
    f = b1(); sunp(f, 330, 260, 175, 1); im = cut('ninap_happy'); big_(f, im, 480, 760); big_(f, cut('mayor_st'), 1440, 1010); f.flush(); f.img(_ice(640, 1100), 1440, 60, .95, .5, 0); TX(f, 960, 150, 'NO SUN', 270, '#ffd23c', rot=2); f.img(panel(600, 160, 30, '#e8402f', 255, '#ffffff', 9), 960, 965); TX(f, 960, 995, '100 DAYS', 126, '#ffffff', 0); return f.F
def c2():
    f = Frame(3., 1., 3.); sky(f, 0, 60); sunp(f, 1330, 520, 380, 0); s = _sunhalf(f); f.vig(.3); big_(f, cut('garyw_l'), 470, 1040); TX(f, 1330, 190, 'NO SUN', 270, '#ffd23c', rot=3); f.img(panel(640, 170, 30, '#e8402f', 255, '#ffffff', 9), 1330, 925); TX(f, 1330, 957, '100 DAYS', 134, '#ffffff', 0); return f.F
def _sunhalf(f): f.F = f.F
def c3():
    """the switch: sun on / sun off"""
    f = Frame(3., 1., 3.); f.bg('town_cw', (0, 10), 60); snow(f, 260, 30, .8, 1.5); f.flush(); f.F = cv2.convertScaleAbs(f.F, alpha=1.25, beta=6); f.vig(.45); sunp(f, 1420, 330, 250, 0); big_(f, cut('mayor_st'), 430, 1050); f.flush(); f.img(_ice(700, 1120), 430, 40, .95, .5, 0); TX(f, 1300, 330, 'SUN: OFF', 235, '#ffffff', rot=3); f.img(panel(680, 190, 34, '#e8402f', 255, '#ffffff', 9), 1300, 640); TX(f, 1300, 676, '100 DAYS', 150, '#ffffff', 0); big_(f, cut('ninaw'), 1680, 430); return f.F
if __name__ == '__main__':
    for n in ('c1', 'c2', 'c3'):
        try: a = cv2.resize(globals()[n](), (1280, 720), interpolation=cv2.INTER_AREA); cv2.imwrite(f'{sys.argv[1]}/{n}.jpg', a, [1, 92])
        except Exception as e: import traceback; print(n, traceback.format_exc()[-400:])
