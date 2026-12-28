import sys
from PIL import Image, ImageDraw, ImageFont
T={'10':('fr/film10/01098.jpg',170,('ONE STEP',190),('CLOSER',215)),'11':('fr/film11/02300.jpg',165,('NOBODY KNEW',160),('HIS NAME',200))}
for n in sys.argv[1:]:
    p,y,*L=T[n]; im=Image.open(p).convert('RGB'); d=ImageDraw.Draw(im)
    for (t,sz),c in zip(L,((255,255,255),(255,214,46))):
        f=ImageFont.truetype('Poppins-Bold.ttf',sz)
        while f.getlength(t)>970: sz-=4; f=ImageFont.truetype('Poppins-Bold.ttf',sz)
        d.text((546,y+12),t,font=f,fill=(0,0,0),anchor='mm',stroke_width=24,stroke_fill=(0,0,0)); d.text((540,y),t,font=f,fill=c,anchor='mm',stroke_width=20,stroke_fill=(12,10,14)); y+=205
    im.save(f'pk2/thumb_{n}.jpg',quality=90)
