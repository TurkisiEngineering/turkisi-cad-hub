# MİHENK 30 · Fabrika ve saha kabul planı
Türkişi Engineering / Rev C / Açık prototip planı

**Hiçbir fiziksel test tamamlanmış sayılmamıştır.** Bu planda 7 kg/sa, referans çubuk kalıbında kararlı brüt çıkışın ölçüm belirsizliği hesaba katıldıktan sonraki alt sınırıdır. Hurda ayrılır. Kullanılabilir ürün debisi de raporlanır. Müşteriye ait profil ve tolerans şartları belirlendiğinde uygun ürün debisi için yeni bir kabul yapılmalıdır.

## 1 · Teste giriş ve durdurma

| Aşama | Test ve kayıt | Geçiş şartı |
|---|---|---|
| FAT-0 | Makine seri no, yazılım, çizim, lot, SDS, risk değerlendirmesi, şahitler ve yetki imzaları | Sıcak dayanım, cıvata ön yükleri, plaka, basınçlı parçalar, yanal vida desteği, yatak ön yükü, acil duruş, tahliye kapasitesi ve koruma güvenilirliğine ilişkin açık risklerin değerlendirilip kapatılması |
| FAT-1 | Soğuk ölçüm, mil salınımı, eksenler, ızgara, kılavuzlu ön çekme, topraklama ve elektrik kontrolleri | [Montaj planındaki](../07_Kilavuz/Montaj_Bakim.md) arayüzler ve yetkili elektrik raporu uygun. Sürtünme ya da sıkışma bulgusu yok. |
| FAT-2 | Alttaki arıza matrisi ve bağımsız emniyet doğrulaması | Her giriş için zaman damgalı çıkış, duruş süresi, geri besleme ve yeniden başlatma kilidi kaydı. Gerçek süreler risk analizinde belirlenen üst sınırların içinde. |
| FAT-2A | Kurutucu destek ve devrilme kontrolü, 35 kg + 33 kg ön yük durumu, dolum erişimi, sıcaklık ve pnömatik korumalar | Gerçek lot, hava kalitesi, asgari geçiş süresi ve çıkış nemi aşağıdaki koşulları sağlar. |
| FAT-2B | [Tek fan deneyi](../02_Hesap/TekFan.md), ızgara ve kanallar takılı halde EC1, klape konumları ve debiler | Teklif noktası 200 m³/sa ve 450 Pa birlikte sınanır. Eşzamanlı dağılım denemesi Z1/2/3 için 40/60/90 m³/sa. Her klape tek başına ve birlikte taranır. Diğer dallarda kontrol kaybı veya sürekli doyum kabul edilmez. |
| FAT-3 | Kademeli, korumalı proses denemesi, tüm çevrimlerde ısıl harita, çap, basınç ve tork kaydı | Sıcak temas veya kaçak yok. Z2/Z3 için 500/750 W ısı atma hedefi ve kapasite marjı doğrulanmış. Sürekli doyum veya denetimsiz sıcaklık yükselmesi yok. |
| FAT-4 | Üç bağımsız başlangıç ve üç adet 60 dakikalık koşu | Üçü de aşağıdaki ölçütleri sağlar. Bir başarısızlık diğer koşuların ortalamasıyla kapatılamaz. |
| SAT | Sahada enerji, su, havalandırma, zemin, çıkış muhafazası, servis alanı, hat duruş zinciri ve proses tekrarı | Tesis beslemeleri ve duruşlar sahada tekrar sınanır. Aynı reçeteyle üç koşu saha dosyasına ayrı kaydedilir. |

