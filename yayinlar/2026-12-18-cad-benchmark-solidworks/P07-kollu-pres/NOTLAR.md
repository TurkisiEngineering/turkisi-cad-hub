# P07 Kollu pres (kremayerli tezgâh presi, 2000 lb) — notlar

## Güncel durum
- 25 gövdenin hepsi kuruldu: 18 ayrı parça dosyası ve şartname konumunda sabit montaj. Her parçanın ve montajın STEP'i yanında.
- Montaj toplamı model / hedef: V 178,9059 / 178,904 in³, A 627,006 / 626,99 in², ağırlık merkezi (−0,0814; 4,3380; −2,9512) / (−0,0813; 4,3380; −2,9512), dış kutu aynı.
- Tek girişim gövde × volan: 321,76 mm³ = 0,0196 in³. Şartname §5 bu bindirmeyi aynen istiyor.
- Montaj kaydedilip kapatıldıktan sonra yeniden açıldı, toplamlar aynı okundu.
- `Kontrol.Rapor3` 18 parçada da "sorun bulunmadı" verdi. Teknik resim yok.

## Dosyalar (kod = proje dışı tarih kodu)
| Kod | Dosya | Şartname | Bileşen |
|---|---|---|---|
| 261218-059 | Pres Gövdesi | P01 | 1 |
| 261218-060 | Kremayerli Koç | P02 | 1 |
| 261218-061 | Koç Başlığı | P03 | 1 |
| 261218-062 | Döner Taban Plakası | P04 | 1 |
| 261218-063 | Ön Kapak Plakası | P05 | 1 |
| 261218-064 | Kol Çubuğu | P06 | 1 |
| 261218-065 | Kol Tutucu Burç | P07 | 1 |
| 261218-066 | Loblu Uç Topuzu | P08 | 1 |
| 261218-067 | Üç Kollu Volan | P09 | 1 |
| 261218-068 | Volan Tutamağı | P10 | 1 |
| 261218-069 | Altıgen Vida Başı | H1 | 4 |
| 261218-070 | Soketli Set Vidası | H2 | 3 |
| 261218-071 | Altıgen Somun AA 9,53 | H3 | 2 |
| 261218-072 | Dişli Saplama Ø6,35x8,89 | H4 | 2 |
| 261218-073 | Dişli Saplama Ø4,76x12,7 | H5 | 1 |
| 261218-074 | Altıgen Somun AA 6,35 | H6 | 1 |
| 261218-075 | Tutamak Somunu AA 12,7 | H7 | 1 |
| 261218-076 | Soketli Tapa Vidası | H8 | 1 |
| 261218-077 | Kollu Pres Montajı (SLDASM + STEP) | — | 25 bileşen, hepsi sabit |

Dosya düzeyindeki özellikler: `Kod`, `Adet` (montajdaki örnek sayısı), `Revizyon` 0, `Tanım`, `HM Malzeme`, `Boyut`. `Boyut` mm cinsinden dış ölçüdür; sipariş ölçüsü şartnamede yok.

## Kabul tablosu karşılaştırması
V ve A parça dosyasında en yüksek doğrulukla, ağırlık merkezi ve kutu montajdaki bileşende ölçüldü. Hücreler model / hedef. Son iki fark sütunu, üç koordinatın ya da altı kutu değerinin en büyük farkıdır (in).

