"""Eye-level close-ups (one person, see-through background) and the window set. python busts.py LIMIT names... -> SP/b.<name>.webp + .json"""
import time, json, numpy as np, cv2
from sprites import *
from furn import teddy
B5 = lambda who, pose, yaw=0, mood='smile', li='day', vh=1.9, prop=None, cz=None, w=1.05, **kw: dict(who=who, n=5, fn=P_(pose, mood, prop=prop, **kw)[1], yaw=yaw, li=li, vh=vh, prop=prop, cz=cz, w=w)
def BW(who, c, yaw=0, li='day', vh=2.4, cz=None, w=1.2, prop=None): return dict(who=who, n=c[0], fn=c[1], yaw=yaw, li=li, vh=vh, prop=c[2] or prop, cz=cz, w=w)
UP_ = (-.34, 0, 0)
BU = dict(
    milo=B5('milo', 'st', 14, li='warm'), milo_l=B5('milo', 'st', -24, li='warm'), milo_stern=B5('milo', 'st', -28, 'stern', 'warm'), milo_look=B5('milo', 'st', 26, 'stern', 'warm', head=UP_), milo_sad=B5('milo', 'sadp', 12, 'sad', 'warm'), milo_scare=B5('milo', 'st', 30, 'scare', 'night'), milo_happy=B5('milo', 'hips', 10, 'happy', 'warm', vh=2.2), milo_read=B5('milo', 'read', 10, 'down', 'day', vh=2.2, prop='paper'), milo_btn=B5('milo', 'hold1', 20, 'smile', 'warm', vh=2.2, prop='button', head=(.25, .1, 0)), milo_point=B5('milo', 'point', 16, 'stern', 'warm', vh=2.7, cz=.25),
    nina_tell=B5('nina', 'point', 10, 'scare', 'day', vh=2.6, cz=.2), nina_arm=B5('nina', 'arm', 6, 'scare', 'warm', vh=2.2), nina_sleeve=B5('nina', 'sleeve', 6, 'sad', 'warm', vh=2.2), nina=B5('nina', 'st', -14, 'smile', 'warm'), ninap=B5('ninap', 'st', 16, 'scare', 'day'), ninap_wave=BW('ninap', wave(), 8, vh=2.7, cz=.2), ninap_hips=B5('ninap', 'hips', 4, 'stern', 'warm', vh=2.3), ninap_happy=B5('ninap', 'st', -10, 'happy', 'warm'), ninap_eat=B5('ninap', 'bite', 8, 'smile', 'warm', vh=2.1, prop='roll'),
    ninaz=B5('ninaz', 'zst', 8, 'z', 'warm'), ninaz_hold=B5('ninaz', 'zhold', 14, 'z', 'warm', vh=2.4, prop='button'), ninaz_eat=B5('ninaz', 'bite', 8, 'z', 'warm', vh=2.1, prop='roll'),
    oscar_laugh=BW('oscar', laugh(), 12, vh=2.3), oscar=B5('oscar', 'st', -20, 'smile', 'warm'), oscar_think=B5('oscar', 'st', -8, 'sad', 'warm', head=(.12, 0, 0)), oscar_mad=B5('oscar', 'hips', 14, 'stern', 'warm', vh=2.3), oscar_ask=B5('oscar', 'st', 24, 'scare', 'warm'),
    gary=B5('gary', 'st', 12), gary_wave=BW('gary', wave(), 10, vh=2.8, cz=.2), garyz=B5('garyz', 'zst', 10, 'z', 'day'), garyz_n=B5('garyz', 'zst', -12, 'z', 'night'), garyz_bill=B5('garyz', 'zhold', -14, 'z', 'night', vh=2.6, prop='bill', w=1.2), garyz_eat=B5('garyz', 'bite', 10, 'z', 'day', vh=2.2, prop='roll'), garyz_wave=BW('garyz', wave('z', head=(.05, 0, .10)), 10, vh=2.8, cz=.2), garyz_let=B5('garyz', 'zhold', 14, 'z', 'day', vh=2.6, prop='letter', w=1.2),
    june_phone=B5('june', 'phone', -16, 'stern', 'cool', vh=2.1, prop='phone'), june_pink=B5('june', 'hold1', 14, 'happy', 'cool', vh=2.4, prop='flaskp', w=1.2, rs=(1.75, .05)), june=B5('june', 'st', 18, 'smile', 'cool'), june_soot=B5('june', 'st', 0, 'scare', 'cool'), june_sad=B5('june', 'sadp', 10, 'sad', 'cool'),
    mayor_phone=B5('mayor', 'phone', 16, 'happy', 'day', vh=2.6, prop='phone', cz=.15), mayor_pie=B5('mayor', 'bite', 6, 'scare', 'warm', vh=2.6, prop='pie', cz=.12), mayorz=B5('mayorz', 'zst', 8, 'z', 'day', vh=2.6, cz=.15),
    walter_can=B5('walter', 'hold1', 14, 'happy', 'day', vh=2.4, prop='can', rs=(1.7, .05), w=1.2), walter_sad=B5('walter', 'hold1', 10, 'sad', 'warm', vh=2.2, prop='can', head=(.3, .1, 0)), walter=B5('walter', 'st', -14, 'smile', 'warm'),
    olsenz=B5('olsenz', 'bite', -12, 'z', 'warm', vh=2.2, prop='loaf'), olsen=B5('olsen', 'hold', -10, 'stern', 'warm', vh=2.2, prop='loaf'), kevin=B5('kevin', 'zst', 6, 'z', 'cool'), kevinh=B5('kevinh', 'bite', 8, 'happy', 'cool', vh=2.2, prop='sandw'), pete=B5('pete', 'hips', 10, 'stern', 'day', vh=2.3), petez=B5('petez', 'zst', 8, 'z', 'day'), teacher=B5('teacher', 'st', -14, 'happy', 'day'), mom=B5('mom', 'st', -18, 'smile', 'day'), kid1=BW('kid1', laugh(), -10, vh=2.2), kid3=BW('kid3', laugh(), 10, vh=2.2))
