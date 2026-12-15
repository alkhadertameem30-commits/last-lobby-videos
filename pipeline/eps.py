from engine import *

PI = math.pi
NAMES = [('Lina',(250,196,44)), ('Omar',(52,170,104)), ('Ziad_7',(92,132,196)), ('Sami (you)',(226,58,66))]
ZC = (80,230,250)

def cam(t, d, p0, p1, t0, t1, fov=40, shake=.0):
    k = ease(t/d)
    p = np.array(lerp(p0,p1,k)); g = np.array(lerp(t0,t1,k))
    p += np.array((math.sin(t*1.7)*.02 + math.sin(t*31)*shake, math.sin(t*2.3)*.015 + math.sin(t*37)*shake, 0))
    return Cam(p, g, fov)

def pop(img, ov, t, t0, cx, cy, dur=.22):
    if t < t0: return
    x = clamp((t-t0)/dur)
    s = 1 + .28*math.sin(x*PI) - .4*(1-x)**2
    blit(img, ov, cx, cy, round(s,3) if x < 1 else 1., clamp(x*2.5))

def say(img, c, head, text, t, t0):
    x, y = c.project(head)
    ov = bubble_img(text)
    x = clamp(x, ov.shape[1]/2+30, W-ov.shape[1]/2-30); y = clamp(y-90, 330, 1150)
    pop(img, ov, t, t0, x, y)

# ============ EPISODE 1 ============
def e1_hook(t, d):
    sc = Scene(); lobby(sc, True)
    actor(sc,'sami',(.35,0,1.0), -.05, t, mood='sad')
    z = -5.5 + ease(t/d)*1.2
    actor(sc,'zed',(-1.25,0,z), .1, t, mood='flat', glow=.4)
    sc.lights.append((2.5,3.5,4, .55,.55,.7, 9)); sc.lights.append((-1.2,3,z+1.4, .1,.6,.7, 4))
    c = cam(t,d,(0,3.1,12.5),(0,2.9,9.6),(0,2.3,0),(0,2.2,0),38)
    return render(sc,c)

def e1_join(t, d):
    sc = Scene(); lobby(sc)
    k = clamp(t/2.0); x = lerp(-4.6,-1.45,k)
    actor(sc,'sami',(x,0,1.0), 1.1 if k<1 else .55, t, walk=1 if k<1 else 0,
          armR=(0, 2.5+math.sin(t*11)*.3) if k>=1 else (0,0))
    actor(sc,'lina',(.35,0,-.2), -.25, t); actor(sc,'omar',(1.75,0,.4), -.55, t)
    c = cam(t,d,(-.8,3.7,14.5),(0,3.4,13),(-.4,1.9,0),(0,2,0),40)
    return render(sc,c)

def e1_lina(t, d):
    sc = Scene(); lobby(sc)
    h = actor(sc,'lina',(0,0,0), -.15, t, mood='confused', head=(0,.0 + .06*math.sin(t*2)), armR=(.3,.25))
    actor(sc,'sami',(-2.6,0,1.4), 1.0, t)
    c = cam(t,d,(1.2,3.1,7.2),(.8,3.0,5.9),(0,2.5,0),(0,2.55,0),40)
    img = render(sc,c); say(img,c,h,'um... who are you?',t,.45); return img

def e1_sami(t, d):
    sc = Scene(); lobby(sc)
    j = .05*math.sin(t*14)
    h = actor(sc,'sami',(0,0,0), .12, t, mood='shock', armL=(.3,1.0+j), armR=(.3,1.0-j))
    c = cam(t,d,(-.6,2.9,6.4),(-.4,2.8,5.4),(0,2.5,0),(0,2.55,0),42, .004)
    img = render(sc,c); say(img,c,h,"Lina, it's ME!",t,.25); return img

def e1_omar(t, d):
    sc = Scene(); lobby(sc)
    s = ease((t-.3)/.3)
    h = actor(sc,'omar',(0,0,0), -.2, t, mood='flat', armL=(.5*s,.75*s), armR=(.5*s,.75*s), head=(0,0))
    actor(sc,'lina',(1.9,0,-1.6), -.6, t, mood='confused')
    c = cam(t,d,(-1.4,3.1,7.6),(-.9,3.0,6.6),(0,2.4,0),(0,2.45,0),40)
    img = render(sc,c); say(img,c,h,'never seen you lol',t,.4); return img

