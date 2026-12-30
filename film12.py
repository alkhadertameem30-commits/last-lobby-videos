"""Milo: the kid who paid to sit next to me."""
from lib4 import *
import film10
ZX, S = 1700., None
Z = lambda a: (ZX+a[0], a[1], a[2])
WALK = 4.9            # middle of the far pavement
BF = .55              # bus floor
def milo(): return Actor('milo', skin='#f4d3b5', hair='#33231c', style='side', top='#e5483d', legs='#56627c', glasses=True, scale=.72, shoes='#f2f2f2', brow='#33231c')
def nova(): return Actor('nova', skin='#c98f62', hair='#2a1a14', style='pigtails', top='#a583e0', legs='#7d5cc4', skirt='#7d5cc4', scale=.70, shoes='#ffffff')
def drv(): return Actor('drv', skin='#8a5636', hair='#d5d8dd', style='short', top='#9fc3e6', legs='#2f3a52', hat=('cap', '#2f588f'), stache='#e3e6ea', scale=1.0, brow='#d5d8dd')
def bill():
    """a big dollar, 0.56 x 0.28, printed on both sides, faces -Y"""
    B = Batch('bill'); g = plain('#57bd63', .7); w = plain('#eafbe2', .7); B.box(g, (0, 0, 0), (.56, .014, .28), bevel=.004)
    for q in (-1, 1): B.box(w, (0, q*.0075, 0), (.50, .003, .225), bevel=0); B.box(g, (0, q*.009, 0), (.475, .003, .20), bevel=0); B.cyl(w, (0, q*.0105, 0), .093, .003, (pi/2, 0, 0), n=32)
    o = B.done()
    for q in (-1, 1): text('$1', .125, '#1f6a34', (0, q*.0135, 0), rot=(pi/2, 0, 0 if q < 0 else pi), parent=o, extrude=.001); [text('1', .085, '#eafbe2', (x, q*.0125, 0), rot=(pi/2, 0, 0 if q < 0 else pi), parent=o, extrude=.001) for x in (-.18, .18)]
    return o
def tray_(c, food=True):
    B = Batch('tr'); B.box(plain(c, .5), (0, 0, .02), (.95, .62, .035), bevel=.016); [B.box(plain(c, .5), (0, q*.30, .045), (.95, .03, .05), bevel=.012) for q in (-1, 1)]; [B.box(plain(c, .5), (q*.46, 0, .045), (.03, .62, .05), bevel=.012) for q in (-1, 1)]
    if food: B.lathe(plain('#ffffff', .3), [(0, 0), (.15, 0), (.21, .045), (0, .03)], (-.24, .05, .035)); [B.ball(plain(k, .5), (-.24+.075*math.cos(a), .05+.075*math.sin(a), .12), .07, sub=2) for k, a in (('#e0342f', 0), ('#ffb52e', 2.1), ('#59b36a', 4.2))]; B.box(plain('#f4f7fa', .5), (.36, .16, .16), (.15, .15, .25), bevel=.015); B.box(plain('#e8604f', .5), (.36, .16, .15), (.154, .154, .09), bevel=.01)
    return B.done()
def sign():
    """card that stands on the bench, origin at its foot"""
    B = Batch('sg'); B.box(wood('#b9824c'), (0, .03, .45), (.07, .05, .9), bevel=.01); B.box(plain('#fff6d8', .85), (0, 0, .98), (1.26, .035, .84), bevel=.02); B.box(plain('#e5483d', .8), (0, -.019, .60), (1.26, .004, .06), bevel=0); B.box(plain('#e5483d', .8), (0, -.019, 1.36), (1.26, .004, .06), bevel=0); o = B.done()
    text('SAVED FOR', .185, '#2b2320', (0, -.024, 1.16), parent=o, extrude=.002); text('MILO', .36, '#e5483d', (0, -.024, .84), parent=o, extrude=.003); return o
def bag2():
    B = Batch('bag2'); m = plain('#3f86c9', .8, grain=.3); d = plain('#24507f', .7); B.box(m, (0, .16, 0), (.74, .34, .84), bevel=.12, seg=4); B.box(m, (0, .37, -.12), (.56, .14, .42), bevel=.06, seg=3); B.box(d, (0, .20, .20), (.76, .36, .05), bevel=.02); B.box(d, (0, .12, .47), (.18, .05, .08), bevel=.02); [B.box(d, (q*.25, -.31, .08), (.11, .03, .66), bevel=.012) for q in (-1, 1)]; [B.box(d, (q*.25, -.15, .42), (.11, .34, .035), bevel=.012) for q in (-1, 1)]; return B.done()
def street(st):
    B = Batch('street'); B.box(plain('#434a55', .18), (0, 0, -.05), (130, 7.0, .1), bevel=0); [B.box(plain('#f2ead0', .5), (-63+i*3.2, -.0, .004), (1.5, .16, .01), bevel=0) for i in range(40)]
    pv = brick('#8f9298', '#7e8188', mortar='#666a72', w=1.4, h=1.4)
    for q in (-1, 1): B.box(plain('#9a9ea6', .25), (0, q*5.1, .03), (130, 3.2, .18), bevel=0); B.box(plain('#c4c7cc', .35), (0, q*3.55, .05), (130, .22, .20), bevel=.03); [B.box(plain('#7c8089', .4), (-62+i*2.2, q*5.1, .122), (.035, 3.0, .004), bevel=0) for i in range(57)]; B.box(grass(), (0, q*16, -.02), (130, 18.6, .1), bevel=0)
    B.done(loc=(ZX, 0, 0)); cols = [('#efe3c8', '#a8553d', '#3f6f8f', '#7a3b26'), ('#f3d9a8', '#7f4a3a', '#5a8a4f', '#3f5f7f'), ('#e6cfc0', '#5f6f7f', '#a8463c', '#4a3226'), ('#dfe6d6', '#94503a', '#d9a13f', '#7a3b26')]
    for i in range(15):
        for q in (1, -1): w, r, sh, d = cols[(i+(q < 0)) % 4]; h = house(f'sh{i}{q}', 5.6, 5.0, w, r, sh, d, floors=2, seed=i+7*q, glass=None); h.location = (ZX-46+i*6.6, q*10.6, 0); h.rotation_euler = (0, 0, 0 if q > 0 else pi)
    for i in range(12):
        for q in (1, -1): t = tree(seed=200+i+q); t.location = (ZX-42+i*7.6+q, q*7.3, .05); t.scale = (.85,)*3; l = lamp_post(); l.location = (ZX-38.5+i*7.6, q*6.35, .1)
    p = st.props; g = plain('#59616d', .03)
    for i in range(3): B = Batch('pd'); B.ball(plain('#8fa6bb', .02), (0, 0, 0), 1., (1, .62, .014), sub=4); B.ball(plain('#8fa6bb', .02), (.7, -.15, 0), .5, (1.2, .8, .02), sub=3); B.ball(plain('#8fa6bb', .02), (-.65, .18, 0), .42, (1.2, .8, .02), sub=3); p[f'pd{i}'] = B.done()
    # rain: long thin drops, the field repeats every 10 units
    m = plain('#c9dbea', .15, emit=.16)
    for k, (n, ax, ay) in enumerate(((2600, 7, 6), (2600, 7, 6))):
        R = random.Random(k); V = []; F = []
        for i in range(n):
            x, y, z = R.uniform(-ax, ax), R.uniform(-ay, ay), R.uniform(0, 10); r = .0040*R.uniform(.7, 1.3); L_ = R.uniform(.28, .55)
            for dz in (0, 10): b = len(V); V += [(x+r*math.cos(a)+dx, y+r*math.sin(a), z+dz+h) for h, dx in ((0, 0), (L_, .035)) for a in (0, 2.09, 4.19)]; F += [(b, b+1, b+4, b+3), (b+1, b+2, b+5, b+4), (b+2, b, b+3, b+5)]
        me = bpy.data.meshes.new('rain'); me.from_pydata(V, [], F); me.materials.append(m); o = bpy.data.objects.new('rain', me); bpy.context.scene.collection.objects.link(o); o.visible_shadow = False; p[f'rn{k}'] = o
    for i in range(26): B = Batch('sp'); B.lathe(plain('#e6f2fb', .1, emit=.25), [(.93+.07*math.cos(a), .06*math.sin(a)) for a in [j*pi/3 for j in range(7)]], n=20); p[f'sp{i}'] = B.done()
    for i in range(22): B = Batch('dp'); B.ball(plain('#cfe6f7', .04), (0, 0, 0), .05+.03*(i % 3), (1, 1, 1.35), sub=2); p[f'dp{i}'] = B.done()
