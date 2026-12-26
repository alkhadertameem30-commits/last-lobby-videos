"""The worst lemonade in the world."""
from lib4 import *
S = None; PX, PY = 2.45, -.85; TH = 2*pi/11
SCX, SCY = 15.5*math.sin(TH), 15.5*math.cos(TH)
def Q(a): c, s_ = math.cos(-TH), math.sin(-TH); return (SCX+a[0]*c-a[1]*s_, SCY+a[0]*s_+a[1]*c, a[2])
YL = '#ffd93b'; LEM = '#ffe36b'
def cup():
    B = Batch('cup'); B.lathe(plain('#ffffff', .6), [(0, 0), (.085, 0), (.125, .27), (.115, .27), (.1, .22), (0, .22)], n=28); B.lathe(plain('#ffcf2a', .6), [(.098, .07), (.114, .185), (.109, .185), (.09, .07)], n=28); B.cyl(plain(LEM, .15), (0, 0, .235), .112, .012, n=28); return B.done()
def pitcher():
    B = Batch('pit'); g = glassy('#dff4fa', .22); B.lathe(plain(LEM, .12), [(0, .02), (.20, .02), (.24, .30), (.21, .46), (0, .46)], n=36); B.lathe(g, [(.0, 0), (.225, 0), (.27, .30), (.235, .58), (.26, .66)], n=36)
    [B.box(plain('#ffffff', .4), (.36, 0, z), s_, bevel=.03, seg=3) for z, s_ in ((.50, (.2, .06, .06)), (.18, (.2, .06, .06)))]; B.box(plain('#ffffff', .4), (.45, 0, .34), (.06, .06, .36), bevel=.03, seg=3)
    for i, (x, y) in enumerate(((-.08, -.17), (.10, -.15), (0, .1))): B.cyl(plain('#fff6b0', .4), (x, y, .36+.06*(i % 2)), .085, .02, (pi/2-.2, 0, .3*i), n=24); B.cyl(plain('#ffc91f', .4), (x, y+.012, .36+.06*(i % 2)), .10, .015, (pi/2-.2, 0, .3*i), n=24)
    return B.done()
def pot():
    B = Batch('pot'); m = plain('#c8643a', .75, grain=.25); B.lathe(m, [(0, 0), (.30, 0), (.40, .48), (.46, .48), (.48, .64), (.40, .64), (.37, .54), (0, .54)], n=40); B.cyl(plain('#4a2f1e', .95, grain=.6), (0, 0, .545), .385, .04, n=32); [B.cyl(plain('#ffffff', .7), (.37*math.sin(a)*1.0, -.37*math.cos(a), .30), .05, .03, (pi/2, 0, a), n=16) for a in (-.7, 0, .7)]; return B.done()
def bloom():
    B = Batch('bloom'); pk = plain('#ff6fa8', .6, grain=.15); p2 = plain('#ff9cc4', .6, grain=.15)
    for i in range(12): a = 2*pi*i/12; B.ball(pk if i % 2 else p2, (.66*math.cos(a), -.02 if i % 2 else .05, .66*math.sin(a)), .42, (1, .2, .48), (0, -a, 0), sub=3)
    B.ball(plain('#ffc62e', .7, grain=.4), (0, -.03, 0), .40, (1, .45, 1), sub=4)
    for i in range(26): r = .36*math.sqrt((i+.5)/26); a = i*2.4; B.ball(plain('#e08a1a', .7), (r*math.cos(a), -.03-.18*math.sqrt(max(0, 1-(r/.4)**2)), r*math.sin(a)), .028, sub=1)
    B.ball(plain('#4f9a45', .7), (0, .12, 0), .28, (1, .6, 1), sub=3); return B.done()
def stemx(z): return .55*math.sin(z*2*pi)*z*(1-.3*z)
def stem():
    B = Batch('stem'); m = plain('#4f9a45', .7, grain=.2); n = 26
    for i in range(n): z0, z1 = i/n, (i+1)/n; a, b = Vector((stemx(z0), 0, z0*10)), Vector((stemx(z1), 0, z1*10)); d = b-a; B.cyl(m, tuple((a+b)/2), .20-.07*z0, d.length*1.08, tuple(d.to_track_quat('Z', 'Y').to_euler()), r2=.20-.07*z1, n=16)
    return B.done()
def leaf():
    B = Batch('leaf'); m = plain('#5fae4f', .65, grain=.15); B.ball(m, (.5, 0, .10), .5, (1, .42, .10), (0, -.22, 0), sub=4); B.box(plain('#3f8a3a', .7), (.45, 0, .13), (.85, .035, .05), (0, -.22, 0), bevel=.01); return B.done()
def bird(c, c2):
    B = Batch('bird'); m = plain(c, .8, grain=.25); B.ball(m, (0, .02, .18), .19, (1, 1.15, 1), sub=3); B.ball(plain(c2, .8), (0, -.09, .13), .13, (.95, .8, 1), sub=3); B.ball(m, (0, -.10, .40), .15, sub=3); B.cyl(plain('#ffa62b', .5), (0, -.28, .39), .045, .1, (pi/2, 0, 0), r2=.005, n=12); [B.ball(plain('#1c120c', .2), (q*.07, -.225, .44), .027, sub=2) for q in (-1, 1)]; [B.ball(m, (q*.18, .06, .2), .13, (.35, 1.1, .7), (.3, 0, 0), sub=2) for q in (-1, 1)]; B.box(m, (0, .28, .2), (.12, .2, .04), (.4, 0, 0), bevel=.015); return B.done()
