# KUVVET, TORK VE GÜÇ HESABI

> **Not:** Bu rapor ilk tasarım turunun hesabıdır ve yöntemi gösterir. Geçerli sayılar `GUNCEL_HESAP.md` dosyasındadır (tepe tork 61,0 N·m). Koç içi disk yay paketi ve HTD5M kayış modelde yoktur; makara iğne burçları modellenmedi.

Durum: analitik hesap. CAD ölçümü yoktur. Bağımsız denetimin sekiz bulgusu işlendi (bölüm 12); düzeltilmiş hali yeniden denetlenmedi. Kinematik kaynağı `hesap/kinematik.py`; bu dosyayı `hesap/guc.py` üretir, elle düzenlenmez.

Etiketler: **analitik hesap** (formül ve kinematik.py sonucu), **mühendislik tahmini** (seçilen kütle, sürtünme, kesit, izin verilen değer), **CAD ölçümü** (bu raporda yok).
"Katalogdan doğrulanmadı" yazan sayılar tipik değerdir, sipariş öncesi katalogla kontrol edilir. Bütün "analitik hesap" sonuçları 3. bölümdeki tahminlere bağlıdır.

## 1 · Özet

| büyüklük | değer | sınıf |
|---|---|---|
| Tepe ana mil torku | 75,8 N·m (θ = 203°) | analitik hesap |
| RMS / ortalama / en düşük tork | 23,3 / 7,3 / -28,5 N·m | analitik hesap |
| Ana milde güç: ortalama / tepe | 23 / 238 W | analitik hesap |
| Motor torku: tepe / RMS (toplam verim 0,875) | 1,93 / 0,57 N·m | analitik hesap |
| Motor önerisi | 0,25 kW, 4 kutup, 1350 dev/dk, frenli (anma 1,77 N·m) | mühendislik tahmini, katalogdan doğrulanmadı |
| Redüktör çıkış torku: tepe / sınırlayıcı kayarken | 13,6 / 19,7 N·m | analitik hesap |
| Tork sınırlayıcı ayarı (ana mil karşılığı) | 110 N·m | mühendislik tahmini |
| Pres makarası en büyük kuvveti, normal çalışma | 1 898 N | analitik hesap |
| Pres makarası, burç ağızda takılı: yalnız sınırlayıcı / yaylı çubukla | 5 900 / 3 070 N | analitik hesap |
| Koç / diz mekanik avantajı, alt konumda | 9,5 ideal, 6,7 sürtünmeli | analitik hesap |
| Aşırı yük paketi ön yükü | 1 875 N (1,25 x 1500) | mühendislik tahmini |
| Tabla atalet momenti | 0,0432 kg·m² (7,0 kg) | analitik hesap |
| Cenevre pim kuvveti, normal çalışma | 15,6 N | analitik hesap |
| Ana milde gereken en küçük çap | Ø23,6 mm (seçilen Ø30, emniyet 4,1) | analitik hesap |

![Ana mil torku](ana_mil_torku.png)

## 2 · YETERSİZ ve çakışan bulgular

Bu bölümde kuvvet, moment ve çaplar analitik hesap; sınır değerler, konsol boyları ve önerilen ölçüler mühendislik tahminidir.

