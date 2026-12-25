"""The Present: every kid gets one except Finn."""
from base import *
import bmesh
IX = 100.  # workshop interior offset
GC = [('#d8434f', '#ffe08a'), ('#3f8fc4', '#ffffff'), ('#4f9a54', '#ffd34d'), ('#8a5bb0', '#ffe9c0'), ('#ef8a3c', '#fff5e6'), ('#ef7fa0', '#ffffff'), ('#2f9a94', '#ffcf4a')]
def build(st):
    st.make = lambda n: cast(n, True) if not n.startswith('x') else extra(n)
    st.world('day', '#4f8fd0', '#dbe9f6', .75, clouds=1); st.world('night', '#0a1433', '#27406e', .5, stars=2.2); st.world('dusk', '#2a3f78', '#f0a070', .6)
    B = Batch('ground'); B.box(cobble(.35), (0, 0, -.05), (80, 80, .1), bevel=0)
    R = random.Random(5)
    for i in range(46):
        a = R.uniform(0, 6.28); r = R.uniform(10.5, 13.2); B.ball(snowmat(), (r*math.cos(a), r*math.sin(a), -.1), R.uniform(.5, 1.2), (1.3, 1, R.uniform(.25, .45)), (0, 0, a), sub=3)
    B.ball(snowmat(), (0, 2, -1.25), 3.0, (1, 1, .5), sub=4); B.done()
    ring(st, True, skip=(5, 6, 4.5, 5.5), special={10: (glow('winw', '#ffcf80', 5), 'TOYS')}); 
    for a in (-60, -20, 20, 60): 
        p = bench(True); th = math.radians(a+180); p.location = (8.2*math.sin(th), 8.2*math.cos(th), 0); p.rotation_euler = (0, 0, -th)
    w = well(True); w.location = (-7.4, 5.2, 0)
    for i in range(6):
        if i in (2, 3): continue
        a = i*pi/3; b = a+pi/3; bunting((9.8*math.sin(a+.28), 9.8*math.cos(a+.28), 3.7), (9.8*math.sin(b+.28), 9.8*math.cos(b+.28), 3.7), n=12)
    bigtree(st); snowfall(st)
    # gifts
    for i in range(14): st.props[f'g{i}'] = present(*GC[i % 7], w=.62+.12*(i % 3), h=.46+.1*(i % 4), tag=['MAX', 'LILY', 'SAM', 'ZOE', 'BEN', 'MIA', 'LEO', 'AVA', 'TOM', 'IVY', 'KAI', 'NOA', 'EVE', 'JAX'][i])
    for i in range(20): st.props[f'w{i}'] = present(*GC[(i*3+1) % 7], w=.7+.13*(i % 3), h=.5+.12*(i % 4), tag='MRS. WREN')
    st.props['horse'] = horse(short=True); st.props['horse2'] = horse(short=True)
    B = Batch('ribbon'); [B.box(plain('#d8434f', .4), (math.cos(i*.7)*.12*i*.4, math.sin(i*.7)*.12*i*.4, .02+.02*(i % 2)), (.16, .05, .012), (0, .2*(i % 3-1), i*.7+1.5), bevel=0) for i in range(9)]; st.props['ribbon'] = B.done()
    B = Batch('brush'); B.cyl(wood('#c98d52', scale=3), (0, 0, .22), .018, .42); B.cyl(plain('#c9ccd2', .3, .9), (0, 0, .0), .024, .08); B.cyl(plain('#d8434f', .5), (0, 0, -.08), .03, .1, r2=.022); st.props['brush'] = B.done()
    B = Batch('paint'); B.cyl(plain('#e6e2da', .4), (0, 0, .13), .13, .26); B.cyl(plain('#d8434f', .15), (0, 0, .262), .115, .01); st.props['paint'] = B.done()
    B = Batch('spill'); B.ball(plain('#d8434f', .12), (0, 0, 0), .3, (1, .8, .03), sub=3); B.ball(plain('#d8434f', .12), (.25, -.1, 0), .17, (1.2, .8, .04), sub=3); st.props['spill'] = B.done()
    B = Batch('path'); [B.ball(plain('#b9c9dd', .9), (.16*(1 if i % 2 else -1), -i*.42, 0), .12, (.8, 1.35, .06), sub=2) for i in range(16)]; st.props['steps'] = B.done()
    interior(st)
    for k in ('desk', 'hang', 'door', 'winl'): st.lights[k] = st.light('POINT', (0, 0, 0), 0, hexc('#ffd3a0')[:3], .12)
    st.lights['moon'] = st.light('AREA', (0, 0, 0), 0, (.55, .7, 1), 2.0); st.lights['key'] = st.light('AREA', (0, 0, 0), 0, hexc('#ffe6cc')[:3], 1.6)
    for i in range(4): st.lights[f't{i}'] = st.light('POINT', (0, 0, 0), 0, hexc('#ffc070')[:3], .3)

def extra(n):
    R = random.Random(int(n[1:])*17+3); return Actor(n, skin=R.choice(['#f2cfa6', '#c98f62', '#8a5636', '#e8b98a']), hair=R.choice(['#6b3a1e', '#1f1a1c', '#e9c25a', '#a34a28', '#8a8d94']), style=R.choice(['spiky', 'side', 'pony', 'bun', 'pigtails', 'short', 'long']), top=R.choice(['#c9473e', '#3f8fc4', '#4f9a54', '#8a5bb0', '#ef8a3c', '#2f9a94', '#d6a53a']), legs=R.choice(['#3a4a6b', '#4a3a30', '#444a5a']), scarf=R.choice([None, '#ffffff', '#d8434f', '#3f8fc4']), hat=R.choice([None, ('beanie', '#d8434f'), ('beanie', '#4f9a54'), None]), scale=R.choice([.76, .8, .95, 1.0, 1.03]))

