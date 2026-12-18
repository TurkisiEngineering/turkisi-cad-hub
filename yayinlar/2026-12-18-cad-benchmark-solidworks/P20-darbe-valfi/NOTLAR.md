# P20 Darbe valfi (diyaframlı, 90° dirsek, konik boru dişli): notlar

## Güncel durum
- Altı gövdenin altısı da şartname konumunda kuruldu. Dört ayrı parça dosyası var (vida üç kez kullanılıyor). Montaj statik: bütün bileşenler sabit, mate yok.
- Bütün gövdeler kabul tablosunu tutuyor: hacim, alan, ağırlık merkezi ve kutu. Montajda girişim yok. Yüz sayısı tutmuyor (şartnamede yalnız bilgi).
- Model birimi mm. Şartnamedeki inç değerleri ×25,4 ile çevrildi. Global çerçeve aynen: valf ekseni Y, birleşme yüzü y = 0,125, giriş portu +X.

## Dosyalar
| Kod | Dosya | Şartname | Adet | SW malzemesi | HM Malzeme | Boyut (dış ölçü, mm) |
|---|---|---|---|---|---|---|
| 261218-044 | Darbe Valfi Gövdesi | P01 | 1 | 6061 Alaşım | Alüminyum | 50,9x28,48x41,4 |
| 261218-045 | Darbe Valfi Kapağı | P02 | 1 | 6061 Alaşım | Alüminyum | Ø41,4x21,33 |
| 261218-042 | Darbe Valfi Diyaframı | P03 | 1 | NBR | Nitril kauçuk | Ø41,4x0,79 |
| 261218-043 | Yıldız Yuvalı Silindir Başlı Vida Ø0,138 | H1 (a, b, c) | 3 | Pirinç | Sarf Malzeme | Ø6,86x10,69 |
| 261218-046 | Darbe Valfi Montajı | montaj | 1 | — | Muhtelif | 50,9x50,6x41,4 |

Parçalar `.SLDPRT` + `.STEP`, montaj `.SLDASM` + `.STEP`. `Kod`, `Adet`, `Revizyon` 0, `Tanım`, `HM Malzeme` ve `Boyut` dosya düzeyinde. `Boyut` dış ölçüdür; sipariş ölçüsü şartnamede yok.

## Kabul tablosu karşılaştırması (SolidWorks, doğruluk 2; inç)
| Gövde | Hacim model / hedef (mm³) | Fark | Alan model / hedef (in²) | CoM model | CoM hedef | Kutu | Yüz (model / kaynak) |
|---|---|---|---|---|---|---|---|
| P01 | 14942,67 / 14942,59 | +%0,001 | 12,3246 / 12,3250 | (0,1901; −0,2065; 0,0001) | aynı | aynı | 36 / 93 |
| P02 | 8892,41 / 8892,36 | +%0,001 | 7,1435 / 7,1436 | (0; 0,3614; 0) | aynı | aynı | 17 / 46 |
| P03 | 1036,76 / 1036,77 | −%0,001 | 4,2151 / 4,2151 | (0; 0,1406; 0) | aynı | aynı | 6 / 12 |
| H1-a | 151,81 / 151,74 | +%0,05 | 0,3280 / 0,3277 | (−0,6800; 0,2856; 0) | (−0,6800; 0,2855; 0) | Ymax 0,4522 / 0,4520, ötekiler aynı | 24 / 28 |
| H1-b | 151,81 / 151,74 | +%0,05 | 0,3280 / 0,3277 | (0,3400; 0,2856; −0,5889) | (0,3400; 0,2855; −0,5889) | H1-a gibi | 24 / 28 |
| H1-c | 151,81 / 151,74 | +%0,05 | 0,3280 / 0,3277 | (0,3400; 0,2856; 0,5889) | (0,3400; 0,2855; 0,5889) | H1-a gibi | 24 / 28 |
| Montaj | 25327,3 / 25326,93 | +%0,001 | 24,667 / 24,6669 | (0,1121; 0,0159; 0) | aynı | X −0,8150..1,1890, Y ±0,9961, Z ±0,8150 (aynı) | |

Montaj ağırlık merkezi bileşen hacimleriyle hesaplandı (hacim ağırlıklı). Montaj girişim denetimi: 0 girişim.

**Diş sondaları** (küçük küp ∩ gövde, 0 = boşluk, 1 = dolu), her dişte üç turda (T1: k = 1, 6, 11; T2: k = 0, 3, 7; T3: k = 1, 4, 8):
- θ = 0'da kök düzü merkezi boş, tepe düzü dolu. θ = 90°'de a + P/4 konumu boş. Faz ve sağ el şartnameyle aynı.
- T1 ve T3'te θ = 0 yönü +X, 90° yönü +Z. T2'de θ = 0 yönü +Z, 90° yönü +Y.

