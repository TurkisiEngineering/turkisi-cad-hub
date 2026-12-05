# 261125-008 Alt Kabuk: parça notu

Dosya: `C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\261125-008 Alt Kabuk.SLDPRT`
Kaynak: şartname §3 (sürüm 3), `olculer.json` `alt_kabuk` ve `kubbe.kontur`, lider yanıtları S3, S4, S5.
Betikler (sırayla, her biri kilitli ve ayrı süreçte): `ak0_deneme.ps1` (deneme parçası, kaydedilmedi), `ak1_govde.ps1`, `ak2_direk_delik.ps1`, `ak3_kesim_radyus.ps1`, `ak4_denklem.ps1`, `ak5_teslim.ps1`; yardımcılar `yardim.ps1`.

## Unsur ağacı

| # | Unsur / taslak | Ne yapar |
|---|---|---|
| A1 | Taban Düzlemi | Üst Düzlem + 0.40 (`TabanAltY`); gizli |
| A2 | Taban Taslağı → Taban Gövdesi | Şartname §1 "Kontur": ön yay R80, köşe yayları R13, yan doğrular 1.5°, arka yay R32; Sağ Düzlem izinde yapı çizgisi; kör 2.0 yukarı (y 0.4 → 2.4) |
| A3 | Dudak Taslağı → Dudak | İki ilmek: konturun 2.2 ve 3.4 iç ofseti (yaylar Taban Taslağı yaylarıyla eş merkezli); kör 2.0 (y 2.4 → 4.4) |
| A4 | Direk Taslağı → Kart Direkleri | 4 × Ø5, merkezler yardımcı merkez dikdörtgenin köşelerinde (±22.86; ±28.829); kör 3.15 (→ y 5.55) |
| A5 | M2 Havşa Delikleri (Delik Sihirbazı) | Alt yüzden, 4 × Ø2.4 tümünden, havşa Ø4.4 × 90° (derinlik 1.0); tip 44, ISO, bağlantı elemanı tipi 141 (düz havşa başlı) |
| A6 | Lens Penceresi Taslağı → Lens Penceresi | 19.1 (x) × 21.4 (z), merkez (0; 10.927); tümünden (lider S4) |
| A7 | Ayak Cepleri Taslağı → Ayak Cepleri | Ön 28 × 6 (0; −40), arka 30 × 6 (0; 62), lens ayakları 4 × 18 (±14.55; 10.927); kör 0.25 |
| A9 | Kablo Düzlemi + Dudak Kablo Boşluğu Taslağı → Dudak Kablo Boşluğu | Ön Düzlem + 60; x ±3, y 2.4 … 4.4; tek yön tümünden +Z (yalnız arka dudak kesilir, taban düz; lider S3) |
| A10 | Tekerlek Cebi Taslağı → Tekerlek Cebi | 9 × 9, merkez (0; −17.693); kör 0.6 aşağı (taban eti 1.4) |
| A11 | Lens Penceresi Köşe Radyusları R1 | 4 düşey kenar |
| A12 | Ayak Cebi Köşe Radyusları R2; Tekerlek Cebi Köşe Radyusları R1 | 16 kenar R2 (lens ayaklarında tam yuvarlak uç); 4 kenar R1 |
| A13 | Alt Kenar Pahı 0.5 | Alt yüzün yalnız dış döngüsü (6 kenar; delik/cep/pencere kenarları seçilmedi) |

A8 (kablo kesimi) yok: şartname sürüm 3 / lider S3.

## Ölçüler

