import sys, pickle, math, random, multiprocessing as mp
import numpy as np, cv2
from PIL import Image, ImageDraw
import shorts
from shorts import *

PI = math.pi
SIS  = dict(person(90), id='sis', top=(240,110,170), style='long')
DAD  = dict(MAYOR, id='dad', top=(70,110,150))
NEIGH= dict(person(93), id='neigh', top=(110,170,90), style='cap')
PLAY = dict(CHARS['zed'], id='player', top=(120,60,220), pants=(40,40,70), skin=(240,196,160), hair=(120,60,220), shoe=(255,220,60))
CAPT = dict(person(95), id='capt', top=(40,80,210), pants=(210,40,50), style='short', hair=(240,200,80), shoe=(210,40,50))

def pill(text, col=(255,224,48)):
    f = font(46); w = int(f.getlength(text))+56
    im = Image.new('RGBA', (w,92), (0,0,0,0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((3,3,w-4,88), 24, fill=(20,18,30,238), outline=col, width=6)
    d.text((w/2,46), text, font=f, fill=col, anchor='mm')
    return np.array(im)
def badge(img, c, head, text, col=(255,224,48), s=1.0):
    x, y = c.project(head); ov = pill(text, col)
    blit(img, ov, clamp(x, ov.shape[1]*s/2+8, W-ov.shape[1]*s/2-8), clamp(y-70, 110, 1100), s)

def dog(sc, x, z, t, yaw=0., k=1.0, sad=False):
    R = Ry(yaw); o = np.array((x,0,z))
    def p(off, size, col, rot=I, b=.08):
        sc.box(tuple(o + R @ np.array(off)*k), tuple(round(v*k,3) for v in size), col, R@rot, b*k)
    fur, dark = (222,160,92), (140,90,52)
    jit = math.sin(t*28)*.015 if sad else 0
    p((jit,.5,-.1), (.6,.5,.85), fur, b=.16)
    for sx in (-.2,.2):
        for sz in (-.42,.22): p((sx,.15,sz), (.18,.32,.2), fur)
    p((jit,1.0,.38), (.74,.64,.6), fur, b=.2)
    p((jit,.88,.72), (.38,.28,.2), (246,214,170)); p((jit,.98,.84), (.14,.1,.06), (40,26,30))
    for sx in (-.4,.4): p((sx+jit,1.02,.34), (.16,.5,.3), dark, Rz(sx*.6))
    for sx in (-.18,.18): p((sx+jit,1.12,.69), (.11,.06 if sad else .13,.04), (30,20,28), b=0)
    p((math.sin(t*12)*(.02 if sad else .2),.82,-.62), (.14,.5,.14), dark, Rx(-.6))
    sc.shadows.append((x,z,.7*k,.4))

def rain(sc, t, n=220):
    rnd = random.Random(11)
    for i in range(n):
        x, z = rnd.uniform(-7,7), rnd.uniform(-12,7)
        y = 9 - ((t*13 + rnd.random()*9) % 9)
        sc.box((x,y,z), (.022,.42,.022), (170,200,255), em=.75)

def dim(img, a): return cv2.convertScaleAbs(img, alpha=a)
def part2(img, t, d, text='PART 2?'):
    if t > d-1.4:
        img = dim(img, max(.12, 1-(t-(d-1.4))*3)); pop(img, big_img(text,190), t, d-1.25, W/2, 800)
    return img

# =============== 1. BEST FRIEND TIMER ===============
def f_hook(t,d):
    sc = Scene(); town(sc)
    hs = [A_(sc,person(91),(-1.9,0,-1),t,.3), A_(sc,TOMMY,(0,0,1),t,0,.9), A_(sc,person(92),(1.9,0,-1),t,-.3)]
    c = C_(t,d,(0,4.5,13),(0,3.6,11),(0,2.6,0)); img = shoot(sc,c)
    for p,v in zip(hs,(f'3d {59-int(t*8)}s','??:??',f'00:{int(50-t*8):02d}')): badge(img,c,p,v,s=.8)
    return img
def f_zero(t,d):
    sc = Scene(); town(sc)
    a = A_(sc,person(92),(-1.2,0,0),t,.7,1.0,armR=(0,2.4)); b = A_(sc,NEIGH,(1.2,0,0),t,-.7,1.0,armL=(0,2.4))
    motes(sc,t*.6); c = C_(t,d,(0,3.6,10),(0,3.4,9)); img = shoot(sc,c)
    v = '00:01' if t < d*.45 else '00:00'
    for p in (a,b): badge(img,c,p,v,(130,255,150) if t >= d*.45 else (255,224,48))
    return img
def bus(sc):
    town(sc)
    sc.box((0,4.2,-1.6), (4.6,.22,2.0), (70,110,170), bevel=.05)
    for x in (-2.1,2.1): sc.box((x,2.1,-2.4), (.18,4.2,.18), (80,86,100))
    sc.box((0,.65,-1.9), (3.6,.18,.8), (150,104,70), bevel=.04)
def f_sis(t,d):
    sc = Scene(); bus(sc)
    a = A_(sc,SIS,(-1.0,0,0),t,.8,1.0); A_(sc,CHARS['lina'],(1.0,0,0),t,-.8,1.0,armL=(1.0,.3))
    c = C_(t,d,(.8,3.6,10),(.2,3.3,8.6)); img = shoot(sc,c); badge(img,c,(0,3.8,0),'00:00',(130,255,150)); return img
def shawarma(sc,x,y,z,a):
    rot = Rz(a)
    sc.box((x,y,z), (.4,.95,.34), (236,204,140), rot, .14)
    c = np.array((x,y,z)) + rot @ np.array((0,.52,0))
    sc.box(tuple(c), (.34,.22,.3), (150,84,46), rot, .08); sc.box(tuple(c+(.06,.1,.05)), (.14,.12,.14), (90,170,70), rot, .04)
def f_dad(t,d):
    sc = Scene(); town(sc, True)
    A_(sc,DAD,(-1.05,0,0),t,.75,1.1,'shock',armR=(1.5,.0)); A_(sc,person(96),(1.05,0,0),t,-.75,1.1,'shock',armL=(1.5,.0))
    w = math.sin(t*14)*.18; shawarma(sc,math.sin(t*9)*.15,2.2,.75,.9+w)
    c = C_(t,d,(.3,3.4,9),(.1,3.2,7.8)); img = shoot(sc,c); say(img,c,(1.05,3.7,0),"it's MINE",t,.5); return img
def f_mine(t,d):
    sc = Scene(); town(sc)
    h = A_(sc,TOMMY,(0,0,0),t,0,.95,'sad',head=(0,.1))
    c = C_(t,d,(.4,3.0,7.4),(.1,2.8,5.8),(0,2.5,0)); img = shoot(sc,c)
    badge(img,c,h,'ERROR',(255,80,90),1.4 if int(t*5)%2 else 1.3)
    if t < .35: img = glitch(img,1-t*3,int(t*30))
    return img
def f_alone(t,d):
    sc = Scene(); school(sc)
    A_(sc,TOMMY,(0,0,1),t,0,.9,'sad',head=(0,.3))
    sc.box((0,.75,2.1), (1.8,.16,.8), (150,104,70), bevel=.04); sc.box((0,.4,2.1), (.3,.7,.3), (110,76,54))
    bread(sc,0,1.0,2.15,.8)
    for i,x in enumerate((-4,4)):
        for j in (0,1): A_(sc,person(100+i*2+j),(x+(j-.5)*1.3,0,-4),t,.9 if j==0 else -.9,1.0)
    return shoot(sc,C_(t,d,(.6,4,10),(0,5.5,14),(0,2,0)))
def alley(sc, t):
    night(sc); rain(sc,t)
    sc.box((-1.6,1.0,-1.0), (1.5,2.0,1.3), (70,120,100), bevel=.12); sc.box((-1.6,2.08,-1.0), (1.65,.2,1.45), (60,104,86), bevel=.07)
def f_rain(t,d):
    sc = Scene(); alley(sc,t)
    x = lerp(4.0,1.1,ease(t/(d*.75)))
    A_(sc,TOMMY,(x,0,.6),t,-PI/2,.95,'shock' if t>d*.6 else 'sad',walk=1 if t<d*.75 else 0)
    dog(sc,-.8,.2,t,.6,.75,True)
    img = shoot(sc,C_(t,d,(.3,4,11),(0,3.4,9.4),(0,1.8,0)))
    if t > d*.45: big(img,'*sniff*',t,d*.45,640,100,(200,220,255),300)
    return img
def f_dog(t,d):
    sc = Scene(); alley(sc,t); dog(sc,0,.6,t,.1,1.3,True); sc.lights.append((.8,2.5,3,.7,.55,.4,7))
    return shoot(sc,C_(t,d,(.5,2.6,7),(.2,2.0,5),(0,1.1,.6),None,42))
def f_coat(t,d):
    sc = Scene(); night(sc); rain(sc,t)
    z = lerp(-2.5,1.0,t/d)
    A_(sc,TOMMY,(0,0,z),t,0,1.0,'happy',walk=1,armL=(1.35,-.35),armR=(1.35,-.35))
    sc.box((0,1.5,z+.75), (.85,.5,.5), (236,80,60), bevel=.2)
    for off,size,col in (((0,1.95,.85),(.55,.48,.45),(222,160,92)),((0,1.86,1.1),(.28,.2,.14),(246,214,170)),((0,1.94,1.18),(.1,.08,.05),(40,26,30)),
                         ((-.32,1.96,.82),(.12,.36,.22),(140,90,52)),((.32,1.96,.82),(.12,.36,.22),(140,90,52)),((-.13,2.04,1.08),(.08,.1,.04),(30,20,28)),((.13,2.04,1.08),(.08,.1,.04),(30,20,28))):
        sc.box((off[0],off[1],z+off[2]), size, col, bevel=.04)
    return shoot(sc,C_(t,d,(.6,3.2,8),(.2,3.0,7),(0,2.0,0)))
def warm_home(sc):
    bedroom(sc); sc.lights.append((0,3.5,3,.8,.55,.35,9))
def f_beep(t,d):
    sc = Scene(); warm_home(sc)
    h = A_(sc,TOMMY,(-.8,0,0),t,.5,.95,'shock',head=(0,-.25)); dog(sc,.9,.5,t,-.5,.95)
    c = C_(t,d,(.4,3.2,8.6),(.2,3.0,7.4),(0,2.1,0)); img = shoot(sc,c)
    badge(img,c,h,'ERROR' if t < d*.55 else '...',(255,80,90),1.3); big(img,'BEEP!',t,d*.45,420,170); return img
def f_timer(t,d):
    sc = Scene(); warm_home(sc)
    h = A_(sc,TOMMY,(0,0,0),t,0,1.0,'shock'); motes(sc,t*.5)
    c = C_(t,d,(.2,2.9,6.6),(0,2.8,5.4),(0,2.6,0)); img = shoot(sc,c)
    z = t >= d*.4
    badge(img,c,h,'00:00' if z else 'ERROR',(130,255,150) if z else (255,80,90),1.8); return img
def f_end(t,d):
    sc = Scene(); town(sc)
    x = lerp(-1.5,.3,ease(t/d))
    h = A_(sc,TOMMY,(x,0,.5-t*.0),t,.6,.95,'happy',walk=.6); dog(sc,x+1.4,.8+abs(0),t,1.1,.85)
    motes(sc,t*.4); c = C_(t,d,(.2,3.4,9),(.6,4.6,12),(.3,2,0)); img = shoot(sc,c)
    badge(img,c,h,'00:00',(130,255,150)); big(img,'best friend',t,d*.55,430,140,(130,255,150)); return img

# =============== 2. NPC ===============
def n_hook(t,d):
    sc = Scene(); town(sc)
    h = A_(sc,TOMMY,(0,0,0),t,0,1.0,'shock' if t>d*.4 else 'happy')
    c = C_(t,d,(0,3.2,9),(0,2.8,6),(0,2.5,0)); img = shoot(sc,c); badge(img,c,h,'NPC #4071',(130,255,150),1.3)
    if t > d*.55: img = glitch(img,.5*(1-(t-d*.55)/(d*.45)),int(t*30))
    return img
def neigh_shot(t,d,n):
    sc = Scene(); town(sc)
    h = A_(sc,NEIGH,(1.0,0,0),t,-.6,1.05,armL=(0,2.4+.2*math.sin(t*9) if n else 2.4)); A_(sc,TOMMY,(-1.2,0,.3),t,.8,.95,'flat')
    c = C_(t,d,(-.3+.3*n,3.5,9.4),(-.1+.3*n,3.3,8.4)); img = shoot(sc,c)
    badge(img,c,(-1.2,3.2,.3),'NPC #4071',(130,255,150),.8)
    return img, c, h
def n_same(t,d):
    img,c,h = neigh_shot(t,d,0); say(img,c,h,'nice weather today!',t,d*.35); return img
def n_again(t,d):
    img,c,h = neigh_shot(t,d,1); say(img,c,h,'nice weather today!',t,0)
    k = min(2,int(t/(d/3))); big(img,f'DAY {(1,2,3)[k]}',t,k*d/3,1000 if False else 360,150,(255,224,48)); return img
def n_me(t,d):
    sc = Scene(); town(sc)
    h = A_(sc,TOMMY,(0,0,0),t,0,1.0,'happy' if t<d*.6 else 'shock',armR=(0,2.4) if t<d*.6 else (0,0))
    c = C_(t,d,(.5,3.0,7.6),(.2,2.9,6.4),(0,2.5,0)); img = shoot(sc,c); say(img,c,h,'I LOVE bread!',t,.2); return img
def npc_duo(t, d, mood='happy', p0=(.6,3.6,10), p1=(.2,3.4,8.8), walk=False, frozen=False):
    sc = Scene(); town(sc)
    x = lerp(5.0,1.25,ease(t/(d*.8))) if walk else 1.25
    if frozen: freeze(sc,len(sc.parts))
    a = A_(sc,TOMMY,(-1.15,0,0),t if not frozen else 0,.75,.95,mood)
    b = A_(sc,PLAY,(x,0,0),t if not frozen else 0,-PI/2 if walk and t<d*.8 else -.75,1.1,'happy',walk=1 if walk and t<d*.8 else 0)
    c = C_(t,d,p0,p1); img = shoot(sc,c)
    badge(img,c,a,'NPC #4071',(130,255,150),.8); badge(img,c,b,'xX_Liam_Xx',(190,140,255),.8)
    return img, c, a, b
def n_player(t,d): return npc_duo(t,d,'flat',walk=True)[0]
def keycap(img, t, at):
    im = Image.new('RGBA',(300,300),(0,0,0,0)); dr = ImageDraw.Draw(im)
    down = t > at+.5
    dr.rounded_rectangle((20,40,280,290), 44, fill=(120,124,140))
    dr.rounded_rectangle((20,20 if not down else 36,280,250 if not down else 276), 44, fill=(248,248,252), outline=(30,28,40), width=8)
    dr.text((150,138 if not down else 156), 'E', font=font(150), fill=(30,28,40), anchor='mm')
    pop(img, np.array(im), t, at, W/2, 520)
def n_press(t,d):
    img = npc_duo(t,d,'shock',(.2,3.4,8.8),(.1,3.3,8))[0]; keycap(img,t,.15); return img
def dialog_img(lines, hi=None):
    im = Image.new('RGBA',(940,330),(0,0,0,0)); dr = ImageDraw.Draw(im)
    dr.rounded_rectangle((3,3,936,326), 34, fill=(16,16,28,238), outline=(130,255,150), width=6)
    dr.text((44,60), 'SCRIPT  -  NPC #4071', font=font(38), fill=(130,255,150), anchor='lm')
    for i,l in enumerate(lines):
        dr.text((44,150+i*90), l, font=font(58), fill=(255,255,255), anchor='lm')
    return np.array(im)
def n_lines(t,d):
    img = dim(npc_duo(t,d,'flat')[0], .5); pop(img, dialog_img(['"Welcome to our town!"','"Welcome to our town!"']), t, .1, W/2, 560); return img
def n_instead(t,d):
    sc = Scene(); town(sc, True)
    h = A_(sc,TOMMY,(0,0,0),t,0,1.0,'sad')
    c = C_(t,d,(.2,2.9,6.6),(0,2.7,4.6),(0,2.55,0),None,42,.004); img = shoot(sc,c)
    say(img,c,h,'help me.',t,d*.55); return img
def n_froze(t,d):
    img = npc_duo(t,d,'shock',(-1.6,4,10.5),(1.6,3.8,10),frozen=True)[0]; big(img,'II',t,.1,420,220)
    if t < .4: img = glitch(img,1-t*2.5,int(t*30))
    return img
def n_chat(t,d):
    sc = Scene(); town(sc); freeze(sc,len(sc.parts))
    A_(sc,TOMMY,(0,0,1),t,0,.9,'shock',head=(0,-.45))
    img = shoot(sc,C_(t,d,(0,2.0,10),(0,1.8,9),(0,3.6,0),None,50))
    pop(img, chat_img([('ADMIN',(255,80,90),'who said that?')]), t, .3, W/2, 500); return img
def n_reset(t,d):
    sc = Scene(); night(sc)
    z = -t*3.2
    A_(sc,TOMMY,(0,0,z),t,0,1.0,'shock',walk=1.6); rain(sc,t,0)
    img = shoot(sc,cam(t,d,(1.2,4.4,6.5),(1,4.4,6.5-d*3.2),(0,1.8,-1),(0,1.8,-1-d*3.2),50,.02))
    big(img,f'RESET IN 00:{max(0,59-int(t*9)):02d}',t,.1,420,120,(255,90,100)); return img
def n_name(t,d):
    sc = Scene(); night(sc)
    h = A_(sc,TOMMY,(0,0,0),t,0,1.0,'sad')
    k = ease(t/d)
    c = C_(t,d,(.3,3,7.4),(0,2.7,4.4),(0,2.5,0)); img = shoot(sc,c); badge(img,c,h,'NPC #4071',(130,255,150),1.2)
    if t > d*.55: img = glitch(img, clamp((t-d*.55)/(d*.2)), int(t*30))
    return part2(img,t,d)

# =============== 3. SOCK POWER ===============
def cake(sc,x,y,z,lit=True,t=0):
    sc.box((x,y,z), (1.3,.55,.9), (250,150,180), bevel=.2); sc.box((x,y+.32,z), (1.36,.14,.96), (255,244,232), bevel=.06)
    for dx in (-.4,0,.4):
        sc.box((x+dx,y+.58,z), (.08,.36,.08), (110,190,255))
        if lit: sc.box((x+dx,y+.84+math.sin(t*20+dx*9)*.02,z), (.11,.17,.11), (255,190,60), bevel=.05, em=1.0)
def table(sc,z=1.1):
    sc.box((0,1.0,z), (2.4,.18,1.2), (150,104,70), bevel=.05); sc.box((0,.5,z), (.4,1,.4), (120,84,60))
def k_hook(t,d):
    sc = Scene(); town(sc)
    A_(sc,TOMMY,(0,0,0),t,0,.95,'happy'); table(sc); cake(sc,0,1.38,1.1,True,t)
    for i in range(70):
        r = random.Random(i); sc.box((r.uniform(-4,4), (r.uniform(0,8)-t*1.6)%8, r.uniform(-3,2)), (.13,.13,.04), [(255,80,90),(255,210,60),(70,190,255),(120,220,110)][i%4], Ry(t*3+i)@Rx(t*2))
    img = shoot(sc,C_(t,d,(0,4,11),(0,3.3,8.4),(0,2.2,0))); big(img,'13th BIRTHDAY',t,.4,420,120,(255,224,48)); return img
def k_fly(t,d):
    sc = Scene(); town(sc)
    x = lerp(-2.2,1.6,t/d); y = 3.2+1.6*ease(t/d)+math.sin(t*5)*.2
    actor(sc,CHARS['lina'],(x,y,-2),.3,t,mood='happy',armL=(.2,1.55),armR=(.2,1.55))
    for i in range(16):
        sc.box((x-.3*i*.5, y+.9-i*.06, -2.2), (.16*(1-i/16)+.03,)*3, (255,240,180), em=1.0)
    A_(sc,TOMMY,(0,0,1.2),t,.1,.9,'shock',head=(0,-.4))
    return shoot(sc,C_(t,d,(0,2.4,12),(0,2.8,12),(0,3.6,-1),(0,4.4,-1),50))
def flames(sc,a,b,t,n=60):
    for i in range(n):
        k = (t*1.8+i/n)%1; r = random.Random(i)
        p = np.array(a)*(1-k)+np.array(b)*k + np.array((r.uniform(-.5,.5),r.uniform(-.4,.6),r.uniform(-.4,.4)))*k
        sc.box(tuple(p), (.08+.34*k,)*3, (255,int(230-180*k),40), Ry(t*7+i), 0, em=1.0)
def k_fire(t,d):
    sc = Scene(); town(sc, True)
    A_(sc,person(105),(-1.5,0,0),t,.9,1.05,'happy',armR=(1.55,0))
    flames(sc,(-.7,1.9,.3),(2.4,2.4,.6),t); sc.lights.append((.6,2.4,1.5,1.0,.5,.1,7))
    return shoot(sc,C_(t,d,(.4,3.6,10),(.2,3.3,9),(.2,2.2,0)))
def k_blow(t,d):
    sc = Scene(); warm_home(sc)
    A_(sc,TOMMY,(0,0,0),t,0,.95,'flat',head=(0,.25)); table(sc); cake(sc,0,1.38,1.1,t<d*.6,t)
    if t < d*.6: sc.lights.append((0,2.4,1.8,.9,.6,.25,6))
    img = shoot(sc,C_(t,d,(.4,3.2,7.6),(.1,2.9,6),(0,2.0,0)))
    return dim(img,.55) if t > d*.6 else img
def sock(sc,x,y,z,a=0.,col=(250,250,252),k=1.0):
    R = Rz(a); o = np.array((x,y,z))
    sc.box(tuple(o+R@np.array((0,.22,0))*k), (.28*k,.6*k,.24*k), col, R, .08*k)
    sc.box(tuple(o+R@np.array((.14,-.12,0))*k), (.54*k,.26*k,.24*k), col, R, .1*k)
    for h in (.42,.32): sc.box(tuple(o+R@np.array((0,h,.005))*k), (.29*k,.05*k,.25*k), (230,60,70), R)
def k_socks(t,d):
    sc = Scene(); warm_home(sc)
    h = A_(sc,TOMMY,(0,0,0),t,0,.9,'shock')
    for i in range(14):
        r = random.Random(i); a = t*.9+i*(2*PI/14)
        sock(sc, 2.0*math.cos(a), 2.0+math.sin(a*2+i)*.9, 1.1*math.sin(a), math.sin(t*3+i), [(250,250,252),(120,200,255),(255,224,90)][i%3], .8)
    img = shoot(sc,C_(t,d,(0,3.2,9),(0,3.0,8),(0,2.2,0))); big(img,'SOCK SENSE',t,d*.45,400,150,(130,255,150)); return img
def k_just(t,d):
    sc = Scene(); warm_home(sc)
    A_(sc,TOMMY,(0,0,0),t,0,1.0,'flat'); sock(sc,.95,2.0,.5,.15)
    return shoot(sc,C_(t,d,(.2,2.8,5.6),(.1,2.7,4.6),(.2,2.3,0),None,42))
def k_laugh(t,d):
    sc = Scene(); school(sc)
    A_(sc,TOMMY,(0,0,1.4),t,0,.9,'sad',head=(0,.3))
    hs = []
    for i,(x,z) in enumerate(((-2.5,.2),(2.5,0),(-1.3,-2),(1.6,-2.3))):
        hs.append(A_(sc,person(110+i),(x,abs(math.sin(t*9+i))*.18,z),t,math.atan2(-x,1.4-z),1.2,'happy',armR=(1.4,.1) if i<2 else (0,0)))
    c = C_(t,d,(0,4.8,12),(0,4,10),(0,2,0)); img = shoot(sc,c)
    say(img,c,hs[0],'sock boy!',t,.3); say(img,c,(2.5,4.4,0),'HAHA',t,.9); return img
def k_capt(t,d):
    sc = Scene(); town(sc, True)
    A_(sc,CAPT,(0,0,0),t,0,1.4,'sad',head=(0,.3),armL=(.3,.3),armR=(.3,.3))
    sc.box((0,2.0,-.75), (1.9,2.8,.12), (220,40,50), Rx(.12+math.sin(t*4)*.05), .04)
    for i,c_ in enumerate(((255,224,48),)): sc.box((0,2.3,.42), (.55,.55,.06), c_, Rz(PI/4), .03, em=.4)
    img = shoot(sc,C_(t,d,(-.5,2,9),(0,2.4,8),(0,3,0))); big(img,'CAPTAIN MIGHTY',t,.15,380,120,(255,224,48)); return img
def robot(sc,x,z,t,k=1.0):
    m,dk = (150,156,176),(84,88,108); st = abs(math.sin(t*4))*.3
    for s,up in ((-1,st),(1,.3-st)):
        sc.box((x+s*1.6*k,(1.8+up)*k,z), (1.5*k,3.6*k,1.8*k), dk, bevel=.2)
        sc.box((x+s*4.0*k,6.4*k,z), (1.3*k,4.6*k,1.3*k), dk, bevel=.2)
        sc.box((x+s*1.1*k,11.0*k,z+1.7*k), (1.1*k,.6*k,.2), (255,40,50), em=1.0)
    sc.box((x,6.4*k,z), (6*k,5.4*k,3*k), m, bevel=.4); sc.box((x,6.6*k,z+1.55*k), (2*k,2*k,.2), (255,90,60), bevel=.2, em=.8)
    sc.box((x,10.8*k,z), (4*k,3*k,3*k), m, bevel=.5)
def k_robot(t,d):
    sc = Scene(); town(sc, True); robot(sc,0,-30+t*2.4,t,1.25)
    for i,x in ((0,-2),(1,.4),(2,2.4)):
        A_(sc,person(115+i),(x,0,1+t*.9+i*.4),t,0,.85,'shock',walk=1.4,armL=(0,2.3),armR=(0,2.3))
    return shoot(sc,C_(t,d,(0,3,14),(0,3.4,15),(0,6,-18),None,52,.05))
def k_feel(t,d):
    sc = Scene(); town(sc, True)
    A_(sc,TOMMY,(0,0,0),t,0,1.0,'flat',head=(0,.1),armL=(.2,.5),armR=(.2,.5))
    for i in range(24):
        a = t*3+i*(2*PI/24); sc.box((1.3*math.cos(a), 2.6+math.sin(t*4+i)*.15, 1.3*math.sin(a)), (.1,.1,.1), (130,255,190), Ry(a), 0, em=1.0)
    img = shoot(sc,C_(t,d,(.3,3,7),(0,2.8,5),(0,2.5,0),None,42)); return img
def k_left(t,d):
    sc = Scene(); town(sc, True)
    A_(sc,CAPT,(1.1,0,0),t,-.7,1.35,'shock'); A_(sc,TOMMY,(-1.2,0,.3),t,.8,.9,'happy',armR=(1.0,.4))
    c = C_(t,d,(-.4,3.8,11),(-.1,3.5,9.6),(0,2.6,0)); img = shoot(sc,c); say(img,c,(-1.2,3.1,.3),'LEFT SOCK.',t,.3); return img
def k_boot(t,d):
    sc = Scene(); town(sc, True)
    A_(sc,CAPT,(.7,0,-.5),t,-.3,1.35,'happy',armL=(1.2,0))
    sock(sc,-1.0,2.1,.9,.1,(250,250,252),1.6)
    k = clamp((t-d*.4)/.5)
    if k > 0:
        y = 1.9 + 1.3*ease(k)
        for i in range(10):
            a = i*PI/5 + t*2; sc.box((-.8+.34*math.cos(a), y+.34*math.sin(a), 1.2), (.16,.16,.14), (255,215,60), em=.9)
    img = shoot(sc,C_(t,d,(0,3.4,9),(-.2,3.2,7.6),(-.2,2.4,0)))
    big(img,'THE RING!',t,d*.5,420,160,(255,224,48)); return img
def k_statue(t,d):
    sc = Scene(); town(sc)
    sc.box((0,1.0,0), (2.6,2.0,2.0), (190,190,202), bevel=.12); sc.box((0,2.1,0), (2.9,.24,2.3), (214,214,224), bevel=.08)
    gold = dict(TOMMY, id='tom', top=(246,196,50), pants=(214,160,34), skin=(255,214,90), hair=(196,142,28), shoe=(196,142,28))
    actor(sc,gold,(0,2.2,0),0,0,mood='happy',scale=1.1,armR=(0,2.9))
    sock(sc,1.2,6.0,.1,.1,(255,214,90),1.2)
    for i,x in ((0,-2.6),(1,2.5)): A_(sc,person(120+i),(x,0,1.6),t,PI*.85 if x<0 else -PI*.85,.85,armL=(0,2.4),armR=(0,2.4))
    motes(sc,t*.4)
    return shoot(sc,C_(t,d,(0,2.6,11),(0,4.4,15),(0,2.6,0),(0,3.8,0)))

# =============== 4. THE DOOR ===============
def hall(sc, knock=0., eyes=False):
    bedroom(sc); sc.lights.clear()
    sc.amb = (.30,.28,.42); sc.lights.append((-3,3.6,1,.6,.4,.22,9)); sc.lights.append((2.5,4,2,.2,.26,.5,10))
    j = math.sin(knock*60)*.03 if knock else 0
    sc.box((0,2.5,-4.12+j), (2.5,5.0,.14), (120,74,48), bevel=.05)
    for y in (1.4,3.6): sc.box((0,y,-4.02+j), (1.7,1.6,.06), (104,62,40), bevel=.03)
    sc.box((.85,2.4,-3.96+j), (.2,.2,.16), (255,206,90), bevel=.08, em=.5)
    for x in (-1.45,1.45): sc.box((x,2.6,-4.1), (.3,5.3,.2), (60,40,34))
    sc.box((0,5.35,-4.1), (3.2,.3,.2), (60,40,34))
    sc.box((0,.06,-3.9), (2.4,.05,.14), (255,244,200), em=.8)
def k(img, t, at, y=520, x=None):
    if at <= t < at+.6: big(img,'KNOCK',t,at,y,160,(255,255,255),x)
def d_hook(t,d):
    sc = Scene(); night(sc)
    A_(sc,TOMMY,(0,0,0),t,0,1.0,'flat')
    img = shoot(sc,C_(t,d,(0,6,13),(0,3,8),(0,2.4,0))); big(img,'12:01',t,d*.5,420,220,(255,80,90)); return img
def d_knock(t,d):
    sc = Scene(); hall(sc, t if (t%1.0)<.25 else 0)
    A_(sc,TOMMY,(-1.05,0,0),t,PI*.8,.95,'shock')
    img = shoot(sc,C_(t,d,(.8,3.6,9),(.4,3.3,7.6),(-.2,2.4,-3)))
    for at,x,y in ((d*.45,350,420),(d*.65,740,590),(d*.82,540,760)): k(img,t,at,y,x)
    return img
def d_mom(t,d):
    sc = Scene(); hall(sc)
    img = shoot(sc,C_(t,d,(.3,3,6),(0,2.9,4.4),(0,2.8,-4)))
    pop(img, bubble_img("honey, it's mom."), t, .1, W/2, 520); pop(img, bubble_img('I forgot my keys'), t, d*.5, W/2, 710); return img
def d_exact(t,d):
    sc = Scene(); hall(sc)
    A_(sc,TOMMY,(0,0,-.5),t,0,1.0,'shock' if t<d*.6 else 'happy')
    return shoot(sc,C_(t,d,(.3,2.9,5),(.1,2.8,3.8),(0,2.55,-.5),None,42))
def d_reach(t,d):
    sc = Scene(); hall(sc)
    a = ease(t/d)
    A_(sc,TOMMY,(.15,0,lerp(-1.2,-3.0,a)),t,PI,1.0,'flat',armR=(1.5*a,-.15),walk=.4 if t<d*.8 else 0)
    return shoot(sc,C_(t,d,(2.6,3.4,4),(2.2,3.0,1.6),(.3,2.2,-3.2)))
def two(sc,t,mom_mood='flat',eyes=False,hush=False,tight=False,hm='shock'):
    hall(sc)
    A_(sc,TOMMY,(-.55,0,-.3),t,.15,.95,hm)
    m = A_(sc,MOM,(.65,0,-.8),t,-.2,1.25,mom_mood,armL=(1.0,-.45) if tight else (0,0),armR=(2.35,-.5) if hush else (0,0))
    if eyes:
        for x in (.41,.99): sc.box((x, 3.19, -.16), (.22,.12,.05), (255,40,60), Ry(-.2), 0, em=1.3)
    return m
def d_whisper(t,d):
    sc = Scene(); hall(sc)
    A_(sc,TOMMY,(0,0,-.5),t,0 if t>d*.6 else 0,1.0,'shock',head=(1.0*ease((t-d*.6)/.3),0))
    img = shoot(sc,C_(t,d,(.6,3.2,6.6),(.3,3.0,5.6),(0,2.5,-.5),None,42,.004))
    pop(img, bubble_img('psst...'), t, d*.35, 800, 640); return img
def d_here(t,d):
    sc = Scene(); two(sc,t)
    c = C_(t,d,(.2,3.6,9),(0,3.4,7.6),(0,2.6,-.5)); img = shoot(sc,c); say(img,c,(.65,4.2,-.8),"don't. I'm right here.",t,.2); return img
def d_hold(t,d):
    sc = Scene(); two(sc,t,'flat',tight=True)
    img = shoot(sc,C_(t,d,(-1.6,3.6,8),(-.8,3.3,6.8),(0,2.5,-.6),None,44,.015))
    for at,x,y in ((.1,300,420),(.8,780,560),(1.5,500,360)): k(img,t,at,y,x)
    return img
def d_open(t,d):
    sc = Scene(); hall(sc, t)
    img = shoot(sc,C_(t,d,(0,2.9,5),(0,2.8,3.6),(0,2.7,-4),None,44,.04))
    pop(img, bubble_img('OPEN THE DOOR!'), t, .05, W/2, 520); pop(img, bubble_img("THAT'S NOT ME!"), t, d*.45, W/2, 720); return img
def d_shh(t,d):
    sc = Scene(); two(sc,t,'happy',hush=True)
    c = C_(t,d,(.7,3.6,7.4),(.6,3.5,5.8),(.3,3.0,-.6)); img = shoot(sc,c); say(img,c,(.65,4.2,-.8),'shhh...',t,.3); return img
def d_remember(t,d):
    sc = Scene(); hall(sc)
    A_(sc,TOMMY,(0,0,-.5),t,0,1.0,'shock')
    img = shoot(sc,C_(t,d,(0,2.9,5),(0,2.75,3.4),(0,2.6,-.5),None,42,.006)); return img
def d_night(t,d):
    sc = Scene(); warm_home(sc)
    A_(sc,MOM,(0,0,0),t,0,1.2,'happy'); sc.box((.3,2.35,.4), (.3,.2,.04), (255,255,255))
    img = shoot(sc,C_(t,d,(.3,3.2,7),(.1,3.1,6.2),(0,2.5,0)))
    img = post(img); big(img,'NIGHT SHIFT',t,.3,420,140,(130,190,255)); return img
def d_who(t,d):
    sc = Scene(); two(sc,t,'happy',eyes=t>d*.3,tight=True)
    c = C_(t,d,(.3,3.5,8),(.5,3.6,5.2),(.2,2.9,-.6)); img = shoot(sc,c)
    if d*.3 <= t < d*.55: img = glitch(img, .7, int(t*30))
    return part2(img,t,d)

VIDEOS = {
'your_timer_to_best_friend': dict(mood='happy', sad='f_mine', lift='f_timer', lines=[
 ('f_hook','In this world, a timer counts down to the day you meet your best friend.',.2,[('tick',.3),('tick',1.0),('tick',1.7)]),
 ('f_zero','When it hits zero, there they are.',.3,[('ding',.9)]),
 ('f_sis','My sister met hers at a bus stop.',.2,[('pop',.2)]),
 ('f_dad','My dad met his while fighting over the last shawarma.',.3,[('pop',.5)]),
 ('f_mine','But my timer just said, error.',.35,[('glitch',0),('down',.8)]),
 ('f_alone','So I ate lunch alone. Every single day.',.35,[]),
 ('f_rain','Then one rainy night, I heard crying behind a trash can.',.25,[('steps',0)]),
 ('f_dog','It was a tiny puppy, shaking in the cold.',.35,[('heart',.3)]),
 ('f_coat','So I wrapped him in my hoodie, and carried him home.',.3,[]),
 ('f_beep','Suddenly, something went beep.',.3,[('ding',.9),('ding',1.2)]),
 ('f_timer','My timer was never broken.',.35,[('up',.6)]),
 ('f_end',"It just wasn't built for a friend with four legs.",1.5,[('up',.3),('pop',1.6)]),
]),
'i_am_an_npc': dict(mood='dark', sad=None, lift=None, lines=[
 ('n_hook',"I just found out I'm an NPC.",.35,[('sting',.3),('glitch',.9)]),
 ('n_same','Every morning, my neighbor says the same thing.',.3,[('pop',.9)]),
 ('n_again','Every. Single. Morning.',.3,[('boom',0),('boom',.6),('boom',1.2)]),
 ('n_me','Then I noticed, so do I.',.4,[('pop',.2)]),
 ('n_player','Until one day, a player walked up to me.',.25,[('steps',0)]),
 ('n_press','He pressed E.',.4,[('tick',.65)]),
 ('n_lines',"I'm only allowed to say, welcome to our town.",.3,[('whoosh',.1)]),
 ('n_instead','But instead, I said, help me.',.5,[('heart',.4),('pop',1.2)]),
 ('n_froze','The whole game froze.',.4,[('glitch',0),('boom',.1)]),
 ('n_chat','Then a message appeared in the sky.',.6,[('ding',.3)]),
 ('n_reset',"Now they're going to reset me at midnight.",.25,[('steps',0),('tick',.3),('tick',.9),('tick',1.5)]),
 ('n_name','So please, remember me. My name is',1.6,[('heart',.2),('glitch',1.2),('boom',1.7)]),
]),
'the_worst_superpower': dict(mood='happy', sad='k_laugh', lift='k_left', lines=[
 ('k_hook','In this world, you get a superpower when you turn thirteen.',.2,[('up',.2)]),
 ('k_fly','My best friend can fly.',.2,[('whoosh',.1)]),
 ('k_fire','My cousin can shoot fire.',.25,[('boom',.1)]),
 ('k_blow','So I blew out my candles, and waited.',.4,[('whoosh',1.2)]),
 ('k_socks','My power? I know where lost socks are.',.3,[('pop',1.0)]),
 ('k_just','Just socks.',.6,[('down',.3)]),
 ('k_laugh','Everyone laughed at me for a whole year.',.3,[('pop',.3),('pop',.9)]),
 ('k_capt','Then Captain Mighty lost his magic ring.',.3,[('down',.5)]),
 ('k_robot','And a giant robot was coming.',.35,[('boom',0),('boom',.8),('boom',1.6)]),
 ('k_feel','I closed my eyes, and I felt it.',.35,[('up',.6)]),
 ('k_left',"Check your left sock, I told him.",.25,[('pop',.3)]),
 ('k_boot','And there it was.',.6,[('ding',.8),('boom',.9)]),
 ('k_statue','Now I have my own statue. Holding a sock.',1.4,[('up',.2),('pop',1.8)]),
]),
'never_open_the_door': dict(mood='dark', sad=None, lift=None, lines=[
 ('d_hook','My town has one rule. Never open the door after midnight.',.3,[('boom',1.6)]),
 ('d_knock','Last night, someone knocked.',.6,[('boom',.9),('boom',1.3),('boom',1.65)]),
 ('d_mom',"Honey, it's mom. I forgot my keys.",.3,[('pop',.1)]),
 ('d_exact','It sounded exactly like her.',.3,[('heart',.4)]),
 ('d_reach','So I reached for the handle.',.3,[('steps',0)]),
 ('d_whisper','Then I heard a whisper behind me.',.35,[('sting',1.0)]),
 ('d_here',"Don't. I'm right here.",.45,[('heart',.4)]),
 ('d_hold','She held me tight, while the knocking got louder.',.3,[('boom',.1),('boom',.8),('boom',1.5)]),
 ('d_open',"Open the door! That's not me!",.3,[('sting',0),('boom',.6),('boom',1.1)]),
 ('d_shh','The mom next to me just smiled.',.45,[('heart',.5)]),
 ('d_remember','And that is when I remembered.',.5,[('heart',.2),('heart',1.0)]),
 ('d_night','My mom works nights. She is never home at midnight.',.45,[('boom',.3)]),
 ('d_who','So who is holding me?',2.2,[('sting',.7),('glitch',.8),('boom',2.2)]),
]),
}

# hand the new shots to the render pipeline
shorts.VIDEOS = VIDEOS
shorts.__dict__.update({n: f for n, f in globals().items() if callable(f) and n[:2] in ('f_','n_','k_','d_')})

if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'voice': shorts.voice_all(); sys.exit()
    plans = pickle.load(open('seg/plans.pkl','rb'))
    for name in (sys.argv[2:] or list(VIDEOS)):
        plan = plans[name]
        if mode == 'still':
            tiles = [cv2.resize(shorts.frame(plan,i,plan[i][1]*.7), (270,480), interpolation=cv2.INTER_AREA) for i in range(len(plan))]
            while len(tiles)%7: tiles.append(np.zeros_like(tiles[0]))
            cv2.imwrite(f'seg/{name}.jpg', np.vstack([np.hstack(tiles[k_:k_+7]) for k_ in range(0,len(tiles),7)])[...,::-1])
        else:
            with mp.Pool(2) as pool:
                for o in pool.imap_unordered(shorts.shot, [(name,plan,i) for i in range(len(plan))]): pass
            shorts.mix(name, plan); print('done', name, flush=True)