def bus(st):
    """drives towards +X, origin on the road under its middle; real windows on both sides"""
    B = Batch('bus'); y = plain('#ffb61c', .28); k = plain('#23262b', .45); w = plain('#f5f0e2', .6); W2 = 1.42; fl = plain('#5d6470', .6)
    B.box(fl, (0, 0, BF-.05), (10, 2.75, .1), bevel=0); B.box(k, (.4, 0, .42), (11.4, 2.5, .2), bevel=.03); B.box(y, (0, 0, 3.72), (10.1, 2.95, .16), bevel=.07, seg=4); B.box(w, (0, 0, 3.62), (9.9, 2.7, .04), bevel=0)
    for q in (-1, 1):
        B.box(y, (0, q*W2, 1.02), (10, .09, 1.02), bevel=.02); B.box(w, (0, q*(W2-.055), 1.02), (9.9, .02, 1.0), bevel=0); B.box(y, (0, q*W2, 3.38), (10, .09, .56), bevel=.02); B.box(w, (0, q*(W2-.055), 3.38), (9.9, .02, .5), bevel=0); [B.box(k, (0, q*(W2+.05), z), (10, .02, .07), bevel=0) for z in (.78, 1.40)]
        for i in range(8): B.box(y if i in (0, 7) else k, (-4.95+i*1.414, q*W2, 2.32), (.13, .10, 1.62), bevel=.015)
        B.box(k, (0, q*W2, 1.555), (10, .11, .06), bevel=.01); B.box(glassy('#d8ecf8', .035), (0, q*W2, 2.32), (9.9, .015, 1.56), bevel=0)
    B.box(y, (-5.0, 0, 1.02), (.1, 2.85, 1.02), bevel=.02); B.box(y, (-5.0, 0, 3.38), (.1, 2.85, .56), bevel=.02); [B.box(y, (-5., q*1.3, 2.3), (.1, .3, 1.6), bevel=.02) for q in (-1, 1)]; B.box(glassy('#d8ecf8', .035), (-5., 0, 2.3), (.02, 2.4, 1.5), bevel=0)
    B.box(y, (5.0, 0, 1.02), (.1, 2.85, 1.02), bevel=.02); B.box(y, (5.0, 0, 3.38), (.1, 2.85, .56), bevel=.02); B.box(k, (5.0, 0, 2.3), (.08, .06, 1.6), bevel=.01); B.box(glassy('#d8ecf8', .035), (5.0, 0, 2.3), (.02, 2.7, 1.56), bevel=0)
    B.box(y, (5.85, 0, 1.05), (1.7, 2.3, 1.05), bevel=.16, seg=5); B.box(k, (6.70, 0, .98), (.06, 1.3, .55), bevel=.02); [B.box(plain('#c9ced6', .3, .8), (6.74, 0, .80+i*.12), (.03, 1.2, .03), bevel=0) for i in range(4)]; B.box(k, (6.78, 0, .48), (.16, 2.5, .24), bevel=.05); [B.cyl(glow('head', '#fff3c8', 6), (6.72, r*.90, 1.02), .19, .06, (0, pi/2, 0), n=24) for r in (-1, 1)]; [B.box(glow('blink', '#ff4a2a', 2), (5.02, r*1.1, 3.42), (.08, .3, .2), bevel=.02) for r in (-1, 1)]; [B.box(glow('blink', '#ff4a2a', 2), (-5.06, r*1.1, z), (.04, .28, .28), bevel=.02) for r in (-1, 1) for z in (1.15, 3.42)]
    for r in (-1, 1): B.box(k, (5.3, r*1.85, 2.5), (.10, .34, .5), bevel=.03); B.box(k, (5.15, r*1.62, 2.65), (.05, .4, .05), bevel=.01)
    sb = plain('#3a6ea5', .6, grain=.2); sg_ = plain('#2b527b', .6)
    for i in range(6):
        x = -4.0+i*1.25
        for q in (-1, 1): B.box(sb, (x, q*.80, BF+.55), (.72, 1.0, .16), bevel=.05, seg=3); B.box(sb, (x-.36, q*.80, BF+.98), (.14, 1.0, .86), bevel=.05, seg=3); B.box(sg_, (x-.02, q*.80, BF+.25), (.5, .7, .45), bevel=.02)
    B.box(k, (3.35, -.72, BF+.5), (.75, .8, .16), bevel=.05); B.box(k, (3.0, -.72, BF+1.0), (.14, .8, .95), bevel=.05); B.box(k, (4.65, 0, BF+.62), (.6, 2.6, 1.1), bevel=.08, seg=3); B.lathe(k, [(.33+.03*math.cos(a), .03*math.sin(a)) for a in [j*pi/4 for j in range(9)]], (4.1, -.72, BF+1.28), n=30, rot=(0, -.6, 0)); B.cyl(k, (4.25, -.72, BF+1.15), .03, .5, (0, -.6, 0))
    [B.box(glow('blamp', '#ffe7b8', 5), (-3.4+i*2.3, 0, 3.585), (1.2, .3, .04), bevel=.01) for i in range(4)]; [B.cyl(plain('#c9ced6', .25, .9), (-.6, q*.33, 3.42), .025, 8.4, (0, pi/2, 0), n=10) for q in (-1, 1)]
    o = B.done(); st.props['bus'] = o; [text('SCHOOL BUS', .34, '#23262b', (0, q*(W2+.05), 3.38), rot=(pi/2, 0, 0 if q < 0 else pi), parent=o, extrude=.004) for q in (-1, 1)]
    for i, (x, q) in enumerate(((-3.3, -1), (-3.3, 1), (4.9, -1), (4.9, 1))):
        B = Batch('wh'); B.cyl(plain('#1b1d21', .7), (0, 0, 0), .56, .34, (pi/2, 0, 0), n=36, bevel=.05); B.cyl(plain('#e9ecef', .3, .5), (0, q*.17, 0), .28, .03, (pi/2, 0, 0), n=24); [B.cyl(plain('#5f666f', .5), (.17*math.cos(a), q*.19, .17*math.sin(a)), .035, .03, (pi/2, 0, 0), n=10) for a in [j*2*pi/5 for j in range(5)]]; w_ = B.done(parent=o); w_.location = (x, q*1.30, .56); st.wheels = getattr(st, 'wheels', [])+[w_]
def props(st):
    p = st.props
    for i in range(8): p[f'b{i}'] = bill()
    p['tray'] = tray_('#e9a23c'); p['tray2'] = tray_('#6fb0d9'); p['bag'] = bag(); p['bag2'] = bag2()
    for i in range(9): p[f'sg{i}'] = sign()
    for d, a, b in (('mon', 'MONDAY', '$1'), ('tue', 'TUESDAY', '$2'), ('wed', 'WEDNESDAY', '$3')): p['b_'+d] = o = empty('bd'); text(a, .70, '#ffffff', (-.85, 0, 0), parent=o, extrude=.004); text(b, 1.30, '#ffd34d', (2.05, 0, 0), parent=o, extrude=.004)
    p['bm'] = o = empty('bd'); text('MONDAY', .95, '#ffffff', (0, 0, 0), parent=o, extrude=.004)
    film10.subs(st); w = glow('subw', '#ffffff', 1.1); rd = plain('#d4001a', .75)
    for c in kids(p['sub']):
        if c.type == 'FONT': c.data.materials.clear(); c.data.materials.append(w)
        elif c.type == 'MESH': c.data.materials.clear(); c.data.materials.append(rd)
def build(st):
    st.make = maker({'milo': milo, 'nova': nova, 'drv': drv}); worlds(st); st.world('rain', '#46566b', '#9db0c2', .75, clouds=0); caf(st); hall(st); street(st); bus(st); props(st); lights(st); st.lights['k2'] = st.light('AREA', (0, 0, 0), 0, hexc('#ffffff')[:3], 1.6); st.lights['bl'] = st.light('AREA', (0, 0, 0), 0, hexc('#ffdfae')[:3], 1.5)
# ---- light and weather
def aim(n, en, pos, to, c=None): S.Lt(n, en, pos, hexc(c)[:3] if c else None); S.lights[n].rotation_euler = (Vector(to)-Vector(pos)).to_track_quat('-Z', 'Y').to_euler()
def cafe(k=1.): incaf(k); set_glow('strip', 3.); S.lights['key'].data.color = hexc('#fff0dc')[:3]
def rainy(x=0, y=WALK, k=1., e=.42, flash=0.):
    S.mood('rain', .55*k, (.80, .88, 1), (.75, 0, .5), .55+2.4*flash, (.75, .85, 1), exp=e, win=2.4, lamp=9.); T = S.gt; S.cam.data.clip_start = 1.45
    for i in range(2): S.O(f'rn{i}', Z((x+(i-.5)*.5, y, -((T*15.+i*3.3) % 10))))
    n = int(T*30)
    for i in range(26):
        u = ((T*3.1+i*.377) % 1.); c = math.floor(T*3.1+i*.377); R = random.Random(i*97+c*13); px_, py = x+R.uniform(-3.2, 3.2), y+R.uniform(-3.4, 2.2); S.O(f'sp{i}', Z((px_, py, .125 if abs(py) > 3.5 else .008)), (0, 0, 0), (.02+.15*u, .02+.15*u, .25*(1-u)+.01))
