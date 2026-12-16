"""Blocky voxel-style story Short: 'Blip never dig down' (original characters, original story). voice = Bill, imported by vimport.py"""
import sys, os, pickle, math, random, multiprocessing as mp
import numpy as np, cv2, soundfile as sf
from PIL import Image, ImageDraw
import shorts
from more3 import *
from more8 import *            # chains soundtrack/frame; we override below
from more6 import hearts
from more4 import FX4
from engine import Rx, Ry, Rz, I

PX = 1/16.
def vb(sc, pos, size, col, em=0., rot=I, mat=3):
    sc.box(pos, size, col, rot, 0., em, 1., mat)

# ------------------------------------------------------------------ blocky characters (original)
BLIP = dict(shirt=(110,196,84), pants=(48,58,118), skin=(232,178,132), hair=(206,120,44), shoe=(60,60,70), hat=None)
REX  = dict(shirt=(138,84,206), pants=(44,44,70), skin=(214,160,116), hair=(40,40,70), shoe=(60,60,70), hat=(250,200,40))

def mc(sc, c, pos, t, yaw=0., mood='happy', swing=None, armL=0., walk=0., head=(0,0), s=1.0, tool=True):
    """pos = foot centre. swing = right-arm angle (negative = forward/up) or None for idle."""
    R = Ry(yaw); o = np.array(pos, float)
    def part(off, size, col, rot=I, em=0., base=(0,0,0), mat=3):
        p = o + R @ ((np.array(base) + rot @ (np.array(off)*PX))*s)
        vb(sc, p, tuple(v*PX*s for v in size), col, em, R @ rot, mat)
    sw = math.sin(t*9)*.7*walk
    for sx, a in ((-2,sw),(2,-sw)):                                  # legs
        part((0,-6,0), (4,12,4), c['pants'], Rx(a), base=(sx*PX,12*PX,0))
        part((0,-10.5,.4), (4.2,3,4.6), c['shoe'], Rx(a), base=(sx*PX,12*PX,0))
    part((0,18,0), (8,12,4), c['shirt'])
    part((0,22,2.01), (6,2,.2), tuple(int(v*.8) for v in c['shirt']))
    ra = swing if swing is not None else .05*math.sin(t*2.3)
    for sx, a in ((-1, armL + (-sw)*.8), (1, ra + sw*.8)):             # arms
        part((0,-6,0), (4,12,4), c['shirt'], Rx(a), base=(sx*6*PX,24*PX,0))
        part((0,-11,0), (3.9,2.2,3.9), c['skin'], Rx(a), base=(sx*6*PX,24*PX,0))
    if tool and swing is not None:                                    # pickaxe in right hand
        rr = Rx(ra); hand = np.array((6*PX,24*PX,0)) + rr @ (np.array((0,-11,0))*PX)
        tr = rr @ Rx(-1.45)
        def tp(off, size, col, em=0.):
            p = o + R @ ((hand + tr @ (np.array(off)*PX))*s)
            vb(sc, p, tuple(v*PX*s for v in size), col, em, R @ tr)
        tp((0,5,0), (2,18,2), (130,92,58))
        tp((0,13,0), (14,3,3), (166,206,224)); tp((-6.5,12,0), (3,3,3), (166,206,224)); tp((6.5,12,0), (3,3,3), (166,206,224))
    H_ = Ry(head[0]) @ Rx(head[1]); hb = (0,24*PX,0)
    def hp(off, size, col, em=0., mat=3):
        p = o + R @ ((np.array(hb) + H_ @ (np.array(off)*PX))*s)
        vb(sc, p, tuple(v*PX*s for v in size), col, em, R @ H_, mat)
    hp((0,4,0), (8,8,8), c['skin'])
    hp((0,8.6,0), (8.5,1.8,8.5), c['hair']); hp((0,5.5,-4.0), (8.5,6,1), c['hair'])
    for sx in (-1,1): hp((sx*4.1,7,0), (1,3,8.5), c['hair'])
    hp((0,7.4,3.8), (8.4,1.3,1.2), c['hair'])
    if c['hat']:
        hp((0,9.2,0), (9.4,2,9.4), c['hat']); hp((0,10.6,0), (4,1.6,4), c['hat']); hp((0,9.2,4.8), (9.4,1,2.2), c['hat'])
        hp((0,10.6,2.6), (2.4,2,1.4), (255,250,200), em=1.0)
        sc.lights.append(tuple(o + R @ (np.array((0,36*PX,18*PX))*s)) + (1.0,.95,.7,6.0))
    wide = 1.0 if mood in ('shock','happy') else .8
    for sx in (-1,1):                                                 # face (flat colours)
        hp((sx*2.0,4.5,4.05), (2.2,1.6*wide+.4,.3), (255,255,255), mat=0)
        hp((sx*1.6,4.5,4.2), (1.1,1.4,.3), (40,34,60), mat=0)
        if mood in ('worry','shock'): hp((sx*2.0,6.6,4.1), (2.6,.6,.3), c['hair'], mat=0)
    if mood == 'happy':
        hp((0,1.4,4.05), (3.2,.8,.3), (120,50,50), mat=0); hp((-1.9,2.0,4.05), (.8,.8,.3), (120,50,50), mat=0); hp((1.9,2.0,4.05), (.8,.8,.3), (120,50,50), mat=0)
    elif mood == 'shock': hp((0,1.4,4.05), (2,2.2,.3), (90,30,40), mat=0)
    elif mood == 'worry': hp((0,1.0,4.05), (3,.8,.3), (120,50,50), mat=0); hp((-1.7,.5,4.05), (.8,.8,.3), (120,50,50), mat=0); hp((1.7,.5,4.05), (.8,.8,.3), (120,50,50), mat=0)
    else: hp((0,1.2,4.05), (2.6,.8,.3), (120,50,50), mat=0)
    return o + np.array((0, 2.6*s, 0))

