"""Cube style, batch 1: '100 words a day' + 'one wish' (voice = Bill, imported from mp3 by vimport.py)."""
import sys, os, pickle, math, random, multiprocessing as mp
import numpy as np, cv2, soundfile as sf
import shorts
from more3 import *            # cube characters, phrase captions (frame_w), soft_score, helpers

LEO = dict(TOMMY, id='leo', top=(236,80,60))
MIA = dict(MOM, id='mia', top=(255,140,190), pants=(120,100,200))
SAM = dict(HERO, id='sam', top=(70,170,240))
def hearts(sc, t, x, y, z, n=7):
    for i in range(n):
        k = (t*.5 + i/n) % 1.0; hx = x + math.sin(i*2.1)*.9; hy = y + k*2.6
        sc.box((hx,hy,z+math.cos(i)*.3), (.2,.2,.05), (255,110,150), Rz(.78), .05, 1.0)
        sc.box((hx-.11,hy+.09,z+math.cos(i)*.3), (.14,.14,.05), (255,110,150), I, .05, 1.0); sc.box((hx+.11,hy+.09,z+math.cos(i)*.3), (.14,.14,.05), (255,110,150), I, .05, 1.0)
def confetti(sc, t, n=60):
    for i in range(n):
        r = random.Random(i); sc.box((r.uniform(-4,4), (r.uniform(0,8)-t*1.6)%8, r.uniform(-3,2)), (.13,.13,.04), [(255,80,90),(255,210,60),(70,190,255),(120,220,110)][i%4], Ry(t*3+i)@Rx(t*2))
def count(n, col=(255,224,48)): return str(n)

# ================================================================ 100 WORDS
def c_hook(t,d):
    sc = Scene(); town(sc); hs = []
    for i,x in enumerate((-2.9,-1.0,1.0,2.9)): hs.append(A_(sc,person(120+i),(x,0,-.5+(i%2)),t,0,1.0,'happy',armR=(0,2.1+.2*math.sin(t*6+i))))
    c = C_(t,d,(0,5,13),(0,3.6,10.4),(0,2.3,0)); img = shoot(sc,c)
    for i,h in enumerate(hs): badge(img,c,h,'100',(255,224,48),.9) if t > .5+i*.12 else None
    return img
def c_spend(t,d):
    sc = Scene(); town(sc); hs = []
    for i,x in enumerate((-2.6,0,2.6)): hs.append(A_(sc,person(124+i),(x,0,0),t,0,1.0,'flat'))
    c = C_(t,d,(0,3.6,10.5),(0,3.3,9),(0,2.5,0)); img = shoot(sc,c)
    k = clamp(t/d)
    for i,h in enumerate(hs): badge(img,c,h,str(max(0,int(lerp(100-i*6,0,k)))),(255,224,48) if k < .8 else (255,80,90),1.0)
    if t > d*.7: big(img,'SILENT',t,d*.7,430,170,(255,80,90))
    return img
def c_small(t,d):
    sc = Scene(); town(sc)
    A_(sc,person(130),(-1.4,0,0),t,.5,1.0,'happy',armR=(0,1.6+.3*math.sin(t*8))); A_(sc,person(131),(1.4,0,0),t,-.5,1.0,'happy',armL=(0,1.6+.3*math.sin(t*8+2)))
    h1 = (-1.4,4.5,0); h2 = (1.4,4.5,0)
    c = C_(t,d,(0,3.4,9.4),(0,3.2,8),(0,2.5,0)); img = shoot(sc,c)
    say(img,c,h1,'blah blah',t,.3); say(img,c,h2,'so true...',t,1.0)
    for i in range(3): badge(img,c,(-1.4,5.2,0),'-%d'%(i+1),(255,120,100),.8) if int(t*2) % 3 == i else None
    return img
def c_leo(t,d):
    sc = Scene(); town(sc)
    h = A_(sc,LEO,(0,0,0),t,0,1.0,'flat');
    c = C_(t,d,(0,3.0,7.6),(0,2.9,5.6),(0,2.7,0),None,44); img = shoot(sc,c); badge(img,c,h,'100',(255,224,48),1.3); return img