def wet(a, t, k=5, o=0):
    """drops that run off the head"""
    for i in range(k): u = (t*1.7+i/k) % 1.; q = -1 if i % 2 else 1; p = headpt(a, q*(.16+.10*(i % 3)), -.46, .80-1.0*u*u); S.O(f'dp{i+o}', tuple(p), (0, 0, 0), .55*a.scale*(1-.3*u))
def busat(x, v=0., dip=0., y=0.):
    S.O('bus', Z((x, y, 0)), (0, dip, 0)); set_glow('blamp', 5.); set_glow('blink', 7. if (S.gt*2.2) % 1 < .5 else .6)
    for w in S.wheels: w.rotation_euler = (0, S.gt*v/.56, 0)
def inb(x, k=1.): S.mood('rain', .35, (.8, .88, 1), (.75, 0, .5), .35, (.75, .85, 1), exp=.40, win=2.4, lamp=9.); aim('bl', 60*k, Z((x+.3, 0, 3.5)), Z((x+.3, 0, 0)), '#ffdfae')
def rainout(x, y): 
    T = S.gt
    for i in range(2): S.O(f'rn{i}', Z((x+(i-.5)*.5, y, -((T*15.+i*3.3) % 10))))
def mbag(a, yaw): upd(); p = a.torso.matrix_world @ Vector((0, .24, .52)); S.O('bag2', tuple(p), (a.torso.rotation_euler[0], 0, yaw), a.scale*.98)
FLAT = (-pi/2, 0, 0)
TX, TY = 1.30, -.06          # Finn's tray
FX, MX = .62, -.98           # where Finn and Milo sit
def tray1(x=TX-.62, y=TY): S.O('tray', C((x, y, 1.085)))
def bills(n, x, y, z=1.16, sc=1., off=0):
    for i in range(n): S.O(f'b{i+off}', C((x+.05*i, y-.03*i, z+.02*i)), (-pi/2, .0, .25-.32*i), sc)
def finn(t, x=FX, **kw): return finnsit(t, x=x, **kw)
def msit(t, x=MX, n='milo', **kw): a = P(n); a.at(CX+x, .95, 0, .13); kw.setdefault('ls', (1.0, 0)); kw.setdefault('rs', (1.0, 0)); kw.setdefault('le', .75); kw.setdefault('re', .75); a.sit(t, **kw); return a
def pays(t, a, b, n='milo', x=2.52, y=.42, i=0, yaw=-pi/2+.55, to=None, sc=1.25, **k):
    """n stands at the end of the bench and lays a dollar on the tray between a and b"""
    m = P(n); g = seg(t, a, b); m.at(CX+x, y, yaw); m.pose(ls=(lerp(1.25, 1.42, g), -.10), le=lerp(.75, .08, g), rs=(.12, .06), re=.2, lean=.16*g, head=(.08+.12*g, -.12, 0)); p = hand(m, 'l'); to = Vector(C(to or (TX-.36, TY-.06, 1.17))); h = Vector((p.x-.13, p.y-.05, p.z+.13)); u = seg(t, b, b+.13, clamp); S.O(f'b{i}', tuple(h.lerp(to, u)), (lerp(-.35, -pi/2, u), 0, lerp(-.15, .25, u)), sc); return m
# ---- shots
def s_hook(t, T):
    cafe(); crowd(t, (2.4, .5)); tray1(); m = pays(t, .15, 1.15); m.talk(t, False, 'smile', 'open'); g = seg(t, .55, .9)
    f = finn(t, head=(.10*g, .62, 0), ls=(1.0, .02), rs=(1.0, .02)); f.face('open' if t < 1.5 else 'wide', 'smile' if t < 1.5 else 'grin', -.10*(t > 1.5), .03*g); aim('k2', 45, C((1.9, -3.0, 2.8)), C((1.4, .4, 1.6)), '#fff0dc')
    S.cam_(t/T, C((1.5, -3.9, 1.95)), C((1.45, .5, 1.52)), C((1.42, -3.1, 1.95)), C((1.40, .5, 1.52)), lens=33)
def s_sitnext(t, T):
    cafe(); crowd(t); tray1(); bills(1, TX-.36, TY-.06, sc=1.25); f = finn(t, head=(-.02, -.35*seg(t, .2, .6), 0)); f.face('open', 'grin', -.12); m = msit(t, head=(-.05, .45, .05)); m.face('happy' if t > .5 else 'open', 'grin'); S.O('tray2', C((MX, TY, 1.085))); S.cam_(t/T, C((-.2, -4.9, 2.05)), C((-.18, .6, 1.62)), C((-.2, -4.4, 2.05)), C((-.18, .6, 1.66)), lens=33)
def s_took(t, T):
    cafe(); crowd(t); tray1(); g = seg(t, .08, .4, back); f = finn(t, head=(-.05, .12, .08*g), rs=(1.0+.55*g, -.15*g), re=lerp(.75, 1.15, g), ls=(1.0, 0)); f.face('happy' if t > .5 else 'open', 'grin', -.25, .02); p = hand(f, 'r'); a = Vector(C((TX-.36, TY-.06, 1.17))); b = Vector((p.x+.05, p.y-.16, p.z+.14)); S.O('b0', tuple(a.lerp(b, clamp(g))), (lerp(-pi/2, -.05, clamp(g)), 0, .1), 1.35); m = msit(t, head=(-.05, .4, .05)); m.face('open', 'smile'); S.cam_(clamp(t/.7), C((.55, -3.2, 2.0)), C((.45, .6, 1.70)), C((.45, -2.3, 2.02)), C((.42, .6, 1.80)), lens=34, e=eout)
def trudge(t, x, v=.8, yaw=pi/2, **k):
    m = P('milo'); m.at(ZX+x+v*t, WALK, yaw, .12); k.setdefault('head', (.30, 0, 0)); m.walk(t, .95, stride=.42, ls=(.55, -.30), rs=(.55, -.30), le=1.5, re=1.5, lean=.12, **k); mbag(m, yaw); return m
def s_worst(t, T):
    fl = math.exp(-abs(t-.95)*9)*(t > .88); rainy(-20, WALK-.6, flash=fl); m = P('milo'); m.at(ZX-20, WALK+.4-t*.62, 0, .12).walk(t, .95, stride=.42, ls=(.55, -.30), rs=(.55, -.30), le=1.5, re=1.5, lean=.12, head=(.26, 0, 0)); m.face('sad', 'sad', .32, 0); mbag(m, 0); wet(m, t); aim('k2', 70, Z((-21.8, 1.2, 3.0)), Z((-20, WALK, 1.4)), '#dbe8ff'); S.O('pd0', Z((-20.6, 2.0, .01)), (0, 0, .3), 1.1); S.cam_(t/T, Z((-19.8, -.6, 1.25)), Z((-20, WALK, 1.45)), Z((-19.9, .9, 1.45)), Z((-20, WALK, 1.52)), lens=33)
def s_milo(t, T):
    y = 4.6-t*1.1; inhall(y); set_glow('strip', 3.); m = P('milo'); m.at(LX, y, 0).walk(t, 1.25, stride=.5, arms=.3, head=(-.05, .28*math.sin(t*2.6), 0)); m.face('closed' if .9 < t < 1.0 else 'open', 'smile', .12, .02); mbag(m, 0)
    for i, (n, x, yy, yw) in enumerate((('lily', -1.55, 2.6, .3), ('kid4', -1.5, 3.8, pi-.6), ('max', 1.6, 3.2, -.4), ('twin1', 1.5, 1.9, pi+.5), ('x5', -1.6, 6.6, .4), ('x8', 1.6, 6.2, -.5))): kid(n, LX+x, yy, yw, t+i, 'idle', 'open', 'smile' if int(t*3+i) % 2 else 'talk')
    S.cam_(t/T, L((.2, y-4.4, 1.35)), L((0, y, 1.5)), L((.1, y-3.3, 1.45)), L((0, y, 1.55)), lens=32)
def s_walkup(t, T):
    cafe(); crowd(t); S.O('b_mon', C((.4, 5.83, 3.65))); tray1(); u = clamp(t/1.15); m = P('milo'); m.at(CX+lerp(5.2, 2.52, u), .42, -pi/2+.3*u); m.walk(t, 1.5, stride=.45, ls=(1.2, -.1), le=.8, head=(.02, 0, 0)); m.face('open', 'smile', .1, .02); S.hold('b0', m, 'l', (0, -.12, .02), (-.2, 0, -.2), 1.25); f = finn(t, head=(.05, .5*seg(t, .4, .8), 0)); f.face('open', 'smile'); S.cam_(t/T, C((1.6, -5.2, 1.95)), C((1.5, .6, 2.1)), C((1.5, -4.8, 1.95)), C((1.45, .6, 2.1)), lens=31)
def s_lay(t, T):
    cafe(); tray1(); m = pays(t, -.2, .42, sc=1.35); m.face('open', 'smile'); f = finn(t, head=(.3, .5, 0)); f.face('down', 'o'); S.cam_(t/T, C((1.5, -1.75, 2.35)), C((1.05, .05, 1.22)), C((1.3, -1.45, 2.15)), C((1.0, .03, 1.2)), lens=36, shake=.012+.05*math.exp(-abs(t-.56)*16))
