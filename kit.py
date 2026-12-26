"""Building kit: materials, mesh batches, town pieces. Everything original, procedural."""
import bpy, bmesh, math, random, os
from mathutils import Matrix, Vector, Euler
HERE = os.path.dirname(os.path.abspath(__file__))
MATS = {}

def hexc(h, a=1):
    h = h.lstrip('#'); c = [int(h[i:i+2], 16)/255 for i in (0, 2, 4)]
    return tuple((x/12.92 if x <= .04045 else ((x+.055)/1.055)**2.4) for x in c) + (a,)

class N:
    """tiny node helper"""
    def __init__(s, name):
        s.m = bpy.data.materials.new(name); s.m.use_nodes = True
        s.t = s.m.node_tree; s.b = next(n for n in s.t.nodes if n.type == 'BSDF_PRINCIPLED')
    def new(s, typ, **kw):
        n = s.t.nodes.new(typ)
        for k, v in kw.items(): setattr(n, k, v)
        return n
    def link(s, a, b): s.t.links.new(a, b)
    def coord(s, kind='Object'):
        return s.new('ShaderNodeTexCoord').outputs[kind]
    def ramp(s, fac, stops):
        r = s.new('ShaderNodeValToRGB'); s.link(fac, r.inputs[0]); e = r.color_ramp.elements
        while len(e) < len(stops): e.new(.5)
        for el, (p, c) in zip(e, stops): el.position = p; el.color = c if not isinstance(c, str) else hexc(c)
        return r.outputs[0]
    def noise(s, vec, scale, detail=3):
        n = s.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = scale; n.inputs['Detail'].default_value = detail
        if vec: s.link(vec, n.inputs['Vector'])
        return n.outputs[0]
    def math(s, op, a, b=0.):
        n = s.new('ShaderNodeMath', operation=op)
        for i, v in enumerate((a, b)):
            if isinstance(v, (int, float)): n.inputs[i].default_value = v
            else: s.link(v, n.inputs[i])
        return n.outputs[0]
    def mix(s, f, a, b, mode='MIX'):
        n = s.new('ShaderNodeMix', data_type='RGBA', blend_type=mode)
        for i, v in ((0, f), (6, a), (7, b)):
            if isinstance(v, str): v = hexc(v)
            if isinstance(v, (int, float, tuple)): n.inputs[i].default_value = v
            else: s.link(v, n.inputs[i])
        return n.outputs[2]
    def bump(s, h, strength=.4, dist=.03):
        b = s.new('ShaderNodeBump'); b.inputs['Strength'].default_value = strength; b.inputs['Distance'].default_value = dist
        s.link(h, b.inputs['Height']); s.link(b.outputs[0], s.b.inputs['Normal'])
    def color(s, c): s.link(c, s.b.inputs['Base Color'])
    def rough(s, r): s.b.inputs['Roughness'].default_value = r
    def wallcoord(s):
        p = s.new('ShaderNodeSeparateXYZ'); s.link(s.coord(), p.inputs[0])
        c = s.new('ShaderNodeCombineXYZ'); s.link(s.math('ADD', p.outputs[0], p.outputs[1]), c.inputs[0]); s.link(p.outputs[2], c.inputs[1])
        return c.outputs[0]

def plain(h, rough=.6, metal=0, emit=0, grain=.0):
    k = ('p', h, rough, metal, emit, grain)
    if k in MATS: return MATS[k]
    n = N('p'+h); n.b.inputs['Base Color'].default_value = hexc(h); n.rough(rough); n.b.inputs['Metallic'].default_value = metal
    if emit: n.b.inputs['Emission Color'].default_value = hexc(h); n.b.inputs['Emission Strength'].default_value = emit
    if grain: n.bump(n.noise(n.coord(), 60), grain, .01)
    MATS[k] = n.m; return n.m

def glow(name, h, strength):
    """emissive whose strength can be changed later (windows, lamps)"""
    if name in MATS: return MATS[name]
    n = N(name); n.b.inputs['Base Color'].default_value = hexc(h); n.b.inputs['Emission Color'].default_value = hexc(h)
    n.b.inputs['Emission Strength'].default_value = strength; n.rough(.25); MATS[name] = n.m; return n.m
def set_glow(name, v, h=None):
    if name in MATS:
        b = next(x for x in MATS[name].node_tree.nodes if x.type == 'BSDF_PRINCIPLED'); b.inputs['Emission Strength'].default_value = v
        if h: b.inputs['Emission Color'].default_value = hexc(h); b.inputs['Base Color'].default_value = hexc(h)

