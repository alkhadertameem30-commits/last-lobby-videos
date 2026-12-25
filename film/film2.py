"""Biscuit: the dog who gets lost every day."""
from base import *
import bmesh
from film1 import extra as extra1
KX, HX = 100., 300.
def hz(y): u = clamp((-6.5-y)/17.); return -5.2*(u*u*(3-2*u))
def px(y): return 1.6*math.sin((y+6)*.22)*clamp((-5-y)/6) - .0
def build(st):
    def mk(n):
        a = cast(n, False) if not n.startswith('x') else extra1(n)
        return a
    st.make = mk; st.world('day', '#3f8fdc', '#d6ecf8', .85, clouds=1); st.world('morn', '#6fa8e0', '#ffd9a8', .8, clouds=1); st.world('sunset', '#5a6fb0', '#ffb066', .75, clouds=1)
    B = Batch('ground'); B.box(cobble(), (0, 0, -.05), (90, 90, .1), bevel=0); B.done()
    ring(st, False, skip=(5, 6, 4.5, 5.5), special={9: (None, 'BAKERY'), 1: (None, 'SCHOOL'), 0: (None, 'POST')})
    for a in (100, 140, -140): p = bench(False); th = math.radians(a); p.location = (7.6*math.sin(th), 7.6*math.cos(th), 0); p.rotation_euler = (0, 0, -th)
    w = well(False); w.location = (0, 1.4, 0)
    for i in range(6):
        if i in (2, 3): continue
        a = i*pi/3; b = a+pi/3; bunting((9.8*math.sin(a+.28), 9.8*math.cos(a+.28), 3.7), (9.8*math.sin(b+.28), 9.8*math.cos(b+.28), 3.7), n=12)
    R = random.Random(3)
    for i in range(9):
        th = R.uniform(-2.2, 2.2); B = Batch('barrel'); B.lathe(wood('#8a5a35'), [(.3, 0), (.38, .4), (.3, .8), (0, .8)]); [B.cyl(plain('#3a3a40', .5, .7), (0, 0, z), .365 if z == .4 else .335, .05, n=28) for z in (.15, .4, .65)]
        for k in range(6): B.ball(plain(R.choice(['#e8455a', '#ffd34d', '#ffffff', '#ff8fb0']), .7), (R.uniform(-.2, .2), R.uniform(-.2, .2), .95+R.uniform(0, .12)), .1, sub=2); B.ball(plain('#4f8f3c', .9), (R.uniform(-.2, .2), R.uniform(-.2, .2), .87), .14, sub=2)
        B.done(loc=(12.1*math.sin(th), 12.1*math.cos(th), 0))
    hill(st); kitchen(st); st.dog = Dog(); st.actors['dog'] = st.dog; st.props['shoe'] = shoe(); st.props['shoe2'] = shoe()
    cs = ['#d8434f', '#3f8fc4', '#4f9a54', '#2b2b30', '#ef8a3c', '#8a5bb0', '#7a4a2a', '#ffffff', '#ef7fa0', '#2f9a94', '#5a4632', '#c9a13f']
    for i in range(12): st.props[f's{i}'] = shoe(cs[i])
    B = Batch('tagc'); B.box(plain('#d8353f', .45, grain=.1), (0, .06, 0), (2.4, .12, .34), bevel=.05, seg=3); [B.cyl(plain('#e9b93c', .25, .9), (x, -.02, 0), .06, .03, (pi/2, 0, 0)) for x in (-1., -.8, .8, 1.)]; B.cyl(plain('#c9962f', .3, .9), (0, -.02, -.2), .1, .04, (pi/2, 0, 0), n=24); B.cyl(plain('#f0c247', .28, .75), (0, -.04, -.82), .62, .07, (pi/2, 0, 0), n=48, bevel=.02); st.props['tagc'] = tg = B.done()
    for s_, z, sz in (('BISCUIT', -.62, .235), ('if found, please', -.86, .105), ('BRING ME HOME', -1.02, .125)): text(s_, sz, '#4a2c12', (0, -.0785, z), parent=tg, extrude=0)
    st.lights['key'] = st.light('AREA', (0, 0, 0), 0, hexc('#fff0dc')[:3], 1.8); st.lights['hang'] = st.light('POINT', (0, 0, 0), 0, hexc('#ffdcae')[:3], .15); st.lights['winl'] = st.light('AREA', (0, 0, 0), 0, hexc('#fff3dd')[:3], 1.4)

