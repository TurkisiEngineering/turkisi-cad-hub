# D28 · R2 hareket ve ayrılma denetimi

**İki komut fiziksel olarak kilitlenmeli.** Yük hatlarının gerçekten ayrıldığı ve kademe hacminin boşaldığı doğrulanana kadar direk katlı kalmalı. Kalkanın indiği ve rover’ın kalkanı geçtiği doğrulanana kadar hava aracı mandreni bırakmamalı. Sistem, kilit bilgisini yitirdiğinde de bu iki komutu reddetmeli.

## Görev sırasında katı cisimler

Olağan 1.086 duruşta incelenen sistem çiftlerinin hiçbirinde 0,01 mm³ üzerinde katı kesişimi çıkmadı. İki hatalı sırada toplam 36 çakışan çift bulundu. [Sayısal kayıt](../kontrol/crosscheck.json) her konumu ayrı saklar. [Denetim kodu](../src/crosscheck.py) parça dizisinden analitik sınır kutularını ve OpenCascade katılarını yeniden kurar. Üç doğrultuda da 0,000001 mm üzerinde giriş olan kutu çiftlerine ortak hacim hesabı uygular. Aynı katıların tekrarlanan aynı dönüşümlerinde önceki sonuç kullanıldı. 569 farklı ortak hacim sorgusunun tamamı sonuç verdi.

| Kontrol | Konum | Aday çift sayısı | Eşik üstü çift |
|---|---:|---:|---:|
| Direk katlı, süspansiyon kızağı +100 mm | 1 | 235 | 0 |
| Direk katlı, kızak 0 mm | 1 | 231 | 0 |
| Kızak +10 ile +90 mm arası, 10 mm adım | 9 | 4 | 0 |
| Kademe ve hatları ayrılmış yüzey aracı | 1 | 228 | 0 |
| Direk −90° ile 0° arası, 1° adım | 91 | 0 | 0 |
| Lazer tarama, azimut −28° ile +35° ve eşzamanlı eğim | 121 | 0 | 0 |
| Beş eksenli kol, tüm örnekler | 361 | 128 | 0 |
| 5 m sürüş, her 10 mm | 501 | 0 | 0 |
| **Hata** · kademe bağlı, direk dik | 1 | 263 | 30 |
| **Hata** · kalkan yerinde, hava aracı 100 mm aşağı | 1 | 6 | 6 |

İlk, ikinci ve yüzey duruşlarında yedi sistemin mevcut olanları karşılıklı denetlendi. Hareket satırlarında yalnız hareket eden mekanizma ile diğer sistemler karşılaştırıldı. Yürüyüş ve tekerler tek hareket kümesidir. Son satır ise aynı sistem içindeki özel bir karşılaştırmadır.

* Kademe bağlıyken dik direğin ortak optik tablası ile tank yatağının iç boyuna kirişi 458,205 cm³ kesişir. Katlı konumda kademe donanımının alt sınırı ile rover üst sınırı arasındaki düşey fark 242,75 mm. Ayrılma sonrasındaki 409 uçuş örneğinde eğilen kademenin alt sınırı ile katlı araç arasındaki en küçük düşey fark 7166,48 mm. Bağlantı hatları bu düşey açıklık hesabının dışında tutuldu.
* Kalkanın üst yüzeyi 252 mm, kum pabuçlarının alt yüzeyi 295 mm kotunda. İlk temas 43 mm açılımda başlar. Hatalı 100 mm konumunda dört ayak, akış kamerası ve irtifa optiği plakaya girer. Kameranın ortak hacmi 5,630 cm³.

## Kalkan, mandren ve çıkış

UAV mafsalı ve bütün alt mafsalları birlikte hareket ettirildi. Uçan 17 grupta 188 katı var. Her hareketli parçanın başlangıç ve bitiş kutularını içine alan kutu, saf ötelemenin tümünü kapsar. Tekerlerin XZ düzlemindeki tam turu, Y yönündeki izdüşümü korunarak çevreleyen bir çemberle kapsandı. Yüzey düz, rover seyri düz, süspansiyon sabit ve rotorlar kilitli kabul edildi. Dört geçişte 377.290 çift tarandı.

