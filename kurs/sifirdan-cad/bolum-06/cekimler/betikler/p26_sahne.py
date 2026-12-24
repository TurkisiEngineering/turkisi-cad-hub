"""P26 igne valf filmi. 144 kare, 24 kare/sn. 1 Blender birimi = 1 cm.
Kullanim: blender -b --factory-startup -P p26_sahne.py -- p26.glb cikti_klasoru sahne.blend [kare,kare] genislik ornek"""
import bpy, sys, math, bmesh
import numpy as np
from mathutils import Matrix, Vector, Quaternion
glb, out, blend, frames, width, spp = (sys.argv[sys.argv.index('--')+1:]+['']*6)[:6]
width, spp = int(width or 640), int(spp or 48)
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=glb)
S = bpy.context.scene
P = {o.name: o for o in S.objects if o.type == 'MESH'}
assert set(P) == {'Valve body','Bonnet sleeve','Panel nut','Gland nut','Stem','Knob','Set screw'}, P.keys()
# Kaynak: Y ekseni yukari, metre. Sahne: Z yukari, cm.
UP = Matrix.Scale(100, 4) @ Matrix.Rotation(math.pi/2, 4, 'X')
for o in P.values():
    m = o.matrix_world.copy(); o.parent = None; o.data.transform(UP @ m); o.matrix_world = Matrix()
for o in [o for o in S.objects if o.type == 'EMPTY']: bpy.data.objects.remove(o)
# SolidCraft govdenin kure yuzeyini aga cevirmiyor. Kaynak (valve_body.part.txt): R13,34262, merkez y=-14,859, alti duz.
def kure_tamamla(o):
    k = bmesh.new(); bmesh.ops.create_uvsphere(k, u_segments=360, v_segments=180, radius=1.334262)
    for n, d in (((1,0,0),.94361),((-1,0,0),.94361),((0,1,0),.94361),((0,-1,0),.94361),((0,0,1),.9525),((0,0,-1),.9525)):
        bmesh.ops.bisect_plane(k, geom=k.verts[:]+k.edges[:]+k.faces[:], dist=1e-7, plane_co=Vector(n)*d, plane_no=n, clear_outer=True)
    for f in k.faces: f.smooth = True
    me = bpy.data.meshes.new('kure'); k.to_mesh(me); k.free()
    me.normals_split_custom_set_from_vertices([v.co.normalized() for v in me.vertices]); me.transform(Matrix.Translation((-.08128, 0, -1.4859)))
    e = bpy.data.objects.new('kure', me); S.collection.objects.link(e)
    with bpy.context.temp_override(active_object=o, selected_editable_objects=[o, e], object=o, selected_objects=[o, e]): bpy.ops.object.join()
kure_tamamla(P['Valve body'])
S.unit_settings.system = 'METRIC'; S.unit_settings.scale_length = .01
# Mil ekseni kaynaktan: silindir cidarina cember oturt
v = np.array([p.co for p in P['Stem'].data.vertices]); w = v[(v[:,2] > 0) & (v[:,2] < 2.7)]
if len(w) < 6: w = v
A = np.c_[2*w[:,0], 2*w[:,1], np.ones(len(w))]; c = np.linalg.lstsq(A, (w[:,:2]**2).sum(1), rcond=None)[0]
AX, AY = float(c[0]), float(c[1]); R = math.sqrt(c[2]+AX*AX+AY*AY)
print('EKSEN mm x=%.4f y=%.4f cap=%.4f' % (AX*10, AY*10, R*20))
assert abs(AX*10+.8128) < .01 and abs(AY) < .001
hedef = {'Valve body':12405.43,'Bonnet sleeve':397.94,'Gland nut':822.55,'Stem':1029.39,'Knob':9089.03,'Panel nut':259.71,'Set screw':45.60}
for n, o in P.items():
    b = bmesh.new(); b.from_mesh(o.data); bmesh.ops.remove_doubles(b, verts=b.verts, dist=1e-5)
    print('HACIM', n, round(b.calc_volume(signed=True)*1000, 2), 'hedef', hedef[n], 'acik kenar', sum(len(e.link_faces) != 2 for e in b.edges)); b.free()

# ---------- malzeme ----------
def node(t, kind, **k):
    n = t.nodes.new(kind)
    for a, b in k.items(): setattr(n, a, b)
    return n