| no | bulgu | hesap | gereken düzeltme |
|---|---|---|---|
| K1 | **YETERSİZ: HTD5M 20:40, 15 mm kayış** | Tepe çekme 853 N = 57 N/mm; tipik sınır 210 N (14 N/mm, katalogdan doğrulanmadı). RMS bile 262 N. | HTD8M 36:72, 30 mm kayış (Ø91,7 / Ø183,3, 800 mm boy, eksen aralığı 178,1 mm, motor yarığıyla ayarlanır): tepede 9,9, sınırlayıcı kayarken 14,3 N/mm; tipik sınır 16 N/mm. Önceki öneri 24:48, 30 mm **yetmez**: kayma torkunu kayış da taşır, 644 N = 21,5 N/mm olur ve sınırlayıcı kaymadan kayış diş atlayabilir (bölüm 5). |
| K2 | **YETERSİZ: redüktör çıkış mili Ø14** | Kasnak 29,5 mm konsol (redüktör yatağı x = -225 tahmini), M = 37,7 N·m, gereken Ø19,5. | Ø20 mil. K1 düzeltmesiyle (kasnak ortası x = -260, tahmin) M = 15,5 N·m, gereken Ø14,9. |
| K3 | **YETERSİZ: pres ve kaldırma kollarının 12 mm burcu** | Makara kol düzleminden 12 ile 13 mm kaçık. Preste devrilme momenti 24,7 N·m, burç kenar basıncı 63,6 MPa; kaldırma kolunda 29,9 MPa. Tipik sınır 25 MPa. Kavrama kolu 22,6 MPa ile yeterli. | Göbek ve burç boyu: pres 30 mm (13,1 MPa), kaldırma 20 mm (11,9 MPa). Ağızda sıkışmada, yaylı çubukla, 30 mm pres burcu 21 MPa görür. Kavramada 20 mm zorunlu değil, öneri (9,0 MPa). kurulum/a11 betiğine göre x = -117 ile -78 arası boş, CAD'de ölçülmedi. |
| K4 | **ÇAKIŞMA: H7/p6 geçme ile 1500 N** | H7/p6 sıkılığı 1 ile 35 µm. Orta değer 18 µm için 2 756 N (µ 0,08) ile 4 133 N (µ 0,12) gerekir. 1500 N yalnız 6,5 ile 9,8 µm sıkılığa yeter. | Şartnamedeki geçmeyi değiştir: H7/m6 (en çok 21 µm, orta 4 µm) yağlı montaj ve parçaları 2 ile 6 µm sıkılığa eşleştirme. p6 kalacaksa en büyük sıkılık için 5400 ile 8000 N gerekir, pres yeniden boyutlanır. Tolerans değerleri ISO 286'dan hatırlandı, tablodan doğrulanmadı. |
| K5 | Sınırda: ara mil Ø20 | Gereken Ø19,6 (kasnak konsolu 29,5 mm). | K1 yapılırsa (36:72, kasnak ortası x = -260) gereken Ø17,3, yeterli. |
| K6 | Eksik koruma: tork sınırlayıcı ve fren | Sınırlayıcı yoksa motor devrilme torku (2,2 x anma, tipik) ana milde 153 N·m verir. Güç kesilince yaylar mili kendiliğinden döndürebilir (en çok 29 N·m). | Ara mil kasnağına sürtünmeli ya da bilyalı sınırlayıcı (37 N·m ara milde = 110 N·m ana milde) ve frenli motor. Sınırlayıcı tahriki korur, tek bir kamı korumaz: bir mekanizma sıkışırsa öteki torklardan kalan bütün pay o kama biner (K7). |
| K7 | **YETERSİZ (arıza hali): pres aşırı yük koruması** | Burç ağızda takılırsa (kalan 15 mm) sınırlayıcı presi **korumaz**: makara 5 900 N, Hertz 1323 MPa (sınır 1200), makara pimi 480 MPa (sınır 300). İnce sert engelde disk yay 2,5 mm sonra kapanır, elastik hesap 40 kN verir; manivela ve alt kiriş daha önce akar (bölüm 6). | **ZORUNLU:** çekme çubuğuna 1 300 N ön yüklü, 30 N/mm, en az 17 mm (öneri 20 mm) esneyen, **iki yönlü dayamalı** yay kovanı. Makara 3 070 N'a, koç üst sınırı 8,3 kN'a iner. Alt kiriş 2x10 sac ise yüksekliği 40 mm olmalı. |
| K8 | **YETERSİZ (arıza hali): z60 kaması, göbek 20 mm** | Tepede 84 MPa yeterli, sınırlayıcı kayarken 122 MPa. Sınır 100 MPa. | Göbek ve kama boyu en az 25 mm (98 MPa, sınırda); yer varsa 30 mm (81 MPa). Yandaki aralık burçları kısalır. |
| K9 | **Eksik koruma (arıza hali): öteki kamlar** | Aynı mekanizma öteki kamlarda da geçerli. Tek başına sıkışırsa, en elverişli açıda bile, yalnız sınırlayıcıyla: salınım 4 710 N, Hertz 1202, makara pimi 384 MPa; üst platform 5 020 N, Hertz 1237, makara pimi 409 MPa; tahliye kaldırıcı 6 220 N, Hertz 1384, makara pimi 507 MPa; burç itici 4 470 N, Hertz 1175, makara pimi 364 MPa. Sınır 1200 ve 300 MPa. Burç iticide bu yalnız kamın sürdüğü geri stroktur. Strok uçlarında kuvvet daha büyüktür. | Açık madde. Bu kollara da yaylı kaçma ya da kesme pimi (mühendislik tahmini). Boyutlandırılmadı. |

Düzeltmelerin hiçbiri kinematik.py dosyasını değiştirmez. Önerilen yeni boyutların modele sığdığı CAD'de ölçülmedi.

## 3 · Varsayımlar (hepsi mühendislik tahmini)

- Çıkışa indirgenmiş kütleler [kg]: kaldırma 3,7, kavrama çubuğu 0,6, kremayer 0,55, platform 2,7, kaldırıcı 0,8, itici 0,9, ayırıcı 0,9, burç itici 0,6, koç 1,5. Kol payları dahildir.
- Robot dönen ataleti 0,012 kg·m². Kaynak: kurulum/a21, a22 ve a23 betiklerindeki ölçülerle hacim toplamı 0,0095 kg·m² (1,9 kg, parça dahil, çeneler çelik kabul), üstüne yaklaşık %25 pay. MIMARI.md'deki 0,03 değeri yerine kullanıldı.
- Sürtünme: kol yatağı ve uç yarığı verimi 0,88; pres zincirinde pim µ 0,10 ve ayrıca 0,92; kızaklarda 3 ile 10 N; boşta ana mil 0,6 N·m; tabla yatağı 0,3 N·m.
- Verim: düz dişli 0,97, kayış 0,96, redüktör 0,94, çapraz helis 0,80. Motorun rotor ataleti tepeyi yumuşatır, hesaba katılmadı (güvenli taraf).
- Pres: koç kuvveti son 15 mm'de 0'dan 1500 N'a doğrusal. Platformda son 5 mm'de 60 N.
- Kavrama: çene başına 60 N, iki eğik yarığın verimi 0,60. Çubukta 125 N (kapalı) ile 149 N (açık) gerekir.
- Yatak ve ayak yerleri `kurulum/a11_yataklar.py` ve `a12_tahrik.py` dosyalarından okundu, ölçülmedi. Yataklar basit mesnet alındı.
- Malzeme: C45 Re 370, Rm 630 MPa (Rm tipik), düzeltilmiş sürekli dayanım 195 MPa, kama kanalı çentik katsayısı 2,0 eğilme ve 1,7 burulma.
- Emniyet katsayıları: miller 2,0 (yorulma), sac ve kollar 3,0 (akma), pim kesmesi MIMARI.md sınırı 120 MPa, yay kapama kuvvetinde ayırıcı kuvvetlere 1,3 ve en az 40 N artık temas.

## 4 · Kam yükleri ve kapama yayları

Yay kuvveti makara ekseninde (kol yarıçapı 60 mm) tanımlıdır. Yay başka bir r yarıçapına bağlanırsa kuvvet 60/r, yay katsayısı (60/r)² ile çarpılır. Öteleme takipçilerinde doğrudan kızaktadır.
Ön yük, makara alt dairedeyken geçerlidir. Yay katsayısı ön yük / 40 mm seçildi. Kuvvetler analitik hesap, tel ölçüleri mühendislik tahminidir (EN 10270-1 SH tel, izin verilen kayma 0,45 Rm).

