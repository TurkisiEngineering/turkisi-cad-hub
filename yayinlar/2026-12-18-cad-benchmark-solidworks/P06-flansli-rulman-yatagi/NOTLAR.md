# P06 İki cıvatalı flanşlı rulman yatağı (3/4 in, set vidalı) — notlar

## Güncel durum
- Bütün gövdeler kuruldu, kaydedildi, STEP'leri alındı; montaj şartname konumunda, bileşenler sabit (statik, mate yok).
- Kabul tablosu: bütün gövdelerde hacim, alan, ağırlık merkezi ve kutu toleransın içinde (aşağıda). Tek sapma: iç bilezik × her set vidası 0,03 mm³ girişim (şartnamede 0).
- Birim: model mm; değerler inç girdili kurucuyla (×25,4) girildi. Global çerçeve aynen (rulman ekseni X, montaj yüzü x = −0,7376).

## Dosyalar
| Kod | Dosya | Şartname | Adet | SW malzeme | HM Malzeme | Boyut (dış ölçü, mm) |
|---|---|---|---|---|---|---|
| 261218-019 | Flanşlı Rulman Yatağı Gövdesi | P01 | 1 | Gri Dökme Demir | Dökme demir, toz boyalı | 29,01x60,30x113,00 |
| 261218-020 | Rulman Dış Bileziği | P02 | 1 | Alaşım Çelik | Rulman çeliği | 14,60x44,25x44,25 |
| 261218-021 | Rulman İç Bileziği | P03 | 1 | Alaşım Çelik | Rulman çeliği | 25,50x28,19x28,19 |
| 261218-025 | Set Vidası 1-4-28x0,18 | H1 (H1-a, H1-b) | 2 | AISI 1020 | Çelik | Ø6,35x4,57 |
| 261218-026 | Gres Nipeli 1-4-28 Düz | H2 | 1 | AISI 1020 | Çelik | 7,94x9,16x15,65 |
| 261218-028 | Flanşlı Rulman Yatağı Montajı | montaj | 1 | — | Muhtelif | 37,47x60,30x113,00 |

Her dosyada `Kod`, `Adet`, `Revizyon` 0, `Tanım`, `HM Malzeme`, `Boyut` dosya düzeyinde. `Boyut` dış ölçüdür: sipariş (ham malzeme) ölçüsü şartnamede yok. Numaralar kayıt anında, aynı kilitli betikte bulundu (022–024 ve 027 aynı saatte başka oturumlarca alınmış).

## Unsur ağaçları
**261218-019 Gövde (P01)**
1. Flanş Plakası Taslağı / Flanş Plakası: dış bükey zarf (R1,187 + iki kulak R0,4585, teğet doğrular), x −0,7376…−0,44627
2. Kulak Göbeği Taslağı / Kulak Göbeği (+Z), Kulak Göbeği Aynası (Ön Düzlem): x −0,7376…−0,3006
3. Göbek Taslağı / Göbek: R1,187, x −0,7376…0,4044
4. Cıvata Delikleri Taslağı / Cıvata Delikleri Ø0,437: iki yöne tümünden
5. İç Çap ve Küresel Yuva Taslağı / İç Çap ve Küresel Yuva SR0,871: H5 profiliyle döndürerek kesme (R0,00656 ve R0,0786 köşeleri profilde)
6. Yükleme Yuvası Taslağı / Yükleme Yuvası (+Z, x −0,75…0,02109), Yükleme Yuvası Aynası
7. Gres Deliği Dibi Düzlemi (+ 3B eksen taslağı, gizli) / Gres Deliği Taslağı / Gres Deliği Ø0,25: w = 0,9995'teki düz dipten dışa kör kesme
8. Kulak Göbek Geçiş Radyusları R0,11811 (4 kenar)
9. Ön Kenar Radyusları R0,0437: kulak ön yüz çevresi (dış + göbeğe iç), flanş ön yüz çevresi (4 cep), göbek ön kenarı — tek unsur, 33 kenar
10. Montaj Yüzü ve Delik Ağzı Radyusları R0,01311: montaj yüzü dış kenarı + cıvata deliklerinin iki ucu

**261218-020 Dış bilezik (P02)**: Dış Bilezik Gövdesi SR0,871 (dolu döndürme) → İç Çap Ø1,11 → Ön Yüz Kanalı (yamuk, 45°) → Kenar Radyusları R0,0095 (küre ile uç yüzler arası; şartnamedeki R0,0095 merkezleri kendiliğinden tuttu).

