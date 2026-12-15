"""Second house style: 2D stick-figure characters over a painted 3D background, small bottom captions."""
import sys, os, pickle, math, random, multiprocessing as mp
import numpy as np, cv2, soundfile as sf
from PIL import Image, ImageDraw
import shorts
from more3 import *          # engine helpers, voice helpers, pill(), etc.
from engine import Scene, Cam, render, W, H, FONT, font, ease, lerp, clamp

AA = cv2.LINE_AA
BLK = (22,20,26)

# ---------------------------------------------------------------- stick figures
def _ln(img, p, q, w, col=BLK): cv2.line(img, (int(p[0]),int(p[1])), (int(q[0]),int(q[1])), col, max(2,int(w)), AA)
def _el(img, c, ax, col, th=-1, a0=0, a1=360, ang=0):
    cv2.ellipse(img, (int(c[0]),int(c[1])), (max(1,int(ax[0])),max(1,int(ax[1]))), ang, a0, a1, col, th, AA)

def stick(img, x, y, s, t=0., mood='flat', hat='beanie', coat=(238,118,40), hatc=(200,50,60), pants=(60,66,90),
          walk=0., armL=15., armR=15., flip=1, mustache=False, glasses=False, lean=0., breath=False, vis=1.0, bob=True):
    """x,y = feet on the ground, s = pixels per unit (figure is ~7.2 units tall)."""
    bobv = (math.sin(t*3.1)*.05 + abs(math.sin(t*8))*.1*walk)*s if bob else 0
    hip = y - 3.1*s - bobv
    sw = math.sin(t*8)*walk
    for side,ph in ((-1,sw),(1,-sw)):                                 # legs + shoes
        hx = x + side*.34*s; fx = hx + ph*.85*s; fy = y - abs(ph)*.18*s*(1 if ph>0 else 0)
        _ln(img, (hx,hip), (fx,fy), .12*s)
        _el(img, (fx+flip*.18*s, fy), (.36*s,.15*s), BLK)
    top = hip - 2.0*s; lx = lean*s
    poly = np.array([(x-.8*s,hip),(x+.8*s,hip),(x+.68*s+lx,top),(x-.68*s+lx,top)], np.int32)
    cv2.fillPoly(img, [poly], coat, AA); cv2.polylines(img, [poly], True, BLK, max(2,int(.085*s)), AA)
    _ln(img, (x,hip-.05*s), (x+lx*.2,top+.2*s), .05*s, tuple(int(v*.6) for v in coat))
    for side,ang in ((-1,armL),(1,armR)):                              # arms
        sh = (x + side*.62*s + lx, top+.22*s); a = math.radians(ang)
        hd = (sh[0] + side*math.sin(a)*1.85*s, sh[1] + math.cos(a)*1.85*s)
        el = ((sh[0]+hd[0])/2 + side*.08*s, (sh[1]+hd[1])/2 + .1*s)
        _ln(img, sh, el, .11*s); _ln(img, el, hd, .11*s)
        _el(img, hd, (.2*s,.2*s), (250,248,244)); _el(img, hd, (.2*s,.2*s), BLK, max(2,int(.07*s)))
    rx, ry = .98*s, 1.08*s; hx, hy = x + lx*1.1 + flip*.05*s, top - ry*.86
    _el(img, (hx,hy), (rx,ry), (250,249,246)); _el(img, (hx,hy), (rx,ry), BLK, max(2,int(.085*s)))
    if hat == 'beanie':
        _el(img, (hx,hy-.12*s), (rx*1.04,ry*.98), hatc, -1, 188, 352); _el(img, (hx,hy-.12*s), (rx*1.04,ry*.98), BLK, max(2,int(.07*s)), 188, 352)
        _ln(img, (hx-rx*.95,hy-.5*s), (hx+rx*.95,hy-.5*s), .22*s, tuple(int(v*.8) for v in hatc))
        _el(img, (hx,hy-ry*1.06), (.28*s,.28*s), (250,250,250)); _el(img, (hx,hy-ry*1.06), (.28*s,.28*s), BLK, max(2,int(.06*s)))
    elif hat == 'helmet':
        _el(img, (hx,hy-.3*s), (rx*1.06,ry*.82), (250,160,30), -1, 180, 360); _el(img, (hx,hy-.3*s), (rx*1.06,ry*.82), BLK, max(2,int(.07*s)), 180, 360)
        _ln(img, (hx-rx*1.25,hy-.28*s), (hx+rx*1.25,hy-.28*s), .17*s, (250,160,30)); _ln(img, (hx-rx*1.25,hy-.28*s), (hx+rx*1.25,hy-.28*s), .02*s)
    elif hat == 'hood':
        _el(img, (hx,hy), (rx*1.12,ry*1.1), coat, 0, 0, 360); _el(img, (hx,hy), (rx*.8,ry*.82), (250,249,246)); _el(img, (hx,hy), (rx*.8,ry*.82), BLK, max(2,int(.06*s)))
    ex = [hx - .38*s + flip*.1*s, hx + .38*s + flip*.1*s]; ey = hy + .02*s
    for e in ex:
        if mood == 'shock':
            _el(img, (e,ey), (.2*s,.24*s), (255,255,255)); _el(img, (e,ey), (.2*s,.24*s), BLK, max(2,int(.05*s))); _el(img, (e+flip*.04*s,ey), (.06*s,.06*s), BLK)
        else:
            blink = (t*1.0 % 3.4) < .1
            if blink: _ln(img, (e-.1*s,ey), (e+.1*s,ey), .05*s)
            else: _el(img, (e,ey), (.085*s,.1*s), BLK)
    if mood in ('sad','worry'):
        for k,e in enumerate(ex): _ln(img, (e-.17*s,ey-.3*s+(.1*s if k==0 else 0)), (e+.17*s,ey-.3*s+(.1*s if k==1 else 0)), .05*s)
    if mood == 'grit':
        for k,e in enumerate(ex): _ln(img, (e-.17*s,ey-.32*s-(.1*s if k==0 else 0)), (e+.17*s,ey-.32*s-(.1*s if k==1 else 0)), .06*s)
    if mood == 'shock': _el(img, (hx+flip*.1*s,hy+.62*s), (.15*s,.2*s), BLK)
    elif mood == 'happy': _el(img, (hx+flip*.1*s,hy+.38*s), (.3*s,.22*s), BLK, max(2,int(.06*s)), 20, 160)
    elif mood in ('sad','worry'): _el(img, (hx+flip*.1*s,hy+.68*s), (.26*s,.16*s), BLK, max(2,int(.06*s)), 200, 340)
    elif mood == 'grit': _ln(img, (hx+flip*.1*s-.25*s,hy+.58*s), (hx+flip*.1*s+.25*s,hy+.58*s), .07*s)
    else: _ln(img, (hx+flip*.1*s-.18*s,hy+.6*s), (hx+flip*.1*s+.18*s,hy+.6*s), .05*s)
    if mustache: _el(img, (hx+flip*.1*s,hy+.36*s), (.42*s,.15*s), BLK, -1, 0, 180)
    if glasses:
        for e in ex: _el(img, (e,ey), (.27*s,.27*s), BLK, max(2,int(.05*s)))
        _ln(img, (ex[0]+.27*s,ey), (ex[1]-.27*s,ey), .04*s)
    if breath:
        k = (t*1.4) % 1.0
        for j in range(3):
            q = (k + j/3) % 1.0
            _el(img, (hx+flip*(.9+q*1.6)*s, hy+.65*s-q*.5*s), ((.18+q*.3)*s,(.14+q*.2)*s), (235,240,248), -1)
    return (hx,hy-ry)

