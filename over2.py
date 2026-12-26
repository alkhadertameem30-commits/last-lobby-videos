"""python3 over.py framesdir out.mp4   |  python3 over.py framesdir - t1 t2 ...  -> word captions + big game-style lettering"""
import sys, os, re, math, subprocess, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
H=os.path.dirname(os.path.abspath(__file__)); FPS=30; END=37.0
W=[('Something',.24,.62),('is',.64,.86),('buried',.88,1.5),('under',1.6,1.96),('one',2.0,2.3),('MILLION',2.4,2.86),('cans',2.88,3.62),('And',3.88,3.99),('all',4.0,4.22),("you've",4.24,4.46),('got',4.48,4.9),('is',5.04,5.19),('a',5.2,5.35),('SHOE',5.36,5.95),
('So',6.13,6.31),('you',6.32,6.55),('CRUSH',6.56,7.2),('You',7.28,7.43),('UPGRADE',7.44,8.04),('HAMMER!',8.08,8.68),('STEAMROLLER!',8.7,9.46),('GIANT',9.5,9.98),('FIST!',10.0,10.5),('METEOR!',10.54,11.4),('BLACK',11.5,11.9),('HOLE',11.92,12.74),
('Hatch',12.8,13.18),('FIFTY',13.2,13.58),('crazy',13.6,14.06),('PETS',14.08,14.64),('The',14.68,14.79),('rarest',14.8,15.26),('one?',15.28,15.8),('One',15.92,16.22),('in',16.24,16.62),('FIVE',16.64,17.1),('MILLION',17.12,17.98),
('And',18.0,18.14),('when',18.16,18.3),('the',18.32,18.46),('very',18.48,18.78),('LAST',18.8,19.1),('can',19.12,19.34),('is',19.36,19.62),('GONE',19.72,20.2),('you',20.32,20.54),('finally',20.56,21.02),('see',21.04,21.26),("what's",21.28,21.5),('UNDERNEATH',21.52,22.42)]
P0,PD=22.42,9.0
W=W+[('And', 22.533, 22.613), ('right', 22.613, 22.827), ('NOW', 22.827, 23.327), ("it's", 23.327, 23.541), ('the', 23.541, 23.756), ('NEW', 23.756, 23.97), ('YEAR', 23.97, 24.184), ('PARTY!', 24.184, 24.827), ('BLAST', 24.827, 25.149), ('out', 25.149, 25.22), ('of a', 25.22, 25.47), ('GIANT', 25.47, 25.863), ('can', 25.863, 26.041), ('CANNON!', 26.041, 26.613), ('Light', 26.613, 26.756), ('up', 26.756, 26.863), ('the', 26.863, 26.97), ('SKY!', 26.97, 27.613), ('DOUBLE', 27.613, 27.899), ('CASH!', 27.899, 28.568), ('And', 28.673, 28.756), ('a', 28.756, 28.899), ('PARTY', 28.899, 29.184), ('PANDA', 29.184, 29.756), ('you', 29.756, 29.899), ('can', 29.899, 30.041), ('only', 30.041, 30.363), ('get', 30.363, 30.47), ('at', 30.47, 30.577), ('the', 30.577, 30.684), ('PARTY!', 30.684, 31.3)]
def rgb(h): return tuple(int(h[i:i+2],16) for i in(0,2,4))
def arr(im): return np.asarray(im).astype(np.uint8)
CC={}
def cap(t):
    if t in CC: return CC[t]
    size=132; F=f'{H}/Poppins-Bold.ttf'; f=ImageFont.truetype(F,size)
    while f.getlength(t)>860: size-=4; f=ImageFont.truetype(F,size)
    yel=t.isupper() and len(t)>1; w=int(f.getlength(t))+80; h=int(size*1.75); im=Image.new('RGBA',(w,h)); d=ImageDraw.Draw(im)
    d.text((w/2+3,h/2+8),t,font=f,fill=(0,0,0,150),anchor='mm',stroke_width=17,stroke_fill=(0,0,0,150)); d.text((w/2,h/2),t,font=f,fill=(255,214,46,255) if yel else (255,255,255,255),anchor='mm',stroke_width=14,stroke_fill=(12,10,16,255)); CC[t]=arr(im); return CC[t]