def sack():
    B = Batch('sack'); m = plain('#f6ead0', .95, grain=.5); B.box(m, (0, 0, .62), (1.0, .56, 1.2), bevel=.16, seg=6); B.box(m, (0, 0, 1.28), (.62, .30, .22), bevel=.08, seg=4); B.box(plain('#d8353f', .7), (0, 0, 1.19), (.56, .34, .07), bevel=.03, seg=3); B.box(plain('#ff9dbb', .7), (0, -.285, .62), (.80, .02, .50), bevel=.008); o = B.done(); text('SUGAR', .235, '#ffffff', (0, -.302, .62), parent=o, extrude=.006); return o
def jar():
    B = Batch('jar'); B.lathe(glassy('#e6f6ff', .07), [(0, 0), (.50, 0), (.56, .08), (.56, 1.0), (.42, 1.16), (.42, 1.26)], n=48); B.cyl(plain('#e9b93c', .35, .75), (0, 0, .50), .50, .93, n=40); R_ = random.Random(3); g = [plain('#f6c738', .28, .8), plain('#e0a11f', .3, .8), plain('#ffdf6b', .3, .7)]
    for i in range(150): a = R_.random()*2*pi; z = .05+R_.random()*.92; B.cyl(g[i % 3], (.505*math.cos(a), .505*math.sin(a), z), .10, .028, (R_.uniform(1.1, 1.9), 0, a+pi/2+R_.uniform(-.5, .5)), n=18, bevel=.006)
    for i in range(34): a = i*2.4; r = .46*math.sqrt(i/34); B.cyl(g[i % 3], (r*math.cos(a), r*math.sin(a), 1.0+.10*(1-r/.46)), .10, .028, (R_.uniform(-.4, .4), R_.uniform(-.4, .4), 0), n=18, bevel=.006)
    return B.done()
def coin(): B = Batch('coin'); B.cyl(plain('#f6c738', .28, .8), (0, 0, 0), .11, .03, (pi/2, 0, 0), n=32, bevel=.008); B.cyl(plain('#ffe99a', .3, .6), (0, -.017, 0), .075, .006, (pi/2, 0, 0), n=28); return B.done()
def build(st):
    st.make = maker({'poppy': lambda: Actor('poppy', hair='#4a2a1a', style='pigtails', top='#ffd23c', legs='#ffffff', skirt='#ffb928', scale=.60, shoes='#e8455a', bow='#e8455a'), 'gramps': lambda: cast('albert', False)}); worlds(st)
    B = Batch('ground'); B.box(cobble(), (0, 0, -.05), (90, 90, .1), bevel=0); B.done(); ring(st, False, skip=(5, 6, 4.5, 5.5), special={0: (None, 'BAKERY'), 1: (None, 'STORE'), 9: (None, 'POST'), 10: (None, 'TOYS')}); lights(st); p = st.props; st.dog = Dog(); st.actors['dog'] = st.dog; st.lights['pk'] = st.light('AREA', (0, -2.6, 2.3), 0, hexc('#fff2dc')[:3], 1.6); st.lights['pk'].rotation_euler = (1.42, 0, 0)
    B = Batch('stand'); w = planks('#d9a566', .22, 'x'); wd = wood('#b57a43'); B.box(w, (0, 0, .5), (2.3, .75, 1.0), bevel=.02); B.box(wd, (0, 0, 1.03), (2.55, .95, .08), bevel=.03, seg=3); [B.box(wd, (q*1.15, r, 1.6), (.09, .09, 3.2), bevel=.02) for q in (-1, 1) for r in (.36,)]
    for i in range(9): m = plain('#ffffff' if i % 2 else YL, .8, grain=.1); x = -1.2+i*.3; B.box(m, (x, -.05, 3.02), (.3, 1.25, .06), (.30, 0, 0), bevel=.01); B.cyl(m, (x, -.655, 2.80), .15, .05, (pi/2, 0, 0), n=24); B.box(m, (x, -.655, 2.87), (.3, .05, .12), bevel=.005)
    B.box(plain('#ffffff', .6), (0, -.40, .56), (1.95, .05, .62), bevel=.03, seg=3); B.box(plain(YL, .6), (0, -.41, .56), (1.85, .05, .53), bevel=.03, seg=3); B.box(wood('#8a5a35'), (0, .95, .15), (.9, .7, .3), bevel=.03); B.done()
    text('LEMONADE', .285, '#7a4a12', (0, -.445, .66), extrude=.006); text('1 COIN', .17, '#d8353f', (0, -.445, .41), extrude=.006); [text('?', .5, '#ffd34d', (0, 0, -90)) for _ in ()]
    p['pit'] = pitcher(); p['pot'] = pot(); p['bloom'] = bloom(); p['stem'] = stem(); p['jar'] = jar(); p['coin'] = coin(); p['sack'] = sack()
    for i in range(8): p[f'c{i}'] = cup()
    for i in range(6): p[f'lf{i}'] = leaf()
    for i, c in enumerate((('#4f9fe0', '#ffffff'), ('#ffb52e', '#fff3cf'), ('#e8604f', '#ffe3d6'), ('#59b36a', '#f0ffe6'))): p[f'b{i}'] = bird(*c)
    B = Batch('strm'); B.cyl(plain(LEM, .15), (0, 0, -.5), .028, 1.0, n=14); p['strm'] = B.done(); B = Batch('drop'); B.ball(plain(LEM, .15), (0, 0, 0), .04, sub=2); 
    for i in range(6): B = Batch('drop'); B.ball(plain(LEM, .15), (0, 0, 0), .04, sub=2); p[f'd{i}'] = B.done()
    for i in range(3): B = Batch('q'); o = B.done(); text('?', .62, '#ffd34d', (0, 0, 0), parent=o, extrude=.05); p[f'q{i}'] = o
    B = Batch('ice'); B.cyl(plain('#dfa45c', .8, grain=.3), (0, 0, .14), .02, .32, r2=.13, n=20); B.ball(plain('#ff9dbb', .6, grain=.2), (0, 0, .36), .16, sub=3); B.ball(plain('#fff3df', .6, grain=.2), (0, 0, .56), .14, sub=3); p['ice'] = B.done()
    B = Batch('salt'); B.lathe(plain('#f4f8fb', .35), [(0, 0), (.13, 0), (.10, .30), (0, .30)], n=24); B.lathe(plain('#b9c2cb', .25, .9), [(.105, .30), (.10, .37), (.05, .41), (0, .41)], n=24); o = p['salt'] = B.done(); text('SALT', .085, '#2f5fa8', (0, -.127, .15), parent=o, extrude=.003)
    for i in range(10): B = Batch('gr'); B.box(plain('#ffffff', .4), (0, 0, 0), (.022,)*3, bevel=0); p[f'g{i}'] = B.done()
    B = Batch('bub'); wh = plain('#ffffff', .5, emit=.35); [B.ball(wh, (x, .15, z), r, (1, .3, 1), sub=4) for x, z, r in ((0, 0, .85), (-.65, -.05, .55), (.65, -.05, .55), (-.3, .42, .5), (.35, .42, .52), (0, -.4, .5))]; [B.ball(wh, (x, .15, z), r, (1, .5, 1), sub=3) for x, z, r in ((-.55, -1.0, .15), (-.72, -1.28, .09))]; p['bub'] = B.done()
    B = Batch('bike'); k = plain('#2b2b30', .6); r = plain('#e8455a', .35); s_ = plain('#c9d0d8', .25, .8)
    for q in (-1, 1): [B.box(k, (q*.42+.26*math.cos(a), 0, .26*math.sin(a)), (.05, .06, .075), (0, -a, 0), bevel=.01) for a in [i*2*pi/26 for i in range(26)]]; [B.box(s_, (q*.42, 0, 0), (.02, .02, .5), (0, a, 0), bevel=0) for a in (0, pi/3, 2*pi/3)]
    def rod(a, b, m, w=.05): a, b = Vector(a), Vector(b); d = b-a; B.cyl(m, tuple((a+b)/2), w/2, d.length, tuple(d.to_track_quat('Z', 'Y').to_euler()), n=12)
    for a, b in (((-.42, 0, 0), (-.18, 0, .36)), ((-.42, 0, 0), (0, 0, -.02)), ((0, 0, -.02), (-.2, 0, .42)), ((0, 0, -.02), (.3, 0, .38)), ((-.18, 0, .36), (.3, 0, .38)), ((.42, 0, 0), (.28, 0, .52))): rod(a, b, r, .06)
    rod((.28, 0, .52), (.18, 0, .56), s_); B.box(k, (-.22, 0, .45), (.22, .1, .05), bevel=.02); p['bike'] = B.done()
    B = Batch('cas'); c = plain('#c9b8e8', .7, grain=.15); d = plain('#8a5bb0', .6); B.box(c, (0, 0, 0), (.8, .3, .55), bevel=.02); [B.box(c, (-.3+i*.2, -.1, .32), (.11, .1, .12), bevel=.01) for i in range(4)]; [(B.cyl(c, (q*.45, 0, .1), .15, .8, n=20), B.cyl(d, (q*.45, 0, .68), .20, .38, r2=.005, n=20)) for q in (-1, 1)]; B.cyl(c, (0, .05, .4), .15, .5, n=20); B.cyl(d, (0, .05, .83), .2, .38, r2=.005, n=20); B.box(plain('#6b4529', .7), (0, -.16, -.12), (.2, .04, .3), bevel=.02); p['cas'] = B.done()
