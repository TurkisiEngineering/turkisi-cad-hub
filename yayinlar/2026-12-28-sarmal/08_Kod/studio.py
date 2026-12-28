"""Run from Blender --background --factory-startup --threads 4 --python studio.py -- open close
SARMAL B textile study. mm input, m scene. Render geometry includes an indicative sleeve.
"""
from pathlib import Path
import math, json, bpy, sys, bmesh
from math import sin, cos, pi, exp
from mathutils import Vector, Matrix
root=Path(__file__).resolve().parents[1]
out=root/'06_Studio'
mesh=root/'08_Kod'/'mesh'
args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else ['open','close']
preview='draft' in args
s=bpy.context.scene
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete()
s.render.engine='CYCLES'
s.cycles.device='CPU'
s.cycles.samples=3 if preview else 6
s.cycles.use_denoising=True
s.cycles.max_bounces=3
s.cycles.diffuse_bounces=2
s.cycles.glossy_bounces=2
s.render.threads_mode='FIXED'
s.render.threads=3
s.render.resolution_x=1600
s.render.resolution_y=1100
s.render.resolution_percentage=44 if preview else 100
s.render.image_settings.file_format='PNG'
s.render.image_settings.color_mode='RGB'
s.render.film_transparent=False
s.view_settings.view_transform='AgX'
s.view_settings.look='AgX - Medium High Contrast'
s.view_settings.exposure=0.0
s.world.use_nodes=True
s.world.node_tree.nodes['Background'].inputs[0].default_value=(.49,.56,.65,1)
s.world.node_tree.nodes['Background'].inputs[1].default_value=.32
bpy.context.preferences.filepaths.save_version=0
def v(x):return Vector(x)*.001
def color(hex):
    return tuple((int(hex[i:i+2],16)/255.)**2.2 for i in (0,2,4))+(1.,)
def mat(name,col,rough=.5,metal=0.,fabric=False):
    m=bpy.data.materials.new(name)
    m.use_nodes=True
    m.diffuse_color=color(col)
    tree=m.node_tree
    nd=tree.nodes
    p=nd['Principled BSDF']
    p.inputs['Base Color'].default_value=m.diffuse_color
    p.inputs['Roughness'].default_value=rough
    p.inputs['Metallic'].default_value=metal
    if fabric:
        p.inputs['Sheen Weight'].default_value=.33
        nm=nd.new('ShaderNodeTexNoise')
        tc=nd.new('ShaderNodeTexCoord')
        nm.inputs['Scale'].default_value=650
        nm.inputs['Detail'].default_value=2.
        bu=nd.new('ShaderNodeBump')
        bu.inputs['Distance'].default_value=.00038
        bu.inputs['Strength'].default_value=.72
        tree.links.new(tc.outputs['Object'],nm.inputs['Vector'])
        tree.links.new(nm.outputs['Fac'],bu.inputs['Height'])
        tree.links.new(bu.outputs[0],p.inputs['Normal'])
        ramp=nd.new('ShaderNodeValToRGB')
        for a,t in zip(ramp.color_ramp.elements,[.68,1.14]):
            a.color=tuple(i*t for i in m.diffuse_color[:3])+(1.,)
        tree.links.new(nm.outputs['Fac'],ramp.inputs[0])
        tree.links.new(ramp.outputs[0],p.inputs['Base Color'])
    return m
petrol=mat('Petrol green shell','195454',.35,.13)
ink=mat('Ink','153538',.37,.06)
ceramic=mat('Ceramic','F7EBD5',.32)
cloth=mat('Wool jersey','F4E1C2',.8,0,True)
seam=mat('Jersey welt','D6B78F',.8,0,True)
pad=mat('Sand knit pad','DDC39F',.8,0,True)
brass=mat('Satin copper','DA955C',.29,.63)
terra=mat('Terracotta velour','D05B37',.8,0,True)
red=mat('Vermilion','D74629',.4)
floor=mat('Seamless clay','CEC3B4',.85)
def finish(o,n,m,b=0.0,smooth=False):
    o.name=n
    o.data.materials.append(m)
    if o.type=='MESH':
        if smooth:
            for p in o.data.polygons:p.use_smooth=True
        if b>0:
            bevel=o.modifiers.new('Soft edges','BEVEL')
            bevel.width=b*.001
            bevel.segments=4
            bevel.use_clamp_overlap=True
            bevel.harden_normals=True
            o.modifiers.new('Normals','WEIGHTED_NORMAL')
    return o
