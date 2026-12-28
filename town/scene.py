"""Maplewick in 3D. build(season, after) puts the whole town into a Stage."""
import sys, os, math, random, bpy, bmesh
sys.path.insert(0, os.environ.get('FILM', '/home/claude/film')); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base import *
import layout as LY
from bpy_extras.object_utils import world_to_camera_view
pi = math.pi; ZL = {'v': .0}
def merge(root):
    bm = bmesh.new(); me = bpy.data.meshes.new(root.name+'_m'); i = 0; T = []
    for c in root.children:
        if c.type != 'MESH': T.append(c); continue
        n = len(bm.faces); bm.from_mesh(c.data); bm.faces.ensure_lookup_table()
        for f in bm.faces[n:]: f.material_index = i
        me.materials.append(c.data.materials[0]); i += 1
    for t in T:             # signs: letters become part of the mesh
        dg = bpy.context.evaluated_depsgraph_get(); m2 = bpy.data.meshes.new_from_object(t.evaluated_get(dg)); m2.transform(t.matrix_basis); n = len(bm.faces); bm.from_mesh(m2); bm.faces.ensure_lookup_table()
        for f in bm.faces[n:]: f.material_index = i
        me.materials.append(t.data.materials[0]); i += 1
    bm.to_mesh(me); bm.free()
    for c in list(root.children): bpy.data.objects.remove(c)
    bpy.data.objects.remove(root); return me
def put(me, x, y, yaw=0, z=0, s=1., rot=None):
    o = bpy.data.objects.new('i', me); bpy.context.scene.collection.objects.link(o); o.location = (x, y, z); o.rotation_euler = rot or (0, 0, yaw); o.scale = (s,)*3 if not isinstance(s, tuple) else s; return o
COLS = [('#efe3c8', '#a8553d', '#3f6f8f', '#7a3b26'), ('#f3d9a8', '#7f4a3a', '#5a8a4f', '#3f5f7f'), ('#e6cfc0', '#4f6f8a', '#a8463c', '#4a3226'), ('#dfe6d6', '#94503a', '#d9a13f', '#7a3b26'), ('#f1e0cf', '#6d5a78', '#4f7f8a', '#5c3a22'), ('#e9d7b0', '#b8613f', '#7a4f8f', '#2f5f54')]
def slab(B, x, y, z, w, d, h=.22): B.box(snowmat(), (x, y, z), (w, d, h), bevel=.09, seg=4)
def leafy(cols, seed, h=4.2, snow=False):
    B = Batch('tree'); R = random.Random(seed); B.cyl(wood('#6b4529'), (0, 0, 1.), .19, 2.1, r2=.13)
    for i in range(9): a = R.random()*6.28; B.ball(plain(R.choice(cols), .95, grain=.9), (math.cos(a)*R.uniform(.2, .78), math.sin(a)*R.uniform(.2, .78), 2.3+R.uniform(0, 1.35)), R.uniform(.58, .9), sub=2)
    return merge(B.done())
def bare(seed):
    B = Batch('bare'); R = random.Random(seed); w = wood('#5c4636'); B.cyl(w, (0, 0, 1.1), .17, 2.3, r2=.11)
    for i in range(9):
        a = i*2.4; e = R.uniform(.5, 1.0); L = R.uniform(.9, 1.5); d = Vector((math.cos(a)*math.cos(e), math.sin(a)*math.cos(e), math.sin(e))); p = Vector((0, 0, 1.5+i*.09)); q = p+d*L; B.cyl(w, tuple((p+q)/2), .07, L, tuple(d.to_track_quat('Z', 'Y').to_euler()), r2=.03, n=8); B.ball(snowmat(), tuple(q+Vector((0, 0, .03))), R.uniform(.22, .36), (1.1, 1.1, .55), sub=2)
    return merge(B.done())
def frame_win(B, x, y, z, w, h, fr, g): B.box(g, (x, y, z), (w, .08, h), bevel=.01); [B.box(fr, (x+q*(w/2+.05), y-.03, z), (.1, .14, h+.2), bevel=.01) for q in (-1, 1)]; [B.box(fr, (x, y-.03, z+q*(h/2+.05)), (w+.2, .14, .1), bevel=.01) for q in (-1, 1)]; B.box(fr, (x, y-.04, z), (.06, .08, h), bevel=0)
def sign(B, s, x, y, z, w, h, bg, fg, size): B.box(plain(bg, .6), (x, y, z), (w, .12, h), bevel=.04); return (s, size, fg, (x, y-.075, z))
def fin(B, T):
    o = B.done()
    for s, size, fg, loc in T:
        q = text(s, size, fg, loc, parent=o, extrude=.012)
        if s == 'HOSPITAL': q.data.materials[0] = glow('hsgn', '#f2fbff', .25)
    return merge(o)