## Unsur ağaçları
**261218-044 Gövde (P01)**
1. Flanş (Ø41,4 mm): y −0,025..0,125.
2. Gövde Silindiri (Ø25,525 mm), ardından Eğik Alt Yüz (25 derece): y = −0,45316 − 0,46631·x altı kesilir.
3. Çıkış Göbeği (Ø18,54 mm): y −0,99606'ya kadar.
4. Flanş Altı ve Eğik Yüz Radyusları (R0,03125): flanş alt kenarı, eğik yüz × silindir (dışbükey), eğik yüz × göbek (içbükey).
5. Çıkış Göbeği Alt Radyusu (R0,0625).
6. Giriş Göbeği (U profil): x 0..1,18898.
7. Çıkış portu (T1): Diş Tepe Konisi → Başlangıç Düzlemi → Helis (konik, 16 tur, +X'ten) → Yiv Profili → Çıkış Dişi (1-4 NPT) → Çıkış Omuz Dolgusu → Çıkış Düz Deliği (Ø0,33716).
8. Giriş portu (T2): Giriş Ekseni Düzlemi → Diş Tepe Konisi ve Ağız Pahı → Başlangıç Düzlemi → Helis (konik, 10 tur, +Z'den) → Yiv Profili (kırlangıç) → Giriş Dişi → Giriş Omuz Dolgusu → Giriş Düz Deliği (Ø0,38386).
9. Vida Delikleri (3 x Ø0,138 kör): taban y = 0,03125.

**261218-045 Kapak (P02)**: Kapak Diski → Pilot Göbeği → Pilot Portu Diş Tepe Konisi ve Ağız Pahı → Pilot Dişi Başlangıç Düzlemi ve Helisi (1-8 NPT, 12 tur, +X'ten) → Pilot Dişi → Pilot Taban Dolgusu → Vida Geçiş Delikleri (3 x Ø0,138) → Disk Üst Kenar R0,015625, Göbek Dibi R0,0625, Göbek Üst R0,03125.

**261218-042 Diyafram (P03)**: Diyafram Diski (döndürme, yarım yuvarlak kenar profilde) → Vida Geçiş Delikleri (3 x Ø0,138).

**261218-043 Vida (H1)**: parça çerçevesinde vida ekseni Y, y değerleri global. Vida Şaftı → Vida Başı (döndürme, bombe) → Yuva Taban Düzlemi (y = 0,4038) → Yıldız Yuva (5 derece eğimli).

**261218-046 Montaj**: gövde, kapak ve diyafram birim dönüşümle. H1-a (−0,67996; 0; 0). H1-b Y çevresinde −120°, (0,33998; 0; −0,58886). H1-c +120°, (0,33998; 0; 0,58886).

Bütün taslaklar tam tanımlı (sgFIXED), düzlemler ve helisler gizli. Kontrol.Rapor3 dört parçada da sorun bulmadı.

## Kararlar
1. **Malzeme:** şartname yalnız aile adı veriyor. Alüminyum → 6061 Alaşım (proje kuralı), nitril kauçuk → NBR, pirinç → Pirinç. Gövde döküm, ama proje kuralı alüminyum için 6061 Alaşım dediğinden o seçildi.
2. **T1 yönü:** şartnamenin genel tanımı "a portun içine doğru artar" diyor. T1'de ise a = −y ağza doğru artıyor. T1'in kendi formülü (a = −y, r = 0,23899 + 0,031127·a, θ +X'ten +Z'ye) esas alındı. Sağ el bu formülle tutuyor.
3. **Diş yöntemi:** delik diş tepe konisinde açıldı, yiv konik helis boyunca süpürülerek kesildi. Kök düzü eksene paralel çizildi. Omuz ya da taban ötesine taşan yiv dolguyla kapatıldı, düz delik bundan sonra açıldı.
4. **T2 kırlangıç yivi:** yanaklar tepe konisine kadar 30° daralıyor. Tepenin 0,0003 in ötesinden sonra yiv sabit genişlikte boşluğa uzatıldı, böylece profil kendini kesmiyor.
5. **Tepe düzleri** koni yüzeyi olarak bırakıldı. Şartnameye göre asılda eksene paraleller; fark en çok 0,0008 in (T2).
6. **Vida bombesi:** R0,20725 yerine 0,20728 kullanıldı. Şartnamenin yuvarlanmış değerleriyle R0,01 köşe ve kubbe ancak bu değerde tam teğet oluyor.

## Kuraldan sapmalar
- Delik Sihirbazı kullanılmadı. Şartname dişleri belirli faz ve profille modellenmiş istiyor; vida delikleri de tablo dışı Ø0,138 in düz delik.
- P01'in radyusları ağacın sonunda değil, giriş göbeğinden önce. Şartname göbekte radyus istemiyor; bu sıra radyus kenarlarını bölünmemiş tutuyor.
- P03'ün yarım yuvarlak kenarı ayrı radyus unsuru değil, döndürme profilinde.

## Açık kalanlar
- Yüz sayıları şartnameden düşük (36 / 17 / 6 / 24). SolidWorks helisel ve dönel yüzleri tur başına bölmüyor.
- Vidanın en üst noktası 0,4522, şartnamede 0,4520 (tolerans 0,005 in).
- Montaj STEP'inde vida tek katı tanımı ve üç örnek olarak yazılıyor: dört katı tanımı, altı bileşen.
