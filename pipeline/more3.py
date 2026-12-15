import sys, os, pickle, math, random, multiprocessing as mp
import numpy as np, cv2, soundfile as sf
import shorts
from more2 import *      # helpers + characters (and everything from more.py)

GHOST = dict(TOMMY, id='ghost', top=(24,24,36), pants=(18,18,28), skin=(40,40,56), hair=(18,18,26), shoe=(18,18,26))

def paper(sc, x, y, z, rot=I, col=(252,248,232)):
    sc.box((x,y,z), (.72,.95,.04), col, rot, .02)
    for k in range(3): sc.box((x,y+.22-.2*k,z+.03), (.5,.05,.01), (70,70,90), rot, 0)

def w_hook(t,d):
    sc = Scene(); town(sc)
    for i,x in enumerate((-1.9,-.65,.65,1.9)):
        A_(sc,person(91+i),(x,0,-1+(i%2)),t,0,1.0,'flat',armR=(0,2.3+.25*math.sin(t*6+i)))
    return shoot(sc,C_(t,d,(0,7,15),(0,4.6,12.5),(0,2.2,0)))
def w_wake(t,d):
    sc = Scene(); town(sc)
    for i,x in enumerate((-2.3,0,2.3)):
        A_(sc,person(96+i),(x,0,0),t,0,1.0,'happy',armL=(0,2.5),armR=(0,2.5))
    motes(sc,t*.5)
    return shoot(sc,C_(t,d,(0,3.6,10.5),(0,3.3,9),(0,2.6,0)))
def w_me(t,d):
    sc = Scene(); town(sc)
    A_(sc,TOMMY,(0,0,0),t,0,1.0,'shock')
    for i,x in enumerate((-2.8,2.8)): A_(sc,person(100+i),(x,0,-2),t,0,1.0,'flat')
    return shoot(sc,C_(t,d,(0,3,7.4),(0,2.8,5.6),(0,2.6,0),None,44))
def w_remember(t,d):
    sc = Scene(); town(sc)
    h = A_(sc,TOMMY,(0,0,1),t,0,1.0,'confused')
    for i,x in enumerate((-2.6,2.6)): A_(sc,person(103+i),(x,0,-1),t,0,1.0,'flat')
    c = C_(t,d,(0,3.4,10),(0,3.2,8.4),(0,2.4,0)); img = shoot(sc,c); say(img,c,h,'I remember it all.',t,.4); return img
def w_write(t,d):
    sc = Scene(); warm_home(sc); table(sc,.9)
    A_(sc,TOMMY,(0,0,-.2),t,0,1.0,'happy',armR=(1.2,.2+.12*math.sin(t*10)),head=(0,.2))
    paper(sc,0,1.15,1.0,Rx(-1.2));
    return shoot(sc,C_(t,d,(.3,3.2,6.6),(.1,3.0,5.4),(0,2.0,.4)))
def w_notes(t,d):
    sc = Scene(); town(sc)
    for i,x in enumerate((-3.6,-1.2,1.2,3.6)):
        sc.box((x,1.2,-1.2), (.12,2.4,.12), (130,90,60)); paper(sc,x,2.7,-1.1+.0,Ry(.2*math.sin(t*3+i)))
    x = lerp(-2.4,2.4,t/d)
    A_(sc,TOMMY,(x,0,.6),t,-PI/2*.8,1.0,'happy',walk=1,armR=(1.2,.3))
    return shoot(sc,C_(t,d,(0,3.8,11),(0,3.6,10),(0,2.4,0)))
def w_happy(t,d):
    sc = Scene(); town(sc)
    for i,x in enumerate((-2.4,0,2.4)):
        A_(sc,person(106+i),(x,abs(math.sin(t*5+i))*.16,0),t,0,1.0,'happy',armR=(1.1,.3))
        paper(sc,x+.7,1.7,.45)
    motes(sc,t*.5)
    return shoot(sc,C_(t,d,(0,3.4,10),(0,3.2,8.8),(0,2.6,0)))
def w_found(t,d):
    sc = Scene(); hall(sc); paper(sc,0,3.0,-3.92)
    h = A_(sc,TOMMY,(-.6,0,-.5),t,.3,1.0,'shock',head=(0,.0))
    c = C_(t,d,(.5,3.2,7.2),(.3,3.0,5.8),(0,2.8,-2)); img = shoot(sc,c); return img
