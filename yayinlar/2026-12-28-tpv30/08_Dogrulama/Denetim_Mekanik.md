# MİHENK 30 · Bağımsız mühendislik denetimi

**E14 · Rev B · İmalata ve sıcak çalışmaya onay verilmedi.** Hedef debi, seçilen akış varsayımlarıyla hesaplanabiliyor. Destekli vida davranışı, soğutma kapasitesi, montaj boşluğu ve malzeme verisi için deney gerekiyor. Aşağıdaki hesaplar model içi çapraz kontrol sağlar. Ölçüm sonucu içermez.

## 1 · Geometri ve kapasite

Referanslar [arayüz B](../03_CAD/Arayuz.md), [vida betiği](../03_CAD/vidab.py), [R01](../01_Arastirma/R01.md), [reoloji](../01_Arastirma/R08.md) ve [kanal denklemleri](../01_Arastirma/R09.md). P=30 mm ile 6+8+14=28 tur ve 840 mm tamdır. Kuyruk ve koni bu uzunluğa dahil edilmez. Ø29,92 / Ø20,92 / Ø26,52 ile çelikte 4,50 / 1,70 = 2,647 ve kovan yüzeyine göre 4,54 / 1,74 = 2,609 bulunur. Bir turdaki kullanılabilir yaklaşık hacim oranı 2,347. Sipariş ve muayenede oran tanımı belirtilmeli.

Bağımsız örtüşme kontrolü için her eksenel dilimde π[30²−0,1·29,92²−0,9·d²]/4 mm² boşluk varsaydım. Doğrusal d geçişinde d² ortalaması (d₁²+d₁d₂+d₂²)/3 olur. İlk, geçiş ve son bölge hacimleri 58,90, 56,88 ve 58,55 cm³, toplam 174,33 cm³. Yığın yoğunluğunun 550'den 840 kg/m³'e doğrusal değiştiği bölgede alan ile yoğunluk çarpımını integre ederek 120,02 g ve 61,72 s buldum. 50 cm³ dolu kafa varsayımıyla toplam 83,32 s. Kanat dibi kavisleri, kısmi doluluk ve ölü bölgeler ölçümle ayrılmalı. Rev A metnindeki derinlik ve envanter değerleri Rev B ile eşleştirildi.

75,90 dev/dk ve 840 kg/m³ ile hedef 2,31481 cm³/s. Aynı 3 mm çap için plaka basınç kaybının kalıp kaybına oranı (12/36)·37⁻⁰·²⁴⁸ ≈ 0,1361. 47,76 + 6,50 + varsayılan 15 = 69,27 bar. Açınımda u=πDn cosφ/60, η≈696,5 Pa·s. Fd=0,963293 ve Fp=0,957376 alınca sürükleme 2,39325, basınç geri akışı 0,07766 cm³/s. Net 7,002 kg/sa. Ek 0,00232 cm³/s kaçak çıkarılırsa yaklaşık 6,995 kg/sa. Bu fark bile kabul kuralındaki alt sınırı etkiler. [Debi modelindeki](../02_Hesap/Debi.md) farklı TPV sınıfına ait K ve n değerleriyle 7 kg/sa garantisi kurulamaz. Aynı lotta pVT ve kapiler eğri, doluluk, debi ve net eriyik sıcaklığı ölçülmelidir.

## 2 · Motor, çekirdek ve baskı yatağı

* 1,75 kW kabulünden 75,9 dev/dk’da 220,17 Nm hesapladım. 250 Nm yazılım sınırına kadar %13,55 ek moment kalıyor. 0,30 kWh/kg halinde 264,2 Nm istenir ve sınır aşılır. Sabit 1,75 kW kabulüyle hız penceresi 66,85–94,12 dev/dk. Sürükleme katsayısı %20 düşerse modelin 95,42 dev/dk talebi üst sınırı aşar. Tork ölçümü ve takometre verisini kütle kayıtlarıyla zaman eşleyin.
* τ=16T/(πd³) ile 250 Nm ve Ø20,92 için 139,07 MPa. 200 bar varsayımında F=14,14 kN, eksenel gerilme 41,13 MPa. Öz ağırlık eğilmesi 16,35 MPa ile K=1,4 için eşdeğer yaklaşık 347 MPa. 544 MPa varsayılan sıcak akma ve 1,5 hedefe göre K yaklaşık 1,465'i aşarsa marj tükenir. Isıl işlem kesiti, gerçek sıcak akma, ilk kanat ve altıgen geçişindeki yorulma için malzeme belgesi ve yerel gerilme analizi gerekir.
* [51408](../01_Arastirma/R19.md) için 69,27 bar tam izdüşümle 4,896 kN, 75,9 dev/dk ve C=95,6 kN ile L₁₀h≈1,63 milyon saat çıkar. 200 bar, 1,5 yük katsayısı ve 94,12 dev/dk birlikte uygulandığında aynı formül yaklaşık 16.225 saat verir. İkisi de sabit yükte teorik bilya yorulmasıdır. Gerçek çevrimde devir sayısıyla ağırlıklı P³ ortalaması, ön yük, kirlenme, yağ ve sıcaklık dahil edilmelidir.
* [Kartuş modelinde](../03_CAD/drive.py) iki 6008 eksen merkezi X=−245,5 ve −79,5 mm. Sadece etkin vida ağırlığı 32,30 N, ağırlık merkezi X≈455,44. Serbest statik moment dengesi ön yatakta 136,4 N, arkada zıt yönlü 104,1 N verir. Arka değer [R20](../01_Arastirma/R20.md) genel ön taraması olan 115 N altındadır. Tam mil, kaplin, film ve kaçıklık bu dağılımı değiştirir. İki radyal dış bileziği eksenel olarak sıkıştırmak SKF baskı yolunu bozabilir. Montajda bir serbestlik ve sınırlandırılmış karşı tutma sağlayıp gerçek kuvvet yolunu ölçün.

