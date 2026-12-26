from PIL import Image, ImageDraw, ImageFont
im=Image.open('st/film3_005.62.jpg').convert('RGB'); im=im.crop((20,120,1060,1920)).resize((1109,1920),Image.LANCZOS).crop((14,0,1094,1920)); d=ImageDraw.Draw(im); y=165
for t,sz,c in (('HE STOLE',185,(255,255,255)),('MY LUNCH',185,(255,214,46))):
    f=ImageFont.truetype('Poppins-Bold.ttf',sz); d.text((546,y+12),t,font=f,fill=(0,0,0),anchor='mm',stroke_width=24,stroke_fill=(0,0,0)); d.text((540,y),t,font=f,fill=c,anchor='mm',stroke_width=20,stroke_fill=(12,10,14)); y+=int(sz*1.1)
im.save('thumb_lunch.jpg',quality=90); im.resize((540,960)).save('q1.jpg')