SH5 = lambda who, eyes, mouth, yaw=0, li='warm', vh=1.9, pose='st', prop=None, cz=None, w=1.05, **kw: dict(who=who, n=1, fn=(lambda a, i, n, pr: (a.pose(**{**PZ[pose], **kw}), a.face(eyes, mouth, .05, .01))), yaw=yaw, li=li, vh=vh, prop=prop, cz=cz, w=w)
BU.update(ninad=B5('ninad', 'st', -10, 'smile', 'day'), ninad_n=B5('ninad', 'hips', 12, 'stern', 'night', vh=2.3), ninad_up=B5('ninad', 'st', 10, 'smile', 'night', head=(-.30, 0, 0)), ninaf=B5('ninaf', 'st', 12, 'smile', 'warm'), ninaw=B5('ninaw', 'st', -12, 'scare', 'night'), ninaw_hips=B5('ninaw', 'hips', 8, 'stern', 'night', vh=2.3), ninas_sun=SH5('ninas', 'open', 'grin', 6, 'dawn', head=(-.16, 0, 0)), ninap_t=B5('ninap', 'hold1', 26, 'smile', 'night', vh=2.4, prop='torch', w=1.2, rs=(1.45, -.1)), ninap_sad=B5('ninap', 'hold1', 20, 'sad', 'night', vh=2.4, prop='torch', w=1.2, rs=(1.2, -.1)), ninap_idea=B5('ninap', 'point', 6, 'happy', 'warm', vh=2.7, cz=.22), ninap_q=B5('ninap', 'st', 24, 'sad', 'warm'), ninap_zz=SH5('ninap', 'open', 'flat', -10, 'night'),
    mayor_sp=BW('mayor2', speech(), 8, vh=2.9, cz=.12, w=1.25), mayor_st=BW('mayor2', STOP, 8, vh=2.9, cz=.12, w=1.25), mayor_n=B5('mayor', 'st', -10, 'scare', 'night', vh=2.6, cz=.15, head=(-.2, 0, 0)), mayor_nh=B5('mayor', 'hips', 8, 'happy', 'night', vh=2.8, cz=.12, w=1.2), mayors_st=BW('mayors', STOP, 8, 'night', vh=2.9, cz=.12, w=1.25), mayors_br=BW('mayors', (6, CL['mayors'][1][1][2][1], None), 4, 'dawn', vh=3.1, cz=.16, w=1.3), mayors=B5('mayors', 'st', 14, 'smile', 'dawn', vh=2.6, cz=.15),
    farmer_sad=B5('farmerh', 'sadp', 10, 'sad', 'warm'), garyh=B5('garyh', 'st', 8, 'smile', 'day', vh=2.2, cz=.05), garyi_sad=B5('garyi', 'sadp', -10, 'sad', 'warm'), garyi_let=B5('garyi', 'hold1', 12, 'happy', 'warm', vh=2.5, prop='letter', w=1.2, rs=(1.6, -.05)), garyw_l=B5('garyw', 'hold1', 14, 'sad', 'night', vh=2.5, prop='lantern', w=1.2, rs=(1.5, -.05)), olsen_z=SH5('olsen', 'closed', 'o', 10, 'night', head=(-.12, 0, .16)), pete_z=SH5('pete', 'down', 'flat', -8, 'night', vh=2.0), milow=B5('milow', 'st', 10, 'scare', 'night', **HUG), milow_sun=SH5('milow', 'closed', 'smile', -8, 'dawn', head=(-.18, 0, 0)), teacher_up=B5('teacher', 'st', 10, 'smile', 'warm'), mom_w=B5('mom', 'st', -16, 'smile', 'warm'), mom_sun=SH5('momw', 'closed', 'smile', 8, 'dawn', head=(-.18, 0, 0)), oscar_sun=SH5('oscarw', 'closed', 'grin', -8, 'dawn', head=(-.18, 0, 0)),
    walter_fr=SH5('walterw', 'closed', 'smile', 10, 'night', vh=2.3, pose='hold1', prop='lantern', head=(.16, 0, .06)), walter_wk=B5('walterw', 'st', -8, 'smile', 'night'), walter_sh=B5('walterw', 'st', 14, 'smile', 'warm'), petew=B5('petew', 'phone', 8, 'stern', 'night', vh=2.2, prop='whistle', rs=(1.35, -.30), re=1.75), mill=B5('mill1', 'st', 10, 'sad', 'warm', vh=2.1))