def sun(e=.12): S.mood('day', 4.6, (1, .93, .8), (.9, 0, .5), .85, (.75, .86, 1), exp=e, win=.25, lamp=.3); S.O('pit', (-.65, -.05, 1.07), (0, 0, pi+.5), 1.); S.O('c0', (.35, -.12, 1.07)); S.O('c1', (.68, .02, 1.07))
def flower(H=.55, w=.28, b=.26, ps=1., t=0., droop=.25, lv=None):
    """H stem length, w stem width factor, b bloom scale"""
    S.O('pot', (PX, PY, 0), (0, 0, 0), ps); z0 = .55*ps; sw = .012*math.sin(t*1.7); o = S.O('stem', (PX, PY, z0), (0, sw, 0), (w, w, H/10)); tx = PX+stemx(1)*w+math.sin(sw)*H; tz = z0+H
    S.O('bloom', (tx, PY-.10*b-.06*w, tz), (droop+.03*math.sin(t*1.3), .06*math.sin(t*1.1), .05*math.sin(t*.9)), b)
    for i in range(6 if H > 5 else 3 if H > 1.5 else 2): f = (.16, .30, .46, .60, .73, .85)[i] if H > 5 else (.3, .5, .7)[i]; q = 1 if i % 2 else -1; S.O(f'lf{i}', (PX+stemx(f)*w, PY, z0+H*f), (0, .1*math.sin(t*1.5+i), (0 if q > 0 else pi)+(-.3 if q > 0 else .3)), (lv or min(2.0, .22+.17*H))*(1-.4*f))
    return tx, tz
