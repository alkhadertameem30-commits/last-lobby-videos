"""Cube style, batch 2: 'one rewind' + 'every kind act grows a flower' (voice = Bill, imported from mp3 by vimport.py)."""
import sys, os, pickle, math, random, multiprocessing as mp
import numpy as np, cv2, soundfile as sf
import shorts
from more3 import *            # cube characters, phrase captions (frame_w), soft_score, helpers
from more6 import hearts, confetti, XFX6    # (also chains more6's soundtrack as the fallback)
from more4 import FX4

BEN  = dict(HERO, id='ben', top=(255,176,48), pants=(60,70,110))
MAX  = dict(HERO, id='max', top=(70,190,120), pants=(54,60,96))
PARK = dict(OLD, id='park', top=(214,120,160), pants=(90,70,90))
def mute(img, k=.5):
    g = cv2.cvtColor(cv2.cvtColor(img, cv2.COLOR_RGB2GRAY), cv2.COLOR_GRAY2RGB); return cv2.addWeighted(img, 1-k, g, k, 0)

# ================================================================ ONE REWIND
def kitchen(sc, pancakes=True, z=.9):
    warm_home(sc)
    sc.box((-3.4,1.0,-3.4), (3.8,2.0,1.4), (222,214,204), bevel=.05); sc.box((-3.4,2.06,-3.4), (3.9,.12,1.5), (150,104,70), bevel=.03)
    for dx in (-.7,.7): sc.box((-3.4+dx,2.16,-3.4), (.7,.06,.7), (40,40,48), bevel=.02)
    table(sc, z); sc.box((0,1.14,z), (1.1,.06,1.1), (250,250,252), bevel=.02)
    if pancakes:
        for i in range(5): sc.box((0,1.22+.13*i,z), (.8,.12,.8), (232,170,84) if i%2 else (244,196,110), bevel=.05)
        sc.box((0,1.9,z), (.3,.12,.3), (255,236,120), bevel=.03)
def rain(sc, t, n=130):
    for i in range(n):
        r = random.Random(i); sc.box((r.uniform(-4,4), (r.uniform(0,9)-t*14)%9, r.uniform(-3,3)), (.03,.7,.03), (215,228,250), em=.9)
def r_hook(t,d):
    sc = Scene(); town(sc); hs = []
    for i,x in enumerate((-2.9,-1.0,1.0,2.9)): hs.append(A_(sc,person(160+i),(x,0,-.5+(i%2)),t,0,1.0,'happy',armR=(0,2.1+.2*math.sin(t*6+i))))
    c = C_(t,d,(0,5,13),(0,3.6,10.4),(0,2.3,0)); img = shoot(sc,c)
    for i,h in enumerate(hs): badge(img,c,h,'x1',(255,224,48),.9) if t > .8+i*.14 else None
    return img
def r_fix(t,d):
    sc = Scene(); town(sc)
    h = A_(sc,person(165),(-.8,0,0),t,.4,1.0,'shock' if t < d*.55 else 'happy',head=(0,-.2)); A_(sc,person(166),(1.4,0,-.2),t,-.5,1.0,'sad')
    c = C_(t,d,(0,3.6,10),(0,3.3,8.6),(0,2.4,0)); img = shoot(sc,c)
    if t < d*.5: say(img,c,h,'Oops!',t,.3)
    else: big(img,'<< REWIND',t,d*.5,430,130,(255,224,48))
    return img
def r_game(t,d):
    sc = Scene(); town(sc); confetti(sc,t,40)
    h = A_(sc,person(167),(-1.3,0,0),t,.4,1.0,'happy',armR=(0,2.2),armL=(0,2.2)); A_(sc,person(168),(1.5,0,0),t,-.5,1.0,'sad',head=(0,-.2))
    c = C_(t,d,(0,3.8,10),(0,3.4,8.4),(0,2.4,0)); img = shoot(sc,c); big(img,'YOU WIN!',t,.8,430,130,(255,224,48)); return img
def r_ben(t,d):
    sc = Scene(); town(sc)
    h = A_(sc,BEN,(0,0,0),t,0,1.0,'flat')
    c = C_(t,d,(0,3.0,7.8),(0,2.9,5.8),(0,2.7,0),None,44); img = shoot(sc,c); badge(img,c,h,'x1',(255,224,48),1.3); return img