def bigtree(st):
    B = Batch('bigtree'); R = random.Random(2); B.cyl(wood('#5c3a22'), (0, 0, .7), .42, 1.6)
    g = plain('#1f6a45', .95, grain=.8); g2 = plain('#2b7d4f', .95, grain=.8); lay = 8; Ht = 9.
    for i in range(lay):
        z = 1.1+i*.98; r = 3.05*(1-i/8.7)
        for k in range(2): 
            n = 16-i; 
            for j in range(n):
                a = 2*pi*(j+.5*k)/n+i*.4; rr = r*(.70-.22*k); B.cyl(g if (j+k) % 2 else g2, (rr*math.cos(a), rr*math.sin(a), z+.42*k-.1), r*.33, r*.85, (0, pi/2+.62, a), r2=.02, n=7, smooth=False)
        B.cyl(g, (0, 0, z+.5), r*.72, 1.5, r2=r*.25, n=14, smooth=False)
        if i < lay-1:
            for j in range(9-i//1 if i < 5 else 4): a = R.uniform(0, 6.28); B.ball(snowmat(), (r*.86*math.cos(a), r*.86*math.sin(a), z+.08), .26, (1.3, 1, .4), (0, 0, a), sub=2)
    cols = ['#e23b4a', '#ffc93c', '#3f9fe0', '#ff7fb0', '#ffffff', '#b06be0']
    for i in range(74):
        u = (i+.5)/74; z = 1.05+u*7.3; r = 3.05*(1-(z-1.1)/8.6)+.05; a = i*2.399; B.ball(plain(cols[i % 6], .16, .35), (r*math.cos(a), r*math.sin(a), z), .17-.05*u, sub=3)
    for i in range(150):
        u = (i+.5)/150; z = 1.0+u*7.5; r = 3.0*(1-(z-1.1)/8.6)+.16; a = i*.46; B.ball(glow('twinkle', '#ffdf8e', 7.), (r*math.cos(a), r*math.sin(a), z+.06*math.sin(i*1.3)), .052, sub=1)
    s = []; [s.append((math.sin(i*pi/5)*(.62 if i % 2 == 0 else .26), 0, math.cos(i*pi/5)*(.62 if i % 2 == 0 else .26)+9.35)) for i in range(10)]
    B.poly(glow('star', '#ffd34d', 3.), [(x, -.09, z) for x, _, z in s], .18); r = B.done(); r.location = (0, 2, 0); st.props_static = r

def flakemat():
    """white flake that disappears when it drifts right in front of the lens"""
    if 'flake' in bpy.data.materials: return bpy.data.materials['flake']
    m = bpy.data.materials.new('flake'); m.use_nodes = True; t = m.node_tree; t.nodes.clear(); n = t.nodes.new; ln = t.links.new
    o = n('ShaderNodeOutputMaterial'); mx = n('ShaderNodeMixShader'); tr = n('ShaderNodeBsdfTransparent'); em = n('ShaderNodeEmission'); em.inputs[1].default_value = .9; c = n('ShaderNodeCameraData'); g = n('ShaderNodeMath'); g.operation = 'GREATER_THAN'; g.inputs[1].default_value = 3.2
    ln(c.outputs['View Distance'], g.inputs[0]); ln(g.outputs[0], mx.inputs[0]); ln(tr.outputs[0], mx.inputs[1]); ln(em.outputs[0], mx.inputs[2]); ln(mx.outputs[0], o.inputs[0]); return m
def snowfall(st):
    st.snow = []
    for k, (n, rad, ar) in enumerate(((420, .024, 11), (300, .015, 6))):
        R = random.Random(k); me = bpy.data.meshes.new('sn'); V = []; F = []
        bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=1, radius=1); sv = [v.co.copy() for v in bm.verts]; sf = [[v.index for v in f.verts] for f in bm.faces]; bm.free()
        for i in range(n):
            x, y, z = R.uniform(-ar, ar), R.uniform(-ar, ar), R.uniform(0, 10); r = rad*R.uniform(.6, 1.3)
            for dz in (0, 10): b = len(V); V += [(x+c.x*r, y+c.y*r, z+dz+c.z*r) for c in sv]; F += [[b+q for q in f] for f in sf]
        me.from_pydata(V, [], F); me.materials.append(flakemat()); o = bpy.data.objects.new('sn', me); bpy.context.scene.collection.objects.link(o); o.visible_shadow = False; st.props[f'sn{k}'] = o
def snowing(st, x=0, y=0, dens=1):
    T = st.gt
    for k in range(2): v = (1.15, .8)[k]; st.O(f'sn{k}', (x+.5*math.sin(T*.5+k), y+.4*math.cos(T*.4+k), -((T*v) % 10)))