def w_text(t,d):
    sc = Scene(); hall(sc); paper(sc,0,3.0,-3.92)
    img = shoot(sc,C_(t,d,(0,3.0,3.2),(0,3.0,1.6),(0,3.0,-3.9),None,40))
    pop(img, bubble_img('STOP WRITING NOTES'), t, .3, W/2, 700); return img
def w_hand(t,d):
    sc = Scene(); warm_home(sc)
    A_(sc,TOMMY,(0,0,0),t,0,1.0,'shock',armL=(1.3,.3),armR=(1.3,-.3))
    paper(sc,-.62,2.1,.9); paper(sc,.62,2.1,.9)
    img = shoot(sc,C_(t,d,(0,3.0,7.2),(0,2.9,6),(0,2.3,0),None,42))
    big(img,'SAME HANDWRITING',t,d*.4,420,110,(255,224,48)); return img
def w_night(t,d):
    sc = Scene(); night(sc)
    A_(sc,TOMMY,(0,0,0),t,0,1.0,'flat')
    img = shoot(sc,C_(t,d,(0,5,12),(0,3.4,8),(0,2.4,0))); big(img,'12:00',t,d*.5,420,200,(255,80,90)); return img
def w_midnight(t,d):
    sc = Scene(); night(sc)
    z = lerp(-7,-1,ease(t/d))
    A_(sc,GHOST,(.3,0,z),t,0,1.0,'flat',walk=1,armL=(1.3,.0),armR=(1.3,.0))
    paper(sc,.3,1.8,z+.8)
    return shoot(sc,C_(t,d,(-1.2,2.2,6),(-1.0,2.0,5),(.3,2.2,-3),(.3,2.2,-2),46,.01))
def w_me2(t,d):
    sc = Scene(); night(sc)
    h = A_(sc,TOMMY,(0,0,0),t,0,1.0,'flat',head=(0,.5),armL=(1.3,.1),armR=(1.3,.1))
    paper(sc,0,1.7,.7)
    img = shoot(sc,C_(t,d,(0,2.8,5.6),(0,2.7,4.2),(0,2.5,0),None,42))
    big(img,'IT WAS ME',t,d*.35,420,150,(255,80,90))
    if t > d*.35 and t < d*.35+.4: img = glitch(img,.6,int(t*30))
    return img
def w_end(t,d):
    sc = Scene(); night(sc)
    A_(sc,TOMMY,(0,0,0),t,0,1.0,'sad',head=(0,.2))
    img = shoot(sc,C_(t,d,(.2,3.0,7),(0,2.8,5.2),(0,2.5,0),None,42))
    return part2(img,t,d)

VIDEOS3 = {'the_town_that_forgets': dict(mood='dark', sad=None, lift=None, lines=[
 ('w_hook','In this world, our town *forgets everything* every night.',.3,[('pop',.3)]),
 ('w_wake','Every morning, everyone wakes up *brand new*.',.3,[('up',.4)]),
 ('w_me','Except me.',.45,[('boom',.1)]),
 ('w_remember','I remember *every single thing*.',.35,[('heart',.5)]),
 ('w_write','So I started writing *notes*.',.25,[('pop',.6)]),
 ('w_notes','I left one on every door, so the town would feel *less lost*.',.3,[('ding',1.2)]),
 ('w_happy','And it *worked*. Everyone was happy.',.4,[('up',.5)]),
 ('w_found','Then one morning, I found a note I *never wrote*.',.35,[('sting',1.5)]),
 ('w_text','It said, *stop writing notes*.',.55,[('boom',.4)]),
 ('w_hand','It was in my *own handwriting*.',.4,[('glitch',.8)]),
 ('w_night','So that night, I stayed awake *to watch*.',.3,[('tick',.5),('tick',1.1)]),
 ('w_midnight','At midnight, someone walked up *to my door*.',.35,[('steps',0),('heart',1.2)]),
 ('w_me2','And when I saw their face, it was *me*.',.45,[('boom',1.4),('glitch',1.6)]),
 ('w_end','I forget too. I just forget *different*.',1.9,[('heart',.2),('boom',1.9)]),
])}

