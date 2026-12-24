"""Dragonfly X4 filmi. 144 kare = 3 cevrim, 24 kare/sn. 1 Blender birimi = 1 cm (0,1 birim = 1 mm).
Kullanim: blender -b --factory-startup -P x4_sahne.py -- kaynak_klasor cikti_klasoru sahne.blend kareler genislik ornek"""
import bpy, sys, math, csv, os, time, bmesh
import numpy as np
from mathutils import Matrix, Vector, Quaternion
src, out, blend, frames, width, spp = (sys.argv[sys.argv.index('--')+1:]+['']*6)[:6]
width, spp = int(width or 640), int(spp or 48)
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=src+'/dragonfly_x4_montaj.glb')
S = bpy.context.scene; bpy.context.view_layer.update(); O = bpy.data.objects
S.unit_settings.system = 'METRIC'; S.unit_settings.scale_length = .01
MM = .1; K = Matrix.Scale(MM, 4); C = Matrix(((1,0,0,0),(0,0,-1,0),(0,1,0,0),(0,0,0,1)))   # glTF ice aktaricisinin yerel eksen donusumu
CT = C.transposed()
par = [o for o in O if o.type == 'MESH']; M0 = {o.name: Matrix.Scale(1000, 4) @ o.matrix_world.copy() for o in par}   # mm, dunya
for o in par: o.parent = None; o.matrix_world = Matrix.Scale(100, 4) @ o.matrix_world
bpy.data.objects.remove(O['Dragonfly_X4'])
poz = {n: (m.to_translation(), (m.to_3x3().normalized() @ C.to_3x3())) for n, m in M0.items()}   # mm konum, gercek donus

# ---------- CSV ----------
W = {'FL':(1,7,'on'),'FR':(-1,7,'on'),'HL':(1,-7,'arka'),'HR':(-1,-7,'arka')}
D = {w: [] for w in W}
for r in csv.DictReader(open(src+'/hareket_361_si.csv')): D[r['wing_id']].append(r)
RR = {w: [Matrix([[float(r[f'r{i}{j}']) for j in (1,2,3)] for i in (1,2,3)]) for r in v] for w, v in D.items()}
al = lambda w, k: np.array([float(r[k]) for r in D[w]])
FI = {w: al(w,'flapping_angle_rad') for w in W}; TH = {w: al(w,'pitch_angle_rad') for w in W}
KOK = {w: Vector([float(D[w][0][f'root_{a}_m'])*1000 for a in 'xyz']) for w in W}; UC = {w: np.c_[al(w,'tip_x_m'), al(w,'tip_y_m'), al(w,'tip_z_m')]*1000 for w in W}
BOY = {'on':44.17, 'arka':41.83}
assert all(len(v) == 361 for v in D.values())
def ornek(w, f):                   # kare -> faz (derece); 48 kare = bir cevrim
    p = (360*(f-1)/48) % 360; i = int(p); u = p-i; j = min(i+1, 360)
    R = RR[w][i].to_quaternion().slerp(RR[w][j].to_quaternion(), u).to_matrix()
    return R, FI[w][i]*(1-u)+FI[w][j]*u, TH[w][i]*(1-u)+TH[w][j]*u, Vector(UC[w][i]*(1-u)+UC[w][j]*u)
# kayitli pozun fazi: 0 varsayma, olc
e = [max(max(abs(RR[w][i][a][b]-poz['damar_'+w][1][a][b]) for a in range(3) for b in range(3)) for w in W) for i in range(361)]
F0 = int(np.argmin(e)); print('KAYITLI POZ fazi', F0, 'derece, en buyuk matris farki', round(e[F0], 6)); assert e[F0] < 2e-3
# cubuk mekanizmasi (linkage.js), mm
a_, L_, b_, horn, rY, rZ, Lp = 2.8, 3.4, 3.8, 1.6, 3.75, -1.6, 4.6
def flap(s, x, fi): A = Vector((x, s*(6-a_*math.cos(fi)), -a_*math.sin(fi))); z = A.z-math.sqrt(L_**2-(abs(A.y)-b_)**2); return A, Vector((x, s*b_, z))
def pitch(s, x, fi, th):
    P = Vector((x+horn*math.sin(th), s*(6+horn*math.cos(th)*math.sin(fi)), -horn*math.cos(th)*math.cos(fi))); d = 1 if x > 0 else -1
    return P, Vector((P.x-d*math.sqrt(Lp**2-(abs(P.y)-rY)**2-(P.z-rZ)**2), s*rY, rZ))
