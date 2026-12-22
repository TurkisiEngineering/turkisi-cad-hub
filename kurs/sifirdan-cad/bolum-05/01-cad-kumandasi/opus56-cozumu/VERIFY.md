# Doğrulama özeti · kumanda-r2

**Durum: taslak.** r2'nin ölçümleri modeli kuran oturuma aittir. r1 bağımsız ölçümden geçti (35 satırın 35'i), bağımsız tasarım incelemesi ise düzeltme istedi. O düzeltmeler r2'dedir. r2 için ikinci bağımsız inceleme yapılmadı.

## r2'de ölçülenler

| kontrol | sonuç |
|---|---|
| Dış ölçü | 100,00 × 58,00 × 32,00 mm, sınır 100 × 58 × 34 |
| Gövdeler | 186 gövde, hepsi kapalı; 0 hatalı özellik; 39 eskizin hepsi tam kısıtlı |
| Bağımsız hacim hesabı | alt gövde 22002,5 hesap, 22002,35 model; üst plaka 12372,0 hesap, 12375,63 model |
| Duran montajda girişim | 298 aday çift, istenmeyen örtüşme yok |
| Tasarlanmış temas | dört M2 vida dişi 3,71 mm³, setskur dişi 9,94 mm³, üç kapakta mile sıkma 0,26 mm³ |
| Tuşlar, tek tek 0 ile 4 mm, 0,5 mm adım | MX üst gövdesine en az 0,33 mm |
| Kadran, 0,8 mm basılı, 360°, 15° adım | burca en az 0,30 mm, vurgu halkasına 0,50 mm |
| QT Py eğik montaj yolu, 14°'den 0°'ye | 10 konumda örtüşme yok |
| Üst plaka dikey inişi, kadran takılı değilken | 0 ile 10 mm arasında örtüşme yok |
| Lehim tepesi Ø1,8 × 0,5 mm, 14 delik, iki yüz | örtüşme yok, en az 0,23 mm |
| STEP geri okuma, OpenCascade | 190 geçerli katı, hacim farkı 0,075 mm³ |
| STL | yedi ağ da kapalı |

STEP'te 190 katı görünür: ekrana sığdır simgesi modelde tek gövde, STEP'te beş ayrı katıdır.

## r1'de ölçülüp r2'de değişmeyenler

Kaynak parçaların referans yerleşimle eşliği (139 gövde, en büyük kutu farkı 3,9e-7 mm), duvar 2,40 mm, taban 2,20 mm, USB açıklığı 13,2 × 7,4 mm, en büyük USB kılıfına boşluk 0,12 mm.

## Ölçülemeyen ve denenmeyenler

- Basılı MX milinin anahtarın kendi iç parçalarıyla kesişimi. Bu sorgu SolidCraft'ı kapatıyor.
- Anahtar yayı STEP'te rijittir. Basılı kapakla 0,71 mm³ örtüşür görünür; gerçekte yay kısalır.
- Kapak kenar kavisi 0,6 mm ve çanak derinliği 0,7 mm parametre değeridir, r2'de ayrıca ölçülmedi.
- Üç tuşun aynı anda basılması r1'de denendi, r2'de yinelenmedi.
- Baskı, takma kuvveti, kadran torku, ısı, düşme, elektrik bağlantısı ve yazılım.
