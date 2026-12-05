# 261125-013 Üst Kabuk: parça notu (Grup A: Dış Gövde + Üst Kabuk, 2026-11-26)

**Durum: TAMAM.** Dosya: `C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\261125-013 Üst Kabuk.SLDPRT` (Adet 1).
Kaynak: şartname §1–§2 (sürüm 3.1), `olculer.json` (`kubbe`, `ust_kabuk`), lider yanıtları S1–S16 (özellikle S10, S13, S14, S16).

## 1. DG6 kararı (lider S13/S14)

| Deneme (deneme parçası, kaydedilmedi) | Sonuç |
|---|---|
| R12 / R10 / R8, iki sırada (önceki tur) | kurulmadı |
| **R7.5, teğet yayılım kapalı** (`FeatureFillet3` seçenek 194) | hata 0; kaldırılan 399.07 mm³; dolu 190 174.75; kabuk Et 2.0 **27 882.14**, Et 1.6 **22 506.79** mm³; kutu x ±32, y 2.4…39, z −48…74 (değişmedi); dolu 48 yüz, kabuk sonrası 95 yüz, tek gövde |
| R7, teğet yayılım kapalı | hata 0; dolu 190 230.34; kabuk 27 896.96; aynı topoloji (48 / 95 yüz) |

- Seçenek 194 ile 195 aynı sonucu verdi (kaldırılan hacim kardeş projenin 195'li değeriyle birebir 399.073): uçtaki şerit teğet yayılımdan değil.
- **Ön uç şeridi (bilinen, kabul):** R7.5'in ön ucunda (kenarın duvara ulaştığı z −2.1) radyus yüzü duvar–siluet kenarı boyunca **z −32.6 … −13.4** (x ±20.1…29.4, y 18.7…24.3) dar bir şerit verir, her yanda ≈ 52 mm² (üçgenleme kutusuyla doğrulandı, `dg6_yuz_tani.ps1`). R7'de de aynı yüz düzeni var (GetBox z −32.6…8.3). R7.5'te R7'ye göre ek yüz, hata, kutu ya da hacim sapması yok → **SirtR 7.5 seçildi.** Görsel (zebra) denetim önerilir.
- DG6 seçimi: 10 kenar / 2 zincir (S14). DG6 sonrası sırt radyusu 10 yüz, DG7 sonrası 12.

## 2. Unsur ağacı (82 unsur, hepsi hata 0)

| # | Unsur / taslak | Ne yapar |
|---|---|---|
| DG1–DG8 (klasör "Dış Gövde") | Ayrım Düzlemi, Gövde Kütüğü Taslağı → Gövde Kütüğü, Yan Siluet Taslağı → Yan Siluet Kesimi, Kesit Taslağı → Kesit Kesimi, **Sırt Radyusu R7.5**, Üst Kenar Radyusları R6, Kabuk | `Dis-Govde -Et 2.0` (şartname §1) |
| U1 | Sağ Tuş Penceresi Taslağı → Sağ Tuş Penceresi | Üst Düzlem; ön yay R77 ön kontur yayıyla eş merkezli, köşe yayı kontur köşe yayıyla eş merkezli ve ön yaya teğet (R10 türer), yan doğru kontur yan doğrusuna paralel ve köşe yayına teğet; iç kenar x 7.6, arka z 20.35; iki yön tümünden **[SAPMA 1]** |
| U1b | Tuş Penceresi Aynası | U1 → sol (Sağ Düzlem) **[SAPMA 1, ONAY 21]** |
| U2 | Tekerlek Yarığı Taslağı → Tekerlek Yarığı | x ±4.1, z −28.9 … −9.7, iki yön tümünden **[SAPMA 1]** |
| U3 | Kule Düzlemi | Üst Düzlem + 7.445 (= `KartUstY`) |
| U4 | Arka Insert Kuleleri Taslağı → Arka Insert Kuleleri | 2 tek kontur (Ø6 uzun yay + ağ x → ±30.81, z eni 4), merkezler Sağ Düzlem'e göre simetrik (yapı çizgileri); kör 5.3 yukarı |
| U4b | Ön Insert Kuleleri – Alt Bölüm (+ taslak) | aynı kurgu, ağ → ±29.30, z −28.829; kör 5.3 |
| U4c | Ön Insert Kuleleri – Üst Bölüm (+ taslak) | alt bölümün üst yüzünde (y 12.745) 2 × Ø6, alt bölüm yaylarıyla eş yarıçaplı (sgCORADIAL); kör 4.155 (→ y 16.9) |
| U5 | Askı Düzlemi, Askı Taslağı → Askı | Sağ + 4.6; z −21.193 … −14.193, y 10.6 … 40; kör 2.0 (+X) |
| U6 | DPI Tüp Düzlemi, DPI Kılavuz Tüpü Taslağı → DPI Kılavuz Tüpü | Üst + 14.645; Ø6.4 (0.67; −2.413); kör 25.355 (→ y 40) |
| U7 | Yan Pim Düzlemi; Yan Pim Kulağı Ön / Orta / Arka (+ taslaklar) | Sağ − 24; z −4.593…−2.193 / 7.907…15.587 / 25.687…28.087, y 11.5…16.5; kör −X 5.99 / 6.31 / 6.78 |
| U8 | Menteşe Kulağı 1 / 2 Düzlemi; Menteşe Kulağı 1 / 2 (+ taslaklar) | Sağ + 9.0 / 19.5; L profil: ön parça z 16 … 20.55, y 31.0 … 34.8; arka parça z 20.55 … 24, üst 37.75 / 37.1; kör 2.0 (+X) **[SAPMA 1]** |
| U9 | Arka Insert Delikleri Ø3.2x3.5 (DS) | kule alt yüzleri, Ø3.2 kör **3.5** (düzeltme turu 3; önce 4.0), uç 118° |
| U9b | Ön Insert Delikleri Ø3.2x4 (DS) | ön kule üst yüzleri (y 16.9), Ø3.2 kör 4.0 aşağı |
| U9c | Ön Vida Geçiş Delikleri Ø2.4 (DS) | ön kule alt yüzleri, Ø2.4 kör 5.455 (→ y 12.9) |
| U10 | Menteşe Pim Delikleri Ø1.8 (DS) | kulak 1 x 9 yüzü, eksen (y 33.0, z 18), kör **11.6** (düzeltme turu 3; önce 12.0) |
| U11 | Yan Pim Delikleri Ø1.8 (DS) | ön kulak z −4.593 yüzü, eksen (x −26, y 14), kör 32.68 |
| U12 | Kule Çentikleri Taslağı → Kule Çentikleri | Kule Düzlemi; 4 kontur (SW1, SW2, USB/Dupont, SW6), yaylar kule yaylarıyla eş yarıçaplı; kör 5.3 yukarı |
| U13 | DPI Kılavuz Deliği Taslağı → DPI Kılavuz Deliği Ø4.0 | Üst Düzlem, tüple eş merkezli Ø4.0, iki yön tümünden (kayar yuva → kesim) |
| U14 | Siluet Tekrar Kesimi Taslağı → Siluet Tekrar Kesimi | Sağ Düzlem, DG4 geometrisi; 13 ölçü denklemle DG4'e bağlı; askı ve tüpü dış yüzeyde kırptı (kutu y üstü 40 → 39) |
| U15 | Askı Oluğu Taslağı → Askı Oluğu | Askı Düzlemi; alttan açık U (R1.7 merkez z −17.693 / y 14.295, genişlik teğetlikten 3.4, alt y 10.0); kör 2.0 (+X) |
| U16 | Yan Tuş Penceresi Düzlemi; Yan Tuş Pencereleri (+ taslak) | Sağ − 20; z −6.143…8.557 ve 11.637…26.337, y 18.25…24.855 (ikinci dikdörtgen eş boy + doğrusal); tek yön tümünden −X |
| U17 | Kablo Düzlemi; Kablo Çıkışı (+ taslak) | Ön + 60; yarım daire R2.25 (merkez y 4.65) + dikdörtgen y 2.4…4.65 (tek U kontur); tek yön tümünden +Z |
| U18 | Menteşe Aynası | Menteşe Kulağı 1, 2 ve Menteşe Pim Delikleri → sol |
| U19 | Alt Kenar Pahları 0.4 | ağız yüzünün (y 2.4) 16 kenarı |
| – | Askı Oluğu Giriş Pahı 0.5 | oluk yan yüzleri ↔ askı alt yüzü (2 kenar); U15'in giriş pahı, pah sonda |

## 3. Ölçüler (başlıcalar)

| Ad | Değer | Yer | Neyi sürer |
|---|---|---|---|
| PenOnR | 77 (= OnR − PenOfset, denklem) | Sağ Tuş Penceresi Taslağı | pencere ön yayı; köşe yayı teğetlikten R10 |
| PenIcX / PenArkaZ | 7.6 / 20.35 | aynı | iç kenar, arka kenar |
| YarikX / YarikOnZ / YarikArkaZ | 4.1 (= 7/2 + TekerYarikBosluk) / 28.9 / 9.7 | Tekerlek Yarığı Taslağı | yarık |
| KuleY | 7.445 (= KartUstY) | Kule Düzlemi | kule alt yüzü (kartı sıkar) |
| KuleR, KuleAraX, KuleArkaZ / KuleOnZ, AgEn, AgBoy | 3, 45.72, 28.829, 4, 7.95 / 6.44 | kule taslakları | kule ve ağ |
| KuleBoy / KuleAltBoy / KuleUstBoy | 5.3 / 5.3 / 4.155 | kule unsurları | kule yükseklikleri |
| DelikAraX, DelikZ | = KuleAraX, KuleArkaZ / KuleOnZ (denklem) | delik konum taslakları | delikler kulelerle kayar |
| AskiX, AskiEn, AskiAltY, AskiUstY, AskiArkaZ, AskiKalinlik | 4.6, 7, 10.6, 40, 14.193, 2 | Askı | askı |
| TupAltY, TupCap, DpiX, DpiZ, TupBoy, KilavuzCap | 14.645, 6.4, 0.67, 2.413, 25.355, 4.0 | DPI tüpü / delik | DPI kılavuzu |
| YanPimX, KulakBoy, KulakH, KulakAltY, KulakOnZ, KulakDerinlik | 24; 2.4/7.68/2.4; 5; 11.5; …; 5.99/6.31/6.78 | yan pim kulakları | |
| KulakX, KulakOnZ, KulakArkaZ, KulakKirikZ, KulakAltY, KulakOnUstY, KulakUstY, KulakKalinlik | 9 / 19.5; 16; 24; 20.55; 31.0; 34.8; 37.75 / 37.1; 2 | menteşe kulakları | sürüm 3.1 değerleri |
| PimY, PimZ / YanPimX, YanPimY | 33, 18 / 26, 14 | delik konumları | menteşe ve yan pim eksenleri |
| Centik…X / …Z, CentikBoy | 22.15, 26.793; 20.46, 27.663, 30.503; 23.11, 26.087; 5.3 | Kule Çentikleri Taslağı | |
| OnYZ … KapanisY (13 ölçü) | = Yan Siluet Taslağı (denklem) | Siluet Tekrar Kesimi Taslağı | kırpma siluetle birlikte değişir |
| OlukR, OlukZ, OlukY, OlukAltY, OlukDerinlik | 1.7, 17.693, 14.295, 10.0, 2 | Askı Oluğu | |
| YanPenX, YanPenBoy, YanPenOnZ1/2, YanPenAltY, YanPenUstY | 20, 14.7, 6.143 / 11.637, 18.25, 24.855 | Yan Tuş Pencereleri | |
| KabloZ, KabloR, KabloY, KabloAltY | 60, 2.25, 4.65 (= KabloY), 2.4 (= AyrimY) | Kablo Çıkışı | |
| AltPah/AltPahAci, OlukPah/OlukPahAci | 0.4/45°, 0.5/45° | pahlar | |

Denklemler: Dis-Govde'nin 22'si (18 global + 4 bağ) + Üst Kabuk'un 24'ü = 46 (uk6, kapat-aç sonrası).

## 4. Tasarım amacı ve test (uk6)

- `OnR` 80 → 82: PenOnR 79 oldu, tek gövde, hatasız; geri alındı (hacim aynı). ✓
- `TepeY` 39 → 40 / 39.5 / 38: **U14 her değerde izledi** (TepeY denklemi, kutu y üstü 40 / 39.5 / 38). **Ama Sırt Radyusu R7.5 (hata 12) ve Üst Kenar Radyusları R6 (hata 13; 38'de yalnız R7.5 hata 13) kurulamadı.** Geri alınınca hatasız. Şartname "hata yok" bekliyordu → **açık sorun** (§7).
- Kuleler `KartUstY`'ye, kablo yuvası `KabloY`/`AyrimY`'ye, yarık `TekerYarikBosluk`'a, delikler kule ölçülerine bağlı.

## 5. Kuraldan sapmalar

- **İSTİSNA 3** (lider S10): radyuslar (DG6, DG7) kabuktan önce.
- **SAPMA 1** (lider S10): tuş pencereleri, ayna ve tekerlek yarığı ek gövdelerden önce; menteşe kulakları pencereden sonra.
- U10, U11 (pim delikleri) ve U15 (askı oluğu) kör: şartname §12 madde 4 gerekçesi (eksen hattı uzatılırsa kabuk derisini deler).
- **Askı oluğu giriş pahı** şartnamede U15'in içinde; ayrı pah unsuru olarak ağacın sonuna kondu (skill §2: pah sonda).
- DG6 seçim ölçütü "2 kenar" yerine 10 kenar / 2 zincir (S14); DG6 sonrası sırt yüzü sayısı 10 denetlenir; ön uç şeridi (z ≥ −32.7) kabul edilen sınır.
- Kule yayı ölçüsü yarıçap (`KuleR` 3); şartname dili Ø6 / `KuleCap`. Yay olduğu için yarıçap.
- Delik adlarında `×` yerine Latin `x` (`Ø3.2x4`): Kontrol'ün varsayılan ad sezgisi yalnız `x`'i ölçü eki sayıyor; alt taslaklar da yeniden adlandırıldı, denklemler adı kendiliğinden izledi.
- U12: USB1 ve DUPONT_FIS çentikleri aynı kutu (toplam pay 0.15) → tek kontur.
- Menteşe ve yan pim ölçüleri için global değişken yok (şartname §0.2'de yok); kubbe değişirse `olcu_uret.py` yeniden koşturulur, değerler elle güncellenir.

## 6. Kontrol değerleri

Hacim adımları (SW / beklenen `uk_beklenen.json`, analitik model): U0 27 882.139 · U1 −2 720.41 (−2 720.87) · U1b −2 720.30 · U2 −324.77 (−320.17) · U4 +471.24 (+471.01) · U4b +407.22 (+407.09) · U4c +234.96 (+234.96) · U5 +382.65 (+382.62) · U6 +743.94 (+747.74) · U7 +57.86 / +200.37 / +57.94 (+57.85 / +200.55 / +58.03, arka kulak kule ağıyla örtüşmesi düşülerek) · U8 +74.63 / +68.95 (+73.62 / +68.10) · U9 −69.49 · U9b −69.49 · U9c −45.01 · U10 −9.365 · U11 −31.76 (delikler elle hesapla birebir) · U12 −17.08 (−17.06) · U13 −318.62 (−318.62) · U14 −455.20 (−455.89; kardeş proje −455.2) · U15 −34.21 (−34.21) · U16 −390.43 (−393.70) · U17 −36.19 (−36.24) · U18 +134.21 (sağ taraf eşi) · U19 −50.59 (≈ 0.08 mm² × kenar boyu) · oluk pahı −0.50.

- **Son hacim 23 422.661 mm³** (düzeltme turu 3 sonrası **23 432.739 mm³**, aşağıdaki revizyon notu); kesin kutu **x −32 … 32, y 2.4 … 39, z −48 … 74 (64 × 36.6 × 122)**; tek gövde ("Üst Kabuk", S16); 250 yüz.
- Kütle 33.26 g (SW vekil PET); PLA (≈1.24 g/cm³) ile ≈ 29.0 g.
- Özellikler (dosya): HM Malzeme = PLA, Adet = 1, Boyut = 64x36,6x122, Revizyon = 0; konfigürasyon Tanım = "Fare üst kabuğu (kubbe, tuş pencereleri, insert kuleleri, menteşe ve pim kulakları), 3B baskı". SW malzemesi `solidworks materials|PET|247`.
- Ofset düzlemleri gizli (9).

`[Kontrol]::Rapor3($doc, $false, $true)` (uk7, son):

```
KONTROL: sorun bulunmadı
Rebuild hatası olan unsurlar: yok
Varsayılan adlı unsur/taslak (anlamlı ad ver): yok
Tam tanımlı olmayan taslaklar: yok
Adsız ölçüler (D1 gibi): yok
Delik verisi (unsurlar.md, Delik Sihirbazı): yok
Katı gövde sayısı: 1
Hacim: 23422,661 mm³   Kütle: 0,033 kg
Kesin dış ölçüler: 64 x 36,6 x 122 mm  (min -32,2,4,-48; Body2.GetExtremePoint)
Malzeme: solidworks materials|PET|247
Özellikler (dosya): Boyut = 64x36,6x122; Adet = 1; HM Malzeme = PLA
Delik Sihirbazı alt taslağı varsayılan adlı (Delik.Name2): yok
Boyut (cam/plastik, dosya): '64x36,6x122' = kesin dış kutu 64 x 36,6 x 122 mm (en büyük fark 0 mm)
```

(İlk Rapor3 turu, uk6: 2 sorun = `Ø3.2×4` adlı iki delik "varsayılan ad" sayıldı; uk7'de `x` ile düzeltildi.)

## 7. Açık sorunlar / kanıtsızlar

- **TepeY tasarım amacı testi:** TepeY 38 / 39.5 / 40'ta DG6 R7.5 ve DG7 R6 kurulamıyor (hata 12/13); nominal (39) hatasız. Neden ayrıştırılmadı (olası: sırt kenarının uçları duvara 0.03 / 0.39 payla ulaşıyor; siluet değişince kenar bölünmesi ve uç koşulu değişiyor). Siluet ölçüleri değiştirilecekse Dış Gövde yeniden kurulmalı ve DG6 yeniden denenmeli.
- Ön uç radyus şeridi (z −32.6 … −13.4): görsel/zebra denetimi yapılmadı.
- Kubbe analitik modeli radyus bölgelerinde SW'den ~0.2 sapar; kritik boşluklar (menteşe, tuş altı) montajda `GetInterferences` ile doğrulanmalı.
- Dupont/USB çentiğindeki insert eti 0.60 (lider sapması S2); lens penceresi, D2F, EC10E ölçüleri şartname §12 madde 9'daki gibi doğrulanmadı.

## 8. Tuşlar için (ayrı ajan): `Dis-Govde -Et 1.6`

```powershell
# kilit alınmış, $script:doc şablondan yeni ve boş parça
$r = Dis-Govde -Et 1.6 -Onek '' -EtDegisken 'TusEt'     # varsayılan SirtR 7.5, teğet yayılım kapalı (194), UstKenarR 6
```
- Beklenen (deneme parçası, `dg75_Et16.log`): kabuk **22 506.8 mm³**, dolu 190 174.75, kutu x ±32, y 2.4 … 39, z −48 … 74; DG6 10 kenar / 2 zincir, DG7 16 kenar; 9 unsur hata 0; `"KabukEt@Kabuk" = "TusEt"` (1.6).
- Süre ≈ 45 sn (kilit içinde ≤ 5 dk kuralına sığar; ardından T1… unsurları ayrı betiklere bölün).
- Fonksiyon DG6 sonrası sırt yüzlerini denetler (10 yüz, z ≥ −32.7); bozulursa istisna fırlatır, belgeyi kaydetmeyin.
- Menteşe ekseni sürüm 3.1'de **y 33.0**; tuş kulakları y 31.0 … 37.3 / 37.3 (şartname §4 T3/T4 güncellendi).
- `Dis-Govde` siluet ölçüleri değiştirilerek denenmemeli (bkz. §7 TepeY).

## 9. Betikler (bu klasör)

- `dg_deneme.ps1` (`-SirtR`, `-TegetAcik`, `-Et`, `-EtDegisken`): Dış Gövde deneme parçası; günlükler `dg75_Et2.log`, `dg75_Et16.log`.
- `dg6_yuz_tani.ps1`: DG6 / DG7 yüzlerinin GetBox ↔ üçgenleme kutusu ve komşuları (`dg6_yuz_tani.log`, `dg6_yuz_tani_sirt.log`).
- `uk_beklenen.py` → `uk_beklenen.json`: unsur başına beklenen hacim (analitik kubbe + olculer.json).
- `uk_yardim.ps1` (Alt Kabuk `yardim.ps1`'i yükler; `UK-Ac` tam yol eşlemesi, `Taslak-Segmentleri`, `Yay-Adi`, `Adim`, `Kenar-Sec`, `Cakistir`, `UK-Hata-Kapat`).
- `uk1_govde.ps1` (U0–U2 + kod 261125-013 + kayıt), `uk2_ek_govde.ps1` (U3–U8), `uk3_delikler.ps1` (U9–U11), `uk4_kesimler.ps1` (U12–U17; `UK_TANI=1` kopya kayıt tanısı), `uk5_ayna_pah.ps1` (U18, U19, oluk pahı), `uk6_teslim.ps1` (denklemler, gövde adı, test, özellikler, düzlem gizleme, Rapor3, ekran görüntüsü), `uk7_ad.ps1` (delik adları, son Rapor3). Günlükler `uk1.log` … `uk7.log`.
- `uk_kapat.ps1`, `uk_durum.ps1`, `uk_kayit_tani.ps1`: belge kapatma / durum dökümü / kayıt tanısı.
- `surum3_yedek\`: sürüm 3 olculer.json, denetim çıktısı, şartname ve tasarım betikleri (değişiklik öncesi).
- Not: uk4'ün son geçişinde dosyayı `UK_TANI` tanı koşusundaki `Save3` yazdı (o koşuda bütün unsur denetimleri geçmişti; durum `uk_durum.ps1` ile doğrulandı: 79 unsur, hacim 23 339.542, hatasız).

Önceki tur (DURDU) kayıtları: R12/R10/R8 kurulmadı; ayrıntı lider yanıtları S13 öncesi `dg6_tani.ps1`, `hata_birlestir.ps1`.

## Revizyon notu (2026-11-26, düzeltme turu 3)

Görev B (lider). Betik `uk8_duzeltme3.ps1` (`-KuruCalisma` yalnız ölçer), günlük `uk8.log` (kuru: `uk8_kuru.log`); kalıcılık `uk8_dogrula.ps1` → `uk8_dogrula.log` (diskten açıldı, değerler aynı). Şartname sürüm 3.2. **Revizyon özelliği 0 kaldı** (henüz teslim edilmedi).

| # | Değişiklik | Önce | Sonra (SW ölçümü) |
|---|---|---|---|
| 1 | U10 Menteşe Pim Delikleri Ø1.8 `HoleDepth` (U18 aynası izledi) | kör 12.0: omuz x 21.0, 118° uç x 21.541 → kulak 2 dış yüzü (x 21.5) delinmiş, ≈ Ø0.14 açıklık (eksenden 0.02 kaymış ışın: vuruş yok) | **kör 11.6**: omuz x 20.6, uç x 21.141, **uç eti 0.359** (ışın r 0.02: x 21.129 → 21.5 = 0.371; −X tarafı aynı) |
| 2 | U9 Arka Insert Delikleri `HoleDepth` + ad (`Ø3.2x4` → `Ø3.2x3.5`, Konumları / Profili alt taslakları da; denklemler adı izledi) | kör 4.0: omuz y 11.445, uç y 12.406, kule tepesi (12.745) eti **0.339** (ışın r 0.02: 12.745 / 12.394) | **kör 3.5**: omuz y 10.945, uç y 11.906, **et 0.839** (ışın: 12.745 / 11.894 → 0.851 r 0.02'de; iki kulede aynı) |
| 3 | Ön kule üst bölümü – SW1/SW2 çentiği | – | **değişiklik yok** (aşağıda) |

- **Pim:** şartname pim boyu 12.0 → **11.5** (x 9 → 20.5): omuza 0.1, kulak 2'de tutunma 1.5 → **1.0**, kulak 1'de 2.0 (sıkı Ø1.7 matkap). Uç eti ≥ 0.3 iken kulak 2 tutunması en çok 1.16 olabilir (omuz ≤ 20.659); `denetle.py` eşiği 1.2 → 1.0 (lider onayına). Sağ/Sol Tuş delikleri Ø2.0 x 11.3 → 19.2 (uç x 19.80 havada, kabuk kulağı 2'ye 0.3): pim (→ 20.5) iki tuş kulağını da geçer, tutarlı. Takma yolu boşluğu 18 − 11.5 = 6.5.
- **Arka insert:** önerilen 3.6 et **0.739** verirdi (< 0.8). Kule yükseltme seçilmedi: `KuleBoy` (5.3) ile `CentikBoy` (5.3) ayrı ölçüler; yalnız kule yükselirse arka kulelerdeki USB/SW6 çentiklerinin üstünde ince bir sarkık kalırdı, `CentikBoy` de yükselirse ön kulelerin üst bölümüne 0.1 girerdi. 3.5 = M2×3 insert boyu + 0.5; M2×10 vida ucu (y 10.4) omuza 0.545; sol-arka kuledeki USB çentiğine radyal et 0.60 değişmedi (S2).
- **Ön kuleler (aynı ölçüt):** delik geçişli (U9b Ø3.2 × 4 üstten → omuz y 12.9, U9c Ø2.4 alttan): Ø3.2 konisi Ø2.4 geçişe açılır, delinecek tavan yok; eksenden 0.02 kaymış düşey ışın gövdeye hiç değmiyor. Ölçüt uygulanmaz.
- **Çentik üstü çıkıntı (madde 3):** yüz aşağı bakan düzlem, her kulede **0.8044 mm²**, y 12.745, x 20.657 … 22.15, z −26.793 … −25.914 (en çok 0.88 çıkıntı). D2F gövde üstü y 12.445 → düşey boşluk 0.30. Baskı yönünde (ağız tablada) 0.88'lik çıkıntı köprü/sarkma açısından küçük. Çentik kule boyunca sürdürülürse çentik köşesi (±22.15, −26.793) eksene 2.156 → insert Ø3.2 eti 1.20 → **0.556** (kural 0.8, S2 eşiğinin de sınırında) → **sürdürülmedi**. Baskıda sarkma olursa çıkıntı elle temizlenir; montajda kart takılınca D2F üstüne değmediği bakılmalı.
- **Kontrol (uk8):** hacim 23 422.661 → U10 +2.0354 (beklenen 2 × (π·0.9²·0.4 − dışarı taşan koni ucu 0.0002) = 2.0354) → U9 +8.0425 (2 × π·1.6²·0.5) → **23 432.739 mm³**; kesin kutu x −32 … 32, y 2.4 … 39, z −48 … 74 (değişmedi → `Boyut` 64x36,6x122 aynı); her adımda ve sonda GetErrorCode2 hatalı/uyarılı unsur yok; tek gövde.
- `[Kontrol]::Rapor3($doc, $false, $true)`: **KONTROL: sorun bulunmadı** (hacim 23432,739; kesin 64 x 36,6 x 122; Boyut farkı 0). KAYIT TAMAM (SaveAs3 0, dosya saati değişti). Belge önceden açık değildi, kaydedilip kapatıldı.
- Delik tanımları (son): Arka Ø3.2x3.5 tip 22 Ø3.2 kör 3.5 118°; Ön Ø3.2x4 kör 4; Ön Vida Geçiş Ø2.4 kör 5.455; Menteşe Ø1.8 kör 11.6; Yan Pim Ø1.8 kör 32.68 (FastenerSize'lar ISO matkap tablosunda).
- `olcu_uret.py` (`INS_H_ARKA` 3.5, menteşe `pim_x` [9, 20.5], `kabuk_delik_derinlik` 11.6, satın alma notları) ve `denetle.py` (uç konisi ölçütü, pim ucu–omuz, arka kule uç konisi eti ve insert boyu satırları) güncellendi, ikisi yeniden çalıştırıldı: **266 / 266 GEÇTİ / 0 KALDI**. Yedekler scratchpad `yedek_tur3\`.
- **Açık:** montaj (`261125-016`) yeniden kurulmadı/kaydedilmedi ve STL/STEP (`STL\*.stl`, `.step`) yenilenmedi: Üst Kabuk STL'i eski delik derinliklerini taşıyor; baskıdan önce yeniden dışa aktarılmalı.
