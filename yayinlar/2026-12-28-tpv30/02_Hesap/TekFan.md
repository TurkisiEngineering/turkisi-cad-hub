# MİHENK 30 · Kovanın tek fanla soğutulması

**Rev C · Teklif ve deney şartı** — Kalıp tarafı arkasında tek EC santrifüj fan. Ortak dağıtıcıya bağlı üç Ø78 mm branşın her biri ayrı klape ve ısı kontrol çevrimine sahiptir. Üst mazgallar egzoz olarak korunur. Satın alma hedefi, gerçek emiş ızgarası ve gövde takılı halde **200 m³/h debide 450 Pa kullanılabilir statik basınç** sağlayabilmektir. Bu bir tasarım şartıdır. İşletmedeki çalışma noktasını sistem direnci ve hız belirler.

## Fan seçimi

[ebm-papst R3G190-RG07-01, teknik föy s. 1–5](https://www.fansco.com/datasheets/ebmpapst/R3G190-RG07-01.pdf#page=5) adaydır. Ø190 mm geri eğik yedi PA kanat, 230 V tek faz 50/60 Hz, 82 W ve 0,70 A azami yük verisi, IP44, −25…60 °C ortam, 0–10 V veya PWM komut ve devir başına bir darbe. Üretici çizimindeki Ø105 ve Ø58 dairelerinde dörder M4 bağlantı ve en fazla 6 mm diş girişi görülür. 09576-2-4013 emiş nozulu ayrı kalemdir. Ø170 dış ve Ø125,5 ağız ölçüsüyle motor, nozul bindirmesi, gövde ve ızgara aralığı teyit edilmelidir. CAD çarkı yerleşim temsilidir.

| 230 V 50 Hz katalog noktası | m³/h | Pa | dev/dk | W |
|---|---:|---:|---:|---:|
| 3 | 415 | 350 | 3165 | 82 |
| 4 | 230 | 450 | 3230 | 72 |
| 8 | 200 | 338 | 2800 | 47 |

ISO 5801 A kategorisi serbest emiş ve çıkış koşullarındaki 4. noktada aynı basınç için %15 debi payı görünür. 200 m³/h ve 450 Pa aynı satırda ölçülmemiştir. Özel 240 × 150 × 246 mm salyangoz ve dar dönüşler bu payı tüketebilir. Çalışma bölgesi, düşük debi kararlılığı ve sıcaklık düzeltmesi tedarikçiye doğrulatılmalıdır. [R3G190-RG19-41, s. 5](https://www.fansco.com/datasheets/ebmpapst/R3G190-RG19-41.pdf#page=5) 305 m³/h ve 450 Pa alternatifini sunar. Bu modelin ayrı bağlantı ve koruma kontrolü gerekir.

## Basınç kaybı ön hesabı

[Çalıştırılabilir hesap](tekfan.py) ve [kesit duyarlılığı](TekFan.csv). ρ=1,20 kg/m³, V=Q/A, dinamik basınç q=ρV²/2. Toplam kayıp tek kritik yol üzerindeki ΣKq + f(L/Dh)q + ızgara kaybıdır. Paralel zonların basınç kayıpları toplanmaz. Tam debinin tüm kanal boyunca ve en büyük branşta akışın 90 m³/h olduğu varsayımları temkinli tarama içindir.

| Kesit | Ortalama hız m/s | Dinamik Pa |
|---|---:|---:|
| İlk dik taslak 104 × 17 mm | 31,42 | 592,4 |
| Rev C dik 104 × 55 mm | 9,71 | 56,6 |
| Yatay 104 × 44 mm | 12,14 | 88,4 |
| Dağıtıcı 124 × 56 mm net, L656 mm | 8,00 | 38,4 |
| Ø78 branş 90 m³/h | 5,23 | 16,4 |

Dik dönüş için K=1,10, yatay geçiş için 0,85, branş girişi, açık klape, kanat ve mazgal için birlikte 7, ızgara için 30 Pa, Dh=77,16 mm ve Darcy f=0,025 seçildi. Bunlar ölçülmemiş varsayımlardır. İlk 17 mm dik kesitte 880 Pa çıkan tahmin, 55 mm ile **291 Pa** olur. Sırasıyla K=1,5 / 1,2 / 10 ve kirli ızgarada 65 Pa varsayılırsa **428 Pa** çıkar. Son durumda sadece 22 Pa pay kalır. Gerçek ızgaranın, keskin köşelerin, kaçakların ve kısılmış klapelerin etkisi bu tahmini aşabilir. Fan emişinin sıcak mazgal havasını yeniden çekmediği kontrol edilmelidir.

## Isı ve kontrol sınırları

Hava gücü 200/3600 × 450 = 25 W. Havanın taşıyabildiği ısı ρ Q cp ΔT, cp=1005 J/(kg K). 30 K ısınma ve 1,20 kg/m³ için Z2/Z3'te 50/75 m³/h yaklaşık 503/754 W taşır. 1,15 kg/m³ olursa yalnız 482/722 W olur. Bu nedenle deneyde üç kola **40/60/90 m³/h** vererek 10 m³/h dağıtım ve kaçak payı bırakın. Bunlar eşzamanlı kapasite testi içindir. Üretimde Z1 ısıtıyorsa klapesini kapatın. Z2 ve Z3 için 60 ve 90 m³/h, 1,15 kg/m³ ile 578 ve 867 W teorik taşıma sağlar.

Kovanın gerçekten havaya aktaracağı güç de sınırlayıcıdır. CAD'de zon başına 16 halka, Ø106 dış ve Ø76 taban, 1,5 mm kalınlık ve toplam 78 mm taban boyu ile yaklaşık 0,158 m² açık geometrik alan bulunur. 25→55 °C hava ve 190 °C kovan için Z3’te 750 W atım, ortalama 150 K farkta yaklaşık 5 W/K toplam iletkenlik ve 31,6 W/(m² K) etkin katsayı gerektirir. Temas, kanat verimi ve akışın soğutucuyu dolaşması bu değeri düşürebilir. Ayırıcı R37 ve kovan R35 arasında kalan 452 mm² kesit, bir branşın yaklaşık %9,5'i kadardır. Bu bir kaçak debisi tahmini değildir.

## Prototipte kabul

1. Kalibre edilmiş geçici debi ölçümü ve statik basınç prizleriyle tezgâhta salyangoz ve ızgara takımının eğrisini çıkarın. Sabit debide 450 Pa şartını ve kurulu makinede 40/60/90 m³/h dağılımını ayrı doğrulayın. Hız komutu, takometre, güç, emiş sıcaklığı ve kirlilik durumunu kaydedin.
2. Üç klapeyi kapalıdan açığa tek tek süpürün. Sıcak ve soğuk durumda mil, aktüatör ve palet boşluklarını denetleyin. Her adımda diğer iki kolun debisini ve basınç toparlanmasını izleyin. Fan hızını dağıtıcı basıncına göre değiştirin. Tüm talepler sıfırken fanı durdurun. Ölçülen basınç ve debi aralıklarını kapalı çevrim sınırlarına aktarın.
3. Kararlı yükte eşzamanlı Z2 ≥500 W ve Z3 ≥750 W için ayrı egzoz toplama başlıklarıyla net hava entalpisi artışını ölçün. Isıtıcıyla yük taklidi yapılırsa bunun sınırlarını kaydedin. Kaçak, ortam karışımı, fan ısısı ve ölçüm belirsizliği düzeltilmiş alt güven sınırları hedefleri karşılamalıdır.
4. Ortak fan kaybı üç zonu birden etkiler. Güvenli test düzeneğinde fan, tıkalı mazgal, ayrılmış klape bağlantısı ve yanlış geri besleme senaryolarını sınayın. Takometre tek başına akışı kanıtlamaz. Debi ve bağımsız sıcaklık korumaları doğrulanmadan 220 Nm sürekli işletmeye izin verilmez.
