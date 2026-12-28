"""The people of Maplewick: looks, props, poses. Every clip is drawn from the town camera (AZ -118, EL 37)."""
import sys, os, math, random
sys.path.insert(0, os.environ.get('FILM', '/home/claude/film')); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base import *
import actors
from PIL import Image, ImageDraw
pi = math.pi
GREEN = '#93c95f'
ZE = ['open', 'closed', 'wide', 'sad', 'happy', 'left', 'right', 'down']; ZM = ['flat', 'aa', 'o', 'smile', 'talk', 'bite', 'sad', 'tooth']
def zatlas():
    A = os.path.join(HERE, 'zf_eyes.png'); B_ = os.path.join(HERE, 'zf_mouth.png')
    if os.path.exists(A) and os.path.exists(B_): return A, B_
    S = 2; C = 512; K = (38, 44, 28, 255); W = (255, 253, 235, 255); L = (108, 152, 66, 255)
    def eye(d, x, y, r, p, look, lid):
        d.ellipse([v*S for v in (x-r-8, y-r-8, x+r+8, y+r+8)], fill=(86, 116, 58, 255)); d.ellipse([v*S for v in (x-r, y-r, x+r, y+r)], fill=W, outline=K, width=9*S)
        a, b = x+look[0]*r*.42, y+look[1]*r*.42; d.ellipse([v*S for v in (a-p, b-p, a+p, b+p)], fill=K); d.ellipse([v*S for v in (a+p*.05, b-p*.6, a+p*.55, b-p*.1)], fill=(255, 255, 255, 255))
        if lid: d.chord([v*S for v in (x-r-6, y-r-6, x+r+6, y+r+6)], 180+14, 360-14, fill=L, outline=K, width=9*S)
    def fe(k):
        def f(d):
            for i, (x, r) in enumerate(((122, 82), (388, 66))):
                y = 296
                if k == 'closed': d.arc([v*S for v in (x-r*.8, y-34, x+r*.8, y+40)], 10, 170, fill=K, width=16*S); continue
                if k == 'happy': d.arc([v*S for v in (x-r*.8, y-30, x+r*.8, y+70)], 195, 345, fill=K, width=20*S); continue
                lk = dict(left=(-1, .1), right=(1, .1), down=(0, .9), sad=(0, .5)).get(k, ((.25, .15), (-.25, .15))[i]); eye(d, x, y, r*(1.12 if k == 'wide' else 1), r*(.30 if k == 'wide' else .38), lk, k in ('open', 'left', 'right', 'down', 'sad'))
        return f
    def fm(k):
        def f(d):
            R = (92, 40, 44, 255); T = (255, 252, 230, 255)
            if k == 'flat': d.line([v*S for v in (196, 250, 230, 238, 262, 252, 296, 240, 322, 250)], fill=K, width=14*S, joint='curve'); d.rectangle([v*S for v in (236, 246, 256, 272)], fill=T, outline=K, width=5*S)
            if k in ('aa', 'talk'): h = 318 if k == 'aa' else 286; d.rounded_rectangle([v*S for v in (190, 214, 326, h)], 40*S, fill=R, outline=K, width=10*S); d.rectangle([v*S for v in (218, 219, 242, 244)], fill=T); d.rectangle([v*S for v in (276, h-30, 298, h-6)], fill=T)
            if k == 'o': d.ellipse([v*S for v in (222, 210, 292, 288)], fill=R, outline=K, width=10*S)
            if k == 'smile': d.arc([v*S for v in (182, 150, 332, 272)], 22, 158, fill=K, width=15*S); d.rectangle([v*S for v in (232, 262, 252, 286)], fill=T, outline=K, width=5*S)
            if k == 'bite': d.rounded_rectangle([v*S for v in (204, 222, 310, 266)], 20*S, fill=T, outline=K, width=10*S); [d.line([v*S for v in (x, 224, x, 264)], fill=K, width=5*S) for x in (230, 257, 284)]
            if k == 'sad': d.arc([v*S for v in (196, 236, 316, 336)], 205, 335, fill=K, width=14*S)
            if k == 'tooth': d.chord([v*S for v in (184, 150, 328, 304)], 0, 180, fill=R, outline=K, width=10*S); d.rectangle([v*S for v in (214, 230, 238, 254)], fill=T); d.rectangle([v*S for v in (270, 230, 292, 250)], fill=T)
        return f
    for names, fn, p in ((ZE, fe, A), (ZM, fm, B_)):
        I = Image.new('RGBA', (C*8, C), (60, 70, 40, 0))
        for i, k in enumerate(names): im = Image.new('RGBA', (C*S, C*S), (60, 70, 40, 0)); fn(k)(ImageDraw.Draw(im)); I.paste(im.resize((C, C), Image.LANCZOS), (i*C, 0))
        I.save(p)
    return A, B_