def hill(st):
    bm = bmesh.new(); n = 70; V = {}
    for i in range(n+1):
        for j in range(n+1):
            x = -32+64*i/n; y = -46+66*j/n; z = hz(y)-.012*max(0, abs(x)-7)**1.6+.12*math.sin(x*.9+y*.5)*clamp((abs(x)-2.5)/3); V[i, j] = bm.verts.new((x, y, z-.03))
    for i in range(n):
        for j in range(n): f = bm.faces.new((V[i, j], V[i+1, j], V[i+1, j+1], V[i, j+1])); f.smooth = True
    me = bpy.data.meshes.new('hill'); bm.to_mesh(me); bm.free(); me.materials.append(grass()); o = bpy.data.objects.new('hill', me); bpy.context.scene.collection.objects.link(o); o.location = (HX, 0, 0)
    bm = bmesh.new(); prev = None
    for k in range(90):
        y = -2.7-k*.42; c = px(y); w = 1.05+.12*math.sin(k*1.7); a = [bm.verts.new((c+q*w, y, hz(y)+.02)) for q in (-1, 1)]
        if prev: bm.faces.new((prev[0], prev[1], a[1], a[0]))
        prev = a
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); me = bpy.data.meshes.new('path'); bm.to_mesh(me); bm.free(); me.materials.append(cobble()); o = bpy.data.objects.new('path', me); bpy.context.scene.collection.objects.link(o); o.location = (HX, 0, 0)
    # the house: door in the middle that opens
    B = Batch('ah'); st_ = brick('#c4ab8b', '#a58c70'); bm_ = wood('#5c3a22'); pl = plaster('#d9e2d6'); w, h = 6.4, 2.9
    for x0, x1, z0, z1 in ((-3.2, -.72, 0, h), (.72, 3.2, 0, h), (-.72, .72, 2.76, h)): B.box(st_, ((x0+x1)/2, 0, (z0+z1)/2), (x1-x0, .3, z1-z0), bevel=0)
    B.box(st_, (0, 5, h/2), (w, .3, h), bevel=0); [B.box(st_, (q*3.2, 2.5, h/2), (.3, 5.2, h), bevel=0) for q in (-1, 1)]
    B.box(planks('#a5764a', .3, 'x'), (0, 2.4, .1), (6.2, 5, .06), bevel=0); B.box(plaster('#f0dcb4'), (0, 3.0, 1.5), (6, .1, 3), bevel=0); B.box(glow('hallglow', '#ffd9a0', .5), (.0, 2.9, 1.5), (.7, .06, .9), bevel=.02)
    for x in (-2, 2): window(B, x, -.17, 1.5, 1.15, 1.2, glass=glow('winh', '#cfe6f2', .25), shut='#7a9a5a' if 0 else None, box=True)
    B.box(pl, (0, 2.5, h+1.1), (w+.25, 5.25, 2.2), bevel=0); [B.box(bm_, (0, 2.5, z), (w+.36, 5.36, .2)) for z in (h+.05, h+2.2)]; [B.box(bm_, (x, -.14, h+1.1), (.17, .1, 2.2)) for x in (-3.2, -1.6, 0, 1.6, 3.2)]
    for x in (-2.4+.0, 2.4): B.box(bm_, (x, -.13, h+1.1), (2.4, .08, .13), (0, .9*(1 if x < 0 else -1), 0))
    window(B, 0, -.2, h+1.15, .9, 1.0, glass=glow('winh', '#cfe6f2', .25), box=True)
    sm = shingle('#6f7f58', '#54633f'); H = h+2.25; hd = 3.3; rh = 3.0; L = math.hypot(hd, rh); a = math.atan2(rh, hd)
    for sy in (-1, 1): B.box(sm, (0, 2.5+sy*hd/2, H+rh/2), (w+1.3, L+.1, .17), (sy*-a, 0, 0), bevel=.02)
    [B.poly(pl, [(q*(w/2+.1), -.1, H), (q*(w/2+.1), 5.1, H), (q*(w/2+.1), 2.5, H+2.55)]) for q in (-1, 1)]; B.box(brick('#a9735c', '#8d5a48', w=.3, h=.14), (2.0, 3.2, H+rh+.1), (.7, .7, 2.0)); B.box(brick('#8f887c', '#77705f'), (2.0, 3.2, H+rh+1.1), (.86, .86, .16))
    fr = wood('#4a2c1a'); [B.box(fr, (q*.78, -.12, 1.4), (.17, .3, 2.85)) for q in (-1, 1)]; B.box(fr, (0, -.12, 2.84), (1.8, .32, .2)); B.box(brick('#8f887c', '#77705f'), (0, -.75, .06), (2.3, 1.1, .16), bevel=.04)
    R = random.Random(12)
    for i in range(70):   # ivy + bushes
        q = R.choice((-1, 1)); B.ball(plain(R.choice(['#3f7a35', '#4f8f3c', '#5d9c3f']), .95), (q*R.uniform(2.75, 3.35), -.2, R.uniform(0, 4.6)), R.uniform(.09, .2), (1, .5, 1), sub=2)
    for x in (-2.4, -1.5, 1.5, 2.4): B.ball(plain('#4f8f3c', .95, grain=.9), (x, -.75, .25), .48, (1.1, .8, .8), sub=3); [B.ball(plain(R.choice(['#ff8fb0', '#ffffff', '#ffd34d']), .7), (x+R.uniform(-.4, .4), -1.1+R.uniform(-.05, .15), .3+R.uniform(-.1, .3)), .07, sub=2) for _ in range(7)]
    wf = plain('#f3ead8', .8)
    for q in (-1, 1):
        for i in range(11): x = q*(1.45+i*.42); B.box(wf, (x, -4.4, .45), (.14, .06, .9), bevel=.02); B.poly(wf, [(x-.07, -4.4, .9), (x+.07, -4.4, .9), (x, -4.4, 1.02)], .03)
        [B.box(wf, (q*3.55, -4.36, z), (4.5, .05, .1), bevel=.015) for z in (.3, .68)]
    B.box(fr, (-2.35, -5.0, .55), (.1, .1, 1.1)); B.box(plain('#c9473e', .5), (-2.35, -5.05, 1.2), (.32, .5, .32), bevel=.08, seg=3)
    B.done(loc=(HX, 0, 0)); B = Batch('ad'); B.box(planks('#3f7f6a', .2, 'x'), (.66, 0, 1.36), (1.32, .1, 2.66)); B.ball(plain('#d9b65a', .3, .9), (1.16, -.1, 1.1), .06, sub=2); B.box(plain('#d9b65a', .3, .9), (.66, -.07, 1.6), (.16, .05, .2), bevel=.02); st.props['door'] = B.done()
    for i, (x, y) in enumerate(((-6.5, -1), (6.8, .5), (-9, -9), (8.5, -8), (-6.2, -15), (7.4, -17), (-11, 3), (11, 5), (-5.2, 8), (5, 9), (-12, -20), (12, -24))): t = tree(seed=i+5, pine=i % 4 == 3); t.location = (HX+x, y, hz(y)-.05); t.scale = (1.25,)*3
    R = random.Random(6); B = Batch('fl')
    for i in range(330):
        y = R.uniform(-30, -5); x = R.uniform(-9, 9)
        if abs(x-px(y)) < 1.35: continue
        z = hz(y); c = R.choice(['#ffffff', '#ffd34d', '#ff8fb0', '#b58cff', '#ffffff']); B.ball(plain(c, .7), (x, y, z+.16), .065, (1, 1, .6), sub=1); B.box(plain('#4f8f3c', .9), (x, y, z+.06), (.03, .03, .2), bevel=0)
    for i in range(500):
        y = R.uniform(-28, -4.8); x = R.uniform(-8, 8)
        if abs(x-px(y)) < 1.2: continue
        B.cyl(plain('#5f9c3c', .95), (x, y, hz(y)+.1), .06, .28, (R.uniform(-.3, .3), R.uniform(-.3, .3), 0), r2=.005, n=5, smooth=False)
    B.done(loc=(HX, 0, 0))

def pancakes(B, x, y, z, n=4, s=1.):
    B.lathe(plain('#f5f7fa', .25), [(0, 0), (.24*s, .0), (.36*s, .04), (.37*s, .055), (.24*s, .025), (0, .02)], (x, y, z)); R = random.Random(n)
    for i in range(n): B.cyl(plain('#d99a4a', .75, grain=.1), (x+R.uniform(-.02, .02), y+R.uniform(-.02, .02), z+.055+i*.052), .235*s, .046, n=30, bevel=.018); B.cyl(plain('#f3cf8c', .8), (x, y, z+.055+i*.052), .239*s, .018, n=30)
    t = z+.055+n*.052-.02; B.box(plain('#fff0a0', .4), (x, y, t+.03), (.1, .1, .05), (0, 0, .4), bevel=.015); B.cyl(plain('#8a4312', .08), (x, y, t+.006), .16*s, .012, n=24); [B.box(plain('#8a4312', .08), (x+math.cos(a)*.235*s, y+math.sin(a)*.235*s, t-.07), (.045, .045, .16), (0, 0, a), bevel=.018) for a in (-1.3, -2.2, .3, 2.)]