def pop(t, x=0, y=.95, yaw=0, mode='idle', e='open', m='smile', z=.3, **k): return kid('poppy', x, y, yaw, t, mode, e, m, z=z, **k) if S.Lt('pk', 95) is None else None
def hcup(i, a, tilt=0., side='r', off=(0, -.06, -.12)): return S.hold(f'c{i}', a, side, off, (tilt, 0, a.root.rotation_euler[2]))
def drink(a, k=1.): a.pose(rs=(1.62*k+.35*(1-k), -.28*k), re=1.95*k+1.0*(1-k), ls=(.05, .06), head=(-.18*k, 0, 0))
def pour(n, t, T, i=2, look=None):
    """sneaky pour into the pot from behind it; returns the actor"""
    a = P(n); a.at(PX+.735*a.scale, PY+.98*a.scale+.10, 0); u = seg(t, .0, .28); a.pose(rs=(1.28, .0), re=.12, ls=(.05, .08), head=(.05, .75*math.sin(t*3.2+1) if look is None else look, 0), lean=.06); a.face('open', 'smile', .1, .03); c = hcup(i, a, 2.05*u, off=(0, -.12, -.02)); 
    if t > .16: h = Vector(c.location); z = .62; S.O('strm', (h.x, h.y-.20, h.z-.03), (0, 0, 0), (1, 1, max(.01, (h.z-z)*seg(t, .16, .38))))
    for j in range(5): v = (t*2.4+j*.2) % 1; S.O(f'd{j}', (PX+(j-2)*.14*v*2, PY-.16-.15*v, .62+.5*v*(1-v)*2), sc=.8 if t > .35 else .001)
    return a
def s_hook(t, T): sun(); flower(t=t); w = .3*math.sin(t*10); pop(t, e='happy' if t % 1.6 > 1.1 else 'open', m='grin', ls=(2.5, .25), le=.35+w); S.cam_(t/T, (.5, -5.0, 1.75), (0, 0, 1.33), (.2, -3.9, 1.8), (0, .3, 1.36), lens=32)
def s_nobody(t, T):
    sun(); flower(t=t)
    for i, (n, x, y) in enumerate((('baker', -1.15, -3.0), ('teacher', .1, -2.7), ('post', 1.25, -3.1), ('nurse', -.55, -1.9), ('farmer', .75, -1.8))): a = kid(n, x, y, .1*(-x), t+i, 'idle', 'wide' if i % 2 else 'open', 'worry' if i % 2 else 'grin', rs=(1.0, -.15), re=1.0, head=(0, .5*math.sin(t*2.4+i), 0)); hcup(2+i, a)
    S.cam_(t/T, (.3, -8.6, 2.0), (0, -2.8, 2.05), (0, -7.9, 2.0), (0, -2.8, 2.1), lens=33)
def s_name(t, T): sun(); c = since('She was six'); a = pop(t, e='wide' if c > .1 else 'open', m='grin', **(dict(rs=(2.2, .3), re=.4, ls=(2.0, .3), le=.4) if c > .05 else dict(rs=(1.0, -.4), re=1.6, ls=(1.0, -.4), le=1.6))); S.cam_(t/T, (.25, -2.6, 1.85), (0, .9, 1.80), (.1, -1.7, 1.85), (0, .9, 1.82), lens=35)
def s_first(t, T): sun(); flower(t=t); pop(t, m='grin'); [kid(n, x, y, yw, t+x, 'walk', 'open', 'smile') for n, x, y, yw in (('baker', -4.5+t*.5, 3.5, pi/2-.3), ('lily', 5.5-t*.5, 2.2, -pi/2+.3), ('max', -5.5+t*.5, 6, pi/2-.2))]; S.cam_(t/T, (3.5, -13.5, 6.2), (0, 3, 2.6), (1.2, -8.0, 2.6), (0, 1, 1.9), lens=30)
def s_coin(t, T): sun(); pop(t); u = seg(t, .15, .5, ein); S.O('coin', (.05, -.18, 1.62-.52*u+.12*math.sin(pi*clamp((t-.5)/.25))), (0, 0, t*9 if t < .5 else 0)); S.cam_(t/T, (.75, -2.7, 1.55), (.1, -.3, .74), (.5, -2.3, 1.45), (.1, -.3, .76), lens=34)
def s_bought(t, T): sun(); flower(t=t); pop(t, m='grin', rs=(1.5, .1), re=.2, head=(0, .4, 0)); a = kid('finn', -1.55, -.75, pi/2+.35-.25, t, 'idle', 'happy', 'grin', ls=(1.5, .0), le=.3); S.hold('coin', a, 'l', (0, -.05, -.12), (0, 0, .3), 1.2); S.cam_(t/T, (-1.9, -5.0, 1.75), (-.6, 0, 1.5), (-1.5, -4.5, 1.75), (-.6, 0, 1.5), lens=32)
FX, FY = -1.7, -1.5
def s_sip(t, T): sun(); pop(t, x=.1, e='wide', m='o', head=(0, .6, 0)); a = P('finn'); a.at(FX, FY, .25); k = seg(t, .05, .4); drink(a, k); a.face('closed' if t > .5 else 'open', 'smile', 0, .03); hcup(2, a, -.95*k); S.cam_(t/T, (FX+.5, -4.9, 1.75), (FX+.25, -1.2, 1.7), (FX+.3, -4.3, 1.75), (FX+.1, -1.3, 1.75), lens=36)
def s_forgot(t, T):
    sun(); a = P('finn'); w = math.sin(t*4); a.at(FX, FY, .1).pose(ls=(.3, .25), rs=(.5, .3), le=.4, re=.4, head=(.05, .1*w, .22*w), roll=.10*w); a.face('wide', 'o' if t < 1. else 'worry', .3, .08); hcup(2, a, .5+.2*w)
    for i in range(3): q = t*2.4+i*2.1; k = back(clamp((t-.25-i*.12)/.25)); S.O(f'q{i}', (FX+.95*math.cos(q), FY+.5*math.sin(q)-.1, 2.75+.1*math.sin(t*5+i)), (0, .2*math.sin(t*4+i), 0), max(.001, k*.85))
    S.cam_(t/T, (FX+.1, -5.4, 1.9), (FX, -1.5, 1.98), (FX, -5.0, 1.9), (FX, -1.5, 2.05), lens=36)
