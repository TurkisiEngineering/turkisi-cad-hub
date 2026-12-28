"""D29. Mikroörnek için seçici çekme ve A5 dönüşünde kayma eşiği.
Üretim komutu ../.venv/Scripts/python.exe -B -X utf8 src/grains.py
"""
from pathlib import Path
import itertools as it
import json
import numpy as np
from scipy.spatial.transform import Rotation

root=Path(__file__).resolve().parents[1]
arm=json.loads((root/'sim/arm.json').read_text('utf8'))
cad=json.loads((root/'cad/scene.json').read_text('utf8'))
tip=next(p for p in cad['parts'] if p['name']=='Merkezleme ucu')
assert tip['group']=='A5' and tip['mat']=='steel' and cad['shapes'][tip['id']]==['cyl',2,0,4.]
frames=arm['frames']
t=np.array([f['t'] for f in frames])
q=np.array([f['q'] for f in frames])
ref=np.array([f['tip'] for f in frames])
T=np.repeat(np.eye(4)[None],len(t),axis=0)
for j in range(5):
    spec=cad['joints']['A'+str(j+1)]
    R=Rotation.from_rotvec(np.radians(q[:,j]-q[0,j])[:,None]*spec['axis']).as_matrix()
    J=np.repeat(np.eye(4)[None],len(t),axis=0)
    J[:,:3,:3]=R
    J[:,:3,3]=spec['p']-R@spec['p']
    T=T@J
T=T@tip['T']
n=T[:,:3,2]
x=T[:,:3,3]+2*n
rock=np.array(arm['rock'])
gap=np.linalg.norm(x-rock[:3],axis=1)-rock[-1]
err=max(np.linalg.norm(x-ref,axis=1))
ids=np.flatnonzero(abs(gap)<1.e-5)
assert len(frames)==361 and np.array_equal(ids,np.arange(158,203))
assert err<1.e-5 and min(gap)>-1.e-5 and np.linalg.norm(x[158]-arm['target'])<1.e-5
assert np.linalg.norm(n[158]-(rock[:3]-x[158])/rock[3])<1.e-6
first=205
assert gap[first]>.20
ang=np.arange(24)*np.pi/12
offset=np.vstack((np.zeros((1,2)),1.8*np.stack((np.cos(ang),np.sin(ang)),axis=-1)))
xy=x[:,None,:]+offset@T[:,:3,:2].transpose(0,2,1)
rho=3000.
sf=2.
def motion(d_um):
    p=(xy+n[:,None,:]*d_um*.0005)*.001
    acc=np.diff(p,n=2,axis=0)/(300/360)**2
    acc=np.pad(acc,((1,1),(0,0),(0,0)),mode='edge')
    return acc, (np.linalg.norm(p[first:]*1000-rock[:3],axis=2)-rock[3]-d_um*.0005).min()

def mass(d_um):return rho*np.pi*(d_um*1.e-6)**3/6
def required(acc,g,mu,jitter):
    # b points away from the supporting face. Contact preload is m(a_B - b_n).
    b=np.array([0.,0.,-g])-acc
    bn=(b*n[:,None,:]).sum(axis=2)
    bt=np.linalg.norm(b-bn[:,:,None]*n[:,None,:],axis=2)
    req=np.maximum(0,bn+bt/mu+jitter*np.sqrt(1+mu**-2))
    return req

rows=[]; pull=[]
for d in (20,100,200):
    acc,clearance=motion(d)
    assert clearance>0
    for env,g in [('Mars',3.71),('Dünya',9.80665)]:
        for mu,j in it.product((.2,.4,.6),(0.,1.,5.,20.)):
            req=required(acc,g,mu,j)
            ret=req[first:]
            k,l=np.unravel_index(np.argmax(ret),ret.shape)
            a=ret[k,l]
            rows.append(dict(body=env,d_um=d,mu=mu,extra_m_s2=j,minimum_m_s2=a,
              minimum_nN=a*mass(d)*1.e9,design_m_s2=a*sf,design_nN=a*mass(d)*sf*1.e9,
              critical_t_s=t[k+first],point=int(l),min_rock_gap_mm=clearance,
              spin_only_m_s2=req[158:203].max()))
        for adhesion in [0.,10.,100.,500.]:
            # Normal lift condition, ignoring sideways rolling of the grain.
            req=g*(-n[first,2])+adhesion*1e-9/mass(d)
            pull.append(dict(body=env,d_um=d,adhesion_nN=adhesion,minimum_m_s2=req,
                              design_nN=sf*req*mass(d)*1.e9,design_m_s2=sf*req))