| Ad | Değer | Yer | Neyi değiştirir |
|---|---|---|---|
| TabanAltY | 0.4 | Taban Düzlemi (denklem = global `TabanAltY`) | taban alt yüzü |
| OnR, KoseR, ArkaR | 80, 13, 32 | Taban Taslağı | kontur yayları (Dış Gövde ile aynı adlar) |
| YanAci | 1.5° | Taban Taslağı | yan doğruların simetri eksenine açısı |
| OnUcZ, Boy | 48, 122 | Taban Taslağı | ön uç konumu, ön → arka boy |
| TabanKalinlik | 2.0 | Taban Gövdesi (denklem = `AyrimY` − `TabanAltY`) | taban eti |
| DisOnR, DisArkaR | 77.8, 29.8 | Dudak Taslağı (denklem = OnR/ArkaR − (`Et` + `Kayar`)) | dudak dış ilmeği |
| IcOnR, IcArkaR | 76.6, 28.6 | Dudak Taslağı (denklem = OnR/ArkaR − `DudakIc`) | dudak iç ilmeği |
| DudakYukseklik | 2.0 | Dudak | dudak boyu |
| DirekAraX, DirekAraZ, DirekCap | 45.72, 57.658, 5.0 | Direk Taslağı | kart deliği aralığı, direk çapı |
| DirekBoy | 3.15 | Kart Direkleri (denklem = `KartAltY` − `PulT` − `AyrimY`) | direk üstü y 5.55 (+ pul 0.3 = kart altı 5.85) |
| DelikAraX, DelikAraZ | 45.72, 57.658 | M2 Havşa Delikleri Konumları (denklem = DirekAraX/Z) | delikler direklerle birlikte kayar |
| LensEn, LensBoy, LensZ | 19.1, 21.4, 10.927 | Lens Penceresi Taslağı | lens penceresi |
| OnAyakEn/Boy/Z, ArkaAyakEn/Boy/Z | 28/6/40, 30/6/62 | Ayak Cepleri Taslağı | ön/arka PTFE cepleri |
| LensAyakEn/Boy/Ara/Z | 4/18/29.1/10.927 | Ayak Cepleri Taslağı (LensAyakZ = LensZ denklemi) | lens ayakları (simetrik çift) |
| AyakCepDerinlik | 0.25 | Ayak Cepleri | PTFE gömülmesi |
| KabloZ | 60 | Kablo Düzlemi | kablo boşluğu kesim düzlemi |
| KabloBoslukEn, KabloBoslukH, KabloAltY | 6, 2 (= DudakYukseklik), 2.4 (= `AyrimY`) | Dudak Kablo Boşluğu Taslağı | dudaktaki kablo boşluğu |
| TekerCepEn/Boy/Z, TekerCepDerinlik | 9/9/17.693, 0.6 | Tekerlek Cebi | tekerlek cebi |
| LensKoseR, AyakCepKoseR, TekerCepKoseR | 1, 2, 1 | radyuslar | köşe radyusları |
| AltPah, AltPahAci | 0.5, 45° | Alt Kenar Pahı 0.5 | fil ayağı pahı |

Global değişkenler: `TabanAltY` 0.4, `AyrimY` 2.4, `Et` 2, `Kayar` 0.2, `DudakIc` 3.4, `KartAltY` 5.85, `PulT` 0.3 (şartname §0.2).

## Tasarım amacı

- Kontur Dış Gövde ile aynı tablo ve ölçü adlarıyla çizildi; dudak yayları konturla eş merkezli ve denklemle `OnR`/`ArkaR`'ye bağlı: kontur değişince dudak izler.
- Delikler direklerle birlikte kayar (denklem); direk boyu kart yüksekliğinden gelir.
- Lens ayakları lens penceresiyle aynı z'de (denklem).
- Test (ak5): `OnR` 80 → 82: DisOnR 79.8, IcOnR 78.6, hatasız; geri alındı (hacim aynı). `DirekAraX` 45.72 → 46: DelikAraX 46, havşa kenarı x 23'te; geri alındı.

## Kuraldan sapmalar

- İSTİSNA 3 (radyus kabuktan önce) ve SAPMA 1 (pencereler ek gövdelerden önce) bu parçaya uygulanmaz: Alt Kabukta kabuk ve tuş penceresi yok; sıra şartname §3 ve skill §2'deki gibi (gövde → ek gövde → delik → kesim → radyus/pah).
- Havşa delikleri Delik Sihirbazı'nda ISO "düz havşa başlı" (tip 141, `swStandardISOCTSKFlatHead`) özel ölçüyle (Ø2.4 / Ø4.4 × 90°) açıldı. SW'nin bu tipi ISO 7046-1 / DIN 965 H mi, başka bir düz havşa standardı mı, API'den okunamadı (Tanim2 yalnız tip numarası verir); geometri lider S5 ölçüleriyle aynı.
- Vida boyları (lider S5: ön M2×16, arka M2×10) delik geometrisini etkilemez (tümünden havşalı geçiş); satın alınan listesinde (şartname §11).
- Dudak ofseti "Taslak Ofset" ile değil, eş merkezli yaylar + denklemle (şartname A3 "Taslak Ofset kanıtsız; kullanma").

