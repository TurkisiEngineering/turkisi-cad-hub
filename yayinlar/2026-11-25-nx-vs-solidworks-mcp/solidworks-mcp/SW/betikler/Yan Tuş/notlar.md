# 261125-011 Yan Tuş: parça notu

Dosya: `C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\261125-011 Yan Tuş.SLDPRT` (Adet 2, aynı parça)
Kaynak: şartname §6 (sürüm 3), `olculer.json` `yan_tus`, lider yanıtları S1, S9, S12, S15, S16.
Betikler: `yt1_govde.ps1` (Y1–Y8 + kayıt), `yt2_teslim.ps1` (denklemler, özellik, test, kontrol), `yt3_boyut.ps1` (Boyut yuvarlama düzeltmesi), `yt4_strok_denklem.ps1` (S15/S16: gövde adı, `Strok`/`PlungerBosluk` global değişkenleri ve denklemleri, Strok testi; günlük `yt4.log`, ilk başarısız deneme `yt4_ilk_deneme.log`); yardımcılar `yardim.ps1` (Alt Kabuk klasöründekinin kopyası).

## Konum

Tasarım konumu ileri tuş SW5: z_merkez 5.207, pim ekseni (x −26; y 14), Z'ye paralel. İkinci örnek (geri tuş, SW6) montajda +17.78 Z'de konumlanır (şartname §9: eş merkezli Ø2.0 ↔ kabuk yan pimi Ø1.8 + Ön ↔ Ön mesafe 17.78). Parça içinde ikinci örnek yok.

## Unsur ağacı

