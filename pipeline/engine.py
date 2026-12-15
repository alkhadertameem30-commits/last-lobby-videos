import ctypes as C, math, random
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
SW, SH = 1440, 2560          # 3D supersample
FONT = None
import subprocess
FONT = subprocess.check_output(['fc-match', '-f', '%{file}', 'Archivo Black']).decode()
FONT2 = subprocess.check_output(['fc-match', '-f', '%{file}', 'Anton']).decode()

lib = C.CDLL('./r.so')
fp = C.POINTER(C.c_float)
u8 = C.POINTER(C.c_uint8)
lib.render.argtypes = [C.c_int, C.c_int, C.c_float, C.c_int, fp, C.c_int, fp, fp, fp, fp, fp,
                       C.c_float, C.c_float, C.c_int, fp, fp, fp, u8, u8, u8, C.c_int, C.c_int, C.c_int, C.c_int]
def A(x): return np.ascontiguousarray(x, np.float32)
def P(x): return x.ctypes.data_as(fp)

# ---------------- math ----------------
def clamp(x, a=0., b=1.): return max(a, min(b, x))
def ease(x): x = clamp(x); return x * x * (3 - 2 * x)
def lerp(a, b, k):
    if isinstance(a, (tuple, list)): return tuple(lerp(i, j, k) for i, j in zip(a, b))
    return a + (b - a) * k
def Rx(a): c, s = math.cos(a), math.sin(a); return np.array([[1,0,0],[0,c,-s],[0,s,c]])
def Ry(a): c, s = math.cos(a), math.sin(a); return np.array([[c,0,s],[0,1,0],[-s,0,c]])
def Rz(a): c, s = math.cos(a), math.sin(a); return np.array([[c,-s,0],[s,c,0],[0,0,1]])
I = np.eye(3)

# ---------------- meshes ----------------
_cache = {}
def boxmesh(sx, sy, sz, b=0.):
    """beveled box -> (tris n,3,3 ; normals n,3)"""
    key = (sx, sy, sz, b)
    if key in _cache: return _cache[key]
    h = np.array([sx, sy, sz]) / 2.
    b = min(b, h.min() * 0.9)
    def pt(s, ax):          # corner s, pushed out fully on axis ax only
        v = (h - b) * s
        v[ax] = h[ax] * s[ax]
        return v
    faces = []
    for ax in range(3):
        u, v = [i for i in range(3) if i != ax]
        for sg in (-1, 1):
            q = []
            for su, sv in ((-1,-1),(1,-1),(1,1),(-1,1)):
                s = np.zeros(3); s[ax] = sg; s[u] = su; s[v] = sv
                q.append(pt(s, ax))
            faces.append(q)
    if b > 0:
        for along in range(3):
            u, v = [i for i in range(3) if i != along]
            for su in (-1, 1):
                for sv in (-1, 1):
                    s0 = np.zeros(3); s0[u] = su; s0[v] = sv; s0[along] = -1
                    s1 = s0.copy(); s1[along] = 1
                    faces.append([pt(s0,u), pt(s1,u), pt(s1,v), pt(s0,v)])
        for x in (-1,1):
            for y in (-1,1):
                for z in (-1,1):
                    s = np.array([x,y,z])
                    faces.append([pt(s,0), pt(s,1), pt(s,2)])
    tris, ns = [], []
    for f in faces:
        n = np.cross(f[1] - f[0], f[2] - f[0]); n /= np.linalg.norm(n)
        if np.dot(n, sum(f) / len(f)) < 0: n = -n
        tris.append([f[0], f[1], f[2]]); ns.append(n)
        if len(f) == 4: tris.append([f[0], f[2], f[3]]); ns.append(n)
    _cache[key] = (np.array(tris), np.array(ns))
    return _cache[key]