def metal(name, color, rough, lathe, coat=0):
    m = bpy.data.materials.new(name); t = m.node_tree; b = t.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*color, 1); b.inputs['Metallic'].default_value = 1; b.inputs['Roughness'].default_value = rough
    if lathe:   # torna izi: gurultu yalniz yaricap ve eksen boyunca degisir, aci boyunca sabit
        g = node(t, 'ShaderNodeNewGeometry'); tc = node(t, 'ShaderNodeTexCoord'); s = node(t, 'ShaderNodeSeparateXYZ'); t.links.new(tc.outputs['Object'], s.inputs[0])
        dx = node(t, 'ShaderNodeMath', operation='SUBTRACT'); t.links.new(s.outputs[0], dx.inputs[0]); dx.inputs[1].default_value = AX
        c2 = node(t, 'ShaderNodeCombineXYZ'); t.links.new(dx.outputs[0], c2.inputs[0]); t.links.new(s.outputs[1], c2.inputs[1])
        ln = node(t, 'ShaderNodeVectorMath', operation='LENGTH'); t.links.new(c2.outputs[0], ln.inputs[0])
        c3 = node(t, 'ShaderNodeCombineXYZ'); t.links.new(ln.outputs['Value'], c3.inputs[0]); t.links.new(s.outputs[2], c3.inputs[1])
        nz = node(t, 'ShaderNodeTexNoise', noise_dimensions='2D'); nz.inputs['Scale'].default_value = 70; nz.inputs['Detail'].default_value = 3; t.links.new(c3.outputs[0], nz.inputs['Vector'])
        bp = node(t, 'ShaderNodeBump'); bp.inputs['Strength'].default_value = lathe; bp.inputs['Distance'].default_value = .004
        t.links.new(nz.outputs[0], bp.inputs['Height']); t.links.new(bp.outputs[0], b.inputs['Normal'])
        mr = node(t, 'ShaderNodeMapRange'); mr.inputs['To Min'].default_value = rough*.75; mr.inputs['To Max'].default_value = rough*1.35
        t.links.new(nz.outputs[0], mr.inputs['Value']); t.links.new(mr.outputs[0], b.inputs['Roughness'])
    return m
