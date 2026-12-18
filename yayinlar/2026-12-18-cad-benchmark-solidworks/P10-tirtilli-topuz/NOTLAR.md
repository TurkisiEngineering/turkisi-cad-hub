# P10 Tırtıllı topuz (dişli burçlu kavrama topuzu): notlar

## Güncel durum

- Şartname: `spec.md` (P10, birim inç; model mm, girişler inç kurucu ile ×25,4). Çerçeve şartnamedeki gibi: Z = topuz ekseni, kubbe +Z, bütün gövdeler yerinde (birim dönüşüm).
- Dosyalar (proje dışı tarih kodu, kayıt anında kilit altında en büyük `261218-*` + 1):

| Kod | Dosya | Şartname ID | SW malzemesi | `HM Malzeme` |
|---|---|---|---|---|
| 261218-004 | `261218-004 Topuz Gövdesi.SLDPRT` + `.STEP` | P01 | PP Homopolimer | Polipropilen |
| 261218-005 | `261218-005 Topuz Kaplaması.SLDPRT` + `.STEP` | P02 | Kauçuk | Kauçuk |
| 261218-006 | `261218-006 Dişli Burç 3-8-16x0,5.SLDPRT` + `.STEP` | P03 | Pirinç | Pirinç |
| 261218-007 | `261218-007 Tırtıllı Topuz Montajı.SLDASM` + `.STEP` | montaj | — | Muhtelif |

- Özellikler (dosya düzeyinde): `Kod` (yalnız kod), `Adet` 1, `Revizyon` 0, `Tanım`, `HM Malzeme`, `Boyut`. `Boyut` = dış ölçü (sipariş ölçüsü şartnamede yok): gövde `Ø2,4x1,315 in`, kaplama `Ø2,52x0,86 in`, burç `Ø0,53125x0,5 in`, montaj `Ø2,52x1,375 in` (parantezde mm).
- Montaj statik: üç bileşen `AddComponents3` ile birim dönüşümle eklendi ve sabitlendi, mate yok. Girişim denetimi: girişim yok (yalnız temas).
- Kabul tablosu tutuyor (aşağıda). Teknik resim yok (görev gereği).

## Kabul tablosu karşılaştırması (SW, kütle özellikleri doğruluk 2)

| Gövde | Ölçü | Şartname | Model | Fark |
|---|---|---|---|---|
| P01 gövde | Hacim mm³ | 33952,27 | 33952,405 | +0,13 (+0,0004 %) |
| | Alan mm² | 16103,22 | 16103,259 | +0,04 |
| | CoM in | 0, 0, 0,07567 | 0, 0, 0,07567 | 0 |
| | Kutu in | ±1,2 · −0,695..0,62 | ±1,2 · −0,695..0,62 | 0 |
| | Yüz (bilgi) | 123 | 118 | −5 |
| P02 kaplama | Hacim mm³ | 11952,84 | 11952,831 | −0,01 |
| | Alan mm² | 16685,26 | 16685,265 | 0 |
| | CoM in | 0, 0, 0,22687 | 0, 0, 0,22687 | 0 |
| | Kutu in | ±1,26 · −0,18..0,68 | ±1,26 · −0,18..0,68 | 0 |
| | Yüz (bilgi) | 292 | 255 | −37 |
| P03 burç | Hacim mm³ | 1038,98 | 1038,358 | −0,62 (−0,06 %) |
| | Alan mm² | 1216,21 | 1217,087 | +0,88 (+0,07 %) |
| | CoM in | −0,00012, −0,00032, −0,43003 | −0,00011, −0,00027, −0,43000 | ≤ 0,00005 |
| | Kutu in | ±0,265625 · −0,68..−0,18 | ±0,265625 · −0,68..−0,18 | 0 |
| | Yüz (bilgi) | 27 | 9 | −18 |
| Montaj | Hacim mm³ | 46944,09 | 46943,59 | −0,50 (−0,001 %) |
| | Alan mm² | 34004,70 | 34005,61 | +0,91 |
| | CoM in (hacim ağırlıklı) | 0, 0, 0,10298 | 0, 0, 0,1030 | 0 |
| | Kutu in | ±1,26 · −0,695..0,68 | ±1,26 · −0,695..0,68 | 0 |

