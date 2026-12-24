"""Blocky avatars with joints, printed faces and a small acting vocabulary."""
import bpy, math, os, random
from mathutils import Vector, Euler
from PIL import Image, ImageDraw
from kit import *
pi = math.pi
EYES = ['open', 'closed', 'wide', 'sad', 'happy', 'stern', 'down', 'up']
MOUTH = ['smile', 'flat', 'o', 'talk', 'sad', 'grin', 'worry', 'talk2']
C = 512
def atlas():
    out = os.path.join(HERE, 'face_eyes.png'); out2 = os.path.join(HERE, 'face_mouth.png')
    if os.path.exists(out) and os.path.exists(out2): return out, out2
    S = 2
    def cell(fn):
        im = Image.new('RGBA', (C*S, C*S), (60, 35, 25, 0)); d = ImageDraw.Draw(im); fn(d, lambda *a: tuple(v*S for v in a)); return im.resize((C, C), Image.LANCZOS)
    K = (45, 26, 20, 255); W = (255, 255, 255, 255); B = (92, 52, 30, 255)
    def eye(d, s, x, y, rx, ry, look=(0, 0), white=False):
        if white: d.ellipse(s(x-rx*1.5, y-ry*1.25, x+rx*1.5, y+ry*1.25), fill=W, outline=K, width=9*S)
        x += look[0]; y += look[1]
        d.ellipse(s(x-rx, y-ry, x+rx, y+ry), fill=K); d.ellipse(s(x-rx*.72, y-ry*.1, x+rx*.72, y+ry*.86), fill=B); d.ellipse(s(x-rx*.42, y-ry*.3, x+rx*.42, y+ry*.5), fill=K)
        d.ellipse(s(x-rx*.05, y-ry*.72, x+rx*.62, y-ry*.12), fill=W); d.ellipse(s(x-rx*.58, y+ry*.28, x-rx*.2, y+ry*.6), fill=W)
    def brow(d, s, x, y, w, tilt, th=20):
        p = [(x-w, y+tilt), (x, y-abs(tilt)*.15-6), (x+w, y-tilt)]; d.line([v*S for q in p for v in q], fill=(255, 255, 255, 255), width=th*S, joint='curve')
    ex = (118, 394)
    def f_eye(kind):
        def f(d, s):
            for i, x in enumerate(ex):
                m = 1 if i == 0 else -1
                if kind == 'open': eye(d, s, x, 300, 44, 62)
                if kind == 'closed': d.arc(s(x-52, 262, x+52, 332), 10, 170, fill=K, width=15*S)
                if kind == 'wide': eye(d, s, x, 296, 34, 44, white=True)
                if kind == 'sad': eye(d, s, x, 306, 44, 58); d.polygon([v*S for q in ((x-70, 218), (x+70, 218), (x+m*70, 240), (x-m*70, 284)) for v in q], fill=(0, 0, 0, 0))
                if kind == 'happy': d.arc(s(x-54, 268, x+54, 372), 195, 345, fill=K, width=18*S)
                if kind == 'stern': eye(d, s, x, 304, 42, 54); d.polygon([v*S for q in ((x-70, 210), (x+70, 210), (x+m*70, 290), (x-m*70, 262)) for v in q], fill=(0, 0, 0, 0))
                if kind == 'down': eye(d, s, x, 318, 42, 50); d.rectangle(s(x-70, 230, x+70, 300), fill=(0, 0, 0, 0)); d.line([v*S for v in (x-48, 302, x+48, 302)], fill=K, width=11*S)
                if kind == 'up': eye(d, s, x, 286, 44, 62, look=(0, -8))
        return f
    def f_m(kind):
        def f(d, s):
            R = (176, 52, 52, 255); T = (240, 130, 120, 255)
            if kind == 'smile': d.arc(s(190, 150, 322, 262), 25, 155, fill=K, width=14*S)
            if kind == 'flat': d.line([v*S for v in (212, 246, 300, 246)], fill=K, width=14*S)
            if kind == 'o': d.ellipse(s(222, 205, 290, 292), fill=(120, 34, 36, 255), outline=K, width=9*S)
            if kind in ('talk', 'talk2'):
                h = 300 if kind == 'talk' else 278; d.rounded_rectangle(s(206, 212, 306, h), 36*S, fill=(120, 34, 36, 255), outline=K, width=9*S); d.rectangle(s(224, 217, 288, 232), fill=W); d.ellipse(s(226, h-34, 286, h-6), fill=T)
            if kind == 'sad': d.arc(s(196, 232, 316, 336), 205, 335, fill=K, width=14*S)
            if kind == 'grin': d.chord(s(178, 130, 334, 310), 0, 180, fill=(120, 34, 36, 255), outline=K, width=10*S); d.rectangle(s(192, 224, 320, 244), fill=W); d.ellipse(s(218, 268, 294, 304), fill=T)
            if kind == 'worry': d.line([v*S for v in (204, 254, 226, 238, 248, 254, 270, 238, 292, 254, 308, 242)], fill=K, width=13*S, joint='curve')
        return f
    for fn, L, p in ((f_eye, EYES, out), (f_m, MOUTH, out2)):
        A = Image.new('RGBA', (C*8, C), (60, 35, 25, 0))
        for i, k in enumerate(L): A.paste(cell(fn(k)), (i*C, 0))
        A.save(p)
    return out, out2