def r_years(t,d):
    sc = Scene(); town(sc)
    A_(sc,BEN,(0,0,.3),t,0,1.0,'flat'); ks = []
    for i,(x,z) in enumerate(((-2.8,-.6),(2.8,-.6),(-1.5,-2),(1.7,-2.2))):
        ks.append(A_(sc,person(170+i),(x,0,z),t+i,math.atan2(-x,2),1.0,'happy',armR=(1.4,.1) if i%2 else (1.2,-.1)))
    c = C_(t,d,(0,3.6,11),(0,3.4,9),(0,2.4,0)); img = shoot(sc,c); say(img,c,ks[0],'Why not use it?',t,.8); return img
def r_save(t,d):
    sc = Scene(); town(sc)
    h = A_(sc,BEN,(0,0,0),t,0,1.0,'happy',head=(0,.1))
    c = C_(t,d,(0,3.0,7.4),(0,2.9,5.8),(0,2.7,0),None,44); img = shoot(sc,c); say(img,c,h,"I'm saving it.",t,1.0); return img
def r_rain(t,d):
    sc = Scene(); town(sc); sc.amb = (.5,.52,.62); sc.sky = make_sky((70,78,96),(150,160,178), False); sc.fog = (.5,.54,.62); rain(sc,t)
    A_(sc,BEN,(0,0,0),t,0,1.0,'worry',head=(0,-.25),armR=(1.0,.5),armL=(1.0,.5))
    pr = clamp((t-d*.62)/.2); sc.box((0,1.95,1.5), (1.2,.22,1.2), (80,80,96), bevel=.04); sc.box((0,2.14-.1*pr,1.5), (.8,.2,.8), (255,70,80), bevel=.05, em=1.0)
    sc.lights.append((0,2.6,2.2,1.0,.4,.4,3))
    img = mute(shoot(sc,C_(t,d,(0,3.2,7.2),(0,3.0,6.0),(0,2.3,.4),None,44)),.4); img = dim(img,.8)
    if t > d-.35: img = cv2.addWeighted(img, 1-(t-(d-.35))/.35, np.full_like(img,255), (t-(d-.35))/.35, 0)
    return img
def r_back(t,d):
    sc = Scene(); kitchen(sc); h = A_(sc,BEN,(.5,0,-.3),t,-.15,.95,'shock' if t < d*.4 else 'happy',head=(0,.1))
    A_(sc,DAD,(-2.3,0,-1.6),t,.5,.95,'happy')
    img = shoot(sc,C_(t,d,(-.3,3.8,10.8),(-.3,3.4,9.4),(-.9,2.2,0)))
    if t < .6: img = cv2.addWeighted(img, t/.6, np.full_like(img,255), 1-t/.6, 0)
    return img
def r_dad(t,d):
    sc = Scene(); kitchen(sc, False)
    h = A_(sc,DAD,(-2.6,0,-1.8),t,.35,1.0,'happy',head=(.1,.15),armR=(.9,.35))
    ph = (t*1.3) % 1.0; sc.box((-1.6,1.55,-.2), (.9,.1,.9), (50,50,58), bevel=.03)
    sc.box((-1.6,1.7+1.8*math.sin(math.pi*ph)*(1 if ph < .6 else 0),-.2), (.6,.16,.6), (244,196,110), Rx(ph*9), .05)
    c = C_(t,d,(-.8,3.4,7.6),(-1.2,3.2,6.0),(-2.0,2.7,-1)); img = shoot(sc,c); say(img,c,h,'~ la la laaa ~',t,.5); return img
def r_normal(t,d):
    sc = Scene(); kitchen(sc); motes(sc,t*.3)
    A_(sc,DAD,(-2.8,0,-1.8),t,.45,.95,'happy',armR=(.9,.35)); A_(sc,BEN,(.5,0,-.3),t,-.2,.95,'happy',head=(0,-.05))
    return shoot(sc,C_(t,d,(.6,3.6,8.6),(.2,3.4,10.4),(-.6,2.3,0)))
def r_eat(t,d):
    sc = Scene(); kitchen(sc); motes(sc,t*.4); k = ease(t/d)
    A_(sc,BEN,(0,0,-.3),t,0,1.0,'happy',head=(0,-.12+.05*math.sin(t*5)),armR=(1.2,.5+.2*math.sin(t*5)))
    tears(sc,t,0,2.4,.4,1.0) if t > d*.4 else None
    return shoot(sc,C_(t,d,(0,3.2,7.4),(0,3.0,5.0),(0,2.4,0),None,44))
