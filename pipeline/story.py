import sys, os, math, random, subprocess, wave, multiprocessing as mp
import numpy as np, cv2, soundfile as sf
from engine import *

PI = math.pi
# (scene, narration, tail pause)
LINES = [
 ('s_hook',  'In this world, every lie makes you taller.', .25),
 ('s_inch',  'Tell a tiny lie, and you grow one inch.', .15),
 ('s_big',   'Tell a big one,', .0),
 ('s_house', "and you're taller than your house.", .3),
 ('s_baby',  "Babies are born tiny, because they've never lied.", .15),
 ('s_talk',  'Then they learn to talk.', .35),
 ('s_sales', 'Car salesmen are as tall as trees.', .2),
 ('s_legs',  'And the mayor?', .1),
 ('s_mayor', "He's taller than the mountains.", .45),
 ('s_me',    "Then there's me.", .2),
 ('s_small', "I'm fifteen years old, and three feet tall.", .15),
 ('s_never', 'Because I have never told a single lie.', .35),
 ('s_school','At school, everyone calls me Ant.', .25),
 ('s_friend','My best friend tried to help.', .1),
 ('s_brocc', 'Just say you love broccoli, she told me.', .15),
 ('s_cant',  "I couldn't do it.", .15),
 ('s_stay',  'So I stayed small.', .45),
 ('s_sick',  'Until the day my mom got sick.', .4),
 ('s_doc',   'The doctor smiled and said, you will be fine!', .15),
 ('s_grow',  'Then he grew two feet.', .4),
 ('s_cry',   'My mom saw it. And she started to cry.', .35),
 ('s_look',  'Then she looked at me.', .2),
 ('s_ask',   'You never lie, she said. So tell me. Will I be okay?', .5),
 ('s_want',  'I wanted to say yes so badly.', .2),
 ('s_even',  'Even if it made me grow.', .25),
 ('s_yes',   'So I held her hand, and I said, yes.', .7),
 ('s_wait',  'We both waited for me to grow.', .4),
 ('s_secs',  'Five seconds. Ten seconds.', .4),
 ('s_none',  'Nothing. Not even one inch.', .5),
 ('s_truth', "Because it wasn't a lie.", .7),
 ('s_after', 'One month later, she walked me to school.', .25),
 ('s_end',   'And I have never been so happy to be small.', 1.2),
]

HERO = dict(id='hero', top=(36,150,235), pants=(44,54,92), skin=(240,194,154), hair=(66,40,26), style='short', shoe=(250,250,250))
MOM  = dict(id='mom', top=(240,130,160), pants=(110,90,150), skin=(240,196,160), hair=(120,62,32), style='long', shoe=(90,60,60))
DOC  = dict(id='doc', top=(240,244,250), pants=(90,100,120), skin=(198,146,108), hair=(190,192,200), style='short', shoe=(40,40,50))
SALES= dict(id='sales', top=(232,150,40), pants=(96,72,52), skin=(236,188,148), hair=(30,26,30), style='short', shoe=(40,30,30))
MAYOR= dict(id='mayor', top=(52,56,74), pants=(44,46,60), skin=(238,186,150), hair=(40,40,52), style='cap', shoe=(30,30,36))
FRIEND = CHARS['lina']
def person(i):
    r = random.Random(i*13+5)
    return dict(id='p%d'%i, top=r.choice([(226,70,70),(60,180,110),(250,190,50),(140,100,210),(60,190,200),(240,120,60)]),
        pants=r.choice([(50,60,100),(80,70,70),(60,60,70),(120,90,150)]), skin=r.choice([(244,204,170),(222,170,128),(180,126,90),(240,194,154)]),
        hair=r.choice([(40,30,30),(110,70,35),(230,190,90),(190,70,40)]), style=r.choice(['short','long','cap','short']), shoe=(245,245,245))

