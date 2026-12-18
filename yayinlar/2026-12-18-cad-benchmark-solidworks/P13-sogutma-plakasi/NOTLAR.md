# P13 Soğutma plakası (dört geçişli bükülmüş boru): notlar

## Güncel durum
Bitti. İki gövdenin de hacmi, alanı, ağırlık merkezi ve kutusu kabul tablosuyla 5 anlamlı basamakta aynı. Montaj statik,
iki bileşen şartnamedeki yerde (birim dönüşüm) ve sabit; girişim yok (yalnız temas). Süre tavanın (90 dk) altında kaldı.

## Dosyalar
| Kod | Dosya | İçerik |
|---|---|---|
| 261218-012 | `261218-012 Soğutma Plakası.SLDPRT` + `.STEP` | P01 plaka, 6061 Alaşım |
| 261218-013 | `261218-013 Dört Geçişli Soğutma Borusu.SLDPRT` + `.STEP` | P02 boru, AISI 316 Paslanmaz Çelik Levha (SS) |
| 261218-014 | `261218-014 Soğutma Plakası Montajı.SLDASM` + `.STEP` | iki bileşen, birim dönüşüm, sabit |

Model birimi mm (şablon); bütün değerler inçten ×25,4 ile girildi (inç girdili kurucu `MB.cs`). Çerçeve şartnamedeki gibi:
Z kalınlık yönü (Ön Düzlem normali +Z), boru ekseni z = 0 düzleminde.

## Unsur ağacı
**261218-012 Soğutma Plakası**
1. `Plaka Taslağı` (Ön Düzlem): 6 × 3,5 in dikdörtgen, orijine ortalı.
2. `Plaka Gövdesi`: iki yönlü ekstrüzyon, `UstYukseklik` 0,1875 in (+Z), `AltDerinlik` 0,3125 in (−Z).
3. `Kanal Kesitleri Taslağı` (Sağ Düzlem): dört U kesit, y_c = ±0,5, ±1,5; yan duvarlar y_c ± 0,1875, taban R0,1875 yarım daire,
   merkez z = 0; kesit üst yüzün 0,1125 in üstüne taşırıldı (kanal ağzı keskin kalsın, ortak yüz oluşmasın).
4. `Kanallar R0,1875`: iki yöne tümünden kesme (kanallar iki uç yüzden açık).

**261218-013 Dört Geçişli Soğutma Borusu**
1. `Boru Ekseni Taslağı` (Ön Düzlem, z = 0): 4 doğru + 3 adet R0,5 180° yay, (5; 1,5)'ten (5; −1,5)'e, toplam 32,71239 in.
2. `Boru Ucu Düzlemi`: Sağ Düzlem'den x = 5 in ofset (gizli).
3. `Boru Dış Çapı Taslağı` + `Boru Gövdesi`: Ø0,375 daire, yol boyunca katı süpürme (dolu gövde).
4. `Boru İç Çapı Taslağı` + `Boru İç Çapı`: Ø0,335 daire, aynı yol boyunca süpürerek kesme (et 0,02).

Taslaklar tam tanımlı (sabit ilişkili; kurucunun yöntemi), ölçüler adlı, rebuild hatasız. `Kontrol.Rapor3`: iki parçada da
"sorun bulunmadı".

## Kabul tablosu karşılaştırması (SolidWorks, doğruluk 0 ve 2 aynı)
| Gövde | Ölçü | Şartname | Model | Fark |
|---|---|---|---|---|
| P01 plaka | V in³ | 7,48714 | 7,48714 (122692,252 mm³) | 0 |
| | A in² | 64,6329 | 64,6329 | 0 |
| | CoM in | 0; 0; −0,09469 | 0; 0; −0,09469 | 0 |
| | kutu | X ±3, Y ±1,75, Z −0,3125..0,1875 | aynı | 0 |
| | yüz | 22 | 22 | 0 |
| P02 boru | V in³ | 0,72966 | 0,72966 (11956,984 mm³) | 0 |
| | A in² | 73,0106 | 73,0106 | 0 |
| | CoM in | 0,32881; 0; 0 | 0,32881; 0; 0 | 0 |
| | kutu | X −3,6875..5, Y ±1,6875, Z ±0,1875 | aynı | 0 |
| | yüz | 38 (master) | 16 | şartname: yama düzeni serbest |
| Montaj | V in³ | 8,21680 | 8,21680 | 0 |
| | A in² | 137,6435 | 137,6435 | 0 |
| | CoM in (hacim ağırlıklı) | 0,02920; 0; −0,08628 | 0,0292; 0; −0,0863 | 0 |
| | kutu | X −3,6875..5, Y ±1,75, Z −0,3125..0,1875 | aynı | 0 |
| | girişim | yok (temas) | yok | — |

Not: SolidWorks'ün montaj kütle özelliği ağırlık merkezini KÜTLE ağırlıklı verir (iki malzemenin yoğunluğu farklı):
(0,07367; 0; −0,07348) in. Şartnamedeki değer hacim ağırlıklıdır; bileşen başına hacimlerden hesaplanan değer onunla aynı.

STEP çıktıları: plaka 1 katı / 22 yüz, boru 1 katı / 16 yüz, montaj 2 katı / 38 yüz; B-spline yüz yok (AP203, mm).

## Kararlar
- **Malzeme:** plaka "aluminium" (aile) → `6061 Alaşım` (proje kuralı); boru "316 stainless steel" → SW'de 316 levha/çubuk
  ve 316L var; `AISI 316 Paslanmaz Çelik Levha (SS)` seçildi (Türkçe sldmat'ta doğrulandı). `HM Malzeme`: `Alüminyum`,
  `316 Paslanmaz Boru`.
- **Boru kurgusu:** kullanıcı kuralı "boru da dolu gövde + ayrı iç çap" uygulandı: dolu süpürme + iç çap süpürerek kesme
  (ince unsurlu tek süpürme yerine).
- **Kanallar:** dört kesit tek taslakta, tek kesme unsuru (doğrusal desen yerine). Ölçüleri değiştirmek için taslak düzenlenir.
- **Boyut:** sipariş ölçüsü şartnamede yok; dış ölçü yazıldı. Plaka `152,4x88,9x12,7`; boru `Ø9,525x0,508x830,9`
  (dış çap × et × eksen boyu, mm); montaj `220,66x88,9x12,7`.
- Montajda `Kod`, `Revizyon` 0, `Tanım`, `Adet` 1, `Boyut` yazıldı; `HM Malzeme` montaja yazılmadı.

## Sapmalar
- Boru yüz sayısı 16 (master 38): aynı yüzeyler, daha az yama; şartname "her yama düzeni olur" diyor.
- Master plakadaki 22 boş, sıfır alanlı kabuk (kaynak kusuru) şartname gereği üretilmedi.

## Açık kalanlar
Yok. Teknik resim istenmedi.