def lit(S, li):
    S.sun.data.angle = .15; S.fill.data.use_shadow = False
    if li == 'day': S.world('w', '#8fbfe8', '#fff0d8', .85); S.sun.data.energy = 3.4; S.sun.data.color = (1, .92, .78); S.sun.rotation_euler = (.75, 0, -.75); S.fill.data.energy = .5; S.fill.data.color = (.8, .88, 1); S.fill.rotation_euler = (.9, 0, .8)
    if li == 'warm': S.world('w', '#6a4a34', '#ffdcae', .50); S.sun.data.energy = 2.3; S.sun.data.color = (1, .82, .58); S.sun.rotation_euler = (.70, 0, -.80); S.fill.data.energy = .7; S.fill.data.color = (1, .88, .75); S.fill.rotation_euler = (1.1, 0, .9)
    if li == 'cool': S.world('w', '#b9d4e2', '#f4f8fb', .75); S.sun.data.energy = 2.4; S.sun.data.color = (1, .97, .93); S.sun.rotation_euler = (.65, 0, -.70); S.fill.data.energy = .6; S.fill.data.color = (.75, .9, 1); S.fill.rotation_euler = (1.0, 0, .8)
    if li == 'night': S.world('w', '#22336b', '#5a72b0', .60); S.sun.data.energy = 2.0; S.sun.data.color = (.62, .74, 1); S.sun.rotation_euler = (.80, 0, .95); S.fill.data.energy = .9; S.fill.data.color = (1, .78, .52); S.fill.rotation_euler = (1.1, 0, -.9)
    if li == 'dawn': S.world('w', '#7f8fd0', '#ffc48a', .62); S.sun.data.energy = 4.4; S.sun.data.color = (1, .66, .34); S.sun.rotation_euler = (1.12, 0, -.55); S.fill.data.energy = .5; S.fill.data.color = (.62, .72, 1); S.fill.rotation_euler = (1.0, 0, .9)
    S.sc.world = S.worlds['w']
def shoot(S, path, bord=None):
    r = S.sc.render; r.filepath = path; r.use_border = r.use_crop_to_border = bord is not None
    if bord: r.border_min_x, r.border_max_x, r.border_min_y, r.border_max_y = bord
    bpy.ops.render.render(write_still=True); return cv2.imread(path, cv2.IMREAD_UNCHANGED)
def stage(W, H, smp): MATS.clear(); actors._FM.clear(); S = Stage(W, H); S.engine('CYCLES', smp); c = S.sc.cycles; c.max_bounces = 4; c.adaptive_threshold = .04; r = S.sc.render; r.film_transparent = True; r.image_settings.file_format = 'PNG'; r.image_settings.color_mode = 'RGBA'; r.image_settings.compression = 5; S.sc.view_settings.exposure = .12; return S
def bust(n):
    d = BU[n]; H = int(1000*float(os.environ.get('Q', 1))); W = int(H*d['w']*1.12); S = stage(W, H, 6); lit(S, d['li']); a = make(d['who']); k = a.scale; ca = Cache(); a.at(0, 0, math.radians(d['yaw'])); eye = (a.HIP+1.02+.42)*k; cz = eye-(.42 if d['cz'] is None else .42-d['cz'])*k*1.3; dist = 7.; vh = d['vh']*k*1.18; cm = S.cam; cm.data.type = 'PERSP'; cm.data.sensor_fit = 'VERTICAL'; cm.data.lens = 18/(vh/2/dist); cm.location = (0, -dist, cz+.55*k); cm.rotation_euler = (Vector((0, 0, cz))-cm.location).to_track_quat('-Z', 'Y').to_euler(); cm.data.dof.use_dof = False
    h = attach(a, d['prop'], ca); fr = []; from bpy_extras.object_utils import world_to_camera_view as w2c
    for i in range(d['n']):
        d['fn'](a, i, d['n'], d['prop']); follow(a, h)
        if d['n'] == 5 and i:
            bpy.context.view_layer.update(); m = a.head.matrix_world; p = [w2c(S.sc, cm, m @ Vector((u, v, w))) for u in (-.52, .52) for v in (-.7, -.2) for w in (-.02, .84)]; x0, x1, y0, y1 = max(0, min(q[0] for q in p)), min(1, max(q[0] for q in p)), max(0, min(q[1] for q in p)), min(1, max(q[1] for q in p)); x0, x1 = int(x0*W)/W, int(x1*W)/W; y0, y1 = int(y0*H)/H, int(y1*H)/H; q = shoot(S, f'/tmp/b_{os.getpid()}.png', (x0, x1, y0, y1)); f = fr[0].copy(); ty, lx = int(round(H-y1*H)), int(round(x0*W)); f[ty:ty+q.shape[0], lx:lx+q.shape[1]] = q; fr.append(f); S.sc.render.use_border = S.sc.render.use_crop_to_border = False
        else: fr.append(shoot(S, f'/tmp/b_{os.getpid()}.png'))
    A = np.max([f[..., 3] for f in fr], 0); xs = np.where(A.max(0) > 8)[0]; ys = np.where(A.max(1) > 8)[0]; x0, x1, y0 = max(0, xs.min()-2), min(W, xs.max()+3), max(0, ys.min()-2); st = np.concatenate([f[y0:, x0:x1] for f in fr], 1); cv2.imwrite(f'{OUT}/b.{n}.webp', st, [cv2.IMWRITE_WEBP_QUALITY, 93]); json.dump([len(fr), int(x1-x0), int(H-y0), W/2-x0, float(H)], open(f'{OUT}/b.{n}.json', 'w'))