def nametag(img, c, p, text):
    x, y = c.project(p); f = font(56); w = int(f.getlength(text)) + 36
    im = Image.fromarray(img); ov = Image.new('RGBA', im.size, (0,0,0,0)); d = ImageDraw.Draw(ov)
    d.rectangle((x-w/2, y-38, x+w/2, y+38), fill=(0,0,0,120))
    d.text((x, y), text, font=f, fill=(255,255,255,255), anchor='mm')
    return np.array(Image.alpha_composite(im.convert('RGBA'), ov).convert('RGB'))

# ------------------------------------------------------------------ the world
COAL = {(-3,5),(2,6),(-4,7),(3,4),(-2,8),(4,9),(-5,6)}
IRON = {(-3,9),(2,10),(-4,11),(3,8),(5,10),(-2,12)}
def row_y(r): return -.5 - r
def night(sc, moon=True, dawn=0.):
    k = dawn
    sc.top = tuple(np.array((.03,.05,.16))*(1-k)+np.array((.35,.45,.85))*k); sc.bot = tuple(np.array((.12,.17,.38))*(1-k)+np.array((1.,.72,.5))*k)
    sc.fog = sc.bot; sc.f0, sc.f1 = 40, 120
    sc.amb = (.5+.2*k,.53+.15*k,.7); sc.scol = (.42,.46,.66); sc.sdir = (.4,.75,.53)
    rnd = random.Random(7)
    if moon: vb(sc, (-9,12,-26), (4,4,.5), (240,240,225), em=1.0, mat=0)
    for _ in range(40): vb(sc, (rnd.uniform(-18,18), rnd.uniform(4,22), -30), (.22,.22,.1), (255,255,240), em=1.0*(1-k), mat=0)

def block(sc, xi, r, kind, em=0.):
    x = xi+.5; y = row_y(r); col = {'dirt':(134,96,67),'stone':(124,124,132),'deep':(72,74,86),'lava':(214,84,12)}[kind]
    vb(sc, (x,y,0), (1,1,1), col, em=em)
    if kind == 'dirt' and r == 0: vb(sc, (x,y+.4,0), (1.001,.2,1.001), (92,176,64))