def e1_list(t, d):
    sc = Scene(); lobby(sc)
    actor(sc,'sami',(0,0,0), 0, t, mood='shock' if t>2 else 'sad')
    c = cam(t,d,(0,3,11),(0,3,10),(0,2.6,0),(0,2.6,0),40)
    img = cv2.GaussianBlur(render(sc,c), (0,0), 7)
    img = cv2.convertScaleAbs(img, alpha=.6)
    g = clamp((t-1.3)/1.0); gone = t > 2.45
    ov = players_img(NAMES, 0 if gone or g<=0 else round(g,2)+ (int(t*30)%5)*.001, gone)
    pop(img, ov, t, .05, W/2, 760)
    if 2.3 < t < 2.75: img = glitch(img, 1-abs(t-2.5)*4, int(t*30))
    return img

def e1_msg(t, d):
    sc = Scene(); lobby(sc, True)
    actor(sc,'sami',(0,0,0), .15, t, mood='sad' if t<1.4 else 'shock', head=(0,.25 if t<1.4 else 0))
    sc.lights.append((1.5,3,3.5, .5,.55,.75, 7))
    c = cam(t,d,(-2,3.6,11),(-.8,3.2,8.8),(0,2.6,0),(0,2.8,0),40)
    img = render(sc,c)
    if t > 1.1:
        pop(img, chat_img([('Zed', ZC, 'i remember you.')]), t, 1.1, W/2, 520)
    return img

def e1_card(t, d):
    sc = Scene(); lobby(sc, True)
    actor(sc,'zed',(0,0,-3), 0, t, mood='flat')
    c = cam(t,d,(0,3,9),(0,3,7.5),(0,2.4,-3),(0,2.4,-3),40)
    img = cv2.convertScaleAbs(cv2.GaussianBlur(render(sc,c),(0,0),9), alpha=.55)
    pop(img, card_img(), t, .1, W/2, 760, .28)
    if t < .25: img = glitch(img, 1-t*4, int(t*30))
    return img

def e1_behind(t, d):
    sc = Scene(); lobby(sc, True)
    turn = ease((t-3.0)/.55)
    actor(sc,'sami',(.55,0,1.2), -.1 + turn*2.6, t, mood='shock', head=(turn*.5,0))
    appear = t > .7
    if appear:
        actor(sc,'zed',(-.75,0,-.7), .1, t, mood='flat', glow=.6)
        sc.lights.append((-.75,3.2,.7, .12,.6,.75, 4.5))
    sc.lights.append((2,3.5,4.5, .5,.5,.68, 9))
    c = cam(t,d,(0,3.1,10.2),(0,3.0,7.6),(0,2.5,0),(0,2.55,0),40, .006 if .7<t<1.2 else 0)
    img = render(sc,c)
    if .7 <= t < 1.05: img = glitch(img, 1-(t-.7)*2.8, int(t*30))
    if t > 1.3: say(img,c,(-.75,3.45,-.7),"don't turn around.",t,1.3)
    if t > 3.6:
        img = cv2.convertScaleAbs(img, alpha=max(.12, 1-(t-3.6)*3))
        pop(img, big_img('PART 2?'), t, 3.75, W/2, 880, .3)
    return img

# ============ EPISODE 2 ============
def e2_zed(t, d):
    sc = Scene(); lobby(sc, True)
    actor(sc,'zed',(0,0,0), -.08, t, mood='flat', glow=.5, head=(0,.06))
    sc.lights.append((2,3.2,3, .4,.45,.75, 7))
    c = cam(t,d,(.6,2.9,6.6),(.2,2.75,4.9),(0,2.55,0),(0,2.6,0),42)
    return render(sc,c)

def e2_talk(t, d):
    sc = Scene(); lobby(sc, True)
    actor(sc,'zed',(-1.25,0,0), .7, t, mood='flat', armR=(.6,.25))
    actor(sc,'sami',(1.25,0,0), -.7, t, mood='shock')
    sc.lights.append((0,3.5,4, .55,.55,.75, 9))
    c = cam(t,d,(-2.2,3.2,11.5),(-1,3.0,10),(0,2.2,0),(0,2.2,0),38)
    img = render(sc,c); say(img,c,(-1.25,3.4,0),'it happened to me too',t,.5); return img

def e2_walk(t, d):
    sc = Scene(); corridor(sc,t)
    z = 3.5 - t*1.7
    actor(sc,'zed',(-1.0,0,z-.9), PI, t, walk=1, mood='flat')
    actor(sc,'sami',(.95,0,z), PI, t, walk=1, mood='sad')
    c = cam(t,d,(0,3.9,z+9.5),(0,3.5,z+8.3),(0,2.4,-8),(0,2.4,-8),44)
    return render(sc,c)

