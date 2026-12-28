"""python plates.py LIMIT_SECONDS name name ...   draws background pictures: color (jpg) and depth (npz). Stops in time, can be started again."""
import sys, os, time, json, numpy as np
from scene import *
OUT = os.environ.get('PL', '/home/claude/town/pl'); os.makedirs(OUT, exist_ok=True)
# name: season, state (0 before, 1 after, 2 festival, 3 after with the bakery cleared), light, x, y, z, width, height in units, pixels per unit, samples
P = {}
K = dict(ad=('autumn', 0, 'day'), ak=('autumn', 0, 'dark'), an=('autumn', 0, 'night'), as_=('autumn', 0, 'sunset'), bd=('autumn', 1, 'day'), bk=('autumn', 1, 'dark'), wd=('winter', 1, 'day'), wk=('winter', 1, 'dark'), won=('winter', 1, 'sign'),
         xd=('winter', 3, 'day'), xk=('winter', 3, 'dark'), sd=('spring', 0, 'day'), so=('spring', 0, 'off'), ss=('spring', 0, 'sunset'), fe=('autumn', 2, 'day'), fs=('autumn', 2, 'sunset'))
K.update(ax=('autumn', 0, 'off'), cd=('winter', 0, 'day'), cn=('winter', 0, 'night'), cw=('winter', 0, 'fires'), cs=('winter', 0, 'gym'), cg=('winter', 0, 'dawn'), sn=('spring', 0, 'night'))
def loc(l, x, y, z, w, h, ppu, smp, *v):
    for n in v: P[f'{l}_{n.strip("_")}'] = (*K[n], x, y, z, w, h, ppu, smp)
loc('town', 8, 3, 0, 186, 108, 24, 7, 'ad', 'ak', 'an', 'as_', 'bd', 'bk', 'wd', 'wk', 'sd')
A, C = (48, 28, 54, 8), (24, 13.5, 110, 9)
loc('bak', -19.5, 9.5, 0, *A, 'ad', 'bk', 'wd', 'wk', 'xd', 'xk', 'sd', 'so'); loc('bkc', -20.5, 6.5, 0, *C, 'bk', 'wd', 'wk', 'xk', 'sd'); loc('sq', 14, 19, 0, *A, 'fe', 'fs', 'bd'); loc('hos', 59, 11, 0, *A, 'bk', 'wk'); loc('sgn', 60, 10.2, 5.6, *C, 'wk', 'won')
loc('gry', 57, 6, 0, *C, 'wk'); loc('mid', 38, 3, 0, *A, 'wk'); loc('nin', -40.3, 5.6, 0, *C, 'ad', 'wd', 'sd'); loc('mar', 13, -27, 0, *A, 'bd', 'wd', 'cs'); loc('town', 8, 3, 0, 186, 108, 24, 7, 'cn', 'cw', 'cs', 'cg'); loc('bak', -19.5, 9.5, 0, *A, 'an', 'cn', 'cw'); loc('nin', -40.3, 5.6, 0, *C, 'an', 'cw', 'cs'); loc('sq', 14, 19, 0, *A, 'ad', 'ax', 'an', 'cw', 'cs', 'cg', 'sn'); loc('hal', 13, 46, 0, *A, 'cw', 'cs', 'cg'); loc('sch', -30, 47, 0, *A, 'cs', 'cg', 'sn'); loc('mil', 62, -50, 0, *A, 'cn', 'cw'); loc('way', -3, 37, 0, *A, 'cs'); loc('dock', 83, -21, 0, 28, 15.8, 96, 8, 'cw'); loc('bri', 89, 0, 0, 34, 19.2, 80, 8, 'as_'); loc('hal', 13, 46, 0, *A, 'wd', 'sd'); loc('sch', -30, 47, 0, *A, 'ad', 'sd')
loc('gar', 48.4, -58, 0, 34, 19.2, 80, 8, 'an'); loc('dock', 83, -21, 0, 28, 15.8, 96, 8, 'an'); loc('far', -76, -68, 0, 34, 19.2, 80, 8, 'wd', 'ad', 'an'); loc('bri', 89, 0, 0, 34, 19.2, 80, 8, 'cg', 'sd'); loc('mbx', -13.5, 5.5, .8, 14, 7.9, 160, 10, 'ss')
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
        se, af, m, x, y, z0, w, h, ppu, smp = P[n]; W, H = int(w*ppu), int(h*ppu)
        if time.time()-t0 > lim: os.remove(f'{OUT}/{n}.lock'); print('time up'); break
        if key != (se, af): S = build(se, af in (1, 3), W, H, smp, fest=af == 2, clear=af == 3); key = (se, af); S.sc.view_layers[0].use_pass_z = True; S.sc.render.use_persistent_data = True
        S.engine('CYCLES', smp); c = S.sc.cycles; c.max_bounces = 3; c.diffuse_bounces = 2; c.use_adaptive_sampling = True; c.adaptive_threshold = .03
        light(S, m, se); cam(S, x, y, z0, w, W, H); t = time.time(); r = S.sc.render; r.image_settings.file_format = 'JPEG'; r.image_settings.quality = 96; r.filepath = f'{OUT}/{n}.jpg'; bpy.ops.render.render(write_still=True); z = depth(f'{OUT}/{n}', W, H)
        sx, sy = LY.scr(x, y, z0); z = z-260+LY.dep(x, y, z0)       # distance along the view, 0 = world origin
        np.savez_compressed(f'{OUT}/{n}.npz', z=np.clip((z+200)*100, 0, 65535).astype(np.uint16)); json.dump(dict(ppu=ppu, sx=sx, sy=sy, W=W, H=H), open(f'{OUT}/{n}.json', 'w')); os.close(fd); os.remove(f'{OUT}/{n}.lock'); print(n, W, H, round(time.time()-t, 1), 'depth', round(float(z.min()), 1), round(float(np.percentile(z, 99)), 1), flush=True)
    print('ready', len([n for n in P if os.path.exists(f'{OUT}/{n}.json')]), 'of', len(P))