def interior(st):
    """workshop: x -3.4..3.4, y -4..3, window in back wall centre-right, door in right wall"""
    B = Batch('ws'); wl = planks('#a58a68', .34, 'xy'); fl = planks('#806349', .3, 'x'); bm = wood('#5a3820')
    B.box(fl, (0, -.5, -.05), (7.2, 7.4, .1), bevel=0); B.box(planks('#8d7355', .4, 'x'), (0, -.5, 3.45), (7.2, 7.4, .1), bevel=0)
    wx0, wx1, wz0, wz1 = .55, 2.25, 1.15, 2.6   # window hole
    for x0, x1, z0, z1 in ((-3.5, wx0, 0, 3.4), (wx1, 3.5, 0, 3.4), (wx0, wx1, 0, wz0), (wx0, wx1, wz1, 3.4)): B.box(wl, ((x0+x1)/2, 3.05, (z0+z1)/2), (x1-x0, .2, z1-z0), bevel=0)
    B.box(wl, (-3.55, -.5, 1.7), (.1, 7.4, 3.4), bevel=0)
    for y0, y1, z0, z1 in ((-4.2, -.65, 0, 3.4), (.65, 3.1, 0, 3.4), (-.65, .65, 2.35, 3.4)): B.box(wl, (3.55, (y0+y1)/2, (z0+z1)/2), (.1, y1-y0, z1-z0), bevel=0)
    B.box(wl, (0, -4.25, 1.7), (7.2, .1, 3.4), bevel=0)
    for x in (-2.3, 0, 2.3): B.box(bm, (x, -.5, 3.3), (.2, 7.4, .22))
    cx, cz = (wx0+wx1)/2, (wz0+wz1)/2
    for sx in (wx0, wx1): B.box(bm, (sx, 3.05, cz), (.1, .3, wz1-wz0+.2))
    for sz in (wz0, wz1, cz+.52): B.box(bm, (cx, 3.05, sz), (wx1-wx0+.24, .3, .1 if sz != cz+.52 else .05))
    B.box(snowmat(), (cx, 3.24, wz0+.09), (wx1-wx0, .16, .1), bevel=.04, seg=3)
    # shelves + toys
    for z in (1.5, 2.15, 2.8): B.box(bm, (-1.75, 2.78, z-.04), (3.1, .42, .06))
    for z in (1.35, 2.05, 2.75): B.box(bm, (-3.3, .9, z-.04), (.4, 3.4, .06))
    B.done(loc=(IX, 0, 0)); R = random.Random(4); kd = ['train', 'robot', 'bear', 'top', 'blocks', 'duck']; cs = ['#5fa8d9', '#ef5b5b', '#59b36a', '#ffcf4a', '#b06be0', '#ff9d4d']
    k = 0
    for z in (1.5, 2.15, 2.8):
        for i in range(6): t = toy(kd[(k*5+i) % 6], cs[(k+i*2) % 6]); t.location = (IX-3.05+i*.52, 2.76, z); t.rotation_euler = (0, 0, R.uniform(-.5, .5)); k += 1
    for z in (1.35, 2.05, 2.75):
        for i in range(6): t = toy(kd[(k*5+i) % 6], cs[(k+i) % 6]); t.location = (IX-3.28, -.55+i*.55, z); t.rotation_euler = (0, 0, 1.3+R.uniform(-.4, .4)); k += 1
    # bench table (front of actors), stools
    B = Batch('bench'); tb = planks('#b88f63', .26, 'x'); B.box(tb, (0, 0, 1.06), (3.7, 1.15, .1), bevel=.02); [B.box(bm, (x, y, .5), (.14, .14, 1.02)) for x in (-1.7, 1.7) for y in (-.45, .45)]; B.box(bm, (0, .4, .86), (3.4, .08, .18)); B.done(loc=(IX, .15, 0))
    for x in (-.75, .72): B = Batch('stool'); B.cyl(wood('#8a5a35'), (0, 0, .62), .34, .09, bevel=.02); [B.cyl(bm, (math.cos(a)*.2, math.sin(a)*.2, .3), .035, .62) for a in (0, 2.1, 4.2)]; B.done(loc=(IX+x, 1.12, 0))
    # bench clutter
    B = Batch('clut'); 
    for i, c in enumerate(('#3f9fe0', '#ffc93c', '#59b36a')): B.cyl(plain('#e6e2da', .4), (1.35+.02*i, -.16+i*.3, 1.22), .1, .2); B.cyl(plain(c, .2), (1.35+.02*i, -.16+i*.3, 1.323), .088, .01)
    B.cyl(plain('#c9d6da', .2, .3), (-1.55, .2, 1.24), .11, .25); [B.cyl(wood('#c98d52', scale=3), (-1.55+.05*math.cos(a), .2+.05*math.sin(a), 1.47), .014, .4, (.15*math.sin(a), .15*math.cos(a), 0)) for a in (0, 1.5, 3, 4.5)]
    B.box(plain('#cfd3da', .3, .9), (-1.2, -.2, 1.13), (.2, .08, .06)); B.cyl(wood('#c98d52', scale=3), (-1.0, -.2, 1.13), .02, .34, (0, pi/2, 0)); R2 = random.Random(8)
    for i in range(26): B.box(wood('#d9a56a', scale=3), (R2.uniform(-1.5, 1.4), R2.uniform(-.35, .4), 1.115), (.05, .02, .008), (0, 0, R2.uniform(0, 3)), bevel=0)
    # desk lamp
    B.cyl(plain('#2f6b45', .4, .4), (-1.05, .42, 1.14), .15, .06); B.cyl(plain('#c9962f', .3, .9), (-1.05, .42, 1.42), .02, .56); B.lathe(plain('#2f6b45', .4), [(.09, .16), (.24, 0), (.225, 0), (.08, .15)], (-1.05, .42, 1.62)); B.ball(glow('bulb', '#ffd9a0', 14), (-1.05, .42, 1.65), .065, sub=2)
    # hanging lamp, rug, clock
    B.cyl(plain('#2b2b30', .5), (.9, -.4, 3.1), .012, .6); B.lathe(plain('#3a4a5a', .4, .4), [(.06, .2), (.36, 0), (.34, 0), (.05, .18)], (.9, -.4, 2.65)); B.ball(glow('bulb', '#ffd9a0', 14), (.9, -.4, 2.68), .09, sub=2)
    B.box(plain('#a8384a', .95, grain=.6), (.4, -2.2, .02), (3.2, 2.0, .03), bevel=.01); B.box(plain('#f0d9a8', .95, grain=.6), (.4, -2.2, .024), (2.8, 1.6, .03), bevel=.01); B.box(plain('#a8384a', .95, grain=.6), (.4, -2.2, .028), (2.5, 1.3, .03), bevel=.01)
    B.cyl(wood('#5a3820'), (.12, 2.92, 2.75), .36, .1, (pi/2, 0, 0), n=32); B.cyl(plain('#fff8e6', .5), (.12, 2.86, 2.75), .31, .03, (pi/2, 0, 0), n=32)
    for i in range(12): a = i*pi/6; B.box(plain('#2b2b30', .5), (.12+math.sin(a)*.26, 2.84, 2.75+math.cos(a)*.26), (.018, .01, .05), (0, a, 0), bevel=0)
    B.done(loc=(IX, 0, 0)); 
    for nm, L, w in (('hh', .15, .026), ('mh', .23, .018)): B = Batch(nm); B.box(plain('#2b2b30', .5), (0, 0, L/2), (w, .012, L), bevel=0); st.props[nm] = B.done()
    B = Batch('door'); B.box(planks('#7a3b26', .22, 'y'), (0, -.62, 1.16), (.09, 1.24, 2.32)); B.ball(plain('#d9b65a', .3, .9), (-.09, -1.1, 1.1), .055, sub=2); st.props['door'] = B.done()
    # outside of workshop: snow, stone skin, fence, backdrop houses
    B = Batch('out'); B.box(snowmat(), (0, 9, -.08), (30, 12, .12), bevel=0); B.box(snowmat(), (9.4, -1, -.08), (11.6, 9, .12), bevel=0)
    st_ = brick(); 
    for x0, x1, z0, z1 in ((-3.6, wx0-.05, 0, 3.5), (wx1+.05, 3.7, 0, 3.5), (wx0-.05, wx1+.05, 0, wz0-.05), (wx0-.05, wx1+.05, wz1+.05, 3.5)): B.box(st_, ((x0+x1)/2, 3.25, (z0+z1)/2), (x1-x0, .18, z1-z0), bevel=0)
    B.box(snowmat(), (0, 3.6, 3.62), (8, 1.1, .22), bevel=.09, seg=3); B.box(snowmat(), (cx, 3.45, wz0-.02), (2.1, .3, .14), bevel=.05, seg=3)
    R3 = random.Random(9); [B.ball(snowmat(), (R3.uniform(-9, 11), R3.uniform(6.5, 9.5), -.1), R3.uniform(.5, 1.), (1.3, 1, .4), sub=3) for _ in range(12)]
    B.done(loc=(IX, 0, 0))
    for i, (x, y, yaw) in enumerate(((-5, 14.5, 0), (1.5, 15, 0), (8, 14.5, 0))): h = house(f'iw{i}', 5.6, 5, ['#efe3c8', '#f3d9a8', '#e6cfc0'][i], '#7f4a3a', '#3f6f8f', snow=True, seed=60+i); h.location = (IX+x, y, 0); h.rotation_euler = (0, 0, yaw)
    for i, y in enumerate((-4.5, 1.8)): h = house(f'ie{i}', 5.6, 5, ['#f3d9a8', '#dfe6d6'][i], '#a8553d', '#5a8a4f', snow=True, seed=70+i); h.location = (IX+14, y, 0); h.rotation_euler = (0, 0, -pi/2)
    for x, y in ((-2.4, 7.5), (5.5, 7.8), (6.4, -1.9)): l = lamp_post(True); l.location = (IX+x, y, 0)

