# P11 sonsuz vida: notlar

## Güncel durum

- Bitti. Kabul tablosundaki bütün değerler tutuyor (hacim, alan, ağırlık merkezi, kutu; iki gövde ve montaj). Yüz sayısı tutmuyor; şartnamede yalnız bilgi olarak geçiyor.
- Dosyalar (bu klasörde):
  - `261218-001 Sonsuz Vida M1.SLDPRT` + `.STEP` (P01)
  - `261218-002 Set Vidası M4x3,84.SLDPRT` + `.STEP` (H1)
  - `261218-003 Sonsuz Vida Montajı.SLDASM` + `.STEP` (iki gövde; şartnamedeki konumlarında, birim dönüşümle, sabitli)
- Teknik resim yok. Bütün geometri şartnamenin global çerçevesinde kuruldu: Z vida ekseni, set vidası ekseni X = 0, Z = 11, +Y yönünde.

## Unsur ağacı: 261218-001 Sonsuz Vida M1

| # | Unsur | Ne yapıyor |
|---|---|---|
| 1 | Gövde Zarfı Taslağı / **Gövde Zarfı** (döndürme) | F1 + F3 zarfı: Üst Düzlem'de (r, z) profili, Z ekseni etrafında 360°. Uç yüzler Z = ±16, r = 0..6,84298; 30° uç konileri r 6,84298 → 9, Z = ±14,75466; arada r 9 silindiri. |
| 2 | **Helis Başlangıç Düzlemi** (gizli) | Ön Düzlem'e paralel, Z = −17,806827 (k = −7 diş boşluğunun θ = 0'daki merkezi). |
| 3 | Diş Helisi Taslağı / **Diş Helisi L3,144821** (gizli) | r 8, hatve 3,144821, 12 tur (yükseklik 37,737852), Z −17,807 → +19,931. Sağ el; başlangıç noktası (8, 0, −17,806827), yani θ = 0. Yön ve el eğri noktalarından doğrulandı: +Z'ye ilerler, +Z'den bakınca saat yönünün tersine döner. |
| 4 | Diş Boşluğu Profili Taslağı / **Diş Boşluğu m1 Sağ El** (süpürme kesim) | F2: diş boşluğunun eksenel kesiti Y = 0 düzleminde, X > 0 tarafında. Tabanı r = 6,84298'de (taban çapı), yanakları F2 tablosundaki iki doğru parçası (kırılma noktası r = 8), r 9,6'ya kadar uzatıldı. Helis boyunca süpürülerek kesildi. Zarfın dışında kalan bölüm hiçbir şey kesmez, bu yüzden uçlar F3 zarfıyla kendiliğinden kırpılır. |
| 5 | Mil Deliği Taslağı / **Mil Deliği Ø6** (kes-ekstrüzyon) | F4: Ø6 delik, iki yönde tümünden. |
| 6 | Set Vidası Deliği Taslağı / **Set Vidası Deliği Ø4 (M4)** (kes-ekstrüzyon) | F5: Üst Düzlem'de (0, 11) merkezli Ø4 daire, yalnız +Y yönünde tümünden. Delik ve dişten çıkar, −Y tarafında delik yok. |
| 7 | **Delik Pahları 0,45x45°** (pah) | F4: Z = ±16'daki iki Ø6 delik kenarı, 45° açı-mesafe 0,45. Kenarlar geometriden seçildi (r 3, merkez Z ±16). |

Ölçü adları: `Aci@Gövde Zarfı`, `HelisBaslangicZ@Helis Başlangıç Düzlemi`, `Yukseklik`, `Hatve`, `Tur`, `BaslangicAcisi@Diş Helisi L3,144821`, `PahMesafe`, `PahAci@Delik Pahları 0,45x45°`. Taslaklar tam tanımlı (durum 3; profil noktaları sabit ilişkiyle tutuluyor, kurucunun standart yolu).

## Unsur ağacı: 261218-002 Set Vidası M4x3,84

