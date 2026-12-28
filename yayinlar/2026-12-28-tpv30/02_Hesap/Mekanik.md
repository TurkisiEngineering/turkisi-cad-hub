# TPV30 · Mekanik boyutlandırma ve doğrulama sınırları

Rev B · Analitik ön inceleme ve sayısal kiriş hesabı · İmalat serbest bırakması yapılmadı

**En kritik iki belirsizlik**, vida ile kovan arasındaki film desteği ve çentikli kesitin sıcak yorulma dayanımıdır. Sabit moment ve basınç senaryoları karşılaştırma içindir. 200 bar bir inceleme yüküdür. Bu değerde çalışma, deney veya tahliye yeterliliği onaylanmamıştır.

## 1 · Tahrik ve döndürme momenti

[R01](../01_Arastirma/R01.md) tahrik kıyasını ihtiyatlı olarak vida miline taşıyoruz. 7 × 0,25 = 1,75 kW, motorun veya hattın ölçülmüş tüketimini vermez. Hesap devri **75,90 dev/dk**. Hız değiştiğinde aynı güç kabulü düşük devirde geçerliliğini kaybeder. T = 30 000 P / (πn) için P kW, n dev/dk, T Nm.

- SEVA-tec MX3-100L2-4, 3 kW ve 1 440 dev/dk ile 19,89 Nm. CHC35 P i ≈ 15,3 ve varsayılan η = 0,94 ile temel hızda 94,12 dev/dk ve 286,12 Nm bulunur. Katalogdaki 301 Nm ayrı bir 1 400 dev/dk eşleşmesine aittir. Redüktörün 420 Nm sınırını doğrulatın.
- İş noktasında motor 1 161 dev/dk ve 1,86 kW mekanik güç, yaklaşık 15,31 Nm verir. Vida için 220,17 Nm gerekir. Sürekli 250 Nm komut sınırına göre oran 1,14. Bu hızda sınırın verdiği güç 1,99 kW. Aynı 1,75 kW için alt hız 66,85 dev/dk olur.
- 250 Nm çıkış için motor tarafında 17,38 Nm referansı oluşur. Hızlanma, verim ve tork tahmin hatasıyla gerçek tepe değeri artabilir. Komut limiti güvenlik işlevi değildir. Motor soğutması, PTC, hız takibi, tork kalibrasyonu ve duruşta artık dönme ölçülmelidir.
- ROTEX SH 48, 98 Shore A için 525/250 = 2,10 anma momenti oranı bulunur. Hız, elastomer sıcaklığı, kalkış ve darbe katsayıları henüz uygulanmadı.

**Kama kesitleri.** Sıkma sürtünmesi sıfır kabul edilerek F = 2T/d, τ = F/(b Lₑ), p = F/(hₑ Lₑ). Ø35 milde katalog kama aralığı X=−423…−367 ve göbek X=−416…−360 olduğundan örtüşme 49 mm. Ø40 milde 50 mm A formu seçildiği, etkin boyun örtüşme−b ve etkin göbek yüz yüksekliğinin 3 mm olduğu varsayılmıştır. Tam kama boyu, yuva başlangıcı ve göbeğin 56 mm eninde gerçek örtüşme ölçülmelidir.

| Mil mm | En mm | Lₑ mm | F kN | Kayma MPa | Ezilme MPa |
|---|---|---|---|---|---|
| 35 | 10 | 39 | 14,29 | 36,63 | 122,10 |
| 40 | 12 | 38 | 12,50 | 27,41 | 109,65 |

GJL göbekte temas basıncı, kama malzemesi ve göbekteki yarık etkisi için KTR onayı gerekir. Motor girişinde Ø28, 8 mm en, varsayımsal 32 mm etkin boy ve 3 mm yüz yüksekliği için anma torkunda kayma 5,55 MPa, ezilme 14,80 MPa.

AF24 × 55 mm altıgen kuyrukta içteğet Ø24 dairesine göre burulma kıyası 92,10 MPa. Tork, düz yüzün orta noktasından geçen normal kuvvetle aktarılamaz. Her kenarın yüklü yarısında düzgün basınç, kol = 24/(4√3) mm ve üç etkin yüz varsayımında p = T/[3·55·(24/(2√3))·(24/(4√3))] = 63,13 MPa. Tek yüz teması bu değeri üçe katlar. Köşe yığılması, oyun, giriş pahı, soket eti ve eksenel oturma ayrıca denetlenmelidir.

