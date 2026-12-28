# D30 · R2 kütle ve yerleşim incelemesi

**Serbest uçuş kilidi korunmalı.** [D25’in](flight.md) hafif adayı 2,24216 kg. Güncellenmiş çalışma tahmini 2,496 kg. Aynı 44 saniyelik turda bu tahmin hem 530 W güç hem 5,14 Wh enerji sınırını aşıyor. 18,5 g/m³ koşulunda düşey hızın etkisiyle birlikte uçuş boyunca en az %20 itki fazlası için üst sınır **2,28990 kg**. Bu sınır yalnızca D25 yörüngesine ve rotor modeline ait. Hiçbir satır tartım sonucu değil.

## 211 CAD bileşeninin hesabı

UAV ve 16 alt grubundaki 188 parça uçuyor. 9 kalkan parçası yüzeyde, 14 bağlantı parçası gezicide kalıyor. D11'deki 7 ve 13 kg tutucu sistemi tahsisleri uçan araca eklenmedi.

| Modül | CAD adedi | Hafif, g | Nominal, g |
|---|---:|---:|---:|
| Pala | 20 | 189,00 | 276,00 |
| Batarya | 0 | 360,00 | 360,00 |
| Motor | 4 | 260,00 | 260,00 |
| Mekanik | 107 | 100,00 | 100,00 |
| Tahrik arayüzü | 0 | 110,00 | 200,00 |
| Servo | 6 | 90,00 | 90,00 |
| Sürücü | 0 | 60,00 | 60,00 |
| Elektronik | 7 | 280,00 | 370,00 |
| İskelet | 27 | 310,00 | 400,00 |
| Panel | 17 | 180,00 | 180,00 |
| Isı ve kablo | 0 | 200,00 | 200,00 |
| Dağıtılmamış | 0 | 103,16 | 0,00 |
| **Toplam** | **188** | **2242,16** | **2496,00** |

[D11](budgets.md) nominal bileşenlerinin yuvarlak gram değerleri 2.406 g ediyor. [D17](review_mass.md) 2.410 g başlangıç değerinden 87 g pala, 90 g gövde ve 90 g elektronik tasarrufu öngörüyor. [D23](r2sortie.md) bağımsız kafa zarfı için 99,16 g ekliyor. Oysa [D19](pitch.md) zarfına motor ve servo da dahil. Yeni kafa eskisinin yerini aldı. Bu nedenle hafif senaryoda 620 g tahrik tahsisinin içine servo da yerleştirildi. D25 ile karşılaştırma için 99,16 g ve 4 g yuvarlama farkı dağıtılmamış 103,16 g olarak kütle merkezine dahil edildi. Bu tutar yeni donanımın ölçülen artışı ya da kullanılabilir boş kapasite sayılamaz.

Nominal senaryoda eski tahrik ve kafa için D11'in 620 g değeri korunup ayrıca altı servoya D19'dan 90 g ayrıldı. Varsayım, eski sabit hatveli düzenin bu servoları içermediğidir. Eski tahrik tahsisinin içinde servo zaten kapsanıyorsa 2,406 kg çıkar. İki senaryoda da D19’un motor, kafa, servo ve sürücü dağılımı izleniyor. Tahrik arayüzü satırı bu modüllerden sonra kalan tahrik tutarıdır. Tasarıma özgü destek, soğutma ve uç bağlantıları için konum varsayımıdır.

[Parça kaydı](../sim/reconcile.csv) sahne sırası, kimlik, koordinatlar, hacim ve her iki tahsisi içerir. Pala kütleleri veter × açıklık, diğer CAD bileşenleri kendi modülü içindeki D11 zarf eşdeğeri oranında bölüştürüldü. Tahsis toplamları geometri hacminden türetilmedi. Sahne numarası 0 olan beş sanal kalemde batarya, sürücü, ısıl tesisat, tahrik arayüzü ve dağıtılmamış kütle gövde merkez hattında sırasıyla 380, 430, 403,5, 440 ve 403,5 mm kotlarına yerleştirildi. Hesap parça yerleşim orijinlerini yaklaşık merkez alır. İnceleme, iç parçalar modellenince yenilenmelidir.

## Motor ve servonun hacim sorunu

İki stator ve iki tahrik çanının toplam katı zarfı 9,422 cm³. Altı doğrusal servo kutusu 2,226 cm³. D19 kütlelerini yalnızca bu parçalara sığdırmak sırasıyla **27,6 ve 40,4 g/cm³** gerektirir. Bu değerler tüm hacmi D11 çeliğiyle dolduran 7,8 g/cm³ varsayımını dahi aşıyor. Sonuç, geometrik yer tutucularla tahsislerin uyuşmadığını gösterir. Daha hafif motor seçimi, kütlenin önemli bölümünün uzak bir sürücüde taşınması veya yerleşimin büyütülmesi gerekir.

Örnek boyutlandırmada etkin 5 g/cm³ varsayılırsa her motor 26 cm³, her servo 3 cm³ ister. Bir motorda iç yarıçap 4 mm ve eksenel uzunluk 12 mm kabulüyle dış çap 53,1 mm olur. Mevcut 20 mm servo dairesi bu değişikliği engeller. Bir seçenek, motoru alt gövdeye alıp çift mil ve rulman kütleleriyle tekrar bütçelemektir. İkinci seçenek, rotor aralığını ve servo dairesini beraber büyütüp sabit panel ve bırakma hacmini yeniden çözmektir. Kutu hacimleri yalnızca ölçek denemesidir. Motor başına eşit tork bölüşümüyle hafif adayda askıda yaklaşık 0,500 N·m gerekir. İki motorun karşı tork farkı ve mil kaybı ayrıca ölçülmelidir.