# ------------------------------------------------------------------ moods
def day(st, e=.32): st.mood('day', 4.4, (1, .89, .72), (.95, 0, .62), .75, (.7, .82, 1), exp=e, win=.35, lamp=.4); set_glow('twinkle', 5.); snowing(st)
def night(st): st.mood('night', .32, (.55, .68, 1), (.8, 0, -.7), .10, (.4, .55, 1), exp=.6, win=.12, lamp=16.); set_glow('winw', 9.); set_glow('twinkle', 14)
def inside(st, key=1., nightout=True):
    st.mood('night' if nightout else 'day', 0, exp=.6 if nightout else .55, win=5., lamp=14); st.Lt('desk', 46*key, (IX-1.05, .3, 1.75)); st.Lt('hang', 95*key, (IX+.9, -.4, 2.45)); st.Lt('key', 42*key, (IX-1.5, -3.4, 2.9)); st.lights['key'].rotation_euler = (.95, 0, -.35); st.O('door', (IX+3.52, .62, 0)); 
    T = st.gt; st.O('hh', (IX+.12, 2.83, 2.75), (0, 5.9, 0)); st.O('mh', (IX+.12, 2.825, 2.75), (0, 4.2, 0))
def gifts(st, n=14, skip=0, pre='g', y0=-1.35, cx=0., scale=1.):
    for i in range(skip, n):
        a = -pi/2+(i-(n-1)/2)*(2.6/max(n-1, 1)); r = 3.55+.55*(i % 2); st.O(f'{pre}{i}', (cx+r*math.cos(a), 2+r*math.sin(a), 0), (0, 0, a+pi/2+.12*(i % 3-1)), scale)
W = lambda a: (IX+a[0], a[1], a[2])
KID = ['max', 'lily', 'twin1', 'twin2', 'kid3', 'kid4']

# ------------------------------------------------------------------ shots
def s_hook(t, T):
    st = S; day(st); u = t/T
    f = st.P('finn'); f.at(0, -4.6, 0).idle(t, amp=.4, head=(.16*seg(t, 1.6, 2.4), 0, 0), rs=(.05, .04), ls=(.05, .04)); f.face('open' if t < 1.9 else 'sad', 'flat' if t < 1.9 else 'sad', .12+.2*seg(t, 1.7, 2.1), .02)
    P = [('max', -1.75, -3.2, 0), ('lily', 1.75, -3.3, 1), ('twin1', -3.0, -5.4, 2), ('kid3', 2.95, -5.2, 3), ('kid4', -1.05, -1.7, 4), ('twin2', 1.1, -1.6, 5)]
    for n, x, y, i in P:
        a = st.P(n); hop = abs(math.sin(t*6.2+i*1.1)); a.at(x, y, .35*math.sin(t*3+i)+(.25 if x < 0 else -.25), .20*hop); a.pose(ls=(2.0+.4*hop, .1), rs=(2.0+.4*hop, .1), le=.6, re=.6, head=(-.15, 0, .1*math.sin(t*5+i)), ll=.2*hop, rl=-.1*hop, lk=.3*hop); a.face('happy', 'grin'); z = a.scale; hx, hy = math.sin(a.root.rotation_euler[2]), -math.cos(a.root.rotation_euler[2]); st.O(f'g{i}', (x+hx*.72, y+hy*.72, 1.52*z/.8+.2*hop+.22+(.05 if n != 'max' else 0)), (0, 0, a.root.rotation_euler[2]), .8)
    gifts(st, 14, 7); st.cam_(u, (.1, -11.6, 1.75), (0, -4.2, 1.75), (0, -8.9, 1.62), (0, -4.4, 1.7), lens=42, e=eout)
def s_tree(t, T):
    day(S); gifts(S); u = t/T
    for i, n in enumerate(('kid3', 'post', 'nurse', 'kid4')): a = S.P(n); a.at((-2.6, -4.1, 4.0, 2.9)[i], (-3.0, -1.2, -1.0, -3.2)[i], (pi-.4, pi-.9, pi+.8, pi+.5)[i]).idle(t, i, head=(-.35, 0, 0)); a.face('up', 'smile')
    S.cam_(u, (-1.4, -9.5, .7), (0, 1.6, 1.6), (1.2, -10.8, 2.4), (0, 2, 5.6), lens=30)
def s_boxes(t, T):
    day(S); gifts(S); S.cam_(t/T, (-2.6, -4.0, .95), (-1.9, -1.4, .32), (1.9, -4.3, .95), (1.6, -1.6, .34), lens=36, dof=(lerp(-1.9, 1.6, ease(t/T)), -1.6, .4), f=2.8)
def brush_(w, sh=0.):
    bpy.context.view_layer.update(); p = w.J['r'][4].matrix_world.translation; S.O('brush', (p.x+.27, p.y-.16, p.z-.20), (-.3+sh, -.7+sh, 0), 1.15)
def wren_bench(t, T, close=False):
    inside(S, 1.1, False); set_glow('bulb', 8); w = S.P('wren'); w.at(IX-.1, 1.12, 0, -.13); q = t*8.2
    w.sit(t, head=(.32, .1, .05), ls=(.95, -.05), le=.95, rs=(1.05+.06*math.sin(q), -.12+.09*math.sin(q*.5)), re=1.0+.12*math.sin(q)); w.face('down' if t % 2.4 > .15 else 'closed', 'smile')
    k = ['robot', 'bear', 'train']
    S.O('td', W((-.12, .02, 1.12)), (0, 0, .5+.4*math.sin(t))); brush_(w); S.O('paint', W((.55, .12, 1.11)))
    if close: S.cam_(t/T, W((.9, -1.7, 1.75)), W((-.1, .3, 1.35)), W((.35, -1.75, 1.72)), W((-.15, .35, 1.4)), lens=40, dof=W((-.12, .02, 1.3)), f=2.4)
    else: S.cam_(t/T, W((1.2, -3.7, 2.1)), W((-.1, 1.2, 1.55)), W((.4, -3.1, 1.95)), W((-.15, 1.2, 1.6)), lens=34)
def s_line(t, T):
    day(S); gifts(S, 14); L = [('max', 0), ('lily', 1), ('twin1', 2), ('twin2', 3), ('finn', 4)]; w = S.P('wren'); w.at(-2.7, -2.6, pi/2-.2).idle(t, head=(.12, 0, 0)); w.face('open', 'smile')
    for n, i in L: a = S.P(n); a.at(-.95+i*1.12, -2.75-.05*i, -pi/2-.12); b = abs(math.sin(t*4+i)); a.idle(t, i, head=(-.05, (.25*math.sin(t*2+i)), .1*math.sin(t*2.4+i))); a.root.location.z = .05*b*(n != 'finn'); a.face('open', 'grin' if n != 'finn' else 'smile', -.05)
    f = S.P('finn'); f.root.location.z = .10*abs(math.sin(t*7)); S.cam_(t/T, (.4, -11.2, 2.1), (.5, -2.7, 1.5), (2.3, -10.2, 1.9), (2.2, -2.8, 1.5), lens=36)