## 2 · Vida çekirdeği

1.8550 ıslah ve nitrürleme, kök Ø20,92 → Ø26,52, öngörülen kök R1,25 mm. [Dörrenberg Ni50, s. 2](https://www.doerrenberg.de/fileadmin/special_steel/files/pdf_en_products_neues_Design/1.8550_en.pdf) Ø16–40 mm ıslah kesiti için 680 MPa asgari akma verir. Daha büyük ham kesitte ilgili satır kullanılmalıdır. Sıcak akma verisi eksiktir. Karşılaştırma için varsayılan %80 çarpanıyla 544 MPa, hedef ön statik oran 1,5 ile 362,67 MPa tarama sınırı türetildi. Bunlar malzeme sertifikası yerine geçmez.

Nominal kayma τ = 16T/(πd³). 250 Nm altında beslemede 139,07 MPa, ölçümde 68,26 MPa. Baskı kuvveti F = p π30²/4, p MPa. Basma ve kendi ağırlığıyla aynı yönde eğilme gerilmesi toplanmıştır. σᵥ = K √[(F/A + σₑ)² + 3τ²]. K=1,4 tüm terimlere uygulanan varsayımsal çentik çarpanıdır. Gerçek geometriye ait ölçüm veya sonlu eleman sonucu değildir.

| basınç bar | moment Nm | F kN | σᵥ, K=1 MPa | σᵥ, K=1,4 MPa | 544/σᵥ, K=1,4 | 1,5 için gereken sıcak akma MPa |
|---|---|---|---|---|---|---|
| 69 | 220,17 | 4,88 | 214,32 | 300,05 | 1,81 | 450 |
| 69 | 250,00 | 4,88 | 242,80 | 339,92 | 1,60 | 510 |
| 70 | 220,17 | 4,95 | 214,35 | 300,09 | 1,81 | 450 |
| 70 | 250,00 | 4,95 | 242,83 | 339,96 | 1,60 | 510 |
| 140 | 220,17 | 9,90 | 216,88 | 303,64 | 1,79 | 455 |
| 140 | 250,00 | 9,90 | 245,06 | 343,09 | 1,59 | 515 |
| 200 | 220,17 | 14,14 | 219,78 | 307,70 | 1,77 | 462 |
| 200 | 250,00 | 14,14 | 247,63 | 346,69 | 1,57 | 520 |

200 bar ve 250 Nm için K=1,8 duyarlılığında 445,74 MPa. 250 Nm komut sınırı bu nedenle kesitin sürekli yeterlilik onayı sayılamaz. Gerçek basınç-tork çevrimi, sıcak çekirdek ve yüzey yorulması, özellikle ilk kanat ve altıgen geçişindeki gerilme yığılması doğrulanmalı. Sıcak dayanım veya deney sonucu yetersizse önce torku sınırlayın, kapasite etkisini yeniden ölçün ve kesiti büyütme seçeneğini değerlendirin.

**1 mm adımlı kiriş hesabı.** 180 mm sabit kök, 240 mm doğrusal çap değişimi, 420 mm sabit kök. E = 195 GPa, G = 75 GPa, ρ = 7 850 kg/m³ varsayımı. J=πd⁴/32, I=J/2. Kanat kütlesini (3/30) ile halka alanından ekledik, kanat rijitliğini dışarıda bıraktık. Uç ve kuyruk hariç etkin kütle 3,29 kg. Sabit T ile ∫T/(GJ) dx burulması iş noktasında 4,43°, 250 Nm'de 5,03°. Gerçekte tork eksende azalır.

Kökten ankastre, ucu serbest, yanal desteği olmayan 840 mm modelin kendi ağırlığında ankastre eğilme gerilmesi 16,35 MPa, uç sehimi ∫M(x)(L−x)/(EI) dx = **1,25 mm**. Bu, 0,040 mm radyal boşluğu aşar. Gerçek kovan ve malzeme bu serbest şekle izin vermeyecektir. Destekli durumda temasın ve aşınmanın olmadığı sonucuna varılamaz.

Tekil uç basısı altında serbest konsol için (EI θ′)′ + F θ = 0, θ(0)=0, M(L)=0 denkleminin ilk özdeğeri 8,43 kN. Bu değer tam Ø30 izdüşüm kuvvetine göre 119,21 bar karşılığıdır. Bu soyut modelde yanal yataklama yoktur ve gerçek yayılı eksenel yük tekil basıya indirgenmiştir. Değer çalışma limiti sayılmaz. Eğilme tablosunda ikinci mertebe etkiler hesaba katılmadı. Bu özdeğer civarında ve ötesinde birinci mertebe hesap tek başına geçersizdir. Kovan ve malzeme desteğini içeren temaslı kiriş analizi, tork-basınç ölçümü, sıcak hizalama, başlangıç ve sonrasında kanat aşınma haritası gerekir. Kuru ve desteksiz motorlu dönüş planlanmamalıdır.

## 3 · Baskı kartuşu

Tek yönlü SKF 51408, 40 × 90 × 36, C=95,6 kN, C₀=183 kN. [SKF temel ömür bağıntısına](https://cdn.skfmediahub.skf.com/api/public/0901d196802809de/pdf_preview_medium/Rolling_bearings_-_17000_1_EN_pdf_preview_medium.pdf#page=91) göre bilyalı yatakta L₁₀h = 10⁶(C/P)³/(60n). İlk sütunlar saf baskıyı, son sütun %50 kuvvet artışının etkisini gösterir. ISO 281 temel ömrü %90 sağkalım istatistiğidir. Kir, gres ömrü, sıcaklık, eğik yük, darbe ve ters kuvvet kapsam dışındadır.

| bar | F kN | C₀/F | L₁₀h saat | 1,5 F ile saat |
|---|---|---|---|---|
| 69 | 4,88 | 37,52 | 1 653 622 | 489 962 |
| 70 | 4,95 | 36,98 | 1 583 760 | 469 262 |
| 140 | 9,90 | 18,49 | 197 970 | 58 658 |
| 200 | 14,14 | 12,94 | 67 904 | 20 120 |

Asgari 0,26(n/1000)² kN hız terimi 1,50 N. Sıfır basınçta ve yatay montajda hareketli pulun teması için üretici onaylı ön yük ve karşı tutucu gereklidir. Ön yükü ömür hesabına ekleyin. Reaksiyon kartuş gövdesi üzerinden taşıyıcıya gider. Kaplin ve redüktöre proses itmesi aktarılmamalı.

**İki SNR 6008.** 40 × 68 × 15 mm, C=17,7 kN, C₀=11,5 kN. İki yatağa ayrı ayrı aşağıdaki radyal yüklerin uygulandığı duyarlılık hesabı. Gerçek P değerleri destekler arası mesafe, ağırlık merkezi, kaplin kaçıklığı ve polimerin radyal tepkisiyle bulunmalıdır.

| Her yatakta P kN | C₀/P | Tek yatak L₁₀h saat |
|---|---|---|
| 0,50 | 23,00 | 9 741 296 |
| 1,00 | 11,50 | 1 217 662 |
| 2,00 | 5,75 | 152 208 |

R20'deki genel P > C₀/100 alt taraması 115 N. Desteksiz modelde vida ağırlığı yalnız 32,30 N. Taşma momenti reaksiyonları değiştirebilir. Her iki yatağın özellikle düşük yükte üretici minimumunu karşıladığı doğrulanmalıdır. Hesaplar montajın ortak ömrünü veya bakım aralığını vermez.

## 4 · Basınç taşıyan parçalar

Ø70/30 kapalı uçlu, deliksiz ve eş sıcaklıklı silindir, a=15 ve b=35 mm. İç yüzeyde Lamé σθ=p(b²+a²)/(b²−a²), σz=p a²/(b²−a²), σr=−p. Flanş dış çapı 130 mm, 4 × M12 kaba hatve, PCD100. M12 etkin çekme alanı yaklaşık π(12−0,9382×1,75)²/4 = 84,3 mm². Sızdırmazlık sınırı Ø30 varsayımıyla basıncın tamamının cıvatalara eşit bölündüğü brüt ayırma hesabı.

| bar | σθ MPa | σz MPa | σᵥ MPa | F/cıvata kN | çekme payı MPa |
|---|---|---|---|---|---|
| 69 | 10,01 | 1,55 | 14,64 | 1,22 | 14,46 |
| 70 | 10,15 | 1,57 | 14,85 | 1,24 | 14,67 |
| 140 | 20,30 | 3,15 | 29,70 | 2,47 | 29,35 |
| 200 | 29,00 | 4,50 | 42,44 | 3,53 | 41,93 |

200 barda etkin sızdırmazlık çapı Ø50'ye çıkarsa toplam ayırma 39,27 kN ve cıvata başına gerilme payı 116,46 MPa olur. Basıncın hangi çapa kadar ulaşacağı oturma geometrisiyle teyit edilmelidir. Cıvata merkezinden flanş dışına 15 mm kalır. Cıvata deliği, pul ve başlık taşıma alanları, göbek geçişi, sıcak ön yük kaybı, diş sıyırma ve flanş açılması birlikte doğrulanmadan sıkma torku verilemez. Besleme ağzı, çapraz sensör delikleri, kör termokupl yuvaları ve sıcaklık farkı Lamé çözümü dışındadır.

**Kırıcı plaka.** 37 × Ø3 mm delik, 12 mm kalınlık, Ø30 mm serbest açıklık. Açık alan 261,54 mm², oran %37,00. Tam tıkanmada diferansiyel basınç tüm alana etki eder. Dolu, çevreden basit mesnetli ince daire için σ = 3(3+ν)p(a/t)²/8, ν=0,30. 4 mm delik adımı ve 1 mm köprü için kaba net kesit duyarlılığı ×4. Kenarda ortalama kesme τ=F/(πDt).

| Δp bar | dolu disk MPa | ×4 yaklaşım MPa | kenar kayması MPa |
|---|---|---|---|
| 69 | 13,34 | 53,37 | 4,31 |
| 70 | 13,54 | 54,14 | 4,38 |
| 140 | 27,07 | 108,28 | 8,75 |
| 200 | 38,67 | 154,69 | 12,50 |

Kalınlık/yarıçap 0,8 olduğu için ince plaka kabulü zayıftır. Delik dizisi, kenar mesafesi, kesme deformasyonu, elek göçmesi ve düzensiz tıkanma bu tabloda çözülmez. ×4 çarpanı gerilme yığılması için güvenli üst sınır sağlamaz. İmalat onayı için sıcak, delikli üç boyutlu modelde oturma temasıyla analiz ve yetkili test planıyla doğrulama gerekir.

## 5 · Açık doğrulamalar ve izlenebilirlik

1. 70 bar örnek proses noktasıdır. [R21](../01_Arastirma/R21.md) içindeki 140 bar, bağımsız 200 bar B02C röleli verici için aday eşiktir. En düşük disk açma basıncına kadar sensör sapması, tepki gecikmesi ve duruştaki ek basınç artışı sığmalıdır. [R25](../01_Arastirma/R25.md) tahliye kapasitesini, sertifikayı ve sıcaklığa bağlı saçılmayı ayrı ele alır. Temsili tıkama, korumaları devre dışı bırakma veya sıcak sökme bu hesapla yetkilendirilemez.
2. Geometri onayı öncesinde vida kök radyüsü, kovan eksen kaçıklığı, öngörülen sıcaklık profili, gerçek mesnetler, soket ve cıvata yük yolları kontrol edilmelidir. Prototip ölçümleriyle kiriş ve ömür hesabını güncelleyin.
3. Girdiler [R11 malzeme](../01_Arastirma/R11.md), [R16 motor](../01_Arastirma/R16.md), [R17 redüktör](../01_Arastirma/R17.md), [R18 kaplin](../01_Arastirma/R18.md), [R19 baskı yatağı](../01_Arastirma/R19.md), [R20 radyal yatak](../01_Arastirma/R20.md). Sayısal model aynı klasördeki mekanik.py ile yeniden çalışır. İsteğe bağlı ilk argüman vida devridir. Dosya yeniden üretildiğinde rapor güncellenir.