def kitchen(st):
    B = Batch('kit'); wl = plaster('#f6e3b8'); bm = wood('#7a5030'); fl = planks('#b98a5c', .3, 'x'); wn = planks('#7fae9a', .2, 'xy')
    wx0, wx1, wz0, wz1 = .5, 2.3, 1.1, 2.6; cx = (wx0+wx1)/2
    B.box(fl, (0, -.5, -.05), (7.2, 7.4, .1), bevel=0); B.box(planks('#c9a57c', .4, 'x'), (0, -.5, 3.45), (7.2, 7.4, .1), bevel=0)
    for x0, x1, z0, z1 in ((-3.5, wx0, 0, 3.4), (wx1, 3.5, 0, 3.4), (wx0, wx1, 0, wz0), (wx0, wx1, wz1, 3.4)): B.box(wl, ((x0+x1)/2, 3.05, (z0+z1)/2), (x1-x0, .2, z1-z0), bevel=0)
    [B.box(wl, (q*3.55, -.5, 1.7), (.1, 7.4, 3.4), bevel=0) for q in (-1, 1)]; B.box(wl, (0, -4.25, 1.7), (7.2, .1, 3.4), bevel=0)
    B.box(wn, (0, 2.93, .5), (7, .05, 1.), bevel=0); B.box(bm, (0, 2.9, 1.02), (7, .1, .08)); [B.box(wn, (q*3.48, -.5, .5), (.05, 7.4, 1.), bevel=0) for q in (-1, 1)]
    for x in (-2.3, 0, 2.3): B.box(bm, (x, -.5, 3.3), (.18, 7.4, .2))
    for sx in (wx0, wx1): B.box(bm, (sx, 3.05, 1.85), (.1, .3, 1.7))
    for sz in (wz0, wz1): B.box(bm, (cx, 3.05, sz), (2.05, .32, .1))
    cu = plain('#e8604f', .9, grain=.2)
    for q in (-1, 1): [B.box(cu, (cx+q*(1.05-.1*i), 2.86-.02*(i % 2), 1.95), (.12, .07, 1.55), bevel=.03) for i in range(3)]
    B.box(cu, (cx, 2.86, 2.72), (2.4, .1, .22), bevel=.03); B.cyl(plain('#c9962f', .3, .9), (cx, 2.84, 2.86), .02, 2.6, (0, pi/2, 0))
    # stove + shelf + frames
    B.box(plain('#3a4048', .4, .4), (-2.5, 2.35, .55), (1.3, .95, 1.1), bevel=.04); B.box(plain('#22262b', .3, .5), (-2.5, 1.86, .5), (.8, .04, .55), bevel=.02); [B.cyl(plain('#1b1d20', .4, .5), (-2.8+i*.6, 2.35, 1.11), .2, .03) for i in range(2)]; B.cyl(plain('#2a2d32', .35, .6), (-2.2, 2.35, 1.16), .24, .06); B.cyl(plain('#d99a4a', .7), (-2.2, 2.35, 1.2), .19, .03); B.box(plain('#2a2d32', .5), (-2.2, 1.98, 1.17), (.05, .4, .04)); B.lathe(plain('#d8434f', .25), [(0, 0), (.2, 0), (.23, .12), (.15, .27), (0, .3)], (-2.8, 2.35, 1.13)); B.cyl(plain('#3a4048', .4, .4), (-2.5, 2.7, 2.3), .14, 2.3)
    B.box(bm, (-1.0, 2.8, 2.05), (1.5, .34, .06)); [B.lathe(plain(c, .4), [(0, 0), (.09, 0), (.1, .2), (.07, .24), (0, .26)], (-1.5+i*.25, 2.8, 2.08)) for i, c in enumerate(('#5fa8d9', '#ffcf4a', '#ef5b5b', '#59b36a', '#ffffff'))]
    for x, z, c in ((-1.4, 2.65, '#8fc4e0'), (-.75, 2.6, '#e8c48f'), (.0, 1.75, '#a8d08f')): B.box(bm, (x, 2.92, z), (.5, .05, .42)); B.box(plain('#fff8ea', .7), (x, 2.89, z), (.42, .02, .34), bevel=0); B.box(plain(c, .7), (x, 2.875, z), (.34, .02, .26), bevel=0); B.ball(plain('#7a5a3a', .7), (x, 2.865, z-.03), .06, (1, .2, 1.2), sub=2)
    B.box(plain('#4f7f9a', .95, grain=.6), (0, -1.6, .02), (3.6, 2.2, .03), bevel=.01); B.box(plain('#f0e2c0', .95, grain=.6), (0, -1.6, .025), (3.2, 1.8, .03), bevel=.01); B.box(plain('#4f7f9a', .95, grain=.6), (0, -1.6, .03), (2.9, 1.5, .03), bevel=.01)
    B.lathe(plain('#d8434f', .4), [(.05, .2), (.36, 0), (.34, 0), (.04, .18)], (0, -.3, 2.62)); B.ball(glow('bulb', '#ffe2b0', 8), (0, -.3, 2.66), .09, sub=2); B.cyl(plain('#2b2b30', .5), (0, -.3, 3.08), .012, .6)
    # dog bed
    B.lathe(plain('#8a5a9a', .95, grain=.5), [(0, .06), (.45, .06), (.52, .2), (.62, .22), (.68, .1), (.66, 0), (0, 0)], (-2.6, -.2, 0))
    B.done(loc=(KX, 0, 0)); B = Batch('tbl'); B.cyl(wood('#8a5a35'), (0, 0, .5), .12, 1.0); B.cyl(wood('#8a5a35'), (0, 0, .04), .5, .08, r2=.3); B.box(gingham(), (0, 0, 1.06), (3.3, 1.25, .06), bevel=.02); B.box(gingham(), (0, -.63, .93), (3.3, .03, .3), bevel=0); [B.box(gingham(), (q*1.66, 0, .93), (.03, 1.25, .3), bevel=0) for q in (-1, 1)]
    pancakes(B, -.62, -.12, 1.09, 5); pancakes(B, .62, -.12, 1.09, 4)
    for x in (-.62, .62): [B.box(plain('#cfd3da', .25, .95), (x+q*.42, -.14, 1.1), (.03, .3, .012), bevel=.004) for q in (-1, 1)]; B.lathe(plain('#ffffff', .3), [(0, 0), (.09, 0), (.1, .19), (.09, .19), (.08, .02), (0, .02)], (x*.42, .28, 1.09)); B.cyl(plain('#fff6e6', .3), (x*.42, .28, 1.24), .085, .01)
    B.lathe(plain('#8a4312', .12), [(0, 0), (.1, 0), (.11, .16), (.05, .25), (.05, .32), (0, .33)], (0, -.3, 1.09)); B.cyl(plain('#d8434f', .4), (0, -.3, 1.44), .055, .05); st.props['table'] = B.done()
    for x in (-.78, .78): B = Batch('ch'); B.box(wood('#a5764a'), (0, 0, .63), (.72, .66, .08)); [B.box(wood('#a5764a'), (q*.31, r*.27, .3), (.08, .08, .62)) for q in (-1, 1) for r in (-1, 1)]; [B.box(wood('#a5764a'), (q*.31, .3, 1.1), (.08, .08, .95)) for q in (-1, 1)]; [B.box(wood('#a5764a'), (0, .3, z), (.62, .05, .13)) for z in (1.05, 1.4)]; st.props[f'ch{int(x > 0)}'] = B.done()
    # outside
    B = Batch('kout'); B.box(grass(), (0, 11, -.08), (34, 16, .1), bevel=0); sb = brick('#c4ab8b', '#a58c70')
    for x0, x1, z0, z1 in ((-3.7, wx0-.05, 0, 3.6), (wx1+.05, 3.7, 0, 3.6), (wx0-.05, wx1+.05, 0, wz0-.05), (wx0-.05, wx1+.05, wz1+.05, 3.6)): B.box(sb, ((x0+x1)/2, 3.25, (z0+z1)/2), (x1-x0, .18, z1-z0), bevel=0)
    B.box(bm, (cx, 3.42, wz0-.02), (2.2, .3, .1)); R = random.Random(4)
    for i in range(12): B.ball(plain(R.choice(['#e8455a', '#ffd34d', '#ff8fb0', '#ffffff']), .7), (cx-1+i*.18, 3.46, wz0+.08+R.uniform(0, .05)), .06, sub=2); B.ball(plain('#4f8f3c', .9), (cx-1+i*.18, 3.44, wz0+.03), .08, sub=2)
    B.done(loc=(KX, 0, 0)); 
    for i, x in enumerate((-6, -1.5, 4.5, 8)): t = tree(seed=40+i); t.location = (KX+x, 10+(i % 2)*2, 0); t.scale = (1.2,)*3