def hospital(sn):
    B = Batch('hos'); w = plain('#eef2f4', .7); b = plain('#4aa3d8', .5); g = glow('hwin', '#ffe2a8', .2); B.box(w, (0, 0, 4.2), (16, 9, 8.4), bevel=.08); B.box(b, (0, 0, 8.5), (16.5, 9.5, .4), bevel=.05); B.box(w, (0, -5.4, 2.9), (6, 2.6, .35), bevel=.05); B.box(b, (0, -5.4, 3.15), (6.1, 2.7, .16), bevel=.03); [B.box(w, (x, -6.5, 1.4), (.3, .3, 2.8)) for x in (-2.7, 2.7)]
    for r in range(3):
        for i in range(7):
            if r == 0 and i in (2, 3, 4): continue
            B.box(g, (-6.3+i*2.1, -4.53, 1.7+r*2.6), (1.35, .08, 1.35), bevel=.01)
        [B.box(g, (-8.03, -2.7+i*2.7, 1.7+r*2.6), (.08, 1.35, 1.35), bevel=.01) for i in range(3)]
    B.box(glow('hdoor', '#cfe9ff', .4), (0, -4.56, 1.35), (3.0, .1, 2.6), bevel=.01); B.box(plain('#33414f', .3), (0, -4.62, 1.35), (.1, .1, 2.6), bevel=0)
    T = [sign(B, 'HOSPITAL', 0, -4.62, 7.35, 6.4, 1.25, '#4aa3d8', '#ffffff', .95)]
    if sn: slab(B, 0, 0, 8.8, 16.4, 9.4, .3); slab(B, 0, -5.4, 3.33, 6.0, 2.6)
    B.cyl(plain('#7d8790', .8), (0, .4, 8.75 if not sn else 8.98), 3., .1, n=40); B.cyl(plain('#f4d23a', .7), (0, .4, 8.79 if not sn else 9.0), 2.6, .1, n=40); B.cyl(plain('#7d8790', .8), (0, .4, 8.83 if not sn else 9.02), 2.3, .1, n=40); zz = 8.92 if not sn else 9.08; [B.box(plain('#ffffff', .7), (x, .4, zz), (.4, 2.2, .06), bevel=0) for x in (-.8, .8)]; B.box(plain('#ffffff', .7), (0, .4, zz), (1.6, .4, .06), bevel=0); return fin(B, T)
def school(sn):
    B = Batch('sch'); br = brick('#b9583f', '#a24b35', '#d9c9b0', scale=.8); w = plain('#f4efe2', .7); g = glow('swin', '#ffd58a', .2); B.box(br, (0, 0, 3.4), (19.5, 7.6, 6.8), bevel=0); B.box(w, (0, 0, 6.9), (20, 8.1, .3), bevel=.03); B.box(w, (0, 0, 3.45), (19.7, 7.8, .22), bevel=.02)
    for r in range(2):
        for i in range(7):
            if r == 0 and i == 3: continue
            frame_win(B, -8.1+i*2.7, -3.83, 1.8+r*3.3, 1.5, 1.7, w, g)
        [B.box(g, (-9.78, -2.2+i*2.2, 1.8+r*3.3), (.08, 1.3, 1.6), bevel=.01) for i in range(3)]
    B.box(plain('#2f7fa8', .5), (0, -3.86, 1.35), (2.2, .12, 2.7), bevel=.02); B.box(w, (0, -4.6, .12), (3.4, 1.7, .24), bevel=.03); T = [sign(B, 'SCHOOL', 0, -3.98, 3.45, 4.6, 1.05, '#f4efe2', '#2f5f8a', .82)]; slab(B, 0, 0, 7.12, 19.8, 7.9) if sn else None; return fin(B, T)
def hall(sn):
    B = Batch('hall'); w = plain('#f3ecdc', .7); g = glow('win', '#ffd58a', .2); r = plain('#3f6f8f', .6); B.box(w, (0, 0, 3.1), (14, 6.6, 6.2), bevel=.04); B.box(w, (0, -3.9, .25), (9.5, 2.4, .5), bevel=.03); [B.cyl(w, (x, -4.3, 3.0), .34, 5.2, n=24) for x in (-3.9, -1.3, 1.3, 3.9)]; B.box(w, (0, -4.0, 5.85), (9.4, 1.9, .55), bevel=.03)
    B.poly(w, [(-4.7, -4.95, 6.1), (4.7, -4.95, 6.1), (0, -4.95, 8.2)], 1.6)
    for q in (-1, 1): a = math.atan2(2.1, 4.7); B.box(r, (q*2.42, -3.4, 7.28), (5.5, 3.6, .2), (0, q*a, 0), bevel=.03); (B.box(snowmat(), (q*2.42, -3.4, 7.46), (5.5, 3.6, .2), (0, q*a, 0), bevel=.08, seg=3) if sn else None)
    for q in (-1, 1): B.box(r, (0, q*1.9, 7.1), (14.6, 4.4, .2), (q*-.42, 0, 0), bevel=.03); (B.box(snowmat(), (0, q*1.9, 7.28), (14.6, 4.3, .2), (q*-.42, 0, 0), bevel=.08, seg=3) if sn else None)
    [frame_win(B, x, -3.33, z, 1.2, 1.5, r, g) for x in (-5.9, 5.9) for z in (1.8, 4.6)]; [frame_win(B, x, -3.33, 4.6, 1.1, 1.3, r, g) for x in (-2.6, 0, 2.6)]; B.box(planks('#6b4529', .25), (0, -3.36, 1.75), (2.0, .12, 2.5), bevel=.02); [B.box(g, (-7.03, y, z), (.08, 1.2, 1.4), bevel=.01) for y in (-1.6, 1.6) for z in (1.8, 4.6)]
    T = [sign(B, 'TOWN HALL', 0, -5.0, 5.85, 5.4, .8, '#3f6f8f', '#ffffff', .62)]; B.cyl(plain('#c9ccd2', .3, .8), (8.6, -4.2, 4.0), .07, 8.0, n=10); B.box(plain('#e8554a', .7), (9.5, -4.2, 7.3), (1.7, .05, 1.0), bevel=.01); B.ball(plain('#e9b93c', .3, .8), (8.6, -4.2, 8.05), .14, sub=2); return fin(B, T)
