import sys, importlib, time
m=importlib.import_module(sys.argv[1]); w,h=map(int,sys.argv[2].split('x')); eng=sys.argv[3]; smp=int(sys.argv[4]); out=sys.argv[5]
t=time.time(); S=m.make(w,h); S.engine(eng,smp); print('build',round(time.time()-t,1),flush=True)
ts=[float(x) for x in sys.argv[6:]] if len(sys.argv)>6 else [a+(b-a)*.6 for a,b in zip([x[0] for x in S.shots],[x[0] for x in S.shots][1:]+[S.end])]
import os
for g in ts:
    if g<float(os.environ.get('FROM',0)): continue
    t=time.time(); S.render(g,f'{out}/{sys.argv[1]}_{g:06.2f}.jpg'); print(g,round(time.time()-t,1),flush=True)