# ------------------------------------------------------------ moods
def town(st, e=.2, morn=False): st.mood('morn' if morn else 'day', 4.6, (1, .88, .7) if morn else (1, .93, .8), (.9, 0, .62), .75, (.75, .86, 1), exp=e, win=.25, lamp=.3)
def onhill(st, e=.2, sun=(1, .92, .78), w='day', rot=(.95, 0, .55)): st.mood(w, 4.6, sun, rot, .8, (.78, .88, 1), exp=e, win=.25, lamp=.3)
def inkit(st, k=1.): st.mood('day', 0, exp=.45, win=.25, lamp=.3); st.Lt('key', 95*k, (KX-1.7, -3.6, 2.9)); st.lights['key'].rotation_euler = (.95, 0, -.4); st.Lt('hang', 75*k, (KX, -.3, 2.4)); st.Lt('winl', 130*k, (KX+1.4, 3.7, 2.6)); st.lights['winl'].rotation_euler = (-1.15, 0, 0)
def tbl(st): st.O('table', (KX, .15, 0)); st.O('ch0', (KX-.78, 1.2, 0)); st.O('ch1', (KX+.78, 1.2, 0))
W = lambda a: (KX+a[0], a[1], a[2])
H = lambda a: (HX+a[0], a[1], a[2])
def P(n, off=False):
    a = S.P(n); 
    if hasattr(a, 'feet'): a.off('l', off); a.off('r', False)
    return a
def dogm(shoe_='shoe', sc=1.):
    """shoe in the dog's mouth"""
    d = S.dog; bpy.context.view_layer.update(); p = d.mouth.matrix_world.translation; y = d.root.rotation_euler[2]; S.O(shoe_, (p.x, p.y, p.z-.10), (0, .12, y+pi/2), sc)
def D():
    if 'a:dog' not in S.used: S.dog.root.location = (0, 0, -80)
    S.used.add('a:dog'); S.dog.root.scale = (1, 1, 1); return S.dog

# ------------------------------------------------------------ shots
def s_hook(t, T):
    town(S); d = D(); y = lerp(1.2-5.5, -6.6, t/T); d.at(.05*math.sin(t*3), y-.2, 0).walk(t, 2.0, run=True, head=(.02, .08*math.sin(t*5), .06*math.sin(t*4)), wag=1.2, open_=.12); dogm()
    for i, (n, x, yy, yw) in enumerate((('lily', -2.6, -2.2, .7), ('post', 2.7, -1.6, -.6), ('baker', -3.7, .2, .6))): a = P(n); a.at(x, yy, yw).idle(t, i, head=(.1, 0, 0)); a.face('open', 'smile')
    S.cam_(t/T, (.25, -10.4, .72), (0, -5.0, .85), (.1, -10.0, .66), (0, -6.6, .82), lens=36, shake=.03)
def s_hook2(t, T):
    town(S); d = D(); tl = seg(t, .35, .75, back); d.at(0, -5, .12).sit(t, head=(-.05, .0, .36*tl), wag=.8, open_=.10); dogm(); S.cam_(t/T, (.2, -8.4, 1.15), (0, -5.3, 1.12), (.1, -7.6, 1.18), (0, -5.3, 1.18), lens=42, dof=(0, -5.5, 1.2), f=3)
def wellsit(t, day=0):
    f = P('finn'); f.at(-.35, -.05, .05, .13); return f
def s_well(t, T):
    town(S); f = wellsit(t); u = seg(t, .5, 2.6, lambda x: clamp(x)); f.sit(t, head=(.05+.1*u, -.75*seg(t, .9, 1.5), 0), ls=(.35, .06), rs=(.35, .06), le=.5, re=.5); f.face('open', 'smile' if t < 1.3 else 'o', -.05); d = D(); x, y = lerp((4.4, -3.6), (1.0, -1.7), u); d.at(x, y, -(pi/2-.55))
    (d.walk(t, 1.9, open_=.1) if u < 1 else d.stand(t, open_=.1)); dogm(); S.cam_(t/T, (1.2, -6.9, 1.75), (.4, -.6, 1.3), (.9, -6.2, 1.65), (.4, -.6, 1.25), lens=34)
def s_drop(t, T):
    town(S); f = wellsit(t); f.sit(t, head=(.3, 0, 0)); k = seg(t, .35, .62, lambda x: clamp(x)**2); d = D(); d.at(.55, -1.95, pi-.5).stand(t, head=(.45-.1*k, .1, 0), open_=.12+.35*k); z = lerp(.62, .30, k)+.07*abs(math.sin(clamp((t-.62)/.35)*pi)) ; S.O('shoe', (-.18, -1.02, z-.05), (.15*(1-k), 0, .5+.3*k)); S.cam_(t/T, (-1.5, -3.3, .95), (-.05, -.9, .5), (-1.2, -2.9, .85), (-.05, -.9, .45), lens=36)
def s_shoe(t, T):
    town(S); S.O('shoe', (0, -4, .0), (0, 0, .7+.35*ease(t/T)), 1.5); d = D(); d.at(-.75, -2.4, -.3).sit(t, head=(.2, 0, .1), open_=.18); S.cam_(t/T, (.45, -6.0, .95), (0, -3.9, .42), (.2, -5.6, .72), (0, -3.9, .38), lens=40, dof=(0, -4.1, .3), f=2.4)
def s_tag(t, T):
    town(S); d = D(); 
    if t < 1.05: f = P('finn'); f.at(-.95, -5.35, .85).pose(ll=1.4, rl=.1, lk=1.5, rk=1.4, hip=-.48, rs=(.9, .15), ls=(1.35, -.15), re=.5, le=.3, head=(.15, .1, 0)); f.face('open', 'smile'); d.at(.25, -5.4, -.15).sit(t, head=(-.1, .2, .1), open_=.15); S.cam_(t/1.05, (.25, -9.2, 1.35), (-.2, -5.5, 1.05), (.2, -8.6, 1.3), (-.15, -5.5, 1.05), lens=36)
    else: q = t-1.05; S.O('tagc', (0, -6, 2.2), (0, .10*math.sin(t*2.2), .06*math.sin(t*1.3)), 1.); d.at(0, -3.6, 0).sit(t, head=(0, 0, .1), open_=.15); S.cam_(q/(T-1.05), (.25, -9.1, 1.6), (0, -6, 1.62), (.05, -8.5, 1.52), (0, -6, 1.5), lens=42, dof=(0, -6.1, 1.5), f=2.6)
def s_pick(t, T):
    town(S); f = P('finn'); u = t/T
    y = -3.6+t*1.25; f.at(-.55, y-1.4, pi+.05).walk(t, 1.3, head=(.05, .1, 0), rs=(.55, .1), re=1.1); S.hold('shoe', f, 'r', (0, -.05, -.14), (0, 0, pi), 1.); d = D(); d.at(.75, y-.6, pi-.1).walk(t, 1.8, head=(0, .35*math.sin(t*1.5), 0)); S.cam_(u, (.3, -10.6, 1.7), (0, -2.5, 1.4), (.2, -9.0, 1.8), (0, -.5, 1.5), lens=34)
def pastf(side, i, who):
    def g(t, T):
        town(S); th = 2*pi*i/11; c = Vector((math.sin(th), math.cos(th))); tn = Vector((c.y, -c.x))*side; s_ = lerp(-1.5, 1.0, t/T); p = c*9.4+tn*s_; q = c*9.4+tn*(s_+1.5); yw = math.atan2(tn.x, -tn.y); f = P('finn'); f.at(p.x, p.y, yw).walk(t+i, 1.45, rs=(.5, .1), re=1.1, head=(0, .15, 0)); f.face('open', 'smile'); S.hold('shoe', f, 'r', (0, -.05, -.14), (0, 0, yw), 1.); d = D(); d.at(q.x, q.y, yw).walk(t+i, 1.9, open_=.15)
        for k, n in enumerate(who): a = P(n); e = c*11.6+tn*(-1.75+3.5*k); a.at(e.x, e.y, math.atan2(-c.x, c.y)+.1).idle(t, k, rs=(2.3+.0, .2) if k == 0 else (.05, .06), re=.5+.35*math.sin(t*9) if k == 0 else .1); a.face('happy', 'smile')
        m = c*9.8+tn*.2; cam = c*2.3+tn*(.3); S.cam_(t/T, (cam.x, cam.y, 1.7), (m.x, m.y, 1.75), (cam.x+tn.x*.6, cam.y+tn.y*.6, 1.7), (m.x+tn.x*.5, m.y+tn.y*.5, 1.75), lens=34)
    return g
