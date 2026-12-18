# P04 ABS elektronik kutusu: notlar

## Güncel durum
- Kaynak: `spec.md` (P04: taban, kapak, kapak vidası; 3 gövde). Şartname inç; model birimi mm, kurucu inç girdili (×25,4). Global çerçeve aynen: ayırma düzlemi z = 0 (Ön Düzlem), Z açılma yönü, vida ekseni Z; bütün gövdeler kendi yerinde (birim dönüşüm).
- Dosyalar:
  - `261218-022 ABS Kutu Tabanı.SLDPRT` + `.STEP` (P01)
  - `261218-023 ABS Kutu Kapağı.SLDPRT` + `.STEP` (P02)
  - `261218-024 Havşa Başlı Yıldız Vida Ø0,072x0,5.SLDPRT` + `.STEP` (H1)
  - `261218-027 ABS Elektronik Kutusu Montajı.SLDASM` + `.STEP` (montaj STEP'i, 3 katı)
- Üç gövde de kabul tablosunu tutuyor (aşağıda). `[Kontrol]::Rapor3($doc, $false, $true)` her parçada "sorun bulunmadı": rebuild hatası yok, varsayılan ad yok, taslaklar tam tanımlı, adsız ölçü yok, tek gövde.
- Montaj statik: üç bileşen `AddComponents3` ile birim dönüşümle eklendi ve sabitlendi; mate yok.

## Kabul tablosu karşılaştırması (SW, doğruluk 2)

| Gövde | Değer | Şartname | Model | Fark |
|---|---|---|---|---|
| P01 Taban | Hacim | 0,50384 in³ / 8256,45 mm³ | 0,50384 in³ / 8256,33 mm³ | −0,12 mm³ (−%0,0015) |
| | Alan | 16,4101 in² | 16,4102 in² | +%0,0006 |
| | CoM | (0, 0, −0,2902) | (0, 0, −0,29016) | 0 |
| | Kutu | X ±0,925, Y ±1,2, Z −0,45…0,06 | aynı (kesin kutu 46,99 × 60,96 × 12,954 mm) | 0 |
| | Yüz (bilgi) | 211 | 195 | −16 |
| P02 Kapak | Hacim | 0,47934 in³ / 7854,99 mm³ | 0,47939 in³ / 7855,64 mm³ | +0,65 mm³ (+%0,008) |
| | Alan | 15,9829 in² | 15,9823 in² | −%0,004 |
| | CoM | (0, 0, 0,3372) | (0, 0, 0,33715) | 0 |
| | Kutu | X ±0,925, Y ±1,2, Z 0,03…0,48 | aynı | 0 |
| | Yüz (bilgi) | 89 | 86 | −3 |
| H1 Vida | Hacim | 0,00230 in³ / 37,61 mm³ | 0,00230 in³ / 37,614 mm³ | 0 |
| | Alan | 0,1618 in² | 0,1618 in² | 0 |
| | CoM | (0, 0, −0,2265) | (0, 0, −0,22648) | 0 |
| | Kutu | ±0,081, Z −0,45…0,05 | aynı | 0 |
| | Yüz (bilgi) | 23 | 21 | −2 |
| Montaj | Toplam hacim | 0,98548 in³ | 0,98553 in³ | +%0,005 |
| | Toplam alan | 32,5548 in² | 32,554 in² | 0 |
| | CoM (hacme göre) | (0, 0, 0,0151) | (0, 0, 0,0151) | 0 (SW kütleye göre 0,0114 verir: ABS ile çelik yoğunluğu farklı) |
| | Kutu | X ±0,925, Y ±1,2, Z −0,45…0,48 | aynı | 0 |
| | Girişim P01–P02 | 4,998 mm³ | 5,00 mm³ (2 × 1,16 + 4 × 0,67; dilin dış yanağı oluğun dış duvarına biniyor) | 0 |
| | Girişim P02–H1 | 0,055 mm³ | 0,05 mm³ | 0 |
| | Girişim P01–H1 | yok | yok | — |

Yüz sayısı farkı: SolidWorks eş yüzeyli komşu yüzleri birleştiriyor ve dönel yüzleri dikişte bölmüyor (bilgi değeri).

## Unsur ağaçları

### 261218-022 ABS Kutu Tabanı (P01)
| # | Unsur | Ne yapar | Ölçüm sonrası (in³ / in²) |
|---|---|---|---|
| 1 | Dış Gövde Taslağı / Dış Gövde | Ön Düzlem'de (z = 0) keskin köşeli 1,85 × 2,40 dikdörtgen, aşağı 0,45, 3° içe eğim (B1) | 1,9532 / 12,470 (elle hesap 12,4695) |
| 2 | Boşluk Taslağı / Boşluk | C çevresi (45° pahlı köşeler), aşağı 0,39, 1° içe eğim (B3) | 0,4939 / 15,388 (elle 15,3884) |
| 3 | Dudak Taslağı / Dudak | Dış R0,09 yuvarlatılmış dikdörtgen + iç keskin dikdörtgen halka, yukarı 0,03, 3° içe eğim (B5; iki yüz de yukarı daralır) | 0,5057 / 15,852 (elle +0,4637) |
| 4 | Dudak Üst Düzlemi | z = 0,03 (gizli) | |
| 5 | Dil Taslağı / Dil | 4 kanal: X yanlarında y −1,07085…1,07085, Y yanlarında x −0,79585…0,79585, taban eni 0,0385, yarım daire uçlar; yukarı 0,03, 10° içe eğim (B6) | 0,5132 / 16,239 (elle +0,3864) |
| 6 | Dil Üst Radyusları R0,005 | z = 0,06'daki 16 üst kenar (yanaklar ve yuvarlak uçlar) | |
| 7 | Kama Yeri Taslağı / Kama Yeri (Dil Boşluğu) | X yanlarında \|y\| < 0,156 dili düz (eğimsiz) uçlarla keser; dil 6 parçaya ayrılır | 0,5125 / 16,191 |
| 8 | Köşe Cepleri Taslağı / Köşe Cepleri | 4 köşe cebi, z = 0'dan aşağı 0,035, 1° içe eğim (B7) | 0,5115 / 16,208 |
| 9 | Göbek Taslağı / Göbek | z = 0,03'te r 0,0925, aşağı döşemeye 0,42, 1° dışa eğim (B8) | 0,5238 / 16,457 (elle +0,2494) |
| 10 | Nervür Taslağı / Nervürler | z = 0'da artı biçimli 4 kol (uç 0,123, kalınlık 0,03), döşemeye 0,39, 1° dışa | |
| 11 | Nervür Basamak Düzlemi | z = −0,035 (gizli) | |
| 12 | Nervür Uçları Taslağı / Nervür Uçları | z = −0,035'te kollar 0,15221'e kadar (yarı kalınlık 0,015611 = 0,015 + 0,035·tan 1°), döşemeye 0,355, 1° dışa (B9) | 0,5270 / 16,634 (elle +0,1774) |
| 13 | Vida Deliği Taslağı / Vida Deliği (Havşa ve Ø0,095) | Sağ Düzlem'de profil, döndürerek kesme: Ø0,17 × 0,021 havşa yuvası, 82° koni, Ø0,095 göbek üstüne kadar (B11) | 0,5230 / 16,763 (elle +0,1293) |
| 14 | Taban Alt Düzlemi | z = −0,45 (gizli) | |
| 15 | Etiket Cebi Taslağı / Etiket Cebi | Alt yüzde halka oluk, 0,01 derin (B12) | 0,5215 / 16,908 |
| 16 | Döşeme Radyusları R0,03 | Döşemenin 4 düz duvar kenarı (pah kenarları keskin) (B4) | 0,5229 / 16,819 |
| 17 | Nervür ve Göbek Dip Radyusları R0,005 | Döşemedeki nervür ve göbek dip kenarları, 16 kenar (B10) | 0,5229 / 16,817 |
| 18 | Dış Radyuslar R0,1 | 4 düşey köşe + 4 alt çevre kenarı tek unsurda; köşelerde küre (B1 köşe radyusu + B2) | 0,50384 / 16,4102 |

### 261218-023 ABS Kutu Kapağı (P02)
| # | Unsur | Ne yapar | Ölçüm sonrası (in³ / in²) |
|---|---|---|---|
| 1 | Kapak Alt Düzlemi | z = 0,03 (gizli) | |
| 2 | Dış Gövde Taslağı / Dış Gövde | z = 0,03'te keskin 1,85 × 2,40, yukarı 0,45, 3° içe (L1) | 1,9532 / 12,470 |
| 3 | Boşluk Taslağı / Boşluk | C çevresi, yukarı 0,39, 1° içe (L3) | 0,4939 / 15,388 |
| 4 | Oluk Taslağı / Oluk | İç R0,05 ve dış R0,0885 yuvarlatılmış dikdörtgenler arası halka, yukarı 0,035, 10° içe (L5) | 0,4848 / 15,862 |
| 5 | Kama Taslağı / Kamalar | X yanlarında \|y\| ≤ 0,146 oluğu dolduran blok, yukarı 0,035, 3° içe (uç yüzler 0,146 → 0,14417) (L6) | 0,4855 / 15,832 |
| 6 | Göbek Alt Düzlemi | z = 0,035 (gizli) | |
| 7 | Göbek Taslağı / Göbek | z = 0,035'te r 0,0925, tavana 0,385, 1° dışa (L7) | 0,4966 / 16,060 |
| 8 | Nervür Taslağı / Nervürler | z = 0,035'te artı biçimli kollar (uç 0,153, kalınlık 0,03), tavana 0,385, 1° dışa (L8) | 0,5000 / 16,248 |
| 9 | Vida Deliği Taslağı / Vida Deliği Ø0,07 | z = 0,035'ten z = 0,42'ye düz dipli kör delik (L9) | 0,4985 / 16,333 |
| 10 | Kapak Üst Düzlemi | z = 0,48 (gizli) | |
| 11 | Etiket Cebi Taslağı / Etiket Cebi | Üst yüzde halka oluk, 0,01 derin (L10) | 0,4971 / 16,478 |
| 12 | Tavan Radyusları R0,03 | Tavanın 4 düz duvar kenarı (L4) | 0,4984 / 16,389 |
| 13 | Dış Radyuslar R0,1 | 4 düşey köşe + 4 üst çevre kenarı, köşelerde küre (L1 köşe + L2) | 0,47939 / 15,9823 |

### 261218-024 Havşa Başlı Yıldız Vida Ø0,072x0,5 (H1)
| # | Unsur | Ne yapar | Ölçüm sonrası |
|---|---|---|---|
| 1 | Vida Profili Taslağı / Vida Gövdesi | Sağ Düzlem'de profil, döndürme: baş r 0,081 (z −0,45), 84° koni, gövde r 0,036 z 0,05'e kadar | 0,0024 in³ / 0,151 in² |
| 2 | Vida Baş Düzlemi | z = −0,45 (gizli) | |
| 3 | Yıldız Yuva Taslağı / Yıldız Yuva | 16 köşeli yıldız ağzı, yukarı 0,03, 4° içe eğim (taban 0,0021 içe ofset) | 0,00230 / 0,1618 |

Ölçü adları: `Derinlik`, `EgimAcisi` (eğimli ekstrüzyon ve kesmeler), `Ofset` (düzlemler), `Yaricap` (radyuslar), `Aci` (döndürmeler). Taslaklar şartname koordinatlarından `sgFIXED` ile tam tanımlı (durum 3).

## Özellikler (dosya düzeyi)
| Dosya | Kod | HM Malzeme | SW malzemesi | Adet | Boyut (dış ölçü mm) | Revizyon |
|---|---|---|---|---|---|---|
| Taban | 261218-022 | Siyah ABS | ABS | 1 | 46,99x60,96x12,954 | 0 |
| Kapak | 261218-023 | Siyah ABS | ABS | 1 | 46,99x60,96x11,43 | 0 |
| Vida | 261218-024 | Çelik | AISI 1020 | 1 | 4,115x4,115x12,7 | 0 |
| Montaj | 261218-027 | Muhtelif | — | 1 | 46,99x60,96x23,622 | 0 |

`Boyut` dış ölçüdür; sipariş ölçüsü şartnamede yok. Her dosyada `Tanım` var.

## Kararlar
- **Malzeme:** "ABS, black" → SW `ABS`, `HM Malzeme` = `Siyah ABS`. Vida "steel" (aile) → proje kuralıyla `AISI 1020`, `HM Malzeme` = `Çelik`.
- **Dış gövde (B1/B2, L1/L2):** keskin köşeli dikdörtgen 3° eğimle çekildi, sonra 4 düşey köşe + 4 alt (kapakta üst) kenar tek R0,1 radyus unsurunda yuvarlatıldı. Bu, şartnamenin "sabit R0,1 köşe, ekseni köşegen boyunca eğik silindir" tarifini ve köşelerdeki küre parçalarını (merkez (±0,80652, ±1,08152, −0,35)) kendiliğinden verir; ayrı küre/silindir kurmak gerekmedi.
- **Köşe cepleri (B7):** şartnamedeki çevrenin pah parçası (0,75062; 1,12) → (0,845; 1,02562) yerine boşluğun içinden geçen bir yol kullanıldı ((0,74; 1,10) ve (0,825; 1,015) noktaları). Gerekçe: pah çizgisi boyunca 1° eğimli cep duvarı ile ters eğimli boşluk pahı arasında üstte sıfır kalınlıklı ince bir kama duvar kalıyordu. İlk kurulumda bu kamayla alan +%0,22 (16,4464) çıktı, hacim aynıydı. Kama kaldırılınca (şartnamenin "z −0,035 altında köşeyi B3 pahı kapatır" ifadesiyle uyumlu) alan 16,4102 oldu (şartname 16,4101). Cebin pah dışındaki duvarları şartnamedeki gibi 1° eğimli.
- **Dil ucu:** X yanlarındaki dil sürekli kanal olarak kurulup üst kenarları radyuslandı, sonra \|y\| < 0,156 düz kesimle ayrıldı; böylece şartnamedeki "düz düşey uç" eğimsiz ve keskin üst kenarlı çıktı.
- **Kapak kamaları (L6):** oluk sürekli kesildi, kama bölgesi 3° eğimli blokla yeniden dolduruldu (uç yüzler \|y\| 0,146 → 0,14417).
- **Nervürler (B9):** iki eğimli ekstrüzyon: z = 0'dan 0,123'e kadar üst kısım ve z = −0,035'ten 0,15221'e kadar uç kısım; yan yüzleri aynı 1° düzlemde birleşiyor, basamak yüzü 0,123 → 0,12361.
- **Delikler:** taban vida deliği (havşa yuvası + koni + Ø0,095) döndürerek kesme, kapak deliği Ø0,07 kör Kes-Ekstrüzyon (şartname koordinatlarının birebir kopyası; Delik Sihirbazı'nın standart havşa ölçüleri şartnameyle aynı değil).
- Şartname girişimleri (P01–P02 4,998 mm³, P02–H1 0,055 mm³) olduğu gibi üretildi.

## Kuraldan sapmalar
- Radyuslar sonda, tek istisna `Dil Üst Radyusları R0,005`: kama yeri kesiminden önce (düz uç keskin kalsın diye).
- Taslaklar ölçü ve ilişkiyle değil `sgFIXED` ile tam tanımlı (şartname koordinat kopyası).
- Delik Sihirbazı yok (yukarıda "Delikler").
- Tasarım amacı sınaması (ölçü değiştir, rebuild) yapılmadı: model şartnamenin birebir kopyası.

## Sapmalar ve bilinen sınırlamalar
- Kapak hacmi +0,65 mm³ (+%0,008), alan −%0,004; tolerans içinde, neden aranmadı.
- Yüz sayıları 195 / 86 / 21 (şartname 211 / 89 / 23): bilgi değeri, SolidWorks yüz birleştirmesi.
- Köşe cebinin pah bölgesindeki yolu şartnamenin yazdığı çevreden farklı (yukarıda); geometri ölçüleri şartnameyle aynı.
