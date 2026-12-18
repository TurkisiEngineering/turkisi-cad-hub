# P09 Konumlama kızağı (kırlangıç yollu, kızak vidalı, volanlı): notlar

## Güncel durum
- 12 gövdenin 12'si şartname konumunda kuruldu. Dokuz ayrı parça dosyası var (vida dört kez kullanılıyor). Montaj statik: bütün bileşenler sabit, mate yok.
- Bütün gövdeler kabul tablosunu tutuyor: hacim, alan, ağırlık merkezi ve kutu. Montajdaki girişimler şartnamede istenenlerle aynı.
- Yüz sayısı tutmuyor (şartnamede yalnız bilgi).
- Model birimi mm; inç değerler x25,4 ile çevrildi. Global çerçeve aynen: +Y yukarı, Z kızak yönü, z = 0 tabanın volandan uzak ucu. Vida ekseni x = 0, y = 0,04244 in.

## Dosyalar
| Kod | Dosya | Şartname | Adet | SW malzemesi | HM Malzeme | Boyut (dış ölçü, mm) |
|---|---|---|---|---|---|---|
| 261218-078 | Kırlangıç Yollu Taban | P01 | 1 | 6061 Alaşım | Alüminyum | 63,5x19,05x101,6 |
| 261218-079 | Araba (Kayma Şeritli) | P02 | 1 | 6061 Alaşım | Alüminyum | 44,3x10,92x63,5 |
| 261218-080 | Tahrik Somunu | P03 | 1 | Kalaylı Bronz | Bronz | Ø25,27x13,26 |
| 261218-081 | Yatak Bloğu | P04 | 1 | 6061 Alaşım | Alüminyum | 63,5x20,07x15,88 |
| 261218-082 | Uç Plakası | P05 | 1 | 6061 Alaşım | Alüminyum | 63,5x18,8x1,57 |
| 261218-083 | Kızak Vidası Ø6,35 | P06 | 1 | AISI 304 | Paslanmaz Çelik | Ø6,35x114,3 |
| 261218-084 | Volan Ø44,45 | P07 | 1 | 6061 Alaşım | Alüminyum | Ø44,45x19,05 |
| 261218-085 | Krank Kolu Tutamağı | P08 | 1 | 6061 Alaşım | Alüminyum | Ø6,35x28,58 |
| 261218-086 | Bombe Başlı Vida Ø4,17x17,45 | H1 (a, b, c, d) | 4 | AISI 1020 | Sarf Malzeme | Ø9,5x19,99 |
| 261218-087 | Konumlama Kızağı Montajı | montaj | 1 | - | Muhtelif | 63,5x44,45x170,8 |

Parçalar `.SLDPRT` + `.STEP`, montaj `.SLDASM` + `.STEP`. `Kod`, `Adet`, `Revizyon` 0, `Tanım`, `HM Malzeme` ve `Boyut` dosya düzeyinde. `Boyut` dış ölçüdür; sipariş ölçüsü şartnamede yok.

## Kabul tablosu karşılaştırması
Değerler teslim montaj STEP'inden SolidCraft ile ölçüldü (model / hedef). Ağırlık merkezi inç. "Kutu: aynı" = altı sınırın altısı da tablodaki 4 ondalıkla aynı.