def board_shot(t, d, names, who, mood='sad', new=None, red=1.):
    sc = Scene(); corridor(sc,t,red=red)
    actor(sc,who,(0,0,-6), 0, t, mood=mood)
    c = cam(t,d,(0,3,3),(0,3,2),(0,2.6,-6),(0,2.6,-6),40)
    return cv2.convertScaleAbs(cv2.GaussianBlur(render(sc,c),(0,0),7), alpha=.75)

def e2_board(t, d):
    img = board_shot(t,d,None,'zed','flat')
    names = ['Nour_x', 'KarimPlayz', 'BlueFox', 'Zed']
    pop(img, board_img(names[:min(4, int(t/.45)+1)]), t, 0, W/2, 800)
    return img

def e2_fade(t, d):
    sc = Scene(); corridor(sc,t)
    a = 1 - .7*ease((t-.3)/2.0)
    actor(sc,'sami',(0,0,-3), .1, t, mood='shock', armL=(1.3,.3), armR=(1.3,.3), head=(0,.35), alpha=a)
    pixels(sc,(0,0,-3), t, ease(t/1.2), (255,96,110))
    sc.lights.append((1.5,3.5,1, .6,.5,.75, 8))
    c = cam(t,d,(1.6,3.3,5.2),(.9,3.1,3.8),(0,2.2,-3),(0,2.3,-3),42)
    img = render(sc,c)
    if int(t*7) % 9 == 0: img = glitch(img,.55,int(t*30))
    return img

def e2_ask(t, d):
    sc = Scene(); corridor(sc,t)
    actor(sc,'sami',(.8,0,-3), -.55, t, mood='sad')
    actor(sc,'zed',(-1.2,0,-4), .55, t, mood='flat', head=(0,.2))
    sc.lights.append((0,3.6,1, .55,.5,.75, 8))
    c = cam(t,d,(0,3.2,6.6),(0,3.1,5.4),(0,2.4,-3.5),(0,2.4,-3.5),42)
    img = render(sc,c); say(img,c,(.8,3.4,-3),"who's next?",t,.25); return img

def e2_pick(t, d):
    img = board_shot(t,d,None,'zed','flat')
    r = random.Random(int(t*14))
    new = ''.join(r.choice('ABEKMNRSTXZ#?') for _ in range(4)) if t < 1.5 else 'LINA'
    img2 = img
    pop(img2, board_img(['Nour_x','KarimPlayz','BlueFox','Zed'], new=new), t, 0, W/2, 800)
    if 1.5 <= t < 1.85: img2 = glitch(img2, 1-(t-1.5)*2.8, int(t*30))
    return img2

def e2_timer(t, d):
    sc = Scene(); corridor(sc,t,red=1.4+.6*math.sin(t*7))
    actor(sc,'sami',(0,0,-5), 0, t, mood='shock', armL=(0,.5), armR=(0,.5))
    sc.lights.append((1.5,3.5,0, .4,.3,.5, 9))
    c = cam(t,d,(0,3,7),(0,2.9,3.2),(0,2.8,-7),(0,2.6,-7),42, .006)
    img = render(sc,c)
    if t < 2.6:
        pop(img, big_img(f'00:{60-int(t):02d}', 250), t, .05, W/2, 520)
    else:
        img = cv2.convertScaleAbs(img, alpha=max(.12, 1-(t-2.6)*3))
        pop(img, big_img('PART 3?'), t, 2.75, W/2, 880, .3)
    return img

# ============ EPISODE 3 ============
def e3_fade(t, d):
    sc = Scene(); lobby(sc, True)
    a = .85 - .6*ease(t/d)
    h = actor(sc,'lina',(0,0,0), -.1, t, mood='shock', armL=(1.2,.4), armR=(1.2,.4), head=(0,.3), alpha=a)
    pixels(sc,(0,0,0), t, 1, (255,214,80))
    sc.lights.append((2,3.5,3.5, .6,.55,.75, 8))
    c = cam(t,d,(1.4,3.1,8.2),(.6,3.0,6.4),(0,2.3,0),(0,2.45,0),40)
    img = render(sc,c); say(img,c,h,"what's happening?!",t,.5); return img

def e3_omar(t, d):
    sc = Scene(); lobby(sc, True)
    actor(sc,'omar',(-1.2,0,0), .55, t, mood='confused', armR=(.4,.7))
    actor(sc,'sami',(1.2,0,.2), -.65, t, mood='shock')
    sc.lights.append((0,3.5,4, .65,.6,.75, 9))
    c = cam(t,d,(1.6,3.2,10.8),(.8,3.0,9.6),(0,2.2,0),(0,2.2,0),38)
    img = render(sc,c); say(img,c,(-1.2,3.4,0),"who's Lina?",t,.35); return img