**261218-021 İç bilezik (P03)**: İç Bilezik Gövdesi → İç Çap Ø0,75 → Set Vidası A Düzlemi (X ekseni + W_A, gizli) → Set Vidası Deliği A (diş üstü Ø0,2036) → Ağız Pahları A 45° (OD'de r = w − 0,43, iç çapta r = 0,47856 − w) → Diş Başlangıç Düzlemi A / Diş Helisi A (1-4-28 UNF) → İç Diş A (1-4-28 UNF) (yiv profili helis boyunca süpürme kesme) → Bilezik Ekseni → Set Vidası Delikleri Deseni (X çevresinde 120°, A → B) → Kenar Radyusları R0,01875 (4 daire).

**261218-025 Set vidası (H1)**: parça çerçevesi vida ekseni +Y (W), θ = 0 +X (U), V = −Z. Vida Gövdesi → Uç ve Baş Pahları 0,025x45° → Diş Başlangıç Düzlemi / Diş Helisi (1-4-28 UNF) → Dış Diş (1-4-28 UNF) → Altıgen Lokma (3-32 in) (köşeler +X'te, w 0,48469'a kadar) → Lokma Dibi Matkap Ucu 120°.

**261218-026 Gres nipeli (H2)**: parça çerçevesi eksen +Y, orijin göbek ekseninde. Nipel Gövdesi (şaft + baş döndürmesi) → Altıgen (5-16 in) (altıgenin dışını w 1,187'den yukarı kesen ters taraflı kesme; düzlükler X'e dik).

**261218-028 Montaj**: 6 bileşen `AddComponents3` ile, dönüşüm [U | W | −V | O], hepsi sabit. H1-a: O (0,5606; 0; 0), W (0; −0,96593; −0,25882); H1-b: W (0; 0,70711; −0,70711); H2: O (0,0794; 0; 0), W (0; 0,70711; 0,70711).

## Kabul tablosu karşılaştırması (SolidWorks, doğruluk 2; inç)
| ID | V model / hedef | fark | A model / hedef | CoM model | CoM hedef | Kutu | Yüz (model / kaynak) |
|---|---|---|---|---|---|---|---|
| P01 | 2,98096 / 2,98100 | −%0,001 | 26,4624 / 26,4623 | (−0,2540; −0,0024; −0,0024) | aynı | aynı | 102 / 124 |
| P02 | 0,74893 / 0,74893 | 0 | 7,5708 / 7,5708 | (0,0156; 0; 0) | aynı | aynı | 10 / 16 |
| P03 | 0,51228 / 0,51229 | −%0,002 | 7,1007 / 7,1008 | (0,2262; 0,0017; 0,0065) | aynı | aynı | 30 / 58 |
| H1-a | 0,00654 / 0,00653 | +%0,16 | 0,3027 / 0,3018 | (0,5607; −0,4446; −0,1195) | aynı | aynı (0,4356…0,6856 / −0,5620…−0,3363 / −0,2567…0,0152) | 27 / 39 |
| H1-b | 0,00654 / 0,00653 | +%0,16 | 0,3027 / 0,3018 | (0,5607; 0,3258; −0,3253) | aynı | aynı | 27 / 39 |
| H2 | 0,02988 / 0,02988 | 0 | 0,6053 / 0,6053 | (0,0794; 0,8958; 0,8958) | aynı | aynı | 14 / 21 |
| Montaj | 4,2851 / 4,28515 | 0 | 42,344 / 42,3427 | (−0,1447; 0,0046; 0,0047) | (−0,1447; 0,0046; 0,0047) | X ±0,7376, Y ±1,187, Z ±2,2245 | — |

Montaj CoM bileşen hacimleriyle (hacim ağırlıklı) hesaplandı; SW'nin montaj kütle özelliği yoğunluk ağırlıklıdır. Yüz sayıları bilgi içindir: SW teğet yüzleri ve helisel yüzleri birleştiriyor.

Diş sınaması (küçük küp ∩ gövde): P03'te her iki delikte θ = 0'da yiv dibi w = 0,0081 + kP boş, iç diş tepesi w = 0,0260 + kP dolu; θ = ±90°'de ±P/4 kayma (sağ el). H1'de θ = 0'da yiv w = 0,0260 + kP boş, tepe w = 0,0081 + kP dolu, θ = 90°'de (V = −Z) +P/4 (sağ el). Lokma: köşe +X'te, düzlük Z'ye dik.

## Kararlar
- Malzeme: döküm demir → Gri Dökme Demir; rulman çeliği → Alaşım Çelik; çelik → AISI 1020 (proje kuralı).
- Cıvata delikleri, iç çap ve gres deliği Delik Sihirbazı yerine kesme unsuruyla açıldı (inç tablo dışı ölçüler ve şartnamenin kesin profili; gres deliği eğik eksenli kör, düz dipli). Set vidası delikleri modellenmiş diş nedeniyle döndürme kesmesi + helisel süpürme.
- P03'teki ikinci delik (B) A'nın X ekseni çevresinde 120° dairesel deseni (195° + 120° = 315°): U = X ortak olduğu için faz birebir korunur.
- H1 ve H2 kendi parça çerçevesinde (eksen +Y) kuruldu, montaja şartname dönüşümüyle yerleştirildi; H1 tek dosya, iki bileşen.
- H1 lokma ağzındaki 120° havşa şartnamenin izniyle atlandı (yalnız altıgen köşelerine değiyor).
- R0,0437 radyusları (kulak ön, flanş ön yüz, göbek ön kenarı) aynı değer olduğu için tek unsurda toplandı.
- Montaj `HM Malzeme` = Muhtelif, `Boyut` montajın dış ölçüsü (önceki görevlerle aynı).

## Sapmalar ve açık kalanlar
- İç bilezik × H1-a ve × H1-b: 0,03 mm³ girişim (şartnamede 0). Dişler aynı fazda ve şartnamedeki flanklarla kuruldu; fark helisel süpürme yüzlerinin B-spline yaklaşımı düzeyinde (vida hacminin ~%0,03'ü). Giderilmedi.
- H1 alanı +%0,3 (0,0009 in²): büyük olasılıkla atlanan lokma havşası ve helisel yüz yaklaşımı.
- Yüz sayıları kaynaktan az (bilgi).
- Montaj STEP'inde H1 tek katı tanımı + iki örnek olarak yazılıyor (STEP sayacı 5 katı).