def strata(sc, xs=range(-10,10), rows=range(0,30), cleared=lambda xi,r: False, lava_from=17, lava_glow=1.0, dark=False):
    vb(sc, (0,-14,-1.1), (60,60,1), (24,22,30), mat=0)
    for xi in xs:
        for r in rows:
            if cleared(xi,r): continue
            if r >= lava_from: kind = 'lava'
            elif r == 0: kind = 'dirt'
            elif r < 4: kind = 'dirt'
            elif r < 13: kind = 'stone'
            else: kind = 'deep'
            if kind == 'lava': block(sc, xi, r, kind, em=.6*lava_glow if r == lava_from else .5*lava_glow)
            else: block(sc, xi, r, kind)
            x, y = xi+.5, row_y(r)
            for (cells, col) in ((COAL,(30,30,34)), (IRON,(226,186,150))):
                if (xi, r) in cells:
                    for k in range(5):
                        rr = random.Random(xi*131+r*17+k); vb(sc, (x+rr.uniform(-.28,.28), y+rr.uniform(-.28,.28), .5), (.2,.2,.04), col)
    if lava_glow > 0: sc.lights.append((0,row_y(lava_from)+1.0,1.8, 1.0*lava_glow,.5*lava_glow,.1*lava_glow, 9.5))

def torch(sc, x, y, z=.45, flick=0.):
    vb(sc, (x,y,z), (.08,.45,.08), (110,76,44)); vb(sc, (x,y+.3,z), (.14,.14,.14), (255,196,70), em=1.1)
    sc.lights.append((x,y+.35,z+.9, 1.0,.7,.3, 4.5))

def trees(sc):
    for x,z,h in ((-6,-3,3),(5.5,-4,4),(-9,-7,3),(8,-8,3)):
        for k in range(h): vb(sc, (x,.5+k,z), (1,1,1), (102,76,48))
        for dx in (-1,0,1):
            for dz in (-1,0,1):
                for dy in (h, h+1):
                    if dy == h+1 and (abs(dx)+abs(dz)) > 1: continue
                    vb(sc, (x+dx,.5+dy,z+dz), (1,1,1), (56,142,60))

def debris(sc, t, t0, x, y, n=14, seed=0):
    if t < t0: return
    for i in range(n):
        r = random.Random(seed*100+i); tt = t-t0; vx = r.uniform(-2.2,2.2); vy = r.uniform(1.8,4.5)
        px = x + vx*tt; py = y + vy*tt - 6*tt*tt
        vb(sc, (px,py,r.uniform(.2,1.0)), (.16,.16,.16), r.choice([(134,96,67),(124,124,132),(92,176,64)]), rot=Ry(tt*5+i)@Rx(tt*4))

def surface_plain(sc):
    for xi in range(-12,12):
        for zi in range(-8,2):
            vb(sc, (xi+.5,-.5,zi+.5), (1,1,1), (134,96,67))
            vb(sc, (xi+.5,-.1,zi+.5), (1.001,.2,1.001), (92,176,64))

def shot_cam(c, shake, t):
    if shake: c.pos = c.pos + np.array((math.sin(t*61)*shake, math.sin(t*47)*shake, 0))
    return c

# ------------------------------------------------------------------ shots
def b_surface(t,d):
    sc = Scene(); night(sc); surface_plain(sc); trees(sc)
    p = mc(sc, BLIP, (0,0,.5), t, 0., 'happy', head=(.5*math.sin(t*1.3)*.2+.35*min(1,t/1.2),0))
    c = C_(t,d,(1.8,2.2,8.5),(.9,1.9,6.2),(0,1.2,0),(0,1.3,0),44)
    img = shoot(sc,c); return nametag(img, c, (0,2.7,.5), 'Blip')
def b_tap(t,d):
    sc = Scene(); night(sc); strata(sc, lava_from=99, lava_glow=0.)
    mc(sc, BLIP, (-2.6,0,.5), t, .4, 'worry', head=(.5,0))
    sh = 0.
    for k,f in enumerate((.12,.42,.72)):
        tt = t - d*f
        if 0 <= tt < .5:
            r = .35 + tt*5.5; a = 1-tt/.5; sh = max(sh, .05*a)
            vb(sc,(3.0,-7.0,.7),(.5,.5,.3),(255,255,255),em=1.2*a,mat=0)
            for dx,dy,w,h in ((0,r,2*r,.1),(0,-r,2*r,.1),(r,0,.1,2*r),(-r,0,.1,2*r)):
                vb(sc,(3.0+dx,-7.0+dy,.7),(w,h,.2),(200,230,255),em=1.1*a,mat=0)
            sc.lights.append((3.0,-7.0,1.5,.6*a,.8*a,1.0*a,6))
    c = shot_cam(C_(t,d,(0,-2.2,17.5),(0,-2.8,16),(0,-2.2,0),(0,-2.8,0),44), sh, t)
    return nametag(shoot(sc,c), c, (-2.6,2.9,.5), 'Blip')