def give(name, i, two=None):
    def f(t, T):
        day(S); gifts(S, 14, 5); w = S.P('wren'); r = seg(t, 0, .35); w.at(-1.0, -3.3, pi/2-.35); w.idle(t, amp=.3, head=(.18, 0, 0), ls=(1.15, .1), rs=(1.15, .1), le=.35, re=.35); w.face('happy', 'smile')
        ks = [name]+([two] if two else [])
        for k, n in enumerate(ks):
            a = S.P(n); hop = abs(math.sin(clamp((t-.3)/.8)*pi*2))*.16; a.at(.72+k*.95, -3.45-k*.5, -pi/2-.35-.12*k, hop); a.pose(ls=(1.25, .08), rs=(1.25, .08), le=.5, re=.5, head=(-.18, 0, .08*math.sin(t*6+k))); a.face('happy' if t > .3 else 'open', 'grin')
            S.O(f'g{i+k}', lerp((-.18, -3.45, 1.35), (.16+k*.95, -3.55-k*.5, 1.22+hop), back((t-.05)/.35)), (0, 0, -.35+.2*k), .85)
        S.cam_(t/T, (.35, -8.6, 1.9), (-.05+(.3 if two else 0), -3.4, 1.55), (.3, -7.7, 1.85), (0+(.35 if two else 0), -3.4, 1.55), lens=42)
    return f
def s_empty(t, T):
    day(S); S.O('ribbon', (.25, -1.7, .06), (0, 0, .3)); f = S.P('finn'); f.at(1.15, -3.55, pi-.35).idle(t, amp=.3, head=(.12, .1, 0)); w = S.P('wren'); w.at(-1.5, -1.9, pi*.8).idle(t, head=(.2, 0, 0)); S.cam_(t/T, (.35, -6.6, .55), (.1, -1.4, .75), (.25, -5.6, .42), (.1, -1.2, .7), lens=32, dof=(.2, -1.7, .2), f=4)
def s_under(t, T):
    day(S); S.O('ribbon', (.55, -1.9, .06), (0, 0, .3)); w = S.P('wren'); k = seg(t, 0, .4); u2 = seg(t, 1.15, 1.6)
    if t < 1.55: w.at(-.25, -2.3, .15).pose(ll=1.25*k, rl=.2, lk=1.5*k, rk=1.45*k, hip=-.45*k, lean=.55*k, ls=(1.2*k, .2), rs=(.9*k, .1), le=.2, re=.3, head=(-.1+.2*math.sin(t*3), .5*math.sin(t*4), 0)); w.face('open', 'flat', .1); S.cam_(t/1.5, (1.5, -6.4, 1.1), (-.1, -2.3, 1.05), (1.0, -5.8, 1.0), (-.1, -2.3, 1.0), lens=38)
    else: q = t-1.55; w.at(0, -2.4, .0).idle(t, amp=.2, ls=(1.9, -.12), rs=(1.9, -.12), le=1.75, re=1.75, head=(.02, 0, 0)); w.face('wide', 'worry', .32, .05); S.cam_(q/(T-1.55), (.0, -5.3, 2.35), (0, -2.4, 2.2), (0, -4.7, 2.35), (0, -2.4, 2.25), lens=50)
def s_ohno(t, T):
    day(S); w = S.P('wren'); w.at(0, -2.4, .12).idle(t, amp=.4, ls=(1.5, -.1), rs=(1.5, -.1), le=1.9, re=1.9, head=(.12, .1*math.sin(t*2), .06)); w.talk(t, S.spk(), 'worry', 'sad', .34, .03); S.cam_(t/T, (.35, -5.1, 2.3), (0, -2.4, 2.12), (.25, -4.75, 2.28), (0, -2.4, 2.12), lens=48)
def s_look(t, T):
    day(S); u = seg(t, .25, .75, eout); f = S.P('finn'); f.at(.95, -7.3, pi-.1).idle(t, amp=.3); L = [('max', -1.7, -4.3), ('lily', -.75, -3.7), ('twin1', .45, -4.1), ('twin2', 1.35, -4.4), ('wren', 0.0, -2.2), ('baker', -2.0, -1.9), ('post', 2.0, -2.0), ('kid3', 2.3, -3.6), ('nurse', -2.9, -3.0)]
    for i, (n, x, y) in enumerate(L): a = S.P(n); d = .04*i; uu = seg(t, .2+d, .55+d, eout); a.at(x, y, lerp((1.9 if x < 0 else -1.9), math.atan2(x*.55, 4)*-1, uu)).idle(t, i, amp=.3, head=(.06, 0, 0)); a.face('open', 'flat' if n != 'wren' else 'worry', .15, .02)
    S.cam_(t/T, (.1, -11.8, 3.0), (-.1, -3.6, 1.5), (0, -11.0, 2.8), (-.1, -3.6, 1.5), lens=36)
def s_ok(t, T):
    day(S); f = S.P('finn'); g = seg(t, 1.6, 2.0); f.at(0, -6, 0).idle(t, amp=.4, head=(.05-.05*g, .1*math.sin(t*1.1), .05+.05*g), ls=(.1, .05), rs=(lerp(.05, 2.35, seg(t, 2.6, 3.0))*(1-seg(t, 4.4, 4.8)), .15), re=lerp(.1, 1.5, seg(t, 2.6, 3.0))*(1-seg(t, 4.4, 4.8)))
    on = S.spk(34.5, 36.6); f.talk(t, on, 'smile' if t > 1.75 else 'flat', 'open' if t < 4.9 else 'sad', .18+.1*g, .02); 
    for i, n in enumerate(('max', 'lily', 'baker')): a = S.P(n); a.at((-1.9, 1.9, -2.7)[i], (-2.4, -2.3, -1.2)[i], (.35, -.35, .4)[i]).idle(t, i, amp=.3); a.face('sad', 'flat', .2)
    S.cam_(t/T, (.15, -10.2, 1.72), (0, -6, 1.75), (0, -8.95, 1.72), (0, -6, 1.72), lens=44, dof=(0, -6.2, 1.8), f=2.6)
def s_walk(t, T):
    night(S); snowing(S, 0, -4); f = S.P('finn'); y = -9.4+t*1.05; f.at(-.55-.1*t, y+1.8, pi+.3).walk(t, 1.25, head=(.28*(1-seg(t, 1.9, 2.5)), -.55*seg(t, 1.9, 2.5), 0), arms=.3); 
    S.Lt('winl', 420, (-6.4, 9.0, 2.0)); S.Lt('t0', 120, (-9.8*math.sin(2*pi*1.5/11)*1, 9.8*math.cos(2*pi*1.5/11), 3.2)); S.Lt('t1', 90, (-3.4, -4.4, 3.6)); S.cam_(t/T, (.6, -13.0, 1.8), (-3.6, 2, 2.3), (.5, -10.4, 1.9), (-5.6, 5, 2.5), lens=33, lens1=48)
