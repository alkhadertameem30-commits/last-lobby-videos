"""python sprites.py LIMIT who who ...  -> SP/<who>.webp-strips + json. Drawn from the town camera."""
import time, json, numpy as np, cv2
from cast import *
import layout as LY
OUT = os.environ.get('SP', '/home/claude/town/sp'); os.makedirs(OUT, exist_ok=True)
YAW = dict(S=0, E=90, N=180, W=-90, C=-28, Q=34, B=152)
HF = dict(smile=[('open', 'smile'), ('closed', 'smile'), ('open', 'talk'), ('open', 'talk2'), ('open', 'o')], sad=[('sad', 'sad'), ('closed', 'sad'), ('sad', 'talk'), ('sad', 'talk2'), ('sad', 'flat')], scare=[('wide', 'worry'), ('closed', 'worry'), ('wide', 'talk'), ('wide', 'o'), ('wide', 'sad')],
          happy=[('happy', 'grin'), ('happy', 'smile'), ('open', 'talk'), ('happy', 'talk'), ('open', 'grin')], stern=[('stern', 'flat'), ('closed', 'flat'), ('stern', 'talk'), ('stern', 'talk2'), ('stern', 'sad')], down=[('down', 'smile'), ('closed', 'smile'), ('down', 'talk'), ('down', 'talk2'), ('down', 'flat')])
ZF = [('open', 'flat'), ('closed', 'flat'), ('open', 'aa'), ('open', 'o'), ('happy', 'smile')]
PZ = dict(
    st=dict(ls=(.05, .07), rs=(.03, .07)), hold=dict(ls=(1.12, -.12), rs=(1.12, -.12), le=.4, re=.4), hold1=dict(rs=(1.2, -.02), re=.35, ls=(.05, .07)), point=dict(rs=(2.45, .28), re=.05, ls=(.1, .1), head=(-.12, 0, 0)), up=dict(ls=(2.35, 0), le=.1, rs=(.2, .08), head=(-.3, 0, 0)), hips=dict(ls=(-.1, .60), rs=(-.1, .60), le=1.45, re=1.45, lz=1.2, rz=1.2, head=(-.06, 0, 0)),
    arm=dict(ls=(1.15, 0), le=1.0, lz=.9, rs=(.2, .1), head=(.38, .35, 0)), sleeve=dict(ls=(1.15, 0), le=1.0, lz=.9, rs=(1.1, -.05), re=1.25, rz=.9, head=(.36, .3, 0)), kneel=dict(lk=1.5, rk=1.5, hip=-.5, ls=(1.1, -.12), rs=(1.1, -.12), le=.4, re=.4, head=(.05, 0, 0)), think=dict(rs=(1.15, -.1), re=2.0, rz=.55, ls=(.6, -.05), le=1.2, lz=.7, head=(.08, -.1, .1)),
    crouch=dict(ll=1.35, rl=1.35, lk=2.0, rk=2.0, hip=-.52, lean=.35, ls=(.7, .1), rs=(.7, .1), le=.7, re=.7, head=(-.25, 0, 0)), read=dict(ls=(1.0, -.12), rs=(1.0, -.12), le=1.0, re=1.0, head=(.22, 0, 0)), bite=dict(ls=(1.35, -.18), rs=(1.35, -.18), le=1.25, re=1.25, head=(.1, 0, 0)), phone=dict(rs=(1.4, .30), re=2.2, rz=.2, ls=(.05, .08), head=(0, 0, .12)), sadp=dict(ls=(.12, .02), rs=(.12, .02), head=(.32, 0, 0), lean=.08), belly=dict(ls=(.55, -.05), rs=(.55, -.05), le=1.6, re=1.6, lz=.8, rz=.8, head=(-.28, 0, .05), lean=-.08),
    glass=dict(ls=(1.75, .02), le=.25, rs=(.05, .06), head=(-.02, 0, 0)), write=dict(rs=(2.0, .05), re=.4, ls=(.1, .06)),
    zst=dict(ls=(.12, .10), rs=(.55, .05), re=.35, head=(.06, 0, .17), lean=.07), zarm=dict(ls=(1.38, .05), rs=(1.22, .05), le=.08, re=.2, head=(.04, 0, -.12), lean=.05), zhold=dict(rs=(1.15, -.05), re=.45, ls=(.12, .08), head=(.05, 0, .10), lean=.04), zbag=dict(rs=(.35, .3), re=1.0, rz=-.3, ls=(.12, .08), head=(.22, .25, .05), lean=.05))