GC={}
def big(s,size,c1,c2,edge='1B0F33',rot=0,rainbow=False):
    k=(s,size,c1,c2,rot)
    if k in GC: return GC[k]
    f=ImageFont.truetype(f'{H}/LuckiestGuy.ttf',size*2); st=max(6,size//9); b=f.getbbox(s); pad=st*4+20; w,h=b[2]-b[0]+pad*2,b[3]-b[1]+pad*2; o=(pad-b[0],pad-b[1]); L=Image.new('RGBA',(w,h)); d=ImageDraw.Draw(L)
    for dy in(st*1.7,0): d.text((o[0],o[1]+dy),s,font=f,fill=rgb(edge),stroke_width=int(st*2.2),stroke_fill=rgb(edge))
    M=Image.new('L',(w,h)); ImageDraw.Draw(M).text(o,s,font=f,fill=255); hh=b[3]-b[1]
    if rainbow: hsv=np.zeros((h,w,3),np.uint8); hsv[...,0]=(np.linspace(0,179*1.0,w)).astype(np.uint8)[None]; hsv[...,1]=150; hsv[...,2]=255; gr=cv2.cvtColor(hsv,cv2.COLOR_HSV2RGB)
    else: g=np.linspace(0,1,hh)[:,None,None]; gr=np.zeros((h,w,3),np.uint8); gr[pad:pad+hh]=np.uint8(np.array(rgb(c1))*(1-g)+np.array(rgb(c2))*g)
    L.paste(Image.fromarray(gr),(0,0),M); hi=ImageChops.subtract(M,ImageChops.offset(M,0,st)); L.paste(Image.new('RGBA',(w,h),(255,255,255,255)),(0,0),hi.point(lambda v:int(v*.75)))
    if rot: L=L.rotate(rot,resample=Image.BICUBIC,expand=True)
    GC[k]=arr(L.resize((L.width//2,L.height//2),Image.LANCZOS))
    if len(GC)>400: GC.pop(next(iter(GC)))
    return GC[k]
def pill(txt,size,c1,c2,fill,line,pw=52,ph=26):
    k=('p',txt,size,fill)
    if k in GC: return GC[k]
    t=big(txt,size,c1,c2); h,w=t.shape[:2]; im=Image.new('RGBA',(w+pw*2,h+ph*2)); S=Image.new('RGBA',(im.width*2,im.height*2)); d=ImageDraw.Draw(S); r=S.height//2-10; d.rounded_rectangle((8,18,S.width-8,S.height-2),r,fill=rgb('1B0F33')); d.rounded_rectangle((8,4,S.width-8,S.height-18),r,fill=rgb(fill),outline=rgb(line),width=12); im=S.resize(im.size,Image.LANCZOS); im.alpha_composite(Image.fromarray(t),(pw,ph-5)); GC[k]=arr(im); return GC[k]
def paste(img,sp,cx,cy,z=1.,al=1.):
    k=img.shape[1]/1080; z*=k; cx*=k; cy*=k
    if z<=.02 or al<=0: return
    sp=cv2.resize(sp,None,fx=z,fy=z,interpolation=cv2.INTER_AREA if z<1 else cv2.INTER_LINEAR); h,w=sp.shape[:2]; x=int(cx-w/2); y=int(cy-h/2); x0,y0=max(0,x),max(0,y); x1,y1=min(img.shape[1],x+w),min(img.shape[0],y+h)
    if x1<=x0 or y1<=y0: return
    sp=sp[y0-y:y1-y,x0-x:x1-x]; r=img[y0:y1,x0:x1].astype(np.float32); a=sp[...,3:4].astype(np.float32)/255*al; img[y0:y1,x0:x1]=(r*(1-a)+sp[...,:3]*a).astype(np.uint8)
def cl(x,a=0.,b=1.): return max(a,min(b,x))
def pop(t,t0,d=.22): x=cl((t-t0)/d)-1; return max(0,1+x*x*(3.2*x+2.2)) if t>=t0 else 0
Y1,Y2='FFF27A','FF9A1F'
STEPS=[(5.40,999987),(6.60,999912),(6.88,999640),(7.16,998711),(7.46,996204),(7.66,991550),(7.84,984302),(8.0,975118),(8.34,871406),(9.0,702913),(10.02,455207),(10.86,148630)]
def left(t):
    if t>=11.5: u=cl((t-11.5)/1.15); return int(148630*(1-u)**1.5)+1
    v=1000000
    for a,b in STEPS:
        if t>=a: u=cl((t-a)/.16); v=int(v+(b-v)*u)
    return v
def flash(img,a):
    if a>0: cv2.addWeighted(img,1-a,np.full_like(img,255),a,0,img)
def draw(img,t):
    T_=t; party=P0<=t<P0+PD; t=(t-PD if t>=P0+PD else t)
    if party:
        u=T_-P0
        for a,k in((0,.9),(3.0,.8),(6.3,.7)):
            if 0<=u-a<.2: flash(img,k*(1-(u-a)/.2)**1.5)
        if .55<=u<2.45: paste(img,big('NEW YEAR',210,Y1,Y2,rot=3),540,1010,pop(u,.55)); paste(img,big('PARTY!',250,'FF9BE8','B45CFF',rot=3),540,1200,pop(u,.75)*(1+.03*math.sin(u*14))) if u>=.75 else None
        if 2.6<=u<4.25: paste(img,big('CAN CANNON',170,'FFFFFF','CFE9FF',rot=-3),540,300,pop(u,2.6))
        if 5.15<=u<6.3: paste(img,big('2X CASH!',240,'EFFFE0','6BE86B',rot=3),540,300,pop(u,5.15)*(1+.04*math.sin(u*16)))
        if 6.42<=u<PD: paste(img,big('PARTY PANDA',178,Y1,Y2,rot=2),540,250,pop(u,6.5)) if u>=6.5 else None
        if 7.35<=u<PD: paste(img,pill('ONLY UNTIL JAN 7',84,'FFFFFF','FFE9A0','F0437E','FFFFFF'),540,430,pop(u,7.35)*(1+.03*math.sin(u*9)))
        t=-9
    for a,k in((8.04,.35),(8.68,.35),(9.48,.35),(10.5,.35),(10.86,.75),(17.1,.95),(22.46,1.),(12.78,.5)): 
        if 0<=t-a<.2: flash(img,k*(1-(t-a)/.2)**1.5)
    if .5<=t<3.72:
        n=int(1000000*cl((t-.5)/.75)**2.2) if t<1.25 else 1000000; z=1+.12*max(0,1-(t-1.25)/.2) if t>=1.25 else 1; e=1-cl((t-3.58)/.12); paste(img,big(f'{n:,}',196,Y1,Y2),540,330,z*e*pop(t,.5)); paste(img,big('CANS',150,'FFFFFF','CFE9FF'),540,500,pop(t,1.25)*e)
    if 4.3<=t<12.76 or 18.05<=t<20.3:
        n=left(t) if t<13 else (1 if t<19.74 else 0); hs=[a for a,_ in STEPS]+[19.74]; b=max([max(0,1-(t-h)/.18) for h in hs if t>=h] or [0]); p=pop(t,4.3 if t<13 else 18.05)
        paste(img,pill(f'{n:,}',118,'FFFFFF','FFE9A0' if t<13 else 'FF8A8A','5A2BD8','FFFFFF'),540,330,p*(1+.1*b)); paste(img,big('CANS LEFT' if n!=1 else 'CAN LEFT',62,'FFFFFF','CFE9FF'),540,208,p)
    if 13.2<=t<14.68: paste(img,big('50 PETS!',210,Y1,Y2,rot=3),540,205,pop(t,13.2)*(1+.03*math.sin(t*14)))
    if 15.9<=t<18.0:
        s=1+.035*math.sin(t*17) if t>17.1 else 1; paste(img,big('1 IN',140,'FFFFFF','CFE9FF'),540,255,pop(t,15.92)); q=min(1,(t-16.62)/.5); n=5000000 if t>=17.1 else int(10**(1+q*5.69)); 
        if t>=16.62: paste(img,big(f'{n:,}',200 if t>=17.1 else 176,'FF9BE8','7DF0FF',rainbow=t>=17.1),540,430,s*pop(t,16.62)*(1+.25*max(0,1-(t-17.1)/.2) if t>17.1 else 1))
        if t>=17.24: paste(img,big('SECRET PET!',104,'FFFFFF','E8B8FF'),540,600,pop(t,17.24))
    if 20.9<=t<22.46: paste(img,big('???',300,Y1,Y2),540,330,pop(t,20.95)*(1+.05*math.sin(t*12)),1)
    if t>=22.5:
        b=.02*math.sin((t-22.5)*math.pi*2/.469); paste(img,big('CRUSH',250,'FFFFFF','BFE4FF',rot=3),540,270,pop(t,22.56,.26)*(1+b)); paste(img,big('1 MILLION',226,Y1,Y2,rot=3),540,500,pop(t,23.04,.26)*(1+b)); paste(img,big('CANS!',250,'FFFFFF','BFE4FF',rot=3),540,735,pop(t,23.68,.26)*(1+b))
        if t>=24.4: paste(img,pill('PLAY FREE',128,'FFFFFF','EFFFE0','22B84C','FFFFFF',70,34),540,1445,pop(t,24.42)*(1+.04*math.sin((t-24.4)*7.5))); paste(img,big('ON ROBLOX',96,'FFFFFF','FFFFFF'),540,1605,pop(t,25.2))
    t=T_; w=next((w for w in W if w[1]-.03<=t<w[2]-.03),None) if not(party and T_-P0<2.5 and T_-P0>.5) else None
    if w: a=t-w[1]+.03; z=.72+.40*min(1,a/.07) if a<.07 else 1.12-.12*min(1,(a-.07)/.07); paste(img,cap(w[0]),540,1344,z)
    return img
if __name__=='__main__':
    a,b,out=sys.argv[1:4]; ca,cb=cv2.VideoCapture(a),cv2.VideoCapture(b); n0=round(P0*FPS); n1=round(PD*FPS); p=None; test=[int(x) for x in sys.argv[4:]]; seen=[]
    for i in range(int(END*FPS)):
        c=cb if n0<=i<n0+n1 else ca; ok,im=c.read()
        if not ok: print('short',i); break
        if test and i not in test: continue
        im=cv2.cvtColor(im,cv2.COLOR_BGR2RGB); im=draw(im,i/FPS) if out!='-' else im
        if test: seen.append(cv2.resize(im,(270,480),interpolation=cv2.INTER_AREA)); continue
        if p is None: p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{im.shape[1]}x{im.shape[0]}','-r',str(FPS),'-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','fast','-crf','17','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart',out],stdin=subprocess.PIPE)
        p.stdin.write(im.tobytes())
    if test: Image.fromarray(np.hstack(seen)).save(out,quality=70)
    else: p.stdin.close(); print(p.wait())
