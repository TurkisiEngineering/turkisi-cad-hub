# Tekerlek: `261125-010 Tekerlek.SLDPRT`

Şartname §5 (sürüm 3, lider S1/S7/S8). Tekerlek ve aks tek parça, küresel çerçevede (eksen y 14.445, z −17.693, X'e paralel).

Betikler: `tek1_govde.ps1` (gövde, D yüzü, oluk, desen; kod 010 ile ilk kayıt), `tek2_bitir.ps1` (pah/radyus, malzeme, özellikler, amaç testi, Kontrol), `tek3_olcu_adlari.ps1` (Kontrol'ün bulduğu adsız ölçüler). Günlükler `tek*.log`.

## Unsur ağacı

| # | Unsur (taslak) | Ne yapar |
|---|---|---|
| 1 | Tekerlek Düzlemi | Ön Düzlem −17.693 (`TekerlekZ`) |
| 2 | Tekerlek Gövdesi (Tekerlek Taslağı) | yarım profil, 360° döndürme; eksen = merkez çizgisi y 14.445 |
| 3 | Saplama D Yüzü (taslak) | x −9.8 … −7.14, y ≥ 15.745; iki yön tümünden (düz yüzden karşı yüze 3.0) |
| 4 | Kavrama Oluğu (taslak, Sağ Düzlem) | 1.0 × 0.6 oluk, iki yön tümünden |
| 5 | Oluk Deseni | 24 adet, eksen = Ø5.0 göbek omzu silindir yüzü |
| 6 | Tekerlek Kenar Pahları 0.5 | sırtın iki dış kenarı (oluklarla bölünmüş 48 Ø22 yayı) |
| 7 | Saplama Uç Pahı 0.3 | saplama uç yüzünün iki kenarı (Ø3.40 yay + D kirişi) |
| 8 | Uç Kök Radyusu R0.4 | Ø3 askı aksı ucu ile Ø1.6 orta tık ucu arasındaki iç köşe |

Aks profili (x aralığı, Ø): saplama −9.59…−7.14 Ø3.40 · göbek dayama omzu −7.14…−3.5 Ø5.0 · tekerlek −3.5…3.5 Ø22 · sağ dayama omzu 3.5…4.35 Ø4.2 · askı aksı 4.35…8.0 Ø3.0 · orta tık ucu 8.0…13.2 Ø1.6 · dur bileziği 13.2…13.5 Ø2.0.

## Ölçüler

| Ad | Değer | Yer | Neyi değiştirir |
|---|---|---|---|
| EksenY | 14.445 | Tekerlek Taslağı | eksen yüksekliği |
| TekerSolX / TekerEn | 3.5 / 7.0 | Tekerlek Taslağı | tekerlek sol yüzü ve eni |
| SaplamaBoy / OmuzBoy / SagOmuzBoy / AksBoy / UcBoy / BilezikBoy | 2.45 / 3.64 / 0.85 / 3.65 / 5.2 / 0.3 | Tekerlek Taslağı | bölüm boyları (zincir tekerleğin iki yüzünden) |
| SaplamaCap / GobekOmuzCap / TekerCap / SagOmuzCap / AksCap / UcCap / DurBilezikCap | 3.4 / 5.0 / 22 / 4.2 / 3.0 / 1.6 / 2.0 | Tekerlek Taslağı | çaplar |
| DondurmeAci | 360° | Tekerlek Gövdesi | — |
| DYuzuEn / DYuzuBoy / DYuzuX / DYuzuY | 2.66 / 4.255 / 7.14 / 15.745 | Saplama D Yüzü Taslağı | D yüzü (DYuzuY − EksenY = 1.3) |
| OlukEn / OlukBoy / OlukZ / OlukY | 1.0 / 1.155 / 17.193 / 24.845 | Kavrama Oluğu Taslağı | oluk eni, derinliği (Ø22'de 0.6) |
| OlukAdet / OlukDesenAci | 24 / 360° | Oluk Deseni | oluk sayısı |
| KenarPah / KenarPahAci, UcPah / UcPahAci | 0.5 / 45°, 0.3 / 45° | pahlar | |
| KokR | 0.4 | Uç Kök Radyusu | |

## Tasarım amacı

- Bölüm boyları zincirdir: bir bölüm uzayınca sonrakiler kayar. Test: `UcBoy` 5.2 → 5.5 → kutu x üst 13.8, hatalı unsur yok (kök radyusu ve bilezik izledi), geri alındı, hacim aynı.
- Çaplar merkez çizgisine çap ölçüsüyle bağlı.

## Kuraldan sapmalar

1. **Döndürme (Revolve) ile başlatıldı:** SKILL torna kuralı yeni parçada ekstrüzyon ister; şartname W2 ve görev ("dönel gövde → mümkünse Revolve") döndürmeyi istiyor. Düzlem de torna varsayılanı Sağ Düzlem değil, küresel çerçevedeki Tekerlek Düzlemi (proje çerçevesi, §0.1).
2. **Saplama uç pahı ve kök radyusu ayrı unsur (şartname "profilde çizgi / yay" diyordu):** SKILL §2 madde 6 (pah ve radyus sonda, ayrı unsur) uygulandı. Fark: pah D yüzü kirişine de uygulandı (profil yolunda koni D kesimiyle kesilirdi); takmayı kolaylaştırır, hacim farkı < 0.1 mm³.
3. **Kenar pahı yalnız Ø22 yaylarına:** oluk ağızlarının kenarları keskin bırakıldı (0.5 pah 1.0 genişlikli olukta iki yandan birleşirdi).

## Bilinen sınırlamalar / kanıtsız noktalar

- **D yüzü ve saplama çapı DOĞRULANMADI** (EC10E çizimi: saplama = delik − 0.2; şartname S7).
- Oluk taslağı mutlak y'ye (`OlukY` 24.845) bağlı: `TekerCap` değişirse oluk derinliği izlemez (denklem eklenmedi). `TekerSolX` ile `TekerEn` bağımsız (simetri denklemi yok): `TekerEn` değişirse tekerlek sağa doğru büyür.
- Ø1.6 uç / Ø2.0 × 0.3 bilezik FDM çözünürlük sınırında (şartname §14 BİLGİ); ayrı çelik uç önerisi yalnız raporda (S8).
- SW malzemesi vekil: **PET** (gerçek malzeme PLA; `HM Malzeme` = PLA). Kütle yaklaşıktır.

## Kontrol değerleri

- Hacim 2690.720 mm³. Elle: döndürme 2803.619 − D yüzü 1.462 − 24 oluk 100.159 (oluk başına 4.173) − kenar pahları 11.015 (yaklaşık hesap 11.108) − uç pahı 0.444 + kök radyusu 0.192 (elle 0.192) = 2690.72.
- Kesin kutu: X −9.59 … 13.5, Y 3.456 … 25.434, Z −28.682 … −6.704 (23.09 × 21.977 × 21.977). Şartname kutusu (y 3.445 … 25.445) oluksuzdur; oluklar 0°/90°/180°/270°'de olduğu için uç noktalar 0.011 içeride.
- Özellikler (dosya): HM Malzeme `PLA`, Adet `1`, Boyut `23,1x22x22` (X × Y × Z), Revizyon `0`; Tanım `Fare tekerleği Ø22x7, 24 oluk; tek parça aks (D saplama, orta tık ucu)`. SW malzemesi `solidworks materials|PET|247` (vekil, gerçek PLA).
- Tekerlek Düzlemi gizli. Bütün taslaklar durum 3. Kaydet-kapat-aç sonrası hacim, kutu, malzeme aynı.

### Kontrol çıktısı (`[Kontrol]::Rapor3($doc,$false,$true)`, son)

```
KONTROL: sorun bulunmadı
Katı gövde sayısı: 1
Hacim: 2690,72 mm³   Kütle: 0,004 kg
Dış ölçüler: 23,09 x 21,977 x 21,977 mm  (min -9,59,3,46,-28,68)
Kesin dış ölçüler: 23,09 x 21,977 x 21,977 mm  (min -9,59,3,46,-28,68; Body2.GetExtremePoint)
Malzeme: solidworks materials|PET|247
Özellikler (konfigürasyon Varsayılan): -   eksik: Boyut, Adet, HM Malzeme
Özellikler (dosya): Boyut = 23,1x22x22; Adet = 1; HM Malzeme = PLA
Ürün türü: plastik-talaşlı: plastik (SW malzemesi 'PET', sınıf Plastikler) (cam/plastik çağıran tarafından EVET verildi)
Boyut (cam/plastik, dosya): '23,1x22x22' = kesin dış kutu 23,09 x 21,98 x 21,98 mm (en büyük fark 0,02 mm)
```

İlk Kontrol 3 adsız ölçü buldu (D1@Tekerlek Gövdesi, D1/D3@Oluk Deseni) → `tek3` ile adlandırıldı.

## Düzeltme turu (lider S16, `tek4_govde_adi.ps1 -Ad Tekerlek`, günlük `tek4.log`)

- Tek katı gövdenin adı `Uç Kök Radyusu R0.4` (SW'nin son unsur adı) → **`Tekerlek`** (= parça adı, S16). `Body2.Name` yazımı geri okundu; kaydet-kapat-aç sonrası ad kalıcı.
- Geometri değişmedi: hacim 2690.720 mm³, kesin kutu X −9.59 … 13.5, Y 3.456 … 25.434, Z −28.682 … −6.704 (önce/sonra aynı).
- DG6 (S13, sırt radyusu R12 → 7.5/7) bu parçayı etkilemez: tekerlek ölçüleri enkoder ekseninden gelir, kubbe yüzeyine bağlı değil (`olcu_uret.py` `tek`).
- Rapor3 (bu tur): "KONTROL: sorun bulunmadı", katı gövde 1, Boyut `23,1x22x22` = kesin kutu (fark 0,02 mm), malzeme PET (vekil). Kayıt: KAYIT TAMAM, 292 181 bayt.

## Revizyon notu (2026-11-26, düzeltme turu 3)

Betikler: `03 Betikler\Düzeltme 3\tek5_denklem_dur.ps1` (`tek5.log`), `tek6_duzelt.ps1` (`tek6.log`); montaj ölçümü `m1_olcum.ps1` (`m1.log`). `Revizyon` 0 kaldı.

### A. Parametre bağları (S16 devamı), geometri değişmeden
- Global: `Strok` = 0.9, `PlungerBosluk` = 0.2.
- `UcCap@Tekerlek Taslağı` = 2·(EksenY − 13.445 − PlungerBosluk) = 1.6 (uç altı = plunger üstü + boşluk).
- `OlukY@Kavrama Oluğu Taslağı` = TekerCap/2 + EksenY − 0.6 = 24.845 (oluk derinliği 0.6; önceki "bilinen sınırlama" kalktı).
- `TekerSolX@Tekerlek Taslağı` = TekerEn/2 (tekerlek orijine simetrik; önceki "simetri denklemi yok" sınırlaması kalktı).
- `DYuzuX@Saplama D Yüzü Taslağı` = TekerSolX + OmuzBoy, `DYuzuY@…` = EksenY + 1.3 (tek6): TekerEn testinde D yüzü mutlak konumda kaldığı için saplama uç pahı hata verdi; bağlandıktan sonra TekerEn 8 testi hatasız.
- Önce/sonra: hacim 2690.7197 = 2690.7197, kesin kutu aynı.

### B. Orta tık dur bileziği (görev A2)
- Sorun: bilezik Ø2.0 (plunger ortasında STROK hesabından yuvarlanmış) durdurucu oturduğunda SW3 plunger kutusunun dış kenarında (x 12.88) basılma 0.778 (sınır ≤ 0.75); plunger 2.9 genişliğinde ve eğilme merkezine 18.5 … 21.4 uzak → kenarlar arası fark ≈ 0.13.
- Yeni ölçüt: en çok basılan plunger kenarında iniş = `Strok` + `KenarEk` = 0.9 + 0.04 = 0.94 (basılma 0.74). Denklemler:
  - `"EgilmeMerkeziX" = −(TekerSolX + OmuzBoy + SaplamaBoy) + (SaplamaBoy − 0.25)/2` = −8.49 (sokma boyunun ortası; 0.25 eksenel dayanak boşluğu)
  - `"DurEgim" = ((Strok + KenarEk) − (EksenY − 13.445 − PlungerBosluk)·((Strok + KenarEk)/(12.88 − EgilmeMerkeziX))^2/2) / (12.88 − EgilmeMerkeziX)` = 0.043951
  - `"DurBilezikCap@Tekerlek Taslağı" = 2·((EksenY − 12.445)·sqr(1 + DurEgim^2) − (TekerEn − TekerSolX + SagOmuzBoy + AksBoy + UcBoy + BilezikBoy − EgilmeMerkeziX)·DurEgim)`
  - 12.88 = SW3 plunger dış kenarı x, 12.445 = SW3 gövde üstü, 13.445 = plunger üstü (PCB sabitleri).
- DurBilezikCap 2.0 → **2.070910** (yuvarlanmaz; denklem sürer). Dur açısı 0.043922 rad (SW: −0.043945).
- Testler (hepsi geri alındı, hacim 2690.7878'e döndü): Strok 1.0 → DurBilezikCap 1.866329 (beklenen), UcCap 1.6; PlungerBosluk 0.3 → UcCap 1.4, bilezik 2.070712; TekerEn 8 → TekerSolX 4, kutu X −10.09 … 14.0 (simetrik), DYuzuX 7.64, hatasız; TekerCap 24 → OlukY 25.845.
- tek5'te TekerEn testi `Denklem-Yaz` ile yapıldığı için `"TekerEn@Tekerlek Taslağı" = 7` denklemi eklenip kaydedilmişti; tek6 sildi (sürücü ölçü denklemle kilitli kalmasın). Testler artık ölçüye `SetSystemValue3` ile yapılıyor.

### Plunger köşelerinde basılma (SW, `m1.log`)
- Tekerlek ↔ SW3 plunger kesişim kutusu y alt 12.705 → en çok basılan kenar **0.7405**; x 9.98 köşelerinde (temas çizgisi izdüşümü) **0.613**. Hesap: 0.740 / 0.613. Dur konumunda başka gövdeyle kesişim yok (yalnız SW3 plunger, bilerek).
- Ölçüm notu: x 12.88 köşesinde "alttan en yakın nokta" yöntemi bileziğe (Q x 13.13) düştü ve 0.961 verdi (yanlış yüz); o köşe için plunger kesişim kutusu esas alındı.

### Kontrol değerleri (bu tur)
- Hacim 2690.7197 → **2690.7878** (bilezik +0.0681 = π/4·(2.07091² − 2²)·0.3). Kesin kutu değişmedi: X −9.59 … 13.5, Y 3.456 … 25.434, Z −28.682 … −6.704; `Boyut` 23,1x22x22 aynı.
- Denklem sayısı 0 → 11. Rapor3: "KONTROL: sorun bulunmadı", katı gövde 1 (`Tekerlek`). Kayıt: KAYIT TAMAM (kopya testi 294 736 bayt), dosya 296 297 bayt; yeniden açılınca hacim 2690.7878, DurBilezikCap 2.07091, 11 denklem, hatasız.
- Bilezik Ø2.071 × 0.3 hâlâ FDM çözünürlük sınırında (§14 BİLGİ); eksenel boy değişmedi.