def faces(who, mood):
    return ZF if mood == 'z' else HF[mood]
def P_(pose, mood='smile', brow=0., prop=None, **kw):
    """static pose, 5 faces: rest, blink, talk, talk2, o"""
    def f(a, i, n, pr):
        a.pose(**{**PZ[pose], **kw}); e, m = faces(a, mood)[i]; b = {'sad': .25, 'scare': .22, 'stern': -.30}.get(mood, 0)+brow; a.face(e, m, b, .03 if mood == 'scare' else 0)
    return 5, f, prop
def walk(run=False, mood='smile', prop=None, stride=.60, **kw):
    def f(a, i, n, pr): a.walk(i/n, 1., stride=stride*(.40 if a.sk else 1), run=run, **kw); a.face(*faces(a, mood)[0]); return a
    return 8, f, prop
def zwalk(arms=True, stride=.40, prop=None, **kw):
    def f(a, i, n, pr):
        s = math.sin(i/n*2*pi); k = dict(ls=(1.36+.10*s, .05), rs=(1.24-.10*s, .05), le=.10, re=.18) if arms else dict(ls=(.14-.18*s, .09), rs=(.42+.12*s, .05), le=.12, re=.35)
        a.walk(i/n, 1., stride=stride*(.45 if a.sk else 1), head=(.05, 0, .13*math.sin(i/n*2*pi+.6)), lean=.08, **{**k, **kw}); a.face(*ZF[0])
    return 8, f, prop
def wave(mood='happy', side='r', slow=False, n=6, **kw):
    def f(a, i, n_, pr):
        s = math.sin(i/n_*2*pi); k = {('r' if side == 'r' else 'l')+'s': (2.75, .30+.30*s), ('r' if side == 'r' else 'l')+'e': .15+.15*s}; k = {**dict(ls=(.05, .07), rs=(.05, .07)), **k, **kw}; a.pose(**k); a.face(*(HF[mood][0] if mood != 'z' else ('open', 'smile')))
    return n, f, None
def laugh():
    def f(a, i, n, pr): s = math.sin(i/n*2*pi); a.pose(**{**PZ['belly'], 'hip': .05*max(0, s), 'head': (-.30-.08*s, 0, .06*s)}); a.face('happy', 'grin')
    return 4, f, None
def jump(mood='happy'):
    def f(a, i, n, pr): s = math.sin(i/n*2*pi); a.pose(ls=(2.6+.2*s, .30), rs=(2.6-.2*s, .30), le=.2, re=.2, ll=.1*s, rl=-.1*s, head=(-.1, 0, .06*s)); a.face(*HF[mood][0]) if not isinstance(a, Z) else a.face('happy', 'tooth')
    return 6, f, None
def knead():
    def f(a, i, n, pr): s = math.sin(i/n*2*pi); a.pose(ls=(.95+.16*s, -.1), rs=(.95-.16*s, -.1), le=.35-.12*s, re=.35+.12*s, lean=.14+.05*s, head=(.18, 0, 0)); a.face('open' if i else 'open', 'smile')
    return 6, f, None
def rope():
    def f(a, i, n, pr): u = .5-.5*math.cos(i/n*2*pi); a.pose(ls=(2.75-1.5*u, -.05), rs=(2.55-1.5*u, -.05), le=.2+.5*u, re=.3+.5*u, lk=.55*u, rk=.55*u, ll=.3*u, rl=.3*u, hip=-.12*u, head=(-.25+.35*u, 0, 0)); a.face('stern' if u > .5 else 'open', 'talk2' if u > .5 else 'flat')
    return 8, f, None
def ride(z=False):
    def f(a, i, n, pr):
        p = i/n*2*pi; c, s = math.cos(p), math.sin(p); a.pose(ls=(1.12, -.02), rs=(1.12, -.02), le=.25, re=.25, ll=1.05+.38*s, rl=1.05-.38*s, lk=1.15+.38*c, rk=1.15-.38*c, lean=.18, head=(-.14, 0, .1 if z else 0), hip=.52); a.face(*(ZF[2] if z else ('stern', 'talk')))
    return 6, f, 'bike'
