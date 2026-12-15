"""Stick-figure style, batch 2: quicksand + thin ice (voice = Bill, imported from mp3 by vimport.py)."""
import sys, os, pickle, math, random, multiprocessing as mp
import numpy as np, cv2, soundfile as sf
import shorts
from more5 import *            # stick(), lying(), dview(), pillbox(), drops(), shimmer(), cave_bg(), snow_bg(), FX4 ...

MUD = (104,78,56); RIM = (196,160,106); QCOAT = (205,170,110); ICOAT = (70,150,235)
def sky2d(top=(120,180,240), bot=(255,236,196)): return cave_bg(0, top, bot)
def reach_y(x, y, s, yt, lean=0.):
    """arm angles (deg) so both hands land on the horizontal line y=yt (figure feet at x,y, bob off)"""
    sy = y-4.88*s; L = 1.85*s; dy = yt-sy
    dx = math.sqrt(max(0, L*L-dy*dy)); lx = lean*s
    aL = math.degrees(math.atan2(dx, dy)); return aL, aL
def sunk(bg, draw, cut, x, s, fill=MUD, edge=RIM, xr=None, ring=True):
    """draw a figure on a copy of bg and hide everything under row `cut` (optionally only within columns xr)"""
    lay = bg.copy(); draw(lay); out = lay.copy()
    if xr is None: out[cut:] = bg[cut:]
    else: out[cut:, xr[0]:xr[1]] = bg[cut:, xr[0]:xr[1]]
    if ring:
        cv2.ellipse(out, (int(x),cut), (int(1.15*s),int(.26*s)), 0, 0, 180, fill, -1, AA)
        cv2.ellipse(out, (int(x),cut), (int(1.15*s),int(.26*s)), 0, 0, 360, edge, max(2,int(.05*s)), AA)
    return out

# ================================================================ QUICKSAND
def pit(img, cx, py, rx, ry, t):
    cv2.ellipse(img, (cx,py), (rx,ry), 0, 0, 360, RIM, -1, AA)
    cv2.ellipse(img, (cx,py), (int(rx*.93),int(ry*.9)), 0, 0, 360, MUD, -1, AA)
    for i in range(3):
        k = ((t*.3)+i/3) % 1.0
        cv2.ellipse(img, (cx,py), (int(rx*.9*k)+6,int(ry*.86*k)+3), 0, 0, 360, (132,102,74), 4, AA)
def ground2d(img, y0, col=(232,204,150)):
    cv2.rectangle(img, (0,y0), (W,H), col, -1); cv2.line(img, (0,y0), (W,y0), (250,226,176), 8, AA); return img
def qclose(t, kind='day'):
    img = sky2d((120,180,240), (255,236,196)) if kind == 'day' else sky2d((90,120,200), (255,190,150))
    return ground2d(img, 1230)

def q_foot(t,d):
    bg = dview('hot', t, d, (0,3.4,12), (0,3.2,10), (0,2.0,-8), None, 50)
    cx, py, rx, ry = 600, 1480, 430, 100; pit(bg, cx, py, rx, ry, t)
    w = ease(clamp(t/(d*.4))); x = lerp(170, 440, w); k = ease(clamp((t-d*.4)/(d*.35)))
    cut = py+10
    draw = lambda l: stick(l, x, cut+lerp(0,1.3,k)*60, 60, t, 'worry' if k > .05 else 'flat', 'none', coat=QCOAT, walk=1-w if w < 1 else 0, armL=22, armR=22, lean=.1)
    if k > 0: return sunk(bg, draw, cut, x, 60)
    draw(bg); return bg
def q_pull(t,d):
    bg = dview('hot', t, d, (0,3.0,9), (0,2.8,8), (0,2.0,-6), None, 48)
    cx, py, rx, ry = 540, 1500, 480, 125; pit(bg, cx, py, rx, ry, t); cut = py+10; k = ease(t/d)
    a = 75+55*math.sin(t*9)
    draw = lambda l: stick(l, 540, cut+lerp(1.4,2.4,k)*86, 86, t, 'grit', 'none', coat=QCOAT, armL=a, armR=150-a+20, lean=.25*math.sin(t*6))
    return sunk(bg, draw, cut, 540, 86)
