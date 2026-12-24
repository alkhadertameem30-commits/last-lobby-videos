import re
s=open('film2.py').read()
def fn(name,new):
    global s
    m=re.search(r'^def '+name+r'\(.*?(?=^(def |SHOTS|CR =|W =|AX,))',s,re.S|re.M); assert m,name; s=s[:m.start()]+new.strip('\n')+'\n'+s[m.end():]
def R(a,b,n=1):
    global s
    assert a in s,a[:90]; s=s.replace(a,b) if n==0 else s.replace(a,b,n)
# benches out of the walk-past shots
R("for a in (-60, 60, 130, -130)","for a in (100, 140, -140)")
R("c*11.3+tn*(-.9+1.7*k)","c*11.6+tn*(-1.75+3.5*k)")
fn('s_well','''
def s_well(t, T):
    town(S); f = wellsit(t); u = seg(t, .5, 2.6, lambda x: clamp(x)); f.sit(t, head=(.05+.1*u, -.75*seg(t, .9, 1.5), 0), ls=(.35, .06), rs=(.35, .06), le=.5, re=.5); f.face('open', 'smile' if t < 1.3 else 'o', -.05); d = D(); x, y = lerp((4.4, -3.6), (1.0, -1.7), u); d.at(x, y, -(pi/2-.55))
    (d.walk(t, 1.9, open_=.1) if u < 1 else d.stand(t, open_=.1)); dogm(); S.cam_(t/T, (1.3, -7.9, 1.8), (.55, -.6, 1.3), (.9, -6.9, 1.7), (.45, -.6, 1.3), lens=35)
''')
fn('s_door','''
def s_door(t, T):
    o = seg(t, .25, .8, eout); porch(t, o); a = P('albert', True); st_ = seg(t, .6, 1.3); a.at(HX, lerp(.25, -.55, st_), 0, .14).idle(t, amp=.6, head=(.12, 0, .04)); a.face('open', 'smile', -.05, .02)
    f = P('finn'); f.at(HX+1.0, -3.2, pi-.25).idle(t, amp=.3, rs=(.5, .1), re=1.1); d = D(); d.at(HX-1.0, -2.8, pi+.3).stand(t, wag=1.4)
    if t < 1.55: S.cam_(t/1.55, H((.1, -7.6, 1.9)), H((0, 0, 1.65)), H((.05, -7.0, 1.85)), H((0, 0, 1.65)), lens=36)
    else: f.at(HX+1.9, -3.4, pi-.2); d.at(HX-2.0, -3.0, pi+.2); k = (t-1.55)/(T-1.55); a.pose(lk=.0, ll=.22+.12*math.sin(t*6), head=(.35, 0, 0)); S.cam_(k, H((.5, -4.3, 1.5)), H((.05, -.5, 1.55)), H((.3, -3.0, .6)), H((.05, -.6, .42)), lens=36, e=ease)
''')
fn('s_found','''
def s_found(t, T):
    porch(t); a = P('albert', True); j = seg(t, 0, .35); a.at(HX, -.5, .05, .14).idle(t, amp=.8, ls=(1.5*j+.2*math.sin(t*7), .45), rs=(1.5*j+.2*math.sin(t*7+1), .45), le=.7, re=.7, head=(-.05, .12*math.sin(t*3), .05)); a.talk(t, S.spk(27.6, 30.6), 'grin', 'happy' if t < 1.3 or t > 2.6 else 'open', -.12, .05); d = D(); d.at(HX-1.15, -1.9, .6).stand(t, wag=1.5, open_=.2); S.cam_(t/T, H((.45, -5.6, 2.1)), H((-.1, -.5, 1.85)), H((.25, -4.9, 2.1)), H((-.1, -.5, 1.95)), lens=39)
''')
fn('s_comein','''
def s_comein(t, T):
    porch(t); a = P('albert', True); w = .35*math.sin(t*9); a.at(HX+.25, -.5, .3, .14).idle(t, amp=.8, rs=(1.3, .5), re=1.1+w, ls=(.2, .1), le=.3, head=(0, .2, .08)); a.talk(t, S.spk(30.9, 33.1), 'smile', 'open' if t < 1.4 else 'happy', -.1, .04); f = P('finn'); f.at(HX+1.45, -2.4, pi-.5).idle(t, amp=.4, rs=(.5, .1), re=1.1, head=(-.1, 0, 0)); d = D(); u = seg(t, .3, 2.2, clamp); d.at(HX-.75+.1*u, lerp(-3.0, 1.0, u), pi, .1*u).walk(t, 2.0, wag=1.4); S.cam_(t/T, H((-.5, -6.6, 1.9)), H((.25, -.5, 1.65)), H((-.3, -5.9, 1.9)), H((.25, -.5, 1.7)), lens=37)
''')
R("ls=(2.0+.35*q, .55), rs=(2.0-.35*q, .55), le=.35, re=.35); a.talk","ls=(1.15-.25*q, .08), rs=(2.0-.35*q, .6), le=1.0, re=.35); a.talk")
# close dog in montage
R("S.cam_((t-.95)/.85, (-.3, -7.7, 1.2), (0, -5.3, 1.17), (-.2, -7.3, 1.2), (0, -5.3, 1.17), lens=50)","S.cam_((t-.95)/.85, (-.3, -8.3, 1.2), (.05, -5.3, 1.15), (-.2, -7.9, 1.2), (.05, -5.3, 1.15), lens=44)")
R("S.cam_(t/T, W((2.35, 2.55, 1.75)), W((.95, .75, 1.15)), W((2.2, 2.35, 1.7)), W((.9, .8, 1.15)), lens=33)","S.cam_(t/T, W((2.75, 2.85, 1.85)), W((.95, .55, 1.3)), W((2.55, 2.7, 1.8)), W((.9, .6, 1.3)), lens=29)")
fn('s_goon','''
def s_goon(t, T):
    inkit(S, 1.1); S.O('ch1', W((-.9, 1.5, 0)), (0, 0, .4)); a = P('albert', True); q = t*4; a.at(KX-.45, .1, 0); a.root.rotation_euler = (0, 0, .75); a.pose(ll=1.45, rl=.1, lk=1.55, rk=1.45, hip=-.48, lean=.12, rs=(.3, .1), re=.6, ls=(1.2+.06*math.sin(q), -.05), le=.3+.1*math.sin(q), head=(.12, -.1, .06)); a.talk(t, S.spk(58.7, 60.9), 'smile', 'open' if t < 1.7 else 'happy', .12, .03)
    d = D(); u = seg(t, 2.5, 3.3, ein); d.at(KX+.95+.5*u, -.35-2.2*u, -1.0+1.0*seg(t, 2.25, 2.6)); (d.sit(t, head=(-.15, -.1, .1), wag=1.6, open_=.1) if t < 2.35 else d.walk(t, 2.4, wag=1.5, open_=.1)); dogm(); S.cam_(t/T, W((.1, -3.95, 1.6)), W((.25, .0, 1.25)), W((.15, -3.5, 1.55)), W((.25, .0, 1.27)), lens=35)
''')
fn('s_again','''
def s_again(t, T):
    o = seg(t, .5, .95, eout); porch(t, o); a = P('albert', True); a.at(HX-.1, lerp(.25, -.5, seg(t, .75, 1.3)), .15, .14).idle(t, amp=.6, head=(.15, 0, .04)); a.face('open', 'smile', -.08, .03); f = P('finn'); kn = .25*math.sin(t*26)*(t < .5); f.at(HX+1.05, -2.2, pi-.75).idle(t, amp=.3, rs=(lerp(1.7, 1.05, seg(t, .5, .9))+kn, .05), re=lerp(.8, .45, seg(t, .5, .9)), head=(-.12, .35, 0)); f.talk(t, S.spk(66.85, 68.2), 'smile', 'open')
    if t > .6: S.hold('shoe', f, 'r', (0, -.12, .08), (0, 0, pi-.7))
    d = D(); d.at(HX-1.2, -2.2, pi+.45).sit(t, wag=1.6); S.cam_(t/T, H((-1.0, -7.0, 1.9)), H((.1, -.8, 1.5)), H((-.7, -6.3, 1.85)), H((.1, -.8, 1.55)), lens=37)
''')
fn('s_smiled','''
def s_smiled(t, T):
    porch(t); a = P('albert', True); a.at(HX, -.5, .05, .14).idle(t, amp=.5, ls=(1.0, -.12), rs=(1.0, -.12), le=.62, re=.62, head=(.04, .08*math.sin(t*2), .09)); a.talk(t, S.spk(70.2, 71.5), 'grin', 'happy' if t < 1.6 or t > 3.1 else 'open', -.05, .05); bpy.context.view_layer.update(); p = (a.J['l'][4].matrix_world.translation+a.J['r'][4].matrix_world.translation)/2; S.O('shoe', (p.x, p.y-.12, p.z-.02), (.1, 0, .5+.05*math.sin(t*3)), 1.); S.cam_(t/T, H((.4, -4.9, 2.1)), H((0, -.5, 1.85)), H((.15, -4.1, 2.15)), H((0, -.5, 1.9)), lens=40)
''')
fn('s_down','''
def s_down(t, T):
    onhill(S, .2, (1, .86, .66), 'morn'); d = D(); y = lerp(-8, -16.2, t/T); d.at(HX+px(y), y, 0, hz(y)).walk(t, 2.1, run=True, wag=1.3, open_=.12); d.root.rotation_euler = (.28*clamp((-7-y)/4), 0, 0); dogm(); S.O('door', H((-.66, -.02, .12))); k = clamp(t/T); S.cam_(k, H((1.2, -21.5, -2.9)), H((px(-10), -10, -.2)), H((1.0, -21.8, -3.2)), H((px(-16), -16, -3.2)), lens=34, shake=.03, e=lambda x: x)
''')
fn('s_feet','''
def s_feet(t, T):
    town(S, .28, True); names = ['lily', 'max', 'baker', 'finn', 'teacher', 'post', 'twin1']; k0 = lambda i: .3+i*.19
    for i, m in enumerate(names):
        x = (i-3)*1.02; tt = t-k0(i); a = P(m, tt > .22); up = math.sin(clamp(tt/.55)*pi) if tt > 0 else 0; a.at(x, -3, 0).pose(ll=.95*up, lk=1.1*up, ls=(.6*up, .05), rs=(.05, .05), le=.6*up, head=(.3, 0, 0)); a.face('down', 'smile')
        if tt > .22: q = clamp((tt-.22)/.3); S.O(f's{i}', (x+.2+.05*q, -3.55-.75*q, .55*(1-q*q)), (0, 0, .5*(i % 3-1)+2*(1-q)), .8)
    S.cam_(t/T, (-1.9, -8.0, 1.25), (-1.5, -3.2, .62), (1.7, -8.0, 1.25), (1.3, -3.2, .62), lens=36)
''')
fn('house_open',"def house_open(t, o=1.): porch(t, o); S.sc.view_settings.exposure = .25; S.fill.data.energy = 1.1\n")
fn('s_opens','''
def s_opens(t, T):
    o = seg(t, .15, .6, eout); house_open(t, o); a = P('albert', True); a.at(HX, lerp(.25, -.55, seg(t, .4, 1.1)), 0, .14).idle(t, amp=.5, head=(.1+.08*seg(t, 1.3, 1.7), 0, .03)); a.face('open' if t < 1.2 else 'wide', 'smile' if t < 1.2 else 'o', -.05, .05); f = P('finn', True); f.at(HX+1.15, -3.0, pi-.3).idle(t, amp=.4, head=(-.15, 0, 0)); d = D(); d.at(HX-1.2, -2.8, pi+.3).sit(t, wag=1.6); S.cam_(t/T, H((.15, -7.4, 2.0)), H((0, -.4, 1.72)), H((.05, -5.4, 2.0)), H((0, -.5, 1.9)), lens=38)
''')
fn('s_feet2','''
def s_feet2(t, T):
    house_open(t); S.sun.rotation_euler = (-.75, 0, .5); S.sc.view_settings.exposure = .15; f = P('finn', True); f.at(HX, -4.6, pi).idle(t, head=(-.1, 0, 0)); f.face('open', 'smile'); d = D(); d.at(HX-1.25, -4.5, pi+.1).sit(t); crowdrow(t, (HX, -5.9), pi, True, 16, sp=1.0, e='open', m='smile', hsum=hz)
    S.cam_(t/T, H((.5, -1.35, .75)), H((.1, -4.9, .3)), H((0, -.7, 2.3)), H((0, -5.6, 1.35)), lens=30)
''')
for n in ('s_quiet','s_wipe'): pass
R("a.at(HX, .0, .05, .14).idle(t, amp=.25","a.at(HX, -.5, .05, .14).idle(t, amp=.25"); R("S.cam_(t/T, H((.3, -3.9, 2.05)), H((0, 0, 2.02)), H((.1, -2.9, 2.05)), H((0, 0, 2.08)), lens=42)","S.cam_(t/T, H((.3, -4.7, 2.05)), H((0, -.5, 1.98)), H((.1, -3.6, 2.05)), H((0, -.5, 2.05)), lens=42)")
R("a.at(HX, .0, .05, .14).idle(t, amp=.3","a.at(HX, -.5, .05, .14).idle(t, amp=.3"); R("S.cam_(t/T, H((.2, -3.5, 2.05)), H((0, 0, 2.02)), H((.1, -3.1, 2.05)), H((0, 0, 2.05)), lens=41)","S.cam_(t/T, H((.2, -4.4, 2.05)), H((0, -.5, 1.98)), H((.1, -4.0, 2.05)), H((0, -.5, 2.0)), lens=41)")
R("a.at(HX, .0, .02, .14).idle","a.at(HX, -.5, .02, .14).idle"); R("H((.15, -3.4, 2.05)), H((0, 0, 2.02)), H((.1, -3.1, 2.05)), H((0, 0, 2.04))","H((.15, -4.3, 2.05)), H((0, -.5, 1.98)), H((.1, -4.0, 2.05)), H((0, -.5, 2.0))")
R("a.at(HX, -.35, 0, .14)","a.at(HX, -.6, 0, .14)")
R("('lily', -1.95, -2.5, 2.4), ('max', 2.0, -2.6, -2.4), ('baker', -2.7, -1.2, 1.6), ('otto', 2.75, -1.3, -1.6), ('twin1', -1.35, -3.4, 2.8), ('twin2', 1.4, -3.5, -2.8), ('teacher', -3.3, -2.6, 2.1), ('nurse', 3.3, -2.8, -2.1)","('lily', -2.05, -2.3, .7), ('max', 2.1, -2.4, -.7), ('baker', -2.6, -1.1, .45), ('otto', 2.7, -1.2, -.45), ('twin1', -1.45, -3.5, .5), ('twin2', 1.5, -3.6, -.5), ('teacher', -3.2, -2.4, .7), ('nurse', 3.2, -2.6, -.7)")
R("H((0, -9.6, 3.1)), H((0, -.2, 1.95))","H((0, -9.9, 3.0)), H((0, -.6, 1.7))")
open('film2.py','w').write(s)
f=open('film1.py').read()
f=f.replace("(.05, -.2, .02), (.7, -.75, .1)","(.14, -.26, -.10), (.55, -.5, .1)").replace("(.05, -.2, .02), (.6+sh*3, -.75+sh*3, .1)","(.14, -.26, -.10), (.5+sh*3, -.5+sh*3, .1)")
f=f.replace("f.at(-1.5-.1*t, y+1.8, pi+.3)","f.at(-.55-.1*t, y+1.8, pi+.3)").replace("(.2, -13.0, 1.8), (-3.0, 0, 2.2), (.1, -10.4, 1.9), (-4.0, 4, 2.3), lens=36","(.6, -13.0, 1.8), (-3.6, 2, 2.3), (.5, -10.4, 1.9), (-4.9, 5, 2.4), lens=33")
open('film1.py','w').write(f)
