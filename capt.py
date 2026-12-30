"""python3 capt.py N framesdir out.mp4 [first last]  -> adds word captions, one word at a time"""
import sys, json, re, difflib, subprocess, numpy as np, cv2, os
from PIL import Image, ImageDraw, ImageFont
H=os.path.dirname(os.path.abspath(__file__)); FPS=30
KEY={'12':"dollar|every single day|took it|worst thing|milo|new kid|monday|seat|rich|one dollar|paid|tuesday|two dollars|wednesday|three|never|smiled|best part|thursday|pouring rain|school bus|window|walking|wait|driver|bus money|pocket|all|leaving|subscribe|save|like|stop|the bus|ran|puddle|biggest|face|tell|shoes|nobody|not even|everything|free|always|walked home|both of us|stopped|sign|every single seat|saved for milo|new girl|gave it back",'10':"snowman|one step|closer|window|built him|big tree|mailbox|bike|no footprints|one long line|wind|look at you|flashlight|midnight|curtain|right|glass|screamed|hand|tiny|red|mitten|give it back|every night|warm|melting|knew that|came anyway|subscribe|save him|like|snow|opened|ran|only place|freezer|peas|pizza|frank|carrots|ice cream|one red mitten|other one",'11':"nobody|janitor's name|every single one|sir|friday|notebook|bucket|my name|scared|dark hallway|one light on|froze|always|broken|lily|apple|max|chair|falls|twins|roof|ladder|different kid|four hundred|last page|last day|fuss|albert|today|door|subscribe|save|like|turn around|ran|every single classroom|one word|hat|box|corner|whole hallway|full|nobody|all together|keys|new page|everybody|our turn",'4':'stopped|one step|line|every single|dog|last|fourth|finish|slow|sam|legs|never|everybody|nobody|won|medal|together|waiting|waited|first|fell|cried|step|fastest|race|before','5':'locker zero|everything|ever lost|zero|never|lost|sock|two|huge|store|bus|beach|couch|dog|sorry|umbrellas|mittens|tooth|teddy|bracelet|best friend|one thing|gone|door|friend|jake|max|closed|forever|found','6':"ignored everyone|why|theo|nothing|rude|loudest|except theo|drawing|hear|couldn't|didn't even|friend|pizza|thank|hands|us|every single one|nobody|silent|whole room|clap|smiled|never|everybody|alarm|loud",'7':'worst|whole world|nobody|poppy|six|one coin|name|so|salty|wow|good|flower pot|whole thing|salt|ice cream|longer|grow|poppy|baker|bakery|birds|giant|thirsty|warn|bike|puppy|castle|big bag|secret ingredient|sugar','8':'monster|me|scared|squeak|flashlight|green eyes|screamed|quiet|eat me|you|fluffy|pillow|my pillow|gus|humans|flat teeth|broccoli|baths|on purpose|one foot|hot|chewed|closet|you|shadow|horns|yellow eyes|way|bedtime|mom|high five','3':"stole|hot sauce|worst mistake|rocco|biggest kid|nobody|walked away|monday|tuesday|wednesday|hottest|entire bottle|face|alone|didn't eat|carefully|who|tiny|sandwich day|smiled|always|nothing|stealing|dinner|ran|whole thing|one bite|red|flowers|chair|followed me|too much|three|lily|twins|everybody|note|promise",'1':'except me|empty|one short|okay|shaking|forget|horse|midnight|terrible|laughed|nobody|sixty|third|light|giant|every single box|town','2':'lost|every single|why|shoe|Biscuit|home|nobody|pancakes|two|stories|bad|early|friend|lonely|sir|everybody|whole town|one|feet|eyes|more|knew|found'}
def words(n):
    s=re.sub(r'\[.*?\]','',open(f'{H}/s{n}.txt').read()); T=[w for w in s.replace('...','… ').split() if re.search(r'\w',w)]
    W=json.load(open(f'{H}/w{n}.json')); k=lambda x: re.sub(r"[^a-z0-9']",'',x.lower().replace('’',"'")); a=[k(x) for x in T]; b=[k(x[0]) for x in W]; out=[]
    for tag,i1,i2,j1,j2 in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes():
        if tag=='equal' or (tag=='replace' and i2-i1==j2-j1): out+=[[T[i],W[j][1],W[j][2]] for i,j in zip(range(i1,i2),range(j1,j2))]
        elif tag in('replace','delete'):
            t0=W[j1][1] if j1<j2 else (W[j1-1][2] if j1 else 0); t1=W[j2-1][2] if j1<j2 else (W[j2][1] if j2<len(W) else t0+.3); m=i2-i1; out+=[[T[i1+q],t0+(t1-t0)*q/m,t0+(t1-t0)*(q+1)/m] for q in range(m)]; print('fix',T[i1:i2],W[j1:j2])
    for i in range(len(out)-1):
        g=out[i+1][1]-out[i][2]; out[i][2]=out[i+1][1] if g<.35 else out[i][2]+.22
    for i in range(1,len(out)):          # nothing flashes by faster than 0.13 s
        if out[i-1][2]-out[i-1][1]<.13: out[i-1][2]=out[i-1][1]+.13; out[i][1]=max(out[i][1],out[i-1][2]); out[i][2]=max(out[i][2],out[i][1]+.06)
    return out