| Gövde | V in³ | fark % | A in² | fark % | Ağ. merkezi farkı | Kutu farkı | Yüz (bilgi) |
|---|---|---|---|---|---|---|---|
| P01 Frame | 143,2978 / 143,2973 | +0,000 | 414,463 / 414,462 | +0,000 | 0,0000 | 0,0001 | 248 / 287 |
| P02 Ram | 9,0288 / 9,0286 | +0,002 | 47,999 / 47,997 | +0,004 | 0,0000 | 0,0000 | 116 / 117 |
| P03 Ram cap | 1,6485 / 1,6485 | -0,001 | 13,031 / 13,031 | +0,003 | 0,0000 | 0,0000 | 15 / 21 |
| P04 Rotary base plate | 7,8365 / 7,8363 | +0,002 | 36,789 / 36,778 | +0,031 | 0,0000 | 0,0000 | 38 / 44 |
| P05 Front cover plate | 3,9307 / 3,9307 | +0,001 | 19,456 / 19,456 | +0,002 | 0,0000 | 0,0000 | 41 / 45 |
| P06 Lever bar | 1,9119 / 1,9119 | -0,002 | 17,373 / 17,373 | -0,001 | 0,0000 | 0,0000 | 12 / 19 |
| P07 Lever retainer sleeve | 0,2405 / 0,2405 | +0,012 | 2,867 / 2,867 | -0,010 | 0,0000 | 0,0000 | 5 / 7 |
| P08 Lobed end knob | 0,3885 / 0,3885 | -0,003 | 5,012 / 5,012 | +0,006 | 0,0000 | 0,0000 | 24 / 26 |
| P09 Handwheel | 9,5258 / 9,5249 | +0,010 | 56,276 / 56,274 | +0,004 | 0,0000 | 0,0000 | 63 / 71 |
| P10 Crank handle | 0,8200 / 0,8198 | +0,024 | 6,316 / 6,315 | +0,017 | 0,0001 | 0,0002 | 7 / 11 |
| H1-a Hex head | 0,0239 / 0,0239 | -0,126 | 0,513 / 0,513 | -0,039 | 0,0001 | 0,0001 | 14 / 14 |
| H1-b Hex head | 0,0239 / 0,0239 | -0,126 | 0,513 / 0,513 | -0,039 | 0,0001 | 0,0001 | 14 / 14 |
| H1-c Hex head | 0,0239 / 0,0239 | -0,126 | 0,513 / 0,513 | -0,039 | 0,0001 | 0,0001 | 14 / 14 |
| H1-d Hex head | 0,0239 / 0,0239 | -0,126 | 0,513 / 0,513 | -0,039 | 0,0001 | 0,0001 | 14 / 14 |
| H2-a Set screw (cap) | 0,0140 / 0,0140 | +0,000 | 0,405 / 0,405 | +0,099 | 0,0000 | 0,0000 | 17 / 20 |
| H2-b Set screw (lever) | 0,0140 / 0,0140 | +0,000 | 0,405 / 0,405 | +0,099 | 0,0000 | 0,0000 | 17 / 20 |
| H2-c Set screw (boss) | 0,0140 / 0,0140 | +0,000 | 0,405 / 0,405 | +0,099 | 0,0000 | 0,0000 | 17 / 20 |
| H3-a Cover nut upper | 0,0144 / 0,0144 | +0,208 | 0,551 / 0,551 | -0,018 | 0,0000 | 0,0000 | 21 / 24 |
| H3-b Cover nut lower | 0,0144 / 0,0144 | +0,208 | 0,551 / 0,551 | -0,018 | 0,0000 | 0,0000 | 21 / 24 |
| H4-a Cover stud upper | 0,0138 / 0,0138 | +0,290 | 0,503 / 0,503 | -0,040 | 0,0001 | 0,0000 | 7 / 25 |
| H4-b Cover stud lower | 0,0138 / 0,0138 | +0,290 | 0,503 / 0,503 | -0,040 | 0,0001 | 0,0000 | 7 / 25 |
| H5 Cap stud | 0,0112 / 0,0111 | +0,450 | 0,503 / 0,504 | -0,119 | 0,0001 | 0,0000 | 7 / 41 |
| H6 Cap stud nut | 0,0026 / 0,0026 | +0,769 | 0,194 / 0,193 | +0,259 | 0,0000 | 0,0000 | 21 / 22 |
| H7 Handle nut | 0,0432 / 0,0432 | -0,069 | 0,769 / 0,769 | +0,039 | 0,0000 | 0,0001 | 14 / 15 |
| H8 Handle plug screw | 0,0259 / 0,0259 | +0,154 | 0,582 / 0,582 | +0,069 | 0,0000 | 0,0000 | 12 / 20 |

- Şartname toleransı: hacim %0,5 (küçük parçada %2), ağırlık merkezi 0,02 in, kutu 0,005 in. Bütün gövdeler içinde.
- Çok küçük parçalarda (H1–H8) yüzde farkın nedeni, hedefin 4 basamağa yuvarlanmış olması. mm³ değerleri: H1 391,09 / 391,1; H2 229,42 / 229,4; H3 236,38 / 236,4; H4 226,76 / 226,8; H5 182,67 / 182,5; H6 42,89 / 42,9; H7 707,36 / 707,4; H8 425,08 / 425,1.
- Yüz sayısı farkı, SolidWorks'ün dönel yüzleri ve helis yüzlerini tek yüz tutmasından geliyor.
- Diş fazı ve eli nokta sondasıyla doğrulandı (H4, H5): +U yönünde yiv ortası boş, yarım hatve sonrası dolu; +V yönünde çeyrek hatve kaymalı. İkisi de sağ el.

