# 261125-016 Oyuncu Faresi Montajı: montaj notu (2026-11-26)

**Durum: TAMAM (düzeltme turu 3 sonrası güncellendi, 2026-11-26 04:50).** Dosya: `C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\261125-016 Oyuncu Faresi Montajı.SLDASM` (547 972 bayt, son kayıt m11 04:50:27; STEP 04:54:10, sıra SLDASM ≤ STEP). İlk kurulum m1–m7; güncelleme, uç konumlar ve yeniden dışa aktarma m8–m13 (aşağıda "Revizyon notu").
Kaynak: şartname §9, §9a, §10, §11 (sürüm 3.1), lider kararları S1–S16, `kararlar.md` (hareketli montaj), görev metni (Alt Kabuk sabit).
Montaj türü: **hareketli** (kullanıcı kararı `kararlar.md`; skill ONAY 24): kabuklar ve PCB tam tanımlı, tuşlar / yan tuşlar / tekerlek / DPI serbestlikleri bilerek açık.

Betikler (sırasıyla, hepsi kilitli, UTF-8 BOM): `m1_kur.ps1` (parçaları tam yolla aç, kod 016, şablondan montaj, AddComponents3, Alt Kabuk sabit), `m2_mate.ps1` (18 mate), `m3_serbestlik.ps1` (20 serbestlik denemesi), `m4_girisim.ps1` (girişim A/B/C + montaj kesin kutusu), `m5_disa.ps1` (özellikler, Rapor3, kayıt, STEP, 7 STL), `m6_ekran_kapat.ps1` (ekran görüntüsü, açılan belgeleri kapat), `m7_yeniden_ac.ps1` (diskten açıp denetim). Ortak: `mortak.ps1` (belgeyi TAM YOLLA bulma, bileşen sözlüğü), C# yardımcı `FareMontaj30.cs` (AddComponents3, eksen+nokta ile silindir yüz seçimi, mate listesi, bileşen kesin kutusu, girişim). Günlükler `m1.log` … `m7.log`, STL'lerin SW kutuları `stl_sw_kutu.txt`.

Güncelleme betikleri (düzeltme turu 3 sonrası; hepsi kilitli, UTF-8 BOM): `m8_guncelle.ps1` (tam yolla aç, ForceRebuild3, mate/WhatsWrong, Boyut, Rapor3, tasarım girişimi, kayıt), `m9_dur_kose.ps1` (dur konumları + plunger köşe basılmaları; geçici gövdeler, montaja dokunmaz; sonuç `m9_dur.json`), `m10_uc_konum.ps1` (uç konumlar (a)(b)(c): Transform2 → girişim + kesişim + Measure → geri al; sonuç `m10_sonuc.json`), `m11_disa.ps1` (6 STL, parça Boyut denetimi, montaj kaydı, sonra STEP), `step_ascii.py` (STEP ISO 10303-21 ASCII son işlemi + kendi ayrıştırıcıyla doğrulama; python -I), `m12_step_sw_dogrula.ps1` (bu işin açtıklarını kapat, STEP'i SW'de içe aktar, ölç), `m13_ice_aktarilan_kapat.ps1` (içe aktarılan belgeleri kaydetmeden kapat). Yardımcılar: `FareKose30.cs` (+Y ışını ile alt yüz yüksekliği), `..\Denetim Montaj\dortak.ps1` + `MontajDenetci30.cs` (geçici gövde, dur arama, kesişim, Measure). Günlükler `m8.log` … `m13.log`, `m9_sutun_dene.log`, `step_ascii_cevir.log`, `step_ascii_dogrula.log`, `stl_sw_kutu_m11.txt`, `stl_kutu_m11.txt`, `stl_karsilastirma_m11.txt`.

## 1. Bileşenler

Hepsi aynı küresel çerçevede çizildi; `asm.AddComponents3` ile birim dönüşümle eklendi (orijin çakışık). Ağaç sırası = ekleme sırası.

| # | Bileşen | Dosya | Dönüşüm | Durum | Not |
|---|---|---|---|---|---|
| 1 | 261125-008 Alt Kabuk-1 | 261125-008 Alt Kabuk.SLDPRT | birim | **sabit (f)**, 3 | ilk bileşen |
| 2 | 261125-009 PCB Referans-1 | 261125-009 PCB Referans.SLDPRT | birim | 3 tam | 19 gövdeli referans, basılmaz |
| 3 | 261125-013 Üst Kabuk-1 | 261125-013 Üst Kabuk.SLDPRT | birim | 3 tam | |
| 4 | 261125-014 Sağ Tuş-1 | 261125-014 Sağ Tuş.SLDPRT | birim | 2 (1 dönme) | |
| 5 | 261125-015 Sol Tuş-1 | 261125-015 Sol Tuş.SLDPRT | birim | 2 (1 dönme) | |
| 6 | 261125-010 Tekerlek-1 | 261125-010 Tekerlek.SLDPRT | birim | 2 (1 dönme) | |
| 7 | 261125-011 Yan Tuş-1 | 261125-011 Yan Tuş.SLDPRT | birim | 2 (1 dönme) | ileri tuş SW5 |
| 8 | 261125-011 Yan Tuş-2 | 261125-011 Yan Tuş.SLDPRT | öteleme z **+17.78** | 2 (1 dönme) | geri tuş SW6 (şartname §6) |
| 9 | 261125-012 DPI Tuşu-1 | 261125-012 DPI Tuşu.SLDPRT | birim | 2 (1 öteleme) | |

Bileşen gövdeleri toplam 27 (PCB 19 + 8 tek gövdeli örnek). Montaj kesin kutusu (bileşen gövdelerinin uç noktaları, montaj koordinatı): **x −32.39 … 32, y 0.4 … 39, z −48 … 74 → 64.39 × 38.6 × 122** (x −32.39 = yan tuş pedleri kabuktan 0.39 çıkık).