def cobble(snow=0.):
    k = ('cobble', snow)
    if k in MATS: return MATS[k]
    n = N('cobble'); c = n.coord()
    nz = n.noise(c, 1.3); warp = n.new('ShaderNodeVectorMath', operation='ADD'); n.link(c, warp.inputs[0])
    v = n.new('ShaderNodeTexVoronoi', feature='DISTANCE_TO_EDGE'); v.inputs['Scale'].default_value = 2.1; n.link(c, v.inputs['Vector'])
    w = n.new('ShaderNodeTexVoronoi', feature='F1'); w.inputs['Scale'].default_value = 2.1; n.link(c, w.inputs['Vector'])
    sep = n.new('ShaderNodeSeparateColor'); n.link(w.outputs['Color'], sep.inputs[0])
    stone = n.ramp(sep.outputs[0], [(0, '#8d8a86'), (.35, '#b5b0a6'), (.65, '#cfc8ba'), (1, '#a59c90')])
    stone = n.mix(.35, stone, n.ramp(n.noise(c, 9, 5), [(.3, '#6f6a64'), (.7, '#e6dfd2')]), 'OVERLAY')
    gap = n.ramp(v.outputs[0], [(0.015, (0, 0, 0, 1)), (.07, (1, 1, 1, 1))])
    col = n.mix(gap, '#5b5148', stone)
    h = n.ramp(v.outputs[0], [(0, (0, 0, 0, 1)), (.13, (1, 1, 1, 1))])
    if snow:
        big = n.ramp(n.math('ADD', n.noise(c, .55, 4), n.math('MULTIPLY', gap, -.10)), [(.40-snow*.35, (1, 1, 1, 1)), (.47-snow*.35, (0, 0, 0, 1))])
        big2 = n.math('SUBTRACT', 1., big)
        col = n.mix(big2, col, '#eef3fb')
    n.color(col); n.rough(.78); n.bump(h, .75, .05); MATS[k] = n.m; return n.m

def snowmat():
    if 'snow' in MATS: return MATS['snow']
    n = N('snow'); c = n.coord(); n.b.inputs['Base Color'].default_value = hexc('#eef4fc'); n.rough(.7)
    n.b.inputs['Subsurface Weight'].default_value = .0
    n.bump(n.noise(c, 2.2, 6), .5, .12); MATS['snow'] = n.m; return n.m

def grass():
    if 'grass' in MATS: return MATS['grass']
    n = N('grass'); c = n.coord(); n.color(n.ramp(n.noise(c, 7, 6), [(.3, '#4c8a35'), (.7, '#83bb4c')])); n.rough(.9)
    n.bump(n.noise(c, 40, 4), .6, .05); MATS['grass'] = n.m; return n.m

def brick(a='#c9b79a', b='#a8937a', mortar='#7a6c5c', scale=1.0, w=.62, h=.3):
    k = ('brick', a, b, scale, w)
    if k in MATS: return MATS[k]
    n = N('brick'); wc = n.wallcoord()
    br = n.new('ShaderNodeTexBrick'); n.link(wc, br.inputs['Vector']); br.offset = .5
    for nm, v in (('Color1', hexc(a)), ('Color2', hexc(b)), ('Mortar', hexc(mortar)), ('Scale', scale), ('Mortar Size', .025), ('Mortar Smooth', .35), ('Bias', 0.), ('Brick Width', w), ('Row Height', h)):
        br.inputs[nm].default_value = v
    col = n.mix(.4, br.outputs[0], n.ramp(n.noise(n.coord(), 5, 5), [(.3, '#70675c'), (.7, '#f2e8d6')]), 'OVERLAY')
    n.color(col); n.rough(.85); n.bump(n.math('SUBTRACT', 1., br.outputs[1]), .8, .04); MATS[k] = n.m; return n.m

def plaster(h='#efe3c8'):
    k = ('plaster', h)
    if k in MATS: return MATS[k]
    n = N('plaster'); c = n.coord(); n.color(n.mix(.3, h, n.ramp(n.noise(c, 2.2, 6), [(.35, '#8f8675'), (.65, '#fff8e8')]), 'OVERLAY')); n.rough(.9)
    n.bump(n.noise(c, 14, 5), .35, .03); MATS[k] = n.m; return n.m

def wood(h='#7a4a2a', dark=None, scale=1., rough=.65):
    k = ('wood', h, scale)
    if k in MATS: return MATS[k]
    n = N('wood'); c = n.coord(); mp = n.new('ShaderNodeMapping'); n.link(c, mp.inputs[0]); mp.inputs['Scale'].default_value = (9*scale, 9*scale, 1.1*scale)
    nz = n.noise(mp.outputs[0], 1.6, 6); r, g, b, _ = hexc(h)
    n.color(n.ramp(nz, [(.3, (r*.5, g*.48, b*.45, 1)), (.55, (r, g, b, 1)), (.75, (min(1, r*1.35), min(1, g*1.35), min(1, b*1.3), 1))])); n.rough(rough)
    n.bump(nz, .3, .02); MATS[k] = n.m; return n.m