son = {}
def yaz(o, t, R, f):
    q = (R @ C.to_3x3().transposed()).to_quaternion()
    if o.name in son and son[o.name].dot(q) < 0: q.negate()
    son[o.name] = q.copy(); o.rotation_mode = 'QUATERNION'; o.location = t*MM; o.rotation_quaternion = q; o.scale = (MM,)*3
    o.keyframe_insert('location', frame=f); o.keyframe_insert('rotation_quaternion', frame=f)
grup = {w: [o for o in par if o.name.split('.')[0] in [f'{k}_{w}' for k in ('zar','damar','hucre','kiris','stigma','kok','boynuz')]] for w in W}
kulb = {w: [o for o in par if o.name.split('.')[0] == f'kulbutor_{w}'] for w in W}
kizak = {'on':[o for o in par if o.name.split('.')[0]=='kizak_on'], 'arka':[o for o in par if o.name.split('.')[0]=='kizak_arka']}
def yonlu(o, d0, d1): return d0.rotation_difference(d1).to_matrix() @ poz[o.name][1]
bagli = {f'{k}_{w}' for w in W for k in ('zar','damar','hucre','kiris','stigma','kok','boynuz','kulbutor','mentese','cubuk','egimcubuk','egimkizak')}
kalan = [o.name for o in par if o.name.split('.')[0][-3:] in ('_FL','_FR','_HL','_HR') and o.name.split('.')[0] not in bagli]; print('BAGLANMAYAN kanat parcasi', kalan); assert not kalan
assert all('zar_'+w in O for w in W)
hata = 0
for w, (s, x, tur) in W.items():
    fi0, th0 = FI[w][F0], TH[w][F0]; A0, B0 = flap(s, x, fi0); P0, C0 = pitch(s, x, fi0, th0)
    cb, eb, ek = O['cubuk_'+w], O['egimcubuk_'+w], O['egimkizak_'+w]
    fark = [(poz[cb.name][0]-A0).length, (poz[eb.name][0]-P0).length, (poz[ek.name][0]-C0).length, abs(poz[kizak[tur][0].name][0].z-B0.z)]
    print('MEKANIZMA', w, 'kayitli konumdan fark mm', [round(v, 4) for v in fark]); assert max(fark) < .02
    for f in range(0, 146):
        R, fi, th, uc = ornek(w, f)
        for o in grup[w]: yaz(o, KOK[w], R, f)
        for o in kulb[w]: yaz(o, KOK[w], Matrix.Rotation(s*fi, 3, 'X'), f)
        A, B = flap(s, x, fi); P, Q = pitch(s, x, fi, th)
        yaz(cb, A, yonlu(cb, B0-A0, B-A), f); yaz(eb, P, yonlu(eb, C0-P0, Q-P), f); yaz(ek, Q, poz[ek.name][1], f)
        if s == 1:
            for o in kizak[tur]: yaz(o, Vector((0, 0, B.z)), poz[o.name][1], f)
        hata = max(hata, (KOK[w]+R @ Vector((0, s*BOY[tur], 0))-uc).length)
    # kapton mentese: kanatla birlikte bukulen ince film
    for n in (f'mentese_{w}', f'mentese_{w}.001'):
        o = O[n]; me = o.data; V = [C.to_3x3().transposed() @ v.co for v in me.vertices]; o.shape_key_add(name='Basis'); key = me.shape_keys
        for i in range(49):
            fi = ornek(w, 1+i)[1] if i < 48 else ornek(w, 1)[1]; k = o.shape_key_add(name=f'{i}')
            for j, v in enumerate(V):
                u = min(1, max(0, (abs(v.y+s*6)-5.5)/1.0)); u = u*u*(3-2*u); k.data[j].co = C.to_3x3() @ (Matrix.Rotation(s*(fi-fi0)*u, 3, 'X') @ v)
        key.use_relative = False; bl = key.key_blocks
        for f in range(0, 146): key.eval_time = bl[1+(f-1) % 48].frame; key.keyframe_insert('eval_time', frame=f)