def market(sn):
    B = Batch('mar'); w = plain('#f0ead8', .75); gr = plain('#4f9a54', .6); g = glow('mwin', '#ffe2a8', .2); B.box(w, (0, 0, 2.3), (16.4, 9, 4.6), bevel=.05); B.box(gr, (0, 0, 4.75), (16.9, 9.4, .4), bevel=.05); [B.box(g, (x, -4.54, 1.5), (4.6, .08, 2.3), bevel=.01) for x in (-5.4, 5.4)]; [B.box(plain('#ffffff', .6), (x+q*1.15, -4.6, 1.5), (.1, .1, 2.4), bevel=0) for x in (-5.4, 5.4) for q in (-2, -1, 0, 1, 2)]; B.box(glow('mdoor', '#ffe2a8', .2), (0, -4.55, 1.35), (2.6, .1, 2.6), bevel=.01)
    for i in range(16): x = -7.6+i*1.013; m = plain('#ffffff' if i % 2 else '#4f9a54', .85); B.box(m, (x, -5.3, 3.0), (1.013, 1.7, .07), (.32, 0, 0), bevel=0); B.cyl(m, (x, -6.1, 2.72), .506, .06, (pi/2, 0, 0), n=18)
    T = [sign(B, 'MARKET', 0, -4.62, 3.9, 5.6, 1.1, '#4f9a54', '#ffffff', .88)]; [B.box(plain('#c9803e', .8), (x, -6.4, .35), (1.3, .8, .7), bevel=.03) or [B.ball(plain(c, .6), (x-.4+k*.2, -6.4+.12*(k % 2), .76), .13, sub=2) for k in range(5)] for x, c in ((-6.6, '#e8455a'), (-4.9, '#ffb52e'), (4.9, '#7fc45a'), (6.6, '#ff8a2b'))]; slab(B, 0, 0, 5.02, 16.7, 9.2, .28) if sn else None; B.box(plain('#8d959e', .5), (4, 1.6, 5.3), (2.2, 1.6, 1.0), bevel=.05); return fin(B, T)
def police(sn):
    B = Batch('pol'); w = plain('#cfdbe6', .75); b = plain('#2f5f9a', .6); g = glow('win', '#ffd58a', .2); B.box(w, (0, 0, 2.4), (8.6, 6.4, 4.8), bevel=.05); B.box(b, (0, 0, 4.95), (9.1, 6.9, .35), bevel=.05); [frame_win(B, x, -3.23, 2.0, 1.5, 1.5, b, g) for x in (.9, 3.1)]; B.box(b, (-1.8, -3.25, 1.3), (1.5, .12, 2.6), bevel=.02); [B.box(g, (-4.33, y, 2.0), (.08, 1.3, 1.4), bevel=.01) for y in (-1.5, 1.5)]; T = [sign(B, 'POLICE', .6, -3.3, 3.85, 4.4, .95, '#2f5f9a', '#ffffff', .74)]; B.ball(glow('plamp', '#4f9aff', 1.5), (-1.8, -3.5, 3.0), .22, sub=2); slab(B, 0, 0, 5.2, 8.9, 6.7) if sn else None; return fin(B, T)
def barn(sn):
    B = Batch('barn'); r = planks('#b8453a', .3, 'xy'); w = plain('#f4efe2', .7); sm = shingle('#6a7480', '#4f5862'); B.box(r, (0, 0, 2.2), (10.5, 7.6, 4.4), bevel=0); hd = 4.4; rh = 3.2; L = math.hypot(hd, rh); a = math.atan2(rh, hd)
    for sy in (-1, 1): B.box(sm, (0, sy*hd/2, 4.4+rh/2), (11.4, L+.1, .18), (sy*-a, 0, 0), bevel=.02); (B.box(snowmat(), (0, sy*hd/2, 4.4+rh/2+.17), (11.5, L, .22), (sy*-a, 0, 0), bevel=.09, seg=4) if sn else None)
    [B.poly(r, [(q*5.25, -3.8, 4.4), (q*5.25, 3.8, 4.4), (q*5.25, 0, 7.4)]) for q in (-1, 1)]; B.box(w, (0, -3.86, 1.7), (3.6, .1, 3.4), bevel=.02); B.box(r, (0, -3.92, 1.65), (3.2, .1, 3.1), bevel=.01); [B.box(w, (0, -3.98, 1.65), (4.2, .06, .22), (0, q*.76, 0), bevel=0) for q in (-1, 1)]; B.cyl(plain('#c3ccd4', .4, .5), (8.2, 1.2, 4.2), 1.7, 8.4, n=32); B.ball(plain('#8d9aa6', .4, .5) if not sn else snowmat(), (8.2, 1.2, 8.4), 1.72, (1, 1, .6), sub=3); return fin(B, [])