def e3_rule(t, d):
    sc = Scene(); corridor(sc,t)
    actor(sc,'zed',(0,0,-4), -.05, t, mood='flat', glow=.5, armR=(.9,.3))
    sc.lights.append((1.6,3.4,-.5, .5,.55,.8, 7))
    c = cam(t,d,(-.8,3.0,3.4),(-.3,2.9,2.0),(0,2.55,-4),(0,2.6,-4),42)
    img = render(sc,c); say(img,c,(0,3.45,-4),'one name in, one out',t,.35); return img

def e3_door(t, d):
    sc = Scene(); corridor(sc,t, door_open=ease((t-1.6)/1.4)*.5)
    actor(sc,'sami',(0,0,-7), PI, t, mood='sad', head=(0,.2))
    c = cam(t,d,(0,4.2,5.5),(0,3.2,1.2),(0,2.8,-12),(0,2.6,-12),44)
    return render(sc,c)

def e3_enter(t, d):
    sc = Scene(); corridor(sc,t, door_open=.5+.5*ease(t/1.0))
    look = ease((t-.2)/.4) - ease((t-1.3)/.4)
    z = -7 - max(0,t-1.7)*3.2
    actor(sc,'sami',(0,0,z), PI - look*.0, t, walk=1 if t>1.7 else 0, head=(look*1.9,0), mood='happy',
          alpha=1-clamp((t-2.9)/.6))
    c = cam(t,d,(1.2,3.4,1.0),(0,2.9,-2.5),(0,2.5,-12),(0,2.4,-13),44)
    img = render(sc,c)
    w = clamp((t-d+.7)/.7)
    if w > 0: img = cv2.addWeighted(img, 1-w, np.full_like(img,255), w, 0)
    return img

def e3_wake(t, d):
    sc = Scene(); lobby(sc)
    k = ease(t/1.2)
    actor(sc,'lina',(0,0,0), -.1, t, mood='flat' if t<1.2 else 'happy', head=(math.sin(t*3)*.4*(1-k),0),
          armL=(.2,.3*(1-k)), armR=(.2,.3*(1-k)))
    actor(sc,'omar',(-2.3,0,-1.2), .5, t)
    c = cam(t,d,(1,3.4,10.5),(.5,3.1,8.4),(0,2.2,0),(0,2.3,0),40)
    img = render(sc,c)
    w = 1-clamp(t/.6)
    if w > 0: img = cv2.addWeighted(img, 1-w, np.full_like(img,255), w, 0)
    return img

def e3_cry(t, d):
    sc = Scene(); lobby(sc)
    h = actor(sc,'lina',(0,0,0), .12, t, mood='sad', head=(0,.12), armR=(1.0,.15))
    for i,x in enumerate((-.23,.23)):
        ph = (t*.8 + i*.5) % 1
        sc.box((x,2.0+.52-ph*.5,.56), (.08,.13,.04), (110,200,255), bevel=.03, em=.8)
    c = cam(t,d,(-.5,2.9,6.2),(-.3,2.85,5.2),(0,2.5,0),(0,2.55,0),42)
    img = render(sc,c); say(img,c,h,'why am I crying?',t,.35); return img

def e3_chat(t, d):
    sc = Scene(); lobby(sc, True)
    actor(sc,'lina',(0,0,0), 0, t, mood='sad', head=(0,.25))
    sc.lights.append((1.5,3,3, .6,.65,.85, 7))
    c = cam(t,d,(1.5,3.4,10),(.6,3.1,8.2),(0,2.7,0),(0,2.8,0),40)
    img = render(sc,c)
    msgs = [('Lina',(250,196,44),"i don't know you..."), ('Lina',(250,196,44),'but your name was in my notes'),
            ('Lina',(250,196,44),'Sami. i remember you.')]
    n = 1 + (t > 1.2) + (t > 2.7)
    pop(img, chat_img(msgs[:n]), t, .15, W/2, 560)
    return img

def e3_end(t, d):
    sc = Scene(); corridor(sc,t, red=1.3+.5*math.sin(t*6))
    c = cam(t,d,(0,3,3),(0,3,0),(0,3,-12),(0,3,-12),44, .004)
    img = cv2.convertScaleAbs(render(sc,c), alpha=.8)
    if t < 2.8:
        r = random.Random(int(t*14))
        new = ''.join(r.choice('ABEKMNRSTXZ#?') for _ in range(4)) if t < .9 else 'LINA'
        pop(img, board_img(['KarimPlayz','BlueFox','Zed','Sami'], new=new), t, 0, W/2, 800)
        if .9 <= t < 1.25: img = glitch(img, 1-(t-.9)*2.8, int(t*30))
    else:
        img = cv2.convertScaleAbs(img, alpha=max(.12, 1-(t-2.8)*3))
        pop(img, big_img('SEASON 2?'), t, 2.95, W/2, 880, .3)
    return img

