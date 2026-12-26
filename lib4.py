"""Shared by films 4-8: word cues, extra props, a base stage that reuses the school and the town."""
import film2, film3
from film3 import *
from film3 import kitch as _k
def extra1(n):
    """summer townspeople: caps, no scarves"""
    R = random.Random(int(n[1:])*17+3); k = dict(skin=R.choice(['#f2cfa6', '#c98f62', '#8a5636', '#e8b98a']), hair=R.choice(['#6b3a1e', '#1f1a1c', '#e9c25a', '#a34a28', '#8a8d94']), style=R.choice(['spiky', 'side', 'pony', 'bun', 'pigtails', 'short', 'long']), top=R.choice(['#c9473e', '#3f8fc4', '#4f9a54', '#8a5bb0', '#ef8a3c', '#2f9a94', '#d6a53a']), legs=R.choice(['#3a4a6b', '#4a3a30', '#444a5a']))
    if int(n[1:]) % 4 == 1: k['hat'] = ('cap', R.choice(['#d8434f', '#4f9a54', '#3f7fb5'])); k['style'] = 'short'
    return Actor(n, scale=.8, stripes=R.choice([None, '#ffffff', None]), **k)
class G: S = None; W = []; T = []
def norm(x): return re.sub(r"[^a-z0-9' ]", '', x.lower().replace('’', "'"))
import re
def load(n):
    import capt; G.W = [[w[0], w[1], w[2]] for w in capt.words(n)]; G.T = [norm(w[0]).strip() for w in G.W]
def span(p, nth=0):
    q = norm(p).split(); c = [i for i in range(len(G.T)) if G.T[i:i+len(q)] == q]
    if len(c) <= nth: raise KeyError(f'cue not found: {p} #{nth}')
    return G.W[c[nth]][1], G.W[c[nth]+len(q)-1][2]
def cue(p, nth=0): return span(p, nth)[0]
def said(p, nth=0): a, b = span(p, nth); return a-.03 <= G.S.gt <= b+.05
def since(p, nth=0): return G.S.gt-cue(p, nth)
def timeline(L, lead=.09): return [((x if not isinstance(x, str) else max(0, cue(*x.split('#')[:1], int(x.split('#')[1]) if '#' in x else 0)-lead)) if not isinstance(x, tuple) else cue(x[0])+x[1], f) for x, f in L]
def finish(S_, n, L, tail=2.2):
    G.S = S_; film3.S = S_; film2.S = S_; S_.shots = [(a, wrap(f)) for a, f in timeline(L)]; S_.shots[0] = (0, S_.shots[0][1]); S_.end = round((G.W[-1][2]+tail)*30)/30; S_.words = [[a, b, c] for a, b, c in G.W]
    for a, b in zip(S_.shots, S_.shots[1:]): assert b[0] > a[0]+.25, (a, b)
    return S_
def dim(k): 
    for l in ('key', 'top', 'hang', 'winl', 'fr'): 
        if l in G.S.lights: G.S.lights[l].data.energy *= k
def V3(a): return Vector(a)
def wear(prop, a, off=(0, -.33, .52), sc=1., rot=(0, 0, 0)):
    upd(); m = a.torso.matrix_world; p = m @ Vector(off); e = m.to_euler(); return G.S.O(prop, tuple(p), (e[0]+rot[0], e[1]+rot[1], e[2]+rot[2]), sc*a.scale)
def onhead(prop, a, off=(0, 0, .8), sc=1., rot=(0, 0, 0)):
    upd(); m = a.head.matrix_world; p = m @ Vector(off); e = m.to_euler(); return G.S.O(prop, tuple(p), (e[0]+rot[0], e[1]+rot[1], e[2]+rot[2]), sc*a.scale)
def lights(st):
    for n, k, c, z in (('key', 'AREA', '#fff0dc', 1.8), ('hang', 'POINT', '#ffdcae', .15), ('winl', 'AREA', '#fff3dd', 2.4), ('top', 'AREA', '#fff6e8', 5.), ('fr', 'AREA', '#dff0ff', .7)): st.lights[n] = st.light(k, (0, 0, 0), 0, hexc(c)[:3], z)
