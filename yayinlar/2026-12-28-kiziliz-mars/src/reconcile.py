"""D30. Kütle tahsisi, parça izleri, atalet ve profil duyarlılığı. R2 kökünden -B ile çalıştırılır."""
import csv,json,hashlib
from pathlib import Path
from collections import Counter
import numpy as np
from scipy.optimize import brentq
from terminal import inlet,run

R=Path(__file__).resolve().parents[1]
scene=(R/'cad/scene.json').read_bytes()
S=json.loads(scene); V=json.loads((R/'cad/volumes.json').read_text('utf8'))
G={'UAV'}
while True:
    new=G|{k for k,j in S['joints'].items() if j['parent'] in G}
    if new==G:break
    G=new
P=[(i,p) for i,p in enumerate(S['parts'],1) if p['sys']=='drone']
ground=Counter(p['group'] for i,p in P if p['group'] not in G)
assert len(P)==211 and ground=={'SHIELD':9,'BODY':14} and len(G)==17
# D11 modülleri, D17 hafifletme ve D19 iki motor, altı servo, iki güç sürücüsü.
# D25 ile aritmetik fark yalnızca dağıtılmamış tahsis olarak durur.
M={'Pala':(189,276),'Batarya':(360,360),'Motor':(260,260),'Mekanik':(100,100),'Tahrik arayüzü':(110,200),
   'Servo':(90,90),'Sürücü':(60,60),'Elektronik':(280,370),'İskelet':(310,400),
   'Panel':(180,180),'Isı ve kablo':(200,200),'Dağıtılmamış':(103.16,0)}
D={'Motor':'Motor stator yerleşimi|Çan tahrik zarfı','Servo':'Lineer servo zarfı',
   'Panel':'Panel adaptörü|Panel arkalığı|Merkez bağlantısı|Fotovoltaik dizi|Güneş hücresi|Akım toplayıcı',
   'Elektronik':'Isıl örtülü aviyonik kutusu|Akış kamerası|İrtifa optiği|Optik cam|Yan veri yolu',
   'İskelet':'Taşıma başlığı|Batarya alt plakası|Motor tablası|Hava aracı işaret şeridi|Isıl kilit bandı|Ayak kök pabucu|İniş ayağı|Kum pabucu|Elastik tampon|Yük hücresi'}
labels={n:k for k,names in D.items() for n in names.split('|')}
dens={'alu':2.7,'white':2.7,'black':2.7,'copper':2.7,'ti':4.43,'steel':7.8,'gold':1.42,'carbon':1.6,'blue':5.3,'cyan':2.2}
stations=np.array([(40,108,51,17),(108,223,84,15),(223,400,92,12),(400,556,76,10),(556,640,55,8)])
rows=[]
for i,p in P:
    g=p['group']
    if g not in G:continue
    n=p['name']; m=labels.get(n,'Mekanik')
    v=V[p['id']]/1000
    x,y,z=np.array(p['T'])[:3,3]
    w=v*dens[p['mat']]
    if n.startswith('Pala kesimi '):
        m='Pala'; a,b,c,_=stations[int(n[-1])-1]
        w=(b-a)*c
    rows.append([i,p['id'],g,n,m,x,y,z,v,w])
assert len(rows)==188
for m,z in [('Tahrik arayüzü',440.),('Batarya',380.),('Sürücü',430.),('Isı ve kablo',403.5),('Dağıtılmamış',403.5)]:
    rows.append([0,'','UAV','Sanal tahsis',m,0.,0.,z,0.,1.])
counts=Counter(row[4] for row in rows)
assert set(counts)==set(M)
for m,budget in M.items():
    group=[r for r in rows if r[4]==m]
    den=sum(r[9] for r in group)
    for r in group:r.extend(np.array(budget)*r[9]/den)
    assert np.allclose(np.sum([r[-2:] for r in group],axis=0),budget)
mass=np.array([r[-2:] for r in rows])
coords=np.array([r[5:8] for r in rows])
total=mass.sum(axis=0)/1000
cg=mass.T@coords/(1000*total[:,None])
assert np.allclose(total,[2.24216,2.496])
Rover=831.41-2.41+total
ref=np.array([0.,0.,820.])
rcg=ref+(total[:,None]*(cg-ref)-2.41*(np.array([0.,0.,460.])-ref))/Rover[:,None]
fold=rcg-np.array([23*630,0.,23*630])/Rover[:,None]
freed=(Rover[:,None]*rcg-total[:,None]*cg-7*np.array([0.,0.,265.]))/(Rover[:,None]-7-total[:,None])
assert np.allclose(freed[0],freed[1])
vol={m:sum(r[8] for r in rows if r[4]==m) for m in M}
with (R/'sim/reconcile.csv').open('w',encoding='utf-8-sig',newline='') as f:
    out=csv.writer(f); out.writerow('scene_index_1 shape group name module x_mm y_mm z_mm envelope_cm3 within_module_weight D25_g D30_g'.split())
    out.writerows([list(r[:5])+[round(z,10) for z in r[5:]] for r in rows])