def s_excuse(t, T):
    cafe(); crowd(t); m = P('milo'); q = said('Excuse me') or said('How much is this seat'); m.at(CX+2.45, .5, -.35).idle(t, amp=.5, ls=(1.1, -.35), rs=(1.1, -.35), le=1.35, re=1.35, head=(-.06, -.12, .07*math.sin(t*2.2))); m.talk(t, q, 'smile', 'open', .15, .04); S.cam_(t/T, C((2.1, -2.35, 1.72)), C((2.42, .5, 1.60)), C((2.2, -1.75, 1.75)), C((2.42, .5, 1.68)), lens=34)
def s_seat(t, T):
    cafe(); crowd(t); tray1(); bills(1, TX-.36, TY-.06, sc=1.25); c = since('I thought he was rich'); h = abs(math.sin(t*9)); f = finn(t, head=(-.16+.06*h, .10*math.sin(t*3), .10*math.sin(t*4.5)), ls=(1.3+.2*h, .35), rs=(1.3+.2*h, .35), le=1.1, re=1.1)
    f.talk(t, True, 'grin', 'happy' if c < 0 else 'wide', -.05, .07); S.cam_(t/T, C((.75, -2.5, 1.95)), C((.62, .9, 1.88)), C((.68, -1.75, 1.95)), C((.62, .9, 1.94)), lens=33, shake=.02)
def deal(t, T, day_, n, ask, paid, look=.6):
    """Finn names the price, the dollars land"""
    cafe(); crowd(t+n*3); S.O('b_'+day_, C((.4, 5.83, 3.65))); tray1(); g = seg(t, ask, ask+.2, back); f = finn(t, head=(-.05, look, .06*g), rs=(1.0, .1), ls=(lerp(1.0, 2.35, g), .15), le=lerp(.75, .35, g), re=.75); f.talk(t, ask < t < ask+.6, 'grin', 'open' if t < paid else 'happy', -.2, .02); m = P('milo')
    m.at(CX+2.52, .42, -pi/2+.55); k = seg(t, paid-.25, paid); m.pose(ls=(lerp(.9, 1.42, k), -.1), le=lerp(1.0, .08, k), rs=(.12, .06), re=.2, lean=.15*k, head=(.05+.1*k, -.12, 0)); m.face('open', 'smile', .1, .02); p = hand(m, 'l')
    for i in range(n): u = seg(t, paid+i*.10, paid+.14+i*.10, clamp); S.O(f'b{i}', tuple(Vector((p.x-.13, p.y-.05-.02*i, p.z+.13+.02*i)).lerp(Vector(C((TX-.40+.07*i, TY-.06-.05*i, 1.17+.022*i))), u)), (lerp(-.35, -pi/2, u), .12*(i-1)*(1-u), lerp(-.15, .3-.35*i, u)), 1.25)
    S.cam_(t/T, C((1.35, -5.0, 1.95)), C((1.32, .6, 2.12)), C((1.35, -4.5, 1.95)), C((1.32, .6, 2.12)), lens=31)
def s_one(t, T): deal(t, T, 'mon', 1, since('One dollar')*0+(cue('One dollar')-(S.gt-t)), cue('And he paid it')-(S.gt-t)+.55)
def s_two(t, T): deal(t, T, 'tue', 2, cue('two dollars')-(S.gt-t), cue('He paid it')-(S.gt-t)+.3)
def s_three(t, T): deal(t, T, 'wed', 3, cue('three')-(S.gt-t)-.1, cue('three')-(S.gt-t)+.42)
def s_never(t, T):
    cafe(); crowd(t); tray1(); bills(3, TX-.40, TY-.06, sc=1.25); f = finn(t, head=(.02, .4, 0)); f.face('open', 'smile'); m = P('milo'); m.at(CX+2.45, .5, -.45).idle(t, amp=.6, ls=(.9, -.3), rs=(.9, -.3), le=1.4, re=1.4, head=(-.02, 0, .08*seg(t, .4, .8))); m.face('open' if t < .75 else 'happy', 'smile'); S.cam_(t/T, C((1.75, -3.6, 1.95)), C((1.65, .6, 1.68)), C((1.85, -3.1, 1.95)), C((1.85, .6, 1.68)), lens=33)
def s_satdown(t, T):
    cafe(); crowd(t); tray1(); bills(3, TX-.40, TY-.06, sc=1.25); S.O('tray2', C((MX, TY, 1.085))); d = seg(t, .1, .5, back); m = msit(t, head=(-.05, .35, .06*seg(t, .8, 1.1))); m.root.location.z = .13+.45*(1-d); m.face('open' if t < 1.05 else 'happy', 'smile' if t < 1.05 else 'grin', .05, .02); f = finn(t, head=(.32, .1, 0), ls=(1.15, -.15), rs=(1.15, -.15), le=.6, re=.6); f.face('down', 'grin', -.15); S.cam_(t/T, C((-.2, -5.0, 2.05)), C((-.18, .6, 1.62)), C((-.25, -4.5, 2.05)), C((-.25, .6, 1.66)), lens=33)
def s_best(t, T):
    cafe(); crowd(t); S.O('tray2', C((MX, TY, 1.085))); tray1(); m = msit(t, head=(-.10, .10*math.sin(t*2), .09*math.sin(t*3)), ls=(1.15, .1), rs=(1.15, .1)); m.face('happy', 'grin', .0, .03); f = finn(t, head=(.25, .3, 0)); f.face('down', 'grin', -.1); aim('k2', 40, C((-2.0, -2.0, 2.8)), C((MX, .9, 1.8)), '#ffe6bf'); S.cam_(t/T, C((-.75, -2.5, 1.95)), C((MX, .95, 1.75)), C((-.85, -1.5, 1.92)), C((MX, .95, 1.84)), lens=34)
def s_pour(t, T):
    fl = math.exp(-abs(t-.55)*8)*(t > .5)+.6*math.exp(-abs(t-.85)*10)*(t > .8); x = -7+t*2.6; rainy(-1.5, 1.6, flash=fl); busat(x, 2.6); [S.O(f'pd{i}', Z((-3+i*3.1, -3.0-.7*(i % 2), .01)), (0, 0, i), 1.2) for i in range(3)]; f = seatb(t, x); f.face('open', 'smile'); S.cam_(t/T, Z((1.0, -6.6, 1.15)), Z((-2.6, 1.5, 2.85)), Z((.6, -6.0, 1.05)), Z((-1.4, 1.5, 2.8)), lens=22)
SX = -.25            # Finn's seat in the bus, by the far window
def seatb(t, x, n='finn', sx=SX, q=1, yaw=pi/2, **kw): a = P(n); a.at(ZX+x+sx, q*.66, yaw, BF+.12); kw.setdefault('ls', (1.0, 0)); kw.setdefault('rs', (1.0, 0)); a.sit(t, **kw); return a
def pass_(t, x, skip=()):
    for i, (n, sx, q) in enumerate((('lily', -1.5, 1), ('max', -1.5, -1), ('kid3', -2.75, 1), ('x2', -2.75, -1), ('twin1', 1.0, -1), ('x4', -4., -1))):
        if n in skip: continue
        a = seatb(t+i, x, n, sx, q, head=(0, .3*math.sin(t+i), 0)); a.talk(t+i*.4, int(t*1.4+i) % 3 == 0, 'smile', 'open')
def fan(a, t, n=6, sc=1., up=0., off=(0, 0, 0), yaw=0.):
    """n dollars spread between the hands"""
    p = both(a)
    for i in range(n): r = (i-(n-1)/2)*.20; d = Vector((math.sin(r)*.24, -.012*i, math.cos(r)*.24-.10)); c, s_ = math.cos(yaw), math.sin(yaw); S.O(f'b{i}', (p.x+off[0]+d.x*c-d.y*s_, p.y+off[1]+d.x*s_+d.y*c, p.z+off[2]+d.z), (-.15, r+pi/2*0, yaw), sc)
def s_warm(t, T):
    x = -10+t*2.6; inb(x, 1.15); rainout(x, 1.55+6); busat(x, 2.6); pass_(t, x, ('twin1',)); w = math.sin(t*9)*.05; f = seatb(t, x, yaw=pi/2-.75, ls=(1.25+w, -.2), rs=(1.25-w, -.2), le=1.0, re=1.0, head=(.10, .0, .05)); f.face('happy' if t > .7 else 'open', 'grin', -.1); fan(f, t, 3, .85, off=(.05, -.10, -.14), yaw=.75); aim('k2', 16, Z((x+1.8, -1.0, 3.1)), Z((x+SX, .6, 2.4)), '#ffe3b5'); S.cam_(t/T, Z((x+1.25, -1.28, 2.62)), Z((x-.35, .85, 2.34)), Z((x+1.05, -1.2, 2.62)), Z((x-.35, .85, 2.40)), lens=22)