def worlds(st): st.world('day', '#3f8fdc', '#d6ecf8', .85, clouds=1); st.world('sunset', '#5a6fb0', '#ffb066', .75, clouds=1); st.world('in', '#dfe9f2', '#fff4e2', .55); st.world('morn', '#6fa8e0', '#ffd9a8', .8, clouds=1); st.world('night', '#070c22', '#25356a', .5, stars=.8)
def finnA(name='finn', **k):
    d = dict(skin=FS, hair='#6b3a1e', style='spiky', top='#ffffff', sleeve='#3f86c9', legs='#4a5f8f', scale=.80, belt='#6b3a1e', shoes='#d8434f'); d.update(k); return Actor(name, **d)
def maker(extra={}):
    def mk(n):
        if n in extra: return extra[n]()
        if n == 'finn': return finnA()
        a = cast(n, False) if n[0] != 'x' else extra1(n)
        if n[0] == 'x': a.scale = .76+.02*(int(n[1:]) % 4)
        return a
    return mk
def kid(n, x, y, yaw=0, t=0, mode='idle', e=None, m=None, z=0, **k):
    """place, pose and face in one go"""
    a = P(n); h = abs(math.sin(t*6.5+len(n)+x)); a.at(x, y, yaw, z+(.18*h if mode == 'cheer' else 0))
    if mode == 'cheer': a.pose(ls=(2.6+.2*h, .25), rs=(2.6-.2*h, .25), le=.2, re=.2, head=(-.1, 0, .08*math.sin(t*5+x)))
    elif mode == 'idle': a.idle(t, x, **k)
    elif mode == 'walk': a.walk(t, **k)
    elif mode == 'run': a.walk(t, k.pop('speed', 2.6), run=True, **k)
    elif mode == 'sit': a.sit(t, x, **k)
    a.face(e or ('happy' if mode == 'cheer' else 'open'), m or ('grin' if mode == 'cheer' else 'smile')); return a
def medal(c='#f2b92e'):
    B = Batch('medal'); r = plain('#d8353f', .7); [B.box(r, (q*.13, .02, .24), (.09, .02, .56), (0, q*-.42, 0), bevel=.004) for q in (-1, 1)]; B.cyl(plain(c, .22, .85), (0, -.03, -.08), .17, .05, (pi/2, 0, 0), n=40, bevel=.012); B.cyl(plain('#fff0b0', .3, .6), (0, -.06, -.08), .11, .02, (pi/2, 0, 0), n=32); o = B.done(); text('1', .17, '#a8741a', (0, -.075, -.08), parent=o, extrude=.004); return o
def bed(c='#3f7fc4', c2='#ffffff'):
    """head at +Y, 2.0 wide 3.4 long, mattress top at .82"""
    B = Batch('bed'); w = wood('#8a5a35'); B.box(w, (0, 1.75, .85), (2.2, .14, 1.7), bevel=.05, seg=3); B.box(w, (0, -1.75, .5), (2.2, .12, 1.0), bevel=.05, seg=3); [B.box(w, (q*1.05, 0, .48), (.1, 3.4, .22), bevel=.03) for q in (-1, 1)]; [B.box(w, (q*1.0, r*1.7, .2), (.14, .14, .4), bevel=.03) for q in (-1, 1) for r in (-1, 1)]; B.box(plain('#f3f0e6', .9, grain=.3), (0, 0, .66), (2.0, 3.36, .3), bevel=.09, seg=4); return B.done()
def pillow(c='#ffffff'): B = Batch('pil'); B.box(plain(c, .95, grain=.3), (0, 0, 0), (1.0, .62, .24), bevel=.11, seg=5); return B.done()
def blanket(c='#3f7fc4'): B = Batch('bla'); m = plain(c, .95, grain=.5); B.box(m, (0, -.45, 0), (2.12, 2.4, .16), bevel=.07, seg=4); [B.box(m, (q*1.05, -.45, -.2), (.08, 2.3, .5), bevel=.035, seg=3) for q in (-1, 1)]; B.box(plain('#ffffff', .95, grain=.4), (0, .68, .03), (2.14, .3, .17), bevel=.07, seg=4); [B.cyl(plain('#ffd34d', .8), (x, y, .085), .13, .012, n=5, smooth=False) for x, y in ((-.6, .2), (.1, -.2), (.65, .25), (-.3, -.8), (.5, -1.0))]; return B.done()
def onwrist(prop, a, side='r', z=-.33, sc=1.):
    upd(); m = a.J[side][1].matrix_world; p = m @ Vector((0, 0, z)); return G.S.O(prop, tuple(p), tuple(m.to_euler()), sc*a.scale)