def planks(h='#9a6a40', w=.28, axis='x'):
    k = ('planks', h, w, axis)
    if k in MATS: return MATS[k]
    n = N('planks'); p = n.new('ShaderNodeSeparateXYZ'); n.link(n.coord(), p.inputs[0])
    u = {'x': p.outputs[0], 'y': p.outputs[1], 'xy': n.math('ADD', p.outputs[0], p.outputs[1])}[axis]
    f = n.math('DIVIDE', u, w); cell = n.math('FLOOR', f); fr = n.math('FRACT', f)
    edge = n.math('MINIMUM', fr, n.math('SUBTRACT', 1., fr)); gap = n.ramp(edge, [(.02, (0, 0, 0, 1)), (.07, (1, 1, 1, 1))])
    wn = n.new('ShaderNodeTexWhiteNoise', noise_dimensions='1D'); n.link(cell, wn.inputs['W'])
    mp = n.new('ShaderNodeMapping'); n.link(n.coord(), mp.inputs[0]); mp.inputs['Scale'].default_value = (7, 1.0, 1.0) if axis != 'y' else (1, 7, 1)
    nz = n.noise(mp.outputs[0], 2.2, 6); r, g, b, _ = hexc(h)
    col = n.ramp(nz, [(.3, (r*.55, g*.52, b*.5, 1)), (.7, (min(1, r*1.25), min(1, g*1.25), min(1, b*1.2), 1))])
    col = n.mix(.35, col, n.ramp(wn.outputs[0], [(0, '#5a5048'), (1, '#efe4d6')]), 'OVERLAY'); col = n.mix(gap, (r*.12, g*.1, b*.1, 1), col)
    n.color(col); n.rough(.6); n.bump(gap, .6, .02); MATS[k] = n.m; return n.m

def shingle(a='#a8553d', b='#7c3b2d'):
    k = ('shingle', a)
    if k in MATS: return MATS[k]
    n = N('shingle'); p = n.new('ShaderNodeSeparateXYZ'); n.link(n.coord(), p.inputs[0]); c = n.new('ShaderNodeCombineXYZ')
    n.link(p.outputs[0], c.inputs[0]); n.link(n.math('MULTIPLY', p.outputs[2], 1.45), c.inputs[1])
    br = n.new('ShaderNodeTexBrick'); n.link(c.outputs[0], br.inputs['Vector']); br.offset = .5
    for nm, v in (('Color1', hexc(a)), ('Color2', hexc(b)), ('Mortar', (.02, .012, .01, 1)), ('Scale', 1.), ('Mortar Size', .018), ('Mortar Smooth', .5), ('Bias', 0.), ('Brick Width', .34), ('Row Height', .27)): br.inputs[nm].default_value = v
    fr = n.math('FRACT', n.math('DIVIDE', n.math('MULTIPLY', p.outputs[2], 1.45), .27))
    col = n.mix(.3, br.outputs[0], n.ramp(fr, [(0, '#e9dccc'), (1, '#4b4038')]), 'OVERLAY'); n.color(col); n.rough(.8)
    n.bump(n.math('SUBTRACT', n.math('SUBTRACT', 1., fr), br.outputs[1]), .9, .06); MATS[k] = n.m; return n.m

def gingham(a='#d8434f'):
    k = ('ging', a)
    n = N('ging'); ch = n.new('ShaderNodeTexChecker'); ch.inputs['Scale'].default_value = 6; n.link(n.coord(), ch.inputs[0]); ch.inputs[1].default_value = hexc(a); ch.inputs[2].default_value = hexc('#fff5ea'); n.color(ch.outputs[0]); MATS[k] = n.m; return n.m

def ball_mat(style, a, b='#ffffff'):
    k = ('ball', style, a, b)
    if k in MATS: return MATS[k]
    n = N('ball'); c = n.coord(); p = n.new('ShaderNodeSeparateXYZ'); n.link(c, p.inputs[0])
    if style == 'stripe':
        f = n.ramp(n.math('ABSOLUTE', p.outputs[2]), [(.075, (0, 0, 0, 1)), (.09, (1, 1, 1, 1))]); col = n.mix(f, b, a)
    elif style == 'soccer':
        v = n.new('ShaderNodeTexVoronoi', feature='F1'); v.inputs['Scale'].default_value = 5.4; v.inputs['Randomness'].default_value = .35; n.link(c, v.inputs['Vector'])
        col = n.ramp(v.outputs['Distance'], [(.30, a), (.33, b)])
    elif style == 'beach':
        at = n.math('ARCTAN2', p.outputs[1], p.outputs[0]); f = n.math('FRACT', n.math('MULTIPLY', at, 3/math.pi)); col = n.mix(n.math('GREATER_THAN', f, .5), a, b)
    elif style == 'basket':
        m = n.math('MINIMUM', n.math('ABSOLUTE', p.outputs[0]), n.math('ABSOLUTE', p.outputs[2])); col = n.mix(n.ramp(m, [(.008, (0, 0, 0, 1)), (.016, (1, 1, 1, 1))]), '#2a1a12', a)
    else: col = n.mix(.0, a, a)
    n.color(col); n.rough(.42); n.bump(n.noise(c, 40), .1, .01); MATS[k] = n.m; return n.m