def b_closer(t,d):
    sc = Scene(); night(sc, dawn=0.); strata(sc, lava_from=99, lava_glow=0.)
    mc(sc, BLIP, (-1.5,0,.5), t, .2, 'worry', head=(.25,0))
    k = t/d; px = 3.2 - 2.6*k; py = -8.6 + 3.6*k
    for j in range(1,6):
        kk = k - j*.13
        if kk > 0: vb(sc,(3.2-2.6*kk,-8.6+3.6*kk,.7),(.35,.35,.2),(150,200,255),em=.5/j,mat=0)
    pulse = .5+.5*math.sin(t*9)
    vb(sc,(px,py,.7),(.6,.6,.35),(255,255,255),em=1.2*pulse,mat=0); sc.lights.append((px,py,1.6,.6,.8,1.,6))
    c = shot_cam(C_(t,d,(0,-2.4,16.5),(0,-2.4,14.8),(0,-2.4,0),(-.2,-2.4,0),44), .02*pulse, t)
    return shoot(sc,c)
def b_dig(t,d):
    sc = Scene(); night(sc); surface_plain(sc)
    f = t/d
    cyc = (t*2.0)%1.0
    sw = -(0.25 + 2.2*math.sin(cyc*math.pi)**1.2) if f < .88 else -.3
    p = mc(sc, BLIP, (-1.2,0,.5), t, math.pi/2*.98, 'happy', swing=sw, head=(0,.2))
    sc2 = sc
    for xi in (0,):     # the block he's mining (removed progressively)
        if f < .45:
            vb(sc,(xi+.5,-.5+.0,.5),(1,1,1),(134,96,67)); vb(sc,(xi+.5,-.1+.0,.5),(1.001,.2,1.001),(92,176,64))
    debris(sc, t, d*.45, .5, -.2, 16, 1); debris(sc, t, d*.7, .5, -.5, 12, 2)
    c = C_(t,d,(2.6,1.8,7.0),(2.2,1.2,5.6),(0,.9,.5),(0,.2,.5),44)
    return shoot(sc,c)
def b_layers(t,d):
    sc = Scene(); night(sc); yb = -2.0 - 9.0*(t/d)
    cl = lambda xi,r: xi in (-1,0) and row_y(r)+.5 > yb + .01
    strata(sc, cleared=cl, lava_from=99, lava_glow=0.)
    for x in (-1.9,1.9):
        for yy in (-3,-6.5,-10): torch(sc, x, yy-.4+(.8 if x>0 else 0), z=.5) if abs(yy-yb) < 6 else None
    sw = -(0.25 + 2.2*math.sin(((t*2.2)%1.0)*math.pi))
    mc(sc, BLIP, (-.1,yb,.3), t, 0., 'happy', swing=sw, head=(0,.1))
    debris(sc, t, 0, -.1, yb+.5, 0)
    c = C_(t,d,(0,-3.5,9.5),(0,-9.5,9.0),(0,-3.5,0),(0,-9.5,0),44)
    return shoot(sc,c)
def b_loud(t,d):
    sc = Scene(); night(sc); yb = -11.0
    cl = lambda xi,r: xi in (-1,0) and row_y(r)+.5 > yb + .01
    strata(sc, cleared=cl, lava_from=99, lava_glow=0.)
    k = t/d; amp = .01 + .07*k
    mc(sc, BLIP, (0,yb,.3), t, .0, 'worry', head=(.9,0), armL=0.)
    for x in (-1.9,): torch(sc, x, yb+1.2, z=.5)
    puls = (math.sin(t*14)**8)
    vb(sc,(1.55,yb+1.0,.52),(.12,.8,.04),(180,230,255),em=1.3*puls,mat=0); sc.lights.append((1.9,yb+1.0,1.2,.5*puls,.7*puls,1.*puls,4.5))
    for i in range(10):
        r = random.Random(i); yy = yb+4-((t*(2+k*3)+r.uniform(0,3))%4.0); vb(sc,(r.uniform(-1.5,1.4),yy,.5),(.08,.08,.08),(150,150,160))
    c = shot_cam(C_(t,d,(.8,yb+1.1,5.8),(.4,yb+.9,4.6),(0,yb+1.1,0),(0,yb+1.2,0),44), amp*(.5+.5*math.sin(t*50)), t)
    return nametag(shoot(sc,c), c, (0,yb+3.1,.3), 'Blip')
