"""python plates.py LIMIT_SECONDS name name ...   draws background pictures: color (jpg) and depth (npz). Stops in time, can be started again."""
import sys, os, time, json, numpy as np
from scene import *
OUT = os.environ.get('PL', '/home/claude/town/pl'); os.makedirs(OUT, exist_ok=True)
# name: season, after, light, x, y, width in units, height in units, pixels per unit, samples
P = {}
for n, se, af, m in (('ad', 'autumn', 0, 'day'), ('as', 'autumn', 0, 'sunset'), ('an', 'autumn', 0, 'night'), ('bd', 'autumn', 1, 'day'), ('bk', 'autumn', 1, 'dark'), ('wd', 'winter', 1, 'day'), ('wk', 'winter', 1, 'dark'), ('sd', 'spring', 1, 'day')):
    P['town_'+n] = (se, af, m, 8, 3, 186, 108, 24, 9)
LOC = dict(bak=(-19.5, 9.5, 0), sq=(14, 19, 0), hos=(59, 11, 0), bri=(87, 0, 0), nin=(-40, 7, 0), sch=(-30, 47, 0), mar=(13, -27, 0), hal=(13, 46, 0), gar=(48.4, -56, 0), dock=(82, -20, 0), mid=(38, 3, 0), far=(-76, -66, 0))
def loc(l, *v):
    for n, se, af, m in v: x, y, z = LOC[l]; P[f'{l}_{n}'] = (se, af, m, x, y, 48, 28, 54, 12)
AD, AS, AN, BD, BK, WD, WK, SD = (('ad', 'autumn', 0, 'day'), ('as', 'autumn', 0, 'sunset'), ('an', 'autumn', 0, 'night'), ('bd', 'autumn', 1, 'day'), ('bk', 'autumn', 1, 'dark'), ('wd', 'winter', 1, 'day'), ('wk', 'winter', 1, 'dark'), ('sd', 'spring', 1, 'day'))
FE, FS, SO = ('fe', 'autumn', 2, 'day'), ('fs', 'autumn', 2, 'sunset'), ('so', 'spring', 1, 'off')
loc('bak', AD, AN, BK, WD, WK, SD, SO); loc('sq', FE, FS, BK, WK); loc('hos', AN, BK, WK); loc('bri', AS); loc('nin', AD, WD); loc('sch', AD, SD); loc('mar', BD, WD); loc('hal', AD, WD, SD); loc('gar', AN); loc('dock', AN); loc('mid', WK); loc('far', WD)
def depth(path, W, H, D0=200., D1=330.):
    import OpenEXR
    r = S.sc.render; r.image_settings.media_type = 'MULTI_LAYER_IMAGE'; r.image_settings.file_format = 'OPEN_EXR_MULTILAYER'; r.image_settings.color_depth = '32'; bpy.data.images['Render Result'].save_render(path+'.exr', scene=S.sc); r.image_settings.media_type = 'IMAGE'; r.image_settings.file_format = 'JPEG'
    f = OpenEXR.File(path+'.exr'); c = {k: v for p in f.parts for k, v in p.channels.items()}; z = c[[k for k in c if k.endswith('.Z')][0]].pixels.copy(); os.remove(path+'.exr'); return z
if __name__ == '__main__':
    lim = float(sys.argv[1]); t0 = time.time(); names = sys.argv[2:] or list(P); S = None; key = None; names = sorted(names, key=lambda n: (P[n][0], P[n][1]))
    for n in names:
        if os.path.exists(f'{OUT}/{n}.json'): continue
        try: fd = os.open(f'{OUT}/{n}.lock', os.O_CREAT | os.O_EXCL)
        except FileExistsError: continue
        se, af, m, x, y, w, h, ppu, smp = P[n]; W, H = int(w*ppu), int(h*ppu)
        if time.time()-t0 > lim: os.remove(f'{OUT}/{n}.lock'); print('time up'); break
        if key != (se, af): S = build(se, af == 1, W, H, smp, fest=af == 2); key = (se, af); S.sc.view_layers[0].use_pass_z = True; S.sc.render.use_persistent_data = False
        S.engine('CYCLES', smp); c = S.sc.cycles; c.max_bounces = 3; c.diffuse_bounces = 2; c.use_adaptive_sampling = True; c.adaptive_threshold = .03
        light(S, m, se); cam(S, x, y, 0, w, W, H); t = time.time(); r = S.sc.render; r.image_settings.file_format = 'JPEG'; r.image_settings.quality = 96; r.filepath = f'{OUT}/{n}.jpg'; bpy.ops.render.render(write_still=True); z = depth(f'{OUT}/{n}', W, H)
        sx, sy = LY.scr(x, y, 0); z = z-260+LY.dep(x, y, 0)       # distance along the view, 0 = world origin
        np.savez_compressed(f'{OUT}/{n}.npz', z=np.clip((z+200)*100, 0, 65535).astype(np.uint16)); json.dump(dict(ppu=ppu, sx=sx, sy=sy, W=W, H=H), open(f'{OUT}/{n}.json', 'w')); os.close(fd); os.remove(f'{OUT}/{n}.lock'); print(n, W, H, round(time.time()-t, 1), 'depth', round(float(z.min()), 1), round(float(np.percentile(z, 99)), 1), flush=True)
    print('ready', len([n for n in P if os.path.exists(f'{OUT}/{n}.json')]), 'of', len(P))
