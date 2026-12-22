# STEP AKTARIMI r1

- Kaynak: `opus56-mechanical-automation-r1.sc`, SolidCraft 0.59.0. Aktarılan: `opus56-mechanical-automation-r1.step`, yine SolidCraft'ta temiz oturumda açıldı. Bu rapor SolidCraft ölçümlerini içerir. Arşiv hazırlığında FreeCAD 26.3 ile de 492 kapalı katı sayıldı.
- Şema: AP242 (`AP242_MANAGED_MODEL_BASED_3D_ENGINEERING_MIM_LF`), birim mm. Montaj ağacı korunur: 366 ürün, 509 yerleşim.
- Kapsam: θ = 0° konumu. `.sc` dosyasında 511 gövde var; 19'u o anda başka taşıyıcıda görünen iş parçası ve burç kopyasıdır. Bunlar dışa aktarma sırasında geçici kopyada elendi, `.sc` değişmedi.
- Aktarım toleransları şartnamede yok. Koordinatör şu sınırları koydu: katı sayısı 0, hacim 1 mm³, uzunluk 0,01 mm (şartname toleransının onda biri).

| büyüklük | kaynak | aktarılan | fark | birim | nasıl ölçüldü | aktarım toleransı |
|---|---|---|---|---|---|---|
| katı sayısı | 492 | 492 | 0 | adet | `inspect.measure` | 0 |
| hacim | 36955323.89440869 | 36955323.89440868 | -0.000000007 | mm³ | `inspect.measure` toplamı | 1 |
| sınır kutusu X | -300.0..330.0 | -300.0..330.0 | 0.000000 / 0.000000 | mm | gövde kutularının birleşimi | 0.01 |
| sınır kutusu Y | -290.00000000000006..290.0 | -290.00000000000006..290.0 | 0.000000 / 0.000000 | mm | gövde kutularının birleşimi | 0.01 |
| sınır kutusu Z | 0.0..690.0 | 0.0..690.0 | 0.000000 / 0.000000 | mm | gövde kutularının birleşimi | 0.01 |
| D7 istasyon çember çapı | 200.0 | 200.0 | 0.000000000 | mm | altı yuvanın kutu merkezlerinden | 0.01 |

## Gövde gövde karşılaştırma

492 gövdenin hepsi iki dosyada da kapalı. Eşleştirilen gövdelerde en büyük hacim farkı 0,01 mm³ yuvarlama içinde 0, sınır kutusu farkı en çok 0,01 mm (iki ondalığa yuvarlanmış değerlerle).

## FreeCAD ile ek kontrol

Aynı STEP dosyasını FreeCAD 26.3’te açtığımızda 492 katının tümü kapalıydı. FreeCAD’de tüm montajın hacmi 36.950.051,62 mm³, katıların ayrı ayrı hesaplanan hacimlerinin toplamı 36.954.561,64 mm³ çıktı. SolidCraft toplamına göre farklar sırasıyla %0,0143 ve %0,0021 düzeyinde. Yukarıdaki 1 mm³ sınırı SolidCraft içindeki aktarım karşılaştırmasına ait. Farklı yazılımlardaki hacim değerleri bu sınır içinde uyuşmadı.

## STEP ile taşınmayanlar

Parametreler, eklemler, hareket çalışması, patlatılmış görünüm ve malzemeler STEP dosyasında yok. STEP açılınca okunan kütle bu yüzden yanlıştır (varsayılan yoğunluk); kütle için `PARCA_LISTESI.md` kullanılmalı.