def snowfall(img, t, n=260, speed=900, wind=520, alpha=.8, size=3):
    rnd = random.Random(7); lay = img.copy()
    for i in range(n):
        x0, y0 = rnd.uniform(-300,W+300), rnd.uniform(0,H); v = rnd.uniform(.6,1.4)
        x = (x0 + wind*v*t) % (W+600) - 300; y = (y0 + speed*v*t) % H
        _ln(lay, (x,y), (x+wind*.045*v, y+speed*.045*v), size*v, (246,249,253))
    return cv2.addWeighted(lay, alpha, img, 1-alpha, 0)

def small_caption(img, text):
    if not text: return img
    f = font(62); lines = []; cur = ''
    d0 = ImageDraw.Draw(Image.new('RGB',(10,10)))
    for w in text.split():
        if d0.textlength((cur+' '+w).strip(), font=f) > W*.86 and cur: lines.append(cur); cur = w
        else: cur = (cur+' '+w).strip()
    lines.append(cur)
    im = Image.fromarray(img); d = ImageDraw.Draw(im); y = 1500 - 30*(len(lines)-1)
    for l in lines:
        d.text((W/2,y), l, font=f, fill=(255,255,255), anchor='mm', stroke_width=5, stroke_fill=(10,10,14)); y += 72
    return np.array(im)

