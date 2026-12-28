"""long voice: words -> script times, then real silence is put in at the quiet places. python longpad.py v0.mp3 w0.json out.mp3 suncue.json"""
import sys,json,subprocess,re,os,numpy as np
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/../town'); from align import load
SR=48000; v,w,out,cueo=sys.argv[1:5]
S,miss=load(H+'/long.txt',w); print(len(S),'words',miss,'guessed')
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',v,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).copy()
N=[re.sub(r"[^a-z0-9']",'',a[0].lower().replace('’',"'")) for a in S]
# (words before the pause, which one, seconds)
P=[('press it',0,.3),('click',0,.7),('nobody knows',0,.7),('hundred days',0,.6),('ever coming back',0,1.0),('forty minutes',0,.4),('town is very very',0,1.5),('dark',0,3.2),('there are stars',0,1.6),('shining on it',0,.4),('answer for that',0,1.2),('little while',0,.9),('minus eighteen celsius',0,.4),('is growing',0,.4),('it ate one',0,.5),('little bit thinner',0,.8),('was fire',0,1.4),('from the river',0,.8),('the river froze',0,1.0),("it's really dark",0,1.5),
('town is very very',1,2.6),('gave him a scarf',0,.6),('163',0,1.0),('four more days',0,.9),('was warm',0,.9),('three hundred fires',1,.5),('just have one',0,1.1),('soup in them',0,.4),('four toilets',0,.5),('about the toilets',0,.6),('it worked',0,.3),('olsen snores',1,1.2),('nineteen steps',0,.6),('was so happy',0,1.0),("who didn't come",0,.4),("that it's morning",0,.6),('hear my bell',0,1.0),('rang that bell',0,2.4),('good morning',0,.8),('night walter',0,.5),('two times',1,.8),('night nina',0,.9),
('blink blink',3,2.4),('and nothing',1,1.2),('blink blink',4,1.6),('nothing',4,1.2),("that you can't",0,.3),("i'll wait",0,3.6),('he felt that',0,.8),('make that walk',0,.9),('very slowly',0,.3),('penguins',0,.9),('all of them can',0,1.4),('fluffy animal',0,1.6),('minutes',7,.0),('into the middle',0,.8),('the tower',3,1.8),('frozen solid',0,1.4),('small lamp',0,.5),("eight o'clock",1,1.6),('heaters around him',0,1.4),('walking back',0,1.2),('time is it',0,.6),("missed eight o'clock",0,1.2),('popsicles home',0,1.2),('to the stairs',1,.8),
('see oscar through it',0,.4),('ever coming back',1,.4),("everybody's here",0,2.6),('one hundred',4,.3),('this is the switch',0,.4),('click',1,1.4),('nothing happens',1,.5),('twenty seconds',2,.7),('just in case',0,.7),('six minutes',0,.6),('four minutes',0,.4),('two minutes',0,.7),("nine o'clock",1,4.2),('orange line',0,2.8),('got bigger',0,2.8),('closed their eyes',0,.8),('on their faces',0,2.2),('nice suit',0,.4),('drip',0,.3),('drip',1,.5),('bright',0,.8),('everybody crying',0,1.2),('they went home',0,1.0),('really really quiet',0,.8),("couldn't sleep",0,.3),('of the gym',0,1.5),('already snoring',0,1.0),('lamp blinked two times',0,2.2),('gravity',0,.4)]
n_=lambda s:[re.sub(r"[^a-z0-9']",'',q) for q in s.lower().split()]
rms=np.sqrt(np.convolve(x*x,np.ones(720)/720,'same')); C=[]; F_=float(os.environ.get('F','.54'))
for p,k,d in P:
    q=n_(p); c=[i for i in range(len(N)) if N[i:i+len(q)]==q]
    if len(c)<=k: print('NOT FOUND',p,k,len(c)); continue
    if d<=0: continue
    j=c[k]+len(q)-1; a=S[j][2]; b=S[j+1][1] if j+1<len(S) else len(x)/SR
    lo,hi=int((S[j][1]+.08)*SR),int((max(a,b)+.12)*SR); z=rms[lo:hi]; th=max(z.min()*1.5,.0028); g=(z<th).astype(np.int8); e=np.flatnonzero(np.diff(np.r_[0,g,0])); L=[(e[r+1]-e[r],e[r],e[r+1]) for r in range(0,len(e),2)]; l=max(L); m=lo+int(l[1]+l[2])//2; C.append((m,d*F_,j))
    if rms[m]>.006: print('loud cut',p,round(m/SR,2),round(float(rms[m]),4))
C.sort(); o=[]; p=0; f=360
for m,d,j in C: s=x[p:m].copy(); s[-f:]*=np.linspace(1,0,f); o+=[s,np.zeros(int(d*SR),np.float32)]; p=m; x[p:p+f]*=np.linspace(0,1,f)
o.append(x[p:]); y=np.concatenate(o); tot=0; k=0; sh=np.zeros(len(S))
for m,d,j in C: sh[j+1:]+=d
R=[[a[0],round(a[1]+sh[i],2),round(a[2]+sh[i],2),a[3],a[4]] for i,a in enumerate(S)]
for i in range(len(R)-1): R[i][2]=min(R[i][2],R[i+1][1])
json.dump(R,open(cueo,'w')); print('added',round(sum(d for _,d,_ in C),1),'length',round(len(y)/SR,2),'last word',R[-1])
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-b:a','192k',out],input=y.tobytes(),check=True)
