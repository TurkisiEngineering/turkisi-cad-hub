# MİHENK 30 · Durum geçiş şartnamesi

Bu metin çalıştırılamaz. Güvenlik denetleyicisi yazılımı ve PLC programı için ayrı doğrulama gereklidir. K410…417 kanal listesi kapasite talebidir. Modül uyumu, K ve J tipi girişlerin birlikte ayarlanması, hızlı sayıcı pinleri, 24 V çıkış akımı, güvenli I/O sayısı ve ilave cihaz alanını kesinleştirin. PLC adresleri henüz atanmadı.

## Geçişler

1. **Enerji geldi** → KİLİTLİ. Hareket, ısı ve besleme talebini temizle. Önceki üretim durumunu otomatik yükleme. Güvenlik denetleyicisi ayrı olarak izinleri gözetir.
2. **KİLİTLİ** → BEKLE. Arıza sebebi giderilmiş, güvenlik zinciri sağlıklı, geri bildirimler tutarlı, alan kontrol edilmiş ve K08'e bilinçli basılıp bırakılmış olmalı. Reset cihaz çalıştırmaz.
3. **BEKLE** → ISIT. Yeni ısıtma komutu, açık akış yolu, bilinen uyumlu reçine veya belgeli temiz makine, önceden onaylanan basınç ve ısı limitleri, korumalar, su, fan ile klapelerin işlev testi ve yardımcılar şarttır. Kimliği belirsiz kalıntıda ısıtma engellenir.
4. **ISIT** → DENGELE. Beş metal probu kendi hedefi çevresinde onaylı bantta ise zaman say. Bir kanal aralık dışına çıkarsa süre sıfır. Kopuklukta kilitli arıza. Temiz başlangıçta en az 30 dakika, uyumlu reçineyle durmuş ve yeniden ısıtılan makinede en az 60 dakika. [R30](../01_Arastirma/R30.md) sürelerinin gerçek çekirdek sıcaklığıyla doğrulanması gerekir.
5. **DENGELE** → HAZIR → DÜŞÜK HIZ. Süre bitince bekle. Granül serbest bırakma izni yoksa beslemeyi ve üretim başlangıcını kilitle. Yeni başlatma komutunda doğrulanmış düşük hızla ilerle. Hareket izni ile ısı izni ayrıdır. Çıkış yoksa hız artırma. Doğrulanmış ilk ürün süresinde çıkış oluşmazsa kilitle. Ölçüm başlamadan TT-M değeri akış kanıtı olarak kullanılamaz.
6. **DÜŞÜK HIZ** → ÜRETİM. Akış gözlemi, TT-M 177–204 °C, normal basınç ve kararlı tork, doğrulanmış soğutma, hız geri beslemesi ve hat izniyle hız basamaklarını aç. Hedef 75,9 dev/dk vida, yaklaşık 1161 dev/dk motor. 250 Nm vida komut tavanı ilk kabuldür. Tahrik güvenlik işlevi olarak kullanılamaz. Komut, sürücüden okunan değer ve gerçek şaft ölçümü ayrı kaydedilir.
7. **ÜRETİM** → PLANLI DURUŞ. K09 ile yükleme ve beslemeyi kes. Kurutucuyu üretici onaylı beklemeye al. Açık yol ve tüm korumalar sağlıklıysa onaylı temizleme reçetesi uygula. Hız sıfıra inince ısı talebini kaldır. Artık ısı için soğutma ve gözetimi sürdür. Güvenli koşullarda BEKLE'ye dön.
8. **Her durum** → ARIZA. Kilitleme matrisi bütün normal geçişlerden önceliklidir. Standart PLC, güvenlik denetleyicisini geçersiz kılamaz. Tıkanma veya disk olayında otomatik süpürme ve ters çalışma yok. Basınç tutulmuş kabul edilir. Isıtma yeniden açılmaz. Nedeni araştır, yetkili izolasyon ve yeniden devreye alma sonrası KİLİTLİ durumuna dön.

## Doğrulama kaydı

Önce enerjisiz test düzeneğinde ve izole sinyal simülatörüyle [28 hata senaryosunu](Kilit_test.csv) uygulayın. Gerçek kalıp tıkamayın, güvenlik zincirini köprülemeyin. Fiilî duruş zamanı ve artık ısının doğrulanması kontrollü prototip testidir. Sensör tetikleme, güvenlik çıkışı değişimi, hız sıfır, en yüksek basınç ve sıcaklık zamanlarını ortak saatle kaydedin. Geçici olay çözünürlüğünü en kısa tepki süresinin onda biri veya daha iyi seçin. Normal üretim için saniyelik kayıt, hızlı güvenlik testi için ayrı kayıt cihazı öngörün.

Kayıt başına makine ve yazılım revizyonu, reçine lotu, ölçü aleti kimliği, kalibrasyon, tarih, sorumlu, uyarım, beklenen ve gözlenen değer, belirsizlik, karar ve imza gerekir. Testlerin hiçbiri fiziksel olarak yürütülmedi.

## Rev C · Paralel izinler

- **Kurutma** bağımsız komutla başlar. Yükleme ve hazır malzeme çıkışı ayrı izinlerdir. Kurutucu korumaları, giriş havası, parti, çiy noktası, gerçek sıcaklık, etkin kütle ve numune nemi doğrulanır. Soğuk dolum sonrası hava set değerine ulaşması tek başına yeterli değildir. Başlangıç partisinde en soğuk granülün doğrulanmış sıcaklık bandına girmesinden sonra üç saat sayılır. Kesintide tarihi bilinmeyen stok ayrılır veya onaylı reçeteyle yeniden hazırlanır. Sürekli doldurmada izleyici deneyle gösterilmiş asgari stok ve geçiş süresi şarttır. Aksi halde yalnız doğrulanmış parti çalışması yapılır.
- **Soğutma** için başlatma öncesi her klapeyi ve dal akışını ayrı test edin. Ortak fanın devir kaybı, ölçüm arızası, talep varken debi yetersizliği veya izlenen klape uyuşmazlığında ısı ve besleme kesilir, duruş kilitlenir. Komutlu sıfır akış, arıza sonucu sıfır akıştan ayrı değerlendirilir. Geri bildirim dönüşü otomatik yeniden başlatmaz. Artık ısı giderme yalnız güvenli kalmış yollarda sürer.
