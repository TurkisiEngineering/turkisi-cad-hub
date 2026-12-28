# D11 · Kütle, yük yolları ve sol boyunca enerji

**Kapsam.** D11, ilk tahsisleri ve üç solluk ısıl hesabı korur. Dolu zarf sütunu, ana montajdaki tüm R2 parçalarıyla yeniden hesaplandı. Güncel uçuş kütleleri ve kabul ölçütleri [D30 incelemesinde](reconcile.md) yer alır.

**Kütle bütçesi henüz kapanmadı.** 820 kg, hareket ve iniş hesaplarında kullanılan tasarım hedefi. Parçaların CAD malzeme etiketleri tüm hacme uygulandığında yüzey aracında 1285.6 kg eşdeğeri elde ediliyor. 465.6 kg fark, hem zarf modelleme hem hafifletme işidir. Gerçek kütleyi belirlemek için içi boş ekipman modelleri, tedarikçi verileri ve tartım gerekir. Bu çalışmadaki yük değerleri tahsise bağlıdır.

![Kütle ve güç karşılaştırması](../gorsel/budgets.png)

## Tahsis ve hacim denetimi

|Birim|Tahsis kg|Dolu zarf kg|Fark kg|
|---|---:|---:|---:|
|Gövde|386.05|899.1|+513.0|
|Yürüyüş|158.00|199.2|+41.2|
|Tekerler|120.00|97.7|-22.3|
|Direk|35.00|40.5|+5.5|
|Kol|54.00|23.4|-30.6|
|Drone ve taşıyıcı|21.95|25.8|+3.8|
|Sky Crane kuru|510.00|1442.7|+932.7|

Altı yüzey alt sistemi 775 kg. Sisteme ayrılan 45 kg büyüme payı ile 820 kg. Gövdede 160 kg kabuk ve taşıyıcılar, 80 kg jeneratör, ısı devresi ve radyatör, 30 kg batarya paketi, 65 kg aviyonik, dağıtım ve haberleşme, 51,05 kg bilim yükü ve altyapısı ayrıldı. Bunlar kütle hedefleri. Drone kaleminde 1,95 kg uçan araç, 7 kg kalkan ve 13 kg tutucu, vinç ve arayüz bulunur. İniş öncesi montaj 820 + 510 + 340 = 1.670 kg. Yakıt yalnız 340 kg kaleminde hesaba katılır.

UAV kökü ve mafsal ağacındaki altları toplam 17 grupta 188 katı içeriyor. Uçan parçaların dolu zarf eşdeğeri 6,689 kg. Kalkan ve araç üzerinde kalan bağlantılar bu değere katılmadı. Dolu zarf hesabı yalnızca hacim tutarlılığını denetler.

Hesap her tekrar için CAD katı hacmi ile yoğunluk çarpımını toplar. Varsayılan yoğunluklar kg/L olarak Al 2,70, Ti 4,43, çelik 7,8, NiTi 6,45, CFRP 1,60, poliimid 1,42, cam 2,5, silis 2,2, kablo 4,0 ve hücre 5,3. Renk kodu copper turuncu anodize Al. Ekipmanların gövdeleri dolu prizma veya silindir, örneğin iki batarya zarfı 137.3 kg ve iki tankın silindirik ısıl örtü zarfı 555.0 kg çıkıyor. Önce bunların gerçek donanım kütlelerini girin. Dolu üst tabla 84.6 kg. 15 mm yerine iki 1 mm Al yüz ve 13 mm, 80 kg/m³ çekirdek, kenar dolgusu hariç yaklaşık 13.5 kg verir. Bu değişiklik ancak yüz burkulması, burç çekme ve titreşim deneyiyle kabul edilebilir. Sonraki adım masif rocker gövdelerini ve askı mesnetlerini boşaltmak. Füzyon, kablo ayrıntıları, rezerve edilen ancak çizilmeyen donanım ve gerçek kompozit layup dikkate alınmadı.

## İki alternatif donanım kestirimi

Aynı yerleşimde belirli katılar yerine aşağıdaki modülleri koyan iki hesap yapıldı. Kalan kalemler çizili kütleleriyle taşındı. Uçan araç alt satırı toplama ikinci kez eklenmedi. Bunlar dağılımın alt ve üst güven sınırları değildir.