def lava_shot(t, d, ya, yb2, cam, gl, mood, swing=None, tool=True, sh=0.):
    sc = Scene(); night(sc, moon=False)
    yfloor = -11.0
    cl = lambda xi,r: xi in (-1,0) and row_y(r)+.5 > yfloor + .01
    strata(sc, cleared=cl, lava_from=13, lava_glow=gl)
    for r_ in range(12,14):   # floor cracks glow
        for xi in (-1,0): vb(sc,(xi+.5,row_y(12)+.5,.51),(.9,.06,.04),(255,150,40),em=gl*1.2,mat=0)
    mc(sc, BLIP, (0,yfloor,.3), t, 0., mood, swing=swing, head=(0,-.25))
    c = shot_cam(C_(t,d,*cam,44), sh, t); return sc, c
def b_lava(t,d):
    gl = min(1., .15 + t/(d*.8))
    sc,c = lava_shot(t,d,0,0,((.8,-10.4,10.5),(.4,-10.8,9.0),(0,-11.0,0),(0,-11.3,0)), gl, 'worry', sh=.02*gl)
    return nametag(shoot(sc,c), c, (0,-8.4,.3), 'Blip')
def b_rule(t,d):
    sc,c = lava_shot(t,d,0,0,((.6,-9.6,6.3),(.3,-9.9,5.2),(0,-10.0,0),(0,-10.2,0)), 1.0, 'worry', sh=.015)
    img = shoot(sc,c)
    if t > d*.45:
        ov = Image.fromarray(img); dr = ImageDraw.Draw(ov); f = font(88)
        s = min(1, (t-d*.45)/.15); y0 = 250
        dr.rounded_rectangle((70,y0-80,W-70,y0+80), 12, fill=(120,24,24), outline=(255,235,200), width=8)
        dr.text((W/2,y0), 'NEVER DIG DOWN', font=f, fill=(255,235,200), anchor='mm')
        img = np.array(ov)
    return img
def b_keep(t,d):
    cyc = (t*2.0)%1.0; sw = -(0.25 + 2.2*math.sin(cyc*math.pi)**1.2)
    sc,c = lava_shot(t,d,0,0,((-1.2,-10.2,6.4),(-.6,-10.6,5.5),(0,-10.4,0),(0,-10.6,0)), 1.0, 'happy', swing=sw, sh=.012)
    for i in range(12):
        r = random.Random(i); tt = (t*1.3+r.uniform(0,2))%2.0; vb(sc,(r.uniform(-1.4,1.4), -12.2+tt*2.4, .8),(.08,.08,.08),(255,170,60),em=1.2,mat=0)
    return shoot(sc,c)
def tunnel_world(sc, wall_open, rex_x=None, dawn=0., cam_wide=False):
    yb = -11.0; ry = yb          # Rex's tunnel is at the same depth to the right
    clv = lambda xi,r: (xi in (-1,0) and row_y(r)+.5 > yb + .01) or (xi >= 2 and xi <= 9 and r in (11,12) and row_y(r)+.5 > yb - .01 + 0.0 ) or (xi == 1 and wall_open and row_y(r)+.5 > yb+.01 and r in (11,12,))
    strata(sc, xs=range(-10,12), cleared=lambda xi,r: (xi in (-1,0) and row_y(r)+.5 > yb+.01) or (xi >= 2 and r in (10,11) and False) or (xi >= 2 and xi <= 11 and row_y(r)+.5 > yb+.01 and row_y(r)-.5 < yb+2.0+.01) or (xi == 1 and wall_open and row_y(r)+.5 > yb+.01 and row_y(r)-.5 < yb+2.0+.01), lava_from=99, lava_glow=0.)
    return yb