def q_panic(t,d):
    bg = qclose(t); py = 1590; pit(bg, 540, py, 600, 150, t); cut = py+12; k = ease(t/d)
    draw = lambda l: stick(l, 540+math.sin(t*28)*3, cut+lerp(2.6,3.2,k)*130, 130, t, 'shock', 'none', coat=QCOAT, armL=150+12*math.sin(t*14), armR=150-12*math.sin(t*14), bob=False)
    img = sunk(bg, draw, cut, 540, 130); pillbox(img, 'PANIC', (255,110,100), 540, 330, 1.6, t); return img
def q_hold(t,d):
    bg = qclose(t); py = 1590; pit(bg, 540, py, 600, 150, t); cut = py+12; k = ease(t/d)
    a = 120+22*math.sin(t*12)
    draw = lambda l: stick(l, 540, cut+lerp(3.2,4.1,k)*130, 130, t, 'grit', 'none', coat=QCOAT, armL=a, armR=300-a, bob=False)
    img = sunk(bg, draw, cut, 540, 130)
    pillbox(img, 'THICK AND STICKY', (255,224,120), 540, 300, 1.3, t)
    if t > d*.45: pillbox(img, 'STRUGGLE = STUCK', (255,110,100), 540, 430, 1.3, t)
    return img
def q_think(t,d):
    bg = qclose(t); py = 1590; pit(bg, 540, py, 600, 150, t); cut = py+12
    draw = lambda l: stick(l, 540, cut+4.1*150, 150, t, 'worry', 'none', coat=QCOAT, armL=60, armR=60, bob=False)
    img = sunk(bg, draw, cut, 540, 150); pillbox(img, 'WAIT...', (255,224,120), 540, 330, 1.6, t); return img
def q_float(t,d):
    img = sky2d((130,190,240), (255,240,210)); cv2.rectangle(img, (0,1000), (W,H), MUD, -1); cv2.line(img, (0,1000), (W,1000), RIM, 10, AA)
    rnd = random.Random(8)
    for i in range(160): cv2.circle(img, (rnd.randint(0,W), rnd.randint(1030,H)), rnd.choice((2,3,4)), (126,96,70), -1)
    bg = img.copy(); bob = 6*math.sin(t*2)
    draw = lambda l: lying(l, 540, 975+bob, 92, t*.3, 90, mood='flat', hat='none', coat=QCOAT, armL=25, armR=25, breath=True, bob=False)
    out = sunk(bg, draw, 1006+int(bob), 540, 0, ring=False)
    for i in range(5):
        k = (t*.8+i/5) % 1.0; x = 190+i*175; y = 1560-k*430
        cv2.arrowedLine(out, (x,int(y+110)), (x,int(y)), (255,236,170), 14, AA, tipLength=.45)
    pillbox(out, 'YOU FLOAT', (130,255,150), 540, 330, 1.6, t); return out
def q_lean(t,d):
    bg = qclose(t); py = 1590; pit(bg, 540, py, 600, 150, t); cut = py+12; k = ease(t/d)
    draw = lambda l: stick(l, 540-lerp(0,60,k), cut+4.0*140, 140, t, 'worry' if k < .5 else 'flat', 'none', coat=QCOAT, armL=lerp(70,40,k), armR=lerp(70,40,k), lean=-lerp(0,.95,k), bob=False)
    return sunk(bg, draw, cut, 540, 140)
def q_arms(t,d):
    bg = qclose(t); py = 1590; pit(bg, 540, py, 600, 150, t); cut = py+12; k = ease(t/(d*.6))
    draw = lambda l: stick(l, 480, cut+4.0*140, 140, t, 'flat', 'none', coat=QCOAT, armL=lerp(40,100,k), armR=lerp(40,100,k), lean=-.95, breath=True, bob=False)
    return sunk(bg, draw, cut, 480, 140)