def box(n,x,d,m,b):
    bpy.ops.mesh.primitive_cube_add(size=1,location=v(x))
    o=bpy.context.object
    o.dimensions=v(d)
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    return finish(o,n,m,b)
def cyl(n,x,r,h,m,b=0):
    bpy.ops.mesh.primitive_cylinder_add(vertices=88,radius=r*.001,depth=h*.001,location=v(x))
    return finish(bpy.context.object,n,m,b)
def readstl(n,m,b):
    bpy.ops.wm.stl_import(filepath=str(mesh/(n+'.stl')),global_scale=.001)
    obj=bpy.context.object
    bm=bmesh.new()
    bm.from_mesh(obj.data)
    for f in bm.faces:f.smooth=True
    for e in bm.edges:
        if e.is_manifold and e.calc_face_angle()>0.45:e.smooth=False
    bm.to_mesh(obj.data);bm.free()
    return finish(obj,n,m,b)
def text(n,x,y,z,size,m,face=False):
    bpy.ops.object.text_add(location=v((x,y,z)), rotation=(pi/2,0,pi) if face else (0,0,pi))
    t=bpy.context.object
    t.data.body=n
    t.data.align_x='CENTER';t.data.align_y='CENTER'
    t.data.size=size*.001;t.data.space_character=1.22
    t.data.extrude=.00025;t.data.bevel_depth=.000085
    return finish(t,n,m)
def tube(n,pts,w,m):
    d=bpy.data.curves.new(n,'CURVE');d.dimensions='3D'
    ps=d.splines.new('POLY');ps.points.add(len(pts)-1)
    for p,x in zip(ps.points,pts):p.co=(*v(x),1.)
    d.bevel_depth=w*.001;d.bevel_resolution=3;d.use_fill_caps=True
    ob=bpy.data.objects.new(n,d);s.collection.objects.link(ob)
    return finish(ob,n,m)
def housing():
    catalog=root/'09_Kontrol/parts.json'
    if catalog.exists() or (mesh/'F11_light.stl').exists():
        codes={'F03':(petrol,2),'F04':(ceramic,2.8),'F05':(ink,2.8),'F06':(ink,1),'F07':(pad,0),'F08':(red,0),'F09':(ink,1.7),'F10':(red,2),'F11':(brass,.8)}
        shells=json.loads(catalog.read_text()) if catalog.exists() else [{'name':f.stem} for f in mesh.glob('F*.stl')]
        for item in shells:
            n=item['name']
            if n[:3] in codes:readstl(n,*codes[n[:3]])
    else:
        print('Preview shell from dimensions',flush=True)
        box('F03',(0,-104.5,-62),(680,221,288),petrol,24)
        box('F04',(0,-104.5,86),(680,221,8),ceramic,3)
        box('F05',(0,-104.5,-210),(680,221,8),ink,3)
        box('F07',(0,20.5,-42),(394,29,228),pad,14)
        box('F11',(0,-64,91),(115,7,2),brass,1)
        for k in [-1,1]:
            for y in [-171,-42]:cyl('F06',(266*k,y,-219),20,10,ink,1)
            cyl('F09',(268*k,-70,93),25,6,ink,1.6)
            cyl('F10',(268*k,-70,98.5),17,5,red,1.5)
            box('F08',(275*k,13,-82),(44,14,40),red,6)
    text('SARMAL',0,35.1,-58,24,ink,True)
    text('SARMAL',0,-118,90.1,27,ink)
    for k in [-1,1]:
        tube('Embroidered arc',[(k*(21+17*cos(i/30*4.5+.92)),35.2,2+17*sin(i/30*4.5+.92)) for i in range(31)],2.7,petrol)
        tube('Release chevron',[(275*k-8,20.1,-80),(275*k,20.1,-88),(275*k+8,20.1,-80)],1.5,ceramic)
    tube('Twin arc center',[(0,35.2,-6),(0,35.2,10)],2.8,brass)
    for k in [-1,1]:
        cyl('Status dot',(k*68,-64,90.5),2.1,1,ink)
        tube('Seat seam',[(k*180,34.5,i) for i in range(-128,51,2)],.8,seam)
