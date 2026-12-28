"""TPV30 Rev B. Standard Python 3, N/mm/MPa, torques in Nm.
Run: python mekanik.py [screw rpm]. Writes Mekanik.md beside this script.
"""
from math import pi, sqrt, sin, cos, degrees
import sys
from pathlib import Path

rpm=float(sys.argv[1]) if len(sys.argv)>1 else 75.9
assert rpm > 0
motor,nom,i,eta,lim=3.,1440.,15.3,.94,250.
P=7*.25
def torque(power,speed): return 30000*power/(pi*speed)
T=torque(P,rpm)
mt=torque(motor,nom)
def area(d): return pi*d*d/4
def I(d): return pi*d**4/64
def l10(C,F,n=rpm): return 1e6/(60*n)*(C/F)**3
def shear(t,d): return 16000*t/(pi*d**3)
def dec(v,n=2): return f"{v:,.{n}f}".replace(',',' ').replace('.',',')
def pressure(bar,d=30): return .1*bar*area(d)
def table(head,rows):
    return '\n'.join(['| '+' | '.join(head)+' |','|'+len(head)*'---|']+['| '+' | '.join(str(x) for x in row)+' |' for row in rows])

# Screw without flight stiffness. Include approximate weight of flights,
# not fillets, shank and tip. End torque is held throughout for twist screen.
d0,d1,D=20.92,26.52,29.92
E,G,g,rho=195000.,75000.,9.81,7.85e-6
L=840
ds=[d0+(d1-d0)*min(1,max(0,(x+.5-180)/240)) for x in range(L)]
Icore=[I(d) for d in ds]
w=[(area(d)+.1*(area(D)-area(d)))*rho*g for d in ds]
moment=[]
for k in range(L):
    moment.append(sum(w[j]*(j-k) for j in range(k+1,L))+w[k]/8)
disp=sum(m*(L-k-.5)/(E*Icore[k]) for k,m in enumerate(moment))
def twist(t):return degrees(sum(t*1000/(G*2*ix) for ix in Icore))
def free_end_moment(p):
    # Slope theta, torque-free beam tip about transverse axis.
    # (E I theta')' + P theta = 0. Solve for vanishing end moment.
    a,b=0.,1.
    for ix in Icore:
        k=sqrt(p/(E*ix))
        c,s=cos(k),sin(k)
        z=sqrt(p*E*ix)
        a,b=a*c+b*s/z,-a*z*s+b*c
    return b
lo,hi=0,100.
while free_end_moment(hi)>0: hi+=100.
for _ in range(45):
    m=(hi+lo)/2
    if free_end_moment(m)>0: lo=m
    else: hi=m
pcr=(lo+hi)/2
assert abs(free_end_moment(pcr))<1e-8 and pcr>pi**2*E*I(d0)/(4*L*L)
mb=32*moment[0]/(pi*d0**3)
scenarios=[69,70,140,200]
def vm(t,p,k): return k*sqrt((pressure(p)/area(d0)+mb)**2+3*shear(t,d0)**2)
strength=680*.80
def req(t,p,k): return 1.5*vm(t,p,k)
def drive_key(t,d,b,h,l):
    F=2*t*1000/d
    return [dec(d,0),dec(b,0),dec(l,0),dec(F/1000),dec(F/(l*b)),dec(F/(l*h))]
def lame(p):
    a,b=15.,35.
    hoop=p*(b*b+a*a)/(b*b-a*a)
    axial=p*a*a/(b*b-a*a)
    return hoop,axial,sqrt(((hoop-axial)**2+(axial+p)**2+(hoop+p)**2)/2)
def plate(p):
    # Solid simply-supported thin circular plate idealisation. Plus a
    # net ligament area screen for assumed 4 mm centre spacing.
    s=3*(3+.30)/8*p*(15/12)**2
    return s,s*4,p*area(30)/(pi*30*12)