class Scene:
    def __init__(s):
        s.parts = []; s.lights = []; s.shadows = []; s.sky = None
        s.amb = (.62,.62,.68); s.sdir = (.4,.75,.53); s.scol = (.55,.52,.45)
        s.fog = (.62,.78,.95); s.f0, s.f1 = 30, 80
        s.top = (.32,.58,.95); s.bot = (.75,.88,1.)
    def tri(s, a3, b3, c3, color, em=0.):
        n = np.cross(np.subtract(b3,a3), np.subtract(c3,a3)); n = n/np.linalg.norm(n)
        if n[1] < -.01 or (abs(n[1]) <= .01 and n[2] < 0): n = -n
        a = np.zeros((1,27), np.float32)
        a[0,9:18] = np.array([a3,b3,c3]).reshape(9); a[0,18:21] = n
        a[0,21:24] = np.array(color)/255.; a[0,24] = em; a[0,25] = 1
        s.parts.append(a)
    def box(s, pos, size, color, rot=I, bevel=0., em=0., alpha=1., mat=0):
        t, n = boxmesh(*size, bevel)
        wt = t @ rot.T + np.asarray(pos, float)
        wn = n @ rot.T
        m = len(t)
        a = np.empty((m, 27), np.float32)
        a[:, 9:18] = wt.reshape(m, 9); a[:, 18:21] = wn
        a[:, 21:24] = np.array(color) / 255.
        a[:, 24] = em; a[:, 25] = alpha; a[:, 26] = mat
        s.parts.append(a)

class Cam:
    def __init__(s, pos, tgt, fov=40):
        s.pos = np.array(pos, float); tgt = np.array(tgt, float)
        f = tgt - s.pos; f /= np.linalg.norm(f)
        r = np.cross(f, (0,1,0)); r /= np.linalg.norm(r)
        u = np.cross(r, f)
        s.R = np.stack([r, u, -f])
        s.k = 0.5 / math.tan(math.radians(fov) / 2)     # focal / height
    def project(s, p):
        c = s.R @ (np.array(p, float) - s.pos)
        z = max(.2, -c[2])
        return (W/2 + c[0]/z*s.k*H, H/2 - c[1]/z*s.k*H)

VIG = None
def vignette():
    global VIG
    if VIG is None:
        y, x = np.mgrid[0:H, 0:W].astype(np.float32)
        d = np.sqrt(((x - W/2)/(W*.78))**2 + ((y - H/2)/(H*.66))**2)
        v = np.clip(1.12 - d**2.2*0.55, .35, 1.)
        VIG = cv2.merge([(v*255).astype(np.uint8)]*3)
    return VIG

