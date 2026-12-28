# KIZILİZ R2 · Eş eksenli hatve kumandası

## Mekanik düzen

D19'un bağımsız göbek modeli, iki rotorun yük yolu motor tablasından panel adaptörüne uzanan ortak sabit boruya bağlanacak şekilde yeniden düzenlendi. Eski sabit pala taşıyıcısı kaldırıldı. Çapı 1.280 mm olan iki rotorun düzlemleri gövde koordinatlarında 489 ve 565 mm yüksekliğinde. Her bir pala, 25,5–40 mm arasındaki kök tutucusuna ve 10–25,5 mm arasındaki içi boş mile bağlı. Mil iki rulmanla yataklanıyor. İlk profil 40 mm, son profil 640 mm yarıçapta. Beş kesitin 17°, 15°, 12°, 10° ve 8° başlangıç açılarına toplu hatve ekleniyor. Kesit geçişleri basamaklı. Aerodinamik üretim yüzeyi için yumuşatılmaları gerekiyor.

**CAD kapsamı.** Drone, kalkış kalkanı ve gövde tarafında kalan kilitler dahil 85 farklı geometri, 211 bileşen ve 18 hareketli bağlantı var. D19'un bağımsız göbek kütlesi bu sürüme doğrudan eklenemez. Ortak boru ve panel adaptörü değişti. Motor, rulman, servo, mafsal ve cıvata iç detayları hacim zarflarıyla temsil ediliyor. Kök cıvatalarının başları ve somunları yerleştirildi. Vida dişleri, ön sıkma ve kilitleme doğrulanmadı.

## İşaretler ve kinematik

Sağ el kuralıyla, alt rotora +ψ ve üst rotora −ψ azimut komutu verilir. Tablaların döner yarısı kendi rotorunu izler. A palası nötrde +X, B palası −X tarafındadır. Pozitif toplu hatve θ, her iki rotorda da hücum kenarını kaldırır.

| Rotor | Göbek ve döner tabla | A / B pozitif hatve ekseni | Sabit tabla ve üç piston |
|---|---|---|---|
| Alt | ROT1 = R1T = +ψ | R1A +X / R1B −X | R1S, R1P0…2 = +h |
| Üst | ROT2 = R2T = −ψ | R2A −X / R2B +X | R2S, R2P0…2 = +h |

Üst hatve kollarının Y yönü alt kulaklara göre ters. Böylece iki tabla da pozitif komutta +Z'ye gider. Hatve kolu yarıçapı 8 mm için **h = 8 sin(θ)** mm. ±3° sınırında h = ±0,41869 mm ve kızak limiti ±0,8 mm. Doğrusal bağlantı gereken yazılımlarda 0,13962634 mm/° yaklaşımı kullanılırsa uçtaki fark 0,192 µm'den küçük. Kinematik bağıntılar `hub.command(θ, ψ)` ile uygulanır. Tek başına bir mafsala komut vermek diğer eklemleri sürmez.

CAD ağacında çubuklar döner tablayla taşınır. Üst mafsalda nötr durumda 0,11 mm gösterim açıklığı bulunur. ±3°'de kol ucunun yatay hareketi 0,011 mm. Fiziksel küresel mafsal, boşluk, sürtünme ve çift taraflı yük aktarımı üretim tasarımında çözülmeli. Modellemede çubuk esnemesi veya temas kuvveti hesaplanmadı.

## Geometri kontrolü

`R2/src` dizininde `../.venv/Scripts/python.exe -X utf8 -B hub.py` ile tekrarlanır. Kayıtlı CAD dosyalarına yazmaz. Tüm 85 geometri Open Cascade geçerlilik denetiminden geçti. Eksenlere paralel sınır kutusu ön elemesinden sonra kalan çiftlerin ortak hacmi denetlendi. Eşik 0,0001 mm³. Nötr konumda grup içleri de tarandı. Aynı grupta birbirine sabit parçalar diğer konumlarda yeniden sayılmadı.

| Toplu hatve | Alt azimut | Ortak hacmi hesaplanan çift | Eşiği aşan çift |
|---:|---:|---:|---:|
| 0° | 0° | 77 | 0 |
| −3° | 23° | 74 | 0 |
| +3° | 86° | 58 | 0 |
| +1,5° | 167° | 62 | 0 |

İlk taramada −3° konumunda altı pistonun her biri, iç deliği gösterilmeyen servo kutusuna 0,41869 mm girdi. Her çakışma 1,1871 mm³ idi. Pistonların kovan içindeki gösterimi 0,82 mm kısaltıldı. Servo içindeki tahrik bölümü modellenmedi. Tekrar taramasında 271 çift değerlendirmesinin hiçbirinde eşik aşılmadı. Tarama kalkan ve araç bağlıyken örneklenmiştir. Taşıma kilidi çözülmeden rotor döndürme izni anlamı taşımaz. Sürekli süpürülen hacim, gövde çevresi, termal genleşme ve palaların yük altında eğilmesi bu taramanın dışında.

## Çevrimsel komut deneyi

Tablayı 20 mm yarıçapta, 120° aralıklı üç piston destekler. `hub.pose` fonksiyonunda 13,5 mm mil konumu, 8 mm kol ve ideal 11,9 mm mafsal aralığı kullanıldı. İki rotor için aynı 2° toplu, 0,76° kosinüs ve 0,50° sinüs komutu verildi. 0–360° arasında 1° adımla sabit çubuk uzunluğu denklemi sayısal olarak çözüldü. İstenen sinüzoidal hatveye göre en büyük sapma her iki rotor için 0,000259°'nin altında kaldı. Piston yer değiştirmeleri altta (0,35014 / 0,36965 / 0,11780) mm, üstte (0,44081 / 0,20497 / 0,19181) mm.

Bu sonuç ideal bağ geometrisinin sayısal kontrolüdür. CAD'deki dış tabla yalnız eksenel kayar. Çevrimsel kumandada gerekli tabla eğimi, eğilebilir mesnet, servo kuvveti, dinamik izleme ve uçuş kararlılığı bu modelle doğrulanmadı.
