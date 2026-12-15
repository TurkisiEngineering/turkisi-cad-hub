# Seramik karo · R1 nominal parametreler ve bağımsız hesap

[Rev C](girdi/02-sartname/karo-rev-c.pdf) yüz planının yazılı düz ölçüleri alındı. Dış sınırı [ilan](girdi/01-ilan/ilan.md), aday seçimini [ders kapsamı](girdi/04-ders/kapsam.md) belirliyor. İç ölçüler için ham fotoğraf ölçümü ve fiziksel belirsizlik bilinmiyor. Tam milimetreye yuvarlama bilgisi bir üretim toleransı sağlamaz.

## Okunan değerler ve aday seçimi

| ID | Özellik ve yöntem | Kaynak değeri (mm) | Nitelik ve belirsizlik | R1 adayı (mm) ve gerekçe |
|---|---|---|---|---|
| P01 | İlan ve paftanın tam boy okları | 150 × 150 | Kesin dış nominal, imalat toleransı bilinmiyor | 150 × 150, iki kaynak aynı |
| P02 | İlan, kalınlık aralığı | 7–12 | Aralık kesin, uygulama yorumu derse ait | 7 en ince, 12 en kalın, arka düzlem Z=0 |
| P03 | Rev C iç yüz etiketleri | 0, +2, +4, +5 | Yazılı bağıl kotlar, fiziksel belirsizlik bilinmiyor | Arkadan 7, 9, 11, 12, P02 ile kot toplamı |
| P04 | Üst oklar, sol şerit ve üst kuşak | 31, 119 | Tahmini, belirsizlik bilinmiyor | 31, 119, toplam P01 |
| P05 | Alt oklar, şerit, bant, sağ üçgen | 31, 69, 50 | Tahmini, belirsizlik bilinmiyor | 31, 69, 50, toplam P01 |
| P06 | Sağ oklar, alttan üste | 47, 37, 39, 27 | Tahmini, belirsizlik bilinmiyor | 47, 37, 39, 27, toplam P01 |
| P07 | Sol iç düşey oklar, alttan üste | 55, 50, 18 | Tahmini, belirsizlik bilinmiyor | 55, 50, 18, toplam P06'daki ilk üç aralıkla aynı |
| P08 | Küçük 0 bölgesi üstündeki yatay ok | 21 | Tahmini, belirsizlik bilinmiyor | 21, X=31'den sağa |
| P09 | Orta dikdörtgenin yatay oku | 48 | Tahmini, belirsizlik bilinmiyor | 48, X=31'den sağa |
| P10 | Y=84 üzerinde orta dikdörtgenden sağa | 43, 28 | Tahmini, belirsizlik bilinmiyor | 43, 28, toplam 119 − 48 |

Eğik boylar yalnız [bağımsız kaynak denetimine](RE_INTAKE.md) ayrıldı. Aşağıdaki sınırlar P01–P10 zincirlerinden türetildi. Tabloda köşeler çevre sırasındadır, son köşe ilkine bağlanır.

## Sekiz yüz bölgesinin izdüşümü ve hacme katkısı

| Bölge | Kot (mm) | XY köşeleri (mm) | Alan hesabı (mm²) | Alan (mm²) | Arkadan kalınlık (mm) | Beklenen katkı (mm³) |
|---|---:|---|---|---:|---:|---:|
| A · Üst küçük dikdörtgen | 0 | (31,105) (52,105) (52,123) (31,123) | 21 × 18 | 378 | 7 | 2646 |
| B · Orta alt girintili alan | 0 | (31,0) (122,84) (79,84) (79,55) (31,55) | 91 × 84 / 2 − 48 × 29 | 2430 | 7 | 17010 |
| C · Sağ alt üçgen | 0 | (100,0) (150,0) (150,47) | 50 × 47 / 2 | 1175 | 7 | 8225 |
| D · Sağ üst kademeli yüz | +2 | (79,84) (150,84) (150,123) (52,123) (52,105) (79,105) | 98 × 18 + 71 × 21 | 3255 | 9 | 29295 |
| E · Üst kuşak | +4 | (31,123) (150,123) (150,150) (31,150) | 119 × 27 | 3213 | 11 | 35343 |
| F · Orta dikdörtgen | +4 | (31,55) (79,55) (79,105) (31,105) | 48 × 50 | 2400 | 11 | 26400 |
| G · Sol şerit | +5 | (0,0) (31,0) (31,150) (0,150) | 31 × 150 | 4650 | 12 | 55800 |
| H · Eğik bant | +5 | (31,0) (100,0) (150,47) (150,84) (122,84) | 119 × 84 − 91 × 84 / 2 − 50 × 47 / 2 | 4999 | 12 | 59988 |

B hesabında büyük üçgenin içinde kalan F parçasının yüksekliği 84 − 55 = 29 mm. B'den çıkarılan bu dikdörtgen F içinde yalnız bir kez sayılır. D iki bitişik yatay dilime ayrıldı. H için sol şeridin sağındaki alt dikdörtgenden iki üçgen çıkarıldı.

## Kot toplamları ve ikinci hesap

| Bağıl kot (mm) | Bölgeler | Alan (mm²) | Taban dahil katkı (mm³) | Yalnız kabartma (mm³) |
|---:|---|---:|---:|---:|
| 0 | A + B + C | 3983 | 27881 | 0 |
| +2 | D | 3255 | 29295 | 6510 |
| +4 | E + F | 5613 | 61743 | 22452 |
| +5 | G + H | 9649 | 115788 | 48245 |
| **Toplam** | **A–H** | **22500** | **234707** | **77207** |

İzdüşüm alanı 3983 + 3255 + 5613 + 9649 = 22500 mm² = 150 × 150 mm². Beklenen hacim, tam taban ve yalnız kabartmalarla da 150 × 150 × 7 + 6510 + 22452 + 48245 = **234707 mm³**. Dersin ±%0.1 eşiği ±234.707 mm³ eder. Bu değerler CAD öncesi analitik beklentilerdir.