# ---------------------------------------------------------------- mesh batch
class Batch:
    """collect primitives per material, make one object per material"""
    def __init__(s, name): s.name = name; s.bm = {}
    def _get(s, mat):
        if mat.name not in s.bm: s.bm[mat.name] = (mat, bmesh.new())
        return s.bm[mat.name][1]
    def _add(s, mat, tmp, M, smooth):
        for f in tmp.faces: f.smooth = smooth
        tmp.transform(M); me = bpy.data.meshes.new('t'); tmp.to_mesh(me); tmp.free(); s._get(mat).from_mesh(me); bpy.data.meshes.remove(me)
    @staticmethod
    def M(loc, rot=(0, 0, 0), sc=(1, 1, 1)): return Matrix.LocRotScale(Vector(loc), Euler(rot), Vector(sc))
    def box(s, mat, loc, size, rot=(0, 0, 0), bevel=.02, seg=2):
        b = bmesh.new(); bmesh.ops.create_cube(b, size=1); bmesh.ops.scale(b, vec=size, verts=b.verts)
        if bevel: bmesh.ops.bevel(b, geom=b.edges[:], offset=min(bevel, min(size)*.45), segments=seg, profile=.5, affect='EDGES')
        s._add(mat, b, s.M(loc, rot), bevel > 0 and seg > 2)
    def cyl(s, mat, loc, r, h, rot=(0, 0, 0), r2=None, n=24, smooth=True, bevel=0):
        b = bmesh.new(); bmesh.ops.create_cone(b, cap_ends=True, segments=n, radius1=r, radius2=r if r2 is None else r2, depth=h)
        if bevel: bmesh.ops.bevel(b, geom=[e for e in b.edges if any(len(f.verts) > 4 for f in e.link_faces)], offset=bevel, segments=3, profile=.5, affect='EDGES')
        for f in b.faces: f.smooth = smooth and len(f.verts) <= 4
        b.transform(s.M(loc, rot)); me = bpy.data.meshes.new('t'); b.to_mesh(me); b.free(); s._get(mat).from_mesh(me); bpy.data.meshes.remove(me)
    def ball(s, mat, loc, r, sc=(1, 1, 1), rot=(0, 0, 0), sub=3):
        b = bmesh.new(); bmesh.ops.create_icosphere(b, subdivisions=sub, radius=r); s._add(mat, b, s.M(loc, rot, sc), True)
    def poly(s, mat, pts, thick=0):
        b = bmesh.new(); vs = [b.verts.new(p) for p in pts]; b.faces.new(vs)
        if thick:
            b.normal_update(); b.faces.ensure_lookup_table(); nn = Vector(b.faces[0].normal)*thick
            r = bmesh.ops.extrude_face_region(b, geom=b.faces[:])
            bmesh.ops.translate(b, vec=nn, verts=[v for v in r['geom'] if isinstance(v, bmesh.types.BMVert)])
        bmesh.ops.recalc_face_normals(b, faces=b.faces); s._add(mat, b, Matrix(), False)
    def lathe(s, mat, prof, loc=(0, 0, 0), n=32, rot=(0, 0, 0)):
        b = bmesh.new(); rings = []
        for r, z in prof: rings.append([b.verts.new((r*math.cos(2*math.pi*i/n), r*math.sin(2*math.pi*i/n), z)) for i in range(n)] if r > 1e-5 else [b.verts.new((0, 0, z))])
        for a, c in zip(rings, rings[1:]):
            for i in range(n):
                j = (i+1) % n
                if len(a) == 1: b.faces.new((a[0], c[i], c[j]))
                elif len(c) == 1: b.faces.new((a[i], a[j], c[0]))
                else: b.faces.new((a[i], a[j], c[j], c[i]))
        bmesh.ops.recalc_face_normals(b, faces=b.faces); s._add(mat, b, s.M(loc, rot), True)
    def done(s, parent=None, loc=(0, 0, 0), rot=(0, 0, 0), sc=(1, 1, 1), coll=None):
        root = bpy.data.objects.new(s.name, None); (coll or bpy.context.scene.collection).objects.link(root)
        for i, (mat, b) in enumerate(s.bm.values()):
            me = bpy.data.meshes.new(s.name); b.to_mesh(me); b.free(); me.materials.append(mat)
            o = bpy.data.objects.new(f'{s.name}.{i}', me); (coll or bpy.context.scene.collection).objects.link(o); o.parent = root
        s.bm = {}
        if parent: root.parent = parent
        root.location = loc; root.rotation_euler = rot; root.scale = sc
        return root

def kids(o):
    r = [o]
    for c in o.children: r += kids(c)
    return r
def show(o, on):
    for c in kids(o): c.hide_render = not on