def s_hill(t, T):
    onhill(S); u = t/T; y = -21+t*2.0; f = P('finn'); f.at(HX+px(y), y, pi, hz(y)).walk(t, 1.5, rs=(.5, .1), re=1.1, lean=.12); d = D(); y2 = y+1.9; d.at(HX+px(y2)+.3, y2, pi, hz(y2)).walk(t, 2.1); S.hold('shoe', f, 'r', (0, -.05, -.14), (0, 0, pi), 1.); S.O('door', H((-.66, -.02, .12)), (0, 0, 0)); S.cam_(u, H((3.4, -31.5, -4.0)), H((.2, -9, 1.0)), H((2.2, -29.5, -3.2)), H((.1, -8, 1.3)), lens=36)
def s_nobody(t, T):
    onhill(S, .12); S.O('door', H((-.66, -.02, .12))); f = P('finn'); f.at(HX+.35, -6.4, pi-.05, .0).idle(t, amp=.4, head=(-.15, 0, 0), rs=(.4, .1), re=1.0); S.hold('shoe', f, 'r', (0, -.05, -.14), (0, 0, pi)); d = D(); d.at(HX-.75, -5.8, pi+.1).stand(t); S.cam_(t/T, H((.9, -11.4, .75)), H((0, 0, 3.0)), H((.5, -10.2, .85)), H((0, 0, 2.9)), lens=30)
def porch(t, o=1.):
    onhill(S, .22, rot=(1.05, 0, .35)); S.O('door', H((-.66, .1, .12)), (0, 0, 1.75*o)); set_glow('hallglow', 1.2)
def s_door(t, T):
    o = seg(t, .25, .8, eout); porch(t, o); a = P('albert', True); st_ = seg(t, .6, 1.3); a.at(HX, lerp(.25, -.55, st_), 0, .14).idle(t, amp=.6, head=(.12, 0, .04)); a.face('open', 'smile', -.05, .02)
    f = P('finn'); f.at(HX+1.0, -3.2, pi-.25).idle(t, amp=.3, rs=(.5, .1), re=1.1); d = D(); d.at(HX-1.0, -2.8, pi+.3).stand(t, wag=1.4)
    if t < 1.55: S.cam_(t/1.55, H((.1, -7.6, 1.9)), H((0, 0, 1.65)), H((.05, -7.0, 1.85)), H((0, 0, 1.65)), lens=36)
    else: f.at(HX+1.9, -3.4, pi-.2); d.at(HX-2.0, -3.0, pi+.2); k = (t-1.55)/(T-1.55); a.pose(lk=.0, ll=.22+.12*math.sin(t*6), head=(.35, 0, 0)); S.cam_(k, H((.5, -4.3, 1.5)), H((.05, -.5, 1.55)), H((.3, -3.0, .6)), H((.05, -.6, .42)), lens=36, e=ease)
def s_found(t, T):
    porch(t); a = P('albert', True); j = seg(t, 0, .35); a.at(HX, -.5, .05, .14).idle(t, amp=.8, ls=(1.5*j+.2*math.sin(t*7), .45), rs=(1.5*j+.2*math.sin(t*7+1), .45), le=.7, re=.7, head=(-.05, .12*math.sin(t*3), .05)); a.talk(t, S.spk(27.6, 30.6), 'grin', 'happy' if t < 1.3 or t > 2.6 else 'open', -.12, .05); d = D(); d.at(HX-1.15, -1.9, .6).stand(t, wag=1.5, open_=.2); S.cam_(t/T, H((.45, -5.6, 2.1)), H((-.1, -.5, 1.85)), H((.25, -4.9, 2.1)), H((-.1, -.5, 1.95)), lens=39)
def s_comein(t, T):
    porch(t); a = P('albert', True); w = .35*math.sin(t*9); a.at(HX+.25, -.5, .3, .14).idle(t, amp=.8, rs=(1.3, .5), re=1.1+w, ls=(.2, .1), le=.3, head=(0, .2, .08)); a.talk(t, S.spk(30.9, 33.1), 'smile', 'open' if t < 1.4 else 'happy', -.1, .04); f = P('finn'); f.at(HX+1.45, -2.4, pi-.5).idle(t, amp=.4, rs=(.5, .1), re=1.1, head=(-.1, 0, 0)); d = D(); u = seg(t, .3, 2.2, clamp); d.at(HX-.75+.1*u, lerp(-3.0, 1.0, u), pi, .1*u).walk(t, 2.0, wag=1.4); S.cam_(t/T, H((-.5, -6.6, 1.9)), H((.25, -.5, 1.65)), H((-.3, -5.9, 1.9)), H((.25, -.5, 1.7)), lens=37)
def s_plates(t, T):
    inkit(S); tbl(S); S.cam_(t/T, W((-1.15, -2.1, 1.95)), W((-.5, .05, 1.2)), W((.95, -2.0, 1.9)), W((.4, .05, 1.2)), lens=36, dof=W((lerp(-.6, .6, ease(t/T)), -.1, 1.25)), f=3.2)
def table2(t):
    inkit(S); tbl(S); a = P('albert', True); f = P('finn'); a.at(KX-.8, 1.14, .16, -.17); f.at(KX+.78, 1.14, -.2, .06); return a, f
def s_talk(t, T):
    a, f = table2(t); a.sit(t, head=(0, .3, .04), rs=(1.6+.3*math.sin(t*6), .3), re=.9, ls=(1.0, .0), le=.8); f.sit(t, 1, head=(-.05, -.35, 0), ls=(1.0, 0), rs=(1.0, 0), le=.7, re=.7); a.talk(t, True, 'grin', 'open', -.1, .03); f.face('happy', 'grin'); d = D(); d.at(KX+.0, 1.9, 0).sit(t, head=(-.1, .3*math.sin(t*2), 0), open_=.2); S.cam_(t/T, W((.0, -3.9, 1.95)), W((0, .8, 1.6)), W((0, -3.5, 1.9)), W((0, .8, 1.62)), lens=33)
def s_stories(t, T):
    a, f = table2(t); q = math.sin(t*5.5); a.sit(t, head=(-.08, .2, .08*q), ls=(1.15-.25*q, .08), rs=(2.0-.35*q, .6), le=1.0, re=.35); a.talk(t, True, 'grin', 'wide' if t < 1.1 else 'happy', -.1, .06); L = abs(math.sin(t*8))*.05; f.sit(t, 1, head=(-.18-L, -.25, -.06), ls=(1.2, .1), rs=(1.2, .1), le=1.3, re=1.3); f.face('wide' if t < .9 else 'happy', 'o' if t < .9 else 'grin', -.1, .05); d = D(); d.at(KX+.0, 1.9, 0).sit(t, head=(-.1, -.3*q, .15*q), open_=.25); S.cam_(t/T, W((-.35, -3.0, 1.95)), W((0, .9, 1.72)), W((.3, -2.8, 1.95)), W((0, .9, 1.72)), lens=35)
