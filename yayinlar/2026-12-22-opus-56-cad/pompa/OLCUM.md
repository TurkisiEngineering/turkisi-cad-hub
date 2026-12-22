# Pompa tahriki · 37 kontrol satırı

[Modele dön](README.md) · [Kaydedilen CAD değerleri](measured-r1.json)

Hesap ile yeniden açılan modelin CAD ölçümleri karşılaştırılmıştır. Fark, CAD değerinden hesap değerinin çıkarılmasıyla bulunur.

X(θ) = 25·cosθ + √(100² - 25²·sin²θ), θ +X'ten, +Z'den bakınca saat yönünün tersine artı.

## Konum ve strok

| id | büyüklük | hesap | CAD ölçümü | fark | tolerans | birim | sonuç | ölçüm yöntemi |
|---|---|---|---|---|---|---|---|---|
| D88 | piston pimi X, krank 0° | 125.0000 | 125.0000 | +0.0000 | ±0.10 | mm | GEÇTİ | joint.drive 0°, geri okunan 0.0°, model.faces PistonPimi silindir origin X |
| D89 | piston pimi X, krank 90° | 96.8246 | 96.8246 | +0.0000 | ±0.10 | mm | GEÇTİ | joint.drive 90°, geri okunan 90.0°, model.faces PistonPimi silindir origin X |
| D90 | piston pimi X, krank 180° | 75.0000 | 75.0000 | +0.0000 | ±0.10 | mm | GEÇTİ | joint.drive 180°, geri okunan 180.0°, model.faces PistonPimi silindir origin X |
| D91 | piston pimi X, krank 270° | 96.8246 | 96.8246 | +0.0000 | ±0.10 | mm | GEÇTİ | joint.drive 270°, geri okunan 270.0°, model.faces PistonPimi silindir origin X |
| D92 | piston pimi X, krank 360° | 125.0000 | 125.0000 | +0.0000 | ±0.10 | mm | GEÇTİ | joint.drive 360°, geri okunan 360.0°, model.faces PistonPimi silindir origin X |
| D96 | strok | 50.0000 | 50.0000 | +0.0000 | ±0.10 | mm | GEÇTİ | ölçülen X(0°) eksi X(180°) |
| D97 | 90° konumunun strok ortasından farkı | -3.1754 | -3.1754 | +0.0000 | ±0.10 | mm | GEÇTİ | ölçülen X(90°) eksi (X(0°) + X(180°)) / 2 |
| D98 | iletim açısının 90°'den en büyük sapması | 14.4775 | 14.4775 | +0.0000 | ±0.07 | ° | GEÇTİ | 73 açıda Biyel iki göz ekseninden geçen doğrunun X ekseniyle açısı, en büyüğü 90°'de |

## Girişim taraması, 0°..360°, 5° adım

| id | büyüklük | hesap | CAD ölçümü | fark | tolerans | birim | sonuç | ölçüm yöntemi |
|---|---|---|---|---|---|---|---|---|
| D118 | taranan krank açısı sayısı | 73 | 73 | +0 | 0 | adet | GEÇTİ | sürülüp sonucu kaydedilen farklı istenen açılar sayıldı |
| D119 | denetlenen çift ve açı birleşimi sayısı | 1533 | 1533 | +0 | 0 | adet | GEÇTİ | duruş başına joint.drive + inspect.interference ham sayaçları ve geri okunan açı denetlendi, koşulu tutan her duruş için 21 çift toplandı; tutmayan duruş: yok |
| D120 | çakışma hacmi 0'dan büyük çift ve açı birleşimi sayısı | 0 | 0 | +0 | 0 | adet | GEÇTİ | 73 açıda joint.drive + inspect.interference, volume_mm3 > 0 olan çiftler: yok |
| D121 | denetlenemeyen çift ve açı birleşimi sayısı | 0 | 0 | +0 | 0 | adet | GEÇTİ | ham sayaç ya da açı koşulu tutmayan duruşlar × 21: yok |

## En küçük boşluklar