def b_break(t,d):
    sc = Scene(); night(sc, moon=False); yb = -11.0; f = t/d; opened = f > .55
    strata(sc, xs=range(-10,12), lava_from=99, lava_glow=0., cleared=lambda xi,r: (xi in (-1,0) and row_y(r)+.5 > yb+.01) or (xi >= 2 and row_y(r)+.5 > yb+.01 and row_y(r)-.5 < yb+2.0+.01) or (xi == 1 and opened and row_y(r)+.5 > yb+.01 and row_y(r)-.5 < yb+2.0+.01))
    torch(sc,-1.9,yb+1.3,z=.5); torch(sc,3.5,yb+1.3,z=.5)
    if not opened:
        tip = min(1,(f/.5))*.6
        vb(sc,(1.5+.5-tip+0.0, yb+1.0, .3),(.9,.18,.18),(166,206,224)); vb(sc,(1.5+1.2-tip, yb+1.0,.3),(1.4,.12,.12),(130,92,58))
        dd = f*8; sh = .01*(math.sin(t*40))
    else:
        sc.lights.append((1.5,yb+1.0,1.2,1.,.95,.8,6)); vb(sc,(1.5,yb+1.0,.7),(1.4,1.4,.1),(255,250,230),em=max(0,1-(f-.55)/.2),mat=0)
        vb(sc,(2.3,yb+1.0,.3),(.9,.18,.18),(166,206,224)); vb(sc,(3.0,yb+1.0,.3),(1.4,.12,.12),(130,92,58))
    debris(sc, t, d*.55, 1.5, yb+1.0, 16, 3)
    step = min(1,max(0,(f-.55)/.3))
    mc(sc, BLIP, (-.4-.5*step,yb,.3), t, math.pi/2, 'worry' if f < .55 else 'shock', head=(0,0), walk=0.)
    c = shot_cam(C_(t,d,(.0,yb+1.9,10.5),(.3,yb+1.7,9.2),(.1,yb+1.0,0),(.3,yb+1.0,0),44), .015 if not opened else .0, t)
    return shoot(sc,c)
def b_rex(t,d):
    sc = Scene(); night(sc, moon=False); yb = -11.0
    strata(sc, xs=range(-10,12), lava_from=99, lava_glow=0., cleared=lambda xi,r: (xi in (-1,0) and row_y(r)+.5 > yb+.01) or (xi >= 1 and row_y(r)+.5 > yb+.01 and row_y(r)-.5 < yb+2.0+.01))
    torch(sc,-1.9,yb+1.3,z=.5); torch(sc,4.2,yb+1.3,z=.5)
    f = t/d
    mc(sc, BLIP, (-.4,yb,.3), t, math.pi/2, 'shock' if f < .4 else 'happy', head=(0,0))
    mc(sc, REX, (1.6,yb,.3), t, -math.pi/2, 'happy', head=(0,0))
    c = C_(t,d,(.6,yb+1.8,10.0),(.6,yb+1.7,8.4),(.6,yb+1.1,0),(.6,yb+1.2,0),44)
    img = shoot(sc,c); img = nametag(img, c, (-.4,yb+3.1,.3), 'Blip'); return nametag(img, c, (1.6,yb+3.1,.3), 'Rex')
def b_end(t,d):
    sc = Scene(); f = t/d; yb = -11.0
    night(sc, moon=False, dawn=min(1,f*1.5)); vb(sc,(8,6+4*f,-26),(5,5,.5),(255,230,150),em=1.0*min(1,f*1.5),mat=0)
    surface_plain(sc)
    strata(sc, xs=range(-12,14), lava_from=99, lava_glow=0.4, cleared=lambda xi,r: (xi in (-1,0) and row_y(r)+.5 > yb+.01) or (xi >= 1 and xi <= 12 and row_y(r)+.5 > yb+.01 and row_y(r)-.5 < yb+2.0+.01))
    for x in (4.5,8.5,12.2): torch(sc,x,yb+1.3,z=.5)
    torch(sc,-1.9,yb+1.3,z=.5)
    mc(sc, BLIP, (.4,yb,.3), t, math.pi/2+.4, 'happy', head=(-.3,0)); mc(sc, REX, (1.7,yb,.3), t, -math.pi/2-.4, 'happy', head=(.3,0))
    hearts(sc, t, 1.0, yb+2.4, 1.0, 7)
    c = C_(t,d,(1.2,yb+2.0,8.2),(1.0,yb+4.5,26),(1.0,yb+1.3,0),(1.0,yb+5.5,0),44)
    return shoot(sc,c)

