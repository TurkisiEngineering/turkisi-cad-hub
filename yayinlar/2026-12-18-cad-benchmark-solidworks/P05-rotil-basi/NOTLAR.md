# P05 Rotil başı, erkek şaft 1/2-20 — notlar

## Güncel durum
- Bitti. 2 parça + 1 montaj, hepsi şartnamenin global çerçevesinde (birim dönüşümü: inç × 25,4 → mm), kimlik konumunda.
- Dosyalar:
  - `261218-016 Rotil Gövdesi 1-2-20.SLDPRT` + `.STEP` (P01)
  - `261218-017 Rotil Bilyesi.SLDPRT` + `.STEP` (P02)
  - `261218-018 Rotil Başı Montajı.SLDASM` + `.STEP` (iki gövde, sabitli, mate yok)
- Kabul tablosu: P02 birebir; P01 bütün ölçütlerde tolerans içinde (hacim −%0,08); ayrıntı aşağıda.
- Kontrol.Rapor3: iki parçada "sorun bulunmadı" (P01'de helis adı düzeltildikten sonra).

## Unsur ağaçları

### 261218-016 Rotil Gövdesi 1-2-20 (P01)
| # | Unsur | Ne yapar |
|---|---|---|
| 1 | Şaft Profili Taslağı (Ön Düzlem) | (r, y) yarım kesit: y −1,625…0, r 0,25, alt uç 45° pah (r 0,205 → 0,25, y −1,625 → −1,58) |
| 2 | Şaft ve Uç Pahı (Döndür, Y ekseni) | şaft gövdesi + uç pahı (modellenmiş dişte pah dişten önce) |
| 3 | Diş Başlangıç Düzlemi (Üst Düzlem ofseti, y = −1,7469; gizli) | helis tabanı; y0 = 0,0031 − 35 × 0,05 |
| 4 | Diş Helisi Taslağı | daire r 0,2375 |
| 5 | Diş Helisi (1-2-20 UNF) (gizli) | hatve 0,05, 36 tur, yükseklik 1,8, başlangıç açısı 90° → +X'ten (z = 0) başlar, +Y'ye sağ el |
| 6 | Diş Yivi Profili Taslağı (Ön Düzlem, +X) | yiv: kök r 0,21752, düz 0,00625; 30° yanaklar r 0,25'e; r 0,25 → 0,26 düz uzatma (kesimin temiz çıkması için) |
| 7 | Helisel Diş 1-2-20 UNF (süpürerek kes) | 1/2-20 sağ el tek ağız diş, y −1,7469…+0,0531 boyunca |
| 8 | Göz ve Boyun Profili Taslağı | 45° diş çıkış konisi (r 0,21752, y −0,03248 → r 0,25, y 0) + boyun yayı R0,5 (merkez r 0,75, y 0) + göz küresi R0,75 (merkez y 1) |
| 9 | Göz Küresi ve Boyun (Döndür) | F1+F2; alttaki koni yivi r < 0,25 + y bölgesinde doldurur (diş çıkışı) |
| 10 | Yan Düzlükler Taslağı (Sağ Düzlem, iki kontur ±z) | |z| ≥ 0,22656 (y ≥ 0,09062) ve eğim z = 0,25 − 0,25866·y (y 0…0,09062) |
| 11 | Yan Düzlükler ve Boyun Eğimleri (Kes, x 0…+1 tek yön) | F3'ün x ≥ 0 yarısı |
| 12 | Yan Düzlükler Aynası (Sağ Düzlem'e göre) | F3'ün x ≤ 0 yarısı |
| 13 | Bilye Yuvası Taslağı | yarım daire R0,5625, merkez (0, 1) |
| 14 | Bilye Yuvası R0,5625 (Döndürerek kes) | F4 küresel yuva |

Ölçü adları: `Aci` (döndürmeler), `Ofset` (düzlem), helis `Yukseklik / Hatve / Tur / BaslangicAci`, `Derinlik` (yan düzlük kesimi). Taslaklar sabitlenmiş (sgFIXED), durum 3.

### 261218-017 Rotil Bilyesi (P02)
| # | Unsur | Ne yapar |
|---|---|---|
| 1 | Bilye ve Burç Profili Taslağı (Sağ Düzlem) | eksen y = 1 (Z'ye paralel): burç r 0,35, z ±0,625; küre yayı R0,5625, kesişim |z| = 0,44035 |
| 2 | Bilye ve Aralık Burçları (Döndür) | dolu gövde |
| 3 | Bilye Deliği Taslağı (Ön Düzlem) | daire Ø0,5, merkez (0, 1) |
| 4 | Bilye Deliği (Kes, orta düzlem 1,5) | boydan boya delik (iç çap: Kes-Ekstrüzyon) |
| 5 | Delik Pahları 0,025x45° (Pah) | iki uçtaki delik ağzı (r 0,25 → 0,275) |

Ölçü adları: `Aci`, `Derinlik`, `PahMesafe`, `PahAci`.

### 261218-018 Rotil Başı Montajı
İki bileşen `AddComponents3` ile kimlik dönüşümüyle eklendi ve sabitlendi (statik, mate yok). Özellikler: `Kod`, `Revizyon` 0, `Tanım`, `Adet` 1, `HM Malzeme` "Muhtelif", `Boyut` 38,1x85,73x31,75.

## Kabul tablosu karşılaştırması (SolidWorks, doğruluk 2; inç)

| Gövde | Ölçüt | Hedef | Model | Fark |
|---|---|---|---|---|
| P01 | Hacim | 0,69442 in³ (11379,47 mm³) | 0,69385 in³ (11370,17 mm³) | −9,30 mm³ (−%0,082) ✓ |
| P01 | Alan | 9,8350 in² | 9,8304 in² | −%0,047 |
| P01 | CoM | (0, 0,1926, 0) | (0,0000, 0,1936, 0,0000) | y +0,0010 ✓ (≤ 0,02) |
| P01 | Kutu | X ±0,75, Y −1,625…1,75, Z ±0,25 | aynı (GetExtremePoint) | 0 ✓ |
| P01 | Yüz | 85 (bilgi) | 15 | SW tam dönel ve helisel yüzleri tek yüzde tutuyor |
| P02 | Hacim | 0,59227 in³ (9705,56 mm³) | 0,59227 in³ (9705,56 mm³) | 0 ✓ |
| P02 | Alan | 6,2209 in² | 6,2209 in² | 0 |
| P02 | CoM | (0, 1, 0) | (0,0000, 1,0000, 0,0000) | 0 ✓ |
| P02 | Kutu | X ±0,5625, Y 0,4375…1,5625, Z ±0,625 | aynı | 0 ✓ |
| P02 | Yüz | 14 gerçek (bilgi) | 8 | aynı neden |
| Montaj | Toplam hacim | 1,28669 in³ | 1,28612 in³ | −%0,044 |
| Montaj | Toplam alan | 16,0559 in² | 16,0513 in² | −%0,029 |
| Montaj | CoM (hacim ağırlıklı) | (0, 0,5642, 0) | (0, 0,5650, 0) | y +0,0008 |
| Montaj | Kutu | X ±0,75, Y −1,625…1,75, Z ±0,625 | aynı | 0 |
| Montaj | Girişim | 0,0000 mm³ | yok (çakışıklık girişim sayılmadı) | ✓ |

Kilit işlev kontrolleri: toplam boy 3,375; bilye merkezi–şaft ucu 2,625; diş boyu 1,625; göz Ø1,5; gövde kalınlığı 0,45312; bilye Ø1,125; delik Ø0,5; burçlarda toplam kalınlık 1,25 — hepsi modelde.

**Diş fazı ve el (yüzey sondası, gövde ∩ 0,004 in küp):** +X tarafında kök düzü merkezi y = 0,0031 − 0,05k boş (dolu oranı 0,000), tepe düzü y = −0,0219 − 0,05k dolu (1,000) — k = 2, 10, 25; −Z tarafında kök y = 0,0156 − 0,05k boş, aynı y'de +Z dolu → sağ el. Çıkış konisi içi (r 0,235, y −0,005; +X ve +Z) dolu.

**P01 hacim farkının ayrıştırılması:** şartnamenin metnini sayısal olarak (y dilimleri + yivin ortalama kaldırması) hesapladım: 0,69393 in³. SolidWorks modeli 0,69385 (fark 0,00008, uç pahındaki fazdan). Kabul tablosunun 0,69442 değeriyle +0,0005 in³ (+%0,07) fark şartname metninde yazan geometriyle de var; asıl modelin yivi metindekinden biraz küçük olabilir. Tolerans (%0,5) içinde, düzeltilmedi.

## Kararlar
1. **Malzeme:** P01 "alloy steel" → SW `Alaşım Çelik`; P02 "bearing steel" → SW'de 52100 yok, en yakın `Alaşım Çelik`. `HM Malzeme`: "Alaşımlı çelik, çinko kaplı" / "Rulman çeliği, krom kaplı" (kaplama modellenmedi).
2. **P01 unsur sırası:** şaft → diş → göz/boyun → yan düzlükler → yuva. Diş çıkışı ("koni içinde kesilmez") göz/boyun döndürmesinin alt ucuna 45° koni (r = 0,25 + y, y −0,03248…0) konarak sağlandı: o koni dişten sonra eklendiği için yivi koni içinde doldurur. Böylece çok gövdeli araç gövdesi gerekmedi.
3. **Diş yivi profili** kök r 0,21752'den tepe r 0,25'e kadar şartnamedeki gibi; r 0,25–0,26 arası yalnız kesimin dışarı taşması için (gövdede etkisi yok). Helis y −1,7469'da (gövdenin altında, kök merkezi fazında) başlar, y +0,0531'de biter (koni/boyun bölgesi).
4. **Yan düzlükler:** iki yönlü kesme (tümünden, kör, orta düzlem) ve x = +1 ofset düzleminden tek yönlü kesme null döndü. Neden: eğim düzlemi y = 0'da şaftın r 0,25 tepesine teğet değiyor (şartnamede de böyle: "the slope just reaches the shank crest radius"). x ≥ 0 yarısı tek yönlü kesimle tuttu, öteki yarı Sağ Düzlem aynası. ±z iki kontur tek taslakta.
5. **P02 delik** Kes-Ekstrüzyon (gövde iç çapı kuralı), pah sonda tek unsurda.
6. **Boyut:** sipariş ölçüsü şartnamede yok; dış ölçü yazıldı (mm): P01 `38,1x85,73x12,7`, P02 `28,58x28,58x31,75`, montaj `38,1x85,73x31,75`.
7. **Montaj** statik: bileşenler kimlik dönüşümüyle eklenip sabitlendi; bilye dönmez (şartnamede durdurucu yok, döndürme açık değil).
8. P02'deki ~120 sıfır alanlı yozlaşmış yüz (dışa aktarma artığı) şartnamenin dediği gibi yok sayıldı.

## Sapmalar ve açık kalanlar
- P01 hacmi −%0,082, CoM y +0,0010 (tolerans içinde; neden yukarıda).
- Yüz sayıları kaynaktan düşük (bilgi sütunu).
- Taslaklar ölçüyle değil sabitleme ile tam tanımlı (benchmark kurucusunun yöntemi); tasarım amacı testi yapılmadı.
- Teknik resim yok (görev kuralı).