class Z(Actor):
    """zombie: green skin, silly eyes"""
    def __init__(s, name, **k):
        old = dict(actors._FM); actors._FM.clear(); a, b = zatlas(); actors._FM['e'] = face_mat(a, 'e'); actors._FM['m'] = face_mat(b, 'm'); k['skin'] = k.pop('zskin', GREEN); super().__init__(name, **k); actors._FM.clear(); actors._FM.update(old)
        for o in s.head.children:
            if o.name.startswith('ck'): show(o, False)
    def face(s, e=None, m=None, brow=0., bz=0.):
        if e is not None: s.eq['e'] = float(ZE.index(e)); s.eq.update_tag()
        if m is not None: s.mq['m'] = float(ZM.index(m)); s.mq.update_tag()
        for q, b in zip((-1, 1), s.br): b.rotation_euler = (0, q*(brow-.18), 0); b.location.z = .62+bz
        return s
# ------------------------------------------------ props (origin where the hand holds them)
def roll():
    B = Batch('roll'); m = plain('#d9924a', .7, grain=.2); d = plain('#8a4a1e', .5); w = plain('#fff6e6', .35); B.cyl(m, (0, 0, .10), .27, .2, n=30, bevel=.05)
    for i in range(46): a = i*.36; r = .24*(1-i/52); B.ball(d, (r*math.cos(a), r*math.sin(a), .205), .024, sub=1)
    [B.ball(w, (.13*math.cos(i*1.3), .13*math.sin(i*1.3), .215), .07, (1.2, .8, .35), sub=2) for i in range(5)]; return B.done()
def loaf(c='#c9853e'):
    B = Batch('loaf'); m = plain(c, .75, grain=.25); B.box(m, (0, 0, .13), (.62, .3, .26), bevel=.11, seg=5); [B.box(plain('#eec07c', .8), (x, 0, .262), (.05, .22, .02), (0, 0, .4), bevel=.008) for x in (-.17, 0, .17)]; return B.done()
def letter(col='#fffdf4', st=True):
    B = Batch('let'); B.box(plain(col, .8), (0, 0, 0), (.46, .025, .32), bevel=.004); B.box(plain('#e0483e', .6), (.16, -.015, .09), (.08, .012, .09), bevel=.002) if st else None; [B.box(plain('#5a6070', .8), (-.05, -.015, z), (w, .008, .018), bevel=0) for w, z in ((.22, .02), (.17, -.04))]; return B.done()
def button(c='#e8455a', s=1.):
    B = Batch('btn'); m = plain(c, .3); B.cyl(m, (0, 0, 0), .16*s, .05*s, n=32, bevel=.015*s); B.cyl(plain('#b52f44', .4), (0, 0, .02*s), .115*s, .02*s, n=32); [B.cyl(plain('#4a1520', .6), (x*.04*s, y*.04*s, .031*s), .018*s, .02*s, n=12) for x in (-1, 1) for y in (-1, 1)]; return B.done()
def glassyr(h='#dff2fa', a=.22):
    k = ('glr', h, a)
    if k not in MATS: n = N('glr'+h); n.b.inputs['Base Color'].default_value = hexc(h); n.b.inputs['Alpha'].default_value = a; n.rough(.05); MATS[k] = n.m
    return MATS[k]
def flask(c='#8fe06a'):
    B = Batch('flk'); g = plain(c, .15, emit=1.); B.lathe(g, [(0, .02), (.19, .02), (.2, .06), (.10, .27), (0, .27)], n=28); w = glassyr('#eaf6fc', .35); B.lathe(w, [(.21, .0), (.215, .05), (.075, .36), (.075, .52), (.10, .54)], n=28); return B.done()
def can(c='#d8433a', t='BEANS'):
    B = Batch('can'); B.cyl(plain('#c3ccd4', .3, .8), (0, 0, .17), .13, .34, n=26, bevel=.01); B.cyl(plain(c, .5), (0, 0, .17), .133, .24, n=26); B.cyl(plain('#fff3df', .6), (0, 0, .17), .135, .10, n=26); return B.done()