def s_look(t, T):
    x = -6+t*2.6; rainy(x, 1.55+6, 1., .45); S.mood('rain', .5, (.8, .88, 1), (.75, 0, .5), .6, (.75, .85, 1), exp=.45, win=2.4, lamp=9.); busat(x, 2.6); aim('bl', 60, Z((x, 0, 3.5)), Z((x, 0, 0)), '#ffdfae'); g = seg(t, .1, .45); f = P('finn'); f.at(ZX+x+SX, .80, lerp(pi*.62, pi*.95, g), BF).idle(t, amp=.3, ls=(1.5*g+.3, .15), rs=(1.5*g+.3, .15), le=1.2, re=1.2); f.face('open' if t < .8 else 'wide', 'smile' if t < .7 else 'flat', .1*g, .04*g); aim('k2', 170, Z((x+1.3, 4.2, 2.9)), Z((x+SX, .8, 2.4)), '#e8f0ff'); S.cam_(t/T, Z((x+.35, 4.6, 2.55)), Z((x+SX, .8, 2.36)), Z((x+.15, 3.7, 2.52)), Z((x+SX, .8, 2.42)), lens=33)
def s_there(t, T):
    x0 = -2.; rainy(x0+1.2, WALK-.4); m = trudge(t, x0, .85); m.face('sad', 'sad', .3); wet(m, t); c = since('Walking'); [S.O(f'pd{i}', Z((x0+.4+i*2.2, 3.9+.5*(i % 2), .125)), (0, 0, i*.6), .55) for i in range(3)]; aim('k2', 60, Z((x0+3.2, .8, 3.0)), Z((x0+1, WALK, 1.4)), '#dbe8ff')
    if c < 0: S.cam_(t/T, Z((x0+.7, -.6, 2.1)), Z((x0+.5, WALK, 1.55)), Z((x0+1.1, .1, 2.0)), Z((x0+.8, WALK, 1.5)), lens=32)
    else: S.cam_(c/1.0, Z((x0+3.9, 2.35, .95)), Z((x0+1.3, WALK, 1.35)), Z((x0+4.3, 2.6, .95)), Z((x0+2., WALK, 1.4)), lens=31)
def s_wait(t, T):
    x = 0+t*1.2; inb(x, 1.1); rainout(x, 1.55+6); busat(x, 1.2); pass_(t, x, ('twin1',)); c = since('wait'); q = said("Why isn't he on the bus"); g = seg(c, -.1, .15); f = seatb(t, x, yaw=pi/2-lerp(-.5, .95, seg(t, .15, .5)), ls=(1.0, .05), rs=(1.0+1.0*g, -.1), re=.75+.9*g, head=(-.02, 0, .12*g)); f.talk(t, q, 'flat' if c < 0 else 'o', 'open' if c < 0 else 'wide', .15, .05*g); aim('k2', 18, Z((x+1.6, -1.1, 3.1)), Z((x+SX, .6, 2.4)), '#ffe3b5'); S.cam_(t/T, Z((x+1.2, -1.28, 2.55)), Z((x-.30, .8, 2.42)), Z((x+.75, -.75, 2.55)), Z((x-.28, .75, 2.52)), lens=23)
def driver(t, x, **k): d = P('drv'); d.at(ZX+x+3.35, -.72, k.pop('yaw', pi/2), BF-.08); k.setdefault('ls', (1.15, .05)); k.setdefault('rs', (1.15, .05)); k.setdefault('le', .35); k.setdefault('re', .35); d.sit(t, **k); return d
def s_asked(t, T):
    x = 6+t*.8; inb(x, .9); rainout(x+3, 1.55+6); busat(x, .8); q = said('That kid') or said("He hasn't had bus money all week"); c = since('That kid'); d = driver(t, x, yaw=pi/2+.25, head=(.02, .10+.45*seg(c, -.3, .1)-.15*seg(c, .5, .8), .05)); d.talk(t, q, 'flat', 'open', .1, .02); f = P('finn'); f.at(ZX+x+2.45, .62, pi/2+.05, BF).idle(t, amp=.4, ls=(1.2, .1), rs=(.3, .1), le=.7, head=(-.05, -.35, .05)); f.talk(t, t < .9, 'worry', 'open' if c < 0 else 'wide', .2, .03); aim('k2', 26, Z((x+4.6, .6, 3.2)), Z((x+3.2, -.6, 2.6)), '#ffe9c8'); aim('bl', 50, Z((x+3.0, .2, 3.5)), Z((x+3.0, 0, 0)), '#ffdfae'); S.cam_(t/T, Z((x+4.90, .80, 2.75)), Z((x+2.9, -.10, 2.44)), Z((x+4.84, .74, 2.75)), Z((x+2.95, -.13, 2.46)), lens=17)
def s_driver(t, T):
    x = 8+t*.8; inb(x, .9); rainout(x+3, 1.55+6); busat(x, .8); d = driver(t, x, yaw=pi/2+.25, head=(.04, .22, .05)); d.talk(t, said("He hasn't had bus money all week"), 'flat', 'open' if t < 1.2 else 'sad', .25, .02); aim('k2', 24, Z((x+4.6, .6, 3.2)), Z((x+3.2, -.6, 2.6)), '#ffe9c8'); S.cam_(t/T, Z((x+4.90, .42, 2.72)), Z((x+3.35, -.70, 2.46)), Z((x+4.80, .32, 2.70)), Z((x+3.35, -.70, 2.52)), lens=22)
def s_pocket(t, T):
    x = 12+t*.6; inb(x, 1.); busat(x, .6); rainout(x, 1.55+6); pass_(t, x, ('twin1',)); g = seg(t, .25, .7); f = P('finn'); f.at(ZX+x-.2, 0, pi/2-.45, BF).idle(t, amp=.3, rs=(.35, .05), re=.75*g+.1, ls=(.15, .1), head=(.34*g, .12, 0)); f.face('open' if t < .4 else 'sad', 'worry', .3, .02); aim('k2', 18, Z((x+2.0, -.7, 3.1)), Z((x, 0, 2.3)), '#ffe3b5'); S.cam_(t/T, Z((x+2.6, -.85, 2.65)), Z((x-.2, .05, 2.25)), Z((x+2.1, -.65, 2.55)), Z((x-.2, .05, 2.2)), lens=25)
def s_all(t, T):
    x = 14+t*.6; inb(x, .8); busat(x, .6); rainout(x, 1.55+6); pass_(t, x, ('twin1',)); f = P('finn'); g = seg(since('ALL of his'), -.15, .15, back); f.at(ZX+x-.2, 0, pi/2-.45, BF).idle(t, amp=.2, ls=(1.35, -.24), rs=(1.35, -.24), le=.85, re=.85, head=(.16-.10*g, 0, 0)); f.face('down' if g < .5 else 'wide', 'worry' if g < .5 else 'sad', .32, .03); fan(f, t, 6, lerp(.6, .92, clamp(g)), off=(.10, -.05, -.24), yaw=pi/2-.45); aim('k2', 20, Z((x+1.9, -.9, 3.2)), Z((x, 0, 2.3)), '#ffe3b5'); S.cam_(t/T, Z((x+2.15, -.75, 2.75)), Z((x-.15, .05, 2.28)), Z((x+1.45, -.5, 2.7)), Z((x-.15, .05, 2.38)), lens=25)
def s_leaving(t, T):
    v = 4.2; x = 1.0+t*v+.9*t*t; rainy(5.0, 2.4, flash=.7*math.exp(-abs(t-.3)*9)*(t > .25)); busat(x, v+2*t, -.012); m = trudge(t, 3.6, .7, head=(.18, -.4*seg(t, .2, .5), 0)); m.face('sad', 'sad', .3); wet(m, t, 4)
    for i in range(22): u = (t*1.9+i/22.) % 1.; q = 1; p = Z((x+5.0-2.0*u+.3*math.sin(i*2.1), 1.5+1.5*u+.2*math.cos(i*3.), .1+1.5*u-1.7*u*u+.1*(i % 3))); S.O(f'dp{i}', p, (0, 0, 0), 1.2*(1-.5*u)) if i > 3 else None
    S.cam_(t/T, Z((9.0, 6.0, 1.25)), Z((3.6, 3.9, 1.65)), Z((9.0, 6.1, 1.2)), Z((4.2, 3.95, 1.6)), lens=25, shake=.03)
def s_sub(t, T):
    x = 20+t*3.; inb(x, 1.25); busat(x, 3.); rainout(x, 1.55+6); a_, b_ = since('Subscribe'), since('like, to stop'); pass_(t, x, ('twin1',)); f = P('finn'); h = abs(math.sin(t*7.5)); f.at(ZX+x-.7, 0, pi/2, BF+.05*h).pose(ls=(2.2+.35*h, .25), rs=(2.2-.35*h, .25), le=.35, re=.35, lean=.05, head=(-.04, 0, .07*math.sin(t*8))); f.face('wide', ['talk', 'talk2', 'o', 'talk'][int(t*9) % 4], .25, .08); aim('k2', 30, Z((x+2.6, 0, 3.3)), Z((x-.7, 0, 2.3)), '#ffe9c8')
    def bt(n, y, z, q, s): S.O(n, Z((x+1.0, y, z)), (.05*math.sin(q*9), 0, pi/2), max(.001, back(clamp(q/.25)))*s*(1+.06*math.sin(q*10)*(q > .3)))
    if a_ > -.05: bt('sub', 0, 3.02, a_+.05, .46)
    if b_ > -.05: bt('lik', .50, 1.98, b_+.05, .60)
    S.cam_(t/T, Z((x+2.75, 0, 2.50)), Z((x-.6, 0, 2.36)), Z((x+2.55, 0, 2.50)), Z((x-.6, 0, 2.38)), lens=23, shake=.04)