def mill(sn):
    B = Batch('mill'); p = planks('#a5764a', .35, 'xy'); B.box(p, (0, 0, 2.3), (13.4, 8.4, 4.6), bevel=0); r = plain('#5f6b76', .6, .3)
    B.box(r, (0, 0, 5.15), (14.2, 9.6, .22), (.16, 0, 0), bevel=.03); (B.box(snowmat(), (0, 0, 5.35), (14.2, 9.5, .24), (.16, 0, 0), bevel=.09, seg=3) if sn else None); B.box(plain('#4a3a2c', .8), (1.5, -4.24, 1.7), (4.4, .1, 3.4), bevel=.02); T = [sign(B, 'SAWMILL', -3.6, -4.3, 3.6, 4.6, .9, '#6b4529', '#ffe9c0', .66)]
    for k, (n, z) in enumerate(((5, .4), (4, 1.05), (3, 1.7))): [B.cyl(wood('#8a5a35'), (-9.6, -2.4+i*.8+k*.4, z), .38, 4.2, (0, pi/2, 0), n=16) or B.cyl(plain('#e3bd8a', .8), (-9.6, -2.4+i*.8+k*.4, z), .33, 4.24, (0, pi/2, 0), n=16) for i in range(n)]
    return fin(B, T)
def bakery(sn):
    h = house('bak', 10.5, 7, '#f6e0b8', '#b8553d', '#c9473e', '#7a3b26', floors=2, snow=sn, shop=('#ffffff', '#e8604f'), seed=3, glass=glow('bwin', '#ffcf7a', .4)); B = Batch('bs'); w = wood('#6b4529'); B.box(w, (.6, -3.75, 3.35), (5.6, .14, 1.0), bevel=.05); cr = plain('#d99a4a', .75, grain=.2)
    [B.box(glow('bwin', '#ffcf7a', .4), (x, -3.55, 1.45), (1.7, .06, 1.6), bevel=.01) for x in (.4, 3.9)]; [B.box(w, (x+q*.9, -3.6, 1.45), (.12, .14, 1.8)) for x in (.4, 3.9) for q in (-1, 1)]; [B.box(w, (x, -3.6, z), (1.9, .14, .12)) for x in (.4, 3.9) for z in (.6, 2.3)]
    [B.box(cr, (-.1+i*.42, -3.68, .86), (.34, .16, .2), bevel=.07, seg=3) for i in range(3)]; [B.ball(cr, (3.4+i*.42, -3.68, .86), .15, (1.1, .7, .8), sub=2) for i in range(3)]
    B.box(plain('#b57a43', .8), (6.1, -4.1, .4), (1.3, .8, .8), bevel=.03); [B.cyl(cr, (5.75+i*.24, -4.1, 1.0), .08, .7, (.25, .1*i, 0), n=10) for i in range(4)]; B.box(plain('#7a4a2a', .5), (-4.9, -4.2, 2.9), (.1, 1.2, .1)); B.lathe(cr, [(.0, -.09), (.5, -.09), (.5, .09), (.0, .09)], (-4.9, -4.5, 2.3), rot=(0, pi/2, 0))
    o = B.done(); text('BAKERY', .8, '#ffe9c0', (.6, -3.84, 3.33), parent=o, extrude=.012); m1, m2 = merge(h), merge(o); return m1, m2
def car(c, sn=False):
    B = Batch('car'); m = plain(c, .3, .1); g = plain('#1d2733', .15); k = plain('#191a1d', .7); B.box(m, (0, 0, .75), (4.2, 1.9, .75), bevel=.18, seg=3); B.box(g, (-.15, 0, 1.35), (2.3, 1.66, .62), bevel=.2, seg=3); B.box(m if not sn else snowmat(), (-.15, 0, 1.70), (2.1, 1.64, .14 if not sn else .26), bevel=.05)
    [B.cyl(k, (x, y, .42), .42, .28, (pi/2, 0, 0), n=20) for x in (-1.3, 1.3) for y in (-.92, .92)]; [B.box(plain('#fff3c4', .2), (2.1, y, .8), (.05, .36, .2), bevel=.01) or B.box(plain('#d8353f', .3), (-2.1, y, .8), (.05, .36, .2), bevel=.01) for y in (-.6, .6)]; return merge(B.done())
def truck():
    B = Batch('trk'); o = plain('#f0912b', .4); w = plain('#f4f1ea', .5); k = plain('#191a1d', .7); g = plain('#1d2733', .15); B.box(w, (-1.4, 0, 2.0), (6.2, 2.5, 2.7), bevel=.08); B.box(o, (3.0, 0, 1.5), (2.2, 2.4, 2.0), bevel=.2, seg=3); B.box(g, (3.7, 0, 1.95), (.9, 2.1, .8), bevel=.1); B.box(plain('#3a3d44', .6), (0, 0, .55), (8.0, 1.6, .3), bevel=.03); [B.cyl(k, (x, y, .55), .55, .4, (pi/2, 0, 0), n=22) for x in (-3.4, -2.1, 2.9) for y in (-1.1, 1.1)]; B.box(o, (-1.4, -1.27, 2.0), (4.4, .04, .7), bevel=.01); return merge(B.done())