print('UC KONUMU nesne/CSV en buyuk fark mm', round(hata, 5)); assert hata < .02
oncu = lambda w: max(range(48), key=lambda k: ornek(w, 1+k)[1]); print('EN UST KONUM karesi: on', 1+oncu('FL'), 'arka', 1+oncu('HL'), '-> arka 12 kare (90 derece) once')

# ---------- malzeme ----------
def node(t, k, **kw):
    n = t.nodes.new(k)
    for a, b in kw.items(): setattr(n, a, b)
    return n
def prn(ad, **kw):
    m = bpy.data.materials[ad]; b = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
    for l in list(m.node_tree.links):
        if l.to_node == b and l.to_socket.name in kw: m.node_tree.links.remove(l)
    for a, v in kw.items(): b.inputs[a].default_value = v
    return m
m = O['zar_FL'].data.materials[0]; print('ZAR malzemesi', {O['zar_'+w].data.materials[0].name for w in W}); t = m.node_tree; t.nodes.clear(); m.surface_render_method = 'BLENDED'
ou = node(t,'ShaderNodeOutputMaterial'); mx = node(t,'ShaderNodeMixShader'); tr = node(t,'ShaderNodeBsdfTransparent'); tr.inputs[0].default_value = (.93,.96,1,1)
g = node(t,'ShaderNodeBsdfPrincipled'); g.inputs['Base Color'].default_value = (.9,.9,.95,1); g.inputs['Metallic'].default_value = 1; g.inputs['Roughness'].default_value = .16
# ince film rengi: bakis acisi + kanat boyunca kalinlik degisimi
lw = node(t,'ShaderNodeLayerWeight'); lw.inputs[0].default_value = .5; tc = node(t,'ShaderNodeTexCoord'); nz = node(t,'ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = .09; nz.inputs['Detail'].default_value = 1.5; t.links.new(tc.outputs['Object'], nz.inputs['Vector'])
ad = node(t,'ShaderNodeMath', operation='MULTIPLY_ADD'); ad.inputs[1].default_value = 1.1; t.links.new(lw.outputs['Facing'], ad.inputs[0]); t.links.new(nz.outputs[0], ad.inputs[2]); fr = node(t,'ShaderNodeMath', operation='FRACT'); t.links.new(ad.outputs[0], fr.inputs[0])
cr = node(t,'ShaderNodeValToRGB'); r = cr.color_ramp; r.interpolation = 'B_SPLINE'
for p, c in ((.0,(.95,.42,.16,1)),(.2,(.95,.12,.42,1)),(.4,(.35,.16,.95,1)),(.6,(.05,.62,.95,1)),(.8,(.18,.95,.55,1)),(1,(.95,.42,.16,1))):
    e_ = r.elements[0] if p == 0 else r.elements[-1] if p == 1 else r.elements.new(p); e_.position = p; e_.color = c
t.links.new(fr.outputs[0], cr.inputs[0]); t.links.new(cr.outputs[0], g.inputs['Base Color'])
mr = node(t,'ShaderNodeMapRange'); mr.inputs['To Min'].default_value = .16; mr.inputs['To Max'].default_value = .62; t.links.new(lw.outputs['Facing'], mr.inputs['Value'])
t.links.new(mr.outputs[0], mx.inputs[0]); t.links.new(tr.outputs[0], mx.inputs[1]); t.links.new(g.outputs[0], mx.inputs[2]); t.links.new(mx.outputs[0], ou.inputs[0])
prn('hucre', **{'Base Color':(.62,.44,.28,1),'Metallic':1,'Roughness':.3,'Alpha':1}); prn('damar', **{'Base Color':(.72,.56,.38,1),'Metallic':1,'Roughness':.28}); prn('kanatKiris', **{'Base Color':(.80,.62,.40,1),'Metallic':1,'Roughness':.22})

# ---------- isik izleri: yalniz CSV uc konumlarindan ----------
simdi = {}
def iz(w, renk):
    X = [Vector(p)*MM for p in UC[w]]; n = len(X); V, F, Z = [], [], []
    for yari, guc in ((.0095,1.0),(.030,.045)):
        T0 = len(V)
        for i in range(0, n):
            tg = (X[min(i+1,n-1)]-X[max(i-1,0)]); tg = tg.normalized() if tg.length > 1e-6 else Vector((0,0,1)); u = Vector((1,0,0)); v = tg.cross(u).normalized()
            for k in range(8): a = k*math.pi/4; V.append(X[i]+(u*math.cos(a)+v*math.sin(a))*yari*(1+.10*((i//90) % 4))); Z.append((i/360, guc))
        for i in range(n-1):
            for k in range(8): F.append((T0+i*8+k, T0+i*8+(k+1)%8, T0+(i+1)*8+(k+1)%8, T0+(i+1)*8+k))
    me = bpy.data.meshes.new('iz_'+w); me.from_pydata(V, [], F); at = me.attributes.new('zaman','FLOAT','POINT'); at.data.foreach_set('value', [z[0] for z in Z]); at = me.attributes.new('guc','FLOAT','POINT'); at.data.foreach_set('value', [z[1] for z in Z])
    o = bpy.data.objects.new('iz_'+w, me); S.collection.objects.link(o); o.visible_shadow = False
    m = bpy.data.materials.new('iz_'+w); t = m.node_tree; t.nodes.clear(); ou = node(t,'ShaderNodeOutputMaterial'); ek = node(t,'ShaderNodeAddShader'); em = node(t,'ShaderNodeEmission'); em.inputs[0].default_value = (*renk,1); tr = node(t,'ShaderNodeBsdfTransparent')
    z = node(t,'ShaderNodeAttribute', attribute_name='zaman'); gu = node(t,'ShaderNodeAttribute', attribute_name='guc'); s_ = node(t,'ShaderNodeValue', label='simdi (cevrim)')
    yas = node(t,'ShaderNodeMath', operation='SUBTRACT'); t.links.new(s_.outputs[0], yas.inputs[0]); t.links.new(z.outputs['Fac'], yas.inputs[1])
    var = node(t,'ShaderNodeMath', operation='GREATER_THAN'); var.inputs[1].default_value = 0; t.links.new(yas.outputs[0], var.inputs[0])
    us = node(t,'ShaderNodeMath', operation='MULTIPLY'); us.inputs[1].default_value = -4.2; t.links.new(yas.outputs[0], us.inputs[0]); ex = node(t,'ShaderNodeMath', operation='EXPONENT'); t.links.new(us.outputs[0], ex.inputs[0])
    a = node(t,'ShaderNodeMath', operation='MULTIPLY'); t.links.new(var.outputs[0], a.inputs[0]); t.links.new(ex.outputs[0], a.inputs[1]); b = node(t,'ShaderNodeMath', operation='MULTIPLY'); t.links.new(a.outputs[0], b.inputs[0]); t.links.new(gu.outputs['Fac'], b.inputs[1])
    c = node(t,'ShaderNodeMath', operation='MULTIPLY', label='parlaklik'); t.links.new(b.outputs[0], c.inputs[0])
    t.links.new(c.outputs[0], em.inputs[1]); t.links.new(em.outputs[0], ek.inputs[0]); t.links.new(tr.outputs[0], ek.inputs[1]); t.links.new(ek.outputs[0], ou.inputs[0]); me.materials.append(m)
    for f in (1, 145): s_.outputs[0].default_value = (f-49)/48; s_.outputs[0].keyframe_insert('default_value', frame=f)
    for fc in egriler(t): 
        for kp in fc.keyframe_points: kp.interpolation = 'LINEAR'
    for f, k in ((48,0),(49,5.5),(96,5.5),(108,0)): c.inputs[1].default_value = k; c.inputs[1].keyframe_insert('default_value', frame=f)
    for f, h in ((48,True),(49,False),(109,True)): o.hide_render = h; o.keyframe_insert('hide_render', frame=f)
def egriler(idb):
    ad = idb.animation_data; return [fc for l in ad.action.layers for st in l.strips for cb in st.channelbags for fc in cb.fcurves]
ON, ARKA = (1,.42,.06), (.04,.62,1)
iz('FL', ON); iz('FR', ON); iz('HL', ARKA); iz('HR', ARKA)

# ---------- durgun su + ince ayak (ucus iddiasi yok, govde ayakta sabit) ----------
SU = -3.2
def malz(ad, renk, metal, puruz):
    m = bpy.data.materials.new(ad); b = m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (*renk,1); b.inputs['Metallic'].default_value = metal; b.inputs['Roughness'].default_value = puruz; return m
bpy.ops.mesh.primitive_plane_add(size=600, location=(0,0,SU)); su = bpy.context.object; su.name = 'Durgun su'; ms = malz('Su', (.002,.003,.006), 0, .035); su.data.materials.append(ms)
t = ms.node_tree; b = t.nodes['Principled BSDF']; b.inputs['Specular IOR Level'].default_value = 1; nz = node(t,'ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = .55; nz.inputs['Detail'].default_value = 2; tc = node(t,'ShaderNodeTexCoord'); t.links.new(tc.outputs['Object'], nz.inputs['Vector'])
bp = node(t,'ShaderNodeBump'); bp.inputs['Strength'].default_value = .10; bp.inputs['Distance'].default_value = .12; t.links.new(nz.outputs[0], bp.inputs['Height']); t.links.new(bp.outputs[0], b.inputs['Normal'])
gr = node(t,'ShaderNodeVectorMath', operation='LENGTH'); t.links.new(tc.outputs['Object'], gr.inputs[0]); hv = node(t,'ShaderNodeValToRGB'); hv.color_ramp.interpolation = 'EASE'
hv.color_ramp.elements[0].color = (.040,.017,.072,1); hv.color_ramp.elements[1].color = (.004,.003,.011,1); sc = node(t,'ShaderNodeMath', operation='MULTIPLY'); sc.inputs[1].default_value = 1/20; t.links.new(gr.outputs['Value'], sc.inputs[0]); t.links.new(sc.outputs[0], hv.inputs[0]); t.links.new(hv.outputs[0], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = 1
bpy.ops.mesh.primitive_cylinder_add(radius=.045, depth=-SU-.84, location=(0,0,(SU-.84)/2), vertices=48); ay = bpy.context.object; ay.name = 'Sunum ayagi'; ay.data.materials.append(malz('Ayak', (.03,.032,.036), 1, .3))

# ---------- kamera ----------
from bpy_extras.object_utils import world_to_camera_view
def ac(f, a, d): u = min(1, max(0, (f-a)/d)); return u*u*u*(u*(6*u-15)+10)
def kam(ad, lens, fstop):
    c = bpy.data.cameras.new(ad); c.lens = lens; c.sensor_width = 36; c.clip_start = .01; c.clip_end = 2000; c.dof.use_dof = True; o = bpy.data.objects.new(ad, c); S.collection.objects.link(o); o.rotation_mode = 'QUATERNION'; c.dof.aperture_fstop = fstop; return o
def yaz_kam(o, yer, hedef, f, odak=None, fs=None, roll=0):
    q = (Vector(yer)-Vector(hedef)).to_track_quat('Z','Y') @ Quaternion((0,0,1), math.radians(roll)); n = o.name
    if n in son and son[n].dot(q) < 0: q.negate()
    son[n] = q.copy(); o.location = yer; o.rotation_quaternion = q; o.keyframe_insert('location', frame=f); o.keyframe_insert('rotation_quaternion', frame=f)
    o.data.dof.focus_distance = odak or (Vector(yer)-Vector(hedef)).length; o.data.dof.keyframe_insert('focus_distance', frame=f)
    if fs: o.data.dof.aperture_fstop = fs; o.data.dof.keyframe_insert('aperture_fstop', frame=f)
kut = lambda az, el, d: Vector((math.cos(math.radians(el))*math.cos(math.radians(az)), math.cos(math.radians(el))*math.sin(math.radians(az)), math.sin(math.radians(el))))*d
A, Bk, Ck = kam('Kamera 1 makro ve izler', 70, 8), kam('Kamera 2 kanat koku', 90, 11), kam('Kamera 3 urun', 75, 14)
for f in range(1, 104):
    # makro: kamera sol arka kanada bagli baslar, 8-26 arasinda birakilir
    R = ornek('HL', f)[0]; q = Vector((-4.2, 25+f*.35, 0)); h1 = (KOK['HL']+R @ q)*MM; y1 = (KOK['HL']+R @ (q+Vector((-6.5, 5, 13))))*MM
    k = ac(f, 8, 20); az, el = 38+.13*(f-28), 17-.02*(f-28); h2 = Vector((-.35,0,.05)); y2 = h2+kut(az, el, 27.5-.02*(f-28))
    h = h1.lerp(h2, k); d = math.exp((1-k)*math.log((y1-h1).length)+k*math.log((y2-h2).length)); n = (y1-h1).normalized().slerp((y2-h2).normalized(), k); yaz_kam(A, h+n*d, h, f, fs=5+7*k)
for f in range(102, 126):
    u = (f-103)/21; h = Vector((.62,-.50,-.05)); yaz_kam(Bk, h+kut(-52+16*u, 20-3*u, 6.3-.7*u), h, f, odak=6.2-.7*u)
for f in range(123, 146):
    u = ac(f, 124, 20); h = Vector((-.55,0,-.05)); yaz_kam(Ck, h+kut(36-9*u, 27+9*u, 30-.8*u), h, f)
for f, c in ((1,A),(103,Bk),(125,Ck)): S.timeline_markers.new(c.name, frame=f).camera = c
S.camera = A; S.render.resolution_x, S.render.resolution_y = 1920, 1080; pay = {}
for f in list(range(30, 103))+list(range(125, 145)):
    S.frame_set(f); c = A if f < 103 else Ck; P = [KOK[w]+ornek(w, f)[0] @ Vector((dx, W[w][0]*r, 0)) for w in W for dx, r in ((0,BOY[W[w][2]]),(-14,28),(5,28))]+[Vector((-34,0,0)),Vector((16,0,0))]
    q = [world_to_camera_view(S, c, p*MM) for p in P]; pay[f] = min(min(a.x,1-a.x,a.y,1-a.y) for a in q)
print('KADRAJ en dar pay', min((round(v,3), f) for f, v in pay.items()))

# ---------- isik ----------
model = bpy.data.collections.new('Isik alan parcalar')
for o in par+[ay]: model.objects.link(o)
def alan(ad, yer, hedef, sx, sy, G, renk):
    l = bpy.data.lights.new(ad,'AREA'); l.shape = 'RECTANGLE'; l.size, l.size_y, l.energy, l.color = sx, sy, G, renk; o = bpy.data.objects.new(ad, l); S.collection.objects.link(o); o.location = yer
    o.rotation_euler = (Vector(hedef)-Vector(yer)).to_track_quat('-Z','Y').to_euler(); o.visible_camera = False; o.light_linking.receiver_collection = model; return o
Z = (0,0,0)
alan('Tepe film', (-4,0,17), Z, 22, 14, 2100, (1,.93,.86)); alan('Arka serit sicak', (-17,9,7), Z, 3, 20, 2100, (1,.62,.36)); alan('Arka serit soguk', (-15,-13,8), Z, 4, 20, 2000, (.45,.66,1)); alan('On dolgu', (15,12,6), Z, 14, 9, 1300, (.9,.94,1)); alan('Alt kenar', (6,-14,-2), Z, 12, 3, 500, (.7,.5,1))
ka = alan('Kayan isik', (0,0,9), Z, 2.2, 9, 1, (1,.96,.9)); kb = alan('Kayan isik genis', (0,0,9), Z, 9, 9, 1, (.55,.68,1))   # acilista zar boyunca kayar
for f in range(0, 60):
    S.frame_set(max(1, f)); R = ornek('HL', f)[0]; n = (R @ Vector((0,0,1))).normalized(); q = Vector((-4.2, 25+f*.35, 0)); h = (KOK['HL']+R @ q)*MM; g_ = (h-A.matrix_world.translation).normalized(); y = (g_-2*g_.dot(n)*n).normalized(); yan = (R @ Vector((0,1,0))).normalized()
    u = f/24
    for o, ofs, guc in ((ka, -5.5+10*u, 330), (kb, 5-3*u, 330)):
        o.location = h+y*7+yan*ofs; o.rotation_euler = (h-o.location).to_track_quat('-Z','Y').to_euler(); o.data.energy = guc*(1-ac(f, 14, 14))
        o.keyframe_insert('location', frame=f); o.keyframe_insert('rotation_euler', frame=f); o.data.keyframe_insert('energy', frame=f)
S.frame_set(141); kc = Ck.matrix_world.translation.copy()
for w, renk in (('FL',(1,.90,.80)),('FR',(.80,.90,1)),('HL',(1,.86,.92)),('HR',(.86,1,.95))):
    R = ornek(w, 141)[0]; n = (R @ Vector((0,0,1))).normalized(); h = (KOK[w]+R @ Vector((-4, W[w][0]*26, 0)))*MM; g_ = (h-kc).normalized(); y = (g_-2*g_.dot(n)*n).normalized()
    o = alan('Final '+w, h+y*13, h, 5, 5, 1, renk)
    for f, v in ((124,0),(134,.35),(141,1)): o.data.energy = 210*v; o.data.keyframe_insert('energy', frame=f)
w_ = bpy.data.worlds.new('Alacakaranlik'); S.world = w_; t = w_.node_tree; t.nodes.clear(); ou = node(t,'ShaderNodeOutputWorld'); bg = node(t,'ShaderNodeBackground'); tc = node(t,'ShaderNodeTexCoord'); sp = node(t,'ShaderNodeSeparateXYZ'); ab = node(t,'ShaderNodeMath', operation='ABSOLUTE'); cr = node(t,'ShaderNodeValToRGB'); r = cr.color_ramp; r.interpolation = 'EASE'
r.elements[0].color = (.26,.075,.085,1); r.elements[1].color = (.022,.014,.052,1); r.elements[1].position = .62; e_ = r.elements.new(.16); e_.color = (.055,.024,.085,1)
t.links.new(tc.outputs['Generated'], sp.inputs[0]); t.links.new(sp.outputs[2], ab.inputs[0]); t.links.new(ab.outputs[0], cr.inputs[0]); t.links.new(cr.outputs[0], bg.inputs[0]); t.links.new(bg.outputs[0], ou.inputs[0])

# ---------- render ----------
S.render.engine = 'CYCLES'; pr = bpy.context.preferences.addons['cycles'].preferences; pr.compute_device_type = 'OPTIX'; pr.get_devices()
for d in pr.devices: d.use = d.type == 'OPTIX'
S.cycles.device = 'GPU'; S.cycles.samples = spp; S.cycles.use_denoising = True; S.cycles.denoiser = 'OPENIMAGEDENOISE'; S.cycles.denoising_use_gpu = True; S.cycles.adaptive_threshold = .02; S.cycles.max_bounces = 10; S.cycles.transparent_max_bounces = 14; S.cycles.sample_clamp_indirect = 6
S.render.use_motion_blur = True; S.render.motion_blur_shutter = .35; S.render.use_persistent_data = True
S.view_settings.view_transform = 'AgX'; S.view_settings.look = 'AgX - Medium High Contrast'
S.frame_start, S.frame_end, S.render.fps = 1, 144, 24; S.render.resolution_percentage = round(width/19.2); S.render.image_settings.file_format = 'PNG'; S.frame_set(75)
if blend: bpy.ops.wm.save_as_mainfile(filepath=blend, compress=True)
def cek(f, yol): S.frame_set(f); S.camera = A if f < 103 else Bk if f < 125 else Ck; S.render.filepath = yol; bpy.ops.render.render(write_still=True)
if os.environ.get('AFIS'):
    S.render.use_motion_blur = False; S.render.resolution_percentage = 133; S.cycles.samples = 384
    for f, ad in ((5,'x4_makro'),(141,'x4_dort_kanat')): cek(f, f'{out}/../{ad}.png')
    S.render.use_motion_blur = True; S.render.resolution_percentage = round(width/19.2); S.cycles.samples = spp
for f in ([int(x) for x in frames.split(',')] if frames else range(1, 145)):
    t0 = time.time(); cek(f, f'{out}/{f:04d}.png'); print('KARE', f, round(time.time()-t0, 1), 's', flush=True)