# ---------------- world ----------------
def make_sky(top, bot, clouds=True):
    h, w = 2960, 2880
    g = np.linspace(0,1,h)[:,None]
    g = np.clip(g*1.7, 0, 1)
    base = (np.array(top)[None,:]*(1-g) + np.array(bot)[None,:]*g)
    img = np.repeat(base[:,None,:], w, 1).astype(np.float32)
    if clouds:
        rng = np.random.default_rng(5); n = np.zeros((h//4, w//4), np.float32)
        for sc_, amp in ((64,1.),(28,.55),(12,.28),(6,.14)):
            a = rng.random((h//4//sc_+2, w//4//sc_+2)).astype(np.float32)
            a = np.concatenate([a, a[:, :1]], 1)
            n += amp*cv2.resize(a, (w//4, h//4), interpolation=cv2.INTER_CUBIC)
        m = np.clip((n-1.05)*2.6, 0, 1)
        m = cv2.resize(m, (w,h))[...,None]
        img = img*(1-m*.92) + 252*m*.92
    return np.ascontiguousarray(np.clip(img,0,255).astype(np.uint8))
_sky = {}
def sky(kind):
    if kind not in _sky:
        _sky[kind] = make_sky((36,112,224),(180,220,255)) if kind=='day' else make_sky((70,80,150),(250,170,120))
    return _sky[kind]

def house(sc, x, z, col, roof, w=5.5, h=4.2, d=4.5):
    sc.box((x,h/2,z), (w,h,d), col, bevel=.1)
    a, b = w/2+.4, d/2+.4; top = h+2.2
    L, R, Lb, Rb = (x-a,h,z+b), (x+a,h,z+b), (x-a,h,z-b), (x+a,h,z-b); F, B = (x,top,z+b), (x,top,z-b)
    sc.tri(L,R,F,col); sc.tri(L,F,B,roof); sc.tri(L,B,Lb,roof); sc.tri(R,F,B,roof); sc.tri(R,B,Rb,roof)
    sc.box((x,1.0,z+d/2+.04), (1.2,2.0,.1), (130,82,52), bevel=.03)
    for dx in (-1.7,1.7):
        sc.box((x+dx,2.6,z+d/2+.04), (1.25,1.25,.08), (255,255,255))
        sc.box((x+dx,2.6,z+d/2+.1), (1.0,1.0,.06), (110,180,235))
        sc.box((x+dx,2.6,z+d/2+.15), (.1,1.0,.03), (255,255,255))

def tree(sc, x, z, h=2.6):
    sc.box((x,h/2,z), (.7,h,.7), (128,86,52), bevel=.08)
    sc.box((x,h+.9,z), (2.8,2.0,2.8), (74,168,66), bevel=.5)
    sc.box((x+.3,h+2.3,z+.1), (1.9,1.4,1.9), (108,198,76), bevel=.45)

def mountains(sc):
    for x,z,hh,r,col in ((-30,-75,22,20,(150,116,96)),(-4,-90,30,26,(132,108,104)),(28,-78,20,19,(158,122,92)),(52,-70,16,16,(140,112,98))):
        p = [(x-r,0,z+r*.4),(x,0,z+r*.7),(x+r,0,z+r*.4)]; t = (x,hh,z)
        sc.tri(p[0],p[1],t,col); sc.tri(p[1],p[2],t,tuple(int(c*.82) for c in col))
        k = .68; cap = [tuple(a+(b-a)*k + (0,0,.3)[i] for i,(a,b) in enumerate(zip(q,t))) for q in p]
        sc.tri(cap[0],cap[1],t,(246,248,255)); sc.tri(cap[1],cap[2],t,(220,228,244))

def town(sc, evening=False):
    sc.sky = sky('evening' if evening else 'day')
    sc.amb = (.68,.66,.7); sc.scol = (.56,.52,.42); sc.fog = (.72,.84,1.); sc.f0, sc.f1 = 55, 230
    sc.box((0,-.5,-30), (170,1,140), (110,196,70), mat=1)
    sc.box((0,.0,-14), (7,.04,60), (206,188,160), mat=1)
    mountains(sc)
    cols = [(244,120,100),(96,170,226),(250,204,90),(176,136,214),(110,204,172),(240,150,180)]
    roofs = [(160,60,52),(56,84,140),(176,108,44),(100,70,140)]
    for i,z in enumerate((-9,-18,-28,-39)):
        house(sc, -9.2, z, cols[i], roofs[i%4]); house(sc, 9.2, z-3, cols[(i+2)%6], roofs[(i+1)%4])
    for x,z in ((-5.6,-4),(5.6,-7),(-5.6,-23),(5.8,-33),(-14,-2),(14,-12),(0,-52)): tree(sc,x,z)
    rnd = random.Random(2)
    for _ in range(60):
        x = rnd.choice((-1,1))*rnd.uniform(4,7); z = rnd.uniform(-24,9)
        sc.box((x,.18,z), (.14,.36,.14), (60,150,60))
        sc.box((x,.4,z), (.26,.16,.26), rnd.choice([(255,90,110),(255,220,60),(255,255,255),(190,110,255)]), bevel=.06)
    for i in range(22):                      # bunting
        x = -5.5 + i*.52; y = 6.6 - .9*math.sin(PI*i/21)
        sc.tri((x,y,-8),(x+.42,y,-8),(x+.21,y-.55,-8), [(255,80,90),(255,210,60),(70,190,255),(120,220,110)][i%4])

def bedroom(sc):
    sc.amb = (.56,.52,.62); sc.scol = (.3,.25,.22); sc.fog = (.2,.15,.25); sc.f0, sc.f1 = 40, 90
    sc.top = sc.bot = (.1,.08,.16)
    sc.box((0,-.5,0), (16,1,16), (170,122,80), mat=1)
    sc.box((0,5,-4.4), (16,10,.4), (132,150,196))
    for x in (-7.2,7.2): sc.box((x,5,0), (.4,10,16), (122,138,182))
    sc.box((3.4,4.3,-4.14), (2.9,2.7,.1), (240,240,250))
    sc.box((3.4,4.3,-4.08), (2.6,2.4,.06), (48,62,130), em=.8)
    sc.box((3.9,4.9,-4.03), (.55,.55,.03), (255,246,200), bevel=.2, em=1.0)
    sc.box((3.4,4.3,-4.0), (.1,2.4,.03), (240,240,250))
    sc.box((-3.6,1.0,-2.6), (1.2,2.0,1.2), (120,84,60), bevel=.08)
    sc.box((-3.6,2.45,-2.6), (.16,.9,.16), (90,80,80))
    sc.box((-3.6,3.1,-2.6), (.9,.6,.9), (255,214,140), bevel=.15, em=.9)
    sc.lights.append((-2.9,3.4,-1.4, .75,.5,.26, 8)); sc.lights.append((3,4,3, .25,.3,.5, 11))

def bed(sc):
    sc.box((0,.45,-1.0), (3.0,.9,3.8), (140,96,66), bevel=.1)
    sc.box((0,1.95,-3.0), (3.2,2.6,.3), (150,104,72), bevel=.12)
    sc.box((0,1.55,-2.4), (2.0,.7,.7), (250,250,255), bevel=.25)
    sc.box((0,1.05,-.3), (3.1,.55,2.5), (96,188,208), bevel=.2)
    sc.box((0,1.36,-1.45), (3.12,.12,.35), (240,246,250), bevel=.04)

def mom(sc, t, mood='sad', head=(0,.08), yaw=0, armR=(.9,.15)):
    return actor(sc, MOM, (0,.12,-1.75), yaw, t, mood=mood, head=head, armL=(.7,.1), armR=armR)

def tears(sc, t, x, y, z, s=1.):
    for i,dx in enumerate((-.23,.23)):
        ph = (t*.9 + i*.5) % 1
        sc.box((x+dx*s, y-ph*.5*s, z), (.08*s,.14*s,.04), (110,200,255), bevel=.03, em=.85)

def cam(t, d, p0, p1, g0, g1, fov=42, shake=0.):
    k = ease(t/d)
    p = np.array(lerp(p0,p1,k), float); g = np.array(lerp(g0,g1,k), float)
    p += np.array((math.sin(t*31)*shake, math.sin(t*37)*shake, 0))
    return Cam(p, g, fov)

def post(img, warm=False):
    gray = cv2.cvtColor(cv2.cvtColor(img, cv2.COLOR_RGB2GRAY), cv2.COLOR_GRAY2RGB)
    return cv2.addWeighted(img, 1.2, gray, -.2, 2)

def shoot(sc, c): return post(render(sc, c))

def tag(img, c, p, text, t, t0, color=(255,224,48)):
    if t < t0: return
    x, y = c.project(p)
    ov = big_img(text, 120, color, (24,18,34)); m = ov.shape[1]*.6
    x = clamp(x, m, W-m); y = clamp(y - 70 - 60*ease((t-t0)/1.0), 240, 900)
    pop(img, ov, t, t0, x, y)

def pop(img, ov, t, t0, cx, cy, dur=.18):
    if t < t0: return
    x = clamp((t-t0)/dur); s = 1 + .25*math.sin(x*PI) - .4*(1-x)**2
    blit(img, ov, cx, cy, round(s,3) if x < 1 else 1., clamp(x*2.5))

def grow(t, t0, a, b, dur=.45):
    x = clamp((t-t0)/dur)
    return a + (b-a)*(ease(x) + .12*math.sin(x*PI))

def say(img, c, head, text, t, t0):
    x, y = c.project(head); ov = bubble_img(text)
    x = clamp(x, ov.shape[1]/2+30, W-ov.shape[1]/2-30); y = clamp(y-90, 300, 850)
    pop(img, ov, t, t0, x, y)

# ---------------- shots ----------------
def s_hook(t,d):
    sc = Scene(); town(sc)
    k = ease((t-.9)/1.6)
    actor(sc, person(1), (-3.0,0,-5), .2, t, scale=1.2+1.3*k, mood='happy')
    actor(sc, person(2), (3.1,0,-7), -.2, t, scale=1.6+1.2*ease((t-1.3)/1.5))
    actor(sc, person(3), (2.0,0,-.5), -.3, t, scale=1.15)
    actor(sc, HERO, (-.7,0,2.0), .15, t, scale=.62, mood='flat')
    c = cam(t,d,(0,2.2,13),(0,4.2,15.5),(0,2.2,-2),(0,3.6,-3),48)
    return shoot(sc,c)

def s_inch(t,d):
    sc = Scene(); town(sc)
    s = grow(t,1.35,1.1,1.25,.25)
    h = actor(sc, person(4), (-.9,0,0), .5, t, scale=s, mood='happy', armR=(.9,.3))
    actor(sc, person(9), (1.3,0,0), -.6, t, scale=1.0, mood='happy')
    c = cam(t,d,(.5,3.2,9.4),(.2,3.3,8),(0,2.7,0),(0,2.85,0),42)
    img = shoot(sc,c)
    say(img,c,(1.3,3.5,0),'do you like my hat?',t,.1) if t < 1.0 else say(img,c,h,'I LOVE it!',t,1.0)
    tag(img,c,(-2.0,h[1]-1.2,0),'+1 inch',t,1.4)
    return img

def s_big(t,d):
    sc = Scene(); town(sc)
    h = actor(sc, person(6), (0,0,0), -.1, t, scale=1.1, mood='happy', armL=(.2,1.0), armR=(.2,1.0))
    c = cam(t,d,(1.0,3.0,7.4),(.6,3.0,6.2),(0,2.7,0),(0,2.7,0),42)
    img = shoot(sc,c); say(img,c,h,'I own a JET.',t,.05); return img

def s_house(t,d):
    sc = Scene(); town(sc)
    s = grow(t,.1,1.1,3.6,.8)
    actor(sc, person(6), (-3.6,0,-4), .35, t, scale=s, mood='shock' if t>.3 else 'happy', armL=(.2,.6), armR=(.2,.6))
    house(sc, 1.6, -5, (250,204,90), (160,60,52))
    actor(sc, person(8), (2.0,0,.5), -.9, t, scale=1.0, mood='shock', head=(0,-.35))
    c = cam(t,d,(0,3.0,14),(0,6.5,19),(-1,3,-4),(-1.6,5.6,-4),48, .02 if .2<t<.8 else 0)
    return shoot(sc,c)

def s_baby(t,d):
    sc = Scene(); town(sc)
    actor(sc, MOM, (-.8,0,0), .5, t, scale=1.25, armR=(1.1,.1), head=(0,.25))
    actor(sc, person(11), (.7,0,.9), -.3, t, scale=.42, mood='happy', armL=(0,1.1), armR=(0,1.1+.3*math.sin(t*10)))
    c = cam(t,d,(1.6,3.4,9),(1.0,2.0,6.2),(0,2.2,0),(.4,1.3,.6),42)
    return shoot(sc,c)

def s_talk(t,d):
    sc = Scene(); town(sc)
    s = grow(t,.85,.42,.85,.3)
    h = actor(sc, person(11), (0,0,0), 0, t, scale=s, mood='happy')
    c = cam(t,d,(.3,2.2,6),(.2,2.1,5.4),(0,1.5,0),(0,1.6,0),42)
    img = shoot(sc,c); say(img,c,h,"I didn't poop.",t,.25); tag(img,c,(1.1,h[1]-.6,0),'+9 inches',t,.9); return img

def s_sales(t,d):
    sc = Scene(); town(sc)
    for x in (-3.8,3.6): tree(sc,x,-3,3.2)
    sc.box((2.0,.9,1.0), (3.0,.9,1.7), (220,50,60), bevel=.3); sc.box((1.8,1.65,1.0), (1.7,.75,1.55), (150,215,245), bevel=.3)
    for x in (.9,3.1): sc.box((x,.45,1.9), (.75,.75,.25), (30,30,36), bevel=.25)
    s = grow(t,1.0,2.0,2.5,.5)
    h = actor(sc, SALES, (-1.1,0,-1.5), .2, t, scale=s, mood='happy', armR=(.5,1.1))
    c = cam(t,d,(0,3.5,16),(0,5,16.5),(0,3.2,-2),(0,4.6,-2),46)
    img = shoot(sc,c); say(img,c,h,'it drives like NEW!',t,.3); return img

def s_legs(t,d):
    sc = Scene(); town(sc)
    for x in (-1.3,1.3):
        sc.box((x,6,-4), (1.8,12,1.9), (44,46,60), bevel=.3); sc.box((x,.4,-3.5), (2.0,.8,3.0), (30,30,36), bevel=.3)
    actor(sc, HERO, (0,0,3), PI-.2, t, scale=.62, head=(0,-.5))
    c = cam(t,d,(1.0,1.2,9),(.8,1.6,9),(0,1.8,-2),(0,5.2,-4),56)
    return shoot(sc,c)

def s_mayor(t,d):
    sc = Scene(); town(sc)
    actor(sc, MAYOR, (0,0,-30), .05, t, scale=grow(t,.5,9.5,11.5,.8), mood='happy', armL=(0,.5), armR=(0,2.5+.15*math.sin(t*6)))
    c = cam(t,d,(0,9,24),(0,15,34),(0,14,-30),(0,19,-30),54)
    img = shoot(sc,c); say(img,c,(0,36,-30),'taxes are going DOWN!',t,.3); return img

def s_me(t,d):
    sc = Scene(); town(sc)
    actor(sc, HERO, (0,0,1), 0, t, scale=.62, mood='flat')
    for i,x in ((2,-2.6),(3,2.7)): actor(sc, person(i), (x,0,-1.5), -x*.15, t, scale=1.9)
    c = cam(t,d,(0,5.5,11),(0,2.2,6.4),(0,1.8,0),(0,1.3,1),44)
    return shoot(sc,c)

def s_small(t,d):
    sc = Scene(); town(sc)
    actor(sc, HERO, (-.5,0,1), .2, t, scale=.62, mood='flat')
    sc.box((.95,1.02,1), (.1,2.05,.1), (255,224,48), em=.5)
    for i in range(7): sc.box((.82,.3*i+.15,1), (.3,.05,.1), (40,34,50))
    c = cam(t,d,(.6,2.1,7),(.3,1.9,6),(.1,1.35,1),(.1,1.35,1),40)
    img = shoot(sc,c); tag(img,c,(1.4,2.0,1),"3' 0\"",t,1.2); return img

def s_never(t,d):
    sc = Scene(); town(sc)
    actor(sc, HERO, (0,0,0), -.12, t, scale=.8, mood='happy', armR=(.9,.5))
    c = cam(t,d,(-.6,2.3,5.6),(-.2,2.1,4.3),(0,1.85,0),(0,1.95,0),42)
    img = shoot(sc,c); pop(img, big_img('LIES: 0', 130, (130,255,150), (20,30,28)), t, .9, W/2, 420); return img

def school(sc):
    town(sc)
    sc.box((0,4.2,-14), (15,8.4,4), (214,110,90), bevel=.15)
    sc.box((0,8.7,-13.6), (15.6,.6,4.4), (150,62,52), bevel=.1)
    sc.box((0,1.6,-11.9), (2.4,3.2,.2), (96,62,46))
    for x in (-5.4,-2.8,2.8,5.4):
        for y in (2.2,5.6): sc.box((x,y,-11.95), (1.7,1.8,.1), (170,220,250))

def s_school(t,d):
    sc = Scene(); school(sc)
    actor(sc, HERO, (0,0,1.5), 0, t, scale=.62, mood='sad', head=(0,.3))
    for i,(x,z) in enumerate(((-2.7,.3),(2.7,.1),(-1.6,-2),(1.8,-2.4))):
        actor(sc, person(20+i), (x,0,z), math.atan2(-x,1.5-z), t+i, scale=1.3, mood='happy', head=(0,.25), armR=(1.4,.1) if i<2 else (0,0))
    c = cam(t,d,(0,5,12.5),(0,3.8,9.6),(0,2,0),(0,1.8,0),46)
    img = shoot(sc,c); say(img,c,(2.7,4.6,.1),'hi ANT!',t,.7); say(img,c,(-2.7,4.6,.3),'ha ha',t,1.2); return img

def friend_scene(t, d, hero_mood, friend_mood, p0, p1, extra=None, fa=(0,0)):
    sc = Scene(); school(sc)
    actor(sc, HERO, (-.8,0,0), .75, t, scale=.62, mood=hero_mood, head=(0,-.2))
    h = actor(sc, FRIEND, (.8,0,0), -.75, t, scale=1.25, mood=friend_mood, head=(0,.2), armR=fa)
    if extra: extra(sc)
    c = cam(t,d,p0,p1,(0,2.1,0),(0,2.2,0),42)
    return sc, c, h

def s_friend(t,d):
    sc,c,h = friend_scene(t,d,'sad','happy',(-.8,3.2,9),(-.4,3.0,8))
    return shoot(sc,c)

def broccoli(sc):
    sc.box((.25,2.35,.75), (.16,.45,.16), (150,200,90), bevel=.05)
    for dx,dy in ((0,.36),(-.2,.26),(.2,.26),(0,.2)):
        sc.box((.25+dx,2.35+dy,.75), (.3,.28,.3), (50,140,60), bevel=.12)

def s_brocc(t,d):
    sc,c,h = friend_scene(t,d,'confused','happy',(.2,3.1,8),(.1,3.0,7.2), broccoli, (1.2,-.2))
    img = shoot(sc,c); say(img,c,h,'say you LOVE it',t,.3); return img

def s_cant(t,d):
    sc = Scene(); school(sc)
    j = .02*math.sin(t*40)
    actor(sc, HERO, (j,0,0), 0, t, scale=.8, mood='shock', armL=(.3,.7), armR=(.3,.7))
    c = cam(t,d,(.3,2.0,5),(.1,1.95,3.9),(0,1.9,0),(0,1.95,0),42,.012)
    img = shoot(sc,c); say(img,c,(0,2.75,0),'I... hate broccoli.',t,.2); return img

def s_stay(t,d):
    sc = Scene(); town(sc, True)
    z = 1 - t*1.2
    actor(sc, HERO, (0,0,z), PI, t, walk=1, scale=.62)
    c = cam(t,d,(0,2.6,8),(0,5,10.5),(0,1.6,-3),(0,2.6,-8),48)
    return shoot(sc,c)

def s_sick(t,d):
    sc = Scene(); bedroom(sc); bed(sc)
    mom(sc,t,'sad',(0,.2+.03*math.sin(t*3)))
    actor(sc, HERO, (-1.7,0,.4), 1.3, t, scale=.62, mood='sad')
    c = cam(t,d,(1.6,4.3,11),(.6,3.9,9.6),(-.5,2,-1),(-.5,2,-1),46)
    return shoot(sc,c)

def doc_scene(t, s, mood='happy'):
    sc = Scene(); bedroom(sc); bed(sc)
    mom(sc,t,'sad',(.4,0))
    h = actor(sc, DOC, (2.45,0,-.6), -.75, t, scale=s, mood=mood, armL=(.6,.2))
    sc.box((2.2,1.55*s,.1), (.14,.14,.06), (80,90,110))
    actor(sc, HERO, (-1.7,0,.4), 1.1, t, scale=.62, mood='shock' if s>1.3 else 'sad', head=(0,-.3 if s>1.3 else 0))
    return sc, h

def s_doc(t,d):
    sc,h = doc_scene(t,1.15)
    c = cam(t,d,(.4,4.0,12),(.6,3.9,11),(.3,2.4,-1),(.3,2.5,-1),48)
    img = shoot(sc,c); say(img,c,h,"you'll be FINE!",t,1.3); return img

def s_grow(t,d):
    s = grow(t,.15,1.15,1.9,.5)
    sc,h = doc_scene(t,s,'shock' if t>.4 else 'happy')
    c = cam(t,d,(.6,3.8,11.5),(.6,4.3,13),(.3,2.6,-1),(.3,3.2,-1),48, .02 if .15<t<.6 else 0)
    img = shoot(sc,c); tag(img,c,(1.2,h[1]-1.6,0),'+2 FEET',t,.5,(255,90,100)); return img

def s_cry(t,d):
    sc = Scene(); bedroom(sc); bed(sc)
    h = mom(sc,t,'sad',(0,.12),.1)
    if t > 1.1: tears(sc,t,0,2.7,-1.21)
    c = cam(t,d,(.6,3.4,5.4),(.3,3.1,3.8),(0,2.65,-1.7),(0,2.7,-1.7),42)
    return shoot(sc,c)

def s_look(t,d):
    sc = Scene(); bedroom(sc); bed(sc)
    y = -.9*ease((t-.2)/.5)
    mom(sc,t,'sad',(y,.1)); tears(sc,t,-.2 if y<-.5 else 0,2.7,-1.2)
    actor(sc, HERO, (-1.7,0,.4), 1.2, t, scale=.62, mood='shock')
    c = cam(t,d,(1.0,3.8,9),(.8,3.7,8.4),(-.8,2.2,-1),(-.8,2.2,-1),46)
    return shoot(sc,c)

def s_ask(t,d):
    sc = Scene(); bedroom(sc); bed(sc)
    k = ease(t/d)
    mom(sc,t,'sad',(-.35,.12),-.2); tears(sc,t,-.1,2.7,-1.2)
    c = cam(t,d,(-1.4,3.4,4.8),(-.7,3.0,2.8),(0,2.75,-1.7),(0,2.75,-1.7),42)
    img = shoot(sc,c)
    if t > d*.62: say(img,c,(0,3.6,-1.7),'will I be okay?',t,d*.62)
    return img

def s_want(t,d):
    sc = Scene(); bedroom(sc)
    actor(sc, HERO, (-.5,0,0), .2, t, scale=.9, mood='sad', head=(0,.1))
    tears(sc,t,-.45,2.25,.55,.9)
    c = cam(t,d,(.2,2.6,5.4),(-.2,2.4,4.2),(-.5,2.1,0),(-.5,2.15,0),42)
    return shoot(sc,c)

def s_even(t,d):
    sc = Scene(); bedroom(sc)
    k = math.sin(clamp((t-.2)/1.3)*PI)
    actor(sc, HERO, (-.5,0,0), 0, t, scale=.9+.9*k, mood='shock' if k>.3 else 'sad', alpha=1)
    c = cam(t,d,(0,3.2,9),(0,3.4,8.6),(-.5,2.6,0),(-.5,2.7,0),44)
    img = shoot(sc,c)
    if k > .2: img = cv2.addWeighted(img, .75, cv2.GaussianBlur(img,(0,0),9), .35, 6)
    return img

def hands(t, d, p0, p1, hero_mood, mom_mood, scale=.62):
    sc = Scene(); bedroom(sc); bed(sc)
    mom(sc,t,mom_mood,(-.45,.1),-.25,(1.2,-.1))
    actor(sc, HERO, (-1.7,0,-.6), 1.25, t, scale=scale, mood=hero_mood, armL=(1.5,0), head=(0,-.15))
    c = cam(t,d,p0,p1,(-.8,2.15,-1.3),(-.8,2.2,-1.3),48)
    return sc, c

def s_yes(t,d):
    sc,c = hands(t,d,(1.4,3.6,6),(.6,3.3,4.6),'happy' if t>1.6 else 'sad','sad')
    img = shoot(sc,c)
    if t > 1.9: say(img,c,(-1.7,2.25,-.6),'yes.',t,1.9)
    return img

def s_wait(t,d):
    sc,c = hands(t,d,(.2,3.4,7),(.2,3.3,6.4),'shock','shock')
    img = shoot(sc,c); pop(img, big_img('?', 220), t, .5, W/2, 430); return img

def s_secs(t,d):
    sc = Scene(); bedroom(sc)
    actor(sc, HERO, (0,0,0), 0, t, scale=.8, mood='shock')
    sc.box((1.25,1.3,0), (.1,2.6,.1), (255,224,48), em=.4)
    for i in range(9): sc.box((1.1,.3*i+.15,0), (.3,.05,.1), (40,34,50))
    c = cam(t,d,(.4,2.3,6.4),(.2,2.2,5.6),(.2,1.7,0),(.2,1.75,0),42)
    img = shoot(sc,c)
    n = 1+int(min(9, t/d*10))
    pop(img, big_img(f'{n}s', 190, (255,255,255), (24,18,34)), t, 0, W/2, 430)
    return img

def s_none(t,d):
    sc = Scene(); bedroom(sc)
    actor(sc, HERO, (0,0,0), 0, t, scale=.8, mood='shock' if t<1.4 else 'happy')
    c = cam(t,d,(0,2.2,4.8),(0,2.15,4.2),(0,1.9,0),(0,1.95,0),42)
    img = shoot(sc,c); pop(img, big_img('+0 inches', 130, (130,255,150), (20,30,28)), t, .9, W/2, 430); return img

def s_truth(t,d):
    sc,c = hands(t,d,(.6,3.4,5.2),(1.6,3.9,7.2),'happy','happy')
    tears(sc,t,-.1,2.7,-1.2)
    for i in range(36):
        r = random.Random(i)
        y = (r.uniform(0,3) + t*r.uniform(.4,.9)) % 3.5
        sc.box((r.uniform(-3,1.6), 1.5+y, r.uniform(-2,0)), (.07,.07,.07), (255,226,140), em=1.0)
    return shoot(sc,c)

def walk_scene(t, d, p0, p1, g0, g1, stop=False):
    sc = Scene(); town(sc)
    z = -2 + (min(t,d*.35) if stop else t)*1.3
    w = 0 if stop and t > d*.35 else 1
    actor(sc, MOM, (.9,0,z), -.0 if w else -.55, t, walk=w, scale=1.25, head=(0 if w else -.2, 0 if w else .25), armL=(0,.15))
    actor(sc, HERO, (-.8,0,z+.1), 0 if w else .5, t, walk=w, scale=.62, head=(0 if w else .2, 0 if w else -.3))
    c = cam(t,d,p0,p1,g0,g1,44)
    return sc, c

def s_after(t,d):
    sc,c = walk_scene(t,d,(2,3.6,12),(1.4,3.2,11.4),(0,2,0),(0,2,1.5))
    return shoot(sc,c)

def s_end(t,d):
    sc,c = walk_scene(t,d,(.3,2.8,9),(.3,6.5,14),(0,2,-.5),(0,3.2,-2), True)
    img = shoot(sc,c)
    return img

# ---------------- voice ----------------
def voice():
    from kokoro_onnx import Kokoro
    k = Kokoro('tts/kokoro-v1.0.onnx', 'tts/voices-v1.0.bin')
    style = .6*k.get_voice_style('am_puck') + .4*k.get_voice_style('am_michael')
    plan = []
    for i,(fn,text,tail) in enumerate(LINES):
        a, sr = k.create(text, voice=style, speed=1.12, lang='en-us')
        loud = np.flatnonzero(np.abs(a) > .008)
        a = a[max(0,loud[0]-240):loud[-1]+960]
        sf.write(f'seg/s{i:02d}.wav', a, sr)
        dur = round((len(a)/sr + .06 + tail)*FPS)/FPS
        # word timing: split at real pauses, then share each chunk by word length
        words = text.split()
        weights = [len(w.strip('.,!?'))+2.0 for w in words]
        gaps = [6.0 if w[-1] in '.!?' else 3.0 if w[-1]==',' else 0 for w in words]
        gaps[-1] = 0
        total = sum(weights)+sum(gaps); speech = len(a)/sr; at = .03; times = []
        for w,wt,g in zip(words,weights,gaps):
            times.append((at, w.strip('.,!?'))); at += speech*(wt+g)/total
        plan.append((fn, dur, times, len(a)/sr))
    return plan

def frame(plan, i, t):
    fn, d, times, speech = plan[i]
    img = np.ascontiguousarray(globals()[fn](t, d))
    cur = None
    for s,w in times:
        if s <= t: cur = (s,w)
    if cur and t < speech + .25:
        pop(img, caption_img(cur[1], 112), t, cur[0] if i or cur[0]>.1 else -1, W/2, 1270, .1)
    return img

def shot(job):
    plan, i = job
    out = f'seg/st{i:02d}.mp4'
    if os.path.exists(out): return out
    p = subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
        '-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-threads','1',out+'.tmp.mp4'], stdin=subprocess.PIPE)
    for f in range(round(plan[i][1]*FPS)): p.stdin.write(frame(plan, i, f/FPS).tobytes())
    p.stdin.close(); assert p.wait() == 0
    os.replace(out+'.tmp.mp4', out)
    return out

# ---------------- music ----------------
SR = 48000
def note(f, d, decay, harm=.35):
    t = np.arange(int(d*SR))/SR
    return (np.sin(2*np.pi*f*t) + harm*np.sin(4*np.pi*f*t) + .12*np.sin(6*np.pi*f*t))*np.exp(-t*decay)*np.minimum(t*200,1)
def hz(n): return 440*2**((n-69)/12)

def music(plan):
    starts = np.cumsum([0]+[p[1] for p in plan]); total = starts[-1]
    x = np.zeros(int((total+4)*SR))
    def add(a, at, g=1.):
        i = int(at*SR)
        if i < 0 or i >= len(x): return
        n = min(len(a), len(x)-i); x[i:i+n] += a[:n]*g
    names = [p[0] for p in plan]
    sad_at = starts[names.index('s_sick')]; lift_at = starts[names.index('s_truth')]
    happy = [(60,64,67),(67,71,74),(69,72,76),(65,69,72)]
    sad = [(57,60,64),(53,57,60),(60,64,67),(55,59,62)]
    rng = np.random.default_rng(3)
    t = 0; bar = 0
    while t < total:
        mood = 'sad' if sad_at <= t < lift_at else 'lift' if t >= lift_at else 'happy'
        beat = .8 if mood=='sad' else .52
        ch = (sad if mood=='sad' else happy)[bar%4]
        if mood == 'happy':
            for k in range(8): add(note(hz(ch[(0,1,2,1,2,1,0,1)[k]]+12), .5, 9), t+k*beat/2, .10)
            for k in (0,2): add(note(hz(ch[0]-24), .5, 7), t+k*beat, .28); add(note(55, .22, 18, 0), t+k*beat, .35)
            for k in (1,3):
                n = rng.standard_normal(int(.09*SR)); add(np.diff(n, prepend=0)*np.exp(-np.arange(len(n))/SR*55), t+k*beat, .09)
        else:
            for k in range(4): add(note(hz(ch[(0,1,2,1)[k]]+12), 1.6, 2.6, .2), t+k*beat, .13)
            for n_ in ch:
                tt_ = np.arange(int(beat*4*SR))/SR
                add(np.sin(2*np.pi*hz(n_)*tt_)*np.sin(np.pi*tt_/(beat*4))**.6, t, .045 if mood=='sad' else .07)
            add(note(hz(ch[0]-24), 2.5, 1.5, .2), t, .2)
            if mood == 'lift':
                for k in range(8): add(note(hz(ch[k%3]+24), .6, 6, .2), t+k*beat/2, .05)
        t += beat*4; bar += 1
    # effects
    for i,fn in enumerate(names):
        a = starts[i]
        if i: 
            n = rng.standard_normal(int(.22*SR)); n = np.convolve(n, np.ones(24)/24, 'same')
            add(n*np.sin(np.pi*np.arange(len(n))/len(n))**2, a-.08, .35)
        for name, when in (('s_inch',1.4),('s_house',.1),('s_talk',.9),('s_sales',1.0),('s_mayor',.5),('s_grow',.15),('s_even',.2)):
            if fn == name:
                tt_ = np.arange(int(.55*SR))/SR
                add(np.sin(2*np.pi*(220*tt_+520*tt_*tt_))*np.exp(-tt_*4), a+when, .28)
        if fn in ('s_legs','s_sick','s_truth'): add(note(52, 1.6, 2.6, .5), a, .55)
        if fn == 's_secs':
            for k in range(10): add(note(1500, .08, 60, 0), a+k*plan[i][1]/10, .25)
        if fn in ('s_wait','s_none'): 
            for k in (0,.25,1.0,1.25): add(note(58, .3, 14, 0), a+k, .6)
    x = x[:int(total*SR)]
    f = int(.6*SR); x[-f:] *= np.linspace(1,0,f)
    return np.tanh(x)

def mix(plan):
    starts = np.cumsum([0]+[p[1] for p in plan])
    sf.write('seg/st_music.wav', music(plan).astype(np.float32)*.7, SR)
    v = np.zeros(int(starts[-1]*24000), np.float32)
    for i in range(len(plan)):
        a,_ = sf.read(f'seg/s{i:02d}.wav', dtype='float32')
        k = int((starts[i]+.03)*24000); n = min(len(a), len(v)-k); v[k:k+n] += a[:n]
    sf.write('seg/st_voice.wav', v/np.abs(v).max()*.9, 24000)
    with open('seg/st.txt','w') as f:
        for i in range(len(plan)): f.write(f"file 'st{i:02d}.mp4'\n")
    fc = ("[2:a]aresample=48000,highpass=f=70,equalizer=f=160:t=q:w=1:g=2,equalizer=f=3800:t=q:w=1:g=3,"
          "acompressor=threshold=-20dB:ratio=3.5:attack=5:release=120:makeup=3,pan=stereo|c0=c0|c1=c0,asplit=2[v][key];"
          "[1:a]pan=stereo|c0=c0|c1=c0,haas=side_gain=0.5,volume=0.6[bed];"
          "[bed][key]sidechaincompress=threshold=0.03:ratio=3:attack=10:release=260[duck];"
          "[duck][v]amix=inputs=2:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]")
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','seg/st.txt','-i','seg/st_music.wav','-i','seg/st_voice.wav',
        '-filter_complex',fc,'-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',
        'out/every_lie_makes_you_taller.mp4'], check=True)

if __name__ == '__main__':
    import pickle
    if sys.argv[1] == 'voice':
        plan = voice(); pickle.dump(plan, open('seg/plan.pkl','wb'))
        print('total', sum(p[1] for p in plan))
    elif sys.argv[1] == 'still':
        plan = pickle.load(open('seg/plan.pkl','rb'))
        tiles = [cv2.resize(frame(plan,i,plan[i][1]*.75), (270,480), interpolation=cv2.INTER_AREA) for i in range(len(plan))]
        while len(tiles)%16: tiles.append(np.zeros_like(tiles[0]))
        for n in range(len(tiles)//16):
            g = tiles[n*16:(n+1)*16]
            cv2.imwrite(f'st{n}.jpg', np.vstack([np.hstack(g[k:k+8]) for k in (0,8)])[...,::-1])
    elif sys.argv[1] == 'render':
        plan = pickle.load(open('seg/plan.pkl','rb'))
        with mp.Pool(2) as pool:
            for o in pool.imap_unordered(shot, [(plan,i) for i in range(len(plan))]): print(o, flush=True)
        mix(plan)