def pour():
    def f(a, i, n, pr): s = math.sin(i/n*2*pi); a.pose(rs=(1.05, .02+.05*s), re=.3, ls=(.12, .08), head=(.12, .1*s, .15), lean=.06, twist=.08*s); a.face('open', 'flat')
    return 4, f, 'wcan'
def runz(**k): return walk(True, 'scare', arms=.0, ls=(2.5, .3), rs=(2.6, .3), le=.3, re=.3, stride=.72, **k)
def dog(k):
    def f(a, i, n, pr): getattr(a, k)(i/n*(1/1.7 if k == 'walk' else .42), **({} if k != 'stand' else {}))
    return 8 if k == 'walk' else 6, f, None
# prop: name -> (maker, where, offset, rotation, scale)
PROP = dict(roll=(roll, 'hands', (0, -.02, .02), (0, 0, 0), 1.), loaf=(loaf, 'hands', (0, 0, 0), (0, 0, 0), 1.15), letter=(letter, 'r', (0, -.12, -.10), (-1.1, 0, 0), 1.25), bill=(lambda: letter('#fff3b0', False), 'r', (0, -.12, -.10), (-1.1, 0, 0), 1.25), paper=(lambda: letter('#fffdf4', False), 'hands', (0, -.05, .1), (.5, 0, 0), 2.0), button=(button, 'r', (0, -.06, -.12), (0, 0, 0), 1.1), flask=(flask, 'r', (0, -.12, .14), (0, 0, 0), 1.35), flaskp=(lambda: flask('#ff5fae'), 'r', (0, -.12, .14), (0, 0, 0), 1.35),
    can=(lambda: can('#ffb03a'), 'r', (0, -.05, .0), (0, 0, 0), 1.5), sack=(sack, 'hands', (0, .12, -.25), (0, 0, 0), 1.25), phone=(phone, 'r', (0, 0, -.05), (0, .2, 0), 1.0), wcan=(wcan, 'r', (0, -.05, -.14), (0, 0, 0), 1.2), book=(book, 'r', (0, -.10, .05), (.3, 0, 0), 1.0), sandw=(sandw, 'hands', (0, 0, 0), (0, 0, 0), 1.0), lunch=(lunch, 'r', (0, 0, -.12), (0, 0, 0), 1.1), leash=(leash, 'r', (0, 0, -.05), (0, 0, 0), 1.), broom=(broom, 'r', (0, -.1, .0), (.1, 0, 0), 1.), pie=(pie, 'hands', (0, 0, 0), (0, 0, 0), 1.1), bike=(bike, 'root', (0, 0, 0), (0, 0, 0), 1.), glove=(None,)*5, chair=(chairp, 'root', (0, 0, 0), (0, 0, 0), 1.), lantern=(lantern, 'r', (0, -.05, -.05), (0, 0, 0), 1.2), torch=(torchp, 'r', (0, -.16, .0), (.12, 0, 0), 1.25), whistle=(whistle, 'r', (0, -.10, .08), (0, 0, 0), 1.1))
def attach(a, pr, cache):
    """the prop for this clip"""
    for o in cache: show(o, False)
    if not pr: return
    mk, wh, off, rot, sc = PROP[pr]; key = pr
    if key not in cache.names: o = mk(); cache.names[key] = (o, wh, off, rot, sc); cache.append(o)
    o, wh, off, rot, sc = cache.names[key]; show(o, True); return o, wh, off, rot, sc
class Cache(list):
    def __init__(s): super().__init__(); s.names = {}
def follow(a, h):
    if not h: return
    o, wh, off, rot, sc = h; bpy.context.view_layer.update(); k = a.scale
    if wh == 'root': o.parent = a.root; o.location = off; o.rotation_euler = rot; o.scale = (sc,)*3; return
    yaw = a.root.rotation_euler[2]
    if wh == 'hands': p = (a.J['l'][4].matrix_world.translation+a.J['r'][4].matrix_world.translation)/2
    else: p = a.J[wh][4].matrix_world.translation
    q = Vector(off)*k; q.rotate(Euler((0, 0, yaw))); o.location = p+q; o.rotation_mode = 'XYZ'; o.rotation_euler = (Euler((0, 0, yaw)).to_matrix() @ Euler(rot).to_matrix()).to_euler(); o.scale = (sc*k,)*3
