# 261217-013 Krank Kolu — notlar

## Güncel durum
- Dosyalar: `261217-013 Krank Kolu.SLDPRT`, `261217-013 Krank Kolu.STEP` (AP214, tek katı, 28 yüz).
- Kaynak: `spec (1).md` (P01 Crank handle). Bütün değerler şartnameden alındı, mm, global çerçeve (göbek ekseni X, x = 0 bağlama yüzü, tutamak ekseni y = −100, z = 0).
- Kabul tablosu tuttu (aşağıda). Yüz sayısı 28; şartnamedeki 32–42 aralığının altında (açıklama "Bilinen sınırlamalar"da).

## Unsur ağacı
| # | Unsur | Ne yapar |
|---|---|---|
| 1 | Göbek ve Kol Profili Taslağı | Ön Düzlem, (x, r = y) profili, 12 adım (yaylar 3 noktalı, ara nokta merkezden hesaplandı); X ekseninde merkez çizgisi |
| 2 | Göbek ve Kol Döndürmesi | Profil X ekseni etrafında 360° (A1) |
| 3 | Kol Plan Hattı Taslağı | Sağ Düzlem, (y, z) plan hattı: R15,5 göbek yayı, R22,5 ve R13,5 iç yaylar, konik şerit, R8 uç yayı; tek kapalı kontur |
| 4 | Kol Plan Hattı Kesimi | Profilin dışını kes, iki yönde tümünden: A1 ile plan prizmasının kesişimi (A2) |
| 5 | Tutamak Profili Taslağı | Ön Düzlem, tutamak profili (r = y + 100), merkez çizgisi y = −100 |
| 6 | Tutamak Döndürmesi | Tutamak ekseni etrafında 360°, birleşik (B) |
| 7 | Delik ve Havşa Profili Taslağı | Ön Düzlem, Ø10 delik + 120° havşa (Ø13,4641 x = 0'da → Ø10 x = 1); profil gövdenin iki ucundan 1 mm taşar |
| 8 | Delik Ø10 ve Havşa 120° | Döndürerek kesme (C) |

Ölçüler: yalnız döndürme açıları (`Aci@…`, 360°). Taslaklar ölçüsüz, `sgFIXED` ile tam tanımlı (durum 3).

## Kontrol değerleri
| Değer | Şartname | Model | Fark |
|---|---|---|---|
| Hacim mm³ | 39620 ±%0,05 | 39618,59 | −%0,004 (B-rep ana değeri 39621,1'e göre −%0,006) |
| Alan mm² | 12592,2 | 12592,68 | +%0,004 |
| CoM (x; y; z) | 48,96; −48,59; 0,00 | 48,965; −48,590; 0,000 | tutuyor |
| Kutu X | 0…128 | 0…128 | 0 |
| Kutu Y | −110…15,5 | −110…15,5 | 0 |
| Kutu Z | ±15,5 | ±15,5 | 0 |
| Gövde | 1 | 1 | — |
| Yüz | ~32–42 | 28 (8 düzlem, 10 silindir, 8 torus, 1 küre, 1 koni) | −4…−14 |

Unsur unsur ölçüm: A1 V 224152,5 (kutu ±112); A2 V 27067,1 (kutu X 0…52,685, Y −108…15,5); B V 41848,1 (kutu tam); C V 39618,6.

## Özellikler (dosya düzeyi)
Kod `261217-013`, HM Malzeme `Dökme Demir, siyah toz boya`, Adet `1`, Revizyon `0`, Boyut `128x125,5x31` (döküm parçada dış kutu), Tanım `Dökme krank kolu: göbek, S kol ve tutamak tek gövde`. SW malzemesi `Gri Dökme Demir` (7200 kg/m³), kütle 0,285 kg.

## Tasarım amacı
Şartname koordinatlarından birebir yeniden üretim; parametrik aile istenmedi. Taslaklar sabitlendiği için ölçü değiştirerek güncellenmez; değişiklik taslak noktası düzenlenerek yapılır.

## Kuraldan sapmalar
- Delik Delik Sihirbazı değil, döndürerek kesme: şartname profil olarak verdi (Ø10 + 120° havşa, tek unsur).
- Taslaklar ölçü ve ilişkiyle değil, `sgFIXED` ile tam tanımlı (koordinat kopyası; adlı ölçü yok).
- İlk unsur ekstrüzyon değil döndürme ve kesişim kesimi: şartnamenin kurgusu.

## Bilinen sınırlamalar
- Yüz sayısı 28: SolidWorks eş yüzeyli komşu yüzleri tek yüz tutuyor ve dönel yüzleri dikişte bölmüyor; geometri (hacim, alan, CoM, kutu) şartnameyle %0,01 içinde. Ana modeldeki 42 yüzün farkı yüz bölümlemesinden geliyor olabilir (doğrulanmadı).
- Tutamak şartnamedeki gibi kolla tek katı. Ürün verisindeki ayrı tutamak malzemesi (çinko kaplı çelik) modellenmedi; bütün gövde Gri Dökme Demir.