def s_stop(t, T):
    v = 6.; k = clamp(t/.85); x = -9.+v*(t if t < .25 else .25+(1-(1-clamp((t-.25)/.75))**2)*.375); d = .055*seg(t, .25, .55)-.075*seg(t, .95, 1.15)+.02*seg(t, 1.15, 1.35); rainy(-2.5, 1.0); busat(x, v*(1-k), d); set_glow('blink', 12.)
    for i in range(22): u = (t*1.6+i/22.) % 1.; p = Z((x+5.6+1.6*u, -1.4-1.5*u*(1 if i % 2 else .4), .08+1.6*u-1.8*u*u)); S.O(f'dp{i}', p, (0, 0, 0), 1.3*(1-k)+.001)
    S.cam_(t/T, Z((3.6, -4.6, .75)), Z((-2.9, .0, 2.0)), Z((3.4, -4.3, .8)), Z((-2.1, .0, 2.1)), lens=25, shake=.02+.10*math.exp(-abs(t-.6)*5))
def frun(t, x, y, yaw, v=2.9, **k): f = P('finn'); f.at(ZX+x, y, yaw, .12 if abs(y) > 3.5 else 0).walk(t, v, run=True, **k); return f
def s_ran(t, T):
    x = -14+t*4.6; rainy(x+.5, 2.6); busat(-16., 0.); set_glow('blink', 8.); f = frun(t, x, 2.6, pi/2-.0, head=(-.08, 0, 0)); f.face('wide', 'talk' if int(t*9) % 2 else 'o', .2, .06)
    for i in range(3): S.O(f'pd{i}', Z((-12.6+i*2.2, 2.6+.2*(i % 2), .01)), (0, 0, i), .85)
    for i in range(22): c = math.floor((t*5.8+i*.09)); u = (t*5.8+i*.09) % 1.; R = random.Random(i+c*31); p = Z((x+R.uniform(-.8, .5)*(.4+u), 2.6+R.uniform(-.9, .9)*(.3+u), .05+R.uniform(1.4, 2.8)*u*(1-u))); S.O(f'dp{i}', p, (0, 0, 0), 1.0*(1-.6*u))
    S.cam_(t/T, Z((x+4.6, 1.5, 1.0)), Z((x, 2.6, 1.45)), Z((x+4.1, 1.7, .95)), Z((x, 2.6, 1.5)), lens=30, shake=.05)
def s_fell(t, T):
    hit = .62; x = -4.9+min(t, hit)*4.2+.5*eout((t-hit)/.5)*(t > hit); rainy(-1.4, 2.2); S.O('pd0', Z((-.9, 2.2, .012)), (0, 0, .1), 1.75); f = P('finn'); k = seg(t, .28, hit, ein)
    if t < .28: frun(t, x, 2.2, pi/2).face('wide', 'talk')
    else: f.at(ZX+x, 2.2, pi/2, .34*math.sin(pi*clamp((t-.28)/(hit-.28)))*(t < hit)+.0-.0*k); f.root.rotation_euler = (1.42*k, 0, pi/2); f.root.location.z += .24*k; f.pose(ls=(2.7, .35), rs=(2.7, .35), le=.1, re=.1, ll=-.1+.15*math.sin(t*20)*(t > hit)*math.exp(-(t-hit)*3), rl=.1, head=(-.25*(t < hit), 0, 0)); f.face('wide' if t < hit else 'closed', 'o')
    if t > hit-.02:
        for i in range(22): u = clamp((t-hit)/(.55+.02*(i % 7))); a = i*2.399; p = Z((-.7+math.cos(a)*(.5+1.5*u), 2.2+math.sin(a)*(.4+1.2*u), .05+(2.4+.9*(i % 4)/3)*4*u*(1-u)*.8)); S.O(f'dp{i}', p, (0, 0, 0), 1.25*(1-.5*u) if u < 1 else .001)
    S.cam_(t/T, Z((-1.9, -2.6, 1.15)), Z((-2.6, 2.2, 1.35)), Z((-.8, -1.5, 1.15)), Z((-.75, 2.2, .75)), lens=26, e=lambda u: clamp(u*1.5), shake=.015+.09*math.exp(-abs(t-hit)*7)*(t > hit-.05))
MUD = '#8a6b4c'
def muddy(k): 
    m = MATS.get(('p', FS, .62, 0, 0, .0))
    if m: next(x for x in m.node_tree.nodes if x.type == 'BSDF_PRINCIPLED').inputs['Base Color'].default_value = lerp(hexc(FS), hexc(MUD), clamp(k))
def s_face(t, T):
    rainy(-1.4, 2.2); muddy(.75); S.O('pd0', Z((-1.3, 2.2, .012)), (0, 0, .1), 1.75); f = P('finn'); g = seg(t, .12, .5, back); f.at(ZX-1.3, 2.5, .15, -.62).pose(ls=(.9, .5), rs=(.9, .5), le=.9, re=.9, lean=lerp(.8, .15, clamp(g)), head=(lerp(.7, -.12, clamp(g)), 0, .10*math.sin(t*3)), ll=1.4, rl=1.4, lk=1.5, rk=1.5); f.face('closed' if t < .55 else 'open', 'flat' if t < .75 else 'worry', .2, .02); wet(f, t, 6); aim('k2', 45, Z((-2.4, -.6, 2.4)), Z((-1.3, 2.4, 1.3)), '#dbe8ff'); S.cam_(t/T, Z((-1.0, -1.2, 1.0)), Z((-1.3, 2.4, 1.12)), Z((-1.15, -.5, 1.1)), Z((-1.3, 2.4, 1.25)), lens=34)
MP, FP = (1.0, 5.2), (-.62, 4.7)          # where they stand on the pavement
def pair(t, my=-.95, fy=.95, **k): rainy(.2, WALK-.5, e=.46); aim('k2', 75, Z((-1.0, .6, 3.3)), Z((.2, WALK, 1.5)), '#e4edff'); S.O('pd1', Z((.3, 4.0, .125)), (0, 0, .3), .6)
def mst(t, yaw=-.95, **k): m = P('milo'); m.at(ZX+MP[0], MP[1], yaw, .12).idle(t, amp=.35, **k); mbag(m, yaw); return m
def fst(t, yaw=.95, **k): f = P('finn'); f.at(ZX+FP[0], FP[1], yaw, .12).idle(t, amp=.4, **k); return f
def s_tell(t, T):
    pair(t); muddy(.35); q = said('Milo! Why') or said("didn't you just TELL me"); c = since("Why didn't"); g = seg(c, -.1, .2, back); f = fst(t, ls=(.7*g+.2, .5*g), rs=(.7*g+.2, .5*g), le=.8*g, re=.8*g, head=(.02, 0, .05*math.sin(t*6))); f.talk(t, t < 2.6, 'worry', 'open' if c < 0 else 'sad', .3, .04); m = mst(t, ls=(.5, -.25), rs=(.5, -.25), le=1.4, re=1.4, head=(-.08, 0, 0)); m.face('wide' if t < 1.2 else 'open', 'flat', .2, .03); wet(m, t, 4); S.cam_(t/T, Z((.35, -.6, 1.75)), Z((.2, WALK, 1.55)), Z((.3, .1, 1.75)), Z((.2, WALK, 1.6)), lens=33)
def s_shoes(t, T): pair(t); g = seg(t, .1, .6); m = mst(t, -.35, ls=(.45, -.22), rs=(.45, -.22), le=1.3, re=1.3, head=(.34*g, 0, .05)); m.face('sad' if t < .5 else 'down', 'sad', .32, .0); wet(m, t); S.cam_(t/T, Z((.5, 2.1, 1.55)), Z((1.0, 5.2, 1.62)), Z((.6, 2.5, 1.45)), Z((1.0, 5.2, 1.58)), lens=34)
def s_old(t, T):
    c = since('Not even for'); S.mood('in', 0, exp=-.15, win=.25, lamp=.3); set_glow('strip', .7); S.Lt('top', 90, C((0, -.5, 5.0)), hexc('#a9c4e8')[:3]); S.lights['top'].rotation_euler = (0, 0, 0); aim('k2', 75, C((-.3, -1.6, 4.3)), C((0, .9, 1.3)), '#dfe9ff')
    for i, (n, x, y) in enumerate(BACK): a = P(n); f = y > 3; a.at(CX+x, y, pi if f else pi, .04).sit(t, i, head=(0, .3*math.sin(i*2+t), 0)); a.face('open', 'smile')
    m = msit(t, 0., head=(.24, .22*math.sin(t*1.3), 0), ls=(1.05, -.12), rs=(1.05, -.12)); m.face('sad', 'flat', .32); S.O('tray2', C((-.62, TY, 1.085)))
    if c > -.12: [S.O(f'b{i}', C((.30+.34*i, -.28+.05*(i % 2), 1.115)), (-pi/2, 0, .2-.25*i), 1.15*max(.001, back(clamp((c+.12-i*.13)/.2)))) for i in range(3)]
    S.cam_(t/T, C((0, -3.6, 2.2)), C((0, .9, 1.5)), C((0, -5.4, 2.7)), C((0, 1.2, 1.45)), lens=32)