def sprite(t,yel,size=132):
    t=re.sub(r'[“”".,…]','',t).strip(); f=ImageFont.truetype(f'{H}/Poppins-Bold.ttf',size); 
    while f.getlength(t)>860: size-=4; f=ImageFont.truetype(f'{H}/Poppins-Bold.ttf',size)
    w=int(f.getlength(t))+80; h=int(size*1.75); im=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(im); d.text((w/2+3,h/2+8),t,font=f,fill=(0,0,0,150),anchor='mm',stroke_width=17,stroke_fill=(0,0,0,150)); d.text((w/2,h/2),t,font=f,fill=(255,214,46,255) if yel else (255,255,255,255),anchor='mm',stroke_width=15,stroke_fill=(12,10,14,255)); return np.array(im)
def keyset(n,W):
    ks=set(); K=[x.lower().split() for x in KEY[str(n)].split('|')]; c=[re.sub(r"[^a-z']",'',w[0].lower()) for w in W]
    for i in range(len(c)):
        for k in K:
            if c[i:i+len(k)]==k: ks.update(range(i,i+len(k)))
    return ks
class Cap:
    def __init__(s,n): s.W=words(n); s.k=keyset(n,s.W)|{i for i,w in enumerate(s.W) if w[0] in('HER','YOUR')}; s.c={}
    def draw(s,img,t,sc=1.):
        i=next((i for i,w in enumerate(s.W) if w[1]-.03<=t<w[2]-.03),None)
        if i is None: return img
        if i not in s.c: s.c[i]=sprite(s.W[i][0],i in s.k)
        a=t-s.W[i][1]+.03; z=(.72+.40*min(1,a/.07) if a<.07 else 1.12-.12*min(1,(a-.07)/.07))*sc*img.shape[1]/1080
        sp=cv2.resize(s.c[i],None,fx=z,fy=z,interpolation=cv2.INTER_AREA if z<1 else cv2.INTER_LINEAR); h,w=sp.shape[:2]; x=(img.shape[1]-w)//2; y=int(img.shape[0]*.70)-h//2; x0=max(0,x); sp=sp[:,x0-x:x0-x+img.shape[1]-x0]; w=sp.shape[1]
        r=img[y:y+h,x0:x0+w].astype(np.float32); al=sp[...,3:4].astype(np.float32)/255; img[y:y+h,x0:x0+w]=(r*(1-al)+sp[...,:3]*al).astype(np.uint8); return img
_X={}
def extra(n,img,t):
    """film 12: a line to share, over the last picture"""
    if n!='12' or not 110.15<=t: return img
    if 'p' not in _X:
        f=ImageFont.truetype(f'{H}/Poppins-Bold.ttf',50); L=['Send this to someone','who saved you a seat']; w,h=720,176; im=Image.new('RGBA',(w+40,h+40),(0,0,0,0)); d=ImageDraw.Draw(im); d.rounded_rectangle((20,26,w+20,h+26),44,fill=(0,0,0,90)); d.rounded_rectangle((20,18,w+20,h+18),44,fill=(255,255,255,255)); [d.text((w/2+20,64+i*66),x,font=f,fill=(24,22,28,255) if i==0 else (229,72,61,255),anchor='mm') for i,x in enumerate(L)]; _X['p']=np.array(im)
    a=(t-110.15)/.18; z=(.6+.45*min(1,a) if a<1 else max(1.,1.05-.25*(a-1)))*img.shape[1]/1080; sp=cv2.resize(_X['p'],None,fx=z,fy=z,interpolation=cv2.INTER_AREA); h,w=sp.shape[:2]; x=(img.shape[1]-w)//2; y=int(img.shape[0]*.185)-h//2; r=img[y:y+h,x:x+w].astype(np.float32); al=sp[...,3:4].astype(np.float32)/255; img[y:y+h,x:x+w]=(r*(1-al)+sp[...,:3]*al).astype(np.uint8); return img
if __name__=='__main__':
    n,d,out=sys.argv[1:4]; C=Cap(n); N=len([f for f in os.listdir(d) if f.endswith('.jpg')]); p=None
    for i in range(N):
        im=cv2.cvtColor(cv2.imread(f'{d}/{i:05d}.jpg'),cv2.COLOR_BGR2RGB); im=C.draw(im,i/FPS); im=extra(n,im,i/FPS)
        if p is None: p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{im.shape[1]}x{im.shape[0]}','-r',str(FPS),'-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','medium','-crf','18','-maxrate','7M','-bufsize','14M','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart',out],stdin=subprocess.PIPE)
        p.stdin.write(im.tobytes())
    p.stdin.close(); print(p.wait(),N)
