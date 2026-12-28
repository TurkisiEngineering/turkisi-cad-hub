# D12 · Karın altı helikopterin uçuş penceresi

**Karar.** 1,95 kg tahsisle, 16 g/m³ yoğunlukta bir dakikalık keşif için boyutlandırmaya devam edilebilir. Düşük yoğunlukta kalkışı erteleyin. Gerçek pala poları ve uçuş kumandası doğrulanana kadar bu araçla kontrollü uçuş gösterilmiş sayılmaz. [D08 mekanik tasarımı](drone_mech.md) sabit kesitli palalar içeriyor. Hesabın gerektirdiği kolektif ve siklik kumanda, rotorlar arası tork farkı ve bunların kütlesi donanımda henüz çözülmedi.

## Kaldırma ve rotor yükü

[Yoğunluk aralığı](../arastirma/06.md), [Ingenuity uçuşları](../arastirma/13.md) ve [pala araştırması](../arastirma/14.md) başlangıç noktalarıdır. İki eş eksenli rotorun ortak alanı π × 0,64² = 1,287 m². Mars ağırlığı 7,23 N ve disk yükü 5,62 N/m². Dünya’daki aynı kütle 19,12 N gelir. Aynı CO₂ atmosferinde bir Dünya askı testinde yaklaşık 11,89 N yukarı destek ve askı düzeneğinin atalet düzeltmesi gerekir.

İdeal askı gücü T³ᐟ²/√(2ρA) ile hesaplandı. Her palanın beş kesitini 40’ar dilime böldüm. Dört pala için yerel kaldırma ve sürüklemeyi disk normaline ve dönme düzlemine ayırdım. Temsili Cₗ = 5,1(α + 2°) bağıntısında açı toplamı radyana çevrildi ve Cₗ ±0,9 ile sınırlandı. Cᴅ = 0,045 + 0,05 Cₗ². Ortak ideal indüklenmiş hız, şaft gücüne 1,14 düzeltme, elektrik verimine 0,86 ve aviyoniğe 25 W varsayıldı. Bu değerler ölçülmüş profil verileri değildir. İki rotorun ayrı akımları, uç kaybı, yalpa dinamiği ve sıkıştırılabilirlik düzeltmesi açık kalır.

| ρ (g/m³) | Sabit hatve itkisi (N) | Askı için ek hatve | +3° itki payı | İdeal güç (W) | Elektrik (W) |
|---|---|---|---|---|---|
| 12,0 | 5,44 | +2,80° | %1,8 | 110,7 | 303 |
| 14,5 | 6,58 | +0,87° | %23,0 | 100,7 | 300 |
| 16,0 | 7,26 | −0,03° | %35,7 | 95,9 | 300 |
| 18,5 | 8,39 | −1,23° | %56,9 | 89,2 | 304 |

2.600 dev/dak için pala ucu 174,3 m/s ve 230 m/s ses hızıyla M = 0,758. En hızlı yatay uçuşu ekleyince ilerleyen uç M ≈ 0,767. %75 yarıçapta 76 mm veter, μ = 1,05 × 10⁻⁵ Pa·s ve 16 g/m³ ile Re ≈ 15.135. İki şaftın torku eşit paylaştığı kabulünde askıda şaft başına 0,435 N·m, uçuşta tepe 0,482 N·m, hızlanmada yaklaşık 0,91 N·m gerekir. Eş hız, zıt yön tek başına sıfır sapma momenti sağlamaz.

## Sayısal sorti

[Sıralı kayıt](../sim/flight_R11.csv) ve [film verisi](../sim/flight_R11.json) saniyede 25 örnekle 60 saniyeyi kapsar. Düz zemindeki başlangıçta gezgin +X doğrultusunda 3 m ötededir. Bu uzaklık yalnızca hesap yerleşimidir. [Kalkan ayrılması, vinç ve araç uzaklaşması](../arastirma/15.md) doğrulanmadan rotorlar çözülmemeli.