def again(day):
    def g(t, T):
        town(S, .2, day == 1); c = 1.02 if day == 0 else 1.0
        f = P('finn'); d = D(); 
        if day == 0:
            f.at(-.35, -.05, .05, .13).sit(t, head=(.12, -.5, 0), ls=(1.0, .05), rs=(1.0, .05), le=1.2, re=1.2); f.face('open' if t > 1.1 else 'wide', 'o' if t < 1.1 else 'smile', -.05, .03)
            if t < 1.05: d.at(1.15, -1.7, -1.25).stand(t, open_=.1, wag=1.4); dogm(); S.cam_(t/1.05, (1.0, -8.2, 1.7), (.4, -.8, 1.25), (.9, -7.7, 1.7), (.4, -.8, 1.25), lens=36)
            elif t < 1.95: d.at(0, -5, -.1).sit(t, head=(0, 0, .15), open_=.1); dogm(); S.cam_((t-1.05)/.9, (.3, -8.0, 1.2), (0, -5.3, 1.15), (.2, -7.6, 1.2), (0, -5.3, 1.15), lens=46)
            else: S.O('shoe', (0, -4, 0), (0, 0, -.5), 1.5); S.cam_((t-1.95)/(T-1.95), (.3, -5.8, .75), (0, -4, .3), (.2, -5.5, .7), (0, -4, .3), lens=44, dof=(0, -4.1, .3), f=3)
        else:
            if t < .95: f.at(-1.0, -3.9, .35).idle(t, amp=.3, ls=(1.0, -.28), rs=(1.0, -.28), le=1.5, re=1.5, head=(.15, -.35, .06)); f.face('stern', 'flat', -.1); d.at(.75, -4.0, -.35).sit(t, head=(0, .4, 0), open_=.1, wag=1.4); dogm(); S.cam_(t/.95, (.1, -9.0, 1.6), (-.1, -4, 1.3), (.1, -8.6, 1.55), (-.1, -4, 1.3), lens=36)
            elif t < 1.8: d.at(0, -5, .1).sit(t, head=(0, 0, -.2), open_=.1); dogm(); S.cam_((t-.95)/.85, (-.3, -8.3, 1.2), (.05, -5.3, 1.15), (-.2, -7.9, 1.2), (.05, -5.3, 1.15), lens=44)
            else: S.O('shoe', (0, -4, 0), (0, 0, .6), 1.5); S.cam_((t-1.8)/(T-1.8), (-.3, -5.6, .7), (0, -4, .3), (-.2, -5.3, .65), (0, -4, .3), lens=46, dof=(0, -4.1, .3), f=3)
    return g
def s_wow(t, T):
    town(S); d = D(); f = P('finn')
    if t < 1.7: f.at(0, -4.5, .1).idle(t, amp=.4, ls=(.1, .05), rs=(2.2, .1), re=1.75, head=(.12, -.2, .1)); f.talk(t, S.spk(46.6, 47.3), 'flat', 'stern', .0, .02); S.cam_(t/1.7, (.2, -7.6, 1.75), (0, -4.5, 1.78), (.1, -7.1, 1.75), (0, -4.5, 1.8), lens=42)
    else: q = t-1.7; tl = back(clamp((q-.5)/.35)); d.at(0, -5, 0).sit(t, head=(-.05, 0, .42*tl-.0), wag=.35, open_=.24 if q > 1.6 else .02); S.cam_(q/(T-1.7), (.0, -8.2, 1.2), (0, -5.3, 1.16), (0, -7.0, 1.25), (0, -5.3, 1.2), lens=44, dof=(0, -5.5, 1.2), f=2.6)
def s_early(t, T):
    if t < 2.05: onhill(S, .1, (1, .82, .6), 'morn', (1.25, 0, .9)); S.O('door', H((-.66, -.02, .12))); f = P('finn'); u = t/2.05; f.at(HX+lerp(.6, 1.95, ease(u)), lerp(-4.6, -1.75, u), pi-.3, .0).walk(t, 1.2, lean=.32, ls=(1.1, .1), rs=(1.1, .1), le=1.5, re=1.5, head=(-.2, 0, 0)); S.cam_(u, H((-1.0, -9.4, 1.7)), H((1.0, -.8, 1.6)), H((-.4, -8.4, 1.7)), H((1.3, -.6, 1.6)), lens=34)
    else: q = t-2.05; inkit(S, .9); tbl(S); f = P('finn'); up = seg(q, .0, .4, back); f.at(KX+1.4, 3.9, 0, -.75+.87*up).idle(t, amp=.2, head=(.12, .25, .04)); f.face('open', 'flat', .05, .03); S.cam_(q/(T-2.05), W((1.25, .9, 1.95)), W((1.4, 3.5, 1.88)), W((1.3, 1.25, 1.95)), W((1.4, 3.5, 1.88)), lens=36)
AX, AY = 1.35, .1
def through(t, u=0., z=0.): S.cam_(u, W((1.55, 4.75, 2.0)), W((1.25, .2, 1.2)), W((1.5, 4.35, 1.98)), W((1.25, .2, 1.2)), lens=30)
def s_takeoff(t, T):
    inkit(S, 1.1); S.O('ch1', W((AX, AY, 0)), (0, 0, pi)); a = P('albert', t > 1.45); a.at(KX+AX, AY, pi, -.17); k = seg(t, .15, .7); p = seg(t, 1.45, 2.0); a.sit(t, head=(.4*k-.2*p, 0, 0), lean=.35*k*(1-p), ls=(1.25*k, -.1), rs=(1.25*k, -.25), le=.25, re=.25); a.pose(ll=1.5+.18*k*(1-p), rl=1.5, lk=1.25-.4*k*(1-p), rk=1.5, head=(.42*k-.25*p, 0, 0), lean=.38*k*(1-p), ls=(1.05*k+.1, -.12), rs=(1.05*k+.1, -.12), le=.35+.4*p, re=.35+.4*p); a.face('down', 'smile'); d = D(); d.at(KX+AX-1.35, AY+1.0, -1.9).sit(t, open_=.18, wag=1.3)
    if t > 1.45: S.O('shoe', W(lerp((AX-.25, AY+.95, .55), (AX-.05, AY+.75, 1.2), p)), (0, 0, pi+.4*p), 1.05)
    through(t, t/T)
def s_give(t, T):
    inkit(S, 1.1); S.O('ch1', W((AX, AY, 0)), (0, 0, pi)); a = P('albert', True); a.at(KX+AX, AY, pi, -.17); k = seg(t, .1, .65); a.pose(ll=1.5, rl=1.5, lk=1.5, rk=1.5, head=(.2, -.35, 0), lean=.18, ls=(1.05, .0), rs=(1.1+.1*k, .12), le=.6-.3*k, re=.5); a.face('open', 'smile'); d = D(); d.at(KX+AX-.95, AY+1.25, -2.45+pi-.0).sit(t, open_=.1, wag=1.5); d.root.rotation_euler = (0, 0, .75+0)
    if t < .7: S.O('shoe', W(lerp((AX-.1, AY+.8, 1.2), (AX-.55, AY+.85, 1.05), k)), (0, 0, pi+.5))
    else: dogm()
    S.cam_(t/T, W((2.75, 2.85, 1.85)), W((.95, .55, 1.3)), W((2.55, 2.7, 1.8)), W((.9, .6, 1.3)), lens=29)
