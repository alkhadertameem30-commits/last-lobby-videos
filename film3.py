"""Rocco: the kid who stole my lunch."""
from base import *
import film2
from film1 import extra as extra1
CX, LX, YX, RX, QX, PX = 500., 600., 700., 800., 900., 1000.
of = lambda X: (lambda a: (X+a[0], a[1], a[2]))
C, L, Y, R_, Q, PK = map(of, (CX, LX, YX, RX, QX, PX))
FS, RED = '#f2cfa7', '#e2361f'
def checker(a, b, sc=1.):
    k = ('chk', a, b, sc)
    if k in MATS: return MATS[k]
    n = N('chk'+a+b); c = n.new('ShaderNodeTexChecker'); c.inputs['Scale'].default_value = sc; c.inputs['Color1'].default_value = hexc(a); c.inputs['Color2'].default_value = hexc(b); n.link(n.coord(), c.inputs['Vector']); n.color(c.outputs[0]); n.rough(.32); MATS[k] = n.m; return n.m
def redden(k): 
    m = MATS.get(('p', FS, .62, 0, 0, .0))
    if m: next(x for x in m.node_tree.nodes if x.type == 'BSDF_PRINCIPLED').inputs['Base Color'].default_value = lerp(hexc(FS), hexc(RED), clamp(k))

# ------------------------------------------------------------ props
def sandwich(hot=False):
    B = Batch('sand'); br = plain('#e3b06a', .8, grain=.25); cr = plain('#a9672c', .8, grain=.25); w = .5
    for z in (.045, .285): B.box(cr, (0, 0, z), (w, w, .085), bevel=.035, seg=4); B.box(br, (0, 0, z), (w-.05, w-.05, .092), bevel=.035, seg=4)
    R = random.Random(2)
    for i in range(22): a = i*2*pi/22; B.ball(plain('#6fbf3f', .7), (max(-.27, min(.27, math.cos(a)*.38)), max(-.27, min(.27, math.sin(a)*.38)), .115+R.uniform(-.01, .012)), .05, (1.2, 1.2, .5), sub=2)
    B.box(plain('#ffc83a', .45), (0, 0, .155), (.55, .55, .03), (0, 0, .12), bevel=.01); B.box(plain('#e07f86', .5), (0, 0, .19), (.53, .53, .035), bevel=.012); [B.cyl(plain('#d9382c', .35), (x, y, .222), .125, .03, bevel=.01) for x in (-.14, .14) for y in (-.14, .14)]
    if hot:
        h = plain('#c81406', .08); B.box(h, (0, 0, .24), (.56, .56, .03), bevel=.012)
        for i in range(14): x = -.25+.5*((i*5) % 14)/13; q = -1 if i % 2 else 1; ln = .06+.11*((i*3) % 5)/4; s_ = (x, q*.275) if i % 4 < 2 else (q*.275, x); B.cyl(h, (s_[0], s_[1], .235-ln/2), .024, ln, n=10); B.ball(h, (s_[0], s_[1], .235-ln), .03, sub=2)
    return B.done()
def lunchbox(c='#d8353f', c2='#ffffff', emblem='star'):
    """origin at the handle"""
    B = Batch('lb'); m = plain(c, .35); B.box(m, (0, 0, -.33), (.74, .30, .46), bevel=.06, seg=4); B.box(plain(c2, .4), (0, 0, -.27), (.75, .31, .05), bevel=.015); B.box(plain('#cfd3da', .25, .9), (0, -.16, -.27), (.1, .03, .1), bevel=.01)
    k = plain('#2b2b30', .5); B.box(k, (0, 0, 0), (.34, .07, .06), bevel=.025, seg=3); [B.box(k, (q*.15, 0, -.06), (.05, .06, .12), bevel=.015) for q in (-1, 1)]
    if emblem == 'star':
        p = [(math.sin(i*pi/5)*(.105 if i % 2 == 0 else .045), -.158, -.44+math.cos(i*pi/5)*(.105 if i % 2 == 0 else .045)) for i in range(10)]; B.poly(plain('#ffd34d', .4), p, .008)
    return B.done()
def openbox(c='#d8353f', c2='#ffffff'):
    B = Batch('lbo'); m = plain(c, .35); i_ = plain('#f3ead8', .6); w, d, h = .92, .72, .24
    B.box(m, (0, 0, .03), (w, d, .06), bevel=.02); [B.box(m, (q*w/2, 0, h/2), (.05, d+.05, h), bevel=.02) for q in (-1, 1)]; [B.box(m, (0, q*d/2, h/2), (w+.05, .05, h), bevel=.02) for q in (-1, 1)]; B.box(i_, (0, 0, .065), (w-.04, d-.04, .02), bevel=0)
    B.box(m, (0, d/2+.12, h+.32), (w+.05, .06, .68), (-.28, 0, 0), bevel=.03, seg=3); B.box(i_, (0, d/2+.082, h+.32), (w-.06, .02, .56), (-.28, 0, 0), bevel=0); B.box(plain('#2b2b30', .5), (0, -d/2-.06, .14), (.3, .06, .06), bevel=.02)
    return B.done()
def bottle():
    B = Batch('hot'); B.lathe(plain('#c2160a', .1), [(0, 0), (.125, 0), (.14, .03), (.14, .36), (.11, .44), (.05, .5), (.045, .6), (0, .6)]); B.cyl(plain('#1f1a1c', .4), (0, 0, .655), .055, .12, r2=.05, bevel=.012); B.cyl(plain('#ffd23c', .5), (0, 0, .21), .143, .22, n=40); B.cyl(plain('#1f1a1c', .5), (0, 0, .325), .1445, .018, n=40); B.cyl(plain('#1f1a1c', .5), (0, 0, .095), .1445, .018, n=40); o = B.done()
    text('HOT!', .095, '#c2160a', (0, -.146, .235), parent=o, extrude=.003); text('TOO HOT', .034, '#1f1a1c', (0, -.146, .145), parent=o, extrude=.002); return o
def bag():
    B = Batch('bag'); m = plain('#e08a2e', .8, grain=.3); d = plain('#8a4a1c', .7); B.box(m, (0, .16, 0), (.74, .34, .84), bevel=.12, seg=4); B.box(m, (0, .37, -.12), (.56, .14, .42), bevel=.06, seg=3); B.box(d, (0, .20, .20), (.76, .36, .05), bevel=.02); B.box(d, (0, .45, -.02), (.5, .02, .03), bevel=0); B.box(d, (0, .12, .47), (.18, .05, .08), bevel=.02); [B.box(d, (q*.25, -.31, .08), (.11, .03, .66), bevel=.012) for q in (-1, 1)]; [B.box(d, (q*.25, -.15, .42), (.11, .34, .035), bevel=.012) for q in (-1, 1)]; return B.done()
def wrapped():
    B = Batch('wr'); g = gingham('#3f7fc4'); B.box(g, (0, 0, .16), (.58, .58, .32), bevel=.09, seg=4); [B.box(g, (q*.12, 0, .38), (.24, .10, .16), (0, q*.6, 0), bevel=.035, seg=3) for q in (-1, 1)]; B.ball(g, (0, 0, .34), .075, sub=2); return B.done()
def vase(flowers=True):
    B = Batch('vase'); B.lathe(plain('#6fb7dc', .12), [(0, 0), (.13, 0), (.17, .12), (.15, .26), (.09, .36), (.12, .42), (.1, .42), (.07, .36), (0, .3)])
    if flowers:
        for i, (a, h, c) in enumerate(((0, .82, '#ffd34d'), (1.3, .74, '#ff8fb0'), (2.6, .78, '#ffffff'), (3.9, .72, '#ff8fb0'), (5.1, .76, '#ffd34d'))): x, y = math.cos(a)*.14, math.sin(a)*.14; B.cyl(plain('#4f8f3c', .9), (x*.6, y*.6, .36+(h-.36)/2), .014, h-.3, (-y*1.2, x*1.2, 0)); flower(B, x, y, h, c)
    return B.done()
def flower(B, x, y, z, c, r=.075): [B.ball(plain(c, .7), (x+math.cos(k*1.257)*r, y+math.sin(k*1.257)*r, z), r*.72, (1, 1, .55), sub=2) for k in range(5)]; B.ball(plain('#e8902a', .7), (x, y, z+.02), r*.55, sub=2)

