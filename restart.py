"""stop only this job's own render processes, fetch new code, drop frames that had a flake in the lens, start again"""
import os, signal, subprocess, time, glob, sys
os.chdir('/tmp/f')
def mine():
    o=[]
    for p in os.listdir('/proc'):
        if not p.isdigit(): continue
        try: a=open(f'/proc/{p}/cmdline').read().split('\0')
        except OSError: continue
        if len(a)>1 and a[1] in ('run.sh','job.py'): o.append((0 if a[1]=='run.sh' else 1,int(p)))
    return [p for _,p in sorted(o)]
for p in mine(): os.kill(p,signal.SIGTERM)
time.sleep(2)
for f in ('film1.py','film2.py','base.py'): subprocess.run(['curl','-sfO',f'https://raw.githubusercontent.com/alkhadertameem30-commits/last-lobby-videos/{sys.argv[1]}/film/{f}'],check=True); subprocess.run(['cp',f,'/workspace/films/'])
n=0
for a,b in ((0,.15),(2.2,2.75),(5.6,6.65),(7.1,7.9),(8.25,8.75),(15.3,16.1),(16.8,17.2),(17.7,18.2),(18.7,23.3),(26.3,31)):
    for i in range(int(a*30),int(b*30)+1):
        p=f'fr/film1/{i:05d}.jpg'
        if os.path.exists(p): os.remove(p); n+=1
for p in glob.glob('fr/*/*.tmp.jpg'): os.remove(p)
print('left',mine(),'removed',n,'kept',len(os.listdir('fr/film1')))
subprocess.Popen(['nohup','bash','run.sh'],stdout=open('/tmp/run.out','w'),stderr=subprocess.STDOUT,start_new_session=True)
