import bpy, sys, time
bpy.ops.wm.read_factory_settings(use_empty=True)
import addon_utils; addon_utils.enable('cycles')
from kit import *; from actors import *
s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.samples=24; s.cycles.use_denoising=True; s.cycles.max_bounces=3
w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; bg=next(n for n in w.node_tree.nodes if n.type=='BACKGROUND'); bg.inputs[0].default_value=(.5,.7,1,1); bg.inputs[1].default_value=.6
L=bpy.data.lights.new('s','SUN'); L.energy=4; L.angle=.02; o=bpy.data.objects.new('s',L); s.collection.objects.link(o); o.rotation_euler=(.7,.3,.4)
B=Batch('g'); B.box(cobble(),(0,0,-.05),(60,60,.1),bevel=0); B.done()
names=['finn','wren','max','lily','twin1','twin2','baker','teacher','otto','post','farmer','nurse','grimm','kid3']
fs=['smile','talk','grin','o','worry','sad','flat']
for i,n in enumerate(names):
    a=cast(n, i%1==0 and n not in('kid3',)); a.at((i%7)*2.1-6.3, -(i//7)*3.4+1, .15); a.idle(i*.7); a.face(EYES[i%8],fs[i%7],.1*(i%3-1))
c=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',c); s.collection.objects.link(co); s.camera=co; co.location=(0,-15,5.2); co.rotation_euler=(1.28,0,0); c.lens=38
s.render.resolution_x=1400; s.render.resolution_y=700; s.render.filepath='/home/claude/film/t_cast.png'; s.view_settings.view_transform='Standard'
t=time.time(); bpy.ops.render.render(write_still=True); print('sec',time.time()-t)