| kam | yay ön yükü [N] | k [N/mm] | en çok yay [N] | makara yolu [mm] | en küçük temas [N] | en büyük temas [N] | kam torku [N·m] | çıkış hız / ivme [m/s, m/s²] | Hertz [MPa] | tel x ort. çap x sarım |
|---|---|---|---|---|---|---|---|---|---|---|
| Kaldırma | **530** | 13,25 | 752 | 16,7 | 45 | 1009 | -21,6 … 30,3 | 0,33 / 3,5 | 610 | Ø4,5 x 29,2 x 13 |
| Salınım | **130** | 3,25 | 183 | 16,2 | 50 | 254 | -2,9 … 5,1 | 0,18 / 1,5 | 263 | Ø2,0 x 12,0 x 29 |
| Kavrayıcı | **60** | 1,50 | 89 | 19,4 | 40 | 698 | -15,7 … 21,7 | 0,33 / 3,5 | 506 | Ø1,6 x 12,8 x 21 |
| Üst platform | **190** | 4,75 | 241 | 10,7 | 49 | 411 | -1,8 … 3,4 | 0,18 / 1,7 | 360 | Ø2,25 x 12,4 x 29 |
| Pres | **180** | 4,50 | 260 | 17,8 | 41 | 1898 | -3,6 … 30,8 | 0,17 / 1,6 | 766 | Ø2,5 x 16,2 x 21 |
| Tahliye kaldırıcı | **40** | 1,00 | 49 | 8,9 | 51 | 109 | -1,0 … 1,8 | 0,25 / 2,5 | 186 | Ø1,6 x 12,8 x 32 |
| Tahliye itici | **90** | 2,25 | 114 | 10,5 | 42 | 165 | -1,0 … 3,0 | 0,37 / 3,5 | 223 | Ø1,6 x 10,4 x 26 |
| Parça ayırıcı | **100** | 2,50 | 130 | 12,1 | 44 | 191 | -1,3 … 4,0 | 0,39 / 3,7 | 246 | Ø1,6 x 8,8 x 39 |
| Burç itici | **70** | 1,75 | 91 | 11,8 | 46 | 118 | -1,2 … 2,4 | 0,27 / 2,5 | 199 | Ø1,6 x 12,8 x 18 |

En küçük temas, ayırıcı kuvvetler 1,3 katına çıkarılmış ve sürtünme ters yönde alınmış haldir; dokuz kamda da sıfırdan büyüktür (analitik hesap).

- Yayın çekme yönü: üst pivot kolları makarayı aşağı, platform kolu makarayı yukarı, iki ön kızak makarayı +Y yönünde kama bastırır.
- Kaldırma yayı büyüktür, çünkü kavrayıcı yayı kolona bağlıyken açık konumda kolonu yukarı iter (149 N yukarı, ağırlık yalnız 36 N aşağı).
- **Öneri (tek yay iki iş):** kavrayıcı yayını kolona değil, kavrama kolu ile gövde arasına bağla. Makara ekseninde 380 N ön yük, 9,5 N/mm, en çok 564 N (Ø3,6 x 19,8 x 23). Kaldırma yayı 530 N'dan 40 N'a iner, tepe tork 68,6 N·m olur. Temas alt sınırı 85 N kalır.
- Her iki yerleşimde de çene parçayı sıkınca kuvveti parça taşır. Bu yerleşimde kavrama makarası kapalı konumda kamdan 0,2 ile 0,3 mm ayrılmalıdır; bu istenen bir boşluktur, temas kaybı hatası değildir.
- Burç itici ve parça ayırıcı iş strokunu yayla yapar: sıkışmada itme kuvveti en çok 24 N ve 24 N ile sınırlı kalır (analitik hesap).
- Kavrama kayma emniyeti: V çenede tutma 20,8 N, en büyük ihtiyaç 2,2 N, emniyet 9,4 (µ 0,15). Hedef 35 N'a inerse 5,5 kalır.

## 5 · Ana mil torku, motor ve tahrik

Yöntem: her kolda T = Σ F·dx/dθ, atalet kuvveti m·x''·ω². Tepe anında pres 30,6, kavrayıcı 21,6, kaldırma 12,8, ayırıcı 3,9, tahliye itici 2,5, makara ve yatak kaybı 3,6 N·m verir. Pres basarken robotun açık çeneyle kalkması (176° ile 228°) aynı ana denk gelir. Tepeyi atalet değil, yaylar ve pres belirler.

| senaryo | tepe [N·m] | RMS [N·m] | en düşük [N·m] | kaldırma yayı [N] | sınıf |
|---|---|---|---|---|---|
| Temel (bu rapor) | 75,8 | 23,3 | -28,5 | 530 | analitik hesap |
| Sürtünme yüksek: kol verimi 0,80, pim µ 0,15 | 83,9 | 25,4 | -26,3 | 560 | analitik hesap |
| Kavrama hedefi 60 N yerine 35 N | 66,3 | 19,6 | -21,2 | 330 | analitik hesap |
| Kavrayıcı yayı kol ile gövde arasında (60 N) | 68,6 | 20,4 | -23,0 | 40 | analitik hesap |
| İkisi birden (35 N ve kol yayı) | 61,0 | 17,7 | -17,2 | 40 | analitik hesap |