def q_stop(t,d):
    bg = qclose(t); py = 1590; pit(bg, 540, py, 600, 150, t); cut = py+12; k = ease(t/d)
    draw = lambda l: stick(l, 480, cut+lerp(4.0,3.5,k)*140, 140, t, 'flat' if k < .5 else 'happy', 'none', coat=QCOAT, armL=100, armR=100, lean=-.95, breath=True, bob=False)
    img = sunk(bg, draw, cut, 480, 140)
    if t > d*.35: pillbox(img, 'STOPPED SINKING', (130,255,150), 540, 330, 1.35, t)
    return img
def _floater(t, d, x0, x1, kind='hot'):
    bg = dview(kind, t, d, (0,3.2,10), (0,3.0,8.6), (0,2.0,-6), None, 48)
    cx, py, rx, ry = 540, 1480, 470, 115; pit(bg, cx, py, rx, ry, t); cut = py+6; x = lerp(x0, x1, ease(t/d)); bob = 4*math.sin(t*2)
    draw = lambda l: lying(l, x, py-18+bob, 84, t*.35, 90, mood='flat', hat='none', coat=QCOAT, armL=20, armR=20, walk=.8, bob=False)
    out = sunk(bg, draw, cut, x, 0, ring=False)
    cv2.ellipse(out, (int(x),cut), (300,22), 0, 0, 180, (132,102,74), 5, AA); return out
def q_legs(t,d): return _floater(t, d, 420, 470)
def q_inch(t,d): return _floater(t, d, 380, 850, 'hot')
def q_end(t,d):
    bg = dview('dawn', t, d, (0,3.2,9), (0,3.0,7.6), (0,2.3,-8), None, 48)
    pit(bg, 540, 1130, 260, 52, t)
    stick(bg, 540, 1560, 105, t, 'happy', 'none', coat=QCOAT, armL=15, armR=165)
    if t > d*.55: pillbox(bg, 'FLOAT', (130,255,150), 540, 330, 1.6, t)
    return bg

QS_LINES = [
 ('q_foot','His foot sank into the ground... and wouldn\'t come out.',.3,[('down',1.6)]),
 ('q_pull','He pulled harder... and sank even deeper.',.3,[('down',1.7)]),
 ('q_panic','Panic told him... to fight.',.3,[('heart',.3),('heart',.9)]),
 ('q_hold','But quicksand is thick... and it holds tighter, the harder you struggle.',.3,[('tick',2.4)]),
 ('q_think','Then he remembered something strange.',.3,[('ding',1.6)]),
 ('q_float','A human body... floats better than quicksand.',.3,[('up',1.3)]),
 ('q_lean','So he stopped pulling... and leaned back.',.3,[('whoosh',1.6)]),
 ('q_arms','He spread his arms... and relaxed.',.3,[('pop',.2)]),
 ('q_stop','Slowly, he stopped sinking.',.3,[('ding',1.0)]),
 ('q_legs','Then he moved his legs... gently, like a slow bicycle.',.3,[('tick',1.0),('tick',1.6),('tick',2.2)]),
 ('q_inch','Inch by inch... he floated toward solid ground.',.3,[('up',.3)]),
 ('q_end','He did not fight the ground... he floated on it.',1.0,[('up',.2),('pop',2.6)]),
]

# ================================================================ THIN ICE
def lake_bg(extra=None):
    sc = snow_bg('storm'); sc.f0, sc.f1 = 30, 150; sc.fog = (.82,.88,.96)
    sc.box((0,.02,-16), (34,.14,30), (176,222,246), mat=0)
    if extra: extra(sc)
    return sc
def lview(t, d, a, b, g0=(0,0,-6), g1=None, fov=48, extra=None):
    return shoot(lake_bg(extra), cam(t, d, a, b, g0, g1 or g0, fov, .0))
def cabin(sc, x, z, k=1.0, lit=True):
    sc.box((x,1.5*k,z), (5*k,3*k,4*k), (150,98,64), bevel=.1)
    sc.box((x,3.3*k,z), (6*k,.5*k,5*k), (110,60,50), bevel=.1); sc.box((x,3.65*k,z), (6.1*k,.3*k,5.1*k), (244,248,252), bevel=.1)
    sc.box((x+1.6*k,3.9*k,z), (.7*k,1.4*k,.7*k), (120,110,110)); sc.box((x,1.5*k,z+2.02*k), (1.1*k,1.1*k,.1*k), (255,200,110), em=1.0 if lit else 0.)
    sc.box((x-1.4*k,1.0*k,z+2.02*k), (.9*k,2*k,.1*k), (90,60,44))
