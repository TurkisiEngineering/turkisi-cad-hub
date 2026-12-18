# P18 Talaş siperi (esnek kollu) — notlar

## Güncel durum
- 11 gövdenin hepsi kuruldu, montaj şartname konumunda kuruldu. Dosyalar ve STEP'ler kaydedildi.
- Montaj toplamı kabul değerleriyle 4 basamakta aynı: V 13,6735 / 13,6734 in³, A 177,000 / 177,000 in², ağırlık merkezi (3,1045; −3,1030; −0,1051) aynı, dış kutu aynı.
- Girişim yalnız siper × kelepçe arasında: 1,36 mm³. Şartname de bu değeri veriyor.
- Bilerek yapılan tek geometri sapması H3 somunda (aşağıda, "Kararlar" madde 4).

## Dosyalar (kod = proje dışı tarih kodu)
| Kod | Dosya | Gövde | Adet |
|---|---|---|---|
| 261218-033 | Talaş Siperi Plakası | P01 | 1 |
| 261218-034 | Siper Kelepçesi | P02 | 1 |
| 261218-035 | Altıgen Soketli Tapa | P03 | 1 |
| 261218-036 | Siper Kolu | P04 | 1 |
| 261218-037 | Siper Bağlantı Tabanı | P05 | 1 |
| 261218-038 | Yıldız Başlı Vida No.3-48 | H1-a, H1-b | 2 bileşen |
| 261218-039 | Altıgen Cıvata 1-4-20 UNC | H2-a, H2-b | 2 bileşen |
| 261218-040 | Altıgen Somun 1-4-20 UNC | H3-a, H3-b | 2 bileşen |
| 261218-041 | Talaş Siperi Montajı (SLDASM + montaj STEP) | 11 bileşen, hepsi sabit | 1 |

Her SLDPRT dosyasının yanında aynı adlı bir STEP dosyası var. Dosya düzeyinde şu özellikler yazıldı: `Kod` (yalnız kod), `Adet` 1, `Revizyon` 0, `Tanım`, `HM Malzeme`, `Boyut`.

`Boyut` alanında dış ölçü (mm) var. Sipariş ölçüsü şartnamede yok. Montaja ayrıca `HM Malzeme` = Muhtelif yazıldı.

## Parça çerçeveleri
- **P01:** global çerçevede kuruldu.
- **P02–P05, H2, H3:** kol çerçevesinde kuruldu (parça X = u, Y = v, Z = w). Parçalar yerinde kuruldu, a örnekleri öteleme almaz. Montaj dönüşümünün satırları:
  - parça X → (1/√2, −1/√2, 0)
  - parça Y → (1/√2, 1/√2, 0)
  - parça Z → (0, 0, 1)
- **b örnekleri:** H2-b ve H3-b, w yönünde −1,375 in ötelendi.
- **H1:** vida ekseni parça orijininde. Eksenler kol çerçevesiyle aynı yönde: X = u, Z = vida ekseni. Montajda H1-a (3,14264; −3,14264; 0) noktasına, H1-b (2,70070; −2,70070; 0) noktasına ötelendi.