- Motor: 0,25 kW ile tepe / anma 1,09, RMS / anma 0,32. 0,18 kW ısıl olarak yeter ama tepe / anma 1,51 olur, sınırlayıcıyı kaydıracak pay az kalır. Öneri 0,25 kW, devrilme torku en az 2 x anma (tipik, katalogdan doğrulanmadı).
- Toplam oran 7,5 x 2 x 3 = 45, 1350 dev/dk ile ana mil 30,0 dev/dk, çevrim 2,00 s (analitik hesap).
- Redüktör: tepe çıkış 13,6 N·m, seçimde en az 20 N·m anma ve 444 N radyal yük (HTD8M 36:72 ile) aranmalı; sınırlayıcı kayarken 19,7 N·m ve 644 N olur.
- Kayış: küçük kasnakta sarım 170°, kavrayan diş 9,4. Mil yükü 1,5 x çekme kuvveti alındı (tahmin).
- Kayış, sınırlayıcı kayarken de tutmalı: sınırlayıcı kasnak ile ara mil arasındadır, kayma torkunu kayış taşır. Seçenek tablosu bu bölümün sonunda.
- Düz dişli: teğetsel 1264 N, radyal 460 N. Sınırlayıcı kayarken diş kökü 142 MPa.
- Helis dişli: teğetsel ve eksenel 41 N. Çapraz eksenli dişli noktasal temaslıdır, yalnız bu küçük yük için uygundur.
- Tork işaret değiştirir (-28,5 N·m). Dişli boşluğu taraf değiştirir, hafif vuruntu olur. Bütün kamlar aynı milde olduğundan birbirine göre faz bozulmaz.
- Doğruluk kontrolü: kam torku sanal işle ve temas kuvvetinin momentiyle iki yoldan hesaplandı, en büyük fark 1e-14 N·m; yay işinin çevrim toplamı 6e-09 J (analitik hesap).

**Kayış seçenekleri** (kuvvetler analitik hesap; N/mm sınırları tipik değer, katalogdan doğrulanmadı)

| kayış | kasnaklar [mm] | tepe tork [N/mm] | sınırlayıcı kayarken [N, N/mm] | sınır [N/mm] | sonuç |
|---|---|---|---|---|---|
| HTD5M 20:40, 15 mm (mevcut) | Ø31,8 / Ø63,7 | 56,9 | 1237, 82,5 | 14 | **YETERSİZ** |
| HTD5M 30:60, 25 mm | Ø47,7 / Ø95,5 | 22,7 | 825, 33,0 | 14 | **YETERSİZ** |
| HTD8M 24:48, 30 mm (önceki öneri) | Ø61,1 / Ø122,2 | 14,8 | 644, 21,5 | 16 | **YETERSİZ** |
| HTD8M 24:48, 50 mm | Ø61,1 / Ø122,2 | 8,9 | 644, 12,9 | 16 | yeterli |
| **HTD8M 36:72, 30 mm (yeni öneri)** | Ø91,7 / Ø183,3 | 9,9 | 430, 14,3 | 16 | yeterli |

- 36:72 seçildi: dar kalır, mil yükünü de azaltır. 24:48, 50 mm de dayanır ama kasnağı konsolda daha dışarı taşır. Sınırlayıcı ayarı bu yüzden düşürülmedi; 24:48, 30 mm için 82 N·m'ye inmek gerekirdi, tepe tork 75,8 N·m iken pay kalmaz.
- Ø183 kasnak y = 20, z = 150 merkezinde z = 58 ile 242 arasını kaplar (analitik hesap). Yerleşim ve muhafaza boşluğu CAD'de ölçülmedi. 800 mm boyun ve 36/72 dişin stokta olduğu katalogdan doğrulanmadı.

## 6 · Pres

| kalan yol [mm] | α [°] | koç/diz MA ideal | koç/diz MA sürtünmeli | koç/makara MA ideal | koç/makara MA sürtünmeli | koç kuvveti [N] | makara yolu kuvveti [N] | ana mil torku [N·m] |
|---|---|---|---|---|---|---|---|---|
| 35,0 | 47,1 | 0,49 | 0,47 | 0,24 | 0,21 | 0 | 0 | 0,0 |
| 30,0 | 43,5 | 0,55 | 0,52 | 0,26 | 0,23 | 0 | 0 | 0,0 |
| 25,0 | 39,5 | 0,62 | 0,59 | 0,29 | 0,26 | 0 | 0 | 0,0 |
| 20,0 | 35,2 | 0,71 | 0,68 | 0,34 | 0,30 | 0 | 0 | 0,0 |
| 15,0 | 30,4 | 0,85 | 0,81 | 0,40 | 0,35 | 0 | 0 | 0,0 |
| 10,0 | 24,8 | 1,07 | 1,02 | 0,51 | 0,44 | 500 | 1 137 | 19,7 |
| 5,0 | 17,6 | 1,56 | 1,45 | 0,74 | 0,63 | 1 000 | 1 586 | 26,4 |
| 4,0 | 15,8 | 1,75 | 1,62 | 0,83 | 0,70 | 1 100 | 1 564 | 25,1 |
| 3,0 | 13,7 | 2,03 | 1,85 | 0,96 | 0,81 | 1 200 | 1 488 | 22,6 |
| 2,0 | 11,3 | 2,48 | 2,22 | 1,17 | 0,97 | 1 300 | 1 340 | 18,5 |
| 1,0 | 8,3 | 3,41 | 2,96 | 1,62 | 1,30 | 1 400 | 1 081 | 12,1 |
| 0,5 | 6,2 | 4,56 | 3,79 | 2,17 | 1,66 | 1 450 | 872 | 7,6 |
| 0,0 | 3,0 | 9,52 | 6,71 | 4,56 | 2,96 | 1 500 | 507 | 0,0 |

Tablo analitik hesaptır; makara kuvveti ve tork yalnız pres süreç yükünü içerir (yay ve atalet hariç). Son satırda tork 0, çünkü kam bekleme dairesine girer. Son 5 mm'de koç/diz avantajı 1,6 değerinden 9,5 değerine çıkar.

**Ölü nokta.** Alt konumda α = 3,00°, diz ölü noktanın 2,88 mm gerisinde.
- Ölü noktaya varmak için makaranın 1,38 mm fazla itilmesi gerekir. Zincirdeki toplam boşluk ve imalat hatası makarada 0,1 ile 0,3 mm beklenir (mühendislik tahmini) ve boşluk stroku azaltır yönde çalışır. Kinematik θ'nın hiçbir yerinde α 3°'nin altına inmez; mekanizma ölü noktayı geçmez.
- Pim sürtünmesinin açı karşılığı 1,25°. α bundan büyük olduğu için toggle kendini kilitlemez, dönüşte yayla açılır. Alt beklemede kuvveti kam taşır: 1500 N için makarada 507 N.
- Hassasiyet: makarada 0,1 mm hata α'yı 0,22° değiştirir, koçu ise yalnız 0,022 mm. D16 için ±0,10° tolerans, D14 koç konumundan çok daha zordur.
- α = 3° ile 0° arasında koç yolu yalnız 0,151 mm. Strok sonu ayarı diz tarafından değil, koç ucundaki vidadan yapılmalı.
- α sıfıra yaklaşırsa kuvvet sınırsız büyür; koruma koç içindeki yay paketidir.

