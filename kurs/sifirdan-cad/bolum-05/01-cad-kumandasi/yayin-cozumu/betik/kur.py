"""CAD kumandası · SolidCraft kurucu betiği.
Kullanım: python kur.py <kaynak klasörü> <çıktı klasörü>
Birim mm. Z = 0 masa, +Y arka, +Z yukarı. Yalnız üç özgün STEP okunur."""
import sys, os, math
sys.stdout.reconfigure(encoding='utf-8')
if len(sys.argv) != 3: raise SystemExit(__doc__)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sc import SC
K, C = (os.path.abspath(p) for p in sys.argv[1:3]); os.makedirs(C, exist_ok=True)
s = SC()
P = lambda ad: os.path.join(C, ad).replace('\\', '/')
son = None
def k(id, **p):
    global son
    try: son = s.k(id, **p); return son
    except Exception as e: raise SystemExit(f'{id} {p}\n{e}')

# ------------------------------------------------ parametreler
PRM = dict(kasa_x='98', kasa_y='57', kose_r='4', duvar='2',
    taban_alt='0.8', taban_ust='2.6', birlesim='13.5', plaka_ust='18',
    omuz='15', tus_adim='19.05', tus_x='-34.05', tus_y='-14', kesim='14.05',
    kart_x='-23.89', kart_y='5.83', kart_z='5', kart_bosluk='0.2',
    enk_x='30', enk_y='1', enk_alt='6.43',
    kapak_alt='20.2', kapak_ust='27.4', kapak_en='18',
    kadran_alt='19', kadran_ust='32', kadran_cap='28',
    vida_x='kasa_x/2 - 3.6', vida_y='kasa_y/2 - 3.6')
for a, v in PRM.items():
    k('parameters.add', name=a, expression=v if any(c.isalpha() for c in v) else v+' mm')

# ------------------------------------------------ 1) özgün bileşenler
k('file.insert_step', path=K+'/QT-Py-RP2040.step', name='QT_Py_RP2040', link=False,
  matrix=[1,0,0,-23.89, 0,1,0,5.83, 0,0,1,5])
k('file.insert_step', path=K+'/Enkoder-5880.step', name='Enkoder_5880', link=False,
  matrix=[1,0,0,17.3, 0,-1,0,13.7, 0,0,-1,8])          # X çevresinde 180°: mil yukarı
for i, x in enumerate((-34.05, -15, 4.05), 1):
    k('file.insert_step', path=K+'/Cherry-MX-Plate.step', name=f'Cherry_MX_{i}', link=False,
      matrix=[1,0,0,x+0.007087, 0,1,0,-14+0.007087, 0,0,1,15-5.04252])
k('file.export_step', path=P('Yerlesim.step'))
print('yerleşim tamam')

# ------------------------------------------------ yardımcılar
def par(ad):
    k('component.activate', component='root'); k('component.create', name=ad)
def kutu(ad, x, y, z, op, g=None):
    """x, y, z = (alt, üst) ifadeleri"""
    f = lambda a, b: f'({b}) - ({a})'
    k('solid.box', corner=[str(x[0]), str(y[0]), str(z[0])], length=f(*x), width=f(*y), height=f(*z),
      operation=op, name=ad, **(dict(body_name=g) if op == 'new' else dict(targets=[g])))
def sil(ad, x, y, z, d, op, g):
    k('solid.cylinder', base=[str(x), str(y), str(z[0])], diameter=str(d), height=f'({z[1]}) - ({z[0]})',
      operation=op, name=ad, **(dict(body_name=g) if op == 'new' else dict(targets=[g])))
def yuvarlak(ad, x, y, r, z, op, g, konik=None):
    k('sketch.create', plane='XY', offset=str(z[0]), name=ad+' taslağı')
    k('sketch.rectangle.rounded', p0=[str(x[0]), str(y[0])], p1=[str(x[1]), str(y[1])], radius=str(r))
    k('sketch.finish')
    e = dict(taper=konik) if konik else {}
    k('solid.extrude', sketch=ad+' taslağı', distance=f'({z[1]}) - ({z[0]})', operation=op, name=ad, **e,
      **(dict(body_name=g) if op == 'new' else dict(targets=[g])))