Güvenlik sistemi arızası, ölçüm kaybı, sızıntı, koruyucu açıklığı, çıkış kesilmesi, kontrol doygunluğu, beklenmeyen gürültü veya herhangi bir sınır aşımında testi durdurun. Kök neden, düzeltme, tekrar testi ve şahit imzası olmadan sürdürmeyin. [HSE PPIS7](https://www.hse.gov.uk/pubns/ppis7.pdf) ve [enerji izolasyonu](https://www.osha.gov/control-hazardous-energy) çerçevesini tesis risk değerlendirmesine uygulayın.

## 2 · Arıza matrisi

İlk testler tahrik ve gerçek ısıtıcı çıkışları ayrılmış düzende kalibratörle yapılır. Fiziksel kilitlerin ve nihai elemanların işlevi ayrıca yetkili güvenlik ekibince güvenli deney düzeneğinde doğrulanır. Gerçek kalıbı tıkamayın. Sıcak ekstrüderi kasıtlı olarak basınç veya sıcaklık sınırına sürmeyin.

| Uyaran | Gözlenecek tepki |
|---|---|
| Soğuk zon veya beş çevrimden birinin ölçümü geçersiz | Dönüş izni oluşmaz. Bekleme sayacı sıfırlanır. |
| Elek/kafa tıkanması için basınç sinyali rampası | Taslak 100 bar alarm, 115 bar besleme ve tahrik duruşu. Bağımsız 140 bar kanalı fonksiyonel test cihazında ayrıca sınanır. STO ve geri besleme kaydedilir. |
| Basınç kanalı farkı, hat kopması veya disk açılma girişi | Duruş, alarm ve kilitli yeniden başlama. Tahliye yolunda fiziksel engel yok. |
| Prob açık/kısa devre, bağımsız aşırı sıcaklık, SSR kapalı komutunda iletim | Tehlikeli ısıtma bağımsız kontaktör ile kesilir. İlgili arıza kilitlenir. Gereken soğutma korunur. |
| Boğaz debisi veya ortak fan kaybı, talep varken bir dalın düşük debisi, klape konum uyuşmazlığı | İzin reddi, ısı ve beslemenin kesilmesi, kilitli duruş. Ortak fan kaybı üç zonu etkiler. Yalnız güvenli kalan yollarla artık ısı giderilir. Kasıtlı sıfır talebi ayrıca sınayın. |
| Kurutucu kuru hava kaybı, geçersiz çiy noktası, eksik süre, yüksek nem veya aşırı sıcaklık | Malzeme izni düşer. Şüpheli stok ayrılır. Kurutucu bağımsız ısı kesmesi, [kilit testlerine](../06_Otomasyon/Kilit_test.csv) göre sınanır. Otomatik yeniden başlatma engellenir. |
| Tahrik hatası, hız kaybı, aşırı tork, haberleşme veya şebeke kesilmesi | Tahrik ve besleme güvenli duruma geçer. Güç geri geldiğinde hareketsiz kalır. |
| Acil duruş, muhafaza açma, emniyet kanalı uyuşmazlığı | Son eleman ve duruş süresi doğrulanır. Kilit çözme, reset ve yeni başlatma farklı işlemlerdir. |

Basınç değerleri proje adaylarıdır. [Mekanik ön hesap](../02_Hesap/Mekanik.md) serbest konsol modelinde 119,2 bar eşdeğerinde burkulma riski gösterir. Bu nedenle gerçek yanal desteğin ispatı ve dinamik duruş marjı olmadan yukarıdaki eşikler çalışmaya izin vermez. En kötü durma artışı ve ölçüm hatasıyla birlikte bağımsız eşik, diskin en düşük sıcak açma basıncının altında kalmalıdır. Açılma üst sınırı ve tahliye sırasındaki artış tüm bileşenlerin izin verilen sıcak basıncından küçük olmalıdır. [R25](../01_Arastirma/R25.md) örneği için sertifika ve kapasite testi gereklidir.

## 3 · Tartım ve kararlılık

1. Aynı lot [121-67W175](../01_Arastirma/R02.md), 82 °C'de 3 saat nem alıcılı kurutmaya eşdeğerliliği gösterilmiş hazırlama, aynı elek ve Ø3 × 36 kalıpla çalışın. Kayıtta gerçek kurutma süresi, nem, çıkış ölçüsü ve kalıp kimliğini belirtin. [60 L kurutucuda](../05_Resim/Feed.md) 5–7 bar yağsız ve susuz hava, 10–25 m³/sa proses havası, ölçüm basıncıyla birlikte çiy noktası ve çıkış granül nemi kaydedilir. Lot için teyitli çiy noktası ve nem sınırları yoksa izin verilmez. En soğuk granül onaylı banda geldikten sonra 3 saat sayın. Sürekli dolumda en az 21 kg etkin stok ve izleyiciyle asgari 3 saat geçiş doğrulanmalı. Her başlangıçta beş çevrim hedefe geldikten sonra temiz sistemde en az 30, uyumlu reçineyle kalmış sistemde en az 60 dakika bekleyin.
2. Onaylı pilot denemesinde sabit devir belirleyin. 75,9 dev/dk ve 69 bar model tahminidir. Başlangıç kararlılığı için önerilen kesintisiz 15 dakika boyunca her metal ölçümü ayar ±3 °C, eriyik 177–204 °C ve tepe-tepe değişimi ≤5 °C, basınç CV ≤%5, devir ortalaması ayar ±%0,2 olmalıdır. Koşu boyunca da bu kontrolleri hareketli 15 dakikada sürdürün. Reçete, devir veya elek değişirse yeni koşu gerekir.
3. Bir saniye aralıkla ortak saat üzerinden hız, akım, tork, elek öncesi basınçlar, eriyik, tüm zonlar, çıkışlar, su debisi, fan devri ve basıncı, üç klape konumu ve ayrı debiler, kurutucu durumu, enerji ve alarm günlüğü kaydedin. Emniyet tepki süreleri için ayrı ve yeterince hızlı kayıt kullanın. Elektrik sayacı farkını çıkan kg'a bölerek kWh/kg değerini verin. Entegre kurutucu ve kompresör payını ayrıca belirtin.
4. Koruma arkasında kayıpsız yönlendirici kullanarak 12 ardışık kapta 300 ±1 saniye toplayın. Toplam süre 3600 ±1 saniyedir. Bir kap hedefte 583,33 g alır. Boş ve dolu kapları kuru halde, ortam sıcaklığında en az 2 kg kapasiteli 0,1 g çözünürlükte izlenebilir teraziyle tartın. Başta ve sonda sıfır, kontrol ağırlığı, zaman tabanı, geçiş gecikmesi ve numune kaybını doğrulayın. Kayıp varsa koşuyu reddedin.
5. Sıcak çapları 1D/3D/5D konumlarında korumalı optik düzende alın. Soğuk çap, ovalite, yüzey kusurları, birim boy kütlesi ve 23 °C'de 24 saatlik boy değişimini kaydedin. [R27](../01_Arastirma/R27.md) uyarınca Ø3 kalıbın nihai çapı ayrıca ölçülür.

## 4 · Çalıştırma ve karar

[Kabul_Bos.csv](Kabul_Bos.csv) dosyasını kopyalayın. UTF-8, noktalı virgül ayıracı, nokta veya virgül ondalık kullanılır. Koşu ve kap sırasını koruyun. [Hesaplayıcı](kabul.py) yalnızca Python standart kitaplığı kullanır.

```powershell
python -X utf8 kabul.py --test
python -X utf8 kabul.py FAT_olcum.csv
```

Dara, brüt ve hurda gramdır. Hurda net kütleye dahildir. Her satıra gerçek süreyi ve standart belirsizlikleri girin. um_g ve ut_s bağımsız net kütle ve süre bileşenleridir. uortak_g ve uzaman_s her koşunun toplamındaki ortak sistematik bileşenlerdir. Bu iki değeri aynı koşunun 12 satırında aynı yazın. Ortak sapmayı √12'ye bölmeyin. İç sınırların süre hataları toplamda iptal oluyorsa bunları mükerrer eklemeyin. Ek korelasyonlar varsa [kovaryanslı hesabı](https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty) ayrıca yapın. Her satırda lot alanına izlenebilir parti kimliği girilir. kurutma_onay ve hava_onay şahitli FAT-2A ve FAT-2B kayıtları ve koşu boyunca geçerli şartlar varsa 1 olur. Hesaplayıcı bu beyanların varlığını denetler. kayit_onay yalnızca kayıpsız örnekleme, zaman sırası, bağımsız başlatma ve proses kayıtlarını şahit doğruladığında 1 olur.

M toplam net gram, T toplam saniye. q = 3,6 M/T. U = 2q √[(Σum² + uortak²)/M² + (Σut² + uzaman²)/T²]. Hesap k=2 kullanır. Bunun kapsama olasılığı belirsizlik bütçesine göre teyit edilmelidir. [R29](../01_Arastirma/R29.md) önerisine göre her koşuda **q − U ≥ 7,00 kg/sa**, 12 debinin örnek CV değeri ≤%2 ve ilk/son altışar kabın toplam kütle/süre debileri arasındaki farkın q'ya oranı ≤%2 olmalıdır. Kabul programı geçişte 0, başarısız ölçütte 1, geçersiz girdide 2 döndürür. Bu karar yalnız debi içindir. Kalibrasyon sertifikaları, imzalı risk kapatma tutanağı, ham günlükler, numuneler, fotoğraflar ve FAT/SAT tanık kararları teslim dosyasına eklenir.