def lamp_in(k=1.): inside(S, k); set_glow('bulb', 16)
def shaky(t, w, amt=1.):
    sh = .055*amt*math.sin(t*41)+.035*amt*math.sin(t*57+1); w.sit(t, head=(.34, .06, .05), ls=(1.0, -.06), le=.9, rs=(1.12+sh, -.10+sh*.8), re=.92+sh); return sh
def s_window(t, T):
    lamp_in(.9); snowing(S, IX, 8); f = S.P('finn'); f.at(IX+1.42, 3.85, 0, .12).idle(t, amp=.3, head=(.12, .32-.1*seg(t, 0, 1), .06)); f.face('wide' if t < .8 else 'open', 'o' if t < .8 else 'flat', .18, .03); S.Lt('winl', 14, (IX+1.2, 2.5, 2.3)); S.Lt('moon', 60, (IX+3.5, 6.5, 4.2)); S.lights['moon'].rotation_euler = (1.0, 0, 2.5)
    S.cam_(t/T, W((1.25, .5, 1.95)), W((1.42, 3.6, 1.85)), W((1.3, .95, 1.92)), W((1.42, 3.6, 1.85)), lens=36)
def s_bench2(t, T):
    lamp_in(); w = S.P('wren'); w.at(IX-.1, 1.12, 0, -.13); sh = shaky(t, w, .8); w.face('down', 'flat', .2); f = S.P('finn'); f.at(IX+1.42, 3.85, 0, .12).idle(t, amp=.2, head=(.1, .3, 0)); f.face('open', 'flat', .2); S.O('horse', W((-.1, .02, 1.11)), (0, 0, .9)); S.hold('brush', w, 'r', (.05, -.2, .02), (.7+sh*2, -.75, .1)); S.O('paint', W((.55, .12, 1.11))); S.cam_(t/T, W((1.7, -3.6, 2.1)), W((.25, 1.5, 1.62)), W((.7, -3.0, 2.0)), W((.2, 1.4, 1.62)), lens=34)
def s_hands(t, T):
    lamp_in(1.05); w = S.P('wren'); w.at(IX-.1, 1.12, 0, -.13); sh = shaky(t, w, 1.5 if t < 2.2 else .7); w.face('down', 'worry', .3); S.O('horse', W((.48, .18, 1.11)), (0, 0, -.5), .85); S.O('paint', W((.05, .28, 1.11)))
    d = t-2.15; 
    if d < 0: brush_(w, sh*2)
    else: b = max(0, 1.55-4.9*d*d*.7); z = max(1.13, b); S.O('brush', W((-.3-.1*min(d, .5), -.28-.1*min(d, .5), z+.05*abs(math.sin(min(d, .9)*9))*math.exp(-4*d))), (1.5, -.7-3*min(d, .4), .2+min(d, .5)))
    S.cam_(t/T, W((.2, -1.95, 1.82)), W((-.12, .3, 1.56)), W((-.05, -1.7, 1.78)), W((-.14, .3, 1.54)), lens=40, dof=W((-.3, -.1, 1.45)), f=2.8)
def s_sad(t, T):
    lamp_in(.95); w = S.P('wren'); 
    if t < 1.35: f = S.P('finn'); snowing(S, IX, 8); f.at(IX+1.42, 3.85, 0, .12).idle(t, amp=.2, head=(.1, .3, .08)); f.face('sad', 'flat', .34, .02); S.Lt('winl', 14, (IX+1.2, 2.5, 2.3)); S.Lt('moon', 60, (IX+3.5, 6.5, 4.2)); S.lights['moon'].rotation_euler = (1., 0, 2.5); S.cam_(t/1.35, W((1.3, 1.35, 1.95)), W((1.42, 3.6, 1.9)), W((1.32, 1.6, 1.93)), W((1.42, 3.6, 1.9)), lens=44)
    else: q = t-1.35; w.at(IX-.1, 1.12, 0, -.13).sit(t, head=(.34, 0, .06), ls=(1.05, -.2), rs=(1.05, -.2), le=.85, re=.85); w.face('sad' if t % 2.2 > .15 else 'closed', 'sad', .34, .01); S.O('horse', W((.35, .05, 1.11)), (0, 0, .9)); S.cam_(q/(T-1.35), W((-.75, -1.55, 1.95)), W((-.1, 1.1, 1.92)), W((-.5, -1.15, 1.95)), W((-.1, 1.1, 1.95)), lens=42)
def s_knock(t, T):
    lamp_in(); o = seg(t, .55, 1.05, eout); S.O('door', (IX+3.52, .62, 0), (0, 0, -1.75*o)); snowing(S, IX+7, 0); f = S.P('finn'); f.at(IX+4.15-.35*seg(t, 1.2, 2.2), 0, -pi/2).idle(t, amp=.3, rs=(lerp(1.9, .1, seg(t, .5, .9))+.25*math.sin(t*26)*(t < .5), .02), re=lerp(1.0, .1, seg(t, .5, .9)), head=(.05, .1, .05)); f.face('open', 'flat' if t < 1.2 else 'smile', .22, .02); S.Lt('door', 55, (IX+2.4, -.6, 2.3)); S.Lt('moon', 90, (IX+7.5, -2.4, 4.5)); S.lights['moon'].rotation_euler = (.9, 0, 1.2)
    S.cam_(t/T, W((-.9, -1.0, 1.75)), W((3.6, 0, 1.45)), W((.1, -.7, 1.7)), W((3.7, 0, 1.45)), lens=38)
def pair(t, wk=None, fk=None):
    lamp_in(1.08); w = S.P('wren'); f = S.P('finn'); w.at(IX-.75, 1.12, .12, -.13); f.at(IX+.68, 1.12, -.16, .06); return w, f
def s_hold(t, T):
    w, f = pair(t); q = t*5; a = .05*math.sin(q); w.sit(t, head=(.3, .28, -.05), ls=(1.0, -.12), rs=(1.0, -.05), le=.85, re=.85); f.sit(t, .8, head=(.28, -.25, .05), rs=(1.25+a, -.35), re=.55, ls=(.9, -.1), le=.9); w.face('down', 'smile', .1); f.face('down', 'smile'); S.O('horse', W((-.02, .02, 1.11)), (0, 0, .7)); S.hold('brush', f, 'r', (-.05, -.2, .02), (.6, -.9, 0)); S.O('paint', W((.62, -.12, 1.11))); S.cam_(t/T, W((.1, -3.4, 1.95)), W((0, 1.0, 1.7)), W((0, -2.75, 1.9)), W((0, 1.0, 1.68)), lens=36)
