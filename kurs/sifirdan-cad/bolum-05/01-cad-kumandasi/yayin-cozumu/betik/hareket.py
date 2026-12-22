"""Hareket ve montaj denetimi.
Kullanım: python hareket.py <Kumanda.sc> <usb|kadran|kadran-basili|montaj|kablo|aralik> [zarf.step]
zarf.step yalnız usb ve kablo kiplerinde: fiş ya da kablo zarfını bu dosyaya yazar."""
import sys, os, math
sys.stdout.reconfigure(encoding='utf-8')
if len(sys.argv) < 3 or sys.argv[2] not in ('usb', 'kadran', 'kadran-basili', 'montaj', 'kablo', 'aralik'): raise SystemExit(__doc__)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sc import SC
yol, is_ = sys.argv[1:3]; s = SC(os.path.abspath(yol)); k = s.k
L = s.arac('measure', summary=True)['bodies']; T = [b['name'] for b in L]; BB = {b['name']: b['bbox'] for b in L}
Y = ('Alt_govde','Ust_plaka','Tus_bas','Kadran','Vida_','Setskur','Kaymaz')
MX = [a for a in T if a.startswith('SW_Cherry')]
def kart(a, x0, x1): return not a.startswith(Y) and a not in MX and x0 <= BB[a]['min'][0] and BB[a]['max'][0] <= x1
QT = [a for a in T if kart(a, -24.5, -5)]; EN = [a for a in T if kart(a, 17, 43)]
assert (len(QT), len(EN), len(MX)) == (72, 46, 21), (len(QT), len(EN), len(MX))
def kes(a, b):
    r = k('inspect.interference', bodies=a, against=b); assert not r['unchecked'] and not r['truncated'], r['unchecked']
    return [(i['a'], i['b'], round(i['volume_mm3'], 4)) for i in r['interferences']]
def ara(a, b, m=30):
    r = k('inspect.clearance', bodies=a, against=b, clearance=m); n = sorted(r['near'], key=lambda i: i['distance'] if 'distance' in i else i['distance_mm'])
    return [(i['a'], i['b'], round(i.get('distance', i.get('distance_mm')), 3)) for i in n[:4]], len(r['overlaps'])
def git(o, z=0, aci=0):
    p = dict(occurrence=o, space='world', translate=[0, 0, z], capture=True, move_grounded=True)
    if aci: p.update(axis=[0, 0, 1], angle=f'{aci} deg', origin=[30, 1, 0])
    k('occurrence.move', **p)
R = {}
if is_ == 'usb':
    k('solid.box', corner=[-15-6.175, 28, 8.165-3.25], length=12.35, width=20, height=6.5, operation='new', body_name='FIS_GOVDESI', name='fiş')
    R['kesişim'] = kes(['FIS_GOVDESI'], T); R['en yakın'] = ara(['FIS_GOVDESI'], ['Alt_govde', 'Ust_plaka'])
elif is_ in ('kadran', 'kadran-basili'):
    mil = [a for a in EN if BB[a]['max'][2] > 29]; dis = [a for a in T if a not in mil+['Kadran', 'Setskur_M3x8']]; K = ['Kadran', 'Setskur_M3x8']
    R['durgun, mil'] = kes(K, mil); en = 9
    for z in ((0,) if is_ == 'kadran' else (-.8,)):
        if z: [git(o, z) for o in ('Kadran:1', 'Setskur_M3x8:1')]
        n = []
        for i in range(24):
            n += kes(K, dis); en = min([en]+[a[2] for a in ara(K, dis, 3)[0]]) if i % 6 == 0 else en
            [git(o, 0, 15) for o in ('Kadran:1', 'Setskur_M3x8:1')]
        R[f'tam tur z{z}'] = dict(kesişim=n, en_az=en)
elif is_ == 'montaj':
    for ad, occ, grup, eng in (('üst plaka + anahtarlar', ['Ust_plaka:1','Cherry_MX_1:1','Cherry_MX_2:1','Cherry_MX_3:1'], ['Ust_plaka']+MX, ['Alt_govde']+QT+EN+[f'Vida_M2x6_{i}' for i in range(1,5)]),
                               ('QT Py', ['QT_Py_RP2040:1'], QT, ['Alt_govde']+EN), ('enkoder kartı', ['Enkoder_5880:1'], EN, ['Alt_govde'])):
        n = []; o = 0
        for h in (0, .25, .5, 1, 1.5, 2, 3, 4, 6, 8, 11, 15, 20):
            [git(q, h-o) for q in occ]; o = h; c = kes(grup, eng); n += [(h,)+x for x in c]
        [git(q, -o) for q in occ]; R[ad] = n
elif is_ == 'kablo':
    c = math.hypot(34.03, 3.25); ux = [-34.03/c, 0, 3.25/c]
    k('sketch.create', plane=dict(origin=[17.15, 0, 4.8], x_dir=ux, y_dir=[0, 1, 0]), name='Kablo')
    t = math.acos(1-3.26/20); sn, cs = math.sin(t), math.cos(t); h = t/2; e = c
    p = lambda *q: list(q)
    ln = lambda a, b: k('sketch.line', points=[a, b]); ar = lambda a, b, m: k('sketch.arc.three_point', start=a, end=b, through=m)
    ln(p(0, 1), p(6, 1)); m = p(6+10*sn, -9+10*cs); ar(p(6, 1), m, p(6+10*math.sin(h), -9+10*math.cos(h)))
    f = p(6+20*sn, -2.26); ar(m, f, p(f[0]-10*math.sin(h), 7.74-10*math.cos(h)))
    ln(f, p(e-6, -2.26)); ar(p(e-6, -2.26), p(e, 3.74), p(e-6+6*math.sin(math.pi/4), 3.74-6*math.cos(math.pi/4))); ln(p(e, 3.74), p(e, 5.7)); k('sketch.finish')
    k('solid.pipe', path_sketch='Kablo', path=['l1', 'a1', 'a2', 'l2', 'a3', 'l3'], diameter=3, operation='new', body_name='KABLO_ZARFI', name='Kablo zarfı')
    v = s.arac('measure', body='KABLO_ZARFI'); v = v.get('bodies', [v])[0]; R['uzunluk'] = round(v['volume_mm3']/(math.pi*2.25), 2)
    R['kesişim'] = kes(['KABLO_ZARFI'], T); R['en yakın'] = ara(['KABLO_ZARFI'], T, 2)
elif is_ == 'aralik':
    R['alt gövde'] = ara(['Alt_govde'], QT+EN+MX, 1); R['plaka'] = ara(['Ust_plaka'], QT+EN, 1); R['alt-üst'] = ara(['Alt_govde'], ['Ust_plaka'], 1)
    R['vidalar-kart'] = kes([a for a in T if a.startswith('Vida')], QT+EN+MX)
if is_ in ('usb', 'kablo') and len(sys.argv) > 3:
    k('file.export_step', path=os.path.abspath(sys.argv[3]).replace('\\', '/'), bodies=['FIS_GOVDESI' if is_ == 'usb' else 'KABLO_ZARFI'])
s.kapat()
print('##', is_); [print('  ', a, b) for a, b in R.items()]