def sack():
    B = Batch('sack'); m = plain('#eadfc6', .95, grain=.5); B.box(m, (0, 0, .33), (.72, .46, .68), bevel=.15, seg=5); B.box(plain('#c9473e', .8), (0, -.232, .36), (.4, .02, .26), bevel=.01); B.box(m, (0, 0, .68), (.5, .2, .14), bevel=.05, seg=3); return B.done()
def bag():
    """mail bag, sits on the hip with a strap over the shoulder"""
    B = Batch('bag'); m = plain('#9a6237', .7, grain=.3); d = plain('#6b4020', .7); B.box(m, (.62, -.02, -.12), (.30, .72, .62), bevel=.07, seg=3); B.box(d, (.70, -.02, .06), (.20, .76, .30), bevel=.05, seg=3); B.box(plain('#e9b93c', .3, .8), (.81, -.02, -.02), (.03, .12, .10), bevel=.01)
    [B.box(plain('#fffdf4', .8), (.60, y, .24), (.03, .3, .22), (0, 0, .2), bevel=.003) for y in (-.18, .02, .2)]; B.box(d, (0, -.29, .52), (1.22, .035, .10), (0, .72, 0), bevel=.01); B.box(d, (0, .29, .52), (1.22, .035, .10), (0, .72, 0), bevel=.01); return B.done()
def phone(): B = Batch('ph'); k = plain('#22252c', .4); B.box(k, (0, 0, 0), (.10, .10, .40), bevel=.03, seg=3); [B.box(k, (0, -.06, z), (.15, .14, .14), bevel=.04, seg=3) for z in (-.17, .17)]; return B.done()
def wcan(): B = Batch('wc'); m = plain('#4f9ac9', .35, .3); B.cyl(m, (0, 0, -.18), .20, .34, n=24); B.cyl(m, (0, -.34, -.08), .04, .46, (1.0, 0, 0), n=12); B.cyl(m, (0, -.55, .06), .09, .05, (1.0, 0, 0), n=16); [B.box(m, (0, .05+.12*i, .08), (.04, .04, .16)) for i in (-1, 1)]; B.box(m, (0, .05, .16), (.05, .3, .04), bevel=.01); return B.done()
def book(): B = Batch('bk'); B.box(plain('#3f7fc4', .6), (0, 0, 0), (.42, .08, .52), bevel=.015); B.box(plain('#fffdf4', .8), (.015, 0, 0), (.40, .06, .48), bevel=.005); return B.done()
def sandw(): B = Batch('sw'); b = plain('#e3b06a', .8, grain=.2); B.box(b, (0, 0, .0), (.42, .34, .09), bevel=.03, seg=3); B.box(plain('#7fc45a', .7), (0, 0, .06), (.46, .38, .03), bevel=.01); B.box(plain('#ffcf4a', .6), (0, 0, .085), (.44, .36, .03), bevel=.008); B.box(b, (0, 0, .14), (.42, .34, .09), bevel=.03, seg=3); return B.done()
def lunch(): B = Batch('lb'); m = plain('#e8455a', .35); B.box(m, (0, 0, -.2), (.5, .22, .34), bevel=.05, seg=3); B.box(plain('#ffd34d', .5), (0, -.115, -.2), (.2, .01, .16), bevel=0); B.box(plain('#33363d', .5), (0, 0, .0), (.22, .05, .05), bevel=.02); return B.done()
def leash(): B = Batch('lsh'); m = plain('#d8353f', .6); B.cyl(m, (0, -.62, -.38), .022, 1.45, (2.12, 0, 0), n=8); B.lathe(m, [(.13+.02*math.cos(a), .02*math.sin(a)) for a in [i*pi/3 for i in range(7)]], (0, -1.32, -.76), n=18, rot=(.9, 0, 0)); return B.done()
def broom(): B = Batch('brm'); B.cyl(wood('#9a6b3f'), (0, 0, 0), .035, 2.2, n=10); B.box(plain('#e3b53a', .9, grain=.6), (0, 0, -1.2), (.42, .16, .36), bevel=.04); return B.done()
def pie(c='#c9324a'): B = Batch('pie'); B.cyl(plain('#d99a4a', .75, grain=.2), (0, 0, .08), .3, .16, r2=.35, n=28); B.cyl(plain(c, .4), (0, 0, .165), .28, .03, n=28); [B.box(plain('#e9b868', .75), (0, 0, .185), (.56, .06, .02), (0, 0, a), bevel=0) for a in (0, pi/2)]; return B.done()
def bike(c='#3f86c9'):
    B = Batch('bike'); k = plain('#1c1d22', .6); m = plain(c, .3, .2); g = plain('#c9d0d8', .3, .8)
    for y in (-.95, .95): B.lathe(k, [(.52+.045*math.cos(a), .045*math.sin(a)) for a in [i*pi/4 for i in range(9)]], (0, y, .56), n=30, rot=(0, pi/2, 0)); [B.cyl(g, (0, y, .56), .010, 1.0, (a, 0, 0), n=6) for a in (0, .63, 1.26, 1.88, 2.51)]
    def tube(p, q, r, mt=m): p, q = Vector(p), Vector(q); d = q-p; B.cyl(mt, tuple((p+q)/2), r, d.length, tuple(d.to_track_quat('Z', 'Y').to_euler()), n=10)
    tube((0, .95, .56), (0, .25, .56), .035); tube((0, .25, .56), (0, .42, 1.18), .04); tube((0, .95, .56), (0, .42, 1.1), .03); tube((0, .25, .56), (0, -.62, 1.12), .04); tube((0, .4, 1.1), (0, -.62, 1.18), .04); tube((0, -.95, .56), (0, -.6, 1.42), .04); tube((-.36, -.52, 1.46), (.36, -.52, 1.46), .03, g); B.box(k, (0, .44, 1.24), (.26, .42, .1), bevel=.04, seg=3); B.ball(glow('blue', '#4f8fff', 1.), (0, -.72, 1.52), .07, sub=2); return B.done()