## Kütle merkezi ve iniş duyarlılığı

Koordinatlar mm, X / Y / Z sırasındadır. Nötr CAD'de hafif ve nominal uçan araç merkezleri 0,025 / 0 / 450,522 ve 0,032 / 0 / 451,628. 295 mm indirme sonrası ayak düzlemi üzerinde tahmini yükseklikler 155,5 ve 156,6 mm. Bunlar nötr yük dağılımı tahmini. Uçuş canlandırmasındaki gövde döndürme noktası bir ölçüm değildir.

[D26](descent.md) için 831,41 kg araç ve 590,37 kg kuru kademe referans alınmıştır. Diğer modüller sabitken yalnızca referans 2,41 kg çıkarılıp ilgili aday eklenmiştir. Direk dikken D11'in (0, 0, 820) mm kalibrasyonu ve drone için (0, 0, 460) mm başlangıç konumu kullanıldı. Önce başlangıç momentinden eski uçan araç momenti çıkarılıp yeni moment eklendi, sonra toplam kütleye bölündü. Katlamada 23 kg hareketli direk hem X hem Z'de 630 mm yer değiştiriyor. Tekerler açık.

| Durum | Araç, kg | Direk dik | Direk katlı | 300 m sonrası yakıt, kg |
|---|---:|---|---|---:|
| Hafif | 831,24216 | 0 / 0 / 820,047 | -17,432 / 0 / 802,615 | 88,328 |
| Nominal | 831,49600 | 0 / 0 / 819,938 | -17,426 / 0 / 802,511 | 88,297 |

Kalkan ve hava aracı ayrılınca her iki durumda 822 kg, merkez 0 / 0 / 825,782 mm. Yakıt, D26'nın 16 g/m³ giriş aktarımı, 340 kg yakıtı, sabit fren profili ve sabit %48,3 arka hat bölüşümü ile yeniden hesaplandı. Referans 88,308 kg. Düşük değişim aynı yörüngeyi korumak için gereken itkiye aittir. Kontrol hataları, atmosferik girişte kütle etkisi ve yönelim geribeslemesi bu fark hesabına dahil edilmedi. D11'in 45 kg sistem büyüme payı bu tabloda yoktur. İki aday da yüzey aracı için 820 kg hedefini geçiyor.

## Aynı turu izleme gereksinimi

D25'ten 25 Hz konumlar tekrar türevlendirildi ve D23 kesitleriyle gerekli kolektif, güç ve enerji çözüldü. Rampada 10 s, havada 30 s, duruşta 4 s. İki rotorda pala ataletleri dahil, göbek ataleti dışarıda. Hesap, yörüngeyi izlemek için gerekenleri gösterir. Denetleyicinin izleyeceği gerçek sapmayı tahmin etmez.

| 18,5 g/m³ | Hafif | Nominal |
|---|---:|---:|
| Pala ataleti, kg·m² | 0,02597 | 0,03793 |
| Askı payı, % | 36,49 | 22,61 |
| Statik itkinin en yüksek talebe göre payı, % | 23,85 | 11,25 |
| Düşey akışla en düşük anlık pay, % | 22,555 | 10,091 |
| En düşük payın zamanı, s | 11,88 | 11,88 |
| En yüksek kolektif, ° | 0,923 | 1,975 |
| Tepe elektrik gücü, W | 465,04 | 594,28 |
| %25 ek dönüş payıyla enerji, Wh | 4,596 | 5,199 |
| **16 g/m³ karşılaştırması** | | |
| Statik itkinin en yüksek talebe göre payı, % | 7,11 | -3,78 |
| Düşey akışla en düşük anlık pay, % | 5,994 | -4,786 |
| Gerekli en yüksek kolektif, ° | 2,370 | 3,554 |

**İtki payının hesabı.** +3° kolektifte sıfır düşey hız için çözülen statik itkiyle en büyük talebi kıyaslamak, 18,5 g/m³ için 2,31407 kg sınırı verir. Kalkıştan inişe kadarki 751 örnekte ise kendi düşey hızıyla çözülen azami itkiyi o andaki talebe böldük. Bu oranın en düşük değerini 1,20 yapan kütle 2,28990 kg. Hafif adayın bu ölçüte göre yalnızca 47,7 g payı var. Hesap düşey hızın indüklenmiş akışa etkisini içeriyor. Yanal akış, gerçek rotor etkileşimi ve kumanda hataları ölçülmeli. Yerdeki devirlenme ve duruş örnekleri itki payına katılmadı.

16 g/m³'te nominal için +3° mekanik sınır aşılıyor. 18,5 g/m³'te nominal adayın rampasını 14 saniyeye uzatmak tepeyi 499,04 W'a düşürürken dönüş paylı enerjiyi 5,399 Wh'a çıkarıyor. Dolayısıyla yalnızca rampayı değiştirmek görevi kurtarmıyor.

**Kabul öncesinde** uçan seti tartın, iki eksende askı ile merkezi bulun ve pala ile göbek ataletini birlikte ölçün. Donanım hacimlerini gerçek sargı, mıknatıs, dişli ve kablo büküm yarıçaplarıyla değiştirip D28'in süpürme kontrolünü yenileyin. Yük hücresiyle soğuk düşük basınçta azami hatve, karşı tork, akım ve ısıl davranışı ölçün. Gerçek konum belirsizliği, rüzgâr ve pervane esnemesi dahil açıklık kapanmadan serbest kalkışa geçilmemeli.

[Hesap](../src/reconcile.py) · [Sayısal denetim](../kontrol/reconcile.json)
