"""python3 job.py film1 ENGINE SAMPLES k n : renders frames k, k+n*chunk... in 1080x1920 to fr/<film>/%05d.jpg, skipping ones that exist"""
import sys, importlib, os, time, bpy
f,eng,smp,k,n=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]); m=importlib.import_module(f); S=m.make(int(os.environ.get("RW",1080)),int(os.environ.get("RH",1920))); S.engine(eng,smp)
if eng=='CYCLES':
    p=bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type='OPTIX'; p.get_devices(); [setattr(d,'use',d.type=='OPTIX') for d in p.devices]; bpy.context.scene.cycles.device='GPU'; bpy.context.scene.cycles.denoiser='OPENIMAGEDENOISE'; bpy.context.scene.cycles.denoising_use_gpu=True; bpy.context.scene.cycles.denoising_prefilter='FAST'; bpy.context.scene.cycles.denoising_quality='BALANCED'
d=f'fr/{f}'; os.makedirs(d,exist_ok=True); N=int(round(S.end*30)); t=time.time(); c=0
only=[int(float(x)*30) for x in sys.argv[6:]]
for i in (only or [i for i in range(N) if (i//30)%n==k]):
    p=f'{d}/{i:05d}.jpg'
    if os.path.exists(p) and not only: continue
    S.render(i/30,p+'.tmp.jpg'); os.replace(p+'.tmp.jpg',p); c+=1
    if c%20==0 or only: print(k,c,round((time.time()-t)/c,3),flush=True)
print('done',k,c,flush=True)
