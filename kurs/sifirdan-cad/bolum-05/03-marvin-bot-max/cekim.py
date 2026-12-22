"""Yalnız yerel olarak OCP ile türetilmiş STL geometriyle Cycles ürün çekimi."""
import bpy, math, sys, json
import numpy as np
from mathutils import Vector
from pathlib import Path
D=Path(__file__).resolve().parent
allrows=json.loads((D/'olcumler.json').read_text())['components']
preview='preview' in sys.argv
only='foot' if 'foot' in sys.argv else 'all' if 'all' in sys.argv else None
for foot in [False, True]:
 if only and (foot!=(only=='foot')): continue
 bpy.ops.wm.read_factory_settings(use_empty=True)
 s=bpy.context.scene
 s.render.engine='CYCLES'
 s.cycles.samples=4 if preview else 16
 s.cycles.use_denoising=True
 s.cycles.max_bounces=4;s.cycles.diffuse_bounces=2;s.cycles.glossy_bounces=2
 s.render.resolution_x,s.render.resolution_y=((1600,1200) if foot else (1160,1760))
 s.render.resolution_percentage=40 if preview else 100
 s.render.film_transparent=True;s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA'
 s.render.image_settings.color_depth='8'
 s.world=bpy.data.worlds.new('Studio');s.world.use_nodes=True
 node=s.world.node_tree.nodes['Background'];node.inputs[0].default_value=(.52,.64,.78,1);node.inputs[1].default_value=.34
 s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast'
 s.view_settings.exposure=-.3
 def mat(name,color,met=.2,rough=.3,em=0):
  m=bpy.data.materials.new(name);m.use_nodes=True
  bs=m.node_tree.nodes['Principled BSDF']
  for nm,val in [('Base Color',(*color,1)),('Metallic',met),('Roughness',rough),('Emission Color',(*color,1)),('Emission Strength',em)]:bs.inputs[nm].default_value=val
  return m
 white=mat('Ceramic',(.74,.81,.88),.22,.32)
 graphite=mat('Graphite',(.045,.068,.084),.60,.29)
 steel=mat('Steel',(.34,.43,.53),.76,.27)
 black=mat('Carbon',(.014,.019,.024),.05,.4)
 lime=mat('Lime',(.42,.86,.04),.22,.26)
 cyan=mat('LED',(.07,.69,1),.16,.25,2)
 glass=mat('Visor',(.008,.028,.043),.47,.18)
 blue=mat('Cobalt',(.025,.20,.36),.57,.30)
 def material(n):
  if 'light_bar' in n:return cyan
  if n in ('head_camera','head_face_panel'):return glass
  if any(k in n for k in ('magnet','discs','cable','sleeve','_link_box','_link_cylinder')):return black
  if any(k in n for k in ('sole','torso_band','ear_pod','knee_cap','ankle_crank','foot_post')):return lime
  if any(k in n for k in ('_shell','cover','cap_','neck','head','torso_cover')):return white
  if any(k in n for k in ('bearing','_rod','idler','ring','spacer','stub','post','_lug','shoulder_cage')):return steel
  if any(k in n for k in ('ankle_cross','shoulder','waist','front','forearm','foot_base')):return blue
  return graphite
 objs=[]
 for row in allrows:
  n=row['name']
  if foot and row['module'] not in ('left_foot_link','left_ankle_link'):continue
  triangles=np.fromfile(D/'ara'/(n+'.stl'),dtype='3f4,(3,3)f4,u2',offset=84)['f1'].reshape(-1,3)
  if len(triangles)==0:continue
  v,ix=np.unique(np.round(triangles,4),axis=0,return_inverse=True)
  f=ix.reshape(-1,3)
  if row['volume_mm3']<0:f=f[:,::-1]
  v=v.astype(float)
  if foot:
   v-=np.array([30.,100.,45.])
   if 'sole' in n:v[:,2]-=42
   elif 'base' in n:v[:,2]-=14
   elif 'ankle_cross' in n:v[:,2]+=19
  else:v[:,2]-=715
  v/=100 if foot else 500
  mesh=bpy.data.meshes.new(n)
  mesh.from_pydata(v.tolist(),[],f.tolist());mesh.validate();mesh.update()
  mesh.set_sharp_from_angle(angle=.52);mesh.polygons.foreach_set('use_smooth',np.ones(len(mesh.polygons),dtype=np.bool_))
  ob=bpy.data.objects.new(n,mesh);s.collection.objects.link(ob)
  ob.data.materials.append(material(n));objs.append(ob)
 def orient(ob,xyz):
  ob.location=xyz;ob.rotation_euler=(-Vector(xyz)).to_track_quat('-Z','Y').to_euler()
 cam=bpy.data.cameras.new('Orthographic');ob=bpy.data.objects.new('Camera',cam)
 s.collection.objects.link(ob);s.camera=ob;cam.type='ORTHO'
 orient(ob,(4,-7,4.5) if foot else (7,-3.5,1.65))
 cam.ortho_scale=3.45 if foot else 3.21
 def light(name,xyz,color,power,size):
  lamp=bpy.data.lights.new(name,'AREA');lamp.energy=power;lamp.color=color;lamp.shape='DISK';lamp.size=size
  ob=bpy.data.objects.new(name,lamp);s.collection.objects.link(ob);orient(ob,xyz)
 light('Key',(3,-3,5),(1,.92,.82),460,4)
 light('Fill',(2,4,2),(.6,.78,1),285,3)
 light('Edge',(-3,1,4),(.72,.87,1),670,3)
 light('Rim',(-1,-4,2),(.23,.65,.96),320,2.3)
 light('Low',(1.5,-1,-2.5),(.70,.87,1),135,2.4)
 s.render.filepath=str(D/(('ara/prova-' if preview else '')+('Ayak-Modulu' if foot else 'Marvin-Max')+'.png'))
 bpy.ops.render.render(write_still=True)
