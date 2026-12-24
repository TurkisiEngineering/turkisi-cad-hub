"""Burc kurgusunun 2B malzemeleri. python burc_malzeme.py <03-burc> <cikti>
Makine pikselleri degismez: kareler 16:9 olsun diye yalniz yanlara bulanik fon eklenir."""
import sys, os, csv, math
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
K, O = sys.argv[1:3]
F = lambda b, ad='bahnschrift.ttf': ImageFont.truetype('C:/Windows/Fonts/'+ad, b)
R = [{k.lstrip('\ufeff'): float(v.replace(',', '.')) for k, v in r.items()} for r in csv.DictReader(open(K+'/hareket.csv', encoding='utf-8-sig'), delimiter=';')]
S = [('TABLA','Tabla (°)'),('ROBOT','Robot kolu (°)'),('PRES','Pres inişi (mm)'),('TAHLİYE','Tahliye kaldırıcısı (mm)')]
def genis(yol, cikti, W, H, tuy):
    if os.path.exists(cikti): return
    im = Image.open(yol).convert('RGB'); w = round(im.width*H/im.height); im = im.resize((w, H), Image.LANCZOS) if im.height != H else im
    a = np.asarray(im).astype(np.float32); x0 = (W-w)//2; k = 24
    sol, sag = a[:, :k].mean(1), a[:, -k:].mean(1)            # kenar rengi satir satir uzatilir
    def yumusat(c): c = np.pad(c, ((40,40),(0,0)), 'edge'); return np.stack([np.convolve(c[:,i], np.ones(81)/81, 'valid') for i in range(3)], 1)
    out = np.empty((H, W, 3), np.float32); out[:, :W//2] = yumusat(sol)[:, None]; out[:, W//2:] = yumusat(sag)[:, None]
    m = np.clip(np.minimum(np.arange(w), np.arange(w)[::-1])/tuy, 0, 1); m = (m*m*(3-2*m))[None, :, None]
    out[:, x0:x0+w] = out[:, x0:x0+w]*(1-m)+a*m
    out += np.random.default_rng(1).normal(0, .6, out.shape)
    Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).save(cikti, compress_level=2)
def serit(i):
    """hareket.csv'den kam zamanlama seridi; imlec ana milin gercek acisinda"""
    r = R[i-1]; ss = 2; im = Image.new('RGBA', (1920*ss, 1080*ss), (0,0,0,0)); d = ImageDraw.Draw(im); q = lambda *p: [v*ss for v in p]
    X0, X1, Y0, h = 330, 1800, 868, 38
    g = Image.new('L', (1, 1080), 0); g.putdata([int(225*min(1, max(0, (y-745)/110))) for y in range(1080)]); im.paste((8,12,18,255), (0,0), g.resize(im.size)); d = ImageDraw.Draw(im)
    x = X0+(X1-X0)*r['Ana mil (°)']/360
    for k, (ad, sut) in enumerate(S):
        v = np.array([t[sut] for t in R]); v = (v-v.min())/(v.max()-v.min()); y = Y0+k*h+30; pts = [((X0+(X1-X0)*j/120)*ss, (y-24*v[j])*ss) for j in range(121)]
        d.line(pts, fill=(150,165,182,120), width=2*ss, joint='curve'); d.line(pts[:i], fill=(255,112,38,255), width=3*ss, joint='curve') if i > 1 else None
        hareketli = abs(R[min(120,i)][sut]-R[max(0,i-2)][sut]) > .02
        d.text(q(X0-24, y-10), ad, font=F(21*ss), fill=(255,140,70,255) if hareketli else (190,200,212,255), anchor='rm'); d.ellipse(q(x-5, y-24*v[i-1]-5, x+5, y-24*v[i-1]+5), fill=(255,236,220,255))
    d.line(q(x, Y0-4, x, Y0+4*h), fill=(255,255,255,150), width=ss)
    c = (120, 940); d.ellipse(q(c[0]-50, c[1]-50, c[0]+50, c[1]+50), outline=(120,135,152,255), width=3*ss); a = math.radians(r['Ana mil (°)'])
    if i > 1: d.arc(q(c[0]-50, c[1]-50, c[0]+50, c[1]+50), -90, -90+r['Ana mil (°)'], fill=(255,112,38,255), width=6*ss)
    d.line(q(*c, c[0]+40*math.sin(a), c[1]-40*math.cos(a)), fill=(255,236,220,255), width=4*ss); d.text(q(c[0], 1018), f"ANA MİL {r['Ana mil (°)']:.0f}°", font=F(21*ss), fill=(235,240,246,255), anchor='mm')
    ol = [(41,52,'Tabla bir istasyon ilerledi: 60°'),(56,66,'Robot parçayı bıraktı'),(85,88,'Pres 35 mm aşağıda'),(89,100,'Tahliye edilen parça olukta'),(112,121,'Her istasyonda farklı parça. Tabla bir adım ileride.')]
    for a0, a1, t in ol:
        if a0 <= i <= a1: d.text(q(X0, 838), t, font=F(34*ss), fill=(255,255,255,255), anchor='lm')
    im.resize((1920,1080), Image.LANCZOS).save(f'{O}/serit/{i:04d}.png', compress_level=2)
