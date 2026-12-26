import sys; sys.argv=['x','n']
from music import *
def film3():
    E=114.8; s=Song(E,0)
    s.sec(0,2.8,['C','F'],1.4,.95,pluck='pizz',mel='marim',bass='bsn'); s.sec(2.8,4.66,['Am','G'],.93,.95,pluck='pizz',bass='bsn'); s.hit('str',4.7,(45,57,60,63,66),.5,96); s.hit('timp',4.7,(41,),1,100); s.sec(5.3,7.6,['Am','Am'],1.15,.9,pluck='pizz',bass='bass',shaker=70)
    s.sec(7.7,12.9,['Am','G','Am','F'],1.3,.75,pluck='bsn',pad='slow',bass='bsn'); [s.note('timp',t,41,.6,72) for t in (8.1,9.05,10.0)]
    s.sec(12.95,18.8,['Am','F','C','G'],1.4625,.7,pluck='pizz',mel='clar'); [s.hit('pizz',t,(48,55,60),.3,90) for t in (18.85,20.0,20.9)]; s.hit('bsn',21.35,(43,),.4,86)
    s.sec(21.9,25.7,['F','G'],1.9,.85,arp='harp',pad='str',bass='bass'); s.hit('choir',23.4,(60,64,67,72),2.0,62); s.sec(25.7,28.2,['Am','G'],1.25,.95,pluck='pizz',mel='marim',bass='bsn')
    s.sec(28.3,34.0,['Am','Am','F','G'],1.425,.8,pluck='pizz',bass='bsn',shaker=70,mel='bsn'); s.sec(34.0,39.9,['Am','F','C','G'],1.475,.6,block='piano',pad='slow'); s.hit('pizz',40.1,(48,51),.3,80)
    s.sec(41.45,45.0,['F','C'],1.775,.55,arp='harp',pad='slow'); s.hit('slow',45.1,(45,52,57,60),2.8,50); s.sec(48.25,50.4,['Am','F'],1.08,.6,pluck='pizz',pad='slow')
    s.sec(50.45,55.8,'a',1.3375,.95,pluck='uke',mel='flute',bass='bass',shaker=70); s.hit('slow',55.9,(41,53,57,60),1.2,50); s.sec(57.1,61.4,'w',1.075,.75,arp='uke',pad='str',mel='glock',bass='bass')
    s.sec(61.5,66.2,['Am','F'],2.35,.42,block='piano',pad='slow'); s.sec(66.2,69.7,['F','C'],1.75,.55,arp='piano',pad='slow',mel='vib',th='m'); s.hit('slow',69.85,(45,51,57,60),1.2,52); s.hit('timp',71.0,(41,),1.2,96); s.hit('str',71.0,(45,51,57,63),.9,92)
    s.sec(72.25,76.9,['Am','F','G','Am'],.775,1.15,pluck='pizz',pad='str',bass='bass',shaker=70,mel='clar'); [s.note('timp',72.3+i*.3875,43 if i%2 else 41,.3,88) for i in range(8)]; s.hit('pizz',77.1,(48,),.3,88)
    s.hit('str',78.0,(45,52,57),1.2,60); s.hit('str',79.3,(47,54,59),1.2,74); s.hit('str',80.1,(48,55,61,66),.5,94); s.sec(80.6,82.7,['Am','G'],1.05,1.1,pluck='pizz',bass='bass',shaker=70)
    s.sec(82.8,86.3,['C','G','C'],1.1667,1.0,pluck='uke',mel='marim',bass='bass',shaker=70); s.hit('slow',86.5,(45,52,57,60),3.2,44); s.hit('piano',88.2,(45,57),2.4,40); s.sec(90.2,94.4,['F','G'],2.1,.55,arp='piano',pad='slow',mel='clar')
    s.sec(94.5,98.3,'a',1.9,.85,arp='uke',pad='str',mel='flute',bass='bass'); s.sec(98.35,103.2,['F','G','C','Am'],1.2125,1.05,arp='uke',pad='str',mel='clar',bass='bass',shaker=70); [s.note('timp',t,43,.8,v) for t,v in ((99.6,66),(100.7,78),(101.7,96))]; s.hit('drum',101.65,(49,),2,58); s.hit('choir',101.7,(60,64,67,72),1.6,58)
    s.sec(103.3,110.3,'m',2.333,.6,arp='piano',pad='slow',mel='vib',th='m'); s.hit('glock',110.7,(84,),1.4,54); s.sec(111.9,113.9,['C','G'],1.0,1.05,pluck='uke',mel='glock',pad='str',shaker=70); s.hit('piano',113.9,(36,48,60,64,67,72),.9,82); s.hit('str',113.9,(48,55,60,64),.9,70); s.hit('drum',112.4,(49,),2,56)
    s.render('m3'); f=Fx(E); w=f.whoosh
    f.boom(.02,.25); w(1.1,.3); f.thud(1.05,.25); w(2.8,.35); [f.scrape(3.0+i*.45,.4,.05) for i in range(4)]; w(4.66,.5,.5); f.boom(4.72,.5); [f.thud(8.05+i*.476,.42,70) for i in range(6)]; w(10.72,.2); w(12.95,.25); [f.thud(13.2+i*.4,.3,75) for i in range(2)]; w(15.25,.3); [f.thud(16.0+i*.42,.28,75) for i in range(3)]
    for t in (18.8,20.0,20.9): w(t,.35,.3); f.pop(t+.4,.25,340)
    w(21.9,.3); f.spark(23.35,.1); f.boom(23.3,.35); w(25.7,.35); [f.scrape(25.9+i*.5,.45,.05) for i in range(4)]; w(28.3,.25); f.pop(28.6,.25,520); [f.pop(31.5+i*.25,.12,300) for i in range(5)]; w(32.76,.25); [f.pop(32.9+i*.23,.12,300) for i in range(4)]; f.thud(34.5,.35,80); f.pop(37.6,.3,260); f.pop(40.0,.35,560); [f.scrape(41.7+i*.5,.4,.07) for i in range(3)]; w(44.2,.2); f.bell(46.2,880,.08); w(48.2,.2)
    w(50.42,.25); [f.pop(53.35+i*.42,.22,480) for i in range(5)]; f.spark(56.2,.08); f.pop(57.3,.25,520); f.wind(61.5,66.2,.03); f.boom(65.0,.25); f.thud(67.9,.18,200); f.bell(70.75,1300,.1); f.pop(70.78,.35,200); w(71.0,.4); f.boom(71.0,.5); w(72.3,.35); w(73.4,.5,.6); f.thud(74.35,.45,80); w(74.9,.35); [f.scrape(76.0+i*.18,.14,.1) for i in range(3)]; f.boom(78.9,.4); f.boom(80.1,.5); w(80.55,.3)
    w(84.95,.35,.5); f.thud(85.5,.6,75); f.boom(85.5,.3); w(94.5,.25); f.thud(97.0,.2,190); [f.thud(97.05+i*.12,.12,240) for i in range(2)]
    for t in (99.6,100.62,100.77): w(t,.25,.3); f.thud(t+.15,.25,140); f.pop(t+.1,.25)
    [f.pop(101.55+i*.05,.16,340+22*i) for i in range(11)]; w(101.45,.45); f.spark(101.8,.1); w(103.3,.2); f.spark(105.2,.06); f.pop(107.05,.3,260); f.scrape(108.5,.35,.09); f.spark(110.7,.05); w(112.45,.35); f.spark(112.5,.09); f.save('x3.wav')
film3()
