# PCB Referans: `261125-009 PCB Referans.SLDPRT`

Şartname §8, kanıtlı yedek yol (STEP içe aktarma yok). Montaj ve girişim kontrolü içindir, **basılmaz**. Küresel çerçevede (tasarım konumunda) çizildi.

Betikler (sırasıyla): `pcb1_kart.ps1` (yeni parça + kart, kod 009 ile ilk kayıt), `pcb2_govdeler.ps1` (yer kaplamaları), `pcb3_kesimler.ps1` (delik/kesimler, özellikler, amaç testi, Kontrol), `pcb4_duzelt.ps1` (RP2040 adı), `pcb5_govde_adi_tani.ps1` (gövde adı tanısı; iki gövdeye yeni ad yazdı), `pcb6_kontrol_kayit.ps1` (son Kontrol + kayıt). Ortak yardımcılar `..\Grup B Ortak\yardimci.ps1`. Günlükler `pcb*.log`.

## Unsur ağacı

| # | Unsur (taslak) | Ne yapar |
|---|---|---|
| 1 | Kart Düzlemi | Üst Düzlem + 5.85 (`KartAltY`) |
| 2 | Kart Gövdesi (Kart Taslağı) | 16 doğrulu kontur (köşe pahları 0.508, tekerlek çentiği 12.7 × 24.638, dip pahları 1.27), kör 1.595 yukarı (y 5.85 → 7.445) |
| 3 | Bileşen Düzlemi | Kart Düzlemi + 1.595 (`KartUstOfset`, y 7.445 = bileşen oturma yüzü) |
| 4 | Plunger Düzlemi | Bileşen Düzlemi + 5.0 (y 12.445) |
| 5 | Dupont Düzlemi | Bileşen Düzlemi + 2.54 (y 9.985) |
| 6 | D2F Gövdeleri | 6 dikdörtgen, 5.0 yukarı, birleştirmesiz → 6 gövde (SW1…SW6 D2F Gövdesi) |
| 7 | D2F Plungerları | 6 dikdörtgen 2.9 × 1.2, 1.0 yukarı → 6 gövde (SW1…SW6 Plunger) |
| 8 | PMW3360 Sensörü | 9.1 × 16.2 × 3.3 |
| 9 | RP2040 Yongası | 7 × 7 × 0.92 (QFN-56, U3) |
| 10 | EC10E Gövdesi | 4.4 × 9.6 × 11.0 (x −13.59…−9.19; pcb_ozet.md §4) |
| 11 | USB Başlığı | 10.16 × 2.54 × 8.54 (pinler dahil, üst 15.985) |
| 12 | Dupont Fişi | 10.36 × 2.74 × 14.0 (y 9.985 … 23.985, varsayım: şartname/olculer.json) |
| 13 | Göbek Düzlemi | Sağ Düzlem 15.39 −X (`GobekUcX`) |
| 14 | Encoder Göbeği | Ø5.2, +X'e 8.0 (x −15.39 … −7.39), eksen (y 14.445, z −17.693) |
| 15 | M2 Delikleri Ø2.2 | Delik Sihirbazı tip 25, ISO matkap Ø2.2, tümünden, 4 konum (±22.86, ±28.829) |
| 16 | Göbek Deliği Ø3.6 (taslak) | Kes-Ekstrüzyon Ø3.6, Göbek Düzlemi'nden +X'e kör 8.0; daire göbek kenarıyla eş merkezli |
| 17 | Lens Kesiği (taslak) | 8.6 × 17.26, merkez (0, 11.657); Kart Düzlemi'nden yukarı kör 1.595 |

Gövdeler (19): Kart, SW1–SW6 D2F Gövdesi, SW1–SW6 Plunger, PMW3360 Sensörü, RP2040 Yongası, Enkoder Gövde Kutusu, Enkoder Göbek Silindiri, USB Başlığı, Dupont Fişi.

