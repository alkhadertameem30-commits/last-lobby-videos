"""Stick-figure style, batch 1: desert + ocean (voice = Bill, imported from mp3 by vimport.py)."""
import sys, os, pickle, math, random, multiprocessing as mp
import numpy as np, cv2, soundfile as sf
import shorts
from more4 import *            # stick(), small_caption(), frame4(), sfx helpers, snowfall(), cave_bg ...

SAND = (236,206,150)
_sk = {}
def sk(name, top, bot):
    if name not in _sk: _sk[name] = make_sky(top, bot, not name.startswith(('dnight','ddusk')))
    return _sk[name]

# ---------------------------------------------------------------- 2D helpers
def disc(img, c, r, col, glow=0):
    if glow:
        ov = img.copy(); cv2.circle(ov, (int(c[0]),int(c[1])), int(r*glow), col, -1, AA)
        ov = cv2.GaussianBlur(ov, (0,0), r*glow*.35); img = cv2.addWeighted(ov, .55, img, .45, 0)
    cv2.circle(img, (int(c[0]),int(c[1])), int(r), col, -1, AA); return img
def shimmer(img, t, y0=700, y1=1100, amp=7):
    h, w = img.shape[:2]; mx, my = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32))
    k = np.clip(1-abs(my-(y0+y1)/2)/((y1-y0)/2), 0, 1)
    mx = mx + (np.sin(my*.05+t*5)*amp*k).astype(np.float32)
    return cv2.remap(img, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
def lying(img, x, y, s, t, ang=90, **kw):
    """draw a stick figure on a flat layer, rotate it about its middle, paste it with its middle at (x, y)"""
    M = (255,0,255); lay = np.full(img.shape, M, np.uint8)
    mid = (img.shape[1]/2, img.shape[0]/2)
    stick(lay, mid[0], mid[1]+3.6*s, s, t, **kw)                      # feet 3.6 units below the pivot
    R = cv2.getRotationMatrix2D(mid, ang, 1.0); R[0,2] += x-mid[0]; R[1,2] += y-mid[1]
    lay = cv2.warpAffine(lay, R, (img.shape[1], img.shape[0]), flags=cv2.INTER_LINEAR, borderValue=M)
    mask = (np.abs(lay.astype(int)-np.array(M)).sum(2) > 90)
    img[mask] = lay[mask]; return img
def drops(img, hx, hy, t, n=5, s=1.0):
    for i in range(n):
        k = (t*1.1 + i/n) % 1.0; x = hx + (i-n/2)*22*s + math.sin(i*3)*8; y = hy + k*150*s
        cv2.ellipse(img, (int(x),int(y)), (int(7*s*(1-k*.4)), int(11*s*(1-k*.4))), 0, 0, 360, (255,190,90), -1, AA)
def pillbox(img, text, col, cx, cy, sc_=1.2, t=0):
    ov = pill(text, col); ov = cv2.resize(ov, None, fx=sc_, fy=sc_); blit(img, ov, cx, cy+4*math.sin(t*3), 1.0)

# ---------------------------------------------------------------- 3D desert
def cactus(sc, x, z, k=1.0):
    g = (70,150,84)
    sc.box((x,1.3*k,z), (.5*k,2.6*k,.5*k), g, bevel=.2*k)
    sc.box((x-.55*k,1.7*k,z), (.9*k,.34*k,.34*k), g, bevel=.12*k); sc.box((x-.85*k,2.15*k,z), (.34*k,.9*k,.34*k), g, bevel=.12*k)
    sc.box((x+.55*k,1.3*k,z), (.9*k,.34*k,.34*k), g, bevel=.12*k); sc.box((x+.85*k,1.75*k,z), (.34*k,.9*k,.34*k), g, bevel=.12*k)
def rock(sc, x, z, w=2.5, h=1.6, d=2.0, col=(170,120,92)):
    sc.box((x,h/2,z), (w,h,d), col, bevel=.4)
def desert_bg(kind='day', extra=None):
    sc = Scene()
    pal = {'day':((70,150,235),(255,232,180),(.78,.74,.66),(.96,.86,.68),SAND),
           'hot':((120,170,230),(255,224,160),(.84,.78,.66),(.99,.9,.7),(244,214,150)),
           'dusk':((70,60,130),(255,150,100),(.6,.5,.5),(.9,.6,.5),(190,140,120)),
           'night':((6,10,36),(30,40,86),(.26,.3,.5),(.08,.1,.22),(58,62,92)),
           'dawn':((90,120,200),(255,190,150),(.7,.62,.62),(.97,.78,.62),(226,184,140))}[kind]
    sc.sky = sk('d'+kind, pal[0], pal[1]); sc.amb = pal[2]; sc.scol = tuple(v*.6 for v in pal[2]); sc.fog = pal[3]; sc.f0, sc.f1 = 30, 150
    sc.box((0,-.5,-30), (300,1,260), pal[4], mat=0)
    rnd = random.Random(11)
    for i in range(9):
        x = -60 + i*15 + rnd.uniform(-5,5); z = -50 - rnd.uniform(0,40)
        sc.box((x,2,z), (rnd.uniform(24,36), rnd.uniform(5,9), rnd.uniform(14,22)), tuple(int(v*.97) for v in pal[4]), bevel=2.8)
    for x,z in ((-9,-14),(8,-20),(-4,-30),(13,-9)): cactus(sc, x, z, rnd.uniform(.9,1.4))
    for x,z in ((-12,-8),(10,-16),(5,-34)): rock(sc, x, z, rnd.uniform(2,4), rnd.uniform(1,2.4), rnd.uniform(2,3), tuple(int(v*(.55 if kind=='night' else 1)) for v in (178,128,96)))
    if extra: extra(sc)
    return sc
def dview(kind, t, d, a, b, g0=(0,2.2,-8), g1=None, fov=46, extra=None):
    sc = desert_bg(kind, extra); return shoot(sc, cam(t, d, a, b, g0, g1 or g0, fov, .0))

# ---------------------------------------------------------------- 3D ocean
def ocean_bg(kind='day', extra=None):
    sc = Scene(); sc.sky = sk('o'+kind, (70,150,235), (200,232,255)) if kind == 'day' else sk('o'+kind, (80,110,190), (255,200,160))
    sc.amb = (.8,.78,.74); sc.scol = (.55,.5,.42); sc.fog = (.8,.9,1.); sc.f0, sc.f1 = 40, 190
    sc.box((0,-1.6,-70), (500,1,300), (36,124,196))                          # sea
    for i in range(14): sc.box((-20+i*3.2, -1.05, -12-(i%5)*9), (2.4, .12, .5), (235,246,255))   # foam
    sc.box((0,-.35,22), (300,1,26), (240,222,170), mat=0)                    # beach
    sc.box((0,-.85,9.5), (300,.6,2.2), (92,168,214))                         # shallow strip
    rnd = random.Random(3)
    for x in (-14,-10,12,16): sc.box((x,.5,20), (.16,1.0,.16), (150,110,70)); sc.box((x,1.25,20), (1.6,.1,1.0), (232,92,92), Rz(.1)) if False else sc.box((x,1.2,20), (1.8,.12,1.1), (232,92,92))
    if extra: extra(sc)
    return sc
def oview(kind, t, d, a, b, g0=(0,.5,0), g1=None, fov=46, extra=None):
    sc = ocean_bg(kind, extra); return shoot(sc, cam(t, d, a, b, g0, g1 or g0, fov, .0))
def waterline(img, y, t, col=(40,130,200), a=.72, amp=10):
    """water in front of a figure: translucent band with a wavy top"""
    h, w = img.shape[:2]; xs = np.arange(0, w+20, 20)
    top = np.array([(x, y+math.sin(x*.012+t*2.4)*amp) for x in xs], np.int32)
    poly = np.vstack([top, [(w+20,h),(0,h)]]); lay = img.copy()
    cv2.fillPoly(lay, [poly], col, AA); img = cv2.addWeighted(lay, a, img, 1-a, 0)
    cv2.polylines(img, [top], False, (240,250,255), 5, AA); return img

# ================================================================ DESERT SHOTS
def d_hook(t,d):
    img = dview('hot', t, d, (0,3.6,12), (0,3.4,9.5), (0,2.0,-8), None, 52)
    img = shimmer(img, t, 760, 1100, 6)
    stick(img, 540, 1330, 52, t, 'worry', 'none', coat=(205,170,110), walk=0, armL=20, armR=20, lean=.1)
    return img
def d_sun(t,d):
    img = dview('hot', t, d, (0,3.2,10), (0,3.0,8.4), (0,2.4,-8), None, 48)
    img = disc(img, (820, lerp(560,230,ease(t/d))), 110, (255,246,200), 3.2)
    top = stick(img, 540, 1520, 108, t, 'worry', 'none', coat=(205,170,110), armL=20, armR=140)
    drops(img, top[0]+40, top[1]+170, t, 5, 1.3)
    return img
def d_go(t,d):
    img = dview('hot', t, d, (0,3.4,12), (0,3.4,0), (0,2.0,-12), None, 52)
    img = shimmer(img, t, 700, 1050, 7)
    stick(img, 540, 1280, 58, t, 'grit', 'none', coat=(205,170,110), walk=1.0, armL=35, armR=35, lean=.4)
    return img
def d_burn(t,d):
    img = dview('hot', t, d, (0,3.0,8), (0,2.9,7), (0,2.2,-8), None, 48)
    stick(img, 420+lerp(-30,20,t/d), 1560, 110, t, 'sad', 'none', coat=(205,170,110), walk=.3, armL=25, armR=90, lean=.35)
    lv = max(.06, 1-t/d*.95); x0, y0 = 790, 700                       # canteen draining
    cv2.rectangle(img, (x0-60,y0-90), (x0+60,y0+110), (230,230,236), -1); cv2.rectangle(img, (x0-60,y0-90), (x0+60,y0+110), BLK, 7, AA)
    cv2.rectangle(img, (x0-48,int(y0+100-190*lv)), (x0+48,y0+100), (80,170,255), -1); cv2.rectangle(img, (x0-24,y0-130), (x0+24,y0-90), BLK, -1)
    return img
def d_shade(t,d):
    def ex(sc):
        sc.box((.5,2.4,-3.5), (7,.7,4.2), (150,104,82), bevel=.3); sc.box((-2.9,1.2,-3.5), (1.6,2.4,4), (140,96,76), bevel=.3)
        sc.box((.5,1.2,-5.2), (7,2.4,1), (132,90,70), bevel=.2)
    img = dview('hot', t, d, (0,3.6,9), (0,3.4,8.2), (0,1.9,-4), None, 50, ex)
    k = ease(min(1, t/(d*.7)))
    stick(img, lerp(220,560,k), 1360, 70, t, 'happy' if k > .95 else 'worry', 'none', coat=(205,170,110), walk=1-k, armL=20, armR=20)
    return img
def d_still(t,d):
    def ex(sc):
        sc.box((.5,2.4,-3.5), (7,.7,4.2), (150,104,82), bevel=.3); sc.box((.5,1.2,-5.2), (7,2.4,1), (132,90,70), bevel=.2)
    img = dview('hot', t, d, (0,3.0,7.2), (0,2.9,6.4), (0,1.6,-4), None, 50, ex)
    lying(img, 560, 1420, 60, t, 90, mood='flat', hat='none', coat=(205,170,110), armL=12, armR=12, breath=True, bob=False)
    for i,(x,y) in enumerate(((820,980),(220,990))):
        k = (t*.6+i*.5) % 1.0; cv2.putText(img, 'z', (int(x), int(y-k*70)), cv2.FONT_HERSHEY_DUPLEX, 2.2+k, (255,255,255), 5, AA) if False else None
    return img
def d_sweat(t,d):
    img = cave_bg(t, (255,206,140), (255,236,196)); cv2.rectangle(img, (0,1450), (W,H), (232,206,160), -1)
    top = stick(img, 540, 1620, 150, t, 'worry', 'none', coat=(205,170,110), armL=20, armR=20)
    drops(img, top[0]+20, top[1]+200, t, 7, 1.8)
    pillbox(img, 'SWEATING = LOSING WATER', (255,120,100), 540, 250, 1.15, t)
    pillbox(img, 'KEEP STILL', (130,255,150), 540, 380, 1.15, t) if t > d*.45 else None
    return img
def d_night(t,d):
    img = dview('night' if t > d*.55 else 'dusk', t, d, (0,3.2,10), (0,3.0,8.8), (0,2.4,-8), None, 50)
    img = shimmer(img, t, 700, 950, 3)
    stick(img, 540, 1470, 82, t, 'flat', 'none', coat=(205,170,110), armL=18, armR=18)
    rnd = random.Random(2)
    for i in range(70):
        x, y = rnd.uniform(0,W), rnd.uniform(0,680)
        if t > d*.5: cv2.circle(img, (int(x),int(y)), rnd.choice((2,2,3,4)), (255,255,235), -1, AA)
    return img
def d_cool(t,d):
    img = cave_bg(t, (14,20,52), (50,62,110)); cv2.rectangle(img, (0,1450), (W,H), (64,64,96), -1)
    k = ease(t/d); a, b = int(lerp(45,15,k)), 0
    stick(img, 540, 1640, 150, t, 'happy', 'none', coat=(205,170,110), armL=60, armR=60)
    cv2.rectangle(img, (110,520), (170,1080), (232,232,240), -1); cv2.rectangle(img, (110,520), (170,1080), BLK, 7, AA)
    cv2.rectangle(img, (120,int(lerp(560,900,k))), (160,1070), (255,100,90), -1); cv2.circle(img, (140,1100), 48, (255,100,90), -1, AA); cv2.circle(img, (140,1100), 48, BLK, 7, AA)
    pillbox(img, f'{a}°C', (255,224,120) if a > 28 else (130,230,255), 540, 330, 1.8, t)
    return img
def d_stars(t,d):
    def ex(sc):
        for i in range(14): sc.box((-9+i*1.4,.3,-60), (.5,.5,.5), (255,236,150), em=1.0)
    img = dview('night', t, d, (0,3.4,12), (0,3.4,3), (0,2.4,-30), None, 52, ex)
    rnd = random.Random(5)
    for i in range(120):
        x, y = rnd.uniform(0,W), rnd.uniform(0,760); cv2.circle(img, (int(x),int(y)), rnd.choice((2,2,3,4)), (255,255,235), -1, AA)
    stick(img, 540, 1300, 56, t, 'happy', 'none', coat=(205,170,110), walk=1.0, armL=30, armR=30, lean=.15)
    return img
def d_truck(t,d):
    def ex(sc):
        z = lerp(-40,-9,ease(t/d)); sc.box((4.6,1.1,z), (2.6,2.2,5), (220,70,60), bevel=.2); sc.box((4.6,2.1,z+1.4), (2.4,1.2,1.8), (180,226,250), bevel=.15)
        sc.box((4.6,.35,z), (3,.7,5.4), (50,52,60), bevel=.1)
    img = dview('dawn', t, d, (0,3.4,10), (0,3.2,8.4), (0,2.2,-8), None, 50, ex)
    stick(img, 300, 1460, 90, t, 'happy', 'none', coat=(205,170,110), armL=15, armR=165 if int(t*2)%2 else 140)
    return img
def d_end(t,d):
    img = dview('dawn', t, d, (0,3.2,9), (0,3.0,7.6), (0,2.3,-8), None, 48)
    stick(img, 540, 1500, 105, t, 'happy', 'none', coat=(205,170,110), armL=15, armR=165)
    return img

D_LINES = [
 ('d_hook','Stranded in the desert, with no water and no map.',.3,[('whoosh',.2)]),
 ('d_sun','The sun was already climbing.',.3,[('riser',.1)]),
 ('d_go','Every instinct said... start walking!',.3,[('steps',.4)]),
 ('d_burn','But walking in the heat... burns the water he had left.',.3,[('heart',1.4)]),
 ('d_shade','So he did the opposite... he found shade, and stopped.',.3,[('pop',1.9)]),
 ('d_still','He lay still through the hottest hours... breathing through his nose.',.3,[('breath',2.4)]),
 ('d_sweat','Because sweating... is how you lose water fastest.',.3,[('ding',.2),('ding',1.9)]),
 ('d_night','When the sun went down... the desert changed.',.3,[('down',.2)]),
 ('d_cool','The air cooled... and now, walking was safe.',.3,[('up',.2)]),
 ('d_stars','He followed the stars... toward the glow of a distant road.',.3,[('steps',.2)]),
 ('d_truck','By sunrise... he spotted a truck.',.3,[('ding',1.2)]),
 ('d_end','The desert did not beat him... patience did.',1.0,[('up',.2),('pop',1.5)]),
]
# ================================================================ OCEAN SHOTS
def o_pull(t,d):
    img = oview('day', t, d, (0,3.0,16), (0,2.8,13), (0,1.0,-6), None, 52)
    img = waterline(img, 1430, t, amp=14)
    stick(img, 430+lerp(0,160,t/d), 1330, 60, t, 'shock', 'none', coat=(240,90,90), armL=140, armR=140, bob=True)
    for i in range(3): cv2.arrowedLine(img, (330+i*50, 1000+i*60), (330+i*50+170, 1000+i*60-20), (255,255,255), 12, AA, tipLength=.4) if False else None
    return img
def o_swim(t,d):
    img = cave_bg(t, (100,170,240), (210,236,255)); cv2.rectangle(img, (0,640), (W,1050), (60,150,220), -1)
    x = 540+math.sin(t*3)*8
    top = stick(img, x, 1300, 130, t, 'grit', 'beanie', coat=(240,90,90), hatc=(255,255,255), armL=120+50*math.sin(t*9), armR=120-50*math.sin(t*9), bob=False)
    img = waterline(img, 1130, t, (40,130,200), .88, 12)
    cv2.putText(img, 'SHORE', (60, 760), cv2.FONT_HERSHEY_DUPLEX, 2.2, (255,255,255), 7, AA) if False else None
    cv2.arrowedLine(img, (900,900), (600,900), (255,255,255), 16, AA, tipLength=.3)
    return img
def o_drift(t,d):
    img = oview('day', t, d, (0,3.0,13), (0,2.8,19), (0,1.0,-6), None, 52)
    img = waterline(img, lerp(1330,1230,t/d), t, amp=16)
    stick(img, 540, lerp(1240,1200,t/d), lerp(70,38,ease(t/d)), t, 'worry', 'beanie', coat=(240,90,90), hatc=(255,255,255), armL=110, armR=90)
    pillbox(img, 'FARTHER...', (255,120,100), 540, 420, 1.3, t) if t > d*.4 else None
    return img
def o_panic(t,d):
    img = cave_bg(t, (130,180,235), (214,236,255))
    top = stick(img, 540+math.sin(t*30)*4, 1500, 130, t, 'shock', 'beanie', coat=(240,90,90), hatc=(255,255,255), armL=150, armR=150, bob=False)
    img = waterline(img, 1260+math.sin(t*5)*10, t, (40,130,200), .9, 18)
    rnd = random.Random(1)
    for i in range(18):
        k = (t*1.6+i/18) % 1.0; cv2.circle(img, (int(540+rnd.uniform(-330,330)), int(1200-k*220)), int(10+rnd.uniform(0,16)), (240,250,255), -1, AA)
    return img
def o_rule(t,d):
    img = oview('day', t, d, (0,3.0,10), (0,2.9,8.6), (0,1.6,0), None, 48)
    top = stick(img, 540, 1480, 112, t, 'worry' if t < d*.5 else 'happy', 'beanie', coat=(240,90,90), hatc=(255,255,255), armL=15, armR=150 if t > d*.5 else 15)
    pillbox(img, 'ONE RULE', (255,224,120), 540, 420, 1.6, t) if t > d*.3 else None
    return img
def topdown(img, t, arrow_off=False, path=None, figp=None, label=None):
    cv2.rectangle(img, (0,0), (W,H), (40,130,200), -1)                       # sea
    cv2.rectangle(img, (0,1330), (W,H), (240,222,170), -1)                   # beach
    for i in range(7):
        y = 1240-i*150 + (math.sin(t*2+i)*8); cv2.line(img, (0,int(y)), (W,int(y)), (170,214,244), 8, AA)
    ch = np.array([(430,1330),(650,1330),(700,200),(380,200)], np.int32); lay = img.copy()
    cv2.fillPoly(lay, [ch], (90,190,230), AA); img[:] = cv2.addWeighted(lay, .8, img, .2, 0)
    for k in range(6):
        y = 1280-((t*180+k*210) % 1100); cv2.arrowedLine(img, (540,int(y+120)), (540,int(y)), (255,255,255), 14, AA, tipLength=.5)
    return img
def o_diagram(t,d):
    img = np.zeros((H,W,3), np.uint8); topdown(img, t)
    pillbox(img, 'RIP CURRENT', (255,224,120), 540, 300, 1.35, t)
    cv2.putText(img, 'BEACH', (380,1640), cv2.FONT_HERSHEY_DUPLEX, 3.0, (120,90,50), 8, AA)
    return img
def o_escape(t,d):
    img = np.zeros((H,W,3), np.uint8); topdown(img, t)
    k = ease(t/d); cv2.circle(img, (540,int(lerp(1220,520,k))), 40, (255,255,255), -1, AA); cv2.circle(img, (540,int(lerp(1220,520,k))), 40, BLK, 8, AA)
    pillbox(img, "CAN'T BEAT IT" if t < d*.5 else 'ESCAPE IT', (255,120,100) if t < d*.5 else (130,255,150), 540, 300, 1.35, t)
    return img
def o_float(t,d):
    img = cave_bg(t, (130,190,240), (220,240,255))
    lying(img, 540, 1250, 90, t, 90+4*math.sin(t*2), mood='flat', hat='beanie', coat=(240,90,90), hatc=(255,255,255), armL=40, armR=40, bob=False)
    img = waterline(img, 1290+math.sin(t*2)*10, t, (40,130,200), .8, 14)
    return img
def o_side(t,d):
    img = np.zeros((H,W,3), np.uint8); topdown(img, t, True)
    k = ease(t/d); x = lerp(540,200,k); y = lerp(900,880,k)
    cv2.arrowedLine(img, (540,900), (170,880), (255,255,120), 18, AA, tipLength=.2)
    cv2.circle(img, (int(x),int(y)), 40, (255,255,255), -1, AA); cv2.circle(img, (int(x),int(y)), 40, BLK, 8, AA)
    pillbox(img, 'SWIM SIDEWAYS', (255,224,120), 540, 300, 1.3, t)
    return img
def o_free(t,d):
    img = np.zeros((H,W,3), np.uint8); topdown(img, t, True)
    cv2.line(img, (230,880), (430,880), (255,255,120), 10, AA); cv2.line(img, (230,850), (230,910), (255,255,120), 10, AA); cv2.line(img, (430,850), (430,910), (255,255,120), 10, AA); cv2.putText(img, '30 FT', (232,830), cv2.FONT_HERSHEY_DUPLEX, 2.4, (255,255,255), 9, AA)
    cv2.circle(img, (190,880), 40, (255,255,255), -1, AA); cv2.circle(img, (190,880), 40, BLK, 8, AA)
    pillbox(img, 'THE PULL IS GONE', (130,255,150), 540, 300, 1.3, t)
    return img
def o_home(t,d):
    img = oview('day', t, d, (0,3.0,13), (0,2.8,9), (0,1.0,0), None, 52)
    k = ease(t/d); img = waterline(img, lerp(1230,1330,k), t, amp=16)
    stick(img, 540, lerp(1200,1400,k), lerp(40,86,k), t, 'happy', 'beanie', coat=(240,90,90), hatc=(255,255,255), armL=60, armR=60)
    return img
def o_end(t,d):
    img = oview('day', t, d, (0,2.8,9), (0,2.7,7.8), (0,1.8,0), None, 48)
    stick(img, 540, 1500, 108, t, 'happy', 'beanie', coat=(240,90,90), hatc=(255,255,255), armL=15, armR=165)
    return img

O_LINES = [
 ('o_pull','The current grabbed him... and dragged him away from the beach.',.3,[('gust',.2,)]),
 ('o_swim','He swam with everything he had... straight back toward the shore.',.3,[('crunch',0)]),
 ('o_drift','But the harder he swam... the farther he drifted.',.3,[('down',1.4)]),
 ('o_panic','Panic took over... and his arms were burning.',.3,[('heart',.6)]),
 ('o_rule','Then he remembered one rule.',.3,[('ding',.8)]),
 ('o_diagram','A rip current is narrow... but powerful.',.3,[('pop',.2)]),
 ('o_escape',"You can't beat it... but you can escape it.",.3,[('boom',.2),('up',1.7)]),
 ('o_float','So he stopped fighting... and floated.',.3,[('breath',.2)]),
 ('o_side','Then he swam sideways... along the beach.',.3,[('whoosh',.2)]),
 ('o_free','Just thirty feet... and the pull was gone.',.3,[('ding',1.6)]),
 ('o_home','The waves carried him home... to the shore.',.3,[('up',.2)]),
 ('o_end','He did not fight the ocean... he outsmarted it.',1.0,[('up',.2),('pop',1.5)]),
]
OKSFX = {'tick','ding','pop','up','down','whoosh','heart','boom','steps','glitch','sting'}
VIDEOS5 = {
 'he_didnt_move_in_the_desert': dict(mood='dark', lines=[(a,b,c,[(s[0],s[1]) for s in e if s[0] in OKSFX]) for a,b,c,e in D_LINES], noise='wind', calm='d_night'),
 'he_stopped_fighting_the_ocean': dict(mood='dark', lines=[(a,b,c,[(s[0],s[1]) for s in e if s[0] in OKSFX]) for a,b,c,e in O_LINES], noise='waves', calm='o_float'),
}
XFX5 = {
 'he_didnt_move_in_the_desert': {0:[('gust',0,dict(d=2.8,g=.6))],1:[('riser',.2,dict(d=1.6,g=.4))],2:[('crunch',.5,dict(steps=5,gap=.3,g=.7))],3:[('chatter',2.2,dict(d=1.2,g=.25)),('gust',.4,dict(d=2.5,g=.5))],
                         4:[('crunch',0,dict(steps=3,gap=.45,g=.6))],5:[('breath',.6,{}),('breath',3.4,{})],6:[('gust',0,dict(d=2,g=.3))],7:[('chirp',1.6,dict(d=1.4,g=.35))],8:[('relief',.4,dict(g=.3))],
                         9:[('crunch',.2,dict(steps=5,gap=.4,g=.6))],10:[('chopper',0,dict(d=2.4,g=.5)),('whistle',2.2,dict(d=.7,g=.3))],11:[('relief',.2,dict(g=.45))]},
 'he_stopped_fighting_the_ocean': {0:[('gust',0,dict(d=2.6,g=.5))],1:[('gasp',.1,{}),('crunch',.6,dict(steps=6,gap=.35,g=.55))],2:[('gust',.4,dict(d=2.2,g=.5))],3:[('breath',.2,{}),('chatter',1.4,dict(d=1.4,g=.3))],
                         4:[('riser',.1,dict(d=1.2,g=.35))],5:[('creak',.4,{})],6:[('gust',0,dict(d=2.3,g=.4))],7:[('breath',.2,{}),('breath',2.5,{})],8:[('crunch',.3,dict(steps=5,gap=.32,g=.5))],9:[('relief',1.6,dict(g=.4))],
                         10:[('gust',0,dict(d=2.4,g=.4))],11:[('relief',.2,dict(g=.45)),('chirp',1.6,dict(d=1.2,g=.3))]},
}

def soundtrack5(name, plan):
    if name not in VIDEOS5: return _prev5(name, plan)
    from make import music as bed_
    SRr = shorts.SR; V = VIDEOS5[name]; starts = np.cumsum([0]+[p[1] for p in plan]); total = starts[-1]
    a = bed_('dark', total); x = np.interp(np.arange(int(total*SRr))*44100/SRr, np.arange(len(a)), a)*.5
    rnd = np.random.default_rng(2); n = len(x); tt = np.arange(n)/SRr
    nz = rnd.standard_normal(n); k = np.ones(40)/40; nz = np.convolve(np.convolve(nz, k, 'same'), k, 'same'); nz /= np.abs(nz).max()
    calm = starts[[p[0] for p in plan].index(V['calm'])]
    if V['noise'] == 'waves': env = (.5+.5*np.sin(2*np.pi*.11*tt))**1.5 + .15
    else: env = .6+.4*np.sin(2*np.pi*.13*tt)
    env = env*np.where(tt < calm, 1.0, np.clip(1-(tt-calm)/2.0, .15, 1))
    x = x + nz*.5*env
    x = np.pad(x, (0, max(0, int((total+3)*SRr)-len(x))))
    def add(a_, at, g=.5):
        i = int(at*SRr)
        if 0 <= i < len(x): m = min(len(a_), len(x)-i); x[i:i+m] += a_[:m]*g
    for i,(fn,text,tail,fx) in enumerate(V['lines']):
        if i: add(shorts.extra_sfx('whoosh')*.35, starts[i]-.1)
        for sname,when in fx: add(shorts.extra_sfx(sname), starts[i]+when)
        for sname,when,kw in XFX5[name].get(i, []): add(FX4[sname](**kw)*1.3, starts[i]+when, .5)
    return np.tanh(x[:int(total*SRr)])
_prev5 = shorts.soundtrack
shorts.soundtrack = soundtrack5
shorts.VIDEOS = VIDEOS5
shorts.__dict__.update({n_: f for n_, f in list(globals().items()) if callable(f) and n_[:2] in ('d_','o_')})
shorts.frame = frame4

if __name__ == '__main__':
    mode = sys.argv[1]; only = sys.argv[2:] or list(VIDEOS5)
    plans = pickle.load(open('seg/plans.pkl','rb'))
    for name in only:
        plan = plans[name]
        if mode == 'still':
            tiles = [cv2.resize(frame4(plan,i,plan[i][1]*.7), (270,480), interpolation=cv2.INTER_AREA) for i in range(len(plan))]
            while len(tiles)%7: tiles.append(np.zeros_like(tiles[0]))
            cv2.imwrite(f'seg/{name}.jpg', np.vstack([np.hstack(tiles[k_:k_+7]) for k_ in range(0,len(tiles),7)])[...,::-1])
        else:
            with mp.Pool(2) as pool:
                for o in pool.imap_unordered(shorts.shot, [(name,plan,i) for i in range(len(plan))]): pass
            shorts.mix(name, plan); print('done', name, flush=True)
