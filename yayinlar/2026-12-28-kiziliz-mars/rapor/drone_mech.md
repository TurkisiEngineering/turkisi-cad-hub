# D08 · Karın altı hava aracı ve bırakma · R1.1 arşivi

**Önceki sürüm.** Buradaki sabit hatveli düzen, grup sayıları ve kütleler ilk karşılaştırma içindir. R2 ailesinde 211 parça var. UAV grubunda 74, her ROT göbeğinde 15, dört pala grubunun her birinde 14, her döner tablada 6 ve iki sabit tabla ile altı piston grubunun her birinde 2 parça bulunur. Toplam 188 parça uçar. Gezicide kalan 14 parçayla kalkana ait 9 parça bu hesaba katılmaz. [Güncel göbek](rotor.md) · [Kütleler](reconcile.md) · [Parça listesi](../cad/BOM.csv)

KIZILİZ, [Ingenuity’nin koruma ve bırakma deneyiminden](../arastirma/15.md) hareketle helikopteri uçuş yöneliminde taşır. Dört sabit ayak, ayrı bir bacak açma komutunu ortadan kaldırır. Alt açıklığın bedeli, kalkan takılıyken düzgün zeminde yalnız 245 mm geçiş yüksekliğidir. İlk rota bu nedenle taş çıkıntılarından arındırılmış bir bırakma düzlüğüne gider.

## Mekanik düzen

| Grup | Düzen | Ölçü ve görev |
|---|---|---|
| BODY | 14 sabit parça | Dört kalkan askısı, merkez vinç kaseti ve ayırma çenesi |
| SHIELD | 9 parça | 1.448 × 738 × 42 mm alt tepsi, dört kenar saptırıcısı |
| UAV | 54 parça | 330 mm ayak–başlık yüksekliği, 434 × 372 mm ayak merkezleri, aşağı bakan iki optik |
| ROT1 ve ROT2 | Her birinde 16 parça | 76 mm dikey rotor aralığı, 640 mm nominal pala yarıçapı, karşı dönüş |

Karbon borulu iniş ayakları her pabuçta bir yük hücresine ve esnek tampona basar. İki motorun sabit taşıyıcısı içi boş merkez borusudur. Gezegen yüzeyinde güneş gören 284 × 166 mm panelin brüt hücre alanı akım toplayıcı gölgeleri öncesinde 0,039004 m²’dir. Bu alanın tek başına geceyi geçirmeye yeteceği doğrulanmamıştır.

Pala kesitinde bağıl kalınlık %8,5 ve azami kambur %3 seçildi. Kökten uca 51, 84, 92, 76 ve 55 mm veterler ile 17°, 15°, 12°, 10° ve 8° hatveler kullanıldı. CAD’de beş ayrı sabit kesit, her iki kenardaki burulmayı basamaklı yaklaştırıyor. [Düşük Reynolds sayısına ilişkin araştırma](../arastirma/14.md), akış deneyinde sürekli yüzeyli üretim numunesiyle sınanmalı. Buradaki hatve geometrisi kaldırma verisi sağlamaz. Siklik kumanda mekanizması, motor içi sargılar ve rotor esnekliği bu modelin dışında.

## Sıralama ve kilitler

1. İki rotoru gövdenin X doğrultusunda kilitle. Dört ayırma kartuşunu tetikle, kalkanı 245 mm aşağı bırak. SHIELD kılavuzu bu düşüşün geometrik yoludur. Kalkanın sekip devrilmediğini doğrula.
2. Kalkan geride kalıncaya kadar düz ilerle. İlk ve ikinci alan arasındaki mesafeyi araç boyu ve gözlenen kalkan konumu belirler. Dört ayak altında yük taşımaya elverişli zemin ile gövdenin çıkış hattını tekrar doğrula.
3. Merkez başlığını vinçle 295 mm indir. UAV kayarı düşey kablo izdüşümüdür. Üst uç gövdeye göre (0, 0, 625) mm, alt uç aynı eksende aşağı hareket eder. Açılan esnek halat ve tambur içi CAD'e dahil edilmedi. Dört yük hücresi temas gösterip kablo gerilimi azaldığında başlığı ayır. Elektrik bağlantısı açılmalı, vinç toplanmalı.
4. Rotorlar parkta kilitliyken rover +X yönünde uzaklaşır. Kalkıştan önce çevre açıklığını, atmosfer yoğunluğunu, görsel navigasyon için yüzey dokusunu, yerel bağlantıyı ve güç payını doğrula. Her iki pozitif Z mafsalını eşit büyüklükte zıt işaretle sür.

## Denetim

OpenCascade, 109 parçanın 61 ayrı geometrisinde katı geçerliliğini doğruladı. Park konumunda eksenlere paralel kutuları üç yönde hacim paylaşan 12 parça çifti için ortak katı hacmi 0,001 mm³ üstüne çıkmadı. Bu denetim yalnız bu modülün içindeki parçalara uygulandı.

Düz zeminde bıraktıktan sonra en yüksek nokta 330 mm’dir. Şasi altı 650 mm, arka ısıl birim altı yaklaşık 581 mm olduğundan düz çıkışta bu yüzeylerde sırasıyla 320 ve 251 mm düşey pay vardır. Gövdede kalan alçak kartuşların iç kenarı yanalda 291 mm, park etmiş aracın dış sınırı yaklaşık 206 mm'dir. Yanal bütçe 85 mm ile sınırlıdır. Erken rotor dönüşü bu sınırı ihlal eder. Sapma, yatış, sarkaç, ayak batması ve kartuş takılması ile ayrı deney gereklidir.

1,95 kg hedef kütle, Mars’ta yaklaşık 7,23 N statik merkez askı yükü verir. Kontrolsüz 295 mm düşüş ideal olarak 1,48 m/s temasa ve 2,13 J enerjiye ulaşır. Normal çalışma kontrollü indirmedir. Fren kaybı deneyi, dönme önleyici askı, bağlantı ayrılma algısı, CO₂ odasında rotorlar arası en küçük dinamik açıklık ve soğuk çevrim deneyi uçuş öncesi açık konulardır.