def glassy(h='#dff2fa', a=.16):
    k = ('gl', h, a)
    if k not in MATS: n = N('gl'+h); n.b.inputs['Base Color'].default_value = hexc(h); n.b.inputs['Alpha'].default_value = a; n.rough(.05); n.m.surface_render_method = 'BLENDED'; MATS[k] = n.m
    return MATS[k]
def teddy():
    B = Batch('ted'); m = plain('#b07a45', .95, grain=.6); l = plain('#e3bd8a', .95, grain=.5); k = plain('#1c120c', .2)
    B.box(m, (0, 0, .28), (.46, .34, .46), bevel=.13, seg=5); B.box(l, (0, -.13, .27), (.28, .12, .30), bevel=.05, seg=4); B.box(m, (0, -.02, .70), (.52, .42, .44), bevel=.15, seg=5); [B.ball(m, (q*.23, 0, .92), .11, (1, .6, 1), sub=3) for q in (-1, 1)]; [B.ball(l, (q*.23, -.05, .92), .065, (1, .5, 1), sub=2) for q in (-1, 1)]; B.box(l, (0, -.22, .62), (.22, .12, .17), bevel=.05, seg=4); B.ball(k, (0, -.29, .665), .035, (1.3, .7, 1), sub=2)
    [B.cyl(plain(c, .4), (q*.13, -.235, .76), .05, .03, (pi/2, 0, 0), n=20) for q, c in ((-1, '#2f7fc4'), (1, '#1c120c'))]; [B.box(m, (q*.29, -.04, .34), (.16, .18, .34), (0, q*-.35, 0), bevel=.07, seg=4) for q in (-1, 1)]; [B.box(m, (q*.14, -.14, .08), (.18, .32, .17), bevel=.07, seg=4) for q in (-1, 1)]; B.box(plain('#d8353f', .6), (0, -.17, .49), (.24, .08, .10), bevel=.03); return B.done()
def umbrella(c, c2='#ffffff'):
    """origin at the hand, opens upward"""
    B = Batch('umb'); B.cyl(plain('#8a5a35', .5), (0, 0, .5), .022, 1.1); B.box(plain('#8a5a35', .5), (.05, 0, -.06), (.14, .05, .05), bevel=.02)
    n = 8
    for i in range(n):
        a, b = 2*pi*i/n, 2*pi*(i+1)/n; pts = [(.0, 1.18), (.34, 1.10), (.60, .94), (.74, .74)]
        for (r0, z0), (r1, z1) in zip(pts, pts[1:]):
            m = plain(c if i % 2 else c2, .6); B.poly(m, [(r0*math.cos(a), r0*math.sin(a), z0), (r1*math.cos(a), r1*math.sin(a), z1), (r1*math.cos(b), r1*math.sin(b), z1), (r0*math.cos(b), r0*math.sin(b), z0)][(1 if r0 == 0 else 0):] if r0 else [(0, 0, z0), (r1*math.cos(a), r1*math.sin(a), z1), (r1*math.cos(b), r1*math.sin(b), z1)], .012)
    B.ball(plain('#8a5a35', .5), (0, 0, 1.2), .04, sub=2); return B.done()
def bracelet():
    B = Batch('bra'); cs = ('#e8455a', '#ffd34d', '#3f8fd0', '#59b36a', '#ff8fb0', '#8a5bb0'); w, d = .245, .255; k = 0
    for i in range(6): x = -w+2*w*(i+.5)/6; [B.ball(plain(cs[(i+j) % 6], .45), (x, q*d, 0), .052, sub=2) for j, q in enumerate((-1, 1))]; [B.ball(plain(cs[(i+j+3) % 6], .45), (q*w, x*d/w, 0), .052, sub=2) for j, q in enumerate((-1, 1))]
    return B.done()
