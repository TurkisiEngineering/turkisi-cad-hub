# DIY oyuncu faresi: tasarım şartnamesi (SolidWorks modelleme için)

**Sürüm 3.2 (düzeltme turu 3: modelle eşitleme)** · Tarih 2026-11-26. Sürüm 3: tasarım alt ajanı (SolidWorks'e dokunulmadı); sürüm 3.1: Grup A (Dış Gövde + Üst Kabuk) ajanı; sürüm 3.2: Görev B ajanı (Üst Kabuk ve tuş küçük düzeltmeleri, SW'de uygulandı).
Sürüm 2: 2026-11-26 (denetim sonrası). Sürüm 1: 2026-11-25. Denetçi bulguları ve kararlar: `denetim_yanitlari.md`; lider yanıtları: `lider_yanitlari.md`.

## Sürüm 3.2 değişiklik özeti (düzeltme turu 3, Görev B)

SW'de uygulandı ve ölçüldü (`03 Betikler\ust_kabuk\uk8.log`, `Sağ Tuş\sag_tus4.log`, `Sol Tuş\sol_tus4.log`; kalıcılık `ust_kabuk\uk8_dogrula.log`). `olcu_uret.py` / `denetle.py` güncellendi ve yeniden çalıştırıldı: **266 denetim, 266 GEÇTİ, 0 KALDI** (5 yeni satır).

| Konu | Sürüm 3.1 | Sürüm 3.2 | Etkilenen |
|---|---|---|---|
| U10 menteşe pim deliği | Ø1.8 kör 12.0 (omuz x 21.0); 118° uç konisinin ucu x 21.541, kulak 2 dış yüzünü (x 21.5) deliyordu (≈ Ø0.14 açıklık) | **kör 11.6** (omuz x 20.6, uç x 21.141); uç ile kulak 2 dış yüzü arası et **0.359** (≥ 0.3; eksenden 0.02 kaymış ışınla 0.371) | §2 U10, U18 aynası |
| Menteşe pimi | Ø1.75 × 12.0 (x 9 → 21.0); kulak 2'de tutunma 1.5 | **Ø1.75 × 11.5** (x 9 → 20.5); omuza 0.1; kulak 2'de tutunma **1.0** (eşik 1.2 → 1.0, lider onayına); kulak 1'de 2.0; takma yolu boşluğu 6.5 | §4 Pim, §11, `denetle.py` |
| U9 arka insert delikleri | Ø3.2 kör 4.0 (omuz y 11.445, uç y 12.406); kule tepesi (12.745) eti **0.34** | **Ø3.2 kör 3.5** (omuz y 10.945, uç y 11.906); et **0.839** (≥ 0.8). Unsur adı `Arka Insert Delikleri Ø3.2x3.5`. M2×3 insert boyu + 0.5; M2×10 vida ucu (y 10.4) omuza 0.545. Önerilen 3.6 et 0.739 verirdi (< 0.8); kule yükseltmek arka kulelerdeki çentiklerin (U12, boy 5.3) üstünde ince sarkık bırakırdı | §2 U9, §11 |
| Ön kuleler (aynı ölçüt) | – | Delik geçişli (U9b Ø3.2 × 4 üstten + U9c Ø2.4 alttan, omuz y 12.9): koni ucu Ø2.4 geçişin içinde, delinecek tavan yok (eksen ışını gövdeye değmiyor). Ölçüt uygulanmaz | §2 U9b/U9c |
| Ön kule üst bölümü çentik üstü | – | Aşağı bakan yüz **0.804 mm²** her kulede (y 12.745; x 20.657 … 22.15, z −26.793 … −25.914; en çok 0.88 çıkıntı), D2F gövde üstüne (y 12.445) 0.30. Çentik kule boyunca sürdürülürse insert eti 1.20 → **0.556** (kural 0.8) olurdu → **sürdürülmedi, not** | §2 U4c |
| Tuş Delik Sihirbazı boyutu | tablo dışı `Ø2` | ISO matkap tablosundaki **`Ø2.0`** (`ChangeStandard(8, 143, 'Ø2.0')`); geometri aynı (Ø2.0 kör 7.9, 118°; hacim farkı 0) | §4 T4 |
| §4 T7 dış ilmek | x 5 … 35, z −55 … 25 | **x ±40, z −55 … 80** (gövdeyi tümden kuşatır; dar dikdörtgen sol yarıyı ve arkayı ayrı gövde bırakırdı). Lider onaylı, gerekçe geometrik | §4 T7 |
| Tuş ağaç sırası | T7, T5 (dil), T6 (bağ) | **T7, T6 (bağ), T5 (dil)**: dil plakaya değmez, bağdan önce kurulursa ara adımda ikinci gövde oluşurdu. Lider onaylı | §4, §12 madde 5 |
| Tuş beklenen kutusu | y 13.276 … 39.0, z ≈ −44.6 … 20 | **y 13.276 … 38.547, z −44.453 … 20** (SW kesin kutu; tepe y 39 tuş bölgesi dışında, z alt dil ucu R77.55 / x 13) | §4 |
| Üst dur dili (SW montajı) | dil boşluğu 0.05 → dinlenme nub 0.224 (analitik) | SW montajında dil–bant boşluğu **0.071** → dinlenme nub boşluğu **≈ 0.245** | §4, §14 |
| Üst Kabuk hacmi | 23 422.661 mm³ | **23 432.739 mm³** (U10 +2.035, U9 +8.043); kesin kutu 64 × 36.6 × 122 (değişmedi) | §2 |

Revizyon özelliği 0 kaldı (henüz teslim edilmedi). Montaj (`261125-016`) ve STL/STEP dışa aktarımları bu turda yenilenmedi.

## Sürüm 3.1 değişiklik özeti (lider S13, S14)

DG6 Sırt Radyusu R12/R10/R8 SolidWorks'te iki sırada da kurulamadı (`FeatureFillet3` unsur üretmiyor; kardeş proje bağımsız doğruladı). Lider S13 kararıyla **`SirtR` = 7.5, teğet yayılım kapalı** (`FeatureFillet3` seçenek 194) denendi ve kuruldu. `olcu_uret.py` (`R_sirt` 7.5) ve `denetle.py` yeniden çalıştırıldı (`kubbe_geo.R12Tam` → genel `SirtTam`, R = json `R_sirt`). Denetim: **261 denetim, 261 GEÇTİ, 0 KALDI**.

| Konu | Sürüm 3 | Sürüm 3.1 | Etkilenen |
|---|---|---|---|
| DG6 | Sırt Radyusu R12 [kanıtsız], "beklenen 2 kenar" | **Sırt Radyusu R7.5** [kanıtlı], teğet yayılım kapalı (194); seçim ölçütü **10 kenar / 2 zincir** (lider S14: yüz sınırlarında bölünme) | §1 |
| Menteşe ekseni | y 32.7 | **y 33.0** | U10, §4 T4, menteşe tuş/kabuk kulakları |
| Kabuk menteşe kulakları | ön parça y 30.7 … 34.5; arka parça üst 37.75 / 36.9 | ön parça **y 31.0 … 34.8**; arka parça **y 31.0 …** üst **37.75 / 37.1** | U8 |
| Tuş menteşe kulakları | y 30.7 … 37.3 / 37.15 | **y 31.0 … 37.3 / 37.3** | §4 T3 |
| Beklenen hacim (Dış Gövde) | dolu ≈ 190 200; kabuk 2.0 ≈ 27 900; 1.6 ≈ 22 500 (analitik) | SW: dolu **190 174.75**; kabuk 2.0 **27 882.14**; 1.6 **22 506.79** (kardeş proje aynı geometri) | §1, §12 |
| Denetim değerleri | kabuk kulağı 2 ön parça – tuş altı 0.601; tuş kulağı 2 üst – dış yüz 0.425 | **0.622**; **0.424** (tam R7.5 eşi) | §14 |
| Üst Kabuk (SW, 261125-013) | – | U9/U9b unsur adı `Ø3.2x4` (Latin x; Kontrol); askı oluğu giriş pahı ayrı pah unsuru olarak ağacın sonunda; son hacim 23 422.66 mm³, kesin kutu 64 × 36.6 × 122 | §2 |

Bilinen durum (kabul): R7.5'in ön ucu, kenar uçlarının duvara ulaştığı yerde duvar–siluet kenarı boyunca **z −32.6 … −13.4** arasında dar bir radyus şeridi verir (her yanda ≈ 52 mm²; R7'de de aynı topoloji, teğet yayılımı kapatmak değiştirmez). Görsel (zebra) denetim önerilir.

## Sürüm 3 değişiklik özeti

Lider yanıtları S1–S12 (`lider_yanitlari.md`) uygulandı. Denetim: **261 denetim, 261 GEÇTİ, 0 KALDI**; açık lider sorusu yok.

