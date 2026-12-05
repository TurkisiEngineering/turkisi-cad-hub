# 261125-014 Sağ Tuş: parça notu (2026-11-26)

**Durum: TAMAM.** Dosya: `C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\261125-014 Sağ Tuş.SLDPRT` (Adet 1).
Kaynak: şartname §4 (sürüm 3.1), `olculer.json` `tus`, lider yanıtları S1, S6, S10, S13, S14, S16. Sol tuş (261125-015) aynı betiklerle `-Taraf Sol` ile kuruldu (`..\Sol Tuş\notlar.md`).

## Unsur ağacı (hepsi hata 0)

| # | Unsur / taslak | Ne yapar |
|---|---|---|
| T0 (klasör "Dış Gövde") | Ayrım Düzlemi, Gövde Kütüğü Taslağı → Gövde Kütüğü, Yan Siluet Taslağı → Yan Siluet Kesimi, Kesit Taslağı → Kesit Kesimi, Sırt Radyusu R7.5, Üst Kenar Radyusları R6, Kabuk | `Dis-Govde -Et 1.6 -EtDegisken 'TusEt'` (Üst Kabuk ile birebir aynı dış yüzey; `"KabukEt@Kabuk" = "TusEt"`) |
| T1 | Nub Düzlemi, Nub Taslağı → Nub | Üst + 13.645 (= 13.445 + PlungerBosluk); Ø2.5 (19.05; −22.063); kör yukarı → y 21.15 (plakaya gömülür) |
| T2 | Durdurucu Düzlemi, Strok Durdurucu Taslağı → Strok Durdurucu | Üst + 13.276191 (= 12.445 + Strok·37/40.063); Ø3.0 (19.05; −17.5); kör yukarı → y 22.25 |
| T3 | Menteşe Kulağı İç / Dış Düzlemi, … Taslağı → Menteşe Kulağı İç / Dış | Sağ + 11.3 / 17.2; dikdörtgen z 16 … 20, y 31 … 37.3; kör 2.0 (+X) |
| T4 | Menteşe Deliği Ø2.0 (Delik Sihirbazı; Konumları, Profili) | iç kulağın x 11.3 yüzü, eksen (y 33, z 18), basit Ø2.0, kör 7.9 (→ x 19.2), uç 118° |
| T7 | Tuş Çizgisi Kesimi Taslağı → Tuş Çizgisi Kesimi | Üst Düzlem, iki ilmek: dış dikdörtgen x ±40, z −55 … 80; iç ilmek tuş çizgisi (ön yay R76.65 ön kontur yayıyla eş merkezli, köşe yayı kontur köşesiyle eş merkezli ve ön yaya teğet → R9.65 türer, yan doğru kontur yanına paralel ve köşeye teğet, iç kenar x 7.95, arka z 20); iki yön tümünden |
| T6 | Üst Dur Düzlemi, Üst Dur Bağı Taslağı → Üst Dur Bağı | Üst + 14.77; halka dilimi R75.85 … 76.45 (ön yayla eş merkezli), x 13 … 19; kör 3.93 yukarı (→ y 18.7; plaka iç yüzü bu bölgede y 17.6 … 18.0, gömülme 0.7 … 1.1) |
| T5 | Üst Dur Dili Taslağı → Üst Dur Dili | aynı düzlem; halka dilimi R76.45 … 77.55, x 13 … 19; kör 1.0 (y 14.77 → 15.77); ucu tuş çizgisinin 0.9 dışında (kabuk ön bandının 0.55 altına girer) |

Ağaç sırası: T0, T1, T2, T3, T4, T7, T6, T5 (şartname: T7 dil/bağdan önce; dil/bağ sırası aşağıda "Kuraldan sapmalar").

## Ölçüler

