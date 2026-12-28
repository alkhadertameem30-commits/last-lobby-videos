import sys; A=sys.argv[1:] or ['10','11']; sys.argv=['x','n']
import os,music
music.SF=next(p for p in ('/usr/share/sounds/sf2/FluidR3_GM.sf2','/usr/share/sounds/sf2/TimGM6mb.sf2') if os.path.exists(p))
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'music5.py')).read().split('def f4')[0].split('\n',1)[1])
from music import *
Song.note=note
def f10():
    E=91.8; s=Song(E,-2)
    s.sec(0,4.1,['Am','F'],2.05,.75,arp='cel',pad='slow',bass='bass'); s.sec(4.17,8.4,['C','G','F','G'],1.06,.95,pluck='uke',mel='marim',bass='bass',shaker=70); s.sec(8.51,15.4,['Am','G','Am','F'],1.72,.85,pluck='pizz',bass='bsn',arp='cel',shaker=70); s.hit('slow',15.6,(45,52,57,60),3.4,50); [s.note('timp',t,41,.6,54) for t in (16.4,17.6,18.6)]
    s.sec(19.35,22.2,['F','C'],1.4,.8,pluck='pizz',mel='clar',bass='bsn'); s.hit('slow',22.25,(45,51,57,60),2.2,58); s.sec(24.5,28.0,['Am','F'],1.75,.7,arp='cel',pad='slow'); s.hit('slow',28.2,(45,51,57),4.6,44); [s.note('timp',t,38,.6,58) for t in (28.6,29.5,30.4,31.3,32.0,32.5)]
    s.hit('slow',33.0,(45,51,57,63),2.0,64); s.hit('str',35.0,(45,57,60,63,66),1.0,102); s.hit('timp',35.0,(41,),1,108); s.sec(36.2,41.0,['Am','G','Am'],.8,1.15,pluck='pizz',bass='bass',pad='str',shaker=70,mel='bsn'); s.hit('timp',39.6,(41,),1,96)
    s.sec(41.7,48.1,'m',1.6,.5,block='piano',pad='slow'); s.sec(48.17,55.3,['F','C','G','Am'],1.78,.65,arp='piano',pad='slow',mel='vib',th='m'); s.sec(55.37,59.1,['F','G'],1.86,.6,arp='harp',pad='slow'); s.sec(59.17,65.2,['Am','F','C','G'],1.5,.6,arp='piano',pad='str',mel='clar',th='m')
    s.sec(65.33,70.2,['F','G'],.61,1.2,pluck='pizz',pad='str',bass='bass',shaker=70); [s.note('timp',65.4+i*.6,43,.3,80) for i in range(8)]; s.sec(70.23,76.7,['Am','F','C','G'],.81,1.2,arp='uke',pad='str',mel='horn',bass='bass',shaker=70)
    s.sec(76.81,85.0,'a',1.37,1.0,pluck='uke',mel='marim',bass='bass',shaker=70,pad='str'); s.sec(85.07,87.8,['F','G'],1.36,.6,arp='harp',pad='slow'); s.hit('choir',87.95,(60,64,67,72),3.2,58); s.sec(87.95,91.2,['C','G','C'],1.08,.75,arp='piano',pad='str',mel='glock',bass='bass'); s.render('m10')
    f=Fx(E); w=f.whoosh; f.wind(0,4.1,.07); f.boom(.02,.35)
    for t in (1.75,2.45,2.95): f.scrape(t-.12,.35,.22); f.thud(t,.6,80)
    w(4.17,.25); f.pop(5.8,.4,300); f.pop(5.98,.35,340); f.pop(6.55,.4,520); w(7.1,.3); f.thud(7.45,.5,130); f.wind(8.5,15.5,.08); w(8.51,.25); w(11.23,.25); w(13.31,.25); f.wind(15.5,19.3,.05); w(17.6,.3,.7); w(22.25,.35); f.scrape(22.9,.45,.14); f.boom(23.4,.4)
    f.pop(26.4,.35,1700); f.pop(26.5,.25,1300); f.wind(28,34.9,.07); f.scrape(cue('Shhh'),.75,.34); f.scrape(cue('Shhh',1),.75,.34); f.scrape(33.4,.45,.14); w(33.6,.45); f.boom(34.99,.75); f.thud(35.02,.6,70); f.thud(38.0,.3); w(39.1,.5); f.thud(39.62,.85,70); f.thud(39.75,.5,120); f.scrape(39.7,.3,.12)
    f.wind(41.7,48,.03); f.scrape(42.0,.3,.08); f.spark(44.9,.05); f.spark(48.3,.07); w(49.45,.25); f.thud(50.4,.14,300)
    for a,b,v in ((51.27,53.7,1.3),(53.73,55.3,1.0),(55.37,57.6,1.4)):
        t=a
        while t<b-.1: f.scrape(t,.32,.17); f.thud(t+.3,.3,100); t+=1/v
    t=57.8
    while t<65.2: f.pop(t,.15,700+300*f.r.rand()); t+=.24+.2*f.r.rand()
    f.scrape(64.0,.35,.17); f.thud(64.3,.35,90); w(65.33,.3); t=cue('Subscribe'); f.pop(t,.5,420); f.bell(t+.1,1700,.1); f.pop(t+.38,.3,240); f.thud(t+.65,.3,160); t=cue('like to make'); f.pop(t,.5,520); f.spark(t+.1,.07); f.thud(cue('Go, go, go'),.4,140); w(70.23,.4); f.thud(71.3,.4,110); w(71.4,.4)
    [f.thud(72.35+i*.155,.4,120) for i in range(8)]; w(73.5,.3); f.thud(76.95,.35,140); w(77.15,.45); f.wind(77.2,91,.025); f.spark(77.7,.06); [f.pop(t,.3,420+40*i) for i,t in enumerate((79.5,80.4))]; w(82.27,.2); [f.scrape(82.9+i*.62,.14,.07) for i in range(3)]; w(85.4,.25); f.spark(85.9,.08); w(88.1,.25); f.spark(89.2,.08); f.save('x10.wav')
