import sys, os, math, random, subprocess, pickle, multiprocessing as mp
import numpy as np, cv2, soundfile as sf
from PIL import Image, ImageDraw
from story import *          # world, characters, camera, overlay helpers

PI = math.pi
TOMMY = dict(HERO, id='tom', top=(236,80,60))
KID   = dict(person(31), id='kid', top=(255,200,50))
TEACH = dict(MOM, id='teach', top=(80,150,130), hair=(60,44,40))
OLD   = dict(DOC, id='old', top=(150,120,90), pants=(80,70,70), hair=(226,228,232))
GRAN  = dict(OLD, id='gran', top=(244,244,236), pants=(120,90,70))
RICH  = dict(MAYOR, id='rich', top=(120,50,140))

sky_cache = {}
def night(sc):
    if 'n' not in sky_cache: sky_cache['n'] = make_sky((8,12,40),(48,56,110), False)
    town(sc); sc.sky = sky_cache['n']
    sc.amb = (.27,.3,.5); sc.scol = (.14,.18,.36); sc.fog = (.08,.1,.22); sc.f0, sc.f1 = 30, 110
    for x,z in ((-5,-1),(5,-10)):
        sc.box((x,1.8,z), (.2,3.6,.2), (60,64,80)); sc.box((x,3.75,z), (.6,.5,.6), (255,224,150), bevel=.12, em=1.0)
        sc.lights.append((x*.8,3.6,z+.6, 1.0,.7,.38, 10))

def room(sc):
    bedroom(sc)

def A_(sc, who, pos, t, yaw=0, s=1.0, mood='happy', **kw):
    return actor(sc, who, pos, yaw, t, scale=s, mood=mood, **kw)

def C_(t, d, a, b, g1=(0,2.2,0), g2=None, fov=44, shake=0.):
    return cam(t, d, a, b, g1, g2 or g1, fov, shake)

def big(img, text, t, t0, y=430, size=150, color=(255,255,255), x=None):
    pop(img, big_img(text, size, color, (24,18,34)), t, t0, x or W/2, y)