**Kuvvetler ve gerilmeler** (strok boyunca en büyük, sürtünmeli, analitik hesap; kesiti "öneri" olanlar tahmin)

| eleman | kuvvet | gerilme / ölçü |
|---|---|---|
| Toggle kolu, basma | 1506 N, kalan 0,0 mm | öneri 20 x 12: 6,3 MPa, delik kesitinde 15,7 MPa |
| Toggle kolu, burkulma | narinlik 16 | Euler 1 973 kN, emniyet 1000'den büyük; akma belirler |
| Pim Ø12, çift kesme | 1506 N | kesme 6,7 MPa, yüzey basıncı 10,5 MPa (göz 12 mm) |
| Koç kızağı yan kuvveti | 317 N, kalan 5,2 mm | kılavuz boyu en az 2 x koç çapı |
| Diz çekme kolu (diz ile çan kolu) | 688 N, kalan 4,9 mm | Ø12 pimde kesme 3,0 MPa |
| Çan kolu mafsalı B | 1253 N, kalan 4,9 mm | M = 62,0 N·m; 12 mm kalınlıkta Ø20 delikli göbek yüksekliği en az 29 mm |
| Çekme çubuğu (293 mm), baskıda çekme | 1031 N, kalan 5,0 mm | M8 diş dibinde (36,6 mm²) 28 MPa |
| Çekme çubuğu, dönüşte basma | -75 N, θ = 347°; inişin yüksüz kısmında -14 N | koçu yay kaldırır, çubuk basmaya geçer. Euler (Ø6,8 dip) 2 600 N, burkulma sorunu yok |
| Manivela (pres kolu) | M = 110,3 N·m | göbek 67 MPa, kol dibi 82 MPa (Ø38/Ø26, t = 10) |
| Pres makarası ve pimi Ø10, konsol 8 mm | 1 898 N | konsol eğilme 155 MPa; sıkışma halleri aşağıdaki tabloda. Sert pim (100Cr6) şart |

**Aşırı yük paketi.** Koç içinde, koç ucu ile alt mafsal arasında, 1 875 N ön yüklü disk yay. Ön yükün altında rijittir. Ölçüler Almen-Laszlo formülüyle hesaplandı (analitik hesap), stok ölçüsü katalogdan doğrulanmadı.

| disk (De x Di x t, h0) | adet, seri | ön yük ezilmesi [mm] | kalan esneme [mm] | esneme sonu kuvvet [N] | ön yüklü boy [mm] |
|---|---|---|---|---|---|
| 40 x 20,4 x 1,5, 1,15 | 8 | 4,36 | 2,54 | 2 621 | 16,8 |
| 28 x 14,2 x 1,5, 0,65 | 12 | 3,70 | 2,15 | 2 841 | 22,1 |

Sınırlayıcı 110 N·m'de kayarken koçun üretebileceği kuvvet (analitik hesap): kalan 15,0 mm'de 2 000 N, kalan 10,0 mm'de 2 000 N, kalan 5,0 mm'de 2 500 N, kalan 2,5 mm'de 4 200 N, kalan 1,5 mm'de 6 800 N.
Bu kuvvetler sürtünmelidir; üst sınır için alttaki tabloya bakın.

**YETERSİZ (arıza halleri, K7).** Tork sınırlayıcı presi tek başına korumaz.
- **Burç ağızda takılırsa** (kalan 15 mm, θ = 185,5°) öteki mekanizmalar yalnız 15,4 N·m alır, 110 N·m'nin kalan 94,6 N·m'si pres kamına biner.
- **İnce sert engelde** (yaklaşık 2,5 ile 4,5 mm) disk yay kapanır, toggle ise kapanmaya devam eder. Kam alt bekleme dairesine yaklaşınca tork sıfıra gittiği için sınırlayıcı kaymaz, kuvveti yalnız çerçeve esnekliği belirler.

Koç kuvveti sürtünmesiz üst sınırdır (sürtünmeli değer parantezde). Alt kiriş, Ø12 pim ve göz bu üst sınırla; makara, Hertz, makara pimi, göbek ve kama sürtünmeli zincirle hesaplandı. Hepsi analitik hesap, statik ve doğrusal elastik; akma sonrası gerilmeler gerçek değer değil, aşımın göstergesidir.

| durum | koç kuvveti [kN] | makara [N] | pres kamı Hertz [MPa] | makara pimi [MPa] | manivela göbeği [MPa] | pres kamı kaması [MPa] | alt kiriş 35 mm [MPa] | Ø12 pim kesme [MPa] | toggle gözü [MPa] |
|---|---|---|---|---|---|---|---|---|---|
| ağızda sıkışma, yalnız sınırlayıcı | 2,4 (2,0) | 5 900 | 1323 | 480 | 216 | 175 | 28 | 11 | 25 |
| ağızda sıkışma, **yaylı çubuk** | 1,0 (1,0) | 3 070 | 977 | 250 | 113 | 81 | 12 | 5 | 11 |
| ince engel, disk yay + sınırlayıcı | 40,4 (33,8) | 13 320 | 2029 | 1085 | 489 | 179 | 459 | 179 | 421 |
| ince engel, bunlara ek **yaylı çubuk** | 8,3 (5,9) | 2 730 | 920 | 222 | 100 | 70 | 94 | 37 | 86 |

Sınırlar: Hertz 1200, makara pimi 300, manivela 370 (akma), kama 100, alt kiriş 78 (akma/3), pim kesmesi 120, toggle gözü 123 MPa.