def text(s, size, h, loc, rot=(math.pi/2, 0, 0), parent=None, font='Poppins-Bold.ttf', coll=None, extrude=.002):
    c = bpy.data.curves.new('txt', 'FONT'); c.body = s; c.size = size; c.align_x = 'CENTER'; c.align_y = 'CENTER'; c.extrude = extrude
    p = os.path.join(HERE, font)
    if os.path.exists(p): c.font = bpy.data.fonts.load(p, check_existing=True)
    c.materials.append(plain(h, .6)); o = bpy.data.objects.new('txt', c); (coll or bpy.context.scene.collection).objects.link(o)
    if parent: o.parent = parent
    o.location = loc; o.rotation_euler = rot; return o

# ---------------------------------------------------------------- town pieces
def window(B, x, y, z, w=1., h=1.2, frame='#5a3520', glass=None, shut=None, box=False, snow=False, broken=False):
    """on a wall facing -Y at depth y"""
    f = wood(frame); g = glass or glow('win', '#ffd58a', .0)
    if not broken: B.box(g, (x, y-.01, z), (w, .04, h), bevel=0)
    for sx in (-1, 1): B.box(f, (x+sx*(w/2+.04), y-.05, z), (.11, .16, h+.22))
    for sz in (-1, 1): B.box(f, (x, y-.05, z+sz*(h/2+.05)), (w+.26, .18, .12))
    if not broken:
        B.box(f, (x, y-.04, z), (.06, .08, h)); B.box(f, (x, y-.04, z+.12), (w, .08, .06))
    if shut:
        sm = planks(shut, .16, 'x')
        for sx in (-1, 1): B.box(sm, (x+sx*(w/2+.36), y-.06, z), (.5, .07, h+.1));
    if box:
        B.box(f, (x, y-.2, z-h/2-.16), (w+.1, .3, .22))
        if snow: B.box(snowmat(), (x, y-.2, z-h/2-.02), (w+.12, .32, .12), bevel=.05, seg=3)
        else:
            R = random.Random(int(x*100+z*10))
            for i in range(9): B.ball(plain(R.choice(['#e8455a', '#ffd34d', '#ff8fb0', '#ffffff']), .7), (x-w/2+.06+i*w/8, y-.22+R.uniform(-.06, .06), z-h/2+R.uniform(0, .1)), .075, sub=2); B.ball(plain('#4f8f3c', .9), (x-w/2+.06+i*w/8, y-.2, z-h/2-.03), .09, sub=2)

def house(name, w=5., d=5., wall='#efe3c8', roof='#a8553d', shut='#3f6f8f', door='#7a3b26', floors=2, snow=False, shop=None, seed=0, front=True, coll=None, glass=None):
    B = Batch(name); R = random.Random(seed); y = -d/2; h1 = 2.9; h2 = 2.6; H = h1+(h2 if floors > 1 else 0)
    st = brick(); bm = wood('#5c3a22')
    B.box(st, (0, 0, h1/2), (w, d, h1), bevel=0)
    B.box(brick('#8f887c', '#77705f', scale=1.), (0, 0, .22), (w+.14, d+.14, .44), bevel=.03)
    if floors > 1:
        pl = plaster(wall); o = .22; B.box(pl, (0, 0, h1+h2/2), (w+o, d+o, h2), bevel=0); yy = y-o/2
        for zz in (h1+.06, h1+h2-.06): B.box(bm, (0, 0, zz), (w+o+.12, d+o+.12, .2))
        n = max(3, round(w/1.25)); xs = [-(w+o)/2+.08+i*((w+o-.16)/(n-1)) for i in range(n)]
        for x in xs: B.box(bm, (x, yy, h1+h2/2), (.17, .1, h2))
        for i in range(n-1):
            if i in (0, n-2):
                a, b = xs[i], xs[i+1]; L = math.hypot(b-a, h2-.3); ang = math.atan2(h2-.3, b-a)*(1 if i == 0 else -1); B.box(bm, ((a+b)/2, yy+.01, h1+h2/2), (L, .08, .13), (0, -ang, 0))
        for sx in (-1, 1):
            for k in range(4): B.box(bm, (sx*(w+o)/2, -d/2+.1+k*(d-.2)/3, h1+h2/2), (.1, .17, h2))
        for x in ([0] if w < 4.6 else [-w*.2, w*.2]): window(B, x, yy-.03, h1+h2/2+.05, .95, 1.15, glass=glass, shut=shut if w > 4.6 or 1 else None, box=True, snow=snow)
    # roof (ridge along x)
    ov = .45; rw = w+ov*2; hd = d/2+ov+.1; rh = hd*.95; sm = shingle(roof); L = math.hypot(hd, rh); a = math.atan2(rh, hd)
    for sy in (-1, 1):
        B.box(sm, (0, sy*hd/2, H+rh/2-.02), (rw, L+.1, .16), (sy*-a, 0, 0), bevel=.02)
        if snow: B.box(snowmat(), (0, sy*hd/2*1.0, H+rh/2+.13), (rw+.06, L+.02, .2), (sy*-a, 0, 0), bevel=.09, seg=4)
    B.box(sm, (0, 0, H+rh+.05), (rw+.02, .3, .16));
    if snow: B.box(snowmat(), (0, 0, H+rh+.2), (rw+.06, .5, .22), bevel=.1, seg=4)
    for sx in (-1, 1):
        x = sx*w/2; B.poly(plaster(wall), [(x, -d/2-.1, H), (x, d/2+.1, H), (x, 0, H+(d/2+.1)*.95)], 0)
    B.box(brick('#a9735c', '#8d5a48', w=.3, h=.14), (w*.28, d*.12, H+rh+.1), (.7, .7, 1.9), bevel=.02); B.box(brick('#8f887c', '#77705f'), (w*.28, d*.12, H+rh+1.05), (.86, .86, .16))
    if snow: B.box(snowmat(), (w*.28, d*.12, H+rh+1.2), (.86, .86, .18), bevel=.07, seg=3)
    # door
    if front:
        dx = -w*.22; B.box(planks(door, .2), (dx, y-.03, 1.12), (1.15, .12, 2.24), bevel=.02); fr = wood('#4a2c1a')
        for sx in (-1, 1): B.box(fr, (dx+sx*.66, y-.05, 1.15), (.17, .2, 2.4))
        B.box(fr, (dx, y-.05, 2.36), (1.55, .22, .2)); B.ball(plain('#d9b65a', .3, .9), (dx+.42, y-.13, 1.1), .06, sub=2); B.box(brick('#8f887c', '#77705f'), (dx, y-.35, .09), (1.6, .7, .18), bevel=.03)
        if snow: B.box(snowmat(), (dx, y-.12, 2.5), (1.6, .3, .13), bevel=.05, seg=3)
        window(B, w*.22, y-.02, 1.55, 1.25, 1.15, glass=glass, shut=None, box=not shop, snow=snow)
        # lantern
        lx = dx+1.0; B.box(plain('#2b2b30', .5, .6), (lx, y-.16, 2.05), (.05, .3, .05)); B.box(glow('lamp', '#ffd58a', .3), (lx, y-.3, 1.86), (.15, .15, .24), bevel=.02); B.cyl(plain('#2b2b30', .5, .6), (lx, y-.3, 2.03), .15, .1, r2=.02, n=4)
    if shop:
        c1, c2 = shop; n = 8
        for i in range(n):
            x = -w/2+.2+(i+.5)*(w-.4)/n; B.box(plain(c1 if i % 2 else c2, .85), (x, y-.62, 2.72), ((w-.4)/n, 1.35, .06), (.38, 0, 0), bevel=0)
            B.cyl(plain(c1 if i % 2 else c2, .85), (x, y-1.24, 2.47), (w-.4)/n/2, .05, (math.pi/2, 0, 0), n=16)
    return B.done(coll=coll)