def s_midnight(t, T):
    w, f = pair(t); q = t*7; w.sit(t, head=(.28, .25, 0), rs=(1.1+.06*math.sin(q), -.05), ls=(1, -.1), le=.85, re=.85); f.sit(t, 1, head=(.28, -.2, 0), rs=(1.2-.06*math.sin(q), -.3), re=.6); w.face('down', 'smile'); f.face('down', 'smile'); S.O('horse', W((-.02, .02, 1.11)), (0, 0, .7+t*1.4)); S.O('paint', W((.62, -.12, 1.11))); u = ease(t/T); S.O('hh', (IX+.12, 2.83, 2.75), (0, lerp(4.2, 2*pi, u), 0)); S.O('mh', (IX+.12, 2.825, 2.75), (0, u*2*pi*4, 0)); snowing(S, IX, 8); S.cam_(t/T, W((.1, -1.9, 2.35)), W((.12, 2.9, 2.6)), W((0, -2.4, 2.2)), W((.1, 2.0, 2.15)), lens=34)
def s_horse(t, T):
    lamp_in(1.15); lt = seg(t, 1.5, 2.1); wob = .16*math.exp(-2.2*max(0, t-2.0))*math.sin(max(0, t-2.0)*13); S.O('horse', W((0, 0, 1.11)), (.0, lerp(0, .11, lt*(t > 1.5))+wob, -1.45+.35*seg(t, 0, 1.4)), 1.2); S.O('paint', W((.75, .3, 1.11))); S.cam_(t/T, W((.35, -2.7, 1.95)), W((0, 0, 1.6)), W((.1, -2.25, 1.75)), W((0, 0, 1.58)), lens=42, dof=W((0, -.1, 1.5)), f=2.8)
def s_laugh(t, T):
    w, f = pair(t); L = seg(t, 1.65, 2.0); j = math.sin(t*17)*L; w.sit(t, head=(.14-.35*L+.05*j, .3*(1-L), .06*j), lean=-.1*L+.03*j, ls=(1.0, -.1), rs=(1.0, -.05), le=.85+.3*L, re=.85+.3*L); f.sit(t, 1, head=(.1-.32*L+.06*j, -.3*(1-L), -.08*j), lean=-.1*L-.04*j, ls=(1.1, -.1), rs=(1.25+.5*L, .05), le=.8, re=.5); w.talk(t, S.spk(64.2, 65.1), 'flat' if t < 1.2 else 'grin', 'open' if t < 1.4 else 'happy', .0); f.face('open' if t < 1.6 else 'happy', 'smile' if t < 1.4 else 'grin'); S.O('horse', W((-.05, .0, 1.11)), (0, .2+.03*j, .62), 1.1); p = seg(t, 3.0, 3.35, ein); S.O('paint', W((.72+.16*p, -.2, 1.11+.1*math.sin(p*pi)+.08*p)), (0, 1.5*p, 0)); sp = seg(t, 3.25, 4.1, eout)
    if sp > 0: S.O('spill', W((1.08, -.22, 1.118)), sc=(max(.01, sp)*1.3, max(.01, sp)*1.2, 1))
    S.cam_(t/T, W((.15, -3.0, 1.95)), W((0, 1.0, 1.72)), W((.1, -2.7, 1.9)), W((.05, 1.0, 1.7)), lens=36, shake=.02)
def s_ask(t, T):
    w, f = pair(t); w.sit(t, head=(.25, .2, 0)); f.sit(t, 1, head=(-.02, -.42, .08), ls=(1, -.1), rs=(1, -.1), le=.8, re=.8); w.face('down', 'smile'); f.talk(t, S.spk(70, 72.2), 'smile', 'up' if t > 1 else 'open', -.06, .03); S.O('horse', W((-.22, .3, 1.11)), (0, .13, .9), .8); S.cam_(t/T, W((-.05, -2.0, 1.8)), W((.62, 1.05, 1.82)), W((-.1, -1.4, 1.8)), W((.62, 1.05, 1.84)), lens=40)
def s_nobody(t, T):
    w, f = pair(t); g = seg(t, .2, .8); on = S.spk(73.8, 77.4); w.sit(t, head=(.05+.12*g+.18*seg(t, 3.6, 4.6), .25*(1-g)-.1*g, .05), ls=(1, -.15), rs=(1, -.15), le=.85, re=.85); f.sit(t, 1, head=(.05, -.45, .0)); f.face('sad', 'flat', .2); w.talk(t, on, 'smile' if t < 4.4 else 'flat', 'open' if t < 3.4 else 'sad', .12+.2*seg(t, 3, 4), .02); S.O('horse', W((.12, .3, 1.11)), (0, .13, -.9), .8); S.cam_(t/T, W((.1, -1.75, 1.98)), W((-.72, 1.05, 2.0)), W((-.1, -1.2, 1.98)), W((-.72, 1.05, 2.02)), lens=41)
def s_sixty(t, T):
    lamp_in(1.2); snowing(S, IX, 8); w, f = pair(t); lamp_in(1.2); w.at(IX+.75, 1.12, .12, -.13).sit(t, head=(.35, 0, 0)); f.at(IX+2.05, 1.12, -.1, .06).sit(t, 1, head=(.05, -.5, 0)); S.Lt('winl', 20, (IX+1.4, 2.4, 2.4)); S.Lt('moon', 170, (IX-3.5, 8.5, 6)); S.lights['moon'].rotation_euler = (-.9, 0, .4); S.cam_(t/T, W((1.4, 6.6, 1.85)), W((1.4, 2.9, 1.88)), W((1.25, 9.0, 2.1)), W((1.2, 2.9, 2.0)), lens=40)