- Yaylı çubuk **zorunludur**: 1 300 N ön yük, 30 N/mm. Normal çalışmada en çok 1 031 N taşır, esnemez. Yalnız ön yük alınırsa makara 2 270 N'da kalır; yay katsayısıyla strok sonunda çubuk 1 798 N'a, makara 3 070 N'a çıkar.
- Ağızda sıkışmada kovanın 16,6 mm uzaması gerekir. Raporun önceki "en az 10 mm" değeri yetmezdi; öneri 20 mm. Örnek yay Ø7,0 tel, Ø38,0 ortalama çap, 14,9 sarım, ön yüklü boy yaklaşık 140 mm (mühendislik tahmini, katalogdan doğrulanmadı).
- Kovan **iki yönlü dayamalı** olmalı: dönüşte çubuk 75 N basma taşır, tek yönlü çekme elemanı koçu kaldıramaz.
- Yaylı çubukla ana mil torku sıkışmada en çok 88,6 N·m olur, sınırlayıcı (110 N·m) kaymaz ve makine durmaz. Kovan uzayınca motoru kesen bir durdurma anahtarı önerilir (mühendislik tahmini, hareket senkronuna karışmaz).
- Alt kiriş: 8,3 kN üst sınırında 2x10 sac ve 35 mm yükseklik 94 MPa verir, 78 sınırını aşar ama akmaya uzaktır. 40 mm yükseklikle 77,7 MPa, tam sınırda. kurulum/a30_pres.py betiğindeki kesit (36 mm dolu + 2x10 sac, 32 mm yüksek) basit mesnet üst sınırıyla 64 MPa, yeterli.

**Geçme kuvveti (Lamé, çelik parça Ø40/Ø20, bronz burç Ø20/Ø14, boy 20, analitik hesap)**

| sıkılık [µm] | µ 0,08 [N] | µ 0,12 [N] |
|---|---|---|
| 2 | 306 | 459 |
| 5 | 765 | 1 148 |
| 8 | 1 225 | 1 837 |
| 18 | 2 756 | 4 133 |
| 35 | 5 358 | 8 037 |

## 7 · O-çerçeve ve örs yolu (1500 N)

Çerçeve ölçüleri MIMARI.md'de yalnız "2x10 mm sac" olarak var. Aşağıdaki kesitler ve 250 mm kolon ekseni, 308 mm kiriş ekseni aralığı mühendislik tahminidir; gerilme ve yaylanma düzlem çerçeve hesabıdır (analitik hesap). Sınır 235/3 = 78 MPa.

| üst kiriş / alt kiriş / kolon yüksekliği [mm] | alt kiriş [MPa] | kolon [MPa] | üst kiriş [MPa] | yaylanma [mm] | sonuç |
|---|---|---|---|---|---|
| 30 / 25 / 25 | 34,1 | 12,5 | 27,1 | 0,100 | yeterli |
| 40 / 35 / 30 | 18,7 | 7,1 | 15,7 | 0,044 | yeterli |
| 50 / 35 / 35 | 17,0 | 7,1 | 10,7 | 0,032 | yeterli |
| 50 / 35 / 45 | 15,2 | 5,6 | 9,7 | 0,026 | yeterli |
| 50 / 40 / 35 | 14,0 | 5,7 | 10,4 | 0,027 | yeterli |

- 50 / 35 / 35 kesitinde toplam yaylanma yaklaşık 0,048 mm: çerçeve 0,032, toggle kolları 0,003, örs, yuva ve parça 0,001, pim ezilmesi 0,012 (son değer mühendislik tahmini). Koç konumu ±0,10 mm içinde kalır; ayar yük altında yapılmalı.
- 1500 N üst mafsal, toggle, koç, parça, yuva, örs, alt kiriş ve kolonlar içinde kapanır, tabla yatağına gitmez. Bunun için yuva altı ile örs arasındaki boşluk dalga yayın esnemesinden küçük olmalı (öneri 0,2 ile 0,3 mm).
- Örs devre dışı kalırsa 100 mm kolda 150 N·m devirme oluşur, iki 6009'a 5 769 N düşer. Yatak statik olarak dayanır (C0 14,6 kN tipik), ama tabla eğilir; çalışma durumu olarak kabul edilmez.
- Sac deliklerinde Ø12 pim yüzey basıncı 6,2 MPa.

## 8 · Miller ve yataklar

| mil | yatak x [mm] | en büyük eğilme [N·m] | burulma [N·m] | gereken Ø [mm] | seçilen | sınıf |
|---|---|---|---|---|---|---|
| Ana kam mili | -225, -154, 120, 290 | 58,2 (x = -154) | 72,2 | 23,6 | Ø30 | analitik hesap |
| Ara mil | -225, -154 | 36,2 (x = -225) | 26,1 | 19,6 | Ø20 | analitik hesap |
| Dik Cenevre mili | z 106, 213 | 1,3 | 0,7 | 6,5 | Ø20 | analitik hesap |
| Üst pivot mili | -125, -70, -25,5, 25,5, 120, 290 | 35,1 (x = -96) | 0 | 13,8 | Ø20 | analitik hesap |
| Alt pivot mili | -25,5, 25,5 | 3,6 | 0 | 6,4 | Ø20 | analitik hesap |
| Ön pivot mili | 110, 275 | 5,4 | 0 | 7,4 | Ø20 | analitik hesap |

Ana mil eşdeğer gerilmesi 32 MPa, en büyük sehim 0,017 mm. Üst pivot mili sehimi 0,023 mm.
Pivot millerinde kuvvet mile yalnız kol burcundan geçer; makara kaçıklığının kuvvet çifti 12 mm burçta 8 mm kolla alındı (üçgen basınç). Çift tek noktada toplansaydı 43,0 N·m ve Ø14,8, K3'teki 30 mm burçla 24,0 N·m olur. Ağızda sıkışmada, yalnız sınırlayıcıyla, kuvvet oranından yaklaşık 109 N·m ve 139 MPa; akmanın altında (analitik hesap).