res=[]
def add(s):res.append(s.strip())
add(f"""# TPV30 · Mekanik boyutlandırma ve doğrulama sınırları

Rev B · Analitik ön inceleme ve sayısal kiriş hesabı · İmalat serbest bırakması yapılmadı

**En kritik iki belirsizlik**, vida ile kovan arasındaki film desteği ve çentikli kesitin sıcak yorulma dayanımıdır. Sabit moment ve basınç senaryoları karşılaştırma içindir. 200 bar bir inceleme yüküdür. Bu değerde çalışma, deney veya tahliye yeterliliği onaylanmamıştır.

## 1 · Tahrik ve döndürme momenti

[R01](../01_Arastirma/R01.md) tahrik kıyasını ihtiyatlı olarak vida miline taşıyoruz. 7 × 0,25 = 1,75 kW, motorun veya hattın ölçülmüş tüketimini vermez. Hesap devri **{dec(rpm)} dev/dk**. Hız değiştiğinde aynı güç kabulü düşük devirde geçerliliğini kaybeder. T = 30 000 P / (πn) için P kW, n dev/dk, T Nm.

- SEVA-tec MX3-100L2-4, 3 kW ve 1 440 dev/dk ile {dec(mt)} Nm. CHC35 P i ≈ 15,3 ve varsayılan η = 0,94 ile temel hızda {dec(nom/i)} dev/dk ve {dec(mt*i*eta)} Nm bulunur. Katalogdaki 301 Nm ayrı bir 1 400 dev/dk eşleşmesine aittir. Redüktörün 420 Nm sınırını doğrulatın.
- İş noktasında motor {dec(rpm*i,0)} dev/dk ve {dec(P/eta)} kW mekanik güç, yaklaşık {dec(T/(i*eta))} Nm verir. Vida için {dec(T)} Nm gerekir. Sürekli 250 Nm komut sınırına göre oran {dec(lim/T)}. Bu hızda sınırın verdiği güç {dec(lim*pi*rpm/30000)} kW. Aynı 1,75 kW için alt hız {dec(torque(P,lim))} dev/dk olur.
- 250 Nm çıkış için motor tarafında {dec(lim/(i*eta))} Nm referansı oluşur. Hızlanma, verim ve tork tahmin hatasıyla gerçek tepe değeri artabilir. Komut limiti güvenlik işlevi değildir. Motor soğutması, PTC, hız takibi, tork kalibrasyonu ve duruşta artık dönme ölçülmelidir.
- ROTEX SH 48, 98 Shore A için 525/250 = 2,10 anma momenti oranı bulunur. Hız, elastomer sıcaklığı, kalkış ve darbe katsayıları henüz uygulanmadı.

**Kama kesitleri.** Sıkma sürtünmesi sıfır kabul edilerek F = 2T/d, τ = F/(b Lₑ), p = F/(hₑ Lₑ). Ø35 milde katalog kama aralığı X=−423…−367 ve göbek X=−416…−360 olduğundan örtüşme 49 mm. Ø40 milde 50 mm A formu seçildiği, etkin boyun örtüşme−b ve etkin göbek yüz yüksekliğinin 3 mm olduğu varsayılmıştır. Tam kama boyu, yuva başlangıcı ve göbeğin 56 mm eninde gerçek örtüşme ölçülmelidir.""")
add(table(['Mil mm','En mm','Lₑ mm','F kN','Kayma MPa','Ezilme MPa'],[drive_key(lim,35,10,3,39),drive_key(lim,40,12,3,38)]))
add(f"""GJL göbekte temas basıncı, kama malzemesi ve göbekteki yarık etkisi için KTR onayı gerekir. Motor girişinde Ø28, 8 mm en, varsayımsal 32 mm etkin boy ve 3 mm yüz yüksekliği için anma torkunda kayma {dec(2*mt*1000/28/8/32)} MPa, ezilme {dec(2*mt*1000/28/3/32)} MPa.

AF24 × 55 mm altıgen kuyrukta içteğet Ø24 dairesine göre burulma kıyası {dec(shear(lim,24))} MPa. Tork, düz yüzün orta noktasından geçen normal kuvvetle aktarılamaz. Her kenarın yüklü yarısında düzgün basınç, kol = 24/(4√3) mm ve üç etkin yüz varsayımında p = T/[3·55·(24/(2√3))·(24/(4√3))] = {dec(250000/(3*55*(24/(2*sqrt(3)))*(24/(4*sqrt(3)))))} MPa. Tek yüz teması bu değeri üçe katlar. Köşe yığılması, oyun, giriş pahı, soket eti ve eksenel oturma ayrıca denetlenmelidir.

## 2 · Vida çekirdeği

1.8550 ıslah ve nitrürleme, kök Ø20,92 → Ø26,52, öngörülen kök R1,25 mm. [Dörrenberg Ni50, s. 2](https://www.doerrenberg.de/fileadmin/special_steel/files/pdf_en_products_neues_Design/1.8550_en.pdf) Ø16–40 mm ıslah kesiti için 680 MPa asgari akma verir. Daha büyük ham kesitte ilgili satır kullanılmalıdır. Sıcak akma verisi eksiktir. Karşılaştırma için varsayılan %80 çarpanıyla {dec(strength,0)} MPa, hedef ön statik oran 1,5 ile {dec(strength/1.5)} MPa tarama sınırı türetildi. Bunlar malzeme sertifikası yerine geçmez.

Nominal kayma τ = 16T/(πd³). 250 Nm altında beslemede {dec(shear(lim,d0))} MPa, ölçümde {dec(shear(lim,d1))} MPa. Baskı kuvveti F = p π30²/4, p MPa. Basma ve kendi ağırlığıyla aynı yönde eğilme gerilmesi toplanmıştır. σᵥ = K √[(F/A + σₑ)² + 3τ²]. K=1,4 tüm terimlere uygulanan varsayımsal çentik çarpanıdır. Gerçek geometriye ait ölçüm veya sonlu eleman sonucu değildir.""")
add(table(['basınç bar','moment Nm','F kN','σᵥ, K=1 MPa','σᵥ, K=1,4 MPa','544/σᵥ, K=1,4','1,5 için gereken sıcak akma MPa'],[[p,dec(t),dec(pressure(p)/1000),dec(vm(t,p,1)),dec(vm(t,p,1.4)),dec(strength/vm(t,p,1.4)),dec(req(t,p,1.4),0)] for p in scenarios for t in (T,lim)]))
add(f"""200 bar ve 250 Nm için K=1,8 duyarlılığında {dec(vm(lim,200,1.8))} MPa. 250 Nm komut sınırı bu nedenle kesitin sürekli yeterlilik onayı sayılamaz. Gerçek basınç-tork çevrimi, sıcak çekirdek ve yüzey yorulması, özellikle ilk kanat ve altıgen geçişindeki gerilme yığılması doğrulanmalı. Sıcak dayanım veya deney sonucu yetersizse önce torku sınırlayın, kapasite etkisini yeniden ölçün ve kesiti büyütme seçeneğini değerlendirin.

**1 mm adımlı kiriş hesabı.** 180 mm sabit kök, 240 mm doğrusal çap değişimi, 420 mm sabit kök. E = 195 GPa, G = 75 GPa, ρ = 7 850 kg/m³ varsayımı. J=πd⁴/32, I=J/2. Kanat kütlesini (3/30) ile halka alanından ekledik, kanat rijitliğini dışarıda bıraktık. Uç ve kuyruk hariç etkin kütle {dec(sum(w)/g)} kg. Sabit T ile ∫T/(GJ) dx burulması iş noktasında {dec(twist(T))}°, 250 Nm'de {dec(twist(lim))}°. Gerçekte tork eksende azalır.

Kökten ankastre, ucu serbest, yanal desteği olmayan 840 mm modelin kendi ağırlığında ankastre eğilme gerilmesi {dec(mb)} MPa, uç sehimi ∫M(x)(L−x)/(EI) dx = **{dec(disp)} mm**. Bu, 0,040 mm radyal boşluğu aşar. Gerçek kovan ve malzeme bu serbest şekle izin vermeyecektir. Destekli durumda temasın ve aşınmanın olmadığı sonucuna varılamaz.

Tekil uç basısı altında serbest konsol için (EI θ′)′ + F θ = 0, θ(0)=0, M(L)=0 denkleminin ilk özdeğeri {dec(pcr/1000)} kN. Bu değer tam Ø30 izdüşüm kuvvetine göre {dec(pcr/area(30)*10)} bar karşılığıdır. Bu soyut modelde yanal yataklama yoktur ve gerçek yayılı eksenel yük tekil basıya indirgenmiştir. Değer çalışma limiti sayılmaz. Eğilme tablosunda ikinci mertebe etkiler hesaba katılmadı. Bu özdeğer civarında ve ötesinde birinci mertebe hesap tek başına geçersizdir. Kovan ve malzeme desteğini içeren temaslı kiriş analizi, tork-basınç ölçümü, sıcak hizalama, başlangıç ve sonrasında kanat aşınma haritası gerekir. Kuru ve desteksiz motorlu dönüş planlanmamalıdır.

## 3 · Baskı kartuşu

Tek yönlü SKF 51408, 40 × 90 × 36, C=95,6 kN, C₀=183 kN. [SKF temel ömür bağıntısına](https://cdn.skfmediahub.skf.com/api/public/0901d196802809de/pdf_preview_medium/Rolling_bearings_-_17000_1_EN_pdf_preview_medium.pdf#page=91) göre bilyalı yatakta L₁₀h = 10⁶(C/P)³/(60n). İlk sütunlar saf baskıyı, son sütun %50 kuvvet artışının etkisini gösterir. ISO 281 temel ömrü %90 sağkalım istatistiğidir. Kir, gres ömrü, sıcaklık, eğik yük, darbe ve ters kuvvet kapsam dışındadır.""")
add(table(['bar','F kN','C₀/F','L₁₀h saat','1,5 F ile saat'],[[p,dec(pressure(p)/1000),dec(183000/pressure(p)),dec(l10(95600,pressure(p)),0),dec(l10(95600,1.5*pressure(p)),0)] for p in scenarios]))
add(f"""Asgari 0,26(n/1000)² kN hız terimi {dec(.26*(rpm/1000)**2*1000)} N. Sıfır basınçta ve yatay montajda hareketli pulun teması için üretici onaylı ön yük ve karşı tutucu gereklidir. Ön yükü ömür hesabına ekleyin. Reaksiyon kartuş gövdesi üzerinden taşıyıcıya gider. Kaplin ve redüktöre proses itmesi aktarılmamalı.

**İki SNR 6008.** 40 × 68 × 15 mm, C=17,7 kN, C₀=11,5 kN. İki yatağa ayrı ayrı aşağıdaki radyal yüklerin uygulandığı duyarlılık hesabı. Gerçek P değerleri destekler arası mesafe, ağırlık merkezi, kaplin kaçıklığı ve polimerin radyal tepkisiyle bulunmalıdır.""")
add(table(['Her yatakta P kN','C₀/P','Tek yatak L₁₀h saat'],[[dec(f),dec(11.5/f),dec(l10(17.7,f),0)] for f in (.5,1,2)]))
add(f"""R20'deki genel P > C₀/100 alt taraması 115 N. Desteksiz modelde vida ağırlığı yalnız {dec(sum(w))} N. Taşma momenti reaksiyonları değiştirebilir. Her iki yatağın özellikle düşük yükte üretici minimumunu karşıladığı doğrulanmalıdır. Hesaplar montajın ortak ömrünü veya bakım aralığını vermez.

## 4 · Basınç taşıyan parçalar

Ø70/30 kapalı uçlu, deliksiz ve eş sıcaklıklı silindir, a=15 ve b=35 mm. İç yüzeyde Lamé σθ=p(b²+a²)/(b²−a²), σz=p a²/(b²−a²), σr=−p. Flanş dış çapı 130 mm, 4 × M12 kaba hatve, PCD100. M12 etkin çekme alanı yaklaşık π(12−0,9382×1,75)²/4 = 84,3 mm². Sızdırmazlık sınırı Ø30 varsayımıyla basıncın tamamının cıvatalara eşit bölündüğü brüt ayırma hesabı.""")
add(table(['bar','σθ MPa','σz MPa','σᵥ MPa','F/cıvata kN','çekme payı MPa'],[[p,*[dec(x) for x in lame(.1*p)],dec(pressure(p)/4000),dec(pressure(p)/(4*84.3))] for p in scenarios]))
add(f"""200 barda etkin sızdırmazlık çapı Ø50'ye çıkarsa toplam ayırma {dec(pressure(200,50)/1000)} kN ve cıvata başına gerilme payı {dec(pressure(200,50)/(4*84.3))} MPa olur. Basıncın hangi çapa kadar ulaşacağı oturma geometrisiyle teyit edilmelidir. Cıvata merkezinden flanş dışına 15 mm kalır. Cıvata deliği, pul ve başlık taşıma alanları, göbek geçişi, sıcak ön yük kaybı, diş sıyırma ve flanş açılması birlikte doğrulanmadan sıkma torku verilemez. Besleme ağzı, çapraz sensör delikleri, kör termokupl yuvaları ve sıcaklık farkı Lamé çözümü dışındadır.

**Kırıcı plaka.** 37 × Ø3 mm delik, 12 mm kalınlık, Ø30 mm serbest açıklık. Açık alan {dec(37*area(3))} mm², oran %{dec(100*37*area(3)/area(30))}. Tam tıkanmada diferansiyel basınç tüm alana etki eder. Dolu, çevreden basit mesnetli ince daire için σ = 3(3+ν)p(a/t)²/8, ν=0,30. 4 mm delik adımı ve 1 mm köprü için kaba net kesit duyarlılığı ×4. Kenarda ortalama kesme τ=F/(πDt).""")
add(table(['Δp bar','dolu disk MPa','×4 yaklaşım MPa','kenar kayması MPa'],[[p,*[dec(v) for v in plate(p*.1)]] for p in scenarios]))
add("""Kalınlık/yarıçap 0,8 olduğu için ince plaka kabulü zayıftır. Delik dizisi, kenar mesafesi, kesme deformasyonu, elek göçmesi ve düzensiz tıkanma bu tabloda çözülmez. ×4 çarpanı gerilme yığılması için güvenli üst sınır sağlamaz. İmalat onayı için sıcak, delikli üç boyutlu modelde oturma temasıyla analiz ve yetkili test planıyla doğrulama gerekir.

## 5 · Açık doğrulamalar ve izlenebilirlik

1. 70 bar örnek proses noktasıdır. [R21](../01_Arastirma/R21.md) içindeki 140 bar, bağımsız 200 bar B02C röleli verici için aday eşiktir. En düşük disk açma basıncına kadar sensör sapması, tepki gecikmesi ve duruştaki ek basınç artışı sığmalıdır. [R25](../01_Arastirma/R25.md) tahliye kapasitesini, sertifikayı ve sıcaklığa bağlı saçılmayı ayrı ele alır. Temsili tıkama, korumaları devre dışı bırakma veya sıcak sökme bu hesapla yetkilendirilemez.
2. Geometri onayı öncesinde vida kök radyüsü, kovan eksen kaçıklığı, öngörülen sıcaklık profili, gerçek mesnetler, soket ve cıvata yük yolları kontrol edilmelidir. Prototip ölçümleriyle kiriş ve ömür hesabını güncelleyin.
3. Girdiler [R11 malzeme](../01_Arastirma/R11.md), [R16 motor](../01_Arastirma/R16.md), [R17 redüktör](../01_Arastirma/R17.md), [R18 kaplin](../01_Arastirma/R18.md), [R19 baskı yatağı](../01_Arastirma/R19.md), [R20 radyal yatak](../01_Arastirma/R20.md). Sayısal model aynı klasördeki mekanik.py ile yeniden çalışır. İsteğe bağlı ilk argüman vida devridir. Dosya yeniden üretildiğinde rapor güncellenir.""")
assert 285<mt*i*eta<287 and 14130<pressure(200)<14140
assert 43000<l10(95.6,15,100)<43200
assert ds[0]==d0 and ds[-1]==d1 and len(ds)==840
Path(__file__).with_name("Mekanik.md").write_text('\n\n'.join(res)+'\n',encoding='utf8')
print(f"rpm={rpm:.2f} T={T:.2f} Nm VM={vm(lim,200,1.4):.2f} MPa delta={disp:.3f} mm Pcr={pcr:.0f} N, L10h(200 bar)={l10(95600,pressure(200)):.0f}")