ST = lambda y='CSW', m='smile', **k: ('st' if m in ('smile', 'z') else m, y, P_('st' if m != 'z' else 'zst', m, **k))
H4 = 'SENW'; ZW = ('walk', H4, zwalk()); Zs = ('st', 'CSWN', P_('zst', 'z')); ZH = ('arm', 'CS', P_('zarm', 'z'))
CL = dict(
    milo=(0, [ST('CSWN'), ('walk', H4, walk()), ('knead', 'CS', knead()), ('point', 'CS', P_('point', 'stern')), ('give', 'CSW', P_('hold', 'smile', prop='roll')), ('loaf', 'CSW', P_('hold', 'smile', prop='loaf')), ('kneel', 'SW', P_('kneel', 'down', prop='roll')), ('kneel0', 'SW', P_('kneel', 'smile')), ('sad', 'CS', P_('sadp', 'sad')), ('scare', 'CS', P_('st', 'scare')), ('sit', 'CS', (5, lambda a, i, n, pr: (a.sit(0), a.face(*HF['down' if i < 2 else 'smile'][i])), None)), ('read', 'CS', P_('read', 'down', prop='paper')), ('crouch', 'WSE', P_('crouch', 'scare')), ('btn', 'CSW', P_('hold1', 'smile', prop='button')), ('stern', 'CS', P_('st', 'stern')), ('happy', 'CS', P_('hips', 'happy'))]),
    nina=(0, [ST('CSWN'), ('walk', H4, walk(True)), ('up', 'EN', P_('up', 'smile', prop='button')), ('sad', 'CS', P_('sadp', 'sad')), ('arm', 'CS', P_('arm', 'scare')), ('sleeve', 'CS', P_('sleeve', 'sad')), ('tell', 'CS', P_('point', 'scare')), ('eat', 'CSW', P_('bite', 'happy', prop='roll'))]),
    ninap=(0, [ST('CSWN'), ('wave', 'CS', wave()), ('hips', 'CS', P_('hips', 'stern')), ('eat', 'CSW', P_('bite', 'smile', prop='roll')), ('walk', H4, walk()), ('mail', 'EN', P_('up', 'smile', prop='letter')), ('happy', 'CS', P_('st', 'happy')), ('scare', 'CS', P_('st', 'scare'))]),
    ninaz=(1, [Zs, ('walk', H4, zwalk(False, .34)), ('hold', 'CSWEN', P_('zhold', 'z', prop='button')), ('eat', 'CSW', P_('bite', 'z', prop='roll')), ('glass', 'EN', P_('glass', 'z'))]),
    oscar=(0, [ST('CSWN'), ('walk', H4, walk()), ('laugh', 'CS', laugh()), ('stern', 'CS', P_('hips', 'stern')), ('sad', 'CSWN', P_('sadp', 'sad')), ('glass', 'EN', P_('glass', 'sad')), ('write', 'N', P_('write', 'smile')), ('scare', 'CS', P_('st', 'scare')), ('happy', 'CS', jump()), ('think', 'CS', P_('think', 'smile'))]),
    gary=(0, [('walk', H4, walk()), ('wave', 'CS', wave()), ST('CSW'), ('eat', 'CSW', P_('bite', 'smile', prop='roll'))]),
    garyz=(1, [('walk', H4, zwalk(False, .42)), Zs, ('bag', 'CSW', P_('zbag', 'z')), ('bill', 'CSW', P_('zhold', 'z', prop='bill')), ('letter', 'CSWNE', P_('zhold', 'z', prop='letter')), ('eat', 'CSW', P_('bite', 'z', prop='roll')), ('wave', 'CS', wave('z', head=(.05, 0, .12), lean=.05))]),
    june=(0, [ST('CSW'), ('walk', H4, walk()), ('flask', 'CS', P_('hold1', 'smile', prop='flask')), ('flaskp', 'CS', P_('hold1', 'happy', prop='flaskp')), ('happy', 'CS', jump()), ('phone', 'CSW', P_('phone', 'stern', prop='phone')), ('think', 'CS', P_('think', 'smile')), ('sit', 'CS', (5, lambda a, i, n, pr: (a.sit(0), a.face(*HF['smile'][i])), None)), ('lunch', 'CS', P_('st', 'smile', prop='lunch')), ('lwalk', H4, walk(prop='lunch')), ('up', 'NE', P_('up', 'smile')), ('sandw', 'CSW', P_('hold', 'smile', prop='sandw')), ('scare', 'CS', P_('st', 'scare'))]),
    kevin=(1, [Zs, ('back', 'CS', P_('sleeve', 'z', lean=-.25, head=(-.1, 0, .1), rl=.4)), ('walk', 'SW', zwalk(False)), ('eat', 'CSW', P_('bite', 'z', prop='sandw'))]), kevinh=(0, [ST('CSW'), ('eat', 'CSW', P_('bite', 'happy', prop='sandw')), ('happy', 'CS', jump())]),
    walter=(0, [ST('CSW'), ('walk', H4, walk(stride=.38)), ('rope', 'CS', rope()), ('can', 'CS', P_('hold1', 'sad', prop='can')), ('canh', 'CS', P_('hold1', 'happy', prop='can')), ('sad', 'CS', P_('sadp', 'sad')), ('think', 'CS', P_('think', 'smile')), ('happy', 'CS', jump()), ('shiver', H4, walk(stride=.34, mood='sad', ls=(.55, -.05), rs=(.55, -.05), le=1.7, re=1.7))]),
    mayor=(0, [ST('CSW'), ('walk', H4, walk()), ('phone', 'CSW', P_('phone', 'smile', prop='phone')), ('wave', 'CS', wave()), ('pie', 'CSW', P_('hold', 'happy', prop='pie')), ('scare', 'CS', P_('st', 'scare')), ('eat', 'CSW', P_('bite', 'happy', prop='pie')), ('stern', 'CS', P_('hips', 'stern')), ('sad', 'CS', P_('sadp', 'sad'))]),
    mayorz=(1, [Zs, ZW, ('wave', 'CS', wave('z', head=(.05, 0, .12))), ('pie', 'CSW', P_('zarm', 'z', prop='pie'))]),
    pete=(0, [('ride', 'EWS', ride()), ST('CSW'), ('happy', 'CS', P_('st', 'happy')), ('point', 'CS', P_('point', 'stern'))]), petez=(1, [('ride', 'EWS', ride(True)), Zs, ZW]),
    olsen=(0, [ST('CSW'), ('walk', H4, walk(stride=.40)), ('eat', 'CSW', P_('bite', 'smile', prop='loaf')), ('loaf', 'CSW', P_('hold', 'smile', prop='loaf')), ('knead', 'CS', knead()), ('stern', 'CS', P_('hips', 'stern'))]), olsenz=(1, [Zs, ('walk', H4, zwalk(False, .34)), ('eat', 'CSW', P_('bite', 'z', prop='loaf')), ('loaf', 'CSW', P_('hold', 'z', prop='loaf'))]),
    bellz=(1, [('walk', 'WES', zwalk(False, .38, prop='leash', rs=(.9, .02), re=.15)), Zs]), teacher=(0, [ST('CSW'), ('book', 'CS', P_('hold1', 'smile', prop='book')), ('knead', 'CS', knead()), ('happy', 'CS', P_('st', 'happy'))]), teacherz=(1, [Zs, ('book', 'CS', P_('zhold', 'z', prop='book'))]),
    farmer=(0, [ST('CSW'), ('sack', H4, walk(prop='sack', ls=(1.0, -.1), rs=(1.0, -.1), le=.7, re=.7)), ('happy', 'CS', P_('st', 'happy'))]), farmerz=(1, [('pour', 'CS', pour()), ZW]), mom=(0, [ST('CSW'), ('walk', H4, walk())]),
    mill1=(0, [ST('CSWN'), ('walk', H4, walk())]), mill2=(0, [ST('CSWN'), ('walk', H4, walk())]), mill3=(0, [ST('CSWN'), ('walk', H4, walk())]), dog=(2, [('st', 'CS', dog('stand')), ('walk', H4, dog('walk')), ('sit', 'CS', dog('sit'))]),
    **{f'kid{i}': (0, [('laugh', 'CS', laugh()), ST('CSWN'), ('sad', 'CS', P_('sadp', 'sad')), ('happy', 'CS', jump())]) for i in range(1, 5)}, **{f'fam{i}': (0, [ST('CSW'), ('scare', 'CS', P_('sleeve', 'scare')), ('smile2', 'CS', P_('hips', 'happy'))]) for i in range(1, 6)})