brass = metal('Pirinc', (.85,.56,.225), .22, .16); brass2 = metal('Pirinc acik', (.89,.62,.29), .18, .22)
steel = metal('Paslanmaz', (.74,.78,.82), .18, .22); dark = metal('Set vidasi celik', (.38,.41,.45), .24, .12)
abs_ = bpy.data.materials.new('Mat ABS'); t = abs_.node_tree; b = t.nodes['Principled BSDF']
b.inputs['Base Color'].default_value = (.018,.021,.025,1); b.inputs['Roughness'].default_value = .46; b.inputs['Specular IOR Level'].default_value = .55
nz = node(t, 'ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 90; tc = node(t, 'ShaderNodeTexCoord'); t.links.new(tc.outputs['Object'], nz.inputs['Vector'])
bp = node(t, 'ShaderNodeBump'); bp.inputs['Strength'].default_value = .12; bp.inputs['Distance'].default_value = .003; t.links.new(nz.outputs[0], bp.inputs['Height']); t.links.new(bp.outputs[0], b.inputs['Normal'])
for n, m in {'Valve body':brass,'Bonnet sleeve':brass2,'Panel nut':brass,'Gland nut':brass2,'Stem':steel,'Knob':abs_,'Set screw':dark}.items():
    P[n].data.materials.clear(); P[n].data.materials.append(m)

# ---------- hareket ----------
cl = lambda u: min(1, max(0, u))
def ac(f, a, d): u = cl((f-a)/d); return u*u*u*(u*(6*u-15)+10)
def kapa(f, a, d): u = cl((f-a)/d); return (1-u)**4                 # hizli baslar, son milimetreler yavas
# parca: (eksenel ofset cm, acilis basla/sure, kapanis basla/sure, donus derecesi)
T = {'Bonnet sleeve':(1.25,43,19,72,18,-60),'Panel nut':(2.35,40,20,76,18,100),'Gland nut':(3.75,37,21,80,18,-90),'Stem':(6.45,33,23,85,18,0),'Knob':(8.0,30,24,90,20,0)}
YAN = 2.8
def durum(f):
    d = {}
    for n, (h, a, da, k, dk, don) in T.items():
        q = ac(f, a, da) if f < 72 else kapa(f, k, dk)
        d[n] = (h*q, don*q, 0)
    r = YAN*(ac(f, 24, 14) if f < 72 else kapa(f, 107, 13))
    d['Set screw'] = (d['Knob'][0], 0, r); d['Valve body'] = (0, 0, 0)
    return d
def tur(f): return math.radians(72)*ac(f, 121, 21)
PIV = Matrix.Translation((AX, AY, 0))
sira = ['Bonnet sleeve','Panel nut','Gland nut','Stem','Knob']
for f in range(1, 145):
    d = durum(f); h = [d[n][0] for n in sira]
    assert all(b >= a-1e-6 for a, b in zip(h, h[1:])), f          # parcalar birbirini gecmesin
    for n, o in P.items():
        z, a, r = d[n]; ang = math.radians(a) + (tur(f) if n in ('Knob','Stem','Set screw') else 0)
        M = Matrix.Translation((0, 0, z)) @ PIV @ Matrix.Rotation(ang, 4, 'Z') @ PIV.inverted() @ Matrix.Translation((0, r, 0))
        o.rotation_mode = 'XYZ'; o.location = M.to_translation(); o.rotation_euler = (0, 0, ang)
        o.keyframe_insert('location', frame=f); o.keyframe_insert('rotation_euler', frame=f)
# baslangic ve bitis kaynak konumunda
assert max(abs(x) for n in T for x in durum(1)[n]) < 1e-9 and max(abs(x) for n in durum(121) for x in durum(121)[n]) < 1e-3

# ---------- kamera ----------
vid = Vector((AX, .939, 2.413))
#  kare: hedef, uzaklik, azimut, yukseklik, yuvarlanma, diyafram
K = [(1,(vid.x,vid.y,vid.z),.78,86,2,0,9),(12,(vid.x,vid.y,vid.z),.92,88,1,4,9),(24,(AX,.6,2.45),11,84,0,16,5),(34,(AX,.3,2.5),34,82,6,36,8),(46,(AX,.35,3.9),54,79,12,58,14),
     (60,(AX,.4,4.1),56,76,17,68,16),(74,(AX,.4,4.1),54,70,18,70,16),(88,(AX,.2,3.7),55,66,14,56,16),(100,(AX,.2,1.6),51,62,8,24,14),(110,(AX,.2,.5),46,59,5,6,14),(120,(AX,.2,.2),44,56,6,0,14),(144,(AX+.35,0,.05),46.5,40,22,0,16)]
kx = np.array([k[0] for k in K], float); ky = np.array([[*k[1], math.log(k[2]), *k[3:7]] for k in K], float)
def egri(f):   # monoton kubik: hedefi asmaz
    h = np.diff(kx)[:,None]; s = np.diff(ky, axis=0)/h; m = np.zeros_like(ky)
    a, b = s[:-1], s[1:]; ok = a*b > 0; w1 = 2*h[1:]+h[:-1]; w2 = h[1:]+2*h[:-1]
    m[1:-1] = np.where(ok, (w1+w2)/(w1/np.where(ok,a,1)+w2/np.where(ok,b,1)), 0); m[0] = s[0]*.5
    i = min(len(kx)-2, max(0, int(np.searchsorted(kx, f, 'right'))-1)); H = h[i,0]; u = (f-kx[i])/H
    return (2*u**3-3*u*u+1)*ky[i]+(u**3-2*u*u+u)*H*m[i]+(3*u*u-2*u**3)*ky[i+1]+(u**3-u*u)*H*m[i+1]
cd = bpy.data.cameras.new('Kamera'); cam = bpy.data.objects.new('Kamera', cd); S.collection.objects.link(cam); S.camera = cam
cd.lens = 100; cd.sensor_width = 36; cd.clip_start = .02; cd.clip_end = 1000; cd.dof.use_dof = True; cam.rotation_mode = 'QUATERNION'; onceki = None
# otomatik kadraj: 40. kareden sonra tum parcalar kadraja sigar, gecis 28-46
def taban(f):
    e = egri(f); az, el = math.radians(e[4]), math.radians(e[5]); yon = Vector((math.cos(el)*math.cos(az), math.cos(el)*math.sin(az), math.sin(el)))
    return e, yon, yon.to_track_quat('Z', 'Y') @ Quaternion((0,0,1), math.radians(e[6]))
N = {n: (lambda a: np.c_[a, np.ones(len(a))])(np.array([v.co for v in o.data.vertices])[::7]) for n, o in P.items()}
def nokta(f):
    S.frame_set(f); return np.vstack([N[n] @ np.array(o.matrix_basis).T for n, o in P.items()])[:, :3]
TX, TY = 18/100, 18*9/16/100
def sigdir(f, oran):
    e, yon, q = taban(f); B = np.array(q.to_matrix()); X = nokta(f); c, D = np.array(e[:3]), 45.
    for _ in range(30):
        k = (X-c) @ B; w = D-k[:,2]; a, b = k[:,0]/(w*TX), k[:,1]/(w*TY)
        c = c + B[:,0]*(a.max()+a.min())/2*D*TX + B[:,1]*(b.max()+b.min())/2*D*TY; D *= max((a.max()-a.min())/2, (b.max()-b.min())/2)/oran
    return np.r_[c, math.log(D)]
kare = np.arange(26, 145); Q = np.array([sigdir(f, .80 if f < 100 else .82) for f in kare])
g = np.exp(-.5*(np.arange(-9,10)/3.5)**2); g /= g.sum(); Z = np.pad(Q, ((9,9),(0,0)), 'edge'); Q = np.array([np.convolve(Z[:,i], g, 'valid') for i in range(4)]).T
def yol(f):
    e = egri(f).copy()
    if f >= 26: k = ac(f, 26, 20); e[:4] = e[:4]*(1-k)+Q[f-26]*k
    return e
for f in range(1, 145):
    x, y, z, ld, az, el, ro, fs = yol(f); D = math.exp(ld); az, el = math.radians(az), math.radians(el)
    yon = Vector((math.cos(el)*math.cos(az), math.cos(el)*math.sin(az), math.sin(el)))
    q = yon.to_track_quat('Z', 'Y') @ Quaternion((0,0,1), math.radians(ro))
    if onceki and q.dot(onceki) < 0: q.negate()
    onceki = q.copy(); cam.location = Vector((x,y,z))+yon*D; cam.rotation_quaternion = q
    cd.dof.focus_distance = max(.1, D-(.05 if f < 14 else .8*cl((f-14)/20))); cd.dof.aperture_fstop = fs*(1 if f < 24 else 1)
    cam.keyframe_insert('location', frame=f); cam.keyframe_insert('rotation_quaternion', frame=f)
    cd.dof.keyframe_insert('focus_distance', frame=f); cd.dof.keyframe_insert('aperture_fstop', frame=f)

# kadraj denetimi: 40. kareden sonra hicbir parca disari tasmasin
from bpy_extras.object_utils import world_to_camera_view
S.render.resolution_x, S.render.resolution_y = 1920, 1080; pay = {}
for f in range(40, 145):
    S.frame_set(f); q = [world_to_camera_view(S, cam, Vector(k)) for k in nokta(f)[::12]]
    pay[f] = min(min(a.x, 1-a.x, a.y, 1-a.y) for a in q)
print('KADRAJ en dar pay', min((round(v,3), f) for f, v in pay.items()), 'tasan', [f for f, v in pay.items() if v < 0])
# ---------- isik ----------
def alan(ad, yer, hedef, sx, sy, W, renk, bak=True):
    l = bpy.data.lights.new(ad, 'AREA'); l.shape = 'RECTANGLE'; l.size, l.size_y, l.energy, l.color = sx, sy, W, renk
    o = bpy.data.objects.new(ad, l); S.collection.objects.link(o); o.location = yer
    o.rotation_euler = (Vector(hedef)-Vector(yer)).to_track_quat('-Z', 'Y').to_euler(); o.visible_camera = False; return o
O = (AX, 0, 3)
isiklar = [alan('Ana sicak', (26,20,22), O, 14, 30, 8200, (1,.90,.76)), alan('Serit soguk', (-22,16,8), O, 7, 36, 6500, (.62,.84,1)),
           alan('Tepe', (0,2,34), O, 26, 16, 5600, (1,.95,.88)), alan('Arka kenar', (-14,-26,14), O, 6, 30, 5200, (.45,.78,1)), alan('Lob seridi', (15,17,19), (AX,0,3.4), 1.0, 13, 2600, (1,.97,.92)), alan('Alt dolgu', (8,18,-22), O, 26, 14, 2200, (1,.7,.45))]
for o in isiklar:   # ilk saniye karanlik
    E = o.data.energy
    for f, k in ((1,0),(9,.02),(24,1)): o.data.energy = E*k; o.data.keyframe_insert('energy', frame=f)
ser = alan('Ince serit', (0,3.4,2.4), vid, .10, 3.2, 1, (1,.9,.74))
for f in range(1, 40):
    u = f/22; ser.location = (AX-3.2+6.0*u, 3.3, 2.413+.5); ser.rotation_euler = (vid-ser.location).to_track_quat('-Z','Y').to_euler(); ser.data.energy = 17*ac(f,1,7)*(1-ac(f,22,12))
    for p in ('location','rotation_euler'): ser.keyframe_insert(p, frame=f)
    ser.data.keyframe_insert('energy', frame=f)
W = bpy.data.worlds.new('Fon'); S.world = W; t = W.node_tree; t.nodes.clear()
wo = node(t,'ShaderNodeOutputWorld'); mx = node(t,'ShaderNodeMixShader'); lp = node(t,'ShaderNodeLightPath'); b1 = node(t,'ShaderNodeBackground'); b2 = node(t,'ShaderNodeBackground')
b1.inputs[0].default_value = (.10,.145,.17,1); b1.inputs[1].default_value = 1
tc = node(t,'ShaderNodeTexCoord'); mp = node(t,'ShaderNodeVectorMath', operation='DISTANCE'); mp.inputs[1].default_value = (.5,.55,0); cr = node(t,'ShaderNodeValToRGB')
cr.color_ramp.elements[0].color = (.012,.050,.058,1); cr.color_ramp.elements[1].color = (.0012,.0045,.006,1); cr.color_ramp.elements[1].position = .68; cr.color_ramp.interpolation = 'EASE'
sz = node(t,'ShaderNodeSeparateXYZ'); co = node(t,'ShaderNodeCombineXYZ'); t.links.new(tc.outputs['Window'], sz.inputs[0]); t.links.new(sz.outputs[0], co.inputs[0]); t.links.new(sz.outputs[1], co.inputs[1])
t.links.new(co.outputs[0], mp.inputs[0]); t.links.new(mp.outputs['Value'], cr.inputs[0]); t.links.new(cr.outputs[0], b2.inputs[0])
t.links.new(lp.outputs['Is Camera Ray'], mx.inputs[0]); t.links.new(b1.outputs[0], mx.inputs[1]); t.links.new(b2.outputs[0], mx.inputs[2]); t.links.new(mx.outputs[0], wo.inputs[0])
for f, k in ((1,0),(9,.03),(26,1)): b2.inputs[1].default_value = k; b2.inputs[1].keyframe_insert('default_value', frame=f); b1.inputs[1].default_value = 1*k; b1.inputs[1].keyframe_insert('default_value', frame=f)

# ---------- render ----------
S.render.engine = 'CYCLES'; pr = bpy.context.preferences.addons['cycles'].preferences; pr.compute_device_type = 'OPTIX'; pr.get_devices()
for d in pr.devices: d.use = d.type == 'OPTIX'
S.cycles.device = 'GPU'; S.cycles.samples = spp; S.cycles.use_denoising = True; S.cycles.denoiser = 'OPTIX'; S.cycles.adaptive_threshold = .015; S.cycles.max_bounces = 8; S.cycles.sample_clamp_indirect = 8
S.render.use_motion_blur = True; S.render.motion_blur_shutter = .4; S.render.use_persistent_data = True
S.view_settings.view_transform = 'AgX'; S.view_settings.look = 'AgX - Medium High Contrast'
S.frame_start, S.frame_end, S.render.fps = 1, 144, 24; S.render.resolution_x, S.render.resolution_y = 1920, 1080; S.render.resolution_percentage = round(width/19.2)
S.render.image_settings.file_format = 'PNG'; S.frame_set(66)
if blend: bpy.ops.wm.save_as_mainfile(filepath=blend, compress=True)
import time, os
if os.environ.get('AFIS'):     # hareketsiz, net iki kare
    S.render.use_motion_blur = False; S.render.resolution_percentage = 133; S.cycles.samples = 384
    for f, ad in ((68,'p26_patlatilmis'),(144,'p26_montaj')): S.frame_set(f); S.render.filepath = f'{out}/../{ad}.png'; bpy.ops.render.render(write_still=True)
    S.render.use_motion_blur = True; S.render.resolution_percentage = round(width/19.2); S.cycles.samples = spp
for f in ([int(x) for x in frames.split(',')] if frames else range(1, 145)):
    t0 = time.time(); S.frame_set(f); S.render.filepath = f'{out}/{f:04d}.png'; bpy.ops.render.render(write_still=True); print('KARE', f, round(time.time()-t0, 1), 's', flush=True)
