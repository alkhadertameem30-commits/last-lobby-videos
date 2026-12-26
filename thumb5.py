import sys, math, importlib
from lib4 import *
n=sys.argv[1]; w,h,sm=map(int,sys.argv[2:5]); m=importlib.import_module('film'+n); S=m.make(w,h)
def t4(t,T):
    m.sun(.1); m.stands(0.3); a=P('max'); a.at(m.TX,.95,0).pose(ls=(.35,.22),rs=(.35,.22),le=.3,re=.3,ll=.35,lk=.25,head=(.18,0,0)); a.face('wide','o',.2,.05)
    for n_,x,y in (('finn',1.5,5.5),('lily',-1.6,6.5),('twin1',2.6,8),('kid3',-2.9,8.5)): kid(n_,m.TX+x,y,0,.2+x,'run','wide','talk',speed=2.6)
    S.cam_(0,m.R((.35,-4.3,1.25)),m.R((.05,1.2,1.95)),lens=33)
def t6(t,T):
    inhall(4); a=m.th(LX,3.2,0,.1,'idle',e='sad',m='flat',head=(.12,0,0)); onback(a,0)
    for i,(n_,x,y) in enumerate((('lily',-1.35,4.9),('max',1.4,4.8),('kid4',-1.5,7),('twin1',1.5,7),('finn',.75,6.2))): kid(n_,LX+x,y,.25*(-1 if x>0 else 1),i,'idle','wide','talk' if i%2 else 'grin',**(dict(rs=(2.4,.3),re=.5) if x<0 else dict(ls=(2.4,.3),le=.5)))
    S.cam_(0,L((.25,-1.7,1.5)),L((0,3.4,1.9)),lens=33)
def t7(t,T):
    m.sun(.12); m.pop(.3,x=.35,e='wide',m='grin',head=(0,.35,.05)); a=P('finn'); a.at(-1.15,-1.7,.12).pose(ls=(.3,.3),rs=(1.35,-.15),le=.5,re=1.0,head=(.05,0,-.12)); a.face('closed','worry',-.35,-.03); m.hcup(2,a); S.cam_(0,(-.35,-7.1,1.75),(-.42,0,2.35),lens=33)
def t8(t,T):
    m.night(1.15,.62); m.base(); m.gl(1.4); S.Lt('und',70,m.M((m.BX,-3.0,.9))); S.lights['und'].rotation_euler=(1.45,0,0); a=P('finn'); a.at(MXB,.0,0,1.5-.72).sit(.2,ls=(2.3,.3),rs=(2.3,.3),le=.5,re=.5,head=(.12,0,0)); a.face('wide','o',.3,.1); m.under(.2,y=-1.15,la=(2.5,.8),ra=(2.5,.8),mouth=1.3,wide=1.2,brow=-.5,bz=.1); S.cam_(0,m.M((m.BX+.35,-6.4,1.5)),m.M((m.BX,0,2.1)),lens=36)
if n=='8': MXB=m.MX+m.BX
import lib4
if n=='5': g=17.2
else:
    f=globals()['t'+n]; lib4.film3.S=S; S.shots=[(0,f)]; g=.5
S.engine('CYCLES',sm); S.frame(g); S.render(g,f'st/t{n}_{w}.jpg')