# ------------------------------------------------------------------ plan / captions / sound
LINES9 = [
 ('b_surface','For one hundred days... Blip heard knocking from underground.',.35,[]),
 ('b_tap','Tap... tap... tap.',.3,[('tick',.15),('tick',.55),('tick',.95)]),
 ('b_closer','Every night, it came a little closer.',.3,[]),
 ('b_dig','So he grabbed his pickaxe... and started digging down.',.3,[('pop',.1),('pop',1.2)]),
 ('b_layers','Past the stone... past the coal... past the iron.',.3,[]),
 ('b_loud','The knocking got louder.',.3,[('tick',.2),('tick',.5),('tick',.8)]),
 ('b_lava','Then lava began to glow below him.',.3,[('sting',.0)]),
 ('b_rule','Everyone knows... you never dig straight down.',.3,[('down',1.8)]),
 ('b_keep','But Blip kept digging.',.3,[('up',.2)]),
 ('b_break','Then a pickaxe broke through the wall.',.3,[('boom',1.6)]),
 ('b_rex','It was Rex... his best friend, lost for a hundred days.',.3,[('ding',.3)]),
 ('b_end','They had both been digging toward each other... the whole time.',.8,[('heart',1.0),('up',3.0)]),
]
OK9 = {'tick','ding','pop','up','down','whoosh','heart','boom','steps','glitch','sting'}
VIDEOS9 = {'blip_never_dig_down': dict(mood='dark', lines=[(a,b,c,[s for s in e if s[0] in OK9]) for a,b,c,e in LINES9], turn='b_break')}
XFX9 = {'blip_never_dig_down': {0:[('chirp',.3,dict(d=1.2,g=.2))],3:[('crunch',.7,dict(steps=3,gap=.5,g=.35))],4:[('dig',.2,dict(g=.3))],5:[('riser',.2,dict(d=2.0,g=.3))],6:[('gust',0,dict(d=3,g=.2))],7:[('creak',.2,{})],8:[('dig',.1,dict(g=.4))],9:[('crunch',1.5,dict(steps=2,gap=.3,g=.5))],10:[('relief',.6,dict(g=.4))],11:[('relief',1.0,dict(g=.5))]}}

def word_caption(img, plan, i, t):
    fn, d, times, speech = plan[i]
    cur = None
    for s_, w in times:
        if s_ <= t: cur = (s_, w)
    if not cur or t > speech + .25: return img
    s_, w = cur; w = w.strip('.,!?').upper() if len(w) > 1 else w
    size = int(112 + 26*max(0, 1-(t-s_)/.09))
    im = Image.fromarray(img); dr = ImageDraw.Draw(im)
    dr.text((W/2, 1330), w, font=font(size), fill=(255,255,255), anchor='mm', stroke_width=10, stroke_fill=(0,0,0))
    return np.array(im)
def frame9(plan, i, t):
    img = np.ascontiguousarray(shorts.__dict__[plan[i][0]](t, plan[i][1]))
    return word_caption(img, plan, i, t)

def soundtrack9(name, plan):
    if name not in VIDEOS9: return _prev9(name, plan)
    from make import music as bed_
    SRr = shorts.SR; V = VIDEOS9[name]; starts = np.cumsum([0]+[p[1] for p in plan]); total = starts[-1]
    fns = [p[0] for p in plan]
    x = soft_score(total, starts[fns.index(V['turn'])], SRr)*.9
    a = bed_('dark', total); a = np.interp(np.arange(int(total*SRr))*44100/SRr, np.arange(len(a)), a)*.22
    x = np.pad(x, (0, max(0, int((total+3)*SRr)-len(x)))); x[:len(a)] += a[:len(x)]
    def add(a_, at, g=.5):
        i = int(at*SRr)
        if 0 <= i < len(x): m = min(len(a_), len(x)-i); x[i:i+m] += a_[:m]*g
    for i,(fn,text,tail,fx) in enumerate(V['lines']):
        if i: add(shorts.extra_sfx('whoosh')*.35, starts[i]-.1, .5)
        for sname,when in fx: add(shorts.extra_sfx(sname), starts[i]+when)
        for sname,when,kw in XFX9[name].get(i, []): add(FX4[sname](**kw)*1.3, starts[i]+when, .5)
    return np.tanh(x[:int(total*SRr)])