def boards():
    B = Batch('bd'); w = wood('#9a6b3f'); [B.box(w, (.06*math.sin(i*5), -.02*i, .5+i*.55), (2.0, .1, .3), (0, (-1)**i*.13+.05*i, 0), bevel=.02) for i in range(4)]; return merge(B.done())
def barric():
    B = Batch('wl'); w = wood('#8a5a35'); d = wood('#5c3a22'); [B.box(w, (-1.25+i*.5, 0, 1.0+.14*(i % 2)), (.44, .16, 2.0), bevel=.03) for i in range(6)]; [B.box(d, (0, .15, z), (3.1, .14, .22), bevel=.02) for z in (.6, 1.5)]; [B.cyl(d, (q*1.1, .75, .75), .09, 1.9, (.75, 0, 0), n=8) for q in (-1, 1)]; return merge(B.done())
def crate(): B = Batch('cr'); w = wood('#9a6b3f'); d = wood('#6b4529'); B.box(w, (0, 0, .55), (1.1, 1.1, 1.1), bevel=.04); [B.box(d, (0, q*.56, .55), (1.2, .07, .16), (0, r*.78, 0), bevel=.01) for q in (-1, 1) for r in (-1, 1)]; [B.box(d, (q*.52, r*.52, .55), (.14, .14, 1.16), bevel=.02) for q in (-1, 1) for r in (-1, 1)]; return merge(B.done())
def stall(c, sgn='PIES'):
    B = Batch('stl'); w = planks('#b57a43', .25, 'x'); d = wood('#7a4a2a'); B.box(w, (0, 0, .5), (3.0, 1.0, 1.0), bevel=.02); B.box(d, (0, 0, 1.03), (3.2, 1.2, .08), bevel=.02); [B.box(d, (q*1.45, .45, 1.6), (.1, .1, 3.2)) for q in (-1, 1)]
    for i in range(8): m = plain(c if i % 2 else '#ffffff', .85); B.box(m, (-1.4+i*.4, -.05, 3.1), (.4, 1.7, .06), (.32, 0, 0), bevel=0); B.cyl(m, (-1.4+i*.4, -.87, 2.83), .2, .05, (pi/2, 0, 0), n=16)
    for i, (x, y) in enumerate(((-1.1, -.2), (-.4, -.2), (.35, -.2), (1.1, -.2), (-.75, .25), (0, .25), (.75, .25))): B.cyl(plain('#d99a4a', .75, grain=.2), (x, y, 1.13), .29, .13, r2=.33, n=24); B.cyl(plain(('#c9324a', '#7a3fa0', '#ffb52e', '#e8604f', '#8a5a2a')[i % 5], .4), (x, y, 1.2), .26, .03, n=24); [B.box(plain('#e9b868', .75), (x, y, 1.225), (.5, .05, .02), (0, 0, a), bevel=0) for a in (0, pi/2)]
    T = [sign(B, sgn, 0, -.56, .52, 2.0, .62, '#fff3df', c, .44)]; return fin(B, T)
def mailbox():
    B = Batch('mb'); b = plain('#2f6fc4', .4); B.box(b, (0, 0, .95), (.8, .7, 1.2), bevel=.08, seg=3); B.cyl(b, (0, 0, 1.55), .4, .7, (pi/2, 0, 0), n=28); B.box(plain('#1b2f55', .5), (0, -.37, 1.3), (.5, .03, .09)); B.box(plain('#ffffff', .6), (0, -.365, .95), (.5, .02, .3)); [B.box(b, (q*.3, r*.25, .2), (.1, .1, .4)) for q in (-1, 1) for r in (-1, 1)]; return merge(B.done())