def s_salty(t, T): sun(); a = P('finn'); j = .03*math.sin(t*60)*(t > .2); k = seg(t, .3, .6); a.at(FX+j, FY, 0).pose(ls=(2.0*k+.3, -.42*k), rs=(2.0*k+.3, -.42*k), le=1.75*k+.3, re=1.75*k+.3, head=(.12*k, 0, j*3), hip=-.05*k); a.face('closed' if t > .15 else 'wide', 'worry', -.35, -.03); S.cam_(t/T, (FX+.2, -4.6, 1.8), (FX, -1.5, 1.72), (FX, -3.6, 1.8), (FX, -1.5, 1.75), lens=39, shake=.05)
def s_eyes(t, T): sun(); c = since('Is it good'); a = pop(t, y=.75, e='wide', m='smile', head=(-.28, .06, .10*seg(c, 0, .5)), rs=(1.0, -.4), re=1.6, ls=(1.0, -.4), le=1.6); a.talk(t, said('Is it good'), 'smile', 'wide', .3, .06); S.cam_(t/T, (-.4, -2.3, 2.75), (0, .7, 1.85), (-.15, -1.15, 2.55), (0, .7, 1.86), lens=35)
def s_wow(t, T): sun(); c = since('Wow'); a = P('finn'); a.at(FX, FY, .35).idle(t, amp=.3, rs=(1.0, -.1), re=1.4, ls=(.05, .06), head=(.02, .25, 0)); hcup(2, a); a.talk(t, said('And I said') or said('Wow'), 'worry' if c < .25 else 'grin', 'wide', .3 if c < .2 else .1, .06); S.cam_(t/T, (FX+.5, -4.6, 1.8), (FX, -1.5, 1.8), (FX+.2, -3.7, 1.8), (FX, -1.5, 1.83), lens=37)
def s_proud(t, T): sun(); flower(t=t); c = since('But when she'); g = seg(c, 0, .4); pop(t, yaw=pi*g, m='smile'); a = P('finn'); a.at(PX+.6, PY+.95, 0).idle(t, rs=(1.1, 0), re=.6, head=(.05, (-.7*math.sin(t*3)) if c < 0 else -.75, 0)); a.face('open' if c < 0 else 'stern', 'flat'); hcup(2, a); S.cam_(t/T, (1.6, -5.6, 1.9), (1.3, 0, 1.45), (1.7, -4.9, 1.9), (1.5, 0, 1.45), lens=31)
def s_pour(t, T): sun(); flower(t=t); pop(t, yaw=pi); pour('finn', t, T, 2, -.55); S.cam_(t/T, (PX-.5, -4.3, 1.75), (PX+.2, -.7, 1.15), (PX-.2, -3.6, 1.65), (PX+.2, -.7, 1.1), lens=33)
def s_baker(t, T): sun(); flower(t=t); pop(t, e='wide', m='grin', head=(-.1, .5, 0)); a = kid('baker', -1.75, -1.0, .45, t, 'idle', 'wide', 'grin', rs=(1.0, -.1), re=1.3, head=(0, .2, 0)); a.talk(t, said('Wow', 1), 'worry' if t < .8 else 'grin', 'wide', .3, .06); hcup(3, a); S.cam_(t/T, (-1.7, -5.3, 1.95), (-.95, 0, 1.85), (-1.4, -4.8, 1.95), (-.9, 0, 1.85), lens=32)
def fp(n, i, dx=0.):
    def f(t, T): sun(); flower(.62+.04*i, t=t); pop(t, yaw=pi); pour(n, t, T, i, -.5+.1*math.sin(t*4)); S.cam_(t/T, (PX-.3+dx, -4.9, 1.9), (PX+.25, -.7, 1.5), (PX-.1+dx, -4.3, 1.8), (PX+.25, -.7, 1.45), lens=33)
    return f
def s_gramps(t, T): sun(); pop(t, e='wide', m='grin', head=(-.1, .5, 0)); a = P('gramps'); a.at(-1.75, -1.2, .3); k = seg(t, 0, .25); d = seg(t, T*.62, T*.62+.25); drink(a, k*(1-d)); a.face('closed' if d < .5 else 'happy', 'smile' if d < .5 else 'grin', 0, .04); hcup(4, a, -(1.0+.5*t/T)*k*(1-d)); S.cam_(t/T, (-1.8, -5.4, 1.95), (-1.3, 0, 2.05), (-1.6, -4.7, 1.95), (-1.4, -.6, 2.1), lens=33)
def s_ice(t, T):
    sun(); a = P('gramps'); a.at(-1.75, -1.4, 0).pose(ls=(.45, -.10), le=.75, rs=(1.30, -.62+.04*math.sin(t*22)), re=.30, head=(.12, 0, .06*math.sin(t*3))); a.face('happy', 'grin', 0, .04); i = S.hold('ice', a, 'l', (0, -.05, -.05), (0, 0, 0), 1.1); q = S.hold('salt', a, 'r', (0, -.05, .1), (0, 0, 0), 1.25); q.location = (i.location.x-.14, i.location.y-.02, i.location.z+1.22+.05*abs(math.sin(t*22))); q.rotation_euler = (0, pi-.5, 0)
    for j in range(10): v = (t*2.6+j*.1) % 1; S.O(f'g{j}', (i.location.x+.10*math.sin(j*2.3)*(.4+v), i.location.y-.05+.08*math.cos(j*1.7), q.location.z-.46-.22*v), (j, v*5, 0), 1.6)
    S.cam_(t/T, (-1.5, -5.0, 2.9), (-1.70, -1.4, 1.85), (-1.6, -4.4, 2.9), (-1.70, -1.4, 1.88), lens=35)
