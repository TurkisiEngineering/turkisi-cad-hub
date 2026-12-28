# D20 · Atmosferik giriş ve paraşütten motorlu inişe geçiş

**Devir koşulu henüz sağlanmıyor.** Filmdeki 20 m paraşütle, 16 g/m³ yüzey yoğunluğu kabulünde motorlar 1.400 m’de devreye girerken düşey hız 87,43 m/s, kalan yatay hız 6,69 m/s. [D02 iniş hesabı](descent_R11.md) burada 80 m/s ve sıfır yatay hızla başlıyor. Bu iki çözümü kesintisiz uçuş kanıtı olarak kullanamayız. 22 m eşdeğer çapta düşey koşul sağlansa bile 3,43 m/s yatay hız kalıyor.

![Giriş ve motorlu inişe geçiş](../gorsel/entry.png)

## Kapsül boşluğu ve giriş kütlesi

[Kütle tahmininden](budgets.md) itibaren 831,41 kg yüzey aracı, 590,37 kg kuru platform ve 340 kg akışkan 1.761,78 kg eder. Arka kabuk, paraşüt ve destekler için 480 kg, ön koruma için 520 kg yer ayırdım. Bunlar öngörü, tartım yapılmadı. Giriş kütlesi 2.761,78 kg, ön kalkan sonrasında 2.241,78 kg. 5,24 m kabukta Cᴅ = 1,45 varsayımıyla balistik katsayı m/(CᴅA) = 88,3 kg/m². [MSL’nin yaklaşık 140 kg/m² referansıyla](https://ntrs.nasa.gov/api/citations/20070016022/downloads/20070016022.pdf?attachment=true#page=3) aradaki fark, görevlerin giriş yörüngelerini doğrudan eşitlemeyi engeller.

Film geometrisindeki arka kabuk profili ve ön kalkanın arka yüzü ile 1.240 CAD parçasının üçgen ağı köşelerini aynı eksene yerleştirdim. Direk −90°, kızak +100 mm, kabuk tabanı araç referansının 0,80 m altında. En büyük araç yarıçapı 1,873 m. En küçük yatay pay 112 mm, ön kalkan tarafındaki en küçük düşey pay 335 mm. Yalnız radyal profil ölçeklenirse sıfır payla yaklaşık 4,94 m çap gerekir. Bu bir köşe taraması. Kalınlık, iç kirişler, paketli paraşüt, ayırma mekanizmaları, titreşim ve eğik yüzeye dik açıklık hesaba girmedi. 112 mm radyal bütçe tüketildiğinde çap veya profil değişmeli.

## Yöntem ve tarama

Başlangıç irtifası 125 km kabul edildi. Hız 5.334 m/s ve uçuş hattı açısı −15,5° değerlerini [R02’deki Mars 2020 kaynaklarından](../arastirma/02.md) aldım. Model dönmeyen küresel bir gezegende iki hız bileşenini ve irtifayı sayısal tümleştiriyor. Yarıçap 3.390 km, yüzeyde g = 3,71 m/s², atmosfer ρ = ρ₀ exp(−h/10.800 m). Yukarı etkin kaldırma/sürükleme oranı girişte 0,10, paraşütte sıfır. Hava hızı 414,22 m/s’ye gelince 1,67 s içinde sürükleme alanı doğrusal artıyor. Ön kalkan 144,9 m/s’de ayrılıyor. Bunlar karşılaştırma eşikleri. Gerçek atmosfer ve uçuş bilgisayarı tetikleri modellenmedi.

Paraşüt için sabit etkin Cᴅ = 0,55 ve nominal daire alanı, kalkan sonrası kapsül için 10 m² ek sürükleme alanı seçtim. [NASA MSL paraşüt modelinde](https://ntrs.nasa.gov/api/citations/20130012762/downloads/20130012762.pdf?attachment=true#page=4) alan salınımı, şişme ve Mach etkileri ayrı ele alınır. Buradaki basitleştirmede arka kabuk ayrılınca motorlara kadar 1 s sürüklemesiz düşüş kabul edilir. Ayrılma yüksekliği bu sürenin sonunda 1.400 m kalacak şekilde belirlenir. CSV’deki evreler 0 giriş, 1 paraşüt ve ön kalkan, 2 paraşüt ve arka kabuk, 3 motor devridir.

|Yüzey yoğunluğu g/m³|20 m açılma irtifası m|20 m kalkan ayrılma irtifası m|20 m düşey / yatay hız m/s|24 m düşey hız m/s|80 m/s düşey için çap m|
|---:|---:|---:|---:|---:|---:|
|12,0|6.248|4.284|93,65 / 31,59|82,37|24,91|
|14,5|8.247|6.302|90,85 / 11,90|77,16|23,09|
|16,0|9.286|7.352|87,43 / 6,69|73,61|22,00|
|18,5|10.819|8.899|81,64 / 2,57|68,47|20,43|

## Karar ve sınamalar

Nominal 20 m koşulunda tepe dinamik basınç yaklaşık 8,29 kPa. En büyük zaman adımını 1 s’den 0,2 s’ye düşürmek devir hızını 0,01 m/s’den az değiştirdi. Fiziksel belirsizlik daha büyük. Cᴅ = 0,45 ve 0,65 için düşey sonuçlar 95,56 ve 80,90 m/s. Giriş boyunca yukarı kaldırma oranını sıfır, 0,10 ve 0,15 aldığımızda paraşüt eşiği sırasıyla 3,89, 9,29 ve 12,08 km’de görülüyor. Dolayısıyla [R05 görsel konumlama](../arastirma/05.md) için kalan süre de değişir. [R06 yoğunlukları](../arastirma/06.md) irtifa profilini tek başına tanımlamaz.

22–25 m sınıfını 20 m ile birlikte sınayın. Çapı büyütmek paket hacmini, taşıyıcı yükünü ve kütleyi değiştirir. 12 g/m³ için 24,91 m çözümünde bile yaklaşık 12 m/s yatay hız var. Motorlu fazı bu iki bileşenle, rüzgâr ve eğim dağılımı altında yeniden bağlamak gerekir. Dünya’da aynı kütlenin ağırlığı Mars’ın 2,64 katıdır. Yalnız düşüş yüksekliğini eşlemek yerine yüksek irtifada Mach sayısı ve dinamik basıncı birlikte ölçen açılma testleri, ayrıca kabuk oturma mastarı, ısıl koruma, kalkan ayrılması ve tekrar temas deneyleri gerekir. Bu taramada aerotermal yük, kapsül dönüşleri, askı dinamiği ve yanal hedefleme çözülmedi.

[Tümleme kodu](../src/entry.py) · [Zaman serileri](../sim/entry.csv)