## 2. Mate'ler (18; hepsi `GetErrorCode2` = 0, `GetWhatsWrongCount` = 0)

| Mate | Tip | Varlıklar | Hizalama |
|---|---|---|---|
| PCB Üst / Sağ / Ön Çakışık | çakışık × 3 | PCB temel düzlemleri ↔ montaj temel düzlemleri | hizalı |
| Üst Kabuk Üst / Sağ / Ön Çakışık | çakışık × 3 | Üst Kabuk temel düzlemleri ↔ montaj temel düzlemleri | hizalı |
| Sağ Tuş Menteşe Ekseni | eş merkezli | tuş Menteşe Deliği Ø2.0 ↔ kabuk Menteşe Pim Deliği Ø1.8 (eksen y 33, z 18; sağ taraf) | en yakın |
| Sağ Tuş Eksenel Konum | çakışık | tuş Sağ Düzlem ↔ montaj Sağ Düzlem | hizalı |
| Sol Tuş Menteşe Ekseni / Eksenel Konum | aynı (sol taraf) | | |
| Yan Tuş 1 Pim Ekseni | eş merkezli | yan tuş Ø2 Pim Deliği ↔ kabuk Yan Pim Deliği Ø1.8 (eksen x −26, y 14) | en yakın |
| Yan Tuş 1 Eksenel Konum | çakışık | yan tuş Ön Düzlem ↔ montaj Ön Düzlem | hizalı |
| Yan Tuş 2 Pim Ekseni | eş merkezli | aynı | en yakın |
| Yan Tuş 2 Eksenel Konum 17.78 | mesafe 17.78 | yan tuş Ön Düzlem ↔ montaj Ön Düzlem | hizalı, **flip = true** |
| DPI Tuşu Tüp Ekseni | eş merkezli | DPI sap Ø3.6 ↔ kabuk DPI Kılavuz Deliği Ø4.0 (eksen x 0.67, z −2.413) | en yakın |
| DPI Tuşu Dönme Kilidi | çakışık | DPI Sağ Düzlem ↔ montaj Sağ Düzlem (eksen x 0.67'de, düzlem çakışıklığı kendi ekseni çevresinde dönmeyi kilitler) | hizalı |
| Tekerlek Göbek Ekseni | eş merkezli | tekerlek saplaması Ø3.40 ↔ PCB `Enkoder Göbek Silindiri` gövdesinin Ø3.6 delik yüzü (eksen y 14.445, z −17.693) | en yakın |
| Tekerlek Eksenel Konum | çakışık | tekerlek Sağ Düzlem ↔ montaj Sağ Düzlem | hizalı |

Silindir yüzleri koordinatla değil, **yarıçap + eksen yönü + eksen üstünde bir nokta (+ yüz kutusu merkezinin x aralığı, gövde adı)** ile seçildi (`FareMontaj30.Silindir`; parça koordinatı). Eşleşen yüz sayıları: tuş Ø2.0 2 (iki kulak), kabuk menteşe Ø1.8 her yanda 2, kabuk yan pim Ø1.8 3 (üç kulak), diğerleri 1.

## 3. Serbestlikler (`m3_serbestlik.ps1`)

Yöntem: bileşen `Transform2` ile taşındı → `Extension.Rebuild(4)` (mate'leri çöz) → tasarım konumundan sapma ölçüldü → tasarım konumuna geri alındı. Serbest hareket kalır, kilitli hareket geri döner. **20 denemenin 20'si beklendiği gibi** (betiğin sonundaki "6 KALDI" özeti sayım hatası: `-match 'KALDI'` büyük/küçük harf duyarsız, "hareket kaldı" satırlarını saydı; satırların hepsi GEÇTİ).

| Bileşen | Açık serbestlik | Serbest deneme (kaldı) | Kilitli denemeler (geri döndü) |
|---|---|---|---|
| Alt Kabuk | 0 (sabit) | – | `IsFixed` = True (Transform2 denemesi yapılmadı) |
| Üst Kabuk | 0 | – | öteleme (1, 1, 1) mm; Y çevresinde 2° |
| PCB Referans | 0 | – | öteleme (1, 1, 1) mm; X çevresinde 2° |
| Sağ Tuş / Sol Tuş | menteşe ekseninde dönme | −2° kaldı (t 0, −0.608, 1.163 mm = eksen çevresinde dönme) | X 0.5, Y 0.5 mm |
| Yan Tuş 1 / 2 | pim ekseninde dönme | 3° kaldı | Z 0.5 mm |
| DPI Tuşu | Y'de öteleme | −0.5 mm kaldı | kendi ekseninde 5°; X 0.3 mm |
| Tekerlek | aks çevresinde dönme | 15° kaldı | X 0.5, Y 0.5 mm |

Sonda bütün bileşenler tasarım konumunda (dönme sapması 0, öteleme 0); kaydedildi. Hareket sınırları (strok 0.9, üst dur) limit mate ile modellenmedi (şartname §9: limit mate kanıtsız, kullanılmadı): tuşlar ve tekerlek montajda sınırsız döner.

## 4. Girişim (tasarım konumu, `InterferenceDetectionManager`)

**Güncel (m8, düzeltme turu 3 parçalarıyla, 04:42):** A 0; B 2 (PCB içi, aynı 154.838 / 48.657 mm³); C liste 8 temas, hepsi hacim 0 (aynı 8 çift, aşağıdaki tablo). Değişen parçalar tasarım konumunda yeni girişim getirmedi. Uç konumlar §4a'da. Aşağıdaki tablolar ilk kurulumdan (m4) ve m8 ile birebir aynı.

| Geçiş | Ayar | Sonuç |
|---|---|---|
| A | çakışık girişim değil, çok gövdeli parça içi hariç | **0 girişim** (beklenen 0) |
| B | parça içi dahil | 2 girişim, ikisi de PCB Referans içinde, **bilerek** (aşağıda) |
| C (bilgi) | çakışık yüzler girişim sayılır | 8 temas, hepsi hacim 0 (aşağıda); `GetInterferenceCount` 0 döndü, `GetInterferences` 8 eleman |

B: parça içi örtüşmeler (PCB Referans notu, "Kuraldan sapmalar" 3):

| # | Bileşen çifti | Hacim | Yer | Yorum |
|---|---|---|---|---|
| 1 | PCB Referans ↔ PCB Referans (USB Başlığı ↔ Dupont Fişi) | 154.838 mm³ | x −20.31…−10.15, y 9.985…15.985, z 27.813…30.353 | = 10.16 × 6.0 × 2.54: pinler fişin içinde; bilerek |
| 2 | PCB Referans ↔ PCB Referans (Enkoder Göbek Silindiri ↔ Enkoder Gövde Kutusu) | 48.657 mm³ | x −13.59…−9.19, y 11.845…17.045, z −20.293…−15.093 | = π/4·(5.2² − 3.6²)·4.4: mil gövdeden geçer (STEP yer kaplaması gibi); bilerek |

**PCB–tekerlek saplaması:** saplama Ø3.40, göbek deliği Ø3.6 (radyal 0.1), sokma 2.2 (x −9.59 … −7.39): A ve B'de girişim **yok** (beklendiği gibi). Göbek Deliği kesimi Enkoder Gövde Kutusu'nu da deldiği için saplamanın kutu içinde kalan ucu (x −9.59 … −9.19) da boşlukta.

C: temaslar (hacim 0; hepsi şartname §9 "beklenen temaslar" ile uyumlu):

| Çift | Temas yüzü |
|---|---|
| Üst Kabuk ↔ Yan Tuş 1 / Yan Tuş 2 | y 18.25: ped alt yüzü ↔ yan tuş pencere alt kenarı (dinlenme dayanağı, S12) |
| Üst Kabuk ↔ DPI Tuşu | y 14.645: flanş üstü ↔ tüp altı (üst dur = tasarım konumu) |
| PCB Referans ↔ Üst Kabuk × 4 | y 7.445: kart üstü ↔ dört kule alt yüzü (kart sıkma) |
| Alt Kabuk ↔ Üst Kabuk | y 2.4: taban üstü ↔ kabuk ağzı (birleşim çizgisi) |

Temas olmayan (boşluklu) beklenenler girişim/temas listesinde yok, doğru: tuş üst dur dili 0.05, tekerlek aksı–oluk tepesi 0.05, direk–kart altı 0.3 (pul modellenmedi). **Gerçek girişim yok; parça düzeltme önerisi yok.**

## 4a. Uç konumlar ve plunger basılmaları (m9, m10; 2026-11-26)

**Dur konumu** (m9): hareketli bileşenin geçici gövde kopyası (Body2.Copy + ApplyTransform) dönme ekseni çevresinde döndürüldü, D2F Gövdesi gövdeleriyle Parasolid kesişim hacmi > 1e-7 mm³ olan ilk açı ikiye bölmeyle (24 adım) bulundu. Eksenler: ana tuşlar X ekseni (y 33, z 18), yan tuşlar Z ekseni (x −26, y 14), tekerlek **eğik aks** Z ekseni (x −8.49 = EgilmeMerkeziX, y 14.445, z −17.693), DPI −Y ötelemesi.

| Bileşen | Dur | Durduran temas (hacim 0 girişim) |
|---|---|---|
| Sağ / Sol Tuş | θ −0.022607 rad (−1.295°) | tuş ↔ SW1/SW2 D2F gövde üstü, y 12.445 (x ±19.05, z −18.54) |
| Yan Tuş 1 / 2 | θ −0.114077 rad (−6.536°) | durdurucu ↔ SW5/SW6 D2F gövde üstü, y 12.445 (x −20.64) |
| Tekerlek (orta tık) | θ −0.043945 rad (−2.518°) | dur bileziği ↔ SW3 D2F gövde üstü, y 12.445 (x 13.42…13.44) |
| DPI Tuşu | öteleme 0.90001 mm | flanş ↔ SW4 D2F gövde üstü, y 12.445 (kesişim 0.0001 mm³ = dur eşiği) |

**Plunger basılması** (plunger tepesi y 13.445; basılma = 13.445 − hareketli gövdenin alt yüz y'si; alt yüz `FareKose30.IsinAltY` ile +Y ışını, `Face2.GetProjectedPointOn`). Plunger katı bir parça olduğu için gerçek strok, tepe yüzü boyunca en büyük batmadır (kenarda en çok basılma, kesişim kutusundan). "En az" = plunger'ın öteki kenarında temas çizgisi üstündeki batma. Tasarım konumunda dört köşede de boşluk 0.200 (PlungerBosluk).

| Anahtar | Bileşen | Plunger tepe (x; z) | En çok (kenar) | En az (öbür kenar, temas çizgisinde) | 0.6…0.75 |
|---|---|---|---|---|---|
| SW2 / SW1 | Sağ / Sol Tuş | ±17.6…±20.5; −22.663…−21.463 | **0.7244** (z −22.663) | 0.6973 (z −21.463) | ✓ |
| SW5 / SW6 | Yan Tuş 1 / 2 | −18.98…−17.78; 3.757…6.657 / 21.537…24.437 | **0.7441** (x −17.78) | 0.6066 (x −18.98) | ✓ |
| SW3 | Tekerlek (eğik aks) | 9.98…12.88; −18.218…−17.018 | **0.7405** (x 12.88) | 0.6130 (x 9.98) | ✓ |
| SW4 | DPI Tuşu | 0.07…1.27; −3.863…−0.963 | **0.700** | 0.700 (düz flanş, öteleme) | ✓ |

Gerçek plunger köşesinde (temas çizgisinin dışında) ışın: ana tuşta nub köşeyi örtmüyor (ışın 20.27'de tuş gövdesine çarpıyor; temas x ±19.05 sırtında), yan tuşta 0.103 / 0.241, tekerlekte 0.242…0.544 (temas yüzleri dar/eğri: köşe, temas çizgisinden alçakta kalıyor; strok yine kenardaki en büyük batmayla belirlenir). Önceki ölçümle (Düzeltme 3 m1, 04:25) birebir aynı; m1'in tekerlek x 12.88 köşesindeki 0.9612 değeri teğet düzlem dışdeğerlemesiydi (gerçek 0.7405).

**Uç konum girişimleri** (m10): bileşenler `Transform2` ile dur konumuna alındı ((a)(b) menteşe/pim dönmesi serbest olduğu için `Rebuild(4)` sonrası konum korundu; (c) tekerlek eğilmesi göbek eş merkezli mate'ine aykırı olduğundan rebuild yapılmadı, dönüşüm ölçüm sonrası yeniden okundu: konumda kaldı). Ölçüm: `GetInterferences` (bileşenler arası), geçici gövde kesişimi (mate'ten bağımsız), Measure en kısa mesafe (3 mm pay; `MontajDenetci30Bag.Olc`; Measure kesişen/temas eden yüz çiftini atlar, temaslar girişim listesinden okunur). Sonda hepsi tasarım konumuna geri alındı ("hepsi tasarım konumunda: True"); uç konumlar kaydedilmedi.

| Durum | GetInterferences (hacim > 0) | Hacim 0 temaslar | Hareketliler arası kesişim | En kısa mesafeler (mm) |
|---|---|---|---|---|
| Tasarım | 0 (A), PCB içi 2 (B) | 8 (§4 C) | – | Sol Tuş ↔ Yan Tuş 1 1.217; Yan Tuş 2 ↔ Sol Tuş 6.443 (Düzeltme 3 m1) |
| (a) Sol + Sağ tam strok | Sağ ↔ SW2 Plunger 1.885, Sol ↔ SW1 Plunger 1.885 (plunger basılı, beklenen) | 2: tuş ↔ D2F gövde (dur) | Sol ↔ Sağ yok | Sol/Sağ ↔ Üst Kabuk 0.287; ↔ D2F gövde 0.271 (dur temasının dışındaki en yakın yüz); Sol ↔ Enkoder Gövde Kutusu 0.865, ↔ Göbek Silindiri 2.16; Sol ↔ Tekerlek 3.461, Sağ ↔ Tekerlek 4.365; Sol ↔ Yan Tuş 1 0.666, ↔ Yan Tuş 2 6.489; Sol ↔ Sağ > 3 |
| (b) Sol + Yan Tuş 1 + Yan Tuş 2 tam strok | Sol ↔ SW1 1.885, Yan Tuş 1 ↔ SW5 2.045, Yan Tuş 2 ↔ SW6 2.045 (plunger) | 3: dur temasları | Sol ↔ Yan 1, Sol ↔ Yan 2, Yan 1 ↔ Yan 2 yok | **Sol Tuş ↔ Yan Tuş 1 0.457** (en dar), Sol ↔ Yan Tuş 2 6.146; Yan Tuş 1 ↔ Üst Kabuk 0.342, Yan Tuş 2 ↔ Üst Kabuk 0.35; Yan ↔ D2F gövde 0.171; Yan Tuş 2 ↔ Dupont Fişi 2.726, ↔ USB Başlığı 2.826; Sol ↔ Üst Kabuk 0.287 |
| (c) Tekerlek orta tık (eğik aks) + DPI tam basılı | Tekerlek ↔ SW3 Plunger 2.047, DPI ↔ SW4 Plunger 2.436 (plunger) | 2: bilezik ↔ SW3 D2F, DPI flanş ↔ SW4 D2F (dur) | Tekerlek ↔ DPI yok | Tekerlek ↔ DPI 1.091; Tekerlek ↔ Üst Kabuk 0.171; **Tekerlek ↔ Enkoder Göbek Silindiri 0.05** (tasarımda radyal 0.1), ↔ Enkoder Gövde Kutusu 0.074; ↔ SW3 D2F 0.013 (dur eşiği), ↔ SW4 D2F 1.47, ↔ Kart 2.23; ↔ Alt Kabuk 1.162; ↔ Sol Tuş 4.405, ↔ Sağ Tuş 5.946; DPI ↔ Üst Kabuk 0.2, ↔ PMW3360 2.857 |

**Sonuç:** üç uç konumda da girişimler yalnız basılan plunger'ların hacmi (anahtar plunger'ı fiziksel olarak iner; PCB Referans'ta plunger sabit gövde) ve durdurucu temaslarıdır (hacim 0). Hareketli parçalar birbirine, kabuklara, karta ve enkodere değmiyor. En dar yerler: Sol Tuş ↔ Yan Tuş 1 0.457 (ikisi basılı), tekerlek göbeği eğik konumda 0.05 (eğilme merkezi göbek içinde olduğundan beklenen; Ø3.40 saplama FDM'de büyük çıkarsa göbekte sürtebilir, baskıdan sonra Ø3.6 delikte serbest döndüğü denenmeli).

## 5. Dışa aktarılan dosyalar

**Güncel dosya listesi (m11 + step_ascii.py, 2026-11-26):**

| Dosya | Bayt | Saat | Not |
|---|---|---|---|
| `261125-016 Oyuncu Faresi Montajı.SLDASM` | 547 972 | 04:50:27 | m11 kaydı (KAYIT TAMAM), tasarım konumu |
| `261125-016 Oyuncu Faresi Montajı.step` | 2 456 443 | 04:54:10 | AP214, ASCII son işlemli (SW ham çıktısı 2 456 015 bayt 04:50:29; ham kopya yalnız scratchpad'de `montaj_ham_sw.step`) |
| `STL\261125-008 Alt Kabuk.stl` | 275 384 | 03:24:32 | değişmedi (parça 01:17'den beri aynı), yeniden yazılmadı |
| `STL\261125-010 Tekerlek.stl` | 217 184 | 04:50:20 | 4 342 üçgen |
| `STL\261125-011 Yan Tuş.stl` | 49 584 | 04:50:20 | 990 üçgen (önce 982; Sol Tuş Boşluk Pahı); 2 adet basılır |
| `STL\261125-012 DPI Tuşu.stl` | 157 884 | 04:50:24 | 3 156 üçgen |
| `STL\261125-013 Üst Kabuk.stl` | 1 208 284 | 04:50:22 | 24 164 üçgen (önce 24 420; U9/U10 derinlikleri) |
| `STL\261125-014 Sağ Tuş.stl` | 198 784 | 04:50:22 | 3 974 üçgen |
| `STL\261125-015 Sol Tuş.stl` | 202 584 | 04:50:23 | 4 050 üçgen |

STL'ler `[SwStl]::SaveStl($app,$doc,yol,2e-5,0.1,'')` (ikili, ötelemesiz, mm, model = montaj koordinatı). SW uzantıyı yine `.STL` yazdı (Get-Item ile ad denetimi büyük/küçük harfi yakalamadı: Windows'ta istenen adı döndürüyor); `os.rename` ile iki adımda `.stl` yapıldı. Kutu karşılaştırması (`stl_kutu.py` ↔ `Yuzey.KesinKutu`, `stl_karsilastirma_m11.txt`): Tekerlek 0.0004, Yan Tuş 0.0010, DPI 0.0010, Üst Kabuk 0.0010, Sağ/Sol Tuş 0.0004 mm (hepsi ±0.05 içinde). Parça `Boyut` özellikleri kesin kutuyla uyumlu, değiştirilmedi (Yan Tuş 15,3x11,8x14; Tekerlek 23,1x22x22; Üst Kabuk 64x36,6x122; Sağ/Sol Tuş 20,1x25,3x64,5; DPI 6,4x18x6,4); hepsinde `Revizyon` 0. Parçalar kaydedilmedi (yalnız STL için açıldı; dosya saatleri değişmedi).

**STEP son işlemi (`step_ascii.py cevir … --yaz`, `step_ascii_cevir.log`):** SW 69 ASCII dışı bayt yazdı; 52 dizgi değişti: 19 Windows-1254 (FILE_NAME `Montaj\xFD` → `Montaj\X2\0131\X0\`, gövde adları `G\xF6vdesi`, `Sa\xF0 Tu\xFE`, `\xDCst Kabuk`, `USB Ba\xFEl\xFD\xF0\xFD` → `USB Ba\X2\015F\X0\l\X2\0131011F0131\X0\` …), 9 UTF-8 (`B\xC4\xB0L\xC4\xB0NMEY` → `B\X2\0130\X0\L\X2\0130\X0\NMEY`), 9 kesik UTF-8 onarıldı (`HERHANG\xC4` → `HERHANGI`), 15 SW'nin kendi küçük harfli kaçışı büyütüldü (`\X2\015f\X0\` → `\X2\015F\X0\`; ISO 10303-21 HEX = 0-9 A-F). Sonra: 0 ASCII dışı bayt; satır sayısı 32 373 ve CRLF, varlık numaraları (27 857), dizgi sayısı (27 905) ve dizgi dışı her bayt aynı (betik denetler).

**STEP doğrulaması — kendi ayrıştırıcı (`step_ascii.py dogrula`, `analiz\step_ayristir.py` üstüne; `step_ascii_dogrula.log`): TAMAM.** AP214 / AUTOMOTIVE_DESIGN, FILE_NAME çözümü `261125-016 Oyuncu Faresi Montajı.step`, 27 857 varlık, çözülemeyen başvuru 0, bozuk kaçış 0; 9 PRODUCT (adlar doğru çözülüyor: … Yan Tuş, DPI Tuşu, Üst Kabuk, Sağ Tuş …), 9 NAUO, 26 MANIFOLD_SOLID_BREP, 26 CLOSED_SHELL, 791 ADVANCED_FACE; 26 gövde adı Türkçe karakterleriyle doğru. Örnek yerleşimleri (CDSR; SW alt ürün temsilini rep_2 yazıyor, M = T(item_1)·T(item_2)⁻¹): 8 örnek birim, Yan Tuş-2 (0, 0, **17.78**); örneklerdeki katı toplamı 27. Kenar noktası kutuları SW ile aynı (Üst Kabuk x ±32.015 / z −48.897 ve Alt Kabuk x ±31.989: B-spline kontrol noktası / 72 noktalı yay örneklemesi yaklaşımı, geometri farkı değil); montaj kutusu y 0.4…39.

**STEP doğrulaması — SolidWorks (m12):** scratchpad'e ASCII adlı kopya (`step_ice\fare_montaj_dogrula.step`) `[Sw]::Import` (LoadFile4) ile açıldı: hata 0, montaj belgesi; **üst düzey bileşen 9, gövde 27** (PCB 19), her bileşenin kesin kutusu kaynak montajla birebir (Alt Kabuk x ±32, y 0.4…5.55; Üst Kabuk y 2.4…39, z −48…74; Yan Tuş-2 öteleme z 17.78, z 11.987…25.987 …), **montaj kesin kutusu x −32.39…32, y 0.4…39, z −48…74 = 64.39 × 38.6 × 122**, GetWhatsWrongCount 0. İçe aktarılan belgeler kaydedilmeden kapatıldı (m13); diske dosya yazılmadı.

**STEP (montaj, ilk kurulum m5; tarihçe):** `C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\261125-016 Oyuncu Faresi Montajı.step` — 2 453 028 bayt, `[SwStl]::SaveStep` (montaj belgesiyle; Extension.SaveAs ok=True err=0 warn=0), tercih 75 = 214 (önce 203, sonra geri 203).
- Başlık `ISO-10303-21;` … `FILE_DESCRIPTION(('STEP AP214'))`, `FILE_SCHEMA(('AUTOMOTIVE_DESIGN'))`, son satır `END-ISO-10303-21;`; 27 819 varlık.
- 9 PRODUCT (8 parça + montaj), 9 NEXT_ASSEMBLY_USAGE_OCCURRENCE (9 bileşen örneği), 26 MANIFOLD_SOLID_BREP = 27 gövde − 1 (Yan Tuş'un iki örneği tek temsil, iki yerleşim), 789 ADVANCED_FACE.
- Yerleşimler (ham varlıklardan): 8 örnek birim; Yan Tuş-2 yerleşiminde `transform_item_1` (montaj tarafı) = (0, 0, **17.78**) → doğru konum.
- Bilinen kusur (ilk kurulum): `FILE_NAME` ve gövde adları kaçışsız Windows-1254 bayt. **Düzeltme turu 3'te giderildi** (yukarıda `step_ascii.py`).

**STL (basılacak 7 parça; ilk kurulum m5, tarihçe — güncel liste yukarıda):** `C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\STL\` — `[SwStl]::SaveStl($app,$doc,yol,2e-5,0.1,'')`, ikili, ötelemesiz (model koordinatı), mm. SW uzantıyı `.STL` yazdı; `.stl` olarak yeniden adlandırıldı. Kutular `stl_kutu.py` (python -I) ile ölçüldü, SW kesin kutusuyla (`Yuzey.KesinKutu`) karşılaştırıldı:

| STL | Üçgen | Bayt | SW kesin kutu (x; y; z) | STL kutu | En büyük fark |
|---|---|---|---|---|---|
| 261125-013 Üst Kabuk.stl | 24 420 | 1 221 084 | −32…32; 2.4…39; −48…74 | −32.000…31.999; 2.400…39.000; −48…74 | 0.001 ✓ |
| 261125-008 Alt Kabuk.stl | 5 506 | 275 384 | −32…32; 0.4…5.55; −48…74 | −31.989…31.989; 0.4…5.55; −48…74 | 0.011 ✓ (arka yayın x 32 tepesi üçgen köşesine denk gelmiyor; sapma 0.02 sınırında) |
| 261125-014 Sağ Tuş.stl | 3 974 | 198 784 | 7.95…28.084; 13.276…38.547; −44.453…20 | aynı | < 0.001 ✓ |
| 261125-015 Sol Tuş.stl | 4 050 | 202 584 | −28.084…−7.95; 13.276…38.547; −44.453…20 | aynı | < 0.001 ✓ |
| 261125-010 Tekerlek.stl | 4 342 | 217 184 | −9.59…13.5; 3.456…25.434; −28.682…−6.704 | aynı | < 0.001 ✓ |
| 261125-011 Yan Tuş.stl | 982 | 49 184 | −32.39…−17.13; 12…23.75; −5.793…8.207 | y alt 12.001 | 0.001 ✓ (2 adet bas) |
| 261125-012 DPI Tuşu.stl | 3 156 | 157 884 | −2.53…3.87; 13.345…31.3; −5.613…0.787 | x −2.529…3.869 | 0.001 ✓ |

Hepsi ±0.05 içinde; birim mm (1000 kat fark yok). PCB Referans STL'i yazılmadı (basılmaz). STL'ler montaj konumunda (küresel çerçeve); dilimleyicide §10'daki yöne çevrilmeli.

## 6. Baskı yönü önerileri (şartname §10; malzeme PLA)

| Parça | Yön | Destek |
|---|---|---|
| Üst Kabuk | ağız (y 2.4) tablada, kubbe yukarı | iç tavana ağaç destek; yan tuş pencere üst kenarı (köprü 14.7), kulak altları, kule ağları, askının alt ucu (y 10.6) ve DPI tüpünün alt ağzı (y 14.645) destek ister; ağızdaki 0.4 pah fil ayağını karşılar |
| Alt Kabuk | alt yüz (y 0.4) tablada | gerekmez |
| Sağ / Sol Tuş | dış yüz yukarı | iç yüze ağaç destek (nub, durdurucu, kulaklar, üst dur dili) |
| Tekerlek | aks yatay, D yüzü aşağı, oluklar yanlarda | sırt ve aks altına ağaç destek |
| Yan Tuş (2 adet) | Z dikey, kol düzlemi tablada | kol altı ve ped çıkıntısına küçük destek |
| DPI Tuşu | dur halkası tablada | gerekmez |

Baskı yönleri şartname 3.2 §10 ile aynı (düzeltme turu 3 değiştirmedi). STL'ler montaj koordinatında; dilimleyicide bu tablodaki yöne çevrilir. Yan Tuş STL'i 2 kez basılır.

Delik notu (S6): yatay basılan Ø1.8/Ø2.0 pim delikleri ve askı oluğu FDM'de küçülür; baskı sonrası kabuk kulakları Ø1.7 (sıkı), tuş ve yan tuş delikleri Ø2.0 (serbest) matkapla açılır.

## 7. Satın alma listesi (şartname §11; montajda modellenmedi, görev kararı)

| Parça | Adet | Not |
|---|---|---|
| M2×10 havşa başlı vida, ISO 7046-1 / DIN 965 H | 2 | arka kuleler; uç y 10.4, insert içinde, kavrama 2.96 (S5) |
| M2×16 havşa başlı vida, ISO 7046-1 / DIN 965 H | 2 | ön kuleler; uç y 16.4, insert y 12.9…15.9, kavrama 3.0 (S5) |
| M2×3 ısıl insert (dış ≈ Ø3.5–3.6) | 4 | delik Ø3.2: ön kulelerde üstten × 4.0 (omuz y 12.9), arka kulelerde alttan kör × 3.5 (düzeltme turu 3; önce 4.0) basılır |
| M2 pul DIN 433 (Ø2.2 / Ø4.5 × 0.3) | 4 | direk ile kart arası, kart yüksekliği ayarı ±0.3 |
| Ø1.75 PLA filament pim | 4 | **2 × 11.5** (ana tuş menteşeleri; kabuk pim deliği Ø1.8 kör 11.6, düzeltme turu 3, şartname 3.2: önce 12.0) + **2 × 16.34** (yan tuşlar; ön pim önden, arka pim arkadan) |
| PTFE ayak 0.65 (yapışkanlı levhadan) | 4 | 28 × 6, 30 × 6, 2 × (4 × 18), köşe R2 |
| LM19-LSI lens | 1 | modellenmez; pencere 21.4 × 19.1 doğrulanmadı (S4) |
| 4 telli kablo (≤ Ø4.3) + Dupont 1×4 dişi fiş | 1 | arkadaki yarım-açık yuvadan çıkar |
| D2F-01 × 6, EC10E, PMW3360 | – | PCB ile gelir |

Montaj sırası: şartname §9a (9 adım) aynen.

## 8. Özellikler ve Kontrol

- Dosya düzeyi: `HM Malzeme` = PLA, `Adet` = 1, `Boyut` = **64,4x38,6x122** (montaj kesin kutusu), `Revizyon` = 0. Konfigürasyon `Varsayılan` `Tanım` = "DIY oyuncu faresi montajı: kabuklar, ana tuşlar, tekerlek, 2 yan tuş, DPI tuşu, PCB referansı (hareketli; 3B baskı, PLA)". Kaydet-kapat-aç sonrası aynı okundu.
- Montajda ofset düzlem yok (gizlenecek düzlem yok). Parçalara dokunulmadı (dosya saatleri m7'de önceki değerlerle aynı).
- Kayıtlar: m1 ilk kayıt ve bileşenler, m2, m3, m5, m6 hepsi `KAYIT TAMAM` (572 601 bayt); düzeltme turu 3 sonrası m8 (548 672 bayt, 04:42:17) ve m11 (**547 972 bayt, 04:50:27**) `KAYIT TAMAM`, kirli False; bileşen 9, gövde 27. `Boyut` 64,4x38,6x122 değişmedi (m8 kesin kutu aynı), `Revizyon` 0.
- Ekran görüntüleri (scratchpad, proje klasörüne konmadı): `montaj_izometrik.png`, `montaj_alt.png`. Ağaçta Alt Kabuk `(f)`, PCB ve Üst Kabuk öneksiz (tam), hareketliler `(-)`.

`[Kontrol]::Rapor3($asm, $false, $true)` çıktısı (m5):

```
KONTROL: 1 sorun
Rapor yalnız parça için (belge tipi 2; 2 montaj, 3 resim): Rapor kısmı atlandı
Kozmetik diş ölçüleri adsız (D1 derinlik, D2 çap; Sw.RenameDim): yok
Delik Sihirbazı alt taslağı varsayılan adlı (Delik.Name2): yok
Sac-Levha oto. boşaltma (...): yok
```

"1 sorun" montaj belgesi olduğu için beklenen (Rapor kısmı parçaya özgü). Parçaların Rapor3 çıktıları kendi notlarında.

## 9. Kuraldan sapmalar ve kararlar

1. **Sabit bileşen:** şartname §9 tablosu PCB Referans'ı sabit, kabukları düzlem çakışıklı istiyordu; görev metni **Alt Kabuk sabit, PCB ve Üst Kabuk düzlem çakışıklarıyla tam tanımlı** dedi → görev uygulandı (skill arşiv düzeni de "ilk bileşen = ana gövde, sabit").
2. Düzlem çakışıkları montaj temel düzlemlerine verildi (Alt Kabuk düzlemlerine değil); Alt Kabuk orijini montaj orijininde ve sabit olduğu için eşdeğer.
3. Satın alınan parçalar (vida, insert, pul, pim, PTFE, lens, kablo) montaja konmadı (görev, şartname §9); skill ONAY 25'in "makine klasöründeki kopyadan bağla" kuralı bu nedenle uygulanmadı, liste §7'de.
4. Hareket sınırları (strok, üst dur) limit mate ile kurulmadı (şartname: kanıtsız, kullanma).
5. `HM Malzeme` = PLA montaj belgesine de yazıldı (görev kuralı); PCB Referans basılmaz, BOM'da kendi `HM Malzeme`'si (`Referans (basılmaz)`) okunur.
6. Montaj teknik resmi ve BOM tablosu yok (kullanıcı kararı: teknik resim yok).
7. STL uzantısı SW tarafından `.STL` yazıldı; görevdeki `.stl` adına çevrildi.

## 10. Kanıtsız / açık noktalar

- Tuşun üst dur diliyle takılması (§9a adım 4) ve tekerleğin +X kaydırılarak takılması montajda hareketle sınanmadı (çarpışma algılamalı sürükleme yapılmadı); yalnız tasarım konumu girişimi ve serbestlikler denetlendi.
- Uç konum girişimi düzeltme turu 3'te yapıldı (§4a: (a) sol+sağ, (b) sol+iki yan, (c) eğik aks orta tık + DPI). Kalan: tekerleğin eğik konumu montajda mate ile modellenmedi (göbek eş merkezli mate'i eğilmeyi kilitler); uç konum Transform2 ile, rebuild yapılmadan ölçüldü.
- STEP'teki kaçışsız ASCII dışı baytlar giderildi (§5, `step_ascii.py`). Kanıtsız: başka bir CAD okuyucusunda (ör. OCC/FreeCAD) açılış denenmedi; doğrulama kendi ayrıştırıcı ve SW içe aktarmasıyla.

## Revizyon notu (2026-11-26, düzeltme turu 3)

Montaj bu turda **kaydedilmedi** (görev gereği; sonraki ajan yeniden kaydedecek). Dosya 548 480 bayt, 03:25:33 değişmedi. Değişen parçalar: 261125-011 Yan Tuş (durdurucu + Sol Tuş Boşluk Pahı), 261125-010 Tekerlek (dur bileziği Ø2.071 + denklemler), 261125-012 DPI Tuşu (yalnız denklemler). STL/STEP bu turda yeniden dışa aktarılmadı: Yan Tuş ve Tekerlek STL'i ile montaj STEP'i eski geometriyi taşıyor, yeniden kayıtta yenilenmeli.

Ölçüm (`03 Betikler\Düzeltme 3\m1_olcum.ps1`, `m1.log`, `m1_sonuc.json`; parçalar diskten yeni sürümle yüklendi, bileşenler Transform2 ile dur konumuna alınıp geri döndürüldü, "hepsi tasarım konumunda: True"):
- Dur açıları (geçici gövde + Parasolid kesişimi, eşik 1e-7 mm³): ana tuşlar −0.022607, yan tuş 1/2 −0.114077, tekerlek −0.043945 rad, DPI 0.90001 mm.
- Plunger en çok / en az basılma: ana tuş 0.7244 / 0.6973, yan tuş 0.7441 / 0.6066, orta tık 0.7405 / 0.613, DPI 0.700 (hepsi 0.6 … 0.75).
- Sol Tuş ↔ Yan Tuş 1: tasarım 1.217, yalnız yan basılı 1.003, yalnız sol basılı 0.666, ikisi basılı 0.457 (önce kesişim). Yan Tuş 2 en az 6.101. İkisi basılıyken girişim listesinde yalnız PCB plunger/gövde temasları (6).
- Yan Tuş 1 ↔ Üst Kabuk (basılı) 0.342; Sol Tuş ↔ Üst Kabuk (basılı) 0.287.
- Ölçüm anındaki Sol Tuş gövde hacmi 2250.2791 mm³ (dosya 04:04; Sol Tuş'u başka ajan değiştiriyorsa boşluk yeniden ölçülmeli).

### Montaj güncellemesi ve yeniden dışa aktarma (aynı tur, sonraki ajan, 04:41–05:03)

1. **Güncelleme (m8):** montaj tam yolla açıldı (parçalar diskten: Yan Tuş 04:10, Tekerlek 04:12, DPI 04:13, Üst Kabuk 03:58, Sağ 04:03, Sol 04:04, Alt Kabuk 01:17, PCB 01:13). ForceRebuild3 True, **GetWhatsWrongCount 0**, **18 mate hata 0**; bileşen durumları değişmedi (Alt Kabuk sabit 3; PCB, Üst Kabuk 3; hareketliler 2); hepsi tasarım konumunda. Montaj kesin kutusu x −32.39…32, y 0.4…39, z −48…74 → `Boyut` 64,4x38,6x122 **değişmedi**. Rapor3: tek "sorun" montaj belgesi olduğu için (beklenen). Girişim A 0, B 2 (PCB içi), C 8 temas. Kayıt KAYIT TAMAM.
2. **Uç konumlar (m9, m10):** §4a. Plunger basılmaları 0.6066…0.7441 (hepsi 0.6…0.75); üç uç konumda yalnız plunger basılmaları ve dur temasları; en dar Sol Tuş ↔ Yan Tuş 1 0.457 (ikisi basılı), tekerlek göbeği eğik konumda 0.05. Sol Tuş hacmi 2250.2791 mm³ (m1 ile aynı; Sol Tuş değişmedi). Uç konumlar kaydedilmedi; montaj tasarım konumunda kaydedildi.
3. **Dışa aktarma (m11, step_ascii.py, m12, m13):** 6 STL (Yan Tuş, Tekerlek, Üst Kabuk, Sağ, Sol, DPI), kutular ±0.001; montaj m11'de 04:50:27 kaydedildi, STEP 04:50:29 yazıldı, ASCII son işlemi 04:54:10 (SLDASM ≤ STEP ✓). STEP kendi ayrıştırıcıyla TAMAM; SW içe aktarmada 9 bileşen, 27 gövde, kutu 64.39 × 38.6 × 122, kaynak montajla birebir.
4. **Açık belgeler:** bu işin açtığı 9 belge (montaj + 8 parça) m12'de kapatıldı (parçalar ForceRebuild sonrası kirliydi, kaydedilmeden kapatıldı; disk saatleri değişmedi). İçe aktarılan 9 bellek belgesi m13'te kaydedilmeden kapatıldı. '32 - Mouse PCB' belgelerine dokunulmadı.
5. **Revizyon** özelliği montajda ve parçalarda 0 (henüz teslim edilmedi). Parça dosyalarına bu adımda yazılmadı.

Not (sapma/olay): m12'deki `LoadFile4`, montaj STEP'i için şablon soran kalıcı "Yeni SOLIDWORKS Belgesi" penceresi açtı; COM çağrısı 446 sn bekledi. Pencereye WM_CLOSE gönderildi (İptal); SW içe aktarmayı varsayılan şablonla tamamladı (hata 0). Bellek belgelerinin yolu SW'nin son klasörü (`24 - Mil Ø12x500`) göründü, diske dosya yazılmadı (klasör denetlendi). m12'nin kapatma döngüsü `Belgeler | Where-Object` hatası yüzünden belgeleri "zaten kapandı" saydı; m13 ile kapatıldı ve m12'de düzeltildi (`(Belgeler) | …`).
