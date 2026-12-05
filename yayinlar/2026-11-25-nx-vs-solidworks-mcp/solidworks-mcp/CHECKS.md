# CHECKS – SolidWorks fare kabuğu (ölçülmüş değerler)

Tüm değerler ölçüldü. Bir kısmı SolidWorks 2024 içinde COM API ile alındı: `InterferenceDetectionManager` (girişim), `IMeasure` (en kısa mesafe), geçici gövde + Parasolid kesişimi (dur konumları), `Yuzey.KesinKutu` (kesin kutu), `Kontrol.Rapor3` (teslim denetimi). Tasarım denetimi `denetle.py` ile `olculer.json` ve PCB geometrisi üzerinde analitik olarak yapıldı (kubbe analitik model; menteşe bölgesinde tam sırt radyusu eşi). STEP kendi ayrıştırıcımızla ve SolidWorks'e geri okunarak, STL Python ile denetlendi.

Ham sonuçlar:
- `SW/tasarim/denetim_cikti.txt` (297 satır; 280'i denetim satırı)
- `SW/betikler/Montaj/notlar.md`, `m*.log`, `m9_dur.json`, `m10_sonuc.json`
- `SW/betikler/Düzeltme 3/m1.log`, `m1_sonuc.json`
- parça başına `SW/betikler/<parça>/notlar.md` ve günlükler

Koordinat sistemi (bütün parçalar ve montaj aynı küresel çerçevede):
- SolidWorks Y yukarı; **Üst Düzlem = masa** (Y 0).
- X = kart X (farenin sağı, +); **Sağ Düzlem (X 0) simetri düzlemi**.
- Z = −kart Y; farenin önü −Z (ön uç Z −48, arka uç Z +74).
- KiCad STEP → SolidWorks: `xs = xg − 39.370 ; ys = zg + 5.85 ; zs = −(yg + 45.593)`.
- Kart alt yüzü y 5.85, bileşen oturma yüzü y 7.445. D2F gövde üstü y 12.445, plunger üstü y 13.445.

## 1. Denetim özeti

`denetle.py` (sürüm 3.2 + düzeltme turu 3): **280 denetim, 280 GEÇTİ, 0 KALDI**; lider kararına bağlı KALDI yok.

| Bölüm | Satır |
|---|---|
| PCB dönüşümü ve kubbe – bileşen boşlukları | 13 |
| Tekerlek, aks, askı ve orta tık | 50 |
| Ana tuşlar (nub, durdurucu, üst dur, pencere, menteşe) | 64 |
| DPI tuşu | 20 |
| Yan tuşlar ve yan pimler | 66 |
| Insert kuleleri | 41 |
| Alt kabuk, taban, kablo, lens penceresi ve genel | 26 |
| **Toplam** | **280** |

Bölümler satır adlarından gruplandı; satırların kendisi `denetim_cikti.txt` içinde.

Denetimde sayılmayan BİLGİ / RİSK satırları:
- D2F OP toleransı ±0.3 en kötü yönde gelirse `Strok` 0.9 ile pay −0.10 (tık kaçabilir). Gerçek D2F ölçülünce tek sabitten kesinleşir.
- Orta tık dur bileziği (Ø2.071 × 0.3) FDM çözünürlük sınırında; −X kaymada plunger'a yatay boşluk 0.07.
- Analitik modelde kabuk eti en ince 1.900 (z 42): model hatası. SolidWorks kabuğu her yerde 2.0 yapar.
- DG6 Sırt Radyusu R7.5: ön uçta duvar–siluet kenarı boyunca dar bir şerit (z ≈ −32.6 … −13.4); görsel denetim önerilir.

SolidWorks teslim denetimi (`[Kontrol]::Rapor3`, son kayıtlar):

| Parça | Sonuç | Katı gövde |
|---|---|---|
| 261125-008 Alt Kabuk | KONTROL: sorun bulunmadı | 1 |
| 261125-009 PCB Referans | 2 sorun: 19 gövde ve malzeme atanmamış (referans parça için beklenen) | 19 |
| 261125-010 Tekerlek | sorun bulunmadı | 1 |
| 261125-011 Yan Tuş | sorun bulunmadı | 1 |
| 261125-012 DPI Tuşu | sorun bulunmadı | 1 |
| 261125-013 Üst Kabuk | sorun bulunmadı | 1 |
| 261125-014 Sağ Tuş | sorun bulunmadı | 1 |
| 261125-015 Sol Tuş | sorun bulunmadı | 1 |
| 261125-016 Montaj | 1 sorun: rapor yalnız parça içindir (montajda beklenen) | 27 (bileşenlerde) |

Bütün unsurlarda `GetErrorCode2` hatalı/uyarılı unsur yok. Montaj: `ForceRebuild3` True, `GetWhatsWrongCount` 0, 18 mate hata 0.

## 2. Girişim ve serbestlik (tasarım konumu)

`InterferenceDetectionManager`, düzeltme turu 3 parçalarıyla (m8):

| Geçiş | Ayar | Sonuç |
|---|---|---|
| A | çakışık yüzler girişim değil, çok gövdeli parça içi hariç | **0 girişim** |
| B | parça içi dahil | 2 girişim, ikisi de PCB Referans içinde, bilerek |
| C | çakışık yüzler girişim sayılır | 8 temas, hepsi hacim 0 |

B (PCB referansı içinde, bilerek):

| Çift | Hacim mm³ | Yorum |
|---|---|---|
| USB Başlığı ↔ Dupont Fişi | 154.838 | 10.16 × 6.0 × 2.54: pinler fişin içinde |
| Enkoder Göbek Silindiri ↔ Enkoder Gövde Kutusu | 48.657 | π/4·(5.2² − 3.6²)·4.4: mil gövdeden geçer (STEP yer kaplaması gibi) |

C (hacimsiz temaslar, hepsi beklenen):

| Çift | Temas |
|---|---|
| Üst Kabuk ↔ Yan Tuş 1 / Yan Tuş 2 | y 18.25: ped alt yüzü ↔ yan tuş penceresi alt kenarı (dinlenme dayanağı) |
| Üst Kabuk ↔ DPI Tuşu | y 14.645: flanş üstü ↔ tüp altı (üst dur) |
| PCB Referans ↔ Üst Kabuk × 4 | y 7.445: kart üstü ↔ dört kule alt yüzü (kart sıkma) |
| Alt Kabuk ↔ Üst Kabuk | y 2.4: taban üstü ↔ kabuk ağzı (birleşim çizgisi) |

Boşlukta kalması beklenen ve listede olmayanlar: tuş üst dur dili 0.05 (SolidWorks montajında 0.071), tekerlek aksı – oluk tepesi 0.05, direk – kart altı 0.3 (pul modellenmedi). Tekerlek saplaması (Ø3.40) ile göbek deliği (Ø3.6) arasında girişim yok.

Serbestlik (`m3_serbestlik.ps1`): bileşen `Transform2` ile taşındı, `Rebuild(4)` ile mate'ler çözüldü, sapma ölçüldü, geri alındı. **20 denemenin 20'si beklendiği gibi.**

| Bileşen | Açık serbestlik | Serbest deneme (kaldı) | Kilitli denemeler (geri döndü) |
|---|---|---|---|
| Alt Kabuk | 0 (sabit) | – | `IsFixed` True |
| Üst Kabuk, PCB Referans | 0 | – | öteleme (1, 1, 1) mm; 2° dönme |
| Sağ / Sol Tuş | menteşe ekseninde dönme | −2° | X 0.5, Y 0.5 mm |
| Yan Tuş 1 / 2 | pim ekseninde dönme | 3° | Z 0.5 mm |
| DPI Tuşu | Y'de öteleme | −0.5 mm | kendi ekseninde 5°; X 0.3 mm |
| Tekerlek | aks çevresinde dönme | 15° | X 0.5, Y 0.5 mm |

## 3. Uç konumlar (m10)

Bileşenler `Transform2` ile dur konumuna alındı, ölçüldü, tasarım konumuna geri alındı; uç konumlar kaydedilmedi. Tekerlek eğilmesi göbek eş merkezli mate'ine aykırı olduğu için (c)'de rebuild yapılmadı. Ölçüm: `GetInterferences`, geçici gövde kesişimi ve `IMeasure` en kısa mesafe (3 mm pay).

| Durum | Hacimli girişim | Hacimsiz temas | Hareketliler arası kesişim | En kısa mesafeler (mm) |
|---|---|---|---|---|
| (a) sol + sağ tuş tam strok | yalnız plunger: Sağ ↔ SW2 1.885, Sol ↔ SW1 1.885 mm³ | 2: tuş ↔ D2F gövdesi (dur) | yok | tuş ↔ Üst Kabuk 0.287; ↔ D2F gövdesi 0.271; Sol ↔ Enkoder Gövde Kutusu 0.865, ↔ Göbek Silindiri 2.16; Sol ↔ Tekerlek 3.461, Sağ ↔ Tekerlek 4.365; Sol ↔ Yan Tuş 1 0.666 |
| (b) sol tuş + iki yan tuş tam strok | yalnız plunger: Sol ↔ SW1 1.885, Yan 1 ↔ SW5 2.045, Yan 2 ↔ SW6 2.045 mm³ | 3: dur temasları | yok | **Sol Tuş ↔ Yan Tuş 1 0.457** (en dar), Sol ↔ Yan Tuş 2 6.146; Yan Tuş 1 ↔ Üst Kabuk 0.342, Yan Tuş 2 ↔ Üst Kabuk 0.35; yan tuş ↔ D2F gövdesi 0.171; Yan Tuş 2 ↔ Dupont Fişi 2.726 |
| (c) orta tık (eğik aks) + DPI tam basılı | yalnız plunger: Tekerlek ↔ SW3 2.047, DPI ↔ SW4 2.436 mm³ | 2: bilezik ↔ SW3 gövdesi, DPI halkası ↔ SW4 gövdesi | yok | Tekerlek ↔ DPI 1.091; Tekerlek ↔ Üst Kabuk 0.171; **Tekerlek ↔ Enkoder Göbek Silindiri 0.05**, ↔ Enkoder Gövde Kutusu 0.074; ↔ Kart 2.23; ↔ Alt Kabuk 1.162; DPI ↔ Üst Kabuk 0.2, ↔ PMW3360 2.857 |

Plunger hacimleri plunger'ın fiziksel olarak inmesidir (PCB referansında plunger sabit gövde). Hareketli parçalar birbirine, kabuklara, karta ve enkodere değmiyor.

Sol Tuş ↔ Yan Tuş 1 (SolidWorks `IMeasure`, düzeltme turu 3): tasarım 1.217, yalnız yan basılı 1.003, yalnız sol basılı 0.666, ikisi basılı 0.457. Yan Tuş 2 ile en az 6.101.

## 4. Tuş / plunger boşlukları ve basılma

Omron D2F değerleri (denetim ölçütü): ön hareket PT 0.5, aşırı hareket OT ≥ 0.25. Çalışma aralığı: durda plunger basılması **0.6 … 0.75** (≥ PT + 0.1, ≤ PT + OT). `Strok` 0.9 = 0.2 boşluk + 0.5 PT + 0.2 OT.

Plunger basılması SolidWorks'te ölçüldü (m9): plunger rijit olduğundan gerçek strok tepe yüzü boyunca en büyük batmadır ("en çok", kesişim kutusundan). "En az", plunger'ın öbür kenarında temas çizgisi üstündeki batmadır.

| Anahtar | Bileşen | Tasarım boşluğu | Plunger tepe (x; z) | En çok basılma | En az basılma | 0.6 … 0.75 |
|---|---|---|---|---|---|---|
| SW1 / SW2 sol / sağ tık | Sol / Sağ Tuş | 0.200 | ±17.6…±20.5; −22.663…−21.463 | **0.7244** | 0.6973 | ✓ |
| SW5 / SW6 yan ileri / geri | Yan Tuş 1 / 2 | 0.200 | −18.98…−17.78; 3.757…6.657 / 21.537…24.437 | **0.7441** | 0.6066 | ✓ |
| SW3 orta tık | Tekerlek (eğik aks) | 0.200 | 9.98…12.88; −18.218…−17.018 | **0.7405** | 0.6130 | ✓ |
| SW4 DPI | DPI Tuşu | 0.200 | 0.07…1.27; −3.863…−0.963 | **0.700** | 0.700 | ✓ |

Tasarım konumunda dört köşede de boşluk 0.200 (`PlungerBosluk`).

Dinlenme konumu = üst dur konumu:
- Ana tuş: üst dur dili kabuk ön bandının 0.550 altına girer, kabuk iç duvarına 0.450. Analitik dil boşluğu 0.051 → nub boşluğu 0.224, ön uç kalkması 0.038. SolidWorks montajında dil–bant boşluğu 0.071 → nub boşluğu ≈ 0.245.
- Yan tuş: ped alt yüzü pencere alt kenarına oturur (temas, 0.000). Ağırlık merkezi pimin 1.656 dışında; basınca (0.02 rad) ped dayanaktan 0.069 kalkar.
- Tekerlek: askı oluğu tepesi aks üstünün 0.050 üstünde; üst durda aks ucu – plunger 0.271.
- DPI: flanş üstü = tüp altı (0.000).

Diğer tuş boşlukları (`denetle.py`):
- tuş penceresi kenar boşluğu en az 0.350, düz kenarlarda (%95) 0.377;
- menteşe: tuş kulağı – kabuk kulağı X boşluğu 0.300;
- tam strokta tuş alt yüzü – EC10E 0.895 (menteşe oynaması ±0.125 dahil 0.894);
- ana tuş nub Z kayması tam strokta 0.426;
- yan tuş ped – pencere ön/arka kenarı 0.350; tam basılı ped – pencere üst kenarı 0.441;
- yan tuş ped çıkıntısı: ileri 1.45 (uçlarda 1.27 / 1.64), geri 0.99 (0.80 / 1.17); çalışma anında ileri 0.807, geri 0.347;
- DPI sap – kılavuz çap boşluğu 0.400; tam basışta sap dış yüzden 0.638 çıkık.

## 5. Dur açıları

Geçici gövde kopyası dönme ekseni çevresinde döndürüldü; D2F gövdeleriyle kesişim hacmi 1e-7 mm³'ü aşan ilk açı ikiye bölmeyle (24 adım) bulundu (m9).

| Bileşen | Dönme ekseni | Dur | Durduran temas |
|---|---|---|---|
| Sağ / Sol Tuş | X'e paralel (y 33, z 18) | −0.022607 rad (−1.295°) | tuş ↔ SW1/SW2 gövde üstü, y 12.445 (x ±19.05, z −18.54) |
| Yan Tuş 1 / 2 | Z'ye paralel (x −26, y 14) | −0.114077 rad (−6.536°) | durdurucu ↔ SW5/SW6 gövde üstü (x −20.64) |
| Tekerlek (orta tık) | eğik aks, Z'ye paralel (x −8.49, y 14.445, z −17.693) | −0.043945 rad (−2.518°) | dur bileziği ↔ SW3 gövde üstü (x 13.42…13.44) |
| DPI Tuşu | −Y öteleme | 0.90001 mm | dur halkası ↔ SW4 gövde üstü (kesişim 0.0001 mm³ = dur eşiği) |

Analitik karşılıkları (`denetle.py`): yan tuş dur açısı 0.114 (bağımsız rijit çözüm), orta tık eğilme merkezi x −8.49. Durdurucu oturduğunda iniş: ana tuş nubunda 0.900, DPI'da 0.900; yan tuş ve orta tıkta en çok basılan plunger kenarında 0.944 / 0.940 (plunger ortasında 0.870 / 0.875).

## 6. Tekerlek ve orta tık

- Tekerlek Ø22 × 7, 24 oluk. Eksen = EC10E mil ekseni (y 14.445, z −17.693), X'e paralel.
- Saplama Ø3.40, göbek deliği Ø3.6: çap boşluğu 0.200. Sokma 2.2 (+X kayma dahil en az 1.950). D yüzü: düz yüzden karşı yüze 3.000.
- Eksenel dayanaklar: −X göbek dayama omzu – EC10E göbek ucu 0.250, +X sağ dayama omzu – askı 0.250.
- Tekerlek – taban: dinlenmede 1.645 (tekerlek cebi dahil), tam orta tıkta 1.129 (`denetle.py`). SolidWorks (c) konumunda tekerlek ↔ Alt Kabuk 1.162.
- Tekerlek – yarık yanı: dinlenmede 0.600, tam orta tıkta 0.234 (`denetle.py`). SolidWorks (c) konumunda tekerlek ↔ Üst Kabuk 0.171. Yarık ön / arka ucu (kabuk kalınlığı boyunca) 1.064 / 1.073.
- Tekerleğin kabuk üstündeki taşması **2.391**.
- Tekerlek – EC10E gövdesi 3.890, – SW4 gövdesi 1.541, – kart çentiği dip / yan kenarı 2.985 / 2.850.
- Orta tık: saplama göbek içinde eğilir. Eğilme payı (izin verilen / durda gereken açı) 1.981. Askıdaki iniş 0.619. Dur bileziği oturduğunda en çok basılan plunger kenarında iniş 0.940 (`Strok` + `KenarEk`), basılma 0.7405 / 0.613.
- Dur bileziği çapı denklemden Ø2.070910 (yuvarlanmadı). Bilezik – SW3 plunger X boşluğu (−X kayma dahil) 0.070.
- Eğik konumda (SolidWorks (c)): saplama – Enkoder Göbek Silindiri **0.05** (tasarımda radyal 0.1; eğilme merkezi göbek içinde olduğundan beklenen), – Enkoder Gövde Kutusu 0.074.
- Takma yolu: tekerlek +X'e 2.4 kaydırılınca çentikte kalan pay 0.450; kaymış konumda bilezik ucu – SW2 gövdesi (X) 0.250, bilezik – SW2 gövde üstü (Y) 0.964.

## 7. Sensör ve lens penceresi

- Zincir: alt kabuk alt yüzü y 0.40 (PTFE 0.65, cebe 0.25 gömülü), taban üstü y 2.4 = lens referans düzlemi hedefi (veri sayfası 2.4, aralık 2.2–2.6). Kart altı y 5.85 (tahmin), pulla ±0.3 ayarlanır. Lens modellenmedi; tabana oturmaz, karttan asılı durur.
- Lens penceresi tümünden 19.1 (x) × 21.4 (z), merkez (0, 10.927). Pencere merkezi – optik merkez farkı **0.000**.
- SolidWorks bağımsız denetimi: sensör ekseninde (x 0, z 10.927) pencere açık, kenarlar x ±9.55, z 0.227 … 21.627.
- Pencere, kartın lens kesiğini (8.6 × 17.26) her yanda 1.340 aşar.
- Lens penceresi – ayak cepleri 3.000, – direk/havşa 12.184, – taban kenarı 21.360. Tekerlek cebi – lens penceresi / ayak cepleri / havşalar 13.420.
- Taban üstü – kart altı 3.450, – kart altı THT uçları 1.545. Kubbe iç yüzü – PMW3360 16.580. DPI tuşu basılıyken ↔ PMW3360 2.857.

## 8. Et kalınlıkları ve kritik etler

Tasarım etleri SolidWorks unsurlarıyla tam verilir: üst kabuk `Et` 2.0 (Kabuk unsuru), tuş plakası `TusEt` 1.6, taban 2.0. Taban eti ayak cebi altında 1.750, tekerlek cebi altında 1.400. Havşa derinliği 1.0, altında 1.000 silindirik pay.

Kritik etler:

| Yer | Değer (mm) | Eşik |
|---|---|---|
| Ön kuleler: insert çevresi et | 1.200 | ≥ 0.8 |
| Ön kuleler: vida geçişi Ø2.4 çevresi et | 0.956 | ≥ 0.8 |
| Ön kuleler: insert omzu çentiğin üstünde | 0.155 | ≥ 0.1 |
| Ön kuleler: kule üstü – tuş alt yüzü (tam strok, 3B) | 0.939 | ≥ 0.5 |
| Sağ-arka kule: insert çevresi et | 1.200 | ≥ 0.8 |
| **Sol-arka kule: insert çevresi et** (USB/Dupont çentiği, lider sapması S2) | **0.600** | ≥ 0.55 (kural 0.8) |
| Sol-arka kule alt bölüm – Dupont fiş | 0.214 | ≥ 0.2 |
| **Arka insert deliği uç konisi – kule tepesi** (SolidWorks ışını 0.851) | **0.839** | ≥ 0.8 |
| **Menteşe pim deliği uç konisi – kulak 2 dış yüzü** (SolidWorks ışını 0.371) | **0.359** | ≥ 0.3 |
| Menteşe kabuk kulakları: pim deliği üstü et | 0.900 | ≥ 0.8 |
| Menteşe kabuk kulağı 2 ön parça – tuş alt yüzü (tam strok, tam R7.5) | 0.622 | ≥ 0.5 |
| Menteşe tuş kulağı 2 üst – dış yüz (tam R7.5) | 0.424 | ≥ 0.4 |
| Menteşe kabuk kulağı 1 / 2 arka parça üst – dış yüz | 0.877 / 0.614 | ≥ 0.4 |
| Yan pim kulakları 1 / 2 / 3 dış uç – dış yüz | 0.801 / 0.808 / 0.804 | ≥ 0.4 |
| Kule ağ uçları – dış yüz | 0.803 … 0.804 | ≥ 0.4 |
| Tuş penceresi dış bandı / orta şerit | 3.000 / 3.500 | ≥ 1.6 |
| Yan tuş pencereleri arası et | 3.080 | ≥ 1.6 |
| DPI deliği – tekerlek yarığı arası et | 5.287 | ≥ 2.5 |
| En küçük dışbükey eğrilik yarıçapı | 6.000 | ≥ 2.5 |

Ön kulelerin üst bölümünde SW1/SW2 çentiğinin üstünde her kulede 0.804 mm² aşağı bakan yüz kaldı (y 12.745, en çok 0.88 çıkıntı, D2F gövde üstüne 0.30). Çentik sürdürülseydi insert eti 1.20 → 0.556 olurdu; sürdürülmedi.

## 9. Vida, insert, pim

- 4 × M2 PCB deliği, merkezler (±22.86, ±28.829).
- **Alt kabuk:** Ø5 direk 3.15 boy (→ y 5.55) + DIN 433 pul 0.3 = kart altı 5.85 (denetim 3.450 = 3.450). M2 havşa, ISO 7046-1: Ø2.4 geçiş, Ø4.4 × 90°, derinlik 1.0.
- **Arka kuleler:** M2 × 10, vida ucu y 10.400 (insert aralığı 9.945 … 10.645 içinde), omza 0.545, kavrama 2.96. Insert deliği Ø3.2 kör 3.5 (insert boyu + 0.500).
- **Ön kuleler:** M2 × 16, vida ucu y 16.400 (15.400 … 16.600 içinde). Insert üstten basılır, y 12.9 … 15.9, kavrama 3.0. Alt bölümde Ø2.4 vida geçişi.
- Alt kabuk dudağı – üst kabuk iç duvarı (kayar geçme) 0.200; dudak üstü – kule ağı altı 3.045.
- **Menteşe pimi** Ø1.75 × 11.5 (x 9 → 20.5): kabuk deliği Ø1.8 kör 11.6, pim ucu – omuz 0.100, tutunma kulak 1'de 2.0, kulak 2'de 1.000 (eşik lider kararıyla 1.0). Takma yolu (kabuk kulakları arası boş X – pim boyu) 6.500.
- **Yan pimler** 2 × Ø1.75 × 16.34: orta kulakta uç uca (0.000). İtme payı ön 5.860, arka 10.360. Ön pimin orta kulakta tutunması 3.840. Yan kol göbeği – pim kulakları Z boşluğu 0.400.
- **Kablo yuvası** Ø4.5, merkez y 4.65, alt teğet birleşim çizgisinde (2.400). Kablo (≤ Ø4.3) çap boşluğu 0.200, dudak yan payı 0.750, yuva üstü – dış yüz 10.564.

## 10. STEP geri okuma

`261125-016 Oyuncu Faresi Montajı.step` (2 456 443 bayt), AP214 / AUTOMOTIVE_DESIGN.

- **ASCII son işlemi** (`step_ascii.py`): SolidWorks 2024 Türkçe adları üç kodlamayı karıştırarak yazdı (69 ASCII dışı bayt). 52 dizgi ISO 10303-21 `\X2\hhhh\X0\` kaçışına çevrildi. Sonra 0 ASCII dışı bayt; 32 373 satır ve CRLF, varlık ve dizgi sayıları ve dizgi dışındaki her bayt aynı kaldı.
- **Kendi ayrıştırıcımız** (`step_ascii.py dogrula`): 27 857 varlık, çözülemeyen başvuru 0, bozuk kaçış 0.
  - 9 PRODUCT (8 parça + montaj), 9 NEXT_ASSEMBLY_USAGE_OCCURRENCE;
  - 26 MANIFOLD_SOLID_BREP, 26 CLOSED_SHELL, 791 ADVANCED_FACE (Yan Tuş'un iki örneği tek temsil, iki yerleşim);
  - örneklerdeki katı toplamı 27; 8 örnek birim dönüşüm, Yan Tuş-2 (0, 0, 17.78);
  - 26 gövde adı Türkçe karakterleriyle doğru çözülüyor; montaj kutusu y 0.4 … 39.
- **SolidWorks'e geri okuma** (m12, `LoadFile4`): hata 0, montaj belgesi, **9 üst düzey bileşen, 27 gövde** (PCB 19), `GetWhatsWrongCount` 0. Her bileşenin kesin kutusu kaynak montajla birebir; montaj kutusu **x −32.39 … 32, y 0.4 … 39, z −48 … 74 = 64.39 × 38.6 × 122**.
- Başlıkta FILE_NAME yazar ve kuruluş alanları boş.

## 11. STL denetimi

`[SwStl]::SaveStl` ile ikili, mm, ötelemesiz (montaj koordinatı). Kutular `stl_kutu.py` ile ölçüldü, SolidWorks kesin kutusuyla (`Yuzey.KesinKutu`) karşılaştırıldı (m5, m11). Açık kenar ve hacim sütunları yayın hazırlığında Python ile ölçüldü (`STL/` dosyaları üzerinde).

| STL | Üçgen | Kutu (STL) mm | SW kutusundan en büyük fark | Açık kenar ham / 1e-9 mm kaynakla | STL hacmi / SW hacmi mm³ |
|---|---|---|---|---|---|
| 261125-008 Alt Kabuk | 5 506 | 63.978 × 5.150 × 122.000 | 0.011 (arka yay tepesi üçgen köşesine denk gelmiyor) | 40 / 0 | 13 859.7 / 13 864.371 |
| 261125-010 Tekerlek | 4 342 | 23.090 × 21.977 × 21.977 | 0.0004 | 0 / 0 | 2 688.5 / 2 690.788 |
| 261125-011 Yan Tuş (2 adet) | 990 | 15.260 × 11.749 × 14.000 | 0.0010 | 0 / 0 | 708.7 / 708.822 |
| 261125-012 DPI Tuşu | 3 156 | 6.398 × 17.955 × 6.400 | 0.0010 | 0 / 0 | 200.1 / 200.354 |
| 261125-013 Üst Kabuk | 24 164 | 63.999 × 36.600 × 122.000 | 0.0010 | 0 / 0 | 23 424.2 / 23 432.739 |
| 261125-014 Sağ Tuş | 3 974 | 20.134 × 25.271 × 64.453 | 0.0004 | 0 / 0 | 2 249.0 / 2 250.294 |
| 261125-015 Sol Tuş | 4 050 | 20.134 × 25.271 × 64.453 | 0.0004 | 0 / 0 | 2 250.6 / 2 250.279 |

- Bütün kutular ±0.05 içinde; birim mm.
- Alt kabukta simetri düzleminde (x 0) ±0 / 1e-14 mm yinelenen köşeler bit düzeyinde 40 açık kenar gösteriyor; 1e-9 mm kaynakla 0 olur, dilimleyici kendiliğinden birleştirir. Öteki 6 STL bit düzeyinde kapalı. Hiçbir kenar ikiden fazla üçgende değil, dejenere üçgen yok.
- STL hacimleri pozitif (normaller dışa bakıyor) ve SolidWorks hacminden en çok %0.13 farklı (üçgenleme payı).
- PCB Referans için STL yazılmadı (basılmaz).

## 12. Parça hacim ve kutu tablosu

SolidWorks son kayıtları (düzeltme turu 3 sonrası), montaj koordinatında. Malzeme PLA (`HM Malzeme`); SolidWorks malzemesi PET vekil.

| Parça | Hacim mm³ | Kesin kutu x; y; z | Ölçü mm | Denklem |
|---|---|---|---|---|
| 261125-008 Alt Kabuk | 13 864.371 | −32 … 32; 0.4 … 5.55; −48 … 74 | 64 × 5.15 × 122 | – |
| 261125-009 PCB Referans (19 gövde; örtüşmeler iki kez sayılır) | 8 048.078 | −24.892 … 24.892; 5.85 … 23.985; −30.861 … 30.861 | 49.784 × 18.135 × 61.722 | – |
| 261125-010 Tekerlek | 2 690.788 | −9.59 … 13.5; 3.456 … 25.434; −28.682 … −6.704 | 23.09 × 21.98 × 21.98 | 11 |
| 261125-011 Yan Tuş | 708.822 | −32.39 … −17.13; 12.0 … 23.75; −5.793 … 8.207 | 15.26 × 11.75 × 14 | 17 |
| 261125-012 DPI Tuşu | 200.354 | −2.53 … 3.87; 13.345 … 31.3; −5.613 … 0.787 | 6.4 × 17.955 × 6.4 | 5 |
| 261125-013 Üst Kabuk | 23 432.739 | −32 … 32; 2.4 … 39; −48 … 74 | 64 × 36.6 × 122 | 46 |
| 261125-014 Sağ Tuş | 2 250.294 | 7.95 … 28.084; 13.276 … 38.547; −44.453 … 20 | 20.134 × 25.271 × 64.453 | 39 |
| 261125-015 Sol Tuş | 2 250.279 | −28.084 … −7.95; 13.276 … 38.547; −44.453 … 20 | 20.134 × 25.271 × 64.453 | 39 |
| 261125-016 Montaj (9 bileşen, 27 gövde) | – | −32.39 … 32; 0.4 … 39; −48 … 74 | 64.39 × 38.6 × 122 | – |

Dış gövde ara hacimleri (SolidWorks, R7.5): dolu 190 174.75; kabuk Et 2.0 27 882.14; kabuk Et 1.6 22 506.79.

## 13. Parametrik denetimler

Değer `SetSystemValue3` (ya da global değişken) ile değiştirildi, rebuild yapıldı, sonuç ölçüldü, değer geri alındı. Hiçbiri kaydedilmedi; geri alınınca hacimler ilk değere döndü.

| Değişiklik | Parça | Sonuç |
|---|---|---|
| `Strok` 0.9 → 1.0 | Sağ / Sol Tuş | DurY 13.368545 (beklenen 12.445 + 1.0·37/40.063), hacim −0.6527 / −0.6528 (beklenen −0.6528), nub yerinde, tek gövde ✓ |
| `Strok` 0.9 → 1.0 | Yan Tuş | DurYukseklik 1.015799 (beklenen), nub ucu y 13.645'te kaldı, hacim 708.4356 (beklenen) ✓ |
| `Strok` 0.9 → 1.0 | Tekerlek | DurBilezikCap 2.070910 → 1.866329 (beklenen), UcCap 1.6 ✓ |
| `Strok` 0.9 → 1.0 | DPI Tuşu | HalkaYukseklik 0.3 → 0.2, halka altı y 13.445, hacim 199.3199 (beklenen) ✓ |
| `PlungerBosluk` 0.2 → 0.3 | Sağ / Sol Tuş | NubY 13.745, NubBoy 7.405, hacim −0.4909 (beklenen) ✓ |
| `PlungerBosluk` 0.2 → 0.3 | Tekerlek | UcCap 1.4, bilezik 2.070712 ✓ |
| `PlungerBosluk` 0.2 → 0.3 | DPI Tuşu | FlansAltY 13.745, HalkaYukseklik 0.4, SapBoy 16.555, kutu y 13.345 … 31.3 (alt ve üst yerinde) ✓ |
| `TekerEn` 7 → 8 | Tekerlek | TekerSolX 4, kutu x −10.09 … 14.0 (simetrik), DYuzuX 7.64, hatasız ✓ |
| `TekerCap` 22 → 24 | Tekerlek | OlukY 25.845 (oluk derinliği izler) ✓ |
| `UcBoy` 5.2 → 5.5 | Tekerlek | kutu x üstü 13.8; kök radyusu ve bilezik izledi ✓ |
| `OnR` 80 → 82 | Üst Kabuk | PenOnR 79, tek gövde, hatasız ✓ |
| `OnR` 80 → 82 | Sağ / Sol Tuş | TusOnR 78.65, BagIcR 77.85, DilKokR 78.45, DilUcR 79.55, tek gövde ✓ |
| `OnR` 80 → 82 | Alt Kabuk | DisOnR 79.8, IcOnR 78.6, hatasız ✓ |
| `DirekAraX` 45.72 → 46 | Alt Kabuk | DelikAraX 46 (delikler direklerle kayar) ✓ |
| `PimY` 14 → 14.5 | Yan Tuş | PedAltY 18.75, PimDelikY 14.5, tek gövde ✓ |
| `FlansX` 0.67 → 1.67 | DPI Tuşu | kutu x −1.53 … 4.87, hacim aynı ✓ |
| `KartEn` 49.784 → 51.784 | PCB Referans | kart x ±25.892 (iki yana eşit) ✓ |
| `TepeY` 39 → 38 / 39.5 / 40 | Üst Kabuk | Siluet Tekrar Kesimi izledi (kutu y üstü = TepeY), **ama Sırt Radyusu R7.5 ve Üst Kenar Radyusları R6 kurulamadı (hata 12 / 13)**; nominalde hatasız. Açık nokta |

## 14. Bağımsız denetim ve düzeltme turu 3

Bağımsız montaj denetimi (`SW/betikler/Denetim Montaj/`) düzeltmeden önce şunları buldu:
- yan tuş durunda plunger'ın en çok basılan kenarında 0.791 (sınır 0.75);
- orta tıkta 0.778;
- sol tuş ile yan tuş 1 birlikte tam basılıyken 0.0001 mm³ kesişim.

Düzeltme turu 3'te yapılanlar ve sonraki ölçümler:

| Parça | Değişiklik | Sonra |
|---|---|---|
| Yan Tuş | durdurucu yüksekliği denkleme bağlandı (`KenarEk` 0.044), DurYukseklik 1.050394 → 1.080106; kabuk içinde kalan 1.2 × 0.6 Sol Tuş Boşluk Pahı | basılma 0.7441 / 0.6066; sol tuş ↔ yan tuş 1 ikisi basılı 0.457 |
| Tekerlek | dur bileziği Ø2.0 → Ø2.070910 (denklem) | basılma 0.7405 / 0.613 |
| DPI Tuşu | yalnız denklemler (geometri aynı) | 0.700 |
| Üst Kabuk | menteşe pim deliği kör 12.0 → 11.6 (118° uç konisi kulak 2 dış yüzünü ≈ Ø0.14 deliyordu); arka insert deliği kör 4.0 → 3.5 | uç konisi eti 0.359; kule tepesi eti 0.339 → 0.839 |
| Sağ / Sol Tuş | Delik Sihirbazı boyutu ISO tablosundaki `Ø2.0` (geometri aynı) | – |
| Montaj | güncellendi, uç konumlar ölçüldü, STL ve STEP yeniden dışa aktarıldı, STEP ASCII'ye çevrildi | §2, §3, §10, §11 |