for i in range(12): CL[f'c{i}'] = (0, [('walk', H4, walk()), ('run', H4, runz()), ('st', 'SENWC', P_('st', 'smile')), ('happy', 'CS', jump())]); CL[f'z{i}'] = (1, [('walk', H4, zwalk()), ('st', 'SENWC', P_('zst', 'z'))])
HUG = dict(ls=(.62, -.08), rs=(.62, -.08), le=1.7, re=1.7)
SUNF = lambda a, i, n, pr: (a.pose(ls=(.10, .14), rs=(.10, .14), head=(-.26, 0, 0)), a.face('closed' if i != 1 else 'happy', 'smile', .1, .02))
def speech(n=8):
    def f(a, i, n_, pr): p = i/n_*2*pi; a.pose(ls=(1.0+.35*math.sin(p), .25), rs=(1.6+.5*math.cos(p), .30), le=.7, re=.6+.3*math.sin(p), head=(-.08, .12*math.sin(p), .05*math.cos(p))); a.face('open' if i % 4 else 'happy', ('talk', 'talk2', 'o', 'talk', 'grin', 'talk2', 'talk', 'o')[i % 8], -.05, .02)
    return n, f, None
STOP = (1, lambda a, i, n, pr: (a.pose(ls=(.35, .30), rs=(2.35, .28), le=.5, re=.25, head=(-.14, .05, 0)), a.face('open', 'o', .05, .04)), None)
def sitp(eyes='down', mouth='smile', prop='chair', z=.52): return (5, lambda a, i, n, pr: (a.sit(0, ls=(.75, .02), rs=(.75, .02), le=.9, re=.9, head=(.10, 0, 0)), setattr(a.hip.location, 'z', a.HIP+z-.42), a.face(*{'down': HF['down'], 'closed': [('closed', 'flat')]*5, 'open': HF['smile'], 'sad': HF['sad']}[eyes][i])), prop)
def birdc(walk): return (8 if walk else 1, lambda a, i, n, pr: a.go(i/8, walk), None)
WK = lambda **k: ('walk', H4, walk(**k))
CL.update(ninad=(0, [ST('CSWN'), WK(), ('hips', 'CS', P_('hips', 'stern')), ('up', 'CS', P_('st', 'smile', head=(-.36, 0, 0)))]), ninaf=(0, [ST('CSWEN'), ('happy', 'CS', P_('st', 'happy')), ('up', 'EN', P_('up', 'smile'))]), ninaw=(0, [ST('CSWN'), WK(), ('hug', 'CSW', P_('st', 'scare', **HUG)), ('hips', 'CSW', P_('hips', 'stern')), ('sun', 'CS', (3, SUNF, None)), ('happy', 'CS', jump())]), ninas=(0, [ST('CSW'), ('sun', 'CS', (3, SUNF, None)), ('happy', 'CS', jump())]),
    milow=(0, [ST('CSWN'), WK(**HUG), ('hug', 'CSW', P_('st', 'scare', **HUG)), ('sun', 'CS', (3, SUNF, None))]), oscarw=(0, [ST('CSWN'), WK(**HUG), ('hug', 'CS', P_('st', 'scare', **HUG)), ('sun', 'CS', (3, SUNF, None)), ('happy', 'CS', jump())]), garyw=(0, [ST('CSWN'), WK(), ('lamp', H4, walk(prop='lantern', rs=(1.0, .1), re=.5)), ('sun', 'CS', (3, SUNF, None)), ('sad', 'CS', P_('sadp', 'sad')), ('hold', 'CSN', P_('hold1', 'sad', prop='lantern'))]), garyi=(0, [('walk', H4, walk(prop='letter', rs=(1.0, .0), re=.7)), ('let', 'CSW', P_('hold1', 'happy', prop='letter')), ('sad', 'CS', P_('sadp', 'sad')), ('happy', 'CS', jump())]),
    mayor2=(0, [('speech', 'CSW', speech()), ('stop', 'CSW', STOP), ('worry', 'CS', P_('st', 'scare', head=(-.34, 0, 0)))]), mayors=(0, [('stop', 'CSW', STOP), ('bright', 'CS', (6, lambda a, i, n, pr: (a.pose(ls=(2.7, .35), rs=(2.7, .35), le=.1, re=.1, hip=.06*abs(math.sin(i/6*2*pi)), head=(-.15, 0, 0)), a.face('happy' if i % 3 else 'open', 'grin')), None)), ST('CS')]), petew=(0, [ST('CSWN'), WK(**HUG), ('whis', 'CS', P_('phone', 'stern', prop='whistle', rs=(1.35, -.30), re=1.75)), ('sun', 'CS', (3, SUNF, None))]), teacherw=(0, [ST('CSW'), ('hug', 'CS', P_('st', 'smile', **HUG)), ('sun', 'CS', (3, SUNF, None))]), momw=(0, [ST('CSW'), WK(**HUG), ('hug', 'CS', P_('st', 'smile', **HUG)), ('sun', 'CS', (3, SUNF, None))]),
    walterw=(0, [ST('CSW'), ('walk', H4, walk(stride=.38)), ('rope', 'CS', rope()), ('think', 'CS', P_('think', 'smile')), ('sun', 'CS', (3, SUNF, None)), ('lamp', 'CSE', P_('hold1', 'smile', prop='lantern'))]), wchair=(0, [('cold', 'CSE', sitp('closed')), ('sit', 'CS', sitp('open'))]), farmerh=(0, [('sad', 'CS', P_('sadp', 'sad')), ST('CSW')]), pen=(3, [('st', 'SENWC', birdc(0)), ('walk', H4, birdc(1))]), hen=(3, [('st', 'SEWC', birdc(0)), ('walk', H4, birdc(1))]))