def battery_img(pct):
    pct = int(round(pct))
    col = (80,220,100) if pct > 40 else (250,190,40) if pct > 15 else (240,60,60)
    im = Image.new('RGBA', (270,110), (0,0,0,0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((4,8,240,102), 20, fill=(20,18,30,235), outline=(255,255,255), width=7)
    d.rounded_rectangle((242,36,264,74), 6, fill=(255,255,255))
    d.rounded_rectangle((17,21,17+max(10,int(210*min(pct,100)/100)),89), 10, fill=col)
    d.text((122,55), f'{pct}%', font=font(46), fill=(255,255,255), anchor='mm', stroke_width=5, stroke_fill=(10,10,16))
    return np.array(im)

def batt(img, c, head, pct, s=1.0):
    x, y = c.project(head)
    blit(img, battery_img(pct), clamp(x, 150, W-150), clamp(y-75, 110, 1100), s)

def sparks(sc, a, b, t, col=(140,255,140), n=14):
    for i in range(n):
        k = (t*1.3 + i/n) % 1
        p = np.array(a)*(1-k) + np.array(b)*k
        p[1] += math.sin(k*PI)*1.2
        sc.box(tuple(p), (.16,.16,.16), col, Ry(t*4+i), 0, em=1.0)

# =============== 1. BATTERY ===============
def b_hook(t,d):
    sc = Scene(); town(sc)
    h = [A_(sc,person(41),(-1.8,0,-1),t,.3), A_(sc,TOMMY,(0,0,1),t,0,.9), A_(sc,person(42),(1.8,0,-1),t,-.3)]
    c = C_(t,d,(0,4.5,12.5),(0,3.6,10.5),(0,2.6,0))
    img = shoot(sc,c)
    for p,v in zip(h,(76,90,34)): batt(img,c,p,v,.85)
    return img
def b_sleep(t,d):
    sc = Scene(); room(sc); bed(sc)
    A_(sc,TOMMY,(0,-.35,-1.7),t,0,.9,'happy',head=(0,.1))
    c = C_(t,d,(1.2,3.8,7.5),(.7,3.5,6.2),(0,2.3,-1.5))
    img = shoot(sc,c); batt(img,c,(0,3.0,-1.7),lerp(12,100,ease(t/d)),1.3)
    big(img,'z z z',t,.2,360,110,(190,220,255),720); return img
def b_sad(t,d):
    sc = Scene(); town(sc, True)
    h = A_(sc,person(42),(0,0,0),t,.1,1.0,'sad',head=(0,.3))
    c = C_(t,d,(.8,3.2,7.4),(.4,3.0,6.4),(0,2.6,0))
    img = shoot(sc,c); batt(img,c,h,lerp(62,9,ease(t/d)),1.3); return img
def b_give(t,d):
    sc = Scene(); town(sc)
    a = A_(sc,person(43),(-1.4,0,0),t,.8,1.0,armR=(1.3,.1)); b = A_(sc,person(44),(1.4,0,0),t,-.8,1.0,armL=(1.3,.1))
    sparks(sc,(-.8,2.0,.2),(.8,2.0,.2),t)
    c = C_(t,d,(0,3.6,10),(0,3.3,9))
    img = shoot(sc,c); k = ease(t/d); batt(img,c,a,lerp(80,50,k)); batt(img,c,b,lerp(20,50,k)); return img
def b_never(t,d):
    sc = Scene(); town(sc)
    hs = []
    for i,(x,z) in enumerate(((-2.4,-1),(0,.5),(2.4,-.5))):
        hs.append(A_(sc,person(50+i),(x+math.sin(t)*.1,0,z),t,.2*(1-i),1.0,'flat',armL=(1.1,-.5),armR=(1.1,-.5),head=(.4*(1 if i%2 else -1),0)))
    c = C_(t,d,(.8,3.6,11),(-.8,3.5,10.4))
    img = shoot(sc,c)
    for p,v in zip(hs,(92,88,97)): batt(img,c,p,v,.8)
    return img
def b_but(t,d):
    sc = Scene(); town(sc)
    h = A_(sc,TOMMY,(0,0,0),t,0,.95,armR=(.2,.5))
    c = C_(t,d,(-.6,2.8,7),(-.2,2.7,5.6),(0,2.3,0))
    img = shoot(sc,c); batt(img,c,h,90,1.3); return img
def give_shot(t,d,other,oy,os_,omood,p0,p1,pct0,pct1,label,setting=town,extra=None):
    sc = Scene(); setting(sc)
    a = A_(sc,TOMMY,(-1.15,0,0),t,.8,.95,'happy',armR=(1.25,.1))
    A_(sc,other,(1.15,0,0),t,-.8,os_,omood if t < d*.55 else 'happy',head=(0,oy))
    sparks(sc,(-.5,1.9,.3),(.9,1.9*os_,.3),t)
    if extra: extra(sc)
    c = C_(t,d,p0,p1,(0,2.2,0))
    img = shoot(sc,c); batt(img,c,a,lerp(pct0,pct1,ease(t/(d*.8))),1.1); big(img,label,t,d*.35,360,130,(130,255,150)); return img
def b_kid(t,d):
    return give_shot(t,d,KID,-.2,.6,'sad',(.4,3.3,9),(.2,3.0,8),90,80,'-10%')
def b_teach(t,d):
    return give_shot(t,d,TEACH,.25,1.15,'sad',(-.4,3.5,9.4),(-.2,3.2,8.4),80,60,'-20%',school)
def b_old(t,d):
    def bench(sc):
        sc.box((1.15,.55,-.5), (2.4,.2,.9), (150,100,60), bevel=.05); sc.box((1.15,1.3,-.95), (2.4,.8,.18), (150,100,60), bevel=.05)
    return give_shot(t,d,OLD,.25,1.0,'sad',(.5,3.4,9),(.3,3.1,8),60,30,'-30%',lambda s: town(s,True),bench)
def b_low(t,d):
    sc = Scene(); night(sc)
    h = A_(sc,TOMMY,(0,0,0),t,0,.95,'sad',head=(0,.3))
    c = C_(t,d,(0,4.5,11),(0,3,6.5),(0,2.2,0))
    img = shoot(sc,c); batt(img,c,h,lerp(8,1,ease(t/(d*.6))) ,1.3)
    if int(t*4)%2: img = cv2.addWeighted(img,1,np.full_like(img,(60,0,0)),.6,0)
    return img
def b_close(t,d):
    sc = Scene(); night(sc)
    h = A_(sc,TOMMY,(0,-.55,0),t,0,.95,'sad' if t<d*.3 else 'flat',head=(0,.55),armL=(.5,.1),armR=(.5,.1))
    c = C_(t,d,(.8,2.6,6.5),(.3,2.3,5.4),(0,1.8,0))
    img = shoot(sc,c); batt(img,c,(0,2.9,0),1,1.2)
    return cv2.convertScaleAbs(img, alpha=1-.35*ease(t/d))
def b_warm(t,d):
    sc = Scene(); night(sc)
    h = A_(sc,TOMMY,(0,0,0),t,0,.95,'shock',head=(0,-.1))
    sparks(sc,(-4,2.5,1),(0,2.0,.4),t,(255,230,120)); sc.lights.append((0,3,2,1.0*ease(t),.7*ease(t),.3*ease(t),7))
    c = C_(t,d,(.2,2.8,6),(.1,2.9,7),(0,2.3,0))
    img = shoot(sc,c); batt(img,c,h,lerp(1,14,ease(t/d)),1.3); return img
def circle(t,d,pct,p0,p1,g,mood='shock',hop=0.):
    sc = Scene(); night(sc)
    h = A_(sc,TOMMY,(0,hop,0),t,0,.95,mood)
    for who,(x,z),s in ((KID,(-1.9,.3),.6),(TEACH,(1.9,.1),1.15),(OLD,(-1.4,-1.9),1.0),(person(44),(1.5,-2.1),1.0)):
        A_(sc,who,(x,0,z),t,math.atan2(-x,1.2-z),s,armR=(1.3,.1))
        sparks(sc,(x,2.0*s,z),(0,2.0,0),t,(255,230,120),8)
    sc.lights.append((0,4,3,1.0,.75,.4,11))
    c = C_(t,d,p0,p1,g)
    img = shoot(sc,c); batt(img,c,h,pct,1.3); return img
def b_who(t,d):  return circle(t,d,lerp(14,30,t/d),(-1.5,4,11),(.5,4,11),(0,2.2,0))
def b_every(t,d): return circle(t,d,lerp(30,100,ease(t/d)),(0,5,12),(0,3.6,9.5),(0,2.2,0),'happy')
def b_full(t,d):
    img = circle(t,d,lerp(100,1000,ease(t/1.4)),(0,3,8),(0,5.5,14),(0,2.6,0),'happy',abs(math.sin(t*5))*.4)
    big(img,'1000%',t,1.3,420,230,(130,255,150)); return img

# =============== 2. MONEY RAIN ===============
def bills(sc, t, n=110, y=13.):
    rnd = random.Random(9)
    for i in range(n):
        x, z = rnd.uniform(-9,9), rnd.uniform(-22,6)
        h = y - ((t*rnd.uniform(1.6,3.2) + rnd.random()*y) % y)
        rot = Ry(t*rnd.uniform(1,3)+i) @ Rx(math.sin(t*4+i)*.8)
        sc.box((x,h,z), (.62,.035,.32), (110,205,120), rot); sc.box((x,h+.02,z), (.18,.02,.18), (232,250,222), rot)
def wad(sc, x, y, z):
    for i in range(5):
        sc.box((x,y+i*.07,z), (.62,.06,.34), (110,205,120) if i%2 else (84,180,100), Ry(i*.08))
def bread(sc, x, y, z, k=1.):
    sc.box((x,y,z), (.85*k,.36*k,.45*k), (214,148,66), bevel=.17*k)
    for dx in (-.22,0,.22): sc.box((x+dx*k,y+.18*k,z), (.07*k,.03,.34*k), (246,206,130), Ry(.35))

def m_hook(t,d):
    sc = Scene(); town(sc); bills(sc,t)
    A_(sc,TOMMY,(-.8,0,1),t,.2,.9,'shock',armL=(0,2.4),armR=(0,2.4),head=(0,-.35))
    A_(sc,person(61),(2,0,-3),t,-.3,1.0,armL=(0,2.2),armR=(0,2.2))
    return shoot(sc,C_(t,d,(0,3,11),(0,5.5,13),(0,2.6,-2),(0,3.6,-3),50))
def m_rich(t,d):
    sc = Scene(); town(sc); bills(sc,t,60)
    for i,x in enumerate((-1.7,0,1.7)):
        A_(sc,person(62+i),(x,abs(math.sin(t*6+i))*.35,0),t,-x*.1,1.0,armL=(1.2,.4),armR=(1.2,.4)); wad(sc,x,1.9,1.0)
    img = shoot(sc,C_(t,d,(0,3.9,13),(0,3.6,12))); big(img,'$$$',t,.4,420,190,(130,255,150)); return img
def m_car(t,d):
    sc = Scene(); town(sc)
    sc.box((0,1.0,0), (3.6,1.0,1.9), (220,50,60), bevel=.35); sc.box((-.2,1.85,0), (2.0,.85,1.75), (150,215,245), bevel=.35)
    for x in (-1.2,1.2): sc.box((x,.5,.95), (.85,.85,.3), (30,30,36), bevel=.3)
    img = shoot(sc,C_(t,d,(1.8,2.8,9.5),(.8,2.6,8),(0,1.6,0))); big(img,'$10,000,000,000',t,.5,520,110,(255,224,48)); return img
def m_lazy(t,d):
    sc = Scene(); town(sc); bills(sc,t,40)
    for x in (-1.3,1.3):
        sc.box((x,.4,-.3), (1.8,.5,1.8), (60,190,200), bevel=.2)
        A_(sc,person(70+int(x>0)),(x,-.25,0),t,-x*.2,1.0,'flat',armL=(2.6,.9),armR=(2.6,.9),head=(0,-.25))
    img = shoot(sc,C_(t,d,(-.6,3.6,11),(.6,3.4,10.4))); big(img,'nah.',t,.6,450,130); return img
def shop(sc):
    town(sc, True)
    sc.box((0,3.2,-4), (10,6.4,.5), (200,150,110))
    for y in (1.4,2.8,4.2): sc.box((0,y,-3.6), (8,.2,.9), (130,86,54), bevel=.04)
def m_nobody(t,d):
    sc = Scene(); shop(sc)
    img = shoot(sc,C_(t,d,(-1.2,3.2,9),(1.2,3.2,8.4),(0,2.8,-3)))
    for i,(w,at) in enumerate((('NO FARMERS',0),('NO COOKS',d*.3),('NO BAKERS',d*.6))):
        big(img,w,t,at,420+i*190,130,(255,110,110))
    return img
def m_empty(t,d):
    sc = Scene(); shop(sc)
    for x,s in ((-1.3,1.0),(1.4,.8)): A_(sc,person(72+int(x>0)),(x,0,-.5),t,-x*.3,s,'sad',head=(0,.3))
    return shoot(sc,C_(t,d,(0,3.8,9.5),(0,3.2,7.8),(0,2.3,-1)))
def m_chew(t,d):
    sc = Scene(); town(sc, True)
    A_(sc,TOMMY,(0,0,0),t,0,1.0,'sad',armL=(1.5,-.2),armR=(1.5,-.2),head=(0,.15)); wad(sc,0,1.85+abs(math.sin(t*5))*.25,1.05)
    return shoot(sc,C_(t,d,(.6,2.8,6.6),(.3,2.7,5.6),(0,2.3,0),None,42))
def bakery(sc, t):
    room(sc)
    sc.box((0,.8,0), (5,1.6,1.1), (150,104,70), bevel=.08); sc.box((0,1.66,0), (5.3,.14,1.3), (236,220,190), bevel=.04)
    for x in (-1.9,-.95,.95,1.9): bread(sc,x,1.95,.1)
    sc.box((-3.2,2,-3), (2.2,4,1.2), (190,90,70), bevel=.2); sc.box((-3.2,1.5,-2.36), (1.2,1.2,.1), (255,150,50), em=1.0)
    sc.lights.append((-2.5,2,-1, 1.0,.5,.2, 7))
def m_grandpa(t,d):
    sc = Scene(); bakery(sc,t)
    A_(sc,GRAN,(0,0,-1.2),t,0,1.15,armL=(1.0,.1),armR=(1.0,.1)); bread(sc,0,2.15+math.sin(t*5)*.04,-.2,1.3)
    return shoot(sc,C_(t,d,(.8,4,9),(.2,3.6,7.4),(0,2.6,-1)))
def m_smell(t,d):
    sc = Scene(); town(sc)
    turn = ease((t-.3)/.4)
    for i,(x,z) in enumerate(((-1.6,0),(0,-1.5),(1.6,.3))):
        A_(sc,person(75+i),(x,0,z),t,-1.2*turn,1.0,'shock' if turn>.5 else 'flat',head=(0,-.25*turn))
    for i in range(36):
        k = (t*.5+i/36)%1; sc.box((5-10*k, 3.6+math.sin(k*14+i)*.5, 1.0-(i%3)), (.22*(1-k)+.06,)*3, (255,236,200), Ry(i+t), 0, em=.9)
    return shoot(sc,C_(t,d,(0,3.8,12),(.6,3.5,11),(0,2.6,0)))
def m_offer(t,d):
    sc = Scene(); town(sc)
    x = lerp(9,2.6,ease(t/1.3))
    sc.box((x+.8,1.5,-2), (3.2,1.8,2), (80,90,120), bevel=.2); sc.box((x-1.3,1.3,-2), (1.2,1.4,1.9), (220,60,60), bevel=.2)
    for dx in (-1.3,.1,1.7): sc.box((x+dx,.5,-1), (.9,.9,.35), (26,26,32), bevel=.3)
    for i in range(3):
        for j in range(3): wad(sc,x-.1+i*.8,2.45+j*.35,-2+.3*(j%2))
    A_(sc,RICH,(-1.5,0,.5),t,.3,1.15,armR=(.4,1.2))
    img = shoot(sc,C_(t,d,(0,4.4,16),(.4,4.2,14.5),(.6,2.4,-1))); big(img,'a TRUCK of cash',t,1.0,420,110,(255,224,48)); return img
def m_laugh(t,d):
    sc = Scene(); bakery(sc,t)
    j = abs(math.sin(t*13))*.1
    A_(sc,GRAN,(0,j,-1.2),t,0,1.15,armL=(.4,.6),armR=(.4,.6),head=(0,-.2))
    img = shoot(sc,C_(t,d,(.3,3.6,7),(.1,3.4,5.8),(0,2.9,-1))); big(img,'HA HA!',t,.15,420,160); return img
def m_say(text):
    def f(t,d):
        sc = Scene(); bakery(sc,t)
        h = A_(sc,GRAN,(0,0,-1.2),t,-.05,1.15,armR=(.8,.4))
        c = C_(t,d,(-1,3.8,7.6),(-.6,3.6,6.8),(0,2.8,-1))
        img = shoot(sc,c); say(img,c,h,text,t,.1); return img
    return f
m_paper = m_say('I have enough paper.')
m_flour = m_say('bring me FLOUR.')
def m_wheat(t,d):
    sc = Scene(); town(sc)
    rnd = random.Random(4)
    for i in range(260):
        x, z = rnd.uniform(-7,7), rnd.uniform(-16,4)
        if abs(x) < 1.2 and z > -1: continue
        g = .5+.5*ease(t/d*1.6)
        sc.box((x,.45*g,z), (.09,.9*g,.09), (214,170,60)); sc.box((x,.98*g,z), (.2,.34*g,.2), (250,208,80), bevel=.07)
    A_(sc,GRAN,(0,0,1),t,0,1.1,armR=(.2,2.4)); A_(sc,TOMMY,(-1.8,0,.3),t,.3,.7); A_(sc,RICH,(2,0,-1),t,-.3,1.0,armL=(1.0,.1),armR=(1.0,.1))
    return shoot(sc,C_(t,d,(0,3.2,9),(0,7,15),(0,2,0),(0,2,-4),48))

# =============== 3. PAUSE TIME ===============
def freeze(sc, mark):
    """grey out everything added before `mark`"""
    for a in sc.parts[:mark]:
        col = a[:,21:24]; g = col @ np.array((.3,.55,.15),np.float32)
        a[:,21:24] = np.stack([g*.82, g*.9, g*1.12], 1)
    sc.sky = None; sc.top = (.36,.42,.6); sc.bot = (.62,.68,.84); sc.fog = (.55,.6,.76)

def p_hook(t,d):
    sc = Scene(); town(sc); tt_ = min(t, d*.45)
    for i,(x,z) in enumerate(((-2.2,-2),(2.3,-1))):
        A_(sc,person(80+i),(x,abs(math.sin(tt_*7+i))*.7,z),tt_,-x*.1,1.0,armL=(0,2.0),armR=(0,2.0))
    for i in range(26):
        r = random.Random(i); sc.box((r.uniform(-4,4),(r.uniform(1,7)-tt_*1.5)%7,r.uniform(-4,1)),(.2,.2,.2),(255,200,60),Ry(tt_*3+i))
    if t > d*.45: freeze(sc,len(sc.parts))
    A_(sc,TOMMY,(0,0,1.5),t,0,.9,'happy',armR=(1.4,.3))
    img = shoot(sc,C_(t,d,(0,4,12),(0,3.4,9.5),(0,2.5,0))); big(img,'II',t,d*.45,430,250); return img
def p_once(t,d):
    sc = Scene(); town(sc); mark = len(sc.parts); freeze(sc,mark)
    A_(sc,TOMMY,(0,0,0),t,0,.95,'flat')
    img = shoot(sc,C_(t,d,(.6,2.8,7.5),(.2,2.7,6.4),(0,2.5,0)))
    big(img,f'0:{max(0,60-int(t*14)):02d}' if t>.5 else '1:00',t,0,400,220,(255,224,48)); return img
def p_test(t,d):
    sc = Scene(); room(sc)
    A_(sc,TEACH,(-1.7,0,-2),t*0,.5,1.2,'flat',armR=(1.5,.1))
    mark = len(sc.parts); freeze(sc,mark)
    sc.box((1.0,.75,0), (2.2,1.5,1.1), (170,120,76), bevel=.08); sc.box((1.0,1.54,.1), (1.0,.05,.7), (252,252,252))
    A_(sc,CHARS['lina'],(1.0,0,-.9),t,-.1,1.05,'happy',armR=(1.2+.15*math.sin(t*22),-.2),head=(0,.3))
    img = shoot(sc,C_(t,d,(.4,4.2,9),(.2,3.7,7.6),(0,2.2,-1))); big(img,'A+',t,d*.55,420,210,(130,255,150)); return img
def p_pizza(t,d):
    sc = Scene(); room(sc)
    for x,s in ((-2,1.1),(2,1.0)): A_(sc,person(84+int(x>0)),(x,0,-1.4),0,-x*.3,s,'shock',armL=(1.4,.2),armR=(1.4,.2))
    sc.box((0,1.0,0), (3.6,.2,1.6), (150,104,70), bevel=.06); sc.box((0,.5,0), (.4,1,.4), (120,84,60))
    mark = len(sc.parts); freeze(sc,mark)
    A_(sc,OLD,(0,0,-1.0),t,0,1.15,'happy',armR=(1.9,-.45+.1*math.sin(t*9)))
    for i,k in enumerate((.62,.48,.34,.2)): sc.box((.15,2.25-i*.14,.15), (k,.14,.1), (250,196,70), bevel=.03)
    for dx,dy in ((-.1,.02),(.12,-.06),(0,-.2)): sc.box((.15+dx,2.2+dy,.22), (.11,.11,.05), (210,50,40), bevel=.04)
    return shoot(sc,C_(t,d,(1.2,3.8,9.5),(.6,3.4,8),(0,2.3,-.5)))
def p_saved(t,d):
    sc = Scene(); town(sc)
    A_(sc,TOMMY,(0,0,0),t,0,.95,'happy',armR=(1.3,-.3))
    sc.box((.42,1.75,.95), (.62,.62,.3), (60,64,80), bevel=.12); sc.box((.42,1.75,1.13), (.42,.42,.12), (240,60,70), bevel=.12, em=.8)
    return shoot(sc,C_(t,d,(-.4,2.7,6.8),(0,2.5,5.6),(0,2.2,0)))
def p_years(t,d):
    k = min(3,int(t/d*4))
    sc = Scene(); (town, lambda s: town(s,True), night, town)[k](sc)
    A_(sc,TOMMY,(0,0,0),t,0,(.6,.8,1.0,1.2)[k],('happy','flat','flat','happy')[k])
    img = shoot(sc,C_(t,d,(0,3,8.6),(0,3,8.2),(0,2.3,0))); big(img,f'age {(6,10,14,17)[k]}',t,k*d/4,420,170,(255,224,48)); return img
def mom_room(t, d, p0, p1, text=None, smile=False, at=.1):
    sc = Scene(); room(sc)
    A_(sc,TOMMY,(-1.15,0,0),t,.7,1.05,'flat')
    h = A_(sc,MOM,(1.15,0,0),t,-.7,1.2,'happy' if smile else 'flat')
    c = C_(t,d,p0,p1,(0,2.4,0))
    img = shoot(sc,c)
    if text: say(img,c,(-1.15,3.4,0),text,t,at)
    return img
def p_ask(t,d):   return mom_room(t,d,(.5,3.7,11),(.2,3.5,10),'how did you use yours?',at=d*.4)
def p_waste(t,d): return mom_room(t,d,(-.6,3.7,10.6),(-.3,3.5,9.8),'did you waste it too?')
def photo_img():
    sc = Scene(); room(sc)
    A_(sc,MOM,(0,0,0),0,0,1.1,'happy',armL=(1.3,-.35),armR=(1.3,-.35),head=(0,.3))
    sc.box((0,1.85,.75), (.9,.55,.45), (160,210,255), bevel=.2); sc.box((.38,2.0,.82), (.4,.4,.4), (246,204,170), bevel=.15)
    sh = shoot(sc,C_(0,1,(0,3,6),(0,3,6),(0,2.4,0)))
    crop = cv2.resize(sh[500:1420, 190:890], (620,815), interpolation=cv2.INTER_AREA)
    im = Image.new('RGBA',(680,1000),(250,248,240,255)); im.paste(Image.fromarray(crop),(30,30))
    ImageDraw.Draw(im).text((340,920),'day one',font=font(62),fill=(60,50,60),anchor='mm')
    return np.array(im.rotate(-5,expand=True,resample=Image.BICUBIC))
_ph = []
def p_photo(t,d):
    img = mom_room(t,d,(.3,3.4,8.6),(.2,3.3,8),None,True)
    img = cv2.convertScaleAbs(cv2.GaussianBlur(img,(0,0),6),alpha=.6)
    if not _ph: _ph.append(photo_img())
    pop(img,_ph[0],t,.2,W/2,760,.3); return img
def baby(sc,t,frozen):
    room(sc)
    mark = len(sc.parts)
    if frozen: freeze(sc,mark)
    A_(sc,MOM,(0,0,0),0 if frozen else t,0,1.15,'happy',armL=(1.3,-.35),armR=(1.3,-.35),head=(0,.3))
    sc.box((0,1.95,.8), (.95,.58,.48), (160,210,255), bevel=.2); sc.box((.4,2.1,.88), (.42,.42,.42), (246,204,170), bevel=.16)
    for dx in (-.09,.09): sc.box((.4+dx,2.14,1.1), (.08,.025,.03), (40,30,40))
def p_born(t,d):
    sc = Scene(); baby(sc,t,False)
    img = shoot(sc,C_(t,d,(1,3.4,8),(.5,3.1,6.4),(0,2.4,0)))
    if t < .4: img = cv2.addWeighted(img,t/.4,np.full_like(img,255),1-t/.4,0)
    return img
def motes(sc,t,n=44):
    for i in range(n):
        r = random.Random(i); sc.box((r.uniform(-3,3),r.uniform(.6,5)+math.sin(t+i)*.08,r.uniform(-2,2)),(.06,.06,.06),(255,226,140),em=1.0)
def p_stop(t,d):
    sc = Scene(); baby(sc,t,True); motes(sc,0)
    img = shoot(sc,C_(t,d,(-2.5,3.8,8),(2.5,3.6,8),(0,2.4,0))); big(img,'II',t,.2,420,220); return img
def p_hold(t,d):
    sc = Scene(); baby(sc,t,False); motes(sc,t*.1); sc.lights.append((1,3,2.5,.8,.55,.35,7))
    return shoot(sc,C_(t,d,(.2,3.2,5.6),(.1,3.0,4.2),(0,2.6,.3),None,42))
def p_press(t,d):
    img = p_saved(t,d); big(img,'CLICK',t,d*.55,420,170,(255,110,110))
    if d*.55 < t < d*.55+.15: img = cv2.addWeighted(img,.4,np.full_like(img,255),.6,0)
    return img
def p_hug(t,d):
    sc = Scene(); room(sc)
    mark = len(sc.parts); freeze(sc,mark)
    A_(sc,MOM,(.45,0,0),0,-PI/2+.35,1.2,'happy',armL=(1.45,-.3),armR=(1.45,-.3))
    A_(sc,TOMMY,(-.45,0,.15),t,PI/2-.35,1.05,'happy',armL=(1.45,-.3),armR=(1.45,-.3),head=(-.5,0))
    motes(sc,t*.15); sc.lights.append((0,3.5,3,.8,.55,.35,8))
    img = shoot(sc,C_(t,d,(0,3.2,6.2),(.8,4.2,10),(0,2.4,0)))
    if t > d-1.6: big(img,'0:59',t,d-1.6,420,200,(255,224,48))
    return img

# =============== 4. SHADOW ===============
SH = dict(id='shadow', top=(8,6,16), pants=(8,6,16), skin=(8,6,16), hair=(8,6,16), style='short', shoe=(8,6,16))
def shadow(sc, x, z, t, s=1., lean=0., wall=None, **kw):
    """flat black copy of the hero, on the floor (or on a wall at z=wall)"""
    tmp = Scene(); actor(tmp, SH, (0,0,0), 0, t, mood=kw.pop('mood','flat'), scale=s, **kw)
    for a in tmp.parts:
        v = a[:,9:18].reshape(-1,3).copy()
        p = v.copy()
        if wall is None:
            p[:,0] = x + v[:,0] + lean*v[:,1]; p[:,1] = .07 + v[:,2]*.004; p[:,2] = z - v[:,1]*1.0
            a[:,18:21] = (0,1,0)
        else:
            p[:,0] = x + v[:,0] + lean*v[:,1]; p[:,1] = v[:,1]; p[:,2] = wall + v[:,2]*.01
            a[:,18:21] = (0,0,1)
        a[:,9:18] = p.reshape(-1,9)
        dark = a[:,21] < .2
        a[dark,21:24] = (.05,.03,.11)
        sc.parts.append(a)

def walkway(sc, evening=False):
    town(sc, evening)

def duo(t,d,hk,sk,setting=walkway,p0=(.5,8,9),p1=(.3,7,8),g=(.3,.6,-1.5),hx=0.,hz=0.,fov=46,mood='flat',shx=.7):
    sc = Scene(); setting(sc)
    A_(sc,TOMMY,(hx,0,hz),t,hk.pop('yaw',0),1.0,mood,**hk)
    shadow(sc,hx+shx,hz-.4,t,1.0,sk.pop('lean',.25),**sk)
    return sc, C_(t,d,p0,p1,g,None,fov)

def h_hook(t,d):
    wave = 2.4+.35*math.sin(t*9)
    sc,c = duo(t,d,dict(armR=(0,wave)),dict(armR=(0,wave)),mood='happy'); return shoot(sc,c)
def h_except(t,d):
    sc,c = duo(t,d,dict(armR=(0,2.4+.35*math.sin(t*9)) if t<.3 else (0,.1)),dict(),p0=(.3,7,8),p1=(.5,6,6.6),mood='shock'); return shoot(sc,c)
def h_point(t,d):
    sc,c = duo(t,d,dict(armR=(0,2.4+.35*math.sin(t*9))),dict(armL=(0,1.55) if t>d*.5 else (0,0)),mood='shock'); return shoot(sc,c)
def h_walk(t,d):
    z = -t*1.4
    sc = Scene(); walkway(sc)
    A_(sc,TOMMY,(0,0,z),t,PI,1.0,'shock',walk=1 if t<d*.55 else 0, head=(0 if t<d*.55 else 1.3,0))
    shadow(sc,1.3,-.2,t,1.0,.25)
    return shoot(sc,C_(t,d,(.6,6.5,9),(.6,7,8),(.5,.5,-2),None,48))
def h_week(t,d):
    sc,c = duo(t,d,dict(head=(0,.35)),dict(),night,(1,7,8.5),(-.5,6,7.5),mood='sad')
    img = shoot(sc,c); big(img,'day 7',t,.2,390,170,(255,224,48)); return img
def h_run(t,d):
    z = -t*3.6
    sc = Scene(); night(sc)
    A_(sc,TOMMY,(0,0,z),t,0,1.0,'shock',walk=1.6)
    shadow(sc,.3,z-.4,t,1.0,.25,walk=1.6,mood='flat')
    return shoot(sc,cam(t,d,(1.5,5,6),(1.2,5,6-d*3.6),(0,1.5,-1),(0,1.5,-1-d*3.6),50,.02))
def h_dark(t,d):
    sc = Scene(); room(sc)
    if t > d*.55: sc.lights.clear(); sc.amb=(.05,.05,.1); sc.scol=(.03,.03,.07); sc.top=sc.bot=(.0,.0,.02)
    A_(sc,TOMMY,(0,0,0),t,0,1.0,'shock')
    if t > d*.55:
        for x in (-.25,.25): sc.box((x-1.5,3.4,-3.6),(.24,.12,.04),(255,40,60),em=1.0)
    return shoot(sc,C_(t,d,(.3,3,7.6),(.1,2.9,6.8),(-.4,2.4,-1)))
def wall_scene(t,d,hk,sk,p0,p1,mood='shock',g=(.4,2.6,-3),hx=-.9):
    sc = Scene(); room(sc); sc.lights.append((0,4,2,.7,.55,.4,11))
    A_(sc,TOMMY,(hx,0,-1.2),t,hk.pop('yaw',.2),1.0,mood,**hk)
    shadow(sc,1.3,0,t,1.35,0,wall=-4.1,**sk)
    return sc, C_(t,d,p0,p1,g)
def h_new(t,d):
    k = ease((t-.4)/1.0)
    sc,c = wall_scene(t,d,dict(),dict(armL=(0,1.5*k),mood='shock'),(.6,3.6,9),(.6,3.4,7.8)); return shoot(sc,c)
def h_grab(t,d):
    sc = Scene(); walkway(sc,True)
    k = ease((t-d*.45)/.3)
    A_(sc,TOMMY,(-k*1.4,0,k*.6),t,0,1.0,'shock',armR=(0,1.5))
    shadow(sc,1.4-k*1.4,-.2+k*.6,t,1.0,.3,armL=(0,1.6))
    sc.box((.8-k*1.4,.09,-1.7+k*.6), (1.2,.02,.3), (8,6,16), Ry(.9))
    return shoot(sc,C_(t,d,(-.3,7.6,9),(-.8,6.8,8.2),(-.6,.8,-.8),None,46,.03 if k>0 and t<d*.45+.4 else 0))
def h_fall(t,d):
    sc = Scene(); walkway(sc,True)
    k = ease(t/.8)
    A_(sc,TOMMY,(-1.6,-.5*k,.6+k*.5),t,0,1.0,'shock',armL=(.6,2.0),armR=(.6,2.0),head=(0,-.5))
    shadow(sc,-1.0,.2,t,1.0,.4)
    return shoot(sc,cam(t,d,(1,5,8),(1,4,7.4),(-1,1.6,0),(-1.4,1.2,.6),46))
def h_sign(t,d):
    sc = Scene(); walkway(sc,True)
    y = max(.55, 11 - 16*t*t)
    rot = Rz(.08) if y <= .55 else Rz(t*1.3)
    sc.box((.8,y,0), (3.6,1.0,.4), (220,60,60), rot, .1); sc.box((.8,y,.22), (3.0,.55,.05), (255,224,48), rot, em=.3)
    if y <= .55:
        for i in range(30):
            r = random.Random(i); k = t-.82
            sc.box((.8+r.uniform(-3,3)*k*2, max(.1,r.uniform(1,5)*k-4*k*k), r.uniform(-1.5,1.5)), (.2,.2,.2), (170,150,130), Ry(i+t*5))
    A_(sc,TOMMY,(-1.8,-.5,1.0),t,.4,1.0,'shock',armL=(.6,1.2),armR=(.6,1.2))
    img = shoot(sc,C_(t,d,(.2,4.4,13),(-.2,4,11.6),(-.3,1.6,0),None,46,.08 if .8<t<1.2 else 0))
    return img
def h_broken(t,d):
    sc,c = duo(t,d,dict(head=(.5,.4)),dict(mood='happy'),lambda s: walkway(s,True),(.2,8,7),(.7,6,5),(.6,.2,-2),mood='shock'); return shoot(sc,c)
def h_ahead(t,d):
    sc,c = duo(t,d,dict(),dict(armL=(0,2.5),armR=(0,2.5)),night,(.6,8,8),(.6,7,7),mood='shock')
    img = shoot(sc,c); big(img,'+1 DAY',t,.4,400,190,(255,224,48)); return img
def h_scream(t,d):
    j = .12*math.sin(t*30)
    sc,c = wall_scene(t,d,dict(yaw=.5,head=(.6,0)),dict(armL=(0,2.5+j),armR=(0,2.5-j),mood='shock'),(.5,3.4,8.6),(1.0,3.4,6.2),g=(.5,2.8,-3))
    for a in sc.parts[-40:]: a[:,9:18:3] += j*.4
    img = shoot(sc,c)
    if t > d*.35: img = glitch(img,.35+.3*math.sin(t*20),int(t*30))
    if t > d-1.3:
        img = cv2.convertScaleAbs(img,alpha=max(.15,1-(t-(d-1.3))*3)); pop(img,big_img('PART 2?',190),t,d-1.15,W/2,800)
    return img

# (shot, narration, pause after, sfx[(name, when)])
VIDEOS = {
'everyone_has_a_battery': dict(mood='happy', sad='b_low', lift='b_warm', lines=[
 ('b_hook','In this world, everyone has a battery above their head.',.2,[('pop',.3)]),
 ('b_sleep','Sleep fills it up.',.25,[('up',.1)]),
 ('b_sad','Being sad drains it.',.25,[('down',.1)]),
 ('b_give','And if you want, you can give yours away.',.2,[('up',.3)]),
 ('b_never','Most people never do.',.3,[]),
 ('b_but',"But I couldn't help it.",.2,[]),
 ('b_kid','I gave ten to a crying kid.',.25,[('pop',.8)]),
 ('b_teach','Twenty to my tired teacher.',.25,[('pop',.8)]),
 ('b_old','Thirty to an old man sitting alone.',.3,[('pop',.9)]),
 ('b_low','By night, I was at one percent.',.4,[('down',.1),('heart',1.0)]),
 ('b_close','I sat down in the street, and closed my eyes.',.5,[('heart',.6)]),
 ('b_warm','Then I felt something warm.',.3,[('up',.3)]),
 ('b_who','The kid. The teacher. The old man.',.3,[('pop',.1),('pop',.7),('pop',1.4)]),
 ('b_every','Every one of them gave a little back.',.3,[('up',.2)]),
 ('b_full','And for the first time ever, I hit one thousand percent.',1.3,[('up',.8),('boom',1.3)]),
]),
'it_rains_money': dict(mood='happy', sad='m_nobody', lift='m_grandpa', lines=[
 ('m_hook','In this world, it rains money every Friday.',.2,[('pop',.3)]),
 ('m_rich','So everybody is a millionaire.',.2,[('pop',.4)]),
 ('m_car','A car costs ten billion dollars.',.25,[('pop',.5)]),
 ('m_lazy','And nobody wants to work.',.3,[('down',.4)]),
 ('m_nobody','No farmers. No cooks. No bakers.',.3,[('boom',0),('boom',.6),('boom',1.2)]),
 ('m_empty','Soon, there was nothing left to eat.',.3,[]),
 ('m_chew',"Turns out, you can't chew money.",.4,[]),
 ('m_grandpa','But my grandpa never stopped baking.',.25,[('up',0)]),
 ('m_smell','One morning, the whole town smelled bread.',.3,[]),
 ('m_offer','The richest man offered him a truck full of cash.',.25,[('boom',1.2)]),
 ('m_laugh','My grandpa just laughed.',.2,[('pop',.15),('pop',.4)]),
 ('m_paper','I have enough paper, he said.',.15,[('pop',.1)]),
 ('m_flour','Bring me a bag of flour.',.35,[('pop',.1)]),
 ('m_wheat','The next day, the whole town was planting wheat.',1.2,[('up',.3)]),
]),
'you_can_pause_time_once': dict(mood='happy', sad='p_ask', lift='p_born', lines=[
 ('p_hook','In this world, you can pause time once in your life.',.2,[('down',1.5)]),
 ('p_once','Just once. For one minute.',.25,[('tick',.1),('tick',.6),('tick',1.1)]),
 ('p_test','My friend used hers to finish a test.',.25,[('pop',1.3)]),
 ('p_pizza','My uncle used his to steal the last slice of pizza.',.35,[('boom',0)]),
 ('p_saved','I saved mine.',.2,[]),
 ('p_years','For years, and years, and years.',.35,[('tick',0),('tick',.6),('tick',1.2),('tick',1.8)]),
 ('p_ask','One day, I asked my mom how she used hers.',.25,[('pop',1.3)]),
 ('p_waste','Did you waste it too?',.3,[('pop',.1)]),
 ('p_photo','She smiled, and showed me an old photo.',.35,[('pop',.2)]),
 ('p_born','It was the day I was born.',.4,[('ding',0)]),
 ('p_stop','She had stopped the whole world,',.15,[('down',.2)]),
 ('p_hold','just to hold me for one more minute.',.8,[('heart',.5),('heart',1.5)]),
 ('p_press','So today, I finally used mine.',.3,[('boom',1.1)]),
 ('p_hug','I froze time, and hugged her back.',1.8,[('ding',.2),('heart',1.5)]),
]),
'my_shadow_is_wrong': dict(mood='dark', sad=None, lift=None, lines=[
 ('h_hook','In this world, your shadow copies everything you do.',.2,[('pop',.2)]),
 ('h_except','Except mine.',.4,[('sting',0)]),
 ('h_point','When I wave, it points.',.3,[('boom',.8)]),
 ('h_walk','When I walk, it stays.',.3,[('steps',0)]),
 ('h_week','For a week, I thought it hated me.',.3,[]),
 ('h_run','So I tried to run from it.',.25,[('steps',0),('heart',.5)]),
 ('h_dark','I even turned off every light.',.5,[('boom',1.0),('sting',1.1)]),
 ('h_new','But last night, it did something new.',.35,[('heart',.3),('heart',1.4)]),
 ('h_grab','It grabbed my arm, and pulled.',.3,[('whoosh',.9),('boom',1.0)]),
 ('h_fall','I fell backwards onto the grass.',.1,[('whoosh',0)]),
 ('h_sign','One second later, a giant sign crashed right where I was standing.',.5,[('boom',.82),('glitch',.85)]),
 ('h_broken','My shadow was never broken.',.35,[('heart',.2)]),
 ('h_ahead','It lives one day ahead of me.',.6,[('sting',.3)]),
 ('h_scream',"And right now, it's screaming.",2.0,[('sting',.4),('glitch',1.0),('boom',2.2)]),
]),
}

# ---------------- voice, sound, render ----------------
def voice_all():
    from kokoro_onnx import Kokoro
    k = Kokoro('tts/kokoro-v1.0.onnx', 'tts/voices-v1.0.bin')
    style = .6*k.get_voice_style('am_puck') + .4*k.get_voice_style('am_michael')
    plans = {}
    for name,V in VIDEOS.items():
        os.makedirs(f'seg/{name}', exist_ok=True); plan = []
        for i,(fn,text,tail,fx) in enumerate(V['lines']):
            a, sr = k.create(text, voice=style, speed=1.1, lang='en-us')
            loud = np.flatnonzero(np.abs(a) > .008); a = a[max(0,loud[0]-240):loud[-1]+960]
            sf.write(f'seg/{name}/v{i:02d}.wav', a, sr)
            dur = round((len(a)/sr + .06 + tail)*FPS)/FPS
            words = text.split()
            wt = [len(w.strip('.,!?'))+2.0 for w in words]
            gp = [6.0 if w[-1] in '.!?' else 3.0 if w[-1]==',' else 0 for w in words]; gp[-1] = 0
            tot = sum(wt)+sum(gp); at = .03; times = []
            for w,a_,g in zip(words,wt,gp):
                times.append((at, w.strip('.,!?'))); at += len(a)/sr*(a_+g)/tot
            plan.append((fn, dur, times, len(a)/sr))
        plans[name] = plan
        print(name, round(sum(p[1] for p in plan),1))
    pickle.dump(plans, open('seg/plans.pkl','wb'))

def frame(plan, i, t):
    fn, d, times, speech = plan[i]
    img = np.ascontiguousarray(globals()[fn](t, d))
    cur = None
    for s,w in times:
        if s <= t: cur = (s,w)
    if cur and t < speech + .25:
        pop(img, caption_img(cur[1], 112), t, cur[0] if i or cur[0]>.1 else -1, W/2, 1300, .1)
    return img

def shot(job):
    name, plan, i = job
    out = f'seg/{name}/t{i:02d}.mp4'
    if os.path.exists(out): return out
    p = subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
        '-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-threads','1',out+'.tmp.mp4'], stdin=subprocess.PIPE)
    for f in range(round(plan[i][1]*FPS)): p.stdin.write(frame(plan, i, f/FPS).tobytes())
    p.stdin.close(); assert p.wait() == 0
    os.replace(out+'.tmp.mp4', out)
    return out