def voice_one():
    from kokoro_onnx import Kokoro
    k = Kokoro('tts/kokoro-v1.0.onnx', 'tts/voices-v1.0.bin')
    style = .6*k.get_voice_style('am_puck') + .4*k.get_voice_style('am_michael')
    plans = {}
    for name,V in VIDEOS3.items():
        os.makedirs(f'seg/{name}', exist_ok=True); plan = []
        for i,(fn,text,tail,fx) in enumerate(V['lines']):
            a, sr = k.create(text.replace('*',''), voice=style, speed=1.1, lang='en-us')
            loud = np.flatnonzero(np.abs(a) > .008); a = a[max(0,loud[0]-240):loud[-1]+960]
            sf.write(f'seg/{name}/v{i:02d}.wav', a, sr)
            dur = round((len(a)/sr + .06 + tail)*shorts.FPS)/shorts.FPS
            words = text.split(); cw = [w.replace('*','') for w in words]
            wt = [len(w.strip('.,!?'))+2.0 for w in cw]
            gp = [6.0 if w[-1] in '.!?' else 3.0 if w[-1]==',' else 0 for w in cw]; gp[-1] = 0
            tot = sum(wt)+sum(gp); at = .03; times = []
            for w,a_,g in zip(words,wt,gp):
                times.append((at, w)); at += len(a)/sr*(a_+g)/tot
            plan.append((fn, dur, times, len(a)/sr))
        plans[name] = plan; print(name, round(sum(p[1] for p in plan),1))
    old = pickle.load(open('seg/plans.pkl','rb')); old.update(plans); pickle.dump(old, open('seg/plans.pkl','wb'))

def chunks(times):
    out = []; cur = []
    for s,w in times:
        cur.append((s,w))
        if len(cur) == 3 or w.replace('*','')[-1] in '.,!?': out.append(cur); cur = []
    if cur: out.append(cur)
    return [(c[0][0], ' '.join(w for _,w in c)) for c in out]

def frame_w(plan, i, t):
    fn, d, times, speech = plan[i]
    img = np.ascontiguousarray(shorts.__dict__[fn](t, d))
    cur = None
    for s,txt in chunks(times):
        if s <= t: cur = (s,txt)
    if cur and t < speech + .25:
        pop(img, caption_img(cur[1], 100), t, cur[0] if i or cur[0]>.1 else -1, W/2, 1300, .1)
    return img

class Sharp:
    """draws characters with squarer, Roblox/Minecraft-style cube parts"""
    def __init__(s, sc): s.sc = sc
    def box(s, pos, size, color, rot=I, bevel=0., *a): return s.sc.box(pos, size, color, rot, bevel*.22, *a)
    def __getattr__(s, k): return getattr(s.sc, k)
_actor = shorts.actor
def actor_sharp(sc, *a, **k): return _actor(Sharp(sc), *a, **k)
shorts.actor = actor_sharp

# ---------- original soft music-box score for this story (no existing tune) ----------
def _hz(m): return 440.0*2**((m-69)/12)
def _bell(f, dur, amp, sr, bright=1.0):
    n = int(dur*sr); t = np.arange(n)/sr
    env = np.exp(-t*3.0)*(1-np.exp(-t*250))
    w = np.sin(2*np.pi*f*t) + .38*bright*np.sin(4*np.pi*f*t)*np.exp(-t*5) + .12*bright*np.sin(6*np.pi*f*t)*np.exp(-t*9)
    return amp*w*env
def _pad(freqs, dur, amp, sr):
    n = int(dur*sr); t = np.arange(n)/sr
    env = np.minimum(1, t/.9)*np.minimum(1, (dur-t)/.9)
    return amp*env*sum(np.sin(2*np.pi*f*t)+.3*np.sin(2*np.pi*f*2*t) for f in freqs)/len(freqs)
