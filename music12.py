import sys; sys.argv=['x','n']
import os,music
music.SF=next(p for p in ('/usr/share/sounds/sf2/FluidR3_GM.sf2','/usr/share/sounds/sf2/TimGM6mb.sf2') if os.path.exists(p))
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'music5.py')).read().split('def f4')[0].split('\n',1)[1])
from music import *
Song.note=note
E=112.5; s=Song(E,0); H=s.hit
s.sec(0,5.35,['C','F','G','C'],1.33,.95,pluck='uke',mel='marim',bass='bass',shaker=70)
H('slow',5.5,(45,52,57,60),2.9,66); H('piano',5.5,(33,45,57,64),2.8,72); H('piano',7.0,(68,),1.4,50)
s.sec(8.5,13.95,['C','F','G'],1.8,.8,pluck='pizz',mel='clar',bass='bsn'); s.sec(13.95,16.7,['F','G'],1.35,.6,arp='harp',pad='slow')
s.sec(16.73,19.6,['C','G'],1.43,1.0,pluck='uke',mel='marim',bass='bsn',shaker=70)
for i,(a,b) in enumerate(((19.63,22.38),(22.41,25.08),(25.11,26.55))): s.sec(a,b,[['C','G'],['F','G'],['Am']][i],1.36,.9+.1*i,pluck='pizz',bass='bass',shaker=70,arp='glock' if i else None); 
for t,p in ((21.93,79),(24.38,79),(24.5,84),(26.15,79),(26.25,84),(26.35,88)): s.note('glock',t,p,.8,96)
s.sec(26.6,32.0,['F','G','C'],1.8,.7,arp='piano',pad='str',mel='vib')
s.sec(32.15,37.9,['Am','F','Am','G'],1.44,.62,arp='cel',pad='slow',bass='bass')
s.sec(37.96,43.2,'m',1.75,.58,block='piano',pad='slow',mel='vib',th='m')
s.sec(43.3,48.3,['Am','F','Am'],1.67,.6,pluck='pizz',pad='slow',bass='bsn'); H('slow',48.45,(45,52,57,60),1.5,54); H('piano',50.0,(29,41,53,56,60),2.2,84); H('slow',50.0,(41,48,56,60),2.2,66); H('timp',50.4,(41,),1.4,90)
s.sec(52.25,58.05,['Am','F','G','Am','F','G'],.97,1.1,pluck='pizz',pad='str',bass='bass',shaker=70); [s.note('timp',52.3+i*.485,45 if i%4 else 41,.3,76+2*i) for i in range(12)]
H('str',58.15,(43,55,59,62,67),1.3,104); H('drum',58.15,(49,),2,70)
s.sec(59.7,62.0,['Am','F','C','G'],.575,1.25,arp='uke',pad='str',mel='horn',bass='bass',shaker=70); H('bsn',62.95,(43,),.9,96); H('bsn',63.75,(48,),.3,80); H('pizz',64.6,(55,),.3,80)
s.sec(65.35,70.6,['F','C','Am'],1.75,.55,arp='harp',pad='slow'); s.sec(70.8,74.6,['Am','F'],1.9,.5,block='piano',pad='slow'); H('piano',73.4,(68,),1.4,48)
s.sec(74.85,78.0,['F','G'],1.57,.55,arp='piano',pad='slow'); s.sec(78.05,82.7,['C','G','F'],1.55,.8,arp='piano',pad='str',mel='vib',bass='bass'); H('choir',81.15,(60,64,67,72),1.6,52)
s.sec(82.8,85.75,['C','F'],1.47,1.0,pluck='uke',arp='harp',pad='str',mel='flute',bass='bass',shaker=70)
s.sec(85.85,88.7,['F','G'],1.42,.6,arp='cel',pad='slow'); 
for i,(a,b) in enumerate(((88.8,90.9),(90.95,92.4),(92.45,94.2))): s.sec(a,b,[['F','G'],['Am'],['F','G']][i],1.05,.75+.12*i,arp='uke',pluck='pizz',pad='str',bass='bass'); s.note('glock',a+.3,[79,84,88][i],1,92)
s.sec(94.25,96.8,['C','G'],1.27,1.1,arp='uke',pad='str',mel='horn',bass='bass',shaker=70); H('choir',96.85,(60,64,67,72,76),1.8,72); H('str',96.85,(48,55,60,64,67),1.7,90); H('drum',96.85,(49,),2,62); H('timp',96.85,(36,),1,96)
s.sec(98.65,105.8,['F','C','G','Am'],1.79,.55,arp='cel',pad='slow',mel='clar'); s.sec(105.85,108.95,['F','G'],1.55,.65,arp='piano',pad='str')
s.sec(109.0,111.0,['C'],2.0,.85,arp='harp',pad='str',mel='glock',bass='bass'); H('piano',111.0,(36,48,60,64,67,72),1.4,74); H('str',111.0,(48,55,60,64),1.3,62)
s.render('m12')
f=Fx(E); w=f.whoosh; b=f.bell
def coin(t,g=.16): b(t,2093,g,.9); b(t+.07,2794,g,1.2)
w(.95,.2); f.thud(1.27,.25,240); w(2.57,.22); f.scrape(4.5,.2,.08); coin(4.72,.10); w(5.45,.45); f.boom(5.5,.5)
[f.thud(8.6+i*.4,.12,190) for i in range(6)]; w(8.47,.2); w(10.67,.22); [f.thud(10.8+i*.33,.12,190) for i in range(4)]; w(12.45,.2); f.thud(12.64,.38,220); coin(12.68,.13); w(14.0,.2); w(16.73,.2); [f.pop(16.95+i*.25,.12,500+60*i) for i in range(5)]
for a,cs in ((19.63,(21.98,)),(22.41,(24.42,24.52)),(25.11,(26.25,26.35,26.45))): w(a,.35); f.pop(a+.06,.35,340); [ (f.thud(c,.28,230), coin(c+.03,.13)) for c in cs]
w(26.6,.2); f.thud(28.05,.25,150); f.spark(30.4,.06); w(32.1,.45); w(34.6,.25); [f.scrape(35.0+i*.35,.14,.07) for i in range(4)]; w(36.63,.25); w(37.96,.3); f.boom(38.0,.35)
[f.scrape(38.4+i*.53,.2,.10) for i in range(4)]; w(40.13,.2); f.pop(40.9,.35,620); w(43.31,.2); w(46.2,.2); f.boom(48.42,.3); f.scrape(48.8,.3,.09); w(49.9,.25); [f.scrape(50.35+i*.07,.1,.09) for i in range(6)]; f.boom(50.45,.6)
w(52.2,.5); f.wind(52.2,53.9,.14); w(53.85,.35); t=54.6; f.pop(t,.55,420); b(t+.08,1700,.11); t=56.66; f.pop(t,.55,520); f.spark(t+.08,.08); f.boom(58.2,.5); w(59.67,.5); [f.thud(59.75+i*.172,.3,150) for i in range(14)]; w(62.35,.5); f.thud(62.71,.8,70); f.thud(62.8,.5,120); f.pop(64.3,.3,260); f.pop(64.55,.25,320)
w(65.3,.2); w(68.4,.15); w(70.75,.4); f.boom(70.8,.35); [ (f.thud(73.3+i*.13,.22,230)) for i in range(3)]; w(74.8,.3); w(76.3,.2); [f.scrape(76.6+i*.08,.1,.08) for i in range(5)]; f.spark(81.2,.07); w(82.75,.3); [f.scrape(83.0+i*.435,.2,.09) for i in range(6)]
w(85.8,.3); [f.thud(86.0+i*.4,.12,190) for i in range(5)]; f.pop(88.05,.35,460); w(88.8,.35); f.spark(89.4,.06); w(91.0,.35); f.pop(91.4,.35,520); w(92.5,.35); f.pop(93.0,.35,600); w(94.3,.5); f.spark(94.9,.07); f.boom(96.86,.45); f.spark(96.9,.11); w(97.65,.25)
w(98.6,.25); [f.thud(98.8+i*.4,.12,190) for i in range(5)]; w(100.7,.2); w(102.2,.2); f.thud(102.52,.35,230); coin(102.56,.11); w(103.5,.2); w(105.85,.2); f.spark(106.4,.06); w(107.05,.2); f.scrape(107.4,.2,.08); w(109.0,.2); f.thud(110.55,.25,150); f.pop(110.2,.35,520); f.spark(111.05,.08)
f.save('x12.wav')