def s_didnt(t, T): pair(t); muddy(.35); f = fst(t, .45, ls=(.1, .05), rs=(.1, .05), head=(.10*seg(t, .3, .8), 0, .06)); f.face('closed' if .75 < t < .88 else 'sad', 'sad' if t > .3 else 'flat', .34, .02); wet(f, t); S.cam_(t/T, Z((-.9, 1.6, 1.85)), Z((-.62, 4.7, 1.95)), Z((-.8, 2.1, 1.88)), Z((-.62, 4.7, 2.0)), lens=34)
def s_gave(t, T): pair(t); muddy(.3); g = seg(t, .1, .55, back); f = fst(t, ls=(lerp(.6, 1.4, g), -.18), rs=(lerp(.6, 1.4, g), -.18), le=.35, re=.35, head=(.05, 0, 0)); f.face('sad', 'smile', .28, .02); fan(f, t, 6, 1.0, off=(.10, -.12, -.16), yaw=.35); m = mst(t, ls=(.8, -.2), rs=(.8, -.2), le=1.2, re=1.2, head=(.12, 0, 0)); m.face('wide', 'o', .15, .06); wet(m, t, 4, 6); S.cam_(t/T, Z((.3, .3, 1.8)), Z((.15, WALK, 1.55)), Z((.2, 1.2, 1.78)), Z((.12, WALK, 1.52)), lens=33)
def s_free(t, T):
    pair(t); muddy(.3); q = said('Milo. That seat') or said('is free. It was always free'); f = fst(t, ls=(.2, .05), rs=(1.35, -.05), re=.25, head=(-.02, 0, .05)); f.talk(t, q or t < .9, 'smile', 'open', .15, .02); f.root.location = (ZX-.35, 4.75, .12); m = mst(t, -.75, ls=(1.0, -.28), rs=(1.0, -.28), le=1.2, re=1.2, head=(-.04, 0, .04)); fan(m, t, 6, .8, off=(-.08, -.10, -.26), yaw=-.75); c = since('It was always free'); m.face('wide' if c < -.9 else ('sad' if c < .1 else 'happy'), 'o' if c < -.9 else ('smile' if c < .1 else 'grin'), .25*(c < .1), .04); wet(m, t, 3, 6)
    if c < -.35: S.cam_(clamp(t/1.6), Z((1.3, 1.4, 1.85)), Z((-.3, WALK, 1.82)), Z((1.2, 1.9, 1.85)), Z((-.3, WALK, 1.86)), lens=33)
    else: S.cam_((c+.35)/1.7, Z((.35, 2.2, 1.75)), Z((1.0, 5.2, 1.70)), Z((.5, 3.0, 1.72)), Z((1.0, 5.2, 1.76)), lens=33)
def s_home(t, T):
    y0 = 2.0; rainy(16-t*0+.2, 1.6, e=.5); S.fill.data.color = (1., .86, .72); v = 1.05; X = 16+t*v; f = P('finn'); f.at(ZX+X, y0-.55, pi/2, 0).walk(t, 1.15, stride=.5, ls=(.25*math.sin(t*7), .05), rs=(1.0, .62), re=.3, head=(-.05, .45, .05*math.sin(t*7))); f.face('happy', 'grin'); m = P('milo'); m.at(ZX+X, y0+.72, pi/2, 0).walk(t+.02, 1.15, stride=.5, head=(-.08, -.4, .05*math.sin(t*7+1))); m.face('happy', 'grin'); mbag(m, pi/2); aim('k2', 90, Z((X+4.2, .4, 3.4)), Z((X, 2, 1.4)), '#ffe2bf'); [S.O(f'pd{i}', Z((17+i*1.9, 1.6+.7*(i % 2), .01)), (0, 0, i), .9) for i in range(3)]; busat(4., 0.); S.cam_(t/T, Z((X+3.8, 1.75, 1.35)), Z((X, 2.1, 1.5)), Z((X+5.6, 1.7, 1.5)), Z((X, 2.1, 1.6)), lens=31)
SGN = [(FX-1.62, .98), (FX-3.0, .98)]          # Finn's bench, going left
def signs(st=None, wide=True):
    S.O('sg0', C((-.98, 1.02, .66))); S.O('sg1', C((-2.42, 1.02, .66)), (0, 0, .05))
    if wide:
        for i, x in enumerate((-5.05, -3.55, 2.75, 4.2, 5.65)): S.O(f'sg{i+2}', C((x, 4.12, .66)), (0, 0, .05*(-1)**i))
        S.O('sg7', C((1.98, 1.02, .66)), (0, 0, -.06))
STAND = [('max', -4.3, 5.0), ('kid3', -2.8, 4.75), ('x1', -1.7, 4.2), ('kid4', 1.9, 4.6), ('x2', 3.5, 5.0), ('x5', 5.0, 4.95), ('lily', -.2, 3.0), ('twin1', .95, 2.75), ('twin2', -1.45, 2.65), ('x9', 2.6, 3.3)]
def friends(t, mode='idle', skip=()):
    for i, (n, x, y) in enumerate(STAND):
        if n not in skip: a = kid(n, CX+x, y, max(-.4, min(.4, x*.1)), t+i*.7, mode, 'open' if mode == 'idle' else None, 'smile' if mode == 'idle' else None)
def s_into(t, T):
    cafe(); c = since('he stopped'); y = -1.6 if 0 else -2.2; u = clamp(t/1.95); m = P('milo'); yy = lerp(-4.6, -2.6, u); m.at(CX+.2, yy, pi)
    m.at(CX+.2, lerp(3.4, 1.9, u), 0); m.walk(t, 1.2, stride=.45, arms=.3) if u < 1 else m.idle(t, amp=.3, head=(-.05, 0, 0)); m.root.location = (CX+4.6, lerp(-1.2, -2.6, u), 0); m.root.rotation_euler = (0, 0, -.55); m.face('open' if c < .05 else 'wide', 'smile' if c < .05 else 'o', .1, .05*(c > .05)); mbag(m, -.55); crowd(t*.0, None); S.cam_(t/T, C((2.9, -6.3, 1.75)), C((4.6, -2.0, 1.55)), C((3.3, -5.3, 1.75)), C((4.6, -2.3, 1.62)), lens=32)
def s_sign(t, T): cafe(); signs(); friends(t); tray1(); g = seg(t, .25, .55, back); f = finn(t, head=(-.05, -.15, .06), rs=(lerp(1.0, 1.25, g), lerp(0, .42, g)), re=lerp(.75, .1, g)); f.face('happy' if t > .8 else 'open', 'grin'); S.cam_(t/T, C((.2, -4.4, 1.95)), C((-.05, .9, 1.65)), C((-.1, -3.7, 1.9)), C((-.25, .9, 1.65)), lens=33)
def s_next1(t, T): cafe(); signs(); friends(t, 'idle'); tray1(); f = finn(t); f.face('happy', 'grin'); S.cam_(clamp(t/.7), C((-.6, -3.2, 1.9)), C((-.9, .9, 1.65)), C((-2.2, -2.6, 1.85)), C((-2.3, .9, 1.62)), lens=33)
def s_next2(t, T): cafe(); signs(); friends(t, 'idle'); S.cam_(clamp(t/.8), C((-2.6, -2.0, 2.0)), C((-3.0, 2.4, 1.6)), C((-4.1, -.2, 2.0)), C((-4.3, 4.1, 1.66)), lens=32)
def s_every(t, T): cafe(1.05); signs(); friends(t, 'idle'); tray1(); f = finn(t, head=(-.1, 0, 0), ls=(2.4, .3), rs=(2.4, .3), le=.2, re=.2); f.face('happy', 'grin'); S.cam_(t/T, C((.2, -4.2, 2.1)), C((-.1, 1.4, 1.7)), C((.3, -5.2, 3.1)), C((.2, 2.4, 1.55)), lens=25, e=eout)
def s_saved(t, T):
    cafe(1.05); signs(); friends(t, 'cheer'); f = finn(t, ls=(2.5, .3), rs=(2.5, .3), le=.2, re=.2, head=(-.1, 0, .06*math.sin(t*7))); f.face('happy', 'grin'); tray1()
    if t < .82: S.cam_(t/.82, C((-.75, -2.4, 1.8)), C((-.98, 1.0, 1.66)), C((-.92, -1.3, 1.72)), C((-.98, 1.0, 1.64)), lens=33, e=eout)
    else: q = t-.82; m = P('milo'); m.at(CX+4.6, -2.6, -.35).idle(t, amp=.4, ls=(1.5, -.35), rs=(1.5, -.35), le=1.5, re=1.5, head=(-.06, 0, .05)); m.face('sad' if q < .45 else 'happy', 'smile' if q < .3 else 'grin', .3, .04); mbag(m, -.35); aim('k2', 40, C((3.4, -5.4, 2.8)), C((4.6, -2.6, 1.6)), '#ffe9c8'); S.cam_(q/(T-.82), C((4.0, -5.3, 1.75)), C((4.6, -2.6, 1.68)), C((4.15, -4.7, 1.75)), C((4.6, -2.6, 1.76)), lens=33)