CH = {'C':[60,64,67,72], 'Am':[57,60,64,69], 'F':[53,60,65,69], 'G':[55,62,67,71], 'Dm':[57,62,65,69], 'E':[52,59,64,68]}
MEL_A = {'C':[(0,76,2),(2,74,1),(3,72,1)], 'Am':[(0,72,2),(2,76,2)], 'F':[(0,77,2),(2,76,1),(3,72,1)], 'G':[(0,74,2),(2,71,2)]}
MEL_B = {'Am':[(0,76,3)], 'F':[(0,77,2),(2,76,2)], 'Dm':[(0,74,2),(2,69,2)], 'E':[(0,71,4)]}
def soft_score(total, turn, sr):
    bpm = 78; beat = 60/bpm; bar = 4*beat; out = np.zeros(int((total+4)*sr))
    def put(a, at):
        i = int(at*sr)
        if 0 <= i < len(out): n = min(len(a), len(out)-i); out[i:i+n] += a[:n]
    nbars = int(total/bar)+1; turn_bar = int(turn/bar)
    seqA = ['C','Am','F','G']; seqB = ['Am','F','Dm','E']
    for b in range(nbars):
        B = b >= turn_bar; ch = (seqB if B else seqA)[(b-turn_bar if B else b) % 4]
        if B and b == nbars-1: ch = 'E'
        t0 = b*bar; tones = CH[ch]
        pat = [0,2,1,2,0,2,1,2] if B else [0,1,2,3,2,1,2,3]
        for k in range(8): put(_bell(_hz(tones[pat[k]]), 1.6, .11 if B else .15, sr, .7 if B else 1.0), t0+k*beat/2)
        for off,m,ln in (MEL_B if B else MEL_A)[ch]: put(_bell(_hz(m), ln*beat+1.4, .24 if B else .27, sr), t0+off*beat)
        put(_pad([_hz(tones[0]-12),_hz(tones[1]-12),_hz(tones[2]-12)], bar+.8, .05 if not B else .045, sr), t0)
        if B:                                   # soft heartbeat under the second half
            for k in (0,2):
                n = int(.35*sr); tt = np.arange(n)/sr; put(.16*np.sin(2*np.pi*52*tt)*np.exp(-tt*14), t0+k*beat)
    fade = np.minimum(1, np.maximum(0, (total+.8-np.arange(len(out))/sr))/2.2)
    out *= fade; out = out/np.abs(out).max()*.62
    return out
_orig_soundtrack = shorts.soundtrack
def soundtrack_light(name, plan):
    if name != 'the_town_that_forgets': return _orig_soundtrack(name, plan)
    SRr = shorts.SR; starts = np.cumsum([0]+[p[1] for p in plan]); total = starts[-1]
    fns = [p[0] for p in plan]; x = soft_score(total, starts[fns.index('w_found')], SRr)
    x = np.pad(x, (0, max(0, int((total+3)*SRr)-len(x))))
    def add(a, at):
        i = int(at*SRr)
        if 0 <= i < len(x): n = min(len(a), len(x)-i); x[i:i+n] += a[:n]*.5
    for i,(fn,text,tail,fx) in enumerate(VIDEOS3[name]['lines']):
        if i: add(shorts.extra_sfx('whoosh')*.4, starts[i]-.1)
        for sname,when in fx: add(shorts.extra_sfx(sname), starts[i]+when)
    return np.tanh(x[:int(total*SRr)])
shorts.soundtrack = soundtrack_light

shorts.VIDEOS = VIDEOS3
shorts.__dict__.update({n: f for n, f in list(globals().items()) if callable(f) and n[:2] in ('w_','f_','n_','k_','d_','m_')})
shorts.frame = frame_w

if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'voice': voice_one(); sys.exit()
    plans = pickle.load(open('seg/plans.pkl','rb'))
    for name in VIDEOS3:
        plan = plans[name]
        if mode == 'still':
            tiles = [cv2.resize(frame_w(plan,i,plan[i][1]*.7), (270,480), interpolation=cv2.INTER_AREA) for i in range(len(plan))]
            while len(tiles)%7: tiles.append(np.zeros_like(tiles[0]))
            cv2.imwrite(f'seg/{name}.jpg', np.vstack([np.hstack(tiles[k_:k_+7]) for k_ in range(0,len(tiles),7)])[...,::-1])
        else:
            with mp.Pool(2) as pool:
                for o in pool.imap_unordered(shorts.shot, [(name,plan,i) for i in range(len(plan))]): pass
            shorts.mix(name, plan); print('done', name, flush=True)