housing()
bpy.ops.mesh.primitive_plane_add(size=200,location=(0,0,-.2241))
finish(bpy.context.object,'Clay cyclorama',floor)
case=next(c for c in json.loads((root/'04_Analiz/poses.json').read_text())['cases'] if (c['w'],c['d'],c['dx'])==(330,300,40))
def arm(pts,label):
    # Smooth 13 stations by a cubic Hermite interpolation, equal station parameter.
    p=[Vector(q) for q in pts]
    t=[Vector((0,36))]+[(p[i+1]-p[i-1])*.5 for i in range(1,12)]+[p[12]-p[11]]
    def at(d):
        k=max(0,min(int(d/36),11));u=d/36-k
        v0=p[k];v1=p[k+1];v2=t[k];v3=t[k+1]
        pos=v0*(1-3*u*u+2*u**3)+v1*(3*u*u-2*u**3)+v2*(u-2*u*u+u**3)+v3*(-u*u+u**3)
        dr=v0*(-6*u+6*u*u)+v1*(6*u-6*u*u)+v2*(1-4*u+3*u*u)+v3*(-2*u+3*u*u)
        return pos,dr.normalized()
    verts=[];faces=[];indices=[]
    n=72
    def station(d,r,idx):
        pos,tan=at(min(d,432))
        if d>432:pos+=tan*(d-432)
        base=len(verts)
        for j in range(n):
            a=2*pi*j/n
            verts.append(v((pos.x+r*cos(a)*tan.y,pos.y-r*cos(a)*tan.x,r*sin(a))))
        if base:
            for j in range(n):
                i=base+j;ii=base+(j+1)%n
                faces.append((i-n,i,ii,ii-n));indices.append(idx)
    station(-4,45,0);station(-3,50,4);station(3,51,4);station(5,51,5);station(9,50,4);station(11,47,4)
    for d in range(12,432):
        a=(d+9)%18-9
        b=(d+18)%36-18
        rr=48-2.2*exp(-(a/2.7)**2)-1.6*exp(-(b/1.6)**2)
        if d<23 or d>411:idx=3
        elif 23<=d<27 or 407<=d<=411:idx=5
        else:idx=1 if abs(b)<1.1 else 0
        station(d,rr,idx)
    station(432,46,2);station(434,47.8,2)
    for j in range(26):
        a=(pi/2)*(j/25)
        station(439+41*sin(a),6.8+41*cos(a),2)
    station(480,.05,2)
    d=bpy.data.meshes.new(label);d.from_pydata(verts,[],faces);d.update()
    for m in (cloth,seam,terra,petrol,ink,brass):d.materials.append(m)
    for f,idx in zip(d.polygons,indices):f.material_index=idx;f.use_smooth=True
    ob=bpy.data.objects.new(label,d);s.collection.objects.link(ob)
    return ob
def point(o,q):o.rotation_euler=(v(q)-o.location).to_track_quat('-Z','Y').to_euler()
def light(n,x,t,e,size,col):
    data=bpy.data.lights.new(n,'AREA');data.energy=e;data.shape='DISK';data.size=size;data.color=col
    ob=bpy.data.objects.new(n,data);s.collection.objects.link(ob)
    ob.location=v(x);point(ob,t)
light('Softbox A',(740,400,950),(0,0,0),27,.74,(1,.89,.76))
light('Fill',(-850,610,500),(0,0,-40),11,.80,(.80,.88,1))
light('Rim',(-250,-840,750),(0,0,0),33,.60,(1,.91,.79))
bpy.ops.object.camera_add()
cam=bpy.context.object;s.camera=cam
cam.data.clip_start=.001;cam.data.clip_end=500
cam.data.lens=57
for state in ['open','close']:
    if state not in args:continue
    fr=case['frames'][0 if state=='open' else -1]
    arms=[arm(fr[k],k+' textile envelope') for k in ('L','R')]
    if state=='open':
        cam.location=v((830,1450,855));point(cam,(-19,141,-47))
    else:
        cam.location=v((-590,1210,1280));point(cam,(11,79,-25))
    stem='Studio_'+state+('_preview' if preview else '')
    s.render.filepath=str(out/(stem+'.png'))
    if not preview:bpy.ops.wm.save_as_mainfile(filepath=str(out/(stem+'.blend')))
    bpy.ops.render.render(write_still=True)
    for o in arms:bpy.data.objects.remove(o,do_unlink=True)