| Ad | Değer | Yer | Neyi sürer |
|---|---|---|---|
| NubY | 13.645 (= 13.445 + "PlungerBosluk") | Nub Düzlemi | nub ucu plunger'ın 0.2 üstünde |
| NubCap, NubX, NubZ | 2.5, 19.05, 22.063 | Nub Taslağı | |
| NubBoy | 7.505 (= 21.15 − NubY) | Nub | nub üstü y 21.15'te sabit |
| DurY | 13.276191 (= 12.445 + "Strok"·(PimZ + DurZ + DurCap/2)/(PimZ + NubZ)) | Durdurucu Düzlemi | nub 0.9 inince durdurucu SW gövdesine (12.445) oturur |
| DurCap, DurX, DurZ | 3.0, 19.05 (= NubX), 17.5 | Strok Durdurucu Taslağı | |
| DurBoy | 8.973809 (= 22.25 − DurY) | Strok Durdurucu | üst y 22.25 sabit |
| KulakX | 11.3 / 17.2 | Menteşe Kulağı İç / Dış Düzlemi | kulak konumları |
| KulakOnZ, KulakArkaZ, KulakAltY, KulakUstY | 16, 20, 31, 37.3 (Dış = İç, denklem) | kulak taslakları | |
| KulakKalinlik | 2 (Dış = İç) | kulak unsurları | |
| PimY, PimZ | 33, 18 | Menteşe Deliği Ø2.0 Konumları | menteşe ekseni (sürüm 3.1) |
| TusOnR | 76.65 (= "OnR" − "TusOfset") | Tuş Çizgisi Kesimi Taslağı | ön yay; köşe yayı ve yan doğru teğetlikten izler |
| TusIcX, TusArkaZ | 7.95, 20 | aynı | iç kenar, arka kenar |
| KesimX, KesimOnZ, KesimArkaZ | 40, 55, 80 | aynı (dış ilmek) | gövdenin tamamını kuşatır |
| DilY | 14.77 | Üst Dur Düzlemi | dil/bağ alt yüzü |
| BagIcR, BagDisR | 75.85 (= OnR − 4.15), 76.45 (= OnR − 3.55) | Üst Dur Bağı Taslağı | |
| BagIcX, BagDisX | 13, 19 | aynı | |
| BagBoy | 3.93 | Üst Dur Bağı | |
| DilKokR, DilUcR | 76.45 (= BagDisR), 77.55 (= OnR − 2.45) | Üst Dur Dili Taslağı | |
| DilIcX, DilDisX | 13, 19 (= Bag…X) | aynı | |
| DilKalinlik | 1.0 | Üst Dur Dili | |

Denklemler: Dis-Govde'nin 22'si (18 global + 4 bağ) + tuşun 17'si = 39.

## Tasarım amacı ve test (tus3, kapat-aç sonrası)

- `Strok` 0.9 → 1.0: DurY 13.368545 (beklenen 12.445 + 37/40.063), DurBoy 8.8815, nub yerinde; hacim farkı −0.6527 (beklenen −π·1.5²·0.092355 = −0.6528); tek gövde, hatasız; geri alındı. ✓
- `PlungerBosluk` 0.2 → 0.3: NubY 13.745, NubBoy 7.405, hacim farkı −0.4909 (beklenen −0.4909); geri alındı. ✓
- `OnR` 80 → 82: TusOnR 78.65, BagIcR 77.85, DilKokR 78.45, DilUcR 79.55; tek gövde, hatasız; geri alındı (hacim aynı). ✓
- Siluet ölçüleri (TepeY) denenmedi: Dış Gövde'de DG6/DG7 TepeY değişince kurulamıyor (Üst Kabuk açık sorunu; ust_kabuk\notlar.md §7).

## Kuraldan sapmalar

