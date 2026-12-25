"""Scene, camera, light and shot plumbing shared by both films."""
import bpy, math, random, json, os
from mathutils import Vector
from kit import *
from actors import *
FPS = 30
def clamp(x, a=0., b=1.): return max(a, min(b, x))
def ease(x): x = clamp(x); return x*x*(3-2*x)
def eout(x): x = clamp(x); return 1-(1-x)**3
def ein(x): x = clamp(x); return x**2.2
def lerp(a, b, u): return tuple(p+(q-p)*u for p, q in zip(a, b)) if isinstance(a, (tuple, list)) else a+(b-a)*u
def seg(t, a, b, e=ease): return e((t-a)/(b-a)) if b > a else float(t >= a)
def back(x, k=1.7): x = clamp(x)-1; return 1+x*x*((k+1)*x+k)

class Stage:
    def __init__(s, w=1080, h=1920):
        bpy.ops.wm.read_factory_settings(use_empty=True); s.sc = bpy.context.scene; r = s.sc.render
        r.resolution_x, r.resolution_y, r.resolution_percentage = w, h, 100; r.fps = FPS; r.image_settings.file_format = 'JPEG'; r.image_settings.quality = 95
        c = bpy.data.cameras.new('cam'); s.cam = bpy.data.objects.new('cam', c); s.sc.collection.objects.link(s.cam); s.sc.camera = s.cam; c.sensor_fit = 'VERTICAL'; c.sensor_height = 36; c.clip_end = 300; c.clip_start = .05
        s.sun = s.light('SUN', (0, 0, 20)); s.sun.data.angle = math.radians(1.2); s.fill = s.light('SUN', (0, 0, 20)); s.fill.data.use_shadow = False; s.fill.data.specular_factor = 0
        s.actors = {}; s.props = {}; s.used = set(); s.worlds = {}; s.words = []; s.gt = 0; s.lights = {}
    def light(s, kind, loc, energy=0, color=(1, 1, 1), size=.25):
        l = bpy.data.lights.new('L', kind); l.energy = energy; l.color = color
        if kind == 'POINT': l.shadow_soft_size = size
        if kind == 'AREA': l.size = size
        o = bpy.data.objects.new('L', l); s.sc.collection.objects.link(o); o.location = loc; return o
    def engine(s, name, samples):
        r = s.sc.render
        if name == 'CYCLES':
            import addon_utils; addon_utils.enable('cycles'); r.engine = 'CYCLES'; c = s.sc.cycles; c.samples = samples; c.use_denoising = True; c.max_bounces = 4; c.diffuse_bounces = 2; c.glossy_bounces = 2; c.transparent_max_bounces = 6; c.use_adaptive_sampling = True; c.adaptive_threshold = .03; c.sample_clamp_indirect = 4; c.caustics_reflective = c.caustics_refractive = False; r.use_persistent_data = True
        else:
            r.engine = 'BLENDER_EEVEE'; e = s.sc.eevee; e.taa_render_samples = samples; e.use_shadows = True; e.shadow_ray_count = 2; e.shadow_step_count = 6; e.use_raytracing = True
            for k, v in (('fast_gi_method', 'GLOBAL_ILLUMINATION'), ('use_fast_gi', True)):
                try: setattr(e, k, v)
                except Exception: pass
        r.use_motion_blur = False; v = s.sc.view_settings; v.view_transform = 'AgX'; v.look = 'AgX - Medium High Contrast'
    def world(s, name, top, hor, strength, stars=0, clouds=0, low=None):
        w = bpy.data.worlds.new(name); w.use_nodes = True; t = w.node_tree; bg = next(n for n in t.nodes if n.type == 'BACKGROUND'); nw = t.nodes.new; ln = t.links.new
        tc = nw('ShaderNodeTexCoord'); sp = nw('ShaderNodeSeparateXYZ'); ln(tc.outputs['Generated'], sp.inputs[0]); r = nw('ShaderNodeValToRGB'); e = r.color_ramp.elements; ln(sp.outputs[2], r.inputs[0])
        e[0].position = .0; e[0].color = hexc(hor); e[1].position = .55; e[1].color = hexc(top); q = e.new(.18); q.color = lerp(hexc(hor), hexc(top), .55); out = r.outputs[0]
        def mixer(f, a, b):
            m = nw('ShaderNodeMix'); m.data_type = 'RGBA'; ln(f, m.inputs[0]); ln(a, m.inputs[6]); m.inputs[7].default_value = b; return m.outputs[2]
        if clouds:
            mp = nw('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1.6, 1.6, 5); ln(tc.outputs['Generated'], mp.inputs[0]); n = nw('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 2.1; n.inputs['Detail'].default_value = 6; ln(mp.outputs[0], n.inputs['Vector']); c = nw('ShaderNodeValToRGB'); c.color_ramp.elements[0].position = .52; c.color_ramp.elements[1].position = .72; ln(n.outputs[0], c.inputs[0]); out = mixer(c.outputs[0], out, (1, 1, 1, 1))
        if stars:
            v = nw('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value = 60; ln(tc.outputs['Generated'], v.inputs['Vector']); c = nw('ShaderNodeValToRGB'); c.color_ramp.elements[0].position = .0; c.color_ramp.elements[0].color = (1, 1, 1, 1); c.color_ramp.elements[1].position = .085; c.color_ramp.elements[1].color = (0, 0, 0, 1); ln(v.outputs['Distance'], c.inputs[0]); out = mixer(c.outputs[0], out, (stars, stars, stars*.9, 1))
        ln(out, bg.inputs[0]); bg.inputs[1].default_value = strength; s.worlds[name] = w
    def mood(s, world, sun=0, scol=(1, .9, .75), rot=(.8, 0, .6), fill=0, fcol=(.7, .82, 1), frot=(.9, 0, -2.2), exp=0., win=0., lamp=0.):
        if s.sc.world != s.worlds[world]: s.sc.world = s.worlds[world]
        s.sun.data.energy = sun; s.sun.data.color = scol; s.sun.rotation_euler = rot; s.fill.data.energy = fill; s.fill.data.color = fcol; s.fill.rotation_euler = frot; s.sc.view_settings.exposure = exp; set_glow('win', win); set_glow('lamp', lamp)
    def cam_(s, u, p0, l0, p1=None, l1=None, lens=40, lens1=None, e=ease, shake=.012, dof=None, f=2.2):
        k = e(u); p = Vector(lerp(p0, p1 or p0, k)); l = Vector(lerp(l0, l1 or l0, k)); T = s.gt
        l += Vector((math.sin(T*1.3)+.5*math.sin(T*2.9), 0, math.sin(T*1.7+1)+.5*math.sin(T*3.3)))*shake
        s.cam.location = p; s.cam.rotation_euler = (l-p).to_track_quat('-Z', 'Y').to_euler(); s.cam.data.lens = lerp(lens, lens1 or lens, k)*.84
        d = s.cam.data.dof; d.use_dof = dof is not None
        if dof is not None: d.focus_distance = (Vector(dof)-p).length if isinstance(dof, (tuple, list, Vector)) else dof; d.aperture_fstop = f
    def P(s, n):
        if n not in s.actors: s.actors[n] = s.make(n)
        a = s.actors[n]
        if 'a:'+n not in s.used: a.root.location = (0, 0, -80)
        s.used.add('a:'+n); a.root.scale = (a.scale,)*3; return a
    def O(s, n, loc=(0, 0, 0), rot=(0, 0, 0), sc=1.):
        s.used.add('p:'+n); o = s.props[n]; o.location = loc; o.rotation_euler = rot; o.scale = (sc,)*3 if not isinstance(sc, tuple) else sc; return o
    def Lt(s, n, energy, loc=None, color=None):
        l = s.lights[n]; l.data.energy = energy; s.used.add('l:'+n)
        if loc: l.location = loc
        if color: l.data.color = color
    def spk(s, a=None, b=None):
        """narrator is saying something now (inside window a..b, film time)"""
        T = s.gt
        if a is not None and not (a <= T <= b): return False
        return any(x-.03 <= T <= y+.05 for _, x, y in s.words)
    def hold(s, prop, actor, side='r', off=(0, -.12, -.02), rot=(0, 0, 0), sc=1.):
        """put a prop in a hand"""
        bpy.context.view_layer.update(); p = actor.J[side][4].matrix_world @ Vector(off); return s.O(prop, tuple(p), rot, sc)
    def frame(s, gt):
        s.gt = gt; s.used = set(); s.cam.data.clip_start = .05; i = max(k for k, x in enumerate(s.shots) if x[0] <= gt+1e-6); a, fn = s.shots[i]; b = s.shots[i+1][0] if i+1 < len(s.shots) else s.end; fn(gt-a, b-a)
        for n, o in s.actors.items():
            if 'a:'+n not in s.used: o.root.location = (0, 0, -80)
        for n, o in s.props.items():
            if 'p:'+n not in s.used: o.location = (0, 0, -80)
        for n, l in s.lights.items():
            if 'l:'+n not in s.used: l.data.energy = 0
    def render(s, gt, path): s.frame(gt); s.sc.render.filepath = path; bpy.ops.render.render(write_still=True)

def ring(st, snow, skip=(), n=11, R=15.5, special=None):
    cols = [('#efe3c8', '#a8553d', '#3f6f8f', '#7a3b26'), ('#f3d9a8', '#7f4a3a', '#5a8a4f', '#3f5f7f'), ('#e6cfc0', '#5f6f7f', '#a8463c', '#4a3226'), ('#dfe6d6', '#94503a', '#d9a13f', '#7a3b26'), ('#f1e0cf', '#6d5a78', '#4f7f8a', '#5c3a22'), ('#e9d7b0', '#a8553d', '#7a4f8f', '#2f5f54')]
    shops = {2: ('#ffffff', '#5fa8d9'), 4: ('#ffffff', '#e8604f'), 7: ('#fff3d0', '#59a86a'), 9: ('#ffffff', '#ef9a3f')}
    for i in range(n):
        if i in skip: continue
        th = 2*pi*i/n; w, r, sh, d = cols[i % 6]; h = house(f'h{i}', 5.6+(i % 3)*.5, 5.2, w, r, sh, d, floors=2, snow=snow, shop=shops.get(i), seed=i, glass=(special or {}).get(i, (None,))[0]); h.location = (R*math.sin(th), R*math.cos(th), 0); h.rotation_euler = (0, 0, -th)
        if special and i in special: sg = Batch('sign'); sg.box(wood('#6b4529'), (0, -2.95, 2.95), (2.3, .1, .55), bevel=.03); so = sg.done(parent=h); text(special[i][1], .36, '#fff2d0', (0, -3.01, 2.95), parent=h, extrude=.005)
    for i in range(14):
        th = 2*pi*(i+.35)/14; w, r, sh, d = cols[(i*2+1) % 6]; h = house(f'k{i}', 6.4, 5.2, w, r, sh, d, floors=2, snow=snow, seed=i+30, front=False); h.location = (27*math.sin(th), 27*math.cos(th), 0); h.rotation_euler = (0, 0, -th)
    for i in range(n):
        th = 2*pi*(i+.5)/n
        if (i+.5) not in skip: t = tree(snow=snow, seed=i, pine=(i % 3 == 0)); t.location = (13.6*math.sin(th), 13.6*math.cos(th), 0); l = lamp_post(snow); l.location = (9.8*math.sin(th), 9.8*math.cos(th), 0)
    tw = tower(snow); tw.location = (9, 24, 0); tw.rotation_euler = (0, 0, -.35)