def face_mat(path, prop):
    n = N('face_'+prop); im = n.new('ShaderNodeTexImage'); im.image = bpy.data.images.load(path, check_existing=True); im.extension = 'CLIP'
    at = n.new('ShaderNodeAttribute', attribute_type='OBJECT', attribute_name=prop); uv = n.new('ShaderNodeTexCoord').outputs['UV']; p = n.new('ShaderNodeSeparateXYZ'); n.link(uv, p.inputs[0])
    c = n.new('ShaderNodeCombineXYZ'); n.link(n.math('DIVIDE', n.math('ADD', p.outputs[0], at.outputs['Fac']), 8.), c.inputs[0]); n.link(p.outputs[1], c.inputs[1]); n.link(c.outputs[0], im.inputs[0])
    n.color(im.outputs[0]); n.link(im.outputs[1], n.b.inputs['Alpha']); n.rough(.45); n.m.surface_render_method = 'BLENDED'; return n.m

_FM = {}
def quad(name, w, h, mat, parent, loc, rot=(0, 0, 0)):
    me = bpy.data.meshes.new(name); me.from_pydata([(-w/2, 0, -h/2), (w/2, 0, -h/2), (w/2, 0, h/2), (-w/2, 0, h/2)], [], [(0, 1, 2, 3)]); u = me.uv_layers.new(name='UVMap')
    for i, c in enumerate(((0, 0), (1, 0), (1, 1), (0, 1))): u.data[i].uv = c
    me.materials.append(mat); o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); o.parent = parent; o.location = loc; o.rotation_euler = rot; o.visible_shadow = False; return o
def empty(name, parent=None, loc=(0, 0, 0)):
    o = bpy.data.objects.new(name, None); bpy.context.scene.collection.objects.link(o); o.parent = parent; o.location = loc; return o