RINGN = ['finn', 'max', 'baker', 'otto', 'lily', 'twin1', 'teacher', 'twin2', 'post', 'farmer', 'nurse', 'kid3', 'kid4', 'x1', 'x2', 'x3', 'x4', 'x5', 'x6']
def crowd(t, cheer=0., only=None):
    k = 0
    for i, n in enumerate(RINGN):
        if only and n not in only: k += 1; continue
        q = -1 if i % 2 else 1; c = (i//2) % 3; rw = i//6; x = q*(1.62+.92*c+.25*(rw % 2)); y = -2.2-.35*c-1.15*rw if n not in ('finn', 'max', 'lily', 'twin1', 'twin2', 'kid3', 'kid4') else -3.5-.5*c-.9*(rw % 2)
        p = S.P(n); h = abs(math.sin(t*6+i*1.3))*cheer; p.at(x, y, 0, .22*h); p.root.rotation_euler = (0, 0, -q*(.75 if not cheer else .4))
        if cheer: p.pose(ls=(2.5+.3*h, .25), rs=(2.5+.3*h, .25), le=.25, re=.25, head=(-.15, 0, .08*math.sin(t*5+i)))
        else: p.idle(t, i, amp=.5)
        p.face('happy' if cheer or i % 3 == 0 else 'open', 'grin' if cheer else 'smile')
def wgifts(n=20):
    for i in range(n):
        a = -pi/2+(i % 10-4.5)*.27; lay = i//10; r = 3.5+.55*(i % 2)-.25*lay; S.O(f'w{i}', (r*math.cos(a), 2+r*math.sin(a), .56*lay*1.0), (0, 0, a+pi/2+.1*(i % 3-1)))
def s_next(t, T):
    day(S); crowd(t); wgifts(); w = S.P('wren'); w.at(0, -2.6, .0).idle(t); w.face('open', 'smile'); S.cam_(t/T, (4.6, -15.5, 6.8), (0, -1.5, 2.0), (1.6, -14.6, 4.4), (0, -1.0, 2.5), lens=32)
def s_first(t, T):
    day(S); wgifts(); crowd(t, only=('baker', 'otto', 'post')); w = S.P('wren'); k = back(t/.5); w.at(0, -3.0, 0).idle(t, amp=.3, ls=(1.2*k, -.02), rs=(1.2*k, -.02), le=.45, re=.45, head=(.2, 0, 0)); w.face('down' if t < 1.95 else 'wide', 'smile' if t < 1.95 else 'o', .0+.2*(t > 1.95), .03*(t > 1.95)); S.O('w0', (0, -4.02, lerp(.3, 1.22, k)), (.0, 0, 0), .95)
    if t < 2.0: S.cam_(t/2, (.5, -8.6, 1.95), (0, -3.2, 1.75), (.35, -7.9, 1.95), (0, -3.2, 1.75), lens=42)
    else: S.cam_((t-2)/(T-2), (.12, -6.3, 1.95), (0, -4.2, 1.68), (0, -5.75, 1.85), (0, -4.2, 1.66), lens=44)
def s_second(t, T):
    day(S); wgifts(); crowd(t, only=('baker',)); u = seg(t, .55, 1.2) if t < 1.75 else 1; S.cam_(t/T, (-1.9, -4.6, 1.15), (-1.45, -1.3, .5), (1.75, -4.6, 1.2), (1.6, -1.3, .55), lens=34, dof=(lerp(-1.5, 1.6, ease(t/T)), -1.6, .5), f=3.2)
def s_every(t, T):
    day(S); wgifts(); crowd(t, cheer=1); w = S.P('wren'); w.at(0, -2.5, 0).idle(t, amp=.5, ls=(1.75, -.13), rs=(1.75, -.13), le=1.85, re=1.85, head=(.05, .3*math.sin(t*1.6), 0)); w.face('happy' if t > 1.4 else 'wide', 'o', .2, .05); S.cam_(t/T, (0, -7.0, 2.2), (0, -2.0, 2.0), (0, -14.0, 4.3), (0, -.5, 2.7), lens=33, e=eout)
def s_last(t, T):
    day(S); w = S.P('wren'); wgifts(18); crowd(t, only=('finn', 'max', 'lily', 'baker', 'otto', 'teacher')); w.at(0, -3.0, 0).idle(t, amp=.2, ls=(1.15, -.02), rs=(1.15, -.02), le=.45, re=.45, head=(.28, 0, 0)); w.face('down', 'smile'); S.O('w19', (0, -4.0, .92), (.0, 0, 0), .9); lid = bpy.data.objects[S.props['w19']['lid']]; h0 = lid.get('z0') or lid.location.z; lid['z0'] = h0; k = seg(t, .35, .9, eout); lid.location = (.75*k, .1*k, h0+.75*math.sin(k*pi*.62)); lid.rotation_euler = (0, 1.1*k, .4*k); hz = seg(t, 1.0, 1.75, back); S.O('horse2', (0, -4.0, .95+.42*hz), (0, 0, .7+.8*seg(t, .9, 2.7)), .95) if t > .75 else None
    S.cam_(t/T, (.55, -7.4, 2.7), (0, -3.8, 1.75), (.15, -6.9, 2.45), (0, -3.8, 1.85), lens=40)
def s_end(t, T):
    day(S); lid = bpy.data.objects[S.props['w19']['lid']]; w = S.P('wren'); f = S.P('finn'); wgifts(18); crowd(t, only=('baker', 'otto', 'post', 'lily', 'max')); wob = .13*math.sin(t*5)*math.exp(-t*.6); a = t-1.9
    if t < 1.9: w.at(0, -3.0, 0).pose(ls=(1.25, -.12), rs=(1.25, -.12), le=.4, re=.4, head=(.25, 0, 0)); w.face('down', 'smile'); S.O('horse2', (0, -4.12, 1.36), (0, .2+wob, .8), 1.1); S.cam_(t/1.9, (.5, -6.1, 2.0), (0, -4.1, 1.78), (.3, -5.7, 1.92), (0, -4.1, 1.76), lens=42)
    else:
        w.at(-.55, -3.1, .22).idle(t, amp=.5, ls=(.95, -.2), rs=(.95, -.2), le=1.1, re=1.1, head=(.05, .35, .12)); w.face('happy', 'smile', .1, .02); f.at(.78, -3.2, -.35, .0).idle(t, amp=.5, rs=(1.0, .5), re=.3, head=(-.12, -.45, -.08)); f.face('happy', 'grin'); S.O('horse2', (-.46, -3.98, 1.33), (0, .13, .9), .85); S.cam_(a/(T-1.9), (.15, -7.3, 1.95), (.05, -3.2, 1.85), (.05, -8.3, 2.1), (.05, -3.2, 1.95), lens=42)
SHOTS = [(0, s_hook), (3.1, s_tree), (6.3, s_boxes), (9.2, lambda t, T: wren_bench(t, T)), (11.5, lambda t, T: wren_bench(t, T, True)), (14.5, s_line), (16.1, give('max', 0)), (17.2, give('lily', 1)), (18.15, give('twin1', 2, 'twin2')), (19.4, s_empty), (21.95, s_under), (25.15, s_ohno), (28.9, s_look), (31.1, s_ok), (37.05, s_walk), (40.85, s_window), (42.6, s_bench2), (46.4, s_hands), (50.05, s_sad), (54.0, s_knock), (56.3, s_hold), (58.9, s_midnight), (60.75, s_horse), (64.2, s_laugh), (69.0, s_ask), (72.75, s_nobody), (77.95, s_sixty), (80.15, s_next), (83.5, s_first), (87.3, s_second), (89.15, s_every), (91.95, s_last), (94.75, s_end)]
END = 98.9
S = None
def make(w, h):
    global S; S = Stage(w, h); build(S); S.props['td'] = toy('robot', '#5fa8d9'); S.shots = SHOTS; S.end = END; S.words = json.load(open(os.path.join(HERE, 'w1.json'))) if os.path.getsize(os.path.join(HERE, 'w1.json')) > 5 else []; return S