# ------------------------------------------------ looks
_oh = Actor._hat
def _hat(s, B, hat, w, d, h):
    """caps with a short, high brim: the camera looks from above and the eyes must stay visible"""
    k, c = hat
    if k != 'cap': return _oh(s, B, hat, w, d, h)
    m = plain(c, .7); B.box(m, (0, .05, h+.07), (w+.1, d+.02, .28), bevel=.12, seg=5); B.box(m, (0, -d/2-.03, h+.0), (w*.84, .24, .055), (-.12, 0, 0), bevel=.022, seg=3); B.box(plain('#ffd34d', .4), (0, -d/2+.03, h+.10), (.18, .05, .11), bevel=.02)
Actor._hat = _hat
AD, KD = .66, .50
def C_(name, z=False, **k):
    d = dict(scale=AD); d.update(k); sh, hm = d.pop('shades', 0), d.pop('helmet', 0); a = (Z if z else Actor)(name, **d)
    if sh:
        B = Batch('shd'); g = plain('#15161c', .12, .2); f = plain('#ff5da2', .3); [B.box(f, (q*.205, -.425, .425), (.36, .05, .27), bevel=.09, seg=4) or B.box(g, (q*.205, -.447, .425), (.29, .03, .205), bevel=.075, seg=4) or B.box(f, (q*.42, -.20, .45), (.035, .46, .05), bevel=.01) or B.box(plain('#ffffff', .3), (q*.205-.07, -.466, .47), (.09, .006, .03), (0, .5, 0), bevel=0) for q in (-1, 1)]; B.box(f, (0, -.43, .45), (.10, .04, .05), bevel=.01); B.done(parent=a.head)
    if hm:
        B = Batch('hlm'); m = plain(hm, .25); B.lathe(m, [(.66, .60), (.665, .70), (.62, .88), (.50, 1.05), (.30, 1.17), (0, 1.21)], (0, .03, 0), n=48); B.lathe(plain('#ffffff', .4), [(.655, .57), (.70, .60), (.655, .65)], (0, .03, 0), n=48); B.box(plain('#e8455a', .3), (0, .03, 1.19), (.16, .62, .08), bevel=.03); [B.box(plain('#33363d', .6), (q*.47, -.02, .24), (.035, .12, .5), bevel=.01) for q in (-1, 1)]; B.box(plain('#33363d', .6), (0, -.05, .0), (.92, .12, .05), bevel=.01); B.done(parent=a.head)
    return a