# shot = (function, seconds, [(start, caption)], [(time, sfx)])
EPISODES = {
1: dict(title='PART 1', music=[('dark',0),('light',3.2),('dark',15.4)], shots=[
 (e1_hook, 3.4, [(0,'Everyone *FORGOT* me.'),(1.6,'Except one *BANNED* player.')], [(0,'boom')]),
 (e1_join, 3.0, [(0,'I joined our server like every night.')], [(0,'whoosh'),(.2,'steps')]),
 (e1_lina, 2.9, [(0,'But my best friend looked at me *weird.*')], [(.45,'pop')]),
 (e1_sami, 2.7, [(0,"We've played together for *2 YEARS.*")], [(.25,'pop')]),
 (e1_omar, 2.6, [(0,"Omar didn't know me either.")], [(.4,'pop')]),
 (e1_list, 4.2, [(0,'So I checked the player list...'),(2.5,'My name was *GONE.*')], [(0,'whoosh'),(1.3,'glitch'),(2.45,'boom')]),
 (e1_msg, 3.4, [(0,'Then I got *ONE* message.')], [(1.1,'ding'),(1.6,'heart')]),
 (e1_card, 3.3, [(0,'From Zed. Banned *3 YEARS* ago.')], [(.1,'glitch'),(.3,'boom')]),
 (e1_behind, 5.0, [(0,'And then I heard him *BEHIND* me.')], [(0,'heart'),(.7,'sting'),(1.3,'pop'),(3.0,'whoosh'),(3.75,'boom')]),
]),
2: dict(title='PART 2', music=[('dark',0)], shots=[
 (e2_zed, 3.6, [(0,"They didn't forget you."),(1.8,"You're being *DELETED.*")], [(0,'sting'),(1.8,'boom')]),
 (e2_talk, 3.2, [(0,'Zed said it *started* the same way.')], [(.5,'pop')]),
 (e2_walk, 4.0, [(0,'Every night, the server picks *ONE* player.')], [(0,'whoosh'),(.1,'steps'),(1.9,'steps')]),
 (e2_board, 3.2, [(0,'First, your friends *forget* you.')], [(0,'boom'),(.45,'tick'),(.9,'tick'),(1.35,'tick')]),
 (e2_fade, 3.4, [(0,'Then you *DISAPPEAR.*')], [(.2,'glitch'),(1.3,'glitch'),(1.6,'heart')]),
 (e2_ask, 2.6, [(0,'I asked who was next.')], [(.25,'pop')]),
 (e2_pick, 3.4, [(1.5,"It's *LINA.*")], [(0,'tick'),(.3,'tick'),(.6,'tick'),(.9,'tick'),(1.2,'tick'),(1.5,'boom')]),
 (e2_timer, 4.2, [(0,'And she only had *60 SECONDS.*')], [(0,'sting'),(.5,'heart'),(1.0,'tick'),(1.5,'heart'),(2.0,'tick'),(2.75,'boom')]),
]),
3: dict(title='PART 3', music=[('dark',0),('light',17.4),('dark',27.8)], shots=[
 (e3_fade, 3.4, [(0,'Lina was already *disappearing.*')], [(0,'boom'),(.5,'pop'),(1.0,'glitch')]),
 (e3_omar, 2.8, [(0,'Omar had already forgotten her.')], [(.35,'pop')]),
 (e3_rule, 3.2, [(0,'Zed told me the only *rule.*')], [(0,'whoosh'),(.35,'pop')]),
 (e3_door, 3.6, [(0,'To save her, someone has to take her *place.*')], [(0,'heart'),(1.0,'heart'),(1.6,'whoosh'),(2.2,'heart')]),
 (e3_enter, 4.2, [(0,'So I typed *MY* name.')], [(1.7,'steps'),(3.0,'sting')]),
 (e3_wake, 3.0, [(.3,'Lina woke up *fine.*')], [(0,'ding')]),
 (e3_cry, 3.0, [(0,"She didn't remember me.")], [(.35,'pop')]),
 (e3_chat, 4.6, [(.3,'Until she sent this...')], [(.15,'ding'),(1.2,'ding'),(2.7,'ding'),(2.8,'heart')]),
 (e3_end, 4.6, [(0,'Now the server wants *HER* again.')], [(0,'sting'),(.3,'tick'),(.6,'tick'),(.9,'boom'),(2.95,'boom')]),
]),
}