def s_newgirl(t, T):
    y = 5.2-t*1.0; inhall(y); set_glow('strip', 3.); m = P('nova'); m.at(LX, y, 0).walk(t, 1.25, stride=.5, arms=.2, ls=(.9, -.2), le=1.2, head=(.03, .28*math.sin(t*2.6), 0)); m.face('open', 'worry', .22, .02); S.hold('b0', m, 'l', (0, -.12, .02), (-.2, 0, 0), 1.1); [kid(n, LX+x, yy, yw, t+i, 'idle', 'open', 'smile') for i, (n, x, yy, yw) in enumerate((('kid4', -1.5, 3.8, pi-.6), ('max', 1.6, 3.2, -.4), ('x8', 1.6, 6.8, -.5)))]; S.cam_(t/T, L((.2, y-4.2, 1.3)), L((0, y, 1.45)), L((.1, y-3.2, 1.4)), L((0, y, 1.5)), lens=32)
def m2(t, x=FX, **kw): return msit(t, x, **kw)
def s_loop(t, T):
    c = since('put a dollar'); cafe(); crowd(t, (2.4, .5)); S.O('bm', C((.4, 5.83, 3.65))); tray1(); g = pays(t, t-c-.35, t-c+.45, 'nova') if 0 else pays(c, -.35, .55, 'nova', x=lerp(4.2, 2.50, clamp(t/.95))); g.face('open', 'worry', .22, .02); m = m2(t, head=(.02, .62, 0)); m.face('open', 'smile'); f = finn(t, MX, head=(0, .5, 0)); f.face('open', 'smile'); S.O('tray2', C((MX, TY, 1.085))); aim('k2', 45, C((1.9, -3.0, 2.8)), C((1.4, .4, 1.6)), '#fff0dc'); S.cam_(t/T, C((1.4, -5.3, 1.95)), C((1.35, .5, 1.55)), C((1.5, -4.0, 1.95)), C((1.45, .5, 1.56)), lens=33)
def s_ask(t, T): cafe(); crowd(t); m = P('nova'); m.at(CX+2.45, .5, -.35).idle(t, amp=.5, ls=(1.1, -.35), rs=(1.1, -.35), le=1.35, re=1.35, head=(-.04, -.12, .06)); m.talk(t, said('How much is this seat', 2) or said('And she said'), 'worry', 'open', .22, .03); S.cam_(t/T, C((2.1, -2.35, 1.68)), C((2.42, .5, 1.55)), C((2.2, -1.75, 1.70)), C((2.42, .5, 1.62)), lens=34)
def s_smiled(t, T): cafe(); crowd(t); tray1(); bills(1, TX-.36, TY-.06, sc=1.25); m = m2(t, head=(.18-.2*seg(t, .2, .5), .35, .05)); m.face('down' if t < .25 else ('open' if t < .65 else 'happy'), 'flat' if t < .3 else ('smile' if t < .65 else 'grin'), .08, .02); f = finn(t, MX, head=(0, .5, 0)); f.face('open', 'smile'); aim('k2', 40, C((-.6, -2.4, 2.8)), C((FX, .9, 1.8)), '#ffe6bf'); S.cam_(t/T, C((.85, -2.4, 1.95)), C((FX, .95, 1.74)), C((.75, -1.6, 1.92)), C((FX, .95, 1.82)), lens=34)
def s_back(t, T):
    cafe(); crowd(t, (2.4, .5)); tray1(); k = seg(t, .1, .75); m = m2(t, head=(-.02, .62, 0), ls=(lerp(1.0, 1.4, k), .35*k), le=lerp(.75, .15, k)); m.face('open', 'smile', .05, .02); p = hand(m, 'l'); a = Vector(C((TX-.36, TY-.06, 1.17))); b = Vector((p.x+.12, p.y-.12, p.z+.14)); S.O('b0', tuple(a.lerp(b, seg(t, .05, .3, clamp))), (lerp(-pi/2, -.2, clamp(t/.4)), 0, .1), 1.25); g = P('nova'); g.at(CX+2.42, .42, -pi/2+.55).idle(t, amp=.4, ls=(1.0*k, -.1), le=.7, head=(.08, -.1, 0)); g.face('wide', 'o', .1, .05); f = finn(t, MX, head=(0, .5, 0)); f.face('happy', 'grin'); S.O('tray2', C((MX, TY, 1.085))); S.cam_(t/T, C((1.5, -4.3, 1.95)), C((1.45, .5, 1.58)), C((1.5, -3.9, 1.95)), C((1.45, .5, 1.6)), lens=33)
def s_end(t, T):
    cafe(); c = since("It was always free", 1); q = said("It's free. It was always free"); crowd(t, None); tray1(); S.O('tray2', C((MX, TY, 1.085))); aim('k2', 45, C((.4, -3.0, 2.8)), C((1.0, .6, 1.6)), '#ffe6bf')
    if c < -.12: m = m2(t, head=(-.03, .45, .04)); m.talk(t, q, 'smile', 'open', .06, .03); S.cam_(clamp(t/1.7), C((.95, -2.3, 1.92)), C((FX+.05, .95, 1.78)), C((.85, -1.7, 1.92)), C((FX+.05, .95, 1.84)), lens=34)
    else:
        m = m2(t, head=(-.03, .40, .05)); m.talk(t, q, 'grin', 'open' if c < .9 else 'happy', .0, .03); f = finn(t, MX, head=(-.02, .45, 0), ls=(1.0, .0)); f.face('happy', 'grin'); d = seg(c, .25, .7, back); g = P('nova'); g.at(CX+2.12, .95, 0, .14+.45*(1-d)).sit(t, head=(-.02, -.4, .05)); g.face('open' if c < .7 else 'happy', 'grin', .1, .03); S.hold('b0', g, 'r', (0, -.14, .10), (-.25, 0, .1), 1.05); S.cam_((c+.12)/2.2, C((.62, -4.4, 2.0)), C((.6, .8, 1.62)), C((.62, -5.4, 2.05)), C((.6, .8, 1.66)), lens=32, e=eout)
SH = [(0, s_hook), ('just to sit', s_sitnext), ('And I took', s_took), ('And that', s_worst), ('His name was', s_milo), ('And on Monday', s_walkup), ('put a dollar', s_lay), ('Excuse me', s_excuse), ('How much is this seat#1', s_seat), ('So I said', s_one), ('Tuesday', s_two), ('Wednesday', s_three), ('And he never', s_never), ('He just sat', s_satdown), ('like it was', s_best), ('And then on Thursday', s_pour), ('And I was on', s_warm), ('and I looked out', s_look), ('And there was Milo', s_there), ('And I thought', s_wait), ('So I asked', s_asked), ("He hasn't had", s_driver), ('And I looked in', s_pocket), ('And I had ALL', s_all), ('And the bus was', s_leaving), ('So quick', s_sub), ('STOP THE BUS', s_stop), ('And I ran', s_ran), ('And I fell', s_fell), ('With my face', s_face), ('And I said, Milo! Why', s_tell), ('And he looked', s_shoes), ('At my old', s_old), ("And I didn't", s_didnt), ('So I gave', s_gave), ('And I said, Milo. That', s_free), ('And we walked', s_home), ('And the next day', s_into), ('Because there was', s_sign), ('And on the one', s_next1), ('And on the one#1', s_next2), ('Every single seat', s_every), ('Saved for', s_saved), ('And on Monday#1', s_newgirl), ('She walked up', s_loop), ('And she said', s_ask), ('And Milo smiled', s_smiled), ('and he gave it', s_back), ("It's free", s_end)]
def make(w, h):
    global S; load(12); S = Stage(w, h); build(S); G.S = S; film10.S = S; r = finish(S, 12, SH, 1.35); w_ = S.shots
    def clean(fn):
        def g(t, T):
            muddy(0); fn(t, T); c = S.cam.data
            if c.clip_start > 1:        # keep near raindrops out without cutting the ground
                upd(); h = math.atan(18/c.lens); d = S.cam.matrix_world.to_quaternion() @ Vector((0, 0, -1)); p = -math.asin(d.z); z = S.cam.location.z-.2; c.clip_start = max(.3, min(1.45, .9*z*math.cos(h)/max(.05, math.sin(h+p))))
        return g
    S.shots = [(a, clean(f)) for a, f in S.shots]; return r