def crack_lines(img, cx, cy, k, seed=5):
    rnd = random.Random(seed)
    for i in range(10):
        a = rnd.uniform(0, 2*math.pi); L = rnd.uniform(130,360)*k; pts = [(cx,cy)]
        for j in range(1,5):
            a += rnd.uniform(-.5,.5); pts.append((cx+math.cos(a)*L*j/4, cy+math.sin(a)*L*j/4*.3))
        cv2.polylines(img, [np.array(pts, np.int32)], False, (255,255,255), 6, AA)
        cv2.polylines(img, [np.array(pts, np.int32)], False, (120,160,200), 2, AA)
def hole(img, cx, cy, rx, ry, t):
    cv2.ellipse(img, (cx,cy), (rx+14,ry+8), 0, 0, 360, (236,246,252), -1, AA)
    cv2.ellipse(img, (cx,cy), (rx,ry), 0, 0, 360, (20,70,122), -1, AA)
    for i in range(3):
        k = (t*.5+i/3) % 1.0; cv2.ellipse(img, (cx,cy), (int(rx*k)+4,int(ry*k)+2), 0, 0, 360, (90,160,210), 4, AA)

WLEV = 1060
def xs_bg(t, hx0=330, hx1=750, chunks=()):
    img = cave_bg(t, (178,206,238), (238,246,252))
    rnd = random.Random(12)
    for i in range(14):
        x = rnd.randint(-40,W+40); h = rnd.randint(150,330); w = int(h*.45)
        cv2.fillPoly(img, [np.array([(x-w,1040),(x+w,1040),(x,1040-h)], np.int32)], (52,98,92) if i%2 else (40,84,76), AA)
        cv2.fillPoly(img, [np.array([(x-w*.55,1040-h*.45),(x+w*.55,1040-h*.45),(x,1040-h)], np.int32)], (232,240,248), AA)
    cv2.rectangle(img, (0,1040), (W,H), (236,244,250), -1)
    wat = np.linspace(0,1,H-WLEV)[:,None,None]; img[WLEV:] = (np.array((46,120,184))*(1-wat)+np.array((14,48,104))*wat).astype(np.uint8)
    for x0,x1 in ((-10,hx0),(hx1,W+10)):
        if x1 > x0:
            cv2.rectangle(img, (x0,1040), (x1,1190), (206,232,248), -1); cv2.rectangle(img, (x0,1040), (x1,1058), (250,252,255), -1)
            cv2.line(img, (x0,1190), (x1,1190), (150,196,226), 6, AA)
    for (px,py_,sz,rot) in chunks:
        poly = np.array([(-sz*.5,-30),(sz*.5,-34),(sz*.45,30),(-sz*.55,26)], np.float32)
        R = np.array([[math.cos(rot),-math.sin(rot)],[math.sin(rot),math.cos(rot)]], np.float32); poly = (poly@R.T)+np.array((px,py_), np.float32)
        cv2.fillPoly(img, [poly.astype(np.int32)], (214,238,252), AA)
    return img
def xs_wave(img, hx0, hx1, t):
    pts = np.array([(x, WLEV+math.sin(x*.03+t*3)*5) for x in range(max(0,hx0), min(W,hx1)+1, 10)], np.int32)
    if len(pts) > 1: cv2.polylines(img, [pts], False, (190,228,250), 6, AA)
    return img

