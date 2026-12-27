"""Draws small wide pictures of the finished stories, used for the left and right sides of the long video.
python wide.py seg film ...            finds every cut inside a story (also cuts hidden inside one shot)
python wide.py run W H SPP LIMIT film ...   draws; more pictures only where something moves. Can be stopped and started again."""
import sys, os, time, importlib, json, math, bpy
CODE = os.environ.get('CODE', os.path.expanduser('~/long/code')); OUT = os.environ.get('OUT', os.path.expanduser('~/long/w')); sys.path.insert(0, CODE); os.chdir(CODE)
def load(f, w, h, smp):
    m = importlib.import_module(f); S = m.make(w, h); S.engine('CYCLES', smp); from kit import Batch, plaster, planks
    if f == 'film3':        # the kitchen wall and floor go on past the old edges
        B = Batch('more'); [(B.box(plaster('#f6dfa8'), (q*11, 3.0, 3.5), (13, .1, 7.2), bevel=0), B.box(planks('#5f9fb0', .25, 'xy'), (q*11, 2.9, .6), (13, .08, 1.3), bevel=0), B.box(planks('#b98a5c', .3, 'x'), (q*11, 0, -.05), (13, 7, .1), bevel=0)) for q in (-1, 1)]; B.done(loc=(1000., 0, 0))
    if f == 'film6':        # same for the room with the mirror
        B = Batch('more'); [(B.box(plaster('#a9c9a0'), (q*11, 3.2, 2.5), (12, .1, 7), bevel=0), B.box(planks('#a5764a', .3, 'y'), (q*11, 0, -.05), (12, 10, .1), bevel=0)) for q in (-1, 1)]; B.box(plaster('#a9c9a0'), (0, 3.2, 8.5), (34, .1, 5), bevel=0); B.done(loc=(1800., 0, 0))
    r = S.sc.render; r.use_persistent_data = True; r.threads_mode = 'FIXED'; r.threads = int(os.environ.get('TH', 1)); r.image_settings.quality = 92; c = S.sc.cycles; c.use_adaptive_sampling = True; c.adaptive_threshold = .05; c.max_bounces = 3; c.diffuse_bounces = 2; c.glossy_bounces = 1; return S
def segs(f):
    d = f'{OUT}/{f}'; os.makedirs(d, exist_ok=True); p = d+'/seg.json'
    if os.path.exists(p): return json.load(open(p))
    from mathutils import Vector
    S = load(f, 64, 36, 1); N = int(round(S.end*30)); shots = {min(N-1, int(math.ceil(a*30-1e-4))) for a, _ in S.shots}; cuts = [0]; o = None; why = {}
    for i in range(N):
        S.frame(i/30); c = S.cam; n = (c.location.copy(), c.rotation_euler.to_quaternion() @ Vector((0, 0, -1)), c.data.lens, S.sc.world.name, {k: a.root.location.copy() for k, a in S.actors.items() if 'a:'+k in S.used and a.root.location.z > -40})
        if o and i:
            w = None
            if i in shots: w = 'shot'
            elif (n[0]-o[0]).length > .32 or n[1].angle(o[1]) > math.radians(6) or abs(n[2]-o[2]) > 4 or n[3] != o[3]: w = 'cam'
            elif set(n[4]) != set(o[4]): w = 'who'
            elif any((n[4][k]-o[4][k]).length > .6 for k in n[4]): w = 'jump'
            if w: cuts.append(i); why[w] = why.get(w, 0)+1
        o = n
    L = [[a, b-1] for a, b in zip(cuts, cuts[1:]+[N])]; json.dump(L, open(p+'.t', 'w')); os.replace(p+'.t', p); print(f, 'frames', N, 'parts', len(L), why, flush=True); return L
def run(w, h, smp, lim, films):
    import cv2, numpy as np
    t0 = time.time(); D = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_ULTRAFAST); x = np.arange(320); side = (x < 112) | (x >= 208); gx, gy = np.meshgrid(np.arange(320, dtype=np.float32), np.arange(180, dtype=np.float32)); tot = 0
    for f in films:
        d = f'{OUT}/{f}'; L = segs(f); S = None; T = sorted(range(len(L)), key=lambda k: L[k][0]-L[k][1])
        for k in T:
            if os.path.exists(f'{d}/{k:03d}.done'): continue
            try: os.close(os.open(f'{d}/{k:03d}.lock', os.O_CREAT | os.O_EXCL))
            except FileExistsError: continue
            if S is None: S = load(f, w, h, smp)
            a, b = L[k]; g = {}
            def pic(i):
                p = f'{d}/{i:05d}.jpg'
                if not os.path.exists(p):
                    if time.time()-t0 > lim: print('time up', tot, flush=True); os.remove(f'{d}/{k:03d}.lock'); sys.exit(3)
                    S.render(i/30, p+'.t.jpg'); os.replace(p+'.t.jpg', p)
                g[i] = cv2.resize(cv2.imread(p, 0), (320, 180), interpolation=cv2.INTER_AREA)
            def fine(i, j):
                if j-i <= 3: return
                F = D.calc(g[i], g[j], None); m = np.percentile(np.hypot(F[..., 0], F[..., 1])[:, side], 97); r = np.abs(cv2.remap(g[j], gx+F[..., 0], gy+F[..., 1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)-g[i])[:, side].mean()
                if m > 9.0 or r > 7.0: q = (i+j)//2; pic(q); fine(i, q); fine(q, j)
            n = max(1, -(-(b-a)//12)); P = sorted({a+round((b-a)*q/n) for q in range(n+1)}); [pic(i) for i in P]; [fine(i, j) for i, j in zip(P, P[1:])]; tot += len(g); open(f'{d}/{k:03d}.done', 'w').close(); print(f, k, f'{a}-{b}', 'pictures', len(g), 'sum', tot, round((time.time()-t0)/tot, 2), flush=True)
        import bpy; S = None
    print('all done', tot, round(time.time()-t0), flush=True)
if __name__ == '__main__':
    if sys.argv[1] == 'seg': [segs(f) for f in sys.argv[2:]]
    else: run(int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5]), sys.argv[6:])