class Actor:
    """faces -Y. height about 3.2 units at scale 1"""
    HIP, KNEE, SH, EL = 1.02, .5, .92, .47
    def __init__(s, name, skin='#f2cfa6', hair='#6b3a1e', style='spiky', top='#ffffff', legs='#3a4a6b', shoes='#3a2a22', sleeve=None, scale=.8, scarf=None, apron=None, jacket=None, tie=None, belt=None, beard=None, glasses=False, hat=None, brow=None, skirt=None, buttons=None, stripes=None, wrinkle=False, sock='#ffffff', sock2='#ff9db8', stache=None, bow=None):
        s.name = name; s.root = empty(name); s.root.scale = (scale,)*3; s.scale = scale
        s.hip = empty('hip', s.root, (0, 0, s.HIP)); s.torso = empty('torso', s.hip); s.neck = empty('neck', s.torso, (0, 0, 1.02))
        slv = sleeve or top; sk = plain(skin, .62); tp = plain(top, .8, grain=.12); sm = plain(slv, .8, grain=.12); lg = plain(legs, .8, grain=.12); sh = plain(shoes, .5)
        B = Batch('torso'); B.box(tp, (0, 0, .5), (1.0, .54, 1.02), bevel=.07, seg=3)
        if stripes:
            for i in range(4): B.box(plain(stripes, .8), (0, 0, .17+i*.22), (1.008, .548, .09), bevel=.06, seg=3)
        if jacket:
            j = plain(jacket, .8, grain=.12)
            for q in (-1, 1): B.box(j, (q*.33, -.01, .5), (.36, .57, 1.03), bevel=.05, seg=3); B.box(plain(jacket, .7), (q*.2, -.285, .72), (.12, .03, .5), (0, q*.32, 0), bevel=.01)
            B.box(j, (0, .05, .5), (1.02, .5, 1.03), bevel=.06, seg=3)
        if tie: B.box(plain(tie, .5), (0, -.285, .62), (.12, .03, .56), bevel=.01); B.box(plain(tie, .5), (0, -.29, .92), (.15, .05, .1), bevel=.02)
        if buttons:
            for i in range(3): B.ball(plain(buttons, .3), (0, -.28, .25+i*.25), .04, (1, .5, 1), sub=2)
        if belt: B.box(plain(belt, .5), (0, 0, .06), (1.02, .56, .12), bevel=.03); B.box(plain('#e0b84c', .3, .8), (0, -.28, .06), (.16, .03, .13), bevel=.01)
        if bow: b_ = plain(bow, .5); [B.box(b_, (q*.1, -.3, .93), (.15, .07, .13), (0, q*.25, 0), bevel=.03) for q in (-1, 1)]; B.box(b_, (0, -.32, .93), (.06, .06, .08), bevel=.015)
        if apron: B.box(plain(apron, .85, grain=.2), (0, -.285, .34), (.72, .03, .78), bevel=.012); [B.box(plain(apron, .85), (q*.27, -.28, .86), (.09, .03, .36), bevel=.008) for q in (-1, 1)]
        if skirt: B.cyl(plain(skirt, .85, grain=.15), (0, 0, -.32), .66, .78, r2=.5, n=28);
        if scarf:
            m = plain(scarf, .95, grain=.5); B.box(m, (0, 0, 1.03), (.74, .62, .2), bevel=.09, seg=4); B.box(m, (.2, -.33, .78), (.2, .09, .5), (.04, .1, 0), bevel=.03, seg=3); B.box(plain('#ffffff', .95), (.2, -.335, .62), (.205, .092, .06), (.04, .1, 0), bevel=.01)
        B.box(sk, (0, 0, 1.03), (.3, .3, .12), bevel=.04); B.done(parent=s.torso)
        # head
        s.head = empty('head', s.neck, (0, 0, .02)); B = Batch('head'); hw, hd, hh = .86, .78, .80
        B.box(sk, (0, 0, hh/2), (hw, hd, hh), bevel=.17, seg=6)
        for q in (-1, 1): B.ball(sk, (q*(hw/2), .02, hh*.44), .09, (.5, 1, 1.2), sub=2)
        hm = plain(hair, .75, grain=.35); s._hair(B, hm, style, hair, hw, hd, hh)
        if beard:
            bm = plain(beard, .85, grain=.5); B.box(bm, (0, -.02, .13), (hw+.05, hd+.05, .3), bevel=.12, seg=4)
            for q in (-1, 1): B.box(bm, (q*(hw/2-.02), -.12, .36), (.1, .5, .36), bevel=.04)
        if stache: mm = plain(stache, .9, grain=.5); [B.box(mm, (q*.1, -hd/2-.035, .285), (.21, .08, .085), (0, q*.28, 0), bevel=.035, seg=3) for q in (-1, 1)]
        if hat: s._hat(B, hat, hw, hd, hh)
        if glasses:
            g = plain('#7a5a22', .3, .8)
            for q in (-1, 1):
                for i in range(20): a = i*2*pi/20; B.box(g, (q*.19+math.cos(a)*.135, -hd/2-.045, .42+math.sin(a)*.135), (.05, .03, .028), (0, -a+pi/2, 0), bevel=0)
                B.box(g, (q*.38, -hd/2+.17, .43), (.025, .45, .025), bevel=0)
            B.box(g, (0, -hd/2-.045, .44), (.13, .03, .028), bevel=0)
        B.done(parent=s.head)
        if 'e' not in _FM: a, b = atlas(); _FM['e'] = face_mat(a, 'e'); _FM['m'] = face_mat(b, 'm')
        F = .74; s.eq = quad('eyes', F, F, _FM['e'], s.head, (0, -hd/2-.006, .40)); s.mq = quad('mouth', F, F, _FM['m'], s.head, (0, -hd/2-(.04 if beard else .008), (.27 if not beard else .285) if not stache else .19)); s.eq['e'] = 0.; s.mq['m'] = 0.
        s.br = []
        for q in (-1, 1):
            b = Batch('brow'); b.box(plain(brow or hair, .8), (0, 0, 0), (.19, .035, .05 if not wrinkle else .075), bevel=.012); s.br.append(b.done(parent=s.head, loc=(q*.2, -hd/2-.015, .575)))
        if wrinkle:
            w = Batch('w'); [w.box(plain('#d9ab86', .7), (q*.3, -hd/2-.004, .27), (.09, .008, .014), (0, q*.5, 0), bevel=0) for q in (-1, 1)]; w.done(parent=s.head)
        ck = Batch('ck'); [ck.ball(plain('#f0a08a', .8), (q*.30, -hd/2+.012, .24), .07, (1, .25, .7), sub=2) for q in (-1, 1)]; ck.done(parent=s.head)
        # limbs
        s.J = {}
        for q, k in ((-1, 'r'), (1, 'l')):
            sh_ = empty('sh', s.torso, (q*.735, 0, s.SH)); B = Batch('ua'); B.box(sm, (0, 0, -.2), (.44, .46, .60), bevel=.07, seg=3); B.done(parent=sh_)
            el = empty('el', sh_, (0, 0, -.44)); B = Batch('fa'); B.box(sm, (0, 0, -.12), (.435, .455, .36), bevel=.05, seg=3); B.box(sk, (0, 0, -.38), (.41, .43, .30), bevel=.08, seg=3); B.done(parent=el); hand = empty('hand', el, (0, -.05, -.5))
            hp = empty('leg', s.hip, (q*.255, 0, 0)); B = Batch('th'); B.box(lg, (0, 0, -.24), (.485, .5, .56), bevel=.05, seg=3); B.done(parent=hp)
            kn = empty('kn', hp, (0, 0, -.5)); B = Batch('sn'); B.box(lg, (0, 0, -.17), (.48, .495, .40), bevel=.05, seg=3); B.done(parent=kn)
            B = Batch('shoe'); B.box(sh, (0, -.05, -.42), (.5, .62, .2), bevel=.06, seg=3); B.box(plain('#e8e0d0', .8), (0, -.05, -.505), (.51, .63, .05), bevel=.015); so = B.done(parent=kn)
            B = Batch('sock'); B.box(plain(sock, .95, grain=.4), (0, -.03, -.42), (.45, .54, .19), bevel=.07, seg=3); B.box(plain(sock2, .95, grain=.4), (0, -.10, -.42), (.456, .07, .196), bevel=.03, seg=2); B.box(plain(sock2, .95, grain=.4), (0, 0, -.33), (.47, .485, .07), bevel=.03); sk_ = B.done(parent=kn); sk_.scale = (.001,)*3; s.feet = getattr(s, 'feet', {}); s.feet[k] = (so, sk_)
            s.J[k] = (sh_, el, hp, kn, hand)
        s.pose()
    def _hair(s, B, m, style, col, w, d, h):
        R = random.Random(len(style)*7+3)
        def cap(top=.24, back=.62, side=.4):
            B.box(m, (0, .03, h-.02), (w+.10, d+.10, top), bevel=.1, seg=4); B.box(m, (0, d/2-.02, h-back/2), (w+.09, .2, back), bevel=.08, seg=4)
            for q in (-1, 1): B.box(m, (q*(w/2+.005), .1, h-side/2), (.12, d*.72, side), bevel=.05, seg=3)
        def lock(x, y, z, r, L, rot): B.cyl(m, (x, y, z), r, L, rot, r2=.01, n=9)
        if style == 'spiky':
            cap(.22, .6, .42)
            for i in range(26):
                a = R.uniform(0, 2*pi); rr = R.uniform(.05, .36); x, y = math.cos(a)*rr, math.sin(a)*rr*.9; lock(x, y+.02, h+.14, .13, R.uniform(.26, .42), (-y*2.2+R.uniform(-.3, .3)-.25, x*2.2+R.uniform(-.3, .3), 0))
            for i in range(7): lock(-.36+i*.12, -d/2-.03, h-.06, .085, .30, (pi+.25, R.uniform(-.45, .45), 0))
            for i in range(6): lock(-.34+i*.135, d/2+.06, h-.45, .1, .34, (pi-.3, R.uniform(-.3, .3), 0))
        elif style == 'side':   # swept short hair
            cap(.26, .55, .36)
            for i in range(8): lock(-.36+i*.105, -d/2-.01, h+.02-abs(i-2)*.008, .11, .42, (pi*.5+.25, 0, -.9+.1*i))
            for i in range(5): lock(-.3+i*.15, 0, h+.12, .13, .3, (.9, .3, 0))
        elif style in ('pigtails', 'pony', 'bun', 'long'):
            cap(.24, .72, .5)
            for i in range(9): B.ball(m, (-.36+i*.09, -d/2-.015, h-.045-.035*abs(math.sin(i*1.3))), .085, (1, .55, 1.25), sub=2)
            if style == 'pigtails':
                for q in (-1, 1): B.ball(plain('#ff5d7a', .5), (q*(w/2+.1), .08, h-.18), .075, sub=2); [B.ball(m, (q*(w/2+.17+i*.03), .1, h-.24-i*.12), .15-.02*i, (1, 1, 1.1), sub=2) for i in range(4)]
            if style == 'bun': B.ball(m, (0, .16, h+.22), .23, (1, 1, .85), sub=3); [B.ball(m, (math.cos(i)*.15, .16+math.sin(i)*.15, h+.24), .11, sub=2) for i in range(6)]
            if style == 'pony': [B.ball(m, (0, d/2+.14+i*.05, h-.1-i*.13), .16-.018*i, sub=2) for i in range(5)]; B.ball(plain('#5fb8d9', .5), (0, d/2+.06, h-.06), .1, sub=2)
            if style == 'long': B.box(m, (0, d/2+.02, h-.62), (w+.08, .2, 1.0), bevel=.08, seg=4)
        elif style == 'old':    # bald on top, side hair
            B.box(m, (0, d/2-.04, h*.5), (w+.08, .2, .44), bevel=.08, seg=4)
            for q in (-1, 1):
                B.box(m, (q*(w/2), .12, h*.55), (.13, d*.62, .3), bevel=.05, seg=3)
                for i in range(4): lock(q*(w/2+.05), -.08+i*.13, h*.52, .09, .3, (0, q*(pi/2+.5), 0))
        elif style == 'flatcap': cap(.14, .5, .34)
        elif style == 'short': cap(.2, .5, .34); [B.ball(m, (R.uniform(-.34, .34), R.uniform(-.34, .3), h+.05), .12, sub=2) for _ in range(20)]
        elif style == 'white': cap(.24, .6, .5); [lock(-.36+i*.09, -d/2-.0, h+.04, .1, .36, (pi*.5+.35, 0, .7-.05*i)) for i in range(9)]
    def _hat(s, B, hat, w, d, h):
        k, c = hat
        if k == 'beanie': m = plain(c, .95, grain=.6); B.box(m, (0, .02, h+.08), (w+.14, d+.14, .32), bevel=.14, seg=5); B.box(plain('#ffffff', .95, grain=.6), (0, .02, h-.05), (w+.17, d+.17, .16), bevel=.06, seg=3); B.ball(plain('#ffffff', .95, grain=.8), (0, .02, h+.3), .13, sub=3)
        if k == 'chef': m = plain('#ffffff', .8, grain=.2); B.cyl(m, (0, .02, h+.1), .4, .24, r2=.42); [B.ball(m, (math.cos(i*1.05)*.26, .02+math.sin(i*1.05)*.24, h+.34), .22, sub=2) for i in range(6)]; B.ball(m, (0, .02, h+.42), .24, sub=2)
        if k == 'cap': m = plain(c, .7); B.box(m, (0, .02, h+.03), (w+.1, d+.1, .3), bevel=.13, seg=5); B.box(m, (0, -d/2-.14, h-.07), (w*.8, .38, .06), bevel=.025, seg=3)
        if k == 'flat': m = plain(c, .9, grain=.3); B.box(m, (0, -.03, h+.07), (w+.14, d+.24, .2), (.08, 0, 0), bevel=.09, seg=4)
        if k == 'top': m = plain(c, .5); B.cyl(m, (0, 0, h+.02), .62, .05); B.cyl(m, (0, 0, h+.32), .38, .6, r2=.4)
    # ---- acting
    def off(s, k='l', on=True):
        """shoe off on foot k"""
        a, b = s.feet[k]; a.scale = (.001,)*3 if on else (1,)*3; b.scale = (1,)*3 if on else (.001,)*3; return s
    def at(s, x, y, yaw=0, z=0): s.root.location = (x, y, z); s.root.rotation_euler = (0, 0, yaw); return s
    def face(s, e=None, m=None, brow=0., bz=0.):
        if e is not None: s.eq['e'] = float(EYES.index(e)); s.eq.data.update_tag() if False else s.eq.update_tag()
        if m is not None: s.mq['m'] = float(MOUTH.index(m)); s.mq.update_tag()
        for q, b in zip((-1, 1), s.br): b.rotation_euler = (0, q*brow, 0); b.location.z = .575+bz
        return s
    def pose(s, ls=(0, .04), rs=(0, .04), le=.08, re=.08, ll=0, rl=0, lk=0, rk=0, head=(0, 0, 0), lean=0, twist=0, roll=0, hip=0, lz=0, rz=0):
        """ls/rs=(forward, sideways) shoulder; le/re elbow bend; ll/rl leg forward; lk/rk knee bend; head=(nod down, turn left, tilt)"""
        for k, sh, e, l, kn, tw in (('l', ls, le, ll, lk, lz), ('r', rs, re, rl, rk, rz)):
            j = s.J[k]; q = 1 if k == 'l' else -1
            j[0].rotation_mode = 'YXZ'; j[0].rotation_euler = (-sh[0], -q*sh[1], q*-tw); j[1].rotation_euler = (-e, 0, 0); j[2].rotation_euler = (-l, 0, 0); j[3].rotation_euler = (kn, 0, 0)
        s.neck.rotation_euler = (head[0], head[2], head[1]); s.torso.rotation_euler = (lean, roll, twist); s.hip.location.z = s.HIP+hip; return s
    def idle(s, t, ph=0., amp=1., **kw):
        b = math.sin(t*2.1+ph); h = kw.pop('head', (0, 0, 0)); a = kw.pop('arm', .06)
        kw.setdefault('ls', (.05+.03*b*amp, a+.02*b)); kw.setdefault('rs', (.03-.03*b*amp, a+.02*b)); s.pose(head=(h[0]+.02*math.sin(t*1.7+ph), h[1]+.05*amp*math.sin(t*.9+ph*2), h[2]+.02*math.sin(t*1.2+ph)), **kw); s.torso.scale = (1, 1, 1+.008*b); return s
    def walk(s, t, speed=1., stride=.62, arms=.55, run=False, **kw):
        a = math.sin(t*speed*2*pi); b = math.cos(t*speed*2*pi); r = 1.35 if run else 1.
        h = kw.pop('head', (0, 0, 0)); kw.setdefault('ls', (-a*arms*r, .05)); kw.setdefault('rs', (a*arms*r, .05)); kw.setdefault('le', 1.35 if run else .25); kw.setdefault('re', 1.35 if run else .25); kw.setdefault('lean', .16 if run else .04)
        s.pose(ll=a*stride*r, rl=-a*stride*r, lk=max(0, b)*.75*r, rk=max(0, -b)*.75*r, hip=abs(a)*-.045+(abs(b)*.1 if run else 0), head=(h[0]+.03*abs(b), h[1], h[2]), twist=a*.07, **{k: v for k, v in kw.items() if k != 'twist'}); return s
    def sit(s, t, ph=0., **kw):
        b = math.sin(t*2+ph); h = kw.pop('head', (0, 0, 0)); kw.setdefault('ls', (.45, .02)); kw.setdefault('rs', (.45, .02)); kw.setdefault('le', .7); kw.setdefault('re', .7)
        s.pose(ll=1.5, rl=1.5, lk=1.5, rk=1.5, head=(h[0]+.02*b, h[1]+.04*math.sin(t*.8+ph), h[2]), **kw); return s
    def talk(s, t, on=True, base='smile', eyes='open', brow=0., bz=0., blink=0.):
        m = base
        if on: m = ['talk', 'talk2', 'smile' if base != 'sad' else 'flat', 'talk2', 'talk', 'o'][int(t*9.5) % 6]
        e = eyes
        if (t*1.0+blink) % 2.7 < .12 and eyes in ('open', 'sad', 'stern', 'up'): e = 'closed'
        s.face(e, m, brow, bz+(.01*math.sin(t*11) if on else 0)); return s

