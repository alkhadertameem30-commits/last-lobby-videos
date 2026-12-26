"""The race: he stopped one step before the finish line."""
from lib4 import *
TX = 1200.; R = of(TX); S = None; ST = 34.
LANE = {'max': -.7, 'finn': .7, 'lily': 2.1, 'twin1': -2.1, 'twin2': -3.5, 'kid3': 3.5}
def sam():
    a = Actor('sam', hair='#e9c25a', style='side', top='#ef8a3c', legs='#3f6f8f', scale=.60, stripes='#ffffff'); m = plain('#c9d0d8', .25, .9); s_ = plain('#2b2b30', .6)
    for k in ('l', 'r'):
        B = Batch('br'); [B.box(m, (q*.275, 0, -.2), (.05, .1, .5), bevel=.015) for q in (-1, 1)]; [B.box(s_, (0, 0, z), (.55, .56, .07), bevel=.02) for z in (-.06, -.3)]; B.done(parent=a.J[k][3]); B = Batch('br2'); [B.box(m, (q*.275, 0, -.3), (.05, .1, .44), bevel=.015) for q in (-1, 1)]; B.box(s_, (0, 0, -.22), (.56, .57, .07), bevel=.02); [B.cyl(plain('#e9b93c', .3, .8), (q*.29, 0, -.5), .075, .06, (0, pi/2, 0), n=20) for q in (-1, 1)]; B.done(parent=a.J[k][2])
    return a
def track(st):
    B = Batch('track'); red = plain('#c4553a', .95, grain=.5); wh = plain('#f6f2ea', .7); B.box(grass(), (0, 10, -.08), (90, 90, .1), bevel=0); B.box(red, (0, 15, -.04), (8.8, 50, .1), bevel=0)
    for i in range(7): B.box(wh, (-4.2+1.4*i, 15, .012), (.07, 50, .012), bevel=0)
    for i in range(12):
        for j in range(3): B.box(plain('#1b1b20' if (i+j) % 2 else '#ffffff', .6), (-3.85+i*.7, -.35+j*.35, .02), (.7, .35, .012), bevel=0)
    B.box(wh, (0, ST, .02), (8.5, .16, .012), bevel=0)
    for y, t_, c in ((.0, 'FINISH', '#d8353f'), (ST, 'START', '#2f8f5a')):
        [B.cyl(plain('#f3f0e6', .4), (q*4.8, y, 2.3), .13, 4.6) for q in (-1, 1)]; B.box(plain(c, .5), (0, y, 4.35), (9.9, .22, 1.05), bevel=.05, seg=3)
    for q in (-1, 1):
        for r in range(3): B.box(planks('#b98a5c', .3, 'x'), (q*(7.4+r*1.0), 5.5, .35+r*.45), (1.0, 15, .12), bevel=.02); B.box(plain('#7f8891', .4, .6), (q*(7.4+r*1.0), 5.5, .15+r*.22), (.9, 14.8, .3+r*.44), bevel=0)
        for i in range(7): B.cyl(plain('#f3f0e6', .5), (q*5.6, -4+i*6.5, .45), .05, .9); 
        B.box(plain('#f3f0e6', .5), (q*5.6, 15, .85), (.06, 40, .08), bevel=.01)
    B.done(loc=(TX, 0, 0)); text('FINISH', .85, '#ffffff', R((0, -.14, 4.33)), extrude=.01); text('START', .85, '#ffffff', R((0, ST-.14, 4.33)), extrude=.01)
    for q in (-1, 1):
        for k in range(5): bunting(R((q*5.6, -2+k*4, 4.3)), R((q*5.6, 2+k*4, 4.3)), n=9)
        for k in range(6): B = Batch('po'); B.cyl(plain('#f3f0e6', .5), (0, 0, 2.15), .04, 4.3); B.done(loc=R((q*5.6, -2+k*4, 0)))
    for i in range(12): a = i/11; t = tree(seed=i+200, pine=i % 4 == 2); t.location = R((-26+52*a, 42+3*math.sin(i*2.1), 0)); t.scale = (1.7,)*3
    for i in range(10): q = 1 if i % 2 else -1; t = tree(seed=i+230, pine=i % 3 == 2); t.location = R((q*(13+(i % 3)*2), -2+i*4.2, 0)); t.scale = (1.4,)*3
    for i in range(11): t = tree(seed=i+260, pine=i % 3 == 1); t.location = R((-25+5*i, -24-2*(i % 3), 0)); t.scale = (1.7,)*3
    for i, x in enumerate((-15, -5, 6, 16)): h = house(f'tb{i}', 6, 5.2, ('#f3d9a8', '#dfe6d6', '#efe3c8', '#e6cfc0')[i], ('#94503a', '#a8553d', '#6d5a78', '#7f4a3a')[i], '#5a8a4f', '#7a3b26', seed=i+70); h.location = R((x, -30, 0)); h.rotation_euler = (0, 0, pi); h.scale = (1.5,)*3
    for i, x in enumerate((-17, -9.5, 9.5, 17)): h = house(f'th{i}', 6, 5.2, ('#efe3c8', '#f3d9a8', '#e6cfc0', '#dfe6d6')[i], ('#a8553d', '#7f4a3a', '#5f6f7f', '#94503a')[i], '#3f6f8f', '#7a3b26', seed=i+50); h.location = R((x, 48, 0)); h.scale = (1.5,)*3
    B = Batch('podium'); [B.box(plain(c, .5), (x, 0, h/2), (1.5, 1.3, h), bevel=.04, seg=3) for x, h, c in ((0, 1.1, '#ffd23c'), (-1.5, .7, '#d5dbe2'), (1.5, .45, '#cf8a4a'))]; st.props['podium'] = o = B.done(); [text(s_, .5, '#ffffff', (x, -.67, z), parent=o, extrude=.005) for s_, x, z in (('1', 0, .62), ('2', -1.5, .38), ('3', 1.5, .23))]