LOOK = dict(
    milo=dict(hair='#7a4a2a', style='short', top='#ffffff', sleeve='#ffffff', legs='#4c5a78', apron='#f3dfb8', hat=('chef', 0), stache='#7a4a2a', scale=.70, shoes='#4a3226', bow='#e8455a'),
    nina=dict(skin='#f6d0ac', hair='#b5562c', style='pigtails', top='#ff8fb0', legs='#ffffff', skirt='#e8557f', scale=.47, shoes='#c9324a'),
    ninap=dict(skin='#f6d0ac', hair='#b5562c', style='pigtails', top='#a9d4f2', legs='#a9d4f2', stripes='#ffffff', scale=.47, shoes='#ff9dbb'),
    oscar=dict(skin='#e8b98a', hair='#2c2320', style='spiky', top='#ffc53a', sleeve='#f2f2ee', legs='#4a6fae', scale=.53, glasses=True, shoes='#e0483e'),
    gary=dict(skin='#f0c8a0', hair='#8a5a2a', style='short', top='#5a94d6', legs='#2f4570', hat=('cap', '#2f5fa8'), belt='#33261e', scale=.68, stache='#8a5a2a', shoes='#2a2320'),
    june=dict(skin='#8a5636', hair='#1c1514', style='bun', top='#6fc0c9', jacket='#ffffff', sleeve='#ffffff', legs='#3f4f6b', glasses=True, scale=.65),
    kevin=dict(skin='#d9a57a', hair='#3a2a20', style='short', top='#2f3f5f', legs='#1f2a42', hat=('cap', '#1f2a42'), belt='#e0b84c', tie='#141a2a', scale=.76, buttons='#e9c25a'),
    walter=dict(skin='#f1cba8', hair='#f1f1f1', style='old', top='#d9c49a', jacket='#4f8f6a', sleeve='#4f8f6a', bow='#d8434f', legs='#6a5a4a', beard='#f4f4f4', brow='#f1f1f1', wrinkle=True, glasses=True, scale=.62, shoes='#8a5bb0'),
    mayor=dict(skin='#f2c4a0', hair='#4a4a50', style='short', top='#ffffff', jacket='#5a2f6f', sleeve='#5a2f6f', tie='#ffcf4a', legs='#3a2348', hat=('top', '#2f1c3c'), stache='#4a4a50', scale=.72, shoes='#15161a'),
    pete=dict(skin='#a56b45', hair='#241b18', style='short', top='#7fb0e6', legs='#1f2f52', hat=('cap', '#1f3f7a'), belt='#15161a', tie='#1f2f52', scale=.68),
    olsen=dict(skin='#f3d2b4', hair='#dcdde2', style='bun', top='#8a6fb8', legs='#6a5a80', skirt='#6d4d9a', scarf='#f2b63c', glasses=True, wrinkle=True, scale=.60, brow='#c9cad0', shoes='#4a3226'),
    bell=dict(skin='#e9c6a6', hair='#c9803e', style='long', top='#ef8a3c', legs='#5a4470', skirt='#c9602a', scale=.62, shoes='#4a3226'),
    teacher=dict(skin='#f0c8a0', hair='#a34a28', style='bun', top='#3fa79a', legs='#4b4f63', skirt='#2f6f68', belt='#4a3226', scale=.65, glasses=True),
    farmer=dict(skin='#e6b48c', hair='#c9803e', style='flatcap', top='#d9553e', legs='#3f5f92', beard='#c9803e', hat=('flat', '#9a7a44'), stripes='#f3e2c8', scale=.70),
    mom=dict(skin='#f6d0ac', hair='#b5562c', style='long', top='#f2e2c0', legs='#4a5a7a', scale=.65, belt='#8a5a35'),
    mill1=dict(skin='#e6b48c', hair='#3a2a20', style='short', top='#d8433a', legs='#3a4a6b', stripes='#5a1f1c', beard='#3a2a20', hat=('beanie', '#3f6f4f'), scale=.74),
    mill2=dict(skin='#c98f62', hair='#1f1a1c', style='short', top='#3f8f5a', legs='#4a3a30', stripes='#1f4f30', hat=('cap', '#ffb52e'), scale=.72, stache='#1f1a1c'),
    mill3=dict(skin='#f2cfa6', hair='#e9c25a', style='side', top='#3f7fc4', legs='#3a4a6b', stripes='#1f3f6f', scale=.70, beard='#e9c25a'),
    kid1=dict(skin='#c98f62', hair='#1f1a1c', style='pony', top='#ef7a35', legs='#38445c', scale=.50), kid2=dict(skin='#f2cfa6', hair='#e9c25a', style='side', top='#59b36a', legs='#5a4632', scale=.51), kid3=dict(skin='#7c4a2e', hair='#171212', style='short', top='#8f6bd1', legs='#444a5a', scale=.49), kid4=dict(skin='#f2cfa6', hair='#8a3a1c', style='long', top='#3f9ac9', legs='#ffffff', skirt='#2f6f9f', scale=.48),
    granny=dict(skin='#f3d2b4', hair='#e6e6ea', style='bun', top='#ffd9e6', legs='#ffd9e6', glasses=True, wrinkle=True, scale=.58, brow='#d9dadd'),
    ninad=dict(skin='#f6d0ac', hair='#b5562c', style='pigtails', top='#ff8fb0', legs='#ffffff', skirt='#e8557f', scale=.47, shoes='#c9324a', shades=True),
    ninaf=dict(skin='#f6d0ac', hair='#b5562c', style='pigtails', top='#a9d4f2', legs='#a9d4f2', stripes='#ffffff', scale=.47, shoes='#ff9dbb', shades=True),
    ninaw=dict(skin='#f6d0ac', hair='#b5562c', style='pigtails', top='#e8557f', legs='#5a4470', scarf='#ffd45e', hat=('beanie', '#a9d4f2'), scale=.47, shoes='#c9324a'),
    ninas=dict(skin='#f6d0ac', hair='#b5562c', style='pigtails', top='#e8557f', legs='#5a4470', scarf='#ffd45e', hat=('beanie', '#a9d4f2'), scale=.47, shoes='#c9324a', shades=True),
    milow=dict(hair='#7a4a2a', style='short', top='#c9775a', legs='#4c5a78', apron='#f3dfb8', hat=('chef', 0), stache='#eef4fc', brow='#eef4fc', scarf='#3f7fb5', scale=.70, shoes='#4a3226'),
    oscarw=dict(skin='#e8b98a', hair='#2c2320', style='spiky', top='#4f9a54', legs='#4a6fae', scale=.53, glasses=True, shoes='#e0483e', scarf='#ffc53a'),
    garyw=dict(skin='#f0c8a0', hair='#8a5a2a', style='short', top='#2f5fa8', legs='#2f4570', hat=('cap', '#2f5fa8'), belt='#33261e', scale=.68, stache='#8a5a2a', shoes='#2a2320', scarf='#e8604f'),
    garyi=dict(skin='#f0c8a0', hair='#8a5a2a', style='short', top='#5a94d6', legs='#2f4570', hat=('cap', '#2f5fa8'), belt='#33261e', scale=.68, stache='#8a5a2a', shoes='#2a2320'),
    garyh=dict(skin='#f0c8a0', hair='#8a5a2a', style='short', top='#5a94d6', legs='#2f4570', helmet='#ffcf3d', belt='#33261e', scale=.68, stache='#8a5a2a', shoes='#2a2320'),
    mayors=dict(skin='#f2c4a0', hair='#4a4a50', style='short', top='#ffffff', jacket='#5a2f6f', sleeve='#5a2f6f', scarf='#59b36a', legs='#3a2348', hat=('top', '#2f1c3c'), stache='#4a4a50', scale=.72, shoes='#15161a'),
    petew=dict(skin='#a56b45', hair='#241b18', style='short', top='#1f3f7a', legs='#1f2f52', hat=('cap', '#1f3f7a'), belt='#e0b84c', scarf='#ffffff', scale=.68),
    teacherw=dict(skin='#f0c8a0', hair='#a34a28', style='bun', top='#2f6f68', legs='#4b4f63', skirt='#2f6f68', scarf='#ffb52e', scale=.65, glasses=True),
    momw=dict(skin='#f6d0ac', hair='#b5562c', style='long', top='#6a4a8a', legs='#4a5a7a', scarf='#f2e2c0', scale=.65),
    wchair=dict(skin='#f1cba8', hair='#f1f1f1', style='old', top='#d9c49a', jacket='#4f8f6a', sleeve='#4f8f6a', legs='#6a5a4a', beard='#f4f4f4', brow='#f1f1f1', wrinkle=True, glasses=True, scale=.62, shoes='#8a5bb0', scarf='#d8434f'),
    walterw=dict(skin='#f1cba8', hair='#f1f1f1', style='old', top='#d9c49a', jacket='#4f8f6a', sleeve='#4f8f6a', legs='#6a5a4a', beard='#f4f4f4', brow='#f1f1f1', wrinkle=True, glasses=True, scale=.62, shoes='#8a5bb0', scarf='#d8434f'),
    farmerh=dict(skin='#e6b48c', hair='#c9803e', style='short', top='#d9553e', legs='#3f5f92', beard='#c9803e', stripes='#f3e2c8', scale=.70),
    fam1=dict(skin='#f0c8a0', hair='#8a5a2a', style='bun', top='#c9668a', legs='#4a4f63', scale=.62), fam2=dict(skin='#f0c8a0', hair='#c9ccd2', style='old', top='#6a8f5a', legs='#5a5348', scale=.62, wrinkle=True, stache='#d5d8dd'), fam3=dict(skin='#f0c8a0', hair='#8a5a2a', style='spiky', top='#e8a03a', legs='#3a4a6b', scale=.55), fam4=dict(skin='#f0c8a0', hair='#a3622a', style='pigtails', top='#5fa8d9', legs='#ffffff', skirt='#3f86b9', scale=.48), fam5=dict(skin='#f0c8a0', hair='#8a5a2a', style='side', top='#7a5bb0', legs='#3a3f52', scale=.68),
)
PJ = ('#a9d4f2',)
SK = ('#f2cfa6', '#c98f62', '#8a5636', '#e8b98a', '#f6d8bc', '#6b4028'); HR = ('#6b3a1e', '#1f1a1c', '#e9c25a', '#a34a28', '#8a8d94', '#3a2a20', '#c9803e'); TP = ('#e0483e', '#3f8fc4', '#4f9a54', '#8a5bb0', '#ef8a3c', '#2f9a94', '#e3b53a', '#f2f2ee', '#d9668f', '#5a6fd0', '#7fb85a', '#c96a3a'); LG = ('#3a4a6b', '#4a3a30', '#444a5a', '#6a5a4a', '#2f4f5f')
def crowd(i):
    R = random.Random(i*31+7); k = dict(skin=SK[i % 6], hair=HR[(i*3+1) % 7], style=('short', 'long', 'side', 'bun', 'spiky', 'pony', 'short', 'pigtails', 'old', 'long', 'side', 'bun')[i % 12], top=TP[i % 12], legs=LG[i % 5], scale=(.66, .62, .68, .63, .52, .61, .70, .50, .64, .64, .67, .60)[i % 12])
    if i % 4 == 1: k['skirt'] = TP[(i*5+3) % 12]
    if i % 6 == 0: k['hat'] = ('cap', TP[(i+4) % 12])
    if i % 5 == 2: k['stripes'] = '#ffffff'
    if i % 7 == 3: k['scarf'] = TP[(i+7) % 12]
    return k

