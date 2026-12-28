# Bağımsız STEP yeniden okuma denetimi

İki montaj, yedi alt sistem ve 498 tekil geometri olmak üzere **507 dosyanın 507 adedi** tüm denetimleri geçti. Tekil parçalarda 498/498 dosya geçti. Dosya başına SHA-256 özeti, sınır kutusu, hacim toplamı ve hata listesi `kontrol/checkstep.json` içinde yer alır.

| Dosya | Beklenen | Okunan | X × Y × Z (mm) | Sonuç |
|---|---:|---:|---|---|
| KIZILIZ.step | 1342 | 1342 | 3055,99 × 2818,30 × 2725,99 | Geçti |
| KIZILIZ_Yuzey.step | 1146 | 1146 | 3055,99 × 2450,00 × 2251,99 | Geçti |
| systems/body.step | 215 | 215 | 2912,00 × 1400,00 × 806,95 | Geçti |
| systems/mobility.step | 205 | 205 | 2326,00 × 2398,00 × 790,00 | Geçti |
| systems/wheels.step | 276 | 276 | 2799,98 × 2450,00 × 599,98 | Geçti |
| systems/arm.step | 139 | 139 | 178,00 × 937,38 × 782,78 | Geçti |
| systems/mast.step | 100 | 100 | 191,00 × 564,00 × 1152,00 | Geçti |
| systems/drone.step | 211 | 211 | 1448,00 × 738,00 × 405,00 | Geçti |
| systems/sky.step | 196 | 196 | 2644,00 × 2818,30 × 1626,00 | Geçti |

## Yöntem ve sınırlamalar

Kaynak modüller `model.Model` ile bellekte tekrar üretildi. Ana montajda direk −90° katlı, yüzey sürümünde dik ve Sky Crane ayrılmıştır. Alt sistemler nominal konumda, tekil parça dosyaları yerel eksenlerdedir. Kutu, silindir, koni ve delikli prizma için altı koordinat sınırı ve hacim bağımsız analitik bağıntılarla çıkarıldı. Bir prizmanın hacmi, dış ve iç poligon alan vektörleri ile öteleme vektörünün skaler çarpım farklarından bulunur.

OpenCascade 8.0.1.2 STEP okuyucu bütün dosya köklerini aktardıktan sonra her katı `BRepCheck_Analyzer` ile sınandı. Her ölçülen katı, sınır kutusu ve hacim farklarına göre tam bir referans parçaya atanır. Kabul sınırları her koordinat için 0,001 mm ve her hacim için bağıl 10⁻⁶ düzeyindedir. Eşleşmelerde en büyük koordinat sapması 4.96e-10 mm, en büyük bağıl hacim sapması 5.95e-12 olarak ölçüldü.

Bu eşikler dosya aktarımına özgüdür. İmalat toleransı ya da uçuş onayı oluşturmaz. Aynı kutu ve hacmi veren farklı iç ayrıntılar, temaslar, mafsal hareketi, malzeme, renk ve ürün ağacındaki adlar bu testle doğrulanmaz. Yazıcı ve okuyucu aynı geometrik çekirdek ailesindendir. Farklı CAD çekirdeğinde yeniden açma ve ölçüm ayrıca önerilir. Hacimler olası örtüşmeler çıkarılmadan parça bazında toplanır.

Yeniden denetim için proje kökünde `.venv/Scripts/python.exe -B -X utf8 src/checkstep.py` çalıştırılır.