CL['garyh'] = (0, [ST('CS')]); CL['granny'] = (0, [ST('CS')])
CL['teacher2'] = (0, [('sit', 'CS', sitp('open', prop=None)), ('up', 'CS', P_('point', 'happy'))])
for i in range(12): CL[f'k{i}'] = (0, [('walk', H4, walk(stride=.34, **HUG)), ('st', 'SENWC', P_('st', 'smile', **HUG)), ('sun', 'CS', (3, SUNF, None)), ('happy', 'CS', jump())])
def make(who):
    if who in ('pen', 'hen'): return Bird(who)
    z = CL[who][0]; nm = who
    if z == 2: d = actors.Dog(c='#f4f1ea', c2='#ffffff', ear='#8a5a35'); d.scale = .52; d.root.scale = (.52,)*3; return d
    if who[0] in 'czk' and who[1:].isdigit(): k = (wcrowd if who[0] == 'k' else crowd)(int(who[1:]))
    else: k = dict(LOOK[{'garyz': 'gary', 'kevinh': 'kevin', 'mayorz': 'mayor', 'petez': 'pete', 'olsenz': 'olsen', 'bellz': 'bell', 'teacherz': 'teacher', 'farmerz': 'farmer', 'ninaz': 'ninap', 'mayor2': 'mayor', 'teacher2': 'teacher'}.get(who, who)])
    a = C_(who, bool(z), **k); a.sk = bool(k.get('skirt'))
    if who in ('gary', 'garyz', 'garyw', 'garyi', 'garyh'): b = bag(); b.parent = a.torso
    if who == 'ninaz' or who[0] == 'z': pass
    return a