| # | Unsur | Ne yapıyor |
|---|---|---|
| 1 | Vida Gövdesi Taslağı / **Vida Gövdesi ve Pahlar** (döndürme) | Sağ Düzlem'de (X = 0) profil, X = 0, Z = 11 eksenli (Y yönünde). Y 3,0'da Ø3 alın yüzü, 45° pah, Y 3,5..6,34298 arası Ø4, 45° pah, Y 6,84298'de Ø3 alın yüzü. |
| 2 | **Soket Düzlemi** (gizli) | Üst Düzlem'e paralel, Y = 6,84298 (dış alın yüzü). |
| 3 | Altıgen Soket Taslağı / **Altıgen Soket (AA 2 mm)** (kes-ekstrüzyon) | Anahtar ağzı 2 mm altıgen, köşeleri X = ±1,15470'de, düz kenarları Z = 10 ve Z = 12'de; −Y yönünde 1,0 derin, taban Y = 5,84298. |

Ölçü adları: `Aci`, `SoketDuzlemY`, `SoketDerinlik`.

## Kabul tablosu karşılaştırması

Ölçüm: SolidWorks `GetMassProperties` (doğruluk 0 ve 2) ve `Body2.GetExtremePoint` kesin kutusu, mm.

| Gövde | Değer | Şartname | Model | Fark |
|---|---|---|---|---|
| P01 Sonsuz vida | Hacim | 5415,1 (birebir yeniden kurulumda 5414,76; ±%0,05) | 5414,67 (doğruluk 2: 5414,72) | −0,09 / −0,04 (−%0,002); master B-rep'e göre −%0,008 |
| | Alan | 3989,6 | 3989,65 (doğruluk 2: 3989,71) | +0,05 |
| | Ağırlık merkezi | (−0,014, −0,087, −0,130) | (−0,0134, −0,0870, −0,1296) (doğruluk 2: −0,0137, −0,0870, −0,1298) | ≤ 0,0006 |
| | Kutu | X ±9, Y ±9, Z ±16 | X ±9, Y ±9, Z ±16 | 0 |
| | Yüz sayısı (bilgi) | 63 | 20 | Bilgi: SolidWorks her helisel yüzü tek yüz yapıyor; master çekirdeği bölüyor |
| H1 Set vidası | Hacim | 41,948 | 41,9484 | 0 |
| | Alan | 72,341 | 72,341 | 0 |
| | Ağırlık merkezi | (0, 4,804, 11) | (0, 4,8041, 11) | 0 |
| | Kutu | X ±2, Y 3..6,843, Z 9..13 | X ±2, Y 3..6,8430, Z 9..13 | 0 |
| | Yüz sayısı (bilgi) | 15 | 12 | Bilgi: SolidWorks dönel yüzleri dikişte bölmüyor |
| Montaj | Hacim | 5457,0 | 5456,62 | −0,38 (−%0,007; P01 hacim farkından) |
| | Alan | 4061,9 | 4061,99 | +0,09 |
| | Ağırlık merkezi | (−0,014, −0,049, −0,044) | (−0,0133, −0,0494, −0,0441) | ≤ 0,0007 |
| | Kutu | X ±9, Y ±9, Z ±16 | X ±9, Y ±9, Z ±16 | 0 |

Kontrol değerleri: dış çap 18, taban çapı 13,686 (zarf r 6,84298), delik 6, boy 32, set vidası deliği Ø4, ekseni +Z alın yüzünden 5, hatve 3,144821, sağ el.

Ara ölçümler (P01): zarf 8003,24 → diş boşluğu sonrası 6387,92 → Ø6 delik sonrası 5483,14 → set vidası deliği sonrası 5418,68 → pahlar sonrası 5414,67 mm³. Girişim denetimi (montaj): girişim yok. Vida ile set vidası aynı çapta, yalnız temas ediyor.

`Kontrol.Rapor3`: P01 için sorun yok. H1 için 1 sorun var: "malzeme atanmamış". Bu sorun beklenen bir durum (aşağıda karar 3).

## Kararlar

