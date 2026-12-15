import sys, pickle, math, random, multiprocessing as mp
import numpy as np, cv2
import shorts
from more import *          # reuses the characters + helpers from the last batch

OMAR = dict(person(130), id='omar', top=(90,120,130), pants=(60,70,86), style='cap', hair=(60,60,64))
GRAN = dict(person(97), id='gran', top=(150,90,170), style='long', hair=(225,225,230))
KID  = dict(person(140), id='kid', top=(255,170,40))

def gold(t): return (255,224,48)

def broom(sc, x, z, t):
    a = math.sin(t*5)*.35
    R = Rz(a)
    sc.box((x,1.5,z), (.1,3.0,.1), (150,104,70), R, .03)
    sc.box((x+math.sin(a)*1.45*-1, .12, z), (.8,.24,.3), (220,190,90), R, .05)

def wheel(sc, cx, cy, z, tilt=0.):
    for i in range(10):
        a = i*2*PI/10
        sc.box((cx+.5*math.cos(a), cy+.5*math.sin(a), z), (.4,.11,.13), (50,50,64), Rz(a+PI/2), .03)
    sc.box((cx,cy,z), (.16,.16,.16), (200,200,210), I, .05)
def bike(sc, x, z, broken):
    wheel(sc, x-.8, .55, z)
    wheel(sc, x+.8+(.25 if broken else 0), .55-(.2 if broken else 0), z)
    sc.box((x,1.0,z), (1.4,.13,.13), (230,60,70), Rz(.12), .04)
    sc.box((x-.5,1.3,z), (.1,.6,.1), (230,60,70)); sc.box((x+.65,1.45,z), (.12,.12,.6), (60,60,70))

# ---------------- shots ----------------
def m_hook(t,d):
    sc = Scene(); town(sc)
    hs = [A_(sc,person(91),(-1.9,0,-1),t,.3), A_(sc,person(92),(0,0,1),t,0,.9), A_(sc,person(94),(1.9,0,-1),t,-.3)]
    c = C_(t,d,(0,4.5,13),(0,3.6,11),(0,2.6,0)); img = shoot(sc,c)
    for p,v in zip(hs,('7','23','15')): badge(img,c,p,v,gold(0),.9)
    return img
def m_what(t,d):
    sc = Scene(); town(sc)
    a = A_(sc,GRAN,(-1.2,0,0),t,.7,1.0,'happy'); b = A_(sc,TOMMY,(1.2,0,0),t,-.7,1.0,'happy',armL=(1.0,.5))
    motes(sc,t*.6); c = C_(t,d,(0,3.6,10),(0,3.4,9)); img = shoot(sc,c)
    n = 5 if t < d*.5 else 6
    badge(img,c,a,'12' if False else str(n),gold(0)); badge(img,c,b,'8',gold(0)); return img
def m_mayor(t,d):
    sc = Scene(); town(sc, True)
    a = A_(sc,MAYOR,(-1.15,0,0),t,.75,1.1,'happy'); b = A_(sc,TOMMY,(1.15,0,0),t,-.75,.95,'sad',head=(0,.2))
    c = C_(t,d,(0,3.6,10),(0,3.4,9)); img = shoot(sc,c)
    badge(img,c,a,'12',gold(0),1.0)
    if t > d*.5: badge(img,c,b,'0',(255,80,90),1.3)
    return img
def m_bags(t,d):
    sc = Scene(); town(sc)
    x = lerp(-2.6,.6,t/d)
    h = A_(sc,TOMMY,(x,0,0),t,PI/2*.55,1.0,'happy',walk=1,armL=(1.3,-.3),armR=(1.3,-.3))
    sc.box((x+.55,1.55,.5), (.9,.95,.55), (190,140,90), I, .1); sc.box((x+1.55,1.3,.5), (.7,.8,.5), (170,120,76), I, .1)
    A_(sc,GRAN,(x+2.6,0,0),t,-PI/2*.55,1.0,'happy',walk=1)
    c = C_(t,d,(.2,3.4,10),(.6,3.4,9.2)); img = shoot(sc,c)
    badge(img,c,(x,3.5,0),'0' if t<d*.45 else '1',(130,255,150) if t>=d*.45 else (255,80,90),1.0); return img
