# yap.py <kart klasoru>: modeli kurar ve raw.glb yazar (yerel deneme)
import bpy,sys,os
D=os.path.abspath(sys.argv[1]);bpy.ops.wm.read_factory_settings(use_empty=True);sys.argv=['x']
exec(compile(open(D+'/kart.py').read(),'kart.py','exec'),{'DIR':D,'__name__':'k','MODEL':1})
bpy.ops.export_scene.gltf(filepath=D+'/raw.glb',export_format='GLB',export_yup=False,export_extras=True,export_image_format='JPEG',export_image_quality=88,export_apply=True)