- **İSTİSNA 3** (lider S10): Dış Gövde radyusları kabuktan önce (ortak fonksiyon).
- **T7 dış ilmek** şartnamede "x 5 … 35, z −55 … 25". Bu dikdörtgen gövdenin dikdörtgen dışında kalan kısmını (sol yarı ve arka) kesmez, ayrı gövdeler olarak bırakırdı; şartnamenin beklenen kutusu (x 7.95 … ≈28) yalnız plakayı ister. Dış ilmek gövdeyi tümden kuşatan x ±40, z −55 … 80 yapıldı (geometri amacı aynı, tek gövde). Lidere bildirilecek şartname düzeltmesi.
- **T6/T5 sırası:** şartname T5 (dil) → T6 (bağ). Dil plakaya değmez (yalnız bağa değer); önce kurulursa ara adımda ikinci gövde oluşurdu. Önce bağ, sonra dil kuruldu; son geometri aynı.
- **T4 kör 7.9** (tümünden değil): delik iki kulağı boydan boya geçer, ama eksen hattı x ≈ 26'da plaka derisini (y 32.8 … 34.4) delerdi; şartname §12 madde 4'teki U10 gerekçesi. Uç konisi (x 19.2 … 19.8) havada kalır.
- ~~Delik Sihirbazı adı 'Ø2' ISO tablosunda yok (Clearance2 uyarısı "TABLO DIŞI AD")~~ → düzeltme turu 3'te ISO matkap tablosundaki `Ø2.0` yapıldı (aşağıdaki revizyon notu); delik çapı 2.0 (Tanım: HoleDiameter 2, HoleDepth 7.9, tip 22).
- Kulak, pim ve dil ölçüleri için global değişken yok (şartname §0.2'de tanımlı değil); kubbe değişirse `olcu_uret.py` değerleri elle güncellenir. Nub/durdurucu sabitleri 13.445 (plunger üstü), 12.445 (SW gövde üstü), 21.15 / 22.25 (gömülme seviyeleri) denklemde sayıdır.

## Kontrol değerleri

Hacim adımları (SW / beklenen `tus_beklenen.json`, analitik kubbe Et 1.6): T0 22 506.787 (22 506.79) · Nub +33.131 (+33.095) · Strok Durdurucu +57.800 (+57.845) · Menteşe Kulağı İç +44.311 (+44.310) · Dış +44.245 (+44.274) · Menteşe Deliği −12.567 (−12.566 = π·1²·4) · Tuş Çizgisi Kesimi → 2 232.178 (2 225.507; plaka 2 058.5 + ek gövdeler) · Üst Dur Bağı +11.367 (+11.382) · Üst Dur Dili +6.749 (+6.752).

- **Son hacim 2 250.294 mm³**; kesin kutu **x 7.95 … 28.084, y 13.276 … 38.547, z −44.453 … 20 (20.134 × 25.271 × 64.453)**; tek gövde ('Sağ Tuş', S16); 55 yüz.
- Şartname beklenen kutu "x 7.95 … ≈28.0, y 13.276 … 39.0, z ≈ −44.6 … 20.0": y üstü 38.547 (tuş bölgesi z ≤ 20; tepe y 39 z 26'da, bölge dışında), z alt −44.453 (dil ucu R77.55, x 13).
- Kütle 3.195 g (SW vekil PET); PLA (≈1.24 g/cm³) ile ≈ 2.79 g.
- Özellikler (dosya): HM Malzeme = PLA, Adet = 1, Boyut = 20,1x25,3x64,5, Revizyon = 0; konfigürasyon Tanım = "Fare sağ ana tuşu (kabukla aynı dış yüzey; menteşe kulakları, nub, strok durdurucu, üst dur dili), 3B baskı". SW malzemesi `solidworks materials|PET|247`.
- Ofset düzlemleri gizli (6: Ayrım, Nub, Durdurucu, Menteşe Kulağı İç / Dış, Üst Dur).
- KAYIT TAMAM, 417 317 bayt, katı gövde 1.

`[Kontrol]::Rapor3($doc, $false, $true)` (tus3):

```
KONTROL: sorun bulunmadı
Rebuild hatası olan unsurlar: yok
Varsayılan adlı unsur/taslak (anlamlı ad ver): yok
Tam tanımlı olmayan taslaklar: yok
Adsız ölçüler (D1 gibi): yok
Delik verisi (unsurlar.md, Delik Sihirbazı): yok
Katı gövde sayısı: 1
Hacim: 2250,294 mm³   Kütle: 0,003 kg
Kesin dış ölçüler: 20,134 x 25,271 x 64,453 mm  (min 7,95,13,28,-44,45; Body2.GetExtremePoint)
Malzeme: solidworks materials|PET|247
Özellikler (dosya): Boyut = 20,1x25,3x64,5; Adet = 1; HM Malzeme = PLA
Delik Sihirbazı alt taslağı varsayılan adlı (Delik.Name2): yok
Boyut (cam/plastik, dosya): '20,1x25,3x64,5' = kesin dış kutu 20,13 x 25,27 x 64,45 mm (en büyük fark 0,05 mm)
```
(Rapordaki "Kaydedilmemiş değişiklik: VAR" rapordan önceki durumdur; rapordan sonra kaydedildi.)

Ekran görüntüleri (scratchpad): `sag_tus_izometrik.png`, `sag_tus_alt.png`.

## Kanıtsız / açık

- Üst dur diliyle takma (tuş burnu dil altına sokulup döndürülerek indirilir) montajda hareketle sınanmadı.
- Kulak ve bağ gömülmesi tessellation ile ölçüldü (kulak üstü 37.3; plaka iç yüzü z 16 … 20'de y 36.08 … 36.93, dış yüz 37.73 … 38.55); tuş–kabuk kulak boşlukları montajda `GetInterferences` ile doğrulanmalı.
- `Strok` 0.9 gerçek D2F ölçülünce kesinleşir (S1); tek global değişkenden değişir (test edildi).

## Betikler (bu klasör; Sol Tuş aynı betiklerle `-Taraf Sol`)

- `tus_beklenen.py` → `tus_beklenen.json`: unsur başına beklenen hacim, kutu (analitik kubbe; ~5 dk). İlk sürümde T6 bölge z aralığı dardı (−42'de kırpılıyordu, ham hacim 11.9 yerine 14.5); düzeltildi.
- `tus_yardim.ps1`: taraf sabitleri ($script:S), tasarım sabitleri, `TUS-Ac` (tam yol eşlemesi), `TUS-Hata-Kapat`, `Kontur-Adlari`, `Kutu-Denetle`, `Yon-Denetle`; Alt Kabuk `yardim.ps1`'i yükler.
- `tus1_govde.ps1` (T0–T4 + kod + kayıt), `tus2_kesim.ps1` (T7, T6, T5 + kayıt), `tus3_teslim.ps1` (kapat-aç, denklemler, gövde adı, testler, özellikler, düzlem gizleme, Rapor3, kayıt, ekran görüntüsü, kapat). Günlükler `sag_tus1.log` … `sag_tus3.log` (ilk tus2 koşusu T6 beklenen hacim hatasıyla kayıtsız kapatıldı; ikinci koşu geçti).
- `tani_yuzey_y.ps1`: salt okunur tanı; verilen (x, z) düşeylerinde yüz y değerleri (GetTessTriangles + barisentrik; `GetClosestPointOn` eğri yüzde düşey noktayı vermiyor).
- `tus4_duzeltme3.ps1` (`-Taraf Sag|Sol`): düzeltme turu 3, Delik Sihirbazı boyutu `Ø2` → `Ø2.0`; günlükler `sag_tus4.log`, `..\Sol Tuş\sol_tus4.log`.

## Revizyon notu (2026-11-26, düzeltme turu 3)

Görev B madde 4–5 (lider). **Revizyon özelliği 0 kaldı** (henüz teslim edilmedi). Şartname sürüm 3.2.

- **T4 Menteşe Deliği Ø2.0:** Delik Sihirbazı boyutu tablo dışı `Ø2` → ISO matkap boyutları tablosundaki **`Ø2.0`**. Yol: `GetDefinition` → `AccessSelections` → `ChangeStandard(8, 143, 'Ø2.0')` (True) → `HoleDepth` 7.9 / `HoleDiameter` 2.0 emniyet için yeniden yazıldı → `ModifyDefinition` (True). `FastenerSize` doğrudan yazılamaz (salt okunur; KorDelik sina_k3 A6).
- Tanım önce/sonra: tip 22, FastenerType2 143, Standard2 8, Ø2 kör 7.9, uç 118°; yalnız `FastenerSize` `Ø2` → `Ø2.0`. Unsur ve alt taslak adları değişmedi (`Menteşe Deliği Ø2.0`, `… Konumları`, `… Profili`).
- Kontrol: hacim **2 250.294** (fark 0), kesin kutu **x 7.95 … 28.084, y 13.276 … 38.547, z −44.453 … 20** (değişmedi → `Boyut` 20,1x25,3x64,5 aynı); GetErrorCode2 hatalı/uyarılı unsur yok; `Rapor3`: **KONTROL: sorun bulunmadı**; KAYIT TAMAM; diskten yeniden açılınca `FastenerSize` `Ø2.0`, kör 7.9 (`ust_kabuk\uk8_dogrula.log`).
- **Pim tutarlılığı (Üst Kabuk U10 değişikliği):** kabuk deliği kör 12.0 → 11.6, pim 12.0 → **11.5** (x 9 → 20.5). Tuş deliği x 11.3 → 19.2 (uç x 19.80 havada); pim iki tuş kulağını da geçer, kabuk kulak 2'de 1.0 tutunur. Tuş geometrisi değişmedi.
- **Şartname eşitlendi (sürüm 3.2):** T7 dış ilmek x ±40, z −55 … 80 ve ağaç sırası T7 → T6 (bağ) → T5 (dil) lider onaylı (gerekçe geometrik) olarak şartnameye işlendi; "Kuraldan sapmalar"daki iki madde artık şartnameyle aynı. Beklenen kutu şartnamede y 13.276 … 38.547, z −44.453 … 20. Dinlenme: SW montajında dil–bant boşluğu 0.071 → nub boşluğu ≈ 0.245 (analitik 0.05 / 0.224).