# D25 yörüngesi, D23 palası ve bağımsız yeniden çözüm. Değişen ataleti de hesaba kat.
r,c,b,dr=np.array([(a+(d-a)*(i+.5)/40,ch,beta,(d-a)/40) for a,d,ch,beta in stations for i in range(40)]).T
r,c,dr=r/1000,c/1000,dr/1000
om=2600*np.pi/30
flight=json.loads((R/'sim/flight.json').read_text('utf8'))['frames']
xyz=np.array([[p[a] for a in 'xyz'] for p in flight])[250:1001]
assert len(xyz)==751
v=np.gradient(xyz,.04,axis=0)
a=np.gradient(v,.04,axis=0)+[0,0,3.71]
def sortie(m,blade,rho=.0185,duration=10.):
    def aero(T,theta,vz=0):
        w=vz/2+np.sqrt((vz/2)**2+np.asarray(T)/(2*rho*np.pi*.64**2))
        phi=np.arctan2(w[...,None],om*r)
        cl=np.clip(5.1*(np.radians(b+2+np.asarray(theta)[...,None])-phi),-.9,.9)
        cd=.045+.05*cl**2
        f=2*rho*((om*r)**2+w[...,None]**2)*c*dr
        return (f*(cl*np.cos(phi)-cd*np.sin(phi))).sum(-1),1.14*(om*r*f*(cl*np.sin(phi)+cd*np.cos(phi))).sum(-1)
    Tmax=brentq(lambda t:aero(t,3)[0]-t,0,30)
    drag=.5*rho*.075*np.linalg.norm(v,axis=1)[:,None]*v
    def demand(kg):return np.linalg.norm(kg*a+drag,axis=1)
    T=demand(m)
    # Aynı +3° sınırını her düşey hızda yeniden çöz. Yerde devirlenme ve duruş hariç.
    lo=np.zeros_like(T); hi=np.full_like(T,30.)
    for _ in range(40):
        mid=(hi+lo)/2
        low=aero(mid,3,v[:,2])[0]>mid
        lo,hi=np.where(low,mid,lo),np.where(low,hi,mid)
    available=(hi+lo)/2
    assert np.max(np.abs(aero(available,3,v[:,2])[0]-available))<1e-8
    worst=int(np.argmin(available/T))
    limit=brentq(lambda kg:(available/demand(kg)).min()-1.2,1.,4.)
    assert abs((available/demand(limit)).min()-1.2)<1e-8
    lo,hi=-6,8
    for _ in range(28):
        theta=(lo+hi)/2
        less=aero(T,theta,v[:,2])[0]<T
        lo,hi=np.where(less,theta,lo),np.where(less,hi,theta)
    power=aero(T,theta,v[:,2])[1]/.86+25
    hover=brentq(lambda q:aero(m*3.71,q)[0]-m*3.71,-6,8)
    P=aero(m*3.71,hover)[1]
    s=np.linspace(0,1,2001); f=s**3*(10-15*s+6*s*s)
    J=blade*(r*r*c*dr).sum()/(c*dr).sum()
    rise=(P*f**3+J*om**2*f*30*s*s*(1-s)**2/duration)/.86+25
    down=P*f**3/.86+25
    E=(np.trapezoid(power,dx=.04)+np.trapezoid(rise,s)*duration+np.trapezoid(down,s)*4)/3600
    return dict(hover_pct=100*(Tmax/(m*3.71)-1),peak_force_pct=100*(Tmax/T.max()-1),peak_W=max(power.max(),rise.max()),
                energy125_Wh=1.25*E,peak_pitch_deg=theta.max(),J=J,tmax_N=Tmax,
                rotary_torque_Nm=P/(2*om),in_air_samples=len(T),
                axial_margin_pct=100*(available[worst]/T[worst]-1),min_margin_t_s=duration+worst/25,
                available_at_min_N=available[worst],demand_at_min_N=T[worst],limit20_kg=limit,
                static_limit20_kg=brentq(lambda mm:demand(mm).max()-Tmax/1.2,1.,4.))
