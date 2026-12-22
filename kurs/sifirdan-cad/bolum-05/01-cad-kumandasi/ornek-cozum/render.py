"""Blender 5.3 · Renkler grupları ayırt etmek içindir. Girdi FreeCAD üçgen ağlarıdır."""
import bpy
import bmesh
import math
import sys
from mathutils import Vector
from pathlib import Path

K = Path(__file__).resolve().parent
bpy.ops.wm.read_factory_settings(use_empty=True)
s = bpy.context.scene
s.render.engine = "CYCLES"
s.cycles.samples = 12
s.cycles.use_denoising = True
s.cycles.max_bounces = 5
s.cycles.adaptive_threshold = .05
s.cycles.sample_clamp_indirect = 3
s.render.resolution_x, s.render.resolution_y = 1760, 1120
s.render.resolution_percentage = 100
s.render.film_transparent = True
s.render.image_settings.file_format = "PNG"
s.render.image_settings.color_mode = "RGBA"
s.view_settings.view_transform = "AgX"
s.view_settings.look = "AgX - Medium High Contrast"
s.view_settings.exposure = -.55
s.world = bpy.data.worlds.new("Stüdyo")
s.world.use_nodes = True
s.world.node_tree.nodes.get("Background").inputs["Color"].default_value = (.16,.20,.27,1)
merkez = Vector((0, 0, .124))


def bak(n, xyz):
    n.location = xyz
    n.rotation_euler = (merkez - n.location).to_track_quat("-Z", "Y").to_euler()


def isik(ad, xyz, guc, renk, w, h):
    b = bpy.data.lights.new(ad, "AREA")
    b.shape = "RECTANGLE"
    b.energy, b.color, b.size, b.size_y = guc, renk, w, h
    nesne = bpy.data.objects.new(ad, b)
    s.collection.objects.link(nesne)
    bak(nesne, xyz)


def kaplama(ad, renk, metal, puruz):
    mat = bpy.data.materials.new(ad)
    mat.use_nodes = True
    d = mat.node_tree.nodes.get("Principled BSDF")
    d.inputs["Base Color"].default_value = (*renk, 1)
    d.inputs["Metallic"].default_value = metal
    d.inputs["Roughness"].default_value = puruz
    return mat


palet = {
    "Alt": ((.02,.043,.085),.52,.29),
    "Plaka": ((.02,.245,.305),.68,.265),
    "Tus1": ((.73,.8,.93),.2,.315),
    "Tus2": ((.73,.8,.93),.2,.315),
    "Tus3": ((.74,.98,.055),.12,.29),
    "Kadran": ((.12,.176,.26),.80,.245),
    "grafit": ((.027,.045,.078),.18,.32),
    "govde": ((.23,.31,.41),.28,.31),
    "komur": ((.02,.023,.034),.12,.31),
    "mavi": ((.012,.14,.48),.17,.32),
    "yesil": ((.01,.37,.27),.15,.28),
    "beyaz": ((.73,.80,.89),.03,.32),
    "tus": ((.97,.045,.012),.16,.25),
    "pirinc": ((.94,.43,.13),.82,.26),
    "altin": ((.96,.64,.16),.75,.29),
    "celik": ((.66,.72,.82),.78,.245),
}
patlat="patlat" in sys.argv
for ad, parametre in palet.items():
    bpy.ops.wm.stl_import(filepath=str((K if ad[0].isupper() else K.parent/"ag") / (ad+".stl")), global_scale=.01)
    parca = bpy.context.object
    if patlat:
        parca.location.z += (-.29 if ad=="Alt" else .29 if ad=="Plaka" else .47 if ad[0].isupper() else 0)
    m = bmesh.new()
    m.from_mesh(parca.data)
    m.normal_update()
    for y in m.faces:
        y.smooth=True
    for e in m.edges:
        e.smooth = e.calc_face_angle(0) < math.radians(24)
    m.to_mesh(parca.data)
    m.free()
    parca.data.materials.append(kaplama(ad, *parametre))


c = bpy.data.cameras.new("Kısayol")
c.type, c.ortho_scale = "ORTHO", 1.205
s.camera = bpy.data.objects.new("Kamera", c)
s.collection.objects.link(s.camera)
bak(s.camera, (1.03,-3.45,3.23))
isik("Üst", (-1.1,-1.45,2.6),95,(1,.97,.92),1.6,1.1)
isik("Arka", (-.75,1.7,1.25),93,(.69,.87,1),1.8,.66)
isik("Kenar", (1.55,.7,.82),60,(.55,.82,1),.25,1.6)
isik("Ön", (1.6,-2,.24),34,(.69,.85,1),1.2,.34)
isik("Sol", (-1.6,-.45,.43),48,(.63,.82,1),.22,1.4)
s.render.filepath = str(K/"sonuc.png")
if patlat:
    s.render.resolution_x=s.render.resolution_y=1120
    s.cycles.use_denoising=True
    s.cycles.samples=16
    c.ortho_scale=1.38
    merkez=Vector((0,0,.251))
    bak(s.camera,(1.28,-4.35,2.78))
    s.render.filepath=str(K/"patlatilmis.png")
bpy.ops.render.render(write_still=True)
