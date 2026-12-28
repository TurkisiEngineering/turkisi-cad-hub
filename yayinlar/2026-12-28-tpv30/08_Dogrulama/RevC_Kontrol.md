# Rev C · Kurutma ve ortak fan yerleşimi

## Sonuç

Montajdaki 324 kaydın 34 tanesi bu revizyona özgüdür. Bunlar Y1–18, V1–7 ve üç zonun klape, aktüatör ve kanal grubudur. Hedef kayıtların 34 adedi Open CASCADE geçerlilik sınamasını geçti. Her yeni parça, diğer yeni ve mevcut parçalarla tarandı. Toplam 10421 çiftin 10411 tanesinde ortak hacim olasılığı, eksenlere paralel sınır kutularının bir eksende 0,00001 mm veya daha az örtüşmesiyle elendi. Kalan 10 çift için ortak katı hacmi hesaplandı. 0,0001 mm³ üzerindeki çift sayısı 0.

Eşik üzerinde ortak katı hacmi bulunmadı.

## Seçili en yakın yüzeyler

| Birinci parça | İkinci parça | En kısa mesafe mm |
|---|---|---:|
| Y13 | Y9 | 0.500 |
| Y13 | Y8 | 1.000 |
| Y5 | MP70 | 15.652 |
| V2 | MP94 | 8.000 |
| V3 | G3 | 4.000 |
| V4 | V3 | 2.000 |
| V3 | MP94 | 27.000 |
| Z1_Hub | Z1_Air | 0.918 |
| Z1_Hub | V1 | 6.446 |
| Z1_Fan | V1 | 1.000 |
| Z2_Hub | Z2_Air | 0.918 |
| Z2_Hub | V1 | 6.446 |
| Z2_Fan | V1 | 1.000 |
| Z3_Hub | Z3_Air | 0.918 |
| Z3_Hub | V1 | 6.446 |
| Z3_Fan | V1 | 1.000 |

Sıfır mesafe ortak yüzey veya çizgi temasını da gösterebilir. Vida ve fan dönme dinamiği, imalat sapmaları, titreşim, termal eğilme, kurutucunun yük taşıması, sıvı ve hava hatları, montaj takımı erişimi, akış ve ısı atımı bu statik incelemeye dahil değildir. Fanın gerçek çalışma noktasını basınç ve debi ölçümüyle, klapelerin tam strok hareketini fiziksel olarak doğrulayın. Kanat ve klape tahrik bağlantıları tedarikçi zarfıdır. Kontrol, modellenen dış hacimlerle sınırlıdır.

## Fan çıkışı ve çark boşluğu

V3 son çıkış düzeltmesi geometri yüklemesinden sonra yapıldı ve bu değişiklik ayrıca ölçü zinciriyle kontrol edildi. Net çıkış aralığı Y132…187, V2 net ağzı ile aynı 104×55 mm kesittedir. İç dönüş bölgesine Y187…243 ve Z−105…−101 düzeyinde 4 mm taban eklendi. V4 çarkının tüm dönüş boyunca en alt seviyesi Z=18−95=−77 mm’dir. İlave taban çarka dikeyde en az 24 mm uzaktır. Çarkın 95 mm süpürme yarıçapı 108 mm iç gövdede nominal 13 mm radyal pay bırakır. Minimum 2 mm arka yüz açıklığı için yatak boşluğu, titreşim ve montaj sapması kontrolü gerekir. Kaynak önekleri rapor yazım zamanına aittir.

## Yeniden çalıştırma

Proje kökünden `.venv/Scripts/python.exe 08_Dogrulama/RevC_kontrol.py` çalıştırılır. Y, V, Z, boğaz ve siperler doğrudan kaynak betiklerinden üretilir. Diğer modüllerde CAD kayıtlarından sınır kutuları alınır, pozitif adayların kesin hesaplarında ayrı STEP dosyaları okunur. [Aday çiftler](RevC_ciftler.csv) ve kaynak SHA-256 önekleri aşağıdaki çalıştırmayı tanımlar.

revc d0d829c3867e · barrel 26b4b0289547 · feed e69587607536 · frame 8a099cdb8527