def sel(rows,**kwargs):
    return next(r for r in rows if all(r[k]==v for k,v in kwargs.items()))
def ret(env='Mars',j=0.,mu=.4):
    return sel(rows,body=env,d_um=200,mu=mu,extra_m_s2=j)
def pick(adh,d=200):
    return sel(pull,body='Mars',d_um=d,adhesion_nN=adh)

grid=[]
for s,Bp in it.product((0.,.1,.5,1.,5.),(1.,5.,10.,20.,50.)):
    grid.append(dict(sigma_A_m2_kg=s,gradient_T_m=Bp,a_mag_m_s2=s*Bp,
                 retention_only=bool(s*Bp>=ret()['design_m_s2']),
                 combined_100nN=bool(s*Bp>=max(ret()['design_m_s2'],pick(100)['design_m_s2']))))
peak=np.max(np.linalg.norm(acc[first:],axis=2))
u=np.argmax(required(acc,3.71,.4,0.)[first:].max(axis=1))+first
assert ret()['critical_t_s']==t[u]
assert all(ret(j=a)['minimum_nN']<ret(j=b)['minimum_nN'] for a,b in [(0,1),(1,5),(5,20)])
assert ret('Dünya')['minimum_m_s2']>ret()['minimum_m_s2']
assert pick(100,20)['minimum_m_s2']>pick(100,200)['minimum_m_s2']
assert not any(a['retention_only'] for a in grid if a['sigma_A_m2_kg']==0)
result=dict(status='Parametric screen only. No field, grain or collection efficiency measurements.',
 part=tip['id'],geometry_error_mm=err,body_point_mm=x[158].tolist(),
 world_point_mm=(x[158]+[5000,0,0]).tolist(),outward_normal=n[158].tolist(),
 contact_frames=[158,202],contact_times_s=t[[158,202]].tolist(),retention_start_s=t[first],
 retention_start_film_s=62+11*t[first]/300,first_gap_mm=gap[first],
 max_return_acceleration_m_s2=peak,density_kg_m3=rho,design_factor=sf,
 retention=rows,pickup=pull,field_screen_200um_mars_mu04=grid,
 history=[dict(t_s=t[i],gap_mm=gap[i],tip_mm=x[i].tolist(),normal=n[i].tolist(),
   max_acc_m_s2=np.linalg.norm(acc[i],axis=1).max(),
   retention_min_m_s2=float(a) if i>=first else None)
   for i,a in enumerate(required(acc,3.71,.4,0.).max(axis=1))])
(root/'sim/grains.json').write_text(json.dumps(result,ensure_ascii=False,indent=1,allow_nan=False),'utf8')
def fmt(z,d=3):return f'{z:.{d}f}'.replace('.',',')
def vec(a):return ' / '.join(fmt(i) for i in a)
def line(a):
    return '| '+' | '.join([a['body']]+[fmt(a[k],2) for k in ('mu','extra_m_s2','minimum_m_s2','minimum_nN','design_m_s2','design_nN')])+' |'