cases=[]
for i,Mt in enumerate(total):
    _,_,landing=run(*inlet(.016),m=Rover[i],dry=590.37)
    cases.append(dict(mass_kg=Mt,rover_kg=Rover[i],uav_cg_mm=cg[i].tolist(),rover_cg_mm=rcg[i].tolist(),
                      folded_cg_mm=fold[i].tolist(),released_cg_mm=freed[i].tolist(),landing=landing,
                      air=sortie(Mt,M['Pala'][i]/1000),air16=sortie(Mt,M['Pala'][i]/1000,.016)))
assert abs(cases[0]['air']['peak_W']-465.04)<.1 and abs(cases[0]['air']['energy125_Wh']-4.596)<.002
assert abs(cases[0]['air']['axial_margin_pct']-22.555)<.001 and abs(cases[1]['air']['axial_margin_pct']-10.091)<.001
assert abs(cases[0]['air']['limit20_kg']-2.28990)<1e-5 and cases[0]['air']['limit20_kg']<cases[0]['air']['static_limit20_kg']
slow=sortie(total[1],.276,duration=14)
_,_,L=run(*inlet(.016))
proof=dict(cad_sha256=hashlib.sha256(scene).hexdigest(),instances=len(rows)-5,modules=M,vol_cm3=vol,
           ground_counts=ground,profiles=cases,slow=slow,baseline=L)