# ------------------------------------------------ the window, seen from inside
WW, WH = 2112, 1188
def wcam(S):
    c = S.cam; c.data.type = 'PERSP'; c.data.sensor_fit = 'VERTICAL'; c.data.lens = 98; c.location = (0, -3.6, 1.66); c.rotation_euler = (Vector((.12, 3, 1.44))-c.location).to_track_quat('-Z', 'Y').to_euler(); c.data.dof.use_dof = False
def wlit(S, out=False):
    if out: lit(S, 'night'); S.sun.data.energy = 1.5; S.sun.rotation_euler = (.7, 0, 2.5); S.fill.data.energy = 1.9; S.fill.data.color = (1, .80, .55); S.fill.rotation_euler = (1.25, 0, .25)      # moon behind her, warm light from the window in her face
    else: lit(S, 'warm'); S.sun.data.energy = 1.5; S.sun.rotation_euler = (.75, 0, -.95); S.fill.data.energy = .35
def wwall(S, boards):
    x0, x1, z0, z1, y = -1.42, 1.42, .72, 2.38, 3.; B = Batch('ww'); pl = plaster('#f2d9aa'); wn = planks('#8f5f3a', .24, 'x'); T = .3
    for a, b, c, d in ((-5, x0, 0, 5), (x1, 5, 0, 5), (x0, x1, 0, z0), (x0, x1, z1, 5)): B.box(pl, ((a+b)/2, y+T/2, (c+d)/2), (b-a, T, d-c), bevel=0)
    f = plain('#f7efe0', .5); [B.box(f, (q*1.46, y-.02, (z0+z1)/2), (.17, .40, z1-z0+.28), bevel=.03) for q in (-1, 1)]; B.box(f, (0, y-.02, z1+.07), (3.12, .40, .17), bevel=.03); B.box(f, (0, y-.10, z0-.05), (3.3, .62, .14), bevel=.04); B.box(f, (0, y+.12, 1.93), (2.84, .08, .07), bevel=.01); [B.box(f, (q*.0, y+.12, (z0+z1)/2), (.07, .08, z1-z0), bevel=.01) for q in ()]
    B.box(wood('#6b4529'), (0, y-.34, z1+.42), (3.9, .07, .07), bevel=.03); [B.ball(plain('#e9b93c', .3, .8), (q*1.98, y-.34, z1+.42), .08, sub=2) for q in (-1, 1)]
    B.box(wn, (0, y-.03, .30), (10, .06, .62), bevel=0)
    if boards:
        s_ = plain('#eadfc6', .95, grain=.5); [B.box(s_, (-1.75+i*.88, y-.52, .33), (.86, .5, .62), (0, 0, .05*(-1)**i), bevel=.17, seg=5) for i in range(5)]; bw = wood('#9a6b3f'); [B.box(bw, (0, y-.24, z), (3.7, .07, .24), (0, q, 0), bevel=.02) for z, q in ((2.22, .035),)]; [B.cyl(plain('#8f959d', .3, .8), (q*1.62, y-.29, 2.22-q*.055), .035, .04, (pi/2, 0, 0), n=12) for q in (-1, 1)]
    else: B.cyl(plain('#c9653a', .7), (1.05, y-.22, z0+.16), .13, .26, r2=.16, n=22); [B.ball(plain('#5fa84a', .9, grain=.5), (1.05+.12*math.cos(i*1.1), y-.22+.08*math.sin(i*1.1), z0+.36+.05*(i % 3)), .10, sub=2) for i in range(8)]; [B.ball(plain('#ff7f9a', .6), (1.05+.15*math.cos(i*1.7+.3), y-.28+.05*math.sin(i*1.7), z0+.46+.04*(i % 2)), .05, sub=2) for i in range(5)]
    B.done()
def curtain(S, q):
    B = Batch('cu'); m = plain('#7a4f8f', .95, grain=.4); m2 = plain('#694180', .95, grain=.4); y = 2.62
    for i in range(9): x = q*(.02+i*.21+.10); B.cyl(m if i % 2 else m2, (x, y+.03*(i % 2), 1.78), .125, 2.05, n=18); B.cyl(plain('#e9b93c', .3, .8), (x, y+.02, 2.80), .05, .03, (0, pi/2, 0), n=14)
    B.done()
WL = dict(wall_b=('in', lambda S: wwall(S, True)), wall_c=('in', lambda S: wwall(S, False)), cur_l=('in', lambda S: curtain(S, -1)), cur_r=('in', lambda S: curtain(S, 1)))
def wp(who, x, y, yaw, out, n, fn, prop=None): return ('out' if out else 'in', who, x, y, yaw, n, fn, prop)
def zf(pose, L, **k):
    def f(a, i, n, pr): a.pose(**{**PZ[pose], **k}); a.face(*L[i])
    return f
