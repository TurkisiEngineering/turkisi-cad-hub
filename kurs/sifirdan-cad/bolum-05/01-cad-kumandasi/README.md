# 01 · Üç tuşlu CAD kumandası

Sol elle görünüş değiştirmek, kesit almak ve yakınlaştırmak için üç anahtar ve bir enkoderi aynı kasaya yerleştir. İlk denemede aşağıdaki üç dosyayı ve [başlangıç görevini](AJAN.txt) kullan.

| STEP dosyası | Montajda adet | İlk kontrol |
|---|---:|---|
| [Adafruit QT Py RP2040](kaynak/QT-Py-RP2040.step) | 1 | USB-C fişinin takılma yönü |
| [Cherry MX Plate](kaynak/Cherry-MX-Plate.step) | 3 | Plakaya oturma yüzeyi ve tuş aralığı |
| [Adafruit 5880 enkoder](kaynak/Enkoder-5880.step) | 1 | Mil yönü ve D kesiti |

[Üç parçadan başla](ILK-GOREV.md) · [Hazır yerleşimi aç](referans.step) · [Kasa tasarımına geç](GOREV.md)

![Kart, üç anahtar ve enkoderin referans yerleşimi](referans.png)

## Çözümünü karşılaştır

[Altı mekanik katı](ornek-cozum/govde.step) · [Elektronikler dahil tam montaj](ornek-cozum/kumanda.step) · [Patlatılmış görünüm](ornek-cozum/patlatilmis.png) · [Kontrol sonuçları](ornek-cozum/kontrol.json)

Örnek tasarımın dış ölçüleri 100 × 58 × 32 mm. Üretim öncesinde kablo yolunu, parça toleranslarını ve montaj sırasını kendi donanımınla kontrol et.

[Yayın çözümü](yayin-cozumu/) · SolidCraft ile yapılmış ikinci çözüm, 98 × 57 × 32 mm. [Tam montaj](yayin-cozumu/Kumanda.step) · [Düzenlenebilir model](yayin-cozumu/Kumanda.sc)

[SolidWorks çözümü](solidworks-cozumu/) · SolidWorks 2024 ile yapılmış çözüm, 100 × 58 × 31,7 mm. [Tam montaj](solidworks-cozumu/Kumanda.step) · [Düzenlenebilir model](solidworks-cozumu/solidworks/)

[Adafruit ve KiSwitch kaynakları, lisanslar](KAYNAKLAR.md) · [Ders sayfası](../)