def f11():
    E=94.3; s=Song(E,0)
    s.sec(0,10.4,['C','F','G','C'],1.3,.9,pluck='uke',mel='marim',bass='bass',shaker=70); s.hit('bsn',9.6,(43,),.5,80); s.sec(10.51,17.6,['Am','F','G','Am'],1.78,.75,pluck='pizz',bass='bsn',arp='cel'); s.sec(17.71,24.9,['F','G','C','Am'],1.8,.6,arp='harp',pad='slow'); s.hit('slow',25.1,(45,52,57,60),1.3,50)
    s.sec(26.33,30.6,['F','C'],2.1,.6,arp='piano',pad='slow',mel='vib',th='m'); s.sec(30.71,41.7,['C','F','G','C'],1.22,.9,pluck='uke',mel='glock',bass='bass',shaker=70); s.sec(41.77,46.1,['F','G','Am','G'],1.08,.95,arp='uke',pad='str',mel='flute',bass='bass'); s.sec(46.15,52.5,'m',1.6,.45,block='piano',pad='slow')
    s.hit('str',52.75,(45,57,60,64),1.0,74); s.hit('timp',53.1,(41,),1,88); s.sec(53.79,55.6,['Am','F'],.9,.7,pad='slow',pluck='pizz'); s.sec(55.71,60.4,['F','G'],.59,1.2,pluck='pizz',pad='str',bass='bass',shaker=70); s.sec(60.45,64.8,['Am','F','G','G'],.72,1.2,pluck='pizz',pad='str',bass='bass',shaker=70,mel='horn'); s.hit('choir',64.95,(55,59,62,67),.9,58)
    s.sec(65.75,70.0,['Am','F'],2.1,.45,block='piano',pad='slow'); s.hit('choir',70.1,(60,64,67,72),4.0,66); s.hit('drum',70.1,(49,),2.4,48); s.sec(70.04,77.1,'w',1.77,.75,arp='harp',pad='str',bass='bass'); s.hit('slow',77.2,(43,50,55,59),2.2,46); s.sec(79.55,84.7,['C','G','Am','F'],1.29,1.0,arp='piano',pad='str',mel='horn',bass='bass'); s.hit('choir',79.6,(60,64,67,72),2.6,62)
    s.sec(84.84,91.0,['F','C','G','Am'],1.54,.6,arp='piano',pad='slow',mel='vib',th='m'); s.sec(91.03,93.6,['F','G','C'],.86,1.0,arp='uke',pad='str',mel='glock',bass='bass',shaker=70); s.hit('choir',92.75,(60,64,67,72,76),1.5,56); s.render('m11')
    f=Fx(E); w=f.whoosh; [f.scrape(.1+i*.98,.6,.09) for i in range(3)]; [f.thud(.1+i*.2,.10,200) for i in range(12)]; w(2.45,.25); w(4.97,.2); w(7.21,.2); [f.thud(10.55+i*.36,.16,190) for i in range(5)]; f.boom(13.15,.25); f.scrape(14.3,.3,.08); w(15.45,.2); f.scrape(17.75,.35,.16); w(17.75,.3); [f.scrape(t,.3,.06) for t in (18.3,21.6,22.1,23.2,23.5)]
    f.boom(25.25,.3); [f.thud(26.5+i*.45,.15,180) for i in range(6)]; [f.bell(26.4+i*.02,3900,.012,2.6) for i in range(1)]; f.pop(29.5,.3,900); w(30.71,.3); f.scrape(30.75,.3,.14); f.thud(33.0,.45,200); f.bell(33.05,1500,.08,.6); f.spark(33.4,.06); w(34.55,.2); [f.thud(35.4+i*.28,.35,170) for i in range(4)]; [f.scrape(36.6+i*.22,.12,.11) for i in range(6)]; w(38.01,.25); f.thud(39.2,.25,160); w(40.61,.25); f.pop(41.0,.35,380); [f.pop(41.1+i*.18,.15,600+60*i) for i in range(3)]
    [ (f.scrape(41.8+i/3.1,.24,.15), w(41.9+i/3.1,.12,.2)) for i in range(13)]; f.scrape(46.2,.35,.14); [f.scrape(t,.35,.06) for t in (48.2,49.0,50.1,51.3)]; f.boom(52.95,.5); [f.thud(53.9+i*.59,.22,110) for i in range(3)]; w(55.71,.3); [f.thud(55.8+i*.2,.22,140) for i in range(23)]
    t=cue('Subscribe'); f.pop(t,.5,420); f.bell(t+.1,1700,.1); t=cue('like, to make'); f.pop(t,.5,520); f.spark(t+.1,.07); [f.thud(60.45+i*.17,.35,140) for i in range(8)]; w(61.33,.4); f.thud(61.4,.6,100); w(63.2,.25); f.boom(64.0,.3); [f.scrape(64.95+i*.05,.12,.12) for i in range(8)]; [f.thud(65.0+i*.06,.25,150+10*i) for i in range(6)]
    f.scrape(66.2,.25,.08); f.scrape(67.8,.3,.1); [f.thud(68.75+i*.53,.22,110) for i in range(3)]; f.boom(70.1,.35); f.spark(70.3,.06); w(72.61,.3,.8); w(79.47,.3); f.spark(80.9,.07); [f.bell(82.03+i*.07,2600+400*(i%3),.13,.5) for i in range(5)]; f.thud(82.03,.35,240); f.scrape(83.4,.25,.08); f.scrape(84.9,.35,.15); [f.scrape(t,.3,.06) for t in (87.8,88.5,88.9)]; f.spark(89.3,.07); w(91.03,.3); f.spark(91.2,.08); [f.thud(91.1+i*.12,.16,200) for i in range(20)]; f.save('x11.wav')
import lib4
from lib4 import cue
for n in A: lib4.load(int(n)); globals()['f'+n]()
