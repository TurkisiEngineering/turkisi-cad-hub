"""Blender 5 ile doğrudan CAD üçgenlerinden eğitim için iki görünüş."""
from pathlib import Path
import bpy,math,json,bmesh
from mathutils import Vector
P=Path(__file__).resolve().parent
bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene
s.render.engine='CYCLES'
s.cycles.samples=9
s.cycles.use_denoising=True
s.cycles.max_bounces=4
s.render.resolution_x=1600;s.render.resolution_y=1000;s.render.resolution_percentage=100
s.render.image_settings.file_format='PNG'
s.view_settings.view_transform='AgX'
s.world=bpy.data.worlds.new('Atölye')
s.world.use_nodes=True
s.world.node_tree.nodes.get('Background').inputs[0].default_value=(.35,.42,.55,1)
s.world.node_tree.nodes.get('Background').inputs[1].default_value=.55
s.render.film_transparent=True
def mat(name,rgb,met=.7,rough=.33):
 m=bpy.data.materials.new(name);m.use_nodes=True
 sh=m.node_tree.nodes.get('Principled BSDF')
 sh.inputs['Base Color'].default_value=(*rgb,1);sh.inputs['Metallic'].default_value=met;sh.inputs['Roughness'].default_value=rough
 return m
steel=mat('Çelik',(.45,.54,.61))
amber=mat('Motor kasnağı',(1,.225,.015),.57)
blue=mat('Çıkış',(.014,.36,.67),.62)
red=mat('Kırmızı polimer',(.68,.032,.012),.05,.37)
graphite=mat('Grafit',(.04,.058,.083),.12,.39)
belt=mat('Kayış',(.008,.012,.016),.08,.61)
brass=mat('Pirinç',(.85,.423,.05))
alu=mat('Alüminyum',(.72,.8,.85),.62)
assembly=[]
for item in json.loads((P/'kaynak'/'mesh.tmp').read_text('utf8')):
 i=item['id']; j=item['part']
 mesh=bpy.data.meshes.new(item['name'])
 mesh.from_pydata([((a-37)*.01,(b-10)*.01,(c+145)*.01) for a,b,c in item['vertices']],[],item['triangles'])
 bm=bmesh.new();bm.from_mesh(mesh);bmesh.ops.remove_doubles(bm,verts=bm.verts[:],dist=.0000001)
 for face in bm.faces:face.smooth=True
 for ed in bm.edges:ed.smooth=ed.is_manifold and ed.calc_face_angle(0)<.53
 bm.to_mesh(mesh);bm.free()
 mesh.update()
 o=bpy.data.objects.new(item['name'],mesh);s.collection.objects.link(o)
 m=steel
 if i==1:m=amber if len(item['triangles'])>1300 else steel
 if i==2:m=graphite if max(v.co.x for v in mesh.vertices)-min(v.co.x for v in mesh.vertices)>.4 else steel
 if i in (3,45):m=graphite
 if i in (7,13):m=red
 if i==18:m=alu
 if i==16:m=blue
 if i in (24,44):m=belt
 if 'Threaded Insert' in item['name']:m=brass
 mesh.materials.append(m);assembly.append((i,o))
cam=bpy.data.cameras.new('Odak');co=bpy.data.objects.new('Odak',cam);s.collection.objects.link(co);s.camera=co
cam.type='ORTHO'
def light(x,y,z,power,color,sz):
 light=bpy.data.lights.new('Işık','AREA');light.energy=power;light.color=color;light.shape='DISK';light.size=sz
 ob=bpy.data.objects.new('Işık',light);s.collection.objects.link(ob);ob.location=(x,y,z)
 ob.rotation_euler=(-ob.location).to_track_quat('-Z','Y').to_euler()
light(1.2,1.4,1.6,58,(1,.878,.75),1.2)
light(.35,-1.5,1.15,87,(.61,.81,1),1.45)
light(-1.42,-.9,.8,55,(.82,.91,1),.9)
light(1.7,-.1,-.62,33,(.9,.95,1),1.7)
def shot(path,angle,cut):
 active=[]
 for i,obj in assembly:
  obj.hide_render=cut and i not in {1,2,14,15,16,17,18,19,20,21,22,23,24}
  if not obj.hide_render:active.append(obj)
 bpy.context.view_layer.update()
 target=Vector(angle).normalized()
 rot=(-target).to_track_quat('-Z','Y')
 inv=rot.inverted()
 q=[inv @ v.co for ob in active for v in ob.data.vertices]
 lo=Vector(min(v[i] for v in q) for i in range(3))
 hi=Vector(max(v[i] for v in q) for i in range(3))
 center=rot@((lo+hi)*.5)
 co.location=center+target*4;co.rotation_euler=rot.to_euler()
 cam.ortho_scale=max(hi.x-lo.x,(hi.y-lo.y)*1.6)*1.125
 s.render.filepath=str(P/path)
 bpy.ops.render.render(write_still=True)
shot('Aktarma.png',(1,.88,.49),True)
shot('Modul.png',(.76,1,.47),False)