## Ölçüler (başlıcalar)

| Ad | Değer | Yer | Neyi değiştirir |
|---|---|---|---|
| KartEn / KartBoy | 49.784 / 61.722 | Kart Taslağı | kart dış ölçüsü (Sağ Düzlem'e simetrik) |
| KartOnZ | 30.861 | Kart Taslağı | ön kenarın orijinden uzaklığı |
| CentikEn / CentikDerinlik | 12.7 / 24.638 | Kart Taslağı | tekerlek çentiği |
| CentikAgizPahX/Z, OnKosePahX/Z, ArkaKosePahX/Z | 0.508 | Kart Taslağı | köşe pahları (sol yarı; sağ yarı simetri ilişkisiyle) |
| CentikDipPahX/Z | 1.27 | Kart Taslağı | çentik dip pahları |
| KartKalinlik | 1.595 | Kart Gövdesi | kart kalınlığı (1.51 + 0.085) |
| SW*En/Boy/X/Z, SW*PEn/…, SensorEn/…, RP2040En/…, EC10EEn/…, USBEn/…, DupontEn/… | — | yer kaplama taslakları | kutu boyu ve köşe konumu |
| *Yukseklik | — | yer kaplama unsurları | kutu yüksekliği |
| GobekCap / GobekY / GobekZ / GobekBoy | 5.2 / 14.445 / 17.693 / 8.0 | Encoder Göbeği | göbek |
| M2AraX / M2AraZ / M2X / M2Z | 45.72 / 57.658 / 22.86 / 28.829 | M2 Delikleri Konumları | delik deseni |
| GobekDelikCap / GobekDelikBoy | 3.6 / 8.0 | Göbek Deliği | iç delik (mate için) |
| LensEn / LensBoy / LensX / LensZ | 8.6 / 17.26 / 4.3 / 3.027 | Lens Kesiği Taslağı | sensör açıklığı |

## Tasarım amacı

- Kart Sağ Düzlem'e simetrik (8 nokta çifti simetri ilişkisi, orijinden çentik dibine yardımcı eksen). Test: `KartEn` 49.784 → 51.784 → kart x ±25.892 (iki yana eşit), geri alındı, hacim aynı.
- Göbek deliği göbek kenarına eş merkezli: göbek taşınırsa delik izler.
- Yer kaplamaları kart yüzüne (Bileşen Düzlemi) bağlıdır.

## Kuraldan sapmalar

1. **Lens Kesiği tümünden değil, kör 1.595 (kart kalınlığı):** tümünden kesim PMW3360 gövdesini de keserdi (çok gövdeli parça). Sensör gövdesi hacmi kesimden önce ve sonra 486.486 mm³ (değişmedi).
2. **Göbek Deliği Kes-Ekstrüzyon ve kör 8.0:** EC10E içi boş milin iç çapı (SKILL §4: gövde iç çapı → Kes-Ekstrüzyon). Tümünden kesim aynı eksendeki SW3 plunger'ını da keserdi.
3. **Örtüşen gövdeler (bilerek):** Enkoder Göbek Silindiri, Enkoder Gövde Kutusu'nun içinden geçer (STEP yer kaplamasındaki gibi, mil gövdeden geçer). USB Başlığı (pinler dahil, üst 15.985) ile Dupont Fişi y 9.985 … 15.985'te örtüşür (pinler fişin içinde). Toplam hacim (8048.078 mm³) örtüşmeleri iki kez sayar.
4. **Kart kalınlığı 1.595** (görevde "1.6"): şartname §8 "kör 1.595" ve kart üstü = bileşen oturma yüzü 7.445 (kule alt yüzü) olduğu için.
5. **Çok gövde ve malzemesizlik bilinçli:** referans parça; SW malzemesi atanmadı, `HM Malzeme` = `Referans (basılmaz)` (görev kuralı). Kontrol bu iki maddeyi sorun sayar (beklenen).
6. **Gövde adları:** Göbek Deliği kesimi iki gövdeyi birden kestiği için SW iki gövdeyi `Göbek Deliği Ø3.6[1]/[2]` diye yeniden adlandırdı; eski adlar (`Encoder Göbeği`, `EC10E Gövdesi`) yeniden yazılamadı (SW sessizce reddetti), bu yüzden gövdelere `Enkoder Göbek Silindiri` ve `Enkoder Gövde Kutusu` adları verildi. Unsur adları değişmedi.
7. `RP2040` unsur adı Kontrol'de "varsayılan ad" sayıldı → `RP2040 Yongası`.

## Bilinen sınırlamalar / kanıtsız noktalar

- Bileşen Düzlemi ofseti (1.595) `KartKalinlik`'e denklemle bağlı değil: kart kalınlığı değişirse ofseti de değiştir.
- EC10E gövde kutusu x aralığı pcb_ozet.md'den (olculer.json'daki Encoder1 kutusu göbeği de içeriyor). Göbek deliği Ø3.6 yer kaplama modelinden; gerçek D-delik doğrulanmadı (şartname S7).
- Dupont fiş gövdesi 14 mm ve 10.16 × 2.54 varsayımdır (şartname §12 madde 9).
- Lens modellenmedi (şartname).