## Parça çerçeveleri
- P01–P10 doğrudan global çerçevede kuruldu, montajda dönüşümleri birim.
- H1–H8 yerel çerçevede: parça X = U, Y = V, Z = W. Montaj dönüşümleri şartname §5 tablosundan.

## Unsur ağaçları (taslaklar yazılmadı)
- **P01 Pres Gövdesi:** Taban Bloğu → Alt Boşaltma → Taban Üst Kenar Radyusu (R0,03 in) → Plaka Oturma Yüzeyi → Perde → Arka Kenar Bandı → Boğaz Flanşı → Kafa Bloğu → Pencere Boncuğu → Pinyon Ekseni Düzlemi → Sağ Pinyon Göbeği ve Mil (+X) → Sol Pinyon Göbeği (-X) → Sol Yüz Yazısı (NO. 1) → Sağ Yüz Yazısı (NO. 1) → Bağlantı Delikleri (2x Ø0,375 in) → Koç Kanalı (1x1 in) → Kol Deliği Düzlemi → Kol Deliği (Ø0,455 in, 45°) → Göbek Set Vidası Deliği (Ø0,27 in) → Hafifletme Penceresi → Flanş Uç Radyusları (R0,2 in) → Pencere Boncuğu Radyusları (R0,07 in) → Bant Dış Kenar Radyusları (R0,03 in) → Oturma Yüzeyi Üst Kenar Radyusu (R0,03 in) → Flanş-Taban Dip Radyusu (R0,03 in) → Perde-Flanş Dip Radyusu (R0,03 in) → Bant-Taban Dip Radyusu (R0,04 in)
- **P02 Kremayerli Koç:** Koç Gövdesi → Üst Kör Delik (Ø0,5 in) → Kremayer Diş Boşluğu → Koç Ekseni → Kremayer Deseni (27 diş boşluğu)
- **P03 Koç Başlığı:** Başlık Diski → Koç Kare Deliği → Köşe Boşaltmaları (R0,1 in) → Set Vidası Deliği (Ø0,25 in) → Başlık Kenar Pahları
- **P04 Döner Taban Plakası:** Plaka Diski → Kanal A (0,5 in) → Kanal B (1,125 in) → Kanal C (1,575 in) → Kanal D (0,7875 in) → Plaka Dış Pahları (0,1 in) → Kanal A ve D Pahları (0,03 in) → Kanal B ve C Pahları (0,08 in)
- **P05 Ön Kapak Plakası:** Kapak Plakası → Çökertme Paneli (iki adalı) → Köşe Radyusları (R0,2 in) → Ön Çevre Radyusu (R0,08 in) → Panel Üst Kenar Radyusları (R0,025 in) → Panel Dip Kenar Radyusları (R0,025 in)
- **P06 Kol Çubuğu:** Kol Düzlemi → Kol Çubuğu ve Uç Bilezikleri → Uç Deliği (Ø0,25 in) ve Ağız Pahı
- **P07 Kol Tutucu Burç:** Pinyon Ekseni Düzlemi → Kademeli Burç
- **P08 Loblu Uç Topuzu:** Pinyon Ekseni Düzlemi → Topuz Gövdesi → Arka Yuva (Ø1,0 in) → Ön Çökertme (Ø0,6 in) → Lob Boşluğu (R0,25 in) → Pinyon Ekseni Yatay Düzlemi → Pinyon Ekseni → Lob Boşlukları Deseni (6 adet)
- **P09 Üç Kollu Volan:** Pinyon Ekseni Düzlemi → Çanak Disk ve Göbek → Kol Arası Boşluk → Pinyon Ekseni Yatay Düzlemi → Pinyon Ekseni → Kol Arası Boşluk Deseni (3 adet) → Volan Çemberi → Kol Kenar Radyusları (R0,15 in) → Krank Göbeği (R0,35 in) → Göbek Ön Yuvası (Ø0,375 in) → Göbek Arka Kenar Radyusu (R0,03 in)
- **P10 Volan Tutamağı:** Tutamak Ekseni Düzlemi → Tutamak Gövdesi → Uç Yuvası (Ø0,375 in) ve Ağız Radyusu
- **H1 Altıgen Vida Başı:** Altıgen Baş (AA 0,4037 in) → Baş Pahı (30°)
- **H2 Soketli Set Vidası:** Vida Gövdesi (Ø0,25 in) → Altıgen Soket (AA 0,1575 in) → Soket Havşası (120°) → Uç Pahı (0,01 in)
- **H3 Altıgen Somun AA 9,53:** Somun Gövdesi (AA 0,375 in) → Somun Deliği (Ø0,25 in) → Üst Pah (30°) → Alt Pah (30°)
- **H4 Dişli Saplama Ø6,35x8,89:** Saplama Gövdesi → Uç Pahı (45°) → Diş Başlangıç Düzlemi → Diş Helisi (sağ el) → Saplama Dişi (modellenmiş)
- **H5 Dişli Saplama Ø4,76x12,7:** Saplama Gövdesi → Uç Pahı (45°) → Diş Başlangıç Düzlemi → Diş Helisi (sağ el) → Saplama Dişi (modellenmiş)
- **H6 Altıgen Somun AA 6,35:** Somun Gövdesi (AA 0,25 in) → Somun Deliği (Ø0,1875 in) → Üst Pah (30°) → Alt Pah (30°)
- **H7 Tutamak Somunu AA 12,7:** Somun Gövdesi (AA 0,5 in) → Üst Pah (30°)
- **H8 Soketli Tapa Vidası:** Tapa Gövdesi (Ø0,375 in) → Altıgen Soket (AA 0,1968 in) → Soket Havşası (120°) → Uç Pahı (0,03 in)