LINE = ['otto', 'lily', 'post', 'max', 'teacher', 'twin1', 'baker', 'x1', 'nurse', 'kid3', 'farmer', 'x5', 'kid4', 'x3', 'twin2', 'x6']
def line(t, n=16, dx=1.05, look=0, e='open', m='flat', x0=-1.7, y0=-1.2):
    for i, k in enumerate(LINE[:n]): kid(k, x0-dx*i*.82, y0-.42*i*.62, pi/2-.75, t+i, 'idle', e if i % 3 else 'wide', m if i % 2 else 'worry', head=(0, .3+look*math.sin(t*1.8+i), 0))
def s_line(t, T): sun(); flower(.8, t=t); pop(t, e='happy', m='grin', rs=(2.5, .2), ls=(2.5, .2)); u = t/T; line(t); S.cam_(u, (2.4, -5.4, 2.5), (-1.2, -.9, 1.6), (.3, -8.6, 3.4), (-5.4, -2.6, 1.3), lens=30)
def s_because(t, T): sun(); line(t, 12, look=.9); S.cam_(t/T, (-2.6, -6.4, 1.9), (-4.6, -2.2, 1.75), (-4.4, -6.9, 1.9), (-6.2, -2.8, 1.75), lens=33)
def s_more(t, T):
    sun(); H = .9+.12*math.sin(t*9)*(.5+t/T)+.35*t/T; flower(H, .32, .3, t=t*3); pop(t, yaw=pi)
    for i, (n, x, yw) in enumerate((('otto', PX+1.35, -.95), ('nurse', PX-1.25, .95))):
        a = P(n); a.at(x, PY+.45, yw).pose(rs=(1.3, 0), re=.1, ls=(1.3, 0), le=.1, head=(.15, 0, 0)); a.face('open', 'smile', .1, .03); c = hcup(5+i, a, 2.0, 'r' if i else 'l', (0, -.12, -.02)); 
    for j in range(5): v = (t*2.2+j*.2) % 1; S.O(f'd{j}', (PX+(j-2)*.10, PY-.2, 1.75-1.1*v), sc=1.5)
    S.cam_(t/T, (PX+.1, -5.4, 1.7), (PX, -.7, 1.3), (PX, -4.8, 1.6), (PX, -.7, 1.3), lens=33)
def s_grow(t, T): sun(); c = since('it started'); u = seg(c, 0, 1.0); j = .05*math.sin(t*50)*(c > -.6)*(c < 1.); H = 1.1+1.0*u; flower(H, .36+.1*u, .32+.16*u, t=t+j); S.O('pot', (PX+j*.4, PY, 0), (0, j, 0)); a = kid('finn', PX+1.5, .6, -.5, t, 'idle', 'wide', 'o' if c > 0 else 'flat', head=(-.1*u, .5, 0)); S.cam_(t/T, (PX+.2, -3.9, 1.1), (PX+.1, -.8, 1.2), (PX+.4, -5.0, 1.2), (PX+.4, -.8, 1.7), lens=33, shake=.03)
def s_tpop(t, T): sun(); H = 2.1+.9*seg(t, .1, .7, back); tx, tz = flower(H, .55, .55, 1.1, t); kid('poppy', PX-1.2, -1.0, .4, t, 'idle', 'wide', 'grin', head=(-.35, .7, 0), rs=(2.6, .2)); S.cam_(t/T, (PX-.6, -6.4, 1.3), (PX-.4, -.8, 1.9), (PX-.5, -6.0, 1.3), (PX-.4, -.8, 2.05), lens=31)
def s_tbak(t, T): sun(); H = 3.0+2.1*seg(t, .1, .8, back); flower(H, .85, .85, 1.35, t); kid('baker', PX-1.6, -1.2, .5, t, 'idle', 'wide', 'o', head=(-.35, .6, 0), ls=(1.0, .3)); kid('poppy', PX+1.5, -1.4, -.5, t, 'cheer', 'wide', 'grin'); S.cam_(t/T, (PX-.4, -8.2, 1.3), (PX-.1, -.8, 2.9), (PX-.3, -8.6, 1.3), (PX-.1, -.8, 3.3), lens=29)
BIG = dict(H=12.5, w=1.75, b=2.7, ps=2.0, droop=.42)
def big(t, **k): d = dict(BIG); d.update(k); return flower(t=t, **d)
def s_tbky(t, T): sun(); H = 5.1+7.4*seg(t, .05, 1.0, back); u = (H-5.1)/7.4; big(t, H=H, w=.85+.9*u, b=.85+1.85*u, ps=1.35+.65*u); [kid(n, x, y, yw, t, 'idle', 'wide', 'o', head=(-.4, 0, 0)) for n, x, y, yw in (('finn', 4.6, -3, -2.4), ('baker', .2, -3.6, 2.6), ('poppy', 2.0, -4.2, pi))]; pass; S.cam_(t/T, (1.6, -14.5, 1.5), (1.9, 0, 4.6), (1.2, -18.5, 1.3), (1.9, 0, 7.0), lens=25, e=eout)
def s_birds(t, T):
    sun(); tx, tz = big(t); z0 = 1.1; f = .85; LX_ = PX+stemx(f)*1.75
    for i, (x, y, z, q) in enumerate(((tx-.05, PY-1.75, tz+2.45, .3), (tx+1.35, PY-1.6, tz+2.0, -.4), (tx-1.45, PY-1.6, tz+2.0, .4), (tx-.25, PY-1.35, tz-.05, .1))): h = abs(math.sin(t*6+i*1.3)); S.O(f'b{i}', (x, y+.35, z+.08+.12*h*(i % 2)), (0, .15*math.sin(t*4+i), q+.5*math.sin(t*2+i)), 1.7)
    S.cam_(t/T, (tx+1.0, -12.5, tz+1.6), (tx, -1.4, tz+1.0), (tx+.2, -10.6, tz+1.8), (tx, -1.4, tz+1.2), lens=32)