# ---------------------------------------------------------------- 3D snow backgrounds
_skys = {}
def snow_sky(kind):
    if kind not in _skys:
        _skys[kind] = make_sky((112,128,158),(226,232,242), True) if kind == 'storm' else make_sky((84,108,176),(255,196,150), True)
    return _skys[kind]

def pine(sc, x, z, k=1.0):
    sc.box((x,.7*k,z), (.5*k,1.4*k,.5*k), (84,62,46))
    for i,(w,h,y) in enumerate(((3.0,1.8,1.6),(2.3,1.6,2.9),(1.5,1.4,4.0))):
        w *= k; h *= k; y *= k
        a,b,c,d,e = (x-w/2,y,z-w/2),(x+w/2,y,z-w/2),(x+w/2,y,z+w/2),(x-w/2,y,z+w/2),(x,y+h,z)
        for p,q in ((a,b),(b,c),(c,d),(d,a)): sc.tri(p,q,e,(38,84,66) if i < 2 else (230,238,246))
        sc.box((x,y+.05,z), (w*.92,.12,w*.92), (240,245,250), bevel=.04)

def snow_bg(kind='storm'):
    sc = Scene(); sc.sky = snow_sky(kind)
    storm = kind == 'storm'
    sc.amb = (.74,.76,.84) if storm else (.7,.66,.66); sc.scol = (.4,.4,.44) if storm else (.62,.48,.36)
    sc.fog = (.82,.86,.93) if storm else (.98,.78,.66); sc.f0, sc.f1 = (6,48) if storm else (50,200)
    sc.box((0,-.5,-30), (260,1,240), (236,241,250), mat=0)
    rnd = random.Random(4)
    for i in range(9):
        x = -90+i*22+rnd.uniform(-6,6); z = -95-rnd.uniform(0,25); h = rnd.uniform(26,46); w = rnd.uniform(16,24)
        a,b,c,d,e = (x-w,0,z-w),(x+w,0,z-w),(x+w,0,z+w),(x-w,0,z+w),(x,h,z)
        for p,q in ((a,b),(b,c),(c,d),(d,a)): sc.tri(p,q,e,(104,112,132))
        for p,q in ((a,b),(b,c),(c,d),(d,a)):
            m = lambda v: (v[0]*.7+e[0]*.3, v[1]*.7+e[1]*.3+ h*.0, v[2]*.7+e[2]*.3)
            sc.tri(m(p) if False else (p[0]*.45+e[0]*.55,h*.55,p[2]*.45+e[2]*.55), (q[0]*.45+e[0]*.55,h*.55,q[2]*.45+e[2]*.55), e, (244,247,252))
    for _ in range(26):
        pine(sc, rnd.uniform(-22,22), rnd.uniform(-60,-8), rnd.uniform(.8,1.5))
    return sc

def mound(sc, x=0, z=-3, k=1.0):
    sc.box((x,.7*k,z), (6.2*k,1.6*k,4.4*k), (240,245,252), bevel=.7*k)
    sc.box((x-1.4*k,.4*k,z+1.5*k), (3.4*k,1.0*k,2.2*k), (244,248,254), bevel=.5*k)

def bg_frame(kind, t, d, p0, p1, g0, g1, fov=44, extra=None):
    sc = snow_bg(kind)
    if extra: extra(sc)
    return shoot(sc, cam(t, d, p0, p1, g0, g1, fov, .0))


# ---------------------------------------------------------------- extra sound effects
def _env(n, a=.02, r=.2):
    e = np.ones(n); na, nr = int(a*shorts.SR), int(r*shorts.SR)
    e[:na] = np.linspace(0,1,max(na,1)); e[-nr:] = np.linspace(1,0,max(nr,1)); return e
def _lp(x, k): return np.convolve(x, np.ones(k)/k, 'same')
def fx_gust(d=1.6, g=.5):
    n = int(d*shorts.SR); r = np.random.default_rng(int(d*100)); x = _lp(_lp(r.standard_normal(n), 30), 30); x /= np.abs(x).max()
    t = np.arange(n)/shorts.SR; return x*np.sin(np.pi*t/d)**1.5*g*1.2
def fx_crunch(steps=4, gap=.32, g=.7):
    r = np.random.default_rng(5); out = np.zeros(int((steps*gap+.3)*shorts.SR))
    for i in range(steps):
        n = int(.17*shorts.SR); b = r.standard_normal(n); b = b - _lp(b, 40); b *= np.exp(-np.arange(n)/shorts.SR*22)*(1+.8*(r.random(n)>.97))
        k = int(i*gap*shorts.SR); out[k:k+n] += b*g*.6
    return out