def r_end(t,d):
    sc = Scene(); kitchen(sc); hearts(sc,t,0,3.2,-.3,9); motes(sc,t*.4)
    A_(sc,BEN,(.7,0,-.2),t,-.4,1.0,'happy',head=(0,.1),armL=(.9,.6)); A_(sc,DAD,(-.7,0,-.3),t,.4,1.0,'happy',head=(0,.1),armR=(.9,.5))
    return shoot(sc,C_(t,d,(0,3.2,8.0),(0,3.0,6.2),(0,2.5,0),None,44))

RW_LINES = [
 ('r_hook','In this world, everyone gets exactly one rewind in their life.',.3,[('pop',1.6)]),
 ('r_fix','Most people use it to fix a mistake.',.3,[('down',.4),('whoosh',1.8)]),
 ('r_game','Some use it to win a game.',.3,[('pop',1.2),('up',1.5)]),
 ('r_ben','But Ben... never used his.',.3,[('ding',1.0)]),
 ('r_years','Years passed... and everyone kept asking him why.',.3,[('tick',.4),('tick',1.0),('pop',2.0)]),
 ('r_save','He just smiled... and said, "I\'m saving it."',.4,[('ding',1.6)]),
 ('r_rain','Then one rainy Sunday... he finally pressed the button.',.2,[('tick',2.6),('boom',3.6)]),
 ('r_back','And he was back... at his kitchen table.',.3,[('whoosh',.1),('up',.5)]),
 ('r_dad','His dad was flipping pancakes... humming off key.',.3,[('pop',1.1),('pop',2.1)]),
 ('r_normal','Nothing special... just a normal morning.',.3,[]),
 ('r_eat','Ben ate slowly... and memorized every second.',.3,[('heart',1.6)]),
 ('r_end','Because the best day of his life... was never a big one.',1.2,[('up',.2),('ding',2.0)]),
]

# ================================================================ KIND FLOWERS
PETALS = [(255,110,150),(255,214,70),(190,120,255),(120,200,255),(255,150,70),(255,255,255)]
def flower(sc, x, z, k=1.0, col=(255,110,150), y0=0., h=1.9, em=0., sz=1.0):
    if k <= .02: return
    sc.box((x,y0+h*k/2,z), (.13*sz,h*k,.13*sz), (60,160,70)); y = y0+h*k; q = sz*k
    sc.box((x,y+.1*q,z), (.46*q,.4*q,.46*q), (255,220,70), bevel=.08, em=em)
    for dx,dz in ((.42,0),(-.42,0),(0,.42),(0,-.42)): sc.box((x+dx*q,y+.1*q,z+dz*q), (.4*q,.32*q,.4*q), col, bevel=.08, em=em)
def street(sc):
    sc.sky = sky('day'); sc.amb = (.68,.66,.7); sc.scol = (.56,.52,.42); sc.fog = (.72,.84,1.); sc.f0, sc.f1 = 55, 230
    sc.box((0,-.5,-30), (170,1,140), (110,196,70), mat=1); sc.box((0,.0,-14), (7,.04,60), (206,188,160), mat=1); mountains(sc)
    cols = [(244,120,100),(96,170,226),(250,204,90),(176,136,214),(110,204,172),(240,150,180)]; roofs = [(160,60,52),(56,84,140),(176,108,44),(100,70,140)]
    for i,z in enumerate((-9,-18,-28,-39)): house(sc, -9.2, z, cols[i], roofs[i%4]); house(sc, 9.2, z-3, cols[(i+2)%6], roofs[(i+1)%4])
    for x,z in ((-5.6,-4),(5.6,-7),(-5.6,-23),(5.8,-33),(-14,-2),(14,-12),(0,-52)): tree(sc,x,z)
FPOS = []
_r = random.Random(21)
for _i in range(46):
    FPOS.append(((-1 if _i%2 else 1)*(2.0+_r.uniform(0,1.8)), 5-_i*.8+_r.uniform(-.2,.2), PETALS[_i%6]))
def street_flowers(sc, t, t0=0., rate=.07, em=0., n=46):
    for i,(x,z,col) in enumerate(FPOS[:n]): flower(sc, x, z, ease((t-t0-i*rate)/.4), col, em=em)

def f_hook(t,d):
    sc = Scene(); street(sc)
    pos = ((-2.4,0,-.5),(0,0,.4),(2.4,0,-.5)); hs = []
    for i,(x,y,z) in enumerate(pos):
        hs.append(A_(sc,person(180+i),(x,0,z),t,0,1.0,'happy',armR=(0,2.1+.2*math.sin(t*6+i)))); flower(sc,x+1.0,z+.3,ease((t-.8-i*.5)/.5),PETALS[i*2])
    c = C_(t,d,(0,4.4,11.5),(0,3.6,9.6),(0,2.2,0)); return shoot(sc,c)