## Kontrol değerleri

- Hacim 8048.078 mm³ (kart 4403.323 − 4 delik 24.253 − lens 236.755 = 4142.315; bileşenler toplamı ayrı).
- Kesin kutu: X −24.892 … 24.892, Y 5.85 … 23.985, Z −30.861 … 30.861 (49.784 × 18.135 × 61.722).
- Özellikler (dosya): HM Malzeme `Referans (basılmaz)`, Adet `1`, Boyut `49,8x18,1x61,7` (X × Y × Z), Revizyon `0`; Tanım (konfigürasyon) `Fare PCB referansı: kart + yer kaplama gövdeleri (basılmaz)`.
- Kaydet-kapat-aç sonrası 19 gövde adı, hacim ve kutu aynı.
- Ofset düzlemleri gizli. Bütün taslaklar durum 3.

### Kontrol çıktısı (`[Kontrol]::Rapor3($doc,$false,$true)`, son)

```
KONTROL: 2 sorun
Katı gövde sayısı: 19  <-- tek gövde beklenir mi?
Hacim: 8048,078 mm³   Kütle: 0,008 kg
Dış ölçüler: 49,784 x 18,135 x 61,722 mm  (min -24,89,5,85,-30,86)
Kesin dış ölçüler: 49,784 x 18,135 x 61,722 mm  (min -24,89,5,85,-30,86; Body2.GetExtremePoint)
Malzeme: ATANMAMIŞ (kütle 1000 kg/m³ ile hesaplanır; MaterialIdName 'Steel' atanmış sayılmadı)
Özellikler (konfigürasyon Varsayılan): -   eksik: Boyut, Adet, HM Malzeme
Özellikler (dosya): Boyut = 49,8x18,1x61,7; Adet = 1; HM Malzeme = Referans (basılmaz)
Boyut (cam/plastik, dosya): '49,8x18,1x61,7' = kesin dış kutu 49,78 x 18,14 x 61,72 mm (en büyük fark 0,03 mm)
Gövde malzemeleri: (19 gövdenin hepsi) YOK
```

`Rapor3($doc,$true,$true)` (ayrı gövde beklenen): **1 sorun** (yalnız malzeme ATANMAMIŞ, beklenen). Konfigürasyon düzeyinde Boyut/Adet/HM Malzeme yok: kural gereği dosya düzeyinde.

## Revizyon notu (2026-11-26, düzeltme turu 3)

Bu turda parça değişmedi; Revizyon 0. Bağımsız son denetimde Rapor3 ve kutu aynı. Malzemesiz olması bilinçli (Rapor3'teki tek madde).