def i_crack(t,d):
    tb = 1.25
    bg = lview(t, d, (0,3.8,13), (0,3.5,10.5), (0,0,-6), None, 50)
    cx, cy = 540, 1400
    if t < tb:
        crack_lines(bg, cx, cy, ease(t/tb))
        stick(bg, cx, cy, 84, t, 'worry', 'beanie', coat=ICOAT, hatc=(220,60,60), armL=30, armR=30)
        return bg
    k = ease((t-tb)/.9); hole(bg, cx, cy, int(lerp(40,230,ease((t-tb)/.3))), int(lerp(10,62,ease((t-tb)/.3))), t)
    draw = lambda l: stick(l, cx, cy+4+lerp(0,4.9,k)*84, 84, t, 'shock', 'beanie', coat=ICOAT, hatc=(220,60,60), armL=150, armR=150, bob=False)
    out = sunk(bg, draw, cy+4, cx, 84, (20,70,122), (236,246,252))
    r = (t-tb)*420
    if r < 300: cv2.ellipse(out, (cx,cy), (int(r*.9)+60,int(r*.25)+14), 0, 0, 360, (255,255,255), 6, AA)
    return out
def i_cold(t,d):
    hx0, hx1 = 330, 750; bg = xs_bg(t, hx0, hx1); x = 540+math.sin(t*34)*3; s = 130; cut = WLEV+4
    a, _ = reach_y(540, cut+4.8*s, s, 1040)
    draw = lambda l: stick(l, x, cut+4.8*s, s, t, 'shock', 'beanie', coat=ICOAT, hatc=(220,60,60), armL=a, armR=a, bob=False)
    out = sunk(bg, draw, cut, x, s, (20,70,122), (190,228,250), (hx0+10,hx1-10)); xs_wave(out, hx0, hx1, t)
    rnd = random.Random(2)
    for i in range(34):
        k = (t*2.2+rnd.random()) % 1.0; px = 540+rnd.uniform(-260,260); py = 520+k*520
        cv2.line(out, (int(px),int(py)), (int(px+8),int(py+48)), (220,244,255), 4, AA)
    pillbox(out, 'ICE COLD', (150,230,255), 540, 330, 1.6, t); return out
def i_climb(t,d):
    hx0, hx1 = 330, 750; bg = xs_bg(t, hx0, hx1); k = ease(t/(d*.8)); s = 130; cut = WLEV+4; dep = lerp(4.8,3.1,k)
    a, _ = reach_y(540, cut+dep*s, s, 1040)
    draw = lambda l: stick(l, 540, cut+dep*s, s, t, 'grit', 'beanie', coat=ICOAT, hatc=(220,60,60), armL=a, armR=a, bob=False)
    out = sunk(bg, draw, cut, 540, s, (20,70,122), (190,228,250), (hx0+10,hx1-10)); xs_wave(out, hx0, hx1, t)
    cv2.arrowedLine(out, (540,700), (540,430), (255,255,255), 16, AA, tipLength=.35); return out
def i_break(t,d):
    ev = [d*.18, d*.5, d*.8]; n = sum(1 for e in ev if t >= e); hx0 = 330-75*n; hx1 = 750+75*n
    for e in ev:
        if t >= e: hx0 = 330 - 75*sum(1 for q in ev if t >= q);
    chunks = []
    for j,e in enumerate(ev):
        tau = t-e
        if 0 <= tau < .7:
            dy = min(700*tau*tau, 240); chunks.append((330-75*j-35, 1110+dy, 75, tau*1.2)); chunks.append((750+75*j+35, 1110+dy, 75, -tau*1.2))
    bg = xs_bg(t, hx0, hx1, chunks); s = 130; cut = WLEV+4
    dep = 3.0
    for e in ev:
        tau = t-e
        if tau > 0: dep += 1.1*clamp(tau/.25) - .35*clamp((tau-.25)/.6)
    a, _ = reach_y(540, cut+dep*s, s, 1040)
    draw = lambda l: stick(l, 540, cut+dep*s, s, t, 'grit' if n < 2 else 'shock', 'beanie', coat=ICOAT, hatc=(220,60,60), armL=a, armR=a, bob=False)
    out = sunk(bg, draw, cut, 540, s, (20,70,122), (190,228,250), (max(0,hx0)+10,min(W,hx1)-10)); xs_wave(out, hx0, hx1, t); return out