_prev9 = shorts.soundtrack
shorts.soundtrack = soundtrack9
shorts.VIDEOS = VIDEOS9
shorts.__dict__.update({n_: f for n_, f in list(globals().items()) if callable(f) and n_[:2] == 'b_'})
shorts.frame = frame9

def voice_own():
    """built-in Kokoro voice (Claude's own voice) -> seg/<name>/vNN.wav + plan"""
    from kokoro_onnx import Kokoro
    k = Kokoro('tts/kokoro-v1.0.onnx', 'tts/voices-v1.0.bin')
    style = .6*k.get_voice_style('am_puck') + .4*k.get_voice_style('am_michael')
    plans = {}
    for name,V in VIDEOS9.items():
        os.makedirs(f'seg/{name}', exist_ok=True); plan = []
        for i,(fn,text,tail,fx) in enumerate(V['lines']):
            a, sr = k.create(text, voice=style, speed=1.0, lang='en-us')
            loud = np.flatnonzero(np.abs(a) > .008); a = a[max(0,loud[0]-240):loud[-1]+960]
            sf.write(f'seg/{name}/v{i:02d}.wav', a, sr)
            dur = round((len(a)/sr + .06 + tail)*shorts.FPS)/shorts.FPS
            words = text.split(); wt = [len(w.strip('.,!?'))+2.0 for w in words]
            gp = [6.0 if w[-1] in '.!?' or w.endswith('...') else 3.0 if w[-1]==',' else 0 for w in words]; gp[-1] = 0
            tot = sum(wt)+sum(gp); at = .03; times = []
            for w,a_,g in zip(words,wt,gp): times.append((at, w.replace('...','').strip())); at += len(a)/sr*(a_+g)/tot
            plan.append((fn, dur, times, len(a)/sr))
        plans[name] = plan; print(name, round(sum(p[1] for p in plan),1))
    old = pickle.load(open('seg/plans.pkl','rb')); old.update(plans); pickle.dump(old, open('seg/plans.pkl','wb'))

if __name__ == '__main__':
    if sys.argv[1] == 'voice': voice_own(); sys.exit()
    mode = sys.argv[1]; only = sys.argv[2:] or list(VIDEOS9)
    if mode == 'demo':        # no audio yet: fake plan with fixed durations
        name = 'blip_never_dig_down'; durs = [4.4,2.4,3.2,4.4,4.0,2.8,3.2,4.4,2.2,3.0,4.6,5.0]
        plan = []
        for (fn,text,tail,fx),dd in zip(LINES9, durs):
            ws = text.split(); times = [(.15+k*(dd-.9)/len(ws), w) for k,w in enumerate(ws)]; plan.append((fn, dd, times, dd-.4))
        tiles = [cv2.resize(frame9(plan,i,plan[i][1]*.7), (270,480), interpolation=cv2.INTER_AREA) for i in range(len(plan))]
        cv2.imwrite('seg/blip_demo.jpg', np.vstack([np.hstack(tiles[k_:k_+6]) for k_ in range(0,12,6)])[...,::-1])
        if len(sys.argv) > 2:
            i = int(sys.argv[2]); fr = float(sys.argv[3]) if len(sys.argv) > 3 else .7
            cv2.imwrite('seg/one.jpg', frame9(plan,i,plan[i][1]*fr)[...,::-1])
        sys.exit()
    plans = pickle.load(open('seg/plans.pkl','rb'))
    for name in only:
        plan = plans[name]
        if mode == 'still':
            tiles = [cv2.resize(frame9(plan,i,plan[i][1]*.7), (270,480), interpolation=cv2.INTER_AREA) for i in range(len(plan))]
            cv2.imwrite(f'seg/{name}.jpg', np.vstack([np.hstack(tiles[k_:k_+6]) for k_ in range(0,len(tiles),6)])[...,::-1])
        else:
            with mp.Pool(2) as pool:
                for o in pool.imap_unordered(shorts.shot, [(name,plan,i) for i in range(len(plan))]): pass
            shorts.mix(name, plan); print('done', name, flush=True)