def build(season='autumn', after=False, W=1920, H=1080, smp=16, fest=False, clear=False):
    MATS.clear(); import actors; actors._FM.clear(); S = Stage(W, H); S.engine('CYCLES', smp); sn = season == 'winter'; R = random.Random(5); S.world('day', '#4f8fd6', '#ffe9cc', .80, clouds=1); S.world('wday', '#7f9fc4', '#f0f3f8', .95, clouds=1); S.world('sunset', '#5a6fb0', '#ffb066', .75, clouds=1); S.world('night', '#0a1130', '#2b3c74', .55, stars=.0)
    GR = N('gnd'); gc = GR.coord(); pal = {'autumn': ('#7f9a45', '#a3ae55'), 'spring': ('#5fa64a', '#86c45c'), 'winter': ('#dfe8f2', '#f4f8fc')}[season]; GR.color(GR.ramp(GR.noise(gc, .16, 5), [(.35, pal[0]), (.62, pal[1])])); GR.rough(.95)
    if sn: GR.bump(GR.noise(gc, .9, 4), .25, .15)
    RD = plain('#7a7f8b' if not sn else '#a9b4c2', .9, grain=.25); PV = plain('#cfc7b6' if not sn else '#e3e9f1', .9, grain=.2); WH = plain('#f3efe2' if not sn else '#dfe6ee', .8); g = Batch('ground')
    g.box(GR.m, (-69, 0, -1), (302, 440, 2), bevel=0); g.box(GR.m, (175, 0, -1), (150, 440, 2), bevel=0); st = brick('#a8a294', '#8f897b', scale=.7); [g.box(st, (x, 0, -.9), (.8, 440, 1.7), bevel=0) for x in (82.2, 99.8)]
    wa = N('water'); c = wa.coord(); wa.color(wa.ramp(wa.noise(c, .25, 4), [(.35, '#2f7fae'), (.65, '#4fa3cc')] if not sn else [(.35, '#a9cbe0'), (.65, '#dfeef7')])); wa.rough(.18 if not sn else .4); wa.bump(wa.noise(c, 1.6, 3), .3 if not sn else .08, .1); g.box(wa.m, (91, 0, -1.55), (18, 440, .3), bevel=0)
    for y in LY.H_: x0, x1 = -230, 80 if y else 250; g.box(PV, ((x0+x1)/2, y, .05), (x1-x0, 13, .12), bevel=0); g.box(RD, ((x0+x1)/2, y, .07), (x1-x0, 8.6, .12), bevel=0)
    for x in LY.V_: g.box(PV, (x, 0, .045), (12.4, 440, .12), bevel=0); g.box(RD, (x, 0, .075), (8.2, 440, .12), bevel=0)
    for y in LY.H_: [g.box(WH, (i*5, y, .14), (2.4, .22, .02), bevel=0) for i in range(-44, 48) if min(abs(i*5-q) for q in LY.V_) > 7 and (i*5 < 78 or y == 0)]
    for x in LY.V_:
        [g.box(WH, (x, i*5, .145), (.22, 2.4, .02), bevel=0) for i in range(-42, 43) if min(abs(i*5-q) for q in LY.H_) > 7]
        for y in LY.H_: [g.box(WH, (x-3.+k*1.0, y+q*5.4, .15), (.55, 1.6, .02), bevel=0) or g.box(WH, (x+q*5.2, y-3.3+k*1.1, .15), (1.6, .6, .02), bevel=0) for k in range(7) for q in (-1, 1)]
    sq = (14, 18, 32.6, 24.5); g.box(PV, (sq[0], sq[1], .08), (sq[2], sq[3], .12), bevel=0); fx, fy = LY.FOUNT; g.cyl(cobble() if not sn else plain('#d3dbe5', .9, grain=.4), (fx, fy, .12), 8.0, .12, n=48); s_ = plain('#b9b2a4', .8); g.cyl(s_, (fx, fy, .5), 3.3, .8, n=40); g.cyl(plain('#5fb8e6', .1) if not sn else plain('#d6eaf5', .3), (fx, fy, .88), 2.9, .1, n=40); g.cyl(s_, (fx, fy, 1.3), .5, 1.8, n=20); g.cyl(s_, (fx, fy, 2.2), 1.5, .25, n=30); g.cyl(plain('#8fd4f2', .1) if not sn else snowmat(), (fx, fy, 2.36), 1.3, .1, n=30)
    # bridge
    g.box(st, (91, 0, -.32), (19.6, 11.6, .6), bevel=.03); [g.box(st, (91, q*5.6, .75), (20, .6, 1.5), bevel=.05) for q in (-1, 1)]; [g.box(st, (x, q*5.6, 1.0), (.9, .9, 2.2), bevel=.05) for x in (82, 88, 94, 100) for q in (-1, 1)]; [g.cyl(st, (x, 0, -1.2), .9, 11.6, (pi/2, 0, 0), n=20) for x in (87, 95)]
    pr = planks('#8a6a48', .3, 'x'); g.box(pr, (85.0, -22, -.35), (7.5, 2.4, .2), bevel=.02); [g.cyl(wood('#5c3a22'), (x, -22+q*1.1, -1.0), .14, 2.0, n=10) for x in (83, 85.5, 88) for q in (-1, 1)]
    if season != 'winter': [g.box(plain('#6b4a2c' if k % 2 else '#7f5a35', .95, grain=.6), (-85+k*2.2, -78, .06), (2.2, 34, .16), bevel=.03) for k in range(12)]; [g.ball(plain('#e8902a' if season == 'autumn' else '#6fbf3f', .7, grain=.2), (-85+k*2.2, -92+j*2.6, .32), .42, (1, 1, .8), sub=2) for k in range(0, 12, 2) for j in range(12)]
    g.done()
    # houses
    gl = [glow('win', '#ffd58a', .2), glow('wind', '#6f86a3', .0)]; HO = {}
    def hm(i, w, lit):
        k = (i, w, lit)
        if k not in HO: HO[k] = merge(house(f'h{i}', w, 6., *COLS[i], floors=2, seed=i*7+int(w*10), snow=sn, shop=None, glass=gl[0 if lit else 1]))
        return HO[k]
    nh = merge(house('nina', 7.3, 6., '#f6ead8', '#7a5fa8', '#ff9dbb', '#ffcf4a', floors=2, seed=8, snow=sn, glass=glow('nwin', '#ffd58a', .2)))
    bd, br, cr = (boards(), barric(), crate()) if after else (None,)*3; S.info = {}
    for b in LY.B:
        k = b['kind']
        if k == 'house':
            put(nh if b.get('tag') == 'nina' else hm(b['style'], b['w'], R.random() < .72), b['x'], b['y'], b['yaw'])
            if after and R.random() < .55 and not b['yaw']: put(bd, b['x']-b['w']*.22, b['y']-3.3); put(bd, b['x']+b['w']*.22, b['y']-3.3, z=.25, s=(.8, 1, .7))
        elif k == 'bakery': [put(m, b['x'], b['y']) for m in bakery(sn)]
        else: put(globals()[k](sn), b['x'], b['y'])
    TW = merge(tower(sn)); S.tower = put(TW, *LY.TOWER)
    # trees, lamps
    au = [['#d9812b', '#e59a34', '#c9682a'], ['#c94f2e', '#d9682f', '#b8432a'], ['#e3b53a', '#edc552', '#d9a02f'], ['#8fa03f', '#a3ae4a', '#7f9437']]; sp = [['#5d9c3f', '#6fae49', '#4d8a37'], ['#ffb3cf', '#ff9dbf', '#ffc9dd'], ['#7fbf4f', '#93cf5f', '#6fae49'], ['#ffffff', '#ffe3ee', '#ffd0e0']]
    LF = [bare(i) for i in range(4)] if sn else [leafy((au if season == 'autumn' else sp)[i], i) for i in range(4)]; PI = [merge(tree(snow=sn, seed=i+4, pine=True, h=4.6+i*.9)) for i in range(2)]
    for x, y, i, s in LY.TREES: put(LF[i] if i < 4 else PI[i-4], x, y, x*3.1, s=s)
    for x, y, i, s in LY.WOOD: put(PI[i % 2] if (i > 1 if season != 'spring' else i > 1) else LF[(int(abs(x)) % 4)], x, y, x*3.1, s=s*1.15)
    put(mailbox(), -12.6, 5.0, 0, .1)
    if fest:
        for i, (x, y, a, c) in enumerate(((4.0, 27.2, 0, '#e8455a'), (9.5, 27.6, 0, '#ff9d2e'), (15.0, 27.6, 0, '#7a4fa0'), (1.6, 21.0, -pi/2, '#3f9a5a'), (1.6, 15.5, -pi/2, '#3f86c9'))): put(stall(c), x, y, a, .1)
        for p, q in (((-1, 6.4, 5.2), (29, 6.4, 5.2)), ((-1, 6.4, 5.2), (-1, 29, 5.2)), ((-1, 29, 5.2), (29, 29, 5.2)), ((-1, 6.4, 5.2), (LY.FOUNT[0], LY.FOUNT[1], 6.2)), ((29, 6.4, 5.2), (LY.FOUNT[0], LY.FOUNT[1], 6.2)), ((LY.FOUNT[0], LY.FOUNT[1], 6.2), (-1, 29, 5.2)), ((LY.FOUNT[0], LY.FOUNT[1], 6.2), (29, 29, 5.2))): bunting(p, q, n=26, sag=1.0)
        po = Batch('pole'); [po.cyl(wood('#8a5a35'), (x, y, 2.7), .1, 5.4, n=10) for x, y in ((-1, 6.4), (29, 6.4), (-1, 29), (29, 29))]; po.cyl(wood('#8a5a35'), (*LY.FOUNT, 4.3), .08, 4.0, n=10); po.done()
    LP = merge(lamp_post(sn)); S.lampsL = []
    for x, y in LY.LAMPS: put(LP, x, y)
    BE = merge(bench(sn)); [put(BE, LY.FOUNT[0]+6.4*math.cos(a), LY.FOUNT[1]+6.4*math.sin(a), a+pi/2+pi) for a in (.2, 1.7, 3.2, 4.7)]
    CA = [car(c, sn) for c in ('#e0483e', '#3f86c9', '#f2b92e', '#f4f4f0', '#4f9a54')]; cars = ((-70, -38.2, 0, 0), (-24, 2.2, pi, 1), (20, 38.1, 0, 3), (50, -2.2, 0, 4), (-54.2, 22, pi/2, 1), (-49.8, -20, -pi/2, 3), (30, -33.8, pi, 0), (72, -38, 0, 2)) if not after else ((-70, -36.4, .5, 0), (-30, 1.2, 2.5, 1), (18, 37.0, -.6, 3), (47, -1.0, .7, 4), (-51.8, 20, 1.1, 1), (-50.4, -18, -2.2, 3), (28, -35, 2.4, 0), (70, -36.6, -.4, 2), (34.5, 12, 1.9, 2), (3, 1.6, .35, 0))
    [put(CA[k], x, y, a, .13) for x, y, a, k in cars]; S.truck = put(truck(), 97.5, .6, 0, 0, rot=(pi/2-.04, 0, .35)); S.truck.location.z = 1.45
    if after:
        bx, by = LY.SPEC['bakery']['x'], LY.SPEC['bakery']['y']-3.5
        [put(br, bx-5+i*2.9, by-3.3-.2*(i % 2), .06*(-1)**i, .1) for i in range(5) if i != 1 and not clear]; [put(cr, x, y, a, .1) for x, y, a in ((bx+8.4, by-2.6, .3), (bx+7.7, by-1.3, .9), (-3, -4.5, .4), (35, 5.2, 1.0), (60, 2.5, .2)) if not (clear and x < 0)]; [put(br, 55+i*3, 6.2, .1*(-1)**i, .1) for i in range(4)]
        P = Batch('pap'); m = plain('#f4efe2', .9); [P.box(m, (R.uniform(-85, 78), R.choice(LY.H_)+R.uniform(-5, 5), .17), (.45, .32, .015), (0, 0, R.uniform(0, 3)), bevel=0) for _ in range(150)]; P.done() if not sn else None
    return S
