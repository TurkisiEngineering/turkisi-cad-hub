# DPI Tuşu: `261125-012 DPI Tuşu.SLDPRT`

Şartname §7 (sürüm 3, lider S1 dur halkası). Küresel çerçevede, eksen (x 0.67, z −2.413), Y'ye paralel. Kabuk ters dururken içten tüpe takılır; flanş tüp altına dayanır (üst dur), 0.9 inişte dur halkası SW4 gövdesine oturur.

Betik: `dpi1.ps1` (bütün parça, amaç testi, Kontrol, kod 012 ile kayıt). Günlük `dpi1.log`.

## Unsur ağacı

| # | Unsur (taslak) | Ne yapar |
|---|---|---|
| 1 | Flanş Düzlemi | Üst Düzlem + 13.645 (`FlansAltY`) |
| 2 | Flanş (Flanş Taslağı) | Ø6.4, 1.0 yukarı (y 13.645 → 14.645) |
| 3 | Dur Halkası (taslak) | Ø5.4 / Ø4.0 halka, flanş altından 0.3 aşağı (y 13.345); daireler flanş kenarıyla eş merkezli |
| 4 | Sap (taslak, flanş üst yüzü) | Ø3.6, 16.655 yukarı (y 31.3; dış yüzden 1.54 çıkık); flanş kenarıyla eş merkezli |
| 5 | Sap Ucu Radyusu R1.5 | sap üst kenarı (kapak ucu) |

## Ölçüler

| Ad | Değer | Yer | Neyi değiştirir |
|---|---|---|---|
| FlansCap / FlansX / FlansZ | 6.4 / 0.67 / 2.413 | Flanş Taslağı | flanş çapı ve tuş ekseni (bütün parça izler) |
| FlansKalinlik | 1.0 | Flanş | |
| HalkaDisCap / HalkaIcCap / HalkaYukseklik | 5.4 / 4.0 / 0.3 | Dur Halkası | dur halkası (iniş 0.9) |
| SapCap / SapBoy | 3.6 / 16.655 | Sap | kılavuz Ø4.0'da 0.2/yan |
| SapUcR | 1.5 | Sap Ucu Radyusu | |

## Tasarım amacı

- Tuş ekseni tek yerde (`FlansX`, `FlansZ`); halka ve sap flanş kenarına eş merkezli. Test: `FlansX` 0.67 → 1.67 → kutu x −1.53 … 4.87, hacim aynı, hatalı unsur yok; geri alındı.

## Kuraldan sapmalar