WC = ('#c9473e', '#3f6f9f', '#4f7f4a', '#7a5a8f', '#c97a35', '#2f7f7a', '#b58a2a', '#8f97a5', '#b5557f', '#4a5fb0', '#6f8f4a', '#a5603a'); SF = ('#ffffff', '#ffcf4a', '#e8604f', '#5fb8d9', '#59b36a', '#ff9dbb')
def wcrowd(i):
    """the same twelve people in winter coats"""
    k = crowd(i); k.update(top=WC[i], scarf=SF[(i*5+1) % 6])
    if i % 3 != 2: k['hat'] = ('beanie', SF[(i*2+3) % 6]); k['style'] = 'short' if k['style'] in ('spiky', 'side', 'bun', 'old') else k['style']
    return k
def chairp():
    B = Batch('chr'); ch = plain('#b5532f', .9, grain=.4); B.box(ch, (0, .12, .55), (1.9, 1.7, .72), bevel=.18, seg=4); B.box(ch, (0, .84, 1.45), (1.9, .46, 1.7), bevel=.18, seg=4); [B.box(ch, (q*.94, .12, .92), (.38, 1.7, .92), bevel=.14, seg=4) for q in (-1, 1)]; B.box(plain('#4f8f6a', .95, grain=.5), (0, .0, .93), (1.5, 1.3, .16), bevel=.07, seg=3); [B.cyl(wood('#5c3a22'), (q*.8, r*.6+.1, .1), .09, .22, n=10) for q in (-1, 1) for r in (-1, 1)]; return B.done()