| Zaman (s) | Komut |
|---|---|
| 0–6 | Devir artırma |
| 6–14 | 4,2 m yüksekliğe dikey kalkış |
| 14–44 | Yarı eksenleri 4 ve 6 m olan elips boyunca keşif, en uzak Y = 12 m |
| 44–46 | Asılı bekleme ve iniş kararı |
| 46–56 | Başlangıç noktasına kontrollü iniş |
| 56–60 | Rotorları durdurma |

Beşinci dereceden konum profillerinin hız ve ivmeleriyle gereken itki vektörünü çıkardım. Rüzgâr yok, yatay sürükleme için CᴅA = 0,075 m² alındı. Gövde yönelimi Rz Ry Rx sırasındadır. Tepe yatay hız 2,08 m/s, yükseliş 0,98 m/s ve gereken itki 7,97 N. Hesaplanan hatve düzeltmesi −0,83° ile +0,98° arasında. Bu, komut izlenebildiğinde gerekli kuvvetleri gösteren ters dinamik hesabıdır. Görsel konum kestirimi, rüzgâr, geçiş aerodinamiği, zemin etkisi ve hata altında kararlılık denenmelidir.

## Enerji ve sıcaklık

Toplam rotor ataleti 0,018 kg·m² varsayımıyla, dört saniyelik hızlanma 617 W tepe güç gerektirdi. Hızlanmayı altı saniyeye yaymak tepeyi **473 W** düzeyine çekti. 530 W, seçilen paketin sınanması gereken tasarım hedefidir. 18 V yük geriliminde tepe akım yaklaşık 26,3 A olur. Gerilim çökmesi, yüksek akım ve düşük sıcaklık birlikte sınanmalı.

Bir sorti **4,73 Wh** tüketiyor. 36 Wh varsayımsal paketin %80 kullanılabilir kısmından 15,47 Wh gece ısısı, 4,19 Wh bekleme, 4 Wh emniyet payı ayrılınca 5,14 Wh kalır. Bu enerji sabit 300 W ile yaklaşık 62 saniyelik eşdeğer çalışma sağlar. Kademe geçişlerinin ve dönüş rezervinin ayrı hesaba katılması gerekir.

0,039004 m² hücre alanı, 3 kWh/m²/sol yüzey ışınımı, %29 hücre ve %78 toplam derleme verimiyle 26,47 Wh/sol şarj beklenir. 14 saatlik gece boyunca içeriği −15 °C civarında, dışarıyı −80 °C ve etkin ısıl iletkenliği 0,017 W/K alırsak yaklaşık 15,47 Wh ısı gerekir. Bu sıcaklık bir koruma hedefidir. Şarj için hücrelerin uygun sıcaklığa çıkması ayrıca gerekir. 0,17 W bekleme ve bir uçuşla günlük pay yaklaşık **2,08 Wh**. Işınım yarıya inerse açık 11,16 Wh’a çıkar. İletkenlik iki katına çıkarsa açık 13,39 Wh olur. Bu koşullarda uçuşu iptal etmek bile geceyi garanti etmez. Kalkan altındayken kablolu besleme, ayrılmadan önce dolu ve sıcak batarya, görev sonrası düşük tüketim modu gerekir.

## Kabul ölçütleri

İlk sınama önerisi dört yoğunlukta gerçek iki rotorlu sehpa deneyidir. Ölçülen askı itki payı %20’nin altındaysa, yedek iniş alanı seçilemiyorsa veya dönüş ve gece bütçesi kapanmıyorsa kalkışı engelleyin. Dinamik 76 mm rotor aralığını, pala esnemesini, dağıtılmış kütleyi, kapalı çevrim tutumu ve doku kaybında yatay hız hatasını ölçün. Bu eşik tasarım önerisidir.

![Uçuş simülasyonu](../gorsel/flight.png)