WA = dict(nz=wp('ninaz', -.30, 3.95, 6, True, 5, zf('zst', [('open', 'flat'), ('closed', 'flat'), ('down', 'flat'), ('right', 'flat'), ('happy', 'smile')], head=(0, 0, .10), rs=(.1, .08))), nzh=wp('ninaz', -.30, 3.95, 6, True, 4, zf('zhold', [('open', 'flat'), ('closed', 'flat'), ('down', 'flat'), ('right', 'smile')], rs=(1.95, -.22), re=.75, head=(0, 0, .08)), 'button'),
    osl=wp('oscar', 1.12, 1.75, -62, False, 5, zf('st', [('open', 'flat'), ('closed', 'flat'), ('wide', 'o'), ('open', 'talk'), ('sad', 'sad')])), osh=wp('oscar', .98, 2.05, 158, False, 1, zf('glass', [('open', 'flat')], ls=(1.95, .25), le=.05)), osm=wp('oscar', 1.12, 1.75, -40, False, 5, zf('hips', [('stern', 'flat'), ('closed', 'flat'), ('stern', 'talk'), ('stern', 'talk2'), ('stern', 'sad')])), nh=wp('ninap', -.30, 3.95, 6, True, 4, zf('st', [('happy', 'grin'), ('open', 'smile'), ('open', 'talk'), ('happy', 'smile')])))
def window_(n):
    q = float(os.environ.get('Q', 1)); W, H = int(WW*q), int(WH*q); S = stage(W, H, 14 if n in WL else 8); wcam(S); r = S.sc.render; fr = []
    if n in WL: wlit(S); WL[n][1](S); fr = [shoot(S, f'/tmp/w_{os.getpid()}.png')]
    else:
        io, who, x, y, yaw, k, fn, prop = WA[n]; wlit(S, io == 'out'); a = make(who); ca = Cache(); a.at(x, y, math.radians(yaw)); h = attach(a, prop, ca)
        for i in range(k): fn(a, i, k, prop); follow(a, h); fr.append(shoot(S, f'/tmp/w_{os.getpid()}.png'))
    A = np.max([f[..., 3] for f in fr], 0); xs = np.where(A.max(0) > 4)[0]; ys = np.where(A.max(1) > 4)[0]; x0, x1, y0, y1 = xs.min(), xs.max()+1, ys.min(), ys.max()+1; st = np.concatenate([f[y0:y1, x0:x1] for f in fr], 1); cv2.imwrite(f'{OUT}/w.{n}.webp', st, [cv2.IMWRITE_WEBP_QUALITY, 93]); json.dump([len(fr), int(x1-x0), int(y1-y0), int(x0), int(y0), W, H], open(f'{OUT}/w.{n}.json', 'w'))
# ------------------------------------------------ things very close
def hand(B, x, y, z, c, sl, a=0, st=None):
    m = plain(c, .6); s_ = plain(sl, .85, grain=.2); u = lambda d: (x+d*math.sin(a), y-d*math.cos(a), z-.02); B.box(m, (x, y, z), (.62, .60, .40), (0, 0, a), bevel=.13, seg=6); B.box(s_, u(1.02), (.70, 1.6, .50), (0, 0, a), bevel=.10, seg=5); [B.box(plain(st, .85), u(.45+i*.30), (.712, .10, .512), (0, 0, a), bevel=.09, seg=4) for i in range(5)] if st else None
def bigbutton(B, x, y, z, s=1., rot=(0, 0, 0), c='#e8455a'):
    m = plain(c, .28); M_ = Euler(rot).to_matrix()
    def at(u, v, w): p = M_ @ Vector((u*s, v*s, w*s)); return (x+p[0], y+p[1], z+p[2])
    B.lathe(m, [(0, -.02*s), (.17*s, -.02*s), (.185*s, 0), (.185*s, .03*s), (.165*s, .045*s), (.13*s, .03*s), (0, .03*s)], (x, y, z), n=40, rot=rot); [B.cyl(plain('#5a1522', .7), at(u*.045, v*.045, .031), .02*s, .012*s, rot, n=14) for u in (-1, 1) for v in (-1, 1)]
def x_btnz(S): lit(S, 'night'); S.fill.data.energy = 1.6; S.sun.rotation_euler = (.6, 0, .9); B = Batch('x'); hand(B, 0, 0, 0, GREEN, '#a9d4f2', a=-.55, st='#ffffff'); bigbutton(B, .02, .03, .235, 1.05, (.30, -.05, .5)); B.done(); return (.25, -2.2, 1.75), (-.05, -.05, .10), 58
def x_btnm(S):
    lit(S, 'warm'); B = Batch('x'); hand(B, -.38, .0, .60, '#f2cfa6', '#ffffff', a=-1.25); bigbutton(B, -.34, -.02, .835, 1.05, (.34, .05, .4)); B.box(wood('#b57a43'), (0, .5, -.06), (6, 4, .12), bevel=.02); g = glassyr('#e6f4fb', .16); B.lathe(g, [(0, 0), (.42, 0), (.46, .06), (.46, .86), (.36, 1.0), (.36, 1.08)], (.75, .75, .0), n=44); R = random.Random(5); cs = ('#3f8fc4', '#ffcf4a', '#59b36a', '#f4f4f0', '#8a5bb0', '#ef8a3c', '#e8455a', '#ff8fb0')
    for i in range(70): a = R.uniform(0, 6.28); q = .30*math.sqrt(R.random()); bigbutton(B, .75+q*math.cos(a), .75+q*math.sin(a), .06+.66*i/70, .62, (R.uniform(-.9, .9), R.uniform(-.9, .9), a), R.choice(cs))
    B.done(); return (.05, -3.0, 1.75), (.12, .3, .52), 58