def fx_dig(strokes=5, gap=.27, g=.7):
    r = np.random.default_rng(8); out = np.zeros(int((strokes*gap+.3)*shorts.SR))
    for i in range(strokes):
        n = int(.22*shorts.SR); b = _lp(r.standard_normal(n), 8)*np.exp(-np.arange(n)/shorts.SR*10)
        thud = np.sin(2*np.pi*70*np.arange(n)/shorts.SR)*np.exp(-np.arange(n)/shorts.SR*25)*.6
        k = int(i*gap*shorts.SR); out[k:k+n] += (b*2.2+thud)*g*.5
    return out
def fx_chatter(d=1.4, g=.5):
    n = int(d*shorts.SR); t = np.arange(n)/shorts.SR; r = np.random.default_rng(3)
    gate = (np.sin(2*np.pi*14*t) > .3).astype(float); gate = _lp(gate, 60)
    x = (np.sin(2*np.pi*1400*t) + .4*r.standard_normal(n))*gate*.35
    return x*_env(n, .1, .2)*g
def fx_riser(d=1.6, g=.5):
    n = int(d*shorts.SR); t = np.arange(n)/shorts.SR; r = np.random.default_rng(2)
    x = np.sin(2*np.pi*(180*t+260*t*t/d*1.0))*.5 + _lp(r.standard_normal(n),4)*.4
    return x*(t/d)**2*g*.9*_env(n,.02,.05)
def fx_whistle(d=1.1, g=.45):
    n = int(d*shorts.SR); t = np.arange(n)/shorts.SR
    f = 2100 + 250*np.sin(2*np.pi*7*t); ph = 2*np.pi*np.cumsum(f)/shorts.SR
    return np.sin(ph)*.4*_env(n,.03,.2)*g
def fx_chopper(d=2.2, g=.5):
    n = int(d*shorts.SR); t = np.arange(n)/shorts.SR; r = np.random.default_rng(6)
    am = (.5+.5*np.sin(2*np.pi*11*t))**2; x = _lp(r.standard_normal(n), 25)*am*1.6 + np.sin(2*np.pi*55*t)*am*.35
    return x*np.sin(np.pi*np.clip(t/d,0,1))**.7*g
def fx_chirp(d=1.3, g=.4):
    n = int(d*shorts.SR); out = np.zeros(n); t0 = np.arange(int(.1*shorts.SR))/shorts.SR
    for i,c in enumerate((0, .22, .5, .78, 1.0)):
        k = int(c*shorts.SR)
        if k+len(t0) < n: out[k:k+len(t0)] += np.sin(2*np.pi*(2600+1400*t0/.1*(1 if i%2 else -1))*t0)*np.sin(np.pi*t0/.1)*.5
    return out*g
def fx_breath(d=.9, g=.4):
    n = int(d*shorts.SR); r = np.random.default_rng(1); x = _lp(r.standard_normal(n), 14)
    return x*np.sin(np.pi*np.arange(n)/n)**2*g*2.2
def fx_relief(g=.5):
    out = np.zeros(int(1.6*shorts.SR)); t = np.arange(int(1.2*shorts.SR))/shorts.SR
    for i,f in enumerate((392, 523, 659, 784)):
        k = int(i*.16*shorts.SR); n = len(t); m = min(n, len(out)-k)
        out[k:k+m] += (np.sin(2*np.pi*f*t)+.3*np.sin(2*np.pi*2*f*t))[:m]*np.exp(-t[:m]*3.2)*.22
    return out*g*1.4
def fx_creak(d=1.0, g=.4):
    n = int(d*shorts.SR); t = np.arange(n)/shorts.SR; f = 180+90*np.sin(2*np.pi*3.2*t)
    return np.sin(2*np.pi*np.cumsum(f)/shorts.SR)*np.sin(np.pi*t/d)**2*g*.5
def fx_gasp(g=.5): return fx_breath(.45, g*1.2)
FX4 = {'gust':fx_gust,'crunch':fx_crunch,'dig':fx_dig,'chatter':fx_chatter,'riser':fx_riser,'whistle':fx_whistle,'chopper':fx_chopper,
       'chirp':fx_chirp,'breath':fx_breath,'relief':fx_relief,'creak':fx_creak,'gasp':fx_gasp}