def build(st):
    def mk(n):
        if n == 'finn': return Actor('finn', skin=FS, hair='#6b3a1e', style='spiky', top='#ffffff', sleeve='#3f86c9', legs='#4a5f8f', scale=.80, belt='#6b3a1e', shoes='#d8434f')
        if n == 'rocco': return Actor('rocco', skin='#dca67a', hair='#1d191b', style='short', top='#3f6b52', jacket='#2f4f3f', sleeve='#2f4f3f', legs='#33363f', shoes='#1b1b20', scale=1.06, brow='#1d191b')
        if n == 'mimi': return Actor('mimi', skin='#dca67a', hair='#1d191b', style='pigtails', top='#ffc93c', skirt='#ef7fa0', legs='#ffffff', shoes='#8a4fa0', scale=.58)
        a = cast(n, False) if n[0] != 'x' else extra1(n)
        if n[0] == 'x': a.scale = .76+.02*(int(n[1:]) % 4)
        return a
    st.make = mk; st.world('day', '#3f8fdc', '#d6ecf8', .85, clouds=1); st.world('sunset', '#5a6fb0', '#ffb066', .75, clouds=1); st.world('in', '#dfe9f2', '#fff4e2', .55)
    B = Batch('ground'); B.box(cobble(), (0, 0, -.05), (90, 90, .1), bevel=0); B.done(); ring(st, False, skip=(5, 6, 4.5, 5.5), special={9: (None, 'BAKERY'), 1: (None, 'SCHOOL'), 0: (None, 'POST')})
    w = well(False); w.location = (0, 1.4, 0)
    caf(st); hall(st); yard(st); home(st); kitch(st); stall(st)
    p = st.props; p['sand'] = sandwich(); p['sand2'] = sandwich(); p['sand3'] = sandwich(); p['sandh'] = sandwich(True); p['lb'] = lunchbox(); p['lb2'] = lunchbox('#2f7fc4', '#ffffff'); p['lbo'] = openbox(); p['lbo2'] = openbox('#2f7fc4'); p['hot'] = bottle(); p['bag'] = bag(); p['wr'] = wrapped(); p['vase'] = vase(); p['vasee'] = vase(False)
    B = Batch('flw'); flower(B, 0, 0, 0, '#ffd34d', .09); B.cyl(plain('#4f8f3c', .9), (0, .1, -.03), .015, .25, (1.4, 0, 0)); p['flw'] = B.done(); B = Batch('flw2'); flower(B, 0, 0, 0, '#ff8fb0', .09); p['flw2'] = B.done()
    for i in range(12): B = Batch('st'); m = plain('#ffffff', .95); [B.ball(m, (math.cos(k*2.1)*.09, math.sin(k*2.1)*.06, .04*k), .11-.015*k, sub=2) for k in range(4)]; p[f'st{i}'] = B.done()
    for i in range(7): B = Batch('dr'); B.ball(plain('#7fd0f2', .08), (0, 0, 0), .05, (1, 1, 1.4), sub=2); p[f'dr{i}'] = B.done()
    B = Batch('pour'); B.cyl(plain('#c81406', .08), (0, 0, -.5), .026, 1.0, n=14); p['pour'] = B.done(); B = Batch('pud'); B.lathe(plain('#c81406', .06), [(0, .05), (.2, .045), (.3, .03), (.33, 0), (0, 0)]); p['pud'] = B.done(); B = Batch('drip'); B.lathe(plain('#c81406', .06), [(0, .11), (.018, .06), (.035, .02), (.032, -.02), (0, -.035)]); p['drip'] = B.done()
    B = Batch('note'); B.box(plain('#fff8dc', .8), (0, 0, 0), (.60, .02, .42), bevel=.004); [B.box(plain('#a9cbe6', .8), (0, -.0105, .11-.085*i), (.54, .002, .006), bevel=0) for i in range(4)]; p['note'] = n_ = B.done(); text('No hot sauce.', .078, '#2f5fa8', (0, -.0135, .075), parent=n_, extrude=0, rot=(pi/2, -.03, 0)); text('I promise.', .078, '#2f5fa8', (-.01, -.0135, -.055), parent=n_, extrude=0, rot=(pi/2, -.03, 0))
    for d in ('MONDAY', 'TUESDAY', 'WEDNESDAY', 'LUNCH'): p['b'+d] = o = empty('bd'); text(d, 1.0 if len(d) < 9 else .78, '#ffffff', (0, 0, 0), parent=o, extrude=.004)
    B = Batch('ptab'); B.box(gingham('#e8a23c'), (0, 0, 1.03), (3.4, 1.7, .08), bevel=.02); B.box(wood('#b9824c'), (0, -.1, 1.10), (1.25, .85, .07), bevel=.03, seg=3); p['ptab'] = B.done(loc=(0, 0, -80))
    B = Batch('pkw'); B.box(plaster('#f6dfa8'), (0, 3.0, 3.5), (9, .1, 7.2), bevel=0); B.box(planks('#5f9fb0', .25, 'xy'), (0, 2.9, .6), (9, .08, 1.3), bevel=0); B.box(planks('#b98a5c', .3, 'x'), (0, 0, -.05), (9, 7, .1), bevel=0); window(B, -1.15, 2.95, 2.35, 1.5, 1.5, frame='#ffffff', glass=glow('winc', '#cfe9ff', 1.6), box=True); B.box(wood('#8a5a35'), (1.35, 2.75, 2.25), (1.9, .4, .07)); B.box(wood('#8a5a35'), (1.35, 2.75, 3.05), (1.9, .4, .07))
    for i, c in enumerate(('#d8434f', '#5fa8d9', '#ffcf4a', '#59b36a', '#ffffff', '#ef8a3c')): B.lathe(plain(c, .4), [(0, 0), (.11, 0), (.13, .2), (.08, .3), (0, .32)], (.65+(i % 3)*.65, 2.72, 2.29+.8*(i//3)))
    B.done(loc=(PX, 0, 0))
    st.lights['key'] = st.light('AREA', (0, 0, 0), 0, hexc('#fff0dc')[:3], 1.8); st.lights['hang'] = st.light('POINT', (0, 0, 0), 0, hexc('#ffdcae')[:3], .15); st.lights['winl'] = st.light('AREA', (0, 0, 0), 0, hexc('#fff3dd')[:3], 2.4); st.lights['top'] = st.light('AREA', (0, 0, 0), 0, hexc('#fff6e8')[:3], 5.); st.lights['fr'] = st.light('AREA', (0, 0, 0), 0, hexc('#dff0ff')[:3], .7)

def ltable(B, x, y, w=4.4):
    t = plain('#f0f3f5', .3); e = plain('#3fa3a0', .5); lg = plain('#8d949c', .35, .8); s_ = plain('#3fa3a0', .45)
    B.box(e, (x, y, 1.03), (w+.05, 1.15, .07), bevel=.03, seg=3); B.box(t, (x, y, 1.065), (w-.03, 1.07, .04), bevel=.012)
    for q in (-1, 1): B.box(s_, (x, y+q*1.05, .62), (w-.2, .5, .09), bevel=.035, seg=3); [B.box(lg, (x+r*w*.36, y+q*1.05, .3), (.08, .3, .6), bevel=.02) for r in (-1, 1)]; B.box(lg, (x+q*w*.36, y, .52), (.1, .7, 1.0), bevel=.02); B.box(lg, (x+q*w*.36, y, .12), (.08, 2.2, .08), bevel=.02)
def tray(B, x, y, z=1.09, k=0):
    B.box(plain('#e9a23c' if k % 2 else '#6fb0d9', .5), (x, y, z+.02), (.62, .44, .03), bevel=.014); B.lathe(plain('#ffffff', .3), [(0, 0), (.12, 0), (.17, .04), (0, .03)], (x-.1, y, z+.035)); B.ball(plain('#d8353f' if k % 3 else '#7fbf3f', .35), (x-.1, y, z+.12), .075, sub=2); B.box(plain('#f4f7fa', .5), (x+.19, y+.03, z+.13), (.12, .12, .2), bevel=.015); B.box(plain('#4f9fd9', .5), (x+.19, y+.03, z+.13), (.124, .124, .07), bevel=.01)
def caf(st):
    B = Batch('caf'); wl = plaster('#f3d79a'); lo = plaster('#3f9c97'); tr = plain('#ffffff', .6); H = 5.2
    B.box(checker('#ece6d8', '#a9cfd0', 1.25), (0, -.5, -.05), (15, 14, .1), bevel=0); B.box(plain('#fbf7ee', .9), (0, -.5, H+.05), (15, 14, .1), bevel=0)
    B.box(wl, (0, 6.1, H/2), (15, .2, H), bevel=0); [B.box(wl, (q*7.5, -.5, H/2), (.2, 14, H), bevel=0) for q in (-1, 1)]; B.box(wl, (0, -7.5, H/2), (15, .2, H), bevel=0)
    B.box(lo, (0, 5.97, .65), (15, .08, 1.3), bevel=0); B.box(tr, (0, 5.95, 1.33), (15, .12, .1), bevel=.02); [B.box(lo, (q*7.38, -.5, .65), (.06, 14, 1.3), bevel=0) for q in (-1, 1)]
    for x in (-5.4, 6.0): window(B, x, 5.98, 2.75, 2.1, 1.9, frame='#ffffff', glass=glow('winc', '#cfe9ff', 1.6))
    B.box(wood('#7a5030'), (0.4, 5.94, 3.65), (6.2, .1, 1.75), bevel=.03); B.box(plain('#2f5a48', .9, grain=.15), (0.4, 5.88, 3.65), (5.9, .06, 1.5), bevel=.01)
    # serving counter under the board
    B.box(plain('#d9dfe4', .3, .6), (0.4, 5.4, .55), (4.4, .9, 1.1), bevel=.03); B.box(plain('#eef2f5', .25, .7), (0.4, 5.35, 1.13), (4.6, 1.05, .07), bevel=.02); [B.lathe(plain(c, .4), [(0, 0), (.2, 0), (.27, .2), (.23, .2), (0, .12)], (-1.1+i*.95, 5.3, 1.17)) for i, c in enumerate(('#ef8a3c', '#59b36a', '#e8455a', '#ffd34d'))]; [B.ball(plain(c, .5), (-1.1+i*.95+r*.09, 5.25, 1.36), .1, sub=2) for i, c in enumerate(('#ffb066', '#8fd06a', '#ff7f8f', '#ffe58a')) for r in (-1, 0, 1)]
    ltable(B, 0, 0); ltable(B, -3.9, 3.0, 3.3); ltable(B, 4.1, 3.0, 3.3)
    for k, (x, y) in enumerate(((-4.8, 2.8), (-3.9, 2.8), (-3.0, 2.8), (3.2, 2.8), (4.1, 2.8), (5.0, 2.8))): tray(B, x, y, k=k)
    for i, (x, c) in enumerate(((-2.6, '#ef5b5b'), (-3.15, '#ffcf4a'), (3.1, '#5fb8d9'))): B.box(plain('#ffffff', .8), (x, 5.96, 2.5+.5*(i % 2)), (.5, .02, .66), (0, .06*(-1)**i, 0), bevel=0); B.ball(plain(c, .7), (x, 5.94, 2.52+.5*(i % 2)), .15, (1, .08, 1), sub=2)
    for x in (-3.6, 0, 3.6): B.box(glow('strip', '#fff6e6', 3), (x, -.2, H-.02), (.45, 5.5, .05), bevel=.01)
    B.done(loc=(CX, 0, 0))
    for k, y in enumerate((-1.6, 1.4, 4.2)): [bunting((CX+x, y, 4.95), (CX+x+3.6, y, 4.95), n=9, sag=.55) for x in (-5.4, -1.8, 1.8)]
def hall(st):
    B = Batch('hall'); wl = plaster('#f3e8cc'); H = 4.2; B.box(checker('#f1ede4', '#e2c79a', 1.1), (0, 9, -.05), (5.4, 32, .1), bevel=0); B.box(plain('#fbf7ee', .9), (0, 9, H+.05), (5.4, 32, .1), bevel=0); [B.box(wl, (q*2.75, 9, H/2), (.1, 32, H), bevel=0) for q in (-1, 1)]; B.box(wl, (0, 24.5, H/2), (5.4, .2, H), bevel=0)
    lk = [plain('#2f7fb8', .35, .15), plain('#3a8fc9', .35, .15)]; dk = plain('#1f4f78', .5)
    for q in (-1, 1):
        for i in range(34):
            y = -5+i*.85
            if q == 1 and 7 <= i <= 8: continue
            B.box(lk[i % 2], (q*2.43, y, 1.35), (.55, .82, 2.5), bevel=.02); [B.box(dk, (q*2.15, y, 2.2-.07*k), (.02, .4, .025), bevel=0) for k in range(4)]; B.box(plain('#d8dde2', .25, .9), (q*2.14, y+.25, 1.35), (.04, .05, .2), bevel=.01)
        B.box(plain('#1f4f78', .6), (q*2.43, 9, .05), (.5, 30, .1), bevel=0); B.box(plain('#2f7fb8', .4), (q*2.43, 9, 2.64), (.6, 30, .08), bevel=.02)
    for i in range(7): B.box(glow('strip', '#fff6e6', 3), (0, -4+i*4.4, H-.02), (1.1, 1.9, .05), bevel=.01)
    for q in (-1, 1): B.box(plain('#b5452f', .5), (q*.72, 24.35, 1.4), (1.4, .1, 2.8), bevel=.03); B.box(glow('winc', '#cfe9ff', 1.6), (q*.72, 24.28, 1.95), (.8, .04, 1.0), bevel=.01); B.box(plain('#d8dde2', .25, .9), (q*.2, 24.25, 1.2), (.08, .08, .4), bevel=.02)
    for i in range(9): z = 3.35; y = -3+i*3; [B.box(plain(c, .8), (q*2.69, y+k*.7, z), (.02, .5, .6), bevel=0) for q in (-1, 1) for k, c in enumerate(('#ffcf4a', '#ff8f6a', '#7fd0a0'))]
    B.done(loc=(LX, 0, 0))
def yard(st):
    B = Batch('yard'); bk = brick('#b8634c', '#9f503c', w=.6, h=.24); st_ = plain('#efe6d2', .7); B.box(grass(), (0, 0, -.08), (70, 50, .1), bevel=0); B.box(cobble(), (0, -1.0, -.045), (50, 3.0, .09), bevel=0); B.box(cobble(), (0, 2.2, -.047), (7, 5.6, .09), bevel=0)
    B.box(bk, (3, 8, 3.2), (16, 6, 6.4), bevel=0); B.box(st_, (3, 8, 6.5), (16.5, 6.5, .3), bevel=.05); B.box(plain('#8f8878', .8), (3, 4.95, .3), (16.1, .15, .6), bevel=.02); B.box(st_, (3, 4.93, 3.5), (16.1, .1, .16), bevel=.02)
    for x in (-3.2, 3.6, 6.4, 9.2):
        for z in (2.05, 4.9): window(B, x, 4.95, z, 1.5, 1.6, frame='#f3ead8', glass=glow('winh', '#cfe6f2', .25))
    window(B, 0, 4.95, 4.9, 1.5, 1.6, frame='#f3ead8', glass=glow('winh', '#cfe6f2', .25))
    B.box(plain('#2f6f8f', .5), (0, 4.93, 1.95), (1.5, .12, 2.5), bevel=.03); B.box(glow('winh', '#cfe6f2', .25), (0, 4.86, 2.5), (.8, .03, .8), bevel=.01); [B.box(st_, (q*.86, 4.9, 2.0), (.2, .2, 2.7), bevel=.02) for q in (-1, 1)]; B.box(st_, (0, 4.9, 3.32), (2.0, .3, .2), bevel=.03)
    for i in range(4): B.box(brick('#bdb5a6', '#aaa294', w=9, h=9), (0, 4.75-.42*i, .72-.18*i-.09), (3.0, .9, .18), bevel=.03)
    g = plain('#3f8f5a', .45); B.box(g, (-3.1, 3.9, .62), (1.9, 1.15, 1.2), bevel=.05, seg=3); B.box(plain('#2f6f46', .45), (-3.1, 3.88, 1.27), (2.0, 1.3, .12), (.06, 0, 0), bevel=.04, seg=3); [B.box(plain('#2f6f46', .5), (-3.1+q*.5, 3.3, .6), (.08, .04, 1.0), bevel=.01) for q in (-1, 0, 1)]
    # playground
    r_, y_, b_ = plain('#e0483c', .35), plain('#ffc93c', .4), plain('#3f8fd0', .4)
    X = -13.5; B.box(plain('#e8cf9a', .95, grain=.5), (X, 4, -.02), (12, 7, .08), bevel=0)
    for x in (-.6, .6): [B.cyl(b_, (X-3+x, 3.6+q*.6, 1.4), .07, 2.8) for q in (-1, 1)]
    B.box(y_, (X-3, 3.6, 1.7), (1.35, 1.35, .1), bevel=.02); [B.box(r_, (X-3, 3.6+q*.55, 3.0), (1.6, .9, .08), (q*-.6, 0, 0), bevel=.02) for q in (-1, 1)]; L_ = math.hypot(2.6, 1.65); B.box(y_, (X-1.05, 3.6, .9), (L_, .8, .07), (0, math.atan2(1.65, 2.6), 0), bevel=.02); [B.box(r_, (X-1.05, 3.6+q*.42, 1.0), (L_, .07, .26), (0, math.atan2(1.65, 2.6), 0), bevel=.02) for q in (-1, 1)]
    for q in (-1, 1): [B.cyl(r_, (X+3+q*1.6, 3.6+k*.55, 1.45), .07, 3.05, (k*-.36, 0, 0)) for k in (-1, 1)]
    B.cyl(r_, (X+3, 3.6, 2.88), .07, 3.4, (0, pi/2, 0))
    for x in (-.8, .8): [B.cyl(plain('#555b63', .4, .8), (X+3+x+q*.22, 3.6, 1.75), .015, 2.2, n=8) for q in (-1, 1)]; B.box(y_, (X+3+x, 3.6, .66), (.6, .3, .06), bevel=.02)
    B.done(loc=(YX, 0, 0))
    for i, (x, y) in enumerate(((-8.2, -3.4), (-19, 1.5), (-16, 9), (-11, 9.5), (-7, 7.5), (13, 2), (15, 7), (-23, 6), (-5.8, 12))): t = tree(seed=i+60, pine=i % 4 == 3); t.location = (YX+x, y, -.04); t.scale = (1.3,)*3
    for i in range(10): t = tree(seed=i+80); t.location = (YX-28+i*6, 16+(i % 2)*2, 0); t.scale = (1.5,)*3

def home(st):
    B = Batch('rh'); sb = brick('#b9a58a', '#9c8870'); bm = wood('#5c3a22'); w, h = 5.6, 2.9; pl = plaster('#c9d6dc')
    for x0, x1, z0, z1 in ((-2.8, -.72, 0, h), (.72, 2.8, 0, h), (-.72, .72, 2.6, h)): B.box(sb, ((x0+x1)/2, 0, (z0+z1)/2), (x1-x0, .3, z1-z0), bevel=0)
    B.box(sb, (0, 4.4, h/2), (w, .3, h), bevel=0); [B.box(sb, (q*2.8, 2.2, h/2), (.3, 4.6, h), bevel=0) for q in (-1, 1)]; B.box(planks('#a5764a', .3, 'x'), (0, 2.2, .1), (5.4, 4.4, .06), bevel=0); B.box(plaster('#e3dcc4'), (0, 2.6, 1.5), (5.2, .1, 3), bevel=0)
    window(B, 1.75, -.17, 1.55, 1.15, 1.15, glass=glow('winr', '#ffdf9f', .9)); window(B, -1.75, -.17, 1.55, 1.15, 1.15, glass=glow('winr', '#ffdf9f', .9))
    sm = shingle('#6a7480', '#4f5862'); hd = 2.85; rh = 2.2; L_ = math.hypot(hd, rh); a = math.atan2(rh, hd)
    for sy in (-1, 1): B.box(sm, (0, 2.2+sy*hd/2, h+rh/2), (w+1.0, L_+.1, .16), (sy*-a, 0, 0), bevel=.02)
    [B.poly(pl, [(q*w/2, -.15, h), (q*w/2, 4.55, h), (q*w/2, 2.2, h+1.95)]) for q in (-1, 1)]
    for x, z, r in ((-1.2, 3.55, .1), (1.1, 4.15, -.12)): B.box(wood('#a5764a'), (x, 2.2-hd+(z-h)/rh*hd-.12, z), (.9, .5, .05), (a, 0, r), bevel=.01)
    B.box(brick('#a9735c', '#8d5a48', w=.3, h=.14), (1.8, 2.9, h+rh+.1), (.6, .6, 1.6)); fr = wood('#4a2c1a'); [B.box(fr, (q*.78, -.12, 1.32), (.17, .3, 2.7)) for q in (-1, 1)]; B.box(fr, (0, -.12, 2.68), (1.8, .32, .2)); B.box(brick('#8f887c', '#77705f'), (0, -.75, .06), (2.2, 1.1, .16), bevel=.04)
    for x, c in ((-1.5, '#ffd34d'), (-1.95, '#ff8fb0')): B.lathe(plain('#b5613c', .8), [(0, 0), (.16, 0), (.2, .28), (.17, .28), (0, .22)], (x, -.75, 0)); [B.cyl(plain('#4f8f3c', .9), (x, -.75, .42), .015, .35)]; flower(B, x, -.78, .62, c, .09)
    B.box(grass(), (0, -1, -.09), (60, 60, .1), bevel=0); B.box(cobble(), (0, -6.4, -.05), (60, 5.2, .1), bevel=0); B.box(cobble(), (0, -2.5, -.048), (1.9, 3.4, .1), bevel=0); B.done(loc=(RX, 0, 0))
    B = Batch('rd'); B.box(planks('#a8483a', .2, 'x'), (.66, 0, 1.26), (1.32, .1, 2.5)); B.ball(plain('#d9b65a', .3, .9), (1.16, -.1, 1.1), .06, sub=2); st.props['rdoor'] = B.done()
    for x, y, w_, r_, sh, s_ in ((-7.2, 2.6, '#efe3c8', '#a8553d', '#3f6f8f', 71), (7.2, 2.6, '#f3d9a8', '#7f4a3a', '#5a8a4f', 72), (-14, 2.8, '#e6cfc0', '#5f6f7f', '#a8463c', 73), (14, 2.8, '#dfe6d6', '#94503a', '#d9a13f', 74)): h_ = house(f'n{s_}', 5.6, 5.2, w_, r_, sh, '#7a3b26', seed=s_); h_.location = (RX+x, y, 0)
    for i, (x, y) in enumerate(((-3.9, -1.6), (4.1, -1.4), (-10.6, -1.6), (10.6, -1.6), (-3, 9), (3.5, 10), (0, 12), (9, 10), (-9, 10))): t = tree(seed=i+90, pine=i == 1); t.location = (RX+x, y, 0); t.scale = (1.0 if i < 4 else 1.5,)*3
    for x in (-5.6, 5.6): l = lamp_post(); l.location = (RX+x, -3.6, 0)
WX0, WX1, WZ0, WZ1 = .6, 2.4, 1.1, 2.5; WCX = 1.5
def kitch(st):
    B = Batch('kr'); wl = plaster('#c3d6dc'); fl = planks('#a07a56', .3, 'x'); bm = wood('#6b4a30'); lo = planks('#8fa9b0', .25, 'xy'); H = 3.3
    B.box(fl, (0, -3, -.05), (7.2, 12.4, .1), bevel=0); B.box(plain('#e9e2d2', .9), (0, -3, H+.05), (7.2, 12.4, .1), bevel=0)
    for x0, x1, z0, z1 in ((-3.5, -2.0, 0, H), (-.6, WX0, 0, H), (-2.0, -.6, 2.5, H), (WX1, 3.5, 0, H), (WX0, WX1, 0, WZ0), (WX0, WX1, WZ1, H)): B.box(wl, ((x0+x1)/2, 3.05, (z0+z1)/2), (x1-x0, .2, z1-z0), bevel=0)
    [B.box(wl, (q*3.55, -3, H/2), (.1, 12.4, H), bevel=0) for q in (-1, 1)]; B.box(wl, (0, -9.1, H/2), (7.2, .1, H), bevel=0)
    for x0, x1 in ((-3.5, -2.0), (-.6, 3.5)): B.box(lo, ((x0+x1)/2, 2.93, .5), (x1-x0, .05, 1.), bevel=0); B.box(bm, ((x0+x1)/2, 2.9, 1.02), (x1-x0, .08, .07))
    [B.box(bm, (x, 3.0, 1.27), (.13, .34, 2.55)) for x in (-2.05, -.55)]; B.box(bm, (-1.3, 3.0, 2.56), (1.65, .34, .14)); [B.box(bm, (x, 3.05, 1.8), (.1, .3, 1.6)) for x in (WX0, WX1)]; [B.box(bm, (WCX, 3.05, z), (2.0, .32, .1)) for z in (WZ0, WZ1)]
    # drawing by the sister, clock, shelf with one tin
    for x, z, c in ((-.1, 1.9, '#ffd34d'), (2.95, 1.9, '#ff8fb0')): B.box(plain('#ffffff', .8), (x, 2.93, z), (.5, .015, .4), (0, .07, 0), bevel=0); flower(B, x, 2.92, z, c, .06) if 0 else B.ball(plain(c, .7), (x-.05, 2.92, z+.03), .08, (1, .08, 1), sub=2); B.box(plain('#4f8f3c', .8), (x+.1, 2.92, z-.05), (.04, .01, .16), bevel=0)
    # fridge on the left wall, open and empty
    f = plain('#eef0ec', .35); fi = plain('#ffffff', .5); fx, fy = -2.95, .7
    B.box(f, (-3.4, fy, 1.3), (.1, 1.4, 2.6), bevel=.02); [B.box(f, (fx, fy+q*.7, 1.3), (1.0, .1, 2.6), bevel=.03) for q in (-1, 1)]; [B.box(f, (fx, fy, z), (1.0, 1.5, .1), bevel=.03) for z in (.08, 1.78, 2.6)]; B.box(glow('fri', '#e6f4ff', .55), (-3.33, fy, .95), (.02, 1.3, 1.6), bevel=0); [B.box(plain('#cfe0ea', .2, .3), (fx-.02, fy, z), (.8, 1.3, .035), bevel=.008) for z in (.55, .95, 1.35)]; B.box(f, (-2.47, fy, 2.2), (.08, 1.42, .74), bevel=.03); B.box(plain('#b9c2c8', .25, .9), (-2.4, fy+.5, 2.1), (.05, .06, .4), bevel=.02)
    a = .55; B.box(f, (-2.45+math.sin(a)*.72+.0, fy-.72-math.cos(a)*.0-.36, .95), (1.38, .09, 1.66), (0, 0, -.5), bevel=.03); [B.box(plain('#cfe0ea', .2, .3), (-1.98, fy-1.0, z), (1.1, .18, .16), (0, 0, -.5), bevel=.02) for z in (.6, 1.1)]
    # counter and sink on the right wall
    B.box(planks('#9ab2a6', .3, 'y'), (3.0, .9, .5), (.9, 3.2, 1.0), bevel=.02); B.box(plain('#d9d2c2', .5), (2.98, .9, 1.03), (1.0, 3.3, .08), bevel=.02); B.box(plain('#aeb6bc', .25, .9), (2.95, 1.2, 1.06), (.6, .9, .05), bevel=.02); B.cyl(plain('#aeb6bc', .2, .95), (3.3, 1.2, 1.3), .03, .45); B.box(plain('#aeb6bc', .2, .95), (3.15, 1.2, 1.52), (.32, .05, .05), bevel=.015)
    B.cyl(plain('#3f8f8a', .5), (.4, -.1, H-.75), .34, .24, r2=.08); B.ball(glow('bulb', '#ffe2b0', 8), (.4, -.1, H-.9), .08, sub=2); B.cyl(plain('#2b2b30', .5), (.4, -.1, H-.3), .012, .7)
    B.box(plain('#c07a5a', .95, grain=.6), (.4, -.4, .02), (3.2, 2.6, .03), bevel=.01); B.box(plain('#ead9b8', .95, grain=.6), (.4, -.4, .026), (2.8, 2.2, .03), bevel=.01)
    # table
    tw = wood('#a5764a'); B.box(tw, (.4, .0, 1.02), (2.2, 1.2, .09), bevel=.03, seg=3); [B.box(tw, (.4+q*.95, r*.45, .5), (.11, .11, 1.0), bevel=.02) for q in (-1, 1) for r in (-1, 1)]
    B.done(loc=(QX, 0, 0)); B = Batch('kro'); B.box(grass(), (0, 11, -.08), (40, 16, .1), bevel=0); sb = brick('#b9a58a', '#9c8870')
    for x0, x1, z0, z1 in ((-3.7, -2.1, 0, 3.6), (-.5, WX0-.05, 0, 3.6), (-2.1, -.5, 2.6, 3.6), (WX1+.05, 3.7, 0, 3.6), (WX0-.05, WX1+.05, 0, WZ0-.05), (WX0-.05, WX1+.05, WZ1+.05, 3.6)): B.box(sb, ((x0+x1)/2, 3.25, (z0+z1)/2), (x1-x0, .18, z1-z0), bevel=0)
    B.done(loc=(QX, 0, 0)); 
    for i, x in enumerate((-7, -2.5, 4.8, 9)): t = tree(seed=140+i); t.location = (QX+x, 10+(i % 2)*2, 0); t.scale = (1.2,)*3
    for i in range(3): B = Batch('ch'); m = wood('#8a5a35'); B.box(m, (0, 0, .63), (.66, .6, .08), bevel=.02); [B.box(m, (q*.27, r*.24, .3), (.08, .08, .62)) for q in (-1, 1) for r in (-1, 1)]; [B.box(m, (q*.27, .27, 1.0), (.08, .08, .75)) for q in (-1, 1)]; [B.box(m, (0, .27, z), (.56, .05, .13)) for z in (1.0, 1.28)]; st.props[f'qc{i}'] = B.done()
    B = Batch('plate'); B.lathe(plain('#f5f7fa', .25), [(0, 0), (.2, .0), (.36, .04), (.37, .055), (.22, .025), (0, .02)]); st.props['plate'] = B.done()
def stall(st):
    """hot sauce stall in the square"""
    B = Batch('stall'); w = planks('#9a6237', .25, 'x'); B.box(w, (0, 0, .5), (2.6, .9, 1.0), bevel=.02); B.box(wood('#7a4a2a'), (0, -.02, 1.03), (2.8, 1.05, .08), bevel=.02); [B.box(wood('#7a4a2a'), (q*1.25, .35, 1.6), (.1, .1, 3.2)) for q in (-1, 1)]
    for i in range(8): B.box(plain('#d8353f' if i % 2 else '#ffd23c', .85), (-1.22+i*.35, -.05, 3.05), (.35, 1.5, .06), (.3, 0, 0), bevel=0); B.cyl(plain('#d8353f' if i % 2 else '#ffd23c', .85), (-1.22+i*.35, -.77, 2.82), .175, .05, (pi/2, 0, 0), n=16)
    B.box(wood('#6b4529'), (0, -.5, .55), (1.9, .06, .55), bevel=.02); st.props['stall'] = o = B.done(); text('HOT SAUCE', .27, '#ffd23c', (0, -.545, .55), parent=o, extrude=.005)
    B = Batch('sbot'); r = plain('#c2160a', .1)
    for i, x in enumerate((-1.1, -.82, .82, 1.1)): B.lathe(plain(('#e8902a', '#59a83c', '#e8902a', '#59a83c')[i], .1), [(0, 0), (.09, 0), (.1, .03), (.1, .28), (.04, .38), (.035, .46), (0, .46)], (x, .1, 1.07)); B.cyl(plain('#1f1a1c', .4), (x, .1, 1.56), .042, .08)
    st.props['sbot'] = B.done()
S = None
# ------------------------------------------------------------ moods and helpers
def incaf(k=1., e=.3): S.mood('in', 0, exp=e-.28, win=.25, lamp=.3); S.Lt('top', 330*k, C((0, -.5, 5.0))); S.lights['top'].rotation_euler = (0, 0, 0); S.Lt('key', 230*k, C((-2.4, -6.2, 3.6))); S.lights['key'].rotation_euler = (1.05, 0, -.35); S.Lt('winl', 150*k, C((5.3, 5.6, 3.0))); S.lights['winl'].rotation_euler = (-1.2, 0, 0)
def inhall(y=0., k=1.): S.mood('in', 0, exp=.3, win=.25, lamp=.3); S.Lt('top', 330*k, L((0, y+2, 4.1))); S.lights['top'].rotation_euler = (0, 0, 0); S.Lt('key', 170*k, L((-1.2, y-6.5, 3.2))); S.lights['key'].rotation_euler = (1.15, 0, -.2)
def inkit(k=1., e=.4, warm=1.): S.mood('sunset', 0, exp=e, win=.25, lamp=.3); S.Lt('key', 95*k, Q((-1.6, -4.4, 2.9))); S.lights['key'].rotation_euler = (1.0, 0, -.35); S.Lt('hang', 70*k*warm, Q((.4, -.1, 2.25))); S.Lt('winl', 110*k, Q((1.5, 3.7, 2.6))); S.lights['winl'].rotation_euler = (-1.15, 0, 0); S.Lt('fr', 26*k, Q((-2.3, .7, 1.4))); S.lights['fr'].rotation_euler = (0, 1.45, 0)
def day(e=.2): S.mood('day', 4.6, (1, .93, .8), (.9, 0, .55), .8, (.75, .86, 1), exp=e, win=.25, lamp=.3)
def eve(e=.18): S.mood('sunset', 4.2, (1, .72, .46), (1.12, 0, .62), .85, (.72, .78, 1), exp=e, win=.9, lamp=2.)
def P(n):
    a = S.P(n); a.root.rotation_euler = (0, 0, 0); return a
def upd(): bpy.context.view_layer.update()
def hand(a, side): upd(); return a.J[side][4].matrix_world.translation.copy()
def carry(pr, a, side='r', yaw=0., sc=1., dz=-.04): p = hand(a, side); S.O(pr, (p.x, p.y, p.z+dz), (0, 0, yaw), sc)
def onback(a, yaw):
    upd(); p = a.torso.matrix_world @ Vector((0, .24, .52)); S.O('bag', tuple(p), (a.torso.rotation_euler[0], 0, yaw), a.scale*.98)
def both(a, dz=0., out=.0):
    p = (hand(a, 'l')+hand(a, 'r'))/2; return Vector((p.x, p.y, p.z+dz))
def headpt(a, x=0, y=0, z=.4): upd(); return a.head.matrix_world @ Vector((x, y, z))
def steam(a, t, k=1., rate=.75):
    for i in range(12):
        u = ((t/rate)+i/6.) % 1.; q = -1 if i % 2 else 1; p = headpt(a, q*(.5+.75*u), .05, .40+.55*u*u); s_ = k*math.sin(pi*min(1, u*1.05))*(1.0+.9*u); S.O(f'st{i}', tuple(p), (0, 0, i+t), max(.001, s_))
BACK = [('max', -4.8, 4.05), ('kid3', -3.9, 4.05), ('x1', -3.0, 4.05), ('kid4', 3.2, 4.05), ('x2', 4.1, 4.05), ('x5', 5.0, 4.05), ('x6', -4.4, 1.95), ('x8', -3.4, 1.95), ('x9', 3.7, 1.95), ('x4', 4.7, 1.95)]
def crowd(t, look=None, skip=(), calm=1.):
    for i, (n, x, y) in enumerate(BACK):
        if n in skip: continue
        a = P(n); f = y > 3; a.at(CX+x, y, 0 if f else pi, .04); yw = 0
        if look is not None and f: yw = max(-1.1, min(1.1, math.atan2(look[0]-x, -(look[1]-y)) if look[1] < y else 0))
        elif not f: yw = .5*math.sin(i*2+t*.7)
        a.sit(t, i, head=(.05, yw*.8, 0), ls=(.9+.12*math.sin(t*3+i), .02), rs=(.9+.15*math.sin(t*3.6+i*2), .02), le=.75, re=.75)
        if f: a.talk(t+i*.37, look is None and (int(t*1.3+i) % 3 == 0), 'smile' if look is None else 'flat', 'open' if look is None else 'wide')
def finnsit(t, x=1.3, **kw): f = P('finn'); f.at(CX+x, .95, 0, .06); kw.setdefault('ls', (1.0, .0)); kw.setdefault('rs', (1.0, .0)); kw.setdefault('le', .75); kw.setdefault('re', .75); f.sit(t, **kw); return f
LBX = 1.86
def steal(t, k, away=False):
    """Rocco stands at the end of the table; k 0..1 reaches the handle, then lifts"""
    r = P('rocco'); g = seg(k, 0, .5); up = seg(k, .62, 1.); r.at(CX+2.92-.0*up, .86, -pi/2+.42); r.pose(ls=(1.12*g+.35*up, -.05), le=.06, rs=(.05, .06), re=.1, head=(.22*g-.05*up, -.15, 0), lean=.10*g-.05*up); r.face('stern', 'flat', -.12)
    if k < .5: S.O('lb', C((LBX, .1, 1.65)), (0, 0, .15))
    else:
        p = hand(r, 'l'); q = Vector(C((LBX, .1, 1.65))); u = seg(k, .5, .62); S.O('lb', tuple(q.lerp(p, u)), (0, 0, .15-.3*u), 1.)
    return r

# ------------------------------------------------------------ shots
def s_steal(t, T):
    incaf(); crowd(t, (2.4, .5)); k = seg(t, .35, 1.75, clamp); steal(t, k); g = seg(t, 1.0, 1.35)
    f = finnsit(t, head=(-.12*g, .62*g, 0), ls=(1.0+.55*g, .0), rs=(1.0+.3*g, .1)); f.face('open' if t < .75 else 'wide', 'smile' if t < .75 else 'o', .1*g, .05*g)
    S.cam_(t/T, C((1.95, -5.5, 1.75)), C((1.98, .6, 1.68)), C((1.95, -4.7, 1.85)), C((2.05, .6, 1.78)), lens=33)
def pourset(t0, t, full=False):
    S.mood('in', 0, exp=.35, win=.25, lamp=.3); S.O('ptab', PK((0, 0, 0))); S.Lt('key', 120, PK((-2.2, -3.2, 3.4))); S.lights['key'].rotation_euler = (.85, 0, -.6); S.Lt('top', 60, PK((1.5, 1.8, 3.8))); S.lights['top'].rotation_euler = (-.4, .4, 0)
def pour(t, a, h=2.05):
    """bottle tipped over the sandwich"""
    w = .05*math.sin(t*22); S.O('hot', PK((.72, -.30, h+.12+w)), (0, -2.45, 0), 1.2); m = Vector((.72, -.30, h+.12+w))+Vector((math.sin(-2.45)*.72*1.2, 0, math.cos(-2.45)*.72*1.2)); g = seg(t, a, a+.16, clamp); z1 = 1.40; ln = (m.z-z1)*g; S.O('pour', PK((m.x, m.y, m.z)), (0, 0, 0), (1+.25*math.sin(t*31), 1, max(.001, ln))); return g
def pkfinn(t, **kw): f = P('finn'); f.at(PX-.35, 1.05, .12, .28).idle(t, amp=.4, **kw); return f
def kitback(): pass
def s_pour(t, T):
    pourset(0, t); f = pkfinn(t, head=(.22, 0, .05), rs=(.5, .1), ls=(1.75, .05), re=.6, le=.35); f.face('open', 'grin', -.22, -.02); S.O('sandh' if t > .55 else 'sand', PK((.22, -.32, 1.135)), (0, 0, .25), 1.35); g = pour(t, .2); S.O('pud', PK((.24, -.32, 1.54)), (0, 0, t), (.75*seg(t, .4, 1.3)+.001,)*2+(.9,))
    S.cam_(t/T, PK((.0, -3.6, 2.1)), PK((.08, .1, 1.78)), PK((.05, -3.1, 2.15)), PK((.08, .1, 1.8)), lens=33)
def s_red0(t, T):
    inkit(1.05); redden(1); f = P('finn'); sh = .02*math.sin(t*40); f.at(QX+.35, -1.5, .0).pose(ls=(2.3+.3*math.sin(t*17), .55), rs=(2.3-.3*math.sin(t*17), .55), le=.6, re=.6, head=(-.12+sh, .25*math.sin(t*9), sh)); f.face('wide', 'talk' if int(t*8) % 2 else 'o', .25, .09); steam(f, t+1, 1.25, .6)
    for i in range(7): u = (t*1.6+i/7.) % 1.; q = -1 if i % 2 else 1; p = headpt(f, q*(.30+.75*u), -.35, .62+.9*u-1.5*u*u); S.O(f'dr{i}', tuple(p), (0, q*.7, 0), 1.1*(1-u*.5))
    S.cam_(t/T, Q((.35, -5.0, 1.95)), Q((.35, -1.5, 1.80)), Q((.35, -4.0, 2.0)), Q((.35, -1.5, 1.92)), lens=36, shake=.05)
def s_rocco(t, T):
    y = 5.2-t*1.55; inhall(y); r = P('rocco'); r.at(LX, y, 0).walk(t, 1.05, stride=.5, arms=.4, head=(.04, 0, 0)); r.face('stern', 'flat', -.14); onback(r, 0)
    for i, (n, x, yy) in enumerate((('lily', -1.55, 3.1), ('kid4', 1.55, 2.6), ('twin1', -1.6, 1.7), ('max', 1.6, 4.4))): a = P(n); hy = math.atan2(-x, -(y-yy))*.0; q = 1 if x < 0 else -1; a.at(LX+x, yy, q*.75).idle(t, i, amp=.5, ls=(1.0, -.2), rs=(1.0, -.2), le=1.4, re=1.4, head=(-.2, q*max(-.7, min(.7, (y-yy)*-.35+.3)), 0)); a.face('wide', 'worry' if i % 2 else 'o', .2, .04)
    S.cam_(t/T, L((.25, y-5.6, .62)), L((0, y, 1.85)), L((.12, y-4.4+t*0, .6)), L((0, y, 2.0)), lens=31)
def s_alone(t, T):
    incaf(); crowd(t); r = P('rocco'); r.at(CX+.0, .98, 0, -.16).sit(t, head=(.32, 0, 0), ls=(1.05, -.1), rs=(1.05, -.1), le=.75, re=.75); r.face('down' if t < 1.3 else 'sad', 'flat', .15); S.cam_(t/T, C((0, -5.6, 2.35)), C((0, .9, 1.55)), C((0, -6.7, 2.75)), C((0, 1.2, 1.55)), lens=31)
def s_took(t, T):
    incaf()
    if t < 1.0:   # walks up
        u = t; crowd(t, (3.0, .5)); r = P('rocco'); x = lerp(5.6, 2.95, clamp(t/1.0)); r.at(CX+x, .1, -pi/2+.25).walk(t, 1.3, head=(.1, 0, 0)); r.face('stern', 'flat', -.12); f = finnsit(t, head=(-.08, .55, 0)); f.face('open', 'worry', .2); S.O('lb', C((LBX, .1, 1.65)), (0, 0, .15)); S.cam_(t/1.0, C((2.6, -5.6, 1.9)), C((2.6, .6, 1.65)), C((2.45, -5.4, 1.9)), C((2.4, .6, 1.65)), lens=33)
    elif t < 2.85:
        q = t-1.0; crowd(t, (3.0, .5)); k = lerp(.25, 1., clamp(q/1.45)); steal(t, k); f = finnsit(t, head=(.1-.2*seg(q, .8, 1.1), .5, 0), rs=(1.0, .1)); f.face('open', 'flat', .2); S.cam_(q/1.85, C((1.55, -2.7, 2.0)), C((2.0, .35, 1.62)), C((1.7, -2.6, 2.05)), C((2.2, .4, 1.85)), lens=36)
    else:
        q = t-2.85; crowd(t, (3.0, -2)); r = P('rocco'); y = lerp(-1.6, -3.0, q/(T-2.85)); r.at(CX+.95, y, .12).walk(t, 1.2, ls=(.12, .06), le=.05); r.face('stern', 'flat', -.1); carry('lb', r, 'l', .12); f = finnsit(t, x=.1, head=(-.05, .3, 0), ls=(1.6, .15), rs=(1.6, .15), le=.3, re=.3); f.face('sad', 'worry', .3); S.cam_(q/(T-2.85), C((.45, -7.1, 1.85)), C((.55, .0, 1.55)), C((.45, -7.2, 1.85)), C((.55, .0, 1.55)), lens=32)
def s_word(t, T):
    inhall(0); r = P('rocco'); r.at(LX, 0, 0).idle(t, amp=.3, head=(.06, 0, 0)); r.face('closed' if .85 < t < .97 else 'stern', 'flat', -.16); S.cam_(t/T, L((.1, -3.3, 2.35)), L((0, 0, 2.62)), L((.05, -2.5, 2.4)), L((0, 0, 2.66)), lens=39)
def s_days(t, T):
    cut = (0, 1.2, 2.1); i = 2 if t >= cut[2] else (1 if t >= cut[1] else 0); q = t-cut[i]; incaf(); crowd(t+i*3, None); S.O('b'+('MONDAY', 'TUESDAY', 'WEDNESDAY')[i], C((.4, 5.83, 3.62))); k = lerp(.35, 1., clamp(q/.62)); r = steal(q, k); g = seg(q, .25, .5)
    f = finnsit(t, x=.75, head=((-.05, .12, .30)[i], (.5, .35, 0.)[i], (0, .12, 0)[i]), ls=((1.2, 1.0, 1.35)[i], (.05, 0, -.42)[i]), rs=((1.2, 1.0, 1.35)[i], (.05, 0, -.42)[i]), le=(.5, .75, 1.35)[i], re=(.5, .75, 1.35)[i]); f.face(('wide', 'sad', 'stern')[i], ('o', 'flat', 'worry')[i], (.15, .25, -.22)[i], (.06, 0, -.02)[i])
    S.cam_(q/.95, C((1.0, -6.9, 1.75)), C((1.05, .6, 2.05)), C((1.05, -6.6, 1.8)), C((1.05, .6, 2.05)), lens=32)
def s_bottle(t, T):
    day(.2); S.O('stall', (0, -3.2, 0)); S.O('sbot', (0, -3.2, 0)); b = P('farmer'); b.at(.35, -2.35, 0).idle(t, amp=.6, ls=(1.5, .5), rs=(1.5, .5), le=.9, re=.9, head=(-.15, -.2, 0)); b.face('wide', 'worry', .25, .06)
    if t < 1.45:
        f = P('finn'); f.at(-.55, -5.1, pi-.35).idle(t, amp=.4, ls=(1.4, .1), rs=(.1, .05), le=.3, head=(-.15, 0, 0)); S.O('hot', (.0, -3.45, 1.07), (0, 0, .1), 1.5); S.cam_(t/1.45, (.9, -8.7, 1.9), (0, -3.3, 1.75), (.7, -7.7, 1.85), (0, -3.3, 1.7), lens=33)
    else:
        q = t-1.45; b.root.location = (.75, -1.9, 0); S.O('hot', (0, -4.6, lerp(1.15, 1.42, ease(q/1.0))), (0, 0, .5*math.sin(q*1.7)-.15), 1.9); S.cam_(q/(T-1.45), (.25, -7.9, 1.55), (0, -4.6, 1.78), (.05, -6.9, 1.85), (0, -4.6, 1.95), lens=40, dof=(0, -4.9, 1.8), f=2.8)
def s_entire(t, T):
    pourset(0, t); f = pkfinn(t, head=(.12+.05*math.sin(t*9)*(t > 1.6), .05, .10), rs=(.5, .1), ls=(1.75, .05), re=.6, le=.35); f.face('open' if t < 1.65 else 'happy', 'smile' if t < 1.65 else 'grin', -.28, -.02); S.O('sandh', PK((.22, -.32, 1.135)), (0, 0, .25), 1.35); pour(t+3, 0, 2.05+.12*abs(math.sin(t*7))); S.O('pud', PK((.24, -.32, 1.54)), (0, 0, t), (lerp(.8, 1.25, t/T),)*2+(1.1,)); 
    for i in range(6): a = i*1.05+.4; u = seg(t, .2+i*.18, 1.0+i*.22); S.O(f'drip' if i == 0 else 'drip', PK((.22+.36*math.cos(a), -.32+.36*math.sin(a), lerp(1.5, 1.25, u)))) if i == 0 else None
    S.cam_(t/T, PK((.35, -2.7, 2.35)), PK((-.02, .2, 1.85)), PK((.1, -3.1, 2.1)), PK((0, .3, 1.98)), lens=34)
def s_follow(t, T):
    y = 6.+t*1.3; inhall(3); r = P('rocco'); r.at(LX+.35, y, pi).walk(t, 1.1, ls=(.1, .05), le=.05); onback(r, pi); carry('lb', r, 'l', pi); f = P('finn')
    if t < 1.75: pk = seg(t, .25, .6, back); f.at(LX-1.85+.62*pk, 1.2, pi-.35).idle(t, amp=.3, ls=(1.2, .2), rs=(1.2, .2), le=1.4, re=1.4, lean=.1, head=(0, -.15, 0)); S.cam_(t/1.75, L((.5, -3.6, 1.85)), L((-.1, 3, 1.6)), L((.4, -3.0, 1.85)), L((-.1, 3, 1.6)), lens=32)
    else: q = t-1.75; r.root.location = (LX, 9, 0); f.at(LX-.55, 3.2-q*.0, .25).idle(t, amp=.5, ls=(1.35, -.42), rs=(1.35, -.42), le=1.3+.12*math.sin(t*9), re=1.3-.12*math.sin(t*9), head=(.1, .1, .08)); f.face('open' if q < .8 else 'happy', 'grin', -.25, -.01); S.cam_(q/(T-1.75), L((-.2, -.6, 1.75)), L((-.45, 3.2, 1.72)), L((-.3, .1, 1.78)), L((-.5, 3.2, 1.78)), lens=38)
def s_lockers(t, T):
    y = 9.0-t*1.9; inhall(y); r = P('rocco'); r.at(LX+.45, y, 0).walk(t, 1.2, ls=(.1, .05), le=.05); r.face('stern', 'flat', -.1); onback(r, 0); carry('lb', r, 'l', 0); f = P('finn'); f.at(LX-.85, y+2.9, .05).walk(t+.3, 2.0, stride=.42, lean=.25, ls=(1.2, .1), rs=(1.2, .1), le=1.5, re=1.5, head=(-.15, .1*math.sin(t*6), 0)); f.face('open', 'smile', -.2); S.cam_(t/T, L((-.35, y-4.6, 1.5)), L((-.12, y+1, 1.65)), L((-.35, y-4.6, 1.5)), L((-.12, y+1, 1.65)), lens=30)
def s_play(t, T):
    day(); x = -13.2+t*2.1; r = P('rocco'); r.at(YX+x+1.3, -1.0, pi/2).walk(t, 1.25, ls=(.1, .05), le=.05); r.face('stern', 'flat', -.1); onback(r, pi/2); carry('lb', r, 'l', pi/2); f = P('finn'); f.at(YX+x-1.15, -.5, pi/2).walk(t+.2, 2.2, stride=.4, lean=.3, ls=(1.2, .1), rs=(1.2, .1), le=1.5, re=1.5); f.face('open', 'smile', -.2)
    S.cam_(t/T, Y((x+.2, -8.3, 1.9)), Y((x+.1, .5, 1.7)), Y((x+.2, -8.1, 1.9)), Y((x+.1, .5, 1.7)), lens=33)
def steps(t, **kw): r = P('rocco'); r.at(YX, 3.5, 0, -.52).sit(t, **kw); r.face('open', 'flat', -.02); return r
def s_sat(t, T):
    day(); 
    r = steps(t, head=(.25*seg(t, .3, 1.0), 0, 0), ls=(1.0, -.1), rs=(1.0, -.1), le=.7, re=.7, lean=.08); r.face('down' if t > .9 else 'open', 'flat', .12); S.O('lb', Y((1.35, 3.0, .92)), (0, 0, .35)); S.O('bag', Y((-1.25, 3.3, .75)), (0, 0, pi-.4), .95)
    S.cam_(t/T, Y((.9, -2.9, 1.5)), Y((0, 3.6, 1.35)), Y((.5, -5.6, 2.0)), Y((0, 3.8, 1.7)), lens=33)
def lap(r, t): return Y((0, 2.62, .98))
def s_open(t, T):
    day(); up = seg(t, 1.35, 2.0); r = steps(t, head=(.42-.17*up, 0, 0), ls=(lerp(1.0, 1.02, up), -.22), rs=(lerp(1.0, 1.02, up), -.22), le=lerp(.55, .62, up), re=lerp(.55, .62, up), lean=.1); r.face('down', 'flat', .12); o = Y((0, 2.62, .56)); S.O('lbo', o, (0, 0, pi/2), 1.0)
    p = both(r); a = Vector(Y((0, 2.62, .64))); b = Vector((p.x, p.y-.12, p.z+.02)); S.O('sandh', tuple(a.lerp(b, up)), (.45*up, 0, .1), 1.05)
    S.cam_(t/T, Y((1.0, -.1, 2.35)), Y((0, 2.95, 1.12)), Y((.55, -.9, 1.95)), Y((0, 3.1, 1.42)), lens=33)
def peek(t, dx=0.): f = P('finn'); f.at(YX-3.35+dx, 4.65-.0, .55, .0).idle(t, amp=.3, ls=(2.0, .1), rs=(2.0, .1), le=1.5, re=1.5); return f
def s_noteat(t, T):
    day(); up = seg(t, .05, .4, back); f = peek(t); f.root.location = (YX-3.1, 4.62, -.55+.62*up); f.root.rotation_euler = (0, 0, .35); f.idle(t, amp=.3, ls=(1.6, .1), rs=(1.6, .1), le=1.2, re=1.2, head=(.0, .25, .16*seg(t, .6, .9))); f.face('open' if t < .7 else 'wide', 'grin' if t < .55 else 'o', -.15 if t < .55 else .12, .03); S.cam_(t/T, Y((-2.6, .1, 1.9)), Y((-3.05, 4.4, 1.72)), Y((-2.7, .6, 1.95)), Y((-3.05, 4.4, 1.78)), lens=36)
def s_wrap(t, T):
    day()
    if t < 1.95:
        w = math.sin(t*7); r = steps(t, head=(.42, 0, .05), ls=(1.08+.05*w, -.28), rs=(1.08-.05*w, -.28), le=.62, re=.62, lean=.12); r.face('down', 'smile' if t > .9 else 'flat', .1); p = Y((0, 2.60, .72)); k = seg(t, .15, 1.1)
        if t < .42: S.O('sandh', p, (0, 0, .1), 1.0)
        S.O('wr', p, (0, 0, .12), (1., 1., max(.12, back(k)))) if t >= .25 else None
        S.cam_(t/1.95, Y((.7, -.2, 2.1)), Y((0, 2.95, 1.25)), Y((.45, .1, 2.05)), Y((0, 2.95, 1.25)), lens=33)
    else:
        q = t-1.95; k = seg(q, .1, .85); r = steps(t, head=(.3, -.75, 0), ls=(1.1, -.55), rs=(1.0, .45), le=.5, re=.4, lean=.1); r.face('down', 'flat', .1); b = (-1.12, 2.72, .62); S.O('bag', Y(b), (0, 0, pi), 1.0); a = Vector(Y((0, 2.5, .85))); m = Vector(Y((-1.05, 2.5, 1.55))); e = Vector(Y((-1.12, 2.55, .72))); p = a.lerp(m, clamp(k*2)) if k < .5 else m.lerp(e, clamp(k*2-1)); S.O('wr', tuple(p), (0, 0, .1), .9*(1-.25*seg(k, .6, 1.)))
        S.cam_(q/(T-1.95), Y((.2, -.9, 1.95)), Y((-.45, 2.95, 1.25)), Y((-.15, -.5, 1.9)), Y((-.55, 2.95, 1.2)), lens=33)
def s_who(t, T):
    day(); f = peek(t); f.root.location = (YX-3.1, 4.62, .07); f.root.rotation_euler = (0, 0, .1); g = seg(t, .9, 1.2); f.idle(t, amp=.4, ls=(1.6, .1), rs=(2.3*g+1.4*(1-g), -.15*g+.1), le=1.2, re=1.9, head=(.05, -.1+.2*g, .16*g)); f.face('open' if t < .85 else ('wide' if t < 1.35 else 'up'), 'flat' if t < .85 else 'o', .1, .05*g); S.cam_(t/T, Y((-2.9, .7, 1.95)), Y((-3.1, 4.5, 1.86)), Y((-3.0, 1.55, 1.95)), Y((-3.1, 4.5, 1.95)), lens=38)
def s_home(t, T):
    eve(); y = -1.5-t*1.25; r = P('rocco'); r.at(.75, y-1.6, .0).walk(t, 1.1, head=(.05, 0, 0)); r.face('open', 'flat', -.02); onback(r, 0); f = P('finn'); f.at(-1.2, y+1.7, .05).walk(t+.3, 1.7, stride=.45, lean=.2, ls=(1.1, .1), rs=(1.1, .1), le=1.4, re=1.4, head=(-.1, .2*math.sin(t*3), 0)); f.face('open', 'flat', -.05); S.cam_(t/T, (-.2, y-7.2, 1.55), (0, y, 1.7), (-.2, y-7.2, 1.55), (0, y, 1.7), lens=31)
def hdoor(o): S.O('rdoor', R_((-.66, .1, .12)), (0, 0, 1.75*o))
def mimirun(t, **kw): m = P('mimi'); return m
def s_girl(t, T):
    eve(); hdoor(seg(t, .15, .5, eout)); u = seg(t, .35, 2.3, clamp); m = P('mimi'); m.at(RX+.05, lerp(1.2, -3.9, u), 0, .14*(1-seg(u, .3, .4))).walk(t, 2.6, run=True, ls=(2.6, .4), rs=(2.6, .4), le=.2, re=.2); m.face('happy', 'grin'); r = P('rocco'); r.at(RX+1.0, -5.9, pi+.12).idle(t, amp=.3); onback(r, pi+.12); S.cam_(t/T, R_((-.7, -9.9, 1.35)), R_((.15, -1, 1.45)), R_((-.5, -9.0, 1.15)), R_((.2, -2, 1.3)), lens=33)
def s_day(t, T):
    eve(); hdoor(1); h = abs(math.sin(t*7.5)); m = P('mimi'); m.at(RX, -4.4, 0, .30*h).pose(ls=(2.5, .3), rs=(2.5, .3), le=.25, re=.25, head=(-.3, 0, .1*math.sin(t*7.5)), lk=.7*h, rk=.7*h); m.talk(t, S.spk(53.2, 55.6), 'grin', 'open' if t % 1.1 < .75 else 'happy', -.1, .05); S.cam_(t/T, R_((.35, -8.0, 1.75)), R_((0, -4.4, 1.25)), R_((.2, -7.2, 1.65)), R_((0, -4.4, 1.28)), lens=38)
def s_smile(t, T):
    eve(.22); S.Lt('key', 260, R_((.0, -2.2, 3.0))); S.lights['key'].rotation_euler = (-1.25, 0, .0); r = P('rocco'); r.at(RX+.4, -6.1, pi).idle(t, amp=.4, head=(.22, 0, .05*seg(t, .4, .9))); onback(r, pi); g = t > .42; r.face('stern' if not g else ('open' if t < 1.3 else 'happy'), 'flat' if not g else ('smile' if t < .7 else 'grin'), -.1 if not g else .04, .03*g)
    if t < 1.5: S.cam_(t/1.5, R_((.3, -2.75, 2.35)), R_((.4, -6.1, 2.56)), R_((.35, -3.1, 2.4)), R_((.4, -6.1, 2.58)), lens=38)
    else:
        q = t-1.5; S.lights['key'].data.energy = 0; f = P('finn'); f.at(RX-6.6, -4.6, .5).idle(t, amp=.3, ls=(1.5, .1), rs=(1.5, .1), le=1.3, re=1.3, lean=.1, head=(0, .2, 0)); f.face('wide', 'o', .1, .07); t_ = 0; S.cam_(q/(T-1.5), R_((-5.4, -8.7, 1.8)), R_((-6.5, -4.5, 1.72)), R_((-5.7, -8.0, 1.85)), R_((-6.5, -4.5, 1.8)), lens=38)
def s_always(t, T):
    eve(); hdoor(1); r = P('rocco'); r.at(RX+.72, -4.5, -1.15).pose(ll=1.4, rl=.1, lk=1.5, rk=1.4, hip=-.48, rs=(1.15, -.05), re=.35, ls=(.3, .1), le=.4, head=(.18, -.1, 0)); r.talk(t, S.spk(59.2, 60.5), 'grin', 'open' if t < 1.3 else 'happy', .04, .02); onback(r, -1.15); m = P('mimi'); m.at(RX-.62, -4.7, 1.15).idle(t, amp=.8, ls=(1.4, -.2), rs=(1.4, -.2), le=.9, re=.9, head=(-.35, 0, .05)); m.face('open' if t < 1.4 else 'happy', 'grin', -.05, .05); S.cam_(t/T, R_((.1, -9.0, 1.45)), R_((.12, -4.6, 1.3)), R_((.1, -8.2, 1.45)), R_((.12, -4.6, 1.32)), lens=36)
def table(t, vase=True, chairs=True, plate=True):
    if chairs: S.O('qc0', Q((.0, 1.05, 0))); S.O('qc1', Q((1.95, .1, 0)), (0, 0, -1.35))
    if vase: S.O('vase', Q((.98, .28, 1.065)), (0, 0, 0), .8)
def s_window(t, T):
    inkit(.95); table(t); f = P('finn'); up = seg(t, .05, .45, back); f.at(QX+1.5, 3.85, 0, -.75+.87*up).idle(t, amp=.2, head=(.1, -.3, .04)); f.face('open', 'flat', .08, .03); S.cam_(t/T, Q((1.35, .7, 1.95)), Q((1.5, 3.5, 1.86)), Q((1.4, 1.1, 1.95)), Q((1.5, 3.5, 1.86)), lens=36)
def s_fridge(t, T):
    inkit(.72, .35, .6); table(t); S.Lt('fr', 34, Q((-2.3, .7, 1.4))); m = P('mimi')
    if t < 1.3: m.at(QX-1.35, -.35, -pi/2-.55).idle(t, amp=.3, head=(-.1, 0, 0)); S.cam_(t/1.3, Q((1.75, 3.65, 1.98)), Q((-2.3, .5, 1.35)), Q((1.6, 3.45, 1.95)), Q((-2.4, .5, 1.35)), lens=31)
    else: q = t-1.3; m.root.location = (0, 0, -80); S.cam_(q/(T-1.3), Q((.35, .15, 1.7)), Q((-3.0, .72, 1.12)), Q((-.55, .35, 1.5)), Q((-3.2, .72, 1.05)), lens=30)
def dinner(t):
    inkit(.95, .38, 1.35); table(t); S.O('plate', Q((.0, -.12, 1.067))); m = P('mimi'); m.at(QX+.0, .98, 0, .16); return m
def s_dinner(t, T):
    m = dinner(t); g = seg(t, 1.3, 2.0); m.sit(t, head=(.12, .35*(1-g), 0), ls=(1.3, -.1), rs=(1.3, -.1), le=.6, re=.6); m.face('open' if t < 1.8 else 'happy', 'smile' if t < 1.8 else 'grin', .02, .03); r = P('rocco'); k = seg(t, .7, 1.7); r.at(QX-1.28, .35, .95).pose(ls=(1.0+.1*k, -.15), rs=(1.0+.1*k, -.35), le=.45, re=.45, head=(.3, -.15, 0), lean=.12); r.face('open', 'smile', .08); p = both(r); a = Vector((p.x+.12, p.y-.05, p.z+.02)); b = Vector(Q((.0, -.12, 1.12))); S.O('sandh', tuple(a.lerp(b, k)), (0, 0, .2), .85)
    S.cam_(t/T, Q((-.1, -4.4, 2.15)), Q((-.35, .5, 1.62)), Q((-.05, -3.7, 2.0)), Q((-.3, .5, 1.6)), lens=33)
def s_remember(t, T):
    if t < 1.12:
        m = dinner(t); m.sit(t, head=(.2, 0, 0), ls=(1.1, .1), rs=(1.1, .1), le=.4, re=.4); m.face('open', 'smile'); S.O('sandh', Q((.0, -.12, 1.12)), (0, 0, .2), 1.0); u = seg(t, .35, .95, ein); S.O('drip', Q((.17, -.40, lerp(1.30, 1.10, u))), (0, 0, 0), 1.2); S.cam_(t/1.12, Q((.45, -1.75, 1.62)), Q((0, -.12, 1.24)), Q((.3, -1.3, 1.45)), Q((.02, -.15, 1.24)), lens=38)
    else:
        q = t-1.12; inkit(.95); table(t); f = P('finn'); g = seg(q, .12, .3); f.at(QX+1.5, 3.85, 0, .12).idle(t, amp=.2, head=(.1-.2*g, -.3*(1-g), 0), ls=(2.4*g, .1), rs=(2.4*g, .1), le=1.3, re=1.3); f.face('wide', 'flat' if q < .15 else 'talk', .3*g, .1*g); S.cam_(q/(T-1.12), Q((1.4, .9, 1.95)), Q((1.5, 3.5, 1.86)), Q((1.5, 1.9, 1.98)), Q((1.5, 3.5, 1.95)), lens=36, e=eout)
def s_ran(t, T):
    eve(); hdoor(0); x = lerp(5.4, 1.7, t/T); f = P('finn'); f.at(RX+x, -2.3, -pi/2+.75).walk(t, 3.0, run=True); f.face('wide', 'talk', .3, .08); S.cam_(t/T, R_((x-1.2, -8.0, 1.5)), R_((x-.4, -2, 1.6)), R_((x-1.0, -7.6, 1.5)), R_((x-.4, -2, 1.6)), lens=34, shake=.05)
def s_jump(t, T):
    m = dinner(t); S.Lt('winl', 180, Q((-1.3, 3.8, 1.8))); m.sit(t, head=(-.1, .75, 0), ls=(1.3, .1), rs=(1.3, .1), le=1.0, re=1.0); m.face('wide', 'o', .1, .08); S.O('sandh', Q((.0, -.12, 1.12)), (0, 0, .2), .85); r = P('rocco'); r.at(QX-2.35, .0, 1.2).idle(t, amp=.3, head=(-.1, -.6, 0)); r.face('wide', 'o', .1, .06); u = clamp((t+.05)/.95); f = P('finn'); f.at(QX+lerp(-1.3, -.95, u), lerp(3.4, .9, u), .1, 1.15*math.sin(pi*min(1, u*.94+.04))); f.pose(ls=(2.7, .3), rs=(2.7, .3), le=.15, re=.15, ll=.9, rl=-.6, lk=.6, rk=1.0, lean=.35, head=(-.3, 0, 0)); f.face('wide', 'talk', .25, .1); S.cam_(t/T, Q((.55, -4.3, 1.55)), Q((-.55, 1.2, 1.75)), Q((.45, -3.9, 1.6)), Q((-.5, .9, 1.7)), lens=31, shake=.04)
def s_eat(t, T):
    m = dinner(t); m.sit(t, head=(-.05, .8, 0), ls=(1.3, .1), rs=(1.3, .1), le=1.0, re=1.0); m.face('wide', 'o', .1, .08); r = P('rocco'); r.at(QX-2.3, .5, 1.25).idle(t, amp=.2, head=(-.05, 0, 0)); r.face('wide', 'o', .1, .08); f = P('finn')
    if t < .85: k = seg(t, 0, .3); f.at(QX-.95, -.35, .75).pose(ls=(1.45, -.35), rs=(1.45, -.35), le=.35+.4*k, re=.35+.4*k, lean=.2, head=(0, 0, 0)); f.face('wide', 'talk', .2, .08); p = both(f, .02); b = Vector(Q((.0, -.12, 1.12))); S.O('sandh', tuple(b.lerp(p, k)), (0, 0, .5), .85); S.cam_(t/.85, Q((.1, -4.0, 1.95)), Q((-.45, .2, 1.55)), Q((.0, -3.7, 1.95)), Q((-.5, .1, 1.6)), lens=33)
    else:
        q = t-.85; k = seg(q, .1, .7); f.at(QX-.55, -1.1, .05).pose(ls=(1.75, -.42), rs=(1.75, -.42), le=.95+.25*k, re=.95+.25*k, head=(-.12+.05*math.sin(q*22)*(q > .7), 0, 0)); ch = q > .75; f.face('wide' if q < .8 else 'closed', 'talk' if not ch else ('flat' if int(t*9) % 2 else 'o'), .15, .06)
        if q < .95: p = headpt(f, 0, -.62+.18*k, .20); S.O('sandh', tuple(p), (1.2, 0, 0), .95*(1-.55*seg(q, .45, .95)))
        else: f.pose(ls=(.9, -.1), rs=(.9, -.1), le=1.0, re=1.0, head=(.05*math.sin(q*20), 0, 0))
        S.cam_(q/(T-.85), Q((-.45, -4.3, 1.95)), Q((-.55, -1.1, 1.85)), Q((-.5, -3.6, 2.0)), Q((-.55, -1.1, 1.95)), lens=37)
def s_red(t, T):
    inkit(1.05); table(t); redden(seg(t, .3, 1.0)); f = P('finn'); g = seg(t, 1.35, 1.7); sh = .03*math.sin(t*45)*seg(t, .6, 1.2); f.at(QX-.4, -1.5, 0).pose(ls=(.3+2.0*g, .1+.45*g), rs=(.3+2.0*g, .1+.45*g), le=.3+.3*g, re=.3+.3*g, head=(-.08+sh, sh, sh)); f.face('open' if t < .35 else 'wide', 'flat' if t < .5 else ('worry' if t < 1.35 else 'talk'), .25*seg(t, .4, .9), .09*seg(t, .4, .9))
    if t > 1.2: steam(f, t, 1.3*seg(t, 1.2, 1.5), .55)
    S.cam_(t/T, Q((-.35, -4.9, 1.95)), Q((-.4, -1.5, 1.86)), Q((-.4, -4.3, 2.0)), Q((-.4, -1.5, 1.98)), lens=39, shake=.02+.05*seg(t, 1.2, 1.6))
def s_drink(t, T):
    inkit(1.05); table(t, False); redden(1); f = P('finn'); k = seg(t, .1, .5); f.at(QX-.1, -1.3, .95).pose(ls=(2.0, -.30), rs=(.35, .25), le=.75, re=.5, head=(-.42*k, 0, 0), lean=-.08*k); f.face('closed', 'o', .1, .06); p = headpt(f, 0, -.82, .52); S.O('vasee', tuple(p), (2.15*k, 0, .95), .95); S.O('flw', tuple(headpt(f, .18, -.18, .98)), (.2, 0, .4), 1.25); S.O('flw2', tuple(headpt(f, -.24, -.1, .96)), (.1, 0, 0), 1.2)
    for i in range(7): u = (t*2.0+i/7.) % 1.; p = headpt(f, (.12 if i % 2 else -.14), -.42-.05*u, .16-1.2*u*u); S.O(f'dr{i}', tuple(p), (0, 0, 0), 1.*k)
    if t < 1.2: steam(f, t, .8*(1-seg(t, .6, 1.2)), .6)
    r = P('rocco'); r.at(QX-1.5, .3, .6).idle(t, amp=.2); r.face('wide', 'o', .1, .06); m = P('mimi'); m.at(QX+1.75, .2, -.75, .16).sit(t, head=(0, 0, 0), ls=(1.4, .1), rs=(1.4, .1), le=1.2, re=1.2); m.face('wide', 'grin', -.05, .07)
    S.cam_(t/T, Q((.1, -5.4, 1.75)), Q((.1, -1.0, 1.65)), Q((.12, -4.9, 1.75)), Q((.12, -1.0, 1.7)), lens=34)
def s_laugh(t, T):
    inkit(1.0, .4, 1.2); table(t, False, False); S.O('qc1', Q((1.25, -.75, 0)), (0, 0, -.35)); m = P('mimi'); a = math.sin(t*19); g = seg(t, 1.95, 2.6, ein); m.at(QX+1.25+.0, -.82, -.35, .16); m.sit(t, head=(-.25+.12*a, 0, .1*a), ls=(1.0+.25*a, -.1), rs=(1.0+.25*a, -.1), le=1.3, re=1.3, lean=-.06+.05*a); m.face('happy', 'grin', -.1, .04)
    if g > 0:
        m.root.rotation_euler = (0, 1.45*g, -.35); m.root.location = (QX+1.25+.22*g, -.82-.05*g, lerp(.16, .25, g)+.35*math.sin(pi*min(1, g))); m.pose(ll=1.2, rl=1.2-.5*g, lk=.9, rk=.7, ls=(2.0, .5), rs=(2.0, .5), le=.4, re=.4, head=(-.1, 0, 0)); 
        if t > 2.65: k_ = math.sin(t*24); m.pose(ll=1.1+.3*k_, rl=1.1-.3*k_, lk=.9, rk=.9, ls=(1.2, -.1), rs=(1.2, -.1), le=1.2, re=1.2, head=(-.1+.05*k_, 0, 0))
    f = P('finn'); f.at(QX-.15, .5, .7).idle(t, amp=.4, head=(.05, .25, 0), ls=(.6, .1), rs=(.6, .1), le=1.0, re=1.0); redden(1-.35*t/T); f.face('open', 'worry', .2, .03); S.O('flw', tuple(headpt(f, .1, -.2, .98)), (.2, 0, .4), 1.2); S.cam_(t/T, Q((.85, -5.3, 1.6)), Q((lerp(.95, 1.75, seg(t, 1.9, 2.6)), -.7, lerp(1.3, .85, seg(t, 1.9, 2.6)))), Q((1.1, -5.0, 1.45)), Q((lerp(.95, 1.75, seg(t, 1.9, 2.6)), -.7, lerp(1.3, .85, seg(t, 1.9, 2.6)))), lens=35)
def s_look(t, T):
    inkit(.95, .38, 1.1); r = P('rocco'); r.at(QX-1.1, -.8, .45).idle(t, amp=.3, head=(.18, 0, 0)); r.talk(t, S.spk(88.2, 89.2), 'flat', 'open', .0, 0); f = P('finn')
    if t < 1.75: S.cam_(t/1.75, Q((.0, -4.2, 2.35)), Q((-1.1, -.8, 2.52)), Q((-.15, -3.8, 2.4)), Q((-1.1, -.8, 2.56)), lens=38)
    else: q = t-1.75; redden(.45); r.at(QX-1.05, -.6, .85); f.at(QX+.75, -.9, -.8).idle(t, amp=.3, head=(-.22, 0, 0), ls=(.9, -.3), rs=(.9, -.3), le=1.2, re=1.2); f.face('wide', 'worry', .25, .04); S.O('flw', tuple(headpt(f, .12, -.2, .98)), (.2, 0, .4), 1.25); S.cam_(q/(T-1.75), Q((-.1, -6.0, 1.85)), Q((-.12, -.8, 1.7)), Q((-.1, -5.5, 1.85)), Q((-.12, -.8, 1.72)), lens=34)
def s_mom(t, T):
    inkit(1., .4, 1.2); g = seg(t, 1.0, 1.5); redden(.42-.3*t/T); f = P('finn'); f.at(QX+.35, -1.3, -.12)
    if t < 3.3:
        k = seg(t, .1, .5)*(1-seg(t, 1.5, 1.9)); f.idle(t, amp=.6, rs=(lerp(.2, 2.55, k), .15), re=lerp(.3, 1.6+.15*math.sin(t*16), k), ls=(.4+.5*seg(t, 1.7, 2.1), .25), le=.6, head=(.06, .12, .10)); f.talk(t, S.spk(91., 93.2), 'smile', 'open' if t % 1.9 < 1.5 else 'happy', .08, .04); S.O('flw', tuple(headpt(f, .12, -.2, .98)), (.2, 0, .4), 1.25); S.cam_(t/3.3, Q((.2, -4.9, 1.95)), Q((.35, -1.3, 1.80)), Q((.25, -4.3, 1.95)), Q((.35, -1.3, 1.82)), lens=39)
    else:
        q = t-3.3; f.at(QX-.92, -2.7, pi+.2).idle(t, amp=.4, ls=(.9, .55), rs=(.9, .55), le=.5, re=.5); r = P('rocco'); r.at(QX+.05, -1.0, -.1).idle(t, amp=.4, head=(.1, 0, 0)); r.face('open' if q > .35 else 'wide', 'smile' if q > .5 else 'flat', .1, .03); m = P('mimi'); h = abs(math.sin(q*8)); m.at(QX+1.05, -1.25, -.3, .22*h).pose(ls=(2.6, .3), rs=(2.6, .3), le=.2, re=.2, head=(-.15, 0, 0)); m.face('happy', 'grin', -.05, .05); S.cam_(q/(T-3.3), Q((.9, -5.9, 2.0)), Q((.0, -.3, 1.55)), Q((.75, -5.6, 2.0)), Q((.0, -.3, 1.55)), lens=33)
def lunch(t, w): 
    """the hero table: Rocco in the middle, Finn beside him"""
    r = P('rocco'); r.at(CX-.55, .98, 0, -.16); f = P('finn'); f.at(CX+.62, .95, 0, .06); return r, f
def three(): S.O('sand', C((.62, -.05, 1.095)), (0, 0, .3), .95); S.O('sand2', C((-.35, -.05, 1.095)), (0, 0, -.2), .95); S.O('sand3', C((-.95, -.05, 1.095)), (0, 0, .5), .95)
def s_three(t, T):
    incaf(1.05); crowd(t, None if t < 2.1 else (0, .9))
    if t < 2.1: 
        k = seg(t, .5, 1.5, clamp); r = P('rocco'); r.at(CX-.55, .98, 0, -.16).sit(t, head=(.3-.3*seg(t, .9, 1.3), .55*seg(t, .9, 1.3), 0), ls=(1.05, -.1), rs=(1.05, -.1), le=.75, re=.75); r.face('down' if t < .9 else 'open', 'flat', .1, .04*(t > .9))
        f = P('finn'); f.at(CX+1.05, lerp(2.9, 2.15, clamp(t/1.0)), 0.); (f.walk(t, 1.4, ls=(1.15, -.1), rs=(1.15, -.1), le=.65, re=.65) if t < 1. else f.idle(t, ls=(1.15, -.1), rs=(1.15, -.1), le=.65, re=.65, head=(.1, -.45, 0))); f.face('open', 'smile', .0, .02); p = both(f, .04)
        for i, n in enumerate(('sand', 'sand2', 'sand3')): S.O(n, (p.x, p.y-.12, p.z+.0+i*.30), (0, 0, .2*i), .9)
        S.cam_(t/2.1, C((.35, -4.5, 2.05)), C((.25, 1.2, 1.8)), C((.3, -4.1, 2.05)), C((.25, 1.2, 1.8)), lens=33)
    else:
        q = t-2.1; r, f = lunch(t, 0); d = seg(q, .05, .5); r.sit(t, head=(.05, .5, 0), ls=(1.05, -.1), rs=(1.05, -.1), le=.75, re=.75); r.face('wide' if q < .9 else 'open', 'flat' if q < 1.0 else 'smile', .1, .05); f.sit(t, head=(-.05, -.55*seg(q, .5, .8), 0), ls=(1.1, 0), rs=(1.1, 0), le=.7, re=.7); f.root.location.z = .06+.35*(1-d); f.face('open' if q < 1.1 else 'happy', 'smile', 0, .03); three(); S.cam_(q/(T-2.1), C((0, -4.8, 2.05)), C((0, .8, 1.68)), C((0, -4.5, 2.05)), C((0, .8, 1.68)), lens=33)
def s_fill(t, T):
    cuts = (0, 1.95, 3.1); i = 2 if t >= cuts[2] else (1 if t >= cuts[1] else 0); incaf(1.05, .33); q = t-cuts[i]; r, f = lunch(t, 0); three(); L_ = abs(math.sin(t*8))*.04; r.sit(t, head=(-.05-L_, (.45, -.45, .0)[i], 0), ls=(1.1+.1*math.sin(t*5), 0), rs=(1.1, 0), le=.75, re=.75); r.face(('open', 'open', 'happy')[i], ('smile', 'smile', 'grin')[i], 0, .03); f.sit(t, 1, head=(0, (.5, -.3, .2)[i], .05), ls=(1.2, .05), rs=(1.2, .05), le=.9, re=.9); f.talk(t, True, 'grin', 'open' if t % 1.7 < 1.1 else 'happy')
    pop = lambda a: 1 if q > a+.2 else max(.001, back((q-a)/.2))
    def sit(n, x, y, yaw, a=None):
        if a is not None and q < a: return
        p = P(n); z = .06 if p.scale > .73 else .10; h = 0 if a is None else .5*(1-seg(q, a, a+.28, eout)); p.at(CX+x, y, yaw, z+h).sit(t, x, head=(-.02, .35*math.sin(t*2+x*2), 0), ls=(1.1+.2*math.sin(t*4+x), 0), rs=(1.1-.2*math.sin(t*4.4+x), 0), le=.8, re=.8); p.talk(t+x, int(t*2+x*3) % 2 == 0, 'grin', 'happy' if int(t+x*2) % 3 == 0 else 'open')
    sit('lily', 1.62, .95, 0, 1.15 if i == 0 else None)
    if i >= 1: sit('twin1', -1.55, .95, 0, .28 if i == 1 else None); sit('twin2', -2.25, .95, 0, .42 if i == 1 else None)
    if i == 2:
        for k, (n, x, y, z_) in enumerate((('max', -1.7, 2.1, 0), ('kid3', -.95, 2.25, 0), ('kid4', .1, 2.35, 0), ('x1', .95, 2.2, 0), ('x2', 1.75, 2.1, 0), ('x5', -2.55, 2.3, 0), ('x6', 2.45, 2.2, 0), ('x8', -1.3, 3.2, 0), ('x9', .5, 3.3, 0), ('x4', 1.4, 3.2, 0), ('x3', -.4, 3.3, 0))):
            a = .05+k*.05
            if q < a: continue
            p = P(n); h = abs(math.sin(t*6+k)); p.at(CX+x, y, 0, .15*h+.6*(1-seg(q, a, a+.25, eout))).pose(ls=(2.6, .25) if k % 2 else (1.0, .1), rs=(2.6, .25), le=.2, re=.2, head=(-.05, 0, .08*math.sin(t*5+k))); p.face('happy' if k % 2 else 'open', 'grin')
        m = (0, -7.0, 2.7); S.cam_(q/(T-3.1), C((0, -5.6, 2.25)), C((0, 1.0, 1.7)), C(m), C((0, 1.0, 1.75)), lens=32, e=eout)
        for w, x in ((0, 0),): pass
    else: crowd(t, (0, .9), skip=('lily',)); S.cam_(q/1.9, C((.25 if i == 0 else -.35, -5.1, 2.1)), C((.35 if i == 0 else -.5, .8, 1.68)), C((.3 if i == 0 else -.4, -4.8, 2.1)), C((.4 if i == 0 else -.55, .8, 1.68)), lens=32)
def s_gave(t, T):
    day(.22); k = seg(t, 1.7, 2.4); r = P('rocco'); r.at(YX-.85, .9, .95).idle(t, amp=.4, rs=(.15, .1), ls=(lerp(.2, 1.25, k), -.1), le=.1, head=(.15, 0, 0)); r.face('open', 'smile', .06, .02); carry('lb2', r, 'l', .95); f = P('finn'); f.at(YX+.85, .75, -.95).idle(t, amp=.4, head=(-.2, 0, 0), ls=(.9*k, 0), rs=(1.0*k, -.1), le=.6*k, re=.6*k); f.face('open' if t < 2. else 'wide', 'smile' if t < 2. else 'grin', 0, .05*k)
    for i, (n, x, y, yw) in enumerate((('lily', -2.7, 3.4, .2), ('max', 2.7, 3.6, -.2), ('twin1', 1.7, 4.0, 0), ('twin2', -1.6, 3.9, 0))): p = P(n); h = abs(math.sin(t*6+i)); p.at(YX+x, y-.6, yw, .14*h).pose(ls=(2.6, .25), rs=(2.6, .25), le=.2, re=.2); p.face('happy', 'grin')
    S.cam_(t/T, Y((.2, -7.0, 1.9)), Y((0, .8, 1.75)), Y((.1, -5.4, 1.85)), Y((0, .8, 1.7)), lens=34)
def s_note(t, T):
    day(.22); S.O('ptab', Y((0, -4, 0))); S.O('lbo2', Y((0, -4, 1.135)), (0, 0, 0), 1.5); S.O('sand', Y((-.0, -4.02, 1.255)), (0, 0, .15), 1.25); u = seg(t, 1.45, 2.3); a = Vector(Y((.10, -4.25, 1.80))); b = Vector(Y((.0, -5.1, 2.12))); S.O('note', tuple(a.lerp(b, u)), (lerp(-1.3, -.25, u), 0, lerp(.25, .0, u)), lerp(1.25, 1.35, u)); f = P('finn'); f.at(YX, -2.2, 0).idle(t, amp=.3, head=(.35-.1*u, 0, 0), ls=(1.0, -.1), rs=(1.0, -.1), le=.4, re=.4); f.face('down' if t < 1.6 else 'open', 'smile', 0, .02); S.cam_(t/T, Y((.35, -7.4, 3.3)), Y((0, -4.0, 1.6)), Y((.0, -6.95, 2.4)), Y((0, -5.0, 2.06)), lens=40)
def s_final(t, T):
    day(.22); L_ = math.sin(t*17); r = P('rocco'); r.at(YX-.98, .4, .25).idle(t, amp=.4, head=(-.12+.05*L_, .2, .05), ls=(1.0, -.1), le=1.0, rs=(.1, .1)); r.face('happy', 'grin', -.05, .04); f = P('finn'); f.at(YX+.98, .2, -.2).idle(t, amp=.4, head=(-.15-.05*L_, -.2, -.05), ls=(.2, .1), rs=(1.1, 0), re=.9); f.face('happy', 'grin', -.05, .05); p = hand(f, 'r'); S.O('note', (p.x+.05, p.y-.12, p.z+.18), (-.1, 0, -.15), 1.0); m = P('mimi'); h = abs(math.sin(t*7)); m.at(YX+.0, -.75, 0, .2*h).pose(ls=(2.6, .3), rs=(2.6, .3), le=.2, re=.2, head=(-.1, 0, .06*L_)); m.face('happy', 'grin'); S.O('sand', tuple(both(m, .26)), (0, 0, .2), .7)
    for i, (n, x, y) in enumerate((('lily', -2.2, 2.0), ('max', 2.2, 2.0), ('twin1', 1.4, 2.8), ('twin2', -1.35, 2.8), ('kid4', 0, 3.0))): q = P(n); h = abs(math.sin(t*6+i)); q.at(YX+x, y, 0, .15*h).pose(ls=(2.6, .25), rs=(2.6, .25), le=.2, re=.2); q.face('happy', 'grin')
    S.cam_(t/T, Y((0, -4.9, 1.8)), Y((0, .3, 1.6)), Y((0, -6.6, 2.1)), Y((0, .4, 1.7)), lens=34, e=eout)
SH = [(0, s_steal), (2.8, s_pour), (4.66, s_red0), (7.72, s_rocco), (10.72, s_alone), (12.95, s_took), (17.15, s_word), (18.8, s_days), (21.85, s_bottle), (25.7, s_entire), (28.3, s_follow), (31.4, s_lockers), (32.76, s_play), (34.0, s_sat), (37.05, s_open), (39.9, s_noteat), (41.45, s_wrap), (44.95, s_who), (48.25, s_home), (50.42, s_girl), (53.15, s_day), (55.8, s_smile), (59.1, s_always), (61.45, s_window), (63.1, s_fridge), (66.2, s_dinner), (69.8, s_remember), (72.25, s_ran), (73.38, s_jump), (74.5, s_eat), (77.95, s_red), (80.55, s_drink), (82.75, s_laugh), (86.4, s_look), (90.1, s_mom), (94.5, s_three), (98.35, s_fill), (103.3, s_gave), (106.9, s_note), (112.45, s_final)]
def wrap(fn):
    def g(t, T): redden(0); fn(t, T)
    return g
SHOTS = [(a, wrap(f)) for a, f in SH]
END = 114.8
def make(w, h):
    global S; S = Stage(w, h); build(S); S.shots = SHOTS; S.end = END; S.words = json.load(open(os.path.join(HERE, 'w3.json'))); return S