def m_lunch(t,d):
    sc = Scene(); school(sc)
    h = A_(sc,TOMMY,(-.9,0,1),t,.7,.95,'happy',armR=(1.3,.2)); A_(sc,KID,(1.2,0,1),t,-.7,.8,'happy')
    bread(sc,0,1.9,1.15,.9)
    c = C_(t,d,(0,3.4,9),(.2,3.1,7.6),(0,2.4,0)); img = shoot(sc,c)
    badge(img,c,h,'2',(130,255,150),1.0); return img
def m_bike(t,d):
    sc = Scene(); town(sc)
    fixed = t > d*.55
    bike(sc,.2,.6,not fixed)
    A_(sc,TOMMY,(-1.5,0,.5),t,.9,.9,'happy',armR=(1.3,.1))
    A_(sc,KID,(1.9,0,.5),t,-.9,.8,'happy' if fixed else 'sad')
    if fixed: motes(sc,t*.8)
    c = C_(t,d,(.2,3.6,13),(.2,3.4,12),(.2,1.9,0)); img = shoot(sc,c)
    badge(img,c,(-1.5,3.4,.5),'3',(130,255,150),1.0); return img
def m_forty(t,d):
    sc = Scene(); town(sc, True)
    h = A_(sc,TOMMY,(0,0,0),t,0,1.0,'happy',armL=(0,2.5),armR=(0,2.5))
    for i,x in enumerate((-2.6,2.6)): A_(sc,person(150+i),(x,abs(math.sin(t*8+i))*.2,-1),t,0,1.0,'happy',armL=(0,2.3),armR=(0,2.3))
    for i in range(70):
        r = random.Random(i); sc.box((r.uniform(-4,4),(r.uniform(0,8)-t*1.6)%8,r.uniform(-3,2)),(.13,.13,.04),[(255,80,90),(255,210,60),(70,190,255),(120,220,110)][i%4],Ry(t*3+i)@Rx(t*2))
    c = C_(t,d,(0,3.6,9.5),(0,3.3,8),(0,2.6,0)); img = shoot(sc,c)
    badge(img,c,h,'40',(130,255,150),1.8); return img
def m_omar(t,d):
    sc = Scene(); school(sc)
    A_(sc,OMAR,(.7,0,0),t,-.4,1.05,'happy',armL=(.9,.3),armR=(.9,.3)); broom(sc,-.3,.9,t)
    A_(sc,TOMMY,(-2.2,0,1),t,.8,.9,'happy',walk=.4)
    c = C_(t,d,(0,3.6,10),(0,3.4,9)); img = shoot(sc,c); return img
def m_num(t,d):
    sc = Scene(); school(sc)
    h = A_(sc,OMAR,(0,0,0),t,0,1.15,'happy',armL=(.9,.3),armR=(.9,.3)); motes(sc,t*.7)
    c = C_(t,d,(.2,3.2,7.6),(0,3.1,6.4),(0,2.8,0)); img = shoot(sc,c)
    s = 1.5 + .08*math.sin(t*30)
    badge(img,c,h,'99,999+',(255,224,48),s)
    if t < .35: img = glitch(img,1-t*3,int(t*30))
    return img
def m_ask(t,d):
    sc = Scene(); school(sc)
    A_(sc,OMAR,(1.05,0,0),t,-.75,1.1,'happy'); h = A_(sc,TOMMY,(-1.2,0,.2),t,.75,.95,'shock')
    c = C_(t,d,(0,3.6,10),(0,3.4,9)); img = shoot(sc,c); say(img,c,h,'how?!',t,.3); return img
def m_never(t,d):
    sc = Scene(); school(sc)
    h = A_(sc,OMAR,(0,0,0),t,0,1.15,'happy'); motes(sc,t*.5)
    c = C_(t,d,(.2,3.2,7.2),(0,3.1,6),(0,2.8,0)); img = shoot(sc,c); say(img,c,h,'I never counted.',t,.8); return img