def build(st):
    st.make = maker({'sam': sam}); worlds(st); B = Batch('ground'); B.box(cobble(), (0, 0, -.05), (90, 90, .1), bevel=0); B.done(); ring(st, False, skip=(5, 6, 4.5, 5.5), special={9: (None, 'BAKERY'), 1: (None, 'SCHOOL'), 0: (None, 'POST')}); w = well(False); w.location = (0, 1.4, 0)
    hall(st); track(st); lights(st); p = st.props; st.dog = Dog(); st.actors['dog'] = st.dog
    for i in range(6): p[f'med{i}'] = medal()
    p['bag'] = bag(); p['bed'] = bed(); p['pil'] = pillow(); p['bla'] = blanket(); B = Batch('bw'); B.box(plaster('#8fb0d0'), (0, 2.1, 2.5), (10, .1, 7), bevel=0); B.box(planks('#a5764a', .3, 'y'), (0, -1, -.05), (10, 8, .1), bevel=0); window(B, 1.9, 2.02, 2.6, 1.3, 1.4, frame='#ffffff', glass=glow('moonw', '#4f6fb8', 1.2)); B.box(wood('#8a5a35'), (-1.75, 1.3, .45), (.8, .7, .9), bevel=.03); B.lathe(plain('#e8604f', .4), [(.05, .5), (.3, .1), (.28, .1), (.04, .48)], (-1.75, 1.3, 1.1)); B.done(loc=(TX+300, 0, 0))
    B = Batch('tape'); B.box(plain('#ffffff', .6), (0, 0, 0), (5.6, .03, .16), bevel=0); p['tape'] = B.done(); B = Batch('tapeh'); [B.box(plain('#ffffff', .6), (0, 0, 0), (2.4, .03, .16), bevel=0)]; p['tape1'] = B.done(); B = Batch('tapeh2'); B.box(plain('#ffffff', .6), (0, 0, 0), (2.4, .03, .16), bevel=0); p['tape2'] = B.done()
    for i in range(8): B = Batch('du'); m = plain('#e8cdb0', .95); [B.ball(m, (math.cos(k*2.1)*.12, math.sin(k*2.1)*.1, .05*k), .14-.02*k, sub=2) for k in range(4)]; p[f'du{i}'] = B.done()
    B = Batch('door'); B.box(planks('#4f8fb0', .25, 'x'), (0, 0, 1.4), (1.5, .12, 2.8), bevel=.03); B.ball(plain('#d9b65a', .3, .9), (.55, -.1, 1.3), .07, sub=2); B.box(plain('#ffffff', .5), (0, -.08, 2.1), (1.15, .03, .34), bevel=.02); p['bdoor'] = o = B.done(); text('BATHROOM', .17, '#2f5fa8', (0, -.105, 2.1), parent=o, extrude=.002); B = Batch('wh'); B.cyl(plain('#e9b93c', .3, .8), (0, 0, 0), .07, .08, (0, pi/2, 0)); B.box(plain('#e9b93c', .3, .8), (0, -.07, .03), (.07, .14, .05), bevel=.01); p['whis'] = B.done()
