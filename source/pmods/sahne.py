# butun modulleri tek sahnede dizer: pmods-3d.blend
import bpy,glob,os
from mathutils import Vector
D=os.path.dirname(os.path.abspath(__file__));bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene;sc.name='PMODS';x=y=0;row=0;W=520
for f in sorted(glob.glob(D+'/cikti/*.glb'),key=os.path.getsize):
    n=os.path.basename(f)[:-4];old=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=f);new=[o for o in bpy.data.objects if o not in old]
    c=bpy.data.collections.new(n);sc.collection.children.link(c)
    for o in new:
        for q in list(o.users_collection): q.objects.unlink(o)
        c.objects.link(o)
    bpy.context.view_layer.update();p=[o.matrix_world@Vector(v) for o in new if o.type=='MESH' for v in o.bound_box]
    a=[min(v[i] for v in p) for i in range(3)];b=[max(v[i] for v in p) for i in range(3)]
    if x+b[0]-a[0]>W: x=0;y-=row+14;row=0
    e=bpy.data.objects.new('SM_'+n,None);e.empty_display_size=4;c.objects.link(e)
    for o in new:
        if o.parent is None: o.parent=e
        if not o.name.startswith('SM_'): o.name='SM_'+n+'_'+o.name.split('.')[0]
    e.location=(x-a[0],y-b[1],-a[2]);x+=b[0]-a[0]+14;row=max(row,b[1]-a[1])
bpy.ops.file.pack_all();bpy.ops.wm.save_as_mainfile(filepath=D+'/pmods-3d.blend',compress=True);print(len(sc.objects),W,y-row)