def c_morning(t,d):
    sc = Scene(); school(sc)
    x = lerp(-3.4,2.0,t/d)
    h = A_(sc,LEO,(x,0,.8),t,-PI/2*.8,1.0,'flat',walk=1)
    for i,xx in enumerate((-4.6,3.8)): A_(sc,person(133+i),(xx,0,-1),t,0,1.0,'happy')
    c = C_(t,d,(0,4.2,11),(0,3.8,9.6),(0,2.4,0)); img = shoot(sc,c); badge(img,c,h,'100',(255,224,48),1.0); say(img,c,h,'...',t,.4); return img
def c_tease(t,d):
    sc = Scene(); school(sc)
    A_(sc,LEO,(0,0,.3),t,0,1.0,'sad',head=(0,.25))
    ks = []
    for i,(x,z) in enumerate(((-2.8,-.6),(2.8,-.6),(-1.4,-2),(1.6,-2.2))):
        ks.append(A_(sc,person(136+i),(x,0,z),t+i,math.atan2(-x,2),1.0,'happy',armR=(1.4,.1) if i%2 else (1.2,-.1)))
    c = C_(t,d,(0,3.6,11),(0,3.4,9),(0,2.4,0)); img = shoot(sc,c); say(img,c,ks[0],'Why won\'t you talk?',t,.5); return img
def c_smile(t,d):
    sc = Scene(); school(sc)
    h = A_(sc,LEO,(0,0,0),t,0,1.0,'happy',head=(0,.1))
    c = C_(t,d,(0,3.0,7.4),(0,2.9,5.8),(0,2.7,0),None,44); img = shoot(sc,c); badge(img,c,h,'100',(255,224,48),1.3); return img
def c_gran(t,d):
    sc = Scene(); warm_home(sc)
    A_(sc,GRAN,(1.0,0,-.4),t,-.5,1.0,'sad',head=(0,.2)); A_(sc,LEO,(-1.0,0,.3),t,.6,1.0,'sad',head=(0,-.1))
    c = C_(t,d,(0,3.2,9.0),(0,3.0,7.6),(0,2.2,0)); return shoot(sc,c)
def c_memory(t,d):
    sc = Scene(); warm_home(sc)
    h = A_(sc,GRAN,(.8,0,-.2),t,-.35,1.0,'confused',head=(0,.2)); A_(sc,LEO,(-1.3,0,.3),t,.6,1.0,'happy',armR=(1.1,.3))
    c = C_(t,d,(0,3.2,8.8),(0,3.0,7.0),(0,2.4,0)); img = shoot(sc,c)
    big(img,'?',t,.3,520,330,(255,224,48)); return img
def c_evening(t,d):
    sc = Scene(); night(sc)
    x = lerp(-3.0,2.4,t/d); h = A_(sc,LEO,(x,0,.6),t,-PI/2*.8,1.0,'flat',walk=1)
    c = C_(t,d,(0,4.4,11),(0,3.8,9.6),(0,2.4,0)); img = shoot(sc,c)
    badge(img,c,h,str(max(0,int(lerp(100,20,t/d)))),(255,224,48),1.1); return img
def c_words(t,d):
    sc = Scene(); warm_home(sc)
    A_(sc,GRAN,(.9,0,-.3),t,-.45,1.0,'happy' if t > d*.55 else 'confused',head=(0,.2)); h = A_(sc,LEO,(-1.1,0,.3),t,.6,1.0,'happy',head=(0,.1))
    c = C_(t,d,(0,3.0,8.4),(0,2.9,6.8),(0,2.4,0),None,44); img = shoot(sc,c)
    say(img,c,h,"It's me... Leo. I love you.",t,.2)
    k = clamp((t-.2)/(d*.6)); badge(img,c,(-1.1,4.6,.3),str(max(0,int(lerp(6,0,k)))),(255,80,90),1.1)
    return img
def c_smile2(t,d):
    sc = Scene(); warm_home(sc); hearts(sc,t,.9,3.2,-.3)
    A_(sc,GRAN,(.9,0,-.3),t,-.45,1.0,'happy',head=(0,.1),armL=(.6,.9)); A_(sc,LEO,(-1.1,0,.3),t,.6,1.0,'happy',head=(0,.1))
    motes(sc,t*.4); return shoot(sc,C_(t,d,(0,3.0,8.6),(0,2.9,7.0),(0,2.5,0),None,44))