def extra_sfx(name):
    from make import sfx
    t = np.arange(int(.55*SR))/SR
    if name == 'up': return np.sin(2*np.pi*(300*t+500*t*t))*np.exp(-t*4)*.3
    if name == 'down': return np.sin(2*np.pi*(520*t-330*t*t))*np.exp(-t*4)*.3
    a = sfx(name)    # made at 44.1k
    return np.interp(np.arange(int(len(a)*SR/44100))*44100/SR, np.arange(len(a)), a)

def soundtrack(name, plan):
    V = VIDEOS[name]; starts = np.cumsum([0]+[p[1] for p in plan]); total = starts[-1]
    fns = [p[0] for p in plan]
    if V['mood'] == 'dark':
        from make import music as bed_
        a = bed_('dark', total); x = np.interp(np.arange(int(total*SR))*44100/SR, np.arange(len(a)), a)*.9
    else:
        sad_at = starts[fns.index(V['sad'])]; lift_at = starts[fns.index(V['lift'])]
        # reuse the story score, telling it where the mood changes
        fake = [('x',sad_at,0,0), ('s_sick',lift_at-sad_at,0,0), ('s_truth',total-lift_at,0,0)]
        x = music(fake)[:int(total*SR)]*.75
    x = np.pad(x, (0, max(0, int((total+3)*SR)-len(x))))
    def add(a, at):
        i = int(at*SR)
        if 0 <= i < len(x): n = min(len(a), len(x)-i); x[i:i+n] += a[:n]*.6
    for i,(fn,text,tail,fx) in enumerate(V['lines']):
        if i: add(extra_sfx('whoosh')*.5, starts[i]-.1)
        for s,when in fx: add(extra_sfx(s), starts[i]+when)
    return np.tanh(x[:int(total*SR)])