| id | büyüklük | hesap | CAD ölçümü | fark | tolerans | birim | sonuç | ölçüm yöntemi |
|---|---|---|---|---|---|---|---|---|
| D106 | mil / yatak radyal boşluğu | 0.1500 | 0.1500 | +0.0000 | ±0.10 | mm | GEÇTİ | 73 açıda inspect.clearance Kilavuz / Mil, en küçüğü 5°'de |
| D107 | krank pimi / büyük göz radyal boşluğu | 0.1500 | 0.1500 | +0.0000 | ±0.10 | mm | GEÇTİ | 73 açıda inspect.clearance KrankPimi / Biyel, en küçüğü 315°'de |
| D108 | piston pimi / küçük göz radyal boşluğu | 0.1500 | 0.1500 | +0.0000 | ±0.10 | mm | GEÇTİ | 73 açıda inspect.clearance Biyel / PistonPimi, en küçüğü 190°'de |
| D109 | piston / kılavuz radyal boşluğu | 0.1500 | 0.1500 | +0.0000 | ±0.10 | mm | GEÇTİ | 73 açıda inspect.clearance Kilavuz / Piston, en küçüğü 5°'de |
| D110 | krank / göbek eksenel boşluğu | 1.0000 | 1.0000 | +0.0000 | ±0.10 | mm | GEÇTİ | 73 açıda inspect.clearance Kilavuz / Krank, en küçüğü 320°'de |
| D111 | biyel / krank eksenel boşluğu | 1.0000 | 1.0000 | +0.0000 | ±0.10 | mm | GEÇTİ | 73 açıda inspect.clearance Krank / Biyel, en küçüğü 0°'de |
| D112 | biyel / piston cebi eksenel boşluğu | 1.0000 | 1.0000 | +0.0000 | ±0.10 | mm | GEÇTİ | 73 açıda inspect.clearance Biyel / Piston, en küçüğü 220°'de |
| D113 | fatura / plaka eksenel boşluğu | 1.0000 | 1.0000 | +0.0000 | ±0.10 | mm | GEÇTİ | model.faces Kilavuz plaka alt düzlemi Z eksi Mil fatura üst düzlemi Z, kayıtlı duruş |
| D114 | biyel gövdesi / kılavuz ağzı en küçük boşluğu | 1.8270 | 1.8270 | +0.0000 | en az 1.00 mm | mm | GEÇTİ | 73 açıda inspect.clearance Kilavuz / Biyel, en küçüğü 70°'de |
| D115 | biyel gövdesi / piston cebi ağzı yan boşluğu | 2.0872 | 2.0872 | +0.0000 | en az 1.00 mm | mm | GEÇTİ | joint.drive 90°, model.faces Biyel yan düzleminden Piston cebi ağız kenarına (x=78.82458365518703, y=13.0) dik uzaklık, iki yanın küçüğü; öbür yan 11.08719587517406 |
| D116 | piston pimi uçları / kılavuz deliği en küçük boşluğu | 1.5345 | 1.5345 | +0.0000 | en az 1.00 mm | mm | GEÇTİ | 73 açıda inspect.clearance Kilavuz / PistonPimi, en küçüğü 265°'de |
| D117 | krank ucu / kılavuz bloğu boşluğu, krank 0° | 7.0000 | 7.0000 | +0.0000 | ±0.10 | mm | GEÇTİ | model.faces Kilavuz blok krank tarafı düzlemi X eksi inspect.measure Krank bbox X maks, kayıtlı duruş |

## Katılar, hacim ve sınır kutusu, krank 0°

| id | büyüklük | hesap | CAD ölçümü | fark | tolerans | birim | sonuç | ölçüm yöntemi |
|---|---|---|---|---|---|---|---|---|
| V0 | katı sayısı | 7 | 7 | +0 | 0 | adet | GEÇTİ | inspect.measure, closed=true ve hacmi olan gövdeler: Kilavuz, Mil, Krank, KrankPimi, Biyel, Piston, PistonPimi |
| V1 | toplam hacim | 527210.566 | 527210.566 | +0.000 | ±0.02% | mm³ | GEÇTİ | inspect.measure, gövdelerin volume_mm3 toplamı |
| V2 | sınır kutusu X, krank 0° | -50.0000..155.0000 | -50.0000..155.0000 | +0.0000 / +0.0000 | ±0.10 | mm | GEÇTİ | inspect.measure, 7 gövdenin bbox min ve max değeri, krank 0° |
| V3 | sınır kutusu Y, krank 0° | -45.0000..45.0000 | -45.0000..45.0000 | +0.0000 / +0.0000 | ±0.10 | mm | GEÇTİ | inspect.measure, 7 gövdenin bbox min ve max değeri, krank 0° |
| V4 | sınır kutusu Z, krank 0° | -75.0000..30.0000 | -75.0000..30.0000 | +0.0000 / +0.0000 | ±0.10 | mm | GEÇTİ | inspect.measure, 7 gövdenin bbox min ve max değeri, krank 0° |
| V5 | katı geçerliliği | 1 | 1 | +0 | 0 | adet | GEÇTİ | diagnostics.validation mode=each_step (SMLib tam denetimi her adımda) + timeline.compute_all: 38 özellik, 0 hata; inspect.measure yeniden hesaptan önce ve sonra 7 gövdede closed=true, shells=1 |
| V6 | Kilavuz hacmi | 412601.452 | 412601.452 | +0.000 | ±0.02% | mm³ | GEÇTİ | inspect.measure volume_mm3, Kilavuz |
| V7 | Mil hacmi | 23346.183 | 23346.183 | +0.000 | ±0.02% | mm³ | GEÇTİ | inspect.measure volume_mm3, Mil |
| V8 | Krank hacmi | 17397.345 | 17397.345 | +0.000 | ±0.02% | mm³ | GEÇTİ | inspect.measure volume_mm3, Krank |
| V9 | KrankPimi hacmi | 4636.991 | 4636.991 | +0.000 | ±0.02% | mm³ | GEÇTİ | inspect.measure volume_mm3, KrankPimi |
| V10 | Biyel hacmi | 17428.585 | 17428.585 | +0.000 | ±0.02% | mm³ | GEÇTİ | inspect.measure volume_mm3, Biyel |
| V11 | Piston hacmi | 48658.419 | 48658.419 | +0.000 | ±0.02% | mm³ | GEÇTİ | inspect.measure volume_mm3, Piston |
| V12 | PistonPimi hacmi | 3141.593 | 3141.593 | +0.000 | ±0.02% | mm³ | GEÇTİ | inspect.measure volume_mm3, PistonPimi |

D97'deki eksi işaret, 90°'de pimin strok ortasından (X = 100) krank tarafına kaydığını gösterir.
D114, D115 ve D116 alt sınır satırlarıdır: hesap sütunu beklenen boşluğu, tolerans sütunu kabul sınırını gösterir.