# extra effects per line index: (name, seconds after the line starts, kwargs)
XFX = {
 0: [('gust',0,dict(d=2.6,g=.7)),('creak',1.9,{})],
 1: [('riser',.1,dict(d=1.8,g=.45)),('chatter',1.7,dict(d=1.6,g=.5))],
 2: [('crunch',.5,dict(steps=5,gap=.3,g=.8)),('gasp',0,{})],
 3: [('crunch',0,dict(steps=3,gap=.5,g=.6)),('gust',1.0,dict(d=2.2,g=.6)),('breath',2.4,{})],
 4: [('riser',.1,dict(d=1.5,g=.5))],
 5: [('dig',.2,dict(strokes=6,gap=.26,g=.9))],
 6: [('dig',0,dict(strokes=3,gap=.3,g=.6)),('crunch',1.1,dict(steps=3,gap=.28,g=.6))],
 7: [('creak',.2,{}),('breath',2.8,{})],
 8: [('gust',0,dict(d=2.2,g=.8))],
 9: [('breath',2.6,{})],
 10: [('chatter',.2,dict(d=2.4,g=.4)),('breath',2.0,{})],
 11: [('chirp',.4,dict(d=1.4,g=.55)),('relief',.3,dict(g=.4))],
 12: [('whistle',.3,{}),('chopper',.2,dict(d=3.0,g=.35)),('relief',2.2,dict(g=.5))],
 13: [('relief',.2,dict(g=.45))],
}

# ---------------------------------------------------------------- shots
def q_hook(t,d):
    img = bg_frame('storm', t, d, (0,3.4,12), (0,3.2,9), (0,2.2,-6), (0,2.2,-6), 50)
    stick(img, 540+lerp(-160,60,t/d)*0, 1180, 46, t, 'grit', 'beanie', walk=.7, armL=25, armR=25, lean=.35)
    return snowfall(img, t, 340, 1100, 900, .85, 4)
def q_cold(t,d):
    img = bg_frame('storm', t, d, (0,3.2,9), (0,3.1,8), (0,2.4,-6), (0,2.4,-6), 46)
    x = 540 + math.sin(t*38)*3
    stick(img, x, 1700, 150, t, 'sad', 'beanie', armL=140, armR=140, breath=True, bob=False)
    img = snowfall(img, t, 260, 1000, 800, .75, 4)
    ov = pill('-30°', (140,200,255)); ov = cv2.resize(ov, None, fx=1.5, fy=1.5); blit(img, ov, 880, 330, 1.0)
    return img
def q_walk(t,d):
    img = bg_frame('storm', t, d, (0,3.4,12), (0,3.4,0), (0,2.2,-10), (0,2.2,-10), 52)
    stick(img, 540, 1250, 56, t, 'grit', 'beanie', walk=1.0, armL=35, armR=35, lean=.45)
    return snowfall(img, t, 340, 1100, 950, .85, 4)
def q_tired(t,d):
    img = bg_frame('storm', t, d, (0,3.0,7), (0,2.8,6), (0,2.2,-6), (0,2.2,-6), 48)
    stick(img, 540+lerp(-60,40,t/d), 1500, 100, t, 'sad', 'beanie', walk=.25, armL=10, armR=10, lean=.5)
    return snowfall(img, t, 300, 1000, 850, .8, 4)
def q_idea(t,d):
    img = bg_frame('storm', t, d, (0,3.0,7), (0,2.9,6.2), (0,2.4,-6), (0,2.4,-6), 48)
    top = stick(img, 540, 1500, 100, t, 'shock' if t > d*.35 else 'worry', 'beanie', armL=15, armR=150 if t > d*.35 else 15)
    img = snowfall(img, t, 220, 900, 700, .7, 4)
    if t > d*.35: pop(img, big_img('!', 260, (255,224,48), (24,18,34)), t, d*.35, top[0]+40, top[1]-90)
    return img
def q_dig(t,d):
    def ex(sc): mound(sc, 0, -2.6, 1.0)
    img = bg_frame('storm', t, d, (-.5,2.6,7.2), (-.3,2.4,6.4), (0,1.5,-3), (0,1.5,-3), 50, ex)
    a = 40 + 70*abs(math.sin(t*6))
    stick(img, 560, 1560, 112, t, 'grit', 'beanie', armL=a, armR=a+20, lean=.3, flip=1)
    rnd = random.Random(3)
    for i in range(26):
        k = (t*1.6 + i/26) % 1.0; px = 340 + rnd.uniform(-60,60) - k*140; py = 1300 - 260*math.sin(k*math.pi) + k*180
        _el(img, (px,py), (14*(1-k*.4),14*(1-k*.4)), (246,249,253))
    return snowfall(img, t, 220, 900, 700, .6, 3)