# ------------------------------------------------ 2) alt gövde
par('Alt_govde'); G = 'Alt_govde'
hx, hy = 'kasa_x/2', 'kasa_y/2'
yuvarlak('Dış gövde', ('-'+hx, hx), ('-'+hy, hy), 'kose_r', ('taban_alt', 'birlesim'), 'new', G)
k('solid.chamfer', edges=[[0, -28.5, .8]], distance='0.6', name='Taban pahı')
yuvarlak('İç boşluk', (f'-{hx}+duvar', f'{hx}-duvar'), (f'-{hy}+duvar', f'{hy}-duvar'), 'kose_r-duvar',
         ('taban_ust', 'birlesim'), 'cut', G)
V4 = [(a, b) for a in (-1, 1) for b in (-1, 1)]
for i, (a, b) in enumerate(V4, 1):
    sil(f'Vida kolonu {i}', f'{a}*vida_x', f'{b}*vida_y', ('taban_ust - 0.5', 'birlesim'), '6.4', 'join', G)
    sil(f'Vida geçişi {i}', f'{a}*vida_x', f'{b}*vida_y', ('0', 'birlesim+1'), '2.4', 'cut', G)
    sil(f'Vida başı yuvası {i}', f'{a}*vida_x', f'{b}*vida_y', ('0', '6.8'), '4.4', 'cut', G)
    sil(f'Ayak yuvası {i}', a*37, b*18, ('0', '1.6'), '10.4', 'cut', G)
    sil(f'Enkoder direği {i}', f'enk_x + {a}*10.16', f'enk_y + {b}*10.16', ('taban_ust - 0.5', 'enk_alt'), '5', 'join', G)
    sil(f'Enkoder pilot deliği {i}', f'enk_x + {a}*10.16', f'enk_y + {b}*10.16', ('1.8', 'enk_alt + 1'), '1.7', 'cut', G)
kx, ky, kb = 'kart_x', 'kart_y', 'kart_bosluk'
kutu('Kart çerçevesi', (f'{kx}-1.8', f'{kx}+17.78+1.8'), (f'{ky}-1.8', f'{hy}-duvar+0.5'), ('taban_ust-0.5', '7'), 'join', G)
yuvarlak('Kart yuvası', (f'{kx}-{kb}', f'{kx}+17.78+{kb}'), (f'{ky}-{kb}', f'{ky}+20.7+{kb}'), f'2.54+{kb}',
         ('kart_z', 'birlesim+1'), 'cut', G)
kutu('Kart altı boşluğu', (f'{kx}+1.2', f'{kx}+17.78-1.2'), (f'{ky}+0.3', f'{ky}+20.7-0.3'), ('taban_ust', '5.5'), 'cut', G)
kutu('STEMMA kablo ağzı', (f'{kx}+7.01-3.9', f'{kx}+7.01+3.9'), (f'{ky}-3', f'{ky}+0.5'), ('kart_z', '8'), 'cut', G)
kutu('USB-C fiş penceresi', (f'{kx}+8.89-6.7', f'{kx}+8.89+6.7'), (f'{hy}-duvar-0.6', f'{hy}+1'), ('kart_z+3.165-3.8', 'birlesim+1'), 'cut', G)
for i, y in enumerate((-5.26, .74), 1):
    sil(f'Kablo kılavuzu {i}', -5.5, y, ('taban_ust-0.5', '10'), '2.4', 'join', G)

# ------------------------------------------------ 3) üst plaka
par('Ust_plaka'); G = 'Ust_plaka'
yuvarlak('Plaka', ('-'+hx, hx), ('-'+hy, hy), 'kose_r', ('birlesim', 'plaka_ust'), 'new', G)
k('solid.fillet', edges=[[0, -28.5, 18]], radius='1.2', name='Üst kenar')
yuvarlak('Tuş havuzu', ('tus_x-10', 'tus_x+2*tus_adim+10'), ('tus_y-10.05', 'tus_y+10.05'), '2',
         ('omuz', 'plaka_ust+1'), 'cut', G)
