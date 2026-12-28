"""Rooms with the front walls cut away, seen from the town camera. python rooms.py LIMIT name name ... -> PL/<name>.jpg .a.png .npz .json (same format as the town pictures)"""
import time, json, numpy as np
from cast import *
from furn import *
import layout as LY
from plates import depth
import plates
OUT = os.environ.get('PL', '/home/claude/town/pl'); os.makedirs(OUT, exist_ok=True)
CR = '#d99a4a'
def lay(o, x, y, z=0, a=0, s=1.): o.location = (x, y, z); o.rotation_euler = (0, 0, a); o.scale = (s,)*3; return o
def shell(x0, x1, y0, y1, H, fl, wn, we=None, holesN=(), holesE=(), base='#8a5a35', wains=None, trim='#f7efe0'):
    """floor, wall at the back (y1) and wall on the right (x1). holes: (from, to, z0, z1)"""
    B = Batch('shell'); T = .28; we = we or wn; B.box(fl, ((x0+x1)/2, (y0+y1)/2, -.12), (x1-x0, y1-y0, .24), bevel=0); B.box(plain('#4a3528', .8), ((x0+x1)/2, (y0+y1)/2, -.34), (x1-x0+.02, y1-y0+.02, .22), bevel=.02)
    def wall(m, a0, a1, holes, put):
        xs = sorted({a0, a1, *[h[0] for h in holes], *[h[1] for h in holes]})
        for p, q in zip(xs, xs[1:]):
            zs = [(0, H)]
            for h in holes:
                if h[0] <= p+1e-6 and h[1] >= q-1e-6: zs = [(0, h[2]), (h[3], H)]
            for a, b in zs:
                if b-a > .01: put(m, (p+q)/2, q-p, (a+b)/2, b-a)
    wall(wn, x0, x1+T, holesN, lambda m, c, w, z, h: B.box(m, (c, y1+T/2, z), (w, T, h), bevel=0)); wall(we, y0, y1, holesE, lambda m, c, w, z, h: B.box(m, (x1+T/2, c, z), (T, w, h), bevel=0))
    tr = plain(trim, .7); B.box(tr, ((x0+x1+T)/2, y1+T/2, H+.05), (x1-x0+T+.06, T+.08, .12), bevel=.02); B.box(tr, (x1+T/2, (y0+y1)/2, H+.05), (T+.08, y1-y0+.06, .12), bevel=.02)
    bs = plain(base, .6)
    def strip(m, z, h, d):
        def cut(a0, a1, holes): 
            out = [(a0, a1)]
            for g in holes:
                if g[2] < z+h/2 and g[3] > z-h/2: out = [r for p, q in out for r in ((p, min(q, g[0])), (max(p, g[1]), q)) if r[1]-r[0] > .02]
            return out
        [B.box(m, ((p+q)/2, y1-d/2, z), (q-p, d, h), bevel=.01) for p, q in cut(x0, x1, holesN)]; [B.box(m, (x1-d/2, (p+q)/2, z), (d, q-p, h), bevel=.01) for p, q in cut(y0, y1, holesE)]
    strip(bs, .13, .26, .06)
    if wains: strip(wains, .62, .74, .05); strip(bs, 1.03, .09, .08)
    return B.done()
def pane(ax, c, w, z0, z1, wall, m, fr='#f7efe0', bars=2):
    """window glass and frame in a hole. ax 'N': c is x, wall is y. ax 'E': c is y, wall is x"""
    B = Batch('pane'); f = plain(fr, .5); h = z1-z0; zc = (z0+z1)/2; P = (lambda u, d, z: (c+u, wall+d, z)) if ax == 'N' else (lambda u, d, z: (wall+d, c+u, z)); S = (lambda a, d, h_: (a, d, h_)) if ax == 'N' else (lambda a, d, h_: (d, a, h_))
    B.box(m, P(0, .22, zc), S(w, .03, h), bevel=0); [B.box(f, P(q*(w/2), .02, zc), S(.13, .2, h+.2), bevel=.02) for q in (-1, 1)]; [B.box(f, P(0, .02, z), S(w+.2, .22 if z > z0 else .34, .13), bevel=.02) for z in (z0, z1)]; [B.box(f, P(-w/2+w*(i+1)/bars, .1, zc), S(.06, .07, h), bevel=0) for i in range(bars-1)]; B.box(f, P(0, .1, z0+h*.62), S(w, .07, .06), bevel=0); return B.done()
def lampion(x, y, z, H, c='#ffcf7a', e=6.):
    B = Batch('lmp'); B.cyl(plain('#3a3a40', .5), (x, y, (z+H)/2+.2), .018, H-z, n=8); B.lathe(plain('#c9473e', .5), [(.08, .34), (.42, .0), (.40, .0), (.07, .30)], (x, y, z), n=28); B.ball(glow('lampion', c, e), (x, y, z+.02), .15, sub=3); return B.done()
def breads(rows, seed=3, k=1.):
    """rows: (x0, x1, y, z, kind)"""
    B = Batch('breads'); R = random.Random(seed); cr = [plain(c, .75, grain=.25) for c in ('#c9853e', '#d99a4a', '#b8702c', '#e3ad5a')]; lt = plain('#f0c988', .8)
    for x0, x1, y, z, kd in rows:
        n = max(1, int((x1-x0)/(.62 if kd == 'loaf' else .42 if kd == 'bun' else .30)))
        for i in range(n):
            x = x0+(x1-x0)*(i+.5)/n; m = R.choice(cr)
            if R.random() > k: continue
            if kd == 'loaf': B.box(m, (x, y, z+.14), (.5, .34, .28), (0, 0, R.uniform(-.08, .08)), bevel=.11, seg=4); [B.box(lt, (x+q*.13, y, z+.283), (.045, .24, .015), (0, 0, .4), bevel=0) for q in (-1, 0, 1)]
            elif kd == 'bun': B.ball(m, (x, y, z+.11), .18, (1.05, 1.05, .75), sub=3); B.box(lt, (x, y, z+.235), (.14, .03, .02), (0, 0, R.random()), bevel=0)
            elif kd == 'roll': B.cyl(m, (x, y, z+.08), .13, .15, n=20, bevel=.03); B.ball(plain('#fff6e6', .4), (x, y, z+.16), .08, (1, 1, .3), sub=2)
            else: B.cyl(m, (x, y+.05, z+.42), .075, .85, (R.uniform(-.1, .1), R.uniform(-.12, .12), 0), n=12)
    return B.done()
def nice(S, x0, x1, y0, y1, H, key=900, warm='#ffdcae', amb=.42, sun=0., fill=.3):
    S.world('room', '#c9d6ea', '#fff0dc', amb); S.sc.world = S.worlds['room']; c = ((x0+x1)/2, (y0+y1)/2); S.sun.data.energy = sun; S.sun.data.color = (1, .92, .8); S.sun.rotation_euler = (.80, 0, -1.02); S.fill.data.energy = fill; S.fill.data.color = (.8, .87, 1); S.fill.rotation_euler = (.9, 0, -.4)
    a = S.light('AREA', (c[0]-3.5, c[1]-6, H+4.5), key, hexc(warm)[:3], 5.); a.rotation_euler = (Vector((c[0], c[1], .5))-a.location).to_track_quat('-Z', 'Y').to_euler(); b = S.light('AREA', (c[0], c[1], H+2.5), key*.35, hexc(warm)[:3], 4.); return a