def cave_bg(t, sky=(30,44,84), sky2=(84,100,150)):
    img = np.zeros((H,W,3), np.uint8)
    g = np.linspace(0,1,H)[:,None,None]
    img[:] = (np.array(sky)*(1-g) + np.array(sky2)*g).astype(np.uint8)
    return img
def mound2d(img, cx, base, w, h, cav=None):
    pts = []
    for i in range(41):
        k = i/40; x = cx - w/2 + w*k; pts.append((x, base - h*(math.sin(math.pi*k)**.7)))
    poly = np.array(pts + [(cx+w/2, base+400), (cx-w/2, base+400)], np.int32)
    cv2.fillPoly(img, [poly], (236,242,252), AA)
    cv2.polylines(img, [np.array(pts, np.int32)], False, (190,205,230), 6, AA)
    cv2.rectangle(img, (0,int(base)), (W,H), (232,238,250), -1)
    if cav: _el(img, cav[:2], cav[2:], (60,70,100))
def q_hole(t,d):
    img = cave_bg(t, (60,76,120), (170,186,224)); mound2d(img, 540, 1250, 1000, 520)
    _el(img, (360,1170), (110,90), (40,46,72)); k = ease(t/d)
    stick(img, lerp(250,330,k), 1245, lerp(80,60,k), t, 'grit', 'beanie', walk=.6 if k<.9 else 0, armL=60, armR=60, lean=.4)
    return snowfall(img, t, 160, 800, 600, .6, 3)
def q_air(t,d):
    img = cave_bg(t, (24,34,70), (48,66,112)); mound2d(img, 540, 1500, 1080, 760)
    rnd = random.Random(9)
    for i in range(70):
        x = rnd.uniform(110,970); y = rnd.uniform(860,1400)
        if (x-540)**2/520**2 + (y-1500)**2/620**2 < 1.0: _el(img, (x,y), (rnd.uniform(6,14),)*2, (150,185,235), 2)
    ov = pill('TRAPPED AIR', (120,200,255)); ov = cv2.resize(ov, None, fx=1.5, fy=1.5); blit(img, ov, 540, 600+8*math.sin(t*3), 1.0)
    return img
def inside(t, vent=False, wiggle=False):
    img = cave_bg(t, (22,30,64), (46,62,108)); mound2d(img, 540, 1450, 1060, 640, (540,1300,300,170))
    stick(img, 540, 1400, 36, t, 'grit', 'beanie', armL=50, armR=50, lean=.2, bob=False, breath=True)
    img = snowfall(img, t, 220, 1100, 1400, .75, 4)
    ov = pill('-30° OUTSIDE', (140,200,255)); blit(img, ov, 540, 330, 1.2)
    ov = pill('0° INSIDE', (130,255,150)); blit(img, ov, 540, 1000, 1.2)
    if vent:
        _ln(img, (570,1180), (570,810), 12, (110,80,60)); ov = pill('AIR HOLE', (255,224,48)); blit(img, ov, 750, 700, 1.0)
        for k in range(4):
            q = (t*1.5 + k/4) % 1.0; _el(img, (570+math.sin(q*9)*10, 800-q*180), (8,8), (240,246,255), 2)
    return img
def q_inside(t,d): return inside(t)
def q_vent(t,d): return inside(t, True)
def q_fingers(t,d):
    img = cave_bg(t, (20,26,54), (36,48,88))
    top = stick(img, 540, 1900, 190, t, 'worry', 'beanie', armL=150+20*math.sin(t*14), armR=150-20*math.sin(t*14+1), breath=True, bob=False)
    return img
def q_morning(t,d):
    def ex(sc): mound(sc, 0, -4, 1.0); sc.box((.5,2.2,-3.4), (.1,1.0,.1), (110,80,60))
    return bg_frame('calm', t, d, (-1,2.0,6), (-1,3.4,8), (0,1.4,-4), (0,2.2,-6), 52, ex)
def q_rescue(t,d):
    def ex(sc): mound(sc, 2.8, -5, 1.0); sc.box((3.3,2.4,-4.4), (.1,1.0,.1), (110,80,60))
    img = bg_frame('calm', t, d, (0,3.2,10), (0,3.0,8.5), (1,2.0,-4), (1,2.0,-4), 50, ex)
    for i,x in enumerate((230,420,610)):
        stick(img, x+lerp(-90,60,ease(t/d)), 1500+i*40, 70, t+i, 'worry' if t < d*.6 else 'shock', 'helmet', coat=(255,120,30), walk=.8 if t < d*.7 else 0, armL=20, armR=140 if (i==2 and t>d*.6) else 20, lean=.2)
    return img