def cast(n, winter=True):
    W = winter
    D = dict(
        finn=lambda: Actor('finn', hair='#6b3a1e', style='spiky', top='#f2b63c' if W else '#ffffff', sleeve=None if W else '#3f86c9', legs='#3b4d78' if W else '#4a5f8f', scarf='#d8434f' if W else None, scale=.80, buttons='#7a4a1e' if W else None, belt=None if W else '#6b3a1e', shoes='#6b3f24' if W else '#d8434f'),
        wren=lambda: Actor('wren', skin='#f3d2b4', hair='#dcdde2', style='bun', top='#7d5a9b', legs='#5a4470', skirt='#6d4d8a', apron='#f6ecd8', glasses=True, wrinkle=True, scale=.93, brow='#c9cad0', shoes='#4a3226'),
        max=lambda: Actor('max', hair='#e9c25a', style='side', top='#4f9a54' if W else '#ffcf4a', legs='#5a4632' if W else '#3f6f8f', hat=('beanie', '#3f7fb5') if W else None, scale=.80, stripes=None if W else '#ef8a3c'),
        lily=lambda: Actor('lily', hair='#b5472c', style='pigtails', top='#ef7fa0' if W else '#7cc7a4', legs='#ffffff' if W else '#ffffff', skirt='#d95f86' if W else '#4fa57f', scarf='#fff0d8' if W else None, scale=.76, shoes='#a83a4e'),
        twin1=lambda: Actor('twin1', skin='#c98f62', hair='#1f1a1c', style='short', top='#ef7a35', legs='#38445c', scale=.70, scarf='#3fa7a0' if W else None),
        twin2=lambda: Actor('twin2', skin='#c98f62', hair='#1f1a1c', style='pony', top='#ef7a35', legs='#38445c', scale=.70, scarf='#3fa7a0' if W else None),
        baker=lambda: Actor('baker', hair='#7a4a2a', style='short', top='#ffffff', legs='#5c6070', apron='#e9d9b8', hat=('chef', 0), scale=1.0, beard='#7a4a2a'),
        teacher=lambda: Actor('teacher', hair='#a34a28', style='bun', top='#9a62b0', legs='#4b4f63', belt='#4a3226', scale=.96),
        otto=lambda: Actor('otto', skin='#f3d2b0', hair='#f1f1f1', style='white', top='#fff5e6', jacket='#2f7468', sleeve='#2f7468', tie='#ef8a3c', legs='#5a3f2c', beard='#f1f1f1', scale=.98, brow='#f1f1f1'),
        post=lambda: Actor('post', skin='#a56b45', hair='#241b18', style='short', top='#3f6fb0', legs='#2c3c5c', hat=('cap', '#2f588f'), belt='#2a2320', scale=.98),
        farmer=lambda: Actor('farmer', hair='#c9803e', style='flatcap', top='#c9473e', legs='#3f5f92', scale=1.02, beard='#c9803e', hat=('flat', '#8a6a44'), stripes='#f3e2c8'),
        nurse=lambda: Actor('nurse', skin='#8a5636', hair='#1c1514', style='bun', top='#6fc0c9', legs='#ffffff', scale=.94),
        kid3=lambda: Actor('kid3', skin='#e8b98a', hair='#2c2320', style='spiky', top='#8f6bd1', legs='#444a5a', scale=.76),
        kid4=lambda: Actor('kid4', skin='#7c4a2e', hair='#171212', style='short', top='#59b36a', legs='#7a5a3a', scale=.74),
        grimm=lambda: Actor('grimm', skin='#e9c6a6', hair='#6d7078', style='old', top='#d9d4c8', jacket='#23252d', sleeve='#23252d', legs='#2a2c34', tie='#5a2030', scale=1.16, brow='#5a5d66', wrinkle=True, shoes='#15161a'),
        albert=lambda: Actor('albert', skin='#f1cba8', hair='#c9ccd2', style='old', top='#fff3df', jacket='#8f5f3a', sleeve='#8f5f3a', bow='#3f8f6a', legs='#5a5348', scale=1.0, brow='#c9ccd2', stache='#d5d8dd', wrinkle=True, shoes='#7a4a2a', sock='#ffffff', sock2='#7fb3d9'),
    )
    return D[n]()