- Montaj CoM'u şartnamede hacim ağırlıklıdır; SolidWorks'ün montaj kütle özelliği malzeme yoğunluklarıyla (PP, kauçuk, pirinç) ağırlıklandırır ve z 0,02504 verir. Karşılaştırma bileşen hacimleriyle yapıldı.
- Yüz sayısı farkı bilgi niteliğinde: SolidWorks eş yüzeyli parçaları birleştiriyor (ör. burçta helisel yüzler tek yüz, toplam 9; ana kaynakta parçalı serbest form yüzler).

## Unsur ağaçları

### 261218-004 Topuz Gövdesi (P01)
1. `Ana Gövde Profili Taslağı` → `Ana Gövde` (döndürme, C1 profili; Üst Düzlem, eksen Z).
2. `Alt Boşluk Taslağı` → `Alt Boşluk (Lci)` (Lci prizması z −0,12..0,35 kesim).
3. `Tavan Pahı Taslağı` → `Tavan Pahı ve Basamağı` (döndürme ekleme: 45° tavan konisinin ve z 0,26 basamağının üstü geri dolar; böylece K2 Lci ile kırpılmış olur).
4. `Baş Oyukları Taslağı` → `Baş Oyukları 8xR0,33` (C2, iki yönde tümünden kesim).
5. `Göbek Konisi Taslağı` → `Göbek Konisi` (3° göbek konisi z −0,12..0,35, boşluktan geri eklenir).
6. `Nervürler Taslağı` → `Nervürler 8x0,05` (8 kollu yıldız, kol ucu r 1,15 çember duvarı içinde, z −0,12..0,35 birleşik ekstrüzyon; tavanın üstü zaten dolu olduğundan nervür üstü tavanı izler).
7. `Burç Yuvası ve Konik Delik Taslağı` → `Burç Yuvası ve Konik Delik` (C4 döndürerek kesim, R0,015 ağız yuvarlatması profilde).
8. `Göbek Uç Sırtı Taslağı` → `Göbek Uç Sırtı` (C5, r 0,385417..0,505208, z −0,695..−0,68).
Ara ölçümler: C1 3,6488 → C3a 1,9650 → C3b 2,0239 → C2 1,8085 → C3c 2,4648 → C3d 2,5429 → C4 2,0669 → C5 2,0719 in³.

### 261218-005 Topuz Kaplaması (P02)
1. `Kaplama Dış Hattı Taslağı` → `Kaplama Dış Gövdesi (Lo)` (Lo, R0,1 köşeli; z −0,18..0,5).
2. `Kaplama İç Hattı Taslağı` → `Kaplama İç Boşluğu (Li)` (Li, R0,1 köşeli; z −0,25..0,26 kesim).
3. `Kenar Radyusları R0,06` (S2: alt dış, üst dış, alt iç halka; 3 × 32 kenar, tek unsur).
4. `Kaplama Kubbesi Taslağı` → `Kaplama Kubbesi` (S3 döndürme).
5. `Tavan Boşluğu Taslağı` → `Tavan Boşluğu (Lci)` (S4, z 0,26..0,35).
6. `Üst Açıklık Taslağı` → `Üst Açıklık` (S4, döndürerek kesim).
7. `Topuz Gövdesi (eklenen parça)` (Parça Ekle: `261218-004`; SW unsuru dosya adıyla `261218-004 Topuz Gövdesi2` gösteriyor) → `Gövdeyi Çıkar` (Birleştir/çıkar).
Ara ölçümler: S1a 3,1468 → S1b 1,7577 → S2 1,7397 → S3 2,1279 → S4a 1,8055 → S4b 1,6173 → son 0,7294 in³.