for i in range(3):
    kutu(f'Anahtar kesimi {i+1}', (f'tus_x+{i}*tus_adim-kesim/2', f'tus_x+{i}*tus_adim+kesim/2'),
         ('tus_y-kesim/2', 'tus_y+kesim/2'), ('birlesim-1', 'omuz+1'), 'cut', G)
sil('Enkoder gövde boşluğu', 'enk_x', 'enk_y', ('birlesim-1', 'omuz'), '19', 'cut', G)
sil('Enkoder boyun deliği', 'enk_x', 'enk_y', ('birlesim', 'plaka_ust+1'), '8', 'cut', G)
kutu('USB baskı pabucu', (-18, -12), (20.8, 25.8), ('kart_z+4.77+0.2', 'birlesim+0.5'), 'join', G)
kutu('STEMMA baskı pabucu', (-18.88, -14.88), (6.5, 9.5), ('kart_z+4.53+0.2', 'birlesim+0.5'), 'join', G)
kutu('USB pencere dili', (f'{kx}+8.89-6.5', f'{kx}+8.89+6.5'), (f'{hy}-1.7', hy), ('kart_z+3.165+3.8', 'birlesim+0.5'), 'join', G)
for ad, x, y in (('Ön', (-20, 20), (-26.3, -25.1)), ('Arka', (0, 24), (25.1, 26.3)),
                 ('Sol', (-46.8, -45.6), (-8, 12)), ('Sağ', (45.6, 46.8), (-10, 10))):
    kutu(ad+' merkezleme dili', x, y, ('birlesim-1.5', 'birlesim+0.5'), 'join', G)
for i, (x, y) in enumerate(((-18.73, 15.23), (-11.38, 8.62)), 1):
    sil(f'Kart düğmesi deliği {i}', x, y, ('birlesim-1', 'plaka_ust+1'), '2.5', 'cut', G)
for i, (a, b) in enumerate(V4, 1):
    sil(f'Plaka pilot deliği {i}', f'{a}*vida_x', f'{b}*vida_y', ('birlesim-1', '17.2'), '1.7', 'cut', G)

# ------------------------------------------------ 4) tuş başlıkları
for i in range(3):
    par(f'Tus_basligi_{i+1}'); G = f'Tus_basligi_{i+1}'
    X = f'(tus_x+{i}*tus_adim)'; x0 = -34.05+19.05*i
    e = lambda w: ((f'{X}-({w})/2', f'{X}+({w})/2'), (f'tus_y-({w})/2', f'tus_y+({w})/2'))
    yuvarlak(f'Başlık dışı {i+1}', *e('kapak_en'), '2.5', ('kapak_alt', 'kapak_ust'), 'new', G, '-12 deg')
    k('solid.fillet', edges=[[x0, -14-(9-7.2*math.tan(math.radians(12))), 27.4]], radius='0.8', name=f'Başlık üst kenarı {i+1}')
    yuvarlak(f'Başlık içi {i+1}', *e('15.8'), '1.4', ('kapak_alt', '25.9'), 'cut', G, '-12 deg')
    sil(f'Artı göbeği {i+1}', X, 'tus_y', ('21.9', '26'), '5.6', 'join', G)
    kutu(f'Artı yuvası X {i+1}', (X+'-2.05', X+'+2.05'), ('tus_y-0.7', 'tus_y+0.7'), ('21', '25.5'), 'cut', G)
    kutu(f'Artı yuvası Y {i+1}', (X+'-0.6', X+'+0.6'), ('tus_y-2.05', 'tus_y+2.05'), ('21', '25.5'), 'cut', G)

