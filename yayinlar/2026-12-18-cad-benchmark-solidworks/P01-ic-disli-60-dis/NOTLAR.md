# 261217-015 İç Dişli M0,5 Z60 (P01)

## Güncel durum

- Parça `261217-015 İç Dişli M0,5 Z60.SLDPRT` ve aynı adlı STEP (AP203, 1 katı, 365 yüz) bu klasörde. Teknik resim yok.
- Şartname (`spec.md`) §5 kabul değerleri tutuyor (aşağıdaki tablo). `Kontrol.Rapor3`: sorun bulunmadı.
- Malzeme: SolidWorks `AISI 1045 Çelik, soğuk çekilmiş` (Türkçe veritabanında tek AISI 1045 adı); `HM Malzeme` = `Çelik, siyah oksit`.
- Özellikler dosya düzeyinde: `Kod` 261217-015, `Adet` 1, `Revizyon` 0, `Tanım` "İç düz dişli m0,5 z60 20°", `Boyut` Ø50x5, `HM Malzeme`.

## Unsur ağacı

| # | Unsur | Ne yapar |
|---|---|---|
| 1 | Halka Taslağı → Halka Gövdesi | Ön Düzlem'de iki eş merkezli daire (DisCap Ø50, UcCap Ø29), orta düzlem ekstrüzyon Genislik 5 (Z −2,5…2,5) |
| 2 | Uç Radyusları R0,16775 | İç silindirin iki kenarı (r 14,5, Z ±2,5); şartnamenin sırasıyla dişlerden önce, dişler bunu kırpar (F5) |
| 3 | Diş Boşluğu Taslağı → Diş Boşluğu | +3°'de ortalı boşluk: iki evolvent yanak (global değişkenli denklemli eğri, t = 0…TKok), kök yayı (KokCap Ø31,25), temel daire yayı (TemelCap Ø28,19078) ile kapalı; iki yönde tümünden kesme |
| 4 | Dişli Ekseni (gizli) | Üst ∩ Sağ Düzlem = Z ekseni |
| 5 | Diş Boşlukları Deseni | Z çevresinde DesenAdedi 60 × BolumAcisi 6° |
| 6 | Kök Radyusları R0,16775 | Yalnız −3°'deki boşluğun iki kök köşesi (şartname F4) |

## Ölçüler ve denklemler

Global değişkenler: `Modul` 0,5; `DisSayisi` 60; `BasincAcisi` 20; türetilenler `TemelYaricap` = Modul·DisSayisi/2·cos(BasincAcisi) = 14,09539; `Beta` = π/(2z) − inv(20°) = 0,0112756 rad (yanağın temel dairedeki açısı); `TKok` = √((r_kök/r_temel)² − 1) = 0,478344 (eğri parametresinin kök dairesindeki değeri).

| Ölçü | Değer | Yer | Bağ |
|---|---|---|---|
| DisCap | 50 | Halka Taslağı | bağımsız |
| UcCap | 29 | Halka Taslağı | = Modul·(DisSayisi − 2) |
| Genislik | 5 | Halka Gövdesi | bağımsız |
| UcRadyus | 0,16775 | Uç Radyusları | bağımsız |
| KokCap | 31,25 | Diş Boşluğu Taslağı | bağımlı (referans) ölçü; değeri eğriden gelir |
| TemelCap | 28,19078 | Diş Boşluğu Taslağı | bağımlı (referans) ölçü |
| DesenAdedi | 60 | Diş Boşlukları Deseni | = DisSayisi |
| BolumAcisi | 6° | Diş Boşlukları Deseni | = 360/DisSayisi |
| KokRadyus | 0,16775 | Kök Radyusları | bağımsız |

Yanak denklemleri (taslak, mm, t radyan): +Y yanağı x = TemelYaricap·(cos(Beta+t) + t·sin(Beta+t)), y = TemelYaricap·(sin(Beta+t) − t·cos(Beta+t)); öbür yanak bunun 3° doğrusuna göre aynası, γ = 2π/DisSayisi − Beta − t ile x = TemelYaricap·(cos γ − t·sin γ), y = TemelYaricap·(sin γ + t·cos γ).

Tasarım amacı: Modul, DisSayisi, BasincAcisi değişince uç çapı, evolventler, kök çapı ve desen birlikte değişir; DisCap ve Genislik ayrıdır. Sınandı: Modul 0,6 → hacim 4712,33 mm³ (elle hesap 4712,30 + F4 ≈ 4712,33), rebuild hatası yok, yanak r = 18'deki evolvent noktasında 0,000015 mm; Modul 0,5'e dönünce değerler aynen geri geldi.

## Kontrol değerleri (şartname §5)

| | Hedef | Model |
|---|---|---|
| Hacim | 6272,1 (tam yeniden çizim 6272,17) | 6272,183 (SW en yüksek doğruluk, `GetMassProperties2` doğruluk 2); 6272,169 (ince STL üçgenleme); varsayılan doğrulukta 6271,423 (−0,75; B-spline yanak yüzlerinde integral hatası, şartnamedeki 6258,3 notunun küçüğü) |
| Alan | 4231,20 | 4231,203 |
| Ağırlık merkezi | (0, 0, 0) ±0,001 | (0,00008; 0,00000; 0,00000) |
| Kutu | X/Y ±25, Z ±2,5 | X/Y ±25,0000, Z ±2,5000 (kesin, GetExtremePoint) |
| Yüz | 370 (bilgi) | 365: 2 düzlem, 123 silindir (dış 1 + uç 60 + kök 60 + F4 2), 120 torus (F5 uç radyusları), 120 B-spline yanak |
| Kütle | – | 0,0492 kg (AISI 1045) |

Ara ölçümler: F1 6514,8778 (π·(25² − 14,5²)·5 = 6514,8778); F2 −1,1032 (elle 1,1032); tek boşluk 4,0398 mm³ kaldırdı (varsayılan doğruluk; elle 4,0396 − F2 payı 0,0126 = 4,0270, fark integral hatası); desen 60 × tek = 242,3870, birebir; F4 merkezleri (15,43767; −0,77774) ve (15,43440; −0,84019), şartnameyle aynı.

Evolvent kontrol noktaları (şartname tablosu, noktadan model yüzeyine en kısa uzaklık): r 14,5 / 14,75 / 15 / 15,25 / 15,5 / 15,625'te +X dişinin iki yanağında, 180° dişinde ve z = 2,4'te en çok 0,000019 mm. −X yanağının kök noktası (15,61026; −0,67864) F4 radyusunun içinde kaldığı için 0,031 mm (beklenen). F4 teğet noktaları en çok 0,0000014 mm.

## Bilinen sınırlamalar ve sapmalar

- Radyuslar sonda değil: Uç Radyusları şartname sırasıyla dişlerden önce (dişler kırpınca F5 oluşur). Skill §2 "radyus sonda" kuralından bilerek sapma.
- Denklemli eğriler `sgFIXED` ile sabit: SolidWorks denklemli eğriye taşınma serbestliği bırakıyor; konum denklemden geldiği için eğriler sabitlendi, KokCap ve TemelCap bu yüzden bağımlı ölçü. Global değişken değişince eğriler yine güncelleniyor (Modul sınaması).
- Kök Radyusları −3° boşluğun desen örneğinin kenarlarına bağlı: DisSayisi değişirse bu örnek kaybolabilir ve unsur hata verebilir (DisSayisi ile sınanmadı; şartnamedeki kaynak durumu).
- Yüz sayısı 365, şartnamedeki bilgi değeri 370; fark yanak/uç yüzlerinin master'da bölünmüş olmasından olabilir, geometri farkı ölçülmedi.