|Kütle • kg|İyimser|Nominal|
|---|---:|---:|
|Gövde|353.73|430.81|
|Yürüyüş|152.47|178.53|
|Teker|101.65|107.52|
|Direk|32.67|38.15|
|Kol|54.00|54.00|
|UAV, yalnız uçan kısım|1.82|2.41|
|UAV dahil taşıma grubu|15.82|22.41|
|Yüzey aracı, yedeksiz|710.34|831.41|
|Yüzey aracı, 45 kg payla|755.34|876.41|
|İniş kademesi, kuru|434.14|590.37|
|Motorlu iniş başlangıcı, yedeksiz ve 340 kg yakıtla|1484.48|1761.78|

**Sonuç.** Büyüme payı eklenmeden nominal araç ile 820 kg hedef arasındaki fark +11.4 kg. Kademe ile 510 kg farkı +80.4 kg. 1,95 kg ile uçan alt sistem farkı +0.46 kg. CAD üzerinde hafifletme ve modüller ayrı ölçülene kadar D01–03 ve uçuş hesapları hedef kütleye bağlı kalır. Aynı rotor alanında ideal askı gücü nominal kütlede (m/1,95)¹·⁵ = 1.37 çarpanıyla değişir.

* **Gövde.** [JPL görev dosyası](https://www.jpl.nasa.gov/news/press_kits/mars_2020/download/mars_2020_launch_press_kit.pdf#page=38) iki pakette 26,5 kg ve jeneratörde 45 kg bildirir. Paket için ilk değere nominalde 3,5 kg ekledim. Veri kutuları, bilgisayarlar ve regülatörlerin 76.5 L zarfına kabuk ve kartlar için 0,38 / 0,56 kg/L varsaydım. Üst ve alt panelde 4.88 m² × 5,3 / 7,5 kg/m² sandviç, yan kapak ve uç perdelerde dolu kesitin %18 / %27’si, dikmelerde içi boş kesitle %24 / %38’i, kaset ve ısı yayıcılarda %42 / %63’ü kaldı. Bilim yükü ve resmedilmemiş termal tesisat için 55 / 76 kg eklendi.
* **Uçan araç.** 4 palanın 0.184 m² tek yüzüne iki tarafta 0,20 / 0,30 mm CFRP, toplam 72 / 100 g kiriş ve çekirdek eklendi. Rotor palaları 189 / 276 g. [NASA batarya çalışmasındaki](https://www.nasa.gov/wp-content/uploads/2024/01/battery-system-design-testing-and-operation-for-the-mars-perseverance-rover-and-ingenuity-helicopter.pdf#page=18) 273 g hücre grubunu ambalajla 310 / 360 g aldım. Tahrik ve rotor kafası 460 / 620, elektronik ve optik 280 / 370, gövde ve ayak 310 / 400, panel 130 / 180, ısı ve kablo 140 / 200 g modül tahminidir. Roverda kalkan 5 / 7 kg ve tutucu, vinç, arayüz 9 / 13 kg. İnce kabuk burkulması, rezonans ve enerji yeterliliği ayrıca sınanmalı.
* **Kademe.** Dolu tank ve uç hacimleri yerine destek bantları dahil 47 / 68 kg kapalı donanım tahsisi, motor ve arayüz için birim başına 13 / 18 kg, çizilmeyen ortak servisler için 45 / 75 kg ayrıldı. Tablayla ana kiriş ve askı mesnetleri cepli kesitte dolu değerin %25 / %38’i, üç tür aviyonik zarf gövdeyle aynı etkin yoğunlukta. Bu sayılar ekipman teklifleriyle sınanacak varsayımlardır.
* **Diğerleri.** Rocker ve bogie kesitinin %35 / %55’i, optik tablanın %38 / %60’ı bırakıldı. Hareket ve direk için sırasıyla 12 / 20 ile 2 / 4 kg eyleyici ve bağlantı eklendi. Teker setine %4 / %10 bağlantı payı geldi. Boş ekipmanlı kol için D03’ün 54 kg tahsisi korundu.

## Kütle merkezi

D03 referansı direk dik, kol katlı, yükler yerindeyken CG = (0, 0, 820) mm varsayar. Aşağıdaki değişimler Σmᵢrᵢ / Σmᵢ ile bu kalibrasyona uygulanır. Direğin hareketli 23 kg kısmının dik merkezini (650, 330, 1860) mm, kalkan ve helikopter merkezlerini (0, 0, 265) ve (0, 0, 460) mm aldım. Kalibrasyon gerçek tartımın yerini tutmaz.

|Durum|kg|X / Y / Z mm|
|---|---:|---|
|Direk katlı, tekerler açık|820|-17.67 / 0.00 / 802.33|
|Direk dik, kol kapalı|820|0.00 / 0.00 / 820.00|
|Kol en ileri CG konumunda|820|47.85 / -9.00 / 810.44|
|Kol yuvada, kalkan ayrıldı|813|0.00 / 0.00 / 824.78|
|Helikopter de ayrıldı|811,05|0.00 / 0.00 / 825.66|

Direk katlıyken D07 arka askı oranı 48.30 %. D02 nominal tepe toplamı 3.963 N alınırsa arkada 1914 N oluşur. Bu, tam merkezli 1.871 N tahminini yükseltir. Kızak 100 mm yukarı giderse en çok 278 kg yürüyüş+teker tahsisiyle Z artışı ≤33,9 mm. Kademe, kuru ve yakıt merkezleri (0,0,2150) ve (0,0,2468) mm varsayılırsa fren başında birleşik Z yaklaşık 1553 mm, 7 m askıda temas öncesi 126,7 kg yakıtla 4479 mm. İkinci değer iki ayrı gövdenin bileşkesidir. Yüzeyde devrilme hesabı için araç merkezi kullanılmalı.

## Şasi ve yerçekimi

Üst iki 100 × 58 × 4 mm alüminyum kutu kirişin her biri için 1.610 mm açıklıklı basit mesnet, merkezde 820 g/2 yük ve E = 69 GPa varsayıldı. Düşey boyut 58 mm. I = (100×58³ − 92×50³)/12. Eğilme gerilmesi FLh/(8I), sehim FL³/(48EI). Mars 3,71 m/s² için 26.6 MPa ve 2.87 mm. Dünya 9,80665 m/s² için 70.3 MPa ve 7.59 mm. D02 toplam 3,86 kN ortalama temas tepkisiyle 33.7 MPa. 1,5 katsayılı Dünya statik deneyi en az 105.4 MPa izin verilebilir gerilme gerektirir. Gerçek birleşimler, alt kirişlerin katkısı, burulma ve dinamik tepe yükü ile sonuç değişir. Çapraz teker testinde şasiye gerinim ölçer ve deplasman sensörü bağlanmalı.

## Isı ve batarya • üç sol simülasyonu

Bir sol 24,66 saat. Elektrik üretimi 110 W, dağıtım %90, yıllık azalma senaryosu %3. İki 43 Ah, 28 V paket başlangıçta toplam 2.408 Wh. Beşinci yılda %80 kapasite, soğuk arızada ayrıca tek paket. Başlangıç %75, üst sınır %95, görev kesme %20. Şarj %93, deşarj %92 verim, şarj yalnız 0…25 °C. Hücre gerilim eğrisi ve soğuk kapasite kaybı çözülmedi.

Taban 36 W. Yerel saatte 08.00'de 30 dakika 100 W ön ısı, 09.00'da 72 dakika 300 W sürüş, 11.00'de 30 dakika 85 W tarama, 12.00'de 60 dakika 210 W bilim, 13.12'de 45 dakika 40 W araç altı destek, 14.00'te 12 dakika 85 W görüntüleme eklenir. UHF 07.00 ve 17.00'de 8'er dakika 60 W. Uzun rotada sürüş süresi %46 artar. Koruma kipinde taban 21 W ve yalnız haberleşme, ısıtma aktiftir.

İki ısıl düğüm 28 ve 64 kJ/K. Batarya ve aviyonik dış iletkenlikleri 0,28 ve 0,32 W/K, aralarında 0,6 W/K. Kutuda 12 W temel ısı ve ek yüklerin %10'u kalır. Çevre −56 ± 41 °C sinüs, tepe 14.00. Aviyonik 12 °C altında MMRTG atık ısısından en çok 25 W alır, 20 °C üstünde radyatör en çok 1,5 W/K ekler. Batarya 8 °C altında 95 W ile sınırlı oransal ısıtıcı kullanır. Başlangıç 9 ve 10 °C. Soğuk ve koruma örneklerinde çevre 25 K daha soğuk, dış iletkenlik iki kat ve ısı geri kazanımı sıfır. Enerji dengesi yaklaşık 60 s ileri Euler adımıyla çözülür.

|Senaryo|Bara Wh|Yük Wh|Isıtıcı Wh|Net Wh|Tepe W|A/paket|En düşük %|Batarya °C|Aviyonik °C|
|---|---:|---:|---:|---:|---:|---:|---:|---|---|
|Başlangıç|2441|2002|388|+330|350|5.7|68.6|6.7 … 8.9|8.1 … 13.2|
|Yıl 5|2096|2002|388|+2|350|6.0|57.8|6.7 … 8.9|8.1 … 13.2|
|Soğuk arıza|2096|3270|1656|-1277|402|14.4|0.0|3.9 … 8.8|-33.5 … 9.9|
|Koruma|2096|2223|1689|-157|159|3.4|55.8|3.9 … 8.8|-34.7 … 9.9|
|Uzun rota|2096|2163|384|-170|350|6.0|31.0|6.7 … 8.9|8.1 … 13.8|
|Kısa sürüş|2096|1825|391|+191|350|6.0|67.7|6.7 … 8.9|8.1 … 12.8|
|Isıl yedek|2096|1652|1118|+412|133|2.2|75.1|5.3 … 8.9|-20.4 … 10.0|

Enerjiler üçüncü sol, uç değerler üç sol boyunca. Net, depolama kayıpları sonrasında üst sınırda kısılmadan önceki denge. Akım 24 V altında eşit paylaşımlı talep. Negatif net uzun görevde sürdürülemez. %20 altı plan kabul edilmez. CSV’de sıfır altı sanal bakiye talebin karşılanamadığını gösterir. Isıl eğriler kesme eşiğinden sonra harici besleme varsa geçerlidir. Körlemesine görev sürdürmek yerine bir sonraki sol için enerji tahmini, düşük kapasitede sürüş iptali, yedek paket ve ısı köprüsü onarımı tasarım kapısıdır.

**Revize operasyon.** Beşinci yılın standart planındaki marj 2 Wh/sol altında kalıyor. O nedenle günlük sürüşe 36 dakika tavan öneriyorum. Üçüncü solda depolama kayıpları sonrası ek pay 191 Wh. Köprü iletkenliğinin iki katına çıktığı arızada yalnız yük kesmek yetersiz. Önceden yerleştirilecek ayrık ısı köprüleri ve yalıtım ile arıza anı toplam dış iletkenliğini nominalin 1,3 katında sınırlayan yedek tasarımda, tek paket ve ısı geri kazanımı kaybıyla koruma kipi +412 Wh/sol veriyor. Kabul için termal odada bu sınır ve en düşük aviyonik sıcaklığı doğrulanmalı. İki tasarım da henüz denenmedi.

## Veri ve dayanıklılık

İki 480 s röle penceresi × 1 Mbit/s × %70 / 8 = 84 MB/sol. Örnek kota sağlık 4, rota 12, bilim 46, uçuş 18 MB. 4 MB yedek kalır. Bir pencere kaybı 38 MB birikim yaratır. Sağlık ve özetler öne alınır, ham bilim kayıtları tutulur. Bağımsız olay belleği, tek bit düzeltme, yedek bilgisayar geçişi ve aktüatör akım kilidi için toz ve sıcaklık testlerine hata enjeksiyonu eklenmeli. X bandı anteninin sınırlı görüşü nedeniyle sürekli doğrudan bağlantı varsayılmıyor.

[Hesap kodu](../src/budgets.py) · [Zaman serisi](../sim/budgets.csv) · [Isı](../arastirma/21.md) · [Üretim](../arastirma/22.md) · [Batarya](../arastirma/23.md) · [Röle](../arastirma/24.md) · [Şasi](../arastirma/25.md) · [Toz](../arastirma/26.md) · [Radyasyon](../arastirma/27.md) · [Rota](../arastirma/20.md)