| # | Unsur / taslak | Ne yapar |
|---|---|---|
| Y1 | Kol Düzlemi | Ön Düzlem − 1.793 (z_merkez − 7); gizli |
| Y2 | Göbek ve Bağlantı Taslağı → Göbek ve Bağlantı | Tek kapalı kontur: R2 göbek yayı (merkez = pim ekseni) + bağlantı x −27.9 … −25.0, y → 18.25; kör 9.3 (+Z, z −1.793 … 7.507) |
| Y3 | Ped Düzlemi + Ped Taslağı → Ped | Ön Düzlem − 5.793; x −32.39 … −26.0, y 18.25 … 23.75; kör 14 (+Z) |
| Y4 | Kol Kolu Düzlemi + Kol Taslağı → Kol | Ön Düzlem + 3.207; x −26.0 … −17.13, y 14.145 … 16.145; kör 4 (+Z) |
| Y5 | Kol Alt Düzlemi + Kol Nubu Taslağı → Kol Nubu | Üst Düzlem + 14.145; Ø2.5 (−18.38; 5.207); kör 0.5 aşağı (uç y 13.645) |
| Y6 | Kol Durdurucu Taslağı → Kol Durdurucu | Aynı düzlem; x −22.0 … −20.5, z 3.207 … 7.207; kör `DurYukseklik` = 1.050394 aşağı (alt y 13.0946; denklemle `Strok`'a bağlı) |
| Y7 | Ø2 Pim Deliği (Delik Sihirbazı) | Göbeğin z = −1.793 yüzünden, Ø2.0, tümünden (tip 25) |
| Y8 | Ped Kenar Radyusları R0.8 | Ped dış yüzünün (x −32.39) 4 kenarı |

## Ölçüler

| Ad | Değer | Yer | Not |
|---|---|---|---|
| GobekBasZ, PedBasZ, KolBasZ | 1.793 (ters), 5.793 (ters), 3.207 | ofset düzlemler | z_merkez − 7 / − 11 / − 2 |
| GobekR, PimX, PimY | 2.0, 26, 14 | Göbek ve Bağlantı Taslağı | pim ekseni |
| BagSagX, BagSolX, BagUstY | 1.0, 1.9, 4.25 | Göbek ve Bağlantı Taslağı | bağlantı (üstü y 18.25 = ped altı) |
| GobekBoy | 9.3 | Göbek ve Bağlantı | |
| PedEn, PedBoy, PedSagX, PedAltY, PedUzunluk | 6.39, 5.5, 26 (= PimX), 18.25 (= PimY + BagUstY), 14 | Ped | ped alt yüzü = dinlenme dayanağı yüzü (S12) |
| KolBoy, KolKalinlik, KolSolX, KolAltY, KolEn | 8.87, 2.0, 26 (= PimX), 14.145 (= 13.445 + PlungerBosluk + NubBoy), 4.0 | Kol | KolAltY denklemle sürülür (S16) |
| KolAltDuzlemY | 14.145 (= KolAltY) | Kol Alt Düzlemi | |
| NubCap, NubX, NubZ, NubBoy | 2.5, 18.38, 5.207 (= KolBasZ + KolEn/2), 0.5 | Kol Nubu | uç y 13.645 = plunger üstü 13.445 + PlungerBosluk; NubBoy sürücü ölçü (nub boyu değişirse kol yükselir) |
| DurEn, DurBoy, DurX, DurZ, DurYukseklik | 1.5, 4.0 (= KolEn), 22.0, 3.207 (= KolBasZ), 1.050394 (= KolAltY − 12.445 − Strok·(PimX − DurX + DurEn)/(PimX − NubX)) | Kol Durdurucu | alt 13.0946 = D2F gövde üstü 12.445 + Strok·5.5/7.62 (S1) |
| Strok, PlungerBosluk | 0.9, 0.2 | global değişkenler (S16) | şartname §0.2; Strok gerçek D2F ölçülünce tek yerden değişir |
| PimDelikX, PimDelikY | 26, 14 (= PimX, PimY) | Ø2 Pim Deliği Konumları | |
| PedKenarR | 0.8 | Ped Kenar Radyusları R0.8 | |

## Tasarım amacı

- Pim ekseni (PimX, PimY) değişince göbek, ped (sağ kenar ve alt yüz) ve pim deliği izler; kol ve nub yüksekliği plunger'a bağlı olduğu için yerinde kalır. Test (yt2): PimY 14 → 14.5: PedAltY 18.75, PimDelikY 14.5, tek gövde, hatasız; geri alındı (hacim aynı).
- Nub ve durdurucu kolun alt yüzüne ve z aralığına denklemle bağlı.
- **Strok ve plunger boşluğu (S16):** `PlungerBosluk` değişince kol (KolAltY, dolayısıyla Kol Alt Düzlemi, nub ve durdurucu üstü) birlikte kayar, nub ucu plunger üstü + boşlukta kalır; `Strok` değişince yalnız durdurucu yüksekliği değişir (kol oranı 5.5/7.62 ölçülerden: PimX − DurX + DurEn ve PimX − NubX). Sabitler: D2F gövde üstü 12.445, plunger üstü 13.445 (PCB'den; denklemde sayı olarak).
- Test (yt4): Strok 0.9 → 1.0: DurYukseklik 0.978215 (beklenen 0.978215), durdurucu alt yüzü y 13.166785'te bulundu, nub ucu y 13.645'te kaldı, hacim 709.4701 (beklenen 709.4701 = −1.5·4·0.072179), kesin kutu aynı, hatalı unsur yok; 0.9'a geri alındı (hacim 709.9032, DurYukseklik 1.050394).

## Kuraldan sapmalar

- Y7 pim deliği: şartname "kör 9.3", modelde "tümünden" — **lider S15 ile onaylandı**. Göbek boyu 9.3 olduğundan geometri aynı (kaldırılan 29.217 mm³ = π·1²·9.3); delik boydan boya olduğu için skill §4 "boydan boya tümünden" kuralı ve şartname §12 madde 4'te Y7'nin istisna sayılmaması esas alındı.
- Y5 ve Y6 aynı düzlemi (Kol Alt Düzlemi, Üst Düzlem + 14.145) kullanır; şartname bu düzleme ad vermemişti.
- Kol durdurucu yüksekliği artık `Strok` formülüyle denklemde (S16): 1.050394; şartname tablosundaki 1.05 bu değerin yuvarlanmışıdır. Fark +0.000394 mm, hacimde +0.0024 mm³ (709.9008 → 709.9032), kesin kutu aynı (durdurucu kutunun sınırında değil).
- Delik konumu (PimDelikX/Y) göbek taslağına denklemle bağlı (dış taslak noktasına çakışıklık kullanılmadı).
- İSTİSNA 3 / SAPMA 1 bu parçaya uygulanmaz.

## Kanıtsız / doğrulanmamış noktalar

- Dinlenme dayanağı (S12) üst kabuk pencere alt kenarıdır; bu parçada yalnız ped alt yüzü y 18.25'tedir. Temas montajda doğrulanacak.
- Ped konumu (önden 49.2 / 67.0) avuç/pençe tutuş varsayımına bağlı (lider S9); kullanıcıya sorulacak.
- `Strok` 0.9 gerçek D2F ölçülünce kesinleşir (S1).
- SW malzemesi vekil: `PET`, gerçek malzeme PLA. SW kütlesi 1.008 g (PET), PLA ile ≈0.88 g.

## Kontrol değerleri

- Kesin kutu: X −32.39 … −17.13, Y 12.0 … 23.75, Z −5.793 … 8.207 (15.26 × 11.75 × 14).
- Hacim: **709.903 mm³** (yt4 sonrası; önce 709.901). Adım adım: göbek 184.869, ped +492.030, kol +58.626, nub +2.454, durdurucu +6.302 (1.5·4·1.050394), pim −29.217, R0.8 −5.160.
- Gövde adı: `Yan Tuş` (S16; önce `Ped Kenar Radyusları R0.8`). Denklem sayısı 13 (9 + Strok, PlungerBosluk, KolAltY, DurYukseklik).
- Özellikler (dosya): HM Malzeme = PLA, Adet = 2, Boyut = 15,3x11,8x14, Revizyon = 0; konfigürasyon Tanım = "Fare yan tuşu (ileri/geri, 2 adet aynı parça)".

`[Kontrol]::Rapor3($doc, $false, $true)` çıktısı (yt2):

```
KONTROL: sorun bulunmadı
Rebuild hatası olan unsurlar: yok
Varsayılan adlı unsur/taslak (anlamlı ad ver): yok
Tam tanımlı olmayan taslaklar: yok
Adsız ölçüler (D1 gibi): yok
Delik verisi (unsurlar.md, Delik Sihirbazı): yok
Katı gövde sayısı: 1
Hacim: 709,901 mm³   Kütle: 0,001 kg
Kesin dış ölçüler: 15,26 x 11,75 x 14 mm  (min -32,39,12,-5,79; Body2.GetExtremePoint)
Malzeme: solidworks materials|PET|247
Özellikler (konfigürasyon Varsayılan): -   eksik: Boyut, Adet, HM Malzeme   (kural gereği dosya düzeyinde)
Özellikler (dosya): Boyut = 15,3x11,7x14; Adet = 2; HM Malzeme = PLA
Delik Sihirbazı alt taslağı varsayılan adlı (Delik.Name2): yok
Ürün türü: plastik (SW malzemesi 'PET', sınıf Plastikler)  (cam/plastik çağıran tarafından EVET verildi)
Boyut (cam/plastik, dosya): '15,3x11,7x14' = kesin dış kutu 15,26 x 11,75 x 14 mm (en büyük fark 0,05 mm)
```

Boyut sonra yt3 ile `15,3x11,8x14` yapıldı (11.75 yukarı yuvarlandı); `BoyutDenetim`: "BOYUT: sorun bulunmadı", fark 0,05 mm.

### Düzeltme turu (yt4, lider S15/S16)

- DG6 (S13, sırt radyusu R12 → 7.5/7) bu parçayı etkilemez: ped dış kenarı `W_at(z, 21)` (y 21'de kubbe yarı genişliği) ile hesaplanır; `kubbe_geo` ile R_sirt 12 / 7.5 / 7 için W(1.207; 21) = 30.94, W(18.987; 21) = 31.40, ped uçlarında 30.75 / 31.12 — üçünde aynı (sırt radyusu y 21'in üstünde kalıyor). Yalnız üst kabuk, menteşe kulakları ve ana tuşlar etkilenir.
- Kayıt: KAYIT TAMAM (kopya testi 112 421 bayt), dosya 154 316 bayt, katı gövde 1; kaydet-kapat-aç sonrası gövde adı, hacim 709.9032, DurYukseklik 1.050394, 13 denklem aynı.
- İlk deneme (`yt4_ilk_deneme.log`): PowerShell değişken adları büyük/küçük harf duyarsız olduğu için `$G` (taslak adı) `$g` (gövde listesi) ile ezildi, dördüncü denklem `"PimX@System.__ComObject"` diye reddedildi; belge kaydedilmeden kapatıldı (disk dosyası değişmedi), düzeltilip yeniden çalıştırıldı.

`[Kontrol]::Rapor3($doc, $false, $true)` çıktısı (yt4):

```
KONTROL: sorun bulunmadı
Rebuild hatası olan unsurlar: yok
Varsayılan adlı unsur/taslak (anlamlı ad ver): yok
Tam tanımlı olmayan taslaklar: yok
Adsız ölçüler (D1 gibi): yok
Delik verisi (unsurlar.md, Delik Sihirbazı): yok
Katı gövde sayısı: 1
Hacim: 709,903 mm³   Kütle: 0,001 kg
Kesin dış ölçüler: 15,26 x 11,75 x 14 mm  (min -32,39,12,-5,79; Body2.GetExtremePoint)
Malzeme: solidworks materials|PET|247
Özellikler (dosya): Boyut = 15,3x11,8x14; Adet = 2; HM Malzeme = PLA
Delik Sihirbazı alt taslağı varsayılan adlı (Delik.Name2): yok
Ürün türü: plastik-talaşlı: plastik (SW malzemesi 'PET', sınıf Plastikler)  (cam/plastik çağıran tarafından EVET verildi)
Boyut (cam/plastik, dosya): '15,3x11,8x14' = kesin dış kutu 15,26 x 11,75 x 14 mm (en büyük fark 0,05 mm)
```

## Revizyon notu (2026-11-26, düzeltme turu 3)

Betik: `03 Betikler\Düzeltme 3\yt5_dur_pah.ps1` (günlük `yt5.log`; ilk deneme `yt5_ilk_deneme.log`: `$k0` sketch noktası `$K0` kutu dizisini ezdi, belge kaydedilmeden kapatıldı, disk dosyası değişmedi). Sondaj: `p1_sondaj.ps1`, `p2_sondaj.ps1` (salt okunur, montaj kaydedilmeden kapatıldı). Hesap: `hesap.py`. Montaj ölçümü: `m1_olcum.ps1` (`m1.log`, `m1_sonuc.json`). `Revizyon` özelliği 0 kaldı (henüz teslim edilmedi).

### 1. Durdurucu: plunger kenar basılması (görev A2)
- Sorun: durdurucu oturduğunda SW5/SW6 plunger kutusunun en çok basılan kenarında (x −17.78) basılma 0.791 (sınır ≤ 0.75). Pim plunger'a yalnız 7.0 … 8.2 uzak olduğu için kenarlar arası fark 1.2·tan θ ≈ 0.14; 0.6 … 0.75 aralığına ancak sığar.
- Yeni ölçüt: en çok basılan plunger kenarında iniş = `Strok` + `KenarEk` = 0.9 + 0.044 = 0.944 (basılma 0.744). Durdurucu dış alt kenarı kesin rijit dönmeyle D2F gövde üstüne (12.445) oturur.
- Denklemler (yeni global `KenarEk` = 0.044, `DurEgim` = dur açısının tanjantı):
  - `"DurEgim" = ((Strok + KenarEk) − (PimY − 13.445 − PlungerBosluk)·((Strok + KenarEk)/(PimX − 17.78))^2/2) / (PimX − 17.78)` (Lc·tanθ + yn·(secθ − 1) = E denkleminin yaklaşık çözümü, kesinden fark 2.3e-6)
  - `"DurYukseklik@Kol Durdurucu" = KolAltY − PimY − DurEgim·(PimX − DurX + DurEn) + (PimY − 12.445)·sqr(1 + DurEgim^2)`
  - 17.78 = SW5 plunger dış kenarı |x|, 12.445 = D2F gövde üstü, 13.445 = plunger üstü (PCB sabitleri).
- DurYukseklik 1.050394 → **1.080106** (durdurucu altı y 13.0946 → 13.0649). Dur açısı θ = −0.11406 rad (SW: −0.114077).
- Strok testi: 1.0 → DurYukseklik 1.015799 (beklenen 1.015799), nub ucu y 13.645'te kaldı, hacim 708.4356 (beklenen); 0.9'a geri.

### 2. Sol Tuş boşluk pahı (görev A1)
- Sorun: sol tuş ve yan tuş 1 ikisi tam basılıyken pedin üst-ön köşesi (x ≈ −28.5, y 23.75, z −5.793) sol tuşun yan alt kenarına giriyordu (kesişim 0.0001 mm³; yan tuş strokunun %82'sinde temas). Yalnız sol tuş basılıyken boşluk 0.164.
- Seçenek değerlendirmesi: (a) Sol Tuş iç alt kenarından kesim: tuş görünür, Sağ Tuş'un aynası ve kabuk penceresiyle 0.35 boşluklu kenar çizgisinde; kesim tuş kenarını ve simetriyi bozar. (b) Yan Tuş ped üst-ön köşesinde kesim: kabuğun içinde kalır (x −29.5 kabuk dış yüzünün 1.255 içinde; dış yüz x −30.75), ped dış yüzü (x −32.39, R0.8 kenarlar) ve ped yeri, dinlenme dayanağı (ped alt yüzü), nub ve durdurucu değişmez. **(b) seçildi** (işlevi etkilemiyor, görünmüyor).
- Boyut seçimi sondajla (`p2.log`, sol tuş tam strokta yan tuş çerçevesine taşınıp aday pah yüzeyinden uzaklık): 0.8×0.5 → 0.300, 1.0×0.6 → 0.384, **1.2×0.6 → 0.468**, 1.5×0.8 → 0.596. Baskı toleransı için 1.2 (z) × 0.6 (y) alındı.
- Yeni unsurlar (Ped Kenar Radyusları R0.8'den önce, rollback ile; radyus yine sonda):
  - `Pah Kesim Düzlemi`: Sağ Düzlem − 29.5 (`PahKesimX`), gizli.
  - `Sol Tuş Boşluk Pahı Taslağı`: üçgen; köşe `PahKoseY` 23.75 (= PedAltY + PedBoy, denklem), `PahKoseZ` 5.793 (= PedBasZ, denklem), `PahZ` 1.2, `PahY` 0.6; tam tanımlı.
  - `Sol Tuş Boşluk Pahı`: Kes-Ekstrüzyon, +X yönünde tümünden (x −29.5 → ped iç yüzü −26); kaldırılan 1.26 mm³ (= 0.36 × 3.5, birebir).
- Montajda ölçüm (Transform2 ile tam strok, Measure; montaj KAYDEDİLMEDİ):

| Durum | Sol Tuş ↔ Yan Tuş 1 | Sol Tuş ↔ Yan Tuş 2 |
|---|---|---|
| tasarım konumu | 1.217 (önce 0.742) | 6.443 |
| yalnız yan tuşlar basılı | 1.003 (önce 0.518) | 6.101 |
| yalnız sol tuş basılı | 0.666 (önce 0.164) | 6.489 |
| ikisi tam basılı | **0.457** (önce kesişim) | 6.146 |

  İkisi basılıyken geçici gövde kesişimi yok; montaj girişiminde Sol Tuş ↔ Yan Tuş çifti yok (kalan 6 girişim PCB plunger/gövde temasları, bilerek). Yan Tuş 1 ↔ Üst Kabuk (basılı) 0.342.

### 3. Plunger köşelerinde basılma (SW, `m1.log`)
- Temas çizgisi izdüşümü (nub alt yüzü dönmüş, dönme Z çevresinde olduğundan z'den bağımsız): x −17.78 köşeleri **0.7441**, x −18.98 köşeleri **0.6066** (SW5 ve SW6 aynı); plunger ↔ yan tuş kesişim kutusu y alt 12.701 → 0.744. Hesap (`olcu_uret.py`/`denetle.py`): 0.744 / 0.607.
- Not: nub Ø2.5 plunger'ın z uçlarını (3.757 / 6.657) örtmez; plunger rijit olduğundan fiziksel basılma en çok basılan noktanınkidir (0.744).

### Kontrol değerleri (bu tur)
- Hacim 709.9032 → 710.0815 (durdurucu +0.1783 = 1.5·4·0.029712) → **708.8215** (pah −1.26). Kesin kutu değişmedi: X −32.39 … −17.13, Y 12.0 … 23.75, Z −5.793 … 8.207; `Boyut` 15,3x11,8x14 aynı.
- Denklem sayısı 13 → 17 (+KenarEk, DurEgim, PahKoseY, PahKoseZ; DurYukseklik yeniden yazıldı).
- Rapor3: "KONTROL: sorun bulunmadı"; katı gövde 1 (`Yan Tuş`); bütün unsurlar hata kodu 0. Kayıt: KAYIT TAMAM (kopya testi 120 170 bayt), dosya 124 765 bayt; kaydet-kapat-aç sonrası hacim 708.8215, DurYukseklik 1.080106, 17 denklem.

### Kuraldan sapmalar (bu tur)
- Pah, adı "pah" olsa da Pah unsuru değil üçgen Kes-Ekstrüzyon: pah unsuru bütün ped üst-ön kenarına (dış yüz köşesi ve R0.8 dahil) uygulanırdı; dış yüz değişmesin diye kesim x −29.5'ten başlar. Sıra: gövde → delik → kesim → radyus (standart §2'ye uygun).