def c_end(t,d):
    sc = Scene(); warm_home(sc); hearts(sc,t,0,3.0,-.3,9)
    A_(sc,GRAN,(.55,0,-.3),t,-.35,1.0,'happy',head=(0,.1),armL=(.9,.6)); A_(sc,LEO,(-.75,0,.2),t,.35,1.0,'happy',head=(0,.1),armR=(.9,.5))
    motes(sc,t*.4)
    return part2_(shoot(sc,C_(t,d,(0,3.0,8.6),(0,2.9,7.0),(0,2.5,0),None,44)),t,d)
def part2_(img,t,d): return img

WORDS_LINES = [
 ('c_hook','In this world, everyone gets exactly one hundred words a day.',.3,[('pop',1.2)]),
 ('c_spend',"Spend them wisely... because when they're gone, you go silent.",.3,[('tick',.3),('tick',.9),('boom',3.6)]),
 ('c_small','Most people waste them on small talk.',.3,[('pop',.3),('pop',1.0)]),
 ('c_leo','But Leo... was saving his.',.3,[('ding',.8)]),
 ('c_morning','Every morning, he said almost nothing.',.3,[('steps',.2)]),
 ('c_tease',"The kids teased him... \"Why won't you talk?\"",.3,[('pop',.4)]),
 ('c_smile','He just smiled... and kept counting.',.3,[('ding',1.3)]),
 ('c_gran','Because his grandmother... was losing her memory.',.3,[('down',1.4)]),
 ('c_memory','And she only remembered him... when he spoke to her.',.3,[('ding',1.8)]),
 ('c_evening','So every evening... he spent his last words on her.',.3,[('steps',.2),('tick',1.5),('tick',2.1)]),
 ('c_words','"It\'s me... Leo. I love you."',.4,[('heart',.2),('up',1.5)]),
 ('c_smile2','And every night... she smiled... and remembered.',.4,[('up',.3),('ding',2.4)]),
 ('c_end','The most powerful words... are the ones you save for someone who needs them.',1.2,[('up',.2)]),
]
# ================================================================ ONE WISH
def cake_scene(sc, t, lit=True, z=1.1):
    table(sc,z); cake(sc,0,1.38,z,lit,t)
def w1(t,d):
    sc = Scene(); town(sc); cake_scene(sc,t); confetti(sc,t)
    for i,x in enumerate((-3.2,-1.7,1.7,3.2)): A_(sc,person(140+i),(x,0,.2),t,0,.85,'happy',armR=(0,2.2+.2*math.sin(t*6+i)))
    img = shoot(sc,C_(t,d,(0,4,11),(0,3.4,8.6),(0,2.0,0))); big(img,'10th BIRTHDAY',t,.4,420,120,(255,224,48)); return img
def w2(t,d):
    sc = Scene(); town(sc); cake_scene(sc,t); hs = []
    for i,x in enumerate((-2.9,-1.0,1.0,2.9)): hs.append(A_(sc,person(144+i),(x,0,-.3),t,0,.85,'happy',armR=(0,2.2),armL=(0,.0)))
    c = C_(t,d,(0,3.8,12.8),(0,3.4,11.2),(0,2.2,0)); img = shoot(sc,c)
    for i,(h,txt) in enumerate(zip(hs,('a toy!','candy!','fame!'))):
        if .2+i*.8 <= t < 1.0+i*.8: say(img,c,h,txt,t,.2+i*.8)
    return img
def w3(t,d):
    sc = Scene(); town(sc); cake_scene(sc,t); sc.lights.append((0,2.6,1.9,1.0,.7,.3,5))
    x = lerp(-2.0,0,ease(t/d)); A_(sc,MIA,(x,0,2.4),t,.3*(1-ease(t/d)),.85,'happy',walk=1 if t<d*.8 else 0)
    return shoot(sc,C_(t,d,(.4,3.2,10.4),(.1,2.8,8.2),(0,1.9,1.4)))
def w4(t,d):
    sc = Scene(); warm_home(sc); cake_scene(sc,t,True,.9); sc.lights.append((0,1.9,1.6,.55,.38,.16,4))
    A_(sc,MIA,(0,0,-.2),t,0,.85,'shock')
    return dim(shoot(sc,C_(t,d,(0,3.4,6.6),(0,3.2,5.2),(0,2.4,.4),None,44)),.92)
