"""Burc makinesi, 85. kare pres yakin plani: ozgun sahnenin kopyasinda yalniz yeni kamera ve bir kenar isigi.
blender -b --factory-startup --disable-autoexec burc-r6.blend -P burc_pres.py -- cikti.png genislik ornek azimut yukseklik uzaklik lens [sahne.blend]"""
import bpy, sys, math
from mathutils import Vector
a = sys.argv[sys.argv.index('--')+1:]; out, w, spp, az, el, d, lens = a[0], int(a[1]), int(a[2]), *map(float, a[3:7])
S = bpy.context.scene; S.frame_set(85); bpy.context.view_layer.update()
koc = bpy.data.objects['Koc_takimi:1']; z85 = koc.matrix_world.translation.z; S.frame_set(1); z1 = koc.matrix_world.translation.z; S.frame_set(85)
print('PRES INISI 1->85 mm', round((z1-z85)*1000, 3)); assert abs((z1-z85)*1000-35) < .05
h = Vector((-.088, 0, .437)); y = h+Vector((math.cos(math.radians(el))*math.cos(math.radians(az)), math.cos(math.radians(el))*math.sin(math.radians(az)), math.sin(math.radians(el))))*d
c = bpy.data.cameras.new('Pres yakin plan'); o = bpy.data.objects.new('Pres yakin plan', c); S.collection.objects.link(o); o.location = y; o.rotation_euler = (y-h).to_track_quat('Z','Y').to_euler()
c.lens = lens; c.clip_start = .005; c.dof.use_dof = True; c.dof.focus_distance = d; c.dof.aperture_fstop = 11; S.camera = o
for x in [x for x in S.objects if x.type == 'LIGHT']: x.data.energy *= .38
for ad, yer, sx, sy, W, renk in (('Pres soguk serit', (-.50,-.42,.62), .04, .5, 1.6, (.6,.8,1)), ('Pres ic isik', (-.10,-.30,.80), .05, .12, .9, (1,.93,.85))):
    q = bpy.data.lights.new(ad,'AREA'); q.shape = 'RECTANGLE'; q.size, q.size_y, q.energy, q.color = sx, sy, W, renk; g = bpy.data.objects.new(ad, q); S.collection.objects.link(g); g.location = yer; g.rotation_euler = (h-g.location).to_track_quat('-Z','Y').to_euler(); g.visible_camera = False
l = bpy.data.lights.new('Pres kenar isigi','AREA'); l.shape = 'RECTANGLE'; l.size, l.size_y, l.energy, l.color = .05, .5, 5, (1,.72,.5); k = bpy.data.objects.new(l.name, l); S.collection.objects.link(k); k.location = (.22, .30, .75); k.rotation_euler = (h-k.location).to_track_quat('-Z','Y').to_euler(); k.visible_camera = False
for n in S.world.node_tree.nodes:
    if n.type == 'BACKGROUND' and not n.inputs[1].is_linked: n.inputs[1].default_value *= .45
S.render.engine = 'CYCLES'; pr = bpy.context.preferences.addons['cycles'].preferences; pr.compute_device_type = 'OPTIX'; pr.get_devices()
for x in pr.devices: x.use = x.type == 'OPTIX'
S.cycles.device = 'GPU'; S.cycles.samples = spp; S.cycles.use_denoising = True; S.render.use_motion_blur = False
S.render.resolution_x, S.render.resolution_y, S.render.resolution_percentage = w, w*9//16, 100; S.render.image_settings.file_format = 'PNG'; S.render.filepath = out
if len(a) > 7: bpy.ops.wm.save_as_mainfile(filepath=a[7], copy=True, compress=True)
bpy.ops.render.render(write_still=True)