def i_rule(t,d):
    hx0, hx1 = 250, 830; bg = xs_bg(t, hx0, hx1); s = 130; cut = WLEV+4; dep = 4.7
    a, _ = reach_y(540, cut+dep*s, s, 1040)
    draw = lambda l: stick(l, 540, cut+dep*s, s, t, 'worry', 'beanie', coat=ICOAT, hatc=(220,60,60), armL=a, armR=a, bob=False)
    out = sunk(bg, draw, cut, 540, s, (20,70,122), (190,228,250), (hx0+10,hx1-10)); xs_wave(out, hx0, hx1, t)
    pillbox(out, 'THE RULE', (255,224,120), 540, 330, 1.6, t); return out
def i_kick(t,d):
    hx0, hx1 = 250, 830; bg = xs_bg(t, hx0, hx1); cut = WLEV+10
    draw = lambda l: lying(l, 560, 1040, 80, t*.7, 90, mood='grit', hat='beanie', coat=ICOAT, hatc=(220,60,60), armL=150, armR=150, walk=1.0, bob=False)
    out = sunk(bg, draw, cut, 560, 0, xr=(hx0+10,hx1-10), ring=False); xs_wave(out, hx0, hx1, t)
    pillbox(out, "DON'T CLIMB" if t < d*.5 else 'KICK', (255,110,100) if t < d*.5 else (130,255,150), 540, 330, 1.6, t); return out
def i_slide(t,d):
    hx0, hx1 = 250, 830; bg = xs_bg(t, hx0, hx1); k = ease(t/(d*.85)); cut = WLEV+10
    x = lerp(600, 330, k); y = lerp(1042, 972, ease(clamp((k-.35)/.5)))
    draw = lambda l: lying(l, x, y, 80, t*.7, 90, mood='grit', hat='beanie', coat=ICOAT, hatc=(220,60,60), armL=150, armR=150, walk=1.0 if k < .8 else 0, bob=False)
    out = sunk(bg, draw, cut, x, 0, xr=(hx0+10,hx1-10), ring=False); xs_wave(out, hx0, hx1, t); return out
def i_roll(t,d):
    bg = xs_bg(t, 540, 540); k = ease(t/d); x = lerp(330, 760, k)
    lying(bg, x, 960, 80, t*.5, 90 + 14*math.sin(t*9), mood='grit', hat='beanie', coat=ICOAT, hatc=(220,60,60), armL=20, armR=20, bob=False)
    ang = t*5.5
    cv2.ellipse(bg, (int(x),840), (110,50), 0, int(math.degrees(ang)), int(math.degrees(ang))+250, (255,255,255), 12, AA)
    pillbox(bg, 'ROLL', (130,255,150), 540, 330, 1.6, t); return bg
def i_spread(t,d):
    img = sky2d((178,206,238), (238,246,252)); cv2.rectangle(img, (0,1150), (W,H), (206,232,248), -1); cv2.rectangle(img, (0,1150), (W,1170), (250,252,255), -1)
    cv2.line(img, (540,300), (540,1150), (140,170,200), 6, AA)
    stick(img, 270, 1150, 78, t, 'worry', 'beanie', coat=ICOAT, hatc=(220,60,60), armL=15, armR=15, bob=False)
    cv2.arrowedLine(img, (270,720), (270,1130), (255,90,80), 26, AA, tipLength=.2)
    crack_lines(img, 270, 1160, ease(clamp((t-.3)/.8)), 7)
    lying(img, 810, 1086, 52, t*.4, 90, mood='happy', hat='beanie', coat=ICOAT, hatc=(220,60,60), armL=15, armR=15, bob=False)
    for i in range(7): cv2.arrowedLine(img, (650+i*50,900), (650+i*50,1018), (110,230,140), 8, AA, tipLength=.4)
    pillbox(img, 'ONE SPOT', (255,110,100), 270, 380, .85, t); pillbox(img, 'SPREAD OUT', (130,255,150), 810, 380, .85, t); return img
def i_shore(t,d):
    def ex(sc): cabin(sc, 8.5, -11, 1.2)
    bg = lview(t, d, (0,3.8,13), (0,3.6,10.5), (3,0,-8), None, 50, ex); k = ease(t/d)
    lying(bg, lerp(250,700,k), 1255, 72, t*.5, 90+16*math.sin(t*8), mood='grit', hat='beanie', coat=ICOAT, hatc=(220,60,60), armL=20, armR=20, bob=False)
    return bg