def mix(name, plan):
    starts = np.cumsum([0]+[p[1] for p in plan]); D = f'seg/{name}'
    sf.write(f'{D}/music.wav', soundtrack(name,plan).astype(np.float32)*.7, SR)
    v = np.zeros(int(starts[-1]*24000), np.float32)
    for i in range(len(plan)):
        a,_ = sf.read(f'{D}/v{i:02d}.wav', dtype='float32'); k = int((starts[i]+.03)*24000); n = min(len(a), len(v)-k); v[k:k+n] += a[:n]
    sf.write(f'{D}/voice.wav', v/np.abs(v).max()*.9, 24000)
    with open(f'{D}/list.txt','w') as f:
        for i in range(len(plan)): f.write(f"file 't{i:02d}.mp4'\n")
    fc = ("[2:a]aresample=48000,highpass=f=70,equalizer=f=160:t=q:w=1:g=2,equalizer=f=3800:t=q:w=1:g=3,"
          "acompressor=threshold=-20dB:ratio=3.5:attack=5:release=120:makeup=3,pan=stereo|c0=c0|c1=c0,asplit=2[v][key];"
          "[1:a]pan=stereo|c0=c0|c1=c0,haas=side_gain=0.5,volume=0.6[bed];"
          "[bed][key]sidechaincompress=threshold=0.03:ratio=3:attack=10:release=260[duck];"
          "[duck][v]amix=inputs=2:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]")
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{D}/list.txt','-i',f'{D}/music.wav','-i',f'{D}/voice.wav',
        '-filter_complex',fc,'-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',
        f'out/{name}.mp4'], check=True)

if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'voice': voice_all(); sys.exit()
    plans = pickle.load(open('seg/plans.pkl','rb'))
    names = sys.argv[2:] or list(VIDEOS)
    for name in names:
        plan = plans[name]
        if mode == 'still':
            tiles = [cv2.resize(frame(plan,i,plan[i][1]*.7), (270,480), interpolation=cv2.INTER_AREA) for i in range(len(plan))]
            while len(tiles)%8: tiles.append(np.zeros_like(tiles[0]))
            cv2.imwrite(f'seg/{name}.jpg', np.vstack([np.hstack(tiles[k:k+8]) for k in range(0,len(tiles),8)])[...,::-1])
        else:
            with mp.Pool(2) as pool:
                for o in pool.imap_unordered(shot, [(name,plan,i) for i in range(len(plan))]): pass
            mix(name, plan); print('done', name, flush=True)