def lamps(S, e, col='#ffc27a', only=None):
    """street lights that really light the street"""
    if not S.lampsL:
        for x, y in LY.LAMPS: l = S.light('POINT', (x, y, 3.0), 0, hexc(col)[:3], .3); S.lampsL.append((l, x, y))
    for l, x, y in S.lampsL: l.data.energy = e if only is None or only(x, y) else 0
def cam(S, x, y, z, width, W, H):
    """orthographic camera, middle of the picture at world x,y,z; width = units across"""
    c = S.cam; c.data.type = 'ORTHO'; c.data.sensor_fit = 'HORIZONTAL'; c.data.ortho_scale = width; r = S.sc.render; r.resolution_x, r.resolution_y = W, H; D = 260; f = Vector((LY.FX, LY.FY, LY.FZ)); c.location = Vector((x, y, z))-f*D; c.rotation_euler = f.to_track_quat('-Z', 'Y').to_euler(); c.data.clip_end = 900; c.data.clip_start = 1.; c.data.dof.use_dof = False
def light(S, m, season='autumn'):
    set_glow('swin', {'day': .35, 'sunset': 2.6, 'night': 3.4}.get(m, 0.))
    """day, sunset, night (street lights and windows on), dark (only the bakery is lit)"""
    sn = season == 'winter'; W = lambda n, v, h=None: set_glow(n, v)
    if m == 'day': S.mood('day' if not sn else 'wday', 4.4 if not sn else 3.4, (1, .90, .74) if not sn else (1, .95, .88), (.86, 0, -1.02), .55, (.74, .83, 1), exp=.10 if not sn else -.18, win=.35, lamp=.2); lamps(S, 0); [set_glow(n, v) for n, v in (('hwin', .3), ('hdoor', .4), ('mwin', .4), ('mdoor', .4), ('bwin', .9), ('nwin', .3), ('plamp', 1.))]
    if m == 'sunset': S.mood('sunset', 3.6, (1, .58, .30), (1.18, 0, -1.25), .55, (.62, .60, 1), exp=.18, win=2.6, lamp=5.); lamps(S, 130); [set_glow(n, v) for n, v in (('hwin', 2.4), ('hdoor', 2.4), ('mwin', 2.4), ('mdoor', 2.4), ('bwin', 3.2), ('nwin', 2.6), ('plamp', 5))]
    if m in ('night', 'dark'):
        k = m == 'night'; S.mood('night', .55 if not sn else .7, (.45, .58, 1), (.9, 0, .7), .30 if not sn else .36, (.35, .48, 1), exp=.55, win=3.4 if k else .0, lamp=9. if k else 0); lamps(S, 260 if k else 0); [set_glow(n, v) for n, v in (('hwin', 3.2 if k else .0), ('hdoor', 3.0 if k else .0), ('mwin', 1.4 if k else 0), ('mdoor', 1.4 if k else 0), ('bwin', 5.0), ('nwin', 3.4 if k else 0), ('plamp', 8 if k else 0))]
    if m != 'sign': set_glow('hsgn', .25 if m in ('day', 'sunset') else 2.2 if m == 'night' else .02)
    if m == 'off': light(S, 'dark', season); set_glow('bwin', 0.)
    if m == 'fires': light(S, 'dark', season); [set_glow(n, v) for n, v in (('win', 2.6), ('nwin', 2.8), ('bwin', 3.4), ('swin', .0), ('hwin', .5))]
    if m == 'gym':
        light(S, 'dark', season); set_glow('bwin', 0.); set_glow('swin', 7.)
        if not getattr(S, 'gymL', None): S.gymL = [S.light('AREA', (x, 43.6, 3.2), 0, hexc('#ffc27a')[:3], 3.) for x in (-37, -31, -25)]; [setattr(l, 'rotation_euler', (-.9, 0, 0)) for l in S.gymL]
        [setattr(l.data, 'energy', 420) for l in S.gymL]
    elif getattr(S, 'gymL', None): [setattr(l.data, 'energy', 0) for l in S.gymL]
    if m == 'dawn': S.mood('wday', 5.2, (1, .62, .30), (1.26, 0, -1.02), .42, (.55, .62, 1), exp=.12, win=1.2, lamp=1.); lamps(S, 0); [set_glow(n, v) for n, v in (('hwin', .5), ('hdoor', .5), ('mwin', .4), ('mdoor', .4), ('bwin', 2.), ('nwin', 1.2), ('plamp', 1.), ('swin', 3.))]
    if m == 'sign': light(S, 'dark', season); set_glow('hsgn', 7.)