def x_flask(c):
    def f(S):
        lit(S, 'cool'); B = Batch('x'); B.box(plain('#f4f7f9', .3), (0, .6, -.06), (7, 5, .12), bevel=.02); l = plain(c, .12, emit=1.0); g = glassyr('#eaf6fc', .16); B.lathe(l, [(0, .03), (.50, .03), (.54, .10), (.36, .52), (0, .52)], n=48); B.lathe(g, [(0, 0), (.53, 0), (.58, .09), (.19, .98), (.19, 1.36), (.25, 1.42)], n=48); [B.ball(plain(c, .1, emit=1.4), (.15*math.cos(i*2.1), .12*math.sin(i*2.1)-.15, .52+.02*(i % 3)), .035+.012*(i % 3), sub=2) for i in range(6)]
        for i, k in enumerate(('#5fc4ff', '#ffb52e', '#b07aff')): x = (-1.55, 1.5, 2.2)[i]; B.lathe(plain(k, .12, emit=.7), [(0, .02), (.33, .02), (.35, .08), (.2, .40), (0, .40)], (x, 1.3, 0), n=36); B.lathe(g, [(.36, .0), (.38, .06), (.13, .7), (.13, .95)], (x, 1.3, 0), n=36)
        B.done(); S.light('POINT', (0, -.6, .7), 12, hexc(c)[:3], .3); return (0, -4.2, 1.35), (0, 0, .62), 62
    return f
def x_can(S):
    lit(S, 'warm'); B = Batch('x'); B.box(planks('#8f6a48', .5, 'x'), (0, 1, -.06), (9, 6, .12), bevel=0); m = plain('#c3ccd4', .25, .85); r = plain('#d8433a', .5); w = plain('#fff3df', .6); B.cyl(m, (0, 0, .55), .42, 1.1, n=56, bevel=.03); B.cyl(r, (0, 0, .55), .428, .88, n=56); B.cyl(w, (0, 0, .55), .434, .40, n=56); R = random.Random(3)
    for i in range(9): a = R.uniform(-1, 1); x, y = R.choice((-1, 1))*R.uniform(1.0, 2.6), R.uniform(.5, 2.6); B.cyl(m, (x, y, .40), .40, 1.02, (pi/2, 0, a), n=36, bevel=.03); B.cyl(r, (x, y, .40), .407, .80, (pi/2, 0, a), n=36)
    o = B.done(); text('BEANS', .235, '#d8433a', (0, -.445, .55), parent=o, extrude=.01); return (.35, -4.2, 1.5), (0, 0, .5), 62
def x_chess(S):
    lit(S, 'cool'); B = Batch('x'); [B.box(plain('#f4ead2' if (i+j) % 2 else '#5a3f2c', .4), (-1.75+i*.5, -1.75+j*.5, -.05), (.5, .5, .1), bevel=.005) for i in range(8) for j in range(8)]; B.box(wood('#8a5a35'), (0, 0, -.1), (4.4, 4.4, .14), bevel=.04)
    def pc(x, y, c, h, k): m = plain(c, .3); B.lathe(m, [(0, 0), (.17, 0), (.18, .05), (.10, .12), (.075, h*.62), (.12, h*.66), (.07, h*.72), (.0, h*.72)], (x, y, 0), n=26); (B.ball(m, (x, y, h*.86), .105, sub=3) if k == 'p' else B.lathe(m, [(0, h*.7), (.09, h*.7), (.15, h*1.0), (.0, h*.96)], (x, y, 0), n=22) if k == 'q' else [B.lathe(m, [(0, h*.7), (.09, h*.7), (.13, h*.96), (.0, h*.98)], (x, y, 0), n=22), B.box(m, (x, y, h*1.08), (.05, .05, .2), bevel=.01), B.box(m, (x, y, h*1.10), (.14, .05, .05), bevel=.01)])
    G = lambda i: -1.75+i*.5
    [pc(G(i), G(j), '#1d1a18', h, k) for i, j, h, k in ((1, 5, .5, 'p'), (2, 5, .5, 'p'), (4, 4, .5, 'p'), (5, 3, .85, 'q'), (6, 5, .5, 'p'), (4, 7, .95, 'k'), (3, 3, .5, 'p'), (7, 6, .5, 'p'))]; [pc(G(i), G(j), '#fffaf0', h, k) for i, j, h, k in ((6, 1, .95, 'k'), (7, 1, .5, 'p'), (1, 2, .5, 'p'))]; B.done(); return (-.6, -5.0, 3.2), (.25, .2, .1), 52