1. **Kurgu:** şartnamenin F1 (göbek) + F2 (diş birleştirme) + F3 (kesişim) sırası yerine eşdeğer yol kullanıldı: önce F3 zarfı döndürülerek kuruldu, sonra diş boşluğu helis boyunca süpürülerek kesildi. Sonuç aynı katıdır: zarf ∩ (göbek ∪ dişler) = zarf − boşluk. Bu yolun gerekçesi şu: helis + süpürme kesimi bu SolidWorks'te kanıtlı yol, ayrıca kesişim (birleştirme sonrası ortak bölge) unsuru gerekmiyor.
2. **Delikler Kes-Ekstrüzyon ile açıldı, Delik Sihirbazı kullanılmadı** (skill §4 kuralından sapma). Ø6 mil deliği iç çap sayıldığı için kural zaten Kes-Ekstrüzyon diyor. Ø4 set vidası deliğini şartname "düz delik, M4 dişi modellenmedi, anma dış çapında" diye tanımlıyor; Delik Sihirbazı'nın M4 dişli deliği Ø3,3 matkap ve kozmetik diş verirdi, bu da şartname geometrisiyle çelişirdi. Ayrıca delik helisel yüzden çıkıyor. Delik verisinin gerekli olduğu bir proje parçasında Delik Sihirbazı'nın özel çaplı düz deliği kullanılmalı.
3. **Malzeme:** P01 için şartnamede "steel" yazıyor, bu yüzden SW malzemesi `AISI 1020`, `HM Malzeme` = `Çelik` seçildi. H1 için şartnamede malzeme yok ("bought-in hardware"), bu yüzden SW malzemesi atanmadı ve `HM Malzeme` = `Sarf Malzeme` yazıldı (genel kural: malzeme yoksa atanmaz).
4. **Özellikler** dosya düzeyinde: `Kod` (yalnız kod), `Adet` 1, `Revizyon` 0, `Tanım`, `HM Malzeme`, `Boyut`. `Boyut` dış ölçüdür: P01 `Ø18x32`, H1 `Ø4x3,84`, montaj `18x18x32`. Sipariş (ham malzeme) ölçüsü şartnamede yok. Montajın `HM Malzeme` değeri `Muhtelif`.
5. **Kodlar:** 261218-001/002/003. Her biri kayıt anında, kaydetmeyle aynı kilitli betikte, iki kök klasörde `261218-*` için en büyük numara + 1 hesaplanarak verildi.
6. **Montaj:** statik montaj. Bileşenler `AddComponents3` ile birim dönüşümle eklendi (parçalar global çerçevede kuruldu) ve sabitlendi; mate yok.
7. **Diş boşluğu profili** r 9'un üstünde r 9,6'ya uzatıldı (yanak eğimi 0,36491 korunarak), böylece r 9 diş ucu yüzü zarf silindirinden gelir. Profil tabanı r = 6,84298'de tam yer alır (taban arası genişlik 0,72835).
8. **STEP:** SwStl.SaveStep ile AP203 (`CONFIG_CONTROL_DESIGN`), model çerçevesinde, mm. P01: 1 katı, 20 yüz. H1: 1 katı, 12 yüz. Montaj: 2 katı, 32 yüz.

## Sapmalar ve sınırlar

- P01 hacmi, şartnamenin "birebir yeniden kurulum" değerinden (5414,76) 0,09 mm³ az (doğruluk 2 ile 0,04). Tolerans ±%0,05 = ±2,7 mm³; sapma bunun çok içinde.
- Yüz sayıları (P01 20 / 63, H1 12 / 15) tutmuyor. Şartname bunları yalnız bilgi olarak veriyor. Fark çekirdeklerin yüz bölme biçiminden geliyor (helisel yüzler ve dönel yüz dikişleri), geometri aynı.
- Taslaklar sabit (Fixed) ilişkiyle tam tanımlı, ölçüyle değil. Ölçülerden hatve ve tur gibi helis ölçüleri adlı ve değiştirilebilir. Diş profili ise sabit noktalarla tutuluyor: modülü değiştirmek profili güncellemez (tasarım amacı sınaması yapılmadı; benchmark kurulumu).
- Açık kalan yok.