class Dog:
    """Biscuit. Faces -Y."""
    def __init__(s, c='#eebc62', c2='#fbe3b4', ear='#c98a3a'):
        s.scale = 1.; s.root = empty('dog'); s.hip = empty('b', s.root, (0, 0, .62)); f = plain(c, .9, grain=.35); f2 = plain(c2, .9, grain=.35); e = plain(ear, .9, grain=.35); k = plain('#241812', .25)
        B = Batch('dbody'); B.box(f, (0, .02, .08), (.60, 1.12, .52), bevel=.12, seg=4); B.box(f2, (0, -.45, .02), (.42, .3, .40), bevel=.1, seg=4); B.done(parent=s.hip)
        s.neck = empty('n', s.hip, (0, -.46, .26)); B = Batch('dneck'); B.box(f, (0, -.02, .06), (.40, .34, .36), bevel=.1, seg=3); B.cyl(plain('#d8353f', .4), (0, -.03, .08), .285, .1, (.25, 0, 0), n=28); B.cyl(plain('#e9b93c', .25, .9), (0, -.33, -.04), .095, .025, (pi/2, 0, 0), n=20); B.done(parent=s.neck)
        s.head = empty('h', s.neck, (0, -.06, .22)); B = Batch('dhead'); B.box(f, (0, -.04, .24), (.64, .54, .54), bevel=.14, seg=5); B.box(f2, (0, -.40, .12), (.40, .34, .27), bevel=.09, seg=4); B.box(k, (0, -.575, .20), (.17, .09, .12), bevel=.04, seg=3)
        for q in (-1, 1): B.ball(k, (q*.155, -.305, .33), .066, (1, .6, 1.2), sub=3); B.ball(plain('#ffffff', .2), (q*.155+.022, -.348, .36), .02, sub=2); B.box(e, (q*.17, -.30, .465), (.13, .03, .035), (0, q*.25, 0), bevel=.012)
        B.done(parent=s.head); s.jaw = empty('j', s.head, (0, -.25, .0)); B = Batch('jaw'); B.box(f2, (0, -.13, -.03), (.33, .28, .08), bevel=.035, seg=3); B.box(plain('#ef7f86', .5), (0, -.2, .02), (.17, .26, .03), bevel=.012); B.done(parent=s.jaw)
        s.ears = []
        for q in (-1, 1): er = empty('e', s.head, (q*.31, .0, .46)); B = Batch('ear'); B.box(e, (q*.035, -.02, -.17), (.09, .27, .40), bevel=.04, seg=3); B.done(parent=er); s.ears.append(er)
        s.tail = empty('t', s.hip, (0, .56, .26)); B = Batch('tail'); B.cyl(f, (0, .0, .2), .085, .46, r2=.06, n=14); B.ball(f2, (0, 0, .43), .075, sub=2); B.done(parent=s.tail)
        s.L = []
        for x, y in ((-.19, -.36), (.19, -.36), (-.19, .42), (.19, .42)): j = empty('l', s.hip, (x, y, -.1)); B = Batch('dleg'); B.box(f, (0, 0, -.2), (.2, .23, .50), bevel=.06, seg=3); B.box(f2, (0, -.03, -.45), (.22, .29, .14), bevel=.05, seg=3); B.done(parent=j); s.L.append(j)
        s.mouth = empty('m', s.head, (0, -.52, -.03))
    def at(s, x, y, yaw=0, z=0): s.root.location = (x, y, z); s.root.rotation_euler = (0, 0, yaw); return s
    def common(s, t, head=(0, 0, 0), wag=1., open_=.0, flop=0.):
        s.neck.rotation_euler = (0, 0, 0); s.head.rotation_euler = (head[0], head[2], head[1]); s.jaw.rotation_euler = (open_, 0, 0); s.tail.rotation_euler = (-.75, 0, .75*wag*math.sin(t*15))
        for q, e in zip((-1, 1), s.ears): e.rotation_euler = (0, -q*(.08+.5*abs(flop)), 0)
    def stand(s, t, **k): s.hip.location.z = .62+.008*math.sin(t*5); s.hip.rotation_euler = (0, 0, 0); [setattr(j, 'rotation_euler', (0, 0, 0)) for j in s.L]; s.common(t, **k); return s
    def walk(s, t, sp=1.7, run=False, **k):
        a = t*sp*2*pi; m = .75 if run else .48; ph = (0, pi, pi, 0) if not run else (0, .5, pi, pi+.5)
        for j, p in zip(s.L, ph): j.rotation_euler = (m*math.sin(a+p), 0, 0)
        b = abs(math.sin(a)); s.hip.location.z = .62+(.14 if run else .035)*b; s.hip.rotation_euler = (.12*math.sin(a) if run else .02*math.sin(a*2), 0, 0); k.setdefault('flop', math.sin(a)*(.9 if run else .3)); s.common(t, **k); return s
    def sit(s, t, **k): s.hip.location.z = .53; s.hip.rotation_euler = (-.62, 0, 0); r = (.62, .62, -1.0, -1.0); [setattr(j, 'rotation_euler', (q, 0, 0)) for j, q in zip(s.L, r)]; h = k.pop('head', (0, 0, 0)); s.common(t, head=(h[0]+.60, h[1], h[2]), **k); s.tail.rotation_euler = (-1.7, 0, .5*k.get('wag', 1)*math.sin(t*13)); return s

def shoe(c='#7a4a2a'):
    B = Batch('shoe'); m = plain(c, .55, grain=.2); B.box(m, (0, -.05, .1), (.36, .5, .15), bevel=.055, seg=4); B.box(m, (0, .1, .2), (.33, .25, .2), bevel=.05, seg=4); B.box(plain('#d9c9a8', .8), (0, -.05, .02), (.375, .52, .05), bevel=.015); B.box(plain('#1c120c', .9), (0, .12, .3), (.22, .15, .02), bevel=0)
    for i in range(3): B.box(plain('#efe6d2', .8), (0, -.10+i*.07, .185+i*.022), (.2, .022, .018), (.3, 0, 0), bevel=.005)
    B.box(plain(c, .4), (.0, -.27, .1), (.3, .07, .11), bevel=.04, seg=3); return B.done()
