from PIL import Image, ImageDraw, ImageFont
def T(src,out,lines,y):
    im=Image.open(src).convert('RGB'); d=ImageDraw.Draw(im)
    for t,sz,c in lines:
        f=ImageFont.truetype('Poppins-Bold.ttf',sz); d.text((546,y+12),t,font=f,fill=(0,0,0),anchor='mm',stroke_width=24,stroke_fill=(0,0,0)); d.text((540,y),t,font=f,fill=c,anchor='mm',stroke_width=20,stroke_fill=(12,10,14)); y+=int(sz*1.12)
    im.save(out,quality=90)
W=(255,255,255); Y=(255,214,46)
T('st/film1_002.70.jpg','thumb_present.jpg',[('EVERY KID',150,W),('GOT ONE…',150,W),('BUT ME',190,Y)],1330)
T('st/film2_003.60.jpg','thumb_dog.jpg',[('LOST',220,Y),('EVERY DAY?',150,W)],185)
a=Image.new('RGB',(1080,960)); [a.paste(Image.open(p).resize((540,960)),(i*540,0)) for i,p in enumerate(('thumb_present.jpg','thumb_dog.jpg'))]; a.save('sh1.jpg')