def tree(snow=False, seed=0, pine=False, h=4.):
    B = Batch('tree'); R = random.Random(seed)
    if pine:
        B.cyl(wood('#5c3a22'), (0, 0, .4), .16, .9)
        for i in range(5):
            z = .7+i*h*.17; r = h*.26*(1-i/5.6); B.cyl(plain('#2f6b45', .9, grain=.8), (0, 0, z+h*.13), r, h*.32, r2=.02, n=14, smooth=False)
            if snow: B.cyl(snowmat(), (0, 0, z+h*.17), r*.8, h*.26, r2=.01, n=14)
    else:
        B.cyl(wood('#6b4529'), (0, 0, 1.), .17, 2.1, r2=.12)
        for i in range(9):
            a = R.random()*6.28; B.ball(plain('#e9f0f8' if snow else R.choice(['#5d9c3f', '#6fae49', '#4d8a37']), .95, grain=.9), (math.cos(a)*R.uniform(.2, .75), math.sin(a)*R.uniform(.2, .75), 2.3+R.uniform(0, 1.3)), R.uniform(.55, .85), sub=2)
    return B.done()

def lamp_post(snow=False):
    B = Batch('lamp'); m = plain('#26282e', .45, .7)
    B.cyl(m, (0, 0, .15), .2, .3, r2=.12); B.cyl(m, (0, 0, 1.6), .055, 3.0); B.cyl(m, (0, 0, 3.1), .13, .08); B.box(glow('lamp', '#ffd58a', .3), (0, 0, 3.36), (.26, .26, .42), bevel=.02)
    for a in range(4): B.box(m, (.14*(1 if a < 2 else -1), .14*(1 if a % 2 else -1), 3.36), (.03, .03, .46))
    B.cyl(m, (0, 0, 3.68), .27, .2, r2=.03, n=4, rot=(0, 0, math.pi/4))
    if snow: B.ball(snowmat(), (0, 0, 3.74), .2, (1, 1, .45), sub=2)
    return B.done()