def switchp(B, T, x, y, z, lab, on, c, s=1.):
    """a big lever on a steel plate, faces -Y"""
    st = plain('#c3cad3', .3, .75); d = plain('#23262e', .5, .3); y0 = y; B.box(st, (x, y0, z), (1.75*s, .16, 2.75*s), bevel=.06, seg=4); [B.cyl(plain('#8b939e', .3, .8), (x+q*.74*s, y0-.09, z+r*1.24*s), .055*s, .04, (pi/2, 0, 0), n=16) for q in (-1, 1) for r in (-1, 1)]; B.box(d, (x, y0-.09, z-.10*s), (.42*s, .05, 1.35*s), bevel=.08*s, seg=4); a = .62 if on else -.62; q = Vector((x, y0-.12, z-.10*s)); v = Vector((0, -math.cos(a), math.sin(a))); [B.cyl(plain('#e9edf2', .25, .85), tuple(q+v*.42*s), .085*s, .84*s, tuple(v.to_track_quat('Z', 'Y').to_euler()), n=20)]; B.ball(plain(c, .22), tuple(q+v*.90*s), .21*s, sub=4); T += [(lab, .34*s if len(lab) < 5 else .24*s, '#1b1f3a', (x, y0-.10, z+1.02*s)), ('ON', .15*s, '#2f9a4a' if on else '#7f8894', (x+.50*s, y0-.10, z+.42*s)), ('OFF', .15*s, '#7f8894' if on else '#d8353f', (x+.50*s, y0-.10, z-.62*s))]; B.ball(glow('ld'+lab+str(on), '#5fff8a' if on else '#ff4a3a', 6), (x-.52*s, y0-.10, z+.42*s if on else z-.62*s), .07*s, sub=3)
def x_sw(L):
    def f(S):
        lit(S, 'cool'); S.sun.rotation_euler = (.75, 0, -.6); B = Batch('x'); T = []; n = len(L); B.box(plain('#3a4a7a', .7, grain=.15), (0, .25, 1.5), (16, .2, 9), bevel=0)
        for i, (lab, on, c) in enumerate(L): switchp(B, T, (i-(n-1)/2)*2.15, 0, 1.5, lab, on, c, 1.15 if n == 1 else .92)
        o = B.done(); [text(t, z, c, p, parent=o, extrude=.004) for t, z, c, p in T]; return ((.9, -5.6, 1.9), (0, 0, 1.45), 60) if n == 1 else ((.5, -8.4, 1.8), (0, 0, 1.45), 68)
    return f
def x_globe(k):
    def f(S):
        S.world('w', '#02030a', '#02030a', .25); S.sc.world = S.worlds['w']; S.sun.data.energy = 4.2 if k != 'earthd' else .5; S.sun.data.color = (1, .96, .88) if k != 'earthd' else (.6, .7, 1); S.sun.rotation_euler = (1.25, 0, -1.0); S.fill.data.energy = .10 if k != 'earthd' else .30; S.fill.data.color = (.4, .55, 1); S.fill.rotation_euler = (1.2, 0, 1.2); m = N('gl'+k); c = m.coord(); B = Batch('x')
        if k == 'moon': m.color(m.ramp(m.noise(c, 2.0, 6), [(.35, '#8d9097'), (.62, '#d6d8dc')])); v = m.new('ShaderNodeTexVoronoi', feature='F1'); v.inputs['Scale'].default_value = 3.2; m.link(c, v.inputs['Vector']); m.rough(.95); m.bump(m.ramp(v.outputs['Distance'], [(.10, (0, 0, 0, 1)), (.26, (1, 1, 1, 1))]), .55, .08)
        else:
            ice = k == 'earthd'; land = m.ramp(m.noise(c, 1.25, 8), [(.50, (0, 0, 0, 1)), (.53, (1, 1, 1, 1))]); gr = m.ramp(m.noise(c, 4., 5), [(.35, '#3f8f3a' if not ice else '#c9d6e6'), (.65, '#a9b85a' if not ice else '#eef4fc')]); col = m.mix(land, '#1f6fc0' if not ice else '#8fb4d8', gr); p = m.new('ShaderNodeSeparateXYZ'); m.link(c, p.inputs[0]); cap = m.ramp(m.math('ABSOLUTE', p.outputs[2]), [(.80 if not ice else .3, (0, 0, 0, 1)), (.88 if not ice else .7, (1, 1, 1, 1))]); col = m.mix(cap, col, '#ffffff'); cl = m.ramp(m.noise(c, 2.6, 8), [(.56, (0, 0, 0, 1)), (.72, (1, 1, 1, 1))]); m.color(m.mix(cl, col, '#ffffff')); m.rough(.6)
        B.ball(m.m, (0, 0, 0), 1., sub=6); o = B.done(); o.rotation_euler = (.25, .35, .9); return (0, -6.0, 0), (0, 0, 0), 60
    return f
def x_lamp(S):
    lit(S, 'night'); S.sun.data.energy = 1.0; B = Batch('x'); st = brick('#bfb09a', '#9c8d78', scale=1.); B.box(st, (0, .5, -.25), (9, 2.4, .5), bevel=.04); B.box(snowmat(), (-1.9, .6, .05), (3.0, 1.9, .16), bevel=.07, seg=3); k = plain('#33363d', .45, .3); B.cyl(k, (0, 0, .10), .42, .20, n=40, bevel=.03); B.cyl(k, (0, 0, .28), .34, .18, r2=.26, n=40); g = glassyr('#fff2d0', .16); B.lathe(g, [(.27, .36), (.36, .60), (.34, .95), (.25, 1.12)], n=44); fl = glow('flm', '#ffb84a', 10.); B.ball(fl, (0, 0, .56), .07, (1, 1, 1.9), sub=3); B.cyl(plain('#e8e0d0', .8), (0, 0, .43), .03, .12, n=10); B.cyl(k, (0, 0, 1.17), .30, .12, r2=.16, n=40); B.cyl(k, (0, 0, 1.28), .12, .12, n=24); [B.cyl(k, (q*.36, 0, .78), .018, .95, n=8) for q in (-1, 1)]; o = B.done(); S.light('POINT', (0, -.1, .62), 22, hexc('#ffb04a')[:3], .08); return (.7, -4.4, 1.35), (.05, 0, .62), 62