def f_full(t,d):
    sc = Scene(); street(sc); street_flowers(sc,10); motes(sc,t*.3)
    A_(sc,person(184),(-2.4,0,1),t,.4,1.0,'happy',armR=(0,2.1)); A_(sc,person(185),(2.4,0,.4),t,-.4,1.0,'happy')
    return shoot(sc,C_(t,d,(-1.5,3.6,12),(1.5,3.8,9),(0,2.0,-6)))
def f_empty(t,d):
    sc = Scene(); street(sc); sc.amb = (.5,.5,.58)
    A_(sc,PARK,(0,0,.5),t,0,1.0,'sad',head=(0,.2))
    img = mute(shoot(sc,C_(t,d,(0,3.6,12),(0,3.2,9.6),(0,2.4,-2))), .55); return dim(img,.85)
def f_alone(t,d):
    sc = Scene(); street(sc); sc.amb = (.5,.5,.58)
    for k,(x,col) in enumerate(((-5,(120,100,90)),(6,(90,110,130)))): pass
    h = A_(sc,PARK,(0,0,0),t,0,1.0,'sad',head=(0,.25))
    for dx in (-.9,.9): sc.box((dx,.45,.35), (.7,.9,.5), (150,110,80), bevel=.1); sc.box((dx,1.05,.35), (.5,.06,.06), (230,220,200))
    A_(sc,person(190),(lerp(-6,6,t/d),0,-3),t,-PI/2*.9 if True else 0,1.0,'flat',walk=1)
    img = mute(shoot(sc,C_(t,d,(0,3.1,8),(0,2.9,6.4),(0,2.6,0),None,44)), .5); return dim(img,.88)
def f_max(t,d):
    sc = Scene(); street(sc)
    h = A_(sc,MAX,(lerp(-4,-1.8,ease(t/d)),0,1.4),t,PI/2*.4,1.0,'happy',walk=1 if t < d*.75 else 0)
    A_(sc,PARK,(1.8,0,0),t,-.4,1.0,'sad',head=(0,.2))
    for dx in (1.0,2.6): sc.box((dx,.45,.5), (.7,.9,.5), (150,110,80), bevel=.1)
    c = C_(t,d,(0,3.4,9.6),(0,3.2,8.2),(0,2.4,0)); img = shoot(sc,c)
    if t > d*.5: big(img,'!',t,d*.5,430,200,(255,224,48))
    return img
def _stairs(sc):
    sc.box((0,2.6,-3.5), (14,5.2,.6), (236,170,130)); sc.box((4.6,2.2,-3.16), (1.4,2.4,.1), (130,82,52))
    for i in range(7): sc.box((-4.4+i*1.0+.5, .2*(i+1)*.5+.0, -1.8), (1.0,.2*(i+1),2.6), (214,198,176), bevel=.03)