def s_goon(t, T):
    inkit(S, 1.1); S.O('ch1', W((-.9, 1.5, 0)), (0, 0, .4)); a = P('albert', True); q = t*4; a.at(KX-.45, .1, 0); a.root.rotation_euler = (0, 0, .75); a.pose(ll=1.45, rl=.1, lk=1.55, rk=1.45, hip=-.48, lean=.12, rs=(.3, .1), re=.6, ls=(1.2+.06*math.sin(q), -.05), le=.3+.1*math.sin(q), head=(.12, -.1, .06)); a.talk(t, S.spk(58.7, 60.9), 'smile', 'open' if t < 1.7 else 'happy', .12, .03)
    d = D(); u = seg(t, 2.5, 3.3, ein); d.at(KX+.95+.5*u, -.35-2.2*u, -1.0+1.0*seg(t, 2.25, 2.6)); (d.sit(t, head=(-.15, -.1, .1), wag=1.6, open_=.1) if t < 2.35 else d.walk(t, 2.4, wag=1.5, open_=.1)); dogm(); S.cam_(t/T, W((.1, -3.95, 1.6)), W((.25, .0, 1.25)), W((.15, -3.5, 1.55)), W((.25, .0, 1.27)), lens=35)
def s_lonely(t, T):
    if t < 1.5: inkit(S, .9); f = P('finn'); f.at(KX+1.4, 3.9, 0, .12).idle(t, amp=.2, head=(.12, .2, .06)); f.face('sad', 'flat', .32, .02); S.cam_(t/1.5, W((1.3, 1.4, 1.98)), W((1.4, 3.6, 1.92)), W((1.35, 1.75, 1.97)), W((1.4, 3.6, 1.92)), lens=44)
    else: q = (t-1.5)/(T-1.5); inkit(S, .55); tbl(S); a = P('albert', True); a.at(KX-.8, 1.14, .1, -.17).sit(t, head=(.22, .35, .04), ls=(.95, -.05), rs=(.95, -.05), le=.75, re=.75); a.face('sad' if t % 2.4 > .15 else 'closed', 'flat', .28, .01); S.cam_(q, W((.4, -3.0, 1.9)), W((0, .9, 1.6)), W((.5, -4.0, 2.0)), W((0, .9, 1.55)), lens=35)
def s_didnt(t, T):
    onhill(S, .15, (1, .86, .66), 'morn', (1.15, 0, .5)); g = seg(t, .55, .9); f = P('finn'); S.O('door', H((-.66, -.02, .12))); f.at(HX+1.1, -4.2, .15).idle(t, amp=.4, head=(.12-.17*g, .1, .06)); f.face('sad' if t < .6 else 'open', 'flat' if t < .6 else 'smile', .25*(1-g), .02); S.cam_(t/T, H((1.4, -7.4, 1.7)), H((1.1, -4.2, 1.76)), H((1.35, -7.0, 1.7)), H((1.1, -4.2, 1.78)), lens=42, dof=H((1.1, -4.5, 1.8)), f=2.6)
def s_again(t, T):
    o = seg(t, .5, .95, eout); porch(t, o); a = P('albert', True); a.at(HX-.1, lerp(.25, -.5, seg(t, .75, 1.3)), .15, .14).idle(t, amp=.6, head=(.15, 0, .04)); a.face('open', 'smile', -.08, .03); f = P('finn'); kn = .25*math.sin(t*26)*(t < .5); f.at(HX+1.05, -2.2, pi-.75).idle(t, amp=.3, rs=(lerp(1.7, 1.05, seg(t, .5, .9))+kn, .05), re=lerp(.8, .45, seg(t, .5, .9)), head=(-.12, .35, 0)); f.talk(t, S.spk(66.85, 68.2), 'smile', 'open')
    if t > .6: S.hold('shoe', f, 'r', (0, -.12, .08), (0, 0, pi-.7))
    d = D(); d.at(HX-1.2, -2.2, pi+.45).sit(t, wag=1.6); S.cam_(t/T, H((-1.0, -7.0, 1.9)), H((.1, -.8, 1.5)), H((-.7, -6.3, 1.85)), H((.1, -.8, 1.55)), lens=37)
def s_smiled(t, T):
    porch(t); a = P('albert', True); a.at(HX, -.5, .05, .14).idle(t, amp=.5, ls=(1.0, -.12), rs=(1.0, -.12), le=.62, re=.62, head=(.04, .08*math.sin(t*2), .09)); a.talk(t, S.spk(70.2, 71.5), 'grin', 'happy' if t < 1.6 or t > 3.1 else 'open', -.05, .05); bpy.context.view_layer.update(); p = (a.J['l'][4].matrix_world.translation+a.J['r'][4].matrix_world.translation)/2; S.O('shoe', (p.x, p.y-.12, p.z-.02), (.1, 0, .5+.05*math.sin(t*3)), 1.); S.cam_(t/T, H((.4, -4.9, 2.1)), H((0, -.5, 1.85)), H((.15, -4.1, 2.15)), H((0, -.5, 1.9)), lens=40)
CR = ['max', 'lily', 'baker', 'twin1', 'otto', 'twin2', 'teacher', 'post', 'nurse', 'farmer', 'kid3', 'kid4', 'x1', 'x3', 'x5', 'x6']
def crowdrow(t, base, yaw=0., off=True, only=None, sp=1.0, e=None, m=None, hop=0., z0=0., hsum=None):
    for i, n in enumerate(CR):
        if only is not None and i >= only: break
        q = -1 if i % 2 else 1; r = i//4; c = (i//2) % 2; x = q*(.62+1.12*c+.28*(r % 2))*sp; y = r*1.12+.12*c; a = P(n, off); c_, s_ = math.cos(yaw), math.sin(yaw); h = hop*abs(math.sin(t*6+i*1.2)); X, Y = base[0]+x*c_-y*s_, base[1]+x*s_+y*c_; Z = z0 if hsum is None else hsum(Y)
        a.at(X, Y, yaw, Z+.2*h)
        if hop: a.pose(ls=(2.6+.3*h, .25), rs=(2.6+.3*h, .25), le=.2, re=.2, head=(-.1, 0, .08*math.sin(t*5+i)))
        else: a.idle(t, i, amp=.6)
        a.face(e or ('happy' if i % 3 == 0 else 'open'), m or 'smile')
def s_told(t, T):
    town(S, .25, True); f = P('finn'); f.at(0, -4.4, pi, .0).idle(t, amp=.8, ls=(1.8+.3*math.sin(t*7), .5), rs=(1.8-.3*math.sin(t*7), .5), le=.6, re=.6); crowdrow(t, (0, -2.3), 0, False, 12, e='open', m='smile'); S.cam_(t/T, (.5, -9.6, 2.6), (0, -2.0, 1.5), (.3, -8.9, 2.5), (0, -2.0, 1.5), lens=34)
def s_down(t, T):
    onhill(S, .2, (1, .86, .66), 'morn'); d = D(); y = lerp(-8, -16.2, t/T); d.at(HX+px(y), y, 0, hz(y)).walk(t, 2.1, run=True, wag=1.3, open_=.12); d.root.rotation_euler = (.28*clamp((-7-y)/4), 0, 0); dogm(); S.O('door', H((-.66, -.02, .12))); k = clamp(t/T); S.cam_(k, H((1.2, -21.5, -2.9)), H((px(-10), -10, -.2)), H((1.0, -21.8, -3.2)), H((px(-16), -16, -3.2)), lens=34, shake=.03, e=lambda x: x)
def s_wait(t, T):
    town(S, .25, True); crowdrow(t, (0, -1.9), 0, False, 16, e=None); f = P('finn'); f.at(0, -3.2, 0).idle(t, amp=.6, rs=(2.4, .35), re=.3+.3*math.sin(t*9)); f.face('happy', 'grin'); u = clamp(t/1.2); d = D(); d.at(lerp(2.6, 1.0, u), lerp(-9.5, -5.6, u), pi-.35).walk(t, 2.0, run=True); S.cam_(t/T, (.3, -12.4, 2.6), (0, -1.6, 1.5), (.1, -11.0, 2.4), (0, -1.6, 1.5), lens=33)
