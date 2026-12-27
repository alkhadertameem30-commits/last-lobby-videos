"""furniture from the older films"""
from base import *
pi = math.pi
def bed(c='#3f7fc4', c2='#ffffff'):
    """head at +Y, 2.0 wide 3.4 long, mattress top at .82"""
    B = Batch('bed'); w = wood('#8a5a35'); B.box(w, (0, 1.75, .85), (2.2, .14, 1.7), bevel=.05, seg=3); B.box(w, (0, -1.75, .5), (2.2, .12, 1.0), bevel=.05, seg=3); [B.box(w, (q*1.05, 0, .48), (.1, 3.4, .22), bevel=.03) for q in (-1, 1)]; [B.box(w, (q*1.0, r*1.7, .2), (.14, .14, .4), bevel=.03) for q in (-1, 1) for r in (-1, 1)]; B.box(plain('#f3f0e6', .9, grain=.3), (0, 0, .66), (2.0, 3.36, .3), bevel=.09, seg=4); return B.done()
def pillow(c='#ffffff'): B = Batch('pil'); B.box(plain(c, .95, grain=.3), (0, 0, 0), (1.0, .62, .24), bevel=.11, seg=5); return B.done()
def blanket(c='#3f7fc4'): B = Batch('bla'); m = plain(c, .95, grain=.5); B.box(m, (0, -.45, 0), (2.12, 2.4, .16), bevel=.07, seg=4); [B.box(m, (q*1.05, -.45, -.2), (.08, 2.3, .5), bevel=.035, seg=3) for q in (-1, 1)]; B.box(plain('#ffffff', .95, grain=.4), (0, .68, .03), (2.14, .3, .17), bevel=.07, seg=4); [B.cyl(plain('#ffd34d', .8), (x, y, .085), .13, .012, n=5, smooth=False) for x, y in ((-.6, .2), (.1, -.2), (.65, .25), (-.3, -.8), (.5, -1.0))]; return B.done()
def teddy():
    B = Batch('ted'); m = plain('#b07a45', .95, grain=.6); l = plain('#e3bd8a', .95, grain=.5); k = plain('#1c120c', .2)
    B.box(m, (0, 0, .28), (.46, .34, .46), bevel=.13, seg=5); B.box(l, (0, -.13, .27), (.28, .12, .30), bevel=.05, seg=4); B.box(m, (0, -.02, .70), (.52, .42, .44), bevel=.15, seg=5); [B.ball(m, (q*.23, 0, .92), .11, (1, .6, 1), sub=3) for q in (-1, 1)]; [B.ball(l, (q*.23, -.05, .92), .065, (1, .5, 1), sub=2) for q in (-1, 1)]; B.box(l, (0, -.22, .62), (.22, .12, .17), bevel=.05, seg=4); B.ball(k, (0, -.29, .665), .035, (1.3, .7, 1), sub=2)
    [B.cyl(plain(c, .4), (q*.13, -.235, .76), .05, .03, (pi/2, 0, 0), n=20) for q, c in ((-1, '#2f7fc4'), (1, '#1c120c'))]; [B.box(m, (q*.29, -.04, .34), (.16, .18, .34), (0, q*-.35, 0), bevel=.07, seg=4) for q in (-1, 1)]; [B.box(m, (q*.14, -.14, .08), (.18, .32, .17), bevel=.07, seg=4) for q in (-1, 1)]; B.box(plain('#d8353f', .6), (0, -.17, .49), (.24, .08, .10), bevel=.03); return B.done()