def w5(t,d):
    sc = Scene(); warm_home(sc); motes(sc,t*.3)
    A_(sc,MIA,(0,0,0),t,0,.9,'confused',head=(0,.3))
    img = shoot(sc,C_(t,d,(0,3.0,6.6),(0,2.9,5.4),(0,2.3,0),None,44)); big(img,'?',t,.3,520,340,(255,224,48)); return img
def w6(t,d):
    sc = Scene(); warm_home(sc)
    A_(sc,MIA,(-.9,0,0),t,.7,.9,'confused'); h = A_(sc,SAM,(1.0,0,.1),t,-.7,.9,'happy',head=(.15,.0))
    c = C_(t,d,(0,3.0,7.4),(0,2.9,6),(0,2.3,0)); img = shoot(sc,c); say(img,c,h,'Wish for anything you want.',t,.3); return img
def w7(t,d):
    sc = Scene(); warm_home(sc)
    h = A_(sc,MIA,(-.9,0,0),t,.7,.9,'happy'); A_(sc,SAM,(1.0,0,.1),t,-.7,.9,'flat')
    c = C_(t,d,(0,3.0,7.4),(0,2.9,6),(0,2.3,0)); img = shoot(sc,c); say(img,c,h,'What did you wish for?',t,.3); return img
def w8(t,d):
    sc = Scene(); warm_home(sc); sc.lights.clear() if False else None
    A_(sc,SAM,(0,0,0),t,0,.95,'sad',head=(0,.35))
    img = shoot(sc,C_(t,d,(0,2.8,5.6),(0,2.7,4.2),(0,2.4,0),None,42)); return dim(img,.85)
def w9(t,d):
    sc = Scene(); warm_home(sc)
    h = A_(sc,SAM,(0,0,0),t,0,.95,'happy',head=(0,.2))
    c = C_(t,d,(0,2.9,6.0),(0,2.8,4.6),(0,2.4,0),None,42); img = shoot(sc,c); say(img,c,h,'I wished for a friend.',t,.25); return img
def w10(t,d):
    sc = Scene(); town(sc)
    A_(sc,MIA,(-.9,0,0),t,.4,.9,'happy',head=(0,.1)); A_(sc,SAM,(.9,0,0),t,-.4,.9,'happy',head=(0,.1))
    img = shoot(sc,C_(t,d,(0,3.6,9.6),(0,3.2,8.0),(0,2.4,0))); big(img,'NEXT DOOR',t,.9,420,140,(255,224,48)); return img
def w11(t,d):
    sc = Scene(); warm_home(sc)
    A_(sc,MIA,(0,0,0),t,0,.95,'sad',head=(0,.25)); tears(sc,t,0,2.4,.65,.95); motes(sc,t*.3)
    return shoot(sc,C_(t,d,(0,2.8,5.4),(0,2.7,4.0),(0,2.5,0),None,42))
def w12(t,d):
    sc = Scene(); warm_home(sc); cake_scene(sc,t,t < d*.45,.9); confetti(sc,t,0 if t < d*.45 else 60)
    A_(sc,MIA,(0,0,-.2),t,0,.85,'happy',head=(0,.2) if t < d*.4 else (0,-.1)); sc.lights.append((0,1.9,1.6,.55,.38,.16,4)) if t < d*.45 else None
    return shoot(sc,C_(t,d,(0,3.4,6.6),(0,3.2,5.2),(0,2.4,.4),None,44))
def w13(t,d):
    sc = Scene(); town(sc); hearts(sc,t,0,2.8,-.3,9); motes(sc,t*.4)
    A_(sc,MIA,(-.55,0,0),t,.3,.9,'happy',head=(0,.1),armR=(.9,.5)); A_(sc,SAM,(.55,0,0),t,-.3,.9,'happy',head=(0,.1),armL=(.9,.5))
    return shoot(sc,C_(t,d,(0,3.4,8.4),(0,3.0,6.2),(0,2.3,0),None,44))