def bench(snow=False):
    B = Batch('bench'); m = wood('#9a6237')
    for i in range(3): B.box(m, (0, -.18+i*.18, .5), (1.9, .15, .07))
    for i in range(2): B.box(m, (0, .28, .72+i*.2), (1.9, .06, .15), (.1, 0, 0))
    for s in (-1, 1): B.box(plain('#2b2b30', .5, .6), (s*.75, 0, .25), (.08, .5, .5)); B.box(plain('#2b2b30', .5, .6), (s*.75, .29, .7), (.08, .06, .55))
    if snow: B.box(snowmat(), (0, 0, .57), (1.85, .5, .09), bevel=.04, seg=3)
    return B.done()

def well(snow=False):
    B = Batch('well'); n = 14
    for k in range(3):
        for i in range(n):
            a = 2*math.pi*(i+.5*(k % 2))/n; B.box(brick('#9b948a', '#827a6e', w=9, h=9), (math.cos(a)*1.0, math.sin(a)*1.0, .16+k*.31), (.33, .44, .29), (0, 0, a), bevel=.05)
    B.cyl(plain('#101820', .1), (0, 0, .55), .85, .05)
    for s in (-1, 1): B.box(wood('#6b4529'), (s*1.05, 0, 1.5), (.16, .16, 2.6))
    B.cyl(wood('#6b4529'), (0, 0, 1.9), .09, 2.2, (0, math.pi/2, 0));
    for s in (-1, 1): B.box(shingle('#a8553d'), (0, s*.55, 3.0), (2.9, 1.35, .1), (-s*.62, 0, 0));
    if snow:
        for s in (-1, 1): B.box(snowmat(), (0, s*.55, 3.1), (2.95, 1.35, .15), (-s*.62, 0, 0), bevel=.07, seg=3)
    return B.done()

def tower(snow=False):
    B = Batch('tower'); st = brick('#bfb09a', '#9c8d78'); B.box(st, (0, 0, 5), (3.4, 3.4, 10), bevel=0)
    for z in (3.4, 6.8, 10): B.box(brick('#8f887c', '#77705f'), (0, 0, z), (3.7, 3.7, .3))
    for sx in (-1, 1):
        for sy in (-1, 1): B.box(st, (sx*1.4, sy*1.4, 11.3), (.6, .6, 2.6), bevel=0)
    B.cyl(shingle('#4f6f86', '#3c566a'), (0, 0, 14.0), 2.9, 3.2, (0, 0, math.pi/4), r2=.03, n=4, smooth=False)
    if snow: B.cyl(snowmat(), (0, 0, 14.35), 2.6, 2.9, (0, 0, math.pi/4), r2=.02, n=4, smooth=False)
    B.lathe(plain('#c9962f', .3, .9), [(0, .9), (.25, .88), (.4, .6), (.45, .2), (.7, -.1), (.72, -.16), (0, -.1)], (0, 0, 11.2))
    B.cyl(plain('#f6efdf', .5), (0, -1.75, 8.4), 1.05, .1, (math.pi/2, 0, 0)); B.box(plain('#222', .5) if 0 else plain('#222222', .5), (0, -1.83, 8.75), (.09, .04, .75)); B.box(plain('#222222', .5), (.25, -1.83, 8.4), (.55, .04, .09))
    for i in range(12): a = i*math.pi/6; B.box(plain('#222222', .5), (math.sin(a)*.88, -1.82, 8.4+math.cos(a)*.88), (.06, .03, .16), (0, a, 0), bevel=0)
    return B.done()

def bunting(p, q, n=14, sag=.7, cols=('#ef5b5b', '#ffcf4a', '#5fb8d9', '#8ac65a', '#ff9d4d')):
    B = Batch('bunt'); p, q = Vector(p), Vector(q); side = (q-p).normalized(); prev = None
    for i in range(n+1):
        t = i/n; c = p.lerp(q, t); c.z -= sag*4*t*(1-t)
        if prev is not None:
            m = (prev+c)/2; L = (c-prev).length; d = (c-prev).normalized(); B.poly(plain('#f4ead8', .8), [prev, c, c-Vector((0, 0, .03)), prev-Vector((0, 0, .03))])
            B.poly(plain(cols[i % len(cols)], .85), [m-d*L*.42, m+d*L*.42, m-Vector((0, 0, L*.95))])
        prev = c
    return B.done()