def i_run(t,d):
    def ex(sc): cabin(sc, 4.5, -10, 1.3)
    bg = lview(t, d, (0,3.4,10), (0,3.2,8.4), (2.5,1.4,-10), None, 50, ex); k = ease(t/d)
    stick(bg, lerp(200,560,k), 1380, 88, t, 'grit', 'beanie', coat=ICOAT, hatc=(220,60,60), walk=1.0, armL=35, armR=35, lean=.4, breath=True)
    return snowfall(bg, t, 140, 700, 300, .5, 3)
def i_end(t,d):
    img = cave_bg(t, (44,26,26), (110,62,36)); cv2.rectangle(img, (0,1420), (W,H), (70,44,34), -1)
    glow = np.zeros_like(img); cv2.circle(glow, (800,1400), 520, (80,150,255), -1); glow = cv2.GaussianBlur(glow, (0,0), 120); img = cv2.addWeighted(img, 1, glow, .55, 0)
    for j,(c,r) in enumerate((((255,120,40),150),((255,190,70),100),((255,240,160),55))):
        fl = 1+.12*math.sin(t*14+j*2); pts = np.array([(800-r*.8,1420),(800-r*.35,1420-r*1.4*fl),(800,1420-r*2.1*fl),(800+r*.35,1420-r*1.3*fl),(800+r*.8,1420)], np.int32)
        cv2.fillPoly(img, [pts], c, AA)
    stick(img, 400, 1560, 128, t, 'happy', 'beanie', coat=ICOAT, hatc=(220,60,60), armL=20, armR=20, breath=True)
    return img

IC_LINES = [
 ('i_crack','The ice cracked... and the lake swallowed him.',.3,[('boom',1.2)]),
 ('i_cold','The cold hit like a thousand needles.',.3,[('sting',.4)]),
 ('i_climb','His first instinct... was to climb straight up.',.3,[('up',1.8)]),
 ('i_break','But the ice broke... again, and again.',.3,[('boom',1.2),('boom',2.3),('boom',3.1)]),
 ('i_rule','Then he remembered the rule.',.3,[('ding',1.6)]),
 ('i_kick',"Don't climb... kick.",.3,[('pop',1.2)]),
 ('i_slide','He kicked his legs flat... until his body slid onto the ice.',.3,[('whoosh',2.4)]),
 ('i_roll',"He didn't stand up... he rolled.",.3,[('pop',1.6)]),
 ('i_spread','Rolling spread his weight... so the ice would hold.',.3,[('ding',2.4)]),
 ('i_shore','He rolled all the way... to the shore.',.3,[('up',1.6)]),
 ('i_run','Then he ran to get warm.',.3,[('steps',.2)]),
 ('i_end','The ice almost took him... but the plan saved him.',1.0,[('up',.2),('pop',2.8)]),
]
OKSFX = {'tick','ding','pop','up','down','whoosh','heart','boom','steps','glitch','sting'}
VIDEOS7 = {
 'he_stopped_struggling_in_quicksand': dict(mood='dark', lines=[(a,b,c,[s for s in e if s[0] in OKSFX]) for a,b,c,e in QS_LINES], noise='wind', calm='q_stop'),
 'he_fell_through_the_ice': dict(mood='dark', lines=[(a,b,c,[s for s in e if s[0] in OKSFX]) for a,b,c,e in IC_LINES], noise='wind', calm='i_run'),
}
XFX7 = {
 'he_stopped_struggling_in_quicksand': {0:[('gust',0,dict(d=2.8,g=.5)),('creak',2.0,{})],1:[('gasp',.1,{}),('creak',1.2,{})],2:[('riser',.1,dict(d=1.4,g=.4)),('chatter',1.0,dict(d=1.0,g=.2))],3:[('creak',.4,{}),('gust',1.0,dict(d=2.6,g=.4))],
     4:[('riser',.1,dict(d=1.2,g=.3))],5:[('chirp',1.4,dict(d=.9,g=.25))],6:[('breath',.3,{})],7:[('breath',.2,{}),('relief',1.0,dict(g=.3))],8:[('relief',.6,dict(g=.4))],9:[('chirp',.4,dict(d=1.0,g=.2))],10:[('relief',.2,dict(g=.3))],11:[('relief',.2,dict(g=.45)),('chirp',1.4,dict(d=1.2,g=.3))]},
 'he_fell_through_the_ice': {0:[('gust',0,dict(d=2.4,g=.5))],1:[('gasp',.1,{}),('chatter',.5,dict(d=1.8,g=.3))],2:[('breath',.2,{})],3:[('chatter',.2,dict(d=1.4,g=.3))],4:[('riser',.1,dict(d=1.2,g=.3))],5:[('breath',.1,{})],6:[('crunch',.3,dict(steps=6,gap=.3,g=.4))],7:[('crunch',.2,dict(steps=3,gap=.5,g=.4))],8:[('creak',.2,{})],9:[('crunch',.3,dict(steps=5,gap=.4,g=.4))],10:[('crunch',.2,dict(steps=6,gap=.3,g=.6)),('breath',1.4,{})],11:[('relief',.2,dict(g=.45)),('chirp',2.0,dict(d=1.2,g=.3))]},
}