def f_carry(t,d):
    sc = Scene(); street(sc); _stairs(sc); k = ease(t/d); x = lerp(-4.2,2.0,k); y = max(0, .2*((x+4.4)//1.0+1))
    A_(sc,MAX,(x,y,-.5),t,-PI/2*.9,1.0,'happy',walk=1,armL=(1.0,.5),armR=(1.0,.5))
    for dz in (-.25,.05): sc.box((x+.75,y+1.4,-.5+dz), (.5,.7,.35), (150,110,80), bevel=.08)
    A_(sc,PARK,(x-2.0,max(0,.2*((x-2.0+4.4)//1.0+1)),-.4),t+1,-PI/2*.9,1.0,'happy',walk=.5)
    return shoot(sc,C_(t,d,(-1.0,3.4,10),(1.0,4.0,9),(x*.5,2.6,0)))
def f_bloom(t,d):
    sc = Scene(); street(sc)
    sc.box((0,3,-3.5), (9,6,.5), (236,170,130)); sc.box((0,3.4,-3.2), (2.2,2.2,.14), (255,255,255)); sc.box((0,3.4,-3.12), (1.9,1.9,.1), (126,190,240), em=.4)
    sc.box((0,2.1,-2.95), (2.6,.22,.55), (150,104,70), bevel=.04); sc.box((0,2.34,-2.95), (.8,.3,.5), (190,110,80), bevel=.04)
    flower(sc,0,-2.95,ease((t-.8)/1.2),PETALS[1],y0=2.5,h=.9,em=.6,sz=.7)
    for i in range(14): r = random.Random(40+i); sc.box((r.uniform(-1,1),2.8+((t*.6+i/14)%1)*1.6,-2.8+r.uniform(-.2,.2)), (.07,.07,.07), (255,236,150), em=1.0) if t > 1.0 else None
    sc.lights.append((0,3.2,-1,.8,.6,.3,5))
    return shoot(sc,C_(t,d,(0,3.2,5.6),(0,3.0,3.6),(0,3.0,-3)))
def f_thank(t,d):
    sc = Scene(); street(sc)
    h = A_(sc,person(191),(-1.3,0,0),t,.5,1.0,'happy',head=(.1,.1)); A_(sc,PARK,(1.3,0,0),t,-.5,1.0,'happy',head=(0,.1),armL=(.9,.5))
    sc.box((.1,1.5,.45), (.6,.4,.4), (240,200,90), bevel=.06) if t < d*.55 else None
    flower(sc,0,.8,ease((t-d*.55)/.6),PETALS[0])
    c = C_(t,d,(0,3.4,8.6),(0,3.2,7.0),(0,2.4,0)); img = shoot(sc,c); say(img,c,h,'Thank you!',t,.3); return img
def f_more(t,d):
    sc = Scene(); street(sc); street_flowers(sc,t,.1,.075)
    A_(sc,PARK,(-2.2,0,3.2),t,.4,1.0,'happy'); A_(sc,MAX,(2.2,0,3.4),t,-.4,1.0,'happy')
    return shoot(sc,C_(t,d,(0,4.6,11),(0,5.0,9),(0,1.6,-4)))
def f_glow(t,d):
    sc = Scene(); street(sc); street_flowers(sc,10,em=.7); motes(sc,t*.5)
    for i,x in enumerate((-2.6,-.9,.9,2.6)): A_(sc,person(194+i),(x,0,1.2-(i%2)*1.6),t+i,0,1.0,'happy',armR=(0,2.1+.2*math.sin(t*6+i)))
    for i in range(30): r = random.Random(60+i); sc.box((r.uniform(-4,4),(r.uniform(0,8)-t*1.2)%8,r.uniform(-2,3)), (.14,.1,.04), PETALS[i%6], Ry(t*3+i)@Rx(t*2), .02, .6)
    sc.lights.append((0,5,3,.9,.7,.5,12))
    return shoot(sc,C_(t,d,(0,3.2,12),(0,5.2,10),(0,2.2,-4)))
def f_smile(t,d):
    sc = Scene(); street(sc); hearts(sc,t,1.2,3.2,-.3); street_flowers(sc,10,em=.5,n=30)
    A_(sc,PARK,(0,0,.3),t,0,1.0,'happy',head=(0,.1))
    return shoot(sc,C_(t,d,(0,3.0,7.4),(0,2.9,5.8),(0,2.7,0),None,44))
def f_end(t,d):
    sc = Scene(); street(sc); street_flowers(sc,10,em=.6); hearts(sc,t,0,3.4,-.3,9); motes(sc,t*.4)
    A_(sc,PARK,(-.6,0,.3),t,.3,1.0,'happy',head=(0,.1),armR=(.9,.5)); A_(sc,MAX,(.6,0,.3),t,-.3,1.0,'happy',head=(0,.1),armL=(.9,.5))
    return shoot(sc,C_(t,d,(0,3.4,9.4),(0,3.0,7.0),(0,2.4,0),None,44))

FL_LINES = [
 ('f_hook','In this world, every kind thing you do... grows a flower.',.3,[('pop',1.3),('pop',2.0),('pop',2.8)]),
 ('f_full','Some streets were full of them.',.3,[('up',.3)]),
 ('f_empty',"But Mrs. Park's street... was completely empty.",.3,[('down',1.2)]),
 ('f_alone','Nobody had ever helped her.',.3,[('tick',.8),('tick',1.6)]),
 ('f_max','Then Max noticed... her heavy bags.',.3,[('ding',1.6)]),
 ('f_carry','He carried them all the way up the stairs.',.3,[('steps',.4)]),
 ('f_bloom','And in her window... one tiny flower bloomed.',.3,[('ding',2.0)]),
 ('f_thank','The next day... a neighbor said thank you.',.3,[('pop',1.7)]),
 ('f_more','Then another flower... and another.',.3,[('pop',.6),('pop',1.2),('pop',1.8)]),
 ('f_glow','Soon the whole street... was glowing with color.',.3,[('up',.4),('ding',1.8)]),
 ('f_smile','Mrs. Park smiled... for the first time in years.',.4,[('heart',.6)]),
 ('f_end','One small kindness... can grow a whole garden.',1.2,[('up',.2),('ding',2.0)]),
]
OKSFX = {'tick','ding','pop','up','down','whoosh','heart','boom','steps','glitch','sting'}
VIDEOS8 = {
 'in_this_world_one_rewind': dict(mood='dark', lines=[(a,b,c,[s for s in e if s[0] in OKSFX]) for a,b,c,e in RW_LINES], turn='r_back'),
 'in_this_world_every_kind_act_grows_a_flower': dict(mood='dark', lines=[(a,b,c,[s for s in e if s[0] in OKSFX]) for a,b,c,e in FL_LINES], turn='f_bloom'),
}
XFX8 = {
 'in_this_world_one_rewind': {0:[('chirp',.2,dict(d=1.2,g=.3))],1:[('gasp',.1,{})],3:[('creak',.3,{})],5:[('relief',.2,dict(g=.25))],6:[('riser',1.0,dict(d=2.4,g=.35)),('gust',0,dict(d=3,g=.25))],7:[('relief',.8,dict(g=.4))],9:[('relief',.2,dict(g=.3))],10:[('breath',.6,{})],11:[('relief',3.0,dict(g=.5))]},
 'in_this_world_every_kind_act_grows_a_flower': {0:[('chirp',.2,dict(d=1.2,g=.3))],1:[('chirp',.3,dict(d=1.5,g=.3))],2:[('creak',.4,{})],3:[('breath',.6,{})],5:[('crunch',0,dict(steps=6,gap=.45,g=.4))],6:[('relief',1.4,dict(g=.4))],8:[('chirp',.2,dict(d=1.4,g=.3))],9:[('chirp',.3,dict(d=1.6,g=.35))],10:[('relief',.3,dict(g=.4))],11:[('relief',1.6,dict(g=.5))]},
}

def soundtrack8(name, plan):
    if name not in VIDEOS8: return _prev8(name, plan)
    SRr = shorts.SR; V = VIDEOS8[name]; starts = np.cumsum([0]+[p[1] for p in plan]); total = starts[-1]
    fns = [p[0] for p in plan]; x = soft_score(total, starts[fns.index(V['turn'])], SRr)
    x = np.pad(x, (0, max(0, int((total+3)*SRr)-len(x))))
    def add(a_, at, g=.5):
        i = int(at*SRr)
        if 0 <= i < len(x): m = min(len(a_), len(x)-i); x[i:i+m] += a_[:m]*g
    for i,(fn,text,tail,fx) in enumerate(V['lines']):
        if i: add(shorts.extra_sfx('whoosh')*.4, starts[i]-.1, .5)
        for sname,when in fx: add(shorts.extra_sfx(sname), starts[i]+when)
        for sname,when,kw in XFX8[name].get(i, []): add(FX4[sname](**kw)*1.3, starts[i]+when, .5)
    return np.tanh(x[:int(total*SRr)])
_prev8 = shorts.soundtrack
shorts.soundtrack = soundtrack8
shorts.VIDEOS = VIDEOS8
shorts.__dict__.update({n_: f for n_, f in list(globals().items()) if callable(f) and n_[:2] in ('r_','f_')})
shorts.frame = frame_w

if __name__ == '__main__':
    mode = sys.argv[1]; only = sys.argv[2:] or list(VIDEOS8)
    plans = pickle.load(open('seg/plans.pkl','rb'))
    for name in only:
        plan = plans[name]
        if mode == 'still':
            tiles = [cv2.resize(frame_w(plan,i,plan[i][1]*.7), (270,480), interpolation=cv2.INTER_AREA) for i in range(len(plan))]
            while len(tiles)%7: tiles.append(np.zeros_like(tiles[0]))
            cv2.imwrite(f'seg/{name}.jpg', np.vstack([np.hstack(tiles[k_:k_+7]) for k_ in range(0,len(tiles),7)])[...,::-1])
        else:
            with mp.Pool(2) as pool:
                for o in pool.imap_unordered(shorts.shot, [(name,plan,i) for i in range(len(plan))]): pass
            shorts.mix(name, plan); print('done', name, flush=True)