WISH_LINES = [
 ('w1','In this world, every kid gets one wish on their tenth birthday.',.3,[('pop',.6)]),
 ('w2','Other kids wished for toys... for candy... for fame.',.3,[('pop',.3),('pop',1.1),('pop',1.9)]),
 ('w3',"Then it was Mia's turn.",.3,[('steps',.1)]),
 ('w4','She stood in front of the glowing candles... and froze.',.3,[('heart',1.9)]),
 ('w5','She had no idea what to wish for.',.3,[('tick',.5),('tick',1.2)]),
 ('w6','Her best friend Sam leaned in... and whispered, "Wish for anything you want."',.3,[('whoosh',.4)]),
 ('w7','Mia smiled... and asked him, "What did you wish for, when you turned ten?"',.3,[('pop',.4)]),
 ('w8','Sam went quiet.',.5,[('down',.2)]),
 ('w9','"I wished for a friend," he said.',.35,[('ding',1.0)]),
 ('w10','"The very next day... you moved in next door."',.35,[('up',.2),('ding',1.8)]),
 ('w11',"Mia's eyes filled with tears.",.4,[('heart',.3)]),
 ('w12','She blew out the candles... and wished for nothing.',.4,[('whoosh',1.6),('boom',2.0)]),
 ('w13','Because she already had... everything she wanted.',1.2,[('up',.2),('ding',1.6)]),
]
OKSFX = {'tick','ding','pop','up','down','whoosh','heart','boom','steps','glitch','sting'}
VIDEOS6 = {
 'in_this_world_100_words': dict(mood='dark', lines=[(a,b,c,[s for s in e if s[0] in OKSFX]) for a,b,c,e in WORDS_LINES], turn='c_gran'),
 'in_this_world_one_wish': dict(mood='dark', lines=[(a,b,c,[s for s in e if s[0] in OKSFX]) for a,b,c,e in WISH_LINES], turn='w8'),
}
XFX6 = {
 'in_this_world_100_words': {1:[('riser',2.8,dict(d=1.0,g=.3))],4:[('crunch',0,dict(steps=3,gap=.5,g=.4))],5:[('gasp',.1,{})],7:[('creak',.6,{})],9:[('crunch',0,dict(steps=4,gap=.45,g=.4))],10:[('relief',2.8,dict(g=.4))],11:[('chirp',.2,dict(d=1.2,g=.3))],12:[('relief',4.0,dict(g=.5))]},
 'in_this_world_one_wish': {0:[('chirp',.2,dict(d=1.2,g=.3))],1:[('relief',.2,dict(g=.25))],3:[('breath',1.0,{})],5:[('breath',.4,{})],7:[('creak',.2,{})],10:[('breath',.8,{})],11:[('breath',1.4,{}),('relief',2.2,dict(g=.45))],12:[('relief',.6,dict(g=.5))]},
}
# the FX4 sound helpers live in more4; import lazily so this file stays cube-only
from more4 import FX4

def soundtrack6(name, plan):
    if name not in VIDEOS6: return _prev6(name, plan)
    SRr = shorts.SR; V = VIDEOS6[name]; starts = np.cumsum([0]+[p[1] for p in plan]); total = starts[-1]
    fns = [p[0] for p in plan]; x = soft_score(total, starts[fns.index(V['turn'])], SRr)
    x = np.pad(x, (0, max(0, int((total+3)*SRr)-len(x))))
    def add(a_, at, g=.5):
        i = int(at*SRr)
        if 0 <= i < len(x): m = min(len(a_), len(x)-i); x[i:i+m] += a_[:m]*g
    for i,(fn,text,tail,fx) in enumerate(V['lines']):
        if i: add(shorts.extra_sfx('whoosh')*.4, starts[i]-.1, .5)
        for sname,when in fx: add(shorts.extra_sfx(sname), starts[i]+when)
        for sname,when,kw in XFX6[name].get(i, []): add(FX4[sname](**kw)*1.3, starts[i]+when, .5)
    return np.tanh(x[:int(total*SRr)])
_prev6 = shorts.soundtrack
shorts.soundtrack = soundtrack6
shorts.VIDEOS = VIDEOS6
shorts.__dict__.update({n_: f for n_, f in list(globals().items()) if callable(f) and (n_[:2] == 'c_' or (n_[0] == 'w' and n_[1:].isdigit()))})
shorts.frame = frame_w

if __name__ == '__main__':
    mode = sys.argv[1]; only = sys.argv[2:] or list(VIDEOS6)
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