def soundtrack7(name, plan):
    if name not in VIDEOS7: return _prev7(name, plan)
    from make import music as bed_
    SRr = shorts.SR; V = VIDEOS7[name]; starts = np.cumsum([0]+[p[1] for p in plan]); total = starts[-1]
    a = bed_('dark', total); x = np.interp(np.arange(int(total*SRr))*44100/SRr, np.arange(len(a)), a)*.5
    rnd = np.random.default_rng(2); n = len(x); tt = np.arange(n)/SRr
    nz = rnd.standard_normal(n); k = np.ones(40)/40; nz = np.convolve(np.convolve(nz, k, 'same'), k, 'same'); nz /= np.abs(nz).max()
    calm = starts[[p[0] for p in plan].index(V['calm'])]
    env = (.6+.4*np.sin(2*np.pi*.13*tt))*np.where(tt < calm, 1.0, np.clip(1-(tt-calm)/2.0, .15, 1))
    x = x + nz*.45*env
    x = np.pad(x, (0, max(0, int((total+3)*SRr)-len(x))))
    def add(a_, at, g=.5):
        i = int(at*SRr)
        if 0 <= i < len(x): m = min(len(a_), len(x)-i); x[i:i+m] += a_[:m]*g
    for i,(fn,text,tail,fx) in enumerate(V['lines']):
        if i: add(shorts.extra_sfx('whoosh')*.35, starts[i]-.1)
        for sname,when in fx: add(shorts.extra_sfx(sname), starts[i]+when)
        for sname,when,kw in XFX7[name].get(i, []): add(FX4[sname](**kw)*1.3, starts[i]+when, .5)
    return np.tanh(x[:int(total*SRr)])
_prev7 = shorts.soundtrack
shorts.soundtrack = soundtrack7
shorts.VIDEOS = VIDEOS7
shorts.__dict__.update({n_: f for n_, f in list(globals().items()) if callable(f) and n_[:2] in ('q_','i_')})
shorts.frame = frame4

if __name__ == '__main__':
    mode = sys.argv[1]; only = sys.argv[2:] or list(VIDEOS7)
    plans = pickle.load(open('seg/plans.pkl','rb'))
    for name in only:
        plan = plans[name]
        if mode == 'still':
            tiles = [cv2.resize(frame4(plan,i,plan[i][1]*.7), (270,480), interpolation=cv2.INTER_AREA) for i in range(len(plan))]
            while len(tiles)%7: tiles.append(np.zeros_like(tiles[0]))
            cv2.imwrite(f'seg/{name}.jpg', np.vstack([np.hstack(tiles[k_:k_+7]) for k_ in range(0,len(tiles),7)])[...,::-1])
        elif mode == 'one':       # full-size still of a single shot: more7.py one <name> <idx> [t_fraction]
            pass
        else:
            with mp.Pool(2) as pool:
                for o in pool.imap_unordered(shorts.shot, [(name,plan,i) for i in range(len(plan))]): pass
            shorts.mix(name, plan); print('done', name, flush=True)