| # | Konu | Sürüm 2 | Sürüm 3 | Etkilenen |
|---|---|---|---|---|
| S1 | `Strok` (nub/uç inişi) | 1.2 (plunger 1.0 basılıyordu, OT 0.75 aşılıyordu) | **0.9** = 0.2 boşluk + 0.5 PT + 0.2 OT; durda basılma 0.70 | §0.2, §4 T2 (alt y 13.276), §6 Y6 (alt y 13.095), U16 (pencere üstü 24.855) |
| S1 | Orta tık durdurucusu | uç ucu (Ø1.6, x 13.5) SW3 gövdesine oturuyordu (plunger hizasında iniş 1.087) | uç ucunda **Orta Tık Dur Bileziği Ø2.0 × 0.3** (x 13.2 … 13.5); plunger hizasında iniş 0.906, basılma 0.706 | §5 aks profili |
| S1 | DPI durdurucusu | flanş altı gövdeye 1.2 (plunger 1.0 çıkık olduğundan 0.9'a inemez) | flanş altında **Dur Halkası** Ø5.4 / Ø4.0 × 0.3 (alt y 13.345, gövdeye 0.9) | §7 D1b |
| S2 | Sol-arka kule çentiği | USB/Dupont payı 0.3, insert eti 0.45 | pay **0.15** (çentik x ≥ −20.46), insert eti **0.60**; denetim eşiği ≥ 0.55 "lider sapması S2" | §2 U12, §12 |
| S3 | Kablo çıkışı | merkez y 2.4, üst + alt kabukta yarım daire | merkez **y 4.65** (alt teğet birleşim çizgisinde); **yalnız üst kabukta yarım-açık yuva**; alt kabuktan kablo kesimi (A8) kalktı, dudak boşluğu (A9) kaldı | §2 U17, §3 |
| S4 | Lens penceresi | cep mi pencere mi sorusu | **tümünden pencere 21.4 × 19.1** (lens karttan asılı); doğrulanmadı | §3 A6 |
| S5–S12 | vidalar, pim Ø1.8, saplama, orta tık ucu, yan tuş konumu, İSTİSNA 3 / SAPMA 1, DG6 yedek sırası, yan tuş dayanağı | onay bekliyordu | **onaylandı** (S9: avuç/pençe varsayımı; raporda kullanıcıya sorulacak) | ilgili bölümler |
| – | Denetim | 243 / 238 GEÇTİ / 5 KALDI [S#] | 261 / 261 / 0; "OP ±0.3 en kötü" satırı S1 ile birlikte sağlanamaz → RİSK (BİLGİ) satırına alındı, yerine "OT payı 0.2" denetlenir | §14 |

## Sürüm 2 değişiklik özeti (geçmiş)

| Konu | Sürüm 1 | Sürüm 2 | Bulgu |
|---|---|---|---|
| Tekerlek saplaması | Ø3.5, göbeğe 6.0 sokma, eksenel dayanak yok | **Ø3.40, 2.2 sokma, uçta 0.3 pah**; −X için **Göbek Dayama Omzu Ø5.0**, +X için **Sağ Dayama Omzu Ø4.2**, iki yönde 0.25 boşluk | B1, B2, B3 |
| Tekerlek takma | yol yoktu (6.0 sokma, çentik 2.85 izin veriyor) | tekerlek +X'e 2.4 kaydırılıp çentiğe indirilir, −X'e itilir (çentikte 0.45 pay) | B1 |
| Orta tık kinematiği | aks paralel öteleniyor sayılmıştı | dönme merkezi göbekte (x −8.49); durda gereken eğilme 0.055 rad, izin verilen 0.087 rad (×1.59); uç ucu x 13.5'e uzadı, kökte R0.4 | B2, B4 |
| Askı oluğu | 3.2 genişlik, tepe aksın 0.1 üstünde | **3.4** (yan başına 0.2), tepe aksın 0.05 üstünde (üst dur), giriş pahı 0.5 | B2, FDM |
| Tekerlek – taban | yalnız dinlenmede 1.045 | alt kabukta **Tekerlek Cebi** 9 × 9 × 0.6: tam tıkta 0.89 | orta tık boşluğu |
| Ana tuş üst dur | yoktu (ön uç 3.8 kalkabiliyordu) | **Üst Dur Dili + Bağı** (T6, T7): ön kenarda kabuk bandının 0.55 altına girer; dinlenme = dura dayalı konum | B5 |
| Yan tuş dinlenme | ağırlık kolu ters çeviriyordu | **pencere alt kenarı = dinlenme dayanağı** (ped alt yüzü oturur, boşluk 0) | B6 |
| Yan tuş pedi | çıkıntı 1.25 / 0.78, ped merkezi önden 53.2 / 71.0 | çıkıntı **1.45 / 0.99** (ped 0.2 dışa), ped **4 mm öne** (önden 49.2 / 67.0) | ergonomi |
| Yan tuş durdurucu | x −22.5…−21.0 (D2F kenarına 0.41) | **x −22.0…−20.5** (0.91) | B6 |
| Yan pim | tek pim 32.7, itme yolu yok | **iki pim 16.34**, orta kulakta uç uca; ön pim önden, arka pim arkadan | B9 |
| Menteşe pimi | 12.5, kör delik kulak dış yüzünde bitiyordu | **12.0**, delik dibi kulak 2 içinde (0.5 et) | B9 |
| Ön insert kuleleri | insert çentikli bölümde (et 0.36–0.41) | **insert D2F üstünde**, üstten basılır (y 12.9…16.9); alt bölüm Ø2.4 vida geçişi (et 0.96); vida **M2×16**; ağ z eni 3.0 → 4.0 | B10 |
| Kart yüksekliği ayarı | yoktu | direk 0.3 kısa + **DIN 433 M2 pul 0.3** (±0.3 ayar) | lens zinciri |
| Menteşe kulakları | tuş kulağı 2 üst 37.25, kabuk ön parça üst 34.7 | **37.15** ve **34.5** (tam R12 eşiyle denetlendi) | A2 |
| D yüzü | W3 kesimi 3.25 veriyordu | kesim y 15.745 → D 3.0 | B11 |
| SW yolları | DG6 seçim yöntemi yok, DG7 `KapaliKenarSec` | DG6/DG7 **`UnsurlarArasiKenarSec`**; DG6 **kanıtsız**, yedek sırası; U1 tek pencere + **ayna**; U14 ve ofset yaylar **denklemle**; T5 iki ilmekli kesim; U4/U12/Y2 tek kapalı kontur; U16/U17/A8/A9 tümünden | denetçi 2 |
| Denetim | 173/173, statik | **hareket, montaj yolu, OT, dinlenme konumu, 3B dönme, tam R12** denetimleri; lider kararına bağlı satırlar [S#] ile KALDI | denetle.py |

Sürüm 2'de açık kalan lider soruları (S1–S12) sürüm 3'te `lider_yanitlari.md` kararlarıyla kapatıldı.

---

**Bağlayıcı kaynaklar:** `lider_yanitlari.md` (çelişkide geçerli), `lider_tasarim_kararlari.md`, `kararlar.md`.
**Bütün sayılar `olculer.json`'da:** SW çerçevesi, mm. Bu belge her unsur için json alanını da verir.
**Üretici ve denetim betikleri:** `03 Betikler\tasarim\` altında `olcu_uret.py` (ölçüleri hesaplar), `kubbe_geo.py` (kubbe modeli + tam sırt radyusu eşi `SirtTam`), `denetle.py` (boşluk, hareket, montaj yolu denetimi), `gorunus.py` (SVG).
**Denetim sonucu:** `denetim_cikti.txt` (§14).

Etiketler (`sw_arac_zinciri.md`'den):
- **[kanıtlı]**: bu bilgisayarda çalıştığı yazılı.
- **[kanıtlı\*]**: yardımcı kanıtlı, ama bu boyutta denenmedi.
- **[kanıtsız]**: önce küçük deneme parçasında dene. Yanında kanıtlı yedeği verildi.

---

## 0. Ortak kurallar

### 0.1 Çerçeve

Bütün parçalar aynı küresel çerçevede çizilir. Montajda birim dönüşümle eklenir.

| Eksen | Anlamı |
|---|---|
| X | Kullanıcının sağı (+). **Sağ Düzlem (X=0) simetri düzlemidir.** |
| Y | Yukarı. **Üst Düzlem = masa** (Y=0). |
| Z | Arka (+), ön (−). Ön uç Z −48, arka uç Z +74. |

- **PCB dönüşümü:** `xs = xg − 39.370 ; ys = zg + 5.85 ; zs = −(yg + 45.593)`.
- **Kart yükseklikleri:**
  - kart altı y 5.85 (`H_PCB`);
  - bileşen oturma yüzü y 7.445 (`meta.kart_ust_y`): STEP kart gövdesi 1.51 + 0.085 bakır/maske payı.
- **Taslak koordinatları (`meta.taslak_eslemesi`)** **[kanıtsız eşleme]**:
  - Ön Düzlem: (u, v) = (x, y)
  - Üst Düzlem: (u, v) = (x, −z)
  - Sağ Düzlem: (u, v) = (−z, y)

  İlk taslakta tek bir noktayı çiz, model koordinatını geri oku, eşlemeyi doğrula. Json noktaları hep **model** koordinatındadır.

### 0.2 Ortak parametreler

`ortak.ps1` içinde global sabitler; SW'de "Denklemler" global değişkeni olarak:

| Ad | Değer | Ad | Değer |
|---|---|---|---|
| `Et` (üst kabuk) | 2.0 | `TusEt` (tuş plakası) | 1.6 |
| `TusBosluk` | 0.35 | `TekerYarikBosluk` | 0.6 /yan |
| `Kayar` | 0.2 | `PlungerBosluk` | 0.2 |
| `Strok` | **0.9** (lider S1 onaylandı: 0.2 boşluk + 0.5 PT + 0.2 OT; gerçek D2F ölçülünce kesinleşir) | `AyrimY` | 2.4 (birleşim çizgisi = taban üstü) |
| `TabanAltY` | 0.40 | `KartAltY` | 5.85 |
| `KartUstY` | 7.445 | `EksBosluk` | 0.25 (tekerlek eksenel dayanakları) |
| `PenOfset` | 3.0 (kontur → tuş penceresi) | `TusOfset` | = `PenOfset` + `TusBosluk` = 3.35 |
| `PulT` | 0.3 (direk ayar pulu) | `CentikPayUSB` | 0.15 (USB/Dupont çentiği, lider S2) |
| `KabloY` | 4.65 (kablo çıkışı merkezi = `AyrimY` + 4.5/2, lider S3) | `DurBilezikCap` | 2.0 (orta tık dur bileziği, lider S1) |

**Dinlenme konumu kuralı (sürüm 2):** her hareketli parçanın dinlenme konumu bir üst dura (dayanağa) bağlıdır. Tasarım konumu = üst dur konumu; plunger boşluğu 0.2 bu konumda ölçülür. Fare düz dururken parçalar ağırlıkla plunger'a iner (boşluk 0); ters çevrilince üst dura kalkar. Dayanaklar: ana tuşta Üst Dur Dili, yan tuşta pencere alt kenarı, tekerlekte askı oluğu tepesi, DPI'da flanş–tüp altı.

### 0.3 Adlandırma

- Unsur ve taslak adları Türkçedir; taslak adı unsur adıyla uyumlu olur ("Askı" → "Askı Taslağı").
- Ölçü adları ASCII'dir (`OnR`, `KoseR` …).
- Ofset düzlemleri teslimde gizlenir (`BlankRefGeom`).

### 0.4 Her unsurdan sonra

- `GetFeatureCount` önce ve sonra, ayrıca `GetErrorCode2` oku.
- `[Yuzey]::KesinKutu` ile kutu al, hacim al.
- Beklenen kutular bu belgede yazılıdır.
- Kenar seçen her unsurda seçilen kenar sayısını beklenenle karşılaştır; farklıysa unsuru kurma, dur.

---

## 1. "Dış Gövde" ortak fonksiyonu

Fonksiyon `ortak.ps1` içinde: `Dis-Govde -Et <mm> -Onek '<ad öneki>'`.
- Üst Kabuk ve iki tuş aynı fonksiyonu çağırır. Böylece dış yüzeyleri birebir aynıdır.
- Üst Kabuk `-Et 2.0` ile, tuşlar `-Et 1.6` ile çağırır.
- Json alanı: `kubbe`.

**Önce deneme parçası (sürüm 2):** DG1–DG8 önce ayrı bir deneme parçasında kurulur. Kesin kutu, hacim ve `FaceStats` §1 "Beklenen değerler" ile karşılaştırılır. Deneme parçası geçmeden Üst Kabuk ve tuşlara başlanmaz.

**Kuraldan sapma (İSTİSNA 3):** radyuslar (DG6, DG7) kabuktan (DG8) önce gelir. Kabuk iç yüzü dış formu izlemeli (et her yerde 2.0). Kabuk radyussuz gövdeye uygulansa iç köşeler keskin kalır, sonradan dış radyus eti inceltir (90°'de √2·t − 0.414·R ≈ 0.34). Lider onayladı (S10).

| # | Unsur / taslak | Düzlem | Geometri ve adlandırılmış ölçüler | Uç koşulu | Çağrı |
|---|---|---|---|---|---|
| DG1 | **Ayrım Düzlemi** | Üst Düzlem ofset | `AyrimY` = 2.4, yukarı | – | `OffsetPlane` [kanıtlı] |
| DG2 | **Gövde Kütüğü Taslağı** | Ayrım Düzlemi | Aşağıdaki "Kontur" tablosu. 7 eleman, hepsi teğet. Sağ Düzlem izinde yapı çizgisi; sol/sağ eşleri bu çizgiye göre simetri ilişkili. Tam tanımlı. | – | `Create3PointArc` + çizgi + ilişki [kanıtlı] |
| DG3 | **Gövde Kütüğü** | Gövde Kütüğü Taslağı | `KutukBoy` = 47.6 (y 2.4 → 50.0) | kör, yukarı | `[Sw]::Extrude($doc,0,…)` [kanıtlı] |
| DG4 | **Yan Siluet Taslağı** → **Yan Siluet Kesimi** | Sağ Düzlem | Aşağıdaki "Siluet" tablosu. Siluetin üstündeki kapalı bölge. | iki yön tümünden | `[Sw]::CutTwoDir($doc,1,0.01,1,0.01)` [kanıtlı] |
| DG5 | **Kesit Taslağı** → **Kesit Kesimi** | Ön Düzlem | Aşağıdaki "Kesit" tablosu. Kesit eğrisinin üstündeki bölge. | iki yön tümünden | `CutTwoDir` [kanıtlı] |
| DG6 | **Sırt Radyusu R7.5** **[kanıtlı, sürüm 3.1]** | – | Yan Siluet Kesimi yüzü ile Kesit Kesimi yüzlerinin ortak kenarları: sol/sağ iki kenar dizisi, z ≈ −2.1 … 56.4, x ≈ ±19.4 (tepe) … ±30.9 (iki uçta yan duvara ulaşır). `SirtR` = 7.5 (lider S13). Seçim: `[Yuzey]::UnsurlarArasiKenarSec($doc, @('Yan Siluet Kesimi'), @('Kesit Kesimi'), $false)`; beklenen **10 kenar / 2 zincir** (lider S14: kenarlar siluet ve kesit yüz sınırlarında bölünür, her yanda 5). | **teğet yayılım kapalı** | `FeatureFillet3(194, 0.0075, 0, 0, …)` [kanıtlı] |
| DG7 | **Üst Kenar Radyusları R6** | – | Gövde Kütüğü yan duvarlarının üst yüzlerle (siluet, kesit, sırt radyusu) bütün kenarları. Tek unsur. `UstKenarR` = 6. Seçim: `[Yuzey]::UnsurlarArasiKenarSec($doc, @('Gövde Kütüğü'), @('Yan Siluet Kesimi','Kesit Kesimi','Sırt Radyusu R7.5'), $false)` [kanıtlı: yuzey-test 8]; beklenen **16 kenar, 1 zincir** (alt kenar seçilmemeli). | teğet yayılım | `Fillet` [kanıtlı] |
| DG8 | **Kabuk** | – | Açık yüz: y = 2.4 alt düzlem yüzü. `Et` parametresi. İçe. | – | `[Yuzey]::Kabuk($doc,Et,$false,'Kabuk')` [kanıtlı] |

Sürüm 1'deki DG7 seçimi (`KapaliKenarSec`) kullanılmaz: o yardımcı düzlemsel bir yüzün bütün kenarlarını seçer; duvar–üst yüz kenarlarının ortak düzlemsel yüzü yoktur.

Siluet ve kesit taslağında kesimin yönünü denetle: `FeatureCut4` 2. parametresi profilin dışını keser (kanıtlı tuzak). Burada profilin **içi** kesilir.

**DG6 riski ve yedek sırası (sürüm 3; sürüm 3.1'de kapandı).** Sonuç: R12, sıra değişimi, R10 ve R8 kurulmadı; lider S13 ile **R7.5, teğet yayılım kapalı** kuruldu (yedek R7; R7'nin altına inilmez). Kurulan R7.5'te ön uçta duvar–siluet kenarı boyunca z −32.6 … −13.4 dar şerit (bilinen, kabul; R7 ile aynı). Sürüm 3 metni (geçmiş): S∩C kenarı iki ucunda yan duvara ulaşır. Uçlarda R12'nin geri çekilmesi (5.3–7.4) kenarla duvar arasındaki şeritten büyüktür (z −2'de 0.05, z 0'da 1.40, z 55'te 1.94). Kenar geometrik olarak duvara ulaşmak zorundadır: kesit yan yayı duvarda y ≈ 29–30, siluet tepede 39 olduğundan kenar hiçbir parametreyle duvardan uzakta bitemez. Bu yüzden çözüm SW'de denenir:
1. Deneme parçasında DG6'yı R12 ile kur. Hata yoksa `FaceStats` ve kesin kutu ile beklenenle karşılaştır; uçlarda beklenmeyen yüz varsa (2.'ye geç).
2. Sırayı değiştir: önce DG7 R6, sonra R12 (kenar uçları R6 yüzüne çıkar).
3. `SirtR` = 10, sonra 8 (her değişiklikten sonra `olcu_uret.py` ve `denetle.py` yeniden çalıştırılır: menteşe kulakları R12'ye bağlı).
4. Hiçbiri olmazsa dur ve lidere bildir (lider S11 onayladı: R12 → sıra değişimi → R10 → R8 → dur; sapma ajan kararı değildir).

### Kontur (DG2): üstten görünüş, (x, z)

Json alanı: `kubbe.kontur`.

| Eleman | Tanım | Ölçü adı = değer |
|---|---|---|
| Ön yay | Merkez (0, 32.000), R 80. Ön uç (0, −48). | `OnR` = 80, `OnUcZ` = 48 (orijinden ön uca) |
| Köşe yayları | Merkez (±17.048, −32.795), R 13. Ön yaya teğet noktası (±20.356, −45.367). | `KoseR` = 13 |
| Yan doğrular | Köşe teğeti (±30.043, −33.135) → arka yay teğeti (±31.989, 41.162). Simetri eksenine açı 1.5°, öne doğru daralır. | `YanAci` = 1.5° |
| Arka yay | Merkez (0, 42.000), R 32. Arka uç (0, 74). | `ArkaR` = 32, `Boy` = 122 (ön uç → arka uç) |

Tam tanım:
- teğetlik ilişkileri;
- iki yay merkezi yapı çizgisi üzerinde;
- `OnR`, `KoseR`, `ArkaR`, `YanAci`, `OnUcZ`, `Boy`.

Sonuç: en büyük genişlik 63.98 (z ≈ 41), boy 122.

### Siluet (DG4): Sağ Düzlem, (z, y) model koordinatı

Json alanı: `kubbe.siluet.turetilen`.

| Eleman | Tanım | Ölçü adı = değer |
|---|---|---|
| Ön doğru | Pst (−63, 18.451) → T1 (−32.622, 20.575). z −48'de y 19.5. Eğim 4°. | `OnY` = 19.5, `OnEgim` = 4°, `SilBasZ` = 63 (orijinden Pst'ye) |
| İçbükey yay | Merkez (−38.203, 100.380), R 80. T1 → T2 (4.599, 32.793). | `IcR` = 80 |
| Ön sırt yayı | Merkez (26, −1), R 40. T2 → tepe (26, 39). | `OnSirtR` = 40, `TepeZ` = 26, `TepeY` = 39 |
| Arka sırt yayı | Merkez (26, −31), R 70. Tepe → T3 (70.074, 23.383). | `ArkaSirtR` = 70 |
| Son yay | Merkez (60, 10.952), R 16. T3 → T4 (76, 10.952), düşey teğet. | `SonR` = 16, `SonZ` = 76 |
| Kapanış | T4 → (80, 10.952) → (80, 60) → (−63, 60) → Pst | `SilSonZ` = 80, `KapanisY` = 60 |

Bütün yaylar art arda teğettir. İki sırt yayının merkezi z = 26 düşeyindedir (tepede yatay teğet).

### Kesit (DG5): Ön Düzlem, (x, y)

Json alanı: `kubbe.kesit`.

| Eleman | Tanım | Ölçü adı = değer |
|---|---|---|
| Orta yay | Merkez (0, 3.857), R 40.143. Tepe (0, 44). Teğet noktaları (±28.266, 32.361). | `KesitTepe` = 44. R teğetlikten türer, taslakta güdümlü (referans) ölçü. |
| Yan yaylar | Merkez (±17, 21), R 16. Düşey teğet uçları (±33, 21). | `YanR` = 16, `DuseyX` = 33, `DuseyY` = 21 |
| Kapanış | (33, 21) → (33, 60) → (−33, 60) → (−33, 21) | `KesitKapanisY` = 60 (denklem: = `KapanisY`) |

`DuseyX` = 33, kontur yarı genişliğinden (≤ 31.99) büyüktür. Bu yüzden düşey kapanışlar gövdeye değmez.

### Beklenen değerler

- **Kesin kutu:**
  - Kabuktan önce ve sonra x ±31.99 (±0.05), y 2.4 … 39.00, z −48.00 … 74.00.
  - Kabuk dış kutuyu **değiştirmemeli**; değiştiyse kabuk bozuktur → unsuru sil, kaydetme, dur ve sor.
- **Hacim:** §12 "Beklenen hacimler". Analitik modelden yaklaşık; SW değeri ±%4 içinde olmalı.

**Örnek yükseklikler** (x = 0, dış / iç; `kubbe.ornek_yukseklik_x0`):

| z | Dış | İç |
|---|---|---|
| −40 | 20.06 | 18.06 |
| −17.69 (tekerlek) | 23.06 | 20.99 |
| 0 | 30.09 | 27.82 |
| 26 (tepe) | 39.00 | 37.00 |
| 50 | 34.76 | 32.62 |
| 66 | 26.45 | 23.99 |

**Örnek yarı genişlik** (y = 5): z −30 → 30.12; z 0 → 30.91; z 42 → 31.99; z 58 → 27.71.

**Model notu:** analitik kubbe modeli sırt radyusu bölgesinde yüzeyi tam eşinden biraz yüksek gösterir (R12'de 0.2–0.24). Menteşe bölgesindeki denetimler tam eşle (`kubbe_geo.SirtTam`, R = `R_sirt` = 7.5, yuvarlanan topun morfolojik eşi) yapıldı. Diğer radyus bölgelerinde SW değeri modelden ~0.2 sapabilir; kritik boşlukları SW'de `GetInterferences` ile yeniden doğrula.

### Kuraldan sapmalar ve riskler (Dış Gövde)

- R6 kenar radyusu, kesit yan yayının dik bölgesinde 20–30° açılı sığ kenarlarda çalışır.
  - SW radyusu kurmazsa önce `UstKenarR` = 5'i dene.
  - Olmazsa dur ve sor; sapma ajan kararı değildir.
- Sırt radyusu (sürüm 3.1: R7.5): yukarıdaki "DG6 riski ve yedek sırası". Önde (z < −2) kesit siluetin üstünde kalır; orada kenar yoktur, beklenen budur.

---

## 2. Üst Kabuk (`261125-NNN Üst Kabuk`)

Json alanı: `ust_kabuk`.

**Tasarım amacı:**
- Dış gövde tek fonksiyondan gelir; tuşlar aynı yüzeyi paylaşır.
- Kart dört kuleyle yukarıdan sıkılır (kule alt yüzü = `KartUstY`).
- Tuş pencereleri tuş çizgisinin 0.35 dışındadır.
- `Et` değişince bütün kabuk izler; kuleler ve iç unsurlar kart yüksekliğine bağlıdır, kabuğa değil.
- Pencere ve tuş çizgisi yayları denklemle kontura bağlıdır (`PenOnR = OnR − PenOfset`, `PenKoseR = KoseR − PenOfset`, tuşta `TusOfset`).

**Unsur sırası** (§2 kuralı; sapmalar işaretli):

| # | Unsur / taslak | Düzlem | Geometri (json) ve ölçü adları | Uç koşulu / çağrı |
|---|---|---|---|---|
| U0 | Dış Gövde (DG1–DG8), `Et` = 2.0 | – | §1 | – |
| U1 | **Sağ Tuş Penceresi** (Kes-Ekstrüzyon) **[SAPMA 1]** | Üst Düzlem | Yalnız sağ pencere. İç kenar x = 7.6 (`PenIcX`); dış kenar konturun `PenOfset` = 3.0 iç ofseti; ön yay R = `OnR − PenOfset` (77, ön yay ile eş merkezli, denklem); köşe yayı R = `KoseR − PenOfset` (10, eş merkezli, denklem); yan doğru konturun yan doğrusuna paralel, `PenOfset` içeride; arka kenar z = 20.35 (`PenArkaZ`). (`tus_pencereleri`) | iki yön tümünden, `CutTwoDir` [kanıtlı] |
| U1b | **Tuş Penceresi Aynası** **[SAPMA 1]** | Sağ Düzlem | U1 → sol pencere (ONAY 21: karşı duvardaki eş kesim aynayla) | `MirrorFeatures` [kanıtlı] |
| U2 | **Tekerlek Yarığı** (Kes-Ekstrüzyon) **[SAPMA 1]** | Üst Düzlem | Dikdörtgen x ±4.1 (`YarikX` = tekerlek 7/2 + 0.6), z −28.9 … −9.7 (`YarikOnZ`, `YarikArkaZ`). Yarık uçları, kabuk iç ve dış yüzü arasında tekerleğe ≥ 1.0. Simetrik tek kesim (orta çizgide tek açıklık; ayna kuralı karşı duvarlar içindir). (`tekerlek_yarigi`) | iki yön tümünden [kanıtlı] |
| U3 | **Kule Düzlemi** | Üst Düzlem ofset | 7.445 (`KartUstY`) | `OffsetPlane` [kanıtlı] |
| U4 | **Arka Insert Kuleleri** | Kule Düzlemi | 2 kule, merkezler (±22.86, 28.829). Her kule **tek kapalı kontur**: Ø6 dairesi (`KuleCap`) ile dışa doğru bağlantı ağı dikdörtgeninin (z eni 4.0) kırpılmış birleşimi; daire içinde kalan ağ kenarı kırpılır (kesişen kontur bırakılmaz). Ağ: sağ x 22.86 → 30.81, sol −30.81 → −22.86; z 26.829 … 30.829. (`insert_kuleleri[0,1]`) | kör 5.3 yukarı (y 7.445 → 12.745), `ExtrudeEx` [kanıtlı] |
| U4b | **Ön Insert Kuleleri – Alt Bölüm** | Kule Düzlemi | 2 kule, merkezler (±22.86, −28.829), U4 ile aynı kontur kuralı. Ağ: sağ x 22.86 → 29.30, sol −29.30 → −22.86; z −30.829 … −26.829. | kör 5.3 yukarı (→ y 12.745) [kanıtlı] |
| U4c | **Ön Insert Kuleleri – Üst Bölüm** | U4b üst yüzü (y 12.745) | 2 × Ø6 daire (ağsız), aynı merkezler | kör 4.155 yukarı (→ y 16.9) [kanıtlı]. Tam stroktaki tuş iç yüzüne 3B pay 0.54. **Sürüm 3.2:** SW1/SW2 çentiği (U12) yalnız alt bölümde; üst bölüm çentik üstünde 0.804 mm² aşağı bakan yüz bırakır (en çok 0.88 çıkıntı, D2F gövde üstüne 0.30). Çentik sürdürülmez: insert eti 0.556'ya düşerdi; baskıda sarkarsa elle temizlenir |
| U5 | **Askı Düzlemi** + **Askı** | Sağ Düzlem ofset 4.6 (+X) | Dikdörtgen (z −21.193 … −14.193, y 10.6 … 40.0). Üst kısım U14'te dış yüzeyde kırpılır. (`aski`) | kör 2.0 (+X) [kanıtlı] |
| U6 | **DPI Tüp Düzlemi** + **DPI Kılavuz Tüpü** | Üst Düzlem ofset 14.645 | Daire Ø6.4, merkez (0.67, −2.413). Üst kısım U14'te kırpılır. (`dpi`) | kör 25.355 yukarı (→ y 40) [kanıtlı] |
| U7 | **Yan Pim Kulağı Ön / Orta / Arka** (3 unsur) | Sağ Düzlem ofset 24.0 (−X) | Dikdörtgenler (z, y). Ön: z −4.593 … −2.193. Orta: 7.907 … 15.587. Arka: 25.687 … 28.087. Hepsinde y 11.5 … 16.5. (`yan_pim_kulaklari`) | kör −X, sırayla 5.99 / 6.31 / 6.78 (dış uç x −29.99 / −30.31 / −30.78, duvarın içinde) [kanıtlı] |
| U8 | **Menteşe Kulakları** (sağ) **[SAPMA 1: pencereden sonra]** | Sağ Düzlem ofset 9.0 ve 19.5 | Her kulak tek L profil (z, y). Ön parça z 16.0 … 20.55, **y 31.0 … 34.8** (sürüm 3.1). Arka parça z 20.55 … 24.0, y 31.0 … üst. Üst: kulak 1 (x 9.0 … 11.0) 37.75; kulak 2 (x 19.5 … 21.5) **37.1**. (`mentese_kulaklari`) | kör 2.0 (+X), iki unsur [kanıtlı] |
| U9 | **Arka Insert Delikleri Ø3.2x3.5** (Delik Sihirbazı) | Arka kule alt yüzleri (y 7.445) | 2 × Ø3.2, **kör 3.5** (→ omuz y 10.945; 118° uç y 11.906, kule tepesine et 0.839 ≥ 0.8; sürüm 3.2, önce 4.0 / et 0.34) | `[Delik]::Clearance2` özel çap [kanıtlı\*; kör uç koşulu denenmedi]. Yedek: Kes-Ekstrüzyon Ø3.2 kör 3.5 [kanıtlı]. SW: `HoleDepth` + `ModifyDefinition` ile 4.0 → 3.5 (sürüm 3.2) |
| U9b | **Ön Insert Delikleri Ø3.2×4** (Delik Sihirbazı) | Ön kule üst yüzleri (y 16.9) | 2 × Ø3.2, kör 4.0 aşağı (→ y 12.9, omuz) | aynı [kanıtlı\*], yedek aynı |
| U9c | **Ön Vida Geçiş Delikleri Ø2.4** (Delik Sihirbazı) | Ön kule alt yüzleri (y 7.445) | 2 × Ø2.4 geçiş, kör 5.455 (→ y 12.9; insert deliğine açılır) | `Clearance2` Ø2.4 [kanıtlı\*] |
| U10 | **Menteşe Pim Delikleri Ø1.8** (Delik Sihirbazı) | Kulak 1'in x = 9.0 yüzü | Eksen (**y 33.0**, z 18), X'e paralel | **kör 11.6** (sürüm 3.2; x 9.0 → omuz 20.6, 118° uç x 21.141; uç kulak 2 içinde, dış yüze 0.359 et ≥ 0.3. 12.0'da uç dış yüzü deliyordu). Tümünden değil: kör dip pimi tutar, ayrıca x ≈ 28'de kabuk derisini delerdi. [kanıtlı\*] |
| U11 | **Yan Pim Delikleri Ø1.8** (Delik Sihirbazı) | Ön kulağın z = −4.593 yüzü | Eksen (x −26, y 14), Z'ye paralel | kör 32.68 (→ z 28.087, arka kulağın arka yüzü). Tümünden değil: eksen hattı z −37.7 ve z 55.3'te kabuk duvarını deler. [kanıtlı\*] |
| U12 | **Kule Çentikleri** (Kes-Ekstrüzyon) | Kule Düzlemi | Komşu bileşen kutularının 0.2 büyütülmüşü; USB başlığı / Dupont fişte nominal 10.16 × 2.54 gövdeye **0.15** (`CentikPayUSB`, lider S2). Her çentik **tek kapalı kontur** (dikdörtgen, kule dairesinin dışında kalan kısmı kırpılmış). Sol-ön: x ≥ −22.15 ve z ≥ −26.793 (SW1). Sağ-ön: x ≤ 22.15 ve z ≥ −26.793 (SW2). Sol-arka: **x ≥ −20.46 ve z 27.663 … 30.503** (USB1/Dupont), ayrıca x ≥ −23.11 ve z ≤ 26.087 (SW6). Sol-arka kulede insert eti 0.60 (**lider sapması S2**, kural 0.8; insert düşük sıcaklıkta yavaş basılır). (`insert_kuleleri[].centikler`) | kör 5.3 yukarı (yalnız alt bölüm, → y 12.745) [kanıtlı] |
| U13 | **DPI Kılavuz Deliği Ø4.0** (Kes-Ekstrüzyon: kayar yuva, delik değil; kural §4 "yuva → kesim") | Üst Düzlem | Daire Ø4.0, merkez (0.67, −2.413) | iki yön tümünden [kanıtlı] |
| U14 | **Siluet Tekrar Kesimi** | Sağ Düzlem | DG4 ile aynı geometri; **ölçüleri denklemle DG4'e bağlı** (`"OnY@Siluet Tekrar Kesimi Taslağı" = "OnY@Yan Siluet Taslağı"`; `OnEgim`, `IcR`, `OnSirtR`, `TepeZ`, `TepeY`, `ArkaSirtR`, `SonR`, `SonZ`, `SilBasZ`, `SilSonZ`, `KapanisY` aynı biçimde). Askı ve DPI tüpünü dış yüzeyde kırpar. Bu x'lerde dış yüzey = S(z), radyus etkisi yok (denetim: taşma ≤ 0.02). | iki yön tümünden [kanıtlı] |
| U15 | **Askı Oluğu** | Askı Düzlemi | Alttan açık U: genişlik **3.4**, üst yay **R 1.7**, merkez (z −17.693, **y 14.295**) → oluk tepesi y 15.995 = aks üstü + 0.05 (üst dur); iki düşey kenar z −19.393 / −15.993, y 10.0'a iner (askının altından taşar). Giriş ağzında 0.5 × 45° pah (aks alttan girer). | kör 2.0 (+X). Tümünden değil: duvarı deler. [kanıtlı] |
| U16 | **Yan Tuş Pencereleri** | Sağ Düzlem ofset 20.0 (−X) | İki dikdörtgen (z, y): **z −6.143 … 8.557 ve 11.637 … 26.337**; ikisinde **y 18.25 … 24.855** (sürüm 3). Alt kenar = ped alt yüzü: **dinlenme dayanağı** (ped yerçekimiyle buraya oturur; lider S12 onayı). Üst kenar = ped üstü + kalkma 0.755 + 0.35. (`yan_tus_pencereleri`) | **tek yön tümünden (−X)**, `[Sw]::Cut($doc,1,0,ters)` [kanıtlı]. Kesim prizmasında başka iç unsur yok (kulak üstü 16.5 < 18.25). |
| U17 | **Kablo Çıkışı** (yarım-açık yuva, sürüm 3) | Ön Düzlem ofset 60 (+Z) | **Tek kapalı kontur (U):** daire Ø4.5, merkez (x 0, **y 4.65** = `KabloY`) ile dikdörtgen x −2.25 … 2.25, y 2.4 … 4.65'in birleşimi; daire içinde kalan dikdörtgen kenarı kırpılır. Alt teğet birleşim çizgisinde (y 2.4): yuva alttan açık, kablo alt kabuğun düz üst yüzüne yaslanır. Kablo en çok Ø4.3. Yuva üstü (y 6.9) arka duvar dış yüzünün 10.6 altında. (`kablo_cikisi`; lider S3) | **tek yön tümünden (+Z)** [kanıtlı]. Kesim prizmasında iç unsur yok (en yakın 33 mm). |
| U18 | **Menteşe Aynası** | Sağ Düzlem | U8 + U10 → sol tuş kulakları | `MirrorFeatures` [kanıtlı] |
| U19 | **Alt Kenar Pahları 0.4** | – | Ağız yüzünün (y 2.4) iç ve dış kapalı kenarları: fil ayağı payı ve dudağa giriş pahı | `Chamfer` + `[Yuzey]::KapaliKenarSec($doc,0,-1,0,-0.0024,$false)` [kanıtlı]: ağız yüzü düzlemseldir, iç/dış/kablo kenarlarının hepsi seçilir |

**[SAPMA 1] Tuş pencereleri ve tekerlek yarığı ek gövdelerden önce kesilir** (lider onayladı, S10; parça notlarına "Kuraldan sapmalar" olarak yazılır).
- Kural: gövde → ek gövde → delik → kesim.
- Neden: pencere düşey "tümünden" kesimdir. Sonra yapılsa pencere izdüşümündeki iç unsurları da keserdi: ön kuleler (üst y 16.9), menteşe kulaklarının ön parçası (z 16 … 20.55, y 31.0 … 34.8) ve yan pim kulakları (üst y 16.5).
- Kör derinlik çözüm olmaz (sürüm 2'de düzeltilmiş gerekçe): pencere izdüşümündeki en alt iç deri y 16.59'dadır (x 8.0, z −44.6, ön radyus bölgesi). Kör kesim bu derinliğe inmek zorundadır; ön kuleler (16.9) ve menteşe kulağı ön parçası bu seviyenin üstünde kalır ve kesilirdi. Yan pim kulaklarıyla pay yalnız 0.09'dur.

**Beklenen kesin kutu:**
- U0–U4c: x ±31.99, y 2.4 … 39.0, z −48 … 74 (Dış Gövde ile aynı).
- **U5–U13 arası: y üst sınırı 40.0** (askı ve DPI tüpü bilerek y 40'a çekilir; dışa taşma beklenir).
- **U14 başarı ölçütü:** kesin kutu y 2.4 … 39.0'a döner. Dönmezse dur.
- U15–U19: değişmez. Başka bir değişiklikte dur.

**Tasarım amacı testi (U19'dan sonra):** `TepeY` 39 → 40 → rebuild; hata yok, U14 askı ve tüpü yeni yüzeyde kırpar, kutu y üst 40.0. Sonra 39'a geri al. `OnR` 80 → 82 → pencere yayları izler (denklem). Geri al.

**Sürüm 3.1 sonucu (SW):** `OnR` 80 → 82 hatasız (PenOnR 79). `TepeY` 38 / 39.5 / 40'ta U14 izliyor (kutu y üstü TepeY), **ancak DG6 R7.5 ve DG7 R6 kurulamıyor (hata 12/13)**; nominalde hatasız. Açık sorun: siluet ölçüsü değişecekse Dış Gövde yeniden kurulup DG6 yeniden denenmeli.

**Kanıtsız şartlar:**
- Kule ve ağ yan duvara kaynaşır; "gövdeye kadar" kullanılmaz (kör ekstrüzyon, denetimde gömülme ≥ 0.3 ve taşma ≥ 0.4).
- U14'te kesim sınırı mevcut dış yüzle çakışır. SW çakışık yüzde sorun çıkarırsa (hata ya da sıfır kalınlıklı yüz), yedek yol: askı ve tüp üstünü düz yap.
  - Askı: z'de iki parçaya böl (3.5'ar). Her birine `olcu_uret.py` `gomme_ust` ile düz üst hesapla.
  - DPI tüpü düz üstle kaynaşamaz (eğim 3 mm). Burada dur ve sor.
  - Bu yedek denetlenmedi.

---

## 3. Alt Kabuk (`261125-NNN Alt Kabuk`)

Json alanı: `alt_kabuk`.

**Tasarım amacı:**
- Düz taban plakasıdır.
- Alt yüzü masadan 0.40'tadır: PTFE 0.65, cebe 0.25 gömülü.
- Üst yüzü = `AyrimY` 2.4. Bu, lens referans düzlemine (2.4) eşittir; ancak lens penceresi tümünden olduğu için **lens tabana oturmaz**, karttan (kılavuz pimleri) asılı durur. Lens yüksekliği kart yüksekliğine (5.85, tahmin) bağlıdır. Lider S4: tümünden pencere 21.4 × 19.1; cep + 12 × 10 geçiş LM19-LSI çizimiyle doğrulanınca revizyon (raporda "doğrulanmadı").
- **Kablo çıkışı alt kabukta kesim değildir (lider S3):** taban düz kalır; kablo, üst kabuktaki yarım-açık yuvada tabanın üst yüzüne yaslanır. Dudakta yalnız kablo boşluğu (A9) vardır.
- Dört direk + 0.3 pul kartı y 5.85'te taşır; pul çıkarılarak / eklenerek ±0.3 ayar yapılır (araştırma Önerilen #7).
- Kontur, üst kabukla aynı sabitlerden gelir.

| # | Unsur / taslak | Düzlem | Geometri ve ölçü adları | Uç koşulu / çağrı |
|---|---|---|---|---|
| A1 | **Taban Düzlemi** | Üst Düzlem ofset | 0.40 (`TabanAltY`) | `OffsetPlane` [kanıtlı] |
| A2 | **Taban Taslağı** → **Taban Gövdesi** | Taban Düzlemi | DG2 kontur, aynı ölçü adları ve değerler | kör 2.0 yukarı [kanıtlı] |
| A3 | **Dudak** | Taban üst yüzü (y 2.4) | İki kapalı ilmek: konturun 2.2 (`DudakDis` = `Et` + `Kayar`) ve 3.4 (`DudakIc`) iç ofseti. Yaylar konturla eş merkezli: ön R 77.8 / 76.6, köşe R 10.8 / 9.6, arka R 29.8 / 28.6. Yan doğrular paralel. | kör 2.0 yukarı (y 4.4) [kanıtlı]. `Taslak Ofset` kanıtsız; kullanma |
| A4 | **Kart Direkleri** | Taban üst yüzü | 4 daire Ø5.0 (`DirekCap`), (±22.86, ±28.829) | **kör 3.15 yukarı (→ y 5.55)**; üstüne DIN 433 M2 pul 0.3 → kart altı 5.85 [kanıtlı] |
| A5 | **M2 Havşa Delikleri** (Delik Sihirbazı) | Taban alt yüzü (y 0.4) | 4 × M2 havşa başlı geçiş: Ø2.4, havşa Ø4.4 × 90°, derinlik 1.0. Konumlar direk merkezleri. Standart: **ISO 7046-1 / DIN 965 H** (lider S5 onayı). | Tümünden, yukarı. Havşa tipi [kanıtsız]. Yedek: `Clearance2` Ø2.4 tümünden [kanıtlı\*] + ayrı **Havşa Konileri** Kes-Döndür (Ø4.4 → Ø2.4, 1.0 derin) [kanıtlı] |
| A6 | **Lens Penceresi** | Taban alt yüzü | Dikdörtgen 19.1 (x) × 21.4 (z), merkez (0, 10.927) = optik merkez. **Tümünden pencere** (lider S4); boyut LM19-LSI çizimiyle **doğrulanmadı**. | tümünden [kanıtlı] |
| A7 | **Ayak Cepleri** | Taban alt yüzü | Ön ayak 28 × 6, merkez (0, −40). Arka ayak 30 × 6, merkez (0, 62). Lens ayakları 4 × 18, merkez (±14.55, 10.927). | kör 0.25 yukarı [kanıtlı] |
| A9 | **Dudak Kablo Boşluğu** | Ön Düzlem ofset 60 | Dikdörtgen x ±3.0, y 2.4 … 4.4 (yalnız dudak; taban kesilmez). Kabloya yan pay 0.75. | **tek yön tümünden (+Z)** [kanıtlı] |
| A10 | **Tekerlek Cebi** (sürüm 2) | Taban üst yüzü (y 2.4) | Dikdörtgen x ±4.5, z −22.193 … −13.193 (9 × 9), merkez tekerlek altı (eğik tekerleğin sol alt kenarı x −4.11'e kayar) | kör 0.6 aşağı (taban et 1.4) [kanıtlı] |
| A11 | **Lens Penceresi Köşe Radyusları R1** | – | 4 düşey kenar | `Fillet` [kanıtlı] |
| A12 | **Cep Köşe Radyusları R2 / R1** | – | Ayak cepleri 16 düşey kenar R2; tekerlek cebi 4 düşey kenar R1 (iki unsur) | `Fillet` [kanıtlı] |
| A13 | **Alt Kenar Pahı 0.5** | – | Taban alt yüzünün dış kapalı kenarı | `Chamfer` + `KapaliKenarSec` [kanıtlı] |

- **A8 (Kablo Çıkışı Alt) sürüm 3'te kaldırıldı** (lider S3); diğer numaralar değişmedi.
- Beklenen kutu: x ±31.99, **y 0.4 … 5.55**, z −48 … 74 (değişmedi).
- Hacim: sürüm 2 planına göre ≈ +100 mm³ (A8 oluğu tabanda z 60 … 74 boyunca artık kesilmiyor).
- Kural sırası korunur (gövde → ek gövde → delik → kesim → radyus/pah).

---

## 4. Sol Tuş ve Sağ Tuş (`261125-NNN Sağ Tuş`, `… Sol Tuş`)

Json alanı: `tus`.

**Tasarım amacı:**
- Dış yüz kabukla aynıdır (Dış Gövde, `Et` = 1.6).
- Plaka kenarı pencereden her yerde 0.35 içeridedir.
- **Dinlenme konumu = Üst Dur Dili'nin kabuğa dayandığı konum** (tasarım konumu + dil boşluğu → nub–plunger; analitik 0.05 → 0.224, **SW montajında dil–bant boşluğu 0.071 → dinlenme nub boşluğu ≈ 0.245**, sürüm 3.2).
- Nub ucu plunger'ın 0.2 üstündedir (tasarım konumu).
- Strok durdurucu nub **0.9** inince SW1/SW2 gövde üstüne (y 12.445) oturur (lider S1); durda plunger basılması 0.70 (PT 0.5 + OT 0.2).
- Menteşe ekseni X'e paralel, (z 18, **y 33.0**; sürüm 3.1).
- **Sol tuş, sağın Sağ Düzlem aynasıdır** (her x işaret değiştirir).
  - Ayrı parça olarak aynı ağaçla çizilir.
  - Parça aynası (Insert Mirror) kanıtsız; kullanma.

| # | Unsur / taslak | Düzlem | Geometri ve ölçü adları | Uç koşulu / çağrı |
|---|---|---|---|---|
| T0 | Dış Gövde, `Et` = 1.6 | – | §1 | – |
| T1 | **Nub Düzlemi** + **Nub** | Üst Düzlem ofset 13.645 | Daire Ø2.5 (`NubCap`), (19.05, −22.063). Uç = plunger 13.445 + 0.2. | kör 7.505 yukarı (→ y 21.15) [kanıtlı] |
| T2 | **Durdurucu Düzlemi** + **Strok Durdurucu** | Üst Düzlem ofset **13.276** | Daire Ø3.0, (19.05, −17.5). Alt = 12.445 + `Strok`·(18+19.0)/(18+22.063) = 12.445 + 0.9·37/40.063. | kör **8.974** yukarı (→ y 22.25) [kanıtlı] |
| T3 | **Menteşe Kulağı İç / Dış** | Sağ Düzlem ofset 11.3 ve 17.2 | Dikdörtgen (z 16.0 … 20.0, y 31.0 … 37.3) ve (z 16.0 … 20.0, y 31.0 … **37.3**) (sürüm 3.1) | kör 2.0 (+X) [kanıtlı] |
| T4 | **Menteşe Deliği Ø2.0** (Delik Sihirbazı) | İç kulağın x = 11.3 yüzü | Eksen (**y 33.0**, z 18) | kör 7.9 (→ x 19.2) [kanıtlı\*]. Delik Sihirbazı boyutu ISO matkap tablosundaki `Ø2.0` (sürüm 3.2; önce tablo dışı `Ø2`) |
| T5 | **Üst Dur Düzlemi** + **Üst Dur Dili** (sürüm 2) | Üst Düzlem ofset 14.77 | Ön yayla eş merkezli halka dilimi: R 76.45 … 77.55 (merkez (0, 32), denklem `OnR − 3.55` / `OnR − 2.45`), x 13.0 … 19.0. Dil ucu kabuk ön bandının (pencere kenarı R 77) 0.55 altına girer, kabuk iç duvarına 0.45. Üst yüzü y 15.77 = bant altı kabuk iç yüzü − 0.05. (`ust_dur`) | kör 1.0 yukarı (y 14.77 → 15.77) [kanıtlı] |
| T6 | **Üst Dur Bağı** (sürüm 2) | Üst Dur Düzlemi | Halka dilimi R 75.85 … 76.45, x 13.0 … 19.0 (tuş çizgisinin 0.2 içinde) | kör 3.93 yukarı (→ y 18.7; tuş plakasına 0.6 gömülür, dış yüze 0.76) [kanıtlı] |
| T7 | **Tuş Çizgisi Kesimi** | Üst Düzlem | **İki ilmekli taslak:** dış ilmek gövdeyi tümden kuşatan dikdörtgen (**x ±40, z −55 … 80**; sürüm 3.2, lider onaylı: dar x 5 … 35 / z −55 … 25 dikdörtgen sol yarıyı ve arkayı ayrı gövde bırakırdı); iç ilmek tuş çizgisi: iç kenar x = 7.95; dış kenar konturun `TusOfset` = 3.35 iç ofseti (ön yay R = `OnR − TusOfset` = 76.65, köşe yayı R = `KoseR − TusOfset` = 9.65, eş merkezli, denklem; yan doğru paralel); arka kenar z = 20.0. İki ilmek arasındaki bölge kesilir. **Dil (T5) bu kesimden önce kurulduğu için tuş çizgisinin dışında kalan kısmı kesilir** → T5/T6 kesimden SONRA kurulur (sıra: T0, T1–T4, T7, **T6, T5**). | iki yön tümünden, `[Sw]::CutTwoDir` (Flip = false) [kanıtlı]. Sürüm 1'deki "2. parametre = dışını kes" yolu kullanılmaz (hazır yardımcı yok). |

Not: T5/T6 tuş çizgisinin dışına taşan dil olduğu için T7'den sonra eklenir (kural sırası gövde → ek gövde → kesim; dil kesimden etkilenmemeli). Ağaç sırası: T0, T1, T2, T3, T4, **T7**, **T6, T5** (sürüm 3.2, lider onaylı, gerekçe geometrik: dil plakaya değmez, yalnız bağa değer; bağdan önce kurulursa ara adımda ikinci gövde oluşurdu; son geometri aynı).

**Üst dur dili, işlev:**
- Ön uç yukarı dönünce dil üstü kabuğun ön bandının iç yüzüne değer. Bu konumda nub–plunger boşluğu 0.224, ön uç kalkması 0.04 (analitik, dil boşluğu 0.05). SW montajında dil–bant boşluğu 0.071, nub boşluğu ≈ 0.245 (sürüm 3.2).
- Tam strokta (θ 0.022 rad) dil 1.39 iner ve 0.38 geriye kayar; çevresinde engel yok (alt kabuk dudağına 9.0).

**Pim:**
- Ø1.75 × **11.5** (sürüm 3.2; x 9.0 → 20.5). Kabuk deliği kör 11.6: omuz x 20.6 (pim ucuna 0.1), 118° uç x 21.141 (kulak 2 dış yüzüne 0.359 et). Tutunma: kulak 1'de 2.0, kulak 2'de **1.0** (sürüm 3.1'de 1.5; denetim eşiği 1.2 → 1.0, lider onayına). Tuş delikleri (Ø2.0, x 11.3 → 19.2) pimin içinde kalır.
- Kabuk kulağında sıkı Ø1.8, tuşta serbest Ø2.0 (lider). FDM'de yatay delik küçülür: modelde Ø1.8 kalır, baskıdan sonra kabuk kulağı Ø1.7, tuş kulağı Ø2.0 matkapla açılır (lider S6 onayı).
- Kabuk ters dururken iç taraftan itilir; yol x −9 … 9 arasında 6.5 boş (pim 11.5).

**Takma (montaj sırası §9a):** tuş burnu aşağı eğik tutulur, dil kabuk ön bandının altına sokulur, sonra arka kısım dil ucu çevresinde döndürülerek indirilir; kulaklar kabuk kulaklarının arasına düşey iner, arka kenar pencere arka kenarını geçmez (pay 0.35). Sonra pim itilir. **[kanıtsız: SW montajında hareketle sınanacak]**

**Beklenen kutu (sağ tuş):** x 7.95 … 28.084, **y 13.276 … 38.547** (alt = strok durdurucu altı; üst = z ≤ 20 tuş bölgesinde kabuk dış yüzü, tepe y 39 z 26'da bölge dışında), **z −44.453 … 20.0** (alt = dil ucu R77.55, x 13) (sürüm 3.2: SW kesin kutusu). Hacim: sürüm 2'ye göre +2.0 mm³ (durdurucu 0.277 uzun).

Sapma yok.

---

## 5. Tekerlek (`261125-NNN Tekerlek`)

Json alanı: `tekerlek`.

**Tasarım amacı:**
- Tekerlek ve aks tek parçadır (lider).
- Eksen = EC10E mil ekseni (y 14.445, z −17.693), X'e paralel.
- Ø22: tabana 1.045 (cep tabanına 1.645; tam tıkta 1.11), kabuktan 2.39 taşma.
- **Saplama göbeğe kısa (2.2) ve boşluklu (Ø3.40 / Ø3.6) girer (lider S7 onayı):** hem lehimli encoder'a takılabilir (çentik +X'te 2.85 izin veriyor; gereken 2.4) hem orta tıkta göbekte eğilir (gereken 0.045 rad, izin verilen 0.087 rad, ×1.91).
- Eksenel konum iki dayanakla tutulur: −X'te Göbek Dayama Omzu (göbek ucuna 0.25), +X'te Sağ Dayama Omzu (askıya 0.25).

| # | Unsur / taslak | Düzlem | Geometri ve ölçü adları | Uç koşulu / çağrı |
|---|---|---|---|---|
| W1 | **Tekerlek Düzlemi** | Ön Düzlem ofset −17.693 | – | `OffsetPlane` [kanıtlı] |
| W2 | **Tekerlek Taslağı** → **Tekerlek Gövdesi** | Tekerlek Düzlemi | Yarım profil (x, y), eksen y = 14.445 (yapı çizgisi). Aşağıdaki "Aks profili" tablosu. | 360° `[Sw]::Revolve` [kanıtlı] |
| W3 | **Saplama D Yüzü** | Tekerlek Düzlemi | Dikdörtgen x −9.8 … −7.14 (yalnız saplama; omuz kesilmez), y **15.745** … 20 (düz yüzden karşı yüze 3.0). **DOĞRULANACAK** (EC10E: saplama D = delik D − 0.2). | iki yön tümünden [kanıtlı] |
| W4 | **Kavrama Oluğu** | Sağ Düzlem | Dikdörtgen z −18.193 … −17.193, y 24.845 … 26 (1.0 × 0.6) | iki yön tümünden [kanıtlı] |
| W5 | **Oluk Deseni** | – | 24 adet, eksen = tekerlek ekseni | `[Yuzey]::DaireselDesen` [kanıtlı] |
| W6 | **Tekerlek Kenar Pahları 0.5** | – | Sırtın iki dış kenarı | `Chamfer` [kanıtlı] |

**Aks profili (W2, sürüm 2):**

| Bölüm | x aralığı | Yarıçap | Ölçü adı | Not |
|---|---|---|---|---|
| Encoder Saplaması | −9.59 … −7.14 | 1.70 (Ø3.40) | `SaplamaCap`, `Sokma` = 2.2 | uçta 0.3 × 45° pah (profilde çizgi); göbeğe 2.2 girer |
| Göbek Dayama Omzu | −7.14 … −3.5 | 2.5 (Ø5.0) | `EksBosluk` = 0.25 | sol yüzü EC10E göbek ucuna (x −7.39) 0.25 |
| Tekerlek | −3.5 … 3.5 | 11 (Ø22) | `TekerCap`, `TekerEn` | |
| Sağ Dayama Omzu | 3.5 … 4.35 | 2.1 (Ø4.2) | | sağ yüzü askıya (x 4.6) 0.25; oluğun (3.4) iki yanına dayanır |
| Askı Aksı | 4.35 … 8.0 | 1.5 (Ø3.0) | `AksCap` | |
| Orta Tık Ucu | 8.0 … 13.2 | 0.8 (Ø1.6) | `UcCap` | kökte R0.4 (profilde yay); SW3 plunger'ına basan bölüm |
| **Orta Tık Dur Bileziği** (sürüm 3) | 13.2 … 13.5 | 1.0 (Ø2.0) | `DurBilezikCap` | lider S1: mekanik dur; profilde 0.2 radyal basamak. Hesaplanan çap 2.013 → Ø2.0. −X kaymada plunger'a yatay 0.07 |

**Orta tık (sürüm 2):**
- Dinlenmede uç altı y 13.645 = SW3 plunger + 0.2; üst durda (oluk tepesi) 0.27. Bilezik altı y 13.445 (plunger üstü hizası, plunger'ın X'te dışında).
- Basınca aks, göbekteki saplama ortası (x −8.49) çevresinde döner. **Dur bileziğinin dış alt kenarı (x 13.5) SW3 gövdesine 0.045 rad'da oturur** (lider S1): plunger hizasında iniş 0.906, plunger basılması 0.706 (≤ 0.75), askıda iniş 0.64.
- Ø1.6 uç: eksen yüksekliği ve plunger boşluğu çapı en çok Ø1.6'ya sınırlar (uç altı = eksen − r = 13.645). Lider S8: **tek parça kalır, kökte R0.4**; yorulma riski (σ ≈ 12.5 MPa D2F kuvvetinde) için ayrı çelik uç yalnız raporda öneri.

**Takma:** kart elde, encoder lehimli. Tekerlek +X'e 2.4 kaydırılmış olarak çentiğe indirilir (sağ yüz x 5.9, çentik kenarı 6.35, pay 0.45; bilezik ucu x 15.9, SW2 gövdesi 16.15, bilezik altı SW2/SW3 gövde üstünün 1.0 üstünde), sonra −X'e itilip saplama göbeğe sokulur. Sökme tersidir.

- Beklenen kutu: x −9.59 … 13.5, y 3.445 … 25.445, z −28.693 … −6.693 (değişmedi).
- Hacim: sürüm 2'ye göre +0.34 mm³ (bilezik).

---

## 6. Yan Tuş (`261125-NNN Yan Tuş`, 2 adet aynı parça)

Json alanı: `yan_tus`.

**Tasarım amacı:**
- Pim ekseni Z'ye paralel, (x −26, y 14).
- Ped sol yan pencereden çıkar; kol ucu SW5/SW6 plunger'ına basar.
- Kol oranı ≈ 1 (kuvvet oranı 0.92; başparmak ≤ 1.6 N).
- **Dinlenme:** ağırlık merkezi pimin dış tarafında (dx ≈ −2); yerçekimi ped'i dışa/aşağı döndürür ve ped alt yüzü pencere alt kenarına oturur. Bu konum tasarım konumudur (nub–plunger 0.2). Basınca ped dayanaktan kalkar. Ped alt kenarında 0.35 hareketli boşluk yerine temaslı dayanak kullanıldı (lider S12 onayı).
- Parça SW5 konumunda (z_merkez 5.207) çizilir. İkinci örnek +17.780 Z (SW6).

| # | Unsur / taslak | Düzlem | Geometri | Uç koşulu / çağrı |
|---|---|---|---|---|
| Y1 | **Kol Düzlemi** | Ön Düzlem ofset −1.793 | – | [kanıtlı] |
| Y2 | **Göbek ve Bağlantı** | Kol Düzlemi | **Tek kapalı kontur:** R 2.0 daire (merkez (−26, 14)) ile dikdörtgen x −27.9 … −25.0, y 14.0 … 18.25'in birleşimi; daire içinde kalan dikdörtgen kenarı kırpılır. | kör 9.3 (+Z) [kanıtlı] |
| Y3 | **Ped Düzlemi** + **Ped** | Ön Düzlem ofset −5.793 (z_merkez − 11) | Dikdörtgen **x −32.39 … −26.0**, y 18.25 … 23.75 | kör 14.0 (+Z) [kanıtlı] |
| Y4 | **Kol Kolu Düzlemi** + **Kol** | Ön Düzlem ofset 3.207 | Dikdörtgen x −26.0 … −17.13, y 14.145 … 16.145 | kör 4.0 (+Z) [kanıtlı] |
| Y5 | **Kol Nubu** | Üst Düzlem ofset 14.145 | Daire Ø2.5, (x −18.38, z 5.207) | kör 0.5 aşağı (uç 13.645) [kanıtlı] |
| Y6 | **Kol Durdurucu** | Üst Düzlem ofset 14.145 | Dikdörtgen **x −22.0 … −20.5**, z 3.207 … 7.207 | kör **1.05** aşağı (alt **13.095** = 12.445 + `Strok`·5.5/7.62) [kanıtlı] |
| Y7 | **Pim Deliği Ø2.0** (Delik Sihirbazı) | Göbeğin z = −1.793 yüzü | (−26, 14) | kör 9.3 [kanıtlı\*] |
| Y8 | **Ped Kenar Radyusları R0.8** | – | Ped dış yüzünün 4 kenarı | `Fillet` [kanıtlı] |

- **Ped çıkıntısı (ped merkezinde):** ileri tuşta 1.45 (uçlarda 1.64 / 1.27), geri tuşta 0.99 (1.17 / 0.80). Kontur 1.5° daralır; aynı parça. Çalışma anında (nub 0.7 inişte) geri tuşta kalan çıkıntı 0.35.
- **Strok:**
  - Kol ucu **0.9** iner, θ = 0.118 rad (lider S1); durda plunger basılması 0.70.
  - Ped 0.83 içe girer, 0.76 yukarı kalkar. Pencere üst boşluğu 1.11; tam basılı ped – pencere üst kenarı 0.42.
- **Konum (lider S9):** avuç/pençe tutuş varsayımıyla (ped merkezleri önden 49.2 / 67.0); tutuş biçimi raporda kullanıcıya sorulacak.
- Hacim: sürüm 2'ye göre +1.3 mm³ (durdurucu 0.216 uzun).
- **Pim (sürüm 2):** iki ayrı Ø1.75 pim, her biri 16.34: ön pim z −4.593 … 11.747 (önden itilir; önde 22 mm boş yol), arka pim 11.747 … 28.087 (arkadan itilir; arkada 27 mm boş yol). Uçları orta kulağın ortasında buluşur.

---

## 7. DPI Tuşu (`261125-NNN DPI Tuşu`)

Json alanı: `ust_kabuk.dpi`.

**Tasarım amacı:**
- İçeriden takılır; flanş tüp altına dayanır (üst dur = tasarım konumu).
- Flanş alt yüzü plunger'a 0.2 boşluktadır.
- **0.9 inişte flanş altındaki Dur Halkası SW4 gövdesine oturur** (lider S1). Plunger gövdeden 1.0 çıkık olduğu için flanşın kendisi dur olamaz (gövdeye 1.2); halka plunger'ın çevresinde gövde üstüne basar. Durda plunger basılması 0.70.
- Kabuk düz dururken DPI tuşu düşer: kabuk ters dururken takılır, kart kabuğa inince tutulur (§9a).

| # | Unsur / taslak | Düzlem | Geometri | Uç koşulu |
|---|---|---|---|---|
| D1 | **Flanş Düzlemi** + **Flanş** | Üst Düzlem ofset 13.645 | Daire Ø6.4, merkez (0.67, −2.413) | kör 1.0 yukarı [kanıtlı] |
| D1b | **Dur Halkası** (sürüm 3) | Flanş alt yüzü (y 13.645) | İki eş merkezli daire Ø5.4 / Ø4.0, merkez (0.67, −2.413). İç yüz plunger köşesine 0.43, dış yüz SW4 gövde kenarına 0.2 (z yönü). (`dpi.dur_halkasi`) | kör 0.3 aşağı (→ y 13.345) [kanıtlı] |
| D2 | **Sap** | Flanş üst yüzü | Daire Ø3.6 | kör 16.655 (→ y 31.3; dış yüzden 1.54 çıkık) [kanıtlı] |
| D3 | **Sap Ucu Radyusu R1.5** | – | Sap üst kenarı | `Fillet` [kanıtlı] |

Kılavuz Ø4.0 / sap Ø3.6: 0.2 / yan. Tam basışta sap 0.64 çıkık kalır.

- Beklenen kutu: x −2.53 … 3.87, **y 13.345 … 31.3**, z −5.613 … 0.787.
- Hacim: sürüm 2'ye göre +3.10 mm³ (halka).

---

## 8. PCB Referans (`261125-NNN PCB Referans`, basılmaz)

STEP içe aktarma [kanıtsız]. **Önerilen kanıtlı yedek:** sade parça, json `pcb_sw`.

1. **Kart Düzlemi** (Üst ofset 5.85) → **Kart Gövdesi**: `kart.kontur_xz` 16 doğru, kör 1.595.
2. **Yer Kaplamaları** (ayrı unsurlar):
   - EC10E kutusu + **Encoder Göbeği** silindiri Ø5.2, x −15.39 … −7.39, eksen (y 14.445, z −17.693);
   - D2F × 6: gövde (üst y 12.445) + plunger kutusu;
   - USB1 (üst 15.985);
   - Dupont fiş (y 9.985 … 23.985);
   - U2.
3. **Kesimler:** M2 Delikleri Ø2.2 (Delik Sihirbazı) + **Göbek Deliği Ø3.6** (mate için) + **Lens Kesiği** 8.6 × 17.26, merkez (0, 11.657).

---

## 9. Montaj planı (`261125-NNN Oyuncu Faresi Montajı`)

`asm.AddComponents3` ile birim dönüşüm [kanıtlı]. Sonra `Montaj.Mate` [kanıtlı]: tip 0 çakışık, 1 eş merkezli, 5 mesafe.

| Bileşen | Mate'ler | Açık serbestlik |
|---|---|---|
| PCB Referans | `OrijineAl` + `Sabitle` | 0 |
| Alt Kabuk | Üst/Sağ/Ön düzlemler montaj düzlemleriyle çakışık (3 × tip 0) | 0 |
| Üst Kabuk | Aynı | 0 |
| Sağ Tuş | Eş merkezli: tuş Ø2.0 ↔ kabuk Ø1.8 menteşe deliği. Çakışık: tuş Sağ Düzlem ↔ montaj Sağ Düzlem. | 1 dönme |
| Sol Tuş | Aynı | 1 dönme |
| Tekerlek | Eş merkezli: Ø3.40 saplama ↔ PCB Göbek Deliği Ø3.6 (eksenler çakışık, montajda eğilme modellenmez). Çakışık: Sağ ↔ Sağ. | Aks ekseninde dönme |
| Yan Tuş (1) | Eş merkezli: Ø2.0 ↔ kabuk yan pim Ø1.8. Çakışık: Ön ↔ Ön. | 1 dönme |
| Yan Tuş (2) | Eş merkezli aynı. Mesafe 17.78: Ön ↔ Ön (tip 5). | 1 dönme |
| DPI Tuşu | Eş merkezli: Ø3.6 ↔ Ø4.0. Çakışık: parça Sağ Düzlemi ↔ montaj Sağ Düzlemi (eksen x 0.67'de olduğundan kendi ekseni etrafında dönmeyi kilitler). | Y'de öteleme |

- Hareketli bileşenlerde `Durum` 2 beklenir (ONAY 24).
- Limitli mate kanıtsız; kullanma.
- Satın alınanlar montaja konmaz (§11).
- **Girişim:** beklenen 0. Beklenen temaslar:
  - kule alt yüzü ↔ kart (STEP kartında 0.085 boşluk);
  - direk + pul ↔ kart altı (pul modellenmez: direk ↔ kart altı 0.3 boşluk beklenir);
  - üst kabuk alt kenarı ↔ taban (y 2.4);
  - yan tuş ped alt yüzü ↔ pencere alt kenarı (dinlenme dayanağı, temas);
  - tuş üst dur dili ↔ kabuk: 0.05 boşluk (temas değil).

### 9a. Montaj sırası (sürüm 2)

Her adımda: parça düşer mi, ne tutar.

| # | Adım | Ne tutar / not |
|---|---|---|
| 1 | Üst kabuk **ters** (kubbe aşağı) tezgâha konur. Ön kulelerin ısıl insert'leri **üstten** (dış taraftan, tuş pencerelerinden) basılır; kule altı düz bir takozla desteklenir. Arka kulelerin insert'leri içten basılır. | Insert omuza (y 12.9) kadar. Tuşlar takılmadan önce yapılır. |
| 2 | DPI tuşu içten tüpe sokulur. | Ters kabukta flanş tüp altına oturur; düşmez. Kart 6. adımda altını kapatır. |
| 3 | İki yan tuş içten pencerelere yerleştirilir; ön pim önden, arka pim arkadan itilir, orta kulakta buluşur. | Pimler kulaklarda sıkı (Ø1.8). Ters kabukta kol ağırlıkla pencereye düşer; pim tutar. |
| 4 | Sağ ve sol tuş dıştan: burun aşağı eğik, üst dur dili ön bandın altına sokulur, arka döndürülerek indirilir (kulaklar kabuk kulaklarının arasına). Menteşe pimleri içten (x −9 … 9 arasından) itilir. | Pim kabuk kulağında sıkı; dil tuşun yukarı dönmesini sınırlar. |
| 5 | Kart elde: tekerlek +X'e 2.4 kaydırılmış olarak çentiğe indirilir, −X'e itilip saplama EC10E göbeğine sokulur. | Göbek dayama omzu göbek ucuna yaklaşır. Kart yatay tutulur. |
| 6 | Kart **ters çevrilir**, üst kabuğa indirilir: aks Ø3 bölümü askının U oluğuna alttan girer (giriş pahı 0.5), kart kule alt yüzlerine oturur. | Tekerlek sağ omzu askının solunda kalır (eksenel 0.25). Kart DPI tuşunun altını kapatır. |
| 7 | Direklere DIN 433 M2 pullar konur; alt kabuk yerleştirilir (dudak üst kabuğun içine girer). | Pul kalınlığıyla kart yüksekliği ayarlanır (lens Z 2.4; gerekirse pul çıkar / ikinci pul). |
| 8 | 4 vida alttan: arka iki kule M2×10, ön iki kule M2×16. | Kart direk + pul ile kule arasında sıkışır. |
| 9 | PTFE ayaklar ceplere yapıştırılır. | – |

---

## 10. Baskı yönü ve destek

| Parça | Yön | Destek |
|---|---|---|
| Üst Kabuk | Ağız (y 2.4) tablada, kubbe yukarı | İç tavan ağaç destek. Yan tuş pencere üst kenarı köprü 14.7 > 10 → destek. Kulak altları, kule ağları, **askının alt ucu (y 10.6; tabladan 8.2 yukarıda) ve DPI tüpünün alt ağzı (y 14.645)** destek ister. Ağız kenarlarında 0.4 pah (U19) fil ayağını karşılar. |
| Alt Kabuk | Alt yüz (y 0.4) tablada | Gerekmez |
| Sol/Sağ Tuş | Dış yüz yukarı | İç yüze ağaç destek (nub, durdurucu, kulaklar, üst dur dili) |
| Tekerlek | **Aks yatay, D yüzü aşağı, oluklar yanlarda** (uç katmanlara paralel yüklenir) | Sırt ve aks altı ağaç destek |
| Yan Tuş | Z dikey, kol düzlemi tablada | Kol altı ve ped çıkıntısına küçük destek |
| DPI Tuşu | Dur halkası tablada | Gerekmez: halka içi Ø4.0 köprü ve halka dışı 0.5 flanş çıkıntısı 0.3 yükseklikte |

- Malzeme hepsinde PLA.
- **Delik toleransları:** yatay basılan Ø1.8 / Ø2.0 pim delikleri ve askı oluğu FDM'de küçülür. Baskıdan sonra kabuk kulakları Ø1.7 (sıkı), tuş ve yan tuş delikleri Ø2.0 (serbest) matkapla açılabilir. Lider ölçüleri modelde değişmez.

---

## 11. Satın alınan parçalar

Json alanı: `satin_alinan`.

| Parça | Adet | Not |
|---|---|---|
| M2×10 havşa başlı vida, ISO 7046-1 / DIN 965 H | 2 | Arka kuleler; uç y 10.4, insert içinde; kavrama 2.96 (lider S5 onayı) |
| M2×16 havşa başlı vida, ISO 7046-1 / DIN 965 H | 2 | Ön kuleler; uç y 16.4; insert y 12.9 … 15.9, kavrama 3.0 (lider S5 onayı) |
| M2×3 ısıl insert (dış ≈ Ø3.5–3.6) | 4 | Delik Ø3.2: ön kulelerde üstten × 4.0 (omuz y 12.9), arka kulelerde alttan kör × 3.5 (sürüm 3.2; insert boyu + 0.5, uç eti 0.84) |
| M2 pul DIN 433 (Ø2.2 / Ø4.5 × 0.3) | 4 | Direk ile kart arasında; kart yüksekliği ayarı ±0.3 |
| Ø1.75 PLA filament pim | 4 | **11.5 + 11.5** (ana tuşlar, sürüm 3.2; önce 12.0) + 2 × 16.34 (yan tuşlar) |
| PTFE ayak 0.65 (yapışkanlı levhadan) | 4 | 28 × 6, 30 × 6, 2 × (4 × 18); köşe R2 |
| LM19-LSI lens | 1 | Modellenmez |
| 4 telli kablo (dış çap ≤ Ø4.3) + Dupont 1×4 dişi fiş | 1 | Kablo arkadan, üst kabuktaki yarım-açık yuvadan çıkar (Ø4.5, merkez y 4.65, 0.2 çap boşluğu), içeride düğümlenir |
| D2F-01 × 6, EC10E, PMW3360 | – | PCB ile gelir |

---

## 12. Kuraldan sapmalar (toplu), kanıtsız şartlar, hacimler

1. **İSTİSNA 3:** Dış Gövde radyusları kabuktan önce (lider S10 onayı).
2. **SAPMA 1:** Üst kabukta tuş pencereleri ve tekerlek yarığı ek gövdelerden önce (lider S10 onayı; gerekçe §2'de).
3. **Karşı pencerelerde ayna (ONAY 21):** U1 yalnız sağ pencere, U1b `MirrorFeatures`. SAPMA 1 gereği ek gövdelerden önce.
4. **Tümünden kuralına uyulmayan kesimler (gerekçeli):** U10 menteşe pim deliği ve U11 yan pim deliği kör: eksen hattı uzatılırsa kabuk derisini deler; U10'da kör dip ayrıca pimi tutar. U15 askı oluğu kör: duvarı deler. Diğer boydan boya kesimler (U16, U17, A9) tümünden.
5. **Ağaç sırası (tuşlar):** T6/T5 (üst dur bağı, sonra dili) T7 kesiminden sonra: tuş çizgisinin dışına taşan ek gövdedir. Bağ dilden önce (sürüm 3.2, lider onaylı): dil plakaya değmez, önce kurulursa ara adımda ikinci gövde oluşurdu.
6. **Kanıtsız şartlar:**
   - taslak eksen eşlemesi;
   - ~~DG6 Sırt Radyusu R12~~ (sürüm 3.1: R7.5 SW'de kuruldu, kanıtlı; ön uç şeridi bilinen durum);
   - havşa Delik Sihirbazı (yedek var);
   - `Clearance2` kör uç koşulu (yedek var);
   - U14 çakışık yüz kesimi;
   - tuşun üst dur diliyle takılması (montaj hareketi).
7. **Kule eti (lider sapması S2):** ön kulelerde insert çentiksiz bölümde (et 1.2; vida geçişi et 0.96). **Sol-arka kulede** USB/Dupont çentik payı 0.15 ile insert eti **0.60** (kural 0.8; lider eşiği ≥ 0.55). Insert düşük sıcaklıkta yavaş basılır. Kullanıcı kararı (4 × ısıl insert) korunur. Parça notunda "Kuraldan sapmalar".
8. **Strok 0.9 (lider S1) ve D2F OP toleransı:** durda basılma 0.70, OT payı 0.20. OP ±0.3 en kötü yönde gelirse çalışma için 0.80 gerekir (−0.10): kanıtsız; gerçek D2F'de FP ve gövde yüksekliği ölçülünce `Strok` kesinleşir (tek sabit).
9. **Doğrulanmamış ölçüler:** lens penceresi 21.4 × 19.1 (LM19-LSI, S4); EC10E göbek deliği Ø3.6 ve D yüzü (S7: "saplama = delik − 0.2"); Dupont fiş gövdesi 14 mm ve 10.16 × 2.54 (S2).

**Beklenen hacimler** (analitik model, ±%4):
- Dış Gövde dolu ≈ 190 200 mm³ (sürüm 3.1, SW R7.5: **190 174.75**).
- Kabuk et 2.0 (ağız açık, pencereler öncesi) ≈ 27 900 mm³ (SW R7.5: **27 882.14**).
- Kabuk et 1.6 ≈ 22 500 mm³ (SW R7.5: **22 506.79**, kardeş proje aynı geometri).
- Sürüm 3 hacim farkları (sürüm 2 planına göre): Sağ/Sol Tuş +2.0 mm³; Yan Tuş +1.3 mm³; DPI Tuşu +3.10 mm³; Tekerlek +0.34 mm³; Üst Kabuk ≈ −20 mm³ (kablo yuvası 10.1 mm² büyüdü × arka duvar 2.0); Alt Kabuk ≈ +100 mm³ (A8 kalktı). Beklenen kutularda yalnız Sağ/Sol Tuş y alt (13.276) ve DPI (yeni kutu) değişti.

---

## 13. Ergonomi

- Dış ölçü 122.0 × 64.0 × 39.0.
- Tepe önden 74 mm (%61).
- Tekerlek merkezi önden 30.3.
- Ana tuş boyu ≈ 62.3 (ön kenar z ≈ −44.3 → menteşe z 18); basma noktası menteşeden 40.1.
- Yan tuşlar sol yüzde, y 18.25 … 23.75 (merkez 21). **Ped merkezleri önden 49.2 ve 67.0** (araştırma: ön tuş 40–50, arka tuş ondan 15–20 geride). Ped çıkıntısı 1.45 / 0.99. Lider S9: avuç/pençe varsayımıyla modellenir; tutuş biçimi (avuç / pençe / parmak ucu) raporda kullanıcıya sorulacak (parmak ucunda pedler 3–5 mm öne).

---

## 14. Denetim özeti

`denetim_cikti.txt`: **266 denetim, 266 GEÇTİ, 0 KALDI** (sürüm 3.2; sürüm 3.1'in 261 satırına menteşe pim uç konisi / pim ucu–omuz ve arka kulelerde uç konisi eti / insert boyu satırları eklendi; lider kararına bağlı KALDI yok)

| Denetim | Değer |
|---|---|
| Kubbe iç yüzü – EC10E | 1.43 |
| Tuş alt yüzü (tam strok, 3B döndürülmüş) – EC10E | 0.895 (menteşe oynaması dahil 0.895) |
| Dupont fiş – kubbe | 9.22 |
| Tekerlek – taban: dinlenme / tam orta tık (cep dahil) | 1.645 / 1.111 |
| Tekerlek – yarık yan: dinlenme / tam orta tık | 0.60 / 0.22 |
| Tekerlek takma yolu: çentikte pay / bilezik ucu–SW2 | 0.45 / 0.25 |
| Orta tık eğilme payı (izin / gereken) | 1.91 |
| Tekerlek eksenel dayanakları −X / +X | 0.25 / 0.25 |
| Nub, kol nubu, DPI flanşı, aks ucu – plunger (tasarım konumu) | 0.200 |
| Ana tuş üst durda nub boşluğu / ön uç kalkması | 0.224 / 0.038 (analitik; SW montajında dil–bant 0.071 → nub ≈ 0.245) |
| Menteşe pim deliği uç konisi – kulak 2 dış yüzü / pim ucu – omuz / kulak 2 tutunma | 0.359 / 0.100 / 1.000 (sürüm 3.2) |
| Arka kule insert deliği uç konisi – kule tepesi / delik – insert boyu | 0.839 / 0.500 (sürüm 3.2) |
| Aks ucu – plunger üst durda | 0.271 |
| Durdurucular: iniş (lider S1: 0.9) — ana tuş / yan tuş / DPI / orta tık (plunger hizasında) | 0.900 / 0.901 / 0.900 / 0.906 |
| Durda plunger basılması 0.6 … 0.75 — ana tuş / yan tuş / DPI / orta tık | 0.700 / 0.701 / 0.700 / 0.706 |
| Ana tuş OT payı (basılma − PT) | 0.200 (lider S1) |
| Orta tık dur bileziği – plunger X boşluğu (−X kayma) | 0.07 (≥ 0.05) |
| DPI dur halkası: plunger köşesine / gövde kenarına | 0.43 / 0.20 |
| Ön kule insert eti / vida geçişi eti / kule üstü–tuş | 1.20 / 0.96 / 0.94 |
| Sol-arka kule insert eti | 0.60 (≥ 0.55, lider sapması S2) |
| Sol-arka kule alt bölüm – Dupont fiş | 0.214 (≥ 0.2) |
| Menteşe kabuk kulağı 2 ön parça – tuş altı (tam R7.5, oynama dahil) | 0.622 |
| Tuş kulağı 2 üst – dış yüz (tam R7.5) | 0.424 |
| Yan tuş ağırlık merkezi dx / ped çıkıntısı | −1.66 / 1.45 – 0.99 |
| Yan pim takma yolu payı ön / arka | 5.86 / 10.36 |
| DPI – yarık eti / sap tam basışta çıkıntı | 5.29 / 0.64 |
| Kablo çıkışı: merkez y / alt teğet / dudak yan payı / yuva üstü–dış yüz | 4.65 / 2.40 / 0.75 / 10.56 |
| Taban – kart altı / THT uçları | 3.45 / 1.545 |
| Kabuk et (model; SW 2.0 yapar) | BİLGİ: 1.82 (model hatası, sayılmaz) |

**BİLGİ / RİSK (sayılmaz):** D2F OP ±0.3 en kötü durumda strok 0.9 ile pay −0.10 (lider S1, gerçek D2F ölçüsüyle kesinleşir); orta tık bileziği Ø2.0 × 0.3 FDM çözünürlük sınırında, plunger'a 0.07 yatay boşluk; DG6 R7.5 ön uç şeridi (SW'de kuruldu, görsel denetim önerilir; §1).

Kubbe modeli analitiktir (menteşe bölgesinde tam sırt radyusu eşi, R7.5). SW'de kritik boşlukları `GetInterferences` ile yeniden doğrula. Lider kararıyla uygulanan satırlar denetimde "lider S#" / "lider sapması S2" etiketlidir.