| Gövde | Hacim (mm³) | Fark | Alan (mm²) | Ağırlık merkezi, model | Hedef | Kutu | Yüz (model / kaynak) |
|---|---|---|---|---|---|---|---|
| P01 Taban | 75276,90 / 75276,8 | +0,000% | 23158,6 / 23158,6 | (0,0000; -0,1019; 2,0000) | (0,0000; -0,1019; 2,0000) | aynı | 26 / 34 |
| P02 Araba | 13600,84 / 13600,9 | -0,000% | 6906,0 / 6906,1 | (0,0000; 0,2243; 2,7500) | (0,0000; 0,2243; 2,7500) | aynı | 56 / 63 |
| P03 Tahrik somunu | 6651,32 / 6651,3 | +0,000% | 2056,0 / 2056,0 | (0,0000; 0,1494; 2,7500) | (0,0000; 0,1494; 2,7500) | aynı | 3 / 4 |
| P04 Yatak bloğu | 18642,14 / 18642,1 | +0,000% | 5978,3 / 5978,3 | (0,0000; 0,0099; 4,3108) | (0,0000; 0,0099; 4,3108) | aynı | 13 / 18 |
| P05 Uç plakası | 1824,98 / 1825,0 | -0,001% | 2623,4 / 2623,4 | (0,0000; -0,0144; -0,0310) | (0,0000; -0,0144; -0,0310) | aynı | 8 / 10 |
| P06 Kızak vidası | 2761,40 / 2761,5 | -0,004% | 3178,5 / 3178,3 | (0,0000; 0,0424; 2,7523) | (0,0000; 0,0424; 2,7523) | aynı | 11 / 293 |
| P07 Volan | 16911,62 / 16911,6 | +0,000% | 4859,1 / 4859,2 | (0,0000; 0,0424; 5,2015) | (0,0000; 0,0424; 5,2015) | aynı | 7 / 11 |
| P08 Tutamak | 733,07 / 733,0 | +0,009% | 555,5 / 555,5 | (0,0000; -0,5886; 5,9992) | (0,0000; -0,5886; 5,9992) | aynı | 5 / 10 |
| H1-a Vida | 368,98 / 369,0 | -0,006% | 404,9 / 404,9 | (1,0310; -0,0196; 4,4179) | (1,0310; -0,0196; 4,4179) | aynı | 6 / 9 |
| H1-b Vida | 368,98 / 369,0 | -0,006% | 404,9 / 404,9 | (-1,0310; -0,0196; 4,4179) | (-1,0310; -0,0196; 4,4179) | aynı | 6 / 9 |
| H1-c Vida | 368,98 / 369,0 | -0,006% | 404,9 / 404,9 | (1,0310; -0,0196; 0,1451) | (1,0310; -0,0196; 0,1451) | aynı | 6 / 9 |
| H1-d Vida | 368,98 / 369,0 | -0,006% | 404,9 / 404,9 | (-1,0310; -0,0196; 0,1451) | (-1,0310; -0,0196; 0,1451) | aynı | 6 / 9 |
| **Montaj** | 137878,2 / 137878 | +0,0001% | 50935 / 50935 | (0,0000; -0,0225; 2,8277) | (0,0000; -0,0224; 2,8277) | aynı | |

- Montaj ağırlık merkezi gövde hacimleriyle hesaplandı (hacim ağırlıklı). Montaj kutusu: X ±1,2500, Y -0,8326..0,9174, Z -0,1620..6,5622 in.
- SolidWorks ölçümü vida dışında aynı değerleri verdi. Vidada varsayılan doğruluk 0,1685 in³, en yüksek doğruluk 0,16861 in³ (2763,0 mm³; +%0,05) okudu. Şartname tanımından sayısal integralle hesaplanan hacim 2761,39 mm³, STEP ölçümü de 2761,40. Yani fark helisel yüzde SolidWorks'ün okuma hatası, geometri doğru.

## Montaj girişimleri (SolidWorks, kayıttan sonra yeniden açılan montajda)
| Çift | Model (mm³) | Şartname (mm³) |
|---|---|---|
| Tahrik somunu x kızak vidası | 608,59 | 608,7 |
| Kızak vidası x volan göbeği | 191,45 | 191,4 |
| Taban x araba (4 şerit x 1,2448) | 4,98 | 4,97 |
| Taban x H1-c, taban x H1-d | 0,0346 ve 0,0346 | 0,0346 (her biri) |

Başka girişim yok.

**Diş sondaları** (küçük küp ile gövde kesişimi): k = 2, 35, 66 turlarında ve θ = 0, 45, 90, 180, 270°'de kök merkezi boş, iki kök ortası dolu (30 sondanın 30'u). Faz, hatve ve sağ el şartname formülüyle aynı. z = 3,992 düzleminde -Y tarafında x = -0,006 boş, x = +0,006 dolu: dişin θ = 270° yarı düzleminde bittiği düz yüz yerinde.