## Unsur ağaçları
- **P01:** Siper Plakası Taslağı → Siper Plakası (orta düzlem 0,125) → Vida Delikleri (Ø0,15625, tümünden) → Çevre Kenar Radyusları (R0,005; iki yüzün dış çevresi).
- **P02:** Kelepçe Bloğu (u 3,12937…5,32937) → Kol Yuvası Gövdesi (u 4,94937…5,32937) → Kol Yuvası Deliği (Ø0,3925) → Kör Vida Delikleri (Ø0,15625, w 0,3175'e kadar) → Kenar Radyusları (R0,03875).
  - Radyus, delik kenarları dışındaki bütün kenarlara tek unsurla verildi. İçbükey radyus da bu unsurda.
- **P03:** Tapa Gövdesi → Altıgen Soket (0,1875 AA, köşeler R0,025, derinlik 0,125) → Soket Havşası (eksene 60°, yüzde r 0,10439) → Ön Kenar Radyusu (R0,01).
- **P04:** Kol Profili Taslağı → Kol Gövdesi (döndürme).
  - Profil şartnamedeki açık değerlerle kuruldu. Uzak uçtaki merkezler 16,02189 ve 16,18'de. Bu uç, u = 11,13687'ye göre tam ayna değil: yakın bilezik 0,954 in, uzak bilezik 0,754 in. Kabul değerleri bu kurguyla tuttu.
- **P05:** Taban Plakası → Bağlantı Delikleri (Ø0,255) → Ön Somun Yuvaları (Ø0,4325, u 17,13185'e kadar) → Arka Cıvata Başı Yuvaları (u 17,31937'den itibaren) → Arka Kör Delikler (Ø0,2375, u 17,06937'ye kadar) → Kol Yarığı → Yarık Ağzı Çentiği → Ön ve Arka Yüz Kenar Radyusları (R0,01).
  - Kol Yarığı: R0,715 yayıyla sınırlı, tümünden.
  - Yarık Ağzı Çentiği: R0,19625 yarım silindir, eksen v boyunca, arka yüze açık.
- **H1:** Vida Gövdesi ve Uç Pahı → Diş Helisi (48 diş/in, sağ, 20 tur) → Vida Dişi (yiv süpürme kesimi) → Vida Başı (R0,04 alt radyuslu) → Yıldız Yuva (5° eğimli kesme, derinlik 0,1).
  - Yıldız yuvanın kolları global ±X ve ±Y yönünde.
- **H2:** Cıvata Gövdesi ve Uç Pahı → Diş Helisi (1/4-20, sağ, 16 tur) → Cıvata Dişi → Diş Çıkış Konisi (15°) → Altıgen Baş (0,375 AA, köşeler R0,05) → Baş Pahı (30°).
- **H3:** Somun Gövdesi → Diş Dibi Deliği (Ø0,19588) → Somun Ön Pahı (30°) → Somun Ön Havşası (45°) → Diş Helisi → Somun Dişi.

Bütün taslaklar tam tanımlı (sabitli). Rebuild hatası yok, unsurların ve ölçülerin hepsi adlı.

`Kontrol.Rapor3` her parçada yalnız 1 sorun bildirdi: "malzeme atanmamış". Şartnamede malzeme yok, bu beklenen durum.

## Kabul tablosu karşılaştırması
Değerler en yüksek doğrulukla ölçüldü. Ağırlık merkezi ve kutu global koordinatta, montajdaki bileşenden alındı. Hücrelerde değerler model / hedef biçiminde.

| ID | V in³ | A in² | Ağırlık merkezi (x, y, z) | Kutu | Yüz sayısı (bilgi) |
|---|---|---|---|---|---|
| P01 | 7,88615 / 7,88615 | 129,9811 / 129,9811 | (−0,0239; 0,0239; 0) aynı | aynı | 34 / 36 gerçek (delik silindirleri bölünmemiş) |
| P02 | 0,95722 / 0,95718 (+0,004 %) | 8,6099 / 8,6098 | (3,1725; −3,1725; 0,0670) aynı | aynı | 37 / 44 |
| P03 | 0,03815 / 0,03815 | 0,7410 / 0,7410 | (3,6431; −3,6431; −0,3125) aynı | aynı | 18 / 26 |
| P04 | 4,29067 / 4,29068 | 26,1845 / 26,1846 | (7,8371; −7,8371; −0,3125) / (7,8370; …) | aynı | 11 / 20 |
| P05 | 0,36862 / 0,36861 | 7,1319 / 7,1322 (−0,004 %) | (12,1799; −12,1240; −0,3125) aynı | aynı | 66 / 91 |
| H1-a, H1-b | 0,01410 / 0,01410 | 0,5884 / 0,5887 (−0,05 %) | z −0,0146 / −0,0147; x, y aynı | aynı | 27 / 65 |
| H2-a, H2-b | 0,04207 / 0,04208 | 1,1402 / 1,1399 (+0,03 %) | (12,1070; −12,1069; 0,3749) / (12,1069; −12,1068; 0,3750) | aynı | 27 / 62 |
| H3-a, H3-b | 0,01016 / 0,01016 | 0,4471 / 0,4471 | (12,0707; −12,0705; 0,3746) aynı | aynı | 25 / 34 |
| Montaj | 13,6735 / 13,6734 | 177,000 / 177,000 | (3,1045; −3,1030; −0,1051) aynı | aynı | — |

- Yüz sayısının farklı olması, SolidWorks'ün helis yüzlerini ve dönel yüzleri tek yüz tutmasından geliyor.
- Montajın ağırlık merkezi hacme göre hesaplandı (bileşen hacimlerinden).
- Diş fazı nokta sondasıyla doğrulandı:
  - H1: +u yarı düzleminde tepe düzlükleri z = 0,00023 + kP'de, +v yarı düzleminde +P/4 kaymalı (k = 2, 6, 10 için 1/0 doğru).
  - H2: +w'de tepe merkezi 17,0225 ölçüldü (şartname 17,02248), +v'de 17,0103 (şartname 17,00998).
  - H3: +w'de kök merkezi 17,0228 ölçüldü (şartname 17,02248), +v'de 17,0603 (şartname 17,05998).

## Kararlar (proje talimatıyla, kullanıcıya sorulmadı)
1. **Malzeme:** şartnamede hiçbir parçanın malzemesi yok, SolidWorks malzemesi atanmadı. `HM Malzeme` alanına şunlar yazıldı:
   - satın alınan parçalar (P03, H1, H2, H3): "Sarf Malzeme"
   - P01: "Şeffaf siper levhası (malzeme belirtilmemiş)"
   - P02: "Kalıplanmış (malzeme belirtilmemiş)"
   - P04 ve P05: "Belirtilmemiş"
2. **Delikler Delik Sihirbazı ile değil, Kes-Ekstrüzyonla açıldı.** Gerekçe: benchmark geometri işi, inç ölçüde tablo dışı çaplar ve modellenmiş diş var. Bu, kullanıcı standardından bir sapma.
3. **P05 dudak kenarı:** şartname "lip's inner edge at u = 16.99811 is rounded R0.01" diyor. Üç yorum denendi:

   | Yuvarlatılan kenar | A (in²) |
   |---|---|
   | Çentik ile R0,715 iç yüzünün kesişimi | 7,1371 |
   | İki kesişim birlikte | 7,1301 |
   | Çentik ile dış (R0,75) çevre yüzünün kesişim zinciri | 7,1319 (hedef 7,1322) |

   Üçüncü yorum seçildi. Kabul alanı, yuvarlatmanın çentiğin dış yüzle kesişim zincirinde olduğunu gösteriyor.
4. **H3 somun, bilerek yapılan sapma:** şartname "30° pah ve 45° havşa her iki yüzde" diyor. Bu kurulumda V 0,00997 (−1,9 %), A 0,4292 (−4 %), Xmax 12,2530 (hedef 12,2617) çıktı.
   - Hedef Xmax = (17,13185 + 0,20877)/√2. Bu değer, oturma yüzünde (u = 17,13185, yuva tabanına oturan yüz) altıgen köşesinin pahsız olduğunu kanıtlıyor.
   - Pah ve havşa yalnız ön yüzde (u = 17,00685) yapılınca V, A, ağırlık merkezi ve kutu 4 basamakta tuttu.
   - Kabul tablosu ile şartname metni çelişiyor; kabul tablosuna uyuldu.
5. **H1 diş:** diş tepe pahının içinden de devam ediyor (helis ucun ötesine uzatıldı). Baş tarafında yiv, baş unsuru eklenince doldu.
6. **H1 baş:** alt yüz r 0,11626 alındı (r 0,15626 − R0,04). Şartnamede "r up to 0.11625" yazıyor.

## Sapmalar ve açık kalanlar
- P02: hacim +0,00004 in³ (+0,66 mm³) farklı, yüz sayısı 37 / 44. Bütün radyuslar tek unsurda. Şartname 3 radyusun birleştiği köşelerde küresel köşe istiyor; SolidWorks'ün köşe çözümü az farklı olabilir.
- H1: alan −0,0003 in² farklı. Nedeni bulunamadı; yıldız yuva köşeleri olabilir.
- Siperde 13 boş kabuk (kaynak artığı) modellenmedi. Şartname de bunları yok sayın diyor.
- Teknik resim yok (görev gereği).