# ------------------------------------------------ 5) kadran
par('Kadran'); G = 'Kadran'
sil('Kadran gövdesi', 'enk_x', 'enk_y', ('kadran_alt', 'kadran_ust'), 'kadran_cap', 'new', G)
k('solid.fillet', edges=[[30, -13, 32]], radius='1.5', name='Kadran üst kenarı')
k('sketch.create', plane='XY', offset='kadran_alt', name='Tırtıl taslağı')
k('sketch.circle.center', center=[44.4, 1], radius=1.1); k('sketch.finish')
k('solid.extrude', sketch='Tırtıl taslağı', distance='kadran_ust-kadran_alt', operation='cut', targets=[G], name='Tırtıl')
k('solid.pattern.circular', features=['Tırtıl'], axis=dict(origin=['enk_x', 'enk_y', 0], dir=[0, 0, 1]), count=24, name='Tırtıllar')
sil('Boyun boşluğu', 'enk_x', 'enk_y', ('kadran_alt-1', '22.7'), '10', 'cut', G)
sil('Yuvarlak mil girişi', 'enk_x', 'enk_y', ('22.5', '23.1'), '6.1', 'cut', G)
r, d, q = 3.05, 1.55, math.sqrt(.5); y = math.sqrt(r*r-d*d)          # D yüzünün dış normali (+1, −1, 0)
a = [30+q*(d+y), 1+q*(-d+y)]; b = [30+q*(d-y), 1+q*(-d-y)]; t = [30-q*r, 1+q*r]
k('sketch.create', plane='XY', offset='23', name='D mil taslağı')
k('sketch.arc.three_point', start=a, end=b, through=t); k('sketch.line', points=[a, b]); k('sketch.finish')
k('solid.extrude', sketch='D mil taslağı', distance='29.6-23', operation='cut', targets=[G], name='D mil yuvası')
k('solid.cylinder', base=[30+q*.5, 1-q*.5, 27], axis=[q, -q, 0], diameter='2.5', height='15', operation='cut', targets=[G], name='Setskur deliği')

# ------------------------------------------------ 6) bağlantı elemanları (dişler sadeleştirildi)
for i, (a, b) in enumerate(V4, 1):
    par(f'Vida_M2x6_{i}'); G = f'Vida_M2x6_{i}'; x, y = f'enk_x+{a}*10.16', f'enk_y+{b}*10.16'
    sil(G+' baş', x, y, ('enk_alt+1.57', 'enk_alt+3.17'), '4', 'new', G); sil(G+' gövde', x, y, ('enk_alt+1.57-6', 'enk_alt+2'), '2', 'join', G)
for i, (a, b) in enumerate(V4, 1):
    par(f'Vida_M2x10_{i}'); G = f'Vida_M2x10_{i}'; x, y = f'{a}*vida_x', f'{b}*vida_y'
    sil(G+' baş', x, y, ('5.2', '6.8'), '4', 'new', G); sil(G+' gövde', x, y, ('6.5', '16.8'), '2', 'join', G)
par('Setskur_M3x8'); k('solid.cylinder', base=[30+q*1.5, 1-q*1.5, 27], axis=[q, -q, 0], diameter='3', height='8', operation='new', name='Setskur', body_name='Setskur_M3x8')
for i, (a, b) in enumerate(V4, 1):
    par(f'Kaymaz_ayak_{i}'); sil(f'Ayak {i}', a*37, b*18, ('0', '1.6'), '10', 'new', f'Kaymaz_ayak_{i}')
k('component.activate', component='root')

for c, renk in {'Alt_govde': '#26303d', 'Ust_plaka': '#3c4a5c', 'Kadran': '#b7ff3c', 'Tus_basligi_1': '#e8eef5',
                'Tus_basligi_2': '#e8eef5', 'Tus_basligi_3': '#e8eef5'}.items(): k('appearance.assign', components=[c], color=renk)
for i in range(1, 5):
    for c, renk in ((f'Vida_M2x6_{i}', '#9aa3ad'), (f'Vida_M2x10_{i}', '#9aa3ad'), (f'Kaymaz_ayak_{i}', '#15181c')): k('appearance.assign', components=[c], color=renk)
r = s.arac('inspect_design', measure=False, sketches=False, timeline='summary', bodies='names', joints=False)
print('uyarı/hata:', [f for f in r['timeline'] if f.get('error') or f.get('warning')])
k('file.export_step', path=P('Kumanda.step'))
s.arac('save', path=P('Kumanda.sc'))
s.kapat(); print('bitti')