def kenar(i):
    """urun.png govdesinin on kenarlarini izleyen isik (genis urun kadraji koordinati)"""
    s = 1620/1932; P = [(163*s+630, 403*s), (1153*s+630, 633*s), (1769*s+630, 322*s)]; L = [math.dist(P[0],P[1]), math.dist(P[1],P[2])]
    u = i/14*1.25*sum(L); X = []
    for t in np.linspace(max(0,u-520), min(sum(L),u), 160):
        a, b, v = (P[0],P[1],t/L[0]) if t < L[0] else (P[1],P[2],(t-L[0])/L[1]); X.append((a[0]+(b[0]-a[0])*v, a[1]+(b[1]-a[1])*v, 1-(u-t)/520))
    im = Image.new('RGB', (2880,1620)); d = ImageDraw.Draw(im)
    for x, y, g in X: r = 2+3*g; d.ellipse((x-r,y-r,x+r,y+r), fill=tuple(int(c*g*g) for c in (255,214,170)))
    k = im.resize((720,405)).filter(ImageFilter.GaussianBlur(7)).resize((2880,1620)); Image.fromarray(np.clip(np.asarray(im).astype(int)+np.asarray(k).astype(int)*3, 0, 255).astype(np.uint8)).save(f'{O}/kenar/{i:04d}.png', compress_level=2)
def bant(i):
    y, x = np.mgrid[0:540, 0:960]; p = (x+.36*y)/960-(-.25+1.75*(i-1)/9); g = np.exp(-(p/.012)**2)*1.0+np.exp(-(p/.10)**2)*.62*math.exp(-((i-5.5)/3.2)**2)*1.3
    Image.fromarray(np.clip(g[...,None]*np.array([255,205,160]), 0, 255).astype(np.uint8)).resize((1920,1080), Image.BICUBIC).save(f'{O}/bant/{i:04d}.png', compress_level=2)
def etiket():
    im = Image.new('RGBA', (1920,1080), (0,0,0,0)); d = ImageDraw.Draw(im); d.line((120,930,120,1004), fill=(255,112,38,255), width=6); d.text((146,948), 'Tek motor', font=F(50), fill=(255,255,255,255), anchor='lm'); d.text((146,993), 'Bir ana mil, altı istasyon', font=F(28), fill=(205,214,224,255), anchor='lm'); im.save(O+'/etiket.png')
def is_(a): return globals()[a[0]](*a[1:])
if __name__ == '__main__':
    assert len(R) == 121 and abs(R[40]['Tabla (°)']-60) < .01 and abs(R[84]['Pres inişi (mm)']-35) < .01 and R[120]['Tabla (°)'] == 60
    print('CSV 41:', R[40]['Tabla (°)'], '56:', R[55]['Ana mil (°)'], '85:', R[84]['Pres inişi (mm)'], '89:', R[88]['Tahliye kaldırıcısı (mm)'])
    for k in ('kareler_16x9','serit','kenar','bant'): os.makedirs(f'{O}/{k}', exist_ok=True)
    J = [('genis', f'{K}/frames/{i:04d}.png', f'{O}/kareler_16x9/{i:04d}.png', 1920, 1080, 110) for i in range(1,122)]+[('genis', K+'/urun.png', O+'/urun_16x9.png', 2880, 1620, 90), ('genis', K+'/patlatma.png', O+'/patlatma_16x9.png', 3640, 2048, 200)]
    J += [('serit', i) for i in range(1,122)]+[('kenar', i) for i in range(1,15)]+[('bant', i) for i in range(1,11)]+[('etiket',)]
    with ProcessPoolExecutor(6) as p: list(p.map(is_, J))
    print('TAMAM', len(J))
