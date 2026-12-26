import sys,glob
from PIL import Image, ImageDraw
f=sorted(glob.glob(sys.argv[1])); n=int(sys.argv[3]); s=int(sys.argv[4]) if len(sys.argv)>4 else 0; f=f[s:s+n*int(sys.argv[5] if len(sys.argv)>5 else 3)]
W,H=Image.open(f[0]).size; r=(len(f)+n-1)//n; A=Image.new('RGB',(W*n,H*r))
for i,p in enumerate(f): A.paste(Image.open(p),(i%n*W,i//n*H)); ImageDraw.Draw(A).text((i%n*W+5,i//n*H+5),p.split('_')[-1][:6],fill=(255,0,255))
A.save(sys.argv[2],quality=88)
