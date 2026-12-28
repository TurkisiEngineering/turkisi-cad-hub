# KIZILİZ R2.1 • 3B montaj inceleme

Bu klasörü bir arada tutun. **index.html** dosyasını WebGL açık bir masaüstü tarayıcısında açın. Uygulama bir sunucuya veya internet erişimine ihtiyaç duymaz.

- Sol tuş modeli döndürür. Sağ tuş ya da Shift ile sürükleme kamerayı kaydırır. Tekerlek yakınlaştırır. Dokunmatik ekranda iki parmakla yakınlaştırabilirsiniz.
- Bir parçaya tıklayarak geometri kodunu, grup adını, montaj sıra numarasını ve malzeme adayını görün. Parçaya yaklaşın. Esc seçimi kaldırır, **Sığdır** görünür parçaları yeniden çerçeveler.
- **Yüzey** iniş platformunu gizler. **Tam montaj** direği katlar ve platformu gösterir. Alt sistem adına tıklayınca yalnız o sistem görünür. Onay kutuları birleşik görünümler oluşturur.
- **Taşıma kilidi** Sky Crane görünür olduğunda direği −90° konumuna katlar, kamera başlığını ortalar ve kolun beş eklemini taşıma duruşuna getirir. Platformu yeniden gösterdiğinizde de aynı kilit uygulanır. Direği ve kolu hareket ettirmek için **Yüzey**’i seçin veya Sky Crane kutusundaki işareti kaldırın. Bu kilit diğer parçalar için çarpışma denetimi sağlamaz.
- Mafsal açıları CAD montajının başlangıç konumuna göredir. Tümleşik görünümde direk −90° konumundadır. Robot kolun ilk konumu 90°, 18°, −162°, 54°, 0° olduğundan kol sürgüleri bu açıların üzerine eklenen hareketi gösterir. Sol ve sağ rocker, diferansiyel, rotorlar ve tamburlar birbirlerine bağlıdır.
- Kesit bir görüntü kırpma düzlemidir. Kesilen katıların içi açık görünür. Patlatma, parçaları görünürlük için ayırır. Bu görünüm sökme sırası veya imalat boşluğu vermez.
- **Alt başlık** ve **Üst başlık** doğrudan rotorun mekanik merkezine gider. Hatve sürgüsü dört palayı ve iki tablayı birlikte sürer. Mil yönleri iki rotorda ters seçildiğinden her iki tablanın stroku da 8 sin θ mm olur. Üçer piston aynı miktarda hareket eder. ±3° kolektif sınırı, ±0,8 mm mekanik zarf içinde ±0,419 mm kullanılabilir strok verir. Hareket ters yönde de kullanılabilir. Bir pistonun sürgüsünü oynatınca tüm başlık karşılık gelen kolektife döner. Gösterim çevrimsel hatve içermez.

## Alt sistemi tek başına açma

Bağlantı seçilen alt sistemi nötr konumda açar ve kamerayı o sistemin boyutuna göre ayarlar. Sağdaki mafsal sürgüsüyle hareketleri inceleyin. **Yüzey** ve **Tam montaj** ile birleşik görünüme dönün.

| Alt sistem | İlk kontrol |
|---|---|
| [Taşıyıcı gövde](index.html#part-body) | Anten azimutu |
| [Robot kol](index.html#part-arm) | Omuz yönü |
| [Rocker-bogie](index.html#part-mobility) | Sol rocker |
| [Petek tekerlekler](index.html#part-wheels) | Sol ön teker |
| [Mini hava aracı](index.html#part-drone) | Koruyucu kalkan |
| [Sky Crane](index.html#part-sky) | İniş kademesi |
| [Keşif direği](index.html#part-mast) | Direk katlama |

Kalkan kapalıyken hava aracı askısı elle en fazla 42,5 mm iner. Kalkan 245 mm indirildiğinde sınır 287,5 mm olur. Tam 295 mm inişi görmek için **Drone bırakma** senaryosunu seçin.

## Hareket senaryoları

Alt menüden senaryoyu seçip ▶ düğmesine basın veya sürgüyü ilerletin. Herhangi bir mafsalı elle sürmek hareket senaryosundan çıkar.

| Sahne | Okuma rehberi |
|---|---|
| [Motorlu iniş](index.html#descent) | 65,8 saniyelik çözüm 32 saniyede oynar. Kamera frenlemede birleşik aracı, alçalmada her iki gövdeyi, kesmeden sonra uzaklaşan kademeyi izler. Askı salınımında bağlantı noktaları arasındaki hat düz çizilir. Temas sonrası gevşek halatın yayı ve kesilmiş uçlar modellenmedi. |
| [Direk taraması](index.html#mast) | Örnek katlama, açılma ve tarama komutları. |
| [Arazi](index.html#road) | Tekerlek açıları ve gövde duruşu arazi çözümünden alınır. Kamera araçla ilerler. |
| [Numune](index.html#arm) | Beş eksen, kinematik çözümdeki temas güzergâhını izler. |
| [Drone bırakma](index.html#release) | 11 saniyelik hızlandırılmış gösterim. Kalkan 245 mm iner, taşıyıcı 4,15 m ilerler, askı 295 mm iner. Araç 3 m daha uzaklaşır. |
| [Koşullu uçuş](index.html#flight) | 44 saniyelik profil gerçek zamanlı oynar. Turkuaz çizgi gövde merkezinin yörüngesidir. İrtifa referansı ayak düzlemidir. 2,242 kg ve 18,5 g/m³ koşulları kullanıldı. Serbest uçuş ile yanal kumanda doğrulanmadı. Rotor fazı devir integralinden elde edilir. Ekranın yenileme hızı yüksek devirlerde görünür dönüşü ters gösterebilir. |
| [Rotor başlığı](index.html#hub) | 12 saniyede bir tur ve ±3° hatve çevrimi. Piston hareketi ve ters dönüş yavaş gösterilir. |

## Dosyalar

`model.js` proje içindeki `src/viewer.py` ile üretilir. Model güncellenirse NumPy kurulu ortamda proje kökünde `python -X utf8 src/viewer.py` çalıştırın. `app/check.py` isteğe bağlı tarayıcı testidir. Python, Playwright ve Edge gerektirir. Sonucu `kontrol/viewer_r2.json` dosyasına yazar. `three.min.js` Three.js r160.1 kütüphanesidir. MIT lisansı için `THREE-LICENSE.txt` dosyasına bakın.