def x_ted(S):
    lit(S, 'night'); B = Batch('x'); B.box(plain('#8a6fd0', .95, grain=.5), (0, .6, -.10), (9, 4, .2), bevel=.05); B.box(plain('#ffffff', .95, grain=.3), (.2, 1.5, .55), (3.4, .7, 1.4), (-.25, 0, 0), bevel=.25, seg=5); ic = plain('#cfe9ff', .08); B.cyl(ic, (0, -.62, 1.13), .085, .62, (pi, 0, 0), r2=.004, n=14); B.ball(ic, (0, -.61, 1.45), .13, (1.2, .8, .7), sub=3); [B.cyl(ic, (x, -.50, 1.24), .035, l, (pi, 0, 0), r2=.003, n=10) for x, l in ((-.17, .26), (.18, .32))]; [B.ball(snowmat(), p, r, (1.4, 1, .5), sub=3) for p, r in (((-.42, .05, 2.17), .16), ((.05, .02, 2.10), .22), ((.55, -.2, .55), .13))]; B.done(); t = teddy(); t.scale = (2.15,)*3; t.rotation_euler = (0, 0, .06); return (.5, -5.2, 1.95), (0, 0, 1.12), 58
XS = dict(sw1=x_sw([('SUN', True, '#ffc53a')]), sw0=x_sw([('SUN', False, '#ffc53a')]), sw3=x_sw([('OCEAN', True, '#3f9fe0'), ('SUN', True, '#ffc53a'), ('GRAVITY', True, '#59b36a')]), earth=x_globe('earth'), earthd=x_globe('earthd'), moon=x_globe('moon'), lamp=x_lamp, ted=x_ted, btnz=x_btnz, btnm=x_btnm, fgreen=x_flask('#8fe06a'), fpink=x_flask('#ff6fb5'), can=x_can, chess=x_chess)
def close(n):
    q = float(os.environ.get('Q', 1)); S = stage(int(1920*q), int(1080*q), 20); p, l, lens = XS[n](S); c = S.cam; c.data.type = 'PERSP'; c.data.sensor_fit = 'VERTICAL'; c.data.lens = lens; c.location = p; c.rotation_euler = (Vector(l)-Vector(p)).to_track_quat('-Z', 'Y').to_euler(); d = c.data.dof; d.use_dof = True; d.focus_distance = (Vector(l)-Vector(p)).length; d.aperture_fstop = 1.0 if n != 'btnz' else 1.6; im = shoot(S, f'/tmp/x_{os.getpid()}.png'); cv2.imwrite(f'{OUT}/x.{n}.webp', im, [cv2.IMWRITE_WEBP_QUALITY, 94]); json.dump([1, im.shape[1], im.shape[0]], open(f'{OUT}/x.{n}.json', 'w'))
def bell_():
    from rooms import bellmesh
    P = 170; W, H = 2.6, 2.2; S = stage(int(W*9*P), int(H*P), 8); lit(S, 'day'); S.sun.rotation_euler = (.80, 0, -1.02); c = S.cam; c.data.type = 'ORTHO'; c.data.sensor_fit = 'HORIZONTAL'; c.data.ortho_scale = W*9; f = Vector((LY.FX, LY.FY, LY.FZ)); c.location = Vector((0, 0, -.6))-f*40; c.rotation_euler = f.to_track_quat('-Z', 'Y').to_euler(); c.data.clip_end = 100; c.data.dof.use_dof = False
    for i in range(9): b = bellmesh(S); d = (i-4)*W; b.location = (d*LY.RT[0], d*LY.RT[1], 0); b.rotation_euler = (0, math.radians(-44+11*i), 0)
    im = shoot(S, '/tmp/bell.png'); cv2.imwrite(f'{OUT}/bell.swing.C.webp', im, [cv2.IMWRITE_WEBP_QUALITY, 94]); w = int(W*P); json.dump(dict(ppu=P, clips={'swing.C': [9, w, im.shape[0], w/2, im.shape[0]/2-.6*LY.UP[2]*P]}), open(f'{OUT}/bell.json', 'w'))
if __name__ == '__main__':
    lim = float(sys.argv[1]); t0 = time.time(); L = []
    for a in sys.argv[2:]: L += ['b.'+k for k in BU] if a == 'busts' else ['w.'+k for k in (*WL, *WA)] if a == 'window' else ['x.'+k for k in XS]+['bell'] if a == 'things' else [a]
    for n in L:
        if os.path.exists(f'{OUT}/{n}.json') and not os.environ.get('Q'): continue
        if time.time()-t0 > lim: print('time up at', n); break
        t = time.time(); bell_() if n == 'bell' else dict(b=bust, w=window_, x=close)[n[0]](n[2:]); print(n, round(time.time()-t, 1), 's', flush=True)