CR = [('x1', 0, 0), ('x2', -1.2, .4), ('x3', 1.25, .3), ('x4', -2.3, 1.2), ('x5', 2.4, 1.1), ('x6', -.6, 1.6), ('x8', .7, 1.5), ('x9', -1.8, 2.4), ('farmer', 1.8, 2.5), ('nurse', 0, 3.0), ('otto', 3.2, 2.4), ('teacher', -3.1, 2.8)]
def s_people(t, T): sun(); tx, tz = big(t); [kid(n, PX+x*1.05, -3.6-y*1.1, pi+x*.12, t+i, 'idle', 'wide' if i % 2 else 'open', 'o' if i % 2 else 'grin', head=(-.55, 0, 0), **(dict(rs=(2.6, .1)) if i % 3 == 0 else {})) for i, (n, x, y) in enumerate(CR)]; S.cam_(t/T, (PX+3.6, 3.4, 10.5), (PX+.2, -4.4, 1.2), (PX+2.6, 2.4, 6.4), (PX+.2, -4.8, 1.4), lens=28)
def s_thirsty(t, T): sun(); big(t); pop(t, m='grin', e='happy'); [(lambda a, i: hcup(i, a) if i < 8 else None)(kid(n, x, y, .1*-x, t+i, 'idle', 'closed' if t > .75+i*.05 else 'happy', 'worry' if t > .75+i*.05 else 'grin', rs=(1.1, -.15), re=1.35, head=(.0, 0, .12*math.sin(t*14+i) if t > .75 else 0)), 2+i) for i, (n, x, y) in enumerate((('x1', -.8, -3.4), ('x3', .55, -3.2), ('x5', -1.75, -2.4), ('x6', 1.6, -2.3), ('nurse', -.1, -2.0)))]; S.cam_(t/T, (.2, -8.0, 1.9), (-.1, -2.6, 1.75), (0, -7.0, 1.9), (-.1, -2.6, 1.75), lens=33)
def s_warn(t, T): sun(); big(t); w = math.sin(t*9); a = P('finn'); a.at(-.1, -4.0, .5*math.sin(t*1.6)).pose(ls=(2.0+.5*w, .55), rs=(2.0-.5*w, .55), le=.5, re=.5, head=(0, .3*math.sin(t*3), 0)); a.talk(t, True, 'worry', 'wide', .3, .06); [kid(n, x, y+t*.6, pi, t+i, 'walk') for i, (n, x, y) in enumerate((('x2', -1.7, -3.4), ('x4', 1.6, -3.2), ('x8', -1.0, -1.8), ('x9', 1.0, -1.6)))]; pop(t, m='grin'); S.cam_(t/T, (.3, -8.4, 1.8), (0, -4, 1.7), (.1, -7.6, 1.8), (0, -4, 1.72), lens=35)
def s_jar(t, T): sun(); big(t); S.O('jar', (.35, -2.2, 0), (0, 0, t*.1), 1.35); kid('poppy', -.75, -2.3, .55, t, 'idle', 'happy' if t > 1.2 else 'open', 'grin', ls=(1.5, .1), le=.3, rs=(.1, .1)); S.cam_(t/T, (.1, -6.0, 1.2), (-.05, -2.2, 1.0), (0, -5.0, 1.2), (-.05, -2.2, 1.0), lens=33)
def s_whole(t, T): sun(); big(t); S.O('jar', (.5, -1.8, 0), (0, 0, 0), 1.35); kid('poppy', -.4, -1.9, .1, t, 'idle', 'happy', 'grin'); [kid(n, x, y, math.atan2(-x, -(y+1.9))+0 if False else math.atan2(x*-1, (y+2.0)), t+i, 'idle', 'open', 'smile') for i, (n, x, y) in enumerate((('finn', -2.0, -2.4), ('lily', 2.2, -2.6), ('max', -2.6, -1.2), ('baker', -3.3, -2.6), ('post', 3.3, -2.2), ('teacher', -3.7, -1.0), ('nurse', 2.9, -.9), ('gramps', 3.9, -.8), ('twin1', -1.6, -.6), ('farmer', -4.6, -2.2), ('x1', 4.6, -2.0), ('kid3', 1.9, -1.0)))]; S.cam_(t/T, (1.0, -11.5, 4.4), (0, -1.8, 1.6), (.3, -8.6, 2.6), (0, -1.8, 1.5), lens=31)
def s_guess(t, T):
    sun(); a = kid('finn', -.6, -3.0, .2, t, 'idle', 'up', 'smile', head=(-.18, -.35, .1), rs=(1.75, -.28), re=2.0); b, c = since('A puppy'), since('A castle'); k = back(clamp((t if b < 0 else b if c < 0 else c)/.22)); C = (.55, -2.9, 3.35); S.O('bub', C, (0, 0, 0), .95)
    if b < 0: S.O('bike', (C[0], C[1]-.32, C[2]-.12), (0, 0, .25*math.sin(t*3)), max(.01, 1.05*k))
    elif c < 0: d = film2.D(); d.at(C[0], C[1]-.45, .5, C[2]-.55).sit(t, wag=1.5, open_=.25); d.root.scale = (.72*max(.01, k),)*3
    else: S.O('cas', (C[0], C[1]-.38, C[2]-.12), (0, 0, .2*math.sin(t*3)), max(.01, 1.0*k))
    if b < 0 or c >= 0: 
        d = S.actors.get('dog'); 
        if d: d.root.location = (0, 0, -80)
    S.cam_(t/T, (.1, -8.4, 2.4), (.05, -3, 2.55), (.1, -7.8, 2.4), (.05, -3, 2.6), lens=34)