| 6006 yatağı x | eşdeğer yük [N] | en büyük yük [N] | L10h [saat] | statik emniyet | sınıf |
|---|---|---|---|---|---|
| -225 | 214 | 418 | 100 000 üstü | 19,8 | analitik hesap |
| -154 | 1220 | 3 053 | 100 000 üstü | 2,7 | analitik hesap |
| 120 | 714 | 1 159 | 100 000 üstü | 7,2 | analitik hesap |
| 290 | 461 | 653 | 100 000 üstü | 12,7 | analitik hesap |

6006 için C 13,3 kN, C0 8,3 kN alındı (tipik, katalogdan doğrulanmadı). Pres makarası: eşdeğer 850 N, en büyük 1 898 N, C = 4 kN iğne burçla 15 900 saat, kaldırma makarası 35 800 saat (C tipik). Ø24/Ø10 makara düz burçlu yapılırsa yüzey basıncı 16 MPa olur; iğne burç önerilir.

## 9 · Cenevre

- Tabla ataleti 0,0432 kg·m² (analitik hesap): plaka 0,0162, yuvalar 0,0124, altı parça ve burç 0,0107, çark 0,0028, göbek ve mil 0,0011. Yuva kütlesi 0,2 kg MIMARI.md değeridir.
- Tabla torku -0,28 … 0,88 N·m, ana mildeki payı en çok 0,93 N·m, pim kuvveti 15,6 N, pim eğilmesi 2,5 MPa (analitik hesap).
- Tabla dönerken sıkışırsa ve 110 N·m'nin hepsi dik mile giderse: pim 2 200 N, Ø8 pimde 350 MPa, dik milde 223 MPa, helis diş kökünde 390 MPa. Pim ve mil dayanır, helis dişli sınırdadır. Normal tork 1 N·m'nin altında olduğundan helis dişliye 10 N·m'lik ayrı bir emniyet (kesme pimi) önerilir (mühendislik tahmini).

## 10 · Kontrol tablosu

| kontrol | değer | sınır | sonuç | sınıf |
|---|---|---|---|---|
| Ana mil çapı Ø30 (gereken) | 23,6 mm | en çok 30,0 mm | yeterli | analitik hesap |
| Ara mil çapı Ø20 (gereken) | 19,6 mm | en çok 20,0 mm | yeterli, sınırda | analitik hesap |
| Dik Cenevre mili Ø20 (gereken) | 6,5 mm | en çok 20,0 mm | yeterli | analitik hesap |
| Üst pivot mili Ø20 (gereken) | 13,8 mm | en çok 20,0 mm | yeterli | analitik hesap |
| Alt pivot mili Ø20 (gereken) | 6,4 mm | en çok 20,0 mm | yeterli | analitik hesap |
| Ön pivot mili Ø20 (gereken) | 7,4 mm | en çok 20,0 mm | yeterli | analitik hesap |
| Redüktör çıkış mili Ø14 (gereken) | 19,5 mm | en çok 14,0 mm | **YETERSİZ** | analitik hesap |
| Kayış HTD5M 15 mm çekme kuvveti | 853 N | en çok 210 N | **YETERSİZ** | analitik hesap |
| Önerilen HTD8M 36:72, 30 mm, sınırlayıcı kayarken | 14,3 N/mm | en çok 16,0 N/mm | yeterli | analitik hesap |
| Pres kolu burcu kenar basıncı (boy 12) | 63,6 MPa | en çok 25,0 MPa | **YETERSİZ** | analitik hesap |
| Kaldırma kolu burcu kenar basıncı (boy 12) | 29,9 MPa | en çok 25,0 MPa | **YETERSİZ** | analitik hesap |
| Kavrama kolu burcu kenar basıncı (boy 12) | 22,6 MPa | en çok 25,0 MPa | yeterli | analitik hesap |
| Pres kolu göbek eğilmesi (Ø38/Ø26, t=10) | 67 MPa | en çok 120 MPa | yeterli | analitik hesap |
| Pres kolu kök eğilmesi (23,5 x 10) | 82 MPa | en çok 120 MPa | yeterli | analitik hesap |
| Makara pimi Ø10 konsol eğilmesi | 155 MPa | en çok 300 MPa | yeterli | analitik hesap |
| Toggle pimi Ø12 çift kesme | 6,7 MPa | en çok 120,0 MPa | yeterli | analitik hesap |
| Toggle pimi yüzey basıncı (göz 12 mm) | 10,5 MPa | en çok 25,0 MPa | yeterli | analitik hesap |
| Toggle kolu basma (20x12, delik düşülmüş) | 15,7 MPa | en çok 123,3 MPa | yeterli | analitik hesap |
| Kam-makara Hertz basıncı (pres) | 766 MPa | en çok 1200 MPa | yeterli | analitik hesap |
| Pres kamı Hertz, burç ağızda takılı, yalnız sınırlayıcı | 1323 MPa | en çok 1200 MPa | **YETERSİZ** | analitik hesap |
| Aynı durumda makara pimi eğilmesi | 480 MPa | en çok 300 MPa | **YETERSİZ** | analitik hesap |
| Pres kamı Hertz, burç ağızda takılı, yaylı çekme çubuğuyla (öneri) | 977 MPa | en çok 1200 MPa | yeterli | analitik hesap |
| Aynı durumda makara pimi eğilmesi (öneri) | 250 MPa | en çok 300 MPa | yeterli | analitik hesap |
| İnce sert engel, yaylı çubuk, alt kiriş 2x10 sac, 35 mm yüksek | 94 MPa | en çok 78 MPa | **YETERSİZ** | analitik hesap |
| Aynı, alt kiriş kurulum/a30 kesiti 56 x 32 | 64 MPa | en çok 78 MPa | yeterli | analitik hesap |
| Düz dişli diş kökü, z20 (Lewis, KA 1,5) | 147 MPa | en çok 250 MPa | yeterli | analitik hesap |
| Düz dişli yan yüz basıncı (sert 16MnCr5) | 842 MPa | en çok 1200 MPa | yeterli | analitik hesap |
| Helis dişli diş kökü (Lewis) | 5 MPa | en çok 150 MPa | yeterli | analitik hesap |
| z60 kaması 8x7 yüzey basıncı, göbek 20 mm | 84 MPa | en çok 100 MPa | yeterli | analitik hesap |
| Aynı, sınırlayıcı kayarken | 122 MPa | en çok 100 MPa | **YETERSİZ** | analitik hesap |
| Aynı, sınırlayıcı kayarken, göbek 25 mm (öneri) | 98 MPa | en çok 100 MPa | yeterli, sınırda | analitik hesap |
| Cenevre pimi Ø8 konsol eğilmesi | 2,5 MPa | en çok 300,0 MPa | yeterli | analitik hesap |
| 6006 yatağı L10h (en yüklü, x=-154) | 719 117 saat | en az 20 000 saat | yeterli | analitik hesap |
| Pres makarası L10h (C = 4 kN iğne burç) | 15 890 saat | en az 10 000 saat | yeterli | analitik hesap |
| Motor 0,25 kW: tepe tork / anma | 1,09  | en çok 1,60  | yeterli | analitik hesap |
| Motor 0,25 kW: RMS tork / anma | 0,32  | en çok 1,00  | yeterli | analitik hesap |
| Burç geçme kuvveti, H7/p6 orta sıkılık 18 µm, µ 0,12 | 4133 N | en çok 1500 N | **YETERSİZ** | analitik hesap |