def lantern(e=8.): B = Batch('ltn'); k = plain('#33363d', .5); B.cyl(k, (0, 0, -.30), .15, .10, n=16); B.cyl(glow('lantp', '#ffd98a', e), (0, 0, -.12), .115, .26, n=16); B.cyl(k, (0, 0, .05), .15, .10, r2=.05, n=16); [B.box(k, (q*.12, 0, .12), (.02, .02, .2), (0, q*-.5, 0), bevel=0) for q in (-1, 1)]; return B.done()
def torchp(): B = Batch('tor'); B.cyl(plain('#e8455a', .4), (0, .02, 0), .065, .40, (pi/2, 0, 0), n=20); B.cyl(plain('#c9ccd2', .3, .8), (0, -.24, 0), .07, .14, (pi/2, 0, 0), r2=.125, n=24); B.cyl(glow('torp', '#fff6d8', 14), (0, -.318, 0), .108, .012, (pi/2, 0, 0), n=24); return B.done()
def whistle(): B = Batch('whi'); m = plain('#ffcf3d', .3, .5); B.cyl(m, (0, 0, 0), .07, .09, (0, pi/2, 0), n=18); B.box(m, (0, -.0, .05), (.08, .22, .05), bevel=.01); return B.done()
class Bird:
    """penguin or hen, faces -Y"""
    def __init__(s, kind):
        s.scale = 1.; s.kind = kind; s.root = empty(kind); s.body = empty('bb', s.root, (0, 0, 0)); B = Batch('bird'); s.sk = False
        if kind == 'pen':
            k = plain('#22262f', .5); w = plain('#ffffff', .6); o = plain('#ffab2e', .5); B.box(k, (0, 0, .62), (.62, .54, .96), bevel=.17, seg=5); B.box(w, (0, -.10, .56), (.48, .42, .78), bevel=.14, seg=5); B.box(k, (0, -.01, 1.20), (.50, .46, .40), bevel=.13, seg=5); [B.box(w, (q*.13, -.20, 1.19), (.17, .10, .20), bevel=.045, seg=3) or B.ball(plain('#101014', .2), (q*.12, -.258, 1.20), .032, sub=2) for q in (-1, 1)]; B.box(o, (0, -.29, 1.11), (.15, .16, .07), bevel=.025, seg=3); B.box(plain('#ffd45e', .7), (0, -.225, .95), (.30, .06, .09), bevel=.03); s.w = []
            for q in (-1, 1): e = empty('wg', s.body, (q*.33, 0, .96)); b = Batch('wg'); b.box(k, (q*.03, 0, -.27), (.09, .30, .60), bevel=.04, seg=3); b.done(parent=e); s.w.append(e)
            [B.box(o, (q*.16, -.12, .06), (.21, .32, .10), bevel=.035, seg=3) for q in (-1, 1)]
        else:
            w = plain('#fffaf0', .8, grain=.2); r = plain('#e0342c', .5); y = plain('#ffb52e', .5); B.box(w, (0, .04, .42), (.44, .62, .42), bevel=.13, seg=4); B.box(w, (0, .38, .60), (.26, .18, .34), (-.5, 0, 0), bevel=.06, seg=3); B.box(w, (0, -.26, .74), (.26, .26, .40), bevel=.09, seg=4); [B.box(r, (0, -.36+i*.09, .97), (.06, .09, .11), bevel=.02) for i in range(3)]; B.box(y, (0, -.43, .76), (.10, .12, .07), bevel=.02); B.box(r, (0, -.40, .66), (.07, .05, .10), bevel=.02); [B.ball(plain('#151518', .2), (q*.135, -.31, .81), .026, sub=2) for q in (-1, 1)]; [B.cyl(y, (q*.10, .02, .12), .022, .24, n=6) or B.box(y, (q*.10, -.05, .015), (.14, .18, .03), bevel=.005) for q in (-1, 1)]; [B.box(plain('#efe4d0', .8, grain=.2), (q*.235, .08, .44), (.05, .40, .26), bevel=.03) for q in (-1, 1)]; s.w = []
        B.done(parent=s.body)
    def at(s, x, y, yaw=0, z=0): s.root.location = (x, y, z); s.root.rotation_euler = (0, 0, yaw)
    def go(s, u, walk): p = u*2*pi; s.body.rotation_euler = ((.10*math.sin(p*2) if s.kind == 'hen' else 0)*walk, .16*math.sin(p)*walk, .10*math.cos(p)*walk); s.body.location.z = .05*abs(math.sin(p))*walk; [setattr(e, 'rotation_euler', (0, (-1 if i else 1)*(.10+.12*walk*(1+math.sin(p))), 0)) for i, e in enumerate(s.w)]
