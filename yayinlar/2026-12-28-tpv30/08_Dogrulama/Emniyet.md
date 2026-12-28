# MİHENK 30 · E15 bağımsız emniyet incelemesi · C

**Sıcak çalışma serbest bırakılmadı.** Kontrol, belge ve hesap üzerinden yapıldı. Fiilî devre, termal performans, tahliye ve duruş süreleri henüz ölçülmedi. [Elektrik taslağı](../06_Otomasyon/Elektrik.md), [106 mantıksal I/O satırı](../06_Otomasyon/IO.csv) ve [28 bekleyen test](../06_Otomasyon/Kilit_test.csv) birlikte değerlendirilmelidir.

| Tehlike ve çalışma hali | Gereken davranış ve açık doğrulama |
|---|---|
| İlk enerji, reset, ağ kaybı ve geri dönüş | Komutları sil, otomatik başlatmayı engelle. Fiziksel reset yalnız hazır duruma geçirsin. PLC, HMI veya VFD arızası emniyet çıkışlarını geçersiz kılamamalı. |
| Soğuk kalkış veya reçine tıkacı | Beş kontrol kanalı ve doğrulanmış çekirdek ısı bekleme süresi şart. Bilinmeyen kalıntıda kilitle. Çıkış kanıtı gelmezse devir artırma. |
| Tıkanma, PS veya PT hatası | 115 bar proses duruşu, 140 bar bağımsız kesme yalnız adaydır. [Kiriş hesabı](../02_Hesap/Mekanik.md) yanal destek belirsizliğini gösteriyor. Serbest konsol için yaklaşık 119 bar teorik özdeğer, 140 bar öncesinde bile risk olabileceğini gösterir. Gerçek mesnet, film, tork, sıcak basınç sınırı ve duruş aşımı doğrulanmadan eşikleri işletmeye açmayın. |
| Tahliye ve siper | Diskin en düşük açılma basıncı, gerçek sıcaklık zarfı, en yüksek açılma artı birikme ve karşı basınç, TPV debisi ve siperli kap ayrı kanıt ister. Disk açılmasında tekrar başlatma engeli. Tahliye yönüne erişimi önle. [R25](../01_Arastirma/R25.md) |
| SSR kısa devresi, metal probu kopması, su kesilmesi | Gözetimli seri kontaktörler ve ayrı sıcaklık sınırlayıcıları gerekir. Z1 sıcak noktasını ek bağımsız kanalla koru. Kayıp su, sıcak boğaz, aşırı tork veya sürücü arızasında besleme ve hareket izinlerini kaldır. |
| Ortak fan kaybı veya klape sıkışması | Üç dalın tamamında yükü kaldır. Z2 ve Z3 birlikte 500 ve 750 W net atımı sağlayana dek sürekli yük onayı yok. Hava akışı geri gelse bile elle reset şart. Giriş ızgarası, sıcak egzoz, klape sıkışma noktaları ve fanın artık dönmesi erişim deneyine dahil edilmeli. |
| Kurutucu ısı, hava veya stok hatası | Düşük debide ısıyı bağımsız kes. Kuru hava beslemesi için kilitlenebilir izolasyon ve denetimli basınç tahliyesi gerekir. Atmosferik granül haznesine hat basıncı uygulanmaz. Egzoz tıkanması, toz, yoğuşma, yükleme taşması ve düşmeye karşı destek ayrıca incelenmeli. |
| Sürgü ve hazne sökümü | F18 el sürgüsünün otomatik kapandığı varsayılmaz. Beslemeyi kesen son elemanı ve kapalı konum gözetimini kanıtlayın. Sökülebilen kurutucunun altında vidanın erişilemez kaldığını sabit ızgara ve erişim mastarıyla doğrulayın. [HSE PPIS7](https://www.hse.gov.uk/pubns/ppis7.pdf) |
| Acil duruş, servis ve temizlik | Her iki acil duruş noktası, koruyucu kilit, STO, ısı kesme ve besleme kesimi tek hata altında sınanır. Dönüş, eriyik basıncı, DC bara, artık ısı, basınçlı hava ve askıdaki yük ayrı kontrol edilir. Kilitleme ve sıfır enerji doğrulaması gerekir. [OSHA enerji izolasyonu](https://www.osha.gov/control-hazardous-energy) |

### Hesap denetimi

30 K hava artışı için ρ=1,2 kg/m³ ve cp=1005 J/(kg K) varsayımıyla 200 m³/h ideal taşıma kapasitesi 2,01 kW olur. Z2 ve Z3 tek başına 124,4 m³/h tüketir. Z1 ve kaçaklara aritmetik olarak 75,6 m³/h kalır. 450 Pa'da 200 m³/h yalnız teklif koşuludur. Hava gücü 25 W çıkar, elektrik giriş gücü için verim ve etiket gerekir. Kanat aktarımı, filtre kirliliği ve klape basınç kayıpları bu hesabın dışındadır. Her dalda Q, giriş ve çıkış sıcaklıkları ile belirsizliği ölçün. Tam debide diğer klapelerin birer birer kapanmasını ve fanın ortak nedenli kaybını güvenli test düzeneğinde sınayın.

Kurutma için 7 × 3 = 21 kg etkin stok gerekir. 60 L içinde yararlı hacim payı ile yığın yoğunluğu çarpımı en az 0,350 kg/L olmalıdır. Örneğin 0,55 kg/L ve %80 yararlı doluluk 26,4 kg, ideal ortalama 3,77 saat verir. En erken çıkan tanelerin süresi ayrıca ölçülür. [LCA S 60](https://www.motan.com/fileadmin/data/products/pdf/drying/luxor-ca-s/tr_LUXOR-CA-S.pdf#page=11) yaklaşık 35 kg boş ağırlıktadır. Aynı yoğunlukta tam dolu 68 kg yaklaşık 667 N düşey yük verir. Adaptör, yükleyici, titreşim ve devrilme için ayrıca hesap gerekir. [R02](../01_Arastirma/R02.md) nem alıcılı kurutma ister. Basınçlı kuru hava uygulamasının eşdeğerliğini reçine üreticisi ve lot nem deneyi doğrulamalıdır.

### Serbest bırakma şartı

[R24](../01_Arastirma/R24.md) çerçevesinde her koruma için PLr, tek hata ve ortak neden, teşhis, son eleman, izin verilen müdahale süresi, test aralığı ve doğrulayıcı imzası gerekir. Önce sinyal benzetimi, ardından yetkili ve kontrollü prototip doğrulaması yapılır. Gerçek tıkanma yaratan deney, korumayı köprüleme veya basınçlı söküm bu planın parçası değildir.