Sınır değerler mühendislik tahminidir (tipik izin verilen değerler, katalogdan ya da standarttan doğrulanmadı); Hertz 1200 ve pim kesmesi 120 MPa MIMARI.md'den alındı.

## 11 · Doğrulanmayanlar

- Kütleler, atalet ve kesitler CAD'den ölçülmedi. Model bitince V sözlüğündeki kütleler ölçülen değerlerle değiştirilip betik yeniden çalıştırılmalı.
- Titreşim, darbe, kol burulma esnekliği, kayış esnemesi ve makara kenar yükü hesaplanmadı. Sonlu elemanlar analizi yapılmadı.
- Diş hesabı basit Lewis ve Hertz düzeyindedir, ISO 6336 değildir.
- Yay, disk yay, kayış, rulman ve motor değerleri üretici kataloğuyla karşılaştırılmadı.
- Yaylı çubuk kovanının, 36:72 kasnakların, 25 mm z60 göbeğinin ve 30 mm pres burcunun yerleşimi CAD'de denenmedi. `kurulum/` betiklerinden okunan ölçüler CAD ölçümü değildir.
- Sıkışma hesapları statiktir. Motor rotoru ve dönen kütlelerin darbe payı eklenmedi; gerçek tepe daha yüksek olabilir.

## 12 · Bağımsız denetim

Sekiz bulgunun hepsi bağımsız yeniden hesaplandı. Sayılar analitik hesaptır.

| no | bulgu | karar | sonuç |
|---|---|---|---|
| 1 | Burç ağızda takılırsa sınırlayıcı presi korumaz | Doğru, düzeltildi | Eski 4 469 N, 1175 MPa, 364 MPa; yeni 5 896 N, Hertz 1323 MPa, makara pimi 480 MPa: YETERSİZ. Yaylı çubuk zorunlu yazıldı (K7). Denetçinin 2200 N değeri yalnız ön yük içindir (2 270 N); yay katsayısıyla 3 070 N, Hertz 977 MPa. Ek düzeltme: kovan yolu 10 değil en az 17 mm. |
| 2 | HTD8M 24:48, 30 mm sınırlayıcı kayarken aşılır | Doğru, düzeltildi | 644 N = 21,5 N/mm, sınır 16. Yeni öneri HTD8M 36:72, 30 mm: 430 N = 14,3 N/mm. Ayar 110 N·m kaldı. |
| 3 | Üst pivot mili momenti düşük | Doğru, düzeltildi | 21,1 yerine 35,1 N·m, gereken Ø13,8 (denetçi 33,9 ve Ø13,6; küçük fark burçtaki çift kolu varsayımından). Ø20 yeterli. Alt pivot 1,5 yerine 3,6 N·m, Ø6,4. |
| 4 | 5,0 kN üst sınır değil | Doğru, daha da büyük | Denetçinin 6,2 ve 21,1 kN değerleri de üst sınır değil: kuvvet alt konumda (α = 3°) en büyüktür. Sürtünmesiz üst sınır yaylı çubukla 8,3 kN, çubuksuz 40 kN. Bu yüzden 35 mm yüksek 2x10 sac alt kiriş 94 MPa ile 78 sınırını aşar; 40 mm ya da a30 kesiti gerekir. |
| 5 | Çekme çubuğu 'hep çekmede' değil | Doğru, düzeltildi | Dönüşte -75 N (θ = 347°), inişte -14 N. Kovan iki yönlü dayamalı yazıldı. |
| 6 | z60 kaması sınırlayıcı kayarken aşılır | Doğru, düzeltildi | 122 MPa, sınır 100: YETERSİZ (K8). Göbek 25 mm ile 98 MPa. |
| 7 | Robot dönen ataleti hesaplanmamış | Doğru, düzeltildi | Betik ölçülerinden 0,0095 kg·m² (denetçi yaklaşık 0,011), payla 0,012 kullanıldı. Salınım yayı 230 N'dan 130 N'a indi, tepe tork 76,0 yerine 75,8 N·m. |
| 8 | K3 başlığı kavrama kolunu da yetersiz sayıyor | Doğru, düzeltildi | Yetersiz olan pres 63,6 ve kaldırma 29,9 MPa. Kavrama 22,6 MPa ile yeterli, 20 mm burç yalnız öneri. |

Denetim sırasında çıkan ek maddeler: yaylı çubukla sıkışmada sınırlayıcı kaymaz, makine durmaz (en çok 88,6 N·m, bölüm 6); öteki kamlarda tek başına sıkışma koruması eksik (K9).
