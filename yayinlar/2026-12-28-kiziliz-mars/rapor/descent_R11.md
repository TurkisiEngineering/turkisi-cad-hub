# Sky Crane • motorlu iniş ve ayrılma

**Ön sonuç.** Düz yüzeydeki ters dinamik modelde sekiz motorla fren, dört motorla askı ve uzaklaşma, nominal ve birleşik olumsuz örnekte motor başına 400–3.000 N referans bandına sığdı. Motor kısma oranı, itki süresi, uçuş kontrolü ve sıcak çalışma yeterliliği bu hesapla kanıtlanmaz.

![İniş profili](../gorsel/descent.png)

## Yük ve itki

Başlangıçta 820 kg araç, 510 kg kuru kademe, 340 kg yakıt vardır. Kapsül ayrımı öncesindeki sarf dahil edilmedi. Yüzeyden 1.400 m ve 80 m/s düşey hız başlangıç koşullarıdır. [R03, JPL görev dosyası](https://www.jpl.nasa.gov/news/press_kits/MSLLaunch.pdf#page=31) ve [MSL tasarım verisi](https://ntrs.nasa.gov/api/citations/20090007730/downloads/20090007730.pdf#page=7) referans alındı. 15° dışa eğim ve 210 s sabit özgül itki kendi varsayımlarımızdır. Düşey hareket yukarı pozitif. Platformun istenen ivmesi a, askı boyu değişimi ℓ, kademenin kuru ve yakıt toplamı M iken askıdaki düşey yük P = m(g + a − ℓ″), motor başına itki T = [M(g + a) + P] / [n cos(15°) cos(θ)]. Rijit durumda P aynı yük yolunu temsil eder. Temasta P sıfıra iner. Sarf hızı nT/(9,80665 Isp). Mars'ta g = 3,71 m/s². Aerodinamik sürükleme ve yatay düzeltmelerin inişteki sarfı dışarıda.

| Durum | Temasa dek kg | 300 m’ye dek kg | Kalan kg | Tek motor N | Halat tepe N | Salınım ° |
|---|---:|---:|---:|---:|---:|---:|
| Nominal | 213.3 | 239.4 | 100.6 | 611–1672 | 1321 | 0.82 |
| Birleşik yük | 237.7 | 267.0 | 73.0 | 635–1804 | 2180 | 3.27 |

Birleşik durumda kuru kütleler %10 arttı, hız 90 m/s, özgül itki 200 s, bir askının payı %50, temas verisi gecikmesi 0,75 s oldu. Açılmanın ilk iki saniyesinde 3 rad/s sinüzoidal yanal ivme genliği 0,05 yerine 0,20 m/s². L = 0,65 + ℓ için tek düzlem yaklaşımı φ″ + (2L′/L + 0,08)φ′ + (g + a)sinφ/L = −aᵧ/L. Bu, yanal açıklık ve karmaşık üçlü askı burulması için ön elemedir. Merkez kaçıklığı ölçülerek üç gerçek halat kuvveti ayrıca çözülmelidir.

## Uçuş olayları

1. Sabit ivmeli fren 34.21 s sürer. Açık teker referansı 18,6 m ve hız 0,75 m/s iken dört motor kapanır. Ani itki geçişi varsayıldı. Eşit itki korunurken dört motorun erken kapanmasıyla oluşabilecek 0,2 s yarım itki aralığı, sabit hız rejiminde yaklaşık 0,37 m/s ilave aşağı hız demektir. Motorların bindirmeli geçişi tezgâhta doğrulanmalıdır.
2. Altı saniyede 7 m ilave askı açılır. Normalize zaman u için ℓ = 7(10u³ − 15u⁴ + 6u⁵). Askı açılma işi ∫P dℓ = 21.3 kJ. [R04 fren çalışması](https://ntrs.nasa.gov/api/citations/20130008824/downloads/20130008824.pdf#page=267) ile aynı mertebededir. Üç mekanik halattan ayrı elektrik hattı vardır. Süspansiyon bu aralıkta 4,5 s içinde açılır. Teker açıklığı, gövde kütle kayması ve kilit darbeleri yaklaşım modelinde ayrıca çözülmedi.
3. Son 1,5 m'de hız 0,20 m/s’ye iner. 51.74 s’de teker temasıyla araçta 16,4 J düşey kinetik enerji bulunur. Örnek 20 mm durma mesafesinde ortalama toplam yüzey reaksiyonu yaklaşık 3,86 kN olur. Gerçek darbe tepesi için sönüm ve teker testi gerekir. Kademe 0,2 s boyunca 1 m/s² net yukarı ivmeyle durur, 20 mm askı boşluğu oluşur.
4. [R28’in erken temas dersi](https://llis.nasa.gov/lesson/938) gereği açılma bitmiş, iki yanın her biri araç ağırlığının %25’inden fazla yük almış, askı yükü %15 altına inmiş, geçerli bağımsız yüzey uzaklığı 0–80 mm ve kademe hızı 0,06 m/s altında olmalıdır. 0,45 s sürekli doğrulama sonrası 52.34 s’de kesme varsayılır. Birleşik durumda gecikme 1.21 s. Yan yükler simetrik ideal sensörlerden gelir. Yanlış açılma sinyali, tek yan, veri geçersizliği, negatif radar ve yüklü halat için mantık denemeleri geçti. Sahada radar, yük ve yönelim hataları birbirinden bağımsız olmayabilir.
5. Kesim onayı sonrası önce dikey çıkış, 1,3 s sonra 40° eğime geçiş gelir. 68.69 s’de yatay 300 m eşiğinde hareket durumu kaydedilir. İrtifa 82.5 m. Bu noktadan sonraki uzak bölgeye düşüş modellenmedi. [MSL uzaklaşma hedefi](https://ntrs.nasa.gov/api/citations/20070016022/downloads/20070016022.pdf#page=8) ile son konum kabulü farklıdır.

## Sayısal ve fiziksel doğrulama

Hız ve konum ilk bölümlerde analitik, yakıt ve salınım adım hesabıyla, uzaklaşma ise ivme integraliyle bulunur. 10 ms adımı 5 ms’ye indirmek toplam sarfı 0.027 kg değiştirdi. 100 Hz CSV ve 25 Hz JSON kaydında z açık teker referansını, stage ilk montaja göre kademe ofsetini, dx ayrılma sonrası ilerlemeyi metre ile verir. Yükselme sırasında halat bağlantısı yoktur. Pitch +Y çevresinde derece, thrust etkin motor başına N’dur.

Bu bir komut profili uygulanabilirlik incelemesidir. Uçuş bilgisayarı kapalı çevrim sınaması, motor geçiş tepkisi, 6 serbestlik dereceli rüzgâr ve yakıt çalkantısı modeli, egzozun toz kaldırması, eğimli tek teker teması, kesici arızası ve kademenin son çarpma bölgesi açık kalır. Dünya kulesinde araç ve kademe ağırlıkları ayrı dengelenerek gerçek kütle ve atalet korunmalıdır.
