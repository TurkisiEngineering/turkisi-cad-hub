# STEP AKTARIMI r6

- Kaynak: `opus56-mechanical-automation-r6.sc`, SolidCraft 0.59.0. Aktarılan: `opus56-mechanical-automation-r6.step`, yine SolidCraft'ta temiz oturumda açıldı. Başka bir CAD programında açılmadı.
- Şema: AP242 (`AP242_MANAGED_MODEL_BASED_3D_ENGINEERING_MIM_LF`), birim mm. Montaj ağacı korunur: 409 ürün, 700 yerleşim. Gizli 28 kopya çıkarıldı.
- Kapsam: θ = 0° konumu. `.sc` dosyasında 711 gövde var; 28'i o açıda görünmeyen gösterim kopyasıdır (başka taşıyıcıdaki iş parçası ve burçlar, yaylı takımların temas konumu). Bunlar dışa aktarma sırasında geçici kopyada elendi, `.sc` değişmedi.
- Aktarım toleransları şartnamede yok. Koordinatör şu sınırları koydu: katı sayısı 0, hacim 1 mm³, uzunluk 0,01 mm (şartname toleransının onda biri).

| büyüklük | kaynak | aktarılan | fark | birim | nasıl ölçüldü | aktarım toleransı |
|---|---|---|---|---|---|---|
| katı sayısı | 683 | 683 | 0 | adet | `inspect.measure` | 0 |
| hacim | 37157082.04702042 | 37157082.04702042 | 0.000000000 | mm³ | `inspect.measure` toplamı | 1 |
| sınır kutusu X | -300.0000000000002..330.0000000000003 | -300.0000000000003..330.0000000000003 | -0.000000 / 0.000000 | mm | gövde kutularının birleşimi | 0.01 |
| sınır kutusu Y | -290.0000000000003..290.0000000000002 | -290.0000000000003..290.0000000000002 | 0.000000 / 0.000000 | mm | gövde kutularının birleşimi | 0.01 |
| sınır kutusu Z | 0.0..690.0000000000003 | 0.0..690.0000000000002 | 0.000000 / -0.000000 | mm | gövde kutularının birleşimi | 0.01 |
| D7 istasyon çember çapı | 200.0 | 200.0 | 0.000000000 | mm | altı yuvanın kutu merkezlerinden | 0.01 |

## Gövde gövde karşılaştırma

683 gövdenin hepsi iki dosyada da kapalı. Toplam yüz sayısı 8491 → 8490, kenar 18573 → 18571; hacim değişmedi. Eşleştirilen gövdelerde en büyük hacim farkı 0,01 mm³ yuvarlama içinde 0, sınır kutusu farkı en çok 0,01 mm (iki ondalığa yuvarlanmış değerlerle).

## STEP ile taşınmayanlar

Parametreler, eklemler, hareket çalışması, patlatılmış görünüm ve malzemeler STEP dosyasında yok. STEP açılınca okunan kütle bu yüzden yanlıştır (varsayılan yoğunluk); kütle için `PARCA_LISTESI.md` kullanılmalı.
