from PIL import Image, ImageDraw, ImageFont
T={'4':(450,('ONE STEP',185),('AWAY',185)),'5':(165,('LOCKER',200),('ZERO',200)),'6':(165,('HE IGNORED',160),('EVERYONE',185)),'7':(165,('THE WORST',165),('LEMONADE',185)),'8':(165,("HE'S SCARED",150),('OF ME',200))}
for n,(y,*L) in T.items():
    im=Image.open(f'st/t{n}_1080.jpg').convert('RGB'); d=ImageDraw.Draw(im)
    for (t,sz),c in zip(L,((255,255,255),(255,214,46))):
        f=ImageFont.truetype('Poppins-Bold.ttf',sz)
        while f.getlength(t)>970: sz-=4; f=ImageFont.truetype('Poppins-Bold.ttf',sz)
        d.text((546,y+12),t,font=f,fill=(0,0,0),anchor='mm',stroke_width=24,stroke_fill=(0,0,0)); d.text((540,y),t,font=f,fill=c,anchor='mm',stroke_width=20,stroke_fill=(12,10,14)); y+=205
    im.save(f'st/thumb_{n}.jpg',quality=90)
I=[Image.open(f'st/thumb_{n}.jpg').resize((432,768)) for n in '45678']; o=Image.new('RGB',(432*5,768)); [o.paste(x,(432*i,0)) for i,x in enumerate(I)]; o.save('q1.jpg')
