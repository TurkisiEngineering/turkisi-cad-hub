import bpy as b, math, json, struct, sys, numpy as np
from pathlib import Path
from mathutils import Vector
P=Path(__file__).resolve().parents[1]; R=P/'09_Gorsel'; C=P/'03_CAD'; S=b.context.scene
b.ops.wm.read_factory_settings(use_empty=True)
S=b.context.scene; S.world=b.data.worlds.new("Mihenk")
def rgb(h):
 def lin(x):return ((x+.055)/1.055)**2.4 if x>.04 else x/12.92
 return tuple(lin(int(h[j:j+2],16)/255) for j in [1,3,5])+(1.,)
mats={}
def material(col,metal=.16,rough=.31):
 key=(col,metal,rough)
 if key in mats:return mats[key]
 m=b.data.materials.new(col);m.use_nodes=True;m.diffuse_color=rgb(col)
 p=m.node_tree.nodes.get('Principled BSDF')
 p.inputs['Base Color'].default_value=rgb(col);p.inputs['Metallic'].default_value=metal;p.inputs['Roughness'].default_value=rough
 mats[key]=m
 return m
def paint(o,c):
 m=.75 if c in ['#96A5AD','#D5DBDF','#BE874C'] else .14
 if c in ['#20323F','#101A22']:m=.36
 o.data.materials.append(material(c,m,.24 if m>.6 else .33))
def stl(n):
 path=C/'Mesh'/(n+'.stl')
 d=np.fromfile(str(path),dtype=np.dtype('3f4,(3,3)f4,u2'),offset=84)
 v=d['f1'].reshape(-1,3)*.001
 pts,ix=np.unique(v,axis=0,return_inverse=True);mesh=b.data.meshes.new(n)
 mesh.from_pydata(pts.tolist(),[],ix.reshape((-1,3)).tolist());mesh.update()
 mesh.set_sharp_from_angle(angle=math.radians(35))
 for p in mesh.polygons:p.use_smooth=True
 o=b.data.objects.new(n,mesh);S.collection.objects.link(o)
 return o
objs={}
for r in json.loads((C/'manifest.json').read_text(encoding='utf8')):
 n=r['id'];o=stl(n);paint(o,r['color'])
 objs[n]=(o,r['group'])
 if len(o.data.polygons)<3500:
  bevel=o.modifiers.new('Pah','BEVEL');bevel.width=.001;bevel.segments=3;bevel.limit_method='ANGLE';bevel.angle_limit=.61
  bevel.harden_normals=True
def label(n,word,x,y,z,mm,c,g='Enclosure',heavy=True):
 f=b.data.curves.new(n,'FONT');f.body=word;f.align_x='CENTER';f.align_y='CENTER';f.size=mm*.001;f.extrude=.0002
 f.font=b.data.fonts.load('C:/Windows/Fonts/'+('arialbd' if heavy else 'arial')+'.ttf',check_existing=True)
 o=b.data.objects.new(n,f);S.collection.objects.link(o);o.location=(x/1000,y/1000,z/1000);o.rotation_euler=(math.pi/2,0,0);paint(o,c);objs[n]=(o,g)
label('Brand','TÜRKİŞİ',-582,-210,40,81,'#20323F')
label('Brand2','E N G I N E E R I N G',-580,-210,-25,23,'#008E83')
label('Model','MİHENK  30',-252,-210,33,38,'#20323F')
label('Model2','TPV    /    28 D',-251,-210,-14,21,'#516373')
label('Caution','SICAK     /     HOT',753,-129,-47,15,'#233647','Shroud')
label('Dry','DRY   /   60',30,-209,1000,32,'#235063','Dryer')
label('Set','82 °C',-242,-84,854,17,'#F0FBFF','Dryer')
for j in range(3):
 label('zon'+str(j),'Z0'+str(j+1),281+j*250,-129,3,24,'#20323F','Shroud')
 label('hud'+str(j),str([175,180,190][j])+'°',-417+j*52,-295,341,15,'#ECF6F4','Control')
label('a','MIHENK     /     TPV30',-365,-295,288,9,'#57E8D9','Control')
label('b','01    /    CONTROL',-818,-297,-330,22,'#687E85')
label('c','02    /    SERVICE',125,-297,-330,22,'#687E85')
def point(o,t):o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
def light(name,xyz,size,y,w,c=(1,1,1)):
 l=b.data.lights.new(name,'AREA');l.shape='RECTANGLE';l.size=size;l.size_y=y;l.energy=w;l.color=c
 o=b.data.objects.new(name,l);S.collection.objects.link(o);o.location=xyz;point(o,(0,0,-.25))
light('North',(-1.6,-2,3.8),4,3,285,(.9,.95,1))
light('Edge',(1,2,2.5),4,.65,440,(.87,.98,1))
light('Strip',(3,-1,.8),1,3,155,(1,.94,.84))
light('Fill',(-2,-3,0),2,3,75)
b.ops.mesh.primitive_plane_add(size=160,location=(0,0,-1.001));floor=b.context.object;floor.data.materials.append(material('#C3CFD3',.08,.47))
cam=b.data.cameras.new('Studio');view=b.data.objects.new('Studio',cam);S.collection.objects.link(view);S.camera=view
def pose(pt,t,ortho):
 view.location=pt;point(view,t);cam.type='ORTHO';cam.ortho_scale=ortho
pose((3.1,-6.7,2.05),(-.035,0,.06),3.22)
S.world.use_nodes=True;bg=S.world.node_tree.nodes.get('Background');bg.inputs[0].default_value=(.70,.80,.92,1);bg.inputs[1].default_value=.48
S.render.resolution_x=1920;S.render.resolution_y=1600;S.render.resolution_percentage=100;S.render.image_settings.file_format='PNG'
S.render.engine='CYCLES';S.cycles.samples=8;S.cycles.use_denoising=True;S.cycles.max_bounces=4
S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast'
def render(n):
 S.render.filepath=str(R/n);b.ops.render.render(write_still=True)
def studio():
 b.ops.wm.save_as_mainfile(filepath=str(R/'MIHENK_30.blend'))
 render('10_Mihenk.png')
 pose((.95,-6.8,1.5),(-.02,0,.045),3.27)
 for n,(o,g) in objs.items():
  if g in ('Shroud','Enclosure') or n.startswith('K07'):o.hide_render=True
 render('11_Servis.png')
 for n,(o,g) in objs.items():
  o.hide_render=not (g in ('Air','Zone1','Zone2','Zone3','Barrel','Screw','Head','Die'))
 pose((2,5,2.5),(.51,.04,0),1.44)
 S.render.resolution_y=1100
 render('12_TekFan.png')
if '--anim' not in sys.argv:studio()
else:exec((R/'explode.py').read_text(encoding='utf8'))