def store(e=.12): sun(e); S.Lt('key', 160, Q((-2.5, -8.5, 5.2))); S.lights['key'].rotation_euler = (.95, 0, -TH-.3)
def s_into(t, T): store(); a = kid('poppy', *Q((.0, -6.6+t*1.25, 0))[:2], pi-TH, t, 'walk', speed=1.3); S.O('jar', tuple(Vector(both(a, 0))+Vector((0, 0, -.25))), (0, 0, 0), .62) if 0 else None; S.cam_(t/T, Q((.7, -11.5, 1.5)), Q((0, -3, 2.1)), Q((.3, -10.0, 1.3)), Q((0, -3, 2.0)), lens=31)
def sackcarry(a, yaw, back_=True, sc=.98, t=0): p = both(a, 0); f = Vector((math.sin(yaw), -math.cos(yaw), 0)); o = Vector((a.root.location.x, a.root.location.y, 0))+f*.62; S.O('sack', (o.x, o.y, a.root.location.z+.42+.02*math.sin(t*9)), (0, .04*math.sin(t*6), yaw+(pi if back_ else 0)), sc)
def s_came(t, T): store(); u = clamp(t/T); y = -3.6-1.9*u; x, yy, _ = Q((0, y, 0)); a = kid('poppy', x, yy, -TH, t, 'walk', 'open', 'grin', speed=1.3, stride=.35, ls=(.9, .12), rs=(.9, .12), le=.5, re=.5); sackcarry(a, -TH, True, .80, t); S.cam_(t/T, Q((.5, -9.6, 1.35)), Q((0, -3.6, 1.6)), Q((.3, -9.4, 1.35)), Q((0, -4.8, 1.3)), lens=33)
def end(t, e='open', m='grin', back_=True): sun(); big(t); a = kid('poppy', .1, -2.6, .1, t, 'idle', e, m, ls=(1.0, .15), rs=(1.0, .15), le=.6, re=.6, head=(-.08, 0, .05)); S.O('sack', (.16, -3.35, 0), (0, 0, .08+(pi if back_ else 0)), .78); return a
def s_so(t, T): a = end(t, 'happy' if t < .8 else 'open'); [kid(n, x, y, yw, t, 'idle', 'open', 'smile') for n, x, y, yw in (('baker', -2.0, -1.5, .4), ('teacher', 1.9, -1.3, -.4), ('gramps', -.9, -.6, .1), ('post', 1.0, -.5, -.1))]; S.cam_(t/T, (.4, -8.2, 1.8), (.1, -2.6, 1.55), (.2, -7.2, 1.7), (.1, -2.6, 1.5), lens=33)
def s_now(t, T): a = end(t); a.talk(t, said('I can finally') or said('buy the secret ingredient'), 'grin', 'wide' if t > 1.4 else 'open', .1, .05); S.cam_(t/T, (.3, -5.8, 1.55), (.12, -2.6, 1.45), (.2, -4.8, 1.5), (.12, -2.6, 1.52), lens=36)
def s_looked(t, T): sun(); big(t); a = kid('finn', -1.4, -3.2, .7, t, 'idle', 'open' if t < .5 else 'down', 'flat', head=(.25*seg(t, .3, .8), .15, 0)); S.cam_(t/T, (-.7, -6.6, 1.75), (-1.35, -3.2, 1.75), (-.8, -6.0, 1.75), (-1.35, -3.2, 1.72), lens=37)
def s_sugar(t, T):
    if t < 1.7: g = seg(t, .05, .45); end(t, 'happy', 'grin'); S.O('sack', (.16, -3.35, 0), (0, 0, .08+pi*(1-g)), .78); S.cam_(t/1.7, (.35, -6.2, .95), (.15, -3.3, .85), (.2, -5.1, .75), (.15, -3.4, .60), lens=36)
    else: q = t-1.7; sun(); big(t); a = kid('finn', -1.4, -3.2, .15, t, 'idle', 'wide', 'o' if q < .8 else 'worry', head=(0, .25*seg(q, .7, 1.1), 0), brow=0) if 0 else kid('finn', -1.4, -3.2, .15, t, 'idle', 'wide', 'o' if q < .8 else 'worry'); a.face('wide', 'o' if q < .8 else 'worry', .3, .08); S.cam_(q/(T-1.7), (-1.3, -5.9, 1.75), (-1.4, -3.2, 1.75), (-1.35, -4.9, 1.75), (-1.4, -3.2, 1.8), lens=37)
SH = [(0, s_hook), ('And nobody had', s_nobody), ('Her name was', s_name), ('And on the first', s_first), ('One coin a', s_coin), ('So I bought', s_bought), ('And I took a big', s_sip), ('And I forgot', s_forgot), ('It was SO salty', s_salty), ('And Poppy looked', s_eyes), ('And I said', s_wow), ("And I'm not", s_proud), ('I poured it', s_pour), ('Then the baker', s_baker), ('Flower pot#1', fp('baker', 3)), ('The mailman', fp('post', 4, .3)), ('The teacher', fp('teacher', 5, -.2)), ('My grandpa', s_gramps), ('But he puts', s_ice), ('And every day the', s_line), ('Because nobody', s_because), ('And every day that', s_more), ('And then it started', s_grow), ('It was taller', s_tpop), ('Then it was taller', s_tbak), ('Then it was taller#1', s_tbky), ('There were birds', s_birds), ('People came', s_people), ('And they all got', s_thirsty), ('And I tried', s_warn), ('And by the end', s_jar), ('And the whole town', s_whole), ('A bike', s_guess), ('And she walked', s_into), ('And she came back', s_came), ('And she was so', s_so), ('Now', s_now), ('And I looked', s_looked), ('It was sugar', s_sugar)]
def make(w, h):
    global S; load(7); S = Stage(w, h); build(S); return finish(S, 7, SH, 2.6)