## Unsur ağaçları
- **078 Taban:** Taban Bloğu → Kırlangıç Yolu (60°) → Merkez Kanalı → Havşalı Bağlantı Deliği (z 0,5 in) ve (z 3,5 in), her biri kendi düzleminde döndürerek kesme → Plaka Tarafı Vida Delikleri → Yatak Tarafı Vida Delikleri (2'şer x Ø0,164 in, kör 0,625 in).
- **079 Araba:** Araba Gövdesi → Alt Kanal ve Vida Kemeri (R0,312 in) → Araba Orta Düzlemi (z = 2,75) → Kaynak Yarığı ve aynası → Kayma Şeritleri (z 1,6-2,1 in) ve aynası → Somun Yuvası (Ø0,995 in) → Tabla Delikleri (4 x Ø0,164 in).
- **080 Somun:** Somun Gövdesi (dolu).
- **081 Yatak Bloğu:** Yatak Bloğu Gövdesi → Vida Geçiş Delikleri (2 x Ø0,201 in) → Kademeli Yatak Deliği (Ø0,28125 / 0,339 / 0,375 in).
- **082 Uç Plakası:** Uç Plakası Gövdesi → Vida Geçiş Delikleri (2 x Ø0,185 in).
- **083 Kızak Vidası:** Dişli Kısım ve Uç Konisi (z 0,5-4,0) → Diş Bitiş Düzlemi (z = 4,003125) → Diş Helisi (71 tur, sağ el) → Diş Yivi Profili → Kızak Vidası Dişi → Düz Mil Ucu (Ø0,218 in, z 4,0-5,0).
- **084 Volan:** Volan Göbeği → Volan Çemberi → Çember Pahları (0,02 in x 45°).
- **085 Tutamak:** Tutamak Gövdesi (döndürme; bel yayı R1,25, uç yayı R0,12449 in).
- **086 Vida:** Vida Şaftı → Bombe Baş (R0,15 in). Yerel çerçeve: orijin baş altı, Z = W, X = U, Y = V.
- **087 Montaj:** P01-P08 birim dönüşümle; H1 örnekleri şartnamedeki konum tablosuyla (c ve d'de Y ve Z ters).

Bütün taslaklar tam tanımlı (sgFIXED), düzlemler ve helis gizli. Kontrol.Rapor3 dokuz parçada da sorun bulmadı.

## Kararlar
1. **Malzeme:** alüminyum → 6061 Alaşım, paslanmaz → AISI 304, çelik → AISI 1020 (proje kuralı). Somun için şartname yalnız "bakır renginde (bronz görünümlü)" diyor; Kalaylı Bronz seçildi, kalite şartnamede yok.
2. **Kaynak yarığı (P02 F5) modellendi.** Şartname bunu isteğe bağlı sayıp "ölçülebilir bir şey değiştirmez" diyor, ama alanı değiştiriyor. Kama, +X tarafındaki iki şeridin altında en çok 0,006 mm kalınlıkta iki yüzlü bir boşluk bırakıyor. Yarıksız alan 10,644 in², yarıklı 10,704 in²; kabul tablosu 10,704 istiyor. Hacim farkı yalnız 0,1 mm³.
3. **Diş kesme sırası:** önce dişli kısım, sonra yiv, en son düz mil ucu. Böylece yiv z = 4,0'da kırpıldı ve Ø0,218 ucuna girmedi. Süpürme θ = 270°, z = 4,003125'ten başlatıldı; bitiş yüzü bu yüzden tam x = 0 düzleminde.
4. **Şerit profilinin iç kenarları** gövdenin içine alındı (şartname noktaları yuvarlanmış, gövde yüzüyle 0,0001 mm düzeyinde çakışmıyor). Görünen kenarlar şartnamedeki gibi.
5. **Koordinatlar** şartnamedeki 5 ondalıklı mutlak değerlerdir; Y0 = 0,0424438 yerine 0,04244 kullanıldı.

## Kuraldan sapmalar
- Delik Sihirbazı kullanılmadı. Delikler tablo dışı düz çaplar; şartname diş modellenmesin diyor, havşa 82°.
- Taslaklar ölçüyle değil sabitleme ilişkisiyle (sgFIXED) tanımlı. Ekstrüzyon derinlikleri, düzlem ofsetleri, pah ve helis ölçüleri adlı; profil ölçüsü değişecekse taslak noktaları düzenlenir.
- Vida ucu konisi ayrı pah değil, dişli kısım profilinde (pah dişten önce olmalı).

## Açık kalanlar
- 0,006 mm'lik yarık imalat unsuru değildir. Parça imal edilecekse "Kaynak Yarığı" ve aynası bastırılmalı. Kopyada denendi: ikisi bastırılınca hatalı unsur yok, hacim 13600,94 mm³, alan 10,644 in², 48 yüz.
- **Taban boyu değişirse yatak tarafındaki vida delikleri uç yüzle birlikte gitmez.** Konumları z = 0'dan sabit (3,375 in). Kopyada boy 4,0 → 5,0 in yapıldı: hata yok, ama delikler eski yerinde iç boşluk olarak kaldı. Boy değişirse bu kesmenin `BaslangicOfseti` ölçüsü ve z = 3,5'teki havşalı delik düzlemi de değiştirilmeli. Öteki parçalarda ölçü değiştirme sınaması yapılmadı.
- Somunda delik ve diş, göbekte delik yok; şartname böyle istiyor. Ürün olarak yapılacaksa bunlar eklenmeli.
- Dişlerin standardı, yatak burcu ve somunun arabaya tespiti şartnamede belirsiz (bölüm 7).
- Yüz sayıları kaynaktan düşük: SolidWorks silindir ve helis yüzlerini bölmüyor.