table='\n'.join(line(a) for a in [ret(mu=.2),ret(),ret(mu=.6),ret(j=1),ret(j=5),ret(j=20),ret('Dünya')])
text=f"""# D29 · Manyetik mikroörnek için kuvvet eşiği

**Öneri.** Kılavuz köprüsü yerindeyken merkezleme ucunun düz yüzünü seçici bir toz toplayıcısı olarak kullanmak. Bu başlıkla içi boş oyucudan tam karot alınamaz. {tip['id']} kodlu 4 mm çaplı, 4 mm uzunluklu 17-4 PH çelik pimin önceden mıknatıslandığı varsayıldı. Malzeme kodu tek başına kalıcı alanı veya alan gradyanını belirlemez. CAD değişmedi. Uçta kalan malzeme yalnızca kısa süreli, açıkta taşınan manyetik bir alt örnektir. Kapsülleme ve iç laboratuvara aktarım bu hesaba dahil değildir.

## CAD ile hareketin eşleştirilmesi

Beş seri mafsal için gerçek pivotlar ve eksenler `cad/scene.json` dosyasından alındı. Yüz merkezini parça ekseninde 2 mm ilerleterek `sim/arm.json` içindeki 361 duruşta yeniden hesapladık. En büyük konum farkı {fmt(err,8)} mm. İlk ve son temas, sıfır tabanlı 158 ve 202. kayıtlar arasında, {fmt(t[158])}–{fmt(t[202])} s aralığında gerçekleşir. Küresel kaya yarıçapı 205 mm'dir.

| Koordinat | X / Y / Z |
|---|---|
| Araç referansında temas, mm | {vec(x[158])} |
| Film sahnesinde temas, mm | {vec(x[158]+[5000,0,0])} |
| Uçtan kayaya birim normal | {vec(n[158])} |
| Kaya merkezi, araç referansı, mm | {vec(rock[:3])} |

A5 temas sırasında 0° → 165° → 0° hareket eder. Bu bir bilek taramasıdır. Basınç altında ezilme ve tane yuvarlanmasını modellemedik. Bu yüzden tanelerin geri çekilmenin başında, yüz ile kaya arasında {fmt(gap[first])} mm açıklık olduğunda bağlandığı varsayıldı. Başlangıç kaydı 205, kol zamanı {fmt(t[first])} s ve film zamanı {fmt(62+11*t[first]/300)} s. 300 saniye süren fiziksel hareket filmde 11 saniyeye sıkıştırılmıştır. Film ivmesi hesaba alınmadı. Kolun 0,5 kg taşıma yükü senaryosu, toplanmış numunenin kütlesi olarak kullanılamaz.

## Uçta tutma

Uç yüzünde merkez ve 1,8 mm yarıçaplı çember üzerinde 24 konum örneklendi. Her tanenin merkezi yüzeyden yarıçapı kadar dışarıdadır. Konumların 5/6 s aralıklı ikinci farkı, yön değiştirme ve dönme etkilerini içerir. Sınır noktalarında komşu ikinci fark kullanıldı. Dönüşteki en yüksek tanecik merkezi ivmesi {fmt(peak,5)} m/s² çıktı. Bu örnekleme hızlı titreşimleri çözmez.

Uçtan dışarı birim normal **n**, etkin ivme **b = g − a**, normal bileşen bₙ = b · n ve teğetsel büyüklük bₜ = ‖b − bₙn‖ olsun. Manyetik ivme yüzeye doğrudur. Normal tepki m(aᴮ − bₙ) olur. Coulomb kayma koşulu için **aᴮ ≥ en büyük(0, bₙ + bₜ/μ)** gerekir. Yönü belirsiz ek ivmenin büyüklüğü en fazla j ise sağ tarafta bₙ + bₜ/μ terimine j√(1 + 1/μ²) eklenir. Bu ifade her yöndeki ek ivme için üst sınır verir. Hesap yuvarlanma momentini, darbeyle sıçramayı, parçacıklar arası yük aktarımını, gaz sürüklemesini ve elektrostatik etkileri içermez.

Tabloda tane çapı 200 µm, yoğunluk 3.000 kg/m³ ve tane başına kütle {fmt(mass(200)*1.e9)} µg varsayıldı. Her satır, çekilmeden katlanma sonuna kadar 25 konumdaki en zor anı gösterir. Son iki sütun, ön eleme için seçilen 2 kat yük katsayısını içerir. Bunlar hesaplanan gereksinimlerdir. Gerçek mıknatısın kuvveti ölçülmedi.

| Ortam | μ | j, m/s² | En az m/s² | En az nN | 2× m/s² | 2× nN |
|---|---:|---:|---:|---:|---:|---:|
{table}

Mars'ta μ = 0,4 ve j = 0 için en yüksek gereksinim {fmt(t[u])} s anındadır. Temas sırasındaki bilek dönüşünde sırf yerçekimi ve atalet nedeniyle hesaplanan eşik {fmt(ret()['spin_only_m_s2'])} m/s² olur. Kayaya bastırılmış tozun kesme kuvveti ve ezilmesi bu sayıya dahil değildir.

## Yüzeyden ayırma

Alanla hizalı tek tanenin birim kütle başına manyetik momenti σ, tanedeki yerel normal alan gradyanı G ise **aᴮ ≈ σG**. Yataktan çekip koparmanın yalnızca normal yöndeki alt sınırı g cos(10°) + Fᵧ/m olarak alındı. Fᵧ zemine tutunma kuvvetidir. Her tanenin serbestçe ulaşılabilir olduğu varsayılır. 200 µm tanede 2 kat katsayıyla, Fᵧ = 0 için {fmt(pick(0)['design_m_s2'])} m/s², Fᵧ = 100 nN için {fmt(pick(100)['design_m_s2'])} m/s² gerekir. Aynı 100 nN değerini 20 µm taneye uygulamak {fmt(pick(100,20)['design_m_s2'])} m/s² verir. Bu karşılaştırma boyut duyarlılığını gösterir. Yapışmanın çaptan bağımsız kaldığına ilişkin ölçüm yoktur.

Örnek olarak σ = 0,5 A·m²/kg, G = 50 T/m seçilirse 25 m/s² elde edilir. Bu değerin bütün yörünge ve yakalama aralığında korunması şarttır. Mars, μ = 0,4, j = 0 ve 100 nN yatak kuvveti ile birleşik 2 kat eşik {fmt(max(pick(100)['design_m_s2'],ret()['design_m_s2']))} m/s² olur. j = 5 m/s² senaryosunda tutma gereksinimi 25 m/s²'yi geçer. σ = 0 olan tane için bu yöntem çekim sağlamaz. 25 alan ve mıknatıslanma çifti, 72 tutma senaryosu ve 24 kopma senaryosu `sim/grains.json` içindedir. Buradan toplanan miktar ya da başarı olasılığı çıkarılamaz.

## Görev deneyimi ve doğrulama

[NASA'nın Spirit ve Opportunity bilim yükü özeti](https://science.nasa.gov/mission/mars-exploration-rovers-spirit-and-opportunity/science-instruments/) dört ayrı mıknatısın kaya aşındırma takımına takıldığını açıklar. [Goetz ve çalışma arkadaşları, JGR Planets, 2008, §5–9 ve Ek E](https://agupubs.onlinelibrary.wiley.com/doi/full/10.1029/2006JE002819) güçlü RAT mıknatısındaki 1–2 mm birikim içinde en az 0,05 T alan ve 50 T/m gradyan bildirdi. Çalışmada samaryum-kobalt mıknatıslar kullanıldı. Bu değerler KIZILİZ çelik piminin performansına aktarılamaz. Aynı çalışmadaki birikimlerin farklı kayaç ve atmosfer tozlarıyla karışması, seçicilik ve kirlenme riski açısından önemlidir.

1. Montajdan sonra uç, çelik köprü ve çevresindeki geri dönüş yolları birlikte ölçülmeli. Üç eksenli manyetik alan haritası yüzeyden 0–1 mm aralıkta ve sıcaklık çevriminden sonra yeniden alınmalı. Her tane sınıfında σ(B,T), sürtünme ve kopma dağılımları ayrıca ölçülmeli.
2. Düşük basınçlı CO₂ haznesinde manyetik ve manyetik olmayan bilinen karışımlarla kör deney yapılmalı. Mıknatıslanmamış kontrol ucu ve temas etmeyen tanık yüzey kullanılmalı. Dünya'daki ağırlık farkı için uygun çekim koşullarında ek ölçüm gerekli.
3. Aynı A5 hareketi tekrarlanıp titreşim, durma darbesi ve rüzgâr altında tane kaybı mikroskop ve mikroterazi ile ölçülmeli. A5 yuvarlanma deneyi ve çevresel optiklere dökülme testi başarısızsa toplama modu devre dışı bırakılmalı.
4. Demir içeren takım aşınması yalancı pozitif oluşturabilir. Her temas öncesi ve sonrası boş alan görüntüsü, tanık yüzey ve uç aşınma kaydı tutulmalı. Temas öncesi kayanın Raman gözlemi bağımsız saklanmalı. Birikim, bütün kayaçtaki mineral oranını veya hidratasyon derecesini temsil etmez. Önceki numune giderilmeden yeni hedefe geçilirse karışım etiketi zorunlu tutulmalı.

Fiziksel ayırma, toplama verimi, örneğin uçta korunması, numuneyi geri bırakma ve bilimsel saflık henüz doğrulanmadı. Bu çalışma bir ön tasarım hesabıdır.
"""
(root/'rapor/grains.md').write_text(text,'utf8')
print('D29',err, gap[first],peak,ret(),pick(100),len(rows),len(pull),len(grid))