- Yok. (Dur Halkası taslağı şartnamedeki "flanş alt yüzü" yerine aynı konumdaki Flanş Düzlemi'nde çizildi; geometri aynı.)

## Bilinen sınırlamalar / kanıtsız noktalar

- Strok 0.9 ve D2F OP toleransı: gerçek D2F ölçülünce kesinleşir (şartname §12 madde 8).
- SW malzemesi vekil: **PET** (gerçek malzeme PLA; `HM Malzeme` = PLA).

## Kontrol değerleri

- Hacim 200.353 mm³. Elle: flanş 32.170 + halka 3.101 + sap 169.527 − R1.5 radyus 4.445 = 200.353 (birebir).
- Kesin kutu: X −2.53 … 3.87, Y 13.345 … 31.3, Z −5.613 … 0.787 (6.4 × 17.955 × 6.4) = şartname kutusu.
- Özellikler (dosya): HM Malzeme `PLA`, Adet `1`, Boyut `6,4x18x6,4` (X × Y × Z), Revizyon `0`; Tanım `DPI tuşu: kapak ucu R1.5 + Ø3.6 sap + tutucu flanş Ø6.4, dur halkası`. SW malzemesi `solidworks materials|PET|247` (vekil, gerçek PLA).
- Flanş Düzlemi gizli. Bütün taslaklar durum 3. Kaydet-kapat-aç sonrası hacim, kutu, malzeme aynı.

### Kontrol çıktısı (`[Kontrol]::Rapor3($doc,$false,$true)`)

```
KONTROL: sorun bulunmadı
Katı gövde sayısı: 1
Hacim: 200,353 mm³   Kütle: 0 kg
Dış ölçüler: 6,4 x 17,955 x 6,4 mm  (min -2,53,13,35,-5,61)
Kesin dış ölçüler: 6,4 x 17,955 x 6,4 mm  (min -2,53,13,35,-5,61; Body2.GetExtremePoint)
Malzeme: solidworks materials|PET|247
Özellikler (konfigürasyon Varsayılan): -   eksik: Boyut, Adet, HM Malzeme
Özellikler (dosya): Boyut = 6,4x18x6,4; Adet = 1; HM Malzeme = PLA
Ürün türü: plastik-talaşlı: plastik (SW malzemesi 'PET', sınıf Plastikler) (cam/plastik çağıran tarafından EVET verildi)
Boyut (cam/plastik, dosya): '6,4x18x6,4' = kesin dış kutu 6,4 x 17,96 x 6,4 mm (en büyük fark 0,05 mm)
```

## Düzeltme turu (lider S16, `dpi2_govde_adi.ps1 -Ad "DPI Tuşu"`, günlük `dpi2.log`)

- Tek katı gövdenin adı `Sap Ucu Radyusu R1.5` (SW'nin son unsur adı) → **`DPI Tuşu`** (= parça adı, S16). Kaydet-kapat-aç sonrası ad kalıcı.
- Geometri değişmedi: hacim 200.353 mm³, kesin kutu X −2.53 … 3.87, Y 13.345 … 31.3, Z −5.613 … 0.787.
- DG6 (S13) etkisi yok: sap üstü `sap_ust_y` kubbe yüksekliğinden hesaplanır (tuş ekseni x 0.67, z −2.413, sırt kenarından uzak); `kubbe_geo` ile R_sirt 12 / 7.5 / 7 için yeniden hesap: üçünde de 31.3 (değişmedi).
- Rapor3 (bu tur): "KONTROL: sorun bulunmadı", katı gövde 1, Boyut `6,4x18x6,4` = kesin kutu (fark 0,05 mm). Kayıt: KAYIT TAMAM, 82 214 bayt.

## Revizyon notu (2026-11-26, düzeltme turu 3)

Betik: `03 Betikler\Düzeltme 3\dpi3_denklem.ps1` (`dpi3.log`). `Revizyon` 0 kaldı. Geometri değişmedi.

- Global: `Strok` = 0.9, `PlungerBosluk` = 0.2.
- `FlansAltY@Flanş Düzlemi` = 13.445 + PlungerBosluk = 13.645 (flanş altı = SW4 plunger üstü + boşluk).
- `HalkaYukseklik@Dur Halkası` = FlansAltY − 12.445 − Strok = 0.3 (Strok inişte halka altı SW4 gövde üstüne oturur).
- `SapBoy@Sap` = 31.3 − FlansAltY − FlansKalinlik = 16.655 (görevde istenmedi; PlungerBosluk değişince sap ucu kabuk dışında y 31.3'te kalsın diye eklendi. 31.3 = `olcu_uret.py` `sap_ust_y`, kubbeden hesaplanan sabit).
- Önce/sonra: hacim 200.3535 = 200.3535, kesin kutu aynı (X −2.53 … 3.87, Y 13.345 … 31.3, Z −5.613 … 0.787); `Boyut` 6,4x18x6,4 aynı.
- Testler: Strok 1.0 → HalkaYukseklik 0.2, hacim 199.3199 (beklenen −0.1·π/4·(5.4² − 4²)), halka altı y 13.445; PlungerBosluk 0.3 → FlansAltY 13.745, HalkaYukseklik 0.4, SapBoy 16.555, kutu y 13.345 … 31.3 (alt ve üst yerinde); ikisi de geri alındı.
- Plunger köşelerinde basılma: öteleme olduğundan dört köşede de 0.700 (SW dur ötelemesi 0.90001; 0.6 … 0.75 içinde, değişiklik gerekmedi).
- Rapor3: "KONTROL: sorun bulunmadı", katı gövde 1 (`DPI Tuşu`). Kayıt: KAYIT TAMAM (kopya testi 82 396 bayt), dosya 82 980 bayt; yeniden açılınca hacim 200.3535, 5 denklem, hatasız.