## 3 · Boşluk, sehim ve burkulma

Ø30,000…30,010 ve Ø29,920±0,005 ile radyal 37,5…47,5 µm. [1.8550 malzeme föyünün](https://doerrenberg.com/fileadmin/special_steel/files/pdf_en_products_neues_Design/1.8550_en.pdf) 20–200 °C için verdiği 12,7 µm/(m·K) kullanıldığında 40 K daha sıcak vida yaklaşık 7,6 µm götürür. En dar noktada yaklaşık 29,9 µm kalır. Örnek olarak 10 µm eksen hatası, 20 µm toplam salgının 10 µm radyal etkisi ve 5 µm biçim hatası bağımsız tüketilirse destekli sehim ve belirsizliğe yalnızca 4,9 µm kalır. Bu örnek tolerans ataması değildir. Aynı hatayı iki kez saymamak için ortak datumlu harita gerekir.

Ø70,36 kızak deliğinde Ø70 kovan 20'den 190 °C'ye çıkıp kızak soğuk kalırsa nominal 180 µm radyal payın yaklaşık 104 µm'si kalır. Sabit noktadan uzama, boru ve kablo yükleri dahil ölçülmeli. Nominal diametral boşluk sıcak eksen doğruluğunu tek başına sağlamaz.

* 1 mm dilimlerde gerçek değişken çekirdek I=πd⁴/64 ve kütleye %10 kanat ekleyerek sanal iş integrali ∫M(x)(840−x)/(EI)dx ≈1,251 mm çıktı. Bu 40 µm nominal boşluğun yaklaşık 31 katı. Kovanla sınırlandırılmış gerçek şekli veren çözüm için malzeme filmi ve temas rijitliği gerekir.
* Bağımsız 2 mm sabit özellikli dilimlerde θ ve moment M aktarımında k=√(F/EI), c=cos(2k), s=sin(2k) için matris satırları [c, s/(kEI)] ve [−kEI·s, c]. Başlangıç [0,1] ve uç M=0 koşulunun ilk kökü 8.426 N. Tam Ø30 izdüşümünde 119,2 bar eşdeğeridir. 115 bar kesme ve 140 bar bağımsız eşik bu basit modelle güvenli ilan edilemez. Yayılı yük, yatak ve film desteği, sıcaklık ve duruş gecikmesi için birlikte doğrulama gerekir. [Kabul planındaki](Kabul.md) ön şartlar bu yüzden korunmalı.

## 4 · Isı atma ve ölçümle kapatılacak konular

220 Nm ve 75,9 dev/dk mekanik güç yaklaşık 1.749 W, ürüne giden varsayımsal entalpi 610 W. Zonlara dağılım ölçülmemiştir. [Isıl modelde](../02_Hesap/Isil.md) Z3 için 620 W, tasarım payı dahil 750 W gereksinim görülüyor. 30 K hava artışında 1,2×1005×64×30/3600≈643 W, [aday fanın](../01_Arastirma/R14.md) serbest akışındaki teorik üst sınırdır. 620 W için bile yaklaşık 61,7 m³/sa gerekir. Siper ve kanatlar nedeniyle statik basınç kaybı olduğunda bu debinin sağlanacağı gösterilmemiştir. Z2/Z3 için ayrı ayrı en az 49,8/74,6 m³/sa çalışma debisi ve 500/750 W gerçek yeterlilik ölçülmeli.

Z1 ilk bandının 300 W anma gücü −%10 sınırında 270 W olabilir. %66 payla toplam izinli çıkış 409 W'a iner. 120 Nm senaryosunda 401 W talebe yalnız 8 W kalır. Gerilim düşümü ve ısı kayıplarını da içeren güç rezervi, bağımsız sıcak nokta sensörü ve SSR arıza tepkisi doğrulanmadan reçeteyi kilitlemeyin. Sonuçların tümü analitik veya sayısal taramadır. Tezgâh testi yapılmadı.