def q_end(t,d):
    def ex(sc): mound(sc, 0, -3.2, 1.0)
    img = bg_frame('calm', t, d, (0,2.6,7.4), (0,2.8,6.6), (0,1.8,-3), (0,2.0,-3), 50, ex)
    stick(img, 540, 1500, 105, t, 'happy', 'beanie', armL=15, armR=165, lean=-.05)
    return part2_(img, t, d)
def part2_(img, t, d): return img

VIDEOS4 = {'he_buried_himself_in_snow': dict(mood='dark', sad=None, lift=None, lines=[
 ('q_hook','Caught in a blizzard, with no tent and no fire.',.3,[('whoosh',.2)]),
 ('q_cold','The cold was strong enough to kill him within hours.',.35,[('boom',.1)]),
 ('q_walk','Every instinct said, keep walking.',.3,[('steps',0)]),
 ('q_tired','But walking in a whiteout just burns the heat he has left.',.35,[('heart',.5)]),
 ('q_idea','So he did something that looks insane.',.4,[('sting',.6)]),
 ('q_dig','He started digging into the snow.',.3,[('pop',.3)]),
 ('q_hole','A hole just big enough to crawl inside.',.35,[('steps',.2)]),
 ('q_air','Snow is mostly trapped air, which makes it a great insulator.',.4,[('ding',.8)]),
 ('q_inside','Outside, the wind was brutal. Inside, it was barely below freezing.',.4,[('up',1.6)]),
 ('q_vent','He poked a tiny hole through the top, so he could keep breathing.',.4,[('pop',1.2)]),
 ('q_fingers','Then he stayed awake, and kept moving his fingers.',.4,[('tick',.5),('tick',1.1),('tick',1.7)]),
 ('q_morning','By morning, the storm was gone.',.35,[('up',.3)]),
 ('q_rescue','A rescue team spotted a tiny hole in the snow.',.35,[('ding',1.4)]),
 ('q_end','The cold did not win. The snow saved him.',1.6,[('up',.2),('pop',1.7)]),
])}

# per-line acting: (tts text, speed, pitch factor, gain)
ACT = [
 ('Caught in a blizzard... with no tent... and no fire.', .93, .96, .95),
 ('The cold was strong enough to kill him... within hours.', .98, .97, 1.0),
 ('Every instinct said... keep walking!', 1.08, 1.02, 1.05),
 ('But walking in a whiteout... just burns the heat he has left.', .94, .96, .9),
 ('So he did something... that looks insane.', .9, .98, 1.0),
 ('He started digging... into the snow!', 1.22, 1.05, 1.08),
 ('A hole just big enough... to crawl inside.', 1.05, 1.0, 1.0),
 ('Snow is mostly trapped air... which makes it a great insulator!', 1.1, 1.04, 1.05),
 ('Outside, the wind was brutal. Inside... it was barely below freezing.', 1.0, 1.0, 1.0),
 ('He poked a tiny hole through the top... so he could keep breathing.', 1.08, 1.02, 1.0),
 ('Then he stayed awake... and kept moving his fingers.', .88, .95, .85),
 ('By morning... the storm was gone.', .9, 1.0, .95),
 ('A rescue team spotted... a tiny hole in the snow!', 1.2, 1.07, 1.1),
 ('The cold did not win... The snow saved him.', .87, .98, 1.0),
]
# (pitch-movement multiplier, tilt in semitones across the line, overall shift in semitones)
STYLE = [(1.7,-2,-1),(1.7,-3,-1),(1.9,3,1),(1.6,-3,-1),(1.8,-1,0),(1.9,3,2),(1.6,0,0),(1.8,2,1),(1.7,-1,0),(1.7,0,0),(1.5,-2,-2),(1.7,2,1),(2.0,3,3),(1.7,-3,-1)]
def pitch(a, r):
    return np.interp(np.arange(int(len(a)/r))*r, np.arange(len(a)), a).astype(np.float32)