### 261218-006 Dişli Burç 3-8-16x0,5 (P03)
1. `Burç Gövdesi Taslağı` → `Burç Gövdesi` (boru, iç çap = diş tepe çapı Ø0,293811).
2. `Havşalar Taslağı` → `Havşalar 90°` (iki uç, 45° koniler; koni r 0,1875'in içine de devam ederek dişi keser).
3. `Diş Başlangıç Düzlemi` (Ön Düzlem −0,754218; gizli) → `Diş Helisi Taslağı` → `Diş Helisi 3-8-16 Sağ` (hatve 0,0625, 11 tur, sağ el; başlangıç noktası (0,17; 0; −0,754218) yani θ = 0, eğri noktalarından doğrulandı; gizli).
4. `Diş Yivi Profili Taslağı` (Üst Düzlem, θ = 0 yarı düzlemi) → `İç Diş 3-8-16 UNC` (süpürme kesme; kök düzlüğü merkezi z = −0,754218 = −0,379218 − 6·0,0625).
Ölçü adları: helis `Yukseklik`, `Hatve`, `TurSayisi`, `BaslangicAcisi`; döndürmeler `Aci`; ekstrüzyonlar `Derinlik`, `Derinlik2`, `BaslangicOfseti`; düzlem `Ofset`; radyus `Radyus`.

## Kararlar

1. Malzeme: polipropilen → `PP Homopolimer` (sert gövde için homopolimer), kauçuk → `Kauçuk`, pirinç → `Pirinç` (Türkçe sldmat'ta doğrulandı).
2. Unsur sırası şartnamenin geometrisine göre: C3 boşluğu "Lci prizması z −0,12..0,35 kes + koni üstünü geri döndür + göbeği geri döndür + nervürleri ekle" ile kuruldu (K = (K1 ∪ K2) − göbek − nervür ile aynı geometri). Oyuk kesimi (C2) tavan dolgusundan sonra, çünkü dolgu döndürmesi oyuk bölgesini de doldurur.
3. Kaplamada radyuslar (S2) kubbeden ve kesimlerden önce: şartname sırası (S1 → S2 → S3 → S4). Kullanıcı standardındaki "radyus sonda" kuralından bilerek sapma: üst dış halkanın radyusu kubbe tabanına (r 1,06) teğet değdiği için sonradan seçmek riskli.
4. Kaplamadaki "gövdeyi çıkar" adımı, gövde parçasını Parça Ekle ile alıp Birleştir/çıkar ile yapıldı. Kaplama dosyası `261218-004 Topuz Gövdesi.SLDPRT`'ye dış başvuru tutar; gövde değişirse kaplama da değişir (iç yüzler gövdeyle eş kalır).
5. Burç havşası: koni (r = 0,21875 − derinlik) r 0,1875'te durmaz, tepe çapına kadar sürer ve dişi keser ("the cones cut through the thread"). Kontrol: koni 0,1875'te dursaydı hacim uçta yaklaşık +6,8 mm³ artardı; ölçülen −0,62 mm³ fark bunu dışlar.
6. Burçta modellenmiş diş, havşalar dişten önce (kullanıcı kararı: modellenmiş dişte pah dişten önce).
7. Taslaklar sabitlenerek tam tanımlı (durum 3; kanıtlı kurucu `MB.cs`, inç girdili).

## Sapmalar ve açık kalanlar

- P03 burç hacmi −0,62 mm³ (−0,06 %), alanı +0,88 mm² (+0,07 %), CoM y −0,00027 (hedef −0,00032). Faz ve el doğru (CoM işaretleri ve büyüklükleri tutuyor). Kalan küçük fark büyük olasılıkla helisel yüzlerin temsili (ana kaynakta serbest form, burada süpürme); düzeltilmedi.
- P02'de Rapor3 7 "varsayılan ad" sayıyor: hepsi eklenen parça unsurunun içindeki SW alt klasörleri (`Yüzey Gövdeleri1`, `Katı Gövdeler1`, `Eksen1`, `Düzlemler1`, `Çizimler1`, `Klasör4`) ve eklenen parça unsurunun kendisi (SW kayıtta dosya adına döndü). Geometri ve öteki denetimler temiz.
- Yüz sayıları şartnameden az (118/123, 255/292, 9/27): bilgi; SW yüz birleştirmesi.
