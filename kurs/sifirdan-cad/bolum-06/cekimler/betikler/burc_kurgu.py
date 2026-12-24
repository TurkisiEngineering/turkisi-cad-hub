"""Burc makinesi kurgusu: 216 kare, 24 kare/sn, 1920x1080, sessiz.
blender -b --factory-startup -P burc_kurgu.py -- <cekimler/03-burc> <kare_klasoru> [kareler]"""
import bpy, sys, os, math
A = sys.argv[sys.argv.index('--')+1:]; O, KK = A[0], A[1]; M = O+'/kurgu_malzeme'; sec = [int(x) for x in A[2].split(',')] if len(A) > 2 else None
S = bpy.context.scene; S.render.resolution_x, S.render.resolution_y, S.render.resolution_percentage, S.render.fps = 1920, 1080, 100, 24
S.frame_start, S.frame_end = 1, 216; S.view_settings.view_transform = 'Standard'; q = S.sequence_editor_create(); st = q.strips
def resim(ad, yollar, kanal, bas, karisim='REPLACE', sure=None):
    s = st.new_image(ad, yollar[0], kanal, bas, fit_method='ORIGINAL')
    for y in yollar[1:]: s.elements.append(os.path.basename(y))
    s.frame_final_duration = sure or len(yollar); s.blend_type = karisim; return s
def kamera(s, W, H, anahtar):
    """anahtar: (kare, kaynak x, kaynak y, olcek); nokta ekranin ortasina gelir, kenar bosluk gostermez"""
    for f, x, y, k in anahtar:
        hx, hy = 960/k, 540/k; x = min(max(x, hx), W-hx); y = min(max(y, hy), H-hy); assert W*k >= 1919 and H*k >= 1079, (s.name, f)
        t = s.transform; t.scale_x = t.scale_y = k; t.offset_x = -(x-W/2)*k; t.offset_y = (y-H/2)*k
        for p in ('scale_x','scale_y','offset_x','offset_y'): t.keyframe_insert(p, frame=f)
seri = lambda k, a, b: [f'{M}/{k}/{i:04d}.png' for i in range(a, b+1)]
# 1-26 muhafazali makine; ust govde kenarindan gecen isik
u = resim('1 Urun', [M+'/urun_16x9.png'], 1, 1, sure=27); K1 = [(1,1440,815,.667),(28,1440,800,.715)]; kamera(u, 2880, 1620, K1)
k = resim('1 Kenar isigi', seri('kenar', 1, 14), 5, 9, 'ADD'); kamera(k, 2880, 1620, K1)
# 26-58 patlatma; isik bandi gecisi, tahrik grubuna yakinlasma
p = resim('2 Patlatma', [M+'/patlatma_16x9.png'], 2, 26, 'ALPHA_OVER', 33)
p.blend_alpha = 0; p.keyframe_insert('blend_alpha', frame=26); p.blend_alpha = 1; p.keyframe_insert('blend_alpha', frame=29)
s0 = 2048/1932; x0 = (3640-2048)/2; tx, ty = x0+455*s0, 1745*s0
kamera(p, 3640, 2048, [(26,1820,1024,.53),(38,1820,1024,.545),(47,tx+110,ty,1.45),(58,tx+140,ty,1.56)])
resim('2 Isik bandi', seri('bant', 1, 10), 6, 22, 'ADD')
e = resim('2 Tek motor', [M+'/etiket.png'], 5, 45, 'ALPHA_OVER', 14); e.blend_alpha = 0; e.keyframe_insert('blend_alpha', frame=45); e.blend_alpha = 1; e.keyframe_insert('blend_alpha', frame=49)
# 59-143 cevrim 1-85, 144-149 donma, 150-170 yakin plan, 171-206 cevrim 86-121, 207-216 son kare
c1 = resim('3 Cevrim 1-85', seri('kareler_16x9', 1, 85), 1, 59); kamera(c1, 1920, 1080, [(59,960,540,1.0),(80,945,520,1.12),(99,945,470,1.32),(114,1040,470,1.62),(126,1000,455,1.6),(143,850,400,2.0)])
d1 = resim('4 Donma 85', seri('kareler_16x9', 85, 85), 1, 144, sure=6); kamera(d1, 1920, 1080, [(144,850,400,2.0),(150,845,398,2.35)])
y = resim('5 Pres yakin plan (yeni render)', [O+'/burc_pres_kare85.png'], 1, 150, sure=21); kamera(y, 2560, 1440, [(150,1330,760,.80),(171,1190,800,1.02)])
c2 = resim('6 Cevrim 86-121', seri('kareler_16x9', 86, 121), 1, 171); kamera(c2, 1920, 1080, [(171,930,480,1.75),(178,925,490,1.7),(200,960,540,1.0),(207,960,540,1.0)])
d2 = resim('7 Son kare 121', seri('kareler_16x9', 121, 121), 1, 207, sure=10); kamera(d2, 1920, 1080, [(207,960,540,1.0),(217,960,520,1.04)])
# zamanlama seridi: goruntudeki kareyle ayni CSV satiri
for ad, a, b, bas, sure in (('Serit 1-85',1,85,59,None),('Serit donma',85,85,144,27),('Serit 86-121',86,121,171,None),('Serit son',121,121,207,10)): resim(ad, seri('serit', a, b), 7, bas, 'ALPHA_OVER', sure)
# flas: donmadan yakin plana ve geri
for ad, f in (('Flas giris',149),('Flas cikis',170)):
    z = st.new_effect(ad, 'COLOR', 8, f, length=5); z.color = (1,.86,.7); z.blend_type = 'ALPHA_OVER'
    for g, v in ((f,.0),(f+1,.55),(f+4,0)): z.blend_alpha = v; z.keyframe_insert('blend_alpha', frame=g)
for f, ad in ((1,'Muhafazali'),(26,'Patlatma'),(59,'Cevrim 1'),(99,'Kare 41'),(114,'Kare 56'),(143,'Kare 85'),(150,'Yakin plan'),(174,'Kare 89'),(206,'Kare 121')): S.timeline_markers.new(ad, frame=f)
blend = O+'/burc_kurgu.blend'; S.frame_set(1); bpy.ops.wm.save_as_mainfile(filepath=blend); bpy.ops.file.make_paths_relative(); bpy.ops.wm.save_mainfile()
S.render.image_settings.file_format = 'PNG'; S.render.image_settings.compression = 15; os.makedirs(KK, exist_ok=True)
for f in sec or range(1, 217): S.frame_set(f); S.render.filepath = f'{KK}/{f:04d}.png'; bpy.ops.render.render(write_still=True)
print('KURGU', len(st), 'serit')