def sun(e=.06): S.mood('day', 4.6, (1, .93, .8), (.9, 0, .5), .85, (.75, .86, 1), exp=e, win=.25, lamp=.3)
STAND = ['baker', 'otto', 'x1', 'teacher', 'post', 'x3', 'nurse', 'farmer', 'x5', 'x6', 'x8', 'x9']
def stands(t, mood='cheer', side=0, near=2.5):
    for i, n in enumerate(STAND):
        q = -1 if i % 2 else 1
        if side and q != side: continue
        r = (i//2) % 3; y = near+(i//2)*1.35; a = kid(n, TX+q*(7.35+r*1.0), y, q*-(pi/2-.35), t+i, 'cheer' if mode_ok(mood) else 'idle', None if mode_ok(mood) else ('wide' if i % 2 else 'open'), None if mode_ok(mood) else ('o' if i % 3 else 'worry'), z=.42+r*.45)
def mode_ok(m): return m == 'cheer'
def runner(n, y, t, sp=2.6, x=None, **k): return kid(n, TX+(LANE[n] if x is None else x), y, 0, t+len(n)*.13, 'run', speed=sp, **k)
def dust(t, x, y, k=1.):
    for i in range(8): u = clamp(t*1.6-i*.04); a = i*.8; S.O(f'du{i}', R((x+math.cos(a)*(.3+.9*u), y-.3-.9*u+math.sin(a)*.3, .12+.35*u)), (0, 0, a), max(.001, k*math.sin(pi*u)*.75))
def brake(a, y, u, t):
    """skid to a stop"""
    a.pose(ll=.55*(1-u), rl=-.1*(1-u), lk=.25*(1-u), rk=.5*(1-u), lean=-.28*(1-u), ls=(1.2*(1-u)+.05, .5*(1-u)+.05), rs=(1.2*(1-u)+.05, .5*(1-u)+.05), le=.3, re=.3, hip=-.08*(1-u), head=(.2*(1-u), 0, 0))
def s_hook(t, T):
    sun(); stands(t); c = since('And he stopped'); a = P('max')
    if c < 0: a = runner('max', 1.25-c*5.2, t, 3.0, e='open', m='grin', head=(-.05, 0, 0))
    else: a.at(TX-.7, 1.25, 0); brake(a, 1.25, seg(c, .15, .6), t); a.face('open', 'flat', 0, .02); dust(c, -.7, 1.25)
    for n, y in (('finn', 9), ('lily', 11.5), ('twin1', 11), ('kid3', 13)): runner(n, y+max(0, -c)*4-max(0, c)*2.5, t, e='open', m='talk')
    S.cam_(t/T, R((.5, -4.9, 1.15)), R((-.5, 2.2, 1.75)), R((.2, -3.9, 1.3)), R((-.62, 1.6, 1.7)), lens=33, shake=.03*(c < .3))
def s_line(t, T): sun(); a = P('max'); a.at(TX-.7, .92, 0).idle(t, amp=.2); S.cam_(t/T, R((.7, -2.3, .5)), R((-.5, .5, .28)), R((.2, -2.0, .42)), R((-.6, .6, .3)), lens=36)
def s_why(t, T): sun(); stands(t, 'conf', 1, 3.0); S.cam_(t/T, R((2.2, 3.2, 2.1)), R((8.2, 5.6, 2.0)), R((2.9, 3.4, 2.15)), R((8.2, 5.8, 2.05)), lens=33)
def s_fast(t, T): sun(); y = 16-t*7.5; runner('max', y, t, 3.4, e='open', m='grin'); dust((t*1.5) % 1, -.7, y+1.6, .8); S.cam_(t/T, R((-4.6, y-3.2, 1.0)), R((-.7, y+.2, 1.35)), R((-4.4, y-3.4, 1.0)), R((-.7, y, 1.35)), lens=32, shake=.05)
def s_wins(t, T):
    sun(); S.O('podium', R((0, -7, 0))); a = kid('max', TX, -7, 0, t, 'cheer', z=1.1); [wear(f'med{i}', a, (0, -.33-.03*i, .55-.13*i), 1.1) for i in range(3)]; kid('lily', TX-1.5, -7, .1, t, 'idle', 'open', 'smile', z=.7); kid('finn', TX+1.5, -7, -.1, t, 'idle', 'stern', 'flat', z=.45, ls=(1.05, -.3), rs=(1.05, -.3), le=1.5, re=1.5); stands(t, 'cheer', 0, -5.5); S.cam_(t/T, R((.2, -12.6, 1.5)), R((0, -7, 2.3)), R((.1, -11.8, 1.6)), R((0, -7, 2.4)), lens=32)
def s_dog(t, T):
    sun(); d = film2.D(); d.at(TX, -7.5, .1).sit(t, head=(-.05, .15*math.sin(t*2), .1), wag=1.4, open_=.25); upd(); m = d.neck.matrix_world
    for i in range(4): p = m @ Vector(((-.17, .17, -.06, .08)[i], -.50-.03*i, -.40-.03*i)); S.O(f'med{i}', tuple(p), (.1, (i-1.5)*.1, .1), .62)
    S.cam_(t/T, R((.4, -10.7, 1.15)), R((0, -7.8, 1.05)), R((.2, -10.1, 1.1)), R((0, -7.8, 1.0)), lens=40)
def s_train(t, T): S.mood('morn', 4.4, (1, .84, .62), (1.15, 0, .7), .8, (.8, .86, 1), exp=.2, win=.6, lamp=1.); y = -1.5-t*3.2; kid('finn', .3, y, .1, t, 'run', 'stern', 'flat', speed=2.3); S.cam_(t/T, (.9, y-4.7, 1.2), (.2, y, 1.3), (.7, y-4.4, 1.2), (.2, y, 1.32), lens=34, shake=.03)
def s_toschool(t, T): y = 14-t*4.5; inhall(y); a = kid('finn', LX, y, 0, t, 'run', 'open', 'talk', speed=2.8); onback(a, 0); kid('teacher', LX-1.4, y+2.2, 1.0, t, 'idle', 'wide', 'o'); S.cam_(t/T, L((.4, y-4.6, .9)), L((0, y, 1.4)), L((.3, y-4.3, .9)), L((0, y, 1.4)), lens=32, shake=.03)
def s_bath(t, T): inhall(4); S.O('bdoor', L((1.95, 6.2, 0)), (0, 0, -1.2)); y = 2.4+t*2.4; a = P('finn'); a.at(LX+lerp(-.9, .6, t/T), y, pi+.55).walk(t, 4.2, stride=.35, lean=.12, ls=(.75, -.42), rs=(.75, -.42), le=.9, re=.9); S.cam_(t/T, L((-.6, -2.6, 1.6)), L((.6, 5, 1.45)), L((-.5, -1.4, 1.6)), L((.8, 5, 1.45)), lens=33)
def s_sleep(t, T):
    X = TX+300; S.mood('night', .7, (.6, .7, 1), (.7, 0, .4), .3, (.5, .6, 1), exp=.5); S.Lt('hang', 45, (X-1.75, 1.1, 1.5)); S.Lt('key', 60, (X+1.5, -3.5, 4)); S.lights['key'].rotation_euler = (.75, 0, .35); S.lights['key'].data.color = (.6, .72, 1); S.O('bed', (X, 0, 0)); S.O('pil', (X, 1.2, .93)); a = P('finn'); a.at(X, .55+.0, 0, 1.06); w = math.sin(t*17); a.root.rotation_euler = (-pi/2, 0, 0); a.root.location = (X, -1.35, 1.12+.03*abs(w)); a.pose(ll=.6*w, rl=-.6*w, lk=.5+.5*w, rk=.5-.5*w, ls=(-.5*w+.3, .1), rs=(.5*w+.3, .1), le=1.2, re=1.2, head=(0, 0, .06*w)); a.face('closed', 'smile'); S.cam_(t/T, (X+1.5, -3.4, 3.3), (X, .2, 1.0), (X+1.1, -3.0, 3.2), (X, .2, 1.0), lens=34)
def lineup(t, mode='ready', skip=()):
    for n in LANE:
        if n in skip: continue
        a = P(n); a.at(TX+LANE[n], ST+.75, 0)
        if mode == 'ready': a.pose(ll=.5, rl=-.35, lk=.6, rk=.35, lean=.32, ls=(-.5, .1), rs=(.9, .05), le=1.2, re=1.2, hip=-.12, head=(-.28, 0, 0)); a.face('stern' if n in ('finn', 'max') else 'open', 'flat' if n == 'finn' else 'smile', -.1)
    a = P('sam')
    if 'sam' not in skip: a.at(TX+4.0-.0, ST+1.6, 0).pose(lean=.15, ll=.2, rl=-.1, ls=(.6, .1), rs=(-.3, .1), le=1.1, re=1.1); a.face('open', 'grin')
def s_whistle(t, T):
    sun(); g = since('and we go'); 
    if g < 0: lineup(t); b = kid('teacher', TX+1.4, ST-3.2, pi+.35, t, 'idle', rs=(1.75, -.35), re=1.2, ls=(2.6, .2), le=.1); S.O('whis', tuple(headpt(b, 0, -.5, .22)), (0, 0, pi+.35), 1.6); S.cam_(t/T, R((-1.3, ST-6.4, 1.6)), R((.1, ST+.7, 1.45)), R((-1.0, ST-5.8, 1.55)), R((.1, ST+.7, 1.45)), lens=31)
    else:
        for n in LANE: runner(n, ST+.75-g*(5.2 if n == 'max' else 3.6+.3*math.sin(len(n)*3)), t, 3., e='open', m='talk')
        dust(g, 0, ST-.5, 1.4); S.cam_(clamp(g), R((-1.0, ST-6.0-g*2, 1.0)), R((0, ST-g*3.6, 1.35)), R((-.8, ST-7.5-g*2, .9)), R((0, ST-g*3.6, 1.35)), lens=30, shake=.05)
def s_fly(t, T): sun(); y = 25-t*4.4; runner('finn', y, t, 3., x=.7, e='happy', m='grin', ls=(1.2+.3*math.sin(t*9), 1.1), rs=(1.2-.3*math.sin(t*9), 1.1), le=.2, re=.2); runner('lily', y+2.4, t); runner('kid3', y+3.0, t); runner('twin1', y+2.0, t); S.cam_(t/T, R((.2, y-4.0, .75)), R((.6, y, 1.45)), R((.4, y-3.7, .8)), R((.65, y, 1.45)), lens=33, shake=.05)
def s_dot(t, T): sun(); y = 22-t*3.4; d = lerp(8, 13.5, t/T); a = P('finn'); a.at(TX+.7, y, 0).walk(t, 2.8, run=True, head=(0, 0, 0)); runner('max', y-d, t, 3.2); stands(t); S.cam_(t/T, R((1.9, y+3.9, 2.35)), R((-.1, y-6, 1.1)), R((1.8, y+3.6, 2.3)), R((-.2, y-6, 1.05)), lens=32, shake=.03)
def s_there(t, T): sun(); y = 9.5-t*3.6; runner('max', y, t, 3.2, e='open', m='grin'); stands(t); S.O('tape', R((0, -.55, .95))); S.cam_(t/T, R((-2.4, y+4.4, 1.9)), R((-.3, y-3.5, 1.7)), R((-2.0, y+4.0, 1.9)), R((-.3, y-3.5, 1.75)), lens=31, shake=.04)
def s_stops(t, T):
    sun(); stands(t); c = since('he stops'); a = P('max'); S.O('tape', R((0, -.55, .95)))
    if c < 0: runner('max', 1.15-c*3.2, t, 3., e='open', m='grin')
    else: a.at(TX-.7, 1.15, 0); brake(a, 1.15, seg(c, .2, .65), t); a.face('open', 'flat', .05, .02); dust(c, -.7, 1.15)
    S.cam_(t/T, R((-2.6, -3.0, .8)), R((-.7, 1.3, 1.35)), R((-2.3, -2.5, .85)), R((-.7, 1.2, 1.4)), lens=33, shake=.04*(c < .3))
def s_scream(t, T): sun(); stands(t, 'cheer', -1 if 1 else 1, 1.5); [G.S.actors[n].face('happy' if i % 2 else 'open', 'talk') for i, n in enumerate(STAND) if n in G.S.actors]; S.cam_(t/T, R((-2.4, 2.6, 2.4)), R((-8.3, 4.6, 2.2)), R((-3.0, 2.8, 2.4)), R((-8.3, 4.8, 2.25)), lens=32, shake=.04)
def s_turn(t, T): sun(); stands(t, 'cheer', 0, -5); a = P('max'); g = seg(t, .25, .95); a.at(TX-.7, 1.1, pi*g).idle(t, amp=.4, head=(0, .3*(1-g)*seg(t, .1, .3), 0)); a.face('open', 'smile' if g > .9 else 'flat', 0, .02); S.cam_(t/T, R((-1.4, 5.3, 1.85)), R((-.7, 1.1, 1.72)), R((-1.1, 4.5, 1.9)), R((-.7, 1.1, 1.78)), lens=37)
def s_past(t, T):
    sun(); u = ease(t/T); y = lerp(0, 25.5, u); fy = 12.; runner('finn', fy-t*.8, t, 2.4, e='open', m='talk'); [runner(n, yy-t*.8, t, 2.4, e='open', m='talk') for n, yy in (('lily', 15), ('twin1', 16.2), ('twin2', 18.2), ('kid3', 17.4))]; a = P('sam'); a.at(TX+.1, ST-1.2-t*.25, 0).walk(t, 1.3, stride=.35, ls=(.8, .2), rs=(.8, .2), le=.9, re=.9); a.face('open', 'grin'); S.cam_(u, R((-.9, y-1.5, 2.1)), R((0, y+8, 1.5)), R((-.4, 23.0, 1.7)), R((.1, ST-1, 1.1)), lens=30, e=lambda x: 1) if 0 else S.cam_(0, R((lerp(-1.6, -.2, u), y, lerp(2.3, 1.35, u))), R((lerp(.2, .1, u), y+9, lerp(1.4, 1.0, u))), lens=31)
def s_sam(t, T): sun(); y = ST-1.6-t*.45; a = kid('sam', TX+.1, y, 0, t, 'walk', 'open', 'grin', speed=1.45, stride=.4, ls=(.9+.3*math.sin(t*9), .3), rs=(.9-.3*math.sin(t*9), .3), le=.8, re=.8, roll=.07*math.sin(t*9)); S.cam_(t/T, R((.5, y-3.7, 1.1)), R((.1, y, 1.05)), R((.3, y-3.2, 1.1)), R((.1, y, 1.08)), lens=38)
def s_legs(t, T): sun(); y = ST-2.4-t*.45; kid('sam', TX+.1, y, 0, t, 'walk', speed=1.45, stride=.4); S.cam_(t/T, R((1.5, y-1.9, .55)), R((.1, y, .38)), R((1.3, y-1.9, .5)), R((.1, y, .38)), lens=36)
def s_sitwatch(t, T): sun(.05); b = 0; kid('sam', TX+7.35, 4.5, -pi/2+.45, t, 'sit', 'sad', 'flat', z=.32, head=(.2, 0, 0)); a = G.S.actors['sam']; a.face('sad', 'flat', .28); kid('nurse', TX+7.5, 5.9, -pi/2+.1, t, 'idle', 'open', 'flat', z=.42, rs=(1.2, -.3), re=.4, head=(.3, -.6, 0)); kid('otto', TX+7.5, 3.0, -pi/2+.7, t, 'idle', 'open', 'worry', z=.42, head=(.3, .7, 0)); S.cam_(t/T, R((3.6, 3.0, 1.75)), R((7.4, 4.5, 1.6)), R((4.1, 3.2, 1.7)), R((7.4, 4.5, 1.55)), lens=35)
def s_ten(t, T): sun(); y = ST-3.3-t*.6; kid('sam', TX+.1, y, 0, t, 'walk', 'open', 'grin' if t > 1.3 else 'flat', speed=1.6, stride=.42, ls=(.9+.4*math.sin(t*10), .25), rs=(.9-.4*math.sin(t*10), .25), le=.9, re=.9, roll=.08*math.sin(t*10)); S.cam_(t/T, R((-4.4, y-3.4, .85)), R((.1, y+.4, 1.25)), R((-3.6, y-3.4, .85)), R((.1, y+.2, 1.2)), lens=33)
def s_yell(t, T): sun(); stands(t, 'conf', 0, -5); a = P('max'); a.at(TX-.7, 1.1, pi).idle(t, amp=.5, ls=(2.1, -.35), rs=(2.1, -.35), le=1.6, re=1.6, head=(-.12, 0, .04*math.sin(t*8))) if since("I'm not going") < 0 else a.at(TX-.7, 1.1, pi).idle(t, amp=.5, rs=(2.5, .3), re=.25+.3*math.sin(t*9), ls=(.1, .1)); a.talk(t, said("Take your time buddy I'm not going anywhere"), 'grin', 'open' if t % 1.8 < 1.5 else 'happy', -.05, .04); S.cam_(t/T, R((-1.3, 5.0, 1.7)), R((-.7, 1.1, 1.72)), R((-1.0, 4.2, 1.75)), R((-.7, 1.1, 1.78)), lens=37)
def s_right(t, T): sun(); y = lerp(5.2, 2.6, clamp(t/1.6)); stands(t); runner('finn', y, t, 2.7, e='wide', m='grin'); a = P('max'); a.at(TX-.7, 1.1, pi).idle(t); S.O('tape', R((0, -.55, .95))); S.cam_(t/T, R((2.4, y+3.9, 1.95)), R((.2, 0, 1.6)), R((2.0, y+3.5, 1.9)), R((.2, 0, 1.6)), lens=31)
def s_first(t, T): sun(); S.O('med0', R((.05, -4.2, 1.72+.03*math.sin(t*3))), (0, 0, .5*math.sin(t*2)), 2.2); a = kid('finn', TX+.6, 1.9, 0, t, 'idle', 'wide', 'grin', ls=(1.3, -.1), rs=(1.3, -.1), le=.4, re=.4); S.cam_(t/T, R((-.3, -7.2, 1.7)), R((.2, 0, 1.65)), R((-.2, -6.8, 1.7)), R((.2, 0, 1.65)), lens=40)
def s_me(t, T): sun(); g = since('stopped too'); a = P('finn'); y = 1.9; a.at(TX+.7, y, 0); (a.walk(t, 1.4) if g < 0 else a.idle(t, amp=.4, head=(.05, lerp(0, 1.1, seg(g, .35, .8)), 0))); a.face('open', 'flat' if g < .7 else 'smile', .1, .03); m = P('max'); m.at(TX-.7, 1.4, pi).idle(t, head=(0, .5, 0)); S.cam_(t/T, R((.9, -2.4, 1.75)), R((.5, 1.9, 1.68)), R((.8, -1.7, 1.75)), R((.5, 1.9, 1.7)), lens=36)
def stopper(n, x):
    def g(t, T): sun(); a = P(n); u = seg(t, .1, .5); a.at(TX+x, lerp(3.6, 2.2, eout(t/.45)), 0); brake(a, 0, u, t); a.face('open', 'smile' if t > .5 else 'o', .05, .03); dust(t, x, 2.0, .7); S.cam_(t/T, R((x-.6, -1.9, 1.35)), R((x, 2.3, 1.45)), R((x-.4, -1.6, 1.35)), R((x, 2.3, 1.48)), lens=36)
    return g
def s_twins(t, T):
    sun()
    for n, x, d in (('twin1', -2.4, 0), ('twin2', -1.2, .12)): a = P(n); q = max(0, t-d); a.at(TX+x, lerp(3.4, 2.2, eout(q/.45)), 0); brake(a, 0, seg(q, .1, .5), t); a.face('open', 'smile' if q > .5 else 'o', .05, .03)
    dust(t, -1.8, 2.0, .7); S.cam_(t/T, R((-2.2, -1.9, 1.3)), R((-1.8, 2.3, 1.35)), R((-2.0, -1.6, 1.3)), R((-1.8, 2.3, 1.38)), lens=35)
def row(t, face=pi, y=1.5, cheer=False, look=0., e='open', m='smile'):
    for n in LANE: kid(n, TX+LANE[n], y+.25*(len(n) % 3), face, t, 'cheer' if cheer else 'idle', None if cheer else e, None if cheer else m)
def s_all(t, T): sun(); row(t); stands(t, 'conf'); a = P('sam'); a.at(TX+.1, 20-t*.6, 0).walk(t, 1.6, stride=.42); a.face('open', 'grin'); S.cam_(t/T, R((-3.5, -5.5, 5.6)), R((0, 5, .8)), R((-1.8, -6.2, 6.2)), R((0, 5, .8)), lens=30)
def s_waited(t, T): sun(); row(t); a = P('sam'); a.at(TX+.0, 17-t*.6, 0).walk(t, 1.6, stride=.42); a.face('open', 'grin'); S.cam_(t/T, R((.0, -3.4, 1.55)), R((0, 6, 1.35)), R((0, -2.8, 1.5)), R((0, 6, 1.3)), lens=34)
def sway(t): return dict(speed=1.8, stride=.46, ls=(1.0+.4*math.sin(t*11), .3), rs=(1.0-.4*math.sin(t*11), .3), le=.8, re=.8, roll=.09*math.sin(t*11))
def s_coming(t, T): sun(); y = 14-t*1.1; kid('sam', TX, y, 0, t, 'walk', 'open', 'grin', **sway(t)); S.cam_(t/T, R((.35, y-3.6, .7)), R((0, y, 1.05)), R((.2, y-3.2, .75)), R((0, y, 1.08)), lens=35, shake=.02)
def fall(a, u, up):
    k = u*(1-up); a.root.rotation_euler = (1.25*k, 0, a.root.rotation_euler[2]); a.root.location.z = .22*k
    if k > .05: a.pose(ls=(2.3*k, .3), rs=(2.3*k, .3), le=.3, re=.3, ll=-.1, rl=.2*k, rk=.4*k, head=(-.7*k, 0, 0))
def s_fell(t, T):
    sun(); f1, u1, f2, u2 = cue('He fell down'), cue('He got up'), cue('He fell down again'), cue('He got up again'); g = S.gt; y = 11.5-t*.5; a = kid('sam', TX, y, .15, t, 'walk', **sway(t)); k = seg(g, f1+.1, f1+.4, ein)*(1-seg(g, u1, u1+.45))+seg(g, f2+.1, f2+.4, ein)*(1-seg(g, u2, u2+.45))
    if k > .02: fall(a, k, 0)
    a.face(('closed' if k > .5 else 'stern') if k > .1 else 'open', 'worry' if k > .3 else 'grin', -.1 if k > .1 else 0); S.cam_(t/T, R((-2.1, y-3.9, .8)), R((0, y-.4, .8)), R((-1.8, y-3.8, .85)), R((0, y-.4, .85)), lens=33)
def s_cry(t, T):
    sun(); stands(t, 'cheer', 0, 3); c = 0 if since('and Lily was crying') < 0 else (1 if since('and I was yelling') < 0 else 2); n = ('max', 'lily', 'finn')[c]; a = P(n); a.at(TX, 1.0, pi); w = math.sin(t*15)
    if c == 0: a.pose(ls=(2.4+.2*w, .3), rs=(2.4-.2*w, .3), le=.3, re=.3, head=(-.1, 0, .05*w)); a.face('open', 'talk' if int(t*9) % 2 else 'grin', -.1, .05)
    if c == 1: a.pose(ls=(1.5, -.4), rs=(1.5, -.4), le=1.5, re=1.5, head=(.05, 0, .04*w)); a.face('closed', 'worry', .3)
    if c == 2: a.pose(ls=(2.3+.2*w, .35), rs=(2.3-.2*w, .35), le=.4, re=.4, head=(-.15, 0, .05*w)); a.face('closed' if int(t*2) % 2 else 'sad', 'talk', .3, .03)
    if c:
        for i in range(6): u = (t*1.5+i/6.) % 1.; q = -1 if i % 2 else 1; S.O(f'du{i}', (0, 0, -80)); p = headpt(a, q*(.3+.35*u), -.42, .35+.35*u-1.0*u*u); S.O(f'tr{i}', tuple(p), (0, 0, 0), 1.0)
    S.cam_(t/T, R((.4, 4.7, 1.6)), R((0, 1.0, 1.62)), R((.3, 4.3, 1.6)), R((0, 1.0, 1.65)), lens=38, shake=.03)
def aisle(t, y0=1.0):
    for i, n in enumerate(LANE): q = -1 if i % 2 else 1; kid(n, TX+q*(1.35+.12*(i//2)), y0+.2+(i//2)*1.3, q*-(pi/2-.5), t+i, 'cheer')
def s_five(t, T):
    sun(); a = ('Five more steps', 'Three', 'One'); g = S.gt; u = (g-cue(a[0]))/(cue('And Sam crossed')-cue(a[0])); y = lerp(4.6, .5, clamp(u)); aisle(t, .6); stands(t); S.O('tape', R((0, -.55, .9))); kid('sam', TX, y, 0, t, 'walk', 'stern' if u < .7 else 'wide', 'grin', **sway(t)); S.cam_(t/T, R((.3, -4.6, .95)), R((0, 2.6, 1.15)), R((.1, -3.6, .95)), R((0, 1.0, 1.1)), lens=33, shake=.03)
def s_cross(t, T):
    sun(.25); aisle(t, .8); stands(t); y = lerp(.1, -1.6, eout(t/.9)); a = P('sam'); a.at(TX, y, 0); (a.walk(t, 1.8, stride=.46, ls=(2.6, .4), rs=(2.6, .4), le=.2, re=.2) if t < .9 else a.pose(ls=(2.7, .35), rs=(2.7, .35), le=.15, re=.15, head=(-.2, 0, 0))); a.face('happy', 'grin'); u = clamp(t/1.1); [S.O(f'tape{i+1}', R((q*(1.35+.5*u), y-.35-.2*u, .92-.75*u*u)), (0, q*(.25+.6*u), q*.7*u)) for i, q in enumerate((-1, 1))]; S.cam_(t/T, R((.5, -5.2, .8)), R((0, -.6, 1.25)), R((.2, -6.4, 1.1)), R((0, -.8, 1.35)), lens=33, e=eout)
def s_medal(t, T):
    sun(); k = seg(t, .2, 1.1); m = P('max'); s_ = P('sam'); s_.at(TX+.45, -2.2, -1.0).idle(t, amp=.4, head=(-.25, 0, 0)); s_.face('open' if t < 1.3 else 'happy', 'grin', 0, .04); m.at(TX-.75, -2.1, 1.15).pose(ll=1.4, rl=.1, lk=1.5, rk=1.4, hip=-.48, ls=(1.6-.2*k, -.1), rs=(1.6-.2*k, -.1), le=.3, re=.3, head=(0, .1, 0)); m.face('open' if t < 1.4 else 'happy', 'smile', 0, .03)
    if k < 1: p = both(m, .1); q = s_.torso.matrix_world @ Vector((0, -.33, .5)); S.O('med0', tuple(Vector((p.x, p.y, p.z)).lerp(q, ease(k))), (0, 0, -1.0), .62)
    else: wear('med0', s_, sc=1.1)
    row(t, 0, .9, True); S.cam_(t/T, R((-.1, -6.2, 1.25)), R((-.1, -2.0, 1.2)), R((-.1, -5.5, 1.25)), R((-.1, -2.0, 1.2)), lens=36)
def s_looked(t, T): sun(); g = seg(t, .2, .8); a = P('sam'); a.at(TX+.1, -2.3, pi*g).idle(t, amp=.4, ls=(.1, .15), rs=(.1, .15)); wear('med0', a, sc=1.1); row(t, 0, 1.3, False, m='smile'); stands(t, 'conf'); S.cam_(t/T, R((1.3, -5.8, 1.55)), R((0, .6, 1.4)), R((1.1, -5.3, 1.5)), R((0, .6, 1.4)), lens=33)
def s_slow(t, T):
    sun(); c = since('guys are so slow'); e_ = G.W[-1][2]-cue('Wow') 
    if t < e_+.12: a = P('sam'); a.at(TX, -2.2, pi).idle(t, amp=.6, ls=(1.0, -.3), rs=(1.0, -.3), le=1.45, re=1.45, head=(.02, 0, .12*math.sin(t*3))); a.talk(t, said('Wow') or said('You guys are so slow'), 'smile', 'stern' if c < 0 else 'open', -.12, .04); wear('med0', a, (0, -.33, .40), 1.1); S.cam_(t/T, R((.15, 1.0, 1.15)), R((0, -2.2, 1.18)), R((.1, .5, 1.2)), R((0, -2.2, 1.24)), lens=38)
    else:
        q = t-e_-.12; w = math.sin(t*17)
        for i, n in enumerate(LANE): a = P(n); a.at(TX+LANE[n]*.8, 1.0+.2*(i % 3), 0, .06*abs(w)); a.pose(head=(-.2+.1*w, 0, .08*w), ls=(1.0, -.25), rs=(1.0, -.25), le=1.2, re=1.2, lean=-.08+.1*w); a.face('happy', 'grin')
        a = P('sam'); a.at(TX, -1.6, 0).pose(ls=(2.6, .35), rs=(2.6, .35), le=.2, re=.2, head=(-.15, 0, .05*w)); a.face('happy', 'grin'); wear('med0', a, sc=1.1); stands(t); S.cam_(q/1.9, R((0, -5.4, 1.35)), R((0, 0, 1.35)), R((0, -7.2, 1.9)), R((0, 0, 1.5)), lens=33, e=eout)
SH = [(0, s_hook), ('Right before', s_line), ('And nobody knew', s_why), ('See Max is', s_fast), ('He wins every', s_wins), ('He has so many', s_dog), ('So this year', s_train), ('I ran to school', s_toschool), ('I ran to the', s_bath), ('I even ran', s_sleep), ('And the whistle', s_whistle), ("And I'm flying", s_fly), ('And Max is already', s_dot), ('And the finish line', s_there), ('And then', s_stops), ('The whole crowd', s_scream), ('And Max just turns', s_turn), ('Past me', s_past), ('And there was Sam', s_sam), ('Sam has braces', s_legs), ('And everybody told', s_sitwatch), ('He had only', s_ten), ('And Max yelled', s_yell), ('And now I was', s_right), ('My first medal', s_first), ('And I stopped too', s_me), ('Then Lily stopped', stopper('lily', 1.2)), ('Then the twins', s_twins), ('One by one', s_all), ('And we waited', s_waited), ('And Sam kept', s_coming), ('He fell down', s_fell), ('And Max was yelling', s_cry), ('Five more steps', s_five), ('And Sam crossed', s_cross), ('And Max put', s_medal), ('And Sam turned', s_looked), ('And he said', s_slow)]
def make(w, h):
    global S; load(4); S = Stage(w, h); build(S)
    for i in range(6): B = Batch('tr'); B.ball(plain('#7fd0f2', .08), (0, 0, 0), .05, (1, 1, 1.4), sub=2); S.props[f'tr{i}'] = B.done()
    return finish(S, 4, SH)