(R/'kontrol/reconcile.json').write_text(json.dumps(proof,indent=2,ensure_ascii=False),'utf8')
for i,k in enumerate(cases): print(i,cg[i],rcg[i],fold[i],k['air'],k['landing']['fuel_left'],k['air16'])
print('D30 14 s',slow,vol)
def fmt(x,n=2):return f'{x:.{n}f}'.replace('.',',')
def pt(p):return ' / '.join(fmt(x,3) if abs(x)>.0005 else '0' for x in p)
def pair(key,sub='air',n=2):return ' | '.join(fmt(case[sub][key],n) for case in cases)
table='\n'.join(f"| {m} | {sum(r[4]==m and r[0]>0 for r in rows)} | {fmt(v[0])} | {fmt(v[1])} |" for m,v in M.items())
edl='\n'.join(f"| {lbl} | {fmt(Rover[i],5)} | {pt(rcg[i])} | {pt(fold[i])} | {fmt(cases[i]['landing']['fuel_left'],3)} |" for i,lbl in enumerate(['Hafif','Nominal']))
report=f"""# D30 · R2 kütle ve yerleşim incelemesi

**Serbest uçuş kilidi korunmalı.** [D25’in](flight.md) hafif adayı 2,24216 kg. Güncellenmiş çalışma tahmini 2,496 kg. Aynı 44 saniyelik turda bu tahmin hem 530 W güç hem 5,14 Wh enerji sınırını aşıyor. 18,5 g/m³ koşulunda düşey hızın etkisiyle birlikte uçuş boyunca en az %20 itki fazlası için üst sınır **{fmt(cases[0]['air']['limit20_kg'],5)} kg**. Bu sınır yalnızca D25 yörüngesine ve rotor modeline ait. Hiçbir satır tartım sonucu değil.

## 211 CAD bileşeninin hesabı

UAV ve 16 alt grubundaki 188 parça uçuyor. 9 kalkan parçası yüzeyde, 14 bağlantı parçası gezicide kalıyor. D11'deki 7 ve 13 kg tutucu sistemi tahsisleri uçan araca eklenmedi.

| Modül | CAD adedi | Hafif, g | Nominal, g |
|---|---:|---:|---:|
{table}
| **Toplam** | **188** | **{fmt(total[0]*1000)}** | **{fmt(total[1]*1000)}** |

[D11](budgets.md) nominal bileşenlerinin yuvarlak gram değerleri 2.406 g ediyor. [D17](review_mass.md) 2.410 g başlangıç değerinden 87 g pala, 90 g gövde ve 90 g elektronik tasarrufu öngörüyor. [D23](r2sortie.md) bağımsız kafa zarfı için 99,16 g ekliyor. Oysa [D19](pitch.md) zarfına motor ve servo da dahil. Yeni kafa eskisinin yerini aldı. Bu nedenle hafif senaryoda 620 g tahrik tahsisinin içine servo da yerleştirildi. D25 ile karşılaştırma için 99,16 g ve 4 g yuvarlama farkı dağıtılmamış 103,16 g olarak kütle merkezine dahil edildi. Bu tutar yeni donanımın ölçülen artışı ya da kullanılabilir boş kapasite sayılamaz.

Nominal senaryoda eski tahrik ve kafa için D11'in 620 g değeri korunup ayrıca altı servoya D19'dan 90 g ayrıldı. Varsayım, eski sabit hatveli düzenin bu servoları içermediğidir. Eski tahrik tahsisinin içinde servo zaten kapsanıyorsa 2,406 kg çıkar. İki senaryoda da D19’un motor, kafa, servo ve sürücü dağılımı izleniyor. Tahrik arayüzü satırı bu modüllerden sonra kalan tahrik tutarıdır. Tasarıma özgü destek, soğutma ve uç bağlantıları için konum varsayımıdır.

[Parça kaydı](../sim/reconcile.csv) sahne sırası, kimlik, koordinatlar, hacim ve her iki tahsisi içerir. Pala kütleleri veter × açıklık, diğer CAD bileşenleri kendi modülü içindeki D11 zarf eşdeğeri oranında bölüştürüldü. Tahsis toplamları geometri hacminden türetilmedi. Sahne numarası 0 olan beş sanal kalemde batarya, sürücü, ısıl tesisat, tahrik arayüzü ve dağıtılmamış kütle gövde merkez hattında sırasıyla 380, 430, 403,5, 440 ve 403,5 mm kotlarına yerleştirildi. Hesap parça yerleşim orijinlerini yaklaşık merkez alır. İnceleme, iç parçalar modellenince yenilenmelidir.

## Motor ve servonun hacim sorunu

İki stator ve iki tahrik çanının toplam katı zarfı {fmt(vol['Motor'],3)} cm³. Altı doğrusal servo kutusu {fmt(vol['Servo'],3)} cm³. D19 kütlelerini yalnızca bu parçalara sığdırmak sırasıyla **{fmt(260/vol['Motor'],1)} ve {fmt(90/vol['Servo'],1)} g/cm³** gerektirir. Bu değerler tüm hacmi D11 çeliğiyle dolduran 7,8 g/cm³ varsayımını dahi aşıyor. Sonuç, geometrik yer tutucularla tahsislerin uyuşmadığını gösterir. Daha hafif motor seçimi, kütlenin önemli bölümünün uzak bir sürücüde taşınması veya yerleşimin büyütülmesi gerekir.

Örnek boyutlandırmada etkin 5 g/cm³ varsayılırsa her motor 26 cm³, her servo 3 cm³ ister. Bir motorda iç yarıçap 4 mm ve eksenel uzunluk 12 mm kabulüyle dış çap {fmt(2*np.sqrt(4**2+26000/(12*np.pi)),1)} mm olur. Mevcut 20 mm servo dairesi bu değişikliği engeller. Bir seçenek, motoru alt gövdeye alıp çift mil ve rulman kütleleriyle tekrar bütçelemektir. İkinci seçenek, rotor aralığını ve servo dairesini beraber büyütüp sabit panel ve bırakma hacmini yeniden çözmektir. Kutu hacimleri yalnızca ölçek denemesidir. Motor başına eşit tork bölüşümüyle hafif adayda askıda yaklaşık {fmt(cases[0]['air']['rotary_torque_Nm'],3)} N·m gerekir. İki motorun karşı tork farkı ve mil kaybı ayrıca ölçülmelidir.

## Kütle merkezi ve iniş duyarlılığı

Koordinatlar mm, X / Y / Z sırasındadır. Nötr CAD'de hafif ve nominal uçan araç merkezleri {pt(cg[0])} ve {pt(cg[1])}. 295 mm indirme sonrası ayak düzlemi üzerinde tahmini yükseklikler {fmt(cg[0,2]-295,1)} ve {fmt(cg[1,2]-295,1)} mm. Bunlar nötr yük dağılımı tahmini. Uçuş canlandırmasındaki gövde döndürme noktası bir ölçüm değildir.

[D26](descent.md) için 831,41 kg araç ve 590,37 kg kuru kademe referans alınmıştır. Diğer modüller sabitken yalnızca referans 2,41 kg çıkarılıp ilgili aday eklenmiştir. Direk dikken D11'in (0, 0, 820) mm kalibrasyonu ve drone için (0, 0, 460) mm başlangıç konumu kullanıldı. Önce başlangıç momentinden eski uçan araç momenti çıkarılıp yeni moment eklendi, sonra toplam kütleye bölündü. Katlamada 23 kg hareketli direk hem X hem Z'de 630 mm yer değiştiriyor. Tekerler açık.

| Durum | Araç, kg | Direk dik | Direk katlı | 300 m sonrası yakıt, kg |
|---|---:|---|---|---:|
{edl}

Kalkan ve hava aracı ayrılınca her iki durumda 822 kg, merkez {pt(freed[0])} mm. Yakıt, D26'nın 16 g/m³ giriş aktarımı, 340 kg yakıtı, sabit fren profili ve sabit %48,3 arka hat bölüşümü ile yeniden hesaplandı. Referans {fmt(L['fuel_left'],3)} kg. Düşük değişim aynı yörüngeyi korumak için gereken itkiye aittir. Kontrol hataları, atmosferik girişte kütle etkisi ve yönelim geribeslemesi bu fark hesabına dahil edilmedi. D11'in 45 kg sistem büyüme payı bu tabloda yoktur. İki aday da yüzey aracı için 820 kg hedefini geçiyor.

## Aynı turu izleme gereksinimi

D25'ten 25 Hz konumlar tekrar türevlendirildi ve D23 kesitleriyle gerekli kolektif, güç ve enerji çözüldü. Rampada 10 s, havada 30 s, duruşta 4 s. İki rotorda pala ataletleri dahil, göbek ataleti dışarıda. Hesap, yörüngeyi izlemek için gerekenleri gösterir. Denetleyicinin izleyeceği gerçek sapmayı tahmin etmez.

| 18,5 g/m³ | Hafif | Nominal |
|---|---:|---:|
| Pala ataleti, kg·m² | {pair('J',n=5)} |
| Askı payı, % | {pair('hover_pct')} |
| Statik itkinin en yüksek talebe göre payı, % | {pair('peak_force_pct')} |
| Düşey akışla en düşük anlık pay, % | {pair('axial_margin_pct',n=3)} |
| En düşük payın zamanı, s | {pair('min_margin_t_s')} |
| En yüksek kolektif, ° | {pair('peak_pitch_deg',n=3)} |
| Tepe elektrik gücü, W | {pair('peak_W')} |
| %25 ek dönüş payıyla enerji, Wh | {pair('energy125_Wh',n=3)} |
| **16 g/m³ karşılaştırması** | | |
| Statik itkinin en yüksek talebe göre payı, % | {pair('peak_force_pct','air16')} |
| Düşey akışla en düşük anlık pay, % | {pair('axial_margin_pct','air16',3)} |
| Gerekli en yüksek kolektif, ° | {pair('peak_pitch_deg','air16',3)} |

**İtki payının hesabı.** +3° kolektifte sıfır düşey hız için çözülen statik itkiyle en büyük talebi kıyaslamak, 18,5 g/m³ için {fmt(cases[0]['air']['static_limit20_kg'],5)} kg sınırı verir. Kalkıştan inişe kadarki 751 örnekte ise kendi düşey hızıyla çözülen azami itkiyi o andaki talebe böldük. Bu oranın en düşük değerini 1,20 yapan kütle {fmt(cases[0]['air']['limit20_kg'],5)} kg. Hafif adayın bu ölçüte göre yalnızca {fmt(1000*(cases[0]['air']['limit20_kg']-total[0]),1)} g payı var. Hesap düşey hızın indüklenmiş akışa etkisini içeriyor. Yanal akış, gerçek rotor etkileşimi ve kumanda hataları ölçülmeli. Yerdeki devirlenme ve duruş örnekleri itki payına katılmadı.

16 g/m³'te nominal için +3° mekanik sınır aşılıyor. 18,5 g/m³'te nominal adayın rampasını 14 saniyeye uzatmak tepeyi {fmt(slow['peak_W'])} W'a düşürürken dönüş paylı enerjiyi {fmt(slow['energy125_Wh'],3)} Wh'a çıkarıyor. Dolayısıyla yalnızca rampayı değiştirmek görevi kurtarmıyor.

**Kabul öncesinde** uçan seti tartın, iki eksende askı ile merkezi bulun ve pala ile göbek ataletini birlikte ölçün. Donanım hacimlerini gerçek sargı, mıknatıs, dişli ve kablo büküm yarıçaplarıyla değiştirip D28'in süpürme kontrolünü yenileyin. Yük hücresiyle soğuk düşük basınçta azami hatve, karşı tork, akım ve ısıl davranışı ölçün. Gerçek konum belirsizliği, rüzgâr ve pervane esnemesi dahil açıklık kapanmadan serbest kalkışa geçilmemeli.

[Hesap](../src/reconcile.py) · [Sayısal denetim](../kontrol/reconcile.json)
"""
(R/'rapor/reconcile.md').write_text(report,'utf8')

