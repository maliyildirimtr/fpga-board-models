# butun modulleri kurar: cikti/<ad>.glb ve pmodTable.json.  python3 yap_hepsi.py [ad ...]
import bpy,sys,os,json
D=os.path.dirname(os.path.abspath(__file__));sel=sys.argv[1:];sys.argv=['x'];sys.path.insert(0,D);sys.path.insert(0,os.path.dirname(D))
import moduller as X
T0=X.T0;PX=1.2;tab={}
try: tab=json.load(open(D+'/cikti/pmodTable.json'))
except Exception: pass
import kart3b as k
from mathutils import Matrix,Vector
for f,s in X.MODS.items():
    if sel and f not in sel: continue
    bpy.ops.wm.read_factory_settings(use_empty=True)
    a,wh=X.atlas(s);k.init(os.path.join(D,'cikti',f),f,s.L,s.W,a,atlwh=wh,extra=k.EXTRA+[('Navy','143a72',0,.45)]);k.mat('Edge','2b5d6e',0,.7)
    hy,rows=s.hdr[0];hy-=2.54 if s.n==4 else 0  # 2x4 baslik soketin 3-6 pinlerine girer
    pads=[p for y,r in s.hdr for p in X.rah_pads(y,r,s.n)]
    if not getattr(s,'nopcb',False): k.pcb([(x,y,.45,8) for x,y in pads]+[(x,y,r,20) for x,y,r in s.holes])
    m=k.M('Govde')
    for y,r in s.hdr: X.rah(k,m,y,r,s.n)
    for g in s.static: g(k,m)
    m.done()
    st=[o for o in k.c.objects]
    # sabit parcalar tek nesne
    bpy.ops.object.select_all(action='DESELECT')
    for o in st: o.select_set(True)
    bpy.context.view_layer.objects.active=st[0];bpy.ops.object.join();st[0].name='Govde'
    zr=T0+2.54 if rows==2 else T0  # karttaki soketin ortasi
    org=lambda x,y,z:Vector((x-s.L/2,s.W/2-y,z))
    for n,pv,g in s.mov:
        q=k.M(n);g(k,q);o=q.done();o.name=n;v=org(*pv);o.data.transform(Matrix.Translation(-v));o.location=v
    sh=Vector((s.L/2+PX,hy-s.W/2,-zr))
    st[0].data.transform(Matrix.Translation(sh))
    for o in k.c.objects:
        if o is not st[0]: o.location+=sh
    bpy.context.view_layer.update();co=[o.matrix_world@Vector(v) for o in k.c.objects for v in o.bound_box];tri=sum(len(p.vertices)-2 for o in k.c.objects for p in o.data.polygons)
    bb=[g(v[i] for v in co) for i in range(3) for g in (min,max)]
    # modul koordinatina geri: x-PX, y=hy-(Y), z+zr
    tab[f]=dict(l=s.L,w=s.W,hy=round(hy,2),rows=rows,rot=s.rot,name=s.name,box=[round(v,2) for v in (bb[0]-PX,bb[1]-PX,hy-bb[3],hy-bb[2],bb[4]+zr,bb[5]+zr)],ctl=s.ctl)
    bpy.ops.export_scene.gltf(filepath=D+f'/cikti/{f}.glb',export_format='GLB',export_yup=True,export_image_format='JPEG',export_image_quality=86,export_apply=True)
    print('MODUL',f,'ucgen',tri,'kutu',tab[f]['box'],os.path.getsize(D+f'/cikti/{f}.glb')//1024,'KB')
json.dump(tab,open(D+'/cikti/pmodTable.json','w'))