def m_down(t,d):
    sc = Scene(); town(sc, True)
    h = A_(sc,TOMMY,(0,0,0),t,0,1.0,'flat',head=(0,.25))
    c = C_(t,d,(.2,3.0,6.8),(0,2.8,5.4),(0,2.5,0)); img = shoot(sc,c)
    if t < d*.45: badge(img,c,h,'40',(130,255,150),1.5)
    else: img = glitch(img,.25,int(t*30)) if t < d*.55 else img
    return img
def m_end(t,d):
    sc = Scene(); town(sc, True)
    x = lerp(-1.6,.2,ease(t/d))
    A_(sc,TOMMY,(x,0,.3),t,PI/2*.6,.95,'happy',walk=.8,armL=(1.3,-.3),armR=(1.3,-.3))
    sc.box((x+.55,1.55,.8), (.9,.95,.55), (190,140,90), I, .1)
    A_(sc,GRAN,(x+2.0,0,.3),t,-PI/2*.6,1.0,'happy',walk=.8)
    motes(sc,t*.4); c = C_(t,d,(0,3.4,10),(.4,4.6,12.5),(.2,2,0)); img = shoot(sc,c)
    big(img,'just help',t,d*.5,430,150,(130,255,150)); return img

VIDEOS2 = {
'the_number_above_your_head': dict(mood='happy', sad='m_mayor', lift='m_forty', lines=[
 ('m_hook','In this world, everyone has a number above their head.',.2,[('pop',.3)]),
 ('m_what','It counts how many people they have helped.',.3,[('ding',1.4)]),
 ('m_mayor','The mayor had twelve. Mine was zero.',.35,[('pop',.3),('down',1.5)]),
 ('m_bags','So I started helping everyone. I carried bags.',.2,[('ding',1.9)]),
 ('m_lunch','I shared my lunch.',.2,[('ding',.7)]),
 ('m_bike','I fixed a broken bike.',.25,[('ding',1.1)]),
 ('m_forty','By Friday, I was at forty.',.35,[('up',.2),('pop',.9)]),
 ('m_omar','Then I met Mr. Omar, the school janitor.',.25,[('steps',0)]),
 ("m_num","His number was so high, it did not even fit.",.35,[('glitch',0),('boom',.2)]),
 ('m_ask','How do you help so many people? I asked.',.3,[('pop',1.0)]),
 ('m_never','He smiled and said, I never counted.',.5,[('heart',.8)]),
 ('m_down','So I stopped looking up.',.4,[('down',.5)]),
 ('m_end','And that is when helping finally felt good.',1.5,[('up',.2),('pop',1.5)]),
]),
}

if __name__ == '__main__':
    mode = sys.argv[1]
    shorts.VIDEOS = VIDEOS2
    shorts.__dict__.update({n: f for n, f in globals().items() if callable(f) and n[:2] == 'm_'})
    if mode == 'voice':
        old = pickle.load(open('seg/plans.pkl','rb'))
        shorts.voice_all()
        new = pickle.load(open('seg/plans.pkl','rb')); old.update(new)
        pickle.dump(old, open('seg/plans.pkl','wb')); sys.exit()
    plans = pickle.load(open('seg/plans.pkl','rb'))
    for name in VIDEOS2:
        plan = plans[name]
        if mode == 'still':
            tiles = [cv2.resize(shorts.frame(plan,i,plan[i][1]*.7), (270,480), interpolation=cv2.INTER_AREA) for i in range(len(plan))]
            while len(tiles)%7: tiles.append(np.zeros_like(tiles[0]))
            cv2.imwrite(f'seg/{name}.jpg', np.vstack([np.hstack(tiles[k_:k_+7]) for k_ in range(0,len(tiles),7)])[...,::-1])
        else:
            with mp.Pool(2) as pool:
                for o in pool.imap_unordered(shorts.shot, [(name,plan,i) for i in range(len(plan))]): pass
            shorts.mix(name, plan); print('done', name, flush=True)