## Kanıtsız / doğrulanmamış noktalar

- Lens penceresi 21.4 × 19.1 LM19-LSI çizimiyle doğrulanmadı (lider S4); lens tabana oturmaz.
- Kart yüksekliği 5.85 tahmin; pul 0.3 modellenmedi (direk ↔ kart 0.3 boşluk beklenir).
- SW malzemesi vekil: `PET` (solidworks materials|PET|247), gerçek malzeme PLA (`HM Malzeme` = PLA). SW kütlesi 19.69 g PET yoğunluğuyla; PLA (≈1.24 g/cm³) ile ≈17.2 g.

## Kontrol değerleri

- Kesin kutu: X −32.0 … 32.0, Y 0.4 … 5.55, Z −48.0 … 74.0 (64 × 5.15 × 122); şartname beklentisi x ±31.99 (±0.05), y 0.4 … 5.55, z −48 … 74.
- Hacim: 13 864.371 mm³ (analitik zincir 13 864.24; fark pah yaklaşık formülünden). Adım adım: taban 14 028.879, dudak +738.947, direk +247.400, havşa −112.461, lens −817.480, ayak −123.000, kablo −14.425, teker −48.600, R1 +1.717, R2 +3.434, R1 +0.515, pah −40.555.
- Özellikler (dosya): HM Malzeme = PLA, Adet = 1, Boyut = 64x5,2x122, Revizyon = 0; konfigürasyon Tanım = "Fare alt kabuğu (taban plakası, dudak, kart direkleri)".

`[Kontrol]::Rapor3($doc, $false, $true)` çıktısı (ak5, son çalıştırma):

```
KONTROL: sorun bulunmadı
Rebuild hatası olan unsurlar: yok
Varsayılan adlı unsur/taslak (anlamlı ad ver): yok
Tam tanımlı olmayan taslaklar: yok
Adsız ölçüler (D1 gibi): yok
Delik verisi (unsurlar.md, Delik Sihirbazı): yok
Katı gövde sayısı: 1
Hacim: 13864,371 mm³   Kütle: 0,02 kg
Kesin dış ölçüler: 64 x 5,15 x 122 mm  (min -32,0,4,-48; Body2.GetExtremePoint)
Malzeme: solidworks materials|PET|247
Özellikler (konfigürasyon Varsayılan): -   eksik: Boyut, Adet, HM Malzeme   (kural gereği dosya düzeyinde)
Özellikler (dosya): Boyut = 64x5,2x122; Adet = 1; HM Malzeme = PLA
Delik Sihirbazı alt taslağı varsayılan adlı (Delik.Name2): yok
Ürün türü: plastik (SW malzemesi 'PET', sınıf Plastikler)  (cam/plastik çağıran tarafından EVET verildi)
Boyut (cam/plastik, dosya): '64x5,2x122' = kesin dış kutu 64 x 5,15 x 122 mm (en büyük fark 0,05 mm)
```

İlk Rapor3 turunda 5 adsız radyus/pah ölçüsü çıktı; adlandırıldı (LensKoseR, AyakCepKoseR, TekerCepKoseR, AltPah, AltPahAci), rapor yeniden "sorun bulunmadı".

## Revizyon notu (2026-11-26, düzeltme turu 3)

Bu turda parça değişmedi; Revizyon 0. Bağımsız son denetimde Rapor3 ve kutu aynı. STL'de x = 0 düzleminde ±0 / 1e-14 mm yinelenen köşeler bit düzeyinde 40 açık kenar gösteriyor; 1e-9 mm kaynakla kapanıyor, dilimleyici kendiliğinden birleştirir.