def s_feet(t, T):
    town(S, .28, True); names = ['lily', 'max', 'baker', 'finn', 'teacher', 'post', 'twin1']; k0 = lambda i: .3+i*.19
    for i, m in enumerate(names):
        x = (i-3)*1.02; tt = t-k0(i); a = P(m, tt > .22); up = math.sin(clamp(tt/.55)*pi) if tt > 0 else 0; a.at(x, -3, 0).pose(ll=.95*up, lk=1.1*up, ls=(.6*up, .05), rs=(.05, .05), le=.6*up, head=(.3, 0, 0)); a.face('down', 'smile')
        if tt > .22: q = clamp((tt-.22)/.3); S.O(f's{i}', (x+.2+.05*q, -3.55-.75*q, .55*(1-q*q)), (0, 0, .5*(i % 3-1)+2*(1-q)), .8)
    S.cam_(t/T, (-1.75, -7.0, .85), (-1.45, -3.2, .52), (1.55, -7.0, .85), (1.25, -3.2, .52), lens=35)
def house_open(t, o=1.): porch(t, o); S.sc.view_settings.exposure = .25; S.fill.data.energy = 1.1
def s_opens(t, T):
    o = seg(t, .15, .6, eout); house_open(t, o); a = P('albert', True); a.at(HX, lerp(.25, -.55, seg(t, .4, 1.1)), 0, .14).idle(t, amp=.5, head=(.1+.08*seg(t, 1.3, 1.7), 0, .03)); a.face('open' if t < 1.2 else 'wide', 'smile' if t < 1.2 else 'o', -.05, .05); f = P('finn', True); f.at(HX+1.15, -3.0, pi-.3).idle(t, amp=.4, head=(-.15, 0, 0)); d = D(); d.at(HX-1.2, -2.8, pi+.3).sit(t, wag=1.6); S.cam_(t/T, H((.15, -7.4, 2.0)), H((0, -.4, 1.72)), H((.05, -5.4, 2.0)), H((0, -.5, 1.9)), lens=38)
def s_feet2(t, T):
    house_open(t); S.sun.rotation_euler = (-.75, 0, .5); S.sc.view_settings.exposure = .15; f = P('finn', True); f.at(HX, -4.6, pi).idle(t, head=(-.1, 0, 0)); f.face('open', 'smile'); d = D(); d.at(HX-1.25, -4.5, pi+.1).sit(t); crowdrow(t, (HX, -5.9), pi, True, 16, sp=1.0, e='open', m='smile', hsum=hz)
    S.cam_(t/T, H((.45, -1.1, .8)), H((.0, -5.1, .1)), H((0, -.7, 2.3)), H((0, -5.6, 1.3)), lens=29)
def s_quiet(t, T):
    house_open(t); a = P('albert', True); g = seg(t, .4, 1.6); a.at(HX, -.5, .05, .14).idle(t, amp=.25, head=(.14, .25*math.sin(t*1.3), .05), ls=(.1, .05), rs=(.1, .05)); a.face('sad' if t % 1.9 > .14 else 'closed', 'worry' if t > 1.3 else 'flat', .3, .03); S.cam_(t/T, H((.3, -4.7, 2.05)), H((0, -.5, 1.98)), H((.1, -3.6, 2.05)), H((0, -.5, 2.05)), lens=42)
def s_wipe(t, T):
    house_open(t); a = P('albert', True); k = seg(t, .05, .4)*(1-seg(t, 1.35, 1.75)); a.at(HX, -.5, .05, .14).idle(t, amp=.3, head=(.12*k, .15*k, .06), rs=(1.45*k, -.62*k), re=1.55*k+.14*k*math.sin(t*12), ls=(.1, .05)); a.face('closed' if t < 1.4 else 'sad', 'smile', .22, .03); S.cam_(t/T, H((.2, -4.4, 2.05)), H((0, -.5, 1.98)), H((.1, -4.0, 2.05)), H((0, -.5, 2.0)), lens=41)
def s_end(t, T):
    house_open(t); a = P('albert', True); 
    if t < 1.35: a.at(HX, -.5, .02, .14).idle(t, amp=.6, head=(-.03, 0, .07), ls=(.6, .3), rs=(.6, .3), le=1.1, re=1.1); a.talk(t, S.spk(91, 92.4) or .05 < t < 1.2, 'grin', 'sad' if t < .5 else 'open', .1, .05); S.cam_(t/1.35, H((.15, -4.3, 2.05)), H((0, -.5, 1.98)), H((.1, -4.0, 2.05)), H((0, -.5, 2.0)), lens=41)
    else:
        q = t-1.35; a.at(HX, -.6, 0, .14).idle(t, amp=1, ls=(2.2, .5), rs=(2.2, .5), le=.4, re=.4, head=(-.08, 0, .06)); a.face('happy', 'grin'); f = P('finn', True); f.at(HX+1.05, -1.6, -.2).pose(ls=(2.6, .25), rs=(2.6, .25), le=.2, re=.2, head=(-.1, 0, 0)); f.root.location.z = .15*abs(math.sin(t*6)); f.face('happy', 'grin'); d = D(); d.at(HX-1.0, -1.7, .2).sit(t, wag=1.8, open_=.28, head=(-.1, 0, .2)); 
        for i, (n, x, y, yw) in enumerate((('lily', -2.05, -2.3, .7), ('max', 2.1, -2.4, -.7), ('baker', -2.6, -1.1, .45), ('otto', 2.7, -1.2, -.45), ('twin1', -1.45, -3.5, .5), ('twin2', 1.5, -3.6, -.5), ('teacher', -3.2, -2.4, .7), ('nurse', 3.2, -2.6, -.7))): p = P(n, True); h = abs(math.sin(t*6+i)); p.at(HX+x, y, yw, .18*h).pose(ls=(2.6, .25), rs=(2.6, .25), le=.2, re=.2); p.face('happy', 'grin')
        S.cam_(q/(T-1.35), H((0, -7.6, 2.5)), H((0, -.4, 1.75)), H((0, -9.9, 3.0)), H((0, -.6, 1.7)), lens=33, e=eout)
SHOTS = [(0, s_hook), (2.65, s_hook2), (4.65, s_well), (8.05, s_drop), (9.65, s_shoe), (11.45, s_tag), (16.1, s_pick), (18.5, pastf(-1, 9, ('baker', 'x1'))), (19.45, pastf(1, 1, ('teacher', 'kid3'))), (20.45, s_hill), (22.75, s_nobody), (24.65, s_door), (27.55, s_found), (30.85, s_comein), (33.4, s_plates), (35.9, s_talk), (37.55, s_stories), (40.0, again(0)), (43.0, again(1)), (45.9, s_wow), (50.2, s_early), (53.8, s_takeoff), (56.2, s_give), (57.75, s_goon), (61.1, s_lonely), (64.1, s_didnt), (65.4, s_again), (68.15, s_smiled), (72.1, s_told), (74.6, s_down), (76.3, s_wait), (78.5, s_feet), (81.5, s_opens), (83.8, s_feet2), (86.0, s_quiet), (88.75, s_wipe), (90.95, s_end)]
END = 95.0
S = None
def make(w, h):
    global S; S = Stage(w, h); build(S); S.shots = SHOTS; S.end = END; S.words = json.load(open(os.path.join(HERE, 'w2.json'))); return S