NO = 'NO CUTTING.'
def bakery(S, v):
    """v: n night, d day, e empty shelves, a barricaded, t barricaded with the timetable"""
    X, Y, H = 7., 4.5, 3.7; after = v in 'at'; day = v == 'd'; oh = '#bfe3ff' if day else '#22335f'; gl = glow('outg', oh, 3.0 if day else .55)
    shell(-X, X, -Y, Y, H, planks('#b98150', .42, 'y'), plaster('#f6e2ba'), plaster('#f2d9aa'), holesE=((-3.2, -1.7, 0, 2.45), (-.7, 2.7, .95, 2.75)), wains=planks('#8f5f3a', .22, 'xy'))
    pane('E', 1.0, 3.4, .95, 2.75, X, gl, bars=3)
    B = Batch('door'); d = planks('#7a3b26', .2, 'y'); B.box(d, (X+.12, -2.45, 1.22), (.12, 1.46, 2.42), bevel=.02); B.box(gl, (X+.05, -2.45, 1.65), (.05, .8, .9), bevel=.01); fr = wood('#5c3a22'); [B.box(fr, (X+.0, -2.45+q*.80, 1.25), (.2, .14, 2.56), bevel=.02) for q in (-1, 1)]; B.box(fr, (X, -2.45, 2.52), (.2, 1.74, .16), bevel=.02); B.ball(plain('#e9b93c', .3, .8), (X-.03, -2.95, 1.15), .07, sub=2); B.lathe(plain('#e9b93c', .25, .85), [(0, .16), (.05, .15), (.08, .05), (.13, 0), (0, .01)], (X-.25, -2.45, 2.35)); B.done()
    # oven
    B = Batch('oven'); br = brick('#b5674a', '#9c5239', '#d9c4a5', scale=1.0, w=.42, h=.2); ox, oy = -5.35, 3.35; B.box(br, (ox, oy, .5), (2.9, 2.3, 1.0), bevel=.03); B.box(br, (ox-1.1, oy, 1.45), (.7, 2.3, .95), bevel=.02); B.box(br, (ox+1.1, oy, 1.45), (.7, 2.3, .95), bevel=.02); B.box(br, (ox, oy, 2.25), (2.9, 2.3, .7), bevel=.05); B.box(plain('#2a1a14', .9), (ox, oy+.35, 1.45), (1.6, 1.2, .95), bevel=0); B.box(br, (ox, Y-.5, 3.1), (1.3, .9, 1.3), bevel=.02); B.box(plain('#6b6f78', .5), (ox, oy-1.2, .98), (2.0, .35, .08), bevel=.02)
    fi = glow('fire', '#ff8a2b', 9.); [B.ball(fi, (ox-.5+i*.2, oy-.1+.08*(i % 2), 1.1+.05*(i % 3)), .13, (1, 1, 1.5), sub=2) for i in range(6)]; [B.cyl(wood('#5c3a22'), (ox-.35+i*.35, oy-.25, 1.05), .08, .8, (pi/2, 0, .3*i), n=10) for i in range(3)]; B.done(); S.light('POINT', (ox, oy-.55, 1.35), 60, hexc('#ff9a3f')[:3], .3)
    B = Batch('wood'); [B.cyl(wood('#8a5a35'), (-6.3+.25*(i % 4), 1.6, .14+.24*(i//4)), .12, .9, (pi/2, 0, 0), n=12) for i in range(8)]; B.done()
    # shelves with bread on the back wall
    B = Batch('shelf'); w = wood('#8a5a35'); [B.box(w, (-1.95, Y-.26, z), (3.3, .5, .08), bevel=.015) for z in (1.25, 1.95, 2.65)]; [B.box(w, (x, Y-.26, 1.95), (.09, .5, 1.6), bevel=.015) for x in (-3.6, -.3)]; B.done()
    k = dict(n=1., d=.85, e=0., a=.30, t=.35)[v]
    if k: breads(((-3.45, -.4, Y-.28, 1.29, 'loaf'), (-3.45, -.4, Y-.28, 1.99, 'bun'), (-3.45, -.4, Y-.28, 2.69, 'loaf')), k=k)
    # work table
    B = Batch('tbl'); w = wood('#a5764a'); B.box(w, (-4.9, -.3, .92), (3.0, 1.5, .12), bevel=.03); [B.box(w, (-4.9+q*1.35, -.3+r*.6, .43), (.14, .14, .86), bevel=.02) for q in (-1, 1) for r in (-1, 1)]; B.cyl(plain('#fffaf0', .95), (-4.7, -.3, .985), .62, .012, n=30); B.ball(plain('#f3dcae', .8), (-4.75, -.35, 1.08), .30, (1.2, 1, .55), sub=3); B.cyl(wood('#c98d52'), (-3.9, -.1, 1.05), .07, .8, (pi/2, 0, .5), n=16); B.lathe(plain('#e8e4da', .4), [(0, 0), (.2, 0), (.32, .22), (.29, .22), (.18, .03)], (-5.9, -.2, .98)); [B.ball(plain('#fff3df', .4), (-5.95+i*.12, -.25+.1*(i % 2), 1.14), .075, (1, 1, 1.25), sub=2) for i in range(3)]; B.done()
    # counter
    B = Batch('cnt'); w = wood('#8a5a35'); t = wood('#b57a43'); B.box(planks('#a5663c', .3, 'y'), (-1.2, -.8, .5), (.95, 5.0, 1.0), bevel=.02); B.box(t, (-1.2, -.8, 1.04), (1.15, 5.2, .10), bevel=.03); B.box(w, (-.70, -.8, .12), (.05, 5.0, .24), bevel=.01)
    g = glassyr(); B.box(g, (-1.2, -2.3, 1.37), (.8, 1.7, .55), bevel=.02); [B.box(plain('#e9b93c', .3, .8), (-1.2+q*.4, -2.3+r*.85, 1.37), (.03, .03, .56), bevel=0) for q in (-1, 1) for r in (-1, 1)]
    if v in 'nd': [B.cyl(plain(c, .6), (-1.35+.3*(i % 2), -2.95+i*.26, 1.17), .13, .14, n=18, bevel=.03) for i, c in enumerate(('#d99a4a', '#e8a0b0', '#d99a4a', '#8a4a2a', '#d99a4a', '#ffd34d'))]
    B.box(plain('#c9ccd2', .35, .5), (-1.2, 1.1, 1.28), (.6, .55, .4), bevel=.06, seg=3); B.box(plain('#33363d', .5), (-1.32, 1.1, 1.52), (.3, .45, .16), (0, -.4, 0), bevel=.03)
    B.lathe(glassyr('#dff2fa', .30), [(0, 0), (.17, 0), (.18, .05), (.18, .34), (.14, .40), (.0, .40)], (-1.1, .25, 1.09)); [B.cyl(plain(c, .4), (-1.1+.07*math.cos(i*2.1), .25+.07*math.sin(i*2.1), 1.12+i*.028), .055, .022, (.4*math.sin(i), .4*math.cos(i), 0), n=14) for i, c in enumerate(('#e8455a', '#3f8fc4', '#ffcf4a', '#59b36a', '#f4f4f0', '#8a5bb0', '#ef8a3c', '#e8455a', '#3f8fc4', '#ffcf4a'))]; B.cyl(plain('#c9473e', .5), (-1.1, .25, 1.51), .15, .05, n=20); B.done()
    # the sign
    B = Batch('sg'); w = wood('#5c3a22'); B.box(w, (1.55, Y-.06, 2.85), (3.1, .1, 1.1), bevel=.05); B.box(plain('#2f3a34', .8), (1.55, Y-.12, 2.85), (2.85, .06, .88), bevel=.02); o = B.done(); text(NO, .40, '#fff6e0', (1.55, Y-.17, 3.02), parent=o, extrude=.006); text('NOT EVEN THE MAYOR.', .232, '#ffcf4a', (1.55, Y-.17, 2.65), parent=o, extrude=.006)
    B = Batch('sk'); s_ = plain('#eadfc6', .95, grain=.5); rd = plain('#c9473e', .8)
    def sk(x, y, z, a=0, f=1): B.box(s_, (x, y, z+.33), (.78, .52, .68), (0, 0, a), bevel=.16, seg=4); B.box(rd, (x-.27*math.sin(a)*-1*0, y-.262, z+.36), (.4, .02, .26), (0, 0, a), bevel=.0) if f and abs(a) < .1 else None
    if not after:
        sk(6.3, 3.9, 0); sk(5.45, 3.95, 0); sk(5.9, 3.9, .66); B.box(plain('#33404f', .8), (4.6, Y-.05, 1.95), (1.7, .08, 1.5), bevel=.03); B.box(wood('#8a5a35'), (4.6, Y-.02, 1.95), (1.86, .06, 1.66), bevel=.03); o = B.done(); text('BREAD OF THE DAY', .155, '#ffffff', (4.6, Y-.10, 2.45), parent=o); text('bread', .42, '#ffcf4a', (4.6, Y-.10, 1.98), parent=o, font='Poppins-Bold.ttf'); text('tomorrow: also bread', .115, '#cfe0ea', (4.6, Y-.10, 1.52), parent=o)
        B = Batch('rug'); B.cyl(plain('#c9473e', .95, grain=.5), (4.2, -2.3, .012), 1.5, .02, n=40); B.cyl(plain('#f3dfb8', .95, grain=.5), (4.2, -2.3, .02), 1.2, .02, n=40); B.done()
    else:
        [sk(6.55, -.45+i*.62, 0, pi/2) for i in range(5)]; [sk(6.55, -.15+i*.62, .64, pi/2) for i in range(4)]; bw = wood('#9a6b3f'); [B.box(bw, (X-.12, -2.45+.03*i, .5+i*.62), (.1, 2.1, .30), ((-1)**i*.12, 0, 0), bevel=.02) for i in range(4)]; [B.box(bw, (X-.14, 1.0, z), (.09, 3.9, .26), (q, 0, 0), bevel=.02) for z, q in ((2.35, .06), (1.75, -.05))]
        B.box(plain('#7a4f8f', .95, grain=.5), (X-.03, 1.0, 1.85), (.05, 3.3, 1.9), bevel=.01); [B.box(plain('#6b4380', .95, grain=.5), (X-.07, -.5+i*.5, 1.85), (.05, .16, 1.9), bevel=.02) for i in range(7)]
        for i, (x, y, a, c) in enumerate(((5.0, 3.5, 0, '#4f86c6'), (3.2, 3.5, .1, '#c9665a'), (1.4, 3.55, -.06, '#6aa86a'), (4.6, 1.6, 1.5, '#e3b53a'), (2.4, 1.7, 1.6, '#8a6fc4'))): B.box(plain(c, .95, grain=.5), (x, y, .10), (1.5, .75, .16), (0, 0, a), bevel=.07, seg=3); B.box(plain('#ffffff', .95, grain=.3), (x-.55*math.cos(a), y-.55*math.sin(a), .24), (.36, .55, .14), (0, 0, a), bevel=.06, seg=3)
        for x, y in ((3.6, -3.3), (.8, 2.6), (5.6, -.9)): B.cyl(plain('#33363d', .5), (x, y, .06), .16, .12, n=16); B.cyl(glow('lant', '#ffd98a', 5.), (x, y, .27), .11, .3, n=16); B.cyl(plain('#33363d', .5), (x, y, .47), .15, .1, r2=.05, n=16)
        B.done()
        if v == 't':
            R = random.Random(8); B = Batch('tt'); T = []
            for r in range(4):
                for c in range(6): x, z = 3.35+c*.60, 3.05-r*.70; a = R.uniform(-.06, .06); B.box(plain(R.choice(('#e9d9b0', '#f0e2bf', '#dfcd9f', '#efe6cf')), .9), (x, Y-.045-.008*(c % 2)-.004*r, z-.12), (.57, .012, .66), (0, a, 0), bevel=0); [B.box(plain(R.choice(('#2f4f8a', '#33363d', '#33363d', '#b5382f')), .8), (x-.05+R.uniform(-.04, .04), Y-.062-.008*(c % 2)-.004*r, z+.10-k*.075), (R.uniform(.2, .42), .006, .022), (0, a, 0), bevel=0) for k in range(7)]
            B.box(plain('#f3e6c4', .9), (4.85, Y-.09, 3.36), (3.1, .02, .5), (0, -.015, 0), bevel=0); o = B.done(); text('THE TIMETABLE', .33, '#b5382f', (4.85, Y-.11, 3.35), parent=o, extrude=.004)
        else: B = Batch('hk'); B.box(wood('#8a5a35'), (4.6, Y-.05, 2.1), (3.2, .08, .16), bevel=.02); [B.box(plain(c, .9, grain=.3), (3.2+i*.7, Y-.2, 1.65), (.5, .22, .95), bevel=.09, seg=3) for i, c in enumerate(('#3f6f8f', '#b5532f', '#4f7f4a', '#7a5a8f', '#c9973a'))]; B.done()
    nice(S, -X, X, -Y, Y, H, key=900 if not after else 520, amb=.55 if day else .34 if not after else .26, sun=1.3 if day else 0, warm='#ffe3bd' if not after else '#ffcf96', fill=.45 if day else .2)
    for x, y in ((-3.4, 1.4), (.6, 1.4), (4.4, 1.4)): S.light('POINT', (x, y, 2.6), 110 if not after else 80, hexc('#ffc98a')[:3], .3)
def tiles(a='#dfe9ee', b='#c9d8e0', s=.8):
    k = ('tiles', a, b)
    if k not in MATS: n = N('tiles'); ch = n.new('ShaderNodeTexChecker'); ch.inputs['Scale'].default_value = 1/s; n.link(n.coord(), ch.inputs[0]); ch.inputs[1].default_value = hexc(a); ch.inputs[2].default_value = hexc(b); n.color(ch.outputs[0]); n.rough(.35); MATS[k] = n.m
    return MATS[k]
def flaskat(B, x, y, z, c, s=1.): B.lathe(plain(c, .15, emit=.7), [(0, .02*s), (.19*s, .02*s), (.2*s, .06*s), (.10*s, .27*s), (0, .27*s)], (x, y, z), n=24); B.lathe(glassyr('#eaf6fc', .28), [(.215*s, .0), (.22*s, .05*s), (.08*s, .36*s), (.08*s, .52*s), (.105*s, .54*s)], (x, y, z), n=24)
def lab(S, v):
    X, Y, H = 6.4, 3.6, 3.5; shell(-X, X, -Y, Y, H, tiles(), plain('#d3e4ea', .8), plain('#bfd6df', .8), holesN=((-5.6, -4.0, 1.0, 2.6),), base='#4a90b0', trim='#ffffff'); pane('N', -4.8, 1.6, 1.0, 2.6, Y, glow('outg', '#2a3d70', .6), bars=2)
    # wall between lab (left) and corridor (right); the front half is cut low
    B = Batch('mid'); w = plain('#c4dae3', .8); tr = plain('#ffffff', .6); B.box(w, (0, -1.55, .5), (.3, 4.1, 1.0), bevel=0); B.box(tr, (0, -1.55, 1.03), (.38, 4.16, .09), bevel=.02); B.box(w, (0, 3.05, H/2), (.3, 1.1, H), bevel=0); B.box(w, (0, 1.5, 3.1), (.3, 2.0, .8), bevel=0); B.box(tr, (0, 2.05, H+.05), (.38, 3.1, .12), bevel=.02)
    st = plain('#8f9cab', .35, .6); dk = plain('#5f6b7a', .4, .5); B.box(st, (0, 1.5, 1.35), (.22, 1.9, 2.7), bevel=.05); [B.box(dk, (-.13, 1.5, z), (.05, 1.7, .10), bevel=.01) for z in (.35, 1.0, 2.5)]; [B.ball(dk, (-.15, 1.5+q*.8, .2+i*.46), .05, sub=2) for q in (-1, 1) for i in range(6)]; B.lathe(plain('#ffcf4a', .35, .5), [(.24+.035*math.cos(a), .035*math.sin(a)) for a in [i*pi/3 for i in range(7)]], (-.22, 1.5, 1.35), n=24, rot=(0, pi/2, 0)); [B.cyl(plain('#ffcf4a', .35, .5), (-.22, 1.5, 1.35), .02, .46, (a, 0, 0), n=8) for a in (0, 1.05, 2.1)]; B.cyl(glassyr('#cfe9ff', .5), (-.12, 1.5, 2.1), .22, .06, (0, pi/2, 0), n=24); B.done()
    # lab bench along the back wall
    B = Batch('ben'); t = plain('#f4f7f9', .4); c = plain('#7fb3c9', .6); B.box(c, (-2.1, 3.1, .45), (3.2, .9, .9), bevel=.02); B.box(t, (-2.1, 3.08, .95), (3.4, 1.0, .10), bevel=.02); [B.box(plain('#ffffff', .5), (-3.2+i*.75, 2.64, .5), (.6, .03, .6), bevel=.01) for i in range(4)]
    [flaskat(B, x, 3.1, 1.0, k, s) for x, k, s in ((-3.4, '#ffb52e', .9), (-2.95, '#5fc4ff', 1.1), (-1.0, '#b07aff', 1.0))]; B.box(plain('#33404f', .4), (-2.1, 3.15, 1.06), (.5, .4, .12), bevel=.03); B.cyl(plain('#33404f', .4), (-2.1, 3.3, 1.35), .06, .5, (.0, 0, 0), n=12); B.cyl(plain('#e8edf0', .3, .4), (-2.1, 3.1, 1.5), .08, .5, (.5, 0, 0), n=16)
    [B.cyl(glassyr('#eaf6fc', .4), (-1.65+i*.14, 3.0, 1.17), .045, .34, n=10) or B.cyl(plain(k, .3, emit=.4), (-1.65+i*.14, 3.0, 1.10), .038, .18, n=10) for i, k in enumerate(('#e8455a', '#ffcf4a', '#59c46a', '#5fa8ff'))]; B.box(wood('#b57a43'), (-1.44, 3.0, 1.07), (.7, .14, .06), bevel=.01)
    [B.box(plain('#ffffff', .6), (-2.2, 3.4, z), (3.0, .36, .06), bevel=.01) for z in (2.0, 2.6)]; R = random.Random(4); [B.cyl(plain(R.choice(('#e8455a', '#3f8fc4', '#ffcf4a', '#59b36a', '#f2f2ee', '#b07aff')), .5), (-3.5+i*.29, 3.4, z+.17), .09, R.uniform(.2, .32), n=14) for i in range(10) for z in (2.03, 2.63)]; B.done()
    # table in the middle, mouse house, bed, board
    B = Batch('mt'); B.box(t, (-3.3, -.2, .9), (2.0, 1.1, .10), bevel=.03); [B.box(plain('#9fb0bc', .4, .4), (-3.3+q*.85, -.2+r*.42, .43), (.09, .09, .86)) for q in (-1, 1) for r in (-1, 1)]; flaskat(B, -3.7, -.2, .95, '#9fe07a', 1.35); B.box(plain('#fffdf4', .8), (-2.8, -.35, .96), (.5, .36, .02), (0, 0, .3), bevel=0); B.box(plain('#fffdf4', .8), (-2.65, -.1, .97), (.5, .36, .02), (0, 0, -.2), bevel=0)
    m = plain('#c9d3da', .35, .5); B.box(plain('#e3b06a', .9), (-5.6, 1.5, .62), (.9, .9, .08), bevel=.01); [B.cyl(m, (-6.02+i*.12, 1.06, .92), .012, .55, n=6) for i in range(8)]; [B.cyl(m, (-6.02, 1.06+i*.12, .92), .012, .55, n=6) for i in range(8)]; [B.cyl(m, (-5.18, 1.06+i*.12, .92), .012, .55, n=6) for i in range(8)]; B.box(m, (-5.6, 1.5, 1.2), (.9, .9, .04), bevel=.01); B.box(c, (-5.6, 1.5, .29), (.95, .95, .58), bevel=.02)
    mo = plain('#a45be0', .9, grain=.5); B.ball(mo, (-5.55, 1.35, .80), .15, (1.3, 1, .9), sub=3); [B.ball(plain('#ffb3d9', .7), (-5.55+.10+q*.0, 1.22+q*.1+.08, .96), .06, (.5, 1, 1), sub=2) for q in (-1, 1)]; B.ball(plain('#151518', .3), (-5.38, 1.22, .84), .022, sub=2)
    B.box(plain('#5f8fd0', .95, grain=.5), (-4.6, -2.6, .20), (2.3, 1.1, .34), bevel=.10, seg=4); B.box(plain('#ffffff', .95, grain=.3), (-5.4, -2.6, .44), (.5, .8, .18), bevel=.07, seg=3); B.done()
    B = Batch('wb'); B.box(plain('#8f9cab', .4), (-1.0, 3.55, 2.35), (1.5, .06, 1.35), bevel=.02) if 0 else None; B.done()
    # chess by the door
    B = Batch('ch'); w = wood('#8a5a35'); cx, cy = -1.15, .75; B.box(w, (cx, cy, .62), (.95, .95, .08), bevel=.02); [B.box(w, (cx+q*.38, cy+r*.38, .3), (.08, .08, .6)) for q in (-1, 1) for r in (-1, 1)]; [B.box(plain('#f4ead2' if (i+j) % 2 else '#4a3226', .5), (cx-.35+i*.1, cy-.35+j*.1, .672), (.1, .1, .02), bevel=0) for i in range(8) for j in range(8)]; R = random.Random(3); [B.cyl(plain(k, .4), (cx-.35+R.randrange(8)*.1, cy-.35+R.randrange(a, b)*.1, .75), .034, .15, r2=.016, n=10) for k, a, b in [('#fffaf0', 0, 4)]*5+[('#1d1a18', 3, 8)]*9]; B.done()
    # corridor
    B = Batch('co'); B.box(plain('#4a90b0', .6), (3.4, 3.5, 2.55), (2.6, .08, .6), bevel=.03); [B.box(plain('#4a90b0', .5), (2.3+i*.8, 3.0, .5), (.66, .6, .08), bevel=.03) or B.box(plain('#4a90b0', .5), (2.3+i*.8, 3.32, .95), (.66, .08, .7), bevel=.03) or [B.cyl(plain('#9fb0bc', .3, .7), (2.3+i*.8+q*.26, 3.0+r*.22, .24), .03, .48, n=8) for q in (-1, 1) for r in (-1, 1)] for i in range(3)]
    B.box(plain('#d8433a', .4), (5.6, 2.9, 1.25), (1.1, .9, 2.5), bevel=.06, seg=3); B.box(glow('vend', '#cfe9ff', 1.6), (5.6, 2.43, 1.55), (.8, .03, 1.4), bevel=.01); [B.box(plain(R.choice(('#ffcf4a', '#59b36a', '#3f8fc4', '#ef8a3c')), .4), (5.33+i*.18, 2.40, 1.05+j*.32), (.11, .04, .2), bevel=.01) for i in range(4) for j in range(4)]; B.cyl(plain('#b5653a', .7), (5.7, -2.7, .25), .3, .5, r2=.36, n=20); [B.ball(plain('#4f9a4a', .9, grain=.6), (5.7+.2*math.cos(i), -2.7+.2*math.sin(i), .8+.12*(i % 3)), .24, sub=2) for i in range(7)]; o = B.done(); text('NIGHT DUTY', .32, '#ffffff', (3.4, 3.44, 2.55), parent=o)
    B = Batch('lg'); [B.box(glow('neon', '#eaf6ff', 5.), (x, .3, H+.7), (2.2, .16, .08), bevel=.02) for x in ()]; B.done(); nice(S, -X, X, -Y, Y, H, key=560, amb=.40, warm='#f2f7ff', fill=.35); S.light('POINT', (-3, .5, 2.9), 60, hexc('#eaf4ff')[:3], .4); S.light('POINT', (3.2, .5, 2.9), 34, hexc('#bcd9ff')[:3], .4); S.light('POINT', (-3.7, -.3, 1.6), 10, hexc('#9fe07a')[:3], .2)
def bellmesh(S):
    B = Batch('bell'); B.lathe(plain('#d9a02f', .28, .9), [(0, 0), (.12, -.01), (.22, -.10), (.34, -.42), (.42, -.80), (.60, -1.10), (.74, -1.20), (.70, -1.24), (.56, -1.14), (.34, -.80), (0, -.7)], n=44); B.lathe(plain('#a8741a', .35, .9), [(.445, -.80), (.475, -.84), (.455, -.88)], n=44); B.cyl(plain('#6b6f78', .4, .7), (0, 0, .06), .05, .16, n=12); B.ball(plain('#4a4d55', .4, .7), (0, 0, -1.18), .15, sub=3); return B.done()
def tower_(S, v):
    """v: n night, d day, w day with snow"""
    A = 3.5; sn = v in 'wk'; st = brick('#bfb09a', '#9c8d78', scale=1.); B = Batch('top'); B.box(st, (0, 0, -.25), (2*A+.5, 2*A+.5, .5), bevel=.03); B.box(planks('#8f6a48', .4, 'x'), (0, 0, .02), (2*A-.3, 2*A-.3, .06), bevel=0); B.box(st, (0, 0, -2.3), (2*A, 2*A, 3.8), bevel=0)
    [B.box(st, (0, q*A, .45 if q > 0 else .22), (2*A+.4, .4, .9 if q > 0 else .44), bevel=.03) for q in (-1, 1)]; [B.box(st, (q*A, 0, .45 if q > 0 else .22), (.4, 2*A+.4, .9 if q > 0 else .44), bevel=.03) for q in (-1, 1)]; tr = brick('#8f887c', '#77705f'); [B.box(tr, (0, A, .95), (2*A+.5, .5, .12), bevel=.02), B.box(tr, (A, 0, .95), (.5, 2*A+.5, .12), bevel=.02)]
    [B.box(st, (x, y, h/2), (.75, .75, h), bevel=.03) for x, y, h in ((-A, A, 4.4), (A, A, 4.4), (A, -A, 4.4), (-A, -A, 1.0))]; w = wood('#6b4529'); B.box(w, (0, A, 4.45), (2*A+.9, .5, .4), bevel=.04); B.box(w, (A, 0, 4.45), (.5, 2*A+.9, .4), bevel=.04); B.box(w, (0, 1.0, 4.45), (2*A+.7, .4, .36), bevel=.04)
    B.cyl(plain('#c9a86a', .9), (.0, .35, 2.2), .035, 0.01, n=8)
    if sn: [B.box(snowmat(), p, s, bevel=.07, seg=3) for p, s in (((0, A, 1.06), (2*A+.5, .5, .16)), ((A, 0, 1.06), (.5, 2*A+.5, .16)), ((0, A, 4.72), (2*A+.9, .5, .18)), ((A, 0, 4.72), (.5, 2*A+.9, .18)), ((-A, -A, 1.06), (.75, .75, .16)), ((0, -A, .5), (2*A, .4, .13)), ((-A, 0, .5), (.4, 2*A, .13)))]; [B.ball(snowmat(), (x, y, .06), r, (1.4, 1, .28), sub=3) for x, y, r in ((2.6, 2.7, .7), (-2.7, 2.7, .6), (2.8, -2.4, .7), (-2.6, -2.7, .5))]
    # Walter's corner
    ch = plain('#b5532f', .9, grain=.4); B.box(ch, (-2.1, 2.2, .38), (1.25, 1.1, .5), bevel=.13, seg=4); B.box(ch, (-2.1, 2.66, .95), (1.25, .32, 1.1), bevel=.13, seg=4); [B.box(ch, (-2.1+q*.62, 2.2, .62), (.26, 1.1, .62), bevel=.1, seg=4) for q in (-1, 1)]; B.box(plain('#4f8f6a', .95, grain=.5), (-2.1, 2.05, .66), (1.0, .85, .12), bevel=.05, seg=3)
    B.box(wood('#8a5a35'), (-.75, 2.75, .32), (.8, .6, .64), bevel=.03); B.cyl(plain('#33363d', .5), (-.75, 2.7, .70), .14, .12, n=16); B.cyl(glow('lant', '#ffd98a', 6. if v == 'n' else S.lampk if v == 'k' else 1.5), (-.75, 2.7, .91), .11, .3, n=16); B.cyl(plain('#33363d', .5), (-.75, 2.7, 1.11), .15, .1, r2=.05, n=16)
    B.done(); return A
def cans(n, e=0):
    """n full cans in a neat stack, e empty ones lying around"""
    B = Batch('cans'); k = 0; lv = [7, 6, 5, 4, 3, 2, 1]; r = plain('#d8433a', .5); w = plain('#fff3df', .6); m = plain('#c3ccd4', .3, .8)
    for dy in (0, .34):
        for j, c in enumerate(lv):
            for i in range(c):
                if k >= n: break
                x, y, z = 1.55+(i-(c-1)/2)*.29, 2.75-dy, .06+j*.36; B.cyl(m, (x, y, z+.17), .135, .34, n=20, bevel=.01); B.cyl(r, (x, y, z+.17), .138, .26, n=20); B.cyl(w, (x, y, z+.17), .140, .10, n=20); k += 1
    R = random.Random(2)
    for i in range(e): a = R.uniform(0, 6.28); x, y = R.uniform(.3, 2.8), R.uniform(.9, 2.9); B.cyl(m, (x, y, .18), .135, .32, (pi/2, 0, a), n=18, bevel=.01); B.cyl(r, (x, y, .18), .138, .24, (pi/2, 0, a), n=18)
    return B.done()
def towr(S, v):
    s, c = v[0], v[1:]
    if s == 'k':
        S.lampk = .0 if c == 'o' else 6.; tower_(S, 'k'); cans(20 if c != 'o' else 5, 7 if c != 'o' else 16); nice(S, -3.5, 3.5, -3.5, 3.5, 3.5, key=170, warm='#8fb0ff', amb=.20, fill=.40)
        if c != 'o': S.light('POINT', (-.75, 2.35, 1.2), 110, hexc('#ffb866')[:3], .2); S.light('POINT', (-.2, .4, 2.4), 45, hexc('#ffc98a')[:3], .4)
        return
    tower_(S, s); cans({'': 34, 'x': 0 if s == 'w' else 1}[c], {'': 0, 'x': 22}[c])
    if s == 'n': nice(S, -3.5, 3.5, -3.5, 3.5, 3.5, key=140, warm='#8fb0ff', amb=.16, fill=.35); S.light('POINT', (-.75, 2.35, 1.2), 95, hexc('#ffb866')[:3], .2); S.light('POINT', (-.2, .4, 2.4), 45, hexc('#ffc98a')[:3], .4)
    else: S.world('day2', '#9fc4ea', '#f3efe6', .85); S.sc.world = S.worlds['day2']; S.sun.data.energy = 3.6; S.sun.data.color = (1, .92, .8); S.sun.rotation_euler = (.86, 0, -1.02); S.fill.data.energy = .5
def klass(S, v):
    X, Y, H = 5.6, 4.2, 3.6; shell(-X, X, -Y, Y, H, planks('#c99a63', .4, 'y'), plaster('#cfe6d3'), plaster('#bfdcc6'), holesE=((-3.2, -1.2, 1.0, 2.7), (.4, 2.4, 1.0, 2.7)), base='#5a8a6a'); [pane('E', c, 2.0, 1.0, 2.7, X, glow('outg', '#cfe9ff', 2.6), bars=2) for c in (-2.2, 1.4)]
    B = Batch('bb'); B.box(wood('#8a5a35'), (-.6, Y-.05, 2.0), (5.3, .1, 1.95), bevel=.04); B.box(plain('#2f5a45', .85, grain=.15), (-.6, Y-.11, 2.0), (5.0, .06, 1.68), bevel=.02); B.box(wood('#8a5a35'), (-.6, Y-.2, 1.02), (5.1, .24, .08), bevel=.02); [B.cyl(plain(c, .7), (-2.4+i*.4, Y-.22, 1.09), .03, .16, (0, pi/2, .2*i), n=8) for i, c in enumerate(('#ffffff', '#ffd34d', '#ff8fb0'))]; o = B.done()
    # the drawing: a green mailman
    P = Batch('dr'); y = Y-.16; P.box(plain('#fffdf4', .9), (-2.35, y, 2.05), (1.15, .012, 1.42), (0, .03, 0), bevel=0); g = plain('#7fc04a', .8); b = plain('#4f86d0', .8); k = plain('#2a2a2a', .8); y -= .012; P.box(g, (-2.35, y, 2.40), (.36, .01, .36), bevel=0); P.box(b, (-2.35, y, 2.62), (.42, .01, .12), bevel=0); P.box(b, (-2.35, y, 1.98), (.42, .01, .44), bevel=0); [P.box(g, (-2.35+q*.30, y, 2.10), (.34, .01, .11), (0, q*-.2, 0), bevel=0) for q in (-1, 1)]; [P.box(k, (-2.35+q*.11, y, 1.62), (.13, .01, .34), bevel=0) for q in (-1, 1)]; [P.box(plain('#ffffff', .8), (-2.35+q*.08, y-.006, 2.44), (.10, .01, .10), bevel=0) or P.box(k, (-2.35+q*.08, y-.012, 2.43), (.04, .01, .04), bevel=0) for q in (-1, 1)]; P.box(k, (-2.35, y-.006, 2.28), (.18, .01, .03), bevel=0); P.done(); text('ZOMBIE!', .20, '#d8433a', (-2.35, Y-.19, 1.44), parent=o); text('2 + 2 = 4', .34, '#f4f4f0', (.2, Y-.16, 2.35), parent=o); text('Good morning, class', .24, '#ffe9a8', (.3, Y-.16, 1.75), parent=o)
    B = Batch('dk'); w = wood('#a5764a'); B.box(w, (2.9, 2.6, .85), (2.0, .9, .10), bevel=.02); [B.box(w, (2.9+q*.9, 2.6, .41), (.12, .8, .82), bevel=.02) for q in (-1, 1)]; B.box(plain('#c9473e', .6), (2.5, 2.6, .97), (.4, .5, .12), bevel=.01); B.ball(plain('#e8303a', .3), (3.4, 2.5, 1.0), .11, sub=3); B.lathe(plain('#5fa8d9', .4), [(0, 0), (.0, .0), (.24, .24), (0, .48)], (3.8, 2.75, 1.0), n=22) if 0 else None
    for j in range(4):          # desks and 20 chairs look to the board
        for i in range(5):
            x, y = -4.2+i*1.75, 1.45-j*1.42; B.box(w, (x, y, .70), (1.05, .62, .07), bevel=.02); [B.box(plain('#6b7680', .4, .5), (x+q*.45, y+r*.24, .34), (.05, .05, .68)) for q in (-1, 1) for r in (-1, 1)]; c = plain(('#e8604f', '#3f8fc4', '#59a86a', '#ffb52e')[(i+j) % 4], .5); B.box(c, (x, y-.72, .42), (.55, .5, .07), bevel=.03); B.box(c, (x, y-.96, .78), (.55, .07, .5), bevel=.03); [B.box(plain('#6b7680', .4, .5), (x+q*.23, y-.72+r*.2, .2), (.04, .04, .40)) for q in (-1, 1) for r in (-1, 1)]
    B.done(); B = Batch('ps'); [B.box(plain(c, .8), (x, Y-.03, z), (w_, .03, h_), (0, a, 0), bevel=0) for x, z, w_, h_, c, a in ((3.0, 2.6, .7, .9, '#ffcf4a', .04), (3.9, 2.4, .8, .7, '#5fb8d9', -.05), (4.7, 2.65, .6, .8, '#ff8fb0', .03))]; B.done(); nice(S, -X, X, -Y, Y, H, key=420, amb=.50, sun=1.5, warm='#fff1dc', fill=.45)
def nroom(S, v):
    X, Y, H = 3.6, 2.9, 3.3; shell(-X, X, -Y, Y, H, planks('#c99a63', .38, 'y'), plaster('#f6cfdc'), plaster('#efc0d0'), holesN=((-1.3, 1.1, .85, 2.55),), base='#ffffff', trim='#ffffff'); pane('N', -.1, 2.4, .85, 2.55, Y, glow('outg', '#cfe9ff' if v == 'd' else '#1d2b55', 2.8 if v == 'd' else .5), fr='#ffffff', bars=2)
    c = plain('#fff3df', .95, grain=.4); B = Batch('cu'); [B.box(c, (-.1+q*1.5, Y-.12, 1.75), (.5, .16, 2.3), bevel=.07, seg=3) for q in (-1, 1)]; B.cyl(wood('#8a5a35'), (-.1, Y-.12, 2.95), .04, 3.9, (0, pi/2, 0)); B.done()
    b = bed(); lay(b, 2.35, .9, 0, 0, .82); p = pillow(); lay(p, 2.35, 1.95, .75, 0, .8); q = blanket('#8a6fd0'); lay(q, 2.35, .9, .70, 0, .82); t = teddy(); lay(t, 2.0, 1.6, .78, -.4, .62)
    B = Batch('nr'); w = wood('#d9a86a'); B.box(w, (-2.6, 2.3, .62), (1.5, .9, .08), bevel=.02); [B.box(w, (-2.6+u*.66, 2.3+v_*.36, .3), (.09, .09, .6)) for u in (-1, 1) for v_ in (-1, 1)]; B.box(plain('#fffdf4', .8), (-2.6, 2.2, .67), (.55, .4, .015), (0, 0, .2), bevel=0); [B.cyl(plain(k, .5), (-2.2+i*.09, 2.35, .69), .025, .34, (0, pi/2, .3+i*.4), n=8) for i, k in enumerate(('#e8455a', '#3f8fc4', '#ffcf4a', '#59b36a'))]; B.cyl(plain('#8fd0e8', .95, grain=.5), (-.6, -.6, .012), 1.6, .02, n=44); B.cyl(plain('#fff6e6', .95, grain=.5), (-.6, -.6, .02), 1.25, .02, n=44)
    [B.box(plain(k, .8), (x, Y-.03, z), (.62, .03, .5), (0, a, 0), bevel=0) for x, z, k, a in ((-2.9, 1.7, '#ffe08a', .05), (-2.2, 2.2, '#bfe6c4', -.06), (2.2, 2.35, '#ffd0b0', .04))]; [B.box(plain(k, .5), (-2.9+i*.34, -1.9+.1*(i % 2), .15), (.3, .3, .3), (0, 0, i*.4), bevel=.03) for i, k in enumerate(('#ef5b5b', '#5fb8d9', '#ffcf4a'))]; B.done(); nice(S, -X, X, -Y, Y, H, key=300 if v == 'd' else 150, amb=.52 if v == 'd' else .22, sun=1.5 if v == 'd' else 0, warm='#fff1dc' if v == 'd' else '#ffcf96', fill=.4)
    if v == 'n': S.light('POINT', (-2.3, 1.9, 1.6), 40, hexc('#ffc98a')[:3], .2)
def groom(S, v):
    X, Y, H = 4.6, 3.1, 3.3; shell(-X, X, -Y, Y, H, planks('#8f6a48', .38, 'y'), plaster('#a9bccb'), plaster('#9ab0c0'), holesN=((1.7, 3.3, 1.0, 2.6),), base='#5c4636'); pane('N', 2.5, 1.6, 1.0, 2.6, Y, glow('outg', '#3a5190', .8), bars=2); b = bed(); lay(b, -2.7, .9, 0, 0, 1.05); p = pillow(); lay(p, -2.7, 2.25, .97, 0, 1.); q = blanket('#5a7a5a'); lay(q, -2.5, .7, .92, .12, 1.0)
    B = Batch('gr'); w = wood('#7a5535'); B.box(w, (-.9, 2.5, .45), (.8, .7, .9), bevel=.03); B.box(plain('#22252c', .4), (-.95, 2.35, 1.0), (.5, .22, .22), bevel=.03); B.cyl(plain('#ffffff', .5), (-.75, 2.65, 1.05), .07, .3); B.lathe(glow('lshade', '#ffd38a', 2.2), [(.14, .4), (.27, .0), (.25, .0), (.12, .4)], (-.75, 2.65, 1.15)); B.box(w, (.8, Y-.05, 2.0), (1.5, .08, .14), bevel=.02); B.box(plain('#5a94d6', .9, grain=.3), (.5, Y-.18, 1.45), (.62, .2, 1.0), bevel=.08, seg=3); B.box(plain('#9a6237', .7, grain=.3), (1.2, Y-.18, 1.4), (.5, .22, .5), bevel=.07, seg=3); B.box(plain('#6b4020', .7), (1.2, Y-.10, 1.8), (.06, .05, .5), (0, .2, 0), bevel=.01)
    B.cyl(plain('#7f8fa8', .95, grain=.5), (1.0, -.6, .012), 1.9, .02, n=44); B.cyl(plain('#d9e0ea', .95, grain=.5), (1.0, -.6, .02), 1.5, .02, n=44); B.box(w, (4.1, .9, 1.1), (.9, 1.7, 2.2), bevel=.04); B.box(wood('#6b4529'), (3.63, .9, 1.1), (.04, 1.5, 2.0), bevel=.01); o = B.done(); text('4:51', .19, '#ff5a4a', (-.95, 2.23, 1.0), parent=o, extrude=.002); nice(S, -X, X, -Y, Y, H, key=170, warm='#9fb8ff', amb=.20, fill=.35); S.light('POINT', (-.75, 2.2, 1.5), 60, hexc('#ffb866')[:3], .2); S.light('POINT', (1.2, -.5, 2.8), 40, hexc('#ffd9a8')[:3], .5)
def hroom(S, v):
    X, Y, H = 4.8, 3.3, 3.7; shell(-X, X, -Y, Y, H, tiles('#7a4a3a', '#8f5a46', .9), plaster('#d9c9e6'), plaster('#cbb8dc'), holesE=((-1.6, .2, 0, 2.6),), wains=planks('#6b4a7a', .24, 'xy'), base='#4a3058', trim='#e9c25a')
    B = Batch('hd'); w = wood('#6b4529'); B.box(planks('#7a4a2a', .25, 'y'), (X+.1, -.7, 1.3), (.14, 1.8, 2.6), bevel=.02); [B.box(wood('#9a6b3f'), (X-.12, -.7, .5+i*.6), (.12, 2.6, .3), ((-1)**i*.15, 0, 0), bevel=.02) for i in range(4)]; B.box(w, (0, 1.1, .85), (2.8, 1.2, .12), bevel=.03); [B.box(w, (q*1.2, 1.1, .4), (.3, 1.1, .8), bevel=.02) for q in (-1, 1)]; B.box(w, (0, .55, .45), (2.2, .06, .7), bevel=.01)
    B.box(wood('#b8862a'), (0, Y-.05, 2.35), (1.7, .1, 1.9), bevel=.04); B.box(plain('#5f7f6a', .8), (0, Y-.11, 2.35), (1.42, .04, 1.62), bevel=.01); y = Y-.15; B.box(plain('#f2c4a0', .7), (0, y, 2.30), (.52, .03, .50), bevel=.04); B.box(plain('#2f1c3c', .6), (0, y-.01, 2.62), (.80, .03, .08), bevel=.01); B.box(plain('#2f1c3c', .6), (0, y-.01, 2.82), (.50, .03, .36), bevel=.02); B.box(plain('#5a2f6f', .7), (0, y, 1.82), (.95, .03, .46), bevel=.04); [B.box(plain('#4a4a50', .8), (q*.09, y-.02, 2.18), (.17, .03, .06), (0, q*.25, 0), bevel=.01) or B.ball(plain('#201510', .3), (q*.12, y-.02, 2.36), .045, sub=2) for q in (-1, 1)]; B.box(plain('#ffcf4a', .5), (0, y-.02, 1.85), (.09, .03, .36), bevel=.01)
    [B.cyl(plain('#e9c25a', .4, .6), (q*3.2, 2.8, 1.6), .04, 3.2, n=10) or B.box(plain(c, .8), (q*3.2+.32, 2.8, 2.6), (.7, .05, .9), bevel=.01) for q, c in ((-1, '#e8554a'), (1, '#4f8fd0'))]; o = B.done(); text('MAYOR', .16, '#3a2415', (0, Y-.12, 1.49), parent=o)
    R = random.Random(6); B = Batch('pies'); cs = ('#c9324a', '#7a3fa0', '#ffb52e', '#e8604f', '#8a5a2a')
    def pi_(x, y, z): B.cyl(plain('#d99a4a', .75, grain=.2), (x, y, z+.07), .28, .14, r2=.33, n=22); B.cyl(plain(R.choice(cs), .4), (x, y, z+.145), .26, .03, n=22); [B.box(plain('#e9b868', .75), (x, y, z+.165), (.5, .05, .02), (0, 0, a), bevel=0) for a in (0, pi/2)]
    [pi_(x, y, z+.17*k) for x, y, z, n in ((-.9, 1.2, .91, 3), (-.2, 1.25, .91, 5), (.9, 1.2, .91, 4), (-3.6, .9, 0, 7), (-3.0, 1.6, 0, 9), (-3.7, 1.9, 0, 11), (3.3, 1.9, 0, 8), (2.6, 2.4, 0, 6), (-2.6, -1.9, 0, 4), (3.0, -2.4, 0, 3)) for k in range(n)]; B.done(); nice(S, -X, X, -Y, Y, H, key=330, amb=.26, warm='#ffd9a0', fill=.25); S.light('POINT', (0, -.6, 3.0), 80, hexc('#ffc98a')[:3], .4)
SKN = ('#f2cfa6', '#c98f62', '#8a5636', '#e8b98a', '#f6d8bc', '#6b4028'); HAR = ('#6b3a1e', '#1f1a1c', '#e9c25a', '#a34a28', '#8a8d94', '#3a2a20', '#dcdde2'); BLK = ('#4f86c6', '#c9665a', '#6aa86a', '#e3b53a', '#8a6fc4', '#ef8a3c', '#3f9a94', '#d9668f', '#7a8fb5', '#b5532f')
def sleeper(B, R, x, y, a=0., empty_=False):
    """somebody under a blanket, head towards +y (turned by a)"""
    c, s = math.cos(a), math.sin(a); p = lambda u, v, z: (x+u*c-v*s, y+u*s+v*c, z); k = R.choice(BLK); B.box(plain('#efe9dc', .95, grain=.3), p(0, .05, .07), (.98, 2.0, .14), (0, 0, a), bevel=.05, seg=3); B.box(plain('#ffffff', .95, grain=.3), p(0, .74, .20), (.72, .42, .13), (0, 0, a), bevel=.05, seg=3)
    if empty_: B.box(plain(k, .95, grain=.5), p(0, -.55, .20), (.95, .7, .12), (0, 0, a), bevel=.05, seg=3); return
    h = R.uniform(.36, .46); B.box(plain(k, .95, grain=.5), p(0, -.26, .28), (.98, 1.42, h*.82), (0, 0, a), bevel=.17, seg=4); B.box(plain('#ffffff', .95, grain=.3), p(0, .40, .40), (.96, .16, .18), (0, 0, a), bevel=.06, seg=3); t = R.uniform(-.35, .35); sk = plain(R.choice(SKN), .62); hr = plain(R.choice(HAR), .8, grain=.35); B.box(sk, p(0, .72, .43), (.46, .42, .40), (0, 0, a+t), bevel=.09, seg=4); B.box(hr, p(-.02*math.sin(t), .90, .46), (.52, .20, .46), (0, 0, a+t), bevel=.07, seg=3); B.box(hr, p(0, .80, .30), (.52, .36, .22), (0, 0, a+t), bevel=.07, seg=3)
    q = lambda u, v, z: p(u*math.cos(t)-(v-.72)*math.sin(t), .72+u*math.sin(t)+(v-.72)*math.cos(t), z); dk = plain('#2b1a14', .6); [B.box(dk, q(e*.10, .70, .632), (.085, .02, .012), (0, 0, a+t), bevel=0) for e in (-1, 1)]; B.ball(dk, q(0, .58, .628), .03 if R.random() < .4 else .001, (1, 1, .3), sub=1)
def gym(S, v):
    """v: n people can stand, z everybody sleeps"""
    X, Y, H = 11.5, 7.5, 5.0; day = v == 'd'; gl = glow('outg', '#1d2b55', .5); shell(-X, X, -Y, Y, H, planks('#cf9455', .42, 'x'), plaster('#f3e4c4'), plaster('#ead7b0'), holesE=((-5.6, -1.4, 1.7, 3.9), (.6, 4.8, 1.7, 3.9)), wains=planks('#3f78a8', .30, 'xy'), base='#2f5f86'); [pane('E', c, 4.2, 1.7, 3.9, X, gl, bars=4) for c in (-3.5, 2.7)]
    B = Batch('court'); w = plain('#ffffff', .6); rd = plain('#d8553f', .6)
    for q in (-1, 1): B.box(w, (0, q*6.9, .004), (22, .09, .012), bevel=0); B.box(w, (q*10.95, 0, .004), (.09, 13.8, .012), bevel=0)
    B.box(w, (0, 0, .004), (.09, 13.8, .012), bevel=0); B.lathe(w, [(2.35, .0), (2.35, .012), (2.45, .012), (2.45, 0)], n=60)
    # hoop, score board, flags
    B.box(plain('#ffffff', .4), (4.6, Y-.35, 3.75), (2.1, .1, 1.35), bevel=.03); [B.box(rd, (4.6+x, Y-.41, 3.55+z), s, bevel=0) for x, z, s in ((0, .28, (.8, .02, .06)), (0, -.28, (.8, .02, .06)), (-.4, 0, (.06, .02, .6)), (.4, 0, (.06, .02, .6)))]; B.lathe(plain('#ff7a2b', .4, .3), [(.36, 0), (.40, .03), (.36, .06)], (4.6, Y-.85, 3.18), n=30); [B.cyl(plain('#ffffff', .8), (4.6+.33*math.cos(a), Y-.85+.33*math.sin(a), 2.92), .012, .52, n=5) for a in [i*pi/6 for i in range(12)]]
    B.box(plain('#22304a', .6), (0, Y-.08, 4.0), (3.4, .12, 1.2), bevel=.04)
    # the four toilets
    for i in range(4): x = -9.9+i*1.45; B.box(plain('#4f9ac9', .5), (x, Y-.06, 1.25), (1.1, .12, 2.5), bevel=.02); B.box(plain('#ffffff', .6), (x, Y-.13, 1.75), (.5, .03, .4), bevel=.01); B.ball(plain('#e9b93c', .3, .8), (x+.4, Y-.16, 1.15), .06, sub=2)
    B.box(plain('#2f5f86', .6), (-7.7, Y-.08, 3.05), (4.4, .1, .72), bevel=.03)
    # stove
    ir = plain('#3a3d45', .45, .5); B.cyl(ir, (0, .4, .95), .95, 1.7, n=30, bevel=.06); B.cyl(ir, (0, .4, 1.86), 1.08, .14, n=30, bevel=.03); B.cyl(ir, (0, .4, 3.6), .24, 3.4, n=18); B.cyl(ir, (0, .4, .06), 1.15, .1, n=30); B.box(plain('#17181c', .6), (0, -.52, .95), (.95, .12, .85), bevel=.05); fi = glow('fire', '#ff8a2b', 11.); B.box(fi, (0, -.57, .95), (.74, .06, .62), bevel=.04); [B.box(ir, (-.24+i*.24, -.62, .95), (.05, .04, .66), bevel=0) for i in range(3)]; B.cyl(plain('#c9ccd2', .3, .7), (0, .4, 2.2), .62, .55, n=30, bevel=.05); B.cyl(plain('#e59a3f', .4), (0, .4, 2.48), .56, .03, n=30)
    wd = wood('#8a5a35'); [B.cyl(wd, (2.0+.32*(i % 4)+.16*(i//4 % 2), 1.6, .17+.29*(i//4)), .16, 1.2, (pi/2, 0, 0), n=12) for i in range(12)]
    # soup table
    if v != 'z': B.box(wood('#a5764a'), (8.3, -3.8, .95), (1.3, 4.6, .1), bevel=.03); [B.box(wd, (8.3+q*.5, -3.8+r*2, .45), (.12, .12, .9), bevel=.02) for q in (-1, 1) for r in (-1, 1)]; [B.lathe(plain(c, .4), [(0, 0), (.1, 0), (.19, .15), (.17, .15), (0, .06)], (8.1+.4*(i % 2), -5.7+i*.42, 1.0), n=18) for i, c in enumerate(('#e8604f', '#ffcf4a', '#59b36a', '#5fb8d9', '#ffffff', '#ef8a3c', '#8a6fc4', '#e8604f', '#ffcf4a'))]
    o = B.done(); text('TOILETS', .46, '#ffffff', (-7.7, Y-.15, 3.05), parent=o, extrude=.006); text('MAPLEWICK', .42, '#ffcf4a', (0, Y-.16, 4.0), parent=o, extrude=.006); R = random.Random(12); B = Batch('sl')
    if v == 'z':
        for i in range(21):
            for j in range(7):
                x, y = -10.4+i*1.04, -6.0+j*2.02
                if math.hypot(x, y-.4) < 2.25 or (1.4 < x < 4.2 and .6 < y < 2.6) or (y > 5.4): continue
                sleeper(B, R, x+R.uniform(-.05, .05), y+R.uniform(-.1, .1), R.uniform(-.12, .12)+(pi if j % 2 else 0) if 0 else R.uniform(-.10, .10))
    else: [sleeper(B, R, -3.4+i*1.05, 6.1, R.uniform(-.05, .05), True) for i in range(3)]; [sleeper(B, R, 7.0+i*1.05, 5.9, 0, True) for i in range(4)]; [sleeper(B, R, -10.6, 3.2-i*1.1, pi/2, True) for i in range(8)]
    for x, y in ((-6, -3), (6, -1), (-6, 3.5), (6.5, 4.4), (0, -5)): B.cyl(plain('#33363d', .5), (x, y, .06), .16, .12, n=16); B.cyl(glow('lant', '#ffd98a', 5. if v != 'z' else 2.), (x, y, .27), .11, .3, n=16); B.cyl(plain('#33363d', .5), (x, y, .47), .15, .1, r2=.05, n=16)
    B.done(); zz = v == 'z'; nice(S, -X, X, -Y, Y, H, key=1150 if not zz else 330, amb=.36 if not zz else .17, warm='#ffdcae' if not zz else '#9fb4ff', fill=.25); S.light('POINT', (0, -1.3, 1.1), 260 if not zz else 330, hexc('#ff9a3f')[:3], .3)
    for x, y in ((-7, 2), (7, 2), (-7, -4), (7, -4)): S.light('POINT', (x, y, 3.4), 190 if not zz else 38, hexc('#ffc98a')[:3], .4)
def momroom(S, v):
    """a very big bed. v: 2 people, 7 people, 8 = the same but Nina sits up"""
    from sprites import make
    X, Y, H = 5.0, 3.6, 3.3; shell(-X, X, -Y, Y, H, planks('#8f6a48', .38, 'y'), plaster('#cfe0cf'), plaster('#bfd3bf'), holesN=((2.2, 3.9, 1.0, 2.6),), base='#5c4636'); pane('N', 3.05, 1.7, 1.0, 2.6, Y, glow('outg', '#2a3d70', .6), bars=2); b = bed(); lay(b, -.3, .9, 0, 0, 1.); b.scale = (2.15, 1.18, 1.05); [lay(pillow(('#ffffff', '#ffe9c0', '#d8ecff', '#ffd9e6')[i]), -1.75+i*.98, 2.35, .98, 0, .95) for i in range(4)]
    P = [('ninap', -.62, 1.42, 0, 'open'), ('mom', -1.42, 1.62, 0, 'closed')]+([('fam5', .35, 1.66, .06, 'open'), ('fam1', 1.30, 1.62, -.05, 'closed'), ('fam3', -1.55, -.15, 0, 'closed'), ('fam4', .05, -.15, 0, 'closed'), ('granny', 1.15, -.05, .05, 'open')] if v in '78' else [])
    for n, x, y, a, e in P:
        A = make(n); A.pose(ls=(.1, .1), rs=(.1, .1)); z = 1.12
        if v == '8' and n == 'ninap': A.sit(0); A.face('wide', 'o'); A.at(x, y-.5, 0, 1.06-.62*A.scale*.9); continue
        A.root.location = (x, y-1.42*A.scale*.98, z); A.root.rotation_euler = (-pi/2, 0, a); A.face('happy' if n == 'ninap' and v == '7' else e, 'smile' if n != 'fam5' else 'flat')
    q = blanket('#5a6fd0'); lay(q, -.3, .55, 1.32, 0, 1.); q.scale = (2.08, 1.02, 1.5)
    if v in '78':
        q = blanket('#c9665a'); lay(q, -.25, -1.25, 1.38, .03, 1.); q.scale = (2.0, .62, 1.5); B = Batch('elb'); [B.box(plain(c, .8), (x, y, 1.62), (.26, .30, .62), (r, a, 0), bevel=.06, seg=3) for x, y, r, a, c in ((-1.0, .75, .3, .5, '#f2e2c0'), (.85, .9, -.2, -.6, '#7a5bb0'), (.55, .15, .4, .3, '#c9668a'))]; B.done()
    B = Batch('mr'); w = wood('#7a5535'); [B.box(w, (x, 3.0, .45), (.8, .7, .9), bevel=.03) for x in (-3.0, 2.45)]; B.cyl(plain('#33363d', .5), (-3.0, 2.9, .96), .14, .12, n=16); B.cyl(glow('lant', '#ffd98a', 5.), (-3.0, 2.9, 1.17), .11, .3, n=16); B.cyl(plain('#33363d', .5), (-3.0, 2.9, 1.37), .15, .1, r2=.05, n=16); B.cyl(plain('#e8a0b0', .95, grain=.5), (3.1, -1.6, .012), 1.5, .02, n=44); B.cyl(plain('#fff0e6', .95, grain=.5), (3.1, -1.6, .02), 1.15, .02, n=44); [B.box(plain(c, .9), (x, -2.4+.3*i, .1), (.24, .5, .18), (0, 0, .4*i), bevel=.05, seg=3) for i, (x, c) in enumerate(((2.6, '#c9324a'), (3.0, '#3f7fc4'), (3.5, '#59b36a'), (3.9, '#6b4529')))]; B.done()
    nice(S, -X, X, -Y, Y, H, key=210, amb=.22, warm='#b8c4ff', fill=.3); S.light('POINT', (-2.9, 2.5, 1.6), 75, hexc('#ffb866')[:3], .25); S.light('POINT', (.5, -1.0, 2.8), 50, hexc('#ffc98a')[:3], .5)
RM = {'gymn': (gym, 'n', 27.5, 20.0, 0, 0, 1.7, 100), 'gymz': (gym, 'z', 27.5, 20.0, 0, 0, 1.7, 100), **{f'mb{v}': (momroom, v, 13.4, 10.6, 0, 0, 1.45, 160) for v in '278'}, 'twk': (towr, 'k', 10.6, 9.6, 0, 0, 1.6, 170), 'twko': (towr, 'ko', 10.6, 9.6, 0, 0, 1.6, 170), **{f'bk{v}': (bakery, v, 17.8, 12.9, 0, 0, 1.78, 150) for v in 'ndeat'}, 'lab': (lab, '', 15.9, 11.3, 0, 0, 1.6, 150), **{f'tw{v}': (towr, v, 10.6, 9.6, 0, 0, 1.6, 170) for v in ('n', 'd', 'w', 'nx', 'wx')}, 'klas': (klass, '', 14.4, 11.2, 0, 0, 1.65, 130), 'nrd': (nroom, 'd', 9.6, 8.4, 0, 0, 1.45, 190), 'nrn': (nroom, 'n', 9.6, 8.4, 0, 0, 1.45, 190), 'grn': (groom, '', 11.8, 9.2, 0, 0, 1.45, 170), 'hrn': (hroom, '', 12.6, 10.0, 0, 0, 1.7, 160)}
if __name__ == '__main__':
    lim = float(sys.argv[1]); t0 = time.time(); q = float(os.environ.get('Q', 1)); smp = int(os.environ.get('SMP', 16))
    for n in sys.argv[2:]:
        if os.path.exists(f'{OUT}/{n}.json') and q == 1: continue
        if time.time()-t0 > lim: print('time up at', n); break
        fn, v, w, h, x, y, z0, ppu = RM[n]; ppu = ppu*q; W, H = int(w*ppu), int(h*ppu); t = time.time(); MATS.clear(); actors._FM.clear(); S = Stage(W, H); S.engine('CYCLES', smp); c = S.sc.cycles; c.max_bounces = 4; S.mood_ = None; S.world('day', '#4f8fd6', '#ffe9cc', .4); S.sc.world = S.worlds['day']; S.sc.view_settings.exposure = .12; fn(S, v); r = S.sc.render; r.film_transparent = True; S.sc.view_layers[0].use_pass_z = True; r.use_persistent_data = False
        c = S.cam; c.data.type = 'ORTHO'; c.data.sensor_fit = 'HORIZONTAL'; c.data.ortho_scale = w; f = Vector((LY.FX, LY.FY, LY.FZ)); c.location = Vector((x, y, z0))-f*60; c.rotation_euler = f.to_track_quat('-Z', 'Y').to_euler(); c.data.clip_end = 200; c.data.clip_start = 1.; c.data.dof.use_dof = False
        r.image_settings.file_format = 'PNG'; r.image_settings.color_mode = 'RGBA'; r.filepath = f'/tmp/rm_{n}.png'; bpy.ops.render.render(write_still=True); import cv2; im = cv2.imread(r.filepath, -1); a = im[..., 3]; cv2.imwrite(f'{OUT}/{n}.jpg', im[..., :3], [1, 95]); cv2.imwrite(f'{OUT}/{n}.a.png', a)
        if q == 1: plates.S = S; z = depth(f'{OUT}/{n}', W, H); sx, sy = LY.scr(x, y, z0); z = np.where(z > 190, 400, z-60+LY.dep(x, y, z0)); np.savez_compressed(f'{OUT}/{n}.npz', z=np.clip((z+200)*100, 0, 65535).astype(np.uint16)); json.dump(dict(ppu=ppu, sx=sx, sy=sy, W=W, H=H, alpha=1), open(f'{OUT}/{n}.json', 'w'))
        print(n, W, H, round(time.time()-t, 1), 's', flush=True)