| Hareket | Çift | Örtüşen kutu | Açıklık alt sınırı (mm) |
|---|---:|---:|---:|
| Kalkan 245 mm aşağı | 10.233 | 0 | 0,00 |
| Rover kalkandan 4.150 mm ileri | 10.233 | 0 | 245,00 |
| Hava aracı 295 mm aşağı | 178.412 | 0 | 0,00 |
| Rover hava aracından 3.000 mm ileri | 178.412 | 0 | 194,14 |

Düşey iki harekette sıfır açıklık, oturma burcu ile kartuşun ve taşıma başlığı ile çenenin başlangıç temasından kaynaklanır. Son satırdaki kritik çift, iniş ayağı ile kalkan ayırma kartuşudur. Alt sınırlar nominal rijit modele aittir.

## Hatve, dönme ve uçuş

Her pala kesiminin kutu köşeleri ile hatve ekseni arasındaki en büyük uzaklık r alındı. ±3° hareketin yer değiştirmesi en çok 2r sin(1,5°) olur. Bu kadar genişletilen kutuların tam azimuttaki süpürme hacmi disk biçiminde silindirlere sığdırıldı. Böylece yalnızca birkaç açıda bakmanın kaçırabileceği ara konumlar da kapsanır.

| Rotor | Dış yarıçap (mm) | Düşey aralık (mm) | Taşıyıcıya alt sınır (mm) | Kritik parça |
|---|---:|---:|---:|---|
| Alt | 640,64 | 475,91 – 503,69 | 78,47 | Kalkan askı çubuğu |
| Üst | 640,64 | 551,91 – 579,69 | 45,31 | Ayırma çenesi |

Rijit pala zarflarının düşey ayrımı en az 48,22 mm. Bu açıklık rotorların araç altındayken dönmesine izin vermez. Başlatma ön koşulları mandrenin ayrılması, rover’ın çıkması ve alanın boş olmasıdır. Gerçek esneme, yatak yalpası ve titreşim payı bu hesabı azaltabilir.

Uçan parçaların tamamı, merkez kotu 485 mm olan ve her gövde yöneliminde geçerli 646,55 mm yarıçaplı bir küreye sığdırıldı. Tabla ve pistonlar için ±0,8 mm hareket dahil edildi. [44 s koşullu uçuş](flight.md) içindeki 1.101 konumda, 9,15 m çıkış noktasına göre rover 3 m ileride ve kalkan 4,15 m geride kabul edildi. Boyuna açıklık alt sınırı rover’a 253,01 mm, kalkana 2335,01 mm çıktı. Uçuş sapması, rüzgâr ya da konum belirsizliği bu sayılara dahil değildir. Yatay sapma bütçesi kapanmadan sahadaki uçuş için daha fazla uzaklaşma gerekebilir.

## Kapsam

Bu tarama mafsal hareketlerini CAD ile aynı kinematik ağaçtan alır. Kol, direk, sürüş ve uçuş yolları yalnızca kayıtlı örneklerde denetlendi. Ayrı doğrusal çıkış taramaları ve tam azimut zarfı kendi varsayımlarında aradaki konumları da kapsar. İç mekanizma boşlukları, esnek kablo ve halatlar, zemin bozulması, takımın kayaya kesme etkisi, dönel kanat aeroelastiği, üretim sapmaları ve ısıl genleşme prototip deneyi gerektirir. Bu denetim uçuş onayı sağlamaz.

Yeniden çalıştırmak için R2 klasöründe `../.venv/Scripts/python.exe -B -X utf8 src/crosscheck.py` komutunu kullanın. Kaynak ve veri SHA-256 özetleri sayısal kayıttadır.
