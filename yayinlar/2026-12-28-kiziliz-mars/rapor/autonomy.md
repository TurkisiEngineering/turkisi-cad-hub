# D16 · Otonom geçişler ve yanlış karar denemeleri

**Ön karar** — Ayrılma yetkisi için bağımsız bir doğrulama kanalı gerekiyor. Geçerli süreyi düzelttikten sonra da birden çok kanalı aynı anda bozan arıza, tekerler havadayken kesme izni üretebildi. Mevcut kütle tahmininde helikopterin kalkışı da engelleniyor.

[Yürütülebilir deney](../src/autonomy.py) ile [40 denetimin kaydı](../sim/autonomy.json) aynı klasör ağacında yer alır. Tüm yazılım kontrolleri beklenen sonucu verdi. Bu sayı, arızanın yeniden üretildiğini doğrulayan testleri de içeriyor. Senaryo kapsamından görev güvenilirliği olasılığı türetilemez.

## İniş ve ayrılma

[D02 kaydı](../sim/descent_R11.csv) 100 Hz hızla bağımsız olarak tekrar oynatıldı. İki yanın yükleri gerçek temasta ağırlığın yarısı olacak şekilde idealize edildi. Raporlanan tek halat kuvveti eşit paylaşım varsayımına göre üçle çarpılarak toplam gerilmeye çevrildi. Bu dönüşüm yalnızca yükün boşaldığını algılamak içindir. Tekil hat dayanımında D07 dağılımı kullanılmalıdır.

Gerekli işaretler aynı anda gözlenmelidir. Askı en az 6,99 m açılmış, süspansiyon kilitli, iki yanda ayrı ayrı ağırlığın %25’inden fazla yük, toplam askı yükü %15 altında, geçerli radar 0–80 mm aralığında ve kademe düşey hızının mutlak değeri 0,06 m/s altında olmalıdır. Radar üst sınırı hariçtir. Her geçersiz örnek zamanlayıcıyı sıfırlar.

| Deneme | Sonuç |
|---|---|
| Eski 45 örnek sayacı | 51,89 ile 52,33 s arası yalnız 440 ms. İlk örnek de sayıldığından kesme 10 ms erken. |
| Düzeltilmiş zaman damgası kontrolü | 46 örnek, 450 ms, kesme 52,34 s. |
| Açılma darbesi veya erken iki sahte teker yükü | Kesme yine 52,34 s. |
| Tek yan, yüklü halat, negatif radar veya geçersiz veri | 52,34 s sonuna kadar kesme yok. |
| 52,10–52,12 s arasında geçersizlik | Sayaç yeniden başladı, kayıt penceresinde izin yok. |
| 45–46 s arasında tüm yük, hız ve uzaklık kanallarında eşzamanlı sahte temas | 45,45 s’de hatalı izin, nominal ilk temas 51,74 s. |
| Aynı arıza ile ilave bağımsız mekanik temas izni | 52,34 s’de izin. |

Son satırda ek kanalın hatasız olduğu, sıfır zemin açıklığına karşılık veren ideal bir anahtar varsayıldı. Gerçek düğme, kablo ve bağımsız güç yolu tasarımı yapılmalı. [Geçmiş iniş hataları](../arastirma/28.md) uyarınca uçuş bilgisayarıyla açılma darbesi, zaman eşlemesi, takılı anahtar, ortak besleme kaybı ve geciken kesme durumları birlikte denenmelidir. Süresiz bekleme yakıtı tüketebilir. Burada yalnız kesme izni sınandı.

## Rota ve sürüş

![Yeni kaya ve doğu yönünde A* güzergâhı](../gorsel/autonomy.png)

[R20](../arastirma/20.md) temelinde 36 × 22 m sentetik yüzeyi 0,25 m aralıkla örnekledik. Yerel eğim 12° üstündeyse, görüntü belirsizlik puanı 0,45’i aşıyorsa veya kaya bulunuyorsa hücre yasaklanır. Engel ve harita kenarları, araç merkezini 2,45 m uzakta tutacak şekilde genişletilir. Bu ön tasarım seçimi aracın yatay yarı köşegenine ve ızgara payına dayanıyor. Sekiz komşulu A* çaprazda engel köşelerini kesmez. Adım uzunluğu, iki uç hücrenin eğim, belirsizlik ve engele yakınlık ağırlıklarının ortalamasıyla çarpılır. Öklid uzaklığı alt sınırdır.

Araç (3, 11) m noktasından (33, 11) m hedefine giderken (10, 11) m noktasında (17, 11) m merkezli yeni engel algılar. Yarıçap 0,80 m iken 30,21 m plan yerine katedilen bölüm dahil 32,69 m yol gerekir. Yarıçap 1,15 m olursa iki koridor da kapanır. Rota boş, harita bir saniye veya daha eski, kol açık, askı bağlı ya da patinaj %25’i aşmışsa sürüş engellenir. Dönüş yarıçapı, fren mesafesi ve toprağın batması için ek yerel yörünge denetimi gerekir. [D01](terrain.md) farklı bir engel sahasında rijit teker temasını sınar.

## Numune ve uçuş

[D03](../sim/arm.json) temas karesinde eklemlerin sınırı, 2 mm uç konum toleransı, fren, hazır kap, temiz tanık yüzeyi ve 300 N·m altındaki omuz momenti birlikte aranır. Uzak uç, çözülmüş fren, 312 N·m aşırı yük, eksik kap ve kirli tanık tek tek reddedildi. Kaya kırılması veya fiilî numune yakalama sınanmadı.

[D12](flight.md) +3° itki payları yoğunluğa göre doğrusal interpolasyonla alındı. İtki sabit varsayılıp ağırlık yeni kütleyle ölçeklendi. 16 g/m³ ve 1,95 kg için %35,7 pay var. 12 g/m³ düzeyinde %1,8’e, 16 g/m³ ve 2,41 kg için %9,8’e düşüyor. İkisi de önerilen %20 eşiğinin altında. 1,95 kg örneğinde bile kumanda donanımı onaylanmamış, dönüş alanı güvensiz, vinç bağlı, rover 3 m’den yakın veya enerji 4,73 Wh × 1,25 altında ise kalkış engellenir. Filmdeki izinli sorti bu koşulların sağlanmasına bağlı bir tasarım senaryosudur.

Buradaki eşikler senaryo girdileridir. Gerçek sensörler, güç kaynakları, gecikmeler, yükler ve yazılım zamanlamasıyla yapılan kapalı çevrim deneyler sonunda güncellenmelidir.