def scene(ppu, W, H, smp=14, mid=1.05):
    MATS.clear(); actors._FM.clear(); S = Stage(int(W*ppu), int(H*ppu)); S.engine('CYCLES', smp); c = S.sc.cycles; c.max_bounces = 3; c.adaptive_threshold = .04; S.sc.render.film_transparent = True; S.world('day', '#4f8fd6', '#ffe9cc', .80); S.mood('day', 3.6, (1, .91, .77), (.80, 0, -1.02), .75, (.78, .85, 1), exp=.12, win=.3, lamp=.2); S.sun.data.angle = .12
    cm = S.cam; cm.data.type = 'ORTHO'; cm.data.sensor_fit = 'HORIZONTAL'; cm.data.ortho_scale = W; f = Vector((LY.FX, LY.FY, LY.FZ)); S.mid = mid; cm.location = Vector((0, 0, S.mid))-f*40; cm.rotation_euler = f.to_track_quat('-Z', 'Y').to_euler(); cm.data.dof.use_dof = False; cm.data.clip_end = 100
    r = S.sc.render; r.image_settings.file_format = 'PNG'; r.image_settings.color_mode = 'RGBA'; r.image_settings.compression = 5
    # soft light coming back from the ground
    l = S.light('AREA', (0, 0, -3.), 60, (1, .93, .82), 6.); l.rotation_euler = (pi, 0, 0); return S
