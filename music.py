"""Original score + synthetic effects for both films. Writes m1.wav m2.wav (music) and x1.wav x2.wav (effects)."""
import mido, random, subprocess, numpy as np, sys
from scipy.io import wavfile
from scipy.signal import butter, sosfilt
SR=48000; R=random.Random(7); SF='/usr/share/sounds/sf2/FluidR3_GM.sf2'
N={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
CH={'C':(0,4,7),'G':(7,11,14),'Am':(9,12,16),'F':(5,9,12),'Dm':(2,5,9),'Em':(4,7,11),'Gs':(7,12,14),'Fm':(5,8,12),'C2':(0,2,7)}
PR={'piano':0,'box':10,'cel':8,'glock':9,'vib':11,'pizz':45,'str':48,'slow':49,'harp':46,'flute':73,'clar':71,'bass':43,'bsn':70,'choir':52,'horn':60,'marim':12,'uke':24,'timp':47}
# theme over I V vi IV and over vi IV I V, in beats
TH={'a':[(76,1.5),(79,.5),(84,2),(83,1.5),(79,.5),(74,2),(84,1.5),(81,.5),(76,2),(77,1),(81,1),(79,2)],
    'm':[(76,1.5),(81,.5),(84,2),(81,1.5),(77,.5),(72,2),(79,1.5),(76,.5),(72,2),(74,1),(71,1),(74,2)]}
PG={'a':['C','G','Am','F'],'m':['Am','F','C','G'],'w':['F','G','C','Am'],'b':['F','G','Am','G']}
class Song:
    def __init__(s,end,tr=0): s.ev=[]; s.end=end; s.tr=tr; s.used={}
    def note(s,ins,t,p,d,v):
        if ins=='drum': ch=9
        else:
            if ins not in s.used: s.used[ins]=[c for c in range(16) if c!=9][len(s.used)]
            ch=s.used[ins]; p+=s.tr
        t=max(0,t+R.uniform(-.008,.008)); v=int(max(1,min(127,v+R.uniform(-5,5)))); s.ev+=[(t,1,ch,int(p),v),(t+d,0,ch,int(p),0)]
    def sec(s,t0,t1,prog,bar=2.4,vol=1.,pad=None,arp=None,mel=None,th='a',bass=None,shaker=0,octv=0,pluck=None,block=None):
        n=max(1,round((t1-t0)/bar)); b=(t1-t0)/n; q=b/4; P=PG[prog] if isinstance(prog,str) else prog
        for i in range(n):
            c=CH[P[i%len(P)]]; T=t0+i*b
            if pad: [s.note(pad,T,48+x+(12 if x<4 else 0),b*1.02,52*vol) for x in c]; s.note(pad,T,36+c[0]%12,b*1.02,46*vol)
            if arp: 
                pat=[0,1,2,3,2,1,2,1]
                for k,z in enumerate(pat): x=(c+(c[0]+12,))[z]; s.note(arp,T+k*q/2,60+x-(12 if x>9 else 0)+octv,q*1.1,(58 if k%4 else 70)*vol)
            if block:
                for k in (0,2): [s.note(block,T+k*q,60+x-(12 if x>7 else 0),q*2,(50 if k else 60)*vol) for x in c]
            if pluck:
                s.note(pluck,T,48+c[0]%12,q*.6,78*vol); s.note(pluck,T+2*q,43+c[0]%12 if c[0]%12<6 else 36+c[0]%12+7,q*.6,70*vol)
                for k in (1,3): [s.note(pluck,T+k*q,60+x-(12 if x>9 else 0),q*.4,58*vol) for x in c[1:]]
            if bass: s.note(bass,T,36+c[0]%12,q*1.9,70*vol); s.note(bass,T+2*q,36+c[0]%12,q*1.9,60*vol)
            if shaker:
                for k in range(8): s.note('drum',T+k*q/2,shaker,.1,(34 if k%2 else 52)*vol)
        if mel:
            t=t0; i=0; S=TH[th]
            while t<t1-.05: p,d=S[i%len(S)]; s.note(mel,t,p+octv*0,min(d*q*1.05,t1-t),(72+8*(i%3==2))*vol); t+=d*q; i+=1
    def hit(s,ins,t,ps,d,v): [s.note(ins,t+.012*i,p,d,v) for i,p in enumerate(ps)]
    def render(s,out):
        m=mido.MidiFile(ticks_per_beat=960); tr=mido.MidiTrack(); m.tracks.append(tr); tr.append(mido.MetaMessage('set_tempo',tempo=500000))
        for ins,c in s.used.items(): tr.append(mido.Message('program_change',channel=c,program=PR[ins])); tr.append(mido.Message('control_change',channel=c,control=91,value=70)); tr.append(mido.Message('control_change',channel=c,control=10,value={'str':50,'slow':78,'box':80,'cel':84,'harp':44,'pizz':54}.get(ins,64)))
        now=0
        for t,on,c,p,v in sorted(s.ev,key=lambda e:(e[0],e[1])): k=int(t*1920); tr.append(mido.Message('note_on' if on else 'note_off',channel=c,note=p,velocity=v,time=k-now)); now=k
        m.save(out+'.mid'); subprocess.run(['fluidsynth','-ni','-g','.7','-r',str(SR),'-R','1','-C','0','-o','synth.reverb.room-size=.75','-o','synth.reverb.level=.5','-F',out+'.raw.wav',SF,out+'.mid'],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
        r,x=wavfile.read(out+'.raw.wav'); x=x.astype(np.float32)/32768; L=int(s.end*SR); x=x[:L] if len(x)>=L else np.pad(x,((0,L-len(x)),(0,0))); f=int(1.0*SR); x[-f:]*=np.linspace(1,0,f)[:,None]**1.5; x*=.8/abs(x).max(); wavfile.write(out+'.wav',SR,(x*32767).astype(np.int16))
# ---------------- effects
class Fx:
    def __init__(s,end): s.a=np.zeros((int(end*SR),2),np.float32); s.r=np.random.RandomState(3)
    def add(s,t,x,g=1.,pan=0.):
        i=int(t*SR); x=np.asarray(x,np.float32); x=x[:max(0,len(s.a)-i)]; s.a[i:i+len(x),0]+=x*g*(1-max(0,pan)); s.a[i:i+len(x),1]+=x*g*(1+min(0,pan))
    def bp(s,x,lo,hi): return sosfilt(butter(2,[lo,hi],'bandpass',fs=SR,output='sos'),x)
    def whoosh(s,t,g=.35,d=.45,lo=300,hi=2600): n=int(d*SR); e=np.sin(np.linspace(0,np.pi,n))**2.2; s.add(t-d*.55,s.bp(s.r.randn(n),lo,hi)*e,g*.5)
    def pop(s,t,g=.4,f=420): n=int(.09*SR); u=np.arange(n)/SR; s.add(t,np.sin(2*np.pi*(f*u+f*5*u*u))*np.exp(-u*42),g)
    def thud(s,t,g=.5,f=95): n=int(.22*SR); u=np.arange(n)/SR; s.add(t,np.sin(2*np.pi*f*u*(1-u*.8))*np.exp(-u*22)+.25*s.bp(s.r.randn(n),200,1800)*np.exp(-u*70),g)
    def boom(s,t,g=.5): n=int(1.4*SR); u=np.arange(n)/SR; s.add(t,np.sin(2*np.pi*(52*u-6*u*u))*np.exp(-u*3.2),g)
    def bell(s,t,f=1200,g=.12,d=1.6): n=int(d*SR); u=np.arange(n)/SR; s.add(t,sum(a*np.sin(2*np.pi*f*k*u)*np.exp(-u*(3+k)) for k,a in ((1,1),(2.76,.5),(5.4,.22))),g)
    def spark(s,t,g=.07,n=9): [s.bell(t+i*.055,1500*2**([0,4,7,12,16,19,24,28,31][i%9]/12),g*(1-i*.05),1.1) for i in range(n)]
    def wind(s,a,b,g=.05):
        n=int((b-a)*SR); u=np.arange(n)/SR; x=s.bp(s.r.randn(n),180,900)*(.6+.4*np.sin(u*1.1)*np.sin(u*.37+1)); f=int(.6*SR); x[:f]*=np.linspace(0,1,f); x[-f:]*=np.linspace(1,0,f); s.add(a,x,g)
    def scrape(s,t,d=.35,g=.1): n=int(d*SR); s.add(t,s.bp(s.r.randn(n),900,5200)*np.sin(np.linspace(0,np.pi,n))*(.6+.4*np.sin(np.arange(n)/SR*180)),g)
    def save(s,p): x=np.clip(s.a,-1,1); wavfile.write(p,SR,(x*32767).astype(np.int16))

def film1():
    E=98.9; s=Song(E,2)
    s.sec(0,3.1,['C','Am'],1.55,.75,arp='box',pad='slow'); s.sec(3.1,14.5,'a',2.85,.85,arp='harp',mel='cel',pad='str',shaker=0,bass='bass')
    s.sec(14.5,19.4,['C','F','C','G'],1.225,.8,pluck='pizz',mel='glock'); s.hit('slow',19.45,(45,52,57,60),2.6,58); s.hit('piano',21.95,(45,57,64),3,58); s.hit('piano',25.2,(41,53,60,68),3.4,56); s.hit('slow',25.2,(41,53,56,60),3.6,46)
    s.sec(31.1,37.05,'m',2.97,.62,block='piano',pad='slow'); s.sec(37.05,54.0,'m',3.39,.62,arp='piano',pad='slow',mel='vib',th='m')
    s.sec(54.0,64.2,'w',2.55,.7,arp='piano',pad='str',mel='clar',bass='bass'); s.sec(64.2,68.6,['C','F','G','C'],1.1,.85,pluck='pizz',mel='glock')
    s.sec(69.0,75.2,['F','C'],3.1,.52,block='piano',pad='slow'); s.hit('piano',75.3,(45,57,60,64),3,48); s.hit('slow',77.95,(41,48,56,60),2.4,50); s.hit('piano',77.95,(41,53,56,60),2.2,52)
    s.sec(80.15,87.3,'a',1.79,.85,arp='harp',pad='str',mel='flute',bass='bass',shaker=70); s.sec(87.3,91.95,'b',1.1625,1.15,arp='piano',pad='str',mel='horn',bass='bass',shaker=70); [s.note('timp',t,43,.8,v) for t,v in ((87.3,70),(88.2,60),(89.15,100),(90.3,70))]; s.hit('drum',89.15,(49,),2,64); s.hit('choir',89.15,(60,64,67,72),2.8,60)
    s.sec(91.95,94.75,['F','G'],1.4,.6,arp='box',pad='slow'); s.sec(94.75,96.9,['C'],2.1,.6,arp='box',pad='slow',mel='cel'); s.hit('piano',96.95,(36,48,60,64,67,72),2.5,66); s.hit('slow',96.95,(48,55,60,64),2.2,52); s.hit('cel',97.2,(84,),1.6,60); s.hit('cel',97.5,(88,),1.4,54)
    s.render('m1'); f=Fx(E); w=f.whoosh
    f.boom(.05,.25); f.spark(3.2); f.spark(6.4,.05); w(6.3,.2)
    for t in (16.15,17.25,18.2,18.6): f.pop(t+.12,.28,380+30*(t%3)); f.bell(t+.2,1568,.05)
    w(19.4,.25); f.boom(20.5,.35); f.thud(22.6,.15); f.boom(25.2,.3); w(28.9,.18); f.wind(37.0,42.7,.09); f.wind(42.7,54.0,.025)
    [f.scrape(43.2+i*.55,.3,.05) for i in range(5)]; [f.thud(t,.22,240) for t in (48.55,48.8,48.95)]; f.thud(57.0,.3); [f.scrape(58.9+i*.42,.28,.05) for i in range(4)]; f.thud(61.0,.18,300); [f.thud(62.25+i*.24,.2*.72**i,330) for i in range(5)]
    f.pop(67.2,.4,260); f.scrape(67.25,.5,.16); f.thud(67.25,.25); f.boom(77.95,.45); w(80.1,.4); f.wind(80.2,98,.018); f.thud(83.9,.25); f.spark(84.8,.08); f.pop(87.45,.3); f.pop(88.5,.3,460); w(89.1,.5,.7); f.spark(89.3,.1); f.boom(89.15,.4); f.scrape(92.3,.45,.09); f.spark(92.95,.09); f.spark(96.95,.05); f.save('x1.wav')
def film2():
    E=95.0; s=Song(E,0)
    s.sec(0,4.65,['C','F'],1.1625,.95,pluck='pizz',mel='marim',bass='bass'); s.sec(4.65,8.05,['C','Am'],1.7,.75,pluck='uke',mel='marim'); s.hit('pizz',8.35,(48,),.3,90); s.sec(8.9,16.1,['Am','F','C','G'],1.8,.65,pluck='pizz',mel='clar')
    s.sec(16.1,22.75,'a',1.6625,.95,pluck='uke',mel='flute',pad='str',bass='bass',shaker=70); s.hit('slow',22.8,(45,52,57,60),2.0,52); s.hit('bsn',22.9,(45,),1.4,60)
    s.sec(25.0,33.4,'w',2.1,.8,arp='uke',pad='str',mel='clar',bass='bass'); s.sec(33.4,40.0,'a',2.2,.72,arp='piano',pad='slow',mel='vib',bass='bass')
    s.sec(40.0,45.9,['C','G','C','G'],.9833,.95,pluck='pizz',bass='bsn'); s.hit('pizz',45.95,(48,),.3,90); s.hit('bsn',49.4,(48,),.25,86); s.hit('bsn',49.7,(43,),.5,86)
    s.sec(50.2,53.8,['F','G'],1.8,.55,arp='harp',pad='slow'); s.sec(53.8,61.1,'m',1.825,.5,block='piano',pad='slow'); s.hit('piano',61.2,(41,53,56,60),2.9,54); s.hit('slow',61.2,(41,48,56,60),2.9,50); s.hit('piano',62.8,(68,),1.4,44)
    s.sec(64.1,72.1,'w',2.0,.68,arp='piano',pad='str',mel='flute',bass='bass'); s.sec(72.1,81.5,'a',1.5667,1.0,arp='uke',pad='str',mel='horn',bass='bass',shaker=70); s.hit('drum',78.5,(49,),2,50); [s.note('timp',t,43,.8,v) for t,v in ((76.3,80),(78.5,90),(80.0,70))]
    s.sec(81.6,83.8,['F'],2.2,.55,pad='slow'); s.sec(83.8,91.0,['F','G','Am','F'],1.8,.62,arp='piano',pad='slow',mel='vib',th='m'); s.hit('pizz',91.0,(55,),.3,60); s.sec(92.3,94.0,['C','G'],.85,1.1,pluck='uke',mel='glock',pad='str',shaker=70); s.hit('piano',94.0,(36,48,60,64,67,72),1,84); s.hit('str',94.0,(48,55,60,64),1,72); s.hit('drum',92.3,(49,),2,64)
    s.render('m2'); f=Fx(E); w=f.whoosh
    f.boom(.02,.2); w(2.65,.25); w(4.65,.15); f.pop(8.6,.2); f.bell(12.3,2093,.09); f.bell(12.5,2637,.06); w(16.1,.2); w(18.5,.3); w(19.45,.3); w(20.45,.3); f.boom(22.8,.2); f.pop(27.6,.18); f.thud(27.3,.15); w(33.4,.2); f.spark(34.0,.06)
    [w(t,.28,.3) for t in (40.0,41.05,41.95,43.0,43.95,44.8)]; [f.pop(t,.25,320) for t in (41.1,42.0,44.0,44.85)]; f.boom(47.6,.3); f.scrape(54.4,.4,.05); f.boom(61.15,.4); w(64.1,.12); w(72.1,.3); w(74.6,.35); w(76.3,.35); [f.thud(78.5+.3+i*.19+.52,.3,150+12*i) for i in range(7)]; [w(78.5+.3+i*.19+.3,.12,.25) for i in range(7)]; w(81.5,.3); f.boom(83.8,.25); f.spark(83.9,.05); f.spark(89.7,.04); w(92.3,.4); f.spark(92.35,.09); f.save('x2.wav')
if __name__=='__main__' and len(sys.argv)<2: film1(); film2()