def voice4():
    from kokoro_onnx import Kokoro
    k = Kokoro('tts/kokoro-v1.0.onnx', 'tts/voices-v1.0.bin')
    style = .6*k.get_voice_style('am_puck') + .4*k.get_voice_style('am_michael')
    plans = {}
    for name,V in VIDEOS4.items():
        os.makedirs(f'seg/{name}', exist_ok=True); plan = []
        for i,(fn,text,tail,fx) in enumerate(V['lines']):
            ttxt, spd, pr, gain = ACT[i]
            a, sr = k.create(ttxt, voice=style, speed=spd, lang='en-us')
            a = pitch(a, pr)*gain
            from pro import act
            ex, tl, sh = STYLE[i]; a = act(a, sr, expand=ex, tilt=tl, shift=sh, swell=.4, jitter=.4)
            loud = np.flatnonzero(np.abs(a) > .008); a = a[max(0,loud[0]-240):loud[-1]+960]
            sf.write(f'seg/{name}/v{i:02d}.wav', a, sr)
            dur = round((len(a)/sr + .06 + tail)*shorts.FPS)/shorts.FPS
            words = text.split(); wt = [len(w.strip('.,!?'))+2.0 for w in words]
            gp = [6.0 if w[-1] in '.!?' else 3.0 if w[-1]==',' else 0 for w in words]; gp[-1] = 0
            tot = sum(wt)+sum(gp); at = .03; times = []
            for w,a_,g in zip(words,wt,gp): times.append((at, w)); at += len(a)/sr*(a_+g)/tot
            plan.append((fn, dur, times, len(a)/sr))
        plans[name] = plan; print(name, round(sum(p[1] for p in plan),1))
    old = pickle.load(open('seg/plans.pkl','rb')); old.update(plans); pickle.dump(old, open('seg/plans.pkl','wb'))

def chunks4(times):
    out = []; cur = []
    for s,w in times:
        cur.append((s,w))
        if len(cur) == 4 or w[-1] in '.,!?': out.append(cur); cur = []
    if cur: out.append(cur)
    return [(c[0][0], ' '.join(w for _,w in c)) for c in out]

def frame4(plan, i, t):
    fn, d, times, speech = plan[i]
    img = np.ascontiguousarray(shorts.__dict__[fn](t, d)); cur = ''
    for s,txt in chunks4(times):
        if s <= t: cur = txt
    return small_caption(img, cur if t < speech + .25 else '')

def soundtrack4(name, plan):
    if name not in VIDEOS4: return _prev_soundtrack(name, plan)
    from make import music as bed_
    SRr = shorts.SR; starts = np.cumsum([0]+[p[1] for p in plan]); total = starts[-1]
    a = bed_('dark', total); x = np.interp(np.arange(int(total*SRr))*44100/SRr, np.arange(len(a)), a)*.55
    rnd = np.random.default_rng(2); n = rng_n = len(x)
    nz = rnd.standard_normal(n); k = np.ones(40)/40; nz = np.convolve(nz, k, 'same'); nz = np.convolve(nz, k, 'same')
    tt = np.arange(n)/SRr; calm = starts[[p[0] for p in plan].index('q_morning')]
    env = (.6+.4*np.sin(2*np.pi*.13*tt))*np.where(tt < calm, 1.0, np.clip(1-(tt-calm)/1.5, .12, 1))
    x = x + nz/np.abs(nz).max()*.55*env
    x = np.pad(x, (0, max(0, int((total+3)*SRr)-len(x))))
    def add(a_, at):
        i = int(at*SRr)
        if 0 <= i < len(x): m = min(len(a_), len(x)-i); x[i:i+m] += a_[:m]*.5
    for i,(fn,text,tail,fx) in enumerate(VIDEOS4[name]['lines']):
        if i: add(shorts.extra_sfx('whoosh')*.35, starts[i]-.1)
        for sname,when in fx: add(shorts.extra_sfx(sname), starts[i]+when)
        for sname,when,kw in XFX.get(i, []): add(FX4[sname](**kw)*1.3, starts[i]+when)
    return np.tanh(x[:int(total*SRr)])
_prev_soundtrack = shorts.soundtrack
shorts.soundtrack = soundtrack4
shorts.VIDEOS = VIDEOS4
shorts.__dict__.update({n_: f for n_, f in list(globals().items()) if callable(f) and n_[:2] == 'q_'})
shorts.frame = frame4

if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'voice': voice4(); sys.exit()
    plans = pickle.load(open('seg/plans.pkl','rb'))
    for name in VIDEOS4:
        plan = plans[name]
        if mode == 'still':
            tiles = [cv2.resize(frame4(plan,i,plan[i][1]*.7), (270,480), interpolation=cv2.INTER_AREA) for i in range(len(plan))]
            while len(tiles)%7: tiles.append(np.zeros_like(tiles[0]))
            cv2.imwrite(f'seg/{name}.jpg', np.vstack([np.hstack(tiles[k_:k_+7]) for k_ in range(0,len(tiles),7)])[...,::-1])
        else:
            with mp.Pool(2) as pool:
                for o in pool.imap_unordered(shorts.shot, [(name,plan,i) for i in range(len(plan))]): pass
            shorts.mix(name, plan); print('done', name, flush=True)