def hide(a): a.root.location = (0, 0, -80)
if __name__ == '__main__':
    lim = float(sys.argv[1]); t0 = time.time(); only = os.environ.get('ONLY', '').split(',') if os.environ.get('ONLY') else None; YS = os.environ.get('YS')
    for who in sys.argv[2:]:
        if os.path.exists(f'{OUT}/{who}.json') and not only: continue
        if time.time()-t0 > lim: print('time up at', who); break
        cr = who[0] in 'czk' and who[1:].isdigit(); big = who in ('pete', 'petez', 'bellz', 'wchair'); sc_ = crowd(int(who[1:]))['scale'] if cr else LOOK.get(who, LOOK.get(who.rstrip('zhp'), {})).get('scale', .66) if who not in ('dog', 'pen', 'hen') else .5; ppu = int(os.environ.get('PPU', 84 if cr else 225 if sc_ < .56 else 180 if who in ('milo', 'garyz') else 150)); W, H = (3.6, 3.4) if big else (max(1.9, 4.2*sc_), 4.5*sc_+.2+(.45 if who.startswith('mayor') else 0))
        S = scene(ppu, W, H, 4, 1.05 if sc_ > .56 or big else .78); NM = max(c[2][0] for c in CL[who][1]); AC = [make(who) for _ in range(NM)]; CA = [Cache() for _ in AC]; meta = {}; WP, HP = int(W*ppu), int(H*ppu); ax, ay = W*ppu/2, HP/2+S.mid*LY.UP[2]*ppu; t = time.time(); nf = 0; tmp = f'/tmp/sp_{os.getpid()}.png'; r = S.sc.render; cm = S.cam; c0 = cm.location.copy()
        for name, yaws, (n, fn, pr) in CL[who][1]:
            if only and name not in only: continue
            for y in (yaws if not YS else [q for q in yaws if q in YS]):
                k = 1 if (y in 'NEB' and n == 5) else n
                for i, (a, ca) in enumerate(zip(AC, CA)):       # one copy of the person for every step, side by side
                    if i >= k: hide(a); attach(a, None, ca); continue
                    d = (i-(k-1)/2)*W; a.at(d*LY.RT[0], d*LY.RT[1], math.radians(YAW[y])); h = attach(a, pr, ca); fn(a, i, n, pr); follow(a, h)
                r.resolution_x, r.resolution_y = k*WP, HP; cm.data.ortho_scale = k*WP/ppu; r.filepath = tmp; bpy.ops.render.render(write_still=True); im = cv2.imread(tmp, cv2.IMREAD_UNCHANGED); fr = [im[:, i*WP:(i+1)*WP] for i in range(k)]; nf += k
                A = np.max([f[..., 3] for f in fr], 0); ys, xs = np.where(A > 8); x0, x1, y0, y1 = max(0, xs.min()-2), min(WP, xs.max()+3), max(0, ys.min()-2), min(HP, ys.max()+3); st = np.concatenate([f[y0:y1, x0:x1] for f in fr], 1); cv2.imwrite(f'{OUT}/{who}.{name}.{y}.webp', st, [cv2.IMWRITE_WEBP_QUALITY, 92]); meta[f'{name}.{y}'] = [len(fr), int(x1-x0), int(y1-y0), round(ax-x0, 2), round(ay-y0, 2)]
        if not only: json.dump(dict(ppu=ppu, clips=meta), open(f'{OUT}/{who}.json', 'w'))
        print(who, nf, 'frames', round(time.time()-t, 1), 's', flush=True)