def present(c='#d8434f', r='#ffe08a', w=.62, h=.5, tag=None, lid=False):
    """returns root; if lid, root['lid'] is separate object"""
    B = Batch('gift'); m = plain(c, .5, grain=.1); rb = plain(r, .35)
    B.box(m, (0, 0, h/2), (w, w, h), bevel=.015); B.box(rb, (0, 0, h/2), (w*.17, w+.012, h+.006), bevel=0); B.box(rb, (0, 0, h/2), (w+.012, w*.17, h+.006), bevel=0)
    root = B.done(); L = Batch('lid'); L.box(m, (0, 0, .05), (w+.05, w+.05, .12), bevel=.015); L.box(rb, (0, 0, .052), (w*.17, w+.062, .125), bevel=0); L.box(rb, (0, 0, .052), (w+.062, w*.17, .125), bevel=0)
    for a in (0, 1, 2, 3): L.ball(rb, (math.cos(a*1.57+.78)*w*.17, math.sin(a*1.57+.78)*w*.17, .17), w*.15, (1, .45, .6), (0, -.35, a*1.57+.78), sub=2)
    L.ball(rb, (0, 0, .15), w*.07, sub=2); lr = L.done(parent=root, loc=(0, 0, h-.03)); root['lid'] = lr.name
    if tag:
        T = Batch('tag'); T.box(plain('#fff8e6', .7), (0, 0, 0), (w*.92, .012, w*.34), bevel=.004); tr = T.done(parent=root, loc=(0, -w/2-.03, h*.5), rot=(-.06, 0, .0)); text(tag, w*.2 if len(tag) < 6 else w*.135, '#3a2a22', (0, -.0085, 0), parent=tr, extrude=0)
    return root

def horse(parent=None, short=True, painted=1.0):
    B = Batch('horse'); w = wood('#c98d52', scale=2.5); w2 = plain('#d8434f', .5); k = plain('#3b2415', .7)
    B.box(w, (0, 0, .38), (.2, .52, .22), bevel=.06, seg=3); B.box(w, (0, -.27, .58), (.15, .17, .34), (.45, 0, 0), bevel=.05, seg=3); B.box(w, (0, -.42, .72), (.15, .3, .15), (-.25, 0, 0), bevel=.05, seg=3)
    for i, (x, y) in enumerate(((-.07, -.2), (.07, -.2), (-.07, .2), (.07, .2))):
        L = .30 if not (short and i == 1) else .15; B.box(w, (x, y, .3-L/2), (.075, .085, L), bevel=.02); B.box(k, (x, y, .3-L+.02), (.085, .095, .05), bevel=.015)
    B.box(w2, (0, .0, .5), (.23, .24, .03), bevel=.01);
    for s in (-1, 1): B.box(w2, (s*.108, 0, .42), (.012, .24, .16), bevel=.004); B.ball(k, (s*.078, -.43, .75), .02, sub=2)
    for i in range(5): B.ball(k, (0, -.2+i*.012, .84-i*.075), .055, (.6, 1, 1), sub=2)
    for s in (-1, 1): B.cyl(w, (s*.045, -.32, .83), .03, .09, r2=.005, n=8)
    B.ball(k, (0, .3, .38), .06, (.7, .8, 1.9), (.35, 0, 0), sub=2)
    return B.done(parent=parent)

def toy(kind, c='#5fa8d9'):
    B = Batch('toy'); m = plain(c, .45); k = plain('#2b2320', .6); w = wood('#c98d52', scale=2.5)
    if kind == 'train':
        B.box(m, (0, 0, .16), (.18, .4, .14)); B.box(plain('#ffcf4a', .5), (0, .12, .29), (.19, .16, .16)); B.cyl(k, (0, -.12, .28), .035, .14)
        for x in (-.1, .1):
            for y in (-.13, 0, .13): B.cyl(k, (x, y, .07), .065, .03, (0, 1.57, 0))
    elif kind == 'robot':
        B.box(m, (0, 0, .22), (.22, .16, .24)); B.box(plain('#cfd6de', .3, .4), (0, 0, .43), (.18, .15, .15));
        for x in (-.045, .045): B.ball(glow('robo', '#ffe9a0', 1.), (x, -.08, .44), .022, sub=2); B.box(k, (x*1.3, 0, .05), (.07, .1, .1))
    elif kind == 'bear':
        f = plain('#a87443', .95, grain=.9); B.ball(f, (0, 0, .17), .15, sub=2); B.ball(f, (0, -.02, .39), .12, sub=2)
        for s in (-1, 1): B.ball(f, (s*.09, 0, .49), .05, sub=2); B.ball(f, (s*.13, -.08, .2), .06, sub=2); B.ball(f, (s*.09, -.12, .06), .07, sub=2); B.ball(k, (s*.04, -.13, .41), .015, sub=2)
        B.ball(plain('#e3bd8c', .9), (0, -.12, .36), .05, sub=2)
    elif kind == 'top': B.lathe(m, [(0, 0), (.02, .02), (.15, .16), (.16, .2), (.05, .25), (.02, .27), (.02, .38), (0, .38)])
    elif kind == 'blocks':
        for i, (x, z, c2) in enumerate(((-.09, .08, '#ef5b5b'), (.09, .08, '#5fb8d9'), (0, .24, '#ffcf4a'))): B.box(plain(c2, .5), (x, 0, z), (.15, .15, .15), (0, 0, i*.3))
    elif kind == 'duck': y = plain('#ffd23f', .5); B.ball(y, (0, 0, .13), .13, (1, 1.3, .9), sub=3); B.ball(y, (0, -.12, .31), .09, sub=3); B.cyl(plain('#ff8a2b', .5), (0, -.22, .3), .035, .08, (1.57, 0, 0), r2=.01);
    return B.done()