## Kararlar (proje talimatıyla, kullanıcıya sorulmadı)
1. **Malzeme:** dökme demir (P01, P09) → Gri Dökme Demir; çelik → AISI 1020; plastik (P08, P10) → ABS. P05 için şartname "döküm veya çelik" diyor, gövdeyle aynı boyalı göründüğü için Gri Dökme Demir seçildi. Şartname yalnız gövdenin dökme demir, koçun çelik olduğunu kesin veriyor; ötekiler görünüşten çıkarım. Renk atanmadı, `Tanım` alanına yazıldı.
2. **Krank göbeğinin dış sınırı (P09):** "yalnız çemberin içindeki kısım" ifadesi, çember merkez dairesi R2,6586'ya kadar diye yorumlandı (göbek uç yüzleri çembere orada teğet). Hacim, alan ve ağırlık merkezi bu yorumla tuttu.
3. **Taban üst kenar radyusu ağacın başında (P01):** bant, flanş ve oturma yüzeyinden sonra verilince arka zincir oluşmadı. Radyus çıplak tabana verildi; bant, flanş ve oturma yüzeyi y = 1,9'dan (tabanın 0,1 in içinden) başlatıldı. Sonuç geometrisi şartnameyle aynı.
4. **Dip radyuslarının sırası (P01):** önce flanş–taban, sonra perde–flanş (teğet yayılımı kapalı), sonra bant–taban. Ters sırada radyus, şartnamenin keskin istediği perde–taban ve perde–bant köşelerine yürüyor.
5. **Dönel parçalar (P06, P07, P08, P10) döndürmeyle kuruldu,** çünkü şartname (x, r) profili veriyor. Delikler Kes-Ekstrüzyon ya da döndürerek kesme: ölçüler tablo dışı, bazıları eğik ya da düz dipli.
6. **Taslaklar sabitleme ilişkisiyle tam tanımlı** (Fixed). Ölçü değiştirmek için ilgili taslakta sabitleme kaldırılmalı; unsur ölçüleri (derinlik, ofset, yarıçap, adet, adım) adlı ve doğrudan değiştirilebilir.

## Sapmalar ve açık kalanlar
- Geometride bilerek yapılan sapma yok.
- P04 alanı +%0,03: büyük olasılıkla kanal pahı ile dış pahın buluştuğu küçük köşeden (ayrıca sınanmadı). Şartname bu köşeyi önemsiz sayıyor.
- Tasarım amacı denemesi (bir ölçüyü değiştirip geri alma) yapılmadı.
- P10 hacmi +%0,03 (3,7 mm³), yarıçapta 0,0001 in fark: profilin verilen yuvarlatılmış noktalarından geldiği düşünülüyor, kanıtlanmadı.
- Pinyon dişi, plaka pimi ve kapak cıvata delikleri şartnamede de yok (§2, §7), eklenmedi.