def render(sc, cam):
    a = np.concatenate(sc.parts)
    w = a[:, 9:18].reshape(-1, 3)
    a[:, 0:9] = ((w - cam.pos.astype(np.float32)) @ cam.R.T.astype(np.float32)).reshape(-1, 9)
    a = np.ascontiguousarray(a)
    out = np.empty((SH, SW, 3), np.uint8); gl = np.empty((SH, SW, 3), np.uint8)
    L = A(sc.lights if sc.lights else np.zeros((1,7)))
    S = A(sc.shadows if sc.shadows else np.zeros((1,4)))
    amb, sd, scol, fog, top, bot = (A(v) for v in (sc.amb, sc.sdir, sc.scol, sc.fog, sc.top, sc.bot))
    lib.render(SW, SH, cam.k*SH, len(a), P(a), len(sc.lights), P(L), P(amb), P(sd), P(scol), P(fog),
               sc.f0, sc.f1, len(sc.shadows), P(S), P(top), P(bot),
               out.ctypes.data_as(u8), gl.ctypes.data_as(u8),
               None if sc.sky is None else sc.sky.ctypes.data_as(u8),
               0 if sc.sky is None else sc.sky.shape[1], 0 if sc.sky is None else sc.sky.shape[0],
               int((math.atan2(cam.R[2][0], cam.R[2][2])*-900) % 2880), int(-cam.R[2][1]*-900+200))
    img = cv2.resize(out, (W, H), interpolation=cv2.INTER_AREA)
    small = cv2.resize(gl, (W//4, H//4), interpolation=cv2.INTER_AREA)
    if small.max() > 0:
        g = cv2.addWeighted(cv2.GaussianBlur(small, (0,0), 4), 0.9, cv2.GaussianBlur(small, (0,0), 14), 1.2, 0)
        img = cv2.add(img, cv2.resize(g, (W, H), interpolation=cv2.INTER_LINEAR))
    return cv2.multiply(img, vignette(), scale=1/255.)

# ---------------- characters ----------------
CHARS = {
 'sami': dict(top=(226,58,66), pants=(48,62,104), skin=(238,190,150), hair=(70,42,30), style='short', shoe=(245,245,245)),
 'lina': dict(top=(250,196,44), pants=(122,84,168), skin=(246,204,170), hair=(34,28,40), style='long', shoe=(240,110,150)),
 'omar': dict(top=(52,170,104), pants=(70,70,82), skin=(196,142,104), hair=(232,236,240), style='cap', shoe=(40,40,48)),
 'zed':  dict(top=(34,36,58), pants=(24,24,34), skin=(176,186,204), hair=(34,36,58), style='hood', shoe=(70,220,235)),
}

def actor(sc, name, pos=(0,0,0), yaw=0., t=0., walk=0., armL=(0,0), armR=(0,0), head=(0,0),
          mood='happy', alpha=1., glow=0., scale=1.):
    """armX = (swing forward, raise sideways) radians"""
    c = CHARS[name] if isinstance(name, str) else name
    name = c.get('id', name) if not isinstance(name, str) else name
    R = Ry(yaw); o = np.array(pos, float)
    bob = 0.025*math.sin(t*2.6 + len(name)) + (abs(math.sin(t*9))*.08 if walk else 0)
    def part(base, rot, off, size, color, bevel=.07, em=0.):
        p = o + R @ (np.array(base) + rot @ np.array(off))*scale
        sc.box(p, tuple(round(v*scale,3) for v in size), color, R @ rot, bevel*scale, em, alpha)
    sw = math.sin(t*9)*.6*walk
    for side, ang in ((-1, sw), (1, -sw)):                      # legs
        rot = Rx(ang)
        part((side*.24, .95, 0), rot, (0,-.45,0), (.42,.9,.46), c['pants'], .08)
        part((side*.24, .95, 0), rot, (0,-.84,.07), (.45,.2,.6), c['shoe'], .06)
    part((0, 1.45+bob, 0), I, (0,0,0), (.98,1.05,.56), c['top'], .13)
    part((0, 1.45+bob, 0), I, (0,-.22,.29), (.56,.3,.05), tuple(int(v*.8) for v in c['top']), .02)
    for side, (fw, up) in ((-1, armL), (1, armR)):              # arms
        rot = Rz(side*up) @ Rx(-fw + (-sw if side < 0 else sw)*.8)
        sh = (side*.68, 1.87+bob, 0)
        part(sh, rot, (0,-.33,0), (.34,.76,.38), c['top'], .1)
        part(sh, rot, (0,-.82,0), (.28,.26,.3), c['skin'], .08)
    neck = (0, 2.0+bob, 0); H_ = Ry(head[0]) @ Rx(head[1])
    part(neck, H_, (0,.52,0), (1.08,1.0,.96), c['skin'], .24)
    st, hc = c['style'], c['hair']
    if st in ('short','long'):
        part(neck, H_, (0,.99,-.03), (1.16,.3,1.04), hc, .12)
        part(neck, H_, (0,.66,-.45), (1.14,.74,.22), hc, .1)
        part(neck, H_, (.2,.91,.46), (.66,.2,.14), hc, .06)
    if st == 'long':
        part(neck, H_, (0,.1,-.48), (1.12,.9,.2), hc, .1)
        for s_ in (-1,1): part(neck, H_, (s_*.57,.35,-.08), (.14,1.2,.62), hc, .06)
    if st == 'cap':
        part(neck, H_, (0,1.02,-.02), (1.14,.34,1.02), hc, .14)
        part(neck, H_, (0,.9,.62), (.8,.09,.42), hc, .04)
    if st == 'hood':
        part(neck, H_, (0,1.08,-.06), (1.3,.24,1.14), hc, .1)
        part(neck, H_, (0,.5,-.56), (1.3,1.2,.22), hc, .1)
        for s_ in (-1,1): part(neck, H_, (s_*.62,.5,-.02), (.18,1.16,1.04), hc, .08)
    # face
    z = .485
    blink = (t*1.0 + len(name)*.7) % 3.3 < .12 and mood != 'shock' and name != 'zed'
    ink = (28,24,32)
    for s_ in (-1,1):
        x = s_*.23
        if name == 'zed':
            part(neck, H_, (x,.56,z), (.22,.11,.03), (60,235,255), .0, em=1.0+glow)
        elif blink:
            part(neck, H_, (x,.55,z), (.17,.035,.03), ink, 0)
        else:
            eh = .27 if mood == 'shock' else .2
            part(neck, H_, (x,.55,z), (.15,eh,.03), ink, .0)
            part(neck, H_, (x+.035,.6,z+.02), (.05,.06,.02), (255,255,255), 0, em=.95 if alpha>.9 else 0)
        if mood in ('sad','shock','confused'):
            tilt = {'sad': s_*-.35, 'shock': 0, 'confused': .3 if s_<0 else -.05}[mood]
            part(neck, H_ @ I, (x,.79 if mood=='shock' else .75,z), (.001,.001,.001), ink, 0)
            part((0,2.0+bob,0), H_ , (x,.79 if mood=='shock' else .75,z+.005), (.22,.045,.02), ink, 0) if tilt==0 else \
              sc.box(o + R @ (np.array(neck) + H_ @ np.array((x,.76,z+.005)))*scale, (.22*scale,.045*scale,.02*scale), ink, R @ H_ @ Rz(tilt), 0, 0, alpha)
    if mood == 'happy':
        part(neck, H_, (0,.27,z), (.26,.055,.03), ink, 0)
        for s_ in (-1,1): part(neck, H_, (s_*.155,.31,z), (.07,.06,.03), ink, 0)
    elif mood == 'shock':
        part(neck, H_, (0,.24,z), (.17,.2,.03), ink, .05)
    elif mood == 'sad':
        part(neck, H_, (0,.27,z), (.2,.05,.03), ink, 0)
        for s_ in (-1,1): part(neck, H_, (s_*.125,.235,z), (.07,.055,.03), ink, 0)
    else:
        part(neck, H_, (.03,.26,z), (.22,.05,.03), ink, 0)
    sc.shadows.append((pos[0], pos[2], .95*scale, .45*alpha))
    return (pos[0], pos[1] + 3.35*scale, pos[2])

# ---------------- sets ----------------
def lobby(sc, night=False):
    rnd = random.Random(7)
    if night:
        sc.amb = (.20,.23,.40); sc.scol = (.12,.16,.34); sc.fog = (.035,.045,.11)
        sc.top = (.008,.01,.04); sc.bot = (.06,.08,.2); sc.f0, sc.f1 = 16, 52
    sc.box((0,-.5,-10), (90,1,90), (104,176,96), mat=1)
    sc.box((0,.0,0), (9,.04,9), (176,184,198), mat=1)
    sc.box((0,.035,0), (3.2,.03,3.2), (72,190,210))
    for x,z in ((-7,-6),(7.5,-8),(-9,-16),(10,-18),(-5.5,-24),(5,-27),(13,-5),(-13,-4)):
        h = rnd.uniform(2.2,3.4)
        sc.box((x,h/2,z), (.8,h,.8), (112,78,52), bevel=.08)
        sc.box((x,h+1,z), (3.2,2.2,3.2), (62,146,78), bevel=.35)
        sc.box((x+.2,h+2.5,z), (2,1.4,2), (78,168,88), bevel=.3)
    for x,z,col,hh in ((-15,-30,(214,108,96),9),(-6,-36,(92,132,196),13),(5,-34,(230,178,88),8),(15,-32,(148,110,186),11)):
        sc.box((x,hh/2,z), (7,hh,5), col, bevel=.2)
        for wy in range(2, hh-1, 3):
            for wx in (-2,0,2):
                lit = night and rnd.random() < .35
                sc.box((x+wx,wy,z+2.55), (1.1,1.4,.1), (255,214,120) if lit else (60,78,116), em=.85 if lit else 0)
    for x in (-5.2,5.2):
        sc.box((x,1.7,-3.5), (.22,3.4,.22), (50,54,66))
        sc.box((x,3.55,-3.5), (.6,.5,.6), (255,226,150), bevel=.12, em=1.0 if night else .0)
        if night: sc.lights.append((x,3.4,-3.2, 1.0,.72,.38, 9))
    if night:
        sc.box((-11,29,-60), (4,4,.5), (225,232,255), bevel=1.2, em=1.0)
        for _ in range(90):
            sc.box((rnd.uniform(-40,40), rnd.uniform(14,50), -62), (.14,.14,.14), (200,212,255), em=.9)

def corridor(sc, t, door_open=0., red=1.):
    sc.amb = (.17,.15,.24); sc.scol = (.05,.05,.09); sc.fog = (.02,.01,.035)
    sc.top = (.01,.0,.02); sc.bot = (.03,.01,.04); sc.f0, sc.f1 = 12, 34
    sc.box((0,-.5,-6), (11,1,34), (84,78,102), mat=1)
    for x in (-5.2,5.2):
        sc.box((x,4,-6), (.6,8,34), (104,84,120), mat=2)
    sc.box((-3.6,4,-13), (3.2,8,.6), (104,84,120), mat=2)
    sc.box((3.6,4,-13), (3.2,8,.6), (104,84,120), mat=2)
    sc.box((0,6.4,-13), (4,3.2,.6), (104,84,120), mat=2)
    for x in (-2.1,2.1): sc.box((x,2.45,-12.7), (.3,4.9,.4), (38,26,40), bevel=.06)
    sc.box((0,4.95,-12.7), (4.5,.3,.4), (38,26,40), bevel=.06)
    if door_open > 0:
        sc.box((0,2.4,-13.3), (4,4.8,.1), (255,240,235), em=.45+.35*door_open)
        sc.lights.append((0,2.5,-11.6, 1.3*door_open,1.0*door_open,.9*door_open, 13))
    a = door_open*1.7
    for s_ in (-1,1):
        rot = Ry(s_*a)
        hinge = np.array((s_*1.95,2.4,-12.85))
        sc.box(hinge + rot @ np.array((-s_*.97,0,0)), (1.92,4.75,.22), (178,30,44), rot, .05)
        sc.box(hinge + rot @ np.array((-s_*1.65,-.2,.2)), (.14,.4,.14), (255,206,90), rot, .04, em=.7)
    sc.box((0,5.55,-12.6), (1.6,.3,.12), (255,48,64), em=.6+.4*abs(math.sin(t*3)))
    sc.lights.append((0,4.6,-11.4, 1.0*red,.12*red,.16*red, 10))
    for i,z in enumerate((-8,-2,4)):
        fl = .35 if (math.sin(t*23+i*2.7) > .86) else 1.
        for x in (-4.75,4.75):
            sc.box((x,4.3,z), (.2,.9,.4), (130,110,255), bevel=.05, em=.9*fl)
            sc.lights.append((x*.82,4.2,z, .34*fl,.28*fl,.82*fl, 7.5))

def pixels(sc, center, t, k, color, n=70):
    """cubes drifting off a fading character"""
    rnd = random.Random(3)
    for i in range(n):
        ph = (t*rnd.uniform(.35,.8) + rnd.random()) % 1
        x = center[0] + rnd.uniform(-.8,.8) + math.sin(t+i)*.1
        y = rnd.uniform(.2,3.0) + ph*1.8
        z = center[2] + rnd.uniform(-.5,.5)
        s = round(.13*(1-ph)*k, 2)
        if s > .01: sc.box((x,y,z), (s,s,s), color, Ry(t+i), 0, em=.8)

# ---------------- 2D overlays ----------------
def blit(img, rgba, cx, cy, scale=1., alpha=1.):
    if scale != 1.:
        rgba = cv2.resize(rgba, None, fx=scale, fy=scale, interpolation=cv2.INTER_LINEAR)
    h, w = rgba.shape[:2]
    x, y = int(cx - w/2), int(cy - h/2)
    x0, y0, x1, y1 = max(0,x), max(0,y), min(W,x+w), min(H,y+h)
    if x1 <= x0 or y1 <= y0: return
    o = rgba[y0-y:y1-y, x0-x:x1-x]
    a = (o[..., 3:4].astype(np.uint16) * int(alpha*256)) >> 8
    roi = img[y0:y1, x0:x1]
    roi[:] = ((o[..., :3].astype(np.uint16)*a + roi.astype(np.uint16)*(255-a) + 127) // 255).astype(np.uint8)

def font(sz, f=None): return ImageFont.truetype(f or FONT, sz)
_tc = {}
def caption_img(text, size=84):
    """*word* = highlighted"""
    key = (text, size)
    if key in _tc: return _tc[key]
    f = font(size); words = []; hi = False
    for w in text.split():
        start = w.startswith('*'); end = w.rstrip('.,!?…').endswith('*')
        if start: hi = True
        words.append((w.replace('*',''), hi))
        if end: hi = False
    lines, cur = [], []
    for w in words:
        test = ' '.join(x for x,_ in cur+[w])
        if cur and f.getlength(test) > 860: lines.append(cur); cur = [w]
        else: cur.append(w)
    lines.append(cur)
    lh = int(size*1.22)
    im = Image.new('RGBA', (1000, lh*len(lines)+50), (0,0,0,0)); d = ImageDraw.Draw(im)
    sp = f.getlength(' ')
    for i, ln in enumerate(lines):
        total = sum(f.getlength(w) for w,_ in ln) + sp*(len(ln)-1)
        x = (1000-total)/2; y = 16+i*lh
        for w, h in ln:
            d.text((x+3,y+10), w, font=f, fill=(0,0,0,150), stroke_width=11, stroke_fill=(0,0,0,150))
            d.text((x,y), w, font=f, fill=(255,224,48) if h else (255,255,255), stroke_width=11, stroke_fill=(12,10,20))
            x += f.getlength(w)+sp
    _tc[key] = np.array(im); return _tc[key]

def bubble_img(text):
    key = ('b', text)
    if key in _tc: return _tc[key]
    f = font(52); tw = int(f.getlength(text)); w, h = tw+84, 180
    im = Image.new('RGBA', (w, h), (0,0,0,0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((4,4,w-4,128), 46, fill=(255,255,255,250), outline=(20,18,30), width=6)
    d.polygon([(w/2-28,124),(w/2+28,124),(w/2,172)], fill=(255,255,255,250))
    d.line([(w/2-30,126),(w/2,172),(w/2+30,126)], fill=(20,18,30), width=6, joint='curve')
    d.text((w/2,66), text, font=f, fill=(22,20,32), anchor='mm')
    _tc[key] = np.array(im); return _tc[key]

def players_img(rows, glitch=0., gone=False):
    im = Image.new('RGBA', (780, 640), (0,0,0,0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0,0,779,639), 36, fill=(18,18,30,235), outline=(255,255,255,70), width=3)
    d.text((44,58), 'PLAYERS ONLINE', font=font(46), fill=(255,255,255), anchor='lm')
    n = 3 if gone else 4
    d.text((736,58), str(n), font=font(46), fill=(110,230,150), anchor='rm')
    rnd = random.Random(int(glitch*997))
    y = 120
    for name, col in rows:
        me = name == 'Sami (you)'
        if me and gone: continue
        dx = int(rnd.uniform(-60,60)*glitch) if me else 0
        d.rounded_rectangle((28+dx,y,752+dx,y+108), 24, fill=(120,32,48) if me and glitch>0 else (44,44,66))
        d.rounded_rectangle((52+dx,y+22,116+dx,y+86), 14, fill=col)
        txt = name
        if me and glitch > .35: txt = ''.join(rnd.choice('#?%_@') if rnd.random()<glitch else ch for ch in name)
        d.text((146+dx,y+55), txt, font=font(44), fill=(255,255,255), anchor='lm')
        y += 124
    return np.array(im)

def chat_img(msgs):
    """msgs: (name, colour, text)"""
    hh = 110 + 150*len(msgs)
    im = Image.new('RGBA', (940, hh), (0,0,0,0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0,0,939,hh-1), 36, fill=(16,16,28,232), outline=(255,255,255,70), width=3)
    d.text((40,52), 'PRIVATE CHAT', font=font(36), fill=(150,150,180), anchor='lm')
    y = 100
    for name, col, text in msgs:
        d.text((40,y+22), name, font=font(40), fill=col, anchor='lm')
        sz = 48
        while font(sz).getlength(text) > 850: sz -= 2
        d.text((40,y+88), text, font=font(sz), fill=(255,255,255), anchor='lm')
        y += 150
    return np.array(im)

def card_img():
    im = Image.new('RGBA', (760, 640), (0,0,0,0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0,0,759,639), 40, fill=(20,20,34,240), outline=(70,220,235), width=5)
    d.rounded_rectangle((280,50,480,250), 40, fill=(34,36,58))
    d.rounded_rectangle((310,100,450,225), 24, fill=(176,186,204))
    for x in (332,394): d.rectangle((x,145,x+36,163), fill=(60,235,255))
    d.text((380,318), 'Zed', font=font(72), fill=(255,255,255), anchor='mm')
    d.text((380,398), 'last online: 3 years ago', font=font(38), fill=(160,160,190), anchor='mm')
    st = Image.new('RGBA', (560,150), (0,0,0,0)); s = ImageDraw.Draw(st)
    s.rounded_rectangle((4,4,556,146), 20, fill=(20,20,34,200), outline=(255,58,72), width=11)
    s.text((280,76), 'BANNED', font=font(96), fill=(255,58,72), anchor='mm')
    st = st.rotate(9, expand=True, resample=Image.BICUBIC)
    im.alpha_composite(st, ((760-st.width)//2, 405))
    return np.array(im)

def board_img(names, title='DELETED PLAYERS', new=None):
    im = Image.new('RGBA', (800, 760), (0,0,0,0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0,0,799,759), 30, fill=(22,12,20,238), outline=(190,40,56), width=8)
    d.text((400,80), title, font=font(52), fill=(255,82,96), anchor='mm')
    y = 180
    for nm in names:
        d.text((400,y), nm, font=font(54), fill=(180,170,185), anchor='mm')
        w = font(54).getlength(nm)
        d.line((400-w/2-20,y+4,400+w/2+20,y-4), fill=(255,58,72), width=8)
        y += 100
    if new is not None:
        d.text((400,590), 'TONIGHT:', font=font(46), fill=(255,255,255), anchor='mm')
        d.text((400,678), new, font=font(92), fill=(255,224,48), anchor='mm')
    return np.array(im)

def big_img(text, size=190, color=(255,255,255), stroke=(200,28,48)):
    key = ('big', text, size, color)
    if key in _tc: return _tc[key]
    f = font(size, FONT2); w = int(f.getlength(text))+80
    im = Image.new('RGBA', (w, int(size*1.6)), (0,0,0,0)); d = ImageDraw.Draw(im)
    d.text((w/2, size*.8), text, font=f, fill=color, anchor='mm', stroke_width=12, stroke_fill=stroke)
    _tc[key] = np.array(im); return _tc[key]

def glitch(img, k, seed):
    rnd = random.Random(seed)
    for _ in range(int(14*k)):
        y = rnd.randrange(0, H-90); h = rnd.randrange(8, 90); dx = int(rnd.uniform(-90,90)*k)
        img[y:y+h] = np.roll(img[y:y+h], dx, axis=1)
    s = int(16*k)
    if s:
        img[..., 0] = np.roll(img[..., 0], s, axis=1); img[..., 2] = np.roll(img[..., 2], -s, axis=1)
    return img
